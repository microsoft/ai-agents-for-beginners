[![Muundo wa Usanifu wa Upangaji](../../../translated_images/sw/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Bofya picha hapo juu ili kutazama video ya somo hili)_

# Usanifu wa Upangaji

## Utangulizi

Somo hili litashughulikia

* Kufafanua lengo kuu lililo wazi na kugawa kazi changamano katika kazi zinazoweza kudhibitiwa.
* Kutumia matokeo yaliyopangwa ili kupata majibu yanayotegemewa zaidi na yanayoweza kusomwa na mashine.
* Kutumia mbinu inayoendeshwa na matukio ili kushughulikia kazi zinazobadilika na ingizo zisizotarajiwa.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaelewa jinsi ya:

* Kutambua na kuweka lengo kuu la wakala wa AI, ili kuhakikisha kuwa anajua wazi kinachopaswa kufikiwa.
* Kugawa kazi changamano katika kazi ndogo zinazoweza kudhibitiwa na kuzipanga kwa mfuatano wenye mantiki.
* Kuwapa mawakala zana zinazofaa (kwa mfano, zana za utafutaji au uchanganuzi wa data), kuamua wakati na jinsi ya kuzitumia, na kushughulikia hali zisizotarajiwa zinazotokea.
* Kutathmini matokeo ya kazi ndogo, kupima utendaji, na kurudia hatua ili kuboresha matokeo ya mwisho.

## Kufafanua Lengo Kuu na Kugawa Kazi

![Kufafanua Malengo na Kazi](../../../translated_images/sw/defining-goals-tasks.d70439e19e37c47a.webp)

Kazi nyingi za ulimwengu halisi ni changamano mno kutekelezwa kwa hatua moja. Wakala wa AI anahitaji lengo fupi la kuongoza upangaji na hatua zake. Kwa mfano, fikiria lengo hili:

    "Generate a 3-day travel itinerary."

Ingawa ni rahisi kulieleza, bado linahitaji kuboreshwa. Kadiri lengo linavyokuwa wazi zaidi, ndivyo wakala (na washirika wowote wa kibinadamu) wanavyoweza kulenga kufikia matokeo yanayofaa, kama vile kuunda ratiba ya kina ya safari yenye chaguo za safari za ndege, mapendekezo ya hoteli na mapendekezo ya shughuli.

### Kugawa Kazi

Kazi kubwa au tata huwa rahisi zaidi kudhibitiwa zinapogawanywa katika kazi ndogo zenye malengo mahususi.
Kwa mfano wa ratiba ya safari, unaweza kugawa lengo katika sehemu zifuatazo:

* Kuweka Nafasi ya Safari ya Ndege
* Kuweka Nafasi ya Hoteli
* Kukodisha Gari
* Kubinafsisha

Kisha kila kazi ndogo inaweza kushughulikiwa na mawakala au michakato mahususi. Wakala mmoja anaweza kujikita katika kutafuta ofa bora za safari za ndege, mwingine akashughulikia uwekaji nafasi wa hoteli, na kadhalika. Kisha wakala mratibu au “wa hatua zinazofuata” anaweza kukusanya matokeo haya na kuyaunganisha katika ratiba moja kamili ya safari kwa mtumiaji wa mwisho.

Mbinu hii ya moduli pia huruhusu maboresho ya hatua kwa hatua. Kwa mfano, unaweza kuongeza mawakala mahususi wa Mapendekezo ya Chakula au Mapendekezo ya Shughuli za Eneo Husika na kuboresha ratiba ya safari kadiri muda unavyopita.

### Matokeo yaliyopangwa

Miundo Mikubwa ya Lugha (LLM) inaweza kutoa matokeo yaliyopangwa (kwa mfano, JSON) ambayo ni rahisi zaidi kwa mawakala au huduma za hatua zinazofuata kuchanganua na kuchakata. Hili ni muhimu hasa katika muktadha wa mawakala wengi, ambapo tunaweza kutekeleza kazi hizi baada ya kupokea matokeo ya upangaji.

Kijisehemu kifuatacho cha Python kinaonyesha wakala rahisi wa upangaji akigawa lengo katika kazi ndogo na kutoa mpango uliopangwa:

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

### Wakala wa Upangaji wenye Uratibu wa Mawakala Wengi

Katika mfano huu, Semantic Router Agent hupokea ombi la mtumiaji (kwa mfano, “Nahitaji mpango wa hoteli kwa safari yangu.”).

Kisha mpangaji:

* Hupokea Mpango wa Hoteli: Mpangaji huchukua ujumbe wa mtumiaji na, kwa kutegemea kidokezo cha mfumo (kinachojumuisha maelezo kuhusu mawakala wanaopatikana), hutengeneza mpango wa safari uliopangwa.
* Huorodhesha Mawakala na Zana Zao: Sajili ya mawakala ina orodha ya mawakala (kwa mfano, wa safari za ndege, hoteli, ukodishaji magari na shughuli) pamoja na vitendaji au zana wanazotoa.
* Huelekeza Mpango kwa Mawakala Husika: Kulingana na idadi ya kazi ndogo, mpangaji hutuma ujumbe moja kwa moja kwa wakala mahususi (kwa hali zenye kazi moja) au huratibu kupitia msimamizi wa gumzo la kikundi ili kuwezesha ushirikiano wa mawakala wengi.
* Hufupisha Matokeo: Mwishowe, mpangaji hufupisha mpango uliotengenezwa ili uwe wazi.
Sampuli ifuatayo ya msimbo wa Python inaonyesha hatua hizi:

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

Kinachofuata ni matokeo ya msimbo uliotangulia; kisha unaweza kutumia matokeo haya yaliyopangwa kuelekeza kwa `assigned_agent` na kufupisha mpango wa safari kwa mtumiaji wa mwisho.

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

Kamilisha [usanidi wa daftari la Foundry](../00-course-setup/README.md#verify-your-setup), kisha endesha [daftari la upangaji](./code_samples/07-python-agent-framework.ipynb). Zana zake za kuweka nafasi zimeigwa; huhitaji vitambulisho vya huduma za usafiri.

### Upangaji wa Kurudia

Baadhi ya kazi huhitaji mawasiliano ya kwenda na kurudi au upangaji upya, ambapo matokeo ya kazi ndogo moja huathiri inayofuata. Kwa mfano, wakala akigundua umbizo la data lisilotarajiwa wakati wa kuweka nafasi ya safari za ndege, huenda akahitaji kurekebisha mkakati wake kabla ya kuendelea na uwekaji nafasi wa hoteli.

Zaidi ya hayo, maoni ya mtumiaji (kwa mfano, mtu kuamua kuwa anapendelea safari ya ndege ya mapema zaidi) yanaweza kusababisha upangaji upya wa sehemu fulani. Mbinu hii inayobadilika na ya kurudia huhakikisha kuwa suluhisho la mwisho linazingatia vikwazo vya ulimwengu halisi na mapendeleo ya mtumiaji yanayobadilika.

kwa mfano, msimbo wa sampuli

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

Kwa upangaji wa kina zaidi, angalia <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">chapisho la blogu</a> kuhusu kutatua kazi changamano.

## Muhtasari

Katika makala haya tumeangalia mfano wa jinsi tunavyoweza kuunda mpangaji anayeweza kuchagua kwa nguvu mawakala waliobainishwa wanaopatikana. Matokeo ya Mpangaji hugawa kazi na kuwapa mawakala ili waweze kutekelezwa. Inadhaniwa kuwa mawakala wanaweza kufikia vitendaji/zana zinazohitajika kutekeleza kazi hiyo. Pamoja na mawakala, unaweza kujumuisha mifumo mingine kama vile tafakari, ufupishaji na gumzo la mzunguko ili kubinafsisha zaidi.

## Nyenzo za Ziada

Magentic One - Mfumo wa jumla wa mawakala wengi wa kutatua kazi changamano ambao umepata matokeo ya kuvutia katika viwango kadhaa vya majaribio vyenye changamoto kwa mawakala. Rejeleo: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Katika utekelezaji huu, mratibu huunda mipango mahususi ya kazi na kukabidhi kazi hizo kwa mawakala wanaopatikana. Mbali na kupanga, mratibu pia hutumia utaratibu wa ufuatiliaji ili kufuatilia maendeleo ya kazi na kupanga upya inapohitajika.

### Una Maswali Zaidi Kuhusu Muundo wa Usanifu wa Upangaji?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya saa za ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Somo Lililotangulia

[Kujenga Mawakala wa AI Wanaotegemewa](../06-building-trustworthy-agents/README.md)

## Somo Linalofuata

[Muundo wa Usanifu wa Mawakala Wengi](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->