# 🔗 LangGraph Foundations: From `create_agent` to a Help Desk Graph, LangSmith, Studio & Agent Chat UI
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 06 December 2026

---

## 📰 Quick Updates
- 🔁 **Foundations first, with hand-holding.** Having seen where many learners were stuck, Mayank re-ran code line by line in Google Colab and VS Code. He expects learners to revise earlier Python and LangChain classes, since much of today builds directly on them.
- 📓 **All the code is already shared.** It lives in the LangGraph notebooks, under the **Foundation** folder. The separate class-presentation app he teaches from is to be shared later this week.
- 🗓️ **LangGraph roadmap:** foundations are done. Next weekend covers **control flow, memory, human-in-the-loop, subgraphs** and the **final capstone project**. LangGraph should finish in two, at most three, classes, followed by RAG. Next weekend's class may run longer.
- 🔭 **Observability will return** inside bigger projects. **OpenTelemetry**, which learners report being asked about often, is planned in depth in a major project around January or February.

---
## Resources for the class
- Agent Chat UI (official repo): https://github.com/langchain-ai/agent-chat-ui
- Agent Chat UI (hosted app): https://agentchat.vercel.app
- LangGraph docs: **"Thinking in the Graph API"** (customer-support email agent walkthrough)
- LangSmith docs: observability, and LangSmith Studio for debugging a local agent
- LangGraph notebooks → **Foundation** folder (today's exact code)
---

## 🧭 Where We Are: LangChain Sits on Top of LangGraph

The class has repeatedly heard that **LangChain is built on top of LangGraph**, and the official documentation says the same: use LangChain for a highly customizable **harness**, and LangGraph for **low-level orchestration**. "Harnessing" a model means taking complete control around it to get the maximum out of it, and in LangChain that is the job of `create_agent`.

Today's plan made that statement concrete:

1. **Show that `create_agent` is just a graph**, by building the same graph by hand.
2. **Build a small help desk application** that a single agent would handle less reliably.
3. **Observe and test it** with LangSmith, LangSmith Studio and Agent Chat UI.

---

## 🧩 The Core Idea: The Agent Loop Is a Graph

The agent loop built earlier in plain Python (and used "unknowingly" through `create_agent`) is the same thing LangGraph now lays out explicitly.

```mermaid
flowchart LR
    S(["START"]) --> L["🧠 llm_call<br/>model with tools bound"]
    L -. "tool call requested" .-> T["🔧 tool_node<br/>runs the tools"]
    T -->|"always"| L
    L -. "no tool call" .-> E(["END"])

    style L fill:#6366f1,color:#fff
    style T fill:#f59e0b,color:#fff
```

The pieces:

- **State** holds the messages and a count of LLM calls.
- **LLM node** calls the model that has tools **bound** to it, so the model knows which tools exist and can say which one to call, with which arguments. Its reply is appended to the messages.
- **Tool node** reads the last message (`[-1]`), looks up each requested tool by name, invokes it, and appends the result as a `ToolMessage` carrying the **tool call ID**.
- **`should_continue`** is the **conditional edge** out of the model: go to the tool node if the model asked for a tool, otherwise end.
- **Tool → model is a fixed edge.** The model decides *whether* a tool is called, but once a tool runs, its result **always** goes back to the model.

```python
# Reconstructed from the walkthrough; the shared notebook has the exact code.
import operator
from typing import Literal
from typing_extensions import Annotated, TypedDict
from langchain.messages import AnyMessage, SystemMessage, ToolMessage, HumanMessage
from langgraph.graph import StateGraph, START, END

class CalcState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]   # new messages are appended
    llm_calls: int

def llm_call(state: CalcState):
    system = SystemMessage(content="You are a helpful assistant tasked with performing arithmetic on a set of inputs.")
    reply = model_with_tools.invoke([system] + state["messages"])
    return {"messages": [reply], "llm_calls": state.get("llm_calls", 0) + 1}

def tool_node(state: CalcState):
    results = []
    for call in state["messages"][-1].tool_calls:
        output = tools_by_name[call["name"]].invoke(call["args"])
        results.append(ToolMessage(content=str(output), tool_call_id=call["id"]))
    return {"messages": results}

def should_continue(state: CalcState) -> Literal["tool_node", "__end__"]:
    return "tool_node" if state["messages"][-1].tool_calls else END

builder = StateGraph(CalcState)
builder.add_node("llm_call", llm_call)
builder.add_node("tool_node", tool_node)
builder.add_edge(START, "llm_call")
builder.add_conditional_edges("llm_call", should_continue, ["tool_node", END])
builder.add_edge("tool_node", "llm_call")
agent = builder.compile()
```

### Tracing One Request: "Add 3 and 4"

| Step | What happens |
|---|---|
| 1. First LLM call | The model returns an AI message asking to call `add` with these arguments |
| 2. Tool node | Runs `add` and returns a tool message with the result |
| 3. Second LLM call | The model reads the result and answers "3 + 4 = 7" |

So a simple question with one tool costs **two LLM calls**.

### The Live Run in Colab

The notebook installed `langgraph`, `langchain`, the checkpoint package and the LangGraph SDK, set the API keys (LangSmith deliberately left off for now), loaded `.env`, and defined a `show_graph` helper. Three tools came next: `multiply`, `add` and `divide`.

```python
tools = [multiply, add, divide]
tools_by_name = {tool.name: tool for tool in tools}   # dictionary comprehension
model_with_tools = model.bind_tools(tools)

reply = model_with_tools.invoke("Add 3 and 4")
reply.tool_calls   # the model names the tool and arguments; it has not computed anything
```

Two practical snags showed up:

- **`400 Unsupported parameter: temperature`**: the chosen GPT model does not accept `temperature`, so it was removed and the model redefined (and the tools bound again).
- **Cost:** the class switched from the expensive **Sol** model to the much cheaper **Luna**.

`from rich import print` was used to make message objects readable. Invoking the graph returns the final set of messages in one go; **`stream`** would show each step as it happens.

---

## 🔍 Proof: `create_agent` Returns a Compiled LangGraph Graph

`create_agent` automatically returns a **compiled LangGraph graph**, which is also what the graph key in a LangGraph configuration file expects.

```python
from langchain.agents import create_agent

langchain_agent = create_agent(model, tools=tools)
show_graph(langchain_agent)   # START → model ⇄ tools → END
```

The drawing matched the hand-built graph: **start, model, tools, end**, with conditional edges between model and tools. The takeaway is **not** that there is no difference between LangChain and LangGraph. It is that **LangChain is built on LangGraph**, so anything done in LangChain can also be done in LangGraph, with more control.

| | LangChain (`create_agent`) | LangGraph |
|---|---|---|
| Level | Abstracted; much is hidden | Low-level orchestration |
| Code | Less to write | More to write, everything explicit |
| Graph shape | Built for you; changed through parameters and middleware | You design every node and edge |
| Good fit | Simple agent loops | Complex loops, custom steps before or after the agent |

**Why not learn LangGraph first?** Because LangChain is easier to use. Like learning to cook before learning to grow the ingredients, the abstraction comes first.

### Where the Extra Control Matters

- To run another node, a second agent or a validation check **after** the final answer, LangGraph lets you simply add it to the graph.
- Forcing a particular first tool call, or running **several steps before the model is reached**, is possible in LangChain through middleware, but in LangGraph these are just functions wired in as nodes.
- Returning a tool's output **directly to the user** is a parameter in LangChain; in LangGraph it is done by changing the edge out of the tool node into a conditional one.

---

## 🧱 Middleware Just Changes the Graph

Mayank's suggested exercise: **call `show_graph` on every piece of LangChain code you have written.** He demonstrated with middleware.

| What was added to `create_agent` | What appeared in the graph |
|---|---|
| Pre-built middleware (e.g. model router, model fallback) | Extra nodes around the model |
| **Model call limit**, no tools | A node **before** the model with a conditional edge: limit reached → end, otherwise → model |
| The same, after adding tools (`add`, `divide`) | The tools node and its loop appear |
| Custom middleware that logs before the model | A "log before model" node ahead of the model |

```mermaid
flowchart LR
    S(["START"]) --> C["Call-limit check<br/>(before model)"]
    C -. "limit reached" .-> E(["END"])
    C -. "within limit" .-> M["🧠 model"]
    M -.-> T["🔧 tools"]
    T -.-> C
    M -.-> E

    style C fill:#f59e0b,color:#fff
```

- **Before/after middleware is nothing but nodes placed before or after the agent's steps.** A RAG-style hook can likewise create a self-loop node in the underlying graph.
- An **after-model** node is reached on every model call; a node can similarly be added after a tool call.
- The concept is identical in LangGraph; there, a middleware is simply a function you add as a node with an edge.

As a thought exercise: add two checks after the model call and one before it. Once you see an agent as model + tools + edges, that is straightforward. This is also the point of learning LangGraph: people finish a LangChain/LangGraph course in an hour but stay afraid of it, whereas knowing that **you can build any graph** brings the confidence. AI can write the code, but you need the understanding to direct and explain it.

---

## 🍔 Project-Assisted Learning: The Foodie Desk Help Desk

This was a deliberately small learning example, not an end-to-end project. **Foodie Desk** is a food delivery app like Zomato, Swiggy or DoorDash. On Friday at 9:40 p.m. Mayank orders a salad (order **FD2041**) and then sends three messages. Each needs a different kind of step:

| Message | Kind of step | Why |
|---|---|---|
| "Where is my order FD2041?" | **Agent with tools** | Needs real data; the model picks which tool to call |
| "FD2041 is 50 minutes late, I want a refund" | **Rules in code** (no model) | Refund rules must be applied the same way every time |
| "Do you deliver after midnight?" | **Plain LLM reply** (no tools) | A simple question (could be RAG-based later) |

One `create_agent` with one prompt **could** answer all three, but it might apply the refund rules differently each time or route a request wrongly. **A graph sends each message to the right station.** In LangChain, or most frameworks, all of this would have been a single agent.

### Designing Before Coding: The Graph API Way

Following "Thinking in the Graph API": break the process into discrete steps (**nodes**), describe the decisions and transitions from each node, and connect them through a **shared state** every node can read and write.

```mermaid
flowchart TD
    S(["START"]) --> C["🧭 classify<br/>LLM router, structured output"]
    C -. "track_order" .-> TR["🤖 track_order<br/>agent with tools"]
    C -. "refund" .-> R["📜 refund_policy<br/>rules in code, no LLM"]
    C -. "other" .-> G["💬 general_reply<br/>LLM, no tools"]
    TR -. "tool call" .-> T["🔧 tools<br/>pre-built ToolNode"]
    T --> TR
    TR -. "answer" .-> E(["END"])
    R --> E
    G --> E

    style C fill:#6366f1,color:#fff
    style R fill:#22c55e,color:#fff
```

| Node | Type | Reads | Writes |
|---|---|---|---|
| `classify` | LLM with structured output | Messages | Intent, order ID |
| `track_order` | Agent step | Messages | Tool calls, then the answer |
| `tools` | Pre-built tool node | Last message's tool calls | Tool messages |
| `refund_policy` | Plain code | Order ID | Messages |
| `general_reply` | Simple LLM step | Messages | Messages |

**State vs. runtime config:** state holds what nodes read and write (messages, intent, order ID). Anything about the customer, such as a customer ID, goes in the **runtime config**, not in state.

---

## ⚙️ Model, Data and Tools

The whole graph uses **one model**, set up in a helper file. In a real project the code is split into files like this, and the model name can come from an environment variable with a default.

```python
# Reconstructed; exact variable and model strings are in the shared .env example and code.
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
model = init_chat_model(os.getenv("FOODIEDESK_MODEL") or "openai:gpt-6-luna")   # no temperature
```

A tiny dictionary stands in for the Foodie Desk database, holding three orders:

| Field per order |
|---|
| Customer, restaurant, status, rider, ETA (minutes), total amount, minutes late, damaged or not |

In a real system this would be SQL, Redis or any other database (for example, loading an order into Redis for quick retrieval during a call). Switching is easy in LangGraph because a tool only needs a function.

```python
from langchain.tools import tool

@tool
def get_order_status(order_id: str) -> str:
    """Get the status of an order."""
    order = ORDERS.get(order_id.upper())
    ...   # return the order's status

@tool
def get_rider_location(order_id: str) -> str:
    """Get the rider and ETA in minutes for an order."""
    ...

tools = [get_order_status, get_rider_location]
```

Tools are plain functions underneath, so **try them out directly** before wiring them into anything.

---

## 🗂️ State: Extending `MessagesState`

```python
from langgraph.graph import MessagesState

class HelpDeskState(MessagesState):   # already contains `messages`
    intent: str
    order_id: str | None
```

**Where are the messages?** This was singled out as an interview-style check. `messages` does not appear in the class body because it is **inherited** from `MessagesState`, where it is already annotated with `add_messages`. It is basic object-oriented inheritance, and Mayank's line was that someone who cannot explain this does not yet understand the code, even if an LLM can write it.

Using the ready-made `MessagesState` is good practice whenever you need messages: the handling is already written. It is **not comparable** to Pydantic's `BaseModel`; one is a state schema LangGraph defines for you, the other is Pydantic's base class for data models.

---

## 🧭 The Router: Structured Output + Conditional Edge

The `classify` node asks the model for a **structured answer**: an intent and an order ID. It writes these to state and **adds nothing to the chat messages**.

Why an LLM instead of keyword matching? A customer may write angrily, "Where is my order? It is very late, I want a refund." The router has to judge whether that is tracking or a refund, not just react to words.

```python
from typing import Literal
from pydantic import BaseModel, Field

class Route(BaseModel):
    intent: Literal["track_order", "refund", "other"] = Field(description="What the customer wants")
    order_id: str | None = Field(default=None, description="The order ID, if given")

router_model = model.with_structured_output(Route)

def classify(state: HelpDeskState):
    route = router_model.invoke(
        [SystemMessage(content="You route messages for the Foodie Desk support desk.")] + state["messages"]
    )
    return {"intent": route.intent, "order_id": route.order_id}

def route_by_intent(state: HelpDeskState) -> Literal["track_order", "refund_policy", "general_reply"]:
    if state["intent"] == "track_order":
        return "track_order"
    if state["intent"] == "refund":
        return "refund_policy"
    return "general_reply"
```

**Test the router on its own first.** A node is only a function, so it can be called without any graph. A message such as "FD2043 arrived late, refund please" came back with intent `refund` and the order ID.

The router could also be a fast classifier model (**Jev**, or a similar System 1-style model) in place of a general LLM. It was not used here, but this is a very good use case for it, and in LangGraph the swap is just a change of function.

---

## 🛵 The Three Branches

### 1️⃣ Tracking Agent: Tools Bound Only Where Needed

This is the same model-and-tools loop as before, built with `bind_tools` and two nodes.

```python
tracker_model = model.bind_tools(tools)

def track_order(state: HelpDeskState):
    reply = tracker_model.invoke([SystemMessage(content=TRACKER_PROMPT)] + state["messages"])
    return {"messages": [reply]}
```

An extra advantage of the graph: a model call that carries tool definitions is more expensive, and here **only the tracking step carries them**. Different steps can get different tools, with complete control over which.

### 2️⃣ Refund Policy: Rules in Code

| Condition | Outcome |
|---|---|
| No order ID | Ask for it |
| Damaged **and** total above 300 | A manager (a human) reviews it |
| Damaged and total 300 or less | Refund the total to the wallet |
| 45 or more minutes late | 20% wallet credit |
| Otherwise | Not eligible |

```python
AUTO_REFUND_LIMIT = 300   # in a real app this would sit in configuration, e.g. .env

def refund_policy(state: HelpDeskState):
    order_id = state.get("order_id")
    order = ORDERS.get(order_id.upper()) if order_id else None
    if order is None:
        text = "Please share your order ID."
    elif order["damaged"] and order["total"] > AUTO_REFUND_LIMIT:
        text = f"Sorry about {order_id}. The refund is over the limit, so a manager will review it."
    elif order["damaged"]:
        text = f"Refunded {order['total']} to your wallet."
    elif order["minutes_late"] >= 45:
        text = f"Added {order['total'] * 0.20:.0f} (20%) to your wallet."
    else:
        text = "This order is on time, so it isn't eligible for a refund."
    return {"messages": [("ai", text)]}
```

**Rules in code are easy to check:** call the node directly with a hand-made state, no LLM involved. Contacting the manager is just another function (Slack, a phone call, pulling a person into the chat), which is how delivery apps escalate behind the scenes.

### 3️⃣ General Reply: LLM With No Tools

A short, friendly answer. The prompt is along the lines of "You are a Foodie Desk support assistant. Answer briefly. If you need order data, ask for the order ID." Ideally RAG or a document source would sit behind it.

At this point all three branches existed and had been **tested separately, with no edges yet**.

If the order ID is missing, the graph could also loop back (to the router, or to a dedicated "ask" step) to collect it before going further. This is a design choice LangGraph leaves open.

---

## 🔌 Wiring the Graph

This is where Mayank said the power of LangGraph shows.

```python
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

builder = StateGraph(HelpDeskState)

builder.add_node("classify", classify)
builder.add_node("track_order", track_order)
builder.add_node("tools", ToolNode(tools))
builder.add_node("refund_policy", refund_policy)
builder.add_node("general_reply", general_reply)

builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route_by_intent)
builder.add_conditional_edges("track_order", tools_condition)   # → "tools" or END
builder.add_edge("tools", "track_order")                        # results always go back to the model
builder.add_edge("refund_policy", END)
builder.add_edge("general_reply", END)

help_desk = builder.compile()
show_graph(help_desk)
```

Anything else is your choice: for example, a conditional edge back to the start when the message list is empty, taking care never to create an endless loop with no exit logic.

### Running the Three Messages

```python
def ask(text):
    result = help_desk.invoke({"messages": [{"role": "user", "content": text}]})
    print(result["intent"], result["order_id"])
    return result
```

| Message | Intent | What happened |
|---|---|---|
| Where is my order FD2041? | `track_order` | Tool calls ran; the order has been picked up from Fresh Salad Co and Arjun is about 6 minutes away |
| FD2041 is 50 minutes late, I want a refund | `refund` | Code applied the rule: 128 (20%) added to the wallet |
| Do you deliver after midnight? | `other` (no order ID) | Some restaurants do, depending on location and what is open |

Printing the messages shows the full sequence: human message, AI tool call, tool results, final AI message. To watch it **step by step, use `stream`** with updates: `classify` writes the intent and order ID, and the other nodes add messages.

---

## 📊 Observability with LangSmith

LangSmith records everything an agent does (in LangGraph, LangChain or other frameworks) as **traces** on a hosted dashboard.

### Setting It Up

```bash
# .env (see the shared .env example for the exact keys)
OPENAI_API_KEY=...
LANGSMITH_TRACING=true        # false = send nothing to LangSmith
LANGSMITH_API_KEY=...
# plus the LangSmith agent ID and environment for this app
```

An agent was registered in the LangSmith dashboard (new, or an existing one; the class reused one named **cross-exam**) and its ID copied into `.env`. After that there is nothing special to do in code: run the graph and traces arrive.

### The Errors Hit Live, and Their Fixes

| Symptom | Cause | Fix |
|---|---|---|
| Tracing errors although the graph ran fine | The agent ID was still the template placeholder; edited values had not been picked up | Set the real value and **restart the notebook kernel**, then run again |
| Wrong model name being used | A model string had been put into the model variable | Leave it empty so the default applies, then reload |
| Traces "missing" from the dashboard | They were filed under a separate **local** environment, while the view showed production | Switch the environment filter |

### What the Dashboard Shows

- **Traces** per run, with a waterfall view: time for each node, inputs and outputs, tool calls, call IDs and metadata
- **Tokens and cost**, plus where a run failed
- **Monitoring, alerts, evaluators, automations** and custom dashboards
- **5,000 free traces** were shown on the account; some features are paid

In one run the `classify` model call took about **1.41 s**, while the plain-code steps took about **0 s**.

### Latency Percentiles: P50 and P99

| Metric | Meaning |
|---|---|
| **P50** | Half of requests finish faster than this |
| **P99** | 99% of requests finish faster than this; the slowest 1% take longer |

- Example: a P99 of 500 ms means 99 of 100 requests finish within it and 1 takes longer.
- **Restaurant analogy:** a P99 of 10 minutes means 99 of 100 orders are ready within 10 minutes. A restaurant whose P50 is an hour is one you would not visit.
- These are **computed automatically**, and they are **percentiles, not percentages**.
- In class, trace latency started at roughly P50 0.04 s and P99 1.2 s; with more runs P99 rose to about **4 s**. The fast code paths had pulled the early numbers down, while every LLM call takes more than a second. **Refund and general requests are faster than tracking**, which makes extra calls for tools.

With more data over time, you can also compare versions and environments to check whether a newer version is faster.

### How to Reduce Latency (the Interview Answer)

1. **Trace first.** Make many calls (say 100 to 150, depending on the use case) and read the dashboards.
2. **Divide the project into small parts** and find exactly which one is slow. "Start with making Maggi, not the whole dessert": optimize the small steps and the large one follows.
3. **Avoid LLM calls where possible.** An `if`/`else` check, sentiment analysis or an ML model may route a refund without a general LLM.
4. **Use a faster model** (or a local one, or a fast classifier such as Jev for `classify`).
5. **Run independent calls in parallel** with async.
6. **Consider prompt caching.** It is provider-dependent; for Anthropic, LangChain supports marking large system prompts with `cache_control`, often through middleware. It helps a little, not a lot.

The wider rule: **use AI only where it is required.** Using an LLM for simple logic is overkill and bad development practice; the fewer LLM calls, the faster, cheaper and more deployable the app.

**Streaming** was judged unnecessary here: the response takes about 4 s (it might matter at 40 s), and a support chat like Swiggy's or WhatsApp should deliver a whole message rather than words trickling in.

### Other Notes on LangSmith

- Plain functions **inside a LangGraph node are traced automatically**. Functions outside the graph must be wrapped by you, or monitored with other tools such as Prometheus and Grafana.
- It works with **other frameworks and SDKs** (e.g. by wrapping the agent's entry point). Mayank did not think it would work with Microsoft 365 Copilot.
- It can report cost, but not **GPU consumption** for offline models.

---

## 🖥️ Running Locally: LangSmith Studio

Studio is like a **glass-walled kitchen**: the same code drawn live, with the state at every step.

```mermaid
flowchart LR
    Code["📄 Help desk code<br/>+ langgraph.json"] --> Server["🖧 Local agent server<br/>localhost:2024"]
    Studio["🔬 Studio UI<br/>(web page, base URL = local)"] <--> Server
    Chat["💬 Agent Chat UI"] <--> Server
    Server -. "traces" .-> Cloud["☁️ LangSmith cloud"]

    style Server fill:#f59e0b,color:#fff
```

The project folder holds the help desk code (the same as in the notebook) and a `langgraph.json` naming the dependencies and the graph.

```json
{
  "dependencies": ["."],
  "graphs": { "help_desk": "./helpdesk.py:help_desk" }
}
```

*(Illustrative shape; use the shared `langgraph.json`.)*

```bash
# Install the LangGraph CLI and dependencies, then from the project folder:
uv run langgraph dev
```

This starts the **agent server** on `localhost:2024` (API docs at `/docs`) and opens **Studio**, a web UI from LangSmith pointed at that **base URL**. The class goal was to keep traces on the local machine rather than sending them to the cloud (see the troubleshooting note below for what actually happened).

In Studio you can:

- Select the `help_desk` graph and chat with it
- View a run as a **chat or a graph**, with the **state** at each step
- Open separate **threads** and return to earlier ones
- **Interrupt before or after** a node to inspect what is happening

### Troubleshooting Seen Live

- **The browser blocks the page from reaching localhost.** Allow (or reset) the local-network permission and refresh. Ad blockers and lockdown-style security modes can also block it; Safari may need the server run **with a tunnel**.
- On security: letting a web page talk to your local machine is risky, so be careful with that permission. Companies usually control it by blocking other URLs.
- **Local traces did not appear.** A check run with Claude found the traces were being recorded but sent to a **different LangSmith project** (cross-exam), and that no local LangSmith was running. The project/agent ID and environment were then changed in `.env` so runs would be filed under the help desk. The issue was not fully resolved by the end of class; Mayank said he would fix it.
- Updating the LangGraph API package and restarting `uv run langgraph dev` was also tried.

---

## 💬 Agent Chat UI: What a Customer Would See

**Studio shows the mechanics; Agent Chat UI shows what the customer would see.** It is a Next.js application that chats with any LangGraph server that has a `messages` key, giving a ChatGPT- or Claude-like interface, far better for demos than a terminal. The official repository was **archived**, but it still works.

Two ways to use it:

```bash
# Run your own copy (serves on port 3000)
npx create-agent-chat-app
# or clone the repo and install its dependencies
```

Or use the **hosted app** and fill in:

| Field | Value used |
|---|---|
| Deployment URL | `http://localhost:2024` (local or production) |
| Assistant / Graph ID | `help_desk` |
| LangSmith API key | Not required for a local LangGraph server |

The live demo connected to the local server, and "Where is my order?" triggered the tools and returned the rider location. The intermediate intent output is visible in the chat too.

### The Bigger Idea: Your Graph as a Service

`langgraph dev` serves your graph as an **API**. Studio, Agent Chat UI, the SDK or your own application can all connect to the same endpoint, and LangGraph handles the server side for you. It is a simple way to deploy a graph locally for testing and tracing.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ LangGraph foundations<br/>+ LangSmith, Studio, Chat UI"] --> B["🔜 Control flow, memory,<br/>human-in-the-loop, subgraphs"]
    B --> C["🚀 Capstone project"]
    C --> D["📚 RAG"]

    style B fill:#f59e0b,color:#fff
    style C fill:#22c55e,color:#fff
```

---

## 🔑 Key Pointers to Remember

- **`create_agent` returns a compiled LangGraph graph.** LangChain is an abstraction over LangGraph, not a separate thing.
- **LangGraph gives control:** you decide every node and edge, including what runs before and after the agent.
- **Middleware only changes the graph** by adding nodes and edges.
- **Model → tools is conditional; tools → model is fixed** (unless you deliberately change it).
- **Pick the right kind of step:** agent with tools for live data, code for rules that must be consistent, a plain LLM call for simple questions.
- **A node is just a function,** so test the router, tools and each branch on their own before wiring.
- **`MessagesState` already contains `messages`;** extend it with your own fields.
- **Customer details belong in runtime config,** not in state.
- **Bind tools only where they are needed** to keep other LLM calls cheap.
- **Fewer LLM calls mean a faster, cheaper app.** Trace before optimizing.
- **P99 is a percentile:** 99% of requests are faster than that value.
- **Know what your functions do,** even if you don't remember the syntax.

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Where does the system prompt come from? | You write it yourself and pass it as the system message, using any prompt framework you like (e.g. RTCF). |
| How is the response format handled? | It is set on the model and sent to the LLM as part of the request, not enforced by your own code. |
| Does the tool node send tool arguments back to the LLM? | It returns the result with the tool call ID, not the arguments. |
| What does `@tool` add compared with a plain function? | It lets you supply more information, such as a description and schema, that the framework understands (covered in the LangChain classes). |
| Will interviews expect every function name from memory? Can AI help? | Exact syntax isn't expected, but you should know the functions exist and explain how they work (e.g. `bind_tools`). Documentation and AI help, but the judgement is yours. |
| Why is there a conditional edge from tools to the end in the LangChain graph? | LangChain can return a tool's output directly. The same can be built in LangGraph. |
| Can we have graphs with no model call? Should we? | Yes, you can. With no model at all, Mayank would personally stick to plain Python. |
| Can LangChain handle cyclic loops? | Yes. |
| Why can't LangChain do the help desk? | It isn't impossible, just harder, because you can't freely change the graph. |
| Can we use both LangChain and LangGraph in one project? | Yes, if you have a good reason for using both. |
| Is the help desk a multi-agent setup? | No. |
| Can we use three agents for the three tasks for better performance? | Unnecessary agents make it slower and costlier. Code rules are faster and cheaper. |
| Can a node be either an LLM call or an agentic step? | Yes. A node is just a function; what runs inside it is up to you. |
| Can one model call take several Pydantic classes? | `with_structured_output` takes a single schema. |
| Shouldn't the refund path check the order status through a tool first? | A real system could. This is a learning example; fuller logic belongs in the final projects. |
| Would a queue such as Kafka between nodes help when tools are on different servers? | That is a system design and scaling decision, separate from LangChain and LangGraph. |
| Does LangGraph have native prompt caching? | Not that Mayank knew of. The model runs on the provider's server; caching support depends on the provider. |
| Is LangSmith built on OpenTelemetry? | Mayank did not think so, but said he would have to check. |
| Do we still need the LangSmith key when running locally? | For Studio, Mayank thought yes, since it still runs through LangSmith with a different base URL. Agent Chat UI did not require it for a local server. |
| Can we attach a skill in Agent Chat UI? | Not in the chat itself; give the agent the skill in your code. |

---

## ✅ Action Items After This Class

- [ ] 📓 Run the notebooks from the **Foundation** folder line by line
- [ ] 🔍 Call `show_graph` on the LangChain agents you built earlier, with and without middleware
- [ ] 🧱 Build the calculator agent graph yourself and compare it with `create_agent`
- [ ] 🍔 Build the Foodie Desk graph, testing the router, tools and each branch before wiring
- [ ] 🔁 Add a step that asks for a missing order ID, with no endless loop
- [ ] 📊 Set up LangSmith, run all three messages and find the slowest node
- [ ] 🖥️ Run `langgraph dev` and test the graph in Studio and Agent Chat UI
- [ ] 📖 Read "Thinking in the Graph API" in the LangGraph docs
- [ ] 🐍 Revise the earlier LangChain and Python material (tools, `bind_tools`, inheritance)

---

*📝 Notes compiled from the teaching portion of the 06 December 2026 class transcript, Agentic AI 3.0 Specialization, Krish Naik Academy.*
