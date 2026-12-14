# 📚 Class: Meridian AI: Settings, Logging & RAG
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 11 October 2026
**Meridian Repo:** https://github.com/mayank953/meridian-ai-learner  
**Meridian Presentation:** https://meridian-ai-course.netlify.app/

---

## 📰 Quick Updates
- 📂 **Use the learner repository** (link above). The code is about 98% the same as what was shared earlier, with local mode made ready. This is the repo used for deployment.
- 📑 **Slides:** exporting the presentation was causing problems, because it is a web application. Mayank planned to share it.
- 🧾 **`commands.txt`** was to be added to the shared material.
- 🧱 **This depth is for the first project only.** Later projects will provide the code and cover the main parts.
- ⚠️ **Go through the code before class,** or you will struggle to follow.
- 🗓️ Some days may be off for Diwali, and later classes may be extended.

---
## Resources for the class
- Meridian AI repository and presentation (links above)
- Google AI Studio (free Gemini API key and rate limits)
- A RAG visualisation workshop site, and the chunking and embedding demos in the slides
---

## 🧭 Where We Are

Last class covered the problem, the AI engineer and FDE views, and the project skeleton. Today builds the **backbone** and then explains **RAG**.

```mermaid
flowchart LR
    A["✅ Project skeleton"] --> B["⚙️ Settings"]
    B --> C["🪵 Errors & logging"]
    C --> D["📚 RAG"]
```

---

## ⚙️ Settings: One Place for What Changes

### Three Ways Hard-Coded Values Hurt

| Problem | What happens |
|---|---|
| **A key in the code** | Pushed to GitHub, it is public for good, and anyone who finds it can use it |
| **A name in nine places** | Change the model name once and you must remember the other eight |
| **"Works on my machine"** | Paths, keys and choices differ between colleagues |

**The fix:** values that change live **outside the code**. They are loaded at start into one **settings object** that checks their types.

### `.env` and `.env.example`

| File | Contents | In Git? |
|---|---|---|
| `.env` | Your real values and keys | ❌ Never (listed in `.gitignore`) |
| `.env.example` | A template with names and no keys | ✅ Yes |

```bash
cp .env.example .env      # then fill in your values
```

You can also keep variants (production, development and so on), as long as the code references the right file. Things that can be recreated, such as `.venv`, are not committed either.

### What `.env.example` Offers
- **App mode** (`local` or `cloud`) and environment
- **Google (Gemini) API key**
- **Model names** (local and Vertex AI) and **LLM temperature**
- **Embedding model** names
- **Agent limits:** maximum model calls, tool calls and retries
- **GCP values:** project ID, bucket name, vector search index and endpoint

### App Mode: The Switch

| Setting | `local` | `cloud` |
|---|---|---|
| **Runs on** | Your laptop | Google Cloud |
| **Gemini key comes from** | `.env` | Secret Manager |
| **Vectors** | Chroma, saved on disk | Vertex AI Vector Search |
| **Files** | A local data folder | Cloud Storage bucket |
| **Needs a GCP project, bucket, service account?** | No | Yes |

One line changes where the whole application reads and stores things.

### Where Secrets Go in Deployment

`.env` never reaches GitHub, so it never reaches the cloud that way. Values are supplied by a secret store instead:
- **GitHub:** repository Settings → Secrets and variables → Actions (also per environment)
- **Google Cloud:** Secret Manager

The goal is the same in both: the code receives the values at run time without them being in the repository.

---

## 🔑 Get Your Gemini API Key

1. Open **Google AI Studio** and select the API keys button.
2. **Create a key** (e.g. for Meridian) and copy it.
3. Paste it into `.env`.

- **Treat it like a password:** never put it in code, chat or screenshots. Use a throwaway key for recordings.
- The free tier has **rate limits** (requests per minute, tokens per minute, requests per day). Check them in AI Studio.
- Free-tier content may be used by Google to improve its products, so **use only the fictional sample documents**.
- **Other providers** (OpenAI, Groq and so on) work only after **changing the code**; pasting their key isn't enough. A Vertex AI setup also uses different credentials from a Gemini API key.

---

## 🧱 `settings.py`: Read Once, Use Everywhere

**What the file must do:**
- Read the values
- Give each a **default and a type**
- **Refuse wrong values** at startup (e.g. app mode `hybrid`)
- Offer **one shared object**
- Explain what is missing

```python
# A trimmed illustration written from the class walkthrough.
# See backend/config/settings.py in the repo for the real file.
from pathlib import Path
from typing import Literal
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]   # two folders above config/

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=PROJECT_ROOT / ".env", extra="ignore")

    app_env: str = Field("local", validation_alias="environment")
    app_mode: Literal["local", "cloud"] = "local"
    google_api_key: str = ""            # no secret in code
    llm_temperature: float = 0.0        # the text "0.0" becomes a number
    agent_max_model_calls: int = 8
    agent_max_retries: int = 2
    gcp_project_id: str = ""

    @property
    def is_cloud(self) -> bool:
        return self.app_mode == "cloud"

settings = Settings()
```

### The Pieces

| Piece | Role |
|---|---|
| **`BaseSettings`** | A Pydantic class that reads fields from environment variables and `.env` |
| **`Field`** | Describes one setting, including its default and alias |
| **`Literal`** | Allows only the listed values, ideal for a switch |
| **Model validator** | Checks the finished object |
| **`PROJECT_ROOT`** | Lets `.env` be found from anywhere |

### Helpers in the Class
- **`is_cloud`:** every module that touches storage asks this instead of guessing.
- **Local Chroma and upload directories.**
- **Missing cloud settings:** lists which required cloud values are still empty, for a clear error message.
- **Cloud credentials on a laptop:** in cloud mode, if a service account key path is set and exists, it becomes the default Google application credentials. This will make more sense on GCP.

Local defaults discussed: **768-dimension** embeddings, a local data folder and a Chroma collection name. Agent middleware limits live here too, so they can be changed from outside the code.

### Try It

```bash
cd backend
uv run python -c "from config.settings import settings; print(settings.app_mode)"   # local
APP_MODE=hybrid uv run python -c "from config.settings import settings"            # fails
```

*(Windows uses a different syntax to set environment variables.)*

Then make a real call using only values from settings:

```python
from config.settings import settings
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model=settings.llm_model_name,
                             google_api_key=settings.google_api_key)
print(llm.invoke("Say hello").content)
```

With the key removed from `.env`, the call failed as **unauthenticated**. With it restored, the model replied.

> You can change the model or key **without editing code**. AI tools can write this for you, but you need to understand it to debug it.

---

## 🚨 Errors: Clear Answers for Users

Without clear errors you get a wall of text and can't tell a bug from a missing setting. The project defines its **own exception types**, so the API can turn each failure into a clear HTTP answer.

```python
# backend/exception/__init__.py (shape of it)
class MeridianError(Exception):
    """Base class for project errors."""

class ConfigurationError(MeridianError):
    """A setting is missing."""

class IngestionError(MeridianError):
    """A PDF could not be read or indexed."""
```

| Error | HTTP code | Example |
|---|---|---|
| `ConfigurationError` | **503** | Google API key is empty; add it to `.env` |
| `IngestionError` | **422** | The PDF could not be read |
| Anything else | **500** | General server error |

```mermaid
flowchart TD
    E["Exception"] --> M["MeridianError"]
    M --> C["ConfigurationError → 503"]
    M --> I["IngestionError → 422"]
```

---

## 🪵 Logging: A Diary for Developers

If an audit gives a strange answer at 2 a.m. and there is no log, you can only guess. A user needs one sentence saying what is wrong and what to do; a developer needs a line saying exactly what happened and when.

**A structured (JSON) log line beats a plain message.** Example: *tool call finished, validate FX, 105 ms*.

| Benefit | Why |
|---|---|
| **Searchable** | Find every slow call by its duration field |
| **Screen and file** | The same line is printed and saved |
| **Cloud ready** | Cloud Logging uses `severity` to colour and filter lines |

Production usually shows only the more serious levels (and debug where needed), while development shows everything.

### How the Custom Logger Works
- A **`logs/` folder** is created, with **one file per run**, named by date and time.
- Each line gets an **ISO timestamp (UTC)**, a **level** and a **`severity`** field (the level in upper case).
- **Exceptions and tracebacks** become a field.
- The message is stored as **`event`**, and the line is printed as **JSON** (using `structlog` processors).
- A **file handler** writes to the file; a **console handler** prints to the screen.
- **`atexit`**, in cloud mode only, copies the log file to the Cloud Storage bucket at shutdown. It is safe to call more than once.
- One **shared logger** is imported everywhere.

```bash
cd backend
uv run python -c "from logger import GLOBAL_LOGGER as log; log.info('hello', step=3)"
```

This is **boilerplate**: copy it or have an AI assistant write it. Companies often have their own logger that you extend. Knowing it exists, and why, is what matters.

**✅ The backbone is done:** settings, custom errors and structured logs. Commit it to **your own** repository.

---

## 📚 RAG: Answering From Your Own Documents

### A Model Can't Know Your Documents

Ask *"What payment terms do servo motor suppliers get at Aldermore?"* without context and you get a generic answer or a request for more detail. Give it the retrieved text and you get the exact answer from the page.

### Look It Up, Then Answer

**RAG (Retrieval-Augmented Generation):** retrieve first, then generate. It is an **open-book exam:** find the page, then write the answer.

```mermaid
flowchart LR
    Q["❓ Question"] --> F["🔎 Find the pages"]
    F --> P["📝 Build a prompt:<br/>pages + question"]
    P --> M["🧠 Model"]
    M --> A["✅ Answer"]
```

### Two Stages

```mermaid
flowchart TD
    subgraph I["Stage 1: Indexing (before any question)"]
        R["1. Read"] --> C["2. Cut"] --> E["3. Embed"] --> S["4. Store"]
    end
    subgraph Qs["Stage 2: Asking"]
        Q["Question"] --> QE["Embed with the<br/>same model"] --> N["Find nearest chunks"] --> P["Build prompt"] --> G["Generate answer"]
    end
    S -.-> N
```

**Indexing**

| Step | What happens |
|---|---|
| **Read** | `PyPDFLoader` turns each page into text and remembers the file name |
| **Cut** | `RecursiveCharacterTextSplitter` makes chunks of about **1,000 characters** with **100 overlap** |
| **Embed** | An embedding model turns each chunk into **768 numbers** that describe its meaning |
| **Store** | **Chroma** saves chunks and numbers to a folder on disk (Vertex AI in the cloud) |

**Stable IDs** mean re-indexing a file **replaces** its chunks instead of duplicating them.

**Asking:** the front end sends the question over HTTP → it is embedded **with the same model** → the nearest chunks are found → they go into the prompt with the question and instructions → the model answers and the output is parsed.

---

## ✂️ Chunking

A long chunk doesn't help: you don't treat a whole textbook as one chapter. **Overlap** shares some text between neighbouring chunks, so an idea cut at a boundary isn't lost.

**Demo:** one set of text gave **14 chunks** (average 232 characters, largest 297, 148 overlapping characters, average overlap 11).

| Strategy | How it cuts |
|---|---|
| **Fixed size** | Exactly N characters each time |
| **Recursive** | Respects natural breaks where possible, so sizes vary |
| Others | Document-aware, semantic, parent-child (hierarchical), agentic / LLM-driven |

In the demo, recursive splitting ended a chunk at 140 characters because of a logical break, where fixed size would have joined unrelated text.

**Choosing size and overlap**
- There is no fixed maximum; it depends on the data.
- Neither very long nor very short. Around **500 or 1,000** with overlap is a usual starting point.
- Ask an AI assistant about your data, then **test** and compare.
- A scanned PDF, images and complex tables need separate handling.

---

## 🔢 Embeddings: Meaning as Numbers

Text goes in, a list of numbers (a **vector**) comes out. **Similar meaning gives similar numbers**, much as you mentally place related chapters close together.

- The project uses **Gemini Embedding 001**. Mayank noted it is expected to be retired around April.
- Common sizes include 768 and 1024; each **chunk** gets its own vector.
- Embedding models are separate from the chat model (LLM).
- **Closeness** is usually measured with **cosine similarity:** 1 is the same direction, 0 is unrelated.

### Keyword Search vs. Meaning Search

| Question | What happened |
|---|---|
| *When do we pay servo motor suppliers?* | Meaning search finds "credit score 75+ is low risk, standard **net 45** terms" |
| *Who has to approve a very expensive order?* | Finds "above **€1 million** needs CFO and management board" |

Over the sample documents, keyword search succeeded on only a couple of the test questions, while meaning search found an answer each time. That doesn't make RAG a fix for everything.

### Seeing the Vectors
The visualisation used a **Snowflake** model with **384 dimensions**, squeezed into **2D** with **UMAP** so it can be plotted. In 2D, the chunk that looks closest may **not** be the best match; similarity is calculated in the full space.

```mermaid
flowchart LR
    D["Chunks"] --> V["Vectors in space"]
    Q["'What is RAG?'"] --> QV["Question vector"]
    QV --> K["Top-k closest chunks<br/>(cosine similarity)"]
    V --> K
    K --> L["LLM"]
```

`k` is how many chunks you retrieve. Pasting the closest chunks and the question into ChatGPT by hand reproduces what RAG does.

---

## 🧾 What the Model Is Told

```text
System: You are a helpful assistant for question-answering tasks.
        Use the following pieces of retrieved context to answer the question.
        If you don't know the answer based on the context, say that you don't know.
        Keep the answer concise and accurate.

Context: <retrieved chunks>

Question: <the user's question>
```

- **Without the context**, the answer is generic.
- **Without the instructions**, the model may stray beyond the documents.
- Keep **temperature close to zero** for factual, repeatable answers.

For a 200-page PDF, only the few relevant chunks are sent. More chunks mean **more cost and time**, and large collections need search strategies beyond this class.

---

## 🛠️ When RAG Goes Wrong

| Symptom | Likely cause | What to try |
|---|---|---|
| **Confident but wrong** | The right chunk wasn't retrieved, or a near miss came first | Inspect the chunks before blaming the model; change search mode, larger `k`, re-ranker |
| **"I don't know", but the file has it** | Wrong chunk size, scanned PDF, very different wording | Check the PDF has real text; smaller chunks; multi-query |
| **Answer mixes two documents** | Chunks on different topics came back together | Smaller `k`, re-rank, filter by source, contextual compression |
| **Ignores the files** | Prompt doesn't force the model to stay in context | Fix the instructions |
| **Worse after changing the embedding model** | Index and questions use different models | **Re-index everything;** never mix |
| **Same sentence twice** | File indexed twice with random IDs | Stable IDs from file, page and position |
| **Slow answers** | Each extra model step adds a call | Use plain similarity unless the question needs more |
| **Key sentence cut in half** | Chunk boundary fell mid-sentence | Overlap, recursive splitter, bigger chunks |

---

## 🧬 Types of RAG

**Basic RAG** (search → prompt → answer) works when the question and text share words or meaning and the right chunk comes first. It fails when:
- the **words differ** ("expensive order" vs "purchase order above €…")
- the right chunk is **found but ranked third**
- a chunk carries **noise**, or misses the sentence before it

Each variation fixes one of these:

```mermaid
flowchart LR
    B["Before search<br/>change the question"] --> D["During search<br/>change how you search"]
    D --> A["After search<br/>clean the results"]
    A --> X["Beyond one search<br/>bigger structures"]
```

| Stage | Techniques |
|---|---|
| **Before** | Multi-query, HyDE, query decomposition, follow-up rewrite |
| **During** | Hybrid search, MMR, parent pages |
| **After** | Re-ranking, contextual compression, corrective RAG |
| **Beyond** | Agentic RAG, Graph RAG, multimodal RAG |

### Before the Search

**Multi-query:** the model rewrites the question several ways, each is searched, and results are merged with duplicates removed. Good for vague questions.
- *"What payment terms do servo motor suppliers get?"* → three rewrites about payment conditions and arrangements.
- Cost: an extra model call and **4 searches**. In one run it took **12 s instead of 7 s**.

**HyDE (hypothetical answer):** the model writes an **imagined answer** and that is used to search. A short question and a long policy sentence are far apart in meaning space; an imagined answer is closer. It may be wrong, so it is **only used to search**, never shown or trusted.

**Query decomposition:** split a multi-part question, search each part and merge. *"What payment terms do servo motor suppliers get, and what duty do we pay on servo motors?"*

**Follow-up rewrite:** use the chat history to make a follow-up question understandable on its own.

### During the Search

| Technique | How it works |
|---|---|
| **Hybrid** | Keyword and meaning search, merged into one list. Helps with exact names, codes and IDs |
| **MMR** (maximal marginal relevance) | Picks chunks that are relevant **but different**, avoiding near-copies |
| **Parent pages** (small to big) | Search small chunks, then hand over the whole parent page |

### After the Search

**Re-ranking:** fetch many (e.g. 20), let a stronger judge reorder them, keep the best three.

**Contextual compression:** fetch more (e.g. **10** chunks) and have the model keep only the relevant sentences of each.
- Benefit: a shorter, less distracting prompt.
- Cost: one small model call per chunk.
- It's like a teacher's notes in place of the whole textbook.

**Corrective RAG:** a grader checks the chunks; if they are poor, the question is rewritten or the system looks elsewhere. Fewer confident wrong answers, but more calls and moving parts.

### Beyond One Search

| Type | Idea |
|---|---|
| **Agentic RAG** | Retrieval is a **tool**; the agent decides whether, what and how often to search |
| **Graph RAG** | Documents become a graph of entities and relations; for questions about links |
| **Multimodal RAG** | Images, tables, charts and scans are indexed too, with suitable parsing and embeddings |
| **Vectorless RAG** | A different approach without vectors; not the same as Graph RAG |

### Which Should You Try First?

| Situation | Try |
|---|---|
| Users word questions differently from documents | Multi-query or HyDE |
| Questions have two or more parts | Query decomposition |
| Follow-ups in a chat | Follow-up rewrite |
| Exact names, codes or IDs are missed | Hybrid search |
| Right chunk found but not first | Re-ranking |
| Chunks are long and noisy | Contextual compression |
| Top results are near-copies | MMR |
| Answer needs the surrounding text | Parent pages |
| Model answers when documents don't cover it | Corrective RAG |
| Task needs several steps or tools | Agentic RAG |
| Questions about links between things | Graph RAG |
| Facts sit in tables, charts or scans | Multimodal RAG |

**Start simple, measure, then add.** Using every variant in one production pipeline is overkill.

### What Meridian Uses
**Three modes:** normal (basic similarity), **multi-query** and **contextual compression**.

### The Tool Landscape
The slides group options for vector stores, frameworks, re-rankers, parsers and evaluation (e.g. **Ragas**) into local, managed, hosted and open-source choices. Evaluation is left out of this project on purpose.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Backbone + RAG concepts"] --> B["🔜 RAG code in Meridian"]
    B --> C["🤖 Audit agents"]
    C --> D["☁️ Deploy to GCP"]

    style B fill:#f59e0b,color:#fff
    style D fill:#22c55e,color:#fff
```

The project continues next weekend. A separate, deeper RAG project is planned.

---

## 🔑 Key Pointers to Remember

- **Values that change live outside the code;** secrets never go in Git.
- **One settings object,** typed and validated at startup.
- **`app_mode` switches local and cloud.**
- **Custom errors give clear answers; structured logs tell the story.**
- **RAG has two stages:** index, then ask.
- **Chunks are small pieces with a little overlap.**
- **Embeddings turn meaning into numbers;** use the **same model** for documents and questions.
- **The prompt keeps the model honest.**
- **Inspect the retrieved chunks before blaming the model.**
- **Each RAG variant fixes a specific failure** and usually costs extra calls.

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Can we use Groq or OpenAI instead of Gemini? | Yes, but the code must be changed. |
| Are GitHub Actions variables the same as environment variables? | Broadly, for deployment: the code just needs to receive them. |
| Can we run cloud mode locally just by providing service credentials? | Mayank said no, not by that alone; the code has to be connected to the cloud. |
| Can the application run 100% offline? | Yes, if you use local models. |
| Is RAG only for company documents? | It applies wherever you need answers from documents. |
| Why `PyPDF` and not `PyMuPDF`? | Either works. |
| Is there an optimal chunk size or overlap? | It depends on the data; test it. |
| What about tables and images? | Tables are read as ordinary text here; images need a different approach. |
| What is the x/y axis in the plot? | 2D positions after reducing many dimensions, for viewing only. |
| Is there a limit on uploading documents? | In principle no; storage, time and cost grow. |
| Should we always re-rank? | No. Use it when the right chunk isn't ranked first. |
| Is HyDE's imagined answer stored? | No, it is only used for the search. |
| When should we use HyDE? | Mainly for short questions whose answers look very different. Try it and see if results improve. |
| What does Mayank use in real projects? | Typically a re-ranker and query decomposition first. In one project, **metadata filtering** (car brand) helped. |
| What if a pipeline fails on a new document format? | Find out why it fails and revisit the strategy. |

---

## ✅ Action Items After This Class

- [ ] 🔑 Create a Gemini API key and add it to your own `.env`
- [ ] ⚙️ Run the settings check, then try an invalid `APP_MODE`
- [ ] 🚨 Read the custom exceptions and note their HTTP codes
- [ ] 🪵 Write a log line and open the file in `logs/`
- [ ] 📤 Commit the backbone to your own repository
- [ ] ✂️ Experiment with chunk size and overlap
- [ ] 📚 Draw both RAG stages from memory
- [ ] 🧬 Explain multi-query, contextual compression and HyDE in your own words
- [ ] 📖 Go through the project code before the next class

---

*📝 Notes compiled from the teaching portion of the 11 October class transcript, "Meridian AI: Settings, Logging & RAG," Agentic AI 3.0 Specialization, Krish Naik Academy.*
