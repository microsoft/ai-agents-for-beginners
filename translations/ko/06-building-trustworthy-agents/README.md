[![신뢰할 수 있는 AI 에이전트](../../../translated_images/ko/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(이 강의의 동영상을 보려면 위 이미지를 클릭하세요)_

# 신뢰할 수 있는 AI 에이전트 구축

## 소개

이 강의에서는 다음 내용을 다룹니다.

- 안전하고 효과적인 AI 에이전트를 구축하고 배포하는 방법
- AI 에이전트 개발 시 중요한 보안 고려 사항.
- AI 에이전트 개발 시 데이터와 사용자의 개인정보를 보호하는 방법.

## 학습 목표

이 강의를 마치면 다음 방법을 알게 됩니다.

- AI 에이전트를 만들 때 위험을 식별하고 완화합니다.
- 데이터와 액세스가 적절히 관리되도록 보안 조치를 구현합니다.
- 데이터 개인정보를 보호하고 양질의 사용자 경험을 제공하는 AI 에이전트를 만듭니다.

## 안전성

먼저 안전한 에이전트 애플리케이션을 구축하는 방법을 살펴보겠습니다. 안전성이란 AI 에이전트가 설계된 대로 작동하는 것을 의미합니다. 에이전트 애플리케이션을 구축하는 개발자로서 안전성을 극대화하는 방법과 도구를 사용할 수 있습니다.

### 시스템 메시지 프레임워크 구축

대규모 언어 모델(LLM)을 사용해 AI 애플리케이션을 구축해 본 적이 있다면, 견고한 시스템 프롬프트 또는 시스템 메시지를 설계하는 것이 얼마나 중요한지 잘 알고 있을 것입니다. 이러한 프롬프트는 LLM이 사용자 및 데이터와 상호 작용하는 방식에 관한 메타 규칙, 지침, 가이드라인을 설정합니다.

AI 에이전트의 경우 시스템 프롬프트가 훨씬 더 중요합니다. AI 에이전트가 우리가 설계한 작업을 완료하려면 매우 구체적인 지침이 필요하기 때문입니다.

확장 가능한 시스템 프롬프트를 만들기 위해 애플리케이션에서 하나 이상의 에이전트를 구축하는 시스템 메시지 프레임워크를 사용할 수 있습니다.

![시스템 메시지 프레임워크 구축](../../../translated_images/ko/system-message-framework.3a97368c92d11d68.webp)

#### 1단계: 메타 시스템 메시지 만들기 

메타 프롬프트는 LLM이 우리가 만드는 에이전트의 시스템 프롬프트를 생성하는 데 사용됩니다. 필요에 따라 여러 에이전트를 효율적으로 만들 수 있도록 템플릿으로 설계합니다.

다음은 LLM에 제공할 메타 시스템 메시지의 예입니다.

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2단계: 기본 프롬프트 만들기

다음 단계는 AI 에이전트를 설명하는 기본 프롬프트를 만드는 것입니다. 에이전트의 역할, 에이전트가 완료할 작업, 에이전트의 기타 책임을 포함해야 합니다.

예를 들면 다음과 같습니다.

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3단계: LLM에 기본 시스템 메시지 제공하기

이제 메타 시스템 메시지를 시스템 메시지로 제공하고 기본 시스템 메시지를 함께 제공하여 이 시스템 메시지를 최적화할 수 있습니다.

이렇게 하면 AI 에이전트를 안내하는 데 더 적합하게 설계된 시스템 메시지가 생성됩니다.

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

#### 4단계: 반복하고 개선하기

이 시스템 메시지 프레임워크의 장점은 여러 에이전트의 시스템 메시지를 더 쉽게 확장해 만들 수 있을 뿐 아니라, 시간이 지남에 따라 시스템 메시지를 개선할 수 있다는 것입니다. 전체 사용 사례에 처음부터 완벽하게 맞는 시스템 메시지를 얻는 경우는 드뭅니다. 기본 시스템 메시지를 조금씩 수정하고 시스템을 통해 실행해 결과를 비교하고 평가하면 개선할 수 있습니다.

## 위협 이해하기

신뢰할 수 있는 AI 에이전트를 구축하려면 AI 에이전트에 대한 위험과 위협을 이해하고 완화하는 것이 중요합니다. 여기서는 AI 에이전트가 직면할 수 있는 여러 위협 중 일부와 이에 더 효과적으로 대비하고 계획할 방법을 살펴보겠습니다.

![위협 이해하기](../../../translated_images/ko/understanding-threats.89edeada8a97fc0f.webp)

### 작업 및 지침

**설명:** 공격자는 프롬프트를 입력하거나 입력을 조작하여 AI 에이전트의 지침 또는 목표를 변경하려고 합니다.

<strong>완화</strong>: AI 에이전트가 처리하기 전에 잠재적으로 위험한 프롬프트를 감지하도록 유효성 검사와 입력 필터를 실행합니다. 이러한 공격은 일반적으로 에이전트와 자주 상호 작용해야 하므로, 대화의 턴 수를 제한하는 것도 이러한 유형의 공격을 방지하는 방법입니다.

### 중요 시스템에 대한 액세스

<strong>설명</strong>: AI 에이전트가 민감한 데이터를 저장하는 시스템과 서비스에 액세스할 수 있다면 공격자는 에이전트와 이러한 서비스 간의 통신을 침해할 수 있습니다. 직접 공격일 수도 있고, 에이전트를 통해 이러한 시스템에 관한 정보를 얻으려는 간접적인 시도일 수도 있습니다.

<strong>완화</strong>: 이러한 유형의 공격을 방지하려면 AI 에이전트에 필요한 시스템만 액세스하도록 해야 합니다. 에이전트와 시스템 간의 통신도 안전하게 보호해야 합니다. 인증과 액세스 제어를 구현하는 것도 이 정보를 보호하는 방법입니다.

### 리소스 및 서비스 과부하

**설명:** AI 에이전트는 작업을 완료하기 위해 다양한 도구와 서비스에 액세스할 수 있습니다. 공격자는 AI 에이전트를 통해 대량의 요청을 보내 이 기능을 악용해 이러한 서비스를 공격할 수 있으며, 이로 인해 시스템 오류가 발생하거나 비용이 증가할 수 있습니다.

**완화:** AI 에이전트가 서비스에 보낼 수 있는 요청 수를 제한하는 정책을 구현합니다. AI 에이전트의 대화 턴 수와 요청 수를 제한하는 것도 이러한 유형의 공격을 방지하는 방법입니다.

### 지식 베이스 오염

**설명:** 이러한 유형의 공격은 AI 에이전트를 직접 공격하는 것이 아니라, AI 에이전트가 사용할 지식 베이스와 기타 서비스를 대상으로 합니다. 여기에는 AI 에이전트가 작업을 완료하는 데 사용할 데이터나 정보를 훼손하는 행위가 포함될 수 있으며, 그 결과 사용자에게 편향되거나 의도하지 않은 응답이 제공될 수 있습니다.

**완화:** AI 에이전트가 워크플로에서 사용할 데이터를 정기적으로 검증합니다. 이러한 유형의 공격을 방지하려면 데이터에 대한 액세스를 안전하게 보호하고 신뢰할 수 있는 사용자만 데이터를 변경하도록 해야 합니다.

### 연쇄 오류

**설명:** AI 에이전트는 작업을 완료하기 위해 다양한 도구와 서비스에 액세스합니다. 공격자가 일으킨 오류로 인해 AI 에이전트가 연결된 다른 시스템에 장애가 발생할 수 있으며, 이로 인해 공격의 범위가 확대되고 문제 해결이 더 어려워질 수 있습니다.

<strong>완화</strong>: 이를 방지하는 한 가지 방법은 AI 에이전트를 Docker 컨테이너에서 작업을 수행하는 것처럼 제한된 환경에서 작동하도록 하여 직접적인 시스템 공격을 차단하는 것입니다. 특정 시스템이 오류를 반환할 때 대체 메커니즘과 재시도 로직을 만드는 것도 더 큰 시스템 장애를 방지하는 방법입니다.

## 사람 개입 방식

신뢰할 수 있는 AI 에이전트 시스템을 구축하는 또 다른 효과적인 방법은 사람 개입 방식을 사용하는 것입니다. 이를 통해 실행 중에 사용자가 에이전트에 피드백을 제공할 수 있는 흐름을 만들 수 있습니다. 사용자는 다중 에이전트 시스템에서 에이전트 역할을 하며, 실행 중인 프로세스를 승인하거나 종료할 수 있습니다.

![사람 개입 방식](../../../translated_images/ko/human-in-the-loop.5f0068a678f62f4f.webp)

다음은 Microsoft Agent Framework를 사용하여 이 개념을 구현하는 방법을 보여주는 코드 조각입니다.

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

## 결론

신뢰할 수 있는 AI 에이전트를 구축하려면 신중한 설계, 견고한 보안 조치, 지속적인 반복 개선이 필요합니다. 구조화된 메타 프롬프팅 시스템을 구현하고, 잠재적 위협을 이해하며, 완화 전략을 적용하면 개발자는 안전하고 효과적인 AI 에이전트를 만들 수 있습니다. 또한 사람 개입 방식을 도입하면 위험을 최소화하면서 AI 에이전트가 사용자의 요구에 계속 부합하도록 할 수 있습니다. AI가 계속 발전함에 따라 보안, 개인정보 보호, 윤리적 고려 사항에 선제적으로 대응하는 것이 AI 기반 시스템의 신뢰와 안정성을 높이는 핵심이 될 것입니다.

## 코드 샘플

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): 메타 프롬프트 시스템 메시지 프레임워크를 단계별로 시연합니다.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): 신뢰할 수 있는 에이전트를 위한 작업 전 승인 게이트, 위험 등급 분류, 감사 로깅입니다.

### 신뢰할 수 있는 AI 에이전트 구축에 대해 더 궁금한 점이 있나요?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)에 참여하여 다른 학습자와 만나고, 오피스 아워에 참석하고, AI 에이전트에 관한 질문에 답변을 받아 보세요.

## 추가 리소스

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry의 책임 있는 AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry의 평가 및 관찰 가능성</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">안전성 시스템 메시지</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">위험 평가 템플릿</a>

## 이전 강의

[에이전트형 RAG](../05-agentic-rag/README.md)

## 다음 강의

[계획 설계 패턴](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->