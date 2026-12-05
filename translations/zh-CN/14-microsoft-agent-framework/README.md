# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-CN/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 介绍

本课将涵盖：

- 了解 Microsoft Agent Framework：关键特性与价值  
- 探索 Microsoft Agent Framework 的关键概念
- 高级 MAF 模式：工作流、中间件和内存

## 学习目标

完成本课后，您将了解如何：

- 使用 Microsoft Agent Framework 构建生产就绪的 AI 代理
- 将 Microsoft Agent Framework 的核心特性应用于您的代理用例
- 使用包括工作流、中间件和可观察性在内的高级模式

## 代码示例

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 的代码示例可在本仓库中的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件夹中找到。

## 了解 Microsoft Agent Framework

![Framework Intro](../../../translated_images/zh-CN/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是微软用于构建 AI 代理的统一框架。它具备灵活性，可以满足生产和研究环境中看到的各种代理用例，包括：

- <strong>顺序代理编排</strong>：适用于需要逐步工作流的场景。
- <strong>并发编排</strong>：适用于代理需同时完成任务的场景。
- <strong>群聊编排</strong>：适用于代理可在同一任务中协作的场景。
- <strong>任务交接编排</strong>：适用于代理在完成子任务后将任务交接给另一代理的场景。
- <strong>磁性编排</strong>：适用于管理代理创建并修改任务列表并协调子代理完成任务的场景。

为了支持生产环境中的 AI 代理，MAF 还包含以下功能：

- <strong>可观察性</strong>：通过 OpenTelemetry 实现，其中涵盖 AI 代理的每个操作，包括工具调用、编排步骤、推理流程及通过 Microsoft Foundry 仪表盘的性能监控。
- <strong>安全性</strong>：代理原生托管于 Microsoft Foundry，包含基于角色的访问控制、私有数据处理及内置内容安全控制。
- <strong>持久性</strong>：代理线程和工作流可以暂停、恢复和从错误中恢复，支持更长时间的运行。
- <strong>控制</strong>：支持人机协同工作流，任务可标记为需要人工审批。

Microsoft Agent Framework 同时注重互操作性，体现在：

- <strong>云无关性</strong>——代理可以在容器、本地及多个不同云平台运行。
- <strong>供应商无关性</strong>——代理可通过您偏好的 SDK 创建，包括 Azure OpenAI 和 OpenAI。
- <strong>集成开放标准</strong>——代理可使用代理间通信协议（Agent-to-Agent, A2A）及模型上下文协议（Model Context Protocol, MCP）来发现和使用其他代理及工具。
- <strong>插件和连接器</strong>——可连接到数据和内存服务，如 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant。

让我们来看这些功能如何应用于 Microsoft Agent Framework 的一些核心概念。

本地运行您的 Microsoft Agent Framework 代码，将其部署为托管代理到 Microsoft Foundry，或将其连接到 Foundry 提示代理。使用提示代理时，Foundry 会运行该代理的编排。使用托管代理时，您的代码负责编排，而 Foundry 负责托管。查看 [课程 02 中 Microsoft 代理类型一览](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 以区分框架选择与运行时和托管选择。

## Microsoft Agent Framework 的核心概念

### 代理

![Agent Framework](../../../translated_images/zh-CN/agent-components.410a06daf87b4fef.webp)


<strong>创建代理</strong>

代理创建是通过定义推理服务（LLM 提供者）、AI 代理需遵循的一组指令，以及分配一个 `name` 完成的。
在运行这些示例之前，请使用 [课程设置指南](../00-course-setup/README.md) 安装课程依赖项并配置您的 Microsoft Foundry 项目。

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

对于独立的 Azure OpenAI 终结点，请参阅 [课程 2 Azure OpenAI 示例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)。如果您同时使用 OpenAI，请在环境中设置 `OPENAI_API_KEY`。`OpenAIChatClient` 使用 Responses API，而 `OpenAIChatCompletionClient` 使用 Chat Completions API。

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

对于兼容 OpenAI 的 Chat Completions 终结点，请指定其基本 URL 和模型。此 [MiniMax](https://platform.minimaxi.com/) 示例还需要 `MINIMAX_API_KEY`。

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

有关使用 A2A 协议的远程代理，请参阅 [课程 11 A2A 示例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)。

<strong>运行代理</strong>

使用 `agent.run()` 获取完整响应。若要按更新接收，遍历 `agent.run(..., stream=True)`。

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

每次代理运行还可以有选项来定制参数，比如代理使用的 `max_tokens`、代理能够调用的 `tools`，甚至代理所用的 `model` 本身。

这在需要使用特定模型或工具完成用户任务的情况下非常有用。

<strong>工具</strong>

工具可以在定义代理时指定：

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

也可以在运行代理时指定：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>代理会话</strong>

使用 `agent.create_session()` 并将相同会话传递给每次运行，以在多轮对话中保持会话状态。没有会话的运行不会与后续运行共享上下文。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

然后，您可以序列化会话以供后续使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>代理中间件</strong>

代理与工具和 LLM 交互以完成用户任务。在某些场景下，我们希望在这些交互之间执行或跟踪操作。代理中间件使我们能够实现这一点，通过：

<em>函数中间件</em>

此中间件允许我们在代理与其调用的函数/工具之间执行操作。例如，你可能想要在函数调用时做一些日志记录。

下面的代码中，`next` 定义是否应调用下一个中间件或实际的函数。

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # 预处理：函数执行前记录日志
    print(f"[Function] Calling {context.function.name}")

    # 继续到下一个中间件或函数执行
    await next(context)

    # 后处理：函数执行后记录日志
    print(f"[Function] {context.function.name} completed")
```

<em>聊天中间件</em>

该中间件允许运行或记录代理和 LLM 之间请求的操作。

其中包含了诸如发送到 AI 服务的 `messages` 等重要信息。

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # 预处理：AI调用前的日志记录
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # 继续下一个中间件或AI服务
    await next(context)

    # 后处理：AI响应后的日志记录
    print("[Chat] AI response received")

```

<strong>代理记忆</strong>

如 `Agentic Memory` 课程中介绍，记忆是使代理跨不同上下文操作的重要元素。MAF 提供了几种不同类型的记忆：

<em>内存存储</em>

这是应用运行期间在会话中存储的内存。

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

<em>持久消息</em>

该记忆用于跨不同会话存储对话历史。它通过 `chat_message_store_factory` 定义：

```python
from agent_framework import ChatMessageStore

# 创建一个自定义消息存储
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

<em>动态记忆</em>


该内存在代理运行之前添加到上下文中。这些内存可以存储在诸如 mem0 之类的外部服务中：

```python
from agent_framework.mem0 import Mem0Provider

# 使用Mem0实现高级内存功能
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

<strong>代理可观察性</strong>

可观察性对于构建可靠且可维护的代理系统非常重要。MAF 集成了 OpenTelemetry，提供跟踪和计量以实现更好的可观察性。

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # 做些什么
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### 工作流

MAF 提供了预定义步骤的工作流，用于完成任务，并在这些步骤中包含 AI 代理作为组件。

工作流由不同的组件组成，允许更好的控制流程。工作流还支持<strong>多代理编排</strong>和<strong>检查点</strong>以保存工作流状态。

工作流的核心组件包括：

<strong>执行器</strong>

执行器接收输入消息，执行所分配的任务，然后产生输出消息。这样推动工作流向完成更大任务的方向前进。执行器可以是 AI 代理或自定义逻辑。

<strong>边缘</strong>

边缘用于定义工作流中消息的流向。这些可以是：

<em>直接边缘</em> - 执行器间简单的一对一连接：

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

<em>条件边缘</em> - 在满足某条件后激活。例如，当酒店房间不可用时，执行器可以建议其他选项。

<em>分支边缘</em> - 根据定义的条件将消息路由到不同执行器。例如，如果旅行客户有优先访问权限，其任务将通过另一工作流处理。

<em>分发边缘</em> - 向多个目标发送一条消息。

<em>汇聚边缘</em> - 从不同执行器收集多条消息并发送到一个目标。

<strong>事件</strong>

为了更好地可观察工作流，MAF 提供了内置的执行事件，包括：

- `WorkflowStartedEvent`  - 工作流执行开始
- `WorkflowOutputEvent` - 工作流产生输出
- `WorkflowErrorEvent` - 工作流遇到错误
- `ExecutorInvokeEvent`  - 执行器开始处理
- `ExecutorCompleteEvent`  - 执行器完成处理
- `RequestInfoEvent` - 发出请求

## 高级 MAF 模式

上面的章节涵盖了 Microsoft 代理框架的关键概念。构建更复杂代理时，可以考虑以下高级模式：

- <strong>中间件组合</strong>: 使用函数和聊天中间件链接多个中间件处理器（日记、身份验证、限流），以实现对代理行为的细粒度控制。
- <strong>工作流检查点</strong>: 使用工作流事件和序列化保存和恢复长时间运行的代理进程。
- <strong>动态工具选择</strong>: 结合工具说明的 RAG 与 MAF 的工具注册，针对每个查询只展示相关工具。
- <strong>多代理交接</strong>: 使用工作流边缘和条件路由，实现专门代理之间的交接编排。

## 在 Microsoft Foundry 上托管 LangChain / LangGraph 代理

Microsoft 代理框架是<strong>框架互操作的</strong> — 你不局限于使用 MAF 编写的代理。如果你已经有用 **LangChain** 或 **LangGraph** 构建的代理，可以作为 **Microsoft Foundry 托管代理** 运行，让 Foundry 管理运行时、会话、扩展、身份和协议端点，同时你的代理逻辑保持在 LangGraph 中。

这通过 `langchain_azure_ai.agents.hosting` 包实现，该包通过 Foundry 托管代理使用的相同协议暴露编译好的 LangGraph 图。

**1. 安装 hosting 额外包：**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` 额外包安装 Foundry 协议库：`azure-ai-agentserver-responses`（兼容 OpenAI 的 `/responses` 端点）和 `azure-ai-agentserver-invocations`（通用 `/invocations` 端点）。

**2. 选择托管协议：**

| 协议 | Host 类 | 端点 | 适用场景 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 需要 OpenAI 兼容的聊天、流式传输、响应历史和会话线程 — 推荐用于会话代理。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 需要自定义 JSON 格式、类似 webhook 的端点或非会话处理。 |

因为 **Responses API 是 Foundry 中代理式开发的主要 API**，大多数代理建议使用 `ResponsesHostServer` 起步。

**3. 配置环境变量**（先 `az login` 以让 `DefaultAzureCredential` 认证）：

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

当代理在 Foundry 作为托管代理运行时，平台会自动注入 `FOUNDRY_PROJECT_ENDPOINT`。

**4. 通过 Responses 协议暴露 LangGraph 代理：**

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

    # ChatOpenAI 在这里针对 Foundry 项目的 OpenAI 兼容（Responses）端点。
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

在本地用 `python main.py` 运行，然后发送 Responses 请求到 `http://localhost:8088/responses`。

**关键行为：**

- <strong>会话</strong>: 客户端通过传递 `previous_response_id` 或 `conversation` ID 继续会话。如果你的图用了 LangGraph 检查点，Foundry 会将会话状态关联到该检查点（生产环境中使用持久检查点；本地测试时 `MemorySaver` 也可）。
- <strong>人工干预</strong>: 如果图中使用了 LangGraph 的 `interrupt()`，`ResponsesHostServer` 会将待处理的中断呈现为 Responses 的 `function_call` / `mcp_approval_request` 项，客户端通过匹配的 `function_call_output` / `mcp_approval_response` 继续。
- **部署到 Foundry**: 使用 Azure 开发者 CLI — `azd ext install azure.ai.agents`，`azd ai agent init -m <manifest>`，`azd ai agent run`（本地，需 Docker），然后 `azd provision` 和 `azd deploy`。托管代理部署需要 **Foundry 项目经理** 角色。

该示例可运行版本位于 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。完整流程（Invocations 协议、自定义请求架构及故障排除）请参见 [以 Foundry 托管代理方式托管 LangGraph 代理](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)。

## 代码示例

Microsoft 代理框架的代码示例存放于本仓库中的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件夹下。

## 想了解更多关于 Microsoft Agent Framework 的内容吗？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流，参加办公时间，并获得 AI 代理相关问题的解答。
## 之前的课程

[AI 代理的内存](../13-agent-memory/README.md)

## 下一个课程


[构建计算机使用代理 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->