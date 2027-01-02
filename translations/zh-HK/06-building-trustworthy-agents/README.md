[![值得信賴的 AI 代理程式](../../../translated_images/zh-HK/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(點擊上方圖片觀看本課程的影片)_

# 建立值得信賴的 AI 代理程式

## 簡介

本課程將涵蓋：

- 如何建置及部署安全有效的 AI 代理程式
- 開發 AI 代理程式時的重要安全考量。
- 開發 AI 代理程式時，如何保障資料及使用者私隱。

## 學習目標

完成本課程後，你將懂得如何：

- 識別並降低建立 AI 代理程式時的風險。
- 實施安全措施，確保妥善管理資料及存取權限。
- 建立保障資料私隱並提供優質使用者體驗的 AI 代理程式。

## 安全性

首先來看看如何建置安全的代理式應用程式。安全性是指 AI 代理程式按照設計運作。作為代理式應用程式的建置者，我們可以運用各種方法和工具，盡量提高安全性：

### 建立系統訊息框架

如果你曾經使用大型語言模型 (LLMs)，就會知道設計穩健的系統提示詞或系統訊息有多重要。這些提示詞會訂立中繼規則、指示和指引，說明 LLM 如何與使用者及資料互動。

對 AI 代理程式而言，系統提示詞更為重要，因為 AI 代理程式需要明確而具體的指示，才能完成我們為它們設計的工作。

為了建立可擴展的系統提示詞，我們可以使用系統訊息框架，在應用程式中建置一個或多個代理程式：

![建立系統訊息框架](../../../translated_images/zh-HK/system-message-framework.3a97368c92d11d68.webp)

#### 步驟 1：建立中繼系統訊息 

中繼提示詞會供 LLM 使用，以產生我們建立的代理程式所用的系統提示詞。我們會將它設計成範本，以便在有需要時有效率地建立多個代理程式。

以下是我們會提供給 LLM 的中繼系統訊息範例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步驟 2：建立基本提示詞

下一步是建立基本提示詞，描述 AI 代理程式。你應該包括代理程式的角色、它要完成的工作，以及它的其他職責。

以下是一個範例：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步驟 3：向 LLM 提供基本系統訊息

現在，我們可以透過將中繼系統訊息設為系統訊息，並提供基本系統訊息，來最佳化這則系統訊息。

這樣便會產生一則更適合用來引導 AI 代理程式的系統訊息：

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

#### 步驟 4：反覆調整並改進

這個系統訊息框架的價值，在於更容易為多個代理程式擴展建立系統訊息，並隨時間改進系統訊息。系統訊息很少能在第一次就完全符合你的使用情境。只要修改基本系統訊息，再透過系統執行，就能作出細微調整和改進，並比較及評估結果。

## 了解威脅

要建立值得信賴的 AI 代理程式，了解並降低其面對的風險和威脅十分重要。以下只會介紹 AI 代理程式面對的部分威脅，以及你如何更妥善地規劃和準備。

![了解威脅](../../../translated_images/zh-HK/understanding-threats.89edeada8a97fc0f.webp)

### 工作及指示

**描述:** 攻擊者會嘗試透過提示或操控輸入內容，改變 AI 代理程式的指示或目標。

<strong>緩解措施</strong>: 執行驗證檢查及輸入篩選，在 AI 代理程式處理提示之前偵測可能有害的內容。由於這類攻擊通常需要頻繁與代理程式互動，限制對話中的回合數也是防止此類攻擊的方法之一。

### 存取關鍵系統

<strong>描述</strong>: 如果 AI 代理程式可以存取儲存敏感資料的系統和服務，攻擊者便可能入侵代理程式與這些服務之間的通訊。攻擊者可能直接發動攻擊，或透過代理程式間接嘗試取得這些系統的資訊。

<strong>緩解措施</strong>: AI 代理程式只應在有需要時才存取系統，以防止此類攻擊。代理程式與系統之間的通訊亦應受到保護。實施驗證和存取控制是保護這些資訊的另一種方法。

### 資源及服務超載

**描述:** AI 代理程式可以存取不同的工具和服務來完成工作。攻擊者可以利用這項能力，透過 AI 代理程式向這些服務發送大量要求，令系統故障或產生高昂費用。

**緩解措施:** 實施政策，限制 AI 代理程式向服務發出的要求數量。限制對話回合數，以及使用者向 AI 代理程式發出的要求數量，也是防止此類攻擊的方法。

### 知識庫投毒

**描述:** 這類攻擊並非直接針對 AI 代理程式，而是針對代理程式會使用的知識庫及其他服務。攻擊者可能會破壞 AI 代理程式用來完成工作的資料或資訊，令代理程式向使用者提供有偏差或非預期的回應。

**緩解措施:** 定期驗證 AI 代理程式在工作流程中會使用的資料。確保安全地存取這些資料，並且只由可信任的人員修改，以避免此類攻擊。

### 連鎖錯誤

**描述:** AI 代理程式會存取各種工具和服務來完成工作。攻擊者造成的錯誤可能導致 AI 代理程式連接的其他系統故障，令攻擊擴大並更難排查。

<strong>緩解措施</strong>: 其中一種避免方法，是讓 AI 代理程式在受限環境中運作，例如在 Docker 容器中執行工作，以防止直接攻擊系統。另一種防止更大規模系統故障的方法，是在特定系統發生錯誤時，建立後備機制和重試邏輯。

## 人在迴圈中

建立值得信賴的 AI 代理程式系統的另一個有效方法，是採用人在迴圈中的方式。這會建立一個流程，讓使用者在代理程式執行期間向其提供意見回饋。使用者實際上會在多代理程式系統中充當代理程式，並透過批准或終止正在執行的程序來參與。

![人在迴圈中](../../../translated_images/zh-HK/human-in-the-loop.5f0068a678f62f4f.webp)

以下程式碼片段使用 Microsoft Agent Framework，展示如何實作這個概念：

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

## 總結

建立值得信賴的 AI 代理程式，需要審慎的設計、穩健的安全措施，以及持續反覆改進。透過實施結構化的中繼提示系統、了解潛在威脅並採取緩解策略，開發人員可以建立既安全又有效的 AI 代理程式。此外，採用人在迴圈中的方式，可確保 AI 代理程式持續符合使用者的需要，同時將風險降至最低。隨着 AI 持續發展，對安全性、私隱和道德考量保持積極主動，將是建立 AI 驅動系統的信任和可靠性的關鍵。

## 程式碼範例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：逐步示範中繼提示詞系統訊息框架。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：值得信賴的代理程式所用的動作前批准關卡、風險分級及審計記錄。

### 對建立值得信賴的 AI 代理程式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ，與其他學員交流、參加辦公時間，並解答你對 AI 代理程式的疑問。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估和可觀測性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全性系統訊息</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">風險評估範本</a>

## 上一課

[代理式 RAG](../05-agentic-rag/README.md)

## 下一課

[規劃設計模式](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->