[![Надежные ИИ-агенты](../../../translated_images/ru/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Нажмите на изображение выше, чтобы посмотреть видео этого урока)_

# Создание надежных ИИ-агентов

## Введение

В этом уроке рассматриваются:

- Как создавать и развертывать безопасных и эффективных ИИ-агентов
- Важные аспекты безопасности при разработке ИИ-агентов.
- Как обеспечивать конфиденциальность данных и пользователей при разработке ИИ-агентов.

## Цели обучения

После завершения этого урока вы будете знать, как:

- Выявлять риски при создании ИИ-агентов и снижать их.
- Внедрять меры безопасности, чтобы обеспечить надлежащее управление данными и доступом.
- Создавать ИИ-агентов, которые обеспечивают конфиденциальность данных и высокое качество взаимодействия с пользователями.

## Безопасность

Сначала рассмотрим создание безопасных агентных приложений. Безопасность означает, что ИИ-агент работает согласно проекту. Создатели агентных приложений могут использовать методы и инструменты, чтобы повысить безопасность:

### Создание структуры системного сообщения

Если вы когда-либо создавали приложение ИИ с использованием больших языковых моделей (LLM), вы знаете, насколько важно разработать надежный системный запрос или системное сообщение. Эти запросы задают метаправила, инструкции и рекомендации, определяющие, как LLM будет взаимодействовать с пользователем и данными.

Для ИИ-агентов системный запрос еще важнее, поскольку им нужны очень конкретные инструкции для выполнения поставленных задач.

Чтобы создавать масштабируемые системные запросы, мы можем использовать структуру системного сообщения для создания одного или нескольких агентов в нашем приложении:

![Создание структуры системного сообщения](../../../translated_images/ru/system-message-framework.3a97368c92d11d68.webp)

#### Шаг 1. Создайте метасистемное сообщение 

Метазапрос будет использоваться LLM для создания системных запросов для создаваемых нами агентов. Мы оформляем его как шаблон, чтобы при необходимости эффективно создавать несколько агентов.

Вот пример метасистемного сообщения, которое мы могли бы передать LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Шаг 2. Создайте базовый запрос

Следующий шаг — создать базовый запрос с описанием ИИ-агента. В нем следует указать роль агента, задачи, которые он будет выполнять, и любые другие его обязанности.

Вот пример:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Шаг 3. Передайте LLM базовое системное сообщение

Теперь мы можем оптимизировать это системное сообщение, указав метасистемное сообщение в качестве системного сообщения, а также наше базовое системное сообщение.

В результате получится системное сообщение, которое лучше подходит для управления нашими ИИ-агентами:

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

#### Шаг 4. Повторяйте и совершенствуйте

Эта структура системных сообщений упрощает масштабное создание сообщений для нескольких агентов и позволяет со временем улучшать их. Редко удается с первой попытки создать системное сообщение, подходящее для всех сценариев использования. Возможность вносить небольшие изменения и улучшения в базовое системное сообщение, а затем запускать систему, позволяет сравнивать и оценивать результаты.

## Понимание угроз

Для создания надежных ИИ-агентов важно понимать риски и угрозы, связанные с ними, и снижать их. Рассмотрим лишь некоторые угрозы для ИИ-агентов и способы лучше подготовиться к ним.

![Понимание угроз](../../../translated_images/ru/understanding-threats.89edeada8a97fc0f.webp)

### Задачи и инструкции

**Описание:** Злоумышленники пытаются изменить инструкции или цели ИИ-агента с помощью запросов или манипулируя входными данными.

**Снижение риска**: Используйте проверки и фильтрацию входных данных, чтобы выявлять потенциально опасные запросы до их обработки ИИ-агентом. Поскольку для таких атак обычно требуется часто взаимодействовать с агентом, ограничение количества ходов в диалоге — еще один способ предотвратить их.

### Доступ к критически важным системам

**Описание**: Если ИИ-агент имеет доступ к системам и службам, в которых хранятся конфиденциальные данные, злоумышленники могут скомпрометировать связь между агентом и этими службами. Это могут быть как прямые атаки, так и косвенные попытки получить от агента сведения об этих системах.

**Снижение риска**: Чтобы предотвратить такие атаки, ИИ-агенты должны получать доступ к системам только при необходимости. Связь между агентом и системой также должна быть защищена. Для защиты этих данных следует также внедрить аутентификацию и контроль доступа.

### Перегрузка ресурсов и служб

**Описание:** ИИ-агенты могут использовать различные инструменты и службы для выполнения задач. Злоумышленники могут воспользоваться этой возможностью, отправляя через ИИ-агента большое количество запросов к этим службам. Это может привести к сбоям системы или высоким расходам.

**Снижение риска:** Внедрите политики, ограничивающие количество запросов, которые ИИ-агент может отправлять службе. Ограничение количества ходов диалога и запросов к ИИ-агенту — еще один способ предотвратить такие атаки.

### Отравление базы знаний

**Описание:** Такая атака направлена не непосредственно на ИИ-агента, а на базу знаний и другие службы, которыми он будет пользоваться. Она может включать искажение данных или информации, используемых ИИ-агентом для выполнения задачи, что приводит к предвзятым или непредусмотренным ответам пользователю.

**Снижение риска:** Регулярно проверяйте данные, которые ИИ-агент использует в рабочих процессах. Обеспечьте защиту доступа к этим данным и возможность изменять их только доверенным лицам, чтобы предотвратить подобные атаки.

### Цепные сбои

**Описание:** ИИ-агенты используют различные инструменты и службы для выполнения задач. Ошибки, вызванные злоумышленниками, могут привести к сбоям в других системах, с которыми связан ИИ-агент, из-за чего атака распространится шире и ее будет сложнее устранить.

**Снижение риска**: Один из способов избежать этого — запускать ИИ-агента в изолированной среде, например выполнять задачи в контейнере Docker, чтобы предотвратить прямые атаки на систему. Еще один способ предотвратить масштабные сбои системы — создать механизмы отката и логику повторных попыток на случай ошибок в ответах отдельных систем.

## Человек в контуре

Еще один эффективный способ создавать надежные системы ИИ-агентов — использовать подход «человек в контуре». Он позволяет пользователям оставлять отзывы агентам во время выполнения. По сути, пользователи выступают в роли агентов в мультиагентной системе, подтверждая выполнение процесса или прерывая его.

![Человек в контуре](../../../translated_images/ru/human-in-the-loop.5f0068a678f62f4f.webp)

Вот пример кода, демонстрирующий реализацию этой концепции с помощью Microsoft Agent Framework:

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

## Заключение

Создание надежных ИИ-агентов требует тщательного проектирования, надежных мер безопасности и постоянного совершенствования. Используя структурированные системы метаподсказок, изучая потенциальные угрозы и применяя стратегии снижения рисков, разработчики могут создавать безопасных и эффективных ИИ-агентов. Кроме того, подход с участием человека в контуре помогает ИИ-агентам учитывать потребности пользователей и одновременно снижать риски. По мере развития ИИ для укрепления доверия и надежности систем на его основе будет важно уделять пристальное внимание безопасности, конфиденциальности и этическим аспектам.

## Примеры кода

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): пошаговая демонстрация структуры метазапроса и системного сообщения.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): контрольные точки утверждения перед выполнением действий, категоризация по уровню риска и ведение журнала аудита для надежных агентов.

### Остались вопросы о создании надежных ИИ-агентов?

Присоединяйтесь к [Discord-сообществу Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.

## Дополнительные ресурсы

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ответственный ИИ для Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Оценка и наблюдаемость в Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Системные сообщения для обеспечения безопасности</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Шаблон оценки рисков</a>

## Предыдущий урок

[Агентный RAG](../05-agentic-rag/README.md)

## Следующий урок

[Шаблон проектирования планирования](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->