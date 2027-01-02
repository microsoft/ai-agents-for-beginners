---
name: testing-course-samples
---
# 測試課程範例

驗證課程筆記本和程式碼範例能否在實際的
Microsoft Foundry / Azure OpenAI 設定上執行。此 repo 隨附一個執行器，位於
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) 可
以無介面模式執行每個 Python 筆記本，並輸出 PASS/FAIL 矩陣。

## 使用時機
- 「驗證所有筆記本 / 範例是否能在我的 Azure 訂用帳戶上執行。」
- 「升級套件或變更模型後，對課程進行冒煙測試。」
- 「哪些課程仍然通過 / 在實際環境中失敗？」

請 <strong>不要</strong> 將此用於 AI Smoke Test GitHub Action (用來驗證 <em>已部署的</em>
託管代理程式 — 請參閱 [`tests/README.md`](../../../tests/README.md))。此技能
會在本機執行筆記本。

## 先決條件 (先檢查)
開始啟動 Python 或安裝相依性之前，請檢視執行器及你打算執行的每個筆記本
內容。使用 `-List` 以預覽所選項目
而不啟動 Python。請勿在含有憑證的環境中執行未經檢視的 PR 分支或遭竄改的複本
。

1. **Python 3.12+** 及課程相依性： `python -m pip install -r requirements.txt`
   以及執行器： `python -m pip install nbconvert ipykernel`.
2. **`.env` 在 repo 根目錄** (從 [`.env.example`](../../../../../.env.example)) 並至少包含：
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry 專案端點
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 一個未棄用的部署 (例如 `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) 和 `AZURE_OPENAI_DEPLOYMENT`
     適用於直接呼叫 Azure OpenAI 的課程 (第 06 課、02-azure-openai、14 handoff/人工介入循環).
3. **`az login`** 已完成 — 範例會使用 `AzureCliCredential` (Entra ID，無需金鑰).
4. 確認模型部署存在：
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
若沒有則會 fail closed `-TrustSelectedNotebooks` 以及選擇條件
(`-Filter`, `-Only`，或 `-All`). `-All` 不能與選擇篩選器同時使用。
篩選器是方便選擇用，並非安全邊界；寬泛的萬用字元可能會
包含新加入的筆記本。請檢視選取的內容，而不只是檔案名稱。

信任確認 <strong>並非沙箱</strong>, 簽章檢查，亦非保證
筆記本安全。筆記本程式碼會以你的使用者權限執行，並可存取
可讀取的檔案 (包括 `.env`)、繼承的環境變數、網絡
資源，以及可用的 Azure 憑證。已追蹤的筆記本或乾淨的 Git 樹狀目錄
並不能證明可信。惡意修改過的執行器可以移除自己的閘門。
如果需要檢查或執行真正不受信任的程式碼，請使用可信的執行器，並另行強制隔離，且不提供憑證或
敏感掛載。

指令碼會將已執行的副本、每本筆記本的記錄檔，以及 `results.json` 寫入
`$env:TEMP\aiab-nbval` ，並以失敗數目作為結束代碼。

暫時性失敗 (共用訂用帳戶的 HTTP 429 速率限制、偶發的
`AzureCliCredential` 權杖問題或逾時) 會自動重試
(`-Retries`，預設 2 次，並採用 `-RetryDelaySeconds` 退避，預設 20)。如果
模型部署經常遇到 429，請檢查訂用帳戶的 GlobalStandard
TPM 配額 (`az cognitiveservices usage list -l <region>`) — 提高單一
部署的容量，在 <em>訂用帳戶</em> 配額耗盡時並無幫助。

## 解讀結果
- `PASS` — 筆記本已由頭到尾執行，沒有儲存格錯誤。
- `FAIL` — 顯示第一 `*Error` / `*Exception` 行；請開啟輸出目錄中相應的
  `log_*.txt` 以查看完整的堆疊追蹤。
- 單一筆記本的失敗會受 `-Timeout` (每個儲存格)限制，因此卡住的
  人工介入循環儲存格會顯示為 `StdinNotImplementedError` 而非一直掛起。

## 需要額外資源的課程 (預期在沒有這些資源時會失敗)
| 課程 | 額外需求 |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`、金鑰) — 有記憶體內備援路徑 |
| 11 MCP / GitHub | GitHub MCP 伺服器 + PAT |
| 13 memory (cognee) | `cognee` 已設定模型提供者 |
| 15 browser-use | 已安裝 Playwright 瀏覽器 (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local 執行階段 + 已下載的 Qwen 模型 (在裝置上執行，不使用雲端) |
| `*-dotnet-*` 筆記本 | .NET Interactive 核心 (預設排除；請使用 `-IncludeDotnet`) |

## 回報結果
將結果整理成按課程分組的 PASS/FAIL 表格。將真正的迴歸問題
(程式碼/設定錯誤（需修正）) 與環境缺漏分開列出 (缺少 Search/Foundry Local/PAT),
並為每個真正失敗項目引用 `log_*.txt` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->