# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-CN/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 简介

本课将涵盖：

- 了解 Microsoft Agent Framework：主要功能与价值  
- 探索 Microsoft Agent Framework 的核心概念
- 高级 MAF 模式：工作流、中间件和记忆

## 学习目标

完成本课后，你将了解如何：

- 使用 Microsoft Agent Framework 构建可投入生产的 AI 智能体
- 将 Microsoft Agent Framework 的核心功能应用于智能体用例
- 使用工作流、中间件和可观测性等高级模式

## 代码示例 

有关 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 的代码示例可在本仓库的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件中找到。

## 了解 Microsoft Agent Framework

![框架简介](../../../translated_images/zh-CN/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是 Microsoft 用于构建 AI 智能体的统一框架。它能够灵活应对生产和研究环境中的各种智能体用例，包括：

- <strong>顺序智能体编排</strong> 适用于需要逐步执行工作流的场景。
- <strong>并行编排</strong> 适用于智能体需要同时完成任务的场景。
- <strong>群聊编排</strong> 适用于多个智能体共同协作完成一项任务的场景。
- <strong>交接编排</strong> 适用于智能体在完成子任务后将任务交接给彼此的场景。
- <strong>磁性编排</strong> 适用于管理智能体创建和修改任务列表，并协调子智能体完成任务的场景。

为了在生产环境中交付 AI 智能体，MAF 还提供以下功能：

- <strong>可观测性</strong> 通过 OpenTelemetry 跟踪 AI 智能体的每个操作，包括工具调用、编排步骤和推理流程，并通过 Microsoft Foundry 仪表板监控性能。
- <strong>安全性</strong> 通过在 Microsoft Foundry 上原生托管智能体实现，其安全控制包括基于角色的访问、私有数据处理和内置内容安全功能。
- <strong>持久性</strong> 智能体线程和工作流可以暂停、恢复并从错误中恢复，从而支持运行时间较长的流程。
- <strong>控制</strong> 支持人工参与的工作流，可将任务标记为需要人工审批。

Microsoft Agent Framework 还通过以下方式实现互操作性：

- <strong>云平台无关</strong> - 智能体可以在容器、本地环境和多个不同的云平台上运行。
- <strong>提供商无关</strong> - 可通过首选的 SDK 创建智能体，包括 Azure OpenAI 和 OpenAI。
- <strong>集成开放标准</strong> - 智能体可以利用 Agent-to-Agent(A2A) 和 Model Context Protocol (MCP) 等协议发现和使用其他智能体及工具。
- <strong>插件和连接器</strong> - 可以连接 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant 等数据和记忆服务。

下面来看看这些功能如何应用于 Microsoft Agent Framework 的一些核心概念。

你可以在本地运行 Microsoft Agent Framework 代码，将其作为托管智能体部署到 Microsoft Foundry，或将其连接到 Foundry 提示智能体。使用提示智能体时，Foundry 负责运行该智能体的编排；部署托管智能体时，代码负责编排，而 Foundry 负责托管。请参阅 [第 02 课中的 Microsoft 智能体类型概览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 以区分框架选择与运行时和托管选择。

## Microsoft Agent Framework 的核心概念

### 智能体

![Agent Framework](../../../translated_images/zh-CN/agent-components.410a06daf87b4fef.webp)

<strong>创建智能体</strong>

创建智能体时，需要定义推理服务 (LLM 提供商)、
AI 智能体应遵循的一组指令，以及分配的 `name`.
运行这些示例之前，请安装课程依赖项并配置 Microsoft Foundry 项目，
具体方法参见 [课程设置指南](../00-course-setup/README.md) 。
随后即可运行示例。

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

有关独立 Azure OpenAI 终结点，请参阅 [第 2 课的 Azure OpenAI 示例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework 还包含两个 OpenAI 客户端。它们的区别在于
调用的 API 不同：

• **`OpenAIChatClient`**: 使用 Responses API，这是本课程用于智能体和工具的较新 API。

• **`OpenAIChatCompletionClient`**: 使用 Chat Completions API，这是较旧的“发送消息、接收回复”API，许多现有应用仍在使用它。

在本课程中，两个客户端都连接到 Microsoft Foundry 中的模型部署。你需要
向它们传入 `azure_endpoint` 和 `credential`，分别使用 `AZURE_OPENAI_ENDPOINT` 和
`AZURE_OPENAI_DEPLOYMENT` 的值，这些值来自 [课程设置指南](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

如果不确定该选哪个，请选择 `OpenAIChatClient`。 `model` 的值是
Foundry 部署的名称，因此它遵循
[Foundry 模型停用计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
，而不是 OpenAI 的计划。

对于兼容 OpenAI 的 Chat Completions 终结点，请指定其基础 URL 和模型。
此 [MiniMax](https://platform.minimaxi.com/) 示例还需要 `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

有关使用 A2A 协议的远程智能体，请参阅 [第 11 课的 A2A 示例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

<strong>运行智能体</strong>

使用 `agent.run()` 获取完整响应。若要在更新到达时接收它们，
请遍历 `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

每次运行智能体时，还可以通过选项自定义参数，例如智能体使用的 `max_tokens` 、智能体能够调用的 `tools` ，甚至智能体使用的 `model` 本身。

当完成用户任务需要特定模型或工具时，这很有用。

<strong>工具</strong>

可以在定义智能体时定义工具：

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

也可以在运行智能体时定义：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>智能体会话</strong>

使用 `agent.create_session()` 并在每次运行时传入同一个会话，以便
在多轮对话之间保留对话状态。不使用会话的运行不会与
后续运行共享上下文。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

然后可以序列化会话，以便存储起来供以后使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>智能体中间件</strong>

智能体通过与工具和 LLM 交互来完成用户任务。在某些场景中，我们希望在这些交互之间执行或跟踪操作。智能体中间件通过以下方式实现这一点：

<em>函数中间件</em>

此中间件允许我们在智能体与其将要调用的函数/或工具之间执行操作。例如，可以用它来记录函数调用日志。

在下面的代码中， `next` 决定是调用下一个中间件还是实际函数。

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

<em>聊天中间件</em>

此中间件允许我们在智能体与 LLM 之间的请求过程中执行或记录操作。

其中包含发送给 AI 服务的重要信息，例如 `messages` 。

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

<strong>智能体记忆</strong>

在 [智能体记忆课程](../13-agent-memory/README.md)中，你了解了记忆为何重要：
它让智能体记住你告诉它的内容，这样你就不必重复。
Microsoft Agent Framework 为记忆提供了三个构建模块，
每个模块都以前一个为基础。你不必一次使用全部三个。先从会话开始，
再根据智能体的需要添加其他模块。

<em>使用会话实现短期记忆</em>

一个 <strong>会话</strong> 保存一次对话的历史记录。可以把它想象成智能体在对话时
使用的记事本。你已在上面的“智能体会话”部分了解了会话：

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

无需进行额外设置。Agent Framework 使用内置的
历史记录提供程序为你在会话中保存消息， <strong>历史记录提供程序</strong> (用于加载和保存消息的组件)
名为 `InMemoryHistoryProvider`。这个记事本只在程序运行期间保留。

<em>保存对话以备后用</em>

要在应用重启后继续对话，请保存会话并再次加载。
`to_dict()` 将会话及其历史记录转换为可存储为 JSON 的普通数据：

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

智能体能够回答“里斯本”，因为恢复的会话仍保留着之前的
消息。实际应用通常会在数据库中为每个用户保存一个会话，
而不是保存在本地文件中。

<em>使用上下文提供程序实现长期记忆</em>

有时，智能体需要在 <em>不同</em> 对话之间记住某个事实，例如
旅客偏爱的座位。 <strong>上下文提供程序</strong> 负责处理这一点。它是一个小型类，包含
两个由 Agent Framework 在每次运行时调用的钩子：

• **`before_run`**: 在调用模型之前运行。用它添加智能体应记住的内容，例如“这位旅客喜欢靠窗座位”。

• **`after_run`**: 在模型回复后运行。用它发现值得保存的新事实。

下面是一个记住某一类偏好的简单提供程序：

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

要使用它，请将提供程序传给 `as_agent()` ，并传入你在 `client` 本课开头创建的同一个
：

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

第二次运行会启动一个新会话，因此它无法看到第一次对话。
智能体仍然建议靠窗座位，因为 `before_run` 将保存的偏好添加到了
其指令中。会话也会像以前一样继续工作：除非你提供自己的历史记录提供程序，
否则 Agent Framework 会自动添加内置提供程序。

此示例在内存中保存所有用户的偏好，这对于学习来说足够了。
在实际应用中，你应在数据库中按用户保存偏好。现成的记忆服务也以
相同的方式接入。例如，可选的 `agent-framework-mem0` 包 (撰写本文时
为预发布版本) 提供 `Mem0ContextProvider`，它将记忆存储在
[Mem0](../13-agent-memory/README.md#mem0).

<strong>智能体可观测性</strong>

可观测性对于构建可靠且易于维护的智能体系统至关重要。MAF 与 OpenTelemetry 集成，提供追踪和度量工具，以提高可观测性。

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### 工作流

MAF 提供工作流，即为完成任务而预先定义的一系列步骤，其中可将 AI 智能体作为步骤的组件。

工作流由不同组件组成，以便更好地控制流程。工作流还支持 <strong>多智能体编排</strong> 和 <strong>检查点</strong> ，以保存工作流状态。

工作流的核心组件包括：

<strong>执行器</strong>

执行器接收输入消息，执行分配给它们的任务，然后生成输出消息。这使工作流向完成更大任务的目标推进。执行器可以是 AI 智能体或自定义逻辑。

<strong>边</strong>

边用于定义工作流中的消息流向。边可以是：

<em>直接边</em> - 执行器之间简单的一对一连接：

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

<em>条件边</em> - 在满足特定条件后激活。例如，当酒店房间不可用时，执行器可以推荐其他选项。

<em>分支选择边</em> - 根据定义的条件将消息路由到不同的执行器。例如，如果旅行客户享有优先服务，其任务将通过另一个工作流处理。

<em>扇出边</em> - 将一条消息发送到多个目标。

<em>扇入边</em> - 收集来自不同执行器的多条消息并发送到一个目标。

<strong>事件</strong>

检查每个 `event.type` 上的 `WorkflowEvent` 以了解发生了什么：

- `started` - 工作流开始执行
- `output` - 工作流在以下位置生成输出： `event.data`
- `failed` - 工作流因错误而终止
- `executor_invoked` - 执行器开始处理
- `executor_completed` - 执行器完成处理
- `request_info` - 执行器请求输入。使用 `event.request_id` 发送答案。

## 高级 MAF 模式

以上章节介绍了 Microsoft Agent Framework 的核心概念。构建更复杂的智能体时，可以考虑以下高级模式：

- <strong>中间件组合</strong>: 将多个中间件处理程序 (日志记录、身份验证、速率限制) 通过函数和聊天中间件串联起来，精细控制智能体行为。
- <strong>工作流检查点</strong>: 使用工作流事件和序列化来保存和恢复长时间运行的智能体流程。
- <strong>动态工具选择</strong>: 结合基于工具描述的 RAG 和 MAF 的工具注册功能，仅为每次查询提供相关工具。
- <strong>多智能体交接</strong>: 使用工作流边和条件路由，编排专业智能体之间的任务交接。

## 托管 LangChain / Microsoft Foundry 上的 LangGraph 智能体

Microsoft Agent Framework <strong>可与其他框架互操作</strong>——你不局限于使用 MAF 编写的代理。如果你已经使用 **LangChain** 或 **LangGraph** 构建了代理，可以将其作为 <strong>Microsoft Foundry 托管代理</strong>运行，这样 Foundry 就会为你管理运行时、会话、扩缩容、身份和协议端点，同时你的代理逻辑仍保留在 LangGraph 中。

这通过 `langchain_azure_ai.agents.hosting` 包实现，它可以通过 Foundry 托管代理使用的相同协议公开已编译的 LangGraph 图。

**1. 安装托管扩展：**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` 扩展会安装 Foundry 协议库：`azure-ai-agentserver-responses`（兼容 OpenAI 的 `/responses` 端点）和 `azure-ai-agentserver-invocations`（通用 `/invocations` 端点）。

**2. 选择托管协议：**

| 协议 | 托管类 | 端点 | 适用场景 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 你需要兼容 OpenAI 的聊天、流式传输、响应历史和对话串联功能——这是对话式代理的推荐默认选项。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 你需要自定义 JSON 结构、类似 webhook 的端点，或非对话式处理。 |

由于 **Responses API 是 Foundry 中面向代理开发的主要 API**，大多数代理都应从 `ResponsesHostServer` 开始。

**3. 配置环境变量**（先设置 `az login`，以便 `DefaultAzureCredential` 进行身份验证）：

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

之后，当代理作为托管代理在 Foundry 中运行时，平台会自动注入 `FOUNDRY_PROJECT_ENDPOINT`。

**4. 通过 Responses 协议公开 LangGraph 代理：**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

使用 `python main.py` 在本地运行，然后向 `http://localhost:8088/responses` 发送 Responses 请求。

**关键行为：**

- <strong>对话</strong>：客户端通过传递 `previous_response_id` 或 `conversation` ID 来继续对话。如果你的图使用 LangGraph 检查点保存器编译，Foundry 会将对话状态关联到检查点（生产环境中请使用持久化检查点保存器；`MemorySaver` 适合本地测试）。
- <strong>人在回路中</strong>：如果你的图使用 LangGraph `interrupt()`，`ResponsesHostServer` 会将待处理的中断作为 Responses `function_call` / `mcp_approval_request` 项公开，客户端则使用匹配的 `function_call_output` / `mcp_approval_response` 恢复执行。
- **部署到 Foundry**：此本地 `ResponsesHostServer` 示例本身并不是 Foundry 部署模板。若要实际部署，请遵循当前的[托管代理快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)，选择其中的 LangChain/LangGraph 路径，并使用维护中的 [Foundry 托管代理示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。部署需要 <strong>Foundry 项目经理</strong>角色和其他项目先决条件；在预配资源之前，请先查看模板。

此示例的可运行本地版本位于 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。有关完整的 LangGraph 托管操作指南，包括 Invocations 协议、自定义请求架构和故障排除，请参阅[将 LangGraph 代理托管为 Foundry 托管代理](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)。

## 代码示例 

Microsoft Agent Framework 的代码示例可在此存储库的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件中找到。

## 对 Microsoft Agent Framework 还有更多疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流、参加答疑时间，并获得 AI 代理相关问题的解答。
## 上一课

[AI 代理的记忆](../13-agent-memory/README.md)

## 下一课

[构建计算机使用代理 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->