---
name: local-ai-agents
license: MIT
---
# 使用 Foundry Local 和 Qwen 建立本機 AI Agent

> 配合 [第 17 課－建立本機 AI Agent](../../../17-creating-local-ai-agents/README.md).
> 用來協助學員建立一個能推理、呼叫工具，並搜尋
> 文件的 Agent，所有操作都在自己的電腦上完成——不使用雲端推理。每項
> 建議都要以課堂內容和可執行的 Notebook 為依據。

## 觸發條件

學員想要以下操作時，啟用此技能：
- 執行 Agent <strong>完全在裝置上</strong> 以保障私隱、節省成本或在離線時使用。
- 在本機提供模型服務，使用 **Foundry Local** 並透過 OpenAI 相容端點連接。
- 使用 **支援 Qwen 函數呼叫的** 模型，可靠地執行本機工具呼叫。
- 加入 **本機 RAG** (Chroma) 或 **本機 MCP 伺服器**.
- 設計 <strong>混合式</strong> 本機/雲端路由策略。

## 核心思維模型

小型語言模型（SLM）以涵蓋範圍換取私隱、低成本和離線操作。最佳
策略是： **讓 SLM 負責協調，讓工具承擔繁重工作.** 模型
不需要 <em>了解</em> 程式碼庫——只需要知道何時呼叫
`read_file` 和 `search_docs`。這正好發揮 SLM 的優勢：作出 (有界限的決策
，例如選擇工具；) 同時避開其弱點： (廣泛知識、長篇多步推理
。).

## 為何選用這些特定元件

- **Foundry Local** 提供 **OpenAI 相容的 HTTP 端點**, 因此雲端 Agent 程式碼只需更改 `base_url` (並使用本機佔位 API 金鑰)即可移植。它亦會自動為這部機器選擇最佳運算 (CPU/GPU/NPU) 。
- **Qwen** 模型經過函數呼叫訓練，能一致地產生格式良好的工具呼叫——這正是把本機 <em>聊天</em> 模型轉變成本機 *Agent*.
- **Chroma** 在程序內執行並將向量儲存在磁碟上，因此整個 RAG 流程 (嵌入 → 儲存 → 擷取 → 推理) 都在本機進行。
- **MCP** 是一種傳輸方式，而非雲端服務：MCP 伺服器可在本機透過 `stdio`.

## 設定要點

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

~8 GB RAM 是實際可行的最低要求；GPU/或 NPU 有幫助，但並非必需。

## 要重現的關鍵模式

引導學員使用 Notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- <strong>沙盒化工具</strong>: 每個檔案工具都會解析路徑，並拒絕任何超出單一專案根目錄範圍的路徑——即使在本機執行，工具仍會使用該使用者的權限。
- <strong>工具呼叫迴圈</strong>: 使用 OpenAI tools schema 註冊工具，在本機執行所要求的工具，將結果傳回，再重複以上步驟，直至產生最終答案。
- **本機 RAG**: 將文件 upsert 至 Chroma 集合； `search_docs` 傳回排名最高的 k 個區塊。
- **本機 MCP**: 透過以下方式連接至本機伺服器： `stdio`；將其存取範圍限制於專案目錄，並驗證其輸出。

## 混合式路由 (將本機模型列為其中一個模型)

| 情況 | 執行位置 |
|-----------|---------------|
| 敏感資料 / 離線 | 本機 SLM |
| 簡單且有界限的工作 | 本機 SLM (低成本、快速) |
| 處理非敏感資料的困難多步推理 | 雲端模型 |
| 雲端服務中斷 | 本機 SLM (平穩降級) |

這與第 16 課的模型路由概念相呼應，只是把工作站視為其中一條
路由。優先採用可回退至本機的設計，讓 Agent 的
品質下降，而非完全失效。

## 助理的防護措施

- 確保每項檔案/工具操作都限制在沙盒化的專案目錄內。
- 如果學員表示目標是保障私隱或離線使用，就不要將程式碼或資料傳送至雲端/——整個流程都要留在本機。
- 對 SLM 的品質抱持切合實際的期望；善用工具和 RAG，而不要依賴模型記憶的知識。
- 請注意，第 17 課沒有 <strong>提供</strong> Foundry Responses 端點，因此不適用雲端冒煙測試操作——請在本機執行 Notebook 進行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->