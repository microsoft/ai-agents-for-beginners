# Github MCP 伺服器範例

## 描述

這是 Microsoft Reactor 舉辦的 AI Agents Hackathon 的示範專案。

此工具用於根據使用者的 Github 儲存庫推薦黑客松專案。
作法如下：

1. **Github 代理程式** - 使用 Github MCP Server 擷取儲存庫及其相關資訊。
2. <strong>黑客松代理程式</strong> - 取得 Github 代理程式提供的資料，並根據使用者的專案、使用的語言，以及 AI Agents Hackathon 的專案軌道，構思有創意的黑客松專案點子。
3. <strong>活動代理程式</strong> - 活動代理程式會根據黑客松代理程式的建議，從 AI Agent Hackathon 系列中推薦相關活動。
## 執行程式碼 

### 安裝相依套件

這個選用的 Chainlit UI 使用 Chainlit 內建的 MCP 整合功能。Chainlit
2.12.0 目前需要 `mcp<2`，而課程中的其他 MCP 範例使用
MCP SDK 2.3.0。請將此示範專案放在自己的虛擬環境中：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境變數

此示範專案使用 Microsoft Agent Framework、Azure OpenAI Service、Github MCP Server 和 Azure AI Search。

請確認已設定適當的環境變數，以使用這些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 執行 Chainlit 伺服器

若要連線至 MCP 伺服器，此示範專案會使用 Chainlit 作為聊天介面。 

若要執行伺服器，請在終端機中使用以下命令：

```bash
chainlit run app.py -w
```

這應會啟動 Chainlit 伺服器，網址為 `localhost:8000` 並將 `event-descriptions.md` 內容填入 Azure AI Search 索引。 

## 連線至 MCP 伺服器

若要連線至 Github MCP Server，請選取「在此輸入訊息……」聊天方塊下方的「插頭」圖示：

![MCP 連線](../../../../../translated_images/zh-TW/mcp-chainlit-1.7ed66d648e3cfb28.webp)

接著，您可以按一下「Connect an MCP」，新增連線至 Github MCP Server 的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

請將「[YOUR PERSONAL ACCESS TOKEN]」替換為您實際的 Personal Access Token。 

連線後，您應該會看到 (1) 出現在插頭圖示旁，以確認已連線。如果沒有，請嘗試使用 `chainlit run app.py -w`.

## 使用示範專案 

若要啟動推薦黑客松專案的代理程式工作流程，您可以輸入類似以下的訊息： 

「為 Github 使用者 koreyspace 推薦黑客松專案」

路由代理程式會分析您的要求，並判斷哪些代理程式組合 (GitHub、Hackathon 和 Events) 最適合處理您的查詢。這些代理程式會協同合作，根據 GitHub 儲存庫分析、專案構思和相關科技活動，提供全面的推薦。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->