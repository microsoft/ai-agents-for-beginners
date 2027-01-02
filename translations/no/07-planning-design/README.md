[![Planleggingsdesignmønster](../../../translated_images/no/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

# Planleggingsdesign

## Innledning

Denne leksjonen tar for seg

* å definere et tydelig overordnet mål og dele en kompleks oppgave opp i håndterbare deloppgaver.
* å utnytte strukturert utdata for å få mer pålitelige og maskinlesbare svar.
* å bruke en hendelsesdrevet tilnærming for å håndtere dynamiske oppgaver og uventede inndata.

## Læringsmål

Når du har fullført denne leksjonen, vil du ha forståelse for hvordan du kan:

* Identifisere og sette et overordnet mål for en AI-agent, slik at den vet tydelig hva som skal oppnås.
* Dele opp en kompleks oppgave i håndterbare deloppgaver og organisere dem i en logisk rekkefølge.
* Utstyre agenter med de riktige verktøyene (f.eks. søkeverktøy eller dataanalyseverktøy), bestemme når og hvordan de skal brukes, og håndtere uventede situasjoner som oppstår.
* Evaluere resultatene av deloppgavene, måle ytelsen og gjenta handlinger for å forbedre det endelige resultatet.

## Definere det overordnede målet og dele opp en oppgave

![Definere mål og oppgaver](../../../translated_images/no/defining-goals-tasks.d70439e19e37c47a.webp)

De fleste oppgaver i den virkelige verden er for komplekse til å løses i ett enkelt trinn. En AI-agent trenger et kortfattet mål som styrer planleggingen og handlingene. Tenk for eksempel på målet:

    "Generate a 3-day travel itinerary."

Selv om det er enkelt å formulere, trenger det fortsatt å presiseres. Jo tydeligere målet er, desto bedre kan agenten (og eventuelle menneskelige samarbeidspartnere) fokusere på å oppnå riktig resultat, for eksempel å lage en omfattende reiseplan med flyalternativer, hotellforslag og aktivitetsforslag.

### Oppgavedekomponering

Store eller kompliserte oppgaver blir mer håndterbare når de deles opp i mindre, målrettede deloppgaver.
For reiseplaneksempelet kan du dele opp målet slik:

* Flybestilling
* Hotellbestilling
* Bilutleie
* Personalisering

Deretter kan hver deloppgave håndteres av egne agenter eller prosesser. Én agent kan spesialisere seg på å finne de beste flytilbudene, en annen kan fokusere på hotellbestillinger, og så videre. En koordinerende eller «nedstrøms» agent kan deretter sette sammen resultatene til én helhetlig reiseplan for sluttbrukeren.

Denne modulære tilnærmingen gjør det også mulig å forbedre løsningen trinnvis. Du kan for eksempel legge til spesialiserte agenter for matanbefalinger eller forslag til lokale aktiviteter og forbedre reiseplanen over tid.

### Strukturert utdata

Store språkmodeller (LLM-er) kan generere strukturert utdata (f.eks. JSON) som er enklere for nedstrømsagenter eller -tjenester å tolke og behandle. Dette er spesielt nyttig i en kontekst med flere agenter, der vi kan iverksette oppgavene etter at planleggingsresultatet er mottatt.

Følgende Python-kode viser en enkel planleggingsagent som deler et mål opp i deloppgaver og genererer en strukturert plan:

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

### Planleggingsagent med orkestrering av flere agenter

I dette eksempelet mottar en Semantic Router Agent en brukerforespørsel (f.eks. «Jeg trenger en hotellplan for reisen min.»).

Planleggeren gjør deretter følgende:

* Mottar hotellplanen: Planleggeren tar brukerens melding og genererer, basert på en systeminstruksjon (som inkluderer tilgjengelig informasjon om agentene), en strukturert reiseplan.
* Lister opp agenter og verktøyene deres: Agentregisteret inneholder en liste over agenter (f.eks. for fly, hotell, bilutleie og aktiviteter) samt funksjonene eller verktøyene de tilbyr.
* Sender planen til de aktuelle agentene: Avhengig av antallet deloppgaver sender planleggeren enten meldingen direkte til en egen agent (for scenarier med én enkelt oppgave) eller koordinerer via en gruppechatansvarlig for samarbeid mellom flere agenter.
* Oppsummerer resultatet: Til slutt oppsummerer planleggeren den genererte planen for å gjøre den tydelig.
Følgende Python-kodeeksempel illustrerer disse trinnene:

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

Nedenfor ser du resultatet fra den forrige koden. Deretter kan du bruke denne strukturerte utdataen til å rute til `assigned_agent` og oppsummere reiseplanen for sluttbrukeren.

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

Fullfør [oppsettet av Foundry-notatblokken](../00-course-setup/README.md#verify-your-setup), og kjør deretter [planleggingsnotatblokken](./code_samples/07-python-agent-framework.ipynb). Bestillingsverktøyene er simulerte; du trenger ingen påloggingsinformasjon for reisetjenester.

### Iterativ planlegging

Noen oppgaver krever fram og tilbake eller ny planlegging, der resultatet av én deloppgave påvirker den neste. Hvis agenten for eksempel oppdager et uventet dataformat når den bestiller fly, må den kanskje tilpasse strategien før den går videre til hotellbestillinger.

I tillegg kan tilbakemeldinger fra brukeren (f.eks. at et menneske bestemmer seg for at det foretrekker en tidligere flyavgang) utløse en delvis ny planlegging. Denne dynamiske, iterative tilnærmingen sikrer at den endelige løsningen samsvarer med begrensninger i den virkelige verden og brukernes skiftende preferanser.

f.eks. kodeeksempel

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

Hvis du vil ha mer omfattende planlegging, kan du se nærmere på Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogginnlegg</a> om hvordan komplekse oppgaver kan løses.

## Oppsummering

I denne artikkelen har vi sett på et eksempel på hvordan vi kan lage en planlegger som dynamisk kan velge blant de definerte agentene som er tilgjengelige. Planleggerens utdata deler oppgavene opp og tilordner agentene slik at oppgavene kan utføres. Det forutsettes at agentene har tilgang til funksjonene/og verktøyene som trengs for å utføre oppgaven. I tillegg til agentene kan du inkludere andre mønstre, som refleksjon, oppsummering og rundebasert chat, for å tilpasse løsningen ytterligere.

## Flere ressurser

Magentic One – et generalistisk system med flere agenter for å løse komplekse oppgaver, som har oppnådd imponerende resultater på flere krevende agentbaserte referansetester. Referanse: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. I denne implementeringen lager orkestratoren oppgavespesifikke planer og delegerer oppgavene til de tilgjengelige agentene. I tillegg til planlegging bruker orkestratoren også en sporingsmekanisme for å overvåke framdriften og planlegge på nytt ved behov.

### Flere spørsmål om planleggingsdesignmønsteret?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Forrige leksjon

[Bygge pålitelige AI-agenter](../06-building-trustworthy-agents/README.md)

## Neste leksjon

[Designmønster for flere agenter](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->