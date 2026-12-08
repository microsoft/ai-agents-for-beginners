[![Надеждни AI агенти](../../../translated_images/bg/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Щракнете върху изображението по-горе, за да гледате видеоклип от този урок)_

# Изграждане на надеждни AI агенти

## Въведение

В този урок ще разгледаме:

- Как да изграждате и внедрявате безопасни и ефективни AI агенти
- Важни съображения за сигурността при разработване на AI агенти.
- Как да поддържате поверителността на данните и потребителите при разработване на AI агенти.

## Цели на обучението

След като завършите този урок, ще знаете как да:

- Идентифицирате и намалявате рисковете при създаването на AI агенти.
- Прилагате мерки за сигурност, за да гарантирате правилното управление на данните и достъпа.
- Създавате AI агенти, които запазват поверителността на данните и осигуряват качествено потребителско изживяване.

## Безопасност

Нека първо разгледаме създаването на безопасни агентни приложения. Безопасността означава, че AI агентът работи според замисъла. Като създатели на агентни приложения разполагаме с методи и инструменти за максимално повишаване на безопасността:

### Изграждане на рамка за системни съобщения

Ако някога сте създавали AI приложение с помощта на големи езикови модели (LLM), знаете колко е важно да проектирате надеждна системна подкана или системно съобщение. Тези подкани задават метаправилата, инструкциите и насоките за начина, по който LLM ще взаимодейства с потребителя и данните.

При AI агентите системната подкана е още по-важна, тъй като те се нуждаят от много конкретни инструкции, за да изпълнят предвидените за тях задачи.

За да създаваме мащабируеми системни подкани, можем да използваме рамка за системни съобщения, с която да изградим един или повече агенти в приложението си:

![Изграждане на рамка за системни съобщения](../../../translated_images/bg/system-message-framework.3a97368c92d11d68.webp)

#### Стъпка 1: Създайте метасистемно съобщение 

Метаподканата ще се използва от LLM за генериране на системните подкани за създаваните от нас агенти. Проектираме я като шаблон, за да можем ефективно да създаваме множество агенти, ако е необходимо.

Ето пример за метасистемно съобщение, което бихме подали на LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Стъпка 2: Създайте основна подкана

Следващата стъпка е да създадете основна подкана, която описва AI агента. Трябва да включите ролята на агента, задачите, които ще изпълнява, както и всички други негови отговорности.

Ето пример:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Стъпка 3: Предоставете основно системно съобщение на LLM

Сега можем да оптимизираме това системно съобщение, като зададем метасистемното съобщение като системно и добавим основното си системно съобщение.

Така ще създадем системно съобщение, което е по-добре проектирано да насочва нашите AI агенти:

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

#### Стъпка 4: Повтаряйте и подобрявайте

Предимството на тази рамка за системни съобщения е, че улеснява мащабирането при създаването на системни съобщения за множество агенти и позволява подобряването на системните съобщения с течение на времето. Рядко се случва системно съобщение да работи от първия път за целия ви сценарий на използване. Възможността да правите малки промени и подобрения, като променяте основното системно съобщение и го изпълнявате през системата, ще ви позволи да сравнявате и оценявате резултатите.

## Разбиране на заплахите

За да създавате надеждни AI агенти, е важно да разбирате и намалявате рисковете и заплахите за вашия AI агент. Нека разгледаме само някои от различните заплахи за AI агентите и как можете по-добре да планирате и да се подготвите за тях.

![Разбиране на заплахите](../../../translated_images/bg/understanding-threats.89edeada8a97fc0f.webp)

### Задачи и инструкции

**Описание:** Нападателите се опитват да променят инструкциите или целите на AI агента чрез подкани или манипулиране на входните данни.

**Намаляване на риска**: Изпълнявайте проверки за валидиране и филтрирайте входните данни, за да откривате потенциално опасни подкани, преди AI агентът да ги обработи. Тъй като тези атаки обикновено изискват често взаимодействие с агента, ограничаването на броя ходове в разговор е друг начин за предотвратяване на такива атаки.

### Достъп до критични системи

**Описание**: Ако AI агент има достъп до системи и услуги, в които се съхраняват чувствителни данни, нападателите могат да компрометират комуникацията между агента и тези услуги. Това може да са преки атаки или косвени опити за получаване на информация за тези системи чрез агента.

**Намаляване на риска**: AI агентите трябва да имат достъп до системи само когато това е необходимо, за да се предотвратят такива атаки. Комуникацията между агента и системата също трябва да бъде защитена. Прилагането на удостоверяване и контрол на достъпа е друг начин за защита на тази информация.

### Претоварване на ресурси и услуги

**Описание:** AI агентите имат достъп до различни инструменти и услуги, за да изпълняват задачи. Нападателите могат да използват тази възможност, за да атакуват тези услуги, като изпращат голям брой заявки чрез AI агента, което може да доведе до системни откази или високи разходи.

**Намаляване на риска:** Прилагайте правила, които ограничават броя заявки, които AI агентът може да изпраща към дадена услуга. Ограничаването на броя ходове в разговор и заявките към AI агента е друг начин за предотвратяване на такива атаки.

### Отравяне на базата от знания

**Описание:** Този тип атака не е насочен директно към AI агента, а към базата от знания и други услуги, които той ще използва. Това може да включва повреждане на данните или информацията, които AI агентът ще използва за изпълнение на задача, което води до пристрастни или нежелани отговори към потребителя.

**Намаляване на риска:** Редовно проверявайте данните, които AI агентът ще използва в работните си процеси. Уверете се, че достъпът до тези данни е защитен и че те могат да бъдат променяни само от доверени лица, за да избегнете подобен тип атака.

### Каскадни грешки

**Описание:** AI агентите имат достъп до различни инструменти и услуги, за да изпълняват задачи. Грешки, причинени от нападатели, могат да доведат до откази на други системи, към които е свързан AI агентът, което разширява обхвата на атаката и затруднява отстраняването на проблема.

**Намаляване на риска**: Един от начините да избегнете това е AI агентът да работи в ограничена среда, например да изпълнява задачи в контейнер на Docker, за да се предотвратят преки атаки срещу системата. Създаването на механизми за връщане към резервен режим и логика за повторни опити, когато някои системи връщат грешка, е друг начин за предотвратяване на по-мащабни системни откази.

## Човек в цикъла

Друг ефективен начин за изграждане на надеждни системи с AI агенти е използването на човек в цикъла. Така се създава поток, в който потребителите могат да предоставят обратна връзка на агентите по време на изпълнение. По същество потребителите действат като агенти в система с множество агенти, като одобряват или прекратяват текущия процес.

![Човек в цикъла](../../../translated_images/bg/human-in-the-loop.5f0068a678f62f4f.webp)

Ето фрагмент от код, използващ Microsoft Agent Framework, който показва как е приложена тази концепция:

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

Изграждането на надеждни AI агенти изисква внимателно проектиране, надеждни мерки за сигурност и непрекъснато усъвършенстване. Чрез внедряване на структурирани системи за метаподкани, разбиране на потенциалните заплахи и прилагане на стратегии за намаляване на риска разработчиците могат да създават AI агенти, които са едновременно безопасни и ефективни. Освен това подходът с човек в цикъла гарантира, че AI агентите остават съобразени с нуждите на потребителите, като същевременно намалява рисковете. С развитието на AI поддържането на проактивен подход към сигурността, поверителността и етичните съображения ще бъде от ключово значение за изграждането на доверие и надеждност в системите, задвижвани от AI.

## Примерен код

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Демонстрация стъпка по стъпка на рамката за системни съобщения с метаподкана.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Порти за одобрение преди действие, категоризиране на риска и регистриране на одит за надеждни агенти.

### Имате още въпроси относно изграждането на надеждни AI агенти?

Присъединете се към [Discord на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), за да се запознаете с други обучаващи се, да участвате в приемни часове и да получите отговори на въпросите си за AI агентите.

## Допълнителни ресурси

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Отговорен AI за Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Оценяване и наблюдаемост в Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Системни съобщения за безопасност</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Шаблон за оценка на риска</a>

## Предишен урок

[Агентен RAG](../05-agentic-rag/README.md)

## Следващ урок

[Модел за проектиране на планиране](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->