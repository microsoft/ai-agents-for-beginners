[![Hoe ontwerp je goede AI-agents?](../../../translated_images/nl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Ontwerppatroon voor toolgebruik

Tools zijn interessant omdat ze AI-agents een breder scala aan mogelijkheden bieden. In plaats van dat de agent slechts een beperkte reeks acties kan uitvoeren, kan de agent door een tool toe te voegen nu een breed scala aan acties uitvoeren. In dit hoofdstuk bekijken we het ontwerppatroon voor toolgebruik, dat beschrijft hoe AI-agents specifieke tools kunnen gebruiken om hun doelen te bereiken.

## Inleiding

In deze les proberen we antwoord te geven op de volgende vragen:

- Wat is het ontwerppatroon voor toolgebruik?
- Voor welke toepassingen kan het worden gebruikt?
- Wat zijn de elementen/bouwstenen die nodig zijn om het ontwerppatroon te implementeren?
- Met welke speciale aandachtspunten moet je rekening houden bij het gebruik van het ontwerppatroon voor toolgebruik om betrouwbare AI-agents te bouwen?

## Leerdoelen

Na afloop van deze les kun je:

- Het ontwerppatroon voor toolgebruik en het doel ervan definiëren.
- Toepassingen identificeren waarvoor het ontwerppatroon voor toolgebruik geschikt is.
- De belangrijkste elementen begrijpen die nodig zijn om het ontwerppatroon te implementeren.
- Aandachtspunten herkennen om de betrouwbaarheid te waarborgen van AI-agents die dit ontwerppatroon gebruiken.

## Wat is het ontwerppatroon voor toolgebruik?

Het **ontwerppatroon voor toolgebruik** richt zich op het geven van de mogelijkheid aan LLM's om met externe tools te communiceren om specifieke doelen te bereiken. Tools zijn code die door een agent kan worden uitgevoerd om acties uit te voeren. Een tool kan een eenvoudige functie zijn, zoals een rekenmachine, of een API-aanroep naar een service van derden, zoals het opvragen van aandelenkoersen of weersvoorspellingen. In de context van AI-agents zijn tools ontworpen om door agents te worden uitgevoerd als reactie op **door het model gegenereerde functieaanroepen**.

## Voor welke toepassingen kan het worden gebruikt?

AI-agents kunnen tools gebruiken om complexe taken uit te voeren, informatie op te halen of beslissingen te nemen. Het ontwerppatroon voor toolgebruik wordt vaak gebruikt in situaties waarin dynamische interactie met externe systemen nodig is, zoals databases, webservices of code-interpreters. Deze mogelijkheid is nuttig voor uiteenlopende toepassingen, waaronder:

- **Dynamische informatie ophalen:** Agents kunnen externe API's of databases raadplegen om actuele gegevens op te halen (bijvoorbeeld een SQLite-database raadplegen voor data-analyse, aandelenkoersen ophalen of weersinformatie opvragen).
- **Code uitvoeren en interpreteren:** Agents kunnen code of scripts uitvoeren om wiskundige problemen op te lossen, rapporten te genereren of simulaties uit te voeren.
- **Workflows automatiseren:** Terugkerende workflows of workflows met meerdere stappen automatiseren door tools zoals taakplanners, e-mailservices of datapijplijnen te integreren.
- **Klantenondersteuning:** Agents kunnen communiceren met CRM-systemen, ticketsystemen of kennisbanken om vragen van gebruikers op te lossen.
- **Content genereren en bewerken:** Agents kunnen tools zoals grammaticacontrole, tekstsamenvatters of evaluatoren voor contentveiligheid gebruiken om te helpen bij het maken van content.

## Wat zijn de elementen/bouwstenen die nodig zijn om het ontwerppatroon voor toolgebruik te implementeren?

Met deze bouwstenen kan de AI-agent een breed scala aan taken uitvoeren. Laten we de belangrijkste elementen bekijken die nodig zijn om het ontwerppatroon voor toolgebruik te implementeren:

- **Functie-/toolschema's**: Gedetailleerde definities van beschikbare tools, waaronder de functienaam, het doel, de vereiste parameters en de verwachte uitvoer. Dankzij deze schema's begrijpt de LLM welke tools beschikbaar zijn en hoe geldige aanvragen moeten worden opgesteld.

- **Logica voor functie-uitvoering**: Bepaalt hoe en wanneer tools worden aangeroepen op basis van de intentie van de gebruiker en de context van het gesprek. Dit kan plannermodules, routeringsmechanismen of voorwaardelijke stromen omvatten die het gebruik van tools dynamisch bepalen.

- **Systeem voor berichtverwerking**: Onderdelen die de gespreksstroom beheren tussen gebruikersinvoer, LLM-antwoorden, toolaanroepen en tooluitvoer.

- **Framework voor toolintegratie**: Infrastructuur die de agent verbindt met verschillende tools, of het nu eenvoudige functies of complexe externe services zijn.

- **Foutafhandeling en validatie**: Mechanismen voor het afhandelen van fouten bij de uitvoering van tools, het valideren van parameters en het beheren van onverwachte antwoorden.

- **Statusbeheer**: Houdt de gesprekscontext, eerdere toolinteracties en persistente gegevens bij om consistentie tijdens gesprekken met meerdere beurten te waarborgen.

Laten we nu eens kijken naar functie-/toolaanroepen in meer detail.
 
### Functie-/toolaanroepen

Functieaanroepen zijn de belangrijkste manier om Large Language Models in staat te stellen (LLM's) met tools te communiceren. Je zult 'Function' en 'Tool' vaak door elkaar gebruikt zien worden, omdat 'functies' (blokken herbruikbare code) de 'tools' zijn die agents gebruiken om taken uit te voeren. Om de code van een functie te laten uitvoeren, moet een LLM het verzoek van de gebruiker vergelijken met de beschrijving van de functie. Hiervoor wordt een schema met de beschrijvingen van alle beschikbare functies naar de LLM gestuurd. De LLM selecteert vervolgens de meest geschikte functie voor de taak en retourneert de naam en argumenten ervan. De geselecteerde functie wordt aangeroepen; de uitvoer ervan wordt teruggestuurd naar de LLM, die de informatie gebruikt om op het verzoek van de gebruiker te reageren.

Om functieaanroepen voor agents te implementeren, hebben ontwikkelaars het volgende nodig:

1. Een LLM-model dat functieaanroepen ondersteunt
2. Een schema met functiebeschrijvingen
3. De code voor elke beschreven functie

Laten we het voorbeeld gebruiken van het opvragen van de huidige tijd in een stad:

1. **Een LLM initialiseren die functieaanroepen ondersteunt:**

    Niet alle modellen ondersteunen functieaanroepen. Controleer daarom of de LLM die je gebruikt dit wel doet.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ondersteunt functieaanroepen. We kunnen beginnen met het initialiseren van de OpenAI-client voor Azure OpenAI **Responses API** (het stabiele `/openai/v1/` eindpunt — geen `api_version` nodig). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Een functieschema maken**:

    Vervolgens definiëren we een JSON-schema met de functienaam, een beschrijving van wat de functie doet en de namen en beschrijvingen van de functieparameters.
    Daarna geven we dit schema door aan de eerder gemaakte client, samen met het verzoek van de gebruiker om de tijd in San Francisco op te vragen. Belangrijk om op te merken is dat een **toolaanroep** wordt geretourneerd, **en** niet het uiteindelijke antwoord op de vraag. Zoals eerder vermeld, retourneert de LLM de naam van de functie die deze voor de taak heeft geselecteerd, evenals de argumenten die eraan worden doorgegeven.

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
    We kunnen de code om de huidige tijd op te vragen in Python implementeren. We moeten ook code schrijven om de naam en argumenten uit het response_message te halen, zodat we het eindresultaat kunnen ophalen.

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

Functieaanroepen vormen de kern van de meeste, zo niet alle, ontwerpen voor het gebruik van agenttools. Toch kan het soms lastig zijn om dit helemaal zelf te implementeren.
Zoals we hebben geleerd in [les 2](../../../02-explore-agentic-frameworks) bieden agentframeworks kant-en-klare bouwstenen voor de implementatie van toolgebruik.
 
## Voorbeelden van toolgebruik met agentframeworks

Hier volgen enkele voorbeelden van hoe je het ontwerppatroon voor toolgebruik kunt implementeren met verschillende agentframeworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> is een open-source AI-framework voor het bouwen van AI-agents. Het vereenvoudigt het gebruik van functieaanroepen doordat je tools kunt definiëren als Python-functies met de `@tool` decorator. Het framework regelt de communicatie heen en weer tussen het model en je code. Het biedt ook toegang tot vooraf gebouwde tools zoals File Search en Code Interpreter via `FoundryChatClient`.

In het volgende diagram zie je hoe functieaanroepen werken met Microsoft Agent Framework:

![functieaanroepen](../../../translated_images/nl/functioncalling-diagram.a84006fc287f6014.webp)

In Microsoft Agent Framework worden tools gedefinieerd als functies met decorators. We kunnen de `get_current_time` functie die we eerder hebben gezien omzetten in een tool door de `@tool` decorator te gebruiken. Het framework serialiseert de functie en de parameters ervan automatisch en maakt zo het schema dat naar de LLM wordt gestuurd.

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

Tools hoeven niet te bestaan uit functies in je eigen code. Een server die het Model Context Protocol (MCP, behandeld in [les 11](../11-agentic-protocols/README.md)) ondersteunt, publiceert zijn tools samen met hun schema's. Het framework kan deze op dezelfde manier laden als waarop het een functie met een decorator serialiseert. `MCPStreamableHTTPTool` maakt via HTTP verbinding met zo'n server, leest de toolschema's en biedt deze samen met eventuele lokale tools aan het model aan.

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

De server publiceert twee tools, `search_web_pages` en `fetch_page_content`. Wanneer een vraag actuele informatie vereist, roept het model `search_web_pages`aan, ontvangt titels, URL's en tekstfragmenten en formuleert daarmee het antwoord. Dit is dezelfde cyclus als in het `get_current_time` bovenstaande voorbeeld.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) is een beheerde service, geen tweede agentframework. Het is belangrijk waar een tool wordt uitgevoerd: Foundry voert gehoste tools uit, zoals Code Interpreter, terwijl je toepassing een aangepaste functieaanroep moet uitvoeren en het resultaat moet retourneren. Een gesprek kan de geschiedenis van eerdere beurten opslaan; de klassieke/run-API is niet nodig.

Stel je een verkoopanalist bij Contoso voor. Een lokale functie kan geautoriseerde verkoopcijfers ophalen. Een gehoste tool kan deze cijfers vervolgens analyseren zonder door het model gegenereerde code op het werkstation van de analist uit te voeren.

![Agentic Service in actie](../../../translated_images/nl/agent-service-in-action.34fb465c9a84659e.webp)

In het volgende voorbeeld wordt de analysestap geïsoleerd met synthetische cijfers. Het roept rechtstreeks de Responses API van het project aan, zonder een persistente agent te maken. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vereist een ondersteund model en een ondersteunde regio en kan extra kosten voor containers met zich meebrengen. Het is **niet** vereist voor het lesnotebook.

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

## Met welke speciale aandachtspunten moet je rekening houden bij het gebruik van het ontwerppatroon voor toolgebruik om betrouwbare AI-agents te bouwen?

Een veelvoorkomende zorg bij SQL die dynamisch door LLM's wordt gegenereerd, is beveiliging, met name het risico op SQL-injectie of schadelijke acties, zoals het verwijderen of manipuleren van de database. Hoewel deze zorgen terecht zijn, kunnen ze effectief worden beperkt door de toegangsrechten voor de database correct in te stellen. Voor de meeste databases houdt dit in dat je de database alleen-lezen configureert. Voor databaseservices zoals PostgreSQL of Azure SQL moet de app een alleen-lezen (SELECT) -rol krijgen.

Het uitvoeren van de app in een beveiligde omgeving biedt extra bescherming. In bedrijfssituaties worden gegevens doorgaans uit operationele systemen gehaald en omgezet in een alleen-lezen database of datawarehouse met een gebruiksvriendelijk schema. Zo blijven de gegevens veilig en zijn ze geoptimaliseerd voor prestaties en toegankelijkheid, terwijl de app alleen-lezen toegang met beperkte rechten heeft.

## Voorbeeldcode

Voltooi de [installatie van het Foundry-notebook](../00-course-setup/README.md#verify-your-setup). Het Python-notebook gebruikt lokale toolfuncties; een externe toolserver of modelsleutel is niet nodig.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Heb je meer vragen over ontwerppatronen voor toolgebruik?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoord te krijgen op je vragen over AI-agents.

## Aanvullende bronnen

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Overzicht van Microsoft Agent Framework</a>

## Deze agent snel testen (Optioneel)

Nadat je hebt geleerd hoe je agents implementeert in [les 16](../16-deploying-scalable-agents/README.md), kun je deze lesagent snel testen: `TravelToolAgent` (roept deze nog steeds de tools aan en geeft deze antwoord?) met [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) hoe je de agent uitvoert.

## Vorige les

[Inzicht in agentische ontwerppatronen](../03-agentic-design-patterns/README.md)

## Volgende les

[Agentische RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->