[![探索 AI 代理程式架構](../../../translated_images/zh-HK/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(按一下上方圖片觀看本課程影片)_

# 探索 AI 代理程式架構

AI 代理程式架構是旨在簡化 AI 代理程式建立、部署和管理的軟件平台。這些架構提供預先建置的元件、抽象層和工具，讓開發人員可以簡化複雜 AI 系統的開發流程。

這些架構為 AI 代理程式開發中的常見挑戰提供標準化的解決方法，讓開發人員可以專注於應用程式的獨特之處。它們有助提升建置 AI 系統的可擴展性、易用性和效率。

## 簡介 

本課程將涵蓋：

- 甚麼是 AI 代理程式架構？它們讓開發人員可以做到甚麼？
- 團隊如何運用這些架構，快速製作原型、反覆改進並提升代理程式的能力？
- Microsoft 建立的架構和工具有甚麼分別，例如 (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 和 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接整合現有的 Azure 生態系統工具，還是需要獨立的解決方案？
- 甚麼是 Microsoft Foundry Agent Service？它如何幫助我？
- 哪種 Microsoft 代理程式類型最適合你的需求？Microsoft Copilot harness 的 (預覽版) 會如何改變執行階段？

## 學習目標

本課程旨在幫助你了解：

- AI 代理程式架構在 AI 開發中的角色。
- 如何運用 AI 代理程式架構建置智能代理程式。
- AI 代理程式架構所提供的主要功能。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 的分別。
- 如何根據誰負責協調和執行階段來選擇 Microsoft 代理程式類型，以及如何區分代理程式類型和 Microsoft Copilot harness (預覽版).

## 甚麼是 AI 代理程式架構？它們讓開發人員可以做到甚麼？

傳統 AI 架構可以幫助你將 AI 整合到應用程式中，並透過以下方式提升應用程式的表現：

- <strong>個人化</strong>: AI 可以分析使用者行為和偏好，提供個人化的推薦內容、資訊和體驗。
例子：Netflix 等串流服務會根據觀看記錄，使用 AI 推薦電影和節目，提升使用者的參與度和滿意度。
- <strong>自動化和效率</strong>: AI 可以自動處理重複性工作、簡化工作流程，並提升營運效率。
例子：客戶服務應用程式會使用 AI 聊天機械人處理常見查詢，縮短回覆時間，並讓人工客服專注處理較複雜的問題。
- <strong>提升使用者體驗</strong>: AI 可以透過語音辨識、自然語言處理和預測文字等智能功能，改善整體使用者體驗。
例子：Siri 和 Google Assistant 等虛擬助理會使用 AI 理解並回應語音指令，讓使用者更輕鬆地與裝置互動。

### 聽起來都很好，對吧？那為甚麼我們還需要 AI 代理程式架構？

AI 代理程式架構不只是 AI 架構。它們旨在讓開發人員建立智能代理程式，使其能與使用者、其他代理程式和環境互動，以達成特定目標。這些代理程式可以自主行動、作出決策，並適應不斷變化的情況。以下看看 AI 代理程式架構提供的一些主要功能：

- <strong>代理程式協作和協調</strong>: 支援建立多個 AI 代理程式，讓它們可以共同合作、互相溝通和協調，以解決複雜工作。
- <strong>工作自動化和管理</strong>: 提供機制以自動處理多步驟工作流程、分派工作，以及在代理程式之間動態管理工作。
- <strong>情境理解和適應</strong>: 讓代理程式能理解情境、適應不斷變化的環境，並根據即時資訊作出決策。

總括而言，代理程式讓你可以做更多事情，將自動化提升到更高層次，並建立更智能的系統，使其能適應環境並從中學習。

## 如何快速製作原型、反覆改進並提升代理程式的能力？

這個領域發展迅速，但大多數 AI 代理程式架構都有一些共通之處，有助你快速製作原型並反覆改進，當中包括模組化元件、協作工具和即時學習。讓我們逐一看看：

- <strong>使用模組化元件</strong>: AI SDK 提供預先建置的元件，例如 AI 和記憶體連接器、使用自然語言或程式碼外掛程式的函式呼叫、提示範本等。
- <strong>善用協作工具</strong>: 為代理程式設定特定角色和工作，讓它們可以測試和改良協作工作流程。
- <strong>即時學習</strong>: 實作意見回饋循環，讓代理程式從互動中學習並動態調整行為。

### 使用模組化元件

Microsoft Agent Framework 等 SDK 提供預先建置的元件，例如 AI 連接器、工具定義和代理程式管理功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以快速組合這些元件，建立可運作的原型，而無須從頭開始，從而快速進行實驗和反覆改進。

<strong>實際運作方式</strong>: 你可以使用預先建置的剖析器從使用者輸入中擷取資訊、使用記憶體模組儲存和擷取資料，以及使用提示產生器與使用者互動，而無須從頭建置這些元件。

<strong>程式碼範例</strong>. 讓我們看看如何使用 Microsoft Agent Framework 和 `FoundryChatClient` ，透過工具呼叫讓模型回應使用者輸入：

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

從這個範例可以看到，你可以運用預先建置的剖析器，從使用者輸入中擷取重要資訊，例如航班預訂要求中的出發地、目的地和日期。這種模組化方法讓你可以專注於較高層次的邏輯。

### 善用協作工具

Microsoft Agent Framework 等架構有助建立多個可以共同合作的代理程式。

<strong>團隊如何運用這些工具</strong>: 團隊可以為代理程式設定特定角色和工作，讓它們測試和改良協作工作流程，並提升整體系統效率。

<strong>實際運作方式</strong>: 你可以建立一個代理程式團隊，讓每個代理程式負責專門的功能，例如擷取資料、分析或作出決策。這些代理程式可以互相溝通和分享資訊，以達成共同目標，例如回答使用者查詢或完成一項工作。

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

從上一段程式碼可以看到，你可以建立一項工作，讓多個代理程式合作分析資料。每個代理程式都會執行特定功能，並透過協調代理程式來執行工作，以達成預期結果。建立具備專門角色的專用代理程式，有助提升工作效率和效能。

### 即時學習

進階架構提供即時理解情境和適應環境的功能。

<strong>團隊如何運用這些功能</strong>: 團隊可以實作意見回饋循環，讓代理程式從互動中學習並動態調整行為，從而持續改進和完善其能力。

<strong>實際運作方式</strong>: 代理程式可以分析使用者意見、環境資料和工作結果，以更新知識庫、調整決策演算法，並隨時間推移改善效能。這種反覆學習的過程讓代理程式能適應不斷變化的情況和使用者偏好，提升整體系統效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 有甚麼分別？

比較這些方法的方式有很多，以下從設計、功能和目標使用情境方面看看一些主要分別：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用於建置代理程式和多代理程式工作流程的 SDK。 `FoundryChatClient` 會將你的應用程式連接至 Foundry 專案中的模型部署；它不會建立或發佈由 Foundry 管理的代理程式。程式碼和工具會在呼叫端程序中執行，而 Azure 身分識別則提供無金鑰存取。

<strong>使用情境</strong>: 建置可供正式環境使用的 AI 代理程式，支援工具使用、多步驟工作流程和企業整合情境。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>代理程式</strong>. `FoundryChatClient` 是模型用戶端。呼叫 `provider.as_agent()` 會在你的應用程式中建立 Agent Framework 代理程式，並為其設定名稱、指示和工具。代理程式可以：
  - <strong>處理使用者訊息</strong> 並使用 Foundry 專案中的模型部署產生回應。
  - <strong>呼叫工具</strong> 並根據對話情境自動執行。
  - <strong>延續對話</strong> 只要你的應用程式重用相同的執行緒即可。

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

- <strong>工具</strong>. 此架構支援將 Python 函式定義為工具，讓代理程式可以自動呼叫。建立代理程式時會註冊工具：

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

- <strong>多代理程式協調</strong>. 你可以建立多個具備不同專長的代理程式，並協調它們的工作：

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

Microsoft Foundry Agent Service (前稱 Azure AI Agent Service) 是用於建置、部署和擴展代理程式的受控平台。它支援提示代理程式、語音提示代理程式和託管代理程式，並支援 Microsoft Foundry 提供的模型和工具。

Foundry 提供身分識別、擴展能力和可觀測性。你選擇的代理程式類型會決定由 Foundry 管理協調工作，還是執行你自己的代理程式程式碼。

主要的 Python 筆記本會在你的核心中執行代理程式，並向專案的 Responses API 傳送要求。如要改為在 Foundry 中執行代理程式，請建立受控提示代理程式，或將你的架構程式碼部署為託管代理程式。

### 建立受控提示代理程式

有別於 `provider.as_agent()`, `project.agents.create_version()` 會在你的專案中儲存版本化定義。此範例使用 [課程設定](../00-course-setup/README.md)中的設定。它會在同一段對話中向菜單助理提出兩個問題，然後刪除建立的對話和版本。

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

此 harness 是供以下項目選用的執行階段： <strong>新提示代理程式</strong>, 而非另一種代理程式類型。完成 [harness 建立和呼叫範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 後，請在存放庫根目錄執行該範例，並先完成 [課程設定](../00-course-setup/README.md)。範例會使用 `.env`中的專案端點和模型部署，建立名稱唯一的提示代理程式，透過限定於該代理程式的 Responses 用戶端呼叫它，然後刪除對話和代理程式。

此範例會要求 harness 在其隔離工作區中建立並讀取一份虛構行程。內置工作區工具預設為啟用，但模型和工具的可用性取決於專案區域和服務政策。專案需要具備 **Foundry User**, 角色，而模型必須支援推理和工具呼叫，並且位於支援 harness 的區域。預覽功能可能會有所變更，Microsoft 不建議在生產環境中使用 Foundry harness 預覽版。Harness 需要明確指定對話和限定於該代理程式的端點；請勿以專案層級的 Responses 端點或 `previous_response_id`.

### 部署託管代理程式

託管代理程式會在 Foundry 中執行你的架構程式碼。與上方的提示代理程式範例不同，這種方式會封裝和部署應用程式程式碼，並需要 **Foundry Project Manager** 角色、相容的專案/模型，以及 Application Insights 等託管代理程式先決條件。請按照 [託管代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) 完成現行的建立、部署、呼叫和清理端到端工作流程。

現有的 [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 示範架構程式碼如何在本機提供 Responses 通訊協定服務；此範例本身並非 Foundry 部署。請參閱 [Lesson 16](../16-deploying-scalable-agents/README.md) 了解正式環境的部署模式。

### 核心概念

- <strong>代理程式版本</strong>: 儲存在 Foundry 中的模型、指示和工具。以名稱參照代理程式，服務便會在每一輪使用該定義。
- <strong>對話</strong>: 服務端的對話記錄，由兩次呼叫共用。重用其 ID，菜單助理便能理解「它」所指的內容。
- <strong>回應</strong>: 一輪互動的結果，當中可以包括文字和工具呼叫。讀取 `output_text` 即可取得文字答案。

如要了解服務生命週期和其他語言的範例，請參閱 [Microsoft Foundry 提示代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) 。

<strong>使用情境</strong>: Microsoft Foundry Agent Service 專為需要安全、可擴展且靈活部署 AI 代理程式的企業應用程式而設。

## 這些方法有甚麼分別？
 
這些方法看起來的確有重疊之處，但在設計、功能和目標使用情境方面，仍有一些主要分別：
 
- **Microsoft Agent Framework (MAF)**: 是用於建置 AI 代理程式的正式環境就緒 SDK。它提供精簡的 API，可建立支援工具呼叫、對話管理和 Azure 身分識別整合的代理程式。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中的代理程式平台和部署服務。它提供內置連線功能，可連接 Azure OpenAI、Azure AI Search、Bing Search 和程式碼執行等服務。
 
還是不確定應該選哪一個？

### 使用情境
 
讓我們看看一些常見的使用情境，或許能幫助你作出選擇：
 
> 問：我正在建置供正式環境使用的 AI 代理程式應用程式，並希望快速開始
>

>答：Microsoft Agent Framework 是很好的選擇。它透過 `FoundryChatClient` 提供簡單、符合 Python 慣例的 API，讓你只需幾行程式碼便可定義具備工具和指示的代理程式。

>問：我需要企業級部署，以及 Search 和程式碼執行等 Azure 整合功能
>
> A：Microsoft Foundry Agent Service 最適合。這是一項平台服務，提供多個模型、Azure AI Search、Bing Search 和 Azure Functions 的內置功能。你可以輕鬆地在 Foundry Portal 建立代理程式，並大規模部署。
 
> 問：我還是有點困惑，直接給我一個選擇吧
>
> 答：先使用 Microsoft Agent Framework 建立代理程式，然後在需要於正式環境部署和擴展時，使用 Microsoft Foundry Agent Service。這種做法讓你可以快速反覆改進代理程式邏輯，同時有清晰的企業級部署途徑。
 
以下用表格總結主要差異：

| 框架 | 重點 | 核心概念 | 使用情境 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 精簡的代理程式 SDK，支援呼叫工具 | 代理程式、工具、Azure Identity | 建立 AI 代理程式、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 靈活的模型、企業級安全性、程式碼生成、呼叫工具 | 模組化、協作、流程協調 | 安全、可擴展且靈活的 AI 代理程式部署 |

## Microsoft 代理程式類型一覽

Microsoft 按平台為代理程式分類，因此同一個詞可以代表不同選擇。先問自己一個問題： **由誰負責協調和執行環境——Microsoft 還是你?** 協調是指決定接下來要做甚麼：呼叫模型、使用工具，或委派工作。執行環境則是執行這些步驟的環境。

請將這個問題與第 01 課按行為分類的代理程式類型分開看待。以目標為本的旅遊助理可以使用多種不同的 Microsoft 平台。在這裏，你選擇的是如何建立和執行它，而不是改變它的目標。先決定你需要自行負責多少代理程式執行工作，再比較各平台選項。

### Microsoft 365 Copilot

如果你的使用者在 Microsoft 365 Copilot 工作，可以選擇擴展 Copilot 自己的引擎，或連接使用自有引擎的代理程式。兩種做法都可以讓代理程式出現在使用者工作的地方；關鍵差異在於由誰控制模型和協調。

| 類型 | 說明 | 由誰執行 | 使用甚麼建立 |
| --- | --- | --- | --- |
| 宣告式代理程式 | 將你的指示、知識和動作加入 Copilot 的協調器和模型，並沿用 Microsoft 365 的安全性、合規性和負責任 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無需額外託管代理程式。 | Agent Builder 或 Copilot Studio；對於受支援的專業程式碼情境，目前建議使用 Work IQ Dev Tools。 |
| 自訂引擎代理程式 | 讓你為複雜、自主或代理程式對代理程式的情境，選擇模型、協調方式、知識和技能。 | 你選擇的引擎在 Copilot 內置協調功能以外執行。自訂方案需要在 Microsoft 365 以外託管；Copilot Studio 則提供受管理的選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只按代理程式出現的應用程式作選擇。在 Teams 或 Outlook 中使用代理程式，不代表它必然是宣告式代理程式。如果你需要在該使用體驗背後使用自己的模型和協調方式，請考慮改用自訂引擎代理程式。使用自訂引擎時，你亦有責任確保方案符合安全性、合規性和負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 提供在設定與程式碼之間作出選擇的類似方式。如果你需要的功能可由指示、模型和工具描述，請選擇提示代理程式。如果應用程式需要提供框架和協調方式，請選擇託管代理程式。

| 類型 | 說明 | 由誰執行 | 適用情況 |
| --- | --- | --- | --- |
| 提示代理程式 | 由模型、指示和工具組成的版本化設定，透過 Responses API 呼叫。 | Foundry 負責協調和執行環境。 | 你想以最快方式開始，而無需部署協調程式碼。 |
| 搭配 Microsoft Copilot harness 的提示代理程式 (預覽) | 同一種提示代理程式類型，可選擇使用受管理的 harness 執行環境。 | Foundry 負責執行 harness 和隔離的工作區。 | 你需要受支援的多步驟檔案、工具或技能操作，並能接受預覽版的限制。 |
| 語音提示代理程式 | 透過 Voice Live 連接的即時語音代理程式。 | Foundry 管理語音協調。 | 你需要語音互動，但不想託管語音協調功能。 |
| 託管代理程式 | 你的程式碼和框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 你負責代理程式邏輯；Foundry 提供端點、身分識別、擴展和可觀測性。 | 你需要使用自己的框架、狀態、中介軟件或多代理程式協調方式。這是本課程 Agent Framework 程式碼的部署途徑。 |

呼叫 Foundry 並不代表一定要儲存代理程式。如果應用程式在每次要求中提供模型、指示和工具，可以直接呼叫 Responses API。請將此選項與已儲存的提示代理程式分開看待：代理程式定義存放在你的應用程式中，而不是 Foundry 中經版本管理的代理程式資源。

> [!NOTE]
> Foundry 宣告式工作流程 (預覽) 已於 2026 年 12 月 1 日退役。請改用 Microsoft Agent Framework 進行以程式碼為本的協調。此次退役不影響託管代理程式中的以程式碼為本的協調。請參閱 [工作流程遷移指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——執行環境，而非新的代理程式類型

Harness 是模型周邊負責執行代理程式循環的引擎。 **Microsoft Copilot harness (預覽)** 會在執行時決定下一步、呼叫工具、套用技能、在沙盒中處理檔案，以及將工作委派給子代理程式。Microsoft 負責執行該循環和沙盒；你則提供知識、技能和工具。

**在 Foundry 中 (公開預覽)**, 該 harness 於 2026 年 10 月 28 日公布，是提示代理程式可選用的執行環境。你的資源仍然是提示代理程式，而且仍會透過 Responses API 呼叫。選用此執行環境不會將代理程式變成託管代理程式。

除了支援的 MCP 工具和以資料夾封裝、可重複使用的技能外，它亦加入內置的檔案系統、殼層、網頁擷取和子代理程式工具，並附有 `SKILL.md`。每個對話都會獲分配獨立的沙盒工作區。請將這個概念與 [第 12 課的情境工程](../12-context-engineering/README.md)聯繫起來：技能為代理程式提供可重複使用的程序和相關工作背景。

**在 Copilot Studio 中 (預覽)**, harness 是標準 harness 以外的另一個選項。你可以用自然語言描述代理程式，而不必編寫明確的對話主題。技能取代提示工具、hooks 取代主題，而程式碼解譯器則是內置功能。記憶 (預覽) 會加入先前互動的背景；如需了解記憶的基本概念，請參閱 [第 13 課](../13-agent-memory/README.md) 。建立、測試、評估和使用這些代理程式，可能會按用量收費，並消耗 Copilot Credits。

選用前請先了解預覽版的限制。在 Foundry 中，只能在建立代理程式時選用 harness；你不能切換現有代理程式，而且不支援自備模型。在 Copilot Studio 中，你同樣要在建立時選擇，但目前文件支援將使用標準 harness 的代理程式建立成使用 harness 的代理程式；不支援轉回。不要假設兩個平台的遷移選項完全相同。Microsoft 不建議在正式環境工作負載中使用 Foundry harness 預覽版。

### 我應該選哪一種？

> 問：我的代理程式會在 Teams 或 Outlook 中使用，而且我想由 Microsoft 負責所有工作。
>
> 答：選擇使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> 問：我想在 Azure 中最快建立符合管治要求的代理程式。
>
> 答：先從 Foundry 提示代理程式開始。

> 問：我的提示代理程式需要處理多步驟檔案、工具和技能工作，而且我可以接受預覽版。
>
> 答：考慮使用搭配 Microsoft Copilot harness 的提示代理程式 (預覽).

> 問：我需要使用自己的框架、狀態、中介軟件或多代理程式協調方式。
>
> 答：選擇 Foundry 託管代理程式。

> 問：我需要使用自己的模型和協調方式，但使用者會在 Microsoft 365 Copilot 中使用代理程式。
>
> 答：選擇自訂引擎代理程式。

經驗法則： **想由 Microsoft 負責執行核心？選宣告式或提示代理程式。需要自行負責核心？選自訂引擎或託管代理程式.** 這裏的「核心」是指協調方式，而不只是選擇模型。

### 知識檢查

**1. Microsoft Copilot harness 是新的代理程式類型嗎?**

<details>
<summary>答案</summary>

不是。它是執行環境選項；Foundry 提示代理程式仍然是提示代理程式。
</details>

**2. 哪種 Foundry 代理程式類型可以部署 Microsoft Agent Framework 程式碼?**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪種 Microsoft 365 代理程式類型會使用 Copilot 自己的協調器?**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我可以直接整合現有的 Azure 生態系統工具嗎？還是需要獨立方案？

答案是可以，尤其是 Microsoft Foundry Agent Service，它的設計就是要與其他 Azure 服務無縫協作。舉例來說，你可以整合 Bing、Azure AI Search 和 Azure Functions。它亦與 Microsoft Foundry 深度整合。

Microsoft Agent Framework 亦可透過 `FoundryChatClient` 和 Azure 身分識別整合 Azure 服務，讓你直接從代理程式工具呼叫 Azure 服務。

## 範例程式碼

如要使用 Foundry notebook，請完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。獨立的 Azure OpenAI notebook 會直接呼叫模型；即使它成功執行，也不代表你能存取 Foundry 專案。

- 入口網站練習： [在 Microsoft Foundry 建立代理程式](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [建立並呼叫搭配 Copilot harness 的 Foundry 提示代理程式 (預覽)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署託管的 Agent Framework 代理程式](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI 代理程式框架還有更多問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加辦公時間，並獲解答有關 AI 代理程式的問題。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概覽</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理程式和自訂引擎代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概覽</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署託管代理程式</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 託管代理程式範例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">在提示代理程式中使用 Microsoft Copilot harness (預覽)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness in Foundry 公告 (2026 年 10 月 28 日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness in Copilot Studio (預覽)</a>

## 上一課

[AI 代理程式和代理程式使用情境簡介](../01-intro-to-ai-agents/README.md)

## 下一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->