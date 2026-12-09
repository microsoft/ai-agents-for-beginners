[![Wie man gute KI-Agenten entwirft](../../../translated_images/de/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Entwurfsmuster für die Tool-Nutzung

Tools sind interessant, weil sie KI-Agenten ein breiteres Spektrum an Fähigkeiten verleihen. Statt auf eine begrenzte Menge möglicher Aktionen beschränkt zu sein, kann ein Agent durch das Hinzufügen eines Tools eine Vielzahl von Aktionen ausführen. In diesem Kapitel betrachten wir das Entwurfsmuster für die Tool-Nutzung, das beschreibt, wie KI-Agenten bestimmte Tools einsetzen können, um ihre Ziele zu erreichen.

## Einführung

In dieser Lektion möchten wir die folgenden Fragen beantworten:

- Was ist das Entwurfsmuster für die Tool-Nutzung?
- Auf welche Anwendungsfälle lässt es sich anwenden?
- Welche Elemente/Bausteine werden zur Implementierung des Entwurfsmusters benötigt?
- Was ist bei der Nutzung des Entwurfsmusters für die Tool-Nutzung zu beachten, um vertrauenswürdige KI-Agenten zu entwickeln?

## Lernziele

Nach Abschluss dieser Lektion wirst du in der Lage sein:

- Das Entwurfsmuster für die Tool-Nutzung und seinen Zweck zu definieren.
- Anwendungsfälle zu identifizieren, für die sich das Entwurfsmuster eignet.
- Die wichtigsten Elemente zu verstehen, die für die Implementierung des Entwurfsmusters benötigt werden.
- Aspekte zu erkennen, die bei der Verwendung dieses Entwurfsmusters für die Vertrauenswürdigkeit von KI-Agenten wichtig sind.

## Was ist das Entwurfsmuster für die Tool-Nutzung?

Das **Entwurfsmuster für die Tool-Nutzung** konzentriert sich darauf, LLMs die Interaktion mit externen Tools zu ermöglichen, um bestimmte Ziele zu erreichen. Tools sind Code, den ein Agent ausführen kann, um Aktionen durchzuführen. Ein Tool kann eine einfache Funktion wie ein Taschenrechner oder ein API-Aufruf an einen Drittanbieterdienst sein, etwa zur Abfrage von Aktienkursen oder Wettervorhersagen. Im Kontext von KI-Agenten sind Tools dafür ausgelegt, als Reaktion auf **modellgenerierte Funktionsaufrufe von Agenten ausgeführt zu werden**.

## Auf welche Anwendungsfälle lässt sich das Muster anwenden?

KI-Agenten können Tools nutzen, um komplexe Aufgaben zu erledigen, Informationen abzurufen oder Entscheidungen zu treffen. Das Entwurfsmuster für die Tool-Nutzung wird häufig in Szenarien eingesetzt, die eine dynamische Interaktion mit externen Systemen wie Datenbanken, Webdiensten oder Codeinterpretern erfordern. Diese Fähigkeit ist für zahlreiche Anwendungsfälle nützlich, darunter:

- **Dynamischer Informationsabruf:** Agenten können externe APIs oder Datenbanken abfragen, um aktuelle Daten abzurufen (z. B. eine SQLite-Datenbank zur Datenanalyse abfragen oder Aktienkurse beziehungsweise Wetterinformationen abrufen).
- **Codeausführung und -interpretation:** Agenten können Code oder Skripte ausführen, um mathematische Probleme zu lösen, Berichte zu erstellen oder Simulationen durchzuführen.
- **Workflow-Automatisierung:** Automatisierung wiederkehrender oder mehrstufiger Workflows durch die Integration von Tools wie Aufgabenplanern, E-Mail-Diensten oder Datenpipelines.
- **Kundensupport:** Agenten können mit CRM-Systemen, Ticketplattformen oder Wissensdatenbanken interagieren, um Nutzeranfragen zu lösen.
- **Erstellung und Bearbeitung von Inhalten:** Agenten können Tools wie Grammatikprüfungen, Textzusammenfassungen oder Prüfungen der Inhaltssicherheit nutzen, um bei der Erstellung von Inhalten zu helfen.

## Welche Elemente/Bausteine werden zur Implementierung des Entwurfsmusters für die Tool-Nutzung benötigt?

Diese Bausteine ermöglichen es dem KI-Agenten, eine Vielzahl von Aufgaben auszuführen. Sehen wir uns die wichtigsten Elemente an, die zur Implementierung des Entwurfsmusters für die Tool-Nutzung benötigt werden:

- **Funktions/Tool-Schemas**: Detaillierte Definitionen der verfügbaren Tools, einschließlich Funktionsname, Zweck, erforderlicher Parameter und erwarteter Ausgaben. Diese Schemas ermöglichen es dem LLM zu verstehen, welche Tools verfügbar sind und wie gültige Anfragen erstellt werden.

- **Logik zur Funktionsausführung**: Legt anhand der Nutzerabsicht und des Gesprächskontexts fest, wie und wann Tools aufgerufen werden. Dazu können Planungsmodule, Routingmechanismen oder bedingte Abläufe gehören, die die Tool-Nutzung dynamisch bestimmen.

- **Nachrichtenverarbeitungssystem**: Komponenten, die den Gesprächsablauf zwischen Nutzereingaben, LLM-Antworten, Tool-Aufrufen und Tool-Ausgaben steuern.

- **Framework zur Tool-Integration**: Infrastruktur, die den Agenten mit verschiedenen Tools verbindet, ob einfache Funktionen oder komplexe externe Dienste.

- **Fehlerbehandlung und Validierung**: Mechanismen zur Behandlung von Fehlern bei der Tool-Ausführung, zur Validierung von Parametern und zum Umgang mit unerwarteten Antworten.

- **Zustandsverwaltung**: Verfolgt den Gesprächskontext, frühere Tool-Interaktionen und persistente Daten, um die Konsistenz über mehrere Gesprächsrunden hinweg sicherzustellen.

Als Nächstes sehen wir uns Funktions/Tool-Aufrufe genauer an.
 
### Funktions/Tool-Aufrufe

Funktionsaufrufe sind die wichtigste Methode, um großen Sprachmodellen (LLMs) die Interaktion mit Tools zu ermöglichen. Die Begriffe „Funktion“ und „Tool“ werden häufig austauschbar verwendet, weil „Funktionen“ (wiederverwendbare Codeblöcke) die „Tools“ sind, mit denen Agenten Aufgaben ausführen. Damit der Code einer Funktion aufgerufen werden kann, muss ein LLM die Nutzeranfrage mit der Funktionsbeschreibung vergleichen. Dazu wird dem LLM ein Schema mit den Beschreibungen aller verfügbaren Funktionen gesendet. Das LLM wählt dann die für die Aufgabe am besten geeignete Funktion aus und gibt deren Namen und Argumente zurück. Die ausgewählte Funktion wird aufgerufen und ihre Antwort an das LLM zurückgesendet, das die Informationen nutzt, um auf die Nutzeranfrage zu antworten.

Um Funktionsaufrufe für Agenten zu implementieren, benötigen Entwickler:

1. Ein LLM-Modell, das Funktionsaufrufe unterstützt
2. Ein Schema mit Funktionsbeschreibungen
3. Den Code für jede beschriebene Funktion

Veranschaulichen wir dies am Beispiel der Abfrage der aktuellen Uhrzeit in einer Stadt:

1. **Ein LLM initialisieren, das Funktionsaufrufe unterstützt:**

    Nicht alle Modelle unterstützen Funktionsaufrufe. Daher ist es wichtig zu prüfen, ob das verwendete LLM sie unterstützt.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> unterstützt Funktionsaufrufe. Wir können damit beginnen, den OpenAI-Client für die Azure OpenAI **Responses API** (den stabilen `/openai/v1/` Endpunkt – kein `api_version` erforderlich). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Ein Funktionsschema erstellen**:

    Als Nächstes definieren wir ein JSON-Schema, das den Funktionsnamen, eine Beschreibung der Funktion sowie die Namen und Beschreibungen der Funktionsparameter enthält.
    Anschließend übergeben wir dieses Schema zusammen mit der Nutzeranfrage nach der Uhrzeit in San Francisco an den zuvor erstellten Client. Wichtig ist, dass ein **Tool-Aufruf** zurückgegeben wird, **nicht** die endgültige Antwort auf die Frage. Wie bereits erwähnt, gibt das LLM den Namen der für die Aufgabe ausgewählten Funktion und die an sie zu übergebenden Argumente zurück.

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

    Nachdem das LLM die auszuführende Funktion ausgewählt hat, muss der Code zur Ausführung der Aufgabe implementiert und ausgeführt werden.
    Wir können den Code zum Abrufen der aktuellen Uhrzeit in Python implementieren. Außerdem müssen wir den Code schreiben, um den Namen und die Argumente aus der response_message zu extrahieren und das endgültige Ergebnis zu erhalten.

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

Funktionsaufrufe stehen im Mittelpunkt der meisten, wenn nicht aller Entwürfe für die Tool-Nutzung durch Agenten. Ihre Implementierung von Grund auf kann jedoch manchmal schwierig sein.
Wie wir in [Lektion 2](../../../02-explore-agentic-frameworks) gelernt haben, stellen agentische Frameworks vorgefertigte Bausteine zur Implementierung der Tool-Nutzung bereit.
 
## Beispiele für die Tool-Nutzung mit agentischen Frameworks

Hier sind einige Beispiele dafür, wie du das Entwurfsmuster für die Tool-Nutzung mit verschiedenen agentischen Frameworks implementieren kannst:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> ist ein Open-Source-KI-Framework zur Entwicklung von KI-Agenten. Es vereinfacht die Verwendung von Funktionsaufrufen, indem es dir ermöglicht, Tools als Python-Funktionen mit dem `@tool` Dekorator zu definieren. Das Framework übernimmt die Kommunikation zwischen dem Modell und deinem Code. Außerdem bietet es Zugriff auf vorgefertigte Tools wie File Search und Code Interpreter über `FoundryChatClient`.

Das folgende Diagramm veranschaulicht den Ablauf von Funktionsaufrufen mit dem Microsoft Agent Framework:

![Funktionsaufruf](../../../translated_images/de/functioncalling-diagram.a84006fc287f6014.webp)

Im Microsoft Agent Framework werden Tools als dekorierte Funktionen definiert. Wir können die zuvor gezeigte Funktion `get_current_time` mithilfe des `@tool` Dekorators in ein Tool umwandeln. Das Framework serialisiert die Funktion und ihre Parameter automatisch und erstellt so das Schema, das an das LLM gesendet wird.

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

Tools müssen keine Funktionen in deinem eigenen Code sein. Ein Server, der das Model Context Protocol unterstützt (MCP, behandelt in [Lektion 11](../11-agentic-protocols/README.md)) stellt seine Tools zusammen mit ihren Schemas bereit. Das Framework kann sie auf dieselbe Weise laden, wie es eine dekorierte Funktion serialisiert. `MCPStreamableHTTPTool` verbindet sich über HTTP mit einem solchen Server, liest die Tool-Schemas und bietet sie dem Modell neben allen lokalen Tools an.

Das folgende Beispiel verwendet den Websuchserver, der von <a href="https://keenable.ai" target="_blank">Keenable</a>gehostet wird. Er kann kostenlos und ohne Konto oder API-Schlüssel genutzt werden (Anfragen sind pro IP-Adresse begrenzt), sodass du nur die Zugangsdaten für dein Modell benötigst. Wie bei jedem Remote-Tool werden die vom Modell formulierten Suchanfragen an diesen Server gesendet.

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

Der Server stellt zwei Tools bereit, `search_web_pages` und `fetch_page_content`. Wenn für eine Frage aktuelle Informationen benötigt werden, ruft das Modell `search_web_pages`auf, erhält Titel, URLs und Textausschnitte zurück und formuliert daraus seine Antwort. Dies ist derselbe Ablauf wie im obigen `get_current_time` Beispiel.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ist ein verwalteter Dienst und kein zweites Agenten-Framework. Es ist wichtig, wo ein Tool ausgeführt wird: Foundry führt gehostete Tools wie Code Interpreter aus, während deine Anwendung einen benutzerdefinierten Funktionsaufruf ausführen und dessen Ergebnis zurückgeben muss. Eine Konversation kann den Verlauf über mehrere Gesprächsrunden speichern; die klassische Thread/Run-API wird nicht benötigt.

Stell dir einen Vertriebsanalysten bei Contoso vor. Eine lokale Funktion könnte freigegebene Verkaufszahlen abrufen. Ein gehostetes Tool könnte diese Zahlen anschließend analysieren, ohne modellgenerierten Code auf dem Arbeitsplatzrechner des Analysten auszuführen.

![Agenten-Dienst in Aktion](../../../translated_images/de/agent-service-in-action.34fb465c9a84659e.webp)

Das folgende Beispiel isoliert den Analyseschritt anhand synthetischer Zahlen. Es ruft die Responses API des Projekts direkt auf, ohne einen persistenten Agenten zu erstellen. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) erfordert ein unterstütztes Modell und eine unterstützte Region und kann zusätzliche Containerkosten verursachen. Er ist **nicht** für das Notebook dieser Lektion erforderlich.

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

## Was ist bei der Nutzung des Entwurfsmusters für die Tool-Nutzung zu beachten, um vertrauenswürdige KI-Agenten zu entwickeln?

Ein häufiges Bedenken bei dynamisch von LLMs generiertem SQL ist die Sicherheit, insbesondere das Risiko von SQL-Injection oder schädlichen Aktionen wie dem Löschen oder Manipulieren der Datenbank. Diese Bedenken sind berechtigt, lassen sich aber durch die korrekte Konfiguration der Datenbankzugriffsrechte wirksam verringern. Bei den meisten Datenbanken bedeutet dies, sie schreibgeschützt zu konfigurieren. Bei Datenbankdiensten wie PostgreSQL oder Azure SQL sollte der Anwendung eine schreibgeschützte (SELECT) Rolle zugewiesen werden.

Die Ausführung der Anwendung in einer sicheren Umgebung erhöht den Schutz zusätzlich. In Unternehmensszenarien werden Daten üblicherweise aus operativen Systemen extrahiert und in eine schreibgeschützte Datenbank oder ein Data Warehouse mit einem benutzerfreundlichen Schema transformiert. Dieser Ansatz stellt sicher, dass die Daten geschützt und für Leistung und Zugänglichkeit optimiert sind und dass die Anwendung nur eingeschränkten Lesezugriff hat.

## Codebeispiele

Schließe die [Einrichtung des Foundry-Notebooks](../00-course-setup/README.md#verify-your-setup)ab. Das Python-Notebook verwendet lokale Tool-Funktionen; es benötigt weder einen Remote-Tool-Server noch einen Modell-API-Schlüssel.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Weitere Fragen zu den Entwurfsmustern für die Tool-Nutzung?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende zu treffen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten zu erhalten.

## Weitere Ressourcen

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Übersicht über das Microsoft Agent Framework</a>

## Smoke-Test für diesen Agenten (Optional)

Nachdem du in [Lektion 16](../16-deploying-scalable-agents/README.md)gelernt hast, Agenten bereitzustellen, kannst du den `TravelToolAgent` (ruft er seine Tools noch auf und antwortet er?) dieser Lektion mit [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)einem Smoke-Test unterziehen. Siehe [`tests/README.md`](../tests/README.md) für die Anleitung zur Ausführung.

## Vorherige Lektion

[Agentische Entwurfsmuster verstehen](../03-agentic-design-patterns/README.md)

## Nächste Lektion

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->