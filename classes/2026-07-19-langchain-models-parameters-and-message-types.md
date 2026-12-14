# Class 8 · Sun 19 Jul 2026 · LangChain Models: Parameters and Message Types

> A revision of the LangChain family and model setup, then model parameters and the system, human and AI message types.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-19.vtt](../transcripts/2026-07-19.vtt) · **Recording:** 0 h 42 min · **Full notes:** [2026-07-19-langchain-inside-the-model.md](../notes/2026-07-19-langchain-inside-the-model.md) · **Earlier recap:** [2026-07-19-inside-the-model.md](../notes/recaps/2026-07-19-inside-the-model.md)

> **About this recording:** The transcript for this class covers the first 42 minutes; the rest of the topics are listed from the class notes.

## The class at a glance

```mermaid
flowchart LR
  A["Revise Lang family"] --> B["Model setup"]
  B --> C["OpenRouter and Groq"]
  C --> D["Model parameters"]
  D --> E["System human AI messages"]
  E --> F["Few shot prompting"]
  F --> G["Response metadata"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langchain Collab | [Colab](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-18-langchain-collab.ipynb) · [view on GitHub](../colab/2026-07-18-langchain-collab.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-18-langchain-collab.ipynb) |
| Code folder | `modules/03-langchain/2026-07-18-model-layer/` | [open](../modules/03-langchain/2026-07-18-model-layer) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Doc | LangChain docs for chat model parameters | [docs.langchain.com](https://docs.langchain.com) |  |
| Transcript | `2026-07-19.vtt` | [open](../transcripts/2026-07-19.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-19.vtt) |
| Notes | `2026-07-19-langchain-inside-the-model.md` | [open](../notes/2026-07-19-langchain-inside-the-model.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-19-langchain-inside-the-model.md) |

## What was taught

The class opened with file and diagram sharing, then a revision of the LangChain family (LangGraph, LangChain, Deep Agents, LangSmith) and the idea that an agent is a model plus a harness. The instructor set up an API key in the Colab notebook and re-ran the OpenRouter example, then revisited free and paid models, OpenRouter limits and Groq. The class then walked through the basic model parameters (model, api_key, temperature, max_tokens, timeout, max_retries) and the three message types, with a few-shot prompting story, dictionary-style messages and a look at the hidden system message in the Claude app. It ended this part by starting on the metadata of a model response.

## Main ideas

- An agent is a model plus a harness; the Claude web app is an agent because it adds memory and tools around the model.
- The v1.0 LangChain release is the focus of the course, taught in depth rather than through quick-start tutorials.
- init_chat_model needs only the model name; api_key is optional because LangChain reads the standard environment variable for the provider.
- max_tokens caps output length and is the usual fix for OpenRouter output-limit errors; max_retries defaults to 6.
- Free OpenRouter models are limited (20 requests per minute, 50 per day) and trade quality for cost.
- Chat input is made of system, human and AI messages; the system message is set by the developer and sets behaviour.
- Adding example human and AI turns before the real question (few-shot prompting) can work better than a very long system message.
- Messages can be passed as message classes or as role dictionaries; both work the same, and the instructor prefers classes.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | Start and file sharing | Confirmed that the notebook is on GitHub and the Colab is shared with students. |
| [00:03:08](../transcripts/2026-07-19.vtt#L114) | Excalidraw diagrams shared | Screen sharing started and the Excalidraw diagram file (22 MB) was uploaded to Craft for students. |
| [00:08:01](../transcripts/2026-07-19.vtt#L379) | Revision of the LangChain family | Recapped LangGraph, LangChain, Deep Agents, LangSmith and the idea of an agent as model plus harness. |
| [00:09:37](../transcripts/2026-07-19.vtt#L454) | Is the Claude web app an agent? | Quiz question answered: it is an agent, because it has memory and tools; the course focus is LangChain v1.0. |
| [00:11:07](../transcripts/2026-07-19.vtt#L529) | Colab and API key setup | Opened the Colab, set up the OpenAI key and reminded students to protect their keys. |
| [00:15:58](../transcripts/2026-07-19.vtt#L714) | Why models are studied in depth | Explained that a developer must go beyond the quick start and understand every model feature. |
| [00:17:30](../transcripts/2026-07-19.vtt#L779) | Revision of model initialisation | Recapped init_chat_model versus the model class, and the OpenAI and OpenRouter integrations. |
| [00:19:01](../transcripts/2026-07-19.vtt#L854) | OpenRouter Hello World with a new key | Created a fresh OpenRouter key and got a reply from a free auto-routed model. |
| [00:20:37](../transcripts/2026-07-19.vtt#L939) | Free limits, open source, and Groq | Showed the OpenRouter free limits (20 per minute, 50 per day) and explained that Groq hosts open-source models. |
| [00:22:10](../transcripts/2026-07-19.vtt#L1019) | ChatGroq and model trade-offs | Introduced the langchain-groq package and the quality trade-off of free models, then began the parameters topic. |
| [00:23:44](../transcripts/2026-07-19.vtt#L1094) | Model parameters in the docs | Walked through the init_chat_model signature and the documentation for api_key, temperature, max_tokens, timeout and max_retries. |
| [00:26:49](../transcripts/2026-07-19.vtt#L1264) | AI message and its parts | Invoked the model and showed the returned AI message with text, content blocks, id and tool calls. |
| [00:28:26](../transcripts/2026-07-19.vtt#L1329) | System, human and AI messages | Used the ChatGPT interface to show the three message roles and imported the three message classes from langchain_core. |
| [00:31:35](../transcripts/2026-07-19.vtt#L1534) | Few-shot prompting story | Told how example user and AI turns improved a copilot chatbot, then built a message history as short-term memory. |
| [00:34:56](../transcripts/2026-07-19.vtt#L1709) | Messages as dictionaries and Q&A | Showed role dictionaries as an alternative to message classes and answered questions on system message length. |
| [00:39:30](../transcripts/2026-07-19.vtt#L1929) | System message in Claude | Showed that one word sent to Claude uses thousands of tokens because of the hidden system message, which users cannot change. |
| [00:41:04](../transcripts/2026-07-19.vtt#L2024) | Response metadata begins | Explained the importance of the system message, then introduced the metadata on the model response. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | Langchain notebook (IPYNB on GitHub) | Shown on screen in class | The class notebook, available on GitHub for students. |
| [00:00:01](../transcripts/2026-07-19.vtt#L4) | Live session Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) | Shared with students and used for the revision and the live runs. |
| [00:03:08](../transcripts/2026-07-19.vtt#L114) | Excalidraw diagram file | Whiteboard in class | A 22 MB Excalidraw file with the course diagrams, shared through Craft; the family diagram of foundation, structure and rooms was shown around 00:08:01. |
| [00:19:01](../transcripts/2026-07-19.vtt#L854) | OpenRouter | Tool used in class | A new key was used to call a free auto-routed model; the model list and rate limits were shown at 00:20:37. |
| [00:20:37](../transcripts/2026-07-19.vtt#L939) | Groq | Tool used in class | Models page and key creation shown to explain open-source models hosted by Groq. |
| [00:23:44](../transcripts/2026-07-19.vtt#L1094) | LangChain docs for chat model parameters | [docs.langchain.com](https://docs.langchain.com) | Parameter list (model, api_key, temperature, max_tokens, timeout, max_retries) walked through in the docs. |
| [00:28:26](../transcripts/2026-07-19.vtt#L1329) | ChatGPT web app | Tool used in class | Used to colour-map system, human and AI messages in a normal chat. |
| [00:39:30](../transcripts/2026-07-19.vtt#L1929) | Claude web app | Tool used in class | Used to show the token count of a simple greeting, which includes the hidden system message. |
| [00:41:04](../transcripts/2026-07-19.vtt#L2024) | Custom GPT with a fixed system message | Tool used in class | Mentioned as an example of a product whose system message users cannot change. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:00:54](../transcripts/2026-07-19.vtt#L39) | [Langchain Collab](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) | [`2026-07-18-langchain-collab.ipynb`](../colab/2026-07-18-langchain-collab.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-18-langchain-collab.ipynb) | Continued from 18 Jul. |

## Code folders

- [`modules/03-langchain/2026-07-18-model-layer`](../modules/03-langchain/2026-07-18-model-layer)

## Questions from class

- [00:30:01](../transcripts/2026-07-19.vtt#L1434) **Is the green section in a chat blank?** No, it holds internal instructions given to the model, as shown earlier in the Groq playground.
- [00:34:56](../transcripts/2026-07-19.vtt#L1709) **Can messages be passed as dictionaries instead of message classes?** Yes, with role system, user or assistant. It works the same as the classes.
- [00:36:26](../transcripts/2026-07-19.vtt#L1759) **Is there any advantage to using dictionaries over classes?** No functional advantage; the instructor prefers the class style.
- [00:36:26](../transcripts/2026-07-19.vtt#L1759) **Is a system message required, and is it the same as a skill?** A system message is normally used, and it is not the same as a skill.
- [00:34:56](../transcripts/2026-07-19.vtt#L1709) **How long or complex should a system message be?** It should be detailed and in depth.
- [00:37:59](../transcripts/2026-07-19.vtt#L1849) **How do you send a previous chat to the agent?** Create a memory and pass earlier messages as human and AI messages in the history.

## About the recording

- Teaching starts at 00:08:01 after file sharing.
- Open Q&A on messages runs from 00:34:56.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 7: LangChain family, harness idea, setup and models](../classes/2026-07-18-langchain-family-harness-idea-setup-and-models.md) · [All classes](../classes/README.md) · [Class 9: Structured Output in LangChain: CineBot](../classes/2026-07-25-structured-output-in-langchain-cinebot.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
