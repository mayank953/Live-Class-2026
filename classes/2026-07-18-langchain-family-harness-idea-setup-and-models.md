# Class 7 · Sat 18 Jul 2026 · LangChain family, harness idea, setup and models

> The first LangChain class: what the Lang family is, why a model needs a harness, project setup, and the model layer including OpenRouter.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-18.vtt](../transcripts/2026-07-18.vtt) · **Recording:** 5 h 19 min · **Full notes:** [2026-07-18-langchain-family-harness-engineering.md](../notes/2026-07-18-langchain-family-harness-engineering.md) · **Earlier recap:** [2026-07-18-langchain-family-harness-engineering.md](../notes/recaps/2026-07-18-langchain-family-harness-engineering.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langchain Collab | [Colab](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-18-langchain-collab.ipynb) · [view on GitHub](../colab/2026-07-18-langchain-collab.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-18-langchain-collab.ipynb) |
| Code folder | `modules/03-langchain/2026-07-18-model-layer/` | [open](../modules/03-langchain/2026-07-18-model-layer) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Diagram | Whiteboard diagrams (Lang family, journey, models) (`Langchain.pdf`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain.pdf) |
| Colab | Class Colab notebook (`Langchain - Colab.ipynb`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%202%20-%20Models/Langchain%20-%20Colab.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%202%20-%20Models/Langchain%20-%20Colab.ipynb) |
| Doc | Part 0 Common FAQs (`Common FAQs`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%20-%200%20Overview/Common%20FAQs) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%20-%200%20Overview/Common%20FAQs) |
| Code | commands.txt (uv setup) (`commands.txt`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%201%20%20-%20Environment%20Setup/commands.txt) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%201%20%20-%20Environment%20Setup/commands.txt) |
| Code | pyproject.toml (`pyproject.toml`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/pyproject.toml) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/pyproject.toml) |
| Code | .gitignore and .env.example (`.env.example`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/.env.example) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/.env.example) |
| Notebook | setup_check.ipynb (`setup_check.ipynb`) | [open](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%201%20%20-%20Environment%20Setup/setup_check.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%201%20%20-%20Environment%20Setup/setup_check.ipynb) |
| Transcript | `2026-07-18.vtt` | [open](../transcripts/2026-07-18.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-18.vtt) |
| Notes | `2026-07-18-langchain-family-harness-engineering.md` | [open](../notes/2026-07-18-langchain-family-harness-engineering.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-18-langchain-family-harness-engineering.md) |

## What was taught

The class opened with the aim of building a strong base in LangChain, then explained the four Lang products (LangGraph, LangChain, Deep Agents, LangSmith) and the idea that an agent is a model plus a harness. It walked through the LangChain timeline from October 2022 to Deep Agents in March 2026. After a break it set up a uv project with a .env file and ran a create_agent sanity check in VS Code and Colab. It then moved to the model layer: init_chat_model, system and human messages, the response object, and why LangChain beats calling each vendor SDK. A long section covered OpenRouter, free versus paid models and open versus closed source. About two hours of student questions followed.

## Main ideas

- An agent is a model plus a harness: the model is only an engine, and prompts, tools, memory and middleware make it useful.
- LangChain is built on LangGraph, and Deep Agents is built on LangChain; LangSmith is for observing agents, not building them.
- This course teaches LangChain v1 and later; older chain-based code now lives in langchain-classic and is legacy.
- Keep API keys in a .env file that .gitignore excludes, and commit only a .env.example; in Colab use the Secrets panel.
- LangChain reads standard key names such as OPENAI_API_KEY from the environment, so a wrongly named key fails with an auth error.
- init_chat_model lets you change provider by changing one string, instead of learning a different SDK call for each vendor.
- The model response holds more than text: content blocks, id, response metadata and usage metadata.
- Free and paid are different from open source and closed source; OpenRouter offers closed models, and free ones are limited to 50 requests a day and may use your data.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:17:00](../transcripts/2026-07-18.vtt#L360) | Aim: a strong base in LangChain | Explains why LangChain will be taught in depth over several classes, using the language-grammar analogy, and introduces teach-then-break pacing. |
| [00:24:45](../transcripts/2026-07-18.vtt#L656) | The four Lang offerings | Names LangChain, LangGraph, Deep Agents and LangSmith, notes LangFuse is a separate open-source product, and separates building tools from the observing tool. |
| [00:34:34](../transcripts/2026-07-18.vtt#L1000) | Agent = model + harness | Uses the engine and car analogy and the term harness engineering; lists system prompt, tools, middleware, guardrails and memory as the harness. |
| [00:43:47](../transcripts/2026-07-18.vtt#L1348) | LangChain timeline | Goes from the October 2022 launch through ReAct agents, LangGraph in Feb 2024, LangChain v1 in Oct 2025 and Deep Agents on 15 March 2026. |
| [00:53:19](../transcripts/2026-07-18.vtt#L1668) | Why start with LangChain | Compares Deep Agents to ordering food online, LangChain to a kitchen and LangGraph to buying the vegetables; order is LangChain, LangGraph, then Deep Agents. |
| [00:56:30](../transcripts/2026-07-18.vtt#L1800) | Notebooks, Colab and VS Code plan | Pastes the FAQ and reference notebooks into the repo, then says learning is done in Colab and projects in VS Code; students should not code along. |
| [01:10:21](../transcripts/2026-07-18.vtt#L2360) | Project setup with uv | Runs uv init for the langchain course folder, adds libraries, and shows pyproject.toml and the Colab pip install of the same packages. |
| [01:29:08](../transcripts/2026-07-18.vtt#L2720) | .env, .gitignore and key check | Creates .gitignore and .env.example, fixes the notebook kernel, runs load_dotenv and prints the first five characters of the key; repeats it with Colab Secrets. |
| [01:42:59](../transcripts/2026-07-18.vtt#L3252) | Sanity check, agent parts, key lookup | After a create_agent get_weather check on Colab and VS Code (01:36:51), reviews the agent parts in the docs, then swaps to a Claude model without an Anthropic key to show the authentication error and why key names matter. |
| [01:57:10](../transcripts/2026-07-18.vtt#L3748) | Calling a model with init_chat_model | Builds a chat model and calls invoke on a one-line prompt without any agent. |
| [02:01:58](../transcripts/2026-07-18.vtt#L3944) | System and human messages | Passes a SystemMessage and HumanMessage list, with a pirate system prompt, and shows the changed answer. |
| [02:18:43](../transcripts/2026-07-18.vtt#L4460) | Why LangChain over vendor SDKs | Shows Gemini-generated code where Anthropic, Gemini and OpenAI each use a different call, then shows the integrations page and ChatOpenAI and ChatAnthropic. |
| [02:26:23](../transcripts/2026-07-18.vtt#L4752) | What the response contains | Prints text, content blocks, id, tool calls, the full response and usage metadata. |
| [02:37:18](../transcripts/2026-07-18.vtt#L5188) | OpenRouter, free and paid models | Explains free versus paid, creates an OpenRouter key, calls an automatic model and a free Nemotron model through init_chat_model, and checks the activity log and the 50 requests per day limit. |
| [02:54:37](../transcripts/2026-07-18.vtt#L5932) | Free router, open and closed source | Uses the free models router, then explains closed versus open source with Ollama and DeepSeek as examples; ends teaching at 03:05:20 with temperature, max tokens and timeout left for next class. |
| [03:06:51](../transcripts/2026-07-18.vtt#L6484) | Student Q&A | About two hours of questions on data privacy, model routing, clouds, hardware, frameworks, versions, careers and recordings. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:20:10](../transcripts/2026-07-18.vtt#L488) | LangChain official site | not in the repo | Shown as the main site and docs source; the address was said as langchain.com. |
| [00:21:45](../transcripts/2026-07-18.vtt#L544) | LangChain company and documentation | not in the repo | Docs opened in light mode and used throughout; the company page was shown to explain the name. |
| [00:21:45](../transcripts/2026-07-18.vtt#L544) | Whiteboard diagrams (Lang family, journey, models) | [`Langchain.pdf`](../modules/03-langchain/2026-07-18-model-layer/Langchain.pdf) | Mentor showed his own diagrams and promised to share them after teaching; craft_links lists Langchain.pdf for this weekend, but the transcript does not name the file. |
| [00:23:15](../transcripts/2026-07-18.vtt#L596) | Class Colab notebook | [`Langchain - Colab.ipynb`](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%202%20-%20Models/Langchain%20-%20Colab.ipynb) | Mentor typed all class code here live; its cells match the class (setup, models, pirate messages, content blocks, OpenRouter, free router). The other file, Langchain (1).ipynb, has later topics such as streaming and tools. |
| [00:54:56](../transcripts/2026-07-18.vtt#L1736) | Part 0 Common FAQs | [`Common FAQs`](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%20-%200%20Overview/Common%20FAQs) | Pasted into the repo for students to read. |
| [00:56:30](../transcripts/2026-07-18.vtt#L1800) | Reference notebooks for the weekend | not in the repo | Mentor said he committed reference notebooks to GitHub; the transcript does not name the files, so no path is given. |
| [01:08:50](../transcripts/2026-07-18.vtt#L2292) | commands.txt (uv setup) | [`commands.txt`](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%201%20%20-%20Environment%20Setup/commands.txt) | Created to hold the uv init and uv add commands. |
| [01:11:53](../transcripts/2026-07-18.vtt#L2424) | pyproject.toml | [`pyproject.toml`](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/pyproject.toml) | Opened to show the added libraries and Python 3.13. |
| [01:29:08](../transcripts/2026-07-18.vtt#L2720) | .gitignore and .env.example | [`.env.example`](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/.env.example) | Created so the .env key file is never pushed; .gitignore is at the same folder. |
| [01:30:39](../transcripts/2026-07-18.vtt#L2776) | setup_check.ipynb | [`setup_check.ipynb`](../modules/03-langchain/2026-07-18-model-layer/Langchain%20Practical/langchain-course/Learning/Part%201%20%20-%20Environment%20Setup/setup_check.ipynb) | Ran load_dotenv and printed the first 5 key characters; kernel was switched to the project .venv. |
| [01:13:27](../transcripts/2026-07-18.vtt#L2472) | Colab Secrets panel | not in the repo | Shows adding OPENAI_API_KEY as a secret and reading it with userdata. |
| [02:21:46](../transcripts/2026-07-18.vtt#L4580) | LangChain integrations page | not in the repo | Lists providers; ChatOpenAI and ChatAnthropic pages shown. |
| [02:37:18](../transcripts/2026-07-18.vtt#L5188) | OpenRouter | not in the repo | Shown for model list, providers, prices, free models, key creation, activity logs and rate limits. |
| [02:56:08](../transcripts/2026-07-18.vtt#L6016) | Ollama model library | not in the repo | Shown briefly as the place to download open-source models. |
| [03:03:48](../transcripts/2026-07-18.vtt#L6336) | CrewAI LLM documentation | not in the repo | Shown to prove other frameworks use the same pick-any-model pattern. |
| [04:17:13](../transcripts/2026-07-18.vtt#L9884) | Mayank GPT (custom GPT) | not in the repo | Used live to answer hardware needs for a 120B open model. |
| [04:23:57](../transcripts/2026-07-18.vtt#L10304) | Course portal live sessions page | not in the repo | Shows where past recordings are, under live sessions, scrolling down. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:23:15](../transcripts/2026-07-18.vtt#L596) | [Langchain Collab](https://colab.research.google.com/drive/16yT0w6ha6eWK2dOHsOrj7qW8oZiIvGxc) | [`2026-07-18-langchain-collab.ipynb`](../colab/2026-07-18-langchain-collab.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-18-langchain-collab.ipynb) |  |

## Code folders

- [`modules/03-langchain/2026-07-18-model-layer`](../modules/03-langchain/2026-07-18-model-layer)

## Questions from class

- [00:40:43](../transcripts/2026-07-18.vtt#L1236) **Is LangGraph built on LangChain or the other way round?** LangChain is built on top of LangGraph; both create agents, and LangGraph is the lower-level orchestration layer with more control.
- [01:49:18](../transcripts/2026-07-18.vtt#L3464) **Does LangChain cost money?** No, only the model provider's API calls cost money.
- [02:08:19](../transcripts/2026-07-18.vtt#L4224) **Does LangChain provide support if our own implementation breaks?** No, it is a free library; open a GitHub issue for real bugs, and paid support only comes via a company contract.
- [03:12:37](../transcripts/2026-07-18.vtt#L6692) **Do free OpenRouter models train on our data?** Free models usually do; paid closed models from OpenAI and Anthropic are normally safe, but read the terms and use what your company approves.
- [03:17:38](../transcripts/2026-07-18.vtt#L6924) **Does OpenRouter's auto mode pick the best model for the task?** No, it just routes, possibly by cost or latency, and the logic is not published; build your own router if you need control.
- [03:41:24](../transcripts/2026-07-18.vtt#L8100) **Can a workflow use different models for different steps or sub-agents?** Yes, pick the model per call, and in LangChain each sub-agent can be given its own model.
- [03:43:15](../transcripts/2026-07-18.vtt#L8188) **Is init_chat_model or ChatOpenAI better?** init_chat_model is the suggested default; use ChatOpenAI when you need provider-specific options.
- [03:54:15](../transcripts/2026-07-18.vtt#L8744) **Are a list of message objects and role/content dictionaries the same?** More or less yes; both work.
- [04:20:17](../transcripts/2026-07-18.vtt#L10084) **What are agent framework, runtime and harness?** Framework builds agents (LangChain, LangGraph, ADK), runtime is the engine that runs the agent with state and checkpoints, and harness is everything around it; they are concepts, not tools.
- [04:32:14](../transcripts/2026-07-18.vtt#L10764) **Does LangChain limit context size or handle files and audio?** The model sets the limit and returns the error; LangChain only stores messages, which you can trim, and it can send multimodal data such as base64 if the model supports it.
- [05:03:02](../transcripts/2026-07-18.vtt#L12588) **Which LangChain version should production use?** The project is in active development, so use the latest, then pin exact versions and lock them with uv.

## Assignments

- Mentor asked students to revise the shared notebooks and the recording before the next class.
- No graded homework was given; students were told not to code along but to review the Colab afterwards.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:37:18](../transcripts/2026-07-18.vtt#L5188) | The summary has no section on OpenRouter and only lists it in action items. | About 25 minutes (02:37:18 to 03:00:43) cover OpenRouter: free versus paid, creating a key, an auto call, a free Nemotron call, the activity log, the 50 requests a day limit and the free models router. |
| [02:24:49](../transcripts/2026-07-18.vtt#L4712) | Action items tell students to practise with a free option like OpenRouter/Groq. | Groq and Ollama were only named and discussed; the mentor said he would show them in a bit but never ran either. Only OpenRouter was run. |
| [03:06:51](../transcripts/2026-07-18.vtt#L6484) | Q&A is limited to a short table of eight questions about LangChain basics. | From 03:06:51 to 05:19:04 (about 2h10m) there were many student questions on data privacy, OpenRouter routing, Bedrock versus direct APIs, hardware for a 120B model, frameworks, versions, tool calling in a local Ollama setup, and careers; most are missing. |
| [02:26:23](../transcripts/2026-07-18.vtt#L4752) | Model section ends with init_chat_model and the pirate example. | Class also showed the response object (text, content_blocks, id, tool_calls, response_metadata, usage_metadata) and the three vendor SDK calls versus ChatOpenAI and ChatAnthropic. |
| [01:08:50](../transcripts/2026-07-18.vtt#L2292) | Setup uses uv add langchain langchain-openai langchain-anthropic ... | commands.txt adds langchain, langchain-openai, langchain-community, langgraph, python-dotenv and others; langchain-anthropic and langchain-openrouter were pip-installed later in Colab during the demos. |
| [00:07:45](../transcripts/2026-07-18.vtt#L4) | Duration is about 4.5 hours of class. | The recording runs 00:07:45 to 05:19:04. Teaching ended about 03:05:20 and the rest was Q&A. There was one 10-minute break and a 7-minute power cut. |
| [01:57:10](../transcripts/2026-07-18.vtt#L3748) | Example uses init_chat_model('openai:gpt-5'). | The mentor said he was unsure of the exact name; the Colab file uses openai:gpt-5-mini. |
| [00:34:34](../transcripts/2026-07-18.vtt#L1000) | The earlier recap quotes a line that an agent is a model calling tools in a loop, and lists LangSmith environment variables, a 5,000-trace tier and an AgentExecutor ImportError. | None of these were said in class. The 5,000-trace point came up only briefly in Q&A at 03:40:08, not as a setup step. |

## About the recording

- Recording starts at 00:07:45; the first 5 minutes are Zoom, audio and screen set-up with no teaching.
- Audio drops and screen-sharing checks at 00:27:54, 02:40:26 and 03:51:42.
- Power cut from 02:08:19; teaching resumes at 02:15:41.
- Planned break around 01:16:28 to 01:27:33 has no transcript text.
- Speech recognition errors: Landgraf for LangGraph, Olama for Ollama, Grok for Groq, OpenDaughter and Open Router spellings, and garbled model names.
- Hindi and English mixed Q&A between about 04:42:32 and 05:08:03 is partly garbled.
- Transcript ends at the mentor's goodbye at 05:19:04.

---

← [Class 6: Agent loop in Python, then first LangChain agent](../classes/2026-07-12-agent-loop-in-python-then-first-langchain-agent.md) · [All classes](../classes/README.md) · [Class 8: LangChain Models: Parameters and Message Types](../classes/2026-07-19-langchain-models-parameters-and-message-types.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
