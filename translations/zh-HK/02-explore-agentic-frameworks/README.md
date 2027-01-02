[![探索 AI 代理框架](../../../translated_images/zh-HK/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(點擊上方圖片觀看本課程影片)_

# 探索 AI 代理框架

AI 代理框架是專為簡化 AI 代理的建立、部署及管理而設計的軟件平台。這些框架提供預先建置的元件、抽象層及工具，讓開發人員更有效率地開發複雜的 AI 系統。

這些框架為 AI 代理開發中常見的挑戰提供標準化解決方案，讓開發人員能專注於應用程式的獨特部分。它們有助提升建置 AI 系統的可擴展性、易用性和效率。

## 簡介 

本課程將涵蓋：

- 甚麼是 AI 代理框架？它們能讓開發人員做到甚麼？
- 團隊如何運用這些框架快速製作原型、反覆改進並提升代理的能力？
- Microsoft 建立的框架與工具有甚麼分別？ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 和 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接整合現有的 Azure 生態系統工具，還是需要獨立的解決方案？
- 甚麼是 Microsoft Foundry Agent Service？它如何為我提供協助？
- 哪種 Microsoft 代理類型適合你的需要？Microsoft Copilot harness 的 (預覽版) 會如何改變執行階段？

## 學習目標

本課程旨在協助你了解：

- AI 代理框架在 AI 開發中的角色。
- 如何運用 AI 代理框架建置智能代理。
- AI 代理框架所支援的主要功能。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 的分別。
- 如何根據編排和執行階段的擁有者選擇 Microsoft 代理類型，以及如何區分代理類型與 Microsoft Copilot harness (預覽版).

## 甚麼是 AI 代理框架？它們能讓開發人員做到甚麼？

傳統 AI 框架可以協助你將 AI 整合到應用程式中，並透過以下方式改善應用程式：

- <strong>個人化</strong>: AI 可以分析使用者的行為和偏好，提供個人化的推薦、內容和體驗。
例如：Netflix 等串流服務會根據觀看記錄推薦電影和節目，提升使用者的參與度和滿意度。
- <strong>自動化和效率</strong>: AI 可以自動處理重複工作、簡化工作流程並提升營運效率。
例如：客戶服務應用程式會使用 AI 聊天機械人處理常見查詢，縮短回應時間，並讓人手客服人員騰出時間處理較複雜的問題。
- <strong>提升使用者體驗</strong>: AI 可提供語音識別、自然語言處理和預測文字等智能功能，改善整體使用者體驗。
例如：Siri 和 Google Assistant 等虛擬助理會使用 AI 理解並回應語音指令，讓使用者更輕鬆地與裝置互動。

### 聽起來都很好，對吧？那麼我們為何需要 AI 代理框架？

AI 代理框架不只是 AI 框架。它們旨在支援建立智能代理，讓代理與使用者、其他代理及環境互動，以達成特定目標。這些代理可以自主行動、作出決策，並適應不斷變化的情況。以下看看 AI 代理框架支援的一些主要功能：

- <strong>代理協作和協調</strong>: 支援建立多個 AI 代理，讓它們合作、溝通及協調，以解決複雜任務。
- <strong>任務自動化和管理</strong>: 提供機制，以便自動執行多步驟工作流程、委派任務，以及在代理之間動態管理任務。
- <strong>情境理解和適應</strong>: 讓代理能夠理解情境、適應不斷變化的環境，並根據即時資訊作出決策。

總括而言，代理讓你能夠做得更多，將自動化提升至更高層次，並建立更智能的系統，讓系統能適應環境並從中學習。

## 如何快速製作原型、反覆改進並提升代理的能力？

這個領域發展迅速，但大多數 AI 代理框架都有一些共通之處，可以協助你快速製作原型並反覆改進，當中包括模組化元件、協作工具和即時學習。讓我們深入了解：

- <strong>使用模組化元件</strong>: AI SDK 提供預先建置的元件，例如 AI 和記憶體連接器、透過自然語言或程式碼外掛進行函數呼叫、提示範本等。
- <strong>善用協作工具</strong>: 為代理設定特定角色和任務，讓它們能測試並改進協作工作流程。
- <strong>即時學習</strong>: 實作回饋循環，讓代理從互動中學習並動態調整行為。

### 使用模組化元件

Microsoft Agent Framework 等 SDK 提供預先建置的元件，例如 AI 連接器、工具定義和代理管理功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以快速組合這些元件，建立可運作的原型，無須從頭開始，從而快速進行試驗和反覆改進。

<strong>實際運作方式</strong>: 你可以使用預先建置的剖析器從使用者輸入中擷取資訊，使用記憶體模組儲存和擷取資料，並使用提示產生器與使用者互動，無須從頭建置這些元件。

<strong>程式碼範例</strong>. 讓我們看看如何使用 Microsoft Agent Framework 配合 `FoundryChatClient` ，讓模型透過工具呼叫回應使用者輸入：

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

從這個範例可以看到，你可以運用預先建置的剖析器，從使用者輸入中擷取重要資訊，例如航班預訂要求中的出發地、目的地和日期。這種模組化方式讓你可以專注於較高層次的邏輯。

### 善用協作工具

Microsoft Agent Framework 等框架有助建立多個能夠協同工作的代理。

<strong>團隊如何運用這些元件</strong>: 團隊可以為代理設定特定角色和任務，讓它們測試並改進協作工作流程，提升整體系統效率。

<strong>實際運作方式</strong>: 你可以建立一個代理團隊，讓每個代理負責專門的工作，例如擷取資料、分析或作出決策。這些代理可以互相溝通和分享資訊，以達成共同目標，例如回答使用者查詢或完成任務。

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

從之前的程式碼可以看到，你可以建立一項由多個代理協同執行的資料分析任務。每個代理負責特定功能，並透過協調各代理來執行任務，以達成預期結果。建立負責專門角色的代理，有助提升任務效率和效能。

### 即時學習

進階框架提供即時理解情境和適應變化的功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以實作回饋循環，讓代理從互動中學習並動態調整行為，持續改進和完善其能力。

<strong>實際運作方式</strong>: 代理可以分析使用者意見、環境資料和任務結果，以更新知識庫、調整決策演算法，並逐步提升效能。這種反覆學習的過程讓代理能適應不斷變化的情況和使用者偏好，提升整體系統效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 有甚麼分別？

比較這兩種方案的方法有很多，以下從設計、功能和目標用途方面看看一些主要分別：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用於建置代理和多代理工作流程的 SDK。 `FoundryChatClient` 會將你的應用程式連接至 Foundry 專案中的模型部署；它不會建立或發佈由 Foundry 管理的代理。程式碼和工具會在呼叫端程序中執行，而 Azure 身分識別則提供無金鑰存取。

<strong>使用案例</strong>: 建置可供正式環境使用的 AI 代理，支援使用工具、多步驟工作流程和企業整合情境。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>代理</strong>. `FoundryChatClient` 是模型用戶端。呼叫 `provider.as_agent()` 會在你的應用程式中建立 Agent Framework 代理，並為其設定名稱、指示和工具。代理可以：
  - <strong>處理使用者訊息</strong> 並使用 Foundry 專案中的模型部署產生回應。
  - <strong>呼叫工具</strong> 根據對話情境自動執行。
  - <strong>繼續對話</strong> 方法是讓你的應用程式重用同一個執行緒。

  以下程式碼片段示範如何建立代理：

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

- <strong>工具</strong>. 此框架支援將工具定義為 Python 函數，讓代理自動呼叫。建立代理時會註冊工具：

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

- <strong>多代理協調</strong>. 你可以建立多個專長各異的代理，並協調它們的工作：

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

- **Azure 身分識別整合**. 此框架使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 進行安全、無金鑰的驗證，無須直接管理 API 金鑰。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (前稱 Azure AI Agent Service) 是一個用於建置、部署和擴展代理的受管理平台。它支援提示代理、語音提示代理和託管代理，並提供 Microsoft Foundry 支援的模型和工具。

Foundry 提供身分識別、擴展能力和可觀測性。你選擇的代理類型，決定由 Foundry 管理編排，還是執行你自己的代理程式碼。

主要的 Python notebook 會在你的核心中執行代理，並將要求傳送至專案的 Responses API。若要改為在 Foundry 中執行代理，請建立受管理的提示代理，或將你的框架程式碼部署為託管代理。

### 建立受管理的提示代理

與 `provider.as_agent()`, `project.agents.create_version()` 不同，會在你的專案中儲存有版本記錄的定義。此範例使用 [課程設定](../00-course-setup/README.md)中的設定。它會在同一段對話中向餐單助理提出兩個問題，然後移除對話和建立的版本。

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

### 使用 Microsoft Copilot harness 建立提示代理 (預覽版)

harness 是供以下項目使用的選用執行階段： <strong>新提示代理</strong>, ，而非另一種代理類型。完成 [harness 建立及呼叫範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 後，請在儲存庫根目錄執行 [課程設定](../00-course-setup/README.md)。它會使用專案端點和模型部署 `.env`，建立名稱獨一無二的提示代理，透過代理範圍的 Responses 用戶端呼叫代理，然後刪除對話和代理。

此範例會要求 harness 在其獨立工作區中建立並讀取虛構行程。內置工作區工具預設為啟用，但模型和工具是否可用，視乎專案所在區域和服務政策而定。專案需要 **Foundry User**, 角色，而且模型必須支援推理和工具呼叫，並位於支援 harness 的區域。預覽功能可能有所變動，Microsoft 不建議在正式環境中使用 Foundry harness 預覽版。harness 需要明確指定對話和代理範圍端點；請勿改用專案層級的 Responses 端點或 `previous_response_id`.

### 部署託管代理

託管代理會在 Foundry 中執行你的框架程式碼。與上方的提示代理範例不同，這種方式會封裝並部署應用程式程式碼，而且需要 **Foundry Project Manager** 角色、相容的專案/模型，以及 Application Insights 等託管代理先決條件。請參閱 [託管代理快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ，了解最新的端對端建立、部署、呼叫和清理工作流程。

現有的 [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 示範框架程式碼如何在本機提供 Responses 通訊協定服務；這本身並不代表已部署至 Foundry。請參閱 [Lesson 16](../16-deploying-scalable-agents/README.md) 了解正式環境部署模式。

### 核心概念

- <strong>代理版本</strong>: 儲存在 Foundry 中的模型、指示和工具。以名稱參照代理，可讓服務在每一輪對話中使用該定義。
- <strong>對話</strong>: 服務端的對話記錄，供兩次呼叫共用。重用其 ID，便可讓餐單助理理解「它」所指的內容。
- <strong>回應</strong>: 一輪對話的結果，可以包含文字和工具呼叫。讀取 `output_text` 即可取得文字答案。

請參閱 [Microsoft Foundry 提示代理快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ，了解服務生命週期和其他語言的範例。

<strong>使用案例</strong>: Microsoft Foundry Agent Service 專為需要安全、可擴展且靈活部署 AI 代理的企業應用程式而設。

## 這些方案有甚麼分別？
 
兩者看來確有重疊之處，但在設計、功能和目標用途方面仍有一些主要分別：
 
- **Microsoft Agent Framework (MAF)**: 是用於建置 AI 代理、可供正式環境使用的 SDK。它提供精簡的 API，用於建立支援工具呼叫、對話管理和 Azure 身分識別整合的代理。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中面向代理的平台和部署服務。它內置連線至 Azure OpenAI、Azure AI Search、Bing Search 和程式碼執行等服務的功能。
 
仍不確定應該選哪一個？

### 使用案例
 
以下看看一些常見使用案例，或許能幫你作出選擇：
 
> 問：我正在建置正式環境的 AI 代理應用程式，希望快速開始
>

>答：Microsoft Agent Framework 是很好的選擇。它透過 `FoundryChatClient` 提供簡單、符合 Python 風格的 API，讓你只需幾行程式碼便能定義具備工具和指示的代理。

>問：我需要企業級部署，並整合 Search 和程式碼執行等 Azure 服務
>
> A：Microsoft Foundry Agent Service 最適合。這是一項平台服務，為多個模型、Azure AI Search、Bing Search 及 Azure Functions 提供內置功能。你可以輕鬆地在 Foundry Portal 建立代理程式，並大規模部署。
 
> 問：我還是搞不清楚，直接給我一個選擇吧
>
> 答：先使用 Microsoft Agent Framework 建立代理程式，當你需要在正式環境中部署及擴展時，再使用 Microsoft Foundry Agent Service。這種做法讓你可以快速反覆改進代理程式邏輯，同時為企業級部署預留清晰的路徑。
 
以下用表格概括主要差異：

| 框架 | 重點 | 核心概念 | 使用情境 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 精簡的代理程式 SDK，支援工具呼叫 | 代理程式、工具、Azure Identity | 建立 AI 代理程式、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 彈性模型、企業級安全性、程式碼產生、工具呼叫 | 模組化、協作、流程協調 | 安全、可擴展且靈活的 AI 代理程式部署 |

## Microsoft 代理程式類型一覽

Microsoft 按平台分類代理程式，因此同一個詞可以代表不同選擇。先想一想這個問題： **由誰負責協調和執行階段——Microsoft 還是你?** 協調是指決定下一步要做甚麼：呼叫模型、使用工具，或委派工作。執行階段則是執行這些步驟的環境。

不要將這個問題與第 01 課按行為分類的代理程式類型混為一談。以目標為本的旅遊助理可以使用多種不同的 Microsoft 平台。在這裏，你要選擇如何建置和執行代理程式，而不是改變它的目標。先決定你需要自行負責多少代理程式執行工作，再比較各種平台選項。

### Microsoft 365 Copilot

如果你的使用者在 Microsoft 365 Copilot 中工作，可選擇擴展 Copilot 自己的引擎，或連接使用自有引擎的代理程式。兩種方式都可以讓代理程式出現在使用者工作的地方；關鍵差異在於由誰控制其模型和協調流程。

| 類型 | 說明 | 由誰執行 | 使用甚麼建置 |
| --- | --- | --- | --- |
| 宣告式代理程式 | 將你的指示、知識和動作加入 Copilot 協調器及模型。繼承 Microsoft 365 的安全性、合規性和負責任 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無需額外託管代理程式。 | Agent Builder 或 Copilot Studio；對於支援的專業程式碼情境，目前建議使用 Work IQ Dev Tools。 |
| 自訂引擎代理程式 | 讓你為複雜、自主或代理程式對代理程式情境選擇模型、協調方式、知識和技能。 | 你選擇的引擎在 Copilot 內置協調流程以外執行。自訂解決方案需要在 Microsoft 365 以外託管；Copilot Studio 則提供受管理的選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只根據代理程式出現在哪個應用程式來選擇。Teams 或 Outlook 體驗並不代表它必然是宣告式代理程式。如果你需要在該體驗背後使用自己的模型和協調流程，可考慮改用自訂引擎代理程式。使用自訂引擎時，你亦有責任確保解決方案符合安全性、合規性和負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 提供類似的選擇：使用設定或程式碼。如果指示、模型和工具已能描述你的需求，請選擇提示代理程式。如果應用程式需要提供框架和協調流程，請選擇託管代理程式。

| 類型 | 說明 | 由誰執行 | 適用情況 |
| --- | --- | --- | --- |
| 提示代理程式 | 模型、指示和工具的版本化設定，透過 Responses API 呼叫。 | Foundry 負責協調和執行階段。 | 你想以最快方式開始，而無需部署協調程式碼。 |
| 搭配 Microsoft Copilot harness 的提示代理程式 (預覽) | 相同的提示代理程式類型，另可選用受管理的 harness 執行階段。 | Foundry 負責執行 harness 及其隔離工作區。 | 你需要受支援的多步驟檔案、工具或技能操作，並接受預覽版的限制。 |
| 語音提示代理程式 | 透過 Voice Live 連接的即時語音代理程式。 | Foundry 負責管理語音協調流程。 | 你需要語音互動，但不想託管語音協調流程。 |
| 託管代理程式 | 你的程式碼和框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 你負責代理程式邏輯；Foundry 提供端點、身分識別、擴展和可觀測性。 | 你需要自己的框架、狀態、中介軟件或多代理程式協調流程。這是本課程 Agent Framework 程式碼的部署方式。 |

呼叫 Foundry 並不需要已儲存的代理程式。如果應用程式會在每個要求中提供模型、指示和工具，便可直接呼叫 Responses API。請將此選項與已儲存的提示代理程式區分開來：代理程式定義位於你的應用程式，而不是版本化的 Foundry 代理程式資源中。

> [!NOTE]
> Foundry 宣告式工作流程 (預覽) 將於 2026 年 12 月 1 日退役。請改用 Microsoft Agent Framework 進行程式碼式協調。此退役安排不影響託管代理程式中的程式碼式協調。請參閱 [工作流程遷移指引](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——執行階段，而非新的代理程式類型

Harness 是模型周圍的引擎，負責執行代理程式循環。 **Microsoft Copilot harness (預覽)** 會在執行階段決定下一步、呼叫工具、套用技能、在沙盒中處理檔案，並將工作委派給子代理程式。Microsoft 負責執行該循環和沙盒；你則提供知識、技能和工具。

**在 Foundry 中 (公開預覽)**, 於 2026 年 10 月 28 日公布，harness 是提示代理程式可選用的執行階段。你的資源仍然是提示代理程式，而且仍透過 Responses API 呼叫。選擇此執行階段不會令你的代理程式變成託管代理程式。

它加入內置檔案系統、shell、網頁擷取和子代理程式工具，以及受支援的 MCP 工具和以資料夾形式封裝的可重用技能，並附有 `SKILL.md`。每個對話都有獨立的沙盒工作區。請將這個概念與 [第 12 課的情境工程](../12-context-engineering/README.md)連繫起來：技能為代理程式提供可重用的程序和輔助情境，協助它完成工作。

**在 Copilot Studio 中 (預覽)**, harness 是標準 harness 的替代選項。你可以用自然語言描述代理程式，而不必編寫明確的對話主題。技能取代提示工具，hooks 取代主題，並內置程式碼解譯器。記憶 (預覽) 會加入先前互動的情境；請參閱 [第 13 課](../13-agent-memory/README.md) 了解記憶的基本概念。建置、測試、評估和使用這些代理程式，可能會按用量計費並消耗 Copilot Credits。

選擇前請先確認預覽版的限制。在 Foundry 中，只能在建立代理程式時選取 harness；現有代理程式無法切換，而且不支援自備模型。在 Copilot Studio 中，你同樣要在建立時選擇，但目前文件支援將標準 harness 代理程式建立為使用 harness 的代理程式；不支援轉回。不要假設兩個平台的遷移選項完全相同。Microsoft 不建議在正式環境工作負載中使用 Foundry harness 預覽版。

### 我應該選哪一種？

> 問：我的代理程式在 Teams 或 Outlook 中運作，而且我希望 Microsoft 負責執行所有內容。
>
> 答：選擇使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> 問：我想在 Azure 中最快建立受治理的代理程式。
>
> 答：從 Foundry 提示代理程式開始。

> 問：我的提示代理程式需要執行多步驟的檔案、工具和技能操作，而且我可以接受預覽版。
>
> 答：考慮使用搭配 Microsoft Copilot harness 的提示代理程式 (預覽).

> 問：我需要自己的框架、狀態、中介軟件或多代理程式協調流程。
>
> 答：選擇 Foundry 託管代理程式。

> 問：我需要自己的模型和協調流程，但使用者會在 Microsoft 365 Copilot 中使用代理程式。
>
> 答：選擇自訂引擎代理程式。

經驗法則： **想由 Microsoft 負責執行核心？選擇宣告式或提示代理程式。需要自行掌控核心？選擇自訂引擎或託管代理程式.** 此處的「核心」是指協調流程，而不只是選擇模型。

### 知識測驗

**1. Microsoft Copilot harness 是新的代理程式類型嗎?**

<details>
<summary>答案</summary>

不是。它是執行階段選項；Foundry 提示代理程式仍然是提示代理程式。
</details>

**2. 哪種 Foundry 代理程式類型可部署 Microsoft Agent Framework 程式碼?**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪種 Microsoft 365 代理程式類型會使用 Copilot 自己的協調器?**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我可以直接整合現有的 Azure 生態系統工具，還是需要使用獨立解決方案？

答案是可以。你可以直接將現有的 Azure 生態系統工具整合，尤其是 Microsoft Foundry Agent Service，因為它的設計就是要與其他 Azure 服務無縫協作。例如，你可以整合 Bing、Azure AI Search 和 Azure Functions。它亦與 Microsoft Foundry 深度整合。

Microsoft Agent Framework 亦可透過 `FoundryChatClient` 和 Azure identity 與 Azure 服務整合，讓你直接從代理程式工具呼叫 Azure 服務。

## 程式碼範例

如要使用 Foundry notebook，請完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。獨立的 Azure OpenAI notebook 會直接呼叫模型；在該 notebook 成功執行，並不能確認你是否有權存取 Foundry 專案。

- 入口網站練習： [在 Microsoft Foundry 中建立代理程式](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [建立並呼叫搭配 Copilot harness 的 Foundry 提示代理程式 (預覽)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署託管的 Agent Framework 代理程式](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI 代理程式框架有更多疑問？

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
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness 在 Copilot Studio 中 (預覽)</a>

## 上一課

[AI 代理程式簡介及代理程式使用情境](../01-intro-to-ai-agents/README.md)

## 下一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->