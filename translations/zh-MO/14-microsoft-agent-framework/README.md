# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-MO/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 簡介

本課程將涵蓋：

- 了解 Microsoft Agent Framework：主要功能與價值  
- 探索 Microsoft Agent Framework 的核心概念
- 進階 MAF 模式：工作流程、中介軟件與記憶

## 學習目標

完成本課程後，你將懂得如何：

- 使用 Microsoft Agent Framework 建立可投入生產環境的 AI Agent
- 將 Microsoft Agent Framework 的核心功能應用於你的 Agentic 使用案例
- 使用工作流程、中介軟件和可觀察性等進階模式

## 程式碼範例 

程式碼範例 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 可在此存放庫的 `xx-python-agent-framework` 及 `xx-dotnet-agent-framework` 檔案中找到。

## 了解 Microsoft Agent Framework

![Framework 簡介](../../../translated_images/zh-MO/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是 Microsoft 用於建立 AI Agent 的統一框架。它提供靈活性，能應對生產環境和研究環境中的各種 Agent 使用案例，包括：

- **循序 Agent 協調** 適用於需要逐步執行工作流程的情境。
- <strong>並行協調</strong> 適用於 Agent 需要同時完成工作的情境。
- <strong>群組聊天協調</strong> 適用於 Agent 可以共同協作完成一項工作的情境。
- <strong>交接協調</strong> 適用於 Agent 在完成子任務後將任務交予其他 Agent 的情境。
- <strong>磁吸式協調</strong> 適用於管理 Agent 建立及修改任務清單，並協調子 Agent 完成任務的情境。

為了在生產環境中交付 AI Agent，MAF 亦提供以下功能：

- <strong>可觀察性</strong> 透過 OpenTelemetry 監察 AI Agent 的每項操作，包括工具呼叫、協調步驟、推理流程，以及透過 Microsoft Foundry 儀表板進行效能監察。
- <strong>安全性</strong> 透過在 Microsoft Foundry 原生託管 Agent，享有角色型存取、私人資料處理和內置內容安全等安全控制。
- <strong>持久性</strong> Agent 執行緒和工作流程可以暫停、恢復，以及從錯誤中復原，從而支援較長時間執行的流程。
- <strong>控制</strong> 支援人為介入工作流程，並可將任務標記為需要人工核准。

Microsoft Agent Framework 亦著重互通性，方式包括：

- <strong>不受雲端平台限制</strong> - Agent 可在容器、本地環境及多個不同雲端平台上執行。
- <strong>不受服務提供者限制</strong> - 可透過你偏好的 SDK 建立 Agent，包括 Azure OpenAI 和 OpenAI
- <strong>整合開放標準</strong> - Agent 可使用 Agent-to-Agent 等協定(A2A) 和 Model Context Protocol (MCP) 以探索和使用其他 Agent 及工具。
- <strong>外掛程式和連接器</strong> - 可連接至 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant 等資料及記憶服務。

讓我們看看這些功能如何應用於 Microsoft Agent Framework 的一些核心概念。

你可以在本機執行 Microsoft Agent Framework 程式碼、將其部署至 Microsoft Foundry 作為託管 Agent，或連接至 Foundry 提示 Agent。使用提示 Agent 表示由 Foundry 執行該 Agent 的協調工作；部署託管 Agent 則表示由你的程式碼負責協調，而 Foundry 負責託管。請參閱 [第 02 課的 Microsoft Agent 類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 以區分框架選擇與執行階段及託管選擇。

## Microsoft Agent Framework 的核心概念

### Agent

![Agent Framework](../../../translated_images/zh-MO/agent-components.410a06daf87b4fef.webp)

**建立 Agent**

建立 Agent 時，需定義推理服務 (LLM 提供者)、一組供 AI Agent 遵循的
指示，以及指定的 `name`.
安裝課程相依項目並設定 Microsoft Foundry 專案
使用 [課程設定指南](../00-course-setup/README.md) 再執行
這些範例。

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

如需獨立的 Azure OpenAI 端點，請參閱 [第 2 課 Azure OpenAI 範例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework 亦包含兩個 OpenAI 用戶端。兩者的分別在於它們呼叫的
API：

• **`OpenAIChatClient`**: 使用 Responses API，這是較新的 API，本課程用於 Agent 和工具。

• **`OpenAIChatCompletionClient`**: 使用 Chat Completions API，這是較舊的「傳送訊息、取得回覆」API，許多現有應用程式仍在使用。

在本課程中，兩個用戶端都會連接至 Microsoft Foundry 中的模型部署。你需要傳入
它們 `azure_endpoint` 和 `credential`，並使用 `AZURE_OPENAI_ENDPOINT` 及
`AZURE_OPENAI_DEPLOYMENT` 課程設定指南中的 [課程設定指南](../00-course-setup/README.md):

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

如果不確定應選哪一個，請選擇 `OpenAIChatClient`。 `model` 值是你的 Foundry 部署
名稱，因此會依照
[Foundry 模型淘汰時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
而非 OpenAI 的時間表。

如要使用相容 OpenAI 的 Chat Completions 端點，請指定其基底 URL 和模型。
此 [MiniMax](https://platform.minimaxi.com/) 範例亦需要 `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

如需使用 A2A 協定的遠端 Agent，請參閱 [第 11 課 A2A 範例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**執行 Agent**

使用 `agent.run()` 以取得完整回應。若要在更新到達時接收更新，
逐一迭代 `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

每次 Agent 執行亦可設定選項，自訂參數，例如 `max_tokens` Agent 使用的 `tools` 該 Agent 可呼叫的 `model` 以及 Agent 本身使用的

當完成使用者的任務需要指定模型或工具時，這項功能便十分實用。

<strong>工具</strong>

可在定義 Agent 時定義工具：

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

亦可在執行 Agent 時定義工具：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent 工作階段**

使用 `agent.create_session()` 並將同一工作階段傳入每次執行，以保留
各輪對話之間的對話狀態。沒有工作階段的執行不會與之後的執行共用上下文
。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

然後，你可以序列化工作階段，以便儲存並日後使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent 中介軟件**

Agent 會與工具及 LLM 互動，以完成使用者的任務。在某些情況下，我們希望在這些互動過程中執行操作或進行追蹤。Agent 中介軟件讓我們能夠透過以下方式做到這一點：

<em>函式中介軟件</em>

此中介軟件可讓我們在 Agent 與其將呼叫的函式/工具之間執行操作。例如，你可能會想記錄函式呼叫。

在以下程式碼中 `next` 會決定應呼叫下一個中介軟件，還是直接呼叫函式。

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

<em>聊天中介軟件</em>

此中介軟件可讓我們在 Agent 與 LLM 之間的請求過程中執行操作或記錄資料。

其中包含重要資訊，例如 `messages` 傳送至 AI 服務的資料。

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

**Agent 記憶**

在 [Agent 記憶課程](../13-agent-memory/README.md)中，你已了解記憶的重要性：
它讓 Agent 記住你告訴過它的內容，讓你毋須重複說明。
Microsoft Agent Framework 提供三個記憶構建組件，每一個都
以之前的組件為基礎。你毋須一次用齊三個。先從工作階段開始，
待 Agent 需要時再加入其他組件。

<em>使用工作階段的短期記憶</em>

一個 <strong>工作階段</strong> 會保存一段對話的歷史記錄。你可以把它想像成 Agent 在交談期間
使用的記事簿。你已在上文的「Agent 工作階段」一節中認識工作階段：

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

毋須額外設定。Agent Framework 會將訊息保存在工作階段中，
並使用內置的 <strong>歷史記錄提供者</strong> (這是一個載入及儲存訊息的元件)
，名為 `InMemoryHistoryProvider`。這本記事簿只會在程式執行期間保留。

<em>儲存對話以供日後使用</em>

若要在應用程式重新啟動後繼續對話，請儲存工作階段，並在之後重新載入。
`to_dict()` 會將工作階段及其歷史記錄轉換成可儲存為 JSON 的純資料：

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

Agent 能回答「里斯本」，因為還原後的工作階段仍保留先前的
訊息。實際應用程式通常會在資料庫中為每位使用者儲存一個工作階段，
而不是儲存在本機檔案中。

<em>使用上下文提供者的長期記憶</em>

有時 Agent 應該能在 <em>不同的</em> 對話之間記住某項資料，例如
旅客最喜歡的座位。這時可使用 <strong>上下文提供者</strong> 。它是一個小型類別，包含
兩個由 Agent Framework 在每次執行時呼叫的掛鉤：

• **`before_run`**: 在呼叫模型前執行。可用來加入 Agent 應記住的內容，例如「這位旅客偏好靠窗座位」。

• **`after_run`**: 在模型回覆後執行。可用來找出值得保存的新資料。

以下是一個可記住一類偏好的簡單提供者：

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

如要使用它，請將提供者傳入 `as_agent()` ，並使用你在本課程 `client` 開首建立的同一個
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

第二次執行會開始一個新的工作階段，因此無法看到第一次對話。
但 Agent 仍會建議靠窗座位，因為 `before_run` 已將已儲存的偏好加入
其指示中。工作階段亦會如常運作：除非你提供自訂提供者，否則 Agent Framework 會自動加入
其內置的歷史記錄提供者。

此範例會在記憶體中保存所有使用者的偏好，適合用於學習。
在實際應用程式中，你會按使用者將偏好儲存在資料庫中。現成的記憶服務也能以
相同方式接入。例如，可選用的 `agent-framework-mem0` 套件 (在撰寫本文時屬於預發行版本
（撰寫本文時）) 提供 `Mem0ContextProvider`，會將記憶儲存在
[Mem0](../13-agent-memory/README.md#mem0).

**Agent 可觀察性**

可觀察性對於建立可靠且易於維護的 Agent 系統非常重要。MAF 整合 OpenTelemetry，提供追蹤記錄和指標，以提升可觀察性。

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

### 工作流程

MAF 提供預先定義的工作流程，當中包含完成任務所需的步驟，並將 AI Agent 作為這些步驟中的組件。

工作流程由不同組件組成，從而更有效地控制流程。工作流程亦支援 **多 Agent 協調** 以及 <strong>檢查點</strong> 以儲存工作流程狀態。

工作流程的核心組件包括：

<strong>執行器</strong>

執行器接收輸入訊息、執行指定任務，然後產生輸出訊息。這會推進工作流程，逐步完成整體任務。執行器可以是 AI Agent，也可以是自訂邏輯。

<strong>邊</strong>

邊用於定義工作流程中的訊息流程，可以是：

<em>直接邊</em> - 執行器之間簡單的一對一連接：

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

<em>條件邊</em> - 在符合特定條件後啟用。例如，酒店客房無法預訂時，執行器可以建議其他選項。

*Switch-case 邊* - 根據已定義的條件將訊息路由至不同的執行器。例如，若旅遊客戶享有優先服務，其任務將透過另一個工作流程處理。

<em>扇出邊</em> - 將一則訊息傳送至多個目標。

<em>扇入邊</em> - 收集來自不同執行器的多則訊息，並傳送至一個目標。

<strong>事件</strong>

檢查 `event.type` 每個 `WorkflowEvent` 以查看發生了甚麼事：

- `started` - 工作流程開始執行
- `output` - 工作流程在 `event.data`
- `failed` 中產生錯誤並終止
- `executor_invoked` - 執行器開始處理
- `executor_completed` - 執行器完成處理
- `request_info` - 執行器要求輸入。使用 `event.request_id` 傳送答案。

## 進階 MAF 模式

以上各節涵蓋了 Microsoft Agent Framework 的核心概念。建立更複雜的 Agent 時，以下是一些值得考慮的進階模式：

- <strong>中介軟件組合</strong>: 串連多個中介軟件處理常式 (記錄、驗證、速率限制) 使用函式和聊天中介軟件，精細控制 Agent 行為。
- <strong>工作流程檢查點</strong>: 使用工作流程事件和序列化，儲存並恢復長時間執行的 Agent 流程。
- <strong>動態工具選擇</strong>: 結合工具描述的 RAG 與 MAF 的工具註冊功能，按每個查詢只提供相關工具。
- **多 Agent 交接**: 使用工作流程邊和條件式路由，在專門 Agent 之間協調交接。

## 在 Microsoft Foundry 上託管 / LangChain / LangGraph Agent

Microsoft Agent Framework 具備<strong>框架互通性</strong> — 你不限於使用 MAF 編寫的代理程式。如果你已有使用 **LangChain** 或 **LangGraph** 建置的代理程式，可以將其作為 <strong>Microsoft Foundry 託管代理程式</strong>執行，讓 Foundry 為你管理執行階段、工作階段、擴展、身分識別和協定端點，同時你的代理程式邏輯仍保留在 LangGraph 中。

這是透過 `langchain_azure_ai.agents.hosting` 套件完成的，此套件會透過 Foundry 託管代理程式使用的相同協定，公開已編譯的 LangGraph 圖。

**1. 安裝託管擴充功能：**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` 擴充功能會安裝 Foundry 協定程式庫：`azure-ai-agentserver-responses`（相容於 OpenAI 的 `/responses` 端點）和 `azure-ai-agentserver-invocations`（通用的 `/invocations` 端點）。

**2. 選擇託管協定：**

| 協定 | 託管類別 | 端點 | 適用情況 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 你需要相容於 OpenAI 的聊天、串流、回應歷程記錄和對話串接 — 建議作為對話式代理程式的預設選項。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 你需要自訂 JSON 結構、類似 webhook 的端點，或非對話式處理。 |

由於 **Responses API 是 Foundry 中代理程式開發的主要 API**，大部分代理程式都應從 `ResponsesHostServer` 開始。

**3. 設定環境變數**（先設定 `az login`，以便 `DefaultAzureCredential` 進行驗證）：

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

代理程式之後以託管代理程式形式在 Foundry 中執行時，平台會自動注入 `FOUNDRY_PROJECT_ENDPOINT`。

**4. 透過 Responses 協定公開 LangGraph 代理程式：**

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

使用 `python main.py` 在本機執行，然後向 `http://localhost:8088/responses` 傳送 Responses 要求。

**主要行為：**

- <strong>對話</strong>：用戶端傳遞 `previous_response_id` 或 `conversation` ID，即可繼續對話。如果你的圖使用 LangGraph checkpointer 編譯，Foundry 會將對話狀態與檢查點關聯（在正式環境中使用持久性 checkpointer；`MemorySaver` 適合本機測試）。
- <strong>人在迴圈中</strong>：如果你的圖使用 LangGraph `interrupt()`，`ResponsesHostServer` 會將待處理的中斷呈現為 Responses `function_call` / `mcp_approval_request` 項目，而用戶端可使用相符的 `function_call_output` / `mcp_approval_response` 繼續執行。
- **部署至 Foundry**：這個本機 `ResponsesHostServer` 範例本身並不是 Foundry 部署範本。若要實際部署，請遵循目前的[託管代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)，選擇其 LangChain/LangGraph 路徑，並使用維護中的 [Foundry 託管代理程式範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。部署需要 **Foundry Project Manager** 角色及其他專案先決條件；佈建資源前請先檢視範本。

此範例可執行的本機版本位於 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。如需完整的 LangGraph 託管操作指南，包括 Invocations 協定、自訂要求結構描述和疑難排解，請參閱[將 LangGraph 代理程式託管為 Foundry 託管代理程式](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)。

## 程式碼範例 

Microsoft Agent Framework 的程式碼範例可在此存放庫的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 檔案中找到。

## 對 Microsoft Agent Framework 還有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並解答你有關 AI 代理程式的疑問。
## 上一課

[AI 代理程式的記憶體](../13-agent-memory/README.md)

## 下一課

[建置電腦使用代理程式 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->