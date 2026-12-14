# Class 36 · Sat 21 Nov 2026 · CrossExam: validate, group, match, then API + DB + screen

> The class finished CrossExam Step 3 (check, group, match) and built Step 4, which puts the same logic behind FastAPI, Postgres and a one-page screen.

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-21.vtt](../transcripts/2026-11-21.vtt) · **Recording:** 3 h 44 min · **Full notes:** [2026-11-21-crossexam-validate-group-match-api.md](../notes/2026-11-21-crossexam-validate-group-match-api.md)

## The class at a glance

```mermaid
flowchart LR
 A["Validate filled forms"] --> B["Group by strong keys"]
 B --> C["Match with master data"]
 C --> D["Postgres and FastAPI"]
 D --> E["One page screen"]
 E --> F["Upload and review"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/07-crossexam/` | [open](../modules/07-crossexam) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `crossexam-project` | [GitHub](https://github.com/mayank953/crossexam-project) | [ZIP](https://github.com/mayank953/crossexam-project/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/crossexam-project.git` |
| Slides | CrossExam course presentation | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) |  |
| Code | Step 3C check script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/ladder/step3/c_check.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/ladder/step3/c_check.py) |
| Code | run.sh | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/run.sh) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/run.sh) |
| Code | Rules: validation.py | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/app/rules/validation.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/app/rules/validation.py) |
| Code | Step 3D group script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/ladder/step3/d_group.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/ladder/step3/d_group.py) |
| Code | Grouping service with union-find | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/app/services/grouping.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/app/services/grouping.py) |
| Code | Step 3E match script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/ladder/step3/e_match.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/ladder/step3/e_match.py) |
| Code | Master data file | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/demo-data/master.json) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/demo-data/master.json) |
| Code | Match engine | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/app/rules/match_engine.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-3-plain-code/app/rules/match_engine.py) |
| Code | DB models (same as main) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/app/db/models.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-4-api-db-screen/app/db/models.py) |
| Code | Step 4 API routes | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/api.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-4-api-db-screen/ladder/step4/api.py) |
| Code | Step 4 screen page | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/web.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-4-api-db-screen/ladder/step4/web.py) |
| Code | Step 4 pipeline and orchestrate | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/pipeline.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-4-api-db-screen/ladder/step4/pipeline.py) |
| Code | Makefile | [github.com](https://github.com/mayank953/crossexam-project/tree/build/step-4-api-db-screen/Makefile) |  |
| Code | Seed demo script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/seed_demo.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-4-api-db-screen/ladder/step4/seed_demo.py) |
| Doc | Four demo files for a small shipment | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0001_bundle_scan.pdf) | [download](https://github.com/mayank953/crossexam-project/raw/main/demo-data/files/0001_bundle_scan.pdf) |
| Code | docker-compose.yml | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/docker-compose.yml) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-4-api-db-screen/docker-compose.yml) |
| Transcript | `2026-11-21.vtt` | [open](../transcripts/2026-11-21.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-21.vtt) |
| Notes | `2026-11-21-crossexam-validate-group-match-api.md` | [open](../notes/2026-11-21-crossexam-validate-group-match-api.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-21-crossexam-validate-group-match-api.md) |

## What was taught

The instructor recapped why CrossExam is built step by step, then ran Step 3C, where plain code validates each filled form and a deliberate +1000 change to a total shows how a mismatch is caught. Step 3D groups papers into shipments using strong and weak keys and a union-find, giving 11 papers in 2 shipments. Step 3E matches the invoice against master.json with a 2 percent price tolerance and finds a price mismatch on PO 4002. After a break and a look at the course roadmap, Step 4 was shown: Postgres, three FastAPI routes, a plain HTML page, run with make up and make demo, a live four-file upload, and the tables viewed through a VS Code Postgres extension. The class closed with open Q&A on file storage, logs, Docker and what survives make down.

## Main ideas

- Reading a paper is not the same as reading it correctly, so plain code validates every model-filled form (sums, tax, check digits, formats).
- A misread is acceptable when a check pinpoints it for a person; code only catches what someone wrote a rule for, so each field worth trusting needs its own rule.
- Group papers by what is inside them, using strong keys (PO number, e-way bill number, supplier GST plus invoice number, batch number) and treat weak keys like invoice number alone or vehicle number as hints only.
- Grouping and money decisions live in plain code, not in the model, because a model can hallucinate; the model only reads pages and fills forms.
- Matching compares the invoice with master data (PO price, quantity, GST rate) using exact decimals and a client-owned tolerance.
- Cache model answers by file hash so repeat runs are free and identical, and report duplicate uploads instead of redoing work.
- Step 4 changes only where the answer is kept, how it is asked for and how it is seen; the pipeline logic stays the same.
- A simple working screen beats a polished one that is not finished, and a project story opens with the business problem, not the framework.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:04:42](../transcripts/2026-11-21.vtt#L204) | Why CrossExam, step by step | Recapped the FDE project and its 8-step branch structure; LangGraph comes in a later class. |
| [00:15:37](../transcripts/2026-11-21.vtt#L709) | Step 3C: fill a form, then check it | Explains adding technology only when a problem needs it, then starts Step 3C and the finance manager's question about a wrong digit. |
| [00:24:58](../transcripts/2026-11-21.vtt#L1079) | Deliberate misread demo | Runs the clean case, then the case where the form total is raised by 1000 and validation reports total_mismatch. |
| [00:32:53](../transcripts/2026-11-21.vtt#L1479) | Walk through validation.py | Reads the invoice validator: required fields, line sum vs subtotal, tax and total checks, one validator per paper type. |
| [00:48:48](../transcripts/2026-11-21.vtt#L2139) | Step 3D: grouping shipments | Runs d_group; papers are grouped by keys inside them, not by file name. |
| [00:55:03](../transcripts/2026-11-21.vtt#L2464) | Strong keys vs weak keys | Explains strong keys, why vehicle number is only a hint, and the result of 11 papers into 2 shipments. |
| [01:21:27](../transcripts/2026-11-21.vtt#L3744) | Step 3E: match against master data | Introduces master.json as the source of truth, ERPs, SKUs, GST rate and the 2 percent tolerance. |
| [01:27:29](../transcripts/2026-11-21.vtt#L4014) | Match result for PO 4002 and 40010 | PO 4002 gets route investigate with a price mismatch on SKU 2201 (3306 vs 3100); PO 40010 is clean. |
| [01:36:47](../transcripts/2026-11-21.vtt#L4444) | What Step 3 still needs | Everything lives in one terminal on one laptop; approval by a person and month-end volumes of thousands of papers are what Step 4 and later steps address. |
| [02:01:04](../transcripts/2026-11-21.vtt#L5024) | Course roadmap | Shared the course roadmap: a January batch, LangGraph, RAG and MCP, with the course about 40 percent done. |
| [02:12:16](../transcripts/2026-11-21.vtt#L5469) | Step 4: Postgres and FastAPI | Explains the three changes (database, API, screen) and the shared real models.py from main. |
| [02:30:55](../transcripts/2026-11-21.vtt#L6234) | Pipeline, duplicates and one file link | Describes hash-based duplicate handling, saving documents and shipment packs, and linking the file once, not per paper. |
| [02:35:52](../transcripts/2026-11-21.vtt#L6429) | make up and make demo | Sets the Gemini key in .env, runs make up and make demo, opens the screen and the API /docs page. |
| [02:42:16](../transcripts/2026-11-21.vtt#L6684) | Live four-file upload | Uploads four files from the screen and gets PO 4001 routed to investigate for a short delivery (488 vs 500 cartons). |
| [03:04:17](../transcripts/2026-11-21.vtt#L7554) | Viewing Postgres in VS Code | Connects the Postgres extension to port 5433 and browses the batches and documents tables. |
| [03:37:12](../transcripts/2026-11-21.vtt#L9609) | Data and make down | Runs make down then make up; the documents table starts empty because volumes are removed by design, and a named volume would keep the data. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:04:42](../transcripts/2026-11-21.vtt#L204) | CrossExam course presentation | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) | The course slides and recap; slide C opens the code and the slides carry the step text. |
| [00:21:52](../transcripts/2026-11-21.vtt#L969) | Step 3C check script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/ladder/step3/c_check.py) | Run with run.sh; reads papers, optionally adds 1000 to the total, then calls validate. |
| [00:23:25](../transcripts/2026-11-21.vtt#L1014) | run.sh | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/run.sh) | Builds the Docker image and runs the step 3 scripts. |
| [00:32:53](../transcripts/2026-11-21.vtt#L1479) | Rules: validation.py | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/app/rules/validation.py) | Invoice validator walked through, with the fuller version on main for comparison. |
| [00:48:48](../transcripts/2026-11-21.vtt#L2139) | Step 3D group script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/ladder/step3/d_group.py) | Run to group 11 papers into 2 shipments and print PO and paper counts. |
| [00:58:10](../transcripts/2026-11-21.vtt#L2629) | Grouping service with union-find | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/app/services/grouping.py) | Shows the key function (strong and weak keys) and find/union. |
| [00:51:55](../transcripts/2026-11-21.vtt#L2309) | Sample invoice examples | Shown on screen in class | Opened several example invoice images to show how formats vary. |
| [01:21:27](../transcripts/2026-11-21.vtt#L3744) | Step 3E match script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/ladder/step3/e_match.py) | Run to snapshot each shipment, call the match engine and print route, bill, pay and debit note. |
| [01:22:59](../transcripts/2026-11-21.vtt#L3819) | Master data file | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/demo-data/master.json) | Shows buyers, SKUs, base price, units per carton and GST rate used for the PO comparison. |
| [01:35:17](../transcripts/2026-11-21.vtt#L4379) | Match engine | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-3-plain-code/app/rules/match_engine.py) | Shows the price and quantity checks against tolerance and the decision output. |
| [02:13:46](../transcripts/2026-11-21.vtt#L5524) | DB models (same as main) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/app/db/models.py) | Shown from main to explain that Step 4 uses the real schema, not a copy. |
| [02:19:58](../transcripts/2026-11-21.vtt#L5774) | Step 4 API routes | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/api.py) | Shows the batches and health routes (GET and POST). |
| [02:21:35](../transcripts/2026-11-21.vtt#L5824) | Step 4 screen page | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/web.py) | Shown as one simple rendered HTML page. |
| [02:30:55](../transcripts/2026-11-21.vtt#L6234) | Step 4 pipeline and orchestrate | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/pipeline.py) | Shows read, split, fill, check, group, match and saving to Postgres; orchestrate.py handles file hash and duplicates. |
| [02:32:31](../transcripts/2026-11-21.vtt#L6309) | Makefile | [github.com](https://github.com/mayank953/crossexam-project/tree/build/step-4-api-db-screen/Makefile) | Explains make up, demo, down and reset as short names for Docker commands. |
| [02:37:26](../transcripts/2026-11-21.vtt#L6509) | Seed demo script | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/ladder/step4/seed_demo.py) | Run by make demo to upload the demo papers. |
| [02:35:52](../transcripts/2026-11-21.vtt#L6429) | Swagger API docs page | Live demo in class | The /docs page of the running API lists the endpoints; local address only. |
| [02:42:16](../transcripts/2026-11-21.vtt#L6684) | Four demo files for a small shipment | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0001_bundle_scan.pdf) | Demo files for a small shipment, including the bundle scan, picked in the upload dialog and routed as PO 4001. |
| [03:04:17](../transcripts/2026-11-21.vtt#L7554) | VS Code PostgreSQL extension | Tool used in class | Connected to localhost 5433 to browse batches and documents tables and run select queries. |
| [03:11:03](../transcripts/2026-11-21.vtt#L7924) | docker-compose.yml | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-4-api-db-screen/docker-compose.yml) | Shown as where the Postgres user, password and port are set. |

## Code folders

- [`modules/07-crossexam`](../modules/07-crossexam)
- <https://github.com/mayank953/crossexam-project>

## Questions from class

- [00:42:30](../transcripts/2026-11-21.vtt#L1874) **How do we catch a tool reading characters wrongly?** A misread value usually breaks a total, a tax check or a format check, which shows up as an issue.
- [00:42:30](../transcripts/2026-11-21.vtt#L1874) **How does it handle a GST percentage change?** The rate is a rule in code (5 percent here); if a supplier applies 18 percent the check flags a mismatch.
- [01:04:25](../transcripts/2026-11-21.vtt#L2909) **What if a password-protected file is uploaded?** It cannot be read, so the system shows an error; opening protected files is out of scope.
- [01:06:00](../transcripts/2026-11-21.vtt#L2989) **How do you tell strong keys from weak keys?** Anything surely unique is strong, for example supplier GST plus invoice number; invoice number alone or vehicle number is only a hint. It is domain knowledge.
- [01:09:09](../transcripts/2026-11-21.vtt#L3164) **How was the project built?** AI assistance helped write part of the code; the problem and the logic were defined with a real engineer.
- [01:10:44](../transcripts/2026-11-21.vtt#L3229) **Do new invoice formats need new logic?** Yes, you add rules; formats tend to converge on the same fields, but the rules do not correct themselves.
- [01:12:17](../transcripts/2026-11-21.vtt#L3304) **Can Claude write the Python once the logic is known?** Yes, but write the logic down first as pseudocode or a dummy function.
- [02:24:46](../transcripts/2026-11-21.vtt#L5944) **What if only a PO and an e-way bill are uploaded?** Matching cannot run, so the system reports what it has and offers approve or reject.
- [02:24:46](../transcripts/2026-11-21.vtt#L5944) **Is PGVector or RAG used in this project?** No, it is a normal Postgres database with no vector search; an advanced RAG project starts in December.
- [02:45:19](../transcripts/2026-11-21.vtt#L6809) **Where can backend logs be seen?** In Docker; the code currently logs HTTP calls only, so a logger is added in the code for more detail.
- [03:13:57](../transcripts/2026-11-21.vtt#L8094) **Where does the code connect to Postgres and where does an upload get saved?** The ingest function in orchestrate.py hashes each file, skips existing ones and writes documents through the DB layer; the browser network tab shows the 5-second polling.
- [03:16:30](../transcripts/2026-11-21.vtt#L8234) **Are the raw files stored in Postgres?** No. Postgres holds rows; files are saved to an uploads folder, and for production the instructor suggests S3 or a bucket.
- [03:25:32](../transcripts/2026-11-21.vtt#L8859) **Why can the browser not open localhost 5433?** Postgres speaks its own protocol, not HTTP, so a database client such as the VS Code extension is needed.
- [03:37:12](../transcripts/2026-11-21.vtt#L9609) **Does data survive make down and make up?** No, in the demo the tables are empty afterwards because volumes are removed by design; a named volume in docker-compose would keep the data.
- [03:08:50](../transcripts/2026-11-21.vtt#L7789) **Why Gemini and not an OpenAI key?** Because the project will deploy on GCP later.

## Assignments

- Pull the repo, run Step 3C, the misread case and the bad-PO case, and add a PO-number format rule.
- Run Step 3D and Step 3E, and try changing the tolerance.
- Set the Gemini key in .env, run make up and make demo on the Step 4 branch, and upload files from the screen.
- Extend the project with your own improvements on a separate branch and raise them as a pull request.
- Revise the earlier parts before the next class, which covers queues, workers and cloud.

## About the recording

- The break runs from 01:49:11 to 02:01:04.
- Open Q&A with several students runs from about 03:10:00 to the end of the recording.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 35: CrossExam build: one agent, fingerprint, read cheaply, split](../classes/2026-11-15-crossexam-build-one-agent-fingerprint-read.md) · [All classes](../classes/README.md) · [Class 37: CrossExam: queues, approval agent, observability](../classes/2026-11-22-crossexam-queues-approval-agent-observability.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
