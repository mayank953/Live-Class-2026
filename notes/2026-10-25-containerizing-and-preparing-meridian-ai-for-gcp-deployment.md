# 🏗️ Class: Containerizing and Preparing Meridian AI for GCP Deployment
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal  
**⏱️ Duration:** ~3 hours (teaching portion only) | **📅 Session:** 25 October 2026  
**🔗 Meridian Repo:** [https://github.com/mayank953/meridian-ai-learner](https://github.com/mayank953/meridian-ai-learner)  
**📊 Meridian Presentation:** [https://meridian-ai-course.netlify.app/](https://meridian-ai-course.netlify.app/)

---

## 📰 Quick Updates

- **Part 1 — local application development — is complete.** The Meridian AI Learners application has its backend, frontend, agent workflow, RAG functionality, API layer, and local development setup.
- **Part 2 begins with containerization.** Before deploying to Google Cloud Platform (GCP), the complete application is packaged into a Docker image and tested locally inside a container.
- **The deployment target is GCP Cloud Run.** The project will use GitHub Actions to automate provisioning, image building, and deployment rather than manually creating every cloud resource in the console.
- **The repository is the source of truth for deployment.** The instructor recommends using the shared GitHub repository as the reference implementation because the classroom code may have changed during development and may not contain every final file.
- **The project is designed to switch between local and cloud services.** The same application code uses local components during development and managed GCP services after changing the application mode.

---

## 🧭 1. From Local Development to Deployment

### Where Part 1 ended

The earlier sessions focused on building the complete Meridian application and understanding its modules. The application includes:

- A **FastAPI backend** that exposes the application's functionality through HTTP endpoints.
- A **React frontend** that provides the user interface.
- A procurement audit workflow using agents and tools.
- A RAG pipeline for document ingestion and question answering.
- Configuration, logging, tests, and supporting application modules.

The application already runs locally. The next task is to make it portable and deployable.

### The deployment sequence

The class follows this progression:

1. **Local application:** Python, Node.js, dependencies, and environment variables are installed on the developer's machine.
2. **Dockerfile:** A text file describes the steps required to assemble the application environment.
3. **Docker image:** Docker executes those instructions and creates a packaged, read-only image.
4. **Docker container:** A running instance of that image executes the application.
5. **Image registry:** The built image is stored in a registry so a cloud service can retrieve it.
6. **Cloud Run:** GCP runs the container and provides an address through which users can access the application.

```mermaid
flowchart TD
    A["Source code in GitHub"] --> B["Dockerfile"]
    B --> C["Docker image"]
    C --> D["Local Docker container"]
    C --> E["Artifact Registry"]
    E --> F["Cloud Run"]
    F --> G["Public application URL"]
```

The key idea is that the Docker image should contain the application and the dependencies required to run it. The cloud does not need to recreate the instructor's laptop environment.

### The four Docker terms to know

| Term | Meaning | Meridian example |
|---|---|---|
| **Dockerfile** | A text file containing build instructions | Defines how to build the frontend and backend |
| **Image** | The packaged, read-only result of a Docker build | The Meridian application image |
| **Container** | A running instance of an image | The local Meridian application running through Docker |
| **Registry** | A service that stores and distributes images | Artifact Registry in GCP |

A Docker image can be used to create multiple containers. The image is the packaged blueprint; the container is the running instance. A container has its own start/stop lifecycle and can be stopped or removed without necessarily deleting the image.

### Why Docker is needed: “It works on my machine”

A project may work on its developer's laptop because that machine already has:

- The required programming language and runtime versions.
- The correct libraries and package versions.
- Operating-system tools and other dependencies.
- Environment variables and configuration.
- The correct order of installation and startup steps.

When the same source code is moved to another machine, those assumptions may not hold. A teammate or testing environment may have a different Python or Node.js version, missing libraries, or a different installation order.

Docker addresses this by defining the environment and build process explicitly. If the required steps and dependencies are captured correctly, the image can be run on another machine that has Docker, reducing differences between environments.

A virtual environment such as `venv` or `uv` helps isolate Python dependencies, but Docker packages a broader application environment, including the runtime and other required system-level components.

### The instant-noodles analogy

Mayank used an instant-noodles example to explain reproducibility:

- Without fixed instructions, different people may use different amounts of water, add ingredients at different stages, or prepare the same noodles differently.
- With a pre-portioned package and consistent instructions, the result becomes much more repeatable.
- Docker follows the same principle: the application, its dependencies, and its setup instructions are packaged together so the environment is consistent.

The analogy is about **reproducibility**, not about Docker being a complete virtual machine.

---

## 🧱 2. Understanding the Meridian Dockerfile

The Dockerfile is a plain-text build recipe. It specifies the base image, working directory, dependencies to install, files to copy, ports to expose, and command used to start the application.

The Meridian Dockerfile uses separate build stages for the frontend and backend. This lets Docker prepare the frontend assets and the Python application in a controlled sequence.

### 2.1 Frontend build stage

The frontend stage uses **Node 20 Alpine** as its base image.

- **Node 20** supplies the Node.js runtime and npm tooling needed to build the React application.
- **Alpine Linux** is a lightweight Linux distribution, so the base image has a relatively small footprint.
- The stage is named `frontend-builder`, allowing a later stage to copy the generated frontend build output from it.

The sequence is:

1. Start from the Node 20 Alpine base image.
2. Set the working directory to the frontend directory inside the image.
3. Copy `package.json` and `package-lock.json` first.
4. Install the frontend dependencies.
5. Copy the remaining frontend source code.
6. Run the frontend build command.
7. Produce the static build output, normally in the `dist` directory.

The important Dockerfile concepts are:

| Instruction / file | Purpose |
|---|---|
| `FROM node:20-alpine AS frontend-builder` | Starts the frontend build stage and gives it a name |
| `WORKDIR` | Sets the directory in which subsequent commands execute |
| `COPY` | Copies files from the build context into the image |
| `package.json` | Declares the frontend package dependencies and scripts |
| `package-lock.json` | Records the resolved dependency tree and versions |
| `npm ci` | Installs dependencies from the lockfile in a reproducible way |
| `npm install` | Installs dependencies when a lockfile is unavailable |
| `npm run build` | Builds the production frontend assets |
| `dist` | Contains the generated static frontend output |

### Why copy the package files before the source code?

The Dockerfile copies the dependency manifests before copying the entire frontend directory. This is intentional.

Docker can cache build layers. If only application source files change, the dependency-installation layer may still be reusable. If the package manifests change, Docker needs to rebuild the dependency layer.

This ordering can make subsequent builds faster.

### `package.json` versus `package-lock.json`

- **`package.json`** describes the packages the project depends on and the allowed version ranges.
- **`package-lock.json`** records the resolved dependency tree, including the specific package versions and dependency relationships used for installation.

The class compared this to Python dependency management:

| JavaScript / npm | Python project analogy |
|---|---|
| `package.json` | Dependency declarations such as `pyproject.toml` |
| `package-lock.json` | A lockfile such as `uv.lock` |
| `npm ci` | Reproducible installation from the lockfile |
| `npm install` | Installing dependencies and potentially updating the lockfile |

The transcript discusses version-range symbols in package declarations. For example, a caret (`^`) generally allows compatible minor and patch updates within the same major version, while the lockfile records the resolved versions used by the installation. The exact rules depend on the version range and package manager semantics.

### Why use `npm ci`?

`npm ci` is intended for clean, repeatable installs in automated environments. It uses the lockfile rather than resolving a new dependency tree from scratch.

The demonstrated Dockerfile logic checks whether the lockfile exists:

- If `package-lock.json` exists, use `npm ci`.
- Otherwise, use `npm install`.

After dependency installation, the complete frontend source is copied and `npm run build` creates the production assets.

---

### 2.2 Backend build stage

The backend stage uses **Python 3.12 Slim** as its base image. It starts a separate stage rather than relying on the Node.js build stage as its runtime.

The sequence described in class is:

1. Start from the Python 3.12 Slim image.
2. Set the backend working directory.
3. Configure Python environment variables.
4. Install required operating-system packages.
5. Copy `requirements.txt`.
6. Install Python dependencies.
7. Copy the backend source code.
8. Copy the compiled frontend assets from the frontend build stage.
9. Expose port `8080`.
10. Start the FastAPI application using Uvicorn.

Important concepts:

| Instruction / setting | Purpose |
|---|---|
| `FROM python:3.12-slim` | Starts the Python backend stage |
| `WORKDIR` | Sets the backend working directory |
| `PYTHONDONTWRITEBYTECODE` | Prevents Python from writing `.pyc` bytecode files |
| `PYTHONUNBUFFERED` | Makes Python output appear without normal output buffering delays |
| `apt-get update` | Refreshes the operating-system package index |
| `apt-get install` | Installs required OS-level packages |
| `requirements.txt` | Lists Python dependencies |
| `pip install --no-cache-dir -r requirements.txt` | Installs Python dependencies without retaining pip's download cache |
| `COPY --from=frontend-builder` | Copies the frontend build output from the earlier stage |
| `EXPOSE 8080` | Documents the port the application listens on |
| Uvicorn startup command | Starts the FastAPI application |

The class also discussed copying the backend code after installing dependencies. This keeps dependency layers reusable when only application source files change.

### Why is the frontend copied into the backend image?

The frontend is built into static files in the first stage. The backend stage then copies those generated files from `frontend-builder`.

This allows the final application container to include both:

- The FastAPI backend.
- The already-built React frontend.

The local development setup can run the frontend and backend as separate development servers. The Dockerized application demonstrated in class combines the built frontend assets and backend into one running container.

### Environment variables and credentials

The instructor pointed out that environment variables and credentials require special handling.

- During local development, the project uses a `.env` file.
- A `.env` file and credentials should not be committed to GitHub.
- Secrets should not be baked permanently into a production Docker image.
- For the cloud deployment, the project uses GitHub Actions secrets and GCP Secret Manager to supply the required credentials.

The class briefly copied a local `.env` file for testing the local container. That demonstration should not be interpreted as a recommendation to include production secrets in an image.

---

## 🧹 3. `.dockerignore`: What Should Not Enter the Build Context?

A `.dockerignore` file tells Docker which files and directories to exclude from the build context. This reduces unnecessary files being sent to the Docker build process and helps prevent secrets or local development artifacts from being included.

The class discussed excluding items such as:

| File / directory | Why exclude it? |
|---|---|
| `.env` and other environment files | May contain API keys and credentials |
| Credential files | Sensitive authentication material |
| `.git` and editor folders | Not required to run the application |
| Documentation files | Not required by the runtime image |
| Local logs | Runtime-generated data, not application source |
| `node_modules` | Dependencies are installed inside the image |
| Local frontend build output | The Dockerfile builds the frontend in its own stage |
| `__pycache__` and `*.pyc` | Python-generated bytecode, not source code |

### Why exclude `node_modules`?

The `node_modules` directory can be large and is specific to the local dependency installation. The Docker build installs the dependencies itself using the package manifests and lockfile.

Copying the local directory into the image would be unnecessary and could introduce platform-specific files.

### Why exclude Python cache files?

Python can create `__pycache__` directories and `.pyc` files while running. These are generated artifacts rather than the source code needed to build the application.

### `.dockerignore` versus `.gitignore`

These files have different responsibilities:

- **`.gitignore`** controls which files Git should ignore when tracking a repository.
- **`.dockerignore`** controls which files Docker should exclude from the build context.

A file can be relevant to one tool but not the other. Both should be configured deliberately.

---

## 🛠️ 4. Build and Run the Docker Image Locally

Before using the cloud, the instructor recommends building and testing the container locally. The goal is to identify Dockerfile, dependency, environment-variable, and application errors before adding cloud deployment complexity.

### 4.1 Start from the shared repository

The instructor used the shared Meridian GitHub repository as the reference implementation.

The recommended workflow is:

1. Open the Meridian repository.
2. Clone your own copy or fork it so you have a repository under your account.
3. Pull the latest version before following the deployment steps.
4. Confirm that the Dockerfile, `.dockerignore`, frontend, backend, and deployment-related files are present.
5. Configure the local environment variables required by the application.

The instructor explained that the shared repository may be updated over time. The repository should therefore be treated as the current reference implementation, with versioning used to make earlier states recoverable.

### 4.2 Prepare the local environment

The demonstration uses a local `.env` file for the local container run. The instructor showed copying the example environment file and replacing the placeholder API key with a valid Gemini API key.

The transcript references a command in the form:

```bash
cp .env.example .env
```

The exact filename may depend on the version of the repository. Check the repository before running the command.

The key must be valid and enabled for the model calls made by the application.

### 4.3 Build the image

Docker reads the Dockerfile and executes its instructions to create the image.

The first build may take several minutes because Docker needs to download base images and install dependencies. The instructor's demonstration produced an image of approximately **1.79 GB**.

The size and build duration can differ based on:

- Operating system and CPU architecture.
- Network speed.
- Dependency versions.
- Whether required layers are already cached.
- Changes to the Dockerfile or build context.

### 4.4 Docker layer caching

Docker caches layers created during a build. When the same steps and inputs are unchanged, Docker can reuse those layers instead of repeating the work.

In the demonstration:

- The first build took around four minutes.
- A repeated build completed in a few seconds because the layers were cached.
- After deleting the image, Docker still reused cached layers where available, so rebuilding was much faster than the initial build.

The practical lesson is to order Dockerfile instructions carefully. Copying dependency manifests and installing dependencies before copying frequently changing source code makes caching more effective.

### 4.5 Run the container and open the application

After the image is built, a container can be started from it. The application listens on port `8080`, and the local browser can access it through the mapped host port.

The instructor opened the local application and demonstrated that:

- The Meridian UI loaded from the container.
- A PDF could be uploaded through the interface.
- The ingestion process ran.
- Backend logs were visible through Docker Desktop.
- The application files and directories were present inside the container.

The exact Docker build/run commands are maintained in the shared repository and its command notes. Use those repository commands rather than reconstructing a command from an incomplete transcript.

### Docker Desktop

Docker Desktop provides a graphical interface for working with Docker. The instructor showed its sections for:

- Images.
- Containers.
- Builds.
- Kubernetes.
- Other Docker features available in the installed version.

The CLI and Docker Desktop operate on the same Docker environment. Either can be used to build images, run containers, inspect logs, and stop containers.

---

## 🔍 5. Inspecting the Running Container

A Docker container has its own filesystem and runtime environment. It is possible to inspect that environment rather than assuming that the host machine's folders and files are the same as the container's.

The instructor demonstrated:

- Opening the container's terminal / exec interface in Docker Desktop.
- Listing the directories inside the container.
- Inspecting the backend, frontend, logs, and requirements directories.
- Checking the environment configuration without printing secret values.
- Viewing the backend logs generated by the running application.

### Logs

The backend logs provide information about what the application is doing. The instructor pointed out examples such as:

- Health and status information.
- Document ingestion activity.
- The number of chunks created during ingestion.
- Errors that occur while processing requests.

Docker Desktop can display the container's logs. The Docker CLI also provides a way to inspect them; the class referred to the `docker logs` command and the Meridian container name.

### Inspecting environment variables safely

The instructor showed that environment variables can be inspected from inside the container. However, when debugging or sharing output, print variable names rather than secret values.

For example, it is safer to confirm that a key is configured than to display the complete API key in a terminal screenshot or log.

### Stop and remove a container

A container can be stopped and removed independently of the image from which it was created.

- **Stop** ends the running container.
- **Remove** deletes the stopped container.
- The image can remain available and can be used to create another container.

This distinction matters when testing repeated runs. Removing a container does not automatically mean that the image has also been deleted.

---

## 💾 6. Container Storage Is Temporary

One of the most important deployment concepts discussed in the session is that a container's writable filesystem should not be treated as permanent storage.

### What happens to files inside a container?

Files written inside a container are stored in that container's writable layer. If the container is removed, data stored only in that layer is removed with it.

For example, if the Meridian application stores uploaded PDFs, local Chroma data, or logs inside the container filesystem, those files should not be assumed to survive container replacement.

### Docker volumes

A Docker volume provides storage outside the lifecycle of an individual container.

- A volume is managed outside the container's writable layer.
- A container can mount the volume and read or write files in it.
- A new container can mount the same volume and access the data that was stored previously.

This is useful for local Docker testing when data needs to survive container replacement.

### Why cloud deployment needs managed storage

Cloud Run containers are not a suitable place for durable application data. The project therefore moves persistent data out of the application container and into managed GCP services.

The Meridian cloud architecture described in class is:

| Data / responsibility | Local development | Cloud deployment |
|---|---|---|
| Uploaded documents | Local upload folder | Google Cloud Storage (GCS) |
| Vector database | Chroma | Vertex AI Vector Search |
| Embeddings | Gemini embedding integration used by the local setup | Vertex AI embeddings |
| Logs | Local logs folder | Cloud Logging |
| Application runtime | Local Python / Node environment or Docker | Cloud Run container |

The core principle is **stateless application containers with external persistent services**. The application container can be replaced without losing the documents, vector index, or other data that the application needs to retain.

### Meridian's cloud data flow

1. A user uploads a PDF through the application.
2. The uploaded file is stored in a GCS bucket.
3. The document is processed and converted into chunks.
4. Text is converted into embeddings.
5. The vector representations are stored in Vertex AI Vector Search.
6. When a user asks a question, the application retrieves relevant information from the vector index and uses it to produce an answer.
7. Application logs are sent to the cloud logging system rather than relying only on the container's local filesystem.

The instructor also described copying log files out when the container shuts down. The important design point is that logs must be retained outside an ephemeral container if they are needed after that container stops.

---

## ☁️ 7. GCP Services Used by Meridian

The second half of the session introduces the GCP services that support the deployed application. The instructor explained the role of each service and how it maps to equivalent services in AWS and Azure.

### 7.1 Cloud Run — where the application runs

**Cloud Run** is the managed service that runs the containerized application.

The application is deployed as a container image. Cloud Run then provides an HTTP address that users can access.

The behaviour described in class:

- Deploy a container image to Cloud Run.
- A user visits the application's URL.
- Cloud Run starts or uses an application instance to handle the request.
- As demand increases, Cloud Run can run additional instances.
- When there is no traffic, it can scale down, including to zero instances when configured to do so.

This is why Cloud Run is described as a serverless container platform: the developer supplies the container, while Google manages the underlying infrastructure.

**Meridian configuration discussed:**

- A Cloud Run service name.
- A deployment region.
- The container image to run.
- The application mode set to cloud.
- The required environment variables and secrets.

The instructor showed the Cloud Run area in the GCP console and explained that the service can be deployed through the console or programmatically. In this project, the intended approach is deployment through GitHub Actions.

### 7.2 Cloud Build — building the container image

**Cloud Build** builds the application image using the Dockerfile in the repository.

The GitHub Actions workflow submits the source code to the build process. Cloud Build reads the Dockerfile, builds the image, and prepares it for storage in the image registry.

This means the cloud build environment does not need to reuse the image that was built on the instructor's laptop. It can build the image from the source repository.

### 7.3 Artifact Registry — storing container images

**Artifact Registry** stores the built container image.

The distinction is:

- Cloud Build creates the image.
- Artifact Registry stores the image.
- Cloud Run retrieves and runs the image.

The local Docker image is stored on the developer's machine. The cloud deployment needs a registry so Cloud Run can retrieve the image from GCP.

### 7.4 Google Cloud Storage — storing uploaded files

**Google Cloud Storage (GCS)** stores uploaded documents and other files that need to persist outside the container.

The instructor used a filing-cabinet analogy:

- **Bucket:** A storage container with a globally unique name.
- **Object:** A file stored in the bucket.
- **Prefix:** A name prefix used to organize objects, often in a folder-like way, such as `uploads/`.

The deployment workflow creates the bucket if it does not already exist. The bucket is configured as private, with uniform bucket-level access and public access prevention.

In Meridian, uploaded PDFs are stored under an uploads prefix, while logs can be stored under a logs prefix.

### 7.5 Vertex AI embeddings

The local version uses a Gemini-based embedding setup. In cloud mode, the project uses Vertex AI embeddings.

The class identifies **`text-embedding-005`** and describes its output as a 768-dimensional vector.

An embedding model converts a piece of text into a numerical vector intended to capture semantic meaning. Texts with similar meanings should have vectors that are close to each other in the embedding space.

A simplified flow:

```mermaid
flowchart LR
    A["PDF text"] --> B["Text chunks"]
    B --> C["Embedding model"]
    C --> D["768-dimensional vectors"]
    D --> E["Vector index"]
```

The embedding model is used during ingestion and when processing queries so that document chunks and questions can be compared in the same vector space.

### 7.6 Vertex AI Vector Search

**Vertex AI Vector Search** is the managed vector-search service used in the cloud version of Meridian.

It stores vectors and supports similarity search. When a question is submitted, the application can search for vectors that are closest in meaning to the query.

The instructor explained the following terms:

- **Index:** The stored vectors organized for efficient search.
- **Endpoint:** The deployed service endpoint through which vector queries are made.
- **Dimensions:** The number of values in each vector.
- **Distance measure:** The method used to calculate similarity or distance.
- **Neighbor count:** The number of nearest items returned by a search.

The instructor compared the GCP console's index-creation form with the parameters that the deployment code provisions. The objective is to understand that the same configuration shown in the UI can be created through code.

A cost warning was emphasized: the managed vector-search infrastructure can incur charges based on provisioned resources and time, even when there are no active user requests. It should be monitored and deleted when it is no longer needed.

### 7.7 Cloud Logging

**Cloud Logging** is used to collect and inspect application logs in GCP.

The local application writes logs to a local folder. In cloud mode, logs need to be available outside the container so they are not lost when the container is stopped or replaced.

The instructor compared the service with:

- AWS CloudWatch.
- Azure Monitor / Logs.

### 7.8 Secret Manager

**Secret Manager** stores sensitive values such as the Gemini API key.

The application or deployment process can retrieve the required secret without committing it to the source repository or embedding it in the Docker image.

### 7.9 IAM and service accounts

**Identity and Access Management (IAM)** controls which identities can access GCP resources and what actions they can perform.

The deployment workflow needs an identity with permission to:

- Enable required APIs.
- Create or access storage resources.
- Provision Vertex AI resources.
- Manage secrets.
- Build and push container images.
- Deploy the Cloud Run service.

The class uses a service-account credential in JSON form to let GitHub Actions authenticate to GCP. This JSON file is highly sensitive and must be protected.

### Service mapping across cloud providers

The instructor used these comparisons to help learners recognize equivalent services:

| Capability | GCP service used | AWS equivalent mentioned | Azure equivalent mentioned |
|---|---|---|---|
| Container application hosting | Cloud Run | Container / serverless hosting services | Azure container hosting services |
| Container image storage | Artifact Registry | Container image registry | Azure Container Registry |
| Object storage | Cloud Storage | S3 | Azure Blob Storage |
| Logs | Cloud Logging | CloudWatch | Azure Monitor / Logs |
| Model platform | Vertex AI | Bedrock | Azure AI Foundry |
| Identity and access | IAM | IAM | Azure identity and access services |
| Secrets | Secret Manager | Secrets Manager | Key Vault |

These are conceptual service comparisons rather than a claim that every service has exactly identical features.

---

## 🔀 8. One Application, Two Modes: Local and Cloud

A key design decision in Meridian is that the same application code can operate in local mode or cloud mode.

The application mode is selected through an environment variable. The class refers to the two modes as `local` and `cloud`.

### Local mode

- Chroma is used for vector storage and retrieval.
- Uploaded files are stored in local folders.
- The local embedding configuration is used.
- Logs are written to a local logs folder.

### Cloud mode

- Vertex AI Vector Search is used for vector storage and retrieval.
- Uploaded files are stored in Google Cloud Storage.
- Vertex AI embeddings are used.
- Logs are sent to Cloud Logging.

| Component | Local mode | Cloud mode |
|---|---|---|
| Vector database | Chroma | Vertex AI Vector Search |
| Uploaded files | Local folders | GCS bucket |
| Embeddings | Gemini embedding setup | Vertex AI embedding model |
| Logs | Local logs folder | Cloud Logging |

The instructor's point was that this separation should be designed into the application from the beginning. The application should not need a completely separate codebase just because it moves from a laptop to the cloud.

The environment-mode switch selects the appropriate implementations and services.

### Why this matters for scalability

A scalable application separates its business logic from the infrastructure used to store data, generate embeddings, and collect logs.

Meridian's local/cloud separation demonstrates this:

- Local development remains convenient and does not require every managed cloud resource.
- Cloud deployment uses managed services that can persist data beyond a container's lifecycle.
- The same API and application logic can operate in both environments, with configuration selecting the appropriate service implementations.

---

## 💳 9. GCP Billing, Budgets, and Resource Cleanup

The instructor repeatedly emphasized that deploying an application can consume free credits or create charges if resources are left running.

### Services that may create charges

The class identified several resources with separate billing considerations:

- Cloud Run service.
- Vertex AI Vector Search index and endpoint.
- Cloud Storage bucket and stored objects.
- Artifact Registry images.
- Other provisioned GCP resources.

The exact amount depends on region, configuration, usage, and current GCP pricing. The demonstration values should not be treated as a universal estimate.

### Deleting one resource is not the same as deleting the project

The instructor explained that deleting a single service does not necessarily remove the other resources.

For example:

- Deleting the Cloud Run service does not automatically delete the vector-search resources.
- Deleting the storage bucket does not automatically delete the vector-search index and endpoint.
- Images can remain in Artifact Registry after the application service is deleted.
- Secrets can remain in Secret Manager.

Deleting the dedicated GCP project removes the resources belonging to that project, which is why the instructor recommends creating a separate project for this exercise.

### Budget alerts and spend controls

The instructor demonstrated the GCP Billing section and showed how to create a budget with alert thresholds.

The demonstration displayed a monthly budget of **$2,000**, with notifications at **50%, 90%, 100%, and 150%**. This was the instructor's example configuration, not a recommended budget for every learner.

The class also discussed spend caps and service-specific controls. Availability and enforcement depend on the service and the billing configuration. A budget alert by itself is a notification mechanism; do not assume that an alert automatically shuts down every resource.

### Important cost warning from the session

The instructor mentioned that running the deployed project for a few hours had cost approximately **₹320–₹420** in the demonstration environment. This is a session-specific observation, not a fixed deployment price.

The main takeaway is to:

1. Create a dedicated project for the exercise.
2. Configure billing alerts before provisioning resources.
3. Understand which services can continue charging when no users are accessing the application.
4. Stop or delete resources that are no longer needed.
5. Delete the dedicated project when the exercise is complete if you do not need to retain its resources.

---

## 🔑 10. Preparing the GCP Account and Local CLI

Before connecting GitHub Actions to GCP, the learner needs a working GCP account and project.

### 10.1 Create or activate a GCP account

The instructor demonstrated the GCP free-trial signup process.

The class mentioned that:

- Eligible new accounts may receive free trial credits.
- Signup may ask for payment details or a small verification/prepayment amount.
- Eligibility and payment requirements can vary by account and location.

Check the current GCP signup terms for your account rather than assuming that every learner receives identical credits or payment requirements.

### 10.2 Create a dedicated GCP project

Create a separate GCP project for Meridian.

Important points:

- Select the correct project in the GCP console before working with its resources.
- Save the **Project ID**, because it is required in the deployment configuration.
- The Project ID is globally unique and is generally assigned when the project is created.
- Do not confuse the project display name with the Project ID.

The instructor recommended copying the Project ID directly from the console rather than trying to reconstruct or guess it.

### 10.3 Set up billing and a budget alert

Before creating resources:

1. Link a billing account if required.
2. Confirm that billing is enabled for the project.
3. Create a budget.
4. Configure alert thresholds.
5. Review any available service-specific spending controls.

A project can exist without all required billing configuration being ready. Some provisioning operations may fail if billing is not enabled.

### 10.4 Install the Google Cloud CLI

The **Google Cloud CLI (`gcloud`)** is the command-line interface for interacting with GCP.

It is an alternative to using the GCP web console. Through the CLI, a developer can authenticate, select a project, enable APIs, and manage cloud resources.

Install the CLI using the official instructions for your operating system. The class notes that installation methods differ across Windows, macOS, and Linux.

After installation, open a new terminal if necessary so that the `gcloud` command is available on the system path.

### 10.5 Authenticate the local CLI

The instructor demonstrated these commands:

```bash
gcloud init
```

This initializes the CLI configuration and guides the user through selecting an account and project.

The instructor also demonstrated:

```bash
gcloud auth login
```

This opens a browser-based authentication flow. Select the Google account that has access to the intended GCP project and authorize the CLI.

To inspect the authenticated accounts:

```bash
gcloud auth list
```

The purpose of this local authentication is to let the developer run GCP commands from the terminal. GitHub Actions will later need its own authentication mechanism so that it can run the deployment workflow without depending on the developer's laptop.

---

## 🔐 11. Connecting GitHub Actions to GCP Securely

The deployment workflow needs permission to create and manage resources in the GCP project. The instructor described using a service account and a JSON credential to authenticate GitHub Actions.

### Why does GitHub need credentials?

The deployment workflow runs on a GitHub-hosted runner, not on the developer's laptop.

When the workflow runs, it needs to authenticate to GCP so it can execute the required provisioning and deployment commands.

The JSON credential acts as an authentication credential for the service account. Anyone who obtains an overly privileged credential may be able to perform actions in the GCP project and potentially incur charges.

### The three GitHub Actions secrets

The class identifies three values that need to be configured as repository secrets:

| Secret name discussed | Purpose |
|---|---|
| `GCP_CREDENTIALS` / GCP credential JSON | Authenticates the GitHub Actions workflow to GCP |
| `GCP_PROJECT_ID` | Identifies the GCP project to use |
| `GOOGLE_API_KEY` | Provides the Google / Gemini API key required by the application |

Use the exact secret names expected by the workflow file in the repository. The names above describe the values discussed in class; the repository's YAML is the definitive reference for the exact identifiers.

### Where to add the secrets

In the GitHub repository:

1. Open **Settings**.
2. Navigate to **Secrets and variables**.
3. Open the **Actions** section.
4. Add the required repository secrets.
5. Paste each value into the matching secret.

### Credential security rules

- Do not commit the service-account JSON file to GitHub.
- Do not paste the JSON credential into source code.
- Do not share it in screenshots, chat messages, or public repositories.
- Do not expose API keys in application logs.
- If a credential is exposed, treat it as compromised and rotate or revoke it.

The instructor emphasized that the credential should not be shared because it can allow another person to use the GCP project and potentially generate charges.

---

## ⚙️ 12. GitHub Actions: The Deployment Pipeline

The project uses a GitHub Actions workflow file under:

```text
.github/workflows/deploy.yml
```

This YAML file defines the automation steps used to provision GCP resources, build the Docker image, push it to a registry, and deploy the application.

### When does the workflow run?

The instructor highlighted two trigger types:

- **Push to the `main` branch:** The workflow runs when changes are pushed to the configured branch.
- **Manual dispatch:** The workflow can also be started manually from the GitHub Actions interface.

This is useful because the deployment can be triggered either by a code update or by an explicit manual action.

### What is a GitHub Actions workflow?

A workflow is an automated sequence of jobs and steps.

- A **workflow** defines when automation runs.
- A **job** groups related steps and runs on a runner.
- A **runner** is the machine that executes the job.
- An **action** is a reusable automation component.
- A **step** can use an action or execute a shell command.
- **Secrets** provide sensitive values to the workflow without hardcoding them in the YAML.

The instructor compared the idea with CI/CD tools such as Jenkins: the pipeline describes the commands and steps that should run automatically.

### The deployment job

The session walks through a job named along the lines of **Provision and Deploy**, running on `ubuntu-latest`.

The workflow's responsibilities include:

1. Check out the GitHub repository.
2. Authenticate to Google Cloud.
3. Set up the Google Cloud SDK.
4. Select the configured GCP project.
5. Enable the required GCP APIs.
6. Create or verify the Cloud Storage bucket.
7. Initialize or provision the embedding-related resources.
8. Create or verify the Vertex AI Vector Search index and endpoint.
9. Ensure that Secret Manager contains the required API key.
10. Build the Docker image using Cloud Build.
11. Push the image to the container image registry.
12. Deploy the image to Cloud Run.
13. Make the resulting application URL available.

The class focuses on understanding what the pipeline is doing rather than manually clicking through each resource-creation page in the GCP console.

### Why provision resources through code?

The instructor's intended approach is to create the cloud environment through GitHub Actions rather than manually creating individual resources in the console.

This has several advantages:

- The setup steps are documented in the repository.
- The same sequence can be repeated.
- Resource configuration is less dependent on manual clicks.
- The deployment can be reviewed and version-controlled.
- A learner can inspect the workflow to understand how the environment is created.

### Provisioning the image

The workflow checks out the repository, which contains the Dockerfile. Cloud Build then uses that Dockerfile to create the image.

The flow is:

```mermaid
flowchart TD
    A["Push to main / manual workflow dispatch"] --> B["GitHub Actions runner"]
    B --> C["Check out repository"]
    C --> D["Authenticate to GCP"]
    D --> E["Enable APIs and provision resources"]
    E --> F["Cloud Build reads Dockerfile"]
    F --> G["Build container image"]
    G --> H["Push image to Artifact Registry"]
    H --> I["Deploy image to Cloud Run"]
    I --> J["Application URL"]
```

### The distinction between the GitHub runner image and the application image

A question during the class concerned the Ubuntu image used by the GitHub Actions runner and the Node.js base image used in the Dockerfile.

These are used for different purposes:

- `ubuntu-latest` is the operating-system environment on which the GitHub Actions job executes its commands.
- `node:20-alpine` is a base image used by the Dockerfile to build the frontend.
- `python:3.12-slim` is the base image used by the Dockerfile's backend stage.
- The final Meridian Docker image is the image built from those stages and deployed to Cloud Run.

The GitHub Actions runner does not become the deployed Meridian application container. It is the machine executing the pipeline.

### Cloud Build and the Dockerfile

The instructor explained that Cloud Build is given the repository source. Since the Dockerfile is present in the checked-out repository, the build process uses it to create the image.

This is why the Dockerfile must be included in the correct location in the repository and why the repository's final version should be used for deployment.

---

## 🧪 13. Common Setup and Deployment Problems

The class discussed several errors learners may encounter while preparing the local and cloud environments.

| Problem | Likely cause / action discussed |
|---|---|
| Docker commands fail | Docker Desktop or the Docker daemon may not be running |
| Application returns an error because the Google key is empty | Check that the required API key is configured |
| Port mapping does not work | Confirm that the application listens on port `8080` and that the host port is available |
| Port is already allocated | Another process or container is already using the requested host port |
| API key is rejected | Create or configure a valid API key in Google AI Studio |
| Image builds locally but fails on Cloud Run | Check architecture compatibility and the cloud build/deployment configuration |
| ARM64 versus x86 mismatch | A locally built image may target Apple Silicon / ARM64 while the cloud runtime expects a different architecture; build for the intended deployment platform |
| GCP billing account not enabled | Confirm that billing is linked and active |
| `403 Permission Denied` | Check the selected project and the authenticated identity's IAM permissions |
| Project ID is incorrect | Copy the Project ID from the GCP console |
| Project ID is unavailable | Project IDs are globally unique; use the ID assigned to your project |
| Free trial is unavailable | Eligibility can depend on prior usage and account or regional conditions |
| `gcloud` command not found | Install the Google Cloud CLI and ensure the terminal can find it on the system path |
| API key is invalid | Check the key and confirm that it belongs to the intended Google AI Studio project |

### Architecture compatibility

The instructor specifically warned that an image built on an Apple Silicon Mac may target ARM64, while the cloud runtime may expect a different architecture.

The image architecture must be compatible with the deployment environment. If the local image builds but the cloud deployment fails, architecture is one of the items to investigate.

### Use the repository's deployment instructions

The instructor repeatedly pointed learners to the shared repository and its command notes. The repository contains the intended commands and configuration for the project.

Do not substitute guessed commands or outdated local files when the repository has been updated.

---

## 🧠 14. Key Clarifications Raised During the Teaching Portion

The following clarifications occurred within the first three hours and are included because they help explain the concepts covered in the lesson.

### Docker and local execution

- **Is Docker Desktop paid?** The instructor said Docker Desktop is available without payment for the learners' use case and cautioned them not to pay unnecessarily. Licensing terms can differ by organization and usage, so check the current Docker terms if using it professionally.
- **Can the application run directly without Docker?** Yes. The application already runs locally without Docker. Docker is being introduced to package the environment consistently and prepare the application for cloud deployment.
- **Does a Docker container behave like a full virtual server?** The instructor clarified that it should not simply be treated as a separate full virtual machine. Docker containers use the host operating system's kernel while isolating the application environment.
- **Why not use only a Python virtual environment?** A Python virtual environment isolates Python packages, while Docker packages a broader runtime and application environment, including system dependencies and the frontend build.
- **Can the frontend and backend run separately?** Yes. They were run as separate development components locally. The Dockerized version shown in class packages the built frontend with the backend in one container.

### Dockerfile and build process

- **Why copy package manifests before the full frontend source?** It allows Docker to cache the dependency-installation layer when only source files change.
- **Why copy both `package.json` and `package-lock.json`?** The first declares dependencies and scripts; the second records the resolved dependency tree used for repeatable installation.
- **What is the `dist` folder?** It contains the frontend's generated production build output. It is created by the frontend build process and then copied into the backend image.
- **What language is a Dockerfile written in?** It uses Dockerfile instructions such as `FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, and `CMD`; it is not a Python or JavaScript source file.
- **Should `.env` be included in the production image?** No. The class used local environment configuration for testing, but production secrets should be provided securely through the deployment environment and Secret Manager.

### Container data and cloud services

- **Where are uploaded files stored inside the local container?** The instructor inspected the container filesystem and showed that the application writes to its configured application directories. The exact path should be checked in the repository.
- **Will files survive after a container is removed?** Not if they exist only in the container's writable filesystem. Use a Docker volume locally or managed cloud storage in deployment.
- **Does Chroma become the cloud vector database?** No. In cloud mode, the project switches to Vertex AI Vector Search; local Chroma is used for local development.
- **Is a local upload folder needed in cloud mode?** The cloud mode stores uploaded files in GCS, so it should not depend on a local persistent upload directory inside the container.
- **Do we need to drag and drop the Docker image into GCP?** No. The deployment pipeline builds and pushes the image to the registry, then Cloud Run deploys it.

### GCP and deployment

- **Do we need to create the GCP resources manually in the console?** The intended project workflow provisions the required resources through GitHub Actions.
- **Do we need to buy a custom domain?** The instructor said a custom domain is not required for the exercise; Cloud Run provides a service URL.
- **Can the same project be deployed to another cloud provider?** The containerization concepts are portable, but the managed services and deployment configuration need provider-specific equivalents.
- **Why is the project ID important?** The deployment workflow uses it to identify the target GCP project. It should be copied accurately from the console.
- **Why must the JSON credential be protected?** It allows the workflow to authenticate to GCP. If exposed, it could be misused to access resources or incur charges.
- **Does deleting Cloud Run delete all cloud resources?** No. Other resources such as storage buckets, vector-search resources, images, and secrets may remain and may have separate billing implications.
- **Does the application need to remain deployed for a portfolio demonstration?** The instructor said keeping it live can be useful, but learners should consider the ongoing resource costs and shut it down when it is not needed.

---

## 📌 15. Key Pointers

1. **Dockerfile is the build recipe.** It describes how to prepare the frontend and backend environments.
2. **An image is a packaged application; a container is a running instance of that image.**
3. **Docker layer caching improves rebuild speed.** Copy dependency manifests and install dependencies before copying frequently changing source files.
4. **Use `.dockerignore` deliberately.** Do not send credentials, local dependency folders, logs, or other unnecessary files into the build context.
5. **Test the container locally before deploying.** Confirm that the UI, API, environment variables, and logs work.
6. **Container filesystems are not durable storage.** Use volumes locally and managed services such as GCS and Vertex AI in the cloud.
7. **Keep local and cloud implementations behind a configuration switch.** Meridian uses local Chroma and folders in local mode, and GCP services in cloud mode.
8. **Cloud Run runs the application image. Cloud Build creates it. Artifact Registry stores it.**
9. **GitHub Actions automates provisioning and deployment.** The workflow uses secrets to authenticate and run the required GCP commands.
10. **Protect credentials and monitor billing.** A deployed application may use multiple separately billed services.

---

## 🏁 16. Session Wrap-Up

The session moves Meridian AI from a locally running full-stack application toward a cloud-deployable application.

The first major milestone is containerization: understanding the Dockerfile, building the image, running the container, inspecting its logs and filesystem, and recognizing that container storage is temporary.

The second milestone is understanding the cloud architecture: Cloud Run for application hosting, Cloud Build for image creation, Artifact Registry for image storage, GCS for uploaded files, Vertex AI for embeddings and vector search, Cloud Logging for logs, and Secret Manager for sensitive configuration.

The final part prepares the GCP account and explains how GitHub Actions connects to GCP using secrets and a service-account credential. The workflow then provisions resources, builds and pushes the Docker image, and deploys it to Cloud Run.

The teaching portion covered the architecture and setup preparation. The detailed deployment execution continues beyond the three-hour teaching cutoff and is not included in these notes.
