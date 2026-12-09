[![Надёжные агенты ИИ](../../../translated_images/ru/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Нажмите на изображение выше, чтобы посмотреть видео к этому уроку)_

# Создание надёжных агентов ИИ

## Введение

В этом уроке рассматриваются следующие темы:

- Как создавать и развёртывать безопасных и эффективных агентов ИИ
- Важные аспекты безопасности при разработке агентов ИИ.
- Как обеспечивать конфиденциальность данных и пользователей при разработке агентов ИИ.

## Цели обучения

По завершении этого урока вы узнаете, как:

- Выявлять риски при создании агентов ИИ и снижать их.
- Внедрять меры безопасности, гарантирующие надлежащее управление данными и доступом.
- Создавать агентов ИИ, обеспечивающих конфиденциальность данных и высокое качество взаимодействия с пользователем.

## Безопасность

Сначала рассмотрим создание безопасных агентных приложений. Безопасность означает, что агент ИИ работает в соответствии с заданным проектом. Разработчикам агентных приложений доступны методы и инструменты для повышения безопасности:

### Создание системы шаблонов системных сообщений

Если вы когда-либо создавали приложение ИИ с использованием больших языковых моделей (LLM), то знаете, насколько важно разрабатывать надёжный системный запрос или системное сообщение. Эти запросы задают метаправила, инструкции и рекомендации, определяющие взаимодействие LLM с пользователем и данными.

Для агентов ИИ системный запрос ещё важнее, поскольку агентам ИИ потребуются точные инструкции для выполнения поставленных перед ними задач.

Чтобы создавать масштабируемые системные запросы, можно использовать систему шаблонов системных сообщений для создания одного или нескольких агентов в приложении:

![Создание системы шаблонов системных сообщений](../../../translated_images/ru/system-message-framework.3a97368c92d11d68.webp)

#### Шаг 1: Создайте метасистемное сообщение 

Метазапрос будет использоваться LLM для генерации системных запросов создаваемых нами агентов. Мы разрабатываем его как шаблон, чтобы при необходимости можно было эффективно создавать несколько агентов.

Вот пример метасистемного сообщения, которое мы могли бы передать LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Шаг 2: Создайте базовый запрос

Следующий шаг — создать базовый запрос с описанием агента ИИ. В него следует включить роль агента, задачи, которые он будет выполнять, и любые другие его обязанности.

Вот пример:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Шаг 3: Передайте LLM базовое системное сообщение

Теперь мы можем оптимизировать это системное сообщение, передав метасистемное сообщение в качестве системного сообщения и наше базовое системное сообщение.

В результате получится системное сообщение, которое лучше подходит для управления нашими агентами ИИ:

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

#### Шаг 4: Повторяйте и улучшайте

Это система шаблонов системных сообщений позволяет проще масштабировать создание системных сообщений для нескольких агентов, а также улучшать их со временем. Редко удаётся с первого раза создать системное сообщение, которое подходит для всех аспектов вашего сценария использования. Возможность вносить небольшие изменения и улучшения в базовое системное сообщение и запускать его через систему позволит сравнивать результаты и оценивать их.

## Понимание угроз

Чтобы создавать надёжных агентов ИИ, важно понимать риски и угрозы для них и снижать их. Рассмотрим лишь некоторые угрозы для агентов ИИ и способы лучше спланировать подготовку к ним.

![Понимание угроз](../../../translated_images/ru/understanding-threats.89edeada8a97fc0f.webp)

### Задачи и инструкции

**Описание:** Злоумышленники пытаются изменить инструкции или цели агента ИИ с помощью запросов или манипулирования входными данными.

**Снижение риска**: Выполняйте проверки и фильтруйте входные данные, чтобы обнаруживать потенциально опасные запросы до их обработки агентом ИИ. Поскольку для таких атак обычно требуется частое взаимодействие с агентом, ограничение количества ходов в разговоре — ещё один способ предотвратить подобные атаки.

### Доступ к критически важным системам

**Описание**: Если агент ИИ имеет доступ к системам и службам, в которых хранятся конфиденциальные данные, злоумышленники могут скомпрометировать взаимодействие между агентом и этими службами. Это могут быть как прямые атаки, так и косвенные попытки получить через агента сведения об этих системах.

**Снижение риска**: Чтобы предотвратить подобные атаки, агенты ИИ должны иметь доступ к системам только при необходимости. Также следует обеспечить безопасность взаимодействия между агентом и системой. Ещё один способ защитить эту информацию — внедрить аутентификацию и контроль доступа.

### Перегрузка ресурсов и служб

**Описание:** Агенты ИИ могут использовать различные инструменты и службы для выполнения задач. Злоумышленники могут воспользоваться этой возможностью, чтобы атаковать такие службы, отправляя через агента ИИ большое количество запросов, что может привести к сбоям системы или высоким расходам.

**Снижение риска:** Внедрите политики, ограничивающие количество запросов, которые агент ИИ может отправлять службе. Ограничение количества ходов в разговоре и запросов к агенту ИИ — ещё один способ предотвратить подобные атаки.

### Отравление базы знаний

**Описание:** Этот тип атаки направлен не непосредственно на агента ИИ, а на базу знаний и другие службы, которыми будет пользоваться агент. Атака может включать искажение данных или информации, используемых агентом ИИ для выполнения задачи, что приведёт к предвзятым или непредусмотренным ответам пользователю.

**Снижение риска:** Регулярно проверяйте данные, которые агент ИИ будет использовать в своих рабочих процессах. Убедитесь, что доступ к этим данным защищён и изменять их могут только доверенные лица, чтобы избежать подобных атак.

### Каскадные ошибки

**Описание:** Агенты ИИ используют различные инструменты и службы для выполнения задач. Ошибки, вызванные злоумышленниками, могут привести к сбоям в других системах, с которыми связан агент ИИ, из-за чего атака может стать масштабнее, а её устранение — сложнее.

**Снижение риска**: Один из способов избежать этого — запускать агента ИИ в ограниченной среде, например выполнять задачи в контейнере Docker, чтобы предотвратить прямые атаки на систему. Создание резервных механизмов и логики повторных попыток на случай ошибок в ответах некоторых систем — ещё один способ предотвратить масштабные сбои.

## Человек в контуре

Ещё один эффективный способ создавать надёжные системы на основе агентов ИИ — использовать подход с участием человека в контуре. Он позволяет пользователям отправлять агентам отзывы во время выполнения. Пользователи фактически выступают в роли агентов в мультиагентной системе, подтверждая выполнение процесса или останавливая его.

![Человек в контуре](../../../translated_images/ru/human-in-the-loop.5f0068a678f62f4f.webp)

Вот фрагмент кода, демонстрирующий реализацию этой концепции с помощью Microsoft Agent Framework:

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

Для создания надёжных агентов ИИ необходимы тщательное проектирование, надёжные меры безопасности и постоянное совершенствование. Используя структурированные системы метазапросов, учитывая потенциальные угрозы и применяя стратегии снижения рисков, разработчики могут создавать безопасных и эффективных агентов ИИ. Кроме того, подход с участием человека в контуре позволяет следить за тем, чтобы агенты ИИ соответствовали потребностям пользователей, и одновременно снижать риски. По мере развития ИИ активное внимание к безопасности, конфиденциальности и этическим аспектам будет иметь ключевое значение для укрепления доверия к системам на основе ИИ и повышения их надёжности.

## Примеры кода

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Пошаговая демонстрация системы шаблонов метазапросов и системных сообщений.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Этапы предварительного одобрения действий, классификация уровней риска и ведение журнала аудита для надёжных агентов.

### Остались вопросы о создании надёжных агентов ИИ?

Присоединяйтесь к [Discord-серверу Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об агентах ИИ.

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