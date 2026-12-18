# 在 Microsoft Foundry 中建立代理程式

在本練習中，您會在 Microsoft Foundry 專案中建立提示代理程式，並使用虛構的航班資訊進行測試。Foundry 會儲存模型、指示和工具的版本，並在您呼叫提示代理程式時執行其循環。本練習不會連接至真正的航空公司，也不會預訂航班。

## 先決條件

- Azure 訂閱，以及已部署聊天模型的 Microsoft Foundry 專案。
- 專案上的 **Foundry User** 角色。請按照 [課程設定](../00-course-setup/README.md) 登入並確認存取權限。
- 專案所在區域中可用的模型部署。模型呼叫可能會產生費用。

## 建立提示代理程式

1. 開啟 [Microsoft Foundry](https://ai.azure.com) 並選取您的專案。
2. 在專案首頁的 <strong>建置代理程式</strong>, 之下，選取 <strong>建立代理程式</strong>.
3. 輸入唯一的代理程式名稱，例如 `flight-assistant-demo`.
4. 選擇已部署的模型。
5. 新增指示，例如：

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. 選取 <strong>建立</strong> 以開啟代理程式遊樂場。如有提示，請檢閱並儲存代理程式定義。

## 測試多輪對話

1. 提問： `What time does Northstar 204 depart?`
2. 提出後續問題： `Which cities does it connect?`
3. 確認代理程式根據虛構的指示作答，並能在同一段對話中理解後續問題。

代理程式沒有即時航班資料。其回答展示了由指示支援的提示代理程式如何運作；這些回答並非旅遊資訊。

## 試用 Microsoft Copilot harness 預覽版

Microsoft Copilot harness 是一種可選的執行環境，適用於 <strong>新的提示代理程式</strong>, 而非另一種代理程式類型。若要在入口網站中試用，請建立另一個提示代理程式，並在建立時選取 **使用 Microsoft Copilot harness** 。在目前的預覽版中，您無法將現有代理程式切換至此執行環境。

專案必須位於支援的區域，並使用支援推理和工具呼叫的模型。預覽版預設會啟用隔離的工作區工具，但須遵守服務和組織政策。請使用虛構資料進行測試，並查看 [Copilot harness 指南](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)中的預覽版限制；請勿將此預覽版用於生產工作負載。

如需 SDK 方案，請參閱可執行的 [提示代理程式 harness 範例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)。此範例會建立名稱唯一的代理程式，透過代理程式範圍的 Responses 端點呼叫該代理程式，並移除對話和代理程式。

## 需要使用自己的程式碼時，請選擇託管式代理程式

託管式代理程式採用不同的部署方式：您提供應用程式程式碼和架構，而 Foundry 會執行產生的服務。部署需要額外的專案權限和服務設定；提示代理程式定義或本機 `ResponsesHostServer` 本身並不會部署程式碼。

請按照目前的 [託管式代理程式快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)。其中說明了專案權限、模型和追蹤先決條件、部署、呼叫及清理。如需了解本機架構代理程式與已部署代理程式的區別，請參閱 [課程 16](../16-deploying-scalable-agents/README.md).

## 清理

如果不再需要，請只刪除您建立的示範代理程式。如果其他課程或學員仍在使用共用專案和模型部署，請保留它們。SDK harness 範例會自動移除其建立的版本和對話。

## 延伸閱讀

- [建立提示代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry 中的提示代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [搭配提示代理程式使用 Microsoft Copilot harness (預覽版)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [部署託管式代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry 角色型存取控制](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->