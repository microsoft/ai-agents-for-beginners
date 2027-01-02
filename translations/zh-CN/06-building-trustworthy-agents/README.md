[![值得信赖的 AI 智能体](../../../translated_images/zh-CN/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(点击上方图片观看本课视频)_

# 构建值得信赖的 AI 智能体

## 简介

本课将介绍：

- 如何构建和部署安全有效的 AI 智能体
- 开发 AI 智能体时的重要安全注意事项。
- 开发 AI 智能体时如何维护数据和用户隐私。

## 学习目标

完成本课后，你将了解如何：

- 识别并缓解创建 AI 智能体时的风险。
- 实施安全措施，确保妥善管理数据和访问权限。
- 创建能够维护数据隐私并提供优质用户体验的 AI 智能体。

## 安全性

首先来了解如何构建安全的智能体应用。安全性意味着 AI 智能体按照设计要求运行。作为智能体应用的构建者，我们可以借助以下方法和工具最大限度地提高安全性：

### 构建系统消息框架

如果你曾使用大型语言模型 (LLM)构建 AI 应用，就会知道设计稳健的系统提示或系统消息有多重要。这些提示会为 LLM 与用户和数据交互的方式确立元规则、指令和准则。

对于 AI 智能体而言，系统提示更加重要，因为 AI 智能体需要非常具体的指令，才能完成我们为其设计的任务。

为了创建可扩展的系统提示，我们可以使用系统消息框架，在应用中构建一个或多个智能体：

![构建系统消息框架](../../../translated_images/zh-CN/system-message-framework.3a97368c92d11d68.webp)

#### 步骤 1：创建元系统消息 

元提示将由 LLM 用来生成我们所创建智能体的系统提示。我们将其设计为模板，以便在需要时高效创建多个智能体。

以下是我们提供给 LLM 的元系统消息示例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步骤 2：创建基本提示

下一步是创建一个基本提示，用于描述 AI 智能体。应包括智能体的角色、智能体将完成的任务，以及智能体的其他职责。

示例如下：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步骤 3：向 LLM 提供基本系统消息

现在，我们可以将元系统消息作为系统消息，并提供基本系统消息，以此优化该系统消息。

这样就能生成一条设计得更完善、可用于指导 AI 智能体的系统消息：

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

#### 步骤 4：迭代和改进

使用此系统消息框架的好处在于，它可以更轻松地为多个智能体扩展创建系统消息，并随着时间推移不断改进系统消息。很少有系统消息能在第一次尝试时就适用于你的全部用例。通过修改基本系统消息并将其输入系统，你可以进行细微调整和改进，并据此比较和评估结果。

## 了解威胁

要构建值得信赖的 AI 智能体，了解并缓解其面临的风险和威胁至关重要。下面仅介绍 AI 智能体面临的部分威胁，以及如何更好地规划和应对这些威胁。

![了解威胁](../../../translated_images/zh-CN/understanding-threats.89edeada8a97fc0f.webp)

### 任务和指令

**说明:** 攻击者试图通过提示或操纵输入来更改 AI 智能体的指令或目标。

<strong>缓解措施</strong>: 在 AI 智能体处理提示之前，执行验证检查并使用输入筛选器来检测可能有害的提示。由于此类攻击通常需要与智能体频繁交互，因此限制对话轮数也是防范这类攻击的一种方法。

### 访问关键系统

<strong>说明</strong>: 如果 AI 智能体能够访问存储敏感数据的系统和服务，攻击者就可能破坏智能体与这些服务之间的通信。这类攻击可能是直接攻击，也可能是试图通过智能体间接获取有关这些系统的信息。

<strong>缓解措施</strong>: AI 智能体应仅在必要时访问系统，以防范此类攻击。智能体与系统之间的通信也应受到保护。实施身份验证和访问控制也是保护此类信息的一种方式。

### 资源和服务过载

**说明:** AI 智能体可以访问不同的工具和服务来完成任务。攻击者可以利用这一能力，通过 AI 智能体向这些服务发送大量请求，从而发动攻击，可能导致系统故障或高昂费用。

**缓解措施:** 制定策略，限制 AI 智能体向服务发出的请求数量。限制与 AI 智能体的对话轮数及请求数量，也是防范此类攻击的一种方法。

### 知识库投毒

**说明:** 这类攻击并不直接针对 AI 智能体，而是针对 AI 智能体将要使用的知识库和其他服务。攻击者可能会篡改 AI 智能体用于完成任务的数据或信息，从而导致向用户提供有偏见或非预期的答复。

**缓解措施:** 定期验证 AI 智能体将在工作流中使用的数据。确保对此类数据的访问安全，并且只有可信人员才能更改数据，以避免此类攻击。

### 级联错误

**说明:** AI 智能体会访问各种工具和服务来完成任务。攻击者造成的错误可能导致 AI 智能体所连接的其他系统发生故障，使攻击影响范围扩大，并更难排查。

<strong>缓解措施</strong>: 一种避免此类情况的方法是让 AI 智能体在受限环境中运行，例如在 Docker 容器中执行任务，以防止直接攻击系统。当某些系统返回错误时，创建回退机制和重试逻辑也是防止更大范围系统故障的一种方法。

## 人在回路

构建值得信赖的 AI 智能体系统的另一种有效方法是采用人在回路机制。通过这种机制，用户可以在智能体运行期间提供反馈。用户实际上会在多智能体系统中充当智能体，通过批准或终止正在运行的流程来发挥作用。

![人在回路](../../../translated_images/zh-CN/human-in-the-loop.5f0068a678f62f4f.webp)

以下代码片段使用 Microsoft Agent Framework 展示了如何实现这一概念：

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

## 总结

构建值得信赖的 AI 智能体需要谨慎设计、稳健的安全措施和持续迭代。通过实施结构化的元提示系统、了解潜在威胁并采取缓解策略，开发者可以创建既安全又有效的 AI 智能体。此外，采用人在回路的方法，可确保 AI 智能体始终满足用户需求，同时最大限度地降低风险。随着 AI 不断发展，积极维护安全、隐私和伦理方面的考量，对于促进 AI 驱动系统的信任与可靠性至关重要。

## 代码示例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：逐步演示元提示系统消息框架。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：用于值得信赖的智能体的操作前审批关卡、风险分级和审计日志记录。

### 对构建值得信赖的 AI 智能体还有更多疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加答疑时间，并获取 AI 智能体相关问题的解答。

## 其他资源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 的负责任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的评估和可观测性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全系统消息</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">风险评估模板</a>

## 上一课

[智能体 RAG](../05-agentic-rag/README.md)

## 下一课

[规划设计模式](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->