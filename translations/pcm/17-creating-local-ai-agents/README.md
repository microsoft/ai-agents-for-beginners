# How to Create Local AI Agents with Microsoft Foundry Local and Qwen

![How to Create Local AI Agents](../../../translated_images/pcm/lesson-17-thumbnail.f86434c595a408fc.webp)

Di lesson wey pass don scale agents *go up* enter cloud. Dis one bring dem *come down* go stay for one machine. Before you finish, you go get working engineering assistant wey fit reason, call tools, read your files, and search your documentation — **without making even one cloud inference call.**

Why you go want am? Na three reasons wey dey show face steady for real engineering work:

- **Privacy.** Di code and documents no go ever comot from di machine. No prompt, snippet, or customer data go cross di network boundary.
- **Cost.** Local inference no get per-token bill. You fit work all day, na only light bill you go pay.
- **Offline.** For plane, secure facility, or when service spoil, di agent still dey work.

Di catch be say you dey exchange frontier cloud model for **Small Language Model (SLM)** wey dey run for your CPU, GPU, or NPU. Dis lesson na about building agents wey *dey work well* inside dat limit instead of pretending say di limit no dey.

## Introduction

Dis lesson go cover:

- **Small Language Models (SLMs)** — wetin dem be, where dem dey do well, and where dem no dey do well.
- **Microsoft Foundry Local** — runtime wey dey download and serve models for your device through **OpenAI-compatible API**.
- **Qwen function-calling models** — SLMs wey dey produce tool calls wey reliable, and na dat one make local *agents* (no be just local chat) possible.
- **Local tools, local RAG, and local MCP** — to give di agent ability without cloud.
- **Hybrid patterns** — when to keep things local and when to use cloud.

## Learning Goals

After you complete dis lesson, you go know how to:

- Explain di trade-offs of SLMs and choose suitable use cases for local agents.
- Serve Qwen model locally with Foundry Local and connect to am through di OpenAI-compatible endpoint.
- Build tool-calling agent wey dey run completely for your workstation.
- Add local RAG over your own documents with local vector database (Chroma).
- Connect di agent to local MCP server and reason about hybrid local/and cloud designs.

## Prerequisites

Dis lesson assume say you don complete di earlier lessons and you dey comfortable with:

- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- Di [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).

You go still need:

- Developer workstation. **8 GB RAM na realistic minimum**; 16 GB+ go give you enough comfort. GPU or NPU go help but you no need am.
- **Microsoft Foundry Local** installed (check di setup section down here).
- Python 3.12+ and di packages for di repository [`requirements.txt`](../../../requirements.txt), together with `foundry-local-sdk` (2.x), `openai`, and `chromadb` for dis lesson.

## Small Language Models: Di Right Tool for Local Work

Frontier cloud model get hundreds of billions of parameters and data centre behind am. SLM get few billion parameters and e gats fit inside your laptop RAM. Dat difference dey set clear expectations.

**SLMs dey good for:**

- Structured, limited tasks — classification, extraction, and summarising known document.
- **Tool calling** — to decide which function to call and with which arguments.
- Fast, cheap, private testing with your own data.

**SLMs no dey as strong for:**

- Open-ended, multi-hop reasoning across large context.
- Broad world knowledge (dem don see less, and dem dey forget more).

So di winning strategy for local agents na: **make di SLM orchestrate, and make tools handle di heavy lifting.** Di model no need to *know* your codebase — e need to know when to call `read_file` and `search_docs`. Dat one use SLM strengths directly.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** na lightweight runtime wey dey download, manage, and serve models completely for your machine. Di most important feature for us na say e expose **OpenAI-compatible HTTP endpoint** — meaning say OpenAI SDK and Microsoft Agent Framework OpenAI client fit work with am if you only change `base_url`. Everything wey you learn about building agents still apply directly; na only di endpoint move from cloud go `localhost`.

Foundry Local still dey automatically choose di best model build for your hardware — CPU build, CUDA/GPU build, or NPU build — so you no need to optimise am by hand for each machine.

### Setup

Install Foundry Local (check di [documentation](https://learn.microsoft.com/azure/foundry-local/get-started) for your OS), then confirm say e dey work:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Once di service don start, you get local OpenAI-compatible endpoint (usually `http://localhost:PORT/v1`). Di notebook dey use `foundry-local-sdk` to download and load di model, and to start di endpoint itself. E then read di URL from di SDK, so you no need to hard-code di port.

## Qwen Function Calling: Why E Matter

Agent na only agent if e fit call tools. Plenty SLMs fit chat but dem dey produce tool calls wey no reliable or malformed. **Qwen** models dey trained for function calling and dey produce well-formed tool-call structures steady — na exactly wetin dey turn local chat model to local *agent*.

Di flow na di standard tool-calling loop wey you don already know, na only say e dey run for device:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Local RAG

Na for documentation search local agents dey show wetin dem fit do. Instead of hoping say SLM don memorise your framework docs, you fit embed dem into **local vector database** and make di agent retrieve di relevant chunks whenever e need dem.

We dey use **Chroma**, na embedded vector store wey dey run inside di process, without server wey you need manage. Di whole pipeline dey local: local embedding model → local vectors → local retrieval → local SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Na di same Agentic RAG pattern from Lesson 5 — na only say every component dey run for your machine.

## Local MCP Servers

[MCP](../11-agentic-protocols/README.md) na transport, no be cloud service. MCP server fit run as local process for `stdio`, and e dey expose tools to your agent through standard protocol. Dis one let you reuse di growing MCP server ecosystem — filesystem access, git operations, database queries — completely offline.

Di security setup different from cloud, but e still get risk: local MCP server still dey use your user permissions, so limit wetin e fit touch (one project directory, no be your whole home folder) and treat wetin e produce as input wey you gats validate.

## Hybrid Cloud-and-Local Patterns

Local-first no mean say na local only. Mature systems dey route work based on sensitivity and difficulty:

| Situation | Where e dey run |
| --- | --- |
| Sensitive code / data, or offline | **Local SLM** |
| Simple, limited task | **Local SLM** (cheap, fast) |
| Hard multi-hop reasoning on data wey no sensitive | **Cloud model** |
| Everything, when service spoil | **Local SLM** (smooth fallback) |

Dis one resemble di **model routing** idea from Lesson 16 — except say one of di “models” na now your own machine. Strong design go fall back to local when cloud no dey available, so di agent go lose some quality instead of failing completely.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Hands-On Lab: Local Engineering Assistant

Open [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) and work through am. You go build **local engineering assistant** wey go run completely for your workstation and fit:

1. **Call tools** — through Qwen function calling with Foundry Local.
2. **Do local file operations** — list and read files inside project directory.
3. **Analyse code** — report basic metrics about source file.
4. **Search documentation** — local RAG over docs folder with Chroma.
5. **Use MCP** — connect to local MCP server (and skip am smoothly if you no configure any).

E no use cloud inference at any time.

### Walkthrough

Di assistant dey connect to Foundry Local through OpenAI-compatible endpoint, so di agent code dey look almost di same as di cloud lessons — na only di client change:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Di tools na ordinary Python functions wey dey limited to project directory:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Notice di sandbox check — even for local machine, tool wey dey read any path fit cause trouble. Di notebook dey make sure say every tool dey limited to one project root.

## Knowledge Check

Test wetin you understand before you move go di assignment.

**1. Give two clear reasons to run agent locally instead of for cloud.**

<details>
<summary>Answer</summary>

Any two of these: **privacy** (code and data no dey ever comot from di machine), **cost** (no per-token inference bill), and **offline ability** (e dey work without network — for plane, secure facility, or when service spoil). Regulatory/compliance rules wey no allow you send data outside di device na common reason for privacy.
</details>

**2. Wetin be di recommended division of work between SLM and its tools for local agent, and why?**

<details>
<summary>Answer</summary>

Make di SLM **orchestrate** (decide which tool to call and with which arguments) and make **tools handle di heavy lifting** (read files, retrieve docs, calculate results). SLMs dey strong for limited decisions like choosing tools, but dem no dey as strong for broad knowledge and long multi-hop reasoning. So, using tools well dey play to their strengths.
</details>

**3. Wetin make am possible to reuse cloud agent code with Foundry Local?**

<details>
<summary>Answer</summary>

Foundry Local dey expose **OpenAI-compatible HTTP endpoint**. OpenAI SDK and Agent Framework OpenAI client fit work with am if you only change di `base_url` (and use local placeholder API key). Everything else for di agent code stay di same.
</details>

**4. Why we specifically dey use Qwen function-calling model instead of any SLM?**

<details>
<summary>Answer</summary>

Because agent gats produce **tool calls**. wey reliable and well-formed. Plenty SLMs fit chat but dem dey produce malformed or inconsistent tool-call structures. Qwen models dey trained for function calling and dey produce tool calls consistently, and na dat one dey turn local chat model to working local agent.
</details>

**5. For local RAG pipeline, which components dey run for di machine?**

<details>
<summary>Answer</summary>

All of dem: di embedding model, vector database (Chroma, for disk), retrieval step, and SLM. Dem dey embed documents locally, store dem locally, retrieve dem locally, and local model dey reason over dem — no component dey touch cloud.
</details>

**6. Local MCP server dey run for your machine. Dat mean say e automatically safe? Which precaution you still gats take?**

<details>
<summary>Answer</summary>

No. Local MCP server dey use your user permissions, so e fit touch anything wey you fit touch. Limit am to wetin e need (for example, one project directory instead of your whole home folder) and treat wetin e produce as input wey you gats validate before you act on am.
</details>

**7. Describe sensible hybrid routing rule wey include local model.**

<details>
<summary>Answer</summary>

Route sensitive or offline requests go local SLM; route simple, limited tasks go local SLM for speed and lower cost; route hard multi-hop reasoning on data wey no sensitive go cloud model; and if cloud no dey available, fall back to local SLM so di agent go lose some quality smoothly instead of failing. Na dis be model routing (Lesson 16) with local machine as one of di models.
</details>

**8. Wetin be realistic minimum RAM for running di local agent for dis lesson, and wetin more RAM go give you?**

<details>
<summary>Answer</summary>

About **8 GB** na realistic minimum; 16 GB+ go give you enough comfort. More RAM go let you run bigger, more capable models and keep more context for memory. GPU or NPU go make inference faster but you no need am — Foundry Local go choose CPU build when accelerator no dey available.
</details>

## Assignment

Extend di local engineering assistant make e become **local documentation reviewer** for small project wey you choose (you fit use one of di lesson folders for dis repo if you like).

Your submission gats:

1. **Index real docs/code folder** inside Chroma (at least five files).
2. **Add one `find_todos` tool** wey go scan di project for `TODO`/`FIXME` comments and return dem wit file and line number — while e still dey use di same sandbox check as `read_file`.
3. **Ask di agent three questions** wey go make am combine tools: one pure RAG question, one wey need am to read one specific file, and one wey need am to find TODOs.
4. **Measure am**: time each of di three responses and write dem down for one markdown cell. Talk about whether di latency dey okay for di workflow wey you get for mind.

Then write one short paragraph about **wetin you go move go cloud and wetin you go keep local** for dis reviewer, and why. Dem go assess you based on whether di local components connect together correctly and whether your hybrid reasoning make sense — no be based on model quality.

## Summary

For dis lesson, you build one agent wey dey run completely for your own machine:

- **SLMs** dem exchange wide knowledge for privacy, lower cost, and offline use — and dem dey shine when dem **orchestrate tools** instead of carrying all di knowledge demself.
- **Foundry Local** dey run models for di device through one **OpenAI-compatible endpoint**, so your cloud agent code go still work wit just one-line change.
- **Qwen function-calling models** make local tool calling reliable — and so local *agents* — possible.
- **Local RAG** (Chroma) and **local MCP** give di agent ability without anything leaving di machine.
- **Hybrid patterns** let you choose route based on sensitivity and difficulty, with local as one smooth fallback.

Dis na di end of di deployment journey: Lesson 16 scale agents up into Microsoft Foundry, and dis lesson scale dem down onto one workstation. Di next lesson go focus on how to keep deployed agents secure.

## Extra Resources

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local documentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen function calling documentation</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vector database</a>

## Previous Lesson

[Deploying Scalable Agents](../16-deploying-scalable-agents/README.md)

## Next Lesson

[Securing AI Agents](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->