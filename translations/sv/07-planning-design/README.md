[![Planeringsdesignmönster](../../../translated_images/sv/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klicka på bilden ovan för att se en video av den här lektionen)_

# Planeringsdesign

## Introduktion

Den här lektionen tar upp

* Att definiera ett tydligt övergripande mål och dela upp en komplex uppgift i hanterbara deluppgifter.
* Att utnyttja strukturerade utdata för mer tillförlitliga och maskinläsbara svar.
* Att använda ett händelsestyrt tillvägagångssätt för att hantera dynamiska uppgifter och oväntade indata.

## Lärandemål

När du har slutfört den här lektionen kommer du att förstå hur man:

* Identifierar och fastställer ett övergripande mål för en AI-agent, så att den tydligt vet vad som ska uppnås.
* Delar upp en komplex uppgift i hanterbara deluppgifter och ordnar dem i en logisk sekvens.
* Utrustar agenter med rätt verktyg (t.ex. sökverktyg eller dataanalysverktyg), avgör när och hur de ska användas och hanterar oväntade situationer som uppstår.
* Utvärderar resultat från deluppgifter, mäter prestanda och itererar kring åtgärder för att förbättra slutresultatet.

## Definiera det övergripande målet och dela upp en uppgift

![Definiera mål och uppgifter](../../../translated_images/sv/defining-goals-tasks.d70439e19e37c47a.webp)

De flesta uppgifter i verkligheten är för komplexa för att lösas i ett enda steg. En AI-agent behöver ett koncist mål som vägleder dess planering och åtgärder. Tänk till exempel på målet:

    "Generate a 3-day travel itinerary."

Även om det är enkelt att formulera behöver det fortfarande preciseras. Ju tydligare målet är, desto bättre (både agenten) och eventuella mänskliga samarbetspartner kan fokusera på att uppnå rätt resultat, till exempel att skapa en omfattande resplan med flygalternativ, hotellrekommendationer och förslag på aktiviteter.

### Uppgiftsuppdelning

Stora eller komplicerade uppgifter blir mer hanterbara när de delas upp i mindre, målinriktade deluppgifter.
För exemplet med resplanen kan du dela upp målet i följande delar:

* Flygbokning
* Hotellbokning
* Biluthyrning
* Personanpassning

Varje deluppgift kan sedan hanteras av särskilda agenter eller processer. En agent kan specialisera sig på att söka efter de bästa flygerbjudandena, en annan fokuserar på hotellbokningar och så vidare. En samordnande, eller ”nedströms”, agent kan sedan sammanställa resultaten till en sammanhängande resplan för slutanvändaren.

Det här modulära tillvägagångssättet möjliggör också stegvisa förbättringar. Du kan till exempel lägga till specialiserade agenter för matrekommendationer eller förslag på lokala aktiviteter och förfina resplanen över tid.

### Strukturerade utdata

Stora språkmodeller (LLM:er) kan generera strukturerade utdata (t.ex. JSON) som är enklare för nedströmsagenter eller tjänster att tolka och bearbeta. Detta är särskilt användbart i ett sammanhang med flera agenter, där vi kan utföra dessa uppgifter när planeringsutdata har tagits emot.

Följande Python-kodexempel visar en enkel planeringsagent som delar upp ett mål i deluppgifter och genererar en strukturerad plan:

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

### Planeringsagent med orkestrering av flera agenter

I det här exemplet tar en Semantic Router-agent emot en användarförfrågan (t.ex. ”Jag behöver en hotellplan för min resa.”).

Planeraren gör sedan följande:

* Tar emot hotellplanen: Planeraren tar användarens meddelande och genererar, baserat på en systemprompt (med information om tillgängliga agenter), en strukturerad resplan.
* Visar agenterna och deras verktyg: Agentregistret innehåller en lista över agenter (t.ex. för flyg, hotell, biluthyrning och aktiviteter) samt funktionerna eller verktygen som de tillhandahåller.
* Vidarebefordrar planen till respektive agenter: Beroende på antalet deluppgifter skickar planeraren antingen meddelandet direkt till en särskild agent (för situationer med en enda uppgift) eller samordnar via en gruppchattshanterare för samarbete mellan flera agenter.
* Sammanfattar resultatet: Slutligen sammanfattar planeraren den genererade planen så att den blir tydlig.
Följande Python-kodexempel illustrerar dessa steg:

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

Här är utdata från föregående kod. Du kan sedan använda dessa strukturerade utdata för att dirigera till `assigned_agent` och sammanfatta resplanen för slutanvändaren.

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

Slutför [konfigurationen av Foundry-anteckningsboken](../00-course-setup/README.md#verify-your-setup)och kör sedan [planeringsanteckningsboken](./code_samples/07-python-agent-framework.ipynb). Bokningsverktygen är simulerade; du behöver inga autentiseringsuppgifter för resetjänster.

### Iterativ planering

Vissa uppgifter kräver fram och tillbaka-kommunikation eller omplanering, där resultatet av en deluppgift påverkar nästa. Om agenten till exempel upptäcker ett oväntat dataformat när den bokar flyg kan den behöva anpassa sin strategi innan den går vidare till hotellbokningar.

Dessutom kan användarfeedback (t.ex. att en människa bestämmer sig för att hon föredrar ett tidigare flyg) utlösa en partiell omplanering. Det här dynamiska, iterativa tillvägagångssättet säkerställer att den slutliga lösningen stämmer överens med verkliga begränsningar och föränderliga användarpreferenser.

t.ex. kodexempel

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

För mer omfattande planering kan du läsa mer om Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogginlägget</a> om hur komplexa uppgifter kan lösas.

## Sammanfattning

I den här artikeln har vi tittat på ett exempel på hur vi kan skapa en planerare som dynamiskt väljer bland de tillgängliga definierade agenterna. Planerarens utdata delar upp uppgifterna och tilldelar dem till agenterna, så att de kan utföras. Det förutsätts att agenterna har åtkomst till de funktioner/och verktyg som krävs för att utföra uppgiften. Utöver agenterna kan du inkludera andra mönster, som reflektion, sammanfattning och rundabordschatt, för att anpassa lösningen ytterligare.

## Ytterligare resurser

Magentic One – ett generalistiskt system med flera agenter för att lösa komplexa uppgifter, som har uppnått imponerande resultat på flera utmanande agentbaserade riktmärken. Referens: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. I den här implementeringen skapar orkestratorn uppgiftsspecifika planer och delegerar uppgifterna till de tillgängliga agenterna. Utöver planeringen använder orkestratorn även en spårningsmekanism för att övervaka uppgiftens förlopp och planera om vid behov.

### Har du fler frågor om planeringsdesignmönstret?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i mottagningstider och få svar på dina frågor om AI-agenter.

## Föregående lektion

[Bygga pålitliga AI-agenter](../06-building-trustworthy-agents/README.md)

## Nästa lektion

[Designmönster för flera agenter](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->