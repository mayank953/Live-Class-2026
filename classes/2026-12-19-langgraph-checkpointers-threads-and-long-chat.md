# Class 44 · Sat 19 Dec 2026 · LangGraph checkpointers, threads and long chat history

> How a LangGraph run saves a snapshot of its state after every super-step, how threads keep runs apart, and how to edit, store and trim that saved state.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-19.vtt](../transcripts/2026-12-19.vtt) · **Recording:** 4 h 28 min

## The class at a glance

```mermaid
flowchart LR
  A["Compile graph with checkpointer"] --> B["Run with a thread ID"]
  B --> C["Snapshot saved after each super step"]
  C --> D["Resume, edit or replay a thread"]
  C --> E["Trim or summarize long history"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langgraph Checkpointer and Store | [Colab](https://colab.research.google.com/drive/1CAUzI9gmLYX-ilEfBRslSk4pPjdaMwYG) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) · [view on GitHub](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) |
| Colab notebook | Langgraph Store | [Colab](https://colab.research.google.com/drive/15ZrphkVBvLpAZs97tebtTvpVlpde4-UY) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-20-langgraph-store.ipynb) · [view on GitHub](../colab/2026-12-20-langgraph-store.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-20-langgraph-store.ipynb) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Colab | Langgraph Checkpointer and Store (Colab) (`2026-12-19-langgraph-checkpointer-and-store.ipynb`) | [open](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) |
| Notebook | Threads and checkpoints notebook (`3.1_threads_and_checkpoints.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.1_threads_and_checkpoints.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.1_threads_and_checkpoints.ipynb) |
| Slides | LangGraph Supersteps Visual Guide (PDF) (`LangGraph_Supersteps_Visual_Guide.pdf`) | [open](../modules/08-langgraph/slides/LangGraph_Supersteps_Visual_Guide.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/slides/LangGraph_Supersteps_Visual_Guide.pdf) |
| Slides | Module 3 Memory and Streaming slides (`Module-3-Memory-Streaming-Slides.pdf`) | [open](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/Module-3-Memory-Streaming-Slides.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/Module-3-Memory-Streaming-Slides.pdf) |
| Notebook | Short-term memory notebook (`3.2_short_term_memory.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.2_short_term_memory.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.2_short_term_memory.ipynb) |
| Docs | LangGraph persistence documentation | Official documentation |  |
| Transcript | `2026-12-19.vtt` | [open](../transcripts/2026-12-19.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-19.vtt) |

## What was taught

The class started Module 3 by explaining why a plain graph run is forgotten and how persistence fixes it, with a checkpointer for state within a thread and a store for facts across threads. A kitchen order graph showed one snapshot per super-step, followed by a parallel graph that resumed after a failure without re-running the node that had already finished. The thread ID was then covered in detail: separate threads for separate people, an error when no thread ID is given, the five ways to continue a thread, and the history of snapshots. Next came editing saved state with update_state and saving checkpoints to a SQLite file so they survive a restart. The last part showed why a long message history is a problem and how to trim, delete or summarize it, with a questions session on updating state mid-run, time travel and memory.

## Main ideas

- A normal LangGraph run keeps nothing after it ends, so persistence is needed to resume, recover from a failure or remember a conversation.
- A checkpointer saves a snapshot of the graph state after every super-step, grouped by thread ID; a store keeps facts across threads.
- The checkpointer saves only the state, and it does so automatically once the graph is compiled with it.
- If one node in a super-step fails, the nodes that already succeeded are not run again when you resume.
- A thread ID is required with a checkpointer; a new thread ID starts with empty state, and the same thread ID adds to the saved state through the reducers.
- Invoking with None and the same config resumes unfinished work, while a new input is applied to the saved state and starts from the entry point.
- update_state edits the saved state without running any node; the edit is saved as a new checkpoint.
- An in-memory saver is lost on restart; a SQLite or Postgres saver keeps checkpoints on disk.
- Long message history raises cost and can pass the context window; trim changes only what the model sees, delete removes messages from state, and summarize replaces old messages with one summary.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:26:37](../transcripts/2026-12-19.vtt#L568) | Why persistence | Introduces Module 3 and explains that a normal graph run is not saved, so resuming, recovering from a failure and remembering need persistence. |
| [00:31:22](../transcripts/2026-12-19.vtt#L728) | Checkpointer and store | Explains the checkpointer as short-term memory per thread and the store as long-term memory across threads, with the order-ticket analogy. |
| [00:40:47](../transcripts/2026-12-19.vtt#L1060) | Compiling with a checkpointer | Reads the persistence docs page: compile with a checkpointer, a store or both, and pass a thread ID when invoking. |
| [00:44:04](../transcripts/2026-12-19.vtt#L1156) | Kitchen graph in Colab | Opens the Colab notebook and builds the take order, cook, deliver graph that is used for most of the class. |
| [00:53:47](../transcripts/2026-12-19.vtt#L1484) | Without and with a checkpointer | Runs the graph with no checkpointer to show it starts from scratch each time, then compiles it with a memory saver. |
| [00:56:58](../transcripts/2026-12-19.vtt#L1624) | One snapshot per super-step | Reads the state history and walks through the five snapshots a three-node run produces. |
| [01:03:18](../transcripts/2026-12-19.vtt#L1852) | Common issues | Covers thread ID length, the in-memory saver being lost on restart, and checkpoints growing without limit. |
| [01:09:42](../transcripts/2026-12-19.vtt#L2032) | Why use checkpointers | Lists human-in-the-loop, memory, time travel and fault tolerance as the reasons to save checkpoints. |
| [01:12:50](../transcripts/2026-12-19.vtt#L2152) | Super-steps and joins | Walks through sequential, parallel and uneven graphs to show how many times each node runs, and when a join waits. |
| [01:26:41](../transcripts/2026-12-19.vtt#L2688) | Parallel nodes and resuming | Runs cook and pack drinks in parallel, fails one node, fixes the cause and resumes so only the failed node runs again. |
| [01:53:01](../transcripts/2026-12-19.vtt#L3268) | Threads and ways to continue | Explains the thread ID as the key for saved state and the options: new input, None to resume, Command resume, and replay. |
| [02:00:47](../transcripts/2026-12-19.vtt#L3548) | One folder per order | Runs two threads for two people, shows the reducer appending the log, the missing thread ID error and the checkpoint metadata. |
| [02:16:17](../transcripts/2026-12-19.vtt#L4276) | Editing the state | Uses update_state to correct a saved order and shows the edit saved as a new checkpoint, with a Claude Code example of changing a plan mid-run. |
| [02:24:07](../transcripts/2026-12-19.vtt#L4584) | Saving state to SQLite | Swaps the in-memory saver for a SQLite saver and reads the same state back through a new saver, then opens the database file. |
| [02:39:51](../transcripts/2026-12-19.vtt#L5148) | Long history is a problem | Shows a message history growing with token counts, then explains trim, delete and summarize and why summarize with delete works well. |
| [03:08:52](../transcripts/2026-12-19.vtt#L6188) | Summarizing on a threshold and update_state | Answers when to summarize (by length or tokens), how Claude compacts context, and why update_state does not run any node. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:40:47](../transcripts/2026-12-19.vtt#L1060) | LangGraph persistence documentation | Official documentation | Read on screen for compiling with a checkpointer, thread IDs, common issues and the ways to continue a thread. |
| [00:44:04](../transcripts/2026-12-19.vtt#L1156) | Langgraph Checkpointer and Store (Colab) | [`2026-12-19-langgraph-checkpointer-and-store.ipynb`](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) | Built live: the kitchen graph, snapshots per super-step, parallel nodes, threads, editing and saving state, and long history. |
| [00:55:26](../transcripts/2026-12-19.vtt#L1552) | Threads and checkpoints notebook | [`3.1_threads_and_checkpoints.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.1_threads_and_checkpoints.ipynb) | The repo notebook that matches the checkpointer, thread and update_state parts of the class; learners run it themselves. |
| [01:12:50](../transcripts/2026-12-19.vtt#L2152) | LangGraph Supersteps Visual Guide (PDF) | [`LangGraph_Supersteps_Visual_Guide.pdf`](../modules/08-langgraph/slides/LangGraph_Supersteps_Visual_Guide.pdf) | Visual guide to super-steps for sequential, parallel, uneven and join graphs; the same explanation was generated and read live in class. |
| [01:53:01](../transcripts/2026-12-19.vtt#L3268) | Module 3 Memory and Streaming slides | [`Module-3-Memory-Streaming-Slides.pdf`](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/Module-3-Memory-Streaming-Slides.pdf) | Slides on threads, checkpoints and the options for continuing a thread. |
| [02:19:26](../transcripts/2026-12-19.vtt#L4408) | Claude Code plan changed mid-run | Live demo in class | Showed a research plan being updated while it ran, as a real example of changing state mid-run. |
| [02:25:41](../transcripts/2026-12-19.vtt#L4640) | SQLite viewer | Tool used in class | Opened the saved orders database to show the checkpoints and writes tables. |
| [02:52:36](../transcripts/2026-12-19.vtt#L5632) | Short-term memory notebook | [`3.2_short_term_memory.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.2_short_term_memory.ipynb) | Repo notebook with the trim, delete and summarize examples; learners were asked to run the delete example themselves. |
| [02:54:20](../transcripts/2026-12-19.vtt#L5692) | LangGraph notebooks folder | [`LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks) | Shown as the place where all Module 3 notebooks and slides are stored. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:44:04](../transcripts/2026-12-19.vtt#L1156) | [Langgraph Checkpointer and Store](https://colab.research.google.com/drive/1CAUzI9gmLYX-ilEfBRslSk4pPjdaMwYG) | [`2026-12-19-langgraph-checkpointer-and-store.ipynb`](../colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-19-langgraph-checkpointer-and-store.ipynb) |  |
|  | [Langgraph Store](https://colab.research.google.com/drive/15ZrphkVBvLpAZs97tebtTvpVlpde4-UY) | [`2026-12-20-langgraph-store.ipynb`](../colab/2026-12-20-langgraph-store.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-20-langgraph-store.ipynb) |  |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:39:08](../transcripts/2026-12-19.vtt#L988) **Is the checkpointer the same as saving the conversation?** No. The checkpointer saves only the graph state, as a snapshot after every super-step. What is in the state, such as messages, is up to you.
- [01:04:48](../transcripts/2026-12-19.vtt#L1904) **Can a checkpointer resume a long task after a few days?** Yes, in principle, for example a human-in-the-loop wait. Saved checkpoints cost storage, so you need a limit on how long and how many you keep.
- [01:51:27](../transcripts/2026-12-19.vtt#L3200) **Is the thread ID generated automatically or do I pass it?** You pass it yourself in the config. It must be set by the developer, and you need the same value later to read or resume that thread.
- [02:03:54](../transcripts/2026-12-19.vtt#L3660) **What happens when you run again on the same thread with a new input?** The new input is merged into the saved state by the reducers. A key with a reducer, like the log, is appended; a key without one is replaced.
- [02:08:39](../transcripts/2026-12-19.vtt#L3888) **Why do we get an error when no thread ID is passed?** The graph was compiled with a checkpointer, and the checkpointer needs a thread ID to know where to save and read the snapshots.
- [02:09:57](../transcripts/2026-12-19.vtt#L3936) **Does the state change while a node is running?** No. A node reads the state it started with, and its update is applied when the node finishes. Time travel was left for the human-in-the-loop module.
- [02:31:59](../transcripts/2026-12-19.vtt#L4864) **Does update_state only make sense before a run has finished?** It works on the saved state at any time. It is useful for correcting a value or applying a change such as a modified order, and it edits the state without running any node.
- [02:56:04](../transcripts/2026-12-19.vtt#L5744) **What is the best way to control token cost for a long chat?** Summarize the old messages and delete them, keeping the last few. This saves tokens and keeps the main context. Explain it in interviews as a state-handling choice, not just delete or summarize.
- [03:08:52](../transcripts/2026-12-19.vtt#L6188) **Can summarizing happen at regular intervals instead of on every run?** Yes, with a separate loop on a timer, but checking the message count or token total before each call is simpler. Both can be combined.
- [03:16:00](../transcripts/2026-12-19.vtt#L6572) **After update_state to a calzone, why does the log not show took the order for it?** Because the graph was not invoked. update_state only edits the saved state. Running the graph later would carry on from that state.
- [03:33:07](../transcripts/2026-12-19.vtt#L7504) **How would you explain persistence in an interview?** Persistence means the graph state is stored, so a run can resume, rerun or recover after a failure. Checkpointers save state per thread and a store keeps facts across threads.
- [03:37:47](../transcripts/2026-12-19.vtt#L7728) **A 10-step task gets new instructions at step 8. How do you handle it?** Use an interrupt, update the saved state, such as the to-do list, with the new instructions, and let the run continue from there.
- [03:55:32](../transcripts/2026-12-19.vtt#L8656) **When should you use a sub-agent instead of trimming or summarizing?** When a task such as summarizing a repo can run on its own and return only a short result, so the main context is not filled with its messages.
- [04:15:38](../transcripts/2026-12-19.vtt#L9656) **How do persistence, short-term memory and long-term memory relate?** Persistence is saving, which is memory. Short-term memory is done with a checkpointer per thread. Long-term memory is done with a store, which is key-value data shared across threads.

## Assignments

- Run the Colab notebook and the Module 3 notebooks yourself, including the kitchen graph and the parallel graph with the failing node.
- Try the delete example from the short-term memory notebook and check what the checkpoint history shows after deleting messages.
- Read the Supersteps Visual Guide and the Module 3 slides before the next class.

## About the recording

- Teaching on the topic starts at about 00:26:37; the first part covers the new class pages.
- The break runs from about 01:39:24 to 01:51:27.
- Student questions begin at about 03:08:52, and longer open Q&A runs from about 03:33:07.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 43: LangGraph: Send, Command, Runtime Context, Workflow Patterns](../classes/2026-12-13-langgraph-send-command-runtime-context-workflow.md) · [All classes](../classes/README.md) · [Class 45: Long-term memory with the store, and streaming](../classes/2026-12-20-long-term-memory-with-the-store-and-streaming.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
