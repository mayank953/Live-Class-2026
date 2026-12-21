# Class 43 · Sun 13 Dec 2026 · LangGraph: Send, Command, Runtime Context, Workflow Patterns

> Module 2 control flow continues: MapReduce with Send, routing with Command, read-only runtime context, five workflow patterns, and a food-delivery complaint desk project.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-13.vtt](../transcripts/2026-12-13.vtt) · **Recording:** 4 h 00 min · **Full notes:** [2026-12-13-langgraph-send-command-runtime-context-workflow-patterns.md](../notes/2026-12-13-langgraph-send-command-runtime-context-workflow-patterns.md)

## The class at a glance

```mermaid
flowchart LR
 A["Recap parallel branches"] --> B["Send and MapReduce"]
 B --> C["Command routes in node"]
 C --> D["Runtime context"]
 D --> E["Five workflow patterns"]
 E --> F["Complaint desk project"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Send command and Workflows | [Colab](https://colab.research.google.com/drive/10ZCxWsEzS6QRR3g3VIURmJJwfcOrH2Hv) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-13-send-command-and-workflows.ipynb) · [view on GitHub](../colab/2026-12-13-send-command-and-workflows.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-13-send-command-and-workflows.ipynb) |
| Colab notebook | Project | [Colab](https://colab.research.google.com/drive/1gk01KRHmJDbGZFGMBhYBx6bbDqZjC0Ve) (private) |  |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Slides | Module 2 control flow slides (updated PDF) (`Module-2-Control-Flow-Slides.pdf`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/Module-2-Control-Flow-Slides.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/Module-2-Control-Flow-Slides.pdf) |
| Notebook | Send and Command notebook (Colab) (`2.2_send_and_command.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.2_send_and_command.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.2_send_and_command.ipynb) |
| Notebook | Runtime context notebook (`2.3_runtime_context.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.3_runtime_context.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.3_runtime_context.ipynb) |
| Notebook | Workflow patterns notebook (`2.4_workflow_patterns.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.4_workflow_patterns.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.4_workflow_patterns.ipynb) |
| Notebook | Complaint desk project notebook (`2.5_project_complaint_desk.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.5_project_complaint_desk.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.5_project_complaint_desk.ipynb) |
| Code | Complaint desk graph module (`complaint_desk.py`) | [open](../modules/08-langgraph/LangGraph-Notebooks/projects/complaint_desk/complaint_desk.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/projects/complaint_desk/complaint_desk.py) |
| Doc | LangGraph docs page for Send and Command | [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/overview) |  |
| Repo | Live-Class-2026 course repo | [github.com](https://github.com/mayank953/Live-Class-2026) |  |
| Transcript | `2026-12-13.vtt` | [open](../transcripts/2026-12-13.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-13.vtt) |
| Notes | `2026-12-13-langgraph-send-command-runtime-context-workflow-patterns.md` | [open](../notes/2026-12-13-langgraph-send-command-runtime-context-workflow-patterns.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-12-13-langgraph-send-command-runtime-context-workflow-patterns.md) |

## What was taught

The class recapped parallel branches, super-steps, reducers and the three ways to join branches. It then taught Send as MapReduce (one worker node per input, decided at run time), and Command to update state and choose the next node in one step. After that came runtime context (a read-only table card passed next to state), including the error you get when no context is passed and a safe-default helper. The second half covered five workflow patterns (prompt chaining, parallelization, routing, orchestrator-worker, evaluator-optimizer) and ended with a complaint-desk mini-project in VS Code that combined parallel checks, Send, Command, reducers, Overwrite and runtime context. The last 25 minutes were open Q&A on interviews, deep agents and MapReduce.

## Main ideas

- Send lets a conditional edge start one copy of a worker node per input, and the number of copies is decided at run time.
- A Send worker receives only the small input you pass it, not the full graph state, so its input schema can differ from the graph state.
- When parallel workers write the same state key you need a reducer on that key. This is different from the reduce step (add_up) that combines the results.
- Command lets a node return both a state update and the next node to run (goto), so routing happens inside the node. A node that uses Command should not also have a static edge to the same targets.
- Runtime context is read-only data (such as customer type or model provider) passed on each run; state changes during the run, context does not.
- If a run passes no context, runtime.context is None and attribute access fails, so read it through a helper that falls back to a default.
- Prompt chaining, parallelization, routing, orchestrator-worker and evaluator-optimizer can all be built in LangGraph. A router picks one path; an orchestrator runs all workers; an evaluator-optimizer feeds feedback back and needs a recursion limit.
- In the complaint desk, Overwrite resets list keys that have an add reducer, so a second complaint in the same thread does not inherit the first one's checks.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:05:28](../transcripts/2026-12-13.vtt#L4) | Recap of parallel work | Revises super-steps, reducers, the three ways to join branches, and the roadmap (RAG on AWS comes after LangGraph). |
| [00:16:44](../transcripts/2026-12-13.vtt#L368) | Send and MapReduce idea | Introduces MapReduce (split, map, reduce) with the word-count example and opens the LangGraph docs page for Send and Command. |
| [00:27:38](../transcripts/2026-12-13.vtt#L696) | Send demo in Colab | Runs the sentence word-count graph, shows the Mermaid diagram, and explains that the worker gets only its own input. |
| [00:41:34](../transcripts/2026-12-13.vtt#L1224) | Two kinds of reduce, mapper without reducer | Separates the state-key reducer from the add_up reduce step and shows that the workers can go straight to END. |
| [00:50:55](../transcripts/2026-12-13.vtt#L1560) | Command | Node A updates foo and picks node B or C at random using Command, with no conditional edge. |
| [01:03:07](../transcripts/2026-12-13.vtt#L2076) | When to use which | Compares conditional edge, Command, Send and plain parallel edges, and warns against mixing Command with a static edge. |
| [01:13:55](../transcripts/2026-12-13.vtt#L2516) | Runtime context | Explains state versus context versus config with the table-card analogy and builds a context schema that picks the LLM provider. |
| [01:34:52](../transcripts/2026-12-13.vtt#L3288) | No context passed | Invoking without context raises an attribute error; a helper with a default fixes it. |
| [01:41:07](../transcripts/2026-12-13.vtt#L3524) | Execution info | Prints runtime execution info (attempt, thread ID, run ID, checkpoint details); a 10-minute break follows. |
| [02:02:25](../transcripts/2026-12-13.vtt#L3900) | Five workflow patterns | Runs prompt chaining with a cheaper model, then introduces the other four patterns. |
| [02:16:27](../transcripts/2026-12-13.vtt#L4424) | Routing and orchestrator-worker | Covers routing and the orchestrator-worker pattern, which is the Send example already built. |
| [02:22:44](../transcripts/2026-12-13.vtt#L4676) | Evaluator-optimizer | Builds the generator, evaluator and conditional loop, and tests recursion limits and a stricter grading prompt. |
| [02:37:13](../transcripts/2026-12-13.vtt#L5196) | Complaint desk project | Walks the food-delivery graph: read complaint, three parallel checks, Send per item, Command to auto refund or manager review. |
| [03:07:11](../transcripts/2026-12-13.vtt#L6244) | Running the project in VS Code | Runs the notebook cell by cell, tests each node, uses Overwrite, tunes the reader prompt, and compares regular, VIP and repeat-refund customers. |
| [03:30:14](../transcripts/2026-12-13.vtt#L7088) | To-do and wrap-up | Sets the to-do: finish the LangSmith tracing setup and try Studio and Agent Chat UI, then points to the repo and slides. |
| [03:34:50](../transcripts/2026-12-13.vtt#L7256) | Open Q&A | Questions on interview skills, deep agents, the next batch and MapReduce; the class ends at 03:59:59. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:21:20](../transcripts/2026-12-13.vtt#L524) | Module 2 control flow slides (updated PDF) | [`Module-2-Control-Flow-Slides.pdf`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/Module-2-Control-Flow-Slides.pdf) | The MapReduce part is updated; learners download the new PDF, and the slides are used through the class. |
| [00:16:44](../transcripts/2026-12-13.vtt#L368) | LangGraph docs page for Send and Command | [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/overview) | Opened on screen to show the MapReduce wording. |
| [00:27:38](../transcripts/2026-12-13.vtt#L696) | Send and Command notebook (Colab) | [`2.2_send_and_command.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.2_send_and_command.ipynb) | Run in Colab for the word-count Send example and the Command node A/B/C example. |
| [00:29:14](../transcripts/2026-12-13.vtt#L764) | Mermaid Live Editor | Tool used in class | Used to draw the Send fan-out diagram. |
| [01:13:55](../transcripts/2026-12-13.vtt#L2516) | Runtime context notebook | [`2.3_runtime_context.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.3_runtime_context.ipynb) | Table-card analogy, provider example, VIP refund example, missing-context error and execution info. |
| [02:05:28](../transcripts/2026-12-13.vtt#L4000) | Workflow patterns notebook | [`2.4_workflow_patterns.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.4_workflow_patterns.ipynb) | Prompt chaining, parallelization and evaluator-optimizer were run live; routing and orchestrator-worker were explained from existing code. |
| [02:59:09](../transcripts/2026-12-13.vtt#L5984) | Interactive complaint-desk whiteboard slide | Live demo in class | A locally run interactive slide where items and customer type are toggled to see which path the graph takes. |
| [03:07:11](../transcripts/2026-12-13.vtt#L6244) | Complaint desk project notebook | [`2.5_project_complaint_desk.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.5_project_complaint_desk.ipynb) | Run in VS Code step by step: reader, parallel checks, Send, decide, full graph and stream. |
| [03:24:03](../transcripts/2026-12-13.vtt#L6860) | Complaint desk graph module | [`complaint_desk.py`](../modules/08-langgraph/LangGraph-Notebooks/projects/complaint_desk/complaint_desk.py) | Project file for the complaint desk graph; it can be started as a server for Studio and Agent Chat UI. |
| [03:31:47](../transcripts/2026-12-13.vtt#L7136) | Live-Class-2026 course repo | [github.com](https://github.com/mayank953/Live-Class-2026) | Shows learners where the code and the control-flow PDF live in the GitHub repo. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:27:45](../transcripts/2026-12-13.vtt#L704) | [Send command and Workflows](https://colab.research.google.com/drive/10ZCxWsEzS6QRR3g3VIURmJJwfcOrH2Hv) | [`2026-12-13-send-command-and-workflows.ipynb`](../colab/2026-12-13-send-command-and-workflows.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-13-send-command-and-workflows.ipynb) |  |
|  | [Project](https://colab.research.google.com/drive/1gk01KRHmJDbGZFGMBhYBx6bbDqZjC0Ve) (private) | not copied (private) | Empty when checked on 14 Dec. |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:38:31](../transcripts/2026-12-13.vtt#L1124) **Can the same word-count job be done sequentially instead of with Send?** Yes, but you cannot know the number of sequential steps in advance, and it is much slower for many inputs.
- [00:40:02](../transcripts/2026-12-13.vtt#L1176) **Does Send create new nodes, or call an existing node with different state?** Send schedules several parallel runs of one defined node, each with its own input, so think of it as parallel runs of the same node.
- [00:46:19](../transcripts/2026-12-13.vtt#L1388) **How does this connect to LangChain?** It does not. LangChain only uses LangGraph through create_agent, so you cannot build a Send graph in LangChain.
- [00:47:51](../transcripts/2026-12-13.vtt#L1436) **Is there a limit on parallel workers?** Not in the MapReduce algorithm; it can scale to millions of rows.
- [01:03:07](../transcripts/2026-12-13.vtt#L2076) **Is Command here the same as Command in human-in-the-loop?** It is the same class but used differently; the earlier use supplied the input to resume a run.
- [01:34:52](../transcripts/2026-12-13.vtt#L3288) **What happens if you invoke the graph with no context?** It fails with an attribute error because runtime.context is None; a helper that falls back to a default context fixes it.
- [02:19:35](../transcripts/2026-12-13.vtt#L4548) **What is the difference between an orchestrator and a router?** A router sends the request down one branch. An orchestrator runs all its workers and combines the output.
- [02:25:53](../transcripts/2026-12-13.vtt#L4804) **Is prompt chaining a kind of evaluator-optimizer?** No. Chaining never feeds an evaluation back; evaluator-optimizer does.
- [02:33:43](../transcripts/2026-12-13.vtt#L5120) **What is the difference between max concurrency and recursion limit?** Max concurrency is how much runs in parallel. Recursion limit stops a looping graph after a number of steps.
- [03:36:07](../transcripts/2026-12-13.vtt#L7324) **Besides these skills, what else helps in getting a job?** Know fewer things in depth, take the real projects seriously, be able to explain every line of the CV, and study how companies run their interview rounds.
- [03:45:28](../transcripts/2026-12-13.vtt#L7696) **Will deep agents be covered after this?** Probably as a project, since deep agents give less control than LangGraph.
- [03:57:19](../transcripts/2026-12-13.vtt#L8344) **How does the reducer from the earlier class relate to MapReduce workers and reducers?** They are different. State reducers merge parallel writes; in MapReduce the workers map and the reduce step combines the results.

## Assignments

- Revise the class using the notebooks and the control-flow PDF, including the exercises at the end of the slides.
- Set up LangSmith tracing in the complaint desk notebook; check the tracing keys and project settings in the environment.
- Run the complaint desk graph in LangGraph Studio and Agent Chat UI.
- Use your own API keys for the project.

## About the recording

- Teaching starts at about 00:05:28.
- The break runs from about 01:44:12 to 01:56:02; open Q&A begins at 03:34:50.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 42: LangGraph control flow: super-steps, reducers, joins](../classes/2026-12-12-langgraph-control-flow-super-steps-reducers.md) · [All classes](../classes/README.md) · [Class 44: LangGraph checkpointers, threads and long chat history](../classes/2026-12-19-langgraph-checkpointers-threads-and-long-chat.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
