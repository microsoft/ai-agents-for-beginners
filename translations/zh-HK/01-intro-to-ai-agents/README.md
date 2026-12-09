[![AI 代理入門](../../../translated_images/zh-HK/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(按一下上方圖片，觀看本課程的影片)_

# AI 代理簡介及其應用案例

歡迎參加 **初學者 AI 代理課程** 課程! 本課程會提供基礎知識，以及可實際運作的程式碼，助你從零開始建構 AI 代理。

歡迎到 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 打聲招呼 — 這裏有許多學員和 AI 開發者，樂意解答你的問題。

開始動手建構之前，先確保我們真正明白 AI 代理 <em>是甚麼</em> 以及何時適合使用。

---

## 簡介

本課程涵蓋以下內容：

- 甚麼是 AI 代理，以及有哪些不同類型
- 哪些類型的工作最適合由 AI 代理處理
- 設計代理式解決方案時會用到的核心構件

## 學習目標

完成本課程後，你應該能夠：

- 解釋甚麼是 AI 代理，以及它與一般 AI 解決方案有何不同
- 知道何時應使用 AI 代理 (以及何時不應使用)
- 為現實世界的問題構思基本的代理式解決方案設計

---

## 定義 AI 代理及其類型

### 甚麼是 AI 代理？

簡單來說，可以這樣理解：

> **AI 代理是一種讓大型語言模型 (LLM) 真正 <em>採取行動</em> 的系統 — 透過提供工具和知識，讓模型能夠對世界採取行動，而不只是回應提示.**

讓我們深入了解一下：

- <strong>系統</strong> — AI 代理並非單一事物，而是由多個部分組合而成、共同運作的系統。每個代理的核心都包含三個部分：
  - <strong>環境</strong> — 代理運作的空間。以旅遊預訂代理為例，這就是預訂平台本身。
  - <strong>感應器</strong> — 代理讀取環境目前狀態的方式。我們的旅遊代理可能會查看酒店供應情況或機票價格。
  - <strong>致動器</strong> — 代理採取行動的方式。旅遊代理可能會預訂房間、發送確認訊息，或取消預訂。

![甚麼是 AI 代理？](../../../translated_images/zh-HK/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> — LLM 出現之前已有代理，但 LLM 令現代代理變得如此強大。它們能理解自然語言、推理上下文，並將含糊的使用者要求轉化為具體的行動計劃。

- <strong>執行操作</strong> — 沒有代理系統時，LLM 只會生成文字。在代理系統中，LLM 實際上可以 <em>執行</em> 各個步驟 — 搜尋資料庫、呼叫 API、發送訊息。

- <strong>存取工具</strong> — 代理可以使用哪些工具，取決於 (1) 它所運行的環境，以及 (2) 開發人員選擇提供哪些工具。旅遊代理可能可以搜尋航班，但不能編輯客戶記錄 — 一切都取決於你如何設定。

- **記憶 + 知識** — 代理可以具備短期記憶 (目前的對話) 和長期記憶 (客戶資料庫、過往互動)。旅遊代理可能會「記住」你喜歡靠窗座位。

---

### 不同類型的 AI 代理

並非所有代理的建構方式都一樣。以下以旅遊預訂代理為例，介紹主要類型：

| <strong>代理類型</strong> | <strong>功能</strong> | <strong>旅遊代理示例</strong> |
|---|---|---|
| <strong>簡單反射式代理</strong> | 遵循硬編碼規則 — 沒有記憶，也不會規劃。 | 收到投訴電郵 → 轉發給客戶服務部。就這樣。 |
| <strong>基於模型的反射式代理</strong> | 保留世界的內部模型，並隨情況變化更新。 | 追蹤歷史機票價格，並標示價格突然變高的航線。 |
| <strong>目標導向代理</strong> | 心中有一個目標，並逐步找出達成目標的方法。 | 預訂完整旅程 (機票、租車、酒店) 從你目前的位置出發，帶你前往目的地。 |
| <strong>效用導向代理</strong> | 不只尋找 <em>一個</em> 解決方案 — 還會權衡各種取捨，找出 <em>最佳</em> 方案。 | 權衡成本與便利程度，找出最符合你偏好的行程。 |
| <strong>學習型代理</strong> | 透過從回饋中學習，逐漸改進。 | 根據旅程後問卷的結果，調整日後的預訂建議。 |
| <strong>階層式代理</strong> | 高層代理會把工作拆分成子工作，再委派給低層代理。 | 「取消旅程」要求會拆分為取消航班、取消酒店和取消租車 — 分別由子代理處理。 |
| **多代理系統 (MAS)** | 多個獨立代理共同合作 (或互相競爭). | 協作：不同代理分別處理酒店、航班和娛樂活動。競爭：多個代理競相以最優惠價格預訂酒店客房。 |

Microsoft 平台亦會按負責執行協調工作的角色分類代理 — 這套邏輯會決定下一步要執行甚麼。這些平台選擇與上述按行為劃分的類型各不相同：你的旅遊助理可以使用 Microsoft 的協調功能，也可以使用你自己的程式碼。請參閱 [第 02 課的 Microsoft 代理類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 何時使用 AI 代理

你 <em>可以</em> 使用 AI 代理，並不代表你總是 <em>應該</em>. 使用。以下是代理特別有用的情況：

![何時使用 AI 代理？](../../../translated_images/zh-HK/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> — 解決問題的步驟無法預先編寫成程式時，就需要 LLM 動態找出解決方法。
- <strong>多步驟流程</strong> — 需要在多個回合中使用工具，而非只進行單次查詢或生成內容的任務。
- <strong>持續改進</strong> — 你希望系統根據使用者回饋或環境訊號變得更聰明時。

我們會在課程稍後深入探討何時 (以及何時 <em>不</em>) 應使用 AI 代理，詳情請參閱 **建構可信賴的 AI 代理** 一課。

---

## 代理式解決方案基礎

### 代理開發

建構代理時，首先要界定 <em>它能做甚麼</em> — 包括它的工具、動作和行為。

本課程使用 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 來自 OpenAI、Mistral 和 Meta 等供應商的模型 (Llama)
- 來自 Tripadvisor 等供應商的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### 代理式模式

你透過提示與 LLM 溝通。使用代理時，你不能總是手動編寫每個提示 — 代理需要跨越多個步驟採取行動。這就是 <strong>代理式模式</strong> 發揮作用的地方。它們是可重複使用的策略，能以更具擴展性和可靠性的方式提示及協調 LLM。

本課程以最常見、最實用的代理式模式為架構。

### 代理式架構

代理式架構為開發人員提供可直接使用的範本、工具和基礎設施，讓建構代理更容易：

- 連接工具和功能
- 觀察代理正在執行的操作 (並在出錯時進行偵錯)
- 讓多個代理協作

本課程會使用 **Microsoft Agent Framework (MAF)** 來建構適用於正式環境的代理。

---

## 程式碼範例

執行 Python 筆記本之前，請先完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。只要擁有可存取 Foundry 專案的個人 Microsoft 帳戶即可。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加辦公時間，並在社群中獲得 AI 代理問題的解答。


---

## 對此代理進行快速測試 (選修)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)部署代理後，你可以使用現成的目錄，為本課的 `TravelAgent` 代理 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)新增快速的部署後健康檢查。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

---

## 上一課

[課程設定](../00-course-setup/README.md)

## 下一課

[探索代理式架構](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->