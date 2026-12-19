[![Шаблон проектирования планирования](../../../translated_images/ru/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Нажмите на изображение выше, чтобы посмотреть видео к этому уроку)_

# Планирование

## Введение

В этом уроке мы рассмотрим:

* определение чёткой общей цели и разбиение сложной задачи на выполнимые подзадачи.
* использование структурированного вывода для получения более надёжных ответов, удобных для машинной обработки.
* применение событийно-ориентированного подхода для работы с динамическими задачами и непредвиденными входными данными.

## Цели обучения

После прохождения этого урока вы будете понимать, как:

* определять и задавать общую цель для ИИ-агента, чтобы он чётко понимал, чего нужно достичь.
* разбивать сложную задачу на выполнимые подзадачи и выстраивать их в логическую последовательность.
* оснащать агентов подходящими инструментами (например, средствами поиска или анализа данных), определять, когда и как их использовать, а также справляться с возникающими непредвиденными ситуациями.
* оценивать результаты выполнения подзадач, измерять эффективность и повторять действия, чтобы улучшить итоговый результат.

## Определение общей цели и разбиение задачи

![Определение целей и задач](../../../translated_images/ru/defining-goals-tasks.d70439e19e37c47a.webp)

Большинство задач из реального мира слишком сложны, чтобы выполнить их за один шаг. ИИ-агенту нужна чёткая цель, которая будет направлять его планирование и действия. Например, рассмотрим цель:

    "Generate a 3-day travel itinerary."

Хотя сформулировать её просто, цель всё же нужно уточнить. Чем яснее цель, тем лучше агент (и любые люди, участвующие в совместной работе,) смогут сосредоточиться на достижении нужного результата, например на создании подробного маршрута с вариантами перелётов, рекомендациями отелей и предложениями развлечений.

### Декомпозиция задачи

Большие или сложные задачи проще выполнять, если разбить их на небольшие подзадачи, ориентированные на достижение цели.
Например, цель, связанную с составлением маршрута путешествия, можно разбить на следующие подзадачи:

* Бронирование авиабилетов
* Бронирование отеля
* Аренда автомобиля
* Персонализация

Затем каждую подзадачу могут выполнять специализированные агенты или процессы. Один агент может специализироваться на поиске лучших предложений на авиабилеты, другой — заниматься бронированием отелей и так далее. Координирующий, или «последующий», агент может объединить результаты в единый связный маршрут для конечного пользователя.

Такой модульный подход также позволяет постепенно расширять функциональность. Например, можно добавить специализированных агентов для рекомендаций по ресторанам или местным развлечениям и со временем улучшать маршрут.

### Структурированный вывод

Большие языковые модели (LLM) могут генерировать структурированный вывод (например, в формате JSON,) который последующим агентам или службам проще анализировать и обрабатывать. Это особенно полезно в контексте мультиагентной системы: после получения результата планирования мы можем приступить к выполнению этих задач.

В следующем фрагменте кода на Python показано, как простой агент-планировщик разбивает цель на подзадачи и формирует структурированный план:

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

### Агент-планировщик с оркестрацией нескольких агентов

В этом примере агент Semantic Router получает запрос пользователя (например: «Мне нужен план проживания в отеле во время поездки».).

Затем планировщик:

* Получает план поездки: планировщик принимает сообщение пользователя и на основе системного запроса (содержащего сведения о доступных агентах,)формирует структурированный план поездки.
* Перечисляет агентов и их инструменты: реестр агентов содержит список агентов (например, для авиаперелётов, отелей, аренды автомобилей и развлечений,) а также предоставляемые ими функции или инструменты.
* Направляет план соответствующим агентам: в зависимости от числа подзадач планировщик либо отправляет сообщение напрямую специализированному агенту (если задача одна,) либо координирует работу нескольких агентов через менеджер группового чата.
* Подводит итог: в конце планировщик кратко и понятно излагает составленный план.
Следующий фрагмент кода на Python иллюстрирует эти шаги:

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

Ниже приведён результат выполнения предыдущего кода; затем этот структурированный вывод можно использовать для маршрутизации `assigned_agent` и представления плана поездки конечному пользователю.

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

Выполните настройку [ноутбука Foundry](../00-course-setup/README.md#verify-your-setup)затем запустите [ноутбук планирования](./code_samples/07-python-agent-framework.ipynb). Инструменты бронирования в нём имитируются; учётные данные туристических сервисов не требуются.

### Итеративное планирование

Некоторые задачи требуют взаимодействия или повторного планирования, когда результат одной подзадачи влияет на следующую. Например, если при бронировании авиабилетов агент обнаружит неожиданный формат данных, ему может потребоваться изменить стратегию, прежде чем переходить к бронированию отелей.

Кроме того, отзывы пользователей (например, решение человека выбрать более ранний рейс,) могут вызвать частичное перепланирование. Такой динамичный итеративный подход помогает обеспечить соответствие итогового решения реальным ограничениям и меняющимся предпочтениям пользователей.

например, пример кода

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

Более подробную информацию о планировании см. в материале о Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">в блоге</a> о решении сложных задач.

## Итоги

В этой статье мы рассмотрели пример создания планировщика, который может динамически выбирать определённых доступных агентов. Планировщик разбивает задачи на подзадачи и назначает для их выполнения агентов. Предполагается, что агенты имеют доступ к функциям/и инструментам, необходимым для выполнения задачи. Помимо агентов, можно использовать и другие шаблоны, например рефлексию, суммаризацию и циклический групповой чат, чтобы дополнительно настроить систему.

## Дополнительные ресурсы

Magentic One — универсальная мультиагентная система для решения сложных задач, показавшая впечатляющие результаты в нескольких сложных тестах для агентных систем. Подробнее: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. В этой реализации оркестратор создаёт планы для конкретных задач и делегирует их доступным агентам. Помимо планирования, оркестратор также отслеживает ход выполнения задачи и при необходимости перепланирует её.

### Остались вопросы о шаблоне проектирования планирования?

Присоединяйтесь к сообществу [Microsoft Foundry в Discord](https://discord.com/invite/ATgtXmAS5D) , чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об ИИ-агентах.

## Предыдущий урок

[Создание надёжных ИИ-агентов](../06-building-trustworthy-agents/README.md)

## Следующий урок

[Шаблон проектирования мультиагентной системы](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->