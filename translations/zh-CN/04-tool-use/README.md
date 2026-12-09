[![如何设计优秀的 AI 代理](../../../translated_images/zh-CN/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(点击上方图片观看本课视频)_

# 工具使用设计模式

工具很有意思，因为它们能让 AI 代理具备更广泛的能力。代理原本只能执行有限的一组操作，而添加工具后，它就可以执行各种各样的操作。本章将介绍工具使用设计模式，说明 AI 代理如何使用特定工具来实现目标。

## 简介

本课将解答以下问题：

- 什么是工具使用设计模式？
- 它适用于哪些使用场景？
- 实现这一设计模式需要哪些/要素和构建模块？
- 使用工具使用设计模式构建可信 AI 代理时，需要特别注意什么？

## 学习目标

完成本课后，你将能够：

- 定义工具使用设计模式及其用途。
- 识别适用工具使用设计模式的使用场景。
- 了解实现这一设计模式所需的关键要素。
- 了解如何确保使用这一设计模式的 AI 代理值得信赖。

## 什么是工具使用设计模式？

“ <strong>工具使用设计模式</strong> ”旨在赋予大语言模型与外部工具交互的能力，以实现特定目标。工具是代理可以执行、用于完成操作的代码。工具可以是计算器这样的简单函数，也可以是调用第三方服务的 API，例如查询股票价格或天气预报。在 AI 代理的语境中，工具旨在由代理响应 <strong>模型生成的函数调用</strong>.

## 它适用于哪些使用场景？

AI 代理可以借助工具完成复杂任务、检索信息或做出决策。工具使用设计模式常用于需要与数据库、Web 服务或代码解释器等外部系统动态交互的场景。这种能力适用于多种不同场景，包括：

- **动态信息检索:** 代理可以查询外部 API 或数据库，以获取最新数据 (例如，查询 SQLite 数据库进行数据分析、获取股票价格或天气信息).
- **代码执行与解释:** 代理可以执行代码或脚本来解决数学问题、生成报告或进行模拟。
- **工作流自动化:** 通过集成任务计划程序、电子邮件服务或数据管道等工具，实现重复性或多步骤工作流的自动化。
- **客户支持:** 代理可以与 CRM 系统、票务平台或知识库交互，以解决用户问题。
- **内容生成与编辑:** 代理可以借助语法检查器、文本摘要工具或内容安全评估器等工具，协助完成内容创作任务。

## 实现工具使用设计模式需要哪些/要素和构建模块？

这些构建模块能让 AI 代理执行各种各样的任务。下面来看看实现工具使用设计模式所需的关键要素：

- **函数/工具架构**: 对可用工具的详细定义，包括函数名称、用途、必需参数和预期输出。这些架构能让大语言模型了解有哪些工具可用，以及如何构造有效请求。

- <strong>函数执行逻辑</strong>: 根据用户意图和对话上下文，决定如何以及何时调用工具。这可能包括规划器模块、路由机制或条件流程，以动态决定工具的使用方式。

- <strong>消息处理系统</strong>: 用于管理用户输入、大语言模型响应、工具调用和工具输出之间对话流程的组件。

- <strong>工具集成框架</strong>: 将代理连接到各种工具的基础设施，无论这些工具是简单函数还是复杂的外部服务。

- <strong>错误处理与验证</strong>: 用于处理工具执行失败、验证参数以及管理意外响应的机制。

- <strong>状态管理</strong>: 跟踪对话上下文、先前的工具交互和持久化数据，以确保多轮交互的一致性。

接下来，我们来详细了解/函数/工具调用。
 
### 函数/工具调用

函数调用是让大语言模型 (LLM) 与工具交互的主要方式。你经常会看到“函数”和“工具”这两个词交替使用，因为“函数”（ (可复用代码块) ）就是代理用来完成任务的“工具”。要调用函数代码，大语言模型必须将用户请求与函数描述进行比较。为此，需要将包含所有可用函数描述的架构发送给大语言模型。随后，大语言模型会为任务选择最合适的函数，并返回其名称和参数。然后调用所选函数，并将其响应发送回大语言模型，由大语言模型利用这些信息来响应用户请求。

开发者要为代理实现函数调用，需要具备：

1. 支持函数调用的大语言模型
2. 包含函数描述的架构
3. 每个已描述函数的代码

下面以获取某个城市当前时间为例进行说明：

1. **初始化一个支持函数调用的大语言模型:**

    并非所有模型都支持函数调用，因此务必确认你使用的大语言模型是否支持。     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> 支持函数调用。我们可以先针对 Azure OpenAI 启动 OpenAI 客户端，使用 **Responses API** (稳定版 `/openai/v1/` 端点——无需 `api_version` 版本). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. <strong>创建函数架构</strong>:

    接下来，我们将定义一个 JSON 架构，其中包含函数名称、函数功能描述，以及函数参数的名称和描述。
    然后，我们会将此架构与用户查找旧金山当前时间的请求一起传递给之前创建的客户端。需要注意的是，返回的是 <strong>工具调用</strong> 而 <strong>不是</strong> 问题的最终答案。如前所述，大语言模型会返回它为任务选择的函数名称，以及将传递给该函数的参数。

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **执行任务所需的函数代码:**

    现在，大语言模型已经选定要运行的函数，接下来需要实现并执行完成任务的代码。
    我们可以用 Python 编写获取当前时间的代码。还需要编写代码，从 response_message 中提取名称和参数，以获取最终结果。

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

函数调用是大多数（如果不是全部）代理工具使用设计的核心，但有时从头开始实现会很有挑战性。
正如我们在 [第 2 课](../../../02-explore-agentic-frameworks) 中所学，智能体框架提供了预构建的构建模块，帮助我们实现工具使用。
 
## 使用智能体框架的工具示例

以下是使用不同智能体框架实现工具使用设计模式的一些示例：

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> 是一个用于构建 AI 代理的开源 AI 框架。它允许你将工具定义为带有 `@tool` 装饰器的 Python 函数，从而简化函数调用流程。该框架会处理模型与代码之间的来回通信。它还可以通过 `FoundryChatClient`.

访问 File Search 和 Code Interpreter 等预构建工具。下图展示了使用 Microsoft Agent Framework 进行函数调用的流程：

![函数调用](../../../translated_images/zh-CN/functioncalling-diagram.a84006fc287f6014.webp)

在 Microsoft Agent Framework 中，工具定义为带装饰器的函数。我们可以使用 `get_current_time` 装饰器，将前面介绍的函数 `@tool` 转换为工具。该框架会自动序列化函数及其参数，并创建要发送给大语言模型的架构。

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### 来自 MCP 服务器的工具

工具不一定非得是你自己代码中的函数。支持模型上下文协议的服务器 (MCP，我们在 [第 11 课](../11-agentic-protocols/README.md)) 中介绍过，会连同架构一起发布其工具；框架可以像序列化带装饰器的函数一样加载这些工具。 `MCPStreamableHTTPTool` 通过 HTTP 连接到此类服务器，读取工具架构，并将其与任何本地工具一起提供给模型。

下面的示例使用由 <a href="https://keenable.ai" target="_blank">Keenable</a>托管的 Web 搜索服务器。无需账户或 API 密钥即可免费使用 (请求按 IP 地址进行速率限制)，因此你唯一需要的凭据是模型的凭据。与任何远程工具一样，模型生成的查询会发送到该服务器。

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

该服务器发布了两个工具， `search_web_pages` 和 `fetch_page_content`。当问题需要最新信息时，模型会调用 `search_web_pages`，获取标题、URL 和文本摘要，并根据这些内容生成答案；这与上文 `get_current_time` 示例中的循环相同。
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 是一项托管服务，而不是另一个代理框架。工具在哪里运行很重要：Foundry 会执行 Code Interpreter 这类托管工具，而自定义函数调用则必须由你的应用执行并返回结果。对话可以在多轮交互中保存历史记录；不需要使用经典的 thread/run API。

设想 Contoso 的一位销售分析师。本地函数可以检索经过授权的销售数据。随后，托管工具可以分析这些数据，而无需在分析师的工作站上运行模型生成的代码。

![代理服务实战](../../../translated_images/zh-CN/agent-service-in-action.34fb465c9a84659e.webp)

以下示例使用合成数据单独演示分析步骤。它直接调用项目的 Responses API，不会创建持久化代理。 [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) 需要使用受支持的模型和区域，并且可能产生单独的容器费用。它 <strong>并非</strong> 本课笔记本的必需项。

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## 使用工具使用设计模式构建可信 AI 代理时，需要特别注意什么？

一个常见的担忧是大语言模型动态生成的 SQL 的安全性，尤其是 SQL 注入或删除、篡改数据库等恶意操作的风险。这些担忧确实合理，但可以通过正确配置数据库访问权限来有效缓解。对于大多数数据库，这意味着将数据库配置为只读。对于 PostgreSQL 或 Azure SQL 等数据库服务，应为应用分配只读的 (SELECT) 角色。

在安全环境中运行应用可以进一步增强防护。在企业场景中，通常会从业务系统中提取并转换数据，再存入具有易用架构的只读数据库或数据仓库。这样可以确保数据安全、性能和可访问性得到优化，同时限制应用仅能以只读方式访问数据。

## 示例代码

完成 [Foundry 笔记本设置](../00-course-setup/README.md#verify-your-setup)。Python 笔记本使用本地工具函数；无需远程工具服务器或模型 API 密钥。

- Python： [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET： [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## 对工具使用设计模式还有更多疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加答疑时间，并获得 AI 代理相关问题的解答。

## 其他资源

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概述</a>

## 对该代理进行冒烟测试 (可选)

在你学习如何部署代理后，参见 [第 16 课](../16-deploying-scalable-agents/README.md)，可以对本课的 `TravelToolAgent` (它是否仍会调用工具并作出回答？) 使用 [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)。请参阅 [`tests/README.md`](../tests/README.md) 了解如何运行。

## 上一课

[了解智能体设计模式](../03-agentic-design-patterns/README.md)

## 下一课

[智能体 RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->