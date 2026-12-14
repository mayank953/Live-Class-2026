# Class 27 · Sun 11 Oct 2026 · Meridian AI: settings, errors, logging and RAG theory

> The Meridian backbone (settings, custom errors, JSON logs) is built, then RAG is taught in depth with demos and a tour of RAG variants.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-11.vtt](../transcripts/2026-10-11.vtt) · **Recording:** 3 h 54 min · **Full notes:** [2026-10-11-meridian-ai-settings-logging-rag.md](../notes/2026-10-11-meridian-ai-settings-logging-rag.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Repo | Meridian AI learner repo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/README.md) |
| Code | .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.env.example) |
| Code | Settings class | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/config/settings.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/config/settings.py) |
| Doc | commands.txt | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/commands.txt) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/commands.txt) |
| Code | Custom exceptions | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/exceptions/__init__.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/exceptions/__init__.py) |
| Code | Custom logger | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/logger/custom_logger.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/logger/custom_logger.py) |
| Slides | Meridian course slides web app | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Code | Sample documents | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/sample_docs/aldermoor_procurement_policy.pdf) |
| Transcript | `2026-10-11.vtt` | [open](../transcripts/2026-10-11.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-11.vtt) |
| Notes | `2026-10-11-meridian-ai-settings-logging-rag.md` | [open](../notes/2026-10-11-meridian-ai-settings-logging-rag.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-11-meridian-ai-settings-logging-rag.md) |

## What was taught

The class starts with why config lives outside code: .env, .env.example, app mode (local or cloud) and how to get a Gemini key from Google AI Studio. It then walks through backend/config/settings.py, tests it live, and makes a real Gemini call from settings. Next it copies in the exceptions and logger files and explains custom errors with HTTP codes and structured JSON logs. After a break the rest is RAG: the index and ask stages, chunking, embeddings, keyword vs meaning search, a vector visualisation site, the prompt, common failures, and a long tour of RAG variants (multi-query, HyDE, re-ranking, MMR, corrective, agentic, graph, multimodal). The last hour is student questions on chunk size, metadata, vector DBs, namespaces and updating documents.

## Main ideas

- Keys and values that change belong in .env (never in Git); .env.example is the shared template.
- One typed settings object, with an app mode switch, makes the same code run locally or on the cloud.
- Custom exception classes let the API return clear HTTP codes (503 for a missing setting, 422 for an ingestion failure).
- Structured JSON logs with a severity field are searchable and ready for cloud logging.
- RAG has two stages: index the documents (read, cut, embed, store), then ask (embed the question with the same model, find nearest chunks, build the prompt, generate).
- Chunk size and overlap depend on the data; test them, and use the same embedding model for documents and questions.
- Meaning search finds answers that keyword search misses, but retrieved chunks should be inspected before blaming the model.
- Each RAG variant fixes one failure (before, during, after the search, or beyond one search) and usually costs extra model calls; start simple and measure.
- Metadata filters help with versions, categories and fewer chunks to search.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:07:22](../transcripts/2026-10-11.vtt#L269) | Why settings live outside code | Hard-coded keys, repeated model names and machine-specific values are the three problems; .env.example is shown with no key. |
| [00:16:46](../transcripts/2026-10-11.vtt#L714) | Get a Gemini API key | Creating a free key in Google AI Studio, then discussing free-tier limits and whether other providers need code changes. |
| [00:30:56](../transcripts/2026-10-11.vtt#L1484) | What settings.py must do | Defaults, types, rejecting wrong values, one shared object, and the local or cloud app mode switch. |
| [00:37:18](../transcripts/2026-10-11.vtt#L1854) | Walkthrough of the Settings class | Pydantic BaseSettings, Field aliases, Literal app mode, embedding and storage defaults, agent middleware limits, PROJECT_ROOT and the .env path. |
| [00:46:32](../transcripts/2026-10-11.vtt#L2324) | Cloud credentials and live test | Service account path handling in cloud mode, then printing app_mode from the shell and trying a wrong mode. |
| [00:49:41](../transcripts/2026-10-11.vtt#L2504) | Real Gemini call from settings | A short script calls the model using only settings values; deleting the key from .env gives an unauthenticated error. |
| [00:57:27](../transcripts/2026-10-11.vtt#L2944) | Custom exceptions and HTTP codes | MeridianError base class with configuration (503) and ingestion (422) errors; a subclass check is run. |
| [00:58:58](../transcripts/2026-10-11.vtt#L3019) | Structured logging | Why JSON log lines with severity help, then a walkthrough of the custom logger class and processors. |
| [01:03:35](../transcripts/2026-10-11.vtt#L3279) | Shared logger and first log file | GLOBAL_LOGGER is imported and used; a logs file is created. The backbone is declared done. |
| [01:26:44](../transcripts/2026-10-11.vtt#L3909) | Two stages of RAG | Indexing (read, cut, embed, store) and asking (embed question, search, prompt, generate), using the project UI. |
| [01:32:59](../transcripts/2026-10-11.vtt#L4244) | Chunking demo | A slide-app demo shows chunk size and overlap, 14 chunks, and fixed vs recursive splitting. |
| [01:43:52](../transcripts/2026-10-11.vtt#L4859) | Embeddings and keyword vs meaning search | 768-number vectors, cosine similarity and examples where keyword search fails on the sample documents. |
| [01:50:04](../transcripts/2026-10-11.vtt#L5184) | Vector visualisation site | A RAG visualisation workshop site shows chunks as dots in 2D (UMAP), the question vector and top chunks, then the same prompt is pasted into a chat model. |
| [02:07:01](../transcripts/2026-10-11.vtt#L6224) | When RAG goes wrong | A table of symptoms and fixes: wrong chunk, missing answer, mixed documents, changed embedding model, duplicates, slow answers. |
| [02:19:23](../transcripts/2026-10-11.vtt#L7014) | RAG variants tour | Multi-query, contextual compression, HyDE, decomposition, hybrid, MMR, re-ranking, parent pages, corrective, agentic, graph and multimodal RAG, then which to try first. |
| [02:49:44](../transcripts/2026-10-11.vtt#L8734) | Student Q&A | Questions on RAG with agents, chunk size, adaptive RAG, offline use, Pinecone, metadata, namespaces, document updates and hallucination. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:05:45](../transcripts/2026-10-11.vtt#L189) | Meridian AI learner repo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | Used as the code for the class; said to be about 98 percent the same as the earlier shared code, with local mode ready. |
| [00:07:22](../transcripts/2026-10-11.vtt#L269) | .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | Shown as the template with no key; people copy it to make their own .env. |
| [00:12:13](../transcripts/2026-10-11.vtt#L474) | GitHub repo Settings, Secrets and variables | not in the repo | Shown on GitHub to explain where secrets and variables are set for deployment. |
| [00:16:46](../transcripts/2026-10-11.vtt#L714) | Google AI Studio | not in the repo | A new Gemini key is created and rate limits are shown. No URL was spoken. |
| [00:30:56](../transcripts/2026-10-11.vtt#L1484) | Settings class | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/config/settings.py) | Walked through chunk by chunk and tested from the shell. |
| [00:34:01](../transcripts/2026-10-11.vtt#L1679) | commands.txt | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/commands.txt) | Mentioned as where the commands live; promised to be added to shared material. |
| [00:57:27](../transcripts/2026-10-11.vtt#L2944) | Custom exceptions | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/exceptions/__init__.py) | Explained and tested with a subclass check. |
| [01:00:28](../transcripts/2026-10-11.vtt#L3114) | Custom logger | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/logger/custom_logger.py) | Walked through; the shared logger is run to create a log file. |
| [00:54:20](../transcripts/2026-10-11.vtt#L2779) | Meridian reference folder (local copy) | not in the repo | Exceptions and logger files were copied from a local reference folder, which the instructor said will be shared as the exact code. |
| [01:26:44](../transcripts/2026-10-11.vtt#L3909) | Meridian course slides web app | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Used for all RAG slides and demos (chunking demo, keyword vs meaning demo). Export to PPT was said to be hard, so a share was promised. |
| [01:45:22](../transcripts/2026-10-11.vtt#L4944) | Sample documents | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | Their content (payment terms, approval limits) is used as the demo questions; the instructor points to the docs when showing the matching text. |
| [01:50:04](../transcripts/2026-10-11.vtt#L5184) | RAG visualisation workshop site | not in the repo | Shows chunking, embeddings in 2D and top-k chunks; no URL was spoken. |
| [03:13:44](../transcripts/2026-10-11.vtt#L10274) | Pinecone console | not in the repo | Uploads a small file to show an index, namespace, a record with chunk text and vector, and top-k search. |
| [03:09:18](../transcripts/2026-10-11.vtt#L10069) | Supabase | not in the repo | Shown as a hosted database; connect with a connection string instead of a local DB. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:22:53](../transcripts/2026-10-11.vtt#L1044) **Can I use Groq or OpenAI instead of Gemini?** Not by pasting the key; the code must change. Gemini also has a free tier.
- [00:35:35](../transcripts/2026-10-11.vtt#L1774) **Can I run cloud mode from my laptop just by giving GCP credentials?** Not simply; the code has to be connected to the cloud, and secrets can be supplied in many ways.
- [01:20:32](../transcripts/2026-10-11.vtt#L3634) **Can the whole application run offline?** Yes, if you use local models.
- [01:36:04](../transcripts/2026-10-11.vtt#L4439) **What is the best chunk size and overlap?** No fixed maximum. Depends on the data; around 500 or 1000 with overlap is common. Ask an AI about your data, then test.
- [02:35:03](../transcripts/2026-10-11.vtt#L7934) **Can the HyDE imagined answer be wrong, and is it stored?** Yes it can be wrong, so it is only used to search, never shown or stored.
- [02:49:57](../transcripts/2026-10-11.vtt#L8754) **How does the agent use RAG and which embedding model is used?** With agentic RAG the retriever is a tool the agent calls. The project uses Gemini embeddings and cosine similarity.
- [02:54:12](../transcripts/2026-10-11.vtt#L9039) **What is adaptive RAG?** A small classifier judges how hard the query is, then the system picks single or multi-step retrieval. Not covered in the deck by choice.
- [03:00:35](../transcripts/2026-10-11.vtt#L9549) **How can RAG handle images and scanned PDFs, and can it work fully offline?** Needs an embedder or model that understands images. Offline works with a strong model hosted in company infrastructure.
- [03:06:25](../transcripts/2026-10-11.vtt#L9914) **Is re-ranking always best practice?** No. Use it when the right chunk is found but not first; RAG needs experimentation.
- [03:10:53](../transcripts/2026-10-11.vtt#L10169) **With several very large PDFs, how are they stored and retrieved?** Every PDF becomes chunks, then embeddings stored in the vector DB. Only top-k chunks are fetched at question time. Uploads are batched.
- [03:31:15](../transcripts/2026-10-11.vtt#L11424) **How do I handle a document that gets updated so RAG does not use old data?** Use a version in the chunk metadata and filter for the latest, or delete the old one. Both are valid.
- [03:33:46](../transcripts/2026-10-11.vtt#L11614) **How can sensitive data such as ID numbers be masked?** After chunking and before embedding, run a regex over the chunks and mask what you do not want to send.
- [03:47:23](../transcripts/2026-10-11.vtt#L12619) **How are Pinecone namespaces used, one per document or per category?** In the instructor's client project namespaces were created in advance per category and used with metadata filters, to keep it simple.

## Assignments

- Go through the project code before the next class.
- Revise the RAG slides and recording; the slides were promised to be shared the next day.
- Commit the backbone (settings, exceptions, logger) to your own repository, using the reference code.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:13:44](../transcripts/2026-10-11.vtt#L10274) | Q&A highlights cover only the teaching-time questions. | The last hour (about 02:49:44 to 03:54:46) is open Q&A the notes skip: Pinecone demo, namespaces and metadata filters, document versioning, PII masking, adaptive RAG, embedding dimensions, HNSW, observability, offline and image RAG, how long vectors stay stored. |
| [01:09:55](../transcripts/2026-10-11.vtt#L3604) | Duration about 3 hours. | Transcript runs to 03:54:46, with a gap from 01:09:55 to 01:20:32 that is a break; teaching lasts about 3.5 hours. |
| [00:57:27](../transcripts/2026-10-11.vtt#L2944) | Exceptions file is backend/exception/__init__.py. | The folder is backend/exceptions (the copy command lists 'exceptions'), matching the repo. |
| [00:49:41](../transcripts/2026-10-11.vtt#L2504) | Settings snippet is a trimmed illustration written from the walkthrough. | In class the real file backend/config/settings.py is read; the live test prints settings.app_mode and calls the model; the snippet itself was not typed. |

## About the recording

- Recording starts at 00:00:48 and ends at 03:54:46.
- No transcript between 01:09:55 and 01:20:32 (a break).
- Speech-to-text is rough in places (garbled names, mixed Hindi and English); some Q&A answers are hard to read.
- Student names appear in the transcript and have been left out of this file.

---

← [Class 26: Meridian AI: the problem, two role lenses, project setup](../classes/2026-10-10-meridian-ai-the-problem-two-role-lenses-project.md) · [All classes](../classes/README.md) · [Class 28: Meridian AI: RAG backend code, file by file](../classes/2026-10-17-meridian-ai-rag-backend-code-file-by-file.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
