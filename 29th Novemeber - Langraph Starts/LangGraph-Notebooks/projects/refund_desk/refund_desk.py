"""FoodieDesk Refund Desk: the human-in-the-loop mini-project.

Refunds above the limit wait for a manager; the payment is retried safely:

    START -> read_request --(over the limit)--> manager_approval --+
                  |                         (interrupt: approve,   |
                  |                          edit or reject)       |
                  +--(within the limit)--> issue_refund <----------+
                  |                    (retries, idempotency key,  |
                  |                     error handler)             |
                  +--(nothing to refund)--> tell_customer <--------+ -> END

Served by `langgraph dev` (see langgraph.json): the server adds the
checkpointer that interrupts need. In a notebook, compile with your own.
Notebook 04-hitl-time-travel/4.5_project_refund_desk.ipynb builds this file step by step.
Generated from the course app (langgraph-crash-course/src/foodiedesk/refund_desk.py).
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
# Orders with item prices (rupees).
ORDERS = {
    "FD-2044": {"customer": "Mayank", "restaurant": "Napoli Pizza",
                "items": {"pizza": 320, "garlic bread": 120,
                          "tiramisu": 180}},
    "FD-2041": {"customer": "Mayank", "restaurant": "Fresh Salad Co.",
                "items": {"caesar salad": 260, "lemonade": 90}},
}
REFUND_LIMIT = 300  # rupees refunded without a manager

# %% [gateway]
class PaymentGateway:
    """A stand-in payment provider that honours idempotency keys.

    With flaky=True, a new refund goes through but its reply is lost
    (a ConnectionError), like a real network timeout. The retry, with the
    same key, gets the saved refund back instead of a second one.
    """

    def __init__(self, flaky: bool = True):
        self.flaky = flaky
        self.reset()

    def reset(self):
        self.ledger = {}        # idempotency key -> refund
        self.calls = 0

    def refund(self, order_id: str, amount: int, idempotency_key: str):
        self.calls += 1
        if idempotency_key in self.ledger:      # a retry: no second refund
            return self.ledger[idempotency_key]
        receipt = {"receipt": f"RF-{len(self.ledger) + 1:03d}",
                   "order_id": order_id, "amount": amount}
        self.ledger[idempotency_key] = receipt
        if self.flaky:                          # refunded, but no reply
            raise ConnectionError("payment gateway timed out")
        return receipt


gateway = PaymentGateway(
    flaky=os.getenv("FOODIEDESK_FLAKY_PAYMENTS", "1") == "1")

# %% [state]
from langgraph.graph import MessagesState


class RefundState(MessagesState):
    """The ticket for one refund request."""
    order_id: str | None
    items: list[str]
    amount: int         # what the customer should get back
    decision: str       # auto | approved | edited | rejected | failed
    note: str           # the manager's message, or the payment error
    receipt: str
    refunded: int       # what the gateway actually refunded

# %% [read]
from pydantic import BaseModel, Field
from langchain.messages import SystemMessage


class RefundRequest(BaseModel):
    """What the customer wants refunded."""
    order_id: str | None = Field(description="The order id, e.g. FD-2044")
    items: list[str] = Field(
        default_factory=list,
        description="Damaged or missing items, lower case, e.g. 'pizza'")


reader = model.with_structured_output(RefundRequest)
READ_PROMPT = ("Extract the order id and the damaged or missing items "
               "from the customer's message.")


def read_request(state: RefundState):
    """LLM step: read the request, then price it from the order (code)."""
    request = reader.invoke([SystemMessage(READ_PROMPT),
                             state["messages"][-1]])
    order = ORDERS.get(request.order_id or "", {"items": {}})
    items = [i for i in request.items if i in order["items"]]
    return {"order_id": request.order_id, "items": items,
            "amount": sum(order["items"][i] for i in items),
            "decision": "", "note": "", "receipt": "", "refunded": 0}


def route_by_amount(state: RefundState) -> Literal[
        "manager_approval", "issue_refund", "tell_customer"]:
    """Conditional edge: who has to say yes?"""
    if state["amount"] == 0:
        return "tell_customer"
    if state["amount"] > REFUND_LIMIT:
        return "manager_approval"
    return "issue_refund"

# %% [approval]
from langgraph.types import Command, interrupt


def manager_approval(state: RefundState) -> Command[
        Literal["issue_refund", "tell_customer"]]:
    """Human step: pause until a manager approves, edits or rejects.

    The node re-runs from the top on resume, so nothing before
    interrupt() may have side effects.
    """
    args = {"order_id": state["order_id"], "amount": state["amount"],
            "items": state["items"]}
    response = interrupt({
        "action_requests": [{
            "name": "issue_refund", "args": args,
            "description": f"Refund ₹{state['amount']} is over the "
                           f"₹{REFUND_LIMIT} limit."}],
        "review_configs": [{
            "action_name": "issue_refund",
            "allowed_decisions": ["approve", "edit", "reject"]}],
    })
    decision = response["decisions"][0]
    if decision["type"] == "approve":
        return Command(update={"decision": "approved"}, goto="issue_refund")
    if decision["type"] == "edit":
        amount = int(decision["edited_action"]["args"]["amount"])
        return Command(update={"decision": "edited", "amount": amount},
                       goto="issue_refund")
    return Command(update={"decision": "rejected",
                           "note": decision.get("message", "")},
                   goto="tell_customer")

# %% [refund]
from langgraph.config import get_stream_writer
from langgraph.errors import NodeError
from langgraph.runtime import Runtime
from langgraph.types import RetryPolicy


def issue_refund(state: RefundState, runtime: Runtime):
    """Side effect: refund through the gateway, safe to retry."""
    attempt = runtime.execution_info.node_attempt
    get_stream_writer()({"progress": f"Refund attempt {attempt}"})
    key = f"refund:{state['order_id']}"   # from saved state: same on retry
    result = gateway.refund(state["order_id"], state["amount"],
                            idempotency_key=key)
    return {"decision": state["decision"] or "auto",
            "receipt": result["receipt"], "refunded": result["amount"]}


def refund_failed(state: RefundState, error: NodeError) -> Command[
        Literal["tell_customer"]]:
    """Error handler: runs once the retries are used up."""
    return Command(update={"decision": "failed", "note": str(error.error)},
                   goto="tell_customer")


REFUND_RETRY = RetryPolicy(max_attempts=3, initial_interval=0.5,
                           retry_on=ConnectionError)

# %% [reply]
from langchain.messages import AIMessage


def tell_customer(state: RefundState):
    """Rules in code: the reply depends only on what happened."""
    d = state["decision"]
    if not state["amount"]:
        text = ("I couldn't find anything to refund. Which order and "
                "items were affected? (for example FD-2044, pizza)")
    elif d in ("auto", "approved", "edited") and (
            state["refunded"] != state["amount"]):
        # same key, different amount: the gateway kept the first refund
        text = (f"This order was already refunded ₹{state['refunded']} "
                f"(receipt {state['receipt']}), so nothing more was paid.")
    elif d in ("auto", "approved", "edited"):
        text = (f"Sorry about that. I've refunded ₹{state['refunded']} "
                f"to your wallet (receipt {state['receipt']}).")
        if d == "edited":
            text += " A manager adjusted the amount."
    elif d == "rejected":
        text = ("Sorry, a manager couldn't approve this refund: "
                f"{state['note'] or 'no reason given'}.")
    else:
        text = ("Sorry, the refund didn't go through. Our payments team "
                "will follow up.")
    return {"messages": [AIMessage(text)]}

# %% [wire]
from langgraph.graph import StateGraph, START, END

builder = StateGraph(RefundState)
builder.add_node("read_request", read_request)
builder.add_node("manager_approval", manager_approval)
builder.add_node("issue_refund", issue_refund, retry_policy=REFUND_RETRY,
                 error_handler=refund_failed)
builder.add_node("tell_customer", tell_customer)

builder.add_edge(START, "read_request")
builder.add_conditional_edges("read_request", route_by_amount)
builder.add_edge("issue_refund", "tell_customer")
builder.add_edge("tell_customer", END)

# langgraph dev adds a checkpointer; in a notebook pass your own:
#   builder.compile(checkpointer=InMemorySaver())
refund_desk = builder.compile()
