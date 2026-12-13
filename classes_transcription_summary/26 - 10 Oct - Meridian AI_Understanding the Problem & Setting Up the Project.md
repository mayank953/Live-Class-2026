# 🏭 Class: Meridian AI: Understanding the Problem & Setting Up the Project
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 10 October 2026
**Meridian Repo:** https://github.com/mayank953/meridian-ai-learner  
**Meridian Presentation:** https://meridian-ai-course.netlify.app/

---

## 📰 Quick Updates
- 🚀 **The first end-to-end project starts today: Meridian AI.** It will be built locally first, then deployed to Google Cloud.
- 🗓️ **Plan until Diwali:** about three GCP projects. Roughly 10, 11 and 17 October for this one; 18, 24 and 25 for the second; 31 October and 1 November for the third, which includes a project for learners to build.
- 🧭 **After that:** LangGraph, then frameworks such as ADK and AutoGen taught directly through projects. The target is 7 to 10 projects on your CV, if you put in the effort.
- ☁️ **Create a GCP account** (the free trial gives $300 for 90 days).
- 📑 **The slides are a custom web application.** Mayank planned to share them (likely as a PDF).
- 🎥 **Recordings:** if one won't play, clear your browser cache or try Brave, then email with the recording details.

---
## Resources for the class
- Meridian AI repository and presentation (links above)
- Sample documents (procurement policy, tariff schedule, accounting policy, annual report) and the command list
- Mayank's one-hour video on the Forward Deployed Engineer role and its interview process
- Mayank's Python crash course on YouTube, and **Mayank GPT** for basic questions
---

## 🧭 How This Project Is Taught

Recent classes covered multi-agent systems and MCP in LangChain. Now comes the project, taken **from a bare folder** so you understand why each file and technology is needed.

It isn't pure line-by-line coding: the complete, working code has already been shared, and you are expected to have gone through it.

The project is viewed through **two lenses**:

| Lens | Focus |
|---|---|
| **AI Engineer** | Turning a problem into a working, tested AI system |
| **Forward Deployed Engineer (FDE)** | Understanding the people and company, and turning the system into daily use |

The order of the class:

```mermaid
flowchart LR
    A["🏢 The company"] --> B["❓ The problem"]
    B --> C["🧩 What we build"]
    C --> D["👷 AI engineer view"]
    D --> E["🤝 FDE view"]
    E --> F["💻 Project setup"]
```

---

## 🏢 Meet Aldermore Industries

A **fictional** company, made to closely resemble real ones. Every person, figure and document in the project is invented for learning.

- A machine builder whose machines **pack bottles and boxes**
- Headquartered in **Hamburg, Germany**, with more than **40 subsidiaries**
- **Buys from around the world:** servo motors, controllers, sensors, steel, food-grade chemicals and packaging material

**The pattern that matters:** many suppliers, strict internal rules, and documents that hold the answers. These are internal documents, so uploading them to a public chatbot is a **data security risk**.

### A Purchase Request

A request carries details such as vendor, item, total cost, origin, destination, FX rate, cost centre and requester. What makes it demanding:

- A **foreign supplier:** is trade with them allowed? Are there laws or sanctions?
- **Crossing a border:** import VAT and customs duty apply.
- A **large amount** (for example €480k) needs senior approval.
- **Another currency:** is the quoted exchange rate fair?

### Nothing Is Paid Until It Is Checked

```mermaid
flowchart LR
    R["📝 Request"] --> A["⚠️ Risk &<br/>compliance"]
    A --> B["💶 Tax &<br/>treasury"]
    B --> C["📊 Finance &<br/>control"]
    C --> D["👔 CFO<br/>decision"]
    D --> P["💸 Payment"]
```

The checks run in this order. The CFO decision and payment are **last, never first**.

| Department | Rules |
|---|---|
| **Risk & compliance** | Screen the supplier against sanctions lists. Credit score **75+** is low risk; **50–74** needs a deposit or letter of credit; **below 50** escalates to the CFO |
| **Tax & treasury** | German import VAT of **19%**; customs duty by tariff code; quoted exchange rate within **5%** of the market rate |
| **Finance & control** | Capital expense (CapEx) or running cost (OpEx). Above **€250k** the department head also signs |
| **CFO** | Above **€1 million**, the CFO and management board are involved |

### Who Uses the System

| Person | What they do |
|---|---|
| **Buyer** (someone at Aldermore making a purchase, not the supplier) | Pastes a purchase request and reads the audit memo |
| **Policy owner** | Uploads policy documents and sees where answers come from |
| **Anyone** | Asks what a policy says, in plain English |
| **Developer / IT** | Watches the system, changes and logs |

The front end is deliberately simple. The aim is a practical system, not a feature-rich one.

---

## ❓ Why the Problem Is Bigger Than It Looks

> Don't jump from a problem statement straight to an AI coding tool. Understand the problem first.

**One order, four inboxes:** a €480k request waits for risk, then tax, then control, then the CFO, and payment goes out **days later**.

| Pain point | What happens |
|---|---|
| **Slow** | Each department checks in turn and requests wait in inboxes |
| **Rules are hidden** | Payment terms, approval limits and tax rules live in long PDFs |
| **People differ** | Two people can give two answers to the same question |
| **No record** | An auditor asks why it was approved and nobody remembers |

### What a Miss Can Cause
- Paying a **sanctioned supplier**
- Treating an **asset as a running cost**
- Accepting an **off-market exchange rate**
- Having **no trail** to explain a decision

### Why the Obvious Fixes Fall Short

| Fix | What it helps | What it leaves open |
|---|---|---|
| **Reminder emails** | A little speed | Rules stay hidden, answers still differ |
| **Shared folder of PDFs** | Rules become findable | Someone still has to read and apply them |
| **General chatbot** | Fast, fluent answers | Never saw Aldermore's documents, can't check a sanctions list |
| **Fixed code only** | Consistency | Can't read PDFs or judge whether a supplier looks risky |

### A Useful Mental Model

**A model on its own is a brilliant new hire on day one:** smart, but it has never seen your files and can't pick up the phone.

- **Never seen your files** → build a system around it that works from the documents, even when they grow to gigabytes or thousands of pages.
- **Can't pick up the phone** → give it **tools**, small functions that look something up or calculate.

### What a Good Solution Must Do
- Be **fast**
- Use **Aldermore's own documents**
- Be **consistent:** the same input gives the same answer
- **Name its source** so anyone can verify it
- Leave a **written record**
- **Keep people in charge:** the system prepares, people decide

Consistency comes from **grounding**: the model is told to answer only from what it finds in the documents. The project uses **RAG, not fine-tuning**.

---

## 🧩 What We Are Building: Two Helpers, One Application

```mermaid
flowchart TD
    M["🏭 Meridian AI<br/>procurement intelligence"]
    M --> D["📄 Document helper<br/>upload PDFs, ask questions"]
    M --> A["🔎 Audit helper<br/>paste a request, get a memo"]
```

### 1. The Document Helper

Upload company policy PDFs, then ask questions in plain English. It uses **contextual compression and multi-query RAG**.

Live examples from class:
- *"What is the import VAT?"* → Germany charges 19% on customs value plus duty; intra-EU B2B supplies with a valid VAT ID are zero-rated under the reverse charge mechanism.
- *"Who won the last cricket World Cup?"* → **"I don't know"** based on the provided context.

Duplicate uploads will be handled with a **hash check**, to avoid creating unnecessary embeddings.

### 2. The Audit Helper

```mermaid
flowchart TD
    R["📝 Purchase request"] --> A["⚠️ Risk & compliance<br/>sanctions list, vendor credit score"]
    R --> B["💶 Tax & treasury<br/>tax and duty calculator, live FX check"]
    R --> C["📊 Finance & control<br/>asset vs running cost"]
    A --> M["🧾 CFO memo<br/>reads three reports, writes one decision"]
    B --> M
    C --> M
```

### Decisions Follow Written Rules

The outcome depends on **keywords in the specialist reports**, not on the model's mood.

| Outcome | When |
|---|---|
| 🔴 **Rejected** | A report contains a red alert, such as a sanctioned supplier |
| 🟠 **Conditional hold** | An FX error (quoted rate more than 5% off market) or a treasury hold |
| 🟢 **Approved to pay** | All three reports are clear; the memo confirms cost centre and ledger account |

### Three Audits to Run

| Request | Result |
|---|---|
| 20 spare servos | Approved to pay |
| 200 PLC controllers, €480k, wrong quoted rate (high credit risk, above €250k) | Conditional hold: FX alert |
| The same order from a sanctioned supplier | Rejected |

In the demo, a EUR→JPY rate quoted at **63.5** against a market rate of about **177** was flagged as a severe FX breach (about 64% variance). The memo asked group treasury to investigate and fix it within 48 hours.

### A Day in the Life
The administrator uploads four policy PDFs → a buyer asks about payment terms (answer: **net 45**) → a €480k order is submitted for audit → a memo with a decision goes up for sign-off. All within one working day.

---

## 🚧 Scope: What the System Does Not Do

Defining scope matters. Mayank described a current client project where agreeing deliverables and non-deliverables took weeks, and where work is now split into **phases with client sign-off**.

| Limit | Detail |
|---|---|
| **Model general knowledge** | 4 of the 5 checks rely on it. A real company would connect real sanctions, credit and tax sources. Only the exchange rate uses live data |
| **Separate features** | Uploaded documents do **not** feed the procurement audit, so nobody can upload a file to sway a decision |
| **AI wording** | Can change between runs; a person reviews important decisions |
| **No sign-in** | Anyone can use it, so use only the fictional documents. Login and roles can be added |
| **Upload history** | Held in memory; reset when the server restarts |
| **Text PDFs only** | A scanned image has no text until text recognition is applied |

This is a **V0** that can be extended.

### How It Fits Together

```mermaid
flowchart LR
    UI["🖥️ Web page<br/>four tabs"] --> S["⚙️ Backend server"]
    S --> DH["📄 Document helper"]
    S --> AH["🔎 Audit helper"]
    DH --> L["🧠 AI model"]
    AH --> L
    DH --> ST["🗄️ Stored documents"]
```

**Stack:** Python, FastAPI, React, Docker, Google Cloud, GitHub, **Gemini** as the model and **LangChain** as the toolkit. A local vector database first, then one on GCP.

**Interview tip:** "I built it with FastAPI, Docker and React" is weak. Start with the company, its problem and your approach.

---

## 👷 The AI Engineer View: From Problem to Working System

An AI engineer **designs, builds, tests and ships** the AI part of a system and proves that it works.

| | |
|---|---|
| **Owns** | Model calls, prompts, tools and retrieval |
| **Asks** | Is it correct? Is it safe? Can we test it? What will it cost? |
| **Delivers** | A working service that is tested, logged and packaged |
| **Measures** | Accuracy, speed, cost and how often a person has to step in |

### The Six Steps

```mermaid
flowchart LR
    P["1. Problem"] --> J["2. Jobs"]
    J --> T["3. Tools"]
    T --> B["4. Build<br/>smallest first"]
    B --> V["5. Verify against<br/>known answers"]
    V --> W["6. Watch time,<br/>cost and errors"]
```

### 1. Start With the Problem, Not the Model

> Make the checks faster, make them consistent, and leave a written record, without taking the decision away from people.

Every part of the project must serve this sentence. If it doesn't, it isn't built. Starting with "I'll use Claude/OpenAI" is where many people fail.

### 2. Break It Into Six Jobs

| Job | Tool |
|---|---|
| Find the right rule | Search documents by meaning (**RAG**) |
| Check from several angles | **Agents**: specialists with their own tools |
| Decide by written rules | Keywords that lead to one of three outcomes (`prompts.py`) |
| Keep it trustworthy | Logs, clear errors, limits and tests |
| Let people use it | Front end and APIs |
| Reach other people | Package and put online (Dockerfile, deployment) |

### 3. One Job, One Tool (Not One Giant Prompt)

| One giant prompt | One tool per job |
|---|---|
| Hard to test and costly | Each part is tested alone |
| A failure could be anywhere | A problem has an address |
| Every question carries everything | Parts are replaceable and sources stay visible |

### Search First, Then Answer

```mermaid
flowchart LR
    D["📄 Documents"] --> C["✂️ Split into pieces"]
    C --> S["🔎 Search by meaning"]
    S --> T["Top 3 pieces"]
    T --> M["🧠 Model writes from them<br/>or says 'I don't know'"]
```

Pasting every document into the model is slow, costly and hides the source. Searching first is fast, focused and keeps the source visible. This is **Retrieval-Augmented Generation (RAG)**.

### Exact Rules in Code, Judgment for the Rest

If a rule is exact and checkable, put it in ordinary code, not in a prompt:

```python
# Illustration of the rule described in class
variance = abs(quoted_rate - market_rate) / market_rate
if variance > 0.05:
    flag = "FX ALERT: variance exceeds 5%"
```

- **In code:** the FX variance check, removing email addresses, masking card numbers (guardrails for PII).
- **For the model:** is this supplier risky? Is this item a lasting asset or a running cost?

Knowing which is which is the skill.

### 4. Build the Smallest Working Thing First

Start file by file, and keep it running at every step:

1. A **notebook** sketch: does the idea work at all?
2. A **function:** clear input, clear answer
3. A **named file:** one file, one job
4. **Settings** kept outside the code
5. A **safety layer:** logs, errors, tests

### 5. Check Against Known Answers

Write tests for facts you are sure of (such as the VAT rate) so they never get messed up. The project has **17 automated tests**.

### 6. Watch Three Things

| Risk | Detail |
|---|---|
| **Time and cost** | An audit took roughly **70–150 seconds** and many model calls in testing. Cap it |
| **Confident mistakes** | A model states a wrong thing as fluently as a right one (hallucination), so a person reads the result |
| **Rules hidden in text** | The final decision rule here lives in a prompt. A production system checks the keyword **in code** |

---

## 🤝 The FDE View: From Working System to Real Use

A **Forward Deployed Engineer** works **inside the customer's organisation** to turn a working system into daily use, starting from the people, the process and the constraints.

- **Asks:** What do you do today? What data exists? What will you trust?
- **Delivers:** the system in daily use, plus a handover the team can run
- **Measures:** time saved, adoption and trust

Mayank describes the role as an **AI engineer plus consultant** (not a business analyst), a kind of **mini-CTO**. It overlaps heavily with AI engineering and is still evolving.

### The Six Steps

```mermaid
flowchart LR
    A["1. Observe<br/>people"] --> B["2. Measure the<br/>baseline"]
    B --> C["3. Define roles"]
    C --> D["4. Connect real<br/>data sources"]
    D --> E["5. Pilot narrow"]
    E --> F["6. Hand over"]
```

### Start With People

Sit with a buyer, a tax specialist and a controller and ask them to **show you what they did yesterday**. Follow the real path, not the one on the process chart:

- Which step holds the order longest?
- What comes back, and who sent it back?
- Which questions are repeated that the system could not answer?

### Measure the Baseline First
- Days from request to payment
- Handoffs between people
- Requests sent back to the buyer
- Decisions nobody can explain later

Without a baseline, "it feels faster" is only an impression. With one, the result is a number.

### Who Does What

| System prepares | People decide |
|---|---|
| Looks up the rules | Approve the payment |
| Runs the checks | Resolve holds |
| Writes the memo | Handle what the rules don't foresee |
| Records every step | Own the policy and change the rules |

### Find Where the Real Information Lives

| In this demo | In a real deployment |
|---|---|
| Sanctions list: answered from model memory | Real sanctions source |
| Tax and tariff table: model memory | Agency data and company policy documents |
| Exchange rates: **live** | Live data |

**A grounding example:** the audit estimated **0%** customs duty on a Japanese PLC controller from general knowledge, while the company's tariff schedule said **2.2%**. An FDE asks the tax team which is right and connects the audit to the document that holds the answer.

### Start Narrow, Then Widen

One slice, one category, one team and a few real users, early, even if rough. Watch how they actually use it, fix, measure against the baseline, and **widen only with evidence**.

### Respect the Customer's Rules
- **Privacy:** email addresses and card numbers are redacted by guardrails.
- **Access:** the demo has no sign-in; a real deployment needs sign-in and approval that security accepts.
- **Cost:** some cloud parts bill by the hour even when idle. Agree a budget, set an alert and know how to switch everything off.
- **Record:** every audit leaves one.

Before leaving, the customer's team must be able to run the system, change a prompt, read the logs and switch everything off.

### Two Lenses, One Project

| | AI Engineer | FDE |
|---|---|---|
| **Starts from** | A defined problem and some data | People, process and constraints |
| **Main question** | Does it work, and can we prove it? | Will people use it and trust it? |
| **Spends time on** | Prompts, tools, retrieval, tests | Observation, data access, rollout, adoption |
| **Delivers** | A tested working system | A system in daily use, plus handover |
| **Success** | Correct, fast, affordable | A measured gain against the baseline |

Someone new to AI can become an FDE, but it's a long road: it sits on top of AI engineering and needs a solid technical base.

---

## 📂 Project Setup: Words and Folders

A project is a folder with several kinds of files:

| Kind | Example | How to treat it |
|---|---|---|
| **Code** | `retrieval.py` | Instructions; change carefully |
| **Data** | Sample PDFs | Replaceable with your own documents |
| **Settings** | Configuration | Values that change behaviour; change values, not logic |
| **Secrets** | `.env` (API keys) | **Never** put them in Git |
| **Settings template** | `.env.example` | Names only, no real values; pushed to Git |
| **Shopping list** | `requirements.txt` | Libraries needed |
| **Automation** | Deployment scripts | Run automatically (GitHub Actions for CI/CD later) |
| **Documentation** | `README` | Explanation for people; keep it current |
| **Generated files** | `.venv/` | Never edited, never saved in Git |

**Secrets and generated files stay out of Git.** In deployment, secrets go in a secret manager.

---

## 🧰 Git, GitHub and the Tools

- **Git** is a version control system: the core technology, with no built-in web platform. It was created by **Linus Torvalds**.
- **GitHub, GitLab and Bitbucket** are platforms built around Git.
- Git keeps version history even if you never push anywhere.

| Word | Meaning |
|---|---|
| **Working folder** | Your files as they are now |
| **Commit** | A saved set of changes with a note |
| **Repository** | The full history, with branches for separate lines of work |
| **GitHub** | A website that stores repositories so people can share them |
| **Fork** | Your own copy of someone else's repository |

```bash
git add -A
git commit -m "your message"
git push
```

### What You Need Installed

| Tool | Purpose |
|---|---|
| **Python 3.12** | Runtime (anything 3.10+ was said to work; the project requires 3.12+) |
| **uv** | Package and project manager |
| **Git** | Version control |
| **Editor** | VS Code or similar |
| **Node.js 20+** | For the front end |
| **Gemini API key** | Model access |

```bash
git --version
uv --version
uv python install 3.12
```

The install command for uv differs by operating system (macOS, Windows, or Homebrew); use the one in the class command list.

---

## ⚡ uv: Creating the Project

**The older routine:** create a virtual environment, activate it, then `pip install`. It is easy to forget a step, and a new terminal leaves you outside the environment. **uv** manages the Python version, environment and packages in one tool, with fewer steps and more speed.

```bash
mkdir meridian-ai
cd meridian-ai
uv init --python 3.12
```

uv creates `pyproject.toml` (project name, version, required Python and dependencies) and `.python-version` (pins 3.12).

Then copy in the starter files: sample documents, `.env`, `.env.example`, the requirements files and the command list.

### Two Requirements Files

| File | Contains | Used for |
|---|---|---|
| `requirements.txt` | What the app needs to run (19 packages) | Production |
| `requirements-dev.txt` | `-r requirements.txt` plus `pytest` and `httpx` | Development and testing |

The live server shouldn't carry test tools. Companies typically keep several environments: dev, test, UAT and production.

### Why Pin Exact Versions

AI libraries change fast and can break each other. Without a pin, a project can work on your laptop today and fail on a colleague's machine or the deployed server tomorrow. This matters even more once it is containerised with Docker.

```bash
uv add -r requirements.txt
uv add --dev pytest==8.4.2 httpx==0.28.1
```

### The Libraries

| Library | Why |
|---|---|
| FastAPI and its server | The web service |
| `requests` | Live exchange-rate calls |
| `pydantic`, `pydantic-settings` | Validate requests; read settings from `.env` |
| `python-multipart` | Receive uploaded files such as PDFs |
| `langchain`, `langchain-core` | Agents, middleware, prompts and tools |
| `langgraph` | The engine under `create_agent`; no graph code is written here |
| LangChain community and text splitters | PDF loading and splitting for RAG |
| `langchain-google-genai`, `langchain-google-vertexai` | Gemini and Vertex AI |
| `chromadb`, `langchain-chroma` | Local vector store |
| Google Cloud Storage client | File storage on GCP (like AWS S3) |
| `pypdf` | Extract text from PDFs |

### Three Things uv Creates

| Item | What it is |
|---|---|
| `pyproject.toml` | What you **asked for** (the project's shipping list) |
| `uv.lock` | Exactly what was **installed**: 157 packages and versions, about 4,000 lines. Never edit it |
| `.venv/` | The private environment, about 590 MB. Delete it any time; `uv sync` rebuilds it from the lock file |

Sharing `pyproject.toml` and `uv.lock` gives others the same setup, so `.venv` never goes to GitHub.

### Running Code Inside the Environment

```bash
uv run python libcheck.py
```

`uv run` finds the project's environment (searching upwards for `pyproject.toml`), so there is nothing to activate. The demo script printed the Python, FastAPI and LangChain versions:

- With plain `python`, the machine's own, older libraries were used.
- With `uv run python`, the project's versions (Python 3.12) were used.
- Importing a library installed globally but not in the project (CrewAI) failed, proving the isolation.

| Problem | Fix |
|---|---|
| `uv: command not found` | Reinstall, then close and reopen the terminal |
| `No module named fastapi` | You ran plain `python`; use `uv run` |
| Python version error | Make sure 3.12 is installed, restart the editor |
| Slow first install | AI packages are large |
| Download fails | Check network or proxy and rerun |

---

## 🔐 Settings Live Outside the Code

- **`.env.example`:** a template with variable names and no real values, saved in Git so others know what's required.
- **`.env`:** your copy with real values (such as the Gemini key), **never** saved in Git. The program reads them as environment variables.

```bash
cp .env.example .env
```

Add `.venv`, `.env` and logs to `.gitignore`.

> `.venv` is a **virtual environment**; `.env` is a file of **environment variables**. Don't confuse them.

---

## 🖥️ Front End, Back End and API

| Term | Meaning |
|---|---|
| **Front end** | What you see in the browser (React here; plain HTML also works) |
| **Back end** | The real work on a server (Python and FastAPI) |
| **API** | A menu of web addresses, each doing one job, e.g. `POST /api/rag/ask` |
| **JSON** | The data format; it looks like a Python dictionary |
| **Dependency** | Code someone else wrote, installed from the internet |
| **Import** | Using code from another file or package |
| **Module / package** | A Python file / a folder of modules with `__init__.py` |

**Demo:** with the back end stopped, the page still loaded, but asking a question failed. The request left the browser for the server and got no answer, which shows the two are separate.

---

## 🗂️ Project Structure: One File, One Job

### Why Not One Big File?

| Problem with one file | How splitting solves it |
|---|---|
| Things are hard to find | The file name tells you where to look |
| One change breaks another | You know which file changed |
| Hard to test | Parts are tested alone, without the internet |
| Copy-pasted code drifts apart | A function is written once and reused |
| People clash, and it's scary to read | Work on and read one small file at a time |

### The Backend Map

```text
backend/
├── api/         main.py, endpoints, schemas          (the web server)
├── agent/       agents, tools.py, prompts.py, middleware
├── rag/         llm.py, embeddings, vector store, document store,
│                ingestion, retrieval
├── config/      settings.py
├── logger/      logging
└── exception/   error handling
tests/
```

*File names not spelled out in class are descriptive; check the repository for exact names.*

| Question | Where it goes |
|---|---|
| Where does the tax prompt go? | `agent/prompts.py` |
| Where does the Gemini call go? | `rag/llm.py` |
| Where do web addresses go? | `api/` endpoints |
| Where do settings come from? | `config/settings.py` |
| Where does logging go? | `logger/` |

### What's Inside
- **Endpoints:** health and status, the agent (audit) routes, RAG query and document upload. An `lru_cache` builds the agent on the **first audit request**, not at server start.
- **Tools:** `ask_llm`, sanctions-list check (US OFAC SDN, EU, UK), vendor credit score and others. Search or MCP could be added.

### Who May Use Whom

```mermaid
flowchart TD
    API["API (web layer)"] --> AG["Agent"]
    API --> RAG["RAG"]
    AG --> RAG
    AG --> SH["Shared: config, logger, exceptions"]
    RAG --> SH
    API --> SH
```

The agent can use RAG, but **RAG never uses the agent**.

### Build Order

Each step uses only what already exists, so every step runs:

1. **Backbone:** config settings → exceptions → logger
2. **Documents:** LLM, embeddings, vector store, document store, ingestion, retrieval
3. **Audit:** tools, prompts, middleware, agents
4. **Server:** schemas, endpoints, main
5. **Tests**

### Creating the Skeleton

```bash
mkdir -p backend/{api,rag,agent,config,logger,exception} tests
touch backend/__init__.py backend/{api,rag,agent,config,logger,exception}/__init__.py
```

- `mkdir -p` creates a folder and any missing parents.
- `__init__.py` makes a folder a **Python package**, so you can write `from backend.agent import ...`. `tests` doesn't need one.
- The class placed **24 empty files** as a starting point; more can be added. In practice, you create files as they are needed.

This is **boilerplate**: once you've done it on a first project, it takes minutes.

```bash
echo "logs/" >> .gitignore
git init
git add -A
git commit -m "Project skeleton"
```

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Problem, two lenses,<br/>project setup"] --> B["🔜 Backbone: settings,<br/>keys, logging, exceptions"]
    B --> C["📚 RAG and agents"]
    C --> D["☁️ Run locally,<br/>then deploy to GCP"]

    style B fill:#f59e0b,color:#fff
    style D fill:#22c55e,color:#fff
```

---

## 🔑 Key Pointers to Remember

- **Understand the problem and the company before writing code.**
- **Start with the problem, not the model.**
- **One job, one tool;** avoid the giant prompt.
- **Search first, then answer,** and allow "I don't know".
- **Exact rules in code, judgment to the model.**
- **The system prepares, people decide.**
- **State the scope,** including what the system doesn't do.
- **Measure the baseline,** start narrow, widen on evidence.
- **Secrets and generated files stay out of Git.**
- **Pin versions** and let `uv.lock` record what was installed.
- **One file, one job.**

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| LangChain or LangGraph in industry? | It depends. This project uses LangChain, since that has been covered. |
| Which vector database? | A local one first, then GCP. |
| Will the model be fine-tuned on the documents? | No, the approach is RAG. |
| Does the FDE role come into this use case? | Yes. An FDE understands the current system, makes AI useful within it and thinks about the wider effects, like a CTO. |
| Is an FDE an AI business analyst? | Closer to AI engineer plus consultant. |
| Is front-end knowledge mandatory? | No. Use the given code or have AI write it. |
| Will evaluation be covered? | Not in depth here; it's planned for the next project. |
| Is MCP used in this project? | No. Technology isn't added just for the sake of it. |
| What about multiple people uploading the same document? | A hash check will avoid duplicate embeddings. |
| Can this be adapted to Indian GST and tax rules? | Yes. |
| How do we ensure currency conversion is up to date? | Live rates from the **Frankfurter** exchange-rate service. |
| How do we check for confident mistakes? | Tests on values known to be true, and human review. |
| Do `requirements.txt` and `pyproject.toml` serve the same purpose? | They overlap on dependencies, but the TOML file holds other project settings too. |
| Do we need to activate the virtual environment? | Not with `uv run`. |
| Will installing requirements without activating it cause problems? | No. `uv` installs into the project's `.venv`. |

---

## ✅ Action Items After This Class

- [ ] 📓 Go through the repository code and compare it with the structure above
- [ ] 🧰 Install Python 3.12, uv, Git, an editor and Node.js 20+
- [ ] 🔑 Get a Gemini API key and put it in `.env` (never commit it)
- [ ] ☁️ Create your GCP account
- [ ] 📂 Recreate the project from an empty folder: `uv init`, requirements, skeleton, first commit
- [ ] 🧪 Run the version check with `python` and `uv run python` and compare
- [ ] ✍️ Write the problem in one sentence and split it into jobs
- [ ] 🎤 Practise explaining the project starting from the company's problem
- [ ] 🔁 Revise virtual environments and environment variables if unclear

---

*📝 Notes compiled from the teaching portion of the 10 October class transcript, "Meridian AI: Understanding the Problem & Setting Up the Project," Agentic AI 3.0 Specialization, Krish Naik Academy.*
