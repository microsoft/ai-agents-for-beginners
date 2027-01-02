[![AI 代理入門](../../../translated_images/zh-MO/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(點擊上方圖片觀看本課程影片)_

# AI 代理簡介及代理應用案例

歡迎參加 **AI 代理入門** 課程! 本課程會為你提供基礎知識，以及可實際運作的程式碼，助你從零開始建立 AI 代理。

歡迎到 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 跟大家打聲招呼——這裏有許多學習者和 AI 建構者，樂意解答你的問題。

開始建構之前，讓我們先確保真正明白 AI 代理 <em>是甚麼</em> 以及何時適合使用。

---

## 簡介

本課程會涵蓋：

- 甚麼是 AI 代理，以及有哪些不同類型
- 哪些任務最適合由 AI 代理處理
- 設計代理式方案時會用到的核心組成部分

## 學習目標

完成本課程後，你應能夠：

- 說明甚麼是 AI 代理，以及它與一般 AI 方案有何不同
- 了解何時應使用 AI 代理 (以及何時不應使用)
- 為現實世界的問題勾畫基本的代理式方案設計

---

## 定義 AI 代理及其類型

### 甚麼是 AI 代理？

可以用一個簡單的方式來理解：

> **AI 代理是讓大型語言模型 (（LLM）) 真正 <em>採取行動</em> 的系統——透過賦予它們工具和知識，讓它們能夠對現實世界採取行動，而不只是回應提示.**

讓我們進一步拆解：

- <strong>系統</strong> ——AI 代理並非單一事物，而是由多個部分協同運作的集合。每個代理的核心都有三個部分：
  - <strong>環境</strong> ——代理運作的空間。對旅遊預訂代理而言，這就是預訂平台本身。
  - <strong>感測器</strong> ——代理讀取環境目前狀態的方式。我們的旅遊代理可能會查詢酒店空房情況或機票價格。
  - <strong>致動器</strong> ——代理採取行動的方式。旅遊代理可能會預訂房間、發送確認通知，或取消預約。

![甚麼是 AI 代理？](../../../translated_images/zh-MO/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> ——在 LLM 出現之前已有代理，但 LLM 令現代代理變得如此強大。它們能理解自然語言、推理上下文，並把含糊的使用者要求轉化為具體的行動計劃。

- <strong>執行動作</strong> ——沒有代理系統時，LLM 只會生成文字。在代理系統中，LLM 則可以真正 <em>執行</em> 不同步驟——例如搜尋資料庫、呼叫 API、發送訊息。

- <strong>存取工具</strong> ——代理可使用哪些工具，取決於 (1) 它所運行的環境，以及 (2) 開發人員選擇提供哪些工具。旅遊代理可能可以搜尋航班，但不能編輯客戶記錄——一切取決於你如何接駁和設定。

- **記憶 + 知識** ——代理可以具備短期記憶 (即目前的對話) 以及長期記憶 (例如客戶資料庫、過往互動)。旅遊代理可能會「記住」你偏好靠窗座位。

---

### 不同類型的 AI 代理

並非所有代理都以相同方式建構。以下以旅遊預訂代理為例，介紹主要類型：

| <strong>代理類型</strong> | <strong>功能</strong> | <strong>旅遊代理示例</strong> |
|---|---|---|
| <strong>簡單反射式代理</strong> | 遵循硬編碼規則——沒有記憶，也不會規劃。 | 看到投訴電郵 → 轉交客戶服務部。就這樣。 |
| <strong>基於模型的反射式代理</strong> | 維持對世界的內部模型，並隨情況變化更新。 | 追蹤歷來機票價格，並標示價格突然變高的航線。 |
| <strong>目標導向代理</strong> | 心中有明確目標，並逐步找出達成目標的方法。 | 預訂完整旅程 (包括機票、租車、酒店) 從你目前所在的位置出發，前往目的地。 |
| <strong>效用導向代理</strong> | 不只尋找 <em>一個</em> 方案——還會權衡各種取捨，找出 <em>最佳</em> 方案。 | 在成本與便利之間取得平衡，找出最符合你偏好的行程。 |
| <strong>學習型代理</strong> | 透過吸收回饋，隨時間不斷改進。 | 根據旅程結束後的問卷結果，調整日後的預訂建議。 |
| <strong>階層式代理</strong> | 高層代理會把工作拆分為子任務，並委派給較低層的代理。 | 「取消旅程」要求會拆分為：取消機票、取消酒店、取消租車——每項工作均由子代理處理。 |
| **多代理系統 (MAS)** | 多個獨立代理共同合作 (或互相競爭). | 合作：不同代理分別負責酒店、航班和娛樂活動。競爭：多個代理競相以最佳價格訂滿酒店房間。 |

Microsoft 平台亦會按負責執行協調工作的主體來分類代理——協調工作就是決定下一步要執行甚麼的邏輯。這些平台選擇與上述按行為劃分的類型各自獨立：你的旅遊助理可以使用 Microsoft 的協調機制，亦可以使用你自己的程式碼。請在 [第 02 課的 Microsoft 代理類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 何時使用 AI 代理

即使你 <em>可以</em> 使用 AI 代理，也不代表你總是 <em>應該</em>. 使用。以下情況最能發揮代理的優勢：

![何時使用 AI 代理？](../../../translated_images/zh-MO/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> ——當問題的解決步驟無法預先編寫時，你需要 LLM 動態找出解決路徑。
- <strong>多步驟流程</strong> ——需要在多個回合中使用工具的任務，而非只需一次查詢或生成內容。
- <strong>隨時間改進</strong> ——當你希望系統根據使用者回饋或環境訊號變得更智能時。

我們會在課程後面的 (中深入探討何時 <em>不應</em>) 使用 AI 代理，以及何時應該使用，該課程名為 **建立值得信賴的 AI 代理** 。

---

## 代理式方案基礎

### 代理開發

建立代理時，首先要定義 <em>它能做甚麼</em> ——包括它的工具、動作和行為。

本課程會以 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 來自 OpenAI、Mistral 和 Meta 等供應商的模型 (Llama)
- 來自 Tripadvisor 等供應商的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### 代理式模式

你會透過提示與 LLM 溝通。使用代理時，你未必能為每個提示手動精心編寫內容——代理需要跨越多個步驟採取行動。這就是 <strong>代理式模式</strong> 發揮作用的地方。它們是可重複使用的策略，讓你以更具擴展性、更可靠的方式提示和協調 LLM。

本課程以最常見、最實用的代理式模式為架構。

### 代理式框架

代理式框架為開發人員提供現成的範本、工具和基礎架構，用以建構代理。這些框架讓以下工作變得更容易：

- 接駁工具和功能
- 觀察代理正在執行的工作 (並在出錯時進行除錯)
- 讓多個代理協同合作

本課程會以 **Microsoft Agent Framework (（MAF）)** 來建構可投入生產環境的代理。

---

## 程式碼範例

執行 Python notebook 前，請先完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。只要個人 Microsoft 帳戶可以存取 Foundry 專案便已足夠。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並向社群提出你的 AI 代理問題。


---

## 對此代理進行冒煙測試 (選修)

學會在 [第 16 課](../16-deploying-scalable-agents/README.md)部署代理後，你可以為本課程的 `TravelAgent` 使用現成目錄 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)加入快速的部署後健康檢查。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

---

## 上一課

[課程設定](../00-course-setup/README.md)

## 下一課

[探索代理式框架](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->