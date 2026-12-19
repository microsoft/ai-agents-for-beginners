[![Образац за планирање](../../../translated_images/sr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Кликните на горњу слику да бисте погледали видео о овој лекцији)_

# Планирање дизајна

## Увод

Ова лекција обрађује

* Дефинисање јасног општег циља и разлагање сложеног задатка на задатке којима се може управљати.
* Коришћење структурисаног излаза за поузданије и машински читљиве одговоре.
* Примена приступа вођеног догађајима за обраду динамичких задатака и неочекиваних уноса.

## Циљеви учења

По завршетку ове лекције разумећете како да:

* Одредите и поставите општи циљ за AI агента, обезбеђујући да јасно зна шта треба да постигне.
* Разложите сложен задатак на подзадатке којима се може управљати и поређате их у логичан след.
* Опремите агенте одговарајућим алатима (нпр. алатима за претрагу или анализу података), одлучите када и како се они користе и обрадите неочекиване ситуације које се појаве.
* Процените резултате подзадатака, измерите учинак и понављајте поступке како бисте побољшали коначни резултат.

## Дефинисање општег циља и разлагање задатка

![Дефинисање циљева и задатака](../../../translated_images/sr/defining-goals-tasks.d70439e19e37c47a.webp)

Већина задатака из стварног света сувише је сложена да би се решила у једном кораку. AI агенту је потребан сажет циљ који ће усмеравати његово планирање и поступке. На пример, размотрите циљ:

    "Generate a 3-day travel itinerary."

Иако га је једноставно формулисати, и даље га је потребно прецизирати. Што је циљ јаснији, то (агент и сви људски сарадници) могу боље да се усредсреде на постизање жељеног исхода, као што је израда свеобухватног плана путовања са опцијама летова, препорукама за хотеле и предлозима активности.

### Разлагање задатка

Велики или сложени задаци постају лакши за решавање када се поделе на мање подзадатке усмерене ка циљу.
На примеру плана путовања, циљ бисте могли да разложите на:

* Резервација лета
* Резервација хотела
* Изнајмљивање аутомобила
* Персонализација

Сваки подзадатак затим могу да обаве наменски агенти или процеси. Један агент може бити специјализован за проналажење најповољнијих летова, други за резервацију хотела и тако даље. Координациони, односно „низводни“ агент затим може да обједини ове резултате у јединствен, усклађен план путовања за крајњег корисника.

Овај модуларни приступ омогућава и постепена побољшања. На пример, могли бисте да додате специјализоване агенте за препоруке ресторана или предлоге локалних активности и временом усавршавате план путовања.

### Структурисани излаз

Велики језички модели (LLM-ови) могу да генеришу структурисани излаз (нпр. JSON) који је низводним агентима или услугама лакши за рашчлањивање и обраду. Ово је посебно корисно у контексту са више агената, где ове задатке можемо да спроведемо након пријема излаза планирања.

Следећи исечак кода у програмском језику Python приказује једноставног агента за планирање који разлаже циљ на подзадатке и генерише структурисани план:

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

У овом примеру, агент Semantic Router прима кориснички захтев (нпр. „Потребан ми је план хотела за путовање.“).

Планер затим:

* Прихвата план хотела: Планер преузима корисничку поруку и на основу системског упита (који садржи детаље о доступним агентима)генерише структурисани план путовања.
* Наводи агенте и њихове алате: Регистар агената садржи листу агената (нпр. за летове, хотеле, изнајмљивање аутомобила и активности) заједно са функцијама или алатима које нуде.
* Прослеђује план одговарајућим агентима: У зависности од броја подзадатака, планер или шаље поруку директно наменском агенту (у случајевима са једним задатком) или координира путем менаџера групног ћаскања ради сарадње више агената.
* Сажима резултат: На крају, планер сажима генерисани план ради јасноће.
Следећи пример кода у програмском језику Python приказује ове кораке:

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

У наставку је резултат претходног кода, а затим овај структурисани излаз можете да користите за прослеђивање `assigned_agent` и сажимање плана путовања за крајњег корисника.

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

Завршите [подешавање Foundry свеске](../00-course-setup/README.md#verify-your-setup), а затим покрените [свеску за планирање](./code_samples/07-python-agent-framework.ipynb). Њени алати за резервације су симулирани; нису вам потребни акредитиви за туристичке услуге.

### Итеративно планирање

Неки задаци захтевају размену порука или поновно планирање, при чему исход једног подзадатка утиче на следећи. На пример, ако агент приликом резервације летова открије неочекивани формат података, можда ће морати да прилагоди стратегију пре него што пређе на резервацију хотела.

Поред тога, повратне информације корисника (нпр. када особа одлучи да више воли ранији лет) могу да покрену делимично поновно планирање. Овај динамични, итеративни приступ осигурава да коначно решење буде усклађено са ограничењима стварног света и променљивим жељама корисника.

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

За свеобухватније планирање погледајте Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">објаву на блогу</a> за решавање сложених задатака.

## Резиме

У овом чланку размотрили смо пример како можемо да направимо планер који динамички бира дефинисане доступне агенте. Излаз планера разлаже задатке и додељује агенте који ће их извршити. Претпоставља се да агенти имају приступ функцијама/и алатима потребним за обављање задатка. Поред агената, можете да укључите и друге обрасце, попут рефлексије, сажимања и ротационог ћаскања, ради додатног прилагођавања.

## Додатни ресурси

Magentic One — систем са више агената опште намене за решавање сложених задатака, који је постигао импресивне резултате на више захтевних мерила за агентске системе. Референца: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. У овој имплементацији, оркестратор прави планове специфичне за задатак и делегира те задатке доступним агентима. Поред планирања, оркестратор користи и механизам за праћење напретка задатка и поновно планирање по потреби.

### Имате још питања о обрасцу за планирање?

Придружите се серверу [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) да бисте се упознали са другим полазницима, присуствовали терминима за консултације и добили одговоре на питања о AI агентима.

## Претходна лекција

[Изградња поузданих AI агената](../06-building-trustworthy-agents/README.md)

## Следећа лекција

[Образац за дизајн више агената](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->