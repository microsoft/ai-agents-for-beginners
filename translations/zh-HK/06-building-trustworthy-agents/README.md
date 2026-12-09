[![可信賴的 AI 代理](../../../translated_images/zh-HK/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(按一下上方圖片以觀看本課程的影片)_

# 建立可信賴的 AI 代理

## 簡介

本課程將涵蓋：

- 如何建立及部署安全而有效的 AI 代理
- 開發 AI 代理時的重要安全考慮因素。
- 開發 AI 代理時如何保障資料和使用者私隱。

## 學習目標

完成本課程後，你將懂得如何：

- 識別及降低建立 AI 代理時的風險。
- 實施安全措施，確保妥善管理資料及存取權限。
- 建立保障資料私隱並提供優質使用者體驗的 AI 代理。

## 安全性

我們先來看看如何建立安全的代理式應用程式。安全性是指 AI 代理按照設計運作。作為代理式應用程式的建置者，我們有方法和工具可將安全性提升至最高：

### 建立系統訊息架構

如果你曾使用大型語言模型 (LLM) 建立 AI 應用程式，就會知道設計穩健的系統提示或系統訊息有多重要。這些提示會訂立中繼規則、指示和指引，說明 LLM 如何與使用者及資料互動。

對於 AI 代理而言，系統提示更加重要，因為 AI 代理需要非常明確的指示，才能完成我們為它們設計的工作。

若要建立可擴展的系統提示，我們可以使用系統訊息架構，在應用程式中建立一個或多個代理：

![建立系統訊息架構](../../../translated_images/zh-HK/system-message-framework.3a97368c92d11d68.webp)

#### 步驟 1：建立中繼系統訊息 

LLM 會使用中繼提示，為我們建立的代理產生系統提示。我們會將它設計成範本，以便在需要時有效率地建立多個代理。

以下是我們會提供給 LLM 的中繼系統訊息範例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步驟 2：建立基本提示

下一步是建立基本提示來描述 AI 代理。你應該包括代理的角色、代理要完成的工作，以及代理的任何其他職責。

以下是範例：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步驟 3：向 LLM 提供基本系統訊息

現在，我們可以將中繼系統訊息設為系統訊息，並提供基本系統訊息，藉此最佳化這個系統訊息。

這樣便會產生一則更適合用來引導 AI 代理的系統訊息：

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

這個系統訊息架構的價值，在於讓你更輕鬆地為多個代理建立系統訊息，並隨時間推移改進系統訊息。很少有系統訊息能在第一次嘗試時就適用於你的整個使用情境。你可以修改基本系統訊息並透過系統執行，作出小幅調整和改進，以便比較和評估結果。

## 了解威脅

若要建立可信賴的 AI 代理，了解並降低 AI 代理面對的風險和威脅非常重要。讓我們看看 AI 代理面對的部分不同威脅，以及你可以如何更妥善地規劃和準備。

![了解威脅](../../../translated_images/zh-HK/understanding-threats.89edeada8a97fc0f.webp)

### 工作和指示

<strong>描述：</strong>攻擊者嘗試透過提示或操縱輸入內容，改變 AI 代理的指示或目標。

<strong>緩解措施</strong>：執行驗證檢查和輸入篩選器，在 AI 代理處理提示之前偵測可能有害的提示。由於這類攻擊通常需要頻繁與代理互動，因此限制對話中的回合數也是防止這類攻擊的方法之一。

### 存取關鍵系統

<strong>描述</strong>：如果 AI 代理可以存取儲存敏感資料的系統和服務，攻擊者便可攻破代理與這些服務之間的通訊。這些攻擊可以是直接攻擊，也可以是透過代理取得有關這些系統的資訊的間接嘗試。

<strong>緩解措施</strong>：AI 代理應只在有需要時才獲准存取系統，以防止這類攻擊。代理與系統之間的通訊也應受到保護。實施驗證和存取控制也是保護這些資訊的方法之一。

### 資源和服務過載

**描述：**AI 代理可以存取不同的工具和服務以完成工作。攻擊者可以利用這項能力，透過 AI 代理向這些服務發送大量要求，攻擊這些服務，可能導致系統故障或高昂成本。

<strong>緩解措施：</strong>實施政策，限制 AI 代理可以向服務發出的要求數量。限制對話回合數和 AI 代理的要求數量，也是防止這類攻擊的方法之一。

### 知識庫污染

<strong>描述：</strong>這類攻擊並非直接針對 AI 代理，而是針對 AI 代理會使用的知識庫和其他服務。這可能涉及損毀 AI 代理用來完成工作的資料或資訊，從而導致向使用者提供有偏見或非預期的回應。

<strong>緩解措施：</strong>定期驗證 AI 代理在工作流程中會使用的資料。確保這些資料的存取受到保護，而且只由可信賴的人員修改，以避免這類攻擊。

### 錯誤連鎖反應

**描述：**AI 代理會存取各種工具和服務以完成工作。攻擊者造成的錯誤可能導致 AI 代理連接的其他系統故障，使攻擊影響範圍更廣，亦更難排解。

<strong>緩解措施</strong>：避免這種情況的方法之一，是讓 AI 代理在有限的環境中運作，例如在 Docker 容器中執行工作，以防止直接攻擊系統。當特定系統傳回錯誤時建立後備機制和重試邏輯，也是防止更大規模系統故障的方法之一。

## 人在迴圈中

建立可信賴的 AI 代理系統的另一個有效方法，是採用人在迴圈中的方式。這種方式會建立一個流程，讓使用者能在執行期間向代理提供意見回饋。使用者實際上會在多代理系統中充當代理，並透過批准或終止執行中的程序參與其中。

![人在迴圈中](../../../translated_images/zh-HK/human-in-the-loop.5f0068a678f62f4f.webp)

以下是使用 Microsoft Agent Framework 的程式碼片段，展示如何實作這個概念：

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

建立可信賴的 AI 代理需要謹慎設計、穩健的安全措施，以及持續反覆改進。透過實施有結構的中繼提示系統、了解潛在威脅，以及採取緩解策略，開發人員可以建立既安全又有效的 AI 代理。此外，採用人在迴圈中的方式可確保 AI 代理符合使用者需求，同時將風險降至最低。隨着 AI 持續發展，積極應對安全性、私隱和道德考慮因素，將是促進 AI 驅動系統的信任和可靠性的關鍵。

## 程式碼範例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：中繼提示系統訊息架構的逐步示範。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：為可信賴代理設定行動前批准關卡、風險分級和稽核記錄。

### 對建立可信賴的 AI 代理有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學員交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估和可觀測性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全系統訊息</a>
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