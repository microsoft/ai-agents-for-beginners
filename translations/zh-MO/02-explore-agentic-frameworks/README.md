[![探索 AI 代理框架](../../../translated_images/zh-MO/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(點擊上方圖片觀看本課程影片)_

# 探索 AI 代理框架

AI 代理框架是旨在簡化 AI 代理建立、部署及管理的軟件平台。這些框架提供預先建置的元件、抽象層及工具，讓開發人員可以更輕鬆地開發複雜的 AI 系統。

這些框架為 AI 代理開發中的常見挑戰提供標準化方法，讓開發人員能專注於應用程式的獨特之處。它們提升了建立 AI 系統的可擴展性、易用性及效率。

## 簡介 

本課程將涵蓋：

- 甚麼是 AI 代理框架？它們能讓開發人員做到甚麼？
- 團隊如何利用這些框架快速製作原型、反覆改進並提升代理的能力？
- Microsoft 建立的框架和工具之間有甚麼分別 (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 與 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 我可以直接整合現有的 Azure 生態系統工具，還是需要獨立的解決方案？
- 甚麼是 Microsoft Foundry Agent Service？它如何為我提供協助？
- 哪種 Microsoft 代理類型適合你的需求？Microsoft Copilot harness (預覽版) 會如何改變執行階段？

## 學習目標

本課程旨在協助你了解：

- AI 代理框架在 AI 開發中的角色。
- 如何運用 AI 代理框架建立智能代理。
- AI 代理框架所提供的主要功能。
- Microsoft Agent Framework 與 Microsoft Foundry Agent Service 之間的分別。
- 如何根據由誰負責協調及執行階段來選擇 Microsoft 代理類型，以及如何區分代理類型與 Microsoft Copilot harness (預覽版).

## 甚麼是 AI 代理框架？它們能讓開發人員做到甚麼？

傳統 AI 框架可協助你將 AI 整合到應用程式中，並透過以下方式改善這些應用程式：

- <strong>個人化</strong>: AI 可以分析使用者的行為和偏好，提供個人化的推薦、內容和體驗。
例子：Netflix 等串流服務會根據觀看記錄運用 AI 推薦電影和節目，提升使用者的參與度和滿意度。
- <strong>自動化與效率</strong>: AI 可以自動處理重複工作、簡化工作流程並提升營運效率。
例子：客戶服務應用程式會使用 AI 聊天機械人處理常見查詢，縮短回覆時間，並讓人工服務人員騰出時間處理較複雜的問題。
- <strong>提升使用者體驗</strong>: AI 可以透過語音識別、自然語言處理和預測文字等智能功能，改善整體使用者體驗。
例子：Siri 和 Google Assistant 等虛擬助理會運用 AI 理解語音指令並作出回應，讓使用者更輕鬆地與裝置互動。

### 聽起來都很好，對吧？那麼我們為甚麼需要 AI 代理框架？

AI 代理框架不只是 AI 框架。它們旨在協助建立智能代理，讓代理與使用者、其他代理及環境互動，以達成特定目標。這些代理可以自主行動、作出決策，並適應不斷變化的情況。讓我們看看 AI 代理框架提供的一些主要功能：

- <strong>代理協作與協調</strong>: 支援建立多個 AI 代理，讓它們可以共同合作、互相溝通及協調，以解決複雜任務。
- <strong>任務自動化與管理</strong>: 提供機制，以自動處理多步驟工作流程、委派任務，並在代理之間動態管理任務。
- <strong>理解情境與適應能力</strong>: 讓代理能夠理解情境、適應不斷變化的環境，並根據即時資訊作出決策。

總括而言，代理讓你能完成更多工作，將自動化提升至更高層次，並建立更智能的系統，使其能適應環境並從中學習。

## 如何快速製作原型、反覆改進並提升代理的能力？

這個領域發展迅速，但大部分 AI 代理框架都有一些共通之處，可以協助你快速製作原型並反覆改進，當中包括模組化元件、協作工具及即時學習。讓我們逐一看看：

- <strong>使用模組化元件</strong>: AI SDK 提供預先建置的元件，例如 AI 和記憶體連接器、以自然語言或程式碼外掛程式進行的函式呼叫、提示範本等。
- <strong>善用協作工具</strong>: 為代理設計特定角色和任務，讓它們可以測試並改進協作工作流程。
- <strong>即時學習</strong>: 實作回饋循環，讓代理從互動中學習並動態調整其行為。

### 使用模組化元件

Microsoft Agent Framework 等 SDK 提供預先建置的元件，例如 AI 連接器、工具定義及代理管理功能。

<strong>團隊如何運用這些元件</strong>: 團隊可以快速組合這些元件，建立可運作的原型，而無須從頭開始，從而迅速進行試驗和反覆改進。

<strong>實際運作方式</strong>: 你可以使用預先建置的剖析器，從使用者輸入中擷取資訊；使用記憶體模組儲存和取回資料；並使用提示產生器與使用者互動，而無須從頭建立這些元件。

<strong>程式碼範例</strong>. 讓我們看看如何使用 Microsoft Agent Framework 搭配 `FoundryChatClient` ，讓模型透過工具呼叫回應使用者輸入：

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

Microsoft Agent Framework 等框架有助於建立多個可以共同合作的代理。

<strong>團隊如何運用這些工具</strong>: 團隊可以為代理設計特定角色和任務，讓它們測試並改進協作工作流程，從而提升整體系統效率。

<strong>實際運作方式</strong>: 你可以建立一個代理團隊，讓每個代理負責專門的功能，例如資料擷取、分析或決策。這些代理可以互相溝通和分享資訊，以達成共同目標，例如回答使用者查詢或完成任務。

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

從上一段程式碼可以看到，你可以建立一項任務，讓多個代理共同合作分析資料。每個代理都會執行特定功能，而任務則透過協調代理來達成預期結果。建立負責專門角色的代理，有助提升任務效率和效能。

### 即時學習

進階框架具備即時理解情境並作出適應的能力。

<strong>團隊如何運用這些功能</strong>: 團隊可以實作回饋循環，讓代理從互動中學習並動態調整其行為，從而持續改進和完善其能力。

<strong>實際運作方式</strong>: 代理可以分析使用者回饋、環境資料及任務結果，以更新知識庫、調整決策演算法並隨時間提升效能。這個反覆學習的過程讓代理能適應不斷變化的情況和使用者偏好，提升整體系統效能。

## Microsoft Agent Framework 與 Microsoft Foundry Agent Service 之間有甚麼分別？

比較這些方法的方式有很多，讓我們從設計、功能和目標用途方面看看一些主要分別：

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework 提供用於建立代理和多代理工作流程的 SDK。 `FoundryChatClient` 可將你的應用程式連接至 Foundry 專案中的模型部署；它不會建立或發佈由 Foundry 管理的代理。程式碼和工具會在呼叫端程序中執行，而 Azure 身分識別則提供無金鑰存取。

<strong>用途</strong>: 建立可投入生產環境的 AI 代理，支援工具使用、多步驟工作流程和企業整合情境。

以下是 Microsoft Agent Framework 的一些重要核心概念：

- <strong>代理</strong>. `FoundryChatClient` 是模型用戶端。呼叫 `provider.as_agent()` 會在你的應用程式中建立 Agent Framework 代理，並設定其名稱、指示和工具。代理可以：
  - <strong>處理使用者訊息</strong> 並使用 Foundry 專案中的模型部署產生回覆。
  - <strong>呼叫工具</strong> 根據對話情境自動進行。
  - <strong>延續對話</strong> 在你的應用程式重用同一個對話串時。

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

- <strong>工具</strong>. 此框架支援將 Python 函式定義為工具，讓代理可以自動呼叫。建立代理時會註冊工具：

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

- <strong>多代理協調</strong>. 你可以建立多個具備不同專長的代理，並協調它們的工作：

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

- **Azure 身分識別整合**. 此框架使用 `AzureCliCredential` (或 `DefaultAzureCredential`) 進行安全的無金鑰驗證，無須直接管理 API 金鑰。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (前身為 Azure AI Agent Service) 是一個用於建立、部署和擴展代理的受管理平台。它支援提示代理、語音提示代理及託管代理，並提供 Microsoft Foundry 所支援的模型和工具。

Foundry 提供身分識別、擴展能力和可觀測性。你選擇的代理類型會決定由 Foundry 負責協調，還是執行你自己的代理程式碼。

主要的 Python Notebook 會在你的核心中執行代理，並向專案的 Responses API 傳送要求。若要改為在 Foundry 中執行代理，請建立受管理的提示代理，或將你的框架程式碼部署為託管代理。

### 建立受管理的提示代理

與 `provider.as_agent()`, `project.agents.create_version()` 不同，會在你的專案中儲存有版本記錄的定義。此範例使用 [課程設定](../00-course-setup/README.md)中的設定。它會讓菜單助理在同一段對話中回答兩個問題，然後刪除建立的對話和版本。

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

harness 是可選的執行階段，適用於 <strong>新的提示代理</strong>, ，而不是另一種代理類型。完成 [harness 建立及呼叫範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 後，請從存放庫根目錄執行該範例。 [課程設定](../00-course-setup/README.md)。該範例會使用專案端點和模型部署 `.env`，建立名稱唯一的提示代理，透過代理範圍的 Responses 用戶端呼叫它，然後刪除對話和代理。

此範例會要求 harness 在隔離的工作區中建立並讀取虛構的行程。內置工作區工具預設為啟用，但模型和工具是否可用取決於專案所在區域及服務政策。專案需要 **Foundry 使用者**, 角色，而且模型必須支援推理和工具呼叫，並位於支援 harness 的區域。預覽功能可能會有所變更，而 Microsoft 不建議在生產環境中使用 Foundry harness 預覽版。Harness 需要明確指定對話及代理範圍端點；請勿以專案層級的 Responses 端點或 `previous_response_id`.

### 部署託管代理

託管代理會在 Foundry 中執行你的框架程式碼。與上方的提示代理範例不同，這種方式會封裝並部署應用程式程式碼，並需要 **Foundry Project Manager** 角色、相容的專案/模型，以及 Application Insights 等託管代理先決條件。請按照 [託管代理快速入門指南](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) 完成最新的建立、部署、呼叫及清理工作流程。

現有的 [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 示範如何在本機提供框架程式碼，以支援 Responses 通訊協定；但它本身並非 Foundry 部署。請參閱 [Lesson 16](../16-deploying-scalable-agents/README.md) 了解生產環境部署模式。

### 核心概念

- <strong>代理版本</strong>: 儲存在 Foundry 中的模型、指示和工具。以名稱參照代理，可讓服務在每一輪對話中使用該定義。
- <strong>對話</strong>: 由服務端儲存、供兩次呼叫共用的歷史記錄。重用其 ID 後，菜單助理便能理解「它」所指的是甚麼。
- <strong>回應</strong>: 一輪對話的結果，其中可以包含文字和工具呼叫。讀取 `output_text` 即可取得文字答案。

請參閱 [Microsoft Foundry 提示代理快速入門指南](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ，了解服務生命週期及其他語言的範例。

<strong>用途</strong>: Microsoft Foundry Agent Service 專為需要安全、可擴展且靈活部署 AI 代理的企業應用程式而設。

## 這些方法有甚麼分別？
 
兩者聽起來似乎有重疊之處，但在設計、功能和目標用途方面仍有一些主要分別：
 
- **Microsoft Agent Framework (MAF)**: 是一套可投入生產環境的 SDK，用於建立 AI 代理。它提供精簡的 API，可建立支援工具呼叫、對話管理和 Azure 身分識別整合的代理。
- **Microsoft Foundry Agent Service**: 是 Microsoft Foundry 中用於代理的平台和部署服務。它提供與 Azure OpenAI、Azure AI Search、Bing Search 及程式碼執行等服務的內置連線能力。
 
還是不確定應該選哪一個？

### 用途
 
讓我們看看一些常見用途，看看能否為你提供協助：
 
> 問：我正在建立生產級 AI 代理應用程式，希望快速開始
>

>答：Microsoft Agent Framework 是不錯的選擇。它透過 `FoundryChatClient` 提供簡單、符合 Python 使用習慣的 API，讓你只需幾行程式碼便可定義具備工具和指示的代理。

>問：我需要具備企業級部署能力，並整合 Search 和程式碼執行等 Azure 服務
>
> 答：Microsoft Foundry Agent Service 最適合此用途。這是一項平台服務，提供多個模型、Azure AI Search、Bing Search 和 Azure Functions 的內置功能。它讓你輕鬆地在 Foundry Portal 建立代理程式，並大規模部署。
 
> 問：我還是覺得困惑，直接給我一個選項吧
>
> 答：先使用 Microsoft Agent Framework 建立代理程式，然後在需要於正式環境部署和擴展時，使用 Microsoft Foundry Agent Service。這種做法讓你可以快速反覆改進代理程式邏輯，同時清楚知道如何進行企業級部署。
 
讓我們用表格總結主要差異：

| 框架 | 重點 | 核心概念 | 使用案例 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 支援工具調用的精簡代理程式 SDK | 代理程式、工具、Azure Identity | 建立 AI 代理程式、使用工具、多步驟工作流程 |
| Microsoft Foundry Agent Service | 靈活的模型、企業級安全性、程式碼產生、工具調用 | 模組化、協作、流程協調 | 安全、可擴展且靈活的 AI 代理程式部署 |

## Microsoft 代理程式類型一覽

Microsoft 按平台分類代理程式，因此同一個詞可以代表不同的選擇。先問一個問題： **由誰負責協調和執行階段——Microsoft 還是你?** 協調是指決定接下來要做甚麼：呼叫模型、使用工具，或委派工作。執行階段則是執行這些步驟的環境。

請將這個問題與 Lesson 01 中按行為分類的代理程式類型分開考慮。以目標為本的旅遊助理可以使用幾種不同的 Microsoft 平台。在這裡，你要選擇如何建立和執行它，而不是改變它的目標。先決定你需要負責多少代理程式執行工作，再比較平台選項。

### Microsoft 365 Copilot

如果使用者在 Microsoft 365 Copilot 工作，你可以選擇擴展 Copilot 自己的引擎，或連接一個使用自身引擎的代理程式。兩種做法都可以讓代理程式出現在人們工作的地方；重要的差異在於由誰控制其模型和協調。

| 類型 | 內容 | 執行者 | 使用以下工具建立 |
| --- | --- | --- | --- |
| 宣告式代理程式 | 將你的指示、知識和動作加入 Copilot 的協調器和模型。繼承 Microsoft 365 的安全性、合規性和負責任 AI 要求。 | Microsoft 在 Microsoft 365 中執行引擎。無需額外託管代理程式。 | Agent Builder 或 Copilot Studio；對於受支援的專業程式碼情境，目前建議使用 Work IQ Dev Tools。 |
| 自訂引擎代理程式 | 讓你為複雜、自主或代理程式對代理程式情境選擇模型、協調、知識和技能。 | 你選擇的引擎在 Copilot 內置協調功能之外執行。自訂方案需要在 Microsoft 365 以外託管；Copilot Studio 則提供受管理的選項。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

不要只根據代理程式出現在哪個應用程式來選擇。Teams 或 Outlook 體驗並不一定代表宣告式代理程式。如果你需要在這種體驗背後使用自己的模型和協調功能，可以考慮自訂引擎代理程式。使用自訂引擎時，你也有責任確保方案符合相關的安全性、合規性和負責任 AI 要求。

### Microsoft Foundry Agent Service

在 Azure 中，Foundry Agent Service 也提供在設定和程式碼之間作選擇的方式。如果指示、模型和工具已足以描述你的需求，請選擇提示代理程式。如果你的應用程式需要提供框架和協調功能，請選擇託管代理程式。

| 類型 | 內容 | 執行者 | 適用情況 |
| --- | --- | --- | --- |
| 提示代理程式 | 模型、指示和工具的版本化設定，透過 Responses API 呼叫。 | Foundry 負責協調和執行階段。 | 你想以最快捷的方式開始，無需部署協調程式碼。 |
| 搭配 Microsoft Copilot harness 的提示代理程式 (預覽) | 相同的提示代理程式類型，可選擇使用受管理的 harness 執行階段。 | Foundry 負責執行 harness 及其隔離工作區。 | 你需要受支援的多步驟檔案、工具或技能操作，並接受預覽版的限制。 |
| 語音提示代理程式 | 透過 Voice Live 連接的即時語音代理程式。 | Foundry 負責管理語音協調。 | 你需要語音互動，但不想託管語音協調功能。 |
| 託管代理程式 | 你的程式碼和框架（例如 Microsoft Agent Framework 或 LangGraph）在容器中執行。 | 你負責代理程式邏輯；Foundry 提供端點、身分識別、擴展和可觀測性。 | 你需要自己的框架、狀態、中介軟件或多代理程式協調。這是本課程 Agent Framework 程式碼的部署途徑。 |

呼叫 Foundry 並不要求你先儲存代理程式。如果應用程式在每次請求中提供模型、指示和工具，可以直接呼叫 Responses API。請將此選項與已儲存的提示代理程式分開看待：代理程式定義位於你的應用程式中，而不是 Foundry 中經版本管理的代理程式資源。

> [!NOTE]
> Foundry 宣告式工作流程 (預覽) 已於 2026 年 12 月 1 日退役。請改用 Microsoft Agent Framework 進行以程式碼為本的協調。此次退役不影響託管代理程式中的以程式碼為本協調。請參閱 [工作流程遷移指南](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness——一種執行階段，而非新的代理程式類型

harness 是模型周邊負責執行代理程式循環的引擎。 **Microsoft Copilot harness (預覽)** 會在執行階段決定下一步、呼叫工具、套用技能、在沙盒中處理檔案，並將任務委派給子代理程式。Microsoft 負責執行這個循環和沙盒；你則提供知識、技能和工具。

**在 Foundry 中 (公開預覽版)**, 於 2026 年 10 月 28 日公布，harness 是提示代理程式的一種可選執行階段。你的資源仍然是提示代理程式，而且仍透過 Responses API 呼叫。選取此執行階段不會將代理程式轉變為託管代理程式。

它加入內置檔案系統、shell、網頁擷取和子代理程式工具，以及受支援的 MCP 工具和以資料夾形式封裝、可重複使用的技能，並附有 `SKILL.md`。每個對話都會使用獨立的沙盒工作區。你可以將這個概念與 [Lesson 12 的上下文工程](../12-context-engineering/README.md)連結起來：技能為代理程式提供可重複使用的工作程序和相關上下文。

**在 Copilot Studio 中 (預覽)**, harness 是標準 harness 的替代方案。你可以用自然語言描述代理程式，而不是編寫明確的對話主題。技能取代提示工具，hooks 取代主題，而程式碼解譯器則是內置功能。記憶 (預覽) 會加入先前互動的上下文；請參閱 [Lesson 13](../13-agent-memory/README.md) 了解記憶的基本概念。建立、測試、評估和使用這些代理程式可能會按使用量計費，並消耗 Copilot Credits。

選擇前，請先確認預覽版的限制。在 Foundry 中，只能在建立代理程式時選取 harness；你不能切換現有代理程式，而且不支援自備模型。在 Copilot Studio 中，你同樣要在建立時選擇，但目前文件支援將使用標準 harness 的代理程式建立成由 harness 驅動的代理程式；不支援轉回標準 harness。不要假設兩個平台的遷移選項相同。Microsoft 不建議在正式環境工作負載中使用 Foundry harness 預覽版。

### 我應該選擇哪一種？

> 問：我的代理程式在 Teams 或 Outlook 中，而我希望 Microsoft 負責執行所有功能。
>
> 答：選擇使用 Microsoft 365 Copilot 引擎的宣告式代理程式。

> 問：我想在 Azure 中最快建立受管控的代理程式。
>
> 答：先使用 Foundry 提示代理程式。

> 問：我的提示代理程式需要執行多步驟檔案、工具和技能操作，而且我可以接受預覽版。
>
> 答：可以考慮搭配 Microsoft Copilot harness 的提示代理程式 (預覽).

> 問：我需要自己的框架、狀態、中介軟件或多代理程式協調。
>
> 答：選擇 Foundry 託管代理程式。

> 問：我需要自己的模型和協調功能，但使用者會在 Microsoft 365 Copilot 中使用代理程式。
>
> 答：選擇自訂引擎代理程式。

經驗法則： **想由 Microsoft 負責執行核心功能？選擇宣告式或提示代理程式。需要自行負責核心功能？選擇自訂引擎或託管代理程式.** 此處的「核心功能」是指協調，而不只是選擇模型。

### 知識測驗

**1. Microsoft Copilot harness 是新的代理程式類型嗎?**

<details>
<summary>答案</summary>

不是。這是執行階段選項；Foundry 提示代理程式仍然是提示代理程式。
</details>

**2. 哪種 Foundry 代理程式類型會部署 Microsoft Agent Framework 程式碼?**

<details>
<summary>答案</summary>

託管代理程式。
</details>

**3. 哪種 Microsoft 365 代理程式類型會使用 Copilot 自己的協調器?**

<details>
<summary>答案</summary>

宣告式代理程式。
</details>

## 我可以直接整合現有的 Azure 生態系統工具，還是需要使用獨立方案？

答案是可以，尤其可以直接將現有的 Azure 生態系統工具整合至 Microsoft Foundry Agent Service，因為它的設計旨在與其他 Azure 服務無縫協作。例如，你可以整合 Bing、Azure AI Search 和 Azure Functions。它也與 Microsoft Foundry 深度整合。

Microsoft Agent Framework 也可透過 `FoundryChatClient` 和 Azure identity 與 Azure 服務整合，讓你直接從代理程式工具呼叫 Azure 服務。

## 範例程式碼

對於 Foundry notebook，請完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。另一個 Azure OpenAI notebook 會直接呼叫模型；在該處成功執行，並不代表你能存取 Foundry 專案。

- Portal 練習： [在 Microsoft Foundry 建立代理程式](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [使用 Copilot harness 建立並呼叫 Foundry 提示代理程式 (預覽)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [部署託管的 Agent Framework 代理程式](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## 對 AI 代理程式框架有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加辦公時間，並獲得 AI 代理程式相關問題的解答。

## 參考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 概覽</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">比較 Microsoft 365 Copilot 宣告式代理程式和自訂引擎代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概覽</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry 中的提示代理程式</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">部署託管代理程式</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 託管代理程式範例</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">在提示代理程式中使用 Microsoft Copilot harness (預覽)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness 在 Foundry 中的公告 (2026 年 10 月 28 日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness 在 Copilot Studio 中 (預覽)</a>

## 上一課

[AI 代理程式及代理程式使用案例簡介](../01-intro-to-ai-agents/README.md)

## 下一課

[了解代理式設計模式](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->