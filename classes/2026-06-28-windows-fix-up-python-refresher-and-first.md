# Class 2 · Sun 28 Jun 2026 · Windows fix-up, Python refresher and first Pydantic

> A Windows setup demo with Git Bash and uv, a fast refresher of lists, JSON, classes, error handling and decorators, then why Pydantic is needed.

**Module:** [Python and Pydantic](../modules/01-python-and-pydantic) · **Transcript:** [2026-06-28.vtt](../transcripts/2026-06-28.vtt) · **Recording:** 5 h 01 min · **Full notes:** [2026-06-28-python-refresher.md](../notes/2026-06-28-python-refresher.md) · **Earlier recap:** [2026-06-28-python-refresher.md](../notes/recaps/2026-06-28-python-refresher.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Python Refresher & Pydantic | [Colab](https://colab.research.google.com/drive/10u_Rae677OnKyOkgAS72gr2gyMNKcqSm) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-06-28-python-refresher-and-pydantic.ipynb) · [view on GitHub](../colab/2026-06-28-python-refresher-and-pydantic.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-06-28-python-refresher-and-pydantic.ipynb) |
| Code folder | `modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/` | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Python_run.ipynb (`Python_run.ipynb`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/Python_run.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/Python_run.ipynb) |
| Code | Basics refresher (variables, f-strings, control flow) (`_0_basics_refresher.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_0_basics_refresher.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_0_basics_refresher.py) |
| Code | Data structures: lists, tuples, dicts (`_1_data_structures.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_1_data_structures.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_1_data_structures.py) |
| Code | OOP classes: BankAccount (`_2_oop_classes.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_2_oop_classes.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_2_oop_classes.py) |
| Code | Error handling (`_3_error_handling.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_3_error_handling.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_3_error_handling.py) |
| Code | Decorators (`_4_decorators.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_4_decorators.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_4_decorators.py) |
| Code | Calling a real API (Frankfurter) (`_5_calling_a_real_api.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_5_calling_a_real_api.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_5_calling_a_real_api.py) |
| Code | Fake AI call (`_6_fake_ai_call.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_6_fake_ai_call.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_6_fake_ai_call.py) |
| Tool | Mayank GPT doubt solver | [chatgpt.com](https://chatgpt.com/g/g-6a3ee4fd88108191924fbdc79d6deaf3-mayank-doubt-solver-agents) |  |
| Site | Hello Python playlist (indexing and slicing in depth) | [youtube.com](https://www.youtube.com/watch?v=zFtseTB05AM&list=PLI2v4rh7YVhdzMPIrK0az-tfd0wSDbjhp) |  |
| Doc | Python arrays article (GeeksforGeeks) | [geeksforgeeks.org](https://www.geeksforgeeks.org/python/python-arrays/) |  |
| Transcript | `2026-06-28.vtt` | [open](../transcripts/2026-06-28.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-06-28.vtt) |
| Notes | `2026-06-28-python-refresher.md` | [open](../notes/2026-06-28-python-refresher.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-06-28-python-refresher.md) |

## What was taught

The class opened with the recordings site and the Mayank doubt-solver GPT, then a live Windows demo on a fresh Windows 11 machine: install VS Code and Git for Windows, use Git Bash instead of PowerShell, and run uv. Next came a quick refresher using the repo files: variables and f-strings, lists and indexing, JSON and dictionaries, a BankAccount class, @dataclass, try/except/finally and decorators. A real API call (currency) and a fake AI call with user and assistant roles were shown briefly. The last teaching block showed that Python does not enforce types and introduced Pydantic BaseModel, with type checking only (data validation was left for the next class). About 1h35m of open Q&A on careers, tokens, frameworks, deployment and hardware closed the session.

## Main ideas

- On Windows, work in Git Bash (in the VS Code terminal) so the same Linux-style commands, including the uv install command, work as on Mac.
- uv can install Python, create a project, add packages and read requirements.txt, but the venv activation path differs on Windows.
- A JSON from an API is, for this course, the same thing as a Python dictionary; use .get() so a missing key returns None instead of crashing.
- A class is a blueprint (BankAccount); @dataclass writes the __init__ boilerplate, and mutable defaults such as lists need field(default_factory=list).
- try/except keeps one failure from killing the whole program, and finally always runs.
- A decorator is a function that takes a function and returns a wrapped function; functools.wraps keeps the name, and this pattern returns in agent tools.
- An AI call is just an API call with a request and response in JSON (role and content); a fake AI was built first to make this less scary.
- Python is dynamically typed, so wrong types slip through; manual isinstance checks do not scale, and Pydantic BaseModel enforces types and converts where it can.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:20:06](../transcripts/2026-06-28.vtt#L128) | Recordings site and Mayank GPT | Shows where class recordings live and demonstrates the custom doubt-solver GPT and the notes link. |
| [00:27:48](../transcripts/2026-06-28.vtt#L408) | Windows demo: fresh machine | Runs a fresh Windows 11 on his Mac as a container, checks the OS version with cmd, and downloads VS Code and Git for Windows. |
| [00:44:39](../transcripts/2026-06-28.vtt#L1144) | Git Bash, uv and a Windows project | Opens Git Bash, installs uv, runs uv python install, uv init, uv add requests and a requirements.txt install, and notes the Windows venv activation differs. |
| [00:57:14](../transcripts/2026-06-28.vtt#L1696) | Refresher: variables and f-strings | Creates Python_run.ipynb in the class folder and runs the basics file with uv. |
| [01:00:15](../transcripts/2026-06-28.vtt#L1844) | Lists, indexing, array versus list | Covers lists, negative indexing, and why Python has no built-in array (lists mix types); points to a GfG article and his indexing playlist. |
| [01:07:53](../transcripts/2026-06-28.vtt#L2236) | JSON, nested JSON and dictionaries | Builds a small JSON, shows nesting, fetches a cat fact, then moves to a Colab to show dict equals JSON, .get() and .items() loops. |
| [01:24:55](../transcripts/2026-06-28.vtt#L2980) | OOP and the BankAccount class | Explains blueprint versus object, copies the class to Colab and steps through it in Python Tutor: init, deposit, withdraw and the history. |
| [01:38:48](../transcripts/2026-06-28.vtt#L3640) | @dataclass and boilerplate | Uses Mayank GPT to explain the Book dataclass, the shared-list bug and field(default_factory=list), and notes agent state later uses this. |
| [02:08:47](../transcripts/2026-06-28.vtt#L4424) | Error handling | Walks through divide by zero, int('not a number'), try/except around reading a key, and finally always running. |
| [02:18:18](../transcripts/2026-06-28.vtt#L4816) | Decorators | Explains the gift-wrap idea with greet and announce, returning a function, functools.wraps, the None output, then a timed decorator and stacking. |
| [02:40:14](../transcripts/2026-06-28.vtt#L5916) | Real API call with requests | Calls the Frankfurter currency API, shows the dict result, and reuses decorators on convert_currency. |
| [02:44:57](../transcripts/2026-06-28.vtt#L6172) | Fake AI call and roles | Shows a fake chat-completion object that mimics the real API shape, explains user and assistant roles, and compares it with the real chat completion API. |
| [03:00:24](../transcripts/2026-06-28.vtt#L6924) | Why Python needs type safety | Shows create_user accepting wrong types, a manual isinstance check, and why this does not scale across many functions. |
| [03:08:12](../transcripts/2026-06-28.vtt#L7332) | Pydantic BaseModel | Defines a User model, shows a list as age raising ValidationError, a string number being converted, and explains FastAPI and data validation come next. |
| [03:20:32](../transcripts/2026-06-28.vtt#L7964) | Roadmap and wrap-up | Previews next class (AI basics, tokens, context window), pure-Python agent, then LangChain, LangGraph and projects; says notes are on GitHub and the craft link. |
| [03:23:47](../transcripts/2026-06-28.vtt#L8100) | Open Q&A | Learners ask about frameworks, tokens, guardrails, career, deployment, open versus closed models, Copilot context and laptops until the end. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:18:36](../transcripts/2026-06-28.vtt#L64) | Course recordings site (login, Courses, Agentic 3.0 live sessions) | not in the repo | Shows where each live recording appears; the URL is not spoken clearly in the transcript. |
| [00:20:06](../transcripts/2026-06-28.vtt#L128) | Mayank GPT doubt solver | [chatgpt.com](https://chatgpt.com/g/g-6a3ee4fd88108191924fbdc79d6deaf3-mayank-doubt-solver-agents) | Demo question about Python in AI; later used to explain JSON code and the dataclass code line by line. |
| [00:23:16](../transcripts/2026-06-28.vtt#L244) | Craft notes page (class notes, images, links) | not in the repo | Shows the notes for class 1 and says the GitHub link is at the top; he pastes links here during class. |
| [00:27:48](../transcripts/2026-06-28.vtt#L408) | Fresh Windows 11 machine with VS Code and Git for Windows | not in the repo | Used to demonstrate install steps, Git Bash and the VS Code Git Bash terminal. |
| [00:44:39](../transcripts/2026-06-28.vtt#L1144) | uv | not in the repo | Installs uv in Git Bash, then uv python install, uv init, uv add requests and uv pip install -r requirements.txt. |
| [00:57:14](../transcripts/2026-06-28.vtt#L1696) | Python_run.ipynb | [`Python_run.ipynb`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/Python_run.ipynb) | Created live as an empty notebook to run snippets; the repo file may differ from what he typed. |
| [00:57:14](../transcripts/2026-06-28.vtt#L1696) | Basics refresher (variables, f-strings, control flow) | [`_0_basics_refresher.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_0_basics_refresher.py) | Run with uv run; types of city, temperature and is_raining are printed. |
| [01:00:15](../transcripts/2026-06-28.vtt#L1844) | Data structures: lists, tuples, dicts | [`_1_data_structures.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_1_data_structures.py) | Second file; cities list, negative index, then the weather dictionary with .get() and .items(). |
| [01:01:47](../transcripts/2026-06-28.vtt#L1932) | Hello Python playlist (indexing and slicing in depth) | [youtube.com](https://www.youtube.com/watch?v=zFtseTB05AM&list=PLI2v4rh7YVhdzMPIrK0az-tfd0wSDbjhp) | Pointed to for indexing and slicing; he says he will add it to the craft page. |
| [01:06:23](../transcripts/2026-06-28.vtt#L2148) | Python arrays article (GeeksforGeeks) | [geeksforgeeks.org](https://www.geeksforgeeks.org/python/python-arrays/) | Shared for the array module after the array versus list question. |
| [01:14:02](../transcripts/2026-06-28.vtt#L2508) | Class 2 Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/10u_Rae677OnKyOkgAS72gr2gyMNKcqSm) | Shared with learners; used to run the dict/JSON, BankAccount, decorator and currency code live. |
| [01:12:29](../transcripts/2026-06-28.vtt#L2424) | Cat Facts API | not in the repo | Fetches a random cat fact to show a real JSON with fact and length keys; the URL is not spelled out. |
| [01:26:29](../transcripts/2026-06-28.vtt#L3040) | Python Tutor | not in the repo | Visualizes BankAccount objects being created step by step. |
| [01:28:02](../transcripts/2026-06-28.vtt#L3108) | OOP classes: BankAccount | [`_2_oop_classes.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_2_oop_classes.py) | BankAccount class copied into Colab and run; account 1 deposit and withdraw, account 2 over-withdraw guard, show_history. |
| [01:38:48](../transcripts/2026-06-28.vtt#L3640) | OOP classes: Book dataclass | [`_2_oop_classes.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_2_oop_classes.py) | Dataclass part of the same file, pasted into Mayank GPT for a beginner explanation. |
| [02:08:47](../transcripts/2026-06-28.vtt#L4424) | Error handling | [`_3_error_handling.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_3_error_handling.py) | Divide by zero, invalid int, try/except around reading a key, and finally. |
| [02:18:18](../transcripts/2026-06-28.vtt#L4816) | Decorators | [`_4_decorators.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_4_decorators.py) | announce, timed and slow_addition; run in Colab and in the editor. |
| [02:22:53](../transcripts/2026-06-28.vtt#L5084) | Decorators article (GeeksforGeeks) | not in the repo | Read aloud for the definition of a decorator; the URL is not spoken. |
| [02:40:14](../transcripts/2026-06-28.vtt#L5916) | Calling a real API (Frankfurter) | [`_5_calling_a_real_api.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_5_calling_a_real_api.py) | requests call and convert_currency run in Colab, with timed and announce applied. |
| [02:44:57](../transcripts/2026-06-28.vtt#L6172) | Fake AI call | [`_6_fake_ai_call.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/_6_fake_ai_call.py) | Fake chat-completion classes and a loop of questions; explains roles and the shape of a real chat API. |
| [02:52:44](../transcripts/2026-06-28.vtt#L6552) | OpenAI chat completions API docs page | not in the repo | Shown to compare the real client call with the fake one; he says he will add the page to the notes. |
| [03:08:12](../transcripts/2026-06-28.vtt#L7332) | Pydantic User model demo | not in the repo | Typed live in the editor or notebook; no matching file in the repo list for this class. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [01:00:00](../transcripts/2026-06-28.vtt#L1832) | [Python Refresher & Pydantic](https://colab.research.google.com/drive/10u_Rae677OnKyOkgAS72gr2gyMNKcqSm) | [`2026-06-28-python-refresher-and-pydantic.ipynb`](../colab/2026-06-28-python-refresher-and-pydantic.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-06-28-python-refresher-and-pydantic.ipynb) |  |

## Code folders

- [`modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic)

## Questions from class

- [01:03:20](../transcripts/2026-06-28.vtt#L1984) **What is the difference between an array and a list in Python?** Arrays hold one type and have no built-in form in Python; lists mix types and grow freely. Use NumPy or the array module if an array is needed.
- [02:38:42](../transcripts/2026-06-28.vtt#L5852) **Can several decorators be stacked and in what order do they run?** Yes, they can be stacked; in his example timed applies first and announce wraps it.
- [03:24:32](../transcripts/2026-06-28.vtt#L8144) **Can agents be built in Node.js instead of Python, and when to pick which?** Node.js is a language and LangGraph is a framework; LangChain and LangGraph also support TypeScript, so the language does not limit you.
- [03:27:22](../transcripts/2026-06-28.vtt#L8264) **How was the Mayank GPT doubt solver built?** By giving it instructions and knowledge files such as the syllabus, with no code; it took about half a day to build and test.
- [03:30:35](../transcripts/2026-06-28.vtt#L8424) **Is pure vibe coding enough to publish an app to the Play Store?** It can do most of the work, but a developer should review security and data handling before publishing.
- [03:33:50](../transcripts/2026-06-28.vtt#L8596) **Can Pydantic pull structured data out of a long LLM reply, and why use LangGraph or CrewAI over plain Python?** Yes, define the structure and extract it. Frameworks are more mature, like WhatsApp versus SMS, but the basics are taught first.
- [03:37:10](../transcripts/2026-06-28.vtt#L8744) **Do agent frameworks use more tokens, and what about guardrails?** He says frameworks tend to use more tokens, so he often prefers plain API calls and orchestration; guardrail frameworks come later.
- [03:39:40](../transcripts/2026-06-28.vtt#L8868) **How does this course differ from Agentic AI 2.0?** It is more project and AgentOps focused and covers newer tools such as Claude Code.
- [03:42:17](../transcripts/2026-06-28.vtt#L8992) **When will deployment and monitoring be taught?** After the project phase, about two months in, starting from a VPS or cloud.
- [03:46:17](../transcripts/2026-06-28.vtt#L9208) **Why not add isinstance checks inside each function instead of Pydantic?** That does not scale across many functions such as create, update and delete user; Pydantic gives one model.
- [04:12:00](../transcripts/2026-06-28.vtt#L10416) **Clients ask for Copilot Studio or Logic Apps instead of code; is that enough?** Fine for simple internal pipelines, but no-code tools give little control and do not scale for real AI use cases.
- [04:25:00](../transcripts/2026-06-28.vtt#L11028) **Why did a colleague's fresh Copilot session find a bug that a long-running workspace missed?** AI output is fuzzy and tools keep memory and instruction files; better instructions are the fix rather than always starting new sessions.
- [04:55:42](../transcripts/2026-06-28.vtt#L12496) **Is a MacBook Air enough for this course?** Yes, around 16 GB is enough for this course; heavy local models would need more.

## Assignments

- Revise the Python basics from the class files and the shared playlist before the next class.
- Look up *args and **kwargs (he said he would share a file).
- Make sure Git Bash works in the VS Code terminal on Windows.
- Next class is AI basics (LLM, tokens, context window) and the start of building an agent in pure Python; no other preparation was asked.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [01:26:29](../transcripts/2026-06-28.vtt#L3040) | The BankAccount class was drawn step by step in Excalidraw before coding. | The class was copied into Colab and visualized in Python Tutor; Excalidraw is mentioned only for the weekend agenda at 00:18:36. |
| [01:07:53](../transcripts/2026-06-28.vtt#L2236) | Variables, lists and indexing only in the refresher; no JSON section. | About 17 minutes cover JSON, nested JSON, dict equals JSON, .get() with a missing key, .items() loops and a cat-fact API; this is missing from the notes. |
| [01:03:20](../transcripts/2026-06-28.vtt#L1984) | No mention of arrays. | A learner asked about array versus list, and he explained Python has no built-in array. |
| [02:08:47](../transcripts/2026-06-28.vtt#L4424) | No error handling section. | try/except, ValueError, reading a key safely and finally were taught for about ten minutes (file _3_error_handling.py). |
| [02:40:14](../transcripts/2026-06-28.vtt#L5916) | No real API or AI call content. | A Frankfurter currency call with requests (_5) and a fake chat-completion AI call with user and assistant roles (_6) were taught before Pydantic. |
| [00:44:39](../transcripts/2026-06-28.vtt#L1144) | Windows section gives only Git Bash and activation advice. | He also showed Windows as a VM on his Mac, checking the OS version, installing Git for Windows and VS Code, uv python install, uv add requests and a requirements.txt install. |
| [03:14:22](../transcripts/2026-06-28.vtt#L7664) | A DataClass versus Pydantic table says dataclasses do not validate types. | He only says a dataclass is not needed for a plain data model because BaseModel handles it; the comparison table is the summary's own addition. |
| [03:08:12](../transcripts/2026-06-28.vtt#L7332) | Earlier recap says Pydantic is Class 03 only. | Pydantic was introduced here from 03:08:12 (type checking and conversion); only data validation was left for the next class. |
| [00:57:14](../transcripts/2026-06-28.vtt#L1696) | Action item says to re-run today's .ipynb files from GitHub. | The class files are .py scripts run with uv; an empty Python_run.ipynb was created live and Colab was used for snippets. |
| [03:23:47](../transcripts/2026-06-28.vtt#L8100) | Q&A is a short table of ten rows. | About 1h35m of Q&A also covered open versus closed models, Copilot Studio, interview and career advice, certificates, ADK, RAG without embeddings and laptop choice. |

## About the recording

- Recording starts at 00:17:05; the first 17 minutes of the class are missing.
- Gap from 01:54:27 to 02:05:25 is a break (about 11 minutes) with no speech captured.
- Speech-to-text errors throughout (for example Pydantic written as Pedantic and Bidentic); some Hindi passages near 03:59:06 and 04:27:41 are garbled.
- Screen content is not in the transcript, so which file was open at some moments is inferred from the repo and the spoken line numbers.
- Transcript ends at 05:00:59 with a goodbye and looks complete.

---

← [Class 1: Python setup: uv, virtual envs, first API call](../classes/2026-06-27-python-setup-uv-virtual-envs-first-api-call.md) · [All classes](../classes/README.md) · [Class 3: Pydantic Deep Dive and five AI terms](../classes/2026-07-04-pydantic-deep-dive-and-five-ai-terms.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
