[![How to Explore AI Agent Frameworks](../../../translated_images/pcm/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Click di image wey dey up to watch video of dis lesson)_

# Explore AI Agent Frameworks

AI agent frameworks na software platforms wey dem design to make am easy to create, deploy, and manage AI agents. Dis frameworks give developers pre-built components, abstractions, and tools wey make development of complex AI systems easier.

Dis frameworks help developers focus on di special parts of their applications by providing standard ways to handle common challenges for AI agent development. Dem make building AI systems more scalable, accessible, and efficient.

## Introduction 

Dis lesson go cover:

- Wetin be AI Agent Frameworks and wetin dem make developers fit do?
- How teams fit use dem to quickly create prototypes, make changes, and improve wetin their agents fit do?
- Wetin be di differences between di frameworks and tools wey Microsoft create (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> and di <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- I fit connect di Azure tools wey I already dey use directly, or I need separate solutions?
- Wetin be Microsoft Foundry Agent Service and how e dey help me?
- Which Microsoft agent types go suit wetin you need, and how Microsoft Copilot harness (preview) dey change di runtime?

## Learning goals

Di goals of dis lesson na to help you understand:

- Di role wey AI Agent Frameworks dey play for AI development.
- How to use AI Agent Frameworks to build intelligent agents.
- Important things wey AI Agent Frameworks make possible.
- Di differences between Microsoft Agent Framework and Microsoft Foundry Agent Service.
- How to choose Microsoft agent types based on who dey control orchestration and runtime, and how to know di difference between agent type and Microsoft Copilot harness (preview).

## Wetin be AI Agent Frameworks and wetin dem make developers fit do?

Traditional AI Frameworks fit help you connect AI to your apps and make di apps better for these ways:

- **Personalization**: AI fit analyze how users dey behave and wetin dem like, then give dem recommendations, content, and experiences wey match dem.
Example: Streaming services like Netflix dey use AI to suggest movies and shows based on wetin person don watch before, to make users enjoy and engage more.
- **Automation and Efficiency**: AI fit automate tasks wey people dey repeat, make workflows smoother, and improve how well operations dey run.
Example: Customer service apps dey use AI-powered chatbots to handle common questions, reduce response time, and free human agents to handle more complex issues.
- **Enhanced User Experience**: AI fit make di overall user experience better by providing smart features like voice recognition, natural language processing, and predictive text.
Example: Virtual assistants like Siri and Google Assistant dey use AI to understand and answer voice commands, so users fit interact with their devices more easily.

### All dis sound good, abi? So why we need AI Agent Framework?

AI Agent frameworks na more than just AI frameworks. Dem design am to make people fit create intelligent agents wey fit interact with users, other agents, and di environment to achieve specific goals. Dis agents fit behave on their own, make decisions, and adjust when conditions change. Make we look some important things wey AI Agent Frameworks make possible:

- **Agent Collaboration and Coordination**: Make people fit create multiple AI agents wey fit work together, communicate, and coordinate to solve complex tasks.
- **Task Automation and Management**: Give ways to automate workflows wey get many steps, delegate tasks, and manage tasks between agents as things dey change.
- **Contextual Understanding and Adaptation**: Give agents ability to understand context, adjust to environments wey dey change, and make decisions based on real-time information.

So to summarize, agents make you fit do more, take automation to di next level, and create smarter systems wey fit adjust and learn from their environment.

## How to quickly create prototype, make changes, and improve wetin agent fit do?

Dis field dey change fast, but some things common to most AI Agent Frameworks fit help you quickly create prototype and make changes, namely module components, tools wey support collaboration, and real-time learning. Make we look into dem:

- **Use Modular Components**: AI SDKs get ready-made components like AI and Memory connectors, function calling with natural language or code plugins, prompt templates, and more.
- **Use Collaborative Tools**: Design agents with specific roles and tasks, so dem fit test and improve workflows wey dem dey do together.
- **Learn in Real-Time**: Set up feedback loops wey agents fit use to learn from interactions and change their behavior as things dey happen.

### Use Modular Components

SDKs like Microsoft Agent Framework get ready-made components like AI connectors, tool definitions, and agent management.

**How teams fit use dem**: Teams fit quickly put these components together to create working prototype without starting from scratch, so dem fit experiment and make changes fast.

**How e dey work for real life**: You fit use ready-made parser to pull information from user input, memory module to store and get data, and prompt generator to interact with users, all without building these components from scratch.

**Example code**. Make we look example of how you fit use Microsoft Agent Framework with `FoundryChatClient` to make di model answer user input by calling tools:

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

Wetin you fit see from dis example na how you fit use ready-made parser to pull important information from user input, like where flight booking request dey start from, where e dey go, and di date. Dis modular approach make you fit focus on di bigger-picture logic.

### Use Collaborative Tools

Frameworks like Microsoft Agent Framework make am easy to create multiple agents wey fit work together.

**How teams fit use dem**: Teams fit design agents with specific roles and tasks, so dem fit test and improve collaborative workflows and make di whole system work better.

**How e dey work for real life**: You fit create team of agents wey each agent get special work, like retrieving data, analyzing, or making decisions. These agents fit communicate and share information to achieve one common goal, like answering user question or completing task.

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

Wetin you see for di code wey come before na how you fit create task wey multiple agents go work together to analyze data. Each agent dey do specific work, and dem dey carry out di task by coordinating di agents to get di result dem want. When you create agents wey get special roles, you fit make task efficiency and performance better.

### Learn in Real-Time

Advanced frameworks get features for understanding context and adjusting in real time.

**How teams fit use dem**: Teams fit set up feedback loops wey agents fit use to learn from interactions and change their behavior as things dey happen, so their abilities go dey improve and get refined continuously.

**How e dey work for real life**: Agents fit analyze user feedback, environmental data, and task results to update their knowledge base, adjust how dem dey make decisions, and improve performance as time dey go. Dis learning process wey dey repeat make agents fit adjust to conditions and user preferences wey dey change, so di whole system go work better.

## Wetin be di differences between Microsoft Agent Framework and Microsoft Foundry Agent Service?

Plenty ways dey to compare these approaches, but make we look some important differences for how dem design am, wetin dem fit do, and di kind use cases dem target:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework provide SDKs for building agents and workflows with multiple agents. `FoundryChatClient` connect your application to model deployment inside Foundry project; e no create or publish agent wey Foundry dey manage. Di code and tools dey run inside di process wey dey call dem, and Azure identity provide access without key.

**Use Cases**: Building AI agents wey ready for production, with tool use, workflows wey get many steps, and enterprise integration scenarios.

Here be some important main ideas of Microsoft Agent Framework:

- **Agents**. `FoundryChatClient` na di model client. When you call `provider.as_agent()`, e create Agent Framework agent inside your application, with name, instructions, and tools. Di agent fit:
  - **Handle user messages** and generate answers using model deployment inside your Foundry project.
  - **Call tools** automatically based on wetin dey happen for di conversation.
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

- **Tools**. Di framework support defining tools as Python functions wey di agent fit call automatically. Dem dey register tools when dem dey create di agent:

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

- **Multi-Agent Coordination**. You fit create multiple agents with different specializations and coordinate their work:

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

- **Azure Identity Integration**. Di framework dey use `AzureCliCredential` (or `DefaultAzureCredential`) for secure authentication without key, so you no need to manage API keys directly.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (wey dem formerly call Azure AI Agent Service) na managed platform to build, deploy, and scale agents. E support prompt agents, voice-based prompt agents, and hosted agents, with models and tools wey Microsoft Foundry support.

Foundry provide identity, scaling, and observability. Di agent type wey you choose go decide whether Foundry go manage orchestration or run your own agent code.

Di main Python notebook dey run di agent for your kernel and send requests to di project's Responses API. To run di agent inside Foundry instead, create managed prompt agent, or deploy your framework code as hosted agent.

### Create managed prompt agent

Unlike `provider.as_agent()`, `project.agents.create_version()` dey save versioned definition inside your project. Dis example dey use configuration from [Course Setup](../00-course-setup/README.md). E ask menu assistant two questions for di same conversation, then e remove di conversation and di version wey e create.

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

Di harness na optional runtime for **new prompt agent**, e no be another agent type. Run di [harness creation and invocation sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) from di repository root after you don finish [Course Setup](../00-course-setup/README.md). E dey use di project endpoint and model deployment inside `.env`, create prompt agent with unique name, use agent-scoped Responses client to run am, then delete di conversation and agent.

Di sample ask di harness to create and read fictional itinerary inside its own isolated workspace. Di built-in workspace tools dey on by default, but model and tool availability depend on di project region and service policy. Di project need **Foundry User**, and di model must support reasoning and tool calling for region wey support di harness. Preview features fit change, and Microsoft no recommend Foundry harness preview for production. Di harness need explicit conversation and agent-scoped endpoint; no replace am with di project-level Responses endpoint or `previous_response_id`.

### Deploy hosted agent

Hosted agent dey run your framework code inside Foundry. Unlike di prompt-agent example wey dey above, dis option package and deploy application code and need di **Foundry Project Manager** role, compatible project/model, and hosted-agent requirements like Application Insights. Follow di [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) and its [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) for current end-to-end workflow to create, deploy, run, and clean up.

Di existing [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) show how framework code fit serve Responses protocol locally; e no mean say na Foundry deployment by itself. See [Lesson 16](../16-deploying-scalable-agents/README.md) for production deployment patterns.

### Main ideas

- **Agent version**: di model, instructions, and tools wey dem store inside Foundry. When you refer to di agent by name, di service go use dat definition for each turn.
- **Conversation**: di history wey dey for di service and wey both calls dey share. When you reuse its ID, menu assistant go understand wetin “it” mean.
- **Response**: di result of one turn, wey fit include text and tool calls. Read `output_text` to get text answer.

See di [Microsoft Foundry prompt-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for how di service lifecycle dey work and examples in other languages.

**Use Cases**: Dem design Microsoft Foundry Agent Service for enterprise applications wey need secure, scalable, and flexible AI agent deployment.

## Wetin be di difference between these approaches?
 
E look like say dem overlap, but some important differences dey for how dem design am, wetin dem fit do, and di kind use cases dem target:
 
- **Microsoft Agent Framework (MAF)**: Na SDK wey ready for production to build AI agents. E provide simple API to create agents with tool calling, conversation management, and Azure identity integration.
- **Microsoft Foundry Agent Service**: Na platform and deployment service for agents inside Microsoft Foundry. E get built-in connection to services like Azure OpenAI, Azure AI Search, Bing Search, and code execution.
 
You still no sure which one to choose?

### Use Cases
 
Make we see if we fit help you by going through some common use cases:
 
> Q: I dey build AI agent applications for production and I want to start quickly
>

>A: Microsoft Agent Framework na good choice. E provide simple, Pythonic API through `FoundryChatClient` wey let you define agents with tools and instructions with just a few lines of code.

>Q: I need enterprise-grade deployment with Azure integrations like Search and code execution
>
> A: Microsoft Foundry Agent Service na di best fit. Na platform service wey get built-in abilities for plenty models, Azure AI Search, Bing Search and Azure Functions. E make am easy to build your agents for Foundry Portal and deploy dem for big scale.
 
> Q: I still dey confused, just give me one option
>
> A: Start with Microsoft Agent Framework make you build your agents, then use Microsoft Foundry Agent Service wen you need deploy dem and scale dem for production. Dis approach go let you quickly make changes to your agent logic, while you get clear path to enterprise deployment.
 
Make we summarize di main differences for table:

| Framework | Wetin e focus on | Main concepts | Wetin dem dey use am do |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Streamlined agent SDK wey get tool calling | Agents, Tools, Azure Identity | Building AI agents, tool use, multi-step workflows |
| Microsoft Foundry Agent Service | Flexible models, enterprise security, Code generation, Tool calling | Modularity, Collaboration, Process Orchestration | Secure, scalable, and flexible AI agent deployment |

## Quick look at Microsoft agent types

Microsoft dey classify agents by platform, so di same word fit mean different choices. Start with one question: **who dey control di orchestration and runtime — Microsoft or you?** Orchestration mean to decide wetin go happen next: call model, use tool, or hand work over. Runtime na di environment wey dey carry out those steps.

No mix up dis question with di agent types based on behavior for Lesson 01. One goal-based travel assistant fit use different Microsoft platforms. Here, na how to build and run am you dey choose, no be to change wetin e dey try do. First decide how much of di agent's execution you need to control, then compare di platform options.

### Microsoft 365 Copilot

If your users dey work with Microsoft 365 Copilot, choose between adding to Copilot's own engine and connecting agent wey get its own engine. Both ways fit put agent for where people dey work; di main difference na who dey control its models and orchestration.

| Type | Wetin e be | Who dey run am | Build with |
| --- | --- | --- | --- |
| Declarative agent | E add your instructions, knowledge, and actions to Copilot's orchestrator and models. E inherit Microsoft 365 security, compliance, and Responsible AI requirements. | Na Microsoft dey run di engine inside Microsoft 365. No extra agent hosting. | Agent Builder or Copilot Studio; Work IQ Dev Tools na di current recommendation for supported pro-code scenarios. |
| Custom engine agent | E let you choose models, orchestration, knowledge, and skills for complex, autonomous, or agent-to-agent scenarios. | Di engine wey you choose dey run outside Copilot's built-in orchestration. Custom solutions need hosting outside Microsoft 365; Copilot Studio get managed option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

No choose based only on di app wey di agent dey show for. Experience for Teams or Outlook no mean say na declarative agent be am. If you need your own models and orchestration behind dat experience, think about custom engine agent instead. With custom engine, na you still dey responsible to make sure say your solution meet its security, compliance, and Responsible AI requirements.

### Microsoft Foundry Agent Service

For Azure, Foundry Agent Service get similar choice between configuration and code. Choose prompt agent when instructions, model, and tools describe wetin you need. Choose hosted agent when your application need to provide di framework and orchestration.

| Type | Wetin e be | Who dey run am | Choose am when |
| --- | --- | --- | --- |
| Prompt agent | Versioned configuration of model, instructions, and tools, wey dem dey call through Responses API. | Foundry dey run orchestration and runtime. | You want di quickest way wey no need you deploy orchestration code. |
| Prompt agent with Microsoft Copilot harness (preview) | Di same prompt-agent type, with optional managed harness runtime. | Foundry dey run di harness and its isolated workspace. | You need supported multi-step file, tool, or skill work and you dey okay with preview limitations. |
| Voice-based prompt agent | Real-time voice agent wey connect through Voice Live. | Foundry dey manage voice orchestration. | You need spoken interactions without hosting voice orchestration. |
| Hosted agent | Your code and framework, like Microsoft Agent Framework or LangGraph, wey dey run inside container. | Na you dey own di agent logic; Foundry dey provide endpoint, identity, scaling, and observability. | You need your own framework, state, middleware, or multi-agent orchestration. Na dis deployment path di course's Agent Framework code dey use. |

To call Foundry no mean say you must get saved agent. Call Responses API directly if your application dey provide di model, instructions, and tools for every request. No mix up dis option with saved prompt agent: di agent definition dey inside your application, no be inside versioned Foundry agent resource.

> [!NOTE]
> Foundry declarative workflows (preview) stop to dey available on 1 December 2026. Use code-based orchestration with Microsoft Agent Framework instead. Dis retirement no affect code-based orchestration for hosted agents. See di [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — na runtime, e no be new agent type

Harness na di engine wey dey surround di model and run di agent loop. Di **Microsoft Copilot harness (preview)** dey decide di next step while e dey run, call tools, apply skills, work with files for sandbox, and hand tasks over to subagents. Na Microsoft dey run dat loop and sandbox; you dey provide di knowledge, skills, and tools.

**For Foundry (public preview)**, wey dem announce on 28 October 2026, di harness na optional runtime for prompt agents. Your resource still be prompt agent, and you still dey call am through Responses API. To choose dis runtime no go change your agent to hosted agent.

E add built-in file-system, shell, web-fetch, and subagent tools, together with supported MCP tools and reusable skills wey dem package as folders with `SKILL.md`. Every conversation get its own sandboxed workspace. Connect dis idea to [context engineering for Lesson 12](../12-context-engineering/README.md): skills give di agent reusable procedures and supporting context for its work.

**For Copilot Studio (preview)**, di harness na another option instead of di standard harness. Describe di agent with natural language instead of writing explicit conversation topics. Skills replace prompt tools, hooks replace topics, and code interpreter dey built in. Memory (preview) dey add context from previous interactions; check [Lesson 13](../13-agent-memory/README.md) for di basic memory concepts. To build, test, evaluate, and use these agents fit use Copilot Credits through usage-based billing.

Check wetin preview no support before you choose am. For Foundry, choose di harness only when you dey create di agent; you no fit switch existing agent, and bring-your-own-model no dey supported. For Copilot Studio, you also choose am while creating, but di current documentation support creating harness-powered agent from standard-harness agent; e no support transfer back. No assume say both platforms get di same migration options. Microsoft no dey recommend di Foundry harness preview for production workloads.

### Which one I suppose choose?

> Q: My agent dey Teams or Outlook, and I want make Microsoft run everything.
>
> A: Choose declarative agent wey dey use Microsoft 365 Copilot's engine.

> Q: I want di fastest governed agent for Azure.
>
> A: Start with Foundry prompt agent.

> Q: My prompt agent need multi-step file, tool, and skill work, and preview dey okay.
>
> A: Think about prompt agent with Microsoft Copilot harness (preview).

> Q: I need my own framework, state, middleware, or multi-agent orchestration.
>
> A: Choose Foundry hosted agent.

> Q: I need my own models and orchestration, but users dey meet di agent inside Microsoft 365 Copilot.
>
> A: Choose custom engine agent.

Rule of thumb: **You want Microsoft to run di brain? Declarative or prompt agent. You need to own di brain? Custom engine or hosted agent.** Here, "brain" mean orchestration, no be only model selection.

### Check wetin you don learn

**1. Microsoft Copilot harness na new agent type?**

<details>
<summary>Answer</summary>

No. Na runtime choice; Foundry prompt agent still be prompt agent.
</details>

**2. Which Foundry agent type dey deploy Microsoft Agent Framework code?**

<details>
<summary>Answer</summary>

Hosted agent.
</details>

**3. Which Microsoft 365 agent type dey use Copilot's own orchestrator?**

<details>
<summary>Answer</summary>

Declarative agent.
</details>

## I fit integrate my existing Azure ecosystem tools directly, or I need standalone solutions?

Answer na yes, you fit integrate your existing Azure ecosystem tools directly, especially with Microsoft Foundry Agent Service, because dem build am to work well with other Azure services. For example, you fit integrate Bing, Azure AI Search, and Azure Functions. E also get deep integration with Microsoft Foundry.

Microsoft Agent Framework also dey integrate with Azure services through `FoundryChatClient` and Azure identity, wey dey let you call Azure services directly from your agent tools.

## Sample Codes

For Foundry notebook, complete di [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup). Di separate Azure OpenAI notebook dey call model directly; if e run well no mean say e don check your access to Foundry project.

- Portal exercise: [Create an agent in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Create and invoke a Foundry prompt agent with the Copilot harness (preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Deploy a hosted Agent Framework agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## You Get More Questions about AI Agent Frameworks?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, attend office hours and get answers to your AI Agents questions.

## References

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework overview</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Compare Microsoft 365 Copilot declarative and custom engine agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agents in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Deploy a hosted agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent sample</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Use the Microsoft Copilot harness with prompt agents (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness in Foundry announcement (28 October 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness in Copilot Studio (preview)</a>

## Lesson Wey Come Before

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

## Lesson Wey Go Come Next

[Understanding Agentic Design Patterns](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->