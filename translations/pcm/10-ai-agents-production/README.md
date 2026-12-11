# AI Agents for Production: Observability and Evaluation

[![AI Agents for Production](../../../translated_images/pcm/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

As AI agents dey move from experimental prototypes go real-world applications, e dey important to understand how dem dey behave, monitor how dem dey perform, and evaluate wetin dem produce in a systematic way.

## Wetin You Go Learn

After you don finish this lesson, you go sabi how to/understand:
- Main ideas about agent observability and evaluation
- Techniques to improve agent performance, cost, and effectiveness
- Wetin to evaluate for your AI agents and how to do am systematically
- How to control costs wen you deploy AI agents to production
- How to instrument agents wey you build with Microsoft Agent Framework

The goal na to give you the knowledge wey you need to turn your “black box” agents into transparent, manageable, and dependable systems.

_**Note:** E important to deploy AI Agents wey dey safe and trustworthy. Check [Building Trustworthy AI Agents](../06-building-trustworthy-agents/README.md) lesson too._

## Traces and Spans

Observability tools like [Langfuse](https://langfuse.com/) or [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) usually show agent runs as traces and spans.

- **Trace** na the complete agent task, from start reach finish (like handling user query).
- **Spans** na individual steps inside the trace (like calling language model or retrieving data).

![Trace tree for Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Without observability, AI agent fit feel like “black box” - e no clear wetin dey happen inside am or how e dey reason, so e hard to find problems or improve performance. With observability, agents become “glass boxes,” wey show wetin dey happen clearly. This transparency dey important to build trust and make sure say dem dey work as dem suppose. 

## Why Observability Matter for Production Environments

Moving AI agents into production environments bring new challenges and requirements. Observability no be just “nice-to-have” again; e don become important capability:

*   **Debugging and Finding the Root Cause**: When agent fail or produce result wey you no expect, observability tools provide traces wey help you find the source of the error. This dey especially important for complex agents wey fit involve plenty LLM calls, tool interactions, and conditional logic.
*   **Latency and Cost Management**: AI agents often depend on LLMs and other external APIs wey dem dey charge per token or per call. Observability allow you track these calls accurately, and e help identify operations wey dey too slow or cost too much. This allow teams to optimize prompts, choose more efficient models, or redesign workflows to manage operating costs and make sure say users get good experience.
*   **Trust, Safety, and Compliance**: For plenty applications, e important to make sure say agents dey behave safely and ethically. Observability provide audit trail of agent actions and decisions. You fit use am to detect and reduce problems like prompt injection, generating harmful content, or mishandling personally identifiable information (PII). For example, you fit check traces to understand why agent give one particular response or use one specific tool.
*   **Continuous Improvement Loops**: Observability data na the foundation for development wey dey improve step by step. When teams monitor how agents dey perform for real world, dem fit find areas wey need improvement, gather data to fine-tune models, and check the effect of changes. This create feedback loop wey production insights from online evaluation dey guide offline experiments and improvements, so agent performance dey better over time.

## Important Metrics to Track

To monitor and understand how agent dey behave, you suppose track different metrics and signals. The exact metrics fit depend on wetin the agent dey do, but some of dem dey important for everybody.

Here be some of the metrics wey observability tools dey monitor most often:

**Latency:** How quick the agent dey respond? Long wait time dey spoil user experience. You suppose measure latency for tasks and individual steps by tracing agent runs. For example, if agent dey take 20 seconds for all model calls, you fit make am faster by using faster model or running model calls at the same time.

**Costs:** How much one agent run dey cost? AI agents depend on LLM calls wey dem dey charge per token or external APIs. Frequent tool use or plenty prompts fit make costs rise quickly. For example, if agent call LLM five times to improve quality small, you need check whether the cost worth am or whether you fit reduce the number of calls or use cheaper model. Real-time monitoring fit also help you find unexpected increases (e.g., bugs wey dey cause too many API loops).

**Request Errors:** How many requests did the agent fail? This fit include API errors or tool calls wey fail. To make your agent stronger against these problems for production, you fit set up backup options or retries. E.g. if LLM provider A no dey work, you fit switch to LLM provider B as backup.

**User Feedback:** Direct user evaluations fit give useful insights. This fit include ratings wey users give directly (👍thumbs-up/👎down, ⭐1-5 stars) or comments wey dem write. If negative feedback dey continue, e suppose alert you because e show say the agent no dey work as e suppose. 

**Indirect User Feedback:** Wetin users do fit give indirect feedback even when dem no give direct ratings. This fit include asking the question again straightaway, repeating questions, or clicking retry button. E.g. if you see say users dey ask the same question again and again, e show say the agent no dey work as e suppose.

**Accuracy:** How often the agent dey produce correct or useful results? The meaning of accuracy dey vary (e.g., whether e solve problem correctly, retrieve information accurately, or satisfy users). The first step na to define wetin success mean for your agent. You fit track accuracy with automated checks, evaluation scores, or task completion labels. For example, mark traces as “succeeded” or “failed”. 

**Automated Evaluation Metrics:** You fit also set up automated evals. For example, you fit use LLM to score the agent output, e.g. whether e helpful, accurate, or not. Some open source libraries dey help you score different parts of the agent too. E.g. [RAGAS](https://docs.ragas.io/) for RAG agents or [LLM Guard](https://github.com/protectai/llm-guard) to detect harmful language or prompt injection. 

For real use, combining these metrics dey give the best way to check the health of AI agent. For this chapter [example notebook](./code_samples/10-expense_claim-demo.ipynb), we go show you how these metrics dey look for real examples, but first, we go learn how normal evaluation workflow dey look.

## Instrument Your Agent

To gather tracing data, you go need instrument your code. The goal na to instrument the agent code so e go produce traces and metrics wey observability platform fit collect, process, and show.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) don become industry standard for LLM observability. E provide APIs, SDKs, and tools to generate, collect, and export telemetry data. 

Plenty instrumentation libraries dey wrap existing agent frameworks and make am easy to export OpenTelemetry spans to observability tool. Microsoft Agent Framework get native integration with OpenTelemetry. Below na example of how to instrument MAF agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

The [example notebook](./code_samples/10-expense_claim-demo.ipynb) for this chapter go show how to instrument your MAF agent.

**Manual Span Creation:** Instrumentation libraries dey provide good foundation, but sometimes you go need more detailed or custom information. You fit create spans manually to add custom application logic. More importantly, you fit add custom attributes to enrich spans wey dem create automatically or manually (wey dem also dey call tags or metadata). These attributes fit include business-specific data, intermediate calculations, or any context wey fit help for debugging or analysis, like `user_id`, `session_id`, or `model_version`.

Example of how to create traces and spans manually with [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent Evaluation

Observability give us metrics, but evaluation na the process of analyzing that data (and running tests) to find out how well AI agent dey perform and how to improve am. In other words, after you get those traces and metrics, how you go use dem to judge the agent and make decisions? 

Regular evaluation dey important because AI agents often no dey produce the same result every time, and dem fit change (because of updates or changes in model behavior over time) – if you no evaluate, you no go know whether your “smart agent” dey do the job well or whether e don get worse.

Two kinds of evaluation dey for AI agents: **online evaluation** and **offline evaluation**. Both get value, and dem dey support each other. We usually start with offline evaluation because na the minimum step wey you need before deploying any agent.

### Offline Evaluation

![Dataset items for Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

This na to evaluate the agent in controlled setting, usually with test datasets, no be live user queries. You use datasets wey people don prepare and where you know the expected result or correct behavior, then run your agent on dem. 

For instance, if you build agent to solve math word problems, you fit get [test dataset](https://huggingface.co/datasets/openai/gsm8k) of 100 problems wey get known answers. People often do offline evaluation during development (and e fit be part of CI/CD pipelines) to check improvements or prevent things from getting worse. The benefit na say e **fit repeat, and you fit get clear accuracy metrics because you know the correct answers**. You fit also simulate user queries and compare the agent responses with ideal answers, or use automated metrics like we describe above. 

The main challenge with offline eval na to make sure say your test dataset cover enough cases and remain relevant – the agent fit do well on one fixed test set but meet very different queries for production. So, you suppose update test sets with new edge cases and examples wey represent real-world situations​. E dey useful to mix small “smoke test” cases with bigger evaluation sets: small sets for quick checks and bigger ones to measure performance more widely​.

### Online Evaluation 

![Overview of observability metrics](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

This na to evaluate the agent in live, real-world environment, that is, while people dey use am for production. Online evaluation involve monitoring how the agent dey perform for real user interactions and analyzing the results continuously. 

For example, you fit track success rates, user satisfaction scores, or other metrics for live traffic. The advantage of online evaluation na say e **show things wey you fit no expect to happen in lab setting** – you fit observe model drift over time (if the agent dey become less effective as input patterns change) and catch unexpected queries or situations wey no dey your test data​. E give you the real picture of how the agent dey behave for actual use. 

Online evaluation often involve collecting indirect and direct user feedback, as we don discuss, and maybe running shadow tests or/A/B tests (where new version of the agent dey run side by side with the old one for comparison). The challenge na say e fit hard to get reliable labels or scores for live interactions – you fit need depend on user feedback or downstream metrics (like whether user click the result). 

### Using the Two Together

Online and offline evaluations no dey cancel each other; dem dey work well together. Insights from online monitoring (e.g., new types of user queries wey the agent no dey handle well) fit help improve offline test datasets. On the other hand, you fit deploy agents wey do well in offline tests with more confidence, then monitor dem online. 

In fact, plenty teams dey follow this loop: 

_evaluate offline -> deploy -> monitor online -> collect new cases wey fail -> add dem to offline dataset -> improve agent -> repeat_.

## Common Problems

As you deploy AI agents to production, you fit meet different challenges. Here be some common problems and possible solutions:

| **Problem**    | **Possible Solution**   |
| ------------- | ------------------ |
| AI Agent no dey do tasks consistently | - Improve the prompt wey you give the AI Agent; make the objectives clear.<br>- Find out whether dividing tasks into smaller tasks and handling dem with multiple agents fit help. |
| AI Agent dey enter endless loops  | - Make sure say you set clear conditions for ending, so the Agent go know when to stop the process.<br>- For complex tasks wey need reasoning and planning, use bigger model wey dey specialize in reasoning tasks. |
| AI Agent tool calls no dey work well   | - Test and check the tool output outside the agent system.<br>- Improve the parameters, prompts, and names wey you define for tools.  |
| Multi-Agent system no dey perform consistently | - Improve the prompts wey you give each agent to make sure say dem specific and different from each other.<br>- Build hierarchical system wey use “routing” or controller agent to choose the correct agent. |

You fit find plenty of these problems more easily when observability dey in place. The traces and metrics we discuss earlier dey help show the exact place wey problem dey happen for agent workflow, so debugging and optimization go become much more efficient.

## Managing Costs

Here be some ways to manage the cost of deploying AI agents to production:

**Use Smaller Models:** Small Language Models (SLMs) fit do well for some agentic use cases and go reduce cost well well. As we don mention before, to build evaluation system wey go determine and compare performance against bigger models na the best way to sabi how well SLM go perform for your use case. Consider using SLMs for simpler tasks like intent classification or parameter extraction, while you reserve bigger models for complex reasoning.

**Use Router Model:** One similar strategy na to use different models and sizes. You fit use LLM/SLM or serverless function to route requests based on complexity to the models wey fit pass. This one go also help reduce cost and make sure say performance dey right for the right tasks. For example, route simple queries go smaller, faster models, and use expensive big models only for complex reasoning tasks.

**Cache Responses:** To identify common requests and tasks, then provide the responses before dem pass through your agentic system, na good way to reduce the number of similar requests. You fit even set up flow to identify how similar request be to the ones wey you don cache, using more basic AI models. This strategy fit reduce cost well well for frequently asked questions or common workflows.

## Make we see how this dey work for practice

To run the [Foundry evaluation notebook](./code_samples/10-python-agent-framework.ipynb), complete the [course setup](../00-course-setup/README.md#verify-your-setup). The evaluator dey use the same model deployment and no need any external telemetry service.

For the [example notebook of this section](./code_samples/10-expense_claim-demo.ipynb), we go see examples of how we fit use observability tools to monitor and evaluate our agent.


### You Get More Questions about AI Agents for Production?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, attend office hours, and get answers to your questions about AI Agents.

## You ready to launch?

You don know how to observe agent with traces, spans and metrics, and how to evaluate am offline and online. These ideas dey build on top each other for later lessons, including Lesson 16 about deployment at scale. For another end-to-end course wey bring production practices together for one agent, check:

**[Build AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dem design am so you fit follow am in order, using one example: a **Developer Onboarding agent**. E carry that agent go through the full lifecycle:

- **Design**, then **build** with Microsoft Agent Framework.
- **Evaluate** inside Microsoft Foundry, using the offline and online evaluation ideas from this lesson.
- **Deploy** as hosted agent and get am ready for production: governance, memory, a toolbox over MCP, and A2A.

This course introduce production concepts across different lessons, but Zero To Production bring them together for one end-to-end journey with one agent.

## Previous Lesson

[Metacognition Design Pattern](../09-metacognition/README.md)

## Next Lesson

[Agentic Protocols](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->