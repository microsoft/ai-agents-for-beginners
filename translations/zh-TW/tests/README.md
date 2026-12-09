# 代理程式冒煙測試

此資料夾包含 <strong>冒煙測試目錄</strong> 供您在課程中建置的代理程式使用。
冒煙測試是一種成本低、速度快的檢查，用來確認 **已部署的 Microsoft Foundry 託管式
代理程式** 是否可連線、有回應，並遵循最基本的提示詞
預期。這是第一道關卡，不能取代您在
第 10 課 [第 10 課](../10-ai-agents-production/README.md) 和
[第 16 課](../16-deploying-scalable-agents/README.md).

這些目錄會由 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action 透過 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流程使用。

## 如何執行

1. <strong>部署本課程的代理程式</strong> 至 Microsoft Foundry，作為託管式代理程式 (請參閱
   第 16 課的部署工作流程)。請記下 <strong>代理程式名稱</strong> 以及您的
   **Foundry 專案端點**.
2. 新增以下存放庫密碼 (設定 → 密碼與變數 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。聯合式
   身分識別僅會呼叫已部署的代理程式；請指派 **Foundry Agent Consumer**
   至代理程式範圍；若要測試多個代理程式，則指派至專案範圍。它不
   需要開發人員的 **Foundry User** 角色。請參閱 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 從 **Actions** 索引標籤執行 <strong>測試託管式代理程式</strong> 並選擇
   `tests_file` 課程所對應的項目，然後提供相符的 `agent_name` 以及
   `project_endpoint`.

## 目錄 → 課程 → 代理程式名稱

| 目錄 | 課程 | 部署代理程式的方式 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 代理程式簡介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 代理式 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可擴充的代理程式](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些課程有冒煙測試？

冒煙測試適用於以下課程：您會 <strong>部署代理程式</strong> 且其文字回覆可
與已知內容比對驗證。僅涵蓋概念、只能在本機執行
或產生非決定性創意輸出的課程，刻意不納入：

- **第 17 課 (建立本機 AI 代理程式)** 完全在您的工作站上執行，使用
  Foundry Local，且 <strong>不</strong> 會公開 Foundry Responses 端點，因此此
  動作不適用。請在本機執行筆記本來驗證。
- 設計模式與理論課程 (02, 03, 06, 07, 09, 12) 不會提供單一
  可供冒煙測試的已部署代理程式。

## 目錄結構描述 (快速參考)

每個目錄都是一份 JSON 文件，包含頂層 `tests` 陣列。每個項目都會 POST
一個提示詞，並驗證回覆：

| 欄位 | 意義 |
|-------|---------|
| `id` | 唯一的步驟識別碼，會顯示在記錄中。 |
| `description` | 人類可讀的用途說明。 |
| `prompt` | 傳送給代理程式的訊息。 |
| `assertions.status` | 預期的 HTTP 狀態碼 (（預設為 200）。). |
| `assertions.contains_any` | 若回覆包含以下任一子字串，即視為通過。 |
| `assertions.contains_all` | 若回覆包含所有子字串，即視為通過。 |
| `assertions.contains_none` | 若回覆不包含其中任何子字串，即視為通過。 |
| `save_response_id_as` | 儲存回覆 ID，供後續多輪步驟使用。 |
| `use_previous_response_id` | 將此回合串接至已儲存的回覆 ID 後傳送。 |

斷言會以不區分大小寫的子字串比對方式進行。請參閱
[動作說明文件](https://github.com/marketplace/actions/ai-smoke-test) 以了解
完整結構描述，包括 Foundry 管理的對話資源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->