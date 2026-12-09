[![探索 AI 智能代理框架](../../../translated_images/zh-MO/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(點擊上方圖片觀看本課影片)_

# 探索 AI 智能代理框架

AI 智能代理框架是旨在簡化 AI 智能代理建立、部署和管理的軟件平台。這些框架為開發者提供預先建構的組件、抽象層和工具，簡化複雜 AI 系統的開發流程。

這些框架為 AI 智能代理開發中的常見挑戰提供標準化方法，讓開發者專注於應用程式的獨特之處。它們亦能提升建構 AI 系統的可擴展性、易用性和效率。

## 簡介 

本課將涵蓋：

- 甚麼是 AI 智能代理框架？它們能讓開發者做到甚麼？
- 團隊如何利用這些框架快速製作原型、迭代和改善智能代理的能力？
- Microsoft 建立的框架和工具有甚麼分別 (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 和 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接整合現有的 Azure 生態系統工具，還是需要獨立的解決方案？
- 甚麼是 Microsoft Foundry Agent Service？它對我有甚麼幫助？
- 哪些 Microsoft 智能代理類型符合你的需求？Microsoft Copilot 執行框架 (預覽版) 如何改變執行環境？

## 學習目標

本課旨在幫助你了解：

- AI 智能代理框架在 AI 開發中的作用。
- 如何利用 AI 智能代理框架建構智能代理。
- AI 智能代理框架提供的主要能力。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 之間的分別。
- 如何根據協調和執行環境的管理者選擇 Microsoft 智能代理類型，並區分智能代理類型與 Microsoft Copilot 執行框架 (預覽版).

## 甚麼是 AI 智能代理框架？它們能讓開發者做到甚麼？

傳統 AI 框架可幫助你將 AI 整合到應用程式中，並透過以下方式改善應用程式：

- <strong>個人化</strong>: AI 可以分析用戶行為和偏好，提供個人化推薦、內容和體驗。
例子：Netflix 等串流服務利用 AI 根據觀看記錄推薦電影和節目，提高用戶參與度和滿意度。
- <strong>自動化與效率</strong>: AI 可以自動執行重複性工作、簡化工作流程並提高營運效率。
例子：客戶服務應用程式利用 AI 聊天機械人處理常見查詢，縮短回應時間，讓客服人員有更多時間處理較複雜的問題。
- <strong>提升用戶體驗</strong>: AI 可以提供語音識別、自然語言處理和預測文字等智能功能，改善整體用戶體驗。
例子：Siri 和 Google Assistant 等虛擬助理利用 AI 理解和回應語音指令，讓用戶更輕鬆地操作裝置。

### 這些聽起來都很好，那麼為甚麼還需要 AI 智能代理框架？

AI 智能代理框架不只是一般的 AI 框架。它們旨在建立能與用戶、其他智能代理及環境互動，以達成特定目標的智能代理。這些智能代理可以自主行動、作出決策並適應不斷變化的條件。以下是 AI 智能代理框架提供的一些主要能力：

- <strong>智能代理協作與協調</strong>: 建立多個能共同工作、溝通和協調的 AI 智能代理，以解決複雜任務。
- <strong>任務自動化與管理</strong>: 提供機制，以自動執行多步驟工作流程、委派任務，以及在智能代理之間動態管理任務。
- <strong>情境理解與適應</strong>: 讓智能代理能夠理解情境、適應變化的環境，並根據即時資訊作出決策。

總括而言，智能代理讓你做到更多，將自動化提升至另一個層次，並建立能夠適應環境和從中學習的更智能系統。

## 如何快速製作原型、迭代和改善智能代理的能力？

這個領域發展迅速，但大多數 AI 智能代理框架都有一些共通之處，可以幫助你快速製作原型和迭代，包括模組化組件、協作工具和即時學習。以下會逐一介紹：

- <strong>使用模組化組件</strong>: AI SDK 提供預先建構的組件，例如 AI 和記憶連接器、使用自然語言或程式碼外掛的函式呼叫、提示範本等。
- <strong>善用協作工具</strong>: 為智能代理設計特定角色和任務，讓它們能測試和完善協作工作流程。
- <strong>即時學習</strong>: 實作回饋循環，讓智能代理從互動中學習並動態調整行為。

### 使用模組化組件

Microsoft Agent Framework 等 SDK 提供預先建構的組件，例如 AI 連接器、工具定義和智能代理管理功能。

<strong>團隊如何使用這些組件</strong>: 團隊可以快速組合這些組件來建立可運作的原型，無須從零開始，從而快速試驗和迭代。

<strong>實際運作方式</strong>: 你可以使用預先建構的剖析器從用戶輸入中擷取資訊、使用記憶模組儲存和擷取資料，以及使用提示產生器與用戶互動，而無須從零建立這些組件。

<strong>程式碼範例</strong>. 以下範例展示如何將 Microsoft Agent Framework 與 `FoundryChatClient` 配合使用，讓模型透過工具呼叫回應用戶輸入：

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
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
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

這個範例展示了如何利用預先建構的剖析器，從用戶輸入中擷取關鍵資訊，例如航班預訂請求的出發地、目的地和日期。這種模組化方法讓你可以專注於高層次的邏輯。

### 善用協作工具

Microsoft Agent Framework 等框架有助建立能夠共同工作的多個智能代理。

<strong>團隊如何使用這些工具</strong>: 團隊可以為智能代理設計特定角色和任務，讓它們測試和完善協作工作流程，並提高整體系統效率。

<strong>實際運作方式</strong>: 你可以建立一個智能代理團隊，讓每個代理負責資料擷取、分析或決策等專門職能。這些智能代理可以溝通和分享資訊，以達成回答用戶查詢或完成任務等共同目標。

**程式碼範例 (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

上述程式碼展示了如何建立一項由多個智能代理共同分析資料的任務。每個智能代理執行特定職能，並透過協調各代理來完成任務，以達到預期結果。建立具有專門角色的專用智能代理，可以提高任務效率和效能。

### 即時學習

進階框架提供即時理解情境和適應變化的能力。

<strong>團隊如何運用這些能力</strong>: 團隊可以實作回饋循環，讓智能代理從互動中學習並動態調整行為，持續改善和完善其能力。

<strong>實際運作方式</strong>: 智能代理可以分析用戶回饋、環境資料和任務結果，以更新知識庫、調整決策演算法，並隨時間提升效能。這種迭代學習過程讓智能代理能夠適應不斷變化的條件和用戶偏好，提升整體系統效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 有甚麼分別？

比較這些方案的方法有很多，以下從設計、能力和目標使用場景來看看一些主要分別：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用於建構智能代理和多智能代理工作流程的 SDK。 `FoundryChatClient` 將你的應用程式連接至 Foundry 專案中的模型部署；它不會建立或發佈由 Foundry 管理的智能代理。程式碼和工具在呼叫程序中執行，而 Azure 身分識別提供無金鑰存取。

<strong>使用場景</strong>: 建構可供正式環境使用、支援工具使用和多步驟工作流程的 AI 智能代理，以及企業整合場景。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>智能代理</strong>. `FoundryChatClient` 是模型用戶端。呼叫 `provider.as_agent()` 會在你的應用程式中建立一個 Agent Framework 智能代理，並設定名稱、指令和工具。該智能代理可以：
  - <strong>處理用戶訊息</strong> 並使用 Foundry 專案中的模型部署產生回應。
  - <strong>呼叫工具</strong> 根據對話情境自動呼叫。
  - <strong>延續對話</strong> 當你的應用程式重用同一個對話執行緒時。

  以下程式碼片段展示如何建立智能代理：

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- <strong>工具</strong>. 框架支援將工具定義為 Python 函式，讓智能代理自動呼叫。工具在建立智能代理時註冊：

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

- <strong>多智能代理協調</strong>. 你可以建立多個具有不同專長的智能代理，並協調它們的工作：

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

- **Azure 身分識別整合**. 框架使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 進行安全的無金鑰驗證，無須直接管理 API 金鑰。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (前稱 Azure AI Agent Service) 是一個用於建構、部署和擴展智能代理的受管理平台。它支援提示智能代理、語音提示智能代理和託管智能代理，並提供 Microsoft Foundry 支援的模型和工具。

Foundry 提供身分識別、擴展和可觀察性功能。你選擇的智能代理類型決定由 Foundry 管理協調流程，還是執行你自己的智能代理程式碼。

主要的 Python 筆記本會在你的核心中執行智能代理，並向專案的 Responses API 傳送請求。若要改為在 Foundry 中執行智能代理，請建立受管理的提示智能代理，或將框架程式碼部署為託管智能代理。

### 建立受管理的提示智能代理

與 `provider.as_agent()`, `project.agents.create_version()` 不同，這會在你的專案中儲存具版本管理的定義。本範例使用以下來源的設定： [課程設定](../00-course-setup/README.md)。它在同一段對話中向菜單助理提出兩個問題，然後移除對話及其建立的版本。

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### 使用 Microsoft Copilot 執行框架建立提示智能代理 (預覽版)

此執行框架是供 <strong>新提示智能代理</strong>, 使用的選用執行環境，而非另一種智能代理類型。完成 [執行框架建立及呼叫範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 前，請先完成 [課程設定](../00-course-setup/README.md)，然後從儲存庫根目錄執行該範例。它使用以下位置的專案端點和模型部署： `.env`，建立一個名稱獨特的提示智能代理，透過智能代理範圍的 Responses 用戶端呼叫它，然後刪除對話和智能代理。

範例要求執行框架在其隔離工作區中建立並讀取虛構行程。內建工作區工具預設啟用，但模型和工具的可用性取決於專案區域及服務政策。專案需要 **Foundry User**, 角色，模型亦必須在支援此執行框架的區域中支援推理和工具呼叫。預覽功能可能會變更，Microsoft 不建議在正式環境使用 Foundry 執行框架預覽版。此執行框架需要明確的對話和智能代理範圍的端點；不要將其替換為專案層級的 Responses 端點或 `previous_response_id`.

### 部署託管智能代理

託管智能代理會在 Foundry 中執行你的框架程式碼。與上述提示智能代理範例不同，此方法會封裝並部署應用程式程式碼，並需要 **Foundry Project Manager** 角色、相容的專案/模型，以及 Application Insights 等託管智能代理先決條件。請參閱 [託管智能代理快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其中的 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ，了解目前端到端的建立、部署、呼叫和清理工作流程。

現有的 [第 14 課 LangGraph Responses 主機](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 示範了框架程式碼如何在本機提供 Responses 協定服務；它本身並非 Foundry 部署。請參閱 [第 16 課](../16-deploying-scalable-agents/README.md) 了解正式環境部署模式。

### 核心概念

- <strong>智能代理版本</strong>: 儲存在 Foundry 中的模型、指令和工具。按名稱參照智能代理，服務便可在每個回合使用該定義。
- <strong>對話</strong>: 兩次呼叫共用的服務端歷史記錄。重用其 ID 讓菜單助理能理解「它」所指的內容。
- <strong>回應</strong>: 單個回合的結果，可包括文字和工具呼叫。讀取 `output_text` 以取得文字答案。

請參閱 [Microsoft Foundry 提示智能代理快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ，了解服務生命週期及其他語言的範例。

<strong>使用場景</strong>: Microsoft Foundry Agent Service 專為需要安全、可擴展及靈活部署 AI 智能代理的企業應用程式而設。

## 這些方案有甚麼分別？
 
它們聽起來確實有重疊之處，但在設計、能力和目標使用場景方面有一些主要分別：
 
- **Microsoft Agent Framework (MAF)**: 這是用於建構 AI 智能代理、可供正式環境使用的 SDK。它提供精簡的 API，以建立支援工具呼叫、對話管理和 Azure 身分識別整合的智能代理。
- **Microsoft Foundry Agent Service**: 這是 Microsoft Foundry 中的智能代理平台和部署服務。它提供與 Azure OpenAI、Azure AI Search、Bing Search 和程式碼執行等服務的內建連接功能。
 
仍然不確定應該選擇哪一個？

### 使用場景
 
以下透過一些常見使用場景，幫助你作出選擇：
 
> 問：我正在建構正式環境使用的 AI 智能代理應用程式，希望快速開始。
>

>答：Microsoft Agent Framework 是一個很好的選擇。它透過 `FoundryChatClient` 提供簡單、符合 Python 風格的 API，讓你只需幾行程式碼便可定義具備工具和指令的智能代理。

>問：我需要企業級部署，並整合 Azure 的搜尋和程式碼執行等功能。
>
> A：Microsoft Foundry Agent Service 最適合。這是一項平台服務，提供多個模型、Azure AI Search、Bing Search 和 Azure Functions 的內置功能。它讓您可以輕鬆地在 Foundry Portal 建立代理程式，並大規模部署。
 
> 問：我還是不明白，直接給我一個選擇吧
>
> 答：先使用 Microsoft Agent Framework 建立代理程式，然後在需要於正式環境部署並擴展時，使用 Microsoft Foundry Agent Service。這種做法讓您可以快速反覆改進代理程式邏輯，同時有清晰的企業級部署途徑。
 
讓我們用表格總結主要差異：

| 框架 | 重點 | 核心概念 | 使用案例 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 精簡的代理程式 SDK，支援工具呼叫 | 代理程式、工具、Azure Identity | 建立 AI 代理程式、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 靈活的模型、企業級安全性、程式碼產生、工具呼叫 | 模組化、協作、流程協調 | 安全、可擴展且靈活的 AI 代理程式部署 |

## Microsoft 代理程式類型概覽

Microsoft 按平台分類代理程式，因此同一個詞可以代表不同的選擇。先問一個問題： **由誰負責協調和執行階段——Microsoft 還是您?** 協調是指決定接下來要做甚麼：呼叫模型、使用工具，或委派工作。執行階段則是執行這些步驟的環境。

請將這個問題與第 01 課中按行為分類的代理程式類型分開考慮。以目標為本的旅遊助理可以使用多種不同的 Microsoft 平台。在這裡，您選擇的是如何建置和執行它，而不是改變它的目標。先決定您需要自行負責多少代理程式執行工作，然後比較平台選項。

### Microsoft 365 Copilot

如果您的使用者在 Microsoft 365 Copilot 工作，請選擇擴充 Copilot 自有引擎，還是連接使用自有引擎的代理程式。兩種方法都可以讓代理程式出現在人們工作的地方；重要差異在於由誰控制其模型和協調。

| 類型 | 內容 | 由誰執行 | 使用甚麼來建置 |
| --- | --- | --- | --- |
| 宣告式代理程式 | 將您的指示、知識和動作加入 Copilot 的協調器和模型。沿用 Microsoft 365 的安全性、合規性和負責任 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無需額外託管代理程式。 | Agent Builder 或 Copilot Studio；對於受支援的專業程式碼情境，目前建議使用 Work IQ Dev Tools。 |
| 自訂引擎代理程式 | 讓您為複雜、自主或代理程式對代理程式情境選擇模型、協調、知識和技能。 | 您選擇的引擎在 Copilot 內置協調以外執行。自訂方案需要在 Microsoft 365 以外託管；Copilot Studio 則提供受管理的選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只按代理程式出現在哪個應用程式來作選擇。在 Teams 或 Outlook 中使用代理程式，並不代表它一定是宣告式代理程式。如果您需要在這種體驗背後使用自己的模型和協調，請考慮改用自訂引擎代理程式。使用自訂引擎時，您亦有責任確保方案符合安全性、合規性和負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 提供類似的設定與程式碼選擇。如果指示、模型和工具已能描述您的需求，請選擇提示代理程式。如果您的應用程式需要提供框架和協調，請選擇託管代理程式。

| 類型 | 內容 | 由誰執行 | 適用情況 |
| --- | --- | --- | --- |
| 提示代理程式 | 模型、指示和工具的版本化設定，透過 Responses API 呼叫。 | Foundry 負責協調和執行階段。 | 您想以最快方式開始，無需部署協調程式碼。 |
| 搭配 Microsoft Copilot harness 的提示代理程式 (預覽) | 相同的提示代理程式類型，另可選用受管理的 harness 執行階段。 | Foundry 負責執行 harness 及其隔離工作區。 | 您需要受支援的多步驟檔案、工具或技能操作，並接受預覽版的限制。 |
| 語音式提示代理程式 | 透過 Voice Live 連接的即時語音代理程式。 | Foundry 負責管理語音協調。 | 您需要語音互動，但不想託管語音協調。 |
| 託管代理程式 | 您的程式碼和框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 您負責代理程式邏輯；Foundry 提供端點、身分識別、擴展和可觀測性。 | 您需要自己的框架、狀態、中介軟件或多代理程式協調。這是本課程 Agent Framework 程式碼的部署途徑。 |

呼叫 Foundry 並不代表一定要有已儲存的代理程式。如果您的應用程式會在每次要求中提供模型、指示和工具，便可直接呼叫 Responses API。請將此選項與已儲存的提示代理程式區分開來：代理程式定義位於您的應用程式，而不是版本化的 Foundry 代理程式資源中。

> [!NOTE]
> Foundry 宣告式工作流程 (預覽) 已於 2026 年 12 月 1 日停用。請改用 Microsoft Agent Framework 進行以程式碼為本的協調。此停用安排不影響託管代理程式中的以程式碼為本協調。請參閱 [工作流程遷移指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——一種執行階段，而非新的代理程式類型

Harness 是模型周邊的引擎，負責執行代理程式循環。 **Microsoft Copilot harness (預覽)** 會在執行階段決定下一步、呼叫工具、套用技能、在沙盒中處理檔案，並將工作委派給子代理程式。Microsoft 負責執行這個循環和沙盒；您則提供知識、技能和工具。

**在 Foundry 中 (公開預覽版)**, 於 2026 年 10 月 28 日公布的 harness，是提示代理程式的一種可選執行階段。您的資源仍然是提示代理程式，而且仍透過 Responses API 呼叫。選擇此執行階段不會令您的代理程式變成託管代理程式。

它加入內置檔案系統、殼層、網頁擷取和子代理程式工具，以及受支援的 MCP 工具和以資料夾封裝、可重複使用的技能，當中包含 `SKILL.md`。每個對話都有獨立的沙盒工作區。將這個概念與 [第 12 課的脈絡工程](../12-context-engineering/README.md)連繫起來：技能可為代理程式提供可重複使用的程序和相關脈絡，協助它完成工作。

**在 Copilot Studio 中 (預覽)**, harness 是標準 harness 的替代方案。您可以用自然語言描述代理程式，而不是編寫明確的對話主題。技能取代提示工具，hook 取代主題，並內置程式碼解譯器。記憶 (預覽) 會加入先前互動的脈絡；如要了解相關記憶概念，請參閱 [第 13 課](../13-agent-memory/README.md) 。建置、測試、評估和使用這些代理程式，可能會按用量計費，並消耗 Copilot Credits。

選擇前請先確認預覽版的限制。在 Foundry 中，只能在建立代理程式時選取 harness；之後無法切換現有代理程式，而且不支援自備模型。在 Copilot Studio 中，您同樣要在建立時選擇，但目前文件支援從標準 harness 代理程式建立由 harness 驅動的代理程式；不支援轉回。不要假設兩個平台的遷移選項相同。Microsoft 不建議在正式環境工作負載中使用 Foundry harness 預覽版。

### 我應該選哪一種？

> 問：我的代理程式要在 Teams 或 Outlook 中使用，而且我想由 Microsoft 負責所有工作。
>
> 答：選擇使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> 問：我想在 Azure 中以最快方式取得受管治的代理程式。
>
> 答：先使用 Foundry 提示代理程式。

> 問：我的提示代理程式需要執行多步驟的檔案、工具和技能操作，而且我可以接受預覽版。
>
> 答：考慮使用搭配 Microsoft Copilot harness 的提示代理程式 (預覽).

> 問：我需要自己的框架、狀態、中介軟件或多代理程式協調。
>
> 答：選擇 Foundry 託管代理程式。

> 問：我需要自己的模型和協調，但使用者會在 Microsoft 365 Copilot 中使用代理程式。
>
> 答：選擇自訂引擎代理程式。

經驗法則： **想由 Microsoft 負責代理程式的「大腦」？選擇宣告式或提示代理程式。需要自行掌控「大腦」？選擇自訂引擎或託管代理程式.** 此處的「大腦」指協調，而不只是選擇模型。

### 知識檢查

**1. Microsoft Copilot harness 是新的代理程式類型嗎?**

<details>
<summary>答案</summary>

不是。這是執行階段選項；Foundry 提示代理程式仍然是提示代理程式。
</details>

**2. 哪種 Foundry 代理程式類型可部署 Microsoft Agent Framework 程式碼?**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪種 Microsoft 365 代理程式類型使用 Copilot 自有的協調器?**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我可以直接整合現有的 Azure 生態系統工具，還是需要獨立方案？

答案是可以，您可以直接整合現有的 Azure 生態系統工具，尤其是使用 Microsoft Foundry Agent Service，因為它旨在與其他 Azure 服務無縫協作。例如，您可以整合 Bing、Azure AI Search 和 Azure Functions。它亦與 Microsoft Foundry 深度整合。

Microsoft Agent Framework 亦可透過 `FoundryChatClient` 和 Azure identity 與 Azure 服務整合，讓您可以直接從代理程式工具呼叫 Azure 服務。

## 程式碼範例

如要使用 Foundry 筆記本，請完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。獨立的 Azure OpenAI 筆記本會直接呼叫模型；在該處成功執行，並不能確認您是否有權存取 Foundry 專案。

- 入口網站練習： [在 Microsoft Foundry 中建立代理程式](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [建立並呼叫搭配 Copilot harness 的 Foundry 提示代理程式 (預覽)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署託管的 Agent Framework 代理程式](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI 代理程式框架還有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加答疑時段，並獲得 AI 代理程式問題的解答。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概覽</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理程式與自訂引擎代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概覽</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署託管代理程式</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 託管代理程式範例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">在提示代理程式中使用 Microsoft Copilot harness (預覽)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness 在 Foundry 中的公告 (2026 年 10 月 28 日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio 中的 Microsoft Copilot harness (預覽)</a>

## 上一課

[AI 代理程式簡介及代理程式使用案例](../01-intro-to-ai-agents/README.md)

## 下一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->