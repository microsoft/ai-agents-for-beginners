[![Obrazac za planiranje dizajna](../../../translated_images/hr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

# Planiranje dizajna

## Uvod

Ova će lekcija obraditi

* Definiranje jasnog općeg cilja i podjela složenog zadatka na zadatke kojima se može upravljati.
* Korištenje strukturiranog izlaza za pouzdanije i strojno čitljive odgovore.
* Primjena pristupa vođenog događajima za obradu dinamičnih zadataka i neočekivanih ulaza.

## Ciljevi učenja

Nakon završetka ove lekcije razumjet ćete kako:

* Prepoznati i postaviti opći cilj AI agenta kako bi jasno znao što treba postići.
* Razložiti složen zadatak na podzadatke kojima se može upravljati i organizirati ih u logičan slijed.
* Opremljati agente odgovarajućim alatima (npr. alatima za pretraživanje ili analizu podataka), odlučiti kada ih i kako koristiti te rješavati neočekivane situacije koje se pojave.
* Procijeniti rezultate podzadataka, izmjeriti učinkovitost i ponavljati radnje kako bi se poboljšao konačni rezultat.

## Definiranje općeg cilja i raščlanjivanje zadatka

![Definiranje ciljeva i zadataka](../../../translated_images/hr/defining-goals-tasks.d70439e19e37c47a.webp)

Većina zadataka iz stvarnog svijeta previše je složena da bi se riješila u jednom koraku. AI agentu potreban je sažet cilj koji će usmjeravati njegovo planiranje i djelovanje. Razmotrite, primjerice, cilj:

    "Generate a 3-day travel itinerary."

Iako ga je jednostavno navesti, i dalje ga treba doraditi. Što je cilj jasniji, to se agent (i svi ljudski suradnici) mogu bolje usredotočiti na postizanje željenog rezultata, primjerice izradu sveobuhvatnog plana putovanja s mogućnostima letova, preporukama hotela i prijedlozima aktivnosti.

### Razlaganje zadataka

Veliki ili složeni zadaci postaju lakši za rješavanje kada se podijele na manje podzadatke usmjerene na cilj.
Primjerice, cilj izrade plana putovanja možete razložiti na sljedeće podzadatke:

* Rezervacija leta
* Rezervacija hotela
* Najam automobila
* Personalizacija

Svaki podzadatak zatim mogu obaviti namjenski agenti ili procesi. Jedan agent mogao bi se specijalizirati za traženje najpovoljnijih letova, drugi bi se usredotočio na rezervacije hotela i tako dalje. Agent koordinator ili „nizvodni” agent zatim može objediniti te rezultate u jedinstven plan putovanja za krajnjeg korisnika.

Ovaj modularni pristup omogućuje i postupna poboljšanja. Primjerice, možete dodati specijalizirane agente za preporuke restorana ili prijedloge lokalnih aktivnosti te s vremenom doraditi plan putovanja.

### Strukturirani izlaz

Veliki jezični modeli (LLM-ovi) mogu generirati strukturirani izlaz (npr. JSON) koji nizvodni agenti ili usluge mogu lakše raščlaniti i obraditi. To je osobito korisno u kontekstu više agenata, gdje možemo pokrenuti te zadatke nakon što primimo izlaz planiranja.

Sljedeći isječak koda Python prikazuje jednostavan agent za planiranje koji razlaže cilj na podzadatke i generira strukturirani plan:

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

### Agent za planiranje s orkestracijom više agenata

U ovom primjeru Semantic Router Agent prima korisnički zahtjev (npr. „Trebam plan smještaja za svoje putovanje.”).

Planer zatim:

* Prima plan hotela: planer preuzima korisničku poruku i na temelju sistemskog upita (uključujući pojedinosti o dostupnim agentima)generira strukturirani plan putovanja.
* Navodi agente i njihove alate: registar agenata sadrži popis agenata (npr. za letove, hotele, najam automobila i aktivnosti) te funkcije ili alate koje nude.
* Usmjerava plan odgovarajućim agentima: ovisno o broju podzadataka, planer poruku šalje izravno namjenskom agentu (u slučaju jednog zadatka) ili koordinira putem upravitelja grupnog razgovora radi suradnje više agenata.
* Sažima rezultat: na kraju planer sažima generirani plan radi jasnoće.
Sljedeći primjer koda Python prikazuje te korake:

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

Slijedi izlaz prethodnog koda; taj strukturirani izlaz zatim možete upotrijebiti za usmjeravanje prema `assigned_agent` i sažimanje plana putovanja za krajnjeg korisnika.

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

Dovršite [postavljanje bilježnice Foundry](../00-course-setup/README.md#verify-your-setup)pa pokrenite [bilježnicu za planiranje](./code_samples/07-python-agent-framework.ipynb). Alati za rezervaciju simulirani su; nisu potrebne vjerodajnice za putničke usluge.

### Iterativno planiranje

Neki zadaci zahtijevaju uzastopnu razmjenu ili ponovno planiranje, pri čemu rezultat jednog podzadatka utječe na sljedeći. Primjerice, ako agent tijekom rezervacije letova otkrije neočekivani format podataka, možda će morati prilagoditi svoju strategiju prije nego što prijeđe na rezervaciju hotela.

Osim toga, povratne informacije korisnika (npr. kada osoba odluči da više voli raniji let) mogu pokrenuti djelomično ponovno planiranje. Ovaj dinamičan, iterativan pristup osigurava da konačno rješenje odgovara ograničenjima stvarnog svijeta i promjenjivim željama korisnika.

npr. ogledni kod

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

Za sveobuhvatnije planiranje pogledajte Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">objavu na blogu</a> za rješavanje složenih zadataka.

## Sažetak

U ovom smo članku razmotrili primjer izrade planera koji može dinamički odabrati definirane dostupne agente. Izlaz planera razlaže zadatke i dodjeljuje agente kako bi se oni mogli izvršiti. Pretpostavlja se da agenti imaju pristup funkcijama/alatima potrebnima za izvršavanje zadatka. Uz agente možete uključiti i druge obrasce, poput refleksije, sažimanja i kružnog grupnog razgovora, radi dodatne prilagodbe.

## Dodatni resursi

Magentic One – opći višeagentski sustav za rješavanje složenih zadataka koji je ostvario impresivne rezultate na više zahtjevnih referentnih testova za agente. Referenca: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. U ovoj implementaciji orkestrator izrađuje planove specifične za zadatke i dodjeljuje te zadatke dostupnim agentima. Osim planiranja, orkestrator koristi i mehanizam za praćenje napretka zadatka te prema potrebi ponovno planira.

### Imate još pitanja o obrascu dizajna za planiranje?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Prethodna lekcija

[Izrada pouzdanih AI agenata](../06-building-trustworthy-agents/README.md)

## Sljedeća lekcija

[Obrazac dizajna za više agenata](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->