---
name: deploying-scalable-agents
license: MIT
---
# 使用 Microsoft Foundry 部署可擴展的代理程式

> [課程 16 – 部署可擴展的代理程式](../../../16-deploying-scalable-agents/README.md)的配套技能。
> 使用此技能協助學員將代理程式從原型移至可擴展、可觀察的
> 生產環境部署。所有建議均以課程內容及可執行的
> 筆記本為依據；不可虛構 Foundry API。

## 觸發條件

當學員希望進行以下事項時，啟用此技能：
- 將代理程式部署至 Microsoft Foundry 作為<strong>託管代理程式</strong>，並使其具備版本管理和可觀察性。
- 在<strong>用戶端託管、託管代理程式和代理程式工作流程</strong>部署模式之間作出選擇。
- 加入<strong>模型路由</strong>、<strong>回應快取</strong>或<strong>有界並行處理</strong>，以控制延遲和成本。
- 加入<strong>評估關卡</strong>，避免不合格的代理程式版本推出。
- 為高風險操作加入<strong>人機迴圈審批</strong>步驟。
- 使用 **OpenTelemetry** 追蹤為代理程式加入儀表化，以便在生產環境中進行觀察。
- 對已部署的代理程式進行<strong>冒煙測試</strong>，作為快速的部署後關卡。

## 核心思維模型

生產環境中的代理程式，大部分是模型<em>周邊</em>的營運骨架（約 80%），
而非模型本身。將每項建議對應至以下其中一項關注事項：

| 關注事項 | 原型 → 生產環境 |
|---------|------------------------|
| 託管 | 筆記本 → 具版本管理的託管服務 |
| 身分識別 | 你的 `az login` → 受控識別 + 範圍受限的 RBAC |
| 狀態 | 記憶體內 → 外置的對話串／記憶體儲存區 |
| 故障 | 堆疊追蹤 → 重試、後備方案、警示 |
| 成本 |「幾仙」→ 追蹤、路由、快取、預算管理 |
| 品質 | 憑觀察判斷 → 自動化評估關卡 |
| 信任 | 由你審批 → 原則 + 人機迴圈 |

## 部署模式（選擇一種，或組合使用）

1. <strong>用戶端託管</strong> — 推理迴圈在你的程序中執行。控制權最大；擴展和狀態由你負責。
2. **託管代理程式（Foundry Agent Service）** — Foundry 託管迴圈、儲存對話串、強制執行 RBAC／內容安全，並在入口網站中顯示代理程式。控制權較少，但營運範疇小得多。
3. <strong>代理程式工作流程</strong> — 將多個代理程式／工具組合成圖表，並包含分支、審批節點和持久檢查點。

## 生命週期（推出代理程式的迴圈）

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**離線評估是關卡，而非事後補做的工作** — 除非某個版本通過
門檻，否則不會推出。線上可觀察性會將實際故障回饋
至離線測試集。

## 擴展和成本調控手段（按優先次序排列）

1. <strong>選用合適大小的模型</strong> — 使用能通過評估關卡的最小模型。
2. <strong>按複雜程度路由</strong> — 簡單請求使用小型／快速模型，真正需要推理的請求則使用大型模型（自建分類器或 Foundry Model Router）。
3. <strong>快取</strong> — 無需呼叫模型即可處理近似重複的請求。
4. **無狀態設計 + 有界並行處理** — 將狀態外置；採用退避機制重試。

## 可重現的重要模式

引導學員參考筆記本中的以下內容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb)：

- <strong>請求處理常式</strong>：快取 → 按複雜程度路由 → 追蹤 span → 執行 → 快取。
- <strong>評估關卡</strong>：為離線測試集評分；回傳 `pass_rate >= threshold`，並且只在結果為 true 時部署。
- <strong>人工審批</strong>：對大額退款等操作使用 `@tool(approval_mode="always_require")`。
- <strong>追蹤</strong>：將每項請求包在 `tracer.start_as_current_span(...)` 中，並設定 `routed.model`、`customer.id` 等屬性。

## 對已部署的代理程式進行冒煙測試

部署後，確認端點確實會回應（部署狀態顯示綠色，仍可能
沒有回應）。使用 [AI 冒煙測試](https://github.com/marketplace/actions/ai-smoke-test)
動作，透過 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
搭配 [`tests/`](../../../tests/README.md) 中的目錄。執行程式會 POST 每個
提示至 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
並檢查回覆文字。對代理程式使用 **Foundry Agent Consumer**；若要測試多個代理程式，則在專案上使用。
為 Foundry 受眾要求權杖。

設置分層關卡：<strong>冒煙測試</strong>（可連線／有回應，每次部署都進行）→ **離線
評估<strong>（品質足以推出，升級前進行）→ </strong>線上評估**（在實際環境中的表現，
持續進行）。

## 企業級控制措施

- **RBAC**：為每個託管代理程式提供具最低權限的受控識別。
- **生產環境中的 MCP**：將每個 MCP 伺服器視為不受信任的邊界 — 固定版本、限制其身分識別的權限範圍、驗證輸出、限制速率，絕不暴露機密。

## 助理的防護措施

- 優先採用課程中一貫使用的標準 `FoundryChatClient(...)` + `provider.as_agent(...)` 模式。
- 不要承諾尚未驗證的即時 Azure 結果；建議使用冒煙測試工作流程來確認部署。
- 將評估與成本建議結合：評估設定品質下限，而路由／快取則讓成本維持在接近該下限的水平。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->