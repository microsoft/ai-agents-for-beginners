[![Planungs-Entwurfsmuster](../../../translated_images/de/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Planungsentwurf

## Einführung

In dieser Lektion geht es um

* Ein klares Gesamtziel definieren und eine komplexe Aufgabe in überschaubare Teilaufgaben aufteilen.
* Strukturierte Ausgaben für zuverlässigere und maschinenlesbare Antworten nutzen.
* Einen ereignisgesteuerten Ansatz anwenden, um dynamische Aufgaben und unerwartete Eingaben zu bewältigen.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie:

* Ein Gesamtziel für einen KI-Agenten festlegen und sicherstellen, dass er klar versteht, was erreicht werden soll.
* Eine komplexe Aufgabe in überschaubare Teilaufgaben zerlegen und in einer logischen Reihenfolge anordnen.
* Agenten mit den passenden Tools (z. B. Suchtools oder Datenanalysetools) ausstatten, entscheiden, wann und wie sie eingesetzt werden, und mit unerwarteten Situationen umgehen.
* Ergebnisse von Teilaufgaben bewerten, die Leistung messen und Aktionen wiederholen, um die endgültige Ausgabe zu verbessern.

## Das Gesamtziel definieren und eine Aufgabe aufteilen

![Ziele und Aufgaben definieren](../../../translated_images/de/defining-goals-tasks.d70439e19e37c47a.webp)

Die meisten Aufgaben in der Praxis sind zu komplex, um sie in einem einzigen Schritt zu bewältigen. Ein KI-Agent benötigt ein prägnantes Ziel, an dem er seine Planung und Aktionen ausrichten kann. Betrachten Sie beispielsweise folgendes Ziel:

    "Generate a 3-day travel itinerary."

Auch wenn es einfach zu formulieren ist, muss es noch präzisiert werden. Je klarer das Ziel ist, desto besser können sich der Agent (und alle menschlichen Mitwirkenden) darauf konzentrieren, das richtige Ergebnis zu erreichen, etwa einen umfassenden Reiseplan mit Flugoptionen, Hotelempfehlungen und Vorschlägen für Aktivitäten zu erstellen.

### Aufgabenzerlegung

Große oder komplexe Aufgaben lassen sich leichter bewältigen, wenn sie in kleinere, zielorientierte Teilaufgaben aufgeteilt werden.
Beim Beispiel eines Reiseplans könnten Sie das Ziel in folgende Teilaufgaben zerlegen:

* Flugbuchung
* Hotelbuchung
* Mietwagenbuchung
* Personalisierung

Jede Teilaufgabe kann dann von spezialisierten Agenten oder Prozessen übernommen werden. Ein Agent könnte sich darauf spezialisieren, die besten Flugangebote zu finden, ein anderer sich auf Hotelbuchungen konzentrieren und so weiter. Ein koordinierender oder „nachgelagerter“ Agent kann diese Ergebnisse anschließend zu einem zusammenhängenden Reiseplan für den Endnutzer zusammenführen.

Dieser modulare Ansatz ermöglicht auch schrittweise Erweiterungen. Sie könnten beispielsweise spezialisierte Agenten für Essensempfehlungen oder Vorschläge für lokale Aktivitäten hinzufügen und den Reiseplan im Laufe der Zeit verfeinern.

### Strukturierte Ausgabe

Große Sprachmodelle (LLMs) können strukturierte Ausgaben (z. B. JSON) generieren, die sich von nachgelagerten Agenten oder Diensten leichter analysieren und verarbeiten lassen. Dies ist besonders in einem Multi-Agenten-Kontext nützlich, in dem wir diese Aufgaben ausführen können, sobald die Planungsausgabe vorliegt.

Das folgende Python-Codebeispiel zeigt einen einfachen Planungsagenten, der ein Ziel in Teilaufgaben zerlegt und einen strukturierten Plan erstellt:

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

### Planungsagent mit Multi-Agenten-Orchestrierung

In diesem Beispiel erhält ein semantischer Router-Agent eine Benutzeranfrage (z. B. „Ich brauche einen Hotelplan für meine Reise.“).

Der Planer führt dann folgende Schritte aus:

* Empfängt den Hotelplan: Der Planer verarbeitet die Nachricht des Benutzers und erstellt auf Grundlage einer Systemaufforderung (einschließlich der verfügbaren Agentendetails) einen strukturierten Reiseplan.
* Listet Agenten und ihre Tools auf: Das Agentenverzeichnis enthält eine Liste von Agenten (z. B. für Flüge, Hotels, Mietwagen und Aktivitäten) sowie die von ihnen angebotenen Funktionen oder Tools.
* Leitet den Plan an die zuständigen Agenten weiter: Je nach Anzahl der Teilaufgaben sendet der Planer die Nachricht entweder direkt an einen spezialisierten Agenten (bei Szenarien mit einer einzelnen Aufgabe) oder koordiniert die Zusammenarbeit mehrerer Agenten über einen Gruppenchatmanager.
* Fasst das Ergebnis zusammen: Abschließend fasst der Planer den erstellten Plan übersichtlich zusammen.
Das folgende Python-Codebeispiel veranschaulicht diese Schritte:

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

Als Nächstes folgt die Ausgabe des vorherigen Codes. Diese strukturierte Ausgabe können Sie dann verwenden, um sie an `assigned_agent` weiterzuleiten und den Reiseplan für den Endnutzer zusammenzufassen.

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

Schließen Sie die [Einrichtung des Foundry-Notebooks](../00-course-setup/README.md#verify-your-setup) ab und führen Sie anschließend das [Planungsnotebook](./code_samples/07-python-agent-framework.ipynb) aus. Die Buchungstools sind simuliert; es sind keine Zugangsdaten für Reisedienste erforderlich.

### Iterative Planung

Bei manchen Aufgaben sind mehrere Schritte oder eine erneute Planung erforderlich, wobei das Ergebnis einer Teilaufgabe die nächste beeinflusst. Wenn der Agent beispielsweise bei einer Flugbuchung auf ein unerwartetes Datenformat stößt, muss er möglicherweise seine Strategie anpassen, bevor er mit den Hotelbuchungen fortfährt.

Auch Benutzerfeedback (z. B. wenn ein Mensch entscheidet, dass er einen früheren Flug bevorzugt) kann eine teilweise Neuplanung auslösen. Dieser dynamische, iterative Ansatz stellt sicher, dass die endgültige Lösung den realen Rahmenbedingungen und den sich ändernden Benutzerpräferenzen entspricht.

z. B. Beispielcode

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

Für eine umfassendere Planung besuchen Sie den <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Blogbeitrag</a> zu Magnetic One, der sich mit der Lösung komplexer Aufgaben befasst.

## Zusammenfassung

In diesem Artikel haben wir uns ein Beispiel dafür angesehen, wie wir einen Planer erstellen können, der die verfügbaren Agenten dynamisch auswählen kann. Die Ausgabe des Planers zerlegt die Aufgaben und weist sie Agenten zu, damit sie ausgeführt werden können. Dabei wird vorausgesetzt, dass die Agenten Zugriff auf die Funktionen/Tools haben, die zur Ausführung der Aufgabe erforderlich sind. Zusätzlich zu den Agenten können Sie weitere Muster wie Reflexion, Zusammenfassung und Rundlauf-Chat einbinden, um die Lösung weiter anzupassen.

## Zusätzliche Ressourcen

Magentic One – ein universelles Multi-Agenten-System zur Lösung komplexer Aufgaben, das bei mehreren anspruchsvollen Benchmarks für agentische Systeme beeindruckende Ergebnisse erzielt hat. Referenz: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Bei dieser Implementierung erstellt der Orchestrator aufgabenspezifische Pläne und delegiert die Aufgaben an die verfügbaren Agenten. Neben der Planung setzt der Orchestrator auch einen Verfolgungsmechanismus ein, um den Fortschritt der Aufgabe zu überwachen und bei Bedarf neue Pläne zu erstellen.

### Haben Sie weitere Fragen zum Planungs-Entwurfsmuster?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Vorherige Lektion

[Vertrauenswürdige KI-Agenten entwickeln](../06-building-trustworthy-agents/README.md)

## Nächste Lektion

[Multi-Agenten-Entwurfsmuster](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->