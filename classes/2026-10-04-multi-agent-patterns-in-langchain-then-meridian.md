# Class 25 · Sun 4 Oct 2026 · Multi-agent patterns in LangChain, then Meridian AI intro

> A long, in-depth walk through subagents, handoffs, skills and routers in LangChain v1, followed by the first look at the Meridian AI project and a long open Q&A.

**Module:** [MCP in LangChain and multi-agent patterns](../modules/05-langchain-mcp-and-multi-agent) · **Transcript:** [2026-10-04.vtt](../transcripts/2026-10-04.vtt) · **Recording:** 4 h 07 min · **Full notes:** [2026-10-04-multi-agent-patterns-in-langchain.md](../notes/2026-10-04-multi-agent-patterns-in-langchain.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Code folder | `modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/` | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code folder | `modules/06-meridian-ai/` | [open](../modules/06-meridian-ai) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Multi-agent overview notebook (cinema booking, skills) (`00_Multi_Agent_Overview.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/00_Multi_Agent_Overview.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/00_Multi_Agent_Overview.ipynb) |
| Notebook | Customer support handoff notebook (`02_Handoffs_Customer_Support.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/02_Handoffs_Customer_Support.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/02_Handoffs_Customer_Support.ipynb) |
| Notebook | Router knowledge base notebook (`03_Router_Knowledge_Base.ipynb`) | [open](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/03_Router_Knowledge_Base.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/03_Router_Knowledge_Base.ipynb) |
| Slides | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) |  |
| Repo | Meridian AI repository | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/README.md) |
| Code | GitHub Actions deploy workflow | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/.github/workflows/deploy.yml) |
| Code | Meridian backend API endpoints | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/endpoints.py) |
| Code | Audit agent prompts and tools | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/prompts.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/agent/prompts.py) |
| Code | Pydantic schemas | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/schemas.py) | [download](https://github.com/mayank953/meridian-ai-learner/raw/main/backend/api/schemas.py) |
| Transcript | `2026-10-04.vtt` | [open](../transcripts/2026-10-04.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-10-04.vtt) |
| Notes | `2026-10-04-multi-agent-patterns-in-langchain.md` | [open](../notes/2026-10-04-multi-agent-patterns-in-langchain.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-10-04-multi-agent-patterns-in-langchain.md) |

## What was taught

The class opened with why one agent stops being enough and named the five LangChain patterns: subagents, handoffs, skills, router and custom workflow. It compared them on distributed development, parallelism, multi-hop work and direct user contact, then on call count with a buy-coffee example. Each pattern was then run or read in code: a cinema booking supervisor with two specialist subagents, a three-step warranty customer-support handoff built on state, middleware and a checkpointer, a refund-policy skill loaded by a tool and then by middleware, and the docs GitHub/Notion/Slack router built on LangGraph. The last part introduced the Meridian AI project (problem, architecture, code tour, GCP free tier), and the rest of the session was open Q&A on career, projects and course scope.

## Main ideas

- Start with one agent; split into several only for context management, team ownership or parallel work.
- A subagent is a full agent wrapped in a tool; its answer always returns to the supervisor, and the user never talks to it directly.
- In LangChain a handoff is one agent whose system prompt, tools (and optionally model) change with a state variable, so the specialist answers the user directly.
- Handoff steps share information through state that tools update with Command, kept across turns by a checkpointer; middleware sends only the current step's tools to the model.
- A skill is just a prompt loaded on demand; the model needs the skill names and descriptions in front of it to choose one, which is why a middleware that injects them scales better than editing a tool description.
- A router is a classification function, not an agent: it fans out to specialist agents and a synthesize step merges their answers. Three agents alone are not multi-agent until a workflow connects them.
- Weigh latency and token cost: the buy-coffee comparison gives 4 calls for subagents and 3 for handoff, skills and router.
- Concepts stay the same across frameworks (CrewAI crews, AutoGen teams), but LangChain/LangGraph gives lower-level control for cost and observability.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:06:45](../transcripts/2026-10-04.vtt#L48) | Why multi-agent | Mayank says LangChain makes multi-agent harder than other frameworks, then lists when one agent is not enough: context, distributed teams, parallel work. |
| [00:13:16](../transcripts/2026-10-04.vtt#L256) | Five patterns introduced | Subagents, handoffs, skills, router and custom workflow are named; handoff is explained with AutoGen's triage agent and a one-agent-changes-clothes idea. |
| [00:30:30](../transcripts/2026-10-04.vtt#L1012) | Choosing a pattern | The docs comparison table and diagrams are read for distributed development, parallelization, multi-hop and direct user interaction. |
| [00:38:04](../transcripts/2026-10-04.vtt#L1392) | Performance comparison | The buy-coffee example counts calls per pattern and shows the Claude email-reply skill loading live. |
| [00:46:11](../transcripts/2026-10-04.vtt#L1800) | Subagent code: booking specialist | A booking specialist agent is wrapped in a handle_booking_question tool for a supervisor, shown against an n8n agent-tool visual. |
| [00:54:06](../transcripts/2026-10-04.vtt#L2160) | Print-statement walkthrough | Print lines show the delegation, the rewritten request, the tool call and the follow-up question in the specialist's reply; a greeting skips the subagent. |
| [01:06:32](../transcripts/2026-10-04.vtt#L2796) | Second specialist and prompt steering | A ticket specialist is added with Claude's help; the supervisor prompt is changed to book 2 seats without asking so it checks and then books. |
| [01:20:55](../transcripts/2026-10-04.vtt#L3616) | Handoff the LangChain way | The cinema ticket state (greeting or booking) is reviewed and the one-actor, many-roles idea is explained with the Dhoom 2 analogy. |
| [01:25:46](../transcripts/2026-10-04.vtt#L3828) | Customer-support handoff from the docs | Walks the docs code: extended state, tools that update state, three step prompts, a step-based middleware, and an agent with a checkpointer. |
| [01:55:30](../transcripts/2026-10-04.vtt#L5340) | Model per step and is it a handoff | Dynamic model choice per step is discussed (small, mid, large model), then a long exchange on whether this counts as a real handoff. |
| [02:08:35](../transcripts/2026-10-04.vtt#L5880) | Skills as a tool | The refund_policy skill is loaded by a load_skill tool; removing the name from the description makes the model invent a skill name. |
| [02:19:27](../transcripts/2026-10-04.vtt#L6424) | Skills as middleware | A SkillMiddleware injects skill names and descriptions into the system prompt, and an allowed flag models Claude's skill on/off switch. |
| [02:42:16](../transcripts/2026-10-04.vtt#L7628) | Router pattern | The docs GitHub/Notion/Slack router is read: state schemas, classify, fan-out, synthesize; defining three agents alone is not multi-agent. |
| [02:56:16](../transcripts/2026-10-04.vtt#L8336) | Meridian AI project overview | Course slides, the architecture, the GCP free trial, and a code tour of the backend, prompts, tools, Docker and the deploy workflow. |
| [03:05:46](../transcripts/2026-10-04.vtt#L8776) | Meridian problem and stack | The four-party purchase sign-off, the two features (ask a document, audit a purchase) and the storage, tracing and scaling pieces. |
| [03:19:10](../transcripts/2026-10-04.vtt#L9440) | Open Q&A to the end | Questions on Mermaid in VS Code, FDE versus this course, learning pace for non-coders, system design, templates, Vertex AI and the class ends at 04:07. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:08:25](../transcripts/2026-10-04.vtt#L96) | Multi-agent overview notebook (cinema booking, skills) | [`00_Multi_Agent_Overview.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/00_Multi_Agent_Overview.ipynb) | Mayank calls it one more notebook he added; it holds the ticket state, the booking specialist supervisor and the refund_policy skill code run in class (best match by code content). |
| [00:19:36](../transcripts/2026-10-04.vtt#L520) | Cinema ticket state (greeting / booking) example | [`00_Multi_Agent_Overview.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/00_Multi_Agent_Overview.ipynb) | Shown as the first small handoff example: a state that switches the system prompt between greeting and booking. |
| [00:14:50](../transcripts/2026-10-04.vtt#L316) | AutoGen handoff documentation | not in the repo | Opened to show a triage agent transferring a conversation; URL not stated. |
| [00:46:11](../transcripts/2026-10-04.vtt#L1800) | Subagent booking specialist supervisor | [`00_Multi_Agent_Overview.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/00_Multi_Agent_Overview.ipynb) | Run with print statements, then extended with a ticket specialist. |
| [00:49:13](../transcripts/2026-10-04.vtt#L1960) | n8n workflow view | not in the repo | Used as a visual to show an agent attached as a tool to another agent. |
| [00:42:58](../transcripts/2026-10-04.vtt#L1612) | Claude app skills | not in the repo | Asked Claude to reply to a manager about a holiday to show it loading a skill first; later showed the skills list and on/off switch. |
| [01:25:46](../transcripts/2026-10-04.vtt#L3828) | LangChain docs: handoffs customer-support example | not in the repo | The class code for state, tools, step prompts and step middleware was read from the official docs page; the page URL is not stated or listed. |
| [01:41:11](../transcripts/2026-10-04.vtt#L4560) | Customer support handoff notebook | [`02_Handoffs_Customer_Support.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/02_Handoffs_Customer_Support.ipynb) | Shown as the small project with diagrams that explains the same handoff flow; Mayank says he will share it. |
| [02:11:38](../transcripts/2026-10-04.vtt#L6016) | LangChain docs: skills pattern | not in the repo | Docs skill examples (sales analytics, inventory) and the middleware injection code were read; URL not stated. |
| [02:42:16](../transcripts/2026-10-04.vtt#L7628) | Router knowledge base notebook | [`03_Router_Knowledge_Base.ipynb`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns/03_Router_Knowledge_Base.ipynb) | Pointed to as a file already given that explains the router in depth; the walkthrough itself followed the docs page. Match is probable, not shown on screen. |
| [02:34:04](../transcripts/2026-10-04.vtt#L7184) | CrewAI documentation (agents, crew, process) | not in the repo | Opened to compare role/goal/backstory agents and sequential or hierarchical process with LangChain. |
| [02:56:16](../transcripts/2026-10-04.vtt#L8336) | Meridian AI course slides | [meridian-ai-course.netlify.app](https://meridian-ai-course.netlify.app) | Presentation shown for the project overview, problem and architecture diagrams (link from the instructor's list; not spoken in class). |
| [03:04:05](../transcripts/2026-10-04.vtt#L8724) | Meridian AI repository | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/README.md) | README and the code layout were shown; students are told to read the whole codebase before next class. |
| [02:57:58](../transcripts/2026-10-04.vtt#L8424) | Google Cloud free trial | not in the repo | Shown to explain the 90-day, 300 dollar credit and the refundable prepayment; students to open an account with auto-pay off. |
| [03:01:00](../transcripts/2026-10-04.vtt#L8584) | GitHub Actions deploy workflow | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/.github/workflows/deploy.yml) | Shown in the repo as the CI/CD file that will build and deploy the API. |
| [03:07:18](../transcripts/2026-10-04.vtt#L8852) | Meridian backend API endpoints | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/endpoints.py) | Scrolled to show audit, ask and upload endpoints, health status and an LRU cache. |
| [03:08:50](../transcripts/2026-10-04.vtt#L8928) | Audit agent prompts and tools | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/agent/prompts.py) | Shown as the control and risk agent prompts; the tools file with the live Frankfurter exchange-rate call was mentioned alongside (backend/agent/tools.py). |
| [03:13:27](../transcripts/2026-10-04.vtt#L9176) | Pydantic schemas | [github.com](https://github.com/mayank953/meridian-ai-learner/blob/main/backend/api/schemas.py) | Named as where Pydantic is used; the README was also opened to show the documentation. |

## Code folders

- [`modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns`](../modules/05-langchain-mcp-and-multi-agent/2026-10-04-multi-agent-patterns)
- [`modules/06-meridian-ai`](../modules/06-meridian-ai)

## Questions from class

- [00:28:57](../transcripts/2026-10-04.vtt#L936) **If handoff is enough, why do we need an orchestrator?** Handoff does not isolate context the way subagents do; it removes anyone in between, which is its main point.
- [01:13:54](../transcripts/2026-10-04.vtt#L3160) **What is the difference between agent-to-agent communication and using an agent as a tool?** Agent-to-agent (A2A) is a protocol between different frameworks, such as LangChain talking to CrewAI. Inside one system, the agent is called as a tool.
- [01:17:03](../transcripts/2026-10-04.vtt#L3416) **Would the supervisor still delegate if the prompt did not say to delegate booking questions?** It may, because it sees the tool and its description, but it depends on the model and description. Saying so explicitly raises the chance.
- [01:46:07](../transcripts/2026-10-04.vtt#L4816) **Why is NotRequired used in the custom state?** It marks keys as optional so they need not be set at the start; the first step is assumed and the others are filled in later.
- [01:48:18](../transcripts/2026-10-04.vtt#L4960) **How is the warranty status passed to the next step?** A tool updates the state and the in-memory checkpointer keeps it across turns, so the next step reads it.
- [01:53:28](../transcripts/2026-10-04.vtt#L5240) **If I want the same agent to reply, can I use a subagent instead?** No. A subagent result always goes back through the supervisor; in a handoff the agent that takes the request replies.
- [01:57:14](../transcripts/2026-10-04.vtt#L5420) **Is the customer-support example really a handoff, or only dynamic prompting?** Mayank agreed LangChain could implement it better but held that it is a handoff, since the step that takes the request is the one that answers.
- [02:00:53](../transcripts/2026-10-04.vtt#L5604) **Will the checkpointer grow huge with many tools?** The checkpointer stores state, not tools. What matters is what reaches the LLM, and the middleware sends only the current step's tools.
- [02:03:11](../transcripts/2026-10-04.vtt#L5728) **What does multi-agent mainly save, and can a supervisor call the subagents' tools?** Mainly context management and the use of cheaper models. The supervisor can call only its own tools.
- [02:17:49](../transcripts/2026-10-04.vtt#L6360) **How is a skill different from RAG?** RAG is different; the answer was deferred until RAG is covered.
- [02:33:10](../transcripts/2026-10-04.vtt#L7140) **Which is better for production, LangChain/LangGraph or CrewAI?** Mayank prefers LangChain/LangGraph for lower-level control over tokens, cost and observability.
- [02:36:27](../transcripts/2026-10-04.vtt#L7284) **How can the model be chosen automatically for cost and latency?** Write a function that picks the model and override the model in the middleware; test it, since no method is always right.
- [03:01:00](../transcripts/2026-10-04.vtt#L8584) **Can we follow the project on AWS instead of GCP?** Use GCP for this project; AWS and Azure projects come later.
- [03:31:32](../transcripts/2026-10-04.vtt#L10012) **Will a later project cover Vertex AI and Agent Engine?** Possibly with ADK; this project used LangChain to show basic development, and Vertex pricing can climb quickly.

## Assignments

- Create a GCP free-trial account and keep auto-pay off.
- Read the whole Meridian AI codebase before the next class.
- Run the multi-agent notebooks (add your own key) and try the patterns yourself.
- Give ratings and reviews on the Udemy courses.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [04:07:47](../transcripts/2026-10-04.vtt#L11652) | Duration about 3 hours 15 minutes and notes compiled from the teaching portion. | Transcript runs 00:05:15 to 04:07:47. Teaching ends around 03:05; about one hour of open Q&A follows. |
| [00:19:36](../transcripts/2026-10-04.vtt#L520) | The subagent section starts the cinema example; the cinema ticket state (greeting or booking) handoff example is not mentioned. | A small cinema ticket state with greeting and booking prompts is shown first as a handoff example before the customer-support code. |
| [02:56:16](../transcripts/2026-10-04.vtt#L8336) | Meridian is described only through its problem, features and stack. | Mayank also toured the code (endpoints, prompts, tools, Dockerfile, deploy workflow), said MCP is not in this project, and said he will add it if students ask. |
| [03:19:10](../transcripts/2026-10-04.vtt#L9440) | Q&A highlights cover only about thirteen topic questions. | About fifty minutes of further Q&A is not in the notes: Mermaid in VS Code, FDE versus this course, how deep the project goes for non-coders, system design, templates, fact-checking, Vertex AI, game-agent design and how to learn VS Code project structure. |
| [02:11:38](../transcripts/2026-10-04.vtt#L6016) | The skills-as-tool code is a reconstructed version with a SkillMiddleware class and an allowed flag in a SKILLS list. | The allowed flag was only described verbally and shown as an idea to add; the class and middleware code came from the LangChain docs page. |
| [03:16:40](../transcripts/2026-10-04.vtt#L9320) | A Udemy coupon on multi-agent concepts was shared. | Mayank shared a paid-course coupon and then a second free one for the AI Basics course at 03:18:16; the first was said not to be free. |
| [02:54:44](../transcripts/2026-10-04.vtt#L8256) | No mention of the aside on Python video upload failure. | Around 02:54:44 to 02:56:16 Mayank explains that a Python course video upload to YouTube failed because of file size and that he will retry. |

## About the recording

- Recording starts at 00:05:15; the first minutes are missing.
- Several lines have speech-recognition errors (for example Jeb/Jev, Langraf, Hrithik/Dhoom) and some names are garbled.
- A break was announced at 01:57:10 and 02:04:27 but the transcript shows questions continuing, so no real break is visible.
- Student questions in the last hour are partly mis-attributed or unclear in places.

---

← [Class 24: MCP in LangChain: adapter, metadata, servers, auth](../classes/2026-10-03-mcp-in-langchain-adapter-metadata-servers-auth.md) · [All classes](../classes/README.md) · [Class 26: Meridian AI: the problem, two role lenses, project setup](../classes/2026-10-10-meridian-ai-the-problem-two-role-lenses-project.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
