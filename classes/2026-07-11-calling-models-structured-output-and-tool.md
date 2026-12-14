# Class 5 · Sat 11 Jul 2026 · Calling models, structured output and tool schemas in Python

> A pure-Python walk from a simulated chatbot to real API calls, Pydantic output and model-chosen tool calls, followed by an open Q&A.

**Module:** [Agents in pure Python](../modules/02-agents-in-pure-python) · **Transcript:** [2026-07-11.vtt](../transcripts/2026-07-11.vtt) · **Recording:** 5 h 56 min · **Full notes:** [2026-07-11-the-agentic-loop-pure-python.md](../notes/2026-07-11-the-agentic-loop-pure-python.md) · **Earlier recap:** [2026-07-11-the-agentic-loop.md](../notes/recaps/2026-07-11-the-agentic-loop.md)

## The class at a glance

```mermaid
flowchart LR
 A["Model vs chatbot vs agent"] --> B["Real API calls"]
 B --> C["Structured output"]
 C --> D["Tool schemas"]
 D --> E["Model returns tool call"]
 E --> F["Agent loop preview"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Python & Agents | [Colab](https://colab.research.google.com/drive/1T9Rp9K7k2jc7uI9gp6TTERRau4GrqiAl) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-11-python-and-agents.ipynb) · [view on GitHub](../colab/2026-07-11-python-and-agents.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-11-python-and-agents.ipynb) |
| Code folder | `modules/02-agents-in-pure-python/project-0/` | [open](../modules/02-agents-in-pure-python/project-0) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | _01 AI model vs chatbot vs agent (`_01_ai_model_vs_chatbot_vs_agent.py`) | [open](../modules/02-agents-in-pure-python/project-0/_01_ai_model_vs_chatbot_vs_agent.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_01_ai_model_vs_chatbot_vs_agent.py) |
| Code | _02 Calling the AI, paid and free (`_02_calling_the_ai_paid_and_free.py`) | [open](../modules/02-agents-in-pure-python/project-0/_02_calling_the_ai_paid_and_free.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_02_calling_the_ai_paid_and_free.py) |
| Code | _03 Structuring with Pydantic (`_03_structuring_with_pydantic.py`) | [open](../modules/02-agents-in-pure-python/project-0/_03_structuring_with_pydantic.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_03_structuring_with_pydantic.py) |
| Code | _04 Giving it a tool (`_04_giving_it_a_tool.py`) | [open](../modules/02-agents-in-pure-python/project-0/_04_giving_it_a_tool.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_04_giving_it_a_tool.py) |
| Code | _05 Teaching it to choose (`_05_teaching_it_to_choose.py`) | [open](../modules/02-agents-in-pure-python/project-0/_05_teaching_it_to_choose.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_05_teaching_it_to_choose.py) |
| Code | _06 Project Zero agent (`_06_project_zero_agent.py`) | [open](../modules/02-agents-in-pure-python/project-0/_06_project_zero_agent.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_06_project_zero_agent.py) |
| Site | LangChain docs agent example | [docs.langchain.com](https://docs.langchain.com) |  |
| Site | Learning platform messages group | [learn.krishnaikacademy.com](https://learn.krishnaikacademy.com/messages) |  |
| Transcript | `2026-07-11.vtt` | [open](../transcripts/2026-07-11.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-11.vtt) |
| Notes | `2026-07-11-the-agentic-loop-pure-python.md` | [open](../notes/2026-07-11-the-agentic-loop-pure-python.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-11-the-agentic-loop-pure-python.md) |

## What was taught

The class opened with a revision of model vs chatbot vs agent (system, user and assistant messages, stateless models, knowledge cutoff) using Project 0 file _01. It then replaced the simulated model with real calls to OpenAI and Groq (file _02), showed the raw response and token usage, and used Pydantic plus a JSON instruction to get structured output (_03). Files _04 and _05 added a mocked weather tool and then tool schemas, so the model returns a tool name and arguments but never runs the tool. The agentic loop in _06 was explained at a high level near the 3 hour mark and is run in the next class. The last 2 hours 40 minutes were open Q&A on tool descriptions, context cost, max tokens, temperature, enterprise use cases and careers.

## Main ideas

- A raw model is stateless: a chatbot is the model plus a history list that is resent on every call, and the system message is resent each time too.
- A model has a knowledge cutoff and cannot browse by default, so real-world answers need tools.
- Every provider is just an API call; Groq is OpenAI-compatible, so only the base URL and key change.
- Model replies are always strings; asking for JSON and casting it into a Pydantic class gives structure you can use in code.
- The model never runs a tool: given tool schemas it only returns the tool name and arguments, and your code runs the tool.
- The tool description and parameter list are what the model uses to choose, so clear, non-overlapping descriptions reduce wrong calls; functions cannot be passed directly, only JSON schemas.
- A model answers plainly when no tool is needed and can return more than one tool call in one reply.
- Sending many full tool schemas fills the context and costs tokens; a lookup tool that returns a schema on demand is a way to cut that.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:15:29](../transcripts/2026-07-11.vtt#L364) | Model vs chatbot vs agent | Revises the stateless model, the chatbot as model plus history, and the agent as chatbot plus tools using Project 0 file _01. |
| [00:20:11](../transcripts/2026-07-11.vtt#L552) | Groq playground and message roles | Shows system, user and assistant messages being resent on every call in the Groq playground, and answers why the system message repeats. |
| [00:34:01](../transcripts/2026-07-11.vtt#L1132) | Knowledge cutoff and no web access | Shows a model cutoff date and asks about a recent match to show a bare model cannot search the web. |
| [00:43:13](../transcripts/2026-07-11.vtt#L1520) | Run _01 with a stand-in model | Runs the first file and traces how the agent picks a tool by name matching, with the AI call simulated. |
| [00:49:30](../transcripts/2026-07-11.vtt#L1840) | Real OpenAI call (_02) | Creates an OpenAI key, calls chat.completions.create with max_tokens, and later prints the raw response to show choices, message content and usage. |
| [01:04:58](../transcripts/2026-07-11.vtt#L2620) | Groq key and base URL | Creates a free Groq key and calls it with the OpenAI client by changing only the base URL, then checks the Groq usage page. |
| [01:14:08](../transcripts/2026-07-11.vtt#L3084) | Why structured output (_03) | Explains why a JSON reply beats free text and builds an email-reply Pydantic class as an example. |
| [01:23:19](../transcripts/2026-07-11.vtt#L3528) | Run _03: JSON instruction in the prompt | Runs the file and shows the JSON instruction sent as a user message, with a note that native structured output comes with LangChain. |
| [01:44:57](../transcripts/2026-07-11.vtt#L4036) | Revision after the break | Recaps files _01 to _03 and explains again why Groq works through the OpenAI base URL. |
| [02:00:28](../transcripts/2026-07-11.vtt#L4720) | Mock weather tool (_04) | Shows that the reply is a JSON string, which is cleaned and cast into a Pydantic object, then used to call a mocked get_weather function; runs it step by step. |
| [02:14:27](../transcripts/2026-07-11.vtt#L5468) | Tool schema for the model (_05) | Compares a framework agent with the raw approach, then builds the get_weather schema and explains name, description and parameters. |
| [02:28:20](../transcripts/2026-07-11.vtt#L6188) | Model returns a tool call | Runs _05 to show tool_calls with name and arguments, a plain answer for hi, and a calculator schema added live. |
| [03:03:53](../transcripts/2026-07-11.vtt#L8020) | Agentic loop explained (_06) | Describes the loop: call the model, return text if there is no tool call, otherwise run the tool, append the result and call again, capped at 4 turns. |
| [03:11:27](../transcripts/2026-07-11.vtt#L8444) | Open Q&A on tools and context | Students ask how the model picks tools, similar tool names, context cost of many tools, max tokens, tool errors and who runs tools. |
| [04:28:01](../transcripts/2026-07-11.vtt#L12772) | Tool-info lookup tool built live | For a student with hundreds of tools, adds a get_tool_schema_for_llm tool to _05 so only names are sent first and the full schema is fetched on demand. |
| [05:32:03](../transcripts/2026-07-11.vtt#L16464) | Temperature, auth and cost | Explains temperature as randomness, that tool authentication is ordinary software work, and that tool context can be filtered before the call. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:10:39](../transcripts/2026-07-11.vtt#L176) | Python and agents Colab | [colab.research.google.com](https://colab.research.google.com/drive/1T9Rp9K7k2jc7uI9gp6TTERRau4GrqiAl) | Notebook link for the 11 July section of the shared class page, pasted in chat at the start; the class itself ran from VS Code. |
| [00:09:09](../transcripts/2026-07-11.vtt#L104) | Course GitHub repo (download as ZIP and open in VS Code) | Shown on screen in class | Students take the repo folder from the master link and open it in VS Code to follow along. |
| [00:12:17](../transcripts/2026-07-11.vtt#L232) | Anatomy of an agent boxes (n8n from last class) | Shown on screen in class | Recalled as the agent, brain, memory and tool boxes from the previous class. |
| [00:43:13](../transcripts/2026-07-11.vtt#L1520) | _01 AI model vs chatbot vs agent | [`_01_ai_model_vs_chatbot_vs_agent.py`](../modules/02-agents-in-pure-python/project-0/_01_ai_model_vs_chatbot_vs_agent.py) | Run with a stand-in model to show chatbot history and agent tool choice by name matching. |
| [00:23:13](../transcripts/2026-07-11.vtt#L692) | Groq playground | Tool used in class | Used to show system, user and assistant messages sent on each call. |
| [00:49:30](../transcripts/2026-07-11.vtt#L1840) | _02 Calling the AI, paid and free | [`_02_calling_the_ai_paid_and_free.py`](../modules/02-agents-in-pure-python/project-0/_02_calling_the_ai_paid_and_free.py) | Run with an OpenAI key and then a Groq key; raw response printed. |
| [01:00:21](../transcripts/2026-07-11.vtt#L2404) | OpenAI platform usage page | Tool used in class | Used to match the printed token counts to the dashboard. |
| [01:04:58](../transcripts/2026-07-11.vtt#L2620) | Groq console | Tool used in class | Created a free API key and checked the usage and activity tabs. |
| [01:14:08](../transcripts/2026-07-11.vtt#L3084) | _03 Structuring with Pydantic | [`_03_structuring_with_pydantic.py`](../modules/02-agents-in-pure-python/project-0/_03_structuring_with_pydantic.py) | Run to show the JSON instruction in the prompt and the Pydantic cast. |
| [02:00:28](../transcripts/2026-07-11.vtt#L4720) | _04 Giving it a tool | [`_04_giving_it_a_tool.py`](../modules/02-agents-in-pure-python/project-0/_04_giving_it_a_tool.py) | Run step by step with prints; weather data is a mocked dictionary. |
| [02:14:27](../transcripts/2026-07-11.vtt#L5468) | _05 Teaching it to choose | [`_05_teaching_it_to_choose.py`](../modules/02-agents-in-pure-python/project-0/_05_teaching_it_to_choose.py) | Run and extended live: tool schemas, a calculator schema, a get_capital schema and a get_tool_schema_for_llm lookup tool. |
| [02:16:02](../transcripts/2026-07-11.vtt#L5532) | LangChain docs agent example | [docs.langchain.com](https://docs.langchain.com) | Shown briefly to contrast a short framework agent with building it by hand. |
| [02:48:23](../transcripts/2026-07-11.vtt#L7296) | Claude web app with web search | Tool used in class | Used to show a model calling a search tool, receiving the result, then answering. |
| [03:03:53](../transcripts/2026-07-11.vtt#L8020) | _06 Project Zero agent | [`_06_project_zero_agent.py`](../modules/02-agents-in-pure-python/project-0/_06_project_zero_agent.py) | Walked through at a high level (loop, max turns, tools by name); the loop is run in the next class. |
| [03:37:44](../transcripts/2026-07-11.vtt#L9936) | Learning platform messages group | [learn.krishnaikacademy.com](https://learn.krishnaikacademy.com/messages) | The place to post questions between classes. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:11:50](../transcripts/2026-07-11.vtt#L220) | [Python & Agents](https://colab.research.google.com/drive/1T9Rp9K7k2jc7uI9gp6TTERRau4GrqiAl) | [`2026-07-11-python-and-agents.ipynb`](../colab/2026-07-11-python-and-agents.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-11-python-and-agents.ipynb) |  |

## Code folders

- [`modules/02-agents-in-pure-python/project-0`](../modules/02-agents-in-pure-python/project-0)

## Questions from class

- [00:31:00](../transcripts/2026-07-11.vtt#L1036) **Is the system message sent every time, and is it required?** It is sent on every call because the model is stateless, and it is optional, only good practice.
- [03:14:09](../transcripts/2026-07-11.vtt#L8620) **Who decides which tool is called when there are many schemas?** The model decides at run time from the tool descriptions sent with the question, so descriptions are the key.
- [03:19:19](../transcripts/2026-07-11.vtt#L8932) **Can the function itself be passed instead of a schema?** No. It fails as not JSON serializable, so a schema must be sent; frameworks use decorators to build it.
- [03:21:26](../transcripts/2026-07-11.vtt#L9044) **What if tools have similar names and the model picks the wrong one?** Write clearer descriptions (for example say what each is not for), add system prompt rules, and use a stronger model.
- [03:39:18](../transcripts/2026-07-11.vtt#L10068) **Does the model API still get called even when a local function could answer?** Yes. The model is the decision maker, so the call with the question and schemas always happens.
- [03:46:30](../transcripts/2026-07-11.vtt#L10444) **What does max_tokens do?** It caps output length as a cost guardrail, for example if someone abuses a public agent; for OpenAI it applies to output tokens.
- [04:00:12](../transcripts/2026-07-11.vtt#L11288) **Is it a risk that tool results with private logic go back to the model?** Yes; use self-hosted or private-cloud open source models if data must stay inside. A sensitive-data example comes later.
- [04:08:20](../transcripts/2026-07-11.vtt#L11736) **If a user asks about two cities, how many tool calls come back?** The model returns two tool calls and your code runs them, one by one or in parallel; the loop is shown next class.
- [04:10:46](../transcripts/2026-07-11.vtt#L11860) **How to handle 200+ internal report tools?** Use a strong model, send only names and descriptions first, and add a tool that returns the full schema for a named tool.
- [05:00:01](../transcripts/2026-07-11.vtt#L14636) **Is a tool different from a function?** For most uses a tool is just a function.
- [05:06:10](../transcripts/2026-07-11.vtt#L14948) **Does the model call the tool?** No. The model only says which tool and arguments; your code calls it and can swap any model provider.
- [05:32:03](../transcripts/2026-07-11.vtt#L16464) **What does the temperature setting do?** It sets randomness: near 0 gives fixed answers, higher gives more varied ones; cost depends on tokens, not temperature.
- [05:22:23](../transcripts/2026-07-11.vtt#L15956) **Should 120 internal APIs be exposed as MCP or as tools?** MCP is a collection of rules and still needs each API defined; plain tools, one per application, are preferred in production.

## Assignments

- Revise the Project 0 files _01 to _06 and run them in order before the next class.
- Use your own API keys (Groq is free within limits) rather than shared ones.
- Ask the course GPT first for Python or concept doubts, then the group or email.

## About the recording

- Teaching begins at about 00:15:29.
- Break from about 01:32:46 to 01:44:57.
- Open Q&A begins at 03:11:27 and runs to 05:56:26.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 4: LLMs are stateless, and the anatomy of an agent](../classes/2026-07-05-llms-are-stateless-and-the-anatomy-of-an-agent.md) · [All classes](../classes/README.md) · [Class 6: Agent loop in Python, then first LangChain agent](../classes/2026-07-12-agent-loop-in-python-then-first-langchain-agent.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
