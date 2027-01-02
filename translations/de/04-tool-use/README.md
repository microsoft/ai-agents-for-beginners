[![So entwirfst du gute KI-Agenten](../../../translated_images/de/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Entwurfsmuster für die Toolverwendung

Tools sind interessant, weil sie KI-Agenten ein breiteres Spektrum an Fähigkeiten ermöglichen. Statt dem Agenten nur eine begrenzte Anzahl von Aktionen zur Verfügung zu stellen, kann er durch das Hinzufügen eines Tools nun eine Vielzahl von Aktionen ausführen. In diesem Kapitel betrachten wir das Entwurfsmuster für die Toolverwendung, das beschreibt, wie KI-Agenten bestimmte Tools einsetzen können, um ihre Ziele zu erreichen.

## Einführung

In dieser Lektion beantworten wir die folgenden Fragen:

- Was ist das Entwurfsmuster für die Toolverwendung?
- Für welche Anwendungsfälle eignet es sich?
- Was sind die Elemente/und Bausteine, die zur Implementierung des Entwurfsmusters benötigt werden?
- Welche besonderen Aspekte sind beim Einsatz des Entwurfsmusters für die Toolverwendung zum Erstellen vertrauenswürdiger KI-Agenten zu beachten?

## Lernziele

Nach Abschluss dieser Lektion kannst du:

- das Entwurfsmuster für die Toolverwendung und seinen Zweck definieren.
- Anwendungsfälle identifizieren, für die sich das Entwurfsmuster für die Toolverwendung eignet.
- die wichtigsten Elemente verstehen, die zur Implementierung des Entwurfsmusters benötigt werden.
- Aspekte erkennen, die für die Vertrauenswürdigkeit von KI-Agenten wichtig sind, die dieses Entwurfsmuster verwenden.

## Was ist das Entwurfsmuster für die Toolverwendung?

Das **Entwurfsmuster für die Toolverwendung** konzentriert sich darauf, LLMs die Interaktion mit externen Tools zu ermöglichen, um bestimmte Ziele zu erreichen. Tools sind Code, den ein Agent ausführen kann, um Aktionen durchzuführen. Ein Tool kann eine einfache Funktion wie ein Taschenrechner oder ein API-Aufruf an einen Drittanbieterdienst sein, etwa zur Abfrage von Aktienkursen oder Wettervorhersagen. Im Kontext von KI-Agenten werden Tools so gestaltet, dass Agenten sie als Reaktion auf **vom Modell generierte Funktionsaufrufe**.

## Für welche Anwendungsfälle eignet es sich?

KI-Agenten können Tools nutzen, um komplexe Aufgaben zu erledigen, Informationen abzurufen oder Entscheidungen zu treffen. Das Entwurfsmuster für die Toolverwendung wird häufig in Szenarien eingesetzt, die eine dynamische Interaktion mit externen Systemen wie Datenbanken, Webdiensten oder Code-Interpretern erfordern. Diese Fähigkeit ist für eine Reihe unterschiedlicher Anwendungsfälle nützlich, darunter:

- **Dynamischer Informationsabruf:** Agenten können externe APIs oder Datenbanken abfragen, um aktuelle Daten abzurufen (z. B. das Abfragen einer SQLite-Datenbank zur Datenanalyse sowie das Abrufen von Aktienkursen oder Wetterinformationen).
- **Codeausführung und Interpretation:** Agenten können Code oder Skripte ausführen, um mathematische Probleme zu lösen, Berichte zu erstellen oder Simulationen durchzuführen.
- **Workflow-Automatisierung:** Automatisierung wiederkehrender oder mehrstufiger Workflows durch die Integration von Tools wie Aufgabenplanern, E-Mail-Diensten oder Datenpipelines.
- **Kundensupport:** Agenten können mit CRM-Systemen, Ticketing-Plattformen oder Wissensdatenbanken interagieren, um Anfragen von Benutzern zu beantworten.
- **Erstellung und Bearbeitung von Inhalten:** Agenten können Tools wie Grammatikprüfungen, Textzusammenfassungen oder Bewertungen der Inhaltssicherheit nutzen, um Aufgaben zur Inhaltserstellung zu unterstützen.

## Was sind die Elemente/bzw. Bausteine, die zur Implementierung des Entwurfsmusters für die Toolverwendung benötigt werden?

Diese Bausteine ermöglichen es dem KI-Agenten, eine Vielzahl von Aufgaben auszuführen. Sehen wir uns die wichtigsten Elemente an, die zur Implementierung des Entwurfsmusters für die Toolverwendung benötigt werden:

- **Funktions-//Tool-Schemas**: Detaillierte Definitionen der verfügbaren Tools, einschließlich Funktionsname, Zweck, erforderlicher Parameter und erwarteter Ausgaben. Anhand dieser Schemas kann das LLM verstehen, welche Tools verfügbar sind und wie gültige Anforderungen erstellt werden.

- **Logik zur Funktionsausführung**: Steuert, wie und wann Tools auf Grundlage der Absicht des Benutzers und des Gesprächskontexts aufgerufen werden. Dazu können Planungsmodule, Routingmechanismen oder bedingte Abläufe gehören, die die Verwendung von Tools dynamisch bestimmen.

- **System zur Nachrichtenverarbeitung**: Komponenten, die den Gesprächsablauf zwischen Benutzereingaben, LLM-Antworten, Tool-Aufrufen und Tool-Ausgaben verwalten.

- **Framework zur Tool-Integration**: Infrastruktur, die den Agenten mit verschiedenen Tools verbindet, unabhängig davon, ob es sich um einfache Funktionen oder komplexe externe Dienste handelt.

- **Fehlerbehandlung und Validierung**: Mechanismen zur Behandlung von Fehlern bei der Tool-Ausführung, zur Validierung von Parametern und zum Umgang mit unerwarteten Antworten.

- **Zustandsverwaltung**: Verfolgt den Gesprächskontext, vorherige Tool-Interaktionen und persistente Daten, um die Konsistenz über mehrere Gesprächsrunden hinweg sicherzustellen.

Sehen wir uns als Nächstes/Funktions-/Tool-Aufrufe genauer an.
 
### Funktions-//Tool-Aufrufe

Funktionsaufrufe sind die wichtigste Möglichkeit, Large Language Models ((LLMs)) die Interaktion mit Tools zu ermöglichen. Die Begriffe „Funktion“ und „Tool“ werden oft austauschbar verwendet, weil „Funktionen“ (Blöcke aus wiederverwendbarem Code) die „Tools“ sind, mit denen Agenten Aufgaben erledigen. Damit der Code einer Funktion aufgerufen werden kann, muss ein LLM die Anfrage des Benutzers mit der Funktionsbeschreibung abgleichen. Dazu wird dem LLM ein Schema mit den Beschreibungen aller verfügbaren Funktionen übermittelt. Anschließend wählt das LLM die für die Aufgabe am besten geeignete Funktion aus und gibt ihren Namen und ihre Argumente zurück. Die ausgewählte Funktion wird aufgerufen, ihre Antwort wird an das LLM zurückgesendet, das die Informationen nutzt, um auf die Anfrage des Benutzers zu antworten.

Um Funktionsaufrufe für Agenten zu implementieren, benötigen Entwickler:

1. ein LLM-Modell, das Funktionsaufrufe unterstützt
2. ein Schema mit Funktionsbeschreibungen
3. den Code für jede beschriebene Funktion

Betrachten wir als Beispiel die Ermittlung der aktuellen Uhrzeit in einer Stadt:

1. **Ein LLM initialisieren, das Funktionsaufrufe unterstützt:**

    Nicht alle Modelle unterstützen Funktionsaufrufe. Daher solltest du prüfen, ob das von dir verwendete LLM diese Funktion unterstützt.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> unterstützt Funktionsaufrufe. Wir können beginnen, indem wir den OpenAI-Client für Azure OpenAI initialisieren **Responses API** (den stabilen `/openai/v1/` Endpunkt — kein `api_version` erforderlich). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Ein Funktionsschema erstellen**:

    Als Nächstes definieren wir ein JSON-Schema mit dem Funktionsnamen, einer Beschreibung der Funktion sowie den Namen und Beschreibungen ihrer Parameter.
    Anschließend übergeben wir dieses Schema zusammen mit der Anfrage des Benutzers, die Uhrzeit in San Francisco zu ermitteln, an den zuvor erstellten Client. Wichtig ist dabei, dass ein **Tool-Aufruf** zurückgegeben wird, **und nicht** die endgültige Antwort auf die Frage. Wie bereits erwähnt, gibt das LLM den Namen der für die Aufgabe ausgewählten Funktion sowie die Argumente zurück, die an sie übergeben werden.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Der zur Ausführung der Aufgabe erforderliche Funktionscode:**

    Nachdem das LLM die auszuführende Funktion ausgewählt hat, muss der Code zur Erledigung der Aufgabe implementiert und ausgeführt werden.
    Wir können den Code zur Ermittlung der aktuellen Uhrzeit in Python implementieren. Außerdem müssen wir Code schreiben, um den Namen und die Argumente aus der response_message zu extrahieren, um das endgültige Ergebnis zu erhalten.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Funktionsaufrufe sind das Herzstück der meisten, wenn nicht aller Entwurfsmuster für die Toolverwendung durch Agenten. Die Implementierung von Grund auf kann jedoch manchmal eine Herausforderung sein.
Wie wir in [Lektion 2](../../../02-explore-agentic-frameworks) gelernt haben, stellen uns agentische Frameworks vorgefertigte Bausteine zur Implementierung der Toolverwendung bereit.
 
## Beispiele für die Toolverwendung mit agentischen Frameworks

Hier findest du einige Beispiele dafür, wie du das Entwurfsmuster für die Toolverwendung mit verschiedenen agentischen Frameworks implementieren kannst:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> ist ein Open-Source-KI-Framework zum Erstellen von KI-Agenten. Es vereinfacht Funktionsaufrufe, indem du Tools als Python-Funktionen mit dem `@tool` Decorator definieren kannst. Das Framework übernimmt die wechselseitige Kommunikation zwischen dem Modell und deinem Code. Außerdem ermöglicht es den Zugriff auf vorgefertigte Tools wie File Search und Code Interpreter über `FoundryChatClient`.

Das folgende Diagramm veranschaulicht den Ablauf von Funktionsaufrufen mit dem Microsoft Agent Framework:

![Funktionsaufrufe](../../../translated_images/de/functioncalling-diagram.a84006fc287f6014.webp)

Im Microsoft Agent Framework werden Tools als dekorierte Funktionen definiert. Wir können die zuvor gezeigte `get_current_time` Funktion mithilfe des `@tool` Decorators in ein Tool umwandeln. Das Framework serialisiert die Funktion und ihre Parameter automatisch und erstellt so das Schema, das an das LLM gesendet wird.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Tools von einem MCP-Server

Tools müssen nicht unbedingt Funktionen in deinem eigenen Code sein. Ein Server, der das Model Context Protocol ((MCP, behandelt in [Lektion 11](../11-agentic-protocols/README.md)) ) unterstützt, stellt seine Tools zusammen mit ihren Schemas bereit. Das Framework kann sie auf dieselbe Weise laden, wie es eine dekorierte Funktion serialisiert. `MCPStreamableHTTPTool` verbindet sich über HTTP mit einem solchen Server, liest die Tool-Schemas aus und stellt sie dem Modell neben allen lokalen Tools zur Verfügung.

Das folgende Beispiel verwendet den Websuchserver von <a href="https://keenable.ai" target="_blank">Keenable</a>. Er kann kostenlos und ohne Konto oder API-Schlüssel verwendet werden (Anfragen sind pro IP-Adresse ratenbegrenzt). Daher benötigst du nur die Zugangsdaten für dein Modell. Wie bei jedem Remote-Tool werden die vom Modell formulierten Abfragen an diesen Server gesendet.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Der Server stellt zwei Tools bereit: `search_web_pages` und `fetch_page_content`. Wenn eine Frage aktuelle Informationen erfordert, ruft das Modell `search_web_pages`auf, erhält Titel, URLs und Textausschnitte und formuliert daraus seine Antwort – derselbe Ablauf wie im `get_current_time` Beispiel oben.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ist ein verwalteter Dienst und kein zweites Agenten-Framework. Es kommt darauf an, wo ein Tool ausgeführt wird: Foundry führt gehostete Tools wie Code Interpreter aus, während deine Anwendung einen Aufruf einer benutzerdefinierten Funktion ausführen und dessen Ergebnis zurückgeben muss. Ein Gespräch kann den Verlauf über mehrere Runden hinweg speichern; die klassische Thread-/Run-API wird nicht benötigt.

Stell dir einen Vertriebsanalysten bei Contoso vor. Eine lokale Funktion könnte autorisierte Verkaufszahlen abrufen. Anschließend könnte ein gehostetes Tool diese Zahlen analysieren, ohne modellgenerierten Code auf dem Arbeitsplatzrechner des Analysten auszuführen.

![Agentic Service in Aktion](../../../translated_images/de/agent-service-in-action.34fb465c9a84659e.webp)

Das folgende Beispiel zeigt isoliert den Analyseschritt anhand synthetischer Zahlen. Es ruft direkt die Responses API des Projekts auf, ohne einen persistenten Agenten zu erstellen. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) erfordert ein unterstütztes Modell und eine unterstützte Region und kann zusätzliche Containerkosten verursachen. Er ist **nicht** für das Notebook dieser Lektion erforderlich.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Welche besonderen Aspekte sind beim Einsatz des Entwurfsmusters für die Toolverwendung zum Erstellen vertrauenswürdiger KI-Agenten zu beachten?

Ein häufiges Sicherheitsbedenken bei SQL-Abfragen, die dynamisch von LLMs generiert werden, ist das Risiko von SQL-Injection oder böswilligen Aktionen, etwa dem Löschen oder Manipulieren der Datenbank. Diese Bedenken sind berechtigt, lassen sich jedoch durch eine korrekte Konfiguration der Datenbankzugriffsberechtigungen wirksam mindern. Bei den meisten Datenbanken bedeutet dies, die Datenbank schreibgeschützt zu konfigurieren. Bei Datenbankdiensten wie PostgreSQL oder Azure SQL sollte der App eine schreibgeschützte (SELECT-) Rolle zugewiesen werden.

Die Ausführung der App in einer sicheren Umgebung bietet zusätzlichen Schutz. In Unternehmensszenarien werden Daten üblicherweise aus operativen Systemen extrahiert und in eine schreibgeschützte Datenbank oder ein Data Warehouse mit einem benutzerfreundlichen Schema überführt. So wird sichergestellt, dass die Daten sicher, leistungsoptimiert und gut zugänglich sind und die App nur eingeschränkten, schreibgeschützten Zugriff hat.

## Beispielcode

Schließe die Einrichtung des [Foundry-Notebooks](../00-course-setup/README.md#verify-your-setup)ab. Das Python-Notebook verwendet lokale Tool-Funktionen; es benötigt weder einen Remote-Toolserver noch einen Modell-API-Schlüssel.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Hast du weitere Fragen zu den Entwurfsmustern für die Toolverwendung?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten zu erhalten.

## Zusätzliche Ressourcen

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop zum Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop zu Contoso Creative Writer mit mehreren Agenten</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Übersicht über das Microsoft Agent Framework</a>

## Diesen Agenten per Smoke-Test überprüfen (Optional)

Nachdem du in [Lektion 16](../16-deploying-scalable-agents/README.md)gelernt hast, Agenten bereitzustellen, kannst du für diese Lektion einen Smoke-Test durchführen: `TravelToolAgent` (Ruft er weiterhin seine Tools auf und antwortet er?) mit [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Informationen zur Ausführung findest du unter [`tests/README.md`](../tests/README.md) .

## Vorherige Lektion

[Grundlagen agentischer Entwurfsmuster](../03-agentic-design-patterns/README.md)

## Nächste Lektion

[Agentisches RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->