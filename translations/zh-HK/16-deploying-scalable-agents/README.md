# 使用 Microsoft Foundry 部署可擴展代理

![部署可擴展代理](../../../translated_images/zh-HK/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，課程中建立的代理都在你的手提電腦上的 notebook 內運行，由 `az login` 及少量環境變數驅動。這正是學習的正確方式，但並不適合用來運行一個在凌晨三時仍有數以千計客戶依賴的代理。

本課探討「在我的電腦上可行」與「在正式環境中可靠且符合成本效益地運作」之間的差距。我們會使用 **Microsoft Foundry** 及 **Microsoft Foundry Agent Service**, 來彌合這個差距，並建立一個具備工具、檢索、記憶、評估及監控功能的真實客戶支援代理。

## 簡介

本課將涵蓋：

- 一個 <strong>原型代理</strong> 與一個 <strong>已部署代理</strong>, 的分別，以及為甚麼這個轉變主要涉及模型 <em>周邊</em> 的一切。
- <strong>部署模式</strong> ：用戶端託管、服務託管 (Hosted Agents)及工作流程編排。
- Microsoft Foundry 上的 <strong>代理生命週期</strong> ——建立、版本管理、部署、評估、觀察及退役。
- <strong>擴展策略</strong>: 模型路由、快取、並發及無狀態設計。
- <strong>可觀測性</strong> ：使用 OpenTelemetry 及 Foundry 追蹤。
- <strong>成本優化</strong> ：透過模型選擇、路由及評估關卡實現。
- <strong>企業考量</strong>: 管治、人工審批，以及在正式環境中安全運行 MCP 伺服器。

## 學習目標

完成本課後，你將懂得：

- 為指定的代理工作負載選擇合適的部署模式。
- 將代理部署至 Microsoft Foundry Agent Service，讓它具備版本管理、管治及可觀測性。
- 為代理加入追蹤功能，並接駁在每次發佈前運行的評估管線。
- 應用模型路由及快取，在大規模運作時控制延遲及成本。
- 為高風險操作加入人工審批關卡，並以適合正式環境的安全方式整合 MCP 伺服器。

## 先決條件

本課假設你已完成前面的課程，並熟悉：

- 使用以下框架建立代理： [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 及 [Agentic RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理記憶](../13-agent-memory/README.md) (第 13 課) 及 [代理協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性及評估](../10-ai-agents-production/README.md) (第 10 課) ——本課直接建基於其內容。

你亦需要：

- 一個 **Azure 訂閱** 及一個 **Microsoft Foundry 專案** ，其中至少已部署一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案中具有 **Foundry User** 角色。請參考 [課程設定及登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 及儲存庫中的套件 [`requirements.txt`](../../../requirements.txt).

整個 notebook 只需一個部署及記憶體內的政策資料。如要試用兩個路由層級，請將 `AZURE_AI_SMALL_MODEL` 及 `AZURE_AI_LARGE_MODEL` 設為同一專案中的實際部署名稱。如要選用 Azure AI Search，請同時提供 `AZURE_SEARCH_SERVICE_ENDPOINT` ，以及在以下位置提供唯讀查詢金鑰： `AZURE_SEARCH_API_KEY`。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的政策文字，並在可供擷取的 `content` 欄位中返回該文字。notebook 會查詢索引，但不會建立索引或填入資料。

## 從原型到正式環境：實際有甚麼改變

原型代理與正式環境代理共用相同的核心循環——推理、呼叫工具、回應。改變的是圍繞這個循環的一切。模型可能只佔正式環境代理的 20%；其餘 80% 是運作架構。

| 考量範疇 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管</strong> | 在你的 notebook 中運行 | 作為託管服務運行，並進行版本管理及推出 |
| <strong>身分</strong> | 你的 `az login` 權杖 | 具有限定範圍 RBAC 的受管理身分 |
| <strong>狀態</strong> | 保存在記憶體中，重新啟動後會遺失 | 外部化 (對話串存放區、記憶服務) |
| <strong>故障</strong> | 你會看到 traceback | 重試、後備方案、無法處理的訊息、警報 |
| <strong>成本</strong> | 「只是幾分錢」 | 按請求追蹤，並進行路由、快取及預算管理 |
| <strong>質素</strong> | 你憑目測檢查輸出 | 每次發佈前自動評估 |
| <strong>信任</strong> | 你批准每項操作 | 政策加人工介入處理高風險操作 |

請記住這個表格。以下每個章節都對應其中一行。

## 代理部署模式

你會用到三種模式，而且經常會結合使用。

選擇正式環境的運行時之前，先比較 [第 02 課的 Microsoft 代理類型一覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示及工具已足夠，請選擇 Foundry 提示代理；如果需要自己的框架、狀態、中介軟件或多代理編排，則選擇託管代理。使用 Microsoft Copilot harness 的提示代理 (預覽版) 會加入受管理的多步驟檔案、工具及技能操作，但 Microsoft 不建議將此預覽版用於正式環境工作負載。harness 是提示代理的運行時選項，並非獨立的代理類型。

### 1. 用戶端託管代理

代理物件存在於 <em>你的</em> 應用程式程序中。你的程式碼直接呼叫模型供應商；推理循環在你的服務中運行。之前每一課都是這樣做的。

- <strong>適用情況</strong> ：你需要完全控制循環、自訂中介軟件，或將代理嵌入現有後端。
- <strong>取捨</strong>: 你需要自行負責擴展、狀態及復原能力。

### 2. 託管代理 (Foundry Agent Service)

將你自己的代理程式碼及框架封裝在容器中。你的程式碼負責推理循環及編排；Foundry 運行容器，並提供端點、身分、擴展及可觀測性。這與提示代理不同，因為提示代理的編排也由 Foundry 負責。

- <strong>適用情況</strong> ：你需要自己的框架、狀態、中介軟件或多代理編排，同時由 Foundry 管理託管。
- <strong>取捨</strong>: 雖然 Foundry 管理託管，你仍需維護代理邏輯及相依項。

### 3. 代理工作流程

多個代理 (及工具) 會組合成具有明確控制流程的圖，包括順序步驟、分支、人工審批節點，以及可暫停和恢復的持久檢查點。這是將 Microsoft Agent Framework 的 **Workflows** 功能應用於部署規模。

- <strong>適用情況</strong> ：單一任務涉及多個專門代理，或中途需要審批步驟。
- <strong>取捨</strong>: 涉及更多組件；需要編排層級的可觀測性。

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

部署代理並非一次性的 `push`。它是一個循環，與軟件發佈週期十分相似，因為它本來就是軟件發佈週期。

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

沿用自 [第 10 課](../10-ai-agents-production/README.md): **的關鍵概念是：離線評估是關卡，而非事後補救.** 代理的新版本必須達到你的評估門檻才可發佈。線上可觀測性則會將真實世界的故障回饋至離線測試集。這就是整個循環。

## 擴展策略

擴展代理不同於擴展無狀態網絡 API，因為每個請求都可能觸發多次成本高昂的模型及工具呼叫。四種技巧可應付大部分需求。

**無狀態請求處理.** 不要在程序記憶體中保存個別用戶的狀態。將對話串持久儲存在 Foundry 對話串存放區或記憶服務中，讓任何實例都能處理任何請求。這樣便可水平擴展——增加實例，無需黏性工作階段。

**模型路由.** 並非每個請求都需要你能力最強 (亦是最昂貴) 的模型。將簡單請求——例如意圖分類、簡短事實性回答——路由至小型快速模型，只在真正需要推理時才使用大型模型。Foundry 的 **Model Router** 可為你完成這項工作，你亦可以自行實作輕量分類器。你會在實驗中建立自行實作的版本。

**回應快取.** 許多支援查詢幾乎完全相同 (「如何重設密碼？」)。將常見問題的答案快取，直接提供答案而無需呼叫模型。即使快取命中率不高，也能顯著降低成本及延遲。

**並發及反壓.** 模型供應商設有速率限制。限制並發數、使用指數退避重試，並在失敗時妥善處理 (排隊中的「我們正在處理」回應比 500 錯誤好).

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

無法觀察的東西便無法營運。如第 10 課所述，Microsoft Agent Framework 原生輸出 **OpenTelemetry** 追蹤資料——每次模型呼叫、工具調用及編排步驟都會成為一個 span。在正式環境中，你會將這些 span 匯出至 Microsoft Foundry (或任何相容 OTel 的後端) ，以便：

- 端到端追蹤單一客戶投訴所涉及的每次模型及工具呼叫。
- 持續監察 p50/p95 延遲及每個請求的成本。
- 在用戶 (或財務團隊) 察覺之前，針對錯誤率飆升及成本異常發出警報。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

例如 `customer.tier` 及 `routed.model` 等屬性，能將大量追蹤資料轉化為可解答的問題 (「企業客戶的請求是否太頻繁地被路由至小型模型？」).

## 成本優化

正式環境代理的成本主要來自 token。以下三個手段按影響程度排序：

1. **選擇合適大小的模型.** 通過評估關卡的小型模型，幾乎總是比同樣通過評估的大型模型便宜。利用評估 <em>證明</em> 小型模型已足夠，而不是出於謹慎便預設使用最大的模型。
2. **按複雜度路由.** 如上所述——只為需要大型模型推理能力的請求支付大型模型的費用。
3. **積極使用快取.** 最便宜的模型呼叫，就是根本不需要進行的呼叫。

評估關卡及成本控制是從兩個角度看同一項工作：評估告訴你 <em>質素下限</em>, ，而路由及快取則盡量讓你接近該下限所需的 <em>成本</em> 。

## 企業部署考量

**管治.** Hosted Agents 繼承 Foundry 的 RBAC、內容安全及稽核日誌。為每個代理提供受管理身分，並只授予所需的最低權限——對知識庫的唯讀存取權、限定範圍的工單 API 存取權，不多給任何權限。

**人工介入.** 某些操作的後果太重大，不宜直接自動執行——例如退款、刪除帳戶或轉交法律團隊。Microsoft Agent Framework 支援 <strong>需要審批的</strong> 工具：代理提出操作、執行暫停、由人工批准或拒絕，然後工作流程恢復。你已在以下課程看過這個基本機制： [第 6 課](../06-building-trustworthy-agents/README.md)；這裏你會將它部署。

**正式環境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 讓你的代理透過標準介面使用外部工具。在正式環境中，應將每個 MCP 伺服器視為不受信任的邊界：鎖定伺服器版本、以限定權限的身分運行、驗證其輸出，並且絕不向它暴露機密。MCP 伺服器是一項相依項，而相依項需要修補、稽核及限制速率。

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

這三張圖——開發、部署、運行時——展示了同一個代理生命週期中的三個階段。接下來的實驗會逐步引導你建立它。

## 動手實驗：可用於正式環境的客戶支援代理

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並由頭到尾完成。你會組建一個 **Contoso 客戶支援代理** ，並整合所有正式環境所需功能：

1. <strong>工具呼叫</strong> ——查詢訂單狀態及建立支援工單。
2. **RAG** ——根據知識庫回答政策問題 (使用 Azure AI Search，並以記憶體內資料作後備，讓 notebook 在沒有 Search 資源時也能運行).
3. <strong>記憶</strong> ——在對話的多個回合中記住客戶。
4. <strong>模型路由</strong> ——複雜度分類器將每個請求路由至小型或大型模型。
5. <strong>回應快取</strong> ——從快取提供重複問題的答案。
6. <strong>人工審批</strong> ——超過門檻的退款會暫停，等待人工簽核。
7. <strong>評估管線</strong> ——使用小型離線測試集為代理評分，並作為發佈關卡。
8. <strong>可觀測性</strong> ——對每個請求進行 OpenTelemetry 追蹤。

### 逐步講解

notebook 的組織方式是讓每項正式環境功能都成為獨立、可運行的部分。其核心是結合路由及快取的請求處理器：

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

請閱讀每一行——notebook 刻意保持基本構件簡潔，確保沒有任何東西隱藏在框架呼叫背後。

## 使用冒煙測試驗證已部署的代理

上述評估關卡會 <em>離線</em> 針對你的代理物件運行。代理部署為 Hosted Agent 後，你還需要一項成本更低的檢查： **已部署的端點是否真的有回應?**

「成功」部署只證明控制平面已接受定義 — 並不代表代理程式有回應。缺少相依項目、模型路由錯誤，或連線已過期，都可能令部署顯示為綠色，卻沒有任何回應。<strong>冒煙測試</strong>可在數秒內找出這些問題，並在每次部署時執行，無須承擔完整評估的成本。

此儲存庫提供以 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action 建置、可立即使用的冒煙測試管道：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含適用於 Contoso 支援代理程式的提示和判斷條件（以政策為依據的解答、訂單查詢、保持切題，以及多輪對話的連續性）。其他課程代理程式的目錄亦存放於其旁 — 請參閱 [`tests/README.md`](../tests/README.md)。
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 至代理程式的 Responses 端點；任何判斷條件未能通過，都會令工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

部署代理程式後，從 **Actions** 索引標籤執行此工作流程，並提供 Foundry 專案端點和代理程式名稱。聯合身分識別會呼叫端點，而不會修改代理程式：授予它代理程式上的 **Foundry Agent Consumer** 角色，或授予專案上的此角色以測試多個代理程式。可以把不同層次想像成一個金字塔：每次部署都會執行冒煙測試（能否連線並取得回應？），推廣前會執行離線評估（是否已達到可發佈的品質？），而線上評估則會持續執行（在實際環境中的表現如何？）。

## 知識測驗

在進入作業前，先測試一下你對內容的理解。

**1. 生產環境代理程式中，「模型」大約佔多少比例？其餘部分是甚麼？**

<details>
<summary>答案</summary>

模型只佔整個系統的一小部分 — 常見說法是大約 20%。其餘部分是營運骨架：託管和版本管理、身分識別和 RBAC、外部化狀態、故障處理、成本追蹤、評估，以及有人參與的控制機制。邁向生產環境，主要是建構推理迴圈<em>周邊</em>的所有部分。
</details>

**2. 甚麼情況下你會選擇 Hosted Agent，而不是由用戶端託管的代理程式？**

<details>
<summary>答案</summary>

如果你想保留自己的架構和推理迴圈，同時由 Foundry 管理容器託管、端點、擴展、身分識別和可觀測性，就應選擇 Hosted Agent。你仍須維護自己的程式碼和相依項目。如果程式碼需要留在自己的應用程式處理程序中，就選擇由用戶端託管的代理程式；如果你希望 Foundry 也負責協調，就選擇提示代理程式。
</details>

**3. 為甚麼可擴展的代理程式必須在自己的處理程序記憶體中保持無狀態？**

<details>
<summary>答案</summary>

這樣任何執行個體都可以處理任何要求，從而無須固定工作階段即可水平擴展。每位使用者的對話狀態會外部化至執行緒儲存區或記憶體服務。如果狀態儲存在處理程序記憶體中，重新啟動時就會遺失，也無法自由分配負載。
</details>

**4. 模型路由解決甚麼問題？它與評估有甚麼關係？**

<details>
<summary>答案</summary>

路由會將簡單要求交給小型、低成本、快速的模型，並保留大型模型處理真正需要推理的要求，從而控制延遲和成本。它與評估有關，因為評估能<em>證明</em>小型模型足以處理某類要求 — 未經評估的路由只是在猜測。
</details>

**5. 甚麼是「評估閘門」，它在生命週期中的哪個位置？**

<details>
<summary>答案</summary>

評估閘門會使用離線測試集測試新版本的代理程式，並在通過率未達門檻時阻止部署。它位於生命週期中「版本管理」和「部署」之間，令品質成為發佈的先決條件，而不是發佈後才檢查的事項。
</details>

**6. 為甚麼在生產環境中，應將 MCP 伺服器視為不受信任的邊界？**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、使用具有限定範圍的身分識別執行、驗證其輸出、限制其速率，並絕不向它暴露機密 — 這與處理任何第三方相依項目時所採取的做法相同。它的輸出會流入代理程式的推理流程，因此未經驗證便信任它會構成安全風險。
</details>

**7. 哪一項單一變更通常對生產環境代理程式的成本影響最大？為甚麼？**

<details>
<summary>答案</summary>

為模型選擇合適的規模 — 使用能通過評估閘門的最小型模型。成本主要由 token 數量決定，而達到品質要求的小型模型幾乎總是比大型模型便宜。快取和路由能進一步降低成本，但選擇合適的基礎模型帶來的第一階影響最大。
</details>

**8. `customer.tier` 和 `routed.model` 等跨度屬性在可觀測性中有甚麼作用？**

<details>
<summary>答案</summary>

它們可將原始追蹤資料轉化為能回答業務問題的資料。沒有屬性，你只會看到一整面跨度資料；有了屬性，你便可以查詢「企業客戶是否過於頻繁地被路由至小型模型？」或「哪個模型處理最慢的要求？」屬性讓你能按營運中重要的維度篩選遙測資料。
</details>

## 作業

將實驗室中的客戶支援代理程式，強化以支援一個特定情境：**SaaS 公司的訂閱帳單支援代理程式。**

你的提交內容應包括：

1. <strong>替換工具</strong>，改用與帳單相關的工具：`get_subscription_status`、`get_invoice` 和 `issue_credit`（超過 $50 的抵免額須經人工批准）。
2. **新增三份 RAG 文件**，涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong>，至少包含八個案例，其中至少兩個<em>應該</em>觸發人工批准流程，並確認評估閘門能正確通過或失敗。
4. <strong>新增一份成本報告</strong>：透過代理程式執行十個不同類型的查詢後，列印有多少個查詢交由小型模型處理、有多少個交由大型模型處理，以及有多少個由快取提供。

撰寫一段簡短文字（置於 Markdown 儲存格），說明你選擇了哪項模型路由規則，以及你會如何使用真實流量驗證它。沒有唯一正確答案 — 評估重點是你能否有條理地串連各項生產環境考量。

## 摘要

在本課程中，你使用 Microsoft Foundry 將代理程式從原型推進至生產環境：

- 邁向生產環境的重點，主要是圍繞模型建立的<strong>營運骨架</strong> — 託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你學習了三種<strong>部署模式</strong> — 由用戶端託管、Hosted Agents 和 Agent Workflows，以及各自適用的情況。
- 你了解了<strong>代理程式生命週期</strong>，其中離線<strong>評估作為發佈閘門</strong>，而線上可觀測性則會將故障回饋至測試集。
- 你應用了<strong>擴展策略</strong> — 無狀態設計、模型路由、快取和有界並行處理 — 並將其與<strong>成本最佳化</strong>連結起來。
- 你加入了<strong>企業控制機制</strong>：RBAC、有人參與的批准流程，以及適用於生產環境的 MCP 整合。
- 你建置了一個<strong>可供生產環境使用的客戶支援代理程式</strong>，以可執行的程式碼將所有這些考量串連起來。

下一課程將帶你踏上相反的旅程：你不會將代理程式擴展至雲端，而是會把它們<em>縮小</em>至單一開發人員的電腦上，並完全在本機執行。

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

[建置電腦操作代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->