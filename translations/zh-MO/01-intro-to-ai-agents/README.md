[![AI 代理程式入門](../../../translated_images/zh-MO/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(按一下上方圖片觀看本課程的影片)_

# AI 代理程式簡介及代理程式的應用案例

歡迎參加 **初學者 AI 代理程式** 課程! 本課程會提供基礎知識和實際可用的程式碼，助你從零開始建構 AI 代理程式。

歡迎到 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社群</a> 打聲招呼 — 社群裏有許多學員和 AI 開發者，樂意解答你的問題。

在開始建構之前，先確保我們真正明白 AI 代理程式是甚麼 <em>以及</em> 甚麼時候適合使用。

---

## 簡介

本課程會涵蓋：

- 甚麼是 AI 代理程式，以及有哪些不同類型
- AI 代理程式最適合處理哪些類型的工作
- 設計代理式解決方案時會用到的核心組件

## 學習目標

完成本課程後，你將能夠：

- 解釋甚麼是 AI 代理程式，以及它與一般 AI 解決方案有何不同
- 知道甚麼時候應該使用 AI 代理程式 (以及甚麼時候不應該使用)
- 為現實世界的問題勾畫基本的代理式解決方案設計

---

## 定義 AI 代理程式及其類型

### 甚麼是 AI 代理程式？

可以簡單地這樣理解：

> **AI 代理程式是讓大型語言模型 (LLM) 真正 <em>採取行動</em> 的系統 — 透過提供工具和知識，讓它們能對現實世界採取行動，而不只是回應提示.**

我們來仔細看看：

- <strong>系統</strong> — AI 代理程式不只是一個部分，而是由多個部分組成並協同運作。每個代理程式的核心都包含三個部分：
  - <strong>環境</strong> — 代理程式工作的空間。以旅遊預訂代理程式為例，就是預訂平台本身。
  - <strong>感測器</strong> — 代理程式讀取環境目前狀態的方式。我們的旅遊代理程式可能會查詢酒店空房情況或機票價格。
  - <strong>致動器</strong> — 代理程式採取行動的方式。旅遊代理程式可能會預訂房間、傳送確認訊息或取消預訂。

![甚麼是 AI 代理程式？](../../../translated_images/zh-MO/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型語言模型</strong> — LLM 出現之前已有代理程式，但 LLM 令現代代理程式變得如此強大。它們能理解自然語言、推理上下文，並將含糊的使用者請求轉化為具體的行動計劃。

- <strong>執行動作</strong> — 沒有代理程式系統時，LLM 只會生成文字。在代理程式系統中，LLM 能真正 <em>執行</em> 各個步驟 — 搜尋資料庫、呼叫 API、傳送訊息。

- <strong>使用工具</strong> — 代理程式能使用哪些工具，取決於 (1) 它所處的環境，以及 (2) 開發人員選擇提供哪些工具。旅遊代理程式可能可以搜尋航班，但不能編輯客戶記錄 — 一切取決於你為它接駁了甚麼。

- **記憶 + 知識** — 代理程式可以具備短期記憶 (即目前的對話) 以及長期記憶 (例如客戶資料庫和過往互動)。旅遊代理程式可能會「記住」你喜歡靠窗座位。

---

### 不同類型的 AI 代理程式

代理程式的建構方式各有不同。以下以旅遊預訂代理程式為例，介紹主要類型：

| <strong>代理程式類型</strong> | <strong>功能</strong> | <strong>旅遊代理程式範例</strong> |
|---|---|---|
| <strong>簡單反射代理程式</strong> | 遵循硬編碼規則 — 沒有記憶，也不會規劃。 | 看到投訴電郵 → 轉寄給客戶服務部。就這樣。 |
| <strong>基於模型的反射代理程式</strong> | 保留環境的內部模型，並隨情況變化更新。 | 追蹤歷史機票價格，並標示價格突然變高的航線。 |
| <strong>目標導向代理程式</strong> | 以目標為導向，逐步找出達成目標的方法。 | 預訂完整行程 (包括航班、租車和酒店) 從你目前的位置出發，帶你前往目的地。 |
| <strong>效用導向代理程式</strong> | 不只是找出 <em>一個</em> 解決方案，而是權衡各項取捨，找出 <em>最佳</em> 方案。 | 權衡費用和便利程度，找出最符合你偏好的行程。 |
| <strong>學習型代理程式</strong> | 透過學習回饋，持續改善。 | 根據行程後問卷的結果，調整日後的預訂建議。 |
| <strong>分層代理程式</strong> | 高層代理程式將工作拆分成子工作，並交由低層代理程式處理。 | 「取消行程」請求會拆分為取消航班、取消酒店和取消租車 — 各由一個子代理程式處理。 |
| **多代理程式系統 (MAS)** | 多個獨立代理程式協同工作 (或互相競爭). | 協作：不同代理程式分別處理酒店、航班和娛樂活動。競爭：多個代理程式競相以最佳價格訂滿酒店客房。 |

Microsoft 平台也會按負責執行協調工作的角色來分類代理程式 — 即決定下一步執行甚麼的邏輯。這些平台選項與上文按行為分類的類型各自獨立：你的旅遊助理可以採用 Microsoft 的協調機制，也可以使用你自己的程式碼。請參閱 [第 02 課：Microsoft 代理程式類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 何時使用 AI 代理程式

你 <em>可以</em> 使用 AI 代理程式，不代表你總是 <em>應該</em>. 使用。以下情況最能發揮代理程式的優勢：

![何時使用 AI 代理程式？](../../../translated_images/zh-MO/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>開放式問題</strong> — 當解決問題的步驟無法預先編寫成程式時，你需要 LLM 動態找出解決路徑。
- <strong>多步驟流程</strong> — 需要在多個回合中使用工具的工作，而不是只查詢或生成一次。
- <strong>持續改進</strong> — 當你希望系統根據使用者回饋或環境訊號變得更聰明時。

我們會在後面的課程深入探討何時 (以及何時 <em>不</em>) 應該使用 AI 代理程式，請參閱 **建構可信賴的 AI 代理程式** 一課。

---

## 代理式解決方案基礎

### 代理程式開發

建構代理程式時，首先要定義 <em>它能做甚麼</em> — 包括它的工具、動作和行為。

本課程以 **Microsoft Foundry Agent Service** 作為主要平台，並支援：

- OpenAI、Mistral 和 Meta 等供應商提供的模型 (Llama)
- Tripadvisor 等供應商提供的授權資料
- 標準化的 OpenAPI 3.0 工具定義

### 代理式模式

你透過提示與 LLM 溝通。使用代理程式時，你未必能手動編寫每個提示 — 代理程式需要在多個步驟中採取行動。這就是 <strong>代理式模式</strong> 的用處。它們是可重用的策略，能以更具擴展性和可靠性的方式提示及協調 LLM。

本課程以最常見且實用的代理式模式為主軸。

### 代理式框架

代理式框架為開發人員提供可直接使用的範本、工具和基礎架構，方便建構代理程式。這些框架讓你更輕鬆地：

- 接駁工具和功能
- 觀察代理程式正在執行的工作 (並在出錯時進行偵錯)
- 讓多個代理程式協同工作

本課程會著重介紹 **Microsoft Agent Framework (MAF)** 以建構可供正式環境使用的代理程式。

---

## 程式碼範例

執行 Python 筆記本之前，請先完成 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup)。擁有可存取 Foundry 專案的個人 Microsoft 帳戶即可。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加辦公時間，並在社群中獲得 AI 代理程式相關問題的解答。


---

## 對此代理程式進行快速測試 (選修)

學會在以下課程部署代理程式後， [第 16 課](../16-deploying-scalable-agents/README.md)，你可以為本課程的代理程式新增快速的部署後健康檢查， `TravelAgent` 並使用現成的目錄 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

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