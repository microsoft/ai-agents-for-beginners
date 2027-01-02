---
name: local-ai-agents
license: MIT
---
# 使用 Foundry Local 和 Qwen 建立本機 AI 代理程式

> 搭配技能，適用於 [Lesson 17 – 建立本機 AI 代理程式](../../../17-creating-local-ai-agents/README.md).
> 使用它協助學習者打造能推理、呼叫工具及搜尋
> 文件的代理程式，所有作業都在自己的機器上完成 — 不使用雲端推論。所有
> 建議都以課程內容和可執行的筆記本為依據。

## 觸發條件

當學習者想要執行以下操作時，啟用此技能：
- 執行代理程式 <strong>完全在裝置上</strong> 以滿足隱私、成本或離線需求。
- 使用以下工具在本機提供模型服務： **Foundry Local** 並透過 OpenAI 相容端點連線。
- 使用 **Qwen 函式呼叫** 模型來驅動可靠的本機工具呼叫。
- 加入 **本機 RAG** (Chroma) 或 **本機 MCP 伺服器**.
- 設計 <strong>混合式</strong> 本機與/雲端路由策略。

## 核心心智模型

小型語言模型（SLM）以涵蓋範圍換取隱私、低成本和離線運作能力。成功的
策略是： **讓 SLM 負責協調，讓工具承擔繁重工作.** 這個
模型不必 <em>了解</em> 程式碼庫 — 它只需要知道何時呼叫
`read_file` 以及 `search_docs`。這正好發揮 SLM 的優勢 (受限的決策
例如選擇工具) 並避開它的弱點 (廣泛知識、冗長的多步驟
推理).

## 為什麼選用這些特定元件

- **Foundry Local** 提供一個 **OpenAI 相容的 HTTP 端點**, 因此雲端代理程式程式碼只需變更 `base_url` (並使用本機佔位 API 金鑰)。它也會自動為電腦選擇最佳運算單元 (CPU/GPU/NPU) 。
- **Qwen** 模型經過函式呼叫訓練，能穩定產生格式正確的工具呼叫 — 這正是將本機 <em>聊天</em> 模型轉變為本機 <em>代理程式</em>.
- **Chroma** 在同一個處理程序中執行，並將向量儲存在磁碟上，因此整個 RAG 流程 (嵌入 → 儲存 → 擷取 → 推理) 都能在本機完成。
- **MCP** 是一種傳輸方式，而非雲端服務：MCP 伺服器可在本機透過 `stdio`.

## 設定必要項目

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM 是實際可行的最低需求；GPU/或 NPU 有幫助，但並非必要。

## 值得重現的關鍵模式

引導學習者參考筆記本
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- <strong>沙盒化工具</strong>: 每個檔案工具都會解析路徑，並拒絕任何位於單一專案根目錄之外的路徑 — 即使在本機執行，工具仍會以使用者的權限運作。
- <strong>工具呼叫迴圈</strong>: 使用 OpenAI tools 結構描述註冊工具，在本機執行要求的工具，將結果回傳，並重複此流程，直到產生最終答案。
- **本機 RAG**: 將文件 upsert 至 Chroma 集合； `search_docs` 傳回排名前 k 名的區塊。
- **本機 MCP**: 透過以下方式連線至本機伺服器 `stdio`；將範圍限制在專案目錄，並驗證其輸出。

## 混合式路由 (將本機模型列為其中一個模型)

| 情境 | 執行位置 |
|-----------|---------------|
| 敏感資料 / 離線 | 本機 SLM |
| 簡單、範圍明確的任務 | 本機 SLM (便宜、快速) |
| 對非敏感資料進行困難的多步驟推理 | 雲端模型 |
| 雲端服務中斷 | 本機 SLM (優雅降級) |

這與 Lesson 16 的模型路由概念相呼應，只是將工作站納入其中一種
路由。優先採用能回退至本機的設計，讓代理程式的品質降低，
而不是完全失效。

## 助理的防護措施

- 讓每項檔案/工具操作都限制在沙盒化的專案目錄中。
- 若學習者明確表示目標是隱私或離線作業，就不要將程式碼或資料傳送到雲端/— 整個流程都留在本機。
- 對 SLM 的品質抱持務實的期待；善用工具和 RAG，而非依賴模型記憶的知識。
- 請注意，Lesson 17 <strong>不提供</strong> Foundry Responses endpoint，因此不適用雲端冒煙測試動作 — 請在本機執行筆記本進行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->