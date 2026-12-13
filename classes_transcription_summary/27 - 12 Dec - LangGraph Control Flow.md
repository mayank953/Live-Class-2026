# 🔗 LangGraph Control Flow: Super-steps, Parallel Branches, Reducers, Joins & Conditional Routing
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~2 hours 50 minutes | **📅 Session:** 12 December 2026

---

## 📰 Quick Updates
- 📄 **Presentation PDFs are shared** (six of them, in the course repository, so a `git pull` fetches them). They hold the slides and code but are not interactive; Mayank is working on hosting the full interactive version.
- 🧪 **Do the Cross Exam project.** Mayank rates it above Meridian because it is much closer to real-world work: it is modelled on a real PwC project and approached from a forward deployed engineer's point of view. It is difficult by design.
- 📓 **Revise the shared notebooks before class.** All LangGraph code and explanations were given in advance, and he sees that most learners are not opening them.
- 🎥 The system design live session from the previous day is to be uploaded to his channel in a day or two.

---
## Resources for the class
- LangGraph docs: **Graph API** (super-steps, reducers)
- LangGraph docs: **control flow** (branches, `defer`, `max_concurrency`, `Send`, `Command`)
- LangGraph notebooks (control flow) and the presentation PDFs in the course repository
---

## 🧭 Where We Are: From Foundations to Control Flow

The last class covered how a basic LangGraph graph works. Today starts the **control flow** part: how to decide the shape of execution.

1. **Sequences and super-steps:** how LangGraph actually runs a graph.
2. **Parallel branches and reducers:** what happens when nodes write at the same time.
3. **Three ways to join branches,** which change how often a node runs.
4. **Conditional branching:** routing to one node, or several, at runtime.

`Send` (start one worker per item, when the count is only known at runtime) and `Command` (update and route in one step) were previewed and come next.

LangGraph is far more powerful than using LangChain alone, and it is widely used in industry for complex use cases. Mayank's method throughout: **don't guess how a graph behaves, run it.**

---

## ➡️ Sequences: A Quick Refresher

With no reducer on a state key, each node's return value simply **replaces** what was there.

```python
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START

class State(TypedDict):
    value_1: str
    value_2: int

def step_1(state: State):
    return {"value_1": "a"}

def step_2(state: State):
    return {"value_1": f"{state['value_1']} b"}

def step_3(state: State):
    return {"value_2": 10}

builder = StateGraph(State).add_sequence([step_1, step_2, step_3])
builder.add_edge(START, "step_1")
graph = builder.compile()

graph.invoke({"value_1": "c"})   # {'value_1': 'a b', 'value_2': 10}
```

The input `"c"` is overwritten by `"a"`, then extended to `"a b"`, and finally `value_2` is set to 10. `add_sequence` is the shorthand for adding the nodes and the edges between them one by one.

---

## 🧩 The Core Idea: LangGraph Runs in Super-steps

LangGraph runs graphs by **message passing**, in the style of Google's **Pregel** system. Execution advances in discrete **super-steps**.

- **Nodes that run in parallel share one super-step.**
- **Nodes that run in sequence use separate super-steps.**
- A node becomes **active** when it receives input on an incoming edge.
- Everything that is ready in a round runs together; **writes are applied when the round ends**, then the next round starts.
- A node with no pending messages becomes inactive. The run ends when every node is inactive and no message is in transit.

**Kitchen analogy:** one round at a time, every station holding a ticket cooks; the results go on the ticket together at the end, and then whoever now has the ticket cooks next.

```mermaid
flowchart LR
    subgraph S1["Super-step 1"]
        A["A"]
    end
    subgraph S2["Super-step 2 (parallel)"]
        B["B"]
        C["C"]
    end
    subgraph S3["Super-step 3"]
        D["D"]
    end
    A --> B
    A --> C
    B --> D
    C --> D
```

"Super-step" is just LangGraph's term for a step. The heavier vocabulary exists because graphs can become very complex, with many things happening in one step, including subgraphs.

---

## 🔬 Watching the Rounds: What Each Node Sees

```python
import operator
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    aggregate: Annotated[list, operator.add]   # values are appended

def a(state: State):
    print(f'Adding "A" to {state["aggregate"]}')
    return {"aggregate": ["A"]}

# b, c and d are identical, adding "B", "C" and "D"

builder = StateGraph(State)
builder.add_node(a)
builder.add_node(b)
builder.add_node(c)
builder.add_node(d)
builder.add_edge(START, "a")
builder.add_edge("a", "b")
builder.add_edge("a", "c")
builder.add_edge("b", "d")
builder.add_edge("c", "d")
builder.add_edge("d", END)
graph = builder.compile()

graph.invoke({"aggregate": []})
```

```text
Adding "A" to []
Adding "B" to ['A']
Adding "C" to ['A']
Adding "D" to ['A', 'B', 'C']
```

**B and C both receive only `['A']`.** They are in the same super-step, so neither sees the other's output. D runs only after both have finished, and receives everything.

To draw the graph, the class used a `show_graph` helper; a PNG is an option when Mermaid output does not open.

### Experiments Run Live

| Change | Result |
|---|---|
| Add `time.sleep(5)` to B | B and C still receive the same state; D waits for both; the result is still A, B, C, D |
| Change the order in which nodes and edges are added | The result stayed A, B, C, D |
| Rename C to something like `C2` | The relative order stayed the same |
| Add node E after C | D and E run in the same super-step and both see A, B, C |

On what decides the order of B's and C's writes: it does **not** depend on which node finishes first. Mayank was not certain of the exact rule (he thought it might depend on the version) and said he would check and confirm.

One practical consequence: **a slow node holds up the whole round**, so everything downstream waits for it.

### Unlearn Your Intuition

Many people expect "C finished first, so the graph should carry on from C". It does not. If you have worked with graphs in DSA, don't assume the same behaviour here: **adjust your logic to how LangGraph defines execution,** not the other way round.

---

## ⚠️ Parallel Writes Need a Reducer

### Without a Reducer

```python
class State(TypedDict):
    results: list          # plain list, no reducer

def lookup_order(state: State):
    return {"results": ["order found"]}

def lookup_rider(state: State):
    return {"results": ["rider found"]}
```

Running both in parallel fails:

```text
InvalidUpdateError: At key 'results': Can receive only one value per step.
Use an Annotated key to handle multiple values.
```

You might expect "the last one to finish wins". **LangGraph does not work that way.** Two values arrive for one key in the same super-step, and you must say how to combine them. This keeps results **deterministic**, which matters greatly once graphs get complex.

### With a Reducer

```python
class State(TypedDict):
    results: Annotated[list, operator.add]
```

Now both values are combined, and the result holds "order found" and "rider found".

### Alternative: Separate Keys

If each node writes to its **own** key (say `results` and `results_2`), there is no conflict and no reducer is needed. The problem arises only when parallel nodes update the **same** key.

### A Super-step Is All or Nothing

A super-step is **transactional**: if any branch raises an error, **none** of that super-step's updates are applied to state.

```mermaid
flowchart TD
    P["Two parallel nodes write the same key"] --> Q{"Reducer defined?"}
    Q -->|"No"| X["❌ InvalidUpdateError<br/>nothing from this round is applied"]
    Q -->|"Yes"| Y["✅ Values combined,<br/>state updated once"]

    style X fill:#fecaca,stroke:#ef4444
    style Y fill:#dcfce7,stroke:#22c55e
```

### What a Reducer Is

A reducer is a **binary function**: the left argument is the current value in state, the right is the update a node returned for that key. There are default reducers, and you can write **custom** ones (for example, to get "overwrite" behaviour).

---

## 🔀 Fan-out, Fan-in and Three Ways to Join

- **Fan-out:** one node splits into several branches.
- **Fan-in:** the branches combine again.

So far each branch was one step long. Adding **B2** after B makes the branches **uneven**, and then *how you join* decides **how often D runs**.

```mermaid
flowchart TD
    S(["START"]) --> A["A"]
    A --> B["B"]
    A --> C["C"]
    B --> B2["B2"]
    B2 --> D["D (join)"]
    C --> D
    D --> E(["END"])

    style D fill:#f59e0b,color:#fff
```

One piece of code covers all three, switched by a `join` variable. This is why the `if`/`else` is there.

```python
def build(join: str):                       # "separate", "list" or "defer"
    builder = StateGraph(State)
    builder.add_node(a)
    builder.add_node(b)
    builder.add_node(b2)
    builder.add_node(c)
    builder.add_node(d, defer=(join == "defer"))
    builder.add_edge(START, "a")
    builder.add_edge("a", "b")
    builder.add_edge("a", "c")
    builder.add_edge("b", "b2")
    if join == "list":
        builder.add_edge(["b2", "c"], "d")  # ONE edge from a list of nodes
    else:
        builder.add_edge("b2", "d")         # two separate edges
        builder.add_edge("c", "d")
    builder.add_edge("d", END)
    return builder.compile()

for join in ["separate", "list", "defer"]:
    print(join, build(join).invoke({"aggregate": []}))
```

### First, the Surprise: What B2 Sees

In all three cases **B2 receives A, B and C**, even though there is no edge from C to B2. B and C form one super-step, their updates are applied together at its end, and B2 runs in the **next** super-step, reading the updated state.

### 1️⃣ Separate Edges (`defer=False`): D Runs Twice

| Super-step | Runs | State each node receives |
|---|---|---|
| 1 | A | empty |
| 2 | B, C | A |
| 3 | B2, D (triggered by C) | A, B, C |
| 4 | D (triggered by B2) | A, B, C, B2, D |

Final result: `A, B, C, B2, D, D`. D is not waiting for anything, so it runs **once for every round in which a branch reaches it**.

### 2️⃣ One List Edge (`defer=False`): D Runs Once

`add_edge(["b2", "c"], "d")` creates a **single edge from a list of nodes**, so D waits until both have run.

Final result: `A, B, C, B2, D`.

Mayank's analogy: with separate edges you make separate calls to D; with a list edge you hold **one conference call**.

### 3️⃣ Separate Edges with `defer=True`: D Runs Once

The edges are separate again, but **D itself waits until all pending tasks have finished**, so it waits for the longer branch.

Final result: `A, B, C, B2, D`.

### The Comparison

| Join | Edges into D | `defer` | Times D runs | What does the waiting |
|---|---|---|---|---|
| Separate | Two | `False` | **2** | Nothing |
| List | One (from a list) | `False` | **1** | The edge |
| Defer | Two | `True` | **1** | The node |

The drawn graph looks **the same** even when the behaviour differs, so the picture alone is not a reliable guide.

### List Edge vs. `defer`: Same Output, Not the Same Thing

- The docs say that when **every branch always runs**, you can use a list-form edge instead of `defer=True`.
- `add_edge` with a list is **not shorthand** for separate `add_edge` calls; the two forms behave differently.
- With `defer`, the **node** waits and the branches stay separate. With a list, there is **one edge**.
- In practice graphs are usually written with separate edges, so **`defer=True` is what you will mostly use**.

### When Do You Want Which?

- **Wait for everything** (defer or list) when the join needs all results together.
- **Run once per branch** (separate edges) when each result should be acted on as soon as it is ready. Example: cook a burger, a dosa and a biryani, then deliver. Each dish should go out when it is done, so `defer` is **false**. One could argue for waiting if they are for the same table; that is logic you would add, for instance by order ID.
- The same choice decides things like whether to send one notification or several.

### Why So Much Depth?

Mayank built this comparison himself because one line in the documentation, that the two forms behave differently, was not explained clearly. He uses this graph as an interview question and said no candidate has answered it correctly so far. When the wording of the docs confuses you, **run the code and read what it does.**

---

## 🌿 Conditional Branching: Routing at Runtime

If the path should depend on state, use `add_conditional_edges`. Dashed edges in the drawing are conditional routes.

### Route to One Node

```python
from typing import Literal

class BranchState(TypedDict):
    aggregate: Annotated[list, operator.add]
    which: str

# a, b and c add "A", "B" and "C" to aggregate, as before

def route(state: BranchState) -> Literal["b", "c"]:
    return state["which"]

builder = StateGraph(BranchState)
builder.add_node(a)
builder.add_node(b)
builder.add_node(c)
builder.add_edge(START, "a")
builder.add_conditional_edges("a", route)
builder.add_edge("b", END)
builder.add_edge("c", END)
graph = builder.compile()

graph.invoke({"aggregate": [], "which": "c"})   # A, then C
graph.invoke({"aggregate": [], "which": "b"})   # A, then B
```

### Route to Several Nodes at Once

The routing function can return **a sequence of node names**. Those nodes run in parallel, in one super-step: a fan-out decided at runtime.

```python
from typing import Sequence

def route_many(state: BranchState) -> Sequence[str]:
    if state["which"] == "cd":
        return ["c", "d"]
    return ["b", "c"]

# A fresh graph with a fourth node, d
builder = StateGraph(BranchState)
for node in [a, b, c, d]:
    builder.add_node(node)
builder.add_edge(START, "a")
builder.add_conditional_edges("a", route_many, ["b", "c", "d"])   # all possible targets
for name in ["b", "c", "d"]:
    builder.add_edge(name, END)
multi = builder.compile()

multi.invoke({"aggregate": [], "which": "cd"})   # A, then C and D
multi.invoke({"aggregate": [], "which": "bc"})   # A, then B and C
```

```mermaid
flowchart TD
    S(["START"]) --> A["A"]
    A -. "which = bc" .-> B["B"]
    A -.-> C["C"]
    A -. "which = cd" .-> D["D"]
    B --> E(["END"])
    C --> E
    D --> E
```

| `which` | Nodes that run after A |
|---|---|
| `"cd"` | C and D |
| `"bc"` | B and C |

The graph shows all three possible branches; which ones are active is decided at runtime. The same pattern appears in the order project, where checking the order, the courier and the history feed into an assessment.

---

## 🚦 Limiting Parallelism: `max_concurrency`

You can cap how many nodes run at once. Pass it as a **top-level config** key when invoking, **not** under `configurable`.

```python
graph.invoke({"aggregate": [], "which": "bc"}, {"max_concurrency": 1})
```

The output does not change, only how many nodes run at the same time. By default as much as possible runs in parallel. Mayank has never needed it, but you should know it exists.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Super-steps, reducers,<br/>joins, conditional routing"] --> B["🔜 Send and Command"]
    B --> C["💾 Memory:<br/>checkpointers and stores"]

    style B fill:#f59e0b,color:#fff
    style C fill:#22c55e,color:#fff
```

- **`Send`:** each send names a target node and passes it that invocation's input, so you can run one worker per item.
- **`Command`:** update state and route in the same step.
- **Checkpointers** (such as the in-memory saver) let state be saved between runs using a thread ID, and **stores** hold longer-term data. Both were seen in the LangChain classes and will be covered under memory.

---

## 🔑 Key Pointers to Remember

- **Execution happens in super-steps.** Parallel nodes share one; sequential nodes get one each.
- **Nodes in the same super-step see the same input state** and never each other's output.
- **Writes are applied when the round ends.**
- **Parallel writes to the same key need a reducer,** otherwise you get `InvalidUpdateError`.
- **A super-step is all or nothing:** one failing branch means none of its updates are applied.
- **Separate edges into a join can run it more than once** when branches have different lengths.
- **A list edge is one edge from many nodes;** it is not shorthand for separate edges.
- **`defer=True` makes the node wait** for all pending tasks.
- **Conditional edges can return one node or several.**
- **`max_concurrency` limits parallel nodes** and goes at the top level of the config.
- **LangGraph does not behave how you feel it should.** Verify with code.

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Why does LangGraph talk about super-steps? | It is simply its term for each step of execution; graphs can get complex enough to need precise vocabulary. |
| Is this like DSA graph traversal? | No. Don't carry DSA assumptions over. |
| If B sleeps, will C's branch move ahead? | No. The next super-step starts only after the whole current one finishes. |
| With separate keys for the two lookups, would the error go away? | Yes. The conflict is only when parallel nodes update the same key. |
| Can't the last node to finish simply win? | Not by default. You would have to define that behaviour with your own reducer. |
| Which reducers are available besides `operator.add`? | There are default reducers, and you can write custom ones. |
| Must a key written by parallel nodes always have a reducer? | Yes, otherwise LangGraph raises an error. |
| What are fan-out and fan-in? | Splitting into several branches, and combining them again. |
| Why is B2 given A, B and C when it has no edge from C? | B and C are one super-step, so both updates are in state before B2 runs. |
| If `defer` is false, shouldn't B2 run without waiting for a slow C? | No. A learner argued it should, based on the docs. Mayank held that B2 starts only after the B–C super-step completes, which is what the code showed, and invited the learner to test it. `defer` affects only the node it is set on (D here). |
| Why have `defer` if a list edge gives the same result? | They work differently (the node waits vs. a single edge). With graphs written as separate edges, `defer` is the usual choice. |
| What is a checkpoint? | Saving state between runs; covered in the memory part. |

---

## ✅ Action Items After This Class

- [ ] 🔬 Run the A, B, C, D graph yourself, add a sleep to B, then to C, and note what each node receives
- [ ] ⚠️ Reproduce the `InvalidUpdateError`, then fix it with a reducer and, separately, with two keys
- [ ] 🔀 Run all three joins and predict the output before each run
- [ ] 🧪 Rename nodes and reorder edges, and see whether the order of results changes
- [ ] 🌿 Build the conditional graph that routes to one node, then to several
- [ ] 🚦 Try `max_concurrency` and compare run times with sleeping nodes
- [ ] 📖 Read the control flow and Graph API docs alongside the notebooks
- [ ] 👀 Look ahead at `Send` and `Command`

---

*📝 Notes compiled from the teaching portion of the 12 December 2026 class transcript, Agentic AI 3.0 Specialization, Krish Naik Academy.*
