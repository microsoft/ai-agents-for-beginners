[![Erkundung von KI-Agenten-Frameworks](../../../translated_images/de/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# KI-Agenten-Frameworks erkunden

KI-Agenten-Frameworks sind Softwareplattformen, die das Erstellen, Bereitstellen und Verwalten von KI-Agenten vereinfachen. Sie bieten Entwicklern vorgefertigte Komponenten, Abstraktionen und Tools, die die Entwicklung komplexer KI-Systeme erleichtern.

Diese Frameworks bieten standardisierte Ansätze für häufige Herausforderungen bei der Entwicklung von KI-Agenten. So können sich Entwickler auf die besonderen Aspekte ihrer Anwendungen konzentrieren. Sie verbessern die Skalierbarkeit, Zugänglichkeit und Effizienz beim Erstellen von KI-Systemen.

## Einführung 

Diese Lektion behandelt folgende Fragen:

- Was sind KI-Agenten-Frameworks und was ermöglichen sie Entwicklern?
- Wie können Teams sie nutzen, um schnell Prototypen zu erstellen, zu iterieren und die Fähigkeiten ihrer Agenten zu verbessern?
- Worin unterscheiden sich die von Microsoft entwickelten Frameworks und Tools (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> und <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kann ich meine vorhandenen Tools aus dem Azure-Ökosystem direkt integrieren oder benötige ich eigenständige Lösungen?
- Was ist Microsoft Foundry Agent Service und wie unterstützt er mich?
- Welche Microsoft-Agententypen passen zu Ihren Anforderungen und wie verändert die Microsoft Copilot Harness (Vorschau) die Laufzeit?

## Lernziele

Diese Lektion soll Ihnen helfen, Folgendes zu verstehen:

- Die Rolle von KI-Agenten-Frameworks in der KI-Entwicklung.
- Wie Sie KI-Agenten-Frameworks zum Erstellen intelligenter Agenten nutzen.
- Wichtige Fähigkeiten, die durch KI-Agenten-Frameworks ermöglicht werden.
- Die Unterschiede zwischen Microsoft Agent Framework und Microsoft Foundry Agent Service.
- Wie Sie Microsoft-Agententypen danach auswählen, wer Orchestrierung und Laufzeit verantwortet, und einen Agententyp von der Microsoft Copilot Harness unterscheiden (Vorschau).

## Was sind KI-Agenten-Frameworks und was ermöglichen sie Entwicklern?

Herkömmliche KI-Frameworks können Ihnen helfen, KI in Ihre Apps zu integrieren und diese auf folgende Weise zu verbessern:

- **Personalisierung**: KI kann Nutzerverhalten und Vorlieben analysieren, um personalisierte Empfehlungen, Inhalte und Erlebnisse bereitzustellen.
Beispiel: Streamingdienste wie Netflix nutzen KI, um Filme und Serien auf Grundlage des Wiedergabeverlaufs vorzuschlagen und so das Engagement und die Zufriedenheit der Nutzer zu steigern.
- **Automatisierung und Effizienz**: KI kann wiederkehrende Aufgaben automatisieren, Arbeitsabläufe optimieren und die betriebliche Effizienz verbessern.
Beispiel: Kundendienst-Apps nutzen KI-gestützte Chatbots für häufige Anfragen. Das verkürzt die Antwortzeiten und entlastet menschliche Mitarbeitende für komplexere Anliegen.
- **Verbesserte Nutzererfahrung**: KI kann die gesamte Nutzererfahrung durch intelligente Funktionen wie Spracherkennung, Verarbeitung natürlicher Sprache und Textvorhersage verbessern.
Beispiel: Virtuelle Assistenten wie Siri und Google Assistant nutzen KI, um Sprachbefehle zu verstehen und darauf zu reagieren. Das erleichtert Nutzern die Interaktion mit ihren Geräten.

### Das klingt alles gut – warum brauchen wir also ein KI-Agenten-Framework?

KI-Agenten-Frameworks sind mehr als reine KI-Frameworks. Sie ermöglichen die Erstellung intelligenter Agenten, die mit Nutzern, anderen Agenten und ihrer Umgebung interagieren können, um bestimmte Ziele zu erreichen. Diese Agenten können autonom handeln, Entscheidungen treffen und sich an veränderte Bedingungen anpassen. Sehen wir uns einige wichtige Fähigkeiten an, die KI-Agenten-Frameworks ermöglichen:

- **Zusammenarbeit und Koordination von Agenten**: Ermöglichen die Erstellung mehrerer KI-Agenten, die zusammenarbeiten, kommunizieren und sich koordinieren können, um komplexe Aufgaben zu lösen.
- **Aufgabenautomatisierung und -verwaltung**: Bieten Mechanismen zur Automatisierung mehrstufiger Arbeitsabläufe, zur Delegation von Aufgaben und zur dynamischen Aufgabenverwaltung zwischen Agenten.
- **Kontextverständnis und Anpassung**: Statten Agenten mit der Fähigkeit aus, Kontext zu verstehen, sich an veränderte Umgebungen anzupassen und Entscheidungen anhand von Echtzeitinformationen zu treffen.

Zusammenfassend ermöglichen Agenten Ihnen also mehr: Sie heben die Automatisierung auf eine neue Stufe und helfen, intelligentere Systeme zu erstellen, die sich an ihre Umgebung anpassen und aus ihr lernen können.

## Wie lassen sich die Fähigkeiten eines Agenten schnell prototypisieren, iterativ entwickeln und verbessern?

Dieser Bereich entwickelt sich schnell. Die meisten KI-Agenten-Frameworks bieten jedoch gemeinsame Elemente, die das schnelle Erstellen und iterative Weiterentwickeln von Prototypen erleichtern: modulare Komponenten, Tools für die Zusammenarbeit und Lernen in Echtzeit. Sehen wir sie uns genauer an:

- **Modulare Komponenten nutzen**: KI-SDKs bieten vorgefertigte Komponenten wie Konnektoren für KI und Speicher, Funktionsaufrufe mittels natürlicher Sprache oder Code-Plug-ins, Promptvorlagen und vieles mehr.
- **Tools für die Zusammenarbeit nutzen**: Gestalten Sie Agenten mit bestimmten Rollen und Aufgaben, sodass sie gemeinsame Arbeitsabläufe testen und verfeinern können.
- **In Echtzeit lernen**: Implementieren Sie Feedbackschleifen, in denen Agenten aus Interaktionen lernen und ihr Verhalten dynamisch anpassen.

### Modulare Komponenten nutzen

SDKs wie Microsoft Agent Framework bieten vorgefertigte Komponenten wie KI-Konnektoren, Tooldefinitionen und Agentenverwaltung.

**Wie Teams diese nutzen können**: Teams können diese Komponenten schnell zu einem funktionsfähigen Prototyp zusammensetzen, ohne bei null anfangen zu müssen. Das ermöglicht schnelles Experimentieren und Iterieren.

**So funktioniert es in der Praxis**: Sie können einen vorgefertigten Parser verwenden, um Informationen aus Nutzereingaben zu extrahieren, ein Speichermodul zum Speichern und Abrufen von Daten und einen Promptgenerator für die Interaktion mit Nutzern – ohne diese Komponenten selbst von Grund auf erstellen zu müssen.

**Beispielcode**. Sehen wir uns ein Beispiel an, wie Sie Microsoft Agent Framework mit `FoundryChatClient` verwenden können, damit das Modell mithilfe von Toolaufrufen auf Nutzereingaben antwortet:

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

Dieses Beispiel zeigt, wie Sie einen vorgefertigten Parser nutzen können, um wichtige Informationen aus Nutzereingaben zu extrahieren, etwa Abflugort, Ziel und Datum einer Fluganfrage. Dieser modulare Ansatz ermöglicht es Ihnen, sich auf die übergeordnete Logik zu konzentrieren.

### Tools für die Zusammenarbeit nutzen

Frameworks wie Microsoft Agent Framework erleichtern das Erstellen mehrerer Agenten, die zusammenarbeiten können.

**Wie Teams diese nutzen können**: Teams können Agenten mit bestimmten Rollen und Aufgaben gestalten. So können sie gemeinsame Arbeitsabläufe testen und verfeinern und die Effizienz des Gesamtsystems verbessern.

**So funktioniert es in der Praxis**: Sie können ein Agententeam erstellen, in dem jeder Agent eine spezialisierte Funktion übernimmt, etwa Datenabruf, Analyse oder Entscheidungsfindung. Diese Agenten können kommunizieren und Informationen austauschen, um ein gemeinsames Ziel zu erreichen, beispielsweise eine Nutzeranfrage zu beantworten oder eine Aufgabe abzuschließen.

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

Der vorherige Code zeigt, wie Sie eine Aufgabe erstellen, bei der mehrere Agenten zur Analyse von Daten zusammenarbeiten. Jeder Agent erfüllt eine bestimmte Funktion, und die Aufgabe wird durch Koordination der Agenten ausgeführt, um das gewünschte Ergebnis zu erreichen. Durch dedizierte Agenten mit spezialisierten Rollen können Sie die Effizienz und Leistung bei der Aufgabenausführung verbessern.

### In Echtzeit lernen

Fortschrittliche Frameworks bieten Funktionen zum Kontextverständnis und zur Anpassung in Echtzeit.

**Wie Teams diese nutzen können**: Teams können Feedbackschleifen implementieren, in denen Agenten aus Interaktionen lernen und ihr Verhalten dynamisch anpassen. Das führt zur kontinuierlichen Verbesserung und Verfeinerung ihrer Fähigkeiten.

**So funktioniert es in der Praxis**: Agenten können Nutzerfeedback, Umgebungsdaten und Aufgabenergebnisse analysieren, um ihre Wissensbasis zu aktualisieren, Entscheidungsalgorithmen anzupassen und ihre Leistung im Laufe der Zeit zu verbessern. Dieser iterative Lernprozess ermöglicht es Agenten, sich an veränderte Bedingungen und Nutzervorlieben anzupassen und so die Wirksamkeit des Gesamtsystems zu erhöhen.

## Worin unterscheiden sich Microsoft Agent Framework und Microsoft Foundry Agent Service?

Es gibt viele Möglichkeiten, diese Ansätze zu vergleichen. Sehen wir uns einige wichtige Unterschiede hinsichtlich Design, Fähigkeiten und angestrebter Anwendungsfälle an:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework bietet SDKs zum Erstellen von Agenten und Multi-Agenten-Arbeitsabläufen. `FoundryChatClient` verbindet Ihre Anwendung mit einer Modellbereitstellung in einem Foundry-Projekt; es erstellt oder veröffentlicht keinen von Foundry verwalteten Agenten. Der Code und die Tools werden im aufrufenden Prozess ausgeführt, und Azure Identity ermöglicht den Zugriff ohne Schlüssel.

**Anwendungsfälle**: Erstellen produktionsreifer KI-Agenten mit Toolnutzung, mehrstufigen Arbeitsabläufen und Integrationsszenarien für Unternehmen.

Hier sind einige wichtige Grundkonzepte von Microsoft Agent Framework:

- **Agenten**. `FoundryChatClient` ist der Modellclient. Der Aufruf von `provider.as_agent()` erstellt einen Agent Framework-Agenten in Ihrer Anwendung, der mit einem Namen, Anweisungen und Tools konfiguriert ist. Der Agent kann:
  - **Nutzernachrichten verarbeiten** und mithilfe einer Modellbereitstellung in Ihrem Foundry-Projekt Antworten generieren.
  - **Tools aufrufen** und zwar automatisch anhand des Gesprächskontexts.
  - **Eine Unterhaltung fortsetzen** wenn Ihre Anwendung denselben Thread erneut verwendet.

  Hier ist ein Codeausschnitt, der zeigt, wie Sie einen Agenten erstellen:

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

- **Tools**. Das Framework unterstützt die Definition von Tools als Python-Funktionen, die der Agent automatisch aufrufen kann. Tools werden beim Erstellen des Agenten registriert:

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

- **Multi-Agenten-Koordination**. Sie können mehrere Agenten mit unterschiedlichen Spezialisierungen erstellen und ihre Arbeit koordinieren:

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

- **Azure Identity-Integration**. Das Framework verwendet `AzureCliCredential` (oder `DefaultAzureCredential`) für eine sichere Authentifizierung ohne Schlüssel, sodass API-Schlüssel nicht direkt verwaltet werden müssen.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (früher Azure AI Agent Service) ist eine verwaltete Plattform zum Erstellen, Bereitstellen und Skalieren von Agenten. Sie unterstützt Prompt-Agenten, sprachbasierte Prompt-Agenten und gehostete Agenten mit unterstützten Modellen und Tools von Microsoft Foundry.

Foundry stellt Identität, Skalierung und Überwachbarkeit bereit. Die Wahl des Agententyps bestimmt, ob Foundry die Orchestrierung verwaltet oder Ihren eigenen Agentencode ausführt.

Das Python-Hauptnotebook führt den Agenten in Ihrem Kernel aus und sendet Anfragen an die Responses API des Projekts. Um den Agenten stattdessen in Foundry auszuführen, erstellen Sie einen verwalteten Prompt-Agenten oder stellen Sie Ihren Framework-Code als gehosteten Agenten bereit.

### Einen verwalteten Prompt-Agenten erstellen

Anders als `provider.as_agent()`, `project.agents.create_version()` speichert eine versionierte Definition in Ihrem Projekt. Dieses Beispiel verwendet die Konfiguration aus [Kurseinrichtung](../00-course-setup/README.md). Es stellt einem Menüassistenten zwei Fragen in derselben Unterhaltung und entfernt anschließend die Unterhaltung und die erstellte Version.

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

### Einen Prompt-Agenten mit der Microsoft Copilot Harness erstellen (Vorschau)

Die Harness ist eine optionale Laufzeitumgebung für einen **neuen Prompt-Agenten**, kein weiterer Agententyp. Führen Sie das [Beispiel zum Erstellen und Aufrufen der Harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) vom Stammverzeichnis des Repositorys aus, nachdem Sie die [Kurseinrichtung](../00-course-setup/README.md)abgeschlossen haben. Es verwendet den Projektendpunkt und die Modellbereitstellung in `.env`, erstellt einen eindeutig benannten Prompt-Agenten, ruft ihn über einen agentenspezifischen Responses-Client auf und löscht anschließend die Unterhaltung und den Agenten.

Das Beispiel fordert die Harness auf, in ihrem isolierten Arbeitsbereich einen fiktiven Reiseplan zu erstellen und zu lesen. Die integrierten Arbeitsbereichstools sind standardmäßig aktiviert, die Verfügbarkeit von Modellen und Tools hängt jedoch von der Projektregion und den Dienstrichtlinien ab. Das Projekt benötigt **Foundry User**, und das Modell muss Reasoning und Toolaufrufe in einer Region unterstützen, die die Harness unterstützt. Vorschaufunktionen können sich ändern, und Microsoft empfiehlt die Foundry Harness-Vorschau nicht für den Produktionseinsatz. Die Harness benötigt eine explizite Unterhaltung und den agentenspezifischen Endpunkt; ersetzen Sie diesen nicht durch den Responses-Endpunkt auf Projektebene oder `previous_response_id`.

### Einen gehosteten Agenten bereitstellen

Ein gehosteter Agent führt Ihren Framework-Code in Foundry aus. Anders als beim obigen Prompt-Agenten-Beispiel wird bei diesem Ansatz Anwendungscode paketiert und bereitgestellt. Er benötigt die Rolle **Foundry Project Manager** , ein kompatibles Projekt/Modell sowie Voraussetzungen für gehostete Agenten wie Application Insights. Folgen Sie der [Schnellstartanleitung für gehostete Agenten](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) und dem zugehörigen [Microsoft Agent Framework Responses-Beispiel](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) für einen aktuellen End-to-End-Ablauf zum Erstellen, Bereitstellen, Aufrufen und Aufräumen.

Der vorhandene [LangGraph Responses-Host aus Lektion 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) zeigt, wie Framework-Code das Responses-Protokoll lokal bedienen kann; er ist für sich genommen keine Foundry-Bereitstellung. In [Lektion 16](../16-deploying-scalable-agents/README.md) finden Sie Muster für die Produktionsbereitstellung.

### Grundkonzepte

- **Agentenversion**: das in Foundry gespeicherte Modell sowie die dort gespeicherten Anweisungen und Tools. Durch die Referenzierung des Agenten anhand seines Namens kann der Dienst diese Definition bei jedem Gesprächsschritt verwenden.
- **Unterhaltung**: der dienstseitige Verlauf, den beide Aufrufe gemeinsam nutzen. Durch die erneute Verwendung seiner ID versteht der Menüassistent, worauf sich „es“ bezieht.
- **Antwort**: das Ergebnis eines Gesprächsschritts, das Text und Toolaufrufe enthalten kann. Lesen Sie `output_text` für eine Textantwort aus.

In der [Schnellstartanleitung für Microsoft Foundry Prompt-Agenten](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) finden Sie den Lebenszyklus des Dienstes und Beispiele in anderen Sprachen.

**Anwendungsfälle**: Microsoft Foundry Agent Service ist für Unternehmensanwendungen konzipiert, die eine sichere, skalierbare und flexible Bereitstellung von KI-Agenten benötigen.

## Worin unterscheiden sich diese Ansätze?
 
Es klingt zwar nach Überschneidungen, doch es gibt einige wichtige Unterschiede hinsichtlich Design, Fähigkeiten und angestrebter Anwendungsfälle:
 
- **Microsoft Agent Framework (MAF)**: Ist ein produktionsreifes SDK zum Erstellen von KI-Agenten. Es bietet eine schlanke API zum Erstellen von Agenten mit Toolaufrufen, Unterhaltungsverwaltung und Azure Identity-Integration.
- **Microsoft Foundry Agent Service**: Ist eine Plattform und ein Bereitstellungsdienst für Agenten in Microsoft Foundry. Er bietet integrierte Verbindungen zu Diensten wie Azure OpenAI, Azure AI Search, Bing Search und Codeausführung.
 
Sie sind sich noch nicht sicher, wofür Sie sich entscheiden sollen?

### Anwendungsfälle
 
Vielleicht können wir Ihnen helfen, indem wir einige häufige Anwendungsfälle durchgehen:
 
> F: Ich entwickle produktive KI-Agentenanwendungen und möchte schnell loslegen.
>

>A: Microsoft Agent Framework ist eine gute Wahl. Es bietet über `FoundryChatClient` eine einfache, Python-typische API, mit der Sie Agenten mit Tools und Anweisungen in nur wenigen Codezeilen definieren können.

>F: Ich benötige eine unternehmenstaugliche Bereitstellung mit Azure-Integrationen wie Suche und Codeausführung.
>
> A: Microsoft Foundry Agent Service ist die beste Wahl. Es ist ein Plattformdienst, der integrierte Funktionen für mehrere Modelle, Azure AI Search, Bing Search und Azure Functions bereitstellt. Damit lassen sich Ihre Agents ganz einfach im Foundry-Portal erstellen und in großem Umfang bereitstellen.
 
> F: Ich bin immer noch verwirrt, nennen Sie mir einfach eine Option.
>
> A: Beginnen Sie mit dem Microsoft Agent Framework, um Ihre Agents zu erstellen, und verwenden Sie anschließend Microsoft Foundry Agent Service, wenn Sie sie in der Produktion bereitstellen und skalieren müssen. Mit diesem Ansatz können Sie schnell an der Logik Ihrer Agents arbeiten und verfügen gleichzeitig über einen klaren Weg zur Bereitstellung in Unternehmen.
 
Fassen wir die wichtigsten Unterschiede in einer Tabelle zusammen:

| Framework | Schwerpunkt | Zentrale Konzepte | Anwendungsfälle |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Optimiertes Agent-SDK mit Toolaufrufen | Agents, Tools, Azure Identity | Erstellen von KI-Agents, Toolnutzung, mehrstufige Workflows |
| Microsoft Foundry Agent Service | Flexible Modelle, Sicherheit für Unternehmen, Codegenerierung, Toolaufrufe | Modularität, Zusammenarbeit, Prozessorchestrierung | Sichere, skalierbare und flexible Bereitstellung von KI-Agents |

## Microsoft-Agenttypen auf einen Blick

Microsoft klassifiziert Agents nach Plattform. Daher kann dasselbe Wort verschiedene Optionen bezeichnen. Beginnen Sie mit einer Frage: **Wer ist für die Orchestrierung und Laufzeitumgebung verantwortlich – Microsoft oder Sie?** Orchestrierung bedeutet, zu entscheiden, was als Nächstes geschieht: ein Modell aufrufen, ein Tool verwenden oder Arbeit delegieren. Die Laufzeitumgebung führt diese Schritte aus.

Halten Sie diese Frage getrennt von den verhaltensbasierten Agenttypen in Lektion 01. Ein zielbasierter Reiseassistent kann verschiedene Microsoft-Plattformen nutzen. Hier entscheiden Sie, wie Sie ihn erstellen und ausführen, nicht, welches Ziel er verfolgt. Entscheiden Sie zunächst, wie viel der Ausführung des Agents Sie selbst verantworten müssen, und vergleichen Sie dann die Plattformoptionen.

### Microsoft 365 Copilot

Wenn Ihre Benutzer mit Microsoft 365 Copilot arbeiten, haben Sie die Wahl, entweder Copilots eigene Engine zu erweitern oder einen Agent mit eigener Engine anzubinden. Mit beiden Ansätzen können Sie einen Agent dort verfügbar machen, wo die Benutzer arbeiten. Der entscheidende Unterschied ist, wer seine Modelle und die Orchestrierung steuert.

| Typ | Was es ist | Wer es ausführt | Erstellen mit |
| --- | --- | --- | --- |
| Deklarativer Agent | Ergänzt Copilots Orchestrator und Modelle um Ihre Anweisungen, Ihr Wissen und Ihre Aktionen. Übernimmt die Sicherheits-, Compliance- und Responsible-AI-Anforderungen von Microsoft 365. | Microsoft führt die Engine in Microsoft 365 aus. Kein zusätzliches Agent-Hosting erforderlich. | Agent Builder oder Copilot Studio; Work IQ Dev Tools ist die aktuelle Empfehlung für unterstützte Pro-Code-Szenarien. |
| Agent mit benutzerdefinierter Engine | Ermöglicht Ihnen die Auswahl von Modellen, Orchestrierung, Wissen und Fähigkeiten für komplexe, autonome oder Agent-zu-Agent-Szenarien. | Ihre ausgewählte Engine wird außerhalb der integrierten Copilot-Orchestrierung ausgeführt. Benutzerdefinierte Lösungen müssen außerhalb von Microsoft 365 gehostet werden; Copilot Studio bietet eine verwaltete Option. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Entscheiden Sie nicht allein danach, in welcher App der Agent erscheint. Eine Teams- oder Outlook-Erfahrung bedeutet nicht automatisch, dass es sich um einen deklarativen Agent handelt. Wenn Sie hinter dieser Erfahrung eigene Modelle und Orchestrierung benötigen, sollten Sie stattdessen einen Agent mit benutzerdefinierter Engine in Betracht ziehen. Bei einer benutzerdefinierten Engine sind Sie außerdem dafür verantwortlich, sicherzustellen, dass Ihre Lösung die Sicherheits-, Compliance- und Responsible-AI-Anforderungen erfüllt.

### Microsoft Foundry Agent Service

In Azure bietet Foundry Agent Service eine ähnliche Wahl zwischen Konfiguration und Code. Wählen Sie einen Prompt-Agent, wenn Anweisungen, ein Modell und Tools Ihren Bedarf abdecken. Wählen Sie einen gehosteten Agent, wenn Ihre Anwendung das Framework und die Orchestrierung bereitstellen muss.

| Typ | Was es ist | Wer es ausführt | Wählen Sie diesen Typ, wenn |
| --- | --- | --- | --- |
| Prompt-Agent | Eine versionierte Konfiguration aus Modell, Anweisungen und Tools, die über die Responses API aufgerufen wird. | Foundry führt die Orchestrierung und Laufzeitumgebung aus. | Sie den schnellsten Weg möchten, ohne Orchestrierungscode bereitzustellen. |
| Prompt-Agent mit Microsoft Copilot-Harness (Vorschau) | Derselbe Prompt-Agent-Typ mit einer optionalen verwalteten Harness-Laufzeitumgebung. | Foundry führt das Harness und seinen isolierten Arbeitsbereich aus. | Sie unterstützte mehrstufige Datei-, Tool- oder Skill-Aufgaben benötigen und Einschränkungen der Vorschauversion akzeptieren. |
| Sprachbasierter Prompt-Agent | Ein Echtzeit-Sprachagent, der über Voice Live angebunden ist. | Foundry verwaltet die Sprachorchestrierung. | Sie gesprochene Interaktionen benötigen, ohne die Sprachorchestrierung selbst zu hosten. |
| Gehosteter Agent | Ihr Code und Framework, etwa Microsoft Agent Framework oder LangGraph, werden in einem Container ausgeführt. | Sie verantworten die Agent-Logik; Foundry stellt Endpunkt, Identität, Skalierung und Beobachtbarkeit bereit. | Sie ein eigenes Framework, einen eigenen Zustand, eine eigene Middleware oder eine Multi-Agent-Orchestrierung benötigen. Dies ist der Bereitstellungspfad für den Agent-Framework-Code dieses Kurses. |

Für einen Aufruf von Foundry ist kein gespeicherter Agent erforderlich. Rufen Sie die Responses API direkt auf, wenn Ihre Anwendung bei jeder Anforderung Modell, Anweisungen und Tools bereitstellt. Unterscheiden Sie diese Option von einem gespeicherten Prompt-Agent: Die Agentdefinition befindet sich in Ihrer Anwendung und nicht in einer versionierten Foundry-Agentressource.

> [!NOTE]
> Deklarative Foundry-Workflows (Vorschau) wurden am 1. Dezember 2026 eingestellt. Verwenden Sie stattdessen codebasierte Orchestrierung mit Microsoft Agent Framework. Diese Einstellung betrifft nicht die codebasierte Orchestrierung in gehosteten Agents. Weitere Informationen finden Sie in den [Migrationshinweisen für Workflows](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-Harness – eine Laufzeitumgebung, kein neuer Agenttyp

Ein Harness ist die Engine rund um das Modell, die die Agent-Schleife ausführt. Das **Microsoft Copilot-Harness (Vorschau)** entscheidet zur Laufzeit über den nächsten Schritt, ruft Tools auf, wendet Skills an, arbeitet mit Dateien in einer Sandbox und delegiert Aufgaben an Subagents. Microsoft führt diese Schleife und Sandbox aus; Sie stellen das Wissen, die Skills und die Tools bereit.

**In Foundry (öffentliche Vorschau)** wurde das Harness am 28. Oktober 2026 angekündigt und ist eine optionale Laufzeitumgebung für Prompt-Agents. Ihre Ressource bleibt ein Prompt-Agent, und Sie rufen ihn weiterhin über die Responses API auf. Wenn Sie diese Laufzeitumgebung auswählen, wird Ihr Agent dadurch nicht zu einem gehosteten Agent.

Es bietet integrierte Dateisystem-, Shell-, Webfetch- und Subagent-Tools sowie unterstützte MCP-Tools und wiederverwendbare Skills, die als Ordner mit `SKILL.md` gepackt sind. Jede Unterhaltung erhält einen separaten, isolierten Arbeitsbereich. Setzen Sie dies in Beziehung zum [Kontext-Engineering in Lektion 12](../12-context-engineering/README.md): Skills stellen dem Agent wiederverwendbare Verfahren und unterstützenden Kontext für seine Arbeit bereit.

**In Copilot Studio (Vorschau)** ist das Harness eine Alternative zum Standard-Harness. Beschreiben Sie den Agent in natürlicher Sprache, anstatt explizite Unterhaltungsthemen zu erstellen. Skills ersetzen Prompt-Tools, Hooks ersetzen Themen und der Codeinterpreter ist integriert. Memory (Vorschau) ergänzt Kontext aus früheren Interaktionen; in [Lektion 13](../13-agent-memory/README.md) finden Sie die zugrunde liegenden Konzepte zu Memory. Das Erstellen, Testen, Bewerten und Verwenden dieser Agents kann über eine nutzungsbasierte Abrechnung Copilot Credits verbrauchen.

Prüfen Sie vor der Auswahl die Einschränkungen der Vorschauversion. In Foundry können Sie das Harness nur beim Erstellen des Agents auswählen; einen bestehenden Agent können Sie nicht umstellen, und Bring Your Own Model wird nicht unterstützt. In Copilot Studio treffen Sie die Auswahl ebenfalls bei der Erstellung. Die aktuelle Dokumentation unterstützt jedoch das Erstellen eines Harness-gestützten Agents aus einem Agent mit Standard-Harness; eine Rückübertragung wird nicht unterstützt. Gehen Sie nicht davon aus, dass beide Plattformen identische Migrationsoptionen bieten. Microsoft empfiehlt das Foundry-Harness in der Vorschau nicht für Produktionsworkloads.

### Welche Option sollte ich wählen?

> F: Mein Agent ist in Teams oder Outlook verfügbar, und ich möchte, dass Microsoft alles ausführt.
>
> A: Wählen Sie einen deklarativen Agent mit der Engine von Microsoft 365 Copilot.

> F: Ich möchte den schnellsten verwalteten Agent in Azure.
>
> A: Beginnen Sie mit einem Foundry-Prompt-Agent.

> F: Mein Prompt-Agent muss mehrstufige Aufgaben mit Dateien, Tools und Skills ausführen, und eine Vorschauversion ist in Ordnung.
>
> A: Ziehen Sie einen Prompt-Agent mit dem Microsoft Copilot-Harness (Vorschau) in Betracht.

> F: Ich benötige ein eigenes Framework, einen eigenen Zustand, eine eigene Middleware oder eine Multi-Agent-Orchestrierung.
>
> A: Wählen Sie einen gehosteten Foundry-Agent.

> F: Ich benötige eigene Modelle und Orchestrierung, aber die Benutzer greifen über Microsoft 365 Copilot auf den Agent zu.
>
> A: Wählen Sie einen Agent mit benutzerdefinierter Engine.

Faustregel: **Soll Microsoft das Gehirn ausführen? Deklarativer Agent oder Prompt-Agent. Müssen Sie das Gehirn selbst verantworten? Agent mit benutzerdefinierter Engine oder gehosteter Agent.** Mit „Gehirn“ ist hier die Orchestrierung gemeint, nicht nur die Modellauswahl.

### Wissensüberprüfung

**1. Ist das Microsoft Copilot-Harness ein neuer Agenttyp?**

<details>
<summary>Antwort</summary>

Nein. Es ist eine Auswahl der Laufzeitumgebung; ein Foundry-Prompt-Agent bleibt ein Prompt-Agent.
</details>

**2. Welcher Foundry-Agenttyp stellt Microsoft Agent Framework-Code bereit?**

<details>
<summary>Antwort</summary>

Ein gehosteter Agent.
</details>

**3. Welcher Microsoft-365-Agenttyp verwendet Copilots eigenen Orchestrator?**

<details>
<summary>Antwort</summary>

Ein deklarativer Agent.
</details>

## Kann ich meine vorhandenen Tools aus dem Azure-Ökosystem direkt integrieren, oder benötige ich eigenständige Lösungen?

Ja, Sie können Ihre vorhandenen Tools aus dem Azure-Ökosystem direkt integrieren, insbesondere mit Microsoft Foundry Agent Service, da dieser nahtlos mit anderen Azure-Diensten zusammenarbeitet. Sie könnten beispielsweise Bing, Azure AI Search und Azure Functions integrieren. Außerdem ist eine umfassende Integration mit Microsoft Foundry verfügbar.

Das Microsoft Agent Framework lässt sich über `FoundryChatClient` und Azure Identity ebenfalls in Azure-Dienste integrieren, sodass Sie Azure-Dienste direkt über Ihre Agent-Tools aufrufen können.

## Beispielcode

Führen Sie für das Foundry-Notebook die [Kurseinrichtung und die Anmeldeprüfungen](../00-course-setup/README.md#verify-your-setup) durch. Das separate Azure-OpenAI-Notebook ruft ein Modell direkt auf; ein erfolgreicher Durchlauf dort prüft nicht den Zugriff auf Ihr Foundry-Projekt.

- Portalübung: [Erstellen eines Agents in Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Erstellen und Aufrufen eines Foundry-Prompt-Agents mit dem Copilot-Harness (Vorschau)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Bereitstellen eines gehosteten Agent-Framework-Agents](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Haben Sie weitere Fragen zu KI-Agent-Frameworks?

Besuchen Sie den [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agents zu erhalten.

## Referenzen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Übersicht über Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Vergleich deklarativer Agents und Agents mit benutzerdefinierter Engine in Microsoft 365 Copilot</a>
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

[Grundlagen agentischer Designmuster](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->