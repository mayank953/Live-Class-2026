# Class 13 · Sun 9 Aug 2026 · LangChain middleware: guardrails, PII, tool resilience

> The last group of built-in LangChain middlewares: tool call limits, PII guardrails, to-do list, tool selector, tool error, tool retry and tool emulator.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-08-09.vtt](../transcripts/2026-08-09.vtt) · **Recording:** 3 h 39 min · **Full notes:** [2026-08-09-langchain-middlware-tools.md](../notes/2026-08-09-langchain-middlware-tools.md) · **Earlier recap:** [2026-08-09-guardrails-todo-lists-tool-resilience.md](../notes/recaps/2026-08-09-guardrails-todo-lists-tool-resilience.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | MIddleware | [Colab](https://colab.research.google.com/drive/1Qt9uU2HhDvtFTWwbbFBYxK86jJypv1w_) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-08-middleware.ipynb) · [view on GitHub](../colab/2026-08-08-middleware.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-08-08-middleware.ipynb) |
| Code folder | `modules/03-langchain/2026-08-08-middleware/` | [open](../modules/03-langchain/2026-08-08-middleware) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | MIddleware notebook (9th August cells) (`Middleware.ipynb`) | [open](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) |
| Transcript | `2026-08-09.vtt` | [open](../transcripts/2026-08-09.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-09.vtt) |
| Notes | `2026-08-09-langchain-middlware-tools.md` | [open](../notes/2026-08-09-langchain-middlware-tools.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-09-langchain-middlware-tools.md) |

## What was taught

The class finished Tool Call Limit (run limit versus thread limit, global versus per-tool) using the CineBot agent in the MIddleware notebook. It then explained guardrails as a concept and showed PIIMiddleware with redact, mask and hash, plus a custom regex detector for booking codes. After a break it covered TodoListMiddleware, LLMToolSelectorMiddleware (proved with a custom show_tools middleware), ToolErrorMiddleware, ToolRetryMiddleware with exponential backoff, and LLMToolEmulator. It ended with a short mention of shell and file tools (Deep Agents), the plan for the next class, and a long live doubt session.

## Main ideas

- Run limit counts tool calls in one invoke; thread limit counts them across the whole conversation and needs a checkpointer. The tighter limit wins.
- A guardrail is any way to control agent behaviour. Middleware is one way to build guardrails, not the only way; a good system prompt is another.
- PIIMiddleware strips sensitive data before it reaches the model. Strategies are block, redact, mask and hash, and you can add your own detector with a regex or a function.
- TodoListMiddleware gives the agent a structured, updatable plan object, which a plain system prompt does not reliably produce.
- LLMToolSelectorMiddleware picks tools from the content of the query. Dynamic tool loading picks tools from known state such as user tier. Use plain code when state is known.
- ToolErrorMiddleware turns a tool exception into a tool message so the agent does not crash. It does not retry.
- ToolRetryMiddleware retries a failed tool with exponential backoff. max_retries=3 means 1 call plus 3 retries, and the model can still ask for another round, which gave 8 calls in the demo.
- LLMToolEmulator replaces real tool results with model-written ones. It is for testing, not for production.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:05:07](../transcripts/2026-08-09.vtt#L204) | Middleware in real industries | Examples: fraud checks in fintech, PII rules under HIPAA, human approval in support, audit logging in dev tools. |
| [00:12:56](../transcripts/2026-08-09.vtt#L559) | Run limit vs thread limit | Explained with a live Claude search example and the chapati-per-meal and per-day analogy. |
| [00:19:07](../transcripts/2026-08-09.vtt#L914) | ToolCallLimitMiddleware demo | Global run limit 8, plus cancel_booking with run limit 1 and thread limit 2; the third cancellation is blocked with an error tool message. |
| [00:31:32](../transcripts/2026-08-09.vtt#L1679) | What guardrails are | Mountain-road guardrail analogy, ChatGPT refusing unsafe questions, and middleware as one way to build them. |
| [00:39:20](../transcripts/2026-08-09.vtt#L2124) | PIIMiddleware demo | Email is redacted before reaching the model; the credit card was not masked and the reason was not settled in class. |
| [00:51:43](../transcripts/2026-08-09.vtt#L2774) | Custom PII detector and hash | Regex detector for BK plus four digits, strategy hash, then block, redact, mask and hash compared. |
| [01:01:04](../transcripts/2026-08-09.vtt#L3319) | To-do list middleware | Claude Cowork checklist shown first, then TodoListMiddleware planning a movie night and updating task status. |
| [01:13:24](../transcripts/2026-08-09.vtt#L3999) | LLM tool selector idea | Why not send all tools every call; compared with dynamic tool loading by user tier. |
| [01:36:58](../transcripts/2026-08-09.vtt#L4664) | Tool selector demo | max_tools=2 with always_include check_showtimes; docs and API reference read for options and default prompt. |
| [01:46:18](../transcripts/2026-08-09.vtt#L5149) | Custom show_tools middleware | A wrap-model-call middleware prints which tools are really sent to the model for each query. |
| [02:00:18](../transcripts/2026-08-09.vtt#L6024) | Tool error middleware | Upgrade to a newer langchain version needed for the import; on_error turns a ValueError for a bad seat number into a tool message. |
| [02:30:14](../transcripts/2026-08-09.vtt#L7704) | Tool retry middleware | Always-failing flaky tool; max_retries, backoff_factor, initial_delay, jitter and on_failure read from the docs. |
| [02:41:18](../transcripts/2026-08-09.vtt#L8319) | Why 8 calls, not 4 | The middleware made 4 calls, then the model asked for the tool again and got 4 more. |
| [02:58:20](../transcripts/2026-08-09.vtt#L9414) | LLM tool emulator | Emulated tools return model-made results for testing; default model needed an Anthropic key and was changed. |
| [03:06:04](../transcripts/2026-08-09.vtt#L9839) | Shell tools and next class plan | Shell and file tools belong to Deep Agents; next is custom middleware then MCP; assignment on middleware promised. |
| [03:11:32](../transcripts/2026-08-09.vtt#L10174) | Live doubt session | Questions on tool limits with the selector, to-do control, guardrail design, hashing, many tools and retries. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:06:39](../transcripts/2026-08-09.vtt#L279) | MIddleware notebook (9th August cells) | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Class code continues from a markdown cell titled 9th August; the CineBot tools are redefined first. |
| [00:19:07](../transcripts/2026-08-09.vtt#L914) | Tool-limited CineBot agent | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | ToolCallLimitMiddleware with a global limit and a cancel_booking limit, run three times in one thread. |
| [00:25:26](../transcripts/2026-08-09.vtt#L1309) | LangChain built-in middleware docs | not in the repo | Docs page read for tool call limit, PII, to-do list, tool selector, tool error and retry options; the page address was not spoken. |
| [00:34:44](../transcripts/2026-08-09.vtt#L1864) | ChatGPT | not in the repo | Shown refusing unsafe questions as an example of guardrails. |
| [00:43:55](../transcripts/2026-08-09.vtt#L2354) | LangChain PIIMiddleware API reference | not in the repo | Checked PII types, strategies and the Luhn check for card numbers. |
| [00:53:17](../transcripts/2026-08-09.vtt#L2864) | Custom booking-code PII agent | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | detect_booking_code with PIIMiddleware and the hash strategy; first run missed because the code was typed with a wrong prefix. |
| [01:01:04](../transcripts/2026-08-09.vtt#L3319) | Claude Cowork | not in the repo | Live task showing a progress checklist, to motivate TodoListMiddleware. |
| [01:05:41](../transcripts/2026-08-09.vtt#L3534) | To-do list agent | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Agent with TodoListMiddleware planning a movie night; printed with rich print. |
| [01:36:58](../transcripts/2026-08-09.vtt#L4664) | Tool selector agent | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | LLMToolSelectorMiddleware with max_tools and always_include, tested on refund and cancel queries. |
| [01:40:07](../transcripts/2026-08-09.vtt#L4814) | LangChain API reference (tool selector source) | not in the repo | Opened the API reference and source to find the built-in selector system prompt. |
| [01:46:18](../transcripts/2026-08-09.vtt#L5149) | show_tools custom middleware | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Prints the tools sent to the model on each call, in the notebook; exact cell not confirmed. |
| [02:03:29](../transcripts/2026-08-09.vtt#L6219) | pip upgrade of langchain | not in the repo | ToolErrorMiddleware import failed on version 1.3.13; upgraded to at least 1.3.14. |
| [02:19:22](../transcripts/2026-08-09.vtt#L7074) | lookup_seat_map error demo | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Run with and without ToolErrorMiddleware using on_seat_error. |
| [02:30:14](../transcripts/2026-08-09.vtt#L7704) | Flaky tool with ToolRetryMiddleware | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Always-failing tool to show 4 attempts per cycle and timing of retries. |
| [02:58:20](../transcripts/2026-08-09.vtt#L9414) | LLMToolEmulator agent | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Emulates get_weather and send_email tools for a leave-email request. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [01:00:35](../transcripts/2026-08-09.vtt#L3289) | [MIddleware](https://colab.research.google.com/drive/1Qt9uU2HhDvtFTWwbbFBYxK86jJypv1w_) | [`2026-08-08-middleware.ipynb`](../colab/2026-08-08-middleware.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-08-middleware.ipynb) | Continued from 8 Aug (the 9 Aug section). |

## Code folders

- [`modules/03-langchain/2026-08-08-middleware`](../modules/03-langchain/2026-08-08-middleware)

## Questions from class

- [00:23:54](../transcripts/2026-08-09.vtt#L1209) **Why does a tool call limit give a tool message and not an interrupt?** An interrupt asks for human input. A limit hit needs none, so it comes back as a tool message with error status.
- [00:31:32](../transcripts/2026-08-09.vtt#L1679) **What are the default thread and run limits?** Unlimited. Nothing is limited unless you set it.
- [00:57:54](../transcripts/2026-08-09.vtt#L3134) **How does the agent know which middleware to use, and can it still make a payment if card data is masked?** The developer decides, not the AI. A masked or hashed card cannot be used by the agent for payment; the real value must be fetched by code outside the model.
- [01:10:24](../transcripts/2026-08-09.vtt#L3824) **Can to-do tasks run in parallel?** Not in this example, because each step depends on the previous one, such as asking preferences before picking a show.
- [01:52:29](../transcripts/2026-08-09.vtt#L5519) **Why does the selector send only some tools and call the model twice?** It filters tools per model call. A cancel flow makes two model calls, and each call gets its own filtered tool list.
- [01:57:15](../transcripts/2026-08-09.vtt#L5809) **What if the selector picks the wrong tool?** Debug it: use a stronger model, a better system prompt, or better tool descriptions. A smaller model for selection is fine.
- [02:16:16](../transcripts/2026-08-09.vtt#L6919) **Can on_error take more than one function?** No, one function. Inside it you can check the tool name and the exception type.
- [02:27:09](../transcripts/2026-08-09.vtt#L7534) **Can the tool simply not raise errors instead of using middleware?** Only if you own the tool. Third-party tools cannot be changed, so handling errors in middleware is more general.
- [03:11:32](../transcripts/2026-08-09.vtt#L10174) **If the selector sends several tools but the run limit is 1, what happens?** The tool call limit middleware takes precedence, so only one tool call runs. The stricter limit wins.
- [03:15:56](../transcripts/2026-08-09.vtt#L10444) **Is LangChain open source?** Yes, it is MIT licensed. Some related products are paid.
- [03:16:12](../transcripts/2026-08-09.vtt#L10469) **When to use the LLM tool selector versus dynamic tool picking by state?** Use state-based picking when you know user tier or login. Use the selector when the choice depends on fuzzy message content.
- [03:18:21](../transcripts/2026-08-09.vtt#L10604) **Can the to-do list execution be controlled further?** Only the system prompt and tool description are exposed. No max-step setting exists.
- [03:21:16](../transcripts/2026-08-09.vtt#L10769) **Is there a Big O or execution-plan way to judge an agent flow?** No. Agents are judged with logs, observability and average response times. Middleware limits control calls and retries.
- [03:31:50](../transcripts/2026-08-09.vtt#L11429) **How are harmful questions like unsafe jumping handled by a guardrail?** Use a smaller model to flag problem requests, plus middleware and prompts. It is hard to cover every way around it.
- [03:33:06](../transcripts/2026-08-09.vtt#L11499) **If email is redacted, how can the tool still send the email?** Use hashing so the model sees a token and code outside the model maps it back to the real value.
- [03:34:00](../transcripts/2026-08-09.vtt#L11549) **With 50 tools, does the selector model see all of them?** Yes, so use a cheap model for selection and keep the expensive model for the main work.
- [03:36:03](../transcripts/2026-08-09.vtt#L11639) **User asks to cancel three bookings but cancel_booking allows two per thread.** The third cancellation will not run.
- [03:38:11](../transcripts/2026-08-09.vtt#L11779) **Why were there 8 tool calls with retries set to 3?** 4 calls per round (1 plus 3 retries); the model asked again after seeing the error, giving a second round.

## Assignments

- An assignment on middleware was promised for the day, with the solution to the previous assignment.
- Revise the middleware code and notes before the next class.
- Code was to be uploaded to GitHub the same day.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:39:14](../transcripts/2026-08-09.vtt#L11869) | Duration is about 4.5 hours. | The recording runs 03:39:14 and ends with the instructor saying thanks and see you next class. |
| [00:43:55](../transcripts/2026-08-09.vtt#L2354) | Checking the docs live revealed that the card was not masked because of the Luhn check. | The instructor read that card numbers are validated with the Luhn algorithm but never confirmed this was the cause; he said he would check why it was not masked and did not return to it. |
| [02:03:29](../transcripts/2026-08-09.vtt#L6219) | No mention of a version problem with ToolErrorMiddleware. | The import failed on langchain 1.3.13; the instructor upgraded to at least 1.3.14 and re-ran the earlier cells. |
| [03:06:04](../transcripts/2026-08-09.vtt#L9839) | A short demo showed an agent running a real mkdir command on request. | The mkdir demo was run in Claude (the product) to show shell access, not in the class LangChain agent; shell and file tools were deferred to Deep Agents. |
| [03:11:32](../transcripts/2026-08-09.vtt#L10174) | Q&A highlights cover mostly tool error vs retry and always_include. | The 25-minute doubt session also covered MIT license, interview prep (DSA), Big O versus observability, guardrails for harmful questions, 50-tool selection, and why the selector can still call a second tool. |

## About the recording

- Speech-to-text is rough in places: LangChain terms and some words are garbled (for example 'cartrails' for guardrails, 'Kart' for guard).
- Recording stops at 03:39:14; notes claim about 4.5 hours, so either the notes are padded or the recording is incomplete.
- Short audio dropouts around 02:10:00 to 02:11:40; instructor switched connection.

---

← [Class 12: LangChain middleware: summarization, HITL, limits, fallback](../classes/2026-08-08-langchain-middleware-summarization-hitl-limits.md) · [All classes](../classes/README.md) · [Class 14: Shell Tool Middleware and Custom Middleware Hooks](../classes/2026-08-16-shell-tool-middleware-and-custom-middleware.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
