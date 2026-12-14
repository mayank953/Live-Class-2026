# 👥 Multi-Agent Patterns in LangChain: Subagents, Handoffs, Skills, Router & the Meridian AI Project
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal
**⏱️ Duration:** ~3 hours 15 minutes | **📅 Session:** 04 October 2026

---

## 📰 Quick Updates
- 📓 **More notebooks were added** with diagrams and small projects (CineBot and customer support examples) for the multi-agent patterns. Run them yourself.
- 🚀 **The first major project, Meridian AI, was introduced.** Create a GCP account and read the whole codebase before the next class.
- 🎟️ A **Udemy course coupon** on multi-agent concepts was shared. Please rate and review the courses.
- 🗓️ **Still to come:** RAG (basics as the project needs them), observability and evals (partly through projects), and A2A.
- 🎯 **Project plan:** two to three projects on GCP, at least two on AWS and at least one on Azure, with completion targeted around January or February.

---
## Resources for the class
- LangChain docs: **Multi-agent** (overview, subagents, handoffs, skills, router, performance comparison)
- Class notebooks on the multi-agent patterns
- Meridian AI project repository (read the README first)
- Google Cloud free trial / free tier
---

## 🧭 Where We Are: From MCP to Multi-Agent Systems

The last class did MCP in practice and previewed the multi-agent patterns. Today goes through them in depth and ends with the first project.

Mayank's honest view: **LangChain makes multi-agent implementation a bit harder** than some other frameworks, which handle more of it for you. It can still do all of it, and LangGraph gives far more control.

---

## 🧩 The Core Idea: When One Agent Stops Being Enough

A single agent with the right tools and prompt handles most tasks. It struggles when it must choose between a dozen similar tools, hold unrelated knowledge in **one context window**, and follow **one prompt** that covers every situation.

Multi-agent patterns earn their complexity when you need:

- **Context management:** specialised knowledge without overwhelming one context window
- **Distributed development:** different teams own different capabilities
- **Parallelization:** specialised workers running subtasks at the same time

In LangChain v1, **agent = model + harness**, and a multi-agent system is several agent objects wired together in a few well-understood shapes.

```mermaid
flowchart TD
    subgraph One["Single agent"]
        S["🤖 1 agent<br/>20+ tools, one long prompt"]
    end
    subgraph Many["Multi-agent"]
        C["🧠 Coordinator"] --> A["Specialist A<br/>few tools"]
        C --> B["Specialist B<br/>few tools"]
        C --> D["Specialist C<br/>few tools"]
    end

    style S fill:#fecaca,stroke:#ef4444
    style C fill:#6366f1,color:#fff
```

---

## 🗂️ The Five Patterns

| Pattern | How it works |
|---|---|
| **Subagents** | A supervisor calls other agents **as tools**; control stays central |
| **Handoffs** | The agent's **prompt and tools change based on state** |
| **Skills** | One agent **loads specialised prompts on demand** to keep context small |
| **Router** | A classification step **fans out** to specialised agents, then synthesizes |
| **Custom workflow** | A hand-built LangGraph workflow for anything that doesn't fit above |

These can be **combined**.

### Choosing by Need

| Need | Subagents | Handoffs | Skills | Router |
|---|---|---|---|---|
| Distributed development (teams own components) | Highest; agents can even be deployed separately | Lower | Less | Lowest |
| Parallelization | High | Lower | No | High |
| Multi-hop | High | High | High | Lower |
| Direct user interaction | None, everything goes through the supervisor | High | High | Lower |

---

## ☕ Performance: The "Buy Me a Coffee" Comparison

At the end of the day two things matter besides answer quality: **latency** and **cost** (tokens). With a single agent and a `buy_coffee` tool it is simple. Here is how one request travels in each pattern:

| Pattern | Path | Calls |
|---|---|---|
| Subagents | Main agent → subagent (runs tool) → main agent → user | **4** |
| Handoffs | Transfer to the coffee agent → buy → reply **directly** to the user | **3** |
| Skills | Load the "how to buy coffee" skill → buy → reply | **3** |
| Router | Router LLM → coffee agent → result (optionally synthesized) | **3** |

```mermaid
flowchart LR
    U["👤 User"] --> M["Main agent"]
    M -->|"1 request"| S["Coffee subagent"]
    S -->|"result"| M
    M -->|"final answer"| U
```

The key distinction: with subagents the answer **always comes back through the main agent**; after a handoff you are **talking to the specialist directly**. The docs also compare repeat requests and multi-domain requests, which are worth reading.

---

## 🧰 Pattern 1: Subagents (Agents as Tools)

A subagent is a complete agent that you could invoke on its own. To give it to a supervisor, **wrap the invocation in a tool**. Subagents are **stateless**.

```python
# Reconstructed from the walkthrough; the shared notebook has the exact code.
from langchain.agents import create_agent
from langchain.tools import tool

@tool
def check_seat_availability(showtime: str) -> str:
    """Check seat availability for a showtime."""
    print(f"Checking seat availability for {showtime}")
    return "12 seats remaining in screen 3"

booking_specialist = create_agent(model, tools=[check_seat_availability])

@tool
def handle_booking_question(request: str) -> str:
    """Delegate a booking question to the booking specialist."""
    print(f"Delegating booking question: {request}")
    result = booking_specialist.invoke({"messages": [{"role": "user", "content": request}]})
    answer = result["messages"][-1].content
    print(f"Booking specialist result: {answer}")
    return answer

supervisor = create_agent(
    model,
    tools=[handle_booking_question],
    system_prompt="You are a cinema assistant. Delegate booking questions.",
)
supervisor.invoke({"messages": [{"role": "user", "content": "How many seats are left?"}]})
```

### What the Print Statements Showed

1. The supervisor **delegated** the question to the tool.
2. The specialist did **not** receive an exact copy of the user's words; the supervisor's model worked out what to ask.
3. The specialist called its own tool, then replied with the seat count **and a follow-up question**.
4. The supervisor produced the final reply.

Asked "Hi, how are you?", the supervisor answered **directly** without calling any subagent. Specialists are used only when needed, can run **cheaper models**, and are easy to extend.

### Adding a Second Specialist

Claude was asked to add a **ticket specialist** (tool: book tickets) in the same style, exposed as `handle_ticket_booking`. Asked "How many seats are left? If seats are available, book them", the supervisor first only checked and asked before booking. After adding "always book 2 seats if available, don't ask unnecessarily" to its prompt, it checked and then booked. **The prompt steers the behaviour.**

### Rules of the Pattern

- The booking and ticket specialists are **not connected to each other**; they communicate only **through the supervisor**.
- A subagent does not call another subagent **unless you deliberately give it one as a tool**. Levels can be nested as deep as you like.
- The supervisor can use only **its own tools**, not those belonging to subagents.
- Here the calls are synchronous, so the supervisor **waits**. Dependent steps (check seats, then book) must run in order.
- With 10 or more tools, grouping them under specialists keeps the supervisor manageable.

---

## 🔁 Pattern 2: Handoffs

In a handoff, the user's task is **passed to** a specialist and that specialist answers directly, with no orchestrator in between. It is like calling one customer care number and being transferred.

**LangChain's way is different from other frameworks:** instead of several agents, there is **one agent whose prompt and tools change based on a state variable**. In Mayank's analogy it is the same actor, Hrithik Roshan, and the middleware is the make-up artist. Because the agent's prompt and tools define it, changing them effectively creates a different agent.

```mermaid
flowchart LR
    W["🧾 Warranty collector"] -->|"record_warranty_status"| I["🔍 Issue classifier"]
    I -->|"record_issue_type"| R["🛠️ Resolution specialist"]

    style W fill:#6366f1,color:#fff
    style R fill:#22c55e,color:#fff
```

### Step 1: Extend the State

```python
from typing import Literal
from typing_extensions import NotRequired
from langchain.agents import AgentState

class SupportState(AgentState):
    current_step: NotRequired[str]
    warranty_status: NotRequired[str]
    issue_type: NotRequired[str]
```

`NotRequired` means the key is **optional**: it need not be set at the start, because the first step is assumed and the others are filled in later.

### Step 2: Tools That Update State

```python
from langchain.messages import ToolMessage
from langchain.tools import tool, ToolRuntime
from langgraph.types import Command

@tool
def record_warranty_status(
    status: Literal["in_warranty", "out_of_warranty"], runtime: ToolRuntime
) -> Command:
    """Record the customer's warranty status and move to issue classification."""
    return Command(update={
        "messages": [ToolMessage(content=f"Warranty status recorded: {status}",
                                 tool_call_id=runtime.tool_call_id)],
        "warranty_status": status,
        "current_step": "issue_classifier",
    })

# record_issue_type works the same way and moves on to the resolution specialist.
# escalate_to_human and provide_solution complete the set of four tools.
```

### Step 3: One Prompt and Tool Set per Step

```python
STEP_CONFIG = {
    "warranty_collector": {
        "prompt": WARRANTY_COLLECTOR_PROMPT,      # greet, ask about warranty, record it
        "tools": [record_warranty_status],
        "requires": [],
    },
    "issue_classifier": {
        "prompt": ISSUE_CLASSIFIER_PROMPT,        # ask for the issue, hardware or software
        "tools": [record_issue_type],
        "requires": ["warranty_status"],
    },
    "resolution_specialist": {
        "prompt": RESOLUTION_SPECIALIST_PROMPT,   # solve or escalate
        "tools": [provide_solution, escalate_to_human],
        "requires": ["warranty_status", "issue_type"],
    },
}
```

The prompts are effectively three team members, only one of whom faces the user at a time.

### Step 4: Middleware That "Changes the Clothes"

```python
from langchain.agents.middleware import wrap_model_call
from langchain.messages import SystemMessage

@wrap_model_call
def apply_step_config(request, handler):
    step = request.state.get("current_step", "warranty_collector")   # default: first step
    config = STEP_CONFIG[step]

    for key in config["requires"]:
        if request.state.get(key) is None:
            raise ValueError(f"{key} must be set before reaching {step}")

    prompt = config["prompt"].format(**request.state)
    return handler(request.override(system_message=SystemMessage(prompt),
                                    tools=config["tools"]))
```

The `requires` check enforces order: you can't reach the issue step without a warranty status, just as you can't book tickets without knowing how many.

### Step 5: One Agent With a Checkpointer

```python
from langgraph.checkpoint.memory import InMemorySaver

agent = create_agent(
    model,
    tools=[record_warranty_status, record_issue_type, provide_solution, escalate_to_human],
    state_schema=SupportState,
    middleware=[apply_step_config],
    checkpointer=InMemorySaver(),     # keeps the state across turns
)
```

The checkpointer is what lets a status recorded in one turn be seen by the next step. It stores **state**; the model only receives the tools of the current step, so context stays small.

### Changing the Model per Step

The request can also override the **model**: `request.override(model=...)`. A light model can collect the warranty, a mid-sized one classify the issue and a heavy one resolve it (for example Haiku, Sonnet and Opus). A function can pick the model from the request, using rules, another LLM or a classifier such as Jev.

### Is This Really a Handoff?

A learner argued it is only dynamic prompting and tool selection. Mayank agreed LangChain could implement it better (without team objects like other frameworks have), but held that it **is** a handoff: the step that takes your request is the one that answers it.

**Other frameworks:** AutoGen follows the Swarm idea, where a triage agent transfers the conversation using a special tool call.

**Interview tip:** for customer support use cases, handoff is the design pattern to talk about.

---

## 📚 Pattern 3: Skills

A skill is a **specialised prompt loaded on demand**. It is the simplest pattern, and Mayank does not really see it as multi-agent, though the docs list it there.

### As a Tool

```python
@tool
def load_skill(skill_name: str) -> str:
    """Load a specialized skill prompt. Available skill: refund_policy."""
    print(f"Loading skill: {skill_name}")
    for skill in SKILLS:
        if skill["name"] == skill_name:
            return skill["content"]
    return "Skill not found"
```

**Live experiment:** with the skill's name removed from the description, the model invented a name ("refund and cancellation policy") that did not exist. With the name listed, it got it right. **The description is what the model sees.**

A skill's content can tell the agent which other tools to use and in what order (for example, `process_refund`).

### As Middleware

Editing a tool description for every new skill does not scale. A middleware can instead add each skill's **name and description** to the system prompt, while the full content is loaded only when needed.

```python
from langchain.agents.middleware import AgentMiddleware

SKILLS = [{"name": "refund_policy", "description": "Refund rules",
           "content": "...full instructions...", "allowed": True}]

class SkillMiddleware(AgentMiddleware):
    tools = [load_skill]

    def wrap_model_call(self, request, handler):
        listing = "\n".join(f"- {s['name']}: {s['description']}"
                            for s in SKILLS if s.get("allowed", True))
        blocks = list(request.system_message.content_blocks) if request.system_message else []
        blocks.append({"type": "text", "text":
            f"Available skills:\n{listing}\nUse load_skill when you need details."})
        return handler(request.override(system_message=SystemMessage(content=blocks)))
```

- Names and descriptions are cheap (Mayank estimated 100 skills at about 2,000 tokens); full contents can be very long.
- You can't pick a dish without seeing the menu: the model needs the list to choose a skill.
- An **`allowed` flag** gives you the on/off switch you see under "manage skills" in Claude.
- Skills do add to token usage once loaded.

### Real-World Skills

In Claude's Customize section each skill is a name, a description and well-written instructions. Mayank asked Claude to draft a holiday email and it loaded its manager-email skill first. Use skills for **complex or repeated tasks**, such as a code review.

---

## 🔀 Pattern 4: Router

A **classification step** decides which specialised agents to call, runs them (in parallel if more than one) and **synthesizes one answer**. The classifier is just a function: unlike a supervisor, it cannot answer the user itself.

The docs example is a knowledge router over **GitHub, Notion and Slack**, and it is built with LangGraph.

```mermaid
flowchart TD
    Q["❓ Query"] --> C["🧭 classify_query<br/>(LLM or Jev)"]
    C -.-> G["GitHub agent"]
    C -.-> N["Notion agent"]
    C -.-> S["Slack agent"]
    G --> Y["🧩 synthesize"]
    N --> Y
    S --> Y
    Y --> E["✅ One final answer"]

    style C fill:#f59e0b,color:#fff
    style Y fill:#22c55e,color:#fff
```

### The State Shapes

| Schema | Holds |
|---|---|
| Agent input | The query for one agent |
| Agent output | Source and result |
| Classification | Which source, and what to ask it |
| Router state | Query, classifications, list of results, final answer |

```python
import operator
from typing import Annotated, Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class AgentInput(TypedDict):
    query: str

class Classification(TypedDict):
    source: Literal["github", "notion", "slack"]
    query: str

class RouterState(TypedDict):
    query: str
    classifications: list[Classification]
    results: Annotated[list, operator.add]     # parallel agents append here
    final_answer: str

def route_to_agents(state: RouterState):
    return [Send(c["source"], {"query": c["query"]}) for c in state["classifications"]]

builder = StateGraph(RouterState)
builder.add_node("classify", classify_query)            # structured output from an LLM
builder.add_node("github", query_github, input_schema=AgentInput)
builder.add_node("notion", query_notion, input_schema=AgentInput)
builder.add_node("slack", query_slack, input_schema=AgentInput)
builder.add_node("synthesize", synthesize_results)

builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route_to_agents, ["github", "notion", "slack"])
for name in ["github", "notion", "slack"]:
    builder.add_edge(name, "synthesize")
builder.add_edge("synthesize", END)
router = builder.compile()
```

Each of the three agents has its own tools (such as searching code or issues) and prompt. The graph details will make more sense after the LangGraph classes.

### ❓ An Interview Trap

**Having defined three agents, is it multi-agent?** Not yet. It becomes multi-agent only when a **workflow** combines them.

---

## ⚖️ Telling the Patterns Apart

| | Subagents | Handoffs | Skills | Router |
|---|---|---|---|---|
| Who decides | Supervisor agent | State | The one agent | Classification step |
| Who answers the user | Supervisor | Current specialist | The one agent | Synthesizer or the chosen agent |
| Context | Isolated per subagent | Maintained in state | One window | Separate per routed agent |

Framework implementations differ (CrewAI has crews, AutoGen has teams), but **the concepts stay the same**. Always keep the official documentation as your base.

---

## 🎤 Why This Depth: Be the Anchor of the Interview

Instead of saying "I use Claude", say you also understand how features like skills can be built for a company chatbot. The natural next question is "how?", and now the interview is on ground you know well.

---

## 🏭 The Project: Meridian AI

A **multi-agent procurement audit and document question-answering system**, and the first major project meant for your CV. (CineBot was only for learning.) The demo company is a made-up German manufacturer; Mayank may rename it to a finance company.

### The Problem

Before anything is paid, **four** parties sign off a purchase request: Risk and Compliance, Tax and Treasury, Finance Control, and the CFO.

- It is **slow**: requests wait in inboxes for days.
- The rules are **buried** in long PDFs: payment terms, approval limits, tax rules.
- Human bottlenecks lead to poor output.

### The Two Features

1. **Ask your document:** upload a document and question it in plain English (RAG).
2. **Audit a purchase:** three AI specialists check risk, tax and accounting, then a **CFO step** writes a decision memo.

```mermaid
flowchart LR
    U["👤 User"] --> F["⚛️ React front end"]
    F --> B["⚡ FastAPI on Cloud Run"]
    B --> R["📚 RAG + vector DB"]
    B --> A["👥 Audit agents"]
    A --> C["💼 CFO memo"]
    R --> L["🧠 Gemini"]
    A --> L

    style B fill:#6366f1,color:#fff
    style C fill:#22c55e,color:#fff
```

### The Stack

| Area | Used |
|---|---|
| Front end / back end | React, FastAPI (audit, ask and upload endpoints, health checks, caching, Pydantic schemas) |
| AI | LangChain, Gemini, RAG, agent tools and prompts (including a live Frankfurter exchange-rate API) |
| Google Cloud | Cloud Run (handles scaling), Cloud Storage buckets, vector search, Secret Manager, logging, monitoring, Cloud Trace |
| Delivery | Docker, GitHub Actions CI/CD |

By the end you should be able to run it locally, explain RAG, change the audit agents, test without a cloud account, containerise, deploy, monitor and safely switch it off. Mayank took two to three weeks to build it and rates it about **8 out of 10** in difficulty. It was not running on the cloud that day; he plans to show it next class.

### GCP Setup

- The free trial gives **90 days and $300** of credits.
- A refundable prepayment of about ₹1,000 may be asked. Mayank has not managed to get it refunded himself.
- **Keep auto-pay off.** The project is meant to run within the free tier.
- Use **GCP** for this project; AWS projects will come separately.

---

## 🔑 Key Pointers to Remember

- **Start with a single agent;** go multi-agent for context, team ownership or parallelism.
- **Subagents are agents wrapped as tools,** and results return to the supervisor.
- **A LangChain handoff is one agent** whose prompt, tools (and model) change with state.
- **State plus a checkpointer** carries information between handoff steps.
- **Skills are just instructions,** loaded on demand.
- **A router classifies, fans out and synthesizes.**
- **Several agents become multi-agent only when a workflow connects them.**
- **Weigh latency and token cost** when choosing a pattern.
- **Descriptions matter:** the model chooses tools and skills from them.

---

## 💬 Live Q&A Highlights

*Questions taken during the teaching session, including the doubt breaks.*

| Question | Answer |
|---|---|
| Is handoff enough, without an orchestrator? | No. Handoff doesn't isolate context the way subagents do. |
| What is the difference between agent-to-agent (A2A) and an agent used as a tool? | A2A is communication across frameworks (say LangChain and CrewAI). Within one system, an agent is called as a tool. |
| If the prompt didn't say "delegate booking questions", would it still delegate? | It can. A good description and model help; saying it explicitly raises the chance. |
| Can the main agent pass context to a subagent? | Yes, it passes it in the request. |
| How is the warranty status passed to the next step? | Through the state, persisted by the checkpointer. |
| Does a growing number of tools bloat the checkpointer? | The checkpointer stores state. What matters is what is sent to the LLM, and the middleware sends only the current tools. |
| Can a subagent setup give the specialist's answer straight to the user? | No, it goes through the supervisor. That is the difference from a handoff. |
| What does multi-agent really save? | Mainly context management, and cheaper models for simpler tasks. |
| Which is better for production, LangChain/LangGraph or CrewAI? | Mayank prefers LangChain/LangGraph: lower-level control helps with observability, cost and execution. |
| How can the model be chosen automatically for cost and latency? | Write a function that picks it and override the model in middleware. Test it; no method is always right. |
| Should prompts, config or skills be used? | Descriptions and instructions for simple cases; skills for complex or repeated tasks. |
| Are MCP tools usable in these patterns? | Yes. MCP simply supplies tools. |
| Can we use AWS instead of GCP? | Use GCP for this project. |

---

## ✅ Action Items After This Class

- [ ] 🧰 Run the subagent example and follow the print statements; add a third specialist
- [ ] 🔁 Build the three-step customer support handoff and inspect the state after each turn
- [ ] 🧠 Try a different model for each handoff step
- [ ] 📚 Implement skills as a tool, then as middleware with an `allowed` flag
- [ ] 🔀 Read the router example in the docs
- [ ] ⚖️ Practise explaining subagents vs. handoffs vs. router aloud
- [ ] ☁️ Create a GCP account with auto-pay off
- [ ] 🏭 Read the whole Meridian AI codebase before the next class

---

*📝 Notes compiled from the teaching portion of the 04 October 2026 class transcript, Agentic AI 3.0 Specialization, Krish Naik Academy.*
