[![Tervezési mintázat](../../../translated_images/hu/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

# A tervezés megtervezése

## Bevezetés

A lecke a következőket tárgyalja:

* Egyértelmű, átfogó cél meghatározása, valamint az összetett feladat kisebb, kezelhető részekre bontása.
* Strukturált kimenet használata a megbízhatóbb, géppel feldolgozható válaszok érdekében.
* Eseményvezérelt megközelítés alkalmazása a dinamikus feladatok és a váratlan bemenetek kezelésére.

## Tanulási célok

A lecke elvégzése után megismeri a következőket:

* Átfogó cél meghatározása és kitűzése egy AI-ügynök számára, hogy egyértelműen tudja, mit kell elérnie.
* Összetett feladat felbontása kezelhető részfeladatokra, valamint ezek logikus sorrendbe rendezése.
* Az ügynökök ellátása a megfelelő eszközökkel (például keresőeszközökkel vagy adatelemző eszközökkel), annak eldöntése, hogy mikor és hogyan használják őket, valamint a felmerülő váratlan helyzetek kezelése.
* A részfeladatok eredményeinek értékelése, a teljesítmény mérése és a műveletek ismételt finomítása a végső kimenet javítása érdekében.

## Az átfogó cél meghatározása és a feladat lebontása

![Célok és feladatok meghatározása](../../../translated_images/hu/defining-goals-tasks.d70439e19e37c47a.webp)

A valós feladatok többsége túl összetett ahhoz, hogy egyetlen lépésben megoldható legyen. Az AI-ügynöknek szüksége van egy tömör célra, amely irányt ad a tervezésének és a műveleteinek. Vegyük például a következő célt:

    "Generate a 3-day travel itinerary."

Bár egyszerű megfogalmazni, pontosítani kell. Minél világosabb a cél, annál jobban (az ügynök és az emberi közreműködők) összpontosíthatnak a megfelelő eredmény elérésére, például egy átfogó útiterv elkészítésére, amely repülési lehetőségeket, szállodajavaslatokat és programötleteket is tartalmaz.

### Feladatbontás

A nagy vagy összetett feladatok könnyebben kezelhetők, ha kisebb, célorientált részfeladatokra bontjuk őket.
Az útiterv példájánál maradva, a célt a következőkre bonthatja:

* Repülőjegy-foglalás
* Szállásfoglalás
* Autóbérlés
* Személyre szabás

Ezután minden részfeladatot külön erre kijelölt ügynökök vagy folyamatok végezhetnek el. Az egyik ügynök a legjobb repülőjegy-ajánlatok keresésére szakosodhat, egy másik pedig a szállásfoglalásra, és így tovább. Egy koordináló, más néven „downstream” ügynök ezután egyetlen, egységes útitervvé állíthatja össze az eredményeket a végfelhasználó számára.

Ez a moduláris megközelítés fokozatos fejlesztéseket is lehetővé tesz. Például külön ügynököket adhat hozzá étteremajánlásokhoz vagy helyi programjavaslatokhoz, majd idővel tovább finomíthatja az útitervet.

### Strukturált kimenet

A nagy nyelvi modellek (LLM-ek) strukturált kimenetet tudnak generálni (például JSON-t) amelyet a további feldolgozást végző ügynökök vagy szolgáltatások könnyebben értelmezhetnek és feldolgozhatnak. Ez különösen hasznos többügynökös környezetben, ahol a tervezési kimenet kézhezvétele után végrehajthatjuk ezeket a feladatokat.

Az alábbi Python-kódrészlet egy egyszerű tervezőügynököt mutat be, amely részfeladatokra bont egy célt, majd strukturált tervet készít:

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

### Tervezőügynök többügynökös összehangolással

Ebben a példában egy Semantic Router Agent felhasználói kérést kap (például: „Szállástervre van szükségem az utazásomhoz.”).

A tervező ezután:

* Fogadja a szállástervre vonatkozó kérést: A tervező feldolgozza a felhasználó üzenetét, majd egy rendszerprompt alapján (amely tartalmazza az elérhető ügynökök adatait), strukturált útitervet készít.
* Felsorolja az ügynököket és az eszközeiket: Az ügynöknyilvántartás az ügynökök listáját tárolja (például a repülőjegyekkel, szállással, autóbérléssel és programokkal foglalkozó ügynökökét) valamint az általuk kínált függvényeket vagy eszközöket.
* A tervet a megfelelő ügynökökhöz irányítja: A részfeladatok számától függően a tervező közvetlenül egy erre kijelölt ügynöknek küldi el az üzenetet (egyetlen feladat esetén) vagy többügynökös együttműködés esetén egy csoportos csevegést kezelő koordinátoron keresztül hangolja össze a munkát.
* Összefoglalja az eredményt: Végül a tervező az érthetőség kedvéért összefoglalja az elkészült tervet.
A következő Python-kódminta szemlélteti ezeket a lépéseket:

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

Az előző kód kimenete a következő; ezt a strukturált kimenetet felhasználhatja az útiterv továbbítására `assigned_agent` és a végfelhasználónak szánt összefoglalására.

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

Végezze el a következőt: [Foundry-jegyzetfüzet beállítása](../00-course-setup/README.md#verify-your-setup), majd futtassa a következőt: [tervezési jegyzetfüzet](./code_samples/07-python-agent-framework.ipynb). A foglalási eszközök szimuláltak; nincs szükség utazási szolgáltatásokhoz tartozó hitelesítő adatokra.

### Iteratív tervezés

Egyes feladatok oda-vissza egyeztetést vagy újratervezést igényelnek, amikor az egyik részfeladat eredménye befolyásolja a következőt. Ha például az ügynök váratlan adatformátumot talál a repülőjegyek foglalása közben, előfordulhat, hogy módosítania kell a stratégiáján, mielőtt áttér a szállásfoglalásra.

Emellett a felhasználói visszajelzés (például ha egy ember úgy dönt, hogy inkább egy korábbi járatot választana) részleges újratervezést indíthat el. Ez a dinamikus, iteratív megközelítés biztosítja, hogy a végső megoldás igazodjon a valós korlátokhoz és a változó felhasználói preferenciákhoz.

példakód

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

Átfogóbb tervezéshez tekintse meg a Magnetic One-t <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogbejegyzést</a> az összetett feladatok megoldásáról.

## Összefoglalás

Ebben a cikkben egy példán keresztül megvizsgáltuk, hogyan hozhatunk létre olyan tervezőt, amely dinamikusan kiválasztja a meghatározott, elérhető ügynököket. A tervező kimenete felbontja a feladatokat, és végrehajtásukhoz hozzárendeli az ügynököket. Feltételezzük, hogy az ügynökök hozzáférnek a feladat elvégzéséhez szükséges függvényekhez/a feladat végrehajtásához szükséges eszközökhöz. Az ügynökök mellett más mintázatokat is beépíthet, például reflexiót, összefoglalót vagy körkörös csevegést, hogy tovább testre szabja a rendszert.

## További források

A Magentic One egy általános célú, többügynökös rendszer összetett feladatok megoldására, amely lenyűgöző eredményeket ért el számos kihívást jelentő, ügynökalapú teljesítményteszten. Hivatkozás: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Ebben a megvalósításban a koordinátor feladatspecifikus terveket készít, és kiosztja a feladatokat az elérhető ügynököknek. A tervezés mellett a koordinátor nyomon követi a feladat előrehaladását, és szükség szerint újratervezi a folyamatot.

### További kérdései vannak a tervezési mintázattal kapcsolatban?

Csatlakozzon a következőhöz: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ismerkedjen meg más tanulókkal, vegyen részt fogadóórákon, és kapjon választ az AI-ügynökökkel kapcsolatos kérdéseire.

## Előző lecke

[Megbízható AI-ügynökök építése](../06-building-trustworthy-agents/README.md)

## Következő lecke

[Többügynökös tervezési mintázat](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->