[![Шаблон за проектиране на планиране](../../../translated_images/bg/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Щракнете върху изображението по-горе, за да гледате видеоклипа към този урок)_

# Проектиране на планиране

## Въведение

В този урок ще разгледаме

* Определяне на ясна обща цел и разделяне на сложна задача на управляеми задачи.
* Използване на структуриран изход за по-надеждни и машинночетими отговори.
* Прилагане на подход, управляван от събития, за справяне с динамични задачи и неочаквани входни данни.

## Цели на обучението

След като завършите този урок, ще разбирате:

* Как да определяте и задавате обща цел за AI агент, така че той ясно да знае какво трябва да постигне.
* Как да разделяте сложна задача на управляеми подзадачи и да ги подреждате в логична последователност.
* Как да снабдявате агентите с подходящите инструменти (напр. инструменти за търсене или анализ на данни), да решавате кога и как да се използват и да се справяте с възникващи неочаквани ситуации.
* Как да оценявате резултатите от подзадачите, да измервате ефективността и да повтаряте действията, за да подобрите крайния резултат.

## Определяне на общата цел и разделяне на задачата

![Определяне на цели и задачи](../../../translated_images/bg/defining-goals-tasks.d70439e19e37c47a.webp)

Повечето задачи от реалния свят са твърде сложни, за да бъдат изпълнени наведнъж. AI агентът се нуждае от кратка цел, която да направлява планирането и действията му. Например, разгледайте следната цел:

    "Generate a 3-day travel itinerary."

Макар да е лесна за формулиране, тя все пак се нуждае от уточняване. Колкото по-ясна е целта, толкова по-добре агентът (и всички човешки сътрудници) могат да се съсредоточат върху постигането на желания резултат, например изготвяне на изчерпателен маршрут с варианти за полети, препоръки за хотели и предложения за занимания.

### Разлагане на задачата

Големите или сложни задачи стават по-управляеми, когато се разделят на по-малки подзадачи, ориентирани към целта.
За примера с маршрута за пътуване можете да разделите целта на:

* Резервация на полет
* Резервация на хотел
* Наемане на автомобил
* Персонализиране

След това всяка подзадача може да бъде поета от специализирани агенти или процеси. Един агент може да е специализиран в търсенето на най-добрите оферти за полети, друг да се съсредоточи върху резервациите на хотели и т.н. След това координиращ агент или „последващ“ агент може да обедини тези резултати в единен маршрут за крайния потребител.

Този модулен подход позволява и постепенно подобряване. Например можете да добавите специализирани агенти за препоръки за храна или предложения за местни занимания и да усъвършенствате маршрута с течение на времето.

### Структуриран изход

Големите езикови модели (LLM) могат да генерират структуриран изход (напр. JSON), който е по-лесен за анализиране и обработване от последващи агенти или услуги. Това е особено полезно в контекста на множество агенти, където можем да изпълним тези задачи, след като получим резултата от планирането.

Следният фрагмент на Python показва прост агент за планиране, който разделя цел на подзадачи и генерира структуриран план:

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

### Агент за планиране с оркестриране на множество агенти

В този пример агентът Semantic Router получава заявка от потребител (напр. „Трябва ми план за хотели за пътуването ми.“).

След това планировчикът:

* Получава плана за хотел: Планировчикът взема съобщението на потребителя и въз основа на системна подкана (включваща подробности за наличните агенти) генерира структуриран план за пътуване.
* Изброява агентите и техните инструменти: Регистърът на агентите съдържа списък с агенти (напр. за полети, хотели, наем на автомобили и занимания), както и предлаганите от тях функции или инструменти.
* Насочва плана към съответните агенти: В зависимост от броя на подзадачите планировчикът изпраща съобщението директно до специализиран агент (при сценарии с една задача) или координира работата чрез мениджър на групов чат за сътрудничество между множество агенти.
* Обобщава резултата: Накрая планировчикът обобщава генерирания план за по-голяма яснота.
Следващият примерен код на Python илюстрира тези стъпки:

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

По-долу е показан изходът от предишния код; след това можете да използвате този структуриран изход, за да насочите към `assigned_agent` и да обобщите плана за пътуване за крайния потребител.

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

Завършете [настройването на бележника във Foundry](../00-course-setup/README.md#verify-your-setup), след което стартирайте [бележника за планиране](./code_samples/07-python-agent-framework.ipynb). Инструментите му за резервации са симулирани; не са необходими идентификационни данни за туристически услуги.

### Итеративно планиране

Някои задачи изискват обмен на информация или повторно планиране, при което резултатът от една подзадача влияе върху следващата. Например, ако агентът открие неочакван формат на данните при резервация на полети, може да се наложи да адаптира стратегията си, преди да премине към резервациите на хотели.

Освен това обратната връзка от потребителя (напр. човек решава, че предпочита по-ранен полет) може да задейства частично повторно планиране. Този динамичен, итеративен подход гарантира, че крайното решение съответства на ограниченията в реалния свят и променящите се предпочитания на потребителя.

напр. примерен код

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

За по-изчерпателно планиране разгледайте <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">публикацията в блога</a> за Magnetic One, предназначена за решаване на сложни задачи.

## Обобщение

В тази статия разгледахме пример за създаване на планировчик, който може динамично да избира дефинираните налични агенти. Изходът на планировчика разделя задачите и възлага агентите, така че те да могат да бъдат изпълнени. Предполага се, че агентите имат достъп до функциите/инструментите, необходими за изпълнението на задачата. Освен агенти можете да включите и други шаблони, като отражение, обобщител и чат с кръгово разпределение, за допълнително персонализиране.

## Допълнителни ресурси

Magentic One — универсална система с множество агенти за решаване на сложни задачи, постигнала впечатляващи резултати в няколко предизвикателни теста за оценяване на агентни системи. Справка: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. В тази реализация оркестраторът създава специфични за задачата планове и възлага задачите на наличните агенти. Освен планиране, оркестраторът използва и механизъм за проследяване на напредъка по задачата и при нужда планира отново.

### Имате още въпроси за шаблона за проектиране на планиране?

Присъединете се към [Discord сървъра на Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), за да се запознаете с други курсисти, да посетите часовете за консултации и да получите отговори на въпросите си за AI агентите.

## Предишен урок

[Изграждане на надеждни AI агенти](../06-building-trustworthy-agents/README.md)

## Следващ урок

[Шаблон за проектиране на множество агенти](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->