# Class 1 · Sat 27 Jun 2026 · Python setup: uv, virtual envs, first API call

> First live class: class rules, a slow walk through installing tools, virtual environments and uv projects, a few Python basics, the idea of an API with a currency demo, then a long open Q&A.

**Module:** [Python and Pydantic](../modules/01-python-and-pydantic) · **Transcript:** [2026-06-27.vtt](../transcripts/2026-06-27.vtt) · **Recording:** 5 h 21 min · **Full notes:** [2026-06-27-python-setup-api-basics.md](../notes/2026-06-27-python-setup-api-basics.md) · **Earlier recap:** [2026-06-27-python-setup-api-basics.md](../notes/recaps/2026-06-27-python-setup-api-basics.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/` | [open](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | my-first-project (uv init project) (`pyproject.toml`) | [open](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/my-first-project/pyproject.toml) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/my-first-project/pyproject.toml) |
| Code | Python_foundamentals.py (`Python_foundamentals.py`) | [open](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/Python_foundamentals.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/Python_foundamentals.py) |
| Code | functions or tools.py (`functions or tools.py`) | [open](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/functions%20or%20tools.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/functions%20or%20tools.py) |
| Code | currency.py (`currency.py`) | [open](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/currency.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/currency.py) |
| Code | OOPS.py (`OOPS.py`) | [open](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/OOPS.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/OOPS.py) |
| Doc | AI industry handbook (`AI_Industry_Handbook_2026.pdf`) | [open](../modules/00-orientation/AI_Industry_Handbook_2026.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/00-orientation/AI_Industry_Handbook_2026.pdf) |
| Tool | VS Code | [code.visualstudio.com](https://code.visualstudio.com/) |  |
| Tool | Windows Terminal and Git for Windows | [apps.microsoft.com](https://apps.microsoft.com/detail/9n0dx20hk701 ; https://gitforwindows.org/) |  |
| Site | Instructor's YouTube videos on Python and uv | [youtube.com](https://www.youtube.com/watch?v=FL10d0k3GAo ; https://www.youtube.com/watch?v=LMbGZOU-dtA) |  |
| Tool | uv | [docs.astral.sh](https://docs.astral.sh/uv/) |  |
| Transcript | `2026-06-27.vtt` | [open](../transcripts/2026-06-27.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-06-27.vtt) |
| Notes | `2026-06-27-python-setup-api-basics.md` | [open](../notes/2026-06-27-python-setup-api-basics.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-06-27-python-setup-api-basics.md) |

## What was taught

The class opened with ground rules, how the shared notes page and repo will be used, and why Git Bash or Windows Terminal is needed on Windows. The instructor then explained Python versions, why VS Code is used instead of notebooks, and virtual environments using a room analogy, with a live uv venv demo and a break. After the break he repeated the white-terminal versus black-terminal idea, ran uv init, showed pyproject.toml, uv.lock and uv add, and then wrote basic Python (variables, print, f-strings, if, a docstring function). He explained APIs with a travel-agent analogy, showed a fake weather lookup, listed OOP topics without teaching them, and built currency.py against the Frankfurter API. From about 03:02 to the end (05:20) the class was an open question-and-answer session, mostly about careers, uv, and course scope.

## Main ideas

- Use Git Bash or Windows Terminal on Windows so the same Linux-style commands work everywhere, including cloud machines.
- Python 3.10 or higher is enough; the exact version matters less than keeping each project's packages separate.
- A virtual environment is a separate room: packages installed inside are not visible outside, and each room can have its own Python version.
- uv is both a package manager and a project manager; uv init creates pyproject.toml, .python-version, main.py, and uv add or uv sync keeps uv.lock in step.
- pyproject.toml plays the role package.json plays in Node: anyone can rebuild the same setup from it. Do not mix pip install and uv add in one project.
- The course uses .py files in VS Code rather than Jupyter notebooks, because agent work needs real terminals and easy debugging.
- An API is how your code asks another service for data. A requests.get call with params and a timeout is the shape every later LLM call will take.
- Agents are a concept, so they will be built in plain Python first, and frameworks such as LangChain come later.
- Practise after class from the recording instead of typing along; spend about twice the class time on your own.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:00:05](../transcripts/2026-06-27.vtt#L4) | Start and screen check | First class begins, the instructor shares his screen and checks everyone can see it. |
| [00:06:15](../transcripts/2026-06-27.vtt#L314) | Class rules | Be on time by 8:05, confirm video and audio, take notes, do not code along, and use a pen for doubts; he shows the white Excalidraw board for the class. |
| [00:09:22](../transcripts/2026-06-27.vtt#L459) | Shared notes page and repo | He pastes the GitHub repo into the shared notes page where all links, commands and prompts will be posted. |
| [00:32:58](../transcripts/2026-06-27.vtt#L1599) | Terminals and Windows | Mac and Linux have a terminal; Windows users are told to use Git Bash or Windows Terminal, and he opens a terminal inside VS Code. |
| [00:51:36](../transcripts/2026-06-27.vtt#L2569) | Packages and virtual environments | He explains packages with import math, then why version clashes happen and what a virtual environment solves. |
| [01:08:22](../transcripts/2026-06-27.vtt#L3584) | uv venv demo | He creates a virtual environment with uv, picks a Python version, and shares a ChatGPT chat with the commands. |
| [01:25:12](../transcripts/2026-06-27.vtt#L4699) | Break | A break starts and the transcript has no speech until 01:36:12. |
| [01:51:59](../transcripts/2026-06-27.vtt#L5764) | Black vs white terminal | He re-explains base Python versus the environment Python, installing requests inside, and activating and leaving the environment. |
| [02:01:06](../transcripts/2026-06-27.vtt#L6309) | uv init project | He runs uv init, shows the new folder, and explains .python-version, main.py and pyproject.toml. |
| [02:18:04](../transcripts/2026-06-27.vtt#L7289) | uv add, sync and lock | He adds FastAPI and other libraries, then shows uv sync and uv lock creating uv.lock. |
| [02:27:26](../transcripts/2026-06-27.vtt#L7819) | Python basics file | He creates Python_foundamentals.py with variables, print, f-strings and if statements, and says to learn if __name__ == '__main__' before the next class. |
| [02:38:10](../transcripts/2026-06-27.vtt#L8509) | Function with docstring | He writes a get_current_time function with a docstring and explains docstrings matter for AI work. |
| [02:41:18](../transcripts/2026-06-27.vtt#L8739) | What an API is | He explains APIs with a keypad phone and travel-agent story, and shows a fake weather lookup. |
| [02:49:02](../transcripts/2026-06-27.vtt#L9229) | currency.py demo | He builds a currency script against the Frankfurter API with requests, params and a 10-second timeout. |
| [02:55:07](../transcripts/2026-06-27.vtt#L9559) | Wrap-up and course approach | He explains agents will be built in plain Python before frameworks, and posts two job openings for qualified people. |
| [03:02:59](../transcripts/2026-06-27.vtt#L9949) | Open Q&A begins | Students get the floor one by one; topics run from uv questions to careers, projects, cost, and RAG until the end at 05:20:34. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:06:15](../transcripts/2026-06-27.vtt#L314) | Excalidraw whiteboard | not in the repo | Used on screen for the rules and later for the room analogy and project diagrams. |
| [00:09:22](../transcripts/2026-06-27.vtt#L459) | Shared Craft notes page | not in the repo | Created page for Class 1 and said all links, commands and prompts will be posted there; the link itself is not spoken. |
| [00:09:22](../transcripts/2026-06-27.vtt#L459) | Course GitHub repo | not in the repo | Pasted into the notes page as the place for code; no URL is spoken. |
| [00:25:06](../transcripts/2026-06-27.vtt#L1194) | VS Code | [code.visualstudio.com](https://code.visualstudio.com/) | Link pasted into the notes page; used throughout as the editor with its built-in terminal. |
| [00:34:30](../transcripts/2026-06-27.vtt#L1689) | Windows Terminal and Git for Windows | [apps.microsoft.com](https://apps.microsoft.com/detail/9n0dx20hk701 ; https://gitforwindows.org/) | Links pasted for Windows users to get a Linux-style terminal. |
| [00:43:50](../transcripts/2026-06-27.vtt#L2184) | Instructor's YouTube videos on Python and uv | [youtube.com](https://www.youtube.com/watch?v=FL10d0k3GAo ; https://www.youtube.com/watch?v=LMbGZOU-dtA) | Pointed to for people who need more on Python or uv. |
| [00:50:02](../transcripts/2026-06-27.vtt#L2474) | uv | [docs.astral.sh](https://docs.astral.sh/uv/) | Installed (also possible with pip install uv) and used for venvs, projects and packages. |
| [01:12:57](../transcripts/2026-06-27.vtt#L3894) | Shared ChatGPT chat with setup commands | not in the repo | Link shared so students get the venv commands; a link access problem was fixed on the spot; URL not spoken. |
| [02:07:15](../transcripts/2026-06-27.vtt#L6684) | my-first-project (uv init project) | [`pyproject.toml`](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/my-first-project/pyproject.toml) | Project made by uv init; he walks through .python-version, main.py and pyproject.toml, then adds libraries. |
| [02:27:26](../transcripts/2026-06-27.vtt#L7819) | Python_foundamentals.py | [`Python_foundamentals.py`](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/Python_foundamentals.py) | Created live to teach variables, print, f-strings and if statements. |
| [02:38:10](../transcripts/2026-06-27.vtt#L8509) | functions or tools.py | [`functions or tools.py`](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/functions%20or%20tools.py) | get_current_time with docstring was written at 02:38:10; the fake weather data was pasted at 02:42:50. |
| [02:49:02](../transcripts/2026-06-27.vtt#L9229) | currency.py | [`currency.py`](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/currency.py) | Built from a ChatGPT-generated example; run to get a live USD to INR rate. |
| [02:47:29](../transcripts/2026-06-27.vtt#L9134) | Frankfurter currency API | not in the repo | Free API with no key used by currency.py; name spoken but no URL given. |
| [02:44:24](../transcripts/2026-06-27.vtt#L8969) | OOPS.py | [`OOPS.py`](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics/OOPS.py) | Only mentioned as code he had prepared and would share; not shown or run. |
| [03:35:14](../transcripts/2026-06-27.vtt#L11634) | AI industry handbook | [`AI_Industry_Handbook_2026.pdf`](../modules/00-orientation/AI_Industry_Handbook_2026.pdf) | He said he has a handbook of AI use cases by industry and promised to share it the next day; it is not opened. |
| [05:20:34](../transcripts/2026-06-27.vtt#L17529) | Doubt-solver custom GPT | not in the repo | Shown at the end as a ChatGPT assistant trained on his teaching, for revision. |

## Code folders

- [`modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics`](../modules/01-python-and-pydantic/2026-06-27-python-setup-and-api-basics)

## Questions from class

- [03:07:42](../transcripts/2026-06-27.vtt#L10204) **What if a project has both requirements.txt and pyproject.toml?** uv reads only pyproject.toml and ends up with whatever command was run last. Do not mix pip install and uv add.
- [03:09:35](../transcripts/2026-06-27.vtt#L10314) **Why do we not activate the environment with uv?** Activation still works, but a uv project uses its own environment when you run inside the folder, so it is optional.
- [03:07:17](../transcripts/2026-06-27.vtt#L10189) **Is it a problem to already have miniconda installed?** No, it can stay; just do not unnecessarily mix conda with uv or pip in one project.
- [03:38:51](../transcripts/2026-06-27.vtt#L11884) **How do I move a project to a newer Python version with uv?** Use the uv Python upgrade command; it will try to sync the dependencies afterwards.
- [03:11:55](../transcripts/2026-06-27.vtt#L10464) **Can questions be taken during class and can the Windows setup be shown?** He will keep doubts for the end, plans a custom doubt assistant, and will record a Windows setup with Git Bash or Windows Terminal.
- [03:21:33](../transcripts/2026-06-27.vtt#L10894) **AI is becoming expensive; what is the view?** He agrees it is expensive and will get costlier, and points to his own videos on keeping usage cost down.
- [03:28:14](../transcripts/2026-06-27.vtt#L11269) **Which projects are industry level?** He shows a bank-style system with a FastAPI backend and several agents, and says at least five course projects will be of that kind.
- [03:55:46](../transcripts/2026-06-27.vtt#L12829) **How do you keep data safe in a RAG system?** Data can leak from the vector database or when chunks go to a hosted model; self-hosting the database and model avoids both.
- [04:12:05](../transcripts/2026-06-27.vtt#L13719) **Why do AI projects fail?** He says most fail because of data and unclear problem definition, not because of the AI model.
- [05:08:47](../transcripts/2026-06-27.vtt#L16769) **GitHub Copilot or Claude for development, and will Copilot Studio be covered?** He finds Claude Code better and points to his long Claude Code video; GitHub Copilot can be covered, Copilot Studio only if he gets access.
- [05:13:30](../transcripts/2026-06-27.vtt#L16994) **For a student's daily notes compared with outside data, is RAG needed?** For this volume plain LLM calls inside a small system are enough; RAG only if the text volume grows a lot. He said the use case would be covered in class.

## Assignments

- Install Python 3.10 or higher, uv and VS Code; Windows users install Git Bash or Windows Terminal.
- Re-practise the uv venv, activate, install and uv init steps from the recording; do not code along live.
- Look up what if __name__ == '__main__' means before the next class.
- Learn the OOP basics (classes, objects) and Python basics from his Python videos if these are new.
- Spend about twice the class time practising on your own.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:45:56](../transcripts/2026-06-27.vtt#L9054) | The recap says tools.py (a @tool decorator, TOOL_REGISTRY and a calculator with an injection check) was part of this class and asks learners to re-run it. | tools.py is never opened or run. He only says he has a message about defining tools that is a bit above the level for today and that he will share the code. Only get_current_time and a fake weather dictionary were shown. |
| [02:44:24](../transcripts/2026-06-27.vtt#L8969) | The recap lists OOPS.py as a resource of this class. | OOP is only listed as a prerequisite topic and he says he will share the code; no class, object or method code is shown. |
| [03:02:59](../transcripts/2026-06-27.vtt#L9949) | Duration is about 4.5 hours and the notes focus on teaching and a short Q&A. | The recording is about 5h20m. Teaching and job posts end near 03:01; the last 2h20m is mostly open question-and-answer, much of it career advice, which the notes cover only in a short table. |
| [02:27:26](../transcripts/2026-06-27.vtt#L7819) | The recap says every line of Python_foundamentals.py is captioned with the agent concept it becomes later and quotes a closing line. | The file is written live with plain explanations of variables, print, f-strings and if; the transcript shows no agent-vocabulary comments or closing line, so that text cannot be verified from the audio. |
| [02:13:25](../transcripts/2026-06-27.vtt#L7039) | The recap shows my-first-project as a plain scaffold whose main.py prints a hello message. | The project is made with uv init at 02:01:06 and then libraries such as FastAPI are added (02:18:04, 02:19:37); the repo copy has those dependencies in pyproject.toml. |
| [00:06:15](../transcripts/2026-06-27.vtt#L314) | Future classes wait a maximum of 5 minutes. | He says the session starts at 8 AM IST and he will not wait beyond about 8:05; this class started about 10 minutes late. |
| [03:35:14](../transcripts/2026-06-27.vtt#L11634) | The notes mention the handbook only as a Q&A row. | He promises to share the AI industry handbook the next day; the repo has AI_Industry_Handbook_2026.pdf at weekend level. |
| [05:20:34](../transcripts/2026-06-27.vtt#L17529) | The notes do not mention the doubt-solver custom GPT. | The class ends with him showing a ChatGPT doubt-solver assistant trained on his teaching and asking students to check they can open it. |

## About the recording

- No speech between 01:25:12 and 01:36:12 (break).
- Speech-to-text has many errors in names and terms (for example uv, Frankfurter), so exact words are unreliable.
- The student-notes link and repo URL are not spoken, so no URL is listed for them.
- Class started about 10 minutes late according to the instructor; the transcript opens at 00:00:05 with no gap.

---

← [Class 0: Course Induction, Platform Tour and Open Q&A](../classes/2026-06-21-course-induction-platform-tour-and-open-q-a.md) · [All classes](../classes/README.md) · [Class 2: Windows fix-up, Python refresher and first Pydantic](../classes/2026-06-28-windows-fix-up-python-refresher-and-first.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
