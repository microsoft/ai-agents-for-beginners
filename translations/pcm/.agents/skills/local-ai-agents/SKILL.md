---
name: local-ai-agents
license: MIT
description: 'Build local-first AI agents wey run full for developer workstation wit
  Microsoft Foundry Local and Qwen function-calling models. E cover Small Language
  Models (SLMs), the OpenAI-compatible local endpoint, sandboxed local tools, local
  RAG with Chroma, local MCP servers, hybrid cloud/local routing, and the privacy/cost/offline
  trade-offs. E base on Lesson 17 of AI Agents for Beginners. USE FOR: run agent local,
  offline agent, on-device agent, Foundry Local, Qwen function calling, local tool
  calling, local RAG, Chroma vector database, local MCP server, privacy-preserving
  agent, hybrid local and cloud agent, small language model agent, engineering assistant
  for my machine. DO NOT USE FOR: deploying agents for cloud at scale (use deploying-scalable-agents
  / Lesson 16), building your first agent concept (Lesson 01), Foundry (cloud) hosted
  agents, GPU cluster / server-side inference provisioning.'
---
# Di Tin Wey You Fit Use To Create Local AI Agents Wit Foundry Local and Qwen

> Dis na companion skill for [Lesson 17 – Creating Local AI Agents](../../../17-creating-local-ai-agents/README.md).
> Use am to help pesin wey dey learn build agent wey fit reason, call tools, and find
> documentation for dia own machine — no need cloud inference. Make every
> recommendation base for lesson content and di runnable notebook.

## When to Use Am

Activate dis skill when pesin wey dey learn want:
- Run agent **for inside di machine** for privacy, cost, or offline reason dem.
- Serve model locally wit **Foundry Local** and join am via OpenAI-compatible endpoint.
- Use **Qwen function-calling** model to make sure local tool calls dey correct.
- Add **local RAG** (Chroma) or **local MCP server**.
- Design **combination** local/cloud routing strategy.

## Di Main Idea

One SLM dey trade plenty knowledge for privacy, cost, and offline work. Di best
plan na: **make di SLM control everything and make di tools carry di heavy work.** Di
model no need to *know* di whole codebase — e suppose sabi wen to call
`read_file` and `search_docs`. Dis one dey play to SLM strength (limited decisions
like tool selection) and away from e weakness (plenty wide knowledge, long multi-hop
reasoning).

## Why Dis Specific Tools

- **Foundry Local** get **OpenAI-compatible HTTP endpoint**, so cloud agent code go just change `base_url` (and use local placeholder API key). E also dey auto-select best build (CPU/GPU/NPU) for di machine.
- **Qwen** models trained to call functions well and dey produce well-formed tool calls steady steady — dis one na wetin go turn local *chat* model to local *agent*.
- **Chroma** dey run inside machine and dey keep vectors for disk, so all di RAG process (embed → store → retrieve → reason) dey local.
- **MCP** na transport, no be cloud service: MCP server fit run locally for top of `stdio`.

## Wetin You Need Setup

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM na realistic minimum; GPU/NPU fit help but e no dey mandatory.

## Patterns Wey You Fit Copy

Make di learner see di notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandboxed tools**: every file tool go check paths and reject anything wey no dey inside one project root — even locally, tool go run under user own permissions.
- **Tool-calling loop**: register tools wit OpenAI tools schema, run tools wey dem request locally, give back results, repeat until final answer.
- **Local RAG**: put docs inside Chroma collection; `search_docs` go give top-k chunks.
- **Local MCP**: connect to local server for top of `stdio`; scope am to project directory and check e outputs.

## Hybrid Routing (local na one of di models)

| Situation | Where e dey run |
|-----------|---------------|
| Sensitive data / offline | Local SLM |
| Simple, limited task | Local SLM (cheap, fast) |
| Hard multi-hop reasoning on non-sensitive data | Cloud model |
| Cloud outage | Local SLM (graceful degradation) |

Dis mirror di model-routing idea from Lesson 16, wit di workstation as one
of di routes. Make designs wey fit comot go local so di agent go degrade for
quality instead make e fail comot sharp sharp.

## Guardrails for di assistant

- Make every file/tool operation dey inside one sandboxed project directory.
- No send code or data go cloud if di learner talk say e want privacy/offline — make di whole pipeline stay local.
- Set correct expectations for SLM quality; rely on tools and RAG instead of di model memorized knowledge.
- Note say Lesson 17 no get **Foundry Responses** endpoint at all, so di cloud smoke-test action no fit work — check by running di notebook local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->