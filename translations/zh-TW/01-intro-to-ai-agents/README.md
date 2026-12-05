[![人工智慧代理入門](../../../translated_images/zh-TW/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(點擊上方圖片觀看本課程影片)_

# 人工智慧代理與代理使用案例介紹

歡迎來到 <strong>人工智慧代理初學者</strong> 課程！本課程將提供你基礎知識 — 以及實際可運作的程式碼 — 讓你能從零開始建構 AI 代理。

歡迎在 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 跟我們打招呼 — 這裡有許多學習者和 AI 建構者樂於回答問題。

在開始建構前，讓我們先確實了解 AI 代理 <em>是什麼</em>，以及何時適合使用。

---

## 介紹

本課程涵蓋：

- AI 代理是什麼，以及存在的不同類型
- AI 代理最適合處理的任務類型
- 設計代理解決方案時會使用的核心組件

## 學習目標

完成本課程後，你將能夠：

- 解釋什麼是 AI 代理，它與一般 AI 解決方案的不同
- 知道何時該使用 AI 代理（以及何時不該）
- 繪製出一個真實世界問題的基礎代理解決方案設計藍圖

---

## 定義 AI 代理及 AI 代理類型

### 什麼是 AI 代理？

這裡有個簡單的思考方式：

> **AI 代理是系統，讓大型語言模型（LLM）不僅僅是回應提示，而是實際<em>做事情</em> — 給它們工具與知識來影響世界。**

讓我們來細說：

- <strong>系統</strong> — AI 代理不只是單一個體，它是多個部分合作的系統。基本上，每個代理有三個組件：
  - <strong>環境</strong> — 代理所工作的範圍。對於旅行訂票代理來說，就是訂票平台本身。
  - <strong>感測器</strong> — 代理如何讀取目前環境狀態。我們的旅行代理可能會檢查飯店是否有空房或航班價格。
  - <strong>執行器</strong> — 代理如何採取行動。旅行代理可能會訂房、寄送確認訊息或取消預訂。

![什麼是 AI 代理？](../../../translated_images/zh-TW/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> — 代理在 LLM 出現前就有，但 LLM 讓現代代理更強大。LLM 可理解自然語言，推理上下文，並將模糊的使用者請求轉化為具體行動計畫。

- <strong>執行行動</strong> — 沒有代理系統，LLM 只能產生文字。在代理系統內，LLM 可以實際<em>執行</em>步驟 — 搜尋資料庫、呼叫 API、發訊息。

- <strong>存取工具</strong> — 代理能使用的工具取決於（1）它執行的環境，以及（2）開發者授予的功能。旅行代理可能能搜尋航班但不能編輯客戶資料 — 一切靠你配置。

- <strong>記憶與知識</strong> — 代理可以有短期記憶（目前對話）和長期記憶（客戶資料庫、過往互動）。旅行代理可能會「記得」你偏好靠窗座位。

---

### 不同類型的 AI 代理

並非所有代理都是相同打造。以下以旅行訂票代理為例，說明主要類型：

| <strong>代理類型</strong> | <strong>作用</strong> | <strong>旅行代理範例</strong> |
|---|---|---|
| <strong>簡單反射代理</strong> | 遵循硬編碼規則 — 無記憶也不做規劃。 | 收到客訴郵件 → 轉給客服。就這樣。 |
| <strong>基於模型的反射代理</strong> | 保存並更新內部世界模型。 | 追蹤歷史航班價錢，並標記突然變貴的路線。 |
| <strong>目標導向代理</strong> | 有目標並逐步規劃達成方式。 | 從你目前位置出發，訂好整趟旅程（機票、租車、飯店）到目的地。 |
| <strong>效用導向代理</strong> | 不只找到<em>一個</em>解決方案，而是透過權衡找到<em>最佳</em>解決方案。 | 平衡花費與便利性，找出最符合你喜好的旅程。 |
| <strong>學習代理</strong> | 透過回饋逐漸優化。 | 根據旅程後調查調整未來訂票建議。 |
| <strong>階層式代理</strong> | 高階代理拆解任務，委派給低階代理。 | 「取消行程」會拆成取消飛機票、飯店、租車，各由子代理處理。 |
| **多代理系統 (MAS)** | 多個獨立代理合作或競爭。 | 合作型：不同代理分管飯店、航班和娛樂。競爭型：多代理競爭用最佳價格搶訂飯店房間。 |

微軟平台還根據誰來控制協調流程（決定下一步執行什麼）來分類代理。這些平台分類與上述依行為分類是分開的：你的旅行助理可以用微軟的協調，也可以用自己的程式碼。可參考 [課程第二課中微軟代理類型一覽](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。

---

## 何時使用 AI 代理

你<em>可以</em>用 AI 代理，不代表你<em>一定要</em>用。以下是代理特別適用的情境：

![何時使用 AI 代理？](../../../translated_images/zh-TW/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> — 無法事先程式化解決步驟，需要 LLM 動態規劃路徑。
- <strong>多步驟流程</strong> — 必須跨多輪使用工具的任務，不只是單次查詢或生成。
- <strong>隨時間改進</strong> — 想要系統基於使用者回饋或環境訊號變得更聰明。

在課程後面「打造可信 AI 代理」一課中，我們會更深入探討何時（以及何時<em>不</em>）應使用 AI 代理。

---

## 代理解決方案基礎

### 代理開發

建構代理的第一步是定義 <em>它能做什麼</em> — 它的工具、行動與行為。

本課程採用 **Microsoft Foundry Agent Service** 作為主要平台。它支援：

- 來自 OpenAI、Mistral、Meta (Llama) 等提供者的模型
- 來自 Tripadvisor 等提供者的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### 代理模式

你透過提示與 LLM 溝通。代理無法逐步人工撰寫每個提示，代理需跨多步驟行動。這時就用得到 <strong>代理模式</strong>，它們是可重用的策略，用來更具擴展性與可靠性地設計提示和協調 LLM。

本課程圍繞最常用且實用的代理模式構建。

### 代理框架

代理框架提供開發者現成的模板、工具及基礎建設，用來建造代理。它讓你更容易：

- 連接工具和功能
- 觀察代理正在做什麼（錯誤時也能除錯）
- 多代理協作

本課程專注於使用 **Microsoft Agent Framework (MAF)** 來建置可投入生產的代理。

---

## 代碼範例

準備好看實際操作了嗎？以下是本課程的代碼範例：

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者連結，參加辦公時間，並由社群為你解答 AI 代理問題。


---

## 測試此代理（可選）

一旦你學會在 [第16課](../16-deploying-scalable-agents/README.md) 部署代理，你就可以為本課的 `TravelAgent` 使用現成的目錄 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) 增加一個快速的部署後健康檢查。關於如何運行它，請參見 [`tests/README.md`](../tests/README.md)。

---

## 前一課

[課程設定](../00-course-setup/README.md)

## 下一課

[探索代理框架](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->