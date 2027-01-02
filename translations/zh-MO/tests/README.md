# 代理程式冒煙測試

## 筆記本執行器回歸檢查

執行 `python -m unittest discover -s tests -p test_validate_notebooks.py` 使用
PowerShell (`pwsh`) 位於 PATH 中。這些離線檢查會使用替身直譯器及
暫存筆記本；不會執行筆記本儲存格、不會使用 Azure 認證，
亦不需要課程相依項目。這些檢查會驗證執行時必須明確指定
信任及選取項目，而 `-List` 絕不會啟動 Python。即時執行筆記本
則是另一回事，必須先檢視執行器及所選筆記本；請參閱
此 [驗證指南](../.agents/skills/testing-course-samples/SKILL.md).

## 託管代理程式冒煙測試

此資料夾存放 <strong>冒煙測試目錄</strong> 供你在課程中建置的代理程式使用。
冒煙測試是一項成本低、速度快的檢查，用來確認 **已部署的 Microsoft Foundry 託管
代理程式** 可連線、有回應，並符合最基本的提示要求
。這是第一道關卡，並不能取代你在
中學到的完整評估流程 [第 10 課](../10-ai-agents-production/README.md) 及
[第 16 課](../16-deploying-scalable-agents/README.md).

這些目錄會由 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action 使用，透過 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流程。

## 如何執行

1. <strong>部署該課程的代理程式</strong> 至 Microsoft Foundry，作為託管代理程式 (請參閱
   第 16 課的部署工作流程)）。請記下 <strong>代理程式名稱</strong> 及你的
   **Foundry 專案端點**.
2. 新增以下儲存庫密碼 (設定 → 密碼及變數 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。聯合身分識別
   只會呼叫已部署的代理程式；請在代理程式範圍內指派 **Foundry Agent Consumer**
   角色；若要測試多個代理程式，亦可在專案範圍內指派。它不
   需要開發人員的 **Foundry User** 角色。請參閱 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 在 **Actions** 分頁中，執行 **Smoke-test hosted agents** 並選擇該課程的
   `tests_file` ，然後提供相符的 `agent_name` 及
   `project_endpoint`.

## 目錄 → 課程 → 代理程式名稱

| 目錄 | 課程 | 代理程式部署方式 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 代理程式簡介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 代理式 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可擴展的代理程式](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些課程設有冒煙測試？

冒煙測試適用於以下課程：你會在其中 <strong>部署代理程式</strong> 而且可根據已知內容，對其文字回覆進行
斷言。純概念課程、只在本機執行的課程，
或會產生非決定性創作內容的課程，則刻意不包括在內：

- **第 17 課 (建立本機 AI 代理程式)** 完全在你的工作站上執行，使用
  Foundry Local，而且不會 <strong>公開</strong> Foundry Responses 端點，因此此
  動作並不適用。請在本機執行筆記本以進行驗證。
- 設計模式及理論課程 (02, 03, 06, 07, 09, 12) 不會提供單一
  可部署的代理程式供冒煙測試。

## 目錄結構描述 (快速參考)

每個目錄都是一份 JSON 文件，頂層包含一個 `tests` 陣列。每個項目都會 POST
一個提示，並驗證回覆：

| 欄位 | 含義 |
|-------|---------|
| `id` | 唯一的步驟識別碼，會顯示在記錄中。 |
| `description` | 以人類可讀方式說明用途。 |
| `prompt` | 傳送給代理程式的訊息。 |
| `assertions.status` | 預期的 HTTP 狀態碼 (預設值為 200). |
| `assertions.contains_any` | 若回覆包含其中任何一個子字串，即通過。 |
| `assertions.contains_all` | 若回覆包含所有子字串，即通過。 |
| `assertions.contains_none` | 若回覆不包含任何一個子字串，即通過。 |
| `save_response_id_as` | 儲存回覆 ID，以供後續多輪步驟使用。 |
| `use_previous_response_id` | 將此輪對話接續至已儲存的回覆 ID。 |

斷言會以不區分大小寫的子字串檢查方式進行。請參閱
[動作說明文件](https://github.com/marketplace/actions/ai-smoke-test) 以了解
完整的結構描述，包括由 Foundry 管理的對話資源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->