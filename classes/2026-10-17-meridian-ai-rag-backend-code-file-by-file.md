# Class 28 · Sat 17 Oct 2026 · Meridian AI: RAG backend code, file by file

> A walk through the Meridian AI RAG backend: LLM, embeddings, vector store, document store, ingestion and three retrieval strategies, each run locally.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-17.vtt](../transcripts/2026-10-17.vtt) · **Recording:** 3 h 38 min · **Full notes:** [2026-10-17-meridian-ai-rag-backend.md](../notes/2026-10-17-meridian-ai-rag-backend.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Slides | Meridian AI course slides (Netlify) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Repo | Meridian AI learner repo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/README.md) |
| Code | llm.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/llm.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/llm.py) |
| Code | Similarity demo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/docs/examples/05_similarity_demo.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/docs/examples/05_similarity_demo.py) |
| Code | embeddings.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/embeddings.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/embeddings.py) |
| Code | settings.py and .env | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/config/settings.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/config/settings.py) |
| Code | try_embeddings.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_embeddings.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_embeddings.py) |
| Code | vector_store.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/vector_store.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/vector_store.py) |
| Code | try_store.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_store.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_store.py) |
| Code | document_store.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/document_store.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/document_store.py) |
| Code | try_documents.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_documents.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_documents.py) |
| Code | data_ingestion.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/data_ingestion.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/data_ingestion.py) |
| Code | Chunking demo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/docs/examples/03_chunking_demo.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/docs/examples/03_chunking_demo.py) |
| Code | try_ingest.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_ingest.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_ingest.py) |
| Code | Sample PDFs | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/sample_docs/aldermoor_procurement_policy.pdf) |
| Code | retrieval.py and prompts.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/retrieval.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/rag/retrieval.py) |
| Code | try_models.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_models.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/try_models.py) |
| Transcript | `2026-10-17.vtt` | [open](../transcripts/2026-10-17.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-17.vtt) |
| Notes | `2026-10-17-meridian-ai-rag-backend.md` | [open](../notes/2026-10-17-meridian-ai-rag-backend.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-17-meridian-ai-rag-backend.md) |

## What was taught

The class opened with a learner sharing how one in-depth project helped him get a fresher job. It then went through the course slides on the eight RAG steps and how to choose tools, with Meridian's local and cloud choices. The rest was live code in the Meridian backend, one file at a time, each with a small try_ script: llm.py, embeddings.py, the Chroma vector store, the document store, chunking and stable chunk IDs, ingestion, and retrieval with similarity, multi-query and contextual strategies. The class ended with a self-check lab, homework on RAG variants, and a long open Q&A.

## Main ideas

- A RAG system has eight steps (parse, chunk, embed, store, retrieve, rerank, generate, evaluate), and each step has several tool choices that depend on scale.
- Use the same embedding model for indexing and for the query, or the vectors cannot be compared.
- Meridian uses one APP_MODE setting to switch between local (Gemini embeddings, Chroma, local uploads folder) and cloud (Vertex AI embeddings, Vertex AI Vector Search, Cloud Storage).
- Keep the original PDFs, because a new embedding model, chunk size or bug fix means re-indexing from the source.
- Chunk IDs are built with a hash of file, page and position, so re-ingesting the same file does not create duplicates.
- Similarity scores sit in a narrow band; compare them with each other, not with zero.
- Meridian offers three retrieval strategies behind one shape: plain similarity, multi-query rewriting, and contextual compression.
- Test each file on its own and check answers by hand from the logs before reaching for evaluation tools.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:06:07](../transcripts/2026-10-17.vtt#L294) | Agenda and a learner's job story | Plan for the day is to understand the code and run it locally; a learner who got a fresher job shares how one in-depth project helped (from 00:12:13). |
| [00:09:13](../transcripts/2026-10-17.vtt#L459) | Eight steps of RAG | Slides walk through parsing, chunking, embedding, store, retrieve, rerank, generate and evaluate, with tool options for each. |
| [00:27:03](../transcripts/2026-10-17.vtt#L1309) | Docling and vector DB choice | Docling is shown as an example of RAG without vectors, then the five questions for choosing a vector database. |
| [00:33:12](../transcripts/2026-10-17.vtt#L1609) | Where Meridian sits | Frameworks compared, then Meridian's local and cloud stack: PyPDFLoader, recursive splitting 1000/100, Gemini embeddings, Chroma versus Vertex AI, uploads folder versus bucket. |
| [00:44:03](../transcripts/2026-10-17.vtt#L2114) | llm.py: get_llm and extract_text | The two backend files are copied in; get_llm is created on first use with lru_cache, and extract_text joins list-style Gemini replies. |
| [01:02:47](../transcripts/2026-10-17.vtt#L3049) | Testing the LLM and similarity demo | A check script invokes the model and prints the reply type; then the three-chunk similarity demo is run. |
| [01:05:48](../transcripts/2026-10-17.vtt#L3269) | embeddings.py and settings | Embedding model follows app mode, both give 768 numbers; the setting is traced from settings.py to .env. |
| [01:15:19](../transcripts/2026-10-17.vtt#L3814) | try_embeddings and similarity scores | Running the script shows the 768-number vector and cosine scores; adding a related sentence lifts a score from 0.55 to 0.71. |
| [01:38:51](../transcripts/2026-10-17.vtt#L4779) | Can you delete the originals? | A poll question on deleting the PDFs after embedding, answered with the re-indexing argument. |
| [01:48:15](../transcripts/2026-10-17.vtt#L5214) | Chroma store and document store | try_store adds, searches and deletes texts and creates the .meridian folder; the SQLite file is opened; try_documents saves a PDF to uploads. |
| [02:06:24](../transcripts/2026-10-17.vtt#L6274) | Chunking and stable chunk IDs | data_ingestion is shown; chunks of 200 with overlap 40 are printed, and a SHA-1 ID per chunk stops duplicates. |
| [02:22:08](../transcripts/2026-10-17.vtt#L7134) | Ingest all four sample PDFs | ingest_stored_pdfs runs on the four sample PDFs: 4 files, 4 pages, 4 chunks; updating one line is discussed. |
| [02:34:33](../transcripts/2026-10-17.vtt#L7909) | retrieval.py: prompts and three strategies | Prompts, similarity, multi-query with de-duplication, and contextual compression are explained, then the chain. |
| [02:42:21](../transcripts/2026-10-17.vtt#L8339) | try_models run | All three modes are run on a servo-motor payment-terms question; chunks, calls and timings are compared, with ChatGPT used to explain the log. |
| [02:51:30](../transcripts/2026-10-17.vtt#L8929) | Lab, homework and wrap-up | Five-question self-check lab, a variants lab (MMR, hybrid and others) and a long-document challenge are set as practice. |
| [03:03:11](../transcripts/2026-10-17.vtt#L9654) | Open Q&A | Long Q&A on updating chunks, Chroma in production, Kubernetes, caching, tables in PDFs, and a policy-document use case. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:06:07](../transcripts/2026-10-17.vtt#L294) | Meridian AI course slides (Netlify) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Module 4 on the tools behind RAG is shown and shared in chat; a PDF copy and the Presentation Link file are also mentioned. |
| [00:06:07](../transcripts/2026-10-17.vtt#L294) | Meridian AI learner repo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | The code repo; files are pulled from the reference copy into the working project. |
| [00:27:03](../transcripts/2026-10-17.vtt#L1309) | Docling demo page | not in the repo | Shown as an example of splitting a document into tables, pictures and chunks without vectors. The exact URL is not spoken. |
| [00:23:57](../transcripts/2026-10-17.vtt#L1124) | Google Cloud console (Vertex AI vector search) | not in the repo | Opened to look for Vector Search; menus had moved after a rebrand. |
| [00:34:50](../transcripts/2026-10-17.vtt#L1694) | Google Cloud Storage bucket page | not in the repo | Shown to explain where PDFs will live in cloud mode. |
| [00:44:03](../transcripts/2026-10-17.vtt#L2114) | llm.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/llm.py) | Copied in and read block by block: get_llm with lru_cache and extract_text. |
| [01:02:47](../transcripts/2026-10-17.vtt#L3049) | check script for the LLM | not in the repo | A short check.py was written live in the backend folder and run with uv. It is not in the repo file list. |
| [01:04:18](../transcripts/2026-10-17.vtt#L3179) | Similarity demo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/docs/examples/05_similarity_demo.py) | Run to show which of three chunks is closest to a question. |
| [01:05:48](../transcripts/2026-10-17.vtt#L3269) | embeddings.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/embeddings.py) | Read to show the model follows app mode and gives 768 numbers. |
| [01:09:02](../transcripts/2026-10-17.vtt#L3434) | settings.py and .env | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/config/settings.py) | Used to trace where the embedding model name and dimensions are set. |
| [01:15:19](../transcripts/2026-10-17.vtt#L3814) | try_embeddings.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_embeddings.py) | Run to print the vector and cosine scores for a question and three texts. |
| [01:40:24](../transcripts/2026-10-17.vtt#L4859) | vector_store.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/vector_store.py) | Local Chroma store and cloud store switched by app mode. |
| [01:48:15](../transcripts/2026-10-17.vtt#L5214) | try_store.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_store.py) | Adds three texts, searches, deletes, and creates the .meridian Chroma folder. |
| [01:51:18](../transcripts/2026-10-17.vtt#L5389) | Online SQLite viewer | not in the repo | Used to open chroma.sqlite3 when the editor extension failed. |
| [01:55:59](../transcripts/2026-10-17.vtt#L5604) | document_store.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/document_store.py) | Save, location and iterate PDFs, local folder or cloud bucket. |
| [02:00:41](../transcripts/2026-10-17.vtt#L5874) | try_documents.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_documents.py) | Saves a sample procurement policy PDF into the uploads folder. |
| [02:06:24](../transcripts/2026-10-17.vtt#L6274) | data_ingestion.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/data_ingestion.py) | Splitter, stable chunk IDs, ingest_pdf and ingest_stored_pdfs. |
| [02:09:36](../transcripts/2026-10-17.vtt#L6414) | LangChain RAG documentation | not in the repo | Shown to confirm the same load and split pattern is used in the docs. URL not spoken. |
| [02:11:12](../transcripts/2026-10-17.vtt#L6514) | Chunking demo | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/docs/examples/03_chunking_demo.py) | Run to print chunks of about 200 characters with overlap 40. |
| [02:15:59](../transcripts/2026-10-17.vtt#L6784) | try_ingest.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_ingest.py) | Ingests the procurement policy PDF twice to show the count stays at one chunk. |
| [02:22:08](../transcripts/2026-10-17.vtt#L7134) | Sample PDFs | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/sample_docs/aldermoor_procurement_policy.pdf) | All four sample PDFs are copied to uploads and ingested. |
| [02:34:33](../transcripts/2026-10-17.vtt#L7909) | retrieval.py and prompts.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/rag/retrieval.py) | Three retrieval strategies and the answer chain; the answer and extraction prompts are read here too. |
| [02:42:21](../transcripts/2026-10-17.vtt#L8339) | try_models.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/try_models.py) | Runs similarity, multi-query and contextual modes on one question and logs chunks and timing. |
| [02:51:30](../transcripts/2026-10-17.vtt#L8929) | Module 4 lab and variants slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | The five-question lab and the retrieval variants practice are in the lab part of the module; learners are told to run them themselves. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:37:54](../transcripts/2026-10-17.vtt#L1829) **What is a serverless vector DB and how is it different?** Serverless means you hit the service when needed and pay per use, like Lambda. It is a different idea from vectorless RAG, which was shown with Docling.
- [00:39:27](../transcripts/2026-10-17.vtt#L1884) **If the Gemini embedding model is deprecated, does it hurt an existing vector DB?** Answered as fine, though the same-model rule means any switch of model needs re-indexing.
- [00:55:09](../transcripts/2026-10-17.vtt#L2684) **Why use lru_cache for get_llm?** It keeps the model object so it is created once and reused. It does not cache questions or answers. It can be removed to keep things simple.
- [01:16:49](../transcripts/2026-10-17.vtt#L3924) **Is cosine similarity a must, and does it work for images?** Any distance such as Euclidean works. Images work the same way if the embedding model supports them.
- [02:03:21](../transcripts/2026-10-17.vtt#L6039) **Why delete chunks in try_store, and how does indexing fit with chunks and embeddings?** The delete was only a demo of IDs. Indexing happens when vectors are stored; finding nearest chunks happens at query time.
- [02:25:13](../transcripts/2026-10-17.vtt#L7334) **If one chunk of a file changes slightly, is the rest treated as a duplicate?** Any change in a chunk gives a new ID. To update one line, re-chunk that PDF, find the chunk and its ID, and update just that entry.
- [02:29:53](../transcripts/2026-10-17.vtt#L7629) **Why not check for duplicate files instead of chunk IDs?** Chunk IDs are the safer guard because uploads cannot be controlled.
- [02:39:19](../transcripts/2026-10-17.vtt#L8169) **Are we sending data to Gemini? What about sensitive data?** Use a local model or the company-approved tool for sensitive data.
- [03:04:16](../transcripts/2026-10-17.vtt#L9719) **How do we handle a deleted section when documents come from many sources?** Use metadata to find which file changed, delete its chunks and re-ingest that file. A fuller answer is promised in a later project.
- [03:08:00](../transcripts/2026-10-17.vtt#L9969) **Is Chroma fine for production, and does moving to a cloud DB mean changing code?** Chroma can be used in production. Meridian switches stores by app mode, and another store such as an Azure one could be added the same way.
- [03:18:35](../transcripts/2026-10-17.vtt#L10599) **How do you cache repeated chatbot questions?** Compare the new query with cached queries by semantic score and reuse the answer above about 90 percent, depending on the domain. Promised in a later RAG project.
- [03:20:17](../transcripts/2026-10-17.vtt#L10669) **How are tables in PDFs handled?** Extract them earlier or use Docling, which is heavy but good with tables. The ordering must be handled by you.
- [03:31:39](../transcripts/2026-10-17.vtt#L11504) **Is a vector DB the same as exposing a database to the LLM with text-to-SQL?** No. Text-to-SQL turns a question into SQL queries and is a different approach.
- [03:34:24](../transcripts/2026-10-17.vtt#L11719) **For 30-40 page policy documents and about 30 cases a month, use RAG or upload to the tool?** RAG is advised over sending the whole documents each time. For internal use, a project with a knowledge base in the company's chat tool is also suggested.

## Assignments

- Create a GCP account before the cloud sessions.
- Run the five-question lab (try_questions style script) yourself and read the logs.
- Try the variants practice (MMR, hybrid search, query decomposition, follow-up rewriting, re-ranking) in a separate variants lab file without changing project code.
- Create long documents, set the chunk size near 200, and see how retrieval behaves.
- Revise earlier RAG classes and the Module 4 slides before the next session.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:32:59](../transcripts/2026-10-17.vtt#L7809) | Teaching portion ends about 2h57m and the notes skip everything after it. | A long Q&A runs from about 03:00:00 to 03:37:41, covering internship questions, Kubernetes and CI/CD for later projects, semantic caching, PyPDF versus PyMuPDF, tables with Docling, text-to-SQL, Chroma in production, a policy-document use case, and the upcoming AI system design course. The notes cover only a few of these. |
| [01:02:47](../transcripts/2026-10-17.vtt#L3049) | The llm.py code is reconstructed with names like settings.google_api_key and settings.temperature. | The repo file uses settings.GOOGLE_API_KEY, settings.llm_model_name and settings.llm_temperature, imported from config.settings. The notes already warn the code is reconstructed. |
| [02:11:12](../transcripts/2026-10-17.vtt#L6514) | Chunking demo described only in general terms. | The demo run is docs/examples/03_chunking_demo.py, printing three chunks of about 190 characters with size 200 and overlap 40. |
| [02:51:30](../transcripts/2026-10-17.vtt#L8929) | The lab uses its own question script as part of the repo. | The lab and variants practice are in the Module 4 slides; no try_questions file appears in the repo file list. |

## About the recording

- Transcript has a gap from 01:22:58 to 01:31:13 that matches the break announced earlier.
- Short internet drop near 01:12:16 and the speaker switched Wi-Fi; one question was lost.
- Speech-to-text errors are frequent (for example Chroma appears as Kuruma, and Vertex AI vector search as Meridian AI or Vector AI).
- Student speech is lightly tagged only in the Q&A segments; questions during teaching appear untagged inside the instructor lines.
- The class ends at 03:37:41 with the instructor closing normally.

---

← [Class 27: Meridian AI: settings, errors, logging and RAG theory](../classes/2026-10-11-meridian-ai-settings-errors-logging-and-rag.md) · [All classes](../classes/README.md) · [Class 29: Meridian AI: agents, tools, middleware, FastAPI basics](../classes/2026-10-18-meridian-ai-agents-tools-middleware-fastapi.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
