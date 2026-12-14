# Class 10 · Sun 26 Jul 2026 · LangChain Tools Deep Dive: CineBot Gets Hands

> A long session on LangChain tools: how to write them, what the model sees, ToolRuntime and stores, return_direct, and why tools must sometimes be loaded dynamically.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-26.vtt](../transcripts/2026-07-26.vtt) · **Recording:** 5 h 18 min · **Full notes:** [2026-07-26-langchain-tools-deep-dive.md](../notes/2026-07-26-langchain-tools-deep-dive.md) · **Earlier recap:** [2026-07-26-tools-deep-dive.md](../notes/recaps/2026-07-26-tools-deep-dive.md)

## The class at a glance

```mermaid
flowchart LR
  A["Model without tools"] --> B["Python function with @tool"]
  B --> C["Name and args_schema"]
  C --> D["Bind tools to model"]
  D --> E["ToolRuntime and store"]
  E --> F["return_direct"]
  F --> G["Dynamic tool loading"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langchain_Continue (CineBot) | [Colab](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) · [view on GitHub](../colab/2026-07-25-langchain-continue-cinebot.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) |
| Code folder | `modules/03-langchain/2026-07-25-structured-output-and-tools/` | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Diagram | Binding versus execution diagram (Langchain Tools notebook) (`Langchain-Tools.ipynb`) | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain-Tools.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain-Tools.ipynb) |
| Doc | LangChain docs: Tools page and pre-built tools | [docs.langchain.com](https://docs.langchain.com) |  |
| Site | OpenAI API platform (keys and usage) | [platform.openai.com](https://platform.openai.com/docs) |  |
| Transcript | `2026-07-26.vtt` | [open](../transcripts/2026-07-26.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-26.vtt) |
| Notes | `2026-07-26-langchain-tools-deep-dive.md` | [open](../notes/2026-07-26-langchain-tools-deep-dive.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-26-langchain-tools-deep-dive.md) |

## What was taught

The class started from the CineBot movie assistant, which could format answers but could not check live showtimes, and introduced tools as plain Python functions wrapped with @tool. It covered tool name and description overrides, the prebuilt Tavily tool, Pydantic args_schema, the reserved argument names config and runtime, and the point that binding tools to a model only produces a tool-call request. After a break it covered tool types (own, LangChain built-in, provider server-side, JSON schema), ToolRuntime (state, context, store, stream writer, execution info) with a save and recall favourite-genre example using InMemoryStore, and return_direct with an airline chatbot example. It ended by introducing dynamic tool loading (many tools, VIP versus normal users, tools found at runtime), which is taught with middleware in the next class, followed by about two hours of open questions.

## Main ideas

- A tool is a normal Python function with typed arguments, a return type and a docstring; the @tool decorator makes it usable by an agent.
- The function name becomes the tool name and the docstring becomes the description the model reads; both can be overridden in the decorator.
- A Pydantic args_schema with Field descriptions and limits gives the model richer information and checks the values; plain Python does not enforce types.
- config and runtime are reserved argument names in LangChain tools, so they should not be used as ordinary parameters.
- Binding tools to a model only makes the model request a tool call; an agent (or your own code) must actually run the tool.
- A tool can take a ToolRuntime argument that the model never sees, which gives it state, context, store, stream writer and execution info.
- return_direct=True sends the tool output straight back without a second model call, which keeps exact text such as a refund policy unchanged.
- Loading every tool for every user wastes tokens and lets users reach tools they should not have, so tools should be loaded dynamically; middleware, covered next class, is how.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:12:51](../transcripts/2026-07-26.vtt#L196) | CineBot has a brain but no hands | Recapped the CineBot idea and why a model with structured output still cannot act. |
| [00:16:06](../transcripts/2026-07-26.vtt#L304) | Asking about showtimes without a tool | Showed that the model has no live listings and, with a structured schema, still cannot give real timings. |
| [00:20:42](../transcripts/2026-07-26.vtt#L508) | First @tool: check_showtimes | Wrapped a function with the tool decorator; name comes from the function, description from the docstring; tools are 'glorified API calls'. |
| [00:28:29](../transcripts/2026-07-26.vtt#L868) | Overriding name and description | Built a reserve function and renamed it book_seats with a custom description in the decorator. |
| [00:31:41](../transcripts/2026-07-26.vtt#L1012) | Prebuilt tools and Tavily | Showed the LangChain tools docs and wrapped the Tavily search tool with a custom name and description. |
| [00:38:01](../transcripts/2026-07-26.vtt#L1268) | Pydantic args_schema | Defined a seat booking input model with Field descriptions and a Literal row, and printed .args. |
| [00:44:11](../transcripts/2026-07-26.vtt#L1548) | Reserved names config and runtime | Used a get_weather tool in an agent to show why config and runtime are reserved argument names: the error appears inside the tool message. |
| [01:04:14](../transcripts/2026-07-26.vtt#L2488) | Binding versus execution | Explained that bind_tools returns a tool-call request only; a diagram was added to the notebook and the basics were revised. |
| [01:33:38](../transcripts/2026-07-26.vtt#L3400) | Kinds of tools | Covered own functions, LangChain built-in tools, provider server-side tools and JSON-schema tools, with docstring and snake_case advice. |
| [01:47:29](../transcripts/2026-07-26.vtt#L3988) | Why not load all tools | Explained token cost and model confusion with 50 tools, and why paid users get different tools. |
| [01:53:38](../transcripts/2026-07-26.vtt#L4284) | ToolRuntime and the mirror analogy | Showed that a tool with a runtime argument sees state, context, store and stream writer while the model sees only the declared arguments. |
| [02:10:37](../transcripts/2026-07-26.vtt#L5084) | Favourite-genre tool with a store | Built save and recall tools that use runtime.store and attached the store to create_agent. |
| [02:48:03](../transcripts/2026-07-26.vtt#L6876) | Agent flow and return_direct | Drew the request, tool call, result and final answer flow, then used return_direct for a refund policy tool. |
| [02:58:54](../transcripts/2026-07-26.vtt#L7464) | Dynamic tool loading | Introduced the need for it with many connectors, VIP versus normal users and tools discovered at runtime; middleware is taught next class. |
| [03:11:19](../transcripts/2026-07-26.vtt#L8064) | Class revision and Claude token view | Recapped the class and showed in Claude that some models load tools on demand while another loads all of them. |
| [03:21:27](../transcripts/2026-07-26.vtt#L8524) | Open Q&A | About two hours of questions on API keys, args_schema, the store, return_direct, dynamic loading, memory, careers and MCP. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:09:38](../transcripts/2026-07-26.vtt#L68) | Class Colab notebook (LangChain complete code) | [colab.research.google.com](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) | Shared link; the whole class was coded live in this notebook, continuing from the structured-output cells. |
| [00:31:41](../transcripts/2026-07-26.vtt#L1012) | LangChain docs: Tools page and pre-built tools | [docs.langchain.com](https://docs.langchain.com) | Opened to show tools and toolkits, the Tavily integration, and later the reserved argument names and ToolRuntime sections. |
| [00:33:20](../transcripts/2026-07-26.vtt#L1076) | Tavily search (langchain-tavily) | Tool used in class | Installed and wrapped as a custom named tool; needs a Tavily API key and has about 1,000 free calls. |
| [01:07:19](../transcripts/2026-07-26.vtt#L2636) | Binding versus execution diagram (Langchain Tools notebook) | [`Langchain-Tools.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain-Tools.ipynb) | A mermaid diagram of model plus bind_tools added to the notes; the repo file holds this diagram and the model-view diagram. |
| [01:44:20](../transcripts/2026-07-26.vtt#L3856) | LangChain Tavily search tool source on GitHub | Shown on screen in class | Shown to explain that built-in tools are ordinary classes. |
| [01:59:43](../transcripts/2026-07-26.vtt#L4580) | LangChain docs: tool runtime access | [docs.langchain.com](https://docs.langchain.com) | Walked through state, context, store, stream writer, execution info and server info. |
| [02:10:37](../transcripts/2026-07-26.vtt#L5084) | ChatGPT | Tool used in class | Used to explain InMemorySaver, to look up a Pydantic Field detail, and to reformat agent output. |
| [02:57:17](../transcripts/2026-07-26.vtt#L7392) | News article on the airline chatbot refund ruling | Shown on screen in class | Shown as the real case behind the return_direct example. |
| [03:14:23](../transcripts/2026-07-26.vtt#L8180) | Claude app context-usage view | Live demo in class | Compared token use after a simple hi across models to show on-demand versus full tool loading. |
| [03:22:13](../transcripts/2026-07-26.vtt#L8564) | OpenAI API platform (keys and usage) | [platform.openai.com](https://platform.openai.com/docs) | Shown for creating keys, the 5 dollar minimum prepaid credit, and usage; also used earlier at 01:38:14. |
| [03:47:03](../transcripts/2026-07-26.vtt#L9956) | Whiteboard drawings, notes and assignment (to be uploaded) | Whiteboard in class | The Excalidraw whiteboard, notebooks and assignment are shared through the course's shared link. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:15:06](../transcripts/2026-07-26.vtt#L268) | [Langchain_Continue (CineBot)](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) | [`2026-07-25-langchain-continue-cinebot.ipynb`](../colab/2026-07-25-langchain-continue-cinebot.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) | Continued from 25 Jul. |

## Code folders

- [`modules/03-langchain/2026-07-25-structured-output-and-tools`](../modules/03-langchain/2026-07-25-structured-output-and-tools)

## Questions from class

- [00:59:35](../transcripts/2026-07-26.vtt#L2300) **Why is the Pydantic weather input not used in the weather tool?** It was left out to show how runtime and config behave as reserved names; with the schema, the fields would be read as weatherInput.location and so on.
- [01:29:02](../transcripts/2026-07-26.vtt#L3196) **What is the benefit of passing an args_schema to a tool?** Without it the model has only type hints; with a Pydantic schema it gets field descriptions and limits, and the values are validated, so fewer wrong calls.
- [03:21:31](../transcripts/2026-07-26.vtt#L8540) **Do I need a credit card for the OpenAI API?** Yes, at least 5 dollars prepaid credit; Groq or OpenRouter give free, rate-limited access and only the model string and key change.
- [03:28:44](../transcripts/2026-07-26.vtt#L8960) **Do args_schema fields replace or add to the function parameters?** They must match the function parameters exactly; there is no automatic renaming, so keep names such as seats and seat_count consistent.
- [03:34:56](../transcripts/2026-07-26.vtt#L9324) **Is the in-memory store lost when the app closes?** Yes, it lives in RAM; production code should switch to a persistent store such as Postgres, per the memory docs.
- [03:36:14](../transcripts/2026-07-26.vtt#L9396) **If only the standard booking tool is given, will a VIP request pick a VIP tool dynamically?** No, that does not happen by default; the logic that decides which tools to load is middleware, taught next class.
- [03:42:33](../transcripts/2026-07-26.vtt#L9712) **What is the difference between dynamic tool loading and calling?** Calling is the model choosing among available tools; loading is deciding which tools are exposed at all, for example out of 25 to 50.
- [04:07:59](../transcripts/2026-07-26.vtt#L11024) **What does return_direct do?** The tool output is returned as is and the final model call is skipped, for text like a refund policy where paraphrasing would be risky.
- [04:20:53](../transcripts/2026-07-26.vtt#L11720) **Can config and runtime be used inside a schema instead of as direct parameters? Why a runtime and not compile-time error?** A schema may pass them, which is worth trying; the error shows at runtime because Python has no compile-time checks, and mypy or pyright can help.
- [04:56:39](../transcripts/2026-07-26.vtt#L13568) **How does dynamic tool loading differ from MCP?** MCP is only a collection of tools or APIs; dynamic loading is the choice of which tools to expose, including tools from MCP servers.
- [05:03:51](../transcripts/2026-07-26.vtt#L13932) **How does LangChain memory differ from a cloud agent memory service?** Memory is like a database; LangChain has its own stores, but any external database can be used, and long-term memory should not live in RAM.

## Assignments

- Complete the CineBot assignment shared later that day, with a new Colab, notebooks, whiteboard and revision slides in the shared link.
- Revise the earlier classes, especially that a model can never run a tool itself.
- Try putting config or runtime inside a schema and observe the result.

## About the recording

- Teaching starts at 00:12:51 in the recording.
- Breaks around 01:15:00 to 01:25:54 and near 02:46:25.
- Open Q&A begins at 03:21:27.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 9: Structured Output in LangChain: CineBot](../classes/2026-07-25-structured-output-in-langchain-cinebot.md) · [All classes](../classes/README.md) · [Class 11: Agents, dynamic tool gating, memory and TripMate](../classes/2026-08-01-agents-dynamic-tool-gating-memory-and-tripmate.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
