# Class 16 · Sun 23 Aug 2026 · MCP 1: Why MCP exists, host/client/server, first server

> First MCP class: the story of why MCP was needed, the host-client-server idea, a small local server added to VS Code, and a long live Q&A.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-08-23.vtt](../transcripts/2026-08-23.vtt) · **Recording:** 5 h 23 min · **Full notes:** [2026-08-23-mcp-introduction.md](../notes/2026-08-23-mcp-introduction.md) · **Earlier recap:** [2026-08-23-mcp-introduction.md](../notes/recaps/2026-08-23-mcp-introduction.md)

> **Note:** About 75 minutes of the recording (01:32 to 03:05) is break noise, and the primitives teaching and the live server build fall in that gap. That part of the page comes from the notes and the class notebook.

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/mcp-warmup/` | [open](../modules/04-mcp/mcp-warmup) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/04-mcp/slides/` | [open](../modules/04-mcp/slides) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | Warm-up MCP server (greet and add tools) (`server.py`) | [open](../modules/04-mcp/mcp-warmup/server.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/mcp-warmup/server.py) |
| Site | Claude & AI interactive series | [ai-automation-with-mayank.netlify.app](https://ai-automation-with-mayank.netlify.app/#home) |  |
| Site | Official MCP documentation | [modelcontextprotocol.io](https://modelcontextprotocol.io/) |  |
| Transcript | `2026-08-23.vtt` | [open](../transcripts/2026-08-23.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-23.vtt) |
| Notes | `2026-08-23-mcp-introduction.md` | [open](../notes/2026-08-23-mcp-introduction.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-23-mcp-introduction.md) |

## What was taught

After a short revision of state versus context in LangChain runtime, the instructor told the story behind MCP: ChatGPT as a black-box LLM, context, function calling, and why maintaining many wrapped tools does not scale. He then introduced MCP as an open protocol where the provider runs a server of tools (plus resources and prompts), showed the Claude connectors page, named host, client and server, and the two transports (STDIO and Streamable HTTP), and compared before and after MCP. The audio from about 01:32:00 to 03:05:00 is break noise and garbled text, so the primitives teaching and the build of the small warm-up server are missing from the transcript. The rest of the class is a long Q&A in which he adds the local server to VS Code over STDIO, shows the LangChain docs MCP server, explains how the tool list reaches the model, clarifies host versus client with a SIM-card analogy, and shows a role-based tool-listing example.

## Main ideas

- An LLM alone is a brain without hands; MCP is about letting it see more context and take actions, not about making it smarter.
- Function calling worked for one app, but every team had to write, authenticate and maintain its own wrappers around the same APIs, which does not scale.
- With MCP the provider maintains one server of tools, resources and prompts, and any AI host can connect to it with a client.
- The host (Claude, VS Code, Cursor, a LangChain app) starts an MCP client, and each client talks to one server; the host never talks to the server directly.
- There are two transports: STDIO for local servers and Streamable HTTP for hosted ones; the older HTTP plus SSE transport was deprecated in the March 2025 spec.
- The client asks the server for its tool list on connect, so every connected server's tool descriptions go into the model's context on the first message; middleware or interceptors can filter them.
- An MCP server can check a token and return only the tools that caller's role is allowed to use.
- MCP servers need normal server security: authentication, rate limiting and care about who can reach them.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:11:33](../transcripts/2026-08-23.vtt#L40) | Revision: state vs context | Quick recap of yesterday's runtime topic: state is mutable and persists per thread, context is passed fresh on every invoke. |
| [00:28:44](../transcripts/2026-08-23.vtt#L212) | Story: ChatGPT as a black box | Starts from the ChatGPT launch, the LLM as a next-token predictor and a brain with no hands. |
| [00:47:33](../transcripts/2026-08-23.vtt#L400) | What context means | Defines context as everything the model can see; shows Claude answering wrongly without search and correctly with search. |
| [00:51:05](../transcripts/2026-08-23.vtt#L432) | Function calling and tools | Explains binding tools to an LLM, that the model only requests the call, and shows Claude calling a calendar tool. |
| [01:01:24](../transcripts/2026-08-23.vtt#L536) | Why function calling did not scale | Four apps with six actions each means 24 tools to authenticate and maintain; this is the problem MCP answers. |
| [01:04:52](../transcripts/2026-08-23.vtt#L568) | MCP as the answer | A Gmail-style MCP server maintained by the provider, with tools, resources and prompts as the three primitives; points to the official MCP definition. |
| [01:17:10](../transcripts/2026-08-23.vtt#L684) | Host, client, server and transports | Introduces host, client and server, STDIO versus Streamable HTTP, and the March 2025 HTTP plus SSE deprecation. |
| [01:23:58](../transcripts/2026-08-23.vtt#L752) | Before and after MCP | Pros and cons of hand-written Gmail wrappers versus a provider-run MCP server; connects the Gmail connector in Claude live. |
| [03:06:28](../transcripts/2026-08-23.vtt#L1748) | Q&A: servers, names, hosting | Students ask about extending servers, tool-name clashes, hosting in Docker or cloud, and Claude Desktop and Vertex AI use. |
| [03:17:24](../transcripts/2026-08-23.vtt#L2088) | LangChain docs MCP server in VS Code | Shows the tools of the LangChain docs MCP server running in VS Code chat. |
| [03:22:48](../transcripts/2026-08-23.vtt#L2212) | Add local server to VS Code | Adds the warm-up server over STDIO with the command uv run python server.py and checks it in a new chat. |
| [03:31:55](../transcripts/2026-08-23.vtt#L2468) | Tool list and token cost | Shows Claude's context view: connected servers' tools add about 18K tokens to a plain hi; explains middleware or interceptors to trim the list. |
| [03:41:10](../transcripts/2026-08-23.vtt#L2704) | Host versus client | Uses the phone, SIM and network analogy, then shows that Inspector is a client and Claude or VS Code is a host that starts clients inside. |
| [04:03:01](../transcripts/2026-08-23.vtt#L3528) | Claude Desktop custom connector | Shows where to add a remote MCP server URL in Claude connectors and says a laptop server needs tunneling to be shared. |
| [04:05:06](../transcripts/2026-08-23.vtt#L3600) | MCP vs plain APIs | Long exchange with a student on why MCP is worth it when it wraps the same APIs: one maintained server for every AI app. |
| [05:16:12](../transcripts/2026-08-23.vtt#L6328) | Role-based tool listing | Shows server code where tokens map to user, analyst and admin scopes and the tool list returned depends on the scope. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:25:01](../transcripts/2026-08-23.vtt#L176) | Claude & AI interactive series | [ai-automation-with-mayank.netlify.app](https://ai-automation-with-mayank.netlify.app/#home) | Link shared in chat and walked through briefly as a no-code explainer of APIs, AI and MCP. |
| [00:28:44](../transcripts/2026-08-23.vtt#L212) | OpenAI 'Introducing ChatGPT' page | not in the repo | Opened to anchor the 30 November 2022 launch date; no URL was spoken. |
| [00:54:38](../transcripts/2026-08-23.vtt#L468) | Claude web app with calendar connector | not in the repo | Asked Claude about calendar events to show a tool call with start time, end time and page size. |
| [01:06:47](../transcripts/2026-08-23.vtt#L584) | Official MCP documentation | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Read the one-line definition of MCP as an open standard for connecting AI applications to external systems. |
| [01:27:16](../transcripts/2026-08-23.vtt#L788) | Claude Manage connectors (Gmail) | not in the repo | Connected the Gmail connector live to show it is an MCP server giving Claude many tools. |
| [03:17:30](../transcripts/2026-08-23.vtt#L2096) | LangChain docs MCP server in VS Code | not in the repo | Listed its tools (search docs, read docs file system, submit feedback) through VS Code chat. |
| [03:22:48](../transcripts/2026-08-23.vtt#L2212) | Warm-up MCP server (greet and add tools) | [`server.py`](../modules/04-mcp/mcp-warmup/server.py) | Registered as a STDIO server in VS Code with uv run python server.py, creating a workspace mcp.json. The class snapshot matches the greet and add tools described in the Q&A. |
| [03:52:18](../transcripts/2026-08-23.vtt#L3104) | MCP Inspector | not in the repo | Used as the example client: executing a tool in it shows a client-to-server call; no command or URL was read out in the available transcript. |
| [04:03:01](../transcripts/2026-08-23.vtt#L3528) | Claude Desktop custom connector dialog | not in the repo | Showed where a remote MCP server URL or JSON config is added. |
| [04:25:21](../transcripts/2026-08-23.vtt#L4232) | Excalidraw and Raycast | not in the repo | Named in answer to a student asking which tools he uses for icons and rough diagrams. |
| [04:37:17](../transcripts/2026-08-23.vtt#L4724) | LangChain multi-server MCP client docs | not in the repo | Pointed to the LangChain docs page for a client that connects to several MCP servers and loads their tools. |
| [05:16:12](../transcripts/2026-08-23.vtt#L6328) | Token and scope based tool listing example | not in the repo | Server code with analyst and admin tokens and scopes shown on screen. The same idea exists in Complete MCP/McpWarmup/server_with_auth.py in the later master folder, but that file is not in the 23 Aug folder, so it is not confirmed as the file shown. |

## Code folders

- [`modules/04-mcp/mcp-warmup`](../modules/04-mcp/mcp-warmup)
- [`modules/04-mcp/slides`](../modules/04-mcp/slides)

## Questions from class

- [03:06:53](../transcripts/2026-08-23.vtt#L1768) **Can an MCP server be extended like a class, for example the GitHub server, to add missing tools?** Not by inheritance. A server can contain an MCP client that forwards some requests to another server, but this is possible and not common.
- [03:10:59](../transcripts/2026-08-23.vtt#L1864) **What happens if two servers expose tools with the same name?** It can happen if forced. Good descriptions help, the host may ask the user, and you can name the server you want in the prompt.
- [03:11:56](../transcripts/2026-08-23.vtt#L1880) **How is an MCP server hosted, and does it need Docker?** Like any other server: a plain process, a Docker container, ECS or a cloud service. MCP does not prescribe one way.
- [03:27:50](../transcripts/2026-08-23.vtt#L2352) **When an agent connects to a server with many tools, is the whole tool list sent to the model?** Yes, the full list goes into context on the first request. You can trim it with middleware or interceptors on the client side.
- [03:44:02](../transcripts/2026-08-23.vtt#L2800) **Can tools be limited by role, such as read-only for one person and read-write for another?** Authenticate the server, then have the list-tools step check the caller's scope and return only the allowed tools; a simple if check. He showed code for this at 05:16:12.
- [03:41:10](../transcripts/2026-08-23.vtt#L2704) **What is the difference between host and client?** The host is the app (Claude, VS Code); it starts a client inside to talk to a server. Phone is the host, SIM is the client, network is the server.
- [04:01:54](../transcripts/2026-08-23.vtt#L3492) **Can I run my server on my laptop so my team can test it?** Yes, but the laptop must stay on. Use a secure gateway or tunneling; tunneling is not very secure. Hosting it properly comes in a later class.
- [04:05:06](../transcripts/2026-08-23.vtt#L3600) **If an MCP tool just calls the same REST API, why use MCP?** The code is the same, but with MCP the owner maintains one server and every AI app just connects. With plain APIs each user must write and update their own wrapper.
- [04:23:41](../transcripts/2026-08-23.vtt#L4124) **Is there a client pool for load balancing in a big company?** One client connects to one server. Scaling and load balancing are the server owner's job, as with any API server.
- [04:56:58](../transcripts/2026-08-23.vtt#L5408) **If my own web app has microservices and I want a chatbot, do I need MCP?** No, not at all. Tools calling your APIs directly are fine; MCP matters when many AI apps need the same tools.

## Assignments

- Send your CV in the format the instructor asked for earlier, if you want to apply to the role he mentioned.
- Revise the LangChain classes during the next two weeks before the pace picks up again.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [01:49:07](../transcripts/2026-08-23.vtt#L880) | Detailed sections on 1:1 client connections with four benefits (decoupling, safety, scalability, parallelism), the Ctrl+C safety test, the thermostat and template analogies for resources and prompts, and JSON-RPC wire details, presented as taught in class. | Audio from 01:32:32 to 03:05:42 is break noise and garbled text, so none of this is verifiable. In the readable parts, resources and prompts are only named and he says (05:01:14) he will explain them properly later. The notes appear to draw this material from the companion notebook. |
| [03:23:53](../transcripts/2026-08-23.vtt#L2232) | The server is run with uv run fastmcp dev server.py and Inspector opens at 127.0.0.1:6274; uv install commands are given. | The only command spoken is uv run python server.py for the VS Code STDIO registration. Inspector is mentioned (03:52:18) but no fastmcp dev command, port or uv install appears. |
| [04:03:01](../transcripts/2026-08-23.vtt#L3528) | The same server was wired into Claude Desktop through Manage Connectors to show it works across hosts. | Claude Desktop was off (04:02:35); he only showed the custom connector dialog and the remote URL or JSON option. The warm-up server was added only to VS Code. |
| [03:31:55](../transcripts/2026-08-23.vtt#L2468) | Two servers added tens of thousands of tokens to one hi message. | Context view shown on Haiku: custom system tools about 18.1K tokens with two servers connected. He noted Sonnet and later models can load tools on demand. |
| [03:12:19](../transcripts/2026-08-23.vtt#L1884) | Hosting options include Cloud Run and AKS. | He said Docker or ECS; Cloud Run came from a student's question (03:16:01) and AKS is never mentioned. |
| [03:17:24](../transcripts/2026-08-23.vtt#L2088) | Not mentioned. | He showed the LangChain docs MCP server's tools inside VS Code chat, used again later to explain that adding a server makes the host start a client. |
| [05:16:12](../transcripts/2026-08-23.vtt#L6328) | Not mentioned (notes say auth is next weekend's topic). | He opened server code where user, analyst and admin tokens map to scopes and the list of tools returned depends on the scope. |
| [00:54:38](../transcripts/2026-08-23.vtt#L468) | Not mentioned. | Live Claude calendar tool call and a live Gmail connector setup (01:27:16) were used to show that connectors are MCP servers. |
| [00:18:21](../transcripts/2026-08-23.vtt#L108) | After MCP the plan is LangChain, then multi-agent systems. | He said LangChain next, then projects and multi-agent work; LangGraph is mentioned at 04:27:05 as coming after the LangChain project. Minor difference. |
| [00:07:53](../transcripts/2026-08-23.vtt#L4) | Session duration about 5 hours. | Audio runs 00:07:53 to 05:23:20, but about 1 hour 35 minutes in the middle is unusable. |

## About the recording

- Recording starts at 00:07:53 with greetings.
- 01:32:32 to 01:37:10 is a break with garbled filler text, and 01:47:35 to 01:49:07 is partial text.
- From 01:50:51 to 03:05:42 every block is only 'N.' repeated: no usable speech for roughly 75 minutes. The main teaching of primitives, the architecture slides and the live build of the warm-up server falls here.
- Real audio resumes at 03:06:28 as a student Q&A and runs to 05:23:20 with the closing goodbye, which looks like a clean ending.
- Many Hindi-English passages from 04:50 to 05:22 are badly transcribed (repeated words, nonsense lines); the topics shown in the timeline are the ones that can be read reliably.
- Some lines are attributed oddly (instructor and student turns merge); speaker names are not given.

---

← [Class 15: Runtime and Human-in-the-Loop in LangChain](../classes/2026-08-22-runtime-and-human-in-the-loop-in-langchain.md) · [All classes](../classes/README.md) · [Class 17: MCP Primitives, Lifecycle and JSON-RPC](../classes/2026-09-05-mcp-primitives-lifecycle-and-json-rpc.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
