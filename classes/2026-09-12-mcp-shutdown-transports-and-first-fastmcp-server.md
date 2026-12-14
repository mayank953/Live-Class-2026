# Class 19 · Sat 12 Sep 2026 · MCP shutdown, transports and first FastMCP server

> The class finished the MCP lifecycle with the shutdown phase, explained STDIO and Streamable HTTP, and built a first RecipeBox server with FastMCP.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-12.vtt](../transcripts/2026-09-12.vtt) · **Recording:** 5 h 27 min · **Full notes:** [2026-09-12-mcp-shutdown-transport-layer.md](../notes/2026-09-12-mcp-shutdown-transport-layer.md) · **Earlier recap:** [2026-09-12-building-deploying-mcp-servers.md](../notes/recaps/2026-09-12-building-deploying-mcp-servers.md)

## The class at a glance

```mermaid
flowchart LR
 A["Shutdown phase"] --> B["STDIO transport"]
 B --> C["Streamable HTTP"]
 C --> D["Low level vs FastMCP"]
 D --> E["RecipeBox tools"]
 E --> F["Resource and prompt"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/first-mcp-server/` | [open](../modules/04-mcp/first-mcp-server) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/04-mcp/MCP-Precoded/` | [open](../modules/04-mcp/MCP-Precoded) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/04-mcp/mcp-warmup/` | [open](../modules/04-mcp/mcp-warmup) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | recipebox_lowlevel.py (`recipebox_lowlevel.py`) | [open](../modules/04-mcp/MCP-Precoded/recipebox_lowlevel.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/MCP-Precoded/recipebox_lowlevel.py) |
| Code | recipebox_fastmcp.py (`recipebox_fastmcp.py`) | [open](../modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) |
| Site | MCP lifecycle guide (transport layer section) | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) |  |
| Doc | Official MCP documentation (STDIO transport) | [modelcontextprotocol.io](https://modelcontextprotocol.io/) |  |
| Tool | MCP Jam | [mcpjam.com](https://www.mcpjam.com/) |  |
| Site | Interactive MCP lifecycle page | [mcp-lifecycle-simulator.netlify.app](https://mcp-lifecycle-simulator.netlify.app/) |  |
| Repo | Live-Class-2026 repo and the shared links page | [github.com](https://github.com/mayank953/Live-Class-2026) |  |
| Transcript | `2026-09-12.vtt` | [open](../transcripts/2026-09-12.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-12.vtt) |
| Notes | `2026-09-12-mcp-shutdown-transport-layer.md` | [open](../notes/2026-09-12-mcp-shutdown-transport-layer.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-12-mcp-shutdown-transport-layer.md) |

## What was taught

The class opened with a recap and moved into the shutdown phase, which starts with the transport layer. The instructor showed STDIO with a small Python input and print demo, then used MCP Jam to show a STDIO filesystem server and an HTTP Excalidraw server, and covered how each one shuts down. After a break he walked through the interactive lifecycle page and the reasons for JSON-RPC, then moved to practical work. He showed the older low-level recipe server, explained the MCP SDK and FastMCP history, wrote a FastMCP RecipeBox server with three tools, inspected it in MCP Inspector, and added a resource and a prompt. The last two hours were open student questions.

## Main ideas

- JSON-RPC is the language of MCP; the transport layer (STDIO or Streamable HTTP) is how client and server are connected, and shutdown depends only on the transport.
- With STDIO the client starts the server as a sub-process and they share stdin and stdout on one machine; it is fast, simple and private but local only.
- Shutdown over STDIO sends no JSON-RPC: the client stops input, sends a terminate signal, and kills the process as a last resort; a server can also close its output and exit.
- Streamable HTTP uses POST calls to one endpoint, normally /mcp, so a server can run anywhere; shutdown is just closing the HTTP connection, and a client should try to reconnect if the server drops.
- Which transport to use follows from the server's job: local files suit STDIO, and anything the web-hosted Claude must reach needs an HTTP server.
- The low-level SDK needs a hand-written list_tools plus an if/elif call handler; FastMCP replaces that with one decorator per tool, resource or prompt. FastMCP and FastAPI are separate projects.
- MCP Inspector (or MCP Jam) shows the real protocol calls, and it does not care which library built the server.
- A resource such as the valid tag list lets the model learn which values a tool accepts, and prompts are reusable templates; both are optional extras next to tools.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:16:02](../transcripts/2026-09-12.vtt#L252) | Recap and start of shutdown | Quick recap of why MCP exists, architecture, primitives, initialization and operation, then the shutdown phase begins. |
| [00:20:44](../transcripts/2026-09-12.vtt#L412) | Why transport comes first | Shutdown depends on how client and server are connected, so the two transports (STDIO and Streamable HTTP) are introduced. |
| [00:28:36](../transcripts/2026-09-12.vtt#L684) | STDIO demo in a terminal | A Python input and print file shows the terminal as client and the file as a sub-process server; benefits (fast, secure, simple, local only) and the spec follow at 00:42:36. |
| [00:47:09](../transcripts/2026-09-12.vtt#L1472) | Streamable HTTP and /mcp | HTTP POST to one endpoint, headers and auth, replaces HTTP+SSE; the LangChain MCP URL ends in /mcp. |
| [00:59:22](../transcripts/2026-09-12.vtt#L1948) | MCP Jam: STDIO filesystem server | The initialize handshake and a list-directory tool call are shown in MCP Jam and then in Claude Desktop. |
| [01:14:44](../transcripts/2026-09-12.vtt#L2564) | Shutdown over STDIO | No JSON-RPC is sent; close stdin, terminate signal, then kill; server-initiated close is rare. |
| [01:19:27](../transcripts/2026-09-12.vtt#L2744) | MCP Jam: Excalidraw HTTP server | Each initialize, notification, tools/list and resources/list is a POST to /mcp; shutdown is closing the connection. |
| [01:30:26](../transcripts/2026-09-12.vtt#L3164) | Lifecycle done; GCP project preview | All three lifecycle phases are complete; the instructor previews the later Meridian AI project on GCP before a break. |
| [01:49:38](../transcripts/2026-09-12.vtt#L3476) | Interactive lifecycle revision | A step-by-step interactive page replays initialize, tools/list, tools/call and shutdown for the recipe example, then the reasons for JSON-RPC are recapped. |
| [01:55:56](../transcripts/2026-09-12.vtt#L3684) | Practical start and SDK history | Legacy versus modern MCP is flagged; the official SDK, Keras and TensorFlow analogy, and FastMCP versus FastAPI are explained. |
| [02:18:09](../transcripts/2026-09-12.vtt#L4332) | Legacy low-level recipe server | Shows the older SDK code with list_tools and an if/elif handler, to explain why FastMCP is simpler. |
| [02:21:21](../transcripts/2026-09-12.vtt#L4448) | FastMCP RecipeBox server | Three tools (list, get, search recipes) are written with @mcp.tool and a __main__ runner. |
| [02:28:06](../transcripts/2026-09-12.vtt#L4732) | Inspecting the server with MCP Inspector | Starts the Inspector with a client port flag (9999), then inspects the protocol calls and tools of the RecipeBox server. |
| [02:51:21](../transcripts/2026-09-12.vtt#L5712) | Resource and prompt | A recipe://tags resource appears without a restart; a plan_weekly_meals prompt needs a reconnect. |
| [03:00:40](../transcripts/2026-09-12.vtt#L6140) | Claude Desktop install preview | Previews the uv run fastmcp install command for Claude Desktop and outlines the next database project. |
| [03:11:07](../transcripts/2026-09-12.vtt#L6508) | Open student questions | About two hours of individual questions on notes, transports, tools versus resources, career advice, MCP testing and why MCP over REST. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:25:31](../transcripts/2026-09-12.vtt#L580) | MCP lifecycle guide (transport layer section) | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) | The transport layer page shared earlier; used to go through the three-step STDIO list. |
| [00:28:36](../transcripts/2026-09-12.vtt#L684) | Python input/print demo | Written live in class | Small file written live in the terminal to show stdin and stdout between client and sub-process. |
| [00:44:07](../transcripts/2026-09-12.vtt#L1368) | Official MCP documentation (STDIO transport) | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Searched for STDIO in the official docs and read the sub-process line. |
| [00:50:10](../transcripts/2026-09-12.vtt#L1600) | LangChain MCP server URL ending in /mcp | Shown on screen in class | The URL copied from the earlier LangChain class, shown to point at the /mcp endpoint. |
| [00:59:22](../transcripts/2026-09-12.vtt#L1948) | MCP Jam | [mcpjam.com](https://www.mcpjam.com/) | Used to connect to a STDIO filesystem server and an HTTP Excalidraw server and read the request logs. |
| [01:02:24](../transcripts/2026-09-12.vtt#L2048) | Claude Desktop with filesystem connector | Live demo in class | Asked to list the Complete MCP folder; it calls the local filesystem server over STDIO after asking permission. |
| [01:19:27](../transcripts/2026-09-12.vtt#L2744) | Excalidraw MCP server (HTTP) | Live demo in class | Connected in MCP Jam to show POST /mcp calls for initialize, tools/list (5 tools) and resources/list. |
| [01:49:38](../transcripts/2026-09-12.vtt#L3476) | Interactive MCP lifecycle page | [mcp-lifecycle-simulator.netlify.app](https://mcp-lifecycle-simulator.netlify.app/) | Stepped through the lifecycle with the recipe example. |
| [02:18:09](../transcripts/2026-09-12.vtt#L4332) | recipebox_lowlevel.py | [`recipebox_lowlevel.py`](../modules/04-mcp/MCP-Precoded/recipebox_lowlevel.py) | Pasted into the new first-mcp-server folder to show the older low-level way of building a server. |
| [02:21:21](../transcripts/2026-09-12.vtt#L4448) | recipebox_fastmcp.py | [`recipebox_fastmcp.py`](../modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) | Written live with uv init, uv add mcp and fastmcp; later got the recipe://tags resource and a prompt. The repo copy has its own recipes and tags. |
| [02:28:06](../transcripts/2026-09-12.vtt#L4732) | MCP Inspector | Live demo in class | Run with npx @modelcontextprotocol/inspector python3 recipebox_fastmcp.py and a client port flag (9999) to view tools, resources and prompts. |
| [02:07:16](../transcripts/2026-09-12.vtt#L4016) | Official MCP Python SDK | Shown on screen in class | Found through search and shown as the official SDK from Anthropic. |
| [03:12:07](../transcripts/2026-09-12.vtt#L6564) | Live-Class-2026 repo and the shared links page | [github.com](https://github.com/mayank953/Live-Class-2026) | Code goes to the GitHub repo, and links and prompts go to the shared links page. |

## Code folders

- [`modules/04-mcp/first-mcp-server`](../modules/04-mcp/first-mcp-server)
- [`modules/04-mcp/MCP-Precoded`](../modules/04-mcp/MCP-Precoded)
- [`modules/04-mcp/mcp-warmup`](../modules/04-mcp/mcp-warmup)

## Questions from class

- [00:28:36](../transcripts/2026-09-12.vtt#L684) **Does the course use WebSockets to connect?** No, only STDIO and Streamable HTTP are used.
- [00:37:57](../transcripts/2026-09-12.vtt#L1092) **Where does JSON-RPC fit when STDIO connects the two sides?** JSON-RPC is the language they speak; STDIO or HTTP is only how they are connected.
- [00:54:42](../transcripts/2026-09-12.vtt#L1764) **If one server has ten clients, how are sessions handled?** The server handles it; a session ID can travel in the header. This is covered in more detail later in the course.
- [02:29:38](../transcripts/2026-09-12.vtt#L4796) **Is Python or Node better for building MCP servers?** The language does not matter to the protocol; it depends on the team stack.
- [02:40:27](../transcripts/2026-09-12.vtt#L5284) **Why does the Inspector show list-recipes calls in the protocol tab but no logs?** Protocol messages are shown by the protocol itself; logging is a separate server capability that can be added.
- [02:48:15](../transcripts/2026-09-12.vtt#L5592) **Is Claude or any LLM used in this code?** No, the tools are called by hand in the Inspector; with Claude the model would choose the tool.
- [02:51:21](../transcripts/2026-09-12.vtt#L5712) **Can the server handle many concurrent requests?** It depends on how the server is written, as with any normal server; MCP is only the protocol around it.
- [03:19:37](../transcripts/2026-09-12.vtt#L6904) **Does STDIO work only on the same machine?** Yes, unless it is proxied; STDIO needs a parent and sub-process.
- [03:33:00](../transcripts/2026-09-12.vtt#L7572) **When do you pick STDIO and when Streamable HTTP?** It follows the use: local files suit STDIO, and anything the web Claude must reach needs HTTP. A STDIO server can still call remote APIs.
- [03:44:16](../transcripts/2026-09-12.vtt#L8072) **When are resources and prompts worth adding beyond tools?** Add a resource when calls fail on wrong values such as tags, and a prompt for requests that repeat; they are optional extras.
- [03:55:32](../transcripts/2026-09-12.vtt#L8636) **Is a paid Claude plan needed for the connector project from last class?** No, but limits run out faster and scheduling and the Notes connector will not work without a plan.
- [04:02:58](../transcripts/2026-09-12.vtt#L8920) **What is the difference between skills and prompts?** A skill is a well-written prompt that can also carry scripts; they are close to the same.
- [05:01:18](../transcripts/2026-09-12.vtt#L11724) **How does a resource tell the model what kind of file it is?** Through the MIME type on the resource, as on the web.
- [05:16:04](../transcripts/2026-09-12.vtt#L12628) **How can I test an MCP server automatically when different LLM clients behave differently?** Test tools like normal APIs, and improve tool descriptions and shared prompts so weaker clients choose correctly.
- [05:20:30](../transcripts/2026-09-12.vtt#L12772) **Why use MCP at all when REST APIs already exist?** MCP is built for LLM tool use: tools are discovered, not hand-coded in every agent, changes reach all clients, and it supports STDIO servers and progress updates that plain HTTP does not.

## Assignments

- Revise the lifecycle and transport notes before the next class, which is mostly coding.
- Download MCP Jam and follow the logs yourself.
- Look at GCP and how to create an account, ahead of the later project.

## About the recording

- Teaching starts at about 00:16 after greetings.
- A break of about 10 minutes falls between 01:33 and 01:45.
- Open student Q&A begins at 03:11:07.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 18: MCP capability negotiation, operation phase and AI news project](../classes/2026-09-06-mcp-capability-negotiation-operation-phase-and.md) · [All classes](../classes/README.md) · [Class 20: MCP: Connecting Servers to Hosts, Time Tracker Project](../classes/2026-09-13-mcp-connecting-servers-to-hosts-time-tracker.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
