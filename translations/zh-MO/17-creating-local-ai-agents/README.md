# 使用 Microsoft Foundry Local 和 Qwen 建立本機 AI 代理程式

![建立本機 AI 代理程式](../../../translated_images/zh-MO/lesson-17-thumbnail.f86434c595a408fc.webp)

上一課將代理程式擴展 <em>到</em> 雲端。本課則將它們帶 <em>回</em> 單一部機器上。完成後，你將擁有一個可運作的工程助理，能夠推理、呼叫工具、讀取檔案及搜尋文件—— **完全不會進行雲端推論呼叫.**

為甚麼要這樣做？在實際工程工作中，以下三個原因經常出現：

- **私隱.** 程式碼和文件永遠不會離開這部機器。沒有提示、程式碼片段或客戶資料會越過網絡邊界。
- **成本.** 本機推論不會按 token 收費。你可以一整天反覆測試，成本只是電費。
- **離線.** 在飛機上、保安設施內，或停電期間，代理程式仍然可以運作。

代價是，你要以在 CPU、GPU 或 NPU 上執行的 **小型語言模型 (SLM)** 取代前沿雲端模型。本課將講解如何建立在這項限制下仍然 <em>表現出色</em> 的代理程式，而不是假裝限制不存在。

## 簡介

本課將涵蓋：

- **小型語言模型 (SLM)** ——它們是甚麼、擅長甚麼，以及不擅長甚麼。
- **Microsoft Foundry Local** ——在裝置上下載並提供模型服務的執行階段，透過 **與 OpenAI 相容的 API**.
- **Qwen 函數呼叫模型** ——能可靠地產生工具呼叫的 SLM，令本機 <em>代理程式</em> (不只是本機聊天) 成為可能。
- **本機工具、本機 RAG 及本機 MCP** ——無需雲端便能賦予代理程式所需能力。
- <strong>混合模式</strong> ——何時應維持本機運作，何時應使用雲端。

## 學習目標

完成本課後，你將懂得如何：

- 說明 SLM 的取捨，並選擇適合本機代理程式的應用場景。
- 使用 Foundry Local 在本機提供 Qwen 模型服務，並透過與 OpenAI 相容的端點連接。
- 建立完全在工作站上執行的工具呼叫代理程式。
- 使用本機向量資料庫，對自己的文件加入本機 RAG (Chroma).
- 將代理程式連接至本機 MCP 伺服器，並分析本機與/雲端混合設計。

## 先備條件

本課假設你已完成先前的課程，並熟悉以下內容：

- [工具使用](../04-tool-use/README.md) (第 4 課) 及 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- Microsoft [Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).

你還需要：

- 一部開發工作站。 **8 GB RAM 是實際可行的最低要求**; 16 GB 或以上會較理想。GPU 或 NPU 有幫助，但並非必要。
- **Microsoft Foundry Local** 已安裝 (請參閱下方的設定部分).
- Python 3.12 或以上版本，以及儲存庫中的套件 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`，還有 `chromadb` 本課所需的套件。

## 小型語言模型：本機工作的合適工具

前沿雲端模型擁有數千億個參數，並有資料中心支援。SLM 只有數十億個參數，而且必須容納在筆記型電腦的 RAM 中。這種差異令我們能清楚設定期望。

**SLM 擅長：:**

- 結構明確、範圍有限的工作——分類、擷取，以及摘要已知文件。
- <strong>工具呼叫</strong> ——決定要呼叫哪個函數，以及使用甚麼引數。
- 快速、低成本、私隱度高地使用自己的資料反覆測試。

**SLM 較不擅長：:**

- 跨越大量上下文的開放式多步推理。
- 廣泛的世界知識 (它們接觸過的內容較少，也較容易忘記).

因此，本機代理程式的制勝策略是： **讓 SLM 負責協調，讓工具承擔繁重工作.** 模型毋須 <em>了解</em> 你的程式碼庫——它只需要知道何時呼叫 `read_file` 和 `search_docs`。這正好發揮 SLM 的優勢。

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** 是一個輕量級執行階段，可完全在你的機器上下載、管理及提供模型服務。對我們而言，它最重要的特點是提供 **與 OpenAI 相容的 HTTP 端點** ——這代表只需更改 `base_url`，OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 用戶端便可連接使用。你學過的代理程式建構知識都能直接沿用；改變的只有端點，它從雲端轉移到本機。 `localhost`.

Foundry Local 亦會自動為你的硬件選擇最佳的模型版本——CPU 版本、CUDA/GPU 版本或 NPU 版本——因此你無須針對每部機器手動最佳化。

### 設定

安裝 Foundry Local (請參閱 [文件](https://learn.microsoft.com/azure/foundry-local/get-started) 以取得適用於你作業系統的說明)，然後確認它正常運作：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服務啟動後，你便會有一個本機且與 OpenAI 相容的端點 (通常是 `http://localhost:PORT/v1`)。筆記簿會使用 `foundry-local-sdk` 下載並載入模型，以及自行啟動端點，然後從 SDK 讀取 URL，因此你無須將連接埠寫死。

## Qwen 函數呼叫：為何重要

代理程式只有能呼叫工具，才算是真正的代理程式。許多 SLM 可以聊天，但產生的工具呼叫並不可靠，格式也可能錯誤。 **Qwen** 模型經過函數呼叫訓練，能穩定產生格式正確的工具呼叫結構——這正是將本機聊天模型變成本機 <em>代理程式</em>.

的關鍵。流程就是你已熟悉的標準工具呼叫循環，只是在裝置上執行：

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## 本機 RAG

文件搜尋是本機代理程式大派用場之處。與其寄望 SLM 記住你所用框架的文件，不如將文件嵌入 <strong>本機向量資料庫</strong> 中，讓代理程式按需擷取相關內容。

我們使用 **Chroma**, 這是一個嵌入式向量儲存庫，在程序內執行，無須管理伺服器。整個流程完全在本機進行：本機嵌入模型 → 本機向量 → 本機檢索 → 本機 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

這與第 5 課的代理式 RAG 模式相同——唯一的改變是所有元件都在你的機器上執行。

## 本機 MCP 伺服器

[MCP](../11-agentic-protocols/README.md) 是一種傳輸方式，而不是雲端服務。MCP 伺服器可以作為本機程序執行於 `stdio`，並透過標準通訊協定向代理程式提供工具。這讓你可以完全離線重用日益擴大的 MCP 伺服器生態系統，例如檔案系統存取、git 操作及資料庫查詢。

其保安狀況與雲端有所不同，但並非沒有風險：本機 MCP 伺服器仍會使用你的使用者權限執行，因此要限制它可存取的範圍 (例如指定一個專案目錄，而非整個個人主目錄) 並將其輸出視為有待驗證的輸入。

## 雲端與本機混合模式

以本機為先不代表只限本機。成熟的系統會按敏感程度和難度分流：

| 情況 | 執行位置 |
| --- | --- |
| 敏感程式碼 / 資料，或離線情況 | **本機 SLM** |
| 簡單、範圍有限的工作 | **本機 SLM** (成本低、速度快) |
| 對非敏感資料進行高難度多步推理 | <strong>雲端模型</strong> |
| 故障期間處理所有工作 | **本機 SLM** (平穩降級) |

這與第 16 課的 <strong>模型路由</strong> 概念相同——只不過其中一個「模型」現在就是你自己的機器。穩健的設計會在雲端無法使用時切換至本機，令代理程式的質素下降，而不是完全失效。

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## 實作練習：本機工程助理

開啟 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 並跟著完成練習。你將建立一個 <strong>本機工程助理</strong> ，它完全在你的工作站上執行，並可：

1. <strong>呼叫工具</strong> ——透過 Foundry Local 使用 Qwen 函數呼叫。
2. <strong>執行本機檔案操作</strong> ——列出及讀取專案目錄中的檔案。
3. <strong>分析程式碼</strong> ——回報來源檔案的基本指標。
4. <strong>搜尋文件</strong> ——使用 Chroma 對文件資料夾進行本機 RAG。
5. **使用 MCP** ——連接至本機 MCP 伺服器 (若未有設定，則會略過而不影響流程).

全程不會使用雲端推論。

### 操作示範

助理會透過與 OpenAI 相容的端點連接 Foundry Local，因此代理程式程式碼看起來幾乎與雲端課程相同——只有用戶端有所不同：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

這些工具是一般的 Python 函數，並限制在專案目錄範圍內：

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

請留意沙盒檢查——即使在本機，能讀取任意路徑的工具也會帶來風險。筆記簿會將每個工具的範圍限制在單一專案根目錄。

## 知識測驗

開始作業前，先測試你對本課的理解。

**1. 請說出兩個在本機而非雲端執行代理程式的具體原因.**

<details>
<summary>答案</summary>

以下任意兩項： <strong>私隱</strong> (程式碼和資料永遠不會離開機器), <strong>成本</strong> (無須按 token 支付推論費用)，以及 <strong>離線能力</strong> (沒有網絡也能運作——例如在飛機上、保安設施內或停電期間)。法規/合規要求若禁止將資料傳送至裝置以外，通常也是重視私隱的常見原因。
</details>

**2. 本機代理程式中，SLM 與其工具之間建議如何分工？原因是甚麼？?**

<details>
<summary>答案</summary>

讓 SLM 負責 <strong>協調</strong> (決定呼叫哪個工具，以及使用甚麼引數) 並讓 <strong>工具承擔繁重工作</strong> (例如讀取檔案、擷取文件及計算結果)。SLM 擅長工具選擇等範圍有限的決策，但不擅長廣泛知識及長鏈多步推理，因此倚重工具正好發揮其所長。
</details>

**3. 為甚麼 Foundry Local 能重用雲端代理程式程式碼？?**

<details>
<summary>答案</summary>

Foundry Local 提供 **與 OpenAI 相容的 HTTP 端點**. 只需更改 `base_url` (並使用本機佔位 API 金鑰，OpenAI SDK 和 Agent Framework 的 OpenAI 用戶端便可連接使用)。代理程式程式碼的其他部分都維持不變。
</details>

**4. 為甚麼我們特別使用 Qwen 函數呼叫模型，而非任何 SLM？?**

<details>
<summary>答案</summary>

因為代理程式必須可靠地產生格式正確的 <strong>工具呼叫</strong>. 許多 SLM 可以聊天，但會產生格式錯誤或不一致的工具呼叫結構。Qwen 模型經過函數呼叫訓練，能穩定產生工具呼叫，這正是將本機聊天模型變成可運作的本機代理程式的關鍵。
</details>

**5. 在本機 RAG 流程中，哪些元件會在本機機器上執行？?**

<details>
<summary>答案</summary>

所有元件：嵌入模型、向量資料庫 (Chroma，儲存於磁碟)、檢索步驟，以及 SLM。文件會在本機嵌入、儲存及檢索，再交由本機模型推理——沒有任何元件會接觸雲端。
</details>

**6. 本機 MCP 伺服器在你的機器上執行。這是否代表它自動就是安全的？你仍應採取甚麼預防措施？?**

<details>
<summary>答案</summary>

不是。本機 MCP 伺服器會使用你的使用者權限執行，因此你能存取的任何內容，它也可能存取。請限制其存取範圍 (例如只允許存取單一專案目錄，而非整個個人主目錄) 並在採取行動前，將其輸出視為有待驗證的輸入。
</details>

**7. 請描述一條包含本機模型的合理混合路由規則.**

<details>
<summary>答案</summary>

將敏感或離線請求交由本機 SLM 處理；為求速度和降低成本，將簡單且範圍有限的工作交由本機 SLM 處理；將非敏感資料的高難度多步推理交由雲端模型處理；若雲端無法使用，則退回本機 SLM，令代理程式平穩降級而非失效。這就是第 16 課的模型路由 (第 16 課) 只不過本機機器是其中一個模型。
</details>

**8. 執行本課的本機代理程式，實際可行的最低 RAM 容量是多少？增加 RAM 有甚麼好處？?**

<details>
<summary>答案</summary>

約 **8 GB** 是實際可行的最低要求；16 GB 或以上會較理想。更多 RAM 可讓你執行更大型、能力更強的模型，並在記憶體中保留更多上下文。GPU 或 NPU 可加快推論，但並非必要——若沒有可用的加速器，Foundry Local 會選擇 CPU 版本。
</details>

## 作業

將本機工程助理擴展成 <strong>本機文件審閱工具</strong> 用於你選擇的一個小型專案 (你也可以使用此儲存庫中的任何課程資料夾).

提交內容須包括：

1. **將一個實際的文件/程式碼資料夾** 索引至 Chroma (至少五個檔案).
2. **加入一個 `find_todos` 工具** 用來掃描專案中的 `TODO`/`FIXME` 註解，並連同檔案及行號一併回傳——沿用與 `read_file`.
3. <strong>向代理程式提出三個問題</strong> 迫使它結合使用工具：一個純 RAG 問題、一個需要讀取特定檔案的問題，以及一個需要尋找 TODO 的問題。
4. <strong>評估它</strong>: 記錄三個回應各自所需的時間，並在 Markdown 儲存格中註明。評論延遲對你預期的工作流程是否可接受。

然後寫一段簡短文字，說明 **你會將哪些部分移至雲端，哪些部分會保留在本機** 為這個審查代理程式，以及原因。評估重點在於本機元件是否正確連接，以及你的混合推理是否合理，而非模型品質。

## 摘要

本課中，你建立了一個完全在自己的裝置上執行的代理程式：

- <strong>小型語言模型</strong> 以功能廣度換取私隱、成本效益及離線運作能力，並且在 <strong>協調工具</strong> 而非自行承載所有知識時，表現出色。
- **Foundry Local** 在裝置上透過 **與 OpenAI 相容的端點**, 提供模型服務，因此只需一行程式碼的變更，你的雲端代理程式程式碼便可沿用。
- **Qwen 函數呼叫模型** 讓本機工具呼叫更可靠，因而令本機 <em>代理程式</em> 成為可能。
- **本機 RAG** (Chroma) 及 **本機 MCP** 無需離開裝置，便能賦予代理程式各種能力。
- <strong>混合模式</strong> 可按敏感度和難度決定路由，並以本機作為順暢的後備方案。

這完成了部署歷程：第 16 課將代理程式擴展至 Microsoft Foundry，而本課則將它們精簡至單一工作站。下一課將探討如何確保已部署代理程式的安全。

## 附加資源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函數呼叫文件</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量資料庫</a>

## 上一課

[部署可擴展的代理程式](../16-deploying-scalable-agents/README.md)

## 下一課

[保護 AI 代理程式](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->