# Class 39 · Sun 29 Nov 2026 · Closing the CrossExam project, starting LangGraph

> The class wrapped up the deployed CrossExam project from a forward-deployed engineer's view, then introduced LangGraph and its state, nodes and edges.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-11-29.vtt](../transcripts/2026-11-29.vtt) · **Recording:** 3 h 52 min · **Full notes:** [2026-11-29-starting-langgraph.md](../notes/2026-11-29-starting-langgraph.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | LangGraph quickstart (Untitled4) | [Colab](https://colab.research.google.com/drive/1gQnBCpgOwTEKvGt0YVpoXKb9khKF8swi) (private) |  |
| Code folder | `modules/08-langgraph/2026-11-29-first-class/` | [open](../modules/08-langgraph/2026-11-29-first-class) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | Quickstart calculator agent (tools, state, llm_call, tool_node, should_continue) (`step2_define_tools_and_model.py`) | [open](../modules/08-langgraph/2026-11-29-first-class/step2_define_tools_and_model.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/2026-11-29-first-class/step2_define_tools_and_model.py) |
| Notebook | LangGraph Module 1 notebooks (why LangGraph, state/nodes/edges, agent from raw parts) (`1.1_why_langgraph.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) |
| Slides | CrossExam course slides (Vercel version) | [crossexam-course.vercel.app](https://crossexam-course.vercel.app/part-3-cloud-deploy) |  |
| Repo | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project) |  |
| Transcript | `2026-11-29.vtt` | [open](../transcripts/2026-11-29.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-29.vtt) |
| Notes | `2026-11-29-starting-langgraph.md` | [open](../notes/2026-11-29-starting-langgraph.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-29-starting-langgraph.md) |

## What was taught

The first half closed the CrossExam project: KEDA recap, tearing down the GCP deployment, real cost, and the four kinds of work after deployment (research, communication, presentation, handling), taught from the project slides. After a break of about ten minutes, Mayank showed his new whiteboard tool and introduced LangGraph: what it is, the Lang family, why an agent loop is not enough, and workflows versus agents. He then explained the Graph API (state, nodes, edges), built a first mock graph, walked through state and reducers with a visual demo, and built the calculator agent loop by hand, running it in Colab. The recording continues for about an hour of open questions on CrossExam extensions, RBAC, latency, governance, the AI system design course and Terraform teardown.

## Main ideas

- Deleting the whole GCP project is the cleanest teardown, and the GitHub deploy workflow must be disabled separately.
- Cloud SQL, Memorystore, Cloud NAT and running pods bill even when idle, so a cost estimate needs the cloud bill plus model API cost.
- A deployed system is not a delivered one: research, communication, presentation and handling decide whether it gets used.
- Report both the good and the bad evaluation run, and sort every claim as measured, assumed or open.
- LangGraph is the low-level framework; LangChain's create_agent and Deep Agents are built on top of it, and LangSmith traces all of them.
- Use LangGraph when you need explicit control over state and flow; use LangChain when you just need a model or agent integrated.
- A graph is state (shared record), nodes (functions that return partial updates) and edges (what runs next); you build, compile, then invoke.
- A reducer on a state key decides whether updates are appended or overwritten, and a conditional edge from the model node to a tool node turns a line into the agent loop.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:04:56](../transcripts/2026-11-29.vtt#L189) | Plan and KEDA recap | Mayank plans about half an hour to close the project, then explains KEDA as event-driven autoscaling that works alongside HPA. |
| [00:12:41](../transcripts/2026-11-29.vtt#L499) | Tear down by deleting the project | He runs gcloud projects describe and delete in Cloud Shell and shows the project marked as scheduled for deletion. |
| [00:15:44](../transcripts/2026-11-29.vtt#L674) | Disable the GitHub deploy workflow | A deleted cloud project does not stop the deploy workflow on GitHub, so it must be disabled. |
| [00:29:44](../transcripts/2026-11-29.vtt#L1259) | Evaluation numbers and model choice | Baseline measures, quoting both the local and cloud runs, and a stronger model costing more without being more correct. |
| [00:37:28](../transcripts/2026-11-29.vtt#L1584) | Real cost and billing reports | A deployment left running for about a day gives a monthly estimate; he shows the GCP Billing reports by service. |
| [00:54:22](../transcripts/2026-11-29.vtt#L2349) | Communication: five stakeholders | The five people in the project, who decides what, and how the same fact is worded for each audience. |
| [01:06:54](../transcripts/2026-11-29.vtt#L2899) | Presentation: answer first | The decision, evidence, gap and ask structure, the 60-second pitch, the demo, and four options with gates. |
| [01:13:06](../transcripts/2026-11-29.vtt#L3189) | Handling after go-live | Acceptance, go live and stop, runbooks, support levels, alerts, change paths, model changes, cost control and handover. |
| [01:28:49](../transcripts/2026-11-29.vtt#L3949) | Project closed, break | Mayank declares the project concluded and takes a break until about 01:39:34. |
| [01:53:35](../transcripts/2026-11-29.vtt#L4664) | What LangGraph is | LangGraph as a low-level orchestration framework, the Lang family and the kitchen analogies, with the docs open. |
| [02:04:27](../transcripts/2026-11-29.vtt#L5189) | Why an agent loop is not enough | Steps that must always run, parallel branches, persistence, streaming and human-in-the-loop; workflows versus agents in one graph. |
| [02:17:12](../transcripts/2026-11-29.vtt#L5804) | Graph API and first graph | State, node and edge concepts, then a line-by-line mock LLM graph from START to END. |
| [02:28:18](../transcripts/2026-11-29.vtt#L6339) | State, channels and reducers | Super-steps, channels and reducers, then a visual demo with an overwrite key and an appended list key. |
| [02:38:57](../transcripts/2026-11-29.vtt#L6849) | Agent loop as a graph | The quickstart calculator agent is explained step by step and run in Colab with a conditional edge. |
| [02:46:41](../transcripts/2026-11-29.vtt#L7219) | Notebooks and next class | He asks learners to run the notebooks he will share before the next class and to revise LangChain. |
| [02:49:55](../transcripts/2026-11-29.vtt#L7354) | Open Q&A on CrossExam and careers | Extra features, RBAC, latency, cost alerts, governance, the AI system design course, graph API, schemas and Terraform teardown. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:19](../transcripts/2026-11-29.vtt#L109) | Mayank's own whiteboard teaching app | not in the repo | Shown running on localhost; used for drawing, pasted images, icons and animated state demos. Not shared with learners. |
| [00:07:57](../transcripts/2026-11-29.vtt#L319) | KEDA documentation (found via Google search) | not in the repo | Searched on screen to show KEDA as an event-driven autoscaler that works with HPA; no URL was given. |
| [00:12:41](../transcripts/2026-11-29.vtt#L499) | Google Cloud Shell and gcloud commands | not in the repo | Ran gcloud projects describe and delete to show a project scheduled for deletion. |
| [00:18:52](../transcripts/2026-11-29.vtt#L809) | CrossExam course slides (Vercel version) | [crossexam-course.vercel.app](https://crossexam-course.vercel.app/part-3-cloud-deploy) | Slides for the after-deployment parts (research, communication, presentation, handling) were walked through; this is the only Vercel deck URL in craft_links, the exact page used is not confirmed. The Netlify copy was to be updated on 1 December. |
| [00:18:52](../transcripts/2026-11-29.vtt#L809) | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project) | Main branch steps, README and env example were pointed to as the step-by-step run and teardown guide. |
| [00:42:00](../transcripts/2026-11-29.vtt#L1774) | GCP Billing reports | not in the repo | Opened to show cost by service, promotional credits and discounts. |
| [01:53:35](../transcripts/2026-11-29.vtt#L4664) | LangGraph official documentation (overview, quickstart, Graph API) | not in the repo | Kept open throughout for the definition, the Lang family, the Graph API concepts and the quickstart calculator agent; no URL was spoken. |
| [02:20:15](../transcripts/2026-11-29.vtt#L5924) | First mock-LLM graph | not in the repo | Written and run in VS Code in class from the docs example; no matching file in the repo list. |
| [02:38:57](../transcripts/2026-11-29.vtt#L6849) | Quickstart calculator agent (tools, state, llm_call, tool_node, should_continue) | [`step2_define_tools_and_model.py`](../modules/08-langgraph/2026-11-29-first-class/step2_define_tools_and_model.py) | The same code (Claude Sonnet 4.6, temperature 0) was explained step by step and run in Google Colab; the repo file matches that code. |
| [02:43:38](../transcripts/2026-11-29.vtt#L7039) | Google Colab notebook for the agent loop | not in the repo | Installed langchain, langgraph and the Anthropic integration, ran the full code and drew the graph; no Colab URL was given. |
| [02:46:41](../transcripts/2026-11-29.vtt#L7219) | LangGraph Module 1 notebooks (why LangGraph, state/nodes/edges, agent from raw parts) | [`1.1_why_langgraph.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) | Promised, not shown: Mayank said the notebooks would reach the main GitHub repo by the next day. The repo holds 1.1 to 1.3 for this module, matching the topics taught. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [02:42:13](../transcripts/2026-11-29.vtt#L7009) | [LangGraph quickstart (Untitled4)](https://colab.research.google.com/drive/1gQnBCpgOwTEKvGt0YVpoXKb9khKF8swi) (private) | not copied (private) |  |

## Code folders

- [`modules/08-langgraph/2026-11-29-first-class`](../modules/08-langgraph/2026-11-29-first-class)
- [`modules/08-langgraph/LangGraph-Notebooks`](../modules/08-langgraph/LangGraph-Notebooks)

## Questions from class

- [00:28:12](../transcripts/2026-11-29.vtt#L1199) **Is KEDA mandatory for autoscaling in Kubernetes?** No. Native HPA can scale on GKE too. KEDA adds scaling on other conditions such as queued events.
- [00:46:45](../transcripts/2026-11-29.vtt#L1979) **How does the project choose between small, mid and strong models, and can routing be dynamic?** The model getter function is where any router can be plugged in. Here each agent's job is known in advance, so a per-agent choice is enough; route at runtime only when task weight is unknown.
- [00:51:22](../transcripts/2026-11-29.vtt#L2219) **When should you pick Cloud Run, Kubernetes or a plain VM such as EC2?** A plain VM does not scale by itself and suits cron-style jobs. Cloud Run suits a simple autoscaling backend, and Kubernetes suits cases where you need to control every service.
- [01:09:59](../transcripts/2026-11-29.vtt#L3029) **Can the model be changed after deployment if a newer one looks better?** Yes, but only after testing, QA and scoring against ground truth for quality, cost and time.
- [01:05:16](../transcripts/2026-11-29.vtt#L2839) **Does the CrossExam project need OAuth?** No. A simple login with access control is enough because nothing external is connected.
- [02:15:40](../transcripts/2026-11-29.vtt#L5729) **How do you choose between LangChain and LangGraph?** Use LangChain to integrate a model or agent. Use LangGraph when you need to control the whole flow.
- [02:23:27](../transcripts/2026-11-29.vtt#L6109) **Can nodes be added to a graph at runtime?** He did not think so and had not seen it done.
- [02:51:09](../transcripts/2026-11-29.vtt#L7414) **If an invoice is already cached and more documents for the same order arrive later, what gets reprocessed?** The unchanged invoice is read from the cache and only the new documents are processed. Combining them by order number is a possible extension.
- [03:10:53](../transcripts/2026-11-29.vtt#L8664) **How would role-based access control be added to CrossExam?** Define the roles and permissions, add a login in the front end, send tokens with API calls and check them in the backend. It spans many files, so give the codebase to an AI assistant to plan it.
- [03:17:26](../transcripts/2026-11-29.vtt#L9049) **How is API latency measured, and does AI change that?** With monitoring tools such as Prometheus and Grafana, using percentiles per API. The AI part is a small share of the system, so it is measured like any API.
- [03:21:22](../transcripts/2026-11-29.vtt#L9324) **Can LangGraph provide governance like GCP agent identity and IAM?** No. GCP is a cloud platform and LangGraph is a framework, comparable to ADK. Governance and security will be covered separately, later.
- [03:28:47](../transcripts/2026-11-29.vtt#L9744) **Is the LangGraph Graph API the same as a REST API?** No. It is the API inside the library for building graphs, and a node is any function that executes.
- [03:42:20](../transcripts/2026-11-29.vtt#L10629) **A student's deployed job stalled at 75 percent with two failed jobs; what should be checked?** Check that the AI key has credits and send the error details by email or share the screen next time.
- [03:42:20](../transcripts/2026-11-29.vtt#L10629) **Terraform destroy failed on the database; what was the cause?** A student reported that deletion protection in the database Terraform file was set to true and had to be set to false. Mayank said the deletion commands he gave should also work.

## Assignments

- Tear down your cloud deployment (delete the project or run terraform destroy) and disable the GitHub deploy workflow.
- Run the LangGraph notebooks Mayank shares before the next class, and email him if they do not appear by the next day.
- Revise LangChain and LangGraph basics from your notes before the next weekend.
- Rename the CrossExam project before putting it on a CV, and be ready to explain the runbooks.
- Optional: raise a pull request with class notes or transcripts.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [02:49:55](../transcripts/2026-11-29.vtt#L7354) | The class was about 3 hours and the notes stop after the LangGraph agent loop and a short Q&A table. | The recording runs to 03:51:57. About an hour of open Q&A follows the teaching: CrossExam extensions, RBAC, cost alerts, governance, system design course advice and Terraform troubleshooting. The notes cover almost none of it. |
| [02:43:38](../transcripts/2026-11-29.vtt#L7039) | The Collab Notebook link points to 1.4_project_help_desk.ipynb under the 29 Nov folder. | That notebook was not opened. Class used a Colab with the docs quickstart code pasted in. The notebooks were still to be shared the next day. |
| [00:37:28](../transcripts/2026-11-29.vtt#L1584) | The month-long cost is about 664 usage value giving roughly 28,000 rupees. | The currency is not clear: the transcript reads 28,000 with a dollar sign and the unit of 664 is not stated. Treat the rupee figure as unconfirmed. |
| [03:28:22](../transcripts/2026-11-29.vtt#L9704) | No mention of security, governance or monitoring plans. | Mayank said monitoring, governance and security would be covered separately after LangGraph, as they relate to agentic systems more than to LangGraph. |
| [03:07:42](../transcripts/2026-11-29.vtt#L8434) | No mention of breakpoints or custom state doubts. | A student asked about breakpoints inside a node; Mayank said he would cover that in a later class. |
| [02:56:24](../transcripts/2026-11-29.vtt#L7724) | Mayank expects the notebooks to be run before the next class, with no other preparation advice. | He also advised a quick revision of LangChain from notes and said the LangGraph notebooks are the main work. |
| [03:25:43](../transcripts/2026-11-29.vtt#L9539) | Notes do not say how the LangGraph part will be delivered. | Mayank said he would most probably give a recording rather than a long live build for LangGraph basics and that it is easy to use but harder to understand. |
| [02:57:23](../transcripts/2026-11-29.vtt#L7774) | The notes do not mention the AI system design course. | Students asked about it. He described it as inference, system design projects and AI-assisted development, with two instructors and an evening slot, likely starting around 10 January. |
| [00:03:19](../transcripts/2026-11-29.vtt#L109) | The whiteboard tool had been built over about three weeks with the team and was running on localhost. | This is correct, but he also said he would not share the application, only the notes. |

## About the recording

- The transcript is machine-generated: LangGraph appears as Langraph, names are garbled and some sentences are incomplete.
- A break runs from about 01:28:49 to 01:39:34 with no teaching in between.
- Parts of the late Q&A (02:54 to 03:06) mix Hindi and English and are hard to follow.
- At 01:21:03 the speaker mis-classifies two change-request examples and corrects himself, so that passage is garbled.
- The cost currency at 00:37:28 is unclear in the text.
- Student questions are partly missing; some are read from chat and not heard.

---

← [Class 38: CrossExam: LangSmith tracing and live GCP deployment](../classes/2026-11-28-crossexam-langsmith-tracing-and-live-gcp.md) · [All classes](../classes/README.md) · [Class 40: LangGraph building blocks: state, nodes and edges](../classes/2026-12-05-langgraph-building-blocks-state-nodes-and-edges.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
