# 使用代理式協定 (MCP、A2A 及 NLWeb)

[![代理式協定](../../../translated_images/zh-MO/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(點擊上方圖片觀看本課程的影片)_

隨着 AI 代理的應用日益普及，對能確保標準化、安全性並支援開放創新的協定的需求亦隨之增加。本課程將介紹 3 種旨在滿足此需求的協定：模型上下文協定 (MCP)、代理對代理 (A2A) 及自然語言網絡 (NLWeb).

## 簡介

本課程將介紹：

• **MCP** 如何讓 AI 代理存取外部工具和資料，以完成使用者任務。

• **A2A** 如何促進不同 AI 代理之間的通訊與協作。

• **NLWeb** 如何為任何網站引入自然語言介面，讓 AI 代理能夠探索及與內容互動。

## 學習目標

• <strong>辨識</strong> MCP、A2A 及 NLWeb 在 AI 代理方面的核心用途和優點。

• <strong>說明</strong> 各協定如何促進大型語言模型、工具及其他代理之間的通訊與互動。

• <strong>認識</strong> 各協定在建構複雜代理式系統時所擔當的不同角色。

## 模型上下文協定

模型上下文協定 **模型上下文協定 (MCP)** 是一項開放標準，為應用程式提供標準化方式，讓其向大型語言模型提供上下文和工具。這就像一個「通用轉接器」，讓 AI 代理能以一致的方式連接不同的資料來源和工具。

讓我們看看 MCP 的組成部分、相較於直接使用 API 的優點，以及 AI 代理如何使用 MCP 伺服器的例子。

### MCP 核心組成部分

MCP 採用 **用戶端－伺服器架構** ，其核心組成部分包括：

• <strong>主機</strong> 是大型語言模型應用程式 (例如 VSCode 之類的程式碼編輯器) ，負責啟動與 MCP 伺服器的連線。

• <strong>用戶端</strong> 是主機應用程式內的組件，負責與伺服器維持一對一連線。

• <strong>伺服器</strong> 是提供特定功能的輕量級程式。

協定包含三種核心原語，即 MCP 伺服器所具備的功能：

• <strong>工具</strong>: 這些是 AI 代理可呼叫以執行操作的獨立動作或函式。例如，天氣服務可能會提供「查詢天氣」工具，而電子商務伺服器可能會提供「購買產品」工具。MCP 伺服器會在其功能清單中列出每項工具的名稱、描述及輸入/和輸出結構描述。

• <strong>資源</strong>: 這些是 MCP 伺服器可提供、用戶端可按需檢索的唯讀資料項目或文件。例如檔案內容、資料庫記錄或日誌檔案。資源可以是文字 (例如程式碼或 JSON) 或二進位資料 (例如圖片或 PDF).

• <strong>提示</strong>: 這些是預先定義的範本，可提供建議提示，從而支援更複雜的工作流程。

### MCP 的優點

MCP 為 AI 代理帶來多項顯著優點：

• <strong>動態探索工具</strong>: 代理可從伺服器動態取得可用工具清單及其功能描述。這與傳統 API 不同，後者通常需要以靜態程式碼進行整合，因此任何 API 變更都需要更新程式碼。MCP 提供「整合一次」的方式，帶來更高的適應能力。

• <strong>跨大型語言模型互通</strong>: MCP 可在不同大型語言模型之間運作，讓使用者能靈活轉換核心模型，以評估哪個模型效能更佳。

• <strong>標準化安全性</strong>: MCP 包含標準驗證方法，在新增其他 MCP 伺服器的存取權時，更易於擴展。相較於管理不同傳統 API 的各種密鑰和驗證類型，這種方式更簡單。

### MCP 示例

![MCP 示意圖](../../../translated_images/zh-MO/mcp-diagram.e4ca1cbd551444a1.webp)

想像一位使用者想透過由 MCP 驅動的 AI 助理預訂機票。

1. <strong>連線</strong>: AI 助理 (即 MCP 用戶端) 連接至航空公司提供的 MCP 伺服器。

2. <strong>工具探索</strong>: 用戶端向航空公司的 MCP 伺服器詢問：「有哪些可用工具？」伺服器會回覆「搜尋航班」和「預訂航班」等工具。

3. <strong>呼叫工具</strong>: 接着你向 AI 助理提出要求：「請搜尋一班由波特蘭飛往檀香山的航班。」AI 助理利用其大型語言模型，判斷需要呼叫「搜尋航班」工具，並將相關參數 (出發地、目的地) 傳送至 MCP 伺服器。

4. <strong>執行及回覆</strong>: MCP 伺服器作為包裝器，實際呼叫航空公司的內部預訂 API。然後，伺服器會接收航班資料 (例如 JSON 資料) 並傳回 AI 助理。

5. <strong>進一步互動</strong>: AI 助理會顯示航班選項。你選定航班後，助理可能會在同一 MCP 伺服器上呼叫「預訂航班」工具，完成預訂。

## 代理對代理協定 (A2A)

MCP 着重於連接大型語言模型與工具，而 **代理對代理 (A2A) 協定** 則更進一步，促進不同 AI 代理之間的通訊與協作。A2A 連接不同機構、環境及技術堆疊中的 AI 代理，以共同完成任務。

我們將探討 A2A 的組成部分和優點，以及它如何應用於我們的旅遊應用程式。

這個 [旅遊代理 notebook](./code_samples/11-a2a-agent-framework.ipynb) 會在單一 Python 程序中傳遞代理之間的訊息。它使用 [標準課程設定](../00-course-setup/README.md)，而非 A2A 用戶端或伺服器。

如要改為連接遠端 A2A 代理，請安裝 [可選的 A2A 需求套件](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) 在相同環境中。從儲存庫根目錄執行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。這會安裝 Microsoft 的預覽版 `agent-framework-a2a` 轉接器及相容的 `a2a-sdk` 協定程式庫。請參閱 [連接至 A2A 代理](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) 以查看用戶端範例。

### A2A 核心組成部分

A2A 着重於促進代理之間的通訊，並讓它們合作完成使用者任務中的子任務。協定的每個組成部分都為此作出貢獻：

#### 代理卡

與 MCP 伺服器分享工具清單的方式相似，代理卡包含：
- 代理名稱。
- 代理的 <strong>一般任務描述</strong> 。
- 代理的 <strong>特定技能清單</strong> 及其描述，協助其他代理 (甚至人類使用者) 了解何時及為何需要呼叫該代理。
- 代理目前的 **端點 URL** 。
- 代理的 <strong>版本</strong> 及 <strong>功能</strong> ，例如串流回應和推送通知。

#### 代理執行器

代理執行器負責 <strong>將使用者對話的上下文傳遞給遠端代理</strong>, 遠端代理需要這些資訊，才能理解要完成的任務。在 A2A 伺服器中，代理會使用自己的大型語言模型 (LLM) 解析傳入的請求，並使用自己的內部工具執行任務。

#### 成果物

遠端代理完成所要求的任務後，其工作成果會以成果物形式建立。成果物 <strong>包含代理的工作結果</strong>, 、 <strong>已完成工作的描述</strong>, 以及透過協定傳送的 <strong>文字上下文</strong> 。成果物傳送後，與遠端代理的連線會關閉，直至再次需要時才重新建立。

#### 事件佇列

此組件用於 <strong>處理更新及傳遞訊息</strong>. 。在正式環境中的代理式系統裡，這一點尤其重要，可防止代理之間的連線在任務完成前中斷；尤其是完成任務可能需要較長時間時。

### A2A 的優點

• <strong>加強協作</strong>: 讓來自不同供應商和平台的代理能夠互動、分享上下文並協同工作，從而在傳統上互不連接的系統之間實現順暢自動化。

• <strong>靈活選擇模型</strong>: 每個 A2A 代理都可自行決定用於處理請求的大型語言模型，讓每個代理都能採用經最佳化或微調的模型；這與某些 MCP 情境中只連接單一大型語言模型不同。

• <strong>內置驗證</strong>: 驗證功能直接整合於 A2A 協定中，為代理互動提供穩健的安全架構。

### A2A 示例

![A2A 示意圖](../../../translated_images/zh-MO/A2A-Diagram.8666928d648acc26.webp)

讓我們延伸前面的旅遊預訂情境，但這次改用 A2A。

1. <strong>使用者向多代理提出請求</strong>: 使用者與「旅遊代理」A2A 用戶端互動/該代理或會聽到使用者說：「請預訂下星期前往檀香山的整個行程，包括機票、酒店和租車。」

2. <strong>由旅遊代理負責協調</strong>: 旅遊代理收到這項複雜請求後，會使用其大型語言模型分析任務，並判斷需要與其他專業代理互動。

3. <strong>代理之間的通訊</strong>: 接着，旅遊代理使用 A2A 協定連接下游代理，例如由不同公司建立的「航空公司代理」、「酒店代理」及「租車代理」。

4. <strong>委派任務執行</strong>: 旅遊代理會向這些專業代理傳送特定任務 (例如「搜尋前往檀香山的航班」、「預訂酒店」、「租車」)。這些專業代理各自運行自己的大型語言模型並使用自己的工具 (而這些工具本身也可以是 MCP 伺服器)，各自完成預訂流程中的特定部分。

5. <strong>整合回覆</strong>: 所有下游代理完成任務後，旅遊代理會整合結果 (包括航班詳情、酒店確認資料及租車預訂資料) ，並以完整的聊天式回覆傳送給使用者。

## 自然語言網絡 (NLWeb)

長久以來，網站一直是使用者存取互聯網資訊和資料的主要方式。

讓我們了解 NLWeb 的不同組成部分和優點，並透過旅遊應用程式的例子看看 NLWeb 如何運作。

### NLWeb 的組成部分

- **NLWeb 應用程式 (核心服務程式碼)**: 這個系統負責處理自然語言問題，並連接平台的不同部分以產生回應。你可以把它想像成網站上 <strong>驅動自然語言功能的引擎</strong> 。

- **NLWeb 協定**: 這是一套用於網站自然語言互動的 <strong>基本規則</strong> ，以 JSON 格式傳回回應 (通常會使用 Schema.org)。其目的是為「AI 網絡」建立簡單的基礎，正如 HTML 讓網上分享文件成為可能。

- **MCP 伺服器 (模型上下文協定端點)**: 每個 NLWeb 設定也會作為 **MCP 伺服器**. 運作。這表示它可以向其他 AI 系統 **分享工具 (例如「提問」方法) 及資料** 。實際上，這讓 AI 代理能使用網站內容和功能，令網站成為更廣泛「代理生態系統」的一部分。

- <strong>嵌入模型</strong>: 這些模型用於將網站內容 <strong>轉換成稱為向量的數值表示</strong> (（嵌入）)。這些向量以電腦可比較和搜尋的方式呈現含義。它們儲存在專用資料庫中，使用者可選擇想使用的嵌入模型。

- **向量資料庫 (檢索機制)**: 這個資料庫 <strong>會儲存網站內容的嵌入</strong>. 。有人提出問題時，NLWeb 會在向量資料庫中快速尋找最相關的資訊，並按相似度排序，提供快速的可能答案清單。NLWeb 支援不同的向量儲存系統，例如 Qdrant、Snowflake、Milvus、Azure AI Search 及 Elasticsearch。

### NLWeb 示例

![NLWeb](../../../translated_images/zh-MO/nlweb-diagram.c1e2390b310e5fe4.webp)

再次看看我們的旅遊預訂網站，但這次由 NLWeb 提供支援。

1. <strong>資料擷取</strong>: 旅遊網站現有的產品目錄 (例如航班列表、酒店介紹、旅行團套票) 會以 Schema.org 格式編排，或透過 RSS 摘要載入。NLWeb 的工具會擷取這些結構化資料、建立嵌入，並將其儲存在本機或遠端向量資料庫中。

2. **自然語言查詢 (人類使用者)**: 使用者瀏覽網站時，不必瀏覽選單，只需在聊天介面輸入：「幫我找一間下星期在檀香山、適合家庭入住而且有泳池的酒店。」

3. **NLWeb 處理**: NLWeb 應用程式收到查詢後，會將查詢傳送至大型語言模型以理解內容，同時搜尋其向量資料庫，尋找相關酒店列表。

4. <strong>準確結果</strong>: 大型語言模型會協助解讀資料庫的搜尋結果，根據「適合家庭入住」、「泳池」和「檀香山」等條件找出最佳選項，然後以自然語言整理回覆。重要的是，回覆會引用網站產品目錄中的實際酒店，避免捏造資訊。

5. **AI 代理互動**: 由於 NLWeb 充當 MCP 伺服器，外部 AI 旅遊代理也可以連接這個網站的 NLWeb 執行個體。AI 代理便可使用 `ask` MCP 方法直接查詢網站： `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 執行個體會利用其餐廳資料庫處理查詢 (（如已載入）)，並傳回結構化 JSON 回應。

### 對 MCP/、A2A/或 NLWeb 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並解答你對 AI 代理的疑問。

## 資源

- [MCP 初學者指南](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [遷移至 MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb 儲存庫](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## 上一課

[投入生產環境的 AI 代理](../10-ai-agents-production/README.md)

## 下一課

[AI 代理的上下文工程](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->