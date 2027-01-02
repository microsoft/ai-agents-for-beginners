# 使用 Microsoft Foundry Local 和 Qwen 建立本機 AI 代理程式

![建立本機 AI 代理程式](../../../translated_images/zh-TW/lesson-17-thumbnail.f86434c595a408fc.webp)

上一課將代理程式擴展 <em>到</em> 雲端。本課則將它們 <em>帶回</em> 單一機器上。課程結束時，你將擁有一個可運作的工程助理，能進行推理、呼叫工具、讀取檔案及搜尋文件， **完全不進行雲端推論.**

為什麼要這麼做？以下三個原因，在實際工程工作中很常見：

- **隱私.** 程式碼和文件絕不會離開這台機器。沒有任何提示、程式碼片段或客戶資料會跨越網路邊界。
- **成本.** 本機推論不會按 token 計費。你可以整天反覆嘗試，費用只有電費。
- **離線.** 在飛機上、安全設施內，或服務中斷期間，代理程式仍可運作。

但代價是，你要放棄前沿雲端模型，改用在 CPU、GPU 或 NPU 上執行的 **小型語言模型 (SLM)** 。本課將介紹如何打造能在這項限制下 <em>發揮良好</em> 效能的代理程式，而不是假裝限制不存在。

## 簡介

本課將涵蓋：

- **小型語言模型 (SLM)** ——它們是什麼、擅長什麼，以及不擅長什麼。
- **Microsoft Foundry Local** ——在裝置上下載並提供模型服務的執行階段，透過 **與 OpenAI 相容的 API**.
- **Qwen 函式呼叫模型** ——能可靠產生工具呼叫的 SLM，讓本機 <em>代理程式</em> (不只是本機聊天) 成為可能。
- **本機工具、本機 RAG 和本機 MCP** ——讓代理程式具備能力，而不需仰賴雲端。
- <strong>混合式模式</strong> ——何時留在本機，何時使用雲端。

## 學習目標

完成本課後，你將了解如何：

- 說明 SLM 的取捨，並選擇適合本機代理程式的應用情境。
- 使用 Foundry Local 在本機提供 Qwen 模型服務，並透過與 OpenAI 相容的端點連線。
- 建立完全在工作站上執行的工具呼叫代理程式。
- 使用本機向量資料庫，針對自己的文件新增本機 RAG (Chroma).
- 將代理程式連線至本機 MCP 伺服器，並思考混合式本機與/雲端的設計。

## 先備條件

本課假設你已完成前面的課程，並熟悉以下內容：

- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理程式通訊協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- Microsoft [Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).

你還需要：

- 開發用工作站。 **8 GB RAM 是實際可行的最低需求**; 16 GB 以上用起來更寬裕。有 GPU 或 NPU 會有幫助，但並非必要。
- **Microsoft Foundry Local** 已安裝 (請參閱下方的設定章節).
- Python 3.12 以上版本，以及儲存庫中的套件 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`，還有 `chromadb` 本課會用到的套件。

## 小型語言模型：適合本機工作的工具

前沿雲端模型有數千億個參數，背後還有資料中心支援。SLM 則只有數十億個參數，而且必須放進筆記型電腦的 RAM。這個差異讓我們能清楚設定合理的期待。

**SLM 擅長:**

- 結構明確、範圍有限的任務，例如分類、擷取，以及摘要已知文件。
- <strong>工具呼叫</strong> ——決定要呼叫哪個函式，以及要帶入哪些引數。
- 使用自己的資料，快速、低成本且私密地反覆嘗試。

**SLM 較不擅長:**

- 跨越大量脈絡、開放式且需要多步驟推理的任務。
- 廣泛的世界知識 (它們接觸過的內容較少，也更容易忘記).

因此，本機代理程式的成功策略是： **讓 SLM 負責協調，讓工具負責繁重工作.** 模型不需要 <em>了解</em> 你的程式碼庫，只需要知道何時呼叫 `read_file` 以及 `search_docs`。這正好發揮了 SLM 的優勢。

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

**Microsoft Foundry Local** 是一種輕量級執行階段，可在你的機器上下載、管理並提供模型服務。對我們而言，它最重要的特色是會公開一個 **與 OpenAI 相容的 HTTP 端點** ——這表示 OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 用戶端都能透過修改 `base_url`即可使用。你學過的代理程式建置方法都能直接沿用；唯一改變的是端點從雲端移至 `localhost`.

Foundry Local 也會自動為你的硬體選擇最佳的模型版本——CPU 版本、CUDA/GPU 版本或 NPU 版本——因此你不必針對每台機器手動最佳化。

### 設定

安裝 Foundry Local (請參閱 [文件](https://learn.microsoft.com/azure/foundry-local/get-started) 中適用於你作業系統的說明)，然後確認安裝正常：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服務啟動後，你就會有一個本機且與 OpenAI 相容的端點 (通常是 `http://localhost:PORT/v1`)。此筆記本會使用 `foundry-local-sdk` 下載並載入模型，也會啟動端點本身，接著從 SDK 讀取 URL，因此你不必將連接埠寫死在程式碼中。

## Qwen 函式呼叫：為什麼重要

代理程式必須能呼叫工具，才稱得上代理程式。許多 SLM 能聊天，卻無法可靠地產生格式正確的工具呼叫。 **Qwen** 模型經過函式呼叫訓練，能持續輸出格式正確的工具呼叫結構——這正是將本機聊天模型轉變為本機 <em>代理程式</em>.

的關鍵。流程就是你已熟悉的標準工具呼叫迴圈，只不過是在裝置上執行：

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

文件搜尋是本機代理程式最能發揮作用的地方。與其期待 SLM 記住框架文件，不如將文件嵌入 <strong>本機向量資料庫</strong> ，讓代理程式在需要時擷取相關區塊。

我們使用 **Chroma**, ，這是一種嵌入式向量儲存庫，可在程序內執行，無需管理伺服器。整個流程都在本機完成：本機嵌入模型 → 本機向量 → 本機檢索 → 本機 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

這與第 5 課的代理式 RAG 模式相同，唯一差別是每個元件都在你的機器上執行。

## 本機 MCP 伺服器

[MCP](../11-agentic-protocols/README.md) 是一種傳輸方式，而不是雲端服務。MCP 伺服器可以作為本機程序執行於 `stdio`，並透過標準通訊協定向代理程式公開工具。這讓你能完全離線重複使用日益豐富的 MCP 伺服器生態系，例如檔案系統存取、git 操作和資料庫查詢。

本機環境的安全狀況與雲端不同，但並非毫無風險：本機 MCP 伺服器仍會以你的使用者權限執行，因此要限制它能存取的範圍 (例如指定專案目錄，而非整個家目錄) 並將它的輸出視為需要驗證的輸入。

## 雲端與本機的混合式模式

本機優先不代表只能在本機執行。成熟的系統會依敏感度和難度分流：

| 情境 | 執行位置 |
| --- | --- |
| 敏感程式碼 / 資料或離線狀態 | **本機 SLM** |
| 簡單、範圍有限的任務 | **本機 SLM** (成本低、速度快) |
| 針對非敏感資料進行困難的多步驟推理 | <strong>雲端模型</strong> |
| 服務中斷期間的所有工作 | **本機 SLM** (平順降級) |

這與第 16 課的 <strong>模型路由</strong> 概念相呼應，不過現在其中一個「模型」就是你自己的機器。穩健的設計會在雲端無法使用時退回本機，讓代理程式的品質降低，而不是完全失效。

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

## 實作實驗：本機工程助理

開啟 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 並依照內容操作。你將打造一個 <strong>本機工程助理</strong> ，完全在工作站上執行，並能：

1. <strong>呼叫工具</strong> ——透過 Foundry Local 使用 Qwen 函式呼叫。
2. <strong>執行本機檔案操作</strong> ——列出並讀取專案目錄中的檔案。
3. <strong>分析程式碼</strong> ——回報來源檔案的基本指標。
4. <strong>搜尋文件</strong> ——使用 Chroma，對文件資料夾執行本機 RAG。
5. **使用 MCP** ——連線至本機 MCP 伺服器 (若未設定伺服器，則會優雅略過).

整個過程完全不會使用雲端推論。

### 操作說明

助理會透過與 OpenAI 相容的端點連線至 Foundry Local，因此代理程式程式碼看起來幾乎和雲端課程中的相同——只有用戶端不同：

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

這些工具是一般的 Python 函式，並限制在專案目錄內：

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

請留意沙箱檢查——即使在本機，能讀取任意路徑的工具仍有風險。此筆記本會將每個工具限制在單一專案根目錄內。

## 知識測驗

繼續進入作業之前，先測試你對內容的理解。

**1. 說出兩個在本機而非雲端執行代理程式的具體理由.**

<details>
<summary>答案</summary>

以下任兩項： <strong>隱私</strong> (程式碼和資料不會離開機器), <strong>成本</strong> (無須支付按 token 計算的推論費用)以及 <strong>離線能力</strong> (沒有網路也能運作，例如在飛機上、安全設施內或服務中斷期間)。法規/合規限制（禁止將資料傳送到裝置外）也是常見的隱私需求原因。
</details>

**2. 在本機代理程式中，建議如何分配 SLM 與工具的工作，為什麼？?**

<details>
<summary>答案</summary>

讓 SLM 負責 <strong>協調</strong> (決定要呼叫哪個工具，以及要帶入哪些引數) 並讓 <strong>工具負責繁重工作</strong> (例如讀取檔案、擷取文件和計算結果)。SLM 擅長工具選擇等範圍有限的決策，但較不擅長廣泛知識和長鏈的多步驟推理，因此仰賴工具能發揮它們的長處。
</details>

**3. Foundry Local 的什麼特性讓雲端代理程式程式碼得以重複使用？?**

<details>
<summary>答案</summary>

Foundry Local 會提供 **與 OpenAI 相容的 HTTP 端點**. OpenAI SDK 和 Agent Framework 的 OpenAI 用戶端只要修改 `base_url` (並使用本機佔位 API 金鑰)即可使用。代理程式程式碼的其他部分都維持不變。
</details>

**4. 為什麼特別使用 Qwen 函式呼叫模型，而不是任意 SLM？?**

<details>
<summary>答案</summary>

因為代理程式必須可靠地產生格式正確的 <strong>工具呼叫</strong>. 許多 SLM 能聊天，卻會輸出格式錯誤或不一致的工具呼叫結構。Qwen 模型經過函式呼叫訓練，能持續產生一致的工具呼叫，這才能將本機聊天模型轉變為可運作的本機代理程式。
</details>

**5. 在本機 RAG 流程中，哪些元件會在這台機器上執行？?**

<details>
<summary>答案</summary>

全部：嵌入模型、向量資料庫 (Chroma，儲存在磁碟上)、檢索步驟，以及 SLM。文件會在本機嵌入、儲存在本機、於本機擷取，再交由本機模型推理——沒有任何元件會接觸雲端。
</details>

**6. 本機 MCP 伺服器在你的機器上執行。這代表它自動安全嗎？你仍應採取什麼預防措施？?**

<details>
<summary>答案</summary>

不安全。本機 MCP 伺服器會以你的使用者權限執行，因此你能存取的任何內容，它也都能存取。請將它限制在所需範圍內 (例如只允許存取單一專案目錄，而不是整個家目錄) 並在採取行動前，將它的輸出視為需要驗證的輸入。
</details>

**7. 說明一項合理的混合式路由規則，其中包含本機模型.**

<details>
<summary>答案</summary>

將敏感或離線請求導向本機 SLM；為了速度和成本，將簡單且範圍有限的任務導向本機 SLM；將非敏感資料的困難多步驟推理導向雲端模型；若雲端無法使用，則退回本機 SLM，讓代理程式平順降級而非失效。這就是第 16 課的模型路由 (第 16 課) 其中本機機器是其中一個模型。
</details>

**8. 執行本課本機代理程式的實際最低 RAM 需求是多少？增加 RAM 又有什麼好處？?**

<details>
<summary>答案</summary>

約 **8 GB** 是實際可行的最低需求；16 GB 以上用起來更寬裕。增加 RAM 可讓你執行更大型、能力更強的模型，並在記憶體中保留更多脈絡。有 GPU 或 NPU 能加快推論，但並非必要——若沒有可用的加速器，Foundry Local 會選擇 CPU 版本。
</details>

## 作業

將本機工程助理擴充為 <strong>本機文件審查工具</strong> 用於你選擇的小型專案 (也可以使用此儲存庫中的任一課程資料夾).

你的成果應包含：

1. **將實際的文件/程式碼資料夾** 索引至 Chroma (至少五個檔案).
2. **新增一個 `find_todos` tool** 掃描專案中的 `TODO`/`FIXME` 註解，並連同檔案和行號一起回傳 — 同時維持與相同的沙箱檢查。 `read_file`.
3. <strong>向代理程式提出三個問題</strong> 迫使它結合使用多種工具：一個純 RAG 問題、一個需要讀取特定檔案的問題，以及一個需要找出 TODO 的問題。
4. <strong>進行測量</strong>: 為三個回應分別計時，並將時間記錄在 Markdown 儲存格中。請評論這些延遲對你預期的工作流程而言是否可以接受。

接著寫一小段文字，說明 **你會將哪些內容移至雲端，哪些內容留在本機** 供這個審查者使用，以及原因。評量重點在於本機元件是否正確串接，以及你的混合式推理是否合理，而非模型品質。

## 摘要

在本課程中，你建立了一個完全在自己的電腦上執行的代理程式：

- **小型語言模型（SLM）** 以功能廣度換取隱私、成本優勢和離線運作能力，並且在 <strong>協調工具</strong> 而非自行承載所有知識時，最能發揮所長。
- **Foundry Local** 會在裝置上透過 **與 OpenAI 相容的端點**, 提供模型服務，因此只需一行變更，你的雲端代理程式程式碼就能沿用。
- **Qwen 函式呼叫模型** 讓可靠的本機工具呼叫成為可能，進而使本機 <em>代理程式</em> 得以實現。
- **本機 RAG** (Chroma) 和 **本機 MCP** 讓代理程式具備能力，同時不離開這台電腦。
- <strong>混合式模式</strong> 可依敏感度和難度選擇路由，並以本機作為彈性的備援方案。

至此，部署歷程告一段落：第 16 課將代理程式擴展至 Microsoft Foundry，而本課則將它縮小到單一工作站。下一課將探討如何確保已部署代理程式的安全。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函式呼叫文件</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量資料庫</a>

## 上一課

[部署可擴展的代理程式](../16-deploying-scalable-agents/README.md)

## 下一課

[保護 AI 代理程式的安全](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->