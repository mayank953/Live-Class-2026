"""FoodieDesk Specialists: the subgraphs and multi-agent mini-project.

Two specialist agents, each a subgraph added as a node, hand the customer to
each other with a tool that returns Command(graph=Command.PARENT):

    START -> delivery_agent <-> billing_agent -> END
             (model <-> tools)  (model <-> tools)

Served by `langgraph dev` (see langgraph.json) for Studio and Agent Chat UI.
LangGraph-Notebooks/05-subgraphs-multi-agent/5.4 builds this file step by step.
Generated from the course app (langgraph-crash-course/src/foodiedesk/specialists.py).
"""

# %% [setup]
import os
from typing import Literal

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # langgraph dev loads ../../.env (see langgraph.json)

MODEL = os.getenv("FOODIEDESK_MODEL", "openai:gpt-6.1-sol")
model = init_chat_model(MODEL, temperature=0)

# %% [data]
# The same orders as the Help Desk.
ORDERS = {
    "FD-2041": {"customer": "Mayank", "restaurant": "Fresh Salad Co.",
                "status": "picked up", "rider": "Arjun", "eta_min": 6,
                "total": 640, "minutes_late": 50, "damaged": False},
    "FD-2042": {"customer": "Mayank", "restaurant": "Green Bowl",
                "status": "being cooked", "rider": None, "eta_min": 25,
                "total": 380, "minutes_late": 0, "damaged": False},
}

# %% [delivery_tools]
from langchain.tools import tool


@tool
def get_order_status(order_id: str) -> str:
    """Look up the current status of a FoodieDesk order.

    Args:
        order_id: The order id, for example FD-2041.
    """
    order = ORDERS.get(order_id.upper())
    if order is None:
        return f"No order found with id {order_id}."
    late = order["minutes_late"]
    return (f"{order_id}: {order['status']} from {order['restaurant']}"
            + (f", {late} minutes late." if late else ", on time."))


@tool
def get_rider_location(order_id: str) -> str:
    """Find where an order's rider is and how long until they arrive.

    Args:
        order_id: The order id, for example FD-2041.
    """
    order = ORDERS.get(order_id.upper())
    if order is None or order["rider"] is None:
        return f"No rider is assigned to {order_id} yet."
    return f"{order['rider']} is {order['eta_min']} minutes away."

# %% [billing_tools]
@tool
def refund_quote(order_id: str) -> str:
    """Say what FoodieDesk will refund for an order, by the rules.

    Args:
        order_id: The order id, for example FD-2041.
    """
    order = ORDERS.get(order_id.upper())
    if order is None:
        return f"No order found with id {order_id}."
    if order["minutes_late"] >= 45:
        credit = round(order["total"] * 0.2)
        return (f"{order_id} was {order['minutes_late']} minutes late: "
                f"₹{credit} (20%) credit to the wallet.")
    return f"{order_id} was on time, so no refund is due."

# %% [handoffs]
from langchain.messages import AIMessage, ToolMessage
from langchain.tools import ToolRuntime
from langgraph.types import Command


def handoff(to: str, runtime: ToolRuntime) -> Command:
    """Go to another agent node in the PARENT graph, with a clean history."""
    last_ai_message = next(m for m in reversed(runtime.state["messages"])
                           if isinstance(m, AIMessage))
    transfer_message = ToolMessage(content=f"Transferred to {to}",
                                   tool_call_id=runtime.tool_call_id)
    return Command(
        goto=to,
        update={"active_agent": to,
                "messages": [last_ai_message, transfer_message]},
        graph=Command.PARENT,
    )


@tool
def transfer_to_billing(runtime: ToolRuntime) -> Command:
    """Transfer the customer to billing: refunds, credits, charges."""
    return handoff("billing_agent", runtime)


@tool
def transfer_to_delivery(runtime: ToolRuntime) -> Command:
    """Transfer the customer to delivery: order status, rider, ETA."""
    return handoff("delivery_agent", runtime)

# %% [state]
from typing_extensions import NotRequired
from langchain.agents import AgentState


class DeskState(AgentState):
    """messages (from AgentState), plus who is talking to the customer."""
    active_agent: NotRequired[str]

# %% [agents]
from langchain.agents import create_agent

delivery_agent = create_agent(
    model,
    tools=[get_order_status, get_rider_location, transfer_to_billing],
    system_prompt=("You are FoodieDesk's delivery specialist. Answer order "
                   "and rider questions with the tools. For refunds, "
                   "transfer to billing."),
    state_schema=DeskState,
    name="delivery_agent",
)

billing_agent = create_agent(
    model,
    tools=[refund_quote, transfer_to_delivery],
    system_prompt=("You are FoodieDesk's billing specialist. Quote refunds "
                   "with refund_quote. For order status or the rider, "
                   "transfer to delivery."),
    state_schema=DeskState,
    name="billing_agent",
)

# %% [routing]
AGENTS = ["delivery_agent", "billing_agent"]


def route_initial(state: DeskState) -> Literal[
        "delivery_agent", "billing_agent"]:
    """Start with whoever spoke last on this thread (delivery at first)."""
    return state.get("active_agent") or "delivery_agent"


def route_after_agent(state: DeskState) -> Literal[
        "delivery_agent", "billing_agent", "__end__"]:
    """Done when the agent answered; otherwise go to the active agent."""
    last = state["messages"][-1]
    if isinstance(last, AIMessage) and not last.tool_calls:
        return "__end__"
    return state.get("active_agent") or "delivery_agent"

# %% [wire]
from langgraph.graph import StateGraph, START, END

builder = StateGraph(DeskState)
builder.add_node("delivery_agent", delivery_agent)   # a subgraph as a node
builder.add_node("billing_agent", billing_agent)

builder.add_conditional_edges(START, route_initial, AGENTS)
builder.add_conditional_edges("delivery_agent", route_after_agent,
                              AGENTS + [END])
builder.add_conditional_edges("billing_agent", route_after_agent,
                              AGENTS + [END])

# langgraph dev adds a checkpointer; in a notebook pass your own:
#   builder.compile(checkpointer=InMemorySaver())
specialists = builder.compile()
