[![Návrhový vzor plánování](../../../translated_images/cs/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

# Návrh plánování

## Úvod

Tato lekce se bude věnovat

* Definování jasného celkového cíle a rozdělení složitého úkolu na zvládnutelné úkoly.
* Využití strukturovaného výstupu pro spolehlivější a strojově čitelnější odpovědi.
* Použití přístupu založeného na událostech pro práci s dynamickými úkoly a neočekávanými vstupy.

## Cíle učení

Po dokončení této lekce budete rozumět následujícím oblastem:

* Určit a stanovit celkový cíl agenta AI, aby jasně věděl, čeho je třeba dosáhnout.
* Rozložit složitý úkol na zvládnutelné dílčí úkoly a uspořádat je do logického pořadí.
* Vybavit agenty správnými nástroji (např. vyhledávacími nástroji nebo nástroji pro analýzu dat), rozhodnout, kdy a jak je použít, a zvládnout neočekávané situace, které nastanou.
* Vyhodnotit výsledky dílčích úkolů, měřit výkon a opakovat akce za účelem zlepšení konečného výstupu.

## Definování celkového cíle a rozdělení úkolu

![Definování cílů a úkolů](../../../translated_images/cs/defining-goals-tasks.d70439e19e37c47a.webp)

Většina úkolů z reálného světa je příliš složitá na to, aby se dala vyřešit jediným krokem. Agent AI potřebuje stručný cíl, který bude řídit jeho plánování a činnost. Zvažte například následující cíl:

    "Generate a 3-day travel itinerary."

Ačkoli se snadno formuluje, je stále potřeba jej upřesnit. Čím jasnější je cíl, tím lépe se agent (a případní lidští spolupracovníci) může soustředit na dosažení správného výsledku, například na vytvoření komplexního itineráře s možnostmi letů, doporučeními hotelů a návrhy aktivit.

### Rozklad úkolu

Velké nebo složité úkoly se dají snáze zvládnout, když se rozdělí na menší dílčí úkoly zaměřené na dosažení cíle.
U příkladu s cestovním itinerářem můžete cíl rozdělit na:

* Rezervace letu
* Rezervace hotelu
* Pronájem auta
* Přizpůsobení

Každý dílčí úkol pak mohou řešit specializovaní agenti nebo procesy. Jeden agent se může specializovat na hledání nejvýhodnějších letů, jiný se zaměří na rezervaci hotelů a tak dále. Koordinační neboli „následný“ agent pak může tyto výsledky sestavit do jednoho uceleného itineráře pro koncového uživatele.

Tento modulární přístup umožňuje také postupná vylepšení. Můžete například přidat specializované agenty pro doporučení jídel nebo tipy na místní aktivity a průběžně itinerář vylepšovat.

### Strukturovaný výstup

Velké jazykové modely (LLM) mohou generovat strukturovaný výstup (např. JSON), který mohou následní agenti nebo služby snadněji analyzovat a zpracovávat. To je obzvlášť užitečné v kontextu více agentů, kde po přijetí výstupu plánování můžeme na základě něj tyto úkoly provést.

Následující úryvek kódu v Pythonu ukazuje jednoduchého plánovacího agenta, který rozkládá cíl na dílčí úkoly a generuje strukturovaný plán:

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

V tomto příkladu obdrží agent sémantického směrovače požadavek uživatele (např. „Potřebuji plán ubytování pro svou cestu.“).

Plánovač pak:

* Přijímá plán cesty: Plánovač převezme zprávu uživatele a na základě systémové výzvy (včetně podrobností o dostupných agentech) vygeneruje strukturovaný cestovní plán.
* Uvádí agenty a jejich nástroje: Registr agentů obsahuje seznam agentů (např. pro lety, hotely, pronájem aut a aktivity) spolu s funkcemi nebo nástroji, které nabízejí.
* Směruje plán příslušným agentům: Podle počtu dílčích úkolů plánovač buď odešle zprávu přímo specializovanému agentovi (v případě jednoho úkolu), nebo koordinuje práci prostřednictvím správce skupinového chatu, který umožňuje spolupráci více agentů.
* Shrnuje výsledek: Plánovač nakonec pro přehlednost shrne vygenerovaný plán.
Následující ukázka kódu v Pythonu znázorňuje tyto kroky:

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

Následuje výstup předchozího kódu. Tento strukturovaný výstup pak můžete použít k nasměrování na `assigned_agent` a shrnutí cestovního plánu pro koncového uživatele.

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

Dokončete [nastavení poznámkového bloku Foundry](../00-course-setup/README.md#verify-your-setup) a poté spusťte [poznámkový blok pro plánování](./code_samples/07-python-agent-framework.ipynb). Jeho rezervační nástroje jsou simulované; nejsou potřeba žádné přihlašovací údaje k cestovním službám.

### Iterativní plánování

Některé úkoly vyžadují výměnu informací nebo přeplánování, kdy výsledek jednoho dílčího úkolu ovlivňuje další. Pokud například agent při rezervaci letů objeví neočekávaný formát dat, možná bude muset upravit svou strategii, než přejde k rezervaci hotelů.

Zpětná vazba uživatele (např. když se člověk rozhodne, že dává přednost dřívějšímu letu) může také spustit částečné přeplánování. Tento dynamický, iterativní přístup zajišťuje, že konečné řešení odpovídá omezením reálného světa a měnícím se preferencím uživatele.

např. ukázkový kód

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

Pokud chcete komplexnější plánování, podívejte se na <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">článek na blogu</a> o řešení složitých úkolů pomocí Magnetic One.

## Shrnutí

V tomto článku jsme si ukázali příklad, jak vytvořit plánovač, který může dynamicky vybírat definované dostupné agenty. Výstup plánovače rozkládá úkoly a přiřazuje k nim agenty, kteří je mohou provést. Předpokládá se, že agenti mají přístup k funkcím/nástrojům potřebným k provedení úkolu. Kromě agentů můžete přidat i další vzory, například reflexi, shrnutí a chat typu round robin, a dále tak přizpůsobit řešení.

## Další zdroje

Magentic One – univerzální systém s více agenty pro řešení složitých úkolů, který dosáhl působivých výsledků v několika náročných testovacích sadách agentů. Odkaz: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. V této implementaci vytváří orchestrátor plány pro konkrétní úkoly a deleguje je dostupným agentům. Kromě plánování orchestrátor používá také mechanismus sledování, který monitoruje průběh úkolu a podle potřeby plán přepracovává.

### Máte další otázky ohledně návrhového vzoru plánování?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), seznamte se s dalšími účastníky, navštivte konzultační hodiny a získejte odpovědi na své otázky ohledně agentů AI.

## Předchozí lekce

[Budování důvěryhodných agentů AI](../06-building-trustworthy-agents/README.md)

## Následující lekce

[Návrhový vzor více agentů](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->