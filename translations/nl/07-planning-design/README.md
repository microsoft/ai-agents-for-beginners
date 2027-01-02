[![Ontwerppatroon voor planning](../../../translated_images/nl/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Planning ontwerpen

## Inleiding

In deze les behandelen we

* Een duidelijk overkoepelend doel definiëren en een complexe taak opsplitsen in behapbare taken.
* Gestructureerde uitvoer benutten voor betrouwbaardere en machineleesbare antwoorden.
* Een gebeurtenisgestuurde aanpak toepassen voor dynamische taken en onverwachte invoer.

## Leerdoelen

Na afloop van deze les weet je hoe je:

* Een overkoepelend doel voor een AI-agent bepaalt en vaststelt, zodat deze duidelijk weet wat er moet worden bereikt.
* Een complexe taak opsplitst in behapbare subtaken en deze in een logische volgorde organiseert.
* Agents uitrust met de juiste hulpmiddelen (bijvoorbeeld zoekhulpmiddelen of hulpmiddelen voor data-analyse), bepaalt wanneer en hoe ze worden gebruikt en onverwachte situaties afhandelt.
* De resultaten van subtaken evalueert, prestaties meet en acties herhaalt om de uiteindelijke uitvoer te verbeteren.

## Het overkoepelende doel definiëren en een taak opsplitsen

![Doelen en taken definiëren](../../../translated_images/nl/defining-goals-tasks.d70439e19e37c47a.webp)

De meeste taken uit de praktijk zijn te complex om in één stap uit te voeren. Een AI-agent heeft een beknopt doel nodig om zijn planning en acties te sturen. Neem bijvoorbeeld het volgende doel:

    "Generate a 3-day travel itinerary."

Hoewel het eenvoudig is om dit doel te formuleren, moet het nog verder worden uitgewerkt. Hoe duidelijker het doel, hoe beter de agent (en eventuele menselijke samenwerkingspartners) zich kunnen richten op het behalen van het juiste resultaat, zoals een uitgebreide reisplanning met vluchtopties, hotelaanbevelingen en suggesties voor activiteiten.

### Een taak opsplitsen

Grote of ingewikkelde taken worden beter beheersbaar wanneer ze worden opgesplitst in kleinere, doelgerichte subtaken.
Voor het voorbeeld van de reisplanning kun je het doel opsplitsen in:

* Vlucht boeken
* Hotel boeken
* Auto huren
* Personalisatie

Elke subtaak kan vervolgens worden uitgevoerd door gespecialiseerde agents of processen. De ene agent kan zich bijvoorbeeld richten op het zoeken naar de beste vluchtdeals, terwijl een andere zich bezighoudt met hotelboekingen, enzovoort. Een coördinerende of ‘downstream’-agent kan deze resultaten vervolgens samenvoegen tot één samenhangende reisplanning voor de eindgebruiker.

Deze modulaire aanpak maakt ook stapsgewijze verbeteringen mogelijk. Je kunt bijvoorbeeld gespecialiseerde agents toevoegen voor restaurantaanbevelingen of suggesties voor lokale activiteiten en de reisplanning geleidelijk verfijnen.

### Gestructureerde uitvoer

Grote taalmodellen (LLM's) kunnen gestructureerde uitvoer genereren (bijvoorbeeld JSON) die downstream-agents of -services gemakkelijker kunnen parseren en verwerken. Dit is vooral nuttig in een context met meerdere agents, waarin we deze taken kunnen uitvoeren zodra de planningsuitvoer is ontvangen.

Het volgende Python-fragment laat zien hoe een eenvoudige planningsagent een doel opsplitst in subtaken en een gestructureerd plan genereert:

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

### Planningsagent met orkestratie van meerdere agents

In dit voorbeeld ontvangt een Semantic Router Agent een gebruikersverzoek (bijvoorbeeld: "Ik heb een hotelplan nodig voor mijn reis.").

De planner doet vervolgens het volgende:

* Ontvangt het hotelplan: de planner neemt het bericht van de gebruiker en genereert op basis van een systeemprompt (met informatie over de beschikbare agents)een gestructureerd reisplan.
* Geeft agents en hun hulpmiddelen weer: het agentregister bevat een lijst met agents (bijvoorbeeld voor vluchten, hotels, autoverhuur en activiteiten) en de functies of hulpmiddelen die ze aanbieden.
* Stuurt het plan door naar de betreffende agents: afhankelijk van het aantal subtaken stuurt de planner het bericht rechtstreeks naar een gespecialiseerde agent (voor situaties met één taak) of coördineert hij de samenwerking tussen meerdere agents via een groepschatbeheerder.
* Vat het resultaat samen: tot slot vat de planner het gegenereerde plan samen voor meer duidelijkheid.
Het volgende Python-codevoorbeeld illustreert deze stappen:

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

Hieronder staat de uitvoer van de vorige code. Je kunt deze gestructureerde uitvoer vervolgens gebruiken om door te sturen naar `assigned_agent` en de reisplanning samen te vatten voor de eindgebruiker.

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

Voltooi de [configuratie van de Foundry-notebook](../00-course-setup/README.md#verify-your-setup), voer daarna de [planningsnotebook](./code_samples/07-python-agent-framework.ipynb)uit. De boekingshulpmiddelen zijn gesimuleerd; er zijn geen inloggegevens voor een reisservice nodig.

### Iteratieve planning

Voor sommige taken is heen-en-weer communiceren of opnieuw plannen nodig, waarbij het resultaat van de ene subtaak invloed heeft op de volgende. Als de agent bijvoorbeeld tijdens het boeken van vluchten een onverwacht gegevensformaat ontdekt, moet hij mogelijk zijn aanpak aanpassen voordat hij verdergaat met het boeken van hotels.

Ook feedback van de gebruiker (bijvoorbeeld wanneer iemand besluit dat die liever een eerdere vlucht neemt) kan leiden tot een gedeeltelijke herplanning. Deze dynamische, iteratieve aanpak zorgt ervoor dat de uiteindelijke oplossing aansluit op beperkingen uit de praktijk en veranderende gebruikersvoorkeuren.

bijvoorbeeld de voorbeeldcode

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

Bekijk Magnetic One voor uitgebreidere planningsmogelijkheden <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogbericht</a> voor het oplossen van complexe taken.

## Samenvatting

In dit artikel hebben we een voorbeeld bekeken van hoe we een planner kunnen maken die dynamisch de beschikbare agents selecteert. De uitvoer van de planner splitst de taken op en wijst ze toe aan agents, zodat ze kunnen worden uitgevoerd. Er wordt van uitgegaan dat de agents toegang hebben tot de functies/hulpmiddelen die nodig zijn om de taak uit te voeren. Naast agents kun je ook andere patronen opnemen, zoals reflectie, samenvatten en round-robin-chat, om de oplossing verder aan te passen.

## Aanvullende informatie

Magentic One is een veelzijdig systeem met meerdere agents voor het oplossen van complexe taken en heeft indrukwekkende resultaten behaald op verschillende uitdagende benchmarks voor agents. Referentie: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. In deze implementatie maakt de orkestrator taakspecifieke plannen en delegeert hij deze taken aan de beschikbare agents. Naast planning gebruikt de orkestrator ook een volgmechanisme om de voortgang van de taak te bewaken en waar nodig opnieuw te plannen.

### Heb je meer vragen over het ontwerppatroon voor planning?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Vorige les

[Betrouwbare AI-agents bouwen](../06-building-trustworthy-agents/README.md)

## Volgende les

[Ontwerppatroon voor meerdere agents](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->