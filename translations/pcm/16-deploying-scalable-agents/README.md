# How to Deploy Agents Wey Fit Scale with Microsoft Foundry

![Agents Wey Fit Scale](../../../translated_images/pcm/lesson-16-thumbnail.d78cace536bc5d50.webp)

Up reach this point for the course, you don build agents wey dey run for your laptop, inside notebook, and `az login` plus small number of environment variables dey control am. Na correct way to learn be that. But e no be correct way to run agent wey thousands of customers depend on am for 3 a.m.

This lesson na about the gap between "e dey work for my machine" and "e dey work well and no cost too much for production." We go close that gap with **Microsoft Foundry** and **Microsoft Foundry Agent Service**, as we build real customer support agent wey get tools, retrieval, memory, evaluation, and monitoring.

## Introduction

This lesson go cover:

- The difference between **prototype agent** and **deployed agent**, and why the change mostly concern everything *wey surround* the model.
- **Deployment patterns** for agents: client-hosted, service-hosted (Hosted Agents), and workflow-orchestrated.
- The **agent lifecycle** for Microsoft Foundry — create, version, deploy, evaluate, observe, retire.
- **Scaling strategies**: model routing, caching, concurrency, and stateless design.
- **Observability** with OpenTelemetry and Foundry tracing.
- **Cost optimisation** through model selection, routing, and evaluation gates.
- **Enterprise considerations**: governance, human approval, and how to run MCP servers safely for production.

## Wetin You Go Learn

After you finish this lesson, you go sabi how to:

- Choose the correct deployment pattern for the agent workload wey you get.
- Deploy agent to Microsoft Foundry Agent Service so e get version control, governance, and observability.
- Instrument agent for tracing and connect evaluation pipeline wey go run before every release.
- Use model routing and caching to control latency and cost when e dey scale.
- Add human approval gate for high-risk actions and connect MCP server in production-safe way.

## Wetin You Need Before You Start

This lesson expect say you don finish the earlier lessons and you dey comfortable with:

- Building agents with the [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).
- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agent Memory](../13-agent-memory/README.md) (Lesson 13) and [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- [Observability and Evaluation](../10-ai-agents-production/README.md) (Lesson 10) — this lesson build directly on top of am.

You go also need:

- **Azure subscription** and **Microsoft Foundry project** wey get at least one deployed chat model.
- **Azure CLI** wey don sign in to the project's directory, with **Foundry User** role for the project. Follow the [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ and the packages wey dey inside repository [`requirements.txt`](../../../requirements.txt).

One deployment and the in-memory policy data go do for the whole notebook. If you wan test two routing tiers, set `AZURE_AI_SMALL_MODEL` and `AZURE_AI_LARGE_MODEL` to deployment names wey really dey for the same project. For optional Azure AI Search, provide both `AZURE_SEARCH_SERVICE_ENDPOINT` and read-only query key for `AZURE_SEARCH_API_KEY`. The existing index (`contoso-policies`, or `AZURE_SEARCH_INDEX_NAME`) must get policy text wey people fit search, and return am inside a retrievable `content` field. The notebook dey query the index; e no dey create or put data inside am.

## From Prototype to Production: Wetin Really Change

Prototype agent and production agent get the same main loop — reason, call tools, respond. Wetin change na everything wey surround that loop. The model fit make up maybe 20% of production agent; the other 80% na the operational framework.

| Matter | Prototype | Production |
| --- | --- | --- |
| **Hosting** | E dey run for your notebook | E dey run as hosted service, with version control and rollout |
| **Identity** | Your `az login` token | Managed identity with scoped RBAC |
| **State** | In-memory, e dey lost when restart happen | Externalised (thread store, memory service) |
| **Failure** | You dey see the traceback | Retries, fallbacks, dead-letter, alerts |
| **Cost** | "Na few cents" | Dem dey track am for each request, route am, cache am, and set budget |
| **Quality** | You dey check the output yourself | Dem dey evaluate am automatically before every release |
| **Trust** | You dey approve every action | Policy + human-in-the-loop for risky actions |

Keep this table for mind. Every section wey follow connect to one of these rows.

## Agent Deployment Patterns

You go use three patterns, and plenty times you go combine dem.

Before you choose production runtime, compare [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choose Foundry prompt agent if model, instructions, and tools go do, or hosted agent if you need your own framework, state, middleware, or multi-agent orchestration. Prompt agent with Microsoft Copilot harness (preview) add managed multi-step file, tool, and skill work, but Microsoft no dey recommend this preview for production workloads. The harness na runtime choice for prompt agent, e no be separate agent type.

### 1. Client-Hosted Agents

The agent object dey inside *your* application process. Your code dey call the model provider directly; the reasoning loop dey run for your service. Na so all the previous lessons do am.

- **Use am when** you need full control over the loop, custom middleware, or you dey put the agent inside existing backend.
- **Trade-off**: na you go manage scaling, state, and resilience yourself.

### 2. Hosted Agents (Foundry Agent Service)

Package your own agent code and framework inside container. Your code dey manage the reasoning loop and orchestration; Foundry dey run the container and provide endpoint, identity, scaling, and observability. E different from prompt agent, where Foundry dey also manage orchestration.

- **Use am when** you need your own framework, state, middleware, or multi-agent orchestration with hosting wey Foundry dey manage.
- **Trade-off**: you still need maintain your agent logic and dependencies, even though na Foundry dey manage the hosting.

### 3. Agent Workflows

Dem dey arrange multiple agents (and tools) inside graph with clear control flow — steps wey follow one another, branches, human approval nodes, and durable checkpoints wey fit pause and continue later. Na Microsoft Agent Framework **Workflows** ability wey dem use at deployment scale.

- **Use am when** one task pass through several specialised agents or need approval step for the middle.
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

## The Agent Lifecycle for Microsoft Foundry

Deploying agent no be one-time `push`. Na loop, and e dey look like software release cycle because na exactly wetin e be.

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

The main idea, wey we carry from [Lesson 10](../10-ai-agents-production/README.md): **offline evaluation na gate, no be afterthought.** New agent version no go ship unless e pass your evaluation thresholds. Online observability go then send real-world failures back to your offline test set. Na the whole loop be that.

## Strategies to Make Am Scale

Scaling agent different from scaling stateless web API, because each request fit cause several expensive model and tool calls. Four techniques dey do most of the work.

**Handle requests without state.** No keep per-user state for your process memory. Save conversation threads for Foundry thread store or memory service so any instance fit handle any request. Na this one dey let you scale horizontally — add instances, no sticky sessions.

**Model routing.** No be every request need your most capable (and most expensive) model. Send simple requests — intent classification, short factual answers — to small, fast model, and keep the large model for real reasoning. Foundry's **Model Router** fit do this for you, or you fit build simple classifier yourself. You go build the DIY version for the lab.

**Response caching.** Plenty support questions dey almost the same ("how I go reset my password?"). Cache answers for common questions and serve dem without calling the model at all. Even small cache hit rate fit reduce cost and latency well.

**Concurrency and backpressure.** Model providers get rate limits. Put limit on your concurrency, use retries with exponential backoff, and fail gently (queued "we dey work on am" response better pass 500).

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

You no fit manage wetin you no fit see. As we discuss for Lesson 10, Microsoft Agent Framework dey emit **OpenTelemetry** traces by default — every model call, tool invocation, and orchestration step go become span. For production, you go export those spans to Microsoft Foundry (or any OTel-compatible backend) so you fit:

- Trace one customer complaint from beginning to end, across every model and tool call.
- Watch p50/p95 latency and cost for each request as time dey pass.
- Get alert for error-rate increase and strange cost before your users (or finance team) notice am.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributes like `customer.tier` and `routed.model` na wetin turn plenty traces into questions wey you fit answer ("enterprise customers dey get sent to the small model too often?").

## How to Reduce Cost

Tokens na the main thing wey dey drive cost for production agents. Three ways to control am, from biggest effect to smallest:

1. **Choose model wey fit the job.** Small model wey pass your evaluation gate almost always cost less than large model wey also pass. Use evaluation to *prove* say small model dey good enough instead of choosing the biggest model because you dey fear.
2. **Route according to complexity.** As we talk above — pay large-model price only for requests wey need large-model reasoning.
3. **Cache plenty.** The model call wey cost the least na the one wey you no make at all.

Evaluation gates and cost control na the same discipline wey you dey look from two sides: evaluation tell you the *minimum quality*, routing and caching keep you as close as possible to the *cost* of that minimum.

## Things to Consider for Enterprise Deployment

**Governance.** Hosted Agents inherit Foundry's RBAC, content safety, and audit logging. Give each agent managed identity with only the permissions wey e need — read-only access to knowledge base, limited access to ticketing API, nothing else.

**Human-in-the-loop.** Some actions get too much consequence to automate straight — issue refund, delete account, send matter to legal team. Microsoft Agent Framework support **approval-required** tools: agent suggest the action, execution pause, human approve or reject am, and the workflow continue. You see the basic part for [Lesson 6](../06-building-trustworthy-agents/README.md); here you go deploy am.

**MCP for production.** [MCP](../11-agentic-protocols/README.md) let your agent use external tools through standard interface. For production, treat every MCP server as boundary wey you no trust: lock the server version, run am with limited identity, check the output, and no ever show am secrets. MCP server na dependency, and people dey patch, audit, and rate-limit dependencies.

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

Those three diagrams — development, deployment, runtime — na the same agent for three stages of its life. The lab wey follow go show you how to build am.

## Hands-On Lab: Build Customer Support Agent Wey Ready for Production

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) and follow am from start reach end. You go put together **Contoso customer support agent** with every production concern connected:

1. **Tool calling** — check order status and open support tickets.
2. **RAG** — answer policy questions from knowledge base (Azure AI Search, with in-memory fallback so notebook fit run without Search resource).
3. **Memory** — remember the customer across different turns of conversation.
4. **Model routing** — complexity classifier send each request to small or large model.
5. **Response caching** — serve repeated questions from cache.
6. **Human approval** — refunds wey pass a threshold go pause for human approval.
7. **Evaluation pipeline** — small offline test set score the agent and act as release gate.
8. **Observability** — OpenTelemetry tracing around every request.

### Walkthrough

Dem arrange the notebook so every production concern get its own section wey fit run. The main part na the request handler wey combine routing and caching:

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

This na how the evaluation gate wey protect release go look:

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

Read every line — the notebook keep the basic parts deliberately small so no framework call go hide anything.

## How to Check Deployed Agent with Smoke Tests

The evaluation gate above dey run *offline* against your agent object. After you deploy the agent as Hosted Agent, you need one more check wey cost even less: **the deployed endpoint really dey answer?**

Deploy am "successfully" na only proof say control plane don accept the definition — e no prove say agent dey respond. Missing dependency, bad model routing, or expired connection fit make deployment show green but e no return anything. **Smoke test** dey catch this within seconds, for every deploy, without the cost of full evaluation.

This repository get smoke-test pipeline wey you fit use straight away, built on the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) get prompts and assertions for the Contoso support agent (correct answers wey policy back up, order lookup, staying on-topic, and continuity across multi-turn threads). Catalogs for agents from other lessons dey beside am — see [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) dey log in with Azure OIDC and POST each prompt to the agent Responses endpoint, then fail the job if any assertion no pass.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Run am from the **Actions** tab once you don deploy your agent, and provide your Foundry project endpoint and agent name. The federated identity dey call the endpoint without changing the agent: give am **Foundry Agent Consumer** permission for the agent, or for the project if you wan test plenty agents. Think of the layers like pyramid: smoke tests (e dey reachable and respond?) run for every deploy, offline evaluation (e good reach to ship?) run before promotion, and online evaluation (how e dey perform for real world?) run continuously.

## Knowledge Check

Test wetin you understand before you move go the assignment.

**1. Roughly, how much of a production agent na "the model," and wetin be the rest?**

<details>
<summary>Answer</summary>

The model na small part of the system — people often talk say na around 20%. The rest na the operational skeleton: hosting and versioning, identity and RBAC, externalised state, failure handling, cost tracking, evaluation, and human-in-the-loop controls. Moving go production mostly mean say you build everything *around* the reasoning loop.
</details>

**2. When you go choose Hosted Agent instead of client-hosted agent?**

<details>
<summary>Answer</summary>

Choose hosted agent when you wan keep your own framework and reasoning loop while Foundry dey manage container hosting, endpoint, scaling, identity, and observability. You still dey maintain your code and dependencies. Choose client-hosted when that code need stay inside your own application process; choose prompt agent when you wan make Foundry manage orchestration too.
</details>

**3. Why scalable agent suppose be stateless inside the memory of its own process?**

<details>
<summary>Answer</summary>

So any instance fit handle any request, and na that one dey allow horizontal scaling without sticky sessions. Per-user conversation state dey externalised to thread store or memory service. If state dey inside process memory, you go lose am when e restart and you no go fit share load freely.
</details>

**4. Wetin model routing dey solve, and how e connect with evaluation?**

<details>
<summary>Answer</summary>

Routing dey send simple requests go small, cheap, fast model and save the big model for real reasoning, so e fit control both latency and cost. E connect with evaluation because na evaluation dey *prove* say the small model good reach for one type of requests — routing without evaluation na guesswork.
</details>

**5. Wetin be "evaluation gate" and where e dey inside the lifecycle?**

<details>
<summary>Answer</summary>

Evaluation gate dey run offline test set against new agent version and block deployment unless the pass rate reach the threshold. E dey between "version" and "deploy" for the lifecycle, so quality go be condition for release instead of something wey you check after shipping.
</details>

**6. Why you suppose treat MCP server as boundary wey you no trust for production?**

<details>
<summary>Answer</summary>

Because na external dependency wey your agent dey call. You suppose pin its version, run am with scoped identity, validate its outputs, rate-limit am, and never show am secrets — na the same discipline wey you use for any third-party dependency. Its outputs dey enter your agent reasoning, so trust wey you no validate na security risk.
</details>

**7. Which one change dey usually get the biggest effect on production agent cost, and why?**

<details>
<summary>Answer</summary>

Choose model wey size fit — use the smallest model wey still pass your evaluation gate. Tokens dey drive most of the cost, and smaller model wey meet the quality bar almost always cost less than bigger one. Caching and routing fit reduce cost more, but choosing the correct base model get the biggest first-order effect.
</details>

**8. Wetin span attributes like `customer.tier` and `routed.model` dey do for observability?**

<details>
<summary>Answer</summary>

Dem dey turn raw traces into business questions wey you fit answer. Without attributes, you get plenty spans wey no get clear meaning; with dem, you fit ask "enterprise customers dey get routed to the small model too often?" or "which model dey handle our slowest requests?" Attributes na how you fit break telemetry down by the things wey matter to your operation.
</details>

## Assignment

Take the customer support agent from the lab and make am ready for one specific scenario: **subscription billing support agent for SaaS company.**

Wetin you submit suppose:

1. **Replace the tools** with ones wey concern billing: `get_subscription_status`, `get_invoice`, and `issue_credit` (credits wey pass $50 need human approval).
2. **Add three RAG documents** wey cover the company refund policy, billing cycle, and cancellation policy.
3. **Extend the evaluation set** reach at least eight cases, including at least two wey *suppose* trigger the human-approval path, and confirm say your evaluation gate dey pass or fail correctly.
4. **Add one cost report**: after you run ten mixed queries through the agent, print how many go to the small model, how many go to the large model, and how many come from cache.

Write one short paragraph (inside a markdown cell) wey explain which model-routing rule you choose and how you go validate am with real traffic. No be only one answer dey correct — dem dey assess whether you connect the production concerns together in a sensible way.

## Summary

For this lesson you move agent from prototype go production with Microsoft Foundry:

- The move go production mostly concern the **operational skeleton** around the model — hosting, identity, state, failure handling, cost, quality, and trust.
- You learn the three **deployment patterns** — client-hosted, Hosted Agents, and Agent Workflows — and when each one dey make sense.
- You follow the **agent lifecycle**, where offline **evaluation dey act as release gate** and online observability dey feed failures back into the test set.
- You apply **scaling strategies** — stateless design, model routing, caching, and bounded concurrency — and connect dem to **cost optimisation**.
- You add **enterprise controls**: RBAC, human-in-the-loop approval, and MCP integration wey safe for production.
- You build **customer support agent wey ready for production** and connect all these concerns together inside code wey you fit run.

The next lesson go take the opposite journey: instead of scaling agents up into the cloud, you go bring dem *down* onto one developer machine and run dem completely locally.

## Additional Resources

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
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