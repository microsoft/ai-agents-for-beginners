# GitHub MCP 伺服器範例

## 描述

這是為 Microsoft Reactor 舉辦的 AI Agents Hackathon 製作的示範。

這些工具用於根據使用者的 GitHub repos 推薦黑客松專案。
方法如下：

1. **GitHub Agent** - 使用 GitHub MCP Server 擷取 repos 及其相關資訊。
2. **Hackathon Agent** - 接收 GitHub Agent 的資料，根據使用者的專案、所用語言，以及 AI Agents 黑客松的專案賽道，構思創意黑客松專案點子。
3. **Events Agent** - 根據 Hackathon Agent 的建議，Events Agent 會從 AI Agent Hackathon 系列中推薦相關活動。
## 執行程式碼 

### 安裝相依項目

這個選用的 Chainlit UI 使用 Chainlit 內置的 MCP 整合。Chainlit
2.12.0 目前需要 `mcp<2`，而課程中的其他 MCP 範例使用
MCP SDK 2.3.0。請在獨立的虛擬環境中執行此示範：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境變數

此示範使用 Microsoft Agent Framework、Azure OpenAI Service、GitHub MCP Server 和 Azure AI Search。

請確保已設定正確的環境變數以使用這些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 執行 Chainlit 伺服器

為了連接 MCP 伺服器，此示範使用 Chainlit 作為聊天介面。 

請在終端機中使用以下命令啟動伺服器：

```bash
chainlit run app.py -w
```

這應會在 `localhost:8000` 啟動 Chainlit 伺服器，並以 `event-descriptions.md` 內容填入 Azure AI Search 索引。 

## 連接 MCP 伺服器

若要連接 GitHub MCP Server，請選取「在『在這裏輸入訊息..』聊天方塊下方的「插頭」圖示：

![MCP Connect](../../../../../translated_images/zh-HK/mcp-chainlit-1.7ed66d648e3cfb28.webp)

然後你可以按一下「連接 MCP」，新增連接至 GitHub MCP Server 的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

將 "[YOUR PERSONAL ACCESS TOKEN]" 替換為你的實際個人存取權杖。 

連接後，你應會看到插頭圖示旁邊有 (1)，確認已成功連接。如果沒有，請嘗試使用 `chainlit run app.py -w` 重新啟動 Chainlit 伺服器。

## 使用示範 

若要啟動推薦黑客松專案的代理工作流程，你可以輸入類似以下的訊息： 

"為 GitHub 使用者 koreyspace 推薦黑客松專案"

Router Agent 會分析你的要求，並判斷由哪些代理（GitHub、Hackathon 和 Events）組合處理你的查詢最為合適。這些代理會協同合作，根據 GitHub 儲存庫分析、專案構思及相關科技活動，提供全面的建議。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->