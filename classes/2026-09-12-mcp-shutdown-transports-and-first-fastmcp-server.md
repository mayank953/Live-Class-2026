# Class 19 · Sat 12 Sep 2026 · MCP shutdown, transports and first FastMCP server

> The class finished the MCP lifecycle with the shutdown phase, explained STDIO and Streamable HTTP, and built a first RecipeBox server with FastMCP.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-12.vtt](../transcripts/2026-09-12.vtt) · **Recording:** 5 h 27 min · **Full notes:** [2026-09-12-mcp-shutdown-transport-layer.md](../notes/2026-09-12-mcp-shutdown-transport-layer.md) · **Earlier recap:** [2026-09-12-building-deploying-mcp-servers.md](../notes/recaps/2026-09-12-building-deploying-mcp-servers.md)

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

The class opened with a recap and moved into the shutdown phase, which needed the transport layer explained first. The instructor showed STDIO with a small Python input/print demo, then used MCP Jam to show a STDIO filesystem server and an HTTP Excalidraw server, and covered how each one shuts down. After a break he walked through the interactive lifecycle page and the reasons for JSON-RPC, then moved to practical work. He showed the old low-level recipe server, explained the MCP SDK and FastMCP history, wrote a FastMCP RecipeBox server with three tools, tested it in MCP Inspector (after fixing a port clash), and added a resource and a prompt. The last two hours after the lesson were open student questions.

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
| [00:28:36](../transcripts/2026-09-12.vtt#L684) | STDIO demo in a terminal | A Python input/print file shows the terminal as client and the file as a sub-process server; benefits (fast, secure, simple, local only) and the spec follow at 00:42:36. |
| [00:47:09](../transcripts/2026-09-12.vtt#L1472) | Streamable HTTP and /mcp | HTTP POST to one endpoint, headers and auth, replaces HTTP+SSE; the LangChain MCP URL ends in /mcp. |
| [00:59:22](../transcripts/2026-09-12.vtt#L1948) | MCP Jam: STDIO filesystem server | The initialize handshake and a list-directory tool call are shown in MCP Jam and then in Claude Desktop. |
| [01:14:44](../transcripts/2026-09-12.vtt#L2564) | Shutdown over STDIO | No JSON-RPC is sent; close stdin, terminate signal, then kill; server-initiated close is rare. |
| [01:19:27](../transcripts/2026-09-12.vtt#L2744) | MCP Jam: Excalidraw HTTP server | Each initialize, notification, tools/list and resources/list is a POST to /mcp; shutdown is closing the connection. |
| [01:30:26](../transcripts/2026-09-12.vtt#L3164) | Lifecycle done; GCP project preview | All three lifecycle phases are complete; the instructor previews the later Meridian AI project on GCP before a break. |
| [01:49:38](../transcripts/2026-09-12.vtt#L3476) | Interactive lifecycle revision | A step-by-step interactive page replays initialize, tools/list, tools/call and shutdown for the recipe example, then the reasons for JSON-RPC are recapped. |
| [01:55:56](../transcripts/2026-09-12.vtt#L3684) | Practical start and SDK history | Legacy versus modern MCP is flagged; the official SDK, Keras and TensorFlow analogy, and FastMCP versus FastAPI are explained. |
| [02:18:09](../transcripts/2026-09-12.vtt#L4332) | Legacy low-level recipe server | The old SDK code with list_tools and an if/elif handler is shown only to show the pain. |
| [02:21:21](../transcripts/2026-09-12.vtt#L4448) | FastMCP RecipeBox server | Three tools (list, get, search recipes) are written with @mcp.tool and a __main__ runner. |
| [02:28:06](../transcripts/2026-09-12.vtt#L4732) | MCP Inspector and port clash | The Inspector fails because MCP Jam holds port 6274; the client port flag is used to start it on 9999, and the protocol calls and tools are inspected. |
| [02:51:21](../transcripts/2026-09-12.vtt#L5712) | Resource and prompt | A recipe://tags resource appears without a restart; a plan_weekly_meals prompt needs a reconnect. |
| [03:00:40](../transcripts/2026-09-12.vtt#L6140) | Claude Desktop install announced | The uv run fastmcp install command is described and the next database project is outlined; the install itself is not run. |
| [03:11:07](../transcripts/2026-09-12.vtt#L6508) | Open student questions | About two hours of individual questions on notes, transports, tools versus resources, career advice, MCP testing and why MCP over REST. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:25:31](../transcripts/2026-09-12.vtt#L580) | MCP lifecycle guide (transport layer section) | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) | He opens the transport layer page that was shared earlier and reads the three-step STDIO list; the exact site is not named aloud, so this link is the likely match. |
| [00:28:36](../transcripts/2026-09-12.vtt#L684) | Python input/print demo | not in the repo | Small file written live in the terminal to show stdin and stdout between client and sub-process; not found in the repo lists. |
| [00:44:07](../transcripts/2026-09-12.vtt#L1368) | Official MCP documentation (STDIO transport) | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Searched for STDIO in the official docs and read the sub-process line. |
| [00:50:10](../transcripts/2026-09-12.vtt#L1600) | LangChain MCP server URL ending in /mcp | not in the repo | The URL copied from the earlier LangChain class is shown to point at the /mcp endpoint; the URL itself is not spelled out. |
| [00:59:22](../transcripts/2026-09-12.vtt#L1948) | MCP Jam | [mcpjam.com](https://www.mcpjam.com/) | Used to connect to a STDIO filesystem server and an HTTP Excalidraw server and read the request logs. |
| [01:02:24](../transcripts/2026-09-12.vtt#L2048) | Claude Desktop with filesystem connector | not in the repo | Asked to list his Complete MCP folder; it calls the local filesystem server over STDIO after asking permission. |
| [01:19:27](../transcripts/2026-09-12.vtt#L2744) | Excalidraw MCP server (HTTP) | not in the repo | Connected in MCP Jam to show POST /mcp calls for initialize, tools/list (5 tools) and resources/list; URL not given. |
| [01:49:38](../transcripts/2026-09-12.vtt#L3476) | Interactive MCP lifecycle page | [mcp-lifecycle-simulator.netlify.app](https://mcp-lifecycle-simulator.netlify.app/) | Stepped through the lifecycle with the recipe example; the site name is not said aloud, so the simulator link is the likely match. |
| [02:18:09](../transcripts/2026-09-12.vtt#L4332) | recipebox_lowlevel.py | [`recipebox_lowlevel.py`](../modules/04-mcp/MCP-Precoded/recipebox_lowlevel.py) | Pasted into the new first-mcp-server folder to show the old low-level way; not written line by line. |
| [02:21:21](../transcripts/2026-09-12.vtt#L4448) | recipebox_fastmcp.py | [`recipebox_fastmcp.py`](../modules/04-mcp/first-mcp-server/recipebox_fastmcp.py) | Written live with uv init, uv add mcp and fastmcp; later got the recipe://tags resource and a prompt. The repo copy has its own recipes and tags. |
| [02:28:06](../transcripts/2026-09-12.vtt#L4732) | MCP Inspector | not in the repo | Run with npx @modelcontextprotocol/inspector python3 recipebox_fastmcp.py and a client port flag (9999) to view tools, resources and prompts. |
| [02:07:16](../transcripts/2026-09-12.vtt#L4016) | Official MCP Python SDK | not in the repo | Searched on Google and shown as the official SDK from Anthropic; URL not read out. |
| [03:12:07](../transcripts/2026-09-12.vtt#L6564) | Live-Class-2026 repo and the shared links page | [github.com](https://github.com/mayank953/Live-Class-2026) | He explains that code goes to the GitHub repo and links and prompts go to the shared links page; he could not push the new code during class. |

## Code folders

- [`modules/04-mcp/first-mcp-server`](../modules/04-mcp/first-mcp-server)
- [`modules/04-mcp/MCP-Precoded`](../modules/04-mcp/MCP-Precoded)
- [`modules/04-mcp/mcp-warmup`](../modules/04-mcp/mcp-warmup)

## Questions from class

- [00:28:36](../transcripts/2026-09-12.vtt#L684) **Does the course use WebSockets to connect?** No, only STDIO and Streamable HTTP are used.
- [00:37:57](../transcripts/2026-09-12.vtt#L1092) **Where does JSON-RPC fit when STDIO connects the two sides?** JSON-RPC is the language they speak; STDIO or HTTP is only how they are connected.
- [00:54:42](../transcripts/2026-09-12.vtt#L1764) **If one server has ten clients, how are sessions handled?** The server handles it; a session ID can travel in the header, and the point was left for later.
- [02:29:38](../transcripts/2026-09-12.vtt#L4796) **Is Python or Node better for building MCP servers?** The language does not matter to the protocol; it depends on the team stack.
- [02:40:27](../transcripts/2026-09-12.vtt#L5284) **Why does the Inspector show list-recipes calls in the protocol tab but no logs?** Protocol messages are shown by the protocol itself; logging is a separate server capability he would add.
- [02:48:15](../transcripts/2026-09-12.vtt#L5592) **Is Claude or any LLM used in this code?** No, he calls the tools by hand in the Inspector; with Claude the model would choose the tool.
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
- Download MCP Jam and follow the logs yourself (asked in the previous class and repeated).
- Look at GCP and how to create an account, ahead of the later project.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:00:40](../transcripts/2026-09-12.vtt#L6140) | Running uv run fastmcp install claude-desktop registered RecipeBox in Claude Desktop, and a config entry with a path under first-mcp-server is shown. | The command is only announced as the next step and the Claude Desktop restart is never shown; no config file or install result appears on screen. He says he will show it later, so the claimed result is not in this class. |
| [03:11:07](../transcripts/2026-09-12.vtt#L6508) | The session was about 4.5 hours and ends at the plan for the next day. | The recording runs to 05:27:30. The main lesson ends near 03:10; the remaining two hours are individual student questions on notes, careers, tool design, MCP testing and MCP versus REST, almost none of which the notes cover. |
| [01:00:52](../transcripts/2026-09-12.vtt#L1992) | Only an Excalidraw HTTP server is described in MCP Jam. | Before that he spent about 25 minutes on a STDIO filesystem server in MCP Jam and in Claude Desktop (initialize, list-directory tool call, permission prompt), and the notes miss this. |
| [03:44:16](../transcripts/2026-09-12.vtt#L8072) | The code section lists the recipe data and the plan_weekly_meals prompt, and the tag example is 'weekend'. | The recipe tag example is 'holiday' mapped to 'sunday', and the repo recipes use tags like quick, vegetarian, sunday and vegan. The notes' recipe data and 'weekend' do not match the class or the repo copy. |
| [02:42:02](../transcripts/2026-09-12.vtt#L5360) | No mention of a logging change. | He pasted an AI-made version of get_recipe with logging, hit an error ('OAuth only supported for HTTP') at 02:43:36 and dropped it, saying he would redo logging for the HTTP server. |
| [02:35:53](../transcripts/2026-09-12.vtt#L5056) | A student asked how someone else could reach a local server and the answer given was ngrok. | The question was how to share a localhost link; the instructor asked who knew the answer and students said tunneling and ngrok. It is a passing remark, not a demo. |
| [01:32:04](../transcripts/2026-09-12.vtt#L3208) | Nothing on the project preview or class logistics. | He previews the Meridian AI credit-risk project on GCP (about two weeks away), says GCP gives three months free, and says the 26th and 27th Sept classes are off. |
| [01:55:56](../transcripts/2026-09-12.vtt#L3684) | Nothing on legacy versus modern MCP. | He flags that MCP is moving from a legacy to a modern, stateless design released in late July, and that most servers still use the legacy one; modern details are left for later. |
| [03:23:07](../transcripts/2026-09-12.vtt#L7060) | Getting JSON-RPC logs out of Claude Desktop is only a plan for tomorrow. | He briefly shows real-time Claude Desktop logs: a shutdown when Claude closes and initialize calls when it reopens, then says he will explain the method the next day. |
| [00:14:30](../transcripts/2026-09-12.vtt#L208) | The action items refer to 'Class 18' and the footer to a Class 18 transcript. | The header says Class 19, so the labels are inconsistent. |

## About the recording

- Recording starts at 00:07:56 with greetings; the real teaching starts near 00:16:02.
- No lines between 01:33:36 and 01:45:07, which is the break of about 10 minutes.
- Speech-to-text is rough: names and Hindi-English mixed speech are garbled, especially after 03:20:00, so some answers are only partly clear.
- After about 03:11:07 the transcript is one-to-one student conversations and the student side is often only partly captured.
- Ends at 05:27:30 mid-conversation; the instructor says goodbye at 05:19:53 and then answers one more question.

---

← [Class 18: MCP capability negotiation, operation phase and AI news project](../classes/2026-09-06-mcp-capability-negotiation-operation-phase-and.md) · [All classes](../classes/README.md) · [Class 20: MCP: Connecting Servers to Hosts, Time Tracker Project](../classes/2026-09-13-mcp-connecting-servers-to-hosts-time-tracker.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
