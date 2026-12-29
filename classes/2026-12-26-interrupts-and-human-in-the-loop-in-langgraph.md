# Class 46 · Sat 26 Dec 2026 · Interrupts and human in the loop in LangGraph

> How to pause a LangGraph run with interrupt, wait for an answer and resume it, then use that for human approval.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-26.vtt](../transcripts/2026-12-26.vtt) · **Recording:** 4 h 28 min

## The class at a glance

```mermaid
flowchart LR
  A["Graph runs a node"] --> B["Node calls interrupt"]
  B --> C["State saved by thread ID"]
  C --> D["Person or code answers"]
  D --> E["Resume with Command"]
  E --> F["Node runs again"]
  F --> G["Proceed or cancel"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Interrupts and HITL | [Colab](https://colab.research.google.com/drive/15iV8oq1ne7U-SZyXBh07Zf7L9A1A13XW) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-26-interrupts-and-hitl.ipynb) · [view on GitHub](../colab/2026-12-26-interrupts-and-hitl.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-26-interrupts-and-hitl.ipynb) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Memory desk project (`3.5_project_memory_desk.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.5_project_memory_desk.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.5_project_memory_desk.ipynb) |
| Slides | Module 4 slides: human in the loop and time travel (`Module-4-HITL-Time-Travel-Slides.pdf`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/Module-4-HITL-Time-Travel-Slides.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/Module-4-HITL-Time-Travel-Slides.pdf) |
| Notebook | 4.1 Interrupts (`4.1_interrupts.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.1_interrupts.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.1_interrupts.ipynb) |
| Notebook | Refund desk project (`4.5_project_refund_desk.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.5_project_refund_desk.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.5_project_refund_desk.ipynb) |
| Repo | Class GitHub repository | [github.com](https://github.com/mayank953/Live-Class-2026) |  |
| Docs | LangGraph interrupts documentation | Official documentation |  |
| Docs | LangGraph streaming documentation | Official documentation |  |
| Transcript | `2026-12-26.vtt` | [open](../transcripts/2026-12-26.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-26.vtt) |

## What was taught

The class introduced interrupt as the way to pause a graph, with the state saved by a checkpointer under a thread ID, and resumed it with Command. It showed the version v2 output and an order approval example, and explained why the interrupted node runs again from its first line on resume. It then covered common mistakes, typed answers with a response schema, and resuming several parallel interrupts at once by their IDs. It ended with a human in the loop approve or reject graph and an open question round.

## Main ideas

- An interrupt pauses the graph, saves its state and waits for as long as it takes; it is not only for asking a human.
- Interrupts need a checkpointer and a thread ID, and the resume call must use the same thread ID.
- The value passed in Command(resume=...) becomes the return value of the interrupt call.
- On resume the whole node runs again from its start, so keep run-once work out of the code before interrupt.
- A plain input on a paused thread starts a new run instead of resuming it.
- A response schema fixes the shape of the answer, and a wrong shape or type gives a validation error.
- When parallel nodes interrupt together, resume with a map from each interrupt ID to its answer.
- For human in the loop, a node can route with Command to a proceed or cancel node based on the answer.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:18:44](../transcripts/2026-12-26.vtt#L172) | Recap of the LangGraph module | Revised the topics covered so far, including control flow, Send, Command, checkpointers, memory, and state versus store. |
| [00:28:02](../transcripts/2026-12-26.vtt#L420) | What an interrupt is | Introduced interrupt as pausing a running graph to wait for input, using the official documentation and a graph diagram. |
| [00:36:49](../transcripts/2026-12-26.vtt#L620) | First interrupt in code | Built a one-node approval graph in Colab, with a checkpointer and thread ID, and read the pending interrupt from the state. |
| [00:56:10](../transcripts/2026-12-26.vtt#L1216) | Resume with Command | Resumed the paused graph with Command(resume=True), which becomes the return value of the interrupt call. |
| [01:02:12](../transcripts/2026-12-26.vtt#L1464) | The version v2 output | Ran the same flow with version v2, which returns an output object with value and interrupts. |
| [01:09:12](../transcripts/2026-12-26.vtt#L1696) | Order approval example | Built an order graph where a manager's answer routes to charging or to the end with Command. |
| [01:30:44](../transcripts/2026-12-26.vtt#L2416) | The node restarts on resume | Explained that the interrupted node runs again from its first line, so code before interrupt repeats. |
| [01:59:14](../transcripts/2026-12-26.vtt#L3076) | Two common mistakes | Showed that resume fails without a checkpointer, and that a plain input on a paused thread starts a new run. |
| [02:19:09](../transcripts/2026-12-26.vtt#L3704) | Response schema | Used a Pydantic model to define the shape of the answer an interrupt expects. |
| [02:34:08](../transcripts/2026-12-26.vtt#L4352) | Validation of the answer | Showed that a wrong value or shape is rejected with a validation error. |
| [02:40:09](../transcripts/2026-12-26.vtt#L4548) | Several interrupts at once | Ran two parallel nodes that both interrupt and listed the pending interrupts. |
| [02:46:39](../transcripts/2026-12-26.vtt#L4812) | Resume map | Matched each answer to its interrupt ID and resumed both nodes in one call. |
| [02:55:24](../transcripts/2026-12-26.vtt#L5104) | Human in the loop approval | Built a graph that asks for approval and routes to a proceed or cancel node. |
| [03:10:06](../transcripts/2026-12-26.vtt#L5680) | Preview of review and edit | Described the next pattern, where a person edits what the AI produced before it continues. |
| [03:16:27](../transcripts/2026-12-26.vtt#L5888) | Doubts on runs and checkpoints | Discussed multiple runs on one thread, checkpoint IDs, and handling duplicate runs in real applications. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:12:33](../transcripts/2026-12-26.vtt#L40) | Memory desk project | [`3.5_project_memory_desk.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.5_project_memory_desk.ipynb) | Set earlier as practice for memory and streaming, and asked about at the start. |
| [00:15:19](../transcripts/2026-12-26.vtt#L80) | Class GitHub repository | [github.com](https://github.com/mayank953/Live-Class-2026) | Pointed students to the module-wise class pages, transcripts and code. |
| [00:28:28](../transcripts/2026-12-26.vtt#L432) | Module 4 slides: human in the loop and time travel | [`Module-4-HITL-Time-Travel-Slides.pdf`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/Module-4-HITL-Time-Travel-Slides.pdf) | Used as the board and notes for interrupts and resuming. |
| [00:29:53](../transcripts/2026-12-26.vtt#L460) | LangGraph interrupts documentation | Official documentation | Read for how interrupts pause and resume, common patterns and the rules. |
| [00:36:49](../transcripts/2026-12-26.vtt#L620) | Interrupts and HITL | [colab.research.google.com](https://colab.research.google.com/drive/15iV8oq1ne7U-SZyXBh07Zf7L9A1A13XW) | Main notebook run in class for every interrupt example. |
| [00:36:49](../transcripts/2026-12-26.vtt#L620) | 4.1 Interrupts | [`4.1_interrupts.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.1_interrupts.ipynb) | Course notebook with the same sign-off, order approval and interrupt examples. |
| [01:06:32](../transcripts/2026-12-26.vtt#L1644) | LangGraph streaming documentation | Official documentation | Students were asked to revise the version v2 output format covered in the streaming class. |
| [03:02:40](../transcripts/2026-12-26.vtt#L5408) | Refund desk project | [`4.5_project_refund_desk.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.5_project_refund_desk.ipynb) | Shown as an example of a larger state for a refund flow with approval. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:36:49](../transcripts/2026-12-26.vtt#L620) | [Interrupts and HITL](https://colab.research.google.com/drive/15iV8oq1ne7U-SZyXBh07Zf7L9A1A13XW) | [`2026-12-26-interrupts-and-hitl.ipynb`](../colab/2026-12-26-interrupts-and-hitl.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-26-interrupts-and-hitl.ipynb) |  |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:24:08](../transcripts/2026-12-26.vtt#L324) **When should I use Command and when a conditional edge?** A conditional edge only chooses the next node. Use Command when one step must update state and also choose what runs next.
- [00:47:05](../transcripts/2026-12-26.vtt#L960) **Can the human answer be anything, or can it be limited to yes and no?** It can be any value, so limit it yourself, for example with a boolean type and a UI that offers only those choices.
- [00:48:33](../transcripts/2026-12-26.vtt#L996) **Is human in the loop done with middleware in LangGraph?** LangGraph has no need for it because you control the graph and can interrupt anywhere. LangChain's middleware is built on this.
- [01:00:59](../transcripts/2026-12-26.vtt#L1424) **How do I reject an approval?** Resume with False, and let the node route or log it as rejected.
- [01:06:55](../transcripts/2026-12-26.vtt#L1652) **Can a human in the loop wait have a timeout?** The interrupt itself waits indefinitely. Add your own timer or condition in the application that calls the graph.
- [01:16:45](../transcripts/2026-12-26.vtt#L1948) **Will the state survive if the host restarts?** Not with in-memory saving. Use a persistent checkpointer such as Postgres.
- [01:25:24](../transcripts/2026-12-26.vtt#L2248) **Can one interrupt ask for several values?** Yes. Send them together and handle the returned data in the node.
- [01:34:20](../transcripts/2026-12-26.vtt#L2536) **Do earlier nodes run again after an interrupt?** No. Only the node that called interrupt runs again, from its start.
- [02:46:59](../transcripts/2026-12-26.vtt#L4824) **How do you tell parallel interrupts apart?** By interrupt ID, which is always unique even when names or values match.
- [03:16:27](../transcripts/2026-12-26.vtt#L5888) **What if several runs happen on the same thread?** Each has its own checkpoint ID, so you can target one. For interrupts it is simpler to use a separate thread ID.
- [03:46:09](../transcripts/2026-12-26.vtt#L7188) **What does JSON serializable mean?** A value that can be converted to JSON and back into an object.

## Assignments

- Revise interrupts, resume, response schemas and multiple interrupts with the class notebook before the next class.

## About the recording

- Teaching starts at about 00:18:29 with a recap; interrupts begin at about 00:28:02.
- Break from about 01:41:16 to 01:51:46.
- Open Q&A begins at about 03:13:48.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 45: Long-term memory with the store, and streaming](../classes/2026-12-20-long-term-memory-with-the-store-and-streaming.md) · [All classes](../classes/README.md) · [Class 47: Human-in-the-loop patterns and time travel](../classes/2026-12-27-human-in-the-loop-patterns-and-time-travel.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
