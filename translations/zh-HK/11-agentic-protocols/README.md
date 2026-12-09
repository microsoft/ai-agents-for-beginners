# 使用代理式協定（MCP、A2A 及 NLWeb）

[![代理式協定](../../../translated_images/zh-HK/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(按一下上方圖片即可觀看本課程影片)_

隨着 AI 代理的應用日益普及，對確保標準化、安全性及支援開放創新的協定的需求亦隨之增加。在本課程中，我們會介紹 3 個旨在滿足這些需求的協定：Model Context Protocol (MCP)、Agent to Agent (A2A) 及 Natural Language Web (NLWeb)。

## 簡介

在本課程中，我們會介紹：

• **MCP** 如何讓 AI 代理存取外部工具和資料，以完成使用者的工作。

•  **A2A** 如何促進不同 AI 代理之間的通訊和協作。

• **NLWeb** 如何將自然語言介面帶到任何網站，讓 AI 代理能夠探索內容並與之互動。

## 學習目標

• 在 AI 代理的情境中，<strong>識別</strong> MCP、A2A 及 NLWeb 的核心用途和優點。

• <strong>解釋</strong>各個協定如何促進 LLM、工具和其他代理之間的通訊和互動。

• <strong>辨識</strong>各個協定在建構複雜代理式系統時所擔當的不同角色。

## Model Context Protocol

**Model Context Protocol (MCP)** 是一項開放標準，為應用程式提供一種標準化方式，以向 LLM 提供上下文和工具。這讓 AI 代理能以一致的方式連接不同資料來源和工具，猶如使用「通用轉接器」。

接下來會了解 MCP 的組成部分、相較於直接使用 API 的優點，以及 AI 代理如何使用 MCP 伺服器的例子。

### MCP 核心組成部分

MCP 採用<strong>用戶端－伺服器架構</strong>，其核心組成部分包括：

• <strong>主機</strong>是 LLM 應用程式（例如 VSCode 之類的程式碼編輯器），負責啟動與 MCP 伺服器的連線。

• <strong>用戶端</strong>是主機應用程式中的組件，負責維持與伺服器的一對一連線。

• <strong>伺服器</strong>是提供特定功能的輕量級程式。

協定包含三個核心原語，代表 MCP 伺服器所具備的功能：

• <strong>工具</strong>：AI 代理可呼叫這些獨立動作或函式來執行操作。例如，天氣服務可能會提供「取得天氣」工具，而電子商務伺服器則可能會提供「購買產品」工具。MCP 伺服器會在其功能清單中列出每個工具的名稱、描述，以及輸入／輸出結構描述。

• <strong>資源</strong>：MCP 伺服器可提供這些唯讀資料項目或文件，而用戶端可按需擷取。例子包括檔案內容、資料庫記錄或記錄檔。資源可以是文字（例如程式碼或 JSON），也可以是二進制（例如圖片或 PDF）。

• <strong>提示</strong>：這些是預先定義的範本，可提供建議提示，讓工作流程更複雜。

### MCP 的優點

MCP 為 AI 代理帶來顯著優點：

• <strong>動態探索工具</strong>：代理可動態接收伺服器提供的可用工具清單，以及工具用途的描述。這與傳統 API 不同，傳統 API 通常需要以靜態程式碼進行整合，因此任何 API 變更都需要更新程式碼。MCP 提供「整合一次」的方式，令系統更具適應性。

• **跨 LLM 互通性**：MCP 可配合不同 LLM 使用，讓你可以靈活轉換核心模型，評估哪個模型的效能更佳。

• <strong>標準化安全性</strong>：MCP 包含標準驗證方法，新增對其他 MCP 伺服器的存取權時更具擴展性。與為各種傳統 API 管理不同金鑰和驗證類型相比，這種方式更簡單。

### MCP 範例

![MCP 示意圖](../../../translated_images/zh-HK/mcp-diagram.e4ca1cbd551444a1.webp)

假設使用者想透過由 MCP 驅動的 AI 助理預訂機票。

1. <strong>連線</strong>：AI 助理（MCP 用戶端）連接至航空公司提供的 MCP 伺服器。

2. <strong>探索工具</strong>：用戶端向航空公司的 MCP 伺服器詢問：「你有哪些可用工具？」伺服器會回覆「搜尋航班」和「預訂航班」等工具。

3. <strong>呼叫工具</strong>：接着你向 AI 助理提出要求：「請搜尋由波特蘭飛往檀香山的航班。」AI 助理使用其 LLM，判斷需要呼叫「搜尋航班」工具，並將相關參數（出發地、目的地）傳送至 MCP 伺服器。

4. <strong>執行和回覆</strong>：MCP 伺服器充當包裝程式，呼叫航空公司的內部預訂 API。然後，伺服器會接收航班資訊（例如 JSON 資料），並傳回給 AI 助理。

5. <strong>進一步互動</strong>：AI 助理會顯示航班選項。你選擇航班後，助理可能會呼叫同一 MCP 伺服器上的「預訂航班」工具，完成預訂。

## Agent-to-Agent Protocol (A2A)

MCP 專注於將 LLM 連接至工具，而 <strong>Agent-to-Agent (A2A) 協定</strong>則更進一步，促進不同 AI 代理之間的通訊和協作。A2A 連接不同機構、環境和技術堆疊中的 AI 代理，以共同完成任務。

我們會探討 A2A 的組成部分和優點，並了解它如何應用於我們的旅遊應用程式。

[旅遊代理筆記本](./code_samples/11-a2a-agent-framework.ipynb)會在單一 Python 程序中傳遞代理之間的訊息。它使用[標準課程設定](../00-course-setup/README.md)，而非 A2A 用戶端或伺服器。

若要改為連接遠端 A2A 代理，請在相同環境中安裝[選用的 A2A 需求](../../../11-agentic-protocols/code_samples/requirements-a2a.txt)。在存放庫根目錄執行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。這會安裝 Microsoft 的預覽版 `agent-framework-a2a` 配接器，以及相容的 `a2a-sdk` 協定程式庫。請參閱[連接至 A2A 代理](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python)，了解用戶端範例。

### A2A 核心組成部分

A2A 著重於促進代理之間的通訊，並讓它們合作完成使用者任務中的子任務。協定中的每個組成部分都能為此作出貢獻：

#### 代理卡

與 MCP 伺服器分享工具清單的方式相似，代理卡會提供：
- 代理的名稱。
- 代理所執行的一般工作的<strong>描述</strong>。
- <strong>具體技能清單</strong>及其描述，協助其他代理（甚至人類使用者）了解何時以及為何需要呼叫該代理。
- 代理的<strong>目前端點 URL</strong>
- 代理的<strong>版本</strong>和<strong>功能</strong>，例如串流回應和推送通知。

#### 代理執行器

代理執行器負責<strong>將使用者聊天的上下文傳遞給遠端代理</strong>，遠端代理需要這些資訊來了解要完成的任務。在 A2A 伺服器中，代理會使用自己的大型語言模型 (LLM) 解析收到的要求，並利用自己的內部工具執行任務。

#### 成果物

遠端代理完成要求的任務後，便會建立成果物作為其工作成果。成果物<strong>包含代理工作的結果</strong>、<strong>已完成工作的描述</strong>，以及透過協定傳送的<strong>文字上下文</strong>。成果物傳送後，與遠端代理的連線便會關閉，直到再次需要時才重新連線。

#### 事件佇列

此組件用於<strong>處理更新和傳遞訊息</strong>。在正式環境的代理式系統中，這點尤其重要，可避免任務完成前代理之間的連線被關閉，特別是完成任務可能需要較長時間的情況。

### A2A 的優點

• <strong>加強協作</strong>：讓不同供應商和平台的代理能夠互動、分享上下文並協同工作，促進以往互不連通的系統之間實現無縫自動化。

• <strong>靈活選擇模型</strong>：每個 A2A 代理都可以自行決定使用哪個 LLM 來處理要求，讓每個代理都能採用經過最佳化或微調的模型；這與某些 MCP 情境下使用單一 LLM 連線的方式不同。

• <strong>內置驗證</strong>：驗證已直接整合至 A2A 協定，為代理互動提供穩健的安全架構。

### A2A 範例

![A2A 示意圖](../../../translated_images/zh-HK/A2A-Diagram.8666928d648acc26.webp)

讓我們延伸機票預訂的情境，這次改用 A2A。

1. <strong>使用者向多代理提出要求</strong>：使用者與「旅遊代理」A2A 用戶端／代理互動，例如說：「請預訂下星期前往檀香山的完整旅程，包括航班、酒店和租車。」

2. <strong>旅遊代理進行協調</strong>：旅遊代理接收這項複雜要求後，會使用其 LLM 推理任務內容，並判斷需要與其他專門代理互動。

3. <strong>代理間通訊</strong>：接着，旅遊代理會使用 A2A 協定連接下游代理，例如由不同公司建立的「航空公司代理」、「酒店代理」和「租車代理」。

4. <strong>委派任務執行</strong>：旅遊代理會向這些專門代理傳送特定任務（例如「尋找前往檀香山的航班」、「預訂酒店」、「租車」）。這些專門代理各自使用自己的 LLM 和工具（可能本身就是 MCP 伺服器）執行預訂中的相關部分。

5. <strong>整合回覆</strong>：所有下游代理完成任務後，旅遊代理會整合結果（航班詳情、酒店確認資料、租車預訂資料），再以全面的聊天形式回覆使用者。

## Natural Language Web (NLWeb)

長久以來，網站一直是使用者在互聯網上存取資訊和資料的主要方式。

接下來會了解 NLWeb 的不同組成部分和優點，並透過旅遊應用程式的例子，看看 NLWeb 如何運作。

### NLWeb 的組成部分

- **NLWeb 應用程式（核心服務程式碼）**：處理自然語言問題的系統。它會連接平台的不同部分以產生回覆。你可以把它想像成<strong>驅動網站自然語言功能的引擎</strong>。

- **NLWeb 協定**：這是一套用於網站自然語言互動的<strong>基本規則</strong>。它會以 JSON 格式傳回回應（通常使用 Schema.org）。它旨在為「AI 網絡」建立簡單的基礎，就如同 HTML 讓在線分享文件成為可能。

- **MCP 伺服器（Model Context Protocol 端點）**：每個 NLWeb 設定也會作為 <strong>MCP 伺服器</strong>運作。這表示它可以與其他 AI 系統<strong>分享工具（例如「詢問」方法）和資料</strong>。實際上，這讓 AI 代理能夠使用網站的內容和功能，令網站成為更廣泛「代理生態系統」的一部分。

- <strong>嵌入模型</strong>：這些模型用於<strong>將網站內容轉換成稱為向量的數值表示</strong>（嵌入）。向量以電腦可以比較和搜尋的方式擷取含義。它們會儲存在專用資料庫中，使用者可以選擇想使用的嵌入模型。

- **向量資料庫（檢索機制）**：此資料庫會<strong>儲存網站內容的嵌入</strong>。有人提出問題時，NLWeb 會查閱向量資料庫，迅速找出最相關的資訊。它會按相似度排序，快速列出可能的答案。NLWeb 支援不同的向量儲存系統，例如 Qdrant、Snowflake、Milvus、Azure AI Search 和 Elasticsearch。

### NLWeb 範例

![NLWeb](../../../translated_images/zh-HK/nlweb-diagram.c1e2390b310e5fe4.webp)

再次以我們的旅遊預訂網站為例，這次網站由 NLWeb 驅動。

1. <strong>資料擷取</strong>：旅遊網站現有的產品目錄（例如航班列表、酒店描述、旅行團套票）會使用 Schema.org 格式化，或透過 RSS 資訊提供載入。NLWeb 工具會擷取這些結構化資料、建立嵌入，並將其儲存在本機或遠端向量資料庫中。

2. **自然語言查詢（人類）**：使用者瀏覽網站時，不再瀏覽選單，而是在聊天介面輸入：「幫我找下星期在檀香山設有泳池、適合家庭入住的酒店。」

3. **NLWeb 處理**：NLWeb 應用程式會接收此查詢，並將查詢傳送至 LLM 以理解其內容，同時搜尋向量資料庫，找出相關的酒店列表。

4. <strong>準確結果</strong>：LLM 會協助解讀資料庫的搜尋結果，根據「適合家庭」、「泳池」和「檀香山」等條件找出最佳配對，然後以自然語言格式化回覆。重要的是，回覆會提及網站目錄中的實際酒店，避免提供虛構資訊。

5. **AI 代理互動**：由於 NLWeb 會作為 MCP 伺服器運作，外部 AI 旅遊代理亦可以連接至此網站的 NLWeb 執行個體。AI 代理接着可以使用 `ask` MCP 方法直接查詢網站：`ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 執行個體會處理查詢，使用其餐廳資訊資料庫（若已載入），並傳回結構化 JSON 回應。

### 對 MCP/A2A/NLWeb 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學員交流、參加辦公時間，並解答你有關 AI 代理的問題。

## 資源

- [初學者的 MCP 指南](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [遷移至 MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb 儲存庫](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## 上一課

[生產環境中的 AI 代理](../10-ai-agents-production/README.md)

## 下一課

[AI 代理的上下文工程](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->