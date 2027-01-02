[![Agentic RAG](../../../translated_images/zh-HK/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(點擊上方圖片觀看本課程的影片)_

# Agentic RAG

本課程全面概述代理式檢索增強生成 (Agentic RAG)，這是一種新興的 AI 範式，大型語言模型 (LLM) 會在從外部來源擷取資訊的同時，自主規劃下一步。與靜態的「先檢索後閱讀」模式不同，Agentic RAG 會反覆呼叫 LLM，期間穿插工具或函式呼叫，以及結構化輸出。系統會評估結果、調整查詢、按需要呼叫其他工具，並持續進行這個循環，直至得出滿意的解決方案。

## 簡介

至於 [Python 筆記本](./code_samples/05-python-agent-framework.ipynb)，請完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)。其知識庫位於記憶體中：毋須使用 Azure AI Search 服務、索引或金鑰。

本課程將涵蓋以下內容

- **了解 Agentic RAG:**  認識 AI 中一種新興的範式：大型語言模型 (LLM) 會在從外部資料來源擷取資訊的同時，自主規劃下一步。
- **掌握反覆迭代的製作者－檢查者模式:** 了解反覆呼叫 LLM，期間穿插工具或函式呼叫及結構化輸出的循環，這種設計旨在提升正確性並處理格式錯誤的查詢。
- **探索實際應用:** 找出 Agentic RAG 大有用武之地的情境，例如以正確性為先的環境、複雜的資料庫互動，以及延伸工作流程。

## 學習目標

完成本課程後，你將了解如何/理解：

- **了解 Agentic RAG:** 認識 AI 中一種新興的範式：大型語言模型 (LLM) 會在從外部資料來源擷取資訊的同時，自主規劃下一步。
- **反覆迭代的製作者－檢查者模式:** 掌握反覆呼叫 LLM，期間穿插工具或函式呼叫及結構化輸出的循環概念，這種設計旨在提升正確性並處理格式錯誤的查詢。
- **自主掌握推理過程:** 了解系統自行掌握推理過程的能力，並在不依賴預先定義路徑的情況下，決定如何處理問題。
- **工作流程:** 了解代理式模型如何獨立決定檢索市場趨勢報告、識別競爭對手資料、比對內部銷售指標、綜合調查結果，並評估策略。
- **迭代循環、工具整合與記憶:** 了解系統如何依賴循環互動模式，在各個步驟中保留狀態和記憶，以避免重複循環並作出明智的決定。
- **處理失效模式及自我修正:** 探索系統穩健的自我修正機制，包括反覆迭代及重新查詢、使用診斷工具，以及在需要時交由人手監督。
- **代理能力的界限:** 了解 Agentic RAG 的限制，重點包括特定領域的自主能力、對基礎架構的依賴，以及遵守防護措施。
- **實際應用案例與價值:** 找出 Agentic RAG 大有用武之地的情境，例如以正確性為先的環境、複雜的資料庫互動，以及延伸工作流程。
- **治理、透明度與信任:** 了解治理和透明度的重要性，包括可解釋的推理、偏差控制及人手監督。

## 甚麼是 Agentic RAG？

代理式檢索增強生成 (Agentic RAG) 是一種新興的 AI 範式，大型語言模型 (LLM) 會在從外部來源擷取資訊的同時，自主規劃下一步。與靜態的「先檢索後閱讀」模式不同，Agentic RAG 會反覆呼叫 LLM，期間穿插工具或函式呼叫，以及結構化輸出。系統會評估結果、調整查詢、按需要呼叫其他工具，並持續進行這個循環，直至得出滿意的解決方案。這種反覆迭代的「製作者－檢查者」模式可提升正確性、處理格式錯誤的查詢，並確保結果質素高。

系統會主動掌握自己的推理過程，在查詢失敗時改寫查詢、選擇不同的檢索方法，並整合多種工具，例如 Azure AI Search 中的向量搜尋、SQL 資料庫或自訂 API，然後才完成答案。代理式系統的特點，在於能夠自主掌握推理過程。傳統 RAG 實作依賴預先定義的路徑，但代理式系統會根據所找到資訊的質素，自主決定步驟的次序。

## 界定代理式檢索增強生成 (Agentic RAG)

代理式檢索增強生成 (Agentic RAG) 是 AI 開發中的一種新興範式，LLM 不但會從外部資料來源擷取資訊，還會自主規劃下一步。與靜態的「先檢索後閱讀」模式或精心編寫的提示序列不同，Agentic RAG 會反覆呼叫 LLM，期間穿插工具或函式呼叫，以及結構化輸出。每一輪中，系統都會評估已取得的結果，決定是否調整查詢，並在需要時呼叫其他工具，持續進行這個循環，直至得出滿意的解決方案。

這種反覆迭代的「製作者－檢查者」運作模式，旨在提升正確性，並處理結構化資料庫中格式錯誤的查詢 (例如 NL2SQL)，以及確保結果均衡且質素高。系統不會單靠精心設計的提示鏈，而是主動掌握自己的推理過程。它可以改寫失敗的查詢、選擇不同的檢索方法，並整合多種工具，例如 Azure AI Search 中的向量搜尋、SQL 資料庫或自訂 API，然後才完成答案。這樣便毋須使用過度複雜的協調框架。相反，一個相對簡單的「呼叫 LLM → 使用工具 → 呼叫 LLM → …」循環，便能產生複雜且有充分根據的輸出。

![Agentic RAG 核心循環](../../../translated_images/zh-HK/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## 自主掌握推理過程

令系統具備「代理式」特質的關鍵，在於能否自主掌握推理過程。傳統 RAG 實作往往依賴人手預先為模型設定路徑：一條思維鏈，列明要檢索甚麼以及何時檢索。
但真正具備代理能力的系統，會自行決定如何處理問題。它不只是在執行指令碼，而是根據找到資訊的質素，自主決定步驟的次序。
例如，若要求它制定產品推出策略，它不會只依賴一個詳列整個研究和決策工作流程的提示。相反，代理式模型會自行決定：

1. 使用 Bing Web Grounding 檢索最新市場趨勢報告
2. 使用 Azure AI Search 識別相關的競爭對手資料。
3.	使用 Azure SQL Database 比對過往的內部銷售指標。
4. 透過 Azure OpenAI Service 協調各項結果，綜合成連貫的策略。
5.	評估策略是否有遺漏或不一致之處，並在有需要時再次檢索。
以上所有步驟——調整查詢、選擇資料來源，以及反覆迭代直至模型對答案感到「滿意」——都是由模型決定，而非由人手預先編寫指令。

## 迭代循環、工具整合與記憶

![工具整合架構](../../../translated_images/zh-HK/tool-integration.0f569710b5c17c10.webp)

代理式系統依賴循環互動模式：

- **初始呼叫:** 使用者的目標 (即使用者提示) 會提交給 LLM。
- **呼叫工具:** 如果模型發現資訊不足或指示含糊，便會選擇工具或檢索方法，例如執行向量資料庫查詢 (例如，使用 Azure AI Search Hybrid search 搜尋私人資料) 或執行結構化 SQL 呼叫，以收集更多背景資訊。
- **評估及調整:** 檢視傳回的資料後，模型會判斷資訊是否足夠。若不足，便會調整查詢、改用其他工具，或更改處理方法。
- **重複直至滿意:** 這個循環會持續進行，直至模型判斷自己已掌握足夠的脈絡和證據，可以提供有充分理據支持的最終回應。
- **記憶與狀態:** 由於系統會在各個步驟中保留狀態和記憶，因此能記起先前的嘗試及其結果，避免重複循環，並在處理過程中作出更明智的決定。

隨着時間推移，系統會逐漸形成理解，使模型能夠處理複雜的多步驟任務，而毋須人手不斷介入或重新修改提示。

## 處理失效模式及自我修正

Agentic RAG 的自主能力亦包括穩健的自我修正機制。當系統遇上瓶頸，例如檢索到不相關文件或遇到格式錯誤的查詢時，可以：

- **反覆迭代並重新查詢:** 模型不會只提供價值低的回應，而會嘗試新的搜尋策略、改寫資料庫查詢，或查看其他資料集。
- **使用診斷工具:** 系統可能會呼叫額外函式，協助除錯推理步驟或確認檢索資料是否正確。Azure AI Tracing 等工具對實現穩健的可觀察性和監察十分重要。
- **交由人手監督:** 對於風險高或屢次失敗的情況，模型可能會標示不確定之處並尋求人手指引。人員提供修正意見後，模型便可在日後吸收這些經驗。

這種迭代式和動態的方法讓模型能持續改進，確保它不只是只能執行一次的系統，而是在特定工作階段中能從失誤中學習。

![自我修正機制](../../../translated_images/zh-HK/self-correction.da87f3783b7f174b.webp)

## 代理能力的界限

儘管 Agentic RAG 能在任務範圍內自主運作，但它並不等同於通用人工智能。它的「代理式」能力受限於人類開發人員提供的工具、資料來源和政策。它不能自行創造工具，也不能超出既定領域的界限。相反，它擅長靈活協調現有資源。
與更先進的 AI 形式相比，主要分別包括：

1. **特定領域的自主能力:** Agentic RAG 系統專注於在已知領域內達成使用者定義的目標，並採用查詢改寫或工具選擇等策略改善結果。
2. **依賴基礎架構:** 系統的能力取決於開發人員整合的工具和資料。沒有人工介入，它便無法超越這些界限。
3. **遵守防護措施:** 道德指引、合規規則和業務政策仍然十分重要。代理程式的自主權始終受安全措施和監督機制限制 (希望如此？)

## 實際應用案例與價值

Agentic RAG 特別適用於需要反覆調整和精確度的情境：

1. **以正確性為先的環境:** 在合規檢查、監管分析或法律研究中，代理式模型可以反覆核實事實、參考多個來源並改寫查詢，直至產生經過全面審核的答案。
2. **複雜的資料庫互動:** 處理結構化資料時，查詢可能經常失敗或需要調整，系統可以使用 Azure SQL 或 Microsoft Fabric OneLake 自主調整查詢，確保最終檢索結果符合使用者的意圖。
3. **延伸工作流程:** 隨着新資訊出現，較長時間運行的工作階段可能會不斷演變。Agentic RAG 可持續整合新資料，並在深入了解問題領域後調整策略。

## 治理、透明度與信任

隨着這些系統在推理方面變得更自主，治理和透明度至關重要：

- **可解釋的推理:** 模型可以提供審核記錄，列出曾執行的查詢、參考的來源，以及得出結論所採取的推理步驟。Azure AI Content Safety 和 Azure AI Tracing 等工具 / GenAIOps 有助維持透明度並減低風險。
- **偏差控制與均衡檢索:** 開發人員可以調整檢索策略，確保考慮均衡且具代表性的資料來源，並定期審核輸出以偵測偏差或失衡模式。使用 Azure Machine Learning 的進階數據科學機構亦可採用自訂模型。
- **人手監督與合規:** 對於敏感任務，人手審核仍不可或缺。Agentic RAG 不會取代高風險決策中的人類判斷，而是透過提供經更全面審核的選項，輔助人類作出判斷。

必須使用能清楚記錄操作的工具。缺少這些工具，多步驟流程會非常難以除錯。請參閱 Literal AI 以下的 Agent 執行範例 (Chainlit 背後的公司) ：

![Agent 執行範例](../../../translated_images/zh-HK/AgentRunExample.471a94bc40cbdc0c.webp)

## 總結

Agentic RAG 代表 AI 系統處理複雜且大量依賴資料任務的一種自然演進。透過採用循環互動模式、自主選擇工具，並反覆調整查詢直至取得高質素結果，系統不再只是靜態地遵循提示，而是成為更具適應力且能理解情境的決策者。雖然仍受人類定義的基礎架構和道德指引所限制，這些代理式能力仍能為企業和終端使用者帶來更豐富、更靈活，並且最終更實用的 AI 互動體驗。

### 對 Agentic RAG 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並就 AI Agents 的問題尋求解答。

## 其他資源

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">實作檢索增強生成 (RAG) 與 Azure OpenAI Service 配合使用：了解如何在 Azure OpenAI Service 中使用自己的資料。此 Microsoft Learn 模組提供實作 RAG 的全面指南</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估與可觀察性</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">甚麼是 Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG：代理式檢索增強生成完整指南 – generation RAG 最新消息</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">具代理能力的 RAG：透過查詢改寫與自我查詢，提升你的 RAG 效能! Hugging Face 開源 AI 食譜</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">為 RAG 加入代理層</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">知識助理的未來：Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">如何建構具代理能力的 RAG 系統</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">運用 Microsoft Foundry Agent Service 擴展 AI 代理程式</a>

### 學術論文

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine：透過自我回饋進行反覆改進</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion：以語言回饋強化學習的語言代理程式</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC：大型語言模型可透過工具互動式批判進行自我修正</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 具代理能力的檢索增強生成：Agentic RAG 調查</a>

## 對此代理程式進行冒煙測試 (可選)

在 [第 16 課](../16-deploying-scalable-agents/README.md)中學會部署代理程式後，你可以對本課的 `TravelRAGAgent` 進行冒煙測試——檢查其答案是否以知識庫內容為根據——使用 [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

## 上一課

[工具使用設計模式](../04-tool-use/README.md)

## 下一課

[建構值得信賴的 AI 代理程式](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->