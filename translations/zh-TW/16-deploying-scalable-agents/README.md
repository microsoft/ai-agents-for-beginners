# 使用 Microsoft Foundry 部署可擴充的代理

![部署可擴充的代理](../../../translated_images/zh-TW/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，在本課程中，你已建置可在筆記型電腦上、筆記本內執行的代理，並由 `az login` 和少數幾個環境變數驅動。這正是學習的好方法，但不是執行成千上萬名客戶在凌晨 3 點都仰賴的代理的好方法。

本課程將探討「在我的電腦上可以運作」和「在正式環境中可靠且經濟地運作」之間的落差。我們將使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 來弭平這個落差，並建置一個具備工具、檢索、記憶、評估與監控功能的真實客戶支援代理。

## 簡介

本課程將涵蓋：

- 了解 <strong>原型代理</strong> 與 <strong>已部署代理</strong>, 之間的差異，以及為什麼轉換的重點大多在於模型 <em>周遭</em> 的一切。
- <strong>代理部署模式</strong> ：用戶端託管、服務託管 (託管代理)，以及工作流程協調。
- Microsoft Foundry 上的 <strong>代理生命週期</strong> ——建立、建立版本、部署、評估、觀察、退役。
- <strong>擴充策略</strong>: 模型路由、快取、並行處理與無狀態設計。
- <strong>可觀測性</strong> 使用 OpenTelemetry 和 Foundry 追蹤功能。
- <strong>成本最佳化</strong> 透過模型選擇、路由與評估關卡達成。
- <strong>企業考量</strong>: 治理、人工作業核准，以及如何在正式環境中安全地執行 MCP 伺服器。

## 學習目標

完成本課程後，你將了解如何：

- 為特定代理工作負載選擇適當的部署模式。
- 將代理部署至 Microsoft Foundry Agent Service，使其具備版本管理、治理與可觀測性。
- 為代理加入追蹤檢測，並設定每次發行前都會執行的評估管線。
- 套用模型路由與快取，以在大規模環境中控制延遲和成本。
- 為高風險動作加入人工核准關卡，並以適合正式環境的方式整合 MCP 伺服器。

## 先備條件

本課程假設你已完成先前課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理記憶](../13-agent-memory/README.md) (第 13 課) 和 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性與評估](../10-ai-agents-production/README.md) (第 10 課) ——本課程將直接以此為基礎。

你還需要：

- 一個 **Azure 訂用帳戶** 以及一個 **Microsoft Foundry 專案** 其中至少部署了一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案中具有 **Foundry User** 角色。請參閱 [課程設定與登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 以上版本，以及存放庫中的套件 [`requirements.txt`](../../../requirements.txt).

整個筆記本只需一個部署和記憶體內的原則資料即可。若要嘗試兩種路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設為同一個專案中的實際部署名稱，例如 `gpt-6-luna` 代表小型層級， `gpt-5-mini` 代表大型層級。請先查看 [Foundry 模型退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 再做選擇。若要選擇性使用 Azure AI Search，請提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及唯讀查詢金鑰，並放在 `AZURE_SEARCH_API_KEY`現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可擷取的 `content` 欄位中傳回內容。筆記本會查詢索引，不會建立或填入索引資料。

## 從原型邁向正式環境：實際有哪些改變

原型代理和正式環境代理共用相同的核心迴圈——推理、呼叫工具、回應。改變的是包覆在迴圈外的一切。模型可能只占正式環境代理的 20%；其餘 80% 都是營運骨架。

| 考量面向 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管方式</strong> | 在筆記本中執行 | 以託管服務執行，並進行版本管理與逐步推出 |
| <strong>身分識別</strong> | 你的 `az login` 權杖 | 具有範圍限制 RBAC 的受控識別 |
| <strong>狀態</strong> | 儲存在記憶體中，重新啟動後即遺失 | 外部化 (執行緒儲存區、記憶體服務) |
| <strong>失敗處理</strong> | 你會看到追蹤資訊 | 重試、後援、死信佇列、警示 |
| <strong>成本</strong> | 「只要幾分錢」 | 依要求追蹤、路由、快取並設定預算 |
| <strong>品質</strong> | 你自行檢查輸出 | 每次發行前自動評估 |
| <strong>信任</strong> | 你核准每個動作 | 對高風險動作採用原則與人在迴圈中的機制 |

請記住這張表。以下每個章節都對應到其中一列。

## 代理部署模式

你會使用三種模式，且經常會搭配使用。

在選擇正式環境執行階段之前，請先比較 [第 02 課中的 Microsoft 代理類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選擇 Foundry 提示代理；如果需要自己的架構、狀態、中介軟體或多代理協調，則選擇託管代理。搭配 Microsoft Copilot 執行環境的提示代理 (預覽版) 可進行受控的多步驟檔案、工具和技能作業，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。執行環境是提示代理的一種執行階段選擇，而非獨立的代理類型。

### 1. 用戶端託管代理

代理物件位於 <em>你的</em> 應用程式處理程序內。你的程式碼會直接呼叫模型提供者；推理迴圈則在你的服務中執行。先前每一課採用的都是這種方式。

- <strong>適用情況</strong> 需要完全掌控迴圈、自訂中介軟體，或要將代理嵌入現有後端時。
- <strong>取捨</strong>: 你必須自行負責擴充、狀態和復原能力。

### 2. 託管代理 (Foundry Agent Service)

將你自己的代理程式碼和架構封裝在容器中。你的程式碼負責推理迴圈與協調；Foundry 則執行容器並提供端點、身分識別、擴充和可觀測性。這與提示代理不同，因為提示代理的協調工作也由 Foundry 負責。

- <strong>適用情況</strong> 需要自己的架構、狀態、中介軟體或多代理協調，同時由 Foundry 管理託管時。
- <strong>取捨</strong>: 即使 Foundry 管理託管，你仍須維護代理邏輯與相依性。

### 3. 代理工作流程

多個代理 (和工具) 會組合成具有明確控制流程的圖表——包含循序步驟、分支、人工作業核准節點，以及可暫停和繼續的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能在部署規模上的應用。

- <strong>適用情況</strong> 單一工作涵蓋多個專業代理，或需要在中途進行核准時。
- <strong>取捨</strong>: 牽涉更多元件，且需要協調層級的可觀測性。

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Microsoft Foundry 上的代理生命週期

部署代理不是一次性的 `push`作業，而是一個迴圈，與軟體發行週期十分相似，因為它本來就是如此。

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

從 [第 10 課](../10-ai-agents-production/README.md): **延伸而來的關鍵概念是：離線評估是關卡，而非事後補做的步驟。.** 除非新代理版本通過你的評估門檻，否則不會發行。接著，線上可觀測性會將真實世界的失敗案例回饋至離線測試集。這就是完整的迴圈。

## 擴充策略

代理的擴充方式不同於無狀態 Web API，因為每個要求都可能觸發多次成本高昂的模型與工具呼叫。四種技巧就能承擔大部分工作。

**無狀態要求處理.** 不要在程序記憶體中保留每位使用者的狀態。將對話執行緒儲存在 Foundry 執行緒儲存區或記憶體服務，讓任何執行個體都能處理任何要求。如此即可水平擴充——增加執行個體，而不需要黏著式工作階段。

**模型路由.** 並非每個要求都需要能力最強、 (也最昂貴的) 模型。將意圖分類、簡短事實解答等簡單要求路由至小型快速模型，並將大型模型保留給真正需要推理的情況。Foundry 的 **Model Router** 可以替你完成這項工作，你也可以自行實作輕量分類器。你將在實作課程中建置自製版本。

**回應快取.** 許多支援查詢的內容都大同小異 (「我要如何重設密碼？」)。將常見問題的答案加入快取，不必呼叫模型即可提供回覆。即使快取命中率不高，也能大幅降低成本和延遲。

**並行處理與背壓.** 模型提供者設有速率限制。請限制並行數、採用指數退避重試，並以妥善方式失敗； (佇列中「我們正在處理」的回覆，也勝過 500 錯誤).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## 正式環境中的可觀測性

看不見，就無法營運。如第 10 課所述，Microsoft Agent Framework 原生發出 **OpenTelemetry** 追蹤——每次模型呼叫、工具叫用和協調步驟都會成為一個跨度。在正式環境中，你可以將這些跨度匯出至 Microsoft Foundry (或任何相容 OTel 的後端) 以便：

- 端對端追蹤單一客戶投訴，涵蓋每次模型與工具呼叫。
- 監看 p50/p95 延遲和每個要求的成本隨時間的變化。
- 在錯誤率飆升和成本異常發生時發出警示，趕在使用者 (或財務團隊) 察覺之前。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

像 `customer.tier` 和 `routed.model` 這類屬性，能讓一大堆追蹤資料變成可以回答的問題， (例如「企業客戶被路由至小型模型的頻率是否過高？」).

## 成本最佳化

正式環境代理的成本主要來自權杖。以下三種手段依影響力排序：

1. **選擇合適大小的模型.** 只要通過評估關卡，小型模型幾乎總是比同樣通過的大型模型便宜。請透過評估 <em>證明</em> 小型模型已經足夠好，而不是因為求穩就預設使用最大的模型。
2. **依複雜度進行路由.** 如上所述——只有需要大型模型推理的要求，才支付大型模型的價格。
3. **積極使用快取.** 最便宜的模型呼叫，就是你完全不必發出的那一次。

評估關卡和成本控管是同一套方法的兩個面向：評估會告訴你 <em>品質底線</em>, 而路由和快取則會讓成本盡可能接近該底線的 <em>成本</em> 水準。

## 企業部署考量

**治理.** 託管代理會沿用 Foundry 的 RBAC、內容安全和稽核記錄。請為每個代理指派具備最低必要權限的受控識別——對知識庫提供唯讀存取權、對票務 API 授予範圍受限的存取權，不要給予更多權限。

**人在迴圈中的機制.** 有些動作影響重大，不宜完全自動化——例如退款、刪除帳戶或升級至法務團隊處理。Microsoft Agent Framework 支援 <strong>需核准</strong> 工具：代理提出動作後會暫停執行，由人員核准或拒絕，再繼續工作流程。你已在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這項基本功能；這裡則會將它部署出去。

**正式環境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 可讓代理透過標準介面使用外部工具。在正式環境中，請將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、使用範圍受限的身分識別來執行、驗證其輸出，且絕不可向其揭露機密。MCP 伺服器是相依性，而相依性必須修補、稽核並設定速率限制。

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

這三張圖——開發、部署、執行階段——呈現的是同一個代理生命週期中的三個階段。接下來的實作課程將帶你逐步建置這個代理。

## 實作課程：可用於正式環境的客戶支援代理

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並從頭到尾完成操作。你將組合出一個 **Contoso 客戶支援代理** ，並整合正式環境所需的各項考量：

1. <strong>工具呼叫</strong> ——查詢訂單狀態並建立支援票證。
2. **RAG** ——從知識庫回答原則問題 (Azure AI Search，並提供記憶體內備援機制，讓筆記本即使沒有 Search 資源也能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶。
4. <strong>模型路由</strong> ——複雜度分類器會將每個要求路由至小型或大型模型。
5. <strong>回應快取</strong> ——重複問題會從快取中提供答案。
6. <strong>人工作業核准</strong> ——每筆退款都會暫停以等待決策，超過門檻的退款則交由人員核准。
7. <strong>評估管線</strong> ——使用一小組離線測試評分代理，並作為發行關卡。
8. <strong>可觀測性</strong> ——在每個要求周圍加入 OpenTelemetry 追蹤。

### 操作指南

筆記本經過安排，各個正式環境考量都有獨立且可執行的章節。其核心是結合路由與快取的要求處理常式：

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

負責把關發行的評估關卡如下所示：

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

請逐行閱讀——筆記本刻意將基本元件保持精簡，讓任何內容都不會隱藏在架構呼叫背後。

## 使用冒煙測試驗證已部署的代理程式

上方的評估閘門會 <em>離線</em> 針對代理程式物件執行。代理程式部署為託管代理程式後，還需要再多做一項成本更低的檢查： **已部署的端點是否確實有回應?**

部署「成功」只代表控制平面接受了定義，並不能證明代理程式會回應。缺少相依項目、模型路由錯誤或連線過期，都可能讓部署顯示綠燈，卻沒有任何回應。 <strong>冒煙測試</strong> 可在幾秒內偵測到這些狀況，每次部署都能執行，且不必付出完整評估的成本。

此存放庫提供可立即使用的冒煙測試管線，建置於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含 Contoso 支援代理程式的提示和斷言 (以政策為依據的回答、訂單查詢、維持主題相關性，以及多輪對話串的延續性)。其他課程代理程式的目錄也放在同一處，請參閱 [`tests/README.md`](../tests/README.md).
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示以 POST 傳送至代理程式的 Responses 端點；只要任何一項斷言未通過，就會讓工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

代理程式部署完成後，前往 **Actions** 索引標籤執行，並提供 Foundry 專案端點和代理程式名稱。聯合身分識別會呼叫端點，而不會修改代理程式：請在代理程式上授予它 **Foundry Agent Consumer** 角色；若要測試多個代理程式，則在專案上授予。可將這些層級想成金字塔：冒煙測試 (是否可連線並正常回應？) 每次部署都會執行；離線評估 (品質是否足以發布？) 在升級前執行；線上評估 (在實際環境中表現如何？) 則會持續執行。

## 知識檢核

在開始作業前，先測試你對內容的理解。

**1. 在正式環境的代理程式中，「模型」大約占多少？其餘部分是什麼?**

<details>
<summary>答案</summary>

模型只是系統的一小部分，常見的說法是約占 20%。其餘部分則是營運骨架：託管與版本管理、身分識別與 RBAC、外部化狀態、失敗處理、成本追蹤、評估，以及人在迴路中的控制機制。邁向正式環境，主要是建構環繞 <em>推理迴圈</em> 的所有部分。
</details>

**2. 什麼時候應該選擇託管代理程式，而不是由用戶端託管的代理程式?**

<details>
<summary>答案</summary>

如果你想保留自己的架構和推理迴圈，同時由 Foundry 管理容器託管、端點、擴縮、身分識別和可觀測性，就選擇託管代理程式。你仍須維護自己的程式碼和相依項目。如果程式碼必須留在自己的應用程式處理程序中，則選擇由用戶端託管；如果也希望由 Foundry 負責協調，則選擇提示代理程式。
</details>

**3. 為什麼可擴充的代理程式必須讓自己的處理程序記憶體保持無狀態?**

<details>
<summary>答案</summary>

這樣任何執行個體都能處理任何要求，才能在沒有黏性工作階段的情況下進行水平擴充。每位使用者的對話狀態會外部化至執行緒存放區或記憶體服務。如果狀態儲存在處理程序記憶體中，重新啟動時就會遺失，也無法自由分配負載。
</details>

**4. 模型路由解決什麼問題？它與評估有何關聯?**

<details>
<summary>答案</summary>

路由會將簡單要求交給小型、低成本且快速的模型，並保留大型模型來處理真正需要推理的要求，以同時控制延遲和成本。它與評估的關聯在於，評估能 <em>證明</em> 小型模型足以處理某一類要求；未經評估就進行路由，只是在猜測。
</details>

**5. 什麼是「評估閘門」？它在生命週期中的哪個階段?**

<details>
<summary>答案</summary>

評估閘門會針對新版代理程式執行離線測試集，並在通過率未達門檻時阻止部署。它位於生命週期中的「版本」與「部署」之間，讓品質成為發布的先決條件，而不是發布後才檢查。
</details>

**6. 為什麼在正式環境中應將 MCP 伺服器視為不受信任的邊界?**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、以具有限定範圍的身分識別執行、驗證其輸出、限制其速率，並且絕不向它公開密碼；對任何第三方相依項目，你都應採取相同的控管方式。它的輸出會進入代理程式的推理流程，因此未經驗證就信任它會帶來安全風險。
</details>

**7. 哪一項單一變更通常對正式環境代理程式的成本影響最大？為什麼?**

<details>
<summary>答案</summary>

選擇合適大小的模型，也就是使用能通過評估閘門的最小模型。成本主要由 Token 數量決定，而符合品質門檻的小型模型幾乎總是比大型模型便宜。快取和路由還能進一步降低成本，但選擇合適的基礎模型帶來的初始影響最大。
</details>

**8. Span 屬性（例如 `customer.tier` 和 `routed.model` ）在可觀測性中扮演什麼角色?**

<details>
<summary>答案</summary>

它們能將原始追蹤資料轉化為可回答的業務問題。沒有屬性時，你只能看到一大堆 Span；有了屬性，就能詢問「企業客戶是否太常被路由至小型模型？」或「哪個模型處理的要求最慢？」屬性讓你能依據營運中重要的維度切分遙測資料。
</details>

## 作業

將實驗室中的客戶支援代理程式強化，讓它適用於特定情境： **SaaS 公司的訂閱計費支援代理程式.**

提交內容應包含：

1. <strong>替換工具</strong> 改用與計費相關的工具： `get_subscription_status`, `get_invoice`，以及 `issue_credit` (超過額度 $50 時須經人工核准).
2. **新增三份 RAG 文件** 內容涵蓋公司的退款政策、計費週期和取消政策。
3. <strong>擴充評估集</strong> 至少包含八個案例，其中至少兩個案例 <em>應</em> 觸發人工核准流程，並確認評估閘門能正確判定通過或失敗。
4. <strong>新增一份成本報告</strong>: 代理程式執行十個混合查詢後，列印出送往小型模型、大型模型，以及由快取提供服務的查詢數量。

撰寫一小段文字 (放在 Markdown 儲存格中) 說明你選擇了哪一項模型路由規則，以及你會如何使用實際流量來驗證它。沒有唯一正確答案；評量重點在於正式環境的各項考量是否能協調一致地串接起來。

## 摘要

在本課程中，你使用 Microsoft Foundry 將代理程式從原型推進至正式環境：

- 邁向正式環境，主要是建立模型周邊的 <strong>營運骨架</strong> ，包括託管、身分識別、狀態、失敗處理、成本、品質和信任。
- 你學會了三種 <strong>部署模式</strong> ：由用戶端託管、託管代理程式，以及代理程式工作流程，並了解各自適用的情境。
- 你走過了 <strong>代理程式生命週期</strong>, ，其中離線 <strong>評估會作為發布閘門</strong> ，線上可觀測性則會將失敗案例回饋至測試集。
- 你運用了 <strong>擴展策略</strong> ：無狀態設計、模型路由、快取和有限並行，並將它們與 <strong>成本最佳化</strong>.
- 你加入了 <strong>企業控制措施</strong>: 包括 RBAC、人在迴路中的核准，以及適用於正式環境的安全 MCP 整合。
- 你建置了 <strong>可用於正式環境的客戶支援代理程式</strong> ，並以可執行的程式碼整合了上述所有考量。

下一堂課將帶你走一趟相反的旅程：不再將代理程式擴展至雲端，而是將它們帶 <em>回</em> 單一開發人員的電腦上，完全在本機執行。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概觀</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 準備好發布了嗎？

你已了解正式環境代理程式周邊的營運骨架：部署模式、評估閘門、可觀測性、成本控制和企業級防護措施。第 17 和第 18 堂課將繼續介紹本課程中的本機代理程式和代理程式安全性。若想透過一段獨立且完整的正式環境導覽，了解如何將這些實務整合至單一代理程式，請參閱：

**[從零到正式環境打造 AI 代理程式](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 本課程依序引導你完成整個流程，並使用單一範例： <strong>開發人員入職引導代理程式</strong>. 課程將帶領該代理程式走過完整生命週期：

- <strong>設計</strong>, ，接著 **使用 Microsoft Agent Framework** 進行建置。
- **在 Microsoft Foundry 中** 進行評估，採用與本課程相同的發布閘門概念。
- <strong>部署</strong> 為託管代理程式，並為正式環境做好準備：治理、記憶體、透過 MCP 建立的工具箱，以及 A2A。

本課程透過單一代理程式的完整生命週期，串連本課程涵蓋的正式環境相關考量。

## 上一課

[建置電腦操作代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->