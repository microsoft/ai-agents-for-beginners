[![值得信賴的 AI 代理](../../../translated_images/zh-TW/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(點擊上方圖片觀看本課程影片)_

# 建立值得信賴的 AI 代理

## 簡介

本課程將涵蓋：

- 如何建立並部署安全且有效的 AI 代理
- 開發 AI 代理時的重要安全考量。
- 開發 AI 代理時如何維護資料和使用者隱私。

## 學習目標

完成本課程後，您將了解如何：

- 辨識並降低建立 AI 代理時的風險。
- 實作安全措施，確保妥善管理資料和存取權限。
- 建立能維護資料隱私並提供優質使用者體驗的 AI 代理。

## 安全性

首先來看看如何建立安全的代理式應用程式。安全性是指 AI 代理依照設計運作。身為代理式應用程式的建置者，我們有各種方法和工具可以盡可能提高安全性：

### 建立系統訊息架構

如果您曾使用大型語言模型 (LLM) 建立 AI 應用程式，就會知道設計健全的系統提示或系統訊息有多重要。這些提示會設定中繼規則、指示和準則，規範 LLM 如何與使用者和資料互動。

對 AI 代理而言，系統提示更為重要，因為 AI 代理需要非常具體的指示，才能完成我們為其設計的任務。

若要建立可擴充的系統提示，我們可以使用系統訊息架構，在應用程式中建立一或多個代理：

![建立系統訊息架構](../../../translated_images/zh-TW/system-message-framework.3a97368c92d11d68.webp)

#### 步驟 1：建立中繼系統訊息

中繼提示將由 LLM 用來產生我們所建立代理的系統提示。我們會將它設計為範本，以便在需要時有效率地建立多個代理。

以下是我們會提供給 LLM 的中繼系統訊息範例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步驟 2：建立基本提示

下一個步驟是建立基本提示來描述 AI 代理。您應該說明代理的角色、代理要完成的任務，以及代理的任何其他職責。

範例如下：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步驟 3：將基本系統訊息提供給 LLM

現在，我們可以將中繼系統訊息設為系統訊息，並提供基本系統訊息，藉此最佳化此系統訊息。

這會產生一則更適合用來引導 AI 代理的系統訊息：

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

此系統訊息架構的價值在於，讓您能更輕鬆地為多個代理建立系統訊息，並隨著時間改進系統訊息。系統訊息很少能在第一次就適用於您的完整使用情境。您可以變更基本系統訊息並透過系統執行，進行小幅調整和改進，藉此比較並評估結果。

## 了解威脅

若要建立值得信賴的 AI 代理，了解並降低 AI 代理所面臨的風險和威脅非常重要。接下來我們只會探討 AI 代理面臨的部分威脅，以及您如何更妥善地規劃並做好準備。

![了解威脅](../../../translated_images/zh-TW/understanding-threats.89edeada8a97fc0f.webp)

### 任務與指示

<strong>說明：</strong>攻擊者試圖透過提示或操控輸入，變更 AI 代理的指示或目標。

<strong>緩解措施</strong>：執行驗證檢查和輸入篩選器，在潛在危險的提示由 AI 代理處理之前加以偵測。由於這類攻擊通常需要與代理頻繁互動，因此限制對話中的回合數，也是防止這類攻擊的方法。

### 存取關鍵系統

<strong>說明</strong>：如果 AI 代理能存取儲存敏感資料的系統和服務，攻擊者就可能破壞代理與這些服務之間的通訊。這可能是直接攻擊，也可能是透過代理間接取得這些系統資訊的嘗試。

<strong>緩解措施</strong>：AI 代理應僅在必要時才存取系統，以防止這類攻擊。代理與系統之間的通訊也應受到保護。實作驗證和存取控制是保護此資訊的另一種方法。

### 資源與服務過載

**說明：**AI 代理可以存取不同的工具和服務來完成任務。攻擊者可以利用此功能，透過 AI 代理向這些服務大量傳送要求，攻擊這些服務，進而導致系統故障或高額費用。

<strong>緩解措施：</strong>實作原則，限制 AI 代理對服務提出要求的次數。限制 AI 代理的對話回合數和要求數，是防止這類攻擊的另一種方法。

### 知識庫中毒

<strong>說明：</strong>這類攻擊不會直接針對 AI 代理，而是針對 AI 代理會使用的知識庫和其他服務。攻擊可能會竄改 AI 代理用來完成任務的資料或資訊，導致對使用者產生偏頗或非預期的回應。

<strong>緩解措施：</strong>定期驗證 AI 代理在工作流程中會使用的資料。確保安全地存取這些資料，並且只有受信任的人員才能變更，以避免這類攻擊。

### 連鎖錯誤

**說明：**AI 代理會存取各種工具和服務來完成任務。攻擊者造成的錯誤可能會導致 AI 代理所連線的其他系統故障，使攻擊擴散得更廣，也更難進行疑難排解。

<strong>緩解措施</strong>：避免這種情況的一種方法，是讓 AI 代理在受限環境中運作，例如在 Docker 容器中執行任務，以防止直接攻擊系統。當特定系統回應錯誤時，建立備援機制和重試邏輯，也是防止更大規模系統故障的方法。

## 人機協作

建立值得信賴的 AI 代理系統的另一種有效方法，是採用人機協作。這會建立一個流程，讓使用者能在代理執行期間提供意見回饋。使用者實際上會在多代理系統中扮演代理的角色，並透過核准或終止執行中的流程來參與。

![人機協作](../../../translated_images/zh-TW/human-in-the-loop.5f0068a678f62f4f.webp)

以下是使用 Microsoft Agent Framework 的程式碼片段，示範如何實作這個概念：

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

建立值得信賴的 AI 代理需要審慎的設計、健全的安全措施，以及持續反覆調整。透過實作結構化的中繼提示系統、了解潛在威脅並採取緩解策略，開發人員可以建立安全且有效的 AI 代理。此外，納入人機協作的方法，可確保 AI 代理持續符合使用者需求，同時將風險降至最低。隨著 AI 持續演進，積極維護安全性、隱私和倫理考量，將是促進 AI 驅動系統信任度和可靠性的關鍵。

## 程式碼範例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：中繼提示系統訊息架構的逐步示範。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：為值得信賴的代理設定執行前核准關卡、風險分級和稽核記錄。

### 對建立值得信賴的 AI 代理還有其他問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 其他資源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的負責任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的評估與可觀測性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全性系統訊息</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">風險評估範本</a>

## 上一課

[代理式 RAG](../05-agentic-rag/README.md)

## 下一課

[規劃設計模式](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->