[![Planeerimise kujundusmuster](../../../translated_images/et/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot)_

# Planeerimise kavandamine

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

* Selge üldeesmärgi määratlemine ja keeruka ülesande jagamine hallatavateks ülesanneteks.
* Struktureeritud väljundi kasutamine usaldusväärsemate ja masinloetavate vastuste saamiseks.
* Sündmustepõhise lähenemisviisi rakendamine dünaamiliste ülesannete ja ootamatute sisendite käsitlemiseks.

## Õpieesmärgid

Pärast selle õppetunni läbimist mõistate järgmist:

* Määratleda ja seada tehisintellekti agendile üldeesmärk, et see teaks selgelt, mida on vaja saavutada.
* Jagada keerukas ülesanne hallatavateks alamülesanneteks ja korraldada need loogilisse järjestusse.
* Varustada agendid õigete tööriistadega (nt otsingutööriistade või andmeanalüüsi tööriistadega), otsustada, millal ja kuidas neid kasutada, ning tulla toime tekkivate ootamatute olukordadega.
* Hinnata alamülesannete tulemusi, mõõta jõudlust ja tegevusi korrata, et lõpptulemust parandada.

## Üldeesmärgi määratlemine ja ülesande osadeks jaotamine

![Eesmärkide ja ülesannete määratlemine](../../../translated_images/et/defining-goals-tasks.d70439e19e37c47a.webp)

Enamik päriselus ette tulevaid ülesandeid on liiga keerukad, et neid ühe sammuga lahendada. Tehisintellekti agent vajab lühikest eesmärki, mis suunaks tema planeerimist ja tegevust. Mõelge näiteks järgmisele eesmärgile:

    "Generate a 3-day travel itinerary."

Ehkki eesmärki on lihtne sõnastada, vajab see siiski täpsustamist. Mida selgem on eesmärk, seda paremini saavad (agent ja kõik inimkaasautorid) keskenduda õige tulemuse saavutamisele, näiteks koostada põhjalik reisikava, mis sisaldab lennuvõimalusi, hotellisoovitusi ja tegevusettepanekuid.

### Ülesande osadeks jaotamine

Suured või keerukad ülesanded muutuvad hõlpsamini hallatavaks, kui need jagada väiksemateks eesmärgipärasteks alamülesanneteks.
Reisikava näite puhul võiks eesmärgi jagada järgmisteks osadeks:

* Lennupiletite broneerimine
* Hotelli broneerimine
* Autorent
* Isikupärastamine

Seejärel saavad iga alamülesandega tegeleda spetsiaalsed agendid või protsessid. Üks agent võib keskenduda parimate lennupakkumiste otsimisele, teine hotellide broneerimisele jne. Koordineeriv ehk „järgnev“ agent saab tulemused kokku panna ühtseks reisikavaks, mis edastatakse lõppkasutajale.

Selline modulaarne lähenemisviis võimaldab ka järk-järgulisi täiustusi. Näiteks võiksite lisada toidusoovitustele või kohalikele tegevustele spetsialiseerunud agente ja reisikava aja jooksul täiustada.

### Struktureeritud väljund

Suured keelemudelid (LLM-id) suudavad luua struktureeritud väljundi (nt JSON-i) mida järgnevad agendid või teenused saavad hõlpsamini parsida ja töödelda. See on eriti kasulik mitmeagendilises kontekstis, kus saame planeerimisväljundi saamise järel need ülesanded käivitada.

Järgmine Pythoni koodinäide demonstreerib lihtsat planeerimisagenti, mis jaotab eesmärgi alamülesanneteks ja koostab struktureeritud plaani:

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

### Mitmeagendilise orkestreerimisega planeerimisagent

Selles näites saab semantilise ruuteri agent kasutajalt päringu (nt „Mul on vaja reisi jaoks hotelliplaani.“).

Seejärel planeerija:

* Võtab vastu hotelliplaani: planeerija võtab kasutaja sõnumi ja koostab süsteemiviiba põhjal ((sh saadaolevate agentide üksikasjad)), struktureeritud reisiplaani.
* Loetleb agendid ja nende tööriistad: agentide register sisaldab agentide loendit (nt lennu-, hotelli-, autorendi- ja tegevusagentide) ning nende pakutavaid funktsioone või tööriistu.
* Suunab plaani vastavatele agentidele: olenevalt alamülesannete arvust saadab planeerija sõnumi kas otse spetsialiseeritud agendile (ühe ülesandega olukordades) või koordineerib mitmeagendilist koostööd grupivestluse halduri kaudu.
* Teeb tulemusest kokkuvõtte: lõpuks teeb planeerija loodud plaanist selguse huvides kokkuvõtte.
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

Järgnevalt on eelmise koodi väljund; seejärel saate seda struktureeritud väljundit kasutada suunamiseks `assigned_agent` ja reisiplaani lõppkasutajale kokkuvõtmiseks.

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

Viige lõpule [Foundry märkmiku seadistus](../00-course-setup/README.md#verify-your-setup), seejärel käivitage [planeerimismärkmik](./code_samples/07-python-agent-framework.ipynb). Selle broneerimistööriistad on simuleeritud; reisiteenuse kasutamise mandaate pole vaja.

### Iteratiivne planeerimine

Mõned ülesanded nõuavad edasi-tagasi suhtlust või uuesti planeerimist, kus ühe alamülesande tulemus mõjutab järgmist. Näiteks kui agent avastab lennupiletite broneerimisel ootamatu andmevormingu, võib ta enne hotellibroneeringutega jätkamist oma strateegiat kohandada.

Lisaks võib kasutaja tagasiside (nt kui inimene otsustab, et eelistab varasemat lendu) käivitada osalise ümberplaneerimise. Selline dünaamiline ja iteratiivne lähenemisviis tagab, et lõplik lahendus vastab tegeliku elu piirangutele ja muutuvatele kasutajaeelistustele.

nt näidiskood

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

Põhjalikuma planeerimise kohta vaadake Magnetic One'i <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogipostitust</a> , mis käsitleb keerukate ülesannete lahendamist.

## Kokkuvõte

Selles artiklis vaatlesime näidet, kuidas luua planeerija, mis saab dünaamiliselt valida määratletud saadaolevaid agente. Planeerija väljund jaotab ülesanded osadeks ja määrab agendid nende täitmiseks. Eeldatakse, et agentidel on juurdepääs funktsioonidele/tööriistadele, mida ülesande täitmiseks vaja läheb. Lisaks agentidele saate edasiseks kohandamiseks kasutada ka muid mustreid, näiteks refleksiooni, kokkuvõtjat ja ringvestlust.

## Lisaressursid

Magentic One – üldotstarbeline mitmeagendisüsteem keerukate ülesannete lahendamiseks, mis on saavutanud muljetavaldavaid tulemusi mitmel keerukal agentide võrdlustestil. Viide: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Selles teostuses koostab orkestreerija ülesandepõhised plaanid ja delegeerib ülesanded saadaolevatele agentidele. Lisaks planeerimisele kasutab orkestreerija ülesande edenemise jälgimiseks seiremehhanismi ja koostab vajaduse korral uue plaani.

### Kas teil on planeerimise kujundusmustri kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) , et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide kohta käivatele küsimustele.

## Eelmine õppetund

[Usaldusväärsete tehisintellekti agentide loomine](../06-building-trustworthy-agents/README.md)

## Järgmine õppetund

[Mitmeagendiline kujundusmuster](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->