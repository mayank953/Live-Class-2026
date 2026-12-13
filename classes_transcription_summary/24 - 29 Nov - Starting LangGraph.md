# 🕸️ Class: Closing the FDE Lifecycle & Starting LangGraph
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours | **📅 Session:** 29 November 2026
**🧪 Collab Notebook:** [Colab Notebook]( https://github.com/mayank953/Live-Class-2026/blob/main/29th%20Novemeber%20-%20Langraph%20Starts/LangGraph-Notebooks/01-foundations/1.4_project_help_desk.ipynb)

---

## 📰 Quick Updates
- 🏁 **The project is being wrapped up, then LangGraph starts.** The first part of the class closes the deployed cross-exam project from a Forward Deployed Engineer (FDE) point of view. After a short break, the course moves to **LangGraph**.
- 🧹 **Free up your cloud resources.** Some services in this project keep charging even when idle.
- 🌐 **Use the Vercel version of the slides.** The Netlify version was to be updated on Tuesday, 1 December.
- 📓 **LangGraph notebooks** will be added to the main GitHub repository. Mayank said they would arrive by the next day, and to email him if they don't. He expects them to be run before the next class.
- 🖊️ **New teaching tool.** Mayank built his own whiteboard application over about three weeks, with his team's input. It supports drawing, pasted images, icons, dark mode, focus mode, full screen, export and animated diagrams. It was running on localhost.
- 📝 **CV tip:** rename the project before putting it on your CV (Claude or similar can help), so that several learners don't all list "cross-exam".

---
## Resources for the class
- Project slides (Vercel version) and the project GitHub repository (README, `.env` example, appendix, presentations)
- LangGraph official documentation: overview, quickstart and Graph API
- KEDA documentation (Kubernetes Event-Driven Autoscaling)
- LangGraph notebooks (to be shared in the main GitHub repository)
---

## 🧭 Where We Are: Project Done, Now What?

The project has been built, deployed to GCP, wired to CI/CD and set up to scale. For a developer, the job largely ends there. For an FDE it doesn't, and Mayank has described the FDE role as being like a **mini-CTO**.

Today's class covers two things:

1. **Finishing the project:** teardown, cost, and the work that decides whether a deployed system is actually trusted and used.
2. **Starting LangGraph:** why it exists, how it differs from LangChain, and its core building blocks (state, nodes, edges, reducers).

Mayank's view on depth: one project done thoroughly is worth more than piling up frameworks.

---

## ⚙️ Recap: Why KEDA in Kubernetes?

Kubernetes normally scales with the **HPA (Horizontal Pod Autoscaler)**: when resource use crosses a limit (for example, current pods reach about 80%), new pods are spun up. **KEDA** works alongside HPA and can scale on other conditions, such as the **number of events waiting to be processed**.

This matters when load is predictable: month-end here, or a Big Billion Days sale, Amazon Prime Day or New Year. Scaling can be slow and cause hiccups if it only starts once the traffic has arrived, so companies add capacity beforehand.

KEDA is not mandatory. Native HPA can also do autoscaling on GKE.

---

## 🧹 Tearing the Deployment Down

Shutting an application down matters as much as running it. **Cloud SQL, Memorystore, Cloud NAT and the CPU and memory requested by running pods charge you even when idle.**

### Two Ways to Do It

| Option | What happens | When to use it |
|---|---|---|
| **Delete the whole project** | Everything inside is removed with it | Cleanest and safest. Mayank's preference, and what he did |
| **Destroy resources, keep the project** | Terraform and manual deletion remove resources one by one | You want to reuse the project later |

### Option 1: Delete the Project

These can be run from the Cloud Shell terminal in the Google Cloud console:

```bash
gcloud projects describe <PROJECT_ID>    # confirm the ID and state
gcloud projects delete <PROJECT_ID>      # confirm when prompted
gcloud projects describe <PROJECT_ID>    # state should now show "delete requested"

gcloud projects undelete <PROJECT_ID>    # recovery, within 30 days
```

- After **30 days** the project is permanently deleted.
- **The project ID can never be reused** after that.
- If many resources are running, deletion takes time.

### Option 2: Destroy Step by Step

1. Get cluster credentials (`gcloud container clusters get-credentials`).
2. Delete the Kubernetes objects: deployments, cron jobs, ingress.
3. Unlock the database (remove its deletion protection).
4. Run `terraform apply`, then `terraform destroy`, which removes everything Terraform created.
5. Delete what Terraform didn't remove, such as buckets (including the Terraform state bucket), the cluster if anything is left, and other leftovers.

If you need it back, rebuild using the same steps as the original deployment. Importing resources that already exist may be needed (in Mayank's earlier run, some were to be added and a few imported because they were already there).

### Don't Forget: Things Outside the Project

**Deleting the cloud project does not stop GitHub.** The deploy workflow still exists and anyone with access can re-run it. Disable it:

```bash
gh workflow disable deploy.yml
```

Alternatively, turn Actions off entirely from the repository's Actions settings. For any other cleanup commands, Claude, ChatGPT or the AI assistant inside GCP can guide you.

---

## 💰 Real Cost: What the Project Charged

Mayank left a separate copy of the deployment running for about a day (21–22 hours) in a minimal setup, to measure cost.

- **Usage value: about 664** for that run, across all services. This works out to **roughly ₹28,000 for a full month**.
- **Model API calls are not included.** They were billed separately through his Gemini API key.
- Nothing was actually billed because he was on free credits.
- The main items are the **GKE Autopilot cluster and pods, Cloud SQL, Memorystore (Redis) and Cloud NAT**.
- This is a **bare-minimum** figure. A real company system with real load would cost much more.

### Reading the Bill

In GCP, open **Billing → Reports** to see cost broken down by service (Kubernetes Engine, Cloud SQL and so on), along with promotional credits and discounts.

**Monthly bill ≈ cloud charges + model API charges + any other costs.** Moving model calls to **Vertex AI** would bring AI spend inside the same cloud bill, which Mayank considers the better setup.

### Estimate vs. Reality

| | What it tells you |
|---|---|
| **Estimate** | The order of magnitude: tens of thousands of rupees a month, not hundreds and not lakhs |
| **22-hour run with one small batch** | Nothing about month-end load, or a full month of storage and logs |
| **First full week of real use** | Compare again, and replace assumed lines with measured ones |

AI spend can also be broken down **per agent**. This level of cost visibility matters especially now that companies spend heavily on AI, and particularly at startups.

### Model Routing in the Project

The code defines **small, mid and strong** models, chosen through a model-getter function (`get_chat_model`). The assignment is mostly **per agent**: agents known to do heavy work get the strong model.

- You can plug any router into that function, including dynamic routing at runtime. A small "system-one" decision model would be a better router than a small general LLM.
- Mayank **doesn't think it's needed here**: each agent's job is known in advance, so there is nothing to decide at runtime. Route dynamically when you can't tell beforehand how heavy a task will be.

---

## 🚚 After Deployment: Delivered Is Not Just Deployed

A successful deploy proves the system **runs**. It doesn't prove that anyone accepts it, uses it or owns it. Four kinds of work decide that:

```mermaid
flowchart LR
    R["🔬 Research<br/>Is it good enough,<br/>and how do we know?"] --> C["💬 Communication<br/>Who needs to hear what?"]
    C --> P["🎤 Presentation<br/>What are we asking for?"]
    P --> H["🤝 Handling<br/>Who runs it afterwards?"]
    H --> R
```

**Where the project stood:**

| Done | Still open |
|---|---|
| Cloud deployment | A login in front of the screen |
| Problems caught on the demo set | Behaviour at month-end volume |
| AI cost per run | A named owner for each error |
| | Client acceptance |

---

## 🔬 Part 1: Research (It Continues After the Build)

Score the system, find the misses, state the limits, collect the questions only the client can answer, and separate what is **measured**, **assumed** or **open** before repeating any claim.

### Five Measures, Agreed Before Looking at Results

The measures should be fixed in advance. Those discussed were: **problems caught, false alarms, whether a person was needed, AI cost, and time taken.** These give you a **baseline** for every later run.

### Two Real Numbers: Which Do You Quote?

| Run | Planted problems caught |
|---|---|
| Local | **7 of 8** |
| Cloud | **8 of 8** |

**Quote both.** Don't report only the best run, and don't report only the worst. The client's decision to go ahead depends on an accurate picture.

### A Stronger Model Is Not Automatically the Fix

Mayank read the same purchase orders with a cheaper model (Gemini 3.5 Flash-Lite) and a stronger one:

- The stronger model cost **4.3× as much per read** and was **no more correct** on that paper.
- A rare failure is harder to test, so it is more important to **guard against it in code**.
- A rule that **rejects an impossible order number** turns a **silent miss into a visible one**, whichever model is used.

### What the Evidence Does Not Show
- The client is invented.
- There is no real login.
- The sample is very small.
- There is no read-only database role.
- Documents are limited to about 60,000 characters.
- It assumes one invoice per order, though real orders can have several.

### The Right Way to Build Confidence: Run in Parallel

Let the client keep reconciling **manually**, as they do today, and run the system **alongside** on the same data. Compare the results for a couple of month-ends before relying on it.

### Questions Only the Client Can Answer
- How many documents arrive on the busiest day?
- What are the worker limits and the shared rate limit? (These set KEDA's maximum replicas, requests per minute and the cost estimate.)
- Who may approve what?
- Where must the data stay?
- Which system records the payment?
- How wrong is too wrong?
- Who answers an alert at night?

Many of these are asked during requirement gathering. **Revisit them** once the product exists, because they now set concrete values. As a developer you may need the answers. As an FDE **you are the one who chases them**.

### Exercise: Measured, Assumed or Open?

Sort each claim before repeating it. For example:

| Claim | Status discussed |
|---|---|
| The agent pool grew when tasks queued (autoscaling happened, with 28 tasks waiting) | Measured |
| A pod needs about 3 vCPU | Treated as assumed; it can change with scale |
| Month-end volume fits the current limit | Open |

---

## 💬 Part 2: Communication

Mayank stressed this from his time at Goldman Sachs (about three and a half years), where how you communicated, and with whom, mattered even more than doing the task itself.

### The Five People

| Person | Role | Typical involvement |
|---|---|---|
| **Thomas Silva** | AP clerk, daily user | Uses the system; contacts suppliers |
| **Lena Fisher** | Finance manager, approver | Payments above the limit; the approval limit |
| **Daniel Kim** | IT lead | Alerts, access, logins, technical requests |
| **Meera Rao** | Head of finance, sponsor | Change requests, go-live, budget and time |
| **Amara** | Warehouse, affected party | Affected by the outcome |

```mermaid
flowchart TD
    P["📦 Cross-exam system"]
    P --- T["Thomas<br/>daily user"]
    P --- L["Lena<br/>approver"]
    P --- D["Daniel<br/>IT lead"]
    P --- M["Meera<br/>sponsor"]
    P --- A["Amara<br/>warehouse"]
```

Alerting had not yet been added to the application. When it is, alerts would mainly go to Daniel.

### Who Decides What (RACI)

For each decision, such as **go live, harden first, or hold**, name who **decides** (Meera), who is **accountable** (Daniel), who is **consulted** and who is **informed**. Each item has exactly one named person.

The approval limit (₹5 lakh, to be confirmed or changed) goes to **Lena**, the approver, not to Meera. Cloud SQL deletion protection stays on.

### Same Facts, Different Words and Ask

The fact: **the public web address has no login, and the API trusts the role the screen sends.** (The role is just picked on screen.)

| Audience | How to say it |
|---|---|
| **Meera (sponsor)** | Anyone who found the address could approve a payment as a manager. Keep it closed until there is a login. It's a known piece of work, and I need your yes. |
| **Daniel (IT lead)** | The user and role headers are trusted. Put Identity-Aware Proxy in front through a BackendConfig, and keep public web off until both are verified. |
| **Thomas (user)** | For now you'll reach the screen only from a test setup. A sign-in step is coming. |

**The facts stay identical; the words and the ask change.** This is also why public web access was kept off in the deployment.

### The Weekly Written Update

Include: **subject, decision needed, what was done, what was measured, what is open, and what comes next.**

### Delivering Bad News

| Situation | How to handle it |
|---|---|
| One of the 8 planted problems was missed (a scan was read, so the order wasn't found) | Say it plainly and diplomatically, with what is being done |
| A deploy run sat queued for hours with no runner, then returned in 5 minutes (Actions had been switched off) | Don't hide the first attempts and don't blame anyone; check that Actions is on beforehand |
| A run dropped halfway | Report it and say it was run again |

### Hard Questions

- **"Why isn't it 100% accurate?"** "The model will improve" is a weak answer. 100% isn't achievable; explain that reading a scan can fail, which is why uncertain cases are stopped for a person.
- **"Where does the data go?"** Answer specifically, including the AI provider as a supplier. "It's all secure" is not an answer.
- **"Will it handle month-end?"** Workers scale with the queue but share one rate limit, and peak volume hasn't been tested yet.

### Pressure in the Room: "Switch It On Today"

| Response | Result |
|---|---|
| **A bare "no"** | Ends the conversation |
| **"Yes"** (to keep momentum) | Carries open risk |
| **Offer a smaller yes** ✅ | Meets the real need safely |

First find the **real goal behind "today"**: seeing it on real papers, or showing something to their leadership. Then **give them the demo, not the switch**. Use the demo set and say it is generated data. If they must see real papers, run it privately alongside the clerk (the parallel approach).

---

## 🎤 Part 3: Presentation

Especially when agents do much of the work for you, being able to present your findings is a key skill.

### Answer First

The listener should know **why they are in the room** before learning how anything works. The structure includes:

- **Decision:** what you are asking for
- **Evidence:** what was measured, and in which run
- **Gap:** what is still open
- **Ask:** one named person, one answer

With **1 minute**, give only the decision and the ask. With **10 minutes**, walk through the whole structure. Leave out the build history, tool names the listener doesn't use, and unnecessary technical depth.

### The First 60 Seconds (Worked Example)

> "I'm asking you to approve a piece of work: a sign-in layer. We ran the system in the cloud on 55 documents. Every planted type of problem was caught, at about a tenth of a cent each in AI cost. An earlier run missed one, so a person still sees everything that isn't clean. The open item is that the screen has no sign-in. If you say yes today, we build it, then run the system beside Thomas before it decides anything."

| Part | Job |
|---|---|
| Sentence 1 | The ask |
| Sentences 2–3 | Evidence, including the run and what went worse |
| Sentence 4 | The gap |
| Sentence 5 | What a "yes" starts |

### Telling the Engagement as a Story

For a 30-minute review:

1. **The problem and stakes:** at month end, thousands of documents arrive and a person compares each by hand. Missed mismatches mean wrong payments.
2. **The journey:** 8 steps, each added to solve a real problem, with the architecture expanding only as needed.

Because every addition has a reason, this story shows management the work was done carefully.

### The Demo in Four Moves

**Prepare → Show the work → Show the control → Show the proof**

### When the Demo Breaks

| Symptom | Likely cause | What to try |
|---|---|---|
| Reading is very slow with many files | The shared requests-per-minute limit is pacing every worker | Use a small batch, and explain why the limit exists |
| No approve buttons | Every shipment has already been decided (buttons show only while one awaits approval) | Reset and load a fresh batch before the meeting, using the Make demo commands |

### Four Options Instead of Yes or No

Different people weigh the same option differently:

| Stakeholder | What matters most |
|---|---|
| **Sponsor (Meera)** | Value, speed and cost |
| **Daniel** | Safety and ease of undoing |
| **Lena** | Safety and proof |
| **Thomas** | Value, since his work is what gets automated |

As a developer or FDE you tend to weigh safety and the technical side most, while a product manager weighs value heavily.

### The Proposed Path, With Gates

Each stage starts only when the one before it is met:

```mermaid
flowchart TD
    A["1. Sponsor funds sign-in"] --> B["2. Harden: sign-in added,<br/>acceptance number agreed"]
    B --> C["3. Shadow run: agreed number of<br/>real shipments compared in parallel"]
    C --> D["4. Client accepts the shadow result,<br/>every alert has a named owner"]
    D --> E["🚀 Production"]
```

**The asks:** approve the sign-in work, agree the acceptance number, name the alert owners, and give a person and a backup for each of the six policies.

---

## 🤝 Part 4: Handling (The Life After Go-Live)

The order is: **prove acceptance → go live → be able to stop → respond to alerts → control change → leave (hand over).**

### Acceptance

Run **10 orders with known answers**, covering cases such as a paper that disagrees, something missing or stale, a repeated (replayed) document and a clean one. Each must produce the right result.

### Go Live, and Know How to Stop

| Step | How |
|---|---|
| Deploy quietly | `terraform apply`, then the deploy workflow (CI/CD handles later changes) |
| Prove the same agreement | Run the evaluation against the **ground truth** |
| Open it, behind the login | Set the public-web GitHub variable to `true` |
| Watch the first days | Cost and overall behaviour |
| Stop cleanly | Remove the ingress (the entry point) with `terraform apply`, then `terraform destroy` |

### The Real Teardown: Find the Real State First

1. Initialise Terraform against its backend. The **bucket holds the state**, so it shows what actually exists.
2. Describe the cluster (`gcloud container clusters describe`) to see whether it is running and for how long.
3. Preview the destroy plan, then destroy.
4. Optionally delete the project to remove everything.

These written steps become your **runbooks**. A runbook on your CV, which you can explain, shows that you did the project in depth.

### Support Levels (Proposed; Confirm Levels and Names)

| Level | Example | Who | Response |
|---|---|---|---|
| **Stop the line** | A wrong payment could happen, or the database is down | Daniel, then Meera | Immediate escalation |
| **Work is delayed** | Urgent queue backed up, tasks failing | Daniel (IT lead) | Same working day; tell Thomas the expected delay |
| **One item is wrong** | A single mismatch or failed document | Thomas first, then Daniel | Handle by hand; log the paper as a test case |
| **A question or wish** | "How does it decide?", "Could it also…?" | Whoever is asked | Log it; at the next review it becomes a change request |

A project without these answers is **not ready**: when it fails, nobody knows where to go.

### Alerts and Thresholds

The proposed table has six alerts, each with when it fires, a proposed owner and a first check. Those discussed:

| Alert | Who |
|---|---|
| Daily AI spend above budget | Meera |
| API 500 errors | Daniel |
| Cloud SQL unavailable | Daniel |
| Prompt-injection attempt | Daniel and Thomas (Thomas takes it to the supplier; Daniel reviews that it was handled) |

### "An Alert Fired, Now What?"

| Case | Likely cause | What to do |
|---|---|---|
| **API 500 errors** | A fault in the API or a dependency it can't reach | Check with `kubectl` and the logs for the error; redeploy |
| **Prompt injection** | The document contains text addressed to an AI | The text is already removed and the shipment held. Review it and consider contacting the supplier. Look in the **injection guard middleware** |

### Change After Go-Live: Three Paths

```mermaid
flowchart TD
    R["📨 Request arrives after go-live"] --> Q{"What is it?"}
    Q -->|"A promise is not being kept"| B["🐞 Bug<br/>fix it safely"]
    Q -->|"It should work differently"| C["✏️ Change<br/>write it down, then build it"]
    Q -->|"It should do something new"| N["🆕 New scope<br/>go back to research"]
```

| Request | Classification |
|---|---|
| A duplicate invoice was approved | Bug |
| Raise the approval limit to ₹10,000 | Change |
| An executive can approve above their limit (reported as a problem) | Bug |
| Read purchase orders directly from the ERP | New capability |
| Handle several deliveries against one order | New capability |

The context matters: the same wording can be a bug or a change depending on what was promised.

### When a New Model or Prompt Is Released

**Never swap it straight into the code.** Prompts are version-controlled too.

```mermaid
flowchart LR
    A["New model or prompt"] --> B["Test and QA"]
    B --> C["Score against<br/>ground truth"]
    C --> D["Compare quality,<br/>cost and time"]
    D --> E{"Ship or keep?"}
```

- Newer models with strong leaderboard results aren't always better for your task.
- A model that is cheaper per token may use **more tokens** for the same question, so total cost can go up.
- This applies to any model change, including a bigger context window.

### Keeping Cost Under Control

- A **daily budget alert with a named reader**. An alert nobody reads controls nothing.
- **Never pay twice** for the same work.
- One **shared rate limit**.
- A **nightly quality check** that records a snapshot, so drift and rising escalations are visible.
- **Switch off what is idle:** database, Redis and NAT bill even when idle.
- Keep the **teardown written down**.
- **Cheap first, strong when needed:** most agents use the small model and hard cases escalate.

### Handover

| Item | Contents |
|---|---|
| **Repository** | The code |
| **Runbooks** | Step-by-step: quick start, alerts, teardown |
| **Known limitations** | Read them aloud with the client; each needs an owner for the accepted risk |
| **Access and secrets** | Kept in the right place; API keys exposed nowhere |
| **Operations** | Alert owners, daily and monthly routine, stop and restore |
| **Evidence** | Evaluation report and decision report (what was decided, by whom, what is open) |

A newcomer should be able to tell **why** it was built that way. Mayank also warned about serious supply-chain and security vulnerabilities (he mentioned LiteLLM), so keys and alerts need care.

### Proposed Retrospectives

| When | What to look at |
|---|---|
| After the first week of use | What went wrong; whether alerts fired |
| After the first month-end | How it coped with the real peak |
| After a full quarter | Quality trend, change requests and who actually uses it |

**✅ This concludes the project.**

---

## 🕸️ Starting LangGraph

LangChain and LangGraph are both important, and LangGraph is the more detailed, less abstracted of the two. The usual advice is to learn LangChain first, which the course has done.

> **LangGraph** is a low-level orchestration framework and runtime for long-running, stateful agents. You define a workflow as a graph of shared **state, nodes and edges**, and can mix deterministic steps with LLM-driven steps in the same graph.

In plain words: **you draw the boxes and arrows, and LangGraph runs them.** It saves progress and can pause and resume.

The class uses **LangGraph 1.0+ (1.2 on the slide), Python 3.11+**, and LangSmith.

### The Lang Family

| Layer | What it is | Kitchen analogy |
|---|---|---|
| **LangGraph** | The foundation: state, nodes, edges, runtime. Does not require LangChain | Your own kitchen, where you control the smallest detail |
| **LangChain** (`create_agent`) | An abstraction built on LangGraph | A pre-mix: still cooked in the kitchen, with limited changes |
| **Deep Agents** | A move-in-ready agent (planning, file system and so on), built on top of the two | A complete ready meal |
| **LangSmith** | Tracing, evaluation and deployment; works with all three (Studio is available too) | |

```mermaid
flowchart BT
    LG["LangGraph<br/>state, nodes, edges, runtime"] --> LC["LangChain<br/>create_agent"]
    LC --> DA["Deep Agents"]
    LS["LangSmith<br/>observe and evaluate"] -.- LG
    LS -.- LC
    LS -.- DA
```

Always keep the **official documentation** open while learning a framework.

---

## 🔁 When an Agent Loop Is Not Enough

`create_agent` gives you **one loop**: model → tools → model. It is the same agentic loop seen in Claude and other frameworks (ADK, AutoGen and so on): request → model → tool call → observation → repeat → final answer.

Real processes also need steps that **always** run, plus choices, loops and pauses.

| Need | In a plain agent loop | In LangGraph |
|---|---|---|
| **Steps that must always run** (a policy check, an audit log) | The model may skip them; middleware or hooks can help but are harder to follow | Fixed edges guarantee them |
| **Mixing deterministic and agentic steps** | You must wrap the agent in your own code | Built in: one graph |
| **Parallel work** (three lookups at once) | One model call at a time is slow | Parallel branches and `Send`: fan out, then merge |
| **Remember and resume** | Limited control | Persistence |
| **Show progress** | Limited control | Streaming of tokens, state updates and events |
| **Wait for a person** | No easy way to stop a running loop | Human-in-the-loop with interrupts |

**Rule of thumb:** use LangGraph when you need **explicit control over state and control flow**. If you just need a model or agent integrated, LangChain is enough.

---

## 🧱 Workflows and Agents in One Graph

- A **workflow** has predetermined code paths and runs in a set order. **Any code you write is a workflow.**
- An **agent** is dynamic: the model decides the process and which tools to use.

LangGraph lets both live in one graph.

```mermaid
flowchart LR
    subgraph W["Workflow: code decides"]
        S1(["Start"]) --> K["Check"] --> E1(["End"])
    end
    subgraph A["Agent: model decides"]
        S2(["Start"]) --> M["Model"]
        M -->|"tool call"| T["Tools"]
        T --> M
        M -->|"done"| E2(["End"])
    end
```

You cannot define a custom graph like this in LangChain; its agent loop is pre-built. In LangGraph you can change anything inside an agent, including memory and middleware.

---

## 🧩 Core Concepts: The Graph API

The **Graph API** is the core of LangGraph. It defines an agent workflow as a graph of state, nodes and edges. `Send` and `Command` control how the graph runs:

- **`Send`** dynamically invokes nodes, for fan-out (map) patterns.
- **`Command`** updates state while routing to the next node, including resuming after an interrupt.

| Concept | What it is | Kitchen analogy |
|---|---|---|
| **State** | A shared snapshot of the application, usually a typed schema | The order ticket on the rail (like an order receipt that keeps updating) |
| **Node** | A function that reads state, does work and returns updates | A station: grill, pastry, packing |
| **Edge** | A fixed or conditional transition that decides the next node | The path that sends the ticket onward |

**Nodes do the work. Edges decide what runs next.**

The steps are: **choose the state → add nodes → add edges → compile → invoke.**

---

## 👋 First Graph: Line by Line

The model call is mocked, so no API key is needed.

```bash
pip install langgraph
```

```python
# Written out from the spoken walkthrough; compare with the official quickstart.
from langgraph.graph import StateGraph, MessagesState, START, END

# 1. A node: a function that takes the state and returns an update
def mock_llm(state: MessagesState):
    return {"messages": [{"role": "ai", "content": "hello world"}]}

# 2. Create the graph with its state type
graph = StateGraph(MessagesState)

# 3. Add the node
graph.add_node(mock_llm)

# 4. Add the edges
graph.add_edge(START, "mock_llm")
graph.add_edge("mock_llm", END)

# 5. Compile the "flow plan" into a runnable graph
graph = graph.compile()

# 6. Invoke
graph.invoke({"messages": [{"role": "user", "content": "hi"}]})
# Human message "hi" -> AI message "hello world"
```

```mermaid
flowchart LR
    S(["START"]) --> M["mock_llm"] --> E(["END"])
```

---

## 🗒️ State and Reducers

Think of state as a **sticky note** that travels through the whole run. Each node writes to it, so it records what has run and what each step produced.

**A node never returns the whole state.** It returns a small **partial update**, and LangGraph merges it in.

State has two parts:

1. A **schema** that declares the **channels**. Each key of the state object is a channel holding a value.
2. Optional **reducers** that decide how updates are merged into each channel.

- **Default:** the latest value **overwrites** the old one.
- **With a reducer:** values are **combined**, for example by appending to a list.

Reducers matter especially when **parallel nodes** fan out and their results must be merged.

By default the graph's **input and output schemas match the full state**, and they can be narrowed (to be covered in depth later).

### Example: One Overwrite Key, One Append Key

```python
# Node return values are illustrative; the demo showed them on screen.
from operator import add
from typing_extensions import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    foo: int                              # no reducer: overwritten
    bar: Annotated[list[str], add]        # reducer: appended

def node_a(state: State):
    return {"foo": 1, "bar": ["a"]}

def node_b(state: State):
    return {"foo": 2, "bar": ["b"]}

builder = StateGraph(State)
builder.add_node("a", node_a)
builder.add_node("b", node_b)
builder.add_edge(START, "a")
builder.add_edge("a", "b")
builder.add_edge("b", END)
graph = builder.compile()

graph.invoke({"foo": 0, "bar": ["start"]})
```

| Moment | `foo` | `bar` |
|---|---|---|
| Input | `0` | `["start"]` |
| After node A | `1` | `["start", "a"]` |
| After node B | `2` | `["start", "a", "b"]` |

Running node A repeatedly in the visual demo made the point: `foo` is updated each time, while `bar` keeps growing.

The schema here uses `TypedDict`; a **Pydantic `BaseModel`** can also be used. There is a **single state** per graph run, as far as Mayank was aware.

---

## ⚡ How a Graph Executes: Supersteps

LangGraph runs graphs using **message passing**, in the style of Google's **Pregel** system.

- Execution advances in discrete **super-steps**.
- Nodes running **in parallel share one super-step**; nodes running **in sequence** use separate ones.
- A node becomes **active** when it receives input on an incoming edge.
- After a step, nodes with no pending messages become **inactive**.
- The run **ends** when every node is inactive and no messages remain in transit.

---

## 🤖 Building the Agent Loop as a Graph

The class then built the agentic loop by hand, using the quickstart's calculator agent, and ran it in Google Colab with **Claude Sonnet 4.6** at temperature 0.

```bash
pip install langchain langgraph langchain-anthropic
```

```python
# Reconstructed from the line-by-line walkthrough; the full code is in the official quickstart.
import operator
from typing_extensions import Annotated, TypedDict
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.messages import AnyMessage, SystemMessage, HumanMessage, ToolMessage
from langgraph.graph import StateGraph, START, END

# 1. Model and tools
model = init_chat_model("claude-sonnet-4-6", temperature=0)

@tool
def multiply(a: int, b: int) -> int:
    """Multiply a and b."""
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Add a and b."""
    return a + b

@tool
def divide(a: int, b: int) -> float:
    """Divide a by b."""
    return a / b

tools = [multiply, add, divide]
tools_by_name = {t.name: t for t in tools}
model_with_tools = model.bind_tools(tools)   # binding lets the model choose a tool

# 2. State: the message history and a count of LLM calls
class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int

# 3. Model node: decides whether to call a tool
def llm_call(state: MessagesState):
    system = SystemMessage(content="You are a helpful assistant tasked with performing arithmetic.")
    return {
        "messages": [model_with_tools.invoke([system] + state["messages"])],
        "llm_calls": state.get("llm_calls", 0) + 1,
    }

# 4. Tool node: runs the requested tool(s) and returns the results
def tool_node(state: MessagesState):
    results = []
    for call in state["messages"][-1].tool_calls:
        observation = tools_by_name[call["name"]].invoke(call["args"])
        results.append(ToolMessage(content=str(observation), tool_call_id=call["id"]))
    return {"messages": results}

# 5. Conditional edge: continue to tools, or stop
def should_continue(state: MessagesState):
    if state["messages"][-1].tool_calls:
        return "tool_node"
    return END

# 6. Build and compile
builder = StateGraph(MessagesState)
builder.add_node("llm_call", llm_call)
builder.add_node("tool_node", tool_node)
builder.add_edge(START, "llm_call")
builder.add_conditional_edges("llm_call", should_continue, ["tool_node", END])
builder.add_edge("tool_node", "llm_call")
agent = builder.compile()

# 7. Invoke (example prompt)
result = agent.invoke({"messages": [HumanMessage(content="Add 3 and 4.")]})
```

```mermaid
flowchart TD
    S(["START"]) --> L["llm_call"]
    L -->|"tool call requested"| T["tool_node"]
    L -->|"no tool call"| E(["END"])
    T --> L
```

**Why each piece is there:**

- **`bind_tools`:** the model can only decide which tool to call if the tools are bound to it.
- **State:** every LLM call sends all previous messages, so they have to be kept.
- **Every node receives the state**, so it can use earlier values.
- **Conditional edge:** this is what turns a straight line into a loop.

This graph is essentially what `create_agent` builds for you behind the scenes.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Project closed<br/>+ LangGraph basics"] --> B["🔜 LangGraph in depth<br/>(edges and loops, parallelism,<br/>persistence, streaming, HITL)"]
    B --> C["📚 RAG and project-assisted<br/>learning on the frameworks"]

    style B fill:#f59e0b,color:#fff
```

LangGraph will be taught visually and through use cases, at a faster pace, so learners need to run the shared notebooks and revise LangChain and LangGraph basics before class. A later project on **AWS** (on a simple EC2 machine) was also mentioned.

---

## 🔑 Key Pointers to Remember

- **Deployed is not delivered.** Research, communication, presentation and handling decide whether a system gets used.
- **Idle resources still cost money.** Deleting the project is the cleanest teardown, but disable the GitHub deploy workflow too.
- **Report both the good run and the bad run**, and separate measured, assumed and open claims.
- **A stronger model is not automatically the fix.** Code guards turn silent misses into visible ones.
- **Same facts, different words and ask** for each stakeholder.
- **Offer a smaller yes** instead of a bare "no" or a risky "yes".
- **Never change a model or prompt without evaluating it** against ground truth for quality, cost and time.
- **A budget alert with no named reader controls nothing.**
- **LangGraph gives control; LangChain gives abstraction.** `create_agent` runs on LangGraph.
- **State, nodes, edges:** state is the shared record, nodes do the work, edges decide what runs next.
- **Nodes return partial updates**; reducers decide whether a key is overwritten or combined.
- **A conditional edge plus a tool node gives you the agent loop.**

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session.*

| Question | Answer |
|---|---|
| Is KEDA mandatory for autoscaling? | No. Native Kubernetes HPA works. KEDA adds scaling on other conditions, such as events waiting. |
| How is an FDE different from an Agentic AI engineer? | The skills largely overlap, and an FDE needs them. The FDE also owns discovery, communication, adoption and life after deployment. |
| Why GKE and not Cloud Run? | Cloud Run also autoscales and suits simpler backends. GKE suits an application that may grow large and needs finer control over separate services. Mayank also wanted to show a different architecture. |
| When to use Cloud Run vs. virtual machines such as EC2? | A plain VM doesn't scale by itself. Use Cloud Run for a normal service that should scale without much management, Kubernetes when you need to control everything, and a simple always-on machine for things like cron jobs. On AWS, ECS and Fargate provide autoscaling. |
| Will LangSmith show the Kubernetes side? | No. It shows what the agents did inside the application. |
| Can the deployed model be changed later for a newer one? | Yes, after proper testing, QA and evaluation. |
| Does this project need OAuth? | No. A simple login and access control is enough, since nothing external is being connected. |
| Do we need to know networking? | Basics, yes. Depth depends on the project; it belongs to system design. |
| Which model is best for a given task? | The focus has moved beyond the model to the **harness**: ask which harness uses the model better. |
| Can LangChain be skipped in favour of your own code? And LangGraph? | It depends on the use case. LangGraph is more helpful for control; this project couldn't simply have done without it. |
| Is LangGraph an alternative to LangChain? | LangChain is built on top of LangGraph. |
| Can the same graph be defined in LangChain? | No. LangChain's agent is pre-built. |
| Are LangGraph and a knowledge graph the same? | No. A graph is a general concept used in many places. |
| Is spec-driven the same as workflow-driven? | No. A specification and a workflow are different things. |
| Is LangGraph related to long overnight loops or parallel coding agents? | No, it's an ordinary framework. |
| Is LangGraph used in production? | Yes, a lot. |
| Can nodes be added dynamically at runtime? | Mayank didn't think so and had not seen it done. |
| How do you choose between LangChain and LangGraph? | To integrate a model or agent, use LangChain. To control the whole flow, use LangGraph. |

---

## ✅ Action Items After This Class

- [ ] 🧹 Tear down your cloud deployment (delete the project or run `terraform destroy`) and disable the deploy workflow
- [ ] 💰 Check your GCP **Billing → Reports** and compare the actual cost by service with your estimate
- [ ] 🔍 Read the project code and code explanation, including where small, mid and strong models are used
- [ ] 📊 Work through the project slides' exercises: measured/assumed/open, who decides what, the smaller yes, and bug/change/new scope
- [ ] 🎤 Write and rehearse your own 60-second pitch for the project
- [ ] 📒 Write a runbook (start, stop, alerts) for your version and rename the project before adding it to your CV
- [ ] 🕸️ Build the hello-world graph, the reducer example and the calculator agent yourself
- [ ] 📓 Run the shared LangGraph notebooks **before the next class** (email Mayank if they don't appear)
- [ ] 🔁 Revise LangChain and LangGraph basics

---

*📝 Notes compiled from the teaching portion of the 29 November class transcript, "Closing the FDE Lifecycle & Starting LangGraph," Agentic AI 3.0 Specialization, Krish Naik Academy.*
