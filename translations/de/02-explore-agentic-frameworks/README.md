[![KI-Agenten-Frameworks entdecken](../../../translated_images/de/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klicken Sie auf das obige Bild, um das Video zu dieser Lektion anzusehen)_

# KI-Agenten-Frameworks erkunden

KI-Agenten-Frameworks sind Softwareplattformen, die entwickelt wurden, um die Erstellung, Bereitstellung und Verwaltung von KI-Agenten zu vereinfachen. Diese Frameworks bieten Entwicklern vorgefertigte Komponenten, Abstraktionen und Werkzeuge, die die Entwicklung komplexer KI-Systeme erleichtern.

Diese Frameworks helfen Entwicklern, sich auf die einzigartigen Aspekte ihrer Anwendungen zu konzentrieren, indem sie standardisierte Ansätze für häufige Herausforderungen in der KI-Agenten-Entwicklung bereitstellen. Sie verbessern die Skalierbarkeit, Zugänglichkeit und Effizienz beim Aufbau von KI-Systemen.

## Einführung 

Diese Lektion behandelt:

- Was sind KI-Agenten-Frameworks und was ermöglichen sie Entwicklern?
- Wie können Teams diese nutzen, um schnell Prototypen zu erstellen, iterieren und die Fähigkeiten ihrer Agenten verbessern?
- Was sind die Unterschiede zwischen den von Microsoft erstellten Frameworks und Tools (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> und das <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kann ich meine bestehenden Azure-Ökosystem-Tools direkt integrieren oder benötige ich eigenständige Lösungen?
- Was ist der Microsoft Foundry Agent Service und wie hilft er mir?
- Welche Microsoft-Agententypen passen zu Ihren Bedürfnissen und wie ändert das Microsoft Copilot Harness (Vorschau) die Laufzeit?

## Lernziele

Die Ziele dieser Lektion sind, Ihnen zu helfen zu verstehen:

- Die Rolle von KI-Agenten-Frameworks in der KI-Entwicklung.
- Wie man KI-Agenten-Frameworks nutzt, um intelligente Agenten zu erstellen.
- Wichtige Funktionen, die durch KI-Agenten-Frameworks ermöglicht werden.
- Die Unterschiede zwischen dem Microsoft Agent Framework und dem Microsoft Foundry Agent Service.
- Wie man Microsoft-Agententypen nach der Verantwortlichkeit für Orchestrierung und Laufzeit auswählt und einen Agententyp vom Microsoft Copilot Harness (Vorschau) unterscheidet.

## Was sind KI-Agenten-Frameworks und was ermöglichen sie Entwicklern?

Traditionelle KI-Frameworks können Ihnen helfen, KI in Ihre Apps zu integrieren und diese Apps auf folgende Weise zu verbessern:

- **Personalisierung**: KI kann das Nutzerverhalten und Präferenzen analysieren, um personalisierte Empfehlungen, Inhalte und Erlebnisse bereitzustellen.
Beispiel: Streaming-Dienste wie Netflix verwenden KI, um Filme und Serien basierend auf dem Seh-Verlauf vorzuschlagen, was die Nutzerbindung und Zufriedenheit erhöht.
- **Automatisierung und Effizienz**: KI kann repetitive Aufgaben automatisieren, Arbeitsabläufe straffen und die operative Effizienz verbessern.
Beispiel: Kundenservice-Apps nutzen KI-gestützte Chatbots, um häufige Anfragen zu bearbeiten, die Antwortzeiten zu verkürzen und menschliche Agenten für komplexere Anliegen freizustellen.
- **Verbessertes Nutzererlebnis**: KI kann das Gesamterlebnis verbessern, indem intelligente Funktionen wie Spracherkennung, natürliche Sprachverarbeitung und prädiktive Texte bereitgestellt werden.
Beispiel: Virtuelle Assistenten wie Siri und Google Assistant verwenden KI, um Sprachbefehle zu verstehen und zu beantworten, was die Interaktion mit Geräten erleichtert.

### Das klingt alles großartig, aber warum brauchen wir dann das KI-Agenten-Framework?

KI-Agenten-Frameworks repräsentieren mehr als nur KI-Frameworks. Sie sind darauf ausgelegt, die Erstellung intelligenter Agenten zu ermöglichen, die mit Nutzern, anderen Agenten und der Umgebung interagieren, um spezifische Ziele zu erreichen. Diese Agenten können autonomes Verhalten zeigen, Entscheidungen treffen und sich an veränderte Bedingungen anpassen. Schauen wir uns einige der wichtigsten Funktionen an, die durch KI-Agenten-Frameworks ermöglicht werden:

- **Agentenzusammenarbeit und Koordination**: Ermöglicht die Erstellung mehrerer KI-Agenten, die zusammenarbeiten, kommunizieren und sich koordinieren können, um komplexe Aufgaben zu lösen.
- **Aufgabenautomatisierung und -management**: Bietet Mechanismen zur Automatisierung von mehrstufigen Arbeitsabläufen, Aufgabendelegation und dynamischem Aufgabenmanagement unter Agenten.
- **Kontextuelles Verständnis und Anpassung**: Stattet Agenten mit der Fähigkeit aus, Kontext zu verstehen, sich an verändernde Umgebungen anzupassen und Entscheidungen basierend auf Echtzeitinformationen zu treffen.

Zusammenfassend ermöglichen Agenten, mehr zu tun, Automation auf die nächste Stufe zu heben und intelligentere Systeme zu schaffen, die sich an ihre Umgebung anpassen und daraus lernen können.

## Wie kann man schnell Prototypen erstellen, iterieren und die Fähigkeiten des Agenten verbessern?

Dies ist ein schnelllebiges Umfeld, aber es gibt einige gemeinsame Elemente in den meisten KI-Agenten-Frameworks, die Ihnen helfen können, schnell Prototypen zu erstellen und zu iterieren, nämlich modulare Komponenten, kollaborative Werkzeuge und Echtzeit-Lernen. Schauen wir uns diese an:

- **Verwenden Sie modulare Komponenten**: KI-SDKs bieten vorgefertigte Komponenten wie KI- und Speicher-Connectoren, Funktionsaufrufe mit natürlicher Sprache oder Code-Plugins, Prompt-Vorlagen und mehr.
- **Nutzen Sie kollaborative Werkzeuge**: Designen Sie Agenten mit spezifischen Rollen und Aufgaben, damit sie kollaborative Arbeitsabläufe testen und verfeinern können.
- **Lernen in Echtzeit**: Implementieren Sie Feedback-Schleifen, in denen Agenten aus Interaktionen lernen und ihr Verhalten dynamisch anpassen.

### Verwenden Sie modulare Komponenten

SDKs wie das Microsoft Agent Framework bieten vorgefertigte Komponenten wie KI-Connectoren, Tool-Definitionen und Agentenverwaltung.

**Wie Teams diese nutzen können**: Teams können diese Komponenten schnell zusammenstellen, um einen funktionalen Prototyp zu erstellen, ohne von Grund auf neu beginnen zu müssen, was schnelles Experimentieren und Iterieren ermöglicht.

**Wie es in der Praxis funktioniert**: Sie können einen vorgefertigten Parser verwenden, um Informationen aus Benutzereingaben zu extrahieren, ein Speichermodul, um Daten zu speichern und abzurufen, und einen Prompt-Generator, um mit Nutzern zu interagieren – alles, ohne diese Komponenten selbst entwickeln zu müssen.

**Beispielcode**. Schauen wir uns ein Beispiel an, wie Sie das Microsoft Agent Framework mit `FoundryChatClient` verwenden können, damit das Modell auf Nutzereingaben mit Tool-Aufrufen reagiert:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Was Sie an diesem Beispiel sehen können, ist, wie Sie einen vorgefertigten Parser nutzen können, um wichtige Informationen aus einer Nutzereingabe zu extrahieren, wie den Ursprung, das Ziel und das Datum einer Flugbuchungsanfrage. Dieser modulare Ansatz erlaubt es Ihnen, sich auf die Logik auf hoher Ebene zu konzentrieren.

### Nutzen Sie kollaborative Werkzeuge

Frameworks wie das Microsoft Agent Framework erleichtern die Erstellung mehrerer Agenten, die zusammenarbeiten können.

**Wie Teams diese nutzen können**: Teams können Agenten mit spezifischen Rollen und Aufgaben gestalten, wodurch sie kollaborative Arbeitsabläufe testen, verfeinern und die Gesamteffizienz des Systems verbessern können.

**Wie es in der Praxis funktioniert**: Sie können ein Team von Agenten erschaffen, bei dem jeder Agent eine spezialisierte Funktion übernimmt, wie Datenabruf, Analyse oder Entscheidungsfindung. Diese Agenten können kommunizieren und Informationen teilen, um ein gemeinsames Ziel zu erreichen, beispielsweise eine Nutzeranfrage zu beantworten oder eine Aufgabe zu erfüllen.

**Beispielcode (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Was Sie im vorherigen Code sehen, ist, wie Sie eine Aufgabe erstellen, die mehrere Agenten koordiniert, um Daten zu analysieren. Jeder Agent erfüllt eine spezifische Funktion, und die Aufgabe wird durch die Koordination der Agenten zur Erreichung des gewünschten Ergebnisses ausgeführt. Durch die Schaffung dedizierter Agenten mit spezialisierten Rollen können Sie die Effizienz und Leistung der Aufgabe verbessern.

### Lernen in Echtzeit

Fortgeschrittene Frameworks bieten Fähigkeiten für kontextuelles Echtzeitverständnis und Anpassung.

**Wie Teams diese nutzen können**: Teams können Feedback-Schleifen implementieren, bei denen Agenten aus Interaktionen lernen und ihr Verhalten dynamisch anpassen, was zu kontinuierlicher Verbesserung und Verfeinerung der Fähigkeiten führt.

**Wie es in der Praxis funktioniert**: Agenten können Nutzerfeedback, Umweltdaten und Aufgabenergebnisse analysieren, um ihre Wissensbasis zu aktualisieren, Entscheidungsalgorithmen anzupassen und ihre Leistung im Laufe der Zeit zu verbessern. Dieser iterative Lernprozess ermöglicht es Agenten, sich an veränderte Bedingungen und Nutzerpräferenzen anzupassen und so die Gesamteffektivität des Systems zu steigern.

## Was sind die Unterschiede zwischen dem Microsoft Agent Framework und dem Microsoft Foundry Agent Service?

Es gibt viele Möglichkeiten, diese Ansätze zu vergleichen, aber schauen wir uns einige wichtige Unterschiede hinsichtlich Design, Funktionen und Zielanwendungsfällen an:

## Microsoft Agent Framework (MAF)

Das Microsoft Agent Framework bietet ein schlankes SDK zum Erstellen von KI-Agenten mit `FoundryChatClient`. Es ermöglicht Entwicklern, Agenten zu erstellen, die Azure OpenAI-Modelle mit eingebauten Tool-Aufrufen, Gesprächsmanagement und unternehmenssicherer Azure-Identität nutzen.

**Anwendungsfälle**: Erstellen von produktionsreifen KI-Agenten mit Tool-Nutzung, mehrstufigen Arbeitsabläufen und Integrationsszenarien für Unternehmen.

Hier sind einige wichtige Kernkonzepte des Microsoft Agent Framework:

- **Agenten**. Ein Agent wird über `FoundryChatClient` erstellt und mit einem Namen, Anweisungen und Werkzeugen konfiguriert. Der Agent kann:
  - **Nutzernachrichten verarbeiten** und Antworten mit Azure OpenAI-Modellen generieren.
  - **Werkzeuge automatisch aufrufen** basierend auf dem Gesprächskontext.
  - **Den Gesprächszustand** über mehrere Interaktionen hinweg verwalten.

  Hier ein Beispielcode, wie man einen Agenten erstellt:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Werkzeuge**. Das Framework unterstützt die Definition von Werkzeugen als Python-Funktionen, die der Agent automatisch aufrufen kann. Werkzeuge werden bei der Erstellung des Agenten registriert:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Multi-Agenten-Koordination**. Sie können mehrere Agenten mit unterschiedlichen Spezialisierungen erstellen und deren Arbeit koordinieren:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure-Identitätsintegration**. Das Framework verwendet `AzureCliCredential` (oder `DefaultAzureCredential`) für sichere, schlüssellose Authentifizierung, wodurch die direkte Verwaltung von API-Schlüsseln entfällt.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (früher Azure AI Agent Service) ist eine verwaltete Plattform zum Erstellen, Bereitstellen und Skalieren von Agenten. Es unterstützt Prompt-Agenten, sprachbasierte Prompt-Agenten und gehostete Agenten mit unterstützten Modellen und Werkzeugen von Microsoft Foundry.

Foundry bietet Identität, Skalierung und Überwachbarkeit. Ihre Wahl des Agententyps bestimmt, ob Foundry die Orchestrierung übernimmt oder ob Sie Ihren eigenen Agenten-Code ausführen.

Dieser Kurs verwendet das Microsoft Agent Framework zusammen mit dem Foundry Agent Service V2. Stellen Sie Ihren Framework-Code als gehosteten Agenten bereit, wenn Sie eine von Foundry verwaltete Hosting-Lösung möchten.

Der Vorschau-Status hängt von der jeweiligen Funktionalität ab. Das Microsoft Copilot Harness (Vorschau) ist eine optionale Laufzeitumgebung, nicht der Status des gesamten Dienstes.

Die SDK-Snippets und Thread-/Run-Konzepte unten veranschaulichen die ältere Agent Service API, nicht den V2 Responses API-Stack des Kurses. Verwenden Sie die verlinkte [aktuelle Prompt-Agent-Dokumentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) für dieses Modell. Das ältere Beispiel erstellt einen Agenten mit einem benutzerdefinierten Werkzeug:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Kernkonzepte

Microsoft Foundry Agent Service hat folgende Kernkonzepte:

- **Agent**. Microsoft Foundry Agent Service ist in Microsoft Foundry integriert. Innerhalb von Microsoft Foundry fungiert ein KI-Agent als „smarter“ Microservice, der verwendet werden kann, um Fragen zu beantworten (RAG), Aktionen auszuführen oder Workflows vollständig zu automatisieren. Dies wird erreicht, indem die Leistungsfähigkeit generativer KI-Modelle mit Werkzeugen kombiniert wird, die den Zugriff auf reale Datenquellen und deren Interaktion ermöglichen. Hier ist ein Beispiel für einen Agenten:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    In diesem Beispiel wird ein Agent mit dem Modell `gpt-5-mini`, dem Namen `my-agent` und den Anweisungen `You are helpful agent` erstellt. Der Agent ist mit Werkzeugen und Ressourcen ausgestattet, um Aufgaben der Codeinterpretation zu erfüllen.

- **Thread und Nachrichten**. Der Thread ist ein weiteres wichtiges Konzept. Er repräsentiert ein Gespräch oder eine Interaktion zwischen einem Agenten und einem Nutzer. Threads können verwendet werden, um den Fortschritt eines Gesprächs zu verfolgen, Kontextinformationen zu speichern und den Zustand der Interaktion zu verwalten. Hier ein Beispiel für einen Thread:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Im vorherigen Code wird ein Thread erstellt. Danach wird eine Nachricht an den Thread gesendet. Durch den Aufruf von `create_and_process_run` wird der Agent aufgefordert, an dem Thread zu arbeiten. Schließlich werden die Nachrichten abgerufen und protokolliert, um die Antwort des Agenten zu sehen. Die Nachrichten zeigen den Fortschritt des Gesprächs zwischen Nutzer und Agent. Es ist auch wichtig zu verstehen, dass die Nachrichten unterschiedliche Typen haben können, wie Text, Bild oder Datei, also hat die Arbeit des Agenten beispielsweise ein Bild oder eine Textantwort erzeugt. Als Entwickler können Sie diese Informationen dann nutzen, um die Antwort weiterzuverarbeiten oder dem Nutzer darzustellen.

- **Integration mit dem Microsoft Agent Framework**. Microsoft Foundry Agent Service arbeitet nahtlos mit dem Microsoft Agent Framework zusammen, was bedeutet, dass Sie Agenten mit `FoundryChatClient` erstellen und über den Agent Service für Produktionsszenarien bereitstellen können.

**Anwendungsfälle**: Microsoft Foundry Agent Service ist für Unternehmensanwendungen konzipiert, die eine sichere, skalierbare und flexible Bereitstellung von KI-Agenten erfordern.

## Was ist der Unterschied zwischen diesen Ansätzen?
 
Es klingt zwar, als gäbe es Überschneidungen, aber es gibt einige wesentliche Unterschiede hinsichtlich Design, Funktionen und Zielanwendungsfällen:
 
- **Microsoft Agent Framework (MAF)**: Ist ein produktionsreifes SDK zum Erstellen von KI-Agenten. Es bietet eine schlanke API zur Erstellung von Agenten mit Tool-Aufrufen, Gesprächsmanagement und Azure-Identitätsintegration.
- **Microsoft Foundry Agent Service**: Ist eine Plattform- und Bereitstellungsdienst in Microsoft Foundry für Agenten. Es bietet integrierte Konnektivität zu Diensten wie Azure OpenAI, Azure AI Search, Bing Search und Codeausführung.
 
Noch unsicher, welches Sie wählen sollen?

### Anwendungsfälle
 
Schauen wir, ob wir Ihnen helfen können, indem wir einige häufige Anwendungsfälle durchgehen:
 
> F: Ich baue produktionsorientierte KI-Agenten-Anwendungen und möchte schnell loslegen
>

>A: Das Microsoft Agent Framework ist eine hervorragende Wahl. Es bietet eine einfache, Python-ähnliche API über `FoundryChatClient`, mit der Sie Agenten mit Werkzeugen und Anweisungen in nur wenigen Codezeilen definieren können.

>F: Ich benötige eine unternehmensgerechte Bereitstellung mit Azure-Integrationen wie Search und Codeausführung
>
> A: Microsoft Foundry Agent Service ist die beste Lösung. Es ist ein Plattformdienst, der integrierte Fähigkeiten für mehrere Modelle, Azure AI Search, Bing Search und Azure Functions bietet. Es erleichtert den Bau Ihrer Agenten im Foundry-Portal und deren Bereitstellung im großen Maßstab.
 
> F: Ich bin noch verwirrt, geben Sie mir einfach eine Option
>
> A: Beginnen Sie mit dem Microsoft Agent Framework, um Ihre Agenten zu entwickeln, und nutzen Sie dann den Microsoft Foundry Agent Service, wenn Sie diese produktiv bereitstellen und skalieren müssen. Dieser Ansatz ermöglicht schnelle Iterationen an Ihrer Agentenlogik und bietet gleichzeitig einen klaren Weg zur Unternehmensbereitstellung.
 
Fassen wir die wichtigsten Unterschiede in einer Tabelle zusammen:

| Framework | Fokus | Kernkonzepte | Anwendungsfälle |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Optimiertes Agenten-SDK mit Tool-Aufrufen | Agenten, Tools, Azure Identity | Aufbau von KI-Agenten, Tool-Nutzung, mehrstufige Workflows |
| Microsoft Foundry Agent Service | Flexible Modelle, Unternehmenssicherheit, Codegenerierung, Tool-Aufrufe | Modularität, Zusammenarbeit, Prozess-Orchestrierung | Sichere, skalierbare und flexible Bereitstellung von KI-Agenten |

## Microsoft-Agenttypen auf einen Blick

Microsoft klassifiziert Agenten nach Plattform, daher kann dasselbe Wort unterschiedliche Optionen beschreiben. Beginnen Sie mit einer Frage: **Wer besitzt die Orchestrierung und Laufzeit – Microsoft oder Sie?** Orchestrierung bedeutet, zu entscheiden, was als nächstes passiert: ein Modell aufrufen, ein Tool verwenden oder Arbeit delegieren. Die Laufzeit ist die Umgebung, die diese Schritte ausführt.

Trennen Sie diese Frage von den verhaltensbasierten Agententypen aus Lektion 01. Ein zielorientierter Reiseassistent könnte mehrere Microsoft-Plattformen nutzen. Hier wählen Sie, wie Sie ihn erstellen und ausführen, nicht das Ziel selbst. Entscheiden Sie zuerst, wie viel der Ausführung des Agenten Sie kontrollieren müssen, und vergleichen Sie dann die Plattformoptionen.

### Microsoft 365 Copilot

Wenn Ihre Benutzer in Microsoft 365 Copilot arbeiten, wählen Sie zwischen der Erweiterung von Copilots eigener Engine und dem Anschluss eines Agenten mit eigener Engine. Beide Ansätze können einen Agenten direkt dorthin bringen, wo die Menschen arbeiten; der entscheidende Unterschied ist, wer die Modelle und Orchestrierung kontrolliert.

| Typ | Was es ist | Wer betreibt es | Entwickeln mit |
| --- | --- | --- | --- |
| Deklarativer Agent | Fügt Ihre Anweisungen, Ihr Wissen und Aktionen zur Orchestrierung und den Modellen von Copilot hinzu. Erbt Microsoft 365 Sicherheit, Compliance und Responsible AI-Anforderungen. | Microsoft betreibt die Engine in Microsoft 365. Kein zusätzlicher Agenten-Hosting. | Agent Builder oder Copilot Studio; Work IQ Dev Tools ist die aktuelle Empfehlung für unterstützte pro-code Szenarien. |
| Agent mit eigener Engine | Ermöglicht die Auswahl von Modellen, Orchestrierung, Wissen und Fähigkeiten für komplexe, autonome oder Agent-zu-Agent-Szenarien. | Ihre gewählte Engine läuft außerhalb der eingebauten Orchestrierung von Copilot. Benutzerdefinierte Lösungen benötigen Hosting außerhalb von Microsoft 365; Copilot Studio bietet eine verwaltete Option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Entscheiden Sie nicht nur nach der App, in der der Agent erscheint. Eine Erfahrung in Teams oder Outlook bedeutet nicht automatisch einen deklarativen Agenten. Wenn Sie eigene Modelle und Orchestrierung hinter dieser Erfahrung benötigen, sollten Sie stattdessen einen Agenten mit eigener Engine in Betracht ziehen. Bei einer eigenen Engine sind Sie auch verantwortlich dafür, dass Ihre Lösung Sicherheits-, Compliance- und Responsible AI-Anforderungen erfüllt.

### Microsoft Foundry Agent Service

In Azure bietet der Foundry Agent Service eine ähnliche Wahl zwischen Konfiguration und Code. Wählen Sie einen Prompt-Agenten, wenn Anweisungen, ein Modell und Tools beschreiben, was Sie benötigen. Wählen Sie einen gehosteten Agenten, wenn Ihre Anwendung Framework und Orchestrierung bereitstellen muss.

| Typ | Was es ist | Wer betreibt es | Wann wählen |
| --- | --- | --- | --- |
| Prompt-Agent | Eine versionierte Konfiguration aus Modell, Anweisungen und Tools, aufgerufen über die Responses API. | Foundry übernimmt Orchestrierung und Laufzeit. | Sie möchten den schnellsten Weg ohne Deployment von Orchestrierungscode. |
| Sprachbasierter Prompt-Agent | Ein Echtzeit-Sprachagent verbunden über Voice Live. | Foundry verwaltet Sprach-Orchestrierung. | Sie benötigen gesprochene Interaktionen ohne eigenes Hosting der Sprach-Orchestrierung. |
| Gehosteter Agent | Ihr Code und Framework, z. B. Microsoft Agent Framework oder LangGraph, laufen in einem Container. | Sie besitzen die Agentenlogik; Foundry stellt Endpunkt, Identität, Skalierung und Beobachtbarkeit bereit. | Sie benötigen eigenes Framework, Statusverwaltung, Middleware oder Multi-Agenten-Orchestrierung. Das ist der Bereitstellungspfad für den Agent Framework-Code des Kurses. |

Der Aufruf von Foundry erfordert keinen gespeicherten Agenten. Rufen Sie die Responses API direkt auf, wenn Ihre Anwendung Modell, Anweisungen und Tools bei jeder Anfrage bereitstellt. Bewahren Sie diese Option als separaten Fall zu einem gespeicherten Prompt-Agenten: die Agentendefinition liegt in Ihrer Anwendung, nicht in einer versionierten Foundry-Agentenressource.

> [!NOTE]
> Foundry deklarative Workflows (Vorschau) wurden zum 1. Dezember 2026 eingestellt. Verwenden Sie stattdessen codebasierte Orchestrierung mit dem Microsoft Agent Framework. Diese Einstellung betrifft nicht codebasierte Orchestrierung bei gehosteten Agenten. Siehe die [Anleitung zur Workflow-Migration](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot Harness – eine Laufzeitumgebung, kein neuer Agententyp

Ein Harness ist die Engine um das Modell herum, die die Agentenschleife ausführt. Das **Microsoft Copilot Harness (Vorschau)** entscheidet zur Laufzeit den nächsten Schritt, ruft Tools auf, wendet Fähigkeiten an, arbeitet mit Dateien in einer Sandbox und delegiert Aufgaben an Unteragenten. Microsoft betreibt diese Schleife und Sandbox; Sie liefern das Wissen, die Fähigkeiten und Tools.

**In Foundry (öffentliche Vorschau)**, angekündigt am 28. Oktober 2026, ist das Harness eine optionale Laufzeitumgebung für Prompt-Agenten. Ihre Ressource bleibt ein Prompt-Agent und wird weiterhin über die Responses API aufgerufen. Die Auswahl dieser Laufzeit macht Ihren Agenten nicht zu einem gehosteten Agenten.

Es fügt integrierte Dateisystem-, Shell-, Web-Abruf- und Unteragenten-Tools hinzu, neben unterstützten MCP-Tools und wiederverwendbaren Fähigkeiten, die als Ordner mit `SKILL.md` verpackt sind. Jede Konversation erhält einen separaten sandboxed Arbeitsbereich. Verbinden Sie diese Idee mit [Kontext-Engineering in Lektion 12](../12-context-engineering/README.md): Fähigkeiten geben dem Agenten wiederverwendbare Prozeduren und unterstützenden Kontext für seine Arbeit.

**In Copilot Studio (Vorschau)** ist das Harness eine Alternative zum Standard-Harness. Beschreiben Sie den Agenten in natürlicher Sprache anstatt explizite Gesprächsthemen zu schreiben. Fähigkeiten ersetzen Prompt-Tools, Hooks ersetzen Themen und der Code-Interpreter ist eingebaut. Memory (Vorschau) fügt Kontext aus vorherigen Interaktionen hinzu; siehe [Lektion 13](../13-agent-memory/README.md) für die zugrundeliegenden Memory-Konzepte. Der Aufbau, das Testen, Bewerten und Nutzen dieser Agenten kann Copilot-Guthaben durch nutzungsabhängige Abrechnung verbrauchen.

Prüfen Sie Vorschauschranken, bevor Sie sich entscheiden. In Foundry wählen Sie das Harness nur bei der Agentenerstellung; ein Wechsel bei bestehenden Agenten ist nicht möglich, und Bring-Your-Own-Model wird nicht unterstützt. In Copilot Studio wählen Sie auch bei Erstellung, aber die aktuelle Dokumentation unterstützt die Erstellung eines Harness-betriebenen Agenten aus einem Standard-Harness-Agenten; ein Zurückwechseln wird nicht unterstützt. Gehen Sie nicht davon aus, dass beide Plattformen identische Migrationsoptionen haben. Microsoft empfiehlt die Foundry Harness-Vorschau nicht für Produktions-Workloads.

### Welche Option soll ich wählen?

> F: Mein Agent lebt in Teams oder Outlook, und ich möchte, dass Microsoft alles betreibt.
>
> A: Wählen Sie einen deklarativen Agenten mit der Engine von Microsoft 365 Copilot.

> F: Ich möchte den schnellsten, regulierten Agenten in Azure.
>
> A: Beginnen Sie mit einem Foundry-Prompt-Agenten.

> F: Mein Prompt-Agent benötigt mehrstufige Datei-, Tool- und Fähigkeitsarbeit, und Vorschau ist in Ordnung.
>
> A: Ziehen Sie einen Prompt-Agenten mit dem Microsoft Copilot Harness (Vorschau) in Betracht.

> F: Ich brauche eigenes Framework, Status, Middleware oder Multi-Agent-Orchestrierung.
>
> A: Wählen Sie einen Foundry gehosteten Agenten.

> F: Ich brauche eigene Modelle und Orchestrierung, aber die Benutzer treffen den Agenten in Microsoft 365 Copilot.
>
> A: Wählen Sie einen Agenten mit eigener Engine.

Faustregel: **Möchten Sie, dass Microsoft das Gehirn betreibt? Deklarativer oder Prompt-Agent. Müssen Sie das Gehirn besitzen? Agent mit eigener Engine oder gehosteter Agent.** Hier bedeutet „Gehirn“ Orchestrierung, nicht nur Modellauswahl.

### Wissenscheck

**1. Ist das Microsoft Copilot Harness ein neuer Agententyp?**

<details>
<summary>Antwort</summary>

Nein. Es ist eine Laufzeitoption; ein Foundry Prompt-Agent bleibt ein Prompt-Agent.
</details>

**2. Welcher Foundry-Agententyp setzt Microsoft Agent Framework Code ein?**

<details>
<summary>Antwort</summary>

Ein gehosteter Agent.
</details>

**3. Welcher Microsoft 365-Agententyp nutzt Copilots eigenen Orchestrator?**

<details>
<summary>Antwort</summary>

Ein deklarativer Agent.
</details>

## Kann ich meine bestehenden Azure-Ökosystem-Tools direkt integrieren, oder brauche ich eigenständige Lösungen?

Die Antwort lautet ja, insbesondere können Sie Ihre bestehenden Azure-Ökosystem-Tools direkt mit Microsoft Foundry Agent Service integrieren, da dieser so entwickelt wurde, dass er nahtlos mit anderen Azure-Diensten funktioniert. Sie könnten zum Beispiel Bing, Azure AI Search und Azure Functions integrieren. Es gibt auch eine tiefe Integration mit Microsoft Foundry.

Das Microsoft Agent Framework integriert ebenfalls Azure-Dienste über `FoundryChatClient` und Azure Identity, sodass Sie Azure-Dienste direkt aus Ihren Agententools aufrufen können.

## Beispielcodes

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Haben Sie weitere Fragen zu AI Agent Frameworks?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um sich mit anderen Lernenden auszutauschen, an Sprechstunden teilzunehmen und Ihre Fragen zu AI-Agenten beantwortet zu bekommen.

## Quellen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Überblick Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Vergleich Microsoft 365 Copilot deklarative und Agenten mit eigener Engine</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Überblick Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-Agenten in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Verwendung des Microsoft Copilot Harness mit Prompt-Agenten (Vorschau)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Ankündigung Microsoft Copilot Harness in Foundry (28. Oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot Harness in Copilot Studio (Vorschau)</a>

## Vorherige Lektion

[Einführung in KI-Agenten und Anwendungsfälle für Agenten](../01-intro-to-ai-agents/README.md)

## Nächste Lektion

[Verstehen von agentischen Designmustern](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->