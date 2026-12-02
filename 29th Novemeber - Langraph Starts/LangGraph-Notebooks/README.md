# LangGraph notebooks

These are the class notebooks for the 5–6 hour LangGraph course, one folder per module. Each notebook covers one topic in detail:
- the docs quoted word for word, with links;
- Mermaid diagrams;
- step-by-step explanations and runnable code;
- ⚠️ gotchas shown with their real errors;
- exercises with solutions;
- a self-check at the end.

The running app is **FoodieDesk**, a food-delivery support desk (customer Mayank, order FD-2041). It enters once the concepts are clear.

| Module | Notebook | What it covers |
|---|---|---|
| **1 · Foundations** | `01-foundations/1.1_why_langgraph.ipynb` | what LangGraph is, where it fits, why, workflows vs agents, key words |
| | `01-foundations/1.2_state_nodes_edges.ipynb` | the five steps, builder vs compiled, partial updates, reducers (overwrite, append, your own, `add_messages`), conditional edges, loops, recursion limit, drawing graphs |
| | `01-foundations/1.3_agent_from_raw_parts.ipynb` | the docs' Quickstart agent by hand, `ToolNode` + `tools_condition`, `create_agent` as a graph |
| | `01-foundations/1.4_project_help_desk.ipynb` | **project**: FoodieDesk Help Desk v1, run in the notebook, LangSmith, Studio and Agent Chat UI |
| **2 · Control flow and patterns** | `02-control-flow/2.1_parallel_branches.ipynb` | sequences, super-steps, fan-out/fan-in, parallel writes and reducers, failing branches, three ways to join, multi-route branching, `max_concurrency` |
| | `02-control-flow/2.2_send_and_command.ipynb` | `Send` map-reduce, what a worker sees, `Command(update, goto)`, why `Command[Literal[...]]` matters, choosing the right tool |
| | `02-control-flow/2.3_runtime_context.ipynb` | `context_schema`, `Runtime`, state vs context vs config, the missing-context gotcha, `execution_info` |
| | `02-control-flow/2.4_workflow_patterns.ipynb` | prompt chaining, parallelization, routing, orchestrator-worker, evaluator-optimizer (the docs' examples, run) |
| | `02-control-flow/2.5_project_complaint_desk.ipynb` | **project**: FoodieDesk Complaint Desk: parallel checks, `Send` per item, `Command`, VIP limit from context |
| **3 · Memory and streaming** | `03-memory-streaming/3.1_threads_and_checkpoints.ipynb` | checkpointers, threads, `get_state` / `get_state_history`, `update_state`, durability, `SqliteSaver` |
| | `03-memory-streaming/3.2_short_term_memory.ipynb` | trimming, deleting with `RemoveMessage`, summarizing long chats |
| | `03-memory-streaming/3.3_long_term_memory.ipynb` | stores, namespaces, semantic search, `runtime.store` in a graph, memory types |
| | `03-memory-streaming/3.4_streaming.ipynb` | stream modes (`updates`, `values`, `custom`, `messages`), `get_stream_writer`, token filtering |
| | `03-memory-streaming/3.5_project_memory_desk.ipynb` | **project**: FoodieDesk Memory Desk: thread memory, customer preferences in a store, summaries, streamed progress |
| **Human-in-the-loop, time travel, fault tolerance** | `04-hitl-time-travel/4.1_interrupts.ipynb` | `interrupt()`, `Command(resume)`, the node re-runs, `GraphOutput`, `response_schema`, parallel interrupts, static breakpoints |
| | `04-hitl-time-travel/4.2_hitl_patterns.ipynb` | approve/reject, edit, interrupts in tools, validating input; the rules of interrupts |
| | `04-hitl-time-travel/4.3_time_travel.ipynb` | replay, fork with `update_state`, `as_node`, interrupts during time travel |
| | `04-hitl-time-travel/4.4_fault_tolerance.ipynb` | `RetryPolicy` and its defaults, `node_attempt`, idempotency keys, `error_handler`, timeouts, `set_node_defaults`, graceful shutdown |
| | `04-hitl-time-travel/4.5_project_refund_desk.ipynb` | **project**: FoodieDesk Refund Desk: manager approval (Agent Chat UI card), safe retried payment, fork a decision |

`projects/help_desk/`, `projects/complaint_desk/`, `projects/memory_desk/` and `projects/refund_desk/` are the module projects as runnable apps (code + `langgraph.json`) for Studio and Agent Chat UI.

## Set up (once)

You need Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
cd LangGraph-Notebooks
uv sync                    # langgraph 1.2.24, langchain 1.5.2, LangGraph CLI, JupyterLab
cp .env.example .env       # then add OPENAI_API_KEY and your LangSmith keys
uv run jupyter lab         # open 01-foundations/1.1_why_langgraph.ipynb
```

Notebooks 1.1, 1.2 and 2.1–2.3 need **no API key**. Notebooks 1.3, 1.4, 2.4 and 2.5 call a model.

Diagrams render in **JupyterLab 4.1+**. In other editors, use `show_graph(graph, png=True)`, which needs internet.

## Run the project in Studio and Agent Chat UI

```bash
cd projects/help_desk       # or projects/complaint_desk, memory_desk, refund_desk
uv run langgraph dev       # API on http://127.0.0.1:2024 and a Studio link
```

Then open the Studio link (use Chrome; Safari blocks localhost). Or go to [agentchat.vercel.app](https://agentchat.vercel.app) and enter:
- Deployment URL: `http://localhost:2024`
- Graph ID: `help_desk` (or `complaint_desk`, `memory_desk`, `refund_desk`)

## Versions

langgraph 1.2.24 · langchain 1.5.2 · Python 3.11 · docs checked 29 Nov 2026.

Every notebook is run end to end in a real Jupyter kernel on a stand-in model before release, so no key is needed for that check. This happens in the instructor's course folder.
