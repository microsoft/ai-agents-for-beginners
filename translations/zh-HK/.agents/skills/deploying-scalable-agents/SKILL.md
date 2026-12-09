---
name: deploying-scalable-agents
license: MIT
description: 將可運作的智能體原型，發展成可擴展、可觀測的 Microsoft Foundry 生產部署。涵蓋部署模式（用戶端託管、託管智能體、智能體工作流程）、智能體生命週期、模型路由、回應快取、評估閘門、人手審批、使用
  OpenTelemetry 進行可觀測性監察、成本最佳化，以及使用 AI Smoke Test 動作對已部署的智能體進行煙霧測試。根據《AI Agents for
  Beginners》第 16 課。適用於：將智能體部署至生產環境、擴展智能體、Microsoft Foundry 託管智能體、Foundry Agent Service、模型路由、回應快取、評估閘門、發佈閘門、人手審批工作流程、智能體可觀測性、智能體追蹤、智能體成本最佳化、對託管智能體進行煙霧測試、生產環境客戶支援智能體。不適用於：建立你的第一個智能體（從第
  01 課開始）、在本機裝置上執行智能體（使用 local-ai-agents / 第 17 課）、與智能體無關的 Azure 基礎結構佈建、非 Foundry
  部署目標。
---
# 使用 Microsoft Foundry 部署可擴展代理

> [第 16 課－部署可擴展代理](../../../16-deploying-scalable-agents/README.md)的配套技能。
> 用來協助學員將代理從原型轉變為可擴展、可觀測的
> 生產部署。所有建議均以課程內容及可執行的筆記本為依據，
> 不要虛構 Foundry API。

## 觸發條件

當學員想要以下操作時，啟用此技能：
- 將代理部署至 Microsoft Foundry 作為 <strong>託管代理</strong>，並令其具備版本管理和可觀測性。
- 在 **用戶端託管、託管代理和代理工作流程** 部署模式之間作出選擇。
- 加入 <strong>模型路由</strong>、<strong>回應快取</strong> 或 <strong>有界並行處理</strong>，以控制延遲和成本。
- 加入 <strong>評估閘門</strong>，避免不良的代理版本上線。
- 為高風險操作加入 <strong>人為審批</strong> 步驟。
- 使用 **OpenTelemetry** 追蹤為代理加入儀器，以便在生產環境中進行可觀測性監控。
- 對已部署的代理進行 <strong>冒煙測試</strong>，作為快速的部署後閘門。

## 核心思維模型

生產環境中的代理，大部分都是模型 <em>周邊</em> 的操作骨架（約 80%），
而非模型本身。將每項建議對應至以下其中一項考量：

| 考量 | 原型 → 生產環境 |
|---------|------------------------|
| 託管 | 筆記本 → 具版本管理的託管服務 |
| 身分識別 | 你的 `az login` → 受控識別 + 範圍限定的 RBAC |
| 狀態 | 記憶體內 → 外部化的執行緒／記憶體儲存區 |
| 故障 | 堆疊追蹤 → 重試、備援、警示 |
| 成本 |「幾仙」→ 追蹤、路由、快取、預算管理 |
| 品質 | 憑感覺判斷 → 自動化評估閘門 |
| 信任 | 由你審批 → 政策 + 人為參與 |

## 部署模式（選擇一種，或組合使用）

1. <strong>用戶端託管</strong> — 推理迴圈在你的程序中執行。控制權最大；擴展和狀態由你負責。
2. **託管代理（Foundry Agent Service）** — Foundry 託管迴圈、儲存執行緒、強制執行 RBAC／內容安全，並在入口網站中顯示代理。控制權較少，營運層面也簡單得多。
3. <strong>代理工作流程</strong> — 將多個代理／工具組合成圖表，並加入分支、審批節點和持久檢查點。

## 生命週期（代理上線的循環）

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**離線評估是閘門，而非事後才考慮的事情** — 版本必須達到
門檻才可上線。線上可觀測性會將實際失敗案例回饋至
離線測試集。

## 擴展和成本控制手段（按優先次序排列）

1. <strong>選擇合適大小的模型</strong> — 使用能通過評估閘門的最小模型。
2. <strong>按複雜程度路由</strong> — 簡單請求使用小型／快速模型，真正需要推理的請求則使用大型模型（自行建立分類器或使用 Foundry Model Router）。
3. <strong>快取</strong> — 無需呼叫模型即可處理高度相似的請求。
4. **無狀態設計 + 有界並行處理** — 將狀態外部化；使用退避策略重試。

## 值得重現的關鍵模式

引導學員參考筆記本中的以下內容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb)：

- <strong>請求處理常式</strong>：快取 → 按複雜程度路由 → 追蹤跨度 → 執行 → 快取。
- <strong>評估閘門</strong>：為離線測試集評分；傳回 `pass_rate >= threshold`，只有結果為 true 時才部署。
- <strong>人為審批</strong>：對大額退款等操作使用 `@tool(approval_mode="always_require")`。
- <strong>追蹤</strong>：將每個請求包在 `tracer.start_as_current_span(...)` 中，並設定 `routed.model`、`customer.id` 等屬性。

## 對已部署的代理進行冒煙測試

部署後，確認端點確實會回應（部署顯示成功，仍可能
毫無回應）。使用 [AI 冒煙測試](https://github.com/marketplace/actions/ai-smoke-test)
動作，透過 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
並搭配 [`tests/`](../../../tests/README.md) 中的目錄。執行程式會將每個
提示 POST 至 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
並檢查回覆文字是否符合預期。對代理使用 **Foundry Agent Consumer**；若要使用多個代理，則在專案上使用。
為 Foundry 對象要求權杖。

分層設定閘門：<strong>冒煙測試</strong>（可連線／有回應，每次部署都執行）→ **離線
評估<strong>（品質足以部署，晉升前執行）→ </strong>線上評估**（持續監察
代理在實際環境中的表現）。

## 企業級控制

- **RBAC**：為每個託管代理提供具最小權限的受控識別。
- **生產環境中的 MCP**：將每個 MCP 伺服器視為不受信任的邊界 — 固定版本、限制其身分範圍、驗證輸出、限制速率，絕不暴露秘密資料。

## 助理的防護措施

- 優先採用課程中一致使用的標準 `FoundryChatClient(...)` + `provider.as_agent(...)` 模式。
- 不要承諾未經驗證的即時 Azure 結果；建議使用冒煙測試工作流程確認部署情況。
- 評估和成本建議要互相配合：評估設定品質底線，而路由／快取則將成本控制在接近該底線的水平。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->