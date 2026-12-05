[![Hoe Ontwerp je Goede AI-Agenten](../../../translated_images/nl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik op de bovenstaande afbeelding om de video van deze les te bekijken)_

# Ontwerp Patroon voor Hulpmiddelgebruik

Hulpmiddelen zijn interessant omdat ze AI-agenten een bredere reeks mogelijkheden bieden. In plaats van dat de agent een beperkte set acties kan uitvoeren, kan de agent door een hulpmiddel toe te voegen nu een breed scala aan acties uitvoeren. In dit hoofdstuk bekijken we het Ontwerp Patroon voor Hulpmiddelgebruik, dat beschrijft hoe AI-agenten specifieke hulpmiddelen kunnen gebruiken om hun doelen te bereiken.

## Introductie

In deze les willen we de volgende vragen beantwoorden:

- Wat is het ontwerp patroon voor hulpmiddelgebruik?
- Voor welke gebruikssituaties kan het worden toegepast?
- Wat zijn de elementen/bouwstenen die nodig zijn om het ontwerp patroon te implementeren?
- Wat zijn de speciale aandachtspunten bij het gebruik van het ontwerp patroon voor hulpmiddelgebruik om betrouwbare AI-agenten te bouwen?

## Leerdoelen

Na het afronden van deze les kun je:

- Het Ontwerp Patroon voor Hulpmiddelgebruik definiëren en het doel ervan uitleggen.
- Gebruikssituaties identificeren waarin het Ontwerp Patroon voor Hulpmiddelgebruik toepasbaar is.
- De belangrijkste elementen begrijpen die nodig zijn om het ontwerp patroon te implementeren.
- Aandachtspunten herkennen om betrouwbaarheid te waarborgen bij AI-agenten die dit ontwerp patroon gebruiken.

## Wat is het Ontwerp Patroon voor Hulpmiddelgebruik?

Het **Ontwerp Patroon voor Hulpmiddelgebruik** richt zich op het geven aan LLM's van de mogelijkheid om te interageren met externe hulpmiddelen om specifieke doelen te bereiken. Hulpmiddelen zijn code die door een agent kan worden uitgevoerd om acties uit te voeren. Een hulpmiddel kan een eenvoudige functie zijn zoals een rekenmachine, of een API-aanroep naar een derde partijservice zoals het opzoeken van aandelenkoersen of het weerbericht. In de context van AI-agenten zijn hulpmiddelen ontworpen om te worden uitgevoerd door agenten als reactie op **modelgegenereerde functie-aanroepen**.

## Voor welke gebruikssituaties kan het worden toegepast?

AI-agenten kunnen hulpmiddelen benutten om complexe taken te voltooien, informatie op te halen of beslissingen te nemen. Het ontwerp patroon voor hulpmiddelgebruik wordt vaak gebruikt in scenario's die dynamische interactie met externe systemen vereisen, zoals databases, webservices of code-interpreters. Deze mogelijkheid is nuttig voor verschillende use cases, waaronder:

- **Dynamische Informatieopvraging:** Agenten kunnen externe API's of databases raadplegen om actuele gegevens te verkrijgen (bijv. een SQLite-database raadplegen voor data-analyse, het ophalen van aandelenkoersen of weerinformatie).
- **Code-uitvoering en Interpretatie:** Agenten kunnen code of scripts uitvoeren om wiskundige problemen op te lossen, rapporten te genereren of simulaties uit te voeren.
- **Automatisering van Werkstromen:** Het automatiseren van repetitieve of meerstaps werkstromen door hulpmiddelen te integreren zoals taakplanners, e-mailservices of datapijplijnen.
- **Klantenservice:** Agenten kunnen interactie hebben met CRM-systemen, ticketingsystemen of kennisbanken om gebruikersvragen op te lossen.
- **Inhoud Genereren en Bewerken:** Agenten kunnen hulpmiddelen gebruiken zoals grammaticacontroleurs, tekstop-sommers of contentveiligheidsevaluators om te helpen bij het maken van inhoud.

## Wat zijn de elementen/bouwstenen die nodig zijn om het ontwerp patroon voor hulpmiddelgebruik te implementeren?

Deze bouwstenen stellen de AI-agent in staat een breed scala aan taken uit te voeren. Laten we de belangrijkste elementen bekijken die nodig zijn om het Ontwerp Patroon voor Hulpmiddelgebruik te implementeren:

- **Functie-/Hulpmiddel-schema's**: Gedetailleerde definities van beschikbare hulpmiddelen, inclusief functienaam, doel, vereiste parameters en verwachte resultaten. Deze schema's stellen de LLM in staat te begrijpen welke hulpmiddelen beschikbaar zijn en hoe valide verzoeken worden opgebouwd.

- **Logica voor Functie-uitvoering**: Regelt hoe en wanneer hulpmiddelen worden aangeroepen op basis van de intentie van de gebruiker en de context van het gesprek. Dit kan planner-modules, routeringsmechanismen of conditionele flows omvatten die het gebruik van hulpmiddelen dynamisch bepalen.

- **Berichtafhandelingssysteem**: Componenten die de conversatiestroom beheren tussen gebruikersinvoer, LLM-antwoorden, hulpmiddelaanroepen en hulpmiddeluitvoer.

- **Framework voor Hulpmiddelintegratie**: Infrastructuur die de agent verbindt met verschillende hulpmiddelen, of het nu eenvoudige functies zijn of complexe externe services.

- **Foutafhandeling & Validatie**: Mechanismen om mislukkingen bij hulpmiddeluitvoering af te handelen, parameters te valideren en onverwachte reacties te beheren.

- **Statusbeheer**: Houdt de context van het gesprek, eerdere interacties met hulpmiddelen en persistente data bij om consistentie te waarborgen bij multi-turn interacties.

Laten we nu dieper kijken naar Functie-/Hulpmiddel-aanroep.
 
### Functie-/Hulpmiddel-aanroep

Functie-aanroep is de primaire manier waarop we Large Language Models (LLM's) in staat stellen te interageren met hulpmiddelen. Je zult vaak zien dat 'Functie' en 'Hulpmiddel' door elkaar worden gebruikt omdat 'functies' (herbruikbare codeblokken) de 'hulpmiddelen' zijn die agenten gebruiken om taken uit te voeren. Om de code van een functie aan te roepen, moet een LLM het verzoek van de gebruiker vergelijken met de beschrijving van de functies. Om dit te doen wordt een schema met beschrijvingen van alle beschikbare functies naar de LLM gestuurd. De LLM selecteert vervolgens de meest geschikte functie voor de taak en retourneert de naam en argumenten. De geselecteerde functie wordt uitgevoerd, de respons wordt teruggestuurd naar de LLM, die deze informatie gebruikt om op het verzoek van de gebruiker te reageren.

Voor ontwikkelaars die functie-aanroep voor agenten willen implementeren, zijn de volgende benodigdheden:

1. Een LLM-model dat functie-aanroep ondersteunt
2. Een schema met functiebeschrijvingen
3. De code voor elke beschreven functie

Laten we het voorbeeld gebruiken van het verkrijgen van de huidige tijd in een stad om het te illustreren:

1. **Initialiseer een LLM die functie-aanroep ondersteunt:**

    Niet alle modellen ondersteunen functie-aanroep, dus het is belangrijk om te controleren of de LLM die je gebruikt dat wel doet.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ondersteunt functie-aanroep. We kunnen beginnen met het initiëren van de OpenAI client tegen de Azure OpenAI **Responses API** (de stabiele `/openai/v1/` endpoint — geen `api_version` nodig). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Maak een Functie Schema**:

    Vervolgens definiëren we een JSON-schema dat de functienaam, beschrijving van wat de functie doet, en de namen en beschrijvingen van de functieparameters bevat.
    We zullen dit schema doorgeven aan de eerder gemaakte client, samen met het verzoek van de gebruiker om de tijd in San Francisco te vinden. Wat belangrijk is om te weten is dat er een **hulpmiddel-aanroep** wordt teruggegeven, **niet** het uiteindelijke antwoord op de vraag. Zoals eerder vermeld, retourneert de LLM de naam van de functie die voor de taak is geselecteerd, en de argumenten die eraan worden doorgegeven.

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

    Nu de LLM heeft gekozen welke functie uitgevoerd moet worden, moet de code die de taak uitvoert worden geïmplementeerd en uitgevoerd.
    We kunnen de code om de huidige tijd op te halen implementeren in Python. We zullen ook code moeten schrijven om de naam en argumenten uit de response_message te extraheren om het uiteindelijke resultaat te krijgen.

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

Functie-aanroep staat centraal in de meeste, zo niet alle, agent-ontwerp patronen voor hulpmiddelgebruik, maar het zelf implementeren kan soms uitdagend zijn.
Zoals we leerden in [Les 2](../../../02-explore-agentic-frameworks), bieden agent-frameworks ons kant-en-klare bouwstenen om hulpmiddelgebruik te implementeren.
 
## Voorbeelden van Hulpmiddelgebruik met Agent Frameworks

Hier zijn enkele voorbeelden van hoe je het Ontwerp Patroon voor Hulpmiddelgebruik kunt implementeren met verschillende agent-frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> is een open-source AI-framework voor het bouwen van AI-agenten. Het vereenvoudigt het proces van functie-aanroep door je toe te staan hulpmiddelen te definiëren als Python-functies met de `@tool` decorator. Het framework handelt de communicatie tussen het model en jouw code af. Het biedt ook toegang tot vooraf gebouwde hulpmiddelen zoals Bestandszoeker en Code Interpreter via `FoundryChatClient`.

De volgende afbeelding illustreert het proces van functie-aanroep met het Microsoft Agent Framework:

![functie-aanroep](../../../translated_images/nl/functioncalling-diagram.a84006fc287f6014.webp)

In het Microsoft Agent Framework worden hulpmiddelen gedefinieerd als gedecoreerde functies. We kunnen de `get_current_time` functie die we eerder zagen omzetten in een hulpmiddel door de `@tool` decorator te gebruiken. Het framework serialiseert automatisch de functie en zijn parameters, en creëert het schema om naar de LLM te sturen.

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

#### Hulpmiddelen van een MCP-server

Hulpmiddelen hoeven geen functies in je eigen code te zijn. Een server die het Model Context Protocol (MCP, behandeld in [Les 11](../11-agentic-protocols/README.md)) ondersteunt, publiceert zijn hulpmiddelen samen met hun schema's, en het framework kan ze laden zoals het een gedecoreerde functie serialiseert. `MCPStreamableHTTPTool` maakt verbinding met zo'n server via HTTP, leest de hulpmiddel-schema's en biedt deze aan het model aan naast eventuele lokale hulpmiddelen.

Het onderstaande voorbeeld gebruikt de webzoekserver gehost door <a href="https://keenable.ai" target="_blank">Keenable</a>. Deze is gratis te gebruiken zonder account of API-sleutel (verzoeken worden gerate-limiteerd per IP), dus de enige credentials die je nodig hebt zijn die van je model. Zoals bij elk extern hulpmiddel worden de zoekopdrachten die het model schrijft naar die server gestuurd.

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

De server publiceert twee hulpmiddelen, `search_web_pages` en `fetch_page_content`. Wanneer actuele informatie nodig is, roept het model `search_web_pages` op, krijgt titels, URL's en tekstfragmenten terug, en schrijft het antwoord ervan, dezelfde lus als in het `get_current_time` voorbeeld hierboven.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> is een nieuwer agent-framework dat is ontworpen om ontwikkelaars in staat te stellen om veilig hoogwaardige, uitbreidbare AI-agenten te bouwen, implementeren en opschalen zonder dat ze de onderliggende compute- en opslagmiddelen hoeven te beheren. Het is bijzonder nuttig voor enterprise-toepassingen omdat het een volledig beheerde service met beveiliging op enterprise-niveau is.

In vergelijking met directe ontwikkeling met de LLM API biedt Microsoft Foundry Agent Service enkele voordelen, waaronder:

- Automatische hulpmiddel-aanroep – geen noodzaak om een hulpmiddel-aanroep te parseren, het hulpmiddel aan te roepen en de respons af te handelen; dit wordt nu server-side gedaan
- Veilig beheerde data – in plaats van zelf je conversatiestatus te beheren, kun je vertrouwen op threads om alle benodigde informatie op te slaan
- Kant-en-klare hulpmiddelen – Hulpmiddelen die je kunt gebruiken om je databronnen te benaderen, zoals Bing, Azure AI Search, en Azure Functions.

De hulpmiddelen die beschikbaar zijn in Microsoft Foundry Agent Service kunnen worden onderverdeeld in twee categorieën:

1. Kennis-hulpmiddelen:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Ondersteuning met Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">Bestandszoeker</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Actie-hulpmiddelen:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Functie-aanroep</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Code Interpreter</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">OpenAPI gedefinieerde hulpmiddelen</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

De Agent Service stelt ons in staat deze hulpmiddelen samen als een `toolset` te gebruiken. Het maakt ook gebruik van `threads` die de geschiedenis van berichten van een bepaald gesprek bijhouden.

Stel je voor dat je een verkoopagent bent bij een bedrijf genaamd Contoso. Je wilt een conversatie-agent ontwikkelen die vragen over je verkoopgegevens kan beantwoorden.

De volgende afbeelding illustreert hoe je Microsoft Foundry Agent Service zou kunnen gebruiken om je verkoopgegevens te analyseren:

![Agentic Service In Action](../../../translated_images/nl/agent-service-in-action.34fb465c9a84659e.webp)

Om een van deze hulpmiddelen met de service te gebruiken kunnen we een client maken en een hulpmiddel of set hulpmiddelen definiëren. Om dit praktisch te implementeren kunnen we de volgende Python-code gebruiken. De LLM kan dan naar het hulpmiddelenset kijken en beslissen of de zelfgemaakte functie, `fetch_sales_data_using_sqlite_query`, of de vooraf gebouwde Code Interpreter wordt gebruikt, afhankelijk van het verzoek van de gebruiker.

```python 
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from fetch_sales_data_functions import fetch_sales_data_using_sqlite_query # fetch_sales_data_using_sqlite_query function which can be found in a fetch_sales_data_functions.py file.
from azure.ai.projects.models import ToolSet, FunctionTool, CodeInterpreterTool

project_client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str=os.environ["PROJECT_CONNECTION_STRING"],
)

# Initialize toolset
toolset = ToolSet()

# Initialize function calling agent with the fetch_sales_data_using_sqlite_query function and adding it to the toolset
fetch_data_function = FunctionTool(fetch_sales_data_using_sqlite_query)
toolset.add(fetch_data_function)

# Initialize Code Interpreter tool and adding it to the toolset. 
code_interpreter = CodeInterpreterTool()
toolset.add(code_interpreter)

agent = project_client.agents.create_agent(
    model="gpt-5-mini", name="my-agent", instructions="You are helpful agent", 
    toolset=toolset
)
```

## Wat zijn de speciale aandachtspunten bij het gebruik van het Ontwerp Patroon voor Hulpmiddelgebruik om betrouwbare AI-agenten te bouwen?

Een veelvoorkomende zorg bij SQL die dynamisch wordt gegenereerd door LLM's is veiligheid, met name het risico van SQL injection of kwaadaardige handelingen, zoals het verwijderen of manipuleren van de database. Hoewel deze zorgen terecht zijn, kunnen ze effectief worden beperkt door het correct configureren van database-toegangsrechten. Voor de meeste databases betekent dit het configureren van de database als alleen-lezen. Voor databaseservices zoals PostgreSQL of Azure SQL moet de app een alleen-lezen (SELECT) rol krijgen toegewezen.

Het draaien van de app in een veilige omgeving verhoogt de bescherming verder. In enterprise-scenario's wordt data typisch geëxtraheerd en getransformeerd uit operationele systemen naar een alleen-lezen database of datawarehouse met een gebruiksvriendelijk schema. Deze aanpak zorgt ervoor dat de data veilig, geoptimaliseerd voor prestaties en toegankelijkheid is, en dat de app beperktere, alleen-lezen toegang heeft.

## Voorbeeldcodes

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Nog meer vragen over het Ontwerp Patroon voor Hulpmiddelgebruik?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere leerlingen te ontmoeten, deel te nemen aan inloopuren en je vragen over AI-agenten beantwoord te krijgen.

## Extra Hulpmiddelen

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Overzicht Microsoft Agent Framework</a>

## Sneltesten van deze Agent (optioneel)

Nadat je hebt geleerd om agenten te implementeren in [Les 16](../16-deploying-scalable-agents/README.md), kun je deze les haar `TravelToolAgent` (doet het nog steeds zijn tools aanroepen en antwoorden?) snel testen met [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) voor hoe je het kunt uitvoeren.

## Vorige les

[Begrijpen van Agentische Ontwerppatronen](../03-agentic-design-patterns/README.md)

## Volgende les

[Agentische RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->