# 代理冒煙測試

此資料夾存放 <strong>冒煙測試目錄</strong> 供課程中建立的代理使用。
一項成本低、速度快的檢查，用以確認 **已部署的 Microsoft Foundry 託管
代理** 可連線、有回應，並遵循最基本的提示
預期。這是第一道關卡，並非取代完整的評估流程
，相關內容你會在 [第 10 課](../10-ai-agents-production/README.md) 及
[第 16 課](../16-deploying-scalable-agents/README.md).

這些目錄會由 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action 透過 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流程使用。

## 如何執行

1. <strong>部署該課程的代理</strong> 至 Microsoft Foundry，作為託管代理 (請參閱
   第 16 課的部署工作流程)。請記下 <strong>代理名稱</strong> 及你的
   **Foundry 專案端點**.
2. 將這些存放庫密鑰新增至 (設定 → 密碼和變數 → 動作):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。聯合
   身分只會呼叫已部署的代理；請指派 **Foundry Agent Consumer**
   在代理範圍，若測試多個代理，亦可在專案範圍指派。它不
   需要開發人員的 **Foundry User** 角色。請參閱 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 從 **Actions** 分頁執行 **Smoke-test hosted agents** 並選擇
   `tests_file` 供該課程使用的，然後提供相符的 `agent_name` 和
   `project_endpoint`.

## 目錄 → 課程 → 代理名稱

| 目錄 | 課程 | 部署代理為 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 代理簡介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 代理式 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可擴展代理](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些課程有冒煙測試？

冒煙測試適用於以下課程：你會 <strong>部署代理</strong> 而其文字回覆可以
根據已知內容進行斷言。純概念、僅在本機執行，
或產生非確定性創意輸出的課程則刻意排除：

- **第 17 課 (建立本機 AI 代理)** 完全在你的工作站上執行，使用
  Foundry Local，且不會 <strong>提供</strong> Foundry Responses 端點，因此此
  動作不適用。請在本機執行筆記本來驗證。
- 設計模式和理論課程 (02, 03, 06, 07, 09, 12) 不會提供單一
  可部署以進行冒煙測試的代理。

## 目錄結構描述 (快速參考)

每個目錄都是一份頂層包含 `tests` 陣列的 JSON 文件。每個項目會 POST
一個提示並對回覆進行斷言：

| 欄位 | 含義 |
|-------|---------|
| `id` | 在日誌中顯示的唯一步驟識別碼。 |
| `description` | 易於理解的用途說明。 |
| `prompt` | 傳送給代理的訊息。 |
| `assertions.status` | 預期 HTTP 狀態碼 (預設值為 200). |
| `assertions.contains_any` | 若回覆包含以下任一子字串，即通過。 |
| `assertions.contains_all` | 若回覆包含所有子字串，即通過。 |
| `assertions.contains_none` | 若回覆不包含以下任何子字串，即通過。 |
| `save_response_id_as` | 儲存回覆 ID，以供稍後的多輪步驟使用。 |
| `use_previous_response_id` | 傳送此輪內容，並串接至已儲存的回覆 ID。 |

斷言採用不區分大小寫的子字串檢查。請參閱
[動作文件](https://github.com/marketplace/actions/ai-smoke-test) 以了解
完整結構描述，包括由 Foundry 管理的對話資源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->