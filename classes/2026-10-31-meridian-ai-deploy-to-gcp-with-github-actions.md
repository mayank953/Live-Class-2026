# Class 32 · Sat 31 Oct 2026 · Meridian AI: deploy to GCP with GitHub Actions

> The class prepared a Google Cloud project, gave GitHub a service-account key, and let one deploy.yml provision storage, vector search and Cloud Run, then covered cleanup.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-31.vtt](../transcripts/2026-10-31.vtt) · **Recording:** 4 h 24 min · **Full notes:** [2026-10-31-meridian-ai-deployment-to-gcp.md](../notes/2026-10-31-meridian-ai-deployment-to-gcp.md)

## The class at a glance

```mermaid
flowchart LR
    A["Budget and Gemini key"] --> B["Infrastructure as code"]
    B --> C["Deployer service account"]
    C --> D["GitHub Actions secrets"]
    D --> E["deploy.yml pipeline"]
    E --> F["Cloud Run app"]
    F --> G["Cleanup commands"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Slides | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Doc | Project README (service account steps) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/README.md) |
| Code | GitHub Actions workflow deploy.yml | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.github/workflows/deploy.yml) |
| Code | generate_json.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/generate_json.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/generate_json.py) |
| Code | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) |  |
| Transcript | `2026-10-31.vtt` | [open](../transcripts/2026-10-31.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-31.vtt) |
| Notes | `2026-10-31-meridian-ai-deployment-to-gcp.md` | [open](../notes/2026-10-31-meridian-ai-deployment-to-gcp.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-31-meridian-ai-deployment-to-gcp.md) |

## What was taught

The recording starts at 00:11:46; teaching opens with a preview of the next project (CrossExam, a shipment-document checker) and a plan for the next weeks. The class then prepared GCP (billing, budget alert, Gemini key, project ID), explained infrastructure as code, and created a GitHub deployer service account with a JSON key. The key, project ID and Gemini key went into GitHub Actions secrets, a README edit triggered the pipeline, and deploy.yml was read step by step while it ran. After a re-run completed, the live Cloud Run app was toured (Cloud Run scaling, registry, Cloud Build, logging, Vertex AI), then cleanup commands were generated. About two hours of open Q&A followed.

## Main ideas

- Create cloud resources from code (infrastructure as code) so dev and prod are identical and one wrong click cannot break the project.
- A budget alert only warns you; a spend cap can take the whole app down; deleting resources or the project is what really stops the bill.
- GitHub cannot sign in to Google as you, so it uses a service account and its JSON key stored as a GitHub Actions secret.
- Three secrets drive the pipeline: the GCP project ID, the service-account credential JSON and the Gemini API key.
- deploy.yml runs on push to main or by hand, and every step checks whether a resource exists before creating it, so reruns are safe.
- The first run is slow (vector index and endpoint take 20 to 30 minutes); later runs skip existing resources and take a few minutes.
- The Gemini key must be copied from GitHub into Secret Manager, because GCP cannot read GitHub secrets.
- Cloud Run is the managed runtime that autoscales; other clouds have equivalents (App Runner/Fargate, Container Apps).
- Shut down or delete billable resources after testing; ask an AI to write the cleanup script from deploy.yml.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:15:11](../transcripts/2026-10-31.vtt#L92) | Next project preview | Previewed the next project (CrossExam): supplier and shipment documents checked against purchase orders, on LangChain v1, Celery, Redis, PostgreSQL, FastAPI, React and GKE Autopilot. |
| [00:26:22](../transcripts/2026-10-31.vtt#L520) | Money first: budget and cap | Opened GCP billing and explained the 300 dollar trial, budget alerts versus spend cap enforcement, and why a hard cap can take an app down. |
| [00:29:32](../transcripts/2026-10-31.vtt#L608) | Gemini key in AI Studio | Created keys from a separate account and from the GCP account, noted that free Gemini credit is not guaranteed, and said the keys would be deleted after class. |
| [00:37:33](../transcripts/2026-10-31.vtt#L876) | Why infrastructure as code | Explained why resources are not created by hand and defined infrastructure as code with dev and prod examples. |
| [00:40:57](../transcripts/2026-10-31.vtt#L988) | Four identities | Covered you at the terminal, the robot with a key file, keyless Workload Identity Federation, and the app's own Cloud Run identity. This class uses the key file. |
| [00:44:10](../transcripts/2026-10-31.vtt#L1096) | Create the deployer service account | In Cloud Shell, exported the project ID, set the gcloud project, created the GitHub deployer account and granted Editor and IAM Admin roles. |
| [00:51:50](../transcripts/2026-10-31.vtt#L1392) | Service-account key and organization policy | Explained the organization policy that can block service-account key creation: listed the organization, granted the org policy admin role, disabled the policy for the project, and created the key. |
| [01:13:45](../transcripts/2026-10-31.vtt#L2188) | Add three GitHub secrets | Pasted the key JSON, project ID and Gemini key into repository Actions secrets. Stressed keeping the key out of Git and revoking it if leaked. |
| [01:21:24](../transcripts/2026-10-31.vtt#L2528) | Trigger the pipeline with a README edit | Edited README.md and committed so the pipeline starts. Explained that GitHub runs it and nothing is deployed to GitHub. |
| [01:22:57](../transcripts/2026-10-31.vtt#L2600) | Reading deploy.yml: triggers, env, job | Walked through the workflow name, push-to-main and manual triggers, skip ci, shared env values, region us-central1 and the single job on ubuntu-latest. |
| [01:40:25](../transcripts/2026-10-31.vtt#L3420) | Doubts and re-running the pipeline | Answered questions on branch protection for AI pushes and Terraform versus GitHub Actions, then re-ran the pipeline with another README commit. |
| [02:04:00](../transcripts/2026-10-31.vtt#L4584) | Vector index, endpoint, secrets, deploy | Explained the init embedding file, index metadata, 60-second polling up to 45 times, index endpoint, Secret Manager copy of the Gemini key, image build and gcloud run deploy. |
| [02:32:42](../transcripts/2026-10-31.vtt#L5548) | Tour of GCP services and AWS/Azure equivalents | Opened Cloud Run, container registry, Cloud Build, storage, logging and Vertex AI vector search, mapping each to AWS and Azure. |
| [02:48:08](../transcripts/2026-10-31.vtt#L6228) | Cloud Run autoscaling | Showed the scaling slider, max and min instances, warm instances, the 60 percent utilisation rule and concurrency 50. |
| [02:57:28](../transcripts/2026-10-31.vtt#L6588) | Cleanup script | Pasted deploy.yml into ChatGPT to get delete commands and a Cloud Shell cleanup script, and showed a rerun with an unchanged index finishing in seconds. |
| [03:05:06](../transcripts/2026-10-31.vtt#L6940) | Wrap-up and open Q&A begins | Announced a YouTube video and the next LangChain-based project, then opened the floor for questions. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:23:18](../transcripts/2026-10-31.vtt#L384) | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Opened and checked that the link works for everyone. |
| [00:26:22](../transcripts/2026-10-31.vtt#L520) | Google Cloud console and billing pages | Tool used in class | Used to show the trial, linked billing account, budgets and spend cap. |
| [00:29:32](../transcripts/2026-10-31.vtt#L608) | Google AI Studio | Tool used in class | Used to create the Gemini API key, first from a separate account then from the GCP account. |
| [00:44:10](../transcripts/2026-10-31.vtt#L1096) | Google Cloud Shell terminal | Tool used in class | Ran gcloud commands to set the project, create the service account, change the org policy and create the key. |
| [00:42:36](../transcripts/2026-10-31.vtt#L1040) | Project README (service account steps) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | Commands for the service account, roles and key were copied from the README, which was also edited later to trigger the pipeline. |
| [01:26:11](../transcripts/2026-10-31.vtt#L2752) | Meridian AI learner repository | [github.com](https://github.com/mayank953/meridian-ai-learner) | Shown on GitHub for the README edit, Actions tab, secrets settings and branch rules. |
| [01:13:45](../transcripts/2026-10-31.vtt#L2188) | GitHub Actions secrets settings | Tool used in class | Three repository secrets were created: GCP credential JSON, project ID and Google API key. |
| [01:22:57](../transcripts/2026-10-31.vtt#L2600) | GitHub Actions workflow deploy.yml | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | Read section by section; the same file was pasted into ChatGPT at 02:57:28 to produce cleanup commands. |
| [02:04:00](../transcripts/2026-10-31.vtt#L4584) | generate_json.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/generate_json.py) | The script that writes the one placeholder vector used to create the index. |
| [02:04:00](../transcripts/2026-10-31.vtt#L4584) | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) | The file the workflow builds into an image. |
| [02:34:23](../transcripts/2026-10-31.vtt#L5612) | Cloud Run, container registry, Cloud Build, Cloud Logging and Vertex AI consoles | Tool used in class | Opened one by one to show the live service, image, build history, logs and the vector search index. |
| [02:57:28](../transcripts/2026-10-31.vtt#L6588) | ChatGPT | Tool used in class | Given deploy.yml to generate delete commands, a cleanup script and a turn-off command. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [01:39:59](../transcripts/2026-10-31.vtt#L3404) **Are the cloud resources created again on every deploy?** No. The first run creates them and is slow; later runs find them and are quicker unless something changes.
- [01:41:06](../transcripts/2026-10-31.vtt#L3456) **Can GitHub be forced to deploy only on a human push, not an AI push?** Protect the main branch so nothing, including an AI tool, can commit to it without human approval; this is a GitHub setup.
- [01:46:19](../transcripts/2026-10-31.vtt#L3732) **Are the secrets sent straight to Secret Manager or only handled by GitHub Actions?** The workflow copies the Gemini key from GitHub to Secret Manager; you could also create it in Secret Manager directly for org-wide use.
- [01:48:20](../transcripts/2026-10-31.vtt#L3828) **Can Terraform do what deploy.yml does, and would it work for GKE?** Terraform also creates infrastructure from code but is not the CI/CD tool; GitHub Actions or Jenkins does that. GKE can be deployed the same way.
- [01:50:14](../transcripts/2026-10-31.vtt#L3920) **How do I get ChatGPT to write a deploy.yml that uses my variables?** Tell it which values are secrets and which are variables and ask it to keep them outside the file; it gets easier after a few projects.
- [01:57:38](../transcripts/2026-10-31.vtt#L4268) **Does GCP have something like an Azure resource group?** GCP organizes resources by project and enables APIs per project; search the docs for the closest equivalent.
- [01:59:21](../transcripts/2026-10-31.vtt#L4356) **How do I delete everything the project created?** Delete the project, or delete buckets, Cloud Run, registry images and secrets; ask an AI for the commands from deploy.yml.
- [03:08:06](../transcripts/2026-10-31.vtt#L7080) **If a user refreshes the browser during a 10 to 15 minute job, the session is lost. How to handle it?** The front end and back end must keep the run ID and reconnect to the running job; this is covered in a later project.
- [03:12:19](../transcripts/2026-10-31.vtt#L7264) **What if Google changes its console UI and breaks a production client?** The deployment depends on code and gcloud commands, not on the UI, and Google warns by email and in logs before retiring services.
- [03:25:40](../transcripts/2026-10-31.vtt#L7844) **Will resources created on the free trial cost real money?** Not unless the account is upgraded to a full account; resources may be removed when credit ends. Delete the project anyway.
- [03:58:08](../transcripts/2026-10-31.vtt#L9452) **Can resources be turned off instead of deleted?** Some can (for example Cloud Run scaled to zero) but buckets cannot; use CLI commands, not the console, and the app will not work while stopped.
- [04:12:43](../transcripts/2026-10-31.vtt#L10240) **Are GitHub secrets an acceptable alternative to Secret Manager in real work?** Yes, teams often do this; secrets are not readable once stored. Cloud Run was chosen because it is managed and autoscales.

## Assignments

- Revise the project and run the whole deployment yourself, following the README step by step.
- Read the logs of each pipeline step, and if a run stops, check the failed step and re-run.
- Delete the project or all created resources after testing to avoid charges.

## About the recording

- Recording starts at 00:11:46; the next-project preview begins at 00:15:11.
- Open Q&A begins at 03:05:06.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 31: Dockerizing Meridian AI and preparing for GCP deploy](../classes/2026-10-25-dockerizing-meridian-ai-and-preparing-for-gcp.md) · [All classes](../classes/README.md) · [Class 33: CrossExam kickoff: the FDE view, client and solution map](../classes/2026-11-01-crossexam-kickoff-the-fde-view-client-and.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
