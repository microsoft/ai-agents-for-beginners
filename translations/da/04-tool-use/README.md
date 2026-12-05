[![Hvordan man designer gode AI-agenter](../../../translated_images/da/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik på billedet ovenfor for at se video af denne lektion)_

# Designmønster for brug af værktøjer

Værktøjer er interessante, fordi de giver AI-agenter mulighed for at have en bredere rækkevidde af kapaciteter. I stedet for at agenten kun har et begrænset sæt handlinger, den kan udføre, kan agenten ved at tilføje et værktøj nu udføre en bred vifte af handlinger. I dette kapitel vil vi se på designmønstret for brug af værktøjer, som beskriver, hvordan AI-agenter kan bruge specifikke værktøjer for at nå deres mål.

## Introduktion

I denne lektion ønsker vi at besvare følgende spørgsmål:

- Hvad er designmønstret for brug af værktøjer?
- Hvilke anvendelsestilfælde kan det bruges til?
- Hvilke elementer/byggesten er nødvendige for at implementere designmønstret?
- Hvilke særlige overvejelser er vigtige ved brug af designmønstret for brug af værktøjer til at bygge troværdige AI-agenter?

## Læringsmål

Efter at have gennemført denne lektion vil du kunne:

- Definere designmønstret for brug af værktøjer og dets formål.
- Identificere anvendelsestilfælde, hvor designmønstret for brug af værktøjer kan anvendes.
- Forstå hovedkomponenterne der er nødvendige for at implementere designmønstret.
- Genkende overvejelser, som sikrer troværdighed i AI-agenter, der bruger dette designmønster.

## Hvad er designmønstret for brug af værktøjer?

**Designmønstret for brug af værktøjer** fokuserer på at give LLM’er evnen til at interagere med eksterne værktøjer for at opnå specifikke mål. Værktøjer er kode, der kan udføres af en agent for at udføre handlinger. Et værktøj kan være en simpel funktion såsom en lommeregner eller et API-opkald til en tredjepartstjeneste som aktiekurser eller vejrudsigter. I forbindelse med AI-agenter er værktøjer designet til at blive udført af agenter som svar på **model-genererede funktionskald**.

## Hvilke anvendelsestilfælde kan det bruges til?

AI-agenter kan bruge værktøjer til at fuldføre komplekse opgaver, hente information eller træffe beslutninger. Designmønstret for brug af værktøjer bliver ofte brugt i scenarier, der kræver dynamisk interaktion med eksterne systemer, såsom databaser, webtjenester eller kodefortolkere. Denne evne er nyttig til en række forskellige anvendelsestilfælde, heriblandt:

- **Dynamisk informationsindhentning:** Agenter kan forespørge eksterne APIs eller databaser for at hente opdaterede data (fx forespørgsel til en SQLite-database til dataanalyse, hente aktiekurser eller vejrinformation).
- **Kodeudførelse og fortolkning:** Agenter kan udføre kode eller scripts for at løse matematiske problemer, generere rapporter eller udføre simuleringer.
- **Automatisering af arbejdsgange:** Automatisere gentagne eller multitrin arbejdsgange ved at integrere værktøjer som opgaveplanlæggere, e-mailtjenester eller datapipelines.
- **Kundesupport:** Agenter kan interagere med CRM-systemer, ticketingplatforme eller vidensbaser for at løse brugerforespørgsler.
- **Indholdsgenerering og redigering:** Agenter kan bruge værktøjer som grammatikkontrollører, tekstopsummeringsværktøjer eller sikkerhedsvurderinger for indhold til at assistere med opgaver inden for indholdsskabelse.

## Hvilke elementer/byggesten er nødvendige for at implementere designmønstret for brug af værktøjer?

Disse byggesten tillader AI-agenten at udføre en bred vifte af opgaver. Lad os se på de vigtigste elementer, der er nødvendige for at implementere designmønstret for brug af værktøjer:

- **Funktions-/værktøjsskemaer**: Detaljerede definitioner af tilgængelige værktøjer, inkl. funktionsnavn, formål, nødvendige parametre og forventede output. Disse skemaer gør det muligt for LLM at forstå, hvilke værktøjer der er tilgængelige, og hvordan man konstruerer gyldige anmodninger.

- **Funktionsudførelseslogik**: Styrer, hvordan og hvornår værktøjer kaldes baseret på brugerens intention og samtalekontekst. Dette kan inkludere planlægningsmoduler, rutemekanismer eller betingede flows, der dynamisk bestemmer brugen af værktøjer.

- **Beskedhåndteringssystem**: Komponenter der styrer samtaleforløbet mellem brugerinput, LLM-respons, værktøjskald og værktøjsoutput.

- **Værktøjsintegrationsrammeværk**: Infrastruktur, der forbinder agenten til forskellige værktøjer, hvad enten de er simple funktioner eller komplekse eksterne tjenester.

- **Fejlhåndtering og validering**: Mekanismer til at håndtere fejl i værktøjsudførelse, validere parametre og styre uventede svar.

- **Tilstandsstyring**: Holder styr på samtalekontekst, tidligere værktøjsinteraktioner og persistent data for at sikre konsistens på tværs af flere samtalerunder.

Nu ser vi nærmere på funktions-/værktøjskald.
 
### Funktions-/værktøjskald

Funktionskald er den primære måde, hvorpå vi gør det muligt for store sprogmodeller (LLMs) at interagere med værktøjer. Du vil ofte se 'funktion' og 'værktøj' brugt om hinanden, fordi 'funktioner' (genanvendelige kodeblokke) er de 'værktøjer', som agenter bruger til at udføre opgaver. For at en funktionskode skal kunne aktiveres, skal en LLM sammenligne brugerens forespørgsel med funktionsbeskrivelsen. Til dette sendes et skema, der indeholder beskrivelser af alle tilgængelige funktioner, til LLM. LLM vælger herefter den mest passende funktion til opgaven og returnerer dens navn og argumenter. Den valgte funktion udføres, og dens svar sendes tilbage til LLM, som bruger oplysningerne til at besvare brugerens forespørgsel.

For udviklere, der vil implementere funktionskald for agenter, skal du bruge:

1. En LLM-model, der understøtter funktionskald
2. Et skema, der indeholder funktionsbeskrivelser
3. Kode til hver funktion beskrevet

Lad os bruge eksemplet med at få den aktuelle tid i en by for at illustrere:

1. **Initialiser en LLM, der understøtter funktionskald:**

    Ikke alle modeller understøtter funktionskald, så det er vigtigt at tjekke, at den LLM, du bruger, gør det. <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> understøtter funktionskald. Vi kan starte med at initiere OpenAI-klienten mod Azure OpenAI **Responses API** (den stabile `/openai/v1/` endpoint — ingen `api_version` nødvendig). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Opret et funktionsskema**:

    Dernæst definerer vi et JSON-skema, der indeholder funktionsnavn, beskrivelse af hvad funktionen gør, samt navne og beskrivelser af funktionsparametrene.
    Vi vil derefter tage dette skema og sende det til den klient, der blev oprettet tidligere, sammen med brugerens anmodning om at finde tiden i San Francisco. Det, der er vigtigt at bemærke, er, at et **værktøjskald** er det, der returneres, **ikke** det endelige svar på spørgsmålet. Som nævnt tidligere returnerer LLM navnet på den funktion, den har valgt til opgaven, og de argumenter, der skal videregives til den.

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
  
1. **Funktionskoden, der kræves for at udføre opgaven:**

    Nu hvor LLM har valgt, hvilken funktion der skal køres, skal koden, der udfører opgaven, implementeres og køres.
    Vi kan implementere koden til at få den aktuelle tid i Python. Vi skal også skrive koden til at udtrække navn og argumenter fra svarbeskeden for at få det endelige resultat.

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

Funktionskald er kernen i det meste, hvis ikke al, agentbaseret brug af værktøjer, men det kan nogle gange være udfordrende at implementere det fra bunden.
Som vi lærte i [Lektion 2](../../../02-explore-agentic-frameworks), giver agentiske frameworks os forbyggede byggesten til at implementere brug af værktøjer.
 
## Eksempler på brug af værktøjer med agentiske frameworks

Her er nogle eksempler på, hvordan du kan implementere designmønstret for brug af værktøjer ved hjælp af forskellige agentiske frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> er et open source AI-framework til at bygge AI-agenter. Det forenkler processen med funktionskald ved at lade dig definere værktøjer som Python-funktioner med `@tool` dekoratøren. Frameworket håndterer kommunikationsforløbet frem og tilbage mellem modellen og din kode. Det giver også adgang til forbyggede værktøjer som Fil-søgning og Kodefortolker via `FoundryChatClient`.

Følgende diagram illustrerer processen for funktionskald med Microsoft Agent Framework:

![funktionskald](../../../translated_images/da/functioncalling-diagram.a84006fc287f6014.webp)

I Microsoft Agent Framework defineres værktøjer som dekorerede funktioner. Vi kan konvertere `get_current_time` funktionen, vi så tidligere, til et værktøj ved at bruge `@tool` dekoratøren. Frameworket serialiserer automatisk funktionen og dens parametre, og opretter skemaet, som sendes til LLM.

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

#### Værktøjer fra en MCP-server

Værktøjer behøver ikke være funktioner i din egen kode. En server, der taler Model Context Protocol (MCP, dækket i [Lektion 11](../11-agentic-protocols/README.md)) udgiver sine værktøjer sammen med deres skemaer, og frameworket kan indlæse dem på samme måde, som det serialiserer en dekoreret funktion. `MCPStreamableHTTPTool` forbinder til en sådan server via HTTP, læser værktøjsskemaerne og tilbyder dem til modellen sammen med eventuelle lokale værktøjer.

Eksemplet nedenfor bruger websøgningsserveren hostet af <a href="https://keenable.ai" target="_blank">Keenable</a>. Den er gratis at bruge uden konto eller API-nøgle (forespørgsler er ratebegrænset pr. IP), så de eneste legitimationsoplysninger, du behøver, er dem til din model. Som med ethvert eksternt værktøj sendes de forespørgsler, modellen skriver, til den server.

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

Serveren udgiver to værktøjer, `search_web_pages` og `fetch_page_content`. Når et spørgsmål kræver aktuel information, kalder modellen `search_web_pages`, modtager titler, URL’er og tekstuddrag tilbage, og skriver sit svar ud fra dem, den samme løkke som i `get_current_time` eksemplet ovenfor.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> er et nyere agentisk framework designet til at gøre det muligt for udviklere sikkert at bygge, implementere og skalere AI-agenter med høj kvalitet og udvidelsesmuligheder uden at skulle administrere de underliggende compute- og lagringsressourcer. Det er særligt nyttigt til virksomhedsapplikationer, da det er en fuldt administreret tjeneste med enterprise-grade sikkerhed.

Sammenlignet med udvikling direkte via LLM API, tilbyder Microsoft Foundry Agent Service nogle fordele, herunder:

- Automatisk værktøjskald – du behøver ikke parse et værktøjskald, kalde værktøjet og håndtere svaret; alt dette sker nu server-side
- Sikkert administrerede data – i stedet for selv at styre samtalestatus, kan du stole på tråde til at gemme alle de oplysninger, du har brug for
- Værktøjer klar til brug – værktøjer som du kan bruge til at interagere med dine datakilder, såsom Bing, Azure AI Search og Azure Functions.

Værktøjerne, der er tilgængelige i Microsoft Foundry Agent Service, kan opdeles i to kategorier:

1. Viden-værktøjer:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Grounding med Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">Fil-søgning</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Handling-værktøjer:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Funktionskald</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Kodefortolker</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">OpenAPI-definerede værktøjer</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

Agent Service gør det muligt at bruge disse værktøjer sammen som en `toolset`. Den bruger også `threads`, som holder styr på historikken af beskeder i en bestemt samtale.

Forestil dig, at du er salgsagent hos et firma kaldet Contoso. Du ønsker at udvikle en samtaleagent, som kan besvare spørgsmål om dine salgsdata.

Følgende billede illustrerer, hvordan du kunne bruge Microsoft Foundry Agent Service til at analysere dine salgsdata:

![Agentic Service i aktion](../../../translated_images/da/agent-service-in-action.34fb465c9a84659e.webp)

For at bruge nogle af disse værktøjer med servicen kan vi oprette en klient og definere et værktøj eller værktøjssæt. For at implementere dette praktisk kan vi bruge følgende Python-kode. LLM vil kunne kigge på værktøjssættet og beslutte, om den vil bruge den brugerdefinerede funktion, `fetch_sales_data_using_sqlite_query`, eller den forbyggede kodefortolker, afhængigt af brugerens forespørgsel.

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

## Hvilke særlige overvejelser er vigtige ved brug af designmønstret for brug af værktøjer til at bygge troværdige AI-agenter?

En almindelig bekymring med dynamisk genereret SQL af LLM’er er sikkerhed, især risikoen for SQL-injektion eller ondsindede handlinger såsom sletning eller manipulation af databasen. Selvom disse bekymringer er legitime, kan de effektivt afhjælpes ved korrekt konfiguration af databaseadgangstilladelser. For de fleste databaser indebærer dette at konfigurere databasen som skrivebeskyttet. For databaseservices som PostgreSQL eller Azure SQL bør appen tildeles en skrivebeskyttet (SELECT) rolle.

Kørsel af appen i et sikkert miljø øger yderligere beskyttelsen. I virksomhedsscenarier bliver data typisk ekstraheret og transformeret fra driftssystemer til en skrivebeskyttet database eller datalager med et brugervenligt skema. Denne tilgang sikrer, at data er sikre, optimeret til ydeevne og tilgængelighed, samt at appen har begrænset, skrivebeskyttet adgang.

## Eksempelkoder

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Har du flere spørgsmål om designmønstrene for brug af værktøjer?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre lærende, deltage i kontortid og få svar på dine AI-agent-spørgsmål.

## Yderligere ressourcer

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework Oversigt</a>

## Røgtjek af denne agent (valgfrit)

Efter du har lært at implementere agenter i [Lesson 16](../16-deploying-scalable-agents/README.md), kan du røgtjekke denne lektions `TravelToolAgent` (fungerer den stadig med sine værktøjer og svarer?) med [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for hvordan man kører den.

## Forrige lektion

[Forstå Agentiske Designmønstre](../03-agentic-design-patterns/README.md)

## Næste lektion

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->