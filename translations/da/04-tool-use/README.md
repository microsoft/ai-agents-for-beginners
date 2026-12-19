[![Sådan designer du gode AI-agenter](../../../translated_images/da/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Designmønsteret for brug af værktøjer

Værktøjer er interessante, fordi de giver AI-agenter et bredere udvalg af funktioner. I stedet for at agenten kun har et begrænset antal handlinger, den kan udføre, kan den udføre en lang række handlinger ved at tilføje et værktøj. I dette kapitel ser vi nærmere på designmønsteret for brug af værktøjer, som beskriver, hvordan AI-agenter kan bruge bestemte værktøjer til at nå deres mål.

## Introduktion

I denne lektion besvarer vi følgende spørgsmål:

- Hvad er designmønsteret for brug af værktøjer?
- Hvilke anvendelsesområder kan det bruges til?
- Hvilke elementer/byggesten er nødvendige for at implementere designmønsteret?
- Hvilke særlige overvejelser gælder, når designmønsteret for brug af værktøjer anvendes til at bygge pålidelige AI-agenter?

## Læringsmål

Når du har gennemført denne lektion, vil du kunne:

- Definere designmønsteret for brug af værktøjer og dets formål.
- Identificere anvendelsesområder, hvor designmønsteret for brug af værktøjer er relevant.
- Forstå de vigtigste elementer, der er nødvendige for at implementere designmønsteret.
- Genkende de overvejelser, der skal sikre pålideligheden af AI-agenter, som bruger dette designmønster.

## Hvad er designmønsteret for brug af værktøjer?

Mønsteret **for brug af værktøjer** fokuserer på at give LLM'er mulighed for at interagere med eksterne værktøjer for at nå bestemte mål. Værktøjer er kode, som en agent kan udføre for at foretage handlinger. Et værktøj kan være en simpel funktion, f.eks. en lommeregner, eller et API-kald til en tredjepartstjeneste, f.eks. opslag af aktiekurser eller en vejrudsigt. I forbindelse med AI-agenter er værktøjer designet til at blive udført af agenter som svar på **modelgenererede funktionskald**.

## Hvilke anvendelsesområder kan det bruges til?

AI-agenter kan bruge værktøjer til at løse komplekse opgaver, hente oplysninger eller træffe beslutninger. Designmønsteret for brug af værktøjer bruges ofte i situationer, der kræver dynamisk interaktion med eksterne systemer, f.eks. databaser, webtjenester eller kodefortolkere. Denne mulighed er nyttig til en række forskellige anvendelsesområder, herunder:

- **Dynamisk informationssøgning:** Agenter kan forespørge eksterne API'er eller databaser for at hente opdaterede data (f.eks. forespørgsler til en SQLite-database til dataanalyse samt hentning af aktiekurser eller vejroplysninger).
- **Kodekørsel og fortolkning:** Agenter kan udføre kode eller scripts for at løse matematiske problemer, generere rapporter eller udføre simuleringer.
- **Workflowautomatisering:** Automatisering af gentagne arbejdsgange eller arbejdsgange i flere trin ved at integrere værktøjer som opgaveplanlæggere, e-mailtjenester eller datapipelines.
- **Kundesupport:** Agenter kan interagere med CRM-systemer, supportsystemer eller vidensbaser for at besvare brugernes spørgsmål.
- **Indholdsgenerering og -redigering:** Agenter kan bruge værktøjer som grammatikkontrol, tekstopsummering eller evaluering af indholdssikkerhed til at understøtte opgaver med indholdsoprettelse.

## Hvilke elementer/byggesten er nødvendige for at implementere designmønsteret for brug af værktøjer?

Disse byggesten gør det muligt for AI-agenten at udføre en lang række opgaver. Lad os se på de vigtigste elementer, der er nødvendige for at implementere designmønsteret for brug af værktøjer:

- **Funktions-/værktøjsskemaer**: Detaljerede definitioner af tilgængelige værktøjer, herunder funktionsnavn, formål, obligatoriske parametre og forventede output. Disse skemaer gør det muligt for LLM'en at forstå, hvilke værktøjer der er tilgængelige, og hvordan den opretter gyldige forespørgsler.

- **Logik for funktionsudførelse**: Styrer, hvordan og hvornår værktøjer aktiveres ud fra brugerens hensigt og samtalens kontekst. Dette kan omfatte planlægningsmoduler, routingsmekanismer eller betingede forløb, der bestemmer brugen af værktøjer dynamisk.

- **System til meddelelseshåndtering**: Komponenter, der styrer samtaleforløbet mellem brugerinput, LLM-svar, værktøjskald og værktøjsoutput.

- **Framework til værktøjsintegration**: Infrastruktur, der forbinder agenten med forskellige værktøjer, uanset om der er tale om simple funktioner eller komplekse eksterne tjenester.

- **Fejlhåndtering og validering**: Mekanismer til at håndtere fejl i værktøjsudførelse, validere parametre og håndtere uventede svar.

- **Tilstandshåndtering**: Holder styr på samtalekontekst, tidligere interaktioner med værktøjer og vedvarende data for at sikre konsistens på tværs af samtalens flere omgange.

Lad os nu se nærmere på/funktionskald med værktøjer.
 
### Funktions-/værktøjskald

Funktionskald er den primære måde, hvorpå vi giver store sprogmodeller (LLM'er) mulighed for at interagere med værktøjer. Du vil ofte se ordene 'funktion' og 'værktøj' brugt i flæng, fordi 'funktioner' (blokke af genanvendelig kode) er de 'værktøjer', agenter bruger til at udføre opgaver. For at en funktions kode kan blive kaldt, skal en LLM sammenholde brugerens anmodning med funktionsbeskrivelsen. For at gøre dette sendes et skema med beskrivelser af alle de tilgængelige funktioner til LLM'en. LLM'en vælger derefter den funktion, der passer bedst til opgaven, og returnerer dens navn og argumenter. Den valgte funktion kaldes, dens svar sendes tilbage til LLM'en, som bruger oplysningerne til at besvare brugerens anmodning.

Hvis udviklere vil implementere funktionskald for agenter, skal de bruge:

1. En LLM-model, der understøtter funktionskald
2. Et skema med funktionsbeskrivelser
3. Koden til hver beskrevet funktion

Lad os bruge eksemplet med at hente det aktuelle klokkeslæt i en by som illustration:

1. **Initialiser en LLM, der understøtter funktionskald:**

    Ikke alle modeller understøtter funktionskald, så det er vigtigt at kontrollere, at den LLM, du bruger, gør det.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> understøtter funktionskald. Vi kan begynde med at initialisere OpenAI-klienten mod Azure OpenAI **Responses API** (det stabile `/openai/v1/` endpoint — ingen `api_version` påkrævet). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Opret et funktionsskema**:

    Dernæst definerer vi et JSON-skema, der indeholder funktionsnavnet, en beskrivelse af, hvad funktionen gør, samt navnene på og beskrivelserne af funktionsparametrene.
    Derefter sender vi dette skema til den tidligere oprettede klient sammen med brugerens anmodning om at finde klokkeslættet i San Francisco. Det er vigtigt at bemærke, at det, der returneres, er et **værktøjskald** og **ikke** det endelige svar på spørgsmålet. Som nævnt tidligere returnerer LLM'en navnet på den funktion, den har valgt til opgaven, samt de argumenter, der skal sendes til den.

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
  
1. **Den funktionskode, der skal til for at udføre opgaven:**

    Nu hvor LLM'en har valgt, hvilken funktion der skal køres, skal koden, der udfører opgaven, implementeres og afvikles.
    Vi kan implementere koden til at hente det aktuelle klokkeslæt i Python. Vi skal også skrive kode til at udtrække navnet og argumenterne fra response_message for at få det endelige resultat.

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

Funktionskald er kernen i de fleste, hvis ikke alle, designmønstre for agenters brug af værktøjer, men det kan nogle gange være en udfordring at implementere dem fra bunden.
Som vi lærte i [lektion 2](../../../02-explore-agentic-frameworks) giver agentbaserede frameworks os forudbyggede byggesten til at implementere brug af værktøjer.
 
## Eksempler på brug af værktøjer med agentbaserede frameworks

Her er nogle eksempler på, hvordan du kan implementere designmønsteret for brug af værktøjer med forskellige agentbaserede frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> er et open source-AI-framework til udvikling af AI-agenter. Det forenkler brugen af funktionskald ved at lade dig definere værktøjer som Python-funktioner med `@tool` dekoratoren. Frameworket håndterer den frem-og-tilbage-kommunikation, der foregår mellem modellen og din kode. Det giver også adgang til forudbyggede værktøjer som File Search og Code Interpreter via `FoundryChatClient`.

Følgende diagram illustrerer forløbet for funktionskald med Microsoft Agent Framework:

![funktionskald](../../../translated_images/da/functioncalling-diagram.a84006fc287f6014.webp)

I Microsoft Agent Framework defineres værktøjer som funktioner med dekoratorer. Vi kan konvertere den `get_current_time` funktion, vi så tidligere, til et værktøj ved hjælp af `@tool` dekoratoren. Frameworket serialiserer automatisk funktionen og dens parametre og opretter dermed det skema, der skal sendes til LLM'en.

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

Værktøjer behøver ikke at være funktioner i din egen kode. En server, der understøtter Model Context Protocol (MCP, som blev gennemgået i [lektion 11](../11-agentic-protocols/README.md)) udstiller sine værktøjer sammen med deres skemaer, og frameworket kan indlæse dem på samme måde, som det serialiserer en funktion med en dekorator. `MCPStreamableHTTPTool` opretter forbindelse til sådan en server via HTTP, læser værktøjsskemaerne og stiller dem til rådighed for modellen sammen med eventuelle lokale værktøjer.

Eksemplet nedenfor bruger den websøgeserver, der hostes af <a href="https://keenable.ai" target="_blank">Keenable</a>. Den er gratis at bruge uden en konto eller API-nøgle (forespørgsler har en hastighedsbegrænsning pr. IP-adresse), så de eneste legitimationsoplysninger, du skal bruge, er dem til din model. Som med ethvert eksternt værktøj sendes de forespørgsler, som modellen skriver, til serveren.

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

Serveren udstiller to værktøjer, `search_web_pages` og `fetch_page_content`. Når et spørgsmål kræver aktuelle oplysninger, kalder modellen `search_web_pages`, modtager titler, URL'er og tekstuddrag og formulerer sit svar ud fra dem. Det er samme forløb som i `get_current_time` eksemplet ovenfor.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) er en administreret tjeneste, ikke et andet agentframework. Det har betydning, hvor et værktøj kører: Foundry udfører hostede værktøjer som Code Interpreter, mens din applikation selv skal udføre et brugerdefineret funktionskald og returnere resultatet. En samtale kan gemme historikken på tværs af flere omgange; den klassiske/run-API for tråde er ikke nødvendig.

Forestil dig en salgsanalytiker hos Contoso. En lokal funktion kan hente godkendte salgstal. Et hostet værktøj kan derefter analysere tallene uden at køre modelgenereret kode på analytikerens arbejdsstation.

![Agenttjenesten i praksis](../../../translated_images/da/agent-service-in-action.34fb465c9a84659e.webp)

Følgende eksempel isolerer analysetrinnet ved hjælp af syntetiske tal. Det kalder projektets Responses API direkte uden at oprette en vedvarende agent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) kræver en understøttet model og region og kan medføre særskilte omkostninger til containere. Det er **ikke** nødvendigt til notesbogen for denne lektion.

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

## Hvilke særlige overvejelser gælder, når designmønsteret for brug af værktøjer anvendes til at bygge pålidelige AI-agenter?

En almindelig bekymring ved SQL, der genereres dynamisk af LLM'er, er sikkerheden, især risikoen for SQL-injektion eller ondsindede handlinger, såsom at slette eller manipulere databasen. Selvom disse bekymringer er berettigede, kan de effektivt afhjælpes ved at konfigurere adgangstilladelserne til databasen korrekt. For de fleste databaser indebærer det, at databasen konfigureres som skrivebeskyttet. For databasetjenester som PostgreSQL eller Azure SQL bør appen tildeles en skrivebeskyttet (SELECT) rolle.

Hvis appen køres i et sikkert miljø, øges beskyttelsen yderligere. I virksomhedsscenarier udtrækkes og transformeres data typisk fra driftssystemer til en skrivebeskyttet database eller et datalager med et brugervenligt skema. Denne tilgang sikrer, at dataene er beskyttede og optimeret med hensyn til ydeevne og tilgængelighed, og at appen kun har begrænset, skrivebeskyttet adgang.

## Eksempelkode

Gennemfør opsætningen af [Foundry-notesbogen](../00-course-setup/README.md#verify-your-setup). Python-notesbogen bruger lokale værktøjsfunktioner; den kræver ikke en ekstern værktøjsserver eller en model-API-nøgle.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Har du flere spørgsmål om designmønstre for brug af værktøjer?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop om Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop om Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversigt over Microsoft Agent Framework</a>

## Røgtest af denne agent (Valgfrit)

Når du har lært at udrulle agenter i [lektion 16](../16-deploying-scalable-agents/README.md), kan du røgteste denne lektions `TravelToolAgent` (fungerer værktøjskaldene og svarene stadig?) med [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for at få oplysninger om, hvordan du kører den.

## Forrige lektion

[Forståelse af agentbaserede designmønstre](../03-agentic-design-patterns/README.md)

## Næste lektion

[Agentbaseret RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->