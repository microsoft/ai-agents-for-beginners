# 使用 Microsoft Foundry 部署可擴展代理

![部署可擴展代理](../../../translated_images/zh-HK/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，在課程中你已建立可在手提電腦或 Notebook 內執行，並由 `az login` 和少量環境變數驅動的代理。這正是學習的最佳方式，但並不適合用來執行一個每天凌晨 3 時仍有數千名客戶依賴的代理。

本課程探討「在我的電腦上能運作」與「在正式環境中可靠且經濟地運作」之間的差距。我們會使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 來填補這個差距，方法是建立一個具備工具、檢索、記憶、評估和監控功能的實際客戶支援代理。

## 簡介

本課程涵蓋：

- 以下兩者之間的差異： <strong>原型代理</strong> 和 <strong>已部署代理</strong>, 以及為何兩者之間的轉變，主要關乎 <em>模型</em> 周邊的一切。
- <strong>代理部署模式</strong> ：用戶端託管、服務託管 (託管代理)，以及工作流程編排。
- Microsoft Foundry 上的 <strong>代理生命週期</strong> ——建立、建立版本、部署、評估、觀察、退役。
- <strong>擴展策略</strong>: 模型路由、快取、並行處理和無狀態設計。
- <strong>可觀測性</strong> 與 OpenTelemetry 和 Foundry 追蹤。
- <strong>成本最佳化</strong> 透過模型選擇、路由和評估閘門達成。
- <strong>企業考量</strong>: 治理、人手審批，以及在正式環境中安全執行 MCP 伺服器。

## 學習目標

完成本課程後，你將了解如何：

- 為指定的代理工作負載選擇合適的部署模式。
- 將代理部署至 Microsoft Foundry Agent Service，讓它具備版本管理、受治理和可觀測性。
- 為代理加入追蹤檢測，並設定每次發佈前執行的評估管線。
- 應用模型路由和快取，在大規模運作時控制延遲和成本。
- 為高風險動作加入人手審批閘門，並以符合正式環境安全要求的方式整合 MCP 伺服器。

## 先決條件

本課程假設你已完成之前的課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理記憶](../13-agent-memory/README.md) (第 13 課) 和 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性和評估](../10-ai-agents-production/README.md) (第 10 課) ——本課程會直接以此為基礎。

你亦需要：

- 一個 **Azure 訂用帳戶** 和一個 **Microsoft Foundry 專案** 其中至少已部署一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案中擁有 **Foundry User** 角色。請按照 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 和存放庫中的套件 [`requirements.txt`](../../../requirements.txt).

整個 Notebook 只需一個部署和記憶體內的原則資料。如要試用兩個路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設為同一專案中的實際部署名稱。如要選用 Azure AI Search，請提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 和唯讀查詢金鑰，並填入 `AZURE_SEARCH_API_KEY`。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可檢索的 `content` 欄位中傳回文字。Notebook 會查詢索引，但不會建立或填入索引資料。

## 從原型邁向正式環境：實際上有哪些改變

原型代理和正式環境代理共用相同的核心迴圈——推理、呼叫工具、回應。改變的是包圍該迴圈的一切。模型或許只佔正式環境代理的 20%；其餘 80% 是營運骨架。

| 考量事項 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管方式</strong> | 在你的 Notebook 中執行 | 以託管服務形式執行，具備版本管理並逐步推出 |
| <strong>身分識別</strong> | 你的 `az login` 權杖 | 具備範圍限制 RBAC 的受控識別 |
| <strong>狀態</strong> | 儲存在記憶體中，重新啟動後便會遺失 | 外置 (對話串儲存區、記憶體服務) |
| <strong>故障</strong> | 你會看到錯誤追蹤 | 重試、備援、死信和警示 |
| <strong>成本</strong> | 「只需幾仙」 | 按要求追蹤、路由、快取和設定預算 |
| <strong>品質</strong> | 你用肉眼檢查輸出 | 每次發佈前自動評估 |
| <strong>信任</strong> | 你會批准每個動作 | 對高風險動作採用原則管控和人手介入 |

請記住這張表。以下每個部分都對應其中一列。

## 代理部署模式

你會使用三種模式，而且通常會互相配合。

選擇正式環境執行階段前，請先比較 [第 02 課的 Microsoft 代理類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。若模型、指示和工具已足夠，請選擇 Foundry 提示代理；若你需要自己的框架、狀態、中介軟件或多代理編排，則選擇託管代理。搭配 Microsoft Copilot harness 的提示代理 (預覽版) 會加入受控的多步驟檔案、工具和技能操作，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。Harness 是提示代理的一種執行階段選擇，並非獨立的代理類型。

### 1. 用戶端託管代理

代理物件會在 <em>你的</em> 應用程式程序內執行。你的程式碼會直接呼叫模型提供者；推理迴圈則在你的服務中執行。之前每一課採用的都是這種方式。

- <strong>適用情況</strong> 你需要完全控制迴圈、自訂中介軟件，或要將代理嵌入現有後端。
- <strong>取捨</strong>: 你需要自行負責擴展、狀態和復原能力。

### 2. 託管代理 (Foundry Agent Service)

將你自己的代理程式碼和框架封裝在容器中。你的程式碼負責推理迴圈和編排；Foundry 則執行容器，並提供端點、身分識別、擴展和可觀測性。這與提示代理不同，因為提示代理的編排也由 Foundry 負責。

- <strong>適用情況</strong> 你需要自己的框架、狀態、中介軟件或多代理編排，並由 Foundry 管理託管。
- <strong>取捨</strong>: 即使 Foundry 管理託管，你仍須維護代理邏輯和相依項。

### 3. 代理工作流程

多個代理 (和工具) 組合成具備明確控制流程的圖——包括循序步驟、分支、人手審批節點，以及可暫停和恢復的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能在部署規模上的應用。

- <strong>適用情況</strong> 單一工作跨越多個專門代理，或需要在中途加入審批步驟。
- <strong>取捨</strong>: 涉及更多組件；需要具備編排層級的可觀測性。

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

部署代理並非一次性的 `push`。它是一個循環，而且很像軟件發佈週期，因為它本來就是如此。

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

承接 [第 10 課](../10-ai-agents-production/README.md): **的關鍵概念：離線評估是閘門，而非事後補做的工作.** 新代理版本只有通過你的評估門檻才會發佈。線上可觀測性隨後會將真實世界的故障帶回離線測試集。這就是整個循環。

## 擴展策略

擴展代理與擴展無狀態 Web API 不同，因為每個要求都可能觸發多次昂貴的模型和工具呼叫。以下四種技巧可應付大部分負載。

**無狀態要求處理.** 不要在程序記憶體中保留個別使用者的狀態。將對話串持久化至 Foundry 對話串儲存區或記憶體服務，讓任何執行個體都能處理任何要求。這樣才能水平擴展——增加執行個體，無須維持黏性工作階段。

**模型路由.** 並非每個要求都需要你能力最強、 (成本最高的) 模型。將簡單要求——意圖分類、簡短的事實性回答——路由至小型快速模型，並保留大型模型處理真正需要推理的要求。Foundry 的 **Model Router** 可以替你完成這項工作，你也可以自行實作輕量分類器。你會在實習中建立 DIY 版本。

**回應快取.** 許多支援查詢都大同小異， (例如「如何重設密碼？」)。將常見問題的答案快取，無須呼叫模型即可提供答案。即使快取命中率不高，也能有效降低成本和延遲。

**並行處理和背壓.** 模型提供者設有速率限制。限制並行數量、使用指數退避重試，並在故障時妥善處理 (排隊回覆「我們正在處理」總比回傳 500 錯誤好).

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

無法看見的事物，就無法營運。正如第 10 課所述，Microsoft Agent Framework 原生輸出 **OpenTelemetry** 追蹤——每次模型呼叫、工具調用和編排步驟都會成為一個 span。在正式環境中，你可以將這些 span 匯出至 Microsoft Foundry (或任何相容 OTel 的後端) 以便：

- 端對端追蹤單一客戶投訴，涵蓋每次模型和工具呼叫。
- 監察 p50/延遲、p95 延遲和每次要求的成本變化。
- 在錯誤率飆升和成本異常影響使用者 (或財務團隊) 之前發出警示。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

例如 `customer.tier` 和 `routed.model` 等屬性，可將大量追蹤資料轉化為可解答的問題： (「企業客戶是否經常被路由至小型模型？」).

## 成本最佳化

正式環境代理的成本主要來自權杖。以下三種槓桿按影響力排序：

1. **選擇合適大小的模型.** 能通過評估閘門的小型模型，幾乎總比同樣能通過的大型模型便宜。請透過評估 <em>證明</em> 小型模型已足夠，而非出於謹慎便預設使用最大的模型。
2. **按複雜程度路由.** 如上所述，只有需要大型模型推理的要求才支付大型模型價格。
3. **積極快取.** 最便宜的模型呼叫，就是你完全不需要進行的呼叫。

評估閘門和成本控制是同一套做法的兩個面向：評估會告訴你 <em>品質下限</em>, 路由和快取則會讓你盡可能貼近該下限，同時將 <em>成本</em> 降至最低。

## 企業部署考量

**治理.** 託管代理會沿用 Foundry 的 RBAC、內容安全和稽核記錄。為每個代理指派一個具備所需最低權限的受控識別——對知識庫的唯讀存取權、對票務 API 的範圍限定存取權，除此之外一概不給。

**人手介入.** 有些動作影響重大，不宜完全自動化——例如退款、刪除帳戶或轉介法律團隊。Microsoft Agent Framework 支援 <strong>需要審批的</strong> 工具：代理提出動作後會暫停執行，由人手批准或拒絕，然後工作流程才會恢復。你在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這個基本功能；現在要將它部署。

**正式環境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 讓你的代理透過標準介面使用外部工具。在正式環境中，請將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、使用範圍限定的身分識別執行、驗證輸出，並絕不向其公開機密。MCP 伺服器是相依項，而相依項需要修補、稽核和速率限制。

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

這三張圖——開發、部署、執行階段——呈現的是代理生命週期中的三個階段。接下來的實習會帶你逐步建立它。

## 實作實習：可供正式環境使用的客戶支援代理

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並由頭到尾完成實習。你將組裝一個 **Contoso 客戶支援代理** ，並接入所有正式環境所需的功能：

1. <strong>工具呼叫</strong> ——查詢訂單狀態及開立支援票務。
2. **RAG** ——從知識庫回答原則問題 (Azure AI Search，並提供記憶體內備援，讓 Notebook 無須 Search 資源也能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶資料。
4. <strong>模型路由</strong> ——複雜度分類器會將每個要求路由至小型或大型模型。
5. <strong>回應快取</strong> ——重複問題會由快取提供答案。
6. <strong>人手審批</strong> ——超過門檻的退款會暫停，等待人手簽核。
7. <strong>評估管線</strong> ——小型離線測試集會為代理評分，並作為發佈閘門。
8. <strong>可觀測性</strong> ——在每個要求周邊加入 OpenTelemetry 追蹤。

### 逐步講解

Notebook 經過編排，讓每項正式環境功能都各自位於獨立且可執行的部分。核心是結合路由和快取的要求處理常式：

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

用來把關發佈的評估閘門如下：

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

請逐行閱讀——Notebook 刻意將基本功能維持精簡，確保沒有任何內容被框架呼叫隱藏。

## 使用冒煙測試驗證已部署代理

上方的評估閘門會在你的代理物件上 <em>離線</em> 執行。代理以託管代理形式部署後，你還需要多做一項成本更低的檢查： **已部署的端點是否真的有回應？?**

部署「成功」只證明控制平面接受了定義，並不代表代理程式有回應。缺少依賴項、模型路由錯誤或連線過期，都可能令部署狀態顯示為綠色，但沒有任何回應。一次 <strong>冒煙測試</strong> 可在幾秒內偵測到問題，並在每次部署時執行，無需進行完整評估所需的成本。

此儲存庫提供一條即用型冒煙測試管道，建基於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含 Contoso 支援代理程式的提示和斷言 (涵蓋有根據的政策解答、訂單查詢、切題作答，以及多輪對話中的連貫性)。其他課程代理程式的目錄亦放在旁邊 — 請參閱 [`tests/README.md`](../tests/README.md).
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 至代理程式的 Responses 端點；任何斷言未通過都會令工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

代理程式部署後，從 **Actions** 索引標籤執行一次，並提供 Foundry 專案端點和代理程式名稱。聯邦身分識別可呼叫端點而不會修改代理程式：請在代理程式上授予 **Foundry Agent Consumer** 角色，或在專案上授予此角色，以測試多個代理程式。可以將各層想像成一個金字塔：冒煙測試會 (檢查服務是否可連線及有回應？) 每次部署時執行；離線評估會 (檢查是否已達到可發布的品質？) 在推廣前執行；而線上評估則會 (檢查實際使用時的表現如何？) 並持續執行。

## 知識測驗

開始作業前，先測試你對內容的理解。

**1. 生產環境中的代理程式大約有多少部分是「模型」，其餘部分又是甚麼?**

<details>
<summary>答案</summary>

模型只佔系統的一小部分 — 常見說法是大約 20%。其餘部分是營運骨架：託管和版本管理、身分識別與 RBAC、外部化狀態、故障處理、成本追蹤、評估，以及人機協作控制。邁向生產環境，主要是建構推理循環 <em>周邊的</em> 所有部分。
</details>

**2. 甚麼時候應選擇 Hosted Agent，而非由用戶端託管的代理程式?**

<details>
<summary>答案</summary>

如果你想保留自己的框架和推理循環，同時由 Foundry 管理容器託管、端點、擴展、身分識別和可觀測性，就應選擇託管代理程式。你仍須維護自己的程式碼和依賴項。如果程式碼必須留在你自己的應用程式程序中，則選擇由用戶端託管；如果你希望 Foundry 也負責協調流程，則選擇提示代理程式。
</details>

**3. 為甚麼可擴展的代理程式必須在自己的程序記憶體中保持無狀態?**

<details>
<summary>答案</summary>

這樣任何執行個體都可以處理任何請求，從而無需黏性工作階段也能水平擴展。每位使用者的對話狀態會外部化至對話串儲存庫或記憶體服務。如果狀態存放在程序記憶體中，重新啟動時就會遺失，也無法自由分配負載。
</details>

**4. 模型路由解決甚麼問題？它與評估有甚麼關係?**

<details>
<summary>答案</summary>

路由會將簡單請求傳送至小型、低成本、快速的模型，並將大型模型保留給真正需要推理的情況，以控制延遲和成本。它與評估的關係在於，評估可以 <em>證明</em> 小型模型足以處理某一類請求 — 未經評估便進行路由，只是在猜測。
</details>

**5. 甚麼是「評估閘門」，它在生命週期中的哪個位置?**

<details>
<summary>答案</summary>

評估閘門會針對新版本的代理程式執行離線測試集，並在通過率未達門檻時阻止部署。它位於生命週期中「版本」和「部署」之間，令品質成為發布的先決條件，而不是發布後才檢查的項目。
</details>

**6. 為甚麼在生產環境中應將 MCP 伺服器視為不受信任的邊界?**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部依賴項。你應固定其版本、使用範圍受限的身分識別執行、驗證其輸出、限制其速率，而且絕不可向它公開秘密 — 對任何第三方依賴項都應採取同樣嚴謹的做法。它的輸出會進入代理程式的推理流程，因此未經驗證便信任它會構成安全風險。
</details>

**7. 哪一項單一變更通常對生產環境代理程式的成本影響最大？原因是甚麼?**

<details>
<summary>答案</summary>

為模型選擇合適的規模 — 使用仍能通過評估閘門的最小模型。成本主要由 token 數量決定，而符合品質標準的小型模型幾乎總是比大型模型便宜。快取和路由可以進一步降低成本，但選擇合適的基礎模型帶來的首要影響最大。
</details>

**8. 等跨度屬性 `customer.tier` 和 `routed.model` 在可觀測性方面有甚麼作用?**

<details>
<summary>答案</summary>

它們可將原始追蹤資料轉化為能回答的業務問題。沒有屬性時，你只會看到一大堆跨度；有了屬性，你就可以查問「企業客戶是否過於頻繁地被路由至小型模型？」或「哪個模型處理最慢的請求？」屬性讓你可以按營運中重要的維度篩選遙測資料。
</details>

## 作業

以實驗課中的客戶支援代理程式為基礎，針對以下情境加強其功能： **SaaS 公司的訂閱帳單支援代理程式.**

你的提交內容應包括：

1. <strong>替換工具</strong> 改用與帳單相關的工具： `get_subscription_status`, `get_invoice`，以及 `issue_credit` (超過 $50 的退款額需經人工核准).
2. **新增三份 RAG 文件** 涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong> 至最少八個案例，其中最少兩個案例 <em>應該</em> 觸發人工核准流程，並確認評估閘門能正確判定通過或失敗。
4. <strong>新增一份成本報告</strong>: 代理程式執行十個混合查詢後，列出有多少查詢使用小型模型、有多少使用大型模型，以及有多少由快取提供。

撰寫一段簡短文字 (放在 Markdown 儲存格中) 說明你選擇了哪項模型路由規則，以及會如何使用實際流量驗證該規則。答案沒有唯一標準 — 評分會看你是否能將各項生產環境考量連貫地整合在一起。

## 摘要

本課程中，你使用 Microsoft Foundry 將代理程式從原型推進至生產環境：

- 邁向生產環境，主要是建構模型周邊的 <strong>營運骨架</strong> — 託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你學習了三種 <strong>部署模式</strong> — 用戶端託管、Hosted Agents 和 Agent Workflows — 以及各自適用的情況。
- 你走過了 <strong>代理程式生命週期</strong>, ，其中離線 <strong>評估會作為發布閘門</strong> ，而線上可觀測性則會將故障回饋至測試集。
- 你採用了 <strong>擴展策略</strong> — 無狀態設計、模型路由、快取和有界並行 — 並將它們與 <strong>成本最佳化</strong>.
- 你整合了 <strong>企業級控制措施</strong>: ：RBAC、人機協作核准，以及適用於生產環境的 MCP 整合。
- 你建構了一個 <strong>可供生產環境使用的客戶支援代理程式</strong> ，以可執行的程式碼將以上所有考量整合在一起。

下一課程將走一條相反的路：你不會將代理程式擴展至雲端，而是會把它們帶 <em>回</em> 單一開發人員電腦上，並完全在本機執行。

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

你已了解生產環境代理程式周邊的營運骨架：部署模式、評估閘門、可觀測性、成本控制和企業級保障措施。第 17 和第 18 課將繼續探討本課程的本機代理程式和代理程式安全。如要了解另一段獨立、端到端的生產環境旅程，看看如何將這些實務整合至同一個代理程式，請參閱：

**[由零開始打造生產級 AI 代理程式](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 課程按照次序進行，並以一個範例為主： <strong>開發人員入職代理程式</strong>. 課程會帶你走過該代理程式的完整生命週期：

- <strong>設計</strong>, 然後 **使用 Microsoft Agent Framework** 進行建構。
- **在 Microsoft Foundry 中進行評估** ，採用你在本課程中使用過的相同發布閘門概念。
- <strong>部署</strong> 為託管代理程式，並為生產環境作好準備：治理、記憶體、透過 MCP 使用的工具箱，以及 A2A。

本課程透過一個代理程式的完整生命週期，串連此處涵蓋的各項生產環境考量。

## 上一課

[建構電腦使用代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->