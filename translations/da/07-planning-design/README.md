[![Planlægningsdesignmønster](../../../translated_images/da/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klik på billedet ovenfor for at se en video af denne lektion)_

# Planlægningsdesign

## Introduktion

Denne lektion gennemgår

* Hvordan man definerer et klart overordnet mål og opdeler en kompleks opgave i håndterbare delopgaver.
* Hvordan man udnytter struktureret output til mere pålidelige og maskinlæsbare svar.
* Hvordan man anvender en hændelsesdrevet tilgang til at håndtere dynamiske opgaver og uventede input.

## Læringsmål

Når du har gennemført denne lektion, vil du have forståelse for, hvordan man:

* Identificerer og fastsætter et overordnet mål for en AI-agent, så den tydeligt ved, hvad der skal opnås.
* Opdeler en kompleks opgave i håndterbare delopgaver og organiserer dem i en logisk rækkefølge.
* Udstyrer agenter med de rette værktøjer (f.eks. søgeværktøjer eller dataanalyseværktøjer), beslutter, hvornår og hvordan de skal bruges, og håndterer uventede situationer, der opstår.
* Evaluerer resultaterne af delopgaver, måler ydeevnen og gentager handlinger for at forbedre det endelige resultat.

## Definition af det overordnede mål og opdeling af en opgave

![Definition af mål og opgaver](../../../translated_images/da/defining-goals-tasks.d70439e19e37c47a.webp)

De fleste opgaver i den virkelige verden er for komplekse til at blive løst i ét trin. En AI-agent har brug for et præcist mål, der kan styre dens planlægning og handlinger. Overvej for eksempel målet:

    "Generate a 3-day travel itinerary."

Selvom det er enkelt at formulere, skal det stadig præciseres. Jo tydeligere målet er, desto bedre kan agenten ((og eventuelle menneskelige samarbejdspartnere)) fokusere på at opnå det rette resultat, f.eks. at udarbejde en omfattende rejseplan med flymuligheder, hotelanbefalinger og forslag til aktiviteter.

### Opgavenedbrydning

Store eller indviklede opgaver bliver mere håndterbare, når de opdeles i mindre delopgaver med konkrete mål.
For eksemplet med rejseplanen kan du opdele målet i:

* Flybestilling
* Hotelreservation
* Billeje
* Personlig tilpasning

Hver delopgave kan derefter håndteres af dedikerede agenter eller processer. Én agent kan specialisere sig i at finde de bedste flytilbud, en anden kan fokusere på hotelreservationer og så videre. En koordinerende eller »nedstrøms« agent kan derefter samle resultaterne i én sammenhængende rejseplan til slutbrugeren.

Denne modulære tilgang gør det også muligt at foretage trinvise forbedringer. Du kan f.eks. tilføje specialiserede agenter til anbefalinger af spisesteder eller forslag til lokale aktiviteter og løbende forbedre rejseplanen.

### Struktureret output

Store sprogmodeller (LLM'er) kan generere struktureret output (f.eks. JSON) som er nemmere for efterfølgende agenter eller tjenester at fortolke og behandle. Det er især nyttigt i en kontekst med flere agenter, hvor vi kan udføre disse opgaver, når planlægningsoutputtet er modtaget.

Det følgende Python-kodestykke viser, hvordan en enkel planlægningsagent opdeler et mål i delopgaver og genererer en struktureret plan:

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

### Planlægningsagent med orkestrering af flere agenter

I dette eksempel modtager en Semantic Router-agent en brugerforespørgsel (f.eks. »Jeg har brug for en hotelplan til min rejse.«).

Planlæggeren gør derefter følgende:

* Modtager hotelplanen: Planlæggeren tager brugerens besked og genererer på baggrund af en systemprompt (herunder oplysninger om tilgængelige agenter), en struktureret rejseplan.
* Viser agenter og deres værktøjer: Agentregistret indeholder en liste over agenter (f.eks. til fly, hoteller, billeje og aktiviteter) samt de funktioner eller værktøjer, de tilbyder.
* Sender planen videre til de relevante agenter: Afhængigt af antallet af delopgaver sender planlæggeren enten beskeden direkte til en dedikeret agent (i situationer med én opgave) eller koordinerer via en gruppechatmanager for at muliggøre samarbejde mellem flere agenter.
* Opsummerer resultatet: Til sidst opsummerer planlæggeren den genererede plan, så den er tydelig.
Følgende Python-kodeeksempel illustrerer disse trin:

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

Her er outputtet fra den foregående kode. Du kan derefter bruge dette strukturerede output til at dirigere til `assigned_agent` og opsummere rejseplanen for slutbrugeren.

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

Fuldfør [opsætningen af Foundry-notebooken](../00-course-setup/README.md#verify-your-setup), og kør derefter [planlægningsnotebooken](./code_samples/07-python-agent-framework.ipynb). Dens bookingværktøjer er simulerede; der kræves ingen legitimationsoplysninger til rejsetjenester.

### Iterativ planlægning

Nogle opgaver kræver frem og tilbage-kommunikation eller ny planlægning, hvor resultatet af én delopgave påvirker den næste. Hvis agenten f.eks. opdager et uventet dataformat under bestilling af fly, kan det være nødvendigt at tilpasse strategien, før den går videre til hotelbestillinger.

Derudover kan brugerfeedback (f.eks. hvis et menneske beslutter, at det foretrækker en tidligere flyafgang) udløse en delvis omlægning af planen. Denne dynamiske, iterative tilgang sikrer, at den endelige løsning stemmer overens med begrænsninger i den virkelige verden og brugernes skiftende præferencer.

f.eks. eksempelkode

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

Hvis du vil have mere omfattende planlægning, kan du se nærmere på Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogindlægget</a> om løsning af komplekse opgaver.

## Resumé

I denne artikel har vi set på et eksempel på, hvordan vi kan oprette en planlægger, der dynamisk kan vælge blandt de tilgængelige, definerede agenter. Planlæggerens output opdeler opgaverne og tildeler agenter, så de kan udføres. Det forudsættes, at agenterne har adgang til de/funktioner og værktøjer, der er nødvendige for at udføre opgaven. Ud over agenterne kan du inkludere andre mønstre, f.eks. refleksion, opsummering og rundbordssamtale, for at tilpasse løsningen yderligere.

## Yderligere ressourcer

Magentic One – et generalistisk multiagentsystem til løsning af komplekse opgaver, som har opnået imponerende resultater på flere udfordrende benchmarks for AI-agenter. Reference: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. I denne implementering opretter orkestratoren opgavespecifikke planer og uddelegerer opgaverne til de tilgængelige agenter. Ud over planlægningen anvender orkestratoren også en sporingsmekanisme til at overvåge opgavens fremdrift og genplanlægge efter behov.

### Har du flere spørgsmål om planlægningsdesignmønsteret?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der lærer om emnet, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Forrige lektion

[Opbygning af troværdige AI-agenter](../06-building-trustworthy-agents/README.md)

## Næste lektion

[Designmønster for flere agenter](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->