[![Шаблон проектирования планирования](../../../translated_images/ru/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Нажмите на изображение выше, чтобы посмотреть видео этого урока)_

# Проектирование планирования

## Введение

В этом уроке рассматриваются

* Определение четкой общей цели и разбиение сложной задачи на выполнимые подзадачи.
* Использование структурированного вывода для получения более надежных и удобных для машинной обработки ответов.
* Применение событийного подхода для работы с динамическими задачами и неожиданными входными данными.

## Цели обучения

После завершения этого урока вы будете понимать, как:

* Определять и задавать общую цель для агента ИИ, чтобы он четко понимал, чего нужно достичь.
* Разбивать сложную задачу на выполнимые подзадачи и упорядочивать их в логическую последовательность.
* Оснащать агентов подходящими инструментами (например, инструментами поиска или анализа данных), определять, когда и как их использовать, и справляться с возникающими неожиданными ситуациями.
* Оценивать результаты выполнения подзадач, измерять производительность и повторять действия, чтобы улучшить итоговый результат.

## Определение общей цели и разбиение задачи

![Определение целей и задач](../../../translated_images/ru/defining-goals-tasks.d70439e19e37c47a.webp)

Большинство задач из реального мира слишком сложны, чтобы выполнить их за один шаг. Агенту ИИ нужна четкая и краткая цель, которая будет направлять его планирование и действия. Например, рассмотрим цель:

    "Generate a 3-day travel itinerary."

Хотя сформулировать ее просто, цель все равно нуждается в уточнении. Чем яснее цель, тем лучше агент (и любые люди, работающие с ним) сможет сосредоточиться на достижении нужного результата, например составлении подробного маршрута с вариантами перелетов, рекомендациями отелей и предложениями мероприятий.

### Декомпозиция задач

Большие или сложные задачи становятся более выполнимыми, если разбить их на небольшие подзадачи, ориентированные на достижение цели.
Например, цель, связанную с составлением маршрута поездки, можно разбить на следующие подзадачи:

* Бронирование авиабилетов
* Бронирование отеля
* Аренда автомобиля
* Персонализация

Затем каждую подзадачу могут выполнять специализированные агенты или процессы. Один агент может специализироваться на поиске лучших предложений авиабилетов, другой — на бронировании отелей и так далее. После этого координирующий, или «последующий», агент может объединить результаты в единый связный маршрут для конечного пользователя.

Такой модульный подход также позволяет постепенно расширять функциональность. Например, со временем можно добавить специализированных агентов для рекомендаций по ресторанам или местным мероприятиям и совершенствовать маршрут.

### Структурированный вывод

Большие языковые модели (LLM) могут генерировать структурированный вывод (например, JSON), который последующим агентам или службам проще анализировать и обрабатывать. Это особенно полезно в мультиагентном контексте: после получения результата планирования мы можем передать задачи в работу.

В следующем фрагменте кода на Python показан простой агент-планировщик, который разбивает цель на подзадачи и создает структурированный план:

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

В этом примере агент Semantic Router получает запрос пользователя (например, «Мне нужен план проживания в отеле во время поездки»).

Затем планировщик:

* Получает план проживания в отеле: планировщик обрабатывает сообщение пользователя и на основе системного запроса (включая сведения о доступных агентах) создает структурированный план поездки.
* Перечисляет агентов и их инструменты: реестр агентов содержит список агентов (например, для авиаперелетов, отелей, аренды автомобилей и мероприятий), а также предлагаемые ими функции или инструменты.
* Направляет план соответствующим агентам: в зависимости от количества подзадач планировщик либо отправляет сообщение непосредственно специализированному агенту (если задача одна), либо координирует работу через менеджер группового чата для взаимодействия нескольких агентов.
* Подводит итог: наконец, планировщик кратко излагает созданный план для большей ясности.
Следующий пример кода на Python демонстрирует эти шаги:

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

Далее показан результат выполнения предыдущего кода. Затем этот структурированный вывод можно использовать для перенаправления к `assigned_agent` и составления краткого описания плана поездки для конечного пользователя.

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

Выполните [настройку ноутбука Foundry](../00-course-setup/README.md#verify-your-setup), а затем запустите [ноутбук планирования](./code_samples/07-python-agent-framework.ipynb). Инструменты бронирования в нем имитируются; учетные данные туристических сервисов не требуются.

### Итеративное планирование

Некоторые задачи требуют обмена сообщениями или повторного планирования, когда результат одной подзадачи влияет на следующую. Например, если при бронировании авиабилетов агент обнаружит неожиданный формат данных, ему может понадобиться изменить стратегию, прежде чем переходить к бронированию отеля.

Кроме того, отзыв пользователя (например, решение человека о том, что он предпочитает более ранний рейс) может привести к частичному пересмотру плана. Такой динамичный итеративный подход позволяет убедиться, что итоговое решение соответствует реальным ограничениям и меняющимся предпочтениям пользователя.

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

Для более подробного планирования ознакомьтесь с <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">записью в блоге</a> о Magnetic One — системе для решения сложных задач.

## Итоги

В этой статье мы рассмотрели пример создания планировщика, который может динамически выбирать определенных доступных агентов. Планировщик разбивает задачи на подзадачи и назначает их агентам для выполнения. Предполагается, что у агентов есть доступ к функциям и инструментам, необходимым для выполнения задачи. Помимо агентов, можно добавить и другие шаблоны, например самоанализ, суммаризацию и циклический групповой чат, чтобы дополнительно настроить систему.

## Дополнительные ресурсы

Magentic One — универсальная мультиагентная система для решения сложных задач, показавшая впечатляющие результаты в нескольких сложных тестах для агентных систем. Ссылка: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. В этой реализации оркестратор создает планы для конкретных задач и делегирует их доступным агентам. Помимо планирования, оркестратор также отслеживает ход выполнения задачи и при необходимости пересматривает план.

### Остались вопросы о шаблоне проектирования планирования?

Присоединяйтесь к [серверу Microsoft Foundry в Discord](https://discord.com/invite/ATgtXmAS5D), чтобы познакомиться с другими учащимися, посетить часы консультаций и получить ответы на вопросы об агентах ИИ.

## Предыдущий урок

[Создание заслуживающих доверия агентов ИИ](../06-building-trustworthy-agents/README.md)

## Следующий урок

[Шаблон проектирования мультиагентных систем](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->