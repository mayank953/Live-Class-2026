# Class 8 · Sun 19 Jul 2026 · LangChain Models: Parameters and Message Types

> A revision of the LangChain family and model setup, then model parameters and the system, human and AI message types.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-19.vtt](../transcripts/2026-07-19.vtt) · **Recording:** 0 h 42 min · **Full notes:** [2026-07-19-langchain-inside-the-model.md](../notes/2026-07-19-langchain-inside-the-model.md) · **Earlier recap:** [2026-07-19-inside-the-model.md](../notes/recaps/2026-07-19-inside-the-model.md)

> **Note:** The transcript stops after 42 minutes, so most of this class is missing from it. Topics after 00:42 come from the notes and could not be checked.

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langchain Collab | [Colab](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-18-langchain-collab.ipynb) · [view on GitHub](../colab/2026-07-18-langchain-collab.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-18-langchain-collab.ipynb) |
| Code folder | `modules/03-langchain/2026-07-18-model-layer/` | [open](../modules/03-langchain/2026-07-18-model-layer) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Transcript | `2026-07-19.vtt` | [open](../transcripts/2026-07-19.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-19.vtt) |
| Notes | `2026-07-19-langchain-inside-the-model.md` | [open](../notes/2026-07-19-langchain-inside-the-model.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-19-langchain-inside-the-model.md) |

## What was taught

The class opened with file and diagram sharing, then a revision of the LangChain family (LangGraph, LangChain, Deep Agents, LangSmith) and the idea that an agent is a model plus a harness. The instructor recreated an API key in the Colab notebook and re-ran the OpenRouter example, then revisited free and paid models, OpenRouter limits and Groq. He then walked through the basic model parameters (model, api_key, temperature, max_tokens, timeout, max_retries) and the three message types, with a few-shot prompting story, dictionary-style messages and a system message demo in the Claude app. The transcript stops at 00:42:40, while the instructor is starting to explain the metadata on a model response.

## Main ideas

- An agent is a model plus a harness; the Claude web app is an agent because it adds memory and tools around the model.
- The v1.0 LangChain release is the focus of the course, and the instructor teaches it in depth rather than via quick-start tutorials.
- init_chat_model needs only the model name; api_key is optional because LangChain reads the standard environment variable for the provider.
- max_tokens caps output length and is the usual fix for OpenRouter output-limit errors; max_retries defaults to 6.
- Free OpenRouter models are limited (20 requests per minute, 50 per day) and free models trade quality for cost.
- Chat input is made of system, human and AI messages; the system message is set by the developer and sets behaviour.
- Adding example human and AI turns before the real question (few-shot prompting) can work better than a very long system message.
- Messages can be passed as message classes or as role dictionaries; both work the same, and the instructor prefers classes.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | Start and file sharing | Instructor confirms the notebook is on GitHub and the Colab is shared, and checks audio. |
| [00:03:08](../transcripts/2026-07-19.vtt#L114) | Excalidraw diagrams uploaded | Screen sharing starts and the heavy (22 MB) Excalidraw diagram file is uploaded to Craft for students. |
| [00:08:01](../transcripts/2026-07-19.vtt#L379) | Revision of the LangChain family | Recaps LangGraph, LangChain, Deep Agents, LangSmith and the idea of agent as model plus harness. |
| [00:09:37](../transcripts/2026-07-19.vtt#L454) | Is the Claude web app an agent? | Quiz question answered: it is an agent, because it has memory and tools; focus is on LangChain v1.0. |
| [00:11:07](../transcripts/2026-07-19.vtt#L529) | Colab and API key setup | Rejoins the Colab, starts re-creating the OpenAI key and reminds students to protect their keys. |
| [00:15:58](../transcripts/2026-07-19.vtt#L714) | Why models are studied in depth | Explains that a developer must go beyond the quick start and understand every model feature. |
| [00:17:30](../transcripts/2026-07-19.vtt#L779) | Revision of model initialisation | Recaps init_chat_model versus the model class, and the OpenAI and OpenRouter integrations. |
| [00:19:01](../transcripts/2026-07-19.vtt#L854) | OpenRouter Hello World with a new key | Creates a new OpenRouter key after the old one was disabled and gets a reply from a free auto-routed model. |
| [00:20:37](../transcripts/2026-07-19.vtt#L939) | Free limits, open source, and Groq | Shows OpenRouter free limits (20 per minute, 50 per day) and explains that Groq hosts open-source models. |
| [00:22:10](../transcripts/2026-07-19.vtt#L1019) | ChatGroq and model trade-offs | Mentions the langchain-groq package and the quality trade-off of free models, then starts the parameters topic. |
| [00:23:44](../transcripts/2026-07-19.vtt#L1094) | Model parameters in the docs | Reads the init_chat_model signature and the docs for api_key, temperature, max_tokens, timeout and max_retries. |
| [00:26:49](../transcripts/2026-07-19.vtt#L1264) | AI message and its parts | Invokes the model and shows the returned AI message with text, content blocks, id and tool calls. |
| [00:28:26](../transcripts/2026-07-19.vtt#L1329) | System, human and AI messages | Uses the ChatGPT interface to show the three message roles and imports the three message classes from langchain_core. |
| [00:31:35](../transcripts/2026-07-19.vtt#L1534) | Few-shot prompting story | Tells how example user and AI turns improved a copilot chatbot, then builds a message history as short-term memory. |
| [00:34:56](../transcripts/2026-07-19.vtt#L1709) | Messages as dictionaries and Q&A | Shows role dictionaries as an alternative to message classes and answers questions on system message length. |
| [00:39:30](../transcripts/2026-07-19.vtt#L1929) | System message demo in Claude | Shows that one word sent to Claude costs thousands of tokens because of the hidden system message, and that users cannot change it. |
| [00:41:04](../transcripts/2026-07-19.vtt#L2024) | Response metadata begins | Explains the importance of the system message, then starts reading the metadata on the model response; the transcript ends here. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | Langchain notebook (IPYNB on GitHub) | not in the repo | Instructor says the IPYNB is on GitHub; the exact file name is not stated, so no repo path is given. |
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | Live session Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) | Shared with students and used for the revision and the live runs (the link is from craft_links.md for this weekend). |
| [00:03:08](../transcripts/2026-07-19.vtt#L114) | Excalidraw diagram file | not in the repo | A 22 MB Excalidraw file with the course diagrams is uploaded to Craft; the family diagram of foundation, structure and rooms is shown around 00:08:01. |
| [00:19:01](../transcripts/2026-07-19.vtt#L854) | OpenRouter | not in the repo | New key created and used to call a free auto-routed model; the model list and rate limits are shown at 00:20:37. |
| [00:20:37](../transcripts/2026-07-19.vtt#L939) | Groq | not in the repo | Models page and key creation shown to explain open-source models hosted by Groq. |
| [00:23:44](../transcripts/2026-07-19.vtt#L1094) | LangChain docs for chat model parameters | not in the repo | Parameter list (model, api_key, temperature, max_tokens, timeout, max_retries) is read from the docs. |
| [00:28:26](../transcripts/2026-07-19.vtt#L1329) | ChatGPT web app | not in the repo | Used to colour-map system, human and AI messages in a normal chat. |
| [00:39:30](../transcripts/2026-07-19.vtt#L1929) | Claude web app | not in the repo | Used to show the token count of a simple greeting, which includes the hidden system message. |
| [00:41:04](../transcripts/2026-07-19.vtt#L2024) | Custom GPT with a fixed system message | not in the repo | Mentioned as an example of a product whose system message users cannot change; not opened on screen in this part. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:00:54](../transcripts/2026-07-19.vtt#L39) | [Langchain Collab](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) | [`2026-07-18-langchain-collab.ipynb`](../colab/2026-07-18-langchain-collab.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-18-langchain-collab.ipynb) | Continued from 18 Jul. |

## Code folders

- [`modules/03-langchain/2026-07-18-model-layer`](../modules/03-langchain/2026-07-18-model-layer)

## Questions from class

- [00:30:01](../transcripts/2026-07-19.vtt#L1434) **Is the green section in a chat blank?** No, it holds internal instructions given to the model; the instructor says he showed this in the Groq playground before.
- [00:34:56](../transcripts/2026-07-19.vtt#L1709) **Can messages be passed as dictionaries instead of message classes?** Yes, with role system, user or assistant. It works the same as the classes.
- [00:36:26](../transcripts/2026-07-19.vtt#L1759) **Is there any advantage to using dictionaries over classes?** No functional advantage; the instructor prefers the class style.
- [00:36:26](../transcripts/2026-07-19.vtt#L1759) **Is a system message required, and is it the same as a skill?** A system message is mostly required and it is not the same as a skill.
- [00:34:56](../transcripts/2026-07-19.vtt#L1709) **How long or complex should a system message be?** It should be detailed and in depth.
- [00:37:59](../transcripts/2026-07-19.vtt#L1849) **How do you send a previous chat to the agent?** Create a memory and pass earlier messages as human and AI messages in the history.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [00:42:40](../transcripts/2026-07-19.vtt#L2099) | The class ran about 4.5 hours and covered streaming, batching, tool binding, ToolMessage artifacts, prompt templates and structured output. | The supplied transcript ends at 00:42:40, so none of these topics can be confirmed from it. The notes are unverified for everything after the message-types section. |
| [00:22:10](../transcripts/2026-07-19.vtt#L1019) | The longer notes say OpenRouter free limits were hit live in a demo. | The instructor only showed and read the OpenRouter free limits (20 per minute, 50 per day); no live rate-limit error appears in this part. |
| [00:39:30](../transcripts/2026-07-19.vtt#L1929) | The notes mention a roughly 4169-token 'hi' as a live proof revisited. | Matches: a single word to Claude is shown as about 4169 tokens because of the system message. |
| [00:11:07](../transcripts/2026-07-19.vtt#L529) | The shorter recap opens with an API-key and .env safety lesson from the student notebook and a notebook named 02_03_environment_models_messages_student_notes. | In the transcript the instructor only recreates keys in Colab and warns students to protect them; the .env and .gitignore warning and the named student-notes notebook are not mentioned in this part. |
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | The notes list the Revision Notebook Parts 1-4 Colab as used in class. | No revision notebook is mentioned in this part; only the live Colab is used. |
| [00:03:08](../transcripts/2026-07-19.vtt#L114) | The notes do not mention the diagram sharing or the instructor's remarks on class pace. | A 22 MB Excalidraw upload to Craft takes several minutes, and at 00:41:04 the instructor says students need to revise earlier classes because the class is moving slowly. |

## About the recording

- The transcript looks truncated. It is only about 42 minutes (00:00:01 to 00:42:40) of a class the notes say ran 4 to 5 hours, and it ends mid-sentence ('With the').
- It covers only the opening: setup, revision of Class 7, OpenRouter and Groq recap, model parameters, and system, human and AI messages with few-shot prompting.
- Not in this transcript: streaming, batching, tool binding, ToolMessage and artifacts, local models, prompt templates and structured output. These topic names come from the unverified notes only.
- Speech-to-text errors are common: 'Lanchain', 'collab', 'EA message', 'Grok' for Groq, and 'hardness' for harness.

---

← [Class 7: LangChain family, harness idea, setup and models](../classes/2026-07-18-langchain-family-harness-idea-setup-and-models.md) · [All classes](../classes/README.md) · [Class 9: Structured Output in LangChain: CineBot](../classes/2026-07-25-structured-output-in-langchain-cinebot.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
