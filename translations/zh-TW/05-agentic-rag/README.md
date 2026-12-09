[![Agentic RAG](../../../translated_images/zh-TW/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(點擊上方圖片觀看本課程的影片)_

# Agentic RAG

本課程將全面介紹 Agentic Retrieval-Augmented Generation（Agentic RAG，代理式檢索增強生成），這是一種新興的 AI 典範，其中大型語言模型（LLM）會在從外部來源提取資訊時，自主規劃下一步。不同於靜態的「先檢索再閱讀」模式，Agentic RAG 會反覆呼叫 LLM，並穿插工具或函式呼叫以及結構化輸出。系統會評估結果、改善查詢、視需要呼叫其他工具，並持續這個循環，直到取得令人滿意的解決方案。

## 簡介

若要使用 [Python 筆記本](./code_samples/05-python-agent-framework.ipynb)，請完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)。其知識庫位於記憶體中：不需要 Azure AI Search 服務、索引或金鑰。

本課程將涵蓋

- **了解 Agentic RAG：**  認識 AI 領域的新興典範：大型語言模型（LLM）會在從外部資料來源提取資訊時，自主規劃下一步。
- **掌握反覆迭代的製作者－檢查者模式：** 了解反覆呼叫 LLM，並穿插工具或函式呼叫以及結構化輸出的循環，這種設計旨在提升正確性並處理格式錯誤的查詢。
- **探索實際應用：** 找出 Agentic RAG 能發揮所長的情境，例如以正確性為優先的環境、複雜的資料庫互動，以及長時間執行的工作流程。

## 學習目標

完成本課程後，您將了解如何／理解：

- **了解 Agentic RAG：** 認識 AI 領域的新興典範：大型語言模型（LLM）會在從外部資料來源提取資訊時，自主規劃下一步。
- **反覆迭代的製作者－檢查者模式：** 掌握反覆呼叫 LLM，並穿插工具或函式呼叫以及結構化輸出的循環概念，這種設計旨在提升正確性並處理格式錯誤的查詢。
- **掌握推理流程：** 了解系統掌握自身推理流程的能力，無須依賴預先定義的路徑，就能決定如何處理問題。
- **工作流程：** 了解代理式模型如何獨立決定檢索市場趨勢報告、找出競爭者資料、比對內部銷售指標、綜整調查結果，並評估策略。
- **反覆迴圈、工具整合與記憶：** 了解系統如何仰賴循環互動模式，在各個步驟間維持狀態與記憶，避免重複迴圈並做出明智決策。
- **處理失效模式與自我修正：** 探索系統強大的自我修正機制，包括反覆迭代並重新查詢、使用診斷工具，以及在必要時交由人工監督。
- **代理能力的界限：** 了解 Agentic RAG 的限制，聚焦於特定領域的自主性、對基礎架構的依賴，以及遵守防護措施。
- **實際應用案例與價值：** 找出 Agentic RAG 能發揮所長的情境，例如以正確性為優先的環境、複雜的資料庫互動，以及長時間執行的工作流程。
- **治理、透明度與信任：** 了解治理與透明度的重要性，包括可解釋的推理、偏誤控管及人工監督。

## 什麼是 Agentic RAG？

Agentic Retrieval-Augmented Generation（Agentic RAG，代理式檢索增強生成）是 AI 領域的新興典範，其中大型語言模型（LLM）會在從外部來源提取資訊時，自主規劃下一步。不同於靜態的「先檢索再閱讀」模式，Agentic RAG 會反覆呼叫 LLM，並穿插工具或函式呼叫以及結構化輸出。系統會評估結果、改善查詢、視需要呼叫其他工具，並持續這個循環，直到取得令人滿意的解決方案。這種反覆迭代的「製作者－檢查者」模式可提升正確性、處理格式錯誤的查詢，並確保結果品質優良。

系統會積極掌握自身的推理流程，在確定答案前，重寫失敗的查詢、選擇不同的檢索方法，並整合多種工具，例如 Azure AI Search 中的向量搜尋、SQL 資料庫或自訂 API。代理式系統的獨特之處，在於它能掌握自身的推理流程。傳統 RAG 實作仰賴預先定義的路徑，但代理式系統會根據找到的資訊品質，自主決定步驟順序。

## 定義 Agentic Retrieval-Augmented Generation（Agentic RAG）

Agentic Retrieval-Augmented Generation（Agentic RAG，代理式檢索增強生成）是 AI 開發領域的新興典範，其中 LLM 不只從外部資料來源提取資訊，也會自主規劃下一步。不同於靜態的「先檢索再閱讀」模式或精心編寫的提示序列，Agentic RAG 會反覆呼叫 LLM，並穿插工具或函式呼叫以及結構化輸出。在每一輪互動中，系統都會評估取得的結果、判斷是否要改善查詢、視需要呼叫其他工具，並持續這個循環，直到取得令人滿意的解決方案。

這種反覆迭代的「製作者－檢查者」運作模式，旨在提升正確性、處理結構化資料庫的格式錯誤查詢（例如 NL2SQL），並確保結果平衡且品質優良。系統不會只依賴精心設計的提示鏈，而是會積極掌握自身的推理流程。它可以重寫失敗的查詢、選擇不同的檢索方法，並整合多種工具，例如 Azure AI Search 中的向量搜尋、SQL 資料庫或自訂 API，然後再定稿。如此一來，就不需要過於複雜的協調架構。相反地，只要透過相對簡單的「呼叫 LLM → 使用工具 → 呼叫 LLM → …」循環，就能產生精密且根據充分的輸出。

![Agentic RAG 核心循環](../../../translated_images/zh-TW/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## 掌握推理流程

讓系統具備「代理式」特質的關鍵，在於它能掌握自身的推理流程。傳統 RAG 實作往往仰賴人類預先替模型定義路徑：透過思路鏈說明要檢索什麼，以及何時檢索。
但真正具備代理能力的系統，會自行決定如何處理問題。它不只是執行指令稿，而是會根據找到的資訊品質，自主決定步驟順序。
舉例來說，若要它制定產品上市策略，它不會只依賴一個詳述整個研究與決策工作流程的提示。相反地，代理式模型會自行決定：

1. 使用 Bing Web Grounding 檢索目前的市場趨勢報告
2. 使用 Azure AI Search 找出相關的競爭者資料。
3.	使用 Azure SQL Database 比對過往的內部銷售指標。
4. 透過 Azure OpenAI Service 協調，將調查結果綜整為連貫的策略。
5.	評估策略是否有缺漏或不一致之處，並視需要再進行一輪檢索。
所有這些步驟——改善查詢、選擇來源、反覆迭代直到對答案「滿意」為止——都是由模型決定，而非由人類預先撰寫指令。

## 反覆迴圈、工具整合與記憶

![工具整合架構](../../../translated_images/zh-TW/tool-integration.0f569710b5c17c10.webp)

代理式系統仰賴循環互動模式：

- **初始呼叫：** 將使用者的目標（也就是使用者提示）提供給 LLM。
- **呼叫工具：** 如果模型發現資訊不足或指示模糊，就會選擇工具或檢索方法，例如向量資料庫查詢（例如，使用 Azure AI Search Hybrid search 搜尋私人資料）或結構化 SQL 呼叫，以蒐集更多背景資訊。
- **評估與改善：** 檢視傳回的資料後，模型會判斷資訊是否足夠。若不足，就會改善查詢、嘗試不同的工具，或調整處理方式。
- **重複直到滿意：** 這個循環會持續進行，直到模型認為已有足夠的脈絡與證據，可以提供最終且推理周全的回應。
- **記憶與狀態：** 由於系統會在各個步驟間維持狀態與記憶，因此可以回想先前的嘗試及其結果，避免重複迴圈，並在後續過程中做出更明智的決策。

長期下來，這會營造出理解逐步深化的效果，讓模型能處理複雜的多步驟任務，而不需要人類不斷介入或重塑提示。

## 處理失效模式與自我修正

Agentic RAG 的自主性也包含強大的自我修正機制。當系統陷入僵局時，例如檢索到不相關的文件或遇到格式錯誤的查詢，它可以：

- **反覆嘗試並重新查詢：** 模型不會直接傳回價值不高的回應，而是會嘗試新的搜尋策略、重寫資料庫查詢，或檢視其他資料集。
- **使用診斷工具：** 系統可能會呼叫其他函式，協助偵錯推理步驟或確認檢索資料的正確性。Azure AI Tracing 等工具對於實現完善的可觀測性與監控將十分重要。
- **交由人工監督：** 對於高風險或屢次失敗的情境，模型可能會標示不確定之處並請求人類指引。人類提供修正意見後，模型便能在後續過程中納入這些經驗。

這種反覆且動態的做法，讓模型得以持續改善，確保它不只是只能執行一次的系統，而是能從特定工作階段中的失誤學習。

![自我修正機制](../../../translated_images/zh-TW/self-correction.da87f3783b7f174b.webp)

## 代理能力的界限

Agentic RAG 雖然能在任務範圍內自主運作，但並不等同於人工通用智慧。它的「代理式」能力受限於人類開發人員提供的工具、資料來源與政策。它無法自行創造工具，也不能超出設定的領域界限，而是擅長動態協調現有資源。
與更進階的 AI 形式相比，主要差異包括：

1. **特定領域的自主性：** Agentic RAG 系統專注於在已知領域中達成使用者定義的目標，並採用改寫查詢或選擇工具等策略改善結果。
2. **依賴基礎架構：** 系統的能力取決於開發人員整合的工具與資料。若無人類介入，它就無法超越這些界限。
3. **遵守防護措施：** 道德指引、法規遵循規則與商業政策仍然非常重要。代理的自由始終受到安全措施與監督機制的限制（但願如此？）

## 實際應用案例與價值

Agentic RAG 在需要反覆改善與精確度的情境中表現出色：

1. **以正確性為優先的環境：** 在合規檢查、法規分析或法律研究中，代理式模型可以反覆查證事實、參考多個來源並改寫查詢，直到產出經過全面查核的答案。
2. **複雜的資料庫互動：** 處理結構化資料時，查詢可能經常失敗或需要調整，系統可以使用 Azure SQL 或 Microsoft Fabric OneLake 自主改善查詢，確保最終檢索結果符合使用者意圖。
3. **長時間執行的工作流程：** 隨著新資訊出現，長時間執行的工作階段可能會不斷演進。Agentic RAG 能持續納入新資料，並隨著對問題領域的了解加深而調整策略。

## 治理、透明度與信任

隨著這些系統的推理能力變得更加自主，治理與透明度至關重要：

- **可解釋的推理：** 模型可以提供稽核軌跡，記錄執行過的查詢、參考過的來源，以及得出結論時採取的推理步驟。Azure AI Content Safety 和 Azure AI Tracing / GenAIOps 等工具，有助於維持透明度並降低風險。
- **偏誤控管與平衡檢索：** 開發人員可以調整檢索策略，確保納入平衡且具代表性的資料來源，並定期稽核輸出，使用供採用 Azure Machine Learning 的進階資料科學組織使用的自訂模型，偵測偏誤或傾斜模式。
- **人工監督與法規遵循：** 對於敏感任務，人工審查仍不可或缺。Agentic RAG 不會取代高風險決策中的人類判斷，而是透過提供經過更全面查核的選項來輔助判斷。

使用能清楚記錄動作的工具至關重要。若沒有這些工具，要為多步驟流程偵錯可能會非常困難。請參閱 Literal AI（Chainlit 背後的公司）提供的以下 Agent 執行範例：

![代理執行範例](../../../translated_images/zh-TW/AgentRunExample.471a94bc40cbdc0c.webp)

## 結論

Agentic RAG 代表 AI 系統處理複雜且資料密集型任務的自然演進。透過採用循環互動模式、自主選擇工具，並持續改善查詢直到取得高品質結果，系統便能超越靜態的提示遵循方式，成為更具適應力且能理解脈絡的決策者。這些代理能力雖然仍受人類定義的基礎架構與道德指引所限，卻能為企業與終端使用者帶來更豐富、更動態，且最終更實用的 AI 互動體驗。

### 對 Agentic RAG 還有更多疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並獲得 AI Agents 相關問題的解答。

## 其他資源

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">使用 Azure OpenAI Service 實作檢索增強生成（RAG）：了解如何在 Azure OpenAI Service 中使用自己的資料。此 Microsoft Learn 模組提供實作 RAG 的完整指南</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估與可觀測性</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">什麼是 Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG：代理式檢索增強生成完整指南 – generation RAG 最新消息</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">代理式 RAG：透過查詢改寫與自我查詢，讓你的 RAG 效能大幅提升! Hugging Face 開源 AI 食譜</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">為 RAG 加入代理式層</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">知識助理的未來：Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">如何建構代理式 RAG 系統</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">使用 Microsoft Foundry Agent Service 擴展 AI 代理</a>

### 學術論文

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine：透過自我回饋進行反覆精煉</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion：透過語言強化學習打造語言代理</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC：大型語言模型可透過工具互動式批判進行自我修正</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 代理式檢索增強生成：代理式 RAG 綜覽</a>

## 對此代理進行冒煙測試 (選用)

在你學會於 [第 16 課](../16-deploying-scalable-agents/README.md)中部署代理後，你可以對本課程的 `TravelRAGAgent` —確認其回答仍以知識庫為依據—，使用 [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 以了解如何執行。

## 上一課

[工具使用設計模式](../04-tool-use/README.md)

## 下一課

[打造值得信賴的 AI 代理](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->