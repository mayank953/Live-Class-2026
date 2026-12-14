# Class 18 · Sun 6 Sep 2026 · MCP capability negotiation, operation phase and AI news project

> The class covered capability negotiation and the operation phase (tools/list and tools/call) with live tools, and ended with a no-code AI news project using Claude connectors.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-06.vtt](../transcripts/2026-09-06.vtt) · **Recording:** 4 h 19 min · **Full notes:** [2026-09-06-mcp-capability-negotiation.md](../notes/2026-09-06-mcp-capability-negotiation.md) · **Earlier recap:** [2026-09-05-mcp-primitives-architecture-wiretap.md](../notes/recaps/2026-09-05-mcp-primitives-architecture-wiretap.md)

## The class at a glance

```mermaid
flowchart LR
 A["Capability negotiation"] --> B["Elicitation"]
 B --> C["tools list discovery"]
 C --> D["tools call"]
 D --> E["MCPJam trace"]
 E --> F["No-code news project"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/slides/` | [open](../modules/04-mcp/slides) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Repo | Complete MCP folder on GitHub (`Why MCP Had to Exist.txt`) | [open](../modules/04-mcp/Why%20MCP%20Had%20to%20Exist.txt) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/Why%20MCP%20Had%20to%20Exist.txt) |
| Site | Class resource links on the course page | [ai-automation-with-mayank.netlify.app](https://ai-automation-with-mayank.netlify.app/#mcp) |  |
| Site | MCP lifecycle guide | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) |  |
| Doc | LangChain docs page on MCP and elicitation | [docs.langchain.com](https://docs.langchain.com) |  |
| Doc | MCP spec page on versioning and compatibility | [modelcontextprotocol.io](https://modelcontextprotocol.io) |  |
| Transcript | `2026-09-06.vtt` | [open](../transcripts/2026-09-06.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-06.vtt) |
| Notes | `2026-09-06-mcp-capability-negotiation.md` | [open](../notes/2026-09-06-mcp-capability-negotiation.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-06-mcp-capability-negotiation.md) |

## What was taught

The instructor recapped the lifecycle and covered capability negotiation: what client and server each declare, and elicitation as a server asking the user through the client. Discovery was shown live in VS Code (Context7) and in Claude Desktop (Apple Notes). The operation phase followed as two steps, tools/list and tools/call, with a real list_notes call, tool errors, and a data-privacy discussion. After a break, MCPJam showed the full JSON-RPC trace (initialize, tools/list, tools/call) for a two-tool time server, including the legacy-version fallback. The rest of the class was a no-code AI news updater built from Claude connectors (Tavily, Gmail, Google Calendar, Apple Notes, then Alpha Vantage for stock data and scheduling), followed by about an hour of one-to-one questions. The shutdown phase is covered in the next class.

## Main ideas

- Capability negotiation is each side listing what it can do, an honest menu; nothing is ordered yet.
- Elicitation lets a server ask the user for missing input through the client, which shows that MCP traffic goes both ways; it is not the same as human-in-the-loop.
- Discovery (tools/list) runs automatically right after the handshake, costs no LLM tokens, and is what tells the client which tools and arguments exist.
- A tool call (tools/call) needs a tool name and arguments, and every tool carries a name, a description and an input schema; a good description decides whether the model picks the tool.
- Whatever a tool returns is passed to the host and then to the model provider, so sensitive data needs locking at the app level or controls in your own code or middleware.
- The newest MCP version is out but most servers are still on the older initialize handshake, so a real client must support both; migration will take most of a year.
- In a connector workflow the model decides which tool to call and with what arguments, and the tool only moves data; summaries and drafts are written by the model, not by the search tool.
- Plan an automation by mapping the manual process, marking where the brain is needed and which apps are needed, before opening any tool.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:05:21](../transcripts/2026-09-06.vtt#L96) | Recap of the lifecycle | Recaps client, primitives, and the handshake and version negotiation from the previous class. |
| [00:16:41](../transcripts/2026-09-06.vtt#L492) | Capability negotiation | Client capabilities (roots, sampling, elicitation, tasks, experimental) and server capabilities (tools, resources, prompts, logging, completions) are read from the spec. |
| [00:19:46](../transcripts/2026-09-06.vtt#L588) | Elicitation and deprecation note | Elicitation is shown in the LangChain docs as a server request that surfaces as a LangGraph interrupt, and is separated from human-in-the-loop; older patterns are deprecated but still used. |
| [00:27:50](../transcripts/2026-09-06.vtt#L860) | Discovery seen in VS Code and Claude Desktop | Adding Context7 in VS Code shows tools being discovered on connection, and Claude Desktop shows the four Apple Notes tools. |
| [00:46:32](../transcripts/2026-09-06.vtt#L1524) | Live list_notes call | Claude Desktop is asked to list notes in the Personal folder, and the request shows folder set, no limit sent, and the default of 20 applied. |
| [00:54:28](../transcripts/2026-09-06.vtt#L1788) | Privacy of tool results | Tool results go to the model provider, so data is exposed; a locked Apple Note is shown to be invisible to the tool. |
| [01:26:48](../transcripts/2026-09-06.vtt#L2544) | MCPJam inspector with a time server | After a break, MCPJam is used to show initialize, tools/list and tools/call for getCurrentTime and convertTime, and the fallback to the legacy handshake. |
| [01:37:52](../transcripts/2026-09-06.vtt#L3016) | Full trace of one request | The trace shows alternating LLM calls and tool calls, and raw JSON-RPC with request IDs that increase on every call. |
| [01:53:35](../transcripts/2026-09-06.vtt#L3596) | What is left in MCP, then project brief | Remaining topics are shutdown, latest updates, building a server, Docker and packaging; then the AI news updater problem is set up. |
| [02:09:19](../transcripts/2026-09-06.vtt#L4236) | Brain and apps mapping | The manual process is mapped to where the model is needed and which apps are needed: Tavily, Calendar, Gmail and Apple Notes. |
| [02:20:16](../transcripts/2026-09-06.vtt#L4644) | Connecting connectors in Claude | Gmail, Google Calendar, Tavily and Apple Notes are connected through Manage connectors. |
| [02:36:04](../transcripts/2026-09-06.vtt#L5236) | Claude writes the system prompt | The blueprint is pasted into Claude to produce a combined prompt, which is then run in a new chat with permission prompts shown as human-in-the-loop. |
| [02:56:19](../transcripts/2026-09-06.vtt#L5900) | Alpha Vantage stock connector and scheduling | A custom connector is added using an API key and a stock view is requested from the news. Daily scheduled runs are discussed, which need Cowork rather than a normal chat. |
| [03:31:07](../transcripts/2026-09-06.vtt#L7344) | Where the model is used in the workflow | Traces the execution step by step: the model sets tool arguments and writes drafts, tools only save or fetch. |
| [03:43:37](../transcripts/2026-09-06.vtt#L8000) | Logging and version support | Explains why newer mcp.log entries omit JSON bodies, why that is not a protocol version change, and how clients fall back to the older version. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:11:48](../transcripts/2026-09-06.vtt#L312) | Class resource links on the course page | [ai-automation-with-mayank.netlify.app](https://ai-automation-with-mayank.netlify.app/#mcp) | The tool and HTML links for the class are kept on the shared course page. |
| [00:08:40](../transcripts/2026-09-06.vtt#L200) | MCP lifecycle guide | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) | Shown on screen as the page that holds the full step-by-step lifecycle used for the recap and the capability negotiation section. |
| [00:11:48](../transcripts/2026-09-06.vtt#L312) | Complete MCP folder on GitHub | [`Why MCP Had to Exist.txt`](../modules/04-mcp/Why%20MCP%20Had%20to%20Exist.txt) | The MCP class code is updated on GitHub under Complete MCP, including the Why MCP Had to Exist text file. |
| [00:19:46](../transcripts/2026-09-06.vtt#L588) | LangChain docs page on MCP and elicitation | [docs.langchain.com](https://docs.langchain.com) | Opened to show that elicitation surfaces as a LangGraph interrupt. |
| [00:29:25](../transcripts/2026-09-06.vtt#L916) | VS Code with Context7 MCP server | Live demo in class | Context7 is added live and its output pane shows the tools discovered right at connection; later explained as a free server with up-to-date library docs. |
| [00:31:02](../transcripts/2026-09-06.vtt#L980) | Claude Desktop with Apple Notes connector | Live demo in class | Used to show the four tools and to run a live list_notes call against a Personal folder. |
| [01:26:48](../transcripts/2026-09-06.vtt#L2544) | MCPJam inspector and playground | Tool used in class | Desktop app used to connect to a public time server and show the JSON-RPC trace; the Windows download was also covered. |
| [01:44:11](../transcripts/2026-09-06.vtt#L3252) | ChatGPT used on a pasted tool result | Live demo in class | A raw getCurrentTime result is pasted into ChatGPT to show the model can read a tool result. |
| [02:36:04](../transcripts/2026-09-06.vtt#L5236) | AI News Updater blueprint diagram | Shown on screen in class | The manual-process and brain-and-apps diagram was pasted into Claude to generate the system prompt. |
| [02:20:16](../transcripts/2026-09-06.vtt#L4644) | Claude connectors: Gmail, Google Calendar, Tavily, Apple Notes | Live demo in class | Connected through Manage connectors and used for the no-code news project. |
| [02:56:19](../transcripts/2026-09-06.vtt#L5900) | Alpha Vantage MCP connector | Live demo in class | Added as a custom connector with an API key and then used for a stock view of the news items. |
| [02:28:17](../transcripts/2026-09-06.vtt#L4904) | Local Claude MCP log folder | Shown on screen in class | Library/Logs/Claude on Mac and AppData on Windows; a tail of the logs showed older entries with JSON bodies and newer ones without. |
| [02:48:29](../transcripts/2026-09-06.vtt#L5664) | AI Newsletter project prompt on the course page | Shown on screen in class | The generated prompt is shared under the Project AI Newsletter item on the shared page. |
| [03:46:55](../transcripts/2026-09-06.vtt#L8152) | MCP spec page on versioning and compatibility | [modelcontextprotocol.io](https://modelcontextprotocol.io) | Opened to show the legacy and modern handshake rules and why servers must implement server discovery for the newest version. |

## Code folders

- [`modules/04-mcp/slides`](../modules/04-mcp/slides)

## Questions from class

- [00:37:12](../transcripts/2026-09-06.vtt#L1192) **Is version negotiation done every time a client connects, and does the whole handshake cost LLM tokens?** It runs every time a client connects to each configured server, automatically, and no LLM tokens are used.
- [01:00:46](../transcripts/2026-09-06.vtt#L2028) **If capability negotiation already says the server has tools, why does the client call tools/list?** Negotiation only says that tools exist as a category. Discovery returns which tools exist, their descriptions and their argument schemas.
- [00:54:28](../transcripts/2026-09-06.vtt#L1788) **With MCP, are we exposing our data to the LLM?** Yes. Tool results go through the host to the model provider, so lock sensitive data or control it in code or middleware.
- [00:55:58](../transcripts/2026-09-06.vtt#L1856) **How can access to some tools be restricted for some users?** That is normal software engineering, done in code with checks or middleware, not a built-in MCP feature.
- [01:09:58](../transcripts/2026-09-06.vtt#L2336) **Can we create our own MCP server inside Claude?** No. You can connect your own server to Claude, but the server is built and hosted elsewhere.
- [01:09:58](../transcripts/2026-09-06.vtt#L2336) **Does MCP cache anything by default?** Clients decide what to cache. The tool list is refreshed through tools/list and change notifications.
- [01:48:47](../transcripts/2026-09-06.vtt#L3476) **Why does Claude say connectors instead of MCP servers?** Because the product is for a general audience, and the word MCP would confuse non-technical users.
- [03:25:01](../transcripts/2026-09-06.vtt#L7088) **If a tool gets a new parameter, does the client need changes?** Clients call tools/list often and refresh, and there is a change notification the server sends, so the host updates; an old cached schema can still cause an error.
- [03:43:37](../transcripts/2026-09-06.vtt#L8000) **Did the loss of JSON in mcp.log mean the protocol version changed?** No. The logging change is the client's own choice and is separate from the MCP version; Claude supports both old and new versions.
- [03:54:15](../transcripts/2026-09-06.vtt#L8480) **How to build a vulnerability agent when the company account blocks connectors?** Build your own MCP server, for example in a Docker container, so data stays inside the company; use an API key with LangChain for a hostable agent.
- [04:18:08](../transcripts/2026-09-06.vtt#L9600) **How should a personal project be described on a CV?** Describe it honestly and frame it by the problem it solved, not the technology.

## Assignments

- Revise the capability negotiation, discovery and calling steps before the next class.
- Explore the stock data connector flow on your own, using sample or paper data only.
- Try MCPJam to watch the JSON-RPC trace on your own machine.
- Ask doubts in chat before the next weekend; the next class covers shutdown and writing a server and client in code.

## About the recording

- Teaching starts at about 00:16:41 with capability negotiation.
- A break of about 10 minutes falls between 01:15 and 01:25.
- The no-code AI news project starts at 01:53:35 and one-to-one Q&A fills the last part of the class.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 17: MCP Primitives, Lifecycle and JSON-RPC](../classes/2026-09-05-mcp-primitives-lifecycle-and-json-rpc.md) · [All classes](../classes/README.md) · [Class 19: MCP shutdown, transports and first FastMCP server](../classes/2026-09-12-mcp-shutdown-transports-and-first-fastmcp-server.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
