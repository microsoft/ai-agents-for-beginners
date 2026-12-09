# Github MCP 伺服器示例

## 描述

這是為 Microsoft Reactor 舉辦的 AI Agents 黑客松創作的示範。

這些工具用於根據使用者的 Github 儲存庫推薦黑客松專案。
具體做法如下：

1. **Github Agent** - 使用 Github MCP Server 擷取儲存庫及相關資訊。
2. **Hackathon Agent** - 接收 Github Agent 提供的資料，並根據專案、使用者使用的程式語言，以及 AI Agents 黑客松的專案組別，構思有創意的黑客松專案點子。
3. **Events Agent** - 根據黑客松代理的建議，活動代理會推薦 AI Agent Hackathon 系列中的相關活動。
## 執行程式碼 

### 安裝相依套件

這個選用的 Chainlit UI 使用 Chainlit 內建的 MCP 整合功能。Chainlit
2.12.0 目前需要 `mcp<2`，而課程中的其他 MCP 範例使用
MCP SDK 2.3.0。請在獨立的虛擬環境中執行此示範：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境變數

此示範使用 Microsoft Agent Framework、Azure OpenAI Service、Github MCP Server 和 Azure AI Search。

請確保已設定適當的環境變數，以使用這些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 執行 Chainlit 伺服器

為連接至 MCP 伺服器，此示範使用 Chainlit 作為聊天介面。 

若要執行伺服器，請在終端機中使用以下命令：

```bash
chainlit run app.py -w
```

這會在 `localhost:8000` 啟動 Chainlit 伺服器，並以 `event-descriptions.md` 內容填入 Azure AI Search 索引。 

## 連接至 MCP 伺服器

若要連接至 Github MCP Server，請選取「在此輸入訊息..」聊天方塊下方的「插頭」圖示：

![MCP 連接](../../../../../translated_images/zh-MO/mcp-chainlit-1.7ed66d648e3cfb28.webp)

接著，您可以按一下「連接 MCP」，新增連接至 Github MCP Server 的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

將「[YOUR PERSONAL ACCESS TOKEN]」替換為您的實際個人存取權杖。 

連接後，您應會在插頭圖示旁看到 (1)，確認已成功連接。如果沒有，請嘗試使用 `chainlit run app.py -w` 重新啟動 chainlit 伺服器。

## 使用示範 

若要啟動推薦黑客松專案的代理工作流程，您可以輸入類似以下的訊息： 

「為 Github 使用者 koreyspace 推薦黑客松專案」

Router Agent 會分析您的要求，並判斷由哪些代理（GitHub、Hackathon 和 Events）組合處理您的查詢最為合適。這些代理會協同工作，根據 GitHub 儲存庫分析、專案構思及相關科技活動，提供全面的推薦。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->