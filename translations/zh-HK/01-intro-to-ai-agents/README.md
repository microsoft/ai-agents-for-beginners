[![AI 代理簡介](../../../translated_images/zh-HK/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(點擊上圖觀看本課程影片)_

# AI 代理及代理用例簡介

歡迎來到 **AI 代理初學者** 課程！本課程將為您提供基礎知識 — 以及真實可用的程式碼 — 讓您能從零開始構建 AI 代理。

歡迎來 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 打聲招呼 — 這裡聚集了許多學習者及 AI 建構者，樂於解答問題。

在我們開始構建之前，先確保您明白 AI 代理 <em>是什麼</em>，以及何時適合使用它們。

---

## 簡介

本課涵蓋內容：

- 什麼是 AI 代理，以及它們的不同類型
- 哪類任務最適合使用 AI 代理
- 設計代理解決方案時的核心構建模組

## 學習目標

完成本課後，您應能：

- 解釋什麼是 AI 代理及它與一般 AI 解決方案的差異
- 知道何時使用 AI 代理（以及何時不該使用）
- 為現實問題繪製一個基本的代理解決方案設計

---

## 定義 AI 代理及 AI 代理類型

### 什麼是 AI 代理？

可以用這個簡單方式來理解：

> **AI 代理是讓大型語言模型（LLMs）實際「執行任務」的系統 — 給予它們工具與知識去作用於世界，而不只是回應提示。**

我們來拆解說明：

- <strong>系統</strong> — AI 代理不只是單一事物。它是多個部分共同運作的集合。每個代理的核心有三個組件：
  - <strong>環境</strong> — 代理工作的空間。例如旅遊訂票代理的環境就是訂票平台本身。
  - <strong>感測器</strong> — 代理如何讀取環境當前狀態。旅遊代理可能會檢查飯店可用房型或航班價格。
  - <strong>執行器</strong> — 代理如何行動。旅遊代理可能訂房、發送確認，或取消預訂。

![什麼是 AI 代理？](../../../translated_images/zh-HK/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> — 代理存在於 LLM 出現之前，但 LLM 使現代代理強大。它們理解自然語言、推理上下文，能把模糊的用戶需求轉成具體執行計劃。

- <strong>執行動作</strong> — 沒有代理系統時，LLM 只會產生文字；在代理系統中，LLM 實際能 <em>執行</em> 步驟 — 搜尋資料庫、呼叫 API、發送訊息。

- <strong>工具存取</strong> — 代理可用的工具取決於（1）運行的環境，（2）開發者給予的權限。旅遊代理可能能搜尋航班但不能編輯客戶資料 — 全看您如何連接。

- <strong>記憶與知識</strong> — 代理可擁有短期記憶（當前對話）與長期記憶（客戶資料庫、過往互動）。旅遊代理可能「記得」您偏好靠窗座位。

---

### 不同類型的 AI 代理

並非所有代理都一樣。以旅遊訂票代理為例，我們來了解主要類型：

| <strong>代理類型</strong> | <strong>功能</strong> | <strong>旅遊代理範例</strong> |
|---|---|---|
| <strong>簡單反射代理</strong> | 遵循硬編碼規則 — 無記憶、無規劃。 | 收到投訴郵件 → 轉發客服。就這樣。 |
| <strong>基於模型的反射代理</strong> | 保持世界內部模型並隨變化更新。 | 追蹤歷史航班價格，標記突然變貴的路線。 |
| <strong>基於目標的代理</strong> | 有明確目標，逐步找出達成方法。 | 從您目前地點訂完整行程（航班、車輛、飯店）到目的地。 |
| <strong>基於效用的代理</strong> | 不只找出 <em>一個</em> 解決方案，而是透過權衡找到 <em>最佳</em> 解決方案。 | 平衡成本與便利，找出最符合您偏好的行程。 |
| <strong>學習型代理</strong> | 根據回饋持續改進。 | 根據旅後調查結果調整未來訂票建議。 |
| <strong>分層代理</strong> | 高階代理將工作拆解成子任務，委派給低階代理執行。 | 「取消行程」請求會拆成：取消航班、取消飯店、取消租車 — 各由子代理處理。 |
| **多代理系統 (MAS)** | 多個獨立代理合作或競爭。 | 合作型：不同代理分管飯店、航班和娛樂。競爭型：多代理競爭填補飯店房間，爭取最佳價格。 |

微軟平台也依據誰來管控流程 — 決定下一步行動的邏輯器 — 來分類代理。這些平台分類與上面的行為型分類不同：您的旅遊助理可以使用微軟的管控，或是您自己寫的程式。請參考[在第二課「微軟代理類型介紹」](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)比較不同選項。

---

## 何時該用 AI 代理

只是因為您 <em>可以</em> 使用 AI 代理，不代表您 <em>總是應該</em> 使用。以下狀況是代理特別優秀的時機：

![何時使用 AI 代理？](../../../translated_images/zh-HK/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> — 解決問題的步驟無法預先編程，需由 LLM 動態推理求解路徑。
- <strong>多步驟流程</strong> — 任務需多輪使用工具，不只是單次查詢或生成。
- <strong>持續改進</strong> — 希望系統能根據用戶回應或環境信號變得更智能。

本課稍後的 **打造可信賴 AI 代理** 課程會更深入解析何時（及何時不）使用 AI 代理。

---

## 代理解決方案基礎

### 代理開發

建立代理時，第一件事是定義 <em>它能做什麼</em> — 也就是它的工具、行動與行為。

本課程使用 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 由 OpenAI、Mistral、Meta (Llama) 等供應商提供的模型
- 來自 Tripadvisor 等供應商的授權資料
- 標準化 OpenAPI 3.0 工具定義格式

### 代理模式

您透過提示與 LLM 通訊。使用代理時，無法全部手工撰寫每個提示 — 代理需跨多步行動。這時就用到 <strong>代理模式</strong>。它們是可重用的策略，用於更大規模且可靠地提示與管控 LLM。

本課程架構圍繞最常見且有用的代理模式。

### 代理框架

代理框架提供開發者現成範本、工具及基礎設施以建構代理，使得：

- 連接工具與功能變得更簡單
- 監控代理行為（出錯時也能除錯）
- 多個代理間的協作更容易

本課程聚焦於用於生產的 **Microsoft Agent Framework (MAF)**。

---

## 程式碼範例

想親眼見識嗎？這是本課的程式碼範例：

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加答疑時段、向社群提問 AI 代理問題。


---

## 代理煙霧測試（選用）

完成 [第16課部署代理](../16-deploying-scalable-agents/README.md)後，您可以對本課的 `TravelAgent` 使用現成的清單 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) 加入快速部署後的健康檢查。請參考 [`tests/README.md`](../tests/README.md) 掌握執行方式。

---

## 上一課

[課程設置](../00-course-setup/README.md)

## 下一課

[探索代理框架](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->