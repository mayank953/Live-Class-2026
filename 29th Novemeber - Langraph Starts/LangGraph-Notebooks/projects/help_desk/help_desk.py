"""FoodieDesk Help Desk v1: the Module 1 mini-project.

One graph that mixes an LLM router, an agent loop and a fixed business rule:

    START -> classify -> track_order <-> tools -> END
                      -> refund_policy        -> END
                      -> general_reply        -> END

Served by `langgraph dev` (see langgraph.json) for Studio and Agent Chat UI.
Notebook 01-foundations/1.4_project_help_desk.ipynb builds this file step by step.
Generated from the course app (langgraph-crash-course/src/foodiedesk/help_desk.py).
"""

# %% [setup]
import os
from typing import Literal

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # langgraph dev loads ../../.env (see langgraph.json)

# One model for the whole graph. Swap the string to use another provider.
MODEL = os.getenv("FOODIEDESK_MODEL", "openai:gpt-6.1-sol")
model = init_chat_model(MODEL, temperature=0)

# %% [data]
# A tiny stand-in for FoodieDesk's order database.
ORDERS = {
    "FD-2041": {
        "customer": "Mayank", "restaurant": "Fresh Salad Co.",
        "status": "picked up", "rider": "Arjun", "eta_min": 6,
        "total": 640, "minutes_late": 50, "damaged": False,
    },
    "FD-2042": {
        "customer": "Mayank", "restaurant": "Green Bowl",
        "status": "being cooked", "rider": None, "eta_min": 25,
        "total": 380, "minutes_late": 0, "damaged": False,
    },
    "FD-2043": {
        "customer": "Sam", "restaurant": "Napoli Pizza",
        "status": "delivered", "rider": "Mei", "eta_min": 0,
        "total": 450, "minutes_late": 0, "damaged": True,
    },
}

# %% [tools]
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
    return f"{order_id}: {order['status']} from {order['restaurant']}."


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


tools = [get_order_status, get_rider_location]

# %% [state]
from langgraph.graph import MessagesState


class HelpDeskState(MessagesState):
    """The order ticket. `messages` comes from MessagesState (add_messages)."""
    intent: str            # set by classify: "track_order", "refund", "other"
    order_id: str | None   # the order the customer is talking about, if any

# %% [classify]
from pydantic import BaseModel, Field
from langchain.messages import SystemMessage


class Route(BaseModel):
    """How the help desk should handle the customer's latest message."""
    intent: Literal["track_order", "refund", "other"] = Field(
        description="track_order: where is my order or rider; "
                    "refund: refund, late or damaged food; other: the rest")
    order_id: str | None = Field(
        default=None, description="The order id, like FD-2041, if given")


router_model = model.with_structured_output(Route)
ROUTER_PROMPT = "You route messages for FoodieDesk's support desk."


def classify(state: HelpDeskState):
    """LLM step: read the latest message and pick the station."""
    route = router_model.invoke(
        [SystemMessage(ROUTER_PROMPT)] + state["messages"])
    return {"intent": route.intent, "order_id": route.order_id}


def route_by_intent(state: HelpDeskState) -> Literal[
        "track_order", "refund_policy", "general_reply"]:
    """Conditional edge: plain Python picks the next node."""
    if state["intent"] == "track_order":
        return "track_order"
    if state["intent"] == "refund":
        return "refund_policy"
    return "general_reply"

# %% [track_order]
tracker_model = model.bind_tools(tools)
TRACKER_PROMPT = ("You are FoodieDesk's order tracker. Use the tools to "
                  "answer with real order data. Be short and friendly.")


def track_order(state: HelpDeskState):
    """Agent step: the model decides which tools to call, and how often."""
    reply = tracker_model.invoke(
        [SystemMessage(TRACKER_PROMPT)] + state["messages"])
    return {"messages": [reply]}

# %% [refund_policy]
from langchain.messages import AIMessage

AUTO_REFUND_LIMIT = 300  # rupees; above this a manager must approve


def refund_policy(state: HelpDeskState):
    """Rules in code, no LLM: the same answer every time."""
    order_id = (state.get("order_id") or "").upper()
    order = ORDERS.get(order_id)
    if order is None:
        text = "Which order is it? (It looks like FD-2041.)"
    elif order["damaged"] and order["total"] > AUTO_REFUND_LIMIT:
        text = (f"Sorry about {order_id}. A ₹{order['total']} refund is "
                f"over ₹{AUTO_REFUND_LIMIT}, so a manager will review it.")
    elif order["damaged"]:
        text = f"Sorry! ₹{order['total']} is refunded to your wallet."
    elif order["minutes_late"] >= 45:
        credit = round(order["total"] * 0.2)
        text = (f"{order_id} is {order['minutes_late']} minutes late. "
                f"I've added ₹{credit} (20%) to your wallet.")
    else:
        text = f"{order_id} is on time, so it isn't eligible for a refund."
    return {"messages": [AIMessage(text, name="refund_policy")]}

# %% [general_reply]
GENERAL_PROMPT = ("You are FoodieDesk's support assistant. Answer briefly. "
                  "If you need order data, ask for the order id.")


def general_reply(state: HelpDeskState):
    """LLM step with no tools: a short, friendly answer."""
    reply = model.invoke([SystemMessage(GENERAL_PROMPT)] + state["messages"])
    return {"messages": [reply]}

# %% [wire]
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

builder = StateGraph(HelpDeskState)
builder.add_node("classify", classify)
builder.add_node("track_order", track_order)
builder.add_node("tools", ToolNode(tools))   # runs the model's tool calls
builder.add_node("refund_policy", refund_policy)
builder.add_node("general_reply", general_reply)

builder.add_edge(START, "classify")
builder.add_conditional_edges(
    "classify", route_by_intent,
    ["track_order", "refund_policy", "general_reply"])
# tool calls? -> tools, otherwise END
builder.add_conditional_edges("track_order", tools_condition, ["tools", END])
builder.add_edge("tools", "track_order")     # the loop: results go back
builder.add_edge("refund_policy", END)
builder.add_edge("general_reply", END)

help_desk = builder.compile()  # langgraph.json points at this name
