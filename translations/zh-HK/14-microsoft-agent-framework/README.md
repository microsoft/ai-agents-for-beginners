# 探索 Microsoft Agent Framework

![Agent Framework](../../../translated_images/zh-HK/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 簡介

本課程會涵蓋：

- 了解 Microsoft Agent Framework：主要功能與價值  
- 探索 Microsoft Agent Framework 的核心概念
- 進階 MAF 模式：工作流程、中介軟件和記憶體

## 學習目標

完成本課程後，你將了解如何：

- 使用 Microsoft Agent Framework 建立可投入正式環境的 AI 代理
- 將 Microsoft Agent Framework 的核心功能應用於你的代理式使用案例
- 使用工作流程、中介軟件和可觀測性等進階模式

## 程式碼範例 

的程式碼範例 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 可在此存放庫的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 檔案中找到。

## 了解 Microsoft Agent Framework

![Framework 簡介](../../../translated_images/zh-HK/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 是 Microsoft 用於建立 AI 代理的統一框架。它具備彈性，可應對正式環境和研究環境中各式各樣的代理式使用案例，包括：

- <strong>循序代理協調</strong> 適用於需要逐步執行工作流程的情況。
- <strong>並行協調</strong> 適用於代理需要同時完成工作的情況。
- <strong>群組聊天協調</strong> 適用於代理可協作完成同一項工作的情況。
- <strong>交接協調</strong> 適用於代理在完成子工作後，將工作交接給其他代理的情況。
- <strong>磁吸式協調</strong> 適用於管理員代理建立和修改工作清單，並協調子代理完成工作的情況。

為了讓 AI 代理能在正式環境中運作，MAF 亦具備以下功能：

- <strong>可觀測性</strong> 透過使用 OpenTelemetry，追蹤 AI 代理的每項操作，包括工具呼叫、協調步驟、推理流程，以及透過 Microsoft Foundry 儀表板進行效能監察。
- <strong>安全性</strong> 將代理原生託管於 Microsoft Foundry，當中包括以角色為基礎的存取權、私人資料處理和內置內容安全等安全控制。
- <strong>持久性</strong> 代理執行緒和工作流程可暫停、恢復，並從錯誤中復原，從而支援執行時間較長的程序。
- <strong>控制</strong> 支援有人參與的工作流程，並可將工作標記為需要人工核准。

Microsoft Agent Framework 亦著重互通性，具體方式包括：

- <strong>不受雲端平台限制</strong> - 代理可在容器、本機環境及多個不同雲端平台上執行。
- <strong>不受服務供應商限制</strong> - 你可使用偏好的 SDK 建立代理，包括 Azure OpenAI 和 OpenAI。
- <strong>整合開放標準</strong> - 代理可使用 Agent-to-Agent 等通訊協定(A2A) 及 Model Context Protocol (MCP) 來探索和使用其他代理及工具。
- <strong>外掛程式和連接器</strong> - 可連接 Microsoft Fabric、SharePoint、Pinecone 和 Qdrant 等資料與記憶體服務。

接下來看看這些功能如何應用於 Microsoft Agent Framework 的一些核心概念。

你可以在本機執行 Microsoft Agent Framework 程式碼、將它部署至 Microsoft Foundry 作為託管代理，或連接至 Foundry 提示代理。使用提示代理表示由 Foundry 執行該代理的協調工作；部署託管代理則表示由你的程式碼負責協調，而 Foundry 負責託管。請參閱 [第 02 課：Microsoft 代理類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 以區分框架選擇與執行階段及託管方式的選擇。

## Microsoft Agent Framework 的核心概念

### 代理

![Agent Framework](../../../translated_images/zh-HK/agent-components.410a06daf87b4fef.webp)

<strong>建立代理</strong>

建立代理時，需定義推理服務 (LLM 供應商)、一組
供 AI 代理遵循的指示，以及指定的 `name`.
安裝課程所需的相依項目，並設定 Microsoft Foundry 專案
請使用 [課程設定指南](../00-course-setup/README.md) 再執行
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

如需獨立 Azure OpenAI 端點的範例，請參閱 [第 2 課 Azure OpenAI 範例](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework 亦包含兩種 OpenAI 用戶端。兩者的分別在於呼叫的
API：

• **`OpenAIChatClient`**: 使用 Responses API，這是較新的 API，本課程會用它來處理代理和工具。

• **`OpenAIChatCompletionClient`**: 使用 Chat Completions API，這是較舊的「傳送訊息，並取得訊息回覆」API，許多現有應用程式仍在使用。

在本課程中，兩種用戶端都會連接至 Microsoft Foundry 中的模型部署。你要傳入
它們 `azure_endpoint` 和 `credential`，使用 `AZURE_OPENAI_ENDPOINT` 及
`AZURE_OPENAI_DEPLOYMENT` 中的值： [課程設定指南](../00-course-setup/README.md):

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

如果你不確定應選哪一個，請選擇 `OpenAIChatClient`。 `model` 值是你的 Foundry 部署的
名稱，因此會遵循
[Foundry 模型淘汰時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
而非 OpenAI 的時間表。

如要使用與 OpenAI 相容的 Chat Completions 端點，請指定其基底 URL 和模型。
這個 [MiniMax](https://platform.minimaxi.com/) 範例亦需要 `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

如需使用 A2A 通訊協定的遠端代理範例，請參閱 [第 11 課 A2A 範例](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

<strong>執行代理</strong>

使用 `agent.run()` 即可取得完整回應。若要在更新到達時接收更新，
請逐一巡覽 `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

每次代理執行亦可設定選項，以自訂參數，例如代理使用的 `max_tokens` 、代理可呼叫的 `tools` ，甚至代理本身使用的 `model` 。

當完成使用者工作需要特定模型或工具時，這項功能就很有用。

<strong>工具</strong>

定義代理時可以定義工具：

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

亦可以在執行代理時定義工具：

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>代理工作階段</strong>

使用 `agent.create_session()` ，並在每次執行時傳入相同的工作階段，以保留
不同回合之間的對話狀態。沒有工作階段的執行不會與之後的執行共用上下文
。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

然後，你可以將工作階段序列化，以便儲存並在日後使用：

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>代理中介軟件</strong>

代理會與工具和 LLM 互動，以完成使用者的工作。在某些情況下，我們可能想在這些互動過程中執行操作或追蹤狀況。代理中介軟件可透過以下方式做到這一點：

<em>函式中介軟件</em>

這種中介軟件可讓我們在代理與函式/工具之間執行操作，而代理之後會呼叫該工具。例如，你可能會想記錄函式呼叫。

在以下程式碼中， `next` 會定義要呼叫下一個中介軟件還是實際函式。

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

這種中介軟件可讓我們在代理與 LLM 請求之間執行操作或記錄狀況。

其中包含重要資訊，例如傳送至 AI 服務的 `messages` 。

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

<strong>代理記憶體</strong>

在 [代理記憶體課程](../13-agent-memory/README.md)中，你已了解記憶體的重要性：
它讓代理記住你告訴過它的內容，讓你不用重複說明。
Microsoft Agent Framework 提供三個記憶體建構區塊，各自
以之前的建構區塊為基礎。你不必一次使用全部三個。先從工作階段開始，
待代理有需要時再加入其他建構區塊。

<em>使用工作階段的短期記憶體</em>

一個 <strong>工作階段</strong> 會保存單次對話的歷史記錄。你可以把它想像成代理在交談時
保留的記事簿。你已在上文的「代理工作階段」一節中了解工作階段：

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

無需額外設定。Agent Framework 會使用內置的
歷史記錄提供者 **（一個載入及儲存訊息的元件）** (來為你)
，名為 `InMemoryHistoryProvider`。這本記事簿只會在程式執行期間保留。

<em>儲存對話以供日後使用</em>

若要在應用程式重新啟動後繼續對話，請儲存工作階段，並在之後重新載入。
`to_dict()` 會將工作階段（包括其歷史記錄）轉換成可作為 JSON 儲存的純資料：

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

代理能回答「里斯本」，是因為還原後的工作階段仍保留較早前的
訊息。實際應用程式通常會在資料庫中為每位使用者儲存一個工作階段，
而不是儲存在本機檔案中。

<em>使用上下文提供者的長期記憶體</em>

有時代理應該在 <em>不同的</em> 對話之間記住某項資料，例如
旅客喜歡的座位。 <strong>上下文提供者</strong> 可以處理這項工作。它是一個小型類別，包含
兩個由 Agent Framework 在每次執行時呼叫的掛鈎：

• **`before_run`**: 在呼叫模型前執行。可用它加入代理應記住的內容，例如「這位旅客喜歡靠窗座位」。

• **`after_run`**: 在模型回覆後執行。可用它找出值得保留的新資料。

以下是一個簡單的提供者範例，用來記住一種偏好：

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

如要使用它，請將提供者傳入 `as_agent()` ，並使用你在本課程 `client` 開始時建立的相同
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

第二次執行會開始新的工作階段，因此看不到第一次對話。
代理仍然會建議靠窗座位，因為 `before_run` 已將儲存的偏好加入
其指示中。工作階段仍會如常運作：除非你提供自己的歷史記錄提供者，否則 Agent Framework 會自動加入其
內置歷史記錄提供者。

這個範例會將所有使用者的偏好儲存在記憶體中，適合用於學習。
在實際應用程式中，你會在資料庫中按使用者儲存偏好。現成的記憶體服務也可以
用相同方式整合。例如，可選的 `agent-framework-mem0` 套件 (（撰寫本文時
仍屬預覽版本）) 提供 `Mem0ContextProvider`，可將記憶體儲存在
[Mem0](../13-agent-memory/README.md#mem0).

<strong>代理可觀測性</strong>

可觀測性對於建立可靠且易於維護的代理式系統十分重要。MAF 整合 OpenTelemetry，提供追蹤和度量指標，以提升可觀測性。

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

MAF 提供預先定義的工作流程步驟來完成工作，並可將 AI 代理納入這些步驟作為元件。

工作流程由不同元件組成，讓流程控制更完善。工作流程亦支援 <strong>多代理協調</strong> 和 <strong>檢查點</strong> ，以儲存工作流程狀態。

工作流程的核心元件包括：

<strong>執行器</strong>

執行器會接收輸入訊息、執行指定工作，然後產生輸出訊息。這會推動工作流程繼續進行，以完成整體工作。執行器可以是 AI 代理或自訂邏輯。

<strong>邊</strong>

邊用來定義工作流程中的訊息流向，包括：

<em>直接邊</em> - 執行器之間簡單的一對一連接：

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

<em>條件式邊</em> - 在符合特定條件後啟動。例如，酒店客房無法預訂時，執行器可以建議其他選項。

*Switch-case 邊* - 根據已定義的條件，將訊息路由至不同的執行器。例如，若旅客享有優先服務，其工作便會交由另一個工作流程處理。

<em>分流邊</em> - 將一則訊息傳送至多個目標。

<em>匯流邊</em> - 收集來自不同執行器的多則訊息，並傳送至單一目標。

<strong>事件</strong>

檢查 `event.type` 每個 `WorkflowEvent` 以了解發生了甚麼事：

- `started` - 工作流程開始執行
- `output` - 工作流程產生輸出 `event.data`
- `failed` - 工作流程因錯誤而終止
- `executor_invoked` - 執行器開始處理
- `executor_completed` - 執行器完成處理
- `request_info` - 執行器要求輸入。使用 `event.request_id` 傳送答案。

## 進階 MAF 模式

以上各節涵蓋了 Microsoft Agent Framework 的核心概念。建立更複雜的代理時，可考慮以下進階模式：

- <strong>中介軟件組合</strong>: 串連多個中介軟件處理常式 (（記錄、驗證、速率限制）) 透過函式中介軟件和聊天中介軟件，細緻控制代理行為。
- <strong>工作流程檢查點</strong>: 使用工作流程事件和序列化，儲存並恢復長時間執行的代理程序。
- <strong>動態工具選擇</strong>: 結合對工具描述的 RAG 與 MAF 的工具註冊功能，按查詢只提供相關工具。
- <strong>多代理交接</strong>: 使用工作流程邊和條件式路由，協調專用代理之間的交接。

## 在 Microsoft Foundry 上託管 / LangChain / LangGraph 代理

Microsoft Agent Framework <strong>可與不同框架互通</strong> — 你並不局限於使用 MAF 編寫的代理程式。如果你已經有使用 **LangChain** 或 **LangGraph** 建置的代理程式，可以將它作為 <strong>Microsoft Foundry 託管代理程式</strong>執行，讓 Foundry 為你管理執行階段、工作階段、擴展、身分識別和通訊協定端點，同時讓你的代理程式邏輯繼續留在 LangGraph 中。

這是透過 `langchain_azure_ai.agents.hosting` 套件實現的，它會透過 Foundry 託管代理程式使用的相同通訊協定，公開已編譯的 LangGraph 圖。

**1. 安裝託管擴充套件：**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` 擴充套件會安裝 Foundry 通訊協定程式庫：`azure-ai-agentserver-responses`（與 OpenAI 相容的 `/responses` 端點）和 `azure-ai-agentserver-invocations`（通用的 `/invocations` 端點）。

**2. 選擇託管通訊協定：**

| 通訊協定 | 主機類別 | 端點 | 適用情況 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | 你需要與 OpenAI 相容的聊天、串流、回應歷史記錄和對話串連 — 對話式代理程式的建議預設選項。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 你需要自訂 JSON 結構、類似 webhook 的端點，或非對話式處理。 |

由於 **Responses API 是 Foundry 中代理程式開發的主要 API**，大部分代理程式都應從 `ResponsesHostServer` 開始。

**3. 設定環境變數**（先設定 `az login`，讓 `DefaultAzureCredential` 可以進行驗證）：

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

代理程式日後在 Foundry 中以託管代理程式執行時，平台會自動注入 `FOUNDRY_PROJECT_ENDPOINT`。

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

- <strong>對話</strong>：用戶端傳入 `previous_response_id` 或 `conversation` ID，即可繼續對話。如果你的圖使用 LangGraph 檢查點儲存器編譯，Foundry 會將對話狀態關聯至檢查點（在正式環境中請使用持久性檢查點儲存器；`MemorySaver` 適合本機測試）。
- <strong>人在迴圈中</strong>：如果你的圖使用 LangGraph `interrupt()`，`ResponsesHostServer` 會將待處理的中斷顯示為 Responses `function_call` / `mcp_approval_request` 項目，而用戶端則會透過相符的 `function_call_output` / `mcp_approval_response` 繼續執行。
- **部署至 Foundry**：這個本機 `ResponsesHostServer` 範例本身並不是 Foundry 部署範本。如要實際部署，請按照目前的[託管代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)，選擇 LangChain/LangGraph 路徑，並使用維護中的 [Foundry 託管代理程式範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。部署需要 <strong>Foundry 專案管理員</strong>角色及其他專案先決條件；佈建資源前，請先檢視範本。

這個範例的可執行本機版本位於 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。如需完整的 LangGraph 託管操作指南，包括 Invocations 通訊協定、自訂要求結構和疑難排解，請參閱[將 LangGraph 代理程式託管為 Foundry 託管代理程式](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)。

## 程式碼範例 

Microsoft Agent Framework 的程式碼範例可在此儲存庫的 `xx-python-agent-framework` 和 `xx-dotnet-agent-framework` 檔案中找到。

## 對 Microsoft Agent Framework 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並獲得 AI 代理程式問題的解答。
## 上一課

[AI 代理程式的記憶體](../13-agent-memory/README.md)

## 下一課

[建置電腦使用代理程式 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->