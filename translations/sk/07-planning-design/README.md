[![Návrhový vzor plánovania](../../../translated_images/sk/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

# Plánovanie návrhu

## Úvod

V tejto lekcii sa budeme venovať

* Definovaniu jasného celkového cieľa a rozdeleniu komplexnej úlohy na zvládnuteľné úlohy.
* Využitiu štruktúrovaného výstupu na získanie spoľahlivejších a strojovo čitateľných odpovedí.
* Použitiu prístupu založeného na udalostiach pri riešení dynamických úloh a neočakávaných vstupov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete rozumieť tomu, ako:

* Určiť a nastaviť celkový cieľ pre agenta AI tak, aby jasne vedel, čo treba dosiahnuť.
* Rozložiť komplexnú úlohu na zvládnuteľné čiastkové úlohy a usporiadať ich do logického poradia.
* Vybaviť agentov správnymi nástrojmi (napr. nástrojmi na vyhľadávanie alebo analýzu údajov), rozhodnúť, kedy a ako sa majú použiť, a zvládnuť neočakávané situácie.
* Vyhodnocovať výsledky čiastkových úloh, merať výkonnosť a opakovaním vylepšovať jednotlivé kroky, aby sa zlepšil konečný výstup.

## Definovanie celkového cieľa a rozdelenie úlohy

![Definovanie cieľov a úloh](../../../translated_images/sk/defining-goals-tasks.d70439e19e37c47a.webp)

Väčšina úloh z reálneho sveta je príliš komplexná na to, aby sa dala zvládnuť v jedinom kroku. Agent AI potrebuje stručný cieľ, ktorý usmerňuje jeho plánovanie a konanie. Zvážte napríklad tento cieľ:

    "Generate a 3-day travel itinerary."

Hoci sa dá jednoducho vyjadriť, stále ho treba spresniť. Čím jasnejší je cieľ, tým lepšie sa agent (a všetci ľudskí spolupracovníci) dokáže sústrediť na dosiahnutie správneho výsledku, napríklad na vytvorenie komplexného itinerára s možnosťami letov, odporúčaniami hotelov a návrhmi aktivít.

### Rozklad úlohy

Veľké alebo zložité úlohy sa dajú zvládnuť ľahšie, keď sa rozdelia na menšie čiastkové úlohy zamerané na cieľ.
V prípade príkladu s cestovným itinerárom by ste mohli cieľ rozdeliť na tieto časti:

* Rezervácia letu
* Rezervácia hotela
* Prenájom auta
* Prispôsobenie

Každú čiastkovú úlohu potom môžu riešiť špecializovaní agenti alebo procesy. Jeden agent sa môže špecializovať na vyhľadávanie najvýhodnejších letov, iný sa zameriava na rezervácie hotelov a tak ďalej. Koordinačný agent, teda agent „na ďalšom stupni“, môže následne tieto výsledky spojiť do jedného uceleného itinerára pre koncového používateľa.

Tento modulárny prístup umožňuje aj postupné vylepšovanie. Môžete napríklad pridať špecializovaných agentov na odporúčania reštaurácií alebo návrhy miestnych aktivít a časom itinerár zdokonaľovať.

### Štruktúrovaný výstup

Veľké jazykové modely (LLM) dokážu generovať štruktúrovaný výstup (napr. JSON), ktorý sa jednoduchšie analyzuje a spracúva v nadväzujúcich agentoch alebo službách. Je to obzvlášť užitočné v kontexte viacerých agentov, kde môžeme na základe získaného výstupu plánovania vykonať tieto úlohy.

Nasledujúca ukážka kódu v jazyku Python predstavuje jednoduchého plánovacieho agenta, ktorý rozkladá cieľ na čiastkové úlohy a vytvára štruktúrovaný plán:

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

### Plánovací agent s orchestráciou viacerých agentov

V tomto príklade agent sémantického smerovača prijme požiadavku používateľa (napr. „Potrebujem plán hotelového ubytovania na cestu.“).

Plánovač potom:

* Prijme plán ubytovania: Plánovač spracuje správu používateľa a na základe systémovej výzvy (vrátane podrobností o dostupných agentoch) vygeneruje štruktúrovaný cestovný plán.
* Zoznam agentov a ich nástrojov: Register agentov obsahuje zoznam agentov (napr. pre lety, hotely, prenájom áut a aktivity) spolu s funkciami alebo nástrojmi, ktoré ponúkajú.
* Nasmeruje plán na príslušných agentov: V závislosti od počtu čiastkových úloh plánovač buď odošle správu priamo špecializovanému agentovi (v prípade jednej úlohy), alebo koordinuje spoluprácu viacerých agentov prostredníctvom správcu skupinového chatu.
* Zhrnie výsledok: Plánovač nakoniec prehľadne zhrnie vytvorený plán.
Nasledujúca ukážka kódu v jazyku Python znázorňuje tieto kroky:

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

Nasleduje výstup predchádzajúceho kódu. Tento štruktúrovaný výstup potom môžete použiť na smerovanie do `assigned_agent` a zhrnutie cestovného plánu pre koncového používateľa.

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

Dokončite [nastavenie notebooku Foundry](../00-course-setup/README.md#verify-your-setup) a potom spustite [notebook na plánovanie](./code_samples/07-python-agent-framework.ipynb). Jeho nástroje na rezerváciu sú simulované; nevyžadujú sa žiadne prihlasovacie údaje cestovných služieb.

### Iteratívne plánovanie

Niektoré úlohy si vyžadujú opakovanú komunikáciu alebo preplánovanie, pri ktorom výsledok jednej čiastkovej úlohy ovplyvňuje ďalšiu. Ak agent napríklad pri rezervácii letu narazí na neočakávaný formát údajov, možno bude musieť upraviť svoju stratégiu ešte predtým, než prejde k rezervácii hotela.

Spätná väzba používateľa (napr. keď sa človek rozhodne, že uprednostňuje skorší let) môže tiež viesť k čiastočnému preplánovaniu. Tento dynamický, iteratívny prístup zaisťuje, že konečné riešenie zohľadňuje reálne obmedzenia a meniace sa preferencie používateľa.

napr. ukážkový kód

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

Ak sa chcete dozvedieť viac o plánovaní, pozrite si <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">príspevok na blogu</a> o riešení komplexných úloh pomocou nástroja Magnetic One.

## Zhrnutie

V tomto článku sme si ukázali príklad vytvorenia plánovača, ktorý dokáže dynamicky vyberať definovaných dostupných agentov. Výstup plánovača rozkladá úlohy a prideľuje ich agentom, ktorí ich môžu vykonať. Predpokladá sa, že agenti majú prístup k funkciám/nástrojom potrebným na splnenie úlohy. Okrem agentov môžete zahrnúť aj ďalšie vzory, ako sú reflexia, sumarizácia a chat typu round-robin, a ďalej si tak prispôsobiť riešenie.

## Ďalšie zdroje

Magentic One – univerzálny systém viacerých agentov na riešenie komplexných úloh, ktorý dosiahol pôsobivé výsledky v niekoľkých náročných benchmarkoch pre agentov. Referencia: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. V tejto implementácii orchestrátor vytvára plány špecifické pre jednotlivé úlohy a deleguje ich dostupným agentom. Okrem plánovania orchestrátor používa aj mechanizmus sledovania, ktorý monitoruje priebeh úlohy a podľa potreby plány upravuje.

### Máte ďalšie otázky o návrhovom vzore plánovania?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o agentoch AI.

## Predchádzajúca lekcia

[Budovanie dôveryhodných agentov AI](../06-building-trustworthy-agents/README.md)

## Nasledujúca lekcia

[Návrhový vzor viacerých agentov](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->