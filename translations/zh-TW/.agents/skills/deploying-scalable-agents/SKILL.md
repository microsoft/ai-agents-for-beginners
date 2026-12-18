---
name: deploying-scalable-agents
license: MIT
---
# 使用 Microsoft Foundry 部署可擴展的代理程式

> 搭配使用的技能，適用於 [第 16 課－部署可擴展的代理程式](../../../16-deploying-scalable-agents/README.md).
> 協助學習者將代理程式從原型移轉為可擴展、可觀測的
> 正式環境部署。所有建議都必須以課程內容和
> 可執行的 Notebook 為依據；不得捏造 Foundry API。

## 觸發條件

當學習者想要進行以下操作時，啟用此技能：
- 將代理程式部署至 Microsoft Foundry，並以 <strong>託管式代理程式</strong> 的形式進行版本管理，且具備/可觀測性。
- 選擇 **用戶端託管、託管式代理程式和代理程式工作流程** 部署模式。
- 新增 <strong>模型路由</strong>, <strong>回應快取</strong>, 或 <strong>有界並行處理</strong> 來控制延遲和成本。
- 新增 <strong>評估閘門</strong> 以避免不良的代理程式版本上線。
- 新增 <strong>人在迴圈中的核准</strong> 步驟，以處理高風險動作。
- 使用 **OpenTelemetry** 追蹤為代理程式加上儀器，以利正式環境的可觀測性。
- <strong>對</strong> 已部署的代理程式進行冒煙測試，作為快速的部署後閘門。

## 核心心智模型

正式環境中的代理程式，大部分是圍繞著 <em>模型</em> 建立的營運骨架， (~80%),
而非模型本身。請將每項建議對應至以下其中一項考量：

| 考量事項 | 原型 → 正式環境 |
|---------|------------------------|
| 託管方式 | Notebook → 具版本管理的託管服務 |
| 身分識別 | 您的 `az login` → 受控識別 + 範圍受限的 RBAC |
| 狀態 | 記憶體內 → 外部化的對話串/記憶體存放區 |
| 失敗處理 | 追蹤記錄 → 重試、備援、警示 |
| 成本 | 「幾美分」→ 追蹤、路由、快取、預算控管 |
| 品質 | 憑直覺判斷 → 自動化評估閘門 |
| 信任 | 由您核准 → 原則 + 人在迴圈中 |

## 部署模式 (選擇一種或組合使用)

1. <strong>用戶端託管</strong> — 推理迴圈在您的程序中執行。控制力最大；您負責擴展/狀態。
2. **託管式代理程式 (Foundry Agent Service)** — Foundry 託管迴圈、儲存對話串、強制執行 RBAC 和/內容安全，並在入口網站中顯示代理程式。控制力較低，營運工作也少得多。
3. <strong>代理程式工作流程</strong> — 多個代理程式/工具組合成含有分支、核准節點和持久檢查點的圖形。

## 生命週期 (讓代理程式正式上線的迴圈)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**離線評估是閘門，而非事後才考慮的事項** — 版本必須通過
門檻才能上線。線上可觀測性會將實際失敗回饋
至離線測試集。

## 擴展與成本控制手段 (依優先順序排列)

1. <strong>選擇合適大小的模型</strong> — 使用能通過評估閘門的最小模型。
2. <strong>依複雜度進行路由</strong> — 簡單請求使用/小型快速模型，真正需要推理時則使用大型模型 (自建分類器或 Foundry Model Router).
3. <strong>快取</strong> — 不呼叫模型即可回應近似重複的請求。
4. **無狀態設計 + 有界並行處理** — 將狀態外部化；使用退避機制重試。

## 值得重現的關鍵模式

在 Notebook 中引導學習者參考以下內容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- <strong>請求處理常式</strong>: 快取 → 依複雜度進行路由 → 追蹤跨度 → 執行 → 快取。
- <strong>評估閘門</strong>: 為離線測試集評分；回傳 `pass_rate >= threshold` ，並且只在結果為 true 時部署。
- <strong>人工核准</strong>: `@tool(approval_mode="always_require")` 適用於大額退款等動作。
- <strong>追蹤</strong>: 為每個請求加上包裝 `tracer.start_as_current_span(...)` 並設定像是以下的屬性 `routed.model`, `customer.id`.

## 對已部署的代理程式進行冒煙測試

部署後，確認端點確實有回應 (部署成功也可能仍然
沒有回應)。請使用 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
動作，透過 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
並在 [`tests/`](../../../tests/README.md)中使用目錄。測試執行器會將每個
提示詞 POST 至 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
，並對回覆文字進行斷言。請在代理程式上使用 **Foundry Agent Consumer** ，或在專案上使用
，以測試多個代理程式。請為 Foundry audience 要求權杖。

依序設置閘門： <strong>冒煙測試</strong> (可連線、/可回應，每次部署) → **離線
評估<strong> (是否達到上線標準，並在升級前確認) → </strong>線上評估** (了解
在實際環境中的表現如何，並持續).

## 企業控制項

- **RBAC**: 為每個託管式代理程式提供具最低權限的受控識別。
- **正式環境中的 MCP**: 將每個 MCP 伺服器視為不受信任的邊界 — 固定版本、限制其身分識別的範圍、驗證輸出、限制速率，並且絕不暴露秘密。

## 助理的防護措施

- 優先採用標準的 `FoundryChatClient(...)` + `provider.as_agent(...)` 課程中廣泛使用的模式。
- 不要承諾尚未驗證的即時 Azure 結果；建議使用冒煙測試工作流程來確認部署。
- 將評估與成本建議連結在一起：評估設定品質下限，路由/和快取則讓成本維持在接近該下限的水準。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->