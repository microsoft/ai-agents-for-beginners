# 使用 Microsoft Foundry 部署可擴充的代理程式

![部署可擴充的代理程式](../../../translated_images/zh-TW/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，在本課程中，您已建置可在筆記型電腦上、筆記本內執行的代理程式，並由 `az login` 以及少數環境變數驅動。這正是正確的學習方式，但不是執行一個凌晨 3 點仍有數千名客戶仰賴其服務的代理程式的正確方式。

本課程將探討「在我的電腦上可以運作」與「在正式環境中可靠且負擔得起地運作」之間的差距。我們將使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 來彌補這個差距，並建置一個具備工具、檢索、記憶、評估與監控功能的真實客戶支援代理程式。

## 簡介

本課程將涵蓋：

- 「 <strong>原型代理程式</strong> 」與「 <strong>已部署的代理程式</strong>, 」之間的差異，以及為什麼這個轉變主要關乎 <em>模型</em> 周圍的一切。
- <strong>代理程式的部署模式</strong> ：用戶端代管、服務代管 (Hosted Agents)以及工作流程協調。
- Microsoft Foundry 上的 <strong>代理程式生命週期</strong> ——建立、建立版本、部署、評估、觀察及淘汰。
- <strong>擴充策略</strong>: 模型路由、快取、並行處理與無狀態設計。
- <strong>可觀測性</strong> ：使用 OpenTelemetry 與 Foundry 追蹤。
- <strong>成本最佳化</strong> ：透過模型選擇、路由與評估閘門來達成。
- <strong>企業考量</strong>: ：治理、人為核准，以及如何在正式環境中安全執行 MCP 伺服器。

## 學習目標

完成本課程後，您將了解如何：

- 針對特定代理程式工作負載選擇適當的部署模式。
- 將代理程式部署至 Microsoft Foundry Agent Service，使其具備版本管理、治理與可觀測性。
- 為代理程式設定追蹤，並建立在每次發行前執行的評估管線。
- 套用模型路由與快取，在大規模運作時控制延遲與成本。
- 為高風險動作新增人為核准閘門，並以適合正式環境安全運作的方式整合 MCP 伺服器。

## 先備條件

本課程假設您已完成先前課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 與 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理程式記憶](../13-agent-memory/README.md) (第 13 課) 與 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性與評估](../10-ai-agents-production/README.md) (第 10 課) ——本課程將直接以此為基礎。

您也需要：

- 一個 **Azure 訂用帳戶** 以及一個 **Microsoft Foundry 專案** 其中至少部署了一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案中具有 **Foundry User** 角色。請依照 [課程設定與登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 以上版本，以及存放庫中的套件 [`requirements.txt`](../../../requirements.txt).

整個筆記本只需一個部署和記憶體內的原則資料即可。若要嘗試兩種路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設為同一個專案中的實際部署名稱。若要選用 Azure AI Search，請提供這兩項 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及位於其中的唯讀查詢金鑰 `AZURE_SEARCH_API_KEY`現有索引 (`contoso-policies`，或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可擷取的 `content` 欄位中傳回。筆記本會查詢索引，不會建立或填入索引內容。

## 從原型邁向正式環境：實際改變了什麼

原型代理程式和正式環境中的代理程式共用相同的核心迴圈——推理、呼叫工具、回應。改變的是包裝在這個迴圈周圍的一切。模型大概只佔正式環境代理程式的 20%；其餘 80% 都是營運骨架。

| 考量面向 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>代管</strong> | 在筆記本中執行 | 以代管服務執行，具備版本管理並逐步推出 |
| <strong>身分識別</strong> | 您的 `az login` 權杖 | 具有範圍限制 RBAC 的受控識別 |
| <strong>狀態</strong> | 存在記憶體中，重新啟動後即遺失 | 外部化 (對話串儲存區、記憶體服務) |
| <strong>失敗</strong> | 您會看到追蹤回溯 | 重試、備援、死信佇列、警示 |
| <strong>成本</strong> | 「只要幾分錢」 | 逐個要求追蹤、路由、快取並設有預算 |
| <strong>品質</strong> | 您以人工檢視輸出 | 每次發行前自動評估 |
| <strong>信任</strong> | 您核准每個動作 | 政策 + 對高風險動作採用人在迴路 |

請記住這張表。下方的每個章節都對應其中一列。

## 代理程式部署模式

您會使用三種模式，而且通常會搭配使用。

選擇正式環境執行階段之前，請比較 [第 02 課的 Microsoft 代理程式類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選擇 Foundry 提示代理程式；如果需要自有架構、狀態、中介軟體或多代理程式協調，則選擇代管代理程式。搭配 Microsoft Copilot harness 的提示代理程式 (預覽版) 可新增由受控服務管理的多步驟檔案、工具與技能作業，但 Microsoft 不建議將此預覽版用於正式環境工作負載。harness 是提示代理程式的一種執行階段選擇，不是另一種代理程式類型。

### 1. 用戶端代管代理程式

代理程式物件位於 <em>您的</em> 應用程式程序中。您的程式碼會直接呼叫模型提供者；推理迴圈則在您的服務中執行。先前每一課都是採用這種方式。

- <strong>適用情況</strong> 您需要完全掌控迴圈、自訂中介軟體，或要將代理程式嵌入現有後端。
- <strong>取捨</strong>: 您必須自行負責擴充、狀態與復原能力。

### 2. 代管代理程式 (Foundry Agent Service)

將您自己的代理程式程式碼與架構封裝在容器中。您的程式碼負責推理迴圈與協調；Foundry 則執行容器並提供端點、身分識別、擴充與可觀測性。這與提示代理程式不同，因為提示代理程式的協調工作也由 Foundry 負責。

- <strong>適用情況</strong> 您需要自有架構、狀態、中介軟體或多代理程式協調，同時由 Foundry 代管。
- <strong>取捨</strong>: 即使 Foundry 負責代管，您仍須維護代理程式邏輯與相依項目。

### 3. 代理程式工作流程

多個代理程式 (與工具) 會組合成具有明確控制流程的圖形——包括循序步驟、分支、人為核准節點，以及可暫停與繼續的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能在部署規模上的應用。

- <strong>適用情況</strong> 單一工作跨越多個專業代理程式，或需要在中途加入核准步驟。
- <strong>取捨</strong>: 涉及更多元件；需要協調層級的可觀測性。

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

## Microsoft Foundry 上的代理程式生命週期

部署代理程式並非一次性的 `push`。這是一個迴圈，而且很像軟體發行週期，因為它本來就是如此。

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

沿用自 [第 10 課](../10-ai-agents-production/README.md): **的核心概念是：離線評估是閘門，而非事後補做的步驟.** 新的代理程式版本必須通過您的評估門檻才會發行。接著，線上可觀測性會將真實世界中的失敗回饋至離線測試集。這就是整個迴圈。

## 擴充策略

代理程式的擴充方式不同於無狀態 Web API，因為每個要求都可能觸發多次成本高昂的模型與工具呼叫。四種技巧可承擔大部分負載。

**無狀態要求處理.** 不要在程序記憶體中保留任何個別使用者的狀態。將對話串保存到 Foundry 對話串儲存區或記憶體服務，讓任何執行個體都能處理任何要求。這樣才能水平擴充——新增執行個體，而不需要黏性工作階段。

**模型路由.** 並非每個要求都需要您最強大 (且最昂貴的) 模型。將意圖分類、簡短事實回答等簡單要求路由至小型快速模型，並保留大型模型處理真正需要推理的工作。Foundry 的 **Model Router** 可以替您完成這項工作，您也可以自行實作輕量級分類器。您將在實作練習中建置自行開發的版本。

**回應快取.** 許多支援查詢都大同小異 (「我要如何重設密碼？」)。將常見問題的答案快取起來，不必呼叫模型就能提供回應。即使快取命中率不高，也能有效降低成本與延遲。

**並行處理與背壓.** 模型提供者設有速率限制。請限制並行數，採用指數退避重試，並以適當方式處理失敗 (以排入佇列的「我們正在處理」回覆取代 500 錯誤).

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

無法看見的事物，就無法營運。如第 10 課所述，Microsoft Agent Framework 原生會發出 **OpenTelemetry** 追蹤——每次模型呼叫、工具叫用與協調步驟都會成為一個 span。在正式環境中，您可以將這些 span 匯出至 Microsoft Foundry (或任何相容於 OTel 的後端) 以便：

- 跨越每一次模型與工具呼叫，端對端追蹤單一客戶客訴。
- 監控 p50/p95 延遲與每個要求的成本隨時間變化的情況。
- 在使用者 (或財務團隊) 察覺之前，先對錯誤率飆升與成本異常發出警示。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

例如 `customer.tier` 和 `routed.model` 等屬性可將大量追蹤資料轉化為能回答的問題 (「企業客戶是否太常被路由至小型模型？」).

## 成本最佳化

正式環境代理程式的成本主要來自權杖。依影響程度排序，有三種調整手段：

1. **選擇適當規模的模型.** 通過評估閘門的小型模型，幾乎總是比同樣能通過的大型模型便宜。使用評估來 <em>證明</em> 小型模型已足夠，而不是因為有所顧慮就預設使用最大的模型。
2. **依複雜度路由.** 如上所述——只對需要大型模型推理的要求支付大型模型的價格。
3. **積極快取.** 最便宜的模型呼叫，就是您完全不必進行的那一次。

評估閘門與成本控制是同一套做法的兩個面向：評估會告訴您 <em>品質下限</em>, 路由與快取則讓成本盡可能接近該下限的 <em>成本</em> 。

## 企業部署考量

**治理.** 代管代理程式會沿用 Foundry 的 RBAC、內容安全與稽核記錄。為每個代理程式提供具最低必要權限的受控識別——僅能唯讀存取知識庫、僅能在指定範圍內存取票務 API，不授予其他權限。

**人在迴路.** 有些動作的影響太大，不適合完全自動化——例如退款、刪除帳戶、升級處理至法務團隊。Microsoft Agent Framework 支援 <strong>需核准</strong> 工具：代理程式提出動作後暫停執行，由人員核准或拒絕，再繼續工作流程。您已在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這項基本功能；現在要將它部署出去。

**正式環境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 可讓代理程式透過標準介面使用外部工具。在正式環境中，請將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、以範圍受限的身分執行、驗證其輸出，並絕不向其公開機密。MCP 伺服器是相依項目，而相依項目需要修補、稽核並設定速率限制。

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

這三張圖——開發、部署、執行階段——呈現的是同一個代理程式生命週期中的三個階段。接下來的實作練習將帶您逐步建置。

## 實作練習：可供正式環境使用的客戶支援代理程式

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並從頭到尾完成練習。您將組建一個 **Contoso 客戶支援代理程式** ，並整合所有正式環境所需的考量：

1. <strong>工具呼叫</strong> ——查詢訂單狀態並建立支援票證。
2. **RAG** ——從知識庫回答原則問題 (Azure AI Search，並提供記憶體內的備援方案，讓筆記本不需要 Search 資源也能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶資訊。
4. <strong>模型路由</strong> ——複雜度分類器會將每個要求路由至小型或大型模型。
5. <strong>回應快取</strong> ——重複問題會從快取中提供答案。
6. <strong>人為核准</strong> ——超過門檻的退款會暫停，等待人員核准。
7. <strong>評估管線</strong> ——小型離線測試集會為代理程式評分，並作為發行閘門。
8. <strong>可觀測性</strong> ——在每個要求周圍加入 OpenTelemetry 追蹤。

### 逐步解說

筆記本的編排方式是讓每項正式環境考量都各自成為獨立且可執行的章節。核心是結合路由與快取的要求處理常式：

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

保護發行流程的評估閘門如下所示：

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

請逐行閱讀——筆記本刻意將基本功能保持精簡，避免將任何內容隱藏在架構呼叫背後。

## 使用冒煙測試驗證已部署的代理程式

上方的評估閘門會在 <em>離線</em> 狀態下對您的代理程式物件執行。代理程式部署為 Hosted Agent 後，還需要再做一項更簡單、成本更低的檢查： **已部署的端點是否確實有回應？?**

「成功」部署只能證明控制平面已接受定義，並不能證明代理程式會回應。缺少相依項目、模型路由設定錯誤，或連線已過期，都可能讓部署狀態顯示為綠色，卻沒有任何回應。一次 <strong>冒煙測試</strong> 就能在幾秒內於每次部署時捕捉到這些問題，而且不必付出完整評估的成本。

本存放庫提供可直接使用的冒煙測試管線，建置於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含 Contoso 支援代理程式的提示和斷言 (包括以政策為依據的回答、訂單查詢、保持主題相關，以及多輪對話的連貫性)。其他課程代理程式的目錄也放在同一處，請參閱 [`tests/README.md`](../tests/README.md).
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 至代理程式的 Responses 端點；任何斷言未通過都會讓工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

在代理程式部署完成後，從 <strong>動作</strong> 索引標籤執行一次，並提供 Foundry 專案端點和代理程式名稱。聯合身分會呼叫端點，而不會修改代理程式：請在代理程式上授予它 **Foundry Agent Consumer** 角色，或在專案上授予此角色，以測試多個代理程式。可以把這些層級想成金字塔：冒煙測試 (是否可連線並正常回應？) 每次部署時執行；離線評估 (是否品質足以發布？) 在升級前執行；線上評估 (在實際環境中的表現如何？) 則會持續執行。

## 知識檢核

在開始作業前，先測試一下你對內容的理解。

**1. 在正式環境的代理程式中，「模型」大約占多少，其他部分是什麼?**

<details>
<summary>答案</summary>

模型只占整個系統的一小部分，常被估計約為 20%。其餘部分是營運骨架：代管與版本管理、身分識別與 RBAC、外部化狀態、故障處理、成本追蹤、評估，以及人機協作控制。邁向正式環境，主要就是建構推理迴圈 <em>周圍</em> 的所有部分。
</details>

**2. 什麼時候該選擇代管代理程式，而非由用戶端代管的代理程式?**

<details>
<summary>答案</summary>

如果你想保留自己的架構和推理迴圈，同時由 Foundry 管理容器代管、端點、擴充、身分識別和可觀測性，就選擇代管代理程式。你仍須維護自己的程式碼和相依項目。如果程式碼必須留在自己的應用程式處理程序中，則選擇用戶端代管；如果你也希望由 Foundry 負責協調作業，則選擇提示代理程式。
</details>

**3. 為什麼可擴充的代理程式必須在自己的處理程序記憶體中保持無狀態?**

<details>
<summary>答案</summary>

這樣任何執行個體都能處理任何要求，才能水平擴充而不需要黏性工作階段。每位使用者的對話狀態會外部化至執行緒存放區或記憶體服務。如果狀態存在處理程序記憶體中，重新啟動時就會遺失，而且無法自由分散負載。
</details>

**4. 模型路由解決什麼問題，又與評估有何關聯?**

<details>
<summary>答案</summary>

路由會將簡單要求交給小型、低成本且快速的模型，並將大型模型保留給真正需要推理的情況，以同時控制延遲和成本。它與評估相關，因為評估能 <em>證明</em> 小型模型足以處理某一類要求；未經評估就進行路由，只是在猜測。
</details>

**5. 什麼是「評估閘門」，它位於生命週期的哪個階段?**

<details>
<summary>答案</summary>

評估閘門會針對新版代理程式執行離線測試集，若通過率未達門檻，就會阻止部署。它位於生命週期中「版本」與「部署」之間，讓品質成為發布的前提，而不是發布後才檢查的項目。
</details>

**6. 為什麼在正式環境中應將 MCP 伺服器視為不受信任的邊界?**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、以範圍受限的身分執行、驗證其輸出、限制速率，並且絕不向它暴露秘密；對待方式應與任何第三方相依項目相同。它的輸出會進入代理程式的推理流程，因此未經驗證便信任它會帶來安全風險。
</details>

**7. 哪一項單一變更通常最能降低正式環境代理程式的成本，原因為何?**

<details>
<summary>答案</summary>

選擇適當大小的模型，也就是使用仍能通過評估閘門的最小模型。成本主要由 Token 數量決定，而符合品質門檻的小型模型幾乎總是比大型模型便宜。快取和路由能進一步降低成本，但選擇合適的基礎模型最能直接影響成本。
</details>

**8. Span 屬性（例如 `customer.tier` 和 `routed.model` ）在可觀測性中扮演什麼角色?**

<details>
<summary>答案</summary>

它們能將原始追蹤資料轉化為可回答的業務問題。沒有屬性時，你看到的只是一大堆 Span；有了屬性，就能詢問「企業客戶是否過於頻繁地被路由至小型模型？」或「哪個模型處理最慢的要求？」屬性可讓你依照營運中重要的維度切分遙測資料。
</details>

## 作業

請運用實驗課程中的客戶支援代理程式，針對特定情境強化它： **SaaS 公司的訂閱帳單支援代理程式.**

你的提交內容應包含：

1. <strong>替換工具</strong> 改用與帳單相關的工具： `get_subscription_status`, `get_invoice`，以及 `issue_credit` (超過 $50 的抵用額度需經人工核准).
2. **新增三份 RAG 文件** 內容涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong> 至少包含八個案例，其中至少兩個案例 <em>應</em> 觸發人工核准流程，並確認評估閘門能正確地通過或失敗。
4. <strong>新增一份成本報告</strong>: 讓代理程式執行十個混合查詢後，列印有多少查詢交由小型模型處理、有多少交由大型模型處理，以及有多少由快取提供。

撰寫一小段文字 (放在 Markdown 儲存格中) 說明你選擇了哪一項模型路由規則，以及如何透過真實流量驗證它。沒有唯一正確答案；評量重點在於你是否能將正式環境的各項考量連貫地整合起來。

## 摘要

在本課程中，你使用 Microsoft Foundry 將代理程式從原型推進至正式環境：

- 邁向正式環境，主要是建構模型周圍的 <strong>營運骨架</strong> ——包括代管、身分識別、狀態、故障處理、成本、品質和信任。
- 你了解了三種 <strong>部署模式</strong> ——用戶端代管、代管代理程式和代理程式工作流程，以及各自適用的情境。
- 你了解了 <strong>代理程式生命週期</strong>, ，其中離線 <strong>評估會作為發布閘門</strong> ，而線上可觀測性則會將故障回饋至測試集。
- 你運用了 <strong>擴充策略</strong> ——無狀態設計、模型路由、快取和受限的並行處理——並將它們與 <strong>成本最佳化</strong>.
- 連結起來。你也整合了 <strong>企業控制項</strong>: ：RBAC、人機協作核准，以及適用於正式環境的 MCP 整合。
- 你打造了可供正式環境使用的 <strong>客戶支援代理程式</strong> ，並以可執行的程式碼串連了上述所有考量。

下一課將帶你走相反的旅程：你不會將代理程式擴充至雲端，而是會把它們移 <em>回</em> 單一開發人員電腦，完全在本機執行。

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

你已了解正式環境代理程式周圍的營運骨架：部署模式、評估閘門、可觀測性、成本控制和企業級防護措施。第 17 和第 18 課將繼續介紹本課程中的本機代理程式和代理程式安全性。若想透過一個獨立、端對端的正式環境實作旅程，將這些做法整合到同一個代理程式中，請參閱：

**[從零開始打造正式環境 AI 代理程式](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 設計為依序學習，並以一個範例為主軸： <strong>開發人員入職引導代理程式</strong>. 課程將帶領你走過該代理程式的完整生命週期：

- <strong>設計</strong>, ，接著 **使用 Microsoft Agent Framework** 進行建置。
- **在 Microsoft Foundry 中進行評估** ，運用本課所學的相同發布閘門概念。
- <strong>部署</strong> 為代管代理程式，並為正式環境做好準備：治理、記憶體、透過 MCP 建立的工具箱，以及 A2A。

本課程透過單一代理程式的完整生命週期，串連此處介紹的正式環境考量。

## 上一課

[打造電腦操作代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->