[![Шаблон проєктування планування](../../../translated_images/uk/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Натисніть зображення вище, щоб переглянути відео цього уроку)_

# Проєктування планування

## Вступ

У цьому уроці розглянемо

* Визначення чіткої загальної мети та розбиття складного завдання на керовані завдання.
* Використання структурованого виводу для отримання надійніших відповідей, придатних для машинної обробки.
* Застосування підходу, керованого подіями, для роботи з динамічними завданнями та неочікуваними вхідними даними.

## Цілі навчання

Після завершення цього уроку ви знатимете, як:

* Визначати й ставити загальну мету для агента ШІ, чітко окреслюючи, чого потрібно досягти.
* Розкладати складне завдання на керовані підзавдання та впорядковувати їх у логічній послідовності.
* Забезпечувати агентів потрібними інструментами (наприклад, інструментами пошуку чи аналізу даних), визначати, коли й як їх використовувати, та працювати з неочікуваними ситуаціями.
* Оцінювати результати підзавдань, вимірювати ефективність і повторювати дії, щоб покращити кінцевий результат.

## Визначення загальної мети та розбиття завдання

![Визначення цілей і завдань](../../../translated_images/uk/defining-goals-tasks.d70439e19e37c47a.webp)

Більшість реальних завдань надто складні, щоб виконати їх за один крок. Агенту ШІ потрібна чітка й лаконічна мета, яка скеровуватиме його планування та дії. Наприклад, розгляньмо таку мету:

    "Generate a 3-day travel itinerary."

Хоча сформулювати її просто, мету все одно потрібно уточнити. Що чіткіша мета, то краще агент (і будь-які люди, які з ним співпрацюють) зосередиться на досягненні потрібного результату, наприклад на створенні докладного маршруту з варіантами авіарейсів, рекомендаціями готелів і пропозиціями щодо дозвілля.

### Декомпозиція завдань

Великі або складні завдання стає легше виконувати, якщо розбити їх на менші підзавдання, орієнтовані на досягнення мети.
Для прикладу з маршрутом подорожі мету можна розкласти на такі завдання:

* Бронювання авіаквитків
* Бронювання готелю
* Оренда автомобіля
* Персоналізація

Кожне підзавдання можуть виконувати спеціалізовані агенти або процеси. Один агент може спеціалізуватися на пошуку найвигідніших авіаквитків, інший — зосередитися на бронюванні готелів тощо. Агент-координатор, або «низхідний» агент, може зібрати ці результати в цілісний маршрут для кінцевого користувача.

Модульний підхід також дає змогу поступово вдосконалювати рішення. Наприклад, можна додати спеціалізованих агентів для рекомендацій щодо їжі або пропозицій місцевих розваг і з часом покращувати маршрут.

### Структурований вивід

Великі мовні моделі (LLM) можуть генерувати структурований вивід (наприклад, JSON), який простіше аналізувати й обробляти подальшим агентам або службам. Це особливо корисно в контексті роботи кількох агентів, адже після отримання результату планування можна виконувати відповідні завдання.

У наведеному фрагменті коду Python показано простий агент планування, який розкладає мету на підзавдання та створює структурований план:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Агент планування з оркестрацією кількох агентів

У цьому прикладі агент семантичної маршрутизації отримує запит користувача (наприклад, «Мені потрібен план проживання в готелі для моєї подорожі»).

Далі планувальник:

* Отримує план проживання в готелі: планувальник приймає повідомлення користувача й на основі системного запиту (зокрема відомостей про доступних агентів) генерує структурований план подорожі.
* Перелічує агентів та їхні інструменти: реєстр агентів містить перелік агентів (наприклад, для авіаперельотів, готелів, оренди автомобілів і розваг), а також функцій або інструментів, які вони надають.
* Маршрутизує план до відповідних агентів: залежно від кількості підзавдань планувальник або надсилає повідомлення безпосередньо спеціалізованому агенту (для сценаріїв з одним завданням), або координує роботу через менеджер групового чату для співпраці кількох агентів.
* Підсумовує результат: зрештою планувальник узагальнює створений план, щоб його було зрозуміло.
У наведеному нижче прикладі коду Python показано ці кроки:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

Нижче наведено результат виконання попереднього коду. Потім цей структурований вивід можна використовувати для маршрутизації до `assigned_agent` та підсумовування плану подорожі для кінцевого користувача.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Виконайте [налаштування блокнота Foundry](../00-course-setup/README.md#verify-your-setup), а потім запустіть [блокнот із планування](./code_samples/07-python-agent-framework.ipynb). Інструменти бронювання в ньому імітовані; облікові дані туристичних служб не потрібні.

### Ітеративне планування

Для деяких завдань потрібен зворотний зв’язок або повторне планування, коли результат одного підзавдання впливає на наступне. Наприклад, якщо під час бронювання авіаквитків агент виявить неочікуваний формат даних, йому може знадобитися адаптувати стратегію, перш ніж переходити до бронювання готелів.

Крім того, відгук користувача (наприклад, рішення людини обрати ранніший рейс) може спричинити часткове перепланування. Такий динамічний ітеративний підхід дає змогу узгодити кінцеве рішення з реальними обмеженнями та змінними уподобаннями користувача.

наприклад, зразок коду

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Щоб ознайомитися з докладнішим плануванням складних завдань, перегляньте <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">допис у блозі</a> про Magnetic One.

## Підсумок

У цій статті ми розглянули приклад створення планувальника, який може динамічно вибирати визначених доступних агентів. Вивід планувальника розкладає завдання та призначає агентів, щоб їх можна було виконати. Передбачається, що агенти мають доступ до функцій/інструментів, необхідних для виконання завдання. Окрім агентів, можна додати інші шаблони, як-от рефлексію, підсумовувач і циклічний чат, щоб додатково налаштувати систему.

## Додаткові ресурси

Magentic One — універсальна мультиагентна система для розв’язання складних завдань, яка показала вражаючі результати в низці складних тестів для агентних систем. Джерело: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. У цій реалізації оркестратор створює плани для конкретних завдань і делегує їх доступним агентам. Окрім планування, оркестратор також відстежує перебіг виконання завдання та за потреби переплановує його.

### Маєте ще запитання про шаблон проєктування планування?

Приєднуйтеся до [Discord-сервера Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), щоб познайомитися з іншими учнями, відвідувати години консультацій і отримати відповіді на запитання про агентів ШІ.

## Попередній урок

[Створення надійних агентів ШІ](../06-building-trustworthy-agents/README.md)

## Наступний урок

[Шаблон проєктування мультиагентної системи](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->