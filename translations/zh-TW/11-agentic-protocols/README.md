# 使用代理式通訊協定（MCP、A2A 和 NLWeb）

[![代理式通訊協定](../../../translated_images/zh-TW/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(點擊上方圖片即可觀看本課程影片)_

隨著 AI 代理的使用日益普及，對於能確保標準化、安全性並支援開放創新的通訊協定，需求也隨之增加。在本課程中，我們將介紹 3 種致力於滿足此需求的通訊協定：模型上下文協定（MCP）、代理對代理（A2A）和自然語言網路（NLWeb）。

## 簡介

在本課程中，我們將介紹：

• **MCP** 如何讓 AI 代理存取外部工具和資料，以完成使用者的工作。

• **A2A** 如何促進不同 AI 代理之間的通訊與協作。

• **NLWeb** 如何將自然語言介面帶入任何網站，讓 AI 代理能夠探索並與網站內容互動。

## 學習目標

• <strong>辨識</strong> MCP、A2A 和 NLWeb 在 AI 代理情境中的核心用途與優點。

• <strong>說明</strong> 各通訊協定如何促進 LLM、工具和其他代理之間的通訊與互動。

• <strong>了解</strong> 各通訊協定在建構複雜代理式系統時所扮演的不同角色。

## 模型上下文協定

<strong>模型上下文協定（MCP）</strong>是一種開放標準，提供應用程式將上下文和工具提供給 LLM 的標準化方式。這讓 AI 代理能以一致的方式連線至不同資料來源和工具，宛如使用「通用轉接器」。

接下來，我們將了解 MCP 的組成部分、相較於直接使用 API 的優點，以及 AI 代理如何使用 MCP 伺服器的範例。

### MCP 核心元件

MCP 採用<strong>用戶端－伺服器架構</strong>，其核心元件包括：

• <strong>主機</strong>是啟動與 MCP 伺服器連線的 LLM 應用程式（例如 VSCode 之類的程式碼編輯器）。

• <strong>用戶端</strong>是主機應用程式中的元件，負責維持與伺服器的一對一連線。

• <strong>伺服器</strong>是提供特定功能的輕量型程式。

此通訊協定包含三種核心原語，也就是 MCP 伺服器所提供的功能：

• <strong>工具</strong>：這些是 AI 代理可以呼叫以執行操作的個別動作或函式。例如，天氣服務可能提供「取得天氣」工具，電子商務伺服器則可能提供「購買商品」工具。MCP 伺服器會在其功能清單中公告各項工具的名稱、描述，以及輸入／輸出結構描述。

• <strong>資源</strong>：這些是 MCP 伺服器可以提供的唯讀資料項目或文件，用戶端可視需求擷取。例如檔案內容、資料庫記錄或記錄檔。資源可以是文字（例如程式碼或 JSON），也可以是二進位資料（例如影像或 PDF）。

• <strong>提示</strong>：這些是預先定義的範本，可提供建議提示，讓工作流程更複雜。

### MCP 的優點

MCP 為 AI 代理帶來顯著優勢：

• <strong>動態工具探索</strong>：代理可以動態接收伺服器提供的可用工具清單，以及各工具的功能描述。這與傳統 API 不同，傳統 API 通常需要以靜態程式碼進行整合，因此 API 一旦變更，就必須更新程式碼。MCP 採用「整合一次」的方式，因而更具適應性。

• **跨 LLM 的互通性**：MCP 可在不同 LLM 間運作，讓您能彈性切換核心模型，以評估哪個模型的效能更佳。

• <strong>標準化安全性</strong>：MCP 包含標準驗證方法，在新增 MCP 伺服器的存取權時更容易擴充。這比起管理各種傳統 API 不同的金鑰和驗證類型更簡單。

### MCP 範例

![MCP 示意圖](../../../translated_images/zh-TW/mcp-diagram.e4ca1cbd551444a1.webp)

想像使用者想透過 MCP 驅動的 AI 助理預訂航班。

1. <strong>連線</strong>：AI 助理（MCP 用戶端）連線至航空公司提供的 MCP 伺服器。

2. <strong>探索工具</strong>：用戶端詢問航空公司的 MCP 伺服器：「你有哪些可用工具？」伺服器會回覆「搜尋航班」和「預訂航班」等工具。

3. <strong>呼叫工具</strong>：接著，您詢問 AI 助理：「請搜尋從波特蘭飛往檀香山的航班。」AI 助理使用其 LLM 判斷需要呼叫「搜尋航班」工具，並將相關參數（出發地、目的地）傳遞給 MCP 伺服器。

4. <strong>執行與回覆</strong>：MCP 伺服器會以包裝器的方式，實際呼叫航空公司的內部訂票 API。接著，它會接收航班資訊（例如 JSON 資料），並將資訊傳回 AI 助理。

5. <strong>進一步互動</strong>：AI 助理會顯示航班選項。您選擇航班後，助理可能會在同一個 MCP 伺服器上呼叫「預訂航班」工具，完成訂票。

## 代理對代理通訊協定（A2A）

MCP 著重於連接 LLM 與工具，而<strong>代理對代理（A2A）通訊協定</strong>則更進一步，讓不同 AI 代理能夠互相通訊與協作。A2A 可連接不同組織、環境和技術堆疊中的 AI 代理，以共同完成任務。

接下來，我們將檢視 A2A 的元件和優點，以及它如何應用於我們的旅遊應用程式。

[旅遊代理 notebook](./code_samples/11-a2a-agent-framework.ipynb)會在單一 Python 程序中於代理之間傳遞訊息。它使用的是[標準課程設定](../00-course-setup/README.md)，並非 A2A 用戶端或伺服器。

若要改為連線至遠端 A2A 代理，請在相同環境中安裝[選用的 A2A 需求套件](../../../11-agentic-protocols/code_samples/requirements-a2a.txt)。請從儲存庫根目錄執行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。這會安裝 Microsoft 的預覽版 `agent-framework-a2a` 配接器，以及相容的 `a2a-sdk` 通訊協定程式庫。請參閱[連線至 A2A 代理](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python)，了解用戶端範例。

### A2A 核心元件

A2A 著重於促進代理之間的通訊，並讓它們合作完成使用者的子任務。通訊協定的各個元件都能為此提供協助：

#### 代理卡片

類似於 MCP 伺服器會分享工具清單，代理卡片包含：
- 代理的名稱。
- 已完成之一般任務的<strong>描述</strong>。
- 附有描述的<strong>特定技能清單</strong>，協助其他代理（甚至是人類使用者）了解何時以及為何要呼叫該代理。
- 代理的<strong>目前端點 URL</strong>
- 代理的<strong>版本</strong>和<strong>功能</strong>，例如串流回應和推播通知。

#### 代理執行器

代理執行器負責<strong>將使用者聊天的上下文傳遞給遠端代理</strong>，遠端代理需要這些資訊才能了解待完成的任務。在 A2A 伺服器中，代理會使用自己的大型語言模型（LLM）解析傳入的要求，並使用自己的內部工具執行任務。

#### 成品

遠端代理完成要求的任務後，會將其工作成果建立為成品。成品<strong>包含代理的工作結果</strong>、<strong>已完成工作的描述</strong>，以及透過通訊協定傳送的<strong>文字上下文</strong>。成品傳送完畢後，與遠端代理的連線便會關閉，直到再次需要時才重新連線。

#### 事件佇列

此元件用於<strong>處理更新及傳遞訊息</strong>。在正式環境的代理式系統中，這項功能尤其重要，可避免代理之間的連線在任務完成前就中斷，特別是任務可能需要較長時間才能完成的情況。

### A2A 的優點

• <strong>提升協作能力</strong>：讓不同廠商和平台的代理能夠互動、分享上下文並共同作業，促進原本彼此孤立的系統之間順暢地自動化作業。

• <strong>模型選擇彈性</strong>：每個 A2A 代理都能自行決定使用哪個 LLM 來處理要求，讓各代理能採用最佳化或微調過的模型，這與某些 MCP 情境中單一 LLM 連線的做法不同。

• <strong>內建驗證機制</strong>：驗證機制直接整合於 A2A 通訊協定中，為代理互動提供穩健的安全架構。

### A2A 範例

![A2A 示意圖](../../../translated_images/zh-TW/A2A-Diagram.8666928d648acc26.webp)

接下來，我們將延伸旅遊預訂的情境，但這次改用 A2A。

1. <strong>使用者向多代理系統提出要求</strong>：使用者與「旅遊代理」A2A 用戶端／代理互動，例如說：「請幫我預訂下週前往檀香山的整趟旅程，包括航班、飯店和租車。」

2. <strong>旅遊代理進行協調</strong>：旅遊代理收到這項複雜要求後，會使用其 LLM 推理任務內容，並判斷需要與其他專門代理互動。

3. <strong>代理間通訊</strong>：接著，旅遊代理會使用 A2A 通訊協定連線至下游代理，例如由不同公司建立的「航空公司代理」、「飯店代理」和「租車代理」。

4. <strong>委派任務執行</strong>：旅遊代理會將特定任務傳送給這些專門代理（例如「搜尋飛往檀香山的航班」、「預訂飯店」、「租車」）。每個專門代理都會使用自己的 LLM，並運用自己的工具（這些工具本身也可能是 MCP 伺服器），完成訂票流程中各自負責的部分。

5. <strong>彙整回覆</strong>：所有下游代理完成任務後，旅遊代理會彙整結果（航班詳細資訊、飯店確認資訊、租車預訂），並以完整的聊天式回覆傳送給使用者。

## 自然語言網路（NLWeb）

長久以來，網站一直是使用者存取網際網路資訊和資料的主要方式。

接下來，我們將透過旅遊應用程式的範例，了解 NLWeb 的不同元件、NLWeb 的優點，以及 NLWeb 的運作方式。

### NLWeb 的元件

- **NLWeb 應用程式（核心服務程式碼）**：處理自然語言問題的系統。它會連接平台的不同部分以產生回覆。您可以將它想成網站<strong>自然語言功能的驅動引擎</strong>。

- **NLWeb 通訊協定**：這是一組用於與網站進行<strong>自然語言互動的基本規則</strong>。它會以 JSON 格式傳回回覆（通常使用 Schema.org）。其目的是為「AI 網路」建立簡單的基礎，就像 HTML 讓線上分享文件成為可能一樣。

- **MCP 伺服器（模型上下文協定端點）**：每個 NLWeb 設定也會以<strong>MCP 伺服器</strong>的形式運作。這表示它可以與其他 AI 系統<strong>分享工具（例如「ask」方法）和資料</strong>。實際上，這讓 AI 代理能夠使用網站的內容和功能，使網站成為更廣泛「代理生態系統」的一部分。

- <strong>嵌入模型</strong>：這些模型用於將<strong>網站內容轉換為稱為向量的數值表示形式</strong>（嵌入）。這些向量會以電腦可比較和搜尋的方式擷取語意。向量會儲存在專用資料庫中，使用者可以選擇要使用的嵌入模型。

- **向量資料庫（擷取機制）**：此資料庫會<strong>儲存網站內容的嵌入向量</strong>。有人提出問題時，NLWeb 會檢查向量資料庫，以快速找出最相關的資訊。它會提供依相似度排序的可能答案清單，速度相當快。NLWeb 支援不同的向量儲存系統，例如 Qdrant、Snowflake、Milvus、Azure AI Search 和 Elasticsearch。

### NLWeb 範例

![NLWeb](../../../translated_images/zh-TW/nlweb-diagram.c1e2390b310e5fe4.webp)

再次以旅遊預訂網站為例，但這次網站由 NLWeb 提供技術支援。

1. <strong>資料擷取</strong>：旅遊網站現有的產品目錄（例如航班清單、飯店介紹、套裝旅遊行程）會使用 Schema.org 格式，或透過 RSS 摘要載入。NLWeb 的工具會擷取這些結構化資料、建立嵌入向量，並將其儲存在本機或遠端向量資料庫中。

2. **自然語言查詢（人類）**：使用者造訪網站後，不再瀏覽選單，而是在聊天介面中輸入：「幫我找下週檀香山適合家庭入住且有游泳池的飯店。」

3. **NLWeb 處理**：NLWeb 應用程式會接收這項查詢，並將查詢傳送給 LLM 以了解其內容，同時搜尋向量資料庫以尋找相關飯店清單。

4. <strong>準確結果</strong>：LLM 會協助解讀資料庫的搜尋結果，根據「適合家庭」、「游泳池」和「檀香山」等條件找出最符合的項目，接著產生自然語言回覆。重要的是，回覆會引用網站目錄中的實際飯店，避免提供虛構資訊。

5. **AI 代理互動**：由於 NLWeb 會以 MCP 伺服器的形式運作，外部 AI 旅遊代理也能連線至此網站的 NLWeb 執行個體。接著，AI 代理可以使用 `ask` MCP 方法直接查詢網站：`ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 執行個體會處理這項查詢，運用其餐廳資訊資料庫（若已載入），並傳回結構化 JSON 回應。

### 對 MCP／A2A／NLWeb 有更多疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 資源

- [MCP 初學者指南](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [遷移至 MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb 儲存庫](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## 上一課

[正式環境中的 AI 代理程式](../10-ai-agents-production/README.md)

## 下一課

[AI 代理程式的情境工程](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->