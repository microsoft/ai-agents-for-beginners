---
name: deploying-scalable-agents
license: MIT
description: 'Take one working agent prototype go turn am to production deployment
  wey fit scale and get monitoring for Microsoft Foundry. E cover deployment patterns
  (client-hosted, hosted agents, agent workflows), agent lifecycle, model routing,
  response caching, evaluation gates, human-in-the-loop approval, observability with
  OpenTelemetry, cost optimisation, and smoke-testing deployed agents with the AI
  Smoke Test action. E dey based on Lesson 16 of AI Agents for Beginners. USE FOR:
  deploy one agent to production, scale one agent, Microsoft Foundry hosted agent,
  Foundry Agent Service, model routing, response caching, evaluation gate, release
  gate, human approval workflow, agent observability, agent tracing, agent cost optimisation,
  smoke test one hosted agent, production customer support agent. DO NOT USE FOR:
  building your first agent (start with Lesson 01), running agents locally on-device
  (use local-ai-agents / Lesson 17), Azure infrastructure provisioning wey no relate
  to agents, non-Foundry deployment targets.'
---
# Deploy Scalable Agents with Microsoft Foundry

> Skill wey dey support [Lesson 16 – Deploying Scalable Agents](../../../16-deploying-scalable-agents/README.md).
> Use am to help learner move agent from prototype go scalable, observable
> production deployment. Base every recommendation for lesson content and
> the runnable notebook; no make up Foundry APIs.

## When to use am

Activate this skill when learner wan:
- Deploy agent to Microsoft Foundry as one **hosted agent** and make am versioned/and observable.
- Choose between **client-hosted, hosted-agent, and agent-workflow** deployment patterns.
- Add **model routing**, **response caching**, or **bounded concurrency** to control latency and cost.
- Add one **evaluation gate** so bad agent version no go ship.
- Add one **human-in-the-loop approval** step for high-risk actions.
- Instrument agent with **OpenTelemetry** tracing for production observability.
- **Run smoke test on** deployed agent as quick post-deploy gate.

## Main way to think about am

Production agent na mostly the operational skeleton *wey dey around* the model (~80%),
no be the model itself. Connect every recommendation to one of these concerns:

| Concern | Prototype → Production |
|---------|------------------------|
| Hosting | notebook → versioned hosted service |
| Identity | your `az login` → managed identity + scoped RBAC |
| State | in-memory → externalised thread/memory store |
| Failure | traceback → retries, fallbacks, alerts |
| Cost | "a few cents" → tracked, routed, cached, budgeted |
| Quality | eyeballing → automated evaluation gate |
| Trust | you approve → policy + human-in-the-loop |

## Deployment patterns (choose one, or combine dem)

1. **Client-hosted** — the reasoning loop dey run for your process. You get maximum control; na you dey handle scaling/and state.
2. **Hosted agent (Foundry Agent Service)** — Foundry dey host the loop, store threads, enforce RBAC/and content safety, and show the agent for the portal. Less control, but far less operational work.
3. **Agent workflow** — plenty agents/and tools join together for graph with branches, approval nodes, and durable checkpoints.

## Lifecycle (the loop wey dey ship agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline evaluation na gate, e no be afterthought** — version no go ship
unless e pass the threshold. Online observability dey feed real failures back
inside the offline test set.

## Scaling and cost levers (for order of priority)

1. **Choose the right model size** — use the smallest model wey pass evaluation gate.
2. **Route based on complexity** — small/fast model for simple requests, large model for real reasoning (DIY classifier or Foundry Model Router).
3. **Cache** — handle near-duplicate requests without calling model.
4. **Stateless design + bounded concurrency** — move state outside; retry with backoff.

## Main patterns to copy

Point the learner to these examples from the notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Request handler**: cache → route by complexity → trace span → run → cache.
- **Evaluation gate**: score offline test set; return `pass_rate >= threshold` and deploy only if e be true.
- **Human approval**: `@tool(approval_mode="always_require")` for actions like large refunds.
- **Tracing**: wrap each request inside `tracer.start_as_current_span(...)` and set attributes like `routed.model`, `customer.id`.

## Smoke test for deployed agent

After deploy, check say endpoint dey really answer (even green deploy fit still dey
silent). Use the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
action through [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
wey get the catalog inside [`tests/`](../../../tests/README.md). The runner POSTs each
prompt go `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
and check the reply text. Use **Foundry Agent Consumer** for the agent, or
for the project if na multiple agents. Request token for the Foundry audience.

Arrange the gates like this: **smoke test** (reachable/and responding, for every deploy) → **offline
evaluation** (good enough to ship, before promotion) → **online evaluation** (how
e dey perform for real use, continuously).

## Enterprise controls

- **RBAC**: give every hosted agent managed identity with only the permissions e need.
- **MCP for production**: treat every MCP server as untrusted boundary — pin the version, limit its identity scope, validate outputs, rate-limit, and never expose secrets.

## Guardrails for the assistant

- Prefer the standard `FoundryChatClient(...)` + `provider.as_agent(...)` pattern wey dem use across the course.
- No promise live-Azure results wey you never verify; recommend the smoke-test workflow to confirm deployment.
- Keep evaluation and cost advice connected: evaluation set the minimum quality level, routing/and caching keep cost close to that level.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->