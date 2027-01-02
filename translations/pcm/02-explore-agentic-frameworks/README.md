[![Exploring AI Agent Frameworks](../../../translated_images/pcm/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Click di image wey dey up to watch video of dis lesson)_

# Explore AI Agent Frameworks

AI agent frameworks na software platforms wey dem design to make am easier to create, deploy, and manage AI agents. These frameworks dey provide developers with ready-made components, abstractions, and tools wey dey make development of complex AI systems easier.

These frameworks dey help developers focus on di special parts of their applications by providing standard ways to handle common challenges for AI agent development. Dem dey improve scalability, accessibility, and efficiency when dem dey build AI systems.

## Introduction 

Dis lesson go cover:

- Wetin be AI Agent Frameworks, and wetin dem dey help developers achieve?
- How teams fit use these frameworks to quickly build prototypes, make changes, and improve wetin their agents fit do?
- Wetin be di differences between di frameworks and tools wey Microsoft create (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> and <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- I fit connect my existing Azure ecosystem tools directly, or I need separate solutions?
- Wetin be Microsoft Foundry Agent Service, and how e dey help me?
- Which Microsoft agent types go fit wetin you need, and how Microsoft Copilot harness (preview) dey change di runtime?

## Learning goals

Di goals of dis lesson na to help you understand:

- Di role wey AI Agent Frameworks get for AI development.
- How to use AI Agent Frameworks to build intelligent agents.
- Important things wey AI Agent Frameworks dey enable.
- Di differences between Microsoft Agent Framework and Microsoft Foundry Agent Service.
- How to choose Microsoft agent types based on who dey handle orchestration and runtime, and how to tell agent type apart from Microsoft Copilot harness (preview).

## Wetin be AI Agent Frameworks, and wetin dem dey help developers do?

Traditional AI Frameworks fit help you add AI to your apps and make these apps better for these ways:

- **Personalization**: AI fit analyze how users dey behave and wetin dem like to give personalized recommendations, content, and experiences.
Example: Streaming services like Netflix dey use AI to suggest movies and shows based on wetin person don watch before, making users more involved and satisfied.
- **Automation and Efficiency**: AI fit automate tasks wey people dey repeat, make workflows simpler, and improve how well operations dey run.
Example: Customer service apps dey use AI-powered chatbots to handle common questions, reduce response time, and free human agents to handle more complex issues.
- **Better User Experience**: AI fit improve di whole user experience by providing intelligent features like voice recognition, natural language processing, and predictive text.
Example: Virtual assistants like Siri and Google Assistant dey use AI to understand and respond to voice commands, making am easier for users to interact with their devices.

### All of that sound good, abi? So why we need AI Agent Framework?

AI Agent frameworks na more than just AI frameworks. Dem dey designed to make am possible to create intelligent agents wey fit interact with users, other agents, and their environment to achieve particular goals. These agents fit behave independently, make decisions, and adjust when conditions change. Make we look some important things wey AI Agent Frameworks dey enable:

- **Agent Collaboration and Coordination**: Make am possible to create plenty AI agents wey fit work together, communicate, and coordinate to solve complex tasks.
- **Task Automation and Management**: Provide ways to automate workflows wey get many steps, assign tasks to other agents, and manage tasks dynamically among agents.
- **Understanding Context and Adapting**: Give agents di ability to understand context, adjust to environments wey dey change, and make decisions based on information wey dey available right now.

So, to summarize, agents dey help you do more, take automation to di next level, and create more intelligent systems wey fit adjust and learn from their environment.

## How to quickly build prototypes, make changes, and improve wetin agents fit do?

Things dey change fast for dis area, but some things dey common for most AI Agent Frameworks and fit help you quickly build prototypes and make changes. These include modular components, collaboration tools, and real-time learning. Make we check dem:

- **Use Modular Components**: AI SDKs dey provide ready-made components like AI and Memory connectors, function calling with natural language or code plugins, prompt templates, and more.
- **Use Collaboration Tools**: Design agents with specific roles and tasks so dem fit test and improve collaborative workflows.
- **Learn in Real Time**: Set up feedback loops wey agents dey learn from interactions and adjust their behavior as things dey happen.

### Use Modular Components

SDKs like Microsoft Agent Framework dey provide ready-made components like AI connectors, tool definitions, and agent management.

**How teams fit use these**: Teams fit quickly put these components together to create prototype wey dey work, without starting from scratch. This one dey allow quick experiments and changes.

**How e dey work for real life**: You fit use parser wey don ready to extract information from wetin user enter, memory module to store and bring back data, and prompt generator to interact with users, without building these components from scratch.

**Example code**. Make we look example of how you fit use Microsoft Agent Framework with `FoundryChatClient` so di model fit respond to wetin user enter using tool calling:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

From dis example, you fit see how to use parser wey don ready to extract important information from wetin user enter, like where flight dey start from, where e dey go, and di date for flight booking request. This modular way dey allow you focus on di main logic.

### Use Collaboration Tools

Frameworks like Microsoft Agent Framework dey make am easier to create plenty agents wey fit work together.

**How teams fit use these**: Teams fit design agents with specific roles and tasks so dem fit test and improve collaborative workflows and make di whole system work better.

**How e dey work for real life**: You fit create team of agents wey each agent get special work, like collecting data, analyzing am, or making decisions. These agents fit communicate and share information to achieve one goal, like answering user question or completing task.

**Example code (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Wetin you dey see for di code above na how you fit create task wey involve plenty agents working together to analyze data. Each agent dey do specific work, and di task dey run by coordinating di agents to get di result wey dem want. When you create dedicated agents with special roles, you fit improve how quickly and well tasks dey done.

### Learn in Real Time

Advanced frameworks dey provide features for understanding context and adjusting as things dey happen.

**How teams fit use these**: Teams fit set up feedback loops wey agents dey learn from interactions and adjust their behavior as things dey happen. This one dey lead to continuous improvement and better capabilities.

**How e dey work for real life**: Agents fit analyze user feedback, information about their environment, and task results to update their knowledge base, adjust how dem dey make decisions, and improve their performance over time. This learning process wey dey repeat dey help agents adjust when conditions and user preferences change, making di whole system work better.

## Wetin be di differences between Microsoft Agent Framework and Microsoft Foundry Agent Service?

Plenty ways dey to compare these approaches, but make we look some important differences in their design, features, and di work dem dey meant for:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework dey provide SDKs to build agents and workflows with multiple agents. `FoundryChatClient` dey connect your application to model deployment inside Foundry project; e no create or publish agent wey Foundry dey manage. Di code and tools dey run inside di process wey dey call am, and Azure identity dey provide access wey no need key.

**When to Use**: Building AI agents wey ready for production, with tool use, workflows wey get many steps, and enterprise integration needs.

These na some important main ideas behind Microsoft Agent Framework:

- **Agents**. `FoundryChatClient` na di model client. When you call `provider.as_agent()` e dey create Agent Framework agent inside your application, set up with name, instructions, and tools. Di agent fit:
  - **Process user messages** and generate responses using model deployment inside your Foundry project.
  - **Call tools** automatically based on di conversation context.
  - **Continue conversation** when your application use di same thread again.

  Here be code example wey show how to create agent:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Tools**. Di framework dey support defining tools as Python functions wey di agent fit call automatically. Dem dey register tools when dem dey create di agent:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Coordination Between Multiple Agents**. You fit create plenty agents with different areas of expertise and coordinate their work:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure Identity Integration**. Di framework dey use `AzureCliCredential` (or `DefaultAzureCredential`) for secure authentication wey no need key, so you no need manage API keys directly.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (wey dem bin call Azure AI Agent Service before) na managed platform for building, deploying, and scaling agents. E dey support prompt agents, voice-based prompt agents, and hosted agents, with models and tools wey Microsoft Foundry dey support.

Foundry dey provide identity, scaling, and observability. Di agent type wey you choose dey determine whether Foundry go manage orchestration or run your own agent code.

Di main Python notebook dey run di agent inside your kernel and send requests to di Responses API for di project. To run di agent inside Foundry instead, create managed prompt agent, or deploy your framework code as hosted agent.

### Create managed prompt agent

Unlike `provider.as_agent()`, `project.agents.create_version()` dey save versioned definition inside your project. Dis example dey use di configuration from [Course Setup](../00-course-setup/README.md). E dey ask menu assistant two questions for di same conversation, then e dey delete di conversation and di version wey e create.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Create prompt agent with Microsoft Copilot harness (preview)

Di harness na optional runtime for **new prompt agent**, no be another agent type. Run di [harness creation and invocation sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) from di repository root after you don finish [Course Setup](../00-course-setup/README.md). E dey use di project endpoint and model deployment inside `.env`, create prompt agent with unique name, use agent-scoped Responses client to call am, then delete di conversation and agent.

Di sample dey ask di harness to create and read fictional itinerary inside its own workspace. Di built-in workspace tools dey on by default, but model and tool availability dey depend on project region and service policy. Di project need **Foundry User**, and di model gots to support reasoning and tool calling for region wey dey support di harness. Preview features fit change, and Microsoft no dey recommend using Foundry harness preview for production. Di harness need explicit conversation and di agent-scoped endpoint; no replace am with di project-level Responses endpoint or `previous_response_id`.

### Deploy hosted agent

Hosted agent dey run your framework code inside Foundry. Unlike di prompt-agent example above, dis method dey package and deploy application code, and e need di **Foundry Project Manager** role, compatible project/model, and hosted-agent requirements like Application Insights. Follow di [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) and its [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) to follow current workflow from creation, deployment, and calling to cleanup.

Di existing [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) dey show how framework code fit serve di Responses protocol locally; by itself, e no be Foundry deployment. See [Lesson 16](../16-deploying-scalable-agents/README.md) for production deployment approaches.

### Main ideas

- **Agent version**: na di model, instructions, and tools wey dem store inside Foundry. When you refer to di agent by name, di service dey use that definition for each turn.
- **Conversation**: na di history wey di service dey keep and both calls dey share. When you use its ID again, e dey help di menu assistant understand wetin “it” mean.
- **Response**: na di result of one turn, wey fit include text and tool calls. Read `output_text` for text answer.

See di [Microsoft Foundry prompt-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for how di service lifecycle dey work and examples in other languages.

**When to Use**: Dem design Microsoft Foundry Agent Service for enterprise applications wey need secure, scalable, and flexible way to deploy AI agents.

## Wetin be di difference between these approaches?
 
E fit look like dem dey overlap, but some important differences dey in their design, features, and di work dem dey meant for:
 
- **Microsoft Agent Framework (MAF)**: na SDK wey ready for production to build AI agents. E dey provide simple API to create agents with tool calling, conversation management, and Azure identity integration.
- **Microsoft Foundry Agent Service**: na platform and deployment service inside Microsoft Foundry for agents. E dey provide built-in connection to services like Azure OpenAI, Azure AI Search, Bing Search, and code execution.
 
You still no sure which one to choose?

### When to Use
 
Make we see if we fit help you by going through some common ways people dey use these:
 
> Q: I dey build AI agent applications for production and I want start quickly
>

>A: Microsoft Agent Framework na good choice. E dey provide simple, Python-style API through `FoundryChatClient` wey dey let you define agents with tools and instructions with just small lines of code.

>Q: I need enterprise-level deployment with Azure integrations like Search and code execution
>
> A: Microsoft Foundry Agent Service na di best choice. Na platform service wey get built-in abilities for plenty models, Azure AI Search, Bing Search and Azure Functions. E make am easy to build your agents for Foundry Portal and deploy dem for large scale.
 
> Q: I still dey confused, abeg just give me one option
>
> A: Start wit Microsoft Agent Framework to build your agents, then use Microsoft Foundry Agent Service wen you need deploy and scale dem for production. Dis approach let you quickly improve your agent logic, while you still get clear way to deploy am for enterprise.
 
Make we summarize di main differences for table:

| Framework | Main focus | Main concepts | Wetin dem dey use am do |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Agent SDK wey make tool calling easy | Agents, Tools, Azure Identity | Building AI agents, using tools, workflows wey get many steps |
| Microsoft Foundry Agent Service | Flexible models, enterprise security, code generation, tool calling | Modularity, collaboration, process orchestration | Secure, scalable, flexible way to deploy AI agents |

## Quick look at Microsoft agent types

Microsoft dey classify agents by platform, so di same word fit mean different choices. Start wit one question: **who dey control di orchestration and runtime — Microsoft or you?** Orchestration mean deciding wetin go happen next: call model, use tool, or give work to another agent. Runtime na di environment wey dey carry out those steps.

No mix up dat question wit di agent types wey depend on behavior for Lesson 01. Travel assistant wey dey work toward goal fit use different Microsoft platforms. For here, na how you go build and run am you dey choose, no be to change di goal. First decide how much of di agent execution you need to control, then compare di platform options.

### Microsoft 365 Copilot

If your users dey work inside Microsoft 365 Copilot, choose between extending Copilot own engine and connecting agent wey get its own engine. Both ways fit put agent for where people dey work; di main difference na who dey control its models and orchestration.

| Type | Wetin e be | Who dey run am | Wetin to build am wit |
| --- | --- | --- | --- |
| Declarative agent | E add your instructions, knowledge, and actions to Copilot orchestrator and models. E follow Microsoft 365 security, compliance, and Responsible AI requirements. | Microsoft dey run di engine for Microsoft 365. No need extra agent hosting. | Agent Builder or Copilot Studio; Work IQ Dev Tools na di current recommendation for supported pro-code situations. |
| Custom engine agent | E let you choose models, orchestration, knowledge, and skills for complex, autonomous, or agent-to-agent situations. | Your chosen engine dey run outside Copilot built-in orchestration. Custom solutions need hosting outside Microsoft 365; Copilot Studio get managed option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

No choose am only based on di app wey dey show di agent. Teams or Outlook experience no automatically mean say na declarative agent. If you need your own models and orchestration behind dat experience, consider custom engine agent instead. If na custom engine you use, na you still responsible for making sure say your solution meet security, compliance, and Responsible AI requirements.

### Microsoft Foundry Agent Service

For Azure, Foundry Agent Service get similar choice between configuration and code. Choose prompt agent wen instructions, model, and tools describe wetin you need. Choose hosted agent wen your application need provide di framework and orchestration.

| Type | Wetin e be | Who dey run am | Choose am wen |
| --- | --- | --- | --- |
| Prompt agent | Versioned configuration of model, instructions, and tools, wey you call through Responses API. | Foundry dey run orchestration and runtime. | You want di quickest way without deploying orchestration code. |
| Prompt agent wit Microsoft Copilot harness (preview) | Di same prompt-agent type, wit optional managed harness runtime. | Foundry dey run di harness and its isolated workspace. | You need supported work wit many steps, files, tools, or skills, and you fit accept preview limits. |
| Voice-based prompt agent | Real-time voice agent wey connect through Voice Live. | Foundry dey manage voice orchestration. | You need spoken interactions without hosting voice orchestration. |
| Hosted agent | Your code and framework, like Microsoft Agent Framework or LangGraph, wey dey run inside container. | Na you dey control di agent logic; Foundry dey provide endpoint, identity, scaling, and observability. | You need your own framework, state, middleware, or multi-agent orchestration. Na dis deployment path course Agent Framework code dey use. |

You no need saved agent to call Foundry. Call Responses API directly if na your application dey provide model, instructions, and tools for every request. No mix up dis option wit saved prompt agent: di agent definition dey inside your application, no be for versioned Foundry agent resource.

> [!NOTE]
> Foundry declarative workflows (preview) go retire on 1 December 2026. Use code-based orchestration wit Microsoft Agent Framework instead. Dis retirement no affect code-based orchestration for hosted agents. See di [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime, no be new agent type

Harness na di engine around di model wey dey run agent loop. Di **Microsoft Copilot harness (preview)** dey decide di next step while e dey run, call tools, apply skills, work wit files inside sandbox, and give tasks to subagents. Microsoft dey run dat loop and sandbox; you dey provide di knowledge, skills, and tools.

**For Foundry (public preview)**, wey dem announce on 28 October 2026, di harness na optional runtime for prompt agents. Your resource still be prompt agent, and you still dey call am through Responses API. If you choose dis runtime, your agent no go turn to hosted agent.

E add built-in file-system, shell, web-fetch, and subagent tools, together wit supported MCP tools and reusable skills wey dem package as folders wit `SKILL.md`. Every conversation get its own separate sandboxed workspace. Connect dis idea wit [context engineering for Lesson 12](../12-context-engineering/README.md): skills give di agent reusable ways to do things and supporting context for its work.

**For Copilot Studio (preview)**, di harness na another option instead of standard harness. Describe di agent using everyday language instead of writing specific conversation topics. Skills replace prompt tools, hooks replace topics, and code interpreter dey built in. Memory (preview) dey add context from previous interactions; read [Lesson 13](../13-agent-memory/README.md) for di basic memory ideas. Building, testing, evaluating, and using these agents fit use Copilot Credits through usage-based billing.

Check preview limits before you choose am. For Foundry, choose di harness only wen you dey create di agent; you no fit switch an existing agent, and e no support bring-your-own-model. For Copilot Studio, you also choose am while creating, but current documentation support creating harness-powered agent from standard-harness agent; you no fit transfer am back. No assume say both platforms get di same migration options. Microsoft no recommend di Foundry harness preview for production workloads.

### Which one I suppose choose?

> Q: My agent dey inside Teams or Outlook, and I want make Microsoft run everything.
>
> A: Choose declarative agent wey dey use Microsoft 365 Copilot engine.

> Q: I want di quickest Azure agent wey get governance.
>
> A: Start wit Foundry prompt agent.

> Q: My prompt agent need multi-step work wit files, tools, and skills, and preview dey okay.
>
> A: Consider prompt agent wit Microsoft Copilot harness (preview).

> Q: I need my own framework, state, middleware, or multi-agent orchestration.
>
> A: Choose Foundry hosted agent.

> Q: I need my own models and orchestration, but users dey meet di agent inside Microsoft 365 Copilot.
>
> A: Choose custom engine agent.

General rule: **You want Microsoft to run di brain? Choose declarative or prompt agent. You need to control di brain? Choose custom engine or hosted agent.** For here, “brain” mean orchestration, no be only choosing model.

### Test wetin you don learn

**1. Microsoft Copilot harness na new agent type??**

<details>
<summary>Answer</summary>

No. Na runtime choice; Foundry prompt agent still be prompt agent.
</details>

**2. Which Foundry agent type dey deploy Microsoft Agent Framework code??**

<details>
<summary>Answer</summary>

Hosted agent.
</details>

**3. Which Microsoft 365 agent type dey use Copilot own orchestrator??**

<details>
<summary>Answer</summary>

Declarative agent.
</details>

## I fit connect my existing Azure ecosystem tools directly, or I need separate solutions?

Di answer na yes: you fit connect your existing Azure ecosystem tools directly, especially wit Microsoft Foundry Agent Service, because dem build am to work smoothly wit other Azure services. For example, you fit connect Bing, Azure AI Search, and Azure Functions. E also get deep integration wit Microsoft Foundry.

Microsoft Agent Framework also dey connect wit Azure services through `FoundryChatClient` and Azure identity, so you fit call Azure services directly from your agent tools.

## Sample Codes

For Foundry notebook, finish di [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup). Di separate Azure OpenAI notebook dey call model directly; if e run successfully, e no mean say you get access to your Foundry project.

- Portal exercise: [Create agent for Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Create and call Foundry prompt agent wit Copilot harness (preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Deploy hosted Agent Framework agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## You Get More Questions About AI Agent Frameworks?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and get answers to your AI Agents questions.

## References

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework overview</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Compare Microsoft 365 Copilot declarative and custom engine agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agents for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Deploy hosted agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent sample</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Use Microsoft Copilot harness wit prompt agents (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness in Foundry announcement (28 October 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness in Copilot Studio (preview)</a>

## Previous Lesson

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

## Next Lesson

[Understanding Agentic Design Patterns](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->