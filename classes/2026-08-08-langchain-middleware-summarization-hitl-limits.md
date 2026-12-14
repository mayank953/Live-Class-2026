# Class 12 · Sat 8 Aug 2026 · LangChain middleware: summarization, HITL, limits, fallback

> Why agents need middleware, then five built-in middlewares (summarization, human-in-the-loop, model call limit, tool call limit, model fallback) with live CineBot demos, followed by a long open Q&A.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-08-08.vtt](../transcripts/2026-08-08.vtt) · **Recording:** 5 h 05 min · **Full notes:** [2026-08-08-langchain-mastering-middleware.md](../notes/2026-08-08-langchain-mastering-middleware.md) · **Earlier recap:** [2026-08-08-mastering-middleware.md](../notes/recaps/2026-08-08-mastering-middleware.md)

## The class at a glance

```mermaid
flowchart LR
  A["Need more control"] --> B["Middleware hook points"]
  B --> C["Summarization"]
  C --> D["Human in the loop"]
  D --> E["Model and tool limits"]
  E --> F["Model fallback"]
  F --> G["PII and guardrails"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | MIddleware | [Colab](https://colab.research.google.com/drive/1Qt9uU2HhDvtFTWwbbFBYxK86jJypv1w_) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-08-middleware.ipynb) · [view on GitHub](../colab/2026-08-08-middleware.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-08-08-middleware.ipynb) |
| Code folder | `modules/03-langchain/2026-08-08-middleware/` | [open](../modules/03-langchain/2026-08-08-middleware) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/03-langchain/2026-08-01-agents-memory-middleware/` | [open](../modules/03-langchain/2026-08-01-agents-memory-middleware) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Diagram | Agent middleware architecture whiteboard (`Agent-Middleware-Architecture.excalidraw`) | [open](../modules/03-langchain/2026-08-01-agents-memory-middleware/Agent-Middleware-Architecture.excalidraw) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-01-agents-memory-middleware/Agent-Middleware-Architecture.excalidraw) |
| Slides | Previous class presentation (TripMate) (`Langchain-2-Updated.pdf`) | [open](../modules/03-langchain/2026-08-01-agents-memory-middleware/Langchain-2-Updated.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-01-agents-memory-middleware/Langchain-2-Updated.pdf) |
| Colab | Class Colab notebook (`Middleware.ipynb`) | [open](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) |
| Site | LangChain middleware docs | [docs.langchain.com](https://docs.langchain.com) |  |
| Site | LangGraph persistence docs | [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/overview) |  |
| Transcript | `2026-08-08.vtt` | [open](../transcripts/2026-08-08.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-08.vtt) |
| Notes | `2026-08-08-langchain-mastering-middleware.md` | [open](../notes/2026-08-08-langchain-mastering-middleware.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-08-langchain-mastering-middleware.md) |

## What was taught

The class opened with why developers need more control over an agent and where middleware hooks in (before and after the agent, the model and a tool). It then went through the built-in middlewares as concepts using the LangChain docs: summarization, human-in-the-loop (HITL), model call limit, tool call limit, model fallback and PII detection (redact, mask, custom regex types). After a break, the CineBot tools were defined in a Colab notebook and summarization, HITL (approve and reject, with get_state and Command resume), model call limit (run limit and thread limit) and model fallback were run live. Tool call limit and PII detection were explained with the docs and code. The last two hours were open questions on memory, LangGraph, guardrails, limits in production, RAG and deployment.

## Main ideas

- Middleware does not add new abilities to an agent; it gives the developer code-level control at fixed points: before and after the agent, the model and a tool.
- Prompt instructions such as 'do not call a tool more than twice' are not reliable; limits enforced in code are.
- Summarization middleware needs a model, a trigger (tokens, messages or context fraction) and a keep setting, and summarizing can lose some information.
- Human-in-the-loop pauses an agent before a tool call so a person can approve, edit, reject or respond; it needs a checkpointer such as InMemorySaver and the same thread_id to resume.
- A run limit counts model calls inside one invoke; a thread limit counts them across all invokes with the same thread_id (the chapati-per-meal versus per-day analogy).
- Model fallback only fires when the primary model fails (wrong name, expired key, outage); it is not routing by cost or speed, and it belongs in every production agent.
- PII can be redacted or masked before it reaches the model; country-specific IDs need custom regex detectors.
- A guardrail is the goal and middleware is one way to implement it; HITL and PII are both guardrails.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:17:02](../transcripts/2026-08-08.vtt#L184) | Why middleware | Recapped agents, models and tools so far, and explained why more control is needed over what an agent does. |
| [00:26:17](../transcripts/2026-08-08.vtt#L556) | Hook points and ADK callbacks | Covered before and after agent, model and tool as the hook points; Google ADK calls the same idea a callback. |
| [00:35:50](../transcripts/2026-08-08.vtt#L876) | Diagram and the TripMate gap | Showed a middleware diagram with a parliament-review analogy, and used TripMate to show an agent with no control over a save-trip tool. |
| [00:44:11](../transcripts/2026-08-08.vtt#L1172) | Summarization middleware idea | Showed where the middleware list goes in create_agent and imported SummarizationMiddleware with a model, trigger and keep. |
| [00:49:01](../transcripts/2026-08-08.vtt#L1380) | Claude Code /compact and options | Used Claude Code context usage and /compact as a real example of summarization, then walked through the trigger, keep, token and prompt options in the docs. |
| [00:56:45](../transcripts/2026-08-08.vtt#L1740) | Human-in-the-loop concept | Introduced HITL with the intern analogy and the docs use cases such as database writes and payments. |
| [01:01:23](../transcripts/2026-08-08.vtt#L1968) | First HITL demo (send email) | Ran an agent with read and send email tools; the send call is interrupted and the interrupt output was read. |
| [01:19:00](../transcripts/2026-08-08.vtt#L2764) | The four decisions and config | Covered approve, edit, reject and respond, the interrupt_on mapping, and Command(resume) for resolving an interrupt in code or UI. |
| [01:28:25](../transcripts/2026-08-08.vtt#L3196) | Model call limit and tool call limit ideas | Explained why to cap model calls and tool calls, why limits belong in code, and how to pick numbers from domain knowledge. |
| [01:55:19](../transcripts/2026-08-08.vtt#L3980) | Model fallback and PII concepts | Explained fallback on primary failure, then PII with redact, mask and custom regex types, and guardrail versus middleware. |
| [02:11:01](../transcripts/2026-08-08.vtt#L4744) | CineBot tools and summarization demo | Imported everything, defined the dummy CineBot tools, then ran summarization with a small token trigger that keeps the last 3 messages. |
| [02:27:56](../transcripts/2026-08-08.vtt#L5548) | HITL live demo on cancel_booking | Interrupted cancel_booking, read get_state, resumed with Command, then used a helper function that asks for approve or reject with input(). |
| [02:52:26](../transcripts/2026-08-08.vtt#L6768) | Model call limit demo | Explained invoke versus thread, then ran run_limit and thread_limit with one thread_id until the limit message appeared. |
| [03:06:20](../transcripts/2026-08-08.vtt#L7520) | Model fallback demo | Used an invalid primary model name to trigger fallback to gpt-5-mini, and explained why fallback matters during provider outages. |
| [03:10:57](../transcripts/2026-08-08.vtt#L7772) | Tool call limit code and wrap-up | Explained global and per-tool limits in code, then asked students to revise and fill in the feedback forms. |
| [03:17:09](../transcripts/2026-08-08.vtt#L8028) | Open Q&A | Student questions on memory, thread limits, LangChain versus LangGraph, guardrails, observability, production limits, RAG and deployment, until the close. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:17:02](../transcripts/2026-08-08.vtt#L184) | Agent middleware architecture whiteboard | [`Agent-Middleware-Architecture.excalidraw`](../modules/03-langchain/2026-08-01-agents-memory-middleware/Agent-Middleware-Architecture.excalidraw) | A whiteboard opened for the middleware explanation; the diagram with yellow before/after boxes was enlarged at 00:35:50. |
| [00:21:40](../transcripts/2026-08-08.vtt#L356) | LangChain middleware docs | [docs.langchain.com](https://docs.langchain.com) | Docs pages for built-in middleware (summarization, HITL, limits, fallback, PII) were walked through. |
| [00:32:43](../transcripts/2026-08-08.vtt#L788) | Previous class presentation (TripMate) | [`Langchain-2-Updated.pdf`](../modules/03-langchain/2026-08-01-agents-memory-middleware/Langchain-2-Updated.pdf) | A presentation from the last class, shown to revise TripMate. |
| [00:38:57](../transcripts/2026-08-08.vtt#L1016) | Class Colab notebook | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | The Colab link was shared in chat and the live code was written there; the saved notebook also holds the follow-on cells from the next class. |
| [00:49:01](../transcripts/2026-08-08.vtt#L1380) | Claude Code /compact | Live demo in class | Showed context usage and the /compact command as a real-world example of summarization. |
| [01:01:23](../transcripts/2026-08-08.vtt#L1968) | HITL send-email demo cells | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Builds the read and send email agent with HumanInTheLoopMiddleware and prints the interrupt. |
| [02:11:01](../transcripts/2026-08-08.vtt#L4744) | CineBot tools and imports | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Imports all middlewares and defines the dummy CineBot tools (showtimes, booking, cancel, order status, refund policy, seat lookup). |
| [02:15:40](../transcripts/2026-08-08.vtt#L4956) | Summarization agent cells | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Runs SummarizationMiddleware with a low token trigger and keep=3 messages and prints the generated summary message. |
| [02:27:56](../transcripts/2026-08-08.vtt#L5548) | HITL guarded agent cells | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Runs cancel_booking with interrupt_on, get_state, Command(resume) approve and a run_interactive_hitl_demo helper. |
| [02:52:26](../transcripts/2026-08-08.vtt#L6768) | Model call limit agent cells | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Runs ModelCallLimitMiddleware with thread_limit=5, run_limit changed from 1 to 2 and exit_behavior end. |
| [03:06:20](../transcripts/2026-08-08.vtt#L7520) | Model fallback agent cells | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Runs ModelFallbackMiddleware with an invalid primary model name and gpt-5-mini as fallback. |
| [03:09:24](../transcripts/2026-08-08.vtt#L7672) | Claude status page | Shown on screen in class | Shown to make the point that provider outages are common, so fallback is needed. |
| [03:36:51](../transcripts/2026-08-08.vtt#L8996) | LangGraph persistence docs | [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/overview) | Opened to explain checkpointers, stores and interrupts as the reason to move to LangGraph for deeper control. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:39:19](../transcripts/2026-08-08.vtt#L1032) | [MIddleware](https://colab.research.google.com/drive/1Qt9uU2HhDvtFTWwbbFBYxK86jJypv1w_) | [`2026-08-08-middleware.ipynb`](../colab/2026-08-08-middleware.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-08-middleware.ipynb) |  |

## Code folders

- [`modules/03-langchain/2026-08-08-middleware`](../modules/03-langchain/2026-08-08-middleware)
- [`modules/03-langchain/2026-08-01-agents-memory-middleware`](../modules/03-langchain/2026-08-01-agents-memory-middleware)

## Questions from class

- [00:27:47](../transcripts/2026-08-08.vtt#L616) **How is middleware different from human-in-the-loop, and is caching middleware?** Middleware is the way to implement things like HITL; caching is a different concept; memory can be controlled the same way because it behaves like a tool.
- [01:22:01](../transcripts/2026-08-08.vtt#L2920) **Can more allowed decisions than approve, edit, reject and respond be added?** Not directly; something like two levels of approval needs a custom middleware.
- [01:26:51](../transcripts/2026-08-08.vtt#L3128) **Is a support chatbot handing over to a human agent human-in-the-loop?** No, that is a transfer where the agent leaves; HITL keeps the agent in the flow and asks a person to approve or change an action such as a refund.
- [01:36:12](../transcripts/2026-08-08.vtt#L3560) **How do you decide the limit numbers?** From domain knowledge of the task, for example a few searches or a handful of email fetches; raise it if the use case needs more.
- [03:18:40](../transcripts/2026-08-08.vtt#L8084) **Does summarization depend on InMemorySaver?** No. Summarization works on the context and its trigger; InMemorySaver is a separate feature that keeps messages across invokes.
- [03:30:23](../transcripts/2026-08-08.vtt#L8664) **Does the summarization model use its own context and cost tokens?** Yes, it is a separate call to the model you name, so it is billed.
- [03:35:27](../transcripts/2026-08-08.vtt#L8952) **When should I use LangGraph instead of LangChain with middleware?** LangChain is enough for simple agents; LangGraph gives deeper control over state, persistence and interrupts, and LangChain is built on it.
- [03:43:14](../transcripts/2026-08-08.vtt#L9280) **Can the summarization token limit adapt to each use case automatically?** No. LangChain does not decide it; you can pass a function that returns the number from state, and the default maximum summary size is 4000 tokens.
- [04:03:32](../transcripts/2026-08-08.vtt#L10200) **Who decides when a middleware is called?** The developer. Built-in ones have a fixed place (HITL runs before a tool call); custom middleware chooses the hook.
- [04:07:57](../transcripts/2026-08-08.vtt#L10452) **How is PII handled in a guardrail versus middleware?** PII is one kind of guardrail, and middleware is one way to implement a guardrail.
- [04:20:39](../transcripts/2026-08-08.vtt#L11144) **Does the thread limit reset on a new thread ID, and how does this relate to short and long-term memory?** Yes, a new thread_id is a new chat. The checkpointer holds short-term chat history; facts stored elsewhere and reused across chats are long-term memory.
- [04:41:12](../transcripts/2026-08-08.vtt#L12116) **Should limits be used in production?** Yes, with higher numbers than the demo; unlimited calls risk cost, loops and abuse. The middleware itself adds little delay unless it calls a model.

## Assignments

- Revise the earlier classes, especially thread_id and InMemorySaver.
- Fill in the feedback forms shared in class.
- A new assignment and the solution to the previous one follow the next day.

## About the recording

- Teaching starts at 00:17:02 in the recording.
- Break from 01:37:46 to 01:49:03.
- Open Q&A begins at 03:17:09.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 11: Agents, dynamic tool gating, memory and TripMate](../classes/2026-08-01-agents-dynamic-tool-gating-memory-and-tripmate.md) · [All classes](../classes/README.md) · [Class 13: LangChain middleware: guardrails, PII, tool resilience](../classes/2026-08-09-langchain-middleware-guardrails-pii-tool.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
