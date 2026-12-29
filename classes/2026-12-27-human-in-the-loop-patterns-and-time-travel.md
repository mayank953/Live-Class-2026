# Class 47 · Sun 27 Dec 2026 · Human-in-the-loop patterns and time travel

> Human-in-the-loop patterns, the rules of interrupts, and replaying or forking a graph from a saved checkpoint.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-27.vtt](../transcripts/2026-12-27.vtt) · **Recording:** 4 h 26 min

## The class at a glance

```mermaid
flowchart LR
  A["Node calls interrupt"] --> B["Human approves or edits"]
  B --> C["Resume and rerun node"]
  C --> D["Checkpoints in history"]
  D --> E["Replay same state"]
  D --> F["Fork changed state"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Interrupts and HITL | [Colab](https://colab.research.google.com/drive/15iV8oq1ne7U-SZyXBh07Zf7L9A1A13XW) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-26-interrupts-and-hitl.ipynb) · [view on GitHub](../colab/2026-12-26-interrupts-and-hitl.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-26-interrupts-and-hitl.ipynb) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Colab | Interrupts and HITL (`2026-12-26-interrupts-and-hitl.ipynb`) | [open](../colab/2026-12-26-interrupts-and-hitl.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-26-interrupts-and-hitl.ipynb) |
| Slides | Module 4 slides: human-in-the-loop and time travel (`Module-4-HITL-Time-Travel-Slides.pdf`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/Module-4-HITL-Time-Travel-Slides.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/Module-4-HITL-Time-Travel-Slides.pdf) |
| Notebook | 4.2 Human-in-the-loop patterns and the rules of interrupts (`4.2_hitl_patterns.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.2_hitl_patterns.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.2_hitl_patterns.ipynb) |
| Notebook | 4.1 Interrupts: pause and resume (`4.1_interrupts.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.1_interrupts.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.1_interrupts.ipynb) |
| Notebook | 4.3 Time travel: replay and fork (`4.3_time_travel.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.3_time_travel.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.3_time_travel.ipynb) |
| Notebook | 3.2 Short-term memory (`3.2_short_term_memory.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.2_short_term_memory.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.2_short_term_memory.ipynb) |
| Docs | LangGraph interrupts documentation | Official documentation |  |
| Docs | LangGraph time travel documentation | Official documentation |  |
| Repo | Course GitHub repository and class pages | [github.com](https://github.com/mayank953/Live-Class-2026) |  |
| Transcript | `2026-12-27.vtt` | [open](../transcripts/2026-12-27.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-27.vtt) |

## What was taught

The class recapped interrupts and then continued the human-in-the-loop patterns: review and edit, an interrupt inside a tool, and validating an answer in a loop with a conditional edge. It then explained the rules of interrupts, including why a bare try/except breaks the pause and why work done before an interrupt must be idempotent. After the break, time travel was taught with checkpoints and state history: finding a checkpoint, replaying from it, forking with a changed state, and doing both on a graph that has an interrupt. It ended with open questions on parent checkpoints, snapshot storage and passing None on resume.

## Main ideas

- Four common human-in-the-loop patterns are approve or reject, review and edit, an interrupt inside a tool, and validating the answer.
- A resumed node runs again from its first line, so any side effect before an interrupt must be idempotent or moved after it or into another node.
- An interrupt pauses the graph by raising a special exception, so a bare try/except around it stops the pause from working.
- Keep interrupt calls in the same order inside a node, send only simple serializable values, and use a conditional edge instead of a loop to ask again.
- Every step saves a state snapshot with its own checkpoint ID, and the state history lets you pick the exact point you want to return to.
- Replay runs again from a saved checkpoint with the same state, while fork changes the state first and creates a new branch in the same thread.
- Nodes before the chosen checkpoint are not run again, but later nodes are, including model calls, API calls and interrupts, so results can differ.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:06:46](../transcripts/2026-12-27.vtt#L44) | Recap of interrupts | Recapped pausing a graph, resuming with Command, typed answers, several interrupts and why the whole node runs again. |
| [00:14:43](../transcripts/2026-12-27.vtt#L288) | Review and edit | Built a node that sends generated text to a person and replaces it in state with the edited version. |
| [00:19:41](../transcripts/2026-12-27.vtt#L420) | Interrupts in real assistants | Compared interrupts with the clarifying questions that chat assistants ask before starting a task. |
| [00:27:45](../transcripts/2026-12-27.vtt#L672) | Interrupt inside a tool | Wrote a send-email tool that pauses for approval and lets the reviewer change the subject or body. |
| [00:35:32](../transcripts/2026-12-27.vtt#L960) | The same approval in a mail connector | Showed tool permissions on an assistant's mail connector, where an approval prompt works like an interrupt. |
| [00:47:37](../transcripts/2026-12-27.vtt#L1412) | Validate the answer | Used a conditional edge to ask for an age again until the answer is a positive integer. |
| [01:09:52](../transcripts/2026-12-27.vtt#L2292) | Rules of interrupts | Showed that an interrupt raises an exception, so catching every exception stops the graph from pausing. |
| [01:25:25](../transcripts/2026-12-27.vtt#L2940) | Order and payload rules | Explained index-based matching of resume values, asking again with edges, and keeping payloads simple. |
| [01:46:43](../transcripts/2026-12-27.vtt#L3420) | Side effects and idempotency | Compared insert with upsert, placed side effects after the interrupt and covered approvals held in an external system. |
| [02:07:20](../transcripts/2026-12-27.vtt#L4112) | Time travel | Introduced replay and fork as going back to a checkpoint, with Git commits and chat branching as comparisons. |
| [02:24:03](../transcripts/2026-12-27.vtt#L4712) | Build the order graph and read history | Built a take order, cook and deliver graph, listed its state history and picked the checkpoint just before cook. |
| [02:40:11](../transcripts/2026-12-27.vtt#L5364) | Replay | Invoked the graph with None and the old checkpoint config, so only the later steps ran again. |
| [02:47:53](../transcripts/2026-12-27.vtt#L5640) | Fork | Changed the dish with update_state on the old checkpoint and ran the new branch in the same thread. |
| [03:01:57](../transcripts/2026-12-27.vtt#L6112) | Time travel with interrupts | Replayed and forked a graph with a question node and saw that the interrupt asks again. |
| [03:18:52](../transcripts/2026-12-27.vtt#L6784) | Snapshots and parent config | Discussed how each snapshot points to its parent, which shows how branches in one thread connect. |
| [04:01:53](../transcripts/2026-12-27.vtt#L8912) | Why invoke with None | Explained that the saved checkpoint already holds the state, so changes are made with update_state rather than passed again. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:07:41](../transcripts/2026-12-27.vtt#L72) | Interrupts and HITL | [`2026-12-26-interrupts-and-hitl.ipynb`](../colab/2026-12-26-interrupts-and-hitl.ipynb) | The notebook from the previous class, continued through the patterns, the interrupt rules and time travel. |
| [00:08:15](../transcripts/2026-12-27.vtt#L100) | Module 4 slides: human-in-the-loop and time travel | [`Module-4-HITL-Time-Travel-Slides.pdf`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/Module-4-HITL-Time-Travel-Slides.pdf) | Shown for the recap of interrupts and for the four rules summary. |
| [01:03:47](../transcripts/2026-12-27.vtt#L2088) | 4.2 Human-in-the-loop patterns and the rules of interrupts | [`4.2_hitl_patterns.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.2_hitl_patterns.ipynb) | Repo notebook for revising the patterns and rules; students were told to use the repo notebooks for revision. |
| [01:58:59](../transcripts/2026-12-27.vtt#L3832) | 4.1 Interrupts: pause and resume | [`4.1_interrupts.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.1_interrupts.ipynb) | Repo notebook on interrupts, for revision alongside the live Colab. |
| [02:07:20](../transcripts/2026-12-27.vtt#L4112) | 4.3 Time travel: replay and fork | [`4.3_time_travel.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/04-hitl-time-travel/4.3_time_travel.ipynb) | Repo notebook on the time travel topics taught in this class. |
| [00:35:32](../transcripts/2026-12-27.vtt#L960) | Mail connector permissions in a chat assistant | Shown on screen in class | Shown with draft creation set to ask for approval, as a real example of a tool interrupt. |
| [01:25:25](../transcripts/2026-12-27.vtt#L2940) | LangGraph interrupts documentation | Official documentation | Walked through for the rules on ordering, payloads and side effects. |
| [02:10:45](../transcripts/2026-12-27.vtt#L4240) | LangGraph time travel documentation | Official documentation | Used to introduce replay and fork and what runs again. |
| [02:23:44](../transcripts/2026-12-27.vtt#L4688) | Retry and branch in a chat assistant | Shown on screen in class | Showed retrying a reply and branching into a new chat as a form of time travel. |
| [04:14:12](../transcripts/2026-12-27.vtt#L9472) | 3.2 Short-term memory | [`3.2_short_term_memory.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/03-memory-streaming/3.2_short_term_memory.ipynb) | Shown as an example of how the repo notebooks explain a topic with diagrams for revision. |
| [04:14:38](../transcripts/2026-12-27.vtt#L9496) | Course GitHub repository and class pages | [github.com](https://github.com/mayank953/Live-Class-2026) | Students were advised to read the class page and its resources before watching a recording. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:07:41](../transcripts/2026-12-27.vtt#L72) | [Interrupts and HITL](https://colab.research.google.com/drive/15iV8oq1ne7U-SZyXBh07Zf7L9A1A13XW) | [`2026-12-26-interrupts-and-hitl.ipynb`](../colab/2026-12-26-interrupts-and-hitl.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-26-interrupts-and-hitl.ipynb) | Continued from 26 Dec. |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:23:13](../transcripts/2026-12-27.vtt#L520) **Was human-in-the-loop not already covered with LangChain?** LangChain gives a ready-made human-in-the-loop feature. Here you use interrupt directly, which shows how it works and gives more control.
- [00:40:44](../transcripts/2026-12-27.vtt#L1172) **Does a tool interrupt work if the tool comes from someone else, such as an MCP server?** Yes. What matters is where the tool is executed, not who wrote it, so approval can happen at execution time.
- [00:44:18](../transcripts/2026-12-27.vtt#L1288) **Why is the content of the AI message empty in the tool example?** When a model only wants to call a tool, the message carries the tool call and usually has no text content.
- [00:54:45](../transcripts/2026-12-27.vtt#L1744) **Should interrupts be async?** It depends on the task. If the graph cannot continue without the answer, async adds little; in work that can carry on meanwhile it can help.
- [01:22:10](../transcripts/2026-12-27.vtt#L2804) **What does the checkpointer do in all of this?** It saves the state so a resume can continue from it. Without a checkpointer you cannot resume.
- [01:32:33](../transcripts/2026-12-27.vtt#L3180) **How do you handle an interrupt that is only sometimes needed?** Put the interrupt in its own node and use a condition to route to it.
- [02:16:23](../transcripts/2026-12-27.vtt#L4408) **Is time travel the same as idempotency?** No. Idempotency means repeating an operation leaves the same result. A replayed graph runs the nodes again and model or API calls may answer differently.
- [03:15:10](../transcripts/2026-12-27.vtt#L6608) **Does the checkpoint ID change when you replay?** The thread ID stays the same, and every step that runs again gets a new checkpoint ID.
- [03:40:59](../transcripts/2026-12-27.vtt#L7852) **Is ReAct a separate workflow pattern?** ReAct is reasoning and acting in a loop, which is essentially what a tool-using agent does.
- [03:43:39](../transcripts/2026-12-27.vtt#L7976) **Will many state snapshots use up model tokens, and should they be summarized?** No. Snapshots are database records and are not sent to the model, so there is usually no need to summarize them.
- [03:58:41](../transcripts/2026-12-27.vtt#L8740) **How long should snapshots be kept?** It is a company retention decision. They are ordinary database data and are useful for history and analysis.
- [04:01:33](../transcripts/2026-12-27.vtt#L8908) **Why pass None when resuming from a checkpoint?** The checkpoint config already points to the saved state. To change it, use update_state first and then invoke with None.
- [04:05:53](../transcripts/2026-12-27.vtt#L9104) **If you update a state value to the same value it already had, does LangGraph skip it?** No. LangGraph does not compare old and new values; the update still creates a new checkpoint.

## Assignments

- Revise interrupts and time travel with the Colab and the repo notebooks before the next class.
- Create an AWS account ahead of the next project.

## About the recording

- Teaching starts at about 00:06:46.
- Break from about 01:35:04 to 01:42:15.
- Open Q&A begins at about 03:16:45.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 46: Interrupts and human in the loop in LangGraph](../classes/2026-12-26-interrupts-and-human-in-the-loop-in-langgraph.md) · [All classes](../classes/README.md)

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
