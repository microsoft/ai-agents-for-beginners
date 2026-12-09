[![如何設計優良的 AI 代理程式](../../../translated_images/zh-TW/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(點選上方圖片即可觀看本課程影片)_

# 工具使用設計模式

工具很有意思，因為它們能讓 AI 代理程式具備更廣泛的能力。代理程式原本能執行的動作有限，但加入工具後，就能執行各式各樣的動作。本章將介紹工具使用設計模式，說明 AI 代理程式如何使用特定工具來達成目標。

## 簡介

本課程將探討以下問題：

- 什麼是工具使用設計模式？
- 此模式適用於哪些使用情境？
- 實作此設計模式需要哪些/元素與建構區塊？
- 使用工具使用設計模式打造可信任的 AI 代理程式時，有哪些特別需要考量的事項？

## 學習目標

完成本課程後，您將能夠：

- 定義工具使用設計模式及其用途。
- 找出適用工具使用設計模式的使用情境。
- 了解實作此設計模式所需的關鍵元素。
- 了解使用此設計模式的 AI 代理程式在確保可信任性方面的考量。

## 什麼是工具使用設計模式？

「 <strong>工具使用設計模式</strong> 著重於賦予 LLM 與外部工具互動的能力，以達成特定目標。工具是代理程式可執行以採取行動的程式碼。工具可以是簡單的函式，例如計算機；也可以是呼叫第三方服務的 API，例如查詢股價或天氣預報。在 AI 代理程式的情境中，工具的設計目的是讓代理程式在收到 <strong>模型產生的函式呼叫</strong>.

## 此模式適用於哪些使用情境？

AI 代理程式可以運用工具完成複雜任務、擷取資訊或做出決策。工具使用設計模式常用於需要與外部系統動態互動的情境，例如資料庫、Web 服務或程式碼直譯器。這項能力適用於多種不同的使用情境，包括：

- **動態擷取資訊:** 代理程式可以查詢外部 API 或資料庫，以取得最新資料 (例如，查詢 SQLite 資料庫以進行資料分析、取得股價或天氣資訊).
- **程式碼執行與解讀:** 代理程式可以執行程式碼或指令碼，以解決數學問題、產生報告或進行模擬。
- **工作流程自動化:** 透過整合工作排程器、電子郵件服務或資料管線等工具，自動化重複性或多步驟的工作流程。
- **客戶支援:** 代理程式可以與 CRM 系統、票務平台或知識庫互動，以解決使用者的問題。
- **內容產生與編輯:** 代理程式可以運用文法檢查器、文字摘要工具或內容安全評估工具等，協助完成內容創作工作。

## 實作工具使用設計模式所需的元素/／建構區塊有哪些？

這些建構區塊讓 AI 代理程式能執行各式各樣的工作。接下來看看實作工具使用設計模式所需的關鍵元素：

- **函式/工具結構描述**: 可用工具的詳細定義，包括函式名稱、用途、必要參數及預期輸出。這些結構描述可讓 LLM 了解有哪些工具可用，以及如何建構有效的要求。

- <strong>函式執行邏輯</strong>: 根據使用者意圖和對話情境，管理工具的呼叫方式與時機。這可能包括規劃器模組、路由機制或條件流程，以動態決定工具的使用方式。

- <strong>訊息處理系統</strong>: 管理使用者輸入、LLM 回應、工具呼叫和工具輸出之間對話流程的元件。

- <strong>工具整合架構</strong>: 將代理程式連接至各種工具的基礎架構，無論這些工具是簡單的函式還是複雜的外部服務。

- <strong>錯誤處理與驗證</strong>: 用於處理工具執行失敗、驗證參數及管理非預期回應的機制。

- <strong>狀態管理</strong>: 追蹤對話情境、先前的工具互動和持續性資料，以確保多輪互動的一致性。

接下來，讓我們深入了解/函式／工具呼叫。
 
### 函式/／工具呼叫

函式呼叫是讓大型語言模型 (（LLM）) 與工具互動的主要方式。您常會看到「函式」和「工具」交替使用，因為「函式」是 (可重複使用的程式碼區塊，) 也就是代理程式用來執行工作的「工具」。若要呼叫函式的程式碼，LLM 必須比對使用者的要求與函式說明。為此，我們會將包含所有可用函式說明的結構描述傳送給 LLM。接著，LLM 會為該工作選出最合適的函式，並傳回其名稱和引數。系統會呼叫選定的函式，再將其回應傳回 LLM；LLM 會運用這些資訊來回應使用者的要求。

開發人員若要為代理程式實作函式呼叫，需要準備：

1. 支援函式呼叫的 LLM 模型
2. 包含函式說明的結構描述
3. 每個所述函式的程式碼

以下以取得某個城市的目前時間為例，說明整個流程：

1. **初始化支援函式呼叫的 LLM:**

    並非所有模型都支援函式呼叫，因此請務必確認您使用的 LLM 支援此功能。     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> 支援函式呼叫。我們可以先初始化 OpenAI 用戶端，並連接至 Azure OpenAI 的 **Responses API** (穩定的 `/openai/v1/` 端點，不 `api_version` 需要). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. <strong>建立函式結構描述</strong>:

    接下來，我們會定義 JSON 結構描述，其中包含函式名稱、函式用途說明，以及函式參數的名稱和說明。
    然後，我們會將此結構描述與使用者要求（查詢舊金山的時間）一併傳遞給先前建立的用戶端。請注意，傳回的內容是 **工具呼叫，** 而 <strong>不是</strong> 問題的最終答案。如前所述，LLM 會傳回所選函式的名稱，以及要傳遞給該函式的引數。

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
  
1. **執行任務所需的函式程式碼:**

    LLM 選好要執行的函式後，接著就要實作並執行負責完成該任務的程式碼。
    我們可以用 Python 實作取得目前時間的程式碼。此外，我們還需要撰寫程式碼，從 response_message 中擷取名稱和引數，以取得最終結果。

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

函式呼叫是大多數（甚至所有）代理程式工具使用設計的核心，但有時從頭開始實作可能頗具挑戰性。
正如我們在 [第 2 課](../../../02-explore-agentic-frameworks) 中所學，代理程式框架提供預先建置的建構區塊，讓我們能實作工具使用功能。
 
## 使用代理程式框架的工具使用範例

以下是使用不同代理程式框架實作工具使用設計模式的範例：

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> 是一個用於建置 AI 代理程式的開放原始碼 AI 框架。您可以將工具定義為 Python 函式，並使用 `@tool` 裝飾器，簡化函式呼叫的流程。此框架會處理模型與程式碼之間的往返通訊，也能透過 `FoundryChatClient`.

下圖說明使用 Microsoft Agent Framework 進行函式呼叫的流程：

![函式呼叫](../../../translated_images/zh-TW/functioncalling-diagram.a84006fc287f6014.webp)

在 Microsoft Agent Framework 中，工具是以裝飾過的函式定義。我們可以使用 `get_current_time` 裝飾器，將先前看到的 `@tool` 函式轉換成工具。此框架會自動序列化函式及其參數，建立要傳送給 LLM 的結構描述。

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

#### 來自 MCP 伺服器的工具

工具不一定要是您自己程式碼中的函式。使用 Model Context Protocol (（MCP；第 [11 課](../11-agentic-protocols/README.md)) 介紹）的伺服器會連同結構描述一併發布其工具，而此框架載入這些工具的方式，與序列化裝飾過的函式相同。 `MCPStreamableHTTPTool` 會透過 HTTP 連線至這類伺服器、讀取工具結構描述，並將這些工具與任何本機工具一併提供給模型。

以下範例使用由 <a href="https://keenable.ai" target="_blank">Keenable</a>託管的網頁搜尋伺服器。無須帳戶或 API 金鑰即可免費使用 (；但每個 IP 位址的要求數量設有速率限制)，因此您唯一需要提供的憑證就是模型的憑證。與任何遠端工具一樣，模型撰寫的查詢會傳送至該伺服器。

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

該伺服器發布了兩個工具： `search_web_pages` 以及 `fetch_page_content`。當問題需要最新資訊時，模型會呼叫 `search_web_pages`，取得標題、URL 和文字摘要，並據此撰寫答案；這與 `get_current_time` 上方範例的流程相同。
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 是一項受控服務，而非另一個代理程式框架。工具的執行位置很重要：Foundry 會執行 Code Interpreter 等託管工具，而自訂函式呼叫則必須由您的應用程式執行，並回傳結果。對話可以儲存跨輪次的歷程記錄；不需要使用傳統的 thread/run API。

想像 Contoso 的一位銷售分析師。本機函式可以擷取經授權的銷售數據，接著由託管工具分析這些數據，而不必在分析師的工作站上執行模型產生的程式碼。

![代理程式服務實際運作](../../../translated_images/zh-TW/agent-service-in-action.34fb465c9a84659e.webp)

以下範例使用合成數據，單獨展示分析步驟。此範例直接呼叫專案的 Responses API，並未建立持續性代理程式。 [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) 需要使用支援的模型和區域，並可能產生額外的容器費用。此功能 <strong>並非</strong> 課程筆記本的必要項目。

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

## 使用工具使用設計模式打造可信任的 AI 代理程式時，有哪些特別需要考量的事項？

使用 LLM 動態產生 SQL 時，常見的疑慮是安全性，尤其是 SQL 插入攻擊，或刪除、竄改資料庫等惡意操作的風險。這些疑慮雖然合理，但只要妥善設定資料庫存取權限，就能有效降低風險。對大多數資料庫而言，這代表要將資料庫設定為唯讀。對於 PostgreSQL 或 Azure SQL 等資料庫服務，應將應用程式指派為唯讀的 (SELECT) 角色。

在安全的環境中執行應用程式，能進一步提升防護。在企業情境中，通常會將資料從作業系統擷取出來，轉換至具有易用結構描述的唯讀資料庫或資料倉儲。這種做法可確保資料安全、經過最佳化以提升效能與可存取性，並限制應用程式只能以唯讀方式存取資料。

## 範例程式碼

請完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)。此 Python 筆記本使用本機工具函式，不需要遠端工具伺服器或模型 API 金鑰。

- Python： [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET： [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## 對工具使用設計模式還有其他疑問嗎？

歡迎加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並為您的 AI 代理程式相關問題尋求解答。

## 其他資源

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概觀</a>

## 測試此代理程式 (選用)

在您學會如何部署代理程式後（請參閱 [第 16 課](../16-deploying-scalable-agents/README.md)），可以對本課程的代理程式進行 `TravelToolAgent` (確認它是否仍會呼叫工具並回答問題？) 快速測試，方法是使用 [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

## 上一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

## 下一課

[代理式 RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->