# 🔀 Class: LangGraph: Send, Command, Runtime Context & Workflow Patterns
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3.5 hours | **📅 Session:** 13 December 2026

---

## 📰 Quick Updates
- 🔁 **Revise the previous class on parallel workflows.** Today builds directly on it.
- 📄 **Download the latest slides (PDF).** The MapReduce part was updated to explain it in more depth.
- 🗂️ **Help wanted:** the GitHub notes are spread out. Mayank asked for a volunteer to help organise them.
- 🖊️ **The interactive whiteboard** still runs locally; hosting it is being considered.
- 🗺️ **Roadmap:** after LangGraph comes an in-depth, project-assisted **RAG** project on **AWS**, then more projects (including Azure). The aim is to finish around mid-March.
- 📅 **Extra classes in late December** (from around the 26th) are still undecided.

---
## Resources for the class
- Slides on control flow (complete PDF), including the exercises at the end
- LangGraph notebooks and the class Colab notebook
- LangGraph official documentation: `Send`, `Command` and the Graph API
---

## 🧭 Quick Revision: Parallel Work in LangGraph

- LangGraph runs in **rounds (super-steps)**. Nodes running in parallel share one super-step.
- If parallel nodes write the **same state key**, you need a **reducer** (such as `operator.add`); LangGraph won't just take the latest value.
- There are **three ways to join** branches: separate edges, a list edge, and `defer=True`.
- With separate edges, branches of **different lengths** can make the joining node run **twice**.

**Today's topics:**

```mermaid
flowchart LR
    A["📨 Send<br/>MapReduce"] --> B["🎯 Command"] --> C["🪪 Runtime<br/>context"] --> D["🧩 Workflow<br/>patterns"] --> E["🍕 Mini-project"]
```

---

## 📨 Send: MapReduce in LangGraph

**MapReduce** is a highly scalable algorithm used heavily in big data (Hadoop, Spark): **split** the work, **map** each piece, then **reduce** (combine) the results. Word count is its "hello world".

```mermaid
flowchart LR
    S(["START"]) -.->|Send| A["count_words<br/>'I love pizza'"]
    S -.->|Send| B["count_words<br/>'The pasta was cold'"]
    S -.->|Send| C["count_words<br/>'Great service'"]
    A --> R["add_up"]
    B --> R
    C --> R
    R --> E(["END"])
```

### The Idea
**`Send` runs a single node with multiple inputs, in parallel.** A conditional edge returns one or more `Send` objects. Each one names a **target node** and passes **that invocation's input**.

The number of parallel runs is decided **at runtime**. Three sentences give three runs; add a fourth and there are four, without changing the graph.

### The Code

```python
# Code in these notes is written out from the spoken walkthrough;
# use the class notebooks as the exact reference.
from operator import add
from typing_extensions import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class State(TypedDict):
    sentences: list[str]
    counts: Annotated[list[int], add]   # reducer: many workers write here
    total: int

class Job(TypedDict):                   # what ONE worker receives
    sentence: str

def fan_out(state: State):
    return [Send("count_words", {"sentence": s}) for s in state["sentences"]]

def count_words(job: Job):
    return {"counts": [len(job["sentence"].split())]}

def add_up(state: State):
    return {"total": sum(state["counts"])}

builder = StateGraph(State)
builder.add_node(count_words)
builder.add_node(add_up)
builder.add_conditional_edges(START, fan_out, ["count_words"])
builder.add_edge("count_words", "add_up")
builder.add_edge("add_up", END)
graph = builder.compile()

graph.invoke({"sentences": ["I love pizza", "The pasta was cold", "Great service"]})
# counts: [3, 4, 2], total: 9
```

No API key is needed for this example.

### Workers Don't See the Full State

A `Send` worker receives **only what you pass to it**, not the whole graph state. That is why `Job` has a `sentence` key even though `State` doesn't.

This matters at scale: sending all the data to every worker is impractical when there are billions of rows.

### Two Different "Reduces"

| Term | Meaning |
|---|---|
| **Reducer** on a state key | How parallel writes are merged (here, appending to `counts`). Needed when workers share a key |
| **Reduce step** (`add_up`) | Working on the collected values to produce a final answer |

If you only need the mapped results, leave out `add_up` and end after the workers. This is **a mapper with no reducer**.

### Why Not Run Them One by One?
- You don't know in advance how many steps you would need.
- Sequential processing (or a loop) is much **slower** for large inputs.
- You could write it in plain Python, but you would manage the parallel work and state yourself.

**Example of use:** summarising millions or billions of user profiles. The pattern is often called **MapReduce** or **orchestrator-worker**.

---

## 🎯 Command: Update State and Route in One Step

Use **`Command`** when **a single step must both update state and choose what runs next**. The routing happens **inside the node**, so no separate conditional edge is needed.

```python
import random
from typing import Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.types import Command

class State(TypedDict):
    foo: str

def node_a(state: State) -> Command[Literal["node_b", "node_c"]]:
    value = random.choice(["b", "c"])
    goto = "node_b" if value == "b" else "node_c"
    return Command(update={"foo": value}, goto=goto)

def node_b(state: State):
    return {"foo": state["foo"] + "b"}

def node_c(state: State):
    return {"foo": state["foo"] + "c"}

builder = StateGraph(State)
builder.add_node(node_a)
builder.add_node(node_b)
builder.add_node(node_c)
builder.add_edge(START, "node_a")
graph = builder.compile()
```

```mermaid
flowchart TD
    S(["START"]) --> A["node_a"]
    A -.->|goto| B["node_b"]
    A -.->|goto| C["node_c"]
```

**Class extension:** a `node_d` was added with edges from both `node_b` and `node_c`, so whichever ran was followed by D. Nodes with no outgoing edge simply finish the run.

> ⚠️ **A node that routes with `Command` must not also have a static edge.** Adding `node_a → node_b` here could run both paths.

### When to Use What

| Situation | Use |
|---|---|
| Choose the next node from what's already in state | **Conditional edge** |
| Do some work, store the result **and** choose the next node | **`Command`** |
| Start one run per item, each with its own input | **`Send`** |
| Run a fixed set of steps at the same time | **Parallel edges** |

`Command` was also used earlier in the course for **human-in-the-loop**, there to pass input back when resuming.

---

## 🪪 Runtime Context: The Table Card

**Runtime context passes dependencies into nodes without putting them into graph state.** It is effectively **read-only** for the run.

**Analogy:** the **table card** in a restaurant says who is sitting there and whether they are a VIP. Every station can read it, nobody writes on it, and a new table gets a new card. The **order ticket** (state) changes as the order is cooked.

| | Holds | Changes during a run? | How a node reads it |
|---|---|---|---|
| **State** | Working data | Yes | `state` |
| **Context** | User type, model provider and so on | No | `runtime.context` |
| **Config** | Thread ID, recursion limit and other run settings | No | `config` |

LangChain uses the same mechanism, since it is built on LangGraph.

### Example 1: Choosing the Model Provider at Runtime

```python
from dataclasses import dataclass
from langgraph.runtime import Runtime

@dataclass
class ContextSchema:
    llm_provider: str = "openai"

class State(TypedDict):
    input: str
    output: str

def get_llm(provider: str) -> str:      # stands in for building a real model
    return provider

def node_a(state: State, runtime: Runtime[ContextSchema]):
    return {"output": get_llm(runtime.context.llm_provider)}

# A different style: chain the builder calls
graph = (
    StateGraph(State, context_schema=ContextSchema)
    .add_node(node_a)
    .add_edge(START, "node_a")
    .compile()
)

graph.invoke({"input": "hi"}, context={"llm_provider": "anthropic"})
```

The context schema can be a **dataclass or a `TypedDict`**, and context can be passed as an **object or a dictionary**. If a value needs to change during the run, it belongs in **state**, not context.

### Example 2: Refunds for VIP Customers

Membership programmes (food apps, ride apps, paid AI plans) treat customers differently, and the customer type shouldn't be editable by any node.

```python
@dataclass
class CustomerContext:
    name: str = "guest"
    vip: bool = False

class Refund(TypedDict):
    amount: int
    decision: str

def decide(state: Refund, runtime: Runtime[CustomerContext]):
    limit = 800 if runtime.context.vip else 300
    ok = state["amount"] <= limit
    return {"decision": "auto refund" if ok else "manager review"}

refunds = (
    StateGraph(Refund, context_schema=CustomerContext)
    .add_node(decide)
    .add_edge(START, "decide")
    .compile()
)

refunds.invoke({"amount": 440}, context=CustomerContext("Mayank", vip=True))   # auto refund
refunds.invoke({"amount": 440}, context=CustomerContext("Mayank", vip=False))  # manager review
```

### ⚠️ The Catch: No Context Means `None`

```python
refunds.invoke({"amount": 100})     # AttributeError
```

LangGraph **does not apply your dataclass defaults when no context is passed at all**. `runtime.context` is `None`, so reading `.vip` fails. Defaults only apply when you create the context object and leave fields out.

This matters because some clients, such as **Agent Chat UI**, send no context. AI tools and tutorials often miss it too.

**Fix: fall back yourself.**

```python
def decide_safe(state: Refund, runtime: Runtime[CustomerContext]):
    ctx = runtime.context or CustomerContext()      # guest, not VIP
    limit = 800 if ctx.vip else 300
    ok = state["amount"] <= limit
    return {"decision": "auto refund" if ok else "manager review"}
```

### Execution Info

`runtime.execution_info` gives details of the current execution: **node attempt number, first attempt time, thread ID, run ID, task ID, checkpoint ID and checkpoint namespace**. The thread ID will matter a lot for checkpointers.

```python
def who_am_i(state: Refund, runtime: Runtime):
    info = runtime.execution_info
    print(info.node_attempt, info.thread_id)
    return {}
```

### Why Not Put Everything in State?
- Real application state is already large, and nodes don't need all of it.
- Some node could accidentally **overwrite or reset** a value that should never change.

---

## 🧩 The Five Workflow Patterns

These can be built with full control in LangGraph. LangChain's `create_agent` is only one particular graph (middleware also adds nodes to it), so it doesn't offer the same level of control.

| Pattern | Use it when |
|---|---|
| **Prompt chaining** | Steps happen one after another, each building on the last |
| **Parallelization** | Parts are independent and known in advance |
| **Routing** | Only **one** of several paths should run |
| **Orchestrator-worker** | A task is split into subtasks, **all** of which run, then are combined |
| **Evaluator-optimizer** | Output must be checked and sent back until it is good enough |

**Cost matters:** a few extra cents per agent run adds up over thousands of queries, so don't default to an agent loop when a workflow will do.

### 1. Prompt Chaining

```mermaid
flowchart LR
    S(["START"]) --> G["generate_joke"]
    G -->|"check_punchline: pass"| E(["END"])
    G -->|fail| I["improve_joke"] --> P["polish_joke"] --> E
```

```python
class JokeState(TypedDict):
    topic: str
    joke: str
    improved_joke: str
    final_joke: str

def check_punchline(state: JokeState):     # simple code check, no LLM
    return "Pass" if "?" in state["joke"] or "!" in state["joke"] else "Fail"
```

The class joke (*"Why did the cat sit on the computer? To keep an eye on the mouse."*) passed the check, so no improvement was needed. These are chained **model calls, not an agent**, and nothing is sent back for another try.

**Model note:** the demo used a cheaper model (Luna). It **rejected `temperature=0`** and accepted only the default, so the parameter was removed.

### 2. Parallelization

Three model calls (a joke, a story and a poem about one topic) fan out from `START`, and an **aggregator** combines them.

```mermaid
flowchart LR
    S(["START"]) --> J["joke"] & T["story"] & P["poem"]
    J & T & P --> A["aggregator"] --> E(["END"])
```

It ran **noticeably fast** because the calls happen together. The edges from `START` are the fan-out; `Send` is only needed when the number of runs is dynamic.

### 3. Routing

A router sends the request down **one** branch, using conditional edges. The decision can come from:
- ordinary code,
- an LLM, or
- a fast, cheap **"System 1" decision model** (needs its own API key).

```mermaid
flowchart LR
    R{"router"} -.-> A["path A"]
    R -.-> B["path B"]
    R -.-> C["path C"]
```

### 4. Orchestrator-Worker

The orchestrator breaks the task into subtasks, delegates them to workers, and a synthesiser combines the outputs. This is what the **`Send`** example did.

**Router vs. orchestrator:** a router picks **one** route; an orchestrator runs **all** its workers.

### 5. Evaluator-Optimizer

A **generator** produces output and an **evaluator** either accepts it or rejects it with **feedback**.

```mermaid
flowchart LR
    S(["START"]) --> G["generator"] --> V["evaluator"]
    V -->|funny| E(["END"])
    V -->|"not funny + feedback"| G
```

```python
# llm = your chat model
from pydantic import BaseModel, Field

class Feedback(BaseModel):
    grade: Literal["funny", "not funny"] = Field(description="Is the joke funny?")
    feedback: str = Field(description="If not funny, how to improve it")

class EvalState(TypedDict):
    topic: str
    joke: str
    feedback: str
    funny_or_not: str

evaluator = llm.with_structured_output(Feedback)

def generator(state: EvalState):
    prompt = f"Write a joke about {state['topic']}"
    if state.get("feedback"):
        prompt += f". Take this feedback into account: {state['feedback']}"
    return {"joke": llm.invoke(prompt).content}

def evaluate(state: EvalState):
    result = evaluator.invoke(f"Grade this joke: {state['joke']}")
    return {"funny_or_not": result.grade, "feedback": result.feedback}

def route_joke(state: EvalState):
    return "Accepted" if state["funny_or_not"] == "funny" else "Rejected"

builder = StateGraph(EvalState)
builder.add_node(generator)
builder.add_node(evaluate)
builder.add_edge(START, "generator")
builder.add_edge("generator", "evaluate")
builder.add_conditional_edges("evaluate", route_joke,
                              {"Accepted": END, "Rejected": "generator"})
optimizer = builder.compile()

optimizer.invoke({"topic": "cats"}, config={"recursion_limit": 10})
```

### What the Live Runs Showed

| Change | Result |
|---|---|
| `recursion_limit=2` | Could stop with *"Recursion limit of 2 reached without hitting a stop condition"* |
| Generator told to write an **unfunny** joke first | Evaluator rejected it with feedback; the next attempt passed |
| Evaluator told to **be strict** | Kept rejecting and used up the limit |

**Lesson:** the loop needs both a recursion limit and a sensible grading prompt.

**Prompt chaining is not a form of evaluator-optimizer,** because chaining never feeds an evaluation back.

### Concurrency vs. Recursion Limit

| Setting | Controls |
|---|---|
| **`max_concurrency`** | How much can run in parallel |
| **`recursion_limit`** | How far a looping graph may run before stopping |

---

## 🍕 Mini-Project: Food Delivery Complaint Desk

This combines **parallel nodes, `Send`, `Command`, reducers and runtime context** in one graph, the kind of workflow you might be asked to design in an interview.

**The complaint:** *"My order FD2044 came with a squashed pizza and the garlic bread was missing."*

```mermaid
flowchart TD
    S(["START"]) --> R["read_complaint (LLM)"]
    R --> O["check_order"] & C["check_courier"] & H["check_history"]
    O & C & H --> P["plan_assessment"]
    P -.->|"Send, one per item"| A["assess_item"]
    P -.->|no items| D["decide"]
    A --> D
    D -.->|"Command"| AR["auto_refund"]
    D -.->|"Command"| MR["manager_review"]
    AR & MR --> E(["END"])
```

### The Data

The class used a Python stand-in for what would be a SQL database:

| Item | Detail |
|---|---|
| **Order FD2044** | Mayank, Napoli Pizza, 35 minutes late |
| **Items** | Pizza 320, garlic bread 120, tiramisu 180 |
| **Past refunds** | Mayank: 0. Sam (another customer): 3 |

*(Amounts as quoted in class, mostly as dollars.)*

### State

```python
from langgraph.graph import MessagesState

class ComplaintState(MessagesState):      # already has `messages`
    order_id: str | None
    items: list[str]
    checks: Annotated[list[str], add]
    assessment: Annotated[list[dict], add]
    refund: int
    decision: str

class ItemTask(TypedDict):                # input for one Send worker
    order_id: str
    item: str
```

**Tip:** for chat-style applications, start from `MessagesState`, because messages are already set up. The **user ID** would come from runtime context (the app already knows who is signed in); the **order ID** comes from the chat.

### Step 1: Read the Complaint

An LLM with **structured output** turns the message into an order ID and a list of damaged or missing items.

```python
# reader = llm.with_structured_output(Complaint); READER_PROMPT = your instructions
from langgraph.types import Overwrite

class Complaint(BaseModel):
    order_id: str | None = Field(default=None, description="The order ID")
    items: list[str] = Field(default_factory=list,
        description="Each damaged or missing item, short and lowercase")

def read_complaint(state: ComplaintState):
    c = reader.invoke([READER_PROMPT] + state["messages"])
    return {"order_id": c.order_id, "items": c.items,
            "checks": Overwrite([]), "assessment": Overwrite([])}
```

#### Why `Overwrite`?

`checks` and `assessment` have an **add reducer**, so returning an empty list **adds nothing** and the old entries stay. A second complaint in the **same thread** would still carry the first one's results and could be refunded again.

`Overwrite([])` **replaces** the value, so each complaint starts clean.

### Step 2: Three Checks in Parallel

| Node | Checks |
|---|---|
| **`check_order`** | Is the order real, and what was in it? |
| **`check_courier`** | Was it actually late? |
| **`check_history`** | How often has this customer ordered and been refunded? |

They are plain functions with ordinary edges. There is no reason to run them one after another.

### Step 3: One Assessment per Item

```python
def plan_assessment(state: ComplaintState):
    return {}                             # runs once all three checks are done

def fan_out_items(state: ComplaintState):
    if not state["items"]:
        return "decide"
    return [Send("assess_item", {"order_id": state["order_id"], "item": i})
            for i in state["items"]]

def assess_item(task: ItemTask):
    price = ORDERS[task["order_id"]]["items"].get(task["item"])
    if price is None:
        return {"assessment": [{"item": task["item"], "refund": 0,
                                "note": "not in this order"}]}
    return {"assessment": [{"item": task["item"], "refund": price,
                            "note": "refund"}]}
```

Checking against the real order stops someone claiming a refund for an item they never ordered, including through **prompt injection**. The exact rule sits in code, at a known place in the graph.

### Step 4: Decide With `Command`

```python
def decide(state: ComplaintState, runtime: Runtime[CustomerContext]
           ) -> Command[Literal["auto_refund", "manager_review"]]:
    ctx = runtime.context or CustomerContext()
    total = sum(a["refund"] for a in state["assessment"])
    limit = 800 if ctx.vip else 300
    goto = "auto_refund" if total <= limit else "manager_review"
    return Command(update={"refund": total}, goto=goto)
```

- **`auto_refund`** would call the payment gateway, and could ask where to send the money.
- **`manager_review`** could bring a person into the chat.
- VIPs get a **larger limit, not an unlimited one**.

### Wiring It Together

```python
# check_order, check_courier, check_history, auto_refund and manager_review
# are plain functions; see the notebook for their bodies.
g = StateGraph(ComplaintState, context_schema=CustomerContext)
for node in (read_complaint, check_order, check_courier, check_history,
             plan_assessment, assess_item, decide, auto_refund, manager_review):
    g.add_node(node)

g.add_edge(START, "read_complaint")
for check in ("check_order", "check_courier", "check_history"):
    g.add_edge("read_complaint", check)
g.add_edge(["check_order", "check_courier", "check_history"], "plan_assessment")
g.add_conditional_edges("plan_assessment", fan_out_items, ["assess_item", "decide"])
g.add_edge("assess_item", "decide")
g.add_edge("auto_refund", END)
g.add_edge("manager_review", END)
desk = g.compile()
```

### Test Each Node as You Go

A node is just a function, so call and check each one **before** assembling the whole graph.

### Results From the Demo

| Customer and complaint | Total | Result |
|---|---|---|
| Regular: pizza and garlic bread | 440 | Manager approval needed |
| Regular: garlic bread only | 120 | Refunded to wallet |
| VIP: pizza and garlic bread | 440 | Refunded to wallet |
| Sam: an item not in his order | 0 | "Not in this order" |
| Sam: lemonade missing | — | Refunded, despite 3 past refunds |

### Problems Seen and Fixed

| Problem | What was done |
|---|---|
| The model extracted an item name that didn't match the order, so the refund was 0 | **Improved the reader prompt** (with an example) instead of switching to a costlier model |
| LangSmith tracing kept failing | Left to fix later (likely the ID or keys in the environment) |

**Room for improvement noted in class:** friendlier wording when the refund is zero, and a firmer check using refund history.

### Seeing It Run
- **Streaming** the graph shows what each super-step wrote and where it routed.
- Running it as a **LangGraph server** lets you use **Studio** and **Agent Chat UI** without building your own front end, and try separate branches. (Agent Chat UI's repository is now archived.)

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Send, Command,<br/>context, patterns"] --> B["🔜 Checkpointers<br/>and persistence"]
    B --> C["📚 RAG project<br/>on AWS"]

    style B fill:#f59e0b,color:#fff
    style C fill:#22c55e,color:#fff
```

---

## 🔑 Key Pointers to Remember

- **`Send` = one node, many inputs, decided at runtime.**
- **A `Send` worker sees only what you send it.**
- **Shared keys written in parallel need a reducer.**
- **`Command` = update state and route together;** don't add a static edge to that node.
- **State changes; context doesn't.**
- **No context passed means `None`,** so add a fallback.
- **A router runs one path; an orchestrator runs them all.**
- **Evaluator-optimizer loops need a limit.**
- **`Overwrite` resets a key that has a reducer.**
- **Put exact rules in code,** and test nodes one at a time.
- **Try improving the prompt before paying for a bigger model.**

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Can we do MapReduce sequentially? | You could, but the number of inputs varies at runtime and it would be much slower. |
| Is it like a master-slave pattern? | It is described as orchestrator-worker (or MapReduce). |
| Is there a limit on parallel workers? | The algorithm itself sets none. |
| Is the fan-out function a node? | No, it is used as a conditional edge. |
| Can this be done in LangChain? | Not this way. `create_agent` gives one pre-built graph. |
| Must an `END` edge be added after `Command`? | No. A node with no outgoing edge finishes the run. |
| Can context be changed during a run? | No. Use a state variable if it must change. |
| Can we fetch customer status from an API? | Yes, and the logic can use it to decide the next step. |
| How did the punchline check decide? | It only looks for punctuation in the joke; a simple code rule. |
| What if the user doesn't give the order ID? | The graph could loop to ask for it. |
| Is LangGraph the only way to build these patterns? | No. Plain Python works, but you then manage state and flow yourself. |
| Are low-code tools such as n8n built on LangGraph? | Not necessarily. n8n's AI nodes use LangChain, and many tools predate LangGraph. |

---

## ✅ Action Items After This Class

- [ ] 📨 Run the word-count MapReduce and add more sentences
- [ ] 🎯 Build the `Command` graph and add `node_d`
- [ ] 🪪 Reproduce the missing-context error, then fix it with a fallback
- [ ] 🧩 Run the other workflow patterns yourself, especially evaluator-optimizer
- [ ] 🍕 Build the complaint desk and test each node separately
- [ ] 🧹 Submit a second complaint in the same thread, with and without `Overwrite`
- [ ] 🛠️ Fix the LangSmith tracing error and open the graph in Studio and Agent Chat UI
- [ ] 📝 Try the exercises at the end of the slides

---

*📝 Notes compiled from the teaching portion of the 13 December class transcript, "LangGraph: Send, Command, Runtime Context & Workflow Patterns," Agentic AI 3.0 Specialization, Krish Naik Academy.*
