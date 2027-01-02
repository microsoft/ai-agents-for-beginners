# 代理程式冒煙測試

## Notebook 執行器迴歸檢查

執行 `python -m unittest discover -s tests -p test_validate_notebooks.py` 並確保
PowerShell (`pwsh`) （已加入 PATH）。這些離線檢查會使用替代解譯器和
暫存 Notebook；不會執行 Notebook 儲存格、使用 Azure 認證，
也不需要課程相依項目。這些檢查會驗證執行作業必須明確指定
信任與選取，而 `-List` 絕不會啟動 Python。即時 Notebook 執行作業
則是另一回事，且必須先檢視執行器與所選 Notebook；請參閱
此 [驗證指南](../.agents/skills/testing-course-samples/SKILL.md).

## 託管代理程式冒煙測試

此資料夾存放 <strong>冒煙測試目錄</strong> 供你在課程中建置的代理程式使用。
冒煙測試是一項快速、低成本的檢查，用來確認 **已部署的 Microsoft Foundry 託管
代理程式** 可連線、有回應，且遵循最基本的提示要求
。這是第一道關卡，並不能取代你在
中學到的完整評估 [第 10 課](../10-ai-agents-production/README.md) 以及
[第 16 課](../16-deploying-scalable-agents/README.md).

這些目錄會由 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action 透過 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流程讀取。

## 如何執行

1. <strong>部署該課程的代理程式</strong> 至 Microsoft Foundry，設為託管代理程式 (請參閱
   第 16 課中的部署工作流程)。記下 <strong>代理程式名稱</strong> 以及你的
   **Foundry 專案端點**.
2. 新增下列存放庫機密 (設定 → 機密與變數 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。聯合式
   身分只會呼叫已部署的代理程式；請指派 **Foundry Agent Consumer**
   角色，範圍設為代理程式；若要測試多個代理程式，也可以設為專案範圍。它不
   需要開發人員的 **Foundry User** 角色。請參閱 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 在 **Actions** 索引標籤中，執行 **Smoke-test hosted agents** ，並為該課程選擇
   `tests_file` 適用的項目，接著提供相符的 `agent_name` 和
   `project_endpoint`.

## 目錄 → 課程 → 代理程式名稱

| 目錄 | 課程 | 部署代理程式的方式 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 代理程式簡介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 代理式 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可擴充的代理程式](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些課程有冒煙測試？

冒煙測試適用於下列課程：你會在這些課程中 <strong>部署代理程式</strong> 而且可以根據已知內容
驗證其文字回覆。概念性課程、僅在本機執行的課程，
或產生非確定性創意輸出的課程，則刻意不納入：

- **第 17 課 (建立本機 AI 代理程式)** 完全在你的工作站上執行，並使用
  Foundry Local；它不會 <strong>公開</strong> Foundry Responses 端點，因此此
  動作不適用。請在本機執行 Notebook 進行驗證。
- 設計模式與理論課程 (02, 03, 06, 07, 09, 12) 不會提供單一
  可供冒煙測試的已部署代理程式。

## 目錄結構描述 (快速參考)

每個目錄都是一份 JSON 文件，頂層包含一個 `tests` 陣列。每個項目都會 POST
一個提示，並對回覆進行斷言：

| 欄位 | 意義 |
|-------|---------|
| `id` | 記錄中顯示的唯一步驟識別碼。 |
| `description` | 以淺顯文字描述的用途。 |
| `prompt` | 傳送給代理程式的訊息。 |
| `assertions.status` | 預期的 HTTP 狀態碼 (（預設為 200）). |
| `assertions.contains_any` | 若回覆包含下列任一子字串，即通過。 |
| `assertions.contains_all` | 若回覆包含下列所有子字串，即通過。 |
| `assertions.contains_none` | 若回覆不包含下列任何子字串，即通過。 |
| `save_response_id_as` | 儲存回覆 ID，供稍後的多輪步驟使用。 |
| `use_previous_response_id` | 將此回合串接至已儲存的回覆 ID。 |

斷言會以不區分大小寫的方式檢查子字串。請參閱
[動作文件](https://github.com/marketplace/actions/ai-smoke-test) 以了解
完整結構描述，包括由 Foundry 管理的對話資源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->