---
name: local-ai-agents
license: MIT
description: 'Build AI agent wey dey work local-first, make dem run completely for
  developer workstation wit Microsoft Foundry Local and Qwen function-calling models.
  E cover Small Language Models (SLMs), local endpoint wey OpenAI fit use, local tools
  wey dey sandbox, local RAG wit Chroma, local MCP servers, hybrid cloud/local routing,
  and the privacy/cost/offline trade-offs. E dey based on Lesson 17 of AI Agents for
  Beginners. USE FOR: run agent locally, offline agent, on-device agent, Foundry Local,
  Qwen function calling, local tool calling, local RAG, Chroma vector database, local
  MCP server, privacy-preserving agent, hybrid local and cloud agent, small language
  model agent, engineering assistant for my machine. DO NOT USE FOR: deploy agents
  to cloud for plenty people to use (use deploying-scalable-agents / Lesson 16), build
  your first agent concept (Lesson 01), Foundry (cloud) hosted agents, GPU cluster
  / server-side inference provisioning.'
---
# How to Create Local AI Agents with Foundry Local and Qwen

> Skill wey go with [Lesson 17 – How to Create Local AI Agents](../../../17-creating-local-ai-agents/README.md).
> Use am help learner build agent wey dey reason, call tools, and search
> documentation all by demself for their own machine — no cloud inference. Make every
> recommendation follow wetin dey inside the lesson and the runnable notebook.

## When to Use Am

Use this skill when learner wan:
- Run agent **fully for the device** because of privacy, cost, or when dem dey offline.
- Run model locally with **Foundry Local** and connect am through the OpenAI-compatible endpoint.
- Use **Qwen model wey fit call functions** to make reliable local tool calls.
- Add **local RAG** (Chroma) or **local MCP server**.
- Plan **hybrid** local/and cloud routing strategy.

## Main way to think about am

SLM gives up wide knowledge for privacy, lower cost, and offline use. The best
strategy na: **make the SLM coordinate the work and make tools do the heavy lifting.** The
model no need to *know* the codebase — e need know when to call
`read_file` and `search_docs`. Na there SLM strong pass (decisions wey get clear limits
like choosing tool) and avoid wetin e no too sabi (wide knowledge, long reasoning wey jump through many steps
reasoning).

## Why these particular parts

- **Foundry Local** provides **OpenAI-compatible HTTP endpoint**, so na to change only `base_url` (and use local placeholder API key for the cloud agent code to work. E still dey choose the best build automatically)for the machine. (CPU/GPU/NPU) for the machine.
- **Qwen** models train am for function calling, and dem dey produce well-formed tool calls steadily — na this one dey turn local *chat* model into local *agent*.
- **Chroma** dey run inside the process and store vectors for disk, so the whole RAG pipeline (embed → store → retrieve → reason) go remain local.
- **MCP** na transport, no be cloud service: MCP server fit run locally through `stdio`.

## Wetin you need to set am up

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

~8 GB RAM na realistic minimum; GPU/or NPU go help but e no be compulsory.

## Main patterns to repeat

Show the learner the notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Tools wey dey sandbox**: every file tool dey resolve paths and reject anything wey dey outside one project root — even locally, tool dey use the user permissions.
- **Tool-calling loop**: register tools with the OpenAI tools schema, run the tools wey dem request locally, send the results back, and repeat until you get final answer.
- **Local RAG**: upsert docs into Chroma collection; `search_docs` e dey return top-k chunks.
- **Local MCP**: connect to local server through `stdio`; limit am to one project directory and check wetin e return.

## Hybrid routing (local as one of the models)

| Situation | Where e dey run |
|-----------|---------------|
| Sensitive data / offline | Local SLM |
| Simple task wey get clear limits | Local SLM (cheap, fast) |
| Hard multi-hop reasoning on data wey no sensitive | Cloud model |
| Cloud outage | Local SLM (e go still work, but with lower quality) |

This dey follow the model-routing idea from Lesson 16, with the workstation as one
of the routes. Prefer designs wey fit fall back to local, so the agent go lose some
quality instead of failing completely.

## Safety rules for the assistant

- Make every file/tool operation stay inside sandboxed project directory.
- No send code or data to cloud when the learner say privacy na the goal/or dem need work offline — keep the whole pipeline local.
- Set realistic expectations for SLM quality; make tools and RAG do more work instead of relying on wetin the model don memorise.
- Note say Lesson 17 no get **any** Foundry Responses endpoint, so the cloud smoke-test action no apply — check am by running the notebook locally.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->