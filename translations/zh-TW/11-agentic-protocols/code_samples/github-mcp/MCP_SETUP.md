# MCP 伺服器整合指南

## 必要條件
- 已安裝 Node.js (版本 14 或更新版本)
- npm 套件管理工具
- 具備必要相依套件的 Python 環境

## 設定步驟

1. **安裝 MCP 伺服器套件**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **啟動 MCP 伺服器**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   伺服器應會啟動並顯示連線 URL。

3. <strong>確認連線</strong>
   - 查看插頭圖示 (🔌) 在您的 Chainlit 介面中
   - 一個數字 (1) 應會出現在插頭圖示旁，表示已成功連線
   - 主控台應顯示：「GitHub 外掛程式設定已成功完成」 (以及其他狀態行)

## 疑難排解

### 常見問題

1. <strong>連接埠衝突</strong>
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   解決方法：使用以下指令變更連接埠：
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. <strong>驗證問題</strong>
   - 確認 GitHub 認證資料已正確設定
   - 檢查 .env 檔案是否包含必要的權杖
   - 確認 GitHub API 存取權

3. <strong>連線失敗</strong>
   - 確認伺服器正在預期的連接埠上執行
   - 檢查防火牆設定
   - 確認 Python 環境已安裝必要套件

## 連線確認

符合以下條件時，表示您的 MCP 伺服器已正確連線：
1. 主控台顯示「GitHub 外掛程式設定已成功完成」
2. 連線記錄顯示「✓ MCP 連線狀態：啟用中」
3. GitHub 指令可在聊天介面中正常運作

## 環境變數

您的 .env 檔案中必須包含：
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## 測試連線

在聊天中傳送以下測試訊息：
```
Show me the repositories for username: [GitHub Username]
```
成功的回應會顯示儲存庫資訊。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->