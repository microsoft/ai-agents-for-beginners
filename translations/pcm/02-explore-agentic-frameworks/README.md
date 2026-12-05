[![Exploring AI Agent Frameworks](../../../translated_images/pcm/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Click di pikin piksha wey dey up so to see video of dis lesson)_

# Explore AI Agent Frameworks

AI agent frameworks na software platforms wey dem design make e easy to create, deploy, and manage AI agents. Dem go give developers pre-built components, abstractions, and tools wey go make the development of complex AI systems easy.

Dem frameworks dey help developers focus on di special parts of their applications by giving standardized ways to handle common wahala for AI agent development. Dem dey increase scalability, accessibility, and efficiency for building AI systems.

## Introduction 

Dis lesson go cover:

- Wetin be AI Agent Frameworks and wetin dem fit make developers fit do?
- How teams fit use dem to quickly prototype, iterate, and improve their agent capabilities?
- Wetin be di difference between di frameworks and tools wey Microsoft create (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> and <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- I fit integrate my existing Azure ecosystem tools direct, or I go need standalone solutions?
- Wetin be Microsoft Foundry Agent Service and how e dey help me?
- Which Microsoft agent types fit your need, and how Microsoft Copilot harness (preview) dey change di runtime?

## Learning goals

Di goals for dis lesson na to help you understand:

- Di role of AI Agent Frameworks for AI development.
- How to use AI Agent Frameworks take build intelligent agents.
- Key capabilities wey AI Agent Frameworks fit enable.
- Di difference between Microsoft Agent Framework and Microsoft Foundry Agent Service.
- How to select Microsoft agent types by who dey manage orchestration and runtime, and how to tell agent type apart from Microsoft Copilot harness (preview).

## Wetin be AI Agent Frameworks and wetin dem fit make developers do?

Traditional AI Frameworks fit help you add AI to your apps and make di apps beta like dis:

- **Personalization**: AI fit check user behavior and preferences to give personalized recommendations, content, and experience dem.
Example: Streaming services like Netflix dey use AI to suggest movies and shows based on wetin user don watch before, make user enjoy well.
- **Automation and Efficiency**: AI fit do repeat tasks by itself, streamline workflows, and make operations more efficient.
Example: Customer service apps dey use AI-powered chatbots handle common questions, reduce response time and free human agents for beta wahala.
- **Enhanced User Experience**: AI fit make overall user experience beta by giving smart features like voice recognition, natural language processing, and predictive text.
Example: Virtual assistants like Siri and Google Assistant use AI to understand and respond to voice commands, make am easy for users to control their devices.

### All dis dey good, but why we still need AI Agent Framework?

AI Agent frameworks no be just regular AI frameworks. Dem dey designed to build intelligent agents wey fit interact with users, other agents, and di environment to meet specific goals. Dem agents fit behave autonomously, make decisions and adjust as conditions change. Make we see some key things wey AI Agent Frameworks fit do:

- **Agent Collaboration and Coordination**: Allow make multiple AI agents work together, communicate, and coordinate to solve difficult tasks.
- **Task Automation and Management**: Give ways to automate multi-step workflows, task delegation, and task management among agents.
- **Contextual Understanding and Adaptation**: Equip agents to understand context, adjust to changing environment, and make decisions based on live info.

So overall, agents make you do more, carry automation go higher level, build more intelligent systems wey fit adapt and learn from their surroundings.

## How to quickly prototype, iterate, and improve agent capabilities?

Dis kain area dey move fast, but some tins dey common among AI Agent Frameworks wey fit help you prototype and iterate quick quick, like module components, collaborative tools, and real-time learning. Make we break am down:

- **Use Modular Components**: AI SDKs get pre-built components like AI and Memory connectors, function calling with natural lang or code plugins, prompt templates, and more.
- **Leverage Collaborative Tools**: Design agents with special roles and tasks, so dem fit test and beta their teamwork processes.
- **Learn in Real-Time**: Put feedback loops wey agents go learn from interactions and adjust how dem behave dynamically.

### Use Modular Components

SDKs like Microsoft Agent Framework dey offer pre-built parts like AI connectors, tool definitions, and agent management.

**How teams fit use dem**: Teams fit quickly put together these components to create one working prototype without starting from the beginning, so dem fit try many things fast and improve quick quick.

**How e work for real life**: You fit use pre-built parser to take info from user input, memory module to store and collect data, and prompt generator to talk with users, all without having to build these parts yourself.

**Example code**. Make we look example how to use Microsoft Agent Framework with `FoundryChatClient` to make model respond to user input with tool calling:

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

Wetin you fit see from dis example na how you fit use pre-built parser to extract main info from user input like origin, destination, and travel date. Dis modular way make you fit focus on high-level logic.

### Leverage Collaborative Tools

Frameworks like Microsoft Agent Framework dey encourage creation of many agents weh fit work together.

**How teams fit use dem**: Teams fit design agents with unique roles and tasks, so dem fit test and improve their collaborative processes and make system work better.

**How e work for real life**: You fit make group of agents weh each one get special job like data retrieval, analysis, or decision making. Dem agents fit talk and share info to achieve one goal like answer user question or finish task.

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

Wetin you see for the code before na how you fit create one task weh many agents dey work together to analyze data. Each agent dey do one type work, and dem coordinate to reach result. By making agents with special roles, you fit make task more effective and fast.

### Learn in Real-Time

Advanced frameworks dey give real-time context understanding and adaptation capabilities.

**How teams fit use dem**: Teams fit put feedback loops weh agents go learn from interaction and adjust behavior dynamically, make dem improve non-stop.

**How e work for real life**: Agents fit check user feedback, environmental data, and task results to update their knowledge base, fix decision-making formula, and get better over time. Dis kain learning make agents fit adjust to changing environment and user preference, make system work better overall.

## Wetin be difference between Microsoft Agent Framework and Microsoft Foundry Agent Service?

Plenty ways dey to compare these two, but make we look main difference for their design, capabilities, and kind use cases dem fit serve:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework dey give one smooth SDK to build AI agents with `FoundryChatClient`. E allow developers build agents wey fit use Azure OpenAI models get built-in tool calling, manage conversations, and enterprise-grade security with Azure identity.

**Use Cases**: Build production-ready AI agents wey get tool use, multi-step workflows, and enterprise integration scenarios.

Here be some important base concepts of Microsoft Agent Framework:

- **Agents**. Agent na wetin you create with `FoundryChatClient` and fit configure with name, instructions, and tools. Di agent fit:
  - **Process user messages** and reply using Azure OpenAI models.
  - **Call tools** automatically based on conversation context.
  - **Maintain conversation state** for multiple interactions.

  Here na one code snippet wey show how to create agent:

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Tools**. Di framework fit define tools as Python functions weh the agent fit call automatically. Tools dey register when you create di agent:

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

- **Multi-Agent Coordination**. You fit create many agents with different specialties and make dem coordinate their work:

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

- **Azure Identity Integration**. Di framework dey use `AzureCliCredential` (or `DefaultAzureCredential`) for secure, keyless authentication, no need to manage API keys by yourself.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (wey dem use call Azure AI Agent Service before) na managed platform to build, deploy, and scale agents. E support prompt agents, voice-based prompt agents, and hosted agents, and e get models and tools wey dem provide for Microsoft Foundry.

Foundry dey provide identity, scaling, and observability. Your choice of agent type go decide if Foundry dey manage orchestration or make you run your own agent code.

Dis course dey use Microsoft Agent Framework with Foundry Agent Service V2. Deploy your framework code as hosted agent if na Foundry-managed hosting you want.

Preview status dey depend on capability. Microsoft Copilot harness (preview) na optional runtime, e no be status of full service.

SDK snippets and thread/run concepts below show old Agent Service API, no be di course V2 Responses API stack. Use di linked [current prompt-agent documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) for dat model. Old example dey create agent with user-defined tool:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Core concepts

Microsoft Foundry Agent Service get these core concepts:

- **Agent**. Microsoft Foundry Agent Service integrate with Microsoft Foundry. Inside Microsoft Foundry, AI Agent na "smart" microservice to answer questions (RAG), do actions, or fully automate workflows. E achieve dis by joining generative AI models with tools to access and interact with real-world data. See example agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    For dis example, agent e created with model `gpt-5-mini`, name `my-agent`, and instructions `You are helpful agent`. Di agent get tools and resources to do code interpretation tasks.

- **Thread and messages**. Thread na another important idea. E mean conversation or interaction between agent and user. Threads fit track conversation progress, keep context info, and manage interaction state. See example thread:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    For previous code, dem create thread. Then message go thread. By calling `create_and_process_run`, agent go do work on thread. Messages go come back and dem log am to see agent response. Messages show progress of conversation between user and agent. Also messages fit different types like text, image, or file—that na wetin agent work fit produce, example image or text response. As developer, you fit use this info to process response or show am to user.

- **Integrates with Microsoft Agent Framework**. Microsoft Foundry Agent Service dey work well with Microsoft Agent Framework, so you fit build agents with `FoundryChatClient` and deploy dem through Agent Service for production cases.

**Use Cases**: Microsoft Foundry Agent Service designed for enterprise apps wey need secure, scalable, and flexible AI agent deployment.

## Wetin be difference between these approaches?
 
E dey sound like overlap dey, but some key differences dey for design, capabilities, and use cases:
 
- **Microsoft Agent Framework (MAF)**: SDK ready for production to build AI agents. E get simple API to create agents with tool calling, conversation management, and Azure identity integration.
- **Microsoft Foundry Agent Service**: Platform and deployment service for agents for Microsoft Foundry. E get built-in connection to services like Azure OpenAI, Azure AI Search, Bing Search and code execution.
 
Still no sure which one to pick?

### Use Cases
 
Make we see if we fit help you by looking common use cases:
 
> Q: I dey build production AI agent apps and I want start fast
>

>A: Microsoft Agent Framework good choice. E get simple, Pythonic API via `FoundryChatClient` weh make you fit define agents with tools and instructions in just few lines of code.

>Q: I need enterprise grade deployment with Azure integration like Search and code execution
>
> A: Microsoft Foundry Agent Service na beta fit. Platform service wey get built-in capabilities for multiple models, Azure AI Search, Bing Search, and Azure Functions. E easy to build your agents for Foundry Portal and deploy large scale.
 
> Q: I still dey confused, just gimme one option
>
> A: Start with Microsoft Agent Framework to build your agents, then use Microsoft Foundry Agent Service when you want deploy and scale dem for production. This way, you fit move faster for agent logic development and still get enterprise deployment path clear.
 
Make we summarize key differences for table:

| Framework | Focus | Core Concepts | Use Cases |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Streamlined agent SDK wit tool calling | Agents, Tools, Azure Identity | Build AI agents, tool use, multi-step workflows |
| Microsoft Foundry Agent Service | Flexible models, enterprise security, Code generation, Tool calling | Modularity, Collaboration, Process Orchestration | Secure, scalable, and flexible AI agent deployment |

## Microsoft agent kain dem for eye

Microsoft dey classify agents by platform, so same word fit mean different tins. Start wit one question: **who dey control di orchestration and runtime — na Microsoft or na you?** Orchestration mean to decide wetin go happen next: call model, use tool, or make person do work. Di runtime na di environment wey go run dem steps.

Make you keep dat question separate from di behavior-based agent kain dem for Lesson 01. One goal-based travel assistant fit use plenti Microsoft platform. For here, na how you wan build and run am, no be to change di goal. First decide how much part of di agent execution you go control, then compare di platform choice dem.

### Microsoft 365 Copilot

If your users dey work for Microsoft 365 Copilot, choose whether to extend Copilot own engine or connect agent wey get im own engine. Both fit put agent where people dey work; di main difference na who dey control di models and orchestration.

| Type | Wetin e be | Who dey run am | Build wit |
| --- | --- | --- | --- |
| Declarative agent | Add your instructions, knowledge, and actions to Copilot orchestrator and models. E inherit Microsoft 365 security, compliance, and Responsible AI requirements. | Microsoft dey run engine for Microsoft 365. No extra agent hosting. | Agent Builder or Copilot Studio; Work IQ Dev Tools na di current recommendation for supported pro-code tins. |
| Custom engine agent | Make you fit choose models, orchestration, knowledge, and skills for complex, autonomous, or agent-to-agent tins. | Your engine dey run outside Copilot own orchestration. Custom solutions need to dey hosted outside Microsoft 365; Copilot Studio get managed option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

No make your choose base only on app wey agent dey. Teams or Outlook no mean say na declarative agent. If you need your own models and orchestration behind di experience, think about custom engine agent. Wit custom engine, you sef dey responsible to make sure say your solution meet security, compliance, and Responsible AI requirements.

### Microsoft Foundry Agent Service

For Azure, Foundry Agent Service get similar choice between configuration and code. Choose prompt agent when instructions, model, and tools describe wetin you need. Choose hosted agent when your app need to supply framework and orchestration.

| Type | Wetin e be | Who dey run am | Choose am when |
| --- | --- | --- | --- |
| Prompt agent | Versioned config of model, instructions, and tools, wey dey call through Responses API. | Foundry dey run orchestration and runtime. | You want fast route without to deploy orchestration code. |
| Voice-based prompt agent | Real-time voice agent wey connect through Voice Live. | Foundry dey manage voice orchestration. | You need spoken interactions without hosting voice orchestration. |
| Hosted agent | Your code and framework, like Microsoft Agent Framework or LangGraph, dey run for container. | You dey own agent logic; Foundry dey supply endpoint, identity, scaling, and observability. | You need your own framework, state, middleware, or multi-agent orchestration. Na dis deployment path for course Agent Framework code. |

To call Foundry no need saved agent. Call Responses API directly if your app dey supply model, instructions, and tools every time. Make this option different from saved prompt agent: di agent definition dey your app and no dey version for Foundry agent resource.

> [!NOTE]
> Foundry declarative workflows (preview) go retire for 1 December 2026. Use code-based orchestration wit Microsoft Agent Framework instead. Dis retirement no go affect code-based orchestration inside hosted agents. See [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — na runtime, no be new agent kind

Harness na engine wey dey round di model wey dey run di agent loop. Di **Microsoft Copilot harness (preview)** dey decide next step for runtime, dey call tools, apply skills, dey work wit files for sandbox, and dey delegate tasks to subagents. Microsoft dey run di loop and sandbox; you dey provide knowledge, skills, and tools.

**For Foundry (public preview)**, wey dem announce for 28 October 2026, di harness na optional runtime for prompt agents. Your resource still remain prompt agent and you still dey invoke am through Responses API. To select this runtime no mean say your agent don become hosted agent.

E add built-in file-system, shell, web-fetch, and subagent tools, together wit supported MCP tools and reusable skills packaged as folders wit `SKILL.md`. Each talk get separate sandboxed workspace. Connect dis idea to [context engineering for Lesson 12](../12-context-engineering/README.md): skills dey give agent reusable procedures and supporting context for work.

**For Copilot Studio (preview)**, di harness na alternative to di standard harness. Describe agent for natural language no be to write clear conversation topics. Skills dey take place of prompt tools, hooks take place of topics, and code interpreter dey built in. Memory (preview) dey add context from past interactions; check [Lesson 13](../13-agent-memory/README.md) for underlying memory ideas. To build, test, evaluate, and use these agents fit consume Copilot Credits through usage-based billing.

Make sure say you check preview boundary before you choose am. For Foundry, select harness only when you go create di agent; you no fit switch existing agent, and bring-your-own-model no dey support. For Copilot Studio, you also choose at creation, but current documentation let you create harness-powered agent from standard harness agent; no go fit transfer back. No think say di two platforms get same migration options. Microsoft no recommend Foundry harness preview for production workload.

### Which one I suppose choose?

> Q: My agent dey live for Teams or Outlook, and I want make Microsoft dey run everything.
>
> A: Choose declarative agent using Microsoft 365 Copilot engine.

> Q: I want fastest governed agent for Azure.
>
> A: Start wit Foundry prompt agent.

> Q: My prompt agent need multi-step file, tool, and skill work, and preview dey OK.
>
> A: Consider prompt agent wit Microsoft Copilot harness (preview).

> Q: I need my own framework, state, middleware, or multi-agent orchestration.
>
> A: Choose Foundry hosted agent.

> Q: I need my own models and orchestration, but users dey meet agent for Microsoft 365 Copilot.
>
> A: Choose custom engine agent.

Rule of thumb: **Want Microsoft to run di brain? Use declarative or prompt agent. Need to own di brain? Use custom engine or hosted agent.** Here, "brain" mean orchestration, no be only model selection.

### Knowledge check

**1. Is Microsoft Copilot harness new agent kain?**

<details>
<summary>Answer</summary>

No. Na runtime choice; Foundry prompt agent still remain prompt agent.
</details>

**2. Which Foundry agent type go deploy Microsoft Agent Framework code?**

<details>
<summary>Answer</summary>

Hosted agent.
</details>

**3. Which Microsoft 365 agent type dey use Copilot own orchestrator?**

<details>
<summary>Answer</summary>

Declarative agent.
</details>

## I fit integrate my current Azure ecosystem tools directly, or I need standalone solutions?

Di answer na yes, you fit integrate your current Azure ecosystem tools directly wit Microsoft Foundry Agent Service especially, as e don build to work well wit other Azure services. You fit for example integrate Bing, Azure AI Search, and Azure Functions. E still get deep integration wit Microsoft Foundry.

Microsoft Agent Framework dey integrate wit Azure services through `FoundryChatClient` and Azure identity, wey make you fit call Azure services directly from your agent tools.

## Sample Codes

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Get More Questions about AI Agent Frameworks?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, attend office hours and get your AI Agents questions answer.

## References

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework overview</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Compare Microsoft 365 Copilot declarative and custom engine agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service overview</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agents for Microsoft Foundry</a>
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