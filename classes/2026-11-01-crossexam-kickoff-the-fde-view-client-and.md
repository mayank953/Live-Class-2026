# Class 33 · Sun 1 Nov 2026 · CrossExam kickoff: the FDE view, client and solution map

> A new project starts, taught as a Forward Deployed Engineer would meet it: a vague client request, the papers, the three failure cases, then a map of the solution and the repo.

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-01.vtt](../transcripts/2026-11-01.vtt) · **Recording:** 4 h 11 min · **Full notes:** [2026-11-01-crossexam-fde-project-kickoff.md](../notes/2026-11-01-crossexam-fde-project-kickoff.md)

## The class at a glance

```mermaid
flowchart LR
    A["Vague client request"] --> B["Six questions and brief"]
    B --> C["Three failure cases"]
    C --> D["Nine step pipeline"]
    D --> E["Readers and vision"]
    E --> F["Queues and workers"]
    F --> G["Agents and human approval"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/07-crossexam/` | [open](../modules/07-crossexam) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `crossexam-project` | [GitHub](https://github.com/mayank953/crossexam-project) | [ZIP](https://github.com/mayank953/crossexam-project/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/crossexam-project.git` |
| Repo | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project/blob/main/README.md) | [download](https://github.com/mayank953/crossexam-project/raw/main/README.md) |
| Slides | CrossExam course presentation | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) |  |
| Doc | Project README and docs folder | [github.com](https://github.com/mayank953/crossexam-project/blob/main/docs/STEP-BY-STEP-BUILD.md) | [download](https://github.com/mayank953/crossexam-project/raw/main/docs/STEP-BY-STEP-BUILD.md) |
| Code | Makefile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Makefile) |  |
| Code | Dockerfile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Dockerfile) |  |
| Code | .env.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.env.example) | [download](https://github.com/mayank953/crossexam-project/raw/main/.env.example) |
| Code | docker-compose.yml | [github.com](https://github.com/mayank953/crossexam-project/blob/main/docker-compose.yml) | [download](https://github.com/mayank953/crossexam-project/raw/main/docker-compose.yml) |
| Code | FastAPI server (main.py) | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/api/main.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/api/main.py) |
| Code | File storage and hashing | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/ingestion/storage.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/ingestion/storage.py) |
| Code | Format readers | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/ingestion/readers.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/ingestion/readers.py) |
| Code | Vision transcription | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/vision.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/agents/vision.py) |
| Code | Database models | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/db/models.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/db/models.py) |
| Code | Agents file | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/agents.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/agents/agents.py) |
| Transcript | `2026-11-01.vtt` | [open](../transcripts/2026-11-01.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-01.vtt) |
| Notes | `2026-11-01-crossexam-fde-project-kickoff.md` | [open](../notes/2026-11-01-crossexam-fde-project-kickoff.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-01-crossexam-fde-project-kickoff.md) |

## What was taught

The class opened by making the earlier project's code public and showing a real voice-agent client project from the instructor's agency. It then explained the FDE role, the fictional client (Kaveri Distributors), its people, one shipment's paperwork and three cases where manual checking fails. The vague request was turned into six questions, a one-sentence brief, five success measures and six client concerns. After a break the instructor toured the repo, the nine-step pipeline, key files (API, storage, readers, vision, agents) and the architecture, with a Base64 demo. The last hour was open Q&A.

## Main ideas

- A Forward Deployed Engineer works inside the client's setting, on real messy data, ships live, hands over, and is judged by use, not by a demo.
- Client requests arrive vague ('can we use AI for invoices?'); the first job is to turn them into a brief with six questions and agreed success measures.
- Much of the work is understanding the client and the paperwork before writing code.
- The rule of the design: AI reads and investigates, code decides every rupee, a person approves. No agent can export a payment.
- Use AI only where code cannot do the job: text PDFs, spreadsheets and government JSON are read with no model call; only scans and photos go to a vision model.
- Duplicates are caught first by a file hash, but the same invoice as a PDF and a photo needs reading and comparing supplier and bill number.
- Scale comes from splitting work: one page is one task, priority queues, worker pools, a Redis set to join pages, and an AI cache.
- Build the base system without AI first, then add AI (a plain call or an agent with tools) only where a 'brain' is needed. The instructor estimated 20-30% of this project is AI.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:12:47](../transcripts/2026-11-01.vtt#L136) | Where the course goes next | Previewed the roadmap: this project, then LangGraph, another project, RAG, A2A, ADK and more. |
| [00:17:27](../transcripts/2026-11-01.vtt#L320) | A real client project shown | Showed a voice-agent booking dashboard from the instructor's agency: 14-day outreach cadence, review queue, 137 test cases. |
| [00:28:18](../transcripts/2026-11-01.vtt#L780) | CrossExam one-page picture | Introduced the supply-chain document project, taught from the FDE angle, and the client Kaveri Distributors. |
| [00:31:35](../transcripts/2026-11-01.vtt#L896) | What an FDE is | Described the embedded engineer, the Palantir origin and the 'mini CTO' idea; compared it with software engineer, solutions engineer and consultant, then covered the five engagement stages. |
| [00:47:36](../transcripts/2026-11-01.vtt#L1480) | The five people and one shipment (PO 4002) | Introduced the head of finance, AP clerk, finance manager, warehouse and IT, then followed the order, packing list, transport, certificate, warehouse count, invoice, check and pay. |
| [01:03:26](../transcripts/2026-11-01.vtt#L1932) | Five formats and reading an invoice | Covered text PDF, scan, photo, spreadsheet and government JSON, and which fields on an invoice matter and why. |
| [01:06:30](../transcripts/2026-11-01.vtt#L2068) | Three failure cases | Showed the same invoice twice in two files, payment for goods that never arrived (500 vs 488), and an invoice carrying a prompt-injection line. |
| [01:14:16](../transcripts/2026-11-01.vtt#L2400) | From request to brief | Turned the head of finance's vague request into six questions: which papers, what is right, who decides, what if wrong, where it runs, who owns it. |
| [01:22:06](../transcripts/2026-11-01.vtt#L2688) | Brief, measures and six concerns | Wrote the one-sentence brief, five success measures and six client concerns, and set the rule that code decides every rupee. |
| [01:44:34](../transcripts/2026-11-01.vtt#L3184) | Repo and Makefile | Explained the approach for the code tour, then the Makefile, Dockerfile, .env.example and the repo folders. |
| [01:56:59](../transcripts/2026-11-01.vtt#L3696) | Tour of the finished app | Described the screens and the journey of a paper, the nine guard layers and the agents; the demo-data script was mentioned. |
| [02:04:38](../transcripts/2026-11-01.vtt#L4036) | Solution in nine steps | Followed one shipment from upload to human approval and export. |
| [02:39:58](../transcripts/2026-11-01.vtt#L5536) | Code tour: API, storage, readers | Opened app/api/main.py, ingestion/storage.py (hash, local or GCS) and ingestion/readers.py (one reader per format). |
| [02:46:05](../transcripts/2026-11-01.vtt#L5788) | Vision step and Base64 demo | Showed the vision transcription code and converted an image to Base64 and back to explain how images reach a model. |
| [02:52:12](../transcripts/2026-11-01.vtt#L6060) | Architecture and Flower | Covered browser, FastAPI, Redis queues, worker pools, Postgres, Celery beat and Flower, then the Flower dashboard. |
| [03:09:35](../transcripts/2026-11-01.vtt#L6900) | agents.py walkthrough | Showed five agents built with LangChain create_agent and a shared middleware stack, and read the classifier code. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:11:17](../transcripts/2026-11-01.vtt#L76) | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project/blob/main/README.md) | Shared as the code for the next project; learners read it over the break. |
| [00:17:27](../transcripts/2026-11-01.vtt#L320) | Instructor's agency voice-agent dashboard | Shown on screen in class | Real client project shown live (leads, cadence, calendar, review queue) as an example of a delivered project. |
| [00:28:18](../transcripts/2026-11-01.vtt#L780) | CrossExam course presentation | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) | Interactive slides used for the whole functional half. |
| [00:34:51](../transcripts/2026-11-01.vtt#L1028) | Palantir forward deployed engineer job description | Shown on screen in class | Found with a web search and read aloud to show how the role is defined. |
| [01:44:34](../transcripts/2026-11-01.vtt#L3184) | Project README and docs folder | [github.com](https://github.com/mayank953/crossexam-project/blob/main/docs/STEP-BY-STEP-BUILD.md) | Shown on GitHub as the in-depth technical document. A line-by-line slide deck will follow. |
| [01:47:41](../transcripts/2026-11-01.vtt#L3308) | Makefile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Makefile) | Explained as short names for commands (make up, make down); revisited at 02:35:19 to show make down runs docker compose down. |
| [01:47:41](../transcripts/2026-11-01.vtt#L3308) | Dockerfile | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Dockerfile) | Opened briefly to explain that a Dockerfile alone does nothing, so compose is needed. |
| [01:47:41](../transcripts/2026-11-01.vtt#L3308) | .env.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.env.example) | Walked through: LLM key, small/mid/strong model settings, model pricing JSON, requests-per-minute, LangSmith tracing. |
| [02:26:14](../transcripts/2026-11-01.vtt#L4880) | docker-compose.yml | [github.com](https://github.com/mayank953/crossexam-project/blob/main/docker-compose.yml) | Shown as a large compose file; Postgres, Redis, migrate, API, web and workers run as separate containers. |
| [02:39:58](../transcripts/2026-11-01.vtt#L5536) | FastAPI server (main.py) | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/api/main.py) | Scrolled through the endpoints (upload, list packs, export, stats, health, metrics). |
| [02:39:58](../transcripts/2026-11-01.vtt#L5536) | File storage and hashing | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/ingestion/storage.py) | Read line by line: SHA-256 hash, storage protocol with put and get, local disk or Google Cloud Storage imported lazily. |
| [02:41:29](../transcripts/2026-11-01.vtt#L5596) | Format readers | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/ingestion/readers.py) | Shows format detection and one reader each for digital PDF, scan, image, spreadsheet and government JSON. |
| [02:44:34](../transcripts/2026-11-01.vtt#L5724) | Vision transcription | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/vision.py) | Shows the page-transcription prompt, the model call, the cache and Base64 encoding of the page image. |
| [02:46:05](../transcripts/2026-11-01.vtt#L5788) | Online image-to-Base64 and Base64-to-image converters | Tool used in class | Used to encode a picture to a Base64 string and decode it back. |
| [02:55:12](../transcripts/2026-11-01.vtt#L6180) | Database models | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/db/models.py) | Opened to show the Postgres tables as the single source of truth. |
| [02:58:14](../transcripts/2026-11-01.vtt#L6328) | Flower dashboard | Live demo in class | Shown running locally to see Celery workers, queues and past tasks. |
| [03:09:35](../transcripts/2026-11-01.vtt#L6900) | Agents file | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/agents.py) | Reads build_classifier with create_agent, the chat model from settings, context schema and the structured result. |

## Code folders

- [`modules/07-crossexam`](../modules/07-crossexam)
- <https://github.com/mayank953/crossexam-project>

## Questions from class

- [00:31:35](../transcripts/2026-11-01.vtt#L896) **Is an FDE just a full-stack AI engineer?** No. It is an engineer embedded with the client who acts like a mini CTO and makes sure people use the solution.
- [01:52:14](../transcripts/2026-11-01.vtt#L3488) **Can you explain the solution architecture and what a solution architect does?** A solution architect is a senior role that picks the stack (Celery, Redis, Terraform, cloud) from company context. The project architecture is explained as the course moves on.
- [01:53:47](../transcripts/2026-11-01.vtt#L3548) **Why check at month-end, and is it for auditing?** Companies close their books by month and quarter, so checking and sign-off are heaviest then; it is not an audit of suppliers paid.
- [02:44:34](../transcripts/2026-11-01.vtt#L5724) **What is an e-way bill?** A mandatory digital document in India for moving goods above a value threshold; other countries have their own compliance papers.
- [02:18:36](../transcripts/2026-11-01.vtt#L4576) **Why do we need a file hash?** So the same file is never processed twice; the hash depends on file content, not the name.
- [03:07:26](../transcripts/2026-11-01.vtt#L6776) **Is the beat scheduler the same as cron jobs?** No. Beat is the Celery scheduler; the cron jobs in the architecture are separate normal cron jobs.
- [03:13:35](../transcripts/2026-11-01.vtt#L7100) **How can several agents run at the same time?** Call them asynchronously in normal code, or push work through Celery so many workers and instances run at once.
- [03:14:32](../transcripts/2026-11-01.vtt#L7144) **How much GCP should I learn first?** Look at the console and a few videos, read about the tools used, and do not try to master all of GCP; Terraform just provisions resources.
- [03:21:45](../transcripts/2026-11-01.vtt#L7560) **What are the papers verified against, and does it connect to the client's systems?** It checks the uploaded papers against each other, as a standalone tool. It does not connect to the client's ERP, and it does not verify whether a document is itself correct.
- [03:27:28](../transcripts/2026-11-01.vtt#L7844) **Where should I start when designing an agent project?** Design the normal system first, then add an LLM call or an agent only where a brain is needed; spend the first days on architecture, not code.
- [03:37:22](../transcripts/2026-11-01.vtt#L8332) **Since we create a Kubernetes cluster, why use Docker Compose instead of Kubernetes templates?** Compose is for the local run; the Kubernetes templates can be used in the cluster.
- [03:39:10](../transcripts/2026-11-01.vtt#L8396) **Which model key is needed and how much does it cost?** Any Gemini or other key is fine; a 5 USD minimum top-up is typical. Keep your key private.
- [03:53:15](../transcripts/2026-11-01.vtt#L9032) **At large scale, should we use Document AI layout parsing or a custom extractor?** At that scale a custom extractor gives better cost control.
- [03:58:00](../transcripts/2026-11-01.vtt#L9300) **Is there a file size limit and how are duplicate uploads handled?** Reading stops at 60,000 characters; duplicates are rejected using the file hash, not the name.
- [04:03:16](../transcripts/2026-11-01.vtt#L9588) **What can be used instead of GCS, and how can I share a localhost app?** S3, Drive, Cloudflare R2, Firebase, Supabase or self-hosted Garage can store files; a tunnel such as ngrok shares localhost while your machine stays on.
- [04:05:04](../transcripts/2026-11-01.vtt#L9708) **Which GCP services should I focus on for AI apps?** Vertex AI for AI work, plus the Kubernetes and Docker stack from the last project; Vertex can replace the Gemini API key.

## Assignments

- Finish Project 1 (Meridian) before the next class.
- Go through the CrossExam code, read the README, and try to run it with the make commands during the Diwali break.
- Read about Makefiles, Celery, Flower, Terraform and the other tools in the repo; use an AI assistant to explain unclear code.
- Watch the instructor's video on the projects that help in a job search.
- Have a model API key ready for running the project.

## About the recording

- Recording starts at 00:07:58; teaching begins at 00:12:47.
- A break is taken from about 01:33:07 to 01:44:34.
- Open Q&A runs through the last hour of the class.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 32: Meridian AI: deploy to GCP with GitHub Actions](../classes/2026-10-31-meridian-ai-deploy-to-gcp-with-github-actions.md) · [All classes](../classes/README.md) · [Class 34: CrossExam: from vague ask to problem, Step 0 setup](../classes/2026-11-14-crossexam-from-vague-ask-to-problem-step-0-setup.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
