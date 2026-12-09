# 在 Microsoft Foundry 中建立代理程式

在本練習中，你會在 Microsoft Foundry 專案中建立提示代理程式，並使用虛構的航班資訊測試它。Foundry 會儲存模型版本、指示和工具，然後在你叫用代理程式時執行提示代理程式循環。本練習不會連接至真實航空公司或預訂航班。

## 先決條件

- Azure 訂用帳戶，以及已部署聊天模型的 Microsoft Foundry 專案。
- 專案中的 **Foundry User** 角色。請按照[課程設定](../00-course-setup/README.md)登入並確認存取權。
- 專案所在區域中可用的模型部署。模型呼叫可能會產生費用。

## 建立提示代理程式

1. 開啟 [Microsoft Foundry](https://ai.azure.com)，然後選取你的專案。
2. 在專案首頁的 <strong>建置代理程式</strong> 下，選取 <strong>建立代理程式</strong>。
3. 輸入唯一的代理程式名稱，例如 `flight-assistant-demo`。
4. 選擇已部署的模型。
5. 加入類似以下的指示：

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. 選取 <strong>建立</strong> 以開啟代理程式遊樂場。如有提示，請檢閱並儲存代理程式定義。

## 測試多輪對話

1. 詢問：`What time does Northstar 204 depart?`
2. 提出後續問題：`Which cities does it connect?`
3. 確認代理程式會根據虛構的指示回答，並能在同一段對話中理解後續問題。

代理程式沒有即時航班資料。它的回答示範了由指示支援的提示代理程式如何運作；這些回答並非旅遊資訊。

## 試用 Microsoft Copilot harness 預覽版

Microsoft Copilot harness 是<strong>新提示代理程式</strong>可選用的執行階段，並非另一種代理程式類型。若要在入口網站中試用，請建立另一個提示代理程式，並在建立時選取 **使用 Microsoft Copilot harness**。在目前的預覽版中，你無法將現有代理程式切換至此執行階段。

專案必須位於支援的區域，並使用支援推理和工具呼叫的模型。預覽版預設會啟用隔離的工作區工具，但須遵守服務和組織原則。請使用虛構資料進行測試，查看[Copilot harness 指南](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)中的預覽版限制，並避免將此預覽版用於正式環境工作負載。

如需 SDK 途徑，請參閱可執行的[提示代理程式 harness 範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)。此範例會建立唯一命名的代理程式，透過代理程式範圍的 Responses 端點叫用它，並移除對話和代理程式。

## 需要使用自己的程式碼時，請選擇託管代理程式

託管代理程式是另一種部署途徑：你提供應用程式程式碼和架構，而 Foundry 會執行產生的服務。部署需要額外的專案權限和服務設定；提示代理程式定義或單獨的本機 `ResponsesHostServer` 並不會部署程式碼。

請按照最新的[託管代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)進行操作。該文件說明專案權限、模型和追蹤先決條件、部署、叫用及清理。如需了解本機架構代理程式與已部署代理程式的分別，請參閱[第 16 課](../16-deploying-scalable-agents/README.md)。

## 清理

如果不再需要，請只刪除你建立的示範代理程式。如果其他課程或學員也會使用共用專案和模型部署，請保留它們。SDK harness 範例會自動移除它建立的版本和對話。

## 延伸閱讀

- [建立提示代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry 中的提示代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [將 Microsoft Copilot harness 與提示代理程式搭配使用（預覽版）](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [部署託管代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry 角色型存取控制](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->