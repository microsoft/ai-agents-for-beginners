---
name: testing-course-samples
---
# 測試課程範例

確認課程筆記本和程式碼範例能否在有效的
Microsoft Foundry / Azure OpenAI 環境中執行。此儲存庫提供一個執行器，位於
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) 可
以無介面模式執行每個 Python 筆記本，並列印 PASS/FAIL 矩陣。

## 適用時機
- 「驗證所有筆記本 / 範例是否能在我的 Azure 訂用帳戶中執行。」
- 「升級套件或變更模型後，對課程進行冒煙測試。」
- 「哪些課程仍能在即時環境中通過 / 失敗？」

請 <strong>勿</strong> 將此工具用於 AI Smoke Test GitHub Action，該動作會驗證 (已部署的 <em>代管</em>
代理程式 — 請參閱 [`tests/README.md`](../../../tests/README.md))。此技能
會在本機執行筆記本。

## 必要條件 (請先確認)
啟動 Python 或安裝相依套件之前，請先檢閱執行器以及
所有預計執行的筆記本內容。使用 `-List` 預覽選取項目
而不啟動 Python。請勿在有憑證的環境中執行未經檢閱的 PR 分支或遭竄改的複本
。

1. **Python 3.12+** 以及課程相依套件： `python -m pip install -r requirements.txt`
   以及執行器： `python -m pip install nbconvert ipykernel`.
2. **`.env` 位於儲存庫根目錄** (複製自 [`.env.example`](../../../../../.env.example)) 且至少包含：
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry 專案端點
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 未遭棄用的部署 (例如 `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) 以及 `AZURE_OPENAI_DEPLOYMENT`
     適用於直接呼叫 Azure OpenAI 的課程 (Lesson 06、02-azure-openai、14 handoff human-loop/已完成 — 範例使用).
3. **`az login`** 進行驗證 `AzureCliCredential` (Entra ID，無金鑰).
4. 確認模型部署已存在：
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## 執行驗證
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
若缺少 `-TrustSelectedNotebooks` 和選取項目，執行便會安全地停止
(`-Filter`, `-Only`或 `-All`). `-All` 不能與選取篩選條件併用。
篩選條件只是方便選取的工具，並非安全界線；使用寬泛的萬用字元可能會
納入新加入的筆記本。請檢閱選取的內容，而不只是檔名。

信任確認聲明 <strong>不是沙箱</strong>, 簽章檢查，也不保證
筆記本是安全的。筆記本程式碼會以您的使用者權限執行，並可存取
可讀取的檔案 (包括 `.env`)繼承的環境變數、網路
資源和可用的 Azure 憑證。筆記本有納入版本控制，或 Git 工作目錄乾淨
都不能證明它可信。遭惡意修改的執行器可以移除自身的防護機制。
若要檢查或執行確實不受信任的程式碼，請使用可信任的執行器，並另行強制執行隔離，且不得提供憑證或
敏感掛載項目。

此指令碼會將已執行的副本、每個筆記本的記錄檔，以及 `results.json` 寫入
`$env:TEMP\aiab-nbval` ，並以失敗數量作為結束代碼。

暫時性失敗 (共用訂用帳戶的 HTTP 429 速率限制、偶發的
`AzureCliCredential` 權杖異常或逾時) 都會自動重試
(`-Retries`，預設重試 2 次，並採用 `-RetryDelaySeconds` 退避間隔，預設為 20)。如果
模型部署經常發生 429，請檢查訂用帳戶的 GlobalStandard
TPM 配額 (`az cognitiveservices usage list -l <region>`) — 提高單一
部署的容量，無法解決 <em>訂用帳戶</em> 配額已用盡的問題。

## 解讀結果
- `PASS` — 筆記本已從頭到尾執行，且沒有任何儲存格發生錯誤。
- `FAIL` — 顯示第一 `*Error` / `*Exception` 行；如需完整追蹤資訊，請開啟輸出目錄中相應的
  `log_*.txt` 。
- 單一筆記本的失敗情形會受 `-Timeout` (每個儲存格)限制，因此卡住的
  human-in-the-loop 儲存格會顯示為 `StdinNotImplementedError` 而不會造成程序卡住。

## 需要額外資源的課程 (若缺少這些資源，預期會失敗)
| 課程 | 額外需求 |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`，金鑰) — 有記憶體內的備援路徑 |
| 11 MCP / GitHub | GitHub MCP 伺服器 + PAT |
| 13 memory (cognee) | `cognee` 已設定模型提供者 |
| 15 browser-use | 已安裝 Playwright 瀏覽器 (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local 執行階段 + 已下載的 Qwen 模型 (在裝置上執行，不使用雲端) |
| `*-dotnet-*` 筆記本 | .NET Interactive 核心 (預設排除；請使用 `-IncludeDotnet`) |

## 回報結果
請依課程彙整成 PASS/FAIL 表格，並區分真正的迴歸問題
(程式碼/或待修正的設定錯誤) 與環境缺漏 (缺少 Search/Foundry Local/PAT),
並為每個實際失敗項目附上失敗的 `log_*.txt` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->