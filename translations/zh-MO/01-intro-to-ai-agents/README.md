[![Intro to AI Agents](../../../translated_images/zh-MO/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(點擊上方圖片觀賞本課程影片)_

# AI 代理與代理使用案例介紹

歡迎來到 **初學者 AI 代理** 課程！本課程將帶給你基礎知識及實作範例程式碼，讓你能從零開始建立 AI 代理。

歡迎到 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 跟大家打聲招呼——這裡充滿願意回答問題的學習者與 AI 開發者。

在我們開始動手打造前，先確定你真正了解 AI 代理是什麼，以及什麼情境適合使用 AI 代理。

---

## 介紹

本課講授內容：

- 什麼是 AI 代理，以及不同種類
- AI 代理最適合處理哪些任務
- 設計代理解決方案的核心組件

## 學習目標

本課結束後，你應該能夠：

- 解釋 AI 代理是什麼，以及它和一般 AI 解決方案有何不同
- 知道何時該使用 AI 代理（以及何時不該）
- 構思一個針對實際問題的基礎代理解決方案設計

---

## 定義 AI 代理及 AI 代理類型

### 什麼是 AI 代理？

這裡有個簡單理解方式：

> **AI 代理是系統，能讓大型語言模型（LLM）不只是「回應提示」，而是 <em>實際執行任務</em> —— 給它們工具和知識去對世界採取行動。**

我們稍微拆解說明：

- <strong>系統</strong> — AI 代理不只是單一東西。它是一組部件協同運作。本質上，每個代理都有三個部分：
  - <strong>環境</strong> — 代理所工作的空間。對於旅遊訂票代理，這指的就是訂票平台本身。
  - <strong>感應器</strong> — 代理用來讀取環境狀態的方式。我們的旅遊代理可能會查看飯店是否有空房或航班價格。
  - <strong>執行器</strong> — 代理採取行動的方式。旅遊代理可能訂房、發送確認信或取消訂單。

![What Are AI Agents?](../../../translated_images/zh-MO/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> — 代理存在於 LLM 出來之前，但 LLM 讓現代代理變得強大。它們能理解自然語言、推理上下文，並將模糊的使用者請求轉成具體的行動計劃。

- <strong>執行動作</strong> — 沒有代理系統時，LLM 只能生成文字。在代理系統內，LLM 可實際<em>執行</em>步驟——搜尋資料庫、呼叫 API、發送訊息。

- <strong>工具使用權限</strong> — 代理可用的工具依據 (1) 它執行的環境，以及 (2) 開發者給它什麼。例如旅遊代理可能能搜尋航班但無法編輯客戶資料——這全憑你設定。

- <strong>記憶及知識</strong> — 代理能擁有短期記憶（當下對話）與長期記憶（客戶資料庫、過去互動）。旅遊代理可能「記得」你偏好窗邊座位。

---

### 不同類型的 AI 代理

代理不是都一樣。以下列出主要類型，用旅遊訂票代理舉例：

| <strong>代理類型</strong> | <strong>功能說明</strong> | <strong>旅遊代理範例</strong> |
|---|---|---|
| <strong>簡單反射代理</strong> | 遵循硬編碼規則 — 無記憶、無規劃。 | 收到抱怨郵件 → 轉寄客服。就這樣。 |
| <strong>基於模型的反射代理</strong> | 擁有內部世界模型並隨變化更新。 | 追蹤歷史航班價格，標示突然漲價路線。 |
| <strong>目標導向代理</strong> | 心中有目標，按步驟找達成方法。 | 從你現在位置訂完整旅程（航班、車輛、飯店）到達目的地。 |
| <strong>效用導向代理</strong> | 不只是找<em>一個</em>解決方法，而是衡量權衡找到<em>最佳</em>方案。 | 平衡成本和便利性，找到最符合偏好的行程。 |
| <strong>學習型代理</strong> | 透過反饋隨時間改進。 | 根據旅後問卷調整未來訂票推薦。 |
| <strong>階層式代理</strong> | 高階代理拆解任務與分派給低階代理。 | 「取消旅程」請求拆成：取消航班、取消飯店、取消租車——分別由子代理處理。 |
| **多代理系統 (MAS)** | 多個獨立代理協同或競爭。 | 合作型：不同代理分管飯店、航班與娛樂。競爭型：多個代理爭取以最佳價格填住房間。 |

微軟平台也按誰負責協調（決定下一步執行邏輯）來分類代理。此分類與以上基於行為的類型不同：你可使用微軟協調或自己撰寫程式。可在[課程第二課：微軟代理類型一覽](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)比對選項。

---

## 什麼時候使用 AI 代理

只因你<em>能</em>使用 AI 代理，不代表永遠<em>該</em>用。以下情況代理特別發揮：

![When to use AI Agents?](../../../translated_images/zh-MO/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放性問題</strong> — 解決步驟無法預先編程，需 LLM 動態找路徑。
- <strong>多步驟流程</strong> — 任務需多輪使用工具，不止一次查詢或生成。
- <strong>隨時間改進</strong> — 系統可依用戶反饋或環境訊號變聰明。

我們會在課程後續的 **打造可信賴 AI 代理** 一課深入探討何時（以及何時<em>不</em>）使用 AI 代理。

---

## 代理解決方案基礎

### 代理開發

建立代理時首要定義的是代理<em>能做什麼</em>——它的工具、行動和行為。

本課使用 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 來自 OpenAI、Mistral、Meta（Llama）等的模型
- 來自 Tripadvisor 等的授權資料
- 標準化 OpenAPI 3.0 工具定義

### 代理模式

你透過提示與 LLM 互動。使用代理時無法每次手動打造提示——代理需跨多步採取行動。此即<strong>代理模式</strong>用武之地。代理模式是可重複使用的策略，讓提示與協調 LLM 更具擴展性和可靠性。

本課程架構圍繞最常見且實用的代理模式設計。

### 代理框架

代理框架為開發者提供現成的範本、工具和基礎設施，方便構建代理。它們幫助你：

- 連接工具與功能
- 監控代理行為（出錯時除錯）
- 多代理協作

本課專注於使用 **Microsoft Agent Framework (MAF)** 來建構可用於生產的代理。

---

## 程式碼範例

準備好實際操作？這是本課的程式碼範例：

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者互動，參加專家諮詢，並獲得社群 AI 代理問題解答。


---

## 簡易測試本代理（可選）

一旦你在[第16課](../16-deploying-scalable-agents/README.md)學會部署代理，你可以為本課的 `TravelAgent` 使用現成的目錄 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) 新增快速部署後健康檢查。請參考 [`tests/README.md`](../tests/README.md) 以了解如何運行。

---

## 前一課

[課程設定](../00-course-setup/README.md)

## 下一課

[探索代理框架](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->