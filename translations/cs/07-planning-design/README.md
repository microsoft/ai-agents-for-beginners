[![Návrhový vzor plánování](../../../translated_images/cs/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Plánování

## Úvod

Tato lekce se bude věnovat

* Stanovení jasného celkového cíle a rozdělení složitého úkolu na zvládnutelné části.
* Využití strukturovaného výstupu pro spolehlivější a strojově čitelné odpovědi.
* Použití přístupu založeného na událostech k řešení dynamických úkolů a neočekávaných vstupů.

## Cíle lekce

Po dokončení této lekce budete rozumět tomu, jak:

* Určit a stanovit celkový cíl agenta AI, aby jasně věděl, čeho má dosáhnout.
* Rozdělit složitý úkol na zvládnutelné dílčí úkoly a uspořádat je do logické posloupnosti.
* Vybavit agenty správnými nástroji (například vyhledávacími nástroji nebo nástroji pro analýzu dat), rozhodnout, kdy a jak je používat, a řešit neočekávané situace, které nastanou.
* Vyhodnocovat výsledky dílčích úkolů, měřit výkonnost a opakovaně upravovat postupy, aby se zlepšil konečný výstup.

## Stanovení celkového cíle a rozdělení úkolu

![Stanovení cílů a úkolů](../../../translated_images/cs/defining-goals-tasks.d70439e19e37c47a.webp)

Většina úkolů v reálném světě je příliš složitá na to, aby se dala zvládnout jediným krokem. Agent AI potřebuje stručný cíl, který usměrní jeho plánování a činnost. Uvažujme například tento cíl:

    "Generate a 3-day travel itinerary."

Ačkoli se snadno formuluje, stále je třeba jej upřesnit. Čím jasnější je cíl, tím lépe se agent (i všichni lidští spolupracovníci) mohou soustředit na dosažení správného výsledku, například na vytvoření podrobného itineráře s možnostmi letů, doporučeními hotelů a návrhy aktivit.

### Rozklad úkolu

Velké nebo složité úkoly se dají lépe zvládnout, když se rozdělí na menší dílčí úkoly zaměřené na dosažení cíle.
Cíl vytvořit cestovní itinerář byste například mohli rozdělit na tyto dílčí úkoly:

* Rezervace letu
* Rezervace hotelu
* Pronájem auta
* Přizpůsobení na míru

Každému dílčímu úkolu se pak mohou věnovat specializovaní agenti nebo procesy. Jeden agent se může specializovat na vyhledávání nejvýhodnějších letenek, jiný se zaměří na rezervace hotelů a tak dále. Koordinující neboli „následný“ agent pak může tyto výsledky sestavit do jednoho uceleného itineráře pro koncového uživatele.

Tento modulární přístup umožňuje také postupné vylepšování. Můžete například přidat specializované agenty pro doporučení restaurací nebo návrhy místních aktivit a itinerář průběžně zdokonalovat.

### Strukturovaný výstup

Velké jazykové modely (LLM) mohou generovat strukturovaný výstup (například JSON) který mohou následní agenti nebo služby snadněji analyzovat a zpracovat. To je zvláště užitečné v prostředí s více agenty, kde můžeme po obdržení výstupu plánování tyto úkoly provést.

Následující ukázka kódu v Pythonu předvádí jednoduchého plánovacího agenta, který rozdělí cíl na dílčí úkoly a vytvoří strukturovaný plán:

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

### Plánovací agent s orchestrací více agentů

V tomto příkladu obdrží agent Semantic Router požadavek uživatele (například „Potřebuji plán ubytování na svou cestu.“).

Plánovač pak:

* Obdrží plán hotelů: Plánovač převezme zprávu uživatele a na základě systémové výzvy (včetně podrobností o dostupných agentech)vytvoří strukturovaný cestovní plán.
* Vypíše agenty a jejich nástroje: Registr agentů obsahuje seznam agentů (například pro lety, hotely, pronájem aut a aktivity) spolu s funkcemi nebo nástroji, které nabízejí.
* Předá plán příslušným agentům: Podle počtu dílčích úkolů plánovač buď odešle zprávu přímo specializovanému agentovi (v případě jednoho úkolu) nebo koordinuje spolupráci více agentů prostřednictvím správce skupinového chatu.
* Shrne výsledek: Nakonec plánovač pro přehlednost shrne vytvořený plán.
Tyto kroky ilustruje následující ukázka kódu v Pythonu:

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

Následuje výstup předchozího kódu. Tento strukturovaný výstup pak můžete použít k předání výsledku agentům `assigned_agent` a ke shrnutí cestovního plánu pro koncového uživatele.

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

Dokončete [nastavení poznámkového bloku Foundry](../00-course-setup/README.md#verify-your-setup)a poté spusťte [poznámkový blok pro plánování](./code_samples/07-python-agent-framework.ipynb). Jeho nástroje pro rezervace jsou simulované; nejsou potřeba žádné přihlašovací údaje k cestovním službám.

### Iterativní plánování

Některé úkoly vyžadují opakovanou komunikaci nebo nové plánování, při němž výsledek jednoho dílčího úkolu ovlivňuje další. Pokud například agent při rezervaci letů narazí na neočekávaný formát dat, možná bude muset upravit svůj postup, než přejde k rezervaci hotelů.

Zpětná vazba od uživatele (například když se člověk rozhodne, že dává přednost dřívějšímu letu) může vyvolat částečné přeplánování. Tento dynamický a iterativní přístup zajišťuje, že konečné řešení odpovídá skutečným omezením a měnícím se preferencím uživatele.

například ukázkový kód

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

Podrobnější informace o plánování najdete také v projektu Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogovém příspěvku</a> věnovaném řešení složitých úkolů.

## Shrnutí

V tomto článku jsme si ukázali příklad, jak vytvořit plánovač, který může dynamicky vybírat dostupné agenty. Výstup plánovače rozděluje úkoly a přiřazuje k nim agenty, kteří je mohou provést. Předpokládá se, že agenti mají přístup k funkcím/nástrojům potřebným k provedení úkolu. Kromě agentů můžete pro další přizpůsobení zahrnout také jiné vzory, například reflexi, sumarizaci a chat typu round robin.

## Další zdroje

Magentic One – univerzální systém s více agenty pro řešení složitých úkolů, který dosáhl působivých výsledků v několika náročných benchmarcích pro agenty AI. Odkaz: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. V této implementaci vytváří orchestrátor plány specifické pro jednotlivé úkoly a deleguje je dostupným agentům. Kromě plánování orchestrátor také využívá mechanismus sledování průběhu úkolu a podle potřeby plány upravuje.

### Máte další otázky k návrhovému vzoru plánování?

Připojte se na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky týkající se agentů AI.

## Předchozí lekce

[Budování důvěryhodných agentů AI](../06-building-trustworthy-agents/README.md)

## Následující lekce

[Návrhový vzor pro více agentů](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->