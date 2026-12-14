# Class 34 · Sat 14 Nov 2026 · CrossExam: from vague ask to problem, Step 0 setup

> The instructor recapped the two-layer design, defined the client's paper vocabulary and demo data, then ran Step 0 (clone, make setup, make check) and took a long Q&A.

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-14.vtt](../transcripts/2026-11-14.vtt) · **Recording:** 4 h 25 min · **Full notes:** [2026-11-14-crossexam-problem-framing-and-step-0-setup.md](../notes/2026-11-14-crossexam-problem-framing-and-step-0-setup.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/07-crossexam/` | [open](../modules/07-crossexam) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `crossexam-project` | [GitHub](https://github.com/mayank953/crossexam-project) | [ZIP](https://github.com/mayank953/crossexam-project/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/crossexam-project.git` |
| Site | CrossExam course slides page | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) |  |
| Code | Celery app | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/workers/celery_app.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/workers/celery_app.py) |
| Code | Agents and tools | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/agents.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/agents/agents.py) |
| Code | Makefile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Makefile) |  |
| Doc | .env.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.env.example) | [download](https://github.com/mayank953/crossexam-project/raw/main/.env.example) |
| Code | Dockerfile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Dockerfile) |  |
| Doc | Demo papers (51 files) | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0002_bundle_scan.pdf) | [download](https://github.com/mayank953/crossexam-project/raw/main/demo-data/files/0002_bundle_scan.pdf) |
| Doc | Master data | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/master.json) | [download](https://github.com/mayank953/crossexam-project/raw/main/demo-data/master.json) |
| Doc | Answer key | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/ground_truth.json) | [download](https://github.com/mayank953/crossexam-project/raw/main/demo-data/ground_truth.json) |
| Doc | PO 4002 e-way bill and certificates | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0002_ewaybill.pdf) | [download](https://github.com/mayank953/crossexam-project/raw/main/demo-data/files/0002_ewaybill.pdf) |
| Doc | PO 4003 e-invoice and LR photo | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0003_einvoice.json) | [download](https://github.com/mayank953/crossexam-project/raw/main/demo-data/files/0003_einvoice.json) |
| Transcript | `2026-11-14.vtt` | [open](../transcripts/2026-11-14.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-14.vtt) |
| Notes | `2026-11-14-crossexam-problem-framing-and-step-0-setup.md` | [open](../notes/2026-11-14-crossexam-problem-framing-and-step-0-setup.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-14-crossexam-problem-framing-and-step-0-setup.md) |

## What was taught

The class began with a check of the new hosted course pages and a recap of the CrossExam solution: Celery plus Redis for volume, LangChain agents for judgment, five agents, and an interactive slide that scores four designs. He then explained how the build is split into branch-per-step stages and defined the client's terms (paper, shipment, bundle, purchase order, form, model). After a break he cloned the repo live, switched to the Step 0 branch and ran make setup and make check. The rest was the demo data: the 51 papers, shipment PO 4002 with its price mismatch and debit note, the answer key, eight things that can go wrong, and the four stretches of the plan. About 80 minutes of questions on teams, evals, cost, OCR, ERP and setup closed the class.

## Main ideas

- Different problems need different tools: Celery and Redis handle volume and crash safety, LangChain agents handle judgment on one paper or pack.
- The split is: simple logic goes to code, anything needing judgment goes to an agent, and anything critical goes to a person. Code does all money sums.
- The design-scoring slide shows the best design depends on what the client weights most. With exact money first, 'AI reads, code decides' wins.
- An FDE project starts vague on purpose. The problem, not the code, decides what gets built, so learn the client's lingo first.
- Build step by step on branches and add a part (queue, database, cloud) only when the previous step shows a problem it solves.
- Step 0 proves the environment with one command and no model call: Docker works, demo papers exist, the key slot is there.
- An answer key written before any code lets you measure the system: find every planted problem, invent nothing on the clean shipment, get every amount exact.
- Scanned papers cannot be copied as text, so a vision model reads them. Document text is untrusted and can carry a prompt-injection line.
- A price mismatch is fixed with a debit or credit note, not by editing or deleting the invoice.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:11:30](../transcripts/2026-11-14.vtt#L100) | Repo and course roadmap | Shows the GitHub repo and where CrossExam sits: LangChain and MCP done, Meridian done, then LangGraph and more projects. |
| [00:33:13](../transcripts/2026-11-14.vtt#L872) | Two layers: volume and judgment | Celery and Redis for volume, LangChain agents for judgment, with app/workers/celery_app.py opened. |
| [00:36:18](../transcripts/2026-11-14.vtt#L948) | Five agents, tools and rules | Walks the agents and the read and write tools, the page image tool, and the rules that code has the last word and ERP export is not a tool. |
| [00:39:21](../transcripts/2026-11-14.vtt#L1044) | Design-scoring slide | Sets weights for exact money, messy paper, explainability, cost and testability to compare four designs. |
| [01:00:13](../transcripts/2026-11-14.vtt#L1688) | Branch-per-step repo | Shows the step branches on GitHub and why branches replace one growing repo. |
| [01:04:56](../transcripts/2026-11-14.vtt#L1840) | Client lingo | Defines paper, shipment, bundle, purchase order, form and model, then shows the demo bundle scan. |
| [01:19:27](../transcripts/2026-11-14.vtt#L2364) | Slide colour code and step ladder | Explains the five-colour slide code and the Step 0 to Step 3 ladder, then ends at a break. |
| [01:42:08](../transcripts/2026-11-14.vtt#L2736) | Step 0 live: clone and branches | Clones the repo; remote branches are not visible at first and a fetch is needed, then he switches to the Step 0 branch. |
| [01:49:50](../transcripts/2026-11-14.vtt#L3004) | Step 0 files, make setup, make check | Walks .env, Dockerfile and Makefile, runs make setup and make check, then docker build; the IT lead role play comes in here. |
| [02:05:24](../transcripts/2026-11-14.vtt#L3608) | Setup troubleshooting | Handles git clone permission errors, missing make on Windows and Docker Desktop, then shows the demo data file types. |
| [02:24:11](../transcripts/2026-11-14.vtt#L4276) | Shipment PO 4002 walkthrough | Goes through the invoice, packing list, lorry receipt, e-way bill and quality certificates, then the 3,306 versus 3,100 price mismatch. |
| [02:41:18](../transcripts/2026-11-14.vtt#L4968) | Debit and credit notes | Explains debit and credit notes with a 150 versus 175 example and why invoices are not edited or deleted. |
| [02:49:04](../transcripts/2026-11-14.vtt#L5252) | Answer key and planted problems | Reviews the 10 shipments, 9 with a planted problem, including the prompt-injection invoice, and what counts as a pass. |
| [02:55:08](../transcripts/2026-11-14.vtt#L5484) | Four stretches of the plan | Lays out the steps from the laptop to people, seeing inside, and cloud; also answers why not one big agent or plain OCR. |
| [03:03:20](../transcripts/2026-11-14.vtt#L5792) | Open Q&A | Questions on a future system design course, splitting work across a team, evals, incremental delivery and who approves. |
| [03:53:12](../transcripts/2026-11-14.vtt#L8188) | Q&A on late documents and ERP | Discusses papers arriving late in a batch, and how this system differs from existing ERP tools. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:11:30](../transcripts/2026-11-14.vtt#L100) | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project) | Shown on GitHub as the repo with all code; learners are asked to fork it. |
| [00:20:48](../transcripts/2026-11-14.vtt#L464) | CrossExam course slides page | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) | Opened to check that modules, links and downloads, and the progress marks load; he plans to move it off Netlify. |
| [00:26:54](../transcripts/2026-11-14.vtt#L680) | Complete architecture diagram | not in the repo | Shown on screen as the full architecture (web, API, cron, Redis, workers, agents); the exact file is unclear, docs/architecture.png may be the same image. |
| [00:34:46](../transcripts/2026-11-14.vtt#L916) | Celery app | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/workers/celery_app.py) | Opened to show where the volume layer lives. |
| [00:36:18](../transcripts/2026-11-14.vtt#L948) | Agents and tools | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/agents.py) | Walked through the classifier, extractor and reconcile functions and the read and write tools (app/agents/tools/read_tools.py, write_tools.py). |
| [00:39:21](../transcripts/2026-11-14.vtt#L1044) | Design-scoring slide | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) | Interactive slide with weights for four designs; he moves the sliders to show the winner changes. |
| [00:50:36](../transcripts/2026-11-14.vtt#L1424) | Running CrossExam web app | not in the repo | Local running app shown with batches, review queue and an e-way bill value mismatch. |
| [01:00:13](../transcripts/2026-11-14.vtt#L1688) | Step branches | [github.com](https://github.com/mayank953/crossexam-project) | Branches build/step-0-start onward are shown on GitHub; he was still pushing them during class. |
| [01:49:50](../transcripts/2026-11-14.vtt#L3004) | Makefile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Makefile) | Explained as a short-name runner for make setup and make check. The Step 0 branch version has a check target; the main version differs. |
| [01:49:50](../transcripts/2026-11-14.vtt#L3004) | .env.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.env.example) | Copied to .env; he stresses .env must be in .gitignore. |
| [01:49:50](../transcripts/2026-11-14.vtt#L3004) | check.py and run.sh | not in the repo | Step 0 scripts that build the image and check Python, demo papers, answer key, master data, Gemini key and libraries; not present in the main file list, so path unconfirmed. |
| [02:02:11](../transcripts/2026-11-14.vtt#L3476) | Dockerfile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Dockerfile) | Python 3.12 slim image with LangChain, PyPDF, Pydantic and openpyxl; docker build run live. |
| [02:00:32](../transcripts/2026-11-14.vtt#L3428) | make setup and make check | not in the repo | Run live in the terminal: .env created, all checks pass except the Gemini key. |
| [02:02:11](../transcripts/2026-11-14.vtt#L3476) | Docker Desktop | not in the repo | Shown listing the built crossexam image. |
| [02:09:59](../transcripts/2026-11-14.vtt#L3784) | Make for Windows | not in the repo | A download page for make on Windows was shared; the URL is not spoken. |
| [02:14:42](../transcripts/2026-11-14.vtt#L3976) | Demo papers (51 files) | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0002_bundle_scan.pdf) | Opened the PO 4002 bundle scan to show the dotted phone-photo effect and that text cannot be copied; other files in demo-data/files shown the same way. |
| [02:19:18](../transcripts/2026-11-14.vtt#L4136) | Master data | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/master.json) | Opened to show the purchase order for PO 4002. |
| [02:19:18](../transcripts/2026-11-14.vtt#L4136) | Answer key | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/ground_truth.json) | Described as the right answer per shipment, written before the code. |
| [02:30:32](../transcripts/2026-11-14.vtt#L4536) | PO 4002 e-way bill and certificates | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0002_ewaybill.pdf) | Opened with the lorry receipt and quality certificates (0002_coa_1.pdf, 0002_coa_2.pdf) to explain each paper. |
| [02:50:34](../transcripts/2026-11-14.vtt#L5324) | PO 4003 e-invoice and LR photo | [github.com](https://github.com/mayank953/crossexam-project/blob/main/demo-data/files/0003_einvoice.json) | Shown as a shipment with separate files, an e-invoice JSON and a photo, with the wrong tax rate. |
| [02:44:32](../transcripts/2026-11-14.vtt#L5092) | Tally and Busy accounting software | not in the repo | Web pages shown to prove debit notes and e-way bills are standard features. |
| [03:22:20](../transcripts/2026-11-14.vtt#L6616) | Course recordings portal | not in the repo | Shown to a student who could not see old recordings; the screen went black because of DRM while sharing. |

## Code folders

- [`modules/07-crossexam`](../modules/07-crossexam)
- <https://github.com/mayank953/crossexam-project>

## Questions from class

- [01:09:56](../transcripts/2026-11-14.vtt#L1992) **How are duplicates filtered?** A hash is built from the content so nothing is processed twice. The same invoice arriving as two different files is also a planted case.
- [01:54:23](../transcripts/2026-11-14.vtt#L3168) **Does make work on Windows?** Yes, once installed. Mac already has it, and the terminal may need a restart after installing.
- [02:00:32](../transcripts/2026-11-14.vtt#L3428) **Is a clone failure or permission-denied error a repo problem?** No. The repo is public, so the cause is the learner's Git setup or an office laptop. An AI assistant can diagnose it.
- [03:03:20](../transcripts/2026-11-14.vtt#L5792) **Will there be an AI system design course?** Yes, one starts in January, project-based and about five to six months. It is separate from this course.
- [03:05:32](../transcripts/2026-11-14.vtt#L5884) **How should a team split a big project like this among developers?** Divide by domain, not by tech layer: for example one small pod on reading and saving paper data, another on reconciliation and agents.
- [03:08:05](../transcripts/2026-11-14.vtt#L5948) **How do we evaluate the accuracy of extracted data?** Always keep a source of truth to match against. The goal is to flag mismatches so a person can decide, not to be perfect.
- [03:10:14](../transcripts/2026-11-14.vtt#L6040) **Can the build be delivered incrementally instead of waterfall?** He agreed and said the next project will start rough and improve over time; this one is split into steps for teaching.
- [03:12:23](../transcripts/2026-11-14.vtt#L6120) **Who verifies price differences and are supplier emails sent automatically?** Finance executives and managers review in the app. The system drafts the supplier email, and sending is a choice made if email is connected.
- [03:16:10](../transcripts/2026-11-14.vtt#L6308) **Agent-written code is hard to follow. What helps?** Tell the coding agent the structure and paradigm up front, in a prompt or a skill. This repo was built that way.
- [03:20:23](../transcripts/2026-11-14.vtt#L6492) **Can this be deployed on Google Agent Engine?** Probably not, since it is a full application. Cloud Run on GCP is likely, and AWS may come later.
- [03:27:37](../transcripts/2026-11-14.vtt#L6972) **How is data extracted: OCR or LLM?** Text PDFs are read locally as text. Scanned papers go to a Gemini vision model through an API; no classic OCR library.
- [03:35:12](../transcripts/2026-11-14.vtt#L7292) **Can all files be merged into one PDF to cut LLM cost?** Not viable for the business. A scanned PDF still has no copyable text, so it needs a vision read.
- [03:39:57](../transcripts/2026-11-14.vtt#L7560) **Why use make instead of scripts?** Make is just short names for shell commands such as setup, up and test, so a user types one command.
- [03:53:12](../transcripts/2026-11-14.vtt#L8188) **What if some documents of a shipment arrive later?** Extracted data is saved in Postgres by batch, and the shipment stays in review until the rest arrives; the batch can be chosen again later.
- [04:07:45](../transcripts/2026-11-14.vtt#L8760) **How is this different from existing ERP systems?** ERPs such as Tally do not cross-match all these papers. This reads any format, runs many checks and can be hosted in the company.
- [04:23:41](../transcripts/2026-11-14.vtt#L9508) **Do different invoice layouts matter?** No, because text is extracted and an AI fills the form, so layout A or B does not matter.

## Assignments

- Fork the CrossExam repo and clone it.
- Install Docker Desktop and make, switch to the Step 0 branch and run make setup and make check.
- Revise the earlier class on architecture and read the code in main with an AI assistant.
- A presentation PDF was promised for later that day.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [00:08:12](../transcripts/2026-11-14.vtt#L4) | Duration is about 3 hours. | The recording runs from 00:08:12 to 04:25:30, with a break near 01:25:49 to 01:35:44, so about 4 hours of audio. |
| [03:03:20](../transcripts/2026-11-14.vtt#L5792) | Q&A highlights are a short table of about ten items. | About 80 minutes of questions on teams, evals, incremental delivery, GCP Agent Engine, free OCR models, make, late documents and ERP are mostly missing. |
| [00:34:46](../transcripts/2026-11-14.vtt#L916) | Celery lives in app/worker/celery_app.py. | The file is app/workers/celery_app.py; the notes drop the s. |
| [01:00:13](../transcripts/2026-11-14.vtt#L1688) | Branches are named step-0, step-1, and so on. | On screen they are called step zero start and similar; the repo list has build/step-0-start through build/step-8-cloud. |
| [02:41:18](../transcripts/2026-11-14.vtt#L4968) | A worked example uses PO prices 150 and 350 with 25,000 overcharge. | This is a generic example in class, not the PO 4002 data; PO 4002 is SKU 2201 at 3,306 against 3,100. |
| [01:35:44](../transcripts/2026-11-14.vtt#L2536) | The Nvidia and Microsoft outage was explained. | He briefly explained a server load-shift, and said the Microsoft one would be in his Monday video. |
| [02:41:18](../transcripts/2026-11-14.vtt#L4968) | Debit notes are for adjusting invoices and credit notes for cancelling. | He said a debit or credit note is used depending on whether you paid extra or less, and a credit note cancels an invoice you raised. |

## About the recording

- Recording starts at 00:08:12, so the very first minutes are missing.
- A break runs from 01:25:49 to 01:35:44.
- Auto-transcription is rough in places, with Hindi mixed with English from about 03:39:57 to 04:12:32 and several garbled words.
- Screen content is not in the transcript; file and slide names come from what the instructor says.
- The Step 0 branch files (check.py, run.sh) are not in the main file list, so their repo paths could not be checked.

---

← [Class 33: CrossExam kickoff: the FDE view, client and solution map](../classes/2026-11-01-crossexam-kickoff-the-fde-view-client-and.md) · [All classes](../classes/README.md) · [Class 35: CrossExam build: one agent, fingerprint, read cheaply, split](../classes/2026-11-15-crossexam-build-one-agent-fingerprint-read.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
