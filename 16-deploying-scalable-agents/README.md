# Deploying Scalable Agents with Microsoft Foundry

![Deploying Scalable Agents](./images/lesson-16-thumbnail.png)

Up to this point in the course you have built agents that run on your laptop, inside a notebook, driven by `az login` and a handful of environment variables. That is exactly the right way to learn. It is not the right way to run an agent that thousands of customers depend on at 3 a.m.

This lesson is about the gap between "it works on my machine" and "it works, reliably and affordably, in production." We close that gap using **Microsoft Foundry** and the **Microsoft Foundry Agent Service**, and we do it by building a real customer support agent that has tools, retrieval, memory, evaluation, and monitoring.

## Introduction

This lesson will cover:

- The difference between a **prototype agent** and a **deployed agent**, and why the transition is mostly about everything *around* the model.
- **Deployment patterns** for agents: client-hosted, service-hosted (Hosted Agents), and workflow-orchestrated.
- The **agent lifecycle** on Microsoft Foundry — create, version, deploy, evaluate, observe, retire.
- **Scaling strategies**: model routing, caching, concurrency, and stateless design.
- **Observability** with OpenTelemetry and Foundry tracing.
- **Cost optimisation** through model selection, routing, and evaluation gates.
- **Enterprise considerations**: governance, human approval, and running MCP servers safely in production.

## Learning Goals

After completing this lesson, you will know how to:

- Choose the right deployment pattern for a given agent workload.
- Deploy an agent to the Microsoft Foundry Agent Service so it is versioned, governed, and observable.
- Instrument an agent for tracing and wire up an evaluation pipeline that runs before every release.
- Apply model routing and caching to keep latency and cost under control at scale.
- Add a human approval gate for high-risk actions and integrate an MCP server in a production-safe way.

## Prerequisites

This lesson assumes you have completed the earlier lessons and are comfortable with:

- Building agents with the [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lesson 14).
- [Tool Use](../04-tool-use/README.md) (Lesson 4) and [Agentic RAG](../05-agentic-rag/README.md) (Lesson 5).
- [Agent Memory](../13-agent-memory/README.md) (Lesson 13) and [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lesson 11).
- [Observability and Evaluation](../10-ai-agents-production/README.md) (Lesson 10) — this lesson builds directly on it.

You will also need:

- An **Azure subscription** and a **Microsoft Foundry project** with at least one deployed chat model.
- The **Azure CLI** signed in to the project's directory, with **Foundry User** on the project. Follow the [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ and the packages in the repository [`requirements.txt`](../requirements.txt).

One deployment and the in-memory policy data are enough for the whole notebook. To try two routing tiers, set `AZURE_AI_SMALL_MODEL` and `AZURE_AI_LARGE_MODEL` to actual deployment names in the same project, for example `gpt-6-luna` for the small tier and `gpt-5-mini` for the large tier. Check the [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) before you choose. For optional Azure AI Search, supply both `AZURE_SEARCH_SERVICE_ENDPOINT` and a read-only query key in `AZURE_SEARCH_API_KEY`. The existing index (`contoso-policies`, or `AZURE_SEARCH_INDEX_NAME`) must contain searchable policy text and return it in a retrievable `content` field. The notebook queries the index; it does not create or populate it.

## From Prototype to Production: What Actually Changes

A prototype agent and a production agent share the same core loop — reason, call tools, respond. What changes is everything wrapped around that loop. The model is maybe 20% of a production agent; the other 80% is the operational skeleton.

| Concern | Prototype | Production |
| --- | --- | --- |
| **Hosting** | Runs in your notebook | Runs as a hosted service, versioned and rolled out |
| **Identity** | Your `az login` token | Managed identity with scoped RBAC |
| **State** | In-memory, lost on restart | Externalised (thread store, memory service) |
| **Failure** | You see the traceback | Retries, fallbacks, dead-letter, alerts |
| **Cost** | "It's a few cents" | Tracked per request, routed, cached, budgeted |
| **Quality** | You eyeball the output | Evaluated automatically before every release |
| **Trust** | You approve every action | Policy + human-in-the-loop for risky actions |

Keep this table in mind. Every section below maps to one of these rows.

## Agent Deployment Patterns

There are three patterns you will use, often in combination.

Before choosing a production runtime, compare [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choose a Foundry prompt agent when model, instructions, and tools are enough, or a hosted agent when you need your own framework, state, middleware, or multi-agent orchestration. A prompt agent with the Microsoft Copilot harness (preview) adds managed multi-step file, tool, and skill work, but Microsoft doesn't recommend this preview for production workloads. The harness is a runtime choice for a prompt agent, not a separate agent type.

### 1. Client-Hosted Agents

The agent object lives inside *your* application process. Your code calls the model provider directly; the reasoning loop runs in your service. This is what every previous lesson has done.

- **Use it when** you need full control over the loop, custom middleware, or you are embedding the agent inside an existing backend.
- **Trade-off**: you own scaling, state, and resilience yourself.

### 2. Hosted Agents (Foundry Agent Service)

Package your own agent code and framework in a container. Your code owns the reasoning loop and orchestration; Foundry runs the container and provides the endpoint, identity, scaling, and observability. This is different from a prompt agent, where Foundry also owns orchestration.

- **Use it when** you need your own framework, state, middleware, or multi-agent orchestration with Foundry-managed hosting.
- **Trade-off**: you still maintain your agent logic and dependencies, even though Foundry manages hosting.

### 3. Agent Workflows

Multiple agents (and tools) are composed into a graph with explicit control flow — sequential steps, branching, human approval nodes, and durable checkpoints that can pause and resume. This is the Microsoft Agent Framework **Workflows** capability applied at deployment scale.

- **Use it when** a single task spans several specialised agents or requires an approval step in the middle.
- **Trade-off**: more moving parts; needs orchestration-level observability.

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

Deploying an agent is not a one-time `push`. It is a loop, and it looks a lot like a software release cycle because that is exactly what it is.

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

The key idea, carried over from [Lesson 10](../10-ai-agents-production/README.md): **offline evaluation is a gate, not an afterthought.** A new agent version does not ship unless it clears your evaluation thresholds. Online observability then feeds real-world failures back into your offline test set. That is the whole loop.

## Scaling Strategies

Scaling an agent is different from scaling a stateless web API, because each request can trigger multiple expensive model and tool calls. Four techniques carry most of the load.

**Stateless request handling.** Keep no per-user state in your process memory. Persist conversation threads in the Foundry thread store or a memory service so any instance can handle any request. This is what lets you scale horizontally — add instances, no sticky sessions.

**Model routing.** Not every request needs your most capable (and most expensive) model. Route simple requests — intent classification, short factual answers — to a small, fast model, and reserve the large model for genuine reasoning. Foundry's **Model Router** can do this for you, or you can implement a lightweight classifier yourself. You will build the DIY version in the lab.

**Response caching.** Many support queries are near-duplicates ("how do I reset my password?"). Cache answers to common questions and serve them without hitting the model at all. Even a modest cache hit rate meaningfully cuts cost and latency. If the prompt includes customer data, put the customer in the cache key, or one customer can get another customer's answer.

**Concurrency and backpressure.** Model providers have rate limits. Bound your concurrency, use retries with exponential backoff, and fail gracefully (a queued "we're on it" response beats a 500).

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

You cannot operate what you cannot see. As covered in Lesson 10, the Microsoft Agent Framework emits **OpenTelemetry** traces natively — every model call, tool invocation, and orchestration step becomes a span. In production you export those spans to Microsoft Foundry (or any OTel-compatible backend) so you can:

- Trace a single customer complaint end-to-end across every model and tool call.
- Watch p50/p95 latency and cost per request over time.
- Alert on error-rate spikes and cost anomalies before your users (or your finance team) notice.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attributes like `customer.tier` and `routed.model` are what turn a wall of traces into answerable questions ("are enterprise customers getting routed to the small model too often?").

## Cost Optimisation

Cost in production agents is dominated by tokens. Three levers, in order of impact:

1. **Right-size the model.** A small model that passes your evaluation gate is almost always cheaper than a large one that also passes. Use evaluation to *prove* the small model is good enough rather than defaulting to the biggest model out of caution.
2. **Route by complexity.** As above — pay large-model prices only for requests that need large-model reasoning.
3. **Cache aggressively.** The cheapest model call is the one you never make.

Evaluation gates and cost control are the same discipline viewed from two angles: evaluation tells you the *quality floor*, routing and caching keep you as close to that floor's *cost* as possible.

## Enterprise Deployment Considerations

**Governance.** Hosted Agents inherit Foundry's RBAC, content safety, and audit logging. Give each agent a managed identity with the least privilege it needs — read-only access to the knowledge base, scoped access to the ticketing API, nothing more.

**Human-in-the-loop.** Some actions are too consequential to automate outright — issuing a refund, deleting an account, escalating to a legal team. The Microsoft Agent Framework supports **approval-required** tools: the agent proposes the action, execution pauses, a human approves or rejects, and the workflow resumes. You saw the primitive in [Lesson 6](../06-building-trustworthy-agents/README.md); here you deploy it.

**MCP in production.** [MCP](../11-agentic-protocols/README.md) lets your agent consume external tools through a standard interface. In production, treat every MCP server as an untrusted boundary: pin the server version, run it with a scoped identity, validate its outputs, and never expose secrets to it. An MCP server is a dependency, and dependencies get patched, audited, and rate-limited.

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

Those three diagrams — development, deployment, runtime — are the same agent at three stages of its life. The lab that follows walks you through building it.

## Hands-On Lab: A Production-Ready Customer Support Agent

Open [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) and work through it end to end. You will assemble a **Contoso customer support agent** with every production concern wired in:

1. **Tool calling** — look up order status and open support tickets.
2. **RAG** — answer policy questions from a knowledge base (Azure AI Search, with an in-memory fallback so the notebook runs without a Search resource).
3. **Memory** — remember the customer across turns of the conversation.
4. **Model routing** — a complexity classifier routes each request to a small or large model.
5. **Response caching** — repeated questions are served from cache.
6. **Human approval** — every refund pauses for a decision, and refunds above a threshold go to a person to sign off.
7. **Evaluation pipeline** — a small offline test set scores the agent and acts as a release gate.
8. **Observability** — OpenTelemetry tracing around every request.

### Walkthrough

The notebook is organised so each production concern is a self-contained, runnable section. The heart of it is the routing-plus-caching request handler:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can. Answers can use customer memory, so the key includes the customer.
    key = (customer_id, normalize(query))
    cached = response_cache.get(key)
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
    response_cache.set(key, response.text)
    return response.text
```

The evaluation gate that guards a release looks like this:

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

Each test case checks the one fact that makes the answer right, with a few accepted ways to write it:

```python
{"input": "How fast is standard shipping?", "expected": ["3-5", "3 to 5", "3 and 5", "three to five"]}
```

Leave out words that any on-topic answer repeats, such as "business days", because a wrong answer contains them too. The notebook also runs the gate on a known-bad agent to show that it gets blocked. Keyword matching can't see negation ("has not shipped" still contains "shipped"), so use an LLM-as-judge or a framework evaluator in production (see [Lesson 10](../10-ai-agents-production/README.md)).

Read every line — the notebook keeps the primitives deliberately small so nothing is hidden behind a framework call.

## Validating a Deployed Agent with Smoke Tests

The evaluation gate above runs *offline* against your agent object. Once the agent is deployed as a Hosted Agent, you need one more, even cheaper check: **is the deployed endpoint actually answering?**

Deploying "successfully" only proves the control plane accepted the definition — it does not prove the agent responds. A missing dependency, a bad model routing, or an expired connection can leave a green deployment that returns nothing. A **smoke test** catches that in seconds, on every deploy, without the cost of a full evaluation.

This repository ships a ready-to-use smoke-test pipeline built on the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../tests/lesson-16-smoke-tests.json) contains prompts and assertions for the Contoso support agent (grounded policy answers, an order lookup, staying on-topic, and multi-turn thread continuity). Catalogs for other lessons' agents live alongside it — see [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../.github/workflows/smoke-test.yml) logs in with Azure OIDC and POSTs each prompt to the agent's Responses endpoint, failing the job on any assertion miss.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Run it from the **Actions** tab once your agent is deployed, supplying your Foundry project endpoint and agent name. The federated identity calls the endpoint without modifying the agent: give it **Foundry Agent Consumer** on the agent, or on the project to test multiple agents. Think of the layers as a pyramid: smoke tests (reachable and responding?) run on every deploy, offline evaluation (good enough to ship?) runs before promotion, and online evaluation (how is it doing in the wild?) runs continuously.

## Knowledge Check

Test your understanding before moving to the assignment.

**1. Roughly how much of a production agent is "the model," and what is the rest?**

<details>
<summary>Answer</summary>

The model is a minority of the system — often cited as around 20%. The rest is the operational skeleton: hosting and versioning, identity and RBAC, externalised state, failure handling, cost tracking, evaluation, and human-in-the-loop controls. Moving to production is mostly about building everything *around* the reasoning loop.
</details>

**2. When would you choose a Hosted Agent over a client-hosted agent?**

<details>
<summary>Answer</summary>

Choose a hosted agent when you want to keep your own framework and reasoning loop while Foundry manages container hosting, the endpoint, scaling, identity, and observability. You still maintain your code and dependencies. Choose client-hosted when that code needs to stay in your own application process; choose a prompt agent when you want Foundry to own orchestration too.
</details>

**3. Why must a scalable agent be stateless in its own process memory?**

<details>
<summary>Answer</summary>

So any instance can handle any request, which is what allows horizontal scaling without sticky sessions. Per-user conversation state is externalised to a thread store or memory service. If state lived in process memory, you would lose it on restart and could not distribute load freely.
</details>

**4. What problem does model routing solve, and how does it relate to evaluation?**

<details>
<summary>Answer</summary>

Routing sends simple requests to a small, cheap, fast model and reserves the large model for genuine reasoning, controlling both latency and cost. It relates to evaluation because evaluation is what *proves* the small model is good enough for a class of requests — routing without evaluation is guessing.
</details>

**5. What is an "evaluation gate" and where does it sit in the lifecycle?**

<details>
<summary>Answer</summary>

An evaluation gate runs an offline test set against a new agent version and blocks deployment unless the pass rate clears a threshold. It sits between "version" and "deploy" in the lifecycle, making quality a precondition for release rather than something you check after shipping.
</details>

**6. Why should an MCP server be treated as an untrusted boundary in production?**

<details>
<summary>Answer</summary>

Because it is an external dependency your agent calls into. You should pin its version, run it with a scoped identity, validate its outputs, rate-limit it, and never expose secrets to it — the same discipline you apply to any third-party dependency. Its outputs flow into your agent's reasoning, so unvalidated trust is a security risk.
</details>

**7. Which single change usually has the biggest impact on production agent cost, and why?**

<details>
<summary>Answer</summary>

Right-sizing the model — using the smallest model that still passes your evaluation gate. Cost is dominated by tokens, and a smaller model that meets the quality bar is almost always cheaper than a larger one. Caching and routing then reduce cost further, but choosing the right base model has the largest first-order effect.
</details>

**8. What role do span attributes like `customer.tier` and `routed.model` play in observability?**

<details>
<summary>Answer</summary>

They turn raw traces into answerable business questions. Without attributes you have a wall of spans; with them you can ask "are enterprise customers being routed to the small model too often?" or "which model handles our slowest requests?" Attributes are how you slice telemetry by the dimensions that matter to your operation.
</details>

## Assignment

Take the customer support agent from the lab and harden it for a specific scenario: **a subscription billing support agent for a SaaS company.**

Your submission should:

1. **Replace the tools** with billing-relevant ones: `get_subscription_status`, `get_invoice`, and `issue_credit` (credits above $50 require human approval).
2. **Add three RAG documents** covering the company's refund policy, billing cycle, and cancellation policy.
3. **Extend the evaluation set** to at least eight cases, including at least two that *should* trigger the human-approval path, and confirm your evaluation gate correctly passes or fails.
4. **Add one cost report**: after running ten mixed queries through the agent, print how many went to the small model, how many to the large model, and how many were served from cache.

Write a short paragraph (in a markdown cell) explaining which model-routing rule you chose and how you would validate it with real traffic. There is no single correct answer — you are being assessed on whether the production concerns are wired together coherently.

## Summary

In this lesson you moved an agent from prototype to production with Microsoft Foundry:

- The jump to production is mostly about the **operational skeleton** around the model — hosting, identity, state, failure handling, cost, quality, and trust.
- You learned the three **deployment patterns** — client-hosted, Hosted Agents, and Agent Workflows — and when each fits.
- You walked the **agent lifecycle**, where offline **evaluation acts as a release gate** and online observability feeds failures back into the test set.
- You applied **scaling strategies** — stateless design, model routing, caching, and bounded concurrency — and connected them to **cost optimisation**.
- You wired in **enterprise controls**: RBAC, human-in-the-loop approval, and production-safe MCP integration.
- You built a **production-ready customer support agent** that ties every one of these concerns together in runnable code.

The next lesson takes the opposite journey: instead of scaling agents up into the cloud, you will bring them *down* onto a single developer machine and run them entirely locally.

## Additional Resources

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry documentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Ready to ship?

You have seen the operational skeleton around a production agent: deployment patterns, evaluation gates, observability, cost controls, and enterprise safeguards. Lessons 17 and 18 continue this course with local agents and agent security. For a separate, end-to-end production journey that brings these practices together on one agent, explore:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** is designed to be followed in order, using one example: a **Developer Onboarding agent**. It takes that agent through the full lifecycle:

- **Design**, then **build** with Microsoft Agent Framework.
- **Evaluate** in Microsoft Foundry, the same release-gate idea you used in this lesson.
- **Deploy** as a hosted agent and get it ready for production: governance, memory, a toolbox over MCP, and A2A.

The course links the production concerns covered here through one agent's full lifecycle.

## Previous Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Next Lesson

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)
