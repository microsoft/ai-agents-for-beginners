[![Vzorec načrtovanja](../../../translated_images/sl/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Načrtovanje

## Uvod

V tej lekciji bomo obravnavali

* Določitev jasnega splošnega cilja in razdelitev zapletene naloge na obvladljive naloge.
* Uporabo strukturiranega izhoda za zanesljivejše in strojno berljive odgovore.
* Uporabo pristopa, ki temelji na dogodkih, za obravnavo dinamičnih nalog in nepričakovanih vhodnih podatkov.

## Cilji učenja

Po zaključku te lekcije boste razumeli naslednje:

* Določiti in zastaviti splošni cilj za agenta UI, da bo jasno vedel, kaj mora doseči.
* Razčleniti zapleteno nalogo na obvladljive podnaloge in jih razvrstiti v logično zaporedje.
* Opremiti agente z ustreznimi orodji (npr. orodji za iskanje ali analizo podatkov), se odločiti, kdaj in kako jih uporabiti ter obravnavati nepričakovane okoliščine.
* Oceniti rezultate podnalog, izmeriti uspešnost in ponavljati dejanja, da izboljšate končni rezultat.

## Določanje splošnega cilja in razčlenitev naloge

![Določanje ciljev in nalog](../../../translated_images/sl/defining-goals-tasks.d70439e19e37c47a.webp)

Večina nalog iz resničnega sveta je preveč zapletenih, da bi jih lahko opravili v enem koraku. Agent UI potrebuje jedrnat cilj, ki usmerja njegovo načrtovanje in dejanja. Oglejmo si na primer cilj:

    "Generate a 3-day travel itinerary."

Čeprav ga je preprosto izraziti, ga je treba še izpopolniti. Bolj ko je cilj jasen, bolje se lahko agent (in vsi človeški sodelavci) osredotočijo na doseganje ustreznega rezultata, na primer na pripravo izčrpnega načrta poti z možnostmi letov, priporočili hotelov in predlogi dejavnosti.

### Razčlenitev nalog

Obsežne ali zapletene naloge postanejo lažje obvladljive, če jih razdelimo na manjše podnaloge, usmerjene k cilju.
Pri primeru načrta potovanja bi lahko cilj razčlenili na:

* Rezervacija leta
* Rezervacija hotela
* Najem avtomobila
* Prilagoditev osebnim željam

Vsako podnalogo lahko nato opravijo namenski agenti ali procesi. En agent se lahko specializira za iskanje najugodnejših letov, drugi se osredotoči na rezervacije hotelov in tako naprej. Koordinacijski ali »nadaljnji« agent lahko te rezultate nato združi v skladen načrt poti za končnega uporabnika.

Ta modularni pristop omogoča tudi postopne izboljšave. Dodate lahko na primer specializirane agente za priporočila restavracij ali predloge lokalnih dejavnosti ter načrt poti sčasoma izpopolnjujete.

### Strukturirani izhod

Veliki jezikovni modeli (LLM-ji) lahko ustvarijo strukturiran izhod (npr. JSON) ki ga nadaljnji agenti ali storitve lažje razčlenijo in obdelajo. To je še posebej uporabno v okolju z več agenti, kjer lahko te naloge izvedemo po prejemu izhoda načrtovanja.

Naslednji izsek kode Python prikazuje preprost načrtovalni agent, ki cilj razčleni na podnaloge in ustvari strukturiran načrt:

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

### Načrtovalni agent z orkestracijo več agentov

V tem primeru agent Semantic Router prejme uporabniško zahtevo (npr. »Za svoje potovanje potrebujem načrt za hotel.«).

Načrtovalnik nato:

* Prejme načrt za hotel: Načrtovalnik sprejme uporabnikovo sporočilo in na podlagi sistemskega poziva (vključno s podatki o razpoložljivih agentih)ustvari strukturiran načrt potovanja.
* Navede agente in njihova orodja: Register agentov vsebuje seznam agentov (npr. za lete, hotele, najem avtomobilov in dejavnosti) ter funkcije ali orodja, ki jih ponujajo.
* Načrt posreduje ustreznim agentom: Glede na število podnalog načrtovalnik sporočilo pošlje neposredno namenskem agentu (v primeru ene naloge) ali pa koordinira prek upravitelja skupinskega klepeta za sodelovanje več agentov.
* Povzame rezultat: Na koncu načrtovalnik zaradi jasnosti povzame ustvarjeni načrt.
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

Sledi izhod prejšnje kode; ta strukturirani izhod lahko nato uporabite za usmerjanje k `assigned_agent` in povzemanje načrta potovanja za končnega uporabnika.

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

Dokončajte [nastavitev zvezka Foundry](../00-course-setup/README.md#verify-your-setup), nato zaženite [zvezek za načrtovanje](./code_samples/07-python-agent-framework.ipynb). Orodja za rezervacije so simulirana, zato poverilnice za potovalne storitve niso potrebne.

### Iterativno načrtovanje

Nekatere naloge zahtevajo večkratno izmenjavo ali ponovno načrtovanje, pri čemer rezultat ene podnaloge vpliva na naslednjo. Če agent na primer med rezervacijo letov odkrije nepričakovano obliko podatkov, bo morda moral prilagoditi strategijo, preden nadaljuje z rezervacijo hotelov.

Poleg tega lahko povratne informacije uporabnika (npr. ko se človek odloči, da mu bolj ustreza zgodnejši let) sprožijo delno ponovno načrtovanje. Ta dinamični, iterativni pristop zagotavlja, da je končna rešitev skladna z omejitvami resničnega sveta in spreminjajočimi se željami uporabnika.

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

Za celovitejše načrtovanje si oglejte Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">objavo v spletnem dnevniku</a> za reševanje zapletenih nalog.

## Povzetek

V tem članku smo si ogledali primer, kako lahko ustvarimo načrtovalnik, ki dinamično izbira razpoložljive določene agente. Izhod načrtovalnika razčleni naloge in dodeli agente, da jih lahko izvedejo. Predpostavlja se, da imajo agenti dostop do funkcij/in orodij, potrebnih za izvedbo naloge. Poleg agentov lahko vključite tudi druge vzorce, kot so refleksija, povzemanje in krožni klepet, da rešitev še dodatno prilagodite.

## Dodatni viri

Magentic One – splošnonamenski sistem z več agenti za reševanje zapletenih nalog, ki je dosegel izjemne rezultate na več zahtevnih primerjalnih preizkusih agentov. Referenca: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. V tej izvedbi orkestrator ustvari načrte, prilagojene posameznim nalogam, in jih dodeli razpoložljivim agentom. Poleg načrtovanja orkestrator uporablja tudi mehanizem za sledenje, s katerim spremlja napredek naloge in po potrebi znova načrtuje.

### Imate še vprašanja o vzorcu načrtovanja?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ter spoznajte druge udeležence, udeležite se uradnih ur in pridobite odgovore na vprašanja o agentih UI.

## Prejšnja lekcija

[Gradnja zaupanja vrednih agentov UI](../06-building-trustworthy-agents/README.md)

## Naslednja lekcija

[Vzorec zasnove z več agenti](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->