[![Надійні AI-агенти](../../../translated_images/uk/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Натисніть зображення вище, щоб переглянути відео цього уроку)_

# Побудова надійних AI-агентів

## Вступ

У цьому уроці розглянемо:

- Як створювати та розгортати безпечних і ефективних AI-агентів
- Важливі міркування щодо безпеки під час розробки AI-агентів.
- Як забезпечувати конфіденційність даних і користувачів під час розробки AI-агентів.

## Навчальні цілі

Після завершення цього уроку ви знатимете, як:

- Виявляти ризики під час створення AI-агентів і зменшувати їх.
- Впроваджувати заходи безпеки, щоб належно керувати даними та доступом.
- Створювати AI-агентів, які забезпечують конфіденційність даних і якісний користувацький досвід.

## Безпека

Спочатку розгляньмо створення безпечних агентних застосунків. Безпека означає, що AI-агент працює відповідно до задуму. Розробники агентних застосунків мають методи й інструменти для максимального підвищення безпеки:

### Створення системи системних повідомлень

Якщо ви коли-небудь створювали застосунок зі штучним інтелектом із використанням великих мовних моделей (LLMs), вам відома важливість розробки надійного системного промпту або системного повідомлення. Такі промпти визначають метаправила, інструкції та настанови щодо взаємодії LLM із користувачем і даними.

Для AI-агентів системний промпт ще важливіший, адже їм потрібні дуже конкретні інструкції для виконання розроблених нами завдань.

Щоб створювати масштабовані системні промпти, можна використовувати систему системних повідомлень для побудови одного чи кількох агентів у нашому застосунку:

![Створення системи системних повідомлень](../../../translated_images/uk/system-message-framework.3a97368c92d11d68.webp)

#### Крок 1. Створіть метасистемне повідомлення 

Метапромпт використовуватиметься LLM для створення системних промптів для агентів, яких ми створюємо. Ми розробляємо його як шаблон, щоб за потреби ефективно створювати кількох агентів.

Ось приклад метасистемного повідомлення, яке ми надали б LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Крок 2. Створіть базовий промпт

Наступний крок — створити базовий промпт з описом AI-агента. Укажіть роль агента, завдання, які він виконуватиме, та будь-які інші його обов’язки.

Ось приклад:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Крок 3. Надайте LLM базове системне повідомлення

Тепер ми можемо оптимізувати це системне повідомлення, надавши метасистемне повідомлення як системне повідомлення та наше базове системне повідомлення.

Так ми отримаємо системне повідомлення, краще пристосоване для спрямування роботи наших AI-агентів:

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

#### Крок 4. Повторюйте й удосконалюйте

Перевага цієї системи системних повідомлень полягає в тому, що вона спрощує масштабування створення системних повідомлень для кількох агентів, а також дає змогу з часом покращувати їх. Рідко коли системне повідомлення одразу відповідає всім потребам вашого випадку використання. Можливість вносити невеликі зміни й удосконалення до базового системного повідомлення, а потім запускати його через систему, дасть змогу порівнювати й оцінювати результати.

## Розуміння загроз

Щоб створювати надійних AI-агентів, важливо розуміти ризики й загрози для них та зменшувати їх. Розгляньмо лише деякі з різноманітних загроз для AI-агентів і способи краще спланувати підготовку до них.

![Розуміння загроз](../../../translated_images/uk/understanding-threats.89edeada8a97fc0f.webp)

### Завдання та інструкції

**Опис:** Зловмисники намагаються змінити інструкції або цілі AI-агента за допомогою промптів чи маніпулювання вхідними даними.

**Заходи протидії**: Виконуйте перевірки та застосовуйте фільтри вхідних даних, щоб виявляти потенційно небезпечні промпти до їх обробки AI-агентом. Оскільки для таких атак зазвичай потрібна часта взаємодія з агентом, обмеження кількості ходів у розмові — ще один спосіб запобігти цим типам атак.

### Доступ до критично важливих систем

**Опис**: Якщо AI-агент має доступ до систем і служб, у яких зберігаються конфіденційні дані, зловмисники можуть скомпрометувати зв’язок між агентом і цими службами. Це можуть бути прямі атаки або непрямі спроби отримати через агента інформацію про ці системи.

**Заходи протидії**: Щоб запобігти таким типам атак, AI-агенти мають отримувати доступ до систем лише за потреби. Зв’язок між агентом і системою також має бути захищеним. Ще один спосіб захистити цю інформацію — впровадити автентифікацію та контроль доступу.

### Перевантаження ресурсів і служб

**Опис:** AI-агенти можуть використовувати різні інструменти й служби для виконання завдань. Зловмисники можуть скористатися цією можливістю, щоб атакувати ці служби, надсилаючи через AI-агента велику кількість запитів, що може призвести до збоїв системи або значних витрат.

**Заходи протидії:** Упроваджуйте політики, що обмежують кількість запитів, які AI-агент може надсилати до служби. Обмеження кількості ходів розмови та запитів до AI-агента — ще один спосіб запобігти таким типам атак.

### Отруєння бази знань

**Опис:** Цей тип атаки спрямований не безпосередньо на AI-агента, а на базу знань та інші служби, якими він користуватиметься. Зловмисники можуть пошкодити дані або інформацію, яку AI-агент використовуватиме для виконання завдання, що призведе до упереджених або небажаних відповідей користувачеві.

**Заходи протидії:** Регулярно перевіряйте дані, які AI-агент використовуватиме у своїх робочих процесах. Переконайтеся, що доступ до цих даних захищений і змінювати їх можуть лише довірені особи, щоб уникнути такого типу атак.

### Каскадні помилки

**Опис:** AI-агенти використовують різноманітні інструменти й служби для виконання завдань. Помилки, спричинені зловмисниками, можуть призвести до збоїв в інших системах, з якими з’єднаний AI-агент, унаслідок чого атака пошириться ширше, а усунути її буде складніше.

**Заходи протидії**: Один зі способів уникнути цього — запускати AI-агента в обмеженому середовищі, наприклад виконувати завдання в контейнері Docker, щоб запобігти прямим атакам на систему. Створення резервних механізмів і логіки повторних спроб на випадок помилок у відповідях певних систем — ще один спосіб запобігти масштабнішим збоям системи.

## Людина в контурі

Ще один ефективний спосіб створити надійні системи AI-агентів — залучити людину в контур. Це дає змогу користувачам залишати відгуки агентам під час виконання. Фактично користувачі виступають агентами в мультиагентній системі, надаючи дозвіл на виконання процесу або припиняючи його.

![Людина в контурі](../../../translated_images/uk/human-in-the-loop.5f0068a678f62f4f.webp)

Ось фрагмент коду, який показує реалізацію цієї концепції за допомогою Microsoft Agent Framework:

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

## Висновок

Створення надійних AI-агентів потребує ретельного проєктування, надійних заходів безпеки та постійного вдосконалення. Застосовуючи структуровані системи метапромптингу, розуміючи потенційні загрози та впроваджуючи стратегії їх зменшення, розробники можуть створювати безпечних і ефективних AI-агентів. Крім того, залучення людини в контур допомагає узгоджувати роботу AI-агентів із потребами користувачів і водночас мінімізувати ризики. У міру розвитку AI проактивний підхід до безпеки, конфіденційності та етичних питань буде ключовим для зміцнення довіри й надійності систем на основі AI.

## Приклади коду

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): покрокова демонстрація системи метапромптингу та системних повідомлень.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): шлюзи схвалення перед діями, рівні ризику та журнал аудиту для надійних агентів.

### Маєте ще запитання про створення надійних AI-агентів?

Приєднуйтеся до [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) і спілкуйтеся з іншими учнями, відвідуйте години консультацій та отримуйте відповіді на запитання про AI-агентів.

## Додаткові ресурси

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Відповідальний AI для Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Оцінювання та спостережуваність у Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Системні повідомлення з безпеки</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Шаблон оцінювання ризиків</a>

## Попередній урок

[Агентний RAG](../05-agentic-rag/README.md)

## Наступний урок

[Шаблон проєктування планування](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->