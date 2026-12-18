[![AI Agent 入門](../../../translated_images/zh-TW/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(點擊上方圖片觀看本課程影片)_

# AI Agent 簡介與 Agent 使用案例

歡迎參加 **AI Agent 入門** 課程! 本課程將提供基礎知識和實際可用的程式碼，協助你從頭開始建置 AI Agent。

歡迎來到 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> — 這裡聚集了許多學習者和 AI 建置者，大家都樂於回答問題。

在開始建置之前，讓我們先確認自己真正了解 AI Agent <em>是什麼</em> 以及何時適合使用 AI Agent。

---

## 簡介

本課程將涵蓋：

- AI Agent 是什麼，以及有哪些不同類型
- 哪些任務最適合交由 AI Agent 處理
- 設計代理式解決方案時會用到的核心組成

## 學習目標

完成本課程後，你應該能夠：

- 說明 AI Agent 是什麼，以及它與一般 AI 解決方案有何不同
- 知道何時該使用 AI Agent (以及何時不該使用)
- 針對真實世界的問題，勾勒出基本的代理式解決方案設計

---

## 定義 AI Agent 與 AI Agent 類型

### 什麼是 AI Agent？

可以用以下簡單方式來理解：

> **AI Agent 是一種讓大型語言模型 (LLM) 真正 <em>採取行動</em> 的系統 — 透過提供工具和知識，讓它們能對世界採取行動，而不只是回應提示.**

讓我們進一步拆解：

- <strong>系統</strong> — AI Agent 並非單一事物，而是由多個部分協同運作的集合。每個 Agent 的核心都有三個部分：
  - <strong>環境</strong> — Agent 工作的空間。以旅遊預訂 Agent 為例，這就是預訂平台本身。
  - <strong>感測器</strong> — Agent 讀取環境目前狀態的方式。旅遊 Agent 可能會查看飯店空房狀況或航班價格。
  - <strong>致動器</strong> — Agent 採取行動的方式。旅遊 Agent 可能會預訂房間、傳送確認訊息或取消預約。

![什麼是 AI Agent？](../../../translated_images/zh-TW/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> — LLM 出現之前就有 Agent，但 LLM 讓現代 Agent 的能力大幅提升。它們能理解自然語言、推理上下文，並將模糊的使用者要求轉換為具體的行動計畫。

- <strong>執行動作</strong> — 沒有 Agent 系統時，LLM 只會產生文字。在 Agent 系統中，LLM 則能實際 <em>執行</em> 步驟 — 例如搜尋資料庫、呼叫 API、傳送訊息。

- <strong>存取工具</strong> — Agent 能使用哪些工具，取決於 (1) 它執行所在的環境，以及 (2) 開發人員選擇提供哪些工具。旅遊 Agent 可能可以搜尋航班，卻不能編輯客戶資料 — 一切都取決於你如何設定。

- <strong>記憶與知識</strong> — Agent 可以具備短期記憶 (也就是目前的對話) 以及長期記憶 (例如客戶資料庫、過往互動紀錄)。旅遊 Agent 可能會「記得」你偏好靠窗座位。

---

### 不同類型的 AI Agent

並非所有 Agent 的建置方式都相同。以下以旅遊預訂 Agent 為例，說明主要類型：

| **Agent 類型** | <strong>功能</strong> | **旅遊 Agent 範例** |
|---|---|---|
| **簡單反射式 Agent** | 遵循硬編碼規則 — 沒有記憶，也不會規劃。 | 看到客訴電子郵件 → 轉寄給客服。就這樣。 |
| **模型式反射 Agent** | 保留世界的內部模型，並隨著情況變化更新模型。 | 追蹤歷史機票價格，並標示價格突然變高的航線。 |
| **目標式 Agent** | 以目標為導向，逐步找出達成目標的方法。 | 預訂完整行程 (包含航班、租車、飯店) 從你目前的位置出發，前往目的地。 |
| **效用式 Agent** | 不只尋找 <em>一個</em> 解決方案 — 而是權衡各種取捨，找出 <em>最佳</em> 方案。 | 權衡成本與便利性，找出最符合你偏好的行程。 |
| **學習型 Agent** | 透過從回饋中學習，隨著時間推移不斷進步。 | 根據行程後問卷結果，調整未來的預訂建議。 |
| **階層式 Agent** | 高階 Agent 將工作拆解為子任務，並委派給低階 Agent。 | 「取消行程」要求會拆分為取消航班、取消飯店、取消租車 — 每項都由子 Agent 處理。 |
| **多 Agent 系統 (MAS)** | 多個獨立的 Agent 協同工作 (或彼此競爭). | 協作式：不同 Agent 分別處理飯店、航班和娛樂活動。競爭式：多個 Agent 競相以最優惠價格訂到飯店房間。 |

Microsoft 平台也會依據負責執行協調工作的對象來分類 Agent — 也就是決定下一步執行什麼的邏輯。這些平台選項與上述依行為劃分的類型不同：你的旅遊助理可以使用 Microsoft 的協調機制，也可以使用自己的程式碼。在 [第 02 課的 Microsoft Agent 類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 中比較各種選項。

僅僅因為你 <em>可以</em> 使用 AI Agent，並不代表你總是 <em>應該</em>. 這麼做。以下是 Agent 特別能發揮所長的情境：

![何時該使用 AI Agent？](../../../translated_images/zh-TW/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> — 無法預先編寫解題步驟的問題。你需要 LLM 動態找出解決途徑。
- <strong>多步驟流程</strong> — 需要在多個回合中使用工具的任務，而不只是單次查詢或生成。
- <strong>隨時間持續改進</strong> — 希望系統根據使用者回饋或環境訊號變得更聰明時。

我們稍後會在 (以及何時 <em>不該</em>) 使用 AI Agent 的相關內容中深入探討 **打造值得信賴的 AI Agent** 課程。

---

## 代理式解決方案基礎

### Agent 開發

建置 Agent 時，首先要定義 <em>它能做什麼</em> — 包括它的工具、動作和行為。

本課程以 **Microsoft Foundry Agent Service** 作為主要平台，支援：

- 來自 OpenAI、Mistral 和 Meta 等供應商的模型 (Llama)
- 來自 Tripadvisor 等供應商的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### 代理式模式

你可以透過提示與 LLM 溝通。使用 Agent 時，你無法總是手動精心編寫每個提示 — Agent 必須能跨越多個步驟採取行動。這就是 <strong>代理式模式</strong> 的用武之地。這些是可重複使用的策略，能以更具擴充性且可靠的方式提示及協調 LLM。

本課程以最常見且實用的代理式模式為架構。

### 代理式架構

代理式架構為開發人員提供建置 Agent 所需的現成範本、工具和基礎架構，讓你更容易：

- 串接工具與功能
- 觀察 Agent 正在執行的工作 (並在出錯時進行偵錯)
- 讓多個 Agent 協同合作

本課程將著重介紹 **Microsoft Agent Framework (MAF)** 以建置可投入正式環境的 Agent。

---

## 程式碼範例

執行 Python 筆記本之前，請先完成 [課程設定與登入檢查](../00-course-setup/README.md#verify-your-setup)。只要是能存取 Foundry 專案的個人 Microsoft 帳戶即可。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加線上諮詢時段，並在社群中獲得 AI Agent 相關問題的解答。


---

## 對此 Agent 進行冒煙測試 (選用)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)部署 Agent 後，你可以為本課程的 Agent 加上快速的部署後健康檢查，使用現成目錄中的 `TravelAgent` 項目 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

---

## 上一課

[課程設定](../00-course-setup/README.md)

## 下一課

[探索代理式架構](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->