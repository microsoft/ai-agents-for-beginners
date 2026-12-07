[![探索 AI Agent 框架](../../../translated_images/zh-TW/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(點擊上方圖片觀看本課程影片)_

# 探索 AI Agent 框架

AI agent 框架是設計用來簡化 AI agent 創建、部署及管理的軟體平台。這些框架為開發者提供了預建元件、抽象化和工具，能夠簡化複雜 AI 系統的開發。

這些框架幫助開發者專注於他們應用的獨特面向，提供對 AI agent 開發中常見挑戰的標準化解決方案。它們提升了建立 AI 系統的可擴展性、易用性與效率。

## 簡介

這堂課將涵蓋：

- 什麼是 AI Agent 框架，開發者可以透過它實現什麼目標？
- 團隊如何利用這些框架快速原型、迭代並提升 agent 的能力？
- 微軟開發的框架與工具（<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 與 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>）有何差異？
- 我能否直接與現有的 Azure 生態系統工具整合，還是需要獨立解決方案？
- 什麼是 Microsoft Foundry Agent Service，它如何幫助我？
- 哪一種 Microsoft 代理類型符合您的需求？Microsoft Copilot harness (預覽) 如何改變執行時？

## 學習目標

本課程的目標是幫助您理解：

- AI Agent 框架在 AI 開發中的角色。
- 如何運用 AI Agent 框架構建智慧代理。
- AI Agent 框架所提供的關鍵能力。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 之間的差異。
- 如何根據誰擁有協調和執行時來選擇 Microsoft 代理類型，並區分代理類型與 Microsoft Copilot harness (預覽)。

## 什麼是 AI Agent 框架，能讓開發者做什麼？

傳統 AI 框架可以協助您將 AI 整合到應用程式中，並提升以下面向：

- <strong>個人化</strong>：AI 可分析使用者行為和偏好，提供個人化的推薦、內容及體驗。
範例：像 Netflix 這樣的串流服務會依據觀看歷史主動推薦電影與節目，提升使用者參與度與滿意度。
- <strong>自動化與效率提升</strong>：AI 可自動執行重複性工作，簡化工作流，提升營運效率。
範例：客戶服務應用程式使用 AI 驅動的聊天機器人處理常見查詢，縮短回應時間，並將人力釋放給更複雜的問題。
- <strong>增強使用者體驗</strong>：AI 可提供語音辨識、自然語言處理及預測文字等智慧功能，改善整體使用體驗。
範例：虛擬助理如 Siri 與 Google Assistant 使用 AI 理解並回應語音指令，讓使用者更輕鬆互動。

### 聽起來都很棒，那為什麼我們還需要 AI Agent 框架？

AI Agent 框架不只是一般的 AI 框架。它們專為創建智慧代理設計，這些代理能與使用者、其他代理及環境互動，以達成特定目標。這些代理能展現自主行為、做決策並適應變化條件。來看看 AI Agent 框架帶來的一些主要能力：

- <strong>代理協作與協調</strong>：能創建多個 AI 代理協同工作、溝通並協調解決複雜任務。
- <strong>任務自動化與管理</strong>：提供多步驟工作流自動化、任務委派與動態任務管理機制。
- <strong>情境理解與適應</strong>：提供代理理解環境情境、適應變化並基於即時信息做決策的能力。

總結來說，代理能讓您達成更多、自動化更高階，創造更智慧、可適應且能從環境學習的系統。

## 如何快速原型、迭代並提升代理能力？

這個領域快速演進，但多數 AI Agent 框架中共有幾個要素可助您快速原型與迭代，即模組化元件、協作工具與即時學習。以下深入介紹：

- <strong>使用模組化元件</strong>：AI SDK 提供預建元件，如 AI 與記憶體連接器、以自然語言或程式插件調用函數、提示模板等。
- <strong>運用協作工具</strong>：設計具特定角色與任務的代理，讓它們測試並精進協作工作流。
- <strong>即時學習</strong>：實作回饋迴路，讓代理從互動中學習並動態調整行為。

### 使用模組化元件

像 Microsoft Agent Framework 這類 SDK 提供預建元件，如 AI 連接器、工具定義與代理管理。

<strong>團隊如何運用</strong>：團隊可快速組裝這些元件，創建功能性原型，避免從零開始，促進快速試驗與迭代。

<strong>實務運作方式</strong>：您可以使用預建的解析器從使用者輸入提取資訊、利用記憶模組儲存和檢索資料，以及使用提示生成器與使用者互動，全部不需從頭構建這些元件。

<strong>範例程式碼</strong>。以下範例展示如何使用 Microsoft Agent Framework 與 `FoundryChatClient` 讓模型對使用者輸入呼叫工具並回應：

``` python
# 微軟 Agent Framework Python 範例

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# 定義一個範例工具函數來預訂旅行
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
    # 範例輸出：您在 2025 年 1 月 1 日飛往紐約的航班已成功預訂。祝您旅途愉快！ ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

從這個範例中您能看到如何利用預建解析器從使用者輸入中提取航班訂票的起點、終點與日期等關鍵資訊。這種模組化方式讓您能專注於高階邏輯。

### 運用協作工具

像 Microsoft Agent Framework 的框架促使創建多個可協同合作的代理。

<strong>團隊如何運用</strong>：團隊可以設計具體角色與任務的代理，讓它們測試並優化協作工作流，以提升整體系統效率。

<strong>實務運作方式</strong>：您可建立一組代理，每個代理專精特定功能，如資料擷取、分析或決策。這些代理能溝通並共享資訊，以達成共同目標，如回答使用者查詢或完成任務。

**範例程式碼（Microsoft Agent Framework）**：

```python
# 使用 Microsoft Agent Framework 建立多個協同工作的代理人

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# 資料擷取代理人
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# 資料分析代理人
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# 依序執行代理人完成任務
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

從前述程式碼您可以看到如何建立一個涉及多個代理協同分析資料的任務。每個代理擔當特定功能，並通過協調代理完成任務。藉由創建具專業角色的專用代理，您可以提升任務效率與表現。

### 即時學習

進階框架提供即時情境理解與適應功能。

<strong>團隊如何運用</strong>：團隊可實作回饋迴路，讓代理從互動中學習並動態調整行為，持續提升能力。

<strong>實務運作方式</strong>：代理能分析使用者回饋、環境資料與任務結果，更新知識庫，調整決策演算法，並隨時間提升表現。這類迭代學習過程促使代理適應變化環境與使用者偏好，增強系統整體效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 有什麼差別？

兩者間有多種比較角度，以下是設計理念、能力與目標使用場景的主要差異：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供簡化的 SDK，使用 `FoundryChatClient` 來搭建 AI 代理。它讓開發者能建立利用 Azure OpenAI 模型，具備內建工具呼叫、對話管理及透過 Azure 身份進行企業級安全防護的代理。

<strong>使用場景</strong>：打造具備工具使用、多步驟工作流與企業整合的生產等級 AI 代理。

這是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>代理</strong>。透過 `FoundryChatClient` 建立代理，配置名稱、說明與工具。代理可：
  - <strong>處理使用者訊息</strong>，使用 Azure OpenAI 模型生成回應。
  - <strong>根據對話上下文自動呼叫工具</strong>。
  - <strong>維持多輪對話狀態</strong>。

  以下為建立代理的程式碼片段：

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

- <strong>工具</strong>。框架支援將工具定義為代理可自動呼叫的 Python 函數。工具在建立代理時註冊：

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

- <strong>多代理協調</strong>。可建立多個專精不同領域的代理並協調作業：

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

- **Azure 身份整合**。框架使用 `AzureCliCredential`（或 `DefaultAzureCredential`）進行安全且無需管理 API 金鑰的驗證。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service（前稱 Azure AI Agent Service）是一個用於建立、部署和擴展代理的受控平台。它支援提示代理、語音提示代理和託管代理，並搭配 Microsoft Foundry 提供的模型與工具。

Foundry 提供身份驗證、擴展及可觀察性功能。您選擇的代理類型決定了是由 Foundry 管理協調流程，還是由您自行執行代理程式碼。

本課程使用 Microsoft Agent Framework 搭配 Foundry Agent Service V2。當您需要 Foundry 管理託管環境時，可將您的框架程式碼部署為託管代理。

預覽狀態視功能而定。Microsoft Copilot harness (預覽) 是一個可選的執行時環境，並非整個服務的狀態。

下方的 SDK 範例及 thread/run 概念說明的是舊版的 Agent Service API，而非本課程所用的 V2 Responses API 堆疊。請使用連結的 [最新 prompt-agent 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) 查詢該模型。舊範例建立一個帶有使用者定義工具的代理：

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# 定義工具函式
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

Microsoft Foundry Agent Service 有以下核心概念：

- <strong>代理</strong>。Foundry Agent Service 整合進 Microsoft Foundry。AI 代理在 Microsoft Foundry 中充當「智慧」微服務，可用於回答問題（RAG）、執行動作，或完全自動化工作流程。它結合生成式 AI 模型強大能力與可訪問和互動真實數據來源的工具。以下為一個代理範例：

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    在此範例中，建立了模型為 `gpt-5-mini`、名稱為 `my-agent` 且指令為「You are helpful agent」的代理。該代理配備了能執行程式碼解譯任務的工具與資源。

- <strong>對話串與訊息</strong>。對話串是一項重要概念，代表代理與使用者之間的對話或互動。對話串可用於追蹤對話進度、儲存情境資訊及管理互動狀態。以下為對話串範例：

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # 請代理執行該執行緒上的工作
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # 擷取並記錄所有訊息以查看代理的回應
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    在之前的程式碼中，建立了一個對話串，接著向該對話串送出訊息。呼叫 `create_and_process_run` 後，代理被邀請在此串中執行工作。最後，取得並紀錄訊息以查看代理回應。這些訊息顯示使用者與代理對話的進展。也需要理解訊息類型可能不同，像是文字、圖片或檔案，表示代理工作成果可能是一張圖片或文本回應。作為開發者，您可以進一步利用這些資訊來處理回應或呈現給使用者。

- **與 Microsoft Agent Framework 整合**。Microsoft Foundry Agent Service 無縫搭配 Microsoft Agent Framework，表示您可使用 `FoundryChatClient` 建立代理，並透過 Agent Service 部署於生產環境。

<strong>使用場景</strong>：Microsoft Foundry Agent Service 適合需安全、可擴展且彈性代理部署的企業應用。

## 這些方案有什麼差異？
 
表面看來似乎有重疊，但在設計理念、能力與目標使用場景上仍有主要差異：
 
- **Microsoft Agent Framework (MAF)**：一套生產就緒的 SDK，可用於建構具工具呼叫、對話管理及 Azure 身份整合功能的 AI 代理。
- **Microsoft Foundry Agent Service**：一個 Microsoft Foundry 中的代理平台與部署服務，提供內建連接到 Azure OpenAI、Azure AI Search、Bing Search 和程式碼執行等多項服務。
 
還是不確定該怎麼選？

### 使用場景
 
讓我們透過幾個常見使用案例來協助您判斷：
 
> 問：我正在打造生產用 AI 代理應用，想快速入門
>

>答：Microsoft Agent Framework 是不錯的選擇。它提供透過 `FoundryChatClient` 使用的簡潔 Python API，可讓您用少量程式碼定義具工具與指令的代理。

>問：我需要企業級部署，整合 Azure 服務如搜尋與程式碼執行
>
> 答：Microsoft Foundry Agent Service 是最佳選擇。它是一個平台服務，提供多種模型、Azure AI Search、Bing Search 及 Azure Functions 等內建功能。您可輕鬆在 Foundry 入口網站建構代理並大規模部署。
 
> 問：我還是很困惑，給我一個選項就好
>
> 答：先用 Microsoft Agent Framework 建構代理，當需要部署及擴展到生產環境時，再使用 Microsoft Foundry Agent Service。此策略讓您能快速在代理邏輯上迭代，且擁有明確的企業部署路徑。
 
以下透過表格總結兩者主要差異：

| 框架 | 重點 | 核心概念 | 使用場景 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 精簡的代理 SDK，具工具呼叫功能 | 代理、工具、Azure 身份 | 建構 AI 代理、工具使用、多步驟工作流 |
| Microsoft Foundry Agent Service | 彈性模型、企業安全、程式碼產生、工具呼叫 | 模組化、協作、流程編排 | 安全、可擴展與彈性 AI 代理部署 |

<a id="microsoft-agent-types-at-a-glance" name="microsoft-agent-types-at-a-glance"></a>

## Microsoft 代理類型一覽

Microsoft 根據平台分類代理，因此同一用詞可能描述不同的選擇。先問自己一個問題：**誰擁有編排和執行環境——Microsoft 還是您？**編排是指決定接下來要做什麼：呼叫模型、使用工具或委派工作。執行環境是執行這些步驟的環境。

請將此問題與第 01 課中基於行為的代理類型分別看待。以目標為導向的旅行助理可能會使用多種 Microsoft 平台。在此，您選擇的是如何建構和執行它，而非改變其目標。先決定您需要擁有代理執行的多少部分，再比較平台選項。

### Microsoft 365 Copilot

如果您的使用者在 Microsoft 365 Copilot 中工作，請在擴充 Copilot 的引擎與連接擁有自己引擎的代理之間做出選擇。兩種方式都能將代理置於人們工作的地方；重要差異在於誰掌控其模型與編排。

| 類型 | 說明 | 誰負責運作 | 使用工具 |
| --- | --- | --- | --- |
| 宣告式代理 | 將您的指示、知識和動作加入 Copilot 的編排器和模型。繼承 Microsoft 365 的安全性、合規性及負責任 AI 要求。 | Microsoft 在 Microsoft 365 中運作引擎，無需額外代理主機。 | 使用 Agent Builder 或 Copilot Studio；建議專業程式碼場景採用 Work IQ Dev Tools。 |
| 自訂引擎代理 | 讓您選擇模型、編排、知識和技能，適合複雜、自主或代理間互動場景。 | 您選擇的引擎在 Copilot 內建編排之外運行。自訂方案需在 Microsoft 365 之外主機；Copilot Studio 提供管理方案選項。 | 用 Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework 建構。 |

不要只根據代理出現的應用程式選擇。Teams 或 Outlook 體驗不代表必定是宣告式代理。如果該體驗背後需要自有模型和編排，則考慮自訂引擎代理。使用自訂引擎時，您也需負責確保您的方案符合安全性、合規性及負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 在設定與程式碼間提供類似選擇。遇到指示、模型和工具描述您的需求時，請選擇提示代理；當應用程式須提供框架和編排時，請選擇託管代理。

| 類型 | 說明 | 誰負責運作 | 選用時機 |
| --- | --- | --- | --- |
| 提示代理 | 模型、指示和工具的版本設定，透過 Responses API 呼叫。 | Foundry 運行編排和執行環境。 | 您想要快速路徑，不需部署編排程式碼。 |
| 語音提示代理 | 一種透過 Voice Live 連接的即時語音代理。 | Foundry 管理語音編排。 | 您需要語音互動，但不想自行主機語音編排。 |
| 託管代理 | 您的程式碼及框架（例如 Microsoft Agent Framework 或 LangGraph）於容器中執行。 | 您擁有代理邏輯；Foundry 提供端點、身份驗證、擴展與可觀察性。 | 您需要自有框架、狀態、中介軟體或多代理編排。本課程的 Agent Framework 程式碼即採用此部署方式。 |

呼叫 Foundry 無需已儲存的代理。若您的應用程式於每次請求供應模型、指示與工具，請直接呼叫 Responses API。請將此選項與儲存的提示代理區別：代理定義存在您的應用程式中，而非版本化的 Foundry 代理資源。

> [!NOTE]
> Foundry 宣告式工作流程（預覽版）於 2026 年 12 月 1 日停用。請改用 Microsoft Agent Framework 的程式碼式編排。此停用不影響託管代理中程式碼式的編排。詳見[工作流程遷移指引](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)。

### Microsoft Copilot harness — 一個執行時環境，而非新型代理程式

Harness 是運行代理程式循環的模型引擎。**Microsoft Copilot harness（預覽版）**會在執行時決定下一步操作，呼叫工具，套用技能，在沙盒中處理檔案，並將任務委派給子代理程式。Microsoft 運行該循環與沙盒；您則提供知識、技能和工具。

**在 Foundry（公開預覽）**中，於 2026 年 10 月 28 日宣布，harness 是提示代理程式的可選執行時。您的資源仍是提示代理程式，且仍透過 Responses API 呼叫。選擇此執行時不會將您的代理程式轉為託管代理程式。

它新增內建的檔案系統、shell、網頁擷取和子代理程式工具，還有受支援的 MCP 工具和以資料夾包裝、附帶`SKILL.md`的可重用技能。每個對話皆取得獨立的沙盒工作區。請將此概念連結至[第12課的上下文工程](../12-context-engineering/README.md)：技能為代理程式提供可重用程序及工作所需的支援上下文。

**在 Copilot Studio（預覽版）**中，harness 是標準 harness 的替代方案。以自然語言描述代理程式，而非撰寫明確的對話主題。技能取代提示工具，鉤子取代主題，並內建程式碼解譯器。Memory（預覽）從過去互動加入上下文；請查看[第13課](../13-agent-memory/README.md)了解記憶基礎概念。建置、測試、評估與使用這些代理程式可能透過基於使用量的帳單消耗 Copilot Credits。

選擇前請確認預覽限制。在 Foundry 中，選擇 harness 僅能於建立代理程式時，無法切換現有代理程式，且不支援自帶模型。在 Copilot Studio 中，同樣須於建立時選擇，但目前文件支援從標準 harness 代理程式建立 harness 代理程式；不支援轉回。別以為兩個平台有相同的遷移選項。Microsoft 不建議在生產工作負載中使用 Foundry harness 預覽版本。

### 我該怎麼選？

> Q: 我的代理程式在 Teams 或 Outlook 中，我希望由 Microsoft 來管理所有流程。
>
> A: 選擇一個使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> Q: 我想要 Azure 上最高速且受管控的代理程式。
>
> A: 從 Foundry 的提示代理程式開始。

> Q: 我的提示代理程式需要多步驟的檔案、工具及技能作業，預覽版也沒問題。
>
> A: 考慮使用帶有 Microsoft Copilot harness 的提示代理程式（預覽）。

> Q: 我需要自己的框架、狀態、中介軟體或多代理程式編排。
>
> A: 選擇一個由 Foundry 託管的代理程式。

> Q: 我需要自己的模型和編排，但使用者是透過 Microsoft 365 Copilot 與代理程式互動的。
>
> A: 選擇自訂引擎代理程式。

經驗法則：**想讓 Microsoft 管理智慧中樞？選宣告式或提示代理程式。需要自主管理智慧中樞？選自訂引擎或託管代理程式。**這裡的「智慧中樞」指的是編排，而不僅是模型選擇。

### 知識檢核

**1. Microsoft Copilot harness 是一種新的代理程式類型嗎？**

<details>
<summary>答案</summary>

不是。它是一種執行時選擇；Foundry 的提示代理程式仍然是提示代理程式。
</details>

**2. 哪種 Foundry 代理程式類型會部署 Microsoft Agent Framework 程式碼？**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪種 Microsoft 365 代理程式類型使用 Copilot 自身的編排器？**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我能否直接整合現有 Azure 生態系統工具，還是需要獨立解決方案？


答案是肯定的，您可以將現有的 Azure 生態系統工具直接與 Microsoft Foundry Agent Service 整合，特別是因為它是為了與其他 Azure 服務無縫協作而建構的。您例如可以整合 Bing、Azure AI 搜尋和 Azure Functions。與 Microsoft Foundry 也有深度整合。

Microsoft Agent Framework 也可透過 `FoundryChatClient` 和 Azure 身分識別整合 Azure 服務，讓您能直接從代理工具呼叫 Azure 服務。

## 範例程式碼

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI Agent Framework 有更多問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流，參加辦公時間，並獲得您的 AI Agent 問題解答。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概觀</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理與自訂引擎代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概觀</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">將 Microsoft Copilot harness 用於提示代理程式（預覽）</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry 中的 Microsoft Copilot harness 發表（2026 年 10 月 28 日）</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio 中的 Microsoft Copilot harness（預覽）</a>

## 前一課程

[AI Agent 與代理使用案例介紹](../01-intro-to-ai-agents/README.md)

## 下一課程

[理解 Agentic 設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->