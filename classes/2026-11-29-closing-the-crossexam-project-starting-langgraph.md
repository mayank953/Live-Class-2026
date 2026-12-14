# Class 39 · Sun 29 Nov 2026 · Closing the CrossExam project, starting LangGraph

> The class wrapped up the deployed CrossExam project from a forward-deployed engineer's view, then introduced LangGraph and its state, nodes and edges.

**Module:** [LangGraph](../modules/08-langgraph) · **Transcript:** [2026-11-29.vtt](../transcripts/2026-11-29.vtt) · **Recording:** 3 h 52 min · **Full notes:** [2026-11-29-starting-langgraph.md](../notes/2026-11-29-starting-langgraph.md)

## The class at a glance

```mermaid
flowchart LR
 A["Tear down GCP project"] --> B["Cost and handover"]
 B --> C["What LangGraph is"]
 C --> D["State nodes and edges"]
 D --> E["Reducers update state"]
 E --> F["Agent loop as graph"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | LangGraph quickstart (Untitled4) | [Colab](https://colab.research.google.com/drive/1gQnBCpgOwTEKvGt0YVpoXKb9khKF8swi) (private) |  |
| Code folder | `modules/08-langgraph/2026-11-29-first-class/` | [open](../modules/08-langgraph/2026-11-29-first-class) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/08-langgraph/LangGraph-Notebooks/` | [open](../modules/08-langgraph/LangGraph-Notebooks) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | Quickstart calculator agent (tools, state, llm_call, tool_node, should_continue) (`step2_define_tools_and_model.py`) | [open](../modules/08-langgraph/2026-11-29-first-class/step2_define_tools_and_model.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/2026-11-29-first-class/step2_define_tools_and_model.py) |
| Notebook | LangGraph Module 1 notebooks (why LangGraph, state/nodes/edges, agent from raw parts) (`1.1_why_langgraph.ipynb`) | [open](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) |
| Docs | KEDA documentation | Official documentation |  |
| Slides | CrossExam course slides (Vercel version) | [crossexam-course.vercel.app](https://crossexam-course.vercel.app/part-3-cloud-deploy) |  |
| Repo | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project) |  |
| Doc | LangGraph official documentation (overview, quickstart, Graph API) | [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/overview) |  |
| Transcript | `2026-11-29.vtt` | [open](../transcripts/2026-11-29.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-29.vtt) |
| Notes | `2026-11-29-starting-langgraph.md` | [open](../notes/2026-11-29-starting-langgraph.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-29-starting-langgraph.md) |

## What was taught

The first half closed the CrossExam project: KEDA recap, tearing down the GCP deployment, real cost, and the four kinds of work after deployment (research, communication, presentation, handling), taught from the project slides. After a short break, the instructor showed a whiteboard teaching tool and introduced LangGraph: what it is, the Lang family, why an agent loop is not enough, and workflows versus agents. He then explained the Graph API (state, nodes, edges), built a first mock graph, walked through state and reducers with a visual demo, and built the calculator agent loop by hand, running it in Colab. The class closes with about an hour of open Q&A on CrossExam extensions, RBAC, latency, governance, the AI system design course and Terraform teardown.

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
| [00:04:56](../transcripts/2026-11-29.vtt#L189) | Plan and KEDA recap | About half an hour to close the project; KEDA is explained as event-driven autoscaling that works alongside HPA. |
| [00:12:41](../transcripts/2026-11-29.vtt#L499) | Tear down by deleting the project | Runs gcloud projects describe and delete in Cloud Shell and shows the project marked as scheduled for deletion. |
| [00:15:44](../transcripts/2026-11-29.vtt#L674) | Disable the GitHub deploy workflow | A deleted cloud project does not stop the deploy workflow on GitHub, so it must be disabled. |
| [00:29:44](../transcripts/2026-11-29.vtt#L1259) | Evaluation numbers and model choice | Baseline measures, reporting both the local and cloud runs, and why a stronger model costs more without always being more correct. |
| [00:37:28](../transcripts/2026-11-29.vtt#L1584) | Real cost and billing reports | A deployment left running for about a day gives a monthly estimate; shows the GCP Billing reports by service. |
| [00:54:22](../transcripts/2026-11-29.vtt#L2349) | Communication: five stakeholders | The five people in the project, who decides what, and how the same fact is worded for each audience. |
| [01:06:54](../transcripts/2026-11-29.vtt#L2899) | Presentation: answer first | The decision, evidence, gap and ask structure, the 60-second pitch, the demo, and four options with gates. |
| [01:13:06](../transcripts/2026-11-29.vtt#L3189) | Handling after go-live | Acceptance, go live and stop, runbooks, support levels, alerts, change paths, model changes, cost control and handover. |
| [01:28:49](../transcripts/2026-11-29.vtt#L3949) | Project closed, break | The CrossExam project is concluded; a break runs until about 01:39:34. |
| [01:53:35](../transcripts/2026-11-29.vtt#L4664) | What LangGraph is | LangGraph as a low-level orchestration framework, the Lang family and the kitchen analogies, with the docs open. |
| [02:04:27](../transcripts/2026-11-29.vtt#L5189) | Why an agent loop is not enough | Steps that must always run, parallel branches, persistence, streaming and human-in-the-loop; workflows versus agents in one graph. |
| [02:17:12](../transcripts/2026-11-29.vtt#L5804) | Graph API and first graph | State, node and edge concepts, then a line-by-line mock LLM graph from START to END. |
| [02:28:18](../transcripts/2026-11-29.vtt#L6339) | State, channels and reducers | Super-steps, channels and reducers, then a visual demo with an overwrite key and an appended list key. |
| [02:38:57](../transcripts/2026-11-29.vtt#L6849) | Agent loop as a graph | The quickstart calculator agent is explained step by step and run in Colab with a conditional edge. |
| [02:46:41](../transcripts/2026-11-29.vtt#L7219) | Notebooks and next class | Learners are asked to run the Module 1 notebooks shared after class and to revise LangChain. |
| [02:49:55](../transcripts/2026-11-29.vtt#L7354) | Open Q&A on CrossExam and careers | Extra features, RBAC, latency, cost alerts, governance, the AI system design course, graph API, schemas and Terraform teardown. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:19](../transcripts/2026-11-29.vtt#L109) | Whiteboard teaching app | Live demo in class | Shown running on localhost; used for drawing, pasted images, icons and animated state demos. |
| [00:07:57](../transcripts/2026-11-29.vtt#L319) | KEDA documentation | Official documentation | Searched on screen to show KEDA as an event-driven autoscaler that works with HPA. |
| [00:12:41](../transcripts/2026-11-29.vtt#L499) | Google Cloud Shell and gcloud commands | Tool used in class | Ran gcloud projects describe and delete to show a project scheduled for deletion. |
| [00:18:52](../transcripts/2026-11-29.vtt#L809) | CrossExam course slides (Vercel version) | [crossexam-course.vercel.app](https://crossexam-course.vercel.app/part-3-cloud-deploy) | Slides for the after-deployment parts (research, communication, presentation, handling) were walked through. |
| [00:18:52](../transcripts/2026-11-29.vtt#L809) | CrossExam project repository | [github.com](https://github.com/mayank953/crossexam-project) | Main branch steps, README and env example serve as the step-by-step run and teardown guide. |
| [00:42:00](../transcripts/2026-11-29.vtt#L1774) | GCP Billing reports | Shown on screen in class | Opened to show cost by service, promotional credits and discounts. |
| [01:53:35](../transcripts/2026-11-29.vtt#L4664) | LangGraph official documentation (overview, quickstart, Graph API) | [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/overview) | Kept open throughout for the definition, the Lang family, the Graph API concepts and the quickstart calculator agent. |
| [02:20:15](../transcripts/2026-11-29.vtt#L5924) | First mock-LLM graph | Written live in class | Written and run in VS Code in class from the docs example. |
| [02:38:57](../transcripts/2026-11-29.vtt#L6849) | Quickstart calculator agent (tools, state, llm_call, tool_node, should_continue) | [`step2_define_tools_and_model.py`](../modules/08-langgraph/2026-11-29-first-class/step2_define_tools_and_model.py) | The same code (Claude Sonnet 4.6, temperature 0) was explained step by step and run in Google Colab; the repo file matches that code. |
| [02:43:38](../transcripts/2026-11-29.vtt#L7039) | Google Colab notebook for the agent loop | Tool used in class | Installed langchain, langgraph and the Anthropic integration, ran the full code and drew the graph. |
| [02:46:41](../transcripts/2026-11-29.vtt#L7219) | LangGraph Module 1 notebooks (why LangGraph, state/nodes/edges, agent from raw parts) | [`1.1_why_langgraph.ipynb`](../modules/08-langgraph/LangGraph-Notebooks/01-foundations/1.1_why_langgraph.ipynb) | Module 1 notebooks are shared through the course GitHub repo after class; the repo holds 1.1 to 1.3, matching the topics taught. |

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
- [02:23:27](../transcripts/2026-11-29.vtt#L6109) **Can nodes be added to a graph at runtime?** A graph is built and compiled before it runs, so nodes are normally defined up front.
- [02:51:09](../transcripts/2026-11-29.vtt#L7414) **If an invoice is already cached and more documents for the same order arrive later, what gets reprocessed?** The unchanged invoice is read from the cache and only the new documents are processed. Combining them by order number is a possible extension.
- [03:10:53](../transcripts/2026-11-29.vtt#L8664) **How would role-based access control be added to CrossExam?** Define the roles and permissions, add a login in the front end, send tokens with API calls and check them in the backend. It spans many files, so give the codebase to an AI assistant to plan it.
- [03:17:26](../transcripts/2026-11-29.vtt#L9049) **How is API latency measured, and does AI change that?** With monitoring tools such as Prometheus and Grafana, using percentiles per API. The AI part is a small share of the system, so it is measured like any API.
- [03:21:22](../transcripts/2026-11-29.vtt#L9324) **Can LangGraph provide governance like GCP agent identity and IAM?** No. GCP is a cloud platform and LangGraph is a framework, comparable to ADK; governance and security are covered separately, later.
- [03:28:47](../transcripts/2026-11-29.vtt#L9744) **Is the LangGraph Graph API the same as a REST API?** No. It is the API inside the library for building graphs, and a node is any function that executes.
- [03:42:20](../transcripts/2026-11-29.vtt#L10629) **A deployed job stalls with some failed jobs; what should be checked?** Check that the AI key has credits and read the error details of the failed jobs.
- [03:42:20](../transcripts/2026-11-29.vtt#L10629) **Terraform destroy stops at the database; what should be checked?** Deletion protection in the database Terraform file must be set to false before destroy; the deletion commands given in class also work.

## Assignments

- Tear down your cloud deployment (delete the project or run terraform destroy) and disable the GitHub deploy workflow.
- Run the LangGraph notebooks shared after class, before the next class.
- Revise LangChain and LangGraph basics from your notes before the next weekend.
- Rename the CrossExam project before putting it on a CV, and be ready to explain the runbooks.
- Optional: raise a pull request with class notes or transcripts.

## About the recording

- The break runs from about 01:28:49 to 01:39:34.
- LangGraph begins at about 01:53:35; open Q&A begins at 02:49:55.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 38: CrossExam: LangSmith tracing and live GCP deployment](../classes/2026-11-28-crossexam-langsmith-tracing-and-live-gcp.md) · [All classes](../classes/README.md) · [Class 40: LangGraph building blocks: state, nodes and edges](../classes/2026-12-05-langgraph-building-blocks-state-nodes-and-edges.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
