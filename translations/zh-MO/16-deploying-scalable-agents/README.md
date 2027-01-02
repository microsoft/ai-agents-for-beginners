# 使用 Microsoft Foundry 部署可擴展的代理程式

![部署可擴展的代理程式](../../../translated_images/zh-MO/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，在本課程中，你已建立可在筆記型電腦上執行、在筆記本內運作，並由 `az login` 以及少量環境變數驅動的代理程式。這正是學習的正確方式，但並不適合用來執行一個在凌晨 3 時仍有數以千計客戶依賴的代理程式。

本課程探討「在我的電腦上可運作」與「在正式環境中可靠且經濟地運作」之間的差距。我們會使用 **Microsoft Foundry** 及 **Microsoft Foundry Agent Service**, 來彌合這個差距，並建立一個具備工具、檢索、記憶、評估和監控功能的實際客戶支援代理程式。

## 簡介

本課程將涵蓋：

- 以下兩者之間的差異： <strong>原型代理程式</strong> 與 <strong>已部署的代理程式</strong>, 以及為何轉變主要涉及模型 <em>周邊</em> 的一切。
- <strong>代理程式的部署模式</strong> ：用戶端託管、服務託管 (託管代理程式)以及工作流程協調。
- Microsoft Foundry 上的 <strong>代理程式生命週期</strong> ——建立、版本管理、部署、評估、觀察、退役。
- <strong>擴展策略</strong>: 模型路由、快取、並行處理和無狀態設計。
- <strong>可觀測性</strong> ：使用 OpenTelemetry 和 Foundry 追蹤。
- <strong>成本最佳化</strong> ：透過模型選擇、路由和評估閘門實現。
- <strong>企業考量</strong>: ：治理、人為核准，以及在正式環境中安全地執行 MCP 伺服器。

## 學習目標

完成本課程後，你將了解如何：

- 為指定的代理程式工作負載選擇合適的部署模式。
- 將代理程式部署至 Microsoft Foundry Agent Service，以便進行版本管理、治理和觀察。
- 為代理程式加入追蹤功能，並連接一條在每次發佈前執行的評估管道。
- 應用模型路由和快取，在大規模運作時控制延遲和成本。
- 為高風險操作加入人為核准閘門，並以適合正式環境安全要求的方式整合 MCP 伺服器。

## 先決條件

本課程假設你已完成較早前的課程，並熟悉以下內容：

- 使用以下項目建立代理程式： [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 及 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理程式記憶](../13-agent-memory/README.md) (第 13 課) 及 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性與評估](../10-ai-agents-production/README.md) (第 10 課) ——本課程直接以此為基礎。

你還需要：

- 一個 **Azure 訂用帳戶** 及一個 **Microsoft Foundry 專案** 其中至少有一個已部署的聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並且在專案中具有 **Foundry User** 角色。請依照 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 及儲存庫中的套件 [`requirements.txt`](../../../requirements.txt).

整本筆記本只需一個部署和記憶體內的原則資料。如要嘗試兩個路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設為同一專案中的實際部署名稱，例如 `gpt-6-luna` 作為較小的層級，而 `gpt-5-mini` 作為較大的層級。選擇前請查看 [Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。如要選用 Azure AI Search，請提供兩者： `AZURE_SEARCH_SERVICE_ENDPOINT` 以及位於 `AZURE_SEARCH_API_KEY`的唯讀查詢金鑰。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可檢索的 `content` 欄位中傳回文字。筆記本會查詢索引，但不會建立或填入索引。

## 從原型邁向正式環境：實際有哪些改變

原型代理程式和正式環境代理程式共用相同的核心循環——推理、呼叫工具、回應。改變的是圍繞此循環的一切。模型大概只佔正式環境代理程式的 20%；其餘 80% 是營運骨架。

| 考量項目 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管</strong> | 在筆記本中執行 | 以託管服務形式執行，並進行版本管理和逐步推出 |
| <strong>身分識別</strong> | 你的 `az login` 權杖 | 具有受限 RBAC 權限的受控識別 |
| <strong>狀態</strong> | 儲存在記憶體中，重新啟動後便會遺失 | 外部化 (執行緒儲存區、記憶體服務) |
| <strong>故障</strong> | 你會看到堆疊追蹤 | 重試、備援、死信佇列、警示 |
| <strong>成本</strong> | 「只需幾分錢」 | 按要求追蹤、路由、快取和預算管理 |
| <strong>品質</strong> | 你自行檢視輸出 | 每次發佈前自動評估 |
| <strong>信任</strong> | 你核准每項操作 | 風險操作採用原則 + 人在迴圈 |

請記住此表。以下每個章節都對應其中一列。

## 代理程式部署模式

你會使用三種模式，而且通常會組合使用。

在選擇正式環境執行階段之前，請比較 [第 02 課中的 Microsoft 代理程式類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選擇 Foundry 提示代理程式；如果需要自己的框架、狀態、中介軟件或多代理程式協調，則選擇託管代理程式。搭配 Microsoft Copilot harness 的提示代理程式 (預覽版) 可新增受控的多步驟檔案、工具和技能作業，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。Harness 是提示代理程式的執行階段選擇，而不是獨立的代理程式類型。

### 1. 用戶端託管代理程式

代理程式物件位於 <em>你的</em> 應用程式程序內。你的程式碼會直接呼叫模型提供者；推理循環則在你的服務中執行。之前的每一課都是採用這種方式。

- <strong>適用情況</strong> 你需要完全控制循環、自訂中介軟件，或要將代理程式嵌入現有後端。
- <strong>取捨</strong>: 你必須自行負責擴展、狀態管理和復原能力。

### 2. 託管代理程式 (Foundry Agent Service)

將自己的代理程式程式碼和框架封裝在容器中。你的程式碼負責推理循環和協調；Foundry 則執行容器，並提供端點、身分識別、擴展和可觀測性。這與提示代理程式不同，因為提示代理程式的協調工作亦由 Foundry 負責。

- <strong>適用情況</strong> 你需要自己的框架、狀態、中介軟件或多代理程式協調，並由 Foundry 管理託管。
- <strong>取捨</strong>: 即使 Foundry 管理託管，你仍須維護代理程式邏輯和相依項目。

### 3. 代理程式工作流程

多個代理程式 (和工具) 會組合成具有明確控制流程的圖表——包括循序步驟、分支、人為核准節點，以及可暫停和恢復的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能在部署規模上的應用。

- <strong>適用情況</strong> 單一工作跨越多個專門代理程式，或需要在中途加入核准步驟。
- <strong>取捨</strong>: 涉及更多組件；需要協調層級的可觀測性。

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

部署代理程式並非一次性的 `push`操作，而是一個循環。它很像軟件發佈週期，因為本質上它就是如此。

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

從以下課程延續而來的核心概念： [第 10 課](../10-ai-agents-production/README.md): **離線評估是閘門，而不是事後補救.** 除非新版代理程式通過你的評估門檻，否則不會發佈。線上可觀測性接着會將實際故障回饋至離線測試集。這就是整個循環。

## 擴展策略

代理程式的擴展方式有別於無狀態 Web API，因為每個要求都可能觸發多次成本高昂的模型和工具呼叫。以下四種技巧可應付大部分負載。

**無狀態要求處理.** 不要在程序記憶體中保留任何個別使用者的狀態。將對話執行緒保存在 Foundry 執行緒儲存區或記憶體服務中，讓任何執行個體都能處理任何要求。這樣便能水平擴展——增加執行個體，無需固定工作階段。

**模型路由.** 並非每個要求都需要你能力最強 (且成本最高的) 模型。將意圖分類、簡短事實答案等簡單要求路由至小型快速模型，並將大型模型保留給真正需要推理的情況。Foundry 的 **Model Router** 可代你處理這項工作，你也可以自行實作輕量分類器。你會在實驗中建立 DIY 版本。

**回應快取.** 許多支援查詢都十分相似 (「如何重設密碼？」)。將常見問題的答案快取起來，直接提供而不必呼叫模型。即使快取命中率普通，也能有效降低成本和延遲。

**並行處理和背壓.** 模型提供者設有速率限制。請限制並行處理數量、採用指數退避方式重試，並以適當方式處理失敗； (排入佇列並回覆「我們正在處理」總比傳回 500 錯誤好).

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

無法觀察的系統，就無法營運。正如第 10 課所述，Microsoft Agent Framework 原生發出 **OpenTelemetry** 追蹤——每次模型呼叫、工具調用和協調步驟都會成為一個 span。在正式環境中，你可以將這些 span 匯出至 Microsoft Foundry (或任何相容 OTel 的後端) 以便：

- 端對端追蹤單一客戶投訴，涵蓋每次模型和工具呼叫。
- 監察 p50/p95 延遲和每個要求的成本變化。
- 在錯誤率飆升或成本出現異常時發出警示，趕在使用者 (或財務團隊) 察覺之前。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

像 `customer.tier` 和 `routed.model` 這類屬性，可將一大堆追蹤資料轉化為可解答的問題 (「企業客戶是否過於頻繁地被路由至小型模型？」).

## 成本最佳化

正式環境代理程式的成本主要由權杖數量決定。以下三個槓桿按影響力排序：

1. **選擇合適大小的模型.** 只要能通過評估閘門，小型模型幾乎總是比同樣能通過的大型模型便宜。運用評估來 <em>證明</em> 小型模型已足夠勝任，而不是因為謹慎就預設使用最大的模型。
2. **按複雜程度路由.** 如上所述——只對需要大型模型推理的要求支付大型模型的價格。
3. **積極快取.** 最便宜的模型呼叫，就是你完全不需要進行的呼叫。

評估閘門和成本控制，其實是從兩個角度看待同一項工作：評估會告訴你 <em>品質底線</em>, 路由和快取則會盡量讓成本貼近這條底線 <em>成本</em> 。

## 企業部署考量

**治理.** 託管代理程式會沿用 Foundry 的 RBAC、內容安全和稽核記錄。為每個代理程式指派只具備所需最低權限的受控識別——對知識庫的唯讀存取權、對票務 API 的限定存取權，不多不少。

**人在迴圈.** 有些操作的後果重大，不應完全自動化——例如發出退款、刪除帳戶或轉交法律團隊處理。Microsoft Agent Framework 支援 <strong>需要核准的</strong> 工具：代理程式提出操作後會暫停執行，由人員核准或拒絕，然後工作流程恢復。你已在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這項基本功能；現在要將其部署。

**正式環境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 讓代理程式透過標準介面使用外部工具。在正式環境中，應將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、使用具有限定權限的識別執行、驗證輸出，並且絕不向其暴露機密。MCP 伺服器是相依項目，而相依項目需要修補、稽核和速率限制。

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

這三張圖——開發、部署、執行階段——呈現的是同一個代理程式在生命週期不同階段的樣貌。接下來的實驗將逐步帶你建立它。

## 實作實驗：可供正式環境使用的客戶支援代理程式

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並由頭到尾完成操作。你將組建一個 **Contoso 客戶支援代理程式** ，並整合所有正式環境所需的考量：

1. <strong>工具呼叫</strong> ——查詢訂單狀態並開啟支援票務。
2. **RAG** ——從知識庫回答原則問題 (Azure AI Search，並提供記憶體內備用方案，讓筆記本無需 Search 資源也能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶資料。
4. <strong>模型路由</strong> ——複雜度分類器會將每個要求路由至小型或大型模型。
5. <strong>回應快取</strong> ——重複問題會從快取中提供答案。
6. <strong>人為核准</strong> ——每次退款都會暫停以等待決定，而超過門檻的退款則會交由人員簽核。
7. <strong>評估管道</strong> ——小型離線測試集會為代理程式評分，並作為發佈閘門。
8. <strong>可觀測性</strong> ——在每個要求周圍加入 OpenTelemetry 追蹤。

### 操作指南

筆記本經過整理，讓每項正式環境考量都位於獨立且可執行的章節中。其核心是路由加快取的要求處理器：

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

保護發佈流程的評估閘門如下所示：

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

請逐行閱讀——筆記本刻意將基本功能保持精簡，確保沒有任何內容隱藏在框架呼叫背後。

## 使用 Smoke Tests 驗證已部署的 Agent

上文的評估閘門會 <em>離線</em> 對你的 Agent 物件執行。將 Agent 部署為 Hosted Agent 後，還需要多做一項成本更低的檢查： **已部署的端點是否確實有回應?**

部署「成功」只代表控制平面接受了定義，並不能證明 Agent 有回應。缺少相依項目、模型路由錯誤或連線過期，都可能令部署顯示為綠色，卻沒有任何回應。 **Smoke Test** 可在數秒內偵測到這些情況，並在每次部署時執行，無須承擔完整評估的成本。

此儲存庫提供現成可用的 Smoke Test Pipeline，建基於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含 Contoso 支援 Agent 的提示詞和斷言 (有政策依據的回答、訂單查詢、保持切題，以及多輪對話的連續性)。其他課程 Agent 的 Catalog 也放在旁邊 — 請參閱 [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示詞 POST 到 Agent 的 Responses 端點；只要有任何斷言未通過，工作便會失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

在 Agent 部署完成後，從 **Actions** 分頁執行，並提供 Foundry 專案端點和 Agent 名稱。聯合身分會呼叫端點，而不會修改 Agent：授予它 **Foundry Agent Consumer** 角色（授予 Agent 或專案即可測試多個 Agent）。可以把各層想成一個金字塔：Smoke Test (能否連線並回應？) 每次部署時執行；離線評估 (品質是否足以發布？) 在升級前執行；線上評估 (在實際環境中表現如何？) 則會持續執行。

## 知識檢查

開始作業前，先測試你對內容的理解。

**1. 生產環境中的 Agent 大約有多少部分是「模型」？其餘部分是甚麼？?**

<details>
<summary>答案</summary>

模型只是系統的一小部分 — 通常有人指出約佔 20%。其餘部分是運作骨架：主機託管和版本管理、身分識別與 RBAC、外置狀態、故障處理、成本追蹤、評估，以及人機協作控制。邁向正式上線，主要是要建構推理循環 <em>周邊</em> 的所有部分。
</details>

**2. 甚麼情況下應選擇 Hosted Agent，而非由用戶端託管的 Agent？?**

<details>
<summary>答案</summary>

如果你想保留自己的框架和推理循環，同時由 Foundry 管理容器主機託管、端點、擴縮、身分識別和可觀測性，就應選擇 Hosted Agent。你仍須維護自己的程式碼和相依項目。如果程式碼必須留在自己的應用程式程序中，則選擇由用戶端託管；如果想由 Foundry 同時負責協調，則選擇提示詞 Agent。
</details>

**3. 為甚麼可擴縮的 Agent 必須在自身程序記憶體中保持無狀態？?**

<details>
<summary>答案</summary>

這樣任何執行個體都能處理任何要求，從而毋須黏性工作階段也能水平擴縮。每位使用者的對話狀態會外置到執行緒儲存庫或記憶體服務。如果狀態留在程序記憶體中，重新啟動時便會遺失，而且無法自由分配負載。
</details>

**4. 模型路由解決甚麼問題？它與評估有甚麼關係？?**

<details>
<summary>答案</summary>

路由會把簡單要求交給小型、低成本、快速的模型，並保留大型模型來處理真正需要推理的要求，以控制延遲和成本。它與評估有關，因為評估能 <em>證明</em> 小型模型足以處理某一類要求 — 未經評估便進行路由，就只是在猜測。
</details>

**5. 甚麼是「評估閘門」？它在生命週期中的哪個位置？?**

<details>
<summary>答案</summary>

評估閘門會對新版 Agent 執行離線測試集，只有通過率達到門檻才允許部署。它位於生命週期中的「版本」與「部署」之間，讓品質成為發布的先決條件，而不是發布後才檢查。
</details>

**6. 為甚麼在正式環境中應把 MCP 伺服器視為不受信任的邊界？?**

<details>
<summary>答案</summary>

因為它是 Agent 會呼叫的外部相依項目。你應固定其版本、以具有限定權限的身分執行、驗證其輸出、限制其呼叫頻率，並絕不向它公開機密 — 對任何第三方相依項目都應採取同樣的嚴謹做法。它的輸出會進入 Agent 的推理流程，因此未經驗證便信任它會構成安全風險。
</details>

**7. 哪一項單一改動通常對正式環境中的 Agent 成本影響最大？為甚麼？?**

<details>
<summary>答案</summary>

為模型選擇合適規模 — 使用仍能通過評估閘門的最小型模型。成本主要由 Token 數量主導，而符合品質標準的小型模型幾乎總是比大型模型便宜。快取和路由可以進一步降低成本，但選擇合適的基礎模型，帶來的初始影響最大。
</details>

**8. Span 屬性，例如 `customer.tier` 和 `routed.model` 在可觀測性中有甚麼作用？?**

<details>
<summary>答案</summary>

它們能把原始追蹤資料轉化為可回答的業務問題。沒有屬性時，你只會看到一大堆 Span；有了屬性，就可以查問「企業客戶是否過於頻繁地被路由到小型模型？」或「哪個模型處理最慢的要求？」屬性讓你按營運中重要的維度切分遙測資料。
</details>

## 作業

取用實驗室中的客戶支援 Agent，並針對以下特定情境加強它： **SaaS 公司的訂閱帳單支援 Agent.**

你的提交內容應包括：

1. <strong>替換工具</strong> 改用與帳單相關的工具： `get_subscription_status`, `get_invoice`，以及 `issue_credit` (超過 50 個的額度 $須經人工批准).
2. **新增三份 RAG 文件** 內容涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong> 至少加入八個案例，其中至少兩個案例 <em>應</em> 觸發人工批准流程，並確認評估閘門能正確判定通過或失敗。
4. <strong>新增一份成本報告</strong>: 讓 Agent 執行十個混合查詢後，列出有多少個查詢交由小型模型處理、大型模型處理，以及由快取提供。

撰寫一小段文字 (放在 Markdown 儲存格中) 說明你選擇了哪項模型路由規則，以及會如何利用真實流量驗證它。沒有唯一正確答案 — 評估重點是你能否把各項正式環境需求有條理地串連起來。

## 摘要

在本課中，你運用 Microsoft Foundry 將 Agent 從原型推進至正式環境：

- 邁向正式環境，主要是建構模型周邊的 <strong>運作骨架</strong> — 主機託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你學習了三種 <strong>部署模式</strong> — 用戶端託管、Hosted Agents 和 Agent Workflows — 以及各自適用的情況。
- 你了解了 **Agent 生命週期**, 其中離線 <strong>評估會作為發布閘門</strong> 而線上可觀測性則會把故障回饋到測試集中。
- 你運用了 <strong>擴縮策略</strong> — 無狀態設計、模型路由、快取和有界並行 — 並將其與 <strong>成本最佳化</strong>.
- 連結起來。你加入了 <strong>企業級控制</strong>: 包括 RBAC、人機協作批准，以及適用於正式環境的 MCP 整合。
- 你建構了一個 **可用於正式環境的客戶支援 Agent** 以可執行的程式碼串連上述所有需求。

下一課會走上相反的路線：你不會把 Agent 擴展至雲端，而是會把它們帶回 <em>本機</em> 開發者電腦，並完全在本機執行。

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

你已了解正式環境 Agent 的運作骨架：部署模式、評估閘門、可觀測性、成本控制和企業級防護。第 17 和 18 課會繼續介紹本機 Agent 和 Agent 安全性。如想循另一條獨立、端對端的正式環境實踐路線，將這些做法整合到單一 Agent 中，請參閱：

**[從零開始打造正式環境 AI Agent](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 這套課程按順序進行，並以一個範例為主： **開發者入職引導 Agent**. 課程會帶你走過該 Agent 的完整生命週期：

- <strong>設計</strong>, 然後 **使用 Microsoft Agent Framework 建構。** 在 Microsoft Foundry 中
- <strong>進行評估</strong> 採用你在本課使用的相同發布閘門概念。
- <strong>部署</strong> 為 Hosted Agent，並讓它做好正式上線準備：治理、記憶體、透過 MCP 建立的工具箱，以及 A2A。

本課程以單一 Agent 的完整生命週期，串連此處介紹的各項正式環境需求。

## 上一課

[建構電腦操作 Agent (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI Agent](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->