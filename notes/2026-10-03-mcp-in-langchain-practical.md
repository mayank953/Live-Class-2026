# 🔌 MCP in LangChain (Practical): Adapters, Tool Metadata, Multiple Servers, Authentication & Multi-Agent Patterns
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 03 October 2026

---

## 📰 Quick Updates
- 📂 **All of today's files are on GitHub** (`github.com/Mayank953` → live class → weekend 14, October 3rd and 4th). Run `git pull` to get the latest code.
- 🎟️ **Two Udemy course coupons were shared.** Please learn from the courses and leave a rating and feedback. More Claude content is being recorded.
- 💼 **Job openings** at COSS (Architect, Technical Lead, Senior Product Manager, Product Manager) were shared. Follow the exact email subject format in the class document.
- 🎥 A from-basics **Python video** (about 12 hours, taught without AI) was due on Mayank's YouTube channel that night.
- 🗓️ **Next:** a GCP account setup and the first project, then a second project, and then LangGraph.

---
## Resources for the class
- Course repository: https://github.com/Mayank953
- LangChain docs: **MCP** and **Human-in-the-loop middleware**
- Class notebooks: MCP in LangChain, the multi-server mini project, and multi-agent patterns (CineBot)
- Context7 (documentation MCP server)
---

## 🧭 Where We Are: From MCP Theory to Practice

Earlier classes covered **MCP** in depth without any framework, and the **multi-agent architecture** in theory. Today is the practical side: connecting a **LangChain agent** to MCP servers.

MCP as a concept stays the same wherever you use it. What changes from framework to framework is the **adapter or client** that connects the agent to MCP.

### Why VS Code Instead of Colab

- A local **STDIO** MCP server does not work out of the box in Colab, because the code runs on a machine that is not yours.
- Mixing **async and sync** code in Colab tends to raise errors.

So the class moved to VS Code: `uv sync`, then select the project's kernel and put the OpenAI key in `.env` (**never show or commit it**).

### ⚠️ A Very Recent Library Change

LangChain has moved from **`langchain-mcp-adapters`** to **`langchain.mcp`**. The new namespace is **in beta**, so importing it raises a `LangChainBetaWarning` and the API may still change. The project uses version 1.4.0 or later.

```python
from langchain.mcp import MCPAdapter
```

---

## 🧩 The Core Idea: The Adapter Sits Between the Agent and MCP

```mermaid
flowchart LR
    Agent["🤖 LangChain agent"] <--> Adapter["🔌 MCPAdapter<br/>(built on FastMCP)"]
    Adapter <--> S1["🎬 CineBot server<br/>(local, STDIO)"]
    Adapter <--> S2["📚 Context7<br/>(HTTP)"]
    Adapter <--> S3["⏱️ TimeTrack<br/>(HTTP)"]

    style Adapter fill:#6366f1,color:#fff
```

`MCPAdapter` is built on **FastMCP**, which handles transport inference, protocol negotiation, connection management and authentication. Internally it is an MCP client.

---

## 🎬 Connecting to a Local MCP Server

The local CineBot server is written with **FastMCP** and runs over **STDIO**. Its tools check showtimes, show the seat map and cancel a booking (with two more added live). Async is not required in the server itself.

```python
# Reconstructed from the walkthrough; the shared notebook has the exact code.
from pathlib import Path
from fastmcp.client.transports import PythonStdioTransport
from langchain.mcp import MCPAdapter

cinebot_transport = PythonStdioTransport(
    script_path="cinebot_mcp_server.py",           # the file name must match exactly
    log_file=Path("cinebot_mcp_server.log"),       # optional: see the server start up
)

async with MCPAdapter(cinebot_transport) as adapter:
    tools = await adapter.list_tools()
    print([t.name for t in tools])
```

You do **not** start the server yourself: the client starts it when it connects, just as Claude does.

### The Error Hit Live: "Connection closed"

| Symptom | Cause | Fix |
|---|---|---|
| Listing tools failed with a connection error | The server **file did not exist yet**; the notebook cell that writes it had not been run | Run the cell that creates the file, then connect again |

---

## 🛠️ Calling Tools: Without AI, Then With an Agent

Before letting an agent call a tool, make sure you can call it yourself.

### 1️⃣ Direct Invocation (No LLM)

```python
async with MCPAdapter(cinebot_transport) as adapter:
    tools = {t.name: t for t in await adapter.list_tools()}
    result = await tools["check_showtimes"].ainvoke({"movie_title": "Interstellar"})
    print(result)
```

`ainvoke` and `await` do the same job as `invoke`, only asynchronously.

### 2️⃣ Through an Agent

```python
from langchain.agents import create_agent

async with MCPAdapter(cinebot_transport) as adapter:
    tools = await adapter.list_tools()
    cinebot_agent = create_agent("openai:gpt-5-mini", tools=tools)
    try:
        result = await cinebot_agent.ainvoke(
            {"messages": [{"role": "user", "content": "What are the showtimes for Interstellar?"}]}
        )
        print(result["messages"][-1].content)
    except Exception as e:
        print(f"Error during invocation: {e}")
```

The messages show the sequence: **human message → AI tool call → tool message → final answer**.

**Who did what?** The MCP server only returned the showtimes. A follow-up such as "Would you like to book tickets or see the seat map?" comes from the **LLM** working on that result. The MCP server itself uses no tokens; the LLM does.

---

## 🖼️ Content Blocks: What the Agent Can Understand

An MCP tool is not limited to text. `langchain.mcp` converts whatever the server returns (**text, images, embedded files**) into standard LangChain **content blocks**, so the model sees a uniform shape. **Audio** was not yet supported.

Every MCP result becomes a **`ToolMessage`**. An agent understands LangChain messages, not raw MCP replies or bare strings. It is like explaining the same concept in French to someone who does not speak it.

If you use a raw MCP client, or another framework's adapter (CrewAI, AutoGen and others each have their own), this conversion is something you must check or implement yourself.

---

## 📦 Structured Output: `content` vs. `artifact`

The seat map tool returns a dictionary, not just a sentence. The adapter keeps both views.

| Part of the `ToolMessage` | Who it is for | What it holds |
|---|---|---|
| `message.content` | **The model** | A text version of the result |
| `message.artifact["structured_content"]` | **Your code** | The exact structured data |

To get a `ToolMessage` back, invoke the tool with a full **tool call** (name, arguments, ID and type), which is what an agent does internally:

```python
message = await tools["get_seat_map"].ainvoke({
    "type": "tool_call",
    "id": "call_1",
    "name": "get_seat_map",
    "args": {"movie_title": "Interstellar"},
})

print(message.content)                                  # what the model sees
print(message.artifact["structured_content"])           # what your code can use
```

Watch auto-complete here: the attribute is `artifact`, not `artifacts`.

### Why It Matters: Saving Tokens

Large JSON results are expensive. With a **middleware** you can send the model only what it needs (for example, just `available_rows`) instead of the whole dictionary each time. AI will write that code, but **you have to know it is possible and ask for it**.

**How do you know what a tool returns?** Server documentation usually says (the Gmail MCP server lists what each tool returns), and you can call the tool directly while developing. If the server changes its tools, your code must change too.

---

## 🚨 Error Handling: Two Kinds of Failure

| | Tool ran and reported failure | Transport or session failure |
|---|---|---|
| Examples | Bad input, business rule violation | Connection dropped, server crashed, process couldn't start |
| What you get | A `ToolMessage` with `status="error"` | A **raised exception** |
| Can the agent recover? | Yes, it reads the message and can self-correct | No, there is no message to reason about |
| What you do | Let the agent handle it | Catch it with `try`/`except` |

The demo server raised a `ValueError` when a booking ID did not start with `BK`:

```python
bad = await tools["risky_lookup"].ainvoke({
    "type": "tool_call", "id": "call_2",
    "name": "risky_lookup", "args": {"booking_id": "12345"},
})
print(bad.status)    # error
print(bad.content)   # Error calling tool 'risky_lookup': ...
```

The server only reported an error. It is the **adapter** that turned it into a `ToolMessage` your agent can understand.

---

## 🏷️ Tool Metadata and Annotations

An MCP server can send **hints** with its tools, such as `destructiveHint` or `readOnlyHint`. The adapter carries them under an **`mcp` namespace** in the LangChain tool's `metadata`.

```python
# Server side
@mcp.tool(annotations={"destructiveHint": True})
def cancel_booking(booking_id: str) -> str:
    """Cancel a booking."""
    ...
```

```python
# Client side: note the snake_case key
def is_destructive(tool) -> bool:
    annotations = (tool.metadata or {}).get("mcp", {}).get("tool", {}).get("annotations", {})
    return bool(annotations.get("destructive_hint"))
```

**Debugging moment:** the check kept coming back empty because the key was wrong (it is `destructive_hint`, with an underscore) and the output of the wrong tool had been pasted. Printing the **whole tool** showed where the value actually lives.

### Using It: Human-in-the-Loop for Destructive Tools

Cancelling a booking should be confirmed by the user. Rather than hard-coding tool names, let the annotation decide:

```python
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware

async with MCPAdapter(cinebot_transport) as adapter:
    tools = await adapter.list_tools()
    hitl = HumanInTheLoopMiddleware(
        interrupt_on={
            t.name: {"allowed_decisions": ["approve", "edit", "reject"]}
            for t in tools if is_destructive(t)
        }
    )
    agent = create_agent("openai:gpt-5-mini", tools=tools, middleware=[hitl])
```

Whatever the tool is called, if it is marked destructive, the human gets asked. Human-in-the-loop is only one example: **any logic** can be driven by this metadata, and knowing that is a good interview point.

```mermaid
flowchart LR
    C["Agent wants to call a tool"] --> Q{"destructive_hint?"}
    Q -->|"Yes"| H["🙋 Ask the human<br/>approve / edit / reject"]
    Q -->|"No"| R["▶️ Run the tool"]
    H --> R

    style H fill:#f59e0b,color:#fff
```

---

## ❓ Elicitation (Deprecated)

**Elicitation** is when the **server** asks a question in the middle of a tool call, such as "Confirm cancellation of this booking?", using the context object (`ctx.elicit`). It is different from human-in-the-loop, which you add on the agent side. It is also different from the agent simply asking you for a missing detail.

- It is **deprecated** in the newer MCP protocol. In the live run it failed with a message that elicitation through a server-initiated request is unavailable.
- It can still be made to work with the **legacy** protocol version (Mayank suggested trying a client in legacy mode as homework).
- His preference is the annotation plus human-in-the-loop approach.

*(The word is **deprecated**, not "depreciated".)*

---

## 🌐 Connecting to Multiple Servers

Real deployments rarely talk to just one server. There are two patterns, with a trade-off.

### Pattern 1: An MCP Config Dictionary

The same shape you have seen in Claude's configuration. **One aggregate connection** across several servers, with tool names **prefixed** by the config key.

```python
config = {
    "mcpServers": {
        "cinebot":   {"command": "python", "args": ["cinebot_mcp_server.py"]},
        "timetrack": {"url": TIMETRACK_URL},
    }
}

async with MCPAdapter(config) as adapter:
    print([t.name for t in await adapter.list_tools()])   # cinebot_..., timetrack_...
```

The catch: the whole fleet negotiates **down to the oldest protocol** any member requires.

### Pattern 2: A Client Group

**One independent connection per server.** Each keeps its own protocol version, errors and authentication, and each call is routed back to the client that advertised the tool. Tools are namespaced the same way, so identical names never collide.

```python
from fastmcp import Client
from fastmcp.client.group import ClientGroup

group = ClientGroup({
    "cinebot":   Client(cinebot_transport, mode="legacy"),
    "timetrack": Client(TIMETRACK_URL),
})

async with MCPAdapter(group) as adapter:
    tools = await adapter.list_tools()
```

| Need | Use |
|---|---|
| One server | `MCPAdapter(transport)` |
| Several servers, one configuration | MCP config dictionary |
| Mixed legacy and modern servers, or different authentication per server | Client group |

The default mode is **auto**, which negotiates the newest version the server understands.

**Practical advice:** keep it simple. Start with the config; if you see errors or warnings, check the protocol version and move to a client group. The modern protocol is recent (Mayank dated it to around August), so mixed fleets are only now starting to appear.

---

## 🔐 Authentication

| Method | How it works |
|---|---|
| **Bearer token** | Send a token or secret with the request |
| **OAuth 2.1** | Discovery, then browser redirect or token exchange |
| **Persisted OAuth** | Store the token so it survives across runs |
| **Different auth per server** | Use a client group; each server holds its own credential |
| **Per-user auth in a deployment** | A custom auth handler identifies the caller; a graph factory mints or exchanges a token per user (to be covered in LangGraph) |

```python
from fastmcp.client.transports import StreamableHttpTransport

transport = StreamableHttpTransport(url=MCP_URL, auth=TOKEN)   # bearer token
async with MCPAdapter(transport) as adapter:
    tools = await adapter.list_tools()
```

### Live Demo: Adding a Token to Our Server

Mayank asked Claude Code to protect the CineBot server with a simple token. It used FastMCP's **static token verifier**:

```python
from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier

AUTH_TOKEN = "cinebot-secret-token"   # demo value only

verifier = StaticTokenVerifier(tokens={AUTH_TOKEN: {"client_id": "cinebot-client"}})
mcp = FastMCP("Cinebot", auth=verifier)
```

His caution: Claude Code is excellent, but **don't use it without understanding what it is doing**.

### Company-Level vs. User-Level

- A shared service such as the TimeTrack server can use **one token** for everyone allowed to use it.
- A personal service such as **Gmail or Outlook**, or anything that costs money, should make **each user authenticate**. Otherwise everyone using your app would reach your account.

**You don't have to guess the method.** Every server tells you what it needs: a browser login for OAuth, or an API key you generate (as Context7 does). Tool-level checks can be added with middleware or metadata.

---

## 🔄 `langchain.mcp` vs. `langchain-mcp-adapters`

- The new library is focused on **tools**. **Resources and prompts are not exposed**: if you need them, use the underlying FastMCP client (`adapter.client`), as practised in an earlier class.
- **Elicitation** is handled through LangGraph **interrupts**, which will be covered later.
- You can also connect with a plain MCP client and convert results yourself.
- It is in beta, so any of this may change.

---

## 🚀 Mini Project: One Agent, Three MCP Servers

A short standalone demo with a single question box.

| Server | Where it runs | Authentication | Tools used for |
|---|---|---|---|
| CineBot | Local, STDIO | None | Showtimes |
| Context7 | HTTP | Optional API key (raises limits) | `resolve-library-id`, `query-docs` |
| TimeTrack | HTTP | As set up earlier in the course | Logging work time |

**Context7** lets an agent search up-to-date library documentation. It works without a key for quick demos; adding a key as a bearer token raises the limit. **Never share your key.**

```python
context7 = StreamableHttpTransport(url=CONTEXT7_URL, auth=CONTEXT7_API_KEY)
```

```python
while True:
    question = input("Ask the fleet agent (or quit): ")
    if question == "quit":
        break
    result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    for message in result["messages"]:
        ...   # print tool calls, otherwise what the agent said
```

### What Happened Live

- **"Why 11 tools?"** The cells had been run several times and tools kept being **appended to a list**. To remove duplicates, think of a **set**.
- Asked about MCP in LangChain, the agent first asked a **clarifying question**, then fetched the documentation and explained it.
- Asked to log time, it asked for the employee name, project and entry details, then made the tool call. That is the agent gathering arguments, **not elicitation**.

**The bigger point:** once your application has an MCP server, **any AI app can use it**, which makes people far more likely to adopt it.

---

## 👥 Multi-Agent Patterns in LangChain

Explained in a shared notebook with CineBot examples and diagrams.

| Pattern | How it works |
|---|---|
| **Subagents** | A main agent calls subagents **as tools**. All routing goes through the main agent, and each subagent has its **own context** |
| **Handoffs** | Behaviour changes with **state**: a tool call updates a state variable (for example, "transfer to sales"), which switches the agent or its tools and prompt, and persists across turns |
| **Skills** | Specialised **prompts and knowledge loaded on demand** |
| **Router** | A routing step classifies the input and sends it to a specialised agent (maths, geography, history); useful with distinct verticals |

```mermaid
flowchart TD
    U["👤 User"] --> M["🧠 Main agent / orchestrator"]
    M -->|"task"| A["🔎 Subagent: explore codebase<br/>(separate context)"]
    A -->|"result only"| M

    style M fill:#6366f1,color:#fff
```

A **Jev**-style fast classifier is a good fit for the router.

### Seeing a Subagent Live

In VS Code, with the **Agent Flow** extension, Mayank asked Claude Code to spawn a subagent to explore the codebase. The view showed two agents with **separate token counts** (about 5K and 7K): that is context isolation.

**Skills** were also shown in Claude's Customize section: each is just a well-written set of instructions.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ MCP, practical<br/>+ multi-agent patterns"] --> B["🔜 GCP setup<br/>and first project"]
    B --> C["🚀 Second project"]
    C --> D["🔗 LangGraph"]

    style B fill:#f59e0b,color:#fff
    style C fill:#22c55e,color:#fff
```

The multi-agent patterns will be revisited in the first hour of the next class before the project. The project is in depth (it also uses RAG), so **read its code beforehand**. From here on, code will be shared in advance so that classes can move faster.

---

## 🔑 Key Pointers to Remember

- **`langchain.mcp` replaces `langchain-mcp-adapters`** and is in beta.
- **The adapter turns MCP results into `ToolMessage`s** that the agent understands.
- **Test tools directly before giving them to an agent.**
- **`content` is for the model; `artifact` is for your code.** Trim what you send to save tokens.
- **Tool errors come back as messages; connection errors raise exceptions.**
- **Annotations such as `destructive_hint` can drive your logic,** including human-in-the-loop.
- **Elicitation is a question from the server,** and it is deprecated in the modern protocol.
- **Use a config for simplicity and a client group for independent connections.**
- **Personal services need per-user authentication.**
- **The official documentation is the source of truth.**

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Does the local server need to be async? | Not here. |
| Did the MCP server write the follow-up sentence in the answer? | No. It returned the data; the LLM wrote the rest. |
| Does MCP use tokens? | Calling the server does not; the LLM does. |
| How does the client know a tool returns structured output? | Server documentation and tool information say so; you can also call the tool while developing. |
| What if the server's tools change later? | Your code has to change too; keep error handling around the calls. |
| Do we have to run the STDIO server separately? | No, the client starts it from the script path. |
| How do we know whether a third-party server added annotations? | Connect and print the tools; all the metadata the server provides is there. |
| Can't elicitation do the same as annotations? | They are different. Elicitation is the server asking mid-call; here the agent side adds a human check. |
| Can we use legacy mode with an MCP config? | Yes. Trouble is expected mainly when legacy and modern servers are mixed. |
| When is a client group needed? | When you want control per server, such as protocol mode or authentication. |
| Can we connect without the LangChain adapter? | Yes, with your own FastMCP client. |
| Are duplicate tools removed automatically? | Not in the demo code, which appends them to a list. |
| Does Context7 need a key? | No for light use; a key gives higher limits. |
| Can the client find out what kind of token it needs? | Yes, the server or its documentation tells you. |

---

## ✅ Action Items After This Class

- [ ] 📥 `git pull` and run the MCP notebooks yourself
- [ ] 🛠️ Call each CineBot tool directly, then through an agent
- [ ] 📦 Compare `content` with `artifact` and try trimming the seat map with a middleware
- [ ] 🚨 Trigger both a tool error and a connection error
- [ ] 🏷️ Add an annotation to a tool and use it to drive human-in-the-loop
- [ ] ❓ Try elicitation with a client in legacy mode
- [ ] 🌐 Run the three-server demo with both a config and a client group
- [ ] 👥 Go through the multi-agent patterns notebook
- [ ] 📚 Read the project codebase and revise MCP and Python before the next class

---

*📝 Notes compiled from the teaching portion of the 03 October 2026 class transcript, Agentic AI 3.0 Specialization, Krish Naik Academy.*
