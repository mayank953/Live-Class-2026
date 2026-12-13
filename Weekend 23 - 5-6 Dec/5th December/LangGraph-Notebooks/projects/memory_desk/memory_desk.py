"""FoodieDesk Memory Desk: the Module 3 mini-project.

A support assistant that remembers the conversation (checkpointer + thread),
remembers the customer across conversations (store), keeps long chats short
(summarize) and streams progress while it works:

    START -> assistant <-> tools
                 |
                 v (no tool calls)
              remember -> summarize (only when the chat is long) -> END

Served by `langgraph dev` (see langgraph.json): the server adds the
checkpointer and the store. In a notebook, compile with both yourself.
Notebook 03-memory-streaming/3.5_project_memory_desk.ipynb builds this file step by step.
Generated from the course app (langgraph-crash-course/src/foodiedesk/memory_desk.py).
"""

# %% [setup]
import os
import uuid
from dataclasses import dataclass

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # langgraph dev loads ../../.env (see langgraph.json)

MODEL = os.getenv("FOODIEDESK_MODEL", "openai:gpt-6.1-sol")
model = init_chat_model(MODEL, temperature=0)

# %% [data]
ORDERS = {
    "FD-2041": {"status": "picked up", "restaurant": "Fresh Salad Co.",
                "rider": "Arjun", "eta_min": 6},
    "FD-2044": {"status": "delivered", "restaurant": "Napoli Pizza",
                "rider": "Mei", "eta_min": 0},
}
KEEP_LAST = 2      # messages kept after a summary
SUMMARIZE_AT = 6   # summarize once the chat has more messages than this

# %% [context]
from langgraph.runtime import Runtime


@dataclass
class CustomerContext:
    """Who is asking. Passed per run with invoke(..., context=...)."""
    customer: str = "guest"


def customer_of(runtime: Runtime[CustomerContext]) -> str:
    """runtime.context is None when a run passes no context (Agent Chat UI)."""
    return (runtime.context or CustomerContext()).customer


def preferences_of(runtime: Runtime[CustomerContext]) -> list[str]:
    """Everything the store remembers about this customer."""
    if runtime.store is None:          # compiled without a store
        return []
    items = runtime.store.search((customer_of(runtime), "preferences"))
    return [item.value["text"] for item in items]

# %% [state]
from langgraph.graph import MessagesState


class MemoryState(MessagesState):
    """messages (add_messages) + a running summary of older messages."""
    summary: str

# %% [tools]
from langchain.tools import tool
from langgraph.config import get_stream_writer


@tool
def get_order_status(order_id: str) -> str:
    """Look up a FoodieDesk order: its status, rider and arrival time.

    Args:
        order_id: The order id, for example FD-2041.
    """
    writer = get_stream_writer()
    writer({"progress": f"Looking up {order_id}..."})
    order = ORDERS.get(order_id.upper())
    if order is None:
        return f"No order found with id {order_id}."
    writer({"progress": f"Found {order_id} from {order['restaurant']}"})
    if order["rider"] and order["eta_min"]:
        return (f"{order_id} is {order['status']}: {order['rider']} is "
                f"{order['eta_min']} minutes away.")
    return f"{order_id} is {order['status']}."


tools = [get_order_status]

# %% [assistant]
from langchain.messages import SystemMessage

assistant_model = model.bind_tools(tools)


def assistant(state: MemoryState, runtime: Runtime[CustomerContext]):
    """Agent step: the prompt carries long-term memory and the summary."""
    prefs = preferences_of(runtime)
    get_stream_writer()({"progress": f"Loaded {len(prefs)} saved preferences"})
    prompt = ("You are FoodieDesk's support assistant. Be short and friendly. "
              "Use the tools for order questions.")
    if prefs:
        prompt += "\nWhat you know about this customer: " + "; ".join(prefs)
    if state.get("summary"):
        prompt += "\nSummary of the earlier conversation: " + state["summary"]
    reply = assistant_model.invoke([SystemMessage(prompt)] + state["messages"])
    return {"messages": [reply]}

# %% [remember]
from pydantic import BaseModel, Field


class NewMemories(BaseModel):
    """Lasting preferences the customer stated in their latest message."""
    preferences: list[str] = Field(
        default_factory=list,
        description="Each lasting preference, e.g. 'no onions'. "
                    "Empty if the message states none.")


extractor = model.with_structured_output(NewMemories)
EXTRACT_PROMPT = ("List any lasting preference the customer states in their "
                  "latest message (food, refunds, delivery). If none, none.")


def remember(state: MemoryState, runtime: Runtime[CustomerContext]):
    """Write long-term memory: save new preferences to the store."""
    last_human = next(m for m in reversed(state["messages"])
                      if m.type == "human")
    found = extractor.invoke([SystemMessage(EXTRACT_PROMPT), last_human])
    if runtime.store is not None:
        namespace = (customer_of(runtime), "preferences")
        for text in found.preferences:
            runtime.store.put(namespace, str(uuid.uuid4()), {"text": text})
    if found.preferences:
        get_stream_writer()({"progress": f"Remembered: {found.preferences}"})
    return {}


def long_chat(state: MemoryState) -> str:
    """Conditional edge: summarize only when the chat has grown long."""
    if len(state["messages"]) > SUMMARIZE_AT:
        return "summarize"
    return "__end__"

# %% [summarize]
from langchain.messages import HumanMessage, RemoveMessage


def summarize(state: MemoryState):
    """Short-term memory: fold older messages into the summary."""
    summary = state.get("summary", "")
    if summary:
        ask = (f"This is a summary of the conversation to date: {summary}\n\n"
               "Extend the summary by taking into account the new messages "
               "above:")
    else:
        ask = "Create a summary of the conversation above:"
    response = model.invoke(state["messages"] + [HumanMessage(ask)])
    old = state["messages"][:-KEEP_LAST]
    return {"summary": response.content,
            "messages": [RemoveMessage(id=m.id) for m in old]}

# %% [wire]
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

builder = StateGraph(MemoryState, context_schema=CustomerContext)
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))
builder.add_node("remember", remember)
builder.add_node("summarize", summarize)

builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", tools_condition,
                              {"tools": "tools", END: "remember"})
builder.add_edge("tools", "assistant")
builder.add_conditional_edges("remember", long_chat, ["summarize", END])
builder.add_edge("summarize", END)

# langgraph dev adds a checkpointer and a store; in a notebook pass your own:
#   builder.compile(checkpointer=InMemorySaver(), store=InMemoryStore())
memory_desk = builder.compile()
