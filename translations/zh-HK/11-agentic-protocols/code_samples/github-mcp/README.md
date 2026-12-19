# GitHub MCP Server 範例

## 說明

這是為 Microsoft Reactor 舉辦的 AI Agents Hackathon 製作的示範。

此工具會根據使用者的 GitHub 儲存庫，推薦黑客松專案。
做法如下：

1. **GitHub Agent** - 使用 GitHub MCP Server 取得儲存庫及相關資訊。
2. **Hackathon Agent** - 取得 GitHub Agent 提供的資料，並根據使用者的專案、所用語言，以及 AI Agents Hackathon 的專案主題，構思創意黑客松專案。
3. **Events Agent** - Events Agent 會根據 Hackathon Agent 的建議，從 AI Agent Hackathon 系列中推薦相關活動。
## 執行程式碼 

### 安裝相依套件

這個可選用的 Chainlit UI 使用 Chainlit 內建的 MCP 整合功能。Chainlit
2.12.0 目前要求使用 `mcp<2`，而課程中的其他 MCP 範例則使用
MCP SDK 2.3.0。請在獨立的虛擬環境中執行此示範：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境變數

此示範使用 Microsoft Agent Framework、Azure OpenAI Service、GitHub MCP Server 及 Azure AI Search。

請確保已設定正確的環境變數，以使用這些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 執行 Chainlit Server

此示範使用 Chainlit 作為聊天介面，以連線至 MCP server。 

若要執行 server，請在終端機中使用以下指令：

```bash
chainlit run app.py -w
```

這樣應該會啟動 Chainlit server，網址為 `localhost:8000` 並會同時將以下內容填入 Azure AI Search 索引： `event-descriptions.md` 內容。 

## 連線至 MCP Server

若要連線至 GitHub MCP Server，請選取「在「在此輸入訊息..」聊天方塊下方的「插頭」圖示：

![MCP 連線](../../../../../translated_images/zh-HK/mcp-chainlit-1.7ed66d648e3cfb28.webp)

接著，你可以按一下「Connect an MCP」，加入連線至 GitHub MCP Server 的指令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

請將「[YOUR PERSONAL ACCESS TOKEN]」替換為你實際的個人存取權杖。 

連線後，你應該會看到 (1) 在插頭圖示旁邊，以確認已連線。如果沒有，請嘗試使用 `chainlit run app.py -w`.

## 使用示範 

若要啟動推薦黑客松專案的代理程式工作流程，可以輸入類似以下的訊息： 

「為 GitHub 使用者 koreyspace 推薦黑客松專案」

Router Agent 會分析你的要求，並判斷應使用哪些代理程式組合 (GitHub、Hackathon 和 Events) 來處理你的查詢。這些代理程式會協同合作，根據 GitHub 儲存庫分析、專案構思及相關科技活動，提供全面的推薦。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->