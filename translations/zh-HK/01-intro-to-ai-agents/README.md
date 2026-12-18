[![AI Agent 入門](../../../translated_images/zh-HK/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(按上方圖片觀看本課影片)_

# AI Agent 及其應用場景簡介

歡迎來到 **AI Agents for Beginners** 課程! 本課程會提供基礎知識，以及可實際運作的程式碼，助你從零開始建立 AI Agent。

歡迎到 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 打聲招呼——這裏聚集了許多學習者和 AI 建構者，大家都樂意回答問題。

開始動手建立之前，先確保我們真正明白 AI Agent <em>是甚麼</em> 以及甚麼時候適合使用。

---

## 簡介

本課內容：

- 甚麼是 AI Agent，以及有哪些不同類型
- AI Agent 最適合處理哪些類型的工作
- 設計 Agentic 解決方案時會用到的核心組成部分

## 學習目標

完成本課後，你應該能夠：

- 解釋甚麼是 AI Agent，以及它與一般 AI 解決方案有何不同
- 知道何時應使用 AI Agent (以及何時不應使用)
- 為現實世界的問題勾劃基本的 Agentic 解決方案設計

---

## AI Agent 的定義及類型

### 甚麼是 AI Agent？

可以用以下簡單方式理解：

> **AI Agent 是一種系統，讓大型語言模型 (LLM) 真正 <em>採取行動</em> ——透過提供工具和知識，讓它們能夠對世界採取行動，而不只是回應提示.**

讓我們進一步拆解：

- <strong>系統</strong> ——AI Agent 並非單一事物，而是由多個部分協同運作的集合。每個 Agent 的核心都有三個部分：
  - <strong>環境</strong> ——Agent 運作的空間。以旅遊預訂 Agent 為例，這就是預訂平台本身。
  - <strong>感測器</strong> ——Agent 讀取環境目前狀態的方式。我們的旅遊 Agent 可能會查看酒店空房情況或機票價格。
  - <strong>致動器</strong> ——Agent 採取行動的方式。旅遊 Agent 可能會預訂房間、發送確認訊息，或取消預訂。

![甚麼是 AI Agent？](../../../translated_images/zh-HK/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> ——LLM 出現之前已有 Agent，但 LLM 令現代 Agent 的能力大幅提升。它們能理解自然語言、推理上下文，並把含糊的使用者要求轉化為具體行動計劃。

- <strong>執行動作</strong> ——沒有 Agent 系統，LLM 只會生成文字。在 Agent 系統中，LLM 則可以真正 <em>執行</em> 步驟——例如搜尋資料庫、呼叫 API、發送訊息。

- <strong>使用工具</strong> ——Agent 可使用哪些工具，取決於 (1) 它所運行的環境，以及 (2) 開發人員選擇提供哪些工具。旅遊 Agent 可能可以搜尋航班，但不能修改客戶記錄——一切都取決於你為它接駁了甚麼。

- **記憶 + 知識** ——Agent 可以具備短期記憶 (目前的對話) 和長期記憶 (例如客戶資料庫、過往互動)。旅遊 Agent 可能會「記住」你偏好靠窗座位。

---

### AI Agent 的不同類型

並非所有 Agent 都以相同方式建構。以下以旅遊預訂 Agent 為例，介紹主要類型：

| **Agent 類型** | <strong>功能</strong> | **旅遊 Agent 範例** |
|---|---|---|
| **簡單反射式 Agent** | 遵循硬編碼規則——沒有記憶，也不會規劃。 | 收到投訴電郵 → 轉寄給客戶服務部。就這樣。 |
| **基於模型的反射式 Agent** | 保留世界的內部模型，並在情況改變時更新。 | 追蹤歷史機票價格，並標示價格突然上漲的航線。 |
| **目標導向 Agent** | 有既定目標，並逐步找出達成目標的方法。 | 預訂完整行程 (包括航班、租車和酒店) 由你目前所在位置出發，前往目的地。 |
| **效用導向 Agent** | 不只尋找 <em>一個</em> 解決方案，還會權衡取捨，找出 <em>最佳</em> 方案。 | 權衡成本與便利程度，找出最符合你偏好的行程。 |
| **學習型 Agent** | 透過從回饋中學習，隨時間不斷進步。 | 根據行程後問卷的結果，調整日後的預訂建議。 |
| **階層式 Agent** | 高層 Agent 會把工作拆分為子任務，並交由較低層級的 Agent 處理。 | 「取消行程」要求會拆分為：取消航班、取消酒店、取消租車——每項由一個子 Agent 處理。 |
| **多 Agent 系統 (MAS)** | 多個獨立 Agent 協同工作 (或互相競爭). | 協作：不同 Agent 分別處理酒店、航班和娛樂活動。競爭：多個 Agent 競相以最佳價格訂滿酒店房間。 |

Microsoft 平台亦會按誰負責執行協調流程來分類 Agent——亦即決定下一步執行甚麼的邏輯。這些平台選項與上述按行為劃分的類型各自獨立：你的旅遊助理可以採用 Microsoft 的協調流程，也可以使用自己的程式碼。請參閱 [第 02 課的 Microsoft Agent 類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 何時使用 AI Agent

你 <em>可以</em> 使用 AI Agent，並不代表你總是 <em>應該</em>. 使用。以下情況最能發揮 Agent 的優勢：

![何時使用 AI Agent？](../../../translated_images/zh-HK/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> ——解決問題的步驟無法預先編寫成程式時。你需要 LLM 動態找出解決途徑。
- <strong>多步驟流程</strong> ——需要在多輪互動中使用工具的工作，而非只需查詢或生成一次。
- <strong>隨時間改進</strong> ——你希望系統根據使用者回饋或環境訊號變得更智能時。

我們會在稍後的 (及何時 <em>不</em>) 應使用 AI Agent 的 **建立值得信賴的 AI Agent** 一課中，深入探討使用 AI Agent 的適當時機。

---

## Agentic 解決方案基礎

### Agent 開發

建立 Agent 時，首先要定義 <em>它能做甚麼</em> ——即它的工具、動作和行為。

本課程會使用 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 來自 OpenAI、Mistral 和 Meta 等供應商的模型 (Llama)
- 來自 Tripadvisor 等供應商的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### Agentic 模式

你會透過提示與 LLM 溝通。使用 Agent 時，你不能總是手動編寫每個提示——Agent 需要跨多個步驟採取行動。這就是 **Agentic 模式** 的用武之地。它們是可重用的策略，能以更具規模和可靠的方式提示及協調 LLM。

本課程會以最常見、最實用的 Agentic 模式為架構。

### Agentic Framework

Agentic Framework 為開發人員提供現成的範本、工具和基礎架構，方便建立 Agent。它們令以下工作更容易：

- 接駁工具和功能
- 觀察 Agent 的運作情況 (並在出錯時進行偵錯)
- 讓多個 Agent 協作

本課程會聚焦於使用 **Microsoft Agent Framework (MAF)** 來建立可投入生產環境的 Agent。

---

## 程式碼範例

執行 Python notebook 前，請先完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。只要使用可存取 Foundry 專案的個人 Microsoft 帳戶即可。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並在社群中尋求解答 AI Agent 相關問題。


---

## 對此 Agent 進行 Smoke 測試 (選修)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)部署 Agent 後，你可以為本課加入快速的部署後健康檢查，使用現成目錄中的 `TravelAgent` 項目 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

---

## 上一課

[課程設定](../00-course-setup/README.md)

## 下一課

[探索 Agentic Framework](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->