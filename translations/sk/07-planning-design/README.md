[![Plánovací návrhový vzor](../../../translated_images/sk/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

# Plánovanie návrhu

## Úvod

V tejto lekcii sa budeme venovať

* Definovaniu jasného celkového cieľa a rozdeleniu komplexnej úlohy na zvládnuteľné úlohy.
* Využitiu štruktúrovaného výstupu na získanie spoľahlivejších a strojovo čitateľných odpovedí.
* Použitiu prístupu založeného na udalostiach na spracovanie dynamických úloh a neočakávaných vstupov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete rozumieť tomu, ako:

* Určiť a nastaviť celkový cieľ agenta AI, aby jasne vedel, čo má dosiahnuť.
* Rozložiť komplexnú úlohu na zvládnuteľné čiastkové úlohy a usporiadať ich do logického poradia.
* Vybaviť agentov správnymi nástrojmi (napríklad vyhľadávacími nástrojmi alebo nástrojmi na analýzu údajov), rozhodnúť, kedy a ako ich použiť, a zvládnuť neočakávané situácie, ktoré nastanú.
* Vyhodnotiť výsledky čiastkových úloh, merať výkon a opakovať kroky s cieľom zlepšiť konečný výstup.

## Definovanie celkového cieľa a rozklad úlohy

![Definovanie cieľov a úloh](../../../translated_images/sk/defining-goals-tasks.d70439e19e37c47a.webp)

Väčšina úloh z reálneho sveta je príliš komplexná na to, aby sa dala vyriešiť jediným krokom. Agent AI potrebuje stručný cieľ, ktorý usmerňuje jeho plánovanie a konanie. Uvažujme napríklad o tomto cieli:

    "Generate a 3-day travel itinerary."

Hoci sa dá jednoducho formulovať, stále ho treba spresniť. Čím jasnejší je cieľ, tým lepšie sa agent (a všetci ľudskí spolupracovníci) môžu sústrediť na dosiahnutie správneho výsledku, napríklad na vytvorenie komplexného itinerára s možnosťami letov, odporúčaniami na hotely a návrhmi aktivít.

### Rozklad úloh

Veľké alebo zložité úlohy sa dajú ľahšie zvládnuť, keď sa rozdelia na menšie čiastkové úlohy zamerané na cieľ.
V prípade príkladu s cestovným itinerárom by ste mohli cieľ rozdeliť na tieto časti:

* Rezervácia letu
* Rezervácia hotela
* Prenájom auta
* Prispôsobenie na mieru

Každú čiastkovú úlohu potom môžu riešiť špecializovaní agenti alebo procesy. Jeden agent sa môže špecializovať na vyhľadávanie najvýhodnejších letov, iný sa zameria na rezervácie hotelov a podobne. Koordinačný alebo „nadväzujúci“ agent môže tieto výsledky skompilovať do jedného uceleného itinerára pre koncového používateľa.

Tento modulárny prístup umožňuje aj postupné vylepšovanie. Môžete napríklad pridať špecializovaných agentov na odporúčania týkajúce sa jedla alebo návrhy miestnych aktivít a itinerár postupne zdokonaľovať.

### Štruktúrovaný výstup

Veľké jazykové modely (LLM) dokážu generovať štruktúrovaný výstup (napríklad JSON) ktorý sa ľahšie analyzuje a spracúva v nadväzujúcich agentoch alebo službách. Je to užitočné najmä v kontexte viacerých agentov, kde môžeme tieto úlohy vykonať po prijatí výstupu plánovania.

Nasledujúci úryvok kódu v jazyku Python ukazuje jednoduchého plánovacieho agenta, ktorý rozkladá cieľ na čiastkové úlohy a vytvára štruktúrovaný plán:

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

V tomto príklade agent Semantic Router prijíma požiadavku používateľa (napríklad „Potrebujem plán ubytovania na cestu.“).

Plánovač potom:

* Prijíma plán ubytovania: Plánovač prevezme správu používateľa a na základe systémovej výzvy (vrátane podrobností o dostupných agentoch)vytvorí štruktúrovaný cestovný plán.
* Uvádza agentov a ich nástroje: Register agentov obsahuje zoznam agentov (napríklad agentov pre lety, hotely, prenájom áut a aktivity) spolu s funkciami alebo nástrojmi, ktoré ponúkajú.
* Smeruje plán príslušným agentom: V závislosti od počtu čiastkových úloh plánovač buď odošle správu priamo špecializovanému agentovi (v prípade úloh s jedinou čiastkovou úlohou) alebo koordinuje spoluprácu viacerých agentov prostredníctvom správcu skupinového chatu.
* Zhrnie výsledok: Plánovač napokon zhrnie vytvorený plán, aby bol prehľadný.
Nasledujúca ukážka kódu v jazyku Python ilustruje tieto kroky:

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

Nasleduje výstup predchádzajúceho kódu. Tento štruktúrovaný výstup potom môžete použiť na smerovanie k `assigned_agent` a zhrnutie cestovného plánu pre koncového používateľa.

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

Dokončite [nastavenie poznámkového bloku Foundry](../00-course-setup/README.md#verify-your-setup)a potom spustite [poznámkový blok plánovania](./code_samples/07-python-agent-framework.ipynb). Nástroje na rezerváciu sú simulované, takže nepotrebujete žiadne prihlasovacie údaje k cestovným službám.

### Iteratívne plánovanie

Niektoré úlohy si vyžadujú spätnú väzbu alebo opätovné plánovanie, pri ktorom výsledok jednej čiastkovej úlohy ovplyvňuje ďalšiu. Ak napríklad agent pri rezervácii letu zistí neočakávaný formát údajov, možno bude musieť upraviť svoju stratégiu predtým, ako prejde k rezervácii hotela.

Spätná väzba od používateľa (napríklad keď sa človek rozhodne, že uprednostňuje skorší let) môže spustiť čiastočné preplánovanie. Tento dynamický, iteratívny prístup zabezpečuje, že konečné riešenie zodpovedá obmedzeniam reálneho sveta a meniacim sa preferenciám používateľa.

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

Ak chcete komplexnejšie plánovanie, pozrite si Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">príspevok na blogu</a> na riešenie komplexných úloh.

## Zhrnutie

V tomto článku sme sa pozreli na príklad vytvorenia plánovača, ktorý dokáže dynamicky vyberať definovaných dostupných agentov. Výstup plánovača rozkladá úlohy a priraďuje agentov, ktorí ich vykonajú. Predpokladá sa, že agenti majú prístup k funkciám/a nástrojom potrebným na vykonanie úlohy. Okrem agentov môžete zahrnúť aj ďalšie vzory, napríklad reflexiu, sumarizáciu a skupinový chat typu round robin, a ďalej tak prispôsobiť riešenie.

## Ďalšie zdroje

Magentic One – univerzálny systém viacerých agentov na riešenie komplexných úloh, ktorý dosiahol pôsobivé výsledky v niekoľkých náročných benchmarkoch pre agentov AI. Referencia: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. V tejto implementácii orchestrátor vytvára plány špecifické pre jednotlivé úlohy a deleguje ich dostupným agentom. Okrem plánovania orchestrátor využíva aj mechanizmus sledovania na monitorovanie priebehu úlohy a podľa potreby plán upravuje.

### Máte ďalšie otázky o návrhovom vzore plánovania?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch AI.

## Predchádzajúca lekcia

[Budovanie dôveryhodných agentov AI](../06-building-trustworthy-agents/README.md)

## Nasledujúca lekcia

[Návrhový vzor pre viacerých agentov](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->