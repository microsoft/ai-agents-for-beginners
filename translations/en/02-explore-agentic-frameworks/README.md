[![Exploring AI Agent Frameworks](../../../translated_images/en/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Click the image above to view video of this lesson)_

# Explore AI Agent Frameworks

AI agent frameworks are software platforms designed to simplify the creation, deployment, and management of AI agents. These frameworks provide developers with pre-built components, abstractions, and tools that streamline the development of complex AI systems.

These frameworks help developers focus on the unique aspects of their applications by providing standardized approaches to common challenges in AI agent development. They enhance scalability, accessibility, and efficiency in building AI systems.

## Introduction 

This lesson will cover:

- What are AI Agent Frameworks and what do they enable developers to achieve?
- How can teams use these to quickly prototype, iterate, and improve their agent’s capabilities?
- What are the differences between the frameworks and tools created by Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> and the <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Can I integrate my existing Azure ecosystem tools directly, or do I need standalone solutions?
- What is Microsoft Foundry Agent Service and how is this helping me?
- Which Microsoft agent types fit your needs, and how does the Microsoft Copilot harness (preview) change the runtime?

## Learning goals

The goals of this lesson are to help you understand:

- The role of AI Agent Frameworks in AI development.
- How to leverage AI Agent Frameworks to build intelligent agents.
- Key capabilities enabled by AI Agent Frameworks.
- The differences between the Microsoft Agent Framework and Microsoft Foundry Agent Service.
- How to choose Microsoft agent types by who owns orchestration and runtime, and distinguish an agent type from the Microsoft Copilot harness (preview).

## What are AI Agent Frameworks and what do they enable developers to do?

Traditional AI Frameworks can help you integrate AI into your apps and make these apps better in the following ways:

- **Personalization**: AI can analyze user behavior and preferences to provide personalized recommendations, content, and experiences.
Example: Streaming services like Netflix use AI to suggest movies and shows based on viewing history, enhancing user engagement and satisfaction.
- **Automation and Efficiency**: AI can automate repetitive tasks, streamline workflows, and improve operational efficiency.
Example: Customer service apps use AI-powered chatbots to handle common inquiries, reducing response times and freeing up human agents for more complex issues.
- **Enhanced User Experience**: AI can improve the overall user experience by providing intelligent features such as voice recognition, natural language processing, and predictive text.
Example: Virtual assistants like Siri and Google Assistant use AI to understand and respond to voice commands, making it easier for users to interact with their devices.

### That all sounds great right, so why do we need the AI Agent Framework?

AI Agent frameworks represent something more than just AI frameworks. They are designed to enable the creation of intelligent agents that can interact with users, other agents, and the environment to achieve specific goals. These agents can exhibit autonomous behavior, make decisions, and adapt to changing conditions. Let's look at some key capabilities enabled by AI Agent Frameworks:

- **Agent Collaboration and Coordination**: Enable the creation of multiple AI agents that can work together, communicate, and coordinate to solve complex tasks.
- **Task Automation and Management**: Provide mechanisms for automating multi-step workflows, task delegation, and dynamic task management among agents.
- **Contextual Understanding and Adaptation**: Equip agents with the ability to understand context, adapt to changing environments, and make decisions based on real-time information.

So in summary, agents allow you to do more, to take automation to the next level, to create more intelligent systems that can adapt and learn from their environment.

## How to quickly prototype, iterate, and improve the agent’s capabilities?

This is a fast-moving landscape, but there are some things that are common across most AI Agent Frameworks that can help you quickly prototype and iterate namely module components, collaborative tools, and real-time learning. Let's dive into these:

- **Use Modular Components**: AI SDKs offer pre-built components such as AI and Memory connectors, function calling using natural language or code plugins, prompt templates, and more.
- **Leverage Collaborative Tools**: Design agents with specific roles and tasks, enabling them to test and refine collaborative workflows.
- **Learn in Real-Time**: Implement feedback loops where agents learn from interactions and adjust their behavior dynamically.

### Use Modular Components

SDKs like the Microsoft Agent Framework offer pre-built components such as AI connectors, tool definitions, and agent management.

**How teams can use these**: Teams can quickly assemble these components to create a functional prototype without starting from scratch, allowing for rapid experimentation and iteration.

**How it works in practice**: You can use a pre-built parser to extract information from user input, a memory module to store and retrieve data, and a prompt generator to interact with users, all without having to build these components from scratch.

**Example code**. Let's look at an example of how you can use the Microsoft Agent Framework with `FoundryChatClient` to have the model respond to user input with tool calling:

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

What you can see from this example is how you can leverage a pre-built parser to extract key information from user input, such as the origin, destination, and date of a flight booking request. This modular approach allows you to focus on the high-level logic.

### Leverage Collaborative Tools

Frameworks like the Microsoft Agent Framework facilitate the creation of multiple agents that can work together.

**How teams can use these**: Teams can design agents with specific roles and tasks, enabling them to test and refine collaborative workflows and improve overall system efficiency.

**How it works in practice**: You can create a team of agents where each agent has a specialized function, such as data retrieval, analysis, or decision-making. These agents can communicate and share information to achieve a common goal, such as answering a user query or completing a task.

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

What you see in the previous code is how you can create a task that involves multiple agents working together to analyze data. Each agent performs a specific function, and the task is executed by coordinating the agents to achieve the desired outcome. By creating dedicated agents with specialized roles, you can improve task efficiency and performance.

### Learn in Real-Time

Advanced frameworks provide capabilities for real-time context understanding and adaptation.

**How teams can use these**: Teams can implement feedback loops where agents learn from interactions and adjust their behavior dynamically, leading to continuous improvement and refinement of capabilities.

**How it works in practice**: Agents can analyze user feedback, environmental data, and task outcomes to update their knowledge base, adjust decision-making algorithms, and improve performance over time. This iterative learning process enables agents to adapt to changing conditions and user preferences, enhancing overall system effectiveness.

## What are the differences between the Microsoft Agent Framework and Microsoft Foundry Agent Service?

There are many ways to compare these approaches, but let's look at some key differences in terms of their design, capabilities, and target use cases:

## Microsoft Agent Framework (MAF)

The Microsoft Agent Framework provides SDKs for building agents and multi-agent workflows. `FoundryChatClient` connects your application to a model deployment in a Foundry project; it does not create or publish a Foundry-managed agent. The code and tools run in the calling process, and Azure identity provides keyless access.

**Use Cases**: Building production-ready AI agents with tool use, multi-step workflows, and enterprise integration scenarios.

Here are some important core concepts of the Microsoft Agent Framework:

- **Agents**. `FoundryChatClient` is the model client. Calling `provider.as_agent()` creates an Agent Framework agent in your application, configured with a name, instructions, and tools. The agent can:
  - **Process user messages** and generate responses using a model deployment in your Foundry project.
  - **Call tools** automatically based on the conversation context.
  - **Continue a conversation** when your application reuses the same thread.

  Here is a code snippet showing how to create an agent:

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

- **Tools**. The framework supports defining tools as Python functions that the agent can invoke automatically. Tools are registered when creating the agent:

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

- **Multi-Agent Coordination**. You can create multiple agents with different specializations and coordinate their work:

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

- **Azure Identity Integration**. The framework uses `AzureCliCredential` (or `DefaultAzureCredential`) for secure, keyless authentication, eliminating the need to manage API keys directly.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (formerly Azure AI Agent Service) is a managed platform for building, deploying, and scaling agents. It supports prompt agents, voice-based prompt agents, and hosted agents, with supported models and tools from Microsoft Foundry.

Foundry provides identity, scaling, and observability. Your choice of agent type determines whether Foundry manages orchestration or runs your own agent code.

The main Python notebook runs the agent in your kernel and sends requests to the project's Responses API. To run the agent in Foundry instead, create a managed prompt agent, or deploy your framework code as a hosted agent.

### Create a managed prompt agent

Unlike `provider.as_agent()`, `project.agents.create_version()` saves a versioned definition in your project. This example uses the configuration from [Course Setup](../00-course-setup/README.md). It asks a menu assistant two questions in the same conversation, then removes the conversation and the version it created.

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

### Create a prompt agent with the Microsoft Copilot harness (preview)

The harness is an optional runtime for a **new prompt agent**, not another agent type. Run the [harness creation and invocation sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) from the repository root after completing [Course Setup](../00-course-setup/README.md). It uses the project endpoint and model deployment in `.env`, creates a uniquely named prompt agent, invokes it through an agent-scoped Responses client, then deletes the conversation and agent.

The sample asks the harness to create and read a fictional itinerary in its isolated workspace. The built-in workspace tools are enabled by default, but model and tool availability depends on the project region and service policy. The project needs **Foundry User**, and the model must support reasoning and tool calling in a region that supports the harness. Preview features can change, and Microsoft doesn't recommend the Foundry harness preview for production. The harness requires an explicit conversation and the agent-scoped endpoint; don't replace it with the project-level Responses endpoint or `previous_response_id`.

### Deploy a hosted agent

A hosted agent runs your framework code in Foundry. Unlike the prompt-agent example above, this path packages and deploys application code and needs the **Foundry Project Manager** role, a compatible project/model, and hosted-agent prerequisites such as Application Insights. Follow the [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) and its [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) for a current end-to-end create, deploy, invoke, and cleanup workflow.

The existing [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) demonstrates how framework code can serve the Responses protocol locally; it is not, by itself, a Foundry deployment. See [Lesson 16](../16-deploying-scalable-agents/README.md) for production deployment patterns.

### Core concepts

- **Agent version**: the model, instructions and tools stored in Foundry. Referencing the agent by name lets the service use that definition on each turn.
- **Conversation**: the service-side history shared by both calls. Reusing its ID lets the menu assistant understand what “it” refers to.
- **Response**: the result of one turn, which can include text and tool calls. Read `output_text` for a text answer.

See the [Microsoft Foundry prompt-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for the service lifecycle and examples in other languages.

**Use Cases**: Microsoft Foundry Agent Service is designed for enterprise applications that require secure, scalable, and flexible AI agent deployment.

## What's the difference between these approaches?
 
It does sound like there is overlap, but there are some key differences in terms of their design, capabilities, and target use cases:
 
- **Microsoft Agent Framework (MAF)**: Is a production-ready SDK for building AI agents. It provides a streamlined API for creating agents with tool calling, conversation management, and Azure identity integration.
- **Microsoft Foundry Agent Service**: Is a platform and deployment service in Microsoft Foundry for agents. It offers built-in connectivity to services like Azure OpenAI, Azure AI Search, Bing Search and code execution.
 
Still not sure which one to choose?

### Use Cases
 
Let's see if we can help you by going through some common use cases:
 
> Q: I'm building production AI agent applications and want to get started quickly
>

>A: The Microsoft Agent Framework is a great choice. It provides a simple, Pythonic API via `FoundryChatClient` that lets you define agents with tools and instructions in just a few lines of code.

>Q: I need enterprise-grade deployment with Azure integrations like Search and code execution
>
> A: Microsoft Foundry Agent Service is the best fit. It's a platform service that provides built-in capabilities for multiple models, Azure AI Search, Bing Search and Azure Functions. It makes it easy to build your agents in the Foundry Portal and deploy them at scale.
 
> Q: I'm still confused, just give me one option
>
> A: Start with the Microsoft Agent Framework to build your agents, and then use Microsoft Foundry Agent Service when you need to deploy and scale them in production. This approach lets you iterate quickly on your agent logic while having a clear path to enterprise deployment.
 
Let's summarize the key differences in a table:

| Framework | Focus | Core Concepts | Use Cases |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Streamlined agent SDK with tool calling | Agents, Tools, Azure Identity | Building AI agents, tool use, multi-step workflows |
| Microsoft Foundry Agent Service | Flexible models, enterprise security, Code generation, Tool calling | Modularity, Collaboration, Process Orchestration | Secure, scalable, and flexible AI agent deployment |

## Microsoft agent types at a glance

Microsoft classifies agents by platform, so the same word can describe different choices. Start with one question: **who owns the orchestration and runtime — Microsoft or you?** Orchestration means deciding what happens next: call a model, use a tool, or delegate work. The runtime is the environment that carries out those steps.

Keep that question separate from the behavior-based agent types in Lesson 01. A goal-based travel assistant might use several different Microsoft platforms. Here, you're choosing how to build and run it, not changing its goal. First decide how much of the agent's execution you need to own, then compare the platform options.

### Microsoft 365 Copilot

If your users work in Microsoft 365 Copilot, choose between extending Copilot's own engine and connecting an agent with its own engine. Both approaches can put an agent where people work; the important difference is who controls its models and orchestration.

| Type | What it is | Who runs it | Build with |
| --- | --- | --- | --- |
| Declarative agent | Adds your instructions, knowledge, and actions to Copilot's orchestrator and models. Inherits Microsoft 365 security, compliance, and Responsible AI requirements. | Microsoft runs the engine in Microsoft 365. No extra agent hosting. | Agent Builder or Copilot Studio; Work IQ Dev Tools is the current recommendation for supported pro-code scenarios. |
| Custom engine agent | Lets you choose models, orchestration, knowledge, and skills for complex, autonomous, or agent-to-agent scenarios. | Your chosen engine runs outside Copilot's built-in orchestration. Custom solutions require hosting outside Microsoft 365; Copilot Studio provides a managed option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Don't choose only by the app where the agent appears. A Teams or Outlook experience doesn't automatically mean a declarative agent. If you need your own models and orchestration behind that experience, consider a custom engine agent instead. With a custom engine, you're also responsible for ensuring that your solution meets its security, compliance, and Responsible AI requirements.

### Microsoft Foundry Agent Service

In Azure, Foundry Agent Service offers a similar choice between configuration and code. Choose a prompt agent when instructions, a model, and tools describe what you need. Choose a hosted agent when your application needs to supply the framework and orchestration.

| Type | What it is | Who runs it | Choose it when |
| --- | --- | --- | --- |
| Prompt agent | A versioned configuration of model, instructions, and tools, invoked through the Responses API. | Foundry runs orchestration and runtime. | You want the fastest path without deploying orchestration code. |
| Prompt agent with Microsoft Copilot harness (preview) | The same prompt-agent type, with an optional managed harness runtime. | Foundry runs the harness and its isolated workspace. | You need supported multi-step file, tool, or skill work and accept preview limitations. |
| Voice-based prompt agent | A real-time voice agent connected through Voice Live. | Foundry manages voice orchestration. | You need spoken interactions without hosting voice orchestration. |
| Hosted agent | Your code and framework, such as Microsoft Agent Framework or LangGraph, running in a container. | You own the agent logic; Foundry supplies the endpoint, identity, scaling, and observability. | You need your own framework, state, middleware, or multi-agent orchestration. This is the deployment path for the course's Agent Framework code. |

Calling Foundry doesn't require a saved agent. Call the Responses API directly if your application supplies the model, instructions, and tools on each request. Keep this option distinct from a saved prompt agent: the agent definition lives in your application rather than in a versioned Foundry agent resource.

> [!NOTE]
> Foundry declarative workflows (preview) retired on 1 December 2026. Use code-based orchestration with Microsoft Agent Framework instead. This retirement doesn't affect code-based orchestration in hosted agents. See the [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — a runtime, not a new agent type

A harness is the engine around the model that runs the agent loop. The **Microsoft Copilot harness (preview)** decides the next step at runtime, calls tools, applies skills, works with files in a sandbox, and delegates tasks to subagents. Microsoft runs that loop and sandbox; you supply the knowledge, skills, and tools.

**In Foundry (public preview)**, announced on 28 October 2026, the harness is an optional runtime for prompt agents. Your resource stays a prompt agent, and you still invoke it through the Responses API. Selecting this runtime doesn't turn your agent into a hosted agent.

It adds built-in file-system, shell, web-fetch, and subagent tools, alongside supported MCP tools and reusable skills packaged as folders with `SKILL.md`. Each conversation gets a separate sandboxed workspace. Connect this idea to [context engineering in Lesson 12](../12-context-engineering/README.md): skills give the agent reusable procedures and supporting context for its work.

**In Copilot Studio (preview)**, the harness is an alternative to the standard harness. Describe the agent in natural language rather than authoring explicit conversation topics. Skills replace prompt tools, hooks replace topics, and code interpreter is built in. Memory (preview) adds context from previous interactions; review [Lesson 13](../13-agent-memory/README.md) for the underlying memory concepts. Building, testing, evaluating, and using these agents can consume Copilot Credits through usage-based billing.

Check preview boundaries before choosing it. In Foundry, select the harness only when creating the agent; you can't switch an existing agent, and bring-your-own-model isn't supported. In Copilot Studio, you also choose at creation, but the current documentation supports creating a harness-powered agent from a standard-harness agent; transfer back isn't supported. Don't assume the two platforms have identical migration options. Microsoft doesn't recommend the Foundry harness preview for production workloads.

### Which should I choose?

> Q: My agent lives in Teams or Outlook, and I want Microsoft to run everything.
>
> A: Choose a declarative agent using Microsoft 365 Copilot's engine.

> Q: I want the fastest governed agent in Azure.
>
> A: Start with a Foundry prompt agent.

> Q: My prompt agent needs multi-step file, tool, and skill work, and preview is OK.
>
> A: Consider a prompt agent with the Microsoft Copilot harness (preview).

> Q: I need my own framework, state, middleware, or multi-agent orchestration.
>
> A: Choose a Foundry hosted agent.

> Q: I need my own models and orchestration, but users meet the agent in Microsoft 365 Copilot.
>
> A: Choose a custom engine agent.

Rule of thumb: **Want Microsoft to run the brain? Declarative or prompt agent. Need to own the brain? Custom engine or hosted agent.** Here, "brain" means orchestration, not just model selection.

### Knowledge check

**1. Is the Microsoft Copilot harness a new agent type?**

<details>
<summary>Answer</summary>

No. It's a runtime choice; a Foundry prompt agent stays a prompt agent.
</details>

**2. Which Foundry agent type deploys Microsoft Agent Framework code?**

<details>
<summary>Answer</summary>

A hosted agent.
</details>

**3. Which Microsoft 365 agent type uses Copilot's own orchestrator?**

<details>
<summary>Answer</summary>

A declarative agent.
</details>

## Can I integrate my existing Azure ecosystem tools directly, or do I need standalone solutions?

The answer is yes, you can integrate your existing Azure ecosystem tools directly with Microsoft Foundry Agent Service especially, as it has been built to work seamlessly with other Azure services. You could for example integrate Bing, Azure AI Search, and Azure Functions. There's also deep integration with Microsoft Foundry.

The Microsoft Agent Framework also integrates with Azure services through `FoundryChatClient` and Azure identity, letting you call Azure services directly from your agent tools.

## Sample Codes

For the Foundry notebook, complete the [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup). The separate Azure OpenAI notebook calls a model directly; a successful run there does not check access to your Foundry project.

- Portal exercise: [Create an agent in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Create and invoke a Foundry prompt agent with the Copilot harness (preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Deploy a hosted Agent Framework agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Got More Questions about AI Agent Frameworks?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet with other learners, attend office hours and get your AI Agents questions answered.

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

## Previous Lesson

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

## Next Lesson

[Understanding Agentic Design Patterns](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->