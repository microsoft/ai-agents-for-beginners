# Deploying Scalable Agents wit Microsoft Foundry

![Deploying Scalable Agents](../../../translated_images/pcm/lesson-16-thumbnail.d78cace536bc5d50.webp)

Up to dis point for di course you don build agents wey dey run for your laptop, inside one notebook, wey `az login` and small small environment variables dey drive. Na di correct way be dis to learn. But e no be di correct way to run agent wey thousands customers dey depend on for 3 a.m.

Dis lesson na about di gap wey dey between "e dey work for my machine" and "e dey work well well, reliable and cheap, for production." We go close dat gap using **Microsoft Foundry** and **Microsoft Foundry Agent Service**, and we go do am by building real customer support agent wey get tools, retrieval, memory, evaluation, and monitoring.

## Introduction

Dis lesson go talk about:

- Di difference between **prototype agent** and **deployed agent**, and why di change dey mostly about everything *around* di model.
- **Deployment patterns** for agents: client-hosted, service-hosted (Hosted Agents), and workflow-orchestrated.
- Di **agent lifecycle** for Microsoft Foundry — create, version, deploy, evaluate, observe, retire.
- **Scaling strategies**: model routing, caching, concurrency, and stateless design.
- **Observability** wit OpenTelemetry and Foundry tracing.
- **Cost optimisation** through model selection, routing, and evaluation gates.
- **Enterprise considerations**: governance, human approval, and running MCP servers safely for production.

## Learning Goals

After you finish dis lesson, you go sabi how to:

- Choose di correct deployment pattern for one agent workload.
- Deploy agent to di Microsoft Foundry Agent Service so e fit get version, governance, and observability.
- Instrument agent for tracing and connect evaluation pipeline wey dey run before every release.
- Use model routing and caching to control latency and cost as you scale.
- Add human approval gate for actions wey get high risk and connect MCP server inside production-safe way.

## Prerequisites

Dis lesson dey assume say you don finish di earlier lessons and you sabi:

- Build agents with [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).
- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agent Memory](../13-agent-memory/README.md) (Lesson 13) and [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- [Observability and Evaluation](../10-ai-agents-production/README.md) (Lesson 10) — dis lesson just dey build directly on top.

You go also need:

- One **Azure subscription** and one **Microsoft Foundry project** wey get at least one deployed chat model.
- The **Azure CLI** authenticated (`az login`).
- Python 3.12+ and di packages wey dey di repository [`requirements.txt`](../../../requirements.txt).

## From Prototype to Production: Wetin Actually Change

Prototype agent and production agent get di same core loop — reason, call tools, respond. Wetin change na everything wey dey wrap dat loop. Di model fit be like 20% of production agent; di other 80% na di operational skeleton.

| Concern | Prototype | Production |
| --- | --- | --- |
| **Hosting** | E dey run inside your notebook | E dey run as hosted service, versioned and rolled out |
| **Identity** | Your `az login` token | Managed identity wit scoped RBAC |
| **State** | In-memory, e go lost if e restart | Externalised (thread store, memory service) |
| **Failure** | You dey see di traceback | Retries, fallbacks, dead-letter, alerts |
| **Cost** | "Na small cents" | Tracked per request, routed, cached, budgeted |
| **Quality** | You dey eyeball output | E dey evaluated automatically before every release |
| **Trust** | You dey approve every action | Policy + human-in-the-loop for risky actions |

Keep dis table for mind. Every section wey dey below na one from dis rows.

## Agent Deployment Patterns

Three patterns dey wey you go dey use, plenty time for combination.

Before you choose production runtime, compare [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choose Foundry prompt agent if model, instructions, and tools dey enough, or hosted agent if you need your own framework, state, middleware, or multi-agent orchestration. Prompt agent wey get Microsoft Copilot harness (preview) fit add managed multi-step file, tool, and skill work, but Microsoft no recommend dis preview for production workloads. Di harness na runtime choice for prompt agent, no be separate agent type.

### 1. Client-Hosted Agents

Di agent object dey inside *your* application process. Your code dey call di model provider directly; di reasoning loop dey run inside your service. Na wetin every previous lesson don do be dis.

- **Use am when** you need full control over di loop, custom middleware, or if you dey embed di agent inside existing backend.
- **Trade-off**: you go maintain scaling, state, and resilience by yourself.

### 2. Hosted Agents (Foundry Agent Service)

Pack your own agent code and framework inside container. Your code dey own di reasoning loop and orchestration; Foundry dey run di container and provide endpoint, identity, scaling, and observability. Dis one different from prompt agent, where Foundry still dey own orchestration.

- **Use am when** you need your own framework, state, middleware, or multi-agent orchestration wit Foundry-managed hosting.
- **Trade-off**: you still dey maintain your agent logic and dependencies, even though Foundry dey manage hosting.

### 3. Agent Workflows

Plenty agents (and tools) dey join as graph wit explicit control flow — sequential steps, branching, human approval nodes, and checkpoint wey fit pause and resume. Dis na Microsoft Agent Framework **Workflows** ability wey dem apply for deployment scale.

- **Use am when** single task dey span several specialised agents or e need approval step for middle.
- **Trade-off**: more moving parts; need orchestration-level observability.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## The Agent Lifecycle on Microsoft Foundry

Deploying agent no be one-time `push`. E be loop, e be like software release cycle because na wetin e be.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Di main idea, wey we carry come from [Lesson 10](../10-ai-agents-production/README.md): **offline evaluation na gate, no be afterthought.** New agent version no go ship if e no pass your evaluation thresholds. Online observability dey feed real-world failures back into your offline test set. Na di full loop be dat.

## Scaling Strategies

Scaling agent na different tin from scaling stateless web API, becos each request fit trigger many expensive model and tool calls. Four technique dey carry most load.

**Stateless request handling.** No keep per-user state for your process memory. Persist conversation threads for Foundry thread store or memory service so any instance fit handle any request. Na dat one dey allow you scale horizontally — add instances, no need sticky sessions.

**Model routing.** No every request need your most powerful (and most expensive) model. Route simple requests — intent classification, short factual answers — go small, fast model, keep large model for real reasoning. Foundry's **Model Router** fit do dis for you, or you fit build lightweight classifier yourself. You go build di DIY version for di lab.

**Response caching.** Many support questions na near-duplicate ("how I go reset my password?"). Cache answers to common questions, serve dem without making model call. Even small cache hit rate fit reduce cost and latency well well.

**Concurrency and backpressure.** Model providers get rate limits. Limit your concurrency, use retries with exponential backoff, and fail gracefully (queued "we dey on am" response better pass 500 error).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observability in Production

You no fit operate wetin you no fit see. As lesson 10 talk, Microsoft Agent Framework dey emit **OpenTelemetry** traces natively — every model call, tool call, and orchestration step turn to span. For production you export those spans go Microsoft Foundry (or any OTel-compatible backend) so you fit:

- Trace one customer complaint end-to-end across every model and tool call.
- Watch p50/p95 latency and cost per request over time.
- Alert on error-rate spikes and cost anomalies before your users (or your finance team) see am.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributes like `customer.tier` and `routed.model` na wetin fit turn wall of traces into answerable questions ("are enterprise customers dey routed to small model too much?").

## Cost Optimisation

Cost for production agents dey dominated by tokens. Three levels dey, ordered by impact:

1. **Right-size di model.** Small model wey pass your evaluation gate na usually cheaper pass large one wey also pass. Use evaluation to *prove* small model good enough instead of just choosing biggest model out of caution.
2. **Route by complexity.** Like I talk — pay for big-model only for requests wey need big model reasoning.
3. **Cache aggressively.** Di cheapest model call na di one wey you no make at all.

Evaluation gates and cost control na same discipline from two sides: evaluation dey tell you *quality floor*, routing and caching dey try keep your cost near dat floor.

## Enterprise Deployment Considerations

**Governance.** Hosted Agents inherit Foundry's RBAC, content safety, and audit logging. Give each agent managed identity with least privilege e need — read-only access to knowledge base, scoped access to ticketing API, nothing more.

**Human-in-the-loop.** Some actions too important to automate direct — like refund, delete account, escalate to legal team. Microsoft Agent Framework support **approval-required** tools: agent go suggest action, execution go pause, human fit approve or reject, workflow go resume. You see primitive for [Lesson 6](../06-building-trustworthy-agents/README.md); here na where you deploy am.

**MCP in production.** [MCP](../11-agentic-protocols/README.md) let your agent use external tools through standard interface. For production, treat every MCP server as untrusted boundary: pin server version, run am with scoped identity, validate outputs, and never expose secrets to am. MCP server na dependency, and dependencies dey patched, audited, and rate-limited.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Those three diagrams — development, deployment, runtime — na di same agent for three different life stages. Di lab wey dey follow go guide you build am.

## Hands-On Lab: Production-Ready Customer Support Agent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) and work am from start to finish. You go build **Contoso customer support agent** wit every production concern connect:

1. **Tool calling** — check order status and open support tickets.
2. **RAG** — answer policy questions from knowledge base (Azure AI Search, wit in-memory fallback so notebook fit run without Search resource).
3. **Memory** — remember customer across conversation turns.
4. **Model routing** — complexity classifier dey route each request to small or big model.
5. **Response caching** — repeat questions dey served from cache.
6. **Human approval** — refunds wey pass threshold go pause for human sign-off.
7. **Evaluation pipeline** — small offline test set dey score agent and act as release gate.
8. **Observability** — OpenTelemetry tracing around every request.

### Walkthrough

Notebook organize so every production concern na self-contained, runnable section. Di core na di routing-plus-caching request handler:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Di evaluation gate wey dey guard release look like dis:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Read every line — notebook keep primitives small so nothing dey hide behind framework call.

## Validating Deployed Agent wit Smoke Tests

Di evaluation gate wey I talk before dey run *offline* against your agent object. Once agent deploy as Hosted Agent, you need one more, cheap check: **deployed endpoint really dey answer?**

Deploying "successfully" just mean say control plane accept di definition — e no mean agent dey respond. Missing dependency, bad model routing, or expired connection fit cause green deployment wey no return anything. **Smoke test** fit catch dat one quick quick, on every deploy, no need full evaluation cost.

Dis repository get ready-to-use smoke-test pipeline wey build on top of [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) get prompts and assertions for Contoso support agent (grounded policy answers, order lookup, staying on-topic, and multi-turn thread continuity). Catalogs for other lessons' agents dey for di side — see [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) dey login wit Azure OIDC and e dey POST each prompt go agent Responses endpoint, if any assertion miss, e go fail di job.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Run am from di **Actions** tab once your agent don deploy, provide your Foundry project endpoint and agent name. Di federated identity need **Azure AI User** role for Foundry project scope. Think di layers as pyramid: smoke tests (fit reach and dey respond?) dey run for every deploy, offline evaluation (good enough to ship?) dey run before promotion, and online evaluation (how e dey for di wild?) dey run steady-steady.

## Knowledge Check

Test your understanding before you move go di assignment.

**1. Roughly how much of a production agent na "di model," and wetin be di rest?**

<details>
<summary>Answer</summary>

Di model na small part for di system — dem dey talk say e be like 20%. Di rest na operational skeleton: hosting and versioning, identity and RBAC, externalised state, failure handling, cost tracking, evaluation, and human-in-the-loop controls. To move go production na mostly to build everything *around* di reasoning loop.
</details>

**2. Wen you go choose Hosted Agent pass client-hosted agent?**

<details>
<summary>Answer</summary>

Choose hosted agent if you want keep your own framework and reasoning loop but make Foundry manage container hosting, endpoint, scaling, identity, and observability. You go still maintain your code and dependencies. Choose client-hosted if that code must dey for your own app process; choose prompt agent if you want make Foundry own orchestration too.
</details>

**3. Why scalable agent must dey stateless for im own process memory?**

<details>
<summary>Answer</summary>

So dat any instance fit handle any request, dis na wetin allow horizontal scaling without sticky sessions. Per-user conversation state dey externalised go thread store or memory service. If state dey process memory, you go lose am on restart and no go fit distribute load freely.
</details>

**4. Wetin model routing solve, and how e relate to evaluation?**

<details>
<summary>Answer</summary>

Routing dey send simple requests to small, cheap, fast model and dey keep big model for correct reasoning, dis one control latency and cost. E relate to evaluation because na evaluation dey *prove* say small model good enough for some requests — routing without evaluation na just guessing.
</details>

**5. Wetin be "evaluation gate" and where e dey lifecycle?**

<details>
<summary>Answer</summary>

Evaluation gate dey run offline test set for new agent version and e no go allow deployment unless pass rate pass threshold. E dey between "version" and "deploy" lifecycle, e make quality become condition before release, no be wetin you just check after shipping.
</details>

**6. Why MCP server for production suppose be untrusted boundary?**

<details>
<summary>Answer</summary>

Because na external dependency your agent dey call. You for pin version, run am wit scoped identity, check outputs, rate-limit am, and no ever expose secrets to am — same discipline like any third-party dependency. E outputs dey enter your agent reasoning, so unvalidated trust na security risk.
</details>

**7. Wetin single change usually get biggest impact for production agent cost, and why?**

<details>
<summary>Answer</summary>

Right-sizing di model — use smallest model wey still pass your evaluation gate. Tokens dey dominate cost, and small model wey meet quality bar dey almost always cheaper than big one. Caching and routing go reduce cost more, but choosing correct base model get di largest first-order effect.
</details>

**8. Wetin span attributes like `customer.tier` and `routed.model` dey do for observability?**

<details>
<summary>Answer</summary>

Dem dey change raw traces into answerable business questions. Without attributes, you get wall of spans; wit them, you fit ask "na small model enterprise customers dey routed too often?" or "which model handle our slowest requests?" Attributes na how you slice telemetry by important dimensions for your operation.
</details>

## Assignment

Take di customer support agent from di lab and make am strong for one particular scenario: **subscription billing support agent for SaaS company.**

Your submission suppose:

1. **Replace di tools** wit billing-relevant ones: `get_subscription_status`, `get_invoice`, and `issue_credit` (credits above $50 need human approval).
2. **Add three RAG documents** wey cover company refund policy, billing cycle, and cancellation policy.
3. **Extend evaluation set** to at least eight cases, including at least two wey *suppose* trigger human-approval path, and confirm your evaluation gate pass or fail correctly.
4. **Add one cost report**: after you run ten mixed queries go through the agent, show how many go small model, how many go big model, and how many dem serve from cache.

Write short paragraph (for markdown cell) wey explain which model-routing rule you choose and how you go validate am wit real traffic. No be only one correct answer — dem dey assess if production concerns dem connect well.

## Summary

For dis lesson you move agent from prototype to production wit Microsoft Foundry:

- Di jump to production na mostly about **operational skeleton** around di model — hosting, identity, state, failure handling, cost, quality, and trust.
- You learn di three **deployment patterns** — client-hosted, Hosted Agents, and Agent Workflows — and wen each fit.
- You waka through **agent lifecycle**, where offline **evaluation dey act as release gate** and online observability dey feed failures back into test set.
- You apply **scaling strategies** — stateless design, model routing, caching, and bounded concurrency — and connect dem to **cost optimisation**.
- You wire in **enterprise controls**: RBAC, human-in-the-loop approval, and production-safe MCP integration.
- You build **production-ready customer support agent** wey tie all these concerns together for runnable code.

Next lesson go take opposite journey: instead of scaling agents go cloud, you go bring dem *down* to one developer machine and run dem locally complete.

## Additional Resources

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Previous Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Next Lesson

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->