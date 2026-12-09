[![如何設計優秀的 AI 代理程式](../../../translated_images/zh-HK/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(按一下上方圖片，觀看本課程的影片)_

# 工具使用設計模式

工具之所以有趣，是因為它們能讓 AI 代理程式擁有更廣泛的能力。代理程式原本只能執行有限的動作，但加入工具後，便能執行各式各樣的動作。本章會探討工具使用設計模式，說明 AI 代理程式如何運用特定工具達成目標。

## 簡介

本課程將探討以下問題：

- 甚麼是工具使用設計模式？
- 這種模式適用於哪些使用案例？
- 有哪些/實作此設計模式所需的構件？
- 使用工具使用設計模式建立可信賴的 AI 代理程式時，有哪些特別需要注意的事項？

## 學習目標

完成本課程後，你將能夠：

- 定義工具使用設計模式及其目的。
- 識別適用工具使用設計模式的使用案例。
- 了解實作此設計模式所需的關鍵元素。
- 了解使用此設計模式的 AI 代理程式在確保可信賴性方面需要注意的事項。

## 甚麼是工具使用設計模式？

「 <strong>工具使用設計模式</strong> 」著重賦予 LLM 與外部工具互動的能力，以達成特定目標。工具是代理程式可執行以完成動作的程式碼。工具可以是簡單的函式，例如計算機；也可以是呼叫第三方服務的 API，例如查詢股價或天氣預報。在 AI 代理程式的情境中，工具的設計目的是讓代理程式能回應 <strong>由模型產生的函式呼叫</strong>.

## 這種模式適用於哪些使用案例？

AI 代理程式可運用工具完成複雜工作、擷取資訊或作出決策。工具使用設計模式常用於需要與外部系統動態互動的情境，例如資料庫、網絡服務或程式碼直譯器。這項能力適用於多種不同的使用案例，包括：

- **動態擷取資訊:** 代理程式可查詢外部 API 或資料庫，以取得最新資料 (例如，查詢 SQLite 資料庫以進行資料分析、擷取股價或天氣資訊).
- **程式碼執行與解譯:** 代理程式可執行程式碼或指令碼，以解決數學問題、產生報告或進行模擬。
- **工作流程自動化:** 整合工作排程器、電郵服務或資料管道等工具，自動化重複性或多步驟的工作流程。
- **客戶支援:** 代理程式可與 CRM 系統、票務平台或知識庫互動，以解答使用者的問題。
- **內容生成與編輯:** 代理程式可運用文法檢查器、文字摘要工具或內容安全評估器等工具，協助完成內容創作工作。

## 有哪些元素/是實作工具使用設計模式所需的構件？

這些構件讓 AI 代理程式能執行各式各樣的工作。以下看看實作工具使用設計模式所需的關鍵元素：

- **函式/工具結構描述**: 可用工具的詳細定義，包括函式名稱、用途、所需參數及預期輸出。這些結構描述讓 LLM 了解有哪些工具可用，以及如何建構有效的請求。

- <strong>函式執行邏輯</strong>: 根據使用者意圖和對話情境，決定如何及何時呼叫工具。這可能包括規劃模組、路由機制或條件流程，以動態決定工具的使用方式。

- <strong>訊息處理系統</strong>: 管理使用者輸入、LLM 回應、工具呼叫及工具輸出之間對話流程的元件。

- <strong>工具整合架構</strong>: 將代理程式連接至各種工具的基礎架構，無論工具是簡單函式還是複雜的外部服務。

- <strong>錯誤處理及驗證</strong>: 用於處理工具執行失敗、驗證參數及管理意外回應的機制。

- <strong>狀態管理</strong>: 追蹤對話情境、先前的工具互動及持續性資料，確保多輪互動前後一致。

接下來，詳細看看/函式／工具呼叫。
 
### 函式/／工具呼叫

函式呼叫是讓大型語言模型 (（LLM）) 與工具互動的主要方式。你常會看到「函式」和「工具」交替使用，因為「函式」 (是可重複使用的程式碼區塊，) 也就是代理程式用來執行工作的「工具」。要呼叫函式的程式碼，LLM 必須將使用者的請求與函式說明進行比對。為此，系統會將一份包含所有可用函式說明的結構描述傳送給 LLM。接着，LLM 會選取最適合該工作的函式，並傳回其名稱和引數。系統會呼叫所選的函式，再將其回應傳回給 LLM；LLM 會運用這些資訊回應使用者的請求。

開發人員若要為代理程式實作函式呼叫，需要：

1. 支援函式呼叫的 LLM 模型
2. 包含函式說明的結構描述
3. 每個所述函式的程式碼

以下以查詢某個城市目前時間為例，說明整個流程：

1. **初始化支援函式呼叫的 LLM:**

    並非所有模型都支援函式呼叫，因此必須確認你使用的 LLM 是否支援。     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> 支援函式呼叫。我們可以先建立 OpenAI 用戶端，並連接至 Azure OpenAI **Responses API** (這是穩定版 `/openai/v1/` 端點，不需要 `api_version` 。). 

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
    然後，我們會將此結構描述連同使用者查詢舊金山時間的請求，傳送給先前建立的用戶端。需要注意的是，傳回的內容是 **工具呼叫，** 而 <strong>不是</strong> 問題的最終答案。如前所述，LLM 會傳回它為該工作選取的函式名稱，以及要傳給該函式的引數。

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
  
1. **執行該工作所需的函式程式碼:**

    LLM 選好要執行的函式後，便需要實作並執行完成該工作的程式碼。
    我們可以使用 Python 編寫取得目前時間的程式碼。此外，我們還需要編寫程式碼，從 response_message 中擷取名稱和引數，以取得最終結果。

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

函式呼叫是大多數（甚至所有）代理程式工具使用設計的核心，但有時從頭開始實作會相當困難。
正如我們在 [第 2 課](../../../02-explore-agentic-frameworks) 所學，代理程式框架提供預先建置的構件，讓我們實作工具使用。
 
## 使用代理程式框架的工具使用範例

以下是使用不同代理程式框架實作工具使用設計模式的範例：

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> 是用於建立 AI 代理程式的開源 AI 架構。只要將工具定義為 Python 函式，並使用 `@tool` 裝飾器，便可簡化函式呼叫流程。此架構會處理模型與程式碼之間的來回通訊。它亦可讓你使用 File Search 和 Code Interpreter 等預先建置工具，透過 `FoundryChatClient`.

以下圖表說明使用 Microsoft Agent Framework 進行函式呼叫的流程：

![函式呼叫](../../../translated_images/zh-HK/functioncalling-diagram.a84006fc287f6014.webp)

在 Microsoft Agent Framework 中，工具會定義為經裝飾的函式。我們可以使用 `get_current_time` 裝飾器，將先前看到的函式 `@tool` 轉換成工具。此架構會自動序列化函式及其參數，並建立要傳送給 LLM 的結構描述。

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

#### MCP 伺服器提供的工具

工具不一定要是你自行編寫的函式。支援 Model Context Protocol 的伺服器 (（MCP，於 [第 11 課](../11-agentic-protocols/README.md)) 介紹）會連同工具的結構描述一併發佈工具，而此架構載入這些工具的方式，與序列化經裝飾的函式相同。 `MCPStreamableHTTPTool` 會透過 HTTP 連接至這類伺服器，讀取工具結構描述，並將這些工具與任何本機工具一併提供給模型。

以下範例使用由 <a href="https://keenable.ai" target="_blank">Keenable</a>託管的網絡搜尋伺服器。此服務可免費使用，無需帳戶或 API 金鑰 (但會按 IP 限制請求速率)，因此你唯一需要的憑證是模型的憑證。與任何遠端工具一樣，模型產生的查詢會傳送至該伺服器。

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

該伺服器會提供兩種工具： `search_web_pages` 和 `fetch_page_content`。當問題需要最新資訊時，模型會呼叫 `search_web_pages`，取得標題、URL 和文字摘要，並根據這些資料撰寫答案；整個流程與上方的 `get_current_time` 範例相同。
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 是一項受管理服務，而非另一個代理程式框架。工具的執行位置很重要：Foundry 會執行 Code Interpreter 等託管工具，而自訂函式呼叫則必須由你的應用程式執行並傳回結果。對話可儲存跨多輪的歷史記錄；不需要使用傳統的 thread/run API。

想像 Contoso 有一位銷售分析師。本機函式可以擷取已獲授權的銷售數據，然後由託管工具分析這些數據，而無需在分析師的工作站上執行模型產生的程式碼。

![代理程式服務實際運作示範](../../../translated_images/zh-HK/agent-service-in-action.34fb465c9a84659e.webp)

以下範例使用合成數據，獨立示範分析步驟。它會直接呼叫專案的 Responses API，而不會建立持續性代理程式。 [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) 需要使用支援的模型和區域，並可能產生額外的容器費用。它 <strong>並非</strong> 本課程筆記本的必要項目。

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

## 使用工具使用設計模式建立可信賴的 AI 代理程式時，有哪些特別需要注意的事項？

使用 LLM 動態產生 SQL 時，一個常見的疑慮是安全性，尤其是 SQL 插入攻擊，或刪除、篡改資料庫等惡意操作的風險。這些疑慮確實合理，但只要妥善設定資料庫存取權限，便可有效降低風險。對大部分資料庫而言，這包括將資料庫設為唯讀。對於 PostgreSQL 或 Azure SQL 等資料庫服務，應為應用程式指派唯讀的 (SELECT) 角色。

在安全的環境中執行應用程式可進一步加強保護。在企業環境中，資料通常會從操作系統擷取並轉換至唯讀資料庫或資料倉儲，並採用方便使用的結構描述。這種做法可確保資料安全、效能與存取效率經過最佳化，同時限制應用程式只能以唯讀方式存取資料。

## 範例程式碼

請完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)。此 Python 筆記本使用本機工具函式，無需遠端工具伺服器或模型 API 金鑰。

- Python： [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET： [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## 對工具使用設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加辦公時間，並解答你對 AI 代理程式的疑問。

## 其他資源

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service 工作坊</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer 多代理程式工作坊</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概覽</a>

## 對此代理程式進行基本測試 (選修)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)部署代理程式後，你可以對本課程的 `TravelToolAgent` (進行基本測試，看看它是否仍能呼叫工具並回答問題？) 方法是使用 [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

## 上一課

[了解代理程式設計模式](../03-agentic-design-patterns/README.md)

## 下一課

[代理式 RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->