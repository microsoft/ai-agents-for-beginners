# 使用 Microsoft Foundry 部署可擴展的代理程式

![部署可擴展的代理程式](../../../translated_images/zh-MO/lesson-16-thumbnail.d78cace536bc5d50.webp)

在本課程之前的部分，你已建立可在手提電腦上、筆記本內執行的代理程式，並由 `az login` 和少量環境變數驅動。這正是學習的理想方式，但並不適合用來執行一個在凌晨 3 時仍有數千名客戶倚賴的代理程式。

本課程將探討如何跨越「在我的電腦上可行」與「在正式環境中可靠且經濟地運作」之間的差距。我們會透過 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 來填補這個差距，並建立一個具備工具、檢索、記憶、評估和監控功能的真正客戶支援代理程式。

## 簡介

本課程將涵蓋：

- 以下兩者之間的分別： <strong>原型代理程式</strong> 與 <strong>已部署的代理程式</strong>, 以及為何轉變主要關乎 <em>模型</em> 周邊的一切。
- <strong>代理程式的部署模式</strong> ：用戶端代管、服務代管 (代管代理程式)，以及工作流程協調。
- Microsoft Foundry 上的 <strong>代理程式生命週期</strong> ——建立、設定版本、部署、評估、觀察及退役。
- <strong>擴展策略</strong>: 模型路由、快取、並行處理及無狀態設計。
- <strong>可觀測性</strong> ：使用 OpenTelemetry 和 Foundry 追蹤。
- <strong>成本最佳化</strong> ：透過模型選擇、路由及評估關卡達成。
- <strong>企業考量</strong>: ：治理、人手審批，以及在正式環境中安全地執行 MCP 伺服器。

## 學習目標

完成本課程後，你將懂得如何：

- 為指定的代理程式工作負載選擇合適的部署模式。
- 將代理程式部署至 Microsoft Foundry Agent Service，以設定版本、治理及觀察。
- 為代理程式加入追蹤功能，並設定在每次發佈前執行的評估管線。
- 套用模型路由和快取，以在大規模運作時控制延遲和成本。
- 為高風險操作加入人手審批關卡，並以適合正式環境的方式整合 MCP 伺服器。

## 先決條件

本課程假設你已完成之前的課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理程式記憶](../13-agent-memory/README.md) (第 13 課) 和 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性與評估](../10-ai-agents-production/README.md) (第 10 課) ——本課程會直接在其基礎上繼續。

你還需要：

- 一個 **Azure 訂用帳戶** 以及一個 **Microsoft Foundry 專案** 其中至少部署了一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案中擁有 **Foundry 使用者** 角色。請按照 [課程設定及登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 及儲存庫中的套件 [`requirements.txt`](../../../requirements.txt).

整本筆記本只需一個部署和記憶體內的原則資料。如要嘗試兩個路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設定為同一個專案中的實際部署名稱。如要選用 Azure AI Search，請提供兩者： `AZURE_SEARCH_SERVICE_ENDPOINT` 以及唯讀查詢金鑰，並設定在 `AZURE_SEARCH_API_KEY`。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可檢索的 `content` 欄位中傳回該文字。筆記本會查詢索引，但不會建立或填入索引。

## 從原型邁向正式環境：實際上有何改變

原型代理程式和正式環境代理程式共用相同的核心循環——推理、呼叫工具、回應。改變的是圍繞這個循環的一切。模型大概只佔正式環境代理程式的 20%；其餘 80% 是營運架構。

| 考量項目 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>代管</strong> | 在你的筆記本中執行 | 以代管服務方式執行，設定版本並逐步推出 |
| <strong>身分識別</strong> | 你的 `az login` 權杖 | 具有範圍限制 RBAC 的受控識別 |
| <strong>狀態</strong> | 存於記憶體內，重新啟動後便會遺失 | 外部化 (對話串儲存區、記憶服務) |
| <strong>故障</strong> | 你會看到錯誤追蹤 | 重試、備援、死信及警示 |
| <strong>成本</strong> | 「只需幾仙」 | 按要求追蹤、路由、快取及設置預算 |
| <strong>品質</strong> | 你用肉眼檢查輸出 | 每次發佈前自動評估 |
| <strong>信任</strong> | 你批准每項操作 | 對高風險操作採用原則加人手介入 |

請記住這張表。以下每個部分都對應其中一列。

## 代理程式部署模式

你會使用以下三種模式，而且通常會組合使用。

選擇正式環境執行階段之前，請比較 [第 02 課中 Microsoft 代理程式類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選擇 Foundry prompt agent；如果需要自訂架構、狀態、中介軟體或多代理程式協調，則選擇 hosted agent。搭配 Microsoft Copilot harness 的 prompt agent (預覽版) 可加入受管理的多步驟檔案、工具和技能操作，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。Harness 是 prompt agent 的執行階段選擇，並非另一種代理程式類型。

### 1. 用戶端代管代理程式

代理程式物件位於 <em>你的</em> 應用程式程序內。你的程式碼會直接呼叫模型提供者；推理循環則在你的服務中執行。之前每一課都是採用這種方式。

- <strong>適用情況</strong> 你需要完全控制循環、自訂中介軟體，或要將代理程式嵌入現有後端。
- <strong>取捨</strong>: 你要自行負責擴展、狀態管理和復原能力。

### 2. 代管代理程式 (Foundry Agent Service)

將自訂代理程式程式碼和架構封裝在容器中。你的程式碼負責推理循環和協調；Foundry 則執行容器，並提供端點、身分識別、擴展和可觀測性。這與由 Foundry 同時負責協調的 prompt agent 不同。

- <strong>適用情況</strong> 你需要自訂架構、狀態、中介軟體或多代理程式協調，並由 Foundry 管理代管。
- <strong>取捨</strong>: 即使 Foundry 管理代管，你仍須維護代理程式邏輯和相依項目。

### 3. 代理程式工作流程

多個代理程式 (和工具) 會組合成一個具明確控制流程的圖表——包括循序步驟、分支、人手審批節點，以及可暫停和恢復的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能在部署規模上的應用。

- <strong>適用情況</strong> 單一任務涵蓋多個專門代理程式，或需要在流程中途進行審批。
- <strong>取捨</strong>: 組成部分較多；需要協調層級的可觀測性。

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

部署代理程式並非一次性的 `push`。這是一個循環，而且很像軟件發佈週期，因為它本來就是如此。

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

這個關鍵概念延續自 [第 10 課](../10-ai-agents-production/README.md): **離線評估是關卡，而非事後補做的工作.** 代理程式的新版本只有通過評估門檻才會發佈。線上可觀測性則會將真實環境中的故障回饋至離線測試集。這就是整個循環。

## 擴展策略

擴展代理程式與擴展無狀態 Web API 不同，因為每個要求都可能觸發多次昂貴的模型和工具呼叫。以下四種技巧可處理大部分負載。

**無狀態要求處理.** 不要在程序記憶體中保留個別使用者的狀態。將對話串儲存在 Foundry 對話串儲存區或記憶服務中，讓任何執行個體都能處理任何要求。這樣便能水平擴展——增加執行個體，而無須黏性工作階段。

**模型路由.** 並非每個要求都需要你最強大、 (最昂貴的) 模型。將意圖分類、簡短事實回答等簡單要求路由至小型快速模型，並保留大型模型來處理真正需要推理的工作。Foundry 的 **Model Router** 可以代你完成這項工作；你也可以自行實作簡單的分類器。你會在實驗中建立 DIY 版本。

**回應快取.** 許多支援查詢都大同小異 (「如何重設密碼？」)。將常見問題的答案加入快取，直接提供答案，完全毋須呼叫模型。即使快取命中率不高，也能有效降低成本和延遲。

**並行處理和背壓.** 模型提供者設有速率限制。限制並行處理量，採用指數退避重試，並妥善處理失敗 (排隊後回覆「我們正在處理」總比傳回 500 錯誤好).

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

看不見就無法營運。正如第 10 課所述，Microsoft Agent Framework 原生發出 **OpenTelemetry** 追蹤——每次模型呼叫、工具執行和協調步驟都會成為一個 span。在正式環境中，你可以將這些 span 匯出至 Microsoft Foundry (或任何與 OTel 相容的後端) 以便：

- 追蹤單一客戶投訴，涵蓋每次模型和工具呼叫，直至整個流程結束。
- 監察 p50/p95 延遲，以及一段時間內每個要求的成本。
- 在使用者 (或財務團隊) 察覺之前，便對錯誤率飆升和成本異常發出警示。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

例如 `customer.tier` 和 `routed.model` 這類屬性，能將大量追蹤資料轉化為可回答的問題 (「企業客戶是否太常被路由至小型模型？」).

## 成本最佳化

正式環境代理程式的成本主要由權杖用量決定。以下三個調節方向按影響力由高至低排列：

1. **選擇合適大小的模型.** 能通過評估關卡的小型模型，幾乎總比同樣能通過的大型模型便宜。使用評估來 <em>證明</em> 小型模型已足夠，而不是出於謹慎而預設使用最大的模型。
2. **按複雜度路由.** 如上所述，只有需要大型模型推理的要求才支付大型模型的費用。
3. **積極使用快取.** 最便宜的模型呼叫，就是不必發出的呼叫。

評估關卡和成本控制，是從兩個角度看待同一種做法：評估告訴你 <em>品質底線</em>, 而路由和快取則讓你盡量貼近該底線的 <em>成本</em> 。

## 企業部署考量

**治理.** 代管代理程式會沿用 Foundry 的 RBAC、內容安全和稽核記錄。為每個代理程式配置只具備所需最低權限的受控識別——對知識庫的唯讀存取權、對票務 API 的範圍限定存取權，不授予其他權限。

**人手介入.** 有些操作影響重大，不宜完全自動化——例如退款、刪除帳戶或轉交法律團隊處理。Microsoft Agent Framework 支援 <strong>需要審批的</strong> 工具：代理程式提出操作建議後，執行會暫停，由人員批准或拒絕，然後工作流程繼續。你在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這個基本做法；本課程會將其部署。

**在正式環境中使用 MCP.** [MCP](../11-agentic-protocols/README.md) 讓代理程式透過標準介面使用外部工具。在正式環境中，請將每個 MCP 伺服器視為不受信任的邊界：鎖定伺服器版本、使用具範圍限制的身分識別執行、驗證其輸出，並且絕不向其提供密碼或金鑰。MCP 伺服器是相依項目，而相依項目需要修補、稽核和速率限制。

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

這三張圖——開發、部署、執行階段——呈現同一個代理程式生命週期的三個階段。接下來的實驗會帶你逐步建立它。

## 實作實驗：可用於正式環境的客戶支援代理程式

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並逐步完成整個實驗。你將組合一個 **Contoso 客戶支援代理程式** ，並接通正式環境所需的各項功能：

1. <strong>工具呼叫</strong> ——查詢訂單狀態及建立支援服務單。
2. **RAG** ——從知識庫回答原則問題 (Azure AI Search；另設記憶體內備援，讓筆記本在沒有 Search 資源的情況下也能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶。
4. <strong>模型路由</strong> ——複雜度分類器會將每個要求路由至小型或大型模型。
5. <strong>回應快取</strong> ——重複問題會從快取中提供答案。
6. <strong>人手審批</strong> ——超過指定門檻的退款會暫停，等待人員簽核。
7. <strong>評估管線</strong> ——一小組離線測試會評分代理程式，並作為發佈關卡。
8. <strong>可觀測性</strong> ——在每個要求周圍加入 OpenTelemetry 追蹤。

### 逐步講解

筆記本經過安排，讓每項正式環境考量都各自包含在一個可獨立執行的部分中。核心是將路由和快取結合的要求處理器：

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

用來把關發佈的評估關卡如下：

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

請逐行閱讀——筆記本刻意將基本元件保持簡單，避免任何內容被藏在架構呼叫背後。

## 使用冒煙測試驗證已部署的代理程式

上述評估關卡會在 <em>離線</em> 狀態下對你的代理程式物件執行。將代理程式部署為代管代理程式後，你還需要多做一項更省成本的檢查： **已部署的端點是否確實有回應?**

「成功」部署只能證明控制平面接受了定義，並不能證明代理程式有回應。缺少相依項目、模型路由錯誤，或連線已過期，都可能令部署顯示為綠色，卻沒有任何回應。<strong>冒煙測試</strong>可在數秒內發現這些問題，並在每次部署時執行，無需承擔完整評估的成本。

此儲存庫提供一條即用的冒煙測試管線，建基於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含適用於 Contoso 支援代理程式的提示和斷言（有根據的政策解答、訂單查詢、切合主題，以及多輪對話中的脈絡連貫性）。其他課程代理程式的目錄也與它放在一起 — 請參閱 [`tests/README.md`](../tests/README.md)。
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 至代理程式的 Responses 端點；任何斷言未通過都會令工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

部署代理程式後，請在 **Actions** 索引標籤中執行此工作流程，並提供 Foundry 專案端點和代理程式名稱。聯合身分會呼叫端點，而不會修改代理程式：在代理程式上授予它 **Foundry Agent Consumer** 角色；如要測試多個代理程式，則在專案上授予此角色。可以把各層想像成一個金字塔：每次部署都執行冒煙測試（能否連線並回應？）、在提升版本前執行離線評估（是否足以發布？），而線上評估則持續執行（在實際環境中的表現如何？）。

## 知識測驗

在進入作業前，請測試一下你對內容的理解。

**1. 生產環境代理程式中，大約有多少部分是「模型」，其餘部分又是甚麼？**

<details>
<summary>答案</summary>

模型只是整個系統的一小部分 — 常見說法是約佔 20%。其餘部分是營運骨架：託管和版本管理、身分識別和 RBAC、外部化狀態、故障處理、成本追蹤、評估，以及人機互動控制。邁向生產環境，主要是建構推理迴圈<em>周邊</em>的一切。
</details>

**2. 甚麼情況下會選擇 Hosted Agent，而不是由用戶端託管的代理程式？**

<details>
<summary>答案</summary>

如果你想保留自己的架構和推理迴圈，同時由 Foundry 管理容器託管、端點、擴縮、身分識別和可觀測性，便應選擇託管代理程式。你仍須維護自己的程式碼和相依項目。如果程式碼必須留在自己的應用程式處理程序中，便選擇由用戶端託管；如果你也想讓 Foundry 負責協調，便選擇提示代理程式。
</details>

**3. 為甚麼可擴展的代理程式必須在其自身程序記憶體中保持無狀態？**

<details>
<summary>答案</summary>

這樣任何執行個體都能處理任何要求，從而在無需黏性工作階段的情況下進行水平擴展。每位使用者的對話狀態會外部化至對話串儲存區或記憶體服務。如果狀態存於程序記憶體中，重新啟動時便會遺失，也無法自由分配負載。
</details>

**4. 模型路由解決甚麼問題？它與評估有何關係？**

<details>
<summary>答案</summary>

路由會將簡單要求交由小型、低成本、快速的模型處理，並保留大型模型來處理真正需要推理的工作，從而控制延遲和成本。它與評估的關係在於，評估<em>證明</em>小型模型足以處理某類要求 — 未經評估的路由只是在猜測。
</details>

**5. 甚麼是「評估閘門」，它在生命週期中處於哪個位置？**

<details>
<summary>答案</summary>

評估閘門會針對新版本的代理程式執行離線測試集，並在通過率未達門檻時阻止部署。它位於生命週期中「版本化」和「部署」之間，將品質設為發布的先決條件，而不是發布後才檢查的事項。
</details>

**6. 為甚麼在生產環境中應將 MCP 伺服器視為不受信任的邊界？**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、使用具有限定範圍的身分識別執行它、驗證其輸出、限制其速率，並且絕不要向它暴露機密 — 採用與任何第三方相依項目相同的嚴謹做法。它的輸出會進入代理程式的推理流程，因此未經驗證便信任它會構成安全風險。
</details>

**7. 哪項單一變更通常對生產環境代理程式的成本影響最大？為甚麼？**

<details>
<summary>答案</summary>

調整模型大小 — 使用仍能通過評估閘門的最小模型。成本主要由 Token 數量決定，而達到品質標準的小型模型幾乎總是比大型模型便宜。快取和路由可以進一步降低成本，但選擇合適的基礎模型帶來的首要影響最大。
</details>

**8. `customer.tier` 和 `routed.model` 等 span 屬性在可觀測性方面有甚麼作用？**

<details>
<summary>答案</summary>

它們讓原始追蹤資料能回答業務問題。沒有屬性，你看到的只是一堆 span；有了屬性，你便可以詢問「企業客戶是否過於頻繁地被路由至小型模型？」或「哪個模型處理我們最慢的要求？」屬性讓你可以按照營運中重要的維度篩選遙測資料。
</details>

## 作業

將實驗課中的客戶支援代理程式加以強化，以適用於特定情境：**SaaS 公司的訂閱帳單支援代理程式。**

你的提交內容應包括：

1. <strong>替換工具</strong>，改用與帳單相關的工具：`get_subscription_status`、`get_invoice` 和 `issue_credit`（超過 $50 的退款額度須經人工核准）。
2. **新增三份 RAG 文件**，涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>將評估集擴充</strong>至至少八個案例，其中至少兩個案例<em>應</em>觸發人工核准流程，並確認你的評估閘門能正確通過或失敗。
4. <strong>新增一份成本報告</strong>：透過代理程式執行十個不同類型的查詢後，列出有多少查詢使用小型模型、有多少使用大型模型，以及有多少由快取提供。

撰寫一段簡短文字（放在 Markdown 儲存格中），說明你選擇了哪項模型路由規則，以及你會如何使用真實流量驗證該規則。沒有唯一正確答案 — 評核重點在於你能否有條理地串連各項生產環境考量。

## 摘要

在本課中，你使用 Microsoft Foundry 將代理程式從原型推進至生產環境：

- 進入生產環境，主要是建構模型周邊的<strong>營運骨架</strong> — 託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你學習了三種<strong>部署模式</strong> — 用戶端託管、Hosted Agents 和 Agent Workflows — 以及各自適用的情況。
- 你了解了<strong>代理程式生命週期</strong>，其中離線<strong>評估充當發布閘門</strong>，而線上可觀測性則將故障回饋至測試集。
- 你應用了<strong>擴展策略</strong> — 無狀態設計、模型路由、快取和有限並行 — 並將它們與<strong>成本最佳化</strong>連結起來。
- 你加入了<strong>企業控制措施</strong>：RBAC、人機互動核准，以及適用於生產環境的 MCP 整合。
- 你建立了<strong>可供生產環境使用的客戶支援代理程式</strong>，以可執行的程式碼將上述各項考量整合起來。

下一課將踏上相反的旅程：你不會將代理程式擴展至雲端，而是會將它們<em>縮小</em>至單一開發人員電腦上，並完全在本機執行。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概覽</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 上一課

[建立電腦操作代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->