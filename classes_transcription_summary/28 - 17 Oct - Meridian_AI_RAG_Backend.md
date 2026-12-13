# 🧱 Class 28: Building Meridian AI's RAG Backend, Module by Module
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** Day 28 (17 October 2026)

---

## 📰 Quick Updates
- 🎉 **A learner from the batch landed a job (SDE-1) as a fresher** after working on one project in real depth. He joined briefly to share what the interview was like (see *Why Depth Matters* below).
- ☁️ **Create a GCP account now.** This class stays on the local machine; the cloud side of the project starts next, most probably in the following session.
- 🔎 **Today's goal:** understand the nitty-gritty of the project code and run it locally, one file at a time: LLM → embeddings → vector store → document store → ingestion → retrieval.
- 📦 The code is on GitHub (the project is being built in a separate repo), and the project files will also be shared as a zip.

---
## Resources for the class
- The interactive course presentation (Netlify link, plus a PDF copy) shared in the class chat
- The project's GitHub repository (**Meridian AI**) and the reference code it pulls files from
- LangChain documentation on RAG (document loading and splitting)

---

## 🧭 Where We Are: From RAG Theory to Project Code

RAG itself was taught in depth in earlier classes. This session is **RAG with respect to the project**: a large part of Meridian AI is built on RAG, and since learners are expected to put the project on their CV, they need to be able to explain every piece of it.

The approach is deliberate. The full project is never written in one go, even though a tool like Claude could generate all the files. It is developed **module by module**, and each file is copied in, read block by block, and tested on its own. The last few classes have stayed almost entirely in the **backend** module, because that is where the main logic lives and where AI-engineer interview questions come from.

The plan for the session:

1. **The RAG toolbox** — what tools exist for each step, and which ones Meridian uses
2. **Talking to Gemini** — `llm.py`
3. **Turning text into numbers** — `embeddings.py`
4. **Storing meaning and keeping originals** — vector store and document store
5. **From PDF to index** — chunking, chunk IDs and ingestion
6. **Retrieval and the answer** — three retrieval strategies and the chain

---

## 🎯 Why Depth Matters: One Learner's Interview Story

The learner had earlier gone through an interview where, by his own account, he did badly: he struggled with basic questions about APIs and RAG, and the projects on his CV were copied, so he could not explain them. This time he had coded and understood a real project, and he could talk about it for 20 to 30 minutes. The DSA portion was only two basic questions. The project discussion was what gave him credibility.

Mayank's takeaways:

- **One project done in real depth beats five to seven projects on a CV.** The interviewer can tell when any follow-up question gets a confident answer.
- **A vibe-coded project is very hard to explain.** Most people never read the code an AI tool gives them; they run it, or ask the tool to run it, and move on.
- **College and tier matter much less** than being able to defend your own work.
- To put Meridian on a CV, **build it yourself once** first.

---

## 🧰 The RAG Toolbox: Eight Steps, Many Choices

A RAG system can broadly be divided into **eight steps**:

```mermaid
flowchart LR
    A["1️⃣ Parse<br/>files → text"] --> B["2️⃣ Chunk<br/>cut into pieces"]
    B --> C["3️⃣ Embed<br/>text → numbers"]
    C --> D["4️⃣ Store<br/>keep the vectors"]
    D --> E["5️⃣ Retrieve<br/>find the closest"]
    E --> F["6️⃣ Rerank<br/>(optional)"]
    F --> G["7️⃣ Generate<br/>the answer"]
    G --> H["8️⃣ Evaluate"]

    style F fill:#e5e7eb,stroke:#9ca3af
```

This discussion is specifically about **vector RAG**, though other kinds exist. The presentation also leans a little into **system design**: not just which tools exist at each step, but when each is the right choice for a given scale or design decision.

| Step | Options mentioned |
|---|---|
| Parsing | PyPDF, Unstructured, LlamaParse, Google Document AI, Docling |
| Embedding | Gemini, Vertex AI, OpenAI, open-weight models run locally |
| Vector store | Chroma, FAISS, Qdrant, pgvector, Pinecone, Weaviate, Milvus, Elasticsearch / OpenSearch, Vertex AI Vector Search |
| Framework | LangChain, LlamaIndex, Haystack, DSPy, or no framework |
| Reranking | Cohere Rerank, BGE reranker, cross-encoders |
| Evaluation | Ragas (very common), DeepEval, TruLens, LangSmith, your own question list |

### A Quick Look at Docling: RAG Is Not Only Vector RAG

Mayank showed **Docling** as a way of turning an unstructured document into a structured one. It reads a page much as a person would and separates **tables, pictures, formulas and text chunks**, and it records **provenance** (how the pieces are connected). He presented it as an example of doing RAG **without vectors**: a query about a table can pull out that table's data directly. The point was awareness: people usually hear "RAG" and think only of vector RAG.

### Choosing an Embedding Model

| What to check | What it means |
|---|---|
| **How many numbers** (dimensions) | e.g. 768 or 1024. More numbers can capture more information, but cost more **space and time** in the database |
| **Languages** | English is normally supported; other languages and data types need checking |
| **How much text it accepts** | Long chunks need a model with a long input limit |
| **Hosted or open** | A hosted API is simple and pay-per-use; an open-weight model runs on your own machine |

The rule that matters most: **use the same model for indexing and for search.** The chunks are turned into vectors by the embedding model, and the user's query must be turned into a vector by that same model, or the numbers cannot be compared.

### What a Vector Database Does

- **Store** — keep each chunk's numbers
- **Find neighbors** — return the stored items closest to the question's numbers
- **Filter** — search only inside one file, one year or one customer
- **Keep up to date** — add, replace and delete items without rebuilding everything

For a few thousand chunks almost any choice is fast. The choice starts to matter at **millions**. With very little data you can do an **exact** search, comparing the question with every vector.

### Choosing a Vector Database: Five Questions

Mayank called this an especially important slide, because it is where the system-design call gets made. These are pointers based on each tool's properties, not fixed rules.

| Question | Guidance |
|---|---|
| **How many vectors will you store?** | Thousands: Chroma or FAISS works. Millions: Qdrant, pgvector or a managed service. Billions: Milvus or a managed service |
| **Do you already run a database or search engine?** | With Postgres, use pgvector; with Elasticsearch or OpenSearch, use their vector search. Fewer systems to operate |
| **Do you want to run servers?** | If not, Pinecone. If yes, Qdrant, Weaviate, Milvus and Chroma are easy to run |
| **Do you need filters or keyword search too?** | Qdrant, Weaviate, Elasticsearch and OpenSearch are strong here. Always test with your own filters |
| **Where must the data live?** | Region, privacy and contracts can decide this before performance does (e.g. data must stay in US data centres) |

### What a Framework Gives You

- **LangChain** (used in Meridian) provides the PDF loader (`PyPDFLoader`), recursive character splitting, **one vector store interface** over both Chroma and Vertex AI Vector Search, the Gemini chat model, prompt templates, and the **pipe** to join steps.
- **LlamaIndex** is strong when the whole job is indexing and querying documents.
- **Haystack** builds pipelines from typed components that can be tested one by one.
- **No framework** — a provider SDK and a vector client are enough for a very small app.

The big benefit is a **common interface**. Changing `embedding-001` to `embedding-005`, or Gemini to OpenAI or Anthropic, is a small change. It is also what lets the project move from a laptop to the cloud by changing one setting.

### Where Meridian Sits

| Step | 💻 Local mode | ☁️ Cloud mode |
|---|---|---|
| Parser | `PyPDFLoader` | `PyPDFLoader` |
| Chunking | Recursive splitter, size **1000**, overlap **100** | Same |
| Embedding | `gemini-embedding-001` | `text-embedding-005` through Vertex AI |
| Vector store | **Chroma** | **Vertex AI Vector Search** |
| Original PDFs | `.meridian/uploads` folder | **Google Cloud Storage** bucket |
| Generation | Gemini | Gemini |
| API key | `.env` file | Secret Manager (the `.env` file is not sent to the cloud) |

A bucket is simply a place to store files, much like Google Drive. Mayank thought `text-embedding-005` is due to be deprecated around next April, but it is still usable for the project.

> 📝 **Console note:** while looking for Vector Search in the Google Cloud console, the class found that the menus had moved: Vertex AI has been rebranded as **Gemini Enterprise Agent Platform**. The services are expected to still be there.

### One Variable Switches Local and Cloud

The same code runs in both places. The app mode (environment) value in `.env` decides which branch is taken, much like separate **dev, QA and prod** environments.

```mermaid
flowchart TD
    M{"APP_MODE"}
    M -->|local| L["gemini-embedding-001<br/>Chroma<br/>local uploads folder"]
    M -->|cloud| C["text-embedding-005<br/>Vertex AI Vector Search<br/>Cloud Storage bucket"]

    style L fill:#dcfce7,stroke:#22c55e
    style C fill:#dbeafe,stroke:#3b82f6
```

Why not use Google's vector database locally too? Because it cannot run on your machine. Note also that **"local" does not mean everything is local**: local mode still calls Gemini over the web with an API key.

---

## 🧠 Part 1: Talking to Gemini — `llm.py`

In the backend's `rag` folder, `llm.py` holds the model connection used by **both** the RAG chain (`retrieval.py`) and the **audit agent**. Creating it in one shared file avoids two different configurations.

### Create on First Use, Not on Import

In production projects, many objects are created **when they are first used**, not when the file is imported or the app starts, because a particular run may never need them. The object is then reused. Creating a model object is cheap, but not free.

That is what `lru_cache` is for: it keeps the object and hands it back every time.

> 📝 The code blocks in these notes are **reconstructed from the narration** in class. Module, function and setting names are as best heard, so check them against the repo.

```python
from functools import lru_cache

from langchain_google_genai import ChatGoogleGenerativeAI

# get_settings and ConfigurationError come from the project's own config and exception modules


@lru_cache(maxsize=1)
def get_llm():
    settings = get_settings()
    if not settings.google_api_key:
        raise ConfigurationError("The Google API key is empty")

    return ChatGoogleGenerativeAI(
        model=settings.llm_model_name,
        google_api_key=settings.google_api_key,
        temperature=settings.temperature,
    )
```

What to notice:

- **The second call returns the same object.**
- **An empty key raises a clear error.**
- The model name, key and temperature all come from settings.
- **Temperature** controls how random the answers are.
- The cache stores the **model object**, not questions and answers.

### A Detour on LRU Cache

**LRU** stands for **Least Recently Used**. Mayank recalled that implementing an LRU cache was a favourite Microsoft interview question around 2019–2020, and it still comes up in system design interviews. It is not hard to understand but is harder to implement; today you use it directly. It is worth reading about as an optimisation technique. If it confuses you for now, remove the decorator and the code still works. A **singleton** object would also do the job.

### Extracting the Text From a Reply

Gemini sometimes replies with a **plain string** and sometimes with a **list of content blocks** (each with a type such as `text`). A small helper handles both:

```python
def extract_text(content):
    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    return content  # a plain string stays as it is
```

The helper is safe to call on any reply. Handling the different shapes a model (Gemini, Claude or ChatGPT) can return is one of those small things that matter at production level.

### Testing It

Each function is checked on its own, run from the backend folder with `uv`:

```bash
uv run python -c "
from rag.llm import get_llm, extract_text
reply = get_llm().invoke('Reply with exactly: hello')
print(type(reply.content))
print(extract_text(reply.content))
"
```

The same code can be pasted into a `check.py` file and run with `uv run python check.py`. In class the content came back as a `list`, and the helper pulled out the text.

Two checks worth doing yourself: **remove or break the API key** and confirm the code fails with an error, and **print the reply type** to see how the blocks are built.

---

## 🔢 Part 2: Turning Text Into Numbers — `embeddings.py`

### See It First: The Similarity Demo

A small example script holds three text chunks and a question, scores each chunk against the question, and shows which is closest. **The top result is what RAG would hand to the model as context.**

```bash
uv run python <reference-repo>/docs/examples/similarity_demo.py
```

Meridian's index uses **dot product** distance, a close relative of **cosine similarity**.

### The Rules

- **The same model must be used for indexing and querying.** Which model that is follows the app mode.
- Local mode uses `gemini-embedding-001`; cloud mode uses `text-embedding-005`.
- Both produce **768-dimension** vectors. In cloud mode that number is fixed by the Vector Search index, which is set up through GitHub Actions.
- LangChain's `VertexAIEmbeddings` class is deprecated. **`GoogleGenerativeAIEmbeddings` covers both** the Gemini API and Vertex AI (with `vertexai=True`), so one class serves both modes.

```python
from langchain_google_genai import GoogleGenerativeAIEmbeddings


def get_embeddings():
    settings = get_settings()

    if settings.app_mode == "cloud":
        return GoogleGenerativeAIEmbeddings(
            model=settings.cloud_embedding_model_name,
            vertexai=True,
            # project and region settings for Vertex AI
        )

    if not settings.google_api_key:
        raise ConfigurationError("APP_MODE=local needs a Google API key")

    return GoogleGenerativeAIEmbeddings(
        model=settings.local_embedding_model_name,  # gemini-embedding-001
        google_api_key=settings.google_api_key,
        output_dimensionality=settings.embedding_dimensions,  # 768
    )
```

### Following a Setting Across Files

Mayank traced where the embedding model name comes from:

1. `embeddings.py` asks `settings` for the local embedding model name.
2. In `settings.py`, the field reads the value from `.env`.
3. If nothing is there, the default (`gemini-embedding-001`) is used.

`.env` is read **by** `settings.py`, which also holds things like conditions and fixed values. The **embedding dimension** is set in `settings.py`, not in `.env`. The same Google API key serves both the chat model and the embeddings. Being able to hop from file to file like this is part of understanding a project.

### Trying the Embeddings

```python
# try_embeddings.py
from rag.embeddings import get_embeddings


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(y * y for y in b) ** 0.5
    return dot / (norm_a * norm_b)


embeddings = get_embeddings()
question = "..."          # the question used in the lab file
texts = ["...", "...", "..."]  # three short sample texts

question_vector = embeddings.embed_query(question)
print(len(question_vector))   # 768
print(question_vector[:4])    # first four numbers only

for text, vector in zip(texts, embeddings.embed_documents(texts)):
    print(round(cosine_similarity(question_vector, vector), 2), text)
```

```bash
uv run python try_embeddings.py
```

> ⚠️ The first run failed with "no module named `rag`". Moving the script one level up, where the `rag` package can be found, fixed it.

### What Happens Inside

```mermaid
flowchart LR
    Q["❓ Question"] --> EM["Embedding model<br/>(same one for both)"]
    T["📄 3 texts"] --> EM
    EM --> QV["1 question vector<br/>768 numbers"]
    EM --> TV["3 text vectors<br/>768 numbers each"]
    QV --> S["Similarity score<br/>for each text"]
    TV --> S
    S --> Top["🏆 Highest score<br/>goes to RAG"]

    style Top fill:#f59e0b,color:#fff
```

A person reading the question can tell at once which text answers it. The code has no such instinct, so both sides are turned into vectors and compared. A good embedding model ranks the right one first; a weak one could pick the wrong one, much as a small child might. In the demo the closest text scored **0.85**. Printing the whole question vector showed all 768 values.

### The Experiment: Meaning, Not Words

Mayank added a related sentence (servo motors being paid for filling-line equipment) to one of the lower-scoring entries. Its score jumped from **0.55 to 0.71**. Removing the sentence brought it back to 0.55. The score moves with the **meaning**, not exact word matches.

Two things to remember about the numbers:

- **Unrelated does not mean zero.** Weak matches still scored about 0.55 to 0.57, because real scores are squeezed into a narrow band. **Compare scores with each other, never with 0.**
- The score is **not an accuracy figure**; it is only a similarity used to rank.

Cosine similarity is not compulsory. Euclidean distance and other measures work too.

---

## 🗄️ Part 3: Storing Meaning and Keeping the Originals

There are two separate things to store:

```mermaid
flowchart LR
    PDF["📄 PDF"] --> DS["📁 Document store<br/>keeps the original file<br/>(folder or bucket)"]
    PDF --> VS["🔢 Vector store<br/>keeps chunks + numbers<br/>(Chroma or Vertex AI)"]

    style DS fill:#dbeafe,stroke:#3b82f6
    style VS fill:#dcfce7,stroke:#22c55e
```

### The Interview Question: Can You Delete the Originals?

*Once the embeddings are created, can you delete the original files?* Most of the class said yes. The answer is **no**.

- The vector database holds **chunks and vectors**, not your PDF.
- If a **newer, better embedding model** comes out, you must embed again, and you cannot make new embeddings out of old embeddings.
- A **new chunk size** or a **bug fix** also means re-indexing everything.

### The Vector Store

For every chunk the store keeps **its numbers, its words and where it came from**. Given a question vector, it returns the closest chunks. Chroma writes to a folder, so the index **survives an app restart**. LangChain gives the same calls for both backends:

| Call | What it does |
|---|---|
| `add_documents` / `add_texts` | Add chunks with their IDs |
| `similarity_search(question, k=3)` | Return the 3 closest chunks |
| `as_retriever()` | Use the store as a retriever |
| `delete(ids=...)` | Remove entries by ID |

```python
from functools import lru_cache

from langchain_chroma import Chroma

from rag.embeddings import get_embeddings


def _local_store():
    settings = get_settings()
    return Chroma(
        collection_name=settings.collection_name,
        embedding_function=get_embeddings(),
        persist_directory=str(settings.chroma_directory),
    )


@lru_cache(maxsize=1)
def get_vector_store():
    settings = get_settings()
    # a single expression picks the store from the app mode
    return _cloud_store() if settings.app_mode == "cloud" else _local_store()
```

- The store **connects on first use**, so the API (and its health check, coming with the FastAPI server) can start before anything is configured.
- `_cloud_store()` does the same job using Vertex AI Vector Search, and needs more details such as the project and region. It will be covered on the cloud.
- Passing `get_embeddings()` into the store is how it knows which embedding model and dimension to use, so the embedding function built earlier now becomes part of the store.

### Trying the Store

```python
# try_store.py
from rag.vector_store import get_vector_store

store = get_vector_store()
ids = ["demo-1", "demo-2", "demo-3"]
texts = ["...", "...", "..."]  # short facts, e.g. servo motor payments, FY revenue

store.add_texts(texts, ids=ids)

for doc in store.similarity_search("When do we pay servo motor suppliers?", k=2):
    print(doc.page_content)

store.delete(ids=ids)  # clean up the demo entries
```

```bash
uv run python try_store.py
```

Running it creates a **`.meridian`** folder containing `chroma.sqlite3` and a folder of `.bin` files. Opening the SQLite file in a viewer shows tables for collections, metadata, migrations, segments, tenants, databases, embeddings and full-text search. There is no need to study these internals.

Step by step:

1. The first `get_vector_store()` call creates the Chroma store.
2. `add_texts` embeds each text into 768 numbers and stores it under our ID.
3. `similarity_search` embeds the question and returns the closest entries.
4. `delete` removes them, so the database ends up **empty**. That is why nothing showed when the SQLite file was inspected afterwards.

The embedding calls are HTTP requests to the API and are charged, though the cost here is very small. Deleting after searching was only to demonstrate IDs; **normally you keep the data**.

### The Document Store

The document store needs only two operations:

- **Save** — keep a copy of the uploaded PDF and return where it was stored (the `.meridian/uploads` folder locally, the Cloud Storage bucket on the cloud).
- **Iterate over the PDFs** — hand back each stored file's local path and source, one at a time.

```python
# Sketch of document_store.py
import os
import shutil


def save(local_path, filename):
    """Keep a copy of the uploaded PDF and return where it was stored."""
    name = os.path.basename(filename)

    if settings.app_mode == "cloud":
        blob = _bucket().blob(name)          # GCS bucket from settings
        blob.upload_from_filename(local_path)
        return f"gs://{settings.gcs_bucket_name}/{name}"

    os.makedirs(settings.uploads_directory, exist_ok=True)
    target = os.path.join(settings.uploads_directory, name)
    shutil.copy(local_path, target)
    return target
```

The PDF iterator is used as a **context manager**. On the cloud, each file is downloaded to a **temporary folder** that must be cleaned up afterwards. Handing out one file at a time (download → embed → store → delete) keeps the project working **in a scalable way**, even with hundreds of files. There is also a helper that returns a human-readable storage **location**.

### Trying the Document Store

```python
# try_documents.py
from rag import document_store

print(document_store.location())
document_store.save("sample_docs/<procurement-policy>.pdf", "<procurement-policy>.pdf")

# then loop over the stored PDFs and print each source
```

```bash
uv run python try_documents.py
```

The PDF appears under `.meridian/uploads`. You do **not** need to create that folder or copy files into it by hand; the code does it. The same code will run on the cloud, so every function has to exist in it: nothing gets created there by magic.

---

## ✂️ Part 4: From PDF to Index — Chunking and Ingestion

With the building blocks ready, the next step is to run real PDFs through them.

```mermaid
flowchart LR
    A["📄 PDF"] --> B["PyPDFLoader<br/>pages"]
    B --> C["✂️ Splitter<br/>chunks"]
    C --> D["🆔 Stable ID<br/>per chunk"]
    D --> E["🔢 Embeddings"]
    E --> F["🗄️ Vector store<br/>(builds the index)"]

    style D fill:#f59e0b,color:#fff
```

### Why Cut It at All?

| Problem | Explanation |
|---|---|
| **Too big to send** | A whole document may not fit in a prompt, and costs more the longer it is. One full Harry Potter book could run past a million tokens |
| **Too blurry to search** | One set of 768 numbers for a whole book or page "describes everything and nothing" |
| **A sentence is the answer** | A small chunk matches a question much more precisely |

### The Splitter and Overlap

Meridian uses LangChain's **recursive character text splitter**, the same approach shown in LangChain's RAG documentation and compared with fixed-character splitting in earlier classes.

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.chunk_size,        # project value: 1000
    chunk_overlap=settings.chunk_overlap,  # project value: 100
)
chunks = splitter.split_documents(pages)
```

**Honest note from the slides:** each sample PDF is one short page, so with these settings it becomes **exactly one chunk**. The chunking code matters for your own, longer documents.

To make chunking visible, the procurement policy was split with a **size of 200 and overlap of 40**:

| Chunk | Characters |
|---|---|
| 1 | 199 |
| 2 | 192 |
| 3 | 171 |

Neighbouring chunks share a little text. Because they follow one another in the document, the overlap keeps them connected instead of completely independent. Changing the size and overlap changes the result.

**Choosing a chunk size:** neither too large nor too small. In practice it is found by **experiment**, with 1,000 or 1,500 as a common starting point. You can also ask ChatGPT or Claude, describing your project, for a sensible place to start.

### Stable Chunk IDs: No Duplicates on Re-indexing

The vector store needs an ID for every chunk. Meridian does not number them `1, 2, 3`; it builds each ID with `hashlib`. **SHA-1** turns a key describing the chunk into a fixed **40-character** fingerprint, so **the same chunk always gets the same ID**.

```python
import hashlib


def chunk_ids(chunks):
    ids = []
    for position, chunk in enumerate(chunks):
        source = chunk.metadata.get("source", "")
        page = chunk.metadata.get("page", 0)
        key = f"{source}:{page}:{position}"
        ids.append(hashlib.sha1(key.encode()).hexdigest())
    return ids
```

> 📝 **Check this in the repo.** The slide says IDs come from **file, page and position** (used in the sketch above). In discussion, Mayank described the ID as based on the chunk's **content**, so that even a one-character change gives a new ID. The two behave differently when a document is edited, so confirm what `data_ingestion.py` actually puts into the key.

The point of stable IDs: if the same file is indexed again by mistake, the chunk count **must not grow**. A matching ID is overwritten or updated, not added a second time. If every run produced a different ID, the store would end up holding two copies of the same vector. This matters as a knowledge base grows over time.

### Ingesting a PDF

```python
from langchain_community.document_loaders import PyPDFLoader


def ingest_pdf(local_path, source):
    try:
        pages = PyPDFLoader(local_path).load()
    except Exception as exc:
        raise IngestionError(f"Could not read {source}") from exc

    for page in pages:
        page.metadata["source"] = source   # remember where it came from

    chunks = split_into_chunks(pages)
    if chunks:
        get_vector_store().add_documents(chunks, ids=chunk_ids(chunks))
    return len(pages), len(chunks)
```

`PyPDFLoader` supplies page metadata itself. The **source** is recorded as well, because it is needed later to cite the answer and to make changes.

**Demo: index the same file twice.**

```python
# try_ingest.py
from rag.data_ingestion import ingest_pdf

pdf = "sample_docs/<procurement-policy>.pdf"
print(ingest_pdf(pdf, source=pdf))
```

```bash
uv run python try_ingest.py   # stores 1 chunk
uv run python try_ingest.py   # same chunk ID again, still 1 chunk
```

Printing the IDs showed the identical value on every run.

### Ingesting Every Stored PDF

There are two entry points that share the same steps: `ingest_pdf` for **one** file, and `ingest_stored_pdfs` for **all** files in the document store.

```python
from rag.data_ingestion import ingest_stored_pdfs

print(ingest_stored_pdfs())
```

`ingest_stored_pdfs` logs the location and the total number of files, raises an error if there are none, and otherwise ingests them one by one. With the four sample PDFs the result was **4 files, 4 pages, 4 chunks**.

In summary: **a PDF becomes pages, pages become chunks, each chunk keeps its source, and a bad PDF raises an ingestion error.**

### Updating One Line Without Re-indexing Everything

If one line changes, there is no need to redo every chunk of every document:

1. Re-run the chunking for **that PDF only**, with the same logic.
2. Find which chunk or chunks contain the line (with overlap, it may be more than one).
3. Get their IDs.
4. Use the IDs to pinpoint those entries in the vector store, then **update or delete** them.

Changes can be detected by comparing text, and documents will usually be **version controlled**; we have to write that logic ourselves. If changes are large and spread across many documents, or the **chunking strategy** changes, run the ingestion again for the whole store. Handling frequent updates and metadata will be covered in a separate project.

### How Indexing Fits In

This came out of a live question:

```mermaid
flowchart LR
    subgraph Index["📥 When you store"]
        A["Chunks"] --> B["Embeddings"] --> C["Vector store<br/>builds the index"]
    end
    subgraph Query["🔎 When a question arrives"]
        Q["Question"] --> QE["Embed with the<br/>same model"] --> F["Find nearest<br/>in the index"]
    end
    C --> F
```

The store does not just keep the vectors like rows in a plain table. It organises them internally (something like a **graph**) so that close matches can be found quickly. **Indexing happens at storage time; finding the closest chunks happens at query time.**

---

## 🔎 Part 5: Retrieval and the Answer — `retrieval.py`

This is the main takeaway of the module: **three retrieval strategies with one shape**. A question goes in and documents come out.

The pipeline around them:

1. **Retrieve** — return the chunks closest in meaning
2. **Format** — turn the chunks into one block of text with their source names
3. **Instruct** — tell the model to answer only from that text, and to say if it cannot
4. **Generate** — call Gemini and return plain text

### The Three Prompts

| Prompt | What it says |
|---|---|
| **System prompt** | You are a helpful assistant: answer from the context, keep the answer concise, and say when you cannot answer |
| **Answer prompt** | The system message followed by the human's input |
| **Extract prompt** | Copy, word for word, only the sentences from the context that help answer the question; if nothing is relevant, reply exactly `NO_OUTPUT` |

### Strategy 1: Similarity

The plain search: take the question, return the `k` closest chunks (3 here).

### Strategy 2: Multi-Query

The LLM rewrites the question into **three alternative phrasings**, using **structured output**. All **four** queries are searched, and the results are merged with **duplicates skipped**.

```mermaid
flowchart LR
    Q["❓ Original question"] --> LLM["🧠 LLM writes<br/>3 rephrasings"]
    LLM --> S["🔎 4 searches in Chroma"]
    Q --> S
    S --> M["🧹 Merge,<br/>skip duplicates"]
    M --> A["🧠 Gemini answers"]

    style M fill:#f59e0b,color:#fff
```

Different phrasings often return the same chunk. That chunk should reach the model **once**, not several times.

```python
from pydantic import BaseModel
from langchain_core.documents import Document


class AlternativeQuestions(BaseModel):
    questions: list[str]


def multi_query_retrieve(question: str) -> list[Document]:
    rewriter = get_llm().with_structured_output(AlternativeQuestions)
    result = rewriter.invoke(f"Write three alternative phrasings of this question: {question}")

    seen, merged = set(), []
    for query in [question, *result.questions]:
        for doc in similarity_retrieve(query):
            if doc.page_content not in seen:
                seen.add(doc.page_content)
                merged.append(doc)
    return merged
```

### Strategy 3: Contextual Compression

Fetch **10 chunks**, then have Gemini **trim each one** to the sentences relevant to the question (using the extract prompt) and drop the rest.

### Choosing a Strategy and Building the Chain

A `build_retriever` function picks the strategy from `retriever_type`. The default is **similarity**, and an unknown type raises an error. The steps are joined with **LCEL** pipes:

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


def build_rag_chain(retriever_type: str = "similarity"):
    retriever = build_retriever(retriever_type)
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | answer_prompt
        | get_llm()
        | StrOutputParser()
    )
```

An `ask_question` function logs that a RAG query was received, builds the chain for the chosen strategy, invokes it and returns the answer. In the full project this will be used **as a tool by the agent**.

### Running All Three

The data was already ingested, so the script only had to ask: *"What payment terms do servo motor suppliers get?"*

```python
# try_modes.py (sketch)
from rag.retrieval import ask_question

question = "What payment terms do servo motor suppliers get?"

for retriever_type in ["similarity", "multi_query", "contextual"]:
    print(retriever_type, ask_question(question, retriever_type=retriever_type))
    # the class script also printed the chunks used and the time taken
```

```bash
uv run python try_modes.py
```

What the logs showed:

| Strategy | Chunks in the prompt | What happened | Speed |
|---|---|---|---|
| **Similarity** | 3 (procurement policy, EU tariff schedule, annual report) | One search, one answer (about 5 seconds in this run) | ⚡ Fastest |
| **Multi-query** | 4 | Extra LLM call for rewrites, several searches, duplicates removed | Slower |
| **Contextual** | 1 short chunk (193 characters) | Several Gemini calls to filter the chunks before the final answer | Slowest |

The answers came from the **Aldermore Industries procurement policy**, with the source shown so you can tell where each fact came from. Contextual retrieval sends a much shorter prompt to the final call, but makes extra calls to get there.

Pasting the log output into ChatGPT and asking it to explain each strategy is a good way to study a run.

> 📝 **About the log line "AFC is enabled with max remote calls":** this comes from **automatic function calling** in Google's Gen AI SDK, which by default allows up to 10 calls.

### Which One to Use?

| Strategy | Good for |
|---|---|
| **Similarity** | Fast and cheap; right for clear questions (start here) |
| **Multi-query** | Vague or variously worded questions |
| **Contextual** | Long, noisy chunks (e.g. 2,000-character chunks you want to cut down) |

You choose by cost, time and latency. The prompt is what keeps the model honest.

---

## 🧪 Lab and Homework: Test It Yourself

### Five Plain Questions

The lab gives **five questions**, each with its expected answer and where that answer lives. Run them and check by hand, **before reaching for any evaluation metric**. Someone who understands their project and code well is the best judge of it.

**Read the logs**, and use the symptom to find the problem:

| Symptom | Where to look |
|---|---|
| A fact is wrong | The chunk (chunking) |
| "I don't know" for a question it should know | Chunking, embedding or what was retrieved |
| Wrong or poor answers generally | Chunking, embedding model or LLM |
| 503 or API error | The API call or service |
| A football question gets a real answer | The system prompt |
| Slow answers | Network latency, or extra calls being made |

Committing a short **document Q&A** write-up of this run is a good way to consolidate the work.

### Retrieval Variants (Practice Only)

Add these in a separate **variants lab** file. **Do not change the project code**: they are not used in Meridian AI, to avoid making it needlessly complex.

- **MMR**
- **Hybrid search** (fusing the rankings)
- **Query decomposition**
- **Follow-up rewriting**
- **Re-ranking**, with the model as judge

### The Stretch Challenge

Create **very long documents**, reduce the chunk size to around **200**, and watch how retrieval behaves. Mayank strongly recommended this as a way to master the full cycle.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ RAG backend<br/>LLM, embeddings, stores,<br/>ingestion, retrieval"] --> B["🔜 Agents<br/>running locally<br/>(RAG as a tool)"]
    B --> C["☁️ Deploy on GCP<br/>Vertex AI, Cloud Storage,<br/>Secret Manager, GitHub Actions"]

    style B fill:#f59e0b,color:#fff
    style C fill:#22c55e,color:#fff
```

The next part of the project covers the **agents** and running them locally, followed by the **cloud** version. A separate, much more in-depth **RAG project** is also planned, covering things like document updates, metadata and change handling.

---

## 🔑 Key Pointers to Remember

- **RAG is eight steps:** parse, chunk, embed, store, retrieve, rerank (optional), generate, evaluate.
- **Same embedding model for indexing and querying**, or the numbers cannot be compared.
- **Keep your original files.** A new model, chunk size or bug fix means re-indexing from the source.
- **One app-mode setting switches local and cloud;** the code stays the same.
- **Create expensive objects on first use and reuse them** (`lru_cache`). It caches the model object, not answers.
- **Handle both reply shapes** from a model: a plain string or a list of content blocks.
- **Compare similarity scores with each other, never with 0.** Unrelated text does not score zero.
- **Chunking:** too big is costly and blurry; small chunks with some overlap match precisely. Find the size by experiment.
- **Stable chunk IDs stop re-indexing from creating duplicates** and let you update individual chunks.
- **Indexing happens when you store; similarity search happens when you query.**
- **Start with similarity**, move to multi-query for vague questions and contextual for long, noisy chunks.
- **Test with your own questions and read the logs** before relying on evaluation metrics.
- **Read and run each file yourself.** Code you have only watched run is code you cannot explain.

---

## 💬 Live Q&A Highlights

| Question | Answer |
|---|---|
| What is a serverless vector DB, and how is it different? | Serverless vs. serverful is a general tech concept: a serverless service is hit when needed and charged on use (like Lambda), while serverful means a full server is running. It is a different idea from **vectorless** RAG. |
| What if you operate in multiple regions and must isolate data by policy? | Follow each region's rules separately, e.g. keep Indian data in an India location and US data in a US one, with whatever replication local requirements call for. |
| Do we need an index for RAG? | For vector RAG, yes. It is what makes search fast. |
| Can audio or video be used as input? | Yes. Audio can be converted to text first; otherwise the embedding model must support that data type. |
| If `gemini-embedding-001` is deprecated, does it affect the existing vector DB? | Mayank said it should be fine. Keep in mind the rule from this same class: queries must use the same model as the index, so moving to a new model means re-indexing. |
| Why `lru_cache` here? Is it storing answers? | No. It stores the model object so it is created once and reused. |
| Why a different vector DB locally and on the cloud? Will results differ? | Google's vector DB cannot run locally. Results may differ slightly, so the cloud version will be tested separately; little deviation is expected. |
| Is cosine similarity compulsory? | No. Euclidean distance and other measures also work. |
| Can the dimension be more than 768? | Yes, as long as the store supports it. |
| Can an interviewer ask about latency? | Expect to explain where the bottleneck is: find the exact step taking the most time. |
| Can different document types have different chunk sizes? | Yes. Chunks can vary in size as long as every embedding has the same dimension. |
| Do we need more than one embedding strategy? | No, one is enough. |
| If one chunk changes slightly, is it treated as a duplicate and overwritten? | Mayank said no: any difference in content gives a different ID. (See the note on chunk IDs in Part 4.) |
| What about tables and images in a PDF? | It depends on how you handle them. The current setup, a text splitter and text embeddings, does not take care of images. |
| Why not check for a duplicate file instead of chunking it again? | Stable chunk IDs are the better safeguard, because you cannot control what gets uploaded. |
| In multi-query, how are repeated chunks handled? | The rephrased questions can return the same chunks, so only the unique set is kept. |
| We send data to Gemini. What if it is sensitive? | Use a local LLM, or the tool your company has approved and provides access to, such as Copilot. |
| Will evaluation be used to measure how well the system works? | Not in this project; one project cannot cover everything. |
| Should we change the project before adding it to a CV? | Build it yourself once first, then add it. |

---

## ✅ Action Items After Class 28

- [ ] ☁️ Create a **GCP account** before the cloud sessions
- [ ] 📥 Pull the project code and run each step yourself: `llm.py`, `embeddings.py`, vector store, document store, ingestion, retrieval
- [ ] 🔑 Break the API key on purpose and confirm the error
- [ ] 🔢 Run the similarity demo, edit one sentence and watch the score change
- [ ] ✂️ Split a document with size 200 and overlap 40, and inspect the chunks
- [ ] 🆔 Ingest the same PDF twice, confirm the count does not grow, and check how the chunk ID is built
- [ ] 🔎 Run all **three retrieval strategies** and compare chunks, calls and timing from the logs
- [ ] 🧪 Answer the **five lab questions** and write up the document Q&A
- [ ] 🧩 Try the variants (MMR, hybrid, decomposition, follow-up rewriting, re-ranking) in a separate file
- [ ] 📚 Try the long-document challenge with a chunk size of about 200
- [ ] 📖 Revise the earlier RAG classes; project sessions build directly on them

---

*📝 Notes compiled from the Class 28 transcript (teaching portion, roughly the first 2 hours 57 minutes), "Building Meridian AI's RAG Backend," Agentic AI 3.0 Specialization, Krish Naik Academy.*
