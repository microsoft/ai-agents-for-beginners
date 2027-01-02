[![Pattern di progettazione della pianificazione](../../../translated_images/it/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_

# Progettazione della pianificazione

## Introduzione

Questa lezione tratterà i seguenti argomenti

* Definire un obiettivo complessivo chiaro e suddividere un'attività complessa in attività gestibili.
* Sfruttare output strutturati per ottenere risposte più affidabili e leggibili dalle macchine.
* Applicare un approccio basato sugli eventi per gestire attività dinamiche e input imprevisti.

## Obiettivi di apprendimento

Al termine di questa lezione, avrai acquisito familiarità con i seguenti argomenti:

* Identificare e definire un obiettivo complessivo per un agente IA, assicurandosi che sappia chiaramente cosa deve raggiungere.
* Scomporre un'attività complessa in sottoattività gestibili e organizzarle in una sequenza logica.
* Dotare gli agenti degli strumenti giusti (ad es. strumenti di ricerca o di analisi dei dati), decidere quando e come utilizzarli e gestire le situazioni impreviste che si verificano.
* Valutare i risultati delle sottoattività, misurare le prestazioni e iterare sulle azioni per migliorare il risultato finale.

## Definire l'obiettivo complessivo e scomporre un'attività

![Definizione di obiettivi e attività](../../../translated_images/it/defining-goals-tasks.d70439e19e37c47a.webp)

La maggior parte delle attività del mondo reale è troppo complessa per essere affrontata in un solo passaggio. Un agente IA ha bisogno di un obiettivo conciso che guidi la pianificazione e le azioni. Consideriamo, ad esempio, il seguente obiettivo:

    "Generate a 3-day travel itinerary."

Sebbene sia semplice da enunciare, richiede comunque di essere precisato. Più l'obiettivo è chiaro, meglio l'agente (e gli eventuali collaboratori umani) possono concentrarsi sul raggiungimento del risultato desiderato, ad esempio creando un itinerario completo con opzioni di volo, consigli sugli hotel e suggerimenti di attività.

### Scomposizione delle attività

Le attività ampie o complesse diventano più gestibili se suddivise in sottoattività più piccole e orientate a un obiettivo.
Per l'esempio dell'itinerario di viaggio, potresti scomporre l'obiettivo in:

* Prenotazione dei voli
* Prenotazione dell'hotel
* Noleggio auto
* Personalizzazione

Ogni sottoattività può quindi essere gestita da agenti o processi dedicati. Un agente potrebbe specializzarsi nella ricerca delle migliori offerte di volo, un altro occuparsi delle prenotazioni alberghiere e così via. Un agente di coordinamento, o «a valle», può quindi riunire questi risultati in un unico itinerario coerente da presentare all'utente finale.

Questo approccio modulare consente anche miglioramenti graduali. Ad esempio, potresti aggiungere agenti specializzati nei consigli gastronomici o nei suggerimenti di attività locali e perfezionare l'itinerario nel tempo.

### Output strutturato

I modelli linguistici di grandi dimensioni ((LLM)) possono generare output strutturati (ad es. JSON) più facili da analizzare ed elaborare per gli agenti o i servizi a valle. Ciò è particolarmente utile in un contesto multi-agente, in cui possiamo eseguire queste attività una volta ricevuto l'output della pianificazione.

Il seguente frammento di codice Python mostra un semplice agente di pianificazione che scompone un obiettivo in sottoattività e genera un piano strutturato:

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

### Agente di pianificazione con orchestrazione multi-agente

In questo esempio, un agente Semantic Router riceve una richiesta dell'utente (ad es. «Mi serve un piano per l'hotel durante il mio viaggio.»).

Il planner quindi:

* Riceve il piano dell'hotel: il planner acquisisce il messaggio dell'utente e, sulla base di un prompt di sistema (che include i dettagli degli agenti disponibili), genera un piano di viaggio strutturato.
* Elenca gli agenti e i relativi strumenti: il registro degli agenti contiene un elenco di agenti (ad es. per voli, hotel, noleggio auto e attività) insieme alle funzioni o agli strumenti offerti.
* Instrada il piano agli agenti corrispondenti: a seconda del numero di sottoattività, il planner invia il messaggio direttamente a un agente dedicato (nei casi con una sola attività) oppure coordina le operazioni tramite un gestore di chat di gruppo per la collaborazione multi-agente.
* Riassume il risultato: infine, il planner riassume il piano generato per maggiore chiarezza.
Il seguente esempio di codice Python illustra questi passaggi:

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

Di seguito è riportato l'output del codice precedente; puoi quindi usare questo output strutturato per instradare verso `assigned_agent` e riassumere il piano di viaggio per l'utente finale.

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

Completa la [configurazione del notebook Foundry](../00-course-setup/README.md#verify-your-setup), quindi esegui il [notebook di pianificazione](./code_samples/07-python-agent-framework.ipynb). Gli strumenti di prenotazione sono simulati: non sono necessarie credenziali di servizi di viaggio.

### Pianificazione iterativa

Alcune attività richiedono un processo iterativo o una nuova pianificazione, in cui il risultato di una sottoattività influisce su quella successiva. Ad esempio, se durante la prenotazione dei voli l'agente rileva un formato di dati imprevisto, potrebbe dover adattare la propria strategia prima di passare alla prenotazione degli hotel.

Inoltre, il feedback dell'utente (ad es. una persona che decide di preferire un volo più presto) può attivare una ripianificazione parziale. Questo approccio dinamico e iterativo garantisce che la soluzione finale sia conforme ai vincoli del mondo reale e alle preferenze in evoluzione dell'utente.

ad es. codice di esempio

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

Per una pianificazione più completa, dai un'occhiata a Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">articolo del blog</a> per risolvere attività complesse.

## Riepilogo

In questo articolo abbiamo esaminato un esempio di come creare un planner in grado di selezionare dinamicamente gli agenti disponibili. L'output del planner scompone le attività e assegna gli agenti affinché possano essere eseguite. Si presume che gli agenti abbiano accesso alle funzioni/e agli strumenti necessari per svolgere l'attività. Oltre agli agenti, è possibile includere altri pattern, come reflection, summarizer e round robin chat, per personalizzare ulteriormente.

## Risorse aggiuntive

Magentic One è un sistema multi-agente generalista per la risoluzione di attività complesse e ha ottenuto risultati notevoli in diversi benchmark impegnativi per agenti. Riferimento: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. In questa implementazione, l'orchestratore crea piani specifici per le attività e le delega agli agenti disponibili. Oltre alla pianificazione, l'orchestratore utilizza anche un meccanismo di monitoraggio per seguire l'avanzamento dell'attività e ripianificarla quando necessario.

### Hai altre domande sul pattern di progettazione della pianificazione?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare agli orari di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Lezione precedente

[Creazione di agenti IA affidabili](../06-building-trustworthy-agents/README.md)

## Lezione successiva

[Pattern di progettazione multi-agente](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->