# Class 42 · Sat 12 Dec 2026 · LangGraph control flow: super-steps, reducers, joins

> A slow, code-first walk through how LangGraph runs parallel branches, why same-key writes need a reducer, and how three join styles change how often a node runs.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-12-12.vtt](../transcripts/2026-12-12.vtt) · **Recording:** 3 h 55 min · **Full notes:** [2026-12-12-langgraph-control-flow.md](../notes/2026-12-12-langgraph-control-flow.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Langgraph (state and nodes) | [Colab](https://colab.research.google.com/drive/1UKFHf-RubXHwh62SvgNO7PsWD38ivITi) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-06-langgraph-state-and-nodes.ipynb) · [view on GitHub](../colab/2026-12-06-langgraph-state-and-nodes.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-06-langgraph-state-and-nodes.ipynb) |
| Colab notebook | Langgraph - Control Flow | [Colab](https://colab.research.google.com/drive/1JHlyP7yUPXpBouRWbcrGKQ7WiwgHRVQQ) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-12-langgraph-control-flow.ipynb) · [view on GitHub](../colab/2026-12-12-langgraph-control-flow.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-12-12-langgraph-control-flow.ipynb) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Slides | Module 2 control flow slide PDF (`Module-2-Control-Flow-Slides.pdf`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/Module-2-Control-Flow-Slides.pdf) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/Module-2-Control-Flow-Slides.pdf) |
| Notebook | Control flow notebook (`2.1_parallel_branches.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.1_parallel_branches.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.1_parallel_branches.ipynb) |
| Transcript | `2026-12-12.vtt` | [open](../transcripts/2026-12-12.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-12-12.vtt) |
| Notes | `2026-12-12-langgraph-control-flow.md` | [open](../notes/2026-12-12-langgraph-control-flow.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-12-12-langgraph-control-flow.md) |

## What was taught

The class started the control flow part of LangGraph with a quick refresher of a sequential graph, then explained super-steps using the Graph API docs. In a live Colab notebook the instructor built an A, B, C, D graph and showed that parallel nodes see the same state and that a slow node holds up the whole round. He then showed that two parallel writes to one key raise an InvalidUpdateError unless the key has a reducer, and that separate keys also avoid it. Next he compared three ways to join uneven branches (separate edges, one list edge, and defer=True), then covered conditional edges that return one node or several, and mentioned max_concurrency from the docs. Send and Command were only previewed for the next class. About 1 hour 10 minutes of the recording is open doubts and career talk.

## Main ideas

- LangGraph runs a graph in super-steps: nodes that run in parallel share one step, and their writes are applied only when the step ends.
- Nodes in the same super-step see the same input state and never each other's output.
- Do not carry over expectations from DSA graph traversal; run the code and adapt your thinking to how LangGraph behaves.
- Two parallel nodes writing the same state key raise InvalidUpdateError unless the key has a reducer such as operator.add; writing to separate keys also works.
- A super-step is all or nothing: if one branch fails, none of its updates are applied.
- With uneven branches, separate edges into a join node run it once per round that reaches it (D ran twice), a single list edge runs it once, and defer=True on the node also runs it once.
- A list edge is one edge from many nodes, not shorthand for separate edges; defer makes the node itself wait while the branches stay separate.
- A conditional edge can return a single node name or a list of names, which then run in parallel in one super-step.
- max_concurrency limits how many nodes run at once and is passed in the top-level config, not under configurable.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:03:57](../transcripts/2026-12-12.vtt#L114) | Cross Exam project check-in | Asks who tried the Cross Exam project, shares the slide PDFs and explains why he rates the project highly. |
| [00:08:33](../transcripts/2026-12-12.vtt#L259) | Control flow slides and sequence refresher | Plays the control flow slide deck, then recaps a simple three-step sequential graph with no reducer. |
| [00:14:58](../transcripts/2026-12-12.vtt#L499) | Six slide PDFs shared | Shows that six module PDFs are in the repo, explains they are not interactive and that he is working on hosting the interactive version. |
| [00:18:01](../transcripts/2026-12-12.vtt#L629) | Super-steps explained | Reads the super-step rules, then opens the Graph API docs section on message passing in the Pregel style. |
| [00:24:12](../transcripts/2026-12-12.vtt#L939) | Live A, B, C, D graph in Colab | Walks through the aggregate example, then builds and runs the same graph in a fresh Colab notebook. |
| [00:32:50](../transcripts/2026-12-12.vtt#L1274) | Sleep experiments on B | Adds time.sleep to node B and shows B and C still get the same state and D still waits for both. |
| [00:44:05](../transcripts/2026-12-12.vtt#L1879) | Adding node E and node-order tests | Adds node E after C, then reorders nodes and edges and renames nodes; says he will check what decides write order. |
| [00:53:21](../transcripts/2026-12-12.vtt#L2334) | Parallel writes without a reducer | Builds lookup_order and lookup_rider writing the same key and shows the InvalidUpdateError. |
| [00:59:34](../transcripts/2026-12-12.vtt#L2594) | Fix with reducer or separate keys | Adds Annotated operator.add, explains that a super-step is all or nothing, then fixes it with a second key. |
| [01:15:28](../transcripts/2026-12-12.vtt#L3369) | Uneven branches and defer in the docs | Reads the control flow docs on deferred nodes and adds B2 on the B branch. |
| [01:43:23](../transcripts/2026-12-12.vtt#L4154) | Join code with separate, list and defer | Pastes the build(join) function from the notebooks and runs all three join types. |
| [01:54:11](../transcripts/2026-12-12.vtt#L4714) | Why separate edges run D twice | Draws the state at each super-step to show B2 and the first D see A, B, C, and the second D sees B2 as well. |
| [02:05:11](../transcripts/2026-12-12.vtt#L5339) | List edge vs defer, and when to use each | Explains the conference-call analogy, the burger, dosa and biryani example, and that defer=True is what is mostly used. |
| [02:31:21](../transcripts/2026-12-12.vtt#L6829) | Conditional edges to one or several nodes | Builds a route function returning B or C, then a version returning a list of nodes (CD or BC) that run in parallel. |
| [02:43:49](../transcripts/2026-12-12.vtt#L7499) | max_concurrency and what comes next | Reads the docs for max_concurrency as top-level config, then previews Send, Command and memory and checkpointers. |
| [02:48:29](../transcripts/2026-12-12.vtt#L7729) | Open doubts session | Students ask about certification, defer vs queued nodes, reversing list edge order, conditional edges returning many nodes, AWS, model choice and the system design course. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:08:33](../transcripts/2026-12-12.vtt#L259) | Control flow interactive slide deck | not in the repo | Played on screen (branches, send, command, sequence); the hosted interactive version is not available yet and no link is given. |
| [00:14:58](../transcripts/2026-12-12.vtt#L499) | Module 2 control flow slide PDF | [`Module-2-Control-Flow-Slides.pdf`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/Module-2-Control-Flow-Slides.pdf) | Instructor says six PDFs are in the repo (git pull) and opens one; he does not name the file, so this module is inferred from the topic. |
| [00:18:01](../transcripts/2026-12-12.vtt#L629) | LangGraph Graph API docs (super-steps) | not in the repo | Opened to read the super-step and message-passing definition; no URL is spoken. |
| [00:25:45](../transcripts/2026-12-12.vtt#L1029) | Control flow notebook | [`2.1_parallel_branches.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/02-control-flow/2.1_parallel_branches.ipynb) | He starts to open the control flow code, then codes the examples in a new Colab instead; later says the join code is copied from the notebooks given to students. The exact notebook is inferred from the topic. |
| [00:25:45](../transcripts/2026-12-12.vtt#L1029) | Live Colab notebook | not in the repo | New notebook created in class and shared with students for the A, B, C, D, reducer, join and conditional examples; link not spoken. |
| [01:09:04](../transcripts/2026-12-12.vtt#L3029) | LangGraph Graph API docs (reducers) | not in the repo | Shows the reducer definition and default reducers. |
| [01:15:28](../transcripts/2026-12-12.vtt#L3369) | LangGraph control flow docs (create branches, defer) | not in the repo | Reads the deferred node text and the note about list-form edges. |
| [02:45:23](../transcripts/2026-12-12.vtt#L7554) | LangGraph docs on max_concurrency | not in the repo | Reads that max_concurrency goes in the top-level config; it is not run in the notebook. |
| [02:49:17](../transcripts/2026-12-12.vtt#L7759) | Claude certification foundation course page | not in the repo | Mentioned while answering a student about Claude certification; no URL given. |
| [03:34:12](../transcripts/2026-12-12.vtt#L10824) | Artificial Analysis AI intelligence index website | not in the repo | Shown to compare models by use case when a student asks how to choose a model; site is named loosely and no URL is spoken. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:27:03](../transcripts/2026-12-12.vtt#L1059) | [Langgraph (state and nodes)](https://colab.research.google.com/drive/1UKFHf-RubXHwh62SvgNO7PsWD38ivITi) | [`2026-12-06-langgraph-state-and-nodes.ipynb`](../colab/2026-12-06-langgraph-state-and-nodes.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-06-langgraph-state-and-nodes.ipynb) | Revision at the start of class. |
|  | [Langgraph - Control Flow](https://colab.research.google.com/drive/1JHlyP7yUPXpBouRWbcrGKQ7WiwgHRVQQ) | [`2026-12-12-langgraph-control-flow.ipynb`](../colab/2026-12-12-langgraph-control-flow.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-12-12-langgraph-control-flow.ipynb) |  |

## Code folders

- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:36:06](../transcripts/2026-12-12.vtt#L1429) **Do B and C each see the other's output, and which finishes first?** No. Both get only A, because they share one super-step; adding sleep to B does not change what C or D receive.
- [00:40:52](../transcripts/2026-12-12.vtt#L1699) **If B is slow, why does the graph not move on from C?** The next super-step starts only after the whole current one finishes, so the slow node holds everything up.
- [00:45:35](../transcripts/2026-12-12.vtt#L1974) **Is the order of B and C decided by node name or by the order added?** He tested reordering and renaming, saw no change, and said he would check the exact rule and report back.
- [01:04:27](../transcripts/2026-12-12.vtt#L2814) **If the two lookups write to separate keys, does the error go away?** Yes. He ran it with results and results 2 and it worked; the conflict only happens on the same key.
- [01:09:04](../transcripts/2026-12-12.vtt#L3029) **What reducers exist besides operator.add?** He showed the docs: a reducer is a binary function, there are default reducers and you can write your own.
- [01:24:47](../transcripts/2026-12-12.vtt#L3769) **Why does B2 get C's output when there is no edge from C?** B and C are one super-step, so both writes are in state before B2 runs; he asked students to accept it and verify with code.
- [02:09:28](../transcripts/2026-12-12.vtt#L5539) **With defer false, should B2 not wait for a slow C, as the docs seem to say?** He ran it and B2 still saw C, because B and C finish as one super-step; he asked the student to test their own example and not to rely on the wording of the docs.
- [02:23:28](../transcripts/2026-12-12.vtt#L6514) **What is the advantage of a list edge over defer, since both run D once?** They are different: defer makes the node wait, a list is one edge. In practice graphs use separate edges, so defer is the usual choice.
- [02:40:39](../transcripts/2026-12-12.vtt#L7319) **In the order project, should the join be deferred?** For the cook and deliver example he said no, because each item should go out as soon as it is ready; waiting is only needed if you must group by order.
- [02:52:37](../transcripts/2026-12-12.vtt#L7959) **Where is the join variable defined?** It is a normal Python variable passed to a build function that picks edges with an if condition.
- [02:59:15](../transcripts/2026-12-12.vtt#L8439) **In list mode, does reversing the order of B2 and C in the edge list change the output?** It was tried live and the aggregate output stayed the same; the student then checked with ChatGPT, which said D runs once when edges fire in the same super-step.
- [03:17:10](../transcripts/2026-12-12.vtt#L9714) **What does Literal do in the routing function, and how can an edge return many nodes?** Literal is a Python type hint listing the possible node names; the function returns either one name or a list of names and those run in parallel.
- [03:33:04](../transcripts/2026-12-12.vtt#L10759) **Which model should I pick, and how can I control token cost?** Use a benchmark site by use case, and cut cost with prompt caching and summarization middleware.
- [03:43:12](../transcripts/2026-12-12.vtt#L11359) **What are fan-out and fan-in in this graph?** Fan-out is one node going to many, fan-in is many going to one; here B2 and C fan in to D.
- [03:49:11](../transcripts/2026-12-12.vtt#L11744) **A student reported that deferred nodes in longer chains did not always wait for each other. Is that expected?** He said he cannot generalise from one case, asked for the code by email, and said he would check it.

## Assignments

- Revise the shared LangGraph notebooks before each class.
- Try the Cross Exam project.
- Re-run the join experiments (separate, list, defer) and test your own examples, then report anything that differs.
- Revise Python basics where needed.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:46:57](../transcripts/2026-12-12.vtt#L7614) | Duration about 2 hours 50 minutes, with the Q&A table taken during teaching. | The recording runs to about 3 hours 55 minutes. Teaching ends around 02:46:57 and a long open doubts session follows. |
| [02:48:29](../transcripts/2026-12-12.vtt#L7729) | Nothing about the end of the class beyond key pointers and action items. | About 1 hour 10 minutes of doubts: Claude certification, AWS and Bedrock preparation, model selection and token cost, the system design course, interview graph questions, and a student's report on deferred and queued nodes. |
| [02:45:23](../transcripts/2026-12-12.vtt#L7554) | Shows a code line invoking the graph with max_concurrency 1 as if it were run. | max_concurrency was only read from the docs; it was not run in the notebook. |
| [02:43:49](../transcripts/2026-12-12.vtt#L7499) | Says Send and Command were previewed. | They were only mentioned as the next topic; no Send or Command code or slide detail was shown. |
| [02:09:28](../transcripts/2026-12-12.vtt#L5539) | Puts the disagreement over defer and B2 in the Q&A table as a short exchange. | It was a long back-and-forth lasting to about 02:21:34, and the student later said he would bring examples; the instructor did not change his answer. |
| [03:08:41](../transcripts/2026-12-12.vtt#L9199) | Does not mention the list-edge reversal test or the ChatGPT cross-check. | At about 02:59 to 03:10 a student asked to swap B2 and C in the list edge; the output did not change, and ChatGPT was used to confirm that D runs once when edges fire in the same super-step. |
| [00:25:45](../transcripts/2026-12-12.vtt#L1029) | Describes a show_graph helper and notebooks as the class material. | The instructor wrote the examples live in a new Colab notebook and imported missing names (TypedDict, START, END) as he went; the join code was pasted from the shared notebooks. |
| [00:47:05](../transcripts/2026-12-12.vtt#L2074) | Says the order of B and C writes does not depend on which node finishes first, and he was not sure of the exact rule. | Matches, but he also tried reordering nodes and edges and renaming nodes live, and said he thought the older rule was not alphabetical; this was left unresolved. |

## About the recording

- Recording starts at 00:00:16 with about 3 minutes of delay chatter before teaching.
- Speech-to-text is poor, especially in the Hindi-English doubt session from 02:52:37 to 03:26:40; names and some sentences are garbled.
- Gap of about 10 minutes between 01:27:56 and 01:38:45 (break).
- Screen content is not in the transcript, so which file or tab was open is inferred from speech; the Colab link is not spoken.
- Student names are garbled and are left out of this record.

---

← [Class 41: LangGraph foundations: help desk graph and tracing](../classes/2026-12-06-langgraph-foundations-help-desk-graph-and.md) · [All classes](../classes/README.md) · [Class 43: LangGraph: Send, Command, Runtime Context, Workflow Patterns](../classes/2026-12-13-langgraph-send-command-runtime-context-workflow.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
