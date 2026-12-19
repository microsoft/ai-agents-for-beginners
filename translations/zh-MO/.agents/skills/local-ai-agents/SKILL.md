---
name: local-ai-agents
license: MIT
---
# 使用 Foundry Local 和 Qwen 建立本機 AI 代理程式

> 《第17課：建立本機 AI 代理程式》的配套技能 [第17課：建立本機 AI 代理程式](../../../17-creating-local-ai-agents/README.md).
> 用來協助學員建立一個能推理、呼叫工具及搜尋
> 文件的代理程式，完全在自己的電腦上執行——不使用雲端推理。所有
> 建議均須以課程內容及可執行的筆記簿為依據。

## 觸發條件

當學員希望進行以下操作時，啟用此技能：
- 執行代理程式 <strong>完全在裝置上</strong> 以保障私隱、節省成本或離線使用。
- 使用以下工具在本機提供模型服務： **Foundry Local** 並透過 OpenAI 相容端點連接。
- 使用 **Qwen 函數呼叫** 模型，可靠地執行本機工具呼叫。
- 加入 **本機 RAG** (Chroma) 或 **本機 MCP 伺服器**.
- 設計 <strong>混合式</strong> 本機／/雲端路由策略。

## 核心思維模式

小型語言模型（SLM）以犧牲知識廣度，換取私隱、低成本及離線運作能力。成功的
策略是： **讓 SLM 負責協調，讓工具處理繁重工作.** 。
模型不需要 <em>了解</em> 整個程式碼庫——只需要知道何時呼叫
`read_file` 和 `search_docs`。這正好發揮 SLM 的優勢 (（作出範圍明確的決定）
，例如選擇工具) ，並避開其弱點 (（具廣泛知識、涉及多個步驟的長篇）
推理).

## 為何選用這些特定元件

- **Foundry Local** 提供 **OpenAI 相容的 HTTP 端點**, 因此，只需修改 `base_url` (並使用本機佔位 API 金鑰)，雲端代理程式程式碼便可沿用。它亦會自動為電腦選擇最佳的建置方式 (CPU/GPU/NPU) 。
- **Qwen** 模型經過函數呼叫訓練，能穩定地產生格式正確的工具呼叫——這正是讓本機 <em>聊天</em> 模型變成本機 <em>代理程式</em>.
- **Chroma** 在程序內執行，並將向量儲存在磁碟上，因此整個 RAG 流程 (嵌入 → 儲存 → 擷取 → 推理) 均可在本機完成。
- **MCP** 是一種傳輸協定，而非雲端服務：MCP 伺服器可透過以下方式在本機執行： `stdio`.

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

~8 GB RAM 是較切實的最低要求；GPU 或/NPU 有幫助，但並非必需。

## 值得重現的關鍵模式

引導學員參閱筆記簿
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- <strong>受沙盒限制的工具</strong>: 每個檔案工具都會解析路徑，並拒絕任何指向單一專案根目錄以外位置的路徑——即使在本機執行，工具仍會以使用者的權限運作。
- <strong>工具呼叫迴圈</strong>: 使用 OpenAI 工具結構描述註冊工具，在本機執行要求的工具，將結果傳回，並重複上述步驟，直至產生最終答案。
- **本機 RAG**: 將文件新增或更新至 Chroma 集合； `search_docs` 會傳回排名前 k 的區塊。
- **本機 MCP**: 透過以下方式連接至本機伺服器： `stdio`；將其範圍限制在專案目錄，並驗證其輸出。

## 混合式路由 (將本機模型列為其中一個模型)

| 情況 | 執行位置 |
|-----------|---------------|
| 敏感資料 / 離線 | 本機 SLM |
| 簡單且範圍明確的工作 | 本機 SLM (成本低、速度快) |
| 以非敏感資料進行困難的多步推理 | 雲端模型 |
| 雲端服務中斷 | 本機 SLM (平穩降級) |

這與第16課的模型路由概念相似，只是將工作站列為其中一個
路由。優先採用可切換至本機的設計，讓代理程式的
品質下降，而非完全失效。

## 助理的防護措施

- 所有檔案/工具操作都必須限制在受沙盒保護的專案目錄內。
- 如果學員表明目標是保障私隱，便不要將程式碼或資料傳送至雲端；/若目標是離線使用，則讓整個流程都在本機執行。
- 對 SLM 的品質抱有切合實際的期望；多依靠工具及 RAG，而非模型記憶的知識。
- 請注意，第17課沒有 <strong>提供</strong> Foundry Responses 端點，因此不適用雲端冒煙測試操作——請在本機執行筆記簿進行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->