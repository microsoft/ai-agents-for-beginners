[![Einführung in KI-Agent-Frameworks](../../../translated_images/de/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# KI-Agent-Frameworks kennenlernen

KI-Agent-Frameworks sind Softwareplattformen, die die Erstellung, Bereitstellung und Verwaltung von KI-Agenten vereinfachen sollen. Diese Frameworks bieten Entwicklern vorgefertigte Komponenten, Abstraktionen und Tools, die die Entwicklung komplexer KI-Systeme vereinfachen.

Mit diesen Frameworks können sich Entwickler auf die besonderen Aspekte ihrer Anwendungen konzentrieren, da sie standardisierte Ansätze für gängige Herausforderungen bei der Entwicklung von KI-Agenten bieten. Sie verbessern die Skalierbarkeit, Zugänglichkeit und Effizienz beim Erstellen von KI-Systemen.

## Einführung 

In dieser Lektion behandeln wir:

- Was sind KI-Agent-Frameworks, und was ermöglichen sie Entwicklern?
- Wie können Teams damit die Fähigkeiten ihrer Agenten schnell prototypisieren, iterieren und verbessern?
- Worin unterscheiden sich die von Microsoft entwickelten Frameworks und Tools (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> und das <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kann ich meine vorhandenen Tools aus dem Azure-Ökosystem direkt integrieren, oder benötige ich eigenständige Lösungen?
- Was ist Microsoft Foundry Agent Service, und wie hilft es mir?
- Welche Microsoft-Agenttypen eignen sich für Ihre Anforderungen, und wie verändert die Microsoft-Copilot-Harness (Vorschau) die Laufzeit?

## Lernziele

Ziel dieser Lektion ist es, Ihnen Folgendes zu vermitteln:

- Die Rolle von KI-Agent-Frameworks in der KI-Entwicklung.
- Wie Sie KI-Agent-Frameworks zum Erstellen intelligenter Agenten nutzen.
- Die wichtigsten Funktionen von KI-Agent-Frameworks.
- Die Unterschiede zwischen dem Microsoft Agent Framework und Microsoft Foundry Agent Service.
- Wie Sie Microsoft-Agenttypen danach auswählen, wer Orchestrierung und Laufzeit verwaltet, und wie Sie einen Agenttyp von der Microsoft-Copilot-Harness unterscheiden (Vorschau).

## Was sind KI-Agent-Frameworks, und was ermöglichen sie Entwicklern?

Herkömmliche KI-Frameworks können Ihnen dabei helfen, KI in Ihre Apps zu integrieren und diese auf folgende Weise zu verbessern:

- **Personalisierung**: KI kann das Verhalten und die Vorlieben von Benutzern analysieren, um personalisierte Empfehlungen, Inhalte und Erlebnisse bereitzustellen.
Beispiel: Streamingdienste wie Netflix verwenden KI, um anhand des Wiedergabeverlaufs Filme und Serien vorzuschlagen und so die Interaktion und Zufriedenheit der Benutzer zu steigern.
- **Automatisierung und Effizienz**: KI kann wiederkehrende Aufgaben automatisieren, Arbeitsabläufe optimieren und die betriebliche Effizienz verbessern.
Beispiel: Kundendienst-Apps verwenden KI-gestützte Chatbots, um häufige Anfragen zu bearbeiten. Dadurch verkürzen sich die Antwortzeiten, und menschliche Mitarbeiter können sich komplexeren Anliegen widmen.
- **Verbesserte Benutzererfahrung**: KI kann die Benutzererfahrung insgesamt verbessern, indem sie intelligente Funktionen wie Spracherkennung, Verarbeitung natürlicher Sprache und Texterkennung bereitstellt.
Beispiel: Virtuelle Assistenten wie Siri und Google Assistant verwenden KI, um Sprachbefehle zu verstehen und darauf zu reagieren. So können Benutzer einfacher mit ihren Geräten interagieren.

### Das klingt doch alles großartig, oder? Warum brauchen wir dann ein KI-Agent-Framework?

KI-Agent-Frameworks bieten mehr als herkömmliche KI-Frameworks. Sie sollen die Erstellung intelligenter Agenten ermöglichen, die mit Benutzern, anderen Agenten und ihrer Umgebung interagieren können, um bestimmte Ziele zu erreichen. Diese Agenten können autonom handeln, Entscheidungen treffen und sich an veränderte Bedingungen anpassen. Sehen wir uns einige der wichtigsten Funktionen von KI-Agent-Frameworks an:

- **Zusammenarbeit und Koordination von Agenten**: Ermöglichen die Erstellung mehrerer KI-Agenten, die zusammenarbeiten, miteinander kommunizieren und sich koordinieren können, um komplexe Aufgaben zu lösen.
- **Aufgabenautomatisierung und -verwaltung**: Bieten Mechanismen zur Automatisierung mehrstufiger Arbeitsabläufe, zur Delegierung von Aufgaben und zur dynamischen Aufgabenverwaltung zwischen Agenten.
- **Kontextverständnis und Anpassung**: Statten Agenten mit der Fähigkeit aus, den Kontext zu verstehen, sich an veränderte Umgebungen anzupassen und Entscheidungen auf der Grundlage von Echtzeitinformationen zu treffen.

Zusammenfassend lässt sich sagen: Mit Agenten können Sie mehr erreichen, die Automatisierung auf die nächste Stufe heben und intelligentere Systeme erstellen, die sich an ihre Umgebung anpassen und daraus lernen können.

## Wie lassen sich die Fähigkeiten von Agenten schnell prototypisieren, iterieren und verbessern?

Die Entwicklung schreitet rasant voran, doch viele KI-Agent-Frameworks haben einige Gemeinsamkeiten, die Ihnen beim schnellen Prototypisieren und Iterieren helfen können: modulare Komponenten, Tools für die Zusammenarbeit und Lernen in Echtzeit. Sehen wir uns diese genauer an:

- **Modulare Komponenten nutzen**: KI-SDKs bieten vorgefertigte Komponenten wie KI- und Speicherkonnektoren, Funktionsaufrufe mithilfe natürlicher Sprache oder Code-Plug-ins, Promptvorlagen und vieles mehr.
- **Tools für die Zusammenarbeit nutzen**: Entwerfen Sie Agenten mit bestimmten Rollen und Aufgaben, damit sie gemeinsame Arbeitsabläufe testen und verfeinern können.
- **In Echtzeit lernen**: Implementieren Sie Feedbackschleifen, in denen Agenten aus Interaktionen lernen und ihr Verhalten dynamisch anpassen.

### Modulare Komponenten nutzen

SDKs wie das Microsoft Agent Framework bieten vorgefertigte Komponenten wie KI-Konnektoren, Tooldefinitionen und Agentenverwaltung.

**So können Teams sie nutzen**: Teams können diese Komponenten schnell zu einem funktionierenden Prototyp zusammenfügen, ohne von Grund auf neu beginnen zu müssen. So sind schnelle Experimente und Iterationen möglich.

**So funktioniert es in der Praxis**: Sie können einen vorgefertigten Parser verwenden, um Informationen aus Benutzereingaben zu extrahieren, ein Speichermodul zum Speichern und Abrufen von Daten sowie einen Promptgenerator für die Interaktion mit Benutzern – ohne diese Komponenten selbst entwickeln zu müssen.

**Beispielcode**. Sehen wir uns ein Beispiel dafür an, wie Sie das Microsoft Agent Framework verwenden können, `FoundryChatClient` damit das Modell mithilfe von Toolaufrufen auf Benutzereingaben reagiert:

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

An diesem Beispiel sehen Sie, wie Sie einen vorgefertigten Parser nutzen können, um wichtige Informationen aus Benutzereingaben zu extrahieren, etwa Abflugort, Zielort und Datum einer Flugbuchungsanfrage. Dieser modulare Ansatz ermöglicht es Ihnen, sich auf die übergeordnete Logik zu konzentrieren.

### Tools für die Zusammenarbeit nutzen

Frameworks wie das Microsoft Agent Framework erleichtern die Erstellung mehrerer Agenten, die zusammenarbeiten können.

**So können Teams sie nutzen**: Teams können Agenten mit bestimmten Rollen und Aufgaben entwerfen, damit sie gemeinsame Arbeitsabläufe testen und verfeinern und die Gesamteffizienz des Systems verbessern können.

**So funktioniert es in der Praxis**: Sie können ein Team aus Agenten erstellen, in dem jeder Agent eine bestimmte Funktion übernimmt, etwa Datenabruf, Analyse oder Entscheidungsfindung. Die Agenten können kommunizieren und Informationen austauschen, um ein gemeinsames Ziel zu erreichen, zum Beispiel eine Benutzeranfrage zu beantworten oder eine Aufgabe abzuschließen.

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

Im vorherigen Code sehen Sie, wie Sie eine Aufgabe erstellen können, bei der mehrere Agenten gemeinsam Daten analysieren. Jeder Agent führt eine bestimmte Funktion aus, und die Aufgabe wird erledigt, indem die Agenten koordiniert werden, um das gewünschte Ergebnis zu erzielen. Durch dedizierte Agenten mit spezialisierten Rollen können Sie die Effizienz und Leistung bei der Aufgabenausführung verbessern.

### In Echtzeit lernen

Moderne Frameworks bieten Funktionen zum Verstehen und Anpassen an den Kontext in Echtzeit.

**So können Teams sie nutzen**: Teams können Feedbackschleifen implementieren, in denen Agenten aus Interaktionen lernen und ihr Verhalten dynamisch anpassen. So lassen sich ihre Fähigkeiten kontinuierlich verbessern und verfeinern.

**So funktioniert es in der Praxis**: Agenten können Benutzerfeedback, Umgebungsdaten und Aufgabenergebnisse analysieren, um ihre Wissensbasis zu aktualisieren, Entscheidungsalgorithmen anzupassen und ihre Leistung im Laufe der Zeit zu verbessern. Dieser iterative Lernprozess ermöglicht es Agenten, sich an veränderte Bedingungen und Benutzerpräferenzen anzupassen und so die Wirksamkeit des Gesamtsystems zu steigern.

## Worin unterscheiden sich das Microsoft Agent Framework und Microsoft Foundry Agent Service?

Es gibt viele Möglichkeiten, diese Ansätze zu vergleichen. Sehen wir uns jedoch einige wesentliche Unterschiede hinsichtlich Design, Funktionen und angestrebter Anwendungsfälle an:

## Microsoft Agent Framework (MAF)

Das Microsoft Agent Framework stellt SDKs zum Erstellen von Agenten und Multi-Agent-Arbeitsabläufen bereit. `FoundryChatClient` verbindet Ihre Anwendung mit einer Modelbereitstellung in einem Foundry-Projekt; es erstellt oder veröffentlicht jedoch keinen von Foundry verwalteten Agenten. Der Code und die Tools werden im aufrufenden Prozess ausgeführt, und die Azure-Identität ermöglicht den Zugriff ohne Schlüssel.

**Anwendungsfälle**: Erstellen produktionsreifer KI-Agenten mit Toolnutzung, mehrstufigen Arbeitsabläufen und Szenarien zur Integration in Unternehmen.

Hier sind einige wichtige grundlegende Konzepte des Microsoft Agent Framework:

- **Agenten**. `FoundryChatClient` ist der Modellclient. Durch den Aufruf von `provider.as_agent()` wird in Ihrer Anwendung ein Agent des Agent Framework erstellt, der mit einem Namen, Anweisungen und Tools konfiguriert ist. Der Agent kann:
  - **Benutzernachrichten verarbeiten** und mithilfe einer Modelbereitstellung in Ihrem Foundry-Projekt Antworten generieren.
  - **Tools aufrufen** automatisch anhand des Gesprächskontexts.
  - **Ein Gespräch fortsetzen** wenn Ihre Anwendung denselben Thread wiederverwendet.

  Hier sehen Sie einen Codeausschnitt, der zeigt, wie ein Agent erstellt wird:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Tools**. Das Framework unterstützt die Definition von Tools als Python-Funktionen, die der Agent automatisch aufrufen kann. Tools werden bei der Erstellung des Agenten registriert:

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

- **Multi-Agent-Koordination**. Sie können mehrere Agenten mit unterschiedlichen Spezialisierungen erstellen und ihre Arbeit koordinieren:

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

- **Azure-Identitätsintegration**. Das Framework verwendet `AzureCliCredential` (oder `DefaultAzureCredential`) für eine sichere Authentifizierung ohne Schlüssel, sodass Sie API-Schlüssel nicht direkt verwalten müssen.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (früher Azure AI Agent Service) ist eine verwaltete Plattform zum Erstellen, Bereitstellen und Skalieren von Agenten. Sie unterstützt Prompt-Agenten, sprachgesteuerte Prompt-Agenten und gehostete Agenten sowie unterstützte Modelle und Tools von Microsoft Foundry.

Foundry stellt Identitätsverwaltung, Skalierung und Beobachtbarkeit bereit. Welchen Agenttyp Sie wählen, bestimmt, ob Foundry die Orchestrierung verwaltet oder Ihren eigenen Agentcode ausführt.

Das Python-Notebook führt den Agenten im Kernel aus und sendet Anfragen an die Responses-API des Projekts. Wenn der Agent stattdessen in Foundry ausgeführt werden soll, erstellen Sie einen verwalteten Prompt-Agenten oder stellen Sie Ihren Framework-Code als gehosteten Agenten bereit.

### Einen verwalteten Prompt-Agenten erstellen

Im Gegensatz zu `provider.as_agent()`, `project.agents.create_version()` wird eine versionierte Definition in Ihrem Projekt gespeichert. Dieses Beispiel verwendet die Konfiguration aus [Kurseinrichtung](../00-course-setup/README.md). Es stellt einem Menüassistenten zwei Fragen im selben Gespräch und entfernt anschließend das Gespräch und die erstellte Version.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Einen Prompt-Agenten mit der Microsoft-Copilot-Harness erstellen (Vorschau)

Die Harness ist eine optionale Laufzeit für einen **neuen Prompt-Agenten**, und kein weiterer Agenttyp. Führen Sie das Beispiel zur Erstellung und zum Aufruf der [Harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) im Stammverzeichnis des Repositorys aus, nachdem Sie die [Kurseinrichtung](../00-course-setup/README.md)abgeschlossen haben. Es verwendet den Projektendpunkt und die Modelbereitstellung in `.env`, erstellt einen eindeutig benannten Prompt-Agenten, ruft ihn über einen agentbezogenen Responses-Client auf und löscht anschließend das Gespräch und den Agenten.

Im Beispiel wird die Harness aufgefordert, in ihrem isolierten Arbeitsbereich eine fiktive Reiseroute zu erstellen und auszulesen. Die integrierten Arbeitsbereichstools sind standardmäßig aktiviert, aber die Verfügbarkeit von Modellen und Tools hängt von der Projektregion und den Dienstrichtlinien ab. Für das Projekt ist **Foundry-Benutzer**, erforderlich, und das Modell muss Reasoning und Toolaufrufe in einer Region unterstützen, in der die Harness verfügbar ist. Vorschaufunktionen können sich ändern, und Microsoft empfiehlt die Foundry-Harness-Vorschau nicht für den Produktionseinsatz. Die Harness erfordert ein explizites Gespräch und den agentbezogenen Endpunkt. Ersetzen Sie diesen nicht durch den Responses-Endpunkt auf Projektebene oder `previous_response_id`.

### Einen gehosteten Agenten bereitstellen

Ein gehosteter Agent führt Ihren Framework-Code in Foundry aus. Anders als beim obigen Prompt-Agent-Beispiel werden bei diesem Ansatz Anwendungscode paketiert und bereitgestellt. Außerdem sind die Rolle **Foundry Project Manager** ein kompatibles Projekt/modell und Voraussetzungen für gehostete Agenten wie Application Insights erforderlich. Folgen Sie der Anleitung [zum Schnellstart für gehostete Agenten](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) und dem zugehörigen Beispiel [Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) für einen aktuellen durchgängigen Ablauf zum Erstellen, Bereitstellen, Aufrufen und Bereinigen.

Der vorhandene [Responses-Host für Lesson 14 LangGraph](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) zeigt, wie Framework-Code das Responses-Protokoll lokal bereitstellen kann; für sich genommen ist dies keine Foundry-Bereitstellung. Siehe [Lesson 16](../16-deploying-scalable-agents/README.md) für Muster zur Produktionsbereitstellung.

### Grundlegende Konzepte

- **Agentenversion**: Das in Foundry gespeicherte Modell, die Anweisungen und die Tools. Wenn Sie den Agenten anhand seines Namens referenzieren, kann der Dienst diese Definition bei jeder Runde verwenden.
- **Gespräch**: Der dienstseitige Verlauf, der von beiden Aufrufen gemeinsam genutzt wird. Wenn Sie dieselbe ID wiederverwenden, kann der Menüassistent verstehen, worauf sich „es“ bezieht.
- **Antwort**: Das Ergebnis einer Runde, das Text und Toolaufrufe enthalten kann. Lesen Sie `output_text` für eine Textantwort.

Weitere Informationen finden Sie in der [Schnellstartanleitung für Prompt-Agenten in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) zum Dienstlebenszyklus und zu Beispielen in anderen Sprachen.

**Anwendungsfälle**: Microsoft Foundry Agent Service wurde für Unternehmensanwendungen entwickelt, die eine sichere, skalierbare und flexible Bereitstellung von KI-Agenten erfordern.

## Worin unterscheiden sich diese Ansätze?
 
Es gibt zwar Überschneidungen, aber auch einige wesentliche Unterschiede hinsichtlich Design, Funktionen und angestrebter Anwendungsfälle:
 
- **Microsoft Agent Framework (MAF)**: Ist ein produktionsreifes SDK zum Erstellen von KI-Agenten. Es bietet eine optimierte API zum Erstellen von Agenten mit Toolaufrufen, Gesprächsverwaltung und Azure-Identitätsintegration.
- **Microsoft Foundry Agent Service**: Ist eine Plattform und ein Bereitstellungsdienst für Agenten in Microsoft Foundry. Sie bietet integrierte Verbindungen zu Diensten wie Azure OpenAI, Azure AI Search, Bing Search und Codeausführung.
 
Sie sind sich noch nicht sicher, wofür Sie sich entscheiden sollen?

### Anwendungsfälle
 
Sehen wir uns einige gängige Anwendungsfälle an, um herauszufinden, was für Sie geeignet ist:
 
> F: Ich entwickle produktive KI-Agentenanwendungen und möchte schnell loslegen
>

>A: Das Microsoft Agent Framework ist eine gute Wahl. Es bietet eine einfache, Python-typische API über `FoundryChatClient` mit der Sie Agenten mit Tools und Anweisungen in nur wenigen Codezeilen definieren können.

>F: Ich benötige eine Bereitstellung auf Unternehmensniveau mit Azure-Integrationen wie Search und Codeausführung
>
> A: Microsoft Foundry Agent Service ist die beste Wahl. Es handelt sich um einen Plattformdienst mit integrierten Funktionen für mehrere Modelle, Azure AI Search, Bing Search und Azure Functions. Damit lassen sich ganz einfach Agents im Foundry Portal erstellen und in großem Maßstab bereitstellen.
 
> F: Ich bin immer noch verwirrt. Nennen Sie mir einfach eine Option.
>
> A: Beginnen Sie mit dem Microsoft Agent Framework, um Ihre Agents zu erstellen, und verwenden Sie anschließend Microsoft Foundry Agent Service, wenn Sie sie in der Produktion bereitstellen und skalieren müssen. So können Sie Ihre Agent-Logik schnell weiterentwickeln und haben gleichzeitig einen klaren Weg zur Bereitstellung im Unternehmen.
 
Fassen wir die wichtigsten Unterschiede in einer Tabelle zusammen:

| Framework | Schwerpunkt | Kernkonzepte | Anwendungsfälle |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Optimiertes Agent-SDK mit Tool-Aufrufen | Agents, Tools, Azure Identity | Erstellen von KI-Agents, Tool-Nutzung, mehrstufige Workflows |
| Microsoft Foundry Agent Service | Flexible Modelle, Sicherheit für Unternehmen, Codegenerierung, Tool-Aufrufe | Modularität, Zusammenarbeit, Prozessorchestrierung | Sichere, skalierbare und flexible Bereitstellung von KI-Agents |

## Microsoft-Agenttypen auf einen Blick

Microsoft klassifiziert Agents nach Plattform. Daher kann dasselbe Wort unterschiedliche Optionen bezeichnen. Beginnen Sie mit einer Frage: **Wer ist für die Orchestrierung und die Laufzeit verantwortlich – Microsoft oder Sie?** Orchestrierung bedeutet zu entscheiden, was als Nächstes passiert: ein Modell aufrufen, ein Tool verwenden oder Arbeit delegieren. Die Laufzeit ist die Umgebung, in der diese Schritte ausgeführt werden.

Unterscheiden Sie diese Frage von den verhaltensbasierten Agenttypen in Lektion 01. Ein zielorientierter Reiseassistent könnte verschiedene Microsoft-Plattformen verwenden. Hier wählen Sie, wie Sie ihn erstellen und ausführen, nicht, welches Ziel er verfolgt. Entscheiden Sie zuerst, wie viel Kontrolle Sie über die Ausführung des Agents benötigen, und vergleichen Sie anschließend die Plattformoptionen.

### Microsoft 365 Copilot

Wenn Ihre Benutzer mit Microsoft 365 Copilot arbeiten, wählen Sie zwischen einer Erweiterung der eigenen Engine von Copilot und der Verbindung eines Agents mit einer eigenen Engine. Bei beiden Ansätzen kann ein Agent dort verfügbar sein, wo die Benutzer arbeiten. Der entscheidende Unterschied ist, wer die Modelle und die Orchestrierung kontrolliert.

| Typ | Was es ist | Wer es ausführt | Erstellen mit |
| --- | --- | --- | --- |
| Deklarativer Agent | Ergänzt den Orchestrator und die Modelle von Copilot um Ihre Anweisungen, Ihr Wissen und Ihre Aktionen. Übernimmt die Sicherheits-, Compliance- und Responsible-AI-Anforderungen von Microsoft 365. | Microsoft führt die Engine in Microsoft 365 aus. Kein zusätzliches Agent-Hosting erforderlich. | Agent Builder oder Copilot Studio; Work IQ Dev Tools ist derzeit die Empfehlung für unterstützte Pro-Code-Szenarien. |
| Agent mit benutzerdefinierter Engine | Ermöglicht Ihnen die Auswahl von Modellen, Orchestrierung, Wissen und Skills für komplexe, autonome oder Agent-zu-Agent-Szenarien. | Ihre ausgewählte Engine wird außerhalb der integrierten Copilot-Orchestrierung ausgeführt. Benutzerdefinierte Lösungen müssen außerhalb von Microsoft 365 gehostet werden; Copilot Studio bietet eine verwaltete Option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Entscheiden Sie nicht nur anhand der App, in der der Agent angezeigt wird. Eine Teams- oder Outlook-Benutzeroberfläche bedeutet nicht automatisch, dass es sich um einen deklarativen Agent handelt. Wenn Sie dahinter eigene Modelle und eine eigene Orchestrierung benötigen, ziehen Sie stattdessen einen Agent mit benutzerdefinierter Engine in Betracht. Bei einer benutzerdefinierten Engine sind Sie außerdem dafür verantwortlich, sicherzustellen, dass Ihre Lösung die Sicherheits-, Compliance- und Responsible-AI-Anforderungen erfüllt.

### Microsoft Foundry Agent Service

In Azure bietet Foundry Agent Service eine ähnliche Wahl zwischen Konfiguration und Code. Wählen Sie einen Prompt-Agent, wenn Anweisungen, ein Modell und Tools Ihren Bedarf abdecken. Wählen Sie einen gehosteten Agent, wenn Ihre Anwendung das Framework und die Orchestrierung bereitstellen muss.

| Typ | Was es ist | Wer es ausführt | Wählen Sie diesen Typ, wenn |
| --- | --- | --- | --- |
| Prompt-Agent | Eine versionierte Konfiguration aus Modell, Anweisungen und Tools, die über die Responses API aufgerufen wird. | Foundry führt die Orchestrierung und die Laufzeit aus. | Sie den schnellsten Weg möchten, ohne Orchestrierungscode bereitzustellen. |
| Prompt-Agent mit Microsoft Copilot-Harness (Vorschau) | Derselbe Prompt-Agent-Typ, mit einer optionalen verwalteten Harness-Laufzeit. | Foundry führt das Harness und dessen isolierten Arbeitsbereich aus. | Sie unterstützte mehrstufige Datei-, Tool- oder Skill-Aufgaben benötigen und Einschränkungen der Vorschau akzeptieren. |
| Sprachbasierter Prompt-Agent | Ein Echtzeit-Sprach-Agent, der über Voice Live verbunden wird. | Foundry verwaltet die Sprachorchestrierung. | Sie gesprochene Interaktionen benötigen, ohne die Sprachorchestrierung selbst zu hosten. |
| Gehosteter Agent | Ihr Code und Framework, etwa Microsoft Agent Framework oder LangGraph, werden in einem Container ausgeführt. | Sie sind für die Agent-Logik verantwortlich; Foundry stellt den Endpunkt, die Identität, die Skalierung und die Beobachtbarkeit bereit. | Sie benötigen ein eigenes Framework, einen eigenen Zustand, eine eigene Middleware oder eine Multi-Agent-Orchestrierung. Dies ist der Bereitstellungspfad für den Code des Agent Framework aus diesem Kurs. |

Für Aufrufe von Foundry ist kein gespeicherter Agent erforderlich. Rufen Sie die Responses API direkt auf, wenn Ihre Anwendung bei jeder Anfrage das Modell, die Anweisungen und die Tools bereitstellt. Unterscheiden Sie diese Option von einem gespeicherten Prompt-Agent: Die Agent-Definition befindet sich in Ihrer Anwendung und nicht in einer versionierten Foundry-Agentressource.

> [!NOTE]
> Deklarative Foundry-Workflows (Vorschau) wurde am 1. Dezember 2026 eingestellt. Verwenden Sie stattdessen die codebasierte Orchestrierung mit Microsoft Agent Framework. Diese Einstellung betrifft nicht die codebasierte Orchestrierung in gehosteten Agents. Siehe die [Anleitung zur Workflowmigration](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-Harness – eine Laufzeit, kein neuer Agenttyp

Ein Harness ist die Engine um das Modell herum, die den Agent-Loop ausführt. Das **Microsoft Copilot-Harness (Vorschau)** entscheidet zur Laufzeit über den nächsten Schritt, ruft Tools auf, wendet Skills an, arbeitet mit Dateien in einer Sandbox und delegiert Aufgaben an untergeordnete Agents. Microsoft führt diesen Loop und die Sandbox aus; Sie stellen das Wissen, die Skills und die Tools bereit.

**In Foundry (öffentlichen Vorschau)**, angekündigt am 28. Oktober 2026, ist das Harness eine optionale Laufzeit für Prompt-Agents. Ihre Ressource bleibt ein Prompt-Agent, und Sie rufen ihn weiterhin über die Responses API auf. Durch die Auswahl dieser Laufzeit wird Ihr Agent nicht zu einem gehosteten Agent.

Es bietet integrierte Tools für Dateisystem, Shell, Webabruf und untergeordnete Agents sowie unterstützte MCP-Tools und wiederverwendbare Skills, die als Ordner mit `SKILL.md`gepackt sind. Jede Unterhaltung erhält einen separaten, isolierten Arbeitsbereich. Stellen Sie einen Bezug zu [Context Engineering in Lektion 12](../12-context-engineering/README.md)her: Skills stellen dem Agent wiederverwendbare Verfahren und unterstützenden Kontext für seine Arbeit bereit.

**In Copilot Studio (Vorschau)**, ist das Harness eine Alternative zum Standard-Harness. Beschreiben Sie den Agent in natürlicher Sprache, statt explizite Unterhaltungsthemen zu erstellen. Skills ersetzen Prompt-Tools, Hooks ersetzen Themen und der Code-Interpreter ist integriert. Der Speicher (Vorschau) fügt Kontext aus früheren Interaktionen hinzu; lesen Sie [Lektion 13](../13-agent-memory/README.md) zu den zugrunde liegenden Speicherkonzepten. Das Erstellen, Testen, Evaluieren und Verwenden dieser Agents kann im Rahmen der nutzungsbasierten Abrechnung Copilot Credits verbrauchen.

Prüfen Sie vor der Auswahl die Einschränkungen der Vorschau. Wählen Sie in Foundry das Harness nur beim Erstellen des Agents aus; Sie können einen vorhandenen Agent nicht umstellen, und die Verwendung eines eigenen Modells wird nicht unterstützt. Auch in Copilot Studio treffen Sie die Auswahl bei der Erstellung. Die aktuelle Dokumentation unterstützt jedoch das Erstellen eines Harness-basierten Agents ausgehend von einem Agent mit Standard-Harness; eine Rückübertragung wird nicht unterstützt. Gehen Sie nicht davon aus, dass beide Plattformen dieselben Migrationsoptionen bieten. Microsoft empfiehlt die Foundry-Harness-Vorschau nicht für Produktionsworkloads.

### Welche Option sollte ich wählen?

> F: Mein Agent läuft in Teams oder Outlook, und ich möchte, dass Microsoft alles ausführt.
>
> A: Wählen Sie einen deklarativen Agent mit der Engine von Microsoft 365 Copilot.

> F: Ich möchte den schnellsten verwalteten Agent in Azure.
>
> A: Beginnen Sie mit einem Foundry-Prompt-Agent.

> F: Mein Prompt-Agent benötigt mehrstufige Aufgaben mit Dateien, Tools und Skills, und die Vorschau ist in Ordnung.
>
> A: Ziehen Sie einen Prompt-Agent mit dem Microsoft Copilot-Harness in Betracht (Vorschau).

> F: Ich benötige ein eigenes Framework, einen eigenen Zustand, eine eigene Middleware oder eine Multi-Agent-Orchestrierung.
>
> A: Wählen Sie einen gehosteten Foundry-Agent.

> F: Ich benötige eigene Modelle und eine eigene Orchestrierung, aber die Benutzer greifen über Microsoft 365 Copilot auf den Agent zu.
>
> A: Wählen Sie einen Agent mit benutzerdefinierter Engine.

Faustregel: **Soll Microsoft das Gehirn betreiben? Deklarativer Agent oder Prompt-Agent. Müssen Sie das Gehirn selbst betreiben? Agent mit benutzerdefinierter Engine oder gehosteter Agent.** Mit „Gehirn“ ist hier die Orchestrierung gemeint, nicht nur die Modellauswahl.

### Wissensüberprüfung

**1. Ist das Microsoft Copilot-Harness ein neuer Agenttyp?**

<details>
<summary>Antwort</summary>

Nein. Es ist eine Laufzeitoption; ein Foundry-Prompt-Agent bleibt ein Prompt-Agent.
</details>

**2. Welcher Foundry-Agenttyp stellt Microsoft Agent Framework-Code bereit?**

<details>
<summary>Antwort</summary>

Ein gehosteter Agent.
</details>

**3. Welcher Microsoft 365-Agenttyp verwendet den eigenen Orchestrator von Copilot?**

<details>
<summary>Antwort</summary>

Ein deklarativer Agent.
</details>

## Kann ich meine vorhandenen Tools aus dem Azure-Ökosystem direkt integrieren, oder benötige ich eigenständige Lösungen?

Die Antwort lautet: Ja, Sie können Ihre vorhandenen Tools aus dem Azure-Ökosystem direkt integrieren, insbesondere mit Microsoft Foundry Agent Service, da dieser nahtlos mit anderen Azure-Diensten zusammenarbeitet. Sie könnten beispielsweise Bing, Azure AI Search und Azure Functions integrieren. Außerdem ist der Dienst eng in Microsoft Foundry integriert.

Das Microsoft Agent Framework lässt sich über `FoundryChatClient` und Azure Identity ebenfalls in Azure-Dienste integrieren. So können Sie Azure-Dienste direkt über die Tools Ihres Agents aufrufen.

## Beispielcode

Führen Sie für das Foundry-Notebook die [Kurseinrichtung und die Anmeldeprüfungen](../00-course-setup/README.md#verify-your-setup)durch. Das separate Azure-OpenAI-Notebook ruft ein Modell direkt auf; ein erfolgreicher Lauf dort bestätigt nicht, dass Sie Zugriff auf Ihr Foundry-Projekt haben.

- Portalübung: [Erstellen eines Agents in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Erstellen und Aufrufen eines Foundry-Prompt-Agents mit dem Copilot-Harness (Vorschau)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Bereitstellen eines gehosteten Agent-Framework-Agents](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Weitere Fragen zu KI-Agent-Frameworks?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende zu treffen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agents zu erhalten.

## Referenzen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Übersicht über Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Deklarative Agents und Agents mit benutzerdefinierter Engine in Microsoft 365 Copilot im Vergleich</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Übersicht über Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-Agents in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Bereitstellen eines gehosteten Agents</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Beispiel für einen gehosteten Agent mit Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Verwenden des Microsoft Copilot-Harness mit Prompt-Agents (Vorschau)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Ankündigung des Microsoft Copilot-Harness in Foundry (28. Oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot-Harness in Copilot Studio (Vorschau)</a>

## Vorherige Lektion

[Einführung in KI-Agents und Anwendungsfälle für Agents](../01-intro-to-ai-agents/README.md)

## Nächste Lektion

[Agentische Entwurfsmuster verstehen](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->