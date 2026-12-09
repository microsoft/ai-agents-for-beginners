# 使用 Microsoft Foundry Local 和 Qwen 建立本機 AI 代理

![建立本機 AI 代理](../../../translated_images/zh-HK/lesson-17-thumbnail.f86434c595a408fc.webp)

上一課將代理 <em>向上</em> 擴展至雲端。本課則將它們帶 <em>回</em> 單一電腦上。完成本課後，你將擁有一個能夠推理、呼叫工具、讀取檔案及搜尋文件的工程助理， **完全不需要呼叫雲端推論.**

為甚麼要這樣做？以下三個原因在實際工程工作中經常出現：

- **私隱.** 程式碼和文件永遠不會離開電腦。提示、程式碼片段和客戶資料均不會傳出網絡邊界。
- **成本.** 本機推論不會按 token 收費。你可以整天反覆改進，只需支付電費。
- **離線.** 無論在飛機上、安全設施內，還是服務中斷期間，代理仍然可以運作。

代價是你要以在 CPU、GPU 或 NPU 上運行的 **小型語言模型 (SLM)** 取代最先進的雲端模型。本課旨在探討如何在這些限制下建立 <em>優秀</em> 的代理，而不是假裝限制不存在。

## 簡介

本課將涵蓋：

- **小型語言模型 (SLM)** — 它們是甚麼、擅長甚麼，以及不擅長甚麼。
- **Microsoft Foundry Local** — 在裝置上下載及提供模型服務的執行環境，並提供 **相容 OpenAI 的 API**.
- **Qwen 函式呼叫模型** — 能夠可靠地產生工具呼叫的 SLM，令本機 <em>代理</em> (而不只是本機聊天) 成為可能。
- **本機工具、本機 RAG 和本機 MCP** — 不依賴雲端，賦予代理各種能力。
- <strong>混合模式</strong> — 何時應留在本機處理，何時應使用雲端。

## 學習目標

完成本課後，你將懂得：

- 解釋 SLM 的取捨，並選擇合適的本機代理用途。
- 使用 Foundry Local 在本機提供 Qwen 模型服務，並透過相容 OpenAI 的端點連線。
- 建立一個完全在工作站上運行、能夠呼叫工具的代理。
- 使用本機向量資料庫，為自己的文件加入本機 RAG (Chroma).
- 將代理連接至本機 MCP 伺服器，並思考本機/雲端混合設計。

## 先決條件

本課假設你已完成之前的課程，並熟悉：

- [工具使用](../04-tool-use/README.md) (第 4 課) 及 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).

你亦需要：

- 一部開發工作站。 **8 GB RAM 是切實可行的最低要求**; 16 GB 或以上則較為充裕。GPU 或 NPU 會有幫助，但並非必需。
- **Microsoft Foundry Local** 已安裝 (請參閱下方的設定部分).
- Python 3.12+、儲存庫中的套件 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`和 `chromadb` ，供本課使用。

## 小型語言模型：本機工作的合適工具

最先進的雲端模型擁有數千億個參數，背後有資料中心支援。SLM 則只有數十億個參數，必須能夠放進手提電腦的 RAM。這種差異為我們設定了明確的期望。

**SLM 擅長:**

- 有結構、範圍明確的任務，例如分類、擷取及摘要已知文件。
- <strong>工具呼叫</strong> — 決定要呼叫哪個函式，以及使用哪些參數。
- 以自己的資料快速、低成本及私密地反覆改進。

**SLM 較不擅長:**

- 跨越大型上下文的開放式、多步推理。
- 廣泛的世界知識 (它們接觸過的資訊較少，也會遺忘更多).

因此，本機代理的最佳策略是： **讓 SLM 負責協調，讓工具處理繁重工作.** 模型不需要 <em>熟悉</em> 你的程式碼庫，而是要知道何時呼叫 `read_file` 和 `search_docs`。這正好發揮 SLM 的長處。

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

**Microsoft Foundry Local** 是一個輕量級執行環境，完全在你的電腦上下載、管理及提供模型服務。對我們而言，它最重要的功能是提供 **相容 OpenAI 的 HTTP 端點** — 這代表 OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 用戶端只需更改 `base_url`便可與它配合使用。你學過的所有代理建立知識都可以直接套用；唯一的改變是端點由雲端轉至 `localhost`.

Foundry Local 亦會自動為你的硬件選擇最合適的模型版本：CPU 版本、CUDA/GPU 版本或 NPU 版本，因此你不必逐部電腦手動優化。

### 設定

安裝 Foundry Local (請參閱適用於你的作業系統的 [文件](https://learn.microsoft.com/azure/foundry-local/get-started) 以了解詳情)，然後確認它正常運作：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服務運行後，你便擁有一個相容 OpenAI 的本機端點 (通常是 `http://localhost:PORT/v1`)。Notebook 使用 `foundry-local-sdk` 下載及載入模型並啟動端點，然後從 SDK 讀取 URL，因此你不必將連接埠硬編碼。

## Qwen 函式呼叫：為何重要

代理必須能夠呼叫工具，才算是真正的代理。許多 SLM 雖然能聊天，卻會產生不可靠或格式錯誤的工具呼叫。 **Qwen** 模型經過函式呼叫訓練，能夠一致地產生格式正確的工具呼叫結構，正是這點將本機聊天模型變成本機 <em>代理</em>.

流程就是你已熟悉的標準工具呼叫循環，只是改為在裝置上運行：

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

搜尋文件是本機代理大顯身手的地方。與其寄望 SLM 記住框架文件，不如將文件嵌入 <strong>本機向量資料庫</strong> ，讓代理按需擷取相關片段。

我們使用 **Chroma**, ，這是一個在程式行程內運行的嵌入式向量儲存，無需管理伺服器。整個流程均在本機進行：本機嵌入模型 → 本機向量 → 本機擷取 → 本機 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

這與第 5 課的代理式 RAG 模式相同，唯一的分別是每個元件都在你的電腦上運行。

## 本機 MCP 伺服器

[MCP](../11-agentic-protocols/README.md) 是一種傳輸機制，而非雲端服務。MCP 伺服器可以透過 `stdio`作為本機行程運行，透過標準協定向代理提供工具。這讓你能夠完全離線重用日益壯大的 MCP 伺服器生態系統，包括檔案系統存取、git 操作及資料庫查詢。

本機的安全考量與雲端不同，但並非不存在：本機 MCP 伺服器仍以你的使用者權限運行，因此要限制它可存取的範圍 (例如專案目錄，而非整個家目錄) ，並將其輸出視為需要驗證的輸入。

## 雲端與本機混合模式

本機優先不代表只能使用本機。成熟的系統會按敏感程度和難度分流：

| 情況 | 運行位置 |
| --- | --- |
| 敏感程式碼 / 資料或離線情況 | **本機 SLM** |
| 簡單、範圍明確的任務 | **本機 SLM** (低成本、快速) |
| 涉及非敏感資料的困難多步推理 | <strong>雲端模型</strong> |
| 服務中斷期間的所有任務 | **本機 SLM** (平穩降級) |

這與第 16 課的 <strong>模型路由</strong> 概念相同，分別是其中一個「模型」現在是你自己的電腦。穩健的設計會在雲端不可用時切換至本機，讓代理的質素下降，而非完全失效。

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

開啟 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 並依照內容操作。你將建立一個 <strong>本機工程助理</strong> ，完全在你的工作站上運行，並能夠：

1. <strong>呼叫工具</strong> — 透過 Foundry Local 使用 Qwen 函式呼叫。
2. <strong>執行本機檔案操作</strong> — 列出及讀取專案目錄中的檔案。
3. <strong>分析程式碼</strong> — 報告原始碼檔案的基本指標。
4. <strong>搜尋文件</strong> — 使用 Chroma 對文件資料夾進行本機 RAG。
5. **使用 MCP** — 連接至本機 MCP 伺服器 (如未設定伺服器則平穩跳過).

整個過程均不使用雲端推論。

### 操作示範

助理透過相容 OpenAI 的端點連接至 Foundry Local，因此代理程式碼與雲端課程中的幾乎一樣，只有用戶端不同：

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

工具是限定在專案目錄範圍內的一般 Python 函式：

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

留意沙箱檢查：即使在本機，能讀取任意路徑的工具仍然構成風險。Notebook 將每個工具的範圍限制在單一專案根目錄內。

## 知識檢測

進入作業前，先測試你的理解。

**1. 說出兩個在本機而非雲端運行代理的具體原因.**

<details>
<summary>答案</summary>

以下任選兩項： <strong>私隱</strong> (程式碼和資料不會離開電腦), <strong>成本</strong> (推論不會按 token 收費)，以及 <strong>離線能力</strong> (無需網絡也能運作，例如在飛機上、安全設施內或服務中斷期間)。禁止將資料傳離裝置的法規/合規限制，是重視私隱的常見原因。
</details>

**2. 在本機代理中，建議如何劃分 SLM 與工具的工作，為甚麼?**

<details>
<summary>答案</summary>

讓 SLM <strong>負責協調</strong> (決定要呼叫哪個工具以及使用哪些參數) ，並讓 <strong>工具處理繁重工作</strong> (讀取檔案、擷取文件及計算結果)。SLM 擅長工具選擇等範圍明確的決策，但在廣泛知識和長篇多步推理方面較弱，因此依靠工具能發揮其長處。
</details>

**3. 為甚麼可以在 Foundry Local 重用雲端代理程式碼?**

<details>
<summary>答案</summary>

Foundry Local 提供 **相容 OpenAI 的 HTTP 端點**. OpenAI SDK 和 Agent Framework 的 OpenAI 用戶端只需更改 `base_url` (並使用本機佔位 API 金鑰)，便可與它配合使用。代理程式碼的其他部分均維持不變。
</details>

**4. 為甚麼我們特別使用 Qwen 函式呼叫模型，而不是任意 SLM?**

<details>
<summary>答案</summary>

因為代理必須產生可靠、格式正確的 <strong>工具呼叫</strong>. 許多 SLM 雖然能聊天，卻會產生格式錯誤或不一致的工具呼叫結構。Qwen 模型經過函式呼叫訓練，能一致地產生工具呼叫，從而將本機聊天模型變成可運作的本機代理。
</details>

**5. 在本機 RAG 流程中，哪些元件在電腦上運行?**

<details>
<summary>答案</summary>

所有元件：嵌入模型、向量資料庫 (磁碟上的 Chroma)、擷取步驟及 SLM。文件在本機嵌入、儲存及擷取，並由本機模型進行推理，沒有任何元件會接觸雲端。
</details>

**6. 本機 MCP 伺服器在你的電腦上運行，這是否代表它自動安全？你仍應採取甚麼預防措施?**

<details>
<summary>答案</summary>

不是。本機 MCP 伺服器以你的使用者權限運行，因此可以存取你能存取的任何內容。應將其範圍限制在所需的地方 (例如單一專案目錄，而非整個家目錄) ，並將其輸出視為輸入，在採取行動前加以驗證。
</details>

**7. 描述一條包含本機模型的合理混合路由規則.**

<details>
<summary>答案</summary>

將敏感或離線請求路由至本機 SLM；為兼顧速度和成本，將簡單、範圍明確的任務路由至本機 SLM；將涉及非敏感資料的困難多步推理路由至雲端模型；雲端不可用時則切換至本機 SLM，讓代理平穩降級而非失效。這是模型路由 (第 16 課) ，其中本機電腦是模型之一。
</details>

**8. 運行本課的本機代理，切實可行的最低 RAM 容量是多少？更多 RAM 有甚麼好處?**

<details>
<summary>答案</summary>

約 **8 GB** 是切實可行的最低要求；16 GB 或以上則較為充裕。更多 RAM 可讓你運行更大、能力更強的模型，並在記憶體中保留更多上下文。GPU 或 NPU 可加快推論，但並非必需；沒有加速器時，Foundry Local 會選擇 CPU 版本。
</details>

## 作業

將本機工程助理擴展為 <strong>本機文件審閱助理</strong> ，用於你自行選擇的小型專案 (如有需要，可使用此儲存庫中的其中一個課程資料夾).

你的提交內容應包括：

1. **將真實的文件/程式碼資料夾** 索引至 Chroma (至少五個檔案).
2. **新增一個 `find_todos` 工具**，掃描專案中的 `TODO`/`FIXME` 註解，並連同檔案和行號一併傳回 — 同時沿用 `read_file` 的相同沙盒檢查。
3. <strong>向代理程式提出三個問題</strong>，要求它結合使用工具：一個純 RAG 問題、一個需要讀取特定檔案的問題，以及一個需要尋找 TODO 的問題。
4. <strong>進行測量</strong>：記錄三個回應各自所需的時間，並在 markdown 儲存格中註明。評論一下，就你預期的工作流程而言，延遲是否可以接受。

然後寫一段簡短文字，說明對這個程式碼審查員而言，**你會把哪些部分移到雲端，以及哪些部分會保留在本機**，並解釋原因。評分重點是本機元件是否正確連接，以及你的混合式推理是否合理 — 而非模型品質。

## 摘要

在本課中，你建立了一個完全在自己的電腦上執行的代理程式：

- <strong>小型語言模型（SLM）</strong>以廣度換取私隱、成本效益和離線運作能力 — 當它們負責<strong>協調工具</strong>，而非自行承載所有知識時，表現尤其出色。
- <strong>Foundry Local</strong>透過<strong>兼容 OpenAI 的端點</strong>在裝置上提供模型服務，因此你的雲端代理程式程式碼只需一行修改便可沿用。
- <strong>Qwen 函數呼叫模型</strong>讓可靠的本機工具呼叫成為可能，因此亦令本機<em>代理程式</em>成為可能。
- **本機 RAG**（Chroma）和<strong>本機 MCP</strong>讓代理程式具備各種能力，而無需離開電腦。
- <strong>混合模式</strong>讓你可按敏感度和難度進行路由，並以本機作為順暢的後備方案。

這就完成了部署之旅：第 16 課將代理程式擴展至 Microsoft Foundry，而本課則將它們縮小至單一工作站。下一課將探討如何保障已部署代理程式的安全。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函數呼叫文件</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">模型上下文協定（MCP）</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量資料庫</a>

## 上一課

[部署可擴展的代理程式](../16-deploying-scalable-agents/README.md)

## 下一課

[保障 AI 代理程式安全](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->