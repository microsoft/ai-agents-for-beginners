[![探索AI代理框架](../../../translated_images/zh-CN/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(点击上方图片观看本课视频)_

# 探索AI代理框架

AI代理框架是为简化AI代理的创建、部署和管理而设计的软件平台。这些框架为开发者提供了预构建的组件、抽象和工具，简化了复杂AI系统的开发过程。

这些框架通过为AI代理开发中常见的挑战提供标准化的方法，帮助开发者专注于应用的独特方面。它们提升了构建AI系统的可扩展性、可访问性和效率。

## 介绍

本课将涵盖：

- 什么是AI代理框架，它们能让开发者实现什么？
- 团队如何利用它们快速原型设计、迭代并提升代理能力？
- 微软创建的框架和工具（<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a>和<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>）有什么区别？
- 我能否直接集成现有Azure生态工具，还是必须使用独立解决方案？
- 什么是Microsoft Foundry Agent Service？它如何帮助我？
- 哪种 Microsoft 代理类型适合您的需求，Microsoft Copilot harness（预览）如何改变运行时环境？

## 学习目标

本课的目标是帮助你理解：

- AI代理框架在AI开发中的作用。
- 如何利用AI代理框架构建智能代理。
- AI代理框架支持的关键能力。
- Microsoft Agent Framework与Microsoft Foundry Agent Service的区别。
- 如何根据谁拥有编排和运行时来选择 Microsoft 代理类型，并区分代理类型与 Microsoft Copilot harness（预览）。

## 什么是AI代理框架，它们能实现什么？

传统AI框架可以帮助你将AI集成到应用中，并提升应用的性能，具体体现在以下方面：

- <strong>个性化</strong>：AI可以分析用户行为和偏好，提供个性化推荐、内容和体验。
例如：Netflix等流媒体服务使用AI根据观看历史推荐电影和节目，提升用户参与度和满意度。
- <strong>自动化和效率</strong>：AI可以自动执行重复任务、简化工作流程，提高运营效率。
例如：客户服务应用利用AI驱动的聊天机器人处理常见咨询，缩短响应时间并让人工客服专注于更复杂问题。
- <strong>增强用户体验</strong>：AI通过语音识别、自然语言处理和预测文本等智能功能改善整体用户体验。
例如：Siri和Google Assistant等虚拟助手使用AI理解并响应语音命令，方便用户与设备交互。

### 听起来很不错，为什么我们还需要AI代理框架？

AI代理框架不仅仅是AI框架。它们旨在支持智能代理的创建，这些代理可以与用户、其他代理及环境互动以实现特定目标。这些代理能表现出自主行为，做出决策，并适应变化的条件。下面介绍AI代理框架支持的一些关键能力：

- <strong>代理协作与协调</strong>：支持创建多个AI代理，它们能够协同工作、交流和协调解决复杂任务。
- <strong>任务自动化和管理</strong>：提供自动化多步骤工作流、任务委派和动态任务管理的机制。
- <strong>上下文理解和适应</strong>：赋予代理理解上下文、适应变化环境且基于实时信息做决策的能力。

总结来说，代理让你能够做更多事情，将自动化提升到新高度，构建能够适应和学习其环境的更智能系统。

## 如何快速原型设计、迭代和提升代理能力？

这是一个快速发展的领域，但大多数AI代理框架都有一些共通点，可帮助你快速原型设计和迭代，主要包括模块化组件、协作工具和实时学习。让我们深入了解：

- <strong>使用模块化组件</strong>：AI SDK提供预构建组件，如AI和内存连接器、自然语言或代码插件调用功能、提示模板等。
- <strong>利用协作工具</strong>：设计具备特定角色和任务的代理，使它们能够测试和优化协作工作流。
- <strong>实时学习</strong>：实现反馈循环，代理从交互中学习并动态调整行为。

### 使用模块化组件

微软Agent Framework等SDK提供预构建组件，如AI连接器、工具定义和代理管理。

<strong>团队如何使用</strong>：团队可以快速组装这些组件创建功能性原型，无需从零开始构建，支持快速实验与迭代。

<strong>实际应用</strong>：你可以使用预构建的解析器提取用户输入中的信息，利用内存模块存储和检索数据，并使用提示生成器与用户交互，均不需从头搭建这些组件。

<strong>示例代码</strong>。来看一个示例，说明如何使用`FoundryChatClient`的Microsoft Agent Framework，使模型通过工具调用响应用户输入：

``` python
# 微软代理框架 Python 示例

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# 定义一个示例工具函数以预订旅行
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
    # 示例输出：您2025年1月1日飞往纽约的航班已成功预订。祝旅途愉快！✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

从该示例中你可以看到，如何利用预构建解析器提取用户输入中的关键信息，如航班预订请求的起点、终点和日期。这种模块化方法让你专注于高层逻辑。

### 利用协作工具

微软Agent Framework等框架便于创建多个可协同工作的代理。

<strong>团队如何使用</strong>：团队可以设计具备特定角色和任务的代理，测试和优化协同工作流，提高整体系统效率。

<strong>实际应用</strong>：你可以创建一个代理团队，每个代理专注于数据检索、分析或决策等特定功能。代理间可以通讯共享信息，实现共同目标，如回答用户查询或完成任务。

**示例代码（微软Agent Framework）**：

```python
# 使用 Microsoft Agent Framework 创建多个协作的代理

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# 数据检索代理
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# 数据分析代理
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# 顺序运行任务代理
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

该代码示例展示了如何创建涉及多个代理协作分析数据的任务。每个代理执行特定功能，任务通过协调代理完成预期结果。通过创建具备专职角色的代理，提升任务效率和性能。

### 实时学习

先进框架支持实时上下文理解与适应能力。

<strong>团队如何使用</strong>：团队可以实现反馈循环，让代理从交互中学习，动态调整行为，从而持续改进和完善能力。

<strong>实际应用</strong>：代理可分析用户反馈、环境数据及任务结果，不断更新知识库，调整决策算法，提高性能。该迭代学习流程使代理适应环境变化和用户偏好，增强整体系统效能。

## Microsoft Agent Framework与Microsoft Foundry Agent Service有什么区别？

这里有许多对比方式，下面重点介绍它们在设计、能力和目标用例上的关键差异：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework提供了一个简化的SDK，通过`FoundryChatClient`构建AI代理。它支持利用Azure OpenAI模型的内置工具调用、对话管理和通过Azure身份实现企业级安全。

<strong>用例</strong>：构建具备工具使用、多步骤工作流及企业集成场景的生产级AI代理。

Microsoft Agent Framework的几个重要核心概念：

- **代理（Agents）**。代理通过`FoundryChatClient`创建，配置名称、指令和工具。代理可以：
  - <strong>处理用户消息</strong>，并使用Azure OpenAI模型生成响应。
  - <strong>根据对话上下文自动调用工具</strong>。
  - <strong>维护跨多次交互的会话状态</strong>。

  下面是创建代理的代码片段：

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

- **工具（Tools）**。框架支持以Python函数定义工具，代理可自动调用。工具在创建代理时注册：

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

- <strong>多代理协调</strong>。可以创建多名专精不同领域的代理，并协调它们的工作：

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

- **Azure身份集成**。框架使用`AzureCliCredential`（或`DefaultAzureCredential`）实现安全的无秘钥认证，免除直接管理API密钥的需求。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service（原 Azure AI Agent Service）是一个用于构建、部署和扩展代理的托管平台。它支持提示代理、基于语音的提示代理和托管代理，并提供来自 Microsoft Foundry 的支持模型和工具。

Foundry 提供身份验证、扩展和可观察性。您选择的代理类型决定 Foundry 是否管理编排或运行您自己的代理代码。

本课程使用 Microsoft Agent Framework 与 Foundry Agent Service V2。当您希望由 Foundry 管理托管时，将您的框架代码部署为托管代理。

预览状态取决于功能。Microsoft Copilot harness（预览）是一个可选的运行时环境，而非整个服务的状态。

下面的 SDK 代码片段和 thread/run 概念展示了较旧的 Agent Service API，而非本课程的 V2 Responses API 堆栈。请使用链接的 [当前提示代理文档](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) 作为参考。旧示例创建了一个带有用户定义工具的代理：

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# 定义工具函数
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

### 核心概念

Microsoft Foundry Agent Service包括以下核心概念：

- **代理（Agent）**。Microsoft Foundry Agent Service集成于Microsoft Foundry。在Foundry中，AI代理作为“智能”微服务，用于回答问题（RAG）、执行操作或完全自动化工作流程。它通过结合生成式AI模型能力与访问和交互真实数据源的工具实现功能。下面是一个代理示例：

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    在该示例中，代理创建时使用模型`gpt-5-mini`，名称为`my-agent`，指令为`You are helpful agent`。该代理配备工具和资源以执行代码解读任务。

- **线程和消息（Thread and messages）**。线程是另一个重要概念。它代表代理与用户之间的对话或交互。线程用于跟踪对话进展，存储上下文信息及管理交互状态。示例代码如下：

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # 让代理在该线程上执行工作
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # 获取并记录所有消息以查看代理的响应
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    在上述代码中，创建了一个线程。随后向线程发送消息。调用`create_and_process_run`后，请求代理在该线程上执行工作。最后获取消息并记录日志，查看代理的响应。消息显示了用户和代理之间对话的进展。还需了解消息类型可能包括文本、图片或文件，即代理的工作成果可能是图片或文本响应。作为开发者，你可以利用这些信息进一步处理响应或呈现给用户。

- **与Microsoft Agent Framework集成**。Microsoft Foundry Agent Service与Microsoft Agent Framework无缝协作，意味着你可以使用`FoundryChatClient`构建代理，并通过Agent Service进行生产环境部署。

<strong>用例</strong>：Microsoft Foundry Agent Service设计用于需要安全、可扩展和灵活AI代理部署的企业应用。

## 这些方法有何区别？
 
看起来确实有重叠，但在设计、能力和目标用例上存在关键区别：
 
- **Microsoft Agent Framework (MAF)**：是构建AI代理的生产级SDK，提供简洁API，支持工具调用、会话管理和Azure身份集成。
- **Microsoft Foundry Agent Service**：是微软Foundry中的代理平台和部署服务，内建对Azure OpenAI、Azure AI搜索、Bing搜索和代码执行的连接。
 
仍然不确定选择哪个？

### 用例
 
让我们通过一些常见用例帮你理清：
 
> 问：我想快速开始构建生产级AI代理应用
>

>答：Microsoft Agent Framework是不错的选择。它通过`FoundryChatClient`提供了简单的Python风格API，仅需几行代码即可定义带工具和指令的代理。

>问：我需要具备Azure搜索和代码执行等集成的企业级部署
>
> 答：Microsoft Foundry Agent Service最合适。该服务平台支持多种模型，集成Azure AI搜索、Bing搜索和Azure功能，实现支持Foundry Portal中构建代理并大规模部署。
 
> 问：我还是有点糊涂，给我一个推荐
>
> 答：先用Microsoft Agent Framework构建代理，当需要生产环境部署和扩展时，再使用Microsoft Foundry Agent Service。此方法既能快速迭代代理逻辑，也提供清晰的企业部署路径。
 
让我们用表格总结主要差异：

| 框架 | 重点 | 核心概念 | 用例 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 简化的代理SDK，支持工具调用 | 代理、工具、Azure身份 | 构建AI代理、工具使用、多步骤工作流 |
| Microsoft Foundry Agent Service | 灵活模型，企业安全，代码生成，工具调用 | 模块化、协作、流程编排 | 安全、可扩展且灵活的AI代理部署 |

<a id="microsoft-agent-types-at-a-glance" name="microsoft-agent-types-at-a-glance"></a>

## Microsoft 代理类型一览

Microsoft 按平台分类代理，因此同一个词可能描述不同的选项。先问自己一个问题：**谁负责编排和运行时——是 Microsoft 还是你？**编排指的是决定下一步做什么：调用模型、使用工具或委派任务。运行时是执行这些步骤的环境。

将此问题与第 01 课中基于行为的代理类型区分开。一个目标驱动的旅行助手可能会使用多个不同的 Microsoft 平台。在这里，你是在选择如何构建和运行它，而不是改变其目标。首先确定你需要拥有多少代理执行权，然后比较平台选项。

### Microsoft 365 Copilot

如果用户在 Microsoft 365 Copilot 中工作，可以选择扩展 Copilot 自身引擎，或连接一个具有独立引擎的代理。两种方法都能将代理放在人们工作的地方；关键区别在于谁控制其模型和编排。

| 类型 | 定义 | 运行者 | 构建工具 |
| --- | --- | --- | --- |
| 声明式代理 | 向 Copilot 的编排器和模型添加你的指令、知识和操作。继承 Microsoft 365 的安全性、合规性和负责任的 AI 要求。 | Microsoft 在 Microsoft 365 中运行引擎，无需额外代理托管。 | Agent Builder 或 Copilot Studio；当前推荐使用 Work IQ Dev Tools 进行支持的专业编码场景。 |
| 自定义引擎代理 | 让你为复杂的自主或代理间场景选择模型、编排、知识和技能。 | 选定的引擎在 Copilot 内置编排之外运行。自定义方案需在 Microsoft 365 外托管；Copilot Studio 提供托管选项。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要仅凭代理出现的应用决定选择。Teams 或 Outlook 体验不自动意味着声明式代理。如果该体验背后需要你自有模型和编排，请考虑自定义引擎代理。对于自定义引擎，你还需确保方案符合安全、合规和负责任的 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent 服务提供了配置和编码之间的类似选择。指令、模型和工具能描述需求时选择提示代理。应用需提供框架和编排时选择托管代理。

| 类型 | 定义 | 运行者 | 适用情况 |
| --- | --- | --- | --- |
| 提示代理 | 模型、指令和工具的版本配置，通过 Responses API 调用。 | Foundry 运行编排和运行时。 | 你想快速实现，无需部署编排代码。 |
| 基于语音的提示代理 | 通过 Voice Live 连接的实时语音代理。 | Foundry 管理语音编排。 | 你需要语音交互但不想托管语音编排。 |
| 托管代理 | 你的代码和框架，如 Microsoft Agent Framework 或 LangGraph，运行在容器中。 | 你负责代理逻辑，Foundry 提供端点、身份验证、伸缩和可观察性。 | 你需要自有框架、状态、中间件或多代理编排。本课程中 Agent Framework 代码即通过此部署路径。 |

调用 Foundry 不要求有保存的代理。如果你的应用在每个请求都提供模型、指令和工具，可以直接调用 Responses API。此选项不同于保存的提示代理：代理定义存在于应用中，而非版本化的 Foundry 代理资源里。

> [!NOTE]
> Foundry 声明式工作流（预览）已于 2026 年 12 月 1 日停用。请改用基于代码的编排，使用 Microsoft Agent Framework。此停用不影响托管代理中的基于代码编排。详见 [工作流迁移指导](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)。

### Microsoft Copilot harness — 一个运行时，而非新的代理类型

Harness 是围绕模型运行代理循环的引擎。**Microsoft Copilot harness（预览）** 在运行时决定下一步操作，调用工具，应用技能，在沙箱中处理文件，并将任务分配给子代理。Microsoft 运行该循环和沙箱；您提供知识、技能和工具。

在 2026 年 10 月 28 日宣布的 **Foundry（公开预览）** 中，harness 是提示代理的可选运行时。您的资源仍然是提示代理，仍通过 Responses API 调用。选择此运行时不会将您的代理变成托管代理。

它添加了内置的文件系统、shell、web-fetch 和子代理工具，以及支持的 MCP 工具和打包为包含 `SKILL.md` 的文件夹的可重用技能。每个对话都有一个单独的沙箱工作区。将此想法与 [第12课的上下文工程](../12-context-engineering/README.md) 联系起来：技能为代理提供可重用的程序和其工作的支持上下文。

在 **Copilot Studio（预览）** 中，harness 是标准 harness 的替代方案。以自然语言描述代理，而非编写明确的对话主题。技能取代提示工具，hook 取代主题，代码解释器内置。Memory（预览）增加了来自之前交互的上下文；请查看 [第13课](../13-agent-memory/README.md) 了解内存的基本概念。构建、测试、评估和使用这些代理可能会通过基于使用的计费消耗 Copilot Credits。

在选择前请检查预览范围。在 Foundry 中，仅在创建代理时选择 harness；您无法切换现有代理，且不支持自带模型。在 Copilot Studio 中，也在创建时选择，但当前文档支持从标准 harness 代理创建一个由 harness 支持的代理；不支持回退。不要假设两个平台有相同的迁移选项。Microsoft 不建议在生产工作负载中使用 Foundry harness 预览版本。

### 我应该选择哪种？

> Q: 我的代理存在于 Teams 或 Outlook 中，我希望由 Microsoft 全权运行。
>
> A: 选择使用 Microsoft 365 Copilot 引擎的声明式代理。

> Q: 我想要 Azure 中最快的受管代理。
>
> A: 从 Foundry 提示代理开始。

> Q: 我的提示代理需要多步骤的文件、工具和技能工作，预览版也可以。
>
> A: 考虑使用带 Microsoft Copilot harness（预览版）的提示代理。

> Q: 我需要自己的框架、状态、中间件或多代理编排。
>
> A: 选择一个 Foundry 托管代理。

> Q: 我需要自己的模型和编排，但用户在 Microsoft 365 Copilot 中与代理交互。
>
> A: 选择定制引擎代理。

经验法则：**想让 Microsoft 运作“大脑”？选择声明式或提示代理。想掌控“大脑”？选择定制引擎或托管代理。**这里，“大脑”指的是编排，而不限于模型选择。

### 知识检测

**1. Microsoft Copilot harness 是一种新的代理类型吗？**

<details>
<summary>回答</summary>

不是。它是一个运行时选择；Foundry 提示代理仍然是提示代理。
</details>

**2. 哪种 Foundry 代理类型部署了 Microsoft Agent Framework 代码？**

<details>
<summary>回答</summary>

托管代理。
</details>

**3. 哪种 Microsoft 365 代理类型使用 Copilot 自身的编排器？**

<details>
<summary>回答</summary>

声明式代理。
</details>

## 我能否直接集成现有Azure生态工具，还是必须使用独立解决方案？


答案是肯定的，您可以将现有的 Azure 生态系统工具直接集成到 Microsoft Foundry Agent Service，特别是因为它已被设计为与其他 Azure 服务无缝协作。例如，您可以集成 Bing、Azure AI Search 和 Azure Functions。Microsoft Foundry 也有深度集成。

Microsoft Agent Framework 还通过 `FoundryChatClient` 和 Azure 身份集成了 Azure 服务，允许您直接从代理工具调用 Azure 服务。

## 示例代码

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 关于 AI Agent Frameworks 有更多问题吗？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流，参加办公时间并获得您的 AI Agents 问题的解答。

## 参考资料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概述</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比较 Microsoft 365 Copilot 声明式和定制引擎代理</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概述</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">与提示代理一起使用 Microsoft Copilot harness（预览）</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry 中的 Microsoft Copilot harness 公告（2026年10月28日）</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio（预览）中的 Microsoft Copilot harness</a>

## 上一课

[AI Agents 介绍及代理用例](../01-intro-to-ai-agents/README.md)

## 下一课

[理解 Agentic 设计模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->