# 代理程式冒煙測試

此資料夾存放 <strong>冒煙測試目錄</strong> 供你在課程中建置的代理程式使用。
冒煙測試是一項成本低、速度快的檢查，用以確認 **已部署的 Microsoft Foundry 託管
代理程式** 可連線、會回應，並遵從其最基本的提示
要求。這是第一道關卡，並非取代你在
學到的完整評估 [第 10 課](../10-ai-agents-production/README.md) 以及
[第 16 課](../16-deploying-scalable-agents/README.md).

這些目錄由 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action 透過 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流程。

## 如何執行

1. <strong>部署該課程的代理程式</strong> 至 Microsoft Foundry，作為託管代理程式 (請參閱
   第 16 課的部署工作流程)。請記下 <strong>代理程式名稱</strong> 以及你的
   **Foundry 專案端點**.
2. 新增以下儲存庫密碼 (設定 → 密碼與變數 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。聯合
   身分只會呼叫已部署的代理程式；請指派 **Foundry Agent Consumer**
   角色（在代理程式範圍），或在測試多個代理程式時指派至專案範圍。它不
   需要開發人員的 **Foundry User** 角色。請參閱 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 在 **Actions** 分頁中，執行 **Smoke-test hosted agents** 並選擇
   `tests_file` 該課程的 `agent_name` 以及
   `project_endpoint`.

## 目錄 → 課程 → 代理程式名稱

| 目錄 | 課程 | 將代理程式部署為 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 代理程式簡介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 代理式 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可擴充的代理程式](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些課程有冒煙測試？

冒煙測試適用於以下課程：你會 <strong>部署代理程式</strong> 其文字回覆可
根據已知內容進行斷言。概念性課程、只在本機執行的課程，
或產生非確定性創意輸出的課程，則刻意不納入：

- **第 17 課 (建立本機 AI 代理程式)** 完全在你的工作站上執行，使用
  Foundry Local，而且不會 <strong>不</strong> 公開 Foundry Responses 端點，因此此
  動作不適用。請在本機執行 Notebook 進行驗證。
- 設計模式與理論課程 (02, 03, 06, 07, 09, 12) 不會提供單一
  可部署以進行冒煙測試的代理程式。

## 目錄結構描述 (快速參考)

每個目錄都是 JSON 文件，頂層包含一個 `tests` 陣列。每個項目都會 POST
一個提示，並對回覆進行斷言：

| 欄位 | 意義 |
|-------|---------|
| `id` | 在記錄中列印的唯一步驟識別碼。 |
| `description` | 易讀的用途說明。 |
| `prompt` | 傳送給代理程式的訊息。 |
| `assertions.status` | 預期的 HTTP 狀態 (預設為 200). |
| `assertions.contains_any` | 若回覆包含以下任一子字串，即為通過。 |
| `assertions.contains_all` | 若回覆包含以下所有子字串，即為通過。 |
| `assertions.contains_none` | 若回覆不包含以下任何子字串，即為通過。 |
| `save_response_id_as` | 儲存回覆 ID，供之後的多輪步驟使用。 |
| `use_previous_response_id` | 傳送此輪對話，並串接至已儲存的回覆 ID。 |

斷言會以不區分大小寫的子字串檢查方式進行。請參閱
[動作文件](https://github.com/marketplace/actions/ai-smoke-test) 以了解
完整結構描述，包括由 Foundry 管理的對話資源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->