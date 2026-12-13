# ✅ CrossExam, Part 4: Validate, Group, Match, and Put It Behind an API and a Screen
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 21 November 2026

**CrossExam repo:** https://github.com/mayank953/crossexam-project/tree/main
**CrossExam Presentation:** https://crossexam-course.netlify.app/

---

## 📰 Quick Updates
- 🔁 **Still on CrossExam, not LangGraph.** Several people expected LangGraph to start today. Mayank explained this is the **fourth class** on CrossExam and the project must be completed first. He originally planned less depth, but it is a useful project (his own family business deals with exactly these papers) and learners benefit from the depth. **LangGraph starts after the project** and should take about **two weeks**.
- 🧭 **Where the build stands:** the class finished **Step 3 (parts 3C, 3D, 3E)** and then built **Step 4 (API, database, and a screen)** and ran it live. Step 5 (queue and workers) is next.
- 🗺️ **Course roadmap shared in class:**
  - **LangGraph** next (about 2 weeks), then a project.
  - An **advanced RAG project** starting in **December** (roughly one to one and a half months; vector, vectorless, multimodal RAG, evaluation, and different RAG types).
  - An **Azure project in February**, an **MCP project**, A2A, and other frameworks.
  - Mayank estimated the course is **about 40% complete**, because so much time went on foundations; other frameworks will be easy afterwards.
- 🆕 **Other announcements:** a **new live batch starts in January**. He is considering **live YouTube sessions** (agentic AI, observability) around December. He is waiting for **Claude's certification update around 7 December** before updating his Udemy certification content.
- 🎟️ **Udemy coupons** for his Claude ecosystem course were shared (about 100 free seats), with a request for honest **5-star reviews** and to actually study the course. A DSA course coupon was promised for the next day. He does not have free coupons for the paid FDE course; learners already enrolled in this program shouldn't have to pay again.
- ☕ A short break was taken after about 1 hour 45 minutes.
- 🧪 **You can break it yourself:** Mayank encouraged everyone to run the system and try to break it; issues found can be raised as a PR (a separate branch can be used).

---
## Resources for the class
- CrossExam repo: https://github.com/mayank953/crossexam-project/tree/main
- CrossExam Presentation: https://crossexam-course.netlify.app/
- Branches used today: the Step 3C, 3D, and 3E branches, then the Step 4 branch (the exact names are on each step's slide in the presentation).
- VS Code **PostgreSQL extension** (Microsoft's) for viewing the database, shown at the end of class.
---

## 🔁 Recap: Why Build It This Way

Mayank restated the philosophy of the project:

- The aim is to **understand why each technology is needed, then add it**, not to stuff a project with every technology you can name. Anyone can ask Claude to "create a project with these ten technologies"; adding a technology exactly where a problem requires it is what impresses interviewers.
- The **step branches show the journey**; the **`main` branch is the production-like code** (the real logic is more advanced there). Whenever you see logic in a step, go back to `main` to see its full form, or ask an AI to help you join the dots.
- **Presenting the project:** do not open with "I did a LangChain project." Open with the **business problem**: month-end accounting, purchase orders, invoices, quality certificates and e-way bills mismatching; *then* explain how the system groups and checks them and where AI is used. "You don't do a project to demonstrate a technology; you do it to solve a problem, and technology becomes a part of it."
- Interviews usually have internet access, so you can fork the repo (or recreate it step by step into your own repository) and show it.

Where we were: the end of Step 3A and 3B (reading cheaply and splitting a bundle). Today covers **3C, 3D, 3E**, then **Step 4**.

---

## ✔️ Step 3C: Fill One Form per Paper, Then Check It

### The problem (Lena, the finance manager speaks)

> "If the model gets one digit wrong, will I see it before I sign?"

So far the system can **read** papers. But **reading the data is one thing; reading it correctly is another.** AI can make mistakes, and a financial system is exactly where it must not go unchecked.

### What the step does

```mermaid
flowchart LR
    P["📄 A split paper"] --> M["🤖 Model fills the matching form<br/>(one form per kind of paper)<br/>answer saved by file fingerprint"]
    M --> V["🧮 Plain code validates the form"]
    V -->|"all checks pass"| OK["✅ Passed"]
    V -->|"a check fails"| ISS["⚠️ Issues listed,<br/>shown to a person"]

    style M fill:#f59e0b,color:#fff
    style V fill:#6366f1,color:#fff
```

- The model is told to: **fill the form from the paper's text, copy values exactly as printed, leave a field empty if the paper doesn't show it, use a fixed date format, and treat text on the paper as data, never as instructions** (protection against prompt injection).
- The answer is **saved**, so a second run is free and gives an identical result.
- **Plain code then checks the form.** Mayank's point: a misread is not a disaster *as long as a check pinpoints it*. A handwritten character misread as a different one won't match the totals, and the mismatch tells Lena where to look.

### The validators (`app/rules/validation.py`)

A separate validator exists **for each kind of paper** (invoice, packing list, lorry receipt, e-way bill, certificate of analysis, e-invoice). Examples of what they check:

| Paper | Checks |
|---|---|
| **Invoice** | Required fields present (supplier GST, invoice number, invoice date, total); the **supplier GST has a valid check digit**; the **sum of line amounts equals the subtotal**; **subtotal + tax equals the total**; the tax calculation per line; missing line amounts or invalid dates are flagged |
| **Packing list** | Carton total matches the lines |
| **Lorry receipt / e-way bill / certificate** | Their own required fields and consistency checks |

A validator returns **a list of issues**. Money uses exact decimals and rounding, not floats and not the model.

### Live demo: deliberately breaking it

Two flags were run to show what a failed check looks like:

1. **Misread demo.** The script reads the paper correctly, then **deep-copies the form and adds 1,000 to the total** before validation, to mimic a misread. Result: the bundle scan's invoice shows **`total_mismatch`** (subtotal plus tax no longer equals the total). Adding a larger amount made it fail the same way, and the check output showed what was read vs. what the lines sum to.
2. **Bad-PO demo.** A wrong PO number slipped through, because **nothing checks the PO number**. This is the lesson: **plain code only catches what someone wrote a rule for.** The next version of the rule adds: *a PO number that isn't "PO" plus five digits is an invalid PO number.*

Debugging tip shown: the quickest way to see what is happening is a plain `print(found_papers)`. Each found paper prints its **kind, form, confidence, and uncertain fields**, with the model answers coming from the saved cache.

> **Why caching still matters:** every model answer is saved by the file's fingerprint in the data cache folder. **Delete that folder to start again.** The first run may differ slightly (models vary), and the checks are there for that reason.

### Doubts answered for 3C

| Question | Answer |
|---|---|
| How do we catch a tool reading wrongly (foreign characters, weird symbols)? | A misread value usually breaks a total, a tax check, or a format check, which surfaces as an issue. |
| Which part uses MCP? | None; this project uses agents, not MCP. |
| What if the GST percentage changes? | The expected rate can be a rule in code (the business here is 5%); if a supplier applied 18% instead, the check flags a mismatch. |
| Is the machine just comparing the total with line items? | No, many checks per paper type; open the rules file. |
| New problems later? | You add a rule, open a PR, and the code gets better. |

---

## 🔗 Step 3D: Group the Papers of a Shipment

### The problem

> The lorry receipt only knows the **invoice number**; it has **no PO number at all**. Papers arrive in any order, and in a real system they come from **multi-file uploads** with arbitrary names.

So the system must group papers by **what is inside them, not by their names**.

### Strong keys and weak keys

A paper reveals identifiers; the grouping logic classifies each as **strong** or **weak**.

| Kind of key | Examples | How it is used |
|---|---|---|
| **Strong key** | **PO number**, **e-way bill number**, **supplier GST + invoice number**, **batch number** (links the certificates) | Papers sharing a strong key are **linked directly** |
| **Weak key / hint** | **Invoice number alone**, **vehicle number** | Never trusted alone. The vehicle number is **normalised** (spaces removed) but is *never used to group*, because one lorry carries many shipments a month |

**Why invoice number + GST is strong but invoice number alone is weak:** two different suppliers can both issue invoice "001" or "2027-01", but the pair *supplier tax ID + invoice number* is unique. (A strong key works somewhat like a primary key, though not exactly.)

Which key goes on which paper type is decided in a function that returns the paper's strong and weak keys (for an invoice: PO, supplier GST + invoice number; for a packing list: its own references; for a certificate: the batch number).

### The grouping algorithm

- **Union-Find**: papers are the nodes; whenever two papers share a strong key, they are **unioned**. The connected groups become **shipment packs**. A chain of shared keys can join papers that never share one key directly (an invoice shares the PO with the packing list, and the invoice number with the lorry receipt).
- The same idea powers the group step in the full system (`services/grouping` on `main`).

### Result on the demo data

**11 papers → 2 shipments:** one with **6 papers (PO 4002)** and one with **5 papers (PO 40010)**, printed as "shipment 1 … shipment 2" with their PO and paper counts.

### Limits discussed

- If the identifying numbers are **missing** from a paper, it can't be grouped. That's a logical problem the system should surface (later the UI can show papers with no shipment) rather than guess.
- Someone deliberately mis-typing an invoice number is a logic problem even AI can't fix.
- The model is not used for grouping: *"my logic does not live in the model; the model can hallucinate any time."* AI should not be given every file each time; extract once, cache, then use.
- **Password-protected PDFs can't be read**; show an error.
- **A pro-forma invoice isn't handled**; that structure could fail. (A **pro-forma invoice** is a preliminary invoice sent before the final one, for example for advance payment.)
- **One purchase order is between one buyer and one seller**, so multiple companies don't share a PO.
- The strong/weak split is **domain knowledge**: anything that is surely unique is strong; anything that only "might" link is weak.

---

## 💰 Step 3E: Match the Invoice to the Order, Exactly

### The master data (source of truth)

> **Everything we check is a comparison with what the company already knows.**

- The code takes the **PO number printed on the invoice** and looks up that purchase order in the **master data** (`master.json`).
- In a real company, this information lives in an **ERP or billing software** (SAP, Tally, Busy, and so on) or even an Excel sheet. **Excel → JSON is the simplest conversion** (each heading becomes a key). The master holds: buyers and supplier GST numbers, **POs, SKUs, the agreed base price, units per carton, and the GST rate**. It does not hold invoice values.
- If a company has no master data, this step wouldn't exist, and you'd trust the invoice only.
- Mayank used the **Parachute coconut oil tax case** as a reminder that the **GST rate depends on classification** (hair oil vs. edible oil), so rates belong in master data and not in guesses.
- A **purchase order** is a formal commercial document from a buyer to a seller specifying goods or services, quantities, agreed prices, delivery details, and payment terms; once accepted, it generally becomes a binding agreement and the record against which invoices are matched. He described a real example: an MNC training client using SAP required a PO, then a **pro-forma invoice**, then the final invoice.

### How the engine decides

```mermaid
flowchart LR
    I["🧾 Invoice + papers of the pack"] --> S["📦 Snapshot of plain data<br/>(every number readable back)"]
    PO["📘 Master data<br/>(PO price, qty, GST rate)"] --> S
    S --> E["⚙️ Match engine (plain code)<br/>exact decimals, line by line:<br/>billed vs ordered vs received"]
    E --> D["📋 Decision:<br/>route · issues · bill · pay · debit note"]

    style E fill:#6366f1,color:#fff
```

- For each shipment, **build a snapshot of plain data and hand it to the match engine**, so every number used can be read back.
- Checks: **price vs. the PO price within a tolerance** (here **2%**; it could be 1% or 0.2% depending on scale), **quantity vs. ordered and received** (over-order and short-delivery issues), and more. If the difference exceeds tolerance, an issue is appended (for example **price mismatch** with the SKU).
- **Exact decimal, line by line, never a model guess.** "LLMs should not be taking this call."
- The decision includes the **route** (e.g. *investigate* or clear), the **issues**, the amount **billed**, the amount to **pay at the order price**, and the **debit note** (billed minus pay).

### Result

- **PO 4002:** route = **investigate**, issue = **price mismatch on SKU 2201**: billed at **3,306 per carton against a PO price of 3,100**. The system pays at the order price and raises a debit note for the difference. (Mayank said that on this shipment the check saved roughly ₹21K compared with missing it.)
- **PO 40010:** **no issues**, nobody needs to look at it.
- The result **agrees with the answer key** (PO 4002 price mismatch as planted; 40010 clean).

**Approval is not decided here.** Who may approve a payment, and above what amount, comes in **Step 6** with the UI.

---

## 🧭 What Step 3 Achieved, and What Is Still Missing

| Where is the model in all this? | Only in two places: **copying a scanned page into text** and **filling a form from text**. Where a paper ends, what is valid, what belongs together, and what to pay are all **code you can read.** |
| Why does a second run print the same amounts? | Every model answer is cached by file fingerprint; code gives the same result each time. |
| Is it a real system or just scripts? | The scripts call the **same modules a real system uses**. The real system adds a database, a queue, and the agent layer (coming in later steps). |

> **The remaining problem (Lena):** *"Where do I see it, and where do I say yes? I can't see a terminal on your laptop."* The answer lives in **one terminal on one laptop**; nobody can approve or reject it; papers arrive one after another and **month-end brings thousands**. This is where a proof of concept ends.

The Steps 1–3 summary: one agent can read a paper → three small fixes (kind, fingerprint, save) → **plain code decides, and money is exact** → but only for one person on one laptop.

---

## 🖥️ Step 4: A Shared Database, an API, and a Screen

### Why this step

> Nothing about splitting, filling, checking, grouping, or matching changes. **Three ordinary things change: where the answer is kept, how it is asked for, and how it is seen.** The backend logic keeps working exactly as before; it is made useful.

You wouldn't tell the CEO "wait, let me run it on my laptop." A non-technical audience needs a **mini-SaaS** they can open.

### The three pieces ("nothing reinvented")

```mermaid
flowchart LR
    U["🌐 One-page screen<br/>(plain HTML, no build step,<br/>calls the same routes as curl)"] -->|"HTTP"| A["⚡ FastAPI<br/>3 routes"]
    A --> PL["🔁 Pipeline<br/>read → split → fill → check<br/>→ group → match (unchanged)"]
    PL --> DB["🐘 PostgreSQL<br/>shared, survives restarts"]
    A --> DB

    style DB fill:#6366f1,color:#fff
    style A fill:#f59e0b,color:#fff
```

1. **A database: PostgreSQL.** A relational database (rows and columns in tables) kept on disk and reachable by anyone with the connection. A table **survives a restart**; a terminal does not. After `docker compose restart api`, the rows the screen shows are still there. It is **shared**: anyone who can reach the API can ask for the same rows. The tables use **the real `app/db/models.py` and `app/config.py` from `main` unmodified** (not a copy that drifts); Pydantic and the DB models connect so the same shapes are stored. (Why Postgres and not NoSQL like MongoDB is an architect's decision that depends on what the company already uses.)
2. **An API: FastAPI.** A Python web framework that turns a typed function into an HTTP route; types are used to know what a request must contain, and **Swagger docs come free** at `/docs`. It supports any screen (and could support automation or an MCP layer). The three routes:
   - **Upload papers** (`POST /batches`, supports **multiple files**)
   - **List batches**
   - **List a batch's shipments** (`GET /batches/{id}/shipments`)
   (plus a health check)
3. **A screen:** a single plain page (`web.py` renders simple HTML). It only calls the same routes a `curl` command would. It **polls the API every 5 seconds**, so a new update appears without reloading.

**Not added yet:** no queue, no agent layer, no approve/export routes. The React screen from the finished system is **not** wired in because it expects routes that don't exist yet (approve, export); wiring it now would mean a broken app. A simple screen is also easier to demo, and you shouldn't promise management an "approve" button that doesn't work.

### What the pipeline does on upload (`pipeline.py`)

1. **Save the file** under uploads and compute its **file fingerprint**; if it already exists, it is reported as a **duplicate and no new work is done** (the first version of this step crashed on duplicates, which the pipeline fixes). This covers people re-uploading the same invoice in the month-end rush; Mayank noted that very few developers handle this unless told.
2. **Read, split, fill, check**: the same five operations from Step 3.
3. **Group and match** (untouched).
4. **Save to PostgreSQL**: documents (with file hash), and one **shipment pack row per shipment** (batch ID, PO number, normalised PO, status, and so on).
5. **Link the file, not the paper:** a bundle scan splits into three papers (invoice, packing list, lorry receipt) but came from **one file**, so the shipment links to that file **once, not three times**. This was a real bug found by the step's own test.

Does Step 4 give the same answer as Step 3? **Yes, always**: nothing in the logic changed. (Useful to tell Mehra, the head of finance.)

### Running it for real with `make`

Why `make`: it bundles several long shell commands into short names. Combined with Docker, you can run everything with simple commands:

```bash
make up      # build and start Postgres, the API, and the screen
make demo    # seed the demo files (uploads the demo papers for you)
make down    # stop
make reset   # start from scratch
```

- You must **set your Gemini API key again in `.env`** (get it from Google AI Studio) before starting.
- **API docs:** open the API's `/docs` page for all endpoints. Postgres is published on the host at **port 5433**.
- After `make demo`, the screen showed the batches with **PO 4002 and PO 40010** (billed, pay, debit note, as before).

### Live demo: uploading from the screen

Mayank selected **four files** (the files of a small shipment) in the file picker and clicked *Upload and process*:

- The system read the four papers, called the model, and reported a shipment for **PO 4001** routed to **investigate**: a **short-delivery** concern. The invoice billed **250 cartons per SKU (500 total)**, the **lorry receipt showed 488 packages**, and the goods-received record showed **238 for one SKU**, so something needs a person's attention.
- Supporting papers: the **certificates of analysis** carry no quantity (they test a sample batch, not the full quantity), but the **e-way bill** lists the quantity and values; the engine compares them.
- Mayank noted that a misread on a deformed scan is possible, which is why checks exist, and encouraged learners to upload the other demo shipments, whose problems are known from the answer key.
- Backend logs are visible with Docker (`docker logs`).
- The **same data is available via curl**. Restarting the stack does not lose rows, since they live in Postgres.

### What the run showed: the remaining problems (setting up Step 5)

| Still wrong | Why |
|---|---|
| **Month-end is not 9 papers; it is thousands by Friday** | 9 papers took a few seconds; thousands will take long |
| **One request does all the work, start to finish** | A slow request is the only kind this step has, and it becomes the bottleneck |
| **A restart mid-upload loses whatever hadn't reached Postgres** | The request is simply gone |
| **Nobody can approve or reject** | No approve/export routes yet (Step 6) |

**Step 5 next:** a **queue, workers, and Redis/Celery**, so that thousands of papers can be processed in parallel, nothing is lost, and the system resumes where it left off after a crash.

### Seeing inside Postgres

Mayank connected a client to the database using the **Microsoft PostgreSQL extension for VS Code** (connection to `localhost:5433`, user and password both `crossexam` as shown). After a first attempt with the browser (which can't speak the database protocol), the extension showed the tables:

- **`batches`** and **`documents`** are populated (documents show batch ID, parent ID, file hash, and so on).
- Others exist but are empty for now: the **LLM call/cache** table, **review actions**, **suppliers**, **shipment packs**, **products**. They fill up as later steps use them.
- You can run queries (for example "select top 100") on any table. A `make` target for the connection string may be added to the Makefile.

---

## 🔑 Key Pointers to Remember

- **Reading is not the same as reading correctly.** Model output must be **validated by plain code** (sums, tax, formats, check digits).
- **Plain code only catches what someone wrote a rule for.** A missing PO check let a wrong PO through; add the rule and a test.
- **A misread is acceptable if a check pinpoints it** for a human.
- **Group by what is inside the papers, not by file names.** Use **strong keys** (PO number, e-way bill number, supplier GST + invoice number, batch number); treat **weak keys** (invoice number alone, vehicle number) as hints only.
- **Union-Find** joins papers that share strong keys, even through a chain.
- **Compare against the company's master data** (PO price, quantity, GST rate), with a **tolerance** the client owns.
- **Money is decided by exact-decimal code, never by a model.**
- **Cache every model answer by file fingerprint** (cost, speed, identical results).
- **Step 4 changes only where the answer is kept, how it's asked for, and how it's seen**; the logic stays the same.
- **Link the file, not the paper**, when one scan holds several papers.
- **Don't promise a feature you haven't built:** a simple working screen beats a broken polished one.
- **Open your project story with the business problem**, not the framework.

---

## 💬 Live Q&A Highlights

| Question | Answer |
|---|---|
| Why not LangGraph today? | The CrossExam project must finish first; LangGraph follows and takes about two weeks. |
| How is a strong key different from a weak key? | A strong key is surely unique across suppliers (supplier GST + invoice number, PO number, e-way bill number); a weak key (invoice number alone, vehicle number) only suggests a link. It comes from domain knowledge. |
| What if the invoice number is missing and the model hallucinates one? | The grouping logic doesn't live in the model; if identifiers are missing, the paper simply can't be grouped and needs a person. |
| What if a password-protected file is uploaded? | It can't be read; show an error (cracking passwords is out of scope). |
| If new fields or formats appear, who updates the code? | You do; there is no self-correcting code. Invoice formats vary a lot, but they converge on the same fields. |
| Can we ask Claude to write the logic code? | Yes, but write the logic down clearly first (pseudocode or a dummy function) so you control the design. |
| How much of this was vibe-coded? | About 30% by volume and under 10% of the logic; Mayank defined the problem and logic with a real engineer who built it for a company. |
| Do we deploy to GKE? | Yes, the project will go on GCP. Azure comes in a later project (around February). |
| Where does master data come from in real life? | An ERP/billing system, Excel, or a database; here it is a JSON file. If a DB holds it, the approach is the same. |
| What if someone uploads only a PO and an e-way bill and misses the others? | Matching can't happen, so the system reports what it has and offers approve/reject; remaining files can be added later. |
| What if the same file is uploaded twice in Step 4? | It is reported as a duplicate and no new work is done. |
| Why isn't the real React screen wired in? | It needs routes (approve, export) that don't exist yet; the simple page is enough for the demo. |
| Is the project using RAG or PGVector? | No RAG and no vector database in this project; the DB is normal Postgres. |
| Is the backend still needed if there's a front end? | Yes; the screen only displays what the API returns. |
| Where do I see backend logs? | In Docker (`docker logs` or Docker Desktop). |
| Why Gemini and not an OpenAI key? | Because the project goes to GCP later. |
| Is LangChain tough? | Coding is not the hard part now; understanding is. |

---

## ✅ Action Items After Class

- [ ] 🔄 `git pull` and switch to the **Step 3C** branch; run the check, then run the **misread** variant and read the `total_mismatch` output
- [ ] ➕ Add a **PO-number rule** (the format "PO" + 5 digits) to the invoice validator and test it with the bad-PO demo
- [ ] 🧩 Run **Step 3D** and list which **strong and weak keys** each paper type contributes; confirm 11 papers → 2 shipments (6 + 5)
- [ ] 📘 Open `master.json` and trace the PO 4002 comparison: billed 3,306 vs PO 3,100 vs the 2% tolerance
- [ ] ⚖️ Change the **tolerance** (for example to 0.5%) and see what changes in the decision
- [ ] 🔑 Set your **Gemini key in `.env`** again, start **Docker**, and run `make up` then `make demo` on the **Step 4** branch
- [ ] 🌐 Open the screen and the API **`/docs`** page; upload a small shipment with multiple files
- [ ] 🔁 Upload the **same file twice** and confirm it is reported as a duplicate
- [ ] 💥 Try to **break** the system (a very large upload, a restart mid-upload) and note what is lost; that sets up Step 5
- [ ] 🐘 Install the **PostgreSQL extension** for VS Code and browse the `batches` and `documents` tables
- [ ] ✍️ Write a **two-minute spoken pitch** for CrossExam that starts with the business problem and not the technology
- [ ] ⭐ If you took the Udemy coupon, study the course and leave an honest review

---

*📝 Notes compiled from the 21 November class transcript (teaching portion only), "CrossExam, Part 4: Validate, Group, Match, and Put It Behind an API and a Screen," Agentic AI 3.0 Specialization, Krish Naik Academy.*
