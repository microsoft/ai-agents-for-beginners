# How to Create Local AI Agents Using Microsoft Foundry Local and Qwen

![How to Create Local AI Agents](../../../translated_images/pcm/lesson-17-thumbnail.f86434c595a408fc.webp)

The lesson before dis scale agents *up* go cloud. This one bring dem *down* come one machine. By the time you finish, you go get engineering assistant wey dey work, wey fit reason, call tools, read your files, and search your documentation — **without making even one cloud inference call.**

Why you go want am? Na three reasons wey dey come up plenty for real engineering work:

- **Privacy.** The code and documents no dey ever comot from the machine. No prompt, no snippet, no customer data go cross the network boundary.
- **Cost.** Local inference no get bill per token. You fit dey try things all day, and na only electricity you go pay for.
- **Offline.** For plane, secure place, or when network no dey work, the agent go still work.

The catch be say you dey change frontier cloud model for **Small Language Model (SLM)** wey dey run for your CPU, GPU, or NPU. This lesson na about building agents wey *good* inside that limit, no be to pretend say the limit no dey.

## Introduction

This lesson go cover:

- **Small Language Models (SLMs)** — wetin dem be, wetin dem dey do well, and wetin dem no dey do well.
- **Microsoft Foundry Local** — runtime wey dey download and serve models for your device through **OpenAI-compatible API**.
- **Qwen function-calling models** — SLMs wey dey produce tool calls wey reliable, wey make local *agents* (no be just local chat) possible.
- **Local tools, local RAG, and local MCP** — how to give the agent ability without cloud.
- **Hybrid patterns** — when to keep things local and when to use cloud.

## Learning Goals

After you finish this lesson, you go sabi how to:

- Explain the trade-offs of SLMs and choose local-agent use cases wey fit.
- Serve Qwen model locally with Foundry Local and connect to am through OpenAI-compatible endpoint.
- Build tool-calling agent wey dey run completely for your workstation.
- Add local RAG on top your own documents using local vector database (Chroma).
- Connect the agent to local MCP server and reason about hybrid local/cloud designs.

## Prerequisites

This lesson assume say you don complete the earlier lessons and you dey comfortable with:

- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- The [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).

You go also need:

- Developer workstation. **8 GB RAM na realistic minimum**; 16 GB+ go comfortable. GPU or NPU go help but no be must.
- **Microsoft Foundry Local** don install (see setup section below).
- Python 3.12+ and the packages for repository [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`, and `chromadb` for this lesson.

## Small Language Models: The Right Tool for Local Work

Frontier cloud model get hundreds of billions of parameters and data centre behind am. SLM get small billions of parameters and e need fit inside your laptop RAM. That difference set clear expectations.

**SLMs dey do well for:**

- Tasks wey get clear structure and limit — classification, extraction, and summarisation of document wey you know.
- **Tool calling** — decide which function to call and the arguments to use.
- Fast, cheap, private testing with your own data.

**SLMs no too strong for:**

- Open-ended, multi-hop reasoning across plenty context.
- General world knowledge (dem don see less things, and dem forget more).

So the winning strategy for local agents be: **make the SLM coordinate the work, and make tools do the heavy lifting.** The model no need to *know* your codebase — e just need to know when to call `read_file` and `search_docs`. This use wetin SLM dey good at.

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

**Microsoft Foundry Local** na lightweight runtime wey dey download, manage, and serve models completely for your machine. The most important feature for us be say e dey provide **OpenAI-compatible HTTP endpoint** — this mean say OpenAI SDK and Microsoft Agent Framework OpenAI client fit work with am if you only change `base_url`. Everything wey you learn about building agents still apply directly; na only the endpoint move from cloud go `localhost`.

Foundry Local also dey automatically choose the best model build for your hardware — CPU build, CUDA/GPU build, or NPU build — so you no need to hand-optimise am for every machine.

### Setup

Install Foundry Local (check the [documentation](https://learn.microsoft.com/azure/foundry-local/get-started) for your OS), then confirm say e dey work:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Once the service dey run, you get local, OpenAI-compatible endpoint (usually `http://localhost:PORT/v1`). The notebook dey use the `foundry-local-sdk` to download and load the model and start the endpoint itself, then e dey read the URL from the SDK, so you no need to hard-code the port.

## Qwen Function Calling: Why E Matter

Agent no be agent unless e fit call tools. Plenty SLMs fit chat but dem dey produce tool calls wey no reliable and get bad format. **Qwen** models train for function calling, and dem dey produce well-formed tool-call structures steady — na this one dey turn local chat model to local *agent*.

The flow na the standard tool-calling loop wey you don sabi, but e dey run for the device:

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

Na for documentation search local agents dey show their value. Instead of hoping say SLM don memorise your framework docs, you fit embed the docs inside **local vector database** and make the agent retrieve the relevant chunks whenever e need dem.

We dey use **Chroma**, embedded vector store wey dey run inside the process and no server dey required to manage. The whole pipeline dey local: local embedding model → local vectors → local retrieval → local SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Na the same Agentic RAG pattern from Lesson 5 — the only change be say every component dey run for your machine.

## Local MCP Servers

[MCP](../11-agentic-protocols/README.md) na transport, e no be cloud service. MCP server fit run as local process for `stdio`, and e go expose tools to your agent through the standard protocol. This one let you reuse the MCP server ecosystem wey dey grow — filesystem access, git operations, database queries — completely offline.

The security matter different from cloud, but e still dey: local MCP server still dey run with your user permissions, so limit wetin e fit touch (project directory, no be your whole home folder) and treat wetin e return as input wey you need validate.

## Hybrid Cloud-and-Local Patterns

Local-first no mean say na local only. Mature systems dey choose where to run things based on sensitivity and how difficult dem be:

| Situation | Where e dey run |
| --- | --- |
| Sensitive code / data, or offline | **Local SLM** |
| Simple task with clear limits | **Local SLM** (cheap, fast) |
| Hard multi-hop reasoning on non-sensitive data | **Cloud model** |
| Everything, when outage happen | **Local SLM** (graceful degradation) |

This be like the **model routing** idea from Lesson 16 — but now one of the "models" na your own machine. Strong design dey switch to local when cloud no dey available, so the agent dey work less well instead of failing completely.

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
3. **Analyse code** — report basic measurements about source file.
4. **Search documentation** — local RAG over docs folder with Chroma.
5. **Use MCP** — connect to local MCP server (and skip am properly if none dey configured).

E no go use cloud inference at any time.

### Walkthrough

The assistant dey connect to Foundry Local through OpenAI-compatible endpoint, so the agent code dey look almost the same as the cloud lessons — na only the client change:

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

The tools na ordinary Python functions wey get limit to project directory:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Notice the sandbox check — even for local machine, tool wey dey read any path fit cause wahala. The notebook dey limit every tool to one project root.

## Knowledge Check

Test wetin you sabi before you move to the assignment.

**1. Give two clear reasons why you go run agent locally instead of for cloud.**

<details>
<summary>Ansa</summary>

Any two of these: **privacy** (code and data no dey ever comot from the machine), **cost** (no inference bill per token), and **offline capability** (e dey work without network — for plane, secure place, or during outage). Rules and compliance requirements wey no allow data comot from device na common reason for privacy.
</details>

**2. How we recommend say SLM and its tools share work for local agent, and why?**

<details>
<summary>Ansa</summary>

Make SLM **coordinate the work** (decide which tool to call and the arguments to use) and make **tools do the heavy lifting** (read files, retrieve docs, calculate results). SLMs dey good at decisions with clear limits, like choosing tools, but dem no too strong at broad knowledge and long multi-hop reasoning. So using tools dey play to their strengths.
</details>

**3. Wetin make am possible to reuse cloud agent code with Foundry Local?**

<details>
<summary>Ansa</summary>

Foundry Local dey provide **OpenAI-compatible HTTP endpoint**. OpenAI SDK and the Agent Framework OpenAI client fit work with am if you change only `base_url` (and use local placeholder API key). Everything else about the agent code remain the same.
</details>

**4. Why we dey specifically use Qwen function-calling model instead of any SLM?**

<details>
<summary>Ansa</summary>

Because agent must produce **tool calls** wey reliable and get correct format. Plenty SLMs fit chat but dem dey produce tool-call structures wey get bad format or no consistent. Qwen models train for function calling and dey produce tool calls wey consistent, and na this one dey turn local chat model to local agent wey dey work.
</details>

**5. For local RAG pipeline, which parts dey run for the machine?**

<details>
<summary>Ansa</summary>

All of dem: embedding model, vector database (Chroma, for disk), retrieval step, and SLM. Dem dey embed documents locally, store dem locally, retrieve dem locally, and local model dey reason with dem — no part touch cloud.
</details>

**6. Local MCP server dey run for your machine. This mean say e safe automatically? Which precaution you still need take?**

<details>
<summary>Ansa</summary>

No. Local MCP server dey run with your user permissions, so e fit touch anything wey you fit touch. Limit am to wetin e need (for example, one project directory instead of your whole home folder) and treat wetin e return as input to validate before you act on am.
</details>

**7. Describe sensible hybrid routing rule wey include local model.**

<details>
<summary>Ansa</summary>

Send sensitive or offline requests to local SLM; send simple tasks with clear limits to local SLM for speed and lower cost; send difficult multi-hop reasoning on non-sensitive data to cloud model; and switch to local SLM if cloud no dey available, so agent go work less well instead of failing. This na model routing (Lesson 16) wey local machine be one of the models.
</details>

**8. Wetin be realistic minimum RAM for running the local agent for this lesson, and wetin more RAM go give you?**

<details>
<summary>Ansa</summary>

Around **8 GB** na realistic minimum; 16 GB+ go comfortable. More RAM go let you run bigger models wey get more ability and keep more context for memory. GPU or NPU go make inference faster but no be must — Foundry Local go choose CPU build if accelerator no dey available.
</details>

## Assignment

Make the local engineering assistant become **local documentation reviewer** for small project wey you choose (you fit use one lesson folder for this repo if you like).

Wetin you submit suppose:

1. **Put one real docs/code folder inside Chroma index** (at least five files).
2. **Add one `find_todos` tool** wey go scan the project for `TODO`/`FIXME` comments and return them with file and line number — while e still dey use the same sandbox check as `read_file`.
3. **Ask the agent three questions** wey go make am combine tools: one pure RAG question, one wey need am to read one particular file, and one wey need am to find TODOs.
4. **Measure am**: check how long each of the three responses take, and write them down for one markdown cell. Talk about whether the time wey dem take dey okay for the kind work wey you wan do.

Then write one short paragraph about **wetin you go move go cloud and wetin you go keep for local** for this reviewer, and why. Dem go assess whether the local components connect together well and whether your hybrid reasoning make sense — no be model quality.

## Summary

For this lesson, you build one agent wey dey run completely for your own machine:

- **SLMs** give up breadth for privacy, cost, and offline operation — and dem dey shine when dem **coordinate tools** instead of carrying all the knowledge by demself.
- **Foundry Local** dey serve models for the device through one **OpenAI-compatible endpoint**, so your cloud agent code go work with just one-line change.
- **Qwen function-calling models** make local tool calling reliable — and so local *agents* — possible.
- **Local RAG** (Chroma) and **local MCP** give the agent ability without e need to leave the machine.
- **Hybrid patterns** make you fit route by sensitivity and difficulty, while local dey serve as fallback wey still work well.

This complete the deployment journey: Lesson 16 scale agents up go Microsoft Foundry, and this lesson scale them down go one workstation. The next lesson go talk about how to keep deployed agents secure.

## Extra Resources

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local documentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen function calling documentation</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vector database</a>

## Lesson Wey Don Pass

[Deploying Scalable Agents](../16-deploying-scalable-agents/README.md)

## Next Lesson

[Securing AI Agents](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->