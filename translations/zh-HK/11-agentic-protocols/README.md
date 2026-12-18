# 使用代理式協定 (MCP、A2A 和 NLWeb)

[![代理式協定](../../../translated_images/zh-HK/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(按一下上方圖片觀看本課程的影片)_

隨着 AI 代理的應用日益普及，對確保標準化、安全性及支援開放創新的協定的需求亦隨之增加。本課程會介紹 3 種旨在滿足這些需求的協定：模型上下文協定 (MCP)、代理對代理 (A2A) 及自然語言網絡 (NLWeb).

## 簡介

本課程會涵蓋：

• **MCP** 如何讓 AI 代理存取外部工具和資料，以完成使用者的任務。

• 如何 **A2A** 促進不同 AI 代理之間的通訊和協作。

• **NLWeb** 如何為任何網站提供自然語言介面，讓 AI 代理探索並與內容互動。

## 學習目標

• <strong>識別</strong> MCP、A2A 和 NLWeb 在 AI 代理方面的核心用途和優點。

• <strong>解釋</strong> 每種協定如何促進 LLM、工具及其他代理之間的通訊和互動。

• <strong>認識</strong> 每種協定在建構複雜代理式系統中所擔當的不同角色。

## 模型上下文協定

「 **模型上下文協定 (MCP)** 」是一種開放標準，為應用程式提供標準化方式，讓它們向 LLM 提供上下文和工具。這讓 AI 代理能以一致的方式連接不同資料來源和工具，成為一種「通用轉接器」。

接下來，我們會了解 MCP 的元件、相較於直接使用 API 的優點，以及 AI 代理如何使用 MCP 伺服器的例子。

### MCP 核心元件

MCP 採用 **用戶端－伺服器架構** ，其核心元件包括：

• <strong>主機</strong> 是 LLM 應用程式， (例如 VSCode 等程式碼編輯器，) 負責啟動與 MCP 伺服器的連線。

• <strong>用戶端</strong> 是主機應用程式中的元件，負責維持與伺服器的一對一連線。

• <strong>伺服器</strong> 是提供特定功能的輕量級程式。

協定包含三種核心原語，代表 MCP 伺服器提供的功能：

• <strong>工具</strong>: 這些是 AI 代理可呼叫以執行操作的個別動作或函式。例如，天氣服務可能會提供「查詢天氣」工具，而電子商務伺服器可能會提供「購買產品」工具。MCP 伺服器會在其功能清單中列出每項工具的名稱、說明，以及輸入/和輸出結構描述。

• <strong>資源</strong>: 這些是 MCP 伺服器可提供、用戶端可按需要擷取的唯讀資料項目或文件。例子包括檔案內容、資料庫記錄或記錄檔。資源可以是文字， (例如程式碼或 JSON，) 也可以是二進制資料， (例如圖片或 PDF。).

• <strong>提示</strong>: 這些是預先定義的範本，提供建議提示，讓工作流程可以更複雜。

### MCP 的優點

MCP 為 AI 代理帶來多項顯著優點：

• <strong>動態探索工具</strong>: 代理可動態接收伺服器提供的可用工具清單，以及各工具的用途說明。這與傳統 API 不同，傳統 API 通常需要以靜態程式碼進行整合，亦即任何 API 變更都需要更新程式碼。MCP 採用「整合一次」的方式，令系統更具適應能力。

• **跨 LLM 互通**: MCP 可配合不同 LLM 使用，讓你靈活更換核心模型，以評估哪個模型效能更佳。

• <strong>標準化安全性</strong>: MCP 包含標準驗證方式，新增對其他 MCP 伺服器的存取權時更容易擴展。相比之下，管理不同傳統 API 的各種金鑰和驗證類型會較繁複。

### MCP 範例

![MCP 示意圖](../../../translated_images/zh-HK/mcp-diagram.e4ca1cbd551444a1.webp)

想像一位使用者想透過由 MCP 提供支援的 AI 助理預訂機票。

1. <strong>連線</strong>: AI 助理 (即 MCP 用戶端，) 會連接航空公司提供的 MCP 伺服器。

2. <strong>探索工具</strong>: 用戶端向航空公司的 MCP 伺服器詢問：「你有哪些可用工具？」伺服器會回覆「搜尋航班」和「預訂航班」等工具。

3. <strong>呼叫工具</strong>: 然後你向 AI 助理提出要求：「請搜尋一班由波特蘭飛往檀香山的航班。」AI 助理利用其 LLM 判斷需要呼叫「搜尋航班」工具，並將相關參數 (出發地、目的地) 傳送至 MCP 伺服器。

4. <strong>執行及回覆</strong>: MCP 伺服器作為包裝程式，實際呼叫航空公司的內部預訂 API。之後，它會接收航班資料， (例如 JSON 資料，) 再傳回 AI 助理。

5. <strong>進一步互動</strong>: AI 助理會顯示航班選項。你選定航班後，助理可能會在同一個 MCP 伺服器上呼叫「預訂航班」工具，完成預訂。

## 代理對代理協定 (A2A)

MCP 專注於將 LLM 連接至工具，而 **代理對代理 (A2A) 協定** 則更進一步，讓不同 AI 代理之間能夠通訊和協作。A2A 連接不同機構、環境和技術堆疊中的 AI 代理，以共同完成任務。

我們會探討 A2A 的元件和優點，並了解它如何應用於我們的旅遊應用程式。

這個 [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) 會在一個 Python 程序內傳遞代理之間的訊息。它使用 [標準課程設定](../00-course-setup/README.md)，並非 A2A 用戶端或伺服器。

如要改為連接遠端 A2A 代理，請安裝 [選用的 A2A 需求套件](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) 至相同環境。在儲存庫根目錄執行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。這會安裝 Microsoft 的預覽版 `agent-framework-a2a` 轉接器及相容的 `a2a-sdk` 協定程式庫。請參閱 [連接至 A2A 代理](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) 以查看用戶端範例。

### A2A 核心元件

A2A 專注於促進代理之間的通訊，並讓它們協作完成使用者任務中的子任務。協定的各個元件都為此作出貢獻：

#### 代理卡

代理卡與 MCP 伺服器分享工具清單的方式相似，會包含：
- 代理名稱。
- 代理 **一般任務的說明，** 即代理負責完成的任務。
- 代理的 **特定技能清單，** 附有說明，讓其他代理 (甚至人類使用者) 了解何時及為何需要呼叫該代理。
- 代理目前的 **端點 URL** 。
- 代理的 <strong>版本</strong> 及 <strong>功能</strong> ，例如串流回應和推送通知。

#### 代理執行器

代理執行器負責 **將使用者聊天的上下文傳送至遠端代理；**, 遠端代理需要這些內容來了解要完成的任務。在 A2A 伺服器中，代理會使用自己的大型語言模型 (LLM) 解析傳入的請求，並利用自己的內部工具執行任務。

#### 產物

遠端代理完成所要求的任務後，會將其工作成果建立為產物。產物 **包含代理工作的結果、**, 已完成事項的 **說明，**, 以及透過協定傳送的 **文字上下文。** 傳送產物後，與遠端代理的連線會關閉，直至再次需要時才重新連接。

#### 事件佇列

此元件用於 **處理更新和傳遞訊息。**. 在正式環境的代理式系統中，這一點尤其重要，可避免代理之間的連線在任務完成前中斷；特別是完成任務可能需要較長時間的情況。

### A2A 的優點

• <strong>加強協作</strong>: 讓不同供應商和平台的代理可以互動、分享上下文並協同工作，促進原本互不連接的系統之間順暢地自動化。

• <strong>靈活選擇模型</strong>: 每個 A2A 代理都可以自行決定用哪個 LLM 處理請求，因而可為每個代理採用最佳化或微調的模型；這與某些 MCP 情境中只連接單一 LLM 不同。

• <strong>內置驗證</strong>: 驗證功能直接整合至 A2A 協定中，為代理互動提供穩健的安全架構。

### A2A 範例

![A2A 示意圖](../../../translated_images/zh-HK/A2A-Diagram.8666928d648acc26.webp)

讓我們延伸剛才的旅遊預訂情境，這次改用 A2A。

1. <strong>使用者向多代理提出請求</strong>: 使用者與「旅遊代理」A2A 用戶端互動，/例如說：「請預訂下星期去檀香山的整個行程，包括機票、酒店和租車。」

2. <strong>旅遊代理進行協調</strong>: 旅遊代理收到這項複雜請求後，會運用其 LLM 推理任務內容，並判斷需要與其他專門代理互動。

3. <strong>代理間通訊</strong>: 接着，旅遊代理會使用 A2A 協定連接下游代理，例如由不同公司建立的「航空公司代理」、「酒店代理」和「租車代理」。

4. <strong>委派任務執行</strong>: 旅遊代理會將特定任務傳送給這些專門代理， (例如「搜尋飛往檀香山的航班」、「預訂酒店」、「租車」，)每個專門代理都會執行自己的 LLM 並使用自己的工具， (而這些工具本身亦可以是 MCP 伺服器，)各自完成預訂流程中的指定部分。

5. <strong>彙整回覆</strong>: 所有下游代理完成任務後，旅遊代理會彙整結果， (包括航班資料、酒店確認和租車預訂，) 然後以全面的聊天式回覆傳送給使用者。

## 自然語言網絡 (NLWeb)

長久以來，網站一直是使用者瀏覽互聯網資訊和資料的主要途徑。

接下來，我們會透過旅遊應用程式，了解 NLWeb 的不同元件、優點，以及 NLWeb 的運作方式。

### NLWeb 的元件

- **NLWeb 應用程式 (核心服務程式碼)**: 這個系統負責處理自然語言問題，並連接平台的不同部分以產生回覆。你可以將它視為網站 **自然語言功能的運作引擎。** NLWeb 協定

- **NLWeb 協定**: 是一套 **自然語言互動的基本規則，** 以 JSON 格式傳回回覆， (通常會使用 Schema.org)。其目的是為「AI 網絡」建立簡單的基礎，就如 HTML 讓文件可以在網上分享一樣。

- **MCP 伺服器 (模型上下文協定端點)**: 每個 NLWeb 設定亦可作為 **MCP 伺服器。**. 這表示它可以 **分享工具， (例如「提問」方法，) 以及資料** 給其他 AI 系統。實際上，這讓 AI 代理能使用網站的內容和功能，令網站成為更廣泛「代理生態系統」的一部分。

- <strong>嵌入模型</strong>: 這些模型用於將 **網站內容轉換為稱為向量的數值表示，** (即嵌入向量)。這些向量以電腦可比較和搜尋的方式捕捉內容的意思。它們會儲存在特殊資料庫中，使用者可以選擇想使用的嵌入模型。

- **向量資料庫 (擷取機制)**: 此資料庫 **會儲存網站內容的嵌入向量。**. 有人提出問題時，NLWeb 會檢查向量資料庫，快速找出最相關的資訊，並按相似度排列可能的答案，迅速列出結果。NLWeb 支援不同的向量儲存系統，例如 Qdrant、Snowflake、Milvus、Azure AI Search 和 Elasticsearch。

### NLWeb 範例

![NLWeb](../../../translated_images/zh-HK/nlweb-diagram.c1e2390b310e5fe4.webp)

再次以我們的旅遊預訂網站為例，不過這次網站由 NLWeb 提供支援。

1. <strong>資料擷取</strong>: 旅遊網站現有的產品目錄， (例如航班列表、酒店介紹、旅遊套票，) 會使用 Schema.org 格式化，或透過 RSS 摘要載入。NLWeb 的工具會擷取這些結構化資料、建立嵌入向量，並將其儲存於本機或遠端向量資料庫。

2. **自然語言查詢 (使用者)**: 瀏覽網站時，不必在選單中逐項查找，只需在聊天介面輸入：「幫我找一間下星期在檀香山設有泳池、適合家庭入住的酒店。」

3. **NLWeb 處理**: NLWeb 應用程式會接收這項查詢，並將查詢傳送至 LLM 以理解其內容，同時搜尋向量資料庫，找出相關酒店列表。

4. <strong>準確結果</strong>: LLM 會協助解讀資料庫的搜尋結果，根據「適合家庭」、「泳池」和「檀香山」等條件找出最合適的選項，然後以自然語言整理回覆。重要的是，回覆會引用網站目錄中實際存在的酒店，避免捏造資訊。

5. **AI 代理互動**: 由於 NLWeb 會作為 MCP 伺服器，外部 AI 旅遊代理亦可以連接此網站的 NLWeb 執行個體。之後，AI 代理便可使用 `ask` MCP 方法直接查詢網站： `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 執行個體會處理查詢，並利用其餐廳資料庫 (（如已載入）)傳回結構化 JSON 回覆。

### 對 MCP 有更多疑問？/A2A/或 NLWeb？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加答疑時段，並獲得 AI 代理問題的解答。

## 資源

- [初學者的 MCP](https://aka.ms/mcp-for-beginners)  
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