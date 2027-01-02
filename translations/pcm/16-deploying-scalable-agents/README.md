# Deploy Scaleble Agents wit Microsoft Foundry

![Deploy Scaleble Agents](../../../translated_images/pcm/lesson-16-thumbnail.d78cace536bc5d50.webp)

Up reach dis point for di course, you don build agents wey dey run for your laptop, inside notebook, and wey `az login` dey control am. Na so e suppose be for learning. But na no be di right way to run agent wey thousands of customers dey depend on for 3 a.m.

Dis lesson na about di gap between “e dey work for my machine” and “e dey work well and no cost too much for production.” We go close dat gap wit **Microsoft Foundry** and **Microsoft Foundry Agent Service**, and we go do am by building real customer support agent wey get tools, retrieval, memory, evaluation, and monitoring.

## Introduction

Dis lesson go cover:

- Di difference between **prototype agent** and **deployed agent**, and why di change mostly concern everything *wey surround* di model.
- **Deployment patterns** for agents: client-hosted, service-hosted (Hosted Agents), and workflow-orchestrated.
- Di **agent lifecycle** for Microsoft Foundry — create, version, deploy, evaluate, observe, retire.
- **Scaling strategies**: model routing, caching, concurrency, and stateless design.
- **Observability** wit OpenTelemetry and Foundry tracing.
- **Cost optimisation** through model selection, routing, and evaluation gates.
- **Enterprise matters**: governance, human approval, and how to run MCP servers safely for production.

## Wetin You Go Learn

After you finish dis lesson, you go sabi how to:

- Choose di correct deployment pattern for any agent workload.
- Deploy agent to Microsoft Foundry Agent Service so dem fit version, govern, and observe am.
- Set up tracing for agent and connect evaluation pipeline wey go run before every release.
- Use model routing and caching to control latency and cost as e scale.
- Add human approval gate for actions wey get high risk, and connect MCP server in production-safe way.

## Wetin You Need Beforehand

Dis lesson expect say you don finish di earlier lessons and you dey comfortable wit:

- Building agents wit [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).
- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agent Memory](../13-agent-memory/README.md) (Lesson 13) and [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- [Observability and Evaluation](../10-ai-agents-production/README.md) (Lesson 10) — dis lesson build directly on am.

You go still need:

- One **Azure subscription** and one **Microsoft Foundry project** wey get at least one chat model wey don deploy.
- Di **Azure CLI** wey don sign in to di project directory, wit **Foundry User** role for di project. Follow di [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ and di packages wey dey inside repository [`requirements.txt`](../../../requirements.txt).

One deployment and di policy data wey dey memory go do for di whole notebook. To try two routing tiers, set `AZURE_AI_SMALL_MODEL` and `AZURE_AI_LARGE_MODEL` to deployment names wey dey real for di same project, for example `gpt-6-luna` for di small tier and `gpt-5-mini` for di big tier. Check di [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) before you choose. If you wan use Azure AI Search, provide both `AZURE_SEARCH_SERVICE_ENDPOINT` and read-only query key inside `AZURE_SEARCH_API_KEY`. Di index wey dey now (`contoso-policies`, or `AZURE_SEARCH_INDEX_NAME`) must get policy text wey search fit find and return inside one retrievable `content` field. Di notebook dey query di index; e no dey create am or put data inside am.

## From Prototype Reach Production: Wetin Really Change

Prototype agent and production agent share di same main loop — reason, call tools, respond. Wetin change na everything wey dey around dat loop. Di model fit be only 20% of production agent; di other 80% na di operational skeleton.

| Matter | Prototype | Production |
| --- | --- | --- |
| **Hosting** | E dey run for your notebook | E dey run as hosted service, get version, and roll out |
| **Identity** | Your `az login` token | Managed identity wit RBAC wey get limited scope |
| **State** | E dey memory, and e go loss if you restart | Externalised (thread store, memory service) |
| **Failure** | You go see di traceback | Retries, fallbacks, dead-letter, alerts |
| **Cost** | “Na just small money” | Dem dey track each request, route am, cache am, and set budget for am |
| **Quality** | You dey check di output by eye | Dem dey evaluate am automatically before every release |
| **Trust** | Na you dey approve every action | Policy + human-in-the-loop for actions wey get risk |

Keep dis table for mind. Every section wey dey below connect to one of dis rows.

## Agent Deployment Patterns

You go use three patterns, and many times you go mix dem.

Before you choose production runtime, compare [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choose Foundry prompt agent if model, instructions, and tools don do; or choose hosted agent if you need your own framework, state, middleware, or multi-agent orchestration. Prompt agent wit Microsoft Copilot harness (preview) dey add managed multi-step work wit files, tools, and skills, but Microsoft no dey recommend dis preview for production workloads. Di harness na runtime choice for prompt agent, e no be separate agent type.

### 1. Client-Hosted Agents

Di agent object dey inside *your* application process. Your code dey call model provider directly; di reasoning loop dey run for your service. Na so every lesson before dis one don work.

- **Use am if** you need full control of di loop, custom middleware, or you dey put di agent inside backend wey already dey.
- **Trade-off**: na you go handle scaling, state, and resilience by yourself.

### 2. Hosted Agents (Foundry Agent Service)

Package your own agent code and framework inside container. Your code dey handle reasoning loop and orchestration; Foundry dey run di container and provide endpoint, identity, scaling, and observability. Dis no be like prompt agent, where Foundry still dey handle orchestration.

- **Use am if** you need your own framework, state, middleware, or multi-agent orchestration wit hosting wey Foundry dey manage.
- **Trade-off**: you still dey maintain your agent logic and dependencies, even though Foundry dey manage hosting.

### 3. Agent Workflows

Many agents (and tools) dey join together inside graph wit clear control flow — steps wey follow one another, branching, human approval nodes, and durable checkpoints wey fit pause and resume. Na Microsoft Agent Framework **Workflows** ability wey dem use for deployment scale.

- **Use am if** one task cover several agents wey specialise for different things, or e need approval step for di middle.
- **Trade-off**: more moving parts; e need observability for orchestration level.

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

Deploying agent no be something wey you do one time `push`. Na cycle, and e resemble software release cycle because na exactly wetin e be.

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

Di main idea, wey come from [Lesson 10](../10-ai-agents-production/README.md): **offline evaluation na gate, no be something to think about later.** New agent version no go ship unless e pass your evaluation thresholds. Online observability go then feed failures from real world back into your offline test set. Na so di whole cycle dey work.

## Scaling Strategies

Scaling agent no be like scaling stateless web API, because each request fit trigger plenty model and tool calls wey cost money. Four techniques dey handle most of di load.

**Handle request without state.** No keep state for each user inside your process memory. Save conversation threads for Foundry thread store or memory service so any instance fit handle any request. Na dis dey let you scale horizontally — add instances, no sticky sessions.

**Model routing.** No be every request need your most capable (and most expensive) model. Send simple requests — intent classification, short factual answers — to small, fast model, and keep di big model for real reasoning. Foundry **Model Router** fit do am for you, or you fit make simple classifier by yourself. You go build di DIY version for di lab.

**Response caching.** Plenty support questions nearly repeat each other (“how I fit reset my password?”). Cache answers to common questions and serve dem without calling di model at all. Even small cache hit rate fit cut cost and latency well.

**Concurrency and backpressure.** Model providers get rate limits. Limit your concurrency, use retries wit exponential backoff, and fail gracefully (queued “we dey handle am” response better pass 500).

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

You no fit operate wetin you no fit see. As Lesson 10 don explain, Microsoft Agent Framework dey send out **OpenTelemetry** traces natively — every model call, tool invocation, and orchestration step turn to span. For production, you export those spans to Microsoft Foundry (or any backend wey fit work wit OTel) so you fit:

- Trace one customer complaint from start reach finish across every model and tool call.
- Watch p50/p95 latency and cost for each request as time dey go.
- Alert when error rate rise sharp or cost no follow normal pattern before your users (or your finance team) notice am.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attributes like `customer.tier` and `routed.model` na dem dey turn plenty traces into questions wey you fit answer (“enterprise customers dey reach small model too often?”).

## Cost Optimisation

For production agents, tokens dey cause most of di cost. Three ways to control am, according to impact:

1. **Choose model size wey fit di job.** Small model wey pass your evaluation gate nearly always cost less pass big model wey pass too. Use evaluation to *show* say di small model dey good enough, instead of choosing di biggest model just because you dey fear say e no go do.
2. **Route based on complexity.** As we don talk — pay big-model price only for requests wey need big-model reasoning.
3. **Cache plenty.** Di model call wey cost least na di one wey you no make.

Evaluation gates and cost control na di same work wey you dey look from two angles: evaluation dey tell you di *quality minimum*, routing and caching dey keep you as close as possible to dat minimum *cost* .

## Wetin Enterprise Deployment Need

**Governance.** Hosted Agents dey inherit Foundry RBAC, content safety, and audit logging. Give each agent managed identity wit only di permission wey e need — read-only access to knowledge base, limited access to ticketing API, nothing else.

**Human-in-the-loop.** Some actions get too much consequence to automate completely — issuing refund, deleting account, or escalating matter to legal team. Microsoft Agent Framework dey support **approval-required** tools: agent go suggest di action, execution go pause, human go approve or reject am, and di workflow go continue. You don see di basic version for [Lesson 6](../06-building-trustworthy-agents/README.md); for here, you go deploy am.

**MCP for production.** [MCP](../11-agentic-protocols/README.md) dey let your agent use external tools through standard interface. For production, treat every MCP server as boundary wey you no trust: lock di server version, run am wit limited identity, check wetin e return, and no ever expose secrets to am. MCP server na dependency, and dem dey patch, audit, and rate-limit dependencies.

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

Those three diagrams — development, deployment, runtime — na di same agent for three stages of im life. Di lab wey follow go guide you as you build am.

## Hands-On Lab: Customer Support Agent Wey Ready for Production

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) and work through am from start to finish. You go put together **Contoso customer support agent** wey get every production matter connected:

1. **Tool calling** — check order status and open support tickets.
2. **RAG** — answer policy questions from knowledge base (Azure AI Search, wit in-memory fallback so notebook go run even if Search resource no dey).
3. **Memory** — remember customer as conversation dey continue.
4. **Model routing** — complexity classifier dey send each request to small or big model.
5. **Response caching** — repeated questions dey come from cache.
6. **Human approval** — every refund go pause for decision, and refund wey pass threshold go reach person to approve am.
7. **Evaluation pipeline** — small offline test set dey score di agent and act as release gate.
8. **Observability** — OpenTelemetry tracing around every request.

### Walkthrough

Dem arrange di notebook so every production matter dey inside section wey stand by itself and fit run. Di main part na request handler wey join routing and caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Di evaluation gate wey dey protect release look like dis:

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

Read every line — di notebook keep di basic parts small on purpose, so no framework call go hide anything.

## Checking Agent Wey Dem Don Deploy with Smoke Tests

The evaluation gate wey dey above dey run *offline* against your agent object. Once dem don deploy the agent as Hosted Agent, you need one more check wey even cheaper: **the deployed endpoint dey answer at all?**

Successful deployment only prove say the control plane accept the definition — e no prove say the agent dey respond. Missing dependency, wrong model routing, or expired connection fit make deployment show green but no return anything. A **smoke test** go catch am within seconds, for every deployment, without the cost of full evaluation.

This repository get ready-to-use smoke-test pipeline wey dem build with the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) get prompts and assertions for the Contoso support agent (answers wey policy support, order lookup, staying on-topic, and keeping continuity across multiple turns). Catalogs for agents from other lessons dey near am too — check [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) go sign in with Azure OIDC and POST each prompt to the agent's Responses endpoint, and fail the job if any assertion no pass.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Run am from the **Actions** tab once dem don deploy your agent, and provide your Foundry project endpoint and agent name. The federated identity dey call the endpoint without changing the agent: give am **Foundry Agent Consumer** for the agent, or for the project if you wan test multiple agents. Think of the layers like pyramid: smoke tests (endpoint dey reachable and e dey respond?) dey run for every deployment, offline evaluation (e good enough to ship?) dey run before promotion, and online evaluation (how e dey perform for real use?) dey run continuously.

## Knowledge Check

Test wetin you understand before you move go the assignment.

**1. About how much of production agent na “the model,” and wetin be the rest?**

<details>
<summary>Answer</summary>

The model na small part of the system — people dey often talk say na around 20%. The rest na the operational skeleton: hosting and versioning, identity and RBAC, state wey dey outside the system, failure handling, cost tracking, evaluation, and human-in-the-loop controls. Moving go production na mostly about building everything *around* the reasoning loop.
</details>

**2. When you go choose Hosted Agent instead of client-hosted agent?**

<details>
<summary>Answer</summary>

Choose hosted agent when you wan keep your own framework and reasoning loop while Foundry dey manage container hosting, the endpoint, scaling, identity, and observability. You still dey maintain your code and dependencies. Choose client-hosted when that code need stay inside your own application process; choose prompt agent when you wan make Foundry manage orchestration too.
</details>

**3. Why agent wey fit scale no suppose keep state for its own process memory?**

<details>
<summary>Answer</summary>

So any instance fit handle any request, and na this dey allow horizontal scaling without sticky sessions. Per-user conversation state dey kept outside, for thread store or memory service. If state dey inside process memory, you go lose am when e restart and you no go fit distribute load anyhow.
</details>

**4. Wetin model routing dey solve, and how e connect with evaluation?**

<details>
<summary>Answer</summary>

Routing dey send simple requests go small, cheap, fast model and keep the big model for real reasoning, so e fit control both latency and cost. E connect with evaluation because na evaluation dey *prove* say the small model good enough for one type of requests — routing without evaluation na guesswork.
</details>

**5. Wetin be “evaluation gate” and where e dey for the lifecycle?**

<details>
<summary>Answer</summary>

Evaluation gate dey run offline test set against new agent version and block deployment unless the pass rate reach the required threshold. E dey between “version” and “deploy” for the lifecycle, so quality na condition for release instead of something wey you check after shipping.
</details>

**6. Why you suppose treat MCP server like untrusted boundary for production?**

<details>
<summary>Answer</summary>

Because na external dependency wey your agent dey call. You suppose pin its version, run am with scoped identity, validate its outputs, rate-limit am, and never expose secrets give am — na the same care wey you go use for any third-party dependency. Its outputs dey enter your agent's reasoning, so trusting am without validation na security risk.
</details>

**7. Which one change dey usually get the biggest effect on production agent cost, and why?**

<details>
<summary>Answer</summary>

Choose model size wey fit the need — use the smallest model wey still pass your evaluation gate. Tokens dey drive most of the cost, and smaller model wey meet the quality bar almost always cost less than bigger one. Caching and routing go reduce cost more, but choosing the right base model get the biggest first effect.
</details>

**8. Wetin span attributes like `customer.tier` and `routed.model` dey do for observability?**

<details>
<summary>Answer</summary>

Dem turn raw traces into business questions wey you fit answer. Without attributes, na plenty spans you go see; with dem, you fit ask “dem dey route enterprise customers go the small model too often?” or “which model dey handle our slowest requests?” Attributes na how you fit break down telemetry by the things wey matter to your operation.
</details>

## Assignment

Take the customer support agent from the lab and make am strong for one specific situation: **subscription billing support agent for SaaS company.**

Wetin you submit suppose:

1. **Change the tools** to ones wey relate to billing: `get_subscription_status`, `get_invoice`, and `issue_credit` (credits above $50 need human approval).
2. **Add three RAG documents** wey cover the company refund policy, billing cycle, and cancellation policy.
3. **Extend the evaluation set** make e get at least eight cases, including at least two wey *suppose* trigger the human-approval path, and confirm say your evaluation gate dey pass or fail correctly.
4. **Add one cost report**: after you run ten mixed queries through the agent, print how many go to the small model, how many go to the big model, and how many cache serve.

Write one short paragraph (inside markdown cell) wey explain which model-routing rule you choose and how you go validate am with real traffic. No single correct answer dey — dem dey assess whether the production concerns connect together well.

## Summary

For this lesson, you move agent from prototype go production with Microsoft Foundry:

- The move to production na mostly about the **operational skeleton** around the model — hosting, identity, state, failure handling, cost, quality, and trust.
- You learn the three **deployment patterns** — client-hosted, Hosted Agents, and Agent Workflows — and when each one fit.
- You follow the **agent lifecycle**, where offline **evaluation dey act as release gate** and online observability dey send failures back into the test set.
- You apply **scaling strategies** — stateless design, model routing, caching, and bounded concurrency — and connect dem to **cost optimisation**.
- You put in **enterprise controls**: RBAC, human-in-the-loop approval, and MCP integration wey safe for production.
- You build **customer support agent wey ready for production** wey join all these concerns together inside code wey you fit run.

The next lesson go take the opposite journey: instead of making agents scale up into cloud, you go bring dem *down* go one developer machine and run dem completely locally.

## Extra Resources

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## You ready to ship?

You don see the operational skeleton around production agent: deployment patterns, evaluation gates, observability, cost controls, and enterprise safeguards. Lessons 17 and 18 go continue this course with local agents and agent security. If you want separate end-to-end production journey wey bring these practices together on one agent, check:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dem design am make you follow am in order, using one example: **Developer Onboarding agent**. E dey take that agent through the full lifecycle:

- **Design**, then **build** with Microsoft Agent Framework.
- **Evaluate** inside Microsoft Foundry, using the same release-gate idea wey you use for this lesson.
- **Deploy** as hosted agent and prepare am for production: governance, memory, toolbox over MCP, and A2A.

The course connect the production concerns wey this lesson cover through the full lifecycle of one agent.

## Previous Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Next Lesson

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->