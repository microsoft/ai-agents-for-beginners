[![Надеждни ИИ агенти](../../../translated_images/bg/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Щракнете върху изображението по-горе, за да гледате видеоклип към този урок)_

# Създаване на надеждни ИИ агенти

## Въведение

В този урок ще разгледаме:

- Как да създавате и внедрявате безопасни и ефективни ИИ агенти
- Важни съображения за сигурността при разработването на ИИ агенти.
- Как да защитавате поверителността на данните и потребителите при разработването на ИИ агенти.

## Цели на обучението

След като завършите този урок, ще знаете как да:

- Идентифицирате и ограничавате рисковете при създаването на ИИ агенти.
- Прилагате мерки за сигурност, за да гарантирате правилното управление на данните и достъпа.
- Създавате ИИ агенти, които защитават поверителността на данните и осигуряват качествено потребителско изживяване.

## Безопасност

Нека първо разгледаме създаването на безопасни агентни приложения. Безопасността означава, че ИИ агентът работи според замисъла. Като създатели на агентни приложения, разполагаме с методи и инструменти за постигане на максимална безопасност:

### Изграждане на рамка за системни съобщения

Ако някога сте създавали приложение с изкуствен интелект, използващо големи езикови модели (LLMs), знаете колко е важно да създадете надежден системен промпт или системно съобщение. Тези промптове задават метаправилата, инструкциите и насоките за взаимодействието на LLM с потребителя и данните.

При ИИ агентите системният промпт е още по-важен, тъй като те се нуждаят от много конкретни инструкции, за да изпълняват задачите, които сме им възложили.

За да създаваме мащабируеми системни промптове, можем да използваме рамка за системни съобщения при изграждането на един или повече агенти в приложението ни:

![Изграждане на рамка за системни съобщения](../../../translated_images/bg/system-message-framework.3a97368c92d11d68.webp)

#### Стъпка 1: Създайте метасистемно съобщение 

Метапромптът ще се използва от LLM за генериране на системните промптове за агентите, които създаваме. Проектираме го като шаблон, за да можем при нужда ефективно да създаваме множество агенти.

Ето пример за метасистемно съобщение, което бихме предоставили на LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Стъпка 2: Създайте основен промпт

Следващата стъпка е да създадете основен промпт, който описва ИИ агента. Трябва да включите ролята на агента, задачите, които ще изпълнява, и всички други негови отговорности.

Ето пример:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Стъпка 3: Предоставете основно системно съобщение на LLM

Сега можем да оптимизираме това системно съобщение, като предоставим метасистемното съобщение като системно съобщение и добавим нашето основно системно съобщение.

Така ще получим системно съобщение, по-подходящо за насочване на нашите ИИ агенти:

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

Тази рамка за системни съобщения улеснява мащабирането на създаването на системни съобщения за множество агенти и подобряването им с течение на времето. Рядко се случва системното съобщение да работи от първия път за целия ви случай на употреба. Като правите малки корекции и подобрения в основното системно съобщение и го обработвате чрез системата, ще можете да сравнявате и оценявате резултатите.

## Разбиране на заплахите

За да създавате надеждни ИИ агенти, е важно да разбирате и ограничавате рисковете и заплахите за тях. Нека разгледаме само някои от различните заплахи за ИИ агентите и как можете по-добре да планирате и да се подготвите за тях.

![Разбиране на заплахите](../../../translated_images/bg/understanding-threats.89edeada8a97fc0f.webp)

### Задачи и инструкции

**Описание:** Нападателите се опитват да променят инструкциите или целите на ИИ агента чрез промптове или манипулиране на входните данни.

**Мерки за ограничаване**: Извършвайте проверки за валидиране и филтрирайте входните данни, за да откривате потенциално опасни промптове, преди ИИ агентът да ги обработи. Тъй като тези атаки обикновено изискват често взаимодействие с агента, ограничаването на броя ходове в един разговор е друг начин за предотвратяване на подобни атаки.

### Достъп до критични системи

**Описание**: Ако ИИ агент има достъп до системи и услуги, които съхраняват чувствителни данни, нападателите могат да компрометират комуникацията между агента и тези услуги. Това може да стане чрез директни атаки или косвени опити за получаване на информация за тези системи чрез агента.

**Мерки за ограничаване**: За да се предотвратят подобни атаки, ИИ агентите трябва да имат достъп до системи само когато това е необходимо. Комуникацията между агента и системата също трябва да бъде защитена. Внедряването на удостоверяване и контрол на достъпа е още един начин за защита на тази информация.

### Претоварване на ресурси и услуги

**Описание:** ИИ агентите могат да използват различни инструменти и услуги за изпълнение на задачи. Нападателите могат да се възползват от тази възможност, за да атакуват тези услуги, като изпращат голям брой заявки чрез ИИ агента, което може да доведе до системни откази или високи разходи.

**Мерки за ограничаване:** Прилагайте правила, които ограничават броя заявки, които ИИ агентът може да изпраща към дадена услуга. Ограничаването на броя ходове в разговорите и на заявките към ИИ агента е друг начин за предотвратяване на подобни атаки.

### Отравяне на базата от знания

**Описание:** Този тип атака не е насочен директно към ИИ агента, а към базата от знания и другите услуги, които той ще използва. Тя може да включва повреждане на данните или информацията, които ИИ агентът ще използва за изпълнение на задача, което води до пристрастни или нежелани отговори към потребителя.

**Мерки за ограничаване:** Редовно проверявайте данните, които ИИ агентът ще използва в работните си потоци. Уверете се, че достъпът до тези данни е защитен и че могат да ги променят само доверени лица, за да избегнете този тип атака.

### Каскадни грешки

**Описание:** ИИ агентите използват различни инструменти и услуги за изпълнение на задачи. Грешки, причинени от нападатели, могат да доведат до откази на други системи, с които ИИ агентът е свързан, и така атаката да се разпространи по-широко и да стане по-трудна за отстраняване.

**Мерки за ограничаване**: Един от начините да избегнете това е ИИ агентът да работи в ограничена среда, например да изпълнява задачи в Docker контейнер, за да се предотвратят директни атаки срещу системата. Създаването на резервни механизми и логика за повторни опити при грешка в отговора на определени системи е друг начин да се предотвратят по-мащабни системни откази.

## Човек в цикъла

Друг ефективен начин за изграждане на надеждни системи с ИИ агенти е подходът „човек в цикъла“. Той създава поток, в който потребителите могат да дават обратна връзка на агентите по време на изпълнение. По същество потребителите действат като агенти в система с множество агенти, като одобряват или прекратяват текущия процес.

![Човек в цикъла](../../../translated_images/bg/human-in-the-loop.5f0068a678f62f4f.webp)

Ето примерен фрагмент от код, който показва как тази концепция се реализира с Microsoft Agent Framework:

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

Създаването на надеждни ИИ агенти изисква внимателно проектиране, надеждни мерки за сигурност и непрекъснато усъвършенстване. Чрез внедряване на структурирани системи за метапромптинг, разбиране на потенциалните заплахи и прилагане на стратегии за ограничаването им, разработчиците могат да създават ИИ агенти, които са едновременно безопасни и ефективни. Освен това включването на човек в цикъла гарантира, че ИИ агентите остават съобразени с нуждите на потребителите, като същевременно се свеждат до минимум рисковете. С развитието на ИИ проактивният подход към сигурността, поверителността и етичните съображения ще бъде ключов за изграждането на доверие и надеждност в системите, задвижвани от ИИ.

## Примерни фрагменти от код

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Демонстрация стъпка по стъпка на рамката за метапромпт и системно съобщение.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Одобрение преди действие, класифициране на риска и регистриране за одит за надеждни агенти.

### Имате още въпроси за създаването на надеждни ИИ агенти?

Присъединете се към [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) за да се запознаете с други обучаващи се, да участвате в приемни часове и да получите отговори на въпросите си за ИИ агентите.

## Допълнителни ресурси

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Отговорен ИИ за Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Оценяване и наблюдаемост в Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Системни съобщения за безопасност</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Шаблон за оценка на риска</a>

## Предишен урок

[Агентен RAG](../05-agentic-rag/README.md)

## Следващ урок

[Шаблон за проектиране на планиране](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->