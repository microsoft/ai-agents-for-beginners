[![探索 AI 代理程式架構](../../../translated_images/zh-TW/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(點擊上方圖片觀看本課程影片)_

# 探索 AI 代理程式架構

AI 代理程式架構是旨在簡化 AI 代理程式建立、部署與管理的軟體平台。這些架構提供預先建置的元件、抽象層與工具，讓開發人員能更有效率地開發複雜的 AI 系統。

這些架構為 AI 代理程式開發中的常見挑戰提供標準化的解決方式，協助開發人員專注於應用程式的獨特需求。它們能提升建置 AI 系統的擴充性、易用性與效率。

## 簡介 

本課程將涵蓋：

- 什麼是 AI 代理程式架構？它們能讓開發人員做到什麼？
- 團隊如何運用這些架構快速建立原型、反覆改善並提升代理程式的能力？
- Microsoft 建立的架構與工具有何不同？ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 和 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接整合現有的 Azure 生態系統工具，還是需要使用獨立解決方案？
- 什麼是 Microsoft Foundry Agent Service？它能如何幫助我？
- 哪些 Microsoft 代理程式類型符合您的需求？Microsoft Copilot harness (預覽版) 會如何改變執行階段？

## 學習目標

本課程旨在協助您了解：

- AI 代理程式架構在 AI 開發中的角色。
- 如何運用 AI 代理程式架構建置智慧型代理程式。
- AI 代理程式架構所提供的主要功能。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 的差異。
- 如何根據誰負責協調流程與執行階段來選擇 Microsoft 代理程式類型，以及如何區分代理程式類型與 Microsoft Copilot harness (預覽版).

## 什麼是 AI 代理程式架構？它們能讓開發人員做到什麼？

傳統 AI 架構可協助您將 AI 整合至應用程式，並透過以下方式改善應用程式：

- <strong>個人化</strong>: AI 能分析使用者行為與偏好，提供個人化的推薦、內容與體驗。
範例：Netflix 等串流服務會根據觀看記錄，使用 AI 推薦電影與節目，提升使用者參與度與滿意度。
- <strong>自動化與效率</strong>: AI 能將重複性工作自動化、簡化工作流程並提升營運效率。
範例：客服應用程式會使用 AI 聊天機器人處理常見問題，縮短回應時間，並讓真人客服人員能專注處理更複雜的問題。
- <strong>提升使用者體驗</strong>: AI 可透過語音辨識、自然語言處理與預測文字等智慧功能，改善整體使用者體驗。
範例：Siri 和 Google Assistant 等虛擬助理會使用 AI 理解並回應語音指令，讓使用者更輕鬆地與裝置互動。

### 聽起來都很棒，對吧？那為什麼我們還需要 AI 代理程式架構？

AI 代理程式架構不只是 AI 架構。它們旨在建立智慧型代理程式，讓代理程式能與使用者、其他代理程式及環境互動，以達成特定目標。這些代理程式能展現自主行為、做出決策，並因應條件變化。以下來看看 AI 代理程式架構提供的一些主要功能：

- <strong>代理程式協作與協調</strong>: 支援建立多個 AI 代理程式，讓它們能合作、溝通並協調，以解決複雜任務。
- <strong>任務自動化與管理</strong>: 提供機制來自動化多步驟工作流程、委派任務，以及在代理程式之間動態管理任務。
- <strong>脈絡理解與調適</strong>: 讓代理程式具備理解脈絡、因應環境變化，以及根據即時資訊做出決策的能力。

總而言之，代理程式讓您能完成更多工作，將自動化提升至新的層次，並建立更智慧的系統，使其能因應環境變化並從中學習。

## 如何快速建立原型、反覆改善並提升代理程式的能力？

這個領域發展迅速，但大多數 AI 代理程式架構都有一些共通特點，能協助您快速建立原型並反覆改善，包含模組化元件、協作工具與即時學習。讓我們深入了解：

- <strong>使用模組化元件</strong>: AI SDK 提供預先建置的元件，例如 AI 與記憶體連接器、使用自然語言或程式碼外掛進行函式呼叫、提示範本等。
- <strong>善用協作工具</strong>: 為代理程式設計特定角色與任務，讓它們能測試並改善協作工作流程。
- <strong>即時學習</strong>: 實作意見回饋迴圈，讓代理程式從互動中學習並動態調整行為。

### 使用模組化元件

Microsoft Agent Framework 等 SDK 提供預先建置的元件，例如 AI 連接器、工具定義與代理程式管理功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以快速組合這些元件來建立可運作的原型，無須從頭開始，因此能迅速進行實驗與反覆改善。

<strong>實際運作方式</strong>: 您可以使用預先建置的剖析器擷取使用者輸入中的資訊、使用記憶體模組儲存與擷取資料，並使用提示產生器與使用者互動，完全不必從頭建置這些元件。

<strong>程式碼範例</strong>. 讓我們看看如何搭配 Microsoft Agent Framework 使用 `FoundryChatClient` ，透過工具呼叫讓模型回應使用者輸入：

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

從這個範例可以看到，您能運用預先建置的剖析器，從使用者輸入中擷取重要資訊，例如航班訂位要求中的出發地、目的地與日期。這種模組化方法讓您能專注於高階邏輯。

### 善用協作工具

Microsoft Agent Framework 等架構能協助建立多個可共同合作的代理程式。

<strong>團隊如何運用這些元件</strong>: 團隊可以為代理程式設計特定角色與任務，讓它們能測試並改善協作工作流程，進而提升整體系統效率。

<strong>實際運作方式</strong>: 您可以建立一組代理程式，讓每個代理程式負責特定功能，例如資料擷取、分析或決策。這些代理程式能互相溝通並分享資訊，以達成共同目標，例如回答使用者查詢或完成任務。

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

從前面的程式碼可以看到，您能建立一項由多個代理程式共同執行的資料分析任務。每個代理程式負責特定功能，並透過協調代理程式來執行任務，以達成預期結果。透過建立各自具備專業角色的專用代理程式，您可以提升任務效率與效能。

### 即時學習

進階架構提供即時理解脈絡與調適的功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以實作意見回饋迴圈，讓代理程式從互動中學習並動態調整行為，持續改善與精進其能力。

<strong>實際運作方式</strong>: 代理程式可以分析使用者意見回饋、環境資料與任務結果，以更新知識庫、調整決策演算法，並隨時間提升效能。這種反覆學習的流程讓代理程式能因應條件變化與使用者偏好，提升整體系統效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 有何差異？

比較這些方法的方式有很多，以下從設計、功能與目標使用情境來看看一些主要差異：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用於建置代理程式與多代理程式工作流程的 SDK。 `FoundryChatClient` 會將您的應用程式連線至 Foundry 專案中的模型部署；它不會建立或發佈由 Foundry 管理的代理程式。程式碼與工具會在呼叫端程序中執行，而 Azure 身分識別則提供無金鑰存取。

<strong>使用情境</strong>: 建置可投入正式環境的 AI 代理程式，支援工具使用、多步驟工作流程與企業整合情境。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>代理程式</strong>. `FoundryChatClient` 是模型用戶端。呼叫 `provider.as_agent()` 會在您的應用程式中建立 Agent Framework 代理程式，並設定名稱、指示與工具。代理程式可以：
  - <strong>處理使用者訊息</strong> 並使用 Foundry 專案中的模型部署產生回應。
  - <strong>呼叫工具</strong> 根據對話脈絡自動呼叫。
  - <strong>繼續對話</strong> 只要您的應用程式重複使用相同的執行緒即可。

  以下程式碼片段示範如何建立代理程式：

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

- <strong>工具</strong>. 此架構支援將 Python 函式定義為工具，讓代理程式能自動呼叫。建立代理程式時會註冊工具：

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

- <strong>多代理程式協調</strong>. 您可以建立多個專長各異的代理程式，並協調它們的工作：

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

- **Azure 身分識別整合**. 此架構使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 進行安全的無金鑰驗證，無須直接管理 API 金鑰。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (前身為 Azure AI Agent Service) 是用於建置、部署及擴展代理程式的受控平台。它支援提示代理程式、語音提示代理程式與託管代理程式，並提供 Microsoft Foundry 支援的模型與工具。

Foundry 提供身分識別、擴展與可觀測性。您選擇的代理程式類型會決定由 Foundry 管理協調流程，還是執行您自己的代理程式程式碼。

主要的 Python 筆記本會在您的核心中執行代理程式，並向專案的 Responses API 傳送要求。若要改為在 Foundry 中執行代理程式，請建立受控提示代理程式，或將您的架構程式碼部署為託管代理程式。

### 建立受控提示代理程式

不同於 `provider.as_agent()`, `project.agents.create_version()` 會在您的專案中儲存具版本控管的定義。此範例使用來自 [課程設定](../00-course-setup/README.md)的組態。它會在同一段對話中向菜單助理提出兩個問題，接著刪除建立的對話與版本。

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

### 使用 Microsoft Copilot harness 建立提示代理程式 (預覽版)

harness 是一種適用於 <strong>新提示代理程式</strong>, 的選用執行階段，並非另一種代理程式類型。完成 [harness 建立與叫用範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 後，請從存放庫根目錄執行此範例 [課程設定](../00-course-setup/README.md)。此範例會使用專案端點與模型部署 `.env`，建立名稱唯一的提示代理程式，透過代理程式範圍的 Responses 用戶端叫用它，接著刪除對話與代理程式。

此範例會要求 harness 在其隔離的工作區中建立並讀取虛構的行程。內建工作區工具預設為啟用，但模型與工具是否可用，取決於專案區域與服務原則。專案需要具備 **Foundry 使用者**, 角色，而模型必須支援推理與工具呼叫，且所在區域須支援 harness。預覽功能可能會變更，Microsoft 不建議在正式環境中使用 Foundry harness 預覽版。harness 需要明確指定對話與代理程式範圍的端點；請勿將其替換為專案層級的 Responses 端點或 `previous_response_id`.

### 部署託管代理程式

託管代理程式會在 Foundry 中執行您的架構程式碼。與上方的提示代理程式範例不同，此方式會封裝並部署應用程式程式碼，並需要 **Foundry 專案管理員** 角色、相容的專案/模型，以及 Application Insights 等託管代理程式必要條件。請參閱 [託管代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) 了解最新的端對端建立、部署、叫用與清理流程。

現有的 [第 14 課 LangGraph Responses 主機](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 示範架構程式碼如何在本機提供 Responses 通訊協定服務；這本身並不代表已部署至 Foundry。請參閱 [第 16 課](../16-deploying-scalable-agents/README.md) 了解正式環境的部署模式。

### 核心概念

- <strong>代理程式版本</strong>: 儲存在 Foundry 中的模型、指示與工具。以名稱參照代理程式，服務就會在每個回合使用該定義。
- <strong>對話</strong>: 服務端的歷程記錄，由兩次呼叫共用。重複使用其 ID，菜單助理就能理解「它」指的是什麼。
- <strong>回應</strong>: 單一回合的結果，可能包含文字與工具呼叫。讀取 `output_text` 以取得文字答案。

請參閱 [Microsoft Foundry 提示代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) 了解服務生命週期及其他語言的範例。

<strong>使用情境</strong>: Microsoft Foundry Agent Service 專為需要安全、可擴展且靈活部署 AI 代理程式的企業應用程式而設計。

## 這些方法有何不同？
 
它們看起來確實有重疊之處，但在設計、功能與目標使用情境方面仍有一些主要差異：
 
- **Microsoft Agent Framework (MAF)**: 是用於建置 AI 代理程式、可投入正式環境的 SDK。它提供簡化的 API，可建立支援工具呼叫、對話管理與 Azure 身分識別整合的代理程式。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中供代理程式使用的平台與部署服務。它內建與 Azure OpenAI、Azure AI Search、Bing Search 和程式碼執行等服務的連線功能。
 
還不確定要選哪一個嗎？

### 使用情境
 
以下來看看一些常見的使用情境，或許能協助您做出選擇：
 
> 問：我正在建置正式環境的 AI 代理程式應用程式，並希望快速上手
>

>答：Microsoft Agent Framework 是很好的選擇。它透過 `FoundryChatClient` 提供簡單且符合 Python 慣例的 API，讓您只需幾行程式碼即可定義具備工具與指示的代理程式。

>問：我需要具備企業級部署能力，並整合 Search 與程式碼執行等 Azure 服務
>
> 答：Microsoft Foundry Agent Service 最適合。這是一項平台服務，提供多個模型、Azure AI Search、Bing Search 和 Azure Functions 的內建功能。您可以輕鬆在 Foundry Portal 中建置代理程式，並大規模部署。
 
> 問：我還是搞不清楚，直接給我一個選項吧
>
> 答：先使用 Microsoft Agent Framework 建置代理程式，接著在需要於正式環境中部署並擴展時，使用 Microsoft Foundry Agent Service。這種做法讓您能快速反覆調整代理程式邏輯，同時也能明確規劃企業級部署的途徑。
 
以下用表格總結主要差異：

| 架構 | 重點 | 核心概念 | 使用案例 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 精簡的代理程式 SDK，支援工具呼叫 | 代理程式、工具、Azure Identity | 建置 AI 代理程式、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 彈性的模型、企業級安全性、程式碼產生、工具呼叫 | 模組化、協作、流程協調 | 安全、可擴展且彈性的 AI 代理程式部署 |

## Microsoft 代理程式類型概覽

Microsoft 依平台分類代理程式，因此同一個詞可能代表不同的選擇。先問一個問題：**誰負責管理協調流程和執行階段 — Microsoft 還是您？** 協調流程是指決定接下來要做什麼：呼叫模型、使用工具，或委派工作。執行階段則是執行這些步驟的環境。

請將這個問題與第 01 課中依行為分類的代理程式類型區分開來。目標導向的旅遊助理可以使用多種不同的 Microsoft 平台。在這裡，您要選擇如何建置和執行代理程式，而不是改變它的目標。先決定您需要負責管理多少代理程式執行工作，再比較各平台選項。

### Microsoft 365 Copilot

如果使用者在 Microsoft 365 Copilot 中工作，您可以選擇擴充 Copilot 自己的引擎，或連接使用自身引擎的代理程式。這兩種做法都能讓代理程式出現在使用者工作的地方；重要的差異在於誰控制其模型和協調流程。

| 類型 | 說明 | 執行者 | 使用工具建置 |
| --- | --- | --- | --- |
| 宣告式代理程式 | 將您的指示、知識和動作加入 Copilot 的協調器和模型。遵循 Microsoft 365 的安全性、合規性和負責任 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無需額外託管代理程式。 | Agent Builder 或 Copilot Studio；對於支援的專業程式碼情境，目前建議使用 Work IQ Dev Tools。 |
| 自訂引擎代理程式 | 讓您為複雜、自主或代理程式對代理程式的情境選擇模型、協調流程、知識和技能。 | 您選擇的引擎在 Copilot 內建協調流程之外執行。自訂解決方案必須在 Microsoft 365 之外託管；Copilot Studio 提供受控選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只根據代理程式出現在哪個應用程式來選擇。在 Teams 或 Outlook 中提供體驗，並不代表它一定是宣告式代理程式。如果您需要在該體驗背後使用自己的模型和協調流程，請考慮改用自訂引擎代理程式。使用自訂引擎時，您也必須負責確保解決方案符合其安全性、合規性和負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 提供類似的設定與程式碼選擇。如果指示、模型和工具足以描述您的需求，請選擇提示代理程式。如果您的應用程式需要提供架構和協調流程，請選擇託管代理程式。

| 類型 | 說明 | 執行者 | 適用時機 |
| --- | --- | --- | --- |
| 提示代理程式 | 具備版本控制的模型、指示和工具組態，透過 Responses API 呼叫。 | Foundry 負責執行協調流程和執行階段。 | 您希望以最快的方式開始，且無需部署協調流程程式碼。 |
| 搭配 Microsoft Copilot harness 的提示代理程式（預覽） | 相同的提示代理程式類型，並可選擇使用受控的 harness 執行階段。 | Foundry 負責執行 harness 及其隔離工作區。 | 您需要受支援的多步驟檔案、工具或技能工作流程，且能接受預覽版限制。 |
| 語音提示代理程式 | 透過 Voice Live 連線的即時語音代理程式。 | Foundry 負責管理語音協調流程。 | 您需要語音互動，且不想託管語音協調流程。 |
| 託管代理程式 | 您的程式碼和架構（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 您負責代理程式邏輯；Foundry 提供端點、身分識別、擴展和可觀測性。 | 您需要自己的架構、狀態、中介軟體或多代理程式協調流程。這是本課程 Agent Framework 程式碼的部署途徑。 |

呼叫 Foundry 不一定要有已儲存的代理程式。如果您的應用程式在每次要求中提供模型、指示和工具，可以直接呼叫 Responses API。請將此選項與已儲存的提示代理程式區分開來：代理程式定義位於您的應用程式中，而不是具備版本控制的 Foundry 代理程式資源中。

> [!NOTE]
> Foundry 宣告式工作流程（預覽）已於 2026 年 12 月 1 日淘汰。請改用 Microsoft Agent Framework 進行以程式碼為基礎的協調流程。此次淘汰不影響託管代理程式中的程式碼協調流程。請參閱[工作流程移轉指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)。

### Microsoft Copilot harness — 執行階段，而非新的代理程式類型

Harness 是模型周圍的引擎，負責執行代理程式循環。<strong>Microsoft Copilot harness（預覽）</strong>會在執行階段決定下一個步驟、呼叫工具、套用技能、在沙箱中處理檔案，以及將工作委派給子代理程式。Microsoft 負責執行循環和沙箱；您則提供知識、技能和工具。

**在 Foundry 中（公開預覽）**，此 harness 是提示代理程式的選用執行階段，並於 2026 年 10 月 28 日公布。您的資源仍是提示代理程式，且仍透過 Responses API 呼叫。選擇此執行階段不會讓您的代理程式變成託管代理程式。

除了支援的 MCP 工具和以資料夾打包、包含 `SKILL.md` 的可重複使用技能外，它還內建檔案系統、殼層、網頁擷取和子代理程式工具。每個對話都會取得個別的沙箱工作區。請將這個概念與[第 12 課的內容工程](../12-context-engineering/README.md)連結起來：技能可為代理程式提供可重複使用的程序和支援其工作的脈絡。

**在 Copilot Studio 中（預覽）**，此 harness 是標準 harness 的替代選項。您可以使用自然語言描述代理程式，而不是撰寫明確的對話主題。技能取代提示工具，hooks 取代主題，且內建程式碼解譯器。記憶體（預覽）會加入先前互動的脈絡；請參閱[第 13 課](../13-agent-memory/README.md)，了解基礎記憶體概念。建置、測試、評估和使用這些代理程式，可能會透過依使用量計費的方式消耗 Copilot Credits。

選擇前請確認預覽版的限制。在 Foundry 中，只能在建立代理程式時選擇 harness；您無法切換現有代理程式，且不支援自備模型。在 Copilot Studio 中，您也必須在建立時選擇，但目前文件支援從標準 harness 代理程式建立由 harness 驅動的代理程式；不支援切換回去。請勿假設兩個平台具有相同的移轉選項。Microsoft 不建議在正式環境工作負載中使用 Foundry harness 預覽版。

### 我該選擇哪一個？

> 問：我的代理程式會在 Teams 或 Outlook 中使用，而且我希望 Microsoft 負責執行所有工作。
>
> 答：選擇使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> 問：我想在 Azure 中以最快的方式部署受治理的代理程式。
>
> 答：從 Foundry 提示代理程式開始。

> 問：我的提示代理程式需要執行多步驟的檔案、工具和技能工作流程，而且我可以接受預覽版。
>
> 答：考慮使用搭配 Microsoft Copilot harness 的提示代理程式（預覽）。

> 問：我需要自己的架構、狀態、中介軟體或多代理程式協調流程。
>
> 答：選擇 Foundry 託管代理程式。

> 問：我需要自己的模型和協調流程，但使用者會在 Microsoft 365 Copilot 中使用代理程式。
>
> 答：選擇自訂引擎代理程式。

經驗法則：**想讓 Microsoft 執行核心引擎？選擇宣告式代理程式或提示代理程式。需要自行管理核心引擎？選擇自訂引擎代理程式或託管代理程式。** 在此，「核心引擎」指的是協調流程，而不只是模型選擇。

### 知識測驗

**1. Microsoft Copilot harness 是新的代理程式類型嗎？**

<details>
<summary>答案</summary>

不是。它是執行階段選項；Foundry 提示代理程式仍然是提示代理程式。
</details>

**2. 哪一種 Foundry 代理程式類型會部署 Microsoft Agent Framework 程式碼？**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪一種 Microsoft 365 代理程式類型會使用 Copilot 自己的協調器？**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我可以直接整合現有的 Azure 生態系統工具，還是需要使用獨立解決方案？

答案是可以，您可以直接將現有的 Azure 生態系統工具與 Microsoft Foundry Agent Service 整合，尤其是它的設計就是為了與其他 Azure 服務順暢搭配。例如，您可以整合 Bing、Azure AI Search 和 Azure Functions。它也與 Microsoft Foundry 深度整合。

Microsoft Agent Framework 也會透過 `FoundryChatClient` 和 Azure identity 與 Azure 服務整合，讓您能直接從代理程式工具呼叫 Azure 服務。

## 範例程式碼

使用 Foundry 筆記本前，請完成[課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。另一個 Azure OpenAI 筆記本會直接呼叫模型；在該筆記本中成功執行，並不代表您具備 Foundry 專案的存取權。

- 入口網站練習：[在 Microsoft Foundry 中建立代理程式](./azure-ai-foundry-agent-creation.md)
- Python：[Agent Framework（Microsoft Foundry）](./code_samples/02-python-agent-framework.ipynb)
- Python：[使用 Copilot harness 建立並呼叫 Foundry 提示代理程式（預覽）](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python：[部署託管的 Agent Framework 代理程式](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python：[Agent Framework（Azure OpenAI Responses API）](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET：[Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI 代理程式架構還有更多疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並獲得 AI 代理程式相關問題的解答。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概觀</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理程式和自訂引擎代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概觀</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署託管代理程式</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 託管代理程式範例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">搭配提示代理程式使用 Microsoft Copilot harness（預覽）</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness 在 Foundry 中的公告（2026 年 10 月 28 日）</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio 中的 Microsoft Copilot harness（預覽）</a>

## 上一課

[AI 代理程式和代理程式使用案例簡介](../01-intro-to-ai-agents/README.md)

## 下一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->