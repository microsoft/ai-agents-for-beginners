---
name: deploying-scalable-agents
license: MIT
description: '將可運作的代理程式原型部署至 Microsoft Foundry，打造可擴展、可觀測的正式環境部署。涵蓋部署模式（用戶端託管、託管代理程式、代理程式工作流程）、代理程式生命週期、模型路由、回應快取、評估閘門、人在迴路核准、使用
  OpenTelemetry 進行可觀測性監控、成本最佳化，以及使用 AI Smoke Test 動作對已部署的代理程式進行冒煙測試。內容改編自《AI Agents
  for Beginners》第 16 課。USE FOR: 將代理程式部署至正式環境、擴展代理程式、Microsoft Foundry 託管代理程式、Foundry
  Agent Service、模型路由、回應快取、評估閘門、版本發布閘門、人工核准工作流程、代理程式可觀測性、代理程式追蹤、代理程式成本最佳化、對託管代理程式進行冒煙測試、正式環境客戶支援代理程式。DO
  NOT USE FOR: 建置你的第一個代理程式（從第 01 課開始）、在本機裝置上執行代理程式（使用 local-ai-agents / 第 17 課）、與代理程式無關的
  Azure 基礎結構佈建、非 Foundry 部署目標。'
---
# 在 Microsoft Foundry 部署可擴展代理程式

> 以下內容的配套技能 [第 16 課：部署可擴展代理程式](../../../16-deploying-scalable-agents/README.md).
> 使用此技能協助學習者將代理程式從原型移至可擴展、可觀測的
> 正式環境部署。每項建議都要以課程內容和
> 可執行的筆記本為依據；不可捏造 Foundry API。

## 觸發條件

當學習者想要進行以下事項時，啟用此技能：
- 將代理程式部署至 Microsoft Foundry，作為 <strong>託管代理程式</strong> 並使其具備版本管理及/可觀測性。
- 在以下項目間做選擇： **用戶端託管、託管代理程式和代理程式工作流程** 部署模式。
- 加入 <strong>模型路由</strong>, <strong>回應快取</strong>, 或 <strong>並行數上限</strong> 以控制延遲和成本。
- 加入 <strong>評估閘門</strong> 防止不良的代理程式版本上線。
- 加入 <strong>人機互動核准</strong> 步驟，以處理高風險動作。
- 使用 **OpenTelemetry** 追蹤為代理程式加上儀器，以便在正式環境中進行可觀測性。
- <strong>對</strong> 已部署的代理程式執行冒煙測試，作為快速的部署後閘門。

## 核心心智模型

正式環境中的代理程式，大部分是圍繞 <em>模型的</em> 作業骨架 (~80%),
而非模型本身。將每項建議對應至以下其中一項考量：

| 考量 | 原型 → 正式環境 |
|---------|------------------------|
| 託管 | 筆記本 → 有版本管理的託管服務 |
| 身分識別 | 您的 `az login` → 受控識別 + 範圍限定的 RBAC |
| 狀態 | 記憶體內 → 外部化的對話執行緒/記憶體存放區 |
| 故障 | 堆疊追蹤 → 重試、備援、警示 |
| 成本 | 「幾分錢」→ 追蹤、路由、快取、預算控管 |
| 品質 | 目測檢查 → 自動化評估閘門 |
| 信任 | 您核准 → 原則 + 人機互動 |

## 部署模式 (擇一或組合)

1. <strong>用戶端託管</strong> — 推理迴圈在您的程序中執行。控制力最大；擴展由您負責/狀態。
2. **託管代理程式 (Foundry Agent Service)** — Foundry 託管迴圈、儲存執行緒、強制執行 RBAC/內容安全性，並在入口網站中顯示代理程式。控制力較低，但營運負擔少得多。
3. <strong>代理程式工作流程</strong> — 多個代理程式/工具組合成含有分支、核准節點和持久檢查點的圖。

## 生命週期 (部署代理程式的迴圈)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**離線評估是閘門，不是事後才想到的事** — 版本不會部署
除非通過門檻。線上可觀測性會將實際失敗回饋
至離線測試集。

## 擴展與成本控制手段 (按優先順序排列)

1. <strong>調整模型規模</strong> — 使用能通過評估閘門的最小模型。
2. <strong>依複雜度路由</strong> — 小型/快速模型處理簡單請求，大型模型處理真正需要推理的情況 (自行建置分類器或 Foundry Model Router).
3. <strong>快取</strong> — 不呼叫模型即可處理近似重複的請求。
4. **無狀態設計 + 並行數上限** — 將狀態外部化；以退避方式重試。

## 可重現的關鍵模式

從筆記本引導學習者參考以下內容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- <strong>請求處理常式</strong>: 快取 → 依複雜度路由 → 追蹤跨度 → 執行 → 快取。
- <strong>評估閘門</strong>: 為離線測試集評分；回傳 `pass_rate >= threshold` ，且僅在結果為 true 時部署。
- <strong>人工核准</strong>: `@tool(approval_mode="always_require")` 適用於大額退款等動作。
- <strong>追蹤</strong>: 將每個請求包裝在 `tracer.start_as_current_span(...)` 中，並設定如 等屬性 `routed.model`, `customer.id`.

## 已部署代理程式的冒煙測試

部署後，確認端點確實會回應 (綠色的部署仍可能
毫無回應)。使用 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
動作 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
並在 [`tests/`](../../../tests/README.md)中使用目錄。執行器會對每個
提示發出 POST 至 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
並驗證回覆文字。對代理程式使用 **Foundry Agent Consumer** ，或在
專案上設定以處理多個代理程式。要求取得適用於 Foundry 對象的權杖。

將閘門分層： <strong>冒煙測試</strong> (可連線/並有回應；每次部署) → **離線
評估<strong> (在升級前確認品質足以部署) → </strong>線上評估** (了解
它在實際環境中的表現如何，並持續評估).

## 企業控制項

- **RBAC**: 為每個託管代理程式提供具最低權限的受控識別。
- **正式環境中的 MCP**: 將每個 MCP 伺服器視為不受信任的邊界 — 固定版本、限制其身分識別範圍、驗證輸出、限制速率，絕不暴露秘密。

## 助理的防護措施

- 優先採用標準的 `FoundryChatClient(...)` + `provider.as_agent(...)` 本課程各處使用的模式。
- 不要承諾尚未驗證的即時 Azure 結果；建議使用冒煙測試工作流程來確認部署。
- 將評估與成本建議連結在一起：評估設定品質下限，路由/和快取讓成本維持在該下限附近。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->