# Class 35 · Sun 15 Nov 2026 · CrossExam build: one agent, fingerprint, read cheaply, split

> The first hands-on CrossExam class: Step 1 (one agent), Step 2 (kind, fingerprint, saved results), and Steps 3A and 3B (read cheaply, split a bundle by title).

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-15.vtt](../transcripts/2026-11-15.vtt) · **Recording:** 3 h 55 min · **Full notes:** [2026-11-15-crossexam-steps-1-to-3b-agent-fingerprint-split.md](../notes/2026-11-15-crossexam-steps-1-to-3b-agent-fingerprint-split.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/07-crossexam/` | [open](../modules/07-crossexam) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `crossexam-project` | [GitHub](https://github.com/mayank953/crossexam-project) | [ZIP](https://github.com/mayank953/crossexam-project/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/crossexam-project.git` |
| Site | CrossExam course slides | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) |  |
| Code | Step 1 one-agent script | [github.com](https://github.com/mayank953/crossexam-project/blob/main/ladder/step1_one_agent.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/ladder/step1_one_agent.py) |
| Code | Schemas on main | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/schemas.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/schemas.py) |
| Code | Step 2 three-fixes script | [github.com](https://github.com/mayank953/crossexam-project/blob/main/ladder/step2_three_small_fixes.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/ladder/step2_three_small_fixes.py) |
| Code | Format detection and readers | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/ingestion/readers.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/ingestion/readers.py) |
| Doc | README quick start on main | [github.com](https://github.com/mayank953/crossexam-project/blob/main/README.md) | [download](https://github.com/mayank953/crossexam-project/raw/main/README.md) |
| Transcript | `2026-11-15.vtt` | [open](../transcripts/2026-11-15.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-15.vtt) |
| Notes | `2026-11-15-crossexam-steps-1-to-3b-agent-fingerprint-split.md` | [open](../notes/2026-11-15-crossexam-steps-1-to-3b-agent-fingerprint-split.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-15-crossexam-steps-1-to-3b-agent-fingerprint-split.md) |

## What was taught

The class starts with a short recap, the live slide site and the eight-step build plan, then builds Step 1: one LangChain agent that fills a Pydantic invoice form, reading text when a PDF has text and a picture when it does not. The run shows that every paper is forced into the invoice form and that a second run repeats all the work. Step 2 adds a paper kind, a SHA-256 fingerprint of the file bytes, and results saved one line per paper in a JSONL file; the class runs it twice to see 'skipped'. Step 3 is introduced through new client problems (price check, a reason for each failed check). Step 3A picks the cheapest reader per file with plain rules and a 40-character-per-page test, and 3B uses a vision model only to copy a scanned bundle into text and then splits it by page title. The rest of the class is live doubts, setup trouble (git, run.sh, Git Bash, Docker) and a side discussion on reading Telugu documents.

## Main ideas

- Build one visible problem at a time; add a database, queue or screen only when someone asks for it.
- Step 1 is one agent with no tools: a Pydantic class is the form, so invoice.total is a float the code can trust.
- Forcing every paper into the invoice form gives wrong answers, so decide the kind of paper first, then fill that kind's form.
- Fingerprint the bytes of a file with SHA-256, not its name; if the fingerprint was seen, return the saved answer and call no model.
- Save each result as it arrives (one JSON line per paper) so a stop loses nothing, and remember that one file on one laptop is exactly the limit of this approach.
- Read cheaply: JSON, spreadsheets and PDFs with real text are read by code; a page with fewer than 40 characters of text is treated as a picture for the vision model.
- Use the vision model only to copy a page to text ('copy, do not interpret'), cache that text, then let plain rules use the title to start or continue a paper.
- An FDE asks the client questions (how often do duplicates arrive, which papers come from a scanner) and the answers change the design; the engineer must be able to explain why each rule exists.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:20:56](../transcripts/2026-11-15.vtt#L674) | Eight-step plan | He explains the build as steps 1 to 8: one agent first, then plain code, then database and screen, approvals and metrics, and cloud last. |
| [00:24:18](../transcripts/2026-11-15.vtt#L794) | Step 1 problem | A clerk types every invoice by hand; the FDE asks which papers arrive and in what format, and the form needs supplier name, invoice number, PO number and total. |
| [00:28:58](../transcripts/2026-11-15.vtt#L979) | Agent, Pydantic, text or picture | An agent is a loop around a model; the answer comes back as a Pydantic object, one call per file, text for real PDFs and a picture for scans. |
| [00:38:31](../transcripts/2026-11-15.vtt#L1379) | Step 1 code walk | The Invoice class, create_agent with a tool-strategy response format, a model name from the environment, and a look at the richer schemas on main. |
| [00:46:13](../transcripts/2026-11-15.vtt#L1764) | read_file and the 40-character rule | JSON is read as text, images are base64 encoded, PDF text is extracted, and a page with too little text is rendered as an image. |
| [00:55:45](../transcripts/2026-11-15.vtt#L2219) | Run Step 1 | run.sh builds the Docker image and runs the script; after a Docker and key error, 9 files read in about 9 seconds, but non-invoices come out empty or wrong. |
| [01:16:33](../transcripts/2026-11-15.vtt#L3174) | Step 2: three fixes | Switch to the step 2 branch; add a kind field with a different form per kind, a SHA-256 fingerprint, and results saved as they arrive. |
| [01:21:16](../transcripts/2026-11-15.vtt#L3404) | Run twice and results.jsonl | The first run classifies and saves; the second run is fast and skips every file; the saved JSONL lines hold the fingerprint and kind. |
| [01:27:34](../transcripts/2026-11-15.vtt#L3669) | What SHA-256 is | A hash is a key made from the file bytes, like a hash map key; same bytes give the same key, the file name does not matter, and a different format gives a different hash. |
| [01:38:36](../transcripts/2026-11-15.vtt#L4304) | New problems and Step 3 intro | Finance wants to know if the supplier billed the right amount and which check failed; one agent cannot split, normalise, join and compare, so Step 3 puts plain code around the model. |
| [01:44:40](../transcripts/2026-11-15.vtt#L4579) | Live doubts and setup help | Questions on missing run.sh, whether a UI will come, cost of readers, LangChain versus LangGraph, which branch to follow, SHA versus scanned files, ROI, Windows and Docker. |
| [02:19:50](../transcripts/2026-11-15.vtt#L6859) | Step 3A: read cheaply | Detect format by extension, read JSON and spreadsheets with code, try PDF text per page, and treat pages under 40 characters as pictures; the run shows only a few pages need vision. |
| [02:35:38](../transcripts/2026-11-15.vtt#L7629) | Step 3B: split a bundle | The vision model copies each page to text, plain rules find a title (tax invoice, packing list, lorry receipt and so on), and a title starts a paper while no title continues the previous one. |
| [02:48:07](../transcripts/2026-11-15.vtt#L8244) | Run the split | The bundle scan is read by vision as 3 pages and split into invoice, packing list and lorry receipt; page text is cached in a data cache folder for reuse. |
| [02:58:49](../transcripts/2026-11-15.vtt#L8754) | Where agents fit | A student asks why agents are needed; he answers that AI is one part of a real project and later steps add classifier, extractor, supervisor and match agents. |
| [03:29:18](../transcripts/2026-11-15.vtt#L10839) | Telugu documents (side discussion) | For a student's use case he outlines OCR or a model to read the text, optional translation, then a RAG step with a good embedding model, and suggests searching for Indic models. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:14:43](../transcripts/2026-11-15.vtt#L344) | CrossExam course slides | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) | The slides now hold the commands for each step; he asks learners to follow on the same slide and copy commands from it. |
| [00:17:47](../transcripts/2026-11-15.vtt#L504) | CrossExam project repo | [github.com](https://github.com/mayank953/crossexam-project) | Learners are asked to git pull and switch to the step branches; the main branch is the finished project. |
| [00:38:31](../transcripts/2026-11-15.vtt#L1379) | Step 1 one-agent script | [github.com](https://github.com/mayank953/crossexam-project/blob/main/ladder/step1_one_agent.py) | Walked through the Invoice class, create_agent and read_file, then run on the demo papers (the class used the step 1 branch; the file name is the one listed in the repo). |
| [00:40:01](../transcripts/2026-11-15.vtt#L1474) | Schemas on main | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/schemas.py) | Shown to contrast the single Invoice class with the richer per-document-type schemas on main. |
| [00:55:45](../transcripts/2026-11-15.vtt#L2219) | run.sh and Docker | not in the repo | run.sh builds the Docker image and runs a step script in a container; the file is on the step branches and is not in the main file list, so no path is given. |
| [01:18:05](../transcripts/2026-11-15.vtt#L3274) | Step 2 three-fixes script | [github.com](https://github.com/mayank953/crossexam-project/blob/main/ladder/step2_three_small_fixes.py) | Shows the kind field, the hashlib SHA-256 check and the saved results file; run twice to show skipped files. |
| [01:22:54](../transcripts/2026-11-15.vtt#L3459) | ladder results.jsonl | not in the repo | Opened to show one line per paper with the fingerprint and kind; it is created at run time and is not in the repo. |
| [02:19:50](../transcripts/2026-11-15.vtt#L6859) | Format detection and readers | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/ingestion/readers.py) | Shown as the plain-rules reader: detect format, extract PDF text per page, render a page to an image, with the 40-character threshold. |
| [02:22:54](../transcripts/2026-11-15.vtt#L7014) | Step 3A run script | not in the repo | Run through run.sh on shipments 002 and 0010 and on all 51 demo papers; the script is on the step 3 branch and not in the given file list. |
| [02:35:38](../transcripts/2026-11-15.vtt#L7629) | Bundle split code (b_split) | not in the repo | Opened to show the transcribe prompt, title list and split rule; the file is on the step 3 branch and not in the given file list. |
| [02:48:07](../transcripts/2026-11-15.vtt#L8244) | Vision text cache | not in the repo | Folder under data/cache/vision holding the page text the vision model copied, so pages are not read twice. |
| [02:38:48](../transcripts/2026-11-15.vtt#L7749) | Local OCR utility on his laptop | not in the repo | Used to copy text from a scanned page and show what image to text means; the tool is not named. |
| [01:51:38](../transcripts/2026-11-15.vtt#L5129) | README quick start on main | [github.com](https://github.com/mayank953/crossexam-project/blob/main/README.md) | He points to the main-branch README and make setup for macOS, Linux and Windows, since main has no run.sh. |

## Code folders

- [`modules/07-crossexam`](../modules/07-crossexam)
- <https://github.com/mayank953/crossexam-project>

## Questions from class

- [00:01:34](../transcripts/2026-11-15.vtt#L49) **Why are we building Docker in the first place?** We are not building Docker; the app is kept Docker-compatible from the start so it runs the same on any machine, and Docker Desktop is required.
- [00:32:15](../transcripts/2026-11-15.vtt#L1084) **Is sending scans to a vision model a PII or confidentiality risk?** It can be. Raise it with the client and, for sensitive images, use a model or OCR that runs locally.
- [01:26:02](../transcripts/2026-11-15.vtt#L3599) **How do we handle the same data uploaded once as an image and once as a PDF?** Not handled yet; the fingerprint only catches identical bytes, so it would need reading and comparing.
- [01:47:21](../transcripts/2026-11-15.vtt#L4809) **Will there be a UI, or is this mostly back end?** Yes, after Step 3: the finance manager cannot sign from a terminal, so a screen with FastAPI and PostgreSQL comes when it is asked for.
- [01:48:53](../transcripts/2026-11-15.vtt#L4939) **Should this be built with LangGraph rather than LangChain?** Only with a reason; here AI is one part of the project, so LangChain or direct model calls are fine, and more agents come later.
- [01:49:33](../transcripts/2026-11-15.vtt#L4969) **Should we follow the main branch or each step branch?** Read main in depth first, use the step branches to see it built, and deploy from a single branch.
- [01:53:08](../transcripts/2026-11-15.vtt#L5239) **How does SHA work on a scanned PDF, and what about a file in two languages?** It only looks at bytes, so it does not care about content; two language versions hash differently, so convert to one primary language first, then hash.
- [02:08:06](../transcripts/2026-11-15.vtt#L6349) **What is Docker used for when the agent does the work?** The Python file runs inside the container so every learner has the same libraries and versions on any operating system.
- [02:29:12](../transcripts/2026-11-15.vtt#L7304) **What if one document has both scanned and digital pages?** Pages are split first and each page is routed on its own by the 40-character rule; mixing inside a single page is not handled.
- [03:09:20](../transcripts/2026-11-15.vtt#L9519) **Why did Step 2 not already solve the bundle scan?** Step 2 only added kinds; the bundle still got one kind and gave unreliable results, which is why Step 3B splits it by page.
- [03:12:27](../transcripts/2026-11-15.vtt#L9704) **A PDF parse error about an object stream appears on the run; how to fix it?** Docker may be using a cached library layer; delete the image, rebuild and reinstall the library.

## Assignments

- Run git pull, switch to the step branches and follow along; copy each run command from the slide.
- Windows users should run run.sh from Git Bash, with Docker Desktop running and a valid Gemini key in .env.
- Read the schemas on the main branch and the code of each step, and use an AI assistant to understand errors before asking.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [01:16:33](../transcripts/2026-11-15.vtt#L3174) | Branches used today were step-0, step-1, step-2, step-3a and step-3b. | He says 'step 2, 3 fixes' and 'step 3B build'. The repo branches are build/step-1-one-agent, build/step-2-three-fixes and build/step-3-plain-code; there is no separate 3a or 3b branch in the given list. |
| [01:52:54](../transcripts/2026-11-15.vtt#L5234) | Q&A: Base64 only re-encodes a file and can be reversed, while SHA-256 is one-way. | The answer given is that SHA works on bytes and does not care about content; the reversible versus one-way contrast is not stated in the transcript. At 01:33:54 he even says Base64 could also be used as a key. |
| [02:58:49](../transcripts/2026-11-15.vtt#L8754) | No mention of the question on where an agentic workflow fits. | A student asks why agents are needed when traditional code could solve this; he says AI is a part of the project and later steps add classifier, extractor and match agents. |
| [03:29:18](../transcripts/2026-11-15.vtt#L10839) | Only a brief Telugu line in the 3A doubts. | A long side discussion near the end covers a Telugu newspaper PDF: OCR or a model for text, translation, then a RAG step with a good embedding model, and suggestions of Indic models. |
| [03:44:38](../transcripts/2026-11-15.vtt#L11799) | Windows and Git Bash is a brief reminder. | About 45 minutes of the class (roughly 03:01:10 to 03:08:30 and 03:21:05 to 03:53:16) is setup help: git configuration, missing run.sh, Git Bash versus PowerShell, Docker Desktop, and a Linux-to-Windows path conversion error. |

## About the recording

- The transcript ends mid-sentence at 03:54:29; the end of the class is not recorded.
- Speech-to-text is noisy, with Hindi mixed in and some garbled lines, mostly during live doubts after 03:20:00.
- The recording starts with about 15 minutes of audio, Zoom and slide-link trouble before teaching begins.
- Student questions are often unclear; some answers are partly inferred from context.

---

← [Class 34: CrossExam: from vague ask to problem, Step 0 setup](../classes/2026-11-14-crossexam-from-vague-ask-to-problem-step-0-setup.md) · [All classes](../classes/README.md) · [Class 36: CrossExam: validate, group, match, then API + DB + screen](../classes/2026-11-21-crossexam-validate-group-match-then-api-db.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
