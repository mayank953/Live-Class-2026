# ☁️ Class: Production Deployment of CrossExam to Google Cloud with Terraform, GKE & GitHub Actions
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal  
**⏱️ Duration:** ~3 hours (teaching portion only; post-class Q&A excluded) | **📅 Session:** 28 November 2026  
**🔗 CrossExam Repo:** [https://github.com/mayank953/crossexam-project/tree/main](https://github.com/mayank953/crossexam-project/tree/main)  
**📊 CrossExam Presentation:** [https://crossexam-course.netlify.app/](https://crossexam-course.netlify.app/)

---

## 📰 Quick Updates

- **CrossExam resources were expanded.** Mayank added a more detailed code walkthrough, presentation material, and clearer monitoring documentation. The intention was to make the architecture and implementation easier to navigate without needing to execute every command just to inspect the structure.
- **The class returned to the monitoring work from Step 7.** The recap covered structured logs, application metrics, Prometheus/Grafana, and Flower for Celery workers. The new topic was **LangSmith tracing**, followed by the cloud-deployment work in Step 8.
- **The cloud deployment uses the repository's `main` branch.** The Step 8 branch was used as a teaching/explanation branch; the complete deployment configuration and project architecture were being followed from `main`.
- **Upcoming topics:** Mayank mentioned LangChain, LangGraph, RAG, A2A, and other agent frameworks across the next classes. RAG may also be taught through a project. He described Ollama as relatively simple and said he could provide a recording; Small Language Models (SLMs) were not being used in the current project, though they might appear in a future project.
- **Interview preparation:** Mayank encouraged learners who had implemented and understood the projects to start preparing for interviews rather than waiting until they had mastered every technology in depth. He emphasized being able to explain the problem, the agent architecture, the implementation, and the decisions behind the project.

---

## 📚 Resources for the Class

- **CrossExam repository:** [GitHub – CrossExam](https://github.com/mayank953/crossexam-project/tree/main)
- **CrossExam presentation:** [Course presentation](https://crossexam-course.netlify.app/)

The presentation and repository include the deployment checklist, configuration examples, architecture explanations, and code walkthrough material. Keep them open alongside the notes when following the deployment.

---

## 🧭 Where We Left Off: Step 7 – Monitoring and Observability

Before moving to deployment, Mayank briefly revised the monitoring work from the previous class.

A production application should not depend on one monitoring tool. Different tools answer different operational questions:

| Concern | Tool / approach discussed | What it helps answer |
|---|---|---|
| Application events and errors | Structured application logs | What happened, where it happened, and what information was recorded around the event? |
| Metrics and dashboards | Prometheus and Grafana | How is the application behaving over time? What are the latency, throughput, and resource trends? |
| Celery task execution | Flower | What is happening with asynchronous Celery workers and tasks? |
| Agent execution and LLM calls | LangSmith | Which model/tool calls occurred, what were their inputs and outputs, and how much time or cost did they consume? |

The central point is that **monitoring and observability are complementary**. Logs are useful for debugging individual events; metrics and dashboards show trends; worker-monitoring tools show background-job activity; and agent-tracing tools expose the internal sequence of an agent run.

```mermaid
flowchart TD
    App["CrossExam application"]
    App --> Logs["Structured logs"]
    App --> Metrics["Application metrics"]
    App --> Celery["Celery workers"]
    App --> Agents["Agent / LLM execution"]

    Logs --> Debug["Debugging and event investigation"]
    Metrics --> Dash["Prometheus / Grafana dashboards"]
    Celery --> Flower["Flower"]
    Agents --> Trace["LangSmith traces"]

    style App fill:#334155,color:#fff
```

Mayank also noted that monitoring should be introduced at the level the application needs. Starting every monitoring component automatically can make local development heavier. For example, he mentioned that the Grafana container image alone was approximately 0.6 GB in the setup being discussed, which could be inconvenient on some learner machines.

---

## 🔎 LangSmith: Tracing Agent Execution

### What LangSmith Is Used For

**LangSmith** was introduced as a tracing and observability platform for LangChain and other agentic frameworks. The key purpose in this class was to inspect the internal execution of an agent rather than only seeing its final response.

A trace can expose a sequence of events such as:

1. An agent receives an input.
2. A model call is made.
3. The model returns an output or selects a tool.
4. A tool or application function is executed.
5. The result is passed back into the agent.
6. Further model or tool calls occur.
7. The run completes, or an error is recorded.

This matters because the final answer alone often does not explain why an agent behaved a certain way. Tracing exposes the intermediate calls that produced it.

### What a Trace Can Show

During the CrossExam demonstration, Mayank opened the LangSmith tracing interface and inspected the calls associated with the application.

| Trace information | Why it is useful |
|---|---|
| Input and output | See what was sent to a model or tool and what came back. |
| Model calls | Identify which LLM calls occurred during a run. |
| Tool/function calls | See which application functions the agent invoked. |
| Latency / duration | Identify slow model calls, slow tools, or time-consuming steps. |
| Token usage and estimated cost | Understand the LLM usage associated with a run. |
| Metadata | Inspect additional information attached to runs. |
| Status and errors | Filter successful runs and failed runs. |
| Execution order / waterfall | Understand sequential and parallel execution. |

The interface can display runs as a **waterfall** or in a more structured trace view. This makes it easier to identify the time spent in individual steps and how the calls relate to one another.

### Connecting CrossExam to LangSmith

The integration shown in class followed this general pattern:

1. Open LangSmith and go to the settings/API-key area.
2. Create an API key for the tracing integration.
3. Add the key to the application's environment configuration.
4. Enable tracing using the environment flag configured by the project.
5. Run the application and inspect the resulting trace in the LangSmith project.

The exact environment-variable names should be taken from the current CrossExam repository's `.env.example` and setup instructions. Do not guess or copy an environment-variable name from a different LangChain version.

The integration was controlled through environment configuration so tracing could be enabled or disabled without rewriting the agent logic. Mayank explained that tracing was off by default in the demonstrated setup and required the user's own LangSmith key.

> **Important:** An API key is required to send trace data to the LangSmith account. Merely opening the dashboard does not automatically instrument an application.

### Local Demonstration: From a CrossExam Run to a Trace

Mayank first ran the application locally and demonstrated how a fresh run appeared in LangSmith.

The class included these practical steps:

- Reset the previous local run state using the project's `make reset` target.
- Remove the relevant cached data so that the next demonstration would not simply reuse earlier results.
- Start the application with the project's `make up` target.
- Run the demonstration with `make demo`.
- Open the API/demo interface and refresh the LangSmith tracing project.

A small test file was used first. The trace showed the input document, the transcription-related processing, the image that had been passed, and the model's output. The trace view made the sequence of calls visible rather than presenting only the final result.

The larger CrossExam demonstration involved a batch of **nine files**. The trace view showed agent activity around reviewing a shipment pack, including model calls, a supervisor/agent stage, and application functions such as `fill_invoice`. The exact internal names should be checked in the repository because some names in the transcript are unclear.

### Why the Trace Is More Useful Than the Final Answer

One example showed a transcription-related operation appearing three times in a run. That is immediately useful for an engineer investigating:

- Why the same-looking processing step occurred more than once.
- Whether those calls were necessary or duplicated.
- Whether the calls were running sequentially or in parallel.
- How much latency they added.
- How much input/output token usage and estimated cost they contributed.

The trace also showed parallel execution. Parallel calls can reduce total wall-clock time, but they still need to be inspected for correctness and cost. A trace helps distinguish “the agent is slow” from “one particular call is slow” or “the workflow is making more calls than expected.”

### LangSmith Analytics and Plans

The demonstration also showed project-level analytics such as:

- Total trace/run counts.
- LLM call counts.
- Latency over time.
- Cost-related information.
- Filters for successful and failed runs.

Mayank noted that some advanced analytics and alerting capabilities may require a paid plan. He also showed a 14-day trace window in the account/project view during the demonstration. Treat that as the setting shown in that account, not as a universal retention guarantee.

### LangSmith Is Not a Replacement for Worker or Infrastructure Monitoring

A question was asked about whether LangSmith also monitors Celery workers.

The distinction made in class was:

- **LangSmith is for agent/LLM execution tracing.**
- **Flower is for Celery worker and task monitoring.**
- **Prometheus/Grafana and cloud monitoring are for application/system metrics.**
- **Logs remain important for debugging application events.**

LangSmith does not replace monitoring for the rest of the application or the operating environment. It focuses on the agent execution path.

```mermaid
flowchart LR
    Agent["Agent / LLM workflow"] --> LS["LangSmith"]
    Celery["Celery workers"] --> F["Flower"]
    Service["Application and infrastructure metrics"] --> PG["Prometheus / Grafana"]
    Events["Application events and errors"] --> Logs["Structured logs"]

    style LS fill:#0f766e,color:#fff
```

### Hosting and Data-Handling Options Discussed

A learner asked whether LangSmith could be hosted in-house. Mayank initially said he was not sure, then checked the available deployment options during class. The options shown/discussed included:

- LangSmith Cloud (SaaS).
- Bring Your Own Cloud (BYOC).
- A hybrid arrangement in which sensitive trace data can remain inside a customer's VPC while the control plane is managed separately.

The exact deployment options and their feature differences should be checked in the current LangSmith documentation before choosing an architecture. The class discussion did not provide a definitive answer to the separate question about PII encryption, so these notes do not infer one.

### LangSmith Integration: Practical Checklist

- [ ] Create a LangSmith account/project.
- [ ] Create an API key for the intended application.
- [ ] Add the key to the correct environment configuration.
- [ ] Enable tracing using the flag supported by the repository.
- [ ] Run a local CrossExam workflow.
- [ ] Confirm that the trace appears in the intended LangSmith project.
- [ ] Inspect model calls, tool calls, latency, tokens, and run status.
- [ ] Keep LangSmith optional when it is not required for a particular run.

---

## ☁️ Step 8: Moving CrossExam from Local to Google Cloud

### Why Deployment Is the Next Step

Up to this point, the application had been running locally on Mayank's machine. That is useful for development and testing, but it is not enough when the application needs to be operated by another team or made available as a complete service.

A real deployment should not require every user to run their own copy of the application. The deployment should provide a reproducible environment in which the required services, identities, networking, databases, workers, and application workloads are provisioned consistently.

Mayank emphasized that the project was intentionally more involved than a simplified tutorial project. The goal was to expose learners to a realistic deployment workflow and the engineering decisions that surround an agentic application.

### Why the Main Branch Was Used

The cloud deployment was performed from the repository's **main branch**.

The Step 8 branch was used as a teaching/explanation branch, while the complete deployment configuration and project structure were already available in `main`. Learners were asked to follow the repository and presentation rather than assume that the deployment files would all be present in the teaching branch.

### The Deployment Toolkit

Three main technologies formed the deployment toolkit:

| Technology | Responsibility |
|---|---|
| Terraform | Defines and provisions cloud infrastructure as code. |
| Kubernetes / GKE | Runs and manages containerized application workloads. |
| GitHub Actions | Automates the application build and deployment workflow. |

Docker is still used by the pipeline to package the application image. Terraform provisions the infrastructure; Kubernetes runs the workloads; GitHub Actions connects the repository to the deployment process.

```mermaid
flowchart TD
    Repo["CrossExam repository<br/>main branch"] --> TF["Terraform configuration"]
    TF --> GCP["Google Cloud infrastructure"]
    Repo --> GH["GitHub Actions workflow"]
    GH --> Auth["GitHub OIDC + Workload Identity Federation"]
    Auth --> SA["GCP deployer service account"]
    GH --> Docker["Build Docker image"]
    Docker --> AR["Artifact Registry"]
    GH --> Deploy["Deploy / rollout to GKE"]
    AR --> Deploy
    Deploy --> App["CrossExam workloads"]

    style TF fill:#7c3aed,color:#fff
    style GH fill:#2563eb,color:#fff
```

---

## 🧱 Infrastructure as Code: Terraform

### What Infrastructure as Code Means

**Infrastructure as Code (IaC)** means defining infrastructure in configuration files instead of relying entirely on manual clicks in a cloud console.

For example, a team may need:

- A storage bucket.
- A VPC and networking configuration.
- A Kubernetes cluster.
- A database.
- A Redis service.
- IAM roles and service accounts.
- Monitoring and alerting resources.

These resources can be described in Terraform configuration. Terraform then compares the declared configuration with the infrastructure it manages and determines what needs to be created, updated, or removed.

### Why Not Create Everything Manually?

A cloud console is useful when exploring a service or doing a one-off experiment. It becomes harder to rely on manual creation when the same environment must be reproduced for development, UAT, and production.

Manual creation can introduce differences:

- A setting may be missed in one environment.
- A name or permission may be entered incorrectly.
- Two environments may have different network or IAM settings.
- Another engineer may not know exactly how the environment was created.

Terraform makes the requested infrastructure explicit and reviewable in code.

| Manual console setup | Terraform-managed setup |
|---|---|
| A person clicks through configuration screens. | Configuration is stored in source files. |
| Repeating the same setup can lead to differences. | The same configuration can be applied repeatedly. |
| Infrastructure decisions can be difficult to audit. | Changes can be reviewed as code. |
| It is easy to forget a label or setting. | Required settings can be declared in configuration. |

Mayank used the example of creating a bucket with consistent naming and settings. In Terraform, those choices are recorded rather than relying on the operator to remember them every time.

### Terraform Configuration and Validation

Terraform configuration describes the desired resources and their properties. The configuration uses HashiCorp Configuration Language (HCL).

Mayank referred to validation before deployment. The important idea is to catch problems such as incorrect types or broken references in the configuration before relying on the resulting infrastructure.

The overall flow is:

```mermaid
flowchart TD
    Config["Terraform configuration files"] --> Validate["terraform validate"]
    Validate --> Init["terraform init"]
    Init --> Plan["terraform plan / plan shown by apply"]
    Plan --> Review["Review proposed changes"]
    Review --> Confirm{"Approve?"}
    Confirm -- "No" --> Stop["Stop and revise configuration"]
    Confirm -- "Yes" --> Apply["terraform apply"]
    Apply --> Resources["Cloud resources provisioned"]
    Resources --> State["Terraform state updated"]

    style Apply fill:#2563eb,color:#fff
```

### Terraform State: Why a State Bucket Is Needed

Terraform needs to remember what it has already created and how those resources map to the configuration. This is its **state**.

In the CrossExam walkthrough, the state was stored remotely in a Google Cloud Storage (GCS) bucket.

Why this matters:

- Terraform can keep track of previously created resources.
- A later run can compare the current configuration with the resources it manages.
- It does not need to treat every run as if it were starting from an empty environment.
- Teams have a shared, remote location for the state instead of depending only on one developer's local machine.

The class used a bucket name based on the GCP project ID plus a Terraform-state suffix. The project ID is unique, which helps avoid global bucket-name collisions. The earlier bucket name was deleted and recreated using this more reliable naming approach.

> **Important:** The exact bucket name in the demo belongs to the instructor's project. Use a unique name derived from your own GCP project ID.

### `terraform init` and `terraform apply`

Two commands were central to the walkthrough:

**`terraform init`**

- Initializes the Terraform working directory.
- Configures the backend where the state will be stored.
- Downloads the provider plugins required by the configuration.
- Connects Terraform to the configured GCS backend.

The command must be run from the Terraform configuration directory. During the live demonstration, the first attempt failed because the terminal was in the wrong directory. The successful run was performed from the repository's `infra/terraform` directory.

The backend bucket was supplied through a backend configuration argument. The demonstrated command pattern was:

```bash
terraform init -backend-config="bucket=<YOUR_PROJECT_ID>-tf-state"
```

Replace the placeholder with the exact bucket you created and use the actual backend name expected by the repository.

**`terraform apply`**

- Reads the Terraform configuration.
- Calculates the changes required to reach the declared state.
- Displays the proposed plan.
- Waits for confirmation before applying the changes.

Mayank reviewed the proposed plan and typed `yes` to proceed. This explicit approval is important because applying Terraform can create, update, or destroy real cloud resources.

The first apply can take a long time because the project creates multiple managed services. Terraform is not simply uploading the application; it is provisioning the infrastructure on which the application will run.

### Idempotency and Existing Resources

Terraform keeps track of the resources it manages. When the configuration and state are correct, another apply does not blindly recreate every resource from scratch.

The class contrasted the first run with later runs:

- The first apply had a large set of resources to create.
- A later run recognized resources already present in Terraform state.
- The later run therefore had fewer additions and imports/changes to process.

The instructor also encountered an error because a service account from an earlier run already existed. He had deleted or recreated resources during his own testing, so the instructor's environment was not identical to a learner's fresh environment. He explained that the same error was not necessarily expected for everyone.

**Lesson:** Do not assume that a resource-creation error means the Terraform configuration is universally broken. Check whether the resource already exists, whether it is recorded in the state, and whether the current project matches the configuration.

---

## ☸️ Kubernetes and Google Kubernetes Engine

### What Kubernetes Does

Kubernetes manages containerized workloads according to a declared desired state.

A Kubernetes manifest describes what should run and how it should run. Kubernetes works to keep the actual cluster state aligned with that declaration.

For example:

- If a container or pod fails, Kubernetes can recreate it.
- If more application replicas are required, Kubernetes can run more pods.
- If fewer replicas are needed, the workload can scale down according to its configuration.

This makes the deployment less dependent on a single long-running process on one machine.

### What Is a Pod?

A **pod** is the basic scheduling unit Kubernetes manages. A pod contains one or more containers that run together and share certain resources.

For the class's simplified mental model:

- The container packages the application and its runtime dependencies.
- The pod is the Kubernetes unit in which the containerized workload is scheduled.
- Multiple pods can run replicas of an application.
- Kubernetes manages the desired number and health of those pods.

The instructor simplified this explanation for the class; a pod should not be treated as exactly the same thing as a virtual machine.

### Vertical Scaling vs Horizontal Scaling

Mayank briefly misspoke while explaining the scaling distinction, then corrected himself. The correct distinction is:

| Scaling type | Meaning | Example |
|---|---|---|
| Vertical scaling | Increase the resources available to one machine/instance. | Move from a smaller machine to a larger machine with more CPU/RAM. |
| Horizontal scaling | Add more application instances/replicas. | Run more pods so multiple replicas can handle incoming requests. |

A single machine has practical resource limits. Increasing its CPU and memory can help, but it does not provide unlimited capacity. Horizontal scaling adds more application replicas so work can be distributed.

Kubernetes is commonly used to manage these replicas for containerized applications.

### Why GKE Autopilot Was Used

The class used **Google Kubernetes Engine (GKE) Autopilot**.

Mayank was asked why the project used GKE instead of Cloud Run. His explanation was that this project was intended to demonstrate Kubernetes pods and autoscaling. GKE provided the Kubernetes deployment model needed for that learning objective.

In Autopilot, Google manages much of the underlying node infrastructure while the application team specifies the Kubernetes workloads it needs. The application is still deployed as pods and containers.

### Kubernetes Configuration in the Repository

The class navigated to the Kubernetes infrastructure configuration, including the `infra/k8` area and worker settings.

The configuration included operational values such as:

- Worker counts.
- Scaling-related settings.
- Worker start/end scheduling settings.
- Agent and background-worker configuration.
- Redis/Celery-related settings.

These values are project configuration, not universal Kubernetes defaults. The presentation and repository should be used to inspect the actual values for the CrossExam deployment.

---

## 🔐 Identity, Authentication, and Secret Management

The deployment separates **who is allowed to deploy** from **which credentials the running application needs**. It also avoids putting long-lived cloud credentials directly into the repository.

### Local Developer Authentication: `gcloud auth login`

The first authentication step connects the local Google Cloud CLI to a Google account.

```bash
gcloud auth login
```

The command opens a browser flow in which the developer selects the Google account to use. Mayank emphasized checking that the selected account is the one associated with the intended GCP project and billing/credits.

A common mistake is authenticating with a different Google account from the one that owns the project or has the available billing setup.

The active project can then be configured for subsequent CLI commands:

```bash
gcloud config set project <PROJECT_ID>
```

To inspect the currently configured project:

```bash
gcloud config get-value project
```

To list accessible projects:

```bash
gcloud projects list
```

Always confirm the active project before running commands that create, modify, or delete cloud resources.

### Application Default Credentials (ADC)

The class then used **Application Default Credentials (ADC)**.

```bash
gcloud auth application-default login
```

This is separate from logging in to the `gcloud` CLI.

| Authentication step | Main purpose |
|---|---|
| `gcloud auth login` | Authenticates the `gcloud` command-line interface. |
| `gcloud auth application-default login` | Creates local Application Default Credentials for client libraries and local application code that use ADC. |

This matters because Terraform providers, Google client libraries, or local Python code may use ADC to access Google Cloud APIs. Logging in to the CLI alone is not necessarily the same as configuring credentials for those libraries.

The class also set a quota project for ADC so that Google client libraries had a project associated with billing/quota usage. Use the exact command and project ID documented in the repository's deployment checklist.

### Why Workload Identity Federation Is Used for GitHub Actions

In the earlier Meridian deployment, learners had used a service-account JSON key. This class introduced **Workload Identity Federation (WIF)** as a way for GitHub Actions to authenticate to Google Cloud without storing a long-lived service-account key file.

The high-level flow is:

1. A GitHub Actions workflow runs.
2. GitHub issues an OIDC identity token for the workflow.
3. Google Cloud's Workload Identity Federation configuration trusts the appropriate GitHub identity.
4. The workflow exchanges that identity for short-lived Google credentials.
5. The authorized deployer service account provides the permissions required for deployment.

```mermaid
sequenceDiagram
    participant GH as GitHub Actions
    participant OIDC as GitHub OIDC
    participant WIF as GCP Workload Identity Federation
    participant SA as GCP Deployer Service Account
    participant GKE as Google Cloud / GKE

    GH->>OIDC: Request workflow identity token
    OIDC-->>GH: OIDC token
    GH->>WIF: Present identity token
    WIF->>WIF: Validate trusted identity
    WIF-->>GH: Short-lived credentials
    GH->>SA: Impersonate authorized deployer identity
    SA->>GKE: Deploy permitted resources/workloads
```

Mayank used the analogy of a short-lived visitor pass: the identity proves who is making the request, while the service account defines what that identity is allowed to do.

### WIF Provider vs Deployer Service Account

The instructor distinguished two different pieces:

| Component | Responsibility |
|---|---|
| Workload Identity Federation provider | Establishes how GitHub's workload identity is trusted and mapped to Google Cloud. |
| Deployer service account | Supplies the permissions that the authenticated workflow can use. |

In simple terms:

- The **provider** answers: “Who is this workflow, and do we trust this identity?”
- The **service account** answers: “What is this workflow allowed to do?”

Both must be configured correctly. WIF authentication does not automatically grant unrestricted access; the deployer identity still needs the appropriate IAM permissions.

### Runtime Identity Is a Separate Concern

The class also discussed identities and access for workloads running inside Google Cloud. The deployment identity used by GitHub Actions and the runtime identity used by application workloads have different jobs.

- GitHub Actions needs permissions to build and deploy the application.
- Running pods need permissions to access only the cloud services and secrets required at runtime.

Avoid giving the deployed application the same broad permissions as the CI/CD deployer identity.

---

## 🔑 Gemini API Key: Secret Manager

### Why the Key Must Not Be Committed to Git

Mayank emphasized that API keys should not be embedded in application source code or committed to GitHub. A `.env` file containing secrets should be excluded through `.gitignore`.

The deployment used **Google Cloud Secret Manager** to store the Gemini API key.

### The Demonstrated Key-Upload Flow

The class showed this sequence:

1. Create a temporary local file called `key.txt`.
2. Put only the Gemini API key in that file.
3. Use the `gcloud` Secret Manager command to add a new secret version from the file.
4. Confirm that Secret Manager reports a new version.
5. Remove the temporary `key.txt` file after the key has been uploaded.

The command pattern shown in class was equivalent to:

```bash
gcloud secrets versions add <SECRET_NAME> --data-file=key.txt
```

Use the exact secret name expected by the CrossExam configuration. The transcript identifies a CrossExam Gemini API-key secret, but the precise spelling should be copied from the repository/presentation.

The key is stored as a **secret version**, rather than being placed in the application source code.

> **Security warning:** Never use the instructor's displayed key. Create your own Gemini API key. Do not commit `key.txt`, `.env`, service-account keys, or other credentials to GitHub. Delete temporary plaintext key files when the upload is complete.

### How the Running Application Gets the Secret

The class showed Secret Manager as part of the infrastructure and discussed adding the Gemini key before application pods start. The application needs the key at runtime for its LLM calls.

The intended security boundary is:

- The key is held in Secret Manager.
- The application workload receives access through the configured cloud identity/secret integration.
- The key is not hard-coded into the Docker image or committed source code.
- The runtime receives the credential through the deployment's secret mechanism.

A learner asked whether the secret is deployed into GKE as a secret. Mayank confirmed that the key was added in the GKE secret flow for the application.

---

## 🗂️ Terraform Project Configuration

### Creating the Local Terraform Variables File

The class navigated to the repository's `infra/terraform` directory and used the example Terraform variables file as the starting point for the local configuration.

The pattern is similar to an `.env.example` file:

1. Keep the example template in the repository.
2. Copy it to the local working filename expected by Terraform.
3. Fill in the values for your own GCP project and deployment.
4. Keep project-specific or sensitive local values out of source control.

The transcript's recognition of the exact filename is unclear in places. Follow the current filename and instructions in the repository rather than relying on a guessed spelling.

### Values Configured

The class showed configuration for items such as:

| Configuration | Purpose |
|---|---|
| GCP project ID | Identifies the Google Cloud project to provision. |
| Region | Determines where regional resources are created. |
| GitHub repository | Identifies the repository used by the deployment identity/configuration. |
| Alert email | Email address used for operational notifications. |
| Worker settings | Controls the worker configuration and scaling-related values. |
| LLM provider | The demo used Gemini. |
| LLM request/budget settings | Limits or controls AI request usage in the application. |

Mayank showed the region as an Asia South setting. The exact region identifier should match the value supported by the current repository configuration and the GCP resources being created. Do not copy the instructor's region blindly if the project configuration specifies a different one.

### Worker Configuration

The instructor also opened the Kubernetes worker configuration under the `infra/k8` area.

The configuration covered the number of workers and scheduling/scaling-related settings. It also included Celery/Redis and agent-worker configuration.

The lesson is that worker counts and other runtime capacity settings should be explicit configuration, not values that an operator has to remember to change manually in the cloud console.

---

## 🏗️ Provisioning the CrossExam Cloud Infrastructure

### What Terraform Created

Terraform was used to provision the foundation for the complete CrossExam application. Mayank described the result in five broad resource families: compute, data, networking, security/identity, and observability.

| Resource area | Cloud resource / component | Role in CrossExam |
|---|---|---|
| Compute | GKE Autopilot cluster | Runs the API, web/reader, agent, and Flower-related workloads as Kubernetes deployments/pods. |
| Container images | Artifact Registry | Stores the Docker images built by the deployment pipeline. |
| Networking | VPC and Cloud NAT | Provides network connectivity; Cloud NAT lets private workloads reach external APIs without assigning each pod its own public IP. |
| Database | Cloud SQL for PostgreSQL | Managed relational database used by the application. |
| Queue/cache | Memorystore for Redis | Managed Redis service used for task/queue-related components, including the Celery workflow. |
| Identity and access | IAM and Workload Identity Federation | Controls which identities can authenticate and which operations they can perform. |
| Secrets | Secret Manager | Stores the Gemini API key as a managed secret version. |
| Observability | Cloud Logging, Cloud Trace, Cloud Monitoring/alerting | Collects logs, traces, metrics, and alert signals from the deployed environment. |

The class also referred to the GKE Autopilot platform layer and related infrastructure resources, including networking and routing components.

### Why Cloud SQL and Memorystore Are Used

The cloud deployment does not rely on a database or Redis process running only on the developer's laptop.

- **Cloud SQL for PostgreSQL** supplies the managed PostgreSQL database for the deployed application.
- **Memorystore for Redis** supplies a managed Redis service for queue/cache-related functionality.

Using managed services moves responsibilities such as provisioning and service operation into the cloud platform, while the application still needs correct connection configuration, access control, and monitoring.

### Cloud NAT

Cloud NAT allows workloads without public IP addresses to make outbound connections to the internet when required.

For example, an agent workload may need to call an external LLM API. Cloud NAT provides the outbound network path without assigning a public IP address to every pod.

### Artifact Registry

Artifact Registry stores container images used by the Kubernetes deployment.

The GitHub Actions pipeline builds the Docker image and pushes it to the registry. The GKE workload then uses the published image when the deployment is rolled out.

### Observability in the Cloud

For the deployed environment, the project used Google Cloud's observability services:

- Pod standard output/error is collected by Cloud Logging.
- Cloud Trace is used for tracing in the cloud deployment.
- Application metrics are integrated with the cloud monitoring path.
- Alert policies are created for operational visibility.

Mayank referred to **six monitoring alert policies** among the resources Terraform created. He contrasted the cloud monitoring setup with the local Prometheus/Grafana approach used earlier in the project.

### Understanding the Infrastructure Through the Repository

Mayank repeatedly asked learners to use the architecture slides and Terraform files to understand what each resource does. The key files and folders shown included:

- `infra/terraform` – Terraform configuration and related variable/provider/output files.
- `infra/k8` – Kubernetes configuration.
- `infra/k8/workers` – worker configuration.
- `deploy.yml` – GitHub Actions deployment workflow.
- `.env.example` and related configuration templates – examples of application environment settings.

The actual resource settings are defined in the repository's configuration. These notes describe the roles discussed in class, not a substitute for inspecting the specific Terraform files.

---

## ⏳ Terraform Apply: What Happened During the Live Run

### Initial Provisioning Takes Time

The first infrastructure apply took a substantial amount of time because it created several managed cloud services.

Mayank used the following approximate timings from his observed run as a guide:

| Provisioning activity | Approximate time mentioned |
|---|---:|
| Network and identity setup | Around 25 seconds |
| GKE Autopilot cluster | Around 4 minutes 34 seconds |
| Cloud SQL and managed data resources | Several minutes |
| Overall infrastructure creation | Roughly 15–20 minutes in the walkthrough |

These are example timings from the instructor's run, not service-level guarantees. Your deployment may take longer or shorter depending on the project, region, quotas, and cloud provisioning conditions.

### Reviewing the Terraform Plan

Before resources were created, Terraform presented a plan describing what it intended to provision.

The instructor reviewed the proposed actions and approved the apply. The run eventually reported approximately **74 resources added across five resource families with no reported errors** in the demonstration. Some of the earlier test runs had already created resources, so the exact number of additions shown on a learner's first or later run can differ.

### Save Terraform Outputs

After provisioning, Terraform printed outputs that would be needed for the GitHub deployment setup.

Mayank saved the outputs into a local text file (`deploy-outputs.txt`) so he could refer to them later.

This is important because values such as the Workload Identity Federation provider and deployer service account are generated or determined by the infrastructure configuration. The GitHub workflow needs the correct values for the current project.

Do not copy the instructor's output values. Your own Terraform run will produce values associated with your own cloud project.

### When Cloud Costs Begin

Mayank explicitly warned that **cloud usage charges begin once the infrastructure resources have been created and are running**. In this project, resources such as GKE, Cloud SQL, and Memorystore can incur ongoing charges.

Do not leave the lab environment running unnecessarily. The class ended with a strong instruction to remove the deployed project/resources after completing the exercise because Kubernetes and the associated managed services can become expensive.

---

## 🛠️ CrossExam Middleware Recap During Provisioning

While the Terraform deployment was running, a learner asked about middleware. Mayank briefly revisited the middleware structure in the project.

### Custom Middleware

The repository included custom middleware for application-specific controls and accounting, such as:

- **Injection guard middleware** – scans for instruction-injection patterns. The examples discussed included text such as “ignore/disregard previous instructions,” attempts to override the system prompt, and instructions asking the model to approve an invoice immediately.
- **Rate-limit middleware** – restricts how frequently a particular action or request can be made.
- **LLM-call recording / cost-ledger middleware** – records model-call activity and cost-related information.

### Framework Middleware

The class also recalled built-in or framework-provided middleware patterns covered earlier:

- Human-in-the-loop.
- Model-call controls.
- Model fallback.
- Model retry.
- PII masking.
- Summarization.
- Tool-call limits.

The middleware is constructed and then attached to the relevant agent. The class referenced a `buildMiddleware`-style function that selects which middleware to construct based on the requested kind/configuration.

The key architectural point is that middleware is applied to the agent execution path so that cross-cutting behavior can be added without embedding every control directly into each tool.

---

## 🔑 Supplying the Gemini Secret to the Deployed Application

Once Terraform created the infrastructure, the next step was to ensure that the application could access its Gemini API key.

### Add a Secret Version

The instructor demonstrated the following pattern:

```bash
# key.txt should contain only your own Gemini API key.
gcloud secrets versions add <SECRET_NAME> --data-file=key.txt
```

The command added a new version of the secret in Secret Manager. The resulting version number was shown in the terminal.

After verifying that the secret was stored, the temporary `key.txt` file could be removed.

### Why This Is a Separate Step

Terraform provisions the infrastructure, but the application still requires its own runtime configuration. The Gemini API key is not automatically available just because the GKE cluster and database exist.

This separation is intentional:

- Terraform creates the platform resources.
- Secret Manager stores the API key.
- The workload identity/secret configuration allows the application to retrieve or receive the secret.
- The agent can then make LLM calls at runtime.

A missing or empty Gemini secret can prevent application pods from becoming ready. Mayank specifically pointed out that a pod may fail to start when the required Gemini key has not been provided.

---

## ⚙️ GitHub Actions: Preparing the Deployment Workflow

### Why GitHub Actions Is Used

Once the infrastructure exists, GitHub Actions automates the process of building and deploying changes from the repository.

This follows the same broad CI/CD idea learners used in the earlier Meridian project, but the CrossExam deployment is more involved because it targets a Kubernetes environment on GKE.

For ordinary application changes after the cloud foundation has been provisioned, GitHub Actions handles the deployment workflow. Learners do not need to repeat the entire Terraform setup for every code change.

### Four GitHub Repository Variables

Mayank demonstrated adding four deployment-specific values under:

**GitHub repository → Settings → Secrets and variables → Actions → Variables**

The four values corresponded to:

| Variable | Value source / purpose |
|---|---|
| `GCP_PROJECT_ID` | The learner's Google Cloud project ID. |
| `GCP_REGION` | The region used by the infrastructure. |
| `GCP_WIF_PROVIDER` | The Workload Identity Federation provider identifier, obtained from Terraform outputs. |
| `GCP_DEPLOYER_SA` | The deployer service-account identity, obtained from Terraform outputs. |

Use the exact variable names expected by the current workflow file. Values are project-specific: the WIF provider and service-account identity will not be the same for every learner.

The instructor used GitHub **Variables** for these identifiers and noted that variables are visible in the repository settings. Sensitive credentials should instead be stored as GitHub Secrets or, preferably where appropriate, in a managed secret service such as Secret Manager.

### Optional Configuration

The class also mentioned optional deployment configuration:

- A LangSmith API key can be added if tracing is enabled for the deployment.
- LangSmith tracing must be enabled through the environment configuration; adding an API key alone is not enough if the tracing flag remains off.
- The LLM provider can be changed to Vertex AI if the project is configured for that option.
- A public web/load-balancer setting exists for a public demo configuration. Mayank did not enable it in this walkthrough.

Use the repository's environment example and deployment documentation for the exact optional variable names.

---

## 🚀 What the `deploy.yml` Workflow Does

The deployment workflow is the bridge between the GitHub repository and the already-provisioned GCP environment.

The file includes deployment configuration such as:

- Project ID.
- Region.
- Workload Identity Federation provider.
- Deployer service account.
- Cluster and Kubernetes namespace information.
- Docker/image settings and deployment steps.

The general execution sequence explained in class was:

```mermaid
flowchart TD
    Start["Push to main / manually run workflow"] --> Auth["Authenticate GitHub Actions to GCP using WIF"]
    Auth --> Build["Build Docker image"]
    Build --> Push["Push image to Artifact Registry"]
    Push --> Migrate["Run database migration job"]
    Migrate --> Rollout["Roll out Kubernetes workloads to GKE"]
    Rollout --> Smoke["Run smoke test through the web/API path"]
    Smoke --> Done["Deployment validated"]

    style Auth fill:#0f766e,color:#fff
    style Done fill:#15803d,color:#fff
```

### 1. Authenticate Through WIF

GitHub Actions uses its OIDC identity and the configured Workload Identity Federation provider to obtain short-lived Google Cloud credentials.

The workflow then uses the permissions associated with the deployer service account.

### 2. Build the Docker Image

The workflow uses Docker to build the application image. Docker is still part of the deployment even though Terraform and Kubernetes are managing the cloud infrastructure and workloads.

### 3. Push the Image to Artifact Registry

After the build, the image is pushed to the Google Cloud Artifact Registry repository created by Terraform.

### 4. Run the Database Migration Job

The workflow runs the migration step before rolling out the new application version. This helps ensure the database schema is prepared for the application code being deployed.

### 5. Roll Out the Kubernetes Workloads

The deployment updates the Kubernetes workloads in GKE so that the cluster runs the newly built application image.

### 6. Run a Smoke Test

A smoke test checks that the deployed application can be reached through the intended web/API path and that the basic deployment is responding.

A successful build alone is not enough. The rollout and smoke test provide additional confirmation that the deployed service is operational.

---

## 🧪 Running the GitHub Actions Workflow

### Starting the Workflow

The class showed two ways to start the workflow:

1. Open the repository's **Actions** tab and use **Run workflow** for the deployment workflow.
2. Use the GitHub CLI workflow-run command shown in the repository/presentation, targeting the `main` branch.

The transcript's recognition of the exact command is imperfect, so use the workflow filename and syntax in the current repository. The workflow is named `deploy.yml` in the class discussion.

Before running it, confirm that the repository's Actions settings allow workflows to execute. If the Actions tab is unavailable or workflows are disabled:

1. Open repository **Settings**.
2. Open **Actions → General**.
3. Check the allowed-actions setting.
4. Enable the actions/reusable-workflows configuration required by the repository's workflow.

### First Run: A Configuration Error

The instructor's first workflow attempt failed while reading the environment/configuration values. The error indicated an invalid format and missing fields associated with the WIF provider/project configuration.

On inspection, one of the copied GitHub variable values contained an unwanted extra line/newline. The instructor corrected the variable and ran the deployment again.

This is a useful debugging lesson:

- Copy the full value from Terraform outputs.
- Do not omit the beginning or end of an identifier.
- Avoid leading/trailing spaces or accidental line breaks.
- Verify that each variable name matches the workflow exactly.
- Make sure values belong to the current GCP project.

### Successful Run

After the variable was corrected, the workflow progressed through the image build and deployment stages.

The demonstration showed GitHub Actions:

- Building the Docker image.
- Running the GKE authentication/deployment steps.
- Handling the database migration.
- Rolling out the application.
- Running the smoke test.

Mayank showed a prior deployment run that took approximately five minutes. The exact duration is not guaranteed and can vary with image build time, caching, cluster state, and cloud provisioning.

### Do You Need to Repeat Terraform for Every Code Change?

No. The class explicitly clarified that after the infrastructure is provisioned, normal code changes are handled by the GitHub Actions deployment pipeline.

Terraform is used to establish and manage the infrastructure foundation. The application CI/CD workflow then builds and deploys new application versions into that existing environment.

---

## 🔍 Checking the GKE Deployment

After the workflow completed successfully, the next step was to inspect the deployed Kubernetes environment.

### Obtain Cluster Credentials

The class demonstrated using the `gcloud` command to fetch credentials for the GKE cluster so that `kubectl` could communicate with it.

The command pattern is:

```bash
gcloud container clusters get-credentials <CLUSTER_NAME> \
  --region <REGION> \
  --project <PROJECT_ID>
```

Use the actual cluster name, region, and project ID from your Terraform outputs/configuration.

### Inspect the Pods

The instructor then used `kubectl` to inspect the running pods.

```bash
kubectl get pods
```

The output showed the different application workloads, including the API, agent, Flower, and migration-related workloads. Some pod names in the transcript are not clear enough to reproduce exactly.

This check is useful for confirming whether:

- The deployment created the expected pods.
- Pods are running or have completed their one-off jobs.
- Any pod is failing or restarting.
- The migration workload has completed.

### Port Forwarding

The next demonstrated step was port forwarding from the cluster to the local machine so the application could be accessed for inspection.

The transcript reaches the beginning of this step at the three-hour cutoff. The exact service name, local port, remote port, and final browser URL were not captured in the teaching portion covered here, so they are not invented in these notes. Follow the corresponding repository/presentation command for the actual port-forward configuration.

---

## 💸 Cost and Cleanup: Do Not Leave the Lab Running

Mayank gave a direct warning after the deployment completed: **delete the cloud project or all lab resources when you have finished testing**.

The CrossExam deployment provisions multiple billable services, including:

- GKE Autopilot resources.
- Cloud SQL for PostgreSQL.
- Memorystore for Redis.
- Networking resources.
- Container registry storage and images.
- Logging, tracing, and monitoring resources where applicable.

Charges can begin once the infrastructure is provisioned and running. Keeping the environment alive after the exercise can continue to incur costs.

### Safe Cleanup Checklist

- [ ] Confirm that you no longer need the deployed application.
- [ ] Save any logs, outputs, screenshots, or notes that you need.
- [ ] Follow the cleanup procedure provided in the repository/presentation.
- [ ] Delete the resources or the dedicated test project as instructed.
- [ ] Verify in the GCP console that the billable resources have been removed.
- [ ] Check that no separate resources remain outside the project you deleted.

The class mentioned cleanup commands would be added to the presentation. Use those project-specific instructions rather than guessing a destructive command. In particular, understand whether you are cleaning up a dedicated test project or a shared project before deleting anything.

---

## 🧠 Key Concepts to Remember

| Concept | What to remember |
|---|---|
| LangSmith | Traces agent and LLM execution, including model/tool calls, latency, token usage, and cost information. |
| Flower | Monitors Celery workers and background tasks; it is not replaced by LangSmith. |
| Prometheus / Grafana | Used for metrics and dashboards. |
| Structured logs | Useful for event-level debugging and understanding failures. |
| Terraform | Defines and provisions infrastructure as code. |
| Terraform state | Tracks infrastructure managed by Terraform; the class used a GCS bucket as the remote backend. |
| `terraform init` | Initializes the working directory, backend, and provider plugins. |
| `terraform apply` | Shows the proposed infrastructure changes and applies them after approval. |
| Kubernetes | Maintains application workloads according to declared manifests and manages pod replicas. |
| Pod | The basic Kubernetes scheduling unit containing one or more containers. |
| Vertical scaling | Increasing resources on one machine/instance. |
| Horizontal scaling | Increasing the number of application replicas/pods. |
| GKE Autopilot | Managed Kubernetes environment used for the CrossExam deployment. |
| Cloud SQL | Managed PostgreSQL database used by the application. |
| Memorystore | Managed Redis used for queue/cache-related components. |
| Cloud NAT | Provides outbound connectivity for workloads that do not have their own public IPs. |
| Artifact Registry | Stores container images built by the CI/CD workflow. |
| Secret Manager | Stores API keys and other secrets as managed secret versions. |
| ADC | Local credentials used by Google client libraries and application code. |
| Workload Identity Federation | Lets GitHub Actions authenticate to GCP using OIDC and short-lived credentials rather than a static JSON key. |
| Deployer service account | Defines the permissions GitHub Actions can use during deployment. |
| GitHub Actions | Builds the application image, pushes it, runs migrations, rolls out Kubernetes workloads, and performs a smoke test. |

---

## 💬 Live Q&A Highlights

The following questions came up during the teaching portion and are included because they clarified the architecture.

### Does LangSmith Monitor Celery Workers?

No. The distinction made in class was that LangSmith traces agent execution, while Flower is used for Celery worker monitoring. Use infrastructure/application monitoring for the rest of the system.

### Does LangSmith Support Private or Customer-Cloud Deployment?

Mayank checked the available options during class and showed SaaS, BYOC, and a hybrid approach. The discussion did not establish the exact feature parity or deployment constraints for each option. Check the current LangSmith documentation before making a deployment decision.

### Why Use Terraform If We Still Have to Run Setup Commands?

The initial commands prepare the local environment and the Terraform backend. Terraform still provisions the defined infrastructure through the configuration files. The setup commands do not replace the infrastructure definition.

### Why Do We Need a GCS Bucket for Terraform?

Terraform needs a state backend so it can remember which resources it manages and compare later changes against that state. The class used a GCS bucket for this purpose.

### Why Was the First Terraform Run Taking So Long?

The project provisions multiple managed services, especially GKE and Cloud SQL/Redis-related infrastructure. The first apply therefore takes longer than a normal application-only deployment.

### Why Use GKE Instead of Cloud Run?

Mayank explained that GKE was chosen for this project to demonstrate Kubernetes, pods, and autoscaling. The teaching objective was to deploy and operate Kubernetes workloads rather than use a simpler container hosting path.

### What Is the Difference Between WIF and the Deployer Service Account?

WIF establishes and validates the workflow identity. The deployer service account supplies the permissions that the authenticated workflow can use. Both parts are needed.

### Do We Need to Re-run Terraform Whenever We Change Application Code?

No. Once the infrastructure exists, GitHub Actions handles normal code deployment. Terraform is not intended to be re-run manually for every application code change.

### Why Did the First GitHub Actions Run Fail?

The instructor found an improperly copied variable value with an extra line/newline. Correcting the value allowed the deployment workflow to proceed.

### Why Is the Gemini Key Required?

The CrossExam agents make LLM calls. The deployed application needs a valid Gemini API key to perform those calls. The class stored the key in Secret Manager and made it available to the runtime rather than committing it to source code.

### Is Deployment More Complex Than Building the Agent?

Mayank acknowledged that infrastructure and deployment can introduce more moving parts than local agent implementation. That is why the project included a staged deployment guide and detailed architecture material.

---

## ✅ Action Items After Class

1. **Read the CrossExam repository and presentation.** Focus on the architecture, deployment checklist, Terraform files, Kubernetes configuration, and the `deploy.yml` workflow.
2. **Understand the LangSmith integration.** Create a project/API key, enable tracing through the repository's environment configuration, and inspect a local CrossExam run.
3. **Prepare the GCP project.** Create a dedicated project, connect the correct billing account, and verify the selected Google account.
4. **Install and authenticate the CLI tools.** Set up the Google Cloud CLI, Terraform, `kubectl`, and the required GKE authentication component. Configure both CLI login and ADC as described in the repository.
5. **Configure Terraform.** Create a unique remote state bucket, prepare the local Terraform variables file, and run the initialization/validation steps from the correct directory.
6. **Review the Terraform plan before applying it.** Understand the resources that will be created and approve the plan only when it matches the intended project.
7. **Store your own Gemini key securely.** Add it to Secret Manager using the documented flow; do not use the instructor's key or commit a plaintext key file.
8. **Set the four GitHub Actions variables.** Use the project ID, region, WIF provider, and deployer service-account output from your own Terraform deployment.
9. **Run the GitHub Actions deployment.** Check the build, registry push, migration, Kubernetes rollout, and smoke-test stages.
10. **Inspect the GKE workloads.** Obtain cluster credentials, run `kubectl get pods`, and follow the repository's port-forwarding instructions.
11. **Clean up after testing.** Remove the lab infrastructure using the repository's cleanup instructions so that cloud resources do not continue to incur charges.

---

## 🎯 Final Takeaways

- Agent observability and infrastructure observability are different concerns. LangSmith, Flower, Prometheus/Grafana, and structured logs each provide a different view.
- A production deployment is more than putting an API on the internet. It includes compute, networking, database, queueing, identities, secret handling, monitoring, and a repeatable release process.
- Terraform makes cloud infrastructure reproducible and reviewable. The remote state backend is essential to tracking the resources Terraform manages.
- Kubernetes manages the desired state of containerized workloads through pods and deployments. Horizontal scaling adds replicas rather than making one machine larger.
- Workload Identity Federation lets GitHub Actions authenticate to Google Cloud through OIDC and short-lived credentials rather than storing a long-lived service-account JSON key.
- Secret Manager keeps the Gemini key outside source code and supplies it to the deployed application through the configured runtime secret path.
- GitHub Actions automates image build/push, database migration, Kubernetes rollout, and smoke testing after the infrastructure is ready.
- Cloud resources can incur charges as soon as they are provisioned. Clean up the lab environment after testing.

---

*Coverage note: These notes stop at the three-hour mark of the transcript. The final captured teaching step begins obtaining GKE credentials, listing pods, and starting port forwarding. Material after that point is excluded.*
