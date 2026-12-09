# 使用 Agentic Protocols（MCP、A2A 和 NLWeb）

[![Agentic Protocols](../../../translated_images/zh-MO/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(點擊上方圖片觀看本課程影片)_

隨着 AI 代理的使用日益普及，對確保標準化、安全性並支持開放創新的協定的需求也隨之增加。在本課程中，我們將介紹 3 種旨在滿足此需求的協定：Model Context Protocol (MCP)、Agent to Agent (A2A) 和 Natural Language Web (NLWeb)。

## 簡介

在本課程中，我們將介紹：

• **MCP** 如何讓 AI 代理存取外部工具和資料，以完成使用者任務。

• **A2A** 如何促進不同 AI 代理之間的通訊與協作。

• **NLWeb** 如何為任何網站帶來自然語言介面，讓 AI 代理能夠探索並與內容互動。

## 學習目標

• <strong>指出</strong> MCP、A2A 和 NLWeb 在 AI 代理情境中的核心用途和優點。

• <strong>解釋</strong> 各協定如何促進 LLM、工具和其他代理之間的通訊與互動。

• <strong>認識</strong> 各協定在建立複雜代理系統時所擔當的不同角色。

## Model Context Protocol

**Model Context Protocol (MCP)** 是一項開放標準，提供標準化方式，讓應用程式向 LLM 提供上下文和工具。這使得 AI 代理能以一致的方式連接不同資料來源和工具，猶如使用「通用轉接器」。

我們來看看 MCP 的元件、相較於直接使用 API 的優點，以及 AI 代理如何使用 MCP 伺服器的示例。

### MCP 核心元件

MCP 採用<strong>用戶端－伺服器架構</strong>，其核心元件包括：

• <strong>主機</strong>是啟動與 MCP 伺服器連線的 LLM 應用程式（例如 VSCode 這類程式碼編輯器）。

• <strong>用戶端</strong>是主機應用程式中的元件，負責維持與伺服器的一對一連線。

• <strong>伺服器</strong>是提供特定功能的輕量級程式。

協定包含三種核心原語，亦即 MCP 伺服器所具備的功能：

• <strong>工具</strong>：這些是 AI 代理可呼叫以執行操作的獨立動作或函式。例如，天氣服務可能會提供「取得天氣」工具，電子商務伺服器則可能提供「購買產品」工具。MCP 伺服器會在其功能清單中公布每個工具的名稱、描述及輸入／輸出結構描述。

• <strong>資源</strong>：這些是 MCP 伺服器可提供、而用戶端可按需擷取的唯讀資料項目或文件。例如檔案內容、資料庫記錄或記錄檔。資源可以是文字（如程式碼或 JSON），亦可以是二進位資料（如圖片或 PDF）。

• <strong>提示詞</strong>：這些是預先定義的範本，可提供建議提示詞，讓工作流程更為複雜。

### MCP 的優點

MCP 為 AI 代理帶來顯著優點：

• <strong>動態探索工具</strong>：代理可從伺服器動態取得可用工具清單及其功能描述。這與傳統 API 不同，傳統 API 通常需要以靜態程式碼進行整合，意味着任何 API 變更都需要更新程式碼。MCP 提供「整合一次」的方式，帶來更大的適應性。

• **跨 LLM 互通性**：MCP 可搭配不同 LLM 使用，讓你能靈活切換核心模型，以評估哪個模型的效能更佳。

• <strong>標準化安全性</strong>：MCP 包含標準驗證方法，新增對其他 MCP 伺服器的存取時，可提升擴展能力。與管理各種傳統 API 的不同金鑰和驗證類型相比，這種做法更簡單。

### MCP 示例

![MCP 示意圖](../../../translated_images/zh-MO/mcp-diagram.e4ca1cbd551444a1.webp)

假設使用者想透過由 MCP 驅動的 AI 助理預訂機票。

1. <strong>連線</strong>：AI 助理（MCP 用戶端）連接至航空公司提供的 MCP 伺服器。

2. <strong>探索工具</strong>：用戶端向航空公司的 MCP 伺服器詢問：「你有哪些可用工具？」伺服器會回覆「搜尋航班」和「預訂航班」等工具。

3. <strong>呼叫工具</strong>：接着你向 AI 助理提出要求：「請搜尋由波特蘭飛往檀香山的航班。」AI 助理利用其 LLM 判斷需要呼叫「搜尋航班」工具，並將相關參數（出發地、目的地）傳送至 MCP 伺服器。

4. <strong>執行與回覆</strong>：MCP 伺服器作為包裝層，實際呼叫航空公司的內部預訂 API。接着，它會接收航班資料（例如 JSON 資料），並傳回給 AI 助理。

5. <strong>進一步互動</strong>：AI 助理會顯示航班選項。你選定航班後，助理可能會在同一個 MCP 伺服器上呼叫「預訂航班」工具，完成預訂。

## Agent-to-Agent Protocol (A2A)

MCP 專注於連接 LLM 與工具，而 **Agent-to-Agent (A2A) protocol** 則更進一步，讓不同 AI 代理能夠通訊與協作。A2A 連接不同組織、環境和技術堆疊中的 AI 代理，以共同完成任務。

我們將探討 A2A 的元件和優點，以及它如何應用於我們的旅遊應用程式。

[旅遊代理 notebook](./code_samples/11-a2a-agent-framework.ipynb) 會在單一 Python 程序中於代理之間傳遞訊息。它使用[課程標準設定](../00-course-setup/README.md)，而非 A2A 用戶端或伺服器。

若要改為連接遠端 A2A 代理，請在相同環境中安裝[可選的 A2A 需求](../../../11-agentic-protocols/code_samples/requirements-a2a.txt)。在存放庫根目錄執行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。這會安裝 Microsoft 的預覽版 `agent-framework-a2a` 配接器，以及相容的 `a2a-sdk` 協定程式庫。請參閱[連接至 A2A 代理](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python)以查看用戶端示例。

### A2A 核心元件

A2A 專注於讓代理之間能夠通訊，並協力完成使用者任務中的子任務。協定中的每個元件都為此作出貢獻：

#### 代理卡

與 MCP 伺服器分享工具清單的方式相似，代理卡會列出：
- 代理的名稱。
- 它所執行的一般任務的<strong>描述</strong>。
- <strong>特定技能清單</strong>及其描述，協助其他代理（甚至人類使用者）了解何時以及為何需要呼叫該代理。
- 代理的<strong>目前端點 URL</strong>
- 代理的<strong>版本</strong>和<strong>功能</strong>，例如串流回應和推送通知。

#### 代理執行器

代理執行器負責<strong>將使用者聊天的上下文傳送給遠端代理</strong>；遠端代理需要這些資訊來理解要完成的任務。在 A2A 伺服器中，代理會使用自己的大型語言模型 (LLM) 解析傳入要求，並利用自己的內部工具執行任務。

#### 成果項目

遠端代理完成所要求的任務後，其工作成果會建立為成果項目。成果項目<strong>包含代理工作的結果</strong>、<strong>已完成事項的描述</strong>，以及透過協定傳送的<strong>文字上下文</strong>。成果項目傳送後，與遠端代理的連線便會關閉，直到再次需要時才會重新連線。

#### 事件佇列

此元件用於<strong>處理更新和傳遞訊息</strong>。在正式環境的代理系統中尤其重要，可防止代理之間的連線在任務完成前關閉，尤其是任務可能需要較長時間才能完成時。

### A2A 的優點

• <strong>加強協作</strong>：讓不同供應商和平台的代理可以互動、分享上下文並協同工作，從而促進傳統上彼此分隔的系統之間順暢地自動化運作。

• <strong>靈活選擇模型</strong>：每個 A2A 代理都可以自行決定使用哪個 LLM 來處理要求，讓各代理使用經過最佳化或微調的模型；這與部分 MCP 情境中只能連接單一 LLM 不同。

• <strong>內置驗證</strong>：驗證功能直接整合至 A2A 協定中，為代理互動提供穩健的安全架構。

### A2A 示例

![A2A 示意圖](../../../translated_images/zh-MO/A2A-Diagram.8666928d648acc26.webp)

我們來延伸機票預訂情境，這次改用 A2A。

1. <strong>使用者向多代理系統提出要求</strong>：使用者與「旅遊代理」A2A 用戶端／代理互動，例如說：「請幫我預訂下週前往檀香山的整個行程，包括機票、酒店和租車。」

2. <strong>旅遊代理負責協調</strong>：旅遊代理收到這項複雜要求後，會運用其 LLM 推理任務內容，並判斷需要與其他專門代理互動。

3. <strong>代理間通訊</strong>：接着，旅遊代理會使用 A2A 協定連接下游代理，例如由不同公司建立的「航空公司代理」、「酒店代理」和「租車代理」。

4. <strong>委派任務執行</strong>：旅遊代理會向這些專門代理派發具體任務（例如「搜尋前往檀香山的航班」、「預訂酒店」、「租車」）。每個專門代理都會運行自己的 LLM，並使用自己的工具（這些工具本身亦可能是 MCP 伺服器），以執行指定部分的預訂工作。

5. <strong>整合回覆</strong>：所有下游代理完成任務後，旅遊代理會彙整結果（航班詳情、酒店確認資料、租車預訂），並以全面的聊天式回覆傳送給使用者。

## Natural Language Web (NLWeb)

長久以來，網站一直是使用者存取互聯網資訊和資料的主要方式。

我們來看看 NLWeb 的不同元件和優點，並透過旅遊應用程式的示例了解 NLWeb 的運作方式。

### NLWeb 的元件

- **NLWeb 應用程式（核心服務程式碼）**：處理自然語言問題的系統。它連接平台的不同部分以產生回覆。你可以將它視為網站<strong>自然語言功能的運作引擎</strong>。

- **NLWeb 協定**：這是一套網站自然語言互動的<strong>基本規則</strong>。它會以 JSON 格式（通常使用 Schema.org）傳回回覆。其目的是為「AI 網絡」建立簡單的基礎，正如 HTML 令網上分享文件成為可能。

- **MCP 伺服器（Model Context Protocol 端點）**：每個 NLWeb 設定也會作為 <strong>MCP 伺服器</strong>運作。這表示它可以與其他 AI 系統<strong>分享工具（例如「提問」方法）和資料</strong>。實際上，這讓 AI 代理可以使用網站的內容和功能，使該網站成為更廣泛「代理生態系統」的一部分。

- <strong>嵌入模型</strong>：這些模型用於將<strong>網站內容轉換為稱為向量的數值表示</strong>（嵌入）。這些向量以電腦可比較和搜尋的方式擷取意義。它們會儲存在特殊資料庫中，而使用者可以選擇想要使用的嵌入模型。

- **向量資料庫（檢索機制）**：此資料庫會<strong>儲存網站內容的嵌入資料</strong>。有人提出問題時，NLWeb 會檢查向量資料庫，快速找出最相關的資訊。它會按相似度排序，快速列出可能的答案。NLWeb 支援不同的向量儲存系統，例如 Qdrant、Snowflake、Milvus、Azure AI Search 和 Elasticsearch。

### NLWeb 示例

![NLWeb](../../../translated_images/zh-MO/nlweb-diagram.c1e2390b310e5fe4.webp)

再次以我們的旅遊預訂網站為例，這次由 NLWeb 驅動。

1. <strong>資料匯入</strong>：旅遊網站現有的產品目錄（例如航班清單、酒店描述、旅遊套票）會使用 Schema.org 格式化，或透過 RSS 摘要載入。NLWeb 工具會匯入這些結構化資料、建立嵌入，並將其儲存在本機或遠端向量資料庫中。

2. **自然語言查詢（人類）**：使用者瀏覽網站時，不必瀏覽選單，而是在聊天介面中輸入：「幫我找下週在檀香山適合家庭入住且設有泳池的酒店。」

3. **NLWeb 處理**：NLWeb 應用程式收到此查詢後，會將查詢傳送至 LLM 以理解內容，同時搜尋其向量資料庫，尋找相關酒店清單。

4. <strong>準確結果</strong>：LLM 協助解讀資料庫的搜尋結果，根據「適合家庭」、「泳池」和「檀香山」等條件找出最佳匹配項目，然後以自然語言格式化回覆。重要的是，回覆會引用網站目錄中的實際酒店，避免編造資訊。

5. **AI 代理互動**：由於 NLWeb 作為 MCP 伺服器運作，外部 AI 旅遊代理也可以連接至此網站的 NLWeb 執行個體。AI 代理接着可以使用 `ask` MCP 方法直接查詢網站：`ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 執行個體會處理查詢，運用其餐廳資訊資料庫（如已載入），並傳回結構化 JSON 回覆。

### 對 MCP/A2A/NLWeb 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學員交流、參加辦公時間，並取得 AI 代理問題的解答。

## 資源

- [初學者的 MCP](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [遷移至 MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb 專案庫](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## 上一課

[生產環境中的 AI 代理](../10-ai-agents-production/README.md)

## 下一課

[AI 代理的上下文工程](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->