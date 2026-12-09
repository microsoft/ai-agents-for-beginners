[![值得信賴的 AI 智能體](../../../translated_images/zh-MO/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(點擊上方圖片觀看本課程的影片)_

# 建立值得信賴的 AI 智能體

## 簡介

本課程將涵蓋：

- 如何建立及部署安全且有效的 AI 智能體
- 開發 AI 智能體時的重要安全考量。
- 開發 AI 智能體時如何維護資料及使用者私隱。

## 學習目標

完成本課程後，你將懂得如何：

- 識別及降低建立 AI 智能體時的風險。
- 實施安全措施，確保妥善管理資料及存取權限。
- 建立能維護資料私隱並提供優質使用者體驗的 AI 智能體。

## 安全性

首先來看看如何建立安全的智能體式應用程式。安全性是指 AI 智能體按照設計執行。作為智能體式應用程式的建構者，我們有方法和工具可將安全性最大化：

### 建立系統訊息框架

如果你曾使用大型語言模型 (LLM) 建立 AI 應用程式，就會知道設計穩健的系統提示或系統訊息有多重要。這些提示會為 LLM 與使用者及資料互動的方式訂立元規則、指示和指引。

對於 AI 智能體而言，系統提示更加重要，因為 AI 智能體需要高度具體的指示，才能完成我們為其設計的工作。

為了建立可擴展的系統提示，我們可以使用系統訊息框架，在應用程式中建立一個或多個智能體：

![建立系統訊息框架](../../../translated_images/zh-MO/system-message-framework.3a97368c92d11d68.webp)

#### 步驟 1：建立元系統訊息 

LLM 將使用元提示，為我們建立的智能體產生系統提示。我們會將其設計為範本，以便在需要時有效率地建立多個智能體。

以下是我們會提供給 LLM 的元系統訊息範例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步驟 2：建立基本提示

下一步是建立基本提示來描述 AI 智能體。你應包括智能體的角色、智能體將完成的工作，以及智能體的任何其他職責。

以下是一個範例：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步驟 3：向 LLM 提供基本系統訊息

現在，我們可以將元系統訊息作為系統訊息，並提供我們的基本系統訊息，藉此最佳化此系統訊息。

這將產生一則設計更完善、可用於引導 AI 智能體的系統訊息：

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### 步驟 4：反覆調整及改進

此系統訊息框架的價值，在於能更輕鬆地擴展並為多個智能體建立系統訊息，同時隨時間改進你的系統訊息。很少有系統訊息能在第一次就適用於你的完整使用情境。透過修改基本系統訊息並在系統中執行，作出細微調整及改進，便能比較和評估結果。

## 了解威脅

要建立值得信賴的 AI 智能體，了解並降低 AI 智能體面對的風險和威脅十分重要。以下只介紹 AI 智能體面對的部分不同威脅，以及你如何更妥善地規劃和準備應對。

![了解威脅](../../../translated_images/zh-MO/understanding-threats.89edeada8a97fc0f.webp)

### 工作及指示

<strong>說明：</strong>攻擊者嘗試透過提示或操縱輸入，改變 AI 智能體的指示或目標。

<strong>緩解措施</strong>：執行驗證檢查和輸入篩選器，在潛在危險的提示由 AI 智能體處理之前將其偵測出來。由於這些攻擊通常需要與智能體頻繁互動，限制對話中的回合數也是防止此類攻擊的另一種方法。

### 存取關鍵系統

<strong>說明</strong>：如果 AI 智能體能存取儲存敏感資料的系統和服務，攻擊者便可能破壞智能體與這些服務之間的通訊。這些攻擊可以是直接攻擊，也可以是透過智能體取得有關這些系統資訊的間接嘗試。

<strong>緩解措施</strong>：AI 智能體應只在有需要時才存取系統，以防止此類攻擊。智能體與系統之間的通訊亦應安全。實施驗證和存取控制是保護此資訊的另一種方法。

### 資源及服務過載

**說明：**AI 智能體可存取不同工具和服務以完成工作。攻擊者可以利用此能力，透過 AI 智能體向這些服務發送大量請求進行攻擊，可能導致系統故障或高昂費用。

<strong>緩解措施：</strong>實施政策，限制 AI 智能體可向服務發出的請求數量。限制對話回合數及向 AI 智能體發出的請求數量，也是防止此類攻擊的另一種方法。

### 知識庫投毒

<strong>說明：</strong>此類攻擊並非直接針對 AI 智能體，而是針對 AI 智能體會使用的知識庫及其他服務。這可能包括破壞 AI 智能體用來完成工作的資料或資訊，從而導致向使用者提供有偏見或非預期的回應。

<strong>緩解措施：</strong>定期驗證 AI 智能體會在工作流程中使用的資料。確保安全存取這些資料，並且只有可信任人士才能修改，以避免此類攻擊。

### 錯誤連鎖反應

**說明：**AI 智能體會存取各種工具和服務以完成工作。攻擊者造成的錯誤可能導致 AI 智能體所連接的其他系統故障，使攻擊波及範圍更廣，也更難排除故障。

<strong>緩解措施</strong>：避免此情況的一種方法，是讓 AI 智能體在受限環境中運作，例如在 Docker 容器中執行工作，以防止直接攻擊系統。建立後備機制，並在特定系統回應錯誤時執行重試邏輯，也是防止更大規模系統故障的另一種方法。

## 人工介入

建立值得信賴的 AI 智能體系統，另一種有效方法是採用人工介入機制。這會建立一個流程，讓使用者在智能體執行期間提供意見回饋。使用者實際上會在多智能體系統中擔任智能體，並透過批准或終止正在執行的程序來參與其中。

![人在迴圈中](../../../translated_images/zh-MO/human-in-the-loop.5f0068a678f62f4f.webp)

以下是使用 Microsoft Agent Framework 的程式碼片段，展示如何實現這個概念：

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## 結論

建立值得信賴的 AI 智能體，需要仔細設計、穩健的安全措施，以及持續反覆改進。透過實施結構化的元提示系統、了解潛在威脅及採用緩解策略，開發人員可以建立既安全又有效的 AI 智能體。此外，納入人工介入方法，可確保 AI 智能體符合使用者需求，同時將風險降至最低。隨著 AI 不斷發展，積極維護安全性、私隱及道德方面的考量，將是促進 AI 驅動系統的信任和可靠性的關鍵。

## 程式碼範例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：逐步示範元提示系統訊息框架。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：值得信賴的智能體的操作前核准關卡、風險分級及稽核記錄。

### 對建立值得信賴的 AI 智能體有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學員交流、參加辦公時間，並解答你對 AI 智能體的疑問。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估及可觀測性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全系統訊息</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">風險評估範本</a>

## 上一課

[智能體式 RAG](../05-agentic-rag/README.md)

## 下一課

[規劃設計模式](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->