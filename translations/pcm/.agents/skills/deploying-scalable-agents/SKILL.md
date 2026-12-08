---
name: deploying-scalable-agents
license: MIT
description: 'Carry working agent prototype go scalable, observable production deployment
  for Microsoft Foundry. E cover deployment patterns (client-hosted, hosted agents,
  agent workflows), agent lifecycle, model routing, response caching, evaluation gates,
  human-in-the-loop approval, observability with OpenTelemetry, cost optimisation,
  and smoke-testing deployed agents with the AI Smoke Test action. E dey based on
  Lesson 16 of AI Agents for Beginners. USE FOR: deploy agent to production, scale
  agent, Microsoft Foundry hosted agent, Foundry Agent Service, model routing, response
  caching, evaluation gate, release gate, human approval workflow, agent observability,
  agent tracing, agent cost optimisation, smoke test hosted agent, production customer
  support agent. DO NOT USE FOR: building your first agent (start with Lesson 01),
  running agents locally on-device (use local-ai-agents / Lesson 17), Azure infrastructure
  provisioning wey no relate to agents, non-Foundry deployment targets.'
---
# Deploying Agents Wey Fit Scale wit Microsoft Foundry

> Skill wey go wit [Lesson 16 – Deploying Agents Wey Fit Scale](../../../16-deploying-scalable-agents/README.md).
> Use am help learner move agent from prototype go scalable, observable
> production deployment. Make every recommendation follow wetin dey lesson and
> the notebook wey fit run; no make up Foundry APIs.

## Wetin Dey Trigger Am

Activate this skill when learner wan:
- Deploy agent to Microsoft Foundry as **hosted agent** and make am get versioning/observability.
- Choose between **client-hosted, hosted-agent, and agent-workflow** deployment patterns.
- Add **model routing**, **response caching**, or **bounded concurrency** to control latency and cost.
- Add **evaluation gate** so bad agent version no go ship.
- Add **human-in-the-loop approval** step for actions wey get high risk.
- Instrument agent with **OpenTelemetry** tracing for production observability.
- **Smoke-test** deployed agent as quick post-deploy gate.

## Main Way to Understand Am

Production agent na mostly the operational skeleton *around* the model (~80%),
no be the model itself. Link every recommendation to one of these concerns:

| Concern | Prototype → Production |
|---------|------------------------|
| Hosting | notebook → hosted service wey get version |
| Identity | your `az login` → managed identity + scoped RBAC |
| State | in-memory → externalised thread/memory store |
| Failure | traceback → retries, fallbacks, alerts |
| Cost | "small money" → tracked, routed, cached, budgeted |
| Quality | checking am by eye → automated evaluation gate |
| Trust | na you dey approve → policy + human-in-the-loop |

## Deployment Patterns (Choose One, or Mix Am)

1. **Client-hosted** — the reasoning loop dey run inside your process. You get full control; na you dey handle scaling/state.
2. **Hosted agent (Foundry Agent Service)** — Foundry dey host the loop, store threads, enforce RBAC/content safety, and show the agent for portal. You get less control, but much less operational work.
3. **Agent workflow** — put multiple agents/tools together inside graph wey get branching, approval nodes, and durable checkpoints.

## Lifecycle (the loop wey dey ship agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline evaluation na gate, no be something wey you go do later** — version no go ship
unless e pass the threshold. Online observability dey send real failures back
enter the offline test set.

## Ways to Scale and Control Cost (from most important)

1. **Choose model size well** — use the smallest model wey fit pass the evaluation gate.
2. **Route by complexity** — use small/fast model for simple requests, large model for real reasoning (DIY classifier or Foundry Model Router).
3. **Cache** — serve requests wey nearly be the same without calling model.
4. **Stateless design + bounded concurrency** — move state outside; retry with backoff.

## Important Patterns to Copy

Show learner these ones from the notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Request handler**: cache → route by complexity → trace span → run → cache.
- **Evaluation gate**: score offline test set; return `pass_rate >= threshold` and deploy only if e true.
- **Human approval**: `@tool(approval_mode="always_require")` for actions like big refunds.
- **Tracing**: put each request inside `tracer.start_as_current_span(...)` and set attributes like `routed.model`, `customer.id`.

## Smoke-testing Deployed Agent

After deploy, check say the endpoint dey really answer (deploy fit show green but e still
fit no respond). Use the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
action through [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
with the catalog wey dey [`tests/`](../../../tests/README.md). The runner go POST each
prompt go `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
and check the reply text. Use **Foundry Agent Consumer** for the agent, or
for the project if you get multiple agents. Request token for the Foundry audience.

Put the gates in order: **smoke test** (endpoint dey reachable/respond, every deploy) → **offline
evaluation** (quality good enough to ship, before promotion) → **online evaluation** (how
e dey perform for real world, all the time).

## Enterprise Controls

- **RBAC**: give every hosted agent managed identity wey get only the access wey e need.
- **MCP for production**: treat every MCP server as boundary wey you no trust — pin the version, limit its identity scope, validate outputs, rate-limit am, never expose secrets.

## Rules for the Assistant

- Prefer the canonical `FoundryChatClient(...)` + `provider.as_agent(...)` pattern wey dem use across the course.
- No promise live-Azure results wey you never verify; recommend the smoke-test workflow to confirm deployment.
- Make evaluation and cost advice connect: evaluation set the minimum quality, routing/caching help keep cost around that level.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->