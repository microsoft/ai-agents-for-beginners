[![探索 AI 代理程式架構](../../../translated_images/zh-TW/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(點擊上方圖片觀看本課程影片)_

# 探索 AI 代理程式架構

AI 代理程式架構是旨在簡化 AI 代理程式建立、部署與管理的軟體平台。這些架構提供預先建置的元件、抽象化功能與工具，讓開發人員能更有效率地開發複雜的 AI 系統。

這些架構為 AI 代理程式開發中的常見挑戰提供標準化的解決方式，讓開發人員能專注於應用程式的獨特需求。它們有助於提升建置 AI 系統的擴充性、易用性與效率。

## 簡介 

本課程將涵蓋：

- 什麼是 AI 代理程式架構？它們能讓開發人員做到什麼？
- 團隊如何運用這些架構，快速製作原型、反覆改進並提升代理程式的能力？
- Microsoft 建立的架構與工具有什麼不同，包含 (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 和 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接整合現有的 Azure 生態系統工具，還是需要獨立的解決方案？
- 什麼是 Microsoft Foundry Agent Service？它如何協助我？
- 哪些 Microsoft 代理程式類型符合您的需求？Microsoft Copilot harness 的 (預覽版) 會如何改變執行階段？

## 學習目標

本課程的目標是協助您了解：

- AI 代理程式架構在 AI 開發中的角色。
- 如何運用 AI 代理程式架構來建置智慧型代理程式。
- AI 代理程式架構所提供的主要功能。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 之間的差異。
- 如何依據誰負責協調和執行階段來選擇 Microsoft 代理程式類型，並區分代理程式類型與 Microsoft Copilot harness (預覽版).

## 什麼是 AI 代理程式架構？它們能讓開發人員做到什麼？

傳統 AI 架構可以協助您將 AI 整合至應用程式，並透過以下方式改善應用程式：

- <strong>個人化</strong>: AI 可以分析使用者行為與偏好，提供個人化的推薦、內容和體驗。
範例：Netflix 等串流服務會根據觀看紀錄推薦電影和節目，藉此提升使用者參與度與滿意度。
- <strong>自動化與效率</strong>: AI 可以將重複性工作自動化、簡化工作流程，並提升營運效率。
範例：客戶服務應用程式會使用 AI 聊天機器人處理常見問題，縮短回應時間，並讓真人客服人員能專注處理較複雜的問題。
- <strong>提升使用者體驗</strong>: AI 可以透過語音辨識、自然語言處理和預測文字等智慧功能，改善整體使用者體驗。
範例：Siri 和 Google Assistant 等虛擬助理會運用 AI 理解並回應語音指令，讓使用者更容易與裝置互動。

### 這些聽起來都很棒，對吧？那麼為什麼我們需要 AI 代理程式架構？

AI 代理程式架構不只是 AI 架構。它們旨在協助建立智慧型代理程式，讓代理程式能與使用者、其他代理程式及環境互動，以達成特定目標。這些代理程式可以展現自主行為、做出決策，並適應不斷變化的條件。以下來看看 AI 代理程式架構所提供的一些主要功能：

- <strong>代理程式協作與協調</strong>: 支援建立多個能共同合作、互相溝通和協調，以解決複雜工作的 AI 代理程式。
- <strong>工作自動化與管理</strong>: 提供機制，讓代理程式能自動執行多步驟工作流程、委派工作並動態管理工作。
- <strong>情境理解與調適</strong>: 讓代理程式具備理解情境、適應環境變化，以及根據即時資訊做出決策的能力。

總而言之，代理程式能讓您完成更多工作，將自動化提升到新的層次，並建立更智慧的系統，使其能適應環境並從中學習。

## 如何快速製作原型、反覆改進並提升代理程式的能力？

這個領域發展迅速，但大多數 AI 代理程式架構都有一些共通之處，可協助您快速製作原型並反覆改進，例如模組化元件、協作工具和即時學習。讓我們深入了解：

- <strong>使用模組化元件</strong>: AI SDK 提供預先建置的元件，例如 AI 和記憶體連接器、以自然語言或程式碼外掛程式進行的函式呼叫、提示範本等。
- <strong>運用協作工具</strong>: 為代理程式設計特定角色和工作，讓它們能測試並改善協作工作流程。
- <strong>即時學習</strong>: 實作回饋迴圈，讓代理程式從互動中學習並動態調整行為。

### 使用模組化元件

Microsoft Agent Framework 等 SDK 提供預先建置的元件，例如 AI 連接器、工具定義和代理程式管理功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以快速組合這些元件，建立可運作的原型，不必從頭開始，因此能迅速進行實驗和反覆改進。

<strong>實際運作方式</strong>: 您可以使用預先建置的剖析器，從使用者輸入中擷取資訊；使用記憶體模組儲存和擷取資料；並使用提示產生器與使用者互動，而不必從頭建置這些元件。

<strong>程式碼範例</strong>. 來看看如何在 Microsoft Agent Framework 中使用 `FoundryChatClient` ，讓模型透過工具呼叫回應使用者輸入：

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

從這個範例可以看出，您可以運用預先建置的剖析器，從使用者輸入中擷取關鍵資訊，例如航班預訂要求中的出發地、目的地和日期。這種模組化方法讓您能專注於高階邏輯。

### 運用協作工具

Microsoft Agent Framework 等架構有助於建立多個能共同合作的代理程式。

<strong>團隊如何運用這些工具</strong>: 團隊可以為代理程式設計特定角色和工作，讓它們能測試並改善協作工作流程，進而提升整體系統效率。

<strong>實際運作方式</strong>: 您可以建立一組代理程式，讓每個代理程式負責特定功能，例如擷取資料、分析或做出決策。這些代理程式可以互相溝通並分享資訊，以達成共同目標，例如回答使用者的問題或完成一項工作。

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

從前面的程式碼可以看出，您可以建立一項需要多個代理程式共同合作分析資料的工作。每個代理程式負責特定功能，而這項工作則透過協調代理程式來執行，以達成預期結果。建立各司其職的專用代理程式，可以提升工作效率與效能。

### 即時學習

進階架構提供即時情境理解與調適功能。

<strong>團隊如何運用這些功能</strong>: 團隊可以實作回饋迴圈，讓代理程式從互動中學習並動態調整行為，持續改善並精進其能力。

<strong>實際運作方式</strong>: 代理程式可以分析使用者回饋、環境資料和工作成果，藉此更新知識庫、調整決策演算法，並隨時間改善效能。這種反覆學習的過程讓代理程式能適應條件變化和使用者偏好，提升整體系統效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 有什麼不同？

比較這兩種方式的方法很多，以下來看看它們在設計、功能和目標使用情境上的一些主要差異：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供 SDK，可用於建置代理程式和多代理程式工作流程。 `FoundryChatClient` 會將您的應用程式連接至 Foundry 專案中的模型部署；它不會建立或發佈由 Foundry 管理的代理程式。程式碼和工具會在呼叫端處理程序中執行，並由 Azure 身分識別提供免金鑰存取。

<strong>使用情境</strong>: 建置可投入正式環境的 AI 代理程式，並支援工具使用、多步驟工作流程和企業整合情境。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>代理程式</strong>. `FoundryChatClient` 是模型用戶端。呼叫 `provider.as_agent()` 會在您的應用程式中建立 Agent Framework 代理程式，並為其設定名稱、指示和工具。代理程式可以：
  - <strong>處理使用者訊息</strong> 並使用 Foundry 專案中的模型部署產生回應。
  - <strong>呼叫工具</strong> 並根據對話情境自動執行。
  - <strong>延續對話</strong> 方法是讓應用程式重複使用相同的執行緒。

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

- <strong>工具</strong>. 此架構支援將工具定義為 Python 函式，讓代理程式能自動呼叫。建立代理程式時會註冊工具：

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

- <strong>多代理程式協調</strong>. 您可以建立具備不同專長的多個代理程式，並協調它們的工作：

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

- **Azure 身分識別整合**. 此架構使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 進行安全的免金鑰驗證，免除直接管理 API 金鑰的需求。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (前身為 Azure AI Agent Service) 是用於建置、部署和擴展代理程式的受控平台。它支援提示代理程式、語音提示代理程式和託管代理程式，並提供 Microsoft Foundry 支援的模型和工具。

Foundry 提供身分識別、擴展性和可觀測性。您選擇的代理程式類型會決定由 Foundry 管理協調流程，還是執行您自己的代理程式程式碼。

主要的 Python 筆記本會在您的核心中執行代理程式，並將要求傳送至專案的 Responses API。若要改為在 Foundry 中執行代理程式，請建立受控提示代理程式，或將架構程式碼部署為託管代理程式。

### 建立受控提示代理程式

不同於 `provider.as_agent()`, `project.agents.create_version()` 會在您的專案中儲存具版本管理的定義。此範例使用來自 [課程設定](../00-course-setup/README.md)的組態。它會在同一段對話中向菜單助理提出兩個問題，然後刪除所建立的對話和版本。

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

harness 是一種選用的執行階段，可用於 <strong>新的提示代理程式</strong>, 而不是另一種代理程式類型。完成 [harness 建立與叫用範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 後，請從存放庫根目錄執行 [課程設定](../00-course-setup/README.md)。此範例會使用專案端點和模型部署，位置在 `.env`，並建立名稱唯一的提示代理程式，透過代理程式範圍的 Responses 用戶端叫用它，然後刪除對話和代理程式。

此範例要求 harness 在隔離的工作區中建立並讀取虛構的行程。內建工作區工具預設為啟用，但模型和工具是否可用，取決於專案區域和服務原則。專案需要 **Foundry 使用者**, 角色，而且模型必須支援推理和工具呼叫，並位於支援 harness 的區域。預覽功能可能會有所變動，Microsoft 不建議在正式環境中使用 Foundry harness 預覽版。harness 需要明確指定對話和代理程式範圍的端點；請勿以專案層級的 Responses 端點或 `previous_response_id`.

### 部署託管代理程式

託管代理程式會在 Foundry 中執行您的架構程式碼。不同於上方的提示代理程式範例，這種方式會封裝並部署應用程式程式碼，且需要 **Foundry Project Manager** 角色、相容的專案/模型，以及 Application Insights 等託管代理程式的必要條件。請依照 [託管代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) 完成最新的端對端建立、部署、叫用和清除工作流程。

現有的 [Lesson 14 LangGraph Responses 主機](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 示範架構程式碼如何在本機提供 Responses 通訊協定服務；但這本身並不代表已部署至 Foundry。請參閱 [Lesson 16](../16-deploying-scalable-agents/README.md) 以了解正式環境的部署模式。

### 核心概念

- <strong>代理程式版本</strong>: 儲存在 Foundry 中的模型、指示和工具。以名稱參照代理程式，服務便能在每一輪使用該定義。
- <strong>對話</strong>: 由服務端保存、供兩次呼叫共用的歷程記錄。重複使用其 ID，菜單助理就能了解「它」指的是什麼。
- <strong>回應</strong>: 單一回合的結果，可能包含文字和工具呼叫。讀取 `output_text` 即可取得文字答案。

請參閱 [Microsoft Foundry 提示代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ，了解服務生命週期和其他語言的範例。

<strong>使用情境</strong>: Microsoft Foundry Agent Service 專為需要安全、可擴展且具彈性的 AI 代理程式部署方式的企業應用程式而設計。

## 這些方式有什麼不同？
 
這兩種方式似乎有重疊之處，但在設計、功能和目標使用情境上，仍有一些主要差異：
 
- **Microsoft Agent Framework (MAF)**: 是可投入正式環境的 AI 代理程式建置 SDK。它提供精簡的 API，可用於建立支援工具呼叫、對話管理和 Azure 身分識別整合的代理程式。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中的代理程式平台和部署服務。它內建與 Azure OpenAI、Azure AI Search、Bing Search 和程式碼執行等服務的連線功能。
 
還是不確定該選哪一種？

### 使用情境
 
以下透過幾個常見使用情境，看看我們能否協助您做出選擇：
 
> 問：我正在建置正式環境的 AI 代理程式應用程式，並希望快速開始
>

>答：Microsoft Agent Framework 是很好的選擇。它透過 `FoundryChatClient` 提供簡單、符合 Python 慣例的 API，讓您只用幾行程式碼就能定義具備工具和指示的代理程式。

>問：我需要具備企業級部署能力，並整合 Search 和程式碼執行等 Azure 服務
>
> 答：Microsoft Foundry Agent Service 最適合。這是一項平台服務，提供多模型、Azure AI Search、Bing Search 和 Azure Functions 的內建功能。它讓您能輕鬆在 Foundry 入口網站中建置代理程式，並大規模部署。
 
> 問：我還是搞不清楚，只給我一個選項
>
> 答：先使用 Microsoft Agent Framework 建置代理程式，接著在需要於正式環境部署及擴展時，使用 Microsoft Foundry Agent Service。這種做法讓您能快速反覆調整代理程式邏輯，同時保有明確的企業部署途徑。
 
以下將主要差異整理成表格：

| 架構 | 重點 | 核心概念 | 使用案例 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 精簡的代理程式 SDK，支援工具呼叫 | 代理程式、工具、Azure Identity | 建置 AI 代理程式、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 彈性的模型、企業級安全性、程式碼產生、工具呼叫 | 模組化、協作、流程協調 | 安全、可擴展且彈性的 AI 代理程式部署 |

## Microsoft 代理程式類型一覽

Microsoft 依平台分類代理程式，因此同一個詞可能代表不同的選擇。先問自己一個問題： **編排和執行階段由誰負責——Microsoft 還是您?** 編排是指決定接下來要做什麼：呼叫模型、使用工具，或委派工作。執行階段則是執行這些步驟的環境。

請將這個問題與 Lesson 01 中依行為分類的代理程式類型分開考量。以目標為導向的旅遊助理可以使用多種不同的 Microsoft 平台。在這裡，您選擇的是如何建置及執行它，而不是改變它的目標。請先決定您需要自行負責多少代理程式執行工作，再比較平台選項。

### Microsoft 365 Copilot

如果使用者在 Microsoft 365 Copilot 中工作，您可以選擇擴充 Copilot 自己的引擎，或連接一個使用自有引擎的代理程式。這兩種做法都能讓代理程式出現在使用者工作的環境中；主要差異在於誰控制其模型和編排。

| 類型 | 說明 | 執行者 | 建置方式 |
| --- | --- | --- | --- |
| 宣告式代理程式 | 將您的指示、知識和動作加入 Copilot 的協調器與模型。遵循 Microsoft 365 的安全性、合規性及負責任 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無須額外代管代理程式。 | Agent Builder 或 Copilot Studio；目前針對支援的專業程式碼情境，建議使用 Work IQ Dev Tools。 |
| 自訂引擎代理程式 | 讓您為複雜、自主或代理程式對代理程式情境選擇模型、編排、知識和技能。 | 您選擇的引擎在 Copilot 內建編排之外執行。自訂解決方案需要在 Microsoft 365 之外代管；Copilot Studio 則提供受控選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只根據代理程式出現在哪個應用程式中來選擇。Teams 或 Outlook 體驗不代表它必然是宣告式代理程式。如果您需要在該體驗背後使用自己的模型和編排，請考慮改用自訂引擎代理程式。使用自訂引擎時，您也有責任確保解決方案符合安全性、合規性及負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 也提供在設定與程式碼之間的類似選擇。如果指示、模型和工具已能描述您的需求，請選擇提示代理程式。如果您的應用程式需要提供架構和編排，請選擇託管代理程式。

| 類型 | 說明 | 執行者 | 適用情況 |
| --- | --- | --- | --- |
| 提示代理程式 | 模型、指示和工具的版本化設定，透過 Responses API 呼叫。 | Foundry 負責執行編排和執行階段。 | 您希望以最快的方式開始，且不必部署編排程式碼。 |
| 搭配 Microsoft Copilot harness 的提示代理程式 (預覽) | 相同的提示代理程式類型，另可選用受控的 harness 執行階段。 | Foundry 負責執行 harness 和其隔離工作區。 | 您需要支援的多步驟檔案、工具或技能工作，並能接受預覽版的限制。 |
| 語音提示代理程式 | 透過 Voice Live 連線的即時語音代理程式。 | Foundry 管理語音編排。 | 您需要語音互動，但不想自行代管語音編排。 |
| 託管代理程式 | 您的程式碼和架構（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 您負責代理程式邏輯；Foundry 提供端點、身分識別、擴展和可觀測性。 | 您需要自己的架構、狀態、中介軟體或多代理程式編排。這是本課程 Agent Framework 程式碼的部署方式。 |

呼叫 Foundry 不一定需要已儲存的代理程式。如果應用程式在每次要求中提供模型、指示和工具，請直接呼叫 Responses API。請將此選項與已儲存的提示代理程式區分開來：代理程式定義位於您的應用程式中，而不是 Foundry 中有版本記錄的代理程式資源。

> [!NOTE]
> Foundry 宣告式工作流程 (預覽) 已於 2026 年 12 月 1 日淘汰。請改用 Microsoft Agent Framework 進行以程式碼為基礎的編排。此淘汰不影響託管代理程式中的程式碼編排。請參閱 [工作流程移轉指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——是執行階段，不是新的代理程式類型

Harness 是模型周圍的引擎，負責執行代理程式迴圈。 **Microsoft Copilot harness (預覽)** 會在執行階段決定下一個步驟、呼叫工具、套用技能、在沙箱中處理檔案，並將工作委派給子代理程式。Microsoft 負責執行迴圈和沙箱；您則提供知識、技能和工具。

**在 Foundry 中 (公開預覽)**, 於 2026 年 10 月 28 日宣布推出，harness 是提示代理程式的選用執行階段。您的資源仍是提示代理程式，仍透過 Responses API 呼叫。選擇此執行階段不會將代理程式變成託管代理程式。

它內建檔案系統、Shell、網頁擷取和子代理程式工具，並支援 MCP 工具，以及以資料夾封裝、可重複使用的技能，並搭配 `SKILL.md`。每個對話都會有獨立的沙箱工作區。請將這個概念與 [Lesson 12 的脈絡工程](../12-context-engineering/README.md)連結起來：技能為代理程式提供可重複使用的程序和工作所需的支援脈絡。

**在 Copilot Studio 中 (預覽)**, harness 是標準 harness 的替代方案。您可以用自然語言描述代理程式，而不是撰寫明確的對話主題。技能取代提示工具，掛鉤取代主題，並內建程式碼解譯器。記憶 (預覽) 會加入先前互動的脈絡；記憶體的基本概念請參閱 [Lesson 13](../13-agent-memory/README.md) 。建置、測試、評估及使用這些代理程式，可能會依使用量計費並消耗 Copilot Credits。

選擇前請先確認預覽版的限制。在 Foundry 中，只有建立代理程式時才能選擇 harness；您無法切換既有代理程式，而且不支援自備模型。在 Copilot Studio 中，您也必須在建立時選擇，但目前的文件支援從標準 harness 代理程式建立以 harness 為核心的代理程式；不支援切換回去。不要假設兩個平台的移轉選項相同。Microsoft 不建議在正式環境工作負載中使用 Foundry harness 預覽版。

### 我該如何選擇？

> 問：我的代理程式會在 Teams 或 Outlook 中使用，而且我希望 Microsoft 負責執行所有工作。
>
> 答：選擇使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> 問：我想在 Azure 中以最快速度建置受治理的代理程式。
>
> 答：先從 Foundry 提示代理程式開始。

> 問：我的提示代理程式需要執行多步驟的檔案、工具和技能工作，而且我可以接受預覽版。
>
> 答：考慮使用搭配 Microsoft Copilot harness 的提示代理程式 (預覽).

> 問：我需要自己的架構、狀態、中介軟體或多代理程式編排。
>
> 答：選擇 Foundry 託管代理程式。

> 問：我需要自己的模型和編排，但使用者會在 Microsoft 365 Copilot 中接觸代理程式。
>
> 答：選擇自訂引擎代理程式。

經驗法則： **想讓 Microsoft 執行大腦？選宣告式或提示代理程式。需要自行掌控大腦？選自訂引擎或託管代理程式.** 此處的「大腦」指的是編排，不只是選擇模型。

### 知識檢核

**1. Microsoft Copilot harness 是新的代理程式類型嗎?**

<details>
<summary>答案</summary>

不是。它是執行階段選項；Foundry 提示代理程式仍然是提示代理程式。
</details>

**2. 哪一種 Foundry 代理程式類型會部署 Microsoft Agent Framework 程式碼?**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪一種 Microsoft 365 代理程式類型會使用 Copilot 自己的協調器?**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我可以直接整合現有的 Azure 生態系統工具嗎？還是需要使用獨立解決方案？

答案是可以，您可以直接整合現有的 Azure 生態系統工具，尤其是 Microsoft Foundry Agent Service，因為它的設計就是要與其他 Azure 服務順暢協作。例如，您可以整合 Bing、Azure AI Search 和 Azure Functions。此外，它也與 Microsoft Foundry 深度整合。

Microsoft Agent Framework 也可透過 `FoundryChatClient` 與 Azure 身分識別整合 Azure 服務，讓您能直接從代理程式工具呼叫 Azure 服務。

## 範例程式碼

若要使用 Foundry 筆記本，請完成 [課程設定與登入檢查](../00-course-setup/README.md#verify-your-setup)。另一個 Azure OpenAI 筆記本會直接呼叫模型；在該筆記本中成功執行，並不代表您能存取 Foundry 專案。

- 入口網站練習： [在 Microsoft Foundry 中建立代理程式](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [建立並呼叫搭配 Copilot harness 的 Foundry 提示代理程式 (預覽)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署託管的 Agent Framework 代理程式](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI 代理程式架構還有更多疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加線上問答時段，並取得 AI 代理程式相關問題的解答。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概觀</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理程式與自訂引擎代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概觀</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署託管代理程式</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 託管代理程式範例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">在提示代理程式中使用 Microsoft Copilot harness (預覽)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness 在 Foundry 中的公告 (2026 年 10 月 28 日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness 在 Copilot Studio 中 (預覽)</a>

## 上一課

[AI 代理程式簡介與代理程式使用案例](../01-intro-to-ai-agents/README.md)

## 下一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->