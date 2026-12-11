# Deploy Scalable Agents wit Microsoft Foundry

![Deploy Scalable Agents](../../../translated_images/pcm/lesson-16-thumbnail.d78cace536bc5d50.webp)

Reach dis point for di course, you don build agents wey dey run for your laptop, inside notebook, and `az login` plus small number of environment variables. Na correct way to learn be dat. But e no be correct way to run agent wey thousands of customers depend on for 3 a.m.

Dis lesson dey about di gap between "e dey work for my machine" and "e dey work well and no cost too much for production." We go close dat gap wit **Microsoft Foundry** and **Microsoft Foundry Agent Service**, and we go do am by building real customer support agent wey get tools, retrieval, memory, evaluation, and monitoring.

## Introduction

Dis lesson go cover:

- Di difference between **prototype agent** and **deployed agent**, and why di change mostly concern everything *wey dey around* di model.
- **Deployment patterns** for agents: client-hosted, service-hosted (Hosted Agents), and workflow-orchestrated.
- Di **agent lifecycle** for Microsoft Foundry — create, version, deploy, evaluate, observe, retire.
- **Scaling strategies**: model routing, caching, concurrency, and stateless design.
- **Observability** wit OpenTelemetry and Foundry tracing.
- **Cost optimisation** through model selection, routing, and evaluation gates.
- **Enterprise considerations**: governance, human approval, and how to run MCP servers safely for production.

## Learning Goals

After you finish dis lesson, you go sabi how to:

- Choose di correct deployment pattern for any agent workload.
- Deploy agent to Microsoft Foundry Agent Service so dem fit version, govern, and observe am.
- Instrument agent for tracing and connect evaluation pipeline wey go run before every release.
- Use model routing and caching to control latency and cost as e scale.
- Add human approval gate for high-risk actions and connect MCP server in production-safe way.

## Prerequisites

Dis lesson assume say you don finish di earlier lessons and you dey comfortable wit:

- Building agents wit di [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).
- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agent Memory](../13-agent-memory/README.md) (Lesson 13) and [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- [Observability and Evaluation](../10-ai-agents-production/README.md) (Lesson 10) — dis lesson build directly on top am.

You go also need:

- An **Azure subscription** and **Microsoft Foundry project** wey get at least one deployed chat model.
- Di **Azure CLI** wey don sign in to di project directory, wit **Foundry User** for di project. Follow di [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ and di packages wey dey for di repository [`requirements.txt`](../../../requirements.txt).

One deployment and di in-memory policy data dey enough for di whole notebook. If you wan try two routing tiers, set `AZURE_AI_SMALL_MODEL` and `AZURE_AI_LARGE_MODEL` to real deployment names for di same project. If you wan use Azure AI Search, provide both `AZURE_SEARCH_SERVICE_ENDPOINT` and read-only query key for `AZURE_SEARCH_API_KEY`. Di existing index (`contoso-policies`, or `AZURE_SEARCH_INDEX_NAME`) must get policy text wey people fit search and return am for retrievable `content` field. Di notebook dey query di index; e no dey create or fill am.

## From Prototype to Production: Wetin Really Change

Prototype agent and production agent dey use di same core loop — reason, call tools, respond. Wetin change na everything wey dey around dat loop. Di model maybe na 20% of production agent; di other 80% na di operational skeleton.

| Concern | Prototype | Production |
| --- | --- | --- |
| **Hosting** | E dey run for your notebook | E dey run as hosted service, with versioning and gradual rollout |
| **Identity** | Your `az login` token | Managed identity wit RBAC wey get limited scope |
| **State** | E dey memory, and e go disappear when dem restart am | Moved outside (thread store, memory service) |
| **Failure** | You go see di traceback | Retries, fallbacks, dead-letter, alerts |
| **Cost** | "Na only small change" | Dem track am per request, route am, cache am, and set budget for am |
| **Quality** | You dey check di output yourself | Dem dey evaluate am automatically before every release |
| **Trust** | You dey approve every action | Policy + human-in-the-loop for risky actions |

Keep dis table for mind. Each section wey follow match one row for here.

## Agent Deployment Patterns

You go use three patterns, plenty times together.

Before you choose production runtime, compare [Microsoft agent types at a glance for Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choose Foundry prompt agent when model, instructions, and tools dey enough, or hosted agent when you need your own framework, state, middleware, or multi-agent orchestration. Prompt agent wit Microsoft Copilot harness (preview) dey add managed multi-step file, tool, and skill work, but Microsoft no dey recommend dis preview for production workloads. Di harness na runtime choice for prompt agent, e no be separate agent type.

### 1. Client-Hosted Agents

Di agent object dey inside *your* application process. Your code dey call model provider directly; di reasoning loop dey run for your service. Na wetin all di lessons before don do.

- **Use am when** you need full control over di loop, custom middleware, or you dey put di agent inside backend wey already dey exist.
- **Trade-off**: na you go handle scaling, state, and resilience yourself.

### 2. Hosted Agents (Foundry Agent Service)

Package your own agent code and framework inside container. Your code dey handle di reasoning loop and orchestration; Foundry dey run di container and provide di endpoint, identity, scaling, and observability. Dis one dey different from prompt agent, where Foundry dey also handle orchestration.

- **Use am when** you need your own framework, state, middleware, or multi-agent orchestration wit Foundry-managed hosting.
- **Trade-off**: you still dey maintain your agent logic and dependencies, even though Foundry dey manage hosting.

### 3. Agent Workflows

Several agents (and tools) dey join together for graph wit clear control flow — steps one after another, branching, human approval points, and durable checkpoints wey fit pause and continue later. Na Microsoft Agent Framework **Workflows** capability wey dem apply for deployment scale.

- **Use am when** one task dey pass through several specialised agents or need approval step for di middle.
- **Trade-off**: more moving parts; e need orchestration-level observability.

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

## Di Agent Lifecycle for Microsoft Foundry

Deploying agent no be one-time `push`. Na loop, and e dey resemble software release cycle because na exactly wetin e be.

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

Di main idea, wey carry over from [Lesson 10](../10-ai-agents-production/README.md): **offline evaluation na gate, no be afterthought.** New agent version no go ship unless e pass your evaluation thresholds. Online observability go then send real-world failures back to your offline test set. Na di whole loop be dat.

## Scaling Strategies

Scaling agent dey different from scaling stateless web API, because each request fit trigger several model and tool calls wey cost plenty. Four techniques dey handle most of di work.

**Stateless request handling.** No keep user state for your process memory. Save conversation threads for Foundry thread store or memory service so any instance fit handle any request. Na dis one dey let you scale horizontally — add instances, no sticky sessions.

**Model routing.** No be every request need your most capable (and most expensive) model. Send simple requests — intent classification, short factual answers — to small, fast model, and keep large model for real reasoning. Foundry **Model Router** fit do am for you, or you fit build small classifier yourself. You go build di DIY version for di lab.

**Response caching.** Plenty support questions dey almost the same ("how I go reset my password?"). Cache answers to common questions and serve dem without calling model at all. Even small cache hit rate fit cut cost and latency well well.

**Concurrency and backpressure.** Model providers get rate limits. Limit your concurrency, use retries wit exponential backoff, and fail gracefully (queued "we dey handle am" response better pass 500).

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

## Observability for Production

You no fit manage wetin you no fit see. As Lesson 10 explain, Microsoft Agent Framework dey produce **OpenTelemetry** traces by default — every model call, tool invocation, and orchestration step turn to span. For production, export those spans to Microsoft Foundry (or any OTel-compatible backend) so you fit:

- Trace one customer complaint from start to finish across every model and tool call.
- Monitor p50/p95 latency and cost per request as time dey go.
- Set alert for error-rate spikes and cost anomalies before your users (or your finance team) notice dem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributes like `customer.tier` and `routed.model` na dem dey turn plenty traces into questions wey you fit answer ("enterprise customers dey get sent to small model too often?").

## Cost Optimisation

Tokens na the main thing wey dey drive cost for production agents. Three ways to manage am, from biggest impact to smallest:

1. **Choose model wey fit di job.** Small model wey pass your evaluation gate almost always cost less pass large model wey also pass. Use evaluation to *prove* say small model dey good enough, instead of choosing biggest model just because you dey worry.
2. **Route by complexity.** As we talk before — pay large-model prices only for requests wey need large-model reasoning.
3. **Cache well well.** Di cheapest model call na di one wey you no make.

Evaluation gates and cost control na di same way of working, just from two sides: evaluation dey tell you di *quality floor*, routing and caching dey keep you as close as possible to di *cost* of dat floor.

## Enterprise Deployment Considerations

**Governance.** Hosted Agents dey inherit Foundry RBAC, content safety, and audit logging. Give each agent managed identity wit only di permissions wey e need — read-only access to knowledge base, limited access to ticketing API, nothing more.

**Human-in-the-loop.** Some actions get too much consequence to automate completely — issuing refund, deleting account, sending matter to legal team. Microsoft Agent Framework dey support **approval-required** tools: agent go suggest di action, execution go pause, human go approve or reject am, and workflow go continue. You don see di basic idea for [Lesson 6](../06-building-trustworthy-agents/README.md); for here, you go deploy am.

**MCP for production.** [MCP](../11-agentic-protocols/README.md) dey let your agent use external tools through standard interface. For production, treat every MCP server as boundary wey you no trust: lock di server version, run am wit identity wey get limited scope, validate wetin e return, and no ever show am secrets. MCP server na dependency, and dem dey patch, audit, and rate-limit dependencies.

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

Those three diagrams — development, deployment, runtime — show di same agent for three stages of e life. Di lab wey follow go guide you to build am.

## Hands-On Lab: Production-Ready Customer Support Agent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) and work through am from start to finish. You go put together **Contoso customer support agent** wey get every production concern connected:

1. **Tool calling** — check order status and open support tickets.
2. **RAG** — answer policy questions from knowledge base (Azure AI Search, wit in-memory fallback so di notebook fit run without Search resource).
3. **Memory** — remember di customer throughout di conversation.
4. **Model routing** — complexity classifier dey send each request to small or large model.
5. **Response caching** — repeated questions dey come from cache.
6. **Human approval** — refunds wey pass set limit go pause for human approval.
7. **Evaluation pipeline** — small offline test set dey score di agent and act as release gate.
8. **Observability** — OpenTelemetry tracing around every request.

### Walkthrough

Dem organise di notebook so each production concern get its own section wey fit run by itself. Di main part na di request handler wey join routing and caching:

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

Na so di evaluation gate wey protect release dey look:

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

Read every line — di notebook keep di basic parts deliberately small so no framework call go hide anything.

## Validate Deployed Agent wit Smoke Tests

Di evaluation gate above dey run *offline* against your agent object. Once you deploy di agent as Hosted Agent, you need one more check wey even cheaper: **di deployed endpoint dey really answer?**

To deploy "successfully" only show say control plane accept the definition — e no prove say agent dey respond. If dependency miss, model routing no correct, or connection don expire, deployment fit show green but e no return anything. A **smoke test** go catch am in seconds for every deploy, without the cost of full evaluation.

This repository get ready-to-use smoke-test pipeline wey dem build on top the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) get prompts and assertions for the Contoso support agent (policy answers wey get ground, order lookup, staying on-topic, and multi-turn thread continuity). Catalogs for agents from other lessons dey near am too — see [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) go log in with Azure OIDC and POST each prompt to the agent Responses endpoint, then fail the job if any assertion miss.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Run am from the **Actions** tab once you don deploy your agent, and provide your Foundry project endpoint and agent name. The federated identity go call the endpoint without changing the agent: give am **Foundry Agent Consumer** for the agent, or for the project if you wan test plenty agents. Think of the layers like pyramid: smoke tests (e dey reachable and dey respond?) dey run for every deploy, offline evaluation (e good enough to ship?) dey run before promotion, and online evaluation (how e dey perform for real world?) dey run continuously.

## Knowledge Check

Test wetin you understand before you move go the assignment.

**1. About how much of production agent na "the model," and wetin be the rest?**

<details>
<summary>Answer</summary>

The model na small part of the system — dem often talk say na around 20%. The rest na the operational skeleton: hosting and versioning, identity and RBAC, externalised state, failure handling, cost tracking, evaluation, and human-in-the-loop controls. Moving go production mostly mean building everything *around* the reasoning loop.
</details>

**2. When you go choose Hosted Agent instead of client-hosted agent?**

<details>
<summary>Answer</summary>

Choose hosted agent when you wan keep your own framework and reasoning loop, while Foundry dey manage container hosting, the endpoint, scaling, identity, and observability. You still dey maintain your code and dependencies. Choose client-hosted when the code need to stay inside your own application process; choose prompt agent when you wan make Foundry manage orchestration too.
</details>

**3. Why scalable agent must be stateless inside its own process memory?**

<details>
<summary>Answer</summary>

So any instance fit handle any request, and na this dey allow horizontal scaling without sticky sessions. Per-user conversation state dey externalised to thread store or memory service. If state dey inside process memory, you go lose am when restart happen, and you no fit distribute load freely.
</details>

**4. Wetin model routing dey solve, and how e connect with evaluation?**

<details>
<summary>Answer</summary>

Routing dey send simple requests go small, cheap, fast model and reserve the large model for real reasoning, so e dey control both latency and cost. E connect with evaluation because evaluation na wetin *prove* say the small model good enough for one class of requests — routing without evaluation na guesswork.
</details>

**5. Wetin be "evaluation gate" and where e dey sit for the lifecycle?**

<details>
<summary>Answer</summary>

Evaluation gate dey run offline test set against new agent version and block deployment unless the pass rate reach the threshold. E dey between "version" and "deploy" for the lifecycle, so quality become condition for release instead of something wey you check after shipping.
</details>

**6. Why you suppose treat MCP server as untrusted boundary for production?**

<details>
<summary>Answer</summary>

Because e be external dependency wey your agent dey call. You suppose pin the version, run am with scoped identity, validate wetin e return, rate-limit am, and never show am secrets — na the same discipline wey you use for any third-party dependency. Wetin e return enter your agent reasoning, so trusting am without validation na security risk.
</details>

**7. Which one change dey usually get the biggest effect on production agent cost, and why?**

<details>
<summary>Answer</summary>

Choose model wey match the need — use the smallest model wey still pass your evaluation gate. Tokens dey cause most of the cost, and smaller model wey meet the quality bar almost always cost less than bigger one. Caching and routing go reduce cost more, but choosing the correct base model get the biggest first-order effect.
</details>

**8. Wetin span attributes like `customer.tier` and `routed.model` dey do for observability?**

<details>
<summary>Answer</summary>

Dem turn raw traces into business questions wey you fit answer. Without attributes, you get wall of spans; with them, you fit ask "dem dey route enterprise customers go the small model too often?" or "which model dey handle our slowest requests?" Attributes na how you dey slice telemetry by the dimensions wey matter to your operation.
</details>

## Assignment

Take the customer support agent from the lab and make am strong for one specific situation: **SaaS company subscription billing support agent.**

Your submission suppose:

1. **Replace the tools** with ones wey fit billing: `get_subscription_status`, `get_invoice`, and `issue_credit` (credits wey pass $50 need human approval).
2. **Add three RAG documents** wey cover the company refund policy, billing cycle, and cancellation policy.
3. **Extend the evaluation set** reach at least eight cases, including at least two wey *suppose* trigger the human-approval path, then confirm say your evaluation gate dey pass or fail correctly.
4. **Add one cost report**: after you run ten mixed queries through the agent, print how many go to the small model, how many go to the large model, and how many come from cache.

Write one short paragraph (inside a markdown cell) wey explain which model-routing rule you choose and how you go validate am with real traffic. No be one answer only — dem dey assess whether the production concerns dey work together well.

## Summary

For this lesson, you move agent from prototype go production with Microsoft Foundry:

- The main part of moving go production na mostly the **operational skeleton** around the model — hosting, identity, state, failure handling, cost, quality, and trust.
- You learn the three **deployment patterns** — client-hosted, Hosted Agents, and Agent Workflows — and when each one fit.
- You go through the **agent lifecycle**, where offline **evaluation dey act as release gate** and online observability dey feed failures back into the test set.
- You use **scaling strategies** — stateless design, model routing, caching, and bounded concurrency — and connect them to **cost optimisation**.
- You set up **enterprise controls**: RBAC, human-in-the-loop approval, and MCP integration wey safe for production.
- You build **production-ready customer support agent** wey join all these concerns together inside runnable code.

The next lesson go take the opposite journey: instead of scaling agents up into the cloud, you go bring them *down* go one developer machine and run them fully local.

## Additional Resources

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## You ready to ship?

You don see the operational skeleton around production agent: deployment patterns, evaluation gates, observability, cost controls, and enterprise safeguards. Lessons 17 and 18 go continue this course with local agents and agent security. If you want another end-to-end production journey wey join these practices together for one agent, explore:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dem design am to follow am in order, using one example: **Developer Onboarding agent**. E go take that agent through the full lifecycle:

- **Design**, then **build** with Microsoft Agent Framework.
- **Evaluate** inside Microsoft Foundry, using the same release-gate idea wey you use for this lesson.
- **Deploy** as hosted agent and prepare am for production: governance, memory, toolbox over MCP, and A2A.

The course connect the production concerns wey we cover here through the full lifecycle of one agent.

## Previous Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Next Lesson

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->