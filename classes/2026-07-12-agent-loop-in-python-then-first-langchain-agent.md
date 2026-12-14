# Class 6 · Sun 12 Jul 2026 · Agent loop in Python, then first LangChain agent

> Complete the hand-built agent loop (file 06 and a Streamlit app), then meet LangChain and run a first create_agent() project, followed by an open Q&A.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-07-12.vtt](../transcripts/2026-07-12.vtt) · **Recording:** 5 h 37 min · **Full notes:** [2026-07-12-introduction-to-langchain.md](../notes/2026-07-12-introduction-to-langchain.md) · **Earlier recap:** [2026-07-12-introduction-to-langchain.md](../notes/recaps/2026-07-12-introduction-to-langchain.md)

## The class at a glance

```mermaid
flowchart LR
 A["Revise files 01 to 05"] --> B["Agent loop in file 06"]
 B --> C["Streamlit app"]
 C --> D["Why frameworks"]
 D --> E["LangChain create_agent"]
 E --> F["Message trail"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Python & Agents | [Colab](https://colab.research.google.com/drive/1T9Rp9K7k2jc7uI9gp6TTERRau4GrqiAl) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-11-python-and-agents.ipynb) · [view on GitHub](../colab/2026-07-11-python-and-agents.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-11-python-and-agents.ipynb) |
| Colab notebook | verbose_tool_agent_colab | [Colab](https://colab.research.google.com/drive/1HrK8GRlJQNXfoYoV81p-sz1tYDKygNim) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-12-verbose-tool-agent.ipynb) · [view on GitHub](../colab/2026-07-12-verbose-tool-agent.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-12-verbose-tool-agent.ipynb) |
| Code folder | `modules/02-agents-in-pure-python/project-0/` | [open](../modules/02-agents-in-pure-python/project-0) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/03-langchain/2026-07-12-intro-to-langchain/` | [open](../modules/03-langchain/2026-07-12-intro-to-langchain) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | Project 0 files 03 and 04 (Pydantic, tool) (`_03_structuring_with_pydantic.py`) | [open](../modules/02-agents-in-pure-python/project-0/_03_structuring_with_pydantic.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_03_structuring_with_pydantic.py) |
| Code | Project 0 file 05: teaching it to choose (`_05_teaching_it_to_choose.py`) | [open](../modules/02-agents-in-pure-python/project-0/_05_teaching_it_to_choose.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_05_teaching_it_to_choose.py) |
| Code | Project 0 file 06: agent loop (`_06_project_zero_agent.py`) | [open](../modules/02-agents-in-pure-python/project-0/_06_project_zero_agent.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_06_project_zero_agent.py) |
| Code | Project 0 file 07: Streamlit app (`_07_streamlit_app.py`) | [open](../modules/02-agents-in-pure-python/project-0/_07_streamlit_app.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/02-agents-in-pure-python/project-0/_07_streamlit_app.py) |
| Repo | Class 6 uv project folder (`pyproject.toml`) | [open](../modules/03-langchain/2026-07-12-intro-to-langchain/pyproject.toml) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-12-intro-to-langchain/pyproject.toml) |
| Code | langchain_agents.py (`langchain_agents.py`) | [open](../modules/03-langchain/2026-07-12-intro-to-langchain/langchain_agents.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-12-intro-to-langchain/langchain_agents.py) |
| Code | langchain_basics.py (`langchain_basics.py`) | [open](../modules/03-langchain/2026-07-12-intro-to-langchain/langchain_basics.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-07-12-intro-to-langchain/langchain_basics.py) |
| Doc | LangChain documentation (overview and quickstart) | [docs.langchain.com](https://docs.langchain.com) |  |
| Transcript | `2026-07-12.vtt` | [open](../transcripts/2026-07-12.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-12.vtt) |
| Notes | `2026-07-12-introduction-to-langchain.md` | [open](../notes/2026-07-12-introduction-to-langchain.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-12-introduction-to-langchain.md) |

## What was taught

The class started with a revision of files 01 to 05 (OpenAI-compatible APIs, Pydantic output, tool schemas). The instructor then walked through the full agent loop in project file 06 (message list, tool calls run by Python, tool_call_id, max_turns), replayed it step by step in a Colab notebook, and showed file 07, a Streamlit chatbot with weather, calculator and a live Frankfurter currency tool. After a break he explained why frameworks exist, the Deep Agents / LangChain / LangGraph analogy and LangChain v1 versus Classic. He then set up a uv project, ran the quickstart create_agent() weather example with GPT-5.5, printed the message trail and went through the quickstart steps (system prompt, tool, model, memory, run). Open Q&A runs from about 03:10 to 05:36.

## Main ideas

- An agent loop is: send messages and tool schemas to the model, run any tool the model asks for in Python, append the result with the same tool_call_id, and call the model again.
- The model never runs code or tools; Python code (the agent) does, and the model only names the tool and its arguments.
- A tools-by-name dictionary maps the tool name string from the model to the real Python function.
- Add all tool-call requests to the message history first, then run the tools, so the history stays in order; max_turns stops runaway loops and is a design choice (here all tool calls in one turn count as one iteration).
- Memory in these demos is only a Python list, so it is lost when the script stops; tool results should only be cached when the data changes slowly.
- LangChain says agent = model + harness; Deep Agents is batteries included, LangChain gives control over the harness, LangGraph is the lowest-level orchestration.
- create_agent() with a plain function as a tool replaces the hand-written loop, and printing result['messages'] shows the same human, AI tool-call, tool and AI message trail.
- Frameworks hide detail and add overhead; learning the raw loop first is the point, and system design matters more than the number of frameworks you know.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:01:33](../transcripts/2026-07-12.vtt#L89) | Revision of files 01 to 05 | Recap of model, chatbot and agent, free versus paid providers, why Groq and OpenRouter are used, and that they only need a different base URL. |
| [00:15:43](../transcripts/2026-07-12.vtt#L764) | Pydantic output and tool schemas | Recaps structured output with Pydantic and how the model returns a tool call instead of text. |
| [00:29:50](../transcripts/2026-07-12.vtt#L1474) | File 06: agent code walk-through | Reads the weather tool, tool schema, tools-by-name dictionary and run_agent with max_turns=4. |
| [00:51:39](../transcripts/2026-07-12.vtt#L2679) | Running file 06 live | Runs the chat loop, shows why each tool result carries its tool_call_id, and shows how the message history grows. |
| [01:00:58](../transcripts/2026-07-12.vtt#L3289) | Why a loop is needed | Explains message versus tool call, the tool_calls check, JSON arguments and calling the function from tools-by-name. |
| [01:32:47](../transcripts/2026-07-12.vtt#L4889) | Colab notebook of the same loop | Runs a Colab version with printed memory at each step, tool call ids and the final answer (Groq Llama 3.3 70B). |
| [01:56:14](../transcripts/2026-07-12.vtt#L6444) | Max turns and multiple tool calls | Shows Claude making two searches in one answer and why a hard cap on iterations is needed. |
| [02:04:10](../transcripts/2026-07-12.vtt#L6909) | File 07: Streamlit mini app | Runs the app with weather, calculator and a live Frankfurter currency tool, and checks USD, EUR and CAD rates. |
| [02:14:59](../transcripts/2026-07-12.vtt#L7629) | Why frameworks and what LangChain is | Explains why a framework helps, the LangChain products, and that the course teaches LangChain v1 (1.3.x on GitHub), not Classic. |
| [02:21:05](../transcripts/2026-07-12.vtt#L8004) | Agent = model + harness; Swiggy analogy | Walks through the documentation's definition and compares Deep Agents, LangChain and LangGraph to Swiggy, home cooking and raw vegetables. |
| [02:33:45](../transcripts/2026-07-12.vtt#L8804) | uv project and .env setup | Runs uv init, adds langchain, langchain-openai, langchain-anthropic and langchain-groq, sets up .env, .gitignore and .env.example. |
| [02:46:08](../transcripts/2026-07-12.vtt#L9579) | Quickstart create_agent() run | Runs the docs weather agent with GPT-5.5 in the uv project. |
| [02:52:17](../transcripts/2026-07-12.vtt#L9959) | Printing the message trail | Prints result['messages'] and maps human, AI tool call, tool and final AI messages and token counts to the hand-built loop. |
| [02:58:40](../transcripts/2026-07-12.vtt#L10359) | Quickstart steps and fetch tool | Goes through the five quickstart steps, the @tool fetch_text_from_url function, init_chat_model, memory between runs and cache choices. |
| [03:04:45](../transcripts/2026-07-12.vtt#L10699) | Great Gatsby agent code | Copies the full quickstart code into langchain_basics.py and explains it as a reference to study. |
| [03:10:46](../transcripts/2026-07-12.vtt#L11079) | Open Q&A begins | Doubts on max turns, latency, deterministic flow, stateless models, parallel tool calls, careers, frameworks, local models and RAG run until the end at 05:36. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:01:33](../transcripts/2026-07-12.vtt#L89) | Master course link with all class files | Shown on screen in class | Bookmark the shared master link; it holds all class files. |
| [00:15:43](../transcripts/2026-07-12.vtt#L764) | Project 0 files 03 and 04 (Pydantic, tool) | [`_03_structuring_with_pydantic.py`](../modules/02-agents-in-pure-python/project-0/_03_structuring_with_pydantic.py) | Revised from the previous class; file 04 is _04_giving_it_a_tool.py in the same folder. |
| [00:22:08](../transcripts/2026-07-12.vtt#L1084) | Project 0 file 05: teaching it to choose | [`_05_teaching_it_to_choose.py`](../modules/02-agents-in-pure-python/project-0/_05_teaching_it_to_choose.py) | Recap of the tool schema and the model returning a tool call. |
| [00:25:10](../transcripts/2026-07-12.vtt#L1244) | Interactive AI model chat page | Shown on screen in class | Recommended as an interactive page that shows when the model picks a tool. |
| [00:29:50](../transcripts/2026-07-12.vtt#L1474) | Project 0 file 06: agent loop | [`_06_project_zero_agent.py`](../modules/02-agents-in-pure-python/project-0/_06_project_zero_agent.py) | Walked through and run live in the terminal; run_agent with max_turns=4. |
| [01:34:23](../transcripts/2026-07-12.vtt#L4974) | Agent loop Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/1HrK8GRlJQNXfoYoV81p-sz1tYDKygNim) | Same loop with printed memory and a flowchart, run step by step; link from the course links list. |
| [02:04:10](../transcripts/2026-07-12.vtt#L6909) | Project 0 file 07: Streamlit app | [`_07_streamlit_app.py`](../modules/02-agents-in-pure-python/project-0/_07_streamlit_app.py) | Run with Streamlit; weather, calculator and Frankfurter currency tools, max_turns=5. |
| [02:11:57](../transcripts/2026-07-12.vtt#L7424) | Course landing page built with Lovable | Shown on screen in class | Shown briefly as an agent example and framework list. |
| [02:21:05](../transcripts/2026-07-12.vtt#L8004) | LangChain documentation (overview and quickstart) | [docs.langchain.com](https://docs.langchain.com) | Used for the model-plus-harness definition, the Deep Agents, LangChain and LangGraph choice and the quickstart. |
| [02:33:45](../transcripts/2026-07-12.vtt#L8804) | Class 6 uv project folder | [`pyproject.toml`](../modules/03-langchain/2026-07-12-intro-to-langchain/pyproject.toml) | Created live with uv init; also .env.example and .gitignore in the same folder. |
| [02:46:08](../transcripts/2026-07-12.vtt#L9579) | langchain_agents.py | [`langchain_agents.py`](../modules/03-langchain/2026-07-12-intro-to-langchain/langchain_agents.py) | Quickstart weather agent with create_agent and gpt-5.5, run and printed with pprint; the fetch tool was added later. |
| [03:04:45](../transcripts/2026-07-12.vtt#L10699) | langchain_basics.py | [`langchain_basics.py`](../modules/03-langchain/2026-07-12-intro-to-langchain/langchain_basics.py) | Great Gatsby research agent code taken from the docs and explained. |
| [01:32:47](../transcripts/2026-07-12.vtt#L4889) | Class 4 and 5 notebook and flowchart | Shown on screen in class | Notebook and flowchart on the agent loop, prepared for the class. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [01:34:40](../transcripts/2026-07-12.vtt#L4989) | [Python & Agents](https://colab.research.google.com/drive/1T9Rp9K7k2jc7uI9gp6TTERRau4GrqiAl) | [`2026-07-11-python-and-agents.ipynb`](../colab/2026-07-11-python-and-agents.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-11-python-and-agents.ipynb) | Continued from 11 Jul. |
|  | [verbose_tool_agent_colab](https://colab.research.google.com/drive/1HrK8GRlJQNXfoYoV81p-sz1tYDKygNim) | [`2026-07-12-verbose-tool-agent.ipynb`](../colab/2026-07-12-verbose-tool-agent.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-12-verbose-tool-agent.ipynb) | The agent loop walkthrough. |

## Code folders

- [`modules/02-agents-in-pure-python/project-0`](../modules/02-agents-in-pure-python/project-0)
- [`modules/03-langchain/2026-07-12-intro-to-langchain`](../modules/03-langchain/2026-07-12-intro-to-langchain)

## Questions from class

- [00:34:44](../transcripts/2026-07-12.vtt#L1704) **Must tool schemas be a dictionary, and is the schema mandatory?** A dictionary is easiest; the schema and description are optional but help the model, and later the @tool decorator and docstring replace the hand-written schema.
- [02:30:40](../transcripts/2026-07-12.vtt#L8609) **Does LangChain need an API key, and can it use Groq, Gemini or Ollama?** LangChain only builds the harness; you always need a provider key, and many providers are supported by changing the model setting.
- [03:11:19](../transcripts/2026-07-12.vtt#L11094) **Why set max turns, does the AI stop by itself?** It is a safety stop so the loop does not run for hours or burn tokens; Claude has similar limits, and time or token limits can be used too.
- [03:19:26](../transcripts/2026-07-12.vtt#L11574) **How is latency handled in production?** Track every call with observability tools such as LangSmith first; ways to cut latency come later in the course.
- [03:20:23](../transcripts/2026-07-12.vtt#L11614) **What is a deterministic flow versus an agentic flow?** A deterministic flow always does the same steps (like a normal login); with AI the model may choose tools or ask follow-ups.
- [03:22:34](../transcripts/2026-07-12.vtt#L11764) **Are LLMs stateless and is context trimmed?** Yes, the model keeps no state; you must send the earlier messages every time.
- [03:29:11](../transcripts/2026-07-12.vtt#L12279) **Why use the LLM to pick the tool at all, why not call the tool first?** With one fixed tool you could, but real agents have many tools and the user may not need any, so the model decides.
- [03:33:14](../transcripts/2026-07-12.vtt#L12504) **If five similar tools are given, which will be called, and how do max turns count tool calls?** It depends on the system message and the model, usually one; in this code all tool calls in one reply count as one iteration.
- [03:41:20](../transcripts/2026-07-12.vtt#L13064) **Why append all tool-call requests to messages before running the tools?** To keep the history in order and not lose context if a call fails midway; tools can then be run in sequence or in parallel if independent.
- [03:49:55](../transcripts/2026-07-12.vtt#L13669) **What if no max count is set and the API keeps failing?** The model may retry again and again, so any loop needs a stop condition; each framework handles this differently.
- [03:58:08](../transcripts/2026-07-12.vtt#L14329) **Do frameworks keep memory differently from the Python list?** Internally it is similar, a list or a saver such as in-memory or a database, controlled by a thread id.
- [04:03:11](../transcripts/2026-07-12.vtt#L14659) **Why use frameworks and how to choose one?** They handle multi-agent, MCP, guardrails and more; choice depends on control needed, company standards and the problem, and about 70% of concepts repeat across frameworks.
- [04:08:18](../transcripts/2026-07-12.vtt#L14889) **What message roles exist and which get cut when context is full?** System, user and assistant; the system message has the most weight and is kept, while old user and assistant messages are dropped.
- [04:13:20](../transcripts/2026-07-12.vtt#L15229) **Will Claude Code style agents make learning this useless?** No; companies need their own agents with control over cost, memory and data security, which Claude Code cannot give.
- [04:21:33](../transcripts/2026-07-12.vtt#L15709) **Should RAG be used to teach an LLM our application's coding practices?** No; use markdown files such as CLAUDE.md or AGENT.md with the coding rules instead.
- [04:31:37](../transcripts/2026-07-12.vtt#L16194) **How to handle very large data per customer in an agent?** Never send millions of rows to an LLM; filter and aggregate in code and send only results or analytics.
- [04:56:36](../transcripts/2026-07-12.vtt#L17854) **Can open-source models cut cost when only tool choice and summary are needed?** Yes, models like Llama are open source and save token cost, but you pay for hosting and may see more mistakes.

## Assignments

- Re-run all Project 0 files once more so the loop feels automatic.
- Revise the class before the next weekend, where LangChain is covered in full depth.
- Copy keys into .env only and keep .env out of Git using .gitignore and .env.example.

## About the recording

- The recording opens at 00:00:02 with the revision of files 01 to 05.
- Break from 01:22:26 to 01:32:47.
- Open Q&A begins at 03:10:46 and runs to 05:36.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 5: Calling models, structured output and tool schemas in Python](../classes/2026-07-11-calling-models-structured-output-and-tool.md) · [All classes](../classes/README.md) · [Class 7: LangChain family, harness idea, setup and models](../classes/2026-07-18-langchain-family-harness-idea-setup-and-models.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
