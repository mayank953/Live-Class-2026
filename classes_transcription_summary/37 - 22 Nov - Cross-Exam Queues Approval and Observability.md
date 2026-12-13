# 🏗️ Class: Cross-Exam Project — Making It Fail-Proof (Redis + Celery), Role-Gated Approval Agent & Observability
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 22 November 2026

---

## 📰 Quick Updates
- 🔁 **Still on the Cross-Exam project.** Today covered **Steps 5, 6 and 7** of the step-by-step branches. LangGraph starts from **next weekend**. The project itself wraps up in the next class, because a few extra **FDE** (Forward Deployed Engineer) slides and the cloud part are still to come.
- ☁️ **The project is already live on GCP.** Mayank showed it running on **GKE** (Google Kubernetes Engine), with storage, app errors and everything else. The link will be shared **after he disables his key**. The next class moves the project to the cloud, so everyone's GCP free-trial account should be ready.
- 🧑‍💼 **FDE angle.** Mayank was explicit that the project is being taught as an FDE would meet it: the interview angle and the *why* behind every technology matter more than the tool names. He said he did not add Redis or Celery "for the sake of it": the story of the project creates the need for them, as it would in real life.
- 📚 **Effort expected from learners.** The code has been available for about two weeks, and each step branch has its own explanation file. Mayank repeated that he will not go line by line in class. Learners must read and run the code themselves.
- 🎥 **Portal note.** The class links for yesterday and today were missing on the learning portal, and the notification emails make it hard to tell which class is which. Mayank said he would raise it with the platform team.
- 🧪 **Demo hiccups.** A combined `make up` + `make demo` run errored on Mayank's machine (he suspected a Mac-specific issue); running the two commands separately worked. A custom *architecture monitor* dashboard shown during the Step 5 demo is a local helper and **not yet in the repo**; Mayank will add it.

---
## Resources for the class
- **Project repo, one branch per step:** `step 5` (Redis + Celery), `step 6` (approval agent), `step 7` (observability), `main` (the complete application with the full multi-agent stack and middleware)
- **Per-step walkthrough file** in each branch (it explains the goal of the step, what changed, and common doubts), plus the repo README with run instructions
- **Celery's official website:** brokers, concurrency, serialization and features
- **A "Redis vs Kafka" comparison** (searched live in class); also worth reading: Amazon SQS, Google Pub/Sub, RabbitMQ and Dragonfly as alternatives
- **Tools shown:** Flower (Celery dashboard), Prometheus, Grafana, LangSmith (for tracing)
- *(Optional) a DSA course on queues: the queue data structure is the base for understanding Redis and Kafka*

---

## 🧭 Where We Are: The Cross-Exam Project, Steps 4 → 7

For context from earlier classes: the system reads uploaded paper documents (invoices, lorry receipts and so on) using vision models, then runs a pipeline of **read → split → fill → check → group → match**. It groups papers into shipments, matches them against master data and routes each shipment (for example auto-approved, investigate, or needs human review).

Step 4 ended with a working system: an API, a screen and the correct answers, running on `localhost:8010`. Today the project grows in three directions:

```mermaid
flowchart LR
    S4["✅ Step 4<br/>API + screen<br/>(correct, but fragile)"] --> S5["⚙️ Step 5<br/>Redis + Celery<br/>fail-proof queueing"]
    S5 --> S6["🧠 Step 6<br/>Agent explains +<br/>role-gated approval"]
    S6 --> S7["📊 Step 7<br/>Logs, metrics, Flower,<br/>Prometheus, Grafana"]
    S7 --> CL["☁️ Next class<br/>Cloud: GKE, auto-scaling,<br/>Terraform"]

    style S5 fill:#6366f1,color:#fff
    style S6 fill:#f59e0b,color:#fff
    style S7 fill:#22c55e,color:#fff
```

| Step | The problem it answers | What it adds | What it deliberately does *not* add |
|---|---|---|---|
| **5** | "What happens when thousands of papers arrive at month-end?" | Redis queue, Celery worker pools, crash-safe redelivery | No agent deciding routes yet; no way to see queue depth |
| **6** | "Show me why, and show me who is allowed to say yes." | An explaining agent, a role-gated approve/reject, an audit row | The full 5-agent stack and safety middleware (those live in `main`) |
| **7** | "Is it stuck, or just busy? I need a number, not a guess." | Structured logs, Prometheus metrics, Flower, optional Grafana | LangSmith needs its own key; OpenTelemetry tracing was not run |

Each step's port moves up by one so several steps can run side by side: Step 4 on `8010`, Step 5 on `8011`, Step 6 on `8012`, Step 7 on `8013`.

---

## ⚙️ Step 5: Why Queues, and What Redis and Celery Each Do

### The Problem: A Single Request Doing All the Work

In Step 4, one upload request does everything (read, split, fill, check, group and match) before the browser gets a response. Nine papers already take a few seconds (about **3.7 seconds** in the run shown). A real month-end backlog is **thousands of papers**, and holding that inside one request causes three problems:

- A restart in the middle of an upload **loses unsaved work**.
- Making the request *faster* does not help. Even at 1 second for nine papers, a thousand papers will not be instant, and the queueing still happens, only invisibly in the browser or inside the code, with no safety net.
- Nothing about that hidden queue is saved, so nothing is fail-proof.

Mayank's one-line summary: **Step 4 got the API, the screen and the answers right; Step 5 makes sure it doesn't fail.** It also frames the first FDE question to ask a client: *"How many papers arrive in a real month-end backlog, and how fast must they clear?"* From 3.7 seconds for 9 papers one can estimate what a thousand would take.

### The New Request Path

```mermaid
flowchart LR
    U["📤 Browser<br/>upload N files"] --> API["⚡ API = producer<br/>save upload to Postgres<br/>then add 1 message per file"]
    API -->|"returns in milliseconds"| U
    API --> R[("🟥 Redis<br/>reader queue<br/>a plain list in RAM")]
    R --> WR["👷 worker-reader pool<br/>up to 4 files at once"]
    WR --> PG[("🐘 Postgres<br/>extraction rows,<br/>child documents")]
    WR -->|"last file in the batch<br/>(0 still queued)"| AQ[("🟥 Redis<br/>agent queue")]
    AQ --> WA["🧩 worker-agent<br/>group + match<br/>(once per batch)"]
    WA --> PG

    style R fill:#fecaca,stroke:#ef4444
    style AQ fill:#fecaca,stroke:#ef4444
    style WR fill:#6366f1,color:#fff
    style WA fill:#f59e0b,color:#fff
```

The API now behaves as a **producer**. Posting a batch saves the upload to Postgres, adds **one message to Redis naming the file**, and returns immediately. It **never waits for the file to be read**. This asynchronous style is why the upload call now returns in milliseconds where Step 4 took seconds.

### Redis: A Message Broker, Not a Database

- **What it is here:** an in-memory store used as a **message broker**. It is a list that a producer adds to and that a pool of workers takes from. This **producer–consumer architecture** is the backbone of Redis-style applications.
- **Why not just use Postgres?** Redis is fast because it has *no disk and no SQL*: just a list held in RAM. Reading from and updating a database for every queue operation is slow, and pushing queue traffic into a disk-backed database "most of the time doesn't make sense."
- **A list of small messages, nothing more.** Redis never reads a paper or decides a route. It only holds messages that say a file is waiting.
- **It is temporary.** Redis is memory-based, not persistent storage. **Postgres holds the state** (which batches exist, which uploads are queued, in progress or done), and the API writes to Postgres **before** the task is ever sent. The code comment says to queue *only after the commit*. (A crash in that narrow window would leave a queued row with no task. Step 7's queue view makes that visible.)
- **Where it lives:** the `docker-compose.yml` Redis service (a `redis:7-alpine` image; the slide lists port 6380, while the default Redis URL in `settings.py` is `redis://localhost:6379/0`), and the broker URL that `celery_app.py` reads from settings.
- **Free locally.** Redis can run in your own Docker Compose or on a cloud service. Here it simply runs as part of the application, the same way on the cloud as on a laptop, next to Postgres with pgvector.

> 💡 Mayank's aside: if Redis or Kafka feels hard, remember that the base of both is the **queue** data structure.

### Redis vs Kafka (and the Other Message Systems)

Mayank searched this live. The question to answer is *what do you need the system to do*:

| | **Redis** | **Kafka** |
|---|---|---|
| **What it is** | In-memory data store for ultra-low-latency access, caching and lightweight real-time messaging | Distributed event-streaming platform for high throughput, durable log storage and replayable event pipelines |
| **Good when** | Speed matters most, a fire-and-forget style is fine, data volume per message is small, some loss is tolerable | You need reliability, a copy of messages even after consumption, huge data volumes, or **multiple systems** consuming the same events |
| **Memory model** | Memory-based | Not memory-based, so slower for this use |

- **Why Redis here:** the upload goes to a *single* system, and speed matters. Kafka would be overkill and would take a speed hit, and you would also need to build something that pulls from Kafka. Redis plus Celery pushes work directly.
- **If the upload had fed multiple downstream systems,** Kafka would have been the better choice.
- Amazon SQS and Google Pub/Sub (publisher–subscriber) sit in the same family as Kafka. Dragonfly is another alternative. Mayank's own experience: Redis is the most commonly used in terms of reliability.
- Typically teams use Redis for caching and a Kafka-like system for pub/sub messaging. Here Redis is the broker, and **Postgres tracks what has been acted on**.

---

## 🧱 Celery: The Workers That Take Jobs Off the List

Redis only holds messages; it does not run anything. **Celery** is the Python task queue that does the work: a pool of worker processes pulls jobs off Redis and runs a real Python function for each one **in parallel**. Without Celery, you would have to build the part that picks messages from Redis, marks them done and processes them in parallel yourself.

- **A pool, not one worker.** Several processes read from the same list. Four workers means **four files read at once**, not one at a time. (The pool can be run with many more.)
- **A task is a plain Python function** decorated with `@celery_app.task`. Nothing exotic.
- **Brokers Celery supports:** RabbitMQ, Redis, Amazon SQS and more. Serialization here is JSON.
- **Celery vs a load balancer:** different things. Celery distributes *tasks* at the Python level. A load balancer distributes *traffic* across servers.
- **Internally managed:** Celery handles tasks being picked up by different workers in parallel.

### Two Queues, Two Worker Pools, Two Tasks

```mermaid
flowchart TD
    subgraph Q["🟥 Two Redis queues"]
        QR["reader queue<br/>files waiting to be read"]
        QA["agent queue<br/>batches waiting to be<br/>grouped and matched"]
    end
    subgraph W["👷 Two worker pools (separate containers)"]
        WR["worker-reader"]
        WA["worker-agent"]
    end
    subgraph T["🧩 Two tasks (in tasks file)"]
        T1["read_one(file_id)<br/>once per file"]
        T2["finalize_batch(batch_id)<br/>once per batch"]
    end
    QR --> WR --> T1
    QA --> WA --> T2
    T1 -->|"last file in the batch"| QA

    style T1 fill:#6366f1,color:#fff
    style T2 fill:#f59e0b,color:#fff
```

| Piece | Job |
|---|---|
| **Reader queue** | Holds files waiting to be read |
| **Agent queue** | Holds batches waiting to be grouped and matched |
| **`worker-reader`** | Runs `read_one`. Four files in parallel |
| **`worker-agent`** | Runs `finalize_batch`. (It is called "agent" because the agent-style work lands here in later steps; **no new agents exist in Step 5**) |
| **`read_one(file_id)`** | One file, one task. Reads it exactly as Step 3 did, saves the result |
| **`finalize_batch(batch_id)`** | Groups the batch's papers into shipments, matches each one, writes shipment and pack rows |

### What `read_one` Does, Piece by Piece

1. **Read the file.** Open a DB session scope, fetch the document and load the file bytes from storage via the path saved at upload time (storage can be swapped for S3 or any bucket; here it is a file path).
2. **Run Step 3 unchanged:** read, split, fill, check. *Nothing about the reading logic changes.* Only where the code runs changes: in a worker, not in a request.
3. **One paper or several?**
   - If one paper, the document itself is the target and its status is `extracted`.
   - If a **bundle**, it is split. The parent is marked `split` (terminal for the parent itself) and **each paper becomes its own child document row** with its own storage path and `extracted` status.
   - The schema already had a parent/child rule (`split` status, document parent ID). Step 4 never needed it because everything stayed in one request's memory. A worker has nothing to hold it in except the database.
4. **Save every paper.** Each paper's filled form becomes one extraction row attached to its own document, so anything that goes wrong can be picked up again from the database.
5. **The "last one" check.** Count how many documents in this batch are *still queued*. **Only when none are left** does this task queue `finalize_batch`, so it runs **once per batch, never once per file**, even though many files may finish at almost the same instant. (In the demo, 9 files produced exactly one `finalize_batch`.)

### Celery Configuration (Illustrative Shape)

```python
# Illustrative shape reconstructed from what was described in class.
# Check celery_app.py in the Step 5 branch for the exact code.
celery_app = Celery("crossexam", broker=settings.redis_url)

celery_app.conf.update(
    task_acks_late=True,                 # a task leaves the queue only AFTER it finishes
    task_reject_on_worker_lost=True,     # a killed worker's task is redelivered
    task_ignore_result=True,             # results live in Postgres, not in the broker
    broker_transport_options={"visibility_timeout": 20},   # demo value; default is 3600 s
    task_serializer="json",
    timezone="UTC",
)
# two queues, two worker pools:  reader  and  agent
```

### Why a Crash Is a Timeout, Not a Loss

This is the most important idea in the step. A message is **removed from the queue only after the task finishes** (late acknowledgement). If a worker or container is killed mid-task:

1. The message was marked *in progress* but never acknowledged.
2. After the **visibility timeout** it **reappears on the list** and another (or the restarted) worker picks it up.
3. The timeout is **20 seconds in the demo** (so the effect is quick to see) and **3600 seconds by default**.

```mermaid
flowchart LR
    A["📥 Worker takes a message<br/>(marked in progress)"] --> B["💥 Worker killed mid-task"]
    B --> C["⏳ Never acknowledged"]
    C --> D["🔁 After visibility timeout<br/>message returns to the list"]
    D --> E["✅ Another worker finishes it<br/>no file lost"]

    style B fill:#fecaca,stroke:#ef4444
    style E fill:#dcfce7,stroke:#22c55e
```

**What Step 5 deliberately does not do:** no agent deciding the route yet (Step 6) and no way to see the depth of the queue (Step 7). The match engine from Step 3/4 still makes every decision. The logic is untouched; the system is just more fail-proof.

---

## 🧪 Step 5 Live: Running It and Killing a Worker

### Commands Used

```bash
git switch <step-5-branch>      # switch the whole codebase to the step's branch
make up                         # docker compose build + start: Postgres, Redis, API, workers
make demo                       # runs the seed/demo script against the running API
make logs                       # tail the reader and agent worker logs
make kill-reader                # kill the reader worker container mid-batch  (target name as heard in class)
make down                       # stop everything
make reset                      # wipe containers and the database, then start clean
```

Practical gotchas Mayank pointed out:
- **Stop the previous step's containers first.** The app running on screen was the *previous branch's*; start the intended branch so the right code is live.
- If a combined `make up` + `make demo` errors out (it did on Mayank's Mac), run **`make up` first, then `make demo`**.
- If runs get into a strange state, **`make reset`**, then `make up`, then `make demo`.

### What the Demo Showed

- **For the end user nothing changes.** Same upload screen, same shipments, same results. All of the change is in the back end. (A finance manager would not notice Step 5 at all, while the tech team would be delighted.)
- **Instant response.** Selecting several files and clicking *Upload and Process* returns at once. Four selected files create four upload requests, which become four messages.
- **Mayank's custom architecture monitor** (a local helper, not in the repo yet) showed the Redis reader and agent queues and the workers. He added a 2–3 second delay per file so the movement was visible, since the real system is far too fast to watch. Uploading a set of files, the monitor showed *42 new, 9 already seen* (duplicates are skipped), and the queue counting down step by step.
- **Killing the reader worker mid-batch:** Mayank ran the kill command while about 15 files were still queued. The container went from *running* to *exited* and came back to *running*; the remaining files were then read, **nothing was lost**, and he could click again and kill it a second time with the same result.
- **Then the agent worker took over:** once all files were read, `finalize_batch` ran on the agent queue and grouped and matched them, producing the shipments.
- Everything also kept working while Mayank could do other things: the upload call never blocked him.

> ⚠️ Mayank's reminder: the system is very fast, so it is hard to *see*. The real answer to "what is it doing right now?" is the monitoring in Step 7. He was clear that he was demonstrating the queueing concepts through a self-made dashboard, not the official tooling.

### What Step 5 Still Gets Wrong (the Bridge to Step 6)

For the finance manager, the shipments page looks the same, and "needs review" means only "a human should look":
- Nothing explains *why*.
- Nothing stops **anyone** from approving **any amount**.
- There is **no record of who decided**.

*"Finding a problem and deciding what to do next are two different jobs. Step 5 only did the first, in a scalable and fail-proof manner."*

---

## 🧠 Step 6: An Agent That Explains, and a Gate That Decides Who May Approve

### Why an Agent and Not a Bigger `if` Statement?

The match engine already identifies the exact problem: the price, the quantity, the mismatched numbers. What it **cannot** do is write that up for a non-technical reviewer in one readable paragraph. **That is a language task, not a code task**, and no amount of code does it well. So an LLM agent is the right tool here, and with LLMs the system can also write things like emails in plain words.

### The Design: Three Rules

```mermaid
flowchart TD
    M["⚙️ Match engine (Step 3, unchanged)<br/>decides the route"] --> D{"Route?"}
    D -->|"auto-approved"| OK["✅ No agent call<br/>nothing to explain"]
    D -->|"needs a person"| AG["🧠 Agent explains the findings<br/>(structured output)"]
    AG --> ST["🔒 Stricter-route check<br/>agent may only TIGHTEN the route,<br/>never loosen it"]
    ST --> HU["🙋 Person decides<br/>role-gated approve / reject"]
    HU --> AU["📒 Audit row<br/>who, what, when"]

    style AG fill:#f59e0b,color:#fff
    style ST fill:#6366f1,color:#fff
    style OK fill:#dcfce7,stroke:#22c55e
```

1. **An agent can only explain.** A real LLM call (Gemini here) returns *structured output* and **explains; it cannot select or decide**.
2. **Code wins the ties.** The agent's route is compared with the code route: *if the agent's route is stricter, use it; otherwise the code route stands.* It can only ever move a shipment to a **stricter** route, **never a looser one**. Mayank answered the question "could the agent ever override the match engine and let something through?" with a firm **never**. (See the supervisor logic and `match` code in the Step 6 branch.)
3. **A real gate.** The person approving is checked by role, with a simple button in the UI.

What is **not** added: the **full 5-agent stack and safety middleware**. The `main` branch has the full set of agents (five to seven of them under its agents folder) and the middleware; the step branches deliberately add only a slice so nothing gets unnecessarily complex.

### The New API Routes and the Approval Gate

New routes in the API: create a batch, list batches, list shipments, get a shipment, and **decide a shipment**. The decide route performs these checks in order:

1. The shipment exists, the **role is valid**, and the **decision is `approve` or `reject`**.
2. **The gate:** if the decision is *approve* **and** the shipment's payable amount is above the **manager-approval threshold** (a value in settings, in INR) **and** the caller's role is below a finance manager, return **403: this role may not approve; it needs a finance manager**.
3. **Record it either way:** write the shipment's new status **and a review-action row** (the audit trail of who decided what).

```python
# Illustrative shape of the gate, reconstructed from the walkthrough.
# See the decide-shipment route in the Step 6 branch for the exact code.
if decision not in ("approve", "reject"):      # not something we handle
    raise HTTPException(...)
if decision == "approve" \
        and shipment.payable_amount > settings.manager_approval_threshold_inr \
        and role_rank(role) < role_rank("finance_manager"):
    raise HTTPException(status_code=403,
        detail="This role may not approve above the threshold; needs a finance manager")
# record: new shipment status + a review-action row (actor, role, decision)
```

**The real-world logic:** in a company, each role has an approval limit. A manager may approve up to some amount; a CEO or CFO can approve anything. Mayank pointed out that people often *assume* they can approve; the **system** must enforce it rather than trusting the person. The thresholds sit in settings and could come from a database per role.

> ✅ **Rejection costs nothing; approval costs money.** That is why the gate sits on approval. Mayank also noted the risk of someone approving unnecessarily or corruptly, which is exactly why every decision leaves an audit record.

### Step 6 Live

- **Setup:** `git switch` to the Step 6 branch, then `make up` and `make demo` (now on `localhost:8012`). When a stale state caused empty screens, **`make reset` → `make up` → `make demo`** cleaned it.
- **The screen:** same page and same API call as before, with a **role drop-down and Approve/Reject buttons** and an explanation per shipment.
- **403 vs 200:** approving as an **AP executive** returned a **403**; approving as a **finance manager** succeeded (status became approved, which means the biller was contacted or a debit note raised).
- **Large shipment:** a shipment of about **1.2 million** was above the 500K limit, so the AP executive was blocked from approving it. **Rejecting** it as the AP executive worked (*"AP executive rejected the shipment"*).
- **Clean shipment:** a shipment with no concerns was **auto-approved**, with no agent call and nothing to do.
- **The explanation reads in plain language.** Earlier output said things like "quantity mismatch, short shipment." Now it reads like *SKU billed 250 cartons, warehouse received fewer, transport carried …*, so the person can actually take the call.
- **The UI is just the API.** The Approve button calls the same `POST /shipments/{id}/decide` endpoint you can try in the API docs page, passing the actor and role. Everything the front end does is these API calls.
- **LLM choice is configurable.** The agent's model comes from config (OpenAI, Vertex, Gemini, or even a fake model for tests). Gemini was used because the app is going to the cloud and Vertex AI works with it directly; swapping to OpenAI is a small change you can ask any coding agent to make. The agent uses LangChain's agent creation, with an **agent context** and a **response format**.
- **Cost:** the demo uses vision models. About **₹40 for all of the repeated reruns that day**, versus roughly **₹10–13 from scratch** for one clean run.

### What Is Still Missing (the Bridge to Step 7)

> *"Is it stuck, or is it just busy? I need a number, not a guess."*

Even though the application works well, it has no logs, no tracking, no history. Nothing says which paper is where, how many are queued, or what a worker did. "Busy" and "stuck" look exactly the same. The page still does not show who approved. The **monitoring and observability** of Step 7 closes that gap, and these questions come from different people on a real engagement. Mayank stressed this is the **FDE** reality: a continuous conversation with different teams and points of contact.

---

## 📊 Step 7: Seeing Inside the System

### Who Needs What

- A **non-technical person** does not care what is happening inside.
- The **IT lead** will ask exactly that. As an FDE, **choose your depth by who you are talking to**: for the IT lead you can go technical (Flower, Celery, Redis, Grafana); for others, stay functional.

Everything since Step 5 was invisible by design. A queue had to exist before there was anything to see. Now that two worker pools do real work out of sight, Step 7 closes the gap.

### The Observability Stack

```mermaid
flowchart LR
    subgraph APP["Running system"]
        API["⚡ API process"]
        WR["👷 worker-reader"]
        WA["🧩 worker-agent"]
    end
    API --> PM["📈 Prometheus<br/>scrapes metrics"]
    WR --> PM
    WA --> PM
    PM --> GF["📊 Grafana<br/>dashboards (opt-in)"]
    WR --> LG["📜 Structured logs<br/>make logs"]
    WA --> LG
    CE["🌸 Flower<br/>talks to Celery directly"] --- WR
    CE --- WA
    LS["🔭 LangSmith<br/>agent tracing (optional,<br/>needs its own key)"] -.-> WA

    style GF fill:#f59e0b,color:#fff
    style CE fill:#6366f1,color:#fff
    style LS fill:#e5e7eb,stroke:#9ca3af
```

| Tool / piece | What it gives you | Notes |
|---|---|---|
| **Structured logs** | Every task binds its **batch ID, document ID and file name** to the logger before doing anything | Read with `make logs`. Code-level logs beyond Celery's own you add yourself |
| **Metrics (Prometheus format)** | Documents processed (by status), shipments routed (by route), task duration | Recorded when each task ends |
| **Flower** | Every task, its state, the workers and the runtime. Directly connected to Celery | Started by default in this step |
| **Prometheus + Grafana** | Time-series metrics and dashboards | **Opt-in** (`make monitoring`). The Grafana download is heavy, so it is not pulled by default, and it is not used on the cloud (Google Cloud's own tools are used there) |
| **LangSmith** | Traces for agents: call counts, success, latency, error rate, LLM calls and cost | Needs its own key. Off by default (a settings flag); present in `main` and covered again with LangGraph |
| **OpenTelemetry tracing** | Optional extra tracing | Not run in this step |

Mayank's guidance on choosing: **LangSmith is very good for agents; Prometheus and Grafana are the go-to for APIs.** Prometheus and Grafana were around long before AI agents. They are what monitoring has always used and now they are expanding to include agents too.

### Two Places to Look, on Purpose

The **API and each worker are separate processes, each with its own metrics**, and Prometheus can scrape both. The API's own metrics show almost nothing because the real work happens in the workers, so API-level monitoring and logging have to be added separately.

### Building the Metrics, Piece by Piece (in `task.py` of the Step 7 branch)

- **`read_one`:** clear and bind the batch ID, document ID and file name to the logger → run inside a session scope → read the papers → count **each paper by status** and record **how long the task took**.
- **`finalize_batch`:** bind its own IDs → count the shipments **by the route they were given** → record its own duration.
- Metric names (as described): *documents processed total*, *shipments routed total*, *task duration seconds*.
- **A good habit:** the code sends events and the monitoring tool builds everything from those events, exactly how LangSmith builds a trace from the events your code sends.

### Step 7 Live

```bash
git switch <step-7-branch>
make up            # API now on localhost:8013, with Flower
make monitoring    # additionally starts Prometheus and Grafana
make demo          # run the demo files through
make logs          # see the worker logs
make reset         # wipe everything and restart clean
```

- **Flower:** workers shown online (the reader and agent workers), the queues, and the task list. Each task shows which worker picked it up, the task name, the arguments, when it started and its runtime. The **task UUID** helps connect a task back to the document ID. A *succeeded* counter went up as Mayank ran more uploads (about 228 → 233 over the session).
- **`make logs`:** timestamped lines showing exactly which worker is working on which paper, and a Redis connection line. (Celery also warned about running workers with superuser privilege, which is not recommended.)
- **Prometheus and Grafana:** Grafana's UI has changed recently. After `make monitoring` and a `make demo`, the panels filled with: **documents processed per minute**, **task duration P95 (about 4.75 s for reading)**, **tokens per minute**, **shipments routed** (auto-approve, investigate, human review), and **documents by status** (extracted, split, failed). Re-running the upload made the numbers climb (for example 11 → 15 → 17 documents).
- **Starting from a clean slate** (`make reset`, `make up`, `make monitoring`, then `make demo`) showed the dashboards starting empty and filling in, which is how you should test monitoring step by step.
- **LangSmith:** Mayank showed traces from an earlier run of the project: trace count, success, latency, error rate, the number of LLM calls and their cost.

### Mayank's Advice on Monitoring

- **Don't just look at the dashboard and say "it works."** A number is only useful if you can say whether it is right or wrong, and *why*. For that you must know the internals. You cannot say "I added a LangSmith key" and not know what is happening; be willing to dive into the code.
- **Use prepaid, capped API keys** rather than post-paid ones, so a mistake costs at most the cap (his Gemini key has a $5 limit).
- **In today's world, with agents writing code, monitoring is becoming more important.** AI can also help: paste logs into ChatGPT or Claude and ask them to explain, where earlier you opened many terminals and searched by hand.
- **Prometheus has its own query language** for panels, a little like Datadog. Read about it if you want to build your own panels.
- On the cloud, the same logs and metrics will be read through Google Cloud's tools. That is next class.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Steps 5, 6, 7<br/>Queues, approval agent,<br/>observability"] --> B["☁️ Cloud class<br/>Kubernetes, auto-scaling,<br/>Terraform, GKE"]
    B --> C["🧩 FDE wrap-up<br/>extra slides, interview angle"]
    C --> D["🔜 LangGraph<br/>from next weekend"]

    style B fill:#f59e0b,color:#fff
    style D fill:#22c55e,color:#fff
```

The next class takes the same project to the **cloud**: a presentation on Kubernetes and **auto-scaling**, **Terraform**, and the project ID, region and similar settings. The complete application (`main`) will be run on GKE, with the **full multi-agent stack and middleware**, and Mayank has already run it there. Learners are expected to be able to run it on their own local machine during the week. LangSmith and LangGraph integration come when LangGraph starts.

---

## 🔑 Key Pointers to Remember

- **A faster request is not a fail-proof request.** Queueing still happens, and a restart still loses work. Move the work out of the request into a durable queue.
- **Redis is a list in RAM, used as a broker.** It holds small "file is waiting" messages. Celery runs the work. Postgres holds the state and the results.
- **Producer–consumer** is the backbone: the API produces messages and returns in milliseconds; a pool of workers consumes them in parallel.
- **A crash is a timeout, not a loss.** Late acknowledgement plus redelivery on worker loss means a killed worker's task goes back on the list.
- **Two queues, two worker pools, two tasks:** reader (`read_one`, once per file) and agent (`finalize_batch`, once per batch, queued only by the file that finds zero left).
- **Redis for speed with a single consumer system; Kafka for durable, replayable, multi-consumer streams.** Pub/Sub and SQS belong in the Kafka family of thinking.
- **Celery is not a load balancer.** Celery distributes tasks; a load balancer distributes traffic.
- **Queue only after the commit.** Save to Postgres first, then enqueue.
- **A route is not a decision.** "Needs review" says only that a human should look. The system must say *why* and *who may say yes*.
- **Agents explain; code decides.** The agent may only tighten a route, never loosen it, and the code route wins ties.
- **Approval is gated by role and amount.** Enforce limits in the system, and record every decision in an audit row.
- **Observability = logs + metrics + a task view.** Flower shows the tasks; Prometheus and Grafana show the numbers; LangSmith shows the agent traces.
- **Know your numbers.** Explain *why* a number is what it is; never just trust the dashboard.
- **FDE mindset:** ask the client's real questions (volume, speed, who approves) and match your depth to the person you are talking to.

---

## 💬 Live Q&A Highlights

| Question | Answer |
|---|---|
| Why Redis and not the Postgres we already have? | A database is persistent, disk-based storage and is slow for queue traffic. Updating and pushing to a database for this "doesn't make sense." A memory-based store is far faster. Postgres still holds the state. |
| What if Redis goes down before a worker picks up a batch? | Redis is temporary memory only. State such as which batch exists and which upload is queued or in progress is kept in the database, so the system always knows what has been acted on. |
| Is Kafka an option here? | Yes, but not the best choice: this has a single downstream system, speed matters, and Kafka is not memory-based. It would be better if the upload fed several systems. |
| Is Pub/Sub plus Dataflow the same as Redis plus Celery? | No, the architecture is different. Pub/Sub supports multiple systems. You can use either for similar jobs, but they are not the same. |
| What is Celery's role vs a load balancer? | Celery distributes Python tasks; a load balancer distributes traffic across servers. |
| Why introduce Redis and Celery at the *reading* stage and not after group and match? | With thousands of files you need something to manage the volume, and the main bottleneck is the reading. Matching waits until the last file is read anyway. |
| Is Redis free? | Yes, locally. (Mayank was not sure of the current licensing details.) |
| Do we need a separate Redis in the cloud? | Not here. Redis and Postgres run as part of the application, in Docker Compose and the same way on the cloud. |
| What does the worker-reader vs worker-agent split do? | The reader worker reads files; the agent worker groups and matches finished batches. No new agents exist in Step 5. |
| What if the API crashes after saving the file but before queueing? | The file is committed to Postgres before any task is sent, and the Step 7 queue view makes a "queued row with no task" visible. |
| What if a bundle is incomplete (for example no lorry receipt)? | The system works with what it has. If only the invoice is present, it treats the invoice as the source of truth and matches it against master data. A single file is fine. |
| What if I reload the page during processing? | Nothing is lost; everything lives in the back end. Duplicate files are not processed again ("0 new, 5 already seen"). |
| How much did the API cost? | Around ₹40 that day for all the reruns; about ₹10–13 for a clean run, because vision models are used. |
| Can we use OpenAI instead of Gemini? | Yes. Ask any coding agent to change it. Gemini was chosen for the cloud (Vertex AI). |
| Could the agent override the match engine and let something through? | Never. It can only move a shipment to a stricter route. |
| Can LangSmith work with other frameworks, and will it be covered? | Mayank believes it can (for example with ADK) but has used it with LangChain. It will be covered with LangGraph. |
| Do we need to master Prometheus and Grafana? | If you are new to the field, start with agents; the level taught here is enough. With around 10–15 years of experience, you should know them. Mayank said that debugging a production system's logs earlier in his career built that skill. |
| Which agent frameworks should we know? | Go deep on two or three rather than many. LangChain plus LangGraph in depth is most helpful; ADK if you are in the Google Cloud ecosystem; LlamaIndex suits RAG (a separate project later). |
| Were middlewares discussed in this project? | They are in the main code, not in the step-by-step branches. |
| Roughly what does the GCP deployment cost? | About 0.3 per hour, as stated (the unit was unclear in the recording); full cost details come with the cloud class. |

---

## ✅ Action Items After This Class

- [ ] ☁️ Have your **GCP free-trial account** ready for the cloud class
- [ ] 🔀 `git switch` through the **Step 5, 6 and 7 branches** and run each (`make up`, `make demo`), noting the port each step uses
- [ ] 💥 In Step 5, **kill the reader worker mid-batch** and watch the task return; try changing the visibility timeout and observe the difference
- [ ] 📖 **Read the code:** the tasks file (`read_one`, `finalize_batch`), the Celery config, and the walkthrough file in each branch. Mayank said to go through every file, not just run it
- [ ] 🔐 In Step 6, try approving the same large shipment as an **AP executive** and as a **finance manager**, and find where the 403 is raised
- [ ] 🧠 Find where the agent's route is compared with the code route and convince yourself it can only tighten
- [ ] 📊 Run `make monitoring`, open **Flower, Prometheus and Grafana**, and match a task UUID in Flower to its logged document ID
- [ ] 🗒️ Write down answers to the FDE questions: *How many papers arrive in a real month-end backlog? How fast must they clear? Who may approve what?*
- [ ] 📚 Read a short comparison of **Redis vs Kafka** and of **Celery brokers**, and write one paragraph on when you would pick each
- [ ] 🎯 Aim to be able to explain **at least half** of this project in depth. Mayank said that is enough for a strong interview

---

*📝 Notes compiled from the teaching portion (roughly the first 3 hours) of the 22 November class transcript, "Cross-Exam Project: Redis + Celery, Role-Gated Approval Agent and Observability," Agentic AI 3.0 Specialization, Krish Naik Academy. The post-class question session (which began when Mayank invited raised hands) is not included. Code blocks are illustrative reconstructions of what was described and shown on screen; check the step branches for the exact code.*
