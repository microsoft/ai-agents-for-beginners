[![Tervezési mintázat](../../../translated_images/hu/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Tervezés

## Bevezetés

A leckében a következőket vesszük át:

* Világos, átfogó cél meghatározása és egy összetett feladat kezelhető részfeladatokra bontása.
* Strukturált kimenet használata a megbízhatóbb és géppel olvasható válaszok érdekében.
* Eseményvezérelt megközelítés alkalmazása a dinamikus feladatok és a váratlan bemenetek kezelésére.

## Tanulási célok

A lecke elvégzése után megérted a következőket:

* Átfogó cél meghatározása és kitűzése egy AI-ügynök számára, biztosítva, hogy az egyértelműen tudja, mit kell elérnie.
* Egy összetett feladat kezelhető részfeladatokra bontása és logikus sorrendbe rendezése.
* Az ügynökök felvértezése a megfelelő eszközökkel (pl. keresőeszközökkel vagy adatelemző eszközökkel), annak eldöntése, hogy mikor és hogyan használják őket, valamint a felmerülő váratlan helyzetek kezelése.
* A részfeladatok eredményeinek értékelése, a teljesítmény mérése és a műveletek ismételt finomítása a végső kimenet javítása érdekében.

## Az átfogó cél meghatározása és a feladat lebontása

![Célok és feladatok meghatározása](../../../translated_images/hu/defining-goals-tasks.d70439e19e37c47a.webp)

A valós feladatok többsége túl összetett ahhoz, hogy egyetlen lépésben meg lehessen oldani. Az AI-ügynöknek tömör célra van szüksége, amely irányt ad a tervezésének és a műveleteinek. Például vegyük a következő célt:

    "Generate a 3-day travel itinerary."

Bár egyszerű megfogalmazni, még pontosításra szorul. Minél világosabb a cél, annál jobban tud az ügynök (és az együttműködő emberek) a megfelelő eredmény elérésére összpontosítani, például egy átfogó útiterv elkészítésére, amely repülőjárat-lehetőségeket, szállodai ajánlásokat és programjavaslatokat tartalmaz.

### A feladat lebontása

A nagy vagy bonyolult feladatok kezelhetőbbé válnak, ha kisebb, célorientált részfeladatokra bontjuk őket.
Az útiterv példájánál a célt a következő részfeladatokra bonthatod:

* Repülőjegy-foglalás
* Szállodafoglalás
* Autóbérlés
* Személyre szabás

Ezután minden részfeladattal külön ügynökök vagy folyamatok foglalkozhatnak. Az egyik ügynök például a legjobb repülőjegy-ajánlatok keresésére szakosodhat, egy másik a szállodafoglalásokra összpontosíthat, és így tovább. Egy koordináló vagy „lefelé irányuló” ügynök ezután egyetlen összefüggő útitervvé állíthatja össze ezeket az eredményeket a végfelhasználó számára.

Ez a moduláris megközelítés fokozatos továbbfejlesztést is lehetővé tesz. Például hozzáadhatsz külön ügynököket az éttermi ajánlásokhoz vagy a helyi programjavaslatokhoz, és idővel finomíthatod az útitervet.

### Strukturált kimenet

A nagy nyelvi modellek (LLM-ek) strukturált kimenetet (pl. JSON-t) tudnak létrehozni, amelyet a későbbi ügynökök vagy szolgáltatások könnyebben feldolgozhatnak. Ez különösen hasznos többügynökös környezetben, ahol a tervezési kimenet kézhezvétele után végrehajthatjuk ezeket a feladatokat.

A következő Python-kódrészlet egy egyszerű tervezőügynököt mutat be, amely részfeladatokra bont egy célt, és strukturált tervet állít elő:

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

Ebben a példában egy szemantikus útválasztó ügynök felhasználói kérést kap (pl. „Szállodai tervre van szükségem az utazásomhoz.”).

A tervező ezután:

* Megkapja a szállodai terv kérését: A tervező feldolgozza a felhasználó üzenetét, majd egy rendszerszintű prompt alapján (amely tartalmazza az elérhető ügynökök adatait) strukturált utazási tervet készít.
* Felsorolja az ügynököket és eszközeiket: Az ügynökregiszter tartalmazza az ügynökök listáját (pl. a repülőjáratokkal, szállodákkal, autóbérléssel és programokkal foglalkozókat), valamint az általuk kínált függvényeket vagy eszközöket.
* A tervet a megfelelő ügynökökhöz irányítja: A részfeladatok számától függően a tervező vagy közvetlenül egy dedikált ügynöknek küldi az üzenetet (egyetlen feladatos helyzetekben), vagy egy csoportos csevegést kezelőn keresztül koordinálja a többügynökös együttműködést.
* Összefoglalja az eredményt: Végül a tervező az áttekinthetőség érdekében összefoglalja az elkészült tervet.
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

A következő a korábbi kód kimenete; ezt a strukturált kimenetet felhasználhatod arra, hogy az útitervet az `assigned_agent` segítségével a megfelelő helyre irányítsd, majd összefoglald a végfelhasználónak.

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

Fejezd be a [Foundry-jegyzetfüzet beállítását](../00-course-setup/README.md#verify-your-setup), majd futtasd a [tervezési jegyzetfüzetet](./code_samples/07-python-agent-framework.ipynb). A foglalási eszközök szimuláltak; nincs szükség utazási szolgáltatásokhoz tartozó hitelesítő adatokra.

### Iteratív tervezés

Egyes feladatok oda-vissza egyeztetést vagy újratervezést igényelnek, amikor az egyik részfeladat eredménye befolyásolja a következőt. Ha például az ügynök egy váratlan adatformátumot fedez fel a repülőjegyek foglalása közben, lehet, hogy módosítania kell a stratégiáján, mielőtt továbblép a szállodafoglalásra.

Emellett a felhasználói visszajelzés (pl. ha valaki úgy dönt, hogy inkább egy korábbi járatot választana) részleges újratervezést indíthat el. Ez a dinamikus, iteratív megközelítés biztosítja, hogy a végső megoldás összhangban legyen a valós korlátokkal és a változó felhasználói preferenciákkal.

pl. mintakód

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

Átfogóbb tervezéshez tekintsd meg a Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogbejegyzését</a>, amely az összetett feladatok megoldásáról szól.

## Összefoglalás

Ebben a cikkben egy példán keresztül megvizsgáltuk, hogyan hozhatunk létre olyan tervezőt, amely dinamikusan kiválasztja a definiált, elérhető ügynököket. A tervező kimenete részfeladatokra bontja a feladatokat, és hozzárendeli az ügynököket a végrehajtásukhoz. Feltételezzük, hogy az ügynökök hozzáférnek a feladat végrehajtásához szükséges függvényekhez/eszközökhöz. Az ügynökök mellett további mintákat is beépíthetsz, például önreflexiót, összefoglalót és körkörös csevegést a további testreszabás érdekében.

## További források

A Magentic One egy általános célú többügynökös rendszer összetett feladatok megoldására, amely több kihívást jelentő, ügynökalapú teljesítményteszten is lenyűgöző eredményeket ért el. Hivatkozás: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Ebben a megvalósításban a vezénylő feladatspecifikus terveket készít, és a feladatokat a rendelkezésre álló ügynökökhöz rendeli. A tervezés mellett a vezénylő nyomon követési mechanizmust is alkalmaz a feladat előrehaladásának figyelésére, és szükség szerint újratervezi a feladatot.

### További kérdéseid vannak a tervezési mintázattal kapcsolatban?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), ismerkedj meg más tanulókkal, vegyél részt fogadóórákon, és kapj választ az AI-ügynökökkel kapcsolatos kérdéseidre.

## Előző lecke

[Megbízható AI-ügynökök építése](../06-building-trustworthy-agents/README.md)

## Következő lecke

[Többügynökös tervezési mintázat](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->