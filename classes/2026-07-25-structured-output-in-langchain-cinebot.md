# Class 9 · Sat 25 Jul 2026 · Structured Output in LangChain: CineBot

> A short revision, then a deep look at structured output, with a movie-booking bot as the running example, followed by a long open Q&A.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-25.vtt](../transcripts/2026-07-25.vtt) · **Recording:** 5 h 19 min · **Full notes:** [2026-07-25-langchain-structured-output-mastery.md](../notes/2026-07-25-langchain-structured-output-mastery.md) · **Earlier recap:** [2026-07-25-structured-output-mastery.md](../notes/recaps/2026-07-25-structured-output-mastery.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Revision_Parts_1-4 | [Colab](https://colab.research.google.com/drive/1v15iHbt8lsIRsPYw0UgSOCogaenBo4_W) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-revision-parts-1-4.ipynb) · [view on GitHub](../colab/2026-07-25-revision-parts-1-4.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-25-revision-parts-1-4.ipynb) |
| Colab notebook | Langchain_Continue (CineBot) | [Colab](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) · [view on GitHub](../colab/2026-07-25-langchain-continue-cinebot.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) |
| Code folder | `modules/03-langchain/2026-07-25-structured-output-and-tools/` | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Revision notebook for Parts 1-4 (`Revision_Parts_1-4.ipynb`) | [open](../modules/03-langchain/2026-07-18-model-layer/Notebook%20For%20Reference/Revision_Parts_1-4.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Notebook%20For%20Reference/Revision_Parts_1-4.ipynb) |
| Colab | CineBot Colab notebook (`Langchain_Structured_OUTPUT_COLAB.ipynb`) | [open](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Structured_OUTPUT_COLAB.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Structured_OUTPUT_COLAB.ipynb) |
| Doc | LangChain structured output docs | [docs.langchain.com](https://docs.langchain.com/oss/python/langchain/structured-output#error-handling-strategies) |  |
| Transcript | `2026-07-25.vtt` | [open](../transcripts/2026-07-25.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-25.vtt) |
| Notes | `2026-07-25-langchain-structured-output-mastery.md` | [open](../notes/2026-07-25-langchain-structured-output-mastery.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-25-langchain-structured-output-mastery.md) |

## What was taught

The class opened with a quick revision of the LangChain family, environment setup, models, messages and tool calling. Then it moved to CineBot, a movie ticket assistant, to show that free-text model replies have no fixed shape. The fix was a Pydantic schema with with_structured_output. The class then covered provider strategy versus tool strategy, why a bare model cannot loop over tools, multiple schemas with Union, and how ToolStrategy sends validation errors back to the model for a retry. Teaching ended at about 2h56m, and the rest was open Q&A on error handling, interviews, careers and project design.

## Main ideas

- Without a schema, the same extraction prompt returns differently shaped replies, so code cannot read them reliably.
- A Pydantic class passed to with_structured_output gives typed fields, defaults and Literal values you can use directly in code.
- Provider strategy uses the model's own structured-output feature and is the default when the model supports it; model.profile shows whether it does.
- Tool strategy fakes structured output through a synthetic tool call, so it also works for models without native support, at a small cost in speed.
- A raw model call returns either a tool-call suggestion or a structured reply, not a loop of both; an agent adds the loop.
- Union of several Pydantic schemas inside ToolStrategy lets one agent pick the right schema from the user's intent; provider strategy does not accept Union.
- With ToolStrategy, a schema validation error (for example ticket count above 10) is sent back to the model as a tool message and the model retries.
- handle_errors on ToolStrategy can be True (default), a custom string, an exception type or tuple, a custom function, or False, which lets the error stop your code.
- Limits such as a maximum of 10 tickets are business rules you must enforce in code, not something to trust the model to remember.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:08:56](../transcripts/2026-07-25.vtt#L329) | Revision: LangChain family | Quick recap of LangGraph, LangChain create_agent, deep agents and LangSmith, and the idea that an agent is a model calling tools in a loop. |
| [00:15:21](../transcripts/2026-07-25.vtt#L544) | Revision: env setup and models | Recap of .env keys, Colab secrets, init_chat_model, temperature, free and paid models, invoke, stream and batch. |
| [00:21:42](../transcripts/2026-07-25.vtt#L824) | Revision: messages and tool calls | Recap of the four message types, AI message anatomy, bind_tools, and that the model only suggests a tool call. |
| [00:32:50](../transcripts/2026-07-25.vtt#L1324) | CineBot project and setup | Introduces the movie booking assistant as the project for learning structured output, tools and agents, then sets the API key in Colab. |
| [00:40:36](../transcripts/2026-07-25.vtt#L1694) | Free-text problem demo | Three booking messages are sent with no schema and come back in three different shapes. |
| [00:46:45](../transcripts/2026-07-25.vtt#L2049) | BookingRequest with with_structured_output | A Pydantic schema with Literal action, defaults and ticket count gives the same typed object for every message. |
| [00:54:37](../transcripts/2026-07-25.vtt#L2479) | Docs: two strategies | Opens the LangChain structured output docs and introduces provider strategy and tool strategy with the interview framing. |
| [01:21:07](../transcripts/2026-07-25.vtt#L3669) | model.profile and gpt-3.5-turbo | Checks model.profile to see structured-output support and shows an older model that lacks it. |
| [01:28:43](../transcripts/2026-07-25.vtt#L4209) | ToolStrategy arguments | Walks through schema, tool_message_content and handle_errors, with a meeting-action example from the docs. |
| [01:39:35](../transcripts/2026-07-25.vtt#L4904) | Raw model versus agent | Binds a tool and a schema to a raw model, shows no tool is called, and explains that an agent adds the tool loop. |
| [01:49:06](../transcripts/2026-07-25.vtt#L5479) | Union of schemas | Builds NewBooking and CancelBooking, passes Union inside ToolStrategy, and shows cancel and book requests choosing the right schema. |
| [02:01:36](../transcripts/2026-07-25.vtt#L6244) | SeatBooking and prompt injection | A ticket count limit of 10 is tested with a 'book 15 tickets' message; the first attempt returns 15, then the error is fed back and the model returns 10. |
| [02:19:51](../transcripts/2026-07-25.vtt#L7459) | Why limits matter | Uses the BookMyShow and Amazon quantity examples to argue that business limits must be enforced in code. |
| [02:44:23](../transcripts/2026-07-25.vtt#L9069) | handle_errors options | Reads the docs on True, string, exception type, tuple, False and a custom function, and runs False, True and a custom string. |
| [02:56:53](../transcripts/2026-07-25.vtt#L9819) | Open Q&A begins | Class closes the teaching part and unmutes students one by one for doubts on errors, memory, tools, careers and recordings. |
| [04:03:56](../transcripts/2026-07-25.vtt#L14039) | Choosing a strategy per model | Shows a dictionary that maps each model to its own response format so the strategy follows the model chosen. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:05:41](../transcripts/2026-07-25.vtt#L224) | Revision notebook for Parts 1-4 | [`Revision_Parts_1-4.ipynb`](../modules/03-langchain/2026-07-18-model-layer/Notebook%20For%20Reference/Revision_Parts_1-4.ipynb) | Walked through as a recap of the LangChain family, setup, models, messages and prompt templates; the instructor says he shared it in the course notes. The filename match is from the link list, the file itself is not named aloud. |
| [00:32:50](../transcripts/2026-07-25.vtt#L1324) | CineBot Colab notebook | [`Langchain_Structured_OUTPUT_COLAB.ipynb`](../modules/03-langchain/2026-07-25-structured-output-and-tools/Langchain_Structured_OUTPUT_COLAB.ipynb) | Main notebook used for every demo in the class: setup, free text, BookingRequest, strategies, Union, SeatBooking and handle_errors. |
| [00:54:37](../transcripts/2026-07-25.vtt#L2479) | LangChain structured output docs | [docs.langchain.com](https://docs.langchain.com/oss/python/langchain/structured-output#error-handling-strategies) | Opened to read about provider strategy, tool strategy, Union, tool_message_content and handle_errors. The URL is from the student notes, which list it as shared in chat. |
| [00:43:39](../transcripts/2026-07-25.vtt#L1879) | CineBot concept diagram | not in the repo | A visual of the CineBot problem was shown on screen; the file is not named, so no path is given. |
| [01:07:02](../transcripts/2026-07-25.vtt#L3154) | Provider versus tool strategy flow diagram | not in the repo | A diagram of the choice between provider strategy and tool strategy was shown and explained; no file name is given. |
| [01:44:12](../transcripts/2026-07-25.vtt#L5184) | Raw model versus agent diagram | not in the repo | Diagram showing a raw model has no tool-loop awareness while create_agent does; no file name is given. |
| [02:19:51](../transcripts/2026-07-25.vtt#L7459) | BookMyShow and Amazon web pages | not in the repo | Browser network tools were used on a ticketing site, and a shopping site cart, to show a quantity limit and why code must enforce it. |
| [03:41:51](../transcripts/2026-07-25.vtt#L12524) | OpenRouter free models | not in the repo | Pointed to a student as the free way to get an API key, as covered in the previous class. |
| [00:13:42](../transcripts/2026-07-25.vtt#L499) | Course WhatsApp community | not in the repo | Mentioned as a place for course updates; no link is spelled out. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:08:26](../transcripts/2026-07-25.vtt#L314) | [Revision_Parts_1-4](https://colab.research.google.com/drive/1v15iHbt8lsIRsPYw0UgSOCogaenBo4_W) | [`2026-07-25-revision-parts-1-4.ipynb`](../colab/2026-07-25-revision-parts-1-4.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-revision-parts-1-4.ipynb) | Revision at the start of class. |
|  | [Langchain_Continue (CineBot)](https://colab.research.google.com/drive/1BfYVnjabM0BYL0Wr6zqabdFCn6-Waz-T) | [`2026-07-25-langchain-continue-cinebot.ipynb`](../colab/2026-07-25-langchain-continue-cinebot.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-25-langchain-continue-cinebot.ipynb) |  |

## Code folders

- [`modules/03-langchain/2026-07-25-structured-output-and-tools`](../modules/03-langchain/2026-07-25-structured-output-and-tools)

## Questions from class

- [00:50:00](../transcripts/2026-07-25.vtt#L2224) **What if the customer does not give a name?** The field has a default, so it comes back empty instead of failing.
- [01:58:30](../transcripts/2026-07-25.vtt#L6034) **Why is Union placed inside ToolStrategy?** Only tool strategy accepts several schemas; provider strategy takes a single schema, as the docs show.
- [02:35:15](../transcripts/2026-07-25.vtt#L8514) **If tool strategy seems better, why is provider strategy the default?** Provider strategy is simpler and faster for demos; tool strategy needs more depth and is slower.
- [03:00:54](../transcripts/2026-07-25.vtt#L10099) **What does handle_errors do when it is True, a string, or False?** True sends the real validation error back to the model, a string sends your own message, and False lets the exception stop the code so you handle it.
- [03:07:12](../transcripts/2026-07-25.vtt#L10524) **Can tool strategy be used even when the model supports provider strategy?** Yes, it can always be used and gives more control, such as retries and custom errors, though the API call is the same.
- [03:24:23](../transcripts/2026-07-25.vtt#L11459) **When the count is 15 and the limit is 10, will the model pick any value from 1 to 10?** It tends to pick the limit, 10. If you want the user asked again, add another schema or prompt for that.
- [03:30:02](../transcripts/2026-07-25.vtt#L11774) **Can one schema have several different handle_errors messages?** Not directly by default; a custom error handler function can cover different error types.
- [03:18:53](../transcripts/2026-07-25.vtt#L11194) **In a bank agent, how are login and choosing one of many accounts handled?** Treat auth like an API call; either ask the user through human-in-the-loop or use headless tools that run at the user side.
- [03:21:36](../transcripts/2026-07-25.vtt#L11324) **Should chat memory be kept in RAM or a database?** It depends on the use case; memory and checkpointing will be covered later in the course.
- [04:11:54](../transcripts/2026-07-25.vtt#L14454) **How many retries does ToolStrategy make?** The instructor saw no retry-count parameter in the docs and said a custom error handler could count retries.
- [04:25:31](../transcripts/2026-07-25.vtt#L15254) **Why does bind_tools not call the function?** A model only tells you which tool to call; a single model call cannot execute it, but an agent can.
- [04:39:28](../transcripts/2026-07-25.vtt#L16119) **Can with_structured_output be chained before bind_tools?** No. It returns a runnable sequence that has no bind_tools, and the two are separate ideas anyway.
- [04:47:56](../transcripts/2026-07-25.vtt#L16704) **Is Colab enough for production work?** Colab is easier for learning; real applications should be built in VS Code.

## Assignments

- Revise the class using the notebooks the instructor said he would share the same evening.
- Read the LangChain structured output documentation, especially the error handling section.
- Fill in the feedback poll the instructor launched.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [01:28:43](../transcripts/2026-07-25.vtt#L4209) | tool_message_content example is 'Booking details captured successfully' on a BookingRequest. | The tool_message_content demo was the docs-style meeting action example ('action item captured and added to meeting notes'), not a booking message. |
| [01:03:56](../transcripts/2026-07-25.vtt#L2959) | Shows with_structured_output(BookingRequest, strategy=ToolStrategy(...)) as working code. | The instructor tried to pass a provider strategy to with_structured_output, found a plain schema is now the default provider strategy, and used ToolStrategy only inside create_agent response_format. |
| [01:41:12](../transcripts/2026-07-25.vtt#L5009) | Binding a tool and a schema in one invoke 'does not work'. | The call ran and returned a booking request; the tool simply was not called and no loop happened. The earlier recap describes this correctly. |
| [02:44:23](../transcripts/2026-07-25.vtt#L9069) | Error handling is shown only as automatic retry, with a brief mention elsewhere. | A full section on handle_errors was run live: False (code fails), True (default retry) and a custom string, plus the docs list of string, exception type, tuple and custom function. |
| [02:56:53](../transcripts/2026-07-25.vtt#L9819) | Q&A highlights are a short table of six items. | Q&A ran for about 2h20m. Topics missed by the notes include headless tools and auth for a bank agent, memory persistence, choosing a strategy per model with a dictionary, retry counts, guardrails, framework choice (ADK suggested), and office-laptop data safety. |
| [00:00:03](../transcripts/2026-07-25.vtt#L4) | Kimi K2 was flagged. | The instructor says Kimi was launched and asks about 'Kimi K3'; the audio is unclear, so the version is not certain. |
| [00:05:41](../transcripts/2026-07-25.vtt#L224) | Duration was about 4.5 hours. | The transcript runs to 05:19:16, about 5 hours 20 minutes, with teaching ending near 02:56. |
| [00:13:42](../transcripts/2026-07-25.vtt#L499) | Does not mention that a WhatsApp community was announced or that the Q&A would be recorded separately. | The instructor announces a WhatsApp community and says he will ask for the Q&A to be uploaded separately. |

## About the recording

- Speech-to-text is rough in places, with garbled names and some Hindi-English mixing (for example around 05:12:32 to 05:14:13), so some questions are only partly clear.
- A short power cut at about 01:10:14 stops screen sharing; a 5-minute break follows at 01:11:45 and class resumes at 01:18:03.
- Block at 03:09:01 contains a stray remark about pushing code to GitHub in the middle of an answer.
- Student names and a job-opening mention appear in the audio and were left out of this record.

---

← [Class 8: LangChain Models: Parameters and Message Types](../classes/2026-07-19-langchain-models-parameters-and-message-types.md) · [All classes](../classes/README.md) · [Class 10: LangChain Tools Deep Dive: CineBot Gets Hands](../classes/2026-07-26-langchain-tools-deep-dive-cinebot-gets-hands.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
