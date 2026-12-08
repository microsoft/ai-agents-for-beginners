# AI Agents for Production: Observability & Evaluation

[![AI Agents for Production](../../../translated_images/pcm/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

As AI agents dey move from experimental prototypes go real-world applications, e dey important to understand how dem dey behave, monitor how dem dey perform, and evaluate wetin dem produce in a systematic way.

## Wetin You Go Learn

After you don finish this lesson, you go sabi how to/understand:
- Main ideas about agent observability and evaluation
- Ways to improve how agents dey perform, their costs, and their effectiveness
- Wetin to evaluate and how to evaluate your AI agents in a systematic way
- How to control costs when you dey deploy AI agents to production
- How to instrument agents wey you build with Microsoft Agent Framework

The goal na to give you the knowledge to change your "black box" agents into transparent, manageable, and dependable systems.

_**Note:** E important to deploy AI Agents wey dey safe and trustworthy. Check the [Building Trustworthy AI Agents](../06-building-trustworthy-agents/README.md) lesson too._

## Traces and Spans

Observability tools like [Langfuse](https://langfuse.com/) or [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) usually show agent runs as traces and spans.

- **Trace** dey represent one complete agent task from start to finish (like handling one user query).
- **Spans** na the separate steps inside the trace (like calling one language model or retrieving data).

![Trace tree inside Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Without observability, AI agent fit feel like one "black box" - e no clear wetin dey happen inside am or how e dey reason, so e hard to find problems or improve performance. With observability, agents become "glass boxes," wey dey show wetin dey happen inside dem. This one dey important to build trust and make sure say dem dey work as expected. 

## Why Observability Matter for Production Environments

Moving AI agents go production environments bring new challenges and requirements. Observability no be something wey nice to get anymore; e don become one important ability:

*   **Debugging and Finding the Main Cause**: When agent fail or produce output wey you no expect, observability tools provide the traces wey you need to find where the error start. This one dey especially important for complex agents wey fit involve plenty LLM calls, tool interactions, and conditional logic.
*   **Managing Latency and Cost**: AI agents dey often depend on LLMs and other external APIs wey dem dey charge per token or per call. Observability allow you to track these calls well-well, so you fit identify operations wey dey too slow or cost too much. This help teams improve prompts, choose models wey dey more efficient, or redesign workflows to manage operating costs and make users get better experience.
*   **Trust, Safety, and Compliance**: For plenty applications, e important to make sure say agents dey behave safely and ethically. Observability provide record of agent actions and decisions wey you fit audit. You fit use this to find and reduce issues like prompt injection, creating harmful content, or handling personally identifiable information (PII) the wrong way. For example, you fit review traces to understand why agent give one particular response or use one specific tool.
*   **Ways to Keep Improving**: Observability data na the foundation for a development process wey dey happen step by step. When teams monitor how agents dey perform for real life, dem fit identify areas wey need improvement, gather data to fine-tune models, and confirm the impact of changes. This one create feedback loop where insights from production and online evaluation dey guide offline experiments and improvements, so agent performance dey get better over time.

## Important Metrics to Track

To monitor and understand how agent dey behave, you need to track different metrics and signals. The specific metrics fit change based on wetin the agent dey do, but some of dem dey important for every case.

Na some of the metrics wey observability tools dey monitor pass:

**Latency:** How fast the agent dey respond? Long waiting time dey spoil user experience. You suppose measure latency for tasks and individual steps by tracing agent runs. For example, if agent dey take 20 seconds for all model calls, you fit make am faster by using one faster model or running model calls at the same time.

**Costs:** How much one agent run dey cost? AI agents dey depend on LLM calls wey dem dey charge per token or external APIs. If dem use tools often or send plenty prompts, costs fit rise fast. For example, if agent call LLM five times just to improve quality small, you need check whether the cost make sense or whether you fit reduce the number of calls or use one cheaper model. Real-time monitoring fit help you find sudden cost increases too (e.g., bugs wey dey cause too many API loops).

**Request Errors:** How many requests did the agent fail? This one fit include API errors or failed tool calls. To make your agent more reliable against these problems for production, you fit set up fallback options or retries. E.g. if LLM provider A no dey work, you fit switch to LLM provider B as backup.

**User Feedback:** If you allow users to evaluate directly, e fit give you useful insights. This one fit include ratings (👍thumbs-up/👎down, ⭐1-5 stars) or comments wey dem write. If negative feedback dey continue, e suppose alert you because e show say the agent no dey work as expected. 

**Feedback from User Behavior:** User behavior fit give you indirect feedback even when dem no give direct ratings. This one fit include rephrasing questions immediately, asking the same question again, or clicking retry button. E.g. if you notice say users dey ask the same question many times, e show say the agent no dey work as expected.

**Accuracy:** How often the agent dey produce correct or desirable outputs? Wetin accuracy mean fit vary (e.g., whether e solve problems correctly, retrieve information accurately, or satisfy users). The first step na to define wetin success mean for your agent. You fit track accuracy with automated checks, evaluation scores, or labels wey show whether task don finish. For example, you fit mark traces as "succeeded" or "failed". 

**Automated Evaluation Metrics:** You fit set up automated evaluations too. For example, you fit use LLM to score the agent output, e.g. whether e dey helpful, accurate, or not. Plenty open source libraries dey help you score different parts of the agent too. E.g. [RAGAS](https://docs.ragas.io/) for RAG agents or [LLM Guard](https://github.com/protectai/llm-guard) to detect harmful language or prompt injection. 

For real work, if you combine these metrics, you go get the best understanding of your AI agent health. For the [example notebook](./code_samples/10-expense_claim-demo.ipynb) for this chapter, we go show you how these metrics dey look for real examples, but first, we go learn wetin normal evaluation workflow dey look like.

## Instrument Your Agent

To gather tracing data, you need to instrument your code. The goal na to instrument the agent code so e go send out traces and metrics wey observability platform fit collect, process, and show.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) don become one industry standard for LLM observability. E provide APIs, SDKs, and tools to generate, collect, and export telemetry data. 

Plenty instrumentation libraries dey wrap existing agent frameworks and make e easy to export OpenTelemetry spans to observability tool. Microsoft Agent Framework get native integration with OpenTelemetry. Below na example of how to instrument one MAF agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

The [example notebook](./code_samples/10-expense_claim-demo.ipynb) for this chapter go show you how to instrument your MAF agent.

**Create Span by Hand:** Instrumentation libraries dey provide good starting point, but sometimes you need more detailed or custom information. You fit create spans by hand to add your own application logic. More importantly, dem fit add custom attributes (wey people dey also call tags or metadata) to spans wey dem create automatically or by hand. These attributes fit include business-specific data, intermediate calculations, or any context wey fit help with debugging or analysis, like `user_id`, `session_id`, or `model_version`.

Example of how to create traces and spans by hand with the [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent Evaluation

Observability dey give us metrics, but evaluation na the process of analyzing that data (and doing tests) to find out how well AI agent dey perform and how e fit improve. In other words, after you don get those traces and metrics, how you go use dem to judge the agent and make decisions? 

Regular evaluation dey important because AI agents no dey always produce the same result and dem fit change (because of updates or changes in model behavior) – without evaluation, you no go know whether your “smart agent” dey do the job well or whether e don become worse.

AI agents get two types of evaluation: **online evaluation** and **offline evaluation**. Both dey useful, and dem dey complement each other. We usually start with offline evaluation, because na the minimum step wey you need before you deploy any agent.

### Offline Evaluation

![Dataset items inside Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

This one mean say you dey evaluate the agent in a controlled setting, usually with test datasets, no be live user queries. You use datasets wey you don prepare, where you know the expected output or correct behavior, then run your agent with dem. 

For instance, if you build agent for math word problems, you fit get [test dataset](https://huggingface.co/datasets/openai/gsm8k) with 100 problems wey get known answers. People dey often do offline evaluation during development (and e fit be part of CI/CD pipelines) to check improvements or prevent performance from getting worse. The benefit be say e dey **repeatable, and you fit get clear accuracy metrics because you get correct answers to compare with**. You fit also simulate user queries and measure the agent responses against ideal answers, or use automated metrics like we explain above. 

The main challenge with offline evaluation na to make sure say your test dataset dey comprehensive and still relevant – the agent fit perform well on one fixed test set, but face very different queries for production. So, you suppose keep test sets updated with new edge cases and examples wey represent real-world situations​. E useful to mix small “smoke test” cases with bigger evaluation sets: small sets for quick checks and bigger ones for wider performance metrics​.

### Online Evaluation 

![Overview of observability metrics](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

This one mean say you dey evaluate the agent for live, real-world environment, i.e. as people dey use am for production. Online evaluation involve monitoring how the agent dey perform when real users dey interact with am and analyzing the results continuously. 

For example, you fit track success rates, user satisfaction scores, or other metrics for live traffic. The advantage of online evaluation be say e **show things wey you fit no expect in a lab setting** – you fit observe model drift over time (if the agent dey become less effective as input patterns change) and catch unexpected queries or situations wey no dey your test data​. E give you the true picture of how the agent dey behave for real life. 

Online evaluation often involve collecting indirect and direct user feedback, as we don discuss, and possibly running shadow tests or A/B tests (where new version of the agent dey run together with the old one so you fit compare dem). The challenge be say e fit hard to get reliable labels or scores for live interactions – you fit depend on user feedback or later metrics (like whether the user click the result). 

### How to Combine the Two

Online and offline evaluations no dey cancel each other; dem dey complement each other well-well. Insights from online monitoring (e.g., new types of user queries wey the agent no dey handle well) fit help add to and improve offline test datasets. On the other hand, agents wey perform well for offline tests fit then deploy with more confidence and monitor online. 

In fact, plenty teams dey use this cycle: 

_evaluate offline -> deploy -> monitor online -> collect new failure cases -> add to offline dataset -> refine agent -> repeat_.

## Common Problems

As you dey deploy AI agents to production, you fit face different challenges. Na some common problems and possible solutions be these:

| **Problem**    | **Possible Solution**   |
| ------------- | ------------------ |
| AI Agent no dey perform tasks consistently | - Improve the prompt wey you give the AI Agent; make the objectives clear.<br>- Identify where dividing the tasks into subtasks and handling dem with multiple agents fit help. |
| AI Agent dey enter continuous loops  | - Make sure say you get clear termination terms and conditions so the Agent go know when to stop the process.<br>- For complex tasks wey need reasoning and planning, use bigger model wey specialize for reasoning tasks. |
| AI Agent tool calls no dey perform well   | - Test and validate the tool output outside the agent system.<br>- Improve the parameters, prompts, and names of tools wey you define.  |
| Multi-Agent system no dey perform consistently | - Improve the prompts wey you give each agent to make sure say dem dey specific and different from each other.<br>- Build one hierarchical system wey use "routing" or controller agent to choose the correct agent. |

Observability fit help you identify plenty of these problems more effectively. The traces and metrics we discuss earlier help you find exactly where problems dey happen inside the agent workflow, so debugging and optimization go dey much more efficient.

## Managing Costs

Na some ways to manage the costs of deploying AI agents to production:

**Using Smaller Models:** Small Language Models (SLMs) fit do well for some agentic use-cases and go reduce cost well-well. As we don mention before, building evaluation system to find out and compare how e perform vs bigger models na the best way to understand how well SLM go perform for your use case. Think about using SLMs for simpler tasks like intent classification or parameter extraction, while you keep bigger models for complex reasoning.

**Using a Router Model:** One similar strategy na to use different models and sizes. You fit use LLM/SLM or serverless function to route requests based on complexity to the models wey fit best. This go also help reduce cost and make sure say performance dey good for the correct tasks. For example, route simple queries go smaller, faster models, and use expensive big models only for complex reasoning tasks.

**Caching Responses:** To identify common requests and tasks and provide the responses before dem pass through your agentic system na good way to reduce the number of similar requests. You fit even set up flow to identify how similar request be to the ones wey you cache, using more basic AI models. This strategy fit reduce cost well-well for frequently asked questions or common workflows.

## Make we see how e dey work for real life

To run the [Foundry evaluation notebook](./code_samples/10-python-agent-framework.ipynb), complete the [course setup](../00-course-setup/README.md#verify-your-setup). E evaluator dey use the same model deployment and no need external telemetry service.

For the [example notebook of this section](./code_samples/10-expense_claim-demo.ipynb), we go see examples of how we fit use observability tools to monitor and evaluate our agent.


### You Get More Questions about AI Agents for Production?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, attend office hours and get answers to your AI Agents questions.

## Previous Lesson

[Metacognition Design Pattern](../09-metacognition/README.md)

## Next Lesson

[Agentic Protocols](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->