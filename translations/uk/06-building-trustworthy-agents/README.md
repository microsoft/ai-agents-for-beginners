[![Надійні агенти ШІ](../../../translated_images/uk/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Натисніть зображення вище, щоб переглянути відео цього уроку)_

# Створення надійних агентів ШІ

## Вступ

У цьому уроці розглядаються:

- Як створювати й розгортати безпечних та ефективних агентів ШІ
- Важливі аспекти безпеки під час розробки агентів ШІ.
- Як забезпечувати конфіденційність даних і користувачів під час розробки агентів ШІ.

## Цілі навчання

Після завершення цього уроку ви знатимете, як:

- Виявляти ризики під час створення агентів ШІ та зменшувати їх.
- Упроваджувати заходи безпеки, щоб належним чином керувати даними та доступом.
- Створювати агентів ШІ, які забезпечують конфіденційність даних і якісний досвід користувачів.

## Безпека

Спершу розгляньмо створення безпечних агентних застосунків. Безпека означає, що агент ШІ працює відповідно до задуму. Як розробники агентних застосунків, ми маємо методи й інструменти для максимального підвищення безпеки:

### Створення системи повідомлень

Якщо ви коли-небудь створювали застосунок ШІ за допомогою великих мовних моделей (LLM), то знаєте, наскільки важливо розробити надійний системний запит або системне повідомлення. Ці запити визначають метаправила, інструкції та вказівки щодо того, як LLM взаємодіятиме з користувачем і даними.

Для агентів ШІ системний запит ще важливіший, адже їм потрібні дуже конкретні інструкції для виконання завдань, які ми для них розробили.

Щоб створювати масштабовані системні запити, можна використовувати систему повідомлень для побудови одного або кількох агентів у нашому застосунку:

![Створення системи повідомлень](../../../translated_images/uk/system-message-framework.3a97368c92d11d68.webp)

#### Крок 1: Створіть метасистемне повідомлення 

Метазапит використовуватиметься LLM для створення системних запитів для агентів, яких ми розробляємо. Ми створюємо його як шаблон, щоб за потреби ефективно створювати кілька агентів.

Ось приклад метасистемного повідомлення, яке ми надали б LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Крок 2: Створіть базовий запит

Наступний крок — створити базовий запит з описом агента ШІ. Укажіть роль агента, завдання, які він виконуватиме, та будь-які інші його обов’язки.

Ось приклад:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Крок 3: Надайте LLM базове системне повідомлення

Тепер ми можемо оптимізувати це системне повідомлення, надавши метасистемне повідомлення як системне повідомлення разом із нашим базовим системним повідомленням.

У результаті буде створено системне повідомлення, краще пристосоване для керування нашими агентами ШІ:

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

#### Крок 4: Повторюйте й покращуйте

Цінність цієї системи повідомлень полягає в тому, що вона спрощує масштабування створення системних повідомлень для кількох агентів і дає змогу з часом покращувати ваші системні повідомлення. Рідко трапляється, щоб системне повідомлення відразу працювало для всього вашого сценарію використання. Можливість вносити невеликі зміни та покращення до базового системного повідомлення й запускати його через систему дасть вам змогу порівнювати й оцінювати результати.

## Розуміння загроз

Щоб створювати надійних агентів ШІ, важливо розуміти ризики й загрози для них та зменшувати їх. Розгляньмо лише деякі з різних загроз агентам ШІ та способи краще спланувати підготовку до них.

![Розуміння загроз](../../../translated_images/uk/understanding-threats.89edeada8a97fc0f.webp)

### Завдання та інструкції

**Опис:** Зловмисники намагаються змінити інструкції або цілі агента ШІ за допомогою підказок чи маніпулювання вхідними даними.

**Зменшення ризику**: Виконуйте перевірки й фільтруйте вхідні дані, щоб виявляти потенційно небезпечні підказки до того, як їх обробить агент ШІ. Оскільки такі атаки зазвичай потребують частої взаємодії з агентом, обмеження кількості ходів розмови — ще один спосіб запобігти їм.

### Доступ до критично важливих систем

**Опис**: Якщо агент ШІ має доступ до систем і служб, у яких зберігаються конфіденційні дані, зловмисники можуть скомпрометувати зв’язок між агентом і цими службами. Це можуть бути прямі атаки або непрямі спроби отримати відомості про ці системи через агента.

**Зменшення ризику**: Агентам ШІ слід надавати доступ до систем лише за потреби, щоб запобігти таким атакам. Зв’язок між агентом і системою також має бути захищеним. Ще одним способом захистити цю інформацію є впровадження автентифікації та контролю доступу.

### Перевантаження ресурсів і служб

**Опис:** Агенти ШІ можуть отримувати доступ до різних інструментів і служб для виконання завдань. Зловмисники можуть використати цю можливість, щоб атакувати ці служби, надсилаючи через агента ШІ велику кількість запитів, що може призвести до збоїв системи або значних витрат.

**Зменшення ризику:** Упроваджуйте політики, що обмежують кількість запитів, які агент ШІ може надсилати до служби. Обмеження кількості ходів розмови й запитів до агента ШІ — ще один спосіб запобігти таким атакам.

### Отруєння бази знань

**Опис:** Цей тип атаки спрямований не безпосередньо на агента ШІ, а на базу знань та інші служби, якими він користуватиметься. Зловмисники можуть пошкодити дані або інформацію, що використовуватимуться агентом ШІ для виконання завдання, унаслідок чого користувач отримуватиме упереджені або непередбачені відповіді.

**Зменшення ризику:** Регулярно перевіряйте дані, які агент ШІ використовуватиме у своїх робочих процесах. Переконайтеся, що доступ до цих даних захищений і змінювати їх можуть лише довірені особи, щоб уникнути такого типу атак.

### Каскадні помилки

**Опис:** Агенти ШІ отримують доступ до різних інструментів і служб для виконання завдань. Помилки, спричинені зловмисниками, можуть призвести до збоїв в інших системах, з якими з’єднаний агент ШІ, унаслідок чого атака пошириться ширше й її буде складніше усунути.

**Зменшення ризику**: Один зі способів цього уникнути — запускати агента ШІ в обмеженому середовищі, наприклад виконувати завдання в контейнері Docker, щоб запобігти прямим атакам на систему. Створення механізмів резервного переходу та логіки повторних спроб у разі помилки відповіді певної системи — ще один спосіб запобігти масштабнішим збоям системи.

## Людина в циклі

Ще один ефективний спосіб створити надійні системи агентів ШІ — залучити людину в цикл. Це створює процес, у якому користувачі можуть надавати відгуки агентам під час роботи. Користувачі фактично виступають агентами в мультиагентній системі, схвалюючи або припиняючи поточний процес.

![Людина в циклі](../../../translated_images/uk/human-in-the-loop.5f0068a678f62f4f.webp)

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

Створення надійних агентів ШІ потребує ретельного проєктування, надійних заходів безпеки та постійного вдосконалення. Завдяки впровадженню структурованих систем метапідказок, розумінню потенційних загроз і застосуванню стратегій зменшення ризиків розробники можуть створювати безпечних та ефективних агентів ШІ. Крім того, підхід із залученням людини в цикл допомагає агентам ШІ відповідати потребам користувачів і водночас мінімізувати ризики. У міру розвитку ШІ проактивний підхід до безпеки, конфіденційності та етичних аспектів буде ключовим для зміцнення довіри до систем на основі ШІ та забезпечення їхньої надійності.

## Приклади коду

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Покрокова демонстрація системи метазапитів і системних повідомлень.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Попереднє схвалення дій, рівні ризику та журнал аудиту для надійних агентів.

### Маєте ще запитання про створення надійних агентів ШІ?

Приєднуйтеся до [Discord-сервера Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), щоб познайомитися з іншими учнями, відвідати години консультацій і отримати відповіді на запитання про агентів ШІ.

## Додаткові ресурси

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Відповідальний ШІ для Microsoft Foundry</a>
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