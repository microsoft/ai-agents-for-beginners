[![如何設計優秀的 AI 代理](../../../translated_images/zh-MO/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(按一下上方圖片以觀看本課程影片)_

# 工具使用設計模式

工具很有意思，因為它們讓 AI 代理能夠具備更廣泛的能力。代理不再只能執行有限的一組操作；加入工具後，代理便能執行各種操作。本章將介紹工具使用設計模式，說明 AI 代理如何使用特定工具來達成目標。

## 簡介

本課程將探討以下問題：

- 甚麼是工具使用設計模式？
- 此模式適用於哪些使用情境？
- 有哪些元素/建置此設計模式所需的組成部分？
- 使用工具使用設計模式建置可信賴的 AI 代理時，有哪些特別考量？

## 學習目標

完成本課程後，你將能夠：

- 定義工具使用設計模式及其用途。
- 識別適用工具使用設計模式的使用情境。
- 了解建置此設計模式所需的關鍵元素。
- 認識使用此設計模式的 AI 代理在確保可信賴性方面的考量。

## 甚麼是工具使用設計模式？

此 <strong>工具使用設計模式</strong> 着重於讓 LLM 能夠與外部工具互動，以達成特定目標。工具是代理可執行以進行操作的程式碼。工具可以是簡單的函數，例如計算器，也可以是呼叫第三方服務的 API，例如查詢股價或天氣預報。在 AI 代理的情境中，工具的設計目的，是讓代理能根據 <strong>模型生成的函數呼叫</strong>.

## 此模式適用於哪些使用情境？

AI 代理可以運用工具完成複雜任務、擷取資訊或作出決策。工具使用設計模式常用於需要與外部系統（例如資料庫、網絡服務或程式碼直譯器）動態互動的情境。此能力適用於多種不同的使用情境，包括：

- **動態擷取資訊:** 代理可以查詢外部 API 或資料庫，以取得最新資料 (例如，查詢 SQLite 資料庫以進行資料分析、取得股價或天氣資訊).
- **程式碼執行與解譯:** 代理可以執行程式碼或指令碼，以解決數學問題、產生報告或進行模擬。
- **工作流程自動化:** 透過整合工作排程器、電郵服務或資料管道等工具，自動化重複性或多步驟工作流程。
- **客戶支援:** 代理可以與 CRM 系統、支援票務平台或知識庫互動，以解決用戶查詢。
- **內容生成與編輯:** 代理可以運用文法檢查器、文字摘要工具或內容安全評估器等工具，協助完成內容創作任務。

## 有哪些元素/是建置工具使用設計模式所需的組成部分？

這些組成部分讓 AI 代理能執行各種任務。以下來看看建置工具使用設計模式所需的關鍵元素：

- **函數/工具結構描述**: 可用工具的詳細定義，包括函數名稱、用途、所需參數及預期輸出。這些結構描述讓 LLM 了解有哪些工具可用，以及如何建構有效的請求。

- <strong>函數執行邏輯</strong>: 根據用戶意圖和對話情境，控制工具的呼叫方式和時機。這可能包括規劃器模組、路由機制或條件流程，以動態決定工具的使用方式。

- <strong>訊息處理系統</strong>: 管理用戶輸入、LLM 回應、工具呼叫及工具輸出之間對話流程的元件。

- <strong>工具整合架構</strong>: 將代理連接至各種工具的基礎架構，無論是簡單的函數還是複雜的外部服務。

- <strong>錯誤處理與驗證</strong>: 用於處理工具執行失敗、驗證參數及管理非預期回應的機制。

- <strong>狀態管理</strong>: 追蹤對話情境、先前的工具互動及持續性資料，確保多輪互動中的一致性。

接下來，讓我們深入了解/函數工具呼叫。
 
### 函數/工具呼叫

函數呼叫是讓大型語言模型 (LLM) 與工具互動的主要方式。你經常會看到「函數」和「工具」互換使用，因為「函數」 (是可重複使用的程式碼區塊) ，也是代理用來執行任務的「工具」。要呼叫函數程式碼，LLM 必須將用戶的請求與函數描述作比較。為此，系統會將包含所有可用函數描述的結構描述傳送給 LLM。接着，LLM 會為該任務選出最合適的函數，並傳回其名稱和引數。系統會呼叫所選函數，並將其回應傳回給 LLM；LLM 再利用相關資訊回應用戶的請求。

開發人員若要為代理實作函數呼叫，需要具備：

1. 支援函數呼叫的 LLM 模型
2. 包含函數描述的結構描述
3. 每個已描述函數的程式碼

以下以取得某城市的目前時間為例，說明相關做法：

1. **初始化支援函數呼叫的 LLM:**

    並非所有模型都支援函數呼叫，因此務必確認你使用的 LLM 支援此功能。     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> 支援函數呼叫。我們可以先初始化 OpenAI 用戶端，並連接至 Azure OpenAI **Responses API** (這個穩定的 `/openai/v1/` 端點，不需要 `api_version` 即可). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. <strong>建立函數結構描述</strong>:

    接下來，我們會定義 JSON 結構描述，其中包含函數名稱、函數用途的描述，以及函數參數的名稱和描述。
    接着，我們會將此結構描述連同用戶查詢舊金山時間的請求，一併傳遞給先前建立的用戶端。值得注意的是，傳回的內容是 <strong>工具呼叫</strong> ，而 <strong>不是</strong> 問題的最終答案。如前所述，LLM 會傳回為該任務所選函數的名稱，以及要傳遞給該函數的引數。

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
  
1. **執行任務所需的函數程式碼:**

    現在 LLM 已選出要執行的函數，接下來需要實作並執行完成任務的程式碼。
    我們可以用 Python 實作取得目前時間的程式碼。此外，我們亦需要編寫程式碼，從 response_message 中擷取名稱和引數，以取得最終結果。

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

函數呼叫是大多數（甚至所有）代理工具使用設計的核心，但從頭開始實作有時會相當困難。
正如我們在 [第 2 課](../../../02-explore-agentic-frameworks) 中所學，代理框架提供預先建置的組成部分，讓我們能實作工具使用功能。
 
## 代理框架中的工具使用範例

以下是使用不同代理框架實作工具使用設計模式的一些範例：

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> 是一個用於建置 AI 代理的開源 AI 框架。它讓你能將工具定義為 Python 函數，並使用 `@tool` 裝飾器，簡化函數呼叫流程。此框架會處理模型與程式碼之間的來回通訊，亦可透過 `FoundryChatClient`.

使用 File Search 和 Code Interpreter 等預先建置的工具。以下圖示說明如何使用 Microsoft Agent Framework 進行函數呼叫：

![函數呼叫](../../../translated_images/zh-MO/functioncalling-diagram.a84006fc287f6014.webp)

在 Microsoft Agent Framework 中，工具是以裝飾函數定義的。我們可以使用 `get_current_time` 裝飾器，將先前看到的函數轉換成工具。 `@tool` 此框架會自動序列化函數及其參數，並建立要傳送給 LLM 的結構描述。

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

工具不一定要是你自己程式碼中的函數。支援 Model Context Protocol 的伺服器 (（MCP，於 [第 11 課](../11-agentic-protocols/README.md)) 介紹）會連同結構描述一併公開其工具，而框架載入這些工具的方式，與序列化裝飾函數相同。 `MCPStreamableHTTPTool` 會透過 HTTP 連接至這類伺服器、讀取工具結構描述，並將這些工具與任何本機工具一併提供給模型。

以下範例使用由 <a href="https://keenable.ai" target="_blank">Keenable</a>託管的網絡搜尋伺服器。此服務可免費使用，無需帳戶或 API 金鑰 (請求會按 IP 位址設有速率限制)，因此你只需要提供模型的憑證。與任何遠端工具一樣，模型產生的查詢會傳送至該伺服器。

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

該伺服器會公開兩個工具： `search_web_pages` 和 `fetch_page_content`。當問題需要最新資訊時，模型會呼叫 `search_web_pages`，取得標題、URL 和文字摘要，並根據這些內容撰寫答案；整個流程與上方的 `get_current_time` 範例相同。
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 是一項受管理服務，而不是另一個代理框架。工具的執行位置十分重要：Foundry 會執行 Code Interpreter 等託管工具，而自訂函數呼叫則必須由你的應用程式執行，並傳回結果。對話可以跨輪次儲存歷史記錄；無需使用傳統的 thread/run API。

試想 Contoso 的一位銷售分析師。本機函數可以擷取獲授權的銷售數據，接着，託管工具可以分析這些數據，而無需在分析師的工作站上執行模型生成的程式碼。

![代理服務實際運作](../../../translated_images/zh-MO/agent-service-in-action.34fb465c9a84659e.webp)

以下範例以合成數據獨立展示分析步驟。它會直接呼叫專案的 Responses API，而不會建立持續存在的代理。 [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) 需要使用支援的模型和區域，並可能產生額外的容器費用。此工具 <strong>並非</strong> 本課程筆記本所必需。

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

## 使用工具使用設計模式建置可信賴的 AI 代理時，有哪些特別考量？

LLM 動態生成的 SQL 常見的疑慮是安全性，尤其是 SQL 注入或惡意操作的風險，例如刪除或竄改資料庫。這些疑慮雖然合理，但只要妥善設定資料庫存取權限，便能有效降低風險。對大多數資料庫而言，這代表要將資料庫設定為唯讀。對於 PostgreSQL 或 Azure SQL 等資料庫服務，應為應用程式指派唯讀的 (SELECT) 角色。

在安全的環境中執行應用程式，可以進一步提升防護。在企業環境中，資料通常會從操作系統擷取並轉換至唯讀資料庫或資料倉庫，並採用易於使用的結構描述。此做法可確保資料安全、經過最佳化以提升效能和可存取性，並限制應用程式只具備唯讀存取權限。

## 範例程式碼

請完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)。此 Python 筆記本使用本機工具函數，不需要遠端工具伺服器或模型 API 金鑰。

- Python： [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET： [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## 對工具使用設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加答疑時段，並獲得有關 AI 代理問題的解答。

## 其他資源

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service 工作坊</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer 多代理工作坊</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概覽</a>

## 對此代理進行冒煙測試 (選修)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)中部署代理後，你可以對本課程的 `TravelToolAgent` (它是否仍會呼叫其工具並作答？) 進行冒煙測試，使用 [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

## 上一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

## 下一課

[代理式 RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->