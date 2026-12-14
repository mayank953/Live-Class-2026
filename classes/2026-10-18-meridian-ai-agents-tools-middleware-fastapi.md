# Class 29 · Sun 18 Oct 2026 · Meridian AI: agents, tools, middleware, FastAPI basics

> The Meridian project moves from the RAG backend to a three-specialist audit agent team with middleware, then starts the FastAPI layer.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-18.vtt](../transcripts/2026-10-18.vtt) · **Recording:** 4 h 48 min · **Full notes:** [2026-10-18-meridian-ai-agents-and-fastapi.md](../notes/2026-10-18-meridian-ai-agents-and-fastapi.md)

## The class at a glance

```mermaid
flowchart LR
    A["Chain vs agent"] --> B["Tools with docstrings"]
    B --> C["Prompts and structured output"]
    C --> D["Middleware guards"]
    D --> E["Three specialist agents"]
    E --> F["CFO memo"]
    F --> G["FastAPI routes"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Slides | Meridian course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Code | try_agent.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_agent.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_agent.py) |
| Doc | LangChain docs quickstart | [docs.langchain.com](https://docs.langchain.com) |  |
| Code | Agent tools file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/tools.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/agent/tools.py) |
| Code | try_tools.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_tools.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_tools.py) |
| Code | Agent prompts file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/prompts.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/agent/prompts.py) |
| Code | Agent middleware file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/middleware.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/agent/middleware.py) |
| Code | try_middleware.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_middleware.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_middleware.py) |
| Code | Audit team agents file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/agents.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/agent/agents.py) |
| Code | try_hello.py FastAPI demo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_hello.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_hello.py) |
| Code | LLM factory (rag/llm.py) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/llm.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/llm.py) |
| Code | CI/CD workflow and Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.github/workflows/deploy.yml) |
| Code | try_store.py and Chroma SQLite file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_store.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_store.py) |
| Code | API upload endpoint | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/endpoints.py) |
| Transcript | `2026-10-18.vtt` | [open](../transcripts/2026-10-18.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-18.vtt) |
| Notes | `2026-10-18-meridian-ai-agents-and-fastapi.md` | [open](../notes/2026-10-18-meridian-ai-agents-and-fastapi.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-18-meridian-ai-agents-and-fastapi.md) |

## What was taught

The class began with a LangChain refresher and the difference between a chain and an agent, then built a one-tool agent in try_agent.py. It walked through the five Meridian tools (including the live Frankfurter FX check), the prompts file and the middleware stack (PII, call limits, retries, a custom tool log). After a break it showed how the three specialist agents and a CFO memo are assembled in agents.py, and set a lab to run the audit. The last teaching block covered why an API is needed, FastAPI, Uvicorn, Starlette, Pydantic and Swagger, with a small try_hello.py server run live. An open Q&A followed on cloud keys, embeddings, Docling, a Chroma store demo, a voice-agent client project and more.

## Main ideas

- A chain fixes the path; an agent chooses its own steps and tools.
- A tool call is only data: the model asks, and our code runs the tool.
- The model sees only a tool's name, docstring and arguments, so the docstring works as part of the prompt.
- Narrow specialist agents with one or two tools are easier to test and debug than one agent with many tools.
- Fixed rules such as the 5% FX variance check belong in plain code, and only tools that call a real API return real data.
- Ask agents for structured output with fixed keywords (or a Pydantic response format) so code can make decisions on top of LLM text.
- Middleware (PII redaction, model and tool call limits, retries, logging) guards the customer, the bill and the audit trail.
- A browser cannot call a Python function, so FastAPI routes sit between the React screen and the agent code.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:16:47](../transcripts/2026-10-18.vtt#L228) | Where the agent fits | Set the RAG labs as homework, then placed agents in the full Meridian system. |
| [00:18:19](../transcripts/2026-10-18.vtt#L276) | LangChain refresher | Reviewed the components used in the project, with a note on harness engineering, loop engineering and the forward deployed engineer role. |
| [00:22:57](../transcripts/2026-10-18.vtt#L428) | Chain vs agent, try_agent.py | Explained the agent loop and built try_agent.py with an approval_needed tool, then read the Human, AI, Tool, AI message trail. |
| [00:32:17](../transcripts/2026-10-18.vtt#L864) | Team of specialists plan | Introduced risk and compliance, tax and treasury, and financial control agents that feed one CFO memo. Q&A on RAG vs tools and CI/CD. |
| [00:38:46](../transcripts/2026-10-18.vtt#L1144) | The tools file | Toured the five tools, the ask-LLM helper, and what the model actually sees of a tool. |
| [00:47:52](../transcripts/2026-10-18.vtt#L1524) | FX tool and Frankfurter API | Explained the live exchange-rate API, why understanding the code matters, and tested the tool with a 5% variance rule in try_tools.py. |
| [01:05:07](../transcripts/2026-10-18.vtt#L2296) | FX tool inside the agent | Added the FX tool to the agent and tightened the prompt so the agent calls the tool instead of answering from model memory. Discussed why sanctions checks should not rely on memory. |
| [01:11:14](../transcripts/2026-10-18.vtt#L2592) | Prompts file | Covered the four-part prompt recipe (role, responsibility, decision framework, output format) and why structured output makes checks possible. Claude was asked to extract Pydantic models. |
| [01:39:00](../transcripts/2026-10-18.vtt#L3264) | Middleware concepts | Covered pre-built middleware docs, PII, model and tool call limits, retries and the custom log-tool-calls middleware. |
| [01:48:24](../transcripts/2026-10-18.vtt#L3636) | try_middleware.py demo | Ran the redaction and one-model-call-limit experiments and explained redact vs mask. |
| [01:54:30](../transcripts/2026-10-18.vtt#L3912) | Building the audit team | Showed agents.py: create_specialized_agent, the ProcurementSupervisor class, sequential run_audit and the CFO memo synthesis. |
| [02:10:31](../transcripts/2026-10-18.vtt#L4496) | Audit lab | Described the lab: predict approved, hold and rejected cases and run try_audit.py yourself. Discussed how each agent works from its own prompt. |
| [02:27:18](../transcripts/2026-10-18.vtt#L5312) | Why an API, FastAPI stack | Explained browser to HTTP to FastAPI to Python; GET, POST, path and query, then Uvicorn, Starlette, Pydantic, OpenAPI, Swagger and curl. |
| [02:50:18](../transcripts/2026-10-18.vtt#L6172) | try_hello.py server demo | Wrote a small FastAPI app, ran it with uv run uvicorn, called it by browser and curl, and used the Swagger docs page. |
| [02:59:55](../transcripts/2026-10-18.vtt#L6640) | Swapping LLM provider, class close | Showed that changing get_llm to a ChatOpenAI or ChatAnthropic object changes every call. Next class covers Docker and GCP; no class on 7-8 Nov. |
| [04:31:18](../transcripts/2026-10-18.vtt#L11204) | Chroma store demo | Ran try_store.py and inspected the Chroma SQLite file to show chunks and embeddings. Q&A on ingestion and the upload endpoint. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:16:47](../transcripts/2026-10-18.vtt#L228) | Meridian course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | The agents, tools, prompts, middleware and FastAPI slides were followed throughout, and code blocks were copied from them. |
| [00:26:12](../transcripts/2026-10-18.vtt#L568) | try_agent.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_agent.py) | Created live with a single approval_needed tool and an agent, run to show the four-message trail. The repo copy is a later version that also has the FX tool. |
| [00:30:46](../transcripts/2026-10-18.vtt#L796) | LangChain docs quickstart | [docs.langchain.com](https://docs.langchain.com) | Opened for a quick revision of model and agent creation. |
| [00:40:16](../transcripts/2026-10-18.vtt#L1204) | Agent tools file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/tools.py) | Walked through tool by tool: sanctions, credit score, cross-border tax, FX check, expense category. |
| [00:47:52](../transcripts/2026-10-18.vtt#L1524) | Frankfurter exchange-rate API | Tool used in class | Free live FX API used by the FX tool. |
| [00:58:52](../transcripts/2026-10-18.vtt#L1972) | try_tools.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_tools.py) | Prints the tool name, description and arguments and calls the FX tool live, with 1% and 7% variance cases. |
| [01:11:14](../transcripts/2026-10-18.vtt#L2592) | Agent prompts file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/prompts.py) | Read: role, responsibilities, decision framework and output format for each agent. |
| [01:39:00](../transcripts/2026-10-18.vtt#L3264) | LangChain built-in middleware docs | [docs.langchain.com](https://docs.langchain.com) | Shown to point out the pre-built middleware list. |
| [01:40:37](../transcripts/2026-10-18.vtt#L3316) | Agent middleware file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/middleware.py) | Walked through PII, model and tool call limits, retries and the custom log tool calls middleware, with limits read from settings. |
| [01:48:24](../transcripts/2026-10-18.vtt#L3636) | try_middleware.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_middleware.py) | Run live to show email redaction and a model call limit of one stopping the agent. |
| [01:54:30](../transcripts/2026-10-18.vtt#L3912) | Audit team agents file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/agents.py) | Walked through create_specialized_agent, ProcurementSupervisor and run_audit with the CFO memo step. |
| [02:10:31](../transcripts/2026-10-18.vtt#L4496) | Audit lab (try_audit.py) | Shown on screen in class | Lab shown on a slide for learners to do themselves. |
| [02:50:18](../transcripts/2026-10-18.vtt#L6172) | try_hello.py FastAPI demo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_hello.py) | Typed in from the slide with a run block added using Claude, started with uvicorn on port 8001 and tried in the browser, Swagger /docs and curl. |
| [02:41:32](../transcripts/2026-10-18.vtt#L5772) | FastAPI technology slide | Shown on screen in class | Lists FastAPI, Uvicorn, Starlette, Pydantic, type hints, OpenAPI, Swagger and curl. |
| [03:01:28](../transcripts/2026-10-18.vtt#L6708) | LLM factory (rag/llm.py) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/llm.py) | Shown as the single place to change the model provider. |
| [03:03:00](../transcripts/2026-10-18.vtt#L6792) | CI/CD workflow and Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | Pointed to in the repo as the pipeline to be explained next class. |
| [04:31:18](../transcripts/2026-10-18.vtt#L11204) | try_store.py and Chroma SQLite file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_store.py) | Run again to refill the local Chroma store, then opened in a SQLite viewer to see chunks and embeddings. |
| [04:42:25](../transcripts/2026-10-18.vtt#L11772) | API upload endpoint | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | Previewed as the upload endpoint that will call the ingestion function from the front end. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:33:54](../transcripts/2026-10-18.vtt#L932) **Could RAG alone answer who must approve a purchase?** Yes, RAG will do that later; the simple tool was there to show how an agent works.
- [01:35:36](../transcripts/2026-10-18.vtt#L3108) **Why use a prompt file and not skills, and can prompts be split between code and file?** Skills are a different thing from prompts. Splitting is fine, but you combine the parts yourself; the agent will not.
- [02:18:20](../transcripts/2026-10-18.vtt#L4820) **All three agents get the same request, so how does each know what to do?** Each agent works from its own prompt and tools and reports its own part.
- [02:20:10](../transcripts/2026-10-18.vtt#L4972) **What risk checks does the risk agent make, and should output format use structured output?** Sanctions and credit score, ideally with a search tool added. Structured output is the better way, but either works.
- [02:22:15](../transcripts/2026-10-18.vtt#L5056) **How can ingestion read documents from SharePoint, Azure Blob or S3?** Use the service SDK (for example boto3 for S3) with proper authentication, then fetch at start-up or expose it as a tool; use MCP only if the company allows it.
- [02:46:20](../transcripts/2026-10-18.vtt#L5988) **Will Swagger show how the app uses the Frankfurter API?** No. Swagger documents only your own FastAPI routes; other documentation is separate.
- [02:58:20](../transcripts/2026-10-18.vtt#L6584) **Do FastAPI and a LangChain server run as two processes?** No. Nothing runs round the clock; the agent starts when a request arrives.
- [03:13:17](../transcripts/2026-10-18.vtt#L7336) **How is FastAPI different from MCP?** FastAPI serves our own application backend; MCP exposes tools to other AI clients. They are different use cases.
- [03:17:37](../transcripts/2026-10-18.vtt#L7544) **Does a chat LLM also create embeddings?** No, embedding models are separate, and a chat API does not return embeddings you can store.
- [03:41:24](../transcripts/2026-10-18.vtt#L8716) **How do we keep a long chat agent running for many users?** Keep the agent stateless and pass user ID and history with each call, rather than creating one agent per chat.
- [04:00:05](../transcripts/2026-10-18.vtt#L9632) **The Gemini model gives a high-demand error; what to do?** Create a key from a project linked to a real billing account; adding a small balance may be needed.
- [04:31:18](../transcripts/2026-10-18.vtt#L11204) **What vector database is used and what is stored?** Chroma locally (Google's service later); chunks and their vectors are stored, not whole documents, and queries are not stored by default.

## Assignments

- Run try_agent.py and read the message trail.
- Run try_tools.py and try other currencies with the FX tool.
- Replace the text output formats in the prompts with Pydantic response_format models.
- Run try_middleware.py and read the built-in and custom middleware docs.
- Do the audit lab: predict and run the approved, hold and rejected requests and read the logs.
- Run try_hello.py, use /docs and curl, and revise API basics.
- Keep a GCP account ready for the next class.

## About the recording

- Recording starts at 00:10:17; the agent topics begin at 00:16:47.
- A break is taken between 01:22:04 and 01:34:28.
- Open Q&A runs from about 03:10:00 to the end.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 28: Meridian AI: RAG backend code, file by file](../classes/2026-10-17-meridian-ai-rag-backend-code-file-by-file.md) · [All classes](../classes/README.md) · [Class 30: Meridian AI Part 1: API routes, main.py, logs, tests, frontend](../classes/2026-10-24-meridian-ai-part-1-api-routes-main-py-logs-tests.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
