[![探索 AI 智能体框架](../../../translated_images/zh-CN/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(点击上方图片观看本课视频)_

# 探索 AI 智能体框架

AI 智能体框架是旨在简化 AI 智能体创建、部署和管理的软件平台。这些框架提供预构建组件、抽象层和工具，简化复杂 AI 系统的开发流程。

这些框架为 AI 智能体开发中的常见挑战提供标准化解决方案，帮助开发人员专注于应用程序的独特方面。它们提高了构建 AI 系统的可扩展性、易用性和效率。

## 简介 

本课将介绍：

- 什么是 AI 智能体框架？它们能帮助开发人员实现什么？
- 团队如何利用这些框架快速制作原型、迭代并提升智能体的能力？
- Microsoft 创建的框架和工具之间有何区别 (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 与 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接集成现有的 Azure 生态系统工具吗？还是需要使用独立解决方案？
- 什么是 Microsoft Foundry Agent Service？它如何为我提供帮助？
- 哪种 Microsoft 智能体类型适合你的需求？Microsoft Copilot harness (预览版) 会如何改变运行时？

## 学习目标

本课旨在帮助你了解：

- AI 智能体框架在 AI 开发中的作用。
- 如何利用 AI 智能体框架构建智能体。
- AI 智能体框架提供的关键功能。
- Microsoft Agent Framework 与 Microsoft Foundry Agent Service 之间的区别。
- 如何根据编排和运行时的所有者选择 Microsoft 智能体类型，以及如何区分智能体类型与 Microsoft Copilot harness (预览版).

## 什么是 AI 智能体框架？它们能帮助开发人员实现什么？

传统 AI 框架可以帮助你将 AI 集成到应用中，并通过以下方式改进这些应用：

- <strong>个性化</strong>: AI 可以分析用户行为和偏好，提供个性化的推荐、内容和体验。
例如，Netflix 等流媒体服务会根据观看历史推荐电影和节目，从而提升用户参与度和满意度。
- <strong>自动化和效率</strong>: AI 可以自动执行重复性任务、简化工作流程并提高运营效率。
例如，客户服务应用会使用 AI 驱动的聊天机器人处理常见咨询，缩短响应时间，并让人工客服有更多精力处理复杂问题。
- <strong>提升用户体验</strong>: AI 可以通过提供语音识别、自然语言处理和预测文本等智能功能，改善整体用户体验。
例如，Siri 和 Google Assistant 等虚拟助手会使用 AI 理解并响应语音命令，让用户更轻松地与设备交互。

### 这些听起来都很不错，对吧？那么，我们为什么还需要 AI 智能体框架？

AI 智能体框架不只是 AI 框架。它们旨在支持创建能够与用户、其他智能体和环境交互以实现特定目标的智能体。这些智能体可以自主行动、做出决策，并适应不断变化的条件。下面来看看 AI 智能体框架提供的一些关键功能：

- <strong>智能体协作与协调</strong>: 支持创建多个 AI 智能体，使它们能够协同工作、相互通信和协调，以解决复杂任务。
- <strong>任务自动化与管理</strong>: 提供机制，用于自动执行多步骤工作流程、委派任务，以及在智能体之间动态管理任务。
- <strong>上下文理解与适应</strong>: 赋予智能体理解上下文、适应不断变化的环境并根据实时信息做出决策的能力。

总而言之，智能体让你能做得更多，将自动化提升到新的水平，并创建更智能的系统，使其能够适应环境并从中学习。

## 如何快速制作原型、迭代并提升智能体的能力？

这个领域发展迅速，但大多数 AI 智能体框架都有一些共通之处，可以帮助你快速制作原型并迭代，具体来说就是模块化组件、协作工具和实时学习。下面我们来详细了解：

- <strong>使用模块化组件</strong>: AI SDK 提供预构建组件，例如 AI 和记忆连接器、使用自然语言或代码插件进行函数调用的功能、提示模板等。
- <strong>利用协作工具</strong>: 为智能体设计特定角色和任务，使其能够测试和改进协作工作流程。
- <strong>实时学习</strong>: 实现反馈循环，让智能体从交互中学习并动态调整行为。

### 使用模块化组件

Microsoft Agent Framework 等 SDK 提供预构建组件，例如 AI 连接器、工具定义和智能体管理功能。

<strong>团队如何使用这些组件</strong>: 团队可以快速组合这些组件，创建功能原型，而不必从头开始，从而快速进行实验和迭代。

<strong>实际工作方式</strong>: 你可以使用预构建的分析器从用户输入中提取信息，使用记忆模块存储和检索数据，并使用提示生成器与用户交互，而无需从头构建这些组件。

<strong>示例代码</strong>. 下面来看一个示例，了解如何将 Microsoft Agent Framework 与 `FoundryChatClient` 配合使用，让模型通过调用工具来响应用户输入：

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

从这个示例可以看到，你可以利用预构建的分析器从用户输入中提取关键信息，例如航班预订请求中的出发地、目的地和日期。这种模块化方法让你可以专注于高层逻辑。

### 利用协作工具

Microsoft Agent Framework 等框架便于创建多个可以协同工作的智能体。

<strong>团队如何使用这些组件</strong>: 团队可以为智能体设计特定角色和任务，以便测试和改进协作工作流程，并提高整体系统效率。

<strong>实际工作方式</strong>: 你可以创建一个智能体团队，其中每个智能体都有专门的功能，例如数据检索、分析或决策。这些智能体可以相互通信并共享信息，以实现共同目标，例如回答用户问题或完成任务。

**示例代码 (Microsoft Agent Framework)**:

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

在前面的代码中，你可以看到如何创建一项由多个智能体协同完成的数据分析任务。每个智能体执行特定功能，而任务则通过协调这些智能体来完成，以实现预期结果。通过创建具有专门角色的专用智能体，你可以提高任务效率和性能。

### 实时学习

高级框架具备实时理解上下文并进行适应的能力。

<strong>团队如何使用这些组件</strong>: 团队可以实现反馈循环，让智能体从交互中学习并动态调整行为，从而持续改进和完善其能力。

<strong>实际工作方式</strong>: 智能体可以分析用户反馈、环境数据和任务结果，以更新其知识库、调整决策算法并逐步提高性能。这种迭代学习过程使智能体能够适应不断变化的条件和用户偏好，从而提升整体系统的有效性。

## Microsoft Agent Framework 与 Microsoft Foundry Agent Service 之间有何区别？

比较这些方法的方式有很多，下面来看看它们在设计、功能和目标用例方面的一些主要区别：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用于构建智能体和多智能体工作流的 SDK。 `FoundryChatClient` 将你的应用连接到 Foundry 项目中的模型部署；它不会创建或发布由 Foundry 管理的智能体。代码和工具在调用进程中运行，Azure 标识则提供无密钥访问。

<strong>用例</strong>: 构建可用于生产环境的 AI 智能体，支持工具使用、多步骤工作流和企业集成场景。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>智能体</strong>. `FoundryChatClient` 是模型客户端。调用 `provider.as_agent()` 会在你的应用程序中创建一个 Agent Framework 智能体，并为其配置名称、指令和工具。该智能体可以：
  - <strong>处理用户消息</strong> 并使用 Foundry 项目中的模型部署生成响应。
  - <strong>调用工具</strong> 根据对话上下文自动调用。
  - <strong>继续对话</strong> 当你的应用程序重复使用同一个线程时。

  下面的代码片段展示了如何创建智能体：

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

- <strong>工具</strong>. 该框架支持将 Python 函数定义为工具，供智能体自动调用。创建智能体时注册工具：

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

- <strong>多智能体协调</strong>. 你可以创建多个具有不同专长的智能体，并协调它们的工作：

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

- **Azure 标识集成**. 该框架使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 进行安全的无密钥身份验证，无需直接管理 API 密钥。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (以前称为 Azure AI Agent Service) 是一个用于构建、部署和扩展智能体的托管平台。它支持提示智能体、语音提示智能体和托管智能体，并提供 Microsoft Foundry 中支持的模型和工具。

Foundry 提供标识、扩展和可观测性功能。你选择的智能体类型决定了由 Foundry 管理编排，还是运行你自己的智能体代码。

主 Python 笔记本会在你的内核中运行智能体，并向项目的 Responses API 发送请求。如果要改为在 Foundry 中运行智能体，请创建托管提示智能体，或将框架代码部署为托管智能体。

### 创建托管提示智能体

与 `provider.as_agent()`, `project.agents.create_version()` 不同，后者会在你的项目中保存一个带版本的定义。此示例使用 [课程设置](../00-course-setup/README.md)中的配置。它会让菜单助手在同一对话中回答两个问题，然后删除该对话和创建的版本。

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

### 使用 Microsoft Copilot harness 创建提示智能体 (预览版)

harness 是一个可选运行时，适用于 <strong>新的提示智能体</strong>, 而不是另一种智能体类型。请从存储库根目录运行 [harness 创建和调用示例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) ，并先完成 [课程设置](../00-course-setup/README.md)。该示例使用项目终结点和模型部署 `.env`，创建一个名称唯一的提示智能体，通过智能体专用的 Responses 客户端调用它，然后删除对话和智能体。

该示例要求 harness 在其隔离的工作区中创建并读取虚构的行程。内置工作区工具默认启用，但模型和工具的可用性取决于项目区域和服务策略。项目需要 **Foundry 用户**, ，并且模型必须支持推理和工具调用，且所在区域须支持 harness。预览功能可能会发生变化，Microsoft 不建议将 Foundry harness 预览版用于生产环境。harness 需要显式指定对话和智能体专用终结点；请勿将其替换为项目级 Responses 终结点或 `previous_response_id`.

### 部署托管智能体

托管智能体会在 Foundry 中运行你的框架代码。与上面的提示智能体示例不同，此方式需要打包并部署应用程序代码，还需要具备 **Foundry 项目管理员** 角色、兼容的项目/模型，以及 Application Insights 等托管智能体先决条件。请参阅 [托管智能体快速入门](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) 了解最新的端到端创建、部署、调用和清理工作流。

现有的 [第 14 课 LangGraph Responses 主机](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 演示了框架代码如何在本地提供 Responses 协议服务；它本身并不是 Foundry 部署。请参阅 [第 16 课](../16-deploying-scalable-agents/README.md) 了解生产部署模式。

### 核心概念

- <strong>智能体版本</strong>: 存储在 Foundry 中的模型、指令和工具。按名称引用智能体后，服务会在每一轮对话中使用该定义。
- <strong>对话</strong>: 服务端保存的历史记录，由两次调用共享。重复使用其 ID 后，菜单助手就能理解“它”指的是什么。
- <strong>响应</strong>: 单轮对话的结果，其中可以包含文本和工具调用。要读取文本答案，请使用 `output_text` 。

请参阅 [Microsoft Foundry 提示智能体快速入门](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ，了解服务生命周期和其他语言的示例。

<strong>用例</strong>: Microsoft Foundry Agent Service 专为需要安全、可扩展且灵活地部署 AI 智能体的企业应用而设计。

## 这些方法有何区别？
 
这两种方法听起来确实有重叠之处，但它们在设计、功能和目标用例方面存在一些主要区别：
 
- **Microsoft Agent Framework (MAF)**: 是一个可用于生产环境的 AI 智能体构建 SDK。它提供精简的 API，用于创建支持工具调用、对话管理和 Azure 标识集成的智能体。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中面向智能体的平台和部署服务。它内置了与 Azure OpenAI、Azure AI Search、Bing Search 和代码执行等服务的连接能力。
 
还是不知道该选哪一个？

### 用例
 
下面通过一些常见用例，看看能否帮助你做出选择：
 
> 问：我正在构建生产级 AI 智能体应用，希望快速上手
>

>答：Microsoft Agent Framework 是一个很好的选择。它通过 `FoundryChatClient` 提供简单、符合 Python 风格的 API，只需几行代码即可定义带有工具和指令的智能体。

>问：我需要具备企业级部署能力，并集成 Search 和代码执行等 Azure 服务
>
> 答：Microsoft Foundry Agent Service 最适合。它是一项平台服务，为多个模型、Azure AI Search、Bing Search 和 Azure Functions 提供内置功能。借助它，你可以轻松地在 Foundry 门户中构建智能体，并大规模部署。
 
> 问：我还是不太明白，直接给我一个选项吧
>
> 答：先使用 Microsoft Agent Framework 构建智能体，然后在需要将其部署到生产环境并进行扩展时，使用 Microsoft Foundry Agent Service。这种方法既能让你快速迭代智能体逻辑，也为企业级部署提供了清晰的路径。
 
让我们用表格总结主要区别：

| 框架 | 重点 | 核心概念 | 使用场景 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 支持工具调用的精简智能体 SDK | 智能体、工具、Azure Identity | 构建 AI 智能体、使用工具、多步骤工作流 |
| Microsoft Foundry Agent Service | 灵活的模型、企业级安全性、代码生成、工具调用 | 模块化、协作、流程编排 | 安全、可扩展且灵活的 AI 智能体部署 |

## Microsoft 智能体类型一览

Microsoft 根据平台对智能体进行分类，因此同一个词可能指代不同的选项。先问自己一个问题： **由谁掌控编排和运行时——Microsoft 还是你?** 编排是指决定接下来要做什么：调用模型、使用工具，还是委派工作。运行时则是执行这些步骤的环境。

请将这个问题与第 01 课中按行为划分的智能体类型区分开来。一个目标导向的旅行助手可以使用多个不同的 Microsoft 平台。在这里，你要选择的是如何构建和运行它，而不是改变它的目标。先确定你需要掌控智能体执行过程的程度，再比较平台选项。

### Microsoft 365 Copilot

如果用户在 Microsoft 365 Copilot 中工作，可以选择扩展 Copilot 自己的引擎，或连接一个拥有独立引擎的智能体。这两种方法都能让智能体出现在用户的工作场景中；关键区别在于由谁控制模型和编排。

| 类型 | 说明 | 运行方 | 使用以下工具构建 |
| --- | --- | --- | --- |
| 声明式智能体 | 将你的指令、知识和操作添加到 Copilot 的编排器和模型中。继承 Microsoft 365 的安全性、合规性和负责任 AI 要求。 | Microsoft 在 Microsoft 365 中运行引擎。无需额外托管智能体。 | Agent Builder 或 Copilot Studio；对于受支持的专业代码场景，目前建议使用 Work IQ Dev Tools。 |
| 自定义引擎智能体 | 让你为复杂、自主或智能体间协作场景选择模型、编排方式、知识和技能。 | 你选择的引擎在 Copilot 内置编排之外运行。自定义解决方案需要在 Microsoft 365 之外托管；Copilot Studio 提供托管选项。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要仅根据智能体出现在哪个应用中来做选择。在 Teams 或 Outlook 中使用，并不自动意味着它是声明式智能体。如果你需要在该体验背后使用自己的模型和编排方式，可以考虑自定义引擎智能体。使用自定义引擎时，你还要负责确保解决方案符合安全性、合规性和负责任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 也提供配置与代码之间的类似选择。如果通过指令、模型和工具就能满足需求，请选择提示智能体。如果应用需要提供框架和编排，则选择托管智能体。

| 类型 | 说明 | 运行方 | 适用情况 |
| --- | --- | --- | --- |
| 提示智能体 | 模型、指令和工具的版本化配置，通过 Responses API 调用。 | Foundry 负责运行编排和运行时。 | 你希望以最快的方式开始，而无需部署编排代码。 |
| 搭配 Microsoft Copilot harness 的提示智能体 (预览版) | 同一种提示智能体类型，可选择使用托管的 harness 运行时。 | Foundry 运行 harness 及其隔离工作区。 | 你需要受支持的多步骤文件、工具或技能处理能力，并能接受预览版的限制。 |
| 语音提示智能体 | 通过 Voice Live 连接的实时语音智能体。 | Foundry 管理语音编排。 | 你需要语音交互，但不想托管语音编排。 |
| 托管智能体 | 你的代码和框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中运行。 | 你负责智能体逻辑；Foundry 提供终结点、身份、扩展能力和可观测性。 | 你需要自己的框架、状态、中间件或多智能体编排。这是本课程中 Agent Framework 代码的部署方式。 |

调用 Foundry 并不要求你保存智能体。如果应用在每次请求中都提供模型、指令和工具，可以直接调用 Responses API。请将此选项与已保存的提示智能体区分开来：智能体定义保存在你的应用中，而不是版本化的 Foundry 智能体资源中。

> [!NOTE]
> Foundry 声明式工作流 (预览版) 已于 2026 年 12 月 1 日退役。请改用基于代码的编排，并使用 Microsoft Agent Framework。此次退役不影响托管智能体中的基于代码的编排。请参阅 [工作流迁移指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——一种运行时，而非新的智能体类型

harness 是围绕模型运行智能体循环的引擎。 **Microsoft Copilot harness (预览版)** 会在运行时决定下一步、调用工具、应用技能、在沙盒中处理文件，并将任务委派给子智能体。Microsoft 负责运行该循环和沙盒；你提供知识、技能和工具。

**在 Foundry 中 (公开预览版)**, 于 2026 年 10 月 28 日宣布，harness 是提示智能体的一种可选运行时。你的资源仍然是提示智能体，调用方式仍然是通过 Responses API。选择此运行时不会将智能体变成托管智能体。

它添加了内置的文件系统、shell、网页抓取和子智能体工具，以及受支持的 MCP 工具和可重复使用的技能；这些技能以文件夹形式打包，并包含 `SKILL.md`。每次对话都会获得独立的沙盒工作区。请将这一概念与 [第 12 课中的上下文工程](../12-context-engineering/README.md)联系起来：技能为智能体提供可重复使用的操作流程和辅助上下文。

**在 Copilot Studio 中 (预览版)**, harness 是标准 harness 的替代方案。你可以用自然语言描述智能体，而不是编写明确的对话主题。技能取代提示工具，钩子取代主题，并且内置了代码解释器。记忆 (预览版) 会添加先前交互中的上下文；请参阅 [第 13 课](../13-agent-memory/README.md) 了解记忆的基础概念。构建、测试、评估和使用这些智能体可能会根据用量产生 Copilot Credits 费用。

选择之前，请先确认预览版的限制。在 Foundry 中，只能在创建智能体时选择 harness；之后无法切换现有智能体，也不支持自带模型。在 Copilot Studio 中，你同样需要在创建时选择，但当前文档支持从标准 harness 智能体创建由 harness 驱动的智能体；不支持反向迁移。不要假设两个平台具有相同的迁移选项。Microsoft 不建议在生产工作负载中使用 Foundry harness 预览版。

### 我应该选择哪一种？

> 问：我的智能体要在 Teams 或 Outlook 中使用，而且我希望 Microsoft 负责运行所有组件。
>
> 答：选择使用 Microsoft 365 Copilot 引擎的声明式智能体。

> 问：我想在 Azure 中以最快方式获得受治理的智能体。
>
> 答：从 Foundry 提示智能体开始。

> 问：我的提示智能体需要执行多步骤的文件、工具和技能操作，而且我可以接受预览版。
>
> 答：考虑使用 Microsoft Copilot harness 的提示智能体 (预览版).

> 问：我需要自己的框架、状态、中间件或多智能体编排。
>
> 答：选择 Foundry 托管智能体。

> 问：我需要自己的模型和编排方式，但用户要在 Microsoft 365 Copilot 中使用智能体。
>
> 答：选择自定义引擎智能体。

经验法则： **希望 Microsoft 运行智能体的大脑？选择声明式智能体或提示智能体。需要掌控智能体的大脑？选择自定义引擎智能体或托管智能体.** 这里的“大脑”指的是编排，而不仅仅是模型选择。

### 知识测验

**1. Microsoft Copilot harness 是一种新的智能体类型吗?**

<details>
<summary>答案</summary>

不是。它是一种运行时选项；Foundry 提示智能体仍然是提示智能体。
</details>

**2. 哪种 Foundry 智能体类型可以部署 Microsoft Agent Framework 代码?**

<details>
<summary>答案</summary>

托管智能体。
</details>

**3. 哪种 Microsoft 365 智能体类型使用 Copilot 自己的编排器?**

<details>
<summary>答案</summary>

声明式智能体。
</details>

## 我可以直接集成现有 Azure 生态系统工具吗，还是需要独立解决方案？

答案是可以，尤其是可以将现有 Azure 生态系统工具直接集成到 Microsoft Foundry Agent Service 中，因为它的设计目标就是与其他 Azure 服务无缝协作。例如，你可以集成 Bing、Azure AI Search 和 Azure Functions。它还与 Microsoft Foundry 深度集成。

Microsoft Agent Framework 还可以通过 `FoundryChatClient` 和 Azure identity 与 Azure 服务集成，让你能够直接从智能体工具调用 Azure 服务。

## 示例代码

对于 Foundry notebook，请完成 [课程设置和登录检查](../00-course-setup/README.md#verify-your-setup)。单独的 Azure OpenAI notebook 会直接调用模型；在那里成功运行并不能验证你是否有权访问 Foundry 项目。

- 门户练习： [在 Microsoft Foundry 中创建智能体](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [创建并调用搭配 Copilot harness 的 Foundry 提示智能体 (预览版)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署托管的 Agent Framework 智能体](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 对 AI 智能体框架还有更多疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加答疑时间，并获得 AI 智能体相关问题的解答。

## 参考资料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概述</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比较 Microsoft 365 Copilot 声明式智能体和自定义引擎智能体</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概述</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示智能体</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署托管智能体</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 托管智能体示例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">将 Microsoft Copilot harness 用于提示智能体 (预览版)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness 在 Foundry 中的公告 (2026 年 10 月 28 日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness 在 Copilot Studio 中 (预览版)</a>

## 上一课

[AI 智能体简介及其应用场景](../01-intro-to-ai-agents/README.md)

## 下一课

[了解智能体设计模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->