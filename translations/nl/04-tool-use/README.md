[![Hoe ontwerp je goede AI-agenten](../../../translated_images/nl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Ontwerppatroon voor toolgebruik

Tools zijn interessant omdat ze AI-agenten een breder scala aan mogelijkheden bieden. In plaats van dat de agent een beperkte set acties kan uitvoeren, kan de agent met een tool nu een breed scala aan acties uitvoeren. In dit hoofdstuk bekijken we het ontwerppatroon voor toolgebruik, dat beschrijft hoe AI-agenten specifieke tools kunnen gebruiken om hun doelen te bereiken.

## Inleiding

In deze les willen we antwoord geven op de volgende vragen:

- Wat is het ontwerppatroon voor toolgebruik?
- Voor welke toepassingen kan het worden gebruikt?
- Welke elementen/bouwstenen zijn nodig om het ontwerppatroon te implementeren?
- Met welke speciale aandachtspunten moet rekening worden gehouden om met het ontwerppatroon voor toolgebruik betrouwbare AI-agenten te bouwen?

## Leerdoelen

Na het voltooien van deze les kun je:

- Het ontwerppatroon voor toolgebruik en het doel ervan definiëren.
- Toepassingen identificeren waarvoor het ontwerppatroon voor toolgebruik geschikt is.
- De belangrijkste elementen begrijpen die nodig zijn om het ontwerppatroon te implementeren.
- Aandachtspunten herkennen om de betrouwbaarheid te waarborgen van AI-agenten die dit ontwerppatroon gebruiken.

## Wat is het ontwerppatroon voor toolgebruik?

Het **ontwerppatroon voor toolgebruik** draait om het geven van de mogelijkheid aan LLM's om met externe tools te communiceren en specifieke doelen te bereiken. Tools zijn code die een agent kan uitvoeren om acties uit te voeren. Een tool kan een eenvoudige functie zijn, zoals een rekenmachine, of een API-aanroep naar een service van derden, zoals een service om aandelenkoersen op te vragen of weersvoorspellingen te bekijken. In de context van AI-agenten zijn tools ontworpen om door agenten te worden uitgevoerd als reactie op **functieaanroepen die door het model zijn gegenereerd**.

## Voor welke toepassingen kan het worden gebruikt?

AI-agenten kunnen tools gebruiken om complexe taken uit te voeren, informatie op te halen of beslissingen te nemen. Het ontwerppatroon voor toolgebruik wordt vaak gebruikt in scenario's waarin dynamische interactie met externe systemen nodig is, zoals databases, webservices of code-interpreters. Deze mogelijkheid is nuttig voor verschillende toepassingen, waaronder:

- **Dynamische informatie ophalen:** Agenten kunnen externe API's of databases bevragen om actuele gegevens op te halen (bijvoorbeeld een SQLite-database bevragen voor gegevensanalyse, aandelenkoersen of weersinformatie ophalen).
- **Code uitvoeren en interpreteren:** Agenten kunnen code of scripts uitvoeren om wiskundige problemen op te lossen, rapporten te genereren of simulaties uit te voeren.
- **Workflowautomatisering:** Repetitieve workflows of workflows met meerdere stappen automatiseren door tools zoals taakplanners, e-mailservices of datapijplijnen te integreren.
- **Klantenondersteuning:** Agenten kunnen communiceren met CRM-systemen, ticketplatforms of kennisbanken om vragen van gebruikers op te lossen.
- **Inhoud genereren en bewerken:** Agenten kunnen tools zoals grammaticacontrole, tekstsamenvatters of evaluatoren voor inhoudsveiligheid gebruiken om te helpen bij taken voor het maken van inhoud.

## Welke elementen/bouwstenen zijn nodig om het ontwerppatroon voor toolgebruik te implementeren?

Met deze bouwstenen kan de AI-agent een breed scala aan taken uitvoeren. Laten we de belangrijkste elementen bekijken die nodig zijn om het ontwerppatroon voor toolgebruik te implementeren:

- **Functie-/toolschema's**: Gedetailleerde definities van beschikbare tools, waaronder de functienaam, het doel, de vereiste parameters en de verwachte uitvoer. Met deze schema's kan de LLM begrijpen welke tools beschikbaar zijn en hoe geldige aanvragen moeten worden samengesteld.

- **Logica voor functie-uitvoering**: Bepaalt hoe en wanneer tools worden aangeroepen op basis van de intentie van de gebruiker en de gesprekscontext. Dit kan plannermodules, routeringsmechanismen of voorwaardelijke stromen omvatten die het toolgebruik dynamisch bepalen.

- **Systeem voor berichtverwerking**: Onderdelen die de gespreksstroom beheren tussen gebruikersinvoer, LLM-antwoorden, toolaanroepen en tooluitvoer.

- **Framework voor toolintegratie**: Infrastructuur die de agent verbindt met verschillende tools, of het nu eenvoudige functies of complexe externe services zijn.

- **Foutafhandeling en validatie**: Mechanismen om fouten bij de uitvoering van tools af te handelen, parameters te valideren en onverwachte antwoorden te beheren.

- **Statusbeheer**: Houdt de gesprekscontext, eerdere toolinteracties en persistente gegevens bij om consistentie tijdens gesprekken met meerdere beurten te waarborgen.

Laten we vervolgens functie-/toolaanroepen in meer detail bekijken.
 
### Functie-/toolaanroepen

Functieaanroepen zijn de belangrijkste manier waarop we Large Language Models (LLM's) met tools laten communiceren. Je ziet 'functie' en 'tool' vaak door elkaar gebruikt, omdat 'functies' (blokken herbruikbare code) de 'tools' zijn die agenten gebruiken om taken uit te voeren. Om de code van een functie aan te roepen, moet een LLM het verzoek van de gebruiker vergelijken met de beschrijving van de functies. Daarvoor wordt een schema met beschrijvingen van alle beschikbare functies naar de LLM gestuurd. De LLM selecteert vervolgens de meest geschikte functie voor de taak en geeft de naam en argumenten ervan terug. De geselecteerde functie wordt aangeroepen; het antwoord wordt teruggestuurd naar de LLM, die de informatie gebruikt om op het verzoek van de gebruiker te reageren.

Om functieaanroepen voor agenten te implementeren, hebben ontwikkelaars het volgende nodig:

1. Een LLM-model dat functieaanroepen ondersteunt
2. Een schema met functiebeschrijvingen
3. De code voor elke beschreven functie

Laten we het voorbeeld gebruiken van het opvragen van de huidige tijd in een stad:

1. **Een LLM initialiseren dat functieaanroepen ondersteunt:**

    Niet alle modellen ondersteunen functieaanroepen, dus het is belangrijk om te controleren of de LLM die je gebruikt dit ondersteunt.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ondersteunt functieaanroepen. We kunnen beginnen met het initialiseren van de OpenAI-client voor de Azure OpenAI **Responses API** (het stabiele `/openai/v1/`-eindpunt — `api_version` is niet nodig). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Een functieschema maken**:

    Vervolgens definiëren we een JSON-schema met de functienaam, een beschrijving van wat de functie doet, en de namen en beschrijvingen van de functieparameters.
    Vervolgens geven we dit schema door aan de eerder gemaakte client, samen met het verzoek van de gebruiker om de tijd in San Francisco op te vragen. Het is belangrijk om te weten dat er een **toolaanroep** wordt geretourneerd, en **niet** het definitieve antwoord op de vraag. Zoals eerder vermeld, retourneert de LLM de naam van de functie die voor de taak is geselecteerd, en de argumenten die eraan worden doorgegeven.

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
  
1. **De functiecode die nodig is om de taak uit te voeren:**

    Nu de LLM heeft gekozen welke functie moet worden uitgevoerd, moet de code die de taak uitvoert worden geïmplementeerd en uitgevoerd.
    We kunnen de code om de huidige tijd in Python op te vragen implementeren. We moeten ook de code schrijven om de naam en argumenten uit het response_message te halen en zo het eindresultaat te verkrijgen.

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

Functieaanroepen vormen de kern van de meeste, zo niet alle, ontwerpen voor toolgebruik door agenten. De implementatie ervan vanaf nul kan echter soms een uitdaging zijn.
Zoals we in [Les 2](../../../02-explore-agentic-frameworks) hebben geleerd, bieden agentframeworks kant-en-klare bouwstenen om toolgebruik te implementeren.
 
## Voorbeelden van toolgebruik met agentframeworks

Hier volgen enkele voorbeelden van hoe je het ontwerppatroon voor toolgebruik kunt implementeren met verschillende agentframeworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> is een open-source AI-framework voor het bouwen van AI-agenten. Het vereenvoudigt het gebruik van functieaanroepen doordat je tools als Python-functies met de `@tool`-decorator kunt definiëren. Het framework verzorgt de communicatie heen en weer tussen het model en je code. Het biedt ook toegang tot vooraf gebouwde tools zoals File Search en Code Interpreter via `FoundryChatClient`.

Het volgende diagram illustreert het proces van functieaanroepen met Microsoft Agent Framework:

![functieaanroepen](../../../translated_images/nl/functioncalling-diagram.a84006fc287f6014.webp)

In Microsoft Agent Framework worden tools gedefinieerd als functies met een decorator. We kunnen de functie `get_current_time` die we eerder zagen omzetten in een tool door de decorator `@tool` te gebruiken. Het framework serialiseert de functie en de parameters automatisch en maakt zo het schema dat naar de LLM wordt gestuurd.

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

#### Tools van een MCP-server

Tools hoeven geen functies in je eigen code te zijn. Een server die het Model Context Protocol (MCP, behandeld in [Les 11](../11-agentic-protocols/README.md)) ondersteunt, publiceert zijn tools samen met de bijbehorende schema's, en het framework kan ze op dezelfde manier laden als waarop het een functie met een decorator serialiseert. `MCPStreamableHTTPTool` maakt via HTTP verbinding met zo'n server, leest de toolschema's en biedt deze naast eventuele lokale tools aan het model aan.

In het onderstaande voorbeeld wordt de webzoekserver gebruikt die wordt gehost door <a href="https://keenable.ai" target="_blank">Keenable</a>. Deze is gratis te gebruiken zonder account of API-sleutel (aanvragen worden per IP-adres beperkt), dus de enige inloggegevens die je nodig hebt, zijn die voor je model. Net als bij elke externe tool worden de zoekopdrachten die het model opstelt naar die server verzonden.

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

De server publiceert twee tools, `search_web_pages` en `fetch_page_content`. Wanneer een vraag actuele informatie vereist, roept het model `search_web_pages` aan, ontvangt het titels, URL's en tekstfragmenten, en formuleert het op basis daarvan een antwoord. Dit is dezelfde cyclus als in het bovenstaande voorbeeld met `get_current_time`.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) is een beheerde service, geen tweede agentframework. Het is van belang waar een tool wordt uitgevoerd: Foundry voert gehoste tools uit, zoals Code Interpreter, terwijl je toepassing een aangepaste functieaanroep moet uitvoeren en het resultaat ervan moet teruggeven. Een gesprek kan de geschiedenis tussen beurten opslaan; de klassieke thread/run-API is niet nodig.

Stel je een verkoopanalist bij Contoso voor. Een lokale functie kan geautoriseerde verkoopcijfers ophalen. Vervolgens kan een gehoste tool die cijfers analyseren zonder modelgegenereerde code op het werkstation van de analist uit te voeren.

![Agentservice in actie](../../../translated_images/nl/agent-service-in-action.34fb465c9a84659e.webp)

In het volgende voorbeeld wordt de analysestap geïsoleerd met behulp van synthetische cijfers. Het voorbeeld roept de Responses API van het project rechtstreeks aan, zonder een persistente agent te maken. Voor [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) zijn een ondersteund model en een ondersteunde regio vereist; er kunnen afzonderlijke kosten voor de container in rekening worden gebracht. Deze is **niet** nodig voor het notitieblok van de les.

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

## Met welke speciale aandachtspunten moet rekening worden gehouden om met het ontwerppatroon voor toolgebruik betrouwbare AI-agenten te bouwen?

Een veelvoorkomend probleem bij SQL die dynamisch door LLM's wordt gegenereerd, is beveiliging, met name het risico op SQL-injectie of schadelijke acties, zoals het verwijderen of manipuleren van de database. Hoewel deze zorgen terecht zijn, kunnen ze effectief worden beperkt door de toegangsrechten voor de database goed te configureren. Voor de meeste databases houdt dit in dat de database als alleen-lezen wordt ingesteld. Voor databaseservices zoals PostgreSQL of Azure SQL moet de app een alleen-lezenrol (SELECT) krijgen.

De app in een beveiligde omgeving uitvoeren biedt extra bescherming. In bedrijfsscenario's worden gegevens doorgaans uit operationele systemen gehaald en omgezet in een alleen-lezen database of datawarehouse met een gebruiksvriendelijk schema. Zo zijn de gegevens beveiligd en geoptimaliseerd voor prestaties en toegankelijkheid, terwijl de app alleen-lezen toegang met beperkte rechten heeft.

## Voorbeeldcode

Voltooi de [installatie van het Foundry-notitieblok](../00-course-setup/README.md#verify-your-setup). Het Python-notitieblok gebruikt lokale toolfuncties; er is geen externe toolserver of API-sleutel voor het model nodig.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Heb je nog vragen over de ontwerppatronen voor toolgebruik?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agenten.

## Aanvullende bronnen

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop Contoso Creative Writer met meerdere agenten</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Overzicht van Microsoft Agent Framework</a>

## Deze agent testen (optioneel)

Nadat je in [Les 16](../16-deploying-scalable-agents/README.md) hebt geleerd hoe je agenten implementeert, kun je deze les-`TravelToolAgent` kort testen (roept het nog steeds zijn tools aan en geeft het antwoord?) met [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) voor instructies om het uit te voeren.

## Vorige les

[Inzicht in agentische ontwerppatronen](../03-agentic-design-patterns/README.md)

## Volgende les

[Agentische RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->