[![探索 AI 智能体框架](../../../translated_images/zh-CN/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(点击上方图片观看本课视频)_

# 探索 AI 智能体框架

AI 智能体框架是旨在简化 AI 智能体创建、部署和管理的软件平台。这些框架为开发人员提供预构建组件、抽象和工具，简化复杂 AI 系统的开发。

这些框架为 AI 智能体开发中的常见挑战提供标准化解决方案，帮助开发人员专注于应用的独特之处。它们还提高了构建 AI 系统时的可扩展性、易用性和效率。

## 简介 

本课将介绍：

- 什么是 AI 智能体框架，它们能帮助开发人员实现什么？
- 团队如何利用这些框架快速构建原型、迭代并提升智能体的能力？
- Microsoft 创建的框架和工具有何区别 (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 和 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我能否直接集成现有 Azure 生态系统中的工具，还是需要独立解决方案？
- 什么是 Microsoft Foundry Agent Service，它能为我提供什么帮助？
- 哪些 Microsoft 智能体类型适合你的需求，Microsoft Copilot harness (预览版) 又如何改变运行时？

## 学习目标

本课旨在帮助你理解：

- AI 智能体框架在 AI 开发中的作用。
- 如何利用 AI 智能体框架构建智能体。
- AI 智能体框架提供的关键能力。
- Microsoft Agent Framework 与 Microsoft Foundry Agent Service 之间的区别。
- 如何根据谁负责协调和运行时来选择 Microsoft 智能体类型，以及如何区分智能体类型与 Microsoft Copilot harness (预览版).

## 什么是 AI 智能体框架，它们能帮助开发人员做什么？

传统 AI 框架可以帮助你将 AI 集成到应用中，并通过以下方式改进应用：

- <strong>个性化</strong>: AI 可以分析用户行为和偏好，提供个性化推荐、内容和体验。
示例：Netflix 等流媒体服务利用 AI 根据观看历史推荐电影和节目，提高用户参与度和满意度。
- <strong>自动化与效率</strong>: AI 可以自动执行重复性任务、简化工作流并提高运营效率。
示例：客服应用使用 AI 聊天机器人处理常见咨询，缩短响应时间，让人工客服有更多时间处理更复杂的问题。
- <strong>增强用户体验</strong>: AI 可以提供语音识别、自然语言处理和预测文本等智能功能，改善整体用户体验。
示例：Siri 和 Google Assistant 等虚拟助手利用 AI 理解并响应语音命令，让用户更轻松地与设备交互。

### 这一切听起来都很棒，那么为什么还需要 AI 智能体框架？

AI 智能体框架不只是普通的 AI 框架。它们旨在帮助创建能够与用户、其他智能体和环境交互以实现特定目标的智能体。这些智能体可以自主行动、做出决策并适应不断变化的条件。下面来看看 AI 智能体框架提供的一些关键能力：

- <strong>智能体协作与协调</strong>: 支持创建多个 AI 智能体，使其能够共同工作、相互通信和协调，以解决复杂任务。
- <strong>任务自动化与管理</strong>: 提供机制来自动执行多步骤工作流、委派任务以及在智能体之间动态管理任务。
- <strong>上下文理解与适应</strong>: 使智能体能够理解上下文、适应不断变化的环境，并根据实时信息做出决策。

总之，智能体让你能够完成更多工作，将自动化提升到新的水平，并创建能够适应环境和从环境中学习的更智能的系统。

## 如何快速构建原型、迭代并提升智能体的能力？

这一领域发展迅速，但大多数 AI 智能体框架都有一些共同特性，可以帮助你快速构建原型和迭代，即模块化组件、协作工具和实时学习。下面详细了解这些特性：

- <strong>使用模块化组件</strong>: AI SDK 提供预构建组件，例如 AI 和内存连接器、使用自然语言或代码插件进行的函数调用、提示模板等。
- <strong>利用协作工具</strong>: 为智能体设计特定角色和任务，使其能够测试和完善协作工作流。
- <strong>实时学习</strong>: 实现反馈循环，让智能体从交互中学习并动态调整行为。

### 使用模块化组件

Microsoft Agent Framework 等 SDK 提供预构建组件，例如 AI 连接器、工具定义和智能体管理功能。

<strong>团队如何使用这些组件</strong>: 团队可以快速组装这些组件，创建可用的原型，无需从头开始，从而实现快速实验和迭代。

<strong>实际工作原理</strong>: 你可以使用预构建解析器从用户输入中提取信息，使用内存模块存储和检索数据，并使用提示生成器与用户交互，而无需从头构建这些组件。

<strong>示例代码</strong>. 下面通过一个示例了解如何将 Microsoft Agent Framework 与 `FoundryChatClient` 结合使用，让模型通过工具调用来响应用户输入：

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

此示例展示了如何利用预构建解析器从用户输入中提取关键信息，例如航班预订请求的出发地、目的地和日期。这种模块化方法让你能够专注于高层逻辑。

### 利用协作工具

Microsoft Agent Framework 等框架有助于创建能够协同工作的多个智能体。

<strong>团队如何使用这些工具</strong>: 团队可以为智能体设计特定角色和任务，使其能够测试和完善协作工作流，提高整个系统的效率。

<strong>实际工作原理</strong>: 你可以创建一个智能体团队，其中每个智能体都具有专门职能，例如数据检索、分析或决策。这些智能体可以通信并共享信息，以实现共同目标，例如回答用户问题或完成任务。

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

前面的代码展示了如何创建一项需要多个智能体协作分析数据的任务。每个智能体执行特定职能，通过协调各智能体来执行任务并实现预期结果。通过创建具有专门角色的专用智能体，你可以提高任务效率和性能。

### 实时学习

高级框架提供实时理解上下文和适应变化的能力。

<strong>团队如何使用这些能力</strong>: 团队可以实现反馈循环，让智能体从交互中学习并动态调整行为，从而持续改进和完善其能力。

<strong>实际工作原理</strong>: 智能体可以分析用户反馈、环境数据和任务结果，以更新知识库、调整决策算法并逐步提高性能。这种迭代学习过程使智能体能够适应不断变化的条件和用户偏好，提高整个系统的有效性。

## Microsoft Agent Framework 与 Microsoft Foundry Agent Service 有何区别？

可以从多个角度比较这些方案，下面来看看它们在设计、能力和目标用例方面的一些关键区别：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用于构建智能体和多智能体工作流的 SDK。 `FoundryChatClient` 将你的应用连接到 Foundry 项目中的模型部署；它不会创建或发布由 Foundry 管理的智能体。代码和工具在调用进程中运行，Azure 身份提供无密钥访问。

<strong>用例</strong>: 构建可用于生产环境的 AI 智能体，支持工具使用、多步骤工作流和企业集成场景。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>智能体</strong>. `FoundryChatClient` 是模型客户端。调用 `provider.as_agent()` 会在你的应用中创建一个 Agent Framework 智能体，并为其配置名称、指令和工具。该智能体可以：
  - <strong>处理用户消息</strong> 并使用 Foundry 项目中的模型部署生成响应。
  - <strong>调用工具</strong> 根据对话上下文自动调用。
  - <strong>继续对话</strong> 当应用重复使用同一线程时。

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

- <strong>工具</strong>. 该框架支持将工具定义为智能体可以自动调用的 Python 函数。工具在创建智能体时注册：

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

- <strong>多智能体协调</strong>. 你可以创建具有不同专长的多个智能体并协调它们的工作：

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

- **Azure 身份集成**. 该框架使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 进行安全的无密钥身份验证，无需直接管理 API 密钥。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (原名 Azure AI Agent Service) 是一个用于构建、部署和扩展智能体的托管平台。它支持提示智能体、基于语音的提示智能体和托管智能体，并提供 Microsoft Foundry 支持的模型和工具。

Foundry 提供身份、扩展和可观测性功能。你选择的智能体类型决定了是由 Foundry 管理协调，还是运行你自己的智能体代码。

主要的 Python 笔记本在你的内核中运行智能体，并向项目的 Responses API 发送请求。若要改为在 Foundry 中运行智能体，请创建托管提示智能体，或将框架代码部署为托管智能体。

### 创建托管提示智能体

与 `provider.as_agent()`, `project.agents.create_version()` 不同，它会在项目中保存一个带版本的定义。此示例使用 [课程设置](../00-course-setup/README.md)中的配置。它在同一对话中向菜单助手提出两个问题，然后删除创建的对话和版本。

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

该 harness 是一种可选运行时，适用于 <strong>新的提示智能体</strong>, 而不是另一种智能体类型。完成 [harness 创建和调用示例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) ，请在完成 [课程设置](../00-course-setup/README.md)后从存储库根目录运行。该示例使用 `.env`中的项目终结点和模型部署，创建一个名称唯一的提示智能体，通过智能体作用域的 Responses 客户端调用它，然后删除对话和智能体。

该示例要求 harness 在其隔离工作区中创建并读取一份虚构行程。内置工作区工具默认启用，但模型和工具的可用性取决于项目区域和服务策略。项目需要 **Foundry User**, 角色，且模型必须在支持该 harness 的区域中支持推理和工具调用。预览版功能可能会发生变化，Microsoft 不建议在生产环境中使用 Foundry harness 预览版。该 harness 需要显式对话和智能体作用域的终结点；不要将其替换为项目级 Responses 终结点或 `previous_response_id`.

### 部署托管智能体

托管智能体在 Foundry 中运行你的框架代码。与上面的提示智能体示例不同，此方案会打包并部署应用代码，需要 **Foundry Project Manager** 角色、兼容的项目/模型，以及 Application Insights 等托管智能体先决条件。请参阅 [托管智能体快速入门](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其中的 [Microsoft Agent Framework Responses 示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ，了解最新的端到端创建、部署、调用和清理工作流。

现有的 [第 14 课 LangGraph Responses 主机](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 演示了框架代码如何在本地提供 Responses 协议服务；它本身并不是 Foundry 部署。请参阅 [第 16 课](../16-deploying-scalable-agents/README.md) 了解生产部署模式。

### 核心概念

- <strong>智能体版本</strong>: 存储在 Foundry 中的模型、指令和工具。通过名称引用智能体，服务便可在每一轮使用该定义。
- <strong>对话</strong>: 两次调用共享的服务端历史记录。重复使用其 ID 可让菜单助手理解“它”指的是什么。
- <strong>响应</strong>: 一轮交互的结果，可能包含文本和工具调用。读取 `output_text` 以获取文本回答。

请参阅 [Microsoft Foundry 提示智能体快速入门](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ，了解服务生命周期和其他语言的示例。

<strong>用例</strong>: Microsoft Foundry Agent Service 专为需要安全、可扩展且灵活地部署 AI 智能体的企业应用而设计。

## 这些方案有何区别？
 
它们听起来确实有重叠之处，但在设计、能力和目标用例方面有一些关键区别：
 
- **Microsoft Agent Framework (MAF)**: 是用于构建 AI 智能体的生产就绪 SDK。它提供简洁的 API，用于创建支持工具调用、对话管理和 Azure 身份集成的智能体。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中面向智能体的平台和部署服务。它提供与 Azure OpenAI、Azure AI Search、Bing Search 和代码执行等服务的内置连接。
 
仍然不确定该选择哪一个？

### 用例
 
让我们通过一些常见用例来帮助你做出选择：
 
> 问：我正在构建生产环境中的 AI 智能体应用，希望快速入门
>

>答：Microsoft Agent Framework 是一个很好的选择。它通过 `FoundryChatClient` 提供简洁、符合 Python 风格的 API，让你只需几行代码就能定义带有工具和指令的智能体。

>问：我需要企业级部署，并集成 Azure 搜索和代码执行等功能
>
> 答：Microsoft Foundry Agent Service 是最合适的选择。它是一项平台服务，提供对多个模型、Azure AI Search、Bing Search 和 Azure Functions 的内置支持。借助它，你可以轻松地在 Foundry Portal 中构建代理，并大规模部署。
 
> 问：我还是不太明白，直接给我一个选择吧
>
> 答：先使用 Microsoft Agent Framework 构建代理，然后在需要将其部署到生产环境并进行扩展时，使用 Microsoft Foundry Agent Service。这种方法可以让你快速迭代代理逻辑，同时为企业级部署提供清晰的路径。
 
下面用表格总结主要区别：

| 框架 | 侧重点 | 核心概念 | 用例 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 简化的代理 SDK，支持工具调用 | 代理、工具、Azure Identity | 构建 AI 代理、使用工具、多步骤工作流 |
| Microsoft Foundry Agent Service | 灵活的模型、企业级安全、代码生成、工具调用 | 模块化、协作、流程编排 | 安全、可扩展且灵活的 AI 代理部署 |

## Microsoft 代理类型一览

Microsoft 根据平台对代理进行分类，因此同一个词可能指代不同的选择。先问自己一个问题： **谁负责编排和运行时——Microsoft 还是你?** 编排是指决定接下来要做什么：调用模型、使用工具，还是委派工作。运行时则是执行这些步骤的环境。

不要将这个问题与第 01 课中基于行为划分的代理类型混为一谈。一个目标型旅行助手可能会使用多种不同的 Microsoft 平台。在这里，你要选择的是如何构建和运行它，而不是改变它的目标。先确定你需要在多大程度上掌控代理的执行过程，然后再比较各个平台选项。

### Microsoft 365 Copilot

如果用户在 Microsoft 365 Copilot 中工作，你需要在扩展 Copilot 自己的引擎和连接一个拥有自身引擎的代理之间做出选择。两种方法都能让代理出现在用户工作的地方；关键区别在于谁控制其模型和编排。

| 类型 | 说明 | 运行方 | 构建方式 |
| --- | --- | --- | --- |
| 声明式代理 | 将你的指令、知识和操作添加到 Copilot 的编排器和模型中。继承 Microsoft 365 的安全性、合规性和负责任 AI 要求。 | 由 Microsoft 在 Microsoft 365 中运行引擎。无需额外托管代理。 | Agent Builder 或 Copilot Studio；对于受支持的专业代码场景，目前建议使用 Work IQ Dev Tools。 |
| 自定义引擎代理 | 让你为复杂、自主或代理间交互场景选择模型、编排、知识和技能。 | 你选择的引擎在 Copilot 内置编排之外运行。自定义解决方案需要在 Microsoft 365 之外托管；Copilot Studio 提供托管选项。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要仅根据代理出现在哪个应用中来做选择。Teams 或 Outlook 体验并不意味着它一定是声明式代理。如果你需要在该体验背后使用自己的模型和编排，可以考虑自定义引擎代理。使用自定义引擎时，你还需要负责确保解决方案满足安全性、合规性和负责任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 提供了在配置和代码之间做出类似选择的方式。如果通过指令、模型和工具就能描述你的需求，请选择提示代理。如果应用需要提供框架和编排，请选择托管代理。

| 类型 | 说明 | 运行方 | 适用场景 |
| --- | --- | --- | --- |
| 提示代理 | 由模型、指令和工具组成的版本化配置，通过 Responses API 调用。 | Foundry 负责运行编排和运行时。 | 你希望快速上手，而无需部署编排代码。 |
| 使用 Microsoft Copilot harness 的提示代理 (预览) | 同一种提示代理类型，可选配托管 harness 运行时。 | Foundry 负责运行 harness 及其隔离工作区。 | 你需要受支持的多步骤文件、工具或技能处理，并且可以接受预览版的限制。 |
| 语音提示代理 | 通过 Voice Live 连接的实时语音代理。 | Foundry 管理语音编排。 | 你需要语音交互，但不想托管语音编排。 |
| 托管代理 | 你的代码和框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中运行。 | 你负责代理逻辑；Foundry 提供终结点、标识、扩展和可观测性。 | 你需要自己的框架、状态、中间件或多代理编排。这是本课程中部署 Agent Framework 代码的路径。 |

调用 Foundry 并不要求代理已保存。如果应用在每次请求中都提供模型、指令和工具，可以直接调用 Responses API。请将此选项与已保存的提示代理区分开来：代理定义位于你的应用中，而不是 Foundry 中版本化的代理资源里。

> [!NOTE]
> Foundry 声明式工作流 (预览) 已于 2026 年 12 月 1 日停用。请改用基于代码的 Microsoft Agent Framework 编排。此次停用不影响托管代理中的基于代码的编排。请参阅 [工作流迁移指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——一种运行时，而非新的代理类型

Harness 是围绕模型运行代理循环的引擎。 **Microsoft Copilot harness (预览)** 会在运行时决定下一步操作、调用工具、应用技能、在沙盒中处理文件，并将任务委派给子代理。Microsoft 负责运行该循环和沙盒；你提供知识、技能和工具。

**在 Foundry 中 (公开预览版)**, 于 2026 年 10 月 28 日公布的 harness 是提示代理的一种可选运行时。你的资源仍然是提示代理，调用方式仍然是通过 Responses API。选择此运行时不会使你的代理变成托管代理。

它内置了文件系统、Shell、网页获取和子代理工具，以及受支持的 MCP 工具和可重用技能。技能以文件夹形式打包，其中包含 `SKILL.md`。每段对话都有独立的沙盒工作区。请将此概念与 [第 12 课中的上下文工程](../12-context-engineering/README.md)联系起来：技能为代理提供可重用的操作流程和支持其工作的上下文。

**在 Copilot Studio 中 (预览)**, 该 harness 是标准 harness 的替代选项。你可以用自然语言描述代理，而不是编写明确的对话主题。技能取代提示工具，钩子取代主题，并且内置代码解释器。记忆 (预览) 会添加以往交互中的上下文；有关底层记忆概念，请参阅 [第 13 课](../13-agent-memory/README.md) 。构建、测试、评估和使用这些代理可能会按用量计费，消耗 Copilot Credits。

选择前请确认预览版的限制。在 Foundry 中，只能在创建代理时选择 harness；无法切换现有代理，也不支持自带模型。在 Copilot Studio 中，你也需要在创建时选择，但当前文档支持从标准 harness 代理创建由 harness 驱动的代理；不支持切换回去。不要假设两个平台的迁移选项完全相同。Microsoft 不建议将 Foundry harness 预览版用于生产工作负载。

### 我应该选择哪种？

> 问：我的代理运行在 Teams 或 Outlook 中，而且我希望 Microsoft 负责所有运行工作。
>
> 答：选择使用 Microsoft 365 Copilot 引擎的声明式代理。

> 问：我想在 Azure 中最快部署受治理的代理。
>
> 答：从 Foundry 提示代理开始。

> 问：我的提示代理需要执行多步骤的文件、工具和技能操作，而且我可以接受预览版。
>
> 答：考虑使用 Microsoft Copilot harness 的提示代理 (预览).

> 问：我需要自己的框架、状态、中间件或多代理编排。
>
> 答：选择 Foundry 托管代理。

> 问：我需要自己的模型和编排，但用户会在 Microsoft 365 Copilot 中使用代理。
>
> 答：选择自定义引擎代理。

经验法则： **想让 Microsoft 负责运行“大脑”？选择声明式代理或提示代理。需要掌控“大脑”？选择自定义引擎代理或托管代理.** 这里的“大脑”指编排，而不仅仅是模型选择。

### 知识检测

**1. Microsoft Copilot harness 是一种新的代理类型吗?**

<details>
<summary>答案</summary>

不是。它是一种运行时选择；Foundry 提示代理仍然是提示代理。
</details>

**2. 哪种 Foundry 代理类型可以部署 Microsoft Agent Framework 代码?**

<details>
<summary>答案</summary>

托管代理。
</details>

**3. 哪种 Microsoft 365 代理类型使用 Copilot 自己的编排器?**

<details>
<summary>答案</summary>

声明式代理。
</details>

## 我可以直接集成现有的 Azure 生态系统工具吗，还是需要独立的解决方案？

可以，尤其是 Microsoft Foundry Agent Service，它专为与其他 Azure 服务无缝协作而构建。比如，你可以集成 Bing、Azure AI Search 和 Azure Functions。它还与 Microsoft Foundry 深度集成。

Microsoft Agent Framework 也可以通过 `FoundryChatClient` 和 Azure identity 与 Azure 服务集成，让你能够直接从代理工具调用 Azure 服务。

## 示例代码

对于 Foundry 笔记本，请完成 [课程设置和登录检查](../00-course-setup/README.md#verify-your-setup)。单独的 Azure OpenAI 笔记本会直接调用模型；在其中成功运行并不能验证你是否有权访问 Foundry 项目。

- 门户练习： [在 Microsoft Foundry 中创建代理](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [使用 Copilot harness 创建并调用 Foundry 提示代理 (预览)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署托管的 Agent Framework 代理](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 还有关于 AI 代理框架的问题吗？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加答疑时段，并获得 AI 代理相关问题的解答。

## 参考资料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概述</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比较 Microsoft 365 Copilot 声明式代理和自定义引擎代理</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概述</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署托管代理</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 托管代理示例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">在提示代理中使用 Microsoft Copilot harness (预览)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Foundry 中的 Microsoft Copilot harness 公告 (2026 年 10 月 28 日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio 中的 Microsoft Copilot harness (预览)</a>

## 上一课

[AI 代理简介及其用例](../01-intro-to-ai-agents/README.md)

## 下一课

[了解代理式设计模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->