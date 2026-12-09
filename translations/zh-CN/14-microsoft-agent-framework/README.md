# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-CN/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 简介

本课程将介绍：

- 了解 Microsoft Agent Framework：主要功能和价值  
- 探索 Microsoft Agent Framework 的核心概念
- 高级 MAF 模式：工作流、中间件和记忆

## 学习目标

完成本课程后，你将了解如何：

- 使用 Microsoft Agent Framework 构建可用于生产环境的 AI 代理
- 将 Microsoft Agent Framework 的核心功能应用于你的 Agentic 使用场景
- 使用工作流、中间件和可观测性等高级模式

## 代码示例 

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 的代码示例可在此存储库中的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件下找到。

## 了解 Microsoft Agent Framework

![框架简介](../../../translated_images/zh-CN/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是 Microsoft 用于构建 AI 代理的统一框架。它具有灵活性，可应对生产和研究环境中各种各样的代理使用场景，包括：

- <strong>顺序代理编排</strong>：适用于需要逐步执行工作流的场景。
- <strong>并发编排</strong>：适用于代理需要同时完成任务的场景。
- <strong>群聊编排</strong>：适用于代理能够协作完成同一任务的场景。
- <strong>交接编排</strong>：适用于代理随着子任务完成而将任务相互移交的场景。
- <strong>磁性编排</strong>：适用于管理代理创建和修改任务列表，并协调子代理完成任务的场景。

为了在生产环境中交付 AI 代理，MAF 还包含以下功能：

- <strong>可观测性</strong>：通过使用 OpenTelemetry 以及 Microsoft Foundry 仪表板，监控 AI 代理的每项操作，包括工具调用、编排步骤、推理流程和性能。
- <strong>安全性</strong>：在 Microsoft Foundry 上原生托管代理，其中包括基于角色的访问权限、私有数据处理和内置内容安全等安全控制。
- <strong>持久性</strong>：代理线程和工作流可以暂停、恢复并从错误中恢复，从而支持运行时间更长的流程。
- <strong>控制</strong>：支持人在回路中的工作流，可将任务标记为需要人工审批。

Microsoft Agent Framework 还注重互操作性，具体体现在：

- <strong>与云无关</strong> - 代理可以在容器、本地环境以及多个不同的云中运行。
- <strong>与提供商无关</strong> - 可以通过你偏好的 SDK 创建代理，包括 Azure OpenAI 和 OpenAI
- <strong>集成开放标准</strong> - 代理可以利用 Agent-to-Agent(A2A) 和 Model Context Protocol (MCP) 等协议来发现和使用其他代理与工具。
- <strong>插件和连接器</strong> - 可以连接到 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant 等数据和记忆服务。

下面来看看这些功能如何应用于 Microsoft Agent Framework 的一些核心概念。

你可以在本地运行 Microsoft Agent Framework 代码，将其部署到 Microsoft Foundry 作为托管代理，或将其连接到 Foundry 提示代理。使用提示代理意味着由 Foundry 运行该代理的编排；部署托管代理则意味着由你的代码负责编排，而 Foundry 负责托管。请参阅[第 02 课：Microsoft 代理类型概览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)，以便区分框架选择与运行时和托管选择。

## Microsoft Agent Framework 的核心概念

### 代理

![Agent Framework](../../../translated_images/zh-CN/agent-components.410a06daf87b4fef.webp)

<strong>创建代理</strong>

创建代理时，需要定义推理服务（LLM 提供商）、
一组供 AI 代理遵循的指令，以及分配的 `name`。
运行这些示例之前，请安装课程依赖项并配置 Microsoft Foundry 项目
使用[课程设置指南](../00-course-setup/README.md)。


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

对于独立的 Azure OpenAI 终结点，请参阅[第 2 课 Azure OpenAI 示例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)。
如果还使用 OpenAI，请在环境中设置 `OPENAI_API_KEY`。`OpenAIChatClient`
使用 Responses API，而 `OpenAIChatCompletionClient` 使用 Chat Completions API。

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

对于兼容 OpenAI 的 Chat Completions 终结点，请指定其基本 URL 和模型。
此 [MiniMax](https://platform.minimaxi.com/) 示例还需要 `MINIMAX_API_KEY`。

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

对于使用 A2A 协议的远程代理，请参阅[第 11 课 A2A 示例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)。

<strong>运行代理</strong>

使用 `agent.run()` 获取完整响应。若要在更新到达时接收更新，
请遍历 `agent.run(..., stream=True)`。

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

每次代理运行还可以设置选项，以自定义参数，例如代理使用的 `max_tokens`、代理能够调用的 `tools`，甚至代理本身使用的 `model`。

当完成用户任务需要特定模型或工具时，这种方式非常有用。

<strong>工具</strong>

可以在定义代理时定义工具：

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

也可以在运行代理时定义工具：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>代理会话</strong>

使用 `agent.create_session()`，并在每次运行时传入同一会话，以便在多轮交互中
保留对话状态。不使用会话的运行不会与后续运行共享上下文。


```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

然后，你可以序列化会话，以便存储并在之后使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>代理中间件</strong>

代理通过与工具和 LLM 交互来完成用户任务。在某些场景中，我们希望在这些交互过程中执行操作或进行跟踪。代理中间件可以帮助我们实现这一点：

<em>函数中间件</em>

此中间件允许我们在代理与其将要调用的函数/工具之间执行操作。例如，你可能希望记录函数调用日志。

在下面的代码中，`next` 用于定义是调用下一个中间件还是实际函数。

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

此中间件允许我们在代理与 LLM 请求之间执行操作或记录日志。

其中包含重要信息，例如发送到 AI 服务的 `messages`。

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

<strong>代理记忆</strong>

如 `Agentic Memory` 课程中所述，记忆是使代理能够在不同上下文中运行的重要组成部分。MAF 提供多种不同类型的记忆：

<em>内存存储</em>

这是应用程序运行期间存储在会话中的记忆。

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

<em>持久化消息</em>

此记忆用于在不同会话间存储对话历史记录。它使用 `chat_message_store_factory` 定义：

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

<em>动态记忆</em>

在运行代理之前，会将此记忆添加到上下文中。这些记忆可以存储在 mem0 等外部服务中：

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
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

<strong>代理可观测性</strong>

可观测性对于构建可靠且易于维护的代理系统至关重要。MAF 与 OpenTelemetry 集成，可提供跟踪和计量数据，从而提升可观测性。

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

MAF 提供预定义步骤的工作流来完成任务，并将 AI 代理作为这些步骤中的组件。

工作流由不同组件组成，可实现更好的控制流。工作流还支持<strong>多代理编排</strong>和<strong>检查点</strong>，以保存工作流状态。

工作流的核心组件包括：

<strong>执行器</strong>

执行器接收输入消息，执行分配给它们的任务，然后生成输出消息。这会推动工作流向前发展，从而完成更大的任务。执行器可以是 AI 代理，也可以是自定义逻辑。

<strong>边</strong>

边用于定义工作流中消息的流向，包括：

<em>直接边</em> - 执行器之间简单的一对一连接：

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

<em>条件边</em> - 满足特定条件后激活。例如，酒店客房不可用时，执行器可以推荐其他选项。

*Switch-case 边* - 根据定义的条件将消息路由到不同的执行器。例如，如果旅行客户享有优先访问权限，其任务将通过另一个工作流处理。

<em>扇出边</em> - 将一条消息发送到多个目标。

<em>扇入边</em> - 收集来自不同执行器的多条消息，并发送给一个目标。

<strong>事件</strong>

为了更好地观测工作流，MAF 提供了执行过程中内置的事件，包括：

- `WorkflowStartedEvent`  - 工作流执行开始
- `WorkflowOutputEvent` - 工作流生成输出
- `WorkflowErrorEvent` - 工作流遇到错误
- `ExecutorInvokeEvent`  - 执行器开始处理
- `ExecutorCompleteEvent`  - 执行器完成处理
- `RequestInfoEvent` - 发出请求

## 高级 MAF 模式

上述章节介绍了 Microsoft Agent Framework 的核心概念。随着你构建更复杂的代理，以下是值得考虑的一些高级模式：

- <strong>中间件组合</strong>：使用函数中间件和聊天中间件串联多个中间件处理程序（日志记录、身份验证、速率限制），以精细控制代理行为。
- <strong>工作流检查点</strong>：使用工作流事件和序列化来保存并恢复长时间运行的代理流程。
- <strong>动态工具选择</strong>：将针对工具描述的 RAG 与 MAF 的工具注册相结合，根据每个查询仅提供相关工具。
- <strong>多代理交接</strong>：使用工作流边和条件路由来编排专业代理之间的交接。

## 在 Microsoft Foundry 上托管 LangChain / LangGraph 代理

Microsoft Agent Framework <strong>支持框架互操作</strong>——你并非只能使用 MAF 编写代理。如果你已经使用 **LangChain** 或 **LangGraph** 构建了代理，可以将其作为 <strong>Microsoft Foundry 托管代理</strong>运行，由 Foundry 为你管理运行时、会话、扩展、身份和协议终结点，同时你的代理逻辑仍保留在 LangGraph 中。

这可以通过 `langchain_azure_ai.agents.hosting` 包实现，该包可通过 Foundry 托管代理所使用的相同协议公开已编译的 LangGraph 图。

**1. 安装托管扩展：**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` 扩展会安装 Foundry 协议库：`azure-ai-agentserver-responses`（兼容 OpenAI 的 `/responses` 终结点）和 `azure-ai-agentserver-invocations`（通用 `/invocations` 终结点）。

**2. 选择托管协议：**

| 协议 | 托管类 | 终结点 | 适用场景 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 需要兼容 OpenAI 的聊天、流式传输、响应历史记录和对话线程——这是对话代理推荐的默认选项。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 需要自定义 JSON 结构、Webhook 风格的终结点或非对话处理。 |

由于 **Responses API 是 Foundry 中面向代理开发的主要 API**，因此大多数代理都应从 `ResponsesHostServer` 开始。

**3. 配置环境变量**（先配置 `az login`，以便 `DefaultAzureCredential` 可以进行身份验证）：

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

当代理之后作为托管代理在 Foundry 中运行时，平台会自动注入 `FOUNDRY_PROJECT_ENDPOINT`。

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

- <strong>对话</strong>：客户端通过传入 `previous_response_id` 或 `conversation` ID 来继续对话。如果你的图使用 LangGraph 检查点器编译，Foundry 会将对话状态与检查点关联起来（在生产环境中使用持久检查点器；`MemorySaver` 适合本地测试）。
- <strong>人在回路中</strong>：如果你的图使用 LangGraph `interrupt()`，`ResponsesHostServer` 会将待处理的中断显示为 Responses `function_call` / `mcp_approval_request` 项，客户端则使用匹配的 `function_call_output` / `mcp_approval_response` 恢复。
- **部署到 Foundry**：此本地 `ResponsesHostServer` 示例本身并不是 Foundry 部署模板。若要实际部署，请按照当前的[托管代理快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)，选择其 LangChain/LangGraph 路径，并使用维护中的 [Foundry 托管代理示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。部署需要 **Foundry Project Manager** 角色以及额外的项目先决条件；在预配资源之前，请先查看模板。

此示例的可运行本地版本位于 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。有关完整的 LangGraph 托管指南，包括 Invocations 协议、自定义请求架构和故障排除，请参阅 [将 LangGraph 代理托管为 Foundry 托管代理](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)。

## 代码示例 

Microsoft Agent Framework 的代码示例可在此存储库的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 文件中找到。

## 对 Microsoft Agent Framework 还有更多问题吗？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流、参加答疑时间，并获得 AI 代理相关问题的解答。
## 上一课

[AI 代理的记忆](../13-agent-memory/README.md)

## 下一课

[构建计算机使用代理 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->