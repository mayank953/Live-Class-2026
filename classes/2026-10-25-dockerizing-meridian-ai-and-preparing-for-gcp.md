# Class 31 · Sun 25 Oct 2026 · Dockerizing Meridian AI and preparing for GCP deploy

> Meridian AI is put into a Docker container and run locally, then the GCP services, billing and GitHub Actions set-up for the cloud deployment are explained.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-25.vtt](../transcripts/2026-10-25.vtt) · **Recording:** 3 h 52 min · **Full notes:** [2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md](../notes/2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md)

## The class at a glance

```mermaid
flowchart LR
    A["Why Docker"] --> B["Dockerfile two stages"]
    B --> C["Build and run container"]
    C --> D["GCP services tour"]
    D --> E["Budget and gcloud setup"]
    E --> F["deploy.yml walkthrough"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Project repo | `meridian-ai-learner` | [GitHub](https://github.com/mayank953/meridian-ai-learner) | [ZIP](https://github.com/mayank953/meridian-ai-learner/archive/refs/heads/main.zip) · `git clone https://github.com/mayank953/meridian-ai-learner.git` |
| Slides | Meridian AI course slides (Project 1 deck) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Code | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) |  |
| Code | .dockerignore | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/.dockerignore) |  |
| Code | .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.env.example) |
| Doc | Docker commands file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/Docker_commands.txt) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/Docker_commands.txt) |
| Code | GitHub Actions deploy workflow | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.github/workflows/deploy.yml) |
| Doc | Repo README with gcloud service-account commands | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/README.md) |
| Transcript | `2026-10-25.vtt` | [open](../transcripts/2026-10-25.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-25.vtt) |
| Notes | `2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md` | [open](../notes/2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md) |

## What was taught

The class opened Part 2 of the Meridian AI project and explained why Docker is needed, using a noodles analogy. The Dockerfile was read line by line (Node 20 Alpine frontend stage, Python 3.12 slim backend stage), then the image was built, run, inspected and stopped. After a break, each GCP service used in the project was explained in the console (Cloud Run, Cloud Build, Artifact Registry, Cloud Storage, Vertex AI, Secret Manager, IAM, logging, billing), followed by account, gcloud and GitHub secrets set-up and a walk through the deploy.yml workflow. The cloud deployment itself is covered in the next class. About an hour of open Q&A followed.

## Main ideas

- Docker fixes the 'works on my machine' problem by writing the exact build steps in a Dockerfile.
- A Dockerfile builds an image, and a container is a running copy of that image.
- The Meridian Dockerfile builds the React frontend in one stage and the Python backend in a second stage, then serves both from one container on port 8080.
- Copying package.json and requirements.txt before the full code lets Docker cache the slow install steps.
- A container's disk is temporary, so in the cloud uploads, vectors and logs must live in managed services instead.
- The same app switches between local mode (Chroma, local folders) and cloud mode (Vertex AI Vector Search, Cloud Storage, Cloud Logging) with one app-mode setting.
- Cloud Run runs the image, Cloud Build creates it and Artifact Registry stores it; GitHub Actions runs all the gcloud commands from deploy.yml.
- Keep the service-account JSON key private and set a billing budget; vector search charges by the hour even when idle, and deleting the whole project stops all charges.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:08:22](../transcripts/2026-10-25.vtt#L329) | Part 2 goal and plan | Part 1 (local build) is done; this part containerizes the app and then prepares it for GCP. |
| [00:13:12](../transcripts/2026-10-25.vtt#L524) | Laptop to container overview | Explained the flow from code to Dockerfile, image and container, then GitHub, registry and Cloud Run, and the four terms Dockerfile, image, container, registry. |
| [00:28:45](../transcripts/2026-10-25.vtt#L1234) | Why Docker: ship and noodles analogies | Explained the 'works on my machine' problem with the ship image and instant noodles, and the difference between image and container. |
| [00:39:38](../transcripts/2026-10-25.vtt#L1789) | Dockerfile frontend stage | Walked through node:20-alpine, WORKDIR, copying package files first, npm ci versus npm install, and npm run build. |
| [00:47:26](../transcripts/2026-10-25.vtt#L2194) | Dockerfile backend stage | Covered python 3.12 slim, apt-get, requirements.txt, pip install, copying the backend and the built frontend, EXPOSE 8080 and the uvicorn command. |
| [00:50:30](../transcripts/2026-10-25.vtt#L2334) | git pull and what .dockerignore leaves out | Pulled the repo, then listed what is kept out of the image: env files, git and editor folders, node_modules, dist, logs and Python cache files. |
| [01:04:35](../transcripts/2026-10-25.vtt#L2949) | Build the image in Docker Desktop | Started Docker Desktop and ran docker build to get a 1.79 GB image. Showed that rebuilds are cached and take seconds. |
| [01:18:29](../transcripts/2026-10-25.vtt#L3774) | Run the container, logs and health check | Ran the container, checked docker ps, docker logs and the health endpoint, then opened localhost and uploaded a sample PDF. |
| [01:26:18](../transcripts/2026-10-25.vtt#L4249) | Exec into container, stop, volumes, cloud storage | Used docker exec to look inside, then stopped and removed the container. Explained that its disk is temporary and why the cloud needs GCS and Vertex AI storage. Listed common errors including the ARM64 versus x86 issue. |
| [01:44:26](../transcripts/2026-10-25.vtt#L4814) | GCP console tour and new project | Explained the free trial, created a project named Meridian AI, and toured the project picker, project ID and Cloud Shell. |
| [01:50:44](../transcripts/2026-10-25.vtt#L5124) | Services used by the project | Explained Gemini API, Vertex AI embeddings, Cloud Logging, vector search, Cloud Storage, Secret Manager, IAM, Cloud Build, Artifact Registry and Cloud Run, with AWS and Azure equivalents. |
| [02:11:18](../transcripts/2026-10-25.vtt#L6234) | Logging, billing and budget | Explained Cloud Logging, showed billing and set a budget with alert thresholds, and noted the extra APIs that are switched on. |
| [02:22:00](../transcripts/2026-10-25.vtt#L6844) | App mode local versus cloud and cost map | Showed the one app-mode switch between Chroma and Vector Search and between local folders and GCS, then what keeps billing after deploy and why deleting the project stops it. |
| [02:31:14](../transcripts/2026-10-25.vtt#L7369) | Account, project ID, gcloud CLI, API key | Covered the five preparation steps: trial account, project, budget alert, gcloud CLI with gcloud auth login and auth list, and an AI Studio API key, plus common errors. |
| [02:40:22](../transcripts/2026-10-25.vtt#L7839) | GitHub secrets and deploy.yml walk-through | Explained the three GitHub secrets and walked through deploy.yml: enable APIs, create the bucket, vector search index and endpoint, secret manager, cloud build submit and Cloud Run deploy. |
| [02:53:42](../transcripts/2026-10-25.vtt#L8794) | Open Q&A | Questions on switching to GPT, API key credits, secrets, cleanup, Docker versus deployment.yaml, scaling, cost and careers. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:25:37](../transcripts/2026-10-25.vtt#L1084) | Meridian AI course slides (Project 1 deck) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Interactive deck used for the Docker and GCP explanations. It will be shared after class. |
| [00:50:30](../transcripts/2026-10-25.vtt#L2334) | Meridian AI learner repository | [github.com](https://github.com/mayank953/meridian-ai-learner) | The reference copy was updated with git pull. Learners use this repo for deployment. |
| [00:24:03](../transcripts/2026-10-25.vtt#L1024) | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) | Read line by line for the frontend and backend stages, then used for docker build. |
| [00:58:17](../transcripts/2026-10-25.vtt#L2669) | .dockerignore | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/.dockerignore) | Shown as the list of files Docker leaves out. |
| [01:00:00](../transcripts/2026-10-25.vtt#L2759) | .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | Copied to .env with a Gemini key for the local container run. |
| [01:03:04](../transcripts/2026-10-25.vtt#L2849) | Docker commands file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/Docker_commands.txt) | Source of the docker build, run, logs, exec, stop and rm commands. Pull the repo to get it. |
| [01:04:35](../transcripts/2026-10-25.vtt#L2949) | Docker Desktop | Tool used in class | Used to build the image, list images and watch the container turn green. |
| [01:19:59](../transcripts/2026-10-25.vtt#L3864) | Sample PDF from sample_docs | Live demo in class | A sample PDF was dragged into the running container's web app to test ingestion. |
| [01:44:26](../transcripts/2026-10-25.vtt#L4814) | Google Cloud console | Tool used in class | Used to create the Meridian AI project and show Cloud Shell, Cloud Run, Cloud Storage, Vertex AI, Secret Manager, IAM and billing pages. |
| [02:32:44](../transcripts/2026-10-25.vtt#L7444) | gcloud CLI | Tool used in class | Showed gcloud is installed and ran gcloud auth login and gcloud auth list. |
| [02:29:43](../transcripts/2026-10-25.vtt#L7274) | Google AI Studio | Tool used in class | Where to create the Gemini API key. |
| [01:52:18](../transcripts/2026-10-25.vtt#L5189) | GitHub Actions deploy workflow | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | Shown first as the deployment pipeline, then walked through step by step at the end of class. |
| [02:40:22](../transcripts/2026-10-25.vtt#L7839) | Repo README with gcloud service-account commands | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | Points to the commands that create the service account and JSON key. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:28:45](../transcripts/2026-10-25.vtt#L1234) **Is Docker Desktop paid, and can the app not just run directly?** Docker Desktop is free to use here. The app can run without Docker, but Docker is needed to package it for the cloud.
- [00:38:06](../transcripts/2026-10-25.vtt#L1709) **Is a container a virtual server, and why use Docker instead of venv or uv?** A container uses the host's resources and packages the whole environment; venv or uv only isolates Python libraries, so Docker keeps everything consistent.
- [00:44:17](../transcripts/2026-10-25.vtt#L2029) **Why copy package.json and the lock file before the whole frontend?** So the library install layer can be cached and fails early; package.json is the main file and the lock file pins exact versions.
- [00:56:42](../transcripts/2026-10-25.vtt#L2599) **Frontend and backend run separately locally, so how do they run in one Dockerfile?** The Docker version builds the frontend into static files and serves them from the same container as the backend.
- [01:23:09](../transcripts/2026-10-25.vtt#L4064) **Where is the uploaded PDF stored in the container?** Inside the container's app folder, in a hidden Meridian folder (found with ls -a). It disappears when the container is deleted.
- [01:29:21](../transcripts/2026-10-25.vtt#L4424) **How do uploaded files, vectors and logs survive in the cloud?** They are moved out of the container to Cloud Storage and Vertex AI Vector Search, with a log copy sent to the bucket at shutdown.
- [01:48:56](../transcripts/2026-10-25.vtt#L5069) **Can the project use GPT instead of Gemini?** Yes, change get_llm and the embeddings code; the embeddings must be handled separately.
- [02:20:28](../transcripts/2026-10-25.vtt#L6739) **Why not just pull a ready Docker image instead of deploying from GitHub?** The image does not create the bucket, index, secrets or APIs; those come from the deploy workflow.
- [02:55:11](../transcripts/2026-10-25.vtt#L8884) **After changing the LLM code to GPT, what else needs to change?** Both the LLM and the embeddings need to change, so try that first.
- [02:57:25](../transcripts/2026-10-25.vtt#L9054) **Is keeping the keys in GitHub secrets the safe production way?** Yes. The workflow reads them from GitHub secrets and also stores the key in Secret Manager, so people do not handle it by hand.
- [03:06:06](../transcripts/2026-10-25.vtt#L9564) **Should services be stopped by an automated event, or the project deleted?** You can delete only the services with commands, for example in a second workflow file, or delete the whole project.
- [03:10:01](../transcripts/2026-10-25.vtt#L9799) **How does the Node base image in the Dockerfile relate to the Ubuntu runner in deploy.yml?** The runner is just the machine running the steps, like a Mac. The Docker image is built from the Dockerfile in the repo by gcloud build submit and pushed to the registry.
- [03:19:28](../transcripts/2026-10-25.vtt#L10419) **How does a free-tier API key get billing credit?** Create the key in a project linked to a billing account, or add money or a spend cap from billing; first try creating the key in the same project.
- [03:24:19](../transcripts/2026-10-25.vtt#L10764) **How should developers handle new library vulnerabilities?** Keep to the latest tested versions, ask an AI to check the libraries you use, and read about big vulnerabilities as they appear.
- [03:32:53](../transcripts/2026-10-25.vtt#L11349) **In the cloud, do we set the number of users and token limits?** No user count setting exists; set machine size from stress tests, Cloud Run scales on its own, and limit spend by cost rather than tokens.

## Assignments

- Revise the class and run the Docker build and run commands yourself after class using the repo.
- Pull the repo, copy .env.example to .env and add a valid Gemini key.
- Create a GCP trial account, a dedicated project (save the project ID), a budget alert, install gcloud and get an AI Studio API key.
- Read the commands in the repo README for creating the service account JSON key; the deployment itself is done next class.

## About the recording

- Teaching starts at 00:08:22.
- A break is taken between 01:30:53 and 01:39:29.
- Open Q&A begins at 02:53:42.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 30: Meridian AI Part 1: API routes, main.py, logs, tests, frontend](../classes/2026-10-24-meridian-ai-part-1-api-routes-main-py-logs-tests.md) · [All classes](../classes/README.md) · [Class 32: Meridian AI: deploy to GCP with GitHub Actions](../classes/2026-10-31-meridian-ai-deploy-to-gcp-with-github-actions.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
