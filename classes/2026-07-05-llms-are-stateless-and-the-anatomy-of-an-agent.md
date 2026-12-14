# Class 4 · Sun 5 Jul 2026 · LLMs are stateless, and the anatomy of an agent

> The class showed, with chat tools, API calls and a no-code workflow, that an LLM remembers nothing and that an agent is just a brain plus memory plus tools.

**Module:** [Agents in pure Python](../modules/02-agents-in-pure-python) · **Transcript:** [2026-07-05.vtt](../transcripts/2026-07-05.vtt) · **Recording:** 4 h 46 min · **Full notes:** [2026-07-05-anatomy-of-an-agent.md](../notes/2026-07-05-anatomy-of-an-agent.md) · **Earlier recap:** [2026-07-05-anatomy-of-an-agent.md](../notes/recaps/2026-07-05-anatomy-of-an-agent.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Pydantic From Scratch | [Colab](https://colab.research.google.com/drive/1PRIm_0GhH7mZemvBpiApX53CX9Ezi5Wi) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-04-pydantic-from-scratch.ipynb) · [view on GitHub](../colab/2026-07-04-pydantic-from-scratch.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-04-pydantic-from-scratch.ipynb) |
| Code folder | `modules/02-agents-in-pure-python/project-0/` | [open](../modules/02-agents-in-pure-python/project-0) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Repo | Course GitHub repo, new Project 0 code (`README.md`) | [open](../modules/02-agents-in-pure-python/project-0/README.md) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/README.md) |
| Site | Pydantic revision site | [pydantic-with-mayank.netlify.app](https://pydantic-with-mayank.netlify.app/) |  |
| Site | AI terms site | [ai-terms-with-mayank.netlify.app](https://ai-terms-with-mayank.netlify.app/) |  |
| Tool | OpenAI tokenizer | [platform.openai.com](https://platform.openai.com/tokenizer) |  |
| Site | Context window toy tool | [context-with-mayank.netlify.app](https://context-with-mayank.netlify.app/) |  |
| Transcript | `2026-07-05.vtt` | [open](../transcripts/2026-07-05.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-05.vtt) |
| Notes | `2026-07-05-anatomy-of-an-agent.md` | [open](../notes/2026-07-05-anatomy-of-an-agent.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-05-anatomy-of-an-agent.md) |

## What was taught

The class opened with a quick Pydantic recap and then covered the AI terms: next-token prediction, tokens and pricing, vectors and embeddings, context window and parameters. The core lesson was that every LLM call is stateless: the whole chat history is resent each time, shown in Claude, ChatGPT, a 40-token context toy tool, OpenRouter and a direct OpenAI API call in Colab. After a break, web apps (a controlled buffet) were compared with APIs (pay per token). The last teaching block defined an agent as brain plus memory plus tools and demonstrated it step by step in a visual workflow tool (n8n), with no framework code. About an hour and three quarters of open Q&A followed.

## Main ideas

- An LLM predicts the next token, so it is weak at exact calculation and needs tools for that.
- Tokens are the unit of billing, and output tokens cost more than input tokens.
- Embeddings turn words into numbers so related words sit close together; this is separate from LLMs.
- LLM and API calls are stateless: the app must resend the full history, so long chats get slower, costlier and start to forget.
- A context window is a hard limit; the oldest messages fall out when it is full.
- ChatGPT and Claude web apps are agents with memory built in; via the API you must build that memory yourself.
- An agent is an orchestrator that joins a brain (LLM), memory (chat history) and tools; only the brain makes decisions.
- A weak model or missing tools caps what an agent can do, like an intern with no laptop.
- Frameworks such as LangChain only wrap this same flow, which is why it was taught first without code.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:03:26](../transcripts/2026-07-05.vtt#L124) | Pydantic recap | Quick revision of Pydantic: BaseModel, field constraints, validators, nested models, with the class links reopened. |
| [00:14:45](../transcripts/2026-07-05.vtt#L599) | Next-token prediction and the tokenizer | An LLM only predicts the next token; the OpenAI tokenizer shows a sentence split into five tokens. |
| [00:19:31](../transcripts/2026-07-05.vtt#L869) | Token pricing | Per-million input and output prices are compared and output is explained as costlier. |
| [00:25:36](../transcripts/2026-07-05.vtt#L1219) | Vectors and embeddings | Words become numbers placed on a graph; closer words mean closer meaning, and this is not an AI-only idea. |
| [00:40:57](../transcripts/2026-07-05.vtt#L1989) | Stateless calls: the 3-message quiz | A live ChatGPT chat is used to prove that the second prompt sends three messages, using a Google search analogy. |
| [00:53:38](../transcripts/2026-07-05.vtt#L2784) | Claude system prompt and token growth | A single hi in Claude costs about 35K tokens, and usage grows as the chat grows. |
| [01:01:29](../transcripts/2026-07-05.vtt#L3249) | 40-token context window demo | A small custom tool with a tiny window shows old messages greying out and being forgotten. |
| [01:09:11](../transcripts/2026-07-05.vtt#L3664) | Parameters | Parameters are explained as trained internal values, using neural network and Google analogies. |
| [01:17:00](../transcripts/2026-07-05.vtt#L4099) | Web versus API | The web app is a controlled buffet; the API is pay per token. |
| [01:23:14](../transcripts/2026-07-05.vtt#L4534) | OpenRouter API call in Colab | A key is created and a free model is called from the Colab, then the token breakdown is read in the dashboard. |
| [01:47:50](../transcripts/2026-07-05.vtt#L5384) | OpenAI platform and system message | OpenAI API models and prices are shown, then a system message and how history is resent on each call. |
| [02:06:14](../transcripts/2026-07-05.vtt#L6554) | Direct OpenAI call that forgets | Code is generated and run in Colab; the follow-up question fails because the API has no memory. |
| [02:12:25](../transcripts/2026-07-05.vtt#L6934) | What an agent is | An agent is brain plus memory plus tools, with the intern analogy; weak brains or missing tools limit it. |
| [02:24:42](../transcripts/2026-07-05.vtt#L7669) | Agent anatomy in n8n | Brain only, then memory, then calculator and web search tools are added to show one brain call versus several. |
| [02:55:29](../transcripts/2026-07-05.vtt#L9779) | Frameworks do the same thing | LangChain docs are shown to link models, tools and memory to what was just built; next class starts coding. |
| [02:58:37](../transcripts/2026-07-05.vtt#L9929) | Open Q&A starts | Students are called in turn; questions run to the end of the recording. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:26](../transcripts/2026-07-05.vtt#L124) | Pydantic revision site | [pydantic-with-mayank.netlify.app](https://pydantic-with-mayank.netlify.app/) | Reopened for the recap; the instructor says all links are on the Class 3 and 4 page. |
| [00:06:36](../transcripts/2026-07-05.vtt#L239) | AI terms site | [ai-terms-with-mayank.netlify.app](https://ai-terms-with-mayank.netlify.app/) | Terms (LLM, token, vector, context window, parameters) were taught from it. |
| [00:16:18](../transcripts/2026-07-05.vtt#L669) | OpenAI tokenizer | [platform.openai.com](https://platform.openai.com/tokenizer) | Showed a sentence split into five tokens. |
| [00:33:17](../transcripts/2026-07-05.vtt#L1604) | Embedding projector | not in the repo | Shown to display word vectors with related words close together; the URL is not given in class. |
| [00:53:38](../transcripts/2026-07-05.vtt#L2784) | Claude web app with a usage extension | not in the repo | Used to show token counts and messages left rising with chat length. |
| [01:01:29](../transcripts/2026-07-05.vtt#L3249) | Context window toy tool | [context-with-mayank.netlify.app](https://context-with-mayank.netlify.app/) | Set to 40 tokens to show old messages falling out of context; link matched from the section links. |
| [01:23:14](../transcripts/2026-07-05.vtt#L4534) | Class Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/1PRIm_0GhH7mZemvBpiApX53CX9Ezi5Wi) | Reused from the day before to call OpenRouter, then the OpenAI API, with generated code. |
| [01:23:14](../transcripts/2026-07-05.vtt#L4534) | OpenRouter | not in the repo | Created a key and called a free model; the dashboard showed 342 tokens and zero spend. |
| [01:44:49](../transcripts/2026-07-05.vtt#L5214) | Course GitHub repo, new Project 0 code | [`README.md`](../modules/02-agents-in-pure-python/project-0/README.md) | Said to be pushed before the break and left as self-study; no file was opened or run, and the exact folder is inferred. |
| [01:47:50](../transcripts/2026-07-05.vtt#L5384) | OpenAI API platform | not in the repo | Showed models, per-token prices, the chat playground with a system message, and the usage page (45 input, 82 output tokens). |
| [02:24:42](../transcripts/2026-07-05.vtt#L7669) | n8n workflow (instructor's own instance) | not in the repo | Visual demo of an agent with Claude as brain, simple memory, calculator and Tavily web search; stated as illustration only. |
| [02:55:29](../transcripts/2026-07-05.vtt#L9779) | LangChain documentation | not in the repo | Shown to match models, tools, memory and system prompt to the anatomy just taught. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:05:49](../transcripts/2026-07-05.vtt#L214) | [Pydantic From Scratch](https://colab.research.google.com/drive/1PRIm_0GhH7mZemvBpiApX53CX9Ezi5Wi) | [`2026-07-04-pydantic-from-scratch.ipynb`](../colab/2026-07-04-pydantic-from-scratch.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-04-pydantic-from-scratch.ipynb) | Continued from 4 Jul. |

## Code folders

- [`modules/02-agents-in-pure-python/project-0`](../modules/02-agents-in-pure-python/project-0)

## Questions from class

- [03:00:59](../transcripts/2026-07-05.vtt#L10084) **Is the Claude session limit the same as the context?** No. The session or 5-hour quota is Claude's usage cap; context is the history of one chat, and every new chat starts a fresh context.
- [03:09:17](../transcripts/2026-07-05.vtt#L10634) **Web calls keep state with cookies, so are LLM calls really stateless?** Apply statelessness to the API only. The web app stores chats in a database and resends them, which is the agent part.
- [03:15:17](../transcripts/2026-07-05.vtt#L11059) **Who drives the flow, the brain or the agent?** The agent orchestrates and saves memory; the brain only decides whether to call a tool.
- [03:20:56](../transcripts/2026-07-05.vtt#L11344) **How can token growth in a long chat be controlled?** Summarise or compact the history, start fresh chats often, and edit an earlier prompt instead of adding a correction.
- [03:26:32](../transcripts/2026-07-05.vtt#L11699) **How do you estimate cost for a client solution?** Cost depends only on tokens, so multiply the maximum tokens per request by the request count, then refine with monitoring.
- [03:35:53](../transcripts/2026-07-05.vtt#L12194) **LangChain create-agent code shows no memory; is memory part of an agent?** Every agent has memory, it is just set up separately; frameworks start next week.
- [03:37:11](../transcripts/2026-07-05.vtt#L12294) **Can an agent use several LLMs?** Yes, you can give any number of models, including a fallback model, but you define the logic.
- [03:50:02](../transcripts/2026-07-05.vtt#L13184) **Does branching a ChatGPT chat shrink the context?** Likely it summarises the earlier chat, which frees context window; the instructor said he would have to check.
- [04:05:39](../transcripts/2026-07-05.vtt#L14054) **Why did the model forget the name after the model switch in the workflow?** The simple memory was set to send only the last five messages, so the earliest one was dropped.
- [04:24:18](../transcripts/2026-07-05.vtt#L15394) **Can an LLM do 2 plus 2 itself, or does it need a calculator?** It only predicts patterns, so it is unreliable at maths; tools exist for this.
- [04:30:25](../transcripts/2026-07-05.vtt#L15794) **How do you judge an agent's performance?** Judge it like an intern on its output and tool use; monitoring tools show cost and speed, and an LLM can act as judge, taught later.

## Assignments

- Go through the pushed code and the class links on the Class 3 and 4 page; the instructor said no other homework was set.
- Be ready for the next weekend, which starts coding agents in Python and then LangChain.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [00:25:36](../transcripts/2026-07-05.vtt#L1219) | The Class 3 recap lists AI vocabulary (LLM, tokens, vector embeddings, context window, parameters) as already done. | Those terms were taught or revised in this class for the first 1 h 15 min; context window and parameters were taught here in full. |
| [02:06:14](../transcripts/2026-07-05.vtt#L6554) | No mention of a direct OpenAI API call from the Colab. | A generated Colab call to the OpenAI API ran, then a follow-up 'who am I' failed, and the usage page showed 45 input and 82 output tokens. |
| [01:47:50](../transcripts/2026-07-05.vtt#L5384) | Web versus API is shown only through OpenRouter. | The OpenAI platform, its model list and prices, and the system message (poetry instruction) were also shown. |
| [03:37:11](../transcripts/2026-07-05.vtt#L12294) | Q&A is a short table of seven items. | Q&A ran about 1 h 45 min and also covered fallback models, cost estimation, branching, LLM as judge, skills.md, and Copilot as an agent. |
| [01:44:49](../transcripts/2026-07-05.vtt#L5214) | The earlier recap says the code is Project 0 files _01 to _04 and quotes their contents as taught. | No Project 0 file is opened or run; the instructor only says code was pushed before the break and is for self-study. The demos were in Colab and n8n. |
| [02:24:42](../transcripts/2026-07-05.vtt#L7669) | The agent demo is a generic 'visual workflow tool'. | It is n8n on the instructor's own instance, with Claude as brain, simple memory, a calculator and Tavily search. |

## About the recording

- Gap in the transcript between 01:27:46 and 01:38:37 (break); no teaching lost.
- Speech-to-text noise throughout, including garbled sentences and some Hindi lines.
- Recording ends at 04:46:16 with the instructor's closing remarks; no cut-off.

---

← [Class 3: Pydantic Deep Dive and five AI terms](../classes/2026-07-04-pydantic-deep-dive-and-five-ai-terms.md) · [All classes](../classes/README.md) · [Class 5: Calling models, structured output and tool schemas in Python](../classes/2026-07-11-calling-models-structured-output-and-tool.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
