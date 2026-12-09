[![Planeerimise disainimuster](../../../translated_images/et/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

# Planeerimise disain

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

* Selge üldise eesmärgi määratlemine ja keeruka ülesande jagamine hallatavateks ülesanneteks.
* Struktureeritud väljundi kasutamine töökindlamate ja masinloetavate vastuste saamiseks.
* Sündmustepõhise lähenemise rakendamine dünaamiliste ülesannete ja ootamatu sisendi käsitlemiseks.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

* Määratleda tehisintellekti agendi üldise eesmärgi ja selle seada, tagades, et agent teab selgelt, mida tuleb saavutada.
* Jaotada keeruka ülesande hallatavateks alamülesanneteks ja korraldada need loogilisse järjekorda.
* Varustada agendid sobivate tööriistadega (nt otsingutööriistad või andmeanalüütika tööriistad), otsustada, millal ja kuidas neid kasutatakse, ning lahendada tekkivaid ootamatuid olukordi.
* Hinnata alamülesannete tulemusi, mõõta jõudlust ja korrata tegevusi lõpliku väljundi täiustamiseks.

## Üldise eesmärgi määratlemine ja ülesande osadeks jaotamine

![Eesmärkide ja ülesannete määratlemine](../../../translated_images/et/defining-goals-tasks.d70439e19e37c47a.webp)

Enamik päriselulisi ülesandeid on liiga keerukad, et neid ühe sammuga lahendada. Tehisintellekti agent vajab planeerimise ja tegevuse suunamiseks lühidat eesmärki. Vaatleme näiteks järgmist eesmärki:

    "Generate a 3-day travel itinerary."

Ehkki seda on lihtne sõnastada, vajab see siiski täpsustamist. Mida selgem on eesmärk, seda paremini saavad agent (ja võimalikud inimkaastöötajad) keskenduda õige tulemuse saavutamisele, näiteks põhjaliku reisikava koostamisele, mis sisaldab lennuvariante, hotellisoovitusi ja tegevusettepanekuid.

### Ülesande osadeks jaotamine

Suured või keerukad ülesanded muutuvad hallatavamaks, kui need jagada väiksemateks, eesmärgipõhisteks alamülesanneteks.
Reisikava näite puhul võiks eesmärgi jaotada järgmiselt:

* Lennupiletite broneerimine
* Hotelli broneerimine
* Autorent
* Isikupärastamine

Seejärel saab iga alamülesande lahendada selleks määratud agent või protsess. Üks agent võib spetsialiseeruda parimate lennupakkumiste otsimisele, teine keskenduda hotellide broneerimisele jne. Koordineeriv ehk „järgmise etapi” agent saab seejärel tulemused kokku panna ühtseks reisikavaks, mis esitatakse lõppkasutajale.

See modulaarne lähenemine võimaldab ka järk-järgult täiustada. Näiteks võite lisada toidusoovitustele või kohalike tegevuste soovitustele spetsialiseerunud agente ning reisikava aja jooksul täiustada.

### Struktureeritud väljund

Suured keelemudelid (LLM-id) saavad genereerida struktureeritud väljundit (nt JSON), mida järgmise etapi agendid või teenused saavad hõlpsamini parsida ja töödelda. See on eriti kasulik mitme agendiga keskkonnas, kus saame pärast planeerimisväljundi saamist nende ülesannetega edasi tegeleda.

Järgmine Pythoni koodinäide demonstreerib lihtsat planeerimisagenti, mis jaotab eesmärgi alamülesanneteks ja genereerib struktureeritud plaani:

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

### Planeerimisagent mitme agendi orkestreerimisega

Selles näites saab semantilise ruuteri agent kasutajalt päringu (nt „Vajan oma reisiks hotelli plaani.”).

Seejärel planeerija:

* Võtab vastu hotelliplaani: planeerija kasutab kasutaja sõnumit ja loob süsteemiviiba (mis sisaldab teavet saadaolevate agentide kohta) alusel struktureeritud reisiplaani.
* Loetleb agendid ja nende tööriistad: agentide register sisaldab agentide loendit (nt lendude, hotellide, autorendi ja tegevuste jaoks) koos nende pakutavate funktsioonide või tööriistadega.
* Suunab plaani vastavatele agentidele: olenevalt alamülesannete arvust saadab planeerija sõnumi kas otse spetsiaalsele agendile (ühe ülesandega stsenaariumide puhul) või koordineerib mitme agendi koostööd grupivestluse halduri kaudu.
* Võtab tulemuse kokku: lõpuks võtab planeerija loodud plaani selguse huvides kokku.
Järgmine Pythoni koodinäide illustreerib neid samme:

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

Järgnevalt on esitatud eelmise koodi väljund; seejärel saate kasutada seda struktureeritud väljundit, et suunata see `assigned_agent` juurde ja teha reisiplaan lõppkasutajale kokkuvõtlikult teatavaks.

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

Viige lõpule [Foundry märkmiku seadistamine](../00-course-setup/README.md#verify-your-setup) ja käivitage seejärel [planeerimise märkmik](./code_samples/07-python-agent-framework.ipynb). Selle broneerimistööriistad on simuleeritud; reisiteenuse mandaatandmeid pole vaja.

### Iteratiivne planeerimine

Mõned ülesanded nõuavad edasi-tagasi suhtlust või ümberplaneerimist, mille puhul ühe alamülesande tulemus mõjutab järgmist. Näiteks kui agent avastab lennupiletite broneerimisel ootamatu andmevormingu, võib tal olla vaja strateegiat kohandada enne hotellide broneerimisega jätkamist.

Lisaks võib kasutaja tagasiside (nt inimese otsus, et ta eelistab varasemat lendu) käivitada osalise ümberplaneerimise. Selline dünaamiline ja iteratiivne lähenemine tagab, et lõplik lahendus vastab päriselu piirangutele ja kasutaja muutuvatele eelistustele.

nt koodinäide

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

Põhjalikumaks planeerimiseks vaadake Magnetic One’i <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogipostitust</a> keerukate ülesannete lahendamise kohta.

## Kokkuvõte

Selles artiklis käsitlesime näidet sellest, kuidas luua planeerija, mis saab dünaamiliselt valida määratletud saadaolevaid agente. Planeerija väljund jaotab ülesanded osadeks ja määrab neile agendid, et neid saaks täita. Eeldatakse, et agentidel on juurdepääs ülesande täitmiseks vajalikele funktsioonidele/tööriistadele. Lisaks agentidele saate edasiseks kohandamiseks kaasata ka muid mustreid, nagu refleksioon, kokkuvõtte koostamine ja ringvestlus.

## Täiendavad ressursid

Magentic One – üldotstarbeline mitme agendiga süsteem keerukate ülesannete lahendamiseks, mis on saavutanud muljetavaldavaid tulemusi mitmel keerukal agentide võimekuse etalonil. Viide: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Selles teostuses loob orkestreerija ülesandepõhised plaanid ja delegeerib ülesanded saadaolevatele agentidele. Lisaks planeerimisele kasutab orkestreerija ka jälgimismehhanismi, et jälgida ülesande edenemist ja vajaduse korral plaane ümber teha.

### Kas teil on planeerimise disainimustri kohta veel küsimusi?

Liituge [Microsoft Foundry Discordi serveriga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide küsimustele.

## Eelmine õppetund

[Usaldusväärsete tehisintellekti agentide loomine](../06-building-trustworthy-agents/README.md)

## Järgmine õppetund

[Mitme agendi disainimuster](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->