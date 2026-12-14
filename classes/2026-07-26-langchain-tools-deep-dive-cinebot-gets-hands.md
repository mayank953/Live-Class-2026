# Class 10 · Sun 26 Jul 2026 · LangChain Tools Deep Dive: CineBot Gets Hands

> A long session on LangChain tools: how to write them, what the model sees, ToolRuntime and stores, return_direct, and why tools must sometimes be loaded dynamically.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-26.vtt](../transcripts/2026-07-26.vtt) · **Recording:** 5 h 18 min · **Full notes:** [2026-07-26-langchain-tools-deep-dive.md](../notes/2026-07-26-langchain-tools-deep-dive.md) · **Earlier recap:** [2026-07-26-tools-deep-dive.md](../notes/recaps/2026-07-26-tools-deep-dive.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langchain_Continue (CineBot) | [Colab](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) · [view on GitHub](../colab/2026-07-25-langchain-continue-cinebot.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) |
| Code folder | `modules/03-langchain/2026-07-25-structured-output-and-tools/` | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Diagram | Binding versus execution diagram (Langchain Tools notebook) (`Langchain-Tools.ipynb`) | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain-Tools.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain-Tools.ipynb) |
| Transcript | `2026-07-26.vtt` | [open](../transcripts/2026-07-26.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-26.vtt) |
| Notes | `2026-07-26-langchain-tools-deep-dive.md` | [open](../notes/2026-07-26-langchain-tools-deep-dive.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-26-langchain-tools-deep-dive.md) |

## What was taught

The class started from the CineBot movie assistant, which could format answers but could not check live showtimes, and introduced tools as plain Python functions wrapped with @tool. It covered tool name and description overrides, the prebuilt Tavily tool, Pydantic args_schema, the reserved argument names config and runtime, and the point that binding tools to a model only produces a tool-call request. After a break it covered tool types (own, LangChain built-in, provider server-side, JSON schema), ToolRuntime (state, context, store, stream writer, execution info) with a save and recall favourite-genre demo using InMemoryStore, and return_direct with an airline chatbot example. It ended with the problem of dynamic tool loading (many tools, VIP versus normal users, tools found at runtime), left for middleware in the next class, followed by about two hours of student questions.

## Main ideas

- A tool is a normal Python function with typed arguments, a return type and a docstring; the @tool decorator makes it usable by an agent.
- The function name becomes the tool name and the docstring becomes the description the model reads; both can be overridden in the decorator.
- A Pydantic args_schema with Field descriptions and limits gives the model richer information and checks the values; plain Python does not enforce types.
- config and runtime are reserved argument names in LangChain tools; the tool is defined fine but fails when it is called.
- Binding tools to a model only makes the model request a tool call; an agent (or your own code) must actually run the tool.
- A tool can take a ToolRuntime argument that the model never sees, which gives it state, context, store, stream writer and execution info.
- return_direct=True sends the tool output straight back without a second model call, which avoids the model rewording exact text such as a refund policy.
- Loading every tool for every user wastes tokens and lets users reach tools they should not have, so tools should be loaded dynamically; the how (middleware) comes next class.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:12:51](../transcripts/2026-07-26.vtt#L196) | CineBot has a brain but no hands | Recaps the CineBot idea and why a model with structured output still cannot act. |
| [00:16:06](../transcripts/2026-07-26.vtt#L304) | Asking about showtimes without a tool | The model says it has no live listings and, with a structured schema, still cannot give real timings. |
| [00:20:42](../transcripts/2026-07-26.vtt#L508) | First @tool: check_showtimes | Wraps a function with the tool decorator; name from function, description from docstring; tools are 'glorified API calls'. |
| [00:28:29](../transcripts/2026-07-26.vtt#L868) | Overriding name and description | Builds a reserve function and renames it book_seats with a custom description in the decorator. |
| [00:31:41](../transcripts/2026-07-26.vtt#L1012) | Prebuilt tools and Tavily | Shows the LangChain tools docs and wraps the Tavily search tool with a custom name and description. |
| [00:38:01](../transcripts/2026-07-26.vtt#L1268) | Pydantic args_schema | Defines a seat booking input model with Field descriptions and a Literal row, and prints .args. |
| [00:44:11](../transcripts/2026-07-26.vtt#L1548) | Reserved names config and runtime | Tries a get_weather tool with config and runtime in an agent and finds the error inside the tool message. |
| [01:04:14](../transcripts/2026-07-26.vtt#L2488) | Binding versus execution | bind_tools returns a tool-call request only; a diagram is pasted into the notebook; revision of the basics. |
| [01:33:38](../transcripts/2026-07-26.vtt#L3400) | Kinds of tools | Own functions, LangChain built-in tools, provider server-side tools, and JSON-schema tools; docstring and snake_case advice. |
| [01:47:29](../transcripts/2026-07-26.vtt#L3988) | Why not load all tools | Explains token cost and model confusion with 50 tools, and why paid users get different tools. |
| [01:53:38](../transcripts/2026-07-26.vtt#L4284) | ToolRuntime and the mirror analogy | A tool with a runtime argument sees state, context, store and stream writer while the model sees only declared arguments. |
| [02:10:37](../transcripts/2026-07-26.vtt#L5084) | Favourite-genre tool with a store | Builds save and recall tools that use runtime.store, fixes version and import errors, and attaches the store to create_agent. |
| [02:48:03](../transcripts/2026-07-26.vtt#L6876) | Agent flow and return_direct | Draws the request, tool call, result and final answer flow, then uses return_direct for a refund policy tool. |
| [02:58:54](../transcripts/2026-07-26.vtt#L7464) | Dynamic tool loading | Many connectors, VIP versus normal user, and tools discovered at runtime; middleware to be taught next class. |
| [03:11:19](../transcripts/2026-07-26.vtt#L8064) | Class revision and Claude token demo | Recaps the class and shows in Claude that some models load tools on demand while another loads all of them. |
| [03:21:27](../transcripts/2026-07-26.vtt#L8524) | Student questions | About two hours of questions on API keys, args_schema, the store, return_direct, dynamic loading, memory, careers and MCP. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:09:38](../transcripts/2026-07-26.vtt#L68) | Class Colab notebook (LangChain complete code) | [colab.research.google.com](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) | Shared link; the whole class is coded live in this notebook, continuing from the structured-output cells. |
| [00:31:41](../transcripts/2026-07-26.vtt#L1012) | LangChain docs: Tools page and pre-built tools | not in the repo | Opened to show tools and toolkits, the Tavily integration, and later the reserved argument names and ToolRuntime sections; URL not spoken. |
| [00:33:20](../transcripts/2026-07-26.vtt#L1076) | Tavily search (langchain-tavily) | not in the repo | Installed and wrapped as a custom named tool; needs a Tavily API key and has about 1,000 free calls. |
| [01:07:19](../transcripts/2026-07-26.vtt#L2636) | Binding versus execution diagram (Langchain Tools notebook) | [`Langchain-Tools.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain-Tools.ipynb) | A mermaid diagram of model plus bind_tools pasted into the notes; the repo file holds this diagram and the model-view diagram, matched by content. |
| [01:44:20](../transcripts/2026-07-26.vtt#L3856) | LangChain Tavily search tool source on GitHub | not in the repo | Shown to prove built-in tools are ordinary classes; URL not spoken. |
| [01:59:43](../transcripts/2026-07-26.vtt#L4580) | LangChain docs: tool runtime access | not in the repo | Read through state, context, store, stream writer, execution info and server info. |
| [02:10:37](../transcripts/2026-07-26.vtt#L5084) | ChatGPT | not in the repo | Used to explain InMemorySaver, to fix a Pydantic Field error, and to reformat agent output. |
| [02:57:17](../transcripts/2026-07-26.vtt#L7392) | News article on the airline chatbot refund ruling | not in the repo | Shown as the real case behind the return_direct example; URL not spoken. |
| [03:14:23](../transcripts/2026-07-26.vtt#L8180) | Claude app context-usage view | not in the repo | Compares token use after a simple hi across models to show on-demand versus full tool loading. |
| [03:22:13](../transcripts/2026-07-26.vtt#L8564) | OpenAI API platform (keys and usage) | not in the repo | Shown for creating keys, the 5 dollar minimum prepaid credit, and usage; also used earlier at 01:38:14. |
| [03:47:03](../transcripts/2026-07-26.vtt#L9956) | Whiteboard drawings, notes and assignment (to be uploaded) | not in the repo | Instructor says the Excalidraw whiteboard, notebooks and assignment will go in the shared craft link, not the platform resources section. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:15:06](../transcripts/2026-07-26.vtt#L268) | [Langchain_Continue (CineBot)](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) | [`2026-07-25-langchain-continue-cinebot.ipynb`](../colab/2026-07-25-langchain-continue-cinebot.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) | Continued from 25 Jul. |

## Code folders

- [`modules/03-langchain/2026-07-25-structured-output-and-tools`](../modules/03-langchain/2026-07-25-structured-output-and-tools)

## Questions from class

- [00:59:35](../transcripts/2026-07-26.vtt#L2300) **Why is the Pydantic weather input not used in the weather tool?** It was left out on purpose to show how runtime and config fail; using it would avoid that, and the schema fields would then be read as weatherInput.location and so on.
- [01:29:02](../transcripts/2026-07-26.vtt#L3196) **What is the benefit of passing an args_schema to a tool?** Without it the model has only type hints; with a Pydantic schema it gets field descriptions and limits, and the values are validated, so fewer wrong calls.
- [03:21:31](../transcripts/2026-07-26.vtt#L8540) **Do I need a credit card for the OpenAI API?** Yes, at least 5 dollars prepaid credit; Groq or OpenRouter give free, rate-limited access and only the model string and key change.
- [03:28:44](../transcripts/2026-07-26.vtt#L8960) **Do args_schema fields replace or add to the function parameters?** They must match the function parameters exactly; there is no automatic renaming, and the instructor admitted his example mismatched seats and seat_count.
- [03:34:56](../transcripts/2026-07-26.vtt#L9324) **Is the in-memory store lost when the app closes?** Yes, it lives in RAM; production code should switch to a persistent store such as Postgres, per the memory docs.
- [03:36:14](../transcripts/2026-07-26.vtt#L9396) **If only the standard booking tool is given, will a VIP request pick a VIP tool dynamically?** No, that does not happen by default; the logic that decides which tools to load is middleware, taught next class.
- [03:42:33](../transcripts/2026-07-26.vtt#L9712) **What is the difference between dynamic tool loading and calling?** Calling is the model choosing among available tools; loading is deciding which tools are exposed at all, for example out of 25 to 50.
- [04:07:59](../transcripts/2026-07-26.vtt#L11024) **What does return_direct do?** The tool output is returned as is and the final model call is skipped, for text like a refund policy where paraphrasing would be risky.
- [04:20:53](../transcripts/2026-07-26.vtt#L11720) **Can config and runtime be used inside a schema instead of as direct parameters? Why a runtime and not compile-time error?** Instructor thought a schema might pass but had not tested it; the runtime error is because Python has no compile-time checks, and mypy or pyright could help.
- [04:56:39](../transcripts/2026-07-26.vtt#L13568) **How does dynamic tool loading differ from MCP?** MCP is only a collection of tools or APIs; dynamic loading is the choice of which tools to expose, including tools from MCP servers.
- [05:03:51](../transcripts/2026-07-26.vtt#L13932) **How does LangChain memory differ from a cloud agent memory service?** Memory is like a database; LangChain has its own stores, but any external database can be used, and long-term memory should not live in RAM.

## Assignments

- Assignment tied to this class (CineBot concepts) promised for later that day, with a new Colab, notebooks, whiteboard and revision slides in the shared craft link.
- Revise the earlier classes, especially that a model can never run a tool itself.
- Try putting config or runtime inside a schema to see whether it fails; the instructor also said he would test it.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:52:38](../transcripts/2026-07-26.vtt#L7136) | The body of the notes has no section on return_direct, the airline chatbot case, or the dynamic tool loading problem (VIP versus normal user, many connectors, tools found at runtime); they appear only as Q&A rows. | From 02:48:03 to 03:19:06 about half an hour is spent on the two-model-call flow, return_direct with a refund policy, and the dynamic loading problem, plus a Claude and Haiku token demo at 03:14:23. |
| [02:13:38](../transcripts/2026-07-26.vtt#L5244) | The favourite-genre demo shows memory that survives across separate conversations, with a 'days later' sequence, and the code stores with put(customer_id, 'preferences', {...}). | The store is an in-memory store in RAM, lost on restart (02:35:40, 03:34:56); the put uses the customer ID with 'preferences' as namespace and favorite genre as the key, not 'preferences' as the key. |
| [00:09:38](../transcripts/2026-07-26.vtt#L68) | Recap links the Colab 1KlOpWf5... as the live Colab and the Student_Reference notebook as the class code. | The class link for 25-26 Jul is the 1BfYVn... Colab (the 1KlOp... link is the 1 Aug assignment material); the assignment notebook was said to be made after class (00:08:06, 03:19:06). |
| [00:44:11](../transcripts/2026-07-26.vtt#L1548) | Recap shows the reserved-name trap as a try/except around a broken_tool that fails on invoke. | A get_weather tool with config and runtime was given to create_agent; the instructor first thought it had not failed, then found the error in the AI tool-call message at 00:51:56, and retried with only config. |
| [00:20:42](../transcripts/2026-07-26.vtt#L508) | Recap shows check_showtimes with a lookup dictionary and an Args section in the docstring. | A quickly pasted function with a short docstring is used; the docstring Args section and dictionary are not shown or discussed. |
| [01:47:29](../transcripts/2026-07-26.vtt#L3988) | Notes do not mention why loading all tools is a problem or the 2.5K tokens for 5 tools reasoning. | The instructor explains token cost and model confusion with many tools (01:49:02) and links it to ChatGPT and Claude giving different tools to paid users. |
| [02:19:53](../transcripts/2026-07-26.vtt#L5552) | Notes present the store demo as running cleanly. | About ten minutes went on import and version errors (InMemorySaver versus InMemoryStore, langgraph install, kernel restart) before the demo worked at 02:29:23. |

## About the recording

- Recording starts at 00:08:06, so the greeting and first minutes are missing.
- Break of about ten minutes around 01:15:00 to 01:25:54 (no audio text); another short break near 02:46:25.
- Speech-to-text errors throughout, for example 'at the rate tool' for @tool and 'Pieddict' for Pydantic; the Hindi passage near 05:02:41 is garbled.
- Many student questions are only partly captured; the transcript ends with the goodbye at 05:18:50.

---

← [Class 9: Structured Output in LangChain: CineBot](../classes/2026-07-25-structured-output-in-langchain-cinebot.md) · [All classes](../classes/README.md) · [Class 11: Agents, dynamic tool gating, memory and TripMate](../classes/2026-08-01-agents-dynamic-tool-gating-memory-and-tripmate.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
