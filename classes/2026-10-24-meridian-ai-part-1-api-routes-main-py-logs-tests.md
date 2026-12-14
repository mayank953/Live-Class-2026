# Class 30 · Sat 24 Oct 2026 · Meridian AI Part 1: API routes, main.py, logs, tests, frontend

> The Meridian AI backend is finished and run locally: FastAPI schemas and routes, main.py, structured logging, pytest tests, then the React frontend in two run modes.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-24.vtt](../transcripts/2026-10-24.vtt) · **Recording:** 4 h 08 min · **Full notes:** [2026-10-24-meridian-ai.md](../notes/2026-10-24-meridian-ai.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Site | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Code | API schemas | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/schemas.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/schemas.py) |
| Code | API endpoints (routers) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/endpoints.py) |
| Code | API main entry point | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/main.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/main.py) |
| Code | Sample documents | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/sample_docs/aldermoor_procurement_policy.pdf) |
| Code | Custom logger | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/logger/custom_logger.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/logger/custom_logger.py) |
| Code | Test files | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/tests/test_api.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/tests/test_api.py) |
| Code | Modes and middleware tests | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/tests/test_modes_and_middleware.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/tests/test_modes_and_middleware.py) |
| Code | Frontend app (React, Vite) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/frontend/package.json) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/frontend/package.json) |
| Code | Frontend API client | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/frontend/src/lib/api.ts) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/frontend/src/lib/api.ts) |
| Code | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) |  |
| Transcript | `2026-10-24.vtt` | [open](../transcripts/2026-10-24.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-24.vtt) |
| Notes | `2026-10-24-meridian-ai.md` | [open](../notes/2026-10-24-meridian-ai.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-24-meridian-ai.md) |

## What was taught

The class recapped the project so far, then built the API layer: Pydantic request shapes (checked with a try file), the four routers, health vs status, a cached supervisor and a thread pool for slow PDF ingestion. It then assembled main.py (lifespan, CORS, error handlers), started the server with uv/uvicorn and tested it with curl and the /docs page. After a break it covered structured JSON logs (levels, console vs file, tail and grep) and the 17 pytest tests that mock the model, including a live failure fix. The last part copied in the React frontend, ran it on port 3000 and on one server at 8080, listed what Part 1 does not do, and previewed the Dockerfile for Part 2. A long Q&A followed.

## Main ideas

- Pydantic checks every request at the door, so a bad body gets a 422 reply that names the missing field before any model code or cost.
- Routes are grouped into four routers (health, status, agent, rag) with prefixes, and the agents and RAG code already built are only called by them, not rewritten.
- /health says the process is alive and must stay cheap; /status reports the parts (mode, storage, Chroma, models) and both can be polled by a monitor.
- Slow, blocking work such as PDF ingestion runs in a thread pool so the server stays responsive.
- Build a project bottom-up, then read it top-down from main.py, which wires routers, CORS, lifespan and error handlers.
- Logs are JSON lines with timestamp, level and event; check which handler each logger really writes to, and use tail and grep to read them.
- Tests must not call Gemini or the network: fake settings and monkeypatch the model call, and a failing test is a signal to read the code.
- The frontend only talks to the backend through one api.ts file; it runs as two servers (3000 and 8080) in development or as one server after a build.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:12](../transcripts/2026-10-24.vtt#L4) | Recap of the project so far | Revises setup, settings, RAG, the audit team and the service layer, and says Part 1 is the local run. |
| [00:12:34](../transcripts/2026-10-24.vtt#L574) | Request shapes and bad requests | Explains the happy path and how Pydantic makes FastAPI refuse a bad body with a 422. |
| [00:17:19](../transcripts/2026-10-24.vtt#L774) | schemas.py and try_schema | Copies schemas.py (audit and query shapes) and runs a try file that prints a valid request and catches a ValidationError. |
| [00:23:29](../transcripts/2026-10-24.vtt#L1074) | Hexagonal pattern and route list | Mentions the hexagonal design idea, then lists the planned routes: health, status, agent audit, rag ask, upload, uploads, ingest. |
| [00:26:34](../transcripts/2026-10-24.vtt#L1229) | endpoints.py setup | Walks through imports, the four routers with prefixes, the in-memory upload list and the LRU-cached supervisor. |
| [00:36:03](../transcripts/2026-10-24.vtt#L1714) | Health, polling and uptime monitoring | Explains why health and status make no AI call, and shows an uptime monitoring service pinging a hosted server. |
| [00:56:18](../transcripts/2026-10-24.vtt#L2814) | Upload flow and thread pool | Reads the upload route: temp folder, only PDFs, save, ingest in a worker thread, zero-chunk warning. |
| [01:04:08](../transcripts/2026-10-24.vtt#L3159) | main.py and CORS | Builds the entry point with lifespan, log upload in cloud mode, CORS and the error handlers, then explains CORS. |
| [01:15:07](../transcripts/2026-10-24.vtt#L3659) | Run the server, curl and /docs | Starts uvicorn on 8080, hits /api/health, hits upload with curl (bad key error, then fixed) and tries /docs. |
| [01:36:07](../transcripts/2026-10-24.vtt#L4244) | Back from the break; logging | After a gap in the recording, teaches the structured-log slide, levels, where each logger writes, and uses ls, tail and grep on the log file. |
| [02:00:48](../transcripts/2026-10-24.vtt#L5444) | Tests: fake config and pytest run | Copies the 17 tests, explains mocking and monkeypatch, runs pytest, fixes a failing middleware test and gets it passing. |
| [02:16:09](../transcripts/2026-10-24.vtt#L6239) | React frontend copied in | Shows the stack, package.json and api.ts, runs npm install and npm run dev, then uploads PDFs and asks questions in the UI. |
| [02:39:31](../transcripts/2026-10-24.vtt#L7494) | Two ways to run the app | Shows the browser Network tab for the two-server mode (3000 and 8080), then npm run build and one server on 8080. |
| [02:53:37](../transcripts/2026-10-24.vtt#L8294) | What Part 1 does not do; Dockerfile preview | Lists the known gaps and previews the Dockerfile for Part 2. |
| [03:01:25](../transcripts/2026-10-24.vtt#L8729) | Open Q&A | Doubts on LLM state, JSON logs, readiness probes, a prompt value mismatch, LCEL, mocking and test purpose, project metrics for interviews, company without API keys. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:20](../transcripts/2026-10-24.vtt#L119) | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Opened as the revision deck and as the place to copy the test and try files from; the link is in the course links. |
| [00:17:19](../transcripts/2026-10-24.vtt#L774) | API schemas | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/schemas.py) | Copied in and read: audit request and response, query request and response. |
| [00:20:24](../transcripts/2026-10-24.vtt#L909) | try_schema.py | not in the repo | Written and run in class with uv run; it is not in the project repo file list. |
| [00:26:34](../transcripts/2026-10-24.vtt#L1229) | API endpoints (routers) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | Read section by section: routers, upload history, lru_cache(maxsize=1) supervisor, audit and rag routes. |
| [00:36:03](../transcripts/2026-10-24.vtt#L1714) | Uptime monitoring service | not in the repo | Shown on screen as an example of pinging a health URL; the service name is only spoken and no link was given. |
| [01:04:08](../transcripts/2026-10-24.vtt#L3159) | API main entry point | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/main.py) | Copied in, explained and started with uvicorn on port 8080. |
| [01:15:07](../transcripts/2026-10-24.vtt#L3659) | Sample documents | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | Uploaded with curl to the upload route; the first try failed on a wrong path and a decommissioned key. |
| [01:43:54](../transcripts/2026-10-24.vtt#L4619) | Structured logging slide (interactive) | not in the repo | Clickable log-line slide in the course deck, used to explain fields, levels and where each log goes. |
| [01:56:10](../transcripts/2026-10-24.vtt#L5204) | Custom logger | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/logger/custom_logger.py) | Shown again to explain the console handler, file handler and JSON rendering. |
| [02:03:50](../transcripts/2026-10-24.vtt#L5604) | Test files | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/tests/test_api.py) | Copied in with conftest.py and test_modes_and_middleware.py; the 17 tests were run with pytest. |
| [02:11:32](../transcripts/2026-10-24.vtt#L5999) | Modes and middleware tests | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/tests/test_modes_and_middleware.py) | One test failed in the run and was edited live until it passed. |
| [02:19:13](../transcripts/2026-10-24.vtt#L6389) | Frontend app (React, Vite) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/frontend/package.json) | Copied in, installed with npm install and started with npm run dev on port 3000. |
| [02:23:51](../transcripts/2026-10-24.vtt#L6629) | Frontend API client | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/frontend/src/lib/api.ts) | The one file that calls the backend; base URL differs between dev and the built single-server mode. |
| [02:55:14](../transcripts/2026-10-24.vtt#L8379) | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) | Previewed only, to show it repeats the npm build and pip install steps; the deploy is next class. |
| [03:25:12](../transcripts/2026-10-24.vtt#L10189) | Meridian AI learner repo | [github.com](https://github.com/mayank953/meridian-ai-learner) | Pointed to as the current GitHub project that has the local run; the older zip from early October differs. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:43:47](../transcripts/2026-10-24.vtt#L2129) **What is an uptime robot and how is it set up?** A service that calls your health URL every few minutes and alerts you when it goes down; you add a website and its URL.
- [00:48:24](../transcripts/2026-10-24.vtt#L2399) **Why use an LRU cache instead of a normal cache, and can routers share one parent prefix?** The cache is only to build the supervisor once. Routers already share the /api prefix and add their own sub-prefix.
- [01:00:53](../transcripts/2026-10-24.vtt#L2994) **How do we decide where to use async?** Use async with await for work that can wait on I/O; blocking work goes to a thread pool. A separate async crash course was planned.
- [03:01:27](../transcripts/2026-10-24.vtt#L8739) **Do follow-up LLM calls need the earlier embeddings as history?** LLM calls are stateless, so any history has to be sent again with the new request.
- [03:02:03](../transcripts/2026-10-24.vtt#L8774) **How were the logs written as JSON fields instead of plain text?** The custom logger configures the handlers and formats each record as JSON; it can be switched to plain text.
- [03:14:02](../transcripts/2026-10-24.vtt#L9509) **How does a second agent get the first agent's output?** Here the agents run separately, one after another. If one depends on another, pass its result into the next prompt.
- [03:16:17](../transcripts/2026-10-24.vtt#L9644) **How do we handle dev, test and UAT environments?** The project switches on app mode today; an environment setting can be added the same way.
- [03:21:12](../transcripts/2026-10-24.vtt#L9964) **Should health use readiness and liveness probes?** That is the Kubernetes style for microservices; it is left for a later project.
- [03:35:08](../transcripts/2026-10-24.vtt#L10989) **What do the 17 tests check, and what is mocking?** They are API and module level unit tests; the model call is replaced by a fake answer so no key or money is needed. He broke a test live (a non-PDF file being skipped) to show it.
- [03:52:04](../transcripts/2026-10-24.vtt#L12204) **Why does conftest build fake settings?** So tests run with a fake key and project and no cloud, and stay fast and free.
- [04:04:06](../transcripts/2026-10-24.vtt#L12964) **Is one server or two better for frontend and backend?** Neither is required; two is easier to manage, one is simpler for a small app.
- [04:05:07](../transcripts/2026-10-24.vtt#L13069) **How to build RAG when the company gives only a Copilot subscription and no API keys?** RAG needs API access, otherwise a local model; ask the company to host one.

## Assignments

- Revise Part 1 and read the code file by file before Part 2.
- Create a Google Cloud account before the next class (a trial account is fine).
- Try breaking requests and tests yourself (missing fields, wrong routes) to see the errors.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [00:12:34](../transcripts/2026-10-24.vtt#L574) | Nothing on the request shapes, schemas.py or the try_schema file run. | The first teaching block (00:12:34 to 00:23:29) covers Pydantic request shapes, schemas.py and a try file; the notes skip it. |
| [00:36:03](../transcripts/2026-10-24.vtt#L1714) | Polling was only mentioned in general, around five-second intervals. | The class showed a real uptime monitoring service on a hosted server and answered questions about it; the notes miss this. |
| [02:16:09](../transcripts/2026-10-24.vtt#L6239) | The UI demo covers Agent / audit as a working screen. | Only upload, document Q&A and system status were run; the audit was not run in the UI and was left for later. |
| [01:36:07](../transcripts/2026-10-24.vtt#L4244) | Appears to be one continuous class. | There is a gap in the recording from 01:24:26 to 01:36:07 (a break), and the notes do not mention it. |
| [03:23:20](../transcripts/2026-10-24.vtt#L10059) | No mention of a prompt versus code mismatch. | A student noticed a different approval amount in the controller prompt and the agent code. The instructor said it was a leftover from local testing and not pushed. |
| [01:39:17](../transcripts/2026-10-24.vtt#L4394) | Teaching only; no mention of other content. | A stretch around 01:39:17 to 01:42:22 shares free course links and asks for ratings; this is not Meridian content. |
| [03:06:25](../transcripts/2026-10-24.vtt#L9019) | Q&A section is not covered. | About an hour of Q&A covers interview metrics, chaos engineering, LCEL, testing and mocking, and working without API keys. |
| [00:23:29](../transcripts/2026-10-24.vtt#L1074) | No mention of the hexagonal design pattern. | It is mentioned as a pattern where request and response checks sit at the edges; he plans to cover it in a later project. |

## About the recording

- Transcript starts at 00:00:12 after setup chatter.
- Gap in timestamps from 01:24:26 to 01:36:07 (a break, nothing recorded).
- From 03:01:25 the file is one line per speaker turn; the class is mostly open Q&A.
- Speech to text garbles many terms (for example Pydantic, Uvicorn, Chroma) and some sentences are unclear.
- Live screen actions (file contents on screen) are inferred from what is said, so some details are uncertain.

---

← [Class 29: Meridian AI: agents, tools, middleware, FastAPI basics](../classes/2026-10-18-meridian-ai-agents-tools-middleware-fastapi.md) · [All classes](../classes/README.md) · [Class 31: Dockerizing Meridian AI and preparing for GCP deploy](../classes/2026-10-25-dockerizing-meridian-ai-and-preparing-for-gcp.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
