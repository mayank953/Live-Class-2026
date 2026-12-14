# Class 17 · Sat 5 Sep 2026 · MCP Primitives, Lifecycle and JSON-RPC

> A recap of host, client and server, then the three MCP primitives, the three lifecycle phases, JSON-RPC and the initialization handshake with version negotiation.

**Module:** [Model Context Protocol (MCP)](../modules/04-mcp) · **Transcript:** [2026-09-05.vtt](../transcripts/2026-09-05.vtt) · **Recording:** 3 h 47 min · **Full notes:** [2026-09-05-mcp-deep-dive-primitives-lifecycle-json-rpc.md](../notes/2026-09-05-mcp-deep-dive-primitives-lifecycle-json-rpc.md) · **Earlier recap:** [2026-09-05-mcp-primitives-architecture-wiretap.md](../notes/recaps/2026-09-05-mcp-primitives-architecture-wiretap.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/04-mcp/mcp_wiretap.py/` | [open](../modules/04-mcp/mcp_wiretap.py) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/04-mcp/v4a_primitives_notebook.ipynb/` | [open](../modules/04-mcp/v4a_primitives_notebook.ipynb) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/04-mcp/slides/` | [open](../modules/04-mcp/slides) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | Warm-up server with tool, resource and prompt (`mcp_server_with_primitives.py`) | [open](../modules/04-mcp/mcp-warmup/mcp_server_with_primitives.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/mcp-warmup/mcp_server_with_primitives.py) |
| Doc | MCP lifecycle PDF (`MCP-Lifecycle.pdf`) | [open](../modules/04-mcp/slides/MCP-Lifecycle.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/04-mcp/slides/MCP-Lifecycle.pdf) |
| Site | Official MCP documentation, architecture page | [modelcontextprotocol.io](https://modelcontextprotocol.io/) |  |
| Site | MCP Lifecycle guide | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) |  |
| Repo | Gmail MCP server on GitHub | [github.com](https://github.com/theposch/gmail-mcp) |  |
| Site | MCP lifecycle simulator | [mcp-lifecycle-simulator.netlify.app](https://mcp-lifecycle-simulator.netlify.app/) |  |
| Transcript | `2026-09-05.vtt` | [open](../transcripts/2026-09-05.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-05.vtt) |
| Notes | `2026-09-05-mcp-deep-dive-primitives-lifecycle-json-rpc.md` | [open](../notes/2026-09-05-mcp-deep-dive-primitives-lifecycle-json-rpc.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-05-mcp-deep-dive-primitives-lifecycle-json-rpc.md) |

## What was taught

The class opened with a long recap of why MCP exists and the host, client and server architecture, including why each client has a one-to-one link with a server. It then covered the three primitives (tools, resources, prompts) and their list/call/read/get functions, using the official travel example and a notebook with a small FastMCP server. After a break, the lifecycle (initialization, operation, shutdown) was shown using real Claude Desktop MCP logs and a lifecycle simulator, followed by JSON-RPC 2.0 and why it was chosen over REST. The class ended with the three-step initialization handshake and version negotiation; capability negotiation, operation, shutdown and transports were pushed to the next class. A long student Q&A closed the session.

## Main ideas

- A host never talks to a server directly; it starts one client per server, and each client keeps a one-to-one connection with its server.
- One client per server gives scalability, parallel calls, and isolation, so one bad connection does not harm the others and each can use its own authorization.
- A server offers three primitives: tools (actions), resources (near-static read-only data such as a README or schema) and prompts (reusable templates for doing a task well).
- Resources and prompts are optional; many servers, such as the GitHub one, ship tools only.
- A client calls the list function of each primitive when it connects, then call, read or get when it needs them.
- Every MCP connection goes through initialization, operation and shutdown, in that order.
- Client and server talk in JSON-RPC 2.0: lightweight, transport-agnostic, two-way, with notifications that carry no id; the id matches replies to requests.
- The handshake is initialize request, matching response, then an initialized notification; both sides must agree on a protocol version or disconnect.
- Without MCP, N apps and M tools need about N times M integrations; with MCP it is closer to N plus M.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:06:11](../transcripts/2026-09-05.vtt#L294) | Recap of why MCP exists | Quick revision of the problem MCP solves, the model, context and protocol parts, and the before and after picture. |
| [00:11:09](../transcripts/2026-09-05.vtt#L494) | Recap of architecture and early doubts | Points to GitHub notes, recaps host, client and server, and answers early questions on hosts and STDIO restarts. |
| [00:17:23](../transcripts/2026-09-05.vtt#L739) | Client role and JSON-RPC named | Walks a request from user to host to client to server, and says client and server speak JSON-RPC. |
| [00:25:16](../transcripts/2026-09-05.vtt#L1129) | Official docs and one-to-one clients | Shows the official architecture page and Claude connectors, then explains one client per server and its benefits. |
| [00:34:29](../transcripts/2026-09-05.vtt#L1594) | Client and server doubts | Answers questions on many users, load balancing, batching, failures and why Gmail plus GitHub means two clients. |
| [00:42:33](../transcripts/2026-09-05.vtt#L1899) | Primitives: tools, resources, prompts | Defines each primitive with email, README, schema and GitHub issue examples, and explains why prompts help. |
| [00:53:39](../transcripts/2026-09-05.vtt#L2344) | Primitive functions | Covers tools list and call, resources list, read, templates and listen, and prompts list and get using the official travel example. |
| [01:02:55](../transcripts/2026-09-05.vtt#L2769) | Doubts on resources and prompts | Explains why resources and prompts are separate from tools, that they are optional, and how resources differ from RAG. |
| [01:33:58](../transcripts/2026-09-05.vtt#L3444) | Primitives notebook and real server code | After the break, goes through the revision notebook and the code that adds a resource and a prompt to a tool server, then looks at a Gmail MCP server on GitHub. |
| [01:50:08](../transcripts/2026-09-05.vtt#L4084) | Lifecycle: three phases | Introduces initialization, operation and shutdown using the official diagram and an analogy. |
| [01:57:58](../transcripts/2026-09-05.vtt#L4379) | Claude Desktop logs | Adds a custom connector in Claude and opens the local MCP log folder and file to find real messages. |
| [02:04:14](../transcripts/2026-09-05.vtt#L4634) | JSON-RPC 2.0 explained | Explains JSON and RPC, shows the real initialize request and response in the log, and gives reasons for choosing JSON-RPC over REST. |
| [02:26:18](../transcripts/2026-09-05.vtt#L5679) | Initialization handshake in three steps | Steps through initialize, response and initialized notification in the simulator and spec, and the ping rules. |
| [02:34:04](../transcripts/2026-09-05.vtt#L6034) | Two-way communication doubts | Answers why a server needs to call a client, how it differs from WebSocket and from asynchronous calls. |
| [02:38:39](../transcripts/2026-09-05.vtt#L6279) | Version negotiation | Shows the spec text on protocol versions, the Windows and game analogy, and that negotiation is one counteroffer then disconnect. |
| [03:00:34](../transcripts/2026-09-05.vtt#L7449) | Open Q&A | Covers who builds servers and clients, SDKs, MCP versus REST, N times M integrations, logging and testing a server with a client. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:11:09](../transcripts/2026-09-05.vtt#L494) | Course GitHub repo with notes and code | not in the repo | Shown briefly on GitHub to say notes, code and class summaries are updated; repo URL is not spoken. |
| [00:25:16](../transcripts/2026-09-05.vtt#L1129) | Official MCP documentation, architecture page | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Used to show host, client and server definitions, the primitives and the travel planning examples. |
| [00:12:42](../transcripts/2026-09-05.vtt#L569) | Claude Connectors settings | not in the repo | Opened Manage Connectors in Claude to show each connector is an MCP server and the custom connector form. |
| [01:14:05](../transcripts/2026-09-05.vtt#L3294) | MCP Lifecycle guide | [mcp-lifecycle.netlify.app](https://mcp-lifecycle.netlify.app/) | The instructor's own step-by-step lifecycle material, described before the break; not live yet, he said he would publish it later. |
| [01:33:58](../transcripts/2026-09-05.vtt#L3444) | MCP primitives revision notebook | [`v4a_primitives_notebook.ipynb`](../modules/04-mcp/v4a_primitives_notebook.ipynb) | Walked through its diagrams and the warm-up server code with a tool, a resource and a prompt; the code was shown, not run. |
| [01:38:44](../transcripts/2026-09-05.vtt#L3624) | Warm-up server with tool, resource and prompt | [`mcp_server_with_primitives.py`](../modules/04-mcp/mcp-warmup/mcp_server_with_primitives.py) | The code shown in the notebook matches this file's idea; he copied it into a new file on screen but did not run it. |
| [01:40:18](../transcripts/2026-09-05.vtt#L3714) | Gmail MCP server on GitHub | [github.com](https://github.com/theposch/gmail-mcp) | Opened a Gmail MCP server repo to show its tools and example prompts; the exact repo is not named, so the match to this craft link is a guess. |
| [01:57:58](../transcripts/2026-09-05.vtt#L4379) | LangChain docs MCP server added as custom connector | not in the repo | Added a public MCP server URL as a custom connector in Claude to show a connection forming; URL not spoken. |
| [01:59:29](../transcripts/2026-09-05.vtt#L4454) | Claude Desktop mcp.log | not in the repo | Opened the local log file under the user Library Logs Claude folder and read the initialize messages for a local Apple Notes server. |
| [02:04:14](../transcripts/2026-09-05.vtt#L4634) | MCP lifecycle simulator | [mcp-lifecycle-simulator.netlify.app](https://mcp-lifecycle-simulator.netlify.app/) | Used a simulator with buttons to step through the client and server messages; at 01:43:30 he said it was a JSX app he still had to make live. |
| [02:30:59](../transcripts/2026-09-05.vtt#L5879) | MCP specification, lifecycle page | [modelcontextprotocol.io](https://modelcontextprotocol.io/) | Read the initialization and version negotiation rules from the official spec. |
| [01:59:29](../transcripts/2026-09-05.vtt#L4454) | MCP lifecycle PDF | [`MCP-Lifecycle.pdf`](../modules/04-mcp/slides/MCP-Lifecycle.pdf) | He promised a PDF with the log steps (at 01:59:29); only a promise in class, so the match to this file is inferred. |

## Code folders

- [`modules/04-mcp/mcp_wiretap.py`](../modules/04-mcp/mcp_wiretap.py)
- [`modules/04-mcp/v4a_primitives_notebook.ipynb`](../modules/04-mcp/v4a_primitives_notebook.ipynb)
- [`modules/04-mcp/slides`](../modules/04-mcp/slides)

## Questions from class

- [00:34:29](../transcripts/2026-09-05.vtt#L1594) **Can a client talk to more than one server, and can many clients share one server?** No, it is one client per server. Each user has their own host and clients, so you need two clients for two servers.
- [00:36:11](../transcripts/2026-09-05.vtt#L1669) **How do you handle load when many users use an MCP server?** That is normal server scaling: load balancing, containers and several server instances.
- [00:58:10](../transcripts/2026-09-05.vtt#L2579) **How does a client know the server added or removed tools?** There is a subscription-style update that checks for changes. He also said the latest version caches tools.
- [01:02:55](../transcripts/2026-09-05.vtt#L2769) **What is the difference between list and get, and why do prompts exist when tools and resources exist?** List shows what is available and get fetches one item. A tool only sends an email; prompts give the right way to do it for a manager, a client or a leave request.
- [01:09:06](../transcripts/2026-09-05.vtt#L3069) **How is a resource different from RAG, and where does a schema belong?** Resources are near-static reference items such as a schema or visa checklist and are not a knowledge base or RAG.
- [03:00:34](../transcripts/2026-09-05.vtt#L7449) **How does a server know which client sent a request without IP and port handling?** The host and client keep IDs and session details internally, like any client-server connection; the server URL is given when the client is set up.
- [03:02:24](../transcripts/2026-09-05.vtt#L7549) **Is there an SDK for building servers, and how do I make my own email domain MCP compatible?** There is the official Python SDK and FastMCP, which sits on it like Keras on TensorFlow. You do not make a domain compatible; you build a normal MCP server for the service.
- [03:04:25](../transcripts/2026-09-05.vtt#L7634) **Who builds the server and who builds the client for something like Gmail?** The service owner builds the server. The host company, such as the maker of Claude, builds the client side.
- [03:08:23](../transcripts/2026-09-05.vtt#L7919) **How many clients are used when one request has several actions like read, edit and send?** One client per server. Actions can be batched or done one by one; with three servers there would be three clients.
- [03:11:07](../transcripts/2026-09-05.vtt#L8044) **Where do logs go in production, and do we need observability tools?** The logs shown are Claude Desktop logs on a local machine. On a server they stay on the server, and how you monitor them is your choice.
- [03:16:33](../transcripts/2026-09-05.vtt#L8424) **Does the client send all versions it supports or only the latest?** At first he said all, then checked the spec and said the client sends only its latest supported version.
- [03:21:08](../transcripts/2026-09-05.vtt#L8674) **Why does the server need to call the client, and is that just asynchronous?** In a long task the server can report progress instead of the client polling. Asynchronous is different; there the server still never starts a call.
- [03:24:42](../transcripts/2026-09-05.vtt#L8899) **Can I build my own server on top of the GitHub one?** There is no inheritance, but your server can call another MCP server as a client, so it can reuse its tools.
- [03:33:40](../transcripts/2026-09-05.vtt#L9589) **Is MCP one-way like HTTP, or two-way like WebSocket?** It is two-way because JSON-RPC lets either side start a request. It does not need an always-open WebSocket.
- [03:37:56](../transcripts/2026-09-05.vtt#L9909) **Why use MCP when we already have REST APIs?** Each app would need its own tool code for each API; five apps and five tools mean 25 integrations versus about 5 plus 5 with MCP. MCP also lets non-technical users connect apps.
- [02:58:20](../transcripts/2026-09-05.vtt#L7319) **Will the course cover the Claude certification?** Not in this class. He plans to make content in two to four weeks and share it free via the course platform or YouTube.

## Assignments

- Revise the MCP notes and the primitives notebook before the next class.
- He promised to share the lifecycle guide, simulator, notebook and PDF after class (around 3 or 4 pm).

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [01:38:44](../transcripts/2026-09-05.vtt#L3624) | Runs uv run fastmcp dev server.py, opens MCP Inspector at port 6274, calls greet and add, and proves the safety point by killing the server with Ctrl+C. | No Inspector demo and no server run. He only showed the notebook code with a tool, a resource and a prompt, and copied it into a new file on screen. |
| [00:00:00](../transcripts/2026-09-05.vtt#L4) | Header and footer say Class 16 and action items say After Class 16. | This session is the one dated 5 September; the Class 16 label does not match. |
| [03:46:34](../transcripts/2026-09-05.vtt#L10499) | Duration of about 4 hours and a shorter session. | The recording runs about 3 h 46 min, and he had said at 00:03:10 he might finish around 11:30 or 12. |
| [00:28:21](../transcripts/2026-09-05.vtt#L1274) | Quotes the official docs that local servers serve one client while remote servers serve many, and says Inspector acts as host and client. | Neither point appears. He only said each client connects to one server, and that his own Claude has one client for the Gmail server. |
| [03:16:33](../transcripts/2026-09-05.vtt#L8424) | Presents the rule that the client sends only its latest version as settled. | He first said the client sends all versions, then read the spec at 03:17:42 and corrected it to the latest version only. |
| [02:26:18](../transcripts/2026-09-05.vtt#L5679) | Lifecycle is shown mainly from Claude Desktop logs. | He also used a lifecycle simulator that he built, with a server named Recipe Box, and said it was not yet live. |
| [02:58:20](../transcripts/2026-09-05.vtt#L7319) | Does not mention the Claude certification questions. | Two students asked about the Claude certification; he said he would make free content in a few weeks. |
| [02:41:42](../transcripts/2026-09-05.vtt#L6424) | Version negotiation described only as latest version proposal and disconnect. | He also stressed it is one counteroffer, not a retry loop, and that it is on developers to decide which older versions a client or server supports. |

## About the recording

- Speech to text is noisy: many Hindi words are garbled and some names and terms are mis-heard.
- Several short gaps and chat-reading moments make some sentences hard to follow.
- Break from about 01:15:45 to 01:32:10; he stepped away and no teaching is recorded.
- The screen is not visible in the transcript, so what was opened on screen is inferred from his words.
- Recording ends at 03:46:34 with the final goodbye; nothing seems cut.

---

← [Class 16: MCP 1: Why MCP exists, host/client/server, first server](../classes/2026-08-23-mcp-1-why-mcp-exists-host-client-server-first.md) · [All classes](../classes/README.md) · [Class 18: MCP capability negotiation, operation phase and AI news project](../classes/2026-09-06-mcp-capability-negotiation-operation-phase-and.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
