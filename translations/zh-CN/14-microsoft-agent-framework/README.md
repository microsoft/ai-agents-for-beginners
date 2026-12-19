# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-CN/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 简介

本课将介绍：

- 了解 Microsoft Agent Framework：主要功能与价值  
- 探索 Microsoft Agent Framework 的核心概念
- 高级 MAF 模式：工作流、中间件和记忆

## 学习目标

完成本课后，你将了解如何：

- 使用 Microsoft Agent Framework 构建可用于生产环境的 AI 智能体
- 将 Microsoft Agent Framework 的核心功能应用于智能体用例
- 使用工作流、中间件和可观测性等高级模式

## 代码示例 

代码示例 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 可以在此存储库中的以下位置找到： `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件。

## 了解 Microsoft Agent Framework

![框架简介](../../../translated_images/zh-CN/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是 Microsoft 用于构建 AI 智能体的统一框架。它灵活多样，可满足生产和研究环境中的各种智能体用例，包括：

- <strong>顺序智能体编排</strong> 适用于需要逐步执行工作流的场景。
- <strong>并发编排</strong> 适用于多个智能体需要同时完成任务的场景。
- <strong>群聊编排</strong> 适用于多个智能体协作完成同一任务的场景。
- <strong>交接编排</strong> 适用于智能体在完成子任务后将任务交接给其他智能体的场景。
- <strong>磁吸式编排</strong> 适用于由管理器智能体创建和修改任务列表，并协调子智能体完成任务的场景。

为了在生产环境中交付 AI 智能体，MAF 还包含以下功能：

- <strong>可观测性</strong> 通过使用 OpenTelemetry，对 AI 智能体的每项操作进行监测，包括工具调用、编排步骤、推理流程，以及通过 Microsoft Foundry 仪表板进行的性能监控。
- <strong>安全性</strong> 通过在 Microsoft Foundry 上原生托管智能体，获得基于角色的访问控制、私有数据处理和内置内容安全等安全控制。
- <strong>持久性</strong> 智能体线程和工作流可以暂停、恢复并从错误中恢复，从而支持运行时间较长的流程。
- <strong>控制</strong> 支持人在环工作流，可将任务标记为需要人工批准。

Microsoft Agent Framework 还注重互操作性，具体方式包括：

- <strong>不依赖特定云平台</strong> &#45; 智能体可以在容器、本地环境以及多个不同的云平台中运行。
- <strong>不依赖特定服务提供商</strong> &#45; 可以使用你偏好的 SDK 创建智能体，包括 Azure OpenAI 和 OpenAI
- <strong>集成开放标准</strong> &#45; 智能体可以使用 Agent&#45;to&#45;Agent 等协议(A2A) 以及 Model Context Protocol (MCP) 来发现并使用其他智能体和工具。
- <strong>插件和连接器</strong> &#45; 可以连接到 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant 等数据与记忆服务。

下面来看看这些功能如何应用于 Microsoft Agent Framework 的一些核心概念。

你可以在本地运行 Microsoft Agent Framework 代码，将其部署到 Microsoft Foundry 作为托管智能体，或将其连接到 Foundry 提示智能体。使用提示智能体意味着由 Foundry 运行该智能体的编排；部署托管智能体则意味着由你的代码负责编排，而 Foundry 负责托管。请参阅 [第 02 课中的 Microsoft 智能体类型一览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 以区分框架选择与运行时和托管方式的选择。

## Microsoft Agent Framework 的核心概念

### 智能体

![Agent Framework](../../../translated_images/zh-CN/agent-components.410a06daf87b4fef.webp)

<strong>创建智能体</strong>

创建智能体时，需要定义推理服务 (LLM 提供商)、一组供 AI 智能体遵循的
指令，以及分配给它的 `name`.
安装课程依赖项并配置 Microsoft Foundry 项目
请使用 [课程设置指南](../00-course-setup/README.md) 然后运行
这些示例。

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

如需使用独立的 Azure OpenAI 终结点，请参阅 [第 2 课 Azure OpenAI 示例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework 还包含两个 OpenAI 客户端。它们的区别在于调用的
API：

• **`OpenAIChatClient`**: 使用 Responses API，也就是本课程用于智能体和工具的较新 API。

• **`OpenAIChatCompletionClient`**: 使用 Chat Completions API，也就是较旧的“发送消息，获取回复”API，许多现有应用仍在使用它。

在本课程中，这两个客户端都会连接到 Microsoft Foundry 中的模型部署。传入
和 `azure_endpoint` 以及 `credential`，使用 `AZURE_OPENAI_ENDPOINT` 和
`AZURE_OPENAI_DEPLOYMENT` 课程设置指南 [中的值：](../00-course-setup/README.md):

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

如果不确定该选哪个，请选择 `OpenAIChatClient`。 `model` 值是 Foundry 部署的
名称，因此它遵循
[Foundry 模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
而不是 OpenAI 的计划。

对于兼容 OpenAI 的 Chat Completions 终结点，请指定其基 URL 和模型。
此 [MiniMax](https://platform.minimaxi.com/) 示例还需要 `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

如需使用 A2A 协议的远程智能体，请参阅 [第 11 课 A2A 示例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

<strong>运行智能体</strong>

使用 `agent.run()` 以获取完整响应。若要在更新到达时接收它们，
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

每次智能体运行还可以设置选项，以自定义参数，例如智能体使用的 `max_tokens` 、该智能体可以调用的 `tools` ，甚至用于该智能体的 `model` 本身。

当完成用户任务需要特定模型或工具时，这很有用。

<strong>工具</strong>

既可以在定义智能体时定义工具：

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

也可以在运行智能体时定义工具：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>智能体会话</strong>

使用 `agent.create_session()` 并在每次运行时传入同一会话，以便在不同轮次之间保留
对话状态。不使用会话的运行不会与后续运行共享上下文
。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

随后可以序列化会话，以便存储并在以后使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>智能体中间件</strong>

智能体通过与工具和 LLM 交互来完成用户任务。在某些场景中，我们希望在这些交互过程中执行操作或进行跟踪。智能体中间件可以通过以下方式实现这一点：

<em>函数中间件</em>

此中间件允许我们在智能体与其将要调用的函数工具之间执行操作。比如，你可能想要记录函数调用的日志。/聊天中间件

在下面的代码中， `next` 用于决定是调用下一个中间件还是实际函数。

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

<em>聊天中间件</em>

此中间件允许我们在智能体与 LLM 之间的请求过程中执行操作或记录日志。

其中包含重要信息，例如发送到 AI 服务的 `messages` 内容。

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

<strong>智能体记忆</strong>

在 [智能体记忆课程](../13-agent-memory/README.md)中，你了解了记忆的重要性：
它让智能体记住你告诉它的内容，这样你就不必重复说明。
Microsoft Agent Framework 提供了三个用于记忆的构建模块，每个模块都
建立在前一个模块的基础上。你不必一开始就全部使用。可以从会话开始，
并在智能体需要时再添加其他模块。

<em>使用会话实现短期记忆</em>

一个 <strong>会话</strong> 保存一次对话的历史记录。可以把它想象成智能体在交谈时
随身保留的记事本。你已在上面的“智能体会话”部分了解过会话：

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

无需进行额外设置。Agent Framework 会使用内置的
历史记录提供程序 **为你在会话中保存消息；它是一个加载和保存消息的组件，** (名为)
。这个记事本只在程序运行期间有效。 `InMemoryHistoryProvider`将对话保存以供日后使用

*若要在应用重启后继续对话，请保存会话，并在之后重新加载。*

可将会话（包括其历史记录）转换为可存储为 JSON 的普通数据：
`to_dict()` 智能体能够回答“里斯本”，是因为恢复的会话仍然保留着之前的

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

消息。实际应用通常会在数据库中为每位用户保存一个会话，而不是
保存到本地文件中。
使用上下文提供程序实现长期记忆

*有时，智能体应该记住不同*

次 *对话中出现的某个事实，例如某位* 旅行者最喜欢的座位。
上下文提供程序 **负责处理此类记忆。它是一个小型类，包含** 两个钩子，Agent Framework 会在每次运行时调用它们：
在调用模型之前运行。可用它添加智能体应该记住的内容，例如“这位旅行者喜欢靠窗的座位”。

• **`before_run`**: 在模型回复后运行。可用它发现值得保留的新事实。

• **`after_run`**: 下面是一个用于记住某类偏好的简单提供程序：

要使用它，请将提供程序传递给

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

以及你在 `as_agent()` 本课开头 `client` 创建的同一个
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

第二次运行会启动一个全新的会话，因此无法看到第一次对话的内容。不过，
智能体仍会推荐靠窗的座位，因为 `before_run` 已将保存的偏好添加
到其指令中。会话也仍像以前一样正常工作：除非你提供自己的历史记录提供程序，否则 Agent Framework 会自动添加其
内置历史记录提供程序。

此示例会在内存中为每位用户保存偏好，这对于学习来说没有问题。
在实际应用中，你会在数据库中按用户保存这些偏好。现成的记忆服务也能以相同方式接入。例如，可选的
包 `agent-framework-mem0` 在撰写本文时属于 (预发行版本，
它提供) ，用于将记忆存储在 `Mem0ContextProvider`Mem0
[智能体可观测性](../13-agent-memory/README.md#mem0).

**可观测性对于构建可靠且易于维护的智能体系统非常重要。MAF 集成了 OpenTelemetry，可提供跟踪和指标，从而改善可观测性。**

工作流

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

### MAF 提供预定义步骤来完成任务的工作流，并将 AI 智能体作为这些步骤中的组件。

工作流由不同组件构成，可实现更好的流程控制。工作流还支持

多智能体编排 <strong>以及</strong> 检查点 **以保存工作流状态。** 工作流的核心组件包括：

执行器

**执行器接收输入消息，执行分配给它的任务，然后生成输出消息。这会推动工作流向前推进，以完成更大的任务。执行器可以是 AI 智能体，也可以是自定义逻辑。**

边

**边用于定义工作流中的消息流向，可以是：**

直接边

*&#45; 执行器之间简单的一对一连接：* 条件边

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*&#45; 在满足特定条件后激活。例如，酒店房间不可用时，执行器可以推荐其他选项。* 分支边

*&#45; 根据定义的条件将消息路由到不同的执行器。例如，如果旅游客户拥有优先访问权限，则通过另一个工作流处理其任务。* 扇出边

*&#45; 将一条消息发送到多个目标。* 扇入边

*&#45; 收集来自多个执行器的消息并发送给一个目标。* 事件

**为了更好地观测工作流，MAF 提供了用于跟踪执行过程的内置事件，包括：**

&#45; 工作流执行开始

- `WorkflowStartedEvent`  &#45; 工作流生成输出
- `WorkflowOutputEvent` &#45; 工作流遇到错误
- `WorkflowErrorEvent` &#45; 执行器开始处理
- `ExecutorInvokeEvent`  &#45; 执行器完成处理
- `ExecutorCompleteEvent`  &#45; 发出请求
- `RequestInfoEvent` 高级 MAF 模式

## 以上各部分介绍了 Microsoft Agent Framework 的核心概念。随着你构建更复杂的智能体，以下高级模式值得考虑：

中间件组合

- <strong>串联多个中间件处理程序</strong>: 日志记录、身份验证、速率限制 (使用函数中间件和聊天中间件，精细控制智能体行为。) 工作流检查点
- **使用工作流事件和序列化来保存和恢复长时间运行的智能体流程。**: 动态工具选择
- **将基于工具描述的 RAG 与 MAF 的工具注册结合起来，为每个查询仅提供相关工具。**: 多智能体交接
- **使用工作流边和条件路由来协调专业智能体之间的交接。**: 在 Microsoft Foundry 上托管 LangChain

## 在 Microsoft Foundry 上托管 LangGraph / 智能体

Microsoft Agent Framework 是 <strong>可与其他框架互操作的</strong> ——您不局限于使用 MAF 编写的代理。如果您已经使用 **LangChain** 或 **LangGraph**, 则可以将其作为 **Microsoft Foundry 托管代理** 运行，这样 Foundry 会为您管理运行时、会话、扩展、身份和协议终结点，同时您的代理逻辑仍保留在 LangGraph 中。

此功能通过 `langchain_azure_ai.agents.hosting` 软件包实现，该软件包可通过 Foundry 托管代理使用的相同协议公开已编译的 LangGraph 图。

**1. 安装托管附加组件:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

此 `hosting` 附加组件会安装 Foundry 协议库： `azure-ai-agentserver-responses` (与 OpenAI 兼容的 `/responses` 终结点) 以及 `azure-ai-agentserver-invocations` (通用 `/invocations` 终结点).

**2. 选择托管协议:**

| 协议 | 主机类 | 终结点 | 适用场景 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 您需要与 OpenAI 兼容的聊天、流式传输、响应历史记录和对话串接功能——这是对话代理的推荐默认选项。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 您需要自定义 JSON 格式、类似 webhook 的终结点，或非对话式处理。 |

由于 **Responses API 是 Foundry 中面向代理开发的主要 API**, 因此，对于大多数代理，请从 `ResponsesHostServer` 开始。

**3. 配置环境变量** (`az login` 优先设置，以便 `DefaultAzureCredential` 进行身份验证):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

当代理随后作为 Foundry 中的托管代理运行时，平台会自动注入 `FOUNDRY_PROJECT_ENDPOINT` 。

**4. 通过 Responses 协议公开 LangGraph 代理:**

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

在本地运行它： `python main.py`，然后向 `http://localhost:8088/responses`.

**关键行为:**

- <strong>对话</strong>: 客户端通过传递 `previous_response_id` 或 `conversation` ID 来继续对话。如果您的图使用 LangGraph 检查点保存器编译，Foundry 会将对话状态关联到检查点 (在生产环境中使用持久化检查点保存器； `MemorySaver` 适合本地测试).
- <strong>人在回路中</strong>: 如果您的图使用 LangGraph `interrupt()`, `ResponsesHostServer` 会将待处理的中断呈现为 Responses `function_call` / `mcp_approval_request` 项，客户端则使用匹配的 `function_call_output` / `mcp_approval_response`.
- **部署到 Foundry**: 此本地 `ResponsesHostServer` 示例本身并非 Foundry 部署模板。若要进行实际部署，请遵循当前的 [托管代理快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)，选择其中的 LangChain/LangGraph 路径，并使用维护中的 [Foundry 托管代理示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。部署需要 **Foundry Project Manager** 角色以及其他项目先决条件；预配资源之前，请先查看模板。

此示例的可运行本地版本位于 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。有关完整的 LangGraph 托管指南（包括 Invocations 协议、自定义请求架构和故障排除），请参阅 [将 LangGraph 代理托管为 Foundry 托管代理](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## 代码示例 

Microsoft Agent Framework 的代码示例可在此仓库的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件中找到。

## 对 Microsoft Agent Framework 还有其他问题？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ，与其他学习者交流、参加答疑时段，并获得有关 AI 代理问题的解答。
## 上一课

[AI 代理的记忆](../13-agent-memory/README.md)

## 下一课

[构建计算机操作代理 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->