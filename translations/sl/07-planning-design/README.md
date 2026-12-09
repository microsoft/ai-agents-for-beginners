[![Vzorec zasnove načrtovanja](../../../translated_images/sl/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Zasnova načrtovanja

## Uvod

Ta lekcija obravnava

* Opredelitev jasnega splošnega cilja in razčlenitev zapletene naloge na obvladljive naloge.
* Izkoriščanje strukturiranega izhoda za zanesljivejše in strojno berljive odgovore.
* Uporabo pristopa, ki temelji na dogodkih, za obravnavo dinamičnih nalog in nepričakovanih vhodnih podatkov.

## Učni cilji

Po zaključku te lekcije boste razumeli:

* Kako prepoznati in določiti splošni cilj agenta umetne inteligence ter zagotoviti, da jasno ve, kaj mora doseči.
* Kako razčleniti zapleteno nalogo na obvladljive podnaloge in jih razvrstiti v logično zaporedje.
* Kako agente opremiti z ustreznimi orodji (npr. orodji za iskanje ali analizo podatkov), določiti, kdaj in kako se uporabljajo, ter obravnavati nepričakovane situacije.
* Kako ovrednotiti rezultate podnalog, izmeriti zmogljivost in ponavljati dejanja za izboljšanje končnega izhoda.

## Opredelitev splošnega cilja in razčlenitev naloge

![Opredelitev ciljev in nalog](../../../translated_images/sl/defining-goals-tasks.d70439e19e37c47a.webp)

Večina nalog iz resničnega sveta je preveč zapletenih, da bi jih lahko opravili v enem koraku. Agent umetne inteligence potrebuje jedrnat cilj, ki usmerja njegovo načrtovanje in dejanja. Za primer si oglejmo cilj:

    "Generate a 3-day travel itinerary."

Čeprav ga je preprosto izraziti, ga je treba še izpopolniti. Jasnejši ko je cilj, bolje se lahko agent (in vsi človeški sodelavci) osredotoči na doseganje ustreznega rezultata, na primer na pripravo celovitega načrta potovanja z možnostmi letov, priporočili za hotele in predlogi dejavnosti.

### Razčlenitev naloge

Velike ali zapletene naloge postanejo obvladljivejše, če jih razdelimo na manjše podnaloge, usmerjene k cilju.
Pri primeru načrta potovanja lahko cilj razčlenite na:

* Rezervacija leta
* Rezervacija hotela
* Najem avtomobila
* Prilagoditev posamezniku

Vsako podnalogo lahko nato obravnavajo namenski agenti ali procesi. En agent se lahko specializira za iskanje najboljših ponudb letov, drugi se osredotoči na hotelske rezervacije in tako naprej. Koordinacijski agent ali agent »v naslednji fazi« lahko nato združi te rezultate v skladen načrt potovanja za končnega uporabnika.

Ta modularni pristop omogoča tudi postopne izboljšave. Dodate lahko na primer specializirane agente za priporočila restavracij ali predloge lokalnih dejavnosti ter sčasoma izpopolnjujete načrt potovanja.

### Strukturirani izhod

Veliki jezikovni modeli (LLM) lahko ustvarijo strukturiran izhod (npr. JSON), ki ga lahko nadaljnji agenti ali storitve lažje razčlenijo in obdelajo. To je še posebej uporabno v kontekstu več agentov, kjer lahko te naloge izvedemo po prejemu izhoda načrtovanja.

Naslednji delček kode Python prikazuje preprostega agenta za načrtovanje, ki cilj razčleni na podnaloge in ustvari strukturiran načrt:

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

### Agent za načrtovanje z orkestracijo več agentov

V tem primeru agent usmerjevalnika Semantic Router prejme uporabniško zahtevo (npr. »Potrebujem načrt za hotel za svoje potovanje.«).

Načrtovalnik nato:

* Prejme načrt za hotel: Načrtovalnik prevzame uporabnikovo sporočilo in na podlagi sistemskega poziva (vključno s podrobnostmi o razpoložljivih agentih) ustvari strukturiran načrt potovanja.
* Navede agente in njihova orodja: Register agentov vsebuje seznam agentov (npr. za lete, hotele, najem avtomobilov in dejavnosti) ter funkcije ali orodja, ki jih ponujajo.
* Usmeri načrt k ustreznim agentom: Glede na število podnalog načrtovalnik sporočilo pošlje neposredno namenskem agentu (v primeru ene naloge) ali pa koordinira prek upravitelja skupinskega klepeta za sodelovanje več agentov.
* Povzame rezultat: Na koncu načrtovalnik povzame ustvarjeni načrt, da je jasnejši.
Naslednji vzorec kode Python prikazuje te korake:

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

Sledi izhod prejšnje kode. Ta strukturirani izhod lahko nato uporabite za usmerjanje k `assigned_agent` in povzemanje načrta potovanja za končnega uporabnika.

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

Dokončajte [nastavitev zvezka Foundry](../00-course-setup/README.md#verify-your-setup), nato zaženite [zvezek za načrtovanje](./code_samples/07-python-agent-framework.ipynb). Njegova orodja za rezervacije so simulirana; poverilnice za potovalne storitve niso potrebne.

### Iterativno načrtovanje

Nekatere naloge zahtevajo izmenjavo sporočil ali ponovno načrtovanje, pri čemer rezultat ene podnaloge vpliva na naslednjo. Če agent na primer med rezervacijo letov odkrije nepričakovan format podatkov, bo morda moral prilagoditi svojo strategijo, preden nadaljuje z rezervacijo hotelov.

Poleg tega lahko povratne informacije uporabnika (npr. če se človek odloči, da ima raje zgodnejši let) sprožijo delno ponovno načrtovanje. Ta dinamični, iterativni pristop zagotavlja, da je končna rešitev usklajena z omejitvami resničnega sveta in spreminjajočimi se željami uporabnika.

npr. vzorčna koda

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

Za celovitejše načrtovanje si oglejte <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">objavo v spletnem dnevniku</a> o sistemu Magnetic One za reševanje zapletenih nalog.

## Povzetek

V tem članku smo si ogledali primer ustvarjanja načrtovalnika, ki lahko dinamično izbere določene razpoložljive agente. Izhod načrtovalnika razčleni naloge in dodeli agente, da jih lahko izvedejo. Predpostavlja se, da imajo agenti dostop do funkcij/orodij, potrebnih za izvedbo naloge. Poleg agentov lahko vključite tudi druge vzorce, kot so refleksija, povzemalnik in krožni klepet, da še dodatno prilagodite rešitev.

## Dodatni viri

Magentic One – splošnonamenski sistem z več agenti za reševanje zapletenih nalog, ki je dosegel izjemne rezultate na več zahtevnih primerjalnih preizkusih za agentske sisteme. Referenca: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. V tej izvedbi orkestrator ustvari načrte za posamezne naloge in jih dodeli razpoložljivim agentom. Poleg načrtovanja orkestrator uporablja tudi mehanizem za sledenje, s katerim spremlja napredek naloge in po potrebi znova načrtuje.

### Imate še vprašanja o vzorcu zasnove načrtovanja?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer boste spoznali druge učence, se udeležili ur za vprašanja in odgovore ter dobili odgovore na vprašanja o agentih umetne inteligence.

## Prejšnja lekcija

[Ustvarjanje zaupanja vrednih agentov umetne inteligence](../06-building-trustworthy-agents/README.md)

## Naslednja lekcija

[Vzorec zasnove več agentov](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->