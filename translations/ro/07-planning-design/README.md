[![Modelul de proiectare a planificării](../../../translated_images/ro/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Proiectarea planificării

## Introducere

Această lecție va aborda

* Definirea unui obiectiv general clar și împărțirea unei sarcini complexe în sarcini ușor de gestionat.
* Valorificarea rezultatelor structurate pentru răspunsuri mai fiabile și prelucrabile automat.
* Aplicarea unei abordări bazate pe evenimente pentru a gestiona sarcini dinamice și intrări neașteptate.

## Obiective de învățare

După finalizarea acestei lecții, veți înțelege cum să:

* Identificați și stabiliți un obiectiv general pentru un agent AI, asigurându-vă că știe clar ce trebuie realizat.
* Descompuneți o sarcină complexă în subt sarcini ușor de gestionat și să le organizați într-o succesiune logică.
* Dotați agenții cu instrumentele potrivite (de exemplu, instrumente de căutare sau de analiză a datelor), să decideți când și cum sunt utilizate și să gestionați situațiile neașteptate care apar.
* Evaluați rezultatele subt sarcinilor, să măsurați performanța și să repetați acțiunile pentru a îmbunătăți rezultatul final.

## Definirea obiectivului general și împărțirea unei sarcini

![Definirea obiectivelor și a sarcinilor](../../../translated_images/ro/defining-goals-tasks.d70439e19e37c47a.webp)

Majoritatea sarcinilor din lumea reală sunt prea complexe pentru a fi abordate dintr-un singur pas. Un agent AI are nevoie de un obiectiv concis care să-i ghideze planificarea și acțiunile. De exemplu, luați în considerare obiectivul:

    "Generate a 3-day travel itinerary."

Deși este simplu de formulat, obiectivul trebuie totuși rafinat. Cu cât obiectivul este mai clar, cu atât agentul (și orice colaboratori umani) se pot concentra mai bine asupra obținerii rezultatului potrivit, cum ar fi crearea unui itinerar complet, cu opțiuni de zbor, recomandări de hoteluri și sugestii de activități.

### Descompunerea sarcinilor

Sarcinile ample sau complexe devin mai ușor de gestionat atunci când sunt împărțite în subt sarcini mai mici, orientate spre obiective.
Pentru exemplul itinerarului de călătorie, puteți descompune obiectivul astfel:

* Rezervarea zborurilor
* Rezervarea hotelului
* Închirierea unei mașini
* Personalizare

Fiecare subt sarcină poate fi apoi abordată de agenți sau procese dedicate. Un agent s-ar putea specializa în căutarea celor mai bune oferte de zbor, altul s-ar putea ocupa de rezervările la hotel și așa mai departe. Un agent coordonator sau „din aval” poate apoi să compileze aceste rezultate într-un itinerar unitar, destinat utilizatorului final.

Această abordare modulară permite și îmbunătățiri treptate. De exemplu, puteți adăuga agenți specializați pentru recomandări culinare sau sugestii de activități locale și puteți rafina itinerarul în timp.

### Rezultatul structurat

Modelele lingvistice mari (LLM-uri) pot genera rezultate structurate (de exemplu, JSON), care sunt mai ușor de analizat și prelucrat de agenții sau serviciile din aval. Acest lucru este deosebit de util într-un context cu mai mulți agenți, în care putem executa aceste sarcini după primirea rezultatului planificării.

Următorul fragment de cod Python demonstrează un agent simplu de planificare care descompune un obiectiv în subt sarcini și generează un plan structurat:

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

### Agent de planificare cu orchestrare multi-agent

În acest exemplu, un agent de rutare semantică primește o solicitare de la utilizator (de exemplu, „Am nevoie de un plan de cazare pentru călătoria mea.”).

Apoi, planificatorul:

* Primește planul de cazare: planificatorul preia mesajul utilizatorului și, pe baza unei solicitări de sistem (care include detalii despre agenții disponibili), generează un plan de călătorie structurat.
* Enumeră agenții și instrumentele acestora: registrul agenților conține o listă de agenți (de exemplu, pentru zboruri, hoteluri, închirieri auto și activități), împreună cu funcțiile sau instrumentele pe care le oferă.
* Direcționează planul către agenții corespunzători: în funcție de numărul de subt sarcini, planificatorul fie trimite mesajul direct unui agent dedicat (în cazul scenariilor cu o singură sarcină), fie coordonează activitatea prin intermediul unui manager de chat de grup pentru colaborarea multi-agent.
* Rezumă rezultatul: în final, planificatorul rezumă planul generat pentru claritate.
Următorul exemplu de cod Python ilustrează acești pași:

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

Următorul este rezultatul codului anterior, iar apoi puteți folosi acest rezultat structurat pentru a-l direcționa către `assigned_agent` și pentru a rezuma planul de călătorie destinat utilizatorului final.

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

Finalizați [configurarea notebookului Foundry](../00-course-setup/README.md#verify-your-setup), apoi rulați [notebookul de planificare](./code_samples/07-python-agent-framework.ipynb). Instrumentele sale de rezervare sunt simulate; nu sunt necesare acreditări pentru servicii de călătorie.

### Planificare iterativă

Unele sarcini necesită comunicare în mai multe etape sau replanificare, când rezultatul unei subt sarcini influențează următoarea. De exemplu, dacă agentul descoperă un format de date neașteptat în timp ce rezervă zborurile, poate fi nevoie să-și adapteze strategia înainte de a trece la rezervarea hotelurilor.

În plus, feedbackul utilizatorului (de exemplu, când o persoană decide că preferă un zbor mai devreme) poate declanșa o replanificare parțială. Această abordare dinamică și iterativă asigură că soluția finală se aliniază constrângerilor din lumea reală și preferințelor în continuă schimbare ale utilizatorilor.

de ex., cod demonstrativ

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

Pentru o planificare mai cuprinzătoare, consultați <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">articolul de pe blog</a> despre Magnetic One, destinat rezolvării sarcinilor complexe.

## Rezumat

În acest articol, am analizat un exemplu despre cum putem crea un planificator care poate selecta dinamic agenții disponibili definiți. Rezultatul planificatorului descompune sarcinile și atribuie agenții, astfel încât acestea să poată fi executate. Se presupune că agenții au acces la funcțiile/instrumentele necesare pentru îndeplinirea sarcinii. Pe lângă agenți, puteți include și alte tipare, precum reflecția, rezumarea și chatul de tip round-robin, pentru a personaliza în continuare soluția.

## Resurse suplimentare

Magentic One - Un sistem multi-agent generalist pentru rezolvarea sarcinilor complexe, care a obținut rezultate impresionante în mai multe evaluări dificile pentru agenți AI. Referință: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. În această implementare, orchestratorul creează planuri specifice sarcinilor și deleagă aceste sarcini agenților disponibili. Pe lângă planificare, orchestratorul folosește și un mecanism de urmărire pentru a monitoriza progresul sarcinii și a replănui după cum este necesar.

### Mai aveți întrebări despre modelul de proiectare a planificării?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările despre agenții AI.

## Lecția anterioară

[Crearea unor agenți AI de încredere](../06-building-trustworthy-agents/README.md)

## Lecția următoare

[Modelul de proiectare multi-agent](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->