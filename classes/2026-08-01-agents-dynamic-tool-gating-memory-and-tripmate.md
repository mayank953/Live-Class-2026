# Class 11 · Sat 1 Aug 2026 · Agents, dynamic tool gating, memory and TripMate

> A revision of structured output and tools, then dynamic tool loading with middleware, headless tools, the agentic loop, real tools and checkpointer memory.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-08-01.vtt](../transcripts/2026-08-01.vtt) · **Recording:** 5 h 08 min · **Full notes:** [2026-08-01-langchain-agents-memory-middleware.md](../notes/2026-08-01-langchain-agents-memory-middleware.md) · **Earlier recap:** [2026-08-01-agents-middleware-memory.md](../notes/recaps/2026-08-01-agents-middleware-memory.md)

## The class at a glance

```mermaid
flowchart LR
  A["Tools for every user"] --> B["Dynamic tool loading"]
  B --> C["wrap_model_call middleware"]
  C --> D["Custom state schema"]
  D --> E["Agentic loop"]
  E --> F["InMemorySaver thread_id"]
  F --> G["Store and context"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langchain_Continue (CineBot) | [Colab](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) · [view on GitHub](../colab/2026-07-25-langchain-continue-cinebot.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) |
| Colab notebook | Student_Reference_Structured_Output_and_Tools | [Colab](https://colab.research.google.com/drive/1KlOpWf5-KIwsA0UaqWH98eISyZZQphXD) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-01-student-reference-structured-output-and-tools.ipynb) · [view on GitHub](../colab/2026-08-01-student-reference-structured-output-and-tools.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-08-01-student-reference-structured-output-and-tools.ipynb) |
| Code folder | `modules/03-langchain/2026-08-01-agents-memory-middleware/` | [open](../modules/03-langchain/2026-08-01-agents-memory-middleware) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Student reference notebook (structured output and tools) (`Student_Reference_Structured_Output_and_Tools.ipynb`) | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20&%20Questions/Student_Reference_Structured_Output_and_Tools.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20%26%20Questions/Student_Reference_Structured_Output_and_Tools.ipynb) |
| Doc | Assignment and interview questions shared earlier (`LangChain_Interview_Questions_Researched.md.pdf`) | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20&%20Questions/LangChain_Interview_Questions_Researched.md.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20%26%20Questions/LangChain_Interview_Questions_Researched.md.pdf) |
| Notebook | Class notebook with CineBot gating and TripMate (`Langchain_Till_Agents.ipynb`) | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Till_Agents.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Till_Agents.ipynb) |
| Doc | LangChain docs: dynamic tools and middleware overview | [docs.langchain.com](https://docs.langchain.com) |  |
| Transcript | `2026-08-01.vtt` | [open](../transcripts/2026-08-01.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-01.vtt) |
| Notes | `2026-08-01-langchain-agents-memory-middleware.md` | [open](../notes/2026-08-01-langchain-agents-memory-middleware.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-01-langchain-agents-memory-middleware.md) |

## What was taught

The class opened with a quick revision of structured output and tools from the student reference notebook. It then posed the VIP-versus-standard tool problem and solved it with dynamic tool loading using a wrap_model_call middleware, including the custom state field the middleware needs. Headless tools and the agentic loop (agent = model + harness) followed. In the second half the instructor built real tools for a TripMate project (Open-Meteo weather, Tavily search, SQLite save and get trip), showed that an agent forgets a name between calls, and added memory with InMemorySaver and a thread_id. He then added an InMemoryStore for preferences and a context schema for premium gating. The complete TripMate agent was previewed and set as homework to refine. About two hours of open Q&A closed the session.

## Main ideas

- Every earlier topic (models, messages, structured output, tools) is a part of an agent; an agent is a model plus a harness.
- A model only says which tool to call; the framework runs it and the result goes back to the model, not to the user.
- Do not give every user every tool: dynamic tool loading filters the tool list at run time, based on state, permissions or flags.
- Plain Python if/else cannot see agent state or store, so the filtering is done in middleware such as wrap_model_call.
- Any extra field a middleware reads, such as is_vip_member, must be declared in a custom state schema so it is tracked.
- Headless tools are defined on the server but run on the user's device (location, clipboard, payment).
- An agent does not remember between invoke calls on its own; a checkpointer (InMemorySaver) plus a thread_id in the config gives short-term memory per conversation.
- Use a memory saver for one chat's history, a memory store for user preferences across chats, a cache for repeated requests, and a database for application data.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:01:32](../transcripts/2026-08-01.vtt#L64) | Shared prep material | Reminded the class of the reference notebook, assignment and interview questions; solutions are shared later. |
| [00:04:35](../transcripts/2026-08-01.vtt#L204) | Revision: structured output | Quick walk through the student reference notebook: with_structured_output, provider vs tool strategy, Union schemas and error handling. |
| [00:15:43](../transcripts/2026-08-01.vtt#L674) | Revision: tools and tool runtime | Recapped tool calling, prebuilt tools, reserved names config and runtime, ToolRuntime with state and store, and return_direct. |
| [00:25:01](../transcripts/2026-08-01.vtt#L1114) | Why not every tool for every user | Showed ChatGPT connectors as collections of tools and posed the VIP vs standard booking problem. |
| [00:31:13](../transcripts/2026-08-01.vtt#L1459) | Dynamic tool loading | Walked through the docs on filtering pre-registered tools by state, permission or feature flag, and introduced middleware as cuts into the agent loop. |
| [00:43:48](../transcripts/2026-08-01.vtt#L2154) | VIP gating middleware code | Explained the wrap_model_call middleware that removes the VIP tool when is_vip_member is false, and why plain if/else cannot do this. |
| [00:59:29](../transcripts/2026-08-01.vtt#L2799) | Gated versus ungated agent | Compared the ungated agent, where the VIP tool is called, with the gated agent, and introduced the is_vip_member flag. |
| [01:19:11](../transcripts/2026-08-01.vtt#L3249) | Custom state schema for the flag | Explained that the flag must be tracked in a state schema and added it; the VIP tool now appears only for VIP users. |
| [01:25:19](../transcripts/2026-08-01.vtt#L3574) | Headless tools | Explained tools that run on the user's browser or app (location, clipboard, payment) and walked through the docs definition. |
| [01:32:56](../transcripts/2026-08-01.vtt#L4069) | Agentic loop and agent = model + harness | Restated the loop, stop reasons, max turns, and that tool output goes back to the model. |
| [01:47:01](../transcripts/2026-08-01.vtt#L4899) | Real tools: weather, search, SQLite | Built a real Open-Meteo weather tool, a Tavily search tool, and a SQLite trips table with save and get tools for TripMate. |
| [02:08:33](../transcripts/2026-08-01.vtt#L6234) | Agent memory: InMemorySaver and thread_id | Showed that the agent does not recall a name on its own, then added InMemorySaver and a config with thread_id, and showed that a new thread starts fresh. |
| [02:31:52](../transcripts/2026-08-01.vtt#L7544) | TripMate agent with multi-schema output | Built the TripMate agent with new, modify and cancel trip schemas and tested a Bali trip request. |
| [02:41:00](../transcripts/2026-08-01.vtt#L8124) | InMemoryStore and context schema | Added a store for preferences, a premium concierge tool gated by middleware, and a TravelerContext passed as context. |
| [03:02:38](../transcripts/2026-08-01.vtt#L9399) | Full TripMate agent and homework | Previewed the complete TripMate agent and set it as homework to refine, including limiting its tool loop and token use. |
| [03:11:35](../transcripts/2026-08-01.vtt#L9804) | Open Q&A | About two hours of student questions on thread_id, memory choices, caching, wrapped middleware, tool counts, tier switching and learning approach, ending at 05:08:23. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:01:32](../transcripts/2026-08-01.vtt#L64) | Student reference notebook (structured output and tools) | [`Student_Reference_Structured_Output_and_Tools.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20&%20Questions/Student_Reference_Structured_Output_and_Tools.ipynb) | Scrolled through for the first 20 minutes as a revision of structured output and tools. |
| [00:01:32](../transcripts/2026-08-01.vtt#L64) | Assignment and interview questions shared earlier | [`LangChain_Interview_Questions_Researched.md.pdf`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20&%20Questions/LangChain_Interview_Questions_Researched.md.pdf) | Three files shared before class; solutions are shared later. |
| [00:25:01](../transcripts/2026-08-01.vtt#L1114) | ChatGPT connectors page | Shown on screen in class | Shown logged in and logged out to illustrate tools per user plan. |
| [00:35:57](../transcripts/2026-08-01.vtt#L1714) | LangChain docs: dynamic tools and middleware overview | [docs.langchain.com](https://docs.langchain.com) | Walked through the state-based and store-based tool filtering examples and the middleware loop diagram. |
| [00:46:48](../transcripts/2026-08-01.vtt#L2334) | Class notebook with CineBot gating and TripMate | [`Langchain_Till_Agents.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Till_Agents.ipynb) | Repo notebook with the code from this class: gated agent, TripMate, InMemorySaver and TravelerContext. |
| [01:28:22](../transcripts/2026-08-01.vtt#L3794) | LangChain docs: headless tools | [docs.langchain.com](https://docs.langchain.com) | Walked through the definition: name, description and schema on the server, implementation on the client. |
| [01:48:31](../transcripts/2026-08-01.vtt#L5009) | Open-Meteo geocoding and weather API | Tool used in class | Free keyless API called with requests inside a real weather tool; tested with Tokyo, New Delhi and Bangalore. |
| [01:54:37](../transcripts/2026-08-01.vtt#L5419) | Tavily search (langchain-tavily) | Tool used in class | Installed and wrapped as a search tool. |
| [02:04:00](../transcripts/2026-08-01.vtt#L5934) | SQLite database file for TripMate | Tool used in class | A local .db file created in Colab, shown in the file panel, used by save-trip and get-trip tools. |
| [02:22:23](../transcripts/2026-08-01.vtt#L7004) | LangChain docs: Agents page (state and thread ID) | [docs.langchain.com](https://docs.langchain.com) | Showed that a new message plus a thread ID lets the agent persist and resume history. |
| [03:33:24](../transcripts/2026-08-01.vtt#L11069) | Course links page (centralized index) | Shown on screen in class | The one place for assignments, Colabs and the doubt bot, shared in chat. |
| [04:34:28](../transcripts/2026-08-01.vtt#L14809) | Claude app model switching | Live demo in class | Used to show that changing model mid-chat is a software design choice, not an agent limit. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [01:49:03](../transcripts/2026-08-01.vtt#L5034) | [Langchain_Continue (CineBot)](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) | [`2026-07-25-langchain-continue-cinebot.ipynb`](../colab/2026-07-25-langchain-continue-cinebot.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) | Agents and TripMate were added on 1 Aug. |
|  | [Student_Reference_Structured_Output_and_Tools](https://colab.research.google.com/drive/1KlOpWf5-KIwsA0UaqWH98eISyZZQphXD) | [`2026-08-01-student-reference-structured-output-and-tools.ipynb`](../colab/2026-08-01-student-reference-structured-output-and-tools.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-01-student-reference-structured-output-and-tools.ipynb) | Reference notebook shared this day. |

## Code folders

- [`modules/03-langchain/2026-08-01-agents-memory-middleware`](../modules/03-langchain/2026-08-01-agents-memory-middleware)

## Questions from class

- [00:46:48](../transcripts/2026-08-01.vtt#L2334) **Why not use a simple if/else in Python to pick which tool list to send?** Plain Python outside the agent cannot read the agent's state or store at run time; middleware runs inside the agent and can.
- [03:11:51](../transcripts/2026-08-01.vtt#L9829) **What is the configuration for, and is thread_id a reserved word?** The in-memory saver looks for a thread_id in the config; it is just a unique ID the application controls, one per session.
- [03:14:09](../transcripts/2026-08-01.vtt#L9974) **Can we see what is stored in memory for a thread?** Yes through the checkpointer API, which belongs to LangGraph and is covered there.
- [03:17:37](../transcripts/2026-08-01.vtt#L10199) **What happens if a tool fails or times out; can an agent find tools at run time?** Recoverable failures are retried by the harness, fatal ones fail the run; tools arriving via MCP can be loaded at run time with middleware.
- [03:22:16](../transcripts/2026-08-01.vtt#L10504) **Can a model write the SQL query itself instead of a fixed query?** Yes, if it is given the table schema; a SQL agent is covered later, and here the tool runs fixed SQL.
- [03:35:32](../transcripts/2026-08-01.vtt#L11209) **When to use memory store, in-memory saver, caching or a database?** Saver for one chat, store for preferences across chats, cache for repeated identical requests, database for everything the application needs; prompt caching is a separate model-side idea.
- [03:44:44](../transcripts/2026-08-01.vtt#L11799) **How do we improve performance and monitor an agent cheaply?** Find where time goes with tracing tools like LangSmith plus logs; the right choice depends on the depth of insight needed.
- [03:50:19](../transcripts/2026-08-01.vtt#L12104) **Why wrap model call instead of a normal function?** The wrapping marks the function as middleware so LangChain passes it the model request; a plain function or a tool decorator would get the wrong inputs.
- [04:05:02](../transcripts/2026-08-01.vtt#L12899) **How is the tool runtime state different from the store?** State lives only for one invoke; the saver keeps history per thread and the store keeps preferences across chats.
- [04:26:25](../transcripts/2026-08-01.vtt#L14274) **Is it fine to register 10,000 tools and filter them by user?** No, more than about 7 to 10 tools per agent is poor design; split into several agents with relevant tools.
- [04:28:17](../transcripts/2026-08-01.vtt#L14379) **If a user upgrades mid-chat, does a new agent take over?** No, the tier is sent at run time and the same agent filters tools; passing earlier messages to a different model is a software task.
- [04:39:25](../transcripts/2026-08-01.vtt#L15139) **How is the memory saver different from appending to a messages list?** Each invoke starts clean; the saver restores earlier history for the same thread ID.

## Assignments

- Refine the full TripMate agent so its tool loop stops cleanly and uses fewer tokens; set as homework at 03:08:47.
- Revise the notebooks; the next assignment comes after the middleware class.
- No class the next day; use the time to revise.

## About the recording

- Break from 01:08:54 to 01:19:11.
- Open Q&A begins at 03:11:35 and runs to 05:08:23.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 10: LangChain Tools Deep Dive: CineBot Gets Hands](../classes/2026-07-26-langchain-tools-deep-dive-cinebot-gets-hands.md) · [All classes](../classes/README.md) · [Class 12: LangChain middleware: summarization, HITL, limits, fallback](../classes/2026-08-08-langchain-middleware-summarization-hitl-limits.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
