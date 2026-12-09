[![Pattern ng Disenyong Pagpaplano](../../../translated_images/tl/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

# Disenyong Pagpaplano

## Panimula

Tatalakayin sa araling ito ang

* Pagtukoy sa isang malinaw na pangkalahatang layunin at paghahati ng masalimuot na gawain sa mga gawaing madaling pamahalaan.
* Paggamit ng nakaayos na output para sa mas maaasahan at nababasang mga tugon ng makina.
* Paglalapat ng pamamaraang batay sa mga kaganapan upang pangasiwaan ang mga dynamic na gawain at hindi inaasahang input.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, mauunawaan mo ang:

* Pagtukoy at pagtatakda ng pangkalahatang layunin para sa isang AI agent, upang matiyak na malinaw nitong nauunawaan kung ano ang kailangang makamit.
* Paghahati-hati ng masalimuot na gawain sa mga bahaging gawain na madaling pamahalaan at pagsasaayos ng mga ito sa lohikal na pagkakasunod-sunod.
* Pagbibigay sa mga agent ng mga angkop na tool (hal., mga tool sa paghahanap o tool sa pagsusuri ng datos), pagpapasya kung kailan at paano gagamitin ang mga ito, at pangangasiwa sa mga hindi inaasahang sitwasyong lilitaw.
* Pagsusuri sa mga resulta ng mga bahaging gawain, pagsukat sa performance, at pag-uulit sa mga pagkilos upang mapahusay ang panghuling output.

## Pagtukoy sa Pangkalahatang Layunin at Paghahati-hati ng Gawain

![Pagtukoy sa mga Layunin at Gawain](../../../translated_images/tl/defining-goals-tasks.d70439e19e37c47a.webp)

Karamihan sa mga gawain sa totoong mundo ay masyadong masalimuot para matapos sa iisang hakbang. Kailangan ng isang AI agent ng maikli at malinaw na layunin upang gabayan ang pagpaplano at mga pagkilos nito. Halimbawa, isaalang-alang ang layuning ito:

    "Generate a 3-day travel itinerary."

Bagama't simple itong sabihin, kailangan pa rin itong linawin. Kung mas malinaw ang layunin, mas makakatuon ang agent (at sinumang katuwang na tao) sa pagkamit ng tamang resulta, gaya ng paggawa ng komprehensibong itinerary na may mga opsyon sa flight, rekomendasyon ng hotel, at mungkahi ng mga aktibidad.

### Paghahati-hati ng Gawain

Mas madaling pamahalaan ang malalaki o masalimuot na gawain kapag hinati ang mga ito sa mas maliliit na bahaging gawain na nakatuon sa layunin.
Para sa halimbawa ng travel itinerary, maaari mong hatiin ang layunin sa:

* Pag-book ng Flight
* Pag-book ng Hotel
* Pag-upa ng Sasakyan
* Pag-personalize

Pagkatapos, maaaring gawin ang bawat bahaging gawain ng mga agent o prosesong nakatalaga rito. Maaaring magpakadalubhasa ang isang agent sa paghahanap ng pinakamagagandang deal sa flight, habang nakatuon naman ang isa pa sa pag-book ng mga hotel, at iba pa. Maaari namang tipunin ng isang tagapag-ugnay o “downstream” na agent ang mga resultang ito upang makabuo ng iisang magkakaugnay na itinerary para sa end user.

Pinapahintulutan din ng modular na pamamaraang ito ang unti-unting pagpapahusay. Halimbawa, maaari kang magdagdag ng mga espesyalisadong agent para sa mga Rekomendasyon sa Pagkain o Mungkahi ng mga Lokal na Aktibidad at pagbutihin ang itinerary sa paglipas ng panahon.

### Nakaayos na output

Makakagawa ang Large Language Models (LLM) ng nakaayos na output (hal., JSON) na mas madaling suriin at iproseso ng mga downstream agent o serbisyo. Lalo itong kapaki-pakinabang sa konteksto ng maraming agent, kung saan maisasagawa natin ang mga gawaing ito kapag natanggap na ang output ng pagpaplano.

Ipinapakita ng sumusunod na Python snippet ang isang simpleng planning agent na naghahati ng layunin sa mga bahaging gawain at bumubuo ng nakaayos na plano:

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

### Planning Agent na may Multi-Agent Orchestration

Sa halimbawang ito, tumatanggap ang isang Semantic Router Agent ng kahilingan ng user (hal., "Kailangan ko ng plano para sa hotel sa biyahe ko.").

Pagkatapos, ang planner ay:

* Tumatanggap ng Plano sa Hotel: Kinukuha ng planner ang mensahe ng user at, batay sa isang system prompt (na kinabibilangan ng mga detalye tungkol sa mga available na agent), bumubuo ng nakaayos na plano sa paglalakbay.
* Naglilista ng mga Agent at Kanilang mga Tool: Naglalaman ang agent registry ng listahan ng mga agent (hal., para sa flight, hotel, pag-upa ng sasakyan, at mga aktibidad) kasama ang mga function o tool na iniaalok ng mga ito.
* Niruruta ang Plano sa mga Kaukulang Agent: Depende sa dami ng mga bahaging gawain, direktang ipinapadala ng planner ang mensahe sa isang nakatalagang agent (para sa mga sitwasyong iisa ang gawain) o nakikipag-ugnayan ito sa pamamagitan ng group chat manager para sa pagtutulungan ng maraming agent.
* Nagbubuod ng Kinalabasan: Panghuli, ibinubuod ng planner ang nabuong plano upang maging malinaw ito.
Ipinapakita ng sumusunod na Python code sample ang mga hakbang na ito:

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

Ang kasunod ay ang output mula sa naunang code; magagamit mo ang nakaayos na output na ito upang iruta sa `assigned_agent` at ibuod ang plano sa paglalakbay para sa end user.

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

Kumpletuhin ang [pag-setup ng Foundry notebook](../00-course-setup/README.md#verify-your-setup), pagkatapos ay patakbuhin ang [planning notebook](./code_samples/07-python-agent-framework.ipynb). Ginagaya ang mga tool nito sa pag-book; hindi kailangan ng mga kredensyal para sa serbisyo sa paglalakbay.

### Paulit-ulit na Pagpaplano

Nangangailangan ang ilang gawain ng palitan ng mga mensahe o muling pagpaplano, kung saan nakaaapekto ang resulta ng isang bahaging gawain sa susunod. Halimbawa, kung may matuklasang hindi inaasahang format ng datos ang agent habang nagbu-book ng mga flight, maaaring kailangan nitong iangkop ang estratehiya bago magpatuloy sa pag-book ng mga hotel.

Bukod dito, maaaring magpasimula ng bahagyang muling pagpaplano ang feedback ng user (hal., kapag nagpasya ang isang tao na mas gusto niya ang mas maagang flight). Tinitiyak ng dynamic at paulit-ulit na pamamaraang ito na naaayon ang panghuling solusyon sa mga limitasyon sa totoong mundo at nagbabagong kagustuhan ng user.

hal. sample code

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

Para sa mas komprehensibong pagpaplano, tingnan ang <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">artikulo sa blog</a> tungkol sa Magnetic One para sa paglutas ng mga masalimuot na gawain.

## Buod

Sa artikulong ito, tiningnan natin ang isang halimbawa kung paano tayo makakagawa ng planner na dynamic na pumipili sa mga tinukoy na available na agent. Hinahati ng output ng Planner ang mga gawain at itinatalaga ang mga ito sa mga agent upang maisagawa. Ipinapalagay na may access ang mga agent sa mga function/tool na kailangan para maisagawa ang gawain. Bukod sa mga agent, maaari kang magsama ng iba pang pattern gaya ng reflection, summarizer, at round robin chat upang higit pang maiangkop ang sistema.

## Mga Karagdagang Mapagkukunan

Magentic One - Isang generalist na multi-agent system para sa paglutas ng mga masalimuot na gawain na nakamit ang kahanga-hangang resulta sa maraming mahihirap na benchmark para sa mga agent. Sanggunian: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Sa implementasyong ito, gumagawa ang orchestrator ng mga planong espesipiko sa gawain at itinatalaga ang mga gawaing ito sa mga available na agent. Bukod sa pagpaplano, gumagamit din ang orchestrator ng mekanismo sa pagsubaybay upang subaybayan ang progreso ng gawain at muling magplano kung kinakailangan.

### May Iba Pa Bang Tanong Tungkol sa Pattern ng Disenyong Pagpaplano?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa AI Agents.

## Nakaraang Aralin

[Pagbuo ng mga Mapagkakatiwalaang AI Agent](../06-building-trustworthy-agents/README.md)

## Susunod na Aralin

[Pattern ng Disenyong Multi-Agent](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->