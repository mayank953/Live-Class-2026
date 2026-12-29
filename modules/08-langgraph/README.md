# LangGraph

[`LangGraph-Notebooks/`](LangGraph-Notebooks/) is the current set: six modules of notebooks, a slide PDF per module, and runnable projects in `projects/` (help desk, complaint desk, memory desk, refund desk, specialists, resolution engine).

```bash
cd modules/08-langgraph/LangGraph-Notebooks
uv sync
cp .env.example .env
uv run jupyter lab
```

[`2026-11-29-first-class/`](2026-11-29-first-class/) holds the scratch code from the first LangGraph class. The notebooks were extended after 29 Nov; the 29 Nov draft is in git history (commit `68e8f2b`), and its README is kept as [`LangGraph-Notebooks-README-29-Nov.md`](LangGraph-Notebooks-README-29-Nov.md).

[`slides/LangGraph_Supersteps_Visual_Guide.pdf`](slides/LangGraph_Supersteps_Visual_Guide.pdf) is a 9-page visual guide to super-steps: parallel nodes, joins, reducers, conditional routing and loops (shared on 19 Dec).

## Classes in this module

<!-- BEGIN GENERATED: classes -->
| # | Date | Class |
|---|---|---|
| 39 | Sun 29 Nov 2026 | [Closing the CrossExam project, starting LangGraph](../../classes/2026-11-29-closing-the-crossexam-project-starting-langgraph.md) |
| 40 | Sat 5 Dec 2026 | [LangGraph building blocks: state, nodes and edges](../../classes/2026-12-05-langgraph-building-blocks-state-nodes-and-edges.md) |
| 41 | Sun 6 Dec 2026 | [LangGraph foundations: help desk graph and tracing](../../classes/2026-12-06-langgraph-foundations-help-desk-graph-and.md) |
| 42 | Sat 12 Dec 2026 | [LangGraph control flow: super-steps, reducers, joins](../../classes/2026-12-12-langgraph-control-flow-super-steps-reducers.md) |
| 43 | Sun 13 Dec 2026 | [LangGraph: Send, Command, Runtime Context, Workflow Patterns](../../classes/2026-12-13-langgraph-send-command-runtime-context-workflow.md) |
| 44 | Sat 19 Dec 2026 | [LangGraph checkpointers, threads and long chat history](../../classes/2026-12-19-langgraph-checkpointers-threads-and-long-chat.md) |
| 45 | Sun 20 Dec 2026 | [Long-term memory with the store, and streaming](../../classes/2026-12-20-long-term-memory-with-the-store-and-streaming.md) |
| 46 | Sat 26 Dec 2026 | [Interrupts and human in the loop in LangGraph](../../classes/2026-12-26-interrupts-and-human-in-the-loop-in-langgraph.md) |
| 47 | Sun 27 Dec 2026 | [Human-in-the-loop patterns and time travel](../../classes/2026-12-27-human-in-the-loop-patterns-and-time-travel.md) |
<!-- END GENERATED: classes -->
