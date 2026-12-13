# 🧱 Class: LangGraph Building Blocks: State, Nodes & Edges
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 5 December 2026
**🧪 Collab Notebook:** [Colab Notebook]( https://colab.research.google.com/drive/1UKFHf-RubXHwh62SvgNO7PsWD38ivITi?usp=sharing)

---

## 📰 Quick Updates
- ⏰ **Classes start at 8 sharp from the next session.**
- 📅 **The next class may run for 4 hours.** Mayank is also considering extra classes in the week between Christmas and New Year, and asked anyone with a major concern to say so.
- 📓 **LangGraph notebooks are in the GitHub repository** (files were updated during the class). The expectation is that you run them before coming to class.
- 🖊️ **The visual board can't be shared as a link** because it runs on Mayank's local machine. He is looking for a way to share it. Its explanations are also written in the notebooks.
- 🏗️ **AI system design:** the separate course runs at night (IST). A live session of 8 to 9 hours on Thursday or Friday was being planned.
- 🎥 **Recordings:** if one won't play, try the Brave browser, then email support.

---
## Resources for the class
- LangGraph notebooks (Foundations folder, `1.2`: the building blocks) in the course GitHub repository
- LangGraph official documentation: Graph API, and the `Runtime` and `RunnableConfig` references
- LangChain course notes and recordings on runtime, `TypedDict`, dataclasses and Pydantic (for revision)
---

## 🧭 Where We Are: About Halfway Through the Course

The course is roughly **50% complete**.

**Covered so far:**
- What an agent is
- **LangChain** in depth
- **MCP** in depth, from architecture onwards
- Two projects: **Meridian AI** (in depth, including RAG) and **cross-exam** (built from a Forward Deployed Engineer angle)

**Still to come:**

```mermaid
flowchart LR
    A["🕸️ LangGraph<br/>(now)"] --> B["📚 RAG: advanced project<br/>(around mid-December)"]
    B --> C["🔗 A2A, monitoring,<br/>observability<br/>(by January)"]
    C --> D["🧰 Other frameworks,<br/>project-assisted"]
```

- **Other frameworks:** Claude and OpenAI Agent SDKs, ADK, CrewAI, AutoGen and others, using AWS and Azure.
- **Evaluation** (RAGAS and evaluation frameworks) comes with the RAG project.
- The course is expected to finish around **February or March**.

**Mayank's advice:** don't wait for the course to end. Revise, put the projects on your CV and start interviewing. Depth in one framework is what makes later frameworks easy to pick up; adding more topics isn't the advantage.

---

## 🔁 Quick Recap: Why LangGraph

| Layer | Role |
|---|---|
| **LangGraph** | The foundation: you can control and change anything |
| **LangChain** | Built on LangGraph. Prefabricated pieces that snap together with `create_agent` |
| **Deep Agents** | Built on top; mostly ready-made, with less to change |
| **LangSmith** | A separate tool to observe what is happening |

- **`create_agent` produces a LangGraph graph.** It is an agent loop: a model with tools and middleware around it.
- **Agent harness (harness engineering):** what you build around the model to get better work out of it. Models are now very close in ability, so the harness matters. Claude Code is an example that works well across Sonnet, Haiku, Opus and even third-party models.
- **Workflow vs. agent:** a workflow runs one step after another. An agent loops between the model and tools.
- **LangGraph lets you change the graph around the agentic loop,** which `create_agent` alone does not.

```mermaid
flowchart LR
    S(["START"]) --> P["Your steps before"]
    P --> M
    subgraph Loop["Agentic loop"]
        M["Model"] -->|"tool call"| T["Tools"]
        T --> M
    end
    M -->|"done"| Q["Your steps after"] --> E(["END"])
```

### LangChain or LangGraph?

Use **LangGraph** when you need multiple agents in sequence, functions that must run before or after them, or deterministic logic. The two **coexist**: every node is just a function, so a node can call `create_agent`. Async is **not** a reason to choose LangGraph, because LangChain supports it too.

---

## 🧩 The Three Building Blocks

| Block | What it is | Kitchen analogy |
|---|---|---|
| **State** | A shared snapshot of the application, usually a typed schema | The order ticket on the rail: everyone needs it and can write on it |
| **Node** | A function that reads state, does work and returns an update | A station: grill, pastry, packing |
| **Edge** | A fixed or conditional transition that decides the next node | The path that sends the ticket onward |

Nodes and edges are ordinary **graph** concepts from data structures (BFS, DFS, directed graphs). State is the part that is specific here.

**The plan:** define the state → write nodes → use `StateGraph` to add nodes and edges → compile → invoke or stream.

---

## 🛠️ Setting Up the Environment

The notebooks use **uv**. The dependencies are listed in `pyproject.toml`, so one command sets up the environment:

```bash
uv sync
```

Then select that environment in the notebook and run the helper cell first. No API key is needed for these examples.

---

## 🗒️ State: What the Graph Remembers

State is **one shared ticket that every node can read and write**. You describe its keys once, as a class. It can be:

| Option | When to use it |
|---|---|
| **`TypedDict`** | Preferred; typically faster than Pydantic |
| **`dataclass`** | Also preferred for performance |
| **Pydantic `BaseModel`** | When you need validation |

```python
# Code in these notes is written out from the spoken walkthrough;
# use the class notebooks as the exact reference.
from typing_extensions import TypedDict

class Order(TypedDict):      # one class, one line per key
    customer: str
    item: str
    status: str

order: Order = {"customer": "Mayank", "item": "salad", "status": "new"}
order["item"]                # "salad"
```

A `TypedDict` is only a type description. **At runtime the state is an ordinary Python dictionary**, so you read it with square brackets.

State holds business keys and values. It is also what **checkpoints** save and maintain. It is **not the same thing as the chat history or context**.

---

## ⚙️ Nodes: Plain Python Functions

A node **receives the whole state** and **returns a dictionary of only the keys it changed**. If nothing changed, it returns an empty one. Inside, it can do anything: call a model, a tool or an API, or just compute.

```python
def take_order(state: Order):
    return {"status": "taken"}

def cook(state: Order):
    return {"status": f"cooking {state['item']}"}
```

Because nodes are functions, you can build agents or a multi-agent setup inside them.

### Adding Nodes to the Builder

```python
from langgraph.graph import StateGraph

builder = StateGraph(Order)      # the builder is parameterised with the state schema
builder.add_node(take_order)     # no name given: the function name is used
builder.add_node("cook", cook)   # or give the name yourself

list(builder.nodes)              # ['take_order', 'cook']
```

**Rules:**
- Node names must be **unique**. Adding `cook` again raises an error.
- **`START` and `END` are reserved** and cannot be used as node names.
- A function that is never added and connected simply **never runs**.

---

## ↔️ START, END and Normal Edges

**`START`** is a virtual node that delivers the user input to the graph, and marks which node runs first. **`END`** is the terminal point.

```python
from langgraph.graph import START, END

builder.add_edge(START, "take_order")
builder.add_edge("take_order", "cook")
builder.add_edge("cook", END)
```

```mermaid
flowchart LR
    S(["START"]) --> A["take_order"] --> B["cook"] --> E(["END"])
```

Adding nodes alone leaves them unconnected. **Edges are what let execution and data move** from one function to the next.

### Errors Caught at Compile Time
- **An edge to a node you never added** (the class example used a `serve` node that didn't exist).
- **No edge from `START`:** the graph must have an entry point.

### Shortcut: `add_sequence`

For a straight line with no conditions, `add_sequence` adds the nodes **and the edges between them**:

```python
builder = StateGraph(Order)
builder.add_sequence([take_order, cook])
builder.add_edge(START, "take_order")
```

---

## ▶️ Compile, Invoke and Stream

A graph **must be compiled** before you can invoke or stream it. Compiling turns the builder (`StateGraph`) into a `CompiledStateGraph`, and structural mistakes surface here.

```python
graph = builder.compile()

start = {"customer": "Mayank", "item": "salad", "status": "new"}

graph.invoke(start)              # runs START to END, returns the final state

for chunk in graph.stream(start, stream_mode="updates", version="v2"):
    print(chunk)                 # one node's update at a time
```

| | What you see |
|---|---|
| **`invoke`** | Starting state in, final state out |
| **`stream`** | The same run, one node at a time |

### How the Status Changes

| Moment | `status` |
|---|---|
| Input | `"new"` |
| After `take_order` | `"taken"` |
| After `cook` | `"cooking salad"` |

The final result shows only `"cooking salad"` because, with no reducer, **the last write wins**. `customer` and `item` never change. Both `invoke` and `stream` end in the same final state.

### `version="v1"` vs. `version="v2"`

This is the **stream output format**, not the LangGraph version.

```python
# v1: just the node name and its update
{"take_order": {"status": "taken"}}

# v2: more information about each chunk
{"type": "updates", "ns": (), "data": {"take_order": {"status": "taken"}}}
```

- **`type`:** what kind of information this is.
- **`ns` (namespace):** where it came from. This becomes useful with **subgraphs**, to be covered later.
- **`data`:** the update itself.

The class normally uses **v2**.

---

## ➕ Reducers: How Updates Merge

By default, a returned key **replaces** the previous value. Sometimes you need to keep a history, so a **reducer** controls how each update merges into the current value. Each key can have its own.

```python
from operator import add
from typing_extensions import Annotated, TypedDict

class State(TypedDict):
    foo: int                           # no reducer: replaced
    bar: Annotated[list[str], add]     # operator.add: appended

def node_a(state: State):
    return {"foo": 1, "bar": ["A"]}

def node_b(state: State):
    return {"foo": 2, "bar": ["B"]}

builder = StateGraph(State)
builder.add_sequence([node_a, node_b])
builder.add_edge(START, "node_a")
graph = builder.compile()

graph.invoke({"foo": 0, "bar": ["start"]})
# {'foo': 2, 'bar': ['start', 'A', 'B']}
```

| Moment | `foo` | `bar` |
|---|---|---|
| Input | `0` | `["start"]` |
| After node A | `1` | `["start", "A"]` |
| After node B | `2` | `["start", "A", "B"]` |

**Without the reducer**, `bar` would have ended as just `["B"]`.

**Class check:** if node B is run once more in the visual demo, `foo` is still `2` and `bar` becomes `["start", "A", "B", "B"]`. `foo` does not depend on how long `bar` is.

The same idea applies to messages: with an add reducer on the key, **a node returns only the new message**, not the whole list. You can also write your own reducers. Understanding them well also helps you direct AI coding tools properly.

---

## 🔀 Conditional Edges

A **routing function** receives the current state, and **by default its return value is the name of the next node**. This is ordinary `if`/`else` logic.

```python
from typing import Literal

def make_dessert(state: Order):
    return {"status": f"preparing {state['item']}"}

def route_order(state: Order) -> Literal["make_dessert", "cook"]:
    if "dessert" in state["item"]:
        return "make_dessert"
    return "cook"

builder = StateGraph(Order)
builder.add_node(take_order)
builder.add_node(cook)
builder.add_node(make_dessert)

builder.add_edge(START, "take_order")
builder.add_conditional_edges("take_order", route_order)
builder.add_edge("cook", END)
builder.add_edge("make_dessert", END)
graph = builder.compile()
```

```mermaid
flowchart TD
    S(["START"]) --> T["take_order"]
    T -.->|"item contains 'dessert'"| D["make_dessert"]
    T -.->|"otherwise"| C["cook"]
    D --> E(["END"])
    C --> E
```

| `item` | Node that runs |
|---|---|
| `"salad"` | `cook` |
| `"dessert box"` | `make_dessert` |

- **`Literal`** states which values the function can return.
- The routing logic can be as dynamic as your code: more branches, variables and so on. Learn the simple version first.
- **A routing function is edge logic, not a node.** It is passed to `add_conditional_edges`, never to `add_node`, so it doesn't appear as a box in the graph.
- **From one node, use either static edges or dynamic routing.** Mixing them can run both paths.

---

## 🔂 Loops and the Recursion Limit

A conditional edge can route **back to the same node**, which creates a loop.

```python
class Counter(TypedDict):
    n: int

def increment(state: Counter):
    return {"n": state["n"] + 1}

def keep_going(state: Counter) -> Literal["increment", "__end__"]:
    return "increment" if state["n"] < 3 else END

builder = StateGraph(Counter)
builder.add_node(increment)
builder.add_edge(START, "increment")
builder.add_conditional_edges("increment", keep_going)
graph = builder.compile()

graph.invoke({"n": 0})   # 1, 2, 3, then END
```

```mermaid
flowchart LR
    S(["START"]) --> I["increment"]
    I -.->|"n < 3"| I
    I -.->|"otherwise"| E(["END"])
```

### Guarding Against Endless Loops

If the condition is `n < 100` but the **recursion limit is 5**, the run stops with a **`GraphRecursionError`** saying the limit was reached without hitting a stop condition. The limit is set in the config when you invoke:

```python
graph.invoke({"n": 0}, config={"recursion_limit": 5})
```

---

## 📥 What Else a Node Can Receive

Nodes cannot talk to each other directly; they communicate through **state**. Besides state, a node can also receive:

| Argument | What it carries |
|---|---|
| **`state`** | The graph state |
| **`config`** (`RunnableConfig`) | Run settings such as `thread_id`, tags, metadata, callbacks, recursion limit, max concurrency, run ID and `configurable` values |
| **`runtime`** (`Runtime`) | Runtime context, store, stream writer, heartbeat, previous return value, execution info, server info and control |

### Why Context Is Separate From State

**Runtime context passes dependencies into nodes without putting them into graph state.** A customer name that stays the same for the whole run doesn't need to clutter the state.

```python
from dataclasses import dataclass
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime

@dataclass
class Context:
    customer: str

def with_config(state: Order, config: RunnableConfig):
    print(config["configurable"]["thread_id"], config.get("tags"))
    return {}

def with_runtime(state: Order, runtime: Runtime[Context]):
    return {"status": f"cooking for {runtime.context.customer}"}

builder = StateGraph(Order, context_schema=Context)
builder.add_sequence([with_config, with_runtime])
builder.add_edge(START, "with_config")
graph = builder.compile()

graph.invoke(
    {"customer": "Mayank", "item": "salad", "status": "new"},
    config={"configurable": {"thread_id": "order-1"}, "tags": ["demo"]},  # example values
    context=Context(customer="Mayank"),
)
```

- **Config** is about how the run is executed. **Runtime** carries information specific to this run.
- These are types **LangGraph defines**; you use whichever values you need. Basic work may never touch most of them, but real applications do.
- They are the same `runtime` and `config` seen in **LangChain agents and middleware**, because those agents are built on LangGraph.
- Nodes can be **sync or async** functions. The thread ID matters more in async use, and the graph can be invoked asynchronously (`await graph.ainvoke(...)`).

---

## 🖼️ Visualising the Graph

The notebooks define a `show_graph` helper at the start and reuse it. LangGraph can draw a graph as a **PNG** or as **Mermaid** text:

```python
print(graph.get_graph().draw_mermaid())   # Mermaid source
graph.get_graph().draw_mermaid_png()      # PNG image
```

Larger graphs are hard to follow from code alone, so seeing the drawing helps you understand how they will execute.

> ⚠️ **Version note:** much online content covers the older **v0** style. The class follows **LangChain and LangGraph v1**.

---

## 🗺️ All the Edge Types in One Picture

| Edge type | How it is written | What it does |
|---|---|---|
| **Normal** | `add_edge("take_order", "check")` | Always goes to the next node |
| **Sequence** | `add_sequence([...])` | Adds several nodes and their edges at once |
| **Entry point** | `add_edge(START, "take_order")` | Fixes the first node |
| **Conditional** | `add_conditional_edges(node, route)` | The function returns the next node |
| **Conditional + path map** | `add_conditional_edges(node, route, {...})` | The function returns a label, mapped to a node |
| **Conditional entry point** | `add_conditional_edges(START, route)` | Chooses the first node, e.g. take, modify or delete an order |
| **End** | `add_edge("cook", END)`, or a route returns `END` | Finishes the run |
| **Loop** | A conditional edge back to an earlier node | Repeats until the condition changes |

The **`Command`** function, which also controls flow, comes later.

### Path Maps: Translating Decisions Into Destinations

A **path map** is a dictionary from the routing function's answer to a node name, like a traffic signal that directs execution.

```python
def route(state: Order) -> str:
    return "sweet" if "dessert" in state["item"] else "main"

builder.add_conditional_edges(
    "check",
    route,
    {"main": "cook", "sweet": "make_dessert"},
)
```

```mermaid
flowchart LR
    C["check"] -.->|"main"| K["cook"]
    C -.->|"sweet"| D["make_dessert"]
```

**Why use it?** A function may be reused in several places. A check such as "was this refunded?" should simply answer that question. Rewriting it to return node names would be overkill, so the path map does the translation. It is **optional** when the router already returns exact node names.

---

## 👋 Closing Example: Mock LLM Graph

The class ended by rebuilding the documentation's hello-world graph, covering all the parts together:

```python
from langgraph.graph import StateGraph, MessagesState, START, END

def mock_llm(state: MessagesState):
    return {"messages": [{"role": "ai", "content": "hello world"}]}

builder = StateGraph(MessagesState)
builder.add_node(mock_llm)
builder.add_edge(START, "mock_llm")
builder.add_edge("mock_llm", END)
graph = builder.compile()   # must compile before running

graph.invoke({"messages": [{"role": "user", "content": "hi"}]})
```

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ State, nodes, edges,<br/>reducers, loops"] --> B["🔜 Command, subgraphs,<br/>human-in-the-loop,<br/>control flow and patterns"]
    B --> C["🎧 Help desk project<br/>on LangGraph"]

    style B fill:#f59e0b,color:#fff
    style C fill:#22c55e,color:#fff
```

**Parallel execution** will also be covered. Run the notebooks and read the official documentation so that class time can go further.

---

## 🔑 Key Pointers to Remember

- **State, nodes, edges:** state is the shared record, nodes do the work, edges decide what runs next.
- **A node gets the whole state and returns only what changed.**
- **Without a reducer a key is replaced;** with one, values are combined.
- **Node names are unique,** and `START` and `END` are reserved.
- **Compile before invoking or streaming.**
- **`invoke` gives the final state; `stream` shows each step.**
- **A routing function is an edge, not a node.**
- **Don't mix static edges and conditional routing from the same node** unless you want both paths to run.
- **Every loop needs a stop condition;** the recursion limit is the safety net.
- **Keep run-specific dependencies in runtime context,** not in state.
- **`create_agent` builds a LangGraph graph,** so LangChain and LangGraph work together.
- **Understand the simple version first,** then build the advanced one.

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Which is used in larger projects, LangChain or LangGraph? | Both. Move to LangGraph when you need more control. |
| Can we do agent-to-agent in LangChain? | It is supported, but A2A is its own topic, to be covered later. |
| Should we choose LangGraph for async work? | No. LangChain functions can run asynchronously too. |
| Why create state explicitly if LangChain seemed to remember it? | State is what gets maintained and checkpointed. LangChain had it too. |
| Can we create a loop between nodes? | Yes, with a limit on how long it can run. |
| Can one common node update the state? | Yes, that is a valid graph. |
| What must a node return? | A dictionary of updates. Mayank said he would check whether newer versions allow other formats. |
| What happens to a node with no edges? | It is just a function that is never executed. |
| Is an edge to `END` mandatory? | Mayank thought the last node works without it, but the graph must have an entry point. |
| How do we decide the attributes of the state? | It becomes clearer by building projects. |
| Does invoke or stream perform better? | It makes no real difference here; the same graph runs. |
| Can node B run without node A? | Yes, if the graph is built that way; you can leave a node out. |
| Is a conditional edge like MapReduce? | No, they are different. |
| Can several routes merge at one node (e.g. "garnish") before the end? Is the state separate? | Yes, they can merge. There is one state, not separate ones. |
| Is `add_sequence` the same as calling `add_edge` repeatedly? | It is a shortcut: it adds the nodes and connects them for you. |
| Why isn't the routing function shown as a node? Could it be a diamond? | It is edge logic. The drawings follow how LangGraph itself renders graphs. |
| Why draw the graph at all? | A long graph is hard to picture from code, much like using a flowchart. |
| Is LCEL still commonly used? | Mayank's view: hardly at all in the latest version. |
| Is LangChain faster than LangGraph? | No. It is faster to **learn**; it runs on LangGraph. |
| Where does LangGraph beat LangChain in real use? | Routing, steps before and after agents, and conditional multi-agent calls. |

---

## ✅ Action Items After This Class

- [ ] 📓 Run the LangGraph notebooks yourself, starting with the foundations (`1.2`)
- [ ] 🧱 Build the order graph from scratch: state, two nodes, edges, compile, `invoke` and `stream`
- [ ] ➕ Run the reducer example with and without `operator.add` and compare the results
- [ ] 🔀 Add a conditional edge, then repeat it with a path map
- [ ] 🔂 Build the counter loop and trigger a `GraphRecursionError` on purpose
- [ ] 📥 Pass a `thread_id` through config and a customer name through runtime context
- [ ] 📖 Read the Graph API documentation
- [ ] 🔁 Revise `TypedDict`, dataclasses, Pydantic and LangChain runtime

---

*📝 Notes compiled from the teaching portion of the 5 December class transcript, "LangGraph Building Blocks: State, Nodes & Edges," Agentic AI 3.0 Specialization, Krish Naik Academy.*
