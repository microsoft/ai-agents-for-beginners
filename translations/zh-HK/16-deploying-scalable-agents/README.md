# 使用 Microsoft Foundry 部署可擴展代理程式

![部署可擴展代理程式](../../../translated_images/zh-HK/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前為止，在本課程中，你已建立可在手提電腦上、筆記本內執行的代理程式，並由 `az login` 和幾個環境變數驅動。這正是學習的好方法，但並不適合用來執行一個在凌晨 3 時仍有數以千計客戶依賴的代理程式。

本課程會探討「在我的電腦上運作」與「在正式環境中可靠且經濟地運作」之間的差距。我們會使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 來彌合這個差距，方法是建立一個具備工具、檢索、記憶、評估和監控功能的實際客戶支援代理程式。

## 簡介

本課程涵蓋：

- 以下兩者的差異： <strong>原型代理程式</strong> 和 <strong>已部署代理程式</strong>, 以及為何轉變主要關乎模型 <em>周邊</em> 的一切。
- <strong>代理程式的部署模式</strong> ：用戶端託管、服務託管 (託管代理程式)，以及工作流程編排。
- 在 Microsoft Foundry 上的 <strong>代理程式生命週期</strong> — 建立、設定版本、部署、評估、觀察及退役。
- <strong>擴展策略</strong>: 模型路由、快取、並行處理及無狀態設計。
- <strong>可觀察性</strong> ，使用 OpenTelemetry 和 Foundry 追蹤。
- <strong>成本最佳化</strong> ，透過模型選擇、路由及評估閘門實現。
- <strong>企業考量</strong>: 包括治理、人手核准，以及在正式環境中安全地執行 MCP 伺服器。

## 學習目標

完成本課程後，你將懂得如何：

- 為指定的代理程式工作負載選擇合適的部署模式。
- 將代理程式部署至 Microsoft Foundry Agent Service，讓它具備版本管理、治理及可觀察性。
- 為代理程式加入追蹤功能，並設定在每次發佈前執行的評估管道。
- 套用模型路由及快取，確保大規模執行時的延遲和成本維持在可控範圍內。
- 為高風險動作加入人手核准閘門，並以符合正式環境安全要求的方式整合 MCP 伺服器。

## 先決條件

本課程假設你已完成之前的課程，並熟悉以下內容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).
- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理程式記憶](../13-agent-memory/README.md) (第 13 課) 和 [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- [可觀察性和評估](../10-ai-agents-production/README.md) (第 10 課) — 本課程會直接以此為基礎。

你亦需要：

- 一個 **Azure 訂用帳戶** 和一個 **Microsoft Foundry 專案** 其中至少部署了一個聊天模型。
- 已登入專案目錄的 **Azure CLI** ，並在專案上具有 **Foundry User** 角色。請按照 [課程設定和登入檢查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 及存放庫中的套件 [`requirements.txt`](../../../requirements.txt).

整個筆記本只需一個部署和記憶體內的原則資料。若要試用兩個路由層級，請將 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 設定為同一專案中的實際部署名稱，例如 `gpt-6-luna` 代表小型層級，而 `gpt-5-mini` 代表大型層級。請先查看 [Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 再作選擇。如要選用 Azure AI Search，請提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及位於 `AZURE_SEARCH_API_KEY`中的唯讀查詢金鑰。現有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必須包含可搜尋的原則文字，並在可檢索的 `content` 欄位中傳回這些文字。筆記本會查詢索引，但不會建立或填入索引內容。

## 從原型邁向正式環境：實際有哪些改變

原型代理程式和正式環境代理程式共用相同的核心循環——推理、呼叫工具、作出回應。改變的是圍繞該循環的一切。模型可能只佔正式環境代理程式的 20%；其餘 80% 都是營運骨架。

| 考量事項 | 原型 | 正式環境 |
| --- | --- | --- |
| <strong>託管</strong> | 在你的筆記本中執行 | 以託管服務形式執行，並進行版本管理和分階段推出 |
| <strong>身分識別</strong> | 你的 `az login` token | 具備指定範圍 RBAC 的受控識別 |
| <strong>狀態</strong> | 儲存在記憶體內，重新啟動後便會遺失 | 外置 (執行緒存放區、記憶服務) |
| <strong>故障</strong> | 你會看到堆疊追蹤 | 重試、後備方案、死信及警示 |
| <strong>成本</strong> | 「只需幾仙」 | 按要求追蹤、路由、快取及編列預算 |
| <strong>品質</strong> | 你會自行檢視輸出 | 每次發佈前自動評估 |
| <strong>信任</strong> | 你會核准每個動作 | 高風險動作採用原則及人手介入 |

請記住這張表。下文每個部分都對應其中一行。

## 代理程式部署模式

你會使用以下三種模式，並經常將它們組合使用。

選擇正式環境執行環境前，請比較 [第 02 課的 Microsoft 代理程式類型概覽](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指示和工具已足夠，請選用 Foundry 提示代理程式；如果你需要自己的架構、狀態、中介軟件或多代理程式編排，則選用託管代理程式。採用 Microsoft Copilot harness 的提示代理程式 (預覽版) 可提供受控的多步驟檔案、工具及技能作業，但 Microsoft 不建議在正式環境工作負載中使用此預覽版。harness 是提示代理程式的一種執行環境選擇，而不是獨立的代理程式類型。

### 1. 用戶端託管代理程式

代理程式物件位於 <em>你的</em> 應用程式程序內。你的程式碼會直接呼叫模型供應者；推理循環則在你的服務中執行。之前每一課都採用這種方式。

- <strong>適用情況</strong> 你需要完全控制循環、自訂中介軟件，或要將代理程式嵌入現有後端。
- <strong>取捨</strong>: 你要自行負責擴展、狀態和復原能力。

### 2. 託管代理程式 (Foundry Agent Service)

將你自己的代理程式程式碼和架構打包至容器中。你的程式碼負責推理循環和編排；Foundry 則執行容器，並提供端點、身分識別、擴展和可觀察性。這與提示代理程式不同，因為提示代理程式的編排也由 Foundry 負責。

- <strong>適用情況</strong> 你需要自己的架構、狀態、中介軟件或多代理程式編排，同時由 Foundry 管理託管。
- <strong>取捨</strong>: 即使 Foundry 管理託管，你仍須維護代理程式邏輯及相依項目。

### 3. 代理程式工作流程

多個代理程式 (和工具) 會組合成具備明確控制流程的圖表——包括循序步驟、分支、人手核准節點，以及可暫停和恢復的持久檢查點。這是 Microsoft Agent Framework 的 **Workflows** 功能，應用於大規模部署。

- <strong>適用情況</strong> 單一工作橫跨多個專門代理程式，或需要在中途加入核准步驟。
- <strong>取捨</strong>: 涉及更多組件；需要編排層級的可觀察性。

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

部署代理程式並非一次性的 `push`。這是一個循環，與軟件發佈週期十分相似，因為它本來就是軟件發佈週期。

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

承接 [第 10 課](../10-ai-agents-production/README.md): **的核心概念：離線評估是閘門，而非事後才做的事.** 除非新版本的代理程式通過你的評估門檻，否則不會推出。線上可觀察性接着會將真實世界的故障回饋至離線測試集。這就是整個循環。

## 擴展策略

擴展代理程式與擴展無狀態 Web API 並不相同，因為每個要求都可能觸發多次成本高昂的模型和工具呼叫。以下四種技巧可應付大部分負載。

**無狀態要求處理.** 不要在程序記憶體中保留每位使用者的狀態。將對話執行緒儲存在 Foundry 執行緒存放區或記憶服務中，讓任何執行個體都能處理任何要求。這樣便能水平擴展——增加執行個體而不需要黏性工作階段。

**模型路由.** 並非每個要求都需要你能力最強 (而且價格最昂貴的) 模型。將簡單要求——意圖分類、簡短的事實答案——路由至小型快速模型，並將大型模型留給真正需要推理的情況。Foundry 的 **Model Router** 可代你處理這項工作，你亦可自行實作簡單的分類器。你會在實驗中建立 DIY 版本。

**回應快取.** 許多支援查詢的內容都大同小異 (「如何重設密碼？」)。將常見問題的答案快取起來，無須呼叫模型即可提供答案。即使快取命中率不高，也能顯著降低成本和延遲。

**並行處理和背壓.** 模型供應者設有速率限制。限制並行處理量、使用指數退避重試，並以妥善方式處理失敗 (排隊後回覆「我們正在處理」總比傳回 500 錯誤好).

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

## 正式環境中的可觀察性

看不見的事物便無法管理。如第 10 課所述，Microsoft Agent Framework 會原生輸出 **OpenTelemetry** 追蹤——每次模型呼叫、工具調用和編排步驟都會成為一個 span。在正式環境中，你可將這些 span 匯出至 Microsoft Foundry (或任何相容 OTel 的後端) 以便：

- 端對端追蹤單一客戶投訴，涵蓋每次模型及工具呼叫。
- 監察 p50/p95 延遲和每個要求的成本隨時間的變化。
- 在錯誤率飆升和成本異常時發出警示，趕在使用者 (或財務團隊) 察覺之前。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

像 `customer.tier` 和 `routed.model` 這些屬性，能將大量追蹤資料轉化為可解答的問題 (「企業客戶是否過於頻繁地被路由至小型模型？」).

## 成本最佳化

正式環境代理程式的成本主要來自 token。按影響力排序，有三個調控手段：

1. **選用合適大小的模型.** 只要通過評估閘門，小型模型幾乎總是比同樣通過的大型模型便宜。使用評估來 <em>證明</em> 小型模型已足夠好，而非因過於謹慎就預設使用最大的模型。
2. **按複雜度路由.** 如上所述——只有需要大型模型推理的要求，才支付大型模型的價格。
3. **積極使用快取.** 最便宜的模型呼叫，就是你根本不用作出的呼叫。

評估閘門和成本控制，是從兩個角度看待同一套方法：評估會告訴你 <em>品質下限</em>, 而路由和快取則會讓你盡量貼近該下限的 <em>成本</em> 水平。

## 企業部署考量

**治理.** 託管代理程式會沿用 Foundry 的 RBAC、內容安全和稽核記錄功能。為每個代理程式提供所需最低權限的受控識別——對知識庫的唯讀存取權、對票務 API 的指定範圍存取權，除此之外不授予其他權限。

**人手介入.** 有些動作後果重大，不宜完全自動化——例如發出退款、刪除帳戶或轉介至法律團隊。Microsoft Agent Framework 支援 <strong>需要核准</strong> 的工具：代理程式提出動作後會暫停執行，由人員核准或拒絕，然後工作流程再繼續。你已在 [第 6 課](../06-building-trustworthy-agents/README.md)看過這項基本功能；現在要將它部署。

**在正式環境中使用 MCP.** [MCP](../11-agentic-protocols/README.md) 讓代理程式透過標準介面使用外部工具。在正式環境中，應將每個 MCP 伺服器視為不受信任的邊界：固定伺服器版本、使用指定範圍的身分識別執行、驗證其輸出，並且絕不可向它暴露機密。MCP 伺服器是相依項目，而相依項目需要修補、稽核及速率限制。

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

這三張圖——開發、部署、執行階段——呈現的是代理程式生命週期中三個階段的同一個代理程式。接下來的實驗會帶你逐步建立它。

## 實作實驗：可用於正式環境的客戶支援代理程式

開啟 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 並由頭到尾完成練習。你將組裝一個 **Contoso 客戶支援代理程式** ，並接入所有正式環境所需功能：

1. <strong>工具呼叫</strong> ——查詢訂單狀態及開啟支援票務。
2. **RAG** ——從知識庫回答原則問題 (Azure AI Search，並設有記憶體內後備方案，讓筆記本在沒有 Search 資源時亦能執行).
3. <strong>記憶</strong> ——在多輪對話中記住客戶。
4. <strong>模型路由</strong> ——複雜度分類器會將每個要求路由至小型或大型模型。
5. <strong>回應快取</strong> ——重複問題會從快取提供答案。
6. <strong>人手核准</strong> ——每筆退款都會暫停等待決定；超出門檻的退款則交由人員簽核。
7. <strong>評估管道</strong> ——小型離線測試集會為代理程式評分，並作為發佈閘門。
8. <strong>可觀察性</strong> ——在每個要求周圍加入 OpenTelemetry 追蹤。

### 逐步講解

筆記本的編排方式，是將每項正式環境考量設為獨立且可執行的部分。核心部分是結合路由和快取的要求處理常式：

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

請逐行閱讀——筆記本刻意將基本功能保持簡單，確保沒有任何內容藏在架構呼叫背後。

## 使用冒煙測試驗證已部署的代理程式

以上的評估閘門會 <em>離線</em> 針對你的代理程式物件執行。代理程式部署為 Hosted Agent 後，你還需要多做一項成本更低的檢查： **已部署的端點是否真的有回應?**

成功部署只代表控制平面已接受該定義，並不能證明代理程式有回應。缺少相依項目、模型路由設定錯誤，或連線已過期，都可能令部署顯示成功，卻沒有任何回應。 <strong>冒煙測試</strong> 可在幾秒內偵測到這些問題，並於每次部署時執行，而且毋須支付全面評估的成本。

此存放庫提供一條可即用的冒煙測試管線，建基於 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 內含 Contoso 支援代理程式的提示和斷言 (有政策依據的解答、訂單查詢、切合主題，以及多輪對話中的連貫性)。其他課程代理程式的目錄亦放在旁邊，請參閱 [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登入，並將每個提示 POST 至代理程式的 Responses 端點；任何斷言未通過，工作都會失敗。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

在代理程式部署後，前往 **Actions** 索引標籤執行，並提供 Foundry 專案端點和代理程式名稱。聯合身分會呼叫端點，而不會修改代理程式：請為它授予 **Foundry Agent Consumer** 角色（在代理程式上，或在專案上授予，以測試多個代理程式）。可以把各層想成一個金字塔：冒煙測試會檢查 (是否可以連線並有回應？) 每次部署時執行；離線評估會檢查 (是否已達到可推出的水平？) 在推廣前執行；而線上評估則檢查 (在實際環境中的表現如何？) 並持續執行。

## 知識檢查

開始做作業前，先測試一下你對內容的理解。

**1. 生產環境中的代理程式大約有多少部分是「模型」？其餘部分是甚麼?**

<details>
<summary>答案</summary>

模型只佔系統的一小部分，常見說法是約 20%。其餘的是營運骨幹：託管和版本管理、身分識別和 RBAC、外置狀態、故障處理、成本追蹤、評估，以及人在迴圈中的控制機制。投入生產，主要是要建構圍繞 <em>推理迴圈</em> 的所有配套。
</details>

**2. 甚麼情況下應選用 Hosted Agent，而非由用戶端託管的代理程式?**

<details>
<summary>答案</summary>

如果你想保留自己的框架和推理迴圈，同時由 Foundry 管理容器託管、端點、擴展、身分識別和可觀測性，就應選用 Hosted Agent。你仍須維護自己的程式碼和相依項目。如果程式碼必須留在自己的應用程式程序中，則選用由用戶端託管的代理程式；如果也想由 Foundry 負責協調，則選用提示代理程式。
</details>

**3. 為甚麼可擴展的代理程式必須避免在自身程序記憶體中保存狀態?**

<details>
<summary>答案</summary>

這樣任何執行個體都能處理任何要求，從而毋須使用黏性工作階段，也能水平擴展。每位使用者的對話狀態會外置至執行緒儲存區或記憶體服務。如果狀態留在程序記憶體中，重新啟動時便會遺失，而且無法自由分配負載。
</details>

**4. 模型路由能解決甚麼問題？它與評估有甚麼關係?**

<details>
<summary>答案</summary>

路由會將簡單要求交由小型、低成本而快速的模型處理，只在真正需要推理時才使用大型模型，從而控制延遲和成本。它與評估有關，因為評估才能 <em>證明</em> 小型模型足以應付某類要求；沒有評估的路由只是在猜測。
</details>

**5. 甚麼是「評估閘門」？它在生命週期中的哪個位置?**

<details>
<summary>答案</summary>

評估閘門會使用離線測試集測試新版代理程式，只有通過率達到門檻才會允許部署。它位於生命週期中的「版本」與「部署」之間，確保品質是推出產品的先決條件，而非推出後才檢查。
</details>

**6. 為甚麼在生產環境中應將 MCP 伺服器視為不受信任的邊界?**

<details>
<summary>答案</summary>

因為它是代理程式會呼叫的外部相依項目。你應固定其版本、以具有限定範圍的身分執行、驗證其輸出、限制其速率，並絕不向它公開密碼資料——這與你對任何第三方相依項目採取的措施相同。它的輸出會流入代理程式的推理過程，因此未經驗證便盲目信任會構成安全風險。
</details>

**7. 哪一項單一改動通常對生產代理程式的成本影響最大？為甚麼?**

<details>
<summary>答案</summary>

為模型選擇合適的規模——使用仍能通過評估閘門的最小型模型。成本主要由 Token 數量決定，而符合品質標準的小型模型幾乎總是比大型模型便宜。快取和路由可進一步降低成本，但選擇合適的基礎模型帶來的初始影響最大。
</details>

**8. span 屬性，例如 `customer.tier` 和 `routed.model` 在可觀測性方面有甚麼作用?**

<details>
<summary>答案</summary>

它們能將原始追蹤資料轉化為可解答的業務問題。沒有屬性時，你只會看到一大堆 span；有了屬性，你便可以詢問「企業客戶是否過常被路由至小型模型？」或「哪個模型處理最慢的要求？」屬性讓你可以按營運中重要的維度篩選遙測資料。
</details>

## 作業

將實驗課中的客戶支援代理程式加以強化，應用於以下特定情境： **SaaS 公司的訂閱帳單支援代理程式.**

你的提交內容應包括：

1. <strong>替換工具</strong> 改用與帳單相關的工具： `get_subscription_status`, `get_invoice`，以及 `issue_credit` (超過 50 的點數 $須經人工核准).
2. **新增三份 RAG 文件** 涵蓋公司的退款政策、帳單週期和取消政策。
3. <strong>擴充評估集</strong> 至最少八個案例，其中至少兩個案例 <em>應該</em> 觸發人工核准流程，並確認評估閘門能正確地判定通過或失敗。
4. <strong>新增一份成本報告</strong>: 使用代理程式執行十個混合查詢後，列印有多少個查詢由小型模型處理、有多少個由大型模型處理，以及有多少個由快取提供。

撰寫一段簡短文字 (放在 Markdown 儲存格中) 說明你選擇了哪項模型路由規則，以及會如何使用實際流量驗證該規則。答案沒有唯一的正確選擇；評分重點是你能否有條理地整合各項生產環境考量。

## 摘要

在本課程中，你使用 Microsoft Foundry 將代理程式由原型推進至生產環境：

- 邁向生產環境，主要是要建立圍繞模型的 <strong>營運骨幹</strong> ——託管、身分識別、狀態、故障處理、成本、品質和信任。
- 你學習了三種 <strong>部署模式</strong> ——由用戶端託管、Hosted Agent 和 Agent Workflows——以及各自適用的情況。
- 你了解了 <strong>代理程式生命週期</strong>, 其中離線 <strong>評估會作為推出閘門</strong> 而線上可觀測性則會將故障回饋至測試集。
- 你運用了 <strong>擴展策略</strong> ——無狀態設計、模型路由、快取和有界並行處理——並將它們與 <strong>成本最佳化</strong>.
- 你加入了 <strong>企業控制措施</strong>: 包括 RBAC、人在迴圈中的核准，以及適用於生產環境的 MCP 整合。
- 你建構了可供生產環境使用的 <strong>客戶支援代理程式</strong> 並以可執行的程式碼整合上述各項考量。

下一課程會踏上相反的旅程：你不會將代理程式擴展至雲端，而是會把它們帶回 <em>本機</em> 開發人員電腦，並完全在本機執行。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概覽</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 準備好推出了嗎？

你已了解生產代理程式的營運骨幹：部署模式、評估閘門、可觀測性、成本控制和企業級防護措施。第 17 和 18 課會繼續介紹本機代理程式和代理程式安全性。如果你想透過另一個獨立、端到端的生產環境實作，將這些做法整合至同一個代理程式，請參閱：

**[從零開始打造生產級 AI 代理程式](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 課程按次序進行，並使用同一個範例： <strong>開發人員入職代理程式</strong>. 課程會帶領你走過該代理程式的完整生命週期：

- <strong>設計</strong>, 然後 **使用 Microsoft Agent Framework** 進行建構。
- **在 Microsoft Foundry 中** 進行評估，採用你在本課程學過的相同推出閘門概念。
- <strong>部署</strong> 為 Hosted Agent，並為投入生產作好準備：治理、記憶體、透過 MCP 建立工具箱，以及 A2A。

本課程透過一個代理程式的完整生命週期，串連此處介紹的各項生產環境考量。

## 上一課

[建構電腦操作代理程式 (CUA)](../15-browser-use/README.md)

## 下一課

[建立本機 AI 代理程式](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->