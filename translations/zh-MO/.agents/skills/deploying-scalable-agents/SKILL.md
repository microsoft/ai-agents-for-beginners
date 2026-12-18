---
name: deploying-scalable-agents
license: MIT
---
# 使用 Microsoft Foundry 部署可擴展代理程式

> 配套技能，適用於 [第 16 課 – 部署可擴展代理程式](../../../16-deploying-scalable-agents/README.md).
> 協助學員將代理程式從原型轉為可擴展、具可觀測性的
> 生產環境部署。所有建議均須以課程內容及
> 可執行筆記本為依據；不可杜撰 Foundry API。

## 觸發條件

當學員希望進行以下操作時，啟用此技能：
- 將代理程式部署至 Microsoft Foundry，作為 <strong>託管代理程式</strong> 並使其具備版本管理及/可觀測性。
- 在以下部署模式之間作出選擇： **用戶端託管、託管代理程式及代理程式工作流程** 部署模式。
- 加入 <strong>模型路由</strong>, <strong>回應快取</strong>, 或 <strong>有界並行處理</strong> 以控制延遲及成本。
- 加入 <strong>評估閘門</strong> 以防止不良的代理程式版本上線。
- 加入 <strong>人工介入審批</strong> 步驟，以處理高風險操作。
- 使用以下技術為代理程式加入監測： **OpenTelemetry** 追蹤，以實現生產環境可觀測性。
- <strong>對部署的代理程式進行</strong> 冒煙測試，作為快速的部署後閘門。

## 核心心智模型

生產環境中的代理程式，大部分是其運作骨架， <em>圍繞著</em> 模型 (~80%),
而非模型本身。將每項建議對應至以下其中一項關注事項：

| 關注事項 | 原型 → 生產環境 |
|---------|------------------------|
| 託管方式 | 筆記本 → 具版本管理的託管服務 |
| 身分識別 | 你的 `az login` → 受管理身分識別 + 限定範圍的 RBAC |
| 狀態 | 記憶體內 → 外置的對話串/記憶體儲存區 |
| 故障 | 堆疊追蹤 → 重試、後備方案、警示 |
| 成本 | 「幾仙」 → 追蹤、路由、快取及預算管理 |
| 品質 | 憑觀感判斷 → 自動化評估閘門 |
| 信任 | 由你審批 → 政策 + 人工介入 |

## 部署模式 (選擇一種，或組合使用)

1. <strong>用戶端託管</strong> — 推理迴圈在你的程序中執行。控制力最高；擴展由你負責/狀態。
2. **託管代理程式 (Foundry Agent Service)** — 由 Foundry 託管迴圈、儲存對話串、執行 RBAC/內容安全機制，並在入口網站顯示代理程式。控制力較低，但運作層面少得多。
3. <strong>代理程式工作流程</strong> — 多個代理程式/和工具組合成具分支、審批節點及持久檢查點的圖形。

## 生命週期 (將代理程式推向上線的迴圈)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**離線評估是閘門，而非事後補做的工作** — 版本只有在
通過門檻後才會上線。線上可觀測性會將真實故障回饋
至離線測試集。

## 擴展及成本調控 (按優先次序排列)

1. <strong>為模型選擇合適規模</strong> — 使用能通過評估閘門的最小型模型。
2. <strong>按複雜程度路由</strong> — 簡單要求使用/快速的小型模型；需要真正推理時則使用大型模型 (自行實作分類器或使用 Foundry Model Router).
3. <strong>快取</strong> — 無須呼叫模型，即可回應近似重複的要求。
4. **無狀態設計 + 有界並行處理** — 將狀態外置；以遞增等待時間重試。

## 值得重現的關鍵模式

引導學員在筆記本中參考以下內容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- <strong>要求處理常式</strong>: 快取 → 按複雜程度路由 → 追蹤跨度 → 執行 → 快取。
- <strong>評估閘門</strong>: 為離線測試集評分；回傳 `pass_rate >= threshold` 並只在為 true 時部署。
- <strong>人工審批</strong>: `@tool(approval_mode="always_require")` 用於大額退款等操作。
- <strong>追蹤</strong>: 將每項要求包裝在 `tracer.start_as_current_span(...)` 並設定例如 `routed.model`, `customer.id`.

## 對已部署代理程式進行冒煙測試

部署後，確認端點確實有回應 (部署顯示成功，仍可能
毫無回應)。使用 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
動作，透過 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
並在 [`tests/`](../../../tests/README.md)中選取目錄。執行程式會對每個
提示詞發出 POST 要求至 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
並對回覆文字進行斷言。使用 **Foundry Agent Consumer** 用於代理程式，或
用於多個代理程式的專案。要求取得面向 Foundry 的權杖。

分層設置閘門： <strong>冒煙測試</strong> (可連線/且有回應；每次部署都要) → **離線
評估<strong> (達到足以推出的品質後，才進行升級) → </strong>線上評估** (了解
它在實際環境中的表現如何，並持續監察).

## 企業控制項

- **RBAC**: 為每個託管代理程式配置具最低權限的受管理身分識別。
- **生產環境中的 MCP**: 將每部 MCP 伺服器視為不受信任的邊界 — 固定版本、限定其身分識別範圍、驗證輸出、限制速率，絕不暴露機密。

## 助理的防護措施

- 優先採用標準的 `FoundryChatClient(...)` + `provider.as_agent(...)` 模式；此模式在整個課程中均有使用。
- 不要承諾未經驗證的即時 Azure 結果；建議使用冒煙測試工作流程來確認部署。
- 評估與成本建議須互相配合：評估設定品質下限，路由和/快取讓成本維持在接近該下限的水平。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->