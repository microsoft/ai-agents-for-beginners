# AI Agents for Production: Observability and Evaluation

[![AI Agents for Production](../../../translated_images/pcm/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

As AI agents dey move from experimental prototypes go real-world applications, e dey become important to understand how dem dey behave, monitor their performance, and evaluate their outputs systematically.

## Learning Goals

After you complete this lesson, you go sabi how to/understand:
- Core concepts of agent observability and evaluation
- Techniques to improve agents’ performance, costs, and effectiveness
- Wetin to evaluate for your AI agents and how to do am systematically
- How to control costs when you deploy AI agents to production
- How to instrument agents wey you build with Microsoft Agent Framework

The goal na to give you the knowledge to change your “black box” agents into transparent, manageable, and dependable systems.

_**Note:** E important to deploy AI Agents wey dey safe and trustworthy. Check the [Building Trustworthy AI Agents](../06-building-trustworthy-agents/README.md) lesson too._

## Traces and Spans

Observability tools like [Langfuse](https://langfuse.com/) or [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) usually show agent runs as traces and spans.

- **Trace** show one complete agent task from start reach finish (like handling one user query).
- **Spans** na individual steps inside the trace (like calling one language model or retrieving data).

![Trace tree for Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Without observability, AI agent fit feel like “black box” — e no clear wetin dey happen inside am or how e dey reason, so e hard to find problems or improve performance. With observability, agents become “glass boxes,” wey show wetin dey happen inside dem. This transparency dey important to build trust and make sure say dem dey work as expected. 

## Why Observability Matter for Production Environments

Moving AI agents go production environments bring new challenges and requirements. Observability no be just “nice-to-have” again; na critical capability:

*   **Debugging and Finding the Root Cause**: When agent fail or produce output wey you no expect, observability tools provide the traces wey you need to find the source of the error. This one dey especially important for complex agents wey fit involve plenty LLM calls, tool interactions, and conditional logic.
*   **Latency and Cost Management**: AI agents often depend on LLMs and other external APIs wey dem bill per token or per call. Observability make you fit track these calls precisely, so you fit identify operations wey slow or cost too much. This one help teams optimize prompts, choose more efficient models, or redesign workflows to manage operational costs and make sure say users get good experience.
*   **Trust, Safety, and Compliance**: For plenty applications, e important to make sure say agents dey behave safely and ethically. Observability provide audit trail of agent actions and decisions. You fit use am to detect and reduce problems like prompt injection, generating harmful content, or mishandling personally identifiable information (PII). For example, you fit check traces to understand why agent give one particular response or use one specific tool.
*   **Continuous Improvement Loops**: Observability data na the foundation of iterative development process. By monitoring how agents dey perform for real-world situations, teams fit identify areas wey need improvement, gather data to fine-tune models, and confirm the effect of changes. This one create feedback loop wey production insights from online evaluation dey guide offline experiments and improvements, so agent performance dey get better gradually.

## Key Metrics to Track

To monitor and understand how agents dey behave, make you track different metrics and signals. The specific metrics fit depend on wetin the agent dey do, but some ones dey important for everybody.

Na some common metrics wey observability tools dey monitor:

**Latency:** How fast the agent dey respond? Long wait times dey spoil user experience. You suppose measure latency for tasks and individual steps by tracing agent runs. For example, if agent dey take 20 seconds for all model calls, you fit make am faster by using faster model or running model calls in parallel.

**Costs:** How much one agent run dey cost? AI agents depend on LLM calls wey dem bill per token or external APIs. Frequent tool use or plenty prompts fit make costs rise quickly. For example, if agent call LLM five times just to improve quality small, you gats check whether the cost make sense or whether you fit reduce the number of calls or use cheaper model. Real-time monitoring fit also help identify unexpected cost increases (for example, bugs wey dey cause too many API loops).

**Request Errors:** How many requests did the agent fail? This one fit include API errors or failed tool calls. To make your agent more robust against these problems for production, you fit set up fallbacks or retries. For example, if LLM provider A dey down, you fit switch to LLM provider B as backup.

**User Feedback:** If you collect direct evaluations from users, e go give you valuable insights. This one fit include clear ratings (👍thumbs-up/👎down, ⭐1-5 stars) or comments wey dem write. If negative feedback dey happen often, make e alert you because e show say the agent no dey work as expected. 

**Implicit User Feedback:** User behavior dey give indirect feedback even when dem no give clear ratings. This one fit include changing the question immediately, asking the same question again, or clicking retry button. For example, if users dey ask the same question again and again, e show say the agent no dey work as expected.

**Accuracy:** How often the agent dey produce correct or desirable outputs? The meaning of accuracy dey differ (for example, correctness for problem-solving, accuracy for information retrieval, user satisfaction). The first step na to define wetin success mean for your agent. You fit track accuracy with automated checks, evaluation scores, or task completion labels. For example, you fit mark traces as “succeeded” or “failed”. 

**Automated Evaluation Metrics:** You fit also set up automated evaluations. For example, you fit use LLM to score the agent output, like whether e helpful, accurate, or not. Plenty open source libraries dey help you score different aspects of the agent too. For example, [RAGAS](https://docs.ragas.io/) for RAG agents or [LLM Guard](https://github.com/protectai/llm-guard) to detect harmful language or prompt injection. 

For real use, combining these metrics dey give the best overall picture of how healthy AI agent dey. For this chapter [example notebook](./code_samples/10-expense_claim-demo.ipynb), we go show you how these metrics dey look for real examples, but first, we go learn how typical evaluation workflow dey work.

## Instrument Your Agent

To gather tracing data, you go need to instrument your code. The goal na to instrument the agent code so e fit produce traces and metrics wey observability platform fit capture, process, and show.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) don become industry standard for LLM observability. E provide APIs, SDKs, and tools to generate, collect, and export telemetry data. 

Plenty instrumentation libraries dey wrap existing agent frameworks and make am easy to export OpenTelemetry spans go observability tool. Microsoft Agent Framework get native integration with OpenTelemetry. Below na example of how to instrument MAF agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

The [example notebook](./code_samples/10-expense_claim-demo.ipynb) for this chapter go show you how to instrument your MAF agent.

**Manual Span Creation:** Instrumentation libraries dey provide good starting point, but sometimes you need more detailed or custom information. You fit create spans manually to add custom application logic. More importantly, dem fit add custom attributes to spans wey you create automatically or manually (wey dem also dey call tags or metadata). These attributes fit include business-specific data, intermediate calculations, or any context wey fit help for debugging or analysis, like `user_id`, `session_id`, or `model_version`.

Example of how to create traces and spans manually with the [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent Evaluation

Observability dey give us metrics, but evaluation na the process of analyzing that data (and running tests) to find out how well AI agent dey perform and how to improve am. In other words, after you get those traces and metrics, how you go use dem judge the agent and make decisions? 

Regular evaluation dey important because AI agents often no dey produce the same result every time, and dem fit change (because of updates or changes in model behavior over time) — without evaluation, you no go know whether your “smart agent” dey do the work well or whether e don get worse.

Two types of evaluation dey for AI agents: **online evaluation** and **offline evaluation**. Both dey useful, and dem dey complement each other. We usually start with offline evaluation, because na the minimum step wey you need before you deploy any agent.

### Offline Evaluation

![Dataset items for Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

This one mean say you evaluate the agent for controlled setting, usually with test datasets, no be live user queries. You use datasets wey you don prepare and wey you know the expected output or correct behavior, then you run your agent on dem. 

For example, if you build agent for math word problems, you fit get [test dataset](https://huggingface.co/datasets/openai/gsm8k) wey contain 100 problems with answers wey you know. Dem often dey do offline evaluation during development (and e fit be part of CI/CD pipelines) to check improvements or prevent regression. The benefit be say e **fit repeat, and you fit get clear accuracy metrics because you get correct answers to compare with**. You fit also simulate user queries and compare the agent’s responses with ideal answers, or use automated metrics as we explain earlier. 

The main challenge with offline evaluation na to make sure say your test dataset complete and still relevant — the agent fit do well on fixed test set but meet very different queries for production. So, you suppose keep test sets updated with new edge cases and examples wey reflect real-world situations. E useful to mix small “smoke test” cases with larger evaluation sets: small sets for quick checks and larger ones for wider performance metrics.

### Online Evaluation 

![Overview of observability metrics](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

This one mean say you evaluate the agent for live, real-world environment, that is, while people dey use am for production. Online evaluation involve monitoring how the agent dey perform during real user interactions and analyzing results continuously. 

For example, you fit track success rates, user satisfaction scores, or other metrics for live traffic. The advantage of online evaluation na say e **show things wey you fit no expect in a lab setting** — you fit watch model drift over time (if the agent dey become less effective as input patterns change) and catch unexpected queries or situations wey no dey your test data. E give you true picture of how the agent dey behave for real-world use. 

Online evaluation often involve collecting implicit and explicit user feedback, as we don discuss, and maybe running shadow tests or A/B tests (where new version of the agent dey run at the same time so you fit compare am with the old one). The challenge na say e fit hard to get reliable labels or scores for live interactions — you fit need to depend on user feedback or downstream metrics (like whether the user click the result). 

### Combining both

Online and offline evaluations no dey exclude each other; dem complement each other well. Insights from online monitoring (for example, new types of user queries wey the agent no dey handle well) fit help you add to and improve offline test datasets. On the other hand, if agents do well for offline tests, you fit deploy dem with more confidence and monitor dem online. 

In fact, plenty teams dey use this loop: 

_evaluate offline -> deploy -> monitor online -> collect new failure cases -> add am to offline dataset -> improve agent -> repeat_.

## Common Issues

As you deploy AI agents to production, you fit face different challenges. Na some common problems and possible solutions:

| **Problem**    | **Possible Solution**   |
| ------------- | ------------------ |
| AI Agent no dey perform tasks consistently | - Improve the prompt wey you give the AI Agent; make the objectives clear.<br>- Find out whether you fit split the tasks into smaller tasks and let multiple agents handle dem. |
| AI Agent dey enter endless loops  | - Make sure say termination terms and conditions dey clear, so the Agent go know when to stop the process.<br>- For complex tasks wey need reasoning and planning, use larger model wey specialize for reasoning tasks. |
| AI Agent tool calls no dey work well   | - Test and check the tool output outside the agent system.<br>- Improve the parameters, prompts, and tool names wey you define.  |
| Multi-Agent system no dey perform consistently | - Improve the prompts wey you give each agent to make sure say dem specific and different from each other.<br>- Build hierarchical system wey use “routing” or controller agent to decide which agent dey right for the task. |

Observability fit help you identify many of these problems more effectively. The traces and metrics we discuss earlier help you pinpoint exactly where problems dey happen for the agent workflow, so debugging and optimization go easier and faster.

## Managing Costs

Na some strategies to manage the cost of deploying AI agents to production:

**Use Smaller Models:** Small Language Models (SLMs) fit perform well for some agentic use-cases, and e go reduce cost well-well. As we don mention before, building evaluation system wey go determine and compare performance against bigger models na the best way to understand how well SLM go perform for your use case. Think about using SLMs for simpler tasks like intent classification or parameter extraction, while you reserve bigger models for complex reasoning.

**Use a Router Model:** One similar strategy na to use different models and sizes. You fit use an LLM/SLM or serverless function to route requests based on complexity go the models wey fit am best. This one go also help reduce cost and make sure say performance dey good for the right tasks. For example, route simple queries go smaller, faster models, and use expensive big models only for complex reasoning tasks.

**Cache Responses:** Finding common requests and tasks, then providing the responses before dem pass through your agentic system, na good way to reduce how many similar requests dey come in. You fit even set up a flow wey go use simpler AI models to check how similar one request be to the ones wey you don cache. This strategy fit reduce cost well-well for frequently asked questions or common workflows.

## Make we see how e dey work for practice

To run the [Foundry evaluation notebook](./code_samples/10-python-agent-framework.ipynb), complete the [course setup](../00-course-setup/README.md#verify-your-setup). The evaluator dey use the same model deployment and no need any external telemetry service.

For the [example notebook of this section](./code_samples/10-expense_claim-demo.ipynb), we go see examples of how we fit use observability tools to monitor and evaluate our agent.


### You Get More Questions About AI Agents for Production?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, attend office hours, and get answers to your AI Agents questions.

## You Ready to Ship?

You don know how to observe agent with traces, spans and metrics, and how to evaluate am offline and online. These ideas go build on top of each other for later lessons, including Lesson 16 about deployment at scale. If you want another full course, from beginning to end, wey put production practices together on one agent, check this one out:

**[Building AI Agents From Zero To Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** na course wey you go follow in order, using one example: a **Developer Onboarding agent**. E go take that agent through the full lifecycle:

- **Design**, then **build** with Microsoft Agent Framework.
- **Evaluate** for Microsoft Foundry, using the offline and online evaluation ideas from this lesson.
- **Deploy** as hosted agent and prepare am for production: governance, memory, toolbox over MCP, and A2A.

Even though this course introduce production concepts across different lessons, Zero To Production bring dem together for one end-to-end journey with one agent.

## Previous Lesson

[Metacognition Design Pattern](../09-metacognition/README.md)

## Next Lesson

[Agentic Protocols](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->