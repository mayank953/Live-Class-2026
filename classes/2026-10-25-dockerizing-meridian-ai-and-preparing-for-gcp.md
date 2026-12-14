# Class 31 · Sun 25 Oct 2026 · Dockerizing Meridian AI and preparing for GCP deploy

> Meridian AI is put into a Docker container and run locally, then the GCP services, billing and GitHub Actions set-up for the cloud deployment are explained.

**Module:** [Project 1: Meridian AI](../modules/06-meridian-ai) · **Transcript:** [2026-10-25.vtt](../transcripts/2026-10-25.vtt) · **Recording:** 3 h 52 min · **Full notes:** [2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md](../notes/2026-10-25-containerizing-and-preparing-meridian-ai-for-gcp-deployment.md)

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

The class opens Part 2 of the Meridian AI project and explains why Docker is needed, using a noodles analogy. The Dockerfile is read line by line (Node 20 Alpine frontend stage, Python 3.12 slim backend stage), then the image is built, run, inspected and stopped on the instructor's laptop. After a break, each GCP service used in the project is explained in the console (Cloud Run, Cloud Build, Artifact Registry, Cloud Storage, Vertex AI, Secret Manager, IAM, logging, billing), followed by account, gcloud and GitHub secrets set-up and a walk through the deploy.yml workflow. The actual cloud deployment is not run; it is left for the next class. About an hour of open Q&A follows.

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
| [00:08:22](../transcripts/2026-10-25.vtt#L329) | Part 2 goal and plan | Instructor says Part 1 (local build) is done and this part is to containerize the app and then push it to GCP. |
| [00:13:12](../transcripts/2026-10-25.vtt#L524) | Laptop to container overview | Explains the flow from code to Dockerfile, image, container, then GitHub, registry and Cloud Run, and the four terms Dockerfile, image, container, registry. |
| [00:28:45](../transcripts/2026-10-25.vtt#L1234) | Why Docker: ship and noodles analogies | Explains the 'works on my machine' problem with the ship image and instant noodles, and the difference between image and container. |
| [00:39:38](../transcripts/2026-10-25.vtt#L1789) | Dockerfile frontend stage | Walks through node:20-alpine, WORKDIR, copying package files first, npm ci versus npm install, and npm run build. |
| [00:47:26](../transcripts/2026-10-25.vtt#L2194) | Dockerfile backend stage | Covers python 3.12 slim, apt-get, requirements.txt, pip install, copying the backend and the built frontend, EXPOSE 8080 and the uvicorn command. |
| [00:50:30](../transcripts/2026-10-25.vtt#L2334) | git pull and what .dockerignore leaves out | Pulls the repo, then lists what is kept out of the image: env files, git and editor folders, node_modules, dist, logs and Python cache files. |
| [01:04:35](../transcripts/2026-10-25.vtt#L2949) | Build the image in Docker Desktop | Starts Docker Desktop, runs docker build, gets a 1.79 GB image and shows that rebuilds are cached and take seconds. |
| [01:18:29](../transcripts/2026-10-25.vtt#L3774) | Run the container, logs and health check | Runs the container, checks docker ps, docker logs and the health endpoint, then opens localhost and uploads a sample PDF. |
| [01:26:18](../transcripts/2026-10-25.vtt#L4249) | Exec into container, stop, volumes, cloud storage | Uses docker exec to look inside, stops and removes the container, explains that its disk is temporary and why the cloud needs GCS and Vertex AI storage; lists common errors including the ARM64 versus x86 issue. |
| [01:44:26](../transcripts/2026-10-25.vtt#L4814) | GCP console tour and new project | Explains the free trial, creates a project named Meridian AI, and tours the project picker, project ID and Cloud Shell. |
| [01:50:44](../transcripts/2026-10-25.vtt#L5124) | Services used by the project | Explains Gemini API, Vertex AI embeddings, Cloud Logging, vector search, Cloud Storage, Secret Manager, IAM, Cloud Build, Artifact Registry and Cloud Run, with AWS and Azure equivalents. |
| [02:11:18](../transcripts/2026-10-25.vtt#L6234) | Logging, billing and budget | Explains Cloud Logging, shows billing and sets a budget with alert thresholds, and notes the extra APIs that are switched on but unused. |
| [02:22:00](../transcripts/2026-10-25.vtt#L6844) | App mode local versus cloud and cost map | Shows the one app-mode switch between Chroma and Vector Search and between local folders and GCS, then what keeps billing after deploy and why deleting the project stops it. |
| [02:31:14](../transcripts/2026-10-25.vtt#L7369) | Account, project ID, gcloud CLI, API key | Covers the five preparation steps: trial account, project, budget alert, gcloud CLI with gcloud auth login and auth list, and an AI Studio API key, plus common errors. |
| [02:40:22](../transcripts/2026-10-25.vtt#L7839) | GitHub secrets and deploy.yml walk-through | Explains the three GitHub secrets and walks through deploy.yml: enable APIs, create the bucket, vector search index and endpoint, secret manager, cloud build submit and Cloud Run deploy. |
| [02:53:42](../transcripts/2026-10-25.vtt#L8794) | Open Q&A with students | Students ask about switching to GPT, API key credits, secrets, interviews, cleanup, Docker versus deployment.yaml, scaling, cost and careers. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:25:37](../transcripts/2026-10-25.vtt#L1084) | Meridian AI course slides (Project 1 deck) | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Interactive deck used for the Docker and GCP explanations; instructor says he will share it later because the app is heavy to host. |
| [00:50:30](../transcripts/2026-10-25.vtt#L2334) | Meridian AI learner repository | [github.com](https://github.com/mayank953/meridian-ai-learner) | Instructor does a git pull on his Meridian reference copy and tells learners to use this repo for deployment. |
| [00:24:03](../transcripts/2026-10-25.vtt#L1024) | Dockerfile | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/Dockerfile) | Read line by line for the frontend and backend stages, then used for docker build. |
| [00:58:17](../transcripts/2026-10-25.vtt#L2669) | .dockerignore | [github.com](https://github.com/mayank953/meridian-ai-learner/tree/main/.dockerignore) | Shown briefly as the list of files Docker leaves out; instructor also mentions commenting out the .env line. |
| [01:00:00](../transcripts/2026-10-25.vtt#L2759) | .env.example | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.env.example) | Copied to .env with a working Gemini key for the local container run. |
| [01:03:04](../transcripts/2026-10-25.vtt#L2849) | Docker commands file | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/Docker_commands.txt) | Source of the docker build, run, logs, exec, stop and rm commands; learners are told to pull the repo to get it. |
| [01:04:35](../transcripts/2026-10-25.vtt#L2949) | Docker Desktop | not in the repo | Used to build the image, list images and watch the container turn green. |
| [01:19:59](../transcripts/2026-10-25.vtt#L3864) | Sample PDF from sample_docs | not in the repo | A PDF was dragged into the running container's web app to test ingestion; the exact file name is not clear in the transcript. |
| [01:44:26](../transcripts/2026-10-25.vtt#L4814) | Google Cloud console | not in the repo | Creates the Meridian AI project, shows Cloud Shell, Cloud Run, Cloud Storage, Vertex AI, Secret Manager, IAM and billing pages. |
| [02:32:44](../transcripts/2026-10-25.vtt#L7444) | gcloud CLI | not in the repo | Shows gcloud is installed and runs gcloud auth login and gcloud auth list. |
| [02:29:43](../transcripts/2026-10-25.vtt#L7274) | Google AI Studio | not in the repo | Where to create the Gemini API key. |
| [01:52:18](../transcripts/2026-10-25.vtt#L5189) | GitHub Actions deploy workflow | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | Shown first as the deployment pipeline, then walked through step by step at the end of class. |
| [02:40:22](../transcripts/2026-10-25.vtt#L7839) | Repo README with gcloud service-account commands | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | Instructor points to the commands that create the service account and JSON key; transcript says Readme, the exact file (README or DEPLOY.md) is not confirmed. |

## Code folders

- [`modules/06-meridian-ai`](../modules/06-meridian-ai)
- <https://github.com/mayank953/meridian-ai-learner>

## Questions from class

- [00:28:45](../transcripts/2026-10-25.vtt#L1234) **Is Docker Desktop paid, and can the app not just run directly?** Docker Desktop is free to use here. The app can run without Docker, but Docker is needed to package it for the cloud.
- [00:38:06](../transcripts/2026-10-25.vtt#L1709) **Is a container a virtual server, and why use Docker instead of venv or uv?** A container uses the host's resources and packages the whole environment; venv or uv only isolates Python libraries, so Docker is the better way to keep everything in line.
- [00:44:17](../transcripts/2026-10-25.vtt#L2029) **Why copy package.json and the lock file before the whole frontend?** So the library install layer can be cached and fails early; package.json is the main file and the lock file pins exact versions.
- [00:56:42](../transcripts/2026-10-25.vtt#L2599) **Frontend and backend run separately locally, so how do they run in one Dockerfile?** The Docker version builds the frontend into static files and serves them from the same container as the backend.
- [01:23:09](../transcripts/2026-10-25.vtt#L4064) **Where is the uploaded PDF stored in the container?** Inside the container's app folder, in a hidden Meridian folder (found with ls -a). It disappears when the container is deleted.
- [01:29:21](../transcripts/2026-10-25.vtt#L4424) **How do uploaded files, vectors and logs survive in the cloud?** They are moved out of the container to Cloud Storage, Vertex AI Vector Search and a log copy to the bucket at shutdown.
- [01:48:56](../transcripts/2026-10-25.vtt#L5069) **Can the project use GPT instead of Gemini?** Yes, change get_llm and the embeddings code; the embeddings must be handled separately.
- [02:20:28](../transcripts/2026-10-25.vtt#L6739) **Why not just pull a ready Docker image instead of deploying from GitHub?** The image does not create the bucket, index, secrets or APIs; those come from the deploy workflow.
- [02:55:11](../transcripts/2026-10-25.vtt#L8884) **A student changed LLM code to GPT but still gets errors. What else?** Both the LLM and the embeddings need to change; the instructor suggests trying it first.
- [02:57:25](../transcripts/2026-10-25.vtt#L9054) **Is keeping the keys in GitHub secrets the safe production way?** Yes. The workflow reads them from GitHub secrets and also stores the key in Secret Manager, so people do not handle it by hand.
- [03:06:06](../transcripts/2026-10-25.vtt#L9564) **Should services be stopped by an automated event, or the project deleted?** You can delete only the services with commands, for example a second workflow file, or delete the whole project.
- [03:10:01](../transcripts/2026-10-25.vtt#L9799) **A DevOps student asks how the Node base image in the Dockerfile relates to the Ubuntu runner in deploy.yml.** The runner is just the machine running the steps, like a Mac. The Docker image is built from the Dockerfile in the repo by gcloud build submit and pushed to the registry.
- [03:19:28](../transcripts/2026-10-25.vtt#L10419) **How does a free-tier API key get billing credit?** Create the key in a project linked to a billing account, or add money or a spend cap from billing; first try creating the key in the same project.
- [03:24:19](../transcripts/2026-10-25.vtt#L10764) **How should developers handle new library vulnerabilities?** Keep to the latest tested versions, ask an AI to check the libraries you use, and read about big vulnerabilities as they appear.
- [03:32:53](../transcripts/2026-10-25.vtt#L11349) **In the cloud, do we set the number of users and token limits?** No user count setting exists; set machine size from stress tests, Cloud Run scales on its own, and limit spend by cost rather than tokens.
- [03:42:06](../transcripts/2026-10-25.vtt#L11854) **A student who missed classes asks where to start to catch up.** Start from the project, from two weeks back, and keep working forward.

## Assignments

- Revise the class and run the Docker build and run commands yourself after class using the repo.
- Pull the repo, copy .env.example to .env and add a valid Gemini key.
- Create a GCP trial account, a dedicated project (save the project ID), a budget alert, install gcloud and get an AI Studio API key.
- Read the commands in the repo README for creating the service account JSON key; the deployment itself is done next class.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [03:51:59](../transcripts/2026-10-25.vtt#L12444) | Teaching portion is about 3 hours and the deployment continues beyond the cutoff. | Class runs about 3h52. Teaching ends near 02:51; the last hour is student Q&A and career advice. The deployment was not run and is left for the next class. |
| [02:53:42](../transcripts/2026-10-25.vtt#L8794) | The notes leave out the Q&A and advice sessions. | About an hour of student doubts on GPT models, API credits, scaling, cost, cleanup, base image versus runner, interviews and careers. |
| [00:58:17](../transcripts/2026-10-25.vtt#L2669) | The .dockerignore section gives a detailed table and long reasoning. | Only a short list of excluded items is read out; the instructor also copies .env for the local run, which the notes mention only briefly. |

## About the recording

- Speech-to-text is rough in many places (garbled words, mixed Hindi), so some details were checked by context.
- A gap between 01:30:53 and 01:39:29 suggests a break of about 8 minutes.
- Lines at 01:01:32 and 01:03:04 are very short; the instructor was working silently on his .env and key.
- Students are not named in the transcript; no names are recorded here.

---

← [Class 30: Meridian AI Part 1: API routes, main.py, logs, tests, frontend](../classes/2026-10-24-meridian-ai-part-1-api-routes-main-py-logs-tests.md) · [All classes](../classes/README.md) · [Class 32: Meridian AI: deploy to GCP with GitHub Actions](../classes/2026-10-31-meridian-ai-deploy-to-gcp-with-github-actions.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
