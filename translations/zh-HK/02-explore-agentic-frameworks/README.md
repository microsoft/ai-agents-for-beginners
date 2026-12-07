[![探索 AI 代理框架](../../../translated_images/zh-HK/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(按上方圖片觀看本課程影片)_

# 探索 AI 代理框架

AI 代理框架是設計用來簡化 AI 代理創建、部署與管理的軟件平台。這些框架為開發者提供預先建置的元件、抽象層和工具，協助簡化複雜 AI 系統的開發流程。

這些框架幫助開發者專注於應用程式的獨特面向，藉由提供標準化的解決方案來應對 AI 代理開發中的常見挑戰，提升 AI 系統的擴展性、可訪問性與效率。

## 簡介

本課程將涵蓋：

- 什麼是 AI 代理框架，它讓開發者能達成什麼目標？
- 團隊如何利用這些框架快速原型、迭代和提升代理的功能？
- 微軟所打造的框架和工具（<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 與 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>）有何差異？
- 我可以直接整合現有的 Azure 生態系工具，還是需要獨立方案？
- 什麼是 Microsoft Foundry Agent Service，如何幫助我？
- 哪種 Microsoft 代理類型符合您的需求，以及 Microsoft Copilot harness（預覽版）如何改變執行時？

## 學習目標

本課程目標是幫助你理解：

- AI 代理框架在 AI 開發中的角色。
- 如何利用 AI 代理框架打造智慧代理。
- AI 代理框架所能啟用的關鍵功能。
- 微軟代理框架與 Microsoft Foundry Agent Service 的差異。
- 如何根據誰負責編排和執行時來選擇 Microsoft 代理類型，並區分代理類型與 Microsoft Copilot harness（預覽版）。

## 什麼是 AI 代理框架，它讓開發者能做什麼？

傳統 AI 框架可以幫助你將 AI 整合進應用程式，並透過以下方式提升這些應用程式：

- <strong>個人化</strong>：AI 能分析用戶行為與偏好，提供個人化推薦、內容及體驗。
範例：Netflix 等串流服務利用 AI 根據觀看歷史推薦電影與劇集，提升用戶參與度與滿意度。
- <strong>自動化與效率</strong>：AI 能自動化重複工作，精簡工作流程並提升營運效率。
範例：客服應用透過 AI 驅動的聊天機器人處理常見詢問，縮短回應時間並釋放人工作更多複雜任務。
- <strong>強化使用者體驗</strong>：AI 提供語音識別、自然語言處理及預測文字等智慧功能，提升整體使用體驗。
範例：Siri 與 Google Assistant 等虛擬助理運用 AI 理解與回應語音指令，讓用戶更輕鬆操作裝置。

### 聽起來很棒，那為何我們還需要 AI 代理框架？

AI 代理框架不僅是 AI 框架，它們設計用來創建能與用戶、其他代理和環境互動以達成特定目標的智慧代理。這些代理能展現自主行為、做出決策，並適應變化條件。以下是一些 AI 代理框架所啟用的重要功能：

- <strong>代理協作與協調</strong>：可創建多個 AI 代理，讓它們能合作、通訊和協調解決複雜任務。
- <strong>任務自動化與管理</strong>：提供自動化多步驟工作流程、任務指派與動態任務管理機制。
- <strong>情境理解與適應</strong>：讓代理能理解上下文、適應變化環境，並基於即時資訊做出決策。

總結來說，代理讓你做到更多，將自動化提升到更高層次，創造能從環境學習並適應的更智慧系統。

## 如何快速原型、迭代並提升代理功能？

這是一個快速變動的領域，但多數 AI 代理框架共有能幫助你快速原型並迭代的特質，像是模組化元件、協作工具和即時學習。以下深入說明這些要素：

- <strong>使用模組化元件</strong>：AI SDK 提供預建元件，如 AI 和記憶連接器、利用自然語言或程式插件呼叫函式、提示模板等。
- <strong>利用協作工具</strong>：設計具特定角色與任務的代理，使其能測試與精煉協作工作流程。
- <strong>即時學習</strong>：實作反饋迴路，代理從互動中學習並動態調整行為。

### 使用模組化元件

像 Microsoft Agent Framework 的 SDK 提供預先建置的元件，如 AI 連接器、工具定義和代理管理。

<strong>團隊如何使用</strong>：團隊能快速組裝這些元件來建立功能性原型，免除從零開始，促進快速實驗與迭代。

<strong>實務運用方式</strong>：你可以使用預建解析器從用戶輸入提取訊息，利用記憶模組儲存與取用資料，並用提示生成器與用戶互動，所有元件均無需自行構建。

<strong>範例程式碼</strong>。以下展示如何使用 Microsoft Agent Framework 的 `FoundryChatClient`，使模型能透過工具呼叫回應用戶輸入：

``` python
# 微軟代理框架 Python 範例

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# 定義一個預訂旅行的範例工具函數
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # 範例輸出：您於2025年1月1日的飛往紐約的航班已成功預訂。祝旅途愉快！✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

從此範例你可以看到如何利用預建解析器從用戶輸入中抽取關鍵資訊，如航班訂票請求的出發地、目的地與日期。這種模組化方式讓你能專注於高層邏輯。

### 利用協作工具

像 Microsoft Agent Framework 這類框架促進多代理合作建立。

<strong>團隊如何使用</strong>：團隊能設計具特定角色和任務的代理，以測試與改進協作工作流程，提升整體系統效率。

<strong>實務運用方式</strong>：你可建立一組代理，每個代理有專門功能，如資料檢索、分析或決策。這些代理可通訊並共享資訊，以達成共同目標，如回應用戶查詢或完成任務。

**範例程式碼（Microsoft Agent Framework）**：

```python
# 使用 Microsoft Agent Framework 建立多個協同工作的代理

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# 數據擷取代理
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# 數據分析代理
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# 按序執行代理完成任務
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

從前述程式碼可見，如何建立涵蓋多個代理協作分析資料的任務。每個代理執行特定職能，並透過協調完成目標。透過創建具專門角色的代理，能提升任務效率和效能。

### 即時學習

進階框架提供即時情境理解與適應功能。

<strong>團隊如何使用</strong>：團隊可實施反饋迴路，讓代理從互動中學習並動態調整行為，持續改善與精煉功能。

<strong>實務運用方式</strong>：代理能分析用戶回饋、環境數據及任務結果，更新知識庫，調整決策算法，並隨時間提升效能。這種持續迭代的學習過程使代理適應變化條件和用戶偏好，強化系統整體效益。

## 微軟代理框架（Microsoft Agent Framework）與 Microsoft Foundry Agent Service 有何差異？

這兩者有多種比較角度，以下從設計、功能與目標使用情境說明幾項主要差異：

## 微軟代理框架 (MAF)

微軟代理框架提供簡化的 SDK，讓開發者透過 `FoundryChatClient` 建立 AI 代理。它使開發者能利用 Azure OpenAI 模型，具備內建工具呼叫、對話管理和企業級透過 Azure 身份驗證的安全措施。

<strong>使用案例</strong>：用於建置具工具使用、多步驟工作流程與企業整合場景的生產等級 AI 代理。

以下是微軟代理框架的重要核心概念：

- <strong>代理</strong>。代理透過 `FoundryChatClient` 創建並配置名稱、指令與工具。代理能：
  - <strong>處理用戶訊息</strong>，並利用 Azure OpenAI 模型生成回應。
  - <strong>根據對話上下文自動呼叫工具</strong>。
  - <strong>維持多輪對話狀態</strong>。

  下面程式碼片段展示如何創建代理：

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- <strong>工具</strong>。此框架支援以 Python 函式定義代理可自動調用的工具，這些工具於代理創建時註冊：

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- <strong>多代理協調</strong>。你可創建多個專精不同領域的代理，並協調其工作：

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure 身份整合**。框架使用 `AzureCliCredential`（或 `DefaultAzureCredential`）提供安全、免管理 API 金鑰的身份驗證。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service（前稱 Azure AI Agent Service）是一個受管平臺，用於構建、部署和擴展代理。它支援提示代理、基於語音的提示代理和托管代理，並提供由 Microsoft Foundry 支持的模型和工具。

Foundry 提供身份驗證、擴展性和可觀察性。您選擇的代理類型決定了 Foundry 是否管理編排或運行您自己的代理代碼。

本課程使用 Microsoft Agent Framework 搭配 Foundry Agent Service V2。當您希望使用 Foundry 管理的託管時，請將您的框架代碼部署為托管代理。

預覽狀態取決於功能。Microsoft Copilot harness（預覽版）是一種可選的執行時，並非整個服務的狀態。

以下的 SDK 範例和 thread/run 概念說明較舊的 Agent Service API，而非本課程的 V2 Responses API 堆疊。請使用連結的 [最新提示代理文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) 來參考該模型。較舊的範例創建了一個帶有使用者定義工具的代理：

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# 定義工具功能
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### 核心概念

Microsoft Foundry Agent Service 擁有以下核心概念：

- <strong>代理</strong>。Microsoft Foundry Agent Service 與 Microsoft Foundry 整合。在 Microsoft Foundry 內，AI 代理充當「智慧」微服務，用於回答問題 (RAG)、執行動作或完全自動化工作流程。它結合生成式 AI 模型與工具，使其能存取並互動真實資料來源。以下為代理範例：

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    範例中代理使用模型 `gpt-5-mini`，命名為 `my-agent`，指令為「你是有幫助的代理」。代理配備工具和資源以執行程式碼解釋任務。

- <strong>線程與訊息</strong>。線程是另一重要概念，代表代理與用戶間的對話或互動。線程用來追蹤對話進程、儲存上下文資料與管理互動狀態。以下為線程範例：

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # 要求代理在該線程上執行工作
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # 抓取並記錄所有訊息以查看代理的回應
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    上述程式碼中創建了一個線程，接著向線程發送訊息。透過呼叫 `create_and_process_run`，代理被要求在該線程上執行工作。最後擷取訊息並記錄，以查看代理回應。訊息顯示用戶與代理間對話的進行情況。同時須知訊息可為文字、影像或檔案，意味代理工作可能產生影像或文字回應等多種輸出。作為開發者，你可利用這些資訊進一步處理回應或呈現給用戶。

- <strong>與微軟代理框架整合</strong>。Microsoft Foundry Agent Service 可無縫與微軟代理框架合作，讓你能使用 `FoundryChatClient` 建立代理，並透過代理服務於生產環境部署。

<strong>使用案例</strong>：Microsoft Foundry Agent Service 設計用於需安全、可擴展與靈活 AI 代理部署的企業應用。

## 這些方案差異為何？
 
確實兩者有重疊，但在設計、功能與目標使用情境上具關鍵不同：
 
- **微軟代理框架 (MAF)**：為適用於生產的 SDK，提供簡潔 API 建立具工具呼叫、對話管理及 Azure 身份整合的代理。
- **Microsoft Foundry Agent Service**：為 Microsoft Foundry 中的代理平台與部署服務，內建連接 Azure OpenAI、Azure AI Search、Bing Search 及程式碼執行服務。
 
還是不確定該選哪一個？

### 使用情境
 
讓我們透過幾個常見使用案例幫助你決定：
 
> 問：我正在建立生產等級 AI 代理應用，希望快速起步
>

>答：微軟代理框架是不錯的選擇。它透過 `FoundryChatClient` 提供簡潔且 Python 化的 API，讓你用幾行程式碼定義帶有工具和指令的代理。

>問：我需要企業等級部署，並整合 Azure 搜尋與程式碼執行等服務
>
> 答：Microsoft Foundry Agent Service 更適合。它是平台服務，內建多型模型、Azure AI 搜尋、Bing 搜尋與 Azure Functions，讓你能在 Foundry Portal 輕鬆建立代理並大規模部署。
 
> 問：我仍然感到困惑，請只告訴我一個選擇
>
> 答：先使用微軟代理框架建立代理，當需要生產部署和擴展時再利用 Microsoft Foundry Agent Service。這樣你能快速迭代代理邏輯，同時保有清晰企業部署路徑。
 
我們整理主要差異如下表：

| 框架 | 專注點 | 核心概念 | 使用案例 |
| --- | --- | --- | --- |
| 微軟代理框架 | 簡化代理 SDK 且具工具呼叫 | 代理、工具、Azure 身份 | 建立 AI 代理、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 彈性模型，企業安全，代碼生成，工具呼叫 | 模組化、協作、流程編排 | 安全、可擴展且靈活的 AI 代理部署 |

<a id="microsoft-agent-types-at-a-glance" name="microsoft-agent-types-at-a-glance"></a>

## Microsoft 代理類型一覽

Microsoft 按平台分類代理，因此同一詞彙可描述不同選項。先問一個問題：**誰擁有編排和執行環境？是 Microsoft 還是您？** 編排指決定下一步執行什麼：呼叫模型、使用工具，或委派工作。執行環境則是執行這些步驟的場所。

請將此問題與課程 01 中基於行為的代理類型區分開。以目標為導向的旅遊助理可能會使用多個不同的 Microsoft 平台。此處，您選擇如何建立及執行它，而非改變其目標。先決定您需要擁有多少代理的執行權限，之後再比較平台選項。

### Microsoft 365 Copilot

若您的用戶使用 Microsoft 365 Copilot，請在擴展 Copilot 自身引擎和連接擁有自己引擎的代理之間選擇。兩者皆能將代理置於使用者工作環境中；但關鍵差異是誰掌控其模型及編排。

| 類型 | 定義 | 誰負責執行 | 建置工具 |
| --- | --- | --- | --- |
| 聲明式代理 | 將您的指令、知識和操作加入 Copilot 的編排器和模型中。繼承 Microsoft 365 的安全性、合規性和負責任的 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無需額外代理託管。 | Agent Builder 或 Copilot Studio；目前推薦 Work IQ Dev Tools 處理專業程式碼場景。 |
| 自訂引擎代理 | 讓您選擇模型、編排、知識和技能，適用於複雜、自主或代理互動的場景。 | 您選擇的引擎在 Copilot 內建編排外執行。自訂解決方案需在 Microsoft 365 以外託管；Copilot Studio 提供管理選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只根據代理出現的應用程式決定。如果是 Teams 或 Outlook 體驗，並不代表必然是聲明式代理。若該體驗背後需要自有模型和編排，請考慮自訂引擎代理。使用自訂引擎，您也需負責確保您的解決方案符合安全、合規與負責任 AI 的要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent 服務提供配置與程式碼之間的類似選擇。當您以指令、模型及工具描述需求時，選擇提示代理。當應用程式需要提供框架與編排時，選擇託管代理。

| 類型 | 定義 | 誰負責執行 | 選擇場景 |
| --- | --- | --- | --- |
| 提示代理 | 具版本控制的模型、指令與工具配置，透過 Responses API 調用。 | Foundry 執行編排與運行時。 | 您想要最快速路徑，無需部署編排程式碼。 |
| 語音提示代理 | 透過 Voice Live 連接的即時語音代理。 | Foundry 管理語音編排。 | 您需要語音互動，但不想自行託管語音編排。 |
| 託管代理 | 您的程式碼與框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 您擁有代理邏輯；Foundry 提供端點、身份驗證、擴展性與可觀察性。 | 您需要自有框架、狀態、中介軟體或多代理編排。這是課程中 Agent Framework 程式碼的部署路徑。 |

呼叫 Foundry 不需要已儲存的代理。如您的應用每次請求均提供模型、指令與工具，請直接呼叫 Responses API。此選項須區分於已儲存的提示代理：代理定義存放於您的應用，而非在版本化的 Foundry 代理資源中。

> [!NOTE]
> Foundry 的聲明式工作流程（預覽版）已於 2026 年 12 月 1 日退役。請改用具有 Microsoft Agent Framework 的程式碼式編排。此退役不影響託管代理中的程式碼編排。詳見 [工作流程遷移指引](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)。

### Microsoft Copilot harness — 運行時環境，而非全新代理類型

harness 是環繞模型運行代理循環的引擎。**Microsoft Copilot harness (預覽版)**在運行時決定下一步行動，調用工具，應用技能，在沙盒中處理文件，並委派任務給子代理。Microsoft 運行該循環和沙盒；您則提供知識、技能和工具。

**在 Foundry (公開預覽)**中（於 2026 年 10 月 28 日發布），harness 是提示代理的選擇性運行時。您的資源仍然是提示代理，您依然通過 Responses API 調用它。選擇此運行時並不會將您的代理轉變為託管代理。

它新增內建的檔案系統、shell、網絡擷取和子代理工具，配合支援的 MCP 工具及封裝為帶有 `SKILL.md` 的資料夾的可重用技能。每段對話擁有獨立沙盒工作區。將此概念與 [第 12 課 的上下文工程](../12-context-engineering/README.md) 連結：技能為代理提供可重用程序及其工作的支援上下文。

**在 Copilot Studio (預覽版)**中，harness 是標準 harness 的替代方案。以自然語言描述代理，無需撰寫明確的對話主題。技能取代提示工具，鉤子替代主題，內建代碼解讀器。記憶（預覽版）添加來自先前互動的上下文；請參閱 [第 13 課](../13-agent-memory/README.md) 了解記憶的基本概念。建立、測試、評估和使用這些代理將通過基於使用量的計費消耗 Copilot Credits。

在選擇前請檢查預覽範圍。在 Foundry 中，只能在建立代理時選擇 harness；無法切換現有代理，且不支援自帶模型。在 Copilot Studio 中，您同樣在建立時選擇，但目前文件支持從標準 harness 代理創建 harness 功能代理；不支持反向轉換。別假設兩平台的遷移選項相同。Microsoft 不建議在生產工作負載中使用 Foundry harness 預覽版。

### 我應該選擇哪一個？

> Q: 我的代理存在於 Teams 或 Outlook，我希望 Microsoft 負責運作所有事情。
>
> A: 選擇使用 Microsoft 365 Copilot 引擎的宣告式代理。

> Q: 我想要 Azure 上最快速且具管理的代理。
>
> A: 從 Foundry prompt 代理開始。

> Q: 我的 prompt 代理需要多步驟處理檔案、工具和技能，且預覽版本也可以接受。
>
> A: 考慮使用搭配 Microsoft Copilot harness（預覽）的 prompt 代理。

> Q: 我需要自己的框架、狀態、中介軟體或多代理調度。
>
> A: 選擇由 Foundry 托管的代理。

> Q: 我需要自己的模型和調度，但使用者在 Microsoft 365 Copilot 中與代理互動。
>
> A: 選擇自訂引擎代理。

經驗法則：**想讓 Microsoft 負責大腦運作？選擇宣告式或 prompt 代理。需要自主管理大腦？選擇自訂引擎或托管代理。**這裡的「大腦」指的是調度，不僅是模型選擇。

### 知識小測

**1. Microsoft Copilot harness 是一種新的代理類型嗎？**

<details>
<summary>答案</summary>

不是。這是一種執行時選擇；Foundry prompt 代理仍然是 prompt 代理。
</details>

**2. 哪種 Foundry 代理類型會部署 Microsoft Agent Framework 代碼？**

<details>
<summary>答案</summary>

托管代理。
</details>

**3. 哪種 Microsoft 365 代理類型使用 Copilot 自己的調度器？**

<details>
<summary>答案</summary>

宣告式代理。
</details>

## 我可以直接整合現有的 Azure 生態系工具，還是需要獨立方案？


答案是肯定的，你可以直接將現有的 Azure 生態系統工具與 Microsoft Foundry Agent Service 整合，尤其是因為它是專門為與其他 Azure 服務無縫協作而構建的。舉例來說，你可以整合 Bing、Azure AI 搜尋和 Azure Functions。Microsoft Foundry 也提供深度整合。

Microsoft Agent Framework 也通過 `FoundryChatClient` 和 Azure 身份整合 Azure 服務，讓你可以直接從代理工具呼叫 Azure 服務。

## 範例程式碼

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 有更多關於 AI 代理框架的問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者互動，參加辦公時間，並解決你的 AI 代理相關問題。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概觀</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理與自訂引擎代理</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概觀</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的 prompt 代理</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">與 prompt 代理一起使用 Microsoft Copilot harness（預覽）</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry 中的 Microsoft Copilot harness 公告（2026 年 10 月 28 日）</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio 中的 Microsoft Copilot harness（預覽）</a>

## 之前的課程

[AI 代理介紹與代理用例](../01-intro-to-ai-agents/README.md)

## 下一堂課

[理解 Agentic 設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->