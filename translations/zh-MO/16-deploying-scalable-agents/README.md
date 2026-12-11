# 使用 Microsoft Foundry 部署可擴展的智能代理

![部署可擴展的智能代理](../../../translated_images/zh-MO/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，在課程中你已建立可在手提電腦上、筆記簿內執行，並由 `az login` 和少量環境變數驅動的智能代理。這正是學習的理想方式，但並不適合用來執行一個在凌晨 3 時仍要可靠服務數千名客戶的智能代理。

本課講解「在我的電腦上可以運作」與「在正式環境中可靠且經濟地運作」之間的差距。我們會運用 **Microsoft Foundry** 及 **Microsoft Foundry Agent Service**, 來彌合這個差距，並建立一個具備工具、檢索、記憶、評估及監察功能的真實客戶支援智能代理。

## 簡介

本課將涵蓋：

- 以下兩者的差異： <strong>原型智能代理</strong> 與 <strong>已部署的智能代理</strong>, 以及為何轉變主要關乎模型 <em>周邊</em> 的一切。
- <strong>智能代理的部署模式</strong> ：用戶端託管、服務託管 (託管智能代理)，以及工作流程編排。
- Microsoft Foundry 上的 <strong>智能代理生命週期</strong> — 建立、版本管理、部署、評估、觀察、退役。
- <strong>擴展策略</strong>: 模型路由、快取、並行處理及無狀態設計。
- <strong>可觀測性</strong> 透過 OpenTelemetry 和 Foundry 追蹤實現。
- <strong>成本最佳化</strong> 透過模型選擇、路由及評估閘門實現。
- <strong>企業考量</strong>: 治理、人手審批，以及在正式環境中安全地執行 MCP 伺服器。

## 學習目標

完成本課後，你將了解如何：

- 為指定的智能代理工作負載選擇合適的部署模式。
- 將智能代理部署至 Microsoft Foundry Agent Service，確保其具備版本管理、受治理且可觀測。
- 為智能代理加入追蹤，並設定在每次發佈前執行的評估流程。
- 應用模型路由及快取，在大規模運作時控制延遲和成本。
- 為高風險操作加入人手審批閘門，並以適合正式環境的安全方式整合 MCP 伺服器。

## 先決條件

本課假設你已完成較早前的課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 及 [智能代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [智能代理記憶](../13-agent-memory/README.md) (第 13 課) 及 [智能代理協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性和評估](../10-ai-agents-production/README.md) (第 10 課) — 本課會直接以此為基礎。

你亦需要：

- 一個 **Azure 訂閱** 以及一個 **Microsoft Foundry 專案** 其中至少部署了一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案中具有 **Foundry User** 角色。請依照 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 及儲存庫中的套件 [`requirements.txt`](../../../requirements.txt).

整個筆記簿只需一個部署和記憶體中的政策資料。如要試用兩個路由層級，請將 `AZURE_AI_SMALL_MODEL` 及 `AZURE_AI_LARGE_MODEL` 設定為同一個專案中的實際部署名稱。如要選用 Azure AI Search，請提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及位於 `AZURE_SEARCH_API_KEY`中的唯讀查詢金鑰。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的政策文字，並在可檢索的 `content` 欄位中傳回該文字。筆記簿會查詢索引，但不會建立或填入索引。

## 從原型走向正式環境：實際上有哪些改變

原型智能代理與正式環境智能代理共用相同的核心循環 — 推理、呼叫工具、回應。改變的是包裹在這個循環外的一切。模型大概只佔正式環境智能代理的 20%；其餘 80% 是營運架構。

| 考量事項 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管</strong> | 在你的筆記簿中執行 | 以託管服務形式執行，並具備版本管理及分階段推出 |
| <strong>身分識別</strong> | 你的 `az login` 權杖 | 具範圍限制 RBAC 的受控識別 |
| <strong>狀態</strong> | 儲存在記憶體中，重新啟動後便會遺失 | 外部化 (對話串儲存區、記憶體服務) |
| <strong>故障</strong> | 你會看到錯誤追蹤 | 重試、後備方案、死信處理、警示 |
| <strong>成本</strong> | 「只是幾分錢」 | 按要求追蹤、路由、快取及預算管理 |
| <strong>品質</strong> | 你以肉眼檢查輸出 | 每次發佈前自動評估 |
| <strong>信任</strong> | 你審批每項操作 | 政策 + 對高風險操作採用人手介入 |

請記住此表。以下每個部分都對應其中一列。

## 智能代理部署模式

你會使用三種模式，通常會組合使用。

選擇正式環境執行階段之前，請比較 [第 02 課中的 Microsoft 智能代理類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選擇 Foundry 提示智能代理；如果需要自己的框架、狀態、中介軟件或多智能代理編排，則選擇託管智能代理。使用 Microsoft Copilot harness 的提示智能代理 (預覽版) 可加入受管理的多步驟檔案、工具及技能作業，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。Harness 是提示智能代理的一種執行階段選擇，並非另一種智能代理類型。

### 1. 用戶端託管智能代理

智能代理物件位於 <em>你的</em> 應用程式程序內。你的程式碼會直接呼叫模型提供者；推理循環在你的服務中執行。之前每一課採用的都是這種方式。

- <strong>適用情況</strong> 你需要完全控制循環、自訂中介軟件，或要將智能代理嵌入現有後端。
- <strong>取捨</strong>: 你必須自行負責擴展、狀態及復原能力。

### 2. 託管智能代理 (Foundry Agent Service)

將你自己的智能代理程式碼和框架封裝於容器中。你的程式碼負責推理循環和編排；Foundry 負責執行容器，並提供端點、身分識別、擴展及可觀測性。這與由 Foundry 同時負責編排的提示智能代理不同。

- <strong>適用情況</strong> 你需要自己的框架、狀態、中介軟件或多智能代理編排，並由 Foundry 管理託管。
- <strong>取捨</strong>: 即使 Foundry 管理託管，你仍須維護自己的智能代理邏輯和依賴項。

### 3. 智能代理工作流程

多個智能代理 (及工具) 會組合成一個具明確控制流程的圖 — 包括循序步驟、分支、人手審批節點，以及可暫停和繼續的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能在部署規模上的應用。

- <strong>適用情況</strong> 單一任務涉及多個專門智能代理，或需要在流程中途加入審批步驟。
- <strong>取捨</strong>: 涉及更多組件；需要在編排層級提供可觀測性。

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

## Microsoft Foundry 上的智能代理生命週期

部署智能代理並非一次性的 `push`。而是一個循環，與軟件發佈週期非常相似，因為它本來就是如此。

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

沿用自 [第 10 課](../10-ai-agents-production/README.md): **的關鍵概念是：離線評估是閘門，而非事後補救.** 除非新版本的智能代理通過評估門檻，否則不會發佈。其後，線上可觀測性會將真實環境中的故障回饋至離線測試集。這就是整個循環。

## 擴展策略

擴展智能代理與擴展無狀態 Web API 不同，因為每個要求都可能觸發多次成本高昂的模型和工具呼叫。四種技術足以應付大部分負載。

**無狀態要求處理.** 不要在程序記憶體中保留每位用戶的狀態。將對話串儲存至 Foundry 對話串儲存區或記憶體服務，讓任何執行個體都能處理任何要求。這樣才能水平擴展 — 增加執行個體，而無須固定工作階段。

**模型路由.** 並非每個要求都需要你最強大 (及最昂貴的) 模型。將簡單要求 — 意圖分類、簡短的事實回答 — 路由至小型快速模型，並只在確實需要推理時才使用大型模型。Foundry 的 **Model Router** 可以代你處理，也可以自行實作輕量分類器。你會在實驗中建立自行實作的版本。

**回應快取.** 許多支援查詢都大同小異 (「如何重設密碼？」)。將常見問題的答案快取起來，無須呼叫模型即可回覆。即使快取命中率不高，也能有效降低成本和延遲。

**並行處理和背壓.** 模型提供者設有速率限制。限制並行數量、使用指數退避重試，並在故障時妥善處理 (排隊回覆「我們正在處理」也勝過出現 500 錯誤).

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

無法觀察，就無法營運。正如第 10 課所述，Microsoft Agent Framework 原生發出 **OpenTelemetry** 追蹤 — 每次模型呼叫、工具調用及編排步驟都會成為一個跨度。在正式環境中，你可以將這些跨度匯出至 Microsoft Foundry (或任何相容 OTel 的後端) 以便：

- 端對端追蹤單一客戶投訴，涵蓋每次模型和工具呼叫。
- 監察 p50/p95 延遲及每項要求的成本隨時間變化。
- 在用戶 (或財務團隊) 察覺之前，針對錯誤率突增和成本異常發出警示。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

例如 `customer.tier` 和 `routed.model` 等屬性，可將大量追蹤資料轉化為可回答的問題 (「企業客戶是否過於頻繁地被路由至小型模型？」).

## 成本最佳化

正式環境智能代理的成本主要由權杖用量決定。以下三項槓桿按影響力排序：

1. **選用合適大小的模型.** 能通過評估閘門的小型模型，幾乎總是比同樣能通過的大型模型便宜。使用評估來 <em>證明</em> 小型模型已足夠，而非出於謹慎而預設使用最大的模型。
2. **按複雜程度路由.** 如上所述 — 只在要求需要大型模型推理時，才支付大型模型的價格。
3. **積極快取.** 最便宜的模型呼叫，就是你不需要作出的那一次。

評估閘門和成本控制是從兩個角度看待的同一套方法：評估會告訴你 <em>品質下限</em>, 路由和快取則會讓你的成本盡量接近該下限的 <em>成本</em> 水平。

## 企業部署考量

**治理.** 託管智能代理會沿用 Foundry 的 RBAC、內容安全及稽核記錄。為每個智能代理指派一個僅具所需最低權限的受控識別 — 對知識庫的唯讀存取權、對票務 API 的指定範圍存取權，不授予其他權限。

**人手介入.** 某些操作後果重大，不宜完全自動化 — 發出退款、刪除帳戶、轉交法律團隊處理。Microsoft Agent Framework 支援 <strong>需審批</strong> 工具：智能代理提出操作建議，執行會暫停，由人手批准或拒絕，然後工作流程繼續。你在 [第 6 課](../06-building-trustworthy-agents/README.md)已看過這項基本功能；現在會將它部署。

**正式環境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 讓智能代理透過標準介面使用外部工具。在正式環境中，請將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、以具範圍限制的身分識別執行、驗證其輸出，並絕不向其提供機密資料。MCP 伺服器是依賴項，而依賴項需要修補、稽核及速率限制。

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

這三張圖 — 開發、部署、執行階段 — 展示的是同一個智能代理在生命週期三個階段的狀態。接下來的實驗會帶你逐步建立它。

## 實作實驗：可用於正式環境的客戶支援智能代理

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並由頭到尾完成練習。你將組裝一個 **Contoso 客戶支援智能代理** ，並整合所有正式環境所需的考量：

1. <strong>工具呼叫</strong> — 查詢訂單狀態及開立支援票務。
2. **RAG** — 從知識庫回答政策問題 (使用 Azure AI Search，並提供記憶體內後備方案，讓筆記簿在沒有 Search 資源的情況下也能執行).
3. <strong>記憶</strong> — 在對話過程中記住客戶。
4. <strong>模型路由</strong> — 複雜度分類器會將每項要求路由至小型或大型模型。
5. <strong>回應快取</strong> — 重複問題會從快取中提供答案。
6. <strong>人手審批</strong> — 超過門檻的退款會暫停，等待人手批准。
7. <strong>評估流程</strong> — 小型離線測試集會為智能代理評分，並作為發佈閘門。
8. <strong>可觀測性</strong> — 在每項要求周圍加入 OpenTelemetry 追蹤。

### 操作指南

筆記簿經過編排，讓每項正式環境考量都位於獨立且可執行的部分。其核心是結合路由和快取的要求處理常式：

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

負責把關發佈的評估閘門如下：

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

請逐行閱讀 — 筆記簿刻意將基本功能維持簡單，避免任何內容被隱藏在框架呼叫背後。

## 使用冒煙測試驗證已部署的智能代理

上述評估閘門會在智能代理物件上 <em>離線</em> 執行。將智能代理部署為託管智能代理後，你還需要多做一項成本更低的檢查： **已部署的端點是否確實有回應?**

部署「成功」只證明控制平面接受了定義，並不代表代理程式有回應。缺少相依項目、模型路由設定錯誤，或連線已過期，都可能令部署顯示綠色，卻沒有任何回應。 <strong>冒煙測試</strong> 可在每次部署時於數秒內發現這些問題，而且無須承擔完整評估的成本。

此儲存庫附有一條可直接使用的冒煙測試管線，建基於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含適用於 Contoso 支援代理程式的提示和斷言 (以政策為依據的回答、查詢訂單、保持切題，以及多輪對話中的對話串連貫性)。其他課程代理程式的目錄也放在旁邊，請參閱 [`tests/README.md`](../tests/README.md).
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 到代理程式的 Responses 端點；只要有任何斷言未通過，就會令工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

在代理程式部署完成後，從 **Actions** 索引標籤執行此工作流程，並提供 Foundry 專案端點和代理程式名稱。聯合身分會呼叫端點，而不會修改代理程式：請在代理程式上授予它 **Foundry Agent Consumer** 角色；如要測試多個代理程式，則在專案上授予此角色。可以把各層想像成一個金字塔：冒煙測試 (能否連線並作出回應？) 會在每次部署時執行；離線評估 (是否達到可發布的水準？) 會在提升版本前執行；而線上評估 (在實際環境中的表現如何？) 則會持續執行。

## 知識測驗

在開始作業前，測試一下你對內容的理解。

**1. 生產環境中的代理程式大約有多少是「模型」？其餘部分又是甚麼?**

<details>
<summary>答案</summary>

模型只佔整個系統的一小部分，常見說法是約 20%。其餘部分是營運骨架：託管與版本管理、身分識別與 RBAC、外部化狀態、故障處理、成本追蹤、評估，以及人機協作控制。邁向生產環境，主要就是建構推理迴圈 <em>周邊的</em> 所有部分。
</details>

**2. 甚麼情況下會選擇 Hosted Agent，而非由用戶端託管的代理程式?**

<details>
<summary>答案</summary>

如果你想保留自己的框架和推理迴圈，同時由 Foundry 管理容器託管、端點、擴展、身分識別和可觀測性，就選擇 Hosted Agent。你仍須維護自己的程式碼和相依項目。如果程式碼必須留在自己的應用程式程序中，就選擇由用戶端託管；如果你希望 Foundry 也負責協調流程，則選擇提示代理程式。
</details>

**3. 為甚麼可擴展的代理程式必須在自身程序記憶體中保持無狀態?**

<details>
<summary>答案</summary>

這樣任何執行個體都能處理任何要求，從而可水平擴展而無須黏性工作階段。每位使用者的對話狀態會外部化至對話串儲存區或記憶體服務。如果狀態存在程序記憶體中，重新啟動時便會遺失，而且無法自由分配負載。
</details>

**4. 模型路由可解決甚麼問題？它與評估有何關係?**

<details>
<summary>答案</summary>

路由會將簡單要求交給小型、低成本且快速的模型，並保留大型模型處理真正需要推理的情況，從而控制延遲和成本。它與評估有關，因為評估能 <em>證明</em> 小型模型足以應付某類要求；未經評估便進行路由，只是在猜測。
</details>

**5. 甚麼是「評估閘門」？它在生命週期中的哪個位置?**

<details>
<summary>答案</summary>

評估閘門會以離線測試集測試新版代理程式，除非通過率達到門檻，否則會阻止部署。它位於生命週期中「版本」與「部署」之間，令品質成為發布的先決條件，而不是發布後才檢查的項目。
</details>

**6. 為甚麼在生產環境中，MCP 伺服器應被視為不可信邊界?**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、以具有限定範圍的身分執行、驗證其輸出、限制其速率，並且絕不可向它暴露機密資訊——這與處理任何第三方相依項目的原則相同。它的輸出會進入代理程式的推理流程，因此未經驗證便信任它會構成安全風險。
</details>

**7. 通常哪一項單一改動對生產代理程式的成本影響最大？為甚麼?**

<details>
<summary>答案</summary>

為模型選擇合適規模——使用仍能通過評估閘門的最小型模型。成本主要由 Token 數量決定，而符合品質標準的小型模型幾乎總比大型模型便宜。快取和路由能進一步降低成本，但選擇合適的基礎模型帶來的初始影響最大。
</details>

**8. 跨距屬性，例如 `customer.tier` 和 `routed.model` 在可觀測性中有甚麼作用?**

<details>
<summary>答案</summary>

它們能把原始追蹤資料轉化為可回答的業務問題。沒有屬性，你只會看到一大堆跨距；有了屬性，你便可以詢問「企業客戶是否過於頻繁地被路由至小型模型？」或「哪個模型處理最慢的要求？」屬性讓你按營運中重要的維度篩選遙測資料。
</details>

## 作業

以實驗課中的客戶支援代理程式為基礎，針對以下特定情境加以強化： **SaaS 公司的訂閱帳單支援代理程式.**

你的提交內容應包括：

1. <strong>將工具</strong> 換成與帳單相關的工具： `get_subscription_status`, `get_invoice`，以及 `issue_credit` (超過以下額度的抵免額 $50 須取得人工批准).
2. **新增三份 RAG 文件** 內容涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong> 至少涵蓋八個案例，其中至少兩個案例 <em>應該</em> 觸發人工批准流程，並確認評估閘門能正確判定通過或失敗。
4. <strong>新增一份成本報告</strong>: 代理程式執行十次混合查詢後，列印交由小型模型處理的查詢數量、交由大型模型處理的查詢數量，以及由快取提供的查詢數量。

撰寫一段簡短文字 (放在 Markdown 儲存格中) 說明你選擇了哪項模型路由規則，以及會如何使用真實流量驗證該規則。沒有唯一正確答案；評分會看你是否能有條理地把生產環境的考量整合起來。

## 總結

在本課中，你使用 Microsoft Foundry 將代理程式由原型推進至生產環境：

- 邁向生產環境，主要就是建構模型周邊的 <strong>營運骨架</strong> ——託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你了解了三種 <strong>部署模式</strong> ——由用戶端託管、Hosted Agents 和 Agent Workflows，以及各自適用的情況。
- 你走過了 <strong>代理程式生命週期</strong>, 其中離線 <strong>評估會作為發布閘門</strong> 而線上可觀測性則會把故障回饋至測試集。
- 你採用了 <strong>擴展策略</strong> ——無狀態設計、模型路由、快取和有界並行處理——並將其與 <strong>成本最佳化</strong>.
- 你整合了 <strong>企業控制措施</strong>: 包括 RBAC、人機協作批准，以及適用於生產環境的安全 MCP 整合。
- 你建構了一個 <strong>可投入生產環境的客戶支援代理程式</strong> 以可執行的程式碼整合了上述所有考量。

下一課將踏上相反的旅程：你不會把代理程式擴展至雲端，而是會將它們帶 <em>回</em> 單一開發人員電腦，並完全在本機執行。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概覽</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 準備好發布了嗎？

你已了解生產代理程式周邊的營運骨架：部署模式、評估閘門、可觀測性、成本控制和企業級保障措施。第 17 和第 18 課會繼續介紹本課程中的本機代理程式和代理程式安全。如想透過另一段完整的生產旅程，了解如何在同一個代理程式上整合這些實務，請參閱：

**[由零開始建構生產級 AI 代理程式](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 本課程按次序進行，並以一個範例為主： <strong>開發人員入職代理程式</strong>. 課程會帶領你讓該代理程式走過完整生命週期：

- <strong>設計</strong>, 然後 **使用 Microsoft Agent Framework** 建置。
- **在 Microsoft Foundry 中評估** 採用你在本課中使用的相同發布閘門概念。
- <strong>部署</strong> 為託管代理程式，並做好投入生產環境的準備：治理、記憶體、透過 MCP 提供的工具箱，以及 A2A。

本課程透過一個代理程式的完整生命週期，串連此處介紹的生產環境考量。

## 上一課

[建構電腦操作代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->