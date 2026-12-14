# Class 38 · Sat 28 Nov 2026 · CrossExam: LangSmith tracing and live GCP deployment

> The class finished CrossExam monitoring with LangSmith, then deployed the whole project to Google Cloud with Terraform, GKE and GitHub Actions.

**Module:** [Project 2: CrossExam](../modules/07-crossexam) · **Transcript:** [2026-11-28.vtt](../transcripts/2026-11-28.vtt) · **Recording:** 4 h 23 min · **Full notes:** [2026-11-28-crossexam-deployment.md](../notes/2026-11-28-crossexam-deployment.md)

## The class at a glance

```mermaid
flowchart LR
 A["LangSmith agent traces"] --> B["Terraform builds GCP"]
 B --> C["Secret Manager holds key"]
 C --> D["GitHub Actions deploy"]
 D --> E["GKE runs the app"]
 E --> F["kubectl and autoscaling"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/07-crossexam/` | [open](../modules/07-crossexam) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `crossexam-project` | [GitHub](https://github.com/mayank953/crossexam-project) | [ZIP](https://github.com/mayank953/crossexam-project/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/crossexam-project.git` |
| Site | CrossExam course slides (Netlify) | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) |  |
| Slides | Cloud deploy deck on Vercel | [crossexam-course.vercel.app](https://crossexam-course.vercel.app/part-3-cloud-deploy) |  |
| Repo | CrossExam repository, main branch | [github.com](https://github.com/mayank953/crossexam-project/blob/main/README.md) | [download](https://github.com/mayank953/crossexam-project/raw/main/README.md) |
| Code | .env.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.env.example) | [download](https://github.com/mayank953/crossexam-project/raw/main/.env.example) |
| Code | Makefile (make reset, up, demo) | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Makefile) |  |
| Code | terraform.tfvars.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/terraform/terraform.tfvars.example) | [download](https://github.com/mayank953/crossexam-project/raw/main/infra/terraform/terraform.tfvars.example) |
| Code | Kubernetes worker settings | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/k8s/app/workers.yaml) | [download](https://github.com/mayank953/crossexam-project/raw/main/infra/k8s/app/workers.yaml) |
| Code | Terraform configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/terraform/main.tf) | [download](https://github.com/mayank953/crossexam-project/raw/main/infra/terraform/main.tf) |
| Code | Agent middleware (custom and stack) | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/middleware/custom.py) | [download](https://github.com/mayank953/crossexam-project/raw/main/app/agents/middleware/custom.py) |
| Code | data.tf | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/terraform/data.tf) | [download](https://github.com/mayank953/crossexam-project/raw/main/infra/terraform/data.tf) |
| Code | deploy.yml workflow | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.github/workflows/deploy.yml) | [download](https://github.com/mayank953/crossexam-project/raw/main/.github/workflows/deploy.yml) |
| Transcript | `2026-11-28.vtt` | [open](../transcripts/2026-11-28.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-11-28.vtt) |
| Notes | `2026-11-28-crossexam-deployment.md` | [open](../notes/2026-11-28-crossexam-deployment.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-11-28-crossexam-deployment.md) |

## What was taught

The class opened with a recap of Step 7 monitoring (logs, Prometheus and Grafana, Flower) and then added LangSmith tracing, shown on a local run of the demo. The main part was Step 8, done on the main branch: what Terraform and Kubernetes are, creating a GCP project, gcloud login and application default credentials, a Terraform state bucket, terraform init and apply, and what the apply created. After that the instructor stored the Gemini key in Secret Manager, set four GitHub variables and ran the deploy workflow, which built, pushed, migrated and rolled out the app. He then reached the cluster with get-credentials, kubectl and port forwarding, uploaded 51 demo files to watch autoscaling, Flower and Cloud Trace, and gave a cost warning. About an hour of student questions followed.

## Main ideas

- LangSmith traces agent calls (inputs, outputs, latency, cost) but does not track Celery workers; Flower and metrics still cover those.
- Tracing is off by default in CrossExam and needs your own LangSmith key set in the .env file.
- Terraform keeps infrastructure as reviewed code and needs a remote state bucket so it remembers what it already created.
- Make the state bucket name from your GCP project ID, because project IDs are unique and bucket names must be globally unique.
- Application default credentials and gcloud login are two separate credentials; both must point at the right Google account.
- No key is stored in code: the Gemini key goes into Secret Manager, and GitHub proves its identity to Google through Workload Identity Federation instead of a JSON key.
- After Terraform builds the infrastructure once, the GitHub Actions deploy workflow builds the image, migrates the database, rolls out to GKE and runs a smoke test on each push.
- Port forwarding lets you reach services inside GKE from localhost without exposing a public address, and the lab costs real money until you delete the project.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:01:31](../transcripts/2026-11-28.vtt#L89) | Resources and plan for the day | The code walkthrough and presentation were expanded, and the project finishes today with the cloud part. |
| [00:09:21](../transcripts/2026-11-28.vtt#L409) | Step 7 monitoring recap | Recaps structured logs, Prometheus and Grafana, and Flower for Celery, and why real systems use several monitoring tools. |
| [00:12:26](../transcripts/2026-11-28.vtt#L554) | LangSmith introduced | Explains LangSmith as agent tracing, how to create an API key in Settings and that tracing is off by default. |
| [00:25:03](../transcripts/2026-11-28.vtt#L999) | Turning on LangSmith tracing | Adds the key to .env and runs make up and make demo; the tracing code is on the main branch, so traces are checked there next. |
| [00:31:20](../transcripts/2026-11-28.vtt#L1224) | Traces on main | After make reset and clearing the cache, the demo run on main shows traces, including the nine-file batch and the supervisor call. |
| [00:34:21](../transcripts/2026-11-28.vtt#L1354) | Reading a trace | Looks at analytics, latency, cost and the three parallel transcribe calls; LangSmith offers alerts on paid plans. |
| [00:45:44](../transcripts/2026-11-28.vtt#L1779) | Terraform and Kubernetes explained | Shows why infrastructure as code beats clicking in the console and what Kubernetes autoscaling does. |
| [01:04:16](../transcripts/2026-11-28.vtt#L2634) | Create the GCP project | Creates a project called cross-exam with a matching project ID and billing account. |
| [01:08:51](../transcripts/2026-11-28.vtt#L2899) | gcloud login and application default credentials | Runs gcloud auth login, sets the project, runs the application default login and enables the required APIs. |
| [01:33:23](../transcripts/2026-11-28.vtt#L4159) | Unique state bucket and terraform init | Creates the state bucket named from the project ID, then runs terraform init with the backend bucket setting. |
| [01:57:10](../transcripts/2026-11-28.vtt#L5154) | Terraform apply creates the infrastructure | Runs init and apply and lists what is created: GKE Autopilot, Cloud SQL, Memorystore, IAM, WIF and alert policies. |
| [02:24:52](../transcripts/2026-11-28.vtt#L6339) | What Terraform created | Walks through the slides for compute, data, security and observability, then explains pods and horizontal versus vertical scaling. |
| [02:36:05](../transcripts/2026-11-28.vtt#L6899) | Gemini key and four GitHub variables | Saves the key to Secret Manager with gcloud, then sets the project, region, WIF provider and deployer account as GitHub variables. |
| [02:48:32](../transcripts/2026-11-28.vtt#L7544) | Deploy workflow runs | Runs deploy.yml; each GitHub variable must be a clean single line, and the build, push, migrate and rollout steps then pass. |
| [02:59:25](../transcripts/2026-11-28.vtt#L8124) | kubectl, port forwarding and live load | Gets cluster credentials, lists pods, port-forwards the app, uploads 51 files and watches autoscaling, Flower and Cloud Trace. |
| [03:24:12](../transcripts/2026-11-28.vtt#L9444) | Q&A on Kubernetes and the deploy | Questions on unhealthy pods, port forwarding, KEDA, Terraform versus deploy, other clouds, LangSmith across environments, and which tech to focus on. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:01:31](../transcripts/2026-11-28.vtt#L89) | CrossExam course slides (Netlify) | [crossexam-course.netlify.app](https://crossexam-course.netlify.app/) | Course slides and code walkthrough; a second link on Vercel is also shared. |
| [01:01:14](../transcripts/2026-11-28.vtt#L2509) | Cloud deploy deck on Vercel | [crossexam-course.vercel.app](https://crossexam-course.vercel.app/part-3-cloud-deploy) | The checklist followed for the whole deployment. |
| [00:10:53](../transcripts/2026-11-28.vtt#L459) | Code walkthrough deck (143 slides) | Shown on screen in class | Shown as the new guide to the code. |
| [00:44:08](../transcripts/2026-11-28.vtt#L1724) | CrossExam repository, main branch | [github.com](https://github.com/mayank953/crossexam-project/blob/main/README.md) | The deployment is run from main, which holds the full infrastructure code. |
| [00:14:03](../transcripts/2026-11-28.vtt#L609) | .env.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.env.example) | Opened while locating the LangSmith setting. |
| [00:12:26](../transcripts/2026-11-28.vtt#L554) | LangSmith dashboard | Tool used in class | Used to create an API key and view traces. |
| [00:31:20](../transcripts/2026-11-28.vtt#L1224) | Makefile (make reset, up, demo) | [github.com](https://github.com/mayank953/crossexam-project/tree/main/Makefile) | make reset, make up and make demo are run to produce traces. |
| [01:08:51](../transcripts/2026-11-28.vtt#L2899) | gcloud CLI | Tool used in class | Used for login, setting the project, application default login, enabling APIs and creating the state bucket. |
| [01:28:38](../transcripts/2026-11-28.vtt#L3924) | terraform.tfvars.example | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/terraform/terraform.tfvars.example) | Copied to terraform.tfvars and filled with project ID, region, GitHub repo and alert email. |
| [01:30:12](../transcripts/2026-11-28.vtt#L4009) | Kubernetes worker settings | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/k8s/app/workers.yaml) | Shown as the place where worker counts and Celery settings live. |
| [01:57:10](../transcripts/2026-11-28.vtt#L5154) | Terraform configuration | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/terraform/main.tf) | terraform init and apply are run in infra/terraform; main.tf and the other .tf files are walked through. |
| [02:03:21](../transcripts/2026-11-28.vtt#L5414) | Agent middleware (custom and stack) | [github.com](https://github.com/mayank953/crossexam-project/blob/main/app/agents/middleware/custom.py) | Shown during the apply wait: injection guard, rate limit and cost ledger, with stack.py holding the built-in ones. |
| [02:27:59](../transcripts/2026-11-28.vtt#L6489) | data.tf | [github.com](https://github.com/mayank953/crossexam-project/blob/main/infra/terraform/data.tf) | Shown as where Cloud SQL and Memorystore are defined. |
| [02:45:21](../transcripts/2026-11-28.vtt#L7369) | deploy.yml workflow | [github.com](https://github.com/mayank953/crossexam-project/blob/main/.github/workflows/deploy.yml) | Explained and then run with gh workflow run and followed in the Actions tab. |
| [02:59:25](../transcripts/2026-11-28.vtt#L8124) | kubectl and port forwarding | Tool used in class | get pods, port-forward the web service to localhost, and later the Flower service. |
| [03:13:20](../transcripts/2026-11-28.vtt#L8864) | GCP console: GKE, Cloud Trace | Tool used in class | Used to watch cluster load, autoscaling and traces while the 51 files processed. |

## Code folders

- [`modules/07-crossexam`](../modules/07-crossexam)
- <https://github.com/mayank953/crossexam-project>

## Questions from class

- [00:20:14](../transcripts/2026-11-28.vtt#L824) **Why does the API's own metric show little, and when does LangSmith trace?** The API and each worker are separate processes with separate registries; LangSmith tracing stays off until you set your own key.
- [00:23:32](../transcripts/2026-11-28.vtt#L934) **Does LangSmith also track Celery workers?** No, it only traces agents; workers are watched with Flower and metrics.
- [00:38:56](../transcripts/2026-11-28.vtt#L1569) **Can LangSmith be hosted in-house?** Checked live in class: LangSmith offers cloud SaaS, bring-your-own-cloud, hybrid and self-hosted options, with some features varying by option.
- [01:34:54](../transcripts/2026-11-28.vtt#L4254) **Why name the state bucket after the project ID?** Bucket names must be globally unique and project IDs are unique, so a name built from the project ID cannot collide.
- [02:15:32](../transcripts/2026-11-28.vtt#L5964) **Where are cron jobs used, and which new tech matters most for interviews?** Cron jobs refresh the batch status every few seconds; for interviews focus on the use case and agents first, Terraform only for big-company roles.
- [02:31:10](../transcripts/2026-11-28.vtt#L6649) **Why GKE and not Cloud Run?** GKE gives the pod-based autoscaling this lesson wants to show.
- [03:24:13](../transcripts/2026-11-28.vtt#L9449) **If a pod is unhealthy, how do I find out, and what is behind the port forward?** Use kubectl commands (or ask an agent such as Claude to write them); the port forward only maps localhost to the service in the cluster.
- [03:39:41](../transcripts/2026-11-28.vtt#L10394) **Can end users use a port forward?** No. It is for debugging; users get a public address by setting the public web option, which creates a load balancer, left off in this lab to protect the key budget.
- [03:50:03](../transcripts/2026-11-28.vtt#L11069) **What is KEDA?** It scales pods on events or schedules, not only CPU and memory, and works alongside the normal HPA.
- [04:01:05](../transcripts/2026-11-28.vtt#L11914) **Does Terraform deploy the code to the cluster?** No. Terraform only creates the infrastructure; the deploy workflow builds the image and ships the code.
- [04:06:04](../transcripts/2026-11-28.vtt#L12229) **For a new environment, do I need a new LangSmith key and project?** The same key works, but a separate LangSmith project, or tags and metadata, keeps prod and dev traces apart.

## Assignments

- Try the project yourself on a fresh GCP project with your own Gemini key, following the cloud deploy deck.
- Delete the whole GCP project and all resources after testing because GKE and the managed services are billed per minute; delete commands will be added to the deck.
- Study Terraform and Kubernetes basics from the deck and the docs, enough to explain the project in an interview.
- Read the code walkthrough deck and ask about any file that is unclear.

## About the recording

- Teaching starts at about 00:09:21 with the Step 7 recap.
- The break runs from about 01:45:42 to 01:52:24; Q&A begins at 03:24:12.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 37: CrossExam: queues, approval agent, observability](../classes/2026-11-22-crossexam-queues-approval-agent-observability.md) · [All classes](../classes/README.md) · [Class 39: Closing the CrossExam project, starting LangGraph](../classes/2026-11-29-closing-the-crossexam-project-starting-langgraph.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
