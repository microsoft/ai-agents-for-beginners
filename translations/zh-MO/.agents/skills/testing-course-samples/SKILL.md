---
name: testing-course-samples
---
# 測試課程範例

確認課程筆記本和程式碼範例可在有效的
Microsoft Foundry / Azure OpenAI 設定。此儲存庫隨附一個 runner，位於
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) 可
以無介面模式執行每個 Python 筆記本，並列印 PASS/FAIL 矩陣。

## 適用情況
- 「驗證所有筆記本 / 範例是否符合我的 Azure 訂用帳戶設定。」
- 「升級套件或變更模型後，對課程進行冒煙測試。」
- 「哪些課程仍可通過 / 線上測試？」

請 <strong>不要</strong> 將此用於 AI Smoke Test GitHub Action (用以驗證 <em>已部署的</em>
託管代理程式 — 請參閱 [`tests/README.md`](../../../tests/README.md))。此技能
會在本機執行筆記本。

## 先決條件 (請先檢查)
開始執行 Python 或安裝相依項目前，請檢視 runner 及
計劃執行的每個筆記本的內容。使用 `-List` 以預覽所選項目
而不啟動 Python。請勿執行未經審閱的 PR 分支或遭竄改的複本
（尤其是在含有憑證的環境中）。

1. **Python 3.12+** 搭配課程相依套件： `python -m pip install -r requirements.txt`
   以及執行器： `python -m pip install nbconvert ipykernel`.
2. **`.env` 在儲存庫根目錄** (從 [`.env.example`](../../../../../.env.example)) 至少包含：
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry 專案端點
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 一個未被棄用的部署 (例如 `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) 及 `AZURE_OPENAI_DEPLOYMENT`
     適用於直接呼叫 Azure OpenAI 的課程 (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** 已完成 — 範例使用 `AzureCliCredential` (Entra ID、免金鑰方式).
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
若沒有 `-TrustSelectedNotebooks` 和選取項目
(`-Filter`, `-Only`，或 `-All`). `-All` 不可與選取篩選器一併使用。
篩選器只是方便選取的工具，並非安全邊界；寬泛的萬用字元可能會
包含新加入的筆記本。請檢視所選內容，而不只是檔案名稱。

信任確認 <strong>並非沙箱</strong>, 簽章檢查，也不保證
筆記本安全。筆記本程式碼會以你的使用者權限執行，並可存取
可讀取的檔案 (包括 `.env`)、繼承的環境變數、網絡
資源及可用的 Azure 認證。受版本控制的筆記本或乾淨的 Git 樹狀目錄
並不能證明其可信。遭惡意修改的 runner 可以移除自身的防護機制。
如需檢查或執行真正不可信的程式碼，請使用可信的 runner，並另行強制執行隔離措施，且不得提供認證或
敏感掛載。

指令碼會將已執行的副本、每個筆記本的記錄檔，以及 `results.json` 寫入
`$env:TEMP\aiab-nbval` ，並以失敗數量作為結束碼。

暫時性失敗 (共用訂用帳戶的 HTTP 429 速率限制、偶發的
`AzureCliCredential` 權杖異常或逾時) 會自動重試
(`-Retries`，預設重試 2 次，並採用 `-RetryDelaySeconds` 退避間隔，預設為 20)。如果
模型部署經常遭遇 429，請檢查訂用帳戶的 GlobalStandard
TPM 配額 (`az cognitiveservices usage list -l <region>`) — 提高單一
部署的容量，在 <em>訂用帳戶</em> 配額耗盡時並無幫助。

## 解讀結果
- `PASS` — 筆記本已完整執行，沒有儲存格錯誤。
- `FAIL` — 第一個 `*Error` / `*Exception` 行會顯示；請開啟相符的
  `log_*.txt` 以查看輸出目錄中的完整 traceback。
- 單一筆記本的失敗會受限於 `-Timeout` (每個儲存格)，因此卡住的
  human-in-the-loop 儲存格會顯示為 `StdinNotImplementedError` ，而不會導致整體卡住。

## 需要額外資源的課程 (沒有這些資源時預期會失敗)
| 課程 | 額外要求 |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`，金鑰) — 設有記憶體內備援路徑 |
| 11 MCP / GitHub | GitHub MCP server + PAT |
| 13 記憶 (cognee) | `cognee` 已設定模型提供者 |
| 15 browser-use | 已安裝 Playwright 瀏覽器 (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local 執行階段 + 已下載的 Qwen 模型 (在裝置上執行，不使用雲端) |
| `*-dotnet-*` 筆記本 | .NET Interactive 核心 (預設排除；請使用 `-IncludeDotnet`) |

## 回報結果
按課程分組，整理成 PASS/FAIL 表格。將真正的回歸問題
(程式碼/設定錯誤（需修正）) 與環境缺項 (缺少 Search/Foundry Local/PAT),
並引用每項實際失敗的 `log_*.txt` 以供查核。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->