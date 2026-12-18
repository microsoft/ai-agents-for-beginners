# MCP 伺服器整合指南

## 先決條件
- 已安裝 Node.js (版本 14 或以上)
- npm 套件管理程式
- 已安裝所需相依套件的 Python 環境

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

3. <strong>驗證連線</strong>
   - 查看插頭圖示 (🔌) 在你的 Chainlit 介面中
   - 一個數字 (1) 應會顯示在插頭圖示旁，表示已成功連線
   - 主控台應會顯示：「GitHub plugin setup completed successfully」 (以及其他狀態行)

## 疑難排解

### 常見問題

1. <strong>連接埠衝突</strong>
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   解決方法：使用以下方式更改連接埠：
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. <strong>驗證問題</strong>
   - 確保已正確設定 GitHub 憑證
   - 檢查 .env 檔案是否包含所需的權杖
   - 確認可存取 GitHub API

3. <strong>連線失敗</strong>
   - 確認伺服器正在預期的連接埠上執行
   - 檢查防火牆設定
   - 確認 Python 環境已安裝所需套件

## 驗證連線

符合以下情況時，即表示 MCP 伺服器已正確連線：
1. 主控台顯示「GitHub plugin setup completed successfully」
2. 連線記錄顯示「✓ MCP Connection Status: Active」
3. GitHub 指令可在聊天介面中正常使用

## 環境變數

以下項目必須加入 .env 檔案：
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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->