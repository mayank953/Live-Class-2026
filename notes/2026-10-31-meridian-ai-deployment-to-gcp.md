# ☁️ Class: Automating Meridian AI Deployment to GCP with GitHub Actions
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal  
**⏱️ Duration:** ~3 hours (teaching portion only; post-class Q&A excluded) | **📅 Session:** 31 October 2026  
**🔗 Meridian Repo:** [https://github.com/mayank953/meridian-ai-learner](https://github.com/mayank953/meridian-ai-learner)  
**📊 Meridian Presentation:** [https://meridian-ai-course.netlify.app/](https://meridian-ai-course.netlify.app/)

---

## 📰 Quick Updates

- **The Meridian AI application is moving from local development to a cloud deployment.** The previous class covered containerization; this session connects the GitHub repository to Google Cloud and automates infrastructure provisioning, Docker image building, and deployment.
- **GitHub Actions is the CI/CD mechanism.** A workflow in the repository runs on a push to the `main` branch (and can also be started manually). It executes Google Cloud CLI commands to prepare the required resources and deploy the application.
- **The project uses several managed GCP services.** These include Cloud Run, Cloud Storage, Artifact Registry / Google Container Registry, Cloud Build, Secret Manager, and Vertex AI Vector Search.
- **The first provisioning run is the slow one.** Creating a vector index and deploying it to an endpoint can take around 20–30 minutes. Once resources exist, later runs should be much faster because the workflow checks for existing resources instead of recreating them.
- **The next course project was previewed.** It is a more advanced, forward-deployed-engineer (FDE)-style document reconciliation system that groups supplier and shipment documents, checks them against purchase orders and warehouse receipts, and uses a production-oriented backend stack.

---

## 🧭 1. Where the Course Is Going Next

Before continuing the Meridian deployment, Mayank previewed the upcoming project and the broader learning sequence.

### The next project: shipment-document reconciliation

The project was described as a system that reads different types of supplier and shipment paperwork, groups documents belonging to the same shipment, and checks whether the information agrees across documents.

The transcript mentions document types such as:

- Supplier paperwork and invoices.
- Packing lists and bills of lading / shipping receipts.
- Quality certificates.
- Credit and payment notes.
- Purchase orders and warehouse-received information.

The system's job is not simply to extract text. It must compare information across documents and identify whether the paperwork, purchase order, and physical receipt agree.

The stack mentioned in the preview included:

| Layer | Technologies mentioned |
|---|---|
| Agent / orchestration | LangChain v1 |
| Background processing | Celery |
| Queue / broker and supporting services | Redis |
| Database | PostgreSQL |
| Backend API | FastAPI |
| Frontend | React + TypeScript |
| Cloud deployment | Google Kubernetes Engine (GKE) Autopilot, Cloud SQL, Memorystore, and Cloud Storage |

The exact project name was not clearly recoverable from the transcript, so these notes describe it by its function rather than assigning it a name.

### A separate advanced multimodal RAG project

Mayank also briefly showed a project he was still developing. The planned scope was broader than text-only PDF question answering:

- Accept files such as PDF, DOCX, PPTX, and XLSX.
- Extract content and split documents using different chunking strategies.
- Support multimodal content, with images and potentially audio/video considered.
- Store and retrieve information through vector search, keyword search, and hybrid retrieval.
- Compare retrieval approaches such as semantic, parent-child, proposition-based, and late chunking.
- Include deployment and the surrounding production workflow.

The instructor emphasized that this was still under development and that the exact scope could change.

### Learning approach and expectations

The next project was framed from the perspective of a **Forward Deployed Engineer (FDE)**: someone who works close to a customer's real problem and implements a usable technical solution in the customer's environment.

The course would continue with project-assisted learning. The expectation is not to copy every line mechanically; learners should revise earlier material, understand the purpose of each component, and become comfortable debugging the implementation themselves.

---

## ☁️ 2. Preparing the Google Cloud Environment

The deployment depends on a correctly configured Google Cloud project. Before connecting GitHub, the class checked the account, project, billing, Gemini API key, and local Google Cloud tooling.

### 2.1 Google Cloud account and project

The prerequisites are:

1. A Google Cloud account.
2. A Google Cloud project for Meridian AI.
3. The project's **Project ID**.
4. Billing enabled for the project.
5. A budget alert configured.
6. The Google Cloud CLI (`gcloud`) available locally, if you want to run and inspect commands from your own machine.

The Project ID is important because the deployment commands need to target the correct project. It is not interchangeable with the display name shown in the console.

Project IDs are globally unique. Bucket names and other resource names also need to be unique; the workflow uses the Project ID as part of generated names to reduce naming collisions.

### 2.2 Billing: budget alerts versus spend caps

Mayank distinguished between two ways of controlling cloud spending:

| Control | What it does | Important implication |
|---|---|---|
| **Budget alert** | Notifies you when spending reaches configured thresholds | It is a warning mechanism; it does not itself stop the services |
| **Spend cap / enforcement** | Can stop or restrict services when the configured limit is reached | The application may become unavailable when the cap is hit |

For a production application, automatically shutting down the whole system can be disruptive. The instructor therefore recommended understanding budget alerts first and monitoring actual resource usage.

**Important:** A budget alert is not a hard spending limit. The reliable way to stop ongoing charges is to stop or delete billable resources, or delete the entire test project when appropriate.

The class referenced the Google Cloud free-trial credit (commonly advertised as $300 for eligible new customers), but eligibility and payment requirements vary. The transcript mentions that some users may be asked for a small payment or a prepayment during account activation. These amounts and conditions are not universal guarantees.

### 2.3 Creating a Gemini API key in AI Studio

The application uses a Gemini API key for model calls.

The demonstrated sequence was:

1. Open Google AI Studio.
2. Select the appropriate Google account / project context.
3. Create an API key.
4. Copy the key and store it securely.
5. Do not expose it in source code, public repositories, screenshots, or chat messages.

Mayank demonstrated creating keys from both a separate account and the account associated with the GCP project. He noted that Google’s handling of Gemini API usage and free-trial credits can change, and that some users may be asked to add billing or a small amount of credit before using a model.

The instructor deleted the demonstration keys after showing the process. A key used for a real deployment should be treated as a credential, not as ordinary configuration text.

### 2.4 Install and use the Google Cloud CLI

The **Google Cloud CLI** provides the `gcloud` command-line interface for interacting with GCP programmatically.

It works on Windows, macOS, and Linux. Once installed and authenticated, it lets a developer inspect and manage cloud resources without manually navigating every console page.

The basic workflow is:

- Install the Google Cloud CLI.
- Authenticate with the Google account that has access to the project.
- Set the active project.
- Run `gcloud` commands against that project.

The class demonstrated setting a project ID in the Cloud Shell terminal and checking the active configuration. The important concept is that the CLI must be pointed at the intended project before running resource-creation commands.

Illustrative command pattern:

```bash
gcloud config set project YOUR_PROJECT_ID
gcloud config list
```

The transcript contains some garbled command demonstrations, so use the repository README and current `gcloud` documentation for exact resource-specific syntax rather than copying unclear ASR output.

### 2.5 Common cloud-preparation problems

The instructor highlighted several setup failures:

| Problem | Likely explanation / check |
|---|---|
| Billing account not enabled | Enable billing for the intended GCP project |
| `403` / permission denied | Check the active account, project ID, and IAM permissions |
| Project ID already in use | Project IDs are globally unique; choose another |
| Not eligible for free trial | The account may have used a trial previously or may not meet current eligibility requirements |
| `gcloud` command not found | Install the CLI or correct the PATH / installation |
| Gemini API key invalid | Recheck that the key was created correctly and belongs to the intended account / project |
| Payment or prepayment prompt | Follow the current account-specific Google billing requirements; the transcript's amounts are not universal |

---

## 🧱 3. Infrastructure as Code: Why the Cloud Is Provisioned Automatically

A central concept in this session was **Infrastructure as Code (IaC)**.

### What is Infrastructure as Code?

Infrastructure as Code means managing and provisioning infrastructure—such as servers, databases, storage buckets, load balancers, and networks—through machine-readable configuration or code rather than creating each resource manually through a graphical interface.

For example, a production application may need several services:

- A storage bucket.
- A container registry.
- A vector-search index and endpoint.
- A runtime service.
- IAM permissions.
- APIs enabled for the project.
- Secrets and environment configuration.

Creating all of these manually introduces several risks:

1. **Configuration drift:** development and production may be configured differently.
2. **Human error:** a developer may select the wrong project, region, or service configuration.
3. **Repetition:** the same setup must be repeated for another environment or customer.
4. **Missing dependencies:** an API or permission may be forgotten.
5. **Poor reproducibility:** another engineer cannot reliably recreate the same environment.

With IaC, the required steps are described in files and scripts. The same process can be rerun for another project by changing configuration values such as the Project ID and region.

```mermaid
flowchart TD
    A["Deployment configuration / workflow"] --> B["Check current GCP state"]
    B --> C{"Does the resource exist?"}
    C -->|No| D["Create the resource"]
    C -->|Yes| E["Reuse the existing resource"]
    D --> F["Continue provisioning"]
    E --> F
    F --> G["Build and deploy the application"]
```

### Why this matters for Dev and Prod

A team usually has separate development and production environments. If the developer manually creates resources in each environment, the two setups can differ.

An automated deployment process can recreate the intended infrastructure in both environments, reducing accidental differences in regions, APIs, resource names, and configuration.

### The four identities discussed

Mayank explained that different identities participate in the deployment:

1. **The developer at the terminal** — uses their own Google account through the Google Cloud CLI.
2. **The GitHub deployer service account** — a machine identity that GitHub Actions uses to authenticate to GCP and provision resources.
3. **Workload Identity Federation (WIF)** — an alternative where GitHub proves its identity using a short-lived token, avoiding a long-lived JSON key file.
4. **The application running on Cloud Run** — uses its assigned runtime service identity to access permitted cloud resources; it does not need the GitHub deployer's key.

These identities serve different purposes. The credentials used by GitHub Actions to deploy the application should not be confused with the identity used by the deployed application at runtime.

### Service-account key versus Workload Identity Federation

Two approaches were compared:

| Approach | How it works | Security consideration |
|---|---|---|
| **Service-account JSON key** | GitHub Actions receives a key file / credential stored as a GitHub secret and uses it to authenticate | A long-lived credential must be protected and rotated or revoked if exposed |
| **Workload Identity Federation** | GitHub proves its identity to Google and receives short-lived credentials | Avoids storing a long-lived service-account key file |

For this classroom implementation, Mayank chose the JSON-key approach first so learners could understand the authentication flow. WIF was mentioned as a later approach.

**Security note:** The instructor's demonstration included changing an organization policy that prevented service-account key creation. Do not casually disable an organization-wide security policy in a real company environment. Follow the organization's approved identity process; WIF is generally preferable when it is supported and configured correctly.

---

## 🤖 4. Creating the GitHub Deployer Service Account

GitHub Actions cannot open a browser and sign in interactively as the developer. It needs a machine identity with permission to perform the deployment operations.

The class created a dedicated service account for GitHub Actions, referred to as the GitHub deployer.

### What the deployer is responsible for

The deployer identity allows the GitHub workflow to:

- Authenticate to the correct Google Cloud project.
- Enable the required APIs.
- Create or verify storage resources.
- Provision the vector index and endpoint.
- Build and push the Docker image.
- Deploy the image to Cloud Run.
- Apply the permissions needed by the deployment process.

The instructor demonstrated using Cloud Shell / a terminal connected to the GCP project and setting the project ID before creating the service account.

### Permissions shown in the demonstration

The transcript mentions granting the service account:

- **Editor** permissions so it can create and update project resources.
- **IAM Admin** permissions so it can manage service-level permissions required during provisioning.

These are broad permissions. They were used to make the classroom deployment straightforward, but production deployments should follow least privilege: grant only the roles and permissions the workflow actually needs.

### Why the JSON key must be protected

The service-account JSON key is effectively a credential that allows the holder to act as the service account.

If someone obtains a powerful deployer key, they may be able to create, modify, or delete resources in the associated project. That can expose data, disrupt the application, or generate cloud costs.

Therefore:

- Never commit the JSON key to Git.
- Never paste it into a public issue, chat, or screenshot.
- Store it as a protected GitHub Actions secret.
- Restrict who can access repository secrets and deployment workflows.
- Revoke or rotate the key if it is exposed.
- Prefer Workload Identity Federation where possible.

### Key-creation policy error

During the demonstration, Google Cloud rejected service-account key creation because a policy disallowed it. The instructor investigated the organization policy and changed the relevant restriction so the classroom key could be created.

This is an account / organization policy issue, not a normal application-code error. If the same error appears in a company account, ask the cloud administrator for the approved authentication method instead of bypassing the policy.

---

## 🔗 5. Connecting GitHub Actions to Google Cloud

The next objective was to make GitHub capable of running deployment commands against the GCP project.

### The connection flow

```mermaid
flowchart LR
    A["GitHub repository"] --> B["GitHub Actions workflow"]
    B --> C["GitHub Actions secrets"]
    C --> D["Authenticate as deployer service account"]
    D --> E["Google Cloud project"]
    E --> F["Provision infrastructure"]
    F --> G["Build and push Docker image"]
    G --> H["Deploy to Cloud Run"]
```

The workflow itself runs on a GitHub-hosted machine. It checks out the repository, authenticates to Google Cloud, installs/configures the Cloud SDK, and executes the deployment commands.

GitHub is not being deployed to Google Cloud. **The application code in the GitHub repository is what gets built and deployed.**

### GitHub Actions secrets

The class configured three important values in the repository's Actions secrets:

| Secret | Purpose |
|---|---|
| **GCP Project ID** | Identifies the Google Cloud project to target |
| **GCP credential JSON** | Authenticates the workflow as the deployer service account |
| **Google / Gemini API key** | Allows the application to call the Gemini API |

The exact secret names should be taken from the current repository workflow, because names are configuration-specific.

Secrets are different from ordinary repository variables: the workflow can reference a secret without displaying its value in the GitHub interface or logs.

The instructor also explained that a key stored in GitHub is not automatically available to the application running on GCP. The workflow must deliberately transfer the required secret into the appropriate runtime secret store, which in this project is Google Secret Manager.

### GitHub Actions versus Jenkins

GitHub Actions is being used directly for CI/CD. Jenkins could perform a similar automation job, but it is not part of this deployment.

The workflow is essentially a sequence of commands executed on a GitHub-hosted runner.

---

## ⚙️ 6. Understanding the `deploy.yml` Workflow

The deployment workflow is the central automation file. It is stored in the repository's `.github/workflows/` directory. The transcript refers to it as the deployment YAML file; the exact filename should be confirmed in the repository.

### 6.1 Workflow triggers

The workflow was configured to run in two ways:

- **Push to `main`:** a push to the `main` branch starts the deployment workflow.
- **Manual workflow dispatch:** a user can open the GitHub Actions tab and select **Run workflow**.

This is the CI/CD loop:

1. Make a change to the application.
2. Commit and push it to the configured branch.
3. GitHub Actions starts the workflow.
4. The workflow provisions or checks the required infrastructure.
5. It builds and pushes the Docker image.
6. It deploys the new image to Cloud Run.

Even a small README edit can trigger a deployment if the workflow is configured to run on every push to `main`.

### Skipping an unnecessary run

The instructor demonstrated adding `skip ci` to a commit message to avoid starting the workflow for a change that does not need a deployment.

Use this deliberately: skipping CI also means skipping the workflow that would otherwise validate and deploy that commit.

### 6.2 Workflow name, environment variables, and job

The YAML file contains:

- A **workflow name**, visible in the GitHub Actions interface.
- **Triggers**, which determine when it runs.
- **Environment variables**, which store reusable non-secret configuration.
- A **job**, which groups the work to execute.
- **Steps**, which run in sequence inside the job.

The demonstrated job was named around provisioning and deployment and ran on `ubuntu-latest`, meaning GitHub supplied an Ubuntu runner.

The instructor showed configuration values such as:

- GCP Project ID.
- Region (`us-central1` was used in the demonstration).
- Cloud Run service name.
- Container image name.
- Vector staging bucket name.
- Vector index name.
- Vector endpoint name.

These values are defined once and reused throughout the workflow instead of repeatedly typing them into every command.

The region was selected because the required services were available there; the instructor noted that not every service is available in every region.

### 6.3 Main workflow steps

The workflow's overall sequence was explained as follows:

| Step | What it does | Why it is needed |
|---|---|---|
| 1. Check out repository | Downloads the source code onto the GitHub runner | Later steps need the Dockerfile, application files, and scripts |
| 2. Authenticate to GCP | Uses the service-account credential stored as a GitHub secret | Allows the runner to make authenticated Google Cloud API calls |
| 3. Set up Cloud SDK | Installs / configures `gcloud` on the runner | Makes Google Cloud CLI commands available |
| 4. Enable required APIs | Enables the APIs needed by the deployment | A new GCP project may not have the required services enabled |
| 5. Ensure storage bucket exists | Checks for the vector staging bucket and creates it if missing | Prevents later steps from failing because storage is absent |
| 6. Prepare vector-index data | Generates the initial embedding data and metadata files | Provides the initial data/configuration required to create the index |
| 7. Create or reuse vector index | Checks whether the index exists; creates it if needed | Avoids duplicate-resource errors |
| 8. Create or reuse vector endpoint | Checks whether the endpoint exists; creates it if missing | Provides the endpoint to which the index is deployed |
| 9. Deploy the index | Attaches / deploys the index to the endpoint and waits for completion | Makes vector search available to the application |
| 10. Configure secrets | Ensures the Gemini API key is available through Secret Manager | Keeps runtime credentials out of the source code and image |
| 11. Build and push image | Builds the Docker image and pushes it to the container registry | Makes the application image available to Cloud Run |
| 12. Grant runtime permissions | Grants the Cloud Run runtime identity the roles it needs | Lets the running application access permitted cloud services |
| 13. Deploy to Cloud Run | Deploys the image with the configured service, region, port, and access settings | Publishes the application as a managed cloud service |
| 14. Export deployment values | Saves relevant resource IDs / values for later runs | Allows subsequent deployments to reuse the created infrastructure |

### 6.4 Why the workflow checks before creating resources

The instructor emphasized that the workflow should be **idempotent**.

An idempotent deployment can be run more than once without creating duplicate resources or failing simply because a resource already exists.

For example:

- Check whether a storage bucket exists.
- If it exists, reuse it.
- If it does not exist, create it.

The same pattern is used for the vector index and endpoint.

A workflow that blindly creates a new bucket or index every time can fail with “already exists” errors or create unnecessary resources. Generating a new timestamped name on every run can also leave many unwanted resources behind.

The goal is to make the deployment safe to rerun.

---

## 🔎 7. Provisioning Vertex AI Vector Search

The vector-search setup was one of the longest-running parts of the first deployment.

### Why an initial embedding file is needed

The workflow prepares an initial JSON file containing a placeholder vector and an ID. The transcript refers to a generated file such as `init_embedding.json`.

The reason is that the index-creation process expects initial data; the index is not created as an entirely empty structure in this workflow.

The workflow also writes an index metadata JSON file. The instructor pointed out configuration fields including:

- Vector dimension.
- Approximate-neighbor configuration.
- Distance measure (dot product was mentioned).
- Shard size.

The precise values should be read from the repository's generated metadata file rather than inferred from the transcript.

### Index creation and endpoint creation

The provisioning logic follows this pattern:

1. Check whether the named vector index already exists.
2. If it does not exist, create it with the configured metadata.
3. Use the streaming-update approach discussed in the demonstration.
4. Wait for the index to become available.
5. Check whether the named index endpoint exists.
6. Create the endpoint if it is missing.
7. Wait for the endpoint to become visible.
8. Deploy the index to that endpoint.
9. Confirm that deployment has completed before proceeding to the application deployment.

The **index** stores the vector-search data and configuration. The **endpoint** is the address / serving resource through which queries reach the deployed index.

### Why the workflow waits and polls

Google Cloud may take around **20–30 minutes** to provision the first vector index and endpoint. The workflow therefore checks periodically instead of assuming the resource will be ready immediately.

The demonstrated approach checks approximately once every 60 seconds, with up to 45 attempts. This gives the cloud service time to finish provisioning.

A long-running workflow step is not necessarily stuck. Check the Vertex AI console to see whether the index or endpoint is still being provisioned.

If the workflow times out while Google Cloud is still creating the resource, a later run can safely continue if the workflow checks for and reuses resources that already exist.

### Local versus cloud vector storage

The instructor explicitly contrasted the local and cloud configurations:

- **Local development:** Chroma was used.
- **Cloud deployment:** Vertex AI Vector Search is used.

The application therefore needs the correct configuration for the environment in which it is running.

---

## 🔐 8. Secret Manager and Runtime Permissions

A secret stored in GitHub Actions is not automatically available to a service running on Google Cloud.

The workflow therefore makes the Gemini API key available through **Google Secret Manager**.

### What Secret Manager provides

Secret Manager is designed to store sensitive values such as API keys and credentials. The instructor showed that a secret can have configuration for:

- Secret name and value.
- Replication policy.
- Encryption.
- Rotation.
- Expiration.
- Labels, tags, and annotations.

The workflow's responsibility is to ensure the secret exists and that the runtime application has permission to access it.

### Separate deployment identity and runtime identity

There are two different permission contexts:

- **Deployment identity:** GitHub Actions uses the deployer service account to create resources and deploy the application.
- **Runtime identity:** Cloud Run runs the application with its assigned service identity. That identity should receive the permissions required by the running application, such as access to the secret or other GCP services.

The application should not need the GitHub deployer JSON key at runtime.

### Build and deploy permissions

The instructor described granting the Cloud Build service account permission to build and push the image, and granting the Cloud Run runtime identity the required permissions (including access to the relevant AI platform functionality).

The exact IAM role names and bindings should be checked in the current deployment workflow and GCP IAM console. The transcript's spoken role names are not consistently clear enough to reproduce every binding safely.

---

## 🐳 9. Building, Pushing, and Deploying the Docker Image

Once the required infrastructure and secrets are ready, the workflow builds the Docker image and deploys it.

### Build and push

The workflow:

1. Uses the Dockerfile already present in the checked-out repository.
2. Builds the application image.
3. Pushes the image to the configured Google container registry.
4. Uses the image reference when deploying the Cloud Run service.

The instructor showed an image with a virtual size of approximately **369 MB** during the demonstration. This is an observation from that particular build, not a fixed expected image size.

### Cloud Run deployment

The workflow runs the equivalent of a `gcloud run deploy` operation, supplying the image and deployment configuration.

The deployment includes settings such as:

- Container image.
- GCP region.
- Cloud Run service name.
- Platform and access configuration.
- Container port.
- Runtime identity and permissions.

After the workflow completes successfully, Google Cloud provides a service URL. That URL can be opened in a browser to access the deployed application.

### Why the deployment is automated

The instructor's main point was that the same repository can be deployed to another GCP project by updating the project-specific configuration and credentials, rather than manually repeating every console operation.

This also reduces the chance of selecting the wrong project or creating a resource in an unintended region.

---

## 🧪 10. Debugging the First Deployment

The instructor stressed that a first deployment failing is normal. Cloud permissions, API availability, resource provisioning, and configuration often need debugging.

The goal is not simply to get a green check; it is to understand why each step failed and how to correct it.

### Common failure points

| Symptom | What to investigate |
|---|---|
| Workflow does not start after a push | Check that the push was to the configured branch and that GitHub Actions is enabled |
| Authentication fails | Check the service-account credential secret, its JSON content, and the account's permissions |
| Required API error | Confirm that the API-enabling step ran and that the project is correct |
| `403` / permission error | Check IAM roles, active project, and the identity used by the workflow |
| Billing error | Confirm billing is enabled for the selected project |
| Bucket creation fails | Check the project ID, bucket name, region, and whether the bucket already exists |
| Vector index takes a long time | Check the Vertex AI console; initial index provisioning can take 20–30 minutes |
| Index / endpoint not ready | Confirm the workflow's polling and deployment checks have completed |
| Cloud Run deploy fails | Inspect the failed workflow step, image reference, region, port, and runtime permissions |
| Workflow succeeds but the web page shows an error | Open Cloud Logging and inspect application logs; verify the Gemini API key and vector index configuration |
| Secret is empty or missing | Check the exact GitHub secret name and whether the workflow copied the value into Secret Manager |
| Insufficient resources | Check the GCP error and account / region resource availability; the instructor encountered a resource-availability failure during the demonstration |

### Read the failed step, not just the final status

GitHub Actions shows which step failed. Open the workflow run and inspect the step's output rather than assuming that the entire deployment is broken.

For an application-level failure after Cloud Run deployment, inspect Cloud Logging. A successful container deployment does not guarantee that the application can call Gemini or query the vector index correctly.

### Re-running the workflow

Re-running is safe when the workflow has been written to check whether resources already exist. This is one of the reasons idempotent provisioning matters.

The first run may spend a long time creating infrastructure. A later run should skip resources that are already present and focus on the remaining work or application changes.

---

## 🚀 11. First Successful Deployment and CI/CD Behaviour

After the workflow completed, the instructor opened the generated Cloud Run URL and confirmed that the Meridian application was running on Google Cloud.

The deployment process is now repeatable:

```mermaid
flowchart TD
    A["Developer changes code"] --> B["Commit and push to main"]
    B --> C["GitHub Actions starts"]
    C --> D["Authenticate to GCP"]
    D --> E["Check / provision infrastructure"]
    E --> F["Build Docker image"]
    F --> G["Push image to registry"]
    G --> H["Deploy new revision to Cloud Run"]
    H --> I["Application available at Cloud Run URL"]
```

### Why the first run takes longer than later runs

The first run creates resources that did not exist before:

- Storage bucket.
- Vector index.
- Vector endpoint.
- Initial index deployment.
- Secret configuration.
- Container image and Cloud Run service.

On subsequent runs, most of this infrastructure is already present. The workflow checks and reuses it, so an application-only change can deploy much faster.

The instructor estimated that a later run could take around 5–7 minutes in the demonstrated setup, compared with the much longer first provisioning run. Actual time depends on the changes and cloud resources involved.

### Reusing the workflow for another project

The deployment file is designed around reusable variables. To deploy to another GCP project, update the project-specific values and credentials, then run the workflow again.

This is more reliable than manually recreating the resources because the same provisioning logic is applied each time.

---

## 🌐 12. Exploring the Deployed GCP Services

After the application was live, Mayank walked through the main GCP services used by the project and connected them to comparable services in AWS and Azure.

| Purpose | GCP service shown | Comparable services mentioned |
|---|---|---|
| Run the containerized application | **Cloud Run** | AWS App Runner / ECS Fargate; Azure Container Apps |
| Store container images | **Google Container Registry (GCR) / Artifact Registry** | Amazon ECR; Azure Container Registry |
| Build container images | **Cloud Build** | AWS CodeBuild |
| Store files | **Cloud Storage** | Amazon S3; Azure Storage |
| Store application secrets | **Secret Manager** | AWS Secrets Manager; Azure Key Vault |
| Application and service logs | **Cloud Logging** | Amazon CloudWatch Logs; Azure Monitor / logs |
| Vector search | **Vertex AI Vector Search** | Amazon OpenSearch; Azure AI Search / PostgreSQL with pgvector were discussed as alternatives |
| Identity and access | **Google Cloud IAM** | AWS IAM; Microsoft Entra ID / Azure RBAC |
| Model access | **Gemini API / Vertex AI** | Amazon Bedrock; Azure OpenAI / Azure AI Foundry |

The instructor's broader point was that the project teaches cloud concepts that transfer across providers. Service names and implementation details differ, but the responsibilities—compute, image storage, object storage, secrets, logging, vector search, and identity—are comparable.

### Cloud Run: managed container execution

Cloud Run is a managed platform for running containerized applications. It handles infrastructure operations such as scaling instances in response to incoming requests.

The class explored:

- Live application logs.
- Request latency.
- Number of requests.
- Memory usage.
- In-memory filesystem usage.
- Instance scaling and autoscaling settings.

Cloud Run is useful because the developer does not have to manage the underlying servers directly.

### Autoscaling and instance settings

The instructor demonstrated how Cloud Run can adjust the number of instances based on incoming traffic.

Important concepts:

- **Maximum instances:** caps the number of instances Cloud Run may start.
- **Minimum instances:** keeps a baseline number of instances available.
- **Warm instances:** can reduce cold-start delays because an instance is already running.
- **Concurrency:** controls how many requests an instance can handle at a time.
- **Request-based scaling:** scales the service according to incoming request load.
- **Manual scaling:** can be configured when a fixed instance count is desired.

If traffic increases beyond the capacity available in the current instances, requests may need to wait while Cloud Run allocates capacity. Increasing the maximum instance count can provide more capacity, but it can also increase cost.

Keeping minimum instances warm improves responsiveness but can incur charges even when traffic is low or absent. Scaling settings should therefore be chosen based on latency requirements and budget.

### Container registry and image inspection

The instructor opened the registry and showed the Meridian Docker image. The registry stores the built image so Cloud Run can retrieve it.

The registry interface can also expose image details and, when configured, vulnerability information about packages in the image.

### Cloud Build

Cloud Build is the service used to build the container image. Its history and dashboard can be used to inspect build activity and diagnose build failures.

### Cloud Storage

Cloud Storage holds the project's cloud-side files and the staging data used in the vector-index provisioning process.

### Cloud Logging

Cloud Logging collects logs from the deployed services. It is the first place to inspect when the Cloud Run service starts but the application itself returns an error.

### Vertex AI Vector Search and embeddings

The Meridian deployment uses Vertex AI Vector Search for cloud-side retrieval.

The instructor showed the vector-search resources and mentioned the `text-embedding-005` embedding model. Text is converted into numerical vectors so semantically similar content can be retrieved.

The project can use other embedding models, subject to the required API configuration and implementation changes.

### Model-provider flexibility

The application currently uses a Gemini API key for model calls. The instructor explained that the model integration could be changed to call Vertex AI directly or use other model providers such as Amazon Bedrock or Azure AI Foundry.

The model choice is a configuration and integration decision; switching providers may require enabling APIs, updating credentials, and changing the model invocation code.

---

## 📄 13. Testing the Live Application and Understanding Costs

The class returned to the deployed Meridian application and demonstrated document upload / ingestion.

The uploaded file was reflected in the cloud-side storage flow, showing that the application was using its deployed resources rather than the local development setup.

### API usage and credit exhaustion

The instructor's Gemini credits had been exhausted during the demonstration, so some model-dependent functionality stopped working. This illustrated an important distinction:

- The Cloud Run service can remain deployed and accessible.
- The application can still fail to complete model calls if its API quota or billing balance is exhausted.

Uploading a document and processing it can invoke paid cloud services. The cost depends on the services used, the amount of data, model calls, and resource configuration.

Do not upload unusually large files or run repeated tests without understanding the billing implications.

### Why authentication matters

The instructor also connected this to user authentication. A public application that allows anyone to trigger expensive AI operations can expose the owner to unexpected usage and costs.

A production application should consider authentication, authorization, rate limits, quotas, and usage monitoring—not just whether the URL is publicly reachable.

---

## 📈 14. Cloud Run Scaling: Performance Versus Cost

The class spent time examining how the deployed service behaves as more users arrive.

### Scaling behaviour

- Cloud Run can start additional instances as request volume increases.
- The maximum instance count limits how far it can scale.
- If the service reaches its available capacity, requests may wait.
- Concurrency determines how many requests a running instance can serve at once.
- Minimum instances can remain warm to reduce startup latency.

The instructor demonstrated changing the minimum and maximum instance settings and the concurrency configuration.

These are trade-offs, not universal defaults. A production service should be load-tested and configured according to expected traffic, latency targets, and cost constraints.

### A practical cost distinction

| Configuration | Benefit | Cost implication |
|---|---|---|
| Low / zero minimum instances | Lower idle cost | A request may experience a cold start |
| Higher minimum instances | Faster response when traffic arrives | Instances may cost money while idle |
| Higher maximum instances | More capacity during traffic spikes | Potentially higher total usage cost |
| Higher concurrency | More requests handled per instance | Must be appropriate for the application's CPU and memory profile |

---

## 🧹 15. Cleaning Up GCP Resources After Testing

One of the most important closing lessons was to shut down cloud resources after the project has been tested.

A deployed application can incur costs even when the developer is not actively using it. Cloud Run may scale down, but other resources—particularly provisioned vector-search infrastructure—may continue to incur charges.

### Two cleanup approaches

**Option A — Delete individual resources**

The instructor demonstrated asking an AI assistant to inspect the deployment workflow and generate cleanup commands for the resources it creates.

The cleanup sequence discussed included:

- Delete the Cloud Run service.
- Undeploy the Vertex AI index from its endpoint.
- Delete the Vertex AI endpoint.
- Delete the vector index.
- Delete the Cloud Storage bucket.
- Delete the container image / registry artifacts.
- Remove other deployment-created resources that are no longer needed.

The exact deletion order matters for dependent resources. For example, an index should be undeployed before its endpoint is deleted.

**Option B — Delete the entire test project**

If the project is only for testing and nothing in it needs to be retained, deleting the complete GCP project is the broadest cleanup approach. This also removes resources that may not have been listed in the deployment workflow.

Before deleting a project, confirm that it contains no data, services, or resources you need to keep.

### A repeatable cleanup script

Mayank demonstrated asking ChatGPT to produce a Cloud Shell script that would:

- Target the configured GCP project.
- Remove the resources created for the deployment.
- Apply a timeout so the cleanup process does not run indefinitely.
- Leave the project itself intact.

The script should be reviewed before execution. A cleanup script can delete production data or unrelated resources if its project and resource filters are incorrect.

### Why cleanup is essential

- A running Cloud Run service can receive traffic and scale.
- A provisioned vector-search index or endpoint can continue to cost money.
- Stored container images and cloud storage can remain after the application is no longer being tested.
- Exposed credentials can be abused to create resources or consume API credits.

The instructor's recommendation was to shut down the resources or delete the test project when the work is finished, rather than leaving everything running.

---

## 🧠 16. Key Concepts to Remember

| Concept | What to remember |
|---|---|
| **Infrastructure as Code** | Provision infrastructure through repeatable machine-readable instructions instead of manually creating each resource |
| **Service account** | A machine identity used by GitHub Actions to authenticate to GCP |
| **Service-account JSON key** | A sensitive credential; anyone who obtains it may be able to act as the service account |
| **Workload Identity Federation** | An alternative authentication method using short-lived credentials instead of a long-lived key file |
| **GitHub Actions** | Runs the deployment workflow on a GitHub-hosted runner |
| **CI/CD** | A code push can automatically trigger the build and deployment process |
| **Workflow dispatch** | Allows a workflow to be started manually from GitHub Actions |
| **GitHub secrets** | Store credentials and sensitive configuration for workflow use |
| **Idempotent provisioning** | Check whether a resource exists before creating it, so rerunning the workflow is safe |
| **Cloud SDK / `gcloud`** | Command-line interface used by the workflow to manage GCP resources |
| **Cloud Storage bucket** | Stores files and staging data used by the project |
| **Vertex AI Vector Search index** | Stores vector-search data and configuration |
| **Vector endpoint** | Serves the deployed index and receives vector-search queries |
| **Secret Manager** | Stores secrets for use by cloud workloads |
| **Container registry** | Stores the Docker image that Cloud Run deploys |
| **Cloud Run** | Managed service for running the containerized application |
| **Autoscaling** | Adjusts the number of running instances according to traffic and configuration |
| **Cloud Logging** | Provides logs for debugging deployed services |
| **Cleanup** | Deletes billable resources after testing to avoid unnecessary charges |

---

## ✅ 17. Session Wrap-Up

By the end of the teaching portion, the Meridian deployment had been automated and the application was running on Google Cloud.

The main sequence to remember is:

1. Prepare the GCP account, project, billing, and Gemini API key.
2. Create a deployer identity for GitHub Actions.
3. Store the required credentials as GitHub secrets.
4. Use the GitHub Actions workflow to authenticate and configure the Cloud SDK.
5. Provision the required APIs, storage bucket, vector index, and endpoint.
6. Store the Gemini key in Secret Manager and configure runtime permissions.
7. Build and push the Docker image.
8. Deploy the image to Cloud Run.
9. Inspect the live application, logs, metrics, and scaling behaviour.
10. Clean up billable resources when testing is complete.

The key lesson is that a cloud deployment is not just a command that starts a container. A production-oriented deployment must also handle identity, permissions, infrastructure provisioning, secrets, vector search, image storage, runtime configuration, observability, scaling, and cleanup.

The instructor asked learners to revise the project and run it themselves. The objective is to understand what each deployment stage does and to become comfortable diagnosing failures—not merely to obtain a successful green check in GitHub Actions.
