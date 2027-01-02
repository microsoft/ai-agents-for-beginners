---
name: deploying-scalable-agents
license: MIT
---
# 使用 Microsoft Foundry 部署可擴展代理

> 配合 [第 16 課：部署可擴展代理](../../../16-deploying-scalable-agents/README.md).
> 用來協助學員將代理從原型移至可擴展、可觀測的
> 正式環境部署。所有建議都必須以課程內容及
> 可執行的筆記本為依據；切勿捏造 Foundry API。

## 觸發條件

學員有以下需求時，啟用此技能：
- 將代理部署至 Microsoft Foundry，作為 <strong>託管代理</strong> 並為其建立版本及/可觀測性。
- 在以下部署模式之間 **用戶端託管、託管代理及代理工作流程** 作出選擇。
- 加入 <strong>模型路由</strong>, <strong>回應快取</strong>, 或 <strong>有界並行處理</strong> 以控制延遲和成本。
- 加入 <strong>評估閘門</strong> 以防不合格的代理版本推出。
- 加入 <strong>人在迴圈審批</strong> 步驟，以處理高風險操作。
- 使用 **OpenTelemetry** 追蹤代理，以便在正式環境中進行可觀測性監控。
- <strong>對已部署的代理進行</strong> 冒煙測試，作為快速的部署後閘門。

## 核心思維模型

正式環境中的代理，大部分是圍繞模型建立的 *營運骨架，* 而不是模型本身。將每項建議對應至以下其中一個關注範疇： (~80%),
將每項建議對應至以下其中一個關注範疇：

| 關注範疇 | 原型 → 正式環境 |
|---------|------------------------|
| 託管 | 筆記本 → 有版本控制的託管服務 |
| 身分識別 | 你的 `az login` → 受管理身分識別 + 範圍受限的 RBAC |
| 狀態 | 記憶體內 → 外置的對話串/記憶體儲存區 |
| 故障 | 堆疊追蹤 → 重試、備援方案、警示 |
| 成本 | 「幾仙」→ 追蹤、路由、快取、預算控制 |
| 質素 | 憑肉眼檢查 → 自動化評估閘門 |
| 信任 | 由你審批 → 政策 + 人在迴圈 |

## 部署模式 (選擇一種，或組合使用)

1. <strong>用戶端託管</strong> — 推理循環在你的程序中執行。控制力最高；擴展及管理/狀態由你負責。
2. **託管代理 (Foundry Agent Service)** — Foundry 託管循環、儲存對話串、強制執行 RBAC/及內容安全，並在入口網站中顯示代理。控制力較低，營運負擔亦少得多。
3. <strong>代理工作流程</strong> — 多個代理/工具組合成包含分支、審批節點及持久檢查點的圖形。

## 生命週期 (代理推出流程)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**離線評估是閘門，而非事後補做的步驟** — 除非版本通過
門檻，否則不會推出。線上可觀測性會將實際故障回饋
至離線測試集。

## 擴展與成本調控方式 (按優先次序排列)

1. <strong>選擇合適大小的模型</strong> — 使用能通過評估閘門的最小模型。
2. <strong>按複雜程度路由</strong> — 簡單請求使用小型/快速模型；需要真正推理時則使用大型模型 (自建分類器或 Foundry Model Router).
3. <strong>快取</strong> — 無需呼叫模型，即可處理高度相似的請求。
4. **無狀態設計 + 有界並行處理** — 將狀態外置；以退避方式重試。

## 值得重現的關鍵模式

在筆記本中向學員展示以下內容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- <strong>請求處理常式</strong>: 快取 → 按複雜程度路由 → 追蹤跨度 → 執行 → 快取。
- <strong>評估閘門</strong>: 為離線測試集評分；傳回 `pass_rate >= threshold` 只有結果為 true 時才部署。
- <strong>人工審批</strong>: `@tool(approval_mode="always_require")` 適用於大額退款等操作。
- <strong>追蹤</strong>: 將每個請求包在 `tracer.start_as_current_span(...)` 之中，並設定類似 `routed.model`, `customer.id`.

## 對已部署的代理進行冒煙測試

部署後，確認端點確實有回應 (即使部署顯示成功，端點仍可能
毫無回應)。使用 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
動作，透過 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
並在其中選取目錄。使用 [`tests/`](../../../tests/README.md)。執行工具會將每個
提示提交至 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
，並檢查回覆文字是否符合預期。對代理使用 **Foundry Agent Consumer** ；若要處理多個代理，則對專案使用
。為 Foundry 對象要求權杖。

分層設定閘門： <strong>冒煙測試</strong> (確認端點可連線並/有回應；每次部署都先執行) → **離線
評估，<strong> (確認品質達到推出標準後再提升版本) → </strong>線上評估** (用來了解
代理在真實環境中的表現，並持續進行).

## 企業控制項

- **RBAC**: 為每個託管代理指派具備最低權限的受管理身分識別。
- **正式環境中的 MCP**: 將每個 MCP 伺服器視為不受信任的邊界 — 固定版本、限制其身分識別的權限範圍、驗證輸出、限制速率，絕不暴露機密。

## 助理的防護措施

- 優先採用課程中一貫使用的標準 `FoundryChatClient(...)` + `provider.as_agent(...)` 模式。
- 不要承諾未經驗證的即時 Azure 結果；建議使用冒煙測試工作流程確認部署。
- 將評估與成本建議一併考慮：評估設定質素下限，而路由/及快取則讓成本維持在接近該下限的水平。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->