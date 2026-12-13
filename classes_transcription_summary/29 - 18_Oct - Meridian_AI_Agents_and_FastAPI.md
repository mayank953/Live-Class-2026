# 🤖 Class 29: Meridian AI's Agent Audit Team, Middleware & FastAPI
### 📋 Agentic AI 3.0 Specialization | Krish Naik Academy

**🎙️ Mentor:** Mayank Aggarwal  
**⏱️ Duration:** ~3 hours | **📅 Session:** Day 29 (18 October 2026)  
**💻 Meridian Repo:** https://github.com/mayank953/meridian-ai-learner  
**🖥️ Meridian Presentation:** https://meridian-ai-course.netlify.app/

---

## 📰 Quick Updates
- 🎉 **One more learner from the batch has landed a job.**
- 🧩 **The project continues:** yesterday covered the RAG backend; today adds the **agents**, the **middleware** around them, and starts the **FastAPI** layer. The plan is to finish Meridian by around next Saturday.
- ☁️ **Keep your GCP account ready.** The cloud part (Docker, then GCP and CI/CD) follows once the app runs locally. Steps will be shared during the week.
- 📦 **A second, more advanced GCP project** is coming. It will move faster and cover mainly the new parts. Later projects are planned on LangChain, LangGraph and an in-depth RAG.
- 🎓 Free access to Mayank's Claude course and *AI for Leaders* was shared with the class, with a request to leave ratings and feedback.
- 🗓️ **No class on 7–8 November** (Diwali weekend).

---
## Resources for the class
- The Meridian presentation and repository (links above)
- LangChain documentation: quickstart, built-in middleware, structured output and multi-agent
- Frankfurter, the free exchange-rate API used by the FX tool
- The video on Claude Code on Mayank's YouTube channel (it covers token optimisation)

---

## 🧭 Where We Are: From Retrieval to Agents

The RAG backend is built. Today's question is **where the agent fits** in the complete system. In the front end the class had already seen agents running an audit. The point is not to add an agent for its own sake, but to understand where one sits and whether the solution actually needs it.

The working method stays the same as last class: **copy one file at a time, test it on its own, then join the pieces.** The payoff is practical: when something fails, you know which file to open. A problem with an LLM call, for instance, leads straight to `rag/llm.py`, because every model call goes through it.

```mermaid
flowchart LR
    A["✅ RAG backend<br/>(last class)"] --> B["🔧 Tools"]
    B --> C["📝 Prompts"]
    C --> D["🛡️ Middleware"]
    D --> E["👥 Audit team<br/>3 specialists + CFO memo"]
    E --> F["🌐 FastAPI<br/>(started today)"]

    style E fill:#6366f1,color:#fff
    style F fill:#f59e0b,color:#fff
```

---

## 🔁 A Quick LangChain Refresher

LangChain is used in Meridian, though another framework could have been used.

| Component | What it is |
|---|---|
| **Models** | A chat model behind one interface (our `get_llm`) |
| **Messages and prompts** | What we send to the model |
| **Runnables / pipe** | Anything with `invoke`, joined with `\|` |
| **Vector stores** | Covered in depth last class |
| **Tools** | The actions an agent can take |
| **Agent** | A model that loops over tools |
| **Middleware** | Rules that wrap the loop |

Meridian deliberately mixes newer and older styles, because real company code is not always written in the latest version.

### Three Terms Worth Knowing

These were given as simplified definitions:

- **Harness engineering:** everything you build around the LLM to harness its power.
- **Loop engineering:** letting the agent run in a loop to solve a problem.
- **Forward Deployed Engineer (FDE):** someone who understands a system in this depth, adds the business side, and integrates AI at a client's organisation.

### The LangChain Family

| Package / product | Role |
|---|---|
| `langgraph` | The base layer |
| `langchain` | Agents, built on top of LangGraph |
| `langchain-core` | The core building blocks |
| `langchain-classic` | Older chains and retrievers |
| `langchain-google-genai`, Chroma, Vertex AI and community packages | Integrations |
| **LangSmith** | The platform. Mentioned, but not used in the code |

---

## ⛓️ Chain vs. 🤖 Agent

The RAG chain has a **fixed path**: take a question, search, build the prompt, call the LLM, answer. An agent is more like a **digital human** that decides what to do on the go.

> 💡 **A chain fixes the path. An agent chooses it.**

An agent can repeat steps until it gets the answer, and everything it can use is a tool. When RAG is one of those tools, it is called **Agentic RAG**. The questions do not have to be about the documents; a simple "hi" is also fine.

```mermaid
sequenceDiagram
    participant H as 🧑 Human
    participant M as 🧠 Model
    participant C as 🐍 Our code
    H->>M: Who must approve this purchase?
    M->>C: Tool call (name + arguments)
    C->>C: Run the tool
    C->>M: Tool result
    M->>H: Final answer
```

The model **does not run anything**. A tool call is just data: it asks, and our code runs the tool.

### One Tool and an Agent

> 📝 The code blocks in these notes are **reconstructed from the narration**. Names, placeholders and some details are as best heard or filled in for readability, so treat the repo as the reference.

```python
# try_agent.py
from langchain.agents import create_agent
from langchain_core.tools import tool

from rag.llm import get_llm, extract_text


@tool
def approval_needed(amount_eur: float) -> str:
    """Say who must approve a purchase of this amount in euros."""
    if amount_eur > 250_000:
        return "Department Head"
    return "CFO and Management Board"


agent = create_agent(
    model=get_llm(),                 # the brain
    tools=[approval_needed],
    system_prompt="...",             # the role the agent plays
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "Who must approve a purchase of ...?"}]}
)

for message in result["messages"]:
    calls = getattr(message, "tool_calls", None)
    print(message.type[:6], calls or extract_text(message.content))
```

```bash
uv run python try_agent.py
```

> 📝 **Check the approval rule in the repo.** The branches above follow the narration (above 250K returns *Department Head*), and the demo answered *Department Head* for an amount heard as 480K. An approval rule would normally send larger amounts higher up.

The message trail has **four messages**: **Human → AI (tool call) → Tool → AI (answer)**. The loop turned once. The fact came from our function, not from the model's memory, and the model wrote the final sentence from that result.

Two small Python points from the code:

- `message.type[:6]` is **slicing**; it just shortens long type names.
- `getattr(message, "tool_calls", None)` safely returns `None` for messages that have no tool calls.

---

## 👥 The Plan: A Team of Specialists

Just as a company has people who are each good at one job, Meridian uses several narrow agents instead of one agent that does everything.

```mermaid
flowchart LR
    R["🧾 Purchase request"] --> A["🛂 Risk & Compliance"]
    A --> B["💱 Tax & Treasury"]
    B --> C["📊 Financial Control"]
    C --> D["📝 CFO memo"]

    style D fill:#22c55e,color:#fff
```

| Design choice | Why |
|---|---|
| **One role and one prompt per specialist** | Each is good at a narrow job |
| **Two tools or fewer each** | The model is much less likely to pick the wrong tool |
| **Easy to test** | Each specialist can be run and judged on its own |
| **Clear failures** | You know which specialist to open, instead of debugging one agent with 10+ tools |

Ordinary Python runs the three **one after another, in a fixed order**. In total there are **five tools**.

---

## 🔧 The Tools — `agents/tools.py`

Creating the **right tools** matters, because the agent cannot do a task without them. The project is by now organised as packages (`rag`, `agents`, each with their modules and a shared Meridian logger). Building this modular structure gradually is a very underrated skill, especially if a tool like Claude has always done it for you.

### What You Write vs. What the Model Sees

```python
@tool
def validate_fx_rate(base: str, quote: str, rate_used: float) -> str:
    """Check if the FX rate used matches the current market rate within a 5% variance threshold."""
    ...
```

| You write | The model sees |
|---|---|
| Function name | ✅ Name |
| Docstring | ✅ Description |
| Typed arguments | ✅ Arguments |
| The code inside | ❌ Never |

**The docstring is part of the prompt.** Write it for the model; it is what lets the agent select the right tool.

### Helper: One Door to the Model

All Gemini calls inside the tools go through one helper, `ask_llm`, which uses the same `get_llm` as RAG. **An LLM error becomes text, never a crash.**

```python
from rag.llm import get_llm, extract_text


def ask_llm(prompt: str) -> str:
    """Invoke the configured LLM and return the text content."""
    try:
        return extract_text(get_llm().invoke(prompt).content)
    except Exception as exc:
        return f"LLM_ERROR: {exc}"
```

### The Five Tools

| Tool | What it does | Source of the answer |
|---|---|---|
| `check_sanctions_list` | Screens a vendor name against sanctions concerns (e.g. a link to a country where business is not allowed) | Gemini's own knowledge |
| `get_vendor_credit_score` | Returns a credit score for the vendor | Gemini's own knowledge |
| `calculate_cross_border_tax` | Works out tax for a route from origin to destination | Gemini's own knowledge |
| `categorize_expense` | Puts the expense in a category, in a fixed format with a safe fallback | Gemini's own knowledge |
| `validate_fx_rate` | Compares the rate used with the live market rate | **Real API** (Frankfurter) |

In the sanctions tool the result is **red alert** or **cleared**, and if the call fails, the safe fallback is a **warning for manual review**.

Mayank mentioned that from his time at Goldman, North Korea was one example of a country where business was not allowed.

### Strict JSON, Parsed With Care

The tax tool asks the model for **strict JSON** and then handles the reply by hand:

```python
import json


@tool
def calculate_cross_border_tax(origin: str, destination: str, amount: float) -> str:
    """Calculate cross-border tax for a purchase on the given route."""
    result = ask_llm(
        f"... tax on {amount} from {origin} to {destination}. Reply with strict JSON only ..."
    )

    if result.startswith("LLM_ERROR"):
        return f"Tax lookup failed, manual review needed ({result})"

    try:
        cleaned = result.replace("```json", "").replace("```", "").strip()
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        return "Tax lookup returned unreadable data, manual review needed"

    # fill in defaults for missing fields, then format the final answer
    return format_tax_report(data, origin, destination)
```

The sequence is **ask → clean → parse → set defaults → fall back**. Pydantic structured output would also do this, but the manual version is shown because you will meet this kind of code in real life.

### The FX Tool: Real Data First

**Frankfurter** is an open-source exchange-rate API that returns live conversion rates for a chosen base and target currency. (It also has an MCP server.) This matters because approval decisions in the project depend on amounts.

```python
import requests


@tool
def validate_fx_rate(base: str, quote: str, rate_used: float) -> str:
    """Check if the FX rate used matches the current market rate within a 5% variance threshold."""
    live_rate = None
    try:
        response = requests.get(frankfurter_url(base, quote), timeout=10)  # give up after 10s
        if response.status_code == 200:
            live_rate = response.json()["rates"][quote]
    except requests.RequestException:
        pass

    if live_rate is None:
        return estimate_with_llm(base, quote, rate_used)  # LLM fallback

    # part 2: the 5% rule is plain Python, not an LLM call
    variance = abs(rate_used - live_rate) / live_rate * 100
    status = "FX ALERT" if variance > 5 else "FX SUCCESS"
    return f"{status}: rate used {rate_used} vs live {live_rate}, variance {variance:.2f}%"
```

> 💡 **If something is a fixed rule, do not send it to an LLM.** Many people would now ask a model whether a number is even or odd; plain code is the right approach.

### Testing a Tool on Its Own

```python
# try_tools.py
from agents.tools import validate_fx_rate

print(validate_fx_rate.name)
print(validate_fx_rate.description)
print(validate_fx_rate.args)

print(validate_fx_rate.invoke({"base": "EUR", "quote": "JPY", "rate_used": 179.6}))
print(validate_fx_rate.invoke({"base": "EUR", "quote": "JPY", "rate_used": 190.0}))
```

```bash
uv run python try_tools.py
```

With a live rate of **177.82 JPY per euro** in class:

| Rate used | Variance | Result |
|---|---|---|
| 179.6 | about 1% | ✅ FX success |
| 190 | about 7% | 🚨 FX alert (above 5%) |

The currency pair was first hard-coded to JPY. Making the base and quote currencies inputs means **it works for any currency**; EUR to INR gave a live rate of about 106.86.

### Giving the FX Tool to the Agent

Adding `validate_fx_rate` to the tool list in `try_agent.py` lets the agent fetch live rates itself. Asked how much 1 euro is in INR, the agent's **first answer appeared to come from memory** (about 90). After being told explicitly to use the FX tool, it reported a live rate of about 106 and flagged a **15.78% variance** against 90.

Two lessons: **instructions play a role** in whether a tool gets used, and the tool returns a full variance report, not only a conversion.

### 🧠 What "From Gemini Memory" Means

A model knows only what it was trained on, which may be months old. Asking Gemini for the EUR–INR rate **without internet** gives an outdated figure.

The same applies to `check_sanctions_list`: the prompt tells Gemini it is a compliance screening system, but **no list, database or search is connected**, so the answer comes from the model's knowledge. Ideally you would add a search tool (Tavily, Serper or Google) or connect a real company database. Mayank had tried a database and rolled it back to keep the project easy to follow.

> ⚠️ **Know which tools you can trust.** Only the FX tool uses real data. Expanding the others with real sources is a good exercise.

You could also connect tools through **MCP** (to an agent, MCP is a collection of ready-made tools), but this was left out to avoid extra complexity.

### A Note on Using AI Coding Tools

Mayank added a retry to the FX tool by selecting the code and asking Claude Code. This works well **because he knew exactly where the change belonged**.

- Without understanding the code you gain no skill, struggle in interviews, and can only say "fix this" when it breaks, spending more tokens.
- If you do not tell the tool precisely what you want, it drifts and produces poor patterns.
- Understand code line by line for a couple of projects first; then you can guide the AI well.

> 📝 **Side tour:** Mayank also showed the **Claude Team plan**: an organisation where an admin controls which plugins, skills and marketplaces are allowed and sees adoption analytics. Usage limits seemed the same, and it is not cheaper; he considers the $20 plan the best value for an individual.

---

## 📝 The Prompts — `agents/prompts.py`

Keeping all agent prompts in **one separate file** makes them easier to maintain, change and debug. You can go further and make a `prompts` folder with one file per prompt.

### The Four-Part Recipe

```mermaid
flowchart LR
    A["🎭 Role"] --> B["📋 Responsibilities"]
    B --> C["⚖️ Decision framework"]
    C --> D["🧾 Output format"]
```

For example, the risk agent is told it is a **Senior Risk & Compliance Officer at Aldermore**, a manufacturer, responsible for checking every vendor against global sanctions and looking at its credit score. Write a prompt as carefully as you would brief your own intern: the better the understanding it gives, the better the model works.

### Why the Output Needs Structure

LLM output is **fuzzy**. "Yes, I approve this" and "this is approved" mean the same thing to a person, but code cannot check them reliably. Asking for **fixed values** lets you apply real logic on top.

| Fixed keyword in a report | Effect on the decision |
|---|---|
| Every report says **approved / success** (or cleared) | ✅ Approved |
| Any report contains **FX alert** | ⏸️ Hold for Treasury audit |
| Any report contains **red alert** | ❌ Rejected |

**Keywords are a contract.** If you rename one, rename it everywhere.

### Homework: Move to Pydantic

The prompts describe the output format in text. Mayank did this **by choice**, and asked learners to replace it with **Pydantic models** passed as the agent's `response_format`. LangChain accepts a Pydantic model, a dataclass, a TypedDict or a JSON schema. A Pydantic model still reaches the model as instructions, but adds validation on top.

```python
from typing import Literal

from pydantic import BaseModel


class RiskReport(BaseModel):
    status: Literal["CLEARED", "RED ALERT"]
    credit_score: int
    notes: str


agent = create_agent(
    model=get_llm(),
    tools=[check_sanctions_list, get_vendor_credit_score],
    system_prompt=RISK_PROMPT,       # without the output-format text
    response_format=RiskReport,
)
```

In class, Claude was asked to pull Pydantic models out of the prompts' output formats as a demonstration.

---

## 🛡️ Middleware — Rules Around the Loop

Middleware is one of the most important ideas in agents. Many codebases build complex custom code for things that middleware does **ten times more easily**, simply because the authors do not know it exists. LangChain ships several pre-built middlewares (now listed under the Deep Agents docs), and you can write your own. Read the **official documentation**.

### Which Layer Protects Whom?

| Middleware | What it does | Protects |
|---|---|---|
| **PII redaction / masking** | Hides emails and card numbers before the model sees them | 🧑 The customer |
| **Model call limit** | At most **8 model calls** in one run, then ends gracefully | 💰 Your bill |
| **Tool call limit** | Caps how many times tools are called | 💰 Your bill |
| **Model retry and tool retry** | Retries transient failures | 📋 The audit |
| **Tool call log** (custom) | Leaves a log line for every tool call | 🔍 Us, when debugging |

```mermaid
flowchart LR
    I["📨 Request"] --> P["🔒 PII redaction"]
    P --> L["🔢 Model call limit"]
    L --> R["🔁 Model retry"]
    R --> M["🧠 Gemini"]
    M --> TL["🔢 Tool call limit"]
    TL --> TR["🔁 Tool retry"]
    TR --> LOG["📝 Tool log"]
    LOG --> T["🔧 Tool"]
```

### Why PII Matters

**PII** is personally identifiable information: passport number, mobile number, email address, social security number, card number and anything else that points to a real person. Mayank's concern was that data sent to a model **may be used for training** and could leak out later. Leaks can be expensive and are regulated in many countries. He mentioned a current client project that requires this handling along with HIPAA compliance.

### Redact vs. Mask

- **Redact** when you do not need the information at all.
- **Mask** when some of it is still useful, e.g. keeping the email domain to learn whether customers use Gmail, Yahoo or Outlook.

### The Middleware Stack

One function builds the stack, and all three specialists share it instead of configuring each separately.

```python
import time

from langchain.agents.middleware import (
    PIIMiddleware,
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware,
    ModelRetryMiddleware,
    ToolRetryMiddleware,
    wrap_tool_call,
)


@wrap_tool_call
def log_tool_calls(request, handler):
    name = request.tool_call["name"]
    start = time.perf_counter()              # start the clock
    try:
        result = handler(request)            # run the tool
    except Exception as exc:
        logger.error("Tool %s failed: %s", name, exc)
        raise                                # let the retry layer act
    logger.info("Tool %s ok in %.2fs: %s", name,
                time.perf_counter() - start, str(result.content)[:100])
    return result


def build_agent_middleware():
    return [
        PIIMiddleware("email", strategy="redact", apply_to_input=True),
        PIIMiddleware("credit_card", strategy="mask", apply_to_input=True),
        ModelCallLimitMiddleware(run_limit=settings.model_call_limit, exit_behavior="end"),  # 8
        ToolCallLimitMiddleware(run_limit=settings.tool_call_limit),
        ModelRetryMiddleware(),
        ToolRetryMiddleware(),
        log_tool_calls,
    ]
```

The limits come from **settings**, fed by `.env`, so they are easy to change. Following how a value flows from `.env` down to the middleware is part of understanding a production-level project.

### Seeing It Work

`try_middleware.py` runs two experiments:

```python
# 1. Redaction
guarded = create_agent(
    model=get_llm(),
    tools=[],
    middleware=[PIIMiddleware("email", strategy="redact", apply_to_input=True)],
)
guarded.invoke({"messages": [{"role": "user", "content":
    "Please contact someone@example.com about the order. "
    "Reply with only the email address that appears in the message."}]})

# 2. A limit of one model call
limited = create_agent(
    model=get_llm(),
    tools=[approval_needed],
    middleware=[ModelCallLimitMiddleware(run_limit=1, exit_behavior="end")],
)
limited.invoke({"messages": [{"role": "user", "content":
    "Who must approve a purchase of this amount?"}]})
```

```bash
uv run python try_middleware.py
```

- **Redaction:** the model only ever received the redacted text, so it could not repeat the real address.
- **Limit of one:** the model asked for the approval tool, but hit the limit before it could answer (**run limit 1/1 exceeded**). This is what stops an agent from looping forever.

Logs are written to the backend's logs folder, and could be sent to a third-party tool.

> 🎤 **Interview tip:** most candidates do not use or mention middleware, especially custom middleware. Mention it specifically. Giving interviews is a skill in itself.

---

## 🏗️ Building the Audit Team

All the building blocks now exist: **LLM, tools, prompts and middleware**.

```python
def create_specialized_agent(llm, tools, system_prompt):
    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
        middleware=build_agent_middleware(),   # shared by every specialist
    )


class ProcurementSupervisor:
    def __init__(self):
        self.llm = get_llm()
        self.risk_agent = create_specialized_agent(
            self.llm, [check_sanctions_list, get_vendor_credit_score], RISK_PROMPT)
        self.tax_agent = create_specialized_agent(self.llm, TAX_TOOLS, TAX_PROMPT)
        self.control_agent = create_specialized_agent(self.llm, CONTROL_TOOLS, CONTROL_PROMPT)

    def _invoke_agent(self, agent, request: str) -> str:
        result = agent.invoke({"messages": [{"role": "user", "content": request}]})
        return extract_text(result["messages"][-1].content)

    def run_audit(self, request: str) -> str:
        # phase 1: the three specialists, in sequence
        risk = self._invoke_agent(self.risk_agent, request)
        tax = self._invoke_agent(self.tax_agent, request)
        control = self._invoke_agent(self.control_agent, request)

        # phase 2: one final LLM call writes the CFO memo
        prompt = SYNTHESIS_PROMPT.format(risk=risk, tax=tax, control=control)
        return extract_text(self.llm.invoke(prompt).content)
```

`TAX_TOOLS` and `CONTROL_TOOLS` stand for the remaining tools; check the repo for which specialist holds which.

Why this structure helps:

- **One function creates every agent**, so a change to middleware or invocation is made once. Middleware could even be made a parameter.
- The **leading underscore** in `_invoke_agent` marks it as internal. This is basic OOP; revise it if it is unfamiliar.
- **Every specialist receives the same request** and does its own part of the analysis.

### Sequential on Purpose

| | Sequential (used here) | Parallel |
|---|---|---|
| Code | Simple | Needs async or similar |
| Logs | Readable | Interleaved |
| Time | Slower | Faster |

LangChain also documents several other multi-agent patterns. As an extension, try creating a weather agent, or giving an agent a CFO-memo **skill**.

This team is built with **LangChain, not LangGraph**. Read the synthesis prompt in full; skipping the prompts means missing part of how the system behaves.

---

## 🧪 Lab: Run the Audit Team

Do this one yourself; it was deliberately not run in class.

1. Look at each purchase request (for example, **20 spare servo motors for EUR 38,000** with a quoted exchange rate) and **predict** the outcome.
2. Create the script that instantiates `ProcurementSupervisor` and passes it each request.
3. Run the three cases: **approved**, **hold** and **rejected**.

```python
# try_audit.py
supervisor = ProcurementSupervisor()

for request in [APPROVED_REQUEST, HOLD_REQUEST, REJECTED_REQUEST]:
    print(supervisor.run_audit(request))
```

```bash
uv run python try_audit.py
```

4. Compare the specialists' reports and the memo with your prediction, and **read the logs** to see what each step did. Try other currencies too. The vendor and order data are invented test data.
5. Commit the audit team.

---

## 🌐 Part 2: Serving It — FastAPI

So far the building blocks only run as Python. To be usable they need an **API**. AI is **not the whole project**: it becomes one part of an application with a front end, a back end and infrastructure. This is where many people stop, especially those who have only ever prompted an AI.

The order of work: **run locally → Dockerize → deploy to GCP → CI/CD**. You can create agents directly in cloud consoles (GCP's **Agent Engine** and agent platform), but that alone does not give a production-grade application.

### Why an API?

A browser cannot call `run_audit()` or `ask_question()`. It can only send an HTTP message.

```mermaid
flowchart LR
    B["🖥️ Browser<br/>React screen"] -->|"HTTP request"| API["🚪 FastAPI<br/>one route per job"]
    API --> PY["🐍 Our Python<br/>RAG + agents"]
    PY --> API
    API -->|"JSON reply"| B

    style API fill:#f59e0b,color:#fff
```

The API is the **front desk**: it takes a request, calls the right function and returns the answer.

### One Request, One Reply

| Request | What it shows |
|---|---|
| `GET /hello` | An **endpoint** replying `hello` with status 200. Applications usually have a **health check** like this |
| `GET /hello/Asha?shout=true` | A **path parameter** (`Asha`) and a **query parameter** (`shout`) |
| `POST /orders` with a JSON body | Creating an order (`Content-Type: application/json`) |
| `POST` with a missing field | An error comes back |
| `POST` with quantity `-5` | Validation error: input should be greater than 0 |
| `POST` with a forbidden item | Our **own refusal**, a bad request: this item cannot be ordered |

`GET` normally sends data in the path and query; `POST` sends a JSON body.

### The Technology Behind the Server

| Piece | Role |
|---|---|
| **FastAPI** | The web framework: turns Python functions into routes, checks input, writes documentation |
| **Uvicorn** | The server process: listens on a port, speaks HTTP, hands each request to the app. A FastMCP HTTP server uses it too |
| **Starlette** | The small toolkit under FastAPI: routing, middleware, static files, test client |
| **Pydantic** | Checks data against a class with typed fields |
| **Python type hints** | Annotations such as `name: str` that FastAPI and Pydantic read |
| **OpenAPI** | A standard JSON description of an API: routes, inputs, outputs |
| **Swagger UI** | The documentation page FastAPI creates |
| **curl** | A command for making HTTP requests |

Knowing and naming these pieces, on your CV or in an interview, shows you did not just ask an AI for code.

### Who Does What When a Request Arrives

```mermaid
flowchart LR
    R["📨 Request"] --> U["Uvicorn<br/>speaks HTTP"]
    U --> S["Starlette<br/>finds the route"]
    S --> F["FastAPI<br/>reads type hints"]
    F --> P["Pydantic<br/>checks data"]
    P --> Fn["🐍 Our function"]

    style Fn fill:#22c55e,color:#fff
```

Five layers, and we write only the last one. The framework takes care of the rest.

### A First FastAPI App

```python
# try_hello.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="FastAPI Hello")


class OrderRequest(BaseModel):
    item: str
    quantity: int = Field(gt=0)


class OrderResponse(BaseModel):
    message: str


@app.get("/hello")
def hello():
    return {"message": "hello"}


@app.get("/hello/{name}")
def hello_name(name: str, shout: bool = False):
    message = f"Hello, {name}"
    return {"message": message.upper() if shout else message}


@app.post("/orders", response_model=OrderResponse)
def create_order(order: OrderRequest):
    if order.item == "forbidden":
        raise HTTPException(status_code=400, detail="This item cannot be ordered")
    return OrderResponse(message=f"Order created: {order.quantity} x {order.item}")
```

`HTTPException` turns an error into an HTTP reply.

### Running and Trying It

```bash
uv run uvicorn try_hello:app --app-dir backend --port 8001
```

`uv run` makes sure Uvicorn runs inside the project's environment with its libraries.

```bash
curl http://127.0.0.1:8001/hello/Mayank
```

- Opening the root URL returns **Not Found**, because no route is defined for it.
- `/docs` gives the **Swagger page**, created automatically. You can execute requests there and see the request and response models.
- `/redoc` is an alternative documentation view.
- In the browser's **Developer Tools → Network** tab you can watch the real call reach the server.
- **curl** is used a lot in testing.
- Stop the terminal process and the page stops working, because the server is gone.

To connect the real project, the routes import and call the RAG and agent functions built earlier.

### What the Rest of This Module Covers

Request shapes and routes, then the server, logging, tests, the screen, and finally **running everything locally**. These continue in the next class.

---

## 🗺️ What's Next

```mermaid
flowchart LR
    A["✅ Agents, middleware,<br/>audit team, FastAPI basics"] --> B["🔜 API, logging, tests,<br/>front end, run locally"]
    B --> C["🐳 Dockerize"]
    C --> D["☁️ GCP + CI/CD<br/>(GitHub Actions)"]

    style B fill:#f59e0b,color:#fff
    style D fill:#22c55e,color:#fff
```

The repo already contains the **Dockerfile** and the **CI/CD pipeline** that creates the GCP artifacts. Both will be explained in detail: what runs locally in Docker is what will run on GCP.

---

## 🔑 Key Pointers to Remember

- **A chain fixes the path; an agent chooses it.**
- **A tool call is data.** The model asks, our code runs the tool.
- **The model sees only a tool's name, description and arguments**, so the docstring is part of the prompt.
- **Narrow specialists with few tools** are easier to test and debug than one agent with many.
- **Handle errors inside tools:** return text and a safe fallback rather than crashing.
- **Use plain code for fixed rules** such as the 5% FX check.
- **Know which answers are real data** and which come from the model's memory.
- **Prompt recipe:** role, responsibilities, decision framework, output format.
- **Structured output lets code make decisions.** Keywords are a contract.
- **Middleware protects the customer, your bill, the audit and your debugging.**
- **A browser cannot call a Python function;** an API route sits in between.
- **Test module by module**, so you know which file to open when something fails.

---

## 💬 Live Q&A Highlights

| Question | Answer |
|---|---|
| Could we just retrieve the chunks from the vector store to answer who must approve a purchase? | Yes, RAG will be used for that. The simple tool was only to show how an agent works. |
| When should we use RAG instead of training a model? | Prefer RAG wherever you can; fine-tuning takes much more time and money. |
| Is uploading a document to Claude the same as RAG? | In Projects it is. In a normal chat it can vary; a small document may simply be sent whole. |
| Which performs better here, RAG or a tool? | The documents call for RAG; a simple tool cannot replace it. |
| Does this project include CI/CD and Kubernetes? | CI/CD yes, with GitHub Actions and Docker. No Kubernetes; Agent Engine scales automatically. |
| How would you handle thousands of documents? | By designing a better RAG store. This will be covered in the separate RAG project. |
| Why not use skills instead of a prompt file? | They are different. A prompt defines the agent's role; a skill is for doing a particular task. Agents can be given skills too. |
| Can part of a prompt live in code and the detail in a file? | Yes, but you must combine them yourself. The agent will not do it for you. |
| How do we make sure every agent gets the middleware? | Pass it when the agent is defined; here, one function does that for all of them. |
| Do the specialists run in sequence or parallel? | In sequence, on purpose. |
| All three agents get the same request. How does each know what to do? | Each analyses it according to its own prompt and tools, and reports its part. |
| Could the output format use structured output instead of the prompt? | Yes, and it is ideally the better way. |
| What kind of risk checks does the risk agent do? | Sanctions screening and vendor credit score. A search tool would let it use real data. |
| How can ingestion read from SharePoint, Azure Blob or S3? | Use the service's SDK or connector (e.g. Boto3 for S3, the Azure Storage SDK for Blob) with proper authentication, then download at start-up or expose it as a tool. A SharePoint loader also exists. MCP is possible if the company allows its authentication. |
| For production, should we use LangChain directly or keep our own structure? | Use LangSmith initially and keep a proper project structure. |
| Will Swagger document how the agents use Frankfurter? | No. Swagger documents only your own API routes; document the rest separately. |
| Do FastAPI and LangChain run as two separate servers that talk to each other? | No. There is no LangChain server here; an agent starts when a request arrives. Nothing runs round the clock. |
| Are we using FastAPI instead of MCP? | They are different things. FastAPI serves our own application; MCP is for giving others' agents access to tools. |
| How much changes if we use OpenAI or Claude instead of Gemini? | Very little: change `get_llm`, for example to return `ChatOpenAI` or `ChatAnthropic`, typed as the parent `BaseChatModel`. A `provider` argument is another option. |
| Can we deploy without Docker? | It is possible, but Docker is the better approach. |

---

## ✅ Action Items After Class 29

- [ ] 🤖 Run `try_agent.py` and trace the Human → AI → Tool → AI trail
- [ ] 🔧 Test each tool on its own; try `validate_fx_rate` with other currencies
- [ ] 🔍 Add a real data source (e.g. a search tool) to the sanctions or credit check
- [ ] 📝 Read all the prompts, then replace the text output formats with **Pydantic** `response_format` models
- [ ] 🛡️ Read the built-in and custom middleware docs, and run `try_middleware.py`
- [ ] 🧪 Do the audit lab: predict, run the approved, hold and rejected cases, and read the logs
- [ ] 🌐 Run `try_hello.py`, try the requests from `/docs` and with curl, and revise API basics
- [ ] ☁️ Keep your **GCP account** ready
- [ ] 📖 Revise before the next class

---

*📝 Notes compiled from the Class 29 transcript (teaching portion, up to about the 3:08 mark of the recording), "Meridian AI's Agent Audit Team, Middleware & FastAPI," Agentic AI 3.0 Specialization, Krish Naik Academy.*
