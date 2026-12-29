# Live Class 2026 · Agentic AI 3.0

Code, notebooks, slides, transcripts and class-by-class notes for the live **Agentic AI 3.0** course, taught by Mayank Aggarwal on Saturdays and Sundays from June 2026.

**Start here:** pick a class below. Each class page says what was taught, lists the main ideas, links a timeline straight into the class transcript, and names the exact files and links used.

## How the repo is organised

```text
classes/       one page per class: what was taught, timeline, files used   ← start here
modules/       all code, notebooks and slides, grouped by topic
  00-orientation/  01-python-and-pydantic/  02-agents-in-pure-python/  03-langchain/
  04-mcp/  05-langchain-mcp-and-multi-agent/  06-meridian-ai/  07-crossexam/  08-langgraph/
transcripts/   the recording transcript of every class, named by date (YYYY-MM-DD.vtt)
colab/         copies of the Colab notebooks used in class (open them in Colab from GitHub)
notes/         long written notes for each class (by date); notes/recaps/ holds the earlier short recaps
docs/          prerequisites, glossary, Colab links, interview questions, maintenance guide
data/          classes.json (the source for every page) and csv/ (the same data as tables: classes,
               timeline, resources, Colab notebooks, questions)
scripts/       build_docs.py (builds the class pages), normalize_transcripts.py, check_repo_paths.py
```

Inside a module, a folder that starts with a date (for example `modules/03-langchain/2026-08-01-agents-memory-middleware/`) holds the code from the class on that day. The two projects, Meridian AI and CrossExam, live in their own repositories; their module folders explain how to clone them.

## Run any code

Every code folder is its own [uv](https://docs.astral.sh/uv/) project. New to the set-up? Read [docs/prerequisites.md](docs/prerequisites.md) first.

```bash
git clone https://github.com/mayank953/Live-Class-2026.git
cd Live-Class-2026/modules/03-langchain/2026-07-12-intro-to-langchain
uv sync
cp .env.example .env   # add at least one API key; never commit .env
uv run main.py
```

Already cloned? `git pull` brings the latest classes. Folder names changed in December 2026; if an old link breaks, look up the path in [docs/moved-paths.tsv](docs/moved-paths.tsv).

## Modules

<!-- BEGIN GENERATED: modules -->
| Module | Classes | What it covers | Code |
|---|---|---|---|
| **Orientation** | 0 | What the course covers, how classes run, and the tools and accounts you need. | [`modules/00-orientation/`](modules/00-orientation) |
| **Python and Pydantic** | 1–3 | Python set-up with uv, the Python you need for agents, calling an AI API, and validating data with Pydantic. | [`modules/01-python-and-pydantic/`](modules/01-python-and-pydantic) |
| **Agents in pure Python** | 4–5 | How an agent works with no framework: the model, memory, tools and the agentic loop, built as Project 0. | [`modules/02-agents-in-pure-python/`](modules/02-agents-in-pure-python) |
| **LangChain** | 6–15 | Models, messages, structured output, tools, agents, memory, middleware, runtime and human-in-the-loop. | [`modules/03-langchain/`](modules/03-langchain) |
| **Model Context Protocol (MCP)** | 16–22 | Why MCP exists, its architecture and primitives, the lifecycle and JSON-RPC, building, deploying and calling MCP servers. | [`modules/04-mcp/`](modules/04-mcp) |
| **MCP in LangChain and multi-agent patterns** | 23–25 | Using MCP servers from LangChain agents, then the main multi-agent patterns: subagents, handoffs, routers and skills. | [`modules/05-langchain-mcp-and-multi-agent/`](modules/05-langchain-mcp-and-multi-agent) |
| **Project 1: Meridian AI** | 26–32 | An end-to-end audit assistant: settings and logging, RAG, LangChain agents, FastAPI, a React screen, Docker and Google Cloud. | [`modules/06-meridian-ai/`](modules/06-meridian-ai) · [project repo](https://github.com/mayank953/meridian-ai-learner) |
| **Project 2: CrossExam** | 33–38 | A forward-deployed-engineer build from a client problem to a cloud deployment, one git branch per build step. | [`modules/07-crossexam/`](modules/07-crossexam) · [project repo](https://github.com/mayank953/crossexam-project) |
| **LangGraph** | 39–47 | State, nodes and edges, control flow, memory and streaming, human-in-the-loop, subagents and shipping a graph. | [`modules/08-langgraph/`](modules/08-langgraph) |
<!-- END GENERATED: modules -->

## Classes

<!-- BEGIN GENERATED: classes -->
### June 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 0 | Sun 21 | [Course Induction, Platform Tour and Open Q&A](classes/2026-06-21-course-induction-platform-tour-and-open-q-a.md) | A discussion-based induction: where the course sits on the learning roadmap, what the curriculum and projects look like, how the platform works, and a long open Q&A. |
| 1 | Sat 27 | [Python setup: uv, virtual envs, first API call](classes/2026-06-27-python-setup-uv-virtual-envs-first-api-call.md) | First live class: class rules, installing tools, virtual environments and uv projects, Python basics, what an API is with a currency example, then an open Q&A. |
| 2 | Sun 28 | [Windows fix-up, Python refresher and first Pydantic](classes/2026-06-28-windows-fix-up-python-refresher-and-first.md) | A Windows setup demo with Git Bash and uv, a refresher of lists, JSON, classes, error handling and decorators, then why Pydantic is needed. |

### July 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 3 | Sat 4 | [Pydantic Deep Dive and five AI terms](classes/2026-07-04-pydantic-deep-dive-and-five-ai-terms.md) | A step-by-step Pydantic session (models, Field, validators, computed fields, nested models) followed by a first look at LLM, token, embedding, context window and parameter, then an open Q&A. |
| 4 | Sun 5 | [LLMs are stateless, and the anatomy of an agent](classes/2026-07-05-llms-are-stateless-and-the-anatomy-of-an-agent.md) | Using chat tools, API calls and a no-code workflow, the class showed that an LLM remembers nothing and that an agent is a brain plus memory plus tools. |
| 5 | Sat 11 | [Calling models, structured output and tool schemas in Python](classes/2026-07-11-calling-models-structured-output-and-tool.md) | A pure-Python walk from a simulated chatbot to real API calls, Pydantic output and model-chosen tool calls, followed by an open Q&A. |
| 6 | Sun 12 | [Agent loop in Python, then first LangChain agent](classes/2026-07-12-agent-loop-in-python-then-first-langchain-agent.md) | Complete the hand-built agent loop (file 06 and a Streamlit app), then meet LangChain and run a first create_agent() project, followed by an open Q&A. |
| 7 | Sat 18 | [LangChain family, harness idea, setup and models](classes/2026-07-18-langchain-family-harness-idea-setup-and-models.md) | The first LangChain class: what the Lang family is, why a model needs a harness, project setup, and the model layer including OpenRouter. |
| 8 | Sun 19 | [LangChain Models: Parameters and Message Types](classes/2026-07-19-langchain-models-parameters-and-message-types.md) | A revision of the LangChain family and model setup, then model parameters and the system, human and AI message types. |
| 9 | Sat 25 | [Structured Output in LangChain: CineBot](classes/2026-07-25-structured-output-in-langchain-cinebot.md) | A short revision, then a deep look at structured output, with a movie-booking bot as the running example, followed by a long open Q&A. |
| 10 | Sun 26 | [LangChain Tools Deep Dive: CineBot Gets Hands](classes/2026-07-26-langchain-tools-deep-dive-cinebot-gets-hands.md) | A long session on LangChain tools: how to write them, what the model sees, ToolRuntime and stores, return_direct, and why tools must sometimes be loaded dynamically. |

### August 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 11 | Sat 1 | [Agents, dynamic tool gating, memory and TripMate](classes/2026-08-01-agents-dynamic-tool-gating-memory-and-tripmate.md) | A revision of structured output and tools, then dynamic tool loading with middleware, headless tools, the agentic loop, real tools and checkpointer memory. |
| 12 | Sat 8 | [LangChain middleware: summarization, HITL, limits, fallback](classes/2026-08-08-langchain-middleware-summarization-hitl-limits.md) | Why agents need middleware, then five built-in middlewares (summarization, human-in-the-loop, model call limit, tool call limit, model fallback) with live CineBot demos, followed by a long open Q&A. |
| 13 | Sun 9 | [LangChain middleware: guardrails, PII, tool resilience](classes/2026-08-09-langchain-middleware-guardrails-pii-tool.md) | The last group of built-in LangChain middlewares: tool call limits, PII guardrails, to-do list, tool selector, tool error, tool retry and tool emulator. |
| 14 | Sun 16 | [Shell Tool Middleware and Custom Middleware Hooks](classes/2026-08-16-shell-tool-middleware-and-custom-middleware.md) | Completes the built-in middleware list with the shell tool, then teaches how to write your own middleware with hooks, decorators, classes and execution order. |
| 15 | Sat 22 | [Runtime and Human-in-the-Loop in LangChain](classes/2026-08-22-runtime-and-human-in-the-loop-in-langchain.md) | A deep look at agent runtime (context, store, tool runtime) and at human-in-the-loop interrupts with approve, edit, reject and respond, ahead of the MCP classes. |
| 16 | Sun 23 | [MCP 1: Why MCP exists, host/client/server, first server](classes/2026-08-23-mcp-1-why-mcp-exists-host-client-server-first.md) | First MCP class: the story of why MCP was needed, the host, client and server idea, a small local server added to VS Code, and a long live Q&A. |

### September 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 17 | Sat 5 | [MCP Primitives, Lifecycle and JSON-RPC](classes/2026-09-05-mcp-primitives-lifecycle-and-json-rpc.md) | A recap of host, client and server, then the three MCP primitives, the three lifecycle phases, JSON-RPC and the initialization handshake with version negotiation. |
| 18 | Sun 6 | [MCP capability negotiation, operation phase and AI news project](classes/2026-09-06-mcp-capability-negotiation-operation-phase-and.md) | The class covered capability negotiation and the operation phase (tools/list and tools/call) with live tools, and ended with a no-code AI news project using Claude connectors. |
| 19 | Sat 12 | [MCP shutdown, transports and first FastMCP server](classes/2026-09-12-mcp-shutdown-transports-and-first-fastmcp-server.md) | The class finished the MCP lifecycle with the shutdown phase, explained STDIO and Streamable HTTP, and built a first RecipeBox server with FastMCP. |
| 20 | Sun 13 | [MCP: Connecting Servers to Hosts, Time Tracker Project](classes/2026-09-13-mcp-connecting-servers-to-hosts-time-tracker.md) | A recap of the two ways to connect MCP servers to Claude, then a full Time Tracker app (SQLite, FastAPI, FastMCP) built and tested in MCP Inspector. |
| 21 | Sat 19 | [Deploying the TimeTrack MCP Server: Horizon and Vercel](classes/2026-09-19-deploying-the-timetrack-mcp-server-horizon-and.md) | A local MCP server is moved to the internet, first on Prefect Horizon and then on Vercel, and the idea of building your own MCP client is introduced. |
| 22 | Sun 20 | [Legacy vs modern MCP, and building MCP clients](classes/2026-09-20-legacy-vs-modern-mcp-and-building-mcp-clients.md) | The last MCP class: what changed in the 28 July 2026 spec, then a hands-on tour of client code, an agent loop, sampling, elicitation, ping, timeout and progress. |
| 23 | Sun 27 | [LangChain MCP adapter and why multi-agent](classes/2026-09-27-langchain-mcp-adapter-and-why-multi-agent.md) | How a LangChain agent gets tools from MCP servers, then why one agent is not enough and what the common multi-agent patterns are. |

### October 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 24 | Sat 3 | [MCP in LangChain: adapter, metadata, servers, auth](classes/2026-10-03-mcp-in-langchain-adapter-metadata-servers-auth.md) | A hands-on class connecting a LangChain agent to MCP servers with the new langchain.mcp adapter, then a first look at multi-agent patterns. |
| 25 | Sun 4 | [Multi-agent patterns in LangChain, then Meridian AI intro](classes/2026-10-04-multi-agent-patterns-in-langchain-then-meridian.md) | A long, in-depth walk through subagents, handoffs, skills and routers in LangChain v1, followed by the first look at the Meridian AI project and a long open Q&A. |
| 26 | Sat 10 | [Meridian AI: the problem, two role lenses, project setup](classes/2026-10-10-meridian-ai-the-problem-two-role-lenses-project.md) | The first project class: understand the company and its problem, view it as an AI engineer and as an FDE, then set up an empty project with uv, Git and a backend folder skeleton. |
| 27 | Sun 11 | [Meridian AI: settings, errors, logging and RAG theory](classes/2026-10-11-meridian-ai-settings-errors-logging-and-rag.md) | The Meridian backbone (settings, custom errors, JSON logs) is built, then RAG is taught in depth with demos and a tour of RAG variants. |
| 28 | Sat 17 | [Meridian AI: RAG backend code, file by file](classes/2026-10-17-meridian-ai-rag-backend-code-file-by-file.md) | A walk through the Meridian AI RAG backend: LLM, embeddings, vector store, document store, ingestion and three retrieval strategies, each tried locally with a small script. |
| 29 | Sun 18 | [Meridian AI: agents, tools, middleware, FastAPI basics](classes/2026-10-18-meridian-ai-agents-tools-middleware-fastapi.md) | The Meridian project moves from the RAG backend to a three-specialist audit agent team with middleware, then starts the FastAPI layer. |
| 30 | Sat 24 | [Meridian AI Part 1: API routes, main.py, logs, tests, frontend](classes/2026-10-24-meridian-ai-part-1-api-routes-main-py-logs-tests.md) | The Meridian AI backend is completed and run locally: FastAPI schemas and routes, main.py, structured logging, pytest tests, then the React frontend in two run modes. |
| 31 | Sun 25 | [Dockerizing Meridian AI and preparing for GCP deploy](classes/2026-10-25-dockerizing-meridian-ai-and-preparing-for-gcp.md) | Meridian AI is put into a Docker container and run locally, then the GCP services, billing and GitHub Actions set-up for the cloud deployment are explained. |
| 32 | Sat 31 | [Meridian AI: deploy to GCP with GitHub Actions](classes/2026-10-31-meridian-ai-deploy-to-gcp-with-github-actions.md) | The class prepared a Google Cloud project, gave GitHub a service-account key, and let one deploy.yml provision storage, vector search and Cloud Run, then covered cleanup. |

### November 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 33 | Sun 1 | [CrossExam kickoff: the FDE view, client and solution map](classes/2026-11-01-crossexam-kickoff-the-fde-view-client-and.md) | A new project starts, taught as a Forward Deployed Engineer would meet it: a vague client request, the papers, the three failure cases, then a map of the solution and the repo. |
| 34 | Sat 14 | [CrossExam: from vague ask to problem, Step 0 setup](classes/2026-11-14-crossexam-from-vague-ask-to-problem-step-0-setup.md) | The class recapped the two-layer design, defined the client's paper vocabulary and demo data, then ran Step 0 (clone, make setup, make check) and closed with a long Q&A. |
| 35 | Sun 15 | [CrossExam build: one agent, fingerprint, read cheaply, split](classes/2026-11-15-crossexam-build-one-agent-fingerprint-read.md) | The first hands-on CrossExam class: Step 1 (one agent), Step 2 (kind, fingerprint, saved results), and Steps 3A and 3B (read cheaply, split a bundle by title). |
| 36 | Sat 21 | [CrossExam: validate, group, match, then API + DB + screen](classes/2026-11-21-crossexam-validate-group-match-then-api-db.md) | The class finished CrossExam Step 3 (check, group, match) and built Step 4, which puts the same logic behind FastAPI, Postgres and a one-page screen. |
| 37 | Sun 22 | [CrossExam: queues, approval agent, observability](classes/2026-11-22-crossexam-queues-approval-agent-observability.md) | Steps 5, 6 and 7 of the CrossExam project: make it fail-proof with Redis and Celery, add a role-gated approval agent, then add monitoring. |
| 38 | Sat 28 | [CrossExam: LangSmith tracing and live GCP deployment](classes/2026-11-28-crossexam-langsmith-tracing-and-live-gcp.md) | The class finished CrossExam monitoring with LangSmith, then deployed the whole project to Google Cloud with Terraform, GKE and GitHub Actions. |
| 39 | Sun 29 | [Closing the CrossExam project, starting LangGraph](classes/2026-11-29-closing-the-crossexam-project-starting-langgraph.md) | The class wrapped up the deployed CrossExam project from a forward-deployed engineer's view, then introduced LangGraph and its state, nodes and edges. |

### December 2026

| # | Date | Class | What it covered |
|---|---|---|---|
| 40 | Sat 5 | [LangGraph building blocks: state, nodes and edges](classes/2026-12-05-langgraph-building-blocks-state-nodes-and-edges.md) | A walk through notebook 1.2: how a LangGraph graph is built from state, nodes and edges, then compiled, run, looped and configured. |
| 41 | Sun 6 | [LangGraph foundations: help desk graph and tracing](classes/2026-12-06-langgraph-foundations-help-desk-graph-and.md) | create_agent shown to be a LangGraph graph, then a small three-route help desk graph built, traced in LangSmith and run in Studio and Agent Chat UI. |
| 42 | Sat 12 | [LangGraph control flow: super-steps, reducers, joins](classes/2026-12-12-langgraph-control-flow-super-steps-reducers.md) | A slow, code-first walk through how LangGraph runs parallel branches, why same-key writes need a reducer, and how three join styles change how often a node runs. |
| 43 | Sun 13 | [LangGraph: Send, Command, Runtime Context, Workflow Patterns](classes/2026-12-13-langgraph-send-command-runtime-context-workflow.md) | Module 2 control flow continues: MapReduce with Send, routing with Command, read-only runtime context, five workflow patterns, and a food-delivery complaint desk project. |
| 44 | Sat 19 | [LangGraph checkpointers, threads and long chat history](classes/2026-12-19-langgraph-checkpointers-threads-and-long-chat.md) | How a LangGraph run saves a snapshot of its state after every super-step, how threads keep runs apart, and how to edit, store and trim that saved state. |
| 45 | Sun 20 | [Long-term memory with the store, and streaming](classes/2026-12-20-long-term-memory-with-the-store-and-streaming.md) | The store for long-term memory, semantic search over memories, and the LangGraph stream modes for live progress. |
| 46 | Sat 26 | [Interrupts and human in the loop in LangGraph](classes/2026-12-26-interrupts-and-human-in-the-loop-in-langgraph.md) | How to pause a LangGraph run with interrupt, wait for an answer and resume it, then use that for human approval. |
| 47 | Sun 27 | [Human-in-the-loop patterns and time travel](classes/2026-12-27-human-in-the-loop-patterns-and-time-travel.md) | Human-in-the-loop patterns, the rules of interrupts, and replaying or forking a graph from a saved checkpoint. |
<!-- END GENERATED: classes -->

## More resources

- Course notes page with Colab links and announcements: <https://bugs-sleep-6uj.craft.me/agentic3>
- Doubt-solving assistant (Mayank GPT): <https://chatgpt.com/g/g-6a3ee4fd88108191924fbdc79d6deaf3-mayank-doubt-solver-agents>
- Interactive explainers: [Mastering Pydantic](https://pydantic-with-mayank.netlify.app) · [AI terms](https://ai-terms-with-mayank.netlify.app) · [Agents with pure Python](https://python-agents-with-mayank.netlify.app/) · [AI memory lab](https://context-with-mayank.netlify.app/) · [MCP lifecycle guide](https://mcp-lifecycle.netlify.app) · [MCP lifecycle simulator](https://mcp-lifecycle-simulator.netlify.app) · [MCP legacy vs modern](https://mcp-legacy-vs-modern.netlify.app/) · [Claude and AI series](https://ai-automation-with-mayank.netlify.app/)
- Project slides: [Meridian AI](https://meridian-ai-course.netlify.app) · [CrossExam](https://crossexam-course.netlify.app/)
- [All class data as tables (CSV)](data/README.md): one file each for classes, timelines, resources, Colab notebooks and questions
- [Recordings guide (PDF)](docs/recordings-guide.pdf): the name, section, description and chapters for every class recording
- [Glossary](docs/glossary.md) · [Detailed glossary](docs/glossary-detailed.md) · [Colab notebooks](docs/colab-notebooks.md) · [MCP interview questions](docs/interview-questions-mcp.md) · [GenAI and LangGraph interview questions](docs/interview-questions-genai-and-langgraph.md) · [Links and community projects](docs/links-and-community.md)

Recordings are on the Krish Naik Academy platform: course "Agentic AI & AgentOps Specialization Bootcamp 3.0 with Cloud" → Live Session.

## Maintaining this repo

See [docs/maintaining.md](docs/maintaining.md) for how to add a class, a transcript or code without breaking the layout.
