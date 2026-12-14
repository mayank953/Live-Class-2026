# Class 26 · Sat 10 Oct 2026 · Meridian AI: the problem, two role lenses, project setup

> The first project class: understand the company and its problem, view it as an AI engineer and as an FDE, then set up an empty project with uv, Git and a backend folder skeleton.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-10.vtt](../transcripts/2026-10-10.vtt) · **Recording:** 4 h 01 min · **Full notes:** [2026-10-10-meridian-ai-understanding-the-problem-setting-up-the-project.md](../notes/2026-10-10-meridian-ai-understanding-the-problem-setting-up-the-project.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Slides | Meridian AI course slides (web app) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Doc | Sample policy PDFs | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/sample_docs/aldermoor_procurement_policy.pdf) |
| Doc | commands.txt (class command list) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/commands.txt) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/commands.txt) |
| Doc | .env and .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.env.example) |
| Doc | requirements.txt and requirements-dev.txt | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/requirements.txt) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/requirements.txt) |
| Code | backend/api/main.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/main.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/main.py) |
| Code | API endpoints file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/endpoints.py) |
| Code | Agent tools file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/tools.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/agent/tools.py) |
| Code | Front-end package file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/frontend/package.json) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/frontend/package.json) |
| Transcript | `2026-10-10.vtt` | [open](../transcripts/2026-10-10.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-10.vtt) |
| Notes | `2026-10-10-meridian-ai-understanding-the-problem-setting-up-the-project.md` | [open](../notes/2026-10-10-meridian-ai-understanding-the-problem-setting-up-the-project.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-10-meridian-ai-understanding-the-problem-setting-up-the-project.md) |

## What was taught

The class opened with a slide deck on a fictional German machine builder, its four-department purchase checks, and why a plain chatbot or reminder emails do not fix it. It then showed the two features of Meridian AI (a document Q&A helper and a procurement audit helper), what the system does not do, and the stack. Two long sections followed on how an AI engineer and a forward deployed engineer would each approach the same project. After a break, the instructor set up a project from an empty folder: Git basics, uv, requirements files, pinned versions, .env and .gitignore, pyproject.toml and uv.lock, and a one-file-one-job backend skeleton with a first commit. The last hour was open student questions on interviews, versions, OCR, tables, and architecture choices.

## Main ideas

- Understand the company, its rules and its pain before opening an editor or picking a model.
- A good solution here is fast, uses the company's own documents, gives consistent answers, names its source, leaves a record, and keeps people in charge.
- Use RAG (search the documents first, then answer or say 'I don't know') instead of fine-tuning.
- Exact, checkable rules (such as the 5 percent exchange-rate check) belong in code, not in a prompt; the model handles judgment.
- An AI engineer builds and proves the system; a forward deployed engineer also studies the people, measures a baseline, pilots narrow and hands over.
- Secrets stay in .env and out of Git; .env.example shows the variable names only.
- Pin exact library versions and let uv.lock record what was installed; uv run uses the project environment without activation.
- Split code so each file does one job, and build in order: settings, exceptions, logger, then RAG, then agents, then the API.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:03:20](../transcripts/2026-10-10.vtt#L109) | Slides opened, plan to Diwali | Instructor shares the custom web slide deck and says the next few weeks will be GCP projects. |
| [00:06:34](../transcripts/2026-10-10.vtt#L259) | Two lenses: AI engineer and FDE | Explains why the project is taught from both roles and why it starts with the company, not the code. |
| [00:14:40](../transcripts/2026-10-10.vtt#L614) | The company and its purchases | Introduces the fictional machine builder, its suppliers, and what makes a purchase request hard to approve. |
| [00:17:40](../transcripts/2026-10-10.vtt#L714) | Live app demo | Uploads a policy PDF into the running app and asks a grounded question about revenue. |
| [00:20:48](../transcripts/2026-10-10.vtt#L864) | Four checks and the people involved | Covers the risk, tax, finance and CFO checks in order, their thresholds, and the four user roles. |
| [00:31:43](../transcripts/2026-10-10.vtt#L1304) | Why the problem is bigger than it looks | Shows one order waiting in four inboxes, hidden rules, inconsistent answers, and why simple fixes fall short. |
| [00:44:06](../transcripts/2026-10-10.vtt#L1829) | Two helpers, one application | Demos the document helper (import VAT answer) and explains the audit helper and its written decision rules. |
| [00:50:22](../transcripts/2026-10-10.vtt#L2149) | Scope and real client example | Explains what the system does not do and shows a phase plan from a real client project. |
| [01:15:59](../transcripts/2026-10-10.vtt#L3054) | AI engineer view | Six steps: problem, jobs, tools, build smallest first, check known answers, watch time and cost. |
| [01:31:47](../transcripts/2026-10-10.vtt#L3814) | FDE view | Observe people, measure a baseline, system prepares and people decide, start narrow, respect privacy and cost, hand over. |
| [01:58:24](../transcripts/2026-10-10.vtt#L4909) | Project setup starts | Starts VS Code and a commands file, then explains project file types, .env, Git and installing uv. |
| [02:11:06](../transcripts/2026-10-10.vtt#L5554) | uv init and front end versus back end | Creates the meridian-ai folder with uv init (Python 3.12), then shows the front end failing when the back end is stopped. |
| [02:20:18](../transcripts/2026-10-10.vtt#L6029) | Requirements files and pinned versions | Explains requirements.txt versus requirements-dev.txt, why versions are pinned, and installs with uv add. |
| [02:46:58](../transcripts/2026-10-10.vtt#L7394) | pyproject.toml, uv.lock and uv run | Shows what uv created, runs a version check with python and with uv run python, and fails an import of a library not in the project. |
| [02:56:03](../transcripts/2026-10-10.vtt#L7934) | Backend map and skeleton | Explains the backend folders, who may call whom, build order, then creates the folders and empty files with mkdir -p and touch. |
| [03:08:27](../transcripts/2026-10-10.vtt#L8544) | Open student questions | Doubts on requirements versus toml, version choice, interview questions, multilingual OCR, PDF tables, UI choice, and architecture decisions, ending at 04:00:40. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:20](../transcripts/2026-10-10.vtt#L109) | Meridian AI course slides (web app) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Main teaching deck for the whole class; the instructor says it runs as a web app and promises to share a PDF later. |
| [00:16:10](../transcripts/2026-10-10.vtt#L664) | Sample policy PDFs | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | Shown as the kind of documents the system will index; the other sample PDFs (annual report, tariff schedule, accounting policy) sit in the same folder. |
| [00:17:40](../transcripts/2026-10-10.vtt#L714) | Meridian AI app running locally | not in the repo | Uploads the annual report PDF, asks a question, then later asks about import VAT and a cricket question that returns 'I don't know'. |
| [00:47:14](../transcripts/2026-10-10.vtt#L1999) | Procurement audit tab | not in the repo | Runs an audit with a wrongly quoted EUR to JPY rate and shows the CFO memo flagging a large rate variance. |
| [00:51:53](../transcripts/2026-10-10.vtt#L2239) | Client phase plan dashboard | not in the repo | Shows a real client project's phased plan and sign-off dashboard to explain why scope is defined first; client details not recorded here. |
| [01:34:50](../transcripts/2026-10-10.vtt#L3954) | Instructor's FDE role video | not in the repo | Points learners to his one-hour video on the FDE role and interview process; no link is spoken in the transcript. |
| [02:00:08](../transcripts/2026-10-10.vtt#L4994) | commands.txt (class command list) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/commands.txt) | Instructor creates a command list in VS Code and pastes each command into it to share later; the repo copy is the finished version. |
| [02:01:46](../transcripts/2026-10-10.vtt#L5069) | .env and .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | Creates .env for the Gemini key and copies .env.example as the template that goes to Git. |
| [02:20:18](../transcripts/2026-10-10.vtt#L6029) | requirements.txt and requirements-dev.txt | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/requirements.txt) | Walks through pinned libraries and installs them with uv add; the dev file (meridian-ai-learner:requirements-dev.txt) adds pytest and httpx. |
| [02:37:35](../transcripts/2026-10-10.vtt#L6939) | Meridian AI learner repository | [github.com](https://github.com/mayank953/meridian-ai-learner) | Shown as the complete working code that will be used later to reach GCP; he says the starter files were copied from it. |
| [02:49:58](../transcripts/2026-10-10.vtt#L7574) | libcheck.py version check | not in the repo | Small script written live that prints Python, FastAPI and LangChain versions; not found in the repo file list. |
| [02:56:03](../transcripts/2026-10-10.vtt#L7934) | backend/api/main.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/main.py) | Opened to show the app creation file in the backend map. |
| [02:59:04](../transcripts/2026-10-10.vtt#L8104) | API endpoints file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | Scrolled to show the health, status, agent and RAG routers and the cached agent build on first audit request. |
| [02:59:04](../transcripts/2026-10-10.vtt#L8104) | Agent tools file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/tools.py) | Opened to show the ask-LLM, sanctions-list and credit-score tools and their prompts. |
| [03:46:20](../transcripts/2026-10-10.vtt#L10994) | Front-end package file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/frontend/package.json) | Shown to answer a student: the front end is React and TypeScript with its own packages, so it is not in the Python requirements. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:03:20](../transcripts/2026-10-10.vtt#L109) **Do projects in industry use LangGraph or LangChain?** Either can be used; this project uses LangChain because it has been covered, and LangGraph is coming later.
- [00:37:54](../transcripts/2026-10-10.vtt#L1539) **Will the model be fine-tuned on the documents?** No. The project uses a RAG approach, with answers grounded in the retrieved documents.
- [00:40:57](../transcripts/2026-10-10.vtt#L1694) **How will answers stay consistent when a model can vary between runs?** By grounding: the model is told to answer only from what is found in the documents, and exact rules live in code.
- [00:39:27](../transcripts/2026-10-10.vtt#L1604) **Is a forward deployed engineer the same as an AI business analyst?** Not quite; the instructor calls it an AI engineer plus consultant who thinks like a CTO about the wider effect of the system.
- [00:45:43](../transcripts/2026-10-10.vtt#L1904) **What happens when several people upload the same document?** A hash check will be added so duplicate uploads do not create extra embeddings.
- [01:50:35](../transcripts/2026-10-10.vtt#L4634) **Can someone new to AI become an FDE directly?** Possible but a long road; it sits on top of AI engineering, so a technical background is expected.
- [02:21:50](../transcripts/2026-10-10.vtt#L6114) **Why is there a separate requirements-dev file?** Test tools such as pytest should not ship to the live server, so production uses requirements.txt and development adds the dev file.
- [03:08:33](../transcripts/2026-10-10.vtt#L8559) **If pyproject.toml has the dependencies, why keep requirements.txt?** It is not strictly needed; it is kept for convention and to bridge the older pip habit to uv.
- [03:14:23](../transcripts/2026-10-10.vtt#L8904) **How do we know which exact versions to pin?** Versions are settled during development when conflicts are fixed, then frozen at the end; nobody memorises them.
- [03:18:08](../transcripts/2026-10-10.vtt#L9154) **Interview question: files land in a local folder and must go into a database with no duplicates. What is the fastest approach?** A queue-based design (for example Celery or Kafka-style queues) is the expected answer; read up on it.
- [03:28:31](../transcripts/2026-10-10.vtt#L9759) **Will code formatters such as Black or Ruff be used?** Not in this project; they can be used but the focus is on the core teaching.
- [03:33:01](../transcripts/2026-10-10.vtt#L10054) **How do we handle document versions without re-embedding the whole document?** Deferred to a later project; options include metadata and chunk-level updates.
- [03:34:53](../transcripts/2026-10-10.vtt#L10184) **How to handle multilingual and handwritten supplier documents?** Use OCR first to get text into the system; OCR packages exist for other languages.
- [03:45:22](../transcripts/2026-10-10.vtt#L10914) **Why is there no Streamlit or UI library in the project?** The front end is React in a separate folder, so it does not appear in the Python requirements.
- [03:47:09](../transcripts/2026-10-10.vtt#L11039) **How should complex PDF tables be extracted?** For a few tables, handle them with an AI tool or skip them; mark complex tables and keep them out of the RAG input.
- [03:53:43](../transcripts/2026-10-10.vtt#L11419) **How do I justify choices like the vector database or embedding model in an architecture interview?** Tie each choice to requirements such as scale, cost, security and intelligence; this comes mostly from experience.

## Assignments

- Go through the shared repository code before the next class.
- Create a GCP account (free trial) and get a Gemini API key.
- Install Git, uv, Python 3.12, an editor and Node.js 20 or newer.
- Recreate the project from an empty folder using the commands in commands.txt.
- Revise virtual environments versus environment variables if unclear (use his Python video or his GPT assistant).

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [04:00:40](../transcripts/2026-10-10.vtt#L11824) | Duration about 3 hours, and Q&A highlights are mostly short answers from the teaching part. | The recording runs about 4 hours. The last 50 minutes (from 03:08:27) are open student questions on interviews, version choice, OCR, PDF tables, document versioning and architecture decisions, which the notes largely leave out. |
| [00:03:20](../transcripts/2026-10-10.vtt#L109) | The plan lists specific dates: about 10, 11 and 17 October for this project, then 18, 24, 25 October and 31 October and 1 November. | No dates are spoken. He only says some GCP projects will run until Diwali, that this project should take about 3 sessions, and (at 03:28:05) that tomorrow will also stay local, not GCP. |
| [01:30:09](../transcripts/2026-10-10.vtt#L3739) | The audit agents are drawn as three specialists feeding one memo, with no comment on the pattern. | He says the project uses a sequential or fan-out multi-agent pattern and admits he is not sure which, to be checked. |
| [01:28:39](../transcripts/2026-10-10.vtt#L3649) | Live rates come from the Frankfurter exchange-rate service. | The transcript only has a garbled 'Frankfurt area' when he recalls the tool name; the notes' spelling is a reasonable reading but not confirmed in class. |
| [02:11:06](../transcripts/2026-10-10.vtt#L5554) | The notes present uv init, requirements, skeleton and first commit as a clean sequence. | He actually creates the folder and runs uv init at 02:11:06, then again at 02:36:01 on a clean mkdir, after talking through Git, front end and back end; he also clones the learner repo at 02:17:17 to copy starter files. |
| [00:17:40](../transcripts/2026-10-10.vtt#L714) | The live demo examples are import VAT and a cricket question. | The first demo is an annual report upload and a revenue question at 00:17:40; the VAT and cricket examples come later at 00:45:43 and 01:20:44. |
| [01:09:50](../transcripts/2026-10-10.vtt#L2749) | No mention of the break, the coupon distraction, or the audio problem. | A 7-minute break at 01:09:50, a Claude credits and coupon interruption from 01:52:08 to 01:56:51, and a microphone fix at 03:41:30. |

## About the recording

- Transcript starts at 00:00:10 and ends at 04:00:40 with the instructor saying goodbye, so it looks complete.
- Gap of about 8 minutes between 01:01:29 and 01:09:50 is the break.
- Speech-to-text is noisy: company name appears as Aldermore or similar (repo files spell it Aldermoor), library names and some Hindi phrases are garbled.
- From 03:08:30 the transcript tags student speakers; before that, student questions are folded into the instructor's lines.

---

← [Class 25: Multi-agent patterns in LangChain, then Meridian AI intro](../classes/2026-10-04-multi-agent-patterns-in-langchain-then-meridian.md) · [All classes](../classes/README.md) · [Class 27: Meridian AI: settings, errors, logging and RAG theory](../classes/2026-10-11-meridian-ai-settings-errors-logging-and-rag.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
