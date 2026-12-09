[![AI 代理程式簡介](../../../translated_images/zh-TW/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(點選上方圖片，觀看本課影片)_

# AI 代理程式與代理程式使用情境簡介

歡迎參加 **初學者 AI 代理程式** 課程! 本課程提供基礎知識與可實際運作的程式碼，協助你從頭開始建置 AI 代理程式。

歡迎加入 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> ——這裡有許多學習者和 AI 建置者，樂於回答問題。

在開始建置之前，先確定我們真正了解 AI 代理程式 <em>是什麼</em> 以及何時適合使用。

---

## 簡介

本課程涵蓋：

- AI 代理程式是什麼，以及有哪些不同類型
- AI 代理程式最適合處理哪些類型的工作
- 設計代理式解決方案時會用到的核心構成要素

## 學習目標

完成本課程後，你應該能夠：

- 說明 AI 代理程式是什麼，以及它與一般 AI 解決方案有何不同
- 了解何時該使用 AI 代理程式 (以及何時不該使用)
- 針對實際問題草擬基本的代理式解決方案設計

---

## 定義 AI 代理程式與 AI 代理程式類型

### 什麼是 AI 代理程式？

可以用這個簡單的方式來理解：

> **AI 代理程式是一種讓大型語言模型 (LLM) 真正 <em>採取行動</em> ——透過提供工具與知識，讓它們能對世界採取行動，而不只是回應提示詞.**

讓我們仔細說明一下：

- <strong>系統</strong> ——AI 代理程式並非單一事物，而是由多個部分協同運作所組成。每個代理程式的核心都有三個部分：
  - <strong>環境</strong> ——代理程式運作的空間。以旅遊預訂代理程式為例，就是預訂平台本身。
  - <strong>感測器</strong> ——代理程式讀取環境目前狀態的方式。我們的旅遊代理程式可能會查詢飯店空房或機票價格。
  - <strong>致動器</strong> ——代理程式採取行動的方式。旅遊代理程式可能會預訂房間、傳送確認通知或取消預訂。

![什麼是 AI 代理程式？](../../../translated_images/zh-TW/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> ——AI 代理程式在 LLM 出現之前就已存在，但 LLM 讓現代代理程式變得如此強大。它們能理解自然語言、推理上下文，並將模糊的使用者請求轉化為具體的行動計畫。

- <strong>執行動作</strong> ——沒有代理程式系統時，LLM 只會產生文字。在代理程式系統中，LLM 則能真正 <em>執行</em> 各個步驟——例如搜尋資料庫、呼叫 API、傳送訊息。

- <strong>存取工具</strong> ——代理程式能使用哪些工具，取決於 (1) 它所運行的環境，以及 (2) 開發人員選擇提供給它的工具。旅遊代理程式可能可以搜尋航班，卻不能編輯客戶資料——一切取決於你如何設定。

- **記憶＋知識** ——代理程式可以具備短期記憶 (目前的對話) 以及長期記憶 (例如客戶資料庫、過往互動)。旅遊代理程式可能會「記得」你偏好靠窗座位。

---

### 不同類型的 AI 代理程式

並非所有代理程式都以相同方式建置。以下以旅遊預訂代理程式為例，介紹幾種主要類型：

| <strong>代理程式類型</strong> | <strong>功能</strong> | <strong>旅遊代理程式範例</strong> |
|---|---|---|
| <strong>簡單反射式代理程式</strong> | 遵循硬編碼規則——沒有記憶，也不會規劃。 | 看到客訴電子郵件 → 轉寄給客服。就這樣。 |
| <strong>模型式反射代理程式</strong> | 維持對世界的內部模型，並隨情況變化更新。 | 追蹤過往機票價格，並標示價格突然變高的航線。 |
| <strong>目標式代理程式</strong> | 設定目標，並逐步找出達成目標的方法。 | 預訂完整旅程 (包括航班、租車、飯店) 從你目前的位置出發，前往目的地。 |
| <strong>效用式代理程式</strong> | 不只尋找 <em>一個</em> 解決方案，還會權衡取捨，找出 <em>最佳</em> 方案。 | 在成本與便利性之間取得平衡，找出最符合你偏好的旅程。 |
| <strong>學習型代理程式</strong> | 透過回饋學習，隨時間逐漸進步。 | 根據旅程結束後的調查結果，調整未來的預訂建議。 |
| <strong>階層式代理程式</strong> | 高階代理程式將工作拆分為子任務，並交由低階代理程式處理。 | 「取消行程」請求會拆分為：取消航班、取消飯店、取消租車——各由一個子代理程式處理。 |
| **多代理程式系統 (MAS)** | 多個獨立代理程式共同合作 (或彼此競爭). | 合作：不同代理程式分別處理飯店、航班和娛樂活動。競爭：多個代理程式競相以最優惠的價格訂滿飯店客房。 |

Microsoft 平台也會依據由誰負責執行協調流程——也就是決定下一步要執行什麼的邏輯——來分類代理程式。這些平台選項與上述依行為區分的類型是分開的：你的旅遊助理可以採用 Microsoft 的協調流程，也可以使用自己的程式碼。如需比較各個選項，請參閱 [第 02 課：Microsoft Agent 類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 何時使用 AI 代理程式

你 <em>能</em> 使用 AI 代理程式，不代表你總是 <em>應該</em>. 以下是代理程式特別有用的情況：

![何時使用 AI 代理程式？](../../../translated_images/zh-TW/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> ——問題的解決步驟無法預先編寫成程式時。你需要 LLM 動態找出處理方式。
- <strong>多步驟流程</strong> 需要在多個回合中使用工具的工作，而不只是單次查詢或內容生成。
- <strong>持續改進</strong> ——希望系統能根據使用者回饋或環境訊號變得更聰明時。

我們會在稍後的 (更深入探討何時應該使用 <em>不該使用</em>) AI 代理程式；請參閱本課程中的 **建置值得信賴的 AI 代理程式** 課程。

---

## 代理式解決方案基礎

### 代理程式開發

建置代理程式時，首先要定義 <em>它能做什麼</em> ——包括它的工具、動作和行為。

本課程會使用 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 來自 OpenAI、Mistral 和 Meta 等提供者的模型 (Llama)
- 來自 Tripadvisor 等提供者的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### 代理式模式

你會透過提示詞與 LLM 溝通。使用代理程式時，你無法總是手動撰寫每一個提示詞——代理程式需要在多個步驟中採取行動。這時就需要 <strong>代理式模式</strong> 。這些模式是可重複使用的策略，能以更具擴展性且可靠的方式提示及協調 LLM。

本課程以最常見且實用的代理式模式為架構。

### 代理式架構

代理式架構為開發人員提供建置代理程式所需的現成範本、工具和基礎架構，讓以下工作更容易：

- 串接工具與功能
- 觀察代理程式的運作情形 (並在出錯時進行偵錯)
- 協同運作多個代理程式

本課程著重介紹 **Microsoft Agent Framework (MAF)** 以建置可供正式環境使用的代理程式。

---

## 程式碼範例

執行 Python 筆記本之前，請先完成 [課程設定與登入檢查](../00-course-setup/README.md#verify-your-setup)。只要使用能存取 Foundry 專案的個人 Microsoft 帳戶即可。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加線上答疑時段，並向社群詢問 AI 代理程式相關問題。


---

## 測試此代理程式 (選用)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)部署代理程式後，你可以為本課程的 `TravelAgent` 搭配現成的目錄 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)加入快速的部署後健康狀態檢查。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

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