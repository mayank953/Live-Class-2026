# Class 41 · Sun 6 Dec 2026 · LangGraph foundations: help desk graph and tracing

> create_agent shown to be a LangGraph graph, then a small three-route help desk graph built, traced in LangSmith and run in Studio and Agent Chat UI.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-06.vtt](../transcripts/2026-12-06.vtt) · **Recording:** 3 h 47 min · **Full notes:** [2026-12-06-langgraph-foundations.md](../notes/2026-12-06-langgraph-foundations.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langgraph (state and nodes) | [Colab](https://colab.research.google.com/drive/1UKFHf-RubXHwh62SvgNO7PsWD38ivITi) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-06-langgraph-state-and-nodes.ipynb) · [view on GitHub](../colab/2026-12-06-langgraph-state-and-nodes.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-06-langgraph-state-and-nodes.ipynb) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Colab | Calculator agent Colab notebook (`1.3_agent_from_raw_parts.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.3_agent_from_raw_parts.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.3_agent_from_raw_parts.ipynb) |
| Notebook | Help desk project notebook (`1.4_project_help_desk.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.4_project_help_desk.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.4_project_help_desk.ipynb) |
| Code | Help desk graph code (`help_desk.py`) | [open](../modules/08-langgraph/LangGraph-Notebooks/projects/help_desk/help_desk.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/projects/help_desk/help_desk.py) |
| Code | Environment example file (`.env.example`) | [open](../modules/08-langgraph/LangGraph-Notebooks/.env.example) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/.env.example) |
| Code | Studio project config (`langgraph.json`) | [open](../modules/08-langgraph/LangGraph-Notebooks/projects/help_desk/langgraph.json) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/projects/help_desk/langgraph.json) |
| Site | Agent Chat UI hosted app | [agentchat.vercel.app](https://agentchat.vercel.app) |  |
| Transcript | `2026-12-06.vtt` | [open](../transcripts/2026-12-06.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-06.vtt) |
| Notes | `2026-12-06-langgraph-foundations.md` | [open](../notes/2026-12-06-langgraph-foundations.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-12-06-langgraph-foundations.md) |

## What was taught

The class began by rebuilding the agent loop (model node, tool node, conditional edge, fixed edge back) in Colab and showing that create_agent returns the same graph. Middleware was then drawn with show_graph to show it only adds nodes and edges. After that, a FoodieDesk help desk was built in VS Code: an LLM router with structured output, a tracking agent with tools, a rules-in-code refund node and a plain LLM reply, wired with conditional edges. The rest covered LangSmith tracing and latency percentiles, running the graph locally with langgraph dev in Studio, and chatting with it in Agent Chat UI. The local trace view did not work by the end of class.

## Main ideas

- create_agent returns a compiled LangGraph graph, so LangChain is built on LangGraph, not a rival to it.
- The agent loop is a model node, a tool node, a conditional edge out of the model and a fixed edge from tools back to the model.
- Middleware only adds nodes and edges to the graph, so calling show_graph on any agent shows what it really does.
- Use the right kind of step: an agent with tools for live data, plain code for rules that must be identical every time, a plain LLM call for simple questions.
- A node is just a function, so test the router, the tools and each branch on their own before wiring the graph.
- MessagesState already holds messages with the add_messages reducer; extend it with your own fields by inheritance.
- Fewer LLM calls make an app faster and cheaper; trace first, split the work into parts, find the slow step, then fix it.
- P50 and P99 are latency percentiles: P99 is the time that 99 out of 100 requests beat.
- langgraph dev serves the graph as an API on localhost:2024, which Studio and Agent Chat UI can both connect to.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:04:00](../transcripts/2026-12-06.vtt#L159) | LangChain sits on LangGraph | Recalls the docs line that LangChain is the harness and LangGraph is low-level orchestration, and sets up the agent loop as a graph. |
| [00:07:07](../transcripts/2026-12-06.vtt#L324) | Tool node and edges explained | Walks through the tool node, should_continue, and why the tool-to-model edge is always fixed; traces 'add 3 and 4' as two LLM calls. |
| [00:16:26](../transcripts/2026-12-06.vtt#L769) | Calculator graph in Colab | Installs packages, defines the model, tools and bind_tools, hits a temperature error, then builds, runs and draws the calculator graph (switching to a cheaper model at 00:28:52). |
| [00:33:38](../transcripts/2026-12-06.vtt#L1569) | create_agent is the same graph | Builds create_agent with the same tools and draws it; it matches the hand-built graph. |
| [00:44:26](../transcripts/2026-12-06.vtt#L2064) | Middleware changes the graph | Adds model call limit and custom middleware, and shows each as extra nodes and edges with show_graph. |
| [00:55:20](../transcripts/2026-12-06.vtt#L2649) | FoodieDesk use case | Introduces the three customer messages and why each needs a different kind of step; design before code using Thinking in the Graph API. |
| [01:03:04](../transcripts/2026-12-06.vtt#L2964) | Nodes, state and model setup | Lists the five nodes, the state fields, and sets up one model through an environment variable and .env. |
| [01:09:21](../transcripts/2026-12-06.vtt#L3274) | Order data and tools | Defines the order dictionary and the order status and rider location tools, and tests them directly. |
| [01:13:53](../transcripts/2026-12-06.vtt#L3464) | State and router | Extends MessagesState, explains where messages comes from, then builds the structured-output router and tests it alone. |
| [01:26:27](../transcripts/2026-12-06.vtt#L4079) | Refund rules and general reply | Writes the refund policy node in plain code, tests it with hand-made state, and adds the general reply node. |
| [01:31:15](../transcripts/2026-12-06.vtt#L4289) | Wire and run the graph | Adds nodes and edges, draws the graph, and runs the three messages with invoke and stream. |
| [02:01:39](../transcripts/2026-12-06.vtt#L5244) | LangSmith tracing | After a break, registers an agent, fixes the .env and environment filter, and reads traces, latency and P50 and P99. |
| [02:18:48](../transcripts/2026-12-06.vtt#L6159) | How to cut latency | Gives the interview-style answer: trace, split into parts, avoid LLM calls, use a faster model, run calls in parallel. |
| [02:27:59](../transcripts/2026-12-06.vtt#L6589) | Studio with langgraph dev | Runs the local agent server on port 2024, connects Studio to it, and chats with the help desk graph. |
| [02:48:00](../transcripts/2026-12-06.vtt#L7579) | Agent Chat UI | Shows the Agent Chat UI repo and hosted app, connects it to localhost:2024 with the help_desk graph ID, and chats with the graph. |
| [02:59:10](../transcripts/2026-12-06.vtt#L8124) | Wrap-up and next steps | Summarises the Studio and tracing setup, then outlines control flow, memory, human-in-the-loop, subgraphs and the capstone for next weekend. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:16:26](../transcripts/2026-12-06.vtt#L769) | Calculator agent Colab notebook | [`1.3_agent_from_raw_parts.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.3_agent_from_raw_parts.ipynb) | Code was copied into a Colab notebook and run line by line; the repo notebook 1.3 holds the same calculator graph. The Colab link itself is not stated. |
| [00:04:00](../transcripts/2026-12-06.vtt#L159) | LangChain and LangGraph overview docs | not in the repo | Opened to show the line that LangChain is a harness and LangGraph is low-level orchestration. No URL was given. |
| [00:53:48](../transcripts/2026-12-06.vtt#L2564) | Help desk project notebook | [`1.4_project_help_desk.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.4_project_help_desk.ipynb) | Run in VS Code as the FoodieDesk build; later pointed to again in the Foundation folder as the exact code. |
| [00:58:31](../transcripts/2026-12-06.vtt#L2789) | Help desk graph code | [`help_desk.py`](../modules/08-langgraph/LangGraph-Notebooks/projects/help_desk/help_desk.py) | Same help desk code, served by langgraph dev. |
| [01:03:04](../transcripts/2026-12-06.vtt#L2964) | Thinking in the Graph API (LangGraph docs) | not in the repo | Read to explain nodes, transitions and shared state; the link was described as shared in the class docs but no URL was spoken. |
| [01:07:49](../transcripts/2026-12-06.vtt#L3179) | Environment example file | [`.env.example`](../modules/08-langgraph/LangGraph-Notebooks/.env.example) | Copied to .env to hold the model key and LangSmith settings. |
| [02:01:39](../transcripts/2026-12-06.vtt#L5244) | LangSmith dashboard | not in the repo | Used to register an agent, view traces, tokens, cost and the latency analytics page. |
| [02:27:59](../transcripts/2026-12-06.vtt#L6589) | Studio project config | [`langgraph.json`](../modules/08-langgraph/LangGraph-Notebooks/projects/help_desk/langgraph.json) | Shown as the config that names the graph for the local agent server. |
| [02:27:59](../transcripts/2026-12-06.vtt#L6589) | LangSmith Studio on local server | not in the repo | Opened against the base URL of the local server on port 2024 to chat with the help_desk graph. |
| [02:48:00](../transcripts/2026-12-06.vtt#L7579) | Agent Chat UI (official GitHub repo) | not in the repo | Shown with its demo video and setup steps; the repo URL was not spoken. |
| [02:49:40](../transcripts/2026-12-06.vtt#L7639) | Agent Chat UI hosted app | [agentchat.vercel.app](https://agentchat.vercel.app) | Used with deployment URL localhost 2024 and graph ID help_desk; URL taken from the notes because the transcript spelling is garbled. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:16:26](../transcripts/2026-12-06.vtt#L769) | [Langgraph (state and nodes)](https://colab.research.google.com/drive/1UKFHf-RubXHwh62SvgNO7PsWD38ivITi) | [`2026-12-06-langgraph-state-and-nodes.ipynb`](../colab/2026-12-06-langgraph-state-and-nodes.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-06-langgraph-state-and-nodes.ipynb) |  |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:11:44](../transcripts/2026-12-06.vtt#L549) **Where does the system prompt come from?** You write it yourself and pass it as the system message, using any prompt framework such as RTCF.
- [00:11:44](../transcripts/2026-12-06.vtt#L549) **How is the response format handled?** It is set on the model and sent to the LLM as part of the request; it is not enforced by your own code.
- [00:30:22](../transcripts/2026-12-06.vtt#L1434) **Is it expected to remember every function name in an interview, and can AI be used?** Exact syntax is not expected, but you must know the functions exist and explain how they work, such as bind_tools.
- [00:32:08](../transcripts/2026-12-06.vtt#L1514) **What does the @tool decorator add over a plain function?** It lets you give a description and schema that the framework understands; this was covered in the LangChain classes.
- [00:39:49](../transcripts/2026-12-06.vtt#L1869) **Can a LangGraph graph have no model call at all?** Yes, but without a model he would stay with plain Python.
- [00:52:14](../transcripts/2026-12-06.vtt#L2489) **Can both LangChain and LangGraph be used in one project?** Yes, if you have a good reason to use both.
- [01:18:36](../transcripts/2026-12-06.vtt#L3704) **When to use MessagesState versus BaseModel?** They are not comparable: MessagesState is a state schema LangGraph provides, BaseModel is Pydantic's base class.
- [01:54:47](../transcripts/2026-12-06.vtt#L4994) **Can three agents be used for the three tasks for better performance?** No. Extra agents add cost and delay; rules in code are faster and cheaper.
- [01:56:22](../transcripts/2026-12-06.vtt#L5079) **Can one model call take several Pydantic classes for structured output?** with_structured_output takes a single schema.
- [02:21:50](../transcripts/2026-12-06.vtt#L6284) **How would LLM streaming be used in this project?** It is not needed here; a response takes about 4 seconds and a support chat should deliver a whole message.
- [02:23:21](../transcripts/2026-12-06.vtt#L6359) **Does LangSmith work with other frameworks, GPU use, and OpenTelemetry?** It works with other SDKs by wrapping the entry point, it does not report GPU use, and he did not think it is built on OpenTelemetry.
- [02:43:23](../transcripts/2026-12-06.vtt#L7384) **Is the LangSmith key still needed when running locally?** He thought yes for Studio, since it still runs through LangSmith with a different base URL.
- [03:10:13](../transcripts/2026-12-06.vtt#L8769) **In interviews, how much to show of the frameworks you know?** Do not lead with a framework; describe the problem you solved and choose tools to fit it.

## Assignments

- No formal homework was stated. Learners were told to revise earlier Python and LangChain material, and to run the Foundation notebooks line by line.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [01:42:13](../transcripts/2026-12-06.vtt#L4834) | No mention of a break. | A break of about 11 minutes runs between 01:42:13 and 01:53:16; the notes do not mention it. |
| [03:04:03](../transcripts/2026-12-06.vtt#L8379) | Notes cover only the teaching part. | About 40 minutes of post-class Q&A follow (03:04:03 to 03:47:02): the local LangSmith agent ID problem, an interview-answer question, LangSmith workspace and region choice, Microsoft's move from AutoGen, and a student's meeting-transcription app idea. Only the interview answer is partly reflected in the notes. |
| [03:00:50](../transcripts/2026-12-06.vtt#L8214) | Local traces went to a different project (cross-exam) and the issue was not fully resolved. | Correct, but it was still unresolved after the Claude check, and the agent ID and environment were only changed in .env at 03:00:50; the post-class talk shows it still failing. |
| [00:16:26](../transcripts/2026-12-06.vtt#L769) | The class used a shared Colab notebook with the calculator graph. | The Colab code was pasted from the instructor's notes and fixed live (syntax slips, missing prompt, wrong function name); no Colab link was given in this class. |
| [02:49:40](../transcripts/2026-12-06.vtt#L7639) | Hosted Agent Chat UI at agentchat.vercel.app. | The URL is garbled in the transcript, so it is unverified; deployment URL localhost 2024 and graph help_desk are confirmed. |
| [01:07:49](../transcripts/2026-12-06.vtt#L3179) | The order ID is FD2041. | The repo notebook uses FD-2041 with a hyphen; the transcript garbles it (MT2041, FT2041). |
| [02:34:07](../transcripts/2026-12-06.vtt#L6909) | The langgraph.json sample uses ./helpdesk.py:help_desk. | The repo file uses ./help_desk.py:help_desk; the notes mark theirs as illustrative. |

## About the recording

- Recording starts at 00:00:56 with the host greeting.
- Speech-to-text is rough: order IDs, model names (Luna, Sol, Jev) and some product names are garbled.
- Roughly 11-minute break from 01:42:13 to 01:53:16.
- After 03:04:03 the transcript is mixed Hindi and English student talk and is partly unintelligible.
- Class ends at 03:47:02 with the closing goodbye.

---

← [Class 40: LangGraph building blocks: state, nodes and edges](../classes/2026-12-05-langgraph-building-blocks-state-nodes-and-edges.md) · [All classes](../classes/README.md) · [Class 42: LangGraph control flow: super-steps, reducers, joins](../classes/2026-12-12-langgraph-control-flow-super-steps-reducers.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
