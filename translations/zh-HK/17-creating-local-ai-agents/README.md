# 使用 Microsoft Foundry Local 和 Qwen 建立本機 AI 代理程式

![建立本機 AI 代理程式](../../../translated_images/zh-HK/lesson-17-thumbnail.f86434c595a408fc.webp)

上一課將代理程式擴展 <em>至更大規模</em> 雲端。今課則將它們帶 <em>回</em> 單一部機上。完成後，你將擁有一個可運作的工程助理，能夠推理、呼叫工具、讀取檔案，以及搜尋文件—— **完全不需進行任何雲端推理呼叫.**

為甚麼要這樣做？以下三個原因在實際工程工作中經常出現：

- **私隱.** 程式碼和文件永遠不會離開這部機。沒有提示、程式碼片段或客戶資料會越過網絡邊界。
- **成本.** 本機推理沒有按 token 計費。你可以整天反覆試驗，成本只需付電費。
- **離線.** 在飛機上、保安嚴密的設施內，或服務中斷期間，代理程式仍然可以運作。

不過，代價是你要放棄前沿雲端模型，改用在 CPU、GPU 或 NPU 上運行的 **小型語言模型 (SLM)** 。這課會講解如何建立在這項限制下仍然 <em>出色</em> 的代理程式，而非假裝限制不存在。

## 簡介

本課會涵蓋：

- **小型語言模型 (SLM)** ——它們是甚麼、擅長甚麼，以及不擅長甚麼。
- **Microsoft Foundry Local** ——一個會下載模型並在裝置上提供服務的執行環境，透過 **與 OpenAI 相容的 API**.
- **Qwen 函數呼叫模型** ——能夠可靠地產生工具呼叫的 SLM，這正是令本機 <em>代理程式</em> (不只是本機聊天) 成為可能的關鍵。
- **本機工具、本機 RAG 和本機 MCP** ——讓代理程式具備能力，而無需使用雲端。
- <strong>混合模式</strong> ——何時應留在本機，何時應使用雲端。

## 學習目標

完成本課後，你將知道如何：

- 解釋 SLM 的取捨，並選擇合適的本機代理程式應用情境。
- 使用 Foundry Local 在本機提供 Qwen 模型服務，並透過與 OpenAI 相容的端點連接模型。
- 建立完全在工作站上運行的工具呼叫代理程式。
- 使用本機向量資料庫，在自己的文件上加入本機 RAG (Chroma).
- 將代理程式連接至本機 MCP 伺服器，並思考混合式本機與/雲端設計。

## 先決條件

本課假設你已完成之前的課程，並熟悉以下內容：

- [工具使用](../04-tool-use/README.md) (第 4 課) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 課).
- [代理程式協定 / MCP](../11-agentic-protocols/README.md) (第 11 課).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 課).

你還需要：

- 一部開發工作站。 **8 GB RAM 是實際可行的最低要求**; 16 GB 或以上會較為充裕。GPU 或 NPU 有幫助，但並非必需。
- **Microsoft Foundry Local** 已安裝 (請參閱下方的設定部分).
- Python 3.12 或更新版本，以及程式碼庫中的套件 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`和 `chromadb` 供本課使用。

## 小型語言模型：本機工作的合適工具

前沿雲端模型有數千億個參數，並由資料中心支援。SLM 只有數十億個參數，而且必須放進筆記型電腦的 RAM。這種差異令我們可以清楚訂立期望。

**SLM 擅長：:**

- 結構化、範圍明確的工作——分類、擷取，以及摘要已知文件。
- <strong>工具呼叫</strong> ——決定要呼叫哪個函數，以及要使用甚麼引數。
- 在自己的資料上快速、低成本、私隱度高地反覆試驗。

**SLM 較弱的方面：:**

- 開放式、多步驟、跨大型上下文的推理。
- 廣泛的世界知識 (它們接觸過的內容較少，也較容易忘記).

因此，本機代理程式的制勝策略是： **讓 SLM 負責協調，讓工具處理繁重工作.** 模型不需要 <em>了解</em> 你的程式碼庫——它只需要知道何時呼叫 `read_file` 以及 `search_docs`。這正好發揮 SLM 的長處。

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

**Microsoft Foundry Local** 是一個輕巧的執行環境，可完全在你的裝置上下載、管理和提供模型服務。對我們而言，它最重要的功能是提供 **與 OpenAI 相容的 HTTP 端點** ——這表示 OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 用戶端只需更改 `base_url`，就能使用這個端點。你學過的所有代理程式建構知識都可直接沿用；唯一改變的是端點從雲端移到 `localhost`.

此外，Foundry Local 會自動為你的硬件選擇最合適的模型版本——CPU、CUDA/GPU 或 NPU 版本——因此你無須針對每部機器手動最佳化。

### 設定

安裝 Foundry Local (請參閱 [文件](https://learn.microsoft.com/azure/foundry-local/get-started) 了解你的作業系統的安裝方法)，然後確認服務正常運作：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服務啟動後，你就會有一個本機、與 OpenAI 相容的端點 (通常為 `http://localhost:PORT/v1`)。筆記本會使用 `foundry-local-sdk` 下載並載入模型，以及啟動端點本身，然後從 SDK 讀取網址，因此你無須硬編碼連接埠。

## Qwen 函數呼叫：為何重要

代理程式必須能夠呼叫工具，才算是真正的代理程式。許多 SLM 可以聊天，但產生的工具呼叫並不可靠，格式也不正確。 **Qwen** 模型經過函數呼叫訓練，能穩定地輸出格式正確的工具呼叫結構——這正是將本機聊天模型變成本機 <em>代理程式</em>.

的關鍵。流程就是你已熟悉的標準工具呼叫循環，只是改在裝置上執行：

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

文件搜尋是本機代理程式發揮價值的地方。與其寄望 SLM 記得你所用框架的文件，不如將文件嵌入至 <strong>本機向量資料庫</strong> ，讓代理程式按需要擷取相關內容片段。

我們使用 **Chroma**, 這是一個嵌入式向量儲存庫，可在處理程序內運行，無須管理伺服器。整個流程都在本機進行：本機嵌入模型 → 本機向量 → 本機檢索 → 本機 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

這與第 5 課的代理式 RAG 模式相同——唯一改變的是每個元件都在你的裝置上運行。

## 本機 MCP 伺服器

[MCP](../11-agentic-protocols/README.md) 是一種傳輸方式，而非雲端服務。MCP 伺服器可以作為本機程序在 `stdio`上運行，並透過標準協定向代理程式提供工具。這讓你可以完全離線地重用日益增長的 MCP 伺服器生態系統，包括檔案系統存取、git 操作和資料庫查詢。

本機環境的安全狀況與雲端不同，但不代表沒有風險：本機 MCP 伺服器仍會以你的使用者權限運行，因此要限制它可以存取的範圍 (例如只限於一個專案目錄，而非整個個人資料夾) 並將其輸出視為需要驗證的輸入。

## 雲端與本機的混合模式

以本機優先不代表只能使用本機。成熟的系統會按敏感程度和難度選擇執行位置：

| 情況 | 執行位置 |
| --- | --- |
| 敏感程式碼 / 資料，或離線時 | **本機 SLM** |
| 簡單、範圍明確的工作 | **本機 SLM** (成本低、速度快) |
| 對非敏感資料進行困難的多步驟推理 | <strong>雲端模型</strong> |
| 服務中斷期間的所有工作 | **本機 SLM** (平穩降級) |

這與第 16 課的 <strong>模型路由</strong> 概念相似——只是其中一個「模型」現在就是你自己的電腦。穩健的設計會在雲端無法使用時改用本機，因此代理程式會降低品質，而非完全失效。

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

開啟 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 並跟着內容操作。你將建立一個 <strong>本機工程助理</strong> ，完全在工作站上運行，並能夠：

1. <strong>呼叫工具</strong> ——透過 Foundry Local 使用 Qwen 函數呼叫。
2. <strong>執行本機檔案操作</strong> ——列出並讀取專案目錄中的檔案。
3. <strong>分析程式碼</strong> ——回報原始碼檔案的基本指標。
4. <strong>搜尋文件</strong> ——使用 Chroma，在文件資料夾中進行本機 RAG。
5. **使用 MCP** ——連接至本機 MCP 伺服器 (如未設定伺服器，則會略過並正常繼續).

整個過程完全不會使用雲端推理。

### 操作示範

助理透過與 OpenAI 相容的端點連接 Foundry Local，因此代理程式程式碼與雲端課程中的幾乎完全相同——只有用戶端不同：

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

請留意沙盒檢查——即使在本機，能讀取任意路徑的工具也可能帶來風險。筆記本會將每個工具限制在單一專案根目錄內。

## 知識檢查

開始作業前，先測試你對本課內容的理解。

**1. 說出兩個具體原因，解釋為何要在本機而非雲端運行代理程式.**

<details>
<summary>答案</summary>

以下任意兩項： <strong>私隱</strong> (程式碼和資料永遠不會離開這部機), <strong>成本</strong> (無須支付按 token 計算的推理費用)以及 <strong>離線運作能力</strong> (沒有網絡也能運作——例如在飛機上、保安嚴密的設施內，或服務中斷期間)。法規/要求不得將資料傳送至裝置以外的合規限制，也是私隱方面的常見原因。
</details>

**2. 在本機代理程式中，建議如何分配 SLM 和工具的工作？原因是甚麼？?**

<details>
<summary>答案</summary>

讓 SLM 負責 <strong>協調</strong> (決定呼叫哪個工具，以及使用甚麼引數) 並讓 <strong>工具處理繁重工作</strong> (讀取檔案、擷取文件、計算結果)。SLM 擅長工具選擇等範圍明確的決策，但不擅長廣泛知識和長鏈多步驟推理，因此倚賴工具能發揮它們的長處。
</details>

**使用 Foundry Local 後，為甚麼可以重用雲端代理程式程式碼？?**

<details>
<summary>答案</summary>

Foundry Local 提供 **與 OpenAI 相容的 HTTP 端點**. 只需更改 `base_url` (並使用本機佔位 API 金鑰)，OpenAI SDK 和 Agent Framework 的 OpenAI 用戶端就能連接使用。代理程式程式碼的其他部分都維持不變。
</details>

**4. 為甚麼我們特別使用 Qwen 函數呼叫模型，而非任意 SLM？?**

<details>
<summary>答案</summary>

因為代理程式必須可靠地產生格式正確的 <strong>工具呼叫</strong>. 許多 SLM 可以聊天，但產生的工具呼叫結構格式錯誤或不一致。Qwen 模型經過函數呼叫訓練，能穩定地產生工具呼叫，這正是將本機聊天模型變成可運作的本機代理程式的關鍵。
</details>

**5. 在本機 RAG 流程中，哪些元件會在本機運行？?**

<details>
<summary>答案</summary>

全部：嵌入模型、向量資料庫 (Chroma，儲存於磁碟)、檢索步驟，以及 SLM。文件會在本機嵌入、儲存和檢索，再由本機模型推理——沒有任何元件會接觸雲端。
</details>

**6. 本機 MCP 伺服器在你的裝置上運行。這是否代表它自動安全？你仍應採取甚麼預防措施？?**

<details>
<summary>答案</summary>

不是。本機 MCP 伺服器會以你的使用者權限運行，因此可以存取你能存取的任何內容。應限制其存取範圍，只涵蓋所需內容 (例如只限於單一專案目錄，而非整個個人資料夾) 並在採取行動前，將其輸出視為需要驗證的輸入。
</details>

**7. 描述一項包含本機模型的合理混合式路由規則.**

<details>
<summary>答案</summary>

將敏感或離線請求交給本機 SLM；為了速度和成本，將簡單且範圍明確的工作交給本機 SLM；將涉及非敏感資料的困難多步驟推理交給雲端模型；若雲端無法使用，則改用本機 SLM，讓代理程式平穩降級而非失效。這就是第 (16 課) 所講的模型路由，只是將本機電腦視為其中一個模型。
</details>

**8. 運行本課本機代理程式的實際最低 RAM 容量是多少？增加 RAM 有甚麼好處？?**

<details>
<summary>答案</summary>

大約 **8 GB** 是實際可行的最低要求；16 GB 或以上會較為充裕。更多 RAM 讓你可以運行更大型、能力更強的模型，並在記憶體中保留更多上下文。GPU 或 NPU 可加快推理速度，但並非必需——沒有可用的加速器時，Foundry Local 會選用 CPU 版本。
</details>

## 作業

將本機工程助理擴展為 <strong>本機文件審閱工具</strong> ，用於你選擇的小型專案 (你也可以使用這個程式碼庫中的其中一個課程資料夾).

提交內容應包括：

1. **將實際文件/程式碼資料夾** 索引至 Chroma (至少五個檔案).
2. **新增一個 `find_todos` 工具** 用來掃描專案中的 `TODO`/`FIXME` 註解，並連同檔案及行號一併傳回 — 同時保留與 `read_file`.
3. <strong>向代理程式提出三個問題</strong> 迫使它結合使用工具：一個純粹的 RAG 問題、一個需要讀取特定檔案的問題，以及一個需要找出 TODO 的問題。
4. <strong>量度表現</strong>: 計時三個回答各自所需的時間，並記錄在 Markdown 儲存格中。評論延遲是否符合你預期的工作流程。

然後寫一小段文字，說明 **對這個審查代理程式而言，哪些部分會移至雲端，哪些部分會保留在本機** 以及原因。評核重點是本機元件是否正確連接，以及混合式推理是否合理，而不是模型質素。

## 摘要

在本課中，你建立了一個完全在自己的電腦上執行的代理程式：

- <strong>小型語言模型</strong> 以較窄的能力範圍換取私隱、成本效益及離線運作能力；當它們 <strong>協調工具</strong> 而非自行承載所有知識時，便能發揮所長。
- **Foundry Local** 在裝置上透過一個 **與 OpenAI 相容的端點**, 提供模型服務，因此只需修改一行，你的雲端代理程式程式碼便可沿用。
- **Qwen 函數呼叫模型** 令可靠的本機工具呼叫成為可能，亦因此令本機 <em>代理程式</em> 成為可能。
- **本機 RAG** (Chroma) 和 **本機 MCP** 讓代理程式無需離開本機便具備相關能力。
- <strong>混合式模式</strong> 讓你按敏感度和難度選擇路徑，並以本機處理作為妥善的後備方案。

本課完成了部署流程：第 16 課將代理程式擴展至 Microsoft Foundry，而本課則將它們縮減至單一工作站。下一課會探討如何確保已部署的代理程式安全。

## 延伸資源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 文件</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文件</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函數呼叫文件</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">模型上下文協定 (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量資料庫</a>

## 上一課

[部署可擴展的代理程式](../16-deploying-scalable-agents/README.md)

## 下一課

[保護 AI 代理程式](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->