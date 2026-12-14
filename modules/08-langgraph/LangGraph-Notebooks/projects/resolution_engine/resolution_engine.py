"""FoodieDesk Resolution Engine: the capstone. Earlier desks, assembled as subgraphs.

    START -> triage -> specialists   (delivery <-> billing, with handoffs) -> END
                    -> refund_desk   (manager approval, safe retries)      -> END
                    -> general_reply (rules in code)                       -> END

Served by `langgraph dev` (see langgraph.json) for Studio and Agent Chat UI.
LangGraph-Notebooks/06-test-ship-capstone/6.3 and the board show this file
section by section: each "# %% [name]" block below is one cell / slide.
"""

# %% [setup]
import os
from typing import Literal

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # langgraph dev loads ../../.env (see langgraph.json)

MODEL = os.getenv("FOODIEDESK_MODEL", "openai:gpt-6.1-sol")
model = init_chat_model(MODEL, temperature=0)

# %% [desks]
# Two finished desks, imported as compiled graphs. Compiled without a
# checkpointer, they use the engine's (per-invocation subgraphs).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))  # the desks sit next to this file
from specialists import specialists   # delivery + billing
from refund_desk import refund_desk   # manager approval

# %% [state]
from typing_extensions import NotRequired
from langgraph.graph import MessagesState


class EngineState(MessagesState):
    """Shared with the desks: messages, and who in the team is talking."""
    active_agent: NotRequired[str]
    route: NotRequired[str]

# %% [triage]
from pydantic import BaseModel, Field
from langchain.messages import SystemMessage


class Triage(BaseModel):
    """What the customer needs."""
    intent: Literal["track_order", "refund", "other"] = Field(
        description="track_order, refund (late, damaged, money back), other")
    order_id: str | None = Field(description="The order id, e.g. FD-2041")
    items: list[str] = Field(
        default_factory=list,
        description="Damaged or missing items, lower case, e.g. 'pizza'")


triager = model.with_structured_output(Triage)
TRIAGE_PROMPT = ("Classify the customer's message for FoodieDesk support: "
                 "intent, order id, and any damaged or missing items.")


def triage(state: EngineState):
    """LLM step: read the message once and pick the desk."""
    t = triager.invoke([SystemMessage(TRIAGE_PROMPT), state["messages"][-1]])
    if t.items:
        route = "refund_desk"         # items to refund: needs the approval desk
    elif t.intent in ("track_order", "refund"):
        route = "specialists"         # tracking, or credit for a late order
    else:
        route = "general_reply"
    return {"route": route}

# %% [routing]
def route_request(state: EngineState) -> Literal[
        "specialists", "refund_desk", "general_reply"]:
    """Conditional edge: the desk triage picked."""
    return state["route"]

# %% [general_reply]
from langchain.messages import AIMessage

HELP = ("I can track an order, sort out credit for a late delivery, or "
        "refund damaged or missing items. Which order is it?")


def general_reply(state: EngineState):
    """Rules in code: one fixed answer for anything else."""
    return {"messages": [AIMessage(HELP)]}

# %% [wire]
from langgraph.graph import StateGraph, START, END

builder = StateGraph(EngineState)
builder.add_node("triage", triage)
builder.add_node("specialists", specialists)     # a subgraph as a node
builder.add_node("refund_desk", refund_desk)     # a subgraph as a node
builder.add_node("general_reply", general_reply)

builder.add_edge(START, "triage")
builder.add_conditional_edges("triage", route_request)
for desk in ("specialists", "refund_desk", "general_reply"):
    builder.add_edge(desk, END)

# langgraph dev adds a checkpointer; in a notebook pass your own:
#   builder.compile(checkpointer=InMemorySaver())
resolution_engine = builder.compile()
