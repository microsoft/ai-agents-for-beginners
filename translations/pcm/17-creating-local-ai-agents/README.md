# How To Create Local AI Agents Wit Microsoft Foundry Local and Qwen

![How To Create Local AI Agents](../../../translated_images/pcm/lesson-17-thumbnail.f86434c595a408fc.webp)

Di last lesson show how to scale agents *up* go cloud. Dis one na to bring dem *down* for one machine. By di end, you go get one working engineering assistant wey fit reason, call tools, read your files, and search your documents — **no need to call cloud inference even once.**

Why you go want am? Dem get three important reasons wey dey always show for real engineering work:

- **Privacy.** Code and documents no go ever comot from di machine. No prompt, no snippet, no customer data go cross network boundary.
- **Cost.** Local inference no get per-token bill. You fit dey iterate all day for just di price of electricity.
- **Offline.** For plane, for secure facility, or during outage, di agent go still work.

Di yawa na say you dey exchange one frontier cloud model for **Small Language Model (SLM)** wey dey run for your CPU, GPU, or NPU. Dis lesson na how to build agents wey dey *good* for dat kain limit instead of to pretend say di limit never dey.

## Introduction

Dis lesson go cover:

- **Small Language Models (SLMs)** — wetin dem be, where dem perform well, and where dem no perform well.
- **Microsoft Foundry Local** — na runtime wey go download and serve models on your device using **OpenAI-compatible API**.
- **Qwen function-calling models** — SLMs wey sabi produce tool calls correct, na wetin make local *agents* (no be only local chat) possible.
- **Local tools, local RAG, and local MCP** — dem give di agent power without cloud.
- **Hybrid patterns** — when make you keep am for local and when make you use cloud.

## Learning Goals

After you finish dis lesson, you go sabi how to:

- Explain di trade-offs of SLMs and choose correct local-agent use cases.
- Serve Qwen model locally wit Foundry Local and connect to am through OpenAI-compatible endpoint.
- Build tool-calling agent wey run complete for your workstation.
- Add local RAG over you own documents using local vector database (Chroma).
- Connect di agent to local MCP server and sabi hybrid local/cloud design.

## Prerequisites

Dis lesson assume say you don finish di earlier lessons and you dey comfortable wit:

- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- Di [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).

You go still need:

- Developer workstation. **8 GB RAM na realistic minimum**; 16 GB+ dey comfortable. GPU or NPU dey help but no mandatory.
- **Microsoft Foundry Local** wey you don install (check setup section below).
- Python 3.12+ and packages for dis repo [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`, and `chromadb` for dis lesson.

## Small Language Models: Di Best Tool For Local Work

Frontier cloud model get hundreds of billions parameters and data centre behind am. SLM get few billion parameters and e suppose fit for your laptop RAM. Dat difference na wetin fit set clear expectations.

**SLMs dey good for:**

- Structured, limited tasks — classification, extraction, summary of known doc.
- **Tool calling** — to sabi which function to call and wetin arguments to use.
- Fast, cheap, private iteration on your own data.

**SLMs dey weak for:**

- Open-ended, multi-hop reasoning for big context.
- Broad world knowledge (dem never see plenty, and dem dey forget quick).

Best tori for local agents na: **make SLM orchestrate, make tools do di heavy work.** Di model no need to *know* your codebase — e need to know when to call `read_file` and `search_docs`. Dis one na di strong side of SLM.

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

**Microsoft Foundry Local** na light runtime wey go download, manage, and serve models complete for your machine. Di most important tins for us na say e get **OpenAI-compatible HTTP endpoint** — dis mean say OpenAI SDK and Microsoft Agent Framework's OpenAI client fit work wit am if na only `base_url` you change. Everything you learn about to build agents go fit transfer well; na only di endpoint go move from cloud go `localhost`.

Foundry Local also sabi choose di best model version for your hardware — CPU build, CUDA/GPU build, or NPU build — so you no need to optimise per machine by hand.

### Setup

Install Foundry Local (check di [documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) for your OS), then confirm say e dey work:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

After service don start, you get local OpenAI-compatible endpoint (typically `http://localhost:PORT/v1`). Di notebook go use `foundry-local-sdk` to download and load model and start di endpoint itself, then read the URL from SDK so you no go hard-code port.

## Qwen Function Calling: Why E Important

Agent na agent only if e fit call tools. Plenty SLMs fit chat but dem dey give wrong or bad tool calls. **Qwen** models dem train am for function calling and dem dey produce correct tool-call structures steady — na wetin dey transform local chat model to local *agent*.

Di flow na standard tool-calling loop wey you sabi, na only say e dey run on-device:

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

Documentation search na where local agents dey shine. Instead of to hope say SLM don memorise your framework docs, you fit embed docs inside **local vector database** and agent go fit find relevant parts whenever e need am.

We dey use **Chroma**, embedded vector store wey run inside process with no server to manage. Pipeline na full local: local embedding model → local vectors → local retrieval → local SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dis na the same Agentic RAG wey from Lesson 5 — only difference na say all components dey run for your machine.

## Local MCP Servers

[MCP](../11-agentic-protocols/README.md) na transport, no be cloud service. MCP server fit run as local process for `stdio`, e fit expose tools to your agent thru standard protocol. Dis means you fit use MCP servers wey dey grow — filesystem access, git operations, database queries — fully offline.

Security na different story from cloud, but no mean say e no get. Local MCP server dey run with your user permission, so scope wetin e fit access (project directory, no be your complete home folder) and treat outputs as input for validation.

## Hybrid Cloud-and-Local Patterns

Local-first no mean say na only local e go stay. Mature systems dey route based on sensitivity and difficulty:

| Situation | Where e dey run |
| --- | --- |
| Sensitive code / data, or offline | **Local SLM** |
| Simple, bounded task | **Local SLM** (cheap, fast) |
| Hard multi-hop reasoning on non-sensitive data | **Cloud model** |
| Everything, during an outage | **Local SLM** (graceful degradation) |

Dis one na di **model routing** idea from Lesson 16 — only difference be say one of "models" na your own machine. Strong design go fallback to local if cloud no dey, so agent quality go reduce small small but e no fail sharply.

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

Open [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) and work am. You go build **local engineering assistant** wey go run full time for your workstation and fit:

1. **Call tools** — through Qwen function calling using Foundry Local.
2. **Perform local file operations** — list and read files for project directory.
3. **Analyse code** — report basic metrics for source file.
4. **Search documentation** — local RAG for docs folder with Chroma.
5. **Use MCP** — connect to local MCP server (if no server configured e fit gracefully skip).

No cloud inference dey use any time.

### Walkthrough

Di assistant dey connect Foundry Local through OpenAI-compatible endpoint, so agent code almost the same like cloud lesson — na only client change:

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

Tools na normal Python functions wey dey scoped to project directory:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Note di sandbox check — even locally, tool wey fit read any path na risk. Notebook dey keep every tool scoped to one project root.

## Knowledge Check

Test your understanding before you start assignment.

**1. Give two strong reasons why you go run agent locally instead for cloud.**

<details>
<summary>Answer</summary>

Any two from: **privacy** (code and data no ever leave machine), **cost** (no per-token inference bill), and **offline capability** (fit work without network — for plane, secure facility, or outage). Sometimes rules/compliance no allow to send data out device, dat na why privacy reason dey important.
</details>

**2. How dem divide work between SLM and tools for local agent and why?**

<details>
<summary>Answer</summary>

Make SLM **orchestrate** (decide which tool to call and arguments) and make **tools do heavy work** (read files, find docs, compute results). SLMs strong for limited choices like tool selection but weak for broad knowledge and complex multi-hop reasoning, so tools fit make dem strong.
</details>

**3. Wetin make am possible to reuse cloud agent code wit Foundry Local?**

<details>
<summary>Answer</summary>

Foundry Local get **OpenAI-compatible HTTP endpoint**. OpenAI SDK and Agent Framework's OpenAI client fit work on am just by changing `base_url` (and using local placeholder API key). Every other thing for agent code remain.
</details>

**4. Why we dey use Qwen function-calling model instead of any SLM?**

<details>
<summary>Answer</summary>

Because agent must produce reliable, well-formed **tool calls**. Plenty SLMs fit chat but dem go produce wrong or inconsistent tool calls. Qwen models dem train am for function calling and dem produce consistent tool calls, na the one wey fit turn local chat model to working local agent.
</details>

**5. For local RAG pipeline, which components dey run for machine?**

<details>
<summary>Answer</summary>

All of dem: embedding model, vector database (Chroma on disk), retrieval step, and SLM. Documents dey embedded local, stored local, retrieved local, and reasoned by local model — no one part dey touch cloud.
</details>

**6. Local MCP server dey run for your machine. E mean say e dey safe for sure? Which protection you go still take?**

<details>
<summary>Answer</summary>

No. Local MCP server dey run wit your user permission, so e fit touch anything wey you fit touch. Limit am to wetin e need access (like one project folder no be your whole home folder) and treat outputs as inputs for validation before action.
</details>

**7. Describe one correct hybrid routing plan wey involve local model.**

<details>
<summary>Answer</summary>

Route sensitive or offline requests to local SLM; route simple bounded tasks to local SLM for speed and low cost; route hard multi-hop reasoning on non-sensitive data to cloud model; fallback to local SLM if cloud no dey so agent reduce quality small small but no fail. Dis na model routing (Lesson 16) wey get local machine as one model.
</details>

**8. Wetin be realistic minimum RAM to run local agent for dis lesson and wetin more RAM dey give you?**

<details>
<summary>Answer</summary>

Around **8 GB** na realistic minimum; 16 GB+ dey comfortable. More RAM mean say you fit run bigger, better models and fit keep more context for memory. GPU or NPU dey speed inference but no necessary — Foundry Local go pick CPU build if no accelerator dey.
</details>

## Assignment

Extend local engineering assistant to become **local documentation reviewer** for small project wey you choose (you fit use one of dis repo lesson folders if you want).

Your submission go:

1. **Index real docs/code folder** inside Chroma (at least five files).
2. **Add one `find_todos` tool** wey go scan project for `TODO`/`FIXME` comments and return dem wit file and line number — still dey keep the same sandbox check like `read_file`.
3. **Ask the agent three questions** wey go make am combine tools: one pure RAG question, one wey need make e read one specific file, and one wey need make e find TODOs.
4. **Measure am**: time each of the three answers and note dem for markdown cell. Talk whether the latency dey okay for how you want your workflow.

Then write small paragraph on **wetin you go move go cloud and wetin you go keep local** for this reviewer, and why. Them go assess you based on whether the local parts connect well and whether your hybrid reasoning correct — no be model quality dem dey check.

## Summary

For this lesson you build agent wey run complete for your own machine:

- **SLMs** dey trade big picture for privacy, cost, and offline work — and dem dey shine when dem **dey manage tools** instead make dem carry all the knowledge alone.
- **Foundry Local** dey serve models on-device behind one **OpenAI-compatible endpoint**, so your cloud agent code fit transfer with just one line change.
- **Qwen function-calling models** dey make local tool calling steady — and that one make local *agents* possible.
- **Local RAG** (Chroma) and **local MCP** dey give the agent power without comot for the machine.
- **Hybrid patterns** dey allow you route by sensitivity and difficulty, with local as better fallback.

This one complete the deployment journey: Lesson 16 scale agents up into Microsoft Foundry, and this lesson scale dem down to just one workstation. The next lesson go talk about how to keep deployed agents secure.

## Additional Resources

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local documentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry documentation</a>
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