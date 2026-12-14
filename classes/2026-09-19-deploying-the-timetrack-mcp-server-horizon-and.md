# Class 21 · Sat 19 Sep 2026 · Deploying the TimeTrack MCP Server: Horizon and Vercel

> A local MCP server is moved to the internet, first on Prefect Horizon and then on Vercel, and the idea of building your own MCP client is introduced.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-19.vtt](../transcripts/2026-09-19.vtt) · **Recording:** 4 h 59 min · **Full notes:** [2026-09-19-mcp-deployment.md](../notes/2026-09-19-mcp-deployment.md)

## The class at a glance

```mermaid
flowchart LR
  A["STDIO vs HTTP"] --> B["Run app with uvicorn"]
  B --> C["Call MCP with curl"]
  C --> D["Deploy on Horizon"]
  D --> E["Deploy on Vercel"]
  E --> F["Why build MCP client"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/timetrack-project/timetrack-server/` | [open](../modules/04-mcp/timetrack-project/timetrack-server) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | TimeTrack main.py (FastAPI app with MCP mounted at /mcp) (`main.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/main.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/main.py) |
| Code | main_to_understand.py (`main_to_understand.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) |
| Code | TimeTrack database.py (`database.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/database.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/database.py) |
| Doc | curl commands for MCP over HTTP (`mcp_htttp_connection.txt`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/mcp_htttp_connection.txt) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/mcp_htttp_connection.txt) |
| Doc | Steps to deploy a remote MCP server (`steps_to_remote_mcp.txt`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/steps_to_remote_mcp.txt) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/steps_to_remote_mcp.txt) |
| Code | dummy.py calculator MCP server (`dummy.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/dummy.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/dummy.py) |
| Code | MCP client examples (mcp-client-and-advanced) (`04_agent_loop.py`) | [open](../modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) |
| Slides | MCP server slides (`MCP-Server.pdf`) | [open](../modules/04-mcp/slides/MCP-Server.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/slides/MCP-Server.pdf) |
| Site | Prefect Horizon | [horizon.prefect.io](https://horizon.prefect.io) |  |
| Site | Vercel | [vercel.com](https://vercel.com) |  |
| Site | MCP legacy vs modern | [mcp-legacy-vs-modern.netlify.app](https://mcp-legacy-vs-modern.netlify.app/) |  |
| Transcript | `2026-09-19.vtt` | [open](../transcripts/2026-09-19.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-19.vtt) |
| Notes | `2026-09-19-mcp-deployment.md` | [open](../notes/2026-09-19-mcp-deployment.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-19-mcp-deployment.md) |

## What was taught

The class began with a short interview-preparation talk, then compared local STDIO and remote HTTP servers and ran the TimeTrack app locally with uvicorn, with the MCP endpoint mounted at /mcp. The instructor called the endpoint by hand with curl (initialize, then tools/list using the session ID). The code was pushed to a new GitHub repo and deployed on Prefect Horizon, along with a small calculator server that needs no API. The class saw that Horizon asks for sign-in on the free plan, so the full app was also deployed on Vercel with deployment protection turned off, and the class connected it to Claude and logged entries. The last teaching block explained why an MCP client is needed, how the agent loop works, and the two homework improvements (real database, async). The rest of the session was open questions.

## Main ideas

- STDIO servers run on your own machine for one client; HTTP servers run elsewhere and can serve many clients, so shared enterprise MCP servers use HTTP.
- `uv run fastmcp run main.py` starts only the MCP server, while `uv run uvicorn main:app` starts the whole FastAPI app with MCP mounted at /mcp.
- A browser cannot talk to an MCP endpoint; you send JSON-RPC POST requests, first initialize (which returns a session ID) and then calls such as tools/list.
- To deploy, push a clean repo (main.py, database.py, pyproject.toml, uv.lock), keep the local DB and venv out with .gitignore, and let the host rebuild; the database file is created fresh on the server.
- Horizon hosts the MCP piece and asks for sign-in on the free plan, with open access on a paid plan; Vercel hosts the whole app and allows open access once deployment protection is turned off.
- Each deployment runs db init and creates a fresh SQLite file, so a separate real database is the way to keep data across deployments.
- An MCP server does not need an API underneath it; the calculator example has no API at all.
- The model never calls a tool. The client lists the tools, sends them to the model, runs the tool the model asks for, and loops; this is harness engineering.
- Use a plain API, not MCP, for fixed steps that must run on every transaction; MCP helps when an AI needs to discover a wide set of tools.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:05](../transcripts/2026-09-19.vtt#L4) | Interview preparation talk | A student shared the ML, RAG and coding topics from a recent interview, which set the context for the day. |
| [00:09:08](../transcripts/2026-09-19.vtt#L334) | Agenda for the day | HTTP vs STDIO, hosting the server, productionizing, MCP client with sampling and ping, then modern vs legacy architecture. |
| [00:15:18](../transcripts/2026-09-19.vtt#L639) | STDIO vs HTTP comparison | Used the comparison table to explain where each runs, speed, who can use it, and why enterprise servers are HTTP. |
| [00:21:40](../transcripts/2026-09-19.vtt#L919) | Run the full app with uvicorn | Walked through main.py, started it with uvicorn from the timetrack folder, and showed the website, /api routes and the /mcp endpoint. |
| [00:35:56](../transcripts/2026-09-19.vtt#L1559) | Server-only HTTP command | Used ChatGPT to get the command and ran `fastmcp run main.py` with HTTP transport on port 8001 to show a bare MCP server. |
| [00:39:01](../transcripts/2026-09-19.vtt#L1704) | Calling MCP with curl | Sent an initialize POST, read the session ID, then sent tools/list with that ID and read the four tools back. |
| [00:46:53](../transcripts/2026-09-19.vtt#L2114) | Ways to host an MCP server | Listed Prefect Horizon, Vercel or Netlify, PyPI and Docker, and opened the Horizon site. |
| [00:59:44](../transcripts/2026-09-19.vtt#L2734) | Steps for remote MCP and GitHub push | Wrote the steps file, created a new public repo, and had Claude push the TimeTrack folder with a .gitignore. |
| [01:15:39](../transcripts/2026-09-19.vtt#L3454) | Deploy on Horizon | Connected GitHub to Horizon, selected the repo, set entry point main.py with the mcp object, and watched the build succeed. |
| [01:20:25](../transcripts/2026-09-19.vtt#L3654) | Use the Horizon server from an MCP chat client | Listed projects, logged a 10-hour entry, listed again to see the new project; later pushed a calculator server as a second deployment. |
| [01:59:11](../transcripts/2026-09-19.vtt#L5059) | Claude connector and authorization | Added the server as a custom connector in Claude, explained the sign-in Horizon requires, and logged an entry after authorizing. |
| [02:13:30](../transcripts/2026-09-19.vtt#L5804) | Move the app to Vercel | Imported the same repo on Vercel and deployed the whole app, then showed /mcp live on it. |
| [02:22:52](../transcripts/2026-09-19.vtt#L6324) | Open access on Vercel | Turned off the Vercel deployment protection, connected Claude, and logged entries that appear on the website. |
| [02:38:29](../transcripts/2026-09-19.vtt#L7244) | Why you need your own MCP client | Explained harness engineering and walked through the client agent loop code: list tools, send to Anthropic, run tool, append result. |
| [03:01:43](../transcripts/2026-09-19.vtt#L8759) | Homework ideas and wrap-up | Named two improvements, a real database and async calls, and previewed LangChain MCP for the next class. |
| [03:04:19](../transcripts/2026-09-19.vtt#L8889) | Open questions from students | Open Q&A on state, tool selection, API vs MCP, scaling, uvx, MCP gateways, read-only guardrails, VS Code and the protocol. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:21:40](../transcripts/2026-09-19.vtt#L919) | TimeTrack main.py (FastAPI app with MCP mounted at /mcp) | [`main.py`](../modules/04-mcp/timetrack-project/timetrack-server/main.py) | Walked through and run with uvicorn; MCP mounted at /mcp. |
| [00:13:45](../transcripts/2026-09-19.vtt#L584) | main_to_understand.py | [`main_to_understand.py`](../modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) | The line-by-line version from the previous class, kept for understanding the code; main.py is the version used for the app. |
| [01:15:39](../transcripts/2026-09-19.vtt#L3454) | TimeTrack database.py | [`database.py`](../modules/04-mcp/timetrack-project/timetrack-server/database.py) | Shown to explain that init_db creates a fresh SQLite file on the server. |
| [00:39:01](../transcripts/2026-09-19.vtt#L1704) | curl commands for MCP over HTTP | [`mcp_htttp_connection.txt`](../modules/04-mcp/timetrack-project/timetrack-server/mcp_htttp_connection.txt) | Initialize and tools/list requests created in a new file and run in the terminal. |
| [00:59:44](../transcripts/2026-09-19.vtt#L2734) | Steps to deploy a remote MCP server | [`steps_to_remote_mcp.txt`](../modules/04-mcp/timetrack-project/timetrack-server/steps_to_remote_mcp.txt) | Written in class as the checklist: clean repo, required files, push to GitHub, connect Horizon. |
| [01:43:18](../transcripts/2026-09-19.vtt#L4264) | dummy.py calculator MCP server | [`dummy.py`](../modules/04-mcp/timetrack-project/timetrack-server/dummy.py) | Generated by Claude in class as an MCP server with no API; pushed and deployed as a second Horizon server and tested with 5 plus 3. |
| [00:46:53](../transcripts/2026-09-19.vtt#L2114) | Prefect Horizon | [horizon.prefect.io](https://horizon.prefect.io) | Hosted both servers; its sign-in requirement on the free plan was explained, with open access available on a paid plan. |
| [00:59:44](../transcripts/2026-09-19.vtt#L2734) | New GitHub repo for the TimeTrack server | Live demo in class | Created in class and filled with the timetrack folder so Horizon and Vercel could build from it. |
| [02:13:30](../transcripts/2026-09-19.vtt#L5804) | Vercel | [vercel.com](https://vercel.com) | Deployed the full TimeTrack app from the same repo; deployment protection turned off to allow open MCP access. |
| [01:59:11](../transcripts/2026-09-19.vtt#L5059) | Claude custom connector | Tool used in class | Used to connect the Horizon and Vercel MCP URLs and call list projects and log time. |
| [03:57:33](../transcripts/2026-09-19.vtt#L11949) | Online MCP playground clients | Tool used in class | Described as ways to test a hosted server by manual calls and with AI. |
| [02:40:05](../transcripts/2026-09-19.vtt#L7319) | MCP client examples (mcp-client-and-advanced) | [`04_agent_loop.py`](../modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) | Client code walked through (agent loop); the instructor planned to run it in the next class. |
| [02:32:15](../transcripts/2026-09-19.vtt#L6884) | MCP legacy vs modern | [mcp-legacy-vs-modern.netlify.app](https://mcp-legacy-vs-modern.netlify.app/) | Shared as reading for the next class. |
|  | MCP server slides | [`MCP-Server.pdf`](../modules/04-mcp/slides/MCP-Server.pdf) | Slides on building and deploying MCP servers, shared with the MCP classes. |

## Code folders

- [`modules/04-mcp/timetrack-project/timetrack-server`](../modules/04-mcp/timetrack-project/timetrack-server)

## Questions from class

- [00:29:39](../transcripts/2026-09-19.vtt#L1324) **What is the difference between uv run fastmcp and running main.py with Python?** fastmcp run starts only the MCP server object; running the app with uvicorn starts the whole FastAPI app with the MCP server mounted inside it.
- [00:53:08](../transcripts/2026-09-19.vtt#L2434) **How do MCP tools call API functions?** They can call the function directly, as get_timesheet calls a db function; there is no need for a separate HTTP request.
- [01:35:06](../transcripts/2026-09-19.vtt#L3909) **Can I build an MCP server first as a data analyst without learning FastAPI?** Yes, the earlier servers had no FastAPI; this app is used only to mimic a real use case.
- [02:07:07](../transcripts/2026-09-19.vtt#L5479) **Why is data reset after a new deployment?** Each deployment runs db init again and creates a fresh database; a new chat does not. A separate database keeps the data.
- [03:05:23](../transcripts/2026-09-19.vtt#L8944) **How do I keep memory at instance, session and thread level on a hosted MCP server?** Instance and session are easier; thread level needs low-level code to track which thread handles which request.
- [03:07:10](../transcripts/2026-09-19.vtt#L9034) **When Claude connects to the hosted app, does it use curl, Postman or GET?** It uses the MCP protocol: an initialize POST with JSON-RPC, then further calls; curl and Postman are just ways for us to send the same thing.
- [03:10:01](../transcripts/2026-09-19.vtt#L9189) **Does passing tools to an agent limit its context?** No, it expands what the agent can do by giving it outside abilities.
- [03:16:19](../transcripts/2026-09-19.vtt#L9524) **Should a fixed per-transaction check in a payment system use MCP?** No, use a plain API call on that path; MCP adds a step where the model chooses tools, which can be slow or wrong.
- [03:23:36](../transcripts/2026-09-19.vtt#L9929) **Can we send only the one needed tool out of 15 to save tokens?** You can filter tools by role or use a cheaper model to choose, but if all 15 are relevant the model must see all of them.
- [03:47:41](../transcripts/2026-09-19.vtt#L11384) **What is the difference between uv and uvx?** uv works inside your project; uvx runs a tool in a temporary isolated environment without changing the project, like npx.
- [04:12:21](../transcripts/2026-09-19.vtt#L13014) **How can one MCP setup reach several databases?** Build one custom server over all of them or use an MCP gateway that aggregates several servers.
- [04:13:34](../transcripts/2026-09-19.vtt#L13089) **How do I make a production DB connection read-only?** Read an environment variable at startup and only register the read tools when it says read-only.
- [04:40:39](../transcripts/2026-09-19.vtt#L14904) **Does MCP over HTTP use PATCH or DELETE like a REST API?** No, MCP follows its own protocol over one endpoint; operations are tools, and a tool can call any API underneath.

## Assignments

- Replace the local SQLite database with a real database for the TimeTrack server.
- Make the database calls asynchronous so requests can run at the same time.
- Read the MCP legacy vs modern page (the Netlify link) before the next class.

## About the recording

- A break of about 11 minutes follows 01:23:36; teaching resumes at 01:35:06.
- Open questions from students begin at 03:04:19.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 20: MCP: Connecting Servers to Hosts, Time Tracker Project](../classes/2026-09-13-mcp-connecting-servers-to-hosts-time-tracker.md) · [All classes](../classes/README.md) · [Class 22: Legacy vs modern MCP, and building MCP clients](../classes/2026-09-20-legacy-vs-modern-mcp-and-building-mcp-clients.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
