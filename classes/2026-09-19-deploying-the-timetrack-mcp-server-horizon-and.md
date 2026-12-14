# Class 21 · Sat 19 Sep 2026 · Deploying the TimeTrack MCP Server: Horizon and Vercel

> A local MCP server is moved to the internet, first on Prefect Horizon and then on Vercel, and the idea of building your own MCP client is introduced.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-19.vtt](../transcripts/2026-09-19.vtt) · **Recording:** 4 h 59 min · **Full notes:** [2026-09-19-mcp-deployment.md](../notes/2026-09-19-mcp-deployment.md)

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
| Site | Prefect Horizon | [horizon.prefect.io](https://horizon.prefect.io) |  |
| Site | Vercel | [vercel.com](https://vercel.com) |  |
| Site | MCP legacy vs modern | [mcp-legacy-vs-modern.netlify.app](https://mcp-legacy-vs-modern.netlify.app/) |  |
| Transcript | `2026-09-19.vtt` | [open](../transcripts/2026-09-19.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-19.vtt) |
| Notes | `2026-09-19-mcp-deployment.md` | [open](../notes/2026-09-19-mcp-deployment.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-19-mcp-deployment.md) |

## What was taught

After a short interview-experience talk from a student, the class compared local STDIO and remote HTTP servers and ran the TimeTrack app locally with uvicorn, with the MCP endpoint mounted at /mcp. The instructor called the endpoint by hand with curl (initialize, then tools/list using the session ID). The code was pushed to a new GitHub repo and deployed on Prefect Horizon, along with a small calculator server with no API. Horizon forced a sign-in that can only be removed on a paid plan, so the app was redeployed on Vercel with deployment protection turned off, and anyone in class could connect it to Claude and log entries. The last teaching block explained why an MCP client is needed, how the agent loop works, and the two homework improvements (real database, async). The rest of the session was open questions.

## Main ideas

- STDIO servers run on your own machine for one client; HTTP servers run elsewhere and can serve many clients, so shared enterprise MCP servers use HTTP.
- `uv run fastmcp run main.py` starts only the MCP server, while `uv run uvicorn main:app` starts the whole FastAPI app with MCP mounted at /mcp.
- A browser cannot talk to an MCP endpoint; you must send JSON-RPC POST requests, first initialize (which returns a session ID) and then calls such as tools/list.
- To deploy, push a clean repo (main.py, database.py, pyproject.toml, uv.lock), keep the local DB and venv out with .gitignore, and let the host rebuild; the database file is created fresh on the server.
- Horizon hosts only the MCP piece and puts a login wall on it that needs a paid plan to remove; Vercel hosts the whole app and works once deployment protection is turned off.
- Re-deploying re-runs db init, so the in-server SQLite data is wiped; a real separate database is the proper fix.
- An MCP server does not need an API underneath it; the calculator example has no API at all.
- The model never calls a tool. The client lists the tools, sends them to the model, runs the tool the model asks for, and loops; this is harness engineering.
- Use a plain API, not MCP, for fixed steps that must run on every transaction; MCP helps when an AI needs to discover a wide set of tools.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:05](../transcripts/2026-09-19.vtt#L4) | Interview experience from a student | A student shares the ML, RAG and coding questions asked in a recent interview; the instructor mentions an open role. |
| [00:09:08](../transcripts/2026-09-19.vtt#L334) | Agenda for the day | HTTP vs STDIO, hosting the server, productionizing, MCP client with sampling and ping, then modern vs legacy architecture. |
| [00:15:18](../transcripts/2026-09-19.vtt#L639) | STDIO vs HTTP comparison | Uses the comparison table to explain where each runs, speed, who can use it, and why enterprise servers are HTTP. |
| [00:21:40](../transcripts/2026-09-19.vtt#L919) | Run the full app with uvicorn | Walks through main.py, starts it with uvicorn from the timetrack folder, and shows the website, /api routes and the /mcp endpoint. |
| [00:35:56](../transcripts/2026-09-19.vtt#L1559) | Server-only HTTP command | Asks ChatGPT for the command and runs `fastmcp run main.py` with HTTP transport on port 8001 to show a bare MCP server. |
| [00:39:01](../transcripts/2026-09-19.vtt#L1704) | Calling MCP with curl | Sends an initialize POST, reads the session ID, then sends tools/list with that ID and reads the four tools back. |
| [00:46:53](../transcripts/2026-09-19.vtt#L2114) | Ways to host an MCP server | Lists Prefect Horizon, Vercel or Netlify, PyPI and Docker, and opens the Horizon site. |
| [00:59:44](../transcripts/2026-09-19.vtt#L2734) | Steps for remote MCP and GitHub push | Writes the steps file, creates a new public repo, and has Claude push the TimeTrack folder with a .gitignore. |
| [01:15:39](../transcripts/2026-09-19.vtt#L3454) | Deploy on Horizon | Connects GitHub to Horizon, selects the repo, sets entry point main.py with the mcp object, and watches the build succeed. |
| [01:20:25](../transcripts/2026-09-19.vtt#L3654) | Use the Horizon server from an MCP chat client | Lists projects, logs a 10-hour entry, lists again and sees the new project; later pushes a calculator server as a second deployment. |
| [01:59:11](../transcripts/2026-09-19.vtt#L5059) | Claude connector and Horizon login wall | Adds the server as a custom connector in Claude, hits the required sign-in, and logs an entry after authorizing. |
| [02:13:30](../transcripts/2026-09-19.vtt#L5804) | Move the app to Vercel | Imports the same repo on Vercel and deploys the whole app, then shows /mcp is live on it. |
| [02:22:52](../transcripts/2026-09-19.vtt#L6324) | Turn off deployment protection | Turns off the Vercel login requirement, connects Claude, and logs entries that appear on the website. |
| [02:38:29](../transcripts/2026-09-19.vtt#L7244) | Why you need your own MCP client | Explains harness engineering and walks through the client agent loop code: list tools, send to Anthropic, run tool, append result. |
| [03:01:43](../transcripts/2026-09-19.vtt#L8759) | Homework ideas and wrap-up | Names two improvements, a real database and async calls, and says LangChain MCP comes next. |
| [03:04:19](../transcripts/2026-09-19.vtt#L8889) | Open questions from students | Long Q&A on state, tool selection, API vs MCP, scaling, uvx, MCP gateways, read-only guardrails, VS Code and protocol doubts. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:21:40](../transcripts/2026-09-19.vtt#L919) | TimeTrack main.py (FastAPI app with MCP mounted at /mcp) | [`main.py`](../modules/04-mcp/timetrack-project/timetrack-server/main.py) | Walked through and run with uvicorn; MCP mounted at /mcp. |
| [00:13:45](../transcripts/2026-09-19.vtt#L584) | main_to_understand.py | [`main_to_understand.py`](../modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) | Recalled from last class as the line-by-line version; a student later asks to run it and is told it is only for understanding. |
| [01:15:39](../transcripts/2026-09-19.vtt#L3454) | TimeTrack database.py | [`database.py`](../modules/04-mcp/timetrack-project/timetrack-server/database.py) | Shown to explain that init_db creates a fresh SQLite file on the server. |
| [00:39:01](../transcripts/2026-09-19.vtt#L1704) | curl commands for MCP over HTTP | [`mcp_htttp_connection.txt`](../modules/04-mcp/timetrack-project/timetrack-server/mcp_htttp_connection.txt) | Initialize and tools/list requests created in a new file and run in the terminal. |
| [00:59:44](../transcripts/2026-09-19.vtt#L2734) | Steps to deploy a remote MCP server | [`steps_to_remote_mcp.txt`](../modules/04-mcp/timetrack-project/timetrack-server/steps_to_remote_mcp.txt) | Written in class as the checklist: clean repo, required files, push to GitHub, connect Horizon. |
| [01:43:18](../transcripts/2026-09-19.vtt#L4264) | dummy.py calculator MCP server | [`dummy.py`](../modules/04-mcp/timetrack-project/timetrack-server/dummy.py) | Generated by Claude in class as an MCP server with no API; pushed and deployed as a second Horizon server and tested with 5 plus 3. |
| [00:46:53](../transcripts/2026-09-19.vtt#L2114) | Prefect Horizon | [horizon.prefect.io](https://horizon.prefect.io) | Hosted both servers; its login requirement on the free plan blocked open access. |
| [00:59:44](../transcripts/2026-09-19.vtt#L2734) | New GitHub repo for the TimeTrack server | not in the repo | Created in class and filled with the timetrack folder so Horizon and Vercel could build from it; the URL was not spoken. |
| [02:13:30](../transcripts/2026-09-19.vtt#L5804) | Vercel | [vercel.com](https://vercel.com) | Deployed the full TimeTrack app from the same repo; deployment protection turned off to allow open MCP access. |
| [01:59:11](../transcripts/2026-09-19.vtt#L5059) | Claude custom connector | not in the repo | Used to connect the Horizon and Vercel MCP URLs and call list projects and log time. |
| [03:57:33](../transcripts/2026-09-19.vtt#L11949) | Online MCP playground and Open Agent Studio style clients | not in the repo | Used to test the hosted server without AI (manual calls) and with AI; site addresses were not spoken clearly. |
| [02:40:05](../transcripts/2026-09-19.vtt#L7319) | MCP client examples (mcp-client-and-advanced) | [`04_agent_loop.py`](../modules/04-mcp/timetrack-project/mcp-client/client/04_agent_loop.py) | Client code walked through (agent loop); not run in class, the instructor said he would run it next class. The exact file name was not said. |
| [02:32:15](../transcripts/2026-09-19.vtt#L6884) | MCP legacy vs modern | [mcp-legacy-vs-modern.netlify.app](https://mcp-legacy-vs-modern.netlify.app/) | Posted as reading; not presented in class. |

## Code folders

- [`modules/04-mcp/timetrack-project/timetrack-server`](../modules/04-mcp/timetrack-project/timetrack-server)

## Questions from class

- [00:29:39](../transcripts/2026-09-19.vtt#L1324) **What is the difference between uv run fastmcp and running main.py with Python?** fastmcp run starts only the MCP server object; running the app (uvicorn) starts the whole FastAPI app with the MCP mounted inside it.
- [00:53:08](../transcripts/2026-09-19.vtt#L2434) **How do MCP tools call API functions?** They can call the function directly, as get_timesheet calls a db function; there is no need for a separate HTTP request.
- [01:35:06](../transcripts/2026-09-19.vtt#L3909) **Can I build an MCP server first as a data analyst without learning FastAPI?** Yes, the earlier servers had no FastAPI; this app is used only to mimic a real use case.
- [02:07:07](../transcripts/2026-09-19.vtt#L5479) **Why does the new project not show up after a new chat or deployment?** Each deployment runs db init again and resets the database; a new chat does not.
- [03:05:23](../transcripts/2026-09-19.vtt#L8944) **How do I keep memory at instance, session and thread level on a hosted MCP server?** Instance and session are easier; thread level needs low-level code to track which thread handles which request.
- [03:07:10](../transcripts/2026-09-19.vtt#L9034) **When Claude connects to the hosted app, does it use curl, Postman or GET?** It uses the MCP protocol: an initialize POST with JSON-RPC, then further calls; curl and Postman are just ways for us to send the same thing.
- [03:10:01](../transcripts/2026-09-19.vtt#L9189) **Does passing tools to an agent limit its context?** No, it expands what the agent can do by giving it outside abilities.
- [03:16:19](../transcripts/2026-09-19.vtt#L9524) **Should a fixed per-transaction check in a payment system use MCP?** No, use a plain API call on that path; MCP adds a step where the model chooses tools and can be slow or wrong.
- [03:23:36](../transcripts/2026-09-19.vtt#L9929) **Can we send only the one needed tool out of 15 to save tokens?** You can filter tools by role or use a cheaper model to choose, but if all 15 are relevant the model must see all of them.
- [03:47:41](../transcripts/2026-09-19.vtt#L11384) **What is the difference between uv and uvx?** uv works inside your project; uvx runs a tool in a temporary isolated environment without changing the project, like npx.
- [04:12:21](../transcripts/2026-09-19.vtt#L13014) **How can one MCP setup reach several databases?** Build one custom server over all of them or use an MCP gateway that aggregates several servers.
- [04:13:34](../transcripts/2026-09-19.vtt#L13089) **How do I make a production DB connection read-only?** Read an environment variable at startup and only register the read tools when it says read-only.
- [04:40:39](../transcripts/2026-09-19.vtt#L14904) **Does MCP over HTTP use PATCH or DELETE like a REST API?** No, MCP follows its own protocol over one endpoint; operations are tools, and a tool can call any API underneath.

## Assignments

- Replace the local SQLite database with a real database for the TimeTrack server.
- Make the database calls asynchronous so requests can run at the same time.
- Read the MCP legacy vs modern page (the Netlify link) before the next class.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:13:30](../transcripts/2026-09-19.vtt#L5804) | Only mentions Vercel as a fallback host if Horizon does not serve the static site. | Class actually deployed the full app on Vercel, turned off deployment protection, and then logged entries live from Claude; this is a main part of the class. |
| [02:00:44](../transcripts/2026-09-19.vtt#L5144) | Says the deployed Horizon server can be added to Claude Desktop with a simple URL and works for anyone with the link. | Horizon required sign-in and org membership for connections, which can be removed only on a paid plan; that is why the class moved to Vercel. |
| [01:43:18](../transcripts/2026-09-19.vtt#L4264) | Presents the calculator as a hand-written server with only an add tool. | Claude generated the dummy.py file in class and it was deployed as a second Horizon server; the repo file has five math tools. |
| [02:38:29](../transcripts/2026-09-19.vtt#L7244) | Gives full client code using fastmcp Client on main.py with model claude-sonnet-4-6 as the class code. | The client code was only walked through and not run; the repo client file uses a different path and model name (claude-sonnet-4-5). |
| [00:26:29](../transcripts/2026-09-19.vtt#L1169) | Includes a section on the two rules (path='/' and lifespan at construction) as verified in class. | Those two rules are not discussed in class; the lifespan argument is only seen briefly while reading main.py. |
| [00:39:01](../transcripts/2026-09-19.vtt#L1704) | Does not cover the curl initialize and tools/list demonstration. | Class spent several minutes sending curl requests, reading the session ID, and listing tools. |
| [00:00:05](../transcripts/2026-09-19.vtt#L4) | Does not mention the opening part. | First 6 minutes are a student's interview experience and a job opening; not technical. |
| [03:04:19](../transcripts/2026-09-19.vtt#L8889) | Covers a short FAQ list. | About 1 h 55 min of open Q&A (state per thread, API vs MCP, scaling, gateways, read-only, VS Code, protocol doubts); many topics are missing from the notes. |
| [00:10:38](../transcripts/2026-09-19.vtt#L434) | Says about 4.5 hours. | Recording runs from the start to 04:59:47, so about 5 hours. |
| [02:32:15](../transcripts/2026-09-19.vtt#L6884) | Lists the legacy vs modern site as a session resource suggesting it was covered. | It was not presented; it was left as reading for later. |

## About the recording

- The speech-to-text is noisy, with misheard words and names (for example Horizon appears as Horizont, uvicorn as Umicon).
- A few stretches are unclear: a break after 01:23:36 is not in the transcript (about 11 minutes) and teaching resumes at 01:35:06 with a coupon talk about other courses.
- Transcript ends at 04:59:47 with the closing goodbye; nothing seems cut.

---

← [Class 20: MCP: Connecting Servers to Hosts, Time Tracker Project](../classes/2026-09-13-mcp-connecting-servers-to-hosts-time-tracker.md) · [All classes](../classes/README.md) · [Class 22: Legacy vs modern MCP, and building MCP clients](../classes/2026-09-20-legacy-vs-modern-mcp-and-building-mcp-clients.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
