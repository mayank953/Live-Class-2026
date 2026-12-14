# Class 37 · Sun 22 Nov 2026 · CrossExam: queues, approval agent, observability

> Steps 5, 6 and 7 of the CrossExam project: make it fail-proof with Redis and Celery, add a role-gated approval agent, then add monitoring.

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-22.vtt](../transcripts/2026-11-22.vtt) · **Recording:** 4 h 16 min · **Full notes:** [2026-11-22-cross-exam-queues-approval-and-observability.md](../notes/2026-11-22-cross-exam-queues-approval-and-observability.md)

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
| Code | Step 6 API with decide route | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/api.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-6-agents-approval/ladder/step6/api.py) |
| Code | Step 6 supervisor (stricter route) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/supervisor.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-6-agents-approval/ladder/step6/supervisor.py) |
| Code | LLM provider selection | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/app/agents/llm.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-6-agents-approval/app/agents/llm.py) |
| Code | Step 7 tasks with logging and metrics | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/ladder/step7/tasks.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-7-see-inside/ladder/step7/tasks.py) |
| Code | Metrics definitions | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/app/observability/metrics.py) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-7-see-inside/app/observability/metrics.py) |
| Tool | Prometheus and Grafana configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/monitoring/prometheus.yml) | [download](https://github.com/mayank953/crossexam-project/raw/build/step-7-see-inside/monitoring/prometheus.yml) |
| Transcript | `2026-11-22.vtt` | [open](../transcripts/2026-11-22.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-22.vtt) |
| Notes | `2026-11-22-cross-exam-queues-approval-and-observability.md` | [open](../notes/2026-11-22-cross-exam-queues-approval-and-observability.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-22-cross-exam-queues-approval-and-observability.md) |

## What was taught

The class opened with a quick look at the project already running on GKE, then moved to Step 5. Mayank explained why one slow upload request is fragile, what Redis and Celery each do, and showed the reader and agent worker pools, with a worker killed mid-batch to prove no file is lost. After a break he showed a home-made architecture monitor, then Step 6: an agent that explains findings in plain words and a role-and-amount gate that returns 403 for a junior role. Step 7 added structured logs, metrics, Flower, Prometheus and Grafana, with LangSmith shown only as traces from an earlier run. The last hour was open questions from students on monitoring tools, git branches, the main architecture, GCP billing and Redis recovery.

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
| [00:01:54](../transcripts/2026-11-22.vtt#L74) | Recap and project already live on GKE | Mayank shows the project running on Kubernetes Engine and says LangGraph starts next weekend, after the project finishes. |
| [00:06:40](../transcripts/2026-11-22.vtt#L269) | Why Step 5: month-end backlog | Thousands of papers in one request will not work, and making the request faster does not make it fail-proof. |
| [00:09:42](../transcripts/2026-11-22.vtt#L394) | What Redis is and why not Postgres | Redis is an in-memory list used as a broker; a crash becomes a timeout, with a 20 second visibility timeout in the demo. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | Switch to the Step 5 branch | git switch to the step branch, then a look at the Redis service in Docker Compose and the broker URL read from settings. |
| [00:22:14](../transcripts/2026-11-22.vtt#L919) | Redis versus Kafka, SQS, Pub/Sub | A live search compares Redis and Kafka and says Kafka would only be better if several systems consumed the upload. |
| [00:31:29](../transcripts/2026-11-22.vtt#L1444) | Celery, worker pools and tasks | Celery runs plain Python tasks from the Redis list; two queues (reader, agent) and two tasks (read one, finalize batch). |
| [00:47:04](../transcripts/2026-11-22.vtt#L2129) | Walk through the read task code | Load the file, split a bundle into child rows, save extractions, and queue finalize only when no file is still queued. |
| [00:53:14](../transcripts/2026-11-22.vtt#L2429) | Run make up and make demo | Containers start, the demo runs in about 3.7 seconds for nine papers, and Flower is mentioned as the Step 7 answer to what is happening. |
| [01:05:46](../transcripts/2026-11-22.vtt#L3069) | Kill-worker command and break | The kill-reader make target is explained, the demo gets messy, and a break starts at 01:07:18. |
| [01:30:21](../transcripts/2026-11-22.vtt#L3544) | Architecture monitor and worker kill demo | A local dashboard shows the Redis queues; the reader worker is killed twice, restarts, and all 51 files are still extracted. |
| [01:39:44](../transcripts/2026-11-22.vtt#L3954) | Step 6: why an agent and a gate | A route is not a decision; an agent writes the plain explanation, code decides, and a role gate controls who may approve. |
| [01:53:43](../transcripts/2026-11-22.vtt#L4629) | Step 6 branch: decide route and 403 gate | The decide-shipment route checks role, decision and amount against the manager approval threshold. |
| [02:04:43](../transcripts/2026-11-22.vtt#L5179) | Step 6 demo | After make reset, the screen shows explanations; an AP executive gets a 403 on a 1.2 million shipment, rejects it, and a finance manager approves. |
| [02:10:50](../transcripts/2026-11-22.vtt#L5509) | Is it stuck or busy? Bridge to Step 7 | No logs, counts or history exist yet; the supervisor can only move a shipment to a stricter route. |
| [02:43:30](../transcripts/2026-11-22.vtt#L7079) | Step 7 demo: Flower, logs, Grafana | Flower shows workers and tasks, make logs shows worker lines, and make monitoring starts Prometheus and Grafana. |
| [03:09:42](../transcripts/2026-11-22.vtt#L8444) | Open questions begin | Students ask for monitoring tools to be re-explained, then ask about git branches, alerts, MLflow, the main architecture, GCP billing, Terraform and Redis recovery. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:28](../transcripts/2026-11-22.vtt#L144) | CrossExam running on Google Kubernetes Engine | not in the repo | Shown in the GCP console as proof the project is live; no link shared, the instructor will share it later after disabling his key. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | CrossExam project repo, one branch per step | [github.com](https://github.com/mayank953/crossexam-project) | Branches are switched with git switch (build/step-5-queue, step-6-agents-approval, step-7-see-inside); main holds the full app. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | Docker Compose with Redis and workers | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/docker-compose.yml) | Shows the Redis service and the separate worker-reader and worker-agent containers. |
| [00:17:39](../transcripts/2026-11-22.vtt#L719) | Celery app configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/celery_app.py) | Broker URL, the 20 second visibility timeout and the two queues. |
| [00:16:00](../transcripts/2026-11-22.vtt#L659) | Step 5 API (create batch) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/api.py) | Saves the upload to Postgres, queues one message per file and returns at once. |
| [00:33:03](../transcripts/2026-11-22.vtt#L1504) | Step 5 tasks (read one, finalize batch) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/ladder/step5/tasks.py) | Walked through in order: read, split into child rows, save extractions, queue finalize once. |
| [00:12:54](../transcripts/2026-11-22.vtt#L534) | Settings with Redis URL | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/app/config.py) | The instructor calls it settings.py; the Redis URL is read from here for Celery. |
| [00:40:52](../transcripts/2026-11-22.vtt#L1874) | Per-step walkthrough file | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-5-queue/STEP.md) | Pointed to as the written explanation of each step, which learners must read. |
| [00:53:14](../transcripts/2026-11-22.vtt#L2429) | Makefile targets (up, demo, kill-reader, reset, logs) | [github.com](https://github.com/mayank953/crossexam-project/tree/build/step-5-queue/Makefile) | Used to start the stack, run the demo and kill the reader worker. |
| [00:22:14](../transcripts/2026-11-22.vtt#L919) | Redis versus Kafka web search | not in the repo | Searched live and read aloud; no URL was given. |
| [00:40:52](../transcripts/2026-11-22.vtt#L1874) | Celery official website | not in the repo | Opened to show supported brokers, concurrency and serialization; no URL spoken. |
| [01:25:28](../transcripts/2026-11-22.vtt#L3414) | Architecture monitor dashboard (local helper) | not in the repo | Home-made page showing Redis queues and workers; not in the repo yet, to be added later. |
| [01:20:53](../transcripts/2026-11-22.vtt#L3214) | DSA course on queues | not in the repo | Mentioned as free background on the queue data structure; link shared in chat, not spoken. |
| [01:53:43](../transcripts/2026-11-22.vtt#L4629) | Step 6 API with decide route | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/api.py) | Role, decision and amount checks, 403 for a role below finance manager, and an audit row. |
| [02:13:55](../transcripts/2026-11-22.vtt#L5654) | Step 6 supervisor (stricter route) | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/ladder/step6/supervisor.py) | Shown to prove the agent can only move a shipment to a stricter route than the code route. |
| [02:06:14](../transcripts/2026-11-22.vtt#L5244) | LLM provider selection | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-6-agents-approval/app/agents/llm.py) | Shows the chat model can be OpenAI, Vertex, Gemini or a fake model. |
| [02:32:34](../transcripts/2026-11-22.vtt#L6574) | Step 7 tasks with logging and metrics | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/ladder/step7/tasks.py) | Each task binds batch, document and file name to the log and records counts and duration. |
| [02:32:34](../transcripts/2026-11-22.vtt#L6574) | Metrics definitions | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/app/observability/metrics.py) | Metric names that Prometheus scrapes and Grafana draws. |
| [02:50:00](../transcripts/2026-11-22.vtt#L7364) | Prometheus and Grafana configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/build/step-7-see-inside/monitoring/prometheus.yml) | Started with make monitoring; the Grafana dashboard is under monitoring/grafana/dashboards/crossexam.json. |
| [02:43:30](../transcripts/2026-11-22.vtt#L7079) | Flower (Celery dashboard) | not in the repo | Showed online workers, queues and each task with its runtime. |
| [02:23:09](../transcripts/2026-11-22.vtt#L6064) | LangSmith traces | not in the repo | Traces from a run on his cloud copy, not from the step branch; shown again at 03:59:35 with prompt, tokens and cost. |
| [03:54:15](../transcripts/2026-11-22.vtt#L11499) | Full architecture on the main branch | not in the repo | Dashboard or diagram of web server, FastAPI, Celery, agents, middleware, cloud tracing and Terraform; exact file not identified. |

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
- [02:35:35](../transcripts/2026-11-22.vtt#L6724) **Do we need to master Prometheus and Grafana?** Basic knowledge is enough for beginners; people with many years of experience should know them.
- [03:23:20](../transcripts/2026-11-22.vtt#L9414) **Are Celery and Redis linked, and is Celery a scheduler?** Redis holds the tasks and Celery is the worker that picks them up one by one and runs the whole chain; it is not a scheduler.
- [03:27:23](../transcripts/2026-11-22.vtt#L9719) **Is OpenTelemetry the same as Prometheus, and does it cover LLM calls and cost?** They are related but different. LangSmith, MLflow and cloud tools track LLM cost by default; with Prometheus you must write the cost logic yourself.
- [03:41:06](../transcripts/2026-11-22.vtt#L10674) **How should the step branches be used: ten repos?** Clone the repo once and use git switch between branches; do not make ten folders.
- [03:47:35](../transcripts/2026-11-22.vtt#L11064) **How are Grafana alerts set?** Alerts fire on a condition, such as many items waiting, and can notify by email or Slack; the instructor did not set them up and suggested asking an AI for the steps.
- [03:35:08](../transcripts/2026-11-22.vtt#L10229) **Grafana and Prometheus open but show no data in Step 7. Why?** The Step 7 API never set the gauges the dashboard reads; a fix was added to the Step 7 branch and learners should git pull.
- [04:06:22](../transcripts/2026-11-22.vtt#L12269) **Will the Gemini platform upgrade in GCP be charged?** Free credits no longer apply to it; keep billing safe by removing the auto-pay payment method.
- [04:13:19](../transcripts/2026-11-22.vtt#L12654) **What if Redis itself goes down? Do we need clustering?** Memory tasks may be lost, but the status stays in Postgres, so unfinished work is read again on restart.

## Assignments

- Revise and run the Step 5, 6 and 7 branches and read the code and STEP.md in each.
- Have a GCP free-trial account ready for the cloud class next Saturday.
- Read about Redis versus Kafka and about Celery brokers.
- Try to be able to explain at least half of the project in depth for interviews.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [04:15:50](../transcripts/2026-11-22.vtt#L12844) | Notes were compiled from the first 3 hours and leave out the post-class question session. | The class runs to 04:15:50 and from 03:09:42 holds a long question session: the four monitoring tools re-explained, how Grafana gets its numbers, git branch use, alerts, MLflow, the main architecture, GCP billing, Terraform and Redis recovery. None of this is in the notes. |
| [02:51:31](../transcripts/2026-11-22.vtt#L7429) | After make monitoring and make demo, the Grafana panels filled with documents per minute, P95, shipments routed and status. | At first the panels were empty and Mayank said they would fill on main. They filled later (03:00:45 to 03:02:19). A student still saw empty panels at 03:35:08 and a fix to the Step 7 branch was pushed at 03:38:11 because the API never set the gauges. |
| [03:15:40](../transcripts/2026-11-22.vtt#L8909) | Mayank showed LangSmith traces from an earlier run of the project. | He was unsure where the traces came from, then concluded they came from his cloud copy running on GCP (03:16:28), not from the step branch being demoed. |
| [00:53:14](../transcripts/2026-11-22.vtt#L2429) | The step commands were make up then make demo, with logs and kill-reader shown on the Step 5 stack. | The first kill-reader attempt at 01:05:46 did not work cleanly and a break followed; the kill demo that worked was done on the home-made architecture monitor at 01:32:00 to 01:37:00. |
| [03:54:15](../transcripts/2026-11-22.vtt#L11499) | Main architecture is only mentioned as having the full multi-agent stack and middleware. | Mayank walked through the main-branch architecture: web server, FastAPI, cron jobs, reader and agent queues, Celery, agents, middleware, Cloud Trace, Cloud Logging, Terraform and Kubernetes, with Grafana local only. |
| [04:09:49](../transcripts/2026-11-22.vtt#L12464) | No mention of certification content. | A student asked about the Claude certification courses being revamped; Mayank said he will update the existing course after the syllabus changes. |

## About the recording

- Recording starts at 00:00:20 and ends at the close of class at 04:15:50; the notes call it about 3 hours.
- Speech to text is noisy: Celery is often written as 'salary', Redis as 'Reddy', LangSmith as 'Landsmith', and several sentences are garbled.
- A break runs from about 01:07:18 to 01:20:53, with no teaching.
- Roughly 00:59 to 01:04 is spent trying to split the terminal, with little teaching content.
- Students are tagged only from 03:09:42; earlier doubts appear inside the instructor's lines without a tag.
- File names are mis-transcribed (for example task.py, celeryapp.py); repo paths were taken from the branch file lists.

---

← [Class 36: CrossExam: validate, group, match, then API + DB + screen](../classes/2026-11-21-crossexam-validate-group-match-then-api-db.md) · [All classes](../classes/README.md) · [Class 38: CrossExam: LangSmith tracing and live GCP deployment](../classes/2026-11-28-crossexam-langsmith-tracing-and-live-gcp.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
