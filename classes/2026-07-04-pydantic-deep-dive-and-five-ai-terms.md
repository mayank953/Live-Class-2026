# Class 3 · Sat 4 Jul 2026 · Pydantic Deep Dive and five AI terms

> A step-by-step Pydantic session (models, Field, validators, computed fields, nested models) followed by a first look at LLM, token, embedding, context window and parameter, then an open Q&A.

**Module:** [Python and Pydantic](../modules/01-python-and-pydantic) · **Transcript:** [2026-07-04.vtt](../transcripts/2026-07-04.vtt) · **Recording:** 4 h 52 min · **Full notes:** [2026-07-04-pydantic-deep-dive.md](../notes/2026-07-04-pydantic-deep-dive.md) · **Earlier recap:** [2026-07-04-pydantic-deep-dive.md](../notes/recaps/2026-07-04-pydantic-deep-dive.md)

## The class at a glance

```mermaid
flowchart LR
 A["Why Pydantic"] --> B["BaseModel and defaults"]
 B --> C["Field constraints"]
 C --> D["Validators"]
 D --> E["Computed and nested models"]
 E --> F["Five AI terms"]
```

## Class material

Everything used in this class. **Open** views it; **Download** saves the file. For a whole folder, download the [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) or `git clone` the repo. Times for each item are in *Files and resources used* below.

| Type | Item | Open | Download |
|---|---|---|---|
| Colab notebook | Pydantic From Scratch | [Colab](https://colab.research.google.com/drive/1PRIm_0GhH7mZemvBpiApX53CX9Ezi5Wi) · [copy in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-04-pydantic-from-scratch.ipynb) · [view on GitHub](../colab/2026-07-04-pydantic-from-scratch.ipynb) | [.ipynb](https://github.com/mayank953/Live-Class-2026/raw/main/colab/2026-07-04-pydantic-from-scratch.ipynb) |
| Code folder | `modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/` | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic) | [repo ZIP](https://github.com/mayank953/Live-Class-2026/archive/refs/heads/main.zip) |
| Code | 8_Pydantic project folder (`pyproject.toml`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/8_Pydantic/pyproject.toml) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/8_Pydantic/pyproject.toml) |
| Code | Type hint demo (lists, dicts) (`1. Why Pydantic.py`) | [open](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/8_Pydantic/1.%20Why%20Pydantic.py) | [download](https://github.com/mayank953/Live-Class-2026/raw/main/modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/8_Pydantic/1.%20Why%20Pydantic.py) |
| Site | Pydantic with Mayank | [pydantic-with-mayank.netlify.app](https://pydantic-with-mayank.netlify.app/) |  |
| Site | Pydantic official docs and PyPI page | [docs.pydantic.dev](https://docs.pydantic.dev) |  |
| Site | FastAPI docs | [fastapi.tiangolo.com](https://fastapi.tiangolo.com) |  |
| Site | AI terms visual pages | [ai-terms-with-mayank.netlify.app](https://ai-terms-with-mayank.netlify.app/) |  |
| Tool | OpenAI tokenizer | [platform.openai.com](https://platform.openai.com/tokenizer) |  |
| Transcript | `2026-07-04.vtt` | [open](../transcripts/2026-07-04.vtt) | [.vtt](https://github.com/mayank953/Live-Class-2026/raw/main/transcripts/2026-07-04.vtt) |
| Notes | `2026-07-04-pydantic-deep-dive.md` | [open](../notes/2026-07-04-pydantic-deep-dive.md) | [.md](https://github.com/mayank953/Live-Class-2026/raw/main/notes/2026-07-04-pydantic-deep-dive.md) |

## What was taught

After a short update and a tour of the shared resource page, the class explained why Python needs Pydantic, using a sign-up form and a job-application form as the running examples. It compared a plain class, a dataclass and a Pydantic BaseModel, then covered optional fields and defaults, type coercion, model_dump, Field constraints, EmailStr, SecretStr, field_validator, model_validator, computed_field and nested models. After a break and a revision, it gave a conceptual overview of five AI terms: LLM, tokens, vector embeddings, context window and parameters. The last 1h50m was open Q&A on Pydantic, embeddings, cost, careers and the course.

## Main ideas

- Python does not enforce types at run time, so bad data from users or from an LLM passes silently unless you validate it.
- A plain class and a dataclass do no type checking; inheriting from Pydantic BaseModel validates every field on creation.
- A field with a default value becomes optional; use None when there is no sensible default.
- Pydantic converts safe mismatches such as the string "28" to 28, but rejects "28eight" and 28.5 for an int field.
- Field() adds value rules (length, gt, le), and special types such as EmailStr and SecretStr cover common cases.
- Use field_validator for custom rules on one field, and model_validator when a rule needs two or more fields; field validators run first.
- computed_field derives a value (such as a tier from years of experience) so you do not ask the user for it.
- An LLM predicts the next token, tokens are the billing unit (output costs more than input), and the context window is a fixed-size whiteboard where the oldest content drops off.

## Timeline

Click a time to open the transcript at that moment.

| Time | Topic | What happens |
|---|---|---|
| [00:04:52](../transcripts/2026-07-04.vtt#L229) | Plan for the two days | Pydantic first, then a quick overview of key AI terms, with all links kept on one shared resource page. |
| [00:11:07](../transcripts/2026-07-04.vtt#L489) | Why Pydantic exists | Compares typed languages (Java, C++) with Python's loose variables, which can be reassigned to any type. |
| [00:17:16](../transcripts/2026-07-04.vtt#L759) | Bad data breaks the system | A registration function works with good data and fails with bad data; also shows that type checks alone do not stop age 1000. |
| [00:35:44](../transcripts/2026-07-04.vtt#L1659) | Install with uv | Creates a uv project and runs uv add pydantic, then checks the version in the lock file. |
| [00:38:50](../transcripts/2026-07-04.vtt#L1794) | Plain class vs dataclass vs BaseModel | A passport-style form accepts bad data in a plain class and a dataclass, but BaseModel raises a validation error. |
| [00:43:41](../transcripts/2026-07-04.vtt#L2089) | Optional fields and defaults | Shows a default makes a field optional, and None is the default when unknown. |
| [00:51:27](../transcripts/2026-07-04.vtt#L2604) | Type coercion | A numeric string becomes an int, while a messy string or a float like 28.5 raises an error. |
| [01:00:36](../transcripts/2026-07-04.vtt#L3084) | Field constraints and Annotated | Uses Field with min_length, max_length, gt and le on a job application, then the same rules with Annotated. |
| [01:08:24](../transcripts/2026-07-04.vtt#L3554) | EmailStr and SecretStr | Replaces a regex with EmailStr (which needs the email-validator package) and explains SecretStr for API keys. |
| [01:40:54](../transcripts/2026-07-04.vtt#L4699) | field_validator for business rules | Blocks disposable email domains, and compares ChatGPT code generated with and without Pydantic wording in the prompt. |
| [01:58:00](../transcripts/2026-07-04.vtt#L5659) | Field validator limits, then model_validator | A rule such as 'Infosys email needs 5 years experience' needs two fields, so model_validator (mode after, uses self) is introduced with a password and confirm-password check. |
| [02:19:29](../transcripts/2026-07-04.vtt#L6914) | computed_field | Derives a tier from years of experience with computed_field and property. |
| [02:25:37](../transcripts/2026-07-04.vtt#L7319) | Nested models | An Applicant holds an Address model, matching nested JSON. |
| [02:30:15](../transcripts/2026-07-04.vtt#L7579) | LLM and tokens | Explains an LLM as a next-token predictor, shows the OpenAI tokenizer, and why output tokens cost more. |
| [02:44:14](../transcripts/2026-07-04.vtt#L8499) | Embeddings, context window, parameters | Shows a 10,000-point embedding space, then the whiteboard analogy for context window and sliders for parameters. |
| [03:00:55](../transcripts/2026-07-04.vtt#L9424) | Open Q&A | Doubts on parameters vs tokens, embeddings, validators, storing embeddings, careers and cost run to the end. |

## Files and resources used

| Time | Resource | Where | How it was used |
|---|---|---|---|
| [00:03:21](../transcripts/2026-07-04.vtt#L169) | Class resource page (all links in one place) | Shown on screen in class | Link pasted in chat; every link for the class is kept there. |
| [00:09:34](../transcripts/2026-07-04.vtt#L439) | Pydantic with Mayank | [pydantic-with-mayank.netlify.app](https://pydantic-with-mayank.netlify.app/) | Scrollable written Pydantic notes, used for the code samples and the 01:28:18 revision; also the place to revise afterwards. |
| [00:07:56](../transcripts/2026-07-04.vtt#L344) | Pydantic Colab notebook | [colab.research.google.com](https://colab.research.google.com/drive/1PRIm_0GhH7mZemvBpiApX53CX9Ezi5Wi) | Opened for running Pydantic examples in Colab. |
| [00:07:56](../transcripts/2026-07-04.vtt#L344) | 8_Pydantic project folder | [`pyproject.toml`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/8_Pydantic/pyproject.toml) | A new folder is created for the class; at 00:35:44 uv init and uv add pydantic set up the project. |
| [00:25:00](../transcripts/2026-07-04.vtt#L1074) | Type hint demo (lists, dicts) | [`1. Why Pydantic.py`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic/8_Pydantic/1.%20Why%20Pydantic.py) | Shows type hints for list[str], list[int], dict[str,int] that Python does not enforce at run time. |
| [00:20:24](../transcripts/2026-07-04.vtt#L869) | Pydantic official docs and PyPI page | [docs.pydantic.dev](https://docs.pydantic.dev) | Shown to illustrate adoption by large companies and AI SDKs. |
| [00:21:57](../transcripts/2026-07-04.vtt#L944) | FastAPI docs | [fastapi.tiangolo.com](https://fastapi.tiangolo.com) | Shown as an example where Pydantic models define request bodies; FastAPI is taught later. |
| [01:36:15](../transcripts/2026-07-04.vtt#L4429) | Netlify sign-up and a disposable mail site | Shown on screen in class | Used to show a valid but spammy email address, motivating a custom field_validator. |
| [01:40:54](../transcripts/2026-07-04.vtt#L4699) | ChatGPT (and the course's MayankGPT) | Tool used in class | Used to generate a student model with and without Pydantic wording, to show that better prompts give better code; students are encouraged to ask the course GPT for syntax doubts. |
| [02:30:15](../transcripts/2026-07-04.vtt#L7579) | AI terms visual pages | [ai-terms-with-mayank.netlify.app](https://ai-terms-with-mayank.netlify.app/) | Visual definitions of LLM, token, embedding, context window and parameter, used in class. |
| [02:34:59](../transcripts/2026-07-04.vtt#L7859) | OpenAI tokenizer | [platform.openai.com](https://platform.openai.com/tokenizer) | Shows text split into tokens; the link was pasted in chat at 03:52:35. |
| [02:42:41](../transcripts/2026-07-04.vtt#L8409) | Claude model pricing page | Shown on screen in class | Shows input and output price per million tokens to illustrate that output costs more. |
| [02:45:46](../transcripts/2026-07-04.vtt#L8604) | Embedding space visualiser | Shown on screen in class | Interactive 10,000-point word space; searching for 'guitar' highlights nearest words. |
| [02:50:19](../transcripts/2026-07-04.vtt#L8879) | OpenAI model page (400K context window) | Shown on screen in class | Shows the context window size of a ChatGPT model as 400K tokens. |

## Colab notebooks

| Time | Notebook | Copy in this repo | Note |
|---|---|---|---|
| [00:08:19](../transcripts/2026-07-04.vtt#L384) | [Pydantic From Scratch](https://colab.research.google.com/drive/1PRIm_0GhH7mZemvBpiApX53CX9Ezi5Wi) | [`2026-07-04-pydantic-from-scratch.ipynb`](../colab/2026-07-04-pydantic-from-scratch.ipynb) · [open in Colab](https://colab.research.google.com/github/mayank953/Live-Class-2026/blob/main/colab/2026-07-04-pydantic-from-scratch.ipynb) |  |

## Code folders

- [`modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic`](../modules/01-python-and-pydantic/2026-06-28-python-refresher-and-pydantic)

## Questions from class

- [03:01:10](../transcripts/2026-07-04.vtt#L9449) **What is the difference between parameters and tokens?** Parameters are the fixed values learned in training (trillions in a large model); tokens are the input and output pieces that flow through the model when you use it.
- [03:03:21](../transcripts/2026-07-04.vtt#L9589) **Can validators be reused across models, like extension methods in Java?** Yes, through normal Python inheritance: a child class lists the parent in brackets and inherits its fields and validators; it can also override them.
- [03:05:57](../transcripts/2026-07-04.vtt#L9724) **Can a vector have any number of dimensions?** Yes. You choose the number; more dimensions separate words better but need more memory.
- [03:19:19](../transcripts/2026-07-04.vtt#L10444) **When I chat again the next day, are all earlier tokens counted or only the new message?** The whole conversation is sent and counted; this is explained in more detail in the next class.
- [03:24:22](../transcripts/2026-07-04.vtt#L10779) **Can RAG work on a very large JSON of agent traces?** Embedding-based RAG on structured JSON usually loses links between data points; a knowledge graph is worth trying, and experiments are needed.
- [03:32:00](../transcripts/2026-07-04.vtt#L11219) **Is it useful to store embeddings in cloud storage?** Yes, if the data does not change and you want to avoid paying to embed again when you switch vector databases or models.
- [03:36:15](../transcripts/2026-07-04.vtt#L11509) **Are hyperparameters the same as parameters?** No. Parameters are fixed after training; hyperparameters are settings you tune on top of them.
- [03:40:20](../transcripts/2026-07-04.vtt#L11824) **Why does the tokenizer show extra user and assistant markers?** These come from the chat message roles (system, user, assistant); the full explanation is in the next class.
- [03:44:33](../transcripts/2026-07-04.vtt#L12189) **How do you write a model_validator for 'Infosys email needs 5 years experience'?** Use model_validator(mode='after'), check whether the email contains the domain and years_experience is below 5, raise ValueError, otherwise return self.
- [03:53:40](../transcripts/2026-07-04.vtt#L12769) **Which validator is faster, field_validator or model_validator?** Speed is not a factor; use field_validator for one field and model_validator when more than one field is involved.
- [03:58:54](../transcripts/2026-07-04.vtt#L13069) **Why is field_validator a class method but model_validator works on self?** It is mostly Pydantic's syntax; a class method lets the field check be called elsewhere, while the after-mode model validator runs on the built object through self.
- [04:49:05](../transcripts/2026-07-04.vtt#L15679) **When should I use a dataclass and when Pydantic?** A dataclass only saves boilerplate such as __init__; Pydantic adds type and data validation, similar to what TypeScript does for JavaScript.

## Assignments

- Revise the class: re-do the Pydantic examples, ideally from memory.
- Know the five terms (LLM, token, embedding, context window, parameter) before the next class.
- Go through the posted code before the next session, which covers a real API call and an agent.

## About the recording

- Teaching begins at 00:00:07 with the plan for the two days.
- Break from 01:16:19 to 01:26:41.
- Open Q&A begins at 03:00:55 and runs to 04:52:30.

## Follow Mayank

New classes, free courses and AI updates: [YouTube](https://www.youtube.com/@tech.mayankagg) · [LinkedIn](https://www.linkedin.com/in/mayank953/) · [Instagram](https://www.instagram.com/tech.mayankagg/) · [GitHub](https://github.com/mayank953/) · [Website](https://aiwithmayank.com)

---

← [Class 2: Windows fix-up, Python refresher and first Pydantic](../classes/2026-06-28-windows-fix-up-python-refresher-and-first.md) · [All classes](../classes/README.md) · [Class 4: LLMs are stateless, and the anatomy of an agent](../classes/2026-07-05-llms-are-stateless-and-the-anatomy-of-an-agent.md) →

<sub>Generated by scripts/build_docs.py from data/classes.json. Edit the data, not this page.</sub>
