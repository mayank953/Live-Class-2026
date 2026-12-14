# Class 11 · Sat 1 Aug 2026 · Agents, dynamic tool gating, memory and TripMate

> A revision of structured output and tools, then dynamic tool loading with middleware, headless tools, the agentic loop, real tools and checkpointer memory.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-08-01.vtt](../transcripts/2026-08-01.vtt) · **Recording:** 5 h 08 min · **Full notes:** [2026-08-01-langchain-agents-memory-middleware.md](../notes/2026-08-01-langchain-agents-memory-middleware.md) · **Earlier recap:** [2026-08-01-agents-middleware-memory.md](../notes/recaps/2026-08-01-agents-middleware-memory.md)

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
| Transcript | `2026-08-01.vtt` | [open](../transcripts/2026-08-01.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-01.vtt) |
| Notes | `2026-08-01-langchain-agents-memory-middleware.md` | [open](../notes/2026-08-01-langchain-agents-memory-middleware.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-01-langchain-agents-memory-middleware.md) |

## What was taught

The class opened with a quick revision of structured output and tools from the student reference notebook. It then posed the VIP-versus-standard tool problem and solved it with dynamic tool loading using a wrap_model_call middleware, including a live bug that was fixed after the break by adding a custom state field. Headless tools and the agentic loop (agent = model + harness) followed. In the second half the instructor built real tools for a TripMate project (Open-Meteo weather, Tavily search, SQLite save/get trip), showed that an agent forgets a name, and fixed it with InMemorySaver and a thread_id. He then added an InMemoryStore for preferences and a context schema for premium gating. The full TripMate run failed and was left as homework. About two hours of open Q&A closed the session.

## Main ideas

- Every earlier topic (models, messages, structured output, tools) is a part of an agent; an agent is a model plus a harness.
- A model only says which tool to call; the framework runs it and the result goes back to the model, not to the user.
- Do not give every user every tool: dynamic tool loading filters the tool list at run time, based on state, permissions or flags.
- Plain Python if/else cannot see agent state or store, so the filtering is done in middleware such as wrap_model_call.
- Any extra field a middleware reads, such as is_vip_member, must be declared in a custom state schema or it always reads as false.
- Headless tools are defined on the server but run on the user's device (location, clipboard, payment).
- An agent forgets between invoke calls; a checkpointer (InMemorySaver) plus a thread_id in the config gives short-term memory per conversation.
- Use a memory saver for one chat's history, a memory store for user preferences across chats, a cache for repeated requests, and a database for application data.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:01:32](../transcripts/2026-08-01.vtt#L64) | Shared prep material | Reminds the class of the reference notebook, assignment and interview questions; solutions will be shared later. |
| [00:04:35](../transcripts/2026-08-01.vtt#L204) | Revision: structured output | Quick walk through the student reference notebook: with_structured_output, provider vs tool strategy, Union schemas and error handling. |
| [00:15:43](../transcripts/2026-08-01.vtt#L674) | Revision: tools and tool runtime | Recaps tool calling, prebuilt tools, reserved names config and runtime, ToolRuntime with state and store, and return_direct. |
| [00:25:01](../transcripts/2026-08-01.vtt#L1114) | Why not every tool for every user | Shows ChatGPT connectors as collections of tools and poses the VIP vs standard booking problem. |
| [00:31:13](../transcripts/2026-08-01.vtt#L1459) | Dynamic tool loading | Reads the docs on filtering pre-registered tools by state, permission or feature flag, and introduces middleware as cuts into the agent loop. |
| [00:43:48](../transcripts/2026-08-01.vtt#L2154) | VIP gating middleware code | Explains the wrap_model_call middleware that removes the VIP tool when is_vip_member is false and answers why plain if/else will not work. |
| [00:59:29](../transcripts/2026-08-01.vtt#L2799) | Live demo of gated agent | Runs the ungated agent (VIP tool is called) and then the gated one; passing is_vip_member=True does not work yet. |
| [01:19:11](../transcripts/2026-08-01.vtt#L3249) | Bug fixed: custom state schema | After the break, explains the flag was not tracked and adds it to a state schema; the VIP tool now appears only for VIP users. |
| [01:25:19](../transcripts/2026-08-01.vtt#L3574) | Headless tools | Explains tools that run on the user's browser or app (location, clipboard, payment) and reads the docs definition. |
| [01:32:56](../transcripts/2026-08-01.vtt#L4069) | Agentic loop and agent = model + harness | Restates the loop, stop reasons, max turns, and that tool output goes back to the model. |
| [01:47:01](../transcripts/2026-08-01.vtt#L4899) | Real tools: weather, search, SQLite | Builds a real Open-Meteo weather tool, a Tavily search tool, and a SQLite trips table with save and get tools for TripMate. |
| [02:08:33](../transcripts/2026-08-01.vtt#L6234) | Agent forgets: InMemorySaver and thread_id | Shows the agent cannot recall a name, then adds InMemorySaver and a config with thread_id, and shows a new thread forgets. |
| [02:31:52](../transcripts/2026-08-01.vtt#L7544) | TripMate agent with multi-schema output | Builds the TripMate agent with new, modify and cancel trip schemas and tests a Bali trip request. |
| [02:41:00](../transcripts/2026-08-01.vtt#L8124) | InMemoryStore and context schema | Adds a store for preferences, a premium concierge tool gated by middleware, and a TravelerContext passed as context. |
| [03:02:38](../transcripts/2026-08-01.vtt#L9399) | Full TripMate run fails | Runs the complete agent; it loops and burns tokens, so fixing it becomes homework. |
| [03:11:35](../transcripts/2026-08-01.vtt#L9804) | Open Q&A | About two hours of student questions on thread_id, memory choices, caching, wrapped middleware, tool counts, tier switching and learning approach, ending at 05:08:23. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:01:32](../transcripts/2026-08-01.vtt#L64) | Student reference notebook (structured output and tools) | [`Student_Reference_Structured_Output_and_Tools.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20&%20Questions/Student_Reference_Structured_Output_and_Tools.ipynb) | Scrolled through for the first 20 minutes as a revision of structured output and tools. |
| [00:01:32](../transcripts/2026-08-01.vtt#L64) | Assignment and interview questions shared earlier | [`LangChain_Interview_Questions_Researched.md.pdf`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Assignment%20&%20Questions/LangChain_Interview_Questions_Researched.md.pdf) | Mentioned as the three files shared before class; solutions to be shared later. |
| [00:25:01](../transcripts/2026-08-01.vtt#L1114) | ChatGPT connectors page | not in the repo | Shown logged in and logged out to illustrate tools per user plan; the instructor also asks who won the FIFA World Cup. |
| [00:35:57](../transcripts/2026-08-01.vtt#L1714) | LangChain docs: dynamic tools and middleware overview | not in the repo | Read the state-based and store-based tool filtering examples and the middleware loop diagram; no URL was spoken. |
| [00:46:48](../transcripts/2026-08-01.vtt#L2334) | Class notebook with CineBot gating and TripMate | [`Langchain_Till_Agents.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Till_Agents.ipynb) | Best match in the repo for the code written live (gated agent, TripMate, InMemorySaver, TravelerContext); the transcript only says the code was pushed at the end. |
| [01:28:22](../transcripts/2026-08-01.vtt#L3794) | LangChain docs: headless tools | not in the repo | Reads the definition: name, description and schema on the server, implementation on the client. |
| [01:48:31](../transcripts/2026-08-01.vtt#L5009) | Open-Meteo geocoding and weather API | not in the repo | Free keyless API called with requests inside a real weather tool; tested with Tokyo, New Delhi and Bangalore. |
| [01:54:37](../transcripts/2026-08-01.vtt#L5419) | Tavily search (langchain-tavily) | not in the repo | Installed and wrapped as a search tool after fixing an API key error. |
| [02:04:00](../transcripts/2026-08-01.vtt#L5934) | SQLite database file for TripMate | not in the repo | A local .db file created in Colab, shown in the file panel, used by save-trip and get-trip tools. |
| [02:22:23](../transcripts/2026-08-01.vtt#L7004) | LangChain docs: Agents page (state and thread ID) | not in the repo | Reads that a new message plus a thread ID lets the agent persist and resume history. |
| [03:33:24](../transcripts/2026-08-01.vtt#L11069) | Course links page (centralized index) | not in the repo | Sent in chat to a new student as the one place for assignments, Colabs and the doubt bot. |
| [04:34:28](../transcripts/2026-08-01.vtt#L14809) | Claude app model switching | not in the repo | Used to show that changing model mid-chat is a software design choice, not an agent limit. |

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
- [03:14:09](../transcripts/2026-08-01.vtt#L9974) **Can we see what is stored in memory for a thread?** Yes through the checkpointer API, but this belongs to LangGraph and will be shown there.
- [03:17:37](../transcripts/2026-08-01.vtt#L10199) **What happens if a tool fails or times out; can an agent find tools at run time?** Recoverable failures are retried by the harness, fatal ones fail the run; tools arriving via MCP can be loaded at run time with middleware.
- [03:22:16](../transcripts/2026-08-01.vtt#L10504) **Can a model write the SQL query itself instead of a fixed query?** Yes, if it is given the table schema; a SQL agent will be shown later, and here the tool simply runs fixed SQL.
- [03:35:32](../transcripts/2026-08-01.vtt#L11209) **When to use memory store, in-memory saver, caching or a database?** Saver for one chat, store for preferences across chats, cache for repeated identical requests, database for everything the application needs; prompt caching is a separate model-side idea.
- [03:44:44](../transcripts/2026-08-01.vtt#L11799) **How do we improve performance and monitor an agent cheaply?** Find where time goes with tracing tools like LangSmith plus logs; there is no single cheapest answer, it depends on the depth of insight needed.
- [03:50:19](../transcripts/2026-08-01.vtt#L12104) **Why wrap model call instead of a normal function?** The wrapping marks the function as middleware so LangChain passes it the model request; a plain function or a tool decorator would get the wrong inputs.
- [04:05:02](../transcripts/2026-08-01.vtt#L12899) **How is the tool runtime state different from the store?** State lives only for one invoke and is lost after; the saver keeps history per thread and the store keeps preferences across chats.
- [04:26:25](../transcripts/2026-08-01.vtt#L14274) **Is it fine to register 10,000 tools and filter them by user?** No, more than about 7 to 10 tools per agent is poor design; split into several agents with relevant tools.
- [04:28:17](../transcripts/2026-08-01.vtt#L14379) **If a user upgrades mid-chat, does a new agent take over?** No, the tier is sent at run time and the same agent filters tools; passing earlier messages to a different model is a software task.
- [04:39:25](../transcripts/2026-08-01.vtt#L15139) **How is the memory saver different from appending to a messages list?** Each invoke starts clean; the saver restores earlier history for the same thread ID.

## Assignments

- Fix the failing full TripMate run (it loops and burns tokens); the instructor called it homework at 03:08:47.
- Revise the notebooks; the instructor said the next assignment will come after the middleware class.
- No class the next day; use the time to revise.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:11:35](../transcripts/2026-08-01.vtt#L9804) | Duration about 4.5 hours. | The recording runs to 05:08:23; about the last two hours (from 03:11:35) is student Q&A and advice. |
| [02:33:24](../transcripts/2026-08-01.vtt#L7639) | TripMate section lists weather, search and SQLite tools only. | After the memory demo the instructor also built the TripMate agent with new, modify and cancel trip schemas, an InMemoryStore for preferences, a premium concierge tool and a TravelerContext context schema (02:41:00 to 02:58:00). |
| [03:02:38](../transcripts/2026-08-01.vtt#L9399) | TripMate ends with four working real tools. | The complete TripMate agent was run live, looped and consumed tokens, and was left as homework (03:08:47). |
| [02:23:55](../transcripts/2026-08-01.vtt#L7074) | Checkpointer example uses thread_id mayank-session-1 and an agent_with_memory variable. | The agent is called a stateful CineBot and the thread ID is typed as a plain session name; the exact string is illustrative. |
| [00:35:57](../transcripts/2026-08-01.vtt#L1714) | Middleware code is shown as a function that edits request.tools directly. | The code is the LangChain docs wrap_model_call pattern (state-based and store-based examples), then a VIP middleware that overrides the tool list on the model request. |
| [03:42:05](../transcripts/2026-08-01.vtt#L11614) | Memory vs caching Q&A covers saver, store, caching and database only. | The answer also explains prompt caching as a separate model-side idea, and a further question separates store from database (03:40:14). |
| [04:26:25](../transcripts/2026-08-01.vtt#L14274) | Q&A table has no entries on tool count, tier switching, learning approach or monitoring. | Those questions were asked and answered between 03:44:44 and 04:39:25; they are missing from the notes. |
| [00:04:35](../transcripts/2026-08-01.vtt#L204) | Class goes straight to agents and the VIP problem. | The first 25 minutes are a revision of structured output, tools and tool runtime from the student reference notebook. |
| [00:25:01](../transcripts/2026-08-01.vtt#L1114) | Logged into a free-tier account to show missing connectors. | He logs out to show the free plan, and later uses ChatGPT while logged out; the FIFA example is incidental, not a planned demo. |
| [01:19:11](../transcripts/2026-08-01.vtt#L3249) | Recap file (earlier summary) says this class covered HumanInTheLoopMiddleware, SummarizationMiddleware, six CineBot tools and the Excalidraw whiteboard drawn live. | None of these appear; the instructor says middleware in depth starts next class (04:11:15). Those items come from the 8 Aug class or the later notebook. |

## About the recording

- Speech recognition garbles many names and code terms (for example 'RAP model call' for wrap_model_call, 'Langgraph' spellings), so code details are inferred from context.
- Break from 01:08:54 to 01:19:11; the instructor also has construction noise and a bad connection around 02:47:12.
- The long Q&A section has several unrelated career questions and a student speaking too softly to follow (around 04:20:07).
- Notes and recap both say the class had 4.5 hours; the transcript reaches 05:08:23 and ends with a clean sign-off.

---

← [Class 10: LangChain Tools Deep Dive: CineBot Gets Hands](../classes/2026-07-26-langchain-tools-deep-dive-cinebot-gets-hands.md) · [All classes](../classes/README.md) · [Class 12: LangChain middleware: summarization, HITL, limits, fallback](../classes/2026-08-08-langchain-middleware-summarization-hitl-limits.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
