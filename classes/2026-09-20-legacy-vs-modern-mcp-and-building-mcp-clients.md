# Class 22 · Sun 20 Sep 2026 · Legacy vs modern MCP, and building MCP clients

> The last MCP class: what changed in the 28 July 2026 spec, then a hands-on tour of client code, an agent loop, sampling, elicitation, ping, timeout and progress.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-20.vtt](../transcripts/2026-09-20.vtt) · **Recording:** 4 h 21 min · **Full notes:** [2026-09-20-legacy-vs-modern-mcp.md](../notes/2026-09-20-legacy-vs-modern-mcp.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/timetrack-project/mcp-client/` | [open](../modules/04-mcp/timetrack-project/mcp-client) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Repo | Live-Class-2026 repo, Complete MCP folder (`README.md`) | [open](../modules/04-mcp/timetrack-project/mcp-client/README.md) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/README.md) |
| Code | TimeTrack server main.py run over HTTP (`main.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/main.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/main.py) |
| Code | TimeTrack database module (`database.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/database.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/database.py) |
| Code | Raw SDK client (`01_raw_client.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/01_raw_client.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/01_raw_client.py) |
| Code | FastMCP client, manual vs async with (`02_fastmcp_client_explained.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/02_fastmcp_client_explained.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/02_fastmcp_client_explained.py) |
| Code | FastMCP client over HTTP (`03_fastmcp_client_http.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/03_fastmcp_client_http.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/03_fastmcp_client_http.py) |
| Code | Agent loop with Anthropic (`04_agent_loop.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) |
| Code | Sampling demo (`05_sampling_demo.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/05_sampling_demo.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/05_sampling_demo.py) |
| Code | Elicitation demo (`06_elicitation_demo.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/06_elicitation_demo.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/06_elicitation_demo.py) |
| Code | Ping and error demo (`07_ping_and_errors.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/07_ping_and_errors.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/07_ping_and_errors.py) |
| Code | Timeout and cancellation demo (`08_timeout_and_cancellation.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/08_timeout_and_cancellation.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/08_timeout_and_cancellation.py) |
| Code | Progress notifications demo (`09_progress_notifications.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/09_progress_notifications.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/09_progress_notifications.py) |
| Site | Official MCP docs (versions and changes) | [modelcontextprotocol.io](https://modelcontextprotocol.io/) |  |
| Site | MCP legacy vs modern explainer | [mcp-legacy-vs-modern.netlify.app](https://mcp-legacy-vs-modern.netlify.app/) |  |
| Doc | FastMCP docs (sampling handler, client) | [gofastmcp.com](https://gofastmcp.com/getting-started/whats-new) |  |
| Transcript | `2026-09-20.vtt` | [open](../transcripts/2026-09-20.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-20.vtt) |
| Notes | `2026-09-20-legacy-vs-modern-mcp.md` | [open](../notes/2026-09-20-legacy-vs-modern-mcp.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-20-legacy-vs-modern-mcp.md) |

## What was taught

The class opened with homework fixes (a hard-coded database path on Vercel, async calls, a hosted database) and the roadmap. The first half explained the legacy MCP model (handshake and session ID) against the modern stateless model, with analogies, using the course's legacy-vs-modern site and the spec pages. The second half built clients on the TimeTrack server: a raw SDK client, FastMCP clients over stdio and HTTP, and an Anthropic agent loop drawn on a whiteboard. It then ran demos of sampling (now removed in current FastMCP), elicitation in legacy mode, ping, errors, timeout and progress, and showed how LangChain and other frameworks wrap the same client. About an hour of open Q&A followed.

## Main ideas

- Everything built so far still runs; the modern spec (28 July 2026) is opt-in and most servers will stay on the legacy design for months.
- Legacy MCP uses an initialize handshake and an Mcp-Session-Id; modern MCP has no handshake and every request carries its own context, so any server instance can answer it.
- A server can only ask the user a question while it is handling a request the client already sent.
- Every MCP client does five things: create, handshake, call tools, use the response, close. 'async with client' does the cleanup for you.
- The AI model never calls tools itself: the client lists the tools, sends them to the model with the message, runs the tool the model picks, and loops until the model stops asking for tools.
- Sampling is deprecated and removed from current FastMCP; the replacement is for the tool to call an LLM provider directly with its own key.
- Elicitation, ping, timeout, cancellation and progress notifications still work; elicitation and ping need mode="legacy" on the client.
- LangChain's MCP adapter, CrewAI and AutoGen only build an MCP client for you underneath; servers are written with the MCP or FastMCP libraries.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:06:17](../transcripts/2026-09-20.vtt#L264) | Homework fixes and two enhancements | The database path must be made dynamic so Vercel can write; async database calls and a hosted database (filess.io) are set as homework. |
| [00:12:26](../transcripts/2026-09-20.vtt#L574) | Local database demo | He deletes the local db file and restarts main.py to show the database is re-created on every start, which a hosted database would avoid. |
| [00:16:58](../transcripts/2026-09-20.vtt#L829) | Repo layout and spec versions | Points to the Complete MCP and TimeTrack folders on GitHub, then opens the MCP docs to show the November 2025 and 28 July 2026 versions. |
| [00:21:42](../transcripts/2026-09-20.vtt#L1019) | Big shift: remember me vs tell me every time | Runs the server over HTTP, sends a curl initialize and shows the Mcp-Session-Id, then explains the stateless idea with the co-working badge analogy. |
| [00:30:50](../transcripts/2026-09-20.vtt#L1489) | Support call vs ticket; scaling | Explains why dropping the session ID lets any server answer any request, and answers worries about extra data and latency. |
| [00:39:01](../transcripts/2026-09-20.vtt#L1874) | Asking mid-task and the OTP pattern | Restaurant kitchen rule for server questions, then the OTP checkout analogy for how a reply can be picked up by another server. |
| [00:49:54](../transcripts/2026-09-20.vtt#L2319) | Headers, caching, tracing, apps | Covers Mcp-Method and Mcp-Name headers, ttlMs and cacheScope, trace context, and the new apps extension idea. |
| [00:59:22](../transcripts/2026-09-20.vtt#L2719) | Gone vs deprecated | Lists what is removed (handshake, ping, session header) and what is deprecated with a 12-month floor (roots, sampling, logging, old SSE), then previews ping, timeout and progress. |
| [01:07:16](../transcripts/2026-09-20.vtt#L3034) | Raw client on the TimeTrack server | Opens the client folder, runs uv sync and 01_raw_client.py, which starts main.py over stdio, handshakes, lists tools and calls list_projects. |
| [01:36:31](../transcripts/2026-09-20.vtt#L3894) | Five client steps and FastMCP client | After the break, explains the five client steps and async with, then runs 02 (manual vs async with) and 03 (HTTP to the Vercel server). |
| [01:49:11](../transcripts/2026-09-20.vtt#L4549) | Agent loop with Anthropic | Reads 04_agent_loop.py, exports the API key and runs it; a plain greeting makes no tool call, a project request makes two. |
| [02:04:53](../transcripts/2026-09-20.vtt#L5304) | Whiteboard of the agentic loop and LangChain adapter | Draws model, client and server and walks the stop-reason loop, then shows LangChain, CrewAI and AutoGen docs building the same client. |
| [02:22:10](../transcripts/2026-09-20.vtt#L6209) | Sampling demo | Explains sampling, shows it is removed in FastMCP 4, and runs 05_sampling_demo.py where summarize_week calls Anthropic directly. |
| [02:34:30](../transcripts/2026-09-20.vtt#L6809) | Elicitation demo | Runs 06_elicitation_demo.py with mode="legacy": 4 hours logs silently, 14 hours triggers the handler, then confirm and cancel branches (including typed Y). |
| [02:48:21](../transcripts/2026-09-20.vtt#L7539) | Ping, errors, timeout, progress | Runs 07 (ping true, missing-project error), 08 (1-second timeout vs 5-second slow tool, then a sleep in list_projects) and the progress handler demo. |
| [03:05:22](../transcripts/2026-09-20.vtt#L8389) | Open Q&A | Students ask about multi-server tool choice, LangChain and servers, upgrading, sampling use cases, client-server cardinality and raw vs adapter clients. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:10:49](../transcripts/2026-09-20.vtt#L489) | filess.io hosted database | not in the repo | Shown as a free 10 MB hosted SQL database for the homework; spelled out in class as filess.io, not used in code. |
| [00:16:58](../transcripts/2026-09-20.vtt#L829) | Live-Class-2026 repo, Complete MCP folder | [`README.md`](../modules/04-mcp/timetrack-project/mcp-client/README.md) | Opened on GitHub to show where the MCP and TimeTrack code lives. |
| [00:16:58](../transcripts/2026-09-20.vtt#L829) | Official MCP docs (versions and changes) | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Used to show the 2025 and 28 July 2026 versions, key changes, deprecations, versioning and transport pages. |
| [00:21:42](../transcripts/2026-09-20.vtt#L1019) | MCP legacy vs modern explainer | [mcp-legacy-vs-modern.netlify.app](https://mcp-legacy-vs-modern.netlify.app/) | Walked through for the analogies and the removed vs deprecated list. |
| [00:21:42](../transcripts/2026-09-20.vtt#L1019) | TimeTrack server main.py run over HTTP | [`main.py`](../modules/04-mcp/timetrack-project/mcp-client/main.py) | Started with uvicorn and hit with a curl initialize to show the session ID. The class opened with a Vercel-deployed copy as well. |
| [00:21:42](../transcripts/2026-09-20.vtt#L1019) | TimeTrack database module | [`database.py`](../modules/04-mcp/timetrack-project/mcp-client/database.py) | Its db path was made dynamic (environment variable) so a deployed copy can write. |
| [01:07:16](../transcripts/2026-09-20.vtt#L3034) | Raw SDK client | [`01_raw_client.py`](../modules/04-mcp/timetrack-project/mcp-client/client/01_raw_client.py) | Run live: stdio server as sub-process, initialize, list tools, call list_projects. |
| [01:39:44](../transcripts/2026-09-20.vtt#L4034) | FastMCP client, manual vs async with | [`02_fastmcp_client_explained.py`](../modules/04-mcp/timetrack-project/mcp-client/client/02_fastmcp_client_explained.py) | Run live to show the two ways of writing the five client steps. |
| [01:41:19](../transcripts/2026-09-20.vtt#L4129) | FastMCP client over HTTP | [`03_fastmcp_client_http.py`](../modules/04-mcp/timetrack-project/mcp-client/client/03_fastmcp_client_http.py) | Run against the deployed server URL; later pointed at the LangChain docs MCP server to list its tools. |
| [01:49:11](../transcripts/2026-09-20.vtt#L4549) | Agent loop with Anthropic | [`04_agent_loop.py`](../modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) | Run with a project-summary request and with a plain greeting; ANTHROPIC_API_KEY exported in the terminal. |
| [02:04:53](../transcripts/2026-09-20.vtt#L5304) | Agentic loop whiteboard | not in the repo | Drawn live on a whiteboard: model, MCP client, server, stop-reason loop. He said the whiteboard diagrams would be uploaded. |
| [02:17:31](../transcripts/2026-09-20.vtt#L5914) | LangChain MCP adapter docs | not in the repo | Shown to compare with the hand-built client; also CrewAI and AutoGen MCP pages. Not run. |
| [02:22:10](../transcripts/2026-09-20.vtt#L6209) | Sampling demo | [`05_sampling_demo.py`](../modules/04-mcp/timetrack-project/mcp-client/client/05_sampling_demo.py) | Run live; summarize_week in main.py calls Anthropic directly, no sampling handler. |
| [02:22:10](../transcripts/2026-09-20.vtt#L6209) | FastMCP docs (sampling handler, client) | [gofastmcp.com](https://gofastmcp.com/getting-started/whats-new) | Docs shown to explain the old sampling handler; the what's-new page is listed in the class notes as a class resource. |
| [02:34:30](../transcripts/2026-09-20.vtt#L6809) | Elicitation demo | [`06_elicitation_demo.py`](../modules/04-mcp/timetrack-project/mcp-client/client/06_elicitation_demo.py) | Run three ways: auto-confirm true, auto-confirm false, and typed Y/other input. |
| [02:48:21](../transcripts/2026-09-20.vtt#L7539) | Ping and error demo | [`07_ping_and_errors.py`](../modules/04-mcp/timetrack-project/mcp-client/client/07_ping_and_errors.py) | Run live: client.ping returned true; a missing project returned a tool error. |
| [02:51:24](../transcripts/2026-09-20.vtt#L7669) | Timeout and cancellation demo | [`08_timeout_and_cancellation.py`](../modules/04-mcp/timetrack-project/mcp-client/client/08_timeout_and_cancellation.py) | Run with a 1-second timeout against the 5-second slow tool, then against list_projects with a temporary sleep added. |
| [02:54:33](../transcripts/2026-09-20.vtt#L7849) | Progress notifications demo | [`09_progress_notifications.py`](../modules/04-mcp/timetrack-project/mcp-client/client/09_progress_notifications.py) | Run live: progress handler printed updates 1 to 4 of 5 from the slow tool. |

## Code folders

- [`modules/04-mcp/timetrack-project/mcp-client`](../modules/04-mcp/timetrack-project/mcp-client)

## Questions from class

- [00:35:43](../transcripts/2026-09-20.vtt#L1704) **Does the modern spec hurt latency or tokens, and do I need to change code?** Extra data per request is a small cost; the gain is easy scaling. Most servers and clients stay on the older version for a long time and nothing forces a change.
- [01:44:34](../transcripts/2026-09-20.vtt#L4274) **What is the in-memory transport and why two clients in file 02?** In-memory connects a client directly to a FastMCP server object in the same process. File 02 starts one client the manual way and one with async with.
- [02:00:05](../transcripts/2026-09-20.vtt#L5124) **Does the model call the tool, and do all models support tool use?** The model only asks for a tool; the client calls it and sends the result back. Other models (for example Grok or OpenRouter models) can be used with small code changes.
- [02:31:25](../transcripts/2026-09-20.vtt#L6634) **Is sampling controlled in code or called by FastMCP automatically?** The tool's own code decides; on older versions the client had to supply a sampling handler or the tool failed.
- [03:10:45](../transcripts/2026-09-20.vtt#L8639) **With many MCP servers connected, how does the AI pick the right tool?** It matches the request against tool names and descriptions; if it is ambiguous (for example Gmail vs Outlook) it asks back. If no tool fits, it cannot do the task.
- [03:20:01](../transcripts/2026-09-20.vtt#L9304) **When LangChain is the host, where does the MCP client come from?** LangChain's MCP adapter builds the client on top of FastMCP, which sits on the official SDK; the same handshake and tool discovery still happen.
- [03:40:42](../transcripts/2026-09-20.vtt#L10639) **How do we upgrade production projects to the modern spec?** If you only use LangChain or an agent with a server URL, nothing changes once the libraries update. Only teams who write their own clients and servers (for example using sampling) need real changes; an AI assistant can help migrate.
- [03:45:27](../transcripts/2026-09-20.vtt#L10904) **Can a Python server be used from any client language or framework?** Yes. The protocol matters, not the language; any client that speaks MCP can connect to any server.
- [04:10:11](../transcripts/2026-09-20.vtt#L12499) **Does one client connect to one server only?** In the old design it was one-to-one; with stateless requests, one client can use many servers and a server can serve many clients. Clients should be async.
- [04:13:47](../transcripts/2026-09-20.vtt#L12714) **For an agent product, use a raw SDK client or an adapter?** A raw client gives more control; an adapter gives easier logging and integration. Speed difference is not large.

## Assignments

- Make the database calls in the TimeTrack server asynchronous.
- Move the TimeTrack database from a local SQLite file to a hosted database (filess.io or similar) and keep the data across deployments.
- Read through the project code to be shared that week before the next class; he said a separate assignment would also be sent during the week.
- Revise the earlier classes; learn async/await in Python (he plans a separate recording).

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:05:22](../transcripts/2026-09-20.vtt#L8389) | Duration about 3 hours, and Q&A is a short table of seven questions. | The recording runs 4h21m. Teaching ends near 03:00:00 (wrap-up at 03:01:00); about 80 minutes of live student Q&A follows (multi-server tool choice, LangChain vs servers, upgrade strategy, sampling use cases, client-server cardinality, raw vs adapter client). |
| [01:16:32](../transcripts/2026-09-20.vtt#L3494) | The notes do not mention a break or the other topics in the long gap. | A break runs from about 01:16:32 to 01:28:40, followed by a discussion of a Udemy course access and review request (to 01:34:57). This is not technical content. |
| [01:49:11](../transcripts/2026-09-20.vtt#L4549) | The notes skip the agent loop entirely. | A large part of the class (01:49:11 to 02:17:31) was the Anthropic agent loop (04_agent_loop.py) with a whiteboard drawing, and showing LangChain, CrewAI and AutoGen docs. |
| [01:41:19](../transcripts/2026-09-20.vtt#L4129) | The notes do not mention the HTTP client or the docs server demo. | 03_fastmcp_client_http.py was run against the deployed server, and the same code was pointed at the LangChain docs MCP server to list its tools (about 01:47:39). |
| [00:10:49](../transcripts/2026-09-20.vtt#L489) | Homework fix: DB path made dynamic via an environment variable, shown at the start. | The path fix was mostly done while debugging at about 00:23:14 to 00:24:45, where the db was found being created under a tmp folder. It was a side fix, not a planned demo. |
| [02:03:10](../transcripts/2026-09-20.vtt#L5269) | Action item: recreate the curl initialize request and find the Mcp-Session-Id. | The curl demo was shown by the teacher (00:21:42) but was not given as homework. The assigned tasks were async calls, a hosted database, and reading the project code. |
| [02:34:30](../transcripts/2026-09-20.vtt#L6809) | The elicitation handler used input() to confirm, with mode="legacy". | The handler first returned true, then false, and only then was changed to a typed input() (about 02:43:43). mode="legacy" is correct. |
| [03:10:45](../transcripts/2026-09-20.vtt#L8639) | The notes do not cover the security-incident discussion. | A student asked about an AI-agent security incident (03:31:18 to 03:39:22); the teacher explained it briefly, said he had recorded a video on it, and was asked to stay on topic. |
| [00:15:27](../transcripts/2026-09-20.vtt#L754) | Notes footer says they were compiled from the Class 21 transcript. | This is the Class 22 recording (20 September); the footer is a typo. |

## About the recording

- Speech-to-text is noisy: 'Versal' for Vercel, 'Anthropic' sometimes as 'Tropic', 'Langchain' as 'Landchain', 'Horizon' for Horizon hosting; meaning is still clear.
- A few lines are garbled or mixed with another language; ambiguous passages were not used.
- The 'Python 0x' file numbers spoken in class match the files in the client folder (01 to 09).
- Timestamps are about 90 seconds apart in the teaching part, so times are 'at or just before' the moment.
- A long gap at 01:16:32 to 01:28:40 is a break; the recording has no real silence otherwise.

---

← [Class 21: Deploying the TimeTrack MCP Server: Horizon and Vercel](../classes/2026-09-19-deploying-the-timetrack-mcp-server-horizon-and.md) · [All classes](../classes/README.md) · [Class 23: LangChain MCP adapter and why multi-agent](../classes/2026-09-27-langchain-mcp-adapter-and-why-multi-agent.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
