# Class 15 · Sat 22 Aug 2026 · Runtime and Human-in-the-Loop in LangChain

> A deep look at agent runtime (context, store, tool runtime) and at human-in-the-loop interrupts with approve, edit, reject and respond, before the MCP detour.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-08-22.vtt](../transcripts/2026-08-22.vtt) · **Recording:** 4 h 40 min · **Full notes:** [2026-08-22-langchain-runtime-human-in-loop.md](../notes/2026-08-22-langchain-runtime-human-in-loop.md) · **Earlier recap:** [2026-08-22-runtime-human-in-the-loop.md](../notes/recaps/2026-08-22-runtime-human-in-the-loop.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Runtime and HITL | [Colab](https://colab.research.google.com/drive/1dFuLlELzyS2NDIBgeVOowrqGJGFPERSL) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-22-runtime-and-hitl.ipynb) · [view on GitHub](../colab/2026-08-22-runtime-and-hitl.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-08-22-runtime-and-hitl.ipynb) |
| Code folder | `modules/03-langchain/2026-08-22-runtime-and-hitl/` | [open](../modules/03-langchain/2026-08-22-runtime-and-hitl) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Colab | Class Colab notebook (`Runtime_and_HITL.ipynb`) | [open](../modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime_and_HITL.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime_and_HITL.ipynb) |
| Diagram | Runtime and HITL Excalidraw board (`Runtime-HITL.excalidraw`) | [open](../modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime-HITL.excalidraw) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime-HITL.excalidraw) |
| Slides | Runtime-HITL PDF export (`Runtime-HITL.pdf`) | [open](../modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime-HITL.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime-HITL.pdf) |
| Transcript | `2026-08-22.vtt` | [open](../transcripts/2026-08-22.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-22.vtt) |
| Notes | `2026-08-22-langchain-runtime-human-in-loop.md` | [open](../notes/2026-08-22-langchain-runtime-human-in-loop.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-22-langchain-runtime-human-in-loop.md) |

## What was taught

The class opened with the plan for the coming weeks (MCP in depth, then a GCP project, multi-agent, LangGraph). It then revised agent state and explained runtime, its five parts, and how context, the store and ToolRuntime reach tools, node-style hooks and wrap-style hooks, ending with a dynamic prompt and an auth-gate example. After a break it covered HumanInTheLoopMiddleware: an unguarded versus guarded cancel-booking agent, resuming with Command, the four decisions, a conditional interrupt based on refund amount, and an interactive approve/edit/reject loop. The last hour and a half was open student Q&A on assignments, state versus context, middleware order, memory, careers and setup errors.

## Main ideas

- Runtime holds information that is not conversation history, and it travels with the agent into tools and middleware.
- Runtime has five parts: context, store, stream_writer, execution_info and server_info. State is separate and holds messages plus any custom fields.
- A tool cannot reach the store directly. It receives a ToolRuntime parameter, and that is the only way to read context and the store inside a tool.
- Node-style hooks receive state and runtime. Wrap-style hooks receive a request object that contains both. A hook that does not accept those arguments fails.
- Human-in-the-loop needs a checkpointer and a thread ID. The agent pauses with an interrupt, and you answer it with a Command that carries a decision.
- The four decisions are approve, edit, reject and respond. Respond lets the human chat back without approving or rejecting.
- HumanInTheLoopMiddleware can take a function that receives a ToolCallRequest, so an interrupt can depend on the actual arguments, such as a refund amount over 100.
- State is mutable and carries over between tool calls. Context is fixed for a run and suits values like a user ID.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:05:42](../transcripts/2026-08-22.vtt#L69) | Where the course goes next | Reviews the docs: runtime and human-in-the-loop first, then MCP taught independently of LangChain, a GCP project, multi-agent and LangGraph. |
| [00:19:57](../transcripts/2026-08-22.vtt#L244) | What runtime is | Recaps AgentState (messages plus custom fields), then explains that create_agent runs on the LangGraph runtime, which exposes context, store, stream_writer, execution_info and server_info. |
| [00:29:06](../transcripts/2026-08-22.vtt#L379) | The problem and the wristband analogy | Connects to the CineBot mini project and explains why user ID, tier and location must travel outside the chat history. |
| [00:33:46](../transcripts/2026-08-22.vtt#L444) | context_schema in code | Defines a CineBotContext dataclass and passes context at invoke time. |
| [00:39:08](../transcripts/2026-08-22.vtt#L504) | ToolRuntime and the store | Builds fetch_customer_preferences that reads the user ID from runtime.context and preferences from an in-memory store. |
| [01:03:47](../transcripts/2026-08-22.vtt#L809) | Runtime in middleware hooks | Shows the error when a before_model hook takes no arguments, then fixes it with state and runtime; notes a plain tool does not fail without ToolRuntime. |
| [01:14:29](../transcripts/2026-08-22.vtt#L964) | Wrap-style hooks and dynamic prompt | Opens a scratch file in VS Code Insiders, shows request and handler arguments, and builds a dynamic_prompt that reads the user name from request.runtime.context. |
| [01:36:51](../transcripts/2026-08-22.vtt#L1259) | Auth gate with server_info | Writes a before_model gate that checks runtime.server_info and prints execution_info.thread_id. |
| [02:03:29](../transcripts/2026-08-22.vtt#L1479) | Human-in-the-loop: unguarded cancel | Explains the agentic loop, then shows a cancel_booking tool that cancels with no check. |
| [02:10:38](../transcripts/2026-08-22.vtt#L1574) | Guarded agent and resume with Command | Adds HumanInTheLoopMiddleware with a checkpointer, reads result.interrupts, and resumes with a Command; a stale agent definition causes a failed first try, fixed with a new thread ID. |
| [02:25:43](../transcripts/2026-08-22.vtt#L1794) | Reject and respond decisions | Shows a reject message, then an ask_customer tool that only allows respond so the human can answer a clarifying question. |
| [02:35:40](../transcripts/2026-08-22.vtt#L1924) | Conditional interrupts | Builds is_large_refund on ToolCallRequest so a 25 dollar refund passes and a larger one pauses for approval. |
| [02:52:31](../transcripts/2026-08-22.vtt#L2164) | Interactive HITL loop | Runs the loop that asks for approve, edit or reject, including editing the booking ID, and notes the MCP start tomorrow. |
| [03:03:15](../transcripts/2026-08-22.vtt#L2304) | Open Q&A begins | Students ask about response format with tools, tool retry versus tool error order, LangGraph versus LangChain, AutoGen and ADK, memory and RAG. |
| [03:55:50](../transcripts/2026-08-22.vtt#L4629) | State vs context, middleware order | Answers mutability and persistence of state versus context, wrap tool call behaviour, decorator versus class naming, and execution order of multiple middlewares. |
| [04:09:25](../transcripts/2026-08-22.vtt#L5129) | Token use and long-term memory | Discusses reducing context size by loading only relevant long-term memories and finding what fills the context. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:05:42](../transcripts/2026-08-22.vtt#L69) | LangChain documentation (advanced usage, runtime, human-in-the-loop) | not in the repo | Read through on screen to map the topics; no URL was spoken. |
| [00:25:02](../transcripts/2026-08-22.vtt#L319) | Class Colab notebook | [`Runtime_and_HITL.ipynb`](../modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime_and_HITL.ipynb) | Shared and used for all runtime and HITL code written live; the repo copy is the same notebook. |
| [00:21:34](../transcripts/2026-08-22.vtt#L269) | Runtime and HITL Excalidraw board | [`Runtime-HITL.excalidraw`](../modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime-HITL.excalidraw) | Drawn live to show agent, state, runtime and tools; the PDF export is Runtime-HITL.pdf. |
| [02:59:44](../transcripts/2026-08-22.vtt#L2259) | Runtime-HITL PDF export | [`Runtime-HITL.pdf`](../modules/03-langchain/2026-08-22-runtime-and-hitl/Runtime-HITL.pdf) | Exported at the end; he warns some images may be missing and shares the Excalidraw file too. |
| [01:14:29](../transcripts/2026-08-22.vtt#L964) | Scratch file for wrap-style hooks | not in the repo | Opened in VS Code Insiders to show the model request types; probably recovered:Hello_world.py (imports wrap_model_call, ToolCallRequest, dynamic_prompt) but the transcript never names the file. |
| [00:02:16](../transcripts/2026-08-22.vtt#L29) | Mesh API | not in the repo | Mentioned as an OpenRouter-like gateway to sign up for; no URL was spoken. |
| [02:03:29](../transcripts/2026-08-22.vtt#L1479) | Claude app asking clarifying questions | not in the repo | Shown as a real example of human-in-the-loop. |
| [01:29:45](../transcripts/2026-08-22.vtt#L1174) | Google ADK and other framework docs | not in the repo | Searched for runtime to show other frameworks have the same idea under other names. |
| [02:05:14](../transcripts/2026-08-22.vtt#L1504) | Previous class assignment (Agents and prebuilt middleware) | not in the repo | Mentioned as available on GitHub and the course link page; solutions promised the next week. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:27:19](../transcripts/2026-08-22.vtt#L354) | [Runtime and HITL](https://colab.research.google.com/drive/1dFuLlELzyS2NDIBgeVOowrqGJGFPERSL) | [`2026-08-22-runtime-and-hitl.ipynb`](../colab/2026-08-22-runtime-and-hitl.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-22-runtime-and-hitl.ipynb) |  |

## Code folders

- [`modules/03-langchain/2026-08-22-runtime-and-hitl`](../modules/03-langchain/2026-08-22-runtime-and-hitl)

## Questions from class

- [00:56:37](../transcripts/2026-08-22.vtt#L719) **Can the tool get user info directly from a client or store instead of using ToolRuntime?** No. LangChain passes a ToolRuntime to the tool, and that holds context, store and the rest. There is no direct store handle inside a tool.
- [02:37:22](../transcripts/2026-08-22.vtt#L1949) **If the user first responds and then changes their mind, will the agent still cancel?** If it has not cancelled yet, it will not. It depends on the tools and the decisions given.
- [03:03:15](../transcripts/2026-08-22.vtt#L2304) **With a response format and three tools, why does even a greeting come back in the structured format?** An agent with a response format always tries to answer in that format, including after tool results. Check return_direct and use a stronger model if the answer is odd.
- [03:08:34](../transcripts/2026-08-22.vtt#L2569) **Does the order of tool retry and tool error middleware matter?** Retry should come first so it retries up to three times and the error handler reports only the final failure. The reverse order can loop more.
- [03:13:28](../transcripts/2026-08-22.vtt#L2809) **When should I use LangGraph instead of LangChain, and is MCP different from tools?** LangGraph gives finer control of the graph that create_agent builds. MCP is in simple terms a collection of tools; LangChain will call MCP in the next classes.
- [03:20:24](../transcripts/2026-08-22.vtt#L3024) **Are ADK and LangChain conceptually the same, and is RAG always used for agent memory?** The concepts are the same under different names. Memory can be RAG or a plain structured store depending on the use case.
- [03:31:57](../transcripts/2026-08-22.vtt#L3619) **To keep a model current with changing policies, fine-tune or use RAG?** RAG. Fine-tuning is expensive and slow, and policy changes are handled better by retrieval.
- [03:43:19](../transcripts/2026-08-22.vtt#L4114) **A simple create_agent script fails with an import error on a local machine.** Likely a version mismatch between langchain, langchain-core and langsmith. Force reinstall all three together or use a fresh environment.
- [03:55:50](../transcripts/2026-08-22.vtt#L4629) **Is there a difference between a custom field in state and one in runtime context?** Earlier answer in class was unclear; he corrected it: state is mutable and carries over, context stays fixed for the run.
- [03:58:22](../transcripts/2026-08-22.vtt#L4699) **Does a change made inside a tool persist to the next tool call in the same invocation?** Only state changes persist. Context stays fixed, and tool arguments are new on every call.
- [04:03:31](../transcripts/2026-08-22.vtt#L4879) **Can the wrap hook functions use any name, and does middleware order matter?** Decorator-based hooks can have any name; class-based must match the hook name. Order matters: before and wrap hooks run in order and after hooks run in reverse.
- [04:11:16](../transcripts/2026-08-22.vtt#L5249) **How can state messages be trimmed so long chats do not use huge token counts?** Use long-term memory with semantic retrieval (for example Mem0) and find out what actually fills the context, such as tool definitions.

## Assignments

- Revise runtime, state and human-in-the-loop; he stressed revision.
- Assignment 2 (agents and prebuilt middleware) is already out; solutions come the next week.
- Set up VS Code, because MCP will not be taught in Colab.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:19:07](../transcripts/2026-08-22.vtt#L1699) | The guarded agent flow runs cleanly with a cancel approval. | The first resume attempt failed because an old agent definition was reused and interrupts came back empty. He redefined the agent, used a new thread ID, and then it worked. |
| [01:07:17](../transcripts/2026-08-22.vtt#L854) | Defining a tool without the runtime parameter fails the same way as a hook. | Only the before_model hook raised the two-argument error. A tool without ToolRuntime did not fail because that parameter is optional. |
| [01:36:51](../transcripts/2026-08-22.vtt#L1259) | The auth gate prints the user name and the thread ID. | The gate checks server_info and uses execution_info.thread_id; the printed message is a simple pass message. |
| [02:49:19](../transcripts/2026-08-22.vtt#L2124) | A 500 dollar refund was shown pausing. | The 25 dollar case passing with no interrupt is shown; the larger amount is not readable in the transcript, only that it paused. |
| [02:10:38](../transcripts/2026-08-22.vtt#L1574) | Calls pass version=v2 in the resume code. | He mentions a version argument and then removes it as not needed. |

## About the recording

- Break from 01:45:04 to about 01:55:15 has no speech.
- Several stretches of Hindi-English speech after 04:16:00 are garbled in the transcript, so those answers are hard to read.
- Transcript ends at 04:40:50 with the final goodbye; no truncation seen.
- Some function and package names are misheard (for example 'Steam Writer' for stream_writer).

---

← [Class 14: Shell Tool Middleware and Custom Middleware Hooks](../classes/2026-08-16-shell-tool-middleware-and-custom-middleware.md) · [All classes](../classes/README.md) · [Class 16: MCP 1: Why MCP exists, host/client/server, first server](../classes/2026-08-23-mcp-1-why-mcp-exists-host-client-server-first.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
