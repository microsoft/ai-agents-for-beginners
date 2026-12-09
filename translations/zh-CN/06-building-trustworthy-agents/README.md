[![可信赖的 AI 智能体](../../../translated_images/zh-CN/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(点击上方图片观看本课视频)_

# 构建可信赖的 AI 智能体

## 简介

本课将介绍：

- 如何构建和部署安全且有效的 AI 智能体
- 开发 AI 智能体时的重要安全注意事项。
- 开发 AI 智能体时如何维护数据和用户隐私。

## 学习目标

完成本课后，你将了解如何：

- 识别并缓解创建 AI 智能体时的风险。
- 实施安全措施，确保妥善管理数据和访问权限。
- 创建能够维护数据隐私并提供优质用户体验的 AI 智能体。

## 安全

首先来了解如何构建安全的智能体应用。安全意味着 AI 智能体按设计执行。作为智能体应用的构建者，我们可以使用各种方法和工具来最大限度地提高安全性：

### 构建系统消息框架

如果你曾使用大型语言模型 (LLM) 构建过 AI 应用，就会了解设计稳健的系统提示或系统消息的重要性。这些提示设定了元规则、指令和准则，用于指导 LLM 如何与用户和数据交互。

对于 AI 智能体而言，系统提示更加重要，因为 AI 智能体需要非常具体的指令来完成我们为其设计的任务。

为了创建可扩展的系统提示，我们可以使用系统消息框架，在应用中构建一个或多个智能体：

![构建系统消息框架](../../../translated_images/zh-CN/system-message-framework.3a97368c92d11d68.webp)

#### 步骤 1：创建元系统消息 

元提示将由 LLM 用于生成我们所创建智能体的系统提示。我们将其设计为模板，以便在需要时能够高效地创建多个智能体。

以下是我们会提供给 LLM 的元系统消息示例：

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 步骤 2：创建基本提示

下一步是创建一个用于描述 AI 智能体的基本提示。你应包括智能体的角色、智能体将要完成的任务，以及智能体的其他职责。

示例：

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 步骤 3：向 LLM 提供基本系统消息

现在，我们可以将元系统消息作为系统消息，并提供基本系统消息，以此优化该系统消息。

这样就能生成一条设计得更完善、能够引导 AI 智能体的系统消息：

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

#### 步骤 4：迭代并改进

这种系统消息框架的价值在于，它能够让你更轻松地为多个智能体创建系统消息，并随着时间推移不断改进系统消息。很少有系统消息能在第一次尝试时就适用于你的完整用例。通过更改基本系统消息并将其交由系统处理，你可以进行小幅调整和改进，从而比较和评估结果。

## 了解威胁

要构建可信赖的 AI 智能体，了解并缓解 AI 智能体面临的风险和威胁至关重要。我们来看看 AI 智能体面临的几种不同威胁，以及如何更好地规划和准备应对这些威胁。

![了解威胁](../../../translated_images/zh-CN/understanding-threats.89edeada8a97fc0f.webp)

### 任务和指令

<strong>描述：</strong>攻击者试图通过提示或操纵输入来更改 AI 智能体的指令或目标。

<strong>缓解措施</strong>：执行验证检查和输入筛选，在 AI 智能体处理潜在危险提示之前将其检测出来。由于这些攻击通常需要与智能体频繁交互，因此限制对话中的轮次数也是防止此类攻击的一种方法。

### 访问关键系统

<strong>描述</strong>：如果 AI 智能体能够访问存储敏感数据的系统和服务，攻击者就可能破坏智能体与这些服务之间的通信。这类攻击可以是直接攻击，也可以是通过智能体尝试获取这些系统信息的间接攻击。

<strong>缓解措施</strong>：AI 智能体应仅在确有需要时才能访问系统，以防止此类攻击。智能体与系统之间的通信也应保持安全。实施身份验证和访问控制是保护此类信息的另一种方法。

### 资源和服务过载

**描述：**AI 智能体可以访问不同的工具和服务来完成任务。攻击者可以利用这一能力，通过 AI 智能体向这些服务发送大量请求来攻击它们，这可能导致系统故障或高额费用。

<strong>缓解措施：</strong>实施策略，限制 AI 智能体向服务发出的请求数量。限制对话轮数以及向 AI 智能体发送的请求数量，也是防止此类攻击的另一种方法。

### 知识库投毒

<strong>描述：</strong>此类攻击并非直接针对 AI 智能体，而是针对 AI 智能体将使用的知识库和其他服务。这可能包括破坏 AI 智能体用于完成任务的数据或信息，从而导致向用户提供有偏见或非预期的回复。

<strong>缓解措施：</strong>定期验证 AI 智能体将在工作流中使用的数据。确保对这些数据的访问安全，并且只有可信人员才能更改数据，以避免此类攻击。

### 级联错误

**描述：**AI 智能体会访问各种工具和服务来完成任务。攻击者造成的错误可能导致 AI 智能体连接的其他系统发生故障，使攻击的影响范围扩大，也更难排查。

<strong>缓解措施</strong>：避免此类问题的一种方法是让 AI 智能体在受限环境中运行，例如在 Docker 容器中执行任务，以防止直接攻击系统。当某些系统返回错误时，创建回退机制和重试逻辑，也是防止更大范围系统故障的另一种方法。

## 人机协作

构建可信赖的 AI 智能体系统的另一种有效方法是采用人机协作。这种方式会创建一个流程，让用户能够在智能体运行期间提供反馈。用户实际上会作为多智能体系统中的智能体，通过批准或终止正在运行的流程来参与其中。

![人在回路中](../../../translated_images/zh-CN/human-in-the-loop.5f0068a678f62f4f.webp)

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

## 结论

构建可信赖的 AI 智能体需要谨慎的设计、稳健的安全措施和持续迭代。通过实施结构化的元提示系统、了解潜在威胁并应用缓解策略，开发人员可以创建既安全又有效的 AI 智能体。此外，采用人在回路中的方法可确保 AI 智能体始终符合用户需求，同时最大限度地降低风险。随着 AI 不断发展，积极主动地关注安全、隐私和伦理问题，对于在 AI 驱动的系统中建立信任和可靠性至关重要。

## 代码示例

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb)：元提示系统消息框架的分步演示。
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb)：可信赖智能体的操作前审批关卡、风险分级和审计日志记录。

### 想进一步了解如何构建可信赖的 AI 智能体？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流、参加答疑时间，并解答你有关 AI 智能体的问题。

## 其他资源

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry 负责任 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry 中的评估和可观测性</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">安全系统消息</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">风险评估模板</a>

## 上一课

[Agentic RAG](../05-agentic-rag/README.md)

## 下一课

[规划设计模式](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->