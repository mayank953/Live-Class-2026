# Class 40 · Sat 5 Dec 2026 · LangGraph building blocks: state, nodes and edges

> A walk through notebook 1.2: how a LangGraph graph is built from state, nodes and edges, then compiled, run, looped and configured.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-05.vtt](../transcripts/2026-12-05.vtt) · **Recording:** 3 h 37 min · **Full notes:** [2026-12-05-langgraph-building-blocks.md](../notes/2026-12-05-langgraph-building-blocks.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Notebook 1.2: state, nodes, edges (`1.2_state_nodes_edges.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.2_state_nodes_edges.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.2_state_nodes_edges.ipynb) |
| Notebook | Notebook 1.1: why LangGraph (`1.1_why_langgraph.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) |
| Code | pyproject.toml and uv environment (`pyproject.toml`) | [open](../modules/08-langgraph/LangGraph-Notebooks/pyproject.toml) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/pyproject.toml) |
| Transcript | `2026-12-05.vtt` | [open](../transcripts/2026-12-05.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-05.vtt) |
| Notes | `2026-12-05-langgraph-building-blocks.md` | [open](../notes/2026-12-05-langgraph-building-blocks.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-12-05-langgraph-building-blocks.md) |

## What was taught

The class opened with housekeeping and a course roadmap, then a short recap of where LangGraph sits next to LangChain and Deep Agents. Mayank then worked through notebook 1.2 step by step: the state schema, nodes as plain functions, StateGraph, START and END, add_sequence, compile, invoke and stream (including stream version v1 versus v2), reducers, conditional edges, loops with the recursion limit, and config and runtime context passed to nodes. He closed the teaching with the edge types summary, path maps, conditional entry points, a mock LLM graph and graph drawing, followed by about 45 minutes of open questions.

## Main ideas

- A LangGraph graph has three parts: a shared state, nodes that are plain functions, and edges that decide what runs next.
- A node receives the whole state and returns only the keys it changed; without a reducer the last write wins.
- A graph must be compiled before it can be invoked or streamed, and compile catches missing nodes and a missing START edge.
- Reducers such as operator.add control how updates merge, for example appending to a list instead of replacing it.
- A routing function used in add_conditional_edges is edge logic, not a node; a path map translates its answer into a node name.
- A conditional edge can point back to the same node to make a loop, and the recursion limit stops runaway loops.
- Config (thread id, tags, recursion limit) and runtime context (for example a customer name) are passed to nodes without going into state.
- LangChain create_agent builds a LangGraph graph, so use LangGraph when you need extra steps, routing or control around agents.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:03:21](../transcripts/2026-12-05.vtt#L139) | Course roadmap | About half the course is done; RAG project, A2A, monitoring and other frameworks come next, and he urges learners to start interviewing now. |
| [00:17:31](../transcripts/2026-12-05.vtt#L854) | Recap: why LangGraph | Reviews LangGraph, LangChain, Deep Agents and LangSmith, create_agent as a graph, agent harness, and workflow versus agent. |
| [00:29:52](../transcripts/2026-12-05.vtt#L1404) | Notebook 1.2 and the three parts | Opens notebook 1.2 and introduces state, nodes and edges with the kitchen order-ticket analogy. |
| [00:36:09](../transcripts/2026-12-05.vtt#L1659) | Defining state | Order state as a TypedDict, with dataclass and Pydantic as alternatives. |
| [00:44:13](../transcripts/2026-12-05.vtt#L2004) | Nodes and StateGraph | Nodes as plain functions returning partial updates; add_node, unique names, reserved START and END. At 01:03:15 he also answers when to pick LangGraph over LangChain. |
| [00:52:06](../transcripts/2026-12-05.vtt#L2384) | Edges, START and END | Adds edges so the nodes connect, and shows the compile errors for an unknown node and a missing entry point. |
| [01:06:29](../transcripts/2026-12-05.vtt#L3024) | Compile, invoke, stream | Compiles the graph, runs invoke and stream, and traces how status goes from new to taken to cooking salad. |
| [01:17:33](../transcripts/2026-12-05.vtt#L3564) | add_sequence and stream v1 vs v2 | Shows the add_sequence shortcut, then the v1 and v2 stream formats (type, namespace, data). |
| [01:31:40](../transcripts/2026-12-05.vtt#L4194) | Reducers | Foo/bar example with operator.add, and a chat poll on the final value after running node B again. |
| [01:39:38](../transcripts/2026-12-05.vtt#L4569) | Conditional edges | route_order returns make_dessert or cook; use static edges or dynamic routing from a node, not both. |
| [01:55:07](../transcripts/2026-12-05.vtt#L4914) | Loops and recursion limit | After the break: counter loop with a conditional edge back to the same node, and a GraphRecursionError with limit 5. |
| [02:10:41](../transcripts/2026-12-05.vtt#L5659) | Config and runtime | Nodes that take RunnableConfig and Runtime, context_schema, async nodes, and a look at the official docs for both. |
| [02:29:26](../transcripts/2026-12-05.vtt#L6519) | Drawing the graph | The show_graph helper, PNG and Mermaid output, and why drawing helps on larger graphs. |
| [02:32:44](../transcripts/2026-12-05.vtt#L6684) | All edge types and path maps | Normal, sequence, entry point, conditional, path map, conditional entry point, end and loop edges in one view. |
| [02:48:27](../transcripts/2026-12-05.vtt#L7439) | Mock LLM graph and wrap-up | Rebuilds the docs hello-world graph with a mock LLM node; then announces extra December classes and a possible 4-hour next class. |
| [03:04:00](../transcripts/2026-12-05.vtt#L8194) | Open Q&A | Students ask about config versus runtime, when to use LangGraph, state versus chat history, and unrelated career and tooling questions. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:29:52](../transcripts/2026-12-05.vtt#L1404) | Notebook 1.2: state, nodes, edges | [`1.2_state_nodes_edges.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.2_state_nodes_edges.ipynb) | Main teaching file; run cell by cell for the whole class. |
| [00:19:02](../transcripts/2026-12-05.vtt#L909) | Notebook 1.1: why LangGraph | [`1.1_why_langgraph.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) | Shown briefly as the recap of the previous class (LangGraph family, agent loop, workflow versus agent). |
| [00:34:35](../transcripts/2026-12-05.vtt#L1604) | pyproject.toml and uv environment | [`pyproject.toml`](../modules/08-langgraph/LangGraph-Notebooks/pyproject.toml) | Environment set up with uv sync; a missing langgraph module error at 00:50:36 was fixed by fixing the environment. |
| [00:55:21](../transcripts/2026-12-05.vtt#L2509) | LangGraph Graph API documentation | not in the repo | Opened to show state, nodes, START/END and edge types; no URL was spoken or listed. |
| [01:30:03](../transcripts/2026-12-05.vtt#L4149) | Course GitHub repository (LangGraph notebooks) | not in the repo | He pushed updated notebooks during class after students said the repo file differed from the screen. |
| [00:48:59](../transcripts/2026-12-05.vtt#L2204) | Instructor's visual graph board | not in the repo | A local custom app that draws the graph as nodes and edges appear; he said it could not be shared as a link. |
| [02:13:48](../transcripts/2026-12-05.vtt#L5824) | RunnableConfig and Runtime reference docs | not in the repo | Opened to show the fields of config (recursion limit, max concurrency, tags) and runtime (context, store, stream writer, server info). |
| [02:29:26](../transcripts/2026-12-05.vtt#L6519) | LangGraph visualization docs | not in the repo | Shown for draw as PNG or Mermaid; the notebook show_graph helper uses the same idea. |
| [02:49:59](../transcripts/2026-12-05.vtt#L7504) | Google Colab | not in the repo | Mentioned only in passing (running notebooks one by one); no Colab was opened and no link was shared in the transcript. |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:26:45](../transcripts/2026-12-05.vtt#L1264) **In larger projects, is LangChain or LangGraph used?** Both are used; you move to LangGraph when you want more control and dependencies.
- [00:56:56](../transcripts/2026-12-05.vtt#L2564) **Can we make a loop between nodes?** Yes, but there is a limit on how many times the loop can run.
- [01:00:01](../transcripts/2026-12-05.vtt#L2699) **Does a node return only a dictionary, and can a common node update state anytime?** A node returns a dictionary of updates (he would check if newer versions allow more), and a node can update state at any time.
- [01:01:36](../transcripts/2026-12-05.vtt#L2789) **What happens to a node that is not connected by any edge?** It is just a function that never runs; the graph needs an entry point.
- [01:23:43](../transcripts/2026-12-05.vtt#L3814) **What do type and ns mean in stream v2?** Type says what kind of chunk it is and ns is the namespace, which matters once subgraphs are used.
- [02:04:28](../transcripts/2026-12-05.vtt#L5359) **Can several routes merge at one node before the end, and does that need separate state?** Yes they can merge, and there is a single shared state.
- [02:20:03](../transcripts/2026-12-05.vtt#L6069) **What is the difference between config and runtime, and what goes where?** Config holds run settings such as recursion limit and thread id; runtime carries run-specific information such as a customer name or the store.
- [02:40:44](../transcripts/2026-12-05.vtt#L7044) **Why is the routing function not shown as a node, and why use a path map?** It is edge logic, not a node. A path map lets a reusable function return a plain value that is mapped to a node name.
- [02:56:50](../transcripts/2026-12-05.vtt#L7844) **How to do impact analysis on a large legacy Java codebase using an MCP server and chunking?** Give the repo to a coding agent such as Claude Code with good context instead of heavy chunking; ask it for a flow chart first.
- [03:09:45](../transcripts/2026-12-05.vtt#L8614) **Can LangGraph be added to the earlier cross-exam project?** Yes; LangChain is a part of LangGraph, and LangGraph helps when you need checkpoints, steps before and after agents, or multi-agent control.
- [03:32:39](../transcripts/2026-12-05.vtt#L10079) **Is there any case where LangGraph should not be used?** It works anywhere but is extra complexity for a simple single agent, where LangChain is enough.
- [03:35:17](../transcripts/2026-12-05.vtt#L10194) **Does state mean the chat session history or context?** No. State is the schema you define for the values shared by all nodes; it is not the chat history.

## Assignments

- Run the LangGraph notebooks from the repo before class, starting with Foundations 1.2.
- Revise TypedDict, dataclass, Pydantic and LangChain runtime from earlier classes.
- Read the LangGraph Graph API documentation.
- Tell the mentor about any major concern with extra classes between Christmas and New Year.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:49:59](../transcripts/2026-12-05.vtt#L7504) | The class ended by rebuilding the mock LLM hello-world graph as the closing example. | The mock LLM graph was the last teaching item at 02:48:27, but the class continued for about 45 more minutes of open questions and a long closing talk. |
| [02:54:45](../transcripts/2026-12-05.vtt#L7759) | The Q&A section lists only questions asked during the teaching. | A long second Q&A from 02:54:45 is missing: legacy-code impact analysis with Claude Code, Claude certification timing (after 7 December), adding LangGraph to cross-exam, where LangGraph is needed (help desk, complaint desk, refund desk projects), config versus runtime again, and state versus chat history. |
| [00:00:14](../transcripts/2026-12-05.vtt#L4) | A Colab notebook link is listed at the top of the notes. | No Colab link was shown or shared in the transcript; the notebooks were run locally with uv and pushed to GitHub. |
| [00:12:45](../transcripts/2026-12-05.vtt#L619) | States the notebooks were updated during the class and gives the 1.2 file as the exact reference. | Correct, but the notes omit that students reported a path issue and that the repo file differed from the screen; he pushed the files at 01:30:03. |
| [02:07:30](../transcripts/2026-12-05.vtt#L5504) | The loop section shows only the counter example. | He also showed a second loop idea live: the route returns take_order again when the item is empty. |
| [02:40:44](../transcripts/2026-12-05.vtt#L7044) | Notes give the 'is route a node' question as edge logic with a diamond remark. | Accurate, but he also said the drawing cannot show route as a node because LangGraph itself draws it that way. |

## About the recording

- Transcript starts at 00:00:14 with a long non-teaching opening (start time, roadmap, recordings, hiring remarks); real teaching starts around 00:19:02.
- A break runs from about 01:45:50 to 01:55:07.
- Many lines are machine-garbled (Hindi-English mix, names misheard); the last 45 minutes are a mix of Hindi and English and some student questions are unclear.
- Recording ends at 03:37:18 with the sign-off; no truncation seen.

---

← [Class 39: Closing the CrossExam project, starting LangGraph](../classes/2026-11-29-closing-the-crossexam-project-starting-langgraph.md) · [All classes](../classes/README.md) · [Class 41: LangGraph foundations: help desk graph and tracing](../classes/2026-12-06-langgraph-foundations-help-desk-graph-and.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
