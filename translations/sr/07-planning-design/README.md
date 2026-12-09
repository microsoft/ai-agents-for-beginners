[![Образац дизајна планирања](../../../translated_images/sr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

# Дизајн планирања

## Увод

У овој лекцији обрадићемо

* Дефинисање јасног општег циља и разлагање сложеног задатка на задатке којима се може управљати.
* Коришћење структурираног излаза за поузданије одговоре које машине могу да читају.
* Примену приступа заснованог на догађајима за обраду динамичких задатака и неочекиваних уноса.

## Циљеви учења

Након завршетка ове лекције, разумећете следеће:

* Како да одредите и поставите општи циљ за AI агента, осигуравајући да он јасно зна шта треба да постигне.
* Како да разложите сложен задатак на подзадатке којима се може управљати и организујете их у логичан низ.
* Како да опремите агенте одговарајућим алатима (нпр. алатима за претрагу или анализу података), одлучите када и како ће се они користити и обрадите неочекиване ситуације.
* Како да процените резултате подзадатака, измерите учинак и понављате радње како бисте побољшали коначни резултат.

## Дефинисање општег циља и разлагање задатка

![Дефинисање циљева и задатака](../../../translated_images/sr/defining-goals-tasks.d70439e19e37c47a.webp)

Већина задатака из стварног света превише је сложена да би се решила у једном кораку. AI агенту је потребан јасан и сажет циљ који ће усмеравати његово планирање и радње. На пример, размотрите циљ:

    "Generate a 3-day travel itinerary."

Иако га је једноставно формулисати, циљ и даље треба прецизирати. Што је циљ јаснији, то агент (и сви људски сарадници) може боље да се усредсреди на постизање жељеног исхода, као што је израда свеобухватног плана путовања са опцијама летова, препорукама хотела и предлозима активности.

### Разлагање задатака

Велики или сложени задаци постају лакши за решавање када се поделе на мање подзадатке усмерене ка циљу.
За пример плана путовања, циљ можете да разложите на:

* Резервацију лета
* Резервацију хотела
* Изнајмљивање аутомобила
* Персонализацију

Сваки подзадатак затим могу да обаве наменски агенти или процеси. Један агент може да се специјализује за тражење најбољих понуда за летове, други да се усредсреди на резервацију хотела и тако даље. Агент који координира или „наредни“ агент затим може да обједини те резултате у јединствен, усклађен план путовања за крајњег корисника.

Овај модуларни приступ омогућава и постепена побољшања. На пример, можете да додате специјализоване агенте за препоруке хране или предлоге локалних активности и временом дорађујете план путовања.

### Структурирани излаз

Велики језички модели (LLM) могу да генеришу структурирани излаз (нпр. JSON) који је лакши за рашчлањивање и обраду наредним агентима или услугама. То је нарочито корисно у контексту више агената, где ове задатке можемо да покренемо након што примимо резултат планирања.

Следећи исечак кода на језику Python показује једноставан агент за планирање који разлаже циљ на подзадатке и генерише структуриран план:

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

### Агент за планирање са оркестрацијом више агената

У овом примеру, Semantic Router Agent прима захтев корисника (нпр. „Треба ми план хотела за путовање.“).

Агент за планирање затим:

* Прима план хотела: агент за планирање преузима поруку корисника и, на основу системског упита (који обухвата доступне информације о агентима), генерише структуриран план путовања.
* Наводи агенте и њихове алате: регистар агената садржи списак агената (нпр. за летове, хотеле, изнајмљивање аутомобила и активности), као и функције или алате које нуде.
* Усмерава план одговарајућим агентима: у зависности од броја подзадатака, агент за планирање или шаље поруку директно наменском агенту (у случајевима са једним задатком) или координира сарадњу више агената преко менаџера групног ћаскања.
* Сажима исход: на крају агент за планирање сажима генерисани план ради јасноће.
Следећи пример кода на језику Python приказује ове кораке:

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

Следи излаз претходног кода; затим можете да употребите овај структурирани излаз за усмеравање ка `assigned_agent` и сажимање плана путовања за крајњег корисника.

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

Довршите [подешавање Foundry бележнице](../00-course-setup/README.md#verify-your-setup), а затим покрените [бележницу за планирање](./code_samples/07-python-agent-framework.ipynb). Њени алати за резервацију су симулирани; акредитиви за туристичке услуге нису потребни.

### Итеративно планирање

Неки задаци захтевају размену порука или поновно планирање, при чему исход једног подзадатка утиче на следећи. На пример, ако агент открије неочекивани формат података приликом резервације летова, можда ће морати да прилагоди стратегију пре него што пређе на резервацију хотела.

Поред тога, повратне информације корисника (нпр. када особа одлучи да више воли ранији лет) могу да покрену делимично поновно планирање. Овај динамички, итеративни приступ осигурава да коначно решење буде усклађено са ограничењима стварног света и променљивим преференцама корисника.

нпр. пример кода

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

За свеобухватније планирање погледајте <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">објаву на блогу</a> о Magnetic One и решавању сложених задатака.

## Резиме

У овом чланку смо погледали пример како можемо да направимо планер који динамички бира дефинисане доступне агенте. Излаз планера разлаже задатке и додељује агенте који ће их извршавати. Претпоставља се да агенти имају приступ функцијама/алатима потребним за обављање задатка. Поред агената, можете да укључите и друге обрасце, као што су рефлексија, сумирање и кружно ћаскање, ради додатног прилагођавања.

## Додатни ресурси

Magentic One — општи систем са више агената за решавање сложених задатака, који је постигао импресивне резултате на више изазовних мерила за агентске системе. Референца: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. У овој имплементацији, оркестратор креира планове специфичне за задатак и делегира те задатке доступним агентима. Поред планирања, оркестратор користи и механизам за праћење како би надгледао напредак задатка и поново планирао по потреби.

### Имате још питања о обрасцу дизајна планирања?

Придружите се [Discord серверу Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге полазнике, присуствовали терминима за консултације и добили одговоре на питања о AI агентима.

## Претходна лекција

[Изградња поузданих AI агената](../06-building-trustworthy-agents/README.md)

## Следећа лекција

[Образац дизајна система са више агената](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->