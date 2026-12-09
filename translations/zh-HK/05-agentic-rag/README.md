[![Agentic RAG](../../../translated_images/zh-HK/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(按一下上方圖片以觀看本課程的影片)_

# Agentic RAG

本課程全面概述 Agentic Retrieval-Augmented Generation（Agentic RAG，代理式檢索增強生成），這是一種新興的 AI 範式，大型語言模型（LLM）會在從外部來源提取資訊的同時，自主規劃下一步。與靜態的「先檢索後閱讀」模式不同，Agentic RAG 會反覆呼叫 LLM，並穿插工具或函式呼叫及結構化輸出。系統會評估結果、改進查詢、按需要呼叫其他工具，並持續這個循環，直至得出滿意的解決方案。

## 簡介

如要使用 [Python notebook](./code_samples/05-python-agent-framework.ipynb)，請完成 [Foundry notebook 設定](../00-course-setup/README.md#verify-your-setup)。其知識庫位於記憶體中：不需要 Azure AI Search 服務、索引或金鑰。

本課程涵蓋以下內容

- **了解 Agentic RAG：** 了解 AI 中的新興範式，大型語言模型（LLM）會在從外部資料來源提取資訊的同時，自主規劃下一步。
- **掌握反覆迭代的製作者－檢查者模式：** 了解反覆呼叫 LLM 的循環，當中穿插工具或函式呼叫及結構化輸出，旨在提高正確性並處理格式錯誤的查詢。
- **探索實際應用：** 找出 Agentic RAG 大有用武之地的情境，例如以正確性為先的環境、複雜的資料庫互動，以及延伸工作流程。

## 學習目標

完成本課程後，你將了解如何／理解：

- **了解 Agentic RAG：** 了解 AI 中的新興範式，大型語言模型（LLM）會在從外部資料來源提取資訊的同時，自主規劃下一步。
- **反覆迭代的製作者－檢查者模式：** 掌握反覆呼叫 LLM 的循環概念，當中穿插工具或函式呼叫及結構化輸出，旨在提高正確性並處理格式錯誤的查詢。
- **掌控推理過程：** 了解系統掌控自身推理過程的能力，並自行決定如何處理問題，而不依賴預先定義的路徑。
- **工作流程：** 了解代理式模型如何獨立決定檢索市場趨勢報告、識別競爭對手資料、關聯內部銷售指標、綜合調查結果，以及評估策略。
- **反覆迴圈、工具整合與記憶：** 了解系統如何依賴循環式互動模式，在各個步驟中維持狀態和記憶，以避免重複迴圈並作出明智決策。
- **處理失效模式並自行修正：** 探索系統健全的自我修正機制，包括反覆迭代及重新查詢、使用診斷工具，以及在必要時交由人工監督。
- **代理能力的界限：** 了解 Agentic RAG 的限制，重點包括特定領域的自主能力、對基礎架構的依賴，以及遵守安全防護措施。
- **實際應用案例與價值：** 找出 Agentic RAG 大有用武之地的情境，例如以正確性為先的環境、複雜的資料庫互動，以及延伸工作流程。
- **治理、透明度與信任：** 了解治理和透明度的重要性，包括可解釋的推理、偏見控制，以及人工監督。

## 甚麼是 Agentic RAG？

Agentic Retrieval-Augmented Generation（Agentic RAG，代理式檢索增強生成）是一種新興的 AI 範式，大型語言模型（LLM）會在從外部來源提取資訊的同時，自主規劃下一步。與靜態的「先檢索後閱讀」模式不同，Agentic RAG 會反覆呼叫 LLM，並穿插工具或函式呼叫及結構化輸出。系統會評估結果、改進查詢、按需要呼叫其他工具，並持續這個循環，直至得出滿意的解決方案。這種反覆迭代的「製作者－檢查者」模式可提高正確性、處理格式錯誤的查詢，並確保結果品質上乘。

系統會主動掌控自身的推理過程，重寫失敗的查詢、選擇不同的檢索方法，並整合多種工具，例如 Azure AI Search 中的向量搜尋、SQL 資料庫或自訂 API，然後才定稿答案。代理式系統的顯著特點，是能夠掌控自身的推理過程。傳統 RAG 實作依賴預先定義的路徑，但代理式系統會根據找到的資訊品質，自主決定步驟順序。

## 定義 Agentic Retrieval-Augmented Generation（Agentic RAG）

Agentic Retrieval-Augmented Generation（Agentic RAG，代理式檢索增強生成）是 AI 開發中的新興範式，LLM 不但會從外部資料來源提取資訊，還會自主規劃下一步。與靜態的「先檢索後閱讀」模式或精心編寫的提示序列不同，Agentic RAG 會反覆呼叫 LLM，並穿插工具或函式呼叫及結構化輸出。每一輪互動中，系統都會評估已取得的結果，決定是否改進查詢，按需要呼叫其他工具，並持續這個循環，直至得出滿意的解決方案。

這種反覆迭代的「製作者－檢查者」運作模式，旨在提高正確性、處理格式錯誤的結構化資料庫查詢（例如 NL2SQL），並確保結果均衡且品質上乘。系統不會只依賴精心設計的提示鏈，而是會主動掌控自身的推理過程。它可以重寫失敗的查詢、選擇不同的檢索方法，並整合多種工具，例如 Azure AI Search 中的向量搜尋、SQL 資料庫或自訂 API，然後才定稿答案。這樣便不再需要過於複雜的協調框架。相反，一個相對簡單的「呼叫 LLM → 使用工具 → 呼叫 LLM → …」循環，就能產生精密而有根據的輸出。

![Agentic RAG 核心循環](../../../translated_images/zh-HK/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## 掌控推理過程

令系統具備「代理式」特質的顯著特點，是它能夠掌控自身的推理過程。傳統 RAG 實作往往依賴人類預先為模型定義路徑：以思維鏈列明要檢索甚麼內容，以及何時檢索。
但真正具備代理能力的系統，會自行決定如何處理問題。它不只是在執行指令碼，而是會根據找到的資訊品質，自主決定步驟順序。
例如，若要求它制定產品推出策略，它不會只依賴一個列明整個研究和決策工作流程的提示。相反，代理式模型會獨立決定：

1. 使用 Bing Web Grounding 檢索最新的市場趨勢報告
2. 使用 Azure AI Search 識別相關的競爭對手資料。
3.	使用 Azure SQL Database 關聯過往的內部銷售指標。
4. 透過 Azure OpenAI Service 協調，綜合調查結果並制定連貫的策略。
5.	評估策略是否有缺漏或不一致之處，如有需要便進行新一輪檢索。
所有這些步驟——改進查詢、選擇來源，以及反覆迭代直至對答案「滿意」——都由模型決定，而非由人類預先編寫指令。

## 反覆迴圈、工具整合與記憶

![工具整合架構](../../../translated_images/zh-HK/tool-integration.0f569710b5c17c10.webp)

代理式系統依賴循環式互動模式：

- **初始呼叫：** 將使用者的目標（即使用者提示）提供給 LLM。
- **呼叫工具：** 如果模型發現資訊不足或指示含糊，便會選擇工具或檢索方法，例如向量資料庫查詢（例如使用 Azure AI Search Hybrid search 搜尋私人資料）或結構化 SQL 呼叫，以收集更多背景資料。
- **評估及改進：** 檢視傳回的資料後，模型會判斷資訊是否足夠。如果不足，便會改進查詢、嘗試其他工具，或調整處理方式。
- **重複直至滿意：** 這個循環會持續進行，直至模型判定已掌握足夠資訊和證據，可以提供有充分理據支持的最終回應。
- **記憶與狀態：** 由於系統會在各個步驟中維持狀態和記憶，因此可以記起之前的嘗試及其結果，避免重複迴圈，並在處理過程中作出更明智的決定。

長此以往，這會帶來理解不斷深化的感覺，讓模型能夠處理複雜的多步驟任務，而不需要人類不斷介入或重新調整提示。

## 處理失效模式並自行修正

Agentic RAG 的自主能力亦包括健全的自我修正機制。當系統陷入困境，例如檢索到不相關的文件或遇到格式錯誤的查詢時，它可以：

- **反覆迭代並重新查詢：** 模型不會傳回價值低的回應，而是會嘗試新的搜尋策略、重寫資料庫查詢，或查看其他資料集。
- **使用診斷工具：** 系統可能會呼叫其他函式，協助偵錯其推理步驟，或確認所檢索資料的正確性。Azure AI Tracing 等工具對實現健全的可觀測性和監控至關重要。
- **交由人工監督：** 在高風險或屢次失敗的情況下，模型可能會標示不確定之處並要求人工指引。人類提供修正意見後，模型便可以在往後的處理中吸取教訓。

這種反覆迭代的動態方法讓模型得以持續改進，確保它不只是一次性的系統，還能從當前工作階段中的失誤吸取教訓。

![自我修正機制](../../../translated_images/zh-HK/self-correction.da87f3783b7f174b.webp)

## 代理能力的界限

儘管 Agentic RAG 在執行任務時具備自主能力，但它並不等同於通用人工智能。它的「代理式」能力僅限於人類開發人員提供的工具、資料來源和政策。它不能自行創造工具，也不能超越既定的領域界限。相反，它擅長靈活協調手頭的資源。
與更先進的 AI 形式相比，主要差異包括：

1. **特定領域的自主能力：** Agentic RAG 系統專注於在已知領域內達成使用者定義的目標，並運用重寫查詢或選擇工具等策略改善結果。
2. **依賴基礎架構：** 系統的能力取決於開發人員整合的工具和資料。沒有人工介入，它無法超越這些界限。
3. **遵守安全防護措施：** 道德指引、合規規則和商業政策仍然非常重要。代理的自由始終受安全措施和監督機制所限制（希望如此？）

## 實際應用案例與價值

Agentic RAG 在需要反覆改進和精準度的情境中大有用武之地：

1. **以正確性為先的環境：** 在合規檢查、監管分析或法律研究中，代理式模型可以反覆核實事實、查閱多個來源並重寫查詢，直至產生經過徹底審核的答案。
2. **複雜的資料庫互動：** 處理結構化資料時，查詢可能經常失敗或需要調整，系統便可以使用 Azure SQL 或 Microsoft Fabric OneLake 自主改進查詢，確保最終檢索結果符合使用者意圖。
3. **延伸工作流程：** 隨着新資訊出現，長時間執行的工作階段可能會不斷演變。Agentic RAG 能持續納入新資料，並隨着對問題範疇了解加深而調整策略。

## 治理、透明度與信任

隨着這些系統的推理自主性不斷提高，治理和透明度至關重要：

- **可解釋的推理：** 模型可以提供稽核軌跡，記錄它進行過的查詢、參考過的來源，以及得出結論時採取的推理步驟。Azure AI Content Safety 和 Azure AI Tracing / GenAIOps 等工具有助維持透明度及降低風險。
- **偏見控制與均衡檢索：** 開發人員可以調整檢索策略，確保考慮均衡且具代表性的資料來源，並定期審核輸出，以便在使用 Azure Machine Learning 的先進資料科學機構中透過自訂模型偵測偏見或偏頗模式。
- **人工監督與合規：** 對於敏感任務，人工審核仍然不可或缺。Agentic RAG 不會取代高風險決策中的人類判斷，而是透過提供經過更徹底審核的選項來輔助判斷。

使用能清楚記錄行動的工具至關重要。沒有這些工具，偵錯多步驟流程會非常困難。以下是 Literal AI（Chainlit 背後的公司）提供的 Agent 執行記錄範例：

![Agent 執行範例](../../../translated_images/zh-HK/AgentRunExample.471a94bc40cbdc0c.webp)

## 結論

Agentic RAG 代表 AI 系統處理複雜且以資料為本任務的自然演進。系統採用循環式互動模式、自主選擇工具，並持續改進查詢，直至得出高品質結果，從靜態地遵循提示，轉變為更具適應力、能考慮情境的決策者。儘管其能力仍受人類定義的基礎架構和道德指引所限制，這些代理式能力仍能為企業和終端使用者帶來更豐富、更動態，並且更實用的 AI 互動體驗。

### 對 Agentic RAG 有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並獲得 AI Agents 相關問題的解答。

## 其他資源

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">使用 Azure OpenAI Service 實作 Retrieval Augmented Generation (RAG)：了解如何在 Azure OpenAI Service 中使用自己的資料。此 Microsoft Learn 模組提供實作 RAG 的全面指南</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估與可觀測性</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">甚麼是 Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG：代理式檢索增強生成完整指南 – generation RAG 新聞</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">代理式 RAG：透過查詢改寫和自我查詢，全面提升你的 RAG 效能! Hugging Face 開源 AI 食譜</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">為 RAG 加入代理式層</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">知識助理的未來：Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">如何建構代理式 RAG 系統</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">使用 Microsoft Foundry Agent Service 擴展 AI 代理</a>

### 學術論文

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine：透過自我回饋反覆改進</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion：運用語言強化學習的語言代理</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC：大型語言模型可透過工具互動式批判自行修正</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 代理式檢索增強生成：代理式 RAG 概覽</a>

## 對此代理進行冒煙測試 (選修)

在你學會於 [第 16 課](../16-deploying-scalable-agents/README.md)部署代理後，你可以對本課的 `TravelRAGAgent` ——檢查它的回答是否有知識庫作為依據—— [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json)。請參閱 [`tests/README.md`](../tests/README.md) 了解如何執行。

## 上一課

[工具使用設計模式](../04-tool-use/README.md)

## 下一課

[建構值得信賴的 AI 代理](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->