# Github MCP 伺服器範例

## 說明

這是為 Microsoft Reactor 舉辦的 AI Agents 黑客松製作的示範。

這些工具用於根據使用者的 Github 儲存庫推薦黑客松專案。
做法如下：

1. **Github Agent** - 使用 Github MCP 伺服器擷取儲存庫及相關資訊。
2. **Hackathon Agent** - 接收 Github Agent 提供的資料，根據專案、使用者使用的語言，以及 AI Agents 黑客松的專案主題，提出有創意的黑客松專案構想。
3. **Events Agent** - 活動代理程式會根據黑客松代理程式的建議，推薦 AI Agent Hackathon 系列中的相關活動。
## 執行程式碼 

### 安裝相依套件

這個選用的 Chainlit UI 使用 Chainlit 內建的 MCP 整合功能。Chainlit
2.12.0 目前需要 `mcp<2`，而課程中的其他 MCP 範例使用
MCP SDK 2.3.0。請將此示範放在獨立的虛擬環境中：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境變數

此示範使用 Microsoft Agent Framework、Azure OpenAI Service、Github MCP 伺服器和 Azure AI Search。

請確認已設定正確的環境變數，以便使用這些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 執行 Chainlit 伺服器

若要連線至 MCP 伺服器，此示範會使用 Chainlit 作為聊天介面。 

若要執行伺服器，請在終端機中使用以下命令：

```bash
chainlit run app.py -w
```

這應該會在 `localhost:8000` 啟動 Chainlit 伺服器，並使用 `event-descriptions.md` 內容填入 Azure AI Search 索引。 

## 連線至 MCP 伺服器

若要連線至 Github MCP 伺服器，請選取「在『在此輸入訊息…』聊天方塊下方的「插頭」圖示：

![MCP 連線](../../../../../translated_images/zh-TW/mcp-chainlit-1.7ed66d648e3cfb28.webp)

接著，您可以按一下「連線至 MCP」，新增連線至 Github MCP 伺服器的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

將「[YOUR PERSONAL ACCESS TOKEN]」替換為您實際的個人存取權杖。 

連線後，您應該會在插頭圖示旁看到 (1)，表示已連線。如果沒有，請嘗試使用 `chainlit run app.py -w` 重新啟動 chainlit 伺服器。

## 使用示範 

若要啟動推薦黑客松專案的代理程式工作流程，您可以輸入類似以下的訊息： 

「為 Github 使用者 koreyspace 推薦黑客松專案」

Router Agent 會分析您的請求，並判斷由哪些代理程式（GitHub、Hackathon 和 Events）組合處理您的查詢最合適。這些代理程式會協同合作，根據 GitHub 儲存庫分析、專案構想及相關科技活動，提供全面的建議。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->