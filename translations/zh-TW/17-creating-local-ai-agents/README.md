# 使用 Microsoft Foundry Local 和 Qwen 建立本機 AI 代理

![建立本機 AI 代理](../../../translated_images/zh-TW/lesson-17-thumbnail.f86434c595a408fc.webp)

上一課將代理向 <em>上</em> 擴展至雲端。本課則將它們向 <em>下</em> 帶回單一機器。完成後，你將擁有一個能推理、呼叫工具、讀取檔案及搜尋文件的工程助理，而且 **不會進行任何一次雲端推論呼叫.**

為什麼要這麼做？以下是在實際工程工作中經常出現的三個理由：

- **隱私.** 程式碼和文件都不會離開機器。提示、程式碼片段和客戶資料都不會跨越網路邊界。
- **成本.** 本機推論不會依 token 計費。你只需支付電費，就能整天反覆開發。
- **離線使用.** 無論在飛機上、安全設施內或服務中斷期間，代理都能繼續運作。

代價是你必須以在 CPU、GPU 或 NPU 上執行的 **小型語言模型 (SLM)** 取代前沿雲端模型。本課將探討如何在這項限制下建立 <em>優秀的</em> 代理，而不是假裝限制不存在。

## 簡介

本課將涵蓋：

- **小型語言模型 (SLM)** ——它們是什麼、擅長什麼，以及不擅長什麼。
- **Microsoft Foundry Local** ——一種透過 **相容 OpenAI 的 API**.
- **支援函式呼叫的 Qwen 模型** ——能可靠產生工具呼叫的 SLM，讓本機 <em>代理</em> (而不只是本機聊天) 成為可能。
- **本機工具、本機 RAG 和本機 MCP** ——讓代理不需雲端也能具備各種能力。
- <strong>混合模式</strong> ——何時留在本機處理，何時使用雲端。

## 學習目標

完成本課後，你將能夠：

- 說明 SLM 的取捨，並選擇適合本機代理的使用情境。
- 透過 Foundry Local 在本機提供 Qwen 模型服務，並透過相容 OpenAI 的端點連線。
- 建立完全在工作站上執行、能呼叫工具的代理。
- 使用本機向量資料庫，為自己的文件加入本機 RAG (Chroma).
- 將代理連接至本機 MCP 伺服器，並思考本機/雲端混合設計。

## 先決條件

本課假設你已完成先前的課程，並熟悉：

- [工具使用](../04-tool-use/README.md) (第 4 課) 與 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- 以及 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).

你還需要：

- 一台開發工作站。 **8 GB RAM 是實際可行的最低配置**; 16 GB 以上則較為充裕。GPU 或 NPU 有幫助，但並非必要。
- **Microsoft Foundry Local** 已安裝 (請參閱下方設定一節).
- Python 3.12+ 和儲存庫中列出的套件 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`、 `chromadb` ，供本課使用。

## 小型語言模型：本機工作的合適工具

前沿雲端模型擁有數千億個參數，背後還有資料中心支援。SLM 則只有數十億個參數，必須能放入筆記型電腦的 RAM。這項差異讓我們能明確設定合理的期望。

**SLM 擅長:**

- 結構化、範圍明確的任務——分類、擷取，以及摘要已知文件。
- <strong>工具呼叫</strong> ——決定要呼叫哪個函式及使用哪些引數。
- 針對自己的資料進行快速、低成本且私密的反覆開發。

**SLM 較不擅長:**

- 跨越大量上下文的開放式、多步推理。
- 廣泛的世界知識 (它們見過的內容較少，也會忘記更多).

因此，本機代理的致勝策略是： **讓 SLM 負責協調，讓工具處理繁重工作.** 模型不需要 <em>了解</em> 你的程式碼庫，而是需要知道何時呼叫 `read_file` 和 `search_docs`。這正好能發揮 SLM 的強項。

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

**Microsoft Foundry Local** 是一個輕量執行環境，能完全在你的機器上下載、管理及提供模型服務。對我們而言，它最重要的功能是提供 **相容 OpenAI 的 HTTP 端點** ——這表示 OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 用戶端只需變更 `base_url`即可使用它。你學過的所有代理建置知識都能直接沿用；只是端點從雲端轉移到 `localhost`.

Foundry Local 也會自動為你的硬體選擇最合適的模型組建版本——CPU 版本、CUDA/GPU 版本或 NPU 版本——因此你不必針對每台機器手動最佳化。

### 設定

安裝 Foundry Local (請參閱適用於你作業系統的 [文件](https://learn.microsoft.com/azure/foundry-local/get-started) 以了解詳情)，然後確認它能正常運作：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服務啟動後，你就有了一個相容 OpenAI 的本機端點 (通常是 `http://localhost:PORT/v1`)。此筆記本使用 `foundry-local-sdk` 下載並載入模型，以及啟動端點本身，接著從 SDK 讀取 URL，因此你不必將連接埠寫死在程式中。

## Qwen 函式呼叫：為何重要

代理必須能呼叫工具才稱得上是代理。許多 SLM 雖然能聊天，卻會產生不可靠或格式錯誤的工具呼叫。 **Qwen** 模型經過函式呼叫訓練，能持續產生格式正確的工具呼叫結構——這正是將本機聊天模型變成真正的本機 <em>代理</em>.

這個流程就是你已經熟悉的標準工具呼叫迴圈，只是改在裝置上執行：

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

文件搜尋是本機代理展現價值的地方。與其期待 SLM 已記住框架文件，不如將文件嵌入 <strong>本機向量資料庫</strong> ，讓代理視需要擷取相關片段。

我們使用 **Chroma**, ，這是一種在程序內執行的嵌入式向量儲存，不需要管理伺服器。整條流程完全在本機進行：本機嵌入模型 → 本機向量 → 本機檢索 → 本機 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

這與第 5 課的代理式 RAG 模式相同——唯一的差別是每個元件都在你的機器上執行。

## 本機 MCP 伺服器

[MCP](../11-agentic-protocols/README.md) 是一種傳輸機制，而非雲端服務。MCP 伺服器可以作為本機程序執行於 `stdio`，透過標準協定向代理提供工具。這讓你能完全離線重複使用日益擴大的 MCP 伺服器生態系，包括檔案系統存取、git 操作和資料庫查詢。

它的安全狀況與雲端不同，但並非沒有風險：本機 MCP 伺服器仍以你的使用者權限執行，因此應限制它能存取的範圍 (例如限定於專案目錄，而非整個家目錄) ，並將其輸出視為需要驗證的輸入。

## 雲端與本機混合模式

本機優先不代表只能使用本機。成熟的系統會依敏感性與難度進行路由：

| 情況 | 執行位置 |
| --- | --- |
| 敏感程式碼 / 資料，或離線情境 | **本機 SLM** |
| 簡單、範圍明確的任務 | **本機 SLM** (低成本、快速) |
| 針對非敏感資料的困難多步推理 | <strong>雲端模型</strong> |
| 服務中斷期間的所有任務 | **本機 SLM** (優雅降級) |

這呼應了第 16 課的 <strong>模型路由</strong> 概念——只是現在其中一個「模型」是你自己的機器。穩健的設計會在雲端無法使用時退回本機，讓代理的品質降低，而不是直接失效。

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

開啟 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 並依序完成內容。你將建立一個 <strong>本機工程助理</strong> ，它完全在你的工作站上執行，並能：

1. <strong>呼叫工具</strong> ——透過 Foundry Local 使用 Qwen 函式呼叫。
2. <strong>執行本機檔案操作</strong> ——列出並讀取專案目錄中的檔案。
3. <strong>分析程式碼</strong> ——回報原始碼檔案的基本指標。
4. <strong>搜尋文件</strong> ——使用 Chroma 對文件資料夾進行本機 RAG。
5. **使用 MCP** ——連接至本機 MCP 伺服器 (若未設定伺服器，則妥善略過).

整個過程都不會使用雲端推論。

### 操作說明

助理透過相容 OpenAI 的端點連接至 Foundry Local，因此代理程式碼與雲端課程幾乎相同——只有用戶端不同：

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

這些工具是一般的 Python 函式，存取範圍限定於專案目錄：

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

請注意沙箱檢查——即使在本機，能讀取任意路徑的工具也是一種風險。此筆記本將每個工具的存取範圍限制在單一專案根目錄內。

## 知識檢核

進行作業前，先測試你的理解。

**1. 請列出兩個在本機而非雲端執行代理的具體理由.**

<details>
<summary>解答</summary>

以下任選兩項： <strong>隱私</strong> (程式碼和資料不會離開機器), <strong>成本</strong> (沒有依 token 計算的推論費用)，以及 <strong>離線能力</strong> (不需要網路即可運作，例如在飛機上、安全設施內或服務中斷期間)。法規/合規要求若禁止將資料傳送至裝置外，也是重視隱私的常見原因。
</details>

**2. 在本機代理中，建議如何分工讓 SLM 與工具各司其職？為什麼?**

<details>
<summary>解答</summary>

讓 SLM 負責 <strong>協調</strong> (決定呼叫哪個工具及使用哪些引數) ，讓 <strong>工具處理繁重工作</strong> (讀取檔案、檢索文件、計算結果)。SLM 擅長工具選擇等範圍明確的決策，但在廣泛知識與長篇多步推理方面較弱，因此依靠工具能發揮其強項。
</details>

**3. 是什麼讓 Foundry Local 能夠重複使用雲端代理程式碼?**

<details>
<summary>解答</summary>

Foundry Local 提供 **相容 OpenAI 的 HTTP 端點**. OpenAI SDK 和 Agent Framework 的 OpenAI 用戶端只需變更 `base_url` (並使用本機佔位用 API 金鑰)即可連線。代理程式碼的其他部分都維持不變。
</details>

**4. 為什麼我們特別使用支援函式呼叫的 Qwen 模型，而不是任意 SLM?**

<details>
<summary>解答</summary>

因為代理必須產生可靠且格式正確的 <strong>工具呼叫</strong>. 許多 SLM 雖然能聊天，卻會輸出格式錯誤或不一致的工具呼叫結構。Qwen 模型經過函式呼叫訓練，能持續產生一致的工具呼叫，讓本機聊天模型成為可運作的本機代理。
</details>

**5. 在本機 RAG 流程中，哪些元件在機器上執行?**

<details>
<summary>解答</summary>

全部都是：嵌入模型、向量資料庫 (磁碟上的 Chroma)、檢索步驟和 SLM。文件在本機嵌入、儲存及檢索，再由本機模型進行推理——沒有任何元件會接觸雲端。
</details>

**6. 本機 MCP 伺服器在你的機器上執行。這是否表示它自然就是安全的？你仍應採取什麼預防措施?**

<details>
<summary>解答</summary>

不是。本機 MCP 伺服器以你的使用者權限執行，因此凡是你能存取的內容，它也能存取。應將其存取範圍限制在必要範圍內 (例如單一專案目錄，而不是整個家目錄) ，並將其輸出視為輸入，在採取行動前加以驗證。
</details>

**7. 請描述一條包含本機模型的合理混合路由規則.**

<details>
<summary>解答</summary>

將敏感或離線請求路由至本機 SLM；為了速度與成本，將簡單且範圍明確的任務路由至本機 SLM；將非敏感資料的困難多步推理路由至雲端模型；雲端無法使用時則退回本機 SLM，讓代理優雅降級而非失效。這就是模型路由 (第 16 課) ，其中本機機器是模型之一。
</details>

**8. 執行本課的本機代理，實際可行的最低 RAM 容量是多少？更多 RAM 有什麼好處?**

<details>
<summary>解答</summary>

約 **8 GB** 是實際可行的最低配置；16 GB 以上則較為充裕。更多 RAM 可讓你執行更大、能力更強的模型，並在記憶體中保留更多上下文。GPU 或 NPU 能加速推論，但並非必要——沒有加速器時，Foundry Local 會選擇 CPU 版本。
</details>

## 作業

將本機工程助理擴充為 <strong>本機文件審查員</strong> ，用於你選擇的小型專案 (也可以使用此儲存庫中的其中一個課程資料夾).

你的提交內容應：

1. **將實際的文件/程式碼資料夾** 索引至 Chroma (至少五個檔案).
2. **新增一個 `find_todos` 工具**，掃描專案中的 `TODO`/`FIXME` 註解，並回傳註解所在的檔案與行號 — 維持與 `read_file` 相同的沙箱檢查。
3. <strong>向代理提出三個問題</strong>，讓它必須結合使用工具：一個純 RAG 問題、一個需要讀取特定檔案的問題，以及一個需要尋找 TODO 的問題。
4. <strong>進行測量</strong>：記錄三個回應各自所花的時間，並在 markdown 儲存格中註明。評論延遲對你預期的工作流程而言是否可以接受。

接著寫一小段文字，說明這位審查者的<strong>哪些部分你會移至雲端，哪些部分會保留在本機</strong>，以及原因。評量重點在於本機元件是否正確串接，以及你的混合式推理是否合理 — 而非模型品質。

## 摘要

在本課中，你建立了一個完全在自己的電腦上執行的代理：

- **SLM** 以廣度換取隱私、成本優勢與離線運作能力 — 當它們負責<strong>協調工具</strong>，而不是獨自承載所有知識時，尤其能發揮所長。
- **Foundry Local** 透過<strong>與 OpenAI 相容的端點</strong>在裝置上提供模型服務，因此只需一行變更，就能移植你的雲端代理程式碼。
- <strong>Qwen 函式呼叫模型</strong>讓可靠的本機工具呼叫 — 因而也讓本機<em>代理</em> — 成為可能。
- **本機 RAG**（Chroma）和<strong>本機 MCP</strong> 能讓代理具備能力，同時不離開這台電腦。
- <strong>混合式模式</strong>可依敏感度與難度來路由，並以本機作為穩妥的備援。

這完成了部署歷程：第 16 課將代理擴展至 Microsoft Foundry，而本課則將它們縮小至單一工作站。下一課將探討如何確保已部署代理的安全。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函式呼叫文件</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">模型上下文協定（MCP）</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量資料庫</a>

## 上一課

[部署可擴展的代理](../16-deploying-scalable-agents/README.md)

## 下一課

[保護 AI 代理](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->