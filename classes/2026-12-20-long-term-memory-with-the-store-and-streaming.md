# Class 45 · Sun 20 Dec 2026 · Long-term memory with the store, and streaming

> The store for long-term memory, semantic search over memories, and the LangGraph stream modes for live progress.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-20.vtt](../transcripts/2026-12-20.vtt) · **Recording:** 3 h 22 min

## The class at a glance

```mermaid
flowchart LR
  A["User message"] --> B["Graph with checkpointer"]
  B --> C["Node reads store"]
  C --> D["Store search by meaning"]
  D --> E["Reply"]
  E --> F["Stream modes to user"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langgraph Store | [Colab](https://colab.research.google.com/drive/15ZrphkVBvLpAZs97tebtTvpVlpde4-UY) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-20-langgraph-store.ipynb) · [view on GitHub](../colab/2026-12-20-langgraph-store.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-20-langgraph-store.ipynb) |
| Colab notebook | Langgraph Checkpointer and Store | [Colab](https://colab.research.google.com/drive/1CAUzI9gmLYX-ilEfBRslSk4pPjdaMwYG) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) · [view on GitHub](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Doc | Interview questions shared by a student (`interview-questions-genai-and-langgraph.md`) | [open](../docs/interview-questions-genai-and-langgraph.md) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/docs/interview-questions-genai-and-langgraph.md) |
| Colab | Langgraph Checkpointer and Store (19 Dec Colab) (`2026-12-19-langgraph-checkpointer-and-store.ipynb`) | [open](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) |
| Colab | Langgraph Store (20 Dec Colab) (`2026-12-20-langgraph-store.ipynb`) | [open](../colab/2026-12-20-langgraph-store.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-20-langgraph-store.ipynb) |
| Slides | Module 3 memory and streaming slides (`Module-3-Memory-Streaming-Slides.pdf`) | [open](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/Module-3-Memory-Streaming-Slides.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/Module-3-Memory-Streaming-Slides.pdf) |
| Docs | LangGraph memory and store documentation | Official documentation |  |
| Docs | LangGraph streaming documentation | Official documentation |  |
| Transcript | `2026-12-20.vtt` | [open](../transcripts/2026-12-20.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-20.vtt) |

## What was taught

The class opened with a recap of checkpointers and a comparison of short-term memory (state and a checkpointer, tied to a thread) with long-term memory (a store, shared across threads). The instructor showed what a chat assistant keeps as memories, then built an in-memory store in a Colab notebook with namespaces, keys, put, get and search, and added semantic search with an embedding model. A small graph used the checkpointer and the store together, and the class discussed when to save memories and what belongs in each. After the break, streaming was taught: why to show progress, the updates, values, custom and messages stream modes, the V2 output format, LLM token streaming and filtering by tag or node. The class ended with a customer-bot mini project that combines checkpointer, store and streaming, and an open question round.

## Main ideas

- A checkpointer saves graph state for one thread, while a store keeps key-value memories that any thread can read.
- Short-term memory is the messages and state of one chat; long-term memory is what should survive across chats, such as user preferences.
- A store item has a namespace tuple, a key and a value dictionary, and you read it with get or search.
- Semantic search needs an embedding model set on the store and a choice of which fields to embed, so you can ask for memories by meaning.
- Production apps use both: the checkpointer for chat state and the store for facts about the user; developers decide what goes where.
- Streaming is more than LLM tokens: updates shows what each node changed, values shows the full state, custom lets a node send its own progress.
- Use version v2 of streaming so every chunk has the same shape, and use the messages mode for LLM tokens.
- Filter streamed tokens by tag or by the node name in the metadata so internal model calls are never shown to the user.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:03:07](../transcripts/2026-12-20.vtt#L129) | Recap and plan | Recapped the checkpointer work and gave the road ahead: streaming, human in the loop, subgraphs, then RAG and other frameworks. |
| [00:09:19](../transcripts/2026-12-20.vtt#L344) | Short-term vs long-term memory | Short-term memory is state plus a checkpointer and a thread ID; long-term memory persists across conversations. |
| [00:13:59](../transcripts/2026-12-20.vtt#L509) | Questions on checkpointers and databases | Answered questions on context limits, choosing Postgres or MongoDB, one checkpointer per graph and when SQLite is enough. |
| [00:23:30](../transcripts/2026-12-20.vtt#L889) | The store: namespaces, keys, put and get | Explained that a store holds key-value data for any thread, and walked through namespaces as tuples, put, get and search. |
| [00:37:03](../transcripts/2026-12-20.vtt#L1454) | Notebook demo of the store | Built an in-memory store in the Colab, put several items, read them back, and counted items and namespaces under one user prefix. |
| [00:59:49](../transcripts/2026-12-20.vtt#L2579) | Embeddings on the store | Configured the store with an embedding model and fields, searched with a natural-language query, and named Mem0 and PGVector. |
| [01:02:52](../transcripts/2026-12-20.vtt#L2744) | Checkpointer and store in one graph | Walked through a graph that saves a fact when text starts with remember and otherwise reads the store, compiled with both. |
| [01:12:08](../transcripts/2026-12-20.vtt#L3204) | What to remember and when | Covered semantic, episodic and procedural memory, and saving in the hot path or in the background. |
| [01:43:35](../transcripts/2026-12-20.vtt#L4269) | Why stream | Used a research assistant's visible progress to show why apps should surface state changes. |
| [01:56:14](../transcripts/2026-12-20.vtt#L4864) | Stream and astream, and the v2 format | Explained stream and astream, the stream modes list, and why v2 gives one chunk shape. |
| [02:03:53](../transcripts/2026-12-20.vtt#L5224) | Updates and values modes | Compared updates, which shows what changed per node, with values, which shows the full state for debugging. |
| [02:06:55](../transcripts/2026-12-20.vtt#L5374) | Custom mode and stream writer | Used a stream writer to send progress such as percent done, and combined updates with custom. |
| [02:19:41](../transcripts/2026-12-20.vtt#L5974) | LLM token streaming | Streamed model tokens with the messages mode and showed that tokens appear even when a node calls invoke. |
| [02:27:30](../transcripts/2026-12-20.vtt#L6349) | Tags, node filter and metadata | Filtered tokens by tag, used a no-stream tag, and printed chunk metadata to filter by node name. |
| [02:44:49](../transcripts/2026-12-20.vtt#L7174) | Mini project: customer bot with memory | Walked through a bot that combines tools, streaming, a checkpointer and a per-customer store, and its common errors. |
| [02:49:27](../transcripts/2026-12-20.vtt#L7369) | Summary and what is next | Summarized memory and streaming and previewed human in the loop, time travel and subgraphs. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:05:03](../transcripts/2026-12-20.vtt#L189) | Interview questions shared by a student | [`interview-questions-genai-and-langgraph.md`](../docs/interview-questions-genai-and-langgraph.md) | Skills-round and final-round questions from a real interview, discussed at the start of class. |
| [00:06:29](../transcripts/2026-12-20.vtt#L234) | Langgraph Checkpointer and Store (19 Dec Colab) | [`2026-12-19-langgraph-checkpointer-and-store.ipynb`](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | Revisited at the start as the notebook for checkpointers; students were pointed to it. |
| [00:31:04](../transcripts/2026-12-20.vtt#L1229) | Langgraph Store (20 Dec Colab) | [`2026-12-20-langgraph-store.ipynb`](../colab/2026-12-20-langgraph-store.ipynb) | Notebook built in class for the store, semantic search and the stream modes. |
| [00:21:57](../transcripts/2026-12-20.vtt#L859) | Module 3 memory and streaming slides | [`Module-3-Memory-Streaming-Slides.pdf`](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/Module-3-Memory-Streaming-Slides.pdf) | Slide link shared for the memory and streaming topics. |
| [00:18:41](../transcripts/2026-12-20.vtt#L679) | Memories view in a chat assistant | Shown on screen in class | Showed stored memories grouped by topic as a real example of namespaces. |
| [00:59:49](../transcripts/2026-12-20.vtt#L2579) | LangGraph memory and store documentation | Official documentation | Read for embeddings config, search by query and custom stores. |
| [01:46:38](../transcripts/2026-12-20.vtt#L4439) | LangGraph streaming documentation | Official documentation | Used for stream modes, v2 format, token streaming, tags and custom data. |
| [01:43:35](../transcripts/2026-12-20.vtt#L4269) | Research progress view in a chat assistant | Shown on screen in class | Used as an example of streaming progress that is not LLM text. |
| [02:44:49](../transcripts/2026-12-20.vtt#L7174) | Customer bot with memory, checkpoint and streaming | Shown on screen in class | Mini project that combines tools, summarizing, a store per customer and streamed progress. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:31:04](../transcripts/2026-12-20.vtt#L1229) | [Langgraph Store](https://colab.research.google.com/drive/15ZrphkVBvLpAZs97tebtTvpVlpde4-UY) | [`2026-12-20-langgraph-store.ipynb`](../colab/2026-12-20-langgraph-store.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-20-langgraph-store.ipynb) |  |
| [00:06:29](../transcripts/2026-12-20.vtt#L234) | [Langgraph Checkpointer and Store](https://colab.research.google.com/drive/1CAUzI9gmLYX-ilEfBRslSk4pPjdaMwYG) | [`2026-12-19-langgraph-checkpointer-and-store.ipynb`](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | Continued from 19 Dec. |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:13:59](../transcripts/2026-12-20.vtt#L509) **Does short-term memory have a context window limit?** No. The model has the limit, not the memory. Trim, delete or summarize messages to stay inside it.
- [00:15:34](../transcripts/2026-12-20.vtt#L559) **Can a graph use more than one checkpointer?** No, it takes a single checkpointer. You can write a custom one if you need a different behaviour.
- [00:17:05](../transcripts/2026-12-20.vtt#L619) **What goes in a store and what goes in the checkpointer?** The checkpointer holds the chat's state, mainly messages. The store holds facts and preferences that should outlive a chat.
- [00:34:51](../transcripts/2026-12-20.vtt#L1359) **Does a memory have to be a tuple or one fixed format?** Only the namespace is a tuple. The value is a dictionary and its content is up to you.
- [00:48:53](../transcripts/2026-12-20.vtt#L2069) **What is a good way to choose keys?** Any unique identifier, such as a UUID. Use the user ID as the first namespace part and a category as the second.
- [01:04:26](../transcripts/2026-12-20.vtt#L2844) **Can I turn on semantic search for a store that already has data?** Not after the store is created. Make a new store with the embedding config and run the memories through it again.
- [01:04:26](../transcripts/2026-12-20.vtt#L2844) **Why use both a checkpointer and a store?** One handles short-term chat state and the other long-term memory. Developers decide which data belongs in each.
- [01:09:05](../transcripts/2026-12-20.vtt#L3089) **Where do I keep metadata for stored memories?** Put it in the value dictionary, or use the metadata features of the database, and filter on it in your own logic.
- [01:10:36](../transcripts/2026-12-20.vtt#L3154) **Does the model decide which store to use?** In the demo no model was involved; a simple if on the word remember chose to save. A model with a memory tool can make that decision.
- [02:11:40](../transcripts/2026-12-20.vtt#L5574) **Is compacting a chat a kind of memory?** No. It is summarizing messages. Memory types such as episodic and procedural apply to the store.
- [02:14:54](../transcripts/2026-12-20.vtt#L5754) **What does custom mode do?** It lets a node send its own data to the stream through the writer, such as percent done or a message to the user.
- [02:59:09](../transcripts/2026-12-20.vtt#L7869) **Why not keep everything in the store and skip the checkpointer?** A user may have hundreds of chats. Chat state per thread is easier to manage and delete in the checkpointer.
- [03:04:32](../transcripts/2026-12-20.vtt#L8179) **What is the difference between the messages and updates stream modes?** Messages streams LLM tokens. Updates streams what each node changed in the state.
- [03:07:13](../transcripts/2026-12-20.vtt#L8404) **Should the full message history be saved in long-term memory?** No. Messages stay with the thread and can be summarized; the store keeps preferences and facts.

## Assignments

- Try the customer-bot mini project: add memory, checkpointer, store and streaming to your own bot.
- Read the shared streaming notebook and run the stream-mode examples.
- Build a custom store as practice, with help from an AI assistant if you like.
- Read the human in the loop notebook before the next class.

## About the recording

- Teaching starts at about 00:07:48 after a short recap.
- Break from about 01:24:34 to 01:34:25.
- Open Q&A begins at about 02:52:38.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 44: LangGraph checkpointers, threads and long chat history](../classes/2026-12-19-langgraph-checkpointers-threads-and-long-chat.md) · [All classes](../classes/README.md) · [Class 46: Interrupts and human in the loop in LangGraph](../classes/2026-12-26-interrupts-and-human-in-the-loop-in-langgraph.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
