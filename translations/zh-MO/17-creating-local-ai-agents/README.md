# 使用 Microsoft Foundry Local 和 Qwen 建立本地 AI 代理

![建立本地 AI 代理](../../../translated_images/zh-MO/lesson-17-thumbnail.f86434c595a408fc.webp)

上一課將代理 <em>向上</em> 擴展至雲端。本課則將它們 <em>帶回</em> 單一電腦上。完成本課後，你將擁有一個可運作的工程助手，能夠推理、呼叫工具、讀取檔案及搜尋文件—— **完全不需呼叫雲端推理.**

為甚麼要這樣做？以下是實際工程工作中經常出現的三個原因：

- **私隱.** 程式碼和文件永不離開電腦。提示詞、程式碼片段及客戶資料均不會跨越網絡邊界。
- **成本.** 本地推理不會按 token 收費。只需支付電費，就可以整天反覆測試。
- **離線.** 無論在飛機上、安全設施內，還是遇上服務中斷，代理仍可運作。

代價是你要以 **小型語言模型 (SLM)** 取代前沿雲端模型，並在 CPU、GPU 或 NPU 上執行。本課旨在建立於這個限制下仍然 <em>表現良好</em> 的代理，而不是假裝限制不存在。

## 簡介

本課將涵蓋：

- **小型語言模型 (SLM)** ——它們是甚麼、擅長甚麼，以及不擅長甚麼。
- **Microsoft Foundry Local** ——在裝置上下載及提供模型，並透過 **與 OpenAI 相容的 API**.
- **Qwen 函式呼叫模型** ——能可靠地產生工具呼叫的 SLM，讓本地 <em>代理</em> (而不只是本地聊天) 成為可能。
- **本地工具、本地 RAG 及本地 MCP** ——不依賴雲端，賦予代理各種能力。
- <strong>混合模式</strong> ——何時保留本地處理，何時使用雲端。

## 學習目標

完成本課後，你將懂得：

- 解釋 SLM 的取捨，並選擇合適的本地代理應用場景。
- 使用 Foundry Local 在本地提供 Qwen 模型服務，並透過與 OpenAI 相容的端點連接。
- 建立完全在工作站上執行、能呼叫工具的代理。
- 使用本地向量資料庫，為自己的文件加入本地 RAG (Chroma).
- 將代理連接至本地 MCP 伺服器，並思考本地/雲端混合設計。

## 先決條件

本課假設你已完成前面的課程，並熟悉：

- [工具使用](../04-tool-use/README.md) (第 4 課) 及 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- 以及 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).

你亦需要：

- 一台開發工作站。 **8 GB RAM 是實際可行的最低配置**; 16 GB 或以上會較為舒適。GPU 或 NPU 有幫助，但並非必需。
- **Microsoft Foundry Local** 已安裝 (見下方設定部分).
- Python 3.12+、儲存庫中的套件 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`、 `chromadb` 供本課使用。

## 小型語言模型：本地工作的合適工具

前沿雲端模型擁有數千億個參數，背後還有資料中心支援。SLM 只有數十億個參數，而且必須容納於手提電腦的 RAM 中。這個差異為我們設定了明確的預期。

**SLM 擅長:**

- 結構化、範圍明確的任務——分類、擷取資料，以及摘要已知文件。
- <strong>工具呼叫</strong> ——決定呼叫哪個函式，以及使用甚麼參數。
- 針對自己的資料進行快速、低成本且保護私隱的反覆測試。

**SLM 較弱於:**

- 在大型上下文中進行開放式、多步推理。
- 廣泛的世界知識 (它們接觸過的內容較少，也會遺忘更多).

因此，本地代理的制勝策略是： **讓 SLM 負責協調，讓工具處理繁重工作.** 模型不需要 <em>認識</em> 你的程式碼庫——它需要知道何時呼叫 `read_file` 及 `search_docs`。這正好能發揮 SLM 的優勢。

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

**Microsoft Foundry Local** 是一個輕量級執行環境，可完全在你的電腦上下載、管理及提供模型服務。對我們而言，它最重要的功能是提供 **與 OpenAI 相容的 HTTP 端點** ——這表示只需更改 `base_url`，OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 用戶端便能與其配合使用。你學過的所有代理建置知識都可直接沿用；只有端點從雲端轉移至 `localhost`.

Foundry Local 亦會自動為你的硬件選擇最合適的模型版本——CPU 版本、CUDA/GPU 版本或 NPU 版本——因此你不必為每台電腦手動優化。

### 設定

安裝 Foundry Local (參閱適用於你的作業系統的 [文件](https://learn.microsoft.com/azure/foundry-local/get-started) 以了解詳情)，然後確認它能正常運作：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服務啟動後，你便會有一個與 OpenAI 相容的本地端點 (通常是 `http://localhost:PORT/v1`)。筆記簿使用 `foundry-local-sdk` 下載及載入模型，並啟動端點，然後從 SDK 讀取 URL，因此你不必將連接埠寫死在程式碼中。

## Qwen 函式呼叫：為甚麼重要

代理必須能夠呼叫工具，才算是代理。許多 SLM 可以聊天，卻會產生不可靠或格式錯誤的工具呼叫。 **Qwen** 模型經過函式呼叫訓練，能穩定地產生格式正確的工具呼叫結構——這正是將本地聊天模型轉變為本地 <em>代理</em>.

流程就是你已熟悉的標準工具呼叫迴圈，只是在裝置上執行：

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

## 本地 RAG

搜尋文件是本地代理大顯身手的地方。與其寄望 SLM 已記住框架的文件，不如將文件嵌入至 <strong>本地向量資料庫</strong> ，讓代理按需擷取相關的文件片段。

我們使用 **Chroma**, ，這是一個在程序內執行的嵌入式向量儲存庫，無需管理伺服器。整個流程完全在本地執行：本地嵌入模型 → 本地向量 → 本地擷取 → 本地 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

這與第 5 課的代理式 RAG 模式相同——唯一的改變是每個元件都在你的電腦上執行。

## 本地 MCP 伺服器

[MCP](../11-agentic-protocols/README.md) 是一種傳輸機制，而非雲端服務。MCP 伺服器可以在 `stdio`上以本地程序執行，透過標準協定向代理提供工具。這讓你完全離線也能重用日益豐富的 MCP 伺服器生態系統——檔案系統存取、git 操作及資料庫查詢等。

本地的安全狀況與雲端不同，但並非沒有風險：本地 MCP 伺服器仍以你的使用者權限執行，因此應限制它可存取的範圍 (例如專案目錄，而非整個主目錄) ，並將其輸出視為需要驗證的輸入。

## 雲端與本地混合模式

本地優先不代表只能使用本地。成熟的系統會按敏感程度及難度進行路由：

| 情況 | 執行位置 |
| --- | --- |
| 敏感程式碼 / 資料或離線情況 | **本地 SLM** |
| 簡單、範圍明確的任務 | **本地 SLM** (低成本、快速) |
| 針對非敏感資料的困難多步推理 | <strong>雲端模型</strong> |
| 服務中斷期間的所有任務 | **本地 SLM** (平穩降級) |

這呼應了第 16 課的 <strong>模型路由</strong> 概念——只是現在其中一個「模型」位於你自己的電腦上。穩健的設計會在雲端不可用時回退至本地，讓代理的表現質素下降，而非完全失效。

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

## 實作練習：本地工程助手

開啟 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 並依照內容操作。你將建立一個 <strong>本地工程助手</strong> ，它完全在你的工作站上執行，並且可以：

1. <strong>呼叫工具</strong> ——透過 Foundry Local 使用 Qwen 函式呼叫。
2. <strong>執行本地檔案操作</strong> ——列出及讀取專案目錄中的檔案。
3. <strong>分析程式碼</strong> ——報告原始碼檔案的基本指標。
4. <strong>搜尋文件</strong> ——使用 Chroma 對文件資料夾執行本地 RAG。
5. **使用 MCP** ——連接至本地 MCP 伺服器 (如未設定伺服器則妥善跳過).

整個過程完全不使用雲端推理。

### 操作指南

助手透過與 OpenAI 相容的端點連接至 Foundry Local，因此代理程式碼看起來與雲端課程幾乎一樣——只有用戶端有所不同：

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

工具是一般的 Python 函式，作用範圍限於專案目錄：

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

留意沙盒檢查——即使在本地，能讀取任意路徑的工具仍是安全隱患。筆記簿將每個工具的作用範圍限制在單一專案根目錄內。

## 知識測試

在開始作業前，先測試你的理解。

**1. 說出兩個在本地而非雲端執行代理的具體原因.**

<details>
<summary>答案</summary>

以下任選兩項： <strong>私隱</strong> (程式碼和資料永不離開電腦), <strong>成本</strong> (推理不按 token 收費)，以及 <strong>離線能力</strong> (沒有網絡時仍可運作——例如在飛機上、安全設施內或服務中斷期間)。禁止將資料傳送至裝置以外的監管/合規限制，是重視私隱的常見原因。
</details>

**2. 本地代理中的 SLM 與工具應如何分工？為甚麼?**

<details>
<summary>答案</summary>

讓 SLM <strong>負責協調</strong> (決定呼叫哪個工具及使用甚麼參數) ，讓 <strong>工具處理繁重工作</strong> (讀取檔案、擷取文件及計算結果)。SLM 擅長工具選擇等範圍明確的決策，但較弱於廣泛知識和漫長的多步推理，因此依靠工具能發揮其優勢。
</details>

**3. 甚麼令雲端代理程式碼可以在 Foundry Local 中重用?**

<details>
<summary>答案</summary>

Foundry Local 提供 **與 OpenAI 相容的 HTTP 端點**. OpenAI SDK 和 Agent Framework 的 OpenAI 用戶端只需更改 `base_url` (並使用本地佔位 API 金鑰)，便能與其配合使用。代理程式碼的其他部分均維持不變。
</details>

**4. 為甚麼我們特別使用 Qwen 函式呼叫模型，而不是任意 SLM?**

<details>
<summary>答案</summary>

因為代理必須產生可靠且格式正確的 <strong>工具呼叫</strong>. 許多 SLM 可以聊天，卻會產生格式錯誤或不一致的工具呼叫結構。Qwen 模型經過函式呼叫訓練，能穩定地產生工具呼叫，這正是將本地聊天模型轉變為可運作本地代理的關鍵。
</details>

**5. 在本地 RAG 流程中，哪些元件在電腦上執行?**

<details>
<summary>答案</summary>

全部元件：嵌入模型、向量資料庫 (磁碟上的 Chroma)、擷取步驟及 SLM。文件在本地嵌入、儲存及擷取，並由本地模型進行推理——沒有任何元件接觸雲端。
</details>

**6. 本地 MCP 伺服器在你的電腦上執行，這是否代表它自動安全？你仍應採取甚麼預防措施?**

<details>
<summary>答案</summary>

不是。本地 MCP 伺服器以你的使用者權限執行，因此你能存取的東西，它也能存取。應將其作用範圍限制在所需的範圍內 (例如單一專案目錄，而非整個主目錄) ，並將其輸出視為輸入，在依據輸出採取行動前先加以驗證。
</details>

**7. 描述一條包含本地模型的合理混合路由規則.**

<details>
<summary>答案</summary>

將敏感或離線請求路由至本地 SLM；為了速度和成本，將簡單且範圍明確的任務路由至本地 SLM；將針對非敏感資料的困難多步推理路由至雲端模型；雲端不可用時則回退至本地 SLM，讓代理平穩降級而非失效。這就是模型路由 (第 16 課) ，並以本地電腦作為其中一個模型的執行位置。
</details>

**8. 執行本課本地代理的實際最低 RAM 配置是多少？更多 RAM 有甚麼好處?**

<details>
<summary>答案</summary>

約 **8 GB** 是實際可行的最低配置；16 GB 或以上會較為舒適。更多 RAM 可讓你執行更大、能力更強的模型，並在記憶體中保留更多上下文。GPU 或 NPU 能加快推理，但並非必需——沒有加速器時，Foundry Local 會選擇 CPU 版本。
</details>

## 作業

將本地工程助手擴展為 <strong>本地文件審閱助手</strong> ，用於你選擇的一個小型專案 (如有需要，可使用此儲存庫的其中一個課程資料夾).

你提交的作品應：

1. **為真實文件/程式碼資料夾建立索引** 並存入 Chroma (至少五個檔案).
2. **新增一個 `find_todos` 工具**，掃描專案中的 `TODO`/`FIXME` 註解，並連同檔案和行號一併傳回 — 同時保留與 `read_file` 相同的沙盒檢查。
3. <strong>向代理程式提出三個問題</strong>，要求它結合使用工具：一個純粹的 RAG 問題、一個需要讀取特定檔案的問題，以及一個需要尋找 TODO 的問題。
4. <strong>進行測量</strong>：記錄三個回應各自所需的時間，並在 markdown 儲存格中註明。評論延遲對你預期的工作流程是否可以接受。

然後用一小段文字說明<strong>你會將哪些內容移至雲端，以及會為這個審查工具保留哪些內容在本機</strong>，並解釋原因。評核重點是本機元件是否正確連接，以及你的混合式推理是否合理 — 而非模型品質。

## 摘要

在本課中，你建立了一個完全在自己的電腦上執行的代理程式：

- **SLM** 以較窄的涵蓋範圍，換取私隱、低成本和離線運作 — 當它們<strong>協調工具</strong>，而非自行承載所有知識時，表現尤為出色。
- **Foundry Local** 透過<strong>與 OpenAI 相容的端點</strong>在裝置上提供模型服務，因此只需一行變更，雲端代理程式程式碼便可直接沿用。
- <strong>Qwen 函數呼叫模型</strong>令可靠的本機工具呼叫成為可能，從而也讓本機<em>代理程式</em>得以實現。
- **本機 RAG**（Chroma）和<strong>本機 MCP</strong>讓代理程式無需離開電腦便具備所需能力。
- <strong>混合式模式</strong>讓你可以根據敏感程度和難度進行路由，並在需要時以本機作為順暢的後備方案。

這完成了部署的整個過程：第 16 課將代理程式擴展至 Microsoft Foundry，而本課則將其縮減至單一工作站。下一課將探討如何確保已部署的代理程式安全。

## 延伸資源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 說明文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 說明文件</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函數呼叫說明文件</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">模型上下文協定 (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量資料庫</a>

## 上一課

[部署可擴展的代理程式](../16-deploying-scalable-agents/README.md)

## 下一課

[確保 AI 代理程式安全](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->