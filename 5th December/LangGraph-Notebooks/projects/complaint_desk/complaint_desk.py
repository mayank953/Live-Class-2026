"""FoodieDesk Complaint Desk: the Module 2 mini-project.

A damaged-order complaint, handled with parallel checks, Send and Command:

    START -> read_complaint -> check_order   --\
                            -> check_courier ---> plan_assessment
                            -> check_history --/        |
                       Send one task per item -> assess_item (x N)
                                                        |
                       decide --Command--> auto_refund | manager_review -> END

Served by `langgraph dev` (see langgraph.json) for Studio and Agent Chat UI.
Notebook 02-control-flow/2.5_project_complaint_desk.ipynb builds this file step by step.
Generated from the course app (langgraph-crash-course/src/foodiedesk/complaint_desk.py).
"""

# %% [setup]
import operator
import os
from dataclasses import dataclass
from typing import Annotated, Literal

from dotenv import load_dotenv
from typing_extensions import TypedDict
from langchain.chat_models import init_chat_model

load_dotenv()  # langgraph dev loads ../../.env (see langgraph.json)

MODEL = os.getenv("FOODIEDESK_MODEL", "openai:gpt-6.1-sol")
model = init_chat_model(MODEL, temperature=0)

# %% [data]
# Orders with item prices (rupees), and how many refunds each customer had.
ORDERS = {
    "FD-2044": {
        "customer": "Mayank", "restaurant": "Napoli Pizza",
        "minutes_late": 35,
        "items": {"pizza": 320, "garlic bread": 120, "tiramisu": 180},
    },
    "FD-2045": {
        "customer": "Sam", "restaurant": "Fresh Salad Co.",
        "minutes_late": 0,
        "items": {"caesar salad": 260, "lemonade": 90},
    },
}
PAST_REFUNDS = {"Mayank": 0, "Sam": 3}

AUTO_LIMIT = 300  # rupees a regular customer can get back without a manager
VIP_LIMIT = 800   # the same limit for VIP customers

# %% [context]
from langgraph.runtime import Runtime


@dataclass
class CustomerContext:
    """Who is asking. Passed per run with invoke(..., context=...)."""
    customer: str = "guest"
    vip: bool = False


def customer_of(runtime: Runtime[CustomerContext]) -> CustomerContext:
    """runtime.context is None when a run passes no context (Agent Chat UI)."""
    return runtime.context or CustomerContext()

# %% [state]
from langgraph.graph import MessagesState


class ComplaintState(MessagesState):
    """The ticket for one complaint."""
    order_id: str | None
    items: list[str]                                  # damaged or missing items
    checks: Annotated[list[str], operator.add]        # one line per check
    assessments: Annotated[list[dict], operator.add]  # one per item
    refund: int
    decision: str


class ItemTask(TypedDict):
    """What each assess_item run receives from Send: one item, nothing else."""
    order_id: str
    item: str

# %% [read_complaint]
from pydantic import BaseModel, Field
from langchain.messages import SystemMessage
from langgraph.types import Overwrite


class Complaint(BaseModel):
    """What the customer is complaining about."""
    order_id: str | None = Field(
        default=None, description="The order id, like FD-2044, if given")
    items: list[str] = Field(
        default_factory=list,
        description="Each damaged or missing item, short and lower case")


reader = model.with_structured_output(Complaint)
READER_PROMPT = "Extract the order id and every damaged or missing item."


def read_complaint(state: ComplaintState):
    """LLM step: turn the customer's message into an order id and items."""
    c = reader.invoke([SystemMessage(READER_PROMPT)] + state["messages"])
    return {
        "order_id": (c.order_id or "").upper() or None,
        "items": [i.lower() for i in c.items],
        # a new complaint starts with empty lists, even in the same thread
        "checks": Overwrite([]),
        "assessments": Overwrite([]),
    }

# %% [checks]
def check_order(state: ComplaintState):
    """Parallel check 1: is the order real, and what was in it?"""
    order = ORDERS.get(state["order_id"] or "")
    if order is None:
        return {"checks": ["order: not found"]}
    n = len(order["items"])
    return {"checks": [f"order: {n} items from {order['restaurant']}"]}


def check_courier(state: ComplaintState):
    """Parallel check 2: was the delivery late?"""
    order = ORDERS.get(state["order_id"] or "")
    late = order["minutes_late"] if order else 0
    return {"checks": [f"courier: {late} minutes late"]}


def check_history(state: ComplaintState, runtime: Runtime[CustomerContext]):
    """Parallel check 3: how many refunds has this customer had?"""
    who = customer_of(runtime).customer
    n = PAST_REFUNDS.get(who, 0)
    return {"checks": [f"history: {who} has had {n} refunds"]}

# %% [send]
from langgraph.types import Send


def plan_assessment(state: ComplaintState):
    """Runs once all three checks are done. The edge below fans out."""
    return {}


def one_task_per_item(state: ComplaintState):
    """Conditional edge: one Send per item, or straight to decide."""
    if not state["items"]:
        return "decide"
    order_id = state["order_id"] or ""
    return [Send("assess_item", {"order_id": order_id, "item": item})
            for item in state["items"]]


def assess_item(task: ItemTask):
    """Runs once per item, in parallel. Sees only its own ItemTask."""
    order = ORDERS.get(task["order_id"], {"items": {}})
    price = order["items"].get(task["item"])
    if price is None:
        result = {"item": task["item"], "refund": 0, "note": "not in order"}
    else:
        result = {"item": task["item"], "refund": price, "note": "refund"}
    return {"assessments": [result]}

# %% [decide]
from langgraph.types import Command


def decide(state: ComplaintState, runtime: Runtime[CustomerContext]) -> Command[
        Literal["auto_refund", "manager_review"]]:
    """Update the state AND choose the next node, in one return value."""
    total = sum(a["refund"] for a in state["assessments"])
    limit = VIP_LIMIT if customer_of(runtime).vip else AUTO_LIMIT
    if total <= limit:
        return Command(update={"refund": total, "decision": "auto"},
                       goto="auto_refund")
    return Command(update={"refund": total, "decision": "review"},
                   goto="manager_review")

# %% [replies]
from langchain.messages import AIMessage


def _summary(state: ComplaintState) -> str:
    parts = [f"{a['item']} ₹{a['refund']}" if a["refund"]
             else f"{a['item']} (not in this order)"
             for a in state["assessments"]]
    return ", ".join(parts) or "no items found"


def auto_refund(state: ComplaintState):
    text = (f"Sorry about that. I've refunded ₹{state['refund']} to your "
            f"wallet: {_summary(state)}.")
    return {"messages": [AIMessage(text, name="auto_refund")]}


def manager_review(state: ComplaintState):
    text = (f"Sorry about that. A ₹{state['refund']} refund needs a "
            f"manager's approval: {_summary(state)}. We'll update you soon.")
    return {"messages": [AIMessage(text, name="manager_review")]}

# %% [wire]
from langgraph.graph import StateGraph, START, END

builder = StateGraph(ComplaintState, context_schema=CustomerContext)
builder.add_node("read_complaint", read_complaint)
builder.add_node("check_order", check_order)
builder.add_node("check_courier", check_courier)
builder.add_node("check_history", check_history)
builder.add_node("plan_assessment", plan_assessment)
builder.add_node("assess_item", assess_item)
builder.add_node("decide", decide)
builder.add_node("auto_refund", auto_refund)
builder.add_node("manager_review", manager_review)

CHECKS = ["check_order", "check_courier", "check_history"]
builder.add_edge(START, "read_complaint")
for check in CHECKS:                       # fan out: three checks at once
    builder.add_edge("read_complaint", check)
builder.add_edge(CHECKS, "plan_assessment")   # fan in: waits for all 3
builder.add_conditional_edges("plan_assessment", one_task_per_item,
                              ["assess_item", "decide"])
builder.add_edge("assess_item", "decide")
# decide has no outgoing edges: its Command chooses the next node
builder.add_edge("auto_refund", END)
builder.add_edge("manager_review", END)

complaint_desk = builder.compile()  # langgraph.json points at this name
