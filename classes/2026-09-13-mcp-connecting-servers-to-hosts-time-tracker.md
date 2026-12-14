# Class 20 · Sun 13 Sep 2026 · MCP: Connecting Servers to Hosts, Time Tracker Project

> A recap of the two ways to connect MCP servers to Claude, then a full Time Tracker app (SQLite, FastAPI, FastMCP) built and tested in MCP Inspector.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-13.vtt](../transcripts/2026-09-13.vtt) · **Recording:** 4 h 57 min · **Full notes:** [2026-09-13-mcp-the-time-tracker-project.md](../notes/2026-09-13-mcp-the-time-tracker-project.md) · **Earlier recap:** [2026-09-12-building-deploying-mcp-servers.md](../notes/recaps/2026-09-12-building-deploying-mcp-servers.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/timetrack-project/` | [open](../modules/04-mcp/timetrack-project) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | Recipe box FastMCP server (`recipebox_fastmcp.py`) | [open](../modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) |
| Tool | fastmcp install claude-desktop command (`Commands.txt`) | [open](../modules/04-mcp/Commands.txt) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/Commands.txt) |
| Doc | claude_desktop_config.json (`claude_desktop_config.example.json`) | [open](../modules/04-mcp/claude_desktop_config.example.json) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/claude_desktop_config.example.json) |
| Notebook | Time Tracker notebook (`timetrack_notebook.ipynb`) | [open](../modules/04-mcp/timetrack-project/timetrack_notebook.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack_notebook.ipynb) |
| Code | database.py (SQLite layer) (`database.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/database.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/database.py) |
| Code | Front end: index.html, style.css, app.js (`app.js`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/static/app.js) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/static/app.js) |
| Doc | Time Tracker README (`README.md`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/README.md) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/README.md) |
| Code | main_to_understand.py (`main_to_understand.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) |
| Code | main.py (full app with MCP mounted) (`main.py`) | [open](../modules/04-mcp/timetrack-project/timetrack-server/main.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/timetrack-project/timetrack-server/main.py) |
| Repo | Gmail MCP server | [github.com](https://github.com/theposch/gmail-mcp) |  |
| Transcript | `2026-09-13.vtt` | [open](../transcripts/2026-09-13.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-13.vtt) |
| Notes | `2026-09-13-mcp-the-time-tracker-project.md` | [open](../notes/2026-09-13-mcp-the-time-tracker-project.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-13-mcp-the-time-tracker-project.md) |

## What was taught

The class first revised how an MCP server is added to a host: connectors for hosted servers, and the config file (Claude Desktop, VS Code mcp.json) for local ones, including the full-path fix for uv. It then showed that third-party servers such as Gmail and Tavily can run locally through npx or Docker. After a break, it walked through the Time Tracker project (database.py, a FastAPI backend with Swagger, an HTML front end) and explained why MCP is added on top of an existing API. Finally it built an MCP server for it by hand (tools and a prompt), tested it in MCP Inspector, and showed the four-line FastMCP.from_fastapi shortcut. Hosting on FastMCP Cloud (Horizon) was only introduced; the last two hours were open Q&A.

## Main ideas

- There are two ways to add an MCP server to a host: connectors (easy, for hosted URLs) and the config file (for local servers you run with a command).
- A local STDIO server entry in the config is just the command the host runs to start the server; a bare 'uv' often fails, so use the full path from 'which uv'.
- The MCP server never decides which tool to call; the client sends tools/call and the model on the client side decides.
- Third-party MCP servers are not all remote HTTP; many start locally with npx or Docker, and a local server can still call remote APIs.
- Real MCP servers are normally built on top of an existing application and its API, not the other way round.
- FastMCP.from_fastapi turns every API route into a tool in a few lines, but gives no prompts, resources or good descriptions; hand-written tools give more control and avoid changing working APIs.
- A tool does not have to map one-to-one to an API; one tool can call several APIs.
- FastAPI and FastMCP can run on one server: the website and API at the root and the MCP endpoint mounted at /mcp.
- Approval prompts and human-in-the-loop checks belong to the host or client, not to the MCP server.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:09:29](../transcripts/2026-09-13.vtt#L88) | Agenda for the day | Finish Claude integration, build a Time Tracker project, look at community servers, and plan HTTP hosting on FastMCP Cloud. |
| [00:17:31](../transcripts/2026-09-13.vtt#L376) | Connectors vs config file | Shows Claude Desktop connectors and explains the two ways to integrate an MCP server. |
| [00:20:44](../transcripts/2026-09-13.vtt#L472) | fastmcp install claude-desktop | Revises the recipe box server, runs 'fastmcp install claude-desktop', and finds it is not under connectors. |
| [00:30:08](../transcripts/2026-09-13.vtt#L812) | Reading claude_desktop_config.json | Opens the config from Developer > Edit Config; each entry is the command Claude runs. 'which uv' fixes the uv path (00:33:27) and VS Code mcp.json works the same way (00:41:14). |
| [00:47:24](../transcripts/2026-09-13.vtt#L1520) | Restart Claude and test tools | After restart the server lists three tools, logs are shown, and a whiteboard recap shows the host starting the server. |
| [01:09:22](../transcripts/2026-09-13.vtt#L2328) | Local third-party servers | Shows Gmail and Tavily MCP servers that start locally via npx or Docker, and that local servers can call remote APIs. |
| [01:35:42](../transcripts/2026-09-13.vtt#L2876) | Project tour and setup | Shows the app UI, the project files and the notebook; the shared code was pushed to GitHub at 01:27:40, then uv init and installs at 01:46:45. |
| [01:50:00](../transcripts/2026-09-13.vtt#L3352) | database.py explained with ChatGPT | Pastes the file into ChatGPT to explain connection, table creation, seed data and helper functions. |
| [01:56:12](../transcripts/2026-09-13.vtt#L3568) | Running the app, fixing app.js | The UI returns 404 errors; Claude fixes app.js and logging time works. |
| [02:05:38](../transcripts/2026-09-13.vtt#L3932) | Building the FastAPI layer | Writes main_to_understand.py with FastAPI app, init_db and GET endpoints, with no MCP yet. |
| [02:13:11](../transcripts/2026-09-13.vtt#L4228) | Swagger docs and POST endpoint | Tests the API in Swagger (/docs), adds projects, summary and a POST /api/entries with a pydantic model. |
| [02:22:33](../transcripts/2026-09-13.vtt#L4604) | Why MCP on top of an API | Explains that MCP is added to an existing product so AI tools can use it without changing the API. |
| [02:35:26](../transcripts/2026-09-13.vtt#L5088) | Hand-written MCP server | Creates FastMCP('time track') with tools for log time, timesheet, project summary and a weekly report prompt. |
| [02:40:05](../transcripts/2026-09-13.vtt#L5292) | Testing in MCP Inspector | Shows initialize, tools list, a tool call and the weekly-report prompt with arguments. |
| [02:54:00](../transcripts/2026-09-13.vtt#L5808) | Four-line FastMCP.from_fastapi | Comments out manual tools and generates tools from the FastAPI app; names are less clean, no prompts. Horizon hosting (free tier) is only introduced after this (02:57:15). |
| [03:02:29](../transcripts/2026-09-13.vtt#L6100) | Open Q&A | Student questions on tools vs APIs, Docker, auth, SQL tool, JSON-RPC, deployment and careers until the end. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:15:53](../transcripts/2026-09-13.vtt#L336) | Recipe box FastMCP server | [`recipebox_fastmcp.py`](../modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) | Server revised in Inspector, installed into Claude Desktop and VS Code, and called from Claude. |
| [00:20:44](../transcripts/2026-09-13.vtt#L472) | fastmcp install claude-desktop command | [`Commands.txt`](../modules/04-mcp/Commands.txt) | Command typed live to add the recipe box server to Claude Desktop; the notes file with commands was shared for the class. |
| [00:30:08](../transcripts/2026-09-13.vtt#L812) | claude_desktop_config.json | [`claude_desktop_config.example.json`](../modules/04-mcp/claude_desktop_config.example.json) | Instructor's own Claude Desktop config opened in VS Code to explain server entries and fix the uv path. |
| [00:25:25](../transcripts/2026-09-13.vtt#L676) | Firecrawl remote MCP server | not in the repo | Remote URL copied from the server docs and added as a custom connector; no link was given. |
| [00:48:57](../transcripts/2026-09-13.vtt#L1588) | Whiteboard of host/client/server startup | not in the repo | Draws how the config tells the host to start the server; not a repo file. |
| [01:09:22](../transcripts/2026-09-13.vtt#L2328) | Gmail MCP server | [github.com](https://github.com/theposch/gmail-mcp) | Shown as a local npx or Docker based MCP server that uses the Gmail API. |
| [01:10:52](../transcripts/2026-09-13.vtt#L2376) | Tavily MCP server | not in the repo | Shown with both a hosted remote option and a local npx option. |
| [01:27:40](../transcripts/2026-09-13.vtt#L2628) | Course GitHub repo (Time Tracker pushed) | [`timetrack-project`](../modules/04-mcp/timetrack-project) | Instructor pushes the project and asks students to git pull; repo name is only spoken, no link given. |
| [01:35:42](../transcripts/2026-09-13.vtt#L2876) | Time Tracker notebook | [`timetrack_notebook.ipynb`](../modules/04-mcp/timetrack-project/timetrack_notebook.ipynb) | Opened with the Jupyter extension to explain the code; VS Code Insiders caused loading problems. |
| [01:37:13](../transcripts/2026-09-13.vtt#L2920) | database.py (SQLite layer) | [`database.py`](../modules/04-mcp/timetrack-project/timetrack-server/database.py) | Walked through with ChatGPT: connection, init_db, seed data, row_to_dict, log_time, summaries. |
| [01:40:25](../transcripts/2026-09-13.vtt#L3028) | Front end: index.html, style.css, app.js | [`app.js`](../modules/04-mcp/timetrack-project/timetrack-server/static/app.js) | Front end that calls the API; app.js was fixed live with Claude after 404 errors. |
| [01:35:42](../transcripts/2026-09-13.vtt#L2876) | Time Tracker README | [`README.md`](../modules/04-mcp/timetrack-project/timetrack-server/README.md) | Mentioned as the setup guide shipped with the project. |
| [02:05:38](../transcripts/2026-09-13.vtt#L3932) | main_to_understand.py | [`main_to_understand.py`](../modules/04-mcp/timetrack-project/timetrack-server/main_to_understand.py) | File written live: FastAPI app and endpoints first, then MCP tools, prompt and the from_fastapi variant. |
| [02:47:49](../transcripts/2026-09-13.vtt#L5552) | main.py (full app with MCP mounted) | [`main.py`](../modules/04-mcp/timetrack-project/timetrack-server/main.py) | Explained as the finished version: serves index.html at root, API routes, and mounts MCP at /mcp. |
| [02:13:11](../transcripts/2026-09-13.vtt#L4228) | Swagger UI at /docs (FastAPI) | not in the repo | Used to test the API endpoints on port 9998. |
| [02:40:05](../transcripts/2026-09-13.vtt#L5292) | MCP Inspector | not in the repo | Run with npx on a custom port (9997) to show initialize, tools, prompts and a tool call for the Time Tracker server. |
| [02:57:15](../transcripts/2026-09-13.vtt#L5944) | FastMCP Cloud / Horizon (Prefect) | not in the repo | Shown as the hosting plan (free for one developer, 200 servers); not deployed in this class. |

## Code folders

- [`modules/04-mcp/timetrack-project`](../modules/04-mcp/timetrack-project)

## Questions from class

- [01:00:04](../transcripts/2026-09-13.vtt#L1964) **How does the MCP server decide which tool to call, if there is no AI on the server?** It does not. The client sends the tools/call request and the model on the client side decides what to call.
- [01:03:14](../transcripts/2026-09-13.vtt#L2080) **The recipe box server is not showing in the connectors list.** Local servers do not appear as connectors. Fix the uv path with 'which uv' in the config and restart Claude.
- [01:13:54](../transcripts/2026-09-13.vtt#L2476) **Why add a remote server like Gmail or Tavily as a local server?** A local server can still call remote APIs inside its tools; local servers use STDIO which is faster and stable.
- [02:20:55](../transcripts/2026-09-13.vtt#L4548) **Why do we need MCP for a time tracker that already has a UI?** So AI tools like Claude can log time for people, and if the API changes the MCP layer keeps working for all clients.
- [02:46:19](../transcripts/2026-09-13.vtt#L5508) **How do we add authentication and security to an MCP server?** Like for an API: FastMCP supports OAuth, JWT token verification and other providers; the instructor planned to show it later.
- [03:02:29](../transcripts/2026-09-13.vtt#L6100) **When should I auto-convert APIs with the four-line approach versus writing tools by hand?** The instructor recommended hand-written tools: more control, can combine APIs and add prompts, and no need to change working production APIs.
- [03:07:09](../transcripts/2026-09-13.vtt#L6236) **Can one MCP server call both a GraphQL API and a REST API?** Yes. A tool does not have to map to one API; it can call several.
- [03:09:22](../transcripts/2026-09-13.vtt#L6324) **Do we use Docker when deploying MCP servers?** Yes, servers can be packaged in Docker, and the instructor said the later project will be dockerised. This project does not use Docker yet.
- [03:20:20](../transcripts/2026-09-13.vtt#L6820) **Does two-way MCP communication create extra security concerns?** Authentication happens at connect time and the protocol handles the rest; just connect to trusted servers. The server can ask the client to use its AI.
- [03:24:55](../transcripts/2026-09-13.vtt#L7088) **How can a tool run any query, not only the fixed database.py functions?** Add an execute-query function and tool (and a schema resource) so the AI writes SQL, but add guardrails so it cannot delete or change data.
- [03:35:25](../transcripts/2026-09-13.vtt#L7656) **Where do we see how a tool call turns into JSON-RPC and reaches the API?** The client keeps the logs (MCP Inspector shows them). FastMCP maps the tools/call to the matching API route and returns the result as an MCP response.
- [03:43:54](../transcripts/2026-09-13.vtt#L8076) **Does mcp.run() run the lifecycle?** No, it only starts the server. The lifecycle (initialize, operate, shutdown) starts when a client connects.
- [04:09:24](../transcripts/2026-09-13.vtt#L9404) **How will Claude pick the right project when logging time?** It may ask, or you add a resource listing the valid projects so the AI chooses correctly.
- [04:15:19](../transcripts/2026-09-13.vtt#L9692) **Can the MCP server add approval screens like Claude connectors show?** Those prompts are a host or client feature, not an MCP server one, so do not build human-in-the-loop into the server.
- [04:17:33](../transcripts/2026-09-13.vtt#L9844) **Where should a FastMCP server be hosted on Google Cloud?** On a normal compute service such as Cloud Run, not Agent Engine, which is for running agents.
- [04:24:37](../transcripts/2026-09-13.vtt#L10196) **Can the same server serve both the web API and MCP?** Yes. The FastAPI app mounts the MCP app at /mcp, so one server handles both.

## Assignments

- Connect the Time Tracker MCP server to Claude Desktop using the fastmcp install command and the uv path fix, and test it.
- Pull the latest code from the course GitHub repo and run the Time Tracker app.
- Revise the class and read the code with ChatGPT or Claude before the next class.
- Next class (per instructor): deploy to a live HTTP server and then build an MCP client with an LLM.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:04:44](../transcripts/2026-09-13.vtt#L6156) | Auto-convert is the faster, safer starting point for production APIs; manual tools are for when finer control is needed. | The instructor said he would recommend the hand-written tool approach, because the auto-converted version changes how APIs are exposed and you should not touch working APIs; auto-convert was shown as a quick shortcut. |
| [03:09:22](../transcripts/2026-09-13.vtt#L6324) | A Java developer asked whether the GitHub to Horizon step is like Kubernetes deployment. | The question was about whether Docker is used for MCP servers. The answer was yes, but this project is not using Docker yet. |
| [03:02:29](../transcripts/2026-09-13.vtt#L6100) | The session was about 4.5 hours of teaching. | Teaching ended around 03:00:24; the remaining ~1h55 was open student Q&A, including career advice, with the recording running to 04:57:28. |
| [01:09:22](../transcripts/2026-09-13.vtt#L2328) | No mention of third-party local servers. | A segment showed Gmail and Tavily MCP servers that start locally via npx or Docker, and that local servers can call remote APIs. |
| [03:24:55](../transcripts/2026-09-13.vtt#L7088) | Does not mention the dynamic SQL tool. | In Q&A the instructor sketched an execute-query tool plus a schema resource, with a warning to add guardrails. |
| [04:21:13](../transcripts/2026-09-13.vtt#L9992) | Does not mention sampling or async. | Sampling (server asking the client's AI) was named as a feature for next class, and async was explained as letting a slow request not block others. |
| [02:47:49](../transcripts/2026-09-13.vtt#L5552) | Does not mention that main.py serves the website and MCP together. | main.py serves index.html at root, exposes the API, and mounts MCP at /mcp on the same server. |
| [01:56:12](../transcripts/2026-09-13.vtt#L3568) | The front end worked as built. | The UI first failed with 404 errors; app.js was fixed live with Claude, and the instructor said he would update the code. |
| [00:09:29](../transcripts/2026-09-13.vtt#L88) | Header says Day 20, action items and footer say Class 19; resource list includes MCP lifecycle simulator, spec and series links. | Class number is inconsistent in the notes, and those links are not opened or spoken in this recording. |

## About the recording

- Recording starts at 00:04:19 with set-up chatter; teaching begins around 00:09:29.
- Break from about 01:15:24 to 01:26:08.
- Teaching ends about 03:00:24; the last ~1h57 is student Q&A, with some personal career talk.
- Speech recognition errors are common (for example 'Horizon' appears as 'Horizont'; 'Claude' as 'Cloud'), and Hindi-English mixed speech from about 04:42:20 to 04:51:00 is garbled.
- The Horizon deployment was only planned, not shown; the exact file names for some tools (for example the dynamic query function) were not saved in the repo files.

---

← [Class 19: MCP shutdown, transports and first FastMCP server](../classes/2026-09-12-mcp-shutdown-transports-and-first-fastmcp-server.md) · [All classes](../classes/README.md) · [Class 21: Deploying the TimeTrack MCP Server: Horizon and Vercel](../classes/2026-09-19-deploying-the-timetrack-mcp-server-horizon-and.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
