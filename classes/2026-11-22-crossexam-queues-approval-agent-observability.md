# Class 37 · Sun 22 Nov 2026 · CrossExam: queues, approval agent, observability

> Steps 5, 6 and 7 of the CrossExam project: make it fail-proof with Redis and Celery, add a role-gated approval agent, then add monitoring.

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-22.vtt](../transcripts/2026-11-22.vtt) · **Recording:** 4 h 16 min · **Full notes:** [2026-11-22-cross-exam-queues-approval-and-observability.md](../notes/2026-11-22-cross-exam-queues-approval-and-observability.md)

## The class at a glance

```mermaid
flowchart LR
 A["Upload request"] --> B["Redis queue"]
 B --> C["Celery worker pools"]
 C --> D["Postgres keeps state"]
 D --> E["Agent and role gate"]
 E --> F["Logs and Grafana"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/07-crossexam/` | [open](../modules/07-crossexam) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `crossexam-project` | [GitHub](https://github.com/mayank953/crossexam-project) | [ZIP](https://github.com/mayank953/crossexam-project/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/crossexam-project.git` |
| Code | Docker Compose with Redis and workers | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/docker-compose.yml) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-5-queue/docker-compose.yml) |
| Code | Celery app configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/celery_app.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-5-queue/ladder/step5/celery_app.py) |
| Code | Step 5 API (create batch) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/api.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-5-queue/ladder/step5/api.py) |
| Code | Step 5 tasks (read one, finalize batch) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/tasks.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-5-queue/ladder/step5/tasks.py) |
| Code | Settings with Redis URL | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/app/config.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-5-queue/app/config.py) |
| Doc | Per-step walkthrough file | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/STEP.md) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-5-queue/STEP.md) |
| Tool | Makefile targets (up, demo, kill-reader, reset, logs) | [github.com](https://github.com/mayank953/crossexam-project/tree/build/step-5-queue/Makefile) |  |
| Docs | Celery official website | Official documentation |  |
| Code | Step 6 API with decide route | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/api.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-6-agents-approval/ladder/step6/api.py) |
| Code | Step 6 supervisor (stricter route) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/supervisor.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-6-agents-approval/ladder/step6/supervisor.py) |
| Code | LLM provider selection | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/app/agents/llm.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-6-agents-approval/app/agents/llm.py) |
| Code | Step 7 tasks with logging and metrics | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/ladder/step7/tasks.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-7-see-inside/ladder/step7/tasks.py) |
| Code | Metrics definitions | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/app/observability/metrics.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-7-see-inside/app/observability/metrics.py) |
| Tool | Prometheus and Grafana configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/monitoring/prometheus.yml) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-7-see-inside/monitoring/prometheus.yml) |
| Transcript | `2026-11-22.vtt` | [open](../transcripts/2026-11-22.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-22.vtt) |
| Notes | `2026-11-22-cross-exam-queues-approval-and-observability.md` | [open](../notes/2026-11-22-cross-exam-queues-approval-and-observability.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-22-cross-exam-queues-approval-and-observability.md) |

## What was taught

The class opened with a quick look at the project running on GKE, then moved to Step 5. The instructor explained why one slow upload request is fragile, what Redis and Celery each do, and showed the reader and agent worker pools, with a worker killed mid-batch to show that no file is lost. After a break he showed an architecture monitor, then Step 6: an agent that explains findings in plain words and a role-and-amount gate that returns 403 for a junior role. Step 7 added structured logs, metrics, Flower, Prometheus and Grafana, with LangSmith traces shown from a run on the cloud copy. The last hour was open Q&A on monitoring tools, git branches, the main architecture, GCP billing and Redis recovery.

## Main ideas

- A faster request is not a fail-proof request: move the work out of the upload request into a durable queue so a restart does not lose it.
- Redis is a list held in RAM used as a message broker; Celery workers take jobs off it and run them in parallel; Postgres keeps the state.
- A crash is a timeout, not a loss: a task is acknowledged only after it finishes, so a killed worker's task goes back on the list.
- Use two queues and two worker pools: read_one runs once per file, finalize_batch runs once per batch and is queued only by the last file to finish.
- Redis suits a single consumer system that needs speed; Kafka, SQS and Pub/Sub suit durable, replayable, multi-consumer streams.
- An agent may only explain and may only tighten a route; code decides and wins ties.
- Approval is gated by role and amount in the system, and every decision leaves an audit row; rejecting costs nothing, approving costs money.
- Observability means logs, metrics and a task view: Flower for Celery tasks, Prometheus and Grafana for numbers, LangSmith for agent traces. A number is only useful if you can explain why it is what it is.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:01:54](../transcripts/2026-11-22.vtt#L74) | Recap and project live on GKE | Showed the project running on Kubernetes Engine; LangGraph starts in the next weekend class, after the project finishes. |
| [00:06:40](../transcripts/2026-11-22.vtt#L269) | Why Step 5: month-end backlog | Thousands of papers in one request will not work, and making the request faster does not make it fail-proof. |
| [00:09:42](../transcripts/2026-11-22.vtt#L394) | What Redis is and why not Postgres | Redis is an in-memory list used as a broker; a crash becomes a timeout, with a 20 second visibility timeout in the demo. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | Switch to the Step 5 branch | git switch to the step branch, then a look at the Redis service in Docker Compose and the broker URL read from settings. |
| [00:22:14](../transcripts/2026-11-22.vtt#L919) | Redis versus Kafka, SQS, Pub/Sub | A live search compares Redis and Kafka; Kafka would be the better fit only if several systems consumed the upload. |
| [00:31:29](../transcripts/2026-11-22.vtt#L1444) | Celery, worker pools and tasks | Celery runs plain Python tasks from the Redis list; two queues (reader, agent) and two tasks (read one, finalize batch). |
| [00:47:04](../transcripts/2026-11-22.vtt#L2129) | Walk through the read task code | Load the file, split a bundle into child rows, save extractions, and queue finalize only when no file is still queued. |
| [00:53:14](../transcripts/2026-11-22.vtt#L2429) | Run make up and make demo | Containers start, the demo runs in about 3.7 seconds for nine papers, and Flower is mentioned as the Step 7 answer to what is happening. |
| [01:05:46](../transcripts/2026-11-22.vtt#L3069) | Kill-reader make target | Explained the kill-reader make target, which stops a reader worker to show recovery; a break starts at 01:07:18. |
| [01:30:21](../transcripts/2026-11-22.vtt#L3544) | Architecture monitor and worker kill demo | A local dashboard shows the Redis queues; the reader worker is killed twice, restarts, and all 51 files are still extracted. |
| [01:39:44](../transcripts/2026-11-22.vtt#L3954) | Step 6: why an agent and a gate | A route is not a decision; an agent writes the plain explanation, code decides, and a role gate controls who may approve. |
| [01:53:43](../transcripts/2026-11-22.vtt#L4629) | Step 6 branch: decide route and 403 gate | The decide-shipment route checks role, decision and amount against the manager approval threshold. |
| [02:04:43](../transcripts/2026-11-22.vtt#L5179) | Step 6 demo | After make reset, the screen shows explanations; an AP executive gets a 403 on a 1.2 million shipment, rejects it, and a finance manager approves. |
| [02:10:50](../transcripts/2026-11-22.vtt#L5509) | Why Step 7: see inside the system | Logs, counts and history come next; meanwhile the supervisor can only move a shipment to a stricter route. |
| [02:43:30](../transcripts/2026-11-22.vtt#L7079) | Step 7 demo: Flower, logs, Grafana | Flower shows workers and tasks, make logs shows worker lines, and make monitoring starts Prometheus and Grafana. |
| [03:09:42](../transcripts/2026-11-22.vtt#L8444) | Open Q&A begins | Questions on monitoring tools, git branches, alerts, MLflow, the main architecture, GCP billing, Terraform and Redis recovery. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:28](../transcripts/2026-11-22.vtt#L144) | CrossExam running on Google Kubernetes Engine | Shown on screen in class | Shown in the GCP console as the project running live. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | CrossExam project repo, one branch per step | [github.com](https://github.com/mayank953/crossexam-project) | Branches are switched with git switch (build/step-5-queue, step-6-agents-approval, step-7-see-inside); main holds the full app. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | Docker Compose with Redis and workers | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/docker-compose.yml) | Shows the Redis service and the separate worker-reader and worker-agent containers. |
| [00:17:39](../transcripts/2026-11-22.vtt#L719) | Celery app configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/celery_app.py) | Broker URL, the 20 second visibility timeout and the two queues. |
| [00:16:00](../transcripts/2026-11-22.vtt#L659) | Step 5 API (create batch) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/api.py) | Saves the upload to Postgres, queues one message per file and returns at once. |
| [00:33:03](../transcripts/2026-11-22.vtt#L1504) | Step 5 tasks (read one, finalize batch) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/tasks.py) | Walked through in order: read, split into child rows, save extractions, queue finalize once. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | Settings with Redis URL | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/app/config.py) | Where the Redis URL is read for Celery. |
| [00:40:52](../transcripts/2026-11-22.vtt#L1874) | Per-step walkthrough file | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/STEP.md) | Pointed to as the written explanation of each step, for learners to read. |
| [00:53:14](../transcripts/2026-11-22.vtt#L2429) | Makefile targets (up, demo, kill-reader, reset, logs) | [github.com](https://github.com/mayank953/crossexam-project/tree/build/step-5-queue/Makefile) | Used to start the stack, run the demo and kill the reader worker. |
| [00:22:14](../transcripts/2026-11-22.vtt#L919) | Redis versus Kafka web search | Shown on screen in class | A live search comparing Redis and Kafka, read through in class. |
| [00:40:52](../transcripts/2026-11-22.vtt#L1874) | Celery official website | Official documentation | Opened to show supported brokers, concurrency and serialization. |
| [01:25:28](../transcripts/2026-11-22.vtt#L3414) | Architecture monitor dashboard (local helper) | Live demo in class | Architecture dashboard showing Redis queues and workers, used to watch the worker kill demo. |
| [01:20:53](../transcripts/2026-11-22.vtt#L3214) | DSA course on queues | Shown on screen in class | Suggested as free background on the queue data structure. |
| [01:53:43](../transcripts/2026-11-22.vtt#L4629) | Step 6 API with decide route | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/api.py) | Role, decision and amount checks, 403 for a role below finance manager, and an audit row. |
| [02:13:55](../transcripts/2026-11-22.vtt#L5654) | Step 6 supervisor (stricter route) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/supervisor.py) | Shown to prove the agent can only move a shipment to a stricter route than the code route. |
| [02:06:14](../transcripts/2026-11-22.vtt#L5244) | LLM provider selection | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/app/agents/llm.py) | Shows the chat model can be OpenAI, Vertex, Gemini or a fake model. |
| [02:32:34](../transcripts/2026-11-22.vtt#L6574) | Step 7 tasks with logging and metrics | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/ladder/step7/tasks.py) | Each task binds batch, document and file name to the log and records counts and duration. |
| [02:32:34](../transcripts/2026-11-22.vtt#L6574) | Metrics definitions | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/app/observability/metrics.py) | Metric names that Prometheus scrapes and Grafana draws. |
| [02:50:00](../transcripts/2026-11-22.vtt#L7364) | Prometheus and Grafana configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/monitoring/prometheus.yml) | Started with make monitoring; the Grafana dashboard is under monitoring/grafana/dashboards/crossexam.json. |
| [02:43:30](../transcripts/2026-11-22.vtt#L7079) | Flower (Celery dashboard) | Tool used in class | Showed online workers, queues and each task with its runtime. |
| [02:23:09](../transcripts/2026-11-22.vtt#L6064) | LangSmith traces | Shown on screen in class | Traces from a run on the cloud copy, shown again at 03:59:35 with prompt, tokens and cost. |
| [03:54:15](../transcripts/2026-11-22.vtt#L11499) | Full architecture on the main branch | Shown on screen in class | Diagram of web server, FastAPI, Celery, agents, middleware, cloud tracing and Terraform. |

## Code folders

- [`modules/07-crossexam`](../modules/07-crossexam)
- <https://github.com/mayank953/crossexam-project>

## Questions from class

- [00:19:10](../transcripts/2026-11-22.vtt#L784) **If Redis goes down before a worker picks up a batch, is the batch lost?** Redis is only temporary memory; the state of each batch and upload is kept in Postgres, so the system knows what was done.
- [00:28:22](../transcripts/2026-11-22.vtt#L1254) **How is Celery different from a load balancer?** Celery spreads Python tasks across workers; a load balancer spreads traffic across servers.
- [00:43:55](../transcripts/2026-11-22.vtt#L1999) **Why use Redis and Celery for reading files and not after group and match?** Reading is the slow part with thousands of files, and matching has to wait until the last file is read anyway.
- [01:41:15](../transcripts/2026-11-22.vtt#L4034) **What happens if the API crashes after saving a file but before queuing it?** The file is committed to Postgres first and queued after; a crash in that gap leaves a queued row with no task, which the Step 7 queue view makes visible.
- [01:47:24](../transcripts/2026-11-22.vtt#L4354) **What if the page is reloaded mid-processing, and are duplicate files processed again?** Reload is safe because all work happens in the back end, and duplicate files are skipped.
- [02:13:55](../transcripts/2026-11-22.vtt#L5654) **Could the agent ever override the match engine and let something through?** No. It can only move a shipment to a stricter route, and the code route wins ties.
- [02:35:35](../transcripts/2026-11-22.vtt#L6724) **Do we need to master Prometheus and Grafana?** Basic knowledge is enough for beginners; people with several years of experience should know them well.
- [03:23:20](../transcripts/2026-11-22.vtt#L9414) **Are Celery and Redis linked, and is Celery a scheduler?** Redis holds the tasks and Celery is the worker that picks them up one by one and runs the whole chain; it is not a scheduler.
- [03:27:23](../transcripts/2026-11-22.vtt#L9719) **Is OpenTelemetry the same as Prometheus, and does it cover LLM calls and cost?** They are related but different. LangSmith, MLflow and cloud tools track LLM cost by default; with Prometheus you must write the cost logic yourself.
- [03:41:06](../transcripts/2026-11-22.vtt#L10674) **How should the step branches be used: ten repos?** Clone the repo once and use git switch between branches; do not make ten folders.
- [03:47:35](../transcripts/2026-11-22.vtt#L11064) **How are Grafana alerts set?** Alerts fire on a condition, such as many items waiting, and can notify by email or Slack; setting them up is a good exercise to try with an AI assistant.
- [03:35:08](../transcripts/2026-11-22.vtt#L10229) **Why do Grafana and Prometheus need the Step 7 API to set gauges?** The dashboard reads gauges that the Step 7 API sets; the Step 7 branch was updated for this, so run git pull to get it.
- [04:06:22](../transcripts/2026-11-22.vtt#L12269) **Will the Gemini platform upgrade in GCP be charged?** Free credits no longer apply to it; keep billing safe by removing the auto-pay payment method.
- [04:13:19](../transcripts/2026-11-22.vtt#L12654) **What if Redis itself goes down? Do we need clustering?** Memory tasks may be lost, but the status stays in Postgres, so unfinished work is read again on restart.

## Assignments

- Revise and run the Step 5, 6 and 7 branches and read the code and STEP.md in each.
- Have a GCP free-trial account ready for the cloud class next Saturday.
- Read about Redis versus Kafka and about Celery brokers.
- Aim to explain at least half of the project in depth, for example in interviews.

## About the recording

- The break runs from about 01:07:18 to 01:20:53.
- Open Q&A begins at 03:09:42; the class closes at about 04:15:50.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 36: CrossExam: validate, group, match, then API + DB + screen](../classes/2026-11-21-crossexam-validate-group-match-then-api-db.md) · [All classes](../classes/README.md) · [Class 38: CrossExam: LangSmith tracing and live GCP deployment](../classes/2026-11-28-crossexam-langsmith-tracing-and-live-gcp.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
