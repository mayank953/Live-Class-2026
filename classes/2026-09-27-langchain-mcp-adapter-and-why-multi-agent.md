# Class 23 · Sun 27 Sep 2026 · LangChain MCP adapter and why multi-agent

> How a LangChain agent gets tools from MCP servers, then why one agent is not enough and what the common multi-agent patterns are.

**Module:** [MCP in LangChain and multi-agent patterns](../modules/05-langchain-mcp-and-multi-agent) · **Transcript:** [2026-09-27.vtt](../transcripts/2026-09-27.vtt) · **Recording:** 2 h 53 min · **Full notes:** [2026-09-27-mcp-in-langchain.md](../notes/2026-09-27-mcp-in-langchain.md)

## The class at a glance

```mermaid
flowchart LR
  A["MCP as tool source"] --> B["LangChain MCP adapter"]
  B --> C["Servers and client groups"]
  C --> D["Per user authorisation"]
  D --> E["Why multi-agent"]
  E --> F["Multi-agent patterns"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | LangChain MCP (Untitled2) | [Colab](https://colab.research.google.com/drive/1lRkyoJPLZ6wVOzFo1GpkGrJLv2u6Wpf8) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-09-27-langchain-mcp.ipynb) · [view on GitHub](../colab/2026-09-27-langchain-mcp.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-09-27-langchain-mcp.ipynb) |
| Colab notebook | MCP_in_LangChain_CineBot (2) | [Colab](https://colab.research.google.com/drive/1NExj2a8hxlNg6dLPT0FYmQfqX_ztBUFC) (private) |  |
| Code folder | `modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/` | [open](../modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | LangChain MCP notebook (Colab) (`Langchain MCP.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/Langchain%20MCP.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/Langchain%20MCP.ipynb) |
| Code | langchain.py agent runner (`langchain.py`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/langchain.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/langchain.py) |
| Doc | LangChain MCP docs page | [docs.langchain.com](https://docs.langchain.com) |  |
| Site | Claude and AI interactive series, agents section | [ai-automation-with-mayank.netlify.app](https://ai-automation-with-mayank.netlify.app/#agents) |  |
| Tool | Agent Flow visualiser | [github.com](https://github.com/patoles/agent-flow) |  |
| Transcript | `2026-09-27.vtt` | [open](../transcripts/2026-09-27.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-09-27.vtt) |
| Notes | `2026-09-27-mcp-in-langchain.md` | [open](../notes/2026-09-27-mcp-in-langchain.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-09-27-mcp-in-langchain.md) |

## What was taught

The class returned to LangChain after the MCP series and announced a GCP project for next weekend. The instructor explained the LangChain MCP adapter as a translator on top of the FastMCP client, covering one server, several servers, client groups, protocol versions, authentication, per-user credentials and elicitation as a LangGraph interrupt. The adapter was taught from the official docs and the code shape, with a note that LangChain 1.4.0 or newer is needed. After a break the class moved to multi-agent systems with no framework, showed context bloat versus a sub-agent using the Agent Flow visualiser on Claude Code, and walked through chain, parallel, router, reactive, hierarchical and planner-executor patterns. The last hour was student questions on sub-agents, routing, context, Agent Flow and interviews.

## Main ideas

- To an agent, MCP is only a source of tools; the agent loop does not change.
- The LangChain MCP adapter wraps the FastMCP client so tools, results and errors come back in LangChain's own form.
- Use adapter.list_tools() rather than client.list_tools() when the tools must work inside a LangChain agent.
- A client group keeps each server on its own connection, so legacy and modern servers and different credentials can sit side by side.
- In a deployed app, authorise per user and never store one person's token for everyone.
- Elicitation becomes a LangGraph interrupt because a LangChain agent only stops for its own kind of interrupt.
- A sub-agent isolates context: it spends its own tokens reading files and returns only a summary, so later calls stay small.
- Router sends the request on and does not get it back; a hierarchical orchestrator receives the sub-agent result and uses it.
- Routing quality depends on the name and description given to each agent, just like tool selection.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:06](../transcripts/2026-09-27.vtt#L4) | Back to LangChain | Recapped the MCP series and set the two topics for the day: MCP in LangChain and multi-agent. |
| [00:03:10](../transcripts/2026-09-27.vtt#L144) | GCP project announced | Asked everyone to create a Google Cloud free trial account before next weekend's project. |
| [00:06:16](../transcripts/2026-09-27.vtt#L329) | Notebook set up, agent needs tools | Created the LangChain MCP notebook and explained that agents can use tools built by others. |
| [00:12:25](../transcripts/2026-09-27.vtt#L609) | LangChain MCP adapter idea and sample code | Showed the async with MCPAdapter, list_tools and create_agent code shape. |
| [00:20:24](../transcripts/2026-09-27.vtt#L949) | Cinema MCP server | Pasted a FastMCP cinema server to use as the demo server and began running it with the adapter. |
| [00:33:01](../transcripts/2026-09-27.vtt#L1679) | Connecting one server, in-memory server, tool adaptation | Explained URL, script path and in-memory FastMCP inputs and how tools become LangChain tools. |
| [00:45:03](../transcripts/2026-09-27.vtt#L2054) | LangChain version and result translation | Noted that LangChain 1.4.0 or newer is needed for the adapter, then explained how MCP results, artifacts and error status map to LangChain. |
| [00:55:48](../transcripts/2026-09-27.vtt#L2574) | Several servers and client groups | Covered an MCP config dict for many servers and client groups for separate auth and protocol modes. |
| [01:03:40](../transcripts/2026-09-27.vtt#L3009) | Authentication and OAuth | Explained bearer tokens, OAuth with a token store, and showed the Claude connector OAuth flow. |
| [01:09:55](../transcripts/2026-09-27.vtt#L3349) | Per-user authorisation trap | Used a deployed app example to show why one shared token is unsafe and described the two-step per-user pattern. |
| [01:14:45](../transcripts/2026-09-27.vtt#L3584) | Elicitation as a LangGraph interrupt | Explained why the adapter turns a server request for input into a LangGraph interrupt, and that other frameworks would need their own adapters. |
| [01:25:06](../transcripts/2026-09-27.vtt#L3889) | Why multi-agent: one agent juggling jobs | Started multi-agent without a framework, using a team analogy and the missed-calendar-check example. |
| [01:31:27](../transcripts/2026-09-27.vtt#L4244) | Agent Flow demo: context bloat vs sub-agent | Showed context climbing to about 178K when one agent reads the code, then about 11K when a sub-agent does it. |
| [01:42:16](../transcripts/2026-09-27.vtt#L4974) | Multi-agent patterns | Walked through chain, parallel, controller or router, reactive loop, hierarchical and planner-executor, then mapped them to the LangChain docs. |
| [01:57:05](../transcripts/2026-09-27.vtt#L5824) | Student Q&A | Questions on token drop, best architecture, model mix, interviews, compaction, routing, LLM routers, lost in the middle and Agent Flow. |
| [02:53:40](../transcripts/2026-09-27.vtt#L9039) | Close | Said the project code will be shared this week and the next class continues. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:06:16](../transcripts/2026-09-27.vtt#L329) | LangChain MCP notebook (Colab) | [`Langchain MCP.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/Langchain%20MCP.ipynb) | Created live as 'Langchain MCP', shared with viewers and added to the course notes. |
| [00:03:10](../transcripts/2026-09-27.vtt#L144) | Google Cloud free trial | Shown on screen in class | Shown on screen so students can sign up for the $300 trial. |
| [00:20:24](../transcripts/2026-09-27.vtt#L949) | Cinema FastMCP server file | Shown on screen in class | A cinema booking MCP server (show times, cancel booking, seat map) used as the demo server. |
| [00:36:03](../transcripts/2026-09-27.vtt#L1819) | langchain.py agent runner | [`langchain.py`](../modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client/langchain.py) | Run with uv run as a Python file because async code suits a script better than Colab; it needs the newer LangChain version covered later in the class. |
| [00:45:03](../transcripts/2026-09-27.vtt#L2054) | LangChain MCP docs page | [docs.langchain.com](https://docs.langchain.com) | Read for the adapter, tool conversion, multimodal output, structured content, connection patterns, client group, auth and elicitation sections. |
| [01:09:55](../transcripts/2026-09-27.vtt#L3349) | Time tracker MCP app on Vercel | Live demo in class | Opened as the example of a deployed app where one shared login would be unsafe. |
| [01:05:10](../transcripts/2026-09-27.vtt#L3084) | Claude connectors page (OAuth demo) | Live demo in class | Reconnected a Drive connector to show the OAuth browser flow. |
| [00:58:54](../transcripts/2026-09-27.vtt#L2729) | Complete MCP file with legacy/modern mode | Shown on screen in class | Pointed to as the earlier file where the protocol mode was set; it is also in the course links as Complete-MCP.pdf. |
| [01:25:06](../transcripts/2026-09-27.vtt#L3889) | Claude and AI interactive series, agents section | [ai-automation-with-mayank.netlify.app](https://ai-automation-with-mayank.netlify.app/#agents) | Link given to students as a reference page on multi-agent topics. |
| [01:31:27](../transcripts/2026-09-27.vtt#L4244) | Agent Flow visualiser | [github.com](https://github.com/patoles/agent-flow) | Used live with Claude Code sessions to show context size for the single-agent and sub-agent cases; later shown on GitHub. |
| [01:48:28](../transcripts/2026-09-27.vtt#L5344) | Multi-agent pattern visuals | Shown on screen in class | Visuals of the chain, parallel, controller, reactive, hierarchical and planner-executor patterns. |
| [01:49:58](../transcripts/2026-09-27.vtt#L5454) | LangChain multi-agent documentation | [docs.langchain.com](https://docs.langchain.com) | Shown to map sub-agents, handoffs and custom workflow to the patterns. |
| [02:44:15](../transcripts/2026-09-27.vtt#L8444) | Instructor video on running Claude Code free | Shown on screen in class | Pointed to on the instructor's YouTube channel for students without a Claude subscription. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:04:26](../transcripts/2026-09-27.vtt#L229) | [LangChain MCP (Untitled2)](https://colab.research.google.com/drive/1lRkyoJPLZ6wVOzFo1GpkGrJLv2u6Wpf8) | [`2026-09-27-langchain-mcp.ipynb`](../colab/2026-09-27-langchain-mcp.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-09-27-langchain-mcp.ipynb) | Posted on the course notes page as "Langchain MCP". |
|  | [MCP_in_LangChain_CineBot (2)](https://colab.research.google.com/drive/1NExj2a8hxlNg6dLPT0FYmQfqX_ztBUFC) (private) | not copied (private) |  |

## Code folders

- [`modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client`](../modules/05-langchain-mcp-and-multi-agent/2026-09-27-langchain-mcp-client)

## Questions from class

- [01:57:05](../transcripts/2026-09-27.vtt#L5824) **How did the tokens drop from 178K to 11K, were smaller models used?** No. A separate sub-agent read the code and spent its own tokens, then returned only a summary to the main agent. It is like reading an intern's summary instead of every file.
- [01:59:20](../transcripts/2026-09-27.vtt#L5959) **Which multi-agent architecture is the best?** It depends on the work. Independent research questions suit parallel; steps that need the earlier output need a chain; custom workflows are also possible.
- [02:01:11](../transcripts/2026-09-27.vtt#L6084) **How do Haiku, Opus and Sonnet work together in one request?** Claude handles the split itself when you just prompt it. A developer building an app designs the division with sub-agents on chosen models, covered in the multi-agent class.
- [02:05:07](../transcripts/2026-09-27.vtt#L6294) **How do you handle two tools returning conflicting results in an agent loop?** This is covered in the upcoming project where agents and MCP servers come together. Interviews tend to ask for depth, for example on middleware, rather than plain definitions.
- [02:06:10](../transcripts/2026-09-27.vtt#L6334) **Do we need to know how FastMCP abstracts the raw MCP client?** Not in depth, because FastMCP and the official MCP SDK are now very similar.
- [02:09:00](../transcripts/2026-09-27.vtt#L6524) **Why use a sub-agent instead of just compressing the main chat?** If about 170K of 178K tokens is code, the summary will be mostly code and crowd out the earlier conversation. With a sub-agent the proportions stay balanced.
- [02:13:07](../transcripts/2026-09-27.vtt#L6744) **Can agents be defined in agents.md or skills.md files?** Yes, as a way to define them, but at run time they behave the same as shown in the demo.
- [02:13:51](../transcripts/2026-09-27.vtt#L6794) **What is the difference between a router and a hierarchical architecture?** A router sends the request on and the result does not come back. In a hierarchical setup the orchestrator receives the sub-agent result and can use it.
- [02:19:43](../transcripts/2026-09-27.vtt#L7149) **How does an orchestrator pick the right agent when items could fit several agents or none?** From each agent's name and description plus its own reasoning. It can be wrong, so sharpen descriptions, tell it to ask a follow-up, and catch mistakes. If no agent fits, the chosen agent says it cannot do it and the orchestrator tells the user.
- [02:29:34](../transcripts/2026-09-27.vtt#L7639) **Does Agent Flow make its own LLM calls to show tokens?** No. It uses hooks to read the session files Claude Code already keeps locally.
- [02:31:53](../transcripts/2026-09-27.vtt#L7774) **Is a router agent the same as an LLM router, and is OpenRouter one?** Same idea with different terms: something decides which agent or LLM to call. OpenRouter is a catalogue of many models, not a router by itself.
- [02:35:22](../transcripts/2026-09-27.vtt#L7979) **How do we avoid the lost in the middle problem?** No method is lossless. Use memory and keep relevant context in files that are always read; models favour the start and end, like people recalling a long meeting.
- [02:40:28](../transcripts/2026-09-27.vtt#L8214) **What is context bloat?** Context filling with material no longer needed, such as thousands of file contents when a short summary would do.
- [02:43:37](../transcripts/2026-09-27.vtt#L8399) **Does Agent Flow need a Claude Code subscription, and does it work with GitHub Copilot?** It reads Claude Code and Codex sessions, so it needs one of them; the instructor pointed to his video on running Claude Code free with other models. It does not support Copilot.
- [02:47:55](../transcripts/2026-09-27.vtt#L8744) **Is the token saving because Claude Code builds a to-do list, and are summarising and compressing the same?** A to-do list carries context through many steps, while a sub-agent returns one summary. Compaction re-summarises the conversation, so the two terms overlap loosely.
- [02:52:14](../transcripts/2026-09-27.vtt#L8949) **When to use the classifier technique versus Pydantic schemas?** They solve different problems and are not directly comparable; the instructor pointed to his video on the technique.

## Assignments

- Create a Google Cloud free trial account before next weekend's GCP project.
- Read the project code line by line when it is shared this week.

## About the recording

- A break runs from about 00:39:05 to 00:45:03, and another from about 01:19:19 to 01:25:06.
- Open student Q&A begins at 01:57:05.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 22: Legacy vs modern MCP, and building MCP clients](../classes/2026-09-20-legacy-vs-modern-mcp-and-building-mcp-clients.md) · [All classes](../classes/README.md) · [Class 24: MCP in LangChain: adapter, metadata, servers, auth](../classes/2026-10-03-mcp-in-langchain-adapter-metadata-servers-auth.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
