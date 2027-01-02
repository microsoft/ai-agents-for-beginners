# GitHub MCP 伺服器範例

## 說明

這是為 Microsoft Reactor 舉辦的 AI Agents Hackathon 製作的示範。

此工具用於根據用戶的 GitHub 儲存庫推薦 Hackathon 專案。
做法如下：

1. **GitHub 代理程式** - 使用 GitHub MCP 伺服器擷取儲存庫及其相關資料。
2. **Hackathon 代理程式** - 取得 GitHub 代理程式提供的資料，並根據這些專案、用戶使用的程式語言，以及 AI Agents Hackathon 的專案主題，構思創意 Hackathon 專案。
3. <strong>活動代理程式</strong> - 活動代理程式會根據 Hackathon 代理程式的建議，從 AI Agent Hackathon 系列中推薦相關活動。
## 執行程式碼 

### 安裝相依項目

此可選的 Chainlit UI 使用 Chainlit 內置的 MCP 整合。Chainlit
2.12.0 目前需要 `mcp<2`，而課程中的其他 MCP 範例則使用
MCP SDK 2.3.0。請在獨立的虛擬環境中執行此示範：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 環境變數

此示範使用 Microsoft Agent Framework、Azure OpenAI Service、GitHub MCP Server 和 Azure AI Search。

請確保已設定適當的環境變數，以便使用這些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 執行 Chainlit 伺服器

此示範使用 Chainlit 作為聊天介面，以連線至 MCP 伺服器。 

若要啟動伺服器，請在終端機中使用以下命令：

```bash
chainlit run app.py -w
```

這應會在以下位置啟動 Chainlit 伺服器： `localhost:8000` 並以 `event-descriptions.md` 內容填入 Azure AI Search 索引。 

## 連線至 MCP 伺服器

若要連線至 GitHub MCP 伺服器，請選取「在此輸入訊息……」聊天方塊下方的「插頭」圖示：

![MCP 連線](../../../../../translated_images/zh-MO/mcp-chainlit-1.7ed66d648e3cfb28.webp)

然後，你可以按一下「連線 MCP」，新增連線至 GitHub MCP 伺服器的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

將「[YOUR PERSONAL ACCESS TOKEN]」替換為你實際的個人存取權杖。 

連線後，你應會在插頭圖示旁邊看到 (1) ，以確認連線成功。如果沒有，請嘗試使用 `chainlit run app.py -w`.

## 使用示範 

若要啟動推薦 Hackathon 專案的代理程式工作流程，你可以輸入類似以下的訊息： 

「為 GitHub 用戶 koreyspace 推薦 Hackathon 專案」

路由代理程式會分析你的要求，並判斷哪種代理程式組合 (GitHub、Hackathon 和活動) 最適合處理你的查詢。這些代理程式會協同合作，根據 GitHub 儲存庫分析、專案構思和相關科技活動提供全面的推薦。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->