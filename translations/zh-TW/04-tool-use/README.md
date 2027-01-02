[![如何設計優良的 AI 代理](../../../translated_images/zh-TW/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(點擊上方圖片觀看本課程影片)_

# 工具使用設計模式

工具很有趣，因為它們能讓 AI 代理擁有更廣泛的能力。代理不再只能執行有限的一組動作；加入工具後，代理便能執行各式各樣的動作。本章將探討「工具使用設計模式」，說明 AI 代理如何使用特定工具來達成目標。

## 簡介

本課程將探討以下問題：

- 什麼是工具使用設計模式？
- 此模式適用於哪些使用情境？
- 有哪些/構成此設計模式所需的建構區塊？
- 使用工具使用設計模式建置值得信賴的 AI 代理時，有哪些特別注意事項？

## 學習目標

完成本課程後，您將能夠：

- 定義工具使用設計模式及其用途。
- 找出適用工具使用設計模式的使用情境。
- 了解實作此設計模式所需的關鍵元素。
- 了解使用此設計模式的 AI 代理在確保可信度方面的注意事項。

## 什麼是工具使用設計模式？

此 <strong>工具使用設計模式</strong> 著重於賦予 LLM 與外部工具互動的能力，以達成特定目標。工具是代理可執行以進行操作的程式碼。工具可以是簡單的函式，例如計算機，也可以是第三方服務的 API 呼叫，例如查詢股價或天氣預報。在 AI 代理的情境中，工具的設計目的是讓代理能因應 <strong>模型產生的函式呼叫</strong>.

## 此模式適用於哪些使用情境？

AI 代理可以運用工具完成複雜任務、擷取資訊或做出決策。工具使用設計模式常用於需要與外部系統（例如資料庫、網路服務或程式碼直譯器）動態互動的情境。這項能力適用於許多不同的使用情境，包括：

- **動態資訊擷取:** 代理可以查詢外部 API 或資料庫，以取得最新資料 (例如，查詢 SQLite 資料庫進行資料分析、擷取股價或天氣資訊).
- **程式碼執行與解譯:** 代理可以執行程式碼或指令碼，以解決數學問題、產生報告或進行模擬。
- **工作流程自動化:** 透過整合工作排程器、電子郵件服務或資料管線等工具，自動化重複性或多步驟的工作流程。
- **客戶支援:** 代理可以與 CRM 系統、票務平台或知識庫互動，以解決使用者的疑問。
- **內容產生與編輯:** 代理可以運用文法檢查器、文字摘要工具或內容安全評估工具等，協助完成內容創作工作。

## 有哪些元素/是實作工具使用設計模式所需的建構區塊？

這些建構區塊讓 AI 代理能執行各式各樣的任務。讓我們來看看實作工具使用設計模式所需的關鍵元素：

- **函式/工具結構描述**: 可用工具的詳細定義，包括函式名稱、用途、必要參數及預期輸出。這些結構描述能讓 LLM 了解有哪些工具可用，以及如何建構有效的要求。

- <strong>函式執行邏輯</strong>: 根據使用者意圖和對話脈絡，決定如何以及何時呼叫工具。這可能包括規劃器模組、路由機制或條件流程，以動態決定工具的使用方式。

- <strong>訊息處理系統</strong>: 管理使用者輸入、LLM 回應、工具呼叫及工具輸出之間對話流程的元件。

- <strong>工具整合架構</strong>: 將代理連接至各種工具的基礎架構，無論這些工具是簡單函式或複雜的外部服務。

- <strong>錯誤處理與驗證</strong>: 處理工具執行失敗、驗證參數及管理非預期回應的機制。

- <strong>狀態管理</strong>: 追蹤對話脈絡、先前的工具互動及持續性資料，確保多輪互動的一致性。

接下來，讓我們詳細探討/函式／工具呼叫。
 
### 函式/工具呼叫

函式呼叫是讓大型語言模型 (LLM) 與工具互動的主要方式。您常會看到「函式」和「工具」兩詞交替使用，因為「函式」 (是可重複使用的程式碼區塊，) 也就是代理用來執行工作的「工具」。若要呼叫函式程式碼，LLM 必須比對使用者的要求與函式描述。為此，系統會將包含所有可用函式描述的結構描述傳送給 LLM。接著，LLM 會選出最適合該任務的函式，並傳回其名稱和引數。系統會呼叫所選函式，並將其回應傳回給 LLM；LLM 再運用這些資訊回覆使用者的要求。

若要為代理實作函式呼叫，開發人員需要：

1. 支援函式呼叫的 LLM 模型
2. 包含函式描述的結構描述
3. 每個已描述函式的程式碼

以下以取得某個城市目前時間為例，說明此流程：

1. **初始化支援函式呼叫的 LLM:**

    並非所有模型都支援函式呼叫，因此請務必確認您使用的 LLM 是否支援。     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> 支援函式呼叫。我們可以先使用 Azure OpenAI 初始化 OpenAI 用戶端，並呼叫 **Responses API** (穩定的 `/openai/v1/` 端點，不需要 `api_version` 。). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. <strong>建立函式結構描述</strong>:

    接下來，我們將定義一個 JSON 結構描述，其中包含函式名稱、函式用途的描述，以及函式參數的名稱和描述。
    接著，我們會將此結構描述與使用者查詢舊金山時間的要求一併傳給先前建立的用戶端。值得注意的是，傳回的內容是 **工具呼叫，** 而 <strong>非</strong> 問題的最終答案。如前所述，LLM 會傳回其為該任務選擇的函式名稱，以及要傳入函式的引數。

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

    現在 LLM 已選定要執行的函式，接下來需要實作並執行完成任務的程式碼。
    我們可以使用 Python 實作取得目前時間的程式碼。此外，我們還需要撰寫程式碼，從 response_message 中擷取名稱和引數，以取得最終結果。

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

函式呼叫是幾乎所有代理工具使用設計的核心，但從頭開始實作有時會很具挑戰性。
如同我們在 [第 2 課](../../../02-explore-agentic-frameworks) 中所學，代理架構提供預先建置的建構區塊，讓我們能實作工具使用功能。
 
## 使用代理架構的工具使用範例

以下是使用不同代理架構實作工具使用設計模式的範例：

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> 是用於建置 AI 代理的開放原始碼 AI 架構。您可以將工具定義為 Python 函式，並使用 `@tool` 裝飾器，簡化函式呼叫流程。此架構會處理模型與程式碼之間的來回通訊，也能透過 `FoundryChatClient`.

存取 File Search 和 Code Interpreter 等預先建置工具。下圖說明如何使用 Microsoft Agent Framework 進行函式呼叫：

![函式呼叫](../../../translated_images/zh-TW/functioncalling-diagram.a84006fc287f6014.webp)

在 Microsoft Agent Framework 中，工具是以裝飾過的函式定義。我們可以使用 `get_current_time` 裝飾器，將先前看到的函式轉換為工具。此架構會自動序列化函式及其參數，建立要傳送給 LLM 的結構描述。 `@tool` 裝飾器。此架構會自動序列化函式及其參數，建立要傳送給 LLM 的結構描述。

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

工具不一定要是您自己程式碼中的函式。支援 Model Context Protocol 的伺服器 (MCP，於 [第 11 課](../11-agentic-protocols/README.md)) 會連同結構描述一併發布其工具，而此架構可以像序列化裝飾過的函式一樣載入這些工具。 `MCPStreamableHTTPTool` 會透過 HTTP 連線至這類伺服器、讀取工具結構描述，並將這些工具與任何本機工具一同提供給模型。

以下範例使用由 <a href="https://keenable.ai" target="_blank">Keenable</a>託管的網路搜尋伺服器。此服務可免費使用，無須帳戶或 API 金鑰 (每個 IP 位址的要求數量會受到速率限制)，因此您只需要模型所需的憑證。與任何遠端工具一樣，模型產生的查詢會傳送至該伺服器。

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

伺服器會發布兩個工具： `search_web_pages` 和 `fetch_page_content`。若問題需要最新資訊，模型會呼叫 `search_web_pages`，取得標題、URL 和文字摘要，再根據這些內容撰寫答案；流程與上方的 `get_current_time` 範例相同。
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 是一項受控服務，而不是另一個代理架構。工具的執行位置很重要：Foundry 會執行 Code Interpreter 等託管工具，而自訂函式呼叫則必須由您的應用程式執行並傳回結果。對話可以儲存跨輪次的歷程記錄；不需要使用傳統的執行緒/執行 API。

想像 Contoso 的一位銷售分析師。本機函式可以擷取已授權的銷售數據。接著，託管工具可以分析這些數據，而無須在分析師的工作站上執行模型產生的程式碼。

![代理服務實際運作](../../../translated_images/zh-TW/agent-service-in-action.34fb465c9a84659e.webp)

以下範例使用合成數據，單獨示範分析步驟。它直接呼叫專案的 Responses API，不會建立持續性代理。 [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) 需要使用受支援的模型和區域，且可能會產生額外的容器費用。此工具 <strong>並</strong> 非本課程筆記本的必要項目。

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

## 使用工具使用設計模式建置值得信賴的 AI 代理時，有哪些特別注意事項？

使用 LLM 動態產生 SQL 時，常見的疑慮是安全性，尤其是 SQL 插入攻擊，或刪除、竄改資料庫等惡意操作的風險。這些疑慮雖然合理，但只要妥善設定資料庫存取權限，就能有效降低風險。對於大多數資料庫，這代表要將資料庫設定為唯讀。對於 PostgreSQL 或 Azure SQL 等資料庫服務，應用程式應指派唯讀的 (SELECT) 角色。

在安全的環境中執行應用程式可進一步加強防護。在企業情境中，資料通常會從作業系統擷取並轉換，存入具有易用結構描述的唯讀資料庫或資料倉儲。這種做法可確保資料安全、最佳化效能與可存取性，並限制應用程式僅能以唯讀方式存取資料。

## 範例程式碼

完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)。此 Python 筆記本使用本機工具函式，不需要遠端工具伺服器或模型 API 金鑰。

- Python： [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET： [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## 對工具使用設計模式還有其他疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 其他資源

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概觀</a>

## 對此代理進行冒煙測試 (選擇性)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)中部署代理後，您可以對本課程的代理進行冒煙測試，確認 `TravelToolAgent` (它是否仍會呼叫工具並回答問題？) 請使用 [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

## 上一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

## 下一課

[代理式 RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->