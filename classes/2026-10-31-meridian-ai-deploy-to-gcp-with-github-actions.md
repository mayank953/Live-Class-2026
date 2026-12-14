# Class 32 · Sat 31 Oct 2026 · Meridian AI: deploy to GCP with GitHub Actions

> The class prepared a Google Cloud project, gave GitHub a service-account key, and let one deploy.yml provision storage, vector search and Cloud Run, then cleaned up.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-31.vtt](../transcripts/2026-10-31.vtt) · **Recording:** 4 h 24 min · **Full notes:** [2026-10-31-meridian-ai-deployment-to-gcp.md](../notes/2026-10-31-meridian-ai-deployment-to-gcp.md)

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

The recording starts at 00:11:46 with a preview of the next project (CrossExam, a shipment-document checker) and a plan for the next weeks. The class then prepared GCP (billing, budget alert, Gemini key, project ID), explained infrastructure as code, and created a GitHub deployer service account with a JSON key. The key, project ID and Gemini key went into GitHub Actions secrets, a README edit triggered the first run, and deploy.yml was read step by step while it ran. After the first run failed once on a resource error and a second run succeeded, the live Cloud Run app was toured (Cloud Run scaling, registry, Cloud Build, logging, Vertex AI), then cleanup commands were generated. About two hours of open Q&A followed.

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
| [00:15:11](../transcripts/2026-10-31.vtt#L92) | Next project preview | Shows the next project (CrossExam): supplier and shipment documents checked against purchase orders, on LangChain v1, Celery, Redis, PostgreSQL, FastAPI, React and GKE Autopilot. |
| [00:26:22](../transcripts/2026-10-31.vtt#L520) | Money first: budget and cap | Opens GCP billing; explains the 300 dollar trial, budget alerts versus spend cap enforcement, and why a hard cap can take an app down. |
| [00:29:32](../transcripts/2026-10-31.vtt#L608) | Gemini key in AI Studio | Creates keys from a separate account and from the GCP account, warns that free credit for Gemini is unreliable, and says the keys will be deleted. |
| [00:37:33](../transcripts/2026-10-31.vtt#L876) | Why infrastructure as code | Explains why resources are not created by hand and defines infrastructure as code with dev and prod examples. |
| [00:40:57](../transcripts/2026-10-31.vtt#L988) | Four identities | Covers you at the terminal, the robot with a key file, keyless Workload Identity Federation, and the app's own Cloud Run identity; this class uses the key file. |
| [00:44:10](../transcripts/2026-10-31.vtt#L1096) | Create the deployer service account | In Cloud Shell, exports the project ID, sets the gcloud project, creates the GitHub deployer account and grants Editor and IAM Admin roles. |
| [00:51:50](../transcripts/2026-10-31.vtt#L1392) | Key creation blocked by policy | Hits the failed-precondition error, lists the organization, makes himself org policy admin, disables the policy for the project, and finally creates the key (after reconnecting at 01:05:23). |
| [01:13:45](../transcripts/2026-10-31.vtt#L2188) | Add three GitHub secrets | Pastes the key JSON, project ID and Gemini key into repository Actions secrets; warns to keep the key out of Git and to revoke it if leaked. |
| [01:21:24](../transcripts/2026-10-31.vtt#L2528) | Trigger first run with a README edit | Edits README.md and commits so the pipeline starts; explains that GitHub runs it and nothing is deployed to GitHub. |
| [01:22:57](../transcripts/2026-10-31.vtt#L2600) | Reading deploy.yml: triggers, env, job | Walks the workflow name, push-to-main and manual triggers, skip ci, shared env values, region us-central1 and the single job on ubuntu-latest. |
| [01:40:25](../transcripts/2026-10-31.vtt#L3420) | Doubts and first run fails | Answers branch protection for AI pushes, Terraform versus GitHub Actions, then the run fails with a not-enough-resources error and is re-run with another README commit. |
| [02:04:00](../transcripts/2026-10-31.vtt#L4584) | Vector index, endpoint, secrets, deploy | Explains init embedding file, index metadata, 60-second polling up to 45 times, index endpoint, Secret Manager copy of the Gemini key, image build and gcloud run deploy. |
| [02:32:42](../transcripts/2026-10-31.vtt#L5548) | Tour of GCP services and AWS/Azure equivalents | Opens Cloud Run, container registry, Cloud Build, storage, logging and Vertex AI vector search, mapping each to AWS and Azure. |
| [02:48:08](../transcripts/2026-10-31.vtt#L6228) | Cloud Run autoscaling | Shows the scaling slider, max and min instances, warm instances, the 60 percent utilisation rule and concurrency 50. |
| [02:57:28](../transcripts/2026-10-31.vtt#L6588) | Cleanup script | Pastes deploy.yml into ChatGPT to get delete commands and a Cloud Shell cleanup script, and shows a rerun with an unchanged index taking only seconds. |
| [03:05:06](../transcripts/2026-10-31.vtt#L6940) | Wrap-up and open Q&A begins | Announces a YouTube video and the next LangChain-based project, then opens the floor for questions. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:23:18](../transcripts/2026-10-31.vtt#L384) | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Opened and checked that the link works for everyone; the instructor says he plans to move hosting. |
| [00:26:22](../transcripts/2026-10-31.vtt#L520) | Google Cloud console and billing pages | not in the repo | Used to show the trial, linked billing account, budgets and spend cap. |
| [00:29:32](../transcripts/2026-10-31.vtt#L608) | Google AI Studio | not in the repo | Used to create the Gemini API key, first from a separate account then from the GCP account. |
| [00:44:10](../transcripts/2026-10-31.vtt#L1096) | Google Cloud Shell terminal | not in the repo | Run gcloud commands to set the project, create the service account, change the org policy and create the key. |
| [00:42:36](../transcripts/2026-10-31.vtt#L1040) | Project README (service account steps) | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | Commands for the service account, roles and key were copied from the README; also edited later to trigger the pipeline. |
| [01:26:11](../transcripts/2026-10-31.vtt#L2752) | Meridian AI learner repository | [github.com](https://github.com/mayank953/meridian-ai-learner) | Shown on GitHub for the README edit, Actions tab, secrets settings and branch rules. |
| [01:13:45](../transcripts/2026-10-31.vtt#L2188) | GitHub Actions secrets settings | not in the repo | Three repository secrets were created: GCP credential JSON, project ID and Google API key. |
| [01:22:57](../transcripts/2026-10-31.vtt#L2600) | GitHub Actions workflow deploy.yml | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | Read section by section; the same file was pasted into ChatGPT at 02:57:28 to produce cleanup commands. The file is called deploy.yml or deploy.yaml in speech. |
| [02:04:00](../transcripts/2026-10-31.vtt#L4584) | generate_json.py | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/generate_json.py) | Mentioned as the script that writes the one placeholder vector used to create the index. |
| [02:04:00](../transcripts/2026-10-31.vtt#L4584) | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) | Referred to as the file the workflow builds into an image; not opened on screen. |
| [02:34:23](../transcripts/2026-10-31.vtt#L5612) | Cloud Run, container registry, Cloud Build, Cloud Logging and Vertex AI consoles | not in the repo | Opened one by one to show the live service, image, build history, logs and the vector search index. |
| [02:57:28](../transcripts/2026-10-31.vtt#L6588) | ChatGPT | not in the repo | Given deploy.yml to generate delete commands, a cleanup script and a turn-off command. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [01:39:59](../transcripts/2026-10-31.vtt#L3404) **Are the cloud resources created again on every deploy?** No. The first run creates them and is slow; later runs find them and are quicker unless something changes.
- [01:41:06](../transcripts/2026-10-31.vtt#L3456) **Can GitHub be forced to deploy only on a human push, not an AI push?** Protect the main branch so nothing, including an AI tool, can commit to it without human approval; this is a GitHub setup issue.
- [01:46:19](../transcripts/2026-10-31.vtt#L3732) **Are the secrets sent straight to Secret Manager or only handled by GitHub Actions?** The workflow copies the Gemini key from GitHub to Secret Manager; you could also create it in Secret Manager directly for org-wide use.
- [01:48:20](../transcripts/2026-10-31.vtt#L3828) **Can Terraform do what deploy.yml does, and would it work for GKE?** Terraform also creates infrastructure from code but is not the CI/CD tool; GitHub Actions or Jenkins does that. GKE can be deployed the same way.
- [01:50:14](../transcripts/2026-10-31.vtt#L3920) **How do I get ChatGPT to write a deploy.yml that uses my variables?** Tell it which values are secrets and which are variables and ask it to keep them outside the file; expect a few projects before it feels natural.
- [01:57:38](../transcripts/2026-10-31.vtt#L4268) **Does GCP have something like an Azure resource group?** The instructor was not sure; he said GCP works by enabling APIs per project and suggested searching for it.
- [01:59:21](../transcripts/2026-10-31.vtt#L4356) **How do I delete everything the project created?** Delete the project, or delete buckets, Cloud Run, registry images and secrets; ask an AI for the commands from deploy.yml.
- [03:08:06](../transcripts/2026-10-31.vtt#L7080) **If a user refreshes the browser during a 10 to 15 minute job, the session is lost. How to handle it?** The front end and back end must keep the run ID and reconnect to the running job; not handled in this project, promised for later ones.
- [03:12:19](../transcripts/2026-10-31.vtt#L7264) **What if Google changes its console UI and breaks a production client?** The deployment depends on code and gcloud commands, not on the UI, and Google warns by email and in logs before retiring services.
- [03:25:40](../transcripts/2026-10-31.vtt#L7844) **Will resources created on the free trial cost real money?** Not unless the account is upgraded to a full account; resources may be removed when credit ends. Delete the project anyway.
- [03:58:08](../transcripts/2026-10-31.vtt#L9452) **Can resources be turned off instead of deleted?** Some can (for example Cloud Run scaled to zero) but buckets cannot; use CLI commands, not the console, and the app will not work while stopped.
- [04:12:43](../transcripts/2026-10-31.vtt#L10240) **Are GitHub secrets an acceptable alternative to Secret Manager in real work?** Yes, teams often do this; secrets are not readable once stored. Cloud Run was chosen because it is managed and autoscales.

## Assignments

- Revise the project and run the whole deployment yourself, following the README step by step.
- Expect the first run to fail; read the failed step and debug it.
- Delete the project or all created resources after testing to avoid charges.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [00:15:11](../transcripts/2026-10-31.vtt#L92) | The exact project name was not clearly recoverable from the transcript. | The next project is named CrossExam (spoken as cross-exam/cross-examples) at 00:15:11 and again at 03:18:01. |
| [00:51:50](../transcripts/2026-10-31.vtt#L1392) | The instructor changed an organization policy so the key could be created. | He first gave himself the org policy admin role at organization level, then disabled the key-blocking policy for the project, and only then created the key. |
| [03:05:06](../transcripts/2026-10-31.vtt#L6940) | The Q&A after the break is excluded and only teaching is covered. | About two hours of Q&A and career talk follows from 03:05:06 to 04:24:52 (Terraform, scaling, interviews, DSA, roles); the notes do not record the project-related answers, such as the refresh-during-job question at 03:08:06. |
| [01:26:11](../transcripts/2026-10-31.vtt#L2752) | The instructor demonstrated adding skip ci to a commit message. | He only explained that skip ci in a commit message avoids a run; the demonstrated runs were README edits that did trigger the pipeline. |
| [01:40:25](../transcripts/2026-10-31.vtt#L3420) | The first deployment is described as one long provisioning run. | The first run failed with a not-enough-resources error at 01:40:25 and was re-run with a second README commit; the successful run is the second one. |

## About the recording

- Recording starts at 00:11:46, a few minutes after class began.
- Speech-to-text is rough: gcloud commands and role names are often garbled, so exact commands must come from README.md and deploy.yml.
- Mixed-language chatter and speaker overlap in the Q&A after 03:30:00 make some lines unclear.
- A screen-share and audio break occurs around 00:53:04 to 00:54:31 when the instructor swaps laptops; the Cloud Shell session also dropped before 01:05:23.
- The class ends at 04:24:52 with the last student question about where to find the repository.

---

← [Class 31: Dockerizing Meridian AI and preparing for GCP deploy](../classes/2026-10-25-dockerizing-meridian-ai-and-preparing-for-gcp.md) · [All classes](../classes/README.md) · [Class 33: CrossExam kickoff: the FDE view, client and solution map](../classes/2026-11-01-crossexam-kickoff-the-fde-view-client-and.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
