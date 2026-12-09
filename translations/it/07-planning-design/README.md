[![Pattern di progettazione della pianificazione](../../../translated_images/it/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# Progettazione della pianificazione

## Introduzione

In questa lezione vedremo

* Definire un obiettivo generale chiaro e suddividere un’attività complessa in attività gestibili.
* Sfruttare un output strutturato per ottenere risposte più affidabili e leggibili dalle macchine.
* Applicare un approccio basato sugli eventi per gestire attività dinamiche e input imprevisti.

## Obiettivi di apprendimento

Al termine di questa lezione, avrai acquisito una comprensione di come:

* Identificare e definire un obiettivo generale per un agente IA, assicurandosi che sappia chiaramente cosa deve raggiungere.
* Scomporre un’attività complessa in sottoattività gestibili e organizzarle in una sequenza logica.
* Fornire agli agenti gli strumenti giusti (ad es. strumenti di ricerca o di analisi dei dati), decidere quando e come utilizzarli e gestire le situazioni impreviste che si presentano.
* Valutare i risultati delle sottoattività, misurare le prestazioni e iterare sulle azioni per migliorare l’output finale.

## Definire l’obiettivo generale e scomporre un’attività

![Definire obiettivi e attività](../../../translated_images/it/defining-goals-tasks.d70439e19e37c47a.webp)

La maggior parte delle attività del mondo reale è troppo complessa per essere affrontata in un solo passaggio. Un agente IA ha bisogno di un obiettivo conciso che guidi la pianificazione e le azioni. Ad esempio, considera l’obiettivo:

    "Generate a 3-day travel itinerary."

Anche se è semplice da esprimere, richiede comunque di essere perfezionato. Più l’obiettivo è chiaro, meglio l’agente (e gli eventuali collaboratori umani) può concentrarsi sul raggiungimento del risultato giusto, ad esempio creando un itinerario completo con opzioni di volo, consigli sugli hotel e suggerimenti di attività.

### Scomposizione delle attività

Le attività ampie o complesse diventano più gestibili quando vengono suddivise in sottoattività più piccole e orientate a un obiettivo.
Per l’esempio dell’itinerario di viaggio, potresti scomporre l’obiettivo in:

* Prenotazione dei voli
* Prenotazione dell’hotel
* Noleggio auto
* Personalizzazione

Ogni sottoattività può quindi essere gestita da agenti o processi dedicati. Un agente potrebbe essere specializzato nella ricerca delle migliori offerte sui voli, un altro occuparsi delle prenotazioni alberghiere e così via. Un agente di coordinamento o “a valle” può quindi raccogliere questi risultati in un unico itinerario coerente per l’utente finale.

Questo approccio modulare consente anche miglioramenti incrementali. Ad esempio, potresti aggiungere agenti specializzati in consigli gastronomici o suggerimenti di attività locali e perfezionare l’itinerario nel tempo.

### Output strutturato

I modelli linguistici di grandi dimensioni (LLM) possono generare output strutturati (ad es. JSON), più facili da analizzare ed elaborare per gli agenti o i servizi a valle. Ciò è particolarmente utile in un contesto multi-agente, in cui possiamo eseguire queste attività dopo aver ricevuto l’output della pianificazione.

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

In questo esempio, un agente di routing semantico riceve una richiesta dell’utente (ad es. «Ho bisogno di un piano alberghiero per il mio viaggio»).

Il pianificatore quindi:

* Riceve il piano alberghiero: il pianificatore acquisisce il messaggio dell’utente e, sulla base di un prompt di sistema (che include i dettagli degli agenti disponibili), genera un piano di viaggio strutturato.
* Elenca gli agenti e i relativi strumenti: il registro degli agenti contiene un elenco di agenti (ad es. per voli, hotel, noleggio auto e attività), insieme alle funzioni o agli strumenti che offrono.
* Indirizza il piano agli agenti corrispondenti: a seconda del numero di sottoattività, il pianificatore invia il messaggio direttamente a un agente dedicato (negli scenari con una sola attività) oppure coordina il lavoro tramite un gestore di chat di gruppo per la collaborazione multi-agente.
* Riassume il risultato: infine, il pianificatore riassume il piano generato per renderlo chiaro.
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

Di seguito è riportato l’output del codice precedente; puoi quindi usare questo output strutturato per indirizzare a `assigned_agent` e riassumere il piano di viaggio per l’utente finale.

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

Completa la [configurazione del notebook Foundry](../00-course-setup/README.md#verify-your-setup), quindi esegui il [notebook di pianificazione](./code_samples/07-python-agent-framework.ipynb). Gli strumenti di prenotazione sono simulati; non sono necessarie credenziali per i servizi di viaggio.

### Pianificazione iterativa

Alcune attività richiedono uno scambio continuo o una nuova pianificazione, in cui il risultato di una sottoattività influenza quella successiva. Ad esempio, se durante la prenotazione dei voli l’agente rileva un formato di dati imprevisto, potrebbe dover adattare la propria strategia prima di passare alle prenotazioni alberghiere.

Inoltre, il feedback dell’utente (ad es. una persona che decide di preferire un volo più anticipato) può attivare una ripianificazione parziale. Questo approccio dinamico e iterativo assicura che la soluzione finale sia in linea con i vincoli del mondo reale e con le preferenze in evoluzione dell’utente.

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

Per una pianificazione più completa, dai un’occhiata al <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">post sul blog</a> di Magnetic One dedicato alla risoluzione di attività complesse.

## Riepilogo

In questo articolo abbiamo visto un esempio di come creare un pianificatore in grado di selezionare dinamicamente gli agenti disponibili definiti. L’output del pianificatore scompone le attività e assegna gli agenti affinché possano essere eseguite. Si presuppone che gli agenti abbiano accesso alle funzioni e agli strumenti necessari per svolgere l’attività. Oltre agli agenti, puoi includere altri pattern, come la riflessione, la sintesi e la chat round robin, per personalizzare ulteriormente.

## Risorse aggiuntive

Magentic One - Un sistema multi-agente generalista per la risoluzione di attività complesse, che ha ottenuto risultati impressionanti in diversi benchmark impegnativi per agenti IA. Riferimento: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. In questa implementazione, l’orchestratore crea piani specifici per le attività e le delega agli agenti disponibili. Oltre alla pianificazione, l’orchestratore impiega anche un meccanismo di tracciamento per monitorare i progressi dell’attività e ripianificare quando necessario.

### Hai altre domande sul pattern di progettazione della pianificazione?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare agli orari di ricevimento e trovare risposte alle tue domande sugli agenti IA.

## Lezione precedente

[Creare agenti IA affidabili](../06-building-trustworthy-agents/README.md)

## Lezione successiva

[Pattern di progettazione multi-agente](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->