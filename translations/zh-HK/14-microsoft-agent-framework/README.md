# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-HK/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 簡介

本課程將涵蓋：

- 了解 Microsoft Agent Framework：主要功能和價值  
- 探索 Microsoft Agent Framework 的核心概念
- 進階 MAF 模式：工作流程、中介軟件和記憶體

## 學習目標

完成本課程後，你將了解如何：

- 使用 Microsoft Agent Framework 建置可供正式環境使用的 AI 代理程式
- 將 Microsoft Agent Framework 的核心功能套用至你的代理程式使用案例
- 使用包括工作流程、中介軟件和可觀察性在內的進階模式

## 程式碼範例 

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 的程式碼範例可在此存放庫的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 檔案中找到。

## 了解 Microsoft Agent Framework

![Framework Intro](../../../translated_images/zh-HK/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是 Microsoft 用於建置 AI 代理程式的統一架構。它提供靈活性，可應對正式環境和研究環境中各種各樣的代理程式使用案例，包括：

- 在需要逐步工作流程的情境中，進行<strong>循序代理程式協調</strong>。
- 在代理程式需要同時完成工作的情境中，進行<strong>並行協調</strong>。
- 在代理程式可共同合作完成一項工作的情境中，進行<strong>群組聊天協調</strong>。
- 在子工作完成後，代理程式會將工作交接給其他代理程式的情境中，進行<strong>交接協調</strong>。
- 在管理員代理程式建立和修改工作清單，並協調子代理程式完成工作的情境中，進行<strong>磁吸式協調</strong>。

為了在正式環境中提供 AI 代理程式，MAF 亦包含以下功能：

- <strong>可觀察性</strong>：透過使用 OpenTelemetry，追蹤 AI 代理程式的每項操作，包括工具呼叫、協調步驟、推理流程，以及透過 Microsoft Foundry 儀表板進行效能監控。
- <strong>安全性</strong>：將代理程式原生裝載於 Microsoft Foundry，並提供角色型存取權限、私人資料處理和內建內容安全等安全控制項。
- <strong>持久性</strong>：代理程式執行緒和工作流程可以暫停、繼續，並從錯誤中復原，從而支援較長時間執行的程序。
- <strong>控制</strong>：支援人在迴圈中的工作流程，並可將工作標記為需要人工核准。

Microsoft Agent Framework 亦致力於實現互通性，方法包括：

- <strong>不受雲端限制</strong> - 代理程式可在容器、本機部署環境，以及多個不同的雲端中執行。
- <strong>不受提供者限制</strong> - 代理程式可透過你偏好的 SDK 建立，包括 Azure OpenAI 和 OpenAI
- <strong>整合開放標準</strong> - 代理程式可使用 Agent-to-Agent(A2A) 和 Model Context Protocol (MCP) 等通訊協定，探索和使用其他代理程式及工具。
- <strong>外掛程式和連接器</strong> - 可連接至 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant 等資料和記憶體服務。

讓我們看看這些功能如何套用於 Microsoft Agent Framework 的一些核心概念。

你可以在本機執行 Microsoft Agent Framework 程式碼、將其部署至 Microsoft Foundry 作為裝載式代理程式，或將其連接至 Foundry 提示代理程式。使用提示代理程式表示 Foundry 會執行該代理程式的協調；部署裝載式代理程式則表示你的程式碼負責協調，而 Foundry 負責管理裝載。請參閱[第 02 課：Microsoft 代理程式類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)，以區分架構選擇與執行階段及裝載選擇。

## Microsoft Agent Framework 的核心概念

### 代理程式

![Agent Framework](../../../translated_images/zh-HK/agent-components.410a06daf87b4fef.webp)

<strong>建立代理程式</strong>

建立代理程式時，需定義推論服務（LLM 提供者）、
AI 代理程式要遵循的一組指示，以及指定的 `name`。
執行這些範例前，請先安裝課程相依項目，並使用
[課程設定指南](../00-course-setup/README.md)設定 Microsoft Foundry 專案。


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

如需獨立 Azure OpenAI 端點，請參閱[第 2 課 Azure OpenAI 範例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)。
如果你亦使用 OpenAI，請在環境中設定 `OPENAI_API_KEY`。`OpenAIChatClient`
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

如要使用與 OpenAI 相容的 Chat Completions 端點，請指定其基底 URL 和模型。
此 [MiniMax](https://platform.minimaxi.com/) 範例亦需要 `MINIMAX_API_KEY`。

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

如需使用 A2A 通訊協定的遠端代理程式，請參閱[第 11 課 A2A 範例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)。

<strong>執行代理程式</strong>

使用 `agent.run()` 取得完整回應。如要在更新到達時接收，
請逐一迭代 `agent.run(..., stream=True)`。

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

每次代理程式執行亦可設定選項，以自訂參數，例如代理程式使用的 `max_tokens`、代理程式可以呼叫的 `tools`，甚至代理程式本身使用的 `model`。

當完成使用者的工作需要特定模型或工具時，這項功能便非常有用。

<strong>工具</strong>

定義代理程式時可以定義工具：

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

亦可以在執行代理程式時定義工具：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>代理程式工作階段</strong>

使用 `agent.create_session()`，並在每次執行時傳入相同的工作階段，以便在不同回合之間
保留對話狀態。不使用工作階段的執行不會與之後的執行共用
上下文。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

之後，你可以序列化工作階段，以便儲存並在日後使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>代理程式中介軟件</strong>

代理程式會與工具和 LLM 互動，以完成使用者的工作。在某些情境中，我們希望在這些互動過程中執行或追蹤操作。代理程式中介軟件讓我們能夠透過以下方式做到這一點：

<em>函式中介軟件</em>

此中介軟件讓我們可以在代理程式與其將呼叫的函式／工具之間執行操作。例如，你可能會想記錄函式呼叫。

在以下程式碼中，`next` 用來定義應呼叫下一個中介軟件，還是實際的函式。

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

<em>聊天中介軟件</em>

此中介軟件讓我們可以在代理程式與 LLM 要求之間執行或記錄操作。

其中包含重要資訊，例如傳送至 AI 服務的 `messages`。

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

<strong>代理程式記憶體</strong>

如 `Agentic Memory` 課程所述，記憶體是讓代理程式能在不同上下文中運作的重要元素。MAF 提供多種不同類型的記憶體：

<em>記憶體內儲存</em>

這是在應用程式執行期間儲存在工作階段中的記憶體。

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

<em>持續性訊息</em>

此記憶體用於儲存不同工作階段之間的對話記錄。使用 `chat_message_store_factory` 定義：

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

<em>動態記憶體</em>

在執行代理程式前，會將此記憶體加入上下文。這些記憶體可以儲存在 mem0 等外部服務中：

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

<strong>代理程式可觀察性</strong>

可觀察性對於建置可靠且易於維護的代理程式系統十分重要。MAF 整合 OpenTelemetry，提供追蹤和計量資料，以提升可觀察性。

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

MAF 提供預先定義的工作流程，包含完成工作所需的步驟，並在這些步驟中加入 AI 代理程式作為元件。

工作流程由不同元件組成，讓控制流程更靈活。工作流程亦支援<strong>多代理程式協調</strong>和<strong>檢查點</strong>，以儲存工作流程狀態。

工作流程的核心元件包括：

<strong>執行器</strong>

執行器接收輸入訊息、執行指定工作，然後產生輸出訊息。這會推進工作流程，逐步完成更大的工作。執行器可以是 AI 代理程式或自訂邏輯。

<strong>邊</strong>

邊用於定義工作流程中的訊息流程。邊可以是：

<em>直接邊</em> - 執行器之間簡單的一對一連接：

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

<em>條件邊</em> - 符合特定條件後啟動。例如，酒店客房無法預訂時，執行器可以建議其他選項。

*Switch-case 邊* - 根據已定義的條件，將訊息路由至不同的執行器。例如，如果旅遊客戶享有優先服務，其工作便會透過另一個工作流程處理。

<em>分流邊</em> - 將一則訊息傳送至多個目標。

<em>匯流邊</em> - 從不同執行器收集多則訊息，並傳送至單一目標。

<strong>事件</strong>

為了提升工作流程的可觀察性，MAF 提供內建的執行事件，包括：

- `WorkflowStartedEvent`  - 工作流程執行開始
- `WorkflowOutputEvent` - 工作流程產生輸出
- `WorkflowErrorEvent` - 工作流程遇到錯誤
- `ExecutorInvokeEvent`  - 執行器開始處理
- `ExecutorCompleteEvent`  -  執行器完成處理
- `RequestInfoEvent` - 發出要求

## 進階 MAF 模式

以上章節涵蓋 Microsoft Agent Framework 的核心概念。建置更複雜的代理程式時，可以考慮以下進階模式：

- <strong>中介軟件組合</strong>：使用函式和聊天中介軟件串連多個中介軟件處理常式（記錄、驗證、速率限制），以精細控制代理程式行為。
- <strong>工作流程檢查點</strong>：使用工作流程事件和序列化，儲存並繼續執行長時間運作的代理程式程序。
- <strong>動態工具選擇</strong>：結合對工具描述的 RAG 和 MAF 的工具註冊功能，按查詢只提供相關工具。
- <strong>多代理程式交接</strong>：使用工作流程邊和條件路由，協調專用代理程式之間的交接。

## 在 Microsoft Foundry 上裝載 LangChain / LangGraph 代理程式

Microsoft Agent Framework <strong>支援不同架構互通</strong> — 你不只限於使用 MAF 編寫的代理程式。如果你已使用 **LangChain** 或 **LangGraph** 建置代理程式，便可以將其作為 <strong>Microsoft Foundry 裝載式代理程式</strong>執行，讓 Foundry 為你管理執行階段、工作階段、擴充、身分識別和通訊協定端點，同時讓你的代理程式邏輯保留在 LangGraph 中。

這是透過 `langchain_azure_ai.agents.hosting` 套件完成，此套件可使用 Foundry 裝載式代理程式所用的相同通訊協定，公開已編譯的 LangGraph 圖形。

**1. 安裝裝載額外套件：**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` 額外套件會安裝 Foundry 通訊協定程式庫：`azure-ai-agentserver-responses`（與 OpenAI 相容的 `/responses` 端點）和 `azure-ai-agentserver-invocations`（通用的 `/invocations` 端點）。

**2. 選擇裝載通訊協定：**

| 通訊協定 | 主機類別 | 端點 | 適用情況 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 你需要與 OpenAI 相容的聊天、串流、回應記錄和對話串連功能 — 建議作為對話式代理程式的預設選項。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 你需要自訂 JSON 格式、Webhook 類型的端點，或非對話式處理。 |

由於 **Responses API 是 Foundry 中代理程式開發的主要 API**，大部分代理程式都應從 `ResponsesHostServer` 開始。

**3. 設定環境變數**（先設定 `az login`，以便 `DefaultAzureCredential` 進行驗證）：

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

之後，當代理程式以裝載式代理程式的形式在 Foundry 中執行時，平台會自動注入 `FOUNDRY_PROJECT_ENDPOINT`。

**4. 透過 Responses 通訊協定公開 LangGraph 代理程式：**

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

- <strong>對話</strong>：用戶端傳入 `previous_response_id` 或 `conversation` ID，以繼續對話。如果你的圖形使用 LangGraph 檢查點程式編譯，Foundry 會將對話狀態連結至檢查點（正式環境請使用持久性檢查點程式；`MemorySaver` 適用於本機測試）。
- <strong>人在迴圈中</strong>：如果你的圖形使用 LangGraph `interrupt()`，`ResponsesHostServer` 會將擱置中的中斷顯示為 Responses `function_call` / `mcp_approval_request` 項目，而用戶端則使用相符的 `function_call_output` / `mcp_approval_response` 繼續執行。
- **部署至 Foundry**：此本機 `ResponsesHostServer` 範例本身並非 Foundry 部署範本。如要實際部署，請按照最新的[裝載式代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)，選擇其 LangChain/LangGraph 路徑，並使用受維護的 [Foundry 裝載式代理程式範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。部署需要 **Foundry Project Manager** 角色以及其他專案先決條件；佈建資源前請先檢視範本。

此範例的可執行本機版本位於 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。如需完整的 LangGraph 託管教學，包括 Invocations 通訊協定、自訂要求結構描述及疑難排解，請參閱[將 LangGraph 代理程式託管為 Foundry 託管代理程式](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)。

## 程式碼範例 

Microsoft Agent Framework 的程式碼範例可在此存放庫的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 檔案中找到。

## 對 Microsoft Agent Framework 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加答疑時段，並獲得 AI 代理程式相關問題的解答。
## 上一課

[AI 代理程式的記憶](../13-agent-memory/README.md)

## 下一課

[建構電腦使用代理程式 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->