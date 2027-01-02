[![值得信賴的 AI 代理](../../../translated_images/zh-MO/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(點擊上方圖片觀看本課影片)_

# 建構值得信賴的 AI 代理

## 簡介

本課將涵蓋：

- 如何建構及部署安全有效的 AI 代理
- 開發 AI 代理時的重要安全考量。
- 開發 AI 代理時如何保障資料及使用者私隱。

## 學習目標

完成本課後，你將了解如何：

- 識別及降低建立 AI 代理時的風險。
- 實施安全措施，確保妥善管理資料及存取權限。
- 建立保障資料私隱並提供優質使用者體驗的 AI 代理。

## 安全性

首先，讓我們看看如何建構安全的代理式應用程式。安全性是指 AI 代理按照設計運作。作為代理式應用程式的建構者，我們可以運用以下方法和工具，盡量提高安全性：

### 建立系統訊息架構

如果你曾使用大型語言模型 (LLMs)建立 AI 應用程式，就會知道設計穩健的系統提示詞或系統訊息有多重要。這些提示詞會訂立中繼規則、指示及指引，說明 LLM 如何與使用者及資料互動。

對於 AI 代理而言，系統提示詞更為重要，因為 AI 代理需要非常具體的指示，才能完成我們為其設計的任務。

為了建立可擴展的系統提示詞，我們可以運用系統訊息架構，在應用程式中建構一個或多個代理：

![建立系統訊息架構](../../../translated_images/zh-MO/system-message-framework.3a97368c92d11d68.webp)

#### 步驟 1：建立中繼系統訊息 

中繼提示詞將由 LLM 用來產生我們建立的代理所需的系統提示詞。我們會將它設計成範本，以便在需要時有效率地建立多個代理。

以下是我們會提供給 LLM 的中繼系統訊息範例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步驟 2：建立基本提示詞

下一步是建立基本提示詞來描述 AI 代理。你應包括代理的角色、代理將完成的任務，以及代理的任何其他職責。

以下是範例：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步驟 3：向 LLM 提供基本系統訊息

現在，我們可以將中繼系統訊息設為系統訊息，並提供基本系統訊息，以此最佳化這則系統訊息。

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

此系統訊息架構的價值，在於能更輕鬆地為多個代理建立系統訊息，並隨時間改進這些訊息。很少會有系統訊息能在首次使用時就完全符合你的使用情境。只要修改基本系統訊息，再透過系統執行，就能作出小幅調整及改進，並比較和評估結果。

## 了解威脅

要建構值得信賴的 AI 代理，了解並降低其所面對的風險及威脅十分重要。讓我們看看 AI 代理可能面對的部分威脅，以及如何更妥善地規劃和應對。

![了解威脅](../../../translated_images/zh-MO/understanding-threats.89edeada8a97fc0f.webp)

### 任務及指示

**說明:** 攻擊者會嘗試透過提示或操縱輸入內容，改變 AI 代理的指示或目標。

<strong>緩解措施</strong>: 在 AI 代理處理提示之前，執行驗證檢查及輸入篩選，以偵測可能有危險的提示。由於這類攻擊通常需要與代理頻繁互動，因此限制對話回合數也是防止這類攻擊的方法之一。

### 存取關鍵系統

<strong>說明</strong>: 如果 AI 代理可以存取儲存敏感資料的系統及服務，攻擊者便可能侵害代理與這些服務之間的通訊。這些攻擊可以是直接攻擊，也可以是透過代理間接取得這些系統資料的嘗試。

<strong>緩解措施</strong>: AI 代理只應在必要時獲授予系統存取權，以防止這類攻擊。代理與系統之間的通訊也應受到保護。實施驗證及存取控制，是保護這些資料的另一種方法。

### 資源及服務過載

**說明:** AI 代理可以存取不同工具及服務以完成任務。攻擊者可利用這項能力，透過 AI 代理向這些服務大量發送請求，可能導致系統故障或成本大幅增加。

**緩解措施:** 實施政策，限制 AI 代理可向服務發出的請求數量。限制 AI 代理的對話回合數及請求數，也是防止這類攻擊的方法之一。

### 知識庫投毒

**說明:** 這類攻擊並非直接針對 AI 代理，而是針對 AI 代理將使用的知識庫及其他服務。攻擊者可能會破壞 AI 代理用來完成任務的資料或資訊，導致代理向使用者提供帶有偏見或非預期的回應。

**緩解措施:** 定期驗證 AI 代理在工作流程中使用的資料。確保資料存取安全，並且只有受信任的人員可以修改資料，以避免這類攻擊。

### 連鎖錯誤

**說明:** AI 代理會存取各種工具及服務以完成任務。攻擊者造成的錯誤可能導致 AI 代理所連接的其他系統故障，使攻擊擴大並更難排查。

<strong>緩解措施</strong>: 其中一種避免方法是讓 AI 代理在受限環境中運作，例如在 Docker 容器中執行任務，以防止直接攻擊系統。當特定系統回應錯誤時，建立備援機制及重試邏輯，也是避免更大規模系統故障的方法之一。

## 人在迴路中

建構值得信賴的 AI 代理系統的另一種有效方法，是採用人在迴路中的做法。這樣便能建立一個流程，讓使用者在代理執行期間提供意見回饋。使用者實際上會在多代理系統中擔任代理的角色，並透過批准或終止正在執行的程序來參與其中。

![人在迴路中](../../../translated_images/zh-MO/human-in-the-loop.5f0068a678f62f4f.webp)

以下程式碼片段使用 Microsoft Agent Framework，示範如何實現這個概念：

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

建構值得信賴的 AI 代理，需要審慎設計、穩健的安全措施，以及持續反覆改進。透過實施有系統的中繼提示詞機制、了解潛在威脅並採取緩解策略，開發人員便能建立既安全又有效的 AI 代理。此外，採用人在迴路中的方式，可確保 AI 代理持續配合使用者需求，同時將風險降至最低。隨着 AI 不斷發展，積極維護安全性、私隱及倫理方面的考量，將是促進 AI 驅動系統建立信任及可靠性的關鍵。

## 程式碼範例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：中繼提示詞系統訊息架構的逐步示範。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：為值得信賴的代理設定動作前批准關卡、風險分級及稽核記錄。

### 對建構值得信賴的 AI 代理有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估及可觀測性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全系統訊息</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">風險評估範本</a>

## 上一課

[代理式 RAG](../05-agentic-rag/README.md)

## 下一課

[規劃設計模式](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->