# 使用 Microsoft Foundry 部署可擴充的代理

![部署可擴充的代理](../../../translated_images/zh-TW/lesson-16-thumbnail.d78cace536bc5d50.webp)

在課程進行到目前為止，你已建立可在筆電上、筆記本內執行的代理，並由 `az login` 和少數環境變數驅動。這正是正確的學習方式，但並不適合用來執行一個凌晨 3 點仍有數千名客戶仰賴的代理。

本課將探討「在我的電腦上能跑」與「在正式環境中可靠且經濟地運作」之間的落差。我們會使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 來彌補這個落差，並打造一個具備工具、檢索、記憶、評估和監控功能的真實客戶支援代理。

## 簡介

本課將涵蓋：

- 「 <strong>原型代理</strong> 」與「 <strong>已部署代理</strong>, 」之間的差異，以及為什麼轉換過程主要關乎模型 <em>周遭</em> 的一切。
- <strong>代理的部署模式</strong> ：由用戶端代管、由服務代管 (託管式代理)，以及由工作流程協調。
- Microsoft Foundry 上的 <strong>代理生命週期</strong> ——建立、建立版本、部署、評估、觀察、淘汰。
- <strong>擴充策略</strong>: 包括模型路由、快取、並行處理和無狀態設計。
- <strong>可觀測性</strong> 搭配 OpenTelemetry 和 Foundry 追蹤。
- <strong>成本最佳化</strong> 透過模型選擇、路由和評估閘門達成。
- <strong>企業考量</strong>: 包括治理、人工核准，以及在正式環境中安全執行 MCP 伺服器。

## 學習目標

完成本課後，你將了解如何：

- 為指定的代理工作負載選擇合適的部署模式。
- 將代理部署至 Microsoft Foundry Agent Service，讓代理具備版本管理、治理和可觀測性。
- 為代理加入追蹤檢測，並設定在每次發行前執行的評估管線。
- 套用模型路由和快取，在大規模運作時控制延遲和成本。
- 為高風險動作加入人工核准閘門，並以符合正式環境安全要求的方式整合 MCP 伺服器。

## 先備條件

本課假設你已完成前面的課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理記憶](../13-agent-memory/README.md) (第 13 課) 和 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀測性與評估](../10-ai-agents-production/README.md) (第 10 課) ——本課會直接延續這些內容。

你還需要：

- 一個 **Azure 訂用帳戶** 以及一個 **Microsoft Foundry 專案** 其中至少部署了一個聊天模型。
- Azure **CLI** 已登入專案所在的目錄，並具有專案中的 **Foundry 使用者** 角色。請依照 [課程設定與登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 以上版本，以及存放庫中的套件 [`requirements.txt`](../../../requirements.txt).

整本筆記本只需要一個部署和記憶體內的原則資料。若要試用兩種路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設為同一個專案中的實際部署名稱。若要選用 Azure AI Search，請提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及唯讀查詢金鑰，並填入 `AZURE_SEARCH_API_KEY`。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可擷取的 `content` 欄位中傳回內容。筆記本會查詢索引，不會建立或填入索引資料。

## 從原型邁向正式環境：實際會有哪些變化

原型代理和正式環境中的代理共用相同的核心迴圈——推理、呼叫工具、回應。改變的是包圍這個迴圈的一切。模型大概只佔正式環境代理的 20%；其餘 80% 則是營運所需的骨架。

| 考量面向 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管方式</strong> | 在筆記本中執行 | 以託管服務執行，並進行版本管理與逐步推出 |
| <strong>身分識別</strong> | 你的 `az login` 權杖 | 具備範圍限定 RBAC 的受控識別 |
| <strong>狀態</strong> | 儲存在記憶體中，重新啟動後就會遺失 | 外部化 (執行緒存放區、記憶體服務) |
| <strong>失敗處理</strong> | 你會看到追蹤回溯 | 重試、備援、死信佇列、警示 |
| <strong>成本</strong> | 「只要幾分錢」 | 逐筆請求追蹤、路由、快取、預算控管 |
| <strong>品質</strong> | 你自行檢視輸出 | 每次發行前自動評估 |
| <strong>信任</strong> | 你核准每個動作 | 對高風險動作採用原則控管及人工介入 |

請記住這張表。下方每個章節都會對應到其中一列。

## 代理部署模式

你會使用三種模式，通常會將它們組合使用。

選擇正式環境的執行環境前，請先比較 [第 02 課的 Microsoft 代理類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選擇 Foundry 提示代理；如果需要自有架構、狀態、中介軟體或多代理協調，則選擇託管式代理。搭配 Microsoft Copilot 執行架構的提示代理 (預覽版) 可加入受控的多步驟檔案、工具和技能作業，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。執行架構是提示代理的一種執行環境選擇，不是獨立的代理類型。

### 1. 用戶端代管的代理

代理物件位於 <em>你的</em> 應用程式處理程序中。你的程式碼會直接呼叫模型提供者；推理迴圈則在你的服務中執行。先前每一課都是採用這種方式。

- <strong>適用情況</strong> 你需要完全掌控迴圈、使用自訂中介軟體，或要將代理嵌入現有的後端中。
- <strong>取捨</strong>: 你必須自行負責擴充、狀態管理和復原能力。

### 2. 託管式代理 (Foundry Agent Service)

將自有代理程式碼和架構封裝在容器中。你的程式碼負責推理迴圈和協調；Foundry 則負責執行容器，並提供端點、身分識別、擴充和可觀測性。這與提示代理不同，因為提示代理的協調也由 Foundry 負責。

- <strong>適用情況</strong> 你需要自有架構、狀態、中介軟體或多代理協調，同時由 Foundry 管理託管服務。
- <strong>取捨</strong>: 即使 Foundry 管理託管服務，你仍須維護代理邏輯和相依項目。

### 3. 代理工作流程

多個代理 (和工具) 會組合成具有明確控制流程的圖形——包含循序步驟、分支、人工核准節點，以及可暫停和恢復的持久檢查點。這是 Microsoft Agent Framework 的 <strong>工作流程</strong> 功能，並套用於部署規模。

- <strong>適用情況</strong> 單一工作橫跨數個專業代理，或需要在中途加入核准步驟。
- <strong>取捨</strong>: 組件較多；需要具備協調層級的可觀測性。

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

部署代理不是一次性的 `push`。這是一個循環，與軟體發行週期非常相似，因為它本來就是軟體發行週期。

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

延續 [第 10 課](../10-ai-agents-production/README.md): **的核心概念：離線評估是閘門，不是事後才考慮的項目.** 代理的新版本必須通過你的評估門檻才會發行。接著，線上可觀測性會將真實世界中的失敗案例回饋至離線測試集。這就是完整的循環。

## 擴充策略

擴充代理與擴充無狀態 Web API 不同，因為每個請求都可能觸發多次昂貴的模型和工具呼叫。以下四種技術可解決大部分負載。

**無狀態請求處理.** 不要在程序記憶體中保留任何個別使用者的狀態。將對話執行緒儲存在 Foundry 執行緒存放區或記憶體服務中，讓任何執行個體都能處理任何請求。這樣才能水平擴充——增加執行個體，無須固定工作階段。

**模型路由.** 並非每個請求都需要能力最強、 (價格也最貴的) 模型。將意圖分類、簡短事實解答等簡單請求路由至小型快速模型，並將大型模型留給真正需要推理的情況。Foundry 的 **Model Router** 可以代為處理，也可以自行實作輕量級分類器。你會在實驗中打造自製版本。

**回應快取.** 許多支援查詢都大同小異 (「我要如何重設密碼？」)。將常見問題的答案加入快取，不必呼叫模型就能直接回覆。即使快取命中率不高，也能大幅降低成本和延遲。

**並行處理與背壓.** 模型提供者有速率限制。請限制並行數、使用指數退避重試，並以妥善方式處理失敗 (排入佇列後回覆「我們正在處理」總比傳回 500 錯誤好).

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

看不見就無法營運。如第 10 課所述，Microsoft Agent Framework 原生發出 **OpenTelemetry** 追蹤——每次模型呼叫、工具叫用和協調步驟都會成為一個 span。在正式環境中，你可以將這些 span 匯出至 Microsoft Foundry (或任何相容 OTel 的後端) 以便：

- 端對端追蹤單一客戶申訴涉及的每次模型和工具呼叫。
- 監看 p50/p95 延遲和每筆請求的成本變化。
- 在錯誤率飆升和成本異常時發出警示，趕在使用者 (或財務團隊) 察覺之前。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

像 `customer.tier` 和 `routed.model` 這類屬性，能將滿是追蹤資料的畫面轉化為可回答的問題 (「企業客戶是否太常被路由至小型模型？」).

## 成本最佳化

正式環境中代理的成本主要來自權杖。以下三項槓桿依影響程度排序：

1. **選擇合適規模的模型.** 能通過評估閘門的小型模型，幾乎總是比同樣能通過的大型模型便宜。使用評估來 <em>證明</em> 小型模型已足敷使用，而不是因為謹慎就預設使用最大的模型。
2. **依複雜度進行路由.** 如上所述——只有需要大型模型推理的請求，才支付大型模型的費用。
3. **積極使用快取.** 最便宜的模型呼叫，就是根本不需要進行的呼叫。

評估閘門和成本控管是同一套方法的兩種觀點：評估能告訴你 <em>品質下限</em>, 路由和快取則能讓成本盡可能接近這個下限，並控制在 <em>成本</em> 可承受的範圍內。

## 企業部署考量

**治理.** 託管式代理會沿用 Foundry 的 RBAC、內容安全和稽核記錄。為每個代理指派具有最低必要權限的受控識別——對知識庫的唯讀存取權、對票務 API 的範圍限定存取權，除此之外不授予其他權限。

**人工介入.** 有些動作的影響太重大，不適合完全自動化——例如退款、刪除帳戶、升級至法務團隊處理。Microsoft Agent Framework 支援 <strong>需要核准</strong> 的工具：代理提出動作後暫停執行，由人工核准或拒絕，然後恢復工作流程。你已在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這項基本功能；在此則會將它部署出去。

**在正式環境中使用 MCP.** [MCP](../11-agentic-protocols/README.md) 讓代理透過標準介面使用外部工具。在正式環境中，請將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、以範圍限定的身分識別執行、驗證輸出，並且絕不向伺服器公開祕密。MCP 伺服器是相依項目，而相依項目需要修補、稽核並設定速率限制。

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

這三張圖——開發、部署、執行階段——呈現的是同一個代理生命週期中的三個階段。接下來的實驗會帶你一步步打造這個代理。

## 實作實驗：可投入正式環境的客戶支援代理

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並從頭到尾完成操作。你將打造一個具備各項正式環境考量的 **Contoso 客戶支援代理** ：

1. <strong>工具呼叫</strong> ——查詢訂單狀態並建立支援票證。
2. **RAG** ——從知識庫回答原則相關問題 (使用 Azure AI Search，並提供記憶體內備援，讓筆記本即使沒有 Search 資源也能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶資訊。
4. <strong>模型路由</strong> ——複雜度分類器會將每個請求路由至小型或大型模型。
5. <strong>回應快取</strong> ——從快取提供重複問題的答案。
6. <strong>人工核准</strong> ——超過門檻的退款會暫停，等待人工核准。
7. <strong>評估管線</strong> ——使用小型離線測試集為代理評分，並作為發行閘門。
8. <strong>可觀測性</strong> ——以 OpenTelemetry 追蹤每個請求。

### 操作說明

筆記本經過編排，讓每項正式環境考量都各自成為可獨立執行的章節。核心是結合路由與快取的請求處理常式：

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

請逐行閱讀——筆記本刻意讓基本功能保持精簡，避免任何內容隱藏在架構呼叫背後。

## 使用冒煙測試驗證已部署的代理

上述評估閘門會對你的代理物件進行 <em>離線</em> 測試。代理部署為託管式代理後，你還需要多做一項成本更低的檢查： **已部署的端點是否確實有回應?**

「成功」部署只能證明控制平面接受了定義 — 並不能證明代理程式會回應。缺少相依項目、模型路由錯誤或連線過期，都可能讓部署顯示綠燈，卻沒有任何回應。<strong>冒煙測試</strong>能在幾秒內偵測到這些問題，並在每次部署時執行，無須付出完整評估的成本。

此存放庫提供一套可直接使用的冒煙測試管線，建置於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- <strong>目錄</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含 Contoso 支援代理程式的提示和斷言（以政策為依據的回答、訂單查詢、保持話題相關，以及多輪對話的脈絡延續）。其他課程代理程式的目錄也放在同一處 — 請參閱 [`tests/README.md`](../tests/README.md)。
- <strong>工作流程</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 至代理程式的 Responses 端點；任何斷言未通過，都會使工作失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

部署代理程式後，從 **Actions** 索引標籤執行此流程，並提供 Foundry 專案端點和代理程式名稱。聯合身分會呼叫端點，不會修改代理程式：授予它代理程式的 **Foundry Agent Consumer** 角色，或授予專案的此角色以測試多個代理程式。可以把各層想成一座金字塔：冒煙測試（端點可連線且有回應嗎？）在每次部署時執行，離線評估（品質足以發布嗎？）在升級前執行，而線上評估（實際運作表現如何？）則持續執行。

## 知識檢核

在進入作業之前，先測試你對內容的理解。

**1. 在正式環境的代理程式中，「模型」大約占多少？其餘部分是什麼？**

<details>
<summary>答案</summary>

模型只占系統的一小部分 — 常見說法約為 20%。其餘的是運作架構：託管與版本控管、身分識別與 RBAC、外部化狀態、故障處理、成本追蹤、評估，以及人機協作控制。將代理程式投入正式環境，主要是建立推理迴圈<em>周圍</em>的所有機制。
</details>

**2. 什麼情況下會選擇 Hosted Agent，而非由用戶端託管的代理程式？**

<details>
<summary>答案</summary>

若想保留自己的架構和推理迴圈，同時由 Foundry 管理容器託管、端點、擴縮、身分識別和可觀測性，請選擇託管代理程式。你仍須維護自己的程式碼和相依項目。若程式碼必須留在自己的應用程式處理程序中，請選擇由用戶端託管；若也想讓 Foundry 負責協調流程，則選擇提示代理程式。
</details>

**3. 為什麼可擴縮的代理程式必須在自己的處理程序記憶體中保持無狀態？**

<details>
<summary>答案</summary>

如此一來，任何執行個體都能處理任何要求，才能在沒有黏性工作階段的情況下進行水平擴縮。每位使用者的對話狀態會外部化至執行緒存放區或記憶體服務。如果狀態存放在處理程序記憶體中，重新啟動時就會遺失，也無法自由分配負載。
</details>

**4. 模型路由解決什麼問題？它與評估有何關聯？**

<details>
<summary>答案</summary>

路由會將簡單要求交給小型、低成本且快速的模型，並將大型模型保留給真正需要推理的情況，以同時控制延遲和成本。它與評估相關，因為評估能<em>證明</em>小型模型足以處理某類要求 — 未經評估就進行路由，無異於猜測。
</details>

**5. 什麼是「評估閘門」，它在生命週期中的哪個位置？**

<details>
<summary>答案</summary>

評估閘門會使用離線測試集測試新的代理程式版本，除非通過率達到門檻，否則會阻止部署。它位於生命週期中的「版本」和「部署」之間，讓品質成為發布的先決條件，而不是發布後才檢查的項目。
</details>

**6. 為什麼在正式環境中應將 MCP 伺服器視為不受信任的邊界？**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、以具有限定範圍的身分執行、驗證其輸出、限制其速率，且絕不可向其暴露機密 — 這與你對待任何第三方相依項目的原則相同。它的輸出會進入代理程式的推理流程，因此未經驗證就予以信任會帶來安全風險。
</details>

**7. 哪一項單一變更通常對正式環境代理程式的成本影響最大？為什麼？**

<details>
<summary>答案</summary>

選擇合適規模的模型 — 使用能通過評估閘門的最小模型。成本主要取決於權杖，而符合品質門檻的小型模型幾乎總是比大型模型便宜。快取和路由能進一步降低成本，但選擇合適的基礎模型帶來的初期影響最大。
</details>

**8. `customer.tier` 和 `routed.model` 等追蹤區段屬性在可觀測性中扮演什麼角色？**

<details>
<summary>答案</summary>

它們能將原始追蹤資料轉化為可回答的業務問題。沒有屬性時，你只會看到一大堆追蹤區段；有了屬性，就能詢問「企業客戶是否太常被路由到小型模型？」或「哪個模型處理最慢的要求？」屬性讓你能依照營運上重要的維度切分遙測資料。
</details>

## 作業

將實驗室中的客戶支援代理程式改良，讓它適用於特定情境：**SaaS 公司的訂閱帳單支援代理程式。**

你的提交內容應包含：

1. <strong>替換工具</strong>，改用帳單相關工具：`get_subscription_status`、`get_invoice` 和 `issue_credit`（超過 $50 的抵用額需要人工核准）。
2. **新增三份 RAG 文件**，涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong>至至少八個案例，其中至少兩個案例<em>應</em>觸發人工核准流程，並確認評估閘門能正確通過或失敗。
4. <strong>新增一份成本報告</strong>：將十個不同類型的查詢送入代理程式後，列印分別有多少個交由小型模型處理、大型模型處理，以及由快取提供。

撰寫一小段文字（放在 Markdown 儲存格中），說明你選擇的模型路由規則，以及如何使用真實流量驗證該規則。沒有唯一正確答案 — 評量重點在於你是否能連貫地整合各項正式環境需求。

## 摘要

在本課程中，你使用 Microsoft Foundry 將代理程式從原型推進至正式環境：

- 邁向正式環境，主要是建立模型周圍的<strong>運作架構</strong> — 託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你了解了三種<strong>部署模式</strong> — 用戶端託管、Hosted Agents 和 Agent Workflows — 以及各自適用的時機。
- 你走過<strong>代理程式生命週期</strong>，了解離線<strong>評估是發布閘門</strong>，而線上可觀測性則會將故障回饋至測試集。
- 你採用了<strong>擴縮策略</strong> — 無狀態設計、模型路由、快取和有界並行 — 並將它們與<strong>成本最佳化</strong>連結起來。
- 你整合了<strong>企業控制措施</strong>：RBAC、人機協作核准，以及適用於正式環境的 MCP 整合。
- 你建置了<strong>可用於正式環境的客戶支援代理程式</strong>，以可執行的程式碼整合上述所有考量。

下一課將展開相反的旅程：你不再將代理程式擴展至雲端，而是將它們<em>移至</em>單一開發人員電腦上，並完全在本機執行。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概觀</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 上一課

[建置電腦使用代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->