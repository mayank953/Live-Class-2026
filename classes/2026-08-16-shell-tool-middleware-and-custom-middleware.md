# Class 14 · Sun 16 Aug 2026 · Shell Tool Middleware and Custom Middleware Hooks

> Finishes the built-in middleware list with the shell tool, then teaches how to write your own middleware with hooks, decorators, classes and execution order.

**Module:** [LangChain](../modules/03-langchain) · **Transcript:** [2026-08-16.vtt](../transcripts/2026-08-16.vtt) · **Recording:** 5 h 17 min · **Full notes:** [2026-08-16-langchain-shell-tools-custom-middleware.md](../notes/2026-08-16-langchain-shell-tools-custom-middleware.md) · **Earlier recap:** [2026-08-16-shell-tools-custom-middleware.md](../notes/recaps/2026-08-16-shell-tools-custom-middleware.md)

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Custom Middleware | [Colab](https://colab.research.google.com/drive/1CpnGhWhGG4r8NCIoh0WEmcPEVb6KJ2TH) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-16-custom-middleware.ipynb) · [view on GitHub](../colab/2026-08-16-custom-middleware.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-08-16-custom-middleware.ipynb) |
| Code folder | `modules/03-langchain/2026-08-16-custom-middleware/` | [open](../modules/03-langchain/2026-08-16-custom-middleware) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Notebook | Middleware notebook (pre-built middleware) (`Middleware.ipynb`) | [open](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) |
| Notebook | Assignment 2: Agents and Prebuilt Middleware (`Assignment_2_Agents_and_Prebuilt_Middleware.ipynb`) | [open](../modules/03-langchain/2026-08-01-agents-memory-middleware/Assignment%20&%20Questions/Assignment_2_Agents_and_Prebuilt_Middleware.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-01-agents-memory-middleware/Assignment%20%26%20Questions/Assignment_2_Agents_and_Prebuilt_Middleware.ipynb) |
| Code | agent.ipynb (shell agent cell) (`agent.ipynb`) | [open](../modules/03-langchain/2026-08-16-custom-middleware/agent.ipynb) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-16-custom-middleware/agent.ipynb) |
| Diagram | Request, model call, tool call flow diagram (`Agent-Middleware-Architecture.png`) | [open](../modules/03-langchain/2026-08-08-middleware/Agent-Middleware-Architecture.png) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-08-middleware/Agent-Middleware-Architecture.png) |
| Code | PII middleware source / extended model response example (`PII_middleware.py`) | [open](../modules/03-langchain/2026-08-16-custom-middleware/PII_middleware.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/03-langchain/2026-08-16-custom-middleware/PII_middleware.py) |
| Transcript | `2026-08-16.vtt` | [open](../transcripts/2026-08-16.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-08-16.vtt) |
| Notes | `2026-08-16-langchain-shell-tools-custom-middleware.md` | [open](../notes/2026-08-16-langchain-shell-tools-custom-middleware.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-08-16-langchain-shell-tools-custom-middleware.md) |

## What was taught

The class opened with a short recap of the built-in middleware and then covered the last one, ShellToolMiddleware. The instructor built a CineBot shell agent in Colab and had it create folders, write files and scripts, and run them, to show how Claude Code style tools work. After a break he explained why custom middleware is needed, the six hooks (before_agent, before_model, wrap_model_call, after_model, wrap_tool_call, after_agent), and agent state and runtime. He then built live examples: a logging before_model hook, a before_agent/after_agent pair, dynamic model selection with wrap_model_call, and a class-based call counter. He closed with execution order across several middleware (before and wrap in declared order, after in reverse), best practices, and about two hours of student questions.

## Main ideas

- Coding agents like Claude Code, Codex and Copilot work because they can run shell commands on the machine where the agent runs. The model only decides which command to run.
- ShellToolMiddleware gives a LangChain agent a shell session. LangChain files it under middleware, but it can be treated as a simple tool.
- HostExecutionPolicy gives full access to the machine, so use it only in trusted places like Colab. A Docker or Codex sandbox policy keeps commands away from the host.
- Built-in middleware is generic. Business rules need custom middleware, and each custom middleware must say where in the agent flow it runs. That place is called a hook.
- LangChain has six hooks: before_agent and after_agent run once per call, and before_model, wrap_model_call, after_model and wrap_tool_call can run on every pass of the agent loop. There is no before_tool or after_tool hook; wrap_tool_call covers it.
- before_model gives you the state and runtime. wrap_model_call gives you the full request (model, messages, tools, system message, response format) so you can change what is sent, for example to switch models.
- Middleware can be written as a decorator for one simple hook, or as a class that inherits AgentMiddleware when it needs several hooks, internal state, config, or async versions.
- With several middleware, before and wrap hooks run in the order you list them, and after hooks run in reverse (first in, last out). The exception is wrap_tool_call, which keeps the declared order.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:17:42](../transcripts/2026-08-16.vtt#L444) | Why coding agents need a terminal | Explains that Cursor, Claude Code and Copilot create files only because they can run shell commands, then reads the Shell Tool Middleware docs and its config options. |
| [00:41:35](../transcripts/2026-08-16.vtt#L1236) | Building the CineBot shell agent | Finds the Colab root with os.getcwd (/content), imports ShellToolMiddleware and HostExecutionPolicy, and creates cinebot_shell_agent with no tools and workspace_root set to a CineBot folder. |
| [00:46:17](../transcripts/2026-08-16.vtt#L1436) | First shell demos | Asks the agent to make a reports folder and to research the NBA and save it to nba_research.txt; the file appears in the Colab workspace. |
| [00:58:46](../transcripts/2026-08-16.vtt#L1972) | ChatGPT contrast and message history | Shows ChatGPT cannot save a file on his machine, then reads the human, AI, tool and AI messages from the agent result. |
| [01:03:22](../transcripts/2026-08-16.vtt#L2184) | Hello_world.py walkthrough | Creates a one-line Python file via the agent, then runs the same cat command by hand in a terminal to prove the file is identical, and checks it with a second cat. |
| [01:10:56](../transcripts/2026-08-16.vtt#L2560) | Scripts and a calculator | Has the agent write and run a script that makes two folders, then asks for a small calculator app; the calculator run times out and the shell restarts. |
| [01:17:03](../transcripts/2026-08-16.vtt#L2836) | Danger of host access and Docker policy | Has the agent delete everything in the workspace, which works, and uses that to explain why the Docker execution policy exists. Deep Agents file system middleware is deferred to later. |
| [01:45:21](../transcripts/2026-08-16.vtt#L3608) | Why custom middleware is needed | Uses CineBot rules (two movie limit, rival cinema names, audit log format) to show built-in middleware cannot know business rules, and compares it to Pydantic on top of Python. |
| [01:57:50](../transcripts/2026-08-16.vtt#L4180) | Hooks, node-style and wrap-style | Reads the LangChain definition of hooks, compares with Claude Code hooks, and lists the hook points, noting there is no before_tool or after_tool. |
| [02:04:01](../transcripts/2026-08-16.vtt#L4424) | First custom middleware: log_before_model | Writes a before_model decorator that prints the message count, builds a logged agent on Anthropic, and runs it. Then explains why PII should be masked at before_model and not before_agent. |
| [02:19:32](../transcripts/2026-08-16.vtt#L5200) | before_agent and after_agent DB demo | Writes connect and disconnect hooks and shows the print order: connected, model log, disconnected. |
| [02:25:46](../transcripts/2026-08-16.vtt#L5504) | wrap_model_call and dynamic model selection | Recalls the VIP tool filter from earlier, explains runtime and agent state, then writes dynamic_model_selection that picks a basic or advanced Anthropic model by message count and builds cost_aware_agent. |
| [02:44:39](../transcripts/2026-08-16.vtt#L6384) | Decorator vs class-based middleware | Compares the two styles in the docs, then writes a class CallCounterMiddleware that inherits AgentMiddleware, keeps a counter in self, and warns after a set number of calls. |
| [02:57:07](../transcripts/2026-08-16.vtt#L6984) | Middleware execution order | Explains that one middleware can hold several hooks, uses a tasting-food analogy, and shows before and wrap hooks run in listed order while after hooks run in reverse, like a stack. |
| [03:10:52](../transcripts/2026-08-16.vtt#L7620) | Best practices and what comes next | Lists best practices, answers how to block a dangerous delete command (use after_model), and says MCP is next, then multi-agent, memory and a project. |
| [03:14:34](../transcripts/2026-08-16.vtt#L7796) | Student Q&A block | About two hours of live student questions on extending PIIMiddleware, runtime vs state, before_model vs wrap_model_call, data privacy, SSH with the shell tool, running agents on client machines, and interviews. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:08:02](../transcripts/2026-08-16.vtt#L88) | Class notes, assignment and middleware files on the Craft page and GitHub | not in the repo | Instructor shows where notes, assignment, PDF, Excalidraw, PNG and the Middleware notebook are kept; no link is read out in class. |
| [00:08:02](../transcripts/2026-08-16.vtt#L88) | Middleware notebook (pre-built middleware) | [`Middleware.ipynb`](../modules/03-langchain/2026-08-08-middleware/Middleware.ipynb) | Pointed to as the notebook students should have revised; at 00:14:38 he opens a middleware notebook and finds the LLM tool emulator as the last one covered. Exact file shown is not named. |
| [00:16:08](../transcripts/2026-08-16.vtt#L380) | Assignment 2: Agents and Prebuilt Middleware | [`Assignment_2_Agents_and_Prebuilt_Middleware.ipynb`](../modules/03-langchain/2026-08-01-agents-memory-middleware/Assignment%20&%20Questions/Assignment_2_Agents_and_Prebuilt_Middleware.ipynb) | He says the second assignment is on GitHub and re-shares the link. The solution is mentioned at 03:12:24 as already shared. |
| [00:19:14](../transcripts/2026-08-16.vtt#L504) | LangChain Shell Tool Middleware docs | not in the repo | Reads the description and config options (root folder, startup and shutdown commands, execution policies); the URL is not spoken. |
| [00:23:49](../transcripts/2026-08-16.vtt#L664) | Remote VPS terminal | not in the repo | Shows a real Linux server terminal to explain where an agent could run commands. |
| [00:36:32](../transcripts/2026-08-16.vtt#L1072) | Custom middleware Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/1CpnGhWhGG4r8NCIoh0WEmcPEVb6KJ2TH) | New Colab notebook started at 00:09:33 and shared for the class; used for all live code (shell agent, hooks, model selection, call counter). URL taken from the course links list. |
| [00:55:42](../transcripts/2026-08-16.vtt#L1800) | agent.ipynb (shell agent cell) | [`agent.ipynb`](../modules/03-langchain/2026-08-16-custom-middleware/agent.ipynb) | He says he would define the same agent in a new agent.ipynb on his laptop; the recovered file holds the cinebot_shell_agent definition with ShellToolMiddleware and HostExecutionPolicy. |
| [00:58:46](../transcripts/2026-08-16.vtt#L1972) | ChatGPT | not in the repo | Asked to research the NBA and save a file, to show it cannot write to his machine. |
| [01:45:21](../transcripts/2026-08-16.vtt#L3608) | Request, model call, tool call flow diagram | [`Agent-Middleware-Architecture.png`](../modules/03-langchain/2026-08-08-middleware/Agent-Middleware-Architecture.png) | He pastes a diagram of request, model call, tool and response, and later the hook order diagram at 02:18:02. The file shown is likely this architecture diagram, but it is not named. |
| [01:57:50](../transcripts/2026-08-16.vtt#L4180) | LangChain custom middleware docs and Claude Code hooks docs | not in the repo | Reads the hook definition and the node-style vs wrap-style split, then shows the Claude Code hooks page as a similar idea. |
| [02:30:29](../transcripts/2026-08-16.vtt#L5720) | LangChain runtime docs | not in the repo | Shows the runtime object (context, store, stream writer) to explain what hooks can read. |
| [02:33:31](../transcripts/2026-08-16.vtt#L5872) | Earlier custom state schema example | not in the repo | Reopens an earlier notebook cell with a custom AgentState and is_vip_member, to remind students how state worked. The exact file is not named. |
| [02:44:39](../transcripts/2026-08-16.vtt#L6384) | Docs: decorator-based and class-based middleware examples | not in the repo | Shows CallCounter and Logging class examples and the guidance on when to use decorators or classes. |
| [03:16:31](../transcripts/2026-08-16.vtt#L7896) | PII middleware source / extended model response example | [`PII_middleware.py`](../modules/03-langchain/2026-08-16-custom-middleware/PII_middleware.py) | While answering a student, he pastes the PIIMiddleware source to show that subclassing and overriding before_model replaces its behaviour. The recovered file is a related docs example with Outer and Inner middleware using ExtendedModelResponse and Command; the transcript mentions that API at 04:34:35. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:41:48](../transcripts/2026-08-16.vtt#L1248) | [Custom Middleware](https://colab.research.google.com/drive/1CpnGhWhGG4r8NCIoh0WEmcPEVb6KJ2TH) | [`2026-08-16-custom-middleware.ipynb`](../colab/2026-08-16-custom-middleware.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-08-16-custom-middleware.ipynb) |  |

## Code folders

- [`modules/03-langchain/2026-08-16-custom-middleware`](../modules/03-langchain/2026-08-16-custom-middleware)

## Questions from class

- [00:47:51](../transcripts/2026-08-16.vtt#L1496) **Does the shell tool take full permission on the host, or can it be restricted?** Right now it has full permission. It can be restricted with execution policies, another middleware, or human approval.
- [00:52:32](../transcripts/2026-08-16.vtt#L1680) **Why is the shell tool a middleware and not a tool, and does it call another agent?** LangChain chose to place it under middleware. It does not call another agent; it runs commands on the machine where the agent runs, and you can treat it as a tool.
- [01:09:25](../transcripts/2026-08-16.vtt#L2484) **Can the same agent run on multiple machines?** Yes, if it has terminal access to them.
- [03:15:21](../transcripts/2026-08-16.vtt#L7848) **Can a pre-built middleware like PII be given extra hooks such as before_agent, or a wrap_model_call?** Pre-built hooks are fixed, but you can subclass it and add other hooks. Overriding before_model replaces the original, so copy its logic if needed. A method named wrap_model_call in the class works without a decorator.
- [03:21:14](../transcripts/2026-08-16.vtt#L8132) **What else can wrap_model_call do besides pick a model?** It receives the whole request, so you can change the model, messages, system message, tool choice, tools, response format, state, runtime and model settings.
- [03:26:29](../transcripts/2026-08-16.vtt#L8412) **For multi-task agent systems, use LangChain or LangGraph?** LangGraph gives more control over the same kind of agent. Use it when you need to edit the graph or state yourself. LangChain also supports multi-agent, which comes later.
- [03:29:32](../transcripts/2026-08-16.vtt#L8528) **Is LangChain's agent graph a DAG?** No. The loop between model and tools can repeat, so it is not a DAG.
- [03:32:33](../transcripts/2026-08-16.vtt#L8688) **How can child agents pass data to each other through a parent agent?** Use a shared memory store or database that all agents read and write. Memory is better than relying on agent state.
- [03:37:00](../transcripts/2026-08-16.vtt#L8896) **What is the difference between runtime, agent state and the request in before_model versus wrap_model_call?** Hooks like before_model get state and runtime of the whole agent graph. wrap_model_call wraps the model node and gives the model request with finer control. He used a restaurant analogy: before seating vs wrapping the whole order.
- [03:50:14](../transcripts/2026-08-16.vtt#L9500) **How to use an external LLM on transaction data without exposing personal data?** Transaction rows alone are not PII, but mask, salt or dummy the values, or send only part of the data. Also check if an LLM is needed at all, since plain code often compares tables better.
- [04:02:32](../transcripts/2026-08-16.vtt#L9972) **How can the shell tool manage a remote or secured cluster reachable only by SSH?** Add startup commands that SSH into that machine; the agent then runs commands inside that session. It only works if your machine already has access.
- [04:09:14](../transcripts/2026-08-16.vtt#L10204) **Can a web app agent run shell commands like Claude Code does on a desktop?** No. Browsers are sandboxed and cannot reach the terminal. You need an installed app or an access layer such as MCP.
- [04:14:51](../transcripts/2026-08-16.vtt#L10448) **Do tokens get used for every step in an agent workflow?** Only model calls use tokens. If you know the steps, such as editing an Excel file, run plain Python instead.
- [04:30:01](../transcripts/2026-08-16.vtt#L11164) **Why must hook functions take state and runtime, and what happens if they do not?** He tested a before_model function with no arguments and it raised an error saying it takes zero positional arguments but two were given. LangChain calls the hook with state and runtime.
- [04:53:32](../transcripts/2026-08-16.vtt#L12208) **Can middleware check authorization before the agent starts?** Yes. A before_agent hook can check access and raise an error before the agent does any work.
- [05:08:57](../transcripts/2026-08-16.vtt#L12832) **How can an automated flow handle one-time passwords?** Give the agent access to where the code arrives through an MCP or messaging tool. Browser or computer automation for this is a security problem.

## Assignments

- Revise the pre-built middleware and the Assignment 2 notebook (Agents and Prebuilt Middleware); its solution was already shared.
- Instructor suggested an exercise: take the PII middleware and work out which hooks it uses (before_model and after_model).
- Come ready for MCP next class, taught first from the Python side.

## Corrections to the notes

Where the full notes and the recording disagree, the recording wins.

| Time | The notes say | The recording shows |
|---|---|---|
| [00:04:47](../transcripts/2026-08-16.vtt#L4) | Duration about 4.5 hours. | Speech runs from 00:04:47 to 05:17:38, about 5 hours. The last two hours (from 03:14:34) are open student questions. |
| [03:14:34](../transcripts/2026-08-16.vtt#L7796) | Q&A section lists five questions. | The Q&A is much larger. It also covers runtime and agent state, data privacy with external LLMs, SSH to a remote host through the shell tool, running agents on client machines, authorization in before_agent, interviews and DSA, and OTP handling. These are mostly missed. |
| [01:13:57](../transcripts/2026-08-16.vtt#L2688) | The calculator app demo shows the pattern scales to small working programs. | The calculator file was created, but running calculator.py timed out and the shell session restarted. The instructor guessed it waited for input. |
| [01:17:03](../transcripts/2026-08-16.vtt#L2836) | The Docker policy is only listed in a table. | He deleted all files in the workspace through the agent to show the risk, then explained why Docker is safer. Docker was not run in class. |
| [02:35:03](../transcripts/2026-08-16.vtt#L5960) | before_model gives read-only access to state and runtime, good for logging but not changing things. | He says middleware can update the agent state. The real difference he gives is that before_model gets state and runtime, while wrap_model_call gets the full request object. |
| [02:13:23](../transcripts/2026-08-16.vtt#L4908) | gate_vip_tools code is written in this class as an example. | He pastes the VIP tool code from an earlier class and only reviews it. The code written live was log_before_model, the DB connect/disconnect pair, dynamic_model_selection and CallCounterMiddleware. |
| [02:28:56](../transcripts/2026-08-16.vtt#L5648) | The dynamic model example uses claude-sonnet-4-6 and claude-haiku-4-5. | He first tried a Haiku 5 name, got an unknown model error, and fixed the name on screen. The exact final model IDs are not readable in the transcript. |
| [03:16:31](../transcripts/2026-08-16.vtt#L7896) | Subclassing PIIMiddleware is presented as a taught class-based example. | It came up only as a student question. He opened the PII source and described overriding, but did not write or run a subclass. |
| [00:09:33](../transcripts/2026-08-16.vtt#L172) | Notes were compiled from an accompanying custom_middleware.py. | No file by that name is shown. The code was typed live in a new Colab notebook. Two files recovered from the instructor's laptop (agent.ipynb and PII_middleware.py) are the only local code. |
| [00:33:29](../transcripts/2026-08-16.vtt#L928) | No mention of non-technical items. | About 15 minutes (00:30:04-00:35:01 and 01:33:02-01:43:50) go to a new Udemy course, coupons and a request for ratings. Not course content. |

## About the recording

- Recording starts at 00:04:47; the first few minutes of the class are not in the transcript.
- No speech between 01:21:36 and 01:33:02 (break of about 11 minutes) and a gap from 00:30:04 to 00:33:29.
- Transcript errors are frequent: LangChain appears as Lakhain, PII as PWI, wrap as rap, Docker policy and Codex names are sometimes garbled.
- Between about 04:28:00 and 04:45:00 the speech is mixed Hindi and English and badly garbled, so details there are uncertain.
- Student questions are tagged (student) but the instructor lines sometimes merge two speakers and the order of Q and A can blur around 03:14:34 to 03:21:00.
- Many on-screen actions (which notebook or docs page was open) are inferred from speech since no video is available.

---

← [Class 13: LangChain middleware: guardrails, PII, tool resilience](../classes/2026-08-09-langchain-middleware-guardrails-pii-tool.md) · [All classes](../classes/README.md) · [Class 15: Runtime and Human-in-the-Loop in LangChain](../classes/2026-08-22-runtime-and-human-in-the-loop-in-langchain.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
