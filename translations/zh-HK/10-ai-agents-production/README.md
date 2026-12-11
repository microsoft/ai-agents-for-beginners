# 正式環境中的 AI Agent：可觀測性與評估

[![正式環境中的 AI Agent](../../../translated_images/zh-HK/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

隨着 AI Agent 從實驗原型邁向實際應用，了解其行為、監察其效能，以及有系統地評估其輸出的能力，變得愈來愈重要。

## 學習目標

完成本課後，你將懂得/了解：
- Agent 可觀測性與評估的核心概念
- 提升 Agent 效能、控制成本及提高成效的技巧
- 如何有系統地評估 AI Agent，以及評估哪些方面
- 如何控制將 AI Agent 部署至正式環境時的成本
- 如何為使用 Microsoft Agent Framework 建立的 Agent 加入監測

本課旨在讓你掌握所需知識，將「黑盒」Agent 轉變為透明、易管理且可靠的系統。

_**注意:** 部署安全可信的 AI Agent 十分重要。另請參閱 [建立可信賴的 AI Agent](../06-building-trustworthy-agents/README.md) 一課._

## 追蹤與跨度

可觀測性工具，例如 [Langfuse](https://langfuse.com/) 或 [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) 通常會以追蹤和跨度表示 Agent 執行過程。

- <strong>追蹤</strong> 代表一項由始至終的完整 Agent 工作 (例如處理使用者查詢).
- <strong>跨度</strong> 是追蹤中的個別步驟 (例如呼叫語言模型或擷取資料).

![Langfuse 中的追蹤樹](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

缺乏可觀測性時，AI Agent 就像一個「黑盒」——其內部狀態和推理過程不透明，令診斷問題或提升效能變得困難。有了可觀測性，Agent 就會變成「玻璃盒」，提供建立信任及確保 Agent 按預期運作所需的透明度。 

## 為何可觀測性對正式環境至關重要

將 AI Agent 轉移至正式環境，會帶來一系列新的挑戰和要求。可觀測性不再是「可有可無」，而是一項關鍵能力：

*   <strong>偵錯及根本原因分析</strong>: 當 Agent 失敗或產生意料之外的輸出時，可觀測性工具會提供所需的追蹤資料，讓你找出錯誤來源。對於可能涉及多次 LLM 呼叫、工具互動及條件邏輯的複雜 Agent，這尤其重要。
*   <strong>延遲及成本管理</strong>: AI Agent 通常依賴按 Token 或每次呼叫收費的 LLM 及其他外部 API。可觀測性讓你精確追蹤這些呼叫，協助找出過慢或成本過高的操作。這讓團隊可以最佳化提示、選擇效率更高的模型，或重新設計工作流程，以管理營運成本並確保良好的使用者體驗。
*   **信任、安全及合規**: 在許多應用程式中，確保 Agent 的行為安全且合乎道德十分重要。可觀測性會提供 Agent 行動和決策的審核記錄。這些記錄可用於偵測及緩解提示注入、生成有害內容，或不當處理個人身份識別資料等問題 (PII)。例如，你可以檢視追蹤資料，了解 Agent 為何提供某個回覆或使用特定工具。
*   <strong>持續改進循環</strong>: 可觀測性資料是迭代開發流程的基礎。透過監察 Agent 在實際環境中的表現，團隊可以找出需要改進的地方、收集用於微調模型的資料，並驗證變更的影響。這會形成一個回饋循環，讓線上評估所得的正式環境洞見指引離線實驗和改進，逐步提升 Agent 效能。

## 需要追蹤的關鍵指標

若要監察和了解 Agent 的行為，應追蹤一系列指標和訊號。具體指標可能因 Agent 的用途而異，但有些指標普遍都十分重要。

以下是可觀測性工具監察的一些常見指標：

**延遲:** Agent 回應有多快？長時間等候會對使用者體驗造成負面影響。你應透過追蹤 Agent 執行過程，量度整項工作及個別步驟的延遲。例如，如果 Agent 的所有模型呼叫共需 20 秒，可以改用較快的模型，或平行執行模型呼叫以加快速度。

**成本:** 每次 Agent 執行的費用是多少？AI Agent 依賴按 Token 收費的 LLM 呼叫或外部 API。頻繁使用工具或多次傳送提示，可能會令成本迅速增加。例如，如果 Agent 為了略微提升質素而呼叫 LLM 五次，你就必須評估這項成本是否合理，或能否減少呼叫次數或改用較便宜的模型。即時監察亦有助找出意外的成本激增情況 (例如，程式錯誤導致 API 不斷循環呼叫).

**請求錯誤:** Agent 有多少請求失敗？這包括 API 錯誤或工具呼叫失敗。為了令 Agent 在正式環境中更能抵禦這些問題，你可以設定後備方案或重試機制。例如，如果 LLM 供應商 A 無法使用，就切換至 LLM 供應商 B 作為後備。

**使用者意見:** 收集使用者的直接評價可提供寶貴見解。這可以包括明確評分 (👍讚好/👎倒讚、⭐1 至 5 星) 或文字意見。持續出現負面意見時應引起注意，因為這表示 Agent 未有按預期運作。 

**隱性使用者意見:** 即使沒有明確評分，使用者行為亦可提供間接意見。這包括立即改寫問題、重複查詢，或按下重試按鈕。例如，如果你發現使用者反覆提出相同問題，這表示 Agent 未有按預期運作。

**準確度:** Agent 產生正確或理想輸出的頻率有多高？準確度的定義各有不同 (例如，解決問題的正確性、資訊擷取準確度、使用者滿意度)。第一步是界定 Agent 的成功標準。你可以透過自動檢查、評估分數或工作完成標籤追蹤準確度。例如，將追蹤標記為「成功」或「失敗」。 

**自動評估指標:** 你亦可以設定自動評估。例如，你可以使用 LLM 為 Agent 的輸出評分，例如判斷內容是否有用、準確等。亦有多個開源程式庫可協助你評估 Agent 的不同方面。例如， [RAGAS](https://docs.ragas.io/) 適用於 RAG Agent，或使用 [LLM Guard](https://github.com/protectai/llm-guard) 偵測有害語言或提示注入。 

在實際應用中，結合使用這些指標，最能全面掌握 AI Agent 的狀況。在本章的 [範例 Notebook](./code_samples/10-expense_claim-demo.ipynb)中，我們會透過實例展示這些指標的效果；但首先，我們會了解一般評估工作流程的樣貌。

## 為 Agent 加入監測

要收集追蹤資料，你需要為程式碼加入監測。目標是讓 Agent 程式碼輸出追蹤和指標，以供可觀測性平台擷取、處理和視覺化。

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) 已成為 LLM 可觀測性的業界標準。它提供一組 API、SDK 和工具，用於產生、收集及匯出遙測資料。 

有許多監測程式庫會包裝現有的 Agent 架構，讓你輕鬆將 OpenTelemetry 跨度匯出至可觀測性工具。Microsoft Agent Framework 原生整合 OpenTelemetry。以下是為 MAF Agent 加入監測的範例：

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

本章的 [範例 Notebook](./code_samples/10-expense_claim-demo.ipynb) 會示範如何為 MAF Agent 加入監測。

**手動建立跨度:** 雖然監測程式庫提供良好的基礎，但很多時候仍需要更詳細或自訂的資訊。你可以手動建立跨度，加入自訂應用程式邏輯。更重要的是，你可以為自動或手動建立的跨度加入自訂屬性 (亦稱為標籤或中繼資料)。這些屬性可以包括業務專屬資料、中間計算結果，或任何有助偵錯或分析的背景資訊，例如 `user_id`, `session_id`，或 `model_version`.

使用以下工具手動建立追蹤和跨度的範例： [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent 評估

可觀測性為我們提供指標，而評估則是分析這些資料的過程 (並執行測試) 以判斷 AI Agent 的表現如何，以及如何改進。換言之，取得追蹤和指標後，如何利用它們評估 Agent 並作出決策？ 

定期評估十分重要，因為 AI Agent 往往具有非確定性，而且其表現可能會改變 (例如因更新或模型行為漂移而改變) ——如果沒有評估，你就無法知道你的「智能 Agent」是否真正勝任工作，或其表現是否已倒退。

AI Agent 的評估分為兩類： <strong>線上評估</strong> 和 <strong>離線評估</strong>. 兩者都很有價值，而且互相補足。我們通常會先進行離線評估，因為這是部署任何 Agent 前最基本的必要步驟。

### 離線評估

![Langfuse 中的資料集項目](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

這是在受控環境中評估 Agent，通常使用測試資料集，而非即時使用者查詢。你會使用已整理好的資料集，當中包含預期輸出或正確行為，然後讓 Agent 執行這些資料。 

例如，如果你建立了一個數學應用題 Agent，可以準備一個有 100 條已知答案題目的 [測試資料集](https://huggingface.co/datasets/openai/gsm8k) 。離線評估通常在開發期間進行 (並可納入 CI/CD 管道) 以檢查改進成效或防止回歸。其好處是 **可以重複執行，而且由於有真實答案作為依據，你可以取得清晰的準確度指標**. 你亦可以模擬使用者查詢，並將 Agent 的回應與理想答案比較，或使用上文所述的自動化指標。 

離線評估的主要挑戰，是確保測試資料集夠全面並持續切合需要——Agent 可能在固定測試集上表現良好，但在正式環境中遇到截然不同的查詢。因此，你應更新測試集，加入反映真實情況的新邊界案例和範例。混合使用少量「冒煙測試」案例和較大型的評估集會很有用：小型測試集用於快速檢查，大型測試集則用於衡量更全面的效能。

### 線上評估 

![可觀測性指標概覽](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

這是指在實際使用期間，於即時真實環境中評估 Agent。線上評估涉及監察 Agent 在真實使用者互動中的表現，並持續分析結果。 

例如，你可以追蹤即時流量中的成功率、使用者滿意度分數或其他指標。線上評估的優點是 <strong>能捕捉你在實驗室環境中可能預料不到的情況</strong> ——你可以觀察模型隨時間出現的漂移 (例如輸入模式改變導致 Agent 效能下降) 並發現測試資料中沒有涵蓋的意外查詢或情況。這能真實反映 Agent 在實際環境中的行為。 

線上評估通常涉及收集上文提及的隱性和明確使用者意見，亦可能會進行影子測試或 A/B 測試 (讓新版 Agent 平行執行，並與舊版比較)。其挑戰在於，為即時互動取得可靠標籤或分數可能並不容易——你或需要依賴使用者意見或下游指標 (例如使用者有否按下結果). 

### 結合兩者

線上和離線評估並非互不相容，反而可以互相補足。線上監察所得的見解 (例如 Agent 表現欠佳的新類型使用者查詢) 可用來擴充及改進離線測試資料集。相反，在離線測試中表現良好的 Agent，便可以更有信心地部署，並在線上監察。 

事實上，許多團隊都會採用以下循環： 

_離線評估 -> 部署 -> 線上監察 -> 收集新的失敗案例 -> 加入離線資料集 -> 改進 Agent -> 重複_.

## 常見問題

將 AI Agent 部署至正式環境時，你可能會遇到各種挑戰。以下列出一些常見問題及其可能的解決方案：

| <strong>問題</strong>    | <strong>可能的解決方案</strong>   |
| ------------- | ------------------ |
| AI Agent 執行任務的表現不一致 | - 改進提供給 AI Agent 的提示；清楚說明目標。<br>- 找出將任務拆分為子任務並交由多個 Agent 處理，是否有助改善成效。 |
| AI Agent 不斷陷入循環  | - 設定清晰的終止條件，讓 Agent 知道何時應停止流程。<br>- 對於需要推理和規劃的複雜任務，使用專為推理任務設計的較大型模型。 |
| AI Agent 的工具呼叫表現欠佳   | - 在 Agent 系統以外測試並驗證工具的輸出。<br>- 改進工具的已定義參數、提示和命名。  |
| 多 Agent 系統的表現不一致 | - 改進給予各 Agent 的提示，確保內容具體，而且彼此不同。<br>使用「路由」或控制器 Agent 建立階層式系統，以判斷應由哪個 Agent 處理。 |

採用可觀測性後，往往能更有效地找出許多這類問題。上文討論的追蹤和指標有助精確找出 Agent 工作流程中出現問題的位置，令偵錯和最佳化效率大為提升。

## 管理成本

以下是一些管理將 AI Agent 部署至正式環境時成本的策略：

**使用較小型模型:** 小型語言模型 (SLM) 在某些代理式使用案例中表現良好，並可大幅降低成本。如前所述，建立評估系統以判定及比較其相對於較大型模型的表現，是了解 SLM 在你的使用案例中表現如何的最佳方法。考慮將 SLM 用於較簡單的任務，例如意圖分類或參數擷取，同時保留較大型模型處理複雜推理。

**使用路由器模型:** 類似的策略是使用不同種類及大小的模型。你可以使用 LLM/SLM 或無伺服器函式，根據複雜程度將要求路由至最合適的模型。這亦有助降低成本，同時確保模型在適當任務上發揮效能。例如，將簡單查詢路由至較小型、速度較快的模型，只在複雜推理任務中使用昂貴的大型模型。

**快取回應:** 找出常見要求和任務，並在它們進入代理式系統前提供回應，是減少類似要求數量的好方法。你甚至可以採用一個流程，使用較基本的 AI 模型判斷某個要求與快取要求有多相似。這個策略可大幅降低常見問題或常見工作流程的成本。

## 讓我們看看實際上如何運作

要執行 [Foundry 評估筆記本](./code_samples/10-python-agent-framework.ipynb)，請完成 [課程設定](../00-course-setup/README.md#verify-your-setup)。其評估器使用相同的模型部署，亦不需要外部遙測服務。

在 [本節的範例筆記本](./code_samples/10-expense_claim-demo.ipynb)中，我們會看到如何使用可觀測性工具監察及評估代理的例子。


### 對 AI Agents 在正式環境中的應用有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學員交流、參加辦公時間，並解答你對 AI Agents 的疑問。

## 準備好推出了嗎？

你現在已知道如何透過追蹤記錄、跨度和指標觀察代理，以及如何在線下和線上評估代理。這些概念會在後續課堂中逐步延伸，包括第 16 課：大規模部署。如要參加另一個端對端課程，透過單一代理整合各種正式環境實務，請參閱：

**[從零到正式環境構建 AI 代理](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 課程設計為按次序完成，並以一個例子為主：一個 <strong>開發者入職代理</strong>. 課程會帶領這個代理走過完整生命週期：

- <strong>設計</strong>, 然後 <strong>建置</strong> 使用 Microsoft Agent Framework。
- <strong>評估</strong> 在 Microsoft Foundry 中應用本課的離線及線上評估概念。
- <strong>部署</strong> 為託管代理，並做好投入正式環境的準備：治理、記憶體、透過 MCP 建立的工具箱，以及 A2A。

雖然本課程會在多個課堂中介紹正式環境概念，Zero To Production 則會以一個代理，透過端對端旅程將這些概念整合起來。

## 上一課

[元認知設計模式](../09-metacognition/README.md)

## 下一課

[代理式協定](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->