# Class 24 · Sat 3 Oct 2026 · MCP in LangChain: adapter, metadata, servers, auth

> A hands-on class connecting a LangChain agent to MCP servers with the new langchain.mcp adapter, then a first look at multi-agent patterns.

**Module:** [MCP in LangChain and multi-agent patterns](../modules/05-langchain-mcp-and-multi-agent) · **Transcript:** [2026-10-03.vtt](../transcripts/2026-10-03.vtt) · **Recording:** 4 h 03 min · **Full notes:** [2026-10-03-mcp-in-langchain-practical.md](../notes/2026-10-03-mcp-in-langchain-practical.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/` | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | MCP in LangChain notebook (`MCP_in_Langchain.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/MCP_in_Langchain.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/MCP_in_Langchain.ipynb) |
| Code | pyproject.toml for the MCP in LangChain project (`pyproject.toml`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/pyproject.toml) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/pyproject.toml) |
| Code | CineBot MCP server (FastMCP, STDIO) (`cinebot_mcp_server.py`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_mcp_server.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_mcp_server.py) |
| Code | CineBot error server (`cinebot_error_server.py`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_error_server.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_error_server.py) |
| Code | CineBot elicitation server (`cinebot_elicit_server.py`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_elicit_server.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_elicit_server.py) |
| Notebook | Multi-server live demo notebook (`MCP_MultiServer_Live_Demo.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/MCP_MultiServer_Live_Demo.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/MCP_MultiServer_Live_Demo.ipynb) |
| Notebook | Multi-agent patterns notebook (CineBot) (`LangChain_MultiAgent_Patterns_VSCode.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/LangChain_MultiAgent_Patterns_VSCode.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/LangChain_MultiAgent_Patterns_VSCode.ipynb) |
| Repo | Meridian AI learner project repo and docs | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/README.md) |
| Tool | Agent Flow VS Code extension | [github.com](https://github.com/patoles/agent-flow) |  |
| Transcript | `2026-10-03.vtt` | [open](../transcripts/2026-10-03.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-03.vtt) |
| Notes | `2026-10-03-mcp-in-langchain-practical.md` | [open](../notes/2026-10-03-mcp-in-langchain-practical.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-03-mcp-in-langchain-practical.md) |

## What was taught

The class moved from Colab to VS Code and built a LangChain agent on the new beta langchain.mcp adapter, using the local CineBot STDIO server. It covered listing tools, calling them directly and through an agent, how results become ToolMessages, content versus artifact, and the two kinds of errors. It then used tool annotations (destructive hint) to drive human-in-the-loop, showed that server-side elicitation fails on the new protocol, and compared an MCP config with a client group for several servers. After a break and a Udemy and job announcement, it covered authentication (bearer token, OAuth, per-server, per-user), a one-agent three-server demo with Context7 and TimeTrack, and a short tour of multi-agent patterns. About 50 minutes of open Q&A followed.

## Main ideas

- MCP stays the same in every framework; only the adapter or client that connects the agent changes, and LangChain has moved from langchain-mcp-adapters to the beta langchain.mcp.
- Call a tool directly first, then give it to an agent, so you know the tool works before the model is involved.
- The adapter turns MCP results into ToolMessages and content blocks; an agent cannot read raw strings or raw MCP replies.
- message.content is what the model sees; message.artifact holds the exact structured data for your code, which lets you trim large JSON and save tokens.
- A tool that runs and fails comes back as a ToolMessage with status error; a transport or session failure raises an exception you must catch.
- Tool annotations such as destructive_hint appear in tool metadata and can drive logic, for example human-in-the-loop, without hard-coding tool names.
- Use an MCP config for several servers by default; use a client group when servers need different protocol modes or authentication.
- A shared service can use one token; a personal service such as Gmail needs each user to authenticate, and the server or its docs say which method it needs.
- Elicitation is the server asking a question mid-call; an agent asking for missing arguments is not elicitation.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:06:41](../transcripts/2026-10-03.vtt#L92) | Plan for the day and VS Code setup | Agenda is MCP and multi-agent in practice; the project starts tomorrow; uv sync, .env and the kernel are set up. |
| [00:12:53](../transcripts/2026-10-03.vtt#L340) | Why VS Code, and the library change | STDIO MCP and async do not run well in Colab, and LangChain moved from langchain-mcp-adapters to langchain.mcp. |
| [00:16:13](../transcripts/2026-10-03.vtt#L472) | Beta warning and CineBot server | Importing langchain.mcp raises a beta warning; the local CineBot FastMCP server is reviewed and two tools are added. |
| [00:19:26](../transcripts/2026-10-03.vtt#L580) | MCP adapter and STDIO transport | The adapter is built on FastMCP; a PythonStdioTransport with a script path and a log file is created. |
| [00:29:13](../transcripts/2026-10-03.vtt#L928) | Connection closed error fixed | Listing tools failed because the server file had not been created yet; after running the cell that writes it, three tools appear. |
| [00:33:53](../transcripts/2026-10-03.vtt#L1104) | Direct tool call, then through an agent | The showtimes tool is called with ainvoke, then a gpt-5-mini agent is given the tools and answers the same question. |
| [00:47:58](../transcripts/2026-10-03.vtt#L1728) | Recap and content blocks | A quick recap of connect, list, call directly and call via agent, then how text, images and files become LangChain content blocks and ToolMessages. |
| [00:55:42](../transcripts/2026-10-03.vtt#L2028) | Structured output: content vs artifact | get_seat_map is called with a full tool call and the structured data is read from the artifact, with a token-saving middleware idea. |
| [01:08:02](../transcripts/2026-10-03.vtt#L2644) | Error handling | Tool errors come back as ToolMessage with status error, while connection failures raise exceptions; the error server and its log are shown. |
| [01:20:15](../transcripts/2026-10-03.vtt#L3228) | Tool annotations and human-in-the-loop | destructive_hint is read from tool metadata, a wrong key and a pasted wrong output are debugged, and HumanInTheLoopMiddleware is set to interrupt on destructive tools. |
| [01:47:51](../transcripts/2026-10-03.vtt#L4012) | After break: Udemy courses and job openings | Two Udemy course coupons are shared, then four job roles at one company are explained along with the email format. |
| [02:00:23](../transcripts/2026-10-03.vtt#L4520) | Elicitation fails on the new protocol | The elicit server returns an error that server-initiated elicitation is unavailable; it is called deprecated and left as homework in legacy mode. |
| [02:03:26](../transcripts/2026-10-03.vtt#L4644) | Multiple servers: config vs client group | An MCP config dictionary gives prefixed tool names across servers, and a ClientGroup with legacy mode and the TimeTrack URL keeps independent connections. |
| [02:16:00](../transcripts/2026-10-03.vtt#L5180) | Authentication | Bearer, OAuth, persisted OAuth, per-server and per-user methods are listed; Claude Code adds a static token to the server; company-level versus user-level auth is explained. |
| [02:33:16](../transcripts/2026-10-03.vtt#L5868) | langchain.mcp vs langchain-mcp-adapters | The new library exposes tools only, so resources and prompts need the underlying FastMCP client. |
| [02:39:23](../transcripts/2026-10-03.vtt#L6172) | Mini project: one agent, three servers | A demo notebook connects CineBot, Context7 and TimeTrack, runs a question loop, and shows duplicate tools from re-running cells. |
| [02:54:40](../transcripts/2026-10-03.vtt#L6904) | Multi-agent patterns tour | The multi-agent notebook is opened, subagent context isolation is shown live in a VS Code extension, and skills, handoffs and router are summarised. |
| [03:12:24](../transcripts/2026-10-03.vtt#L7696) | Open Q&A | Students ask about OTP auth, Mermaid diagrams, Context7, handoff versus subagent, an enterprise sales dashboard, token expiry, course length and next steps. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:05:06](../transcripts/2026-10-03.vtt#L36) | Course GitHub repo, live class folder for weekend 14 | not in the repo | Students are told to pull the latest files from the live-class repo, folder for weekend 14 (3 and 4 October). |
| [00:06:41](../transcripts/2026-10-03.vtt#L92) | LangChain documentation (MCP section) | not in the repo | Opened as the source of truth for the adapter and tool-output handling; no URL is spoken in class. |
| [00:09:47](../transcripts/2026-10-03.vtt#L208) | MCP in LangChain notebook | [`MCP_in_Langchain.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/MCP_in_Langchain.ipynb) | Live notebook for tool listing, direct calls, agent calls, structured output, errors, annotations, multi-server and auth; code is typed and pasted from the prepared notebook. |
| [00:11:20](../transcripts/2026-10-03.vtt#L280) | pyproject.toml for the MCP in LangChain project | [`pyproject.toml`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/pyproject.toml) | Shown to point out the langchain MCP dependency at 1.4.0 or later; uv sync is run on this folder. |
| [00:16:13](../transcripts/2026-10-03.vtt#L472) | CineBot MCP server (FastMCP, STDIO) | [`cinebot_mcp_server.py`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_mcp_server.py) | The local server the adapter starts; two more tools are added and its tools are listed. |
| [00:22:46](../transcripts/2026-10-03.vtt#L716) | CineBot server log file | not in the repo | Log file passed to the transport so you can see the server start up. |
| [01:04:58](../transcripts/2026-10-03.vtt#L2500) | Gmail MCP server page | not in the repo | Shown as an example of a server whose README lists what each tool returns; the exact repository is not named, so no URL is given. |
| [01:09:33](../transcripts/2026-10-03.vtt#L2700) | CineBot error server | [`cinebot_error_server.py`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_error_server.py) | Server whose risky lookup tool raises a ValueError when the booking ID is wrong, used to show a tool error becoming a ToolMessage. |
| [01:11:04](../transcripts/2026-10-03.vtt#L2768) | CineBot error server log | not in the repo | Opened to prove the STDIO server really started when the client connected. |
| [02:00:23](../transcripts/2026-10-03.vtt#L4520) | CineBot elicitation server | [`cinebot_elicit_server.py`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/cinebot_elicit_server.py) | Server using ctx.elicit to confirm a cancellation; the live run returns an elicitation-unavailable error. |
| [02:01:56](../transcripts/2026-10-03.vtt#L4588) | CineBot elicitation server log | not in the repo | Log file used with the transport for the elicitation run. |
| [02:09:35](../transcripts/2026-10-03.vtt#L4920) | TimeTrack MCP server (HTTP) | not in the repo | The HTTP server built in an earlier class; its saved URL is pasted into the client group. No URL is spoken. |
| [02:17:35](../transcripts/2026-10-03.vtt#L5244) | Python Tutor | not in the repo | Shown as the visualisation used in the new Python video. |
| [02:20:45](../transcripts/2026-10-03.vtt#L5356) | Claude Code adding a token to the server | not in the repo | Claude Code is asked to add a simple auth token to the CineBot server; it adds a static token verifier. |
| [02:30:09](../transcripts/2026-10-03.vtt#L5720) | Context7 site and GitHub page | not in the repo | Signed in to show how the key is created and what the server offers; no URL is spoken. |
| [02:37:52](../transcripts/2026-10-03.vtt#L6116) | Meridian AI learner project repo and docs | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | Shown on GitHub as the first project, with its docs and technologies pages; students are told to read it before the next class. The URL comes from the course links list, not from the class. |
| [02:39:23](../transcripts/2026-10-03.vtt#L6172) | Multi-server live demo notebook | [`MCP_MultiServer_Live_Demo.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain/MCP_MultiServer_Live_Demo.ipynb) | One agent over CineBot, Context7 and TimeTrack with a question loop; shows 11 tools from repeated cell runs. |
| [02:54:40](../transcripts/2026-10-03.vtt#L6904) | Multi-agent patterns notebook (CineBot) | [`LangChain_MultiAgent_Patterns_VSCode.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/LangChain_MultiAgent_Patterns_VSCode.ipynb) | Opened after uv sync in the multi-agent folder and read through for subagents, handoffs, skills and router with diagrams and takeaways. The exact notebook file is inferred from its content. |
| [03:02:24](../transcripts/2026-10-03.vtt#L7300) | Agent Flow VS Code extension | [github.com](https://github.com/patoles/agent-flow) | Installed live to show a Claude Code subagent with its own token count; the link is shared in the class notes page. Pixel Agents was tried first at 02:59:22. |
| [03:21:54](../transcripts/2026-10-03.vtt#L8184) | JupyterLab in the browser | not in the repo | Suggested as a place to view Mermaid diagrams that do not render in GitHub or VS Code. |

## Code folders

- [`modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain`](../modules/05-langchain-mcp-and-multi-agent/2026-10-03-mcp-in-langchain)

## Questions from class

- [00:16:13](../transcripts/2026-10-03.vtt#L472) **Does the local MCP server need to be async?** No. The server is written without async and it is not needed here.
- [00:44:51](../transcripts/2026-10-03.vtt#L1616) **Is the follow-up sentence in the showtimes answer from the MCP server, and does MCP use tokens?** No. The server only returned the times; the LLM wrote the rest and uses the tokens, not the server.
- [01:04:58](../transcripts/2026-10-03.vtt#L2500) **How does the client know a tool returns structured output?** The server docs say what each tool returns and you can call the tool directly while developing; if the server changes, your code must change too.
- [01:52:23](../transcripts/2026-10-03.vtt#L4196) **How do we know if a third-party server added annotations?** Connect and print the tools in development; all metadata the server sends is there.
- [01:35:49](../transcripts/2026-10-03.vtt#L3924) **Can elicitation do the same as annotations?** No. Elicitation is the server asking a question mid-call; here the agent side adds a human check instead.
- [02:11:09](../transcripts/2026-10-03.vtt#L5000) **What is the use of a client group?** It gives control over protocol mode and authentication per server, which a single config connection does not.
- [02:12:42](../transcripts/2026-10-03.vtt#L5076) **Can legacy mode be used with an MCP config?** Yes. Trouble is expected mainly when legacy and modern servers are mixed; start simple with the config and move to a client group on errors.
- [02:30:09](../transcripts/2026-10-03.vtt#L5720) **Can the client find out what kind of token a server needs?** Yes. The server or its docs say whether it needs a browser login or an API key.
- [03:15:11](../transcripts/2026-10-03.vtt#L7844) **How should OTP-based login work for an agent on a messaging app?** Do not let the agent or MCP ask for the number or OTP; redirect the user to a secure web page for login and return a token.
- [03:23:18](../transcripts/2026-10-03.vtt#L8272) **What is Context7 for?** It gives coding agents the latest library documentation so they stop writing against outdated APIs; it works without a key at lower limits.
- [03:27:39](../transcripts/2026-10-03.vtt#L8500) **What is a handoff and how does it differ from a subagent?** In a subagent setup the main agent orchestrates and checks the result; in a handoff the request is passed on and the receiving agent handles it end to end.
- [03:47:01](../transcripts/2026-10-03.vtt#L9584) **For a 2,000-user sales dashboard pulling from several systems, should we use MCP in Claude or a custom app?** Build a separate application for that many users; a custom MCP over your own APIs is fine if the APIs are free.
- [03:51:57](../transcripts/2026-10-03.vtt#L9796) **Does a bearer token expire?** It depends on whoever issues it; after expiry the call fails with an error.

## Assignments

- Pull the latest repo and run the MCP notebooks, including calling each CineBot tool directly and through an agent.
- Try elicitation using a client in legacy mode.
- Read the Meridian AI project code beforehand, as it is long and uses RAG.
- Go through the multi-agent patterns notebook; the patterns are revisited in the first hour of the next class.
- Rate and leave feedback on the Udemy courses if you got a coupon.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:20:45](../transcripts/2026-10-03.vtt#L5356) | Gives full StaticTokenVerifier code with a named demo token and client id as what Claude Code wrote. | Claude Code adds a static token verifier and the token is read aloud as a secret token, but the code is not read out in full; the notes' snippet is a reconstruction. |
| [00:03:28](../transcripts/2026-10-03.vtt#L4) | Duration about 3 hours. | Recording runs to 04:03:43; teaching ends near 03:12 and open Q&A fills the last hour, including a 10-minute break at 01:37:20. |
| [03:12:24](../transcripts/2026-10-03.vtt#L7696) | Notes cover only the teaching portion. | A long Q&A is missed: OTP auth, Mermaid not rendering, Context7 purpose, handoff versus subagent explained at length, an enterprise dashboard question, token expiry, course length and next steps. |
| [02:59:22](../transcripts/2026-10-03.vtt#L7112) | Agent Flow extension shown with a subagent at about 5K and 7K tokens. | Correct, but a different extension (Pixel Agents) was tried first, then Agent Flow was installed live. |
| [02:17:35](../transcripts/2026-10-03.vtt#L5244) | Python video is due that night, taught without AI. | Correct; the notes also omit that it uses Python Tutor visualisations and is about 12 hours, and that async/await is planned for a later video. |
| [03:05:30](../transcripts/2026-10-03.vtt#L7444) | Router: a Jev-style fast classifier is a good fit. | The classifier name is garbled in the transcript; the point made is a small classification model that picks a route, so treat the name as unverified. |

## About the recording

- Recording starts at 00:03:28 with the timer running; the first minutes are set-up chatter.
- Long gaps in the timestamps: 00:09:47 to 00:12:53 and 01:37:20 to 01:47:51 (break).
- Speech recognition garbles some terms (for example a classifier model name, Context7, adapter names); student questions are partly mistranscribed.
- Many students' names appear in the transcript and were left out of this record.

---

← [Class 23: LangChain MCP adapter and why multi-agent](../classes/2026-09-27-langchain-mcp-adapter-and-why-multi-agent.md) · [All classes](../classes/README.md) · [Class 25: Multi-agent patterns in LangChain, then Meridian AI intro](../classes/2026-10-04-multi-agent-patterns-in-langchain-then-meridian.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
