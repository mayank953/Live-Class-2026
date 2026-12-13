# 🛠️ CrossExam, Part 3: Building Step by Step: One Agent, a Fingerprint, and Reading Cheaply
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 15 November 2026

**CrossExam repo:** https://github.com/mayank953/crossexam-project/tree/main
**CrossExam Presentation:** https://crossexam-course.netlify.app/

---

## 📰 Quick Updates
- 🛠️ **Today the actual build began.** After two classes on the FDE role and the business problem, this class implemented **Step 1, Step 2, and the first two parts of Step 3 (3A and 3B)** on the step-by-step branches. Learners were asked to follow along on the same branch as Mayank.
- 📑 **The slides are now live** on the course page (the "Powered by Netlify" badge is gone). They hold the exact commands for each step; Mayank asked everyone to copy commands from there. Some slides were being fixed during class.
- 🔌 **Zoom link problems at the start.** The Zoom link was down for a stretch, so several people joined late; Mayank asked those inside to paste the link in the chat for others. This is why some of the class repeated earlier ground and why he took a few extra live doubts.
- 🖥️ **Branch and setup reminders:** run `git pull` to get the latest branches; use `git switch` to change steps; on Windows use **Git Bash** to run `run.sh`. The `main` branch is the finished project and is run with `make setup` / `make up`, **not** `run.sh` (only the step branches have `run.sh`).
- 🧭 **The build plan has 8 steps** (Step 0 to Step 8, plus cloud at the end). Today stopped partway through Step 3; the rest of Step 3 (3C onward) continues next class.
- 📈 Mayank said he deliberately restructured the project into steps **only this week**, because the original plan to teach from the finished code would have been too hard to follow.

---
## Resources for the class
- CrossExam repo: https://github.com/mayank953/crossexam-project/tree/main
- CrossExam Presentation: https://crossexam-course.netlify.app/
- Branches used today: `step-0`, `step-1` (single agent), `step-2` ("3 small fixes"), `step-3a` (read cheaply), `step-3b` (split a bundle). The names are listed in the repo and on each step's slide.
---

## 🔁 Recap and Where We Are

Over the last two classes:

- **Class 1:** what an FDE is, the client (Kaveri Distributors), the people, the papers, and the vague ask.
- **Class 2:** the engineering problem, the lingo, the demo data and answer key, the design choice ("AI reads, code decides"), and Step 0 (get the code and check the environment).

Mayank emphasised why the project is taught this way: in a company you build a solution **from scratch, one problem at a time**. The finished code on `main` is more advanced (it has a richer schema with one shape per document type), and the step branches are for *understanding*. When you deploy, you use a single branch.

> **Why Docker from the start?** Mayank clarified that we are not "building Docker." We keep the project **Docker-compatible from the start** so it can run the same way anywhere, and Docker is required to run the steps.

### The eight-step plan

| Steps | What gets built |
|---|---|
| **1–2** | The simplest reader that could work (one agent) and three small fixes for what it gets wrong |
| **3** | **Plain code does the deciding:** a vision model copies a page into text; code picks the reader, checks validity, groups what belongs together, and works out what to pay |
| **4–5** | A database and a screen anyone can reach (front end, back end, and the queue) |
| **6–7** | Approvals and metrics |
| **8** | The cloud |

---

## 🧑‍💼 Step 1: The Simplest Reader (One Agent, One Form)

### The problem (as a person speaks)

> **Thomas Silva (AP clerk):** "Every invoice I type in by hand. Can the computer just read it for me?"

As an FDE you do not jump into code. You ask: **"Which papers do you really get, and in what format? Can I have 20 real ones?"** The class received 9 real papers from the shipments (the 002 and 0010 shipments were used in this step). You also ask what the output should look like: here the form must hold **supplier name, invoice number, PO number, and total**.

### What is an LLM agent here?

> A model wrapped in a small loop that can take a prompt and **return one answer shaped exactly like a form**. `create_agent` handles the call and the retry.

- **No tools yet**, and **one call, not a conversation**: hand it the file, get the form back. Nothing is remembered between files.
- **Text when there is text, a picture when there is not.** A real PDF's text is handed over as text; a scan has none, so the page becomes an image.
- Gemini is used through **LangChain**.

### The form is a Pydantic object

> **Pydantic** is a Python library that turns a plain class into a typed, checked shape.

So the model's answer and the value the code relies on are the same object. `invoice.total` is a `float`, not a string such as "INR 7,10,000"; a wrong shape fails loudly. The same class is reused in every later step.

```python
# Shape of what was shown (simplified)
from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_google_genai import ChatGoogleGenerativeAI

class Invoice(BaseModel):
    supplier_name: str
    invoice_number: str
    po_number: str
    total: float

model = ChatGoogleGenerativeAI(model=os.getenv("MODEL", "<default flash-lite model>"))

agent = create_agent(
    model,
    tools=[],                                   # no tools yet
    system_prompt="Read the paper and fill the invoice form.",
    response_format=ToolStrategy(Invoice),      # structured output
)
```

- The model name is read from an **environment variable** with a default (a small, cheap Gemini Flash-Lite model). Mayank's point: use **light models while testing** to reduce cost.
- This is the LangChain **structured output** feature (tool-calling strategy); anyone unfamiliar should read that part of the LangChain docs.

### Reading a file: text if possible, picture if not

```python
def read_file(path):
    # JSON            -> read it directly as text
    # image           -> base64-encode it into an image URL
    # PDF with text   -> extract the text from each page
    # PDF without it  -> render every page to an image and send the pictures
    ...
```

- A scan has no text layer, so every page is turned into a picture and sent.
- A rule of **40 characters** decides it: a page with fewer than 40 characters of text is treated as a picture (this is the first routing rule; Step 3 takes over from it).
- The images are **base64-encoded**, the same idea demonstrated in an earlier class.
- Asking is one call: invoke the agent with a human message ("read this path") and take the **structured response**.

### Running it

```bash
./run.sh <step-1 agent script> demo_data/002* demo_data/0010*
```

`run.sh` builds the Docker image and runs the Python file **inside** the container. (If Docker Desktop isn't running, you get a "failed to connect to the Docker API" error; with a bad key you get an invalid-key error.) The container exits when the script finishes; that is expected.

**Result:** 9 files read in about 9 seconds with a script of roughly 65 lines. For the PO 4002 invoice, the supplier, invoice number, PO number, and total came back **right to the decimal** as a `float`.

### What the run showed: the problems

| Observation | Why |
|---|---|
| The **invoice** was read correctly | The form is an invoice form |
| **Other papers look wrong:** the certificate of analysis came back with no invoice number, no PO, and total 0; the **e-way bill's tax ID landed in the supplier-name field** | **Every paper is forced into the invoice form** |
| A **second run does all the work again** | Answers are printed and gone; every file goes to the model again, and you are charged again |
| A **stop loses everything read so far** | Nothing is saved as it goes |

### "Why not...?" for Step 1

| Question | Answer |
|---|---|
| Why no database, queue, or screen yet? | Nothing so far has asked for one. A new part has to **earn its place**. |
| Why an agent for something this simple? A single model call would do. | True today. But it is the **same building block the full system uses**, and tools will be added later. |
| Is the model right? | On the three invoices, yes. On every other type of paper it is not, which Step 2 fixes. |

> Mayank also noted that an FDE faces a next-ask pattern: you tell Thomas "I can read the invoice," and he immediately replies "great, but I also handle other kinds of papers." Requirements come as a conversation, not a document.

---

## 🔖 Step 2: Three Small Fixes

### The problems restated

1. Every paper gets the invoice form (the e-way bill's tax ID landed in the name field).
2. A second run does all the work again, charging you again.
3. A stop loses everything read so far.

The FDE's question to the client: **"How often does the same attachment arrive twice, from two people?"** Based on the answer, the design of the fix changes.

### The three fixes

```mermaid
flowchart LR
    F["📄 File"] --> H["#️⃣ Fingerprint<br/>SHA-256 of the file's bytes"]
    H -->|"seen before"| S["⏭️ Skip: return saved answer<br/>(no model call)"]
    H -->|"new"| K["🏷️ Ask the KIND<br/>invoice / shipping / certificate / other"]
    K --> FORM["📝 Fill the form for that kind"]
    FORM --> SAVE["💾 Save the result as it arrives<br/>(JSONL file)"]

    style S fill:#dcfce7,stroke:#22c55e
    style H fill:#f59e0b,color:#fff
```

1. **A kind of paper.** A `Literal` field holds the kind (*invoice, shipping, certificate, or other*), and there is a **different form for each kind**. A certificate is not an invoice, and the computer should know that. The model first looks at the whole file to decide the kind, then fills that kind's form.
2. **A fingerprint for every file.** Compute `hashlib.sha256(file_bytes).hexdigest()`. If that fingerprint was seen before, return the saved answer, mark it `skipped`, and **call no model**.
3. **Each result saved as it arrives.** Results are appended to a **JSONL** file (one JSON object per line, keyed by fingerprint), so a crash or stop loses nothing already read.

**What was deliberately *not* added:** no database, no queue, no screen. Nothing has asked for them yet.

### The check: run it twice

- First run: invoice, certificate, and so on are classified and extracted, and each is written to the results file.
- **Second run:** much faster, and every line says **skipped**; the fingerprint was already in the results. No cost.
- Upload demo: uploading `002-bundle-scan` stores it under its fingerprint; uploading the **same file again is skipped**; uploading **a copy with one byte added** gets a **different fingerprint** and is treated as a new file.

### SHA-256 and the "fingerprint" idea

- **SHA-256 (Secure Hash Algorithm, 256-bit)** is a one-way hash function. The same input always gives the same output (a hex digest); change anything and the output changes completely.
- It works on **bytes**, so it does not care what is inside: an image, PDF, text, or video all work, including **scanned PDFs**.
- It is **not based on the file name.** Rename a file and the fingerprint is unchanged (Mayank's analogy: a burger and a sandwich are the same food whatever you call it). Real companies get "invoice (1)", "invoice (2)", and so on, so the name can't be trusted.
- **Hash-map analogy:** the fingerprint is the *key*; the saved answer is the *value*. If the key is present, you don't recompute. Mayank also noted that DSA concepts (hash maps) are worth learning.
- Hashing is cheap: it costs no money and no model call.
- **Limits:** the same invoice uploaded in a *different format* (a PDF vs. a phone photo) gets a different hash, so this does not catch it. That needs reading and comparing, handled later. Likewise, the same document in two languages hashes differently (to compare, you'd normalise to one primary language first, then hash).

### What Step 2 still does not fix

The head of finance and the finance manager now speak:

> **Mehra (Head of Finance):** "I still don't know if the supplier asked for the right amount."
> **Lena (Finance Manager):** "I only sign a payment when I can see **why**. Show me which check failed."

The remaining gaps for PO 4002:

- The **scan of PO 4002 holds three papers in one file**, but got a single kind; the other papers have no fields.
- **One lorry, two spellings** of the same identifier.
- The invoice billed at one price, but the **purchase order price isn't known** to the code.

> "A single model call does none of that": the paper must be **split, written one way, joined, and compared.** Thomas's problem is solved; Mehra and Lena have *different* problems, so the development changes. (This is the FDE lesson: she doesn't care whether Thomas types or AI types.)

### Doubts answered for Step 2

| Question | Answer |
|---|---|
| Why not retry until the bundle comes back as an invoice? | A retry that works this time proves nothing next time; the same file gave "other" in one run and "invoice" in another, and each retry is charged. Save the answer instead. |
| Is a fingerprint the same as a file name? | No. A name can change; the bytes decide. |
| Is `results.jsonl` a database? | No. One JSON line per paper is enough for one person on one laptop, which is exactly its limit. A database comes when something asks for it (Steps 3–4). |

---

## 🧱 Step 3: Plain Code Around the Model

**Step 3 theme:** *pick the cheapest reader, split a bundle by its title, check every form, group by shared identifiers, and match exactly.* The model still **reads**; the code now **decides**. The FDE asks the client: **"What does Lena need to see before she signs? Which tolerances does the client own?"**

| Part | What it does |
|---|---|
| **3A** | **Read cheaply:** pick the cheapest reader for each format; skip the model where possible |
| **3B** | **Split a bundle:** copy scans into text, then split by title using plain rules |
| **3C** | **Fill and check:** one form per paper, checked by code |
| **3D** | **Group by shipment:** papers sharing a strong key belong together (logic, not AI) |
| **3E** | **Match exactly:** compare the invoice with the order and the receipt |

Mayank's argument for pushing logic into code: AI can make mistakes; the more you move to code, the better. If you have 10,000 shipments tomorrow, sending everything to a chat model is costly, whereas code is logical, repeatable, and extractable. **Today covered 3A and 3B.**

---

## 📖 Step 3A: Read Cheaply

### The client's question

> **Thomas:** "My team says you charge us money on every call. If this is a PDF, why not just take the text from it? Why send everything to AI?"

Many engineers would skip this; but **no coding agent replaces you here**, because choosing where to spend model calls is *your* call as the engineer/FDE.

### Detecting the format (plain rules, no AI)

```mermaid
flowchart TD
    A["📎 File arrives"] --> B["Detect format by extension"]
    B -->|".json (government e-invoice / e-way bill)"| J["Read directly with code<br/>already a form; no model"]
    B -->|"spreadsheet"| X["Convert to text with code"]
    B -->|"image"| I["Vision model"]
    B -->|".pdf"| P["Try to extract text per page"]
    P -->|"≥ 40 characters"| T["✅ Real text: read directly"]
    P -->|"< 40 characters"| V["📷 It's a picture:<br/>render the page and send to the vision model"]

    style J fill:#dcfce7,stroke:#22c55e
    style T fill:#dcfce7,stroke:#22c55e
    style V fill:#fecaca,stroke:#ef4444
```

- **A PDF can be either.** A digital PDF with real text can be copied; a scanned PDF (like the bundle scan) looks like a PDF but its content is an image and nothing can be copied. A PDF may even mix the two.
- **The 40-character rule:** a page with fewer than 40 characters of extractable text is treated as a picture. Mayank showed why: if an image is pasted into a document and only a small part is real text, a few characters may be copyable even though the page's real content is an image, so the threshold treats it as visual. The 40 can be tuned (200 or 400) depending on the client's papers.
- A useful hint: a scanned PDF is much larger in bytes (about **237 KB**) than a text PDF with the same content (about **2 KB**).
- **Government JSON is already a form** and is backed by code, so it needs no model confidence.

### Result when run on the demo data

```bash
./run.sh <step-3a script> demo_data/002* demo_data/0010*
```

- It builds the fingerprint, then reports how each page was read: for shipments **002 and 0010**, only **4 pages** needed the vision model (3 for the bundle scan, plus 1), and everything else was read directly as text.
- Across **all 51 demo papers**: **11 papers need the vision model, 15 pages in all**; the rest (digital PDFs, JSON, spreadsheets) are read by code. This saves a lot of cost and time.

### FDE angle

An engineer solves "how do I read a file." An FDE also asks the client: **"Which of your papers come from a system and which from a scanner?"** The answer can change the logic (for example if bundles always come from a particular scanner with a recognisable name). Logic like this is a *client problem*, not just an engineering problem.

### Doubts answered for 3A

| Question | Answer |
|---|---|
| What if a document has both scanned and digital pages? | The document is already split into pages, so each page is routed on its own. Mixed content inside a *single page* is not handled. |
| What about other languages (for example Telugu)? | Use a reader or model that supports that language; handle it when the client has it. |
| Multiple invoices in one file? | All belong to a PO; extract each total, add them, and settle against the PO. |
| Handwritten text? | It is an image, so it goes to the AI. |
| A lorry receipt or certificate spanning two pages? | Either combine them into one page/document first, or read them separately and group them under the same shipment. |
| Is this only for cost-cutting? | Reading real text directly is also more reliable; avoid sending anything you don't have to. |
| Why not a local OCR? | A local OCR can be used as a first pass or fallback (even for confidential data), but for mixed layouts and multi-page logic an AI model copes better, and the cost is low because answers are saved. |

---

## ✂️ Step 3B: Split a Bundle, Piece by Piece

### The problem

The scan of **PO 4002 holds three papers** (invoice, packing list, lorry receipt) in one file, but the system treats it as one. Thomas: "The scanner puts three papers in one file. I split them by hand."

### The approach

```mermaid
flowchart LR
    S["📄 Bundle scan<br/>(3 pages)"] --> V["🤖 Vision model as OCR<br/>one page picture in → text out<br/>'Copy, do not interpret'"]
    V --> C["💾 Save the text<br/>(cached; never re-read)"]
    C --> T["🔎 Find the title on each page"]
    T --> SP["✂️ Split: a title STARTS a paper;<br/>no title CONTINUES the one before"]
    SP --> OUT["Invoice (p.1) · Packing list (p.2) · Lorry receipt (p.3)"]

    style V fill:#f59e0b,color:#fff
    style SP fill:#6366f1,color:#fff
```

1. **Transcribe with the vision model, used as an OCR.** One page picture in, text out. The prompt tells the model to *copy, not interpret*. The answer is **saved** so the page is never read twice (cached under a vision cache folder in the data directory).
2. **Find the title in the text with plain rules.** Typical titles: *Tax Invoice, Packing List, Lorry Receipt / Consignment Note, E-way Bill, Certificate of Analysis (quality certificate)*. Real invoices almost always carry such a title.
3. **Split by title:** go through the pages in order; **a title starts a paper; a page without a title continues the one before.**

**Why the title decides the type (not the AI):** it is logical and cheap. A mismatch (an e-way bill labelled as an invoice) should not happen; if it does, you talk to the supplier. This makes the split work for 3 pages or 100.

### Running it

```bash
./run.sh <step-3b script> ...
```

Result for the bundle scan: **read by vision, 3 pages → Invoice (page 1 of 3), Packing list (page 2 of 3), Lorry receipt (page 3 of 3).** The invoice text (supplier, GST, date, PO, taxable value) is visible, and the transcriptions are stored so they can be reused or mocked later. If a bundle has multiple invoices or invoice scans across pages, the same logic still applies because a vision model is doing the copying.

Mayank also demoed an **OCR running locally on his laptop**: he copied text from a scanned page with a clipboard OCR utility to show what "image to text" means, and used it to illustrate the check *"does the text contain 'tax invoice'?"*. He said his preference is still an AI model, which is cheap here because answers are saved and no file is sent twice.

> **Teaching point:** don't just hand everything to Claude Code and assume it does the job. **You guide the AI; the AI will never guide you.** The title logic, the 40-character rule, and the saved answers are decisions *you* make, and why they exist is what you must be able to explain in an interview.

### The FDE follow-up questions

Mayank suggested questions an FDE would ask at this point: *Do bundles always contain three papers, or sometimes eleven? Do they come from one scanner?* Such follow-ups expand the solution.

### Doubts answered for 3B

| Question | Answer |
|---|---|
| What about files that aren't sent to the vision model? | Anything with real text is read directly. |
| Are we saving to a database after extraction? | Not yet. Simple files are used for now; **PostgreSQL** is introduced when the need arises, and results can get a unique ID later. |
| Can we use OCR as a fallback or first step? | Yes, either way. |
| Isn't sending scans to a vision model a PII/confidentiality risk? | It can be. Discuss with the client; options are a **locally running model** or an **OCR run locally**. Local models are used in industry but need decent infrastructure (Mayank is exploring GPUs; 64 GB RAM class machines can be rented). |

---

## 🔑 Key Pointers to Remember

- **Build one problem at a time.** Each step fixes a problem you can *see*; after each step you run and check it.
- **Start with the simplest reader:** one agent, one Pydantic form, no tools, no database, no queue.
- **Pydantic turns a model's answer into a typed object** (`total` is a `float`), so the code can trust it.
- **Forcing every paper into one form gives wrong answers** on other kinds of paper; first decide the **kind**, then fill that kind's form.
- **Fingerprint the bytes (SHA-256), not the file name.** Same bytes, same key; if seen, skip the model call and reuse the saved answer.
- **Save each result as it arrives** so a crash or stop doesn't lose work.
- **Read cheaply.** Real text, spreadsheets, and government JSON are read by code; only pictures go to a vision model. A page with fewer than 40 characters of text is treated as a picture.
- **A title starts a paper.** Splitting bundles is done with plain rules after the vision model copies the pages to text.
- **The vision model's job is to copy, not interpret.** Interpretation and decisions belong to code.
- **Each person has a different problem.** Solving Thomas's typing doesn't solve Mehra's or Lena's, so the build must keep moving.
- **Technology comes last; requirements come first.** Add a database or queue only when a problem asks.

---

## 💬 Live Q&A Highlights

| Question | Answer |
|---|---|
| Is Docker required? | Yes. Docker Desktop (or CLI) is needed; the code runs inside a container so it works the same on any machine. |
| Do we pull the PO and warehouse data from a database? | No. Files come directly from users. |
| Are we using OCR to read PDFs? | No classic OCR; the Gemini vision capability is used. |
| Why use such a light model? | To reduce the **cost** while testing. |
| Are we charged for the tools that read PDFs, images, and Word files? | If you use an LLM, yes (very little with a Flash-Lite model); inbuilt library readers are free, but results vary. |
| Should we have used LangGraph for this? | Only with a reason. Here AI is one part of the project, so LangChain or direct model calls are fine. Multiple agents are coming later. |
| Should I follow the step branches or `main`? | First go through `main` in depth, then use the step branches to see it built. For deployment you'd have a single branch. Develop with branches, deploy from one. |
| What does `run.sh` vs `make` do? | `run.sh` (step branches) builds and runs a script inside Docker. `main` uses `make setup` / `make up`, which wrap the long commands; the README has steps for macOS, Linux, and Windows. |
| What is the ROI of this solution? | Today Thomas types invoices by hand (perhaps 25–40 a day); the system can handle thousands. It also catches mismatches (for example an invoice total that disagrees with the e-way bill total) that a person would miss. |
| How is SHA different from Base64? | Base64 just re-encodes a file as text (reversible). SHA-256 is a one-way hash used as a key; it can't be reversed. |
| Will the UI come? | Yes, after Step 3: Lena can't sign a payment from a terminal, so a screen (FastAPI, PostgreSQL) comes when it is asked for. |
| Why does the second run still call the model for me? | Check that you're on the **step-2 branch** and running that step's command (copy it from the slide); the results JSONL must be created. |
| Does the project cost much to run? | Very little with a Flash-Lite model. |
| Is the same invoice sent as an image and as a PDF handled? | Not yet; the fingerprint only catches identical files. |

---

## ✅ Action Items After Class

- [ ] 🍴 Run `git pull` and list all branches; switch to the **step-1** branch
- [ ] 🔑 Make sure your **Gemini key** is set in `.env` and Docker Desktop is running
- [ ] ▶️ Run **Step 1** on the demo files and note which papers come out wrong and why
- [ ] 🔁 Run **Step 2 twice** and confirm the second run says *skipped* for every file
- [ ] 🧪 Add **one byte** to a copy of a file and confirm it gets a new fingerprint
- [ ] 🧾 Open the results JSONL file and match each line to its fingerprint and kind
- [ ] 📖 Run **Step 3A** and compare which pages went to the vision model against the 40-character rule
- [ ] ✂️ Run **Step 3B** and confirm the bundle scan splits into invoice, packing list, and lorry receipt
- [ ] 🧠 Read `app/schemas` on `main` to see how the single `Invoice` form grows into one form per document type
- [ ] ✍️ Write down, for Thomas, Mehra, and Lena, what each asked for and which step answered it (or didn't)
- [ ] 💻 Windows users: confirm `run.sh` works from **Git Bash**

---

*📝 Notes compiled from the 15 November class transcript (teaching portion only), "CrossExam, Part 3: Building Step by Step: One Agent, a Fingerprint, and Reading Cheaply," Agentic AI 3.0 Specialization, Krish Naik Academy.*
