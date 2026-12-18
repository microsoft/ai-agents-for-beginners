[![Slik utformer du gode AI-agenter](../../../translated_images/no/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

# Designmønsteret verktøybruk

Verktøy er interessante fordi de gir AI-agenter et bredere spekter av muligheter. I stedet for at agenten har et begrenset sett med handlinger den kan utføre, kan den utføre et bredt spekter av handlinger når du legger til et verktøy. I dette kapittelet ser vi nærmere på designmønsteret verktøybruk, som beskriver hvordan AI-agenter kan bruke bestemte verktøy for å nå målene sine.

## Innledning

I denne leksjonen skal vi prøve å besvare følgende spørsmål:

- Hva er designmønsteret verktøybruk?
- Hvilke bruksområder kan det brukes på?
- Hva er elementene/og byggeklossene som trengs for å implementere designmønsteret?
- Hvilke særlige hensyn må tas når designmønsteret verktøybruk brukes til å bygge pålitelige AI-agenter?

## Læringsmål

Når du har fullført denne leksjonen, skal du kunne:

- Definere designmønsteret verktøybruk og formålet med det.
- Identifisere bruksområder der designmønsteret verktøybruk kan brukes.
- Forstå de viktigste elementene som trengs for å implementere designmønsteret.
- Kjenne til hensyn som sikrer at AI-agenter som bruker dette designmønsteret, er pålitelige.

## Hva er designmønsteret verktøybruk?

Mønsteret **for verktøybruk** handler om å gi LLM-er muligheten til å samhandle med eksterne verktøy for å nå bestemte mål. Verktøy er kode som en agent kan kjøre for å utføre handlinger. Et verktøy kan være en enkel funksjon, for eksempel en kalkulator, eller et API-kall til en tredjepartstjeneste, for eksempel for å hente aksjekurser eller værmeldinger. I forbindelse med AI-agenter er verktøy utformet for å kjøres av agenter som svar på **modellgenererte funksjonskall**.

## Hvilke bruksområder kan det brukes på?

AI-agenter kan bruke verktøy til å utføre komplekse oppgaver, hente informasjon eller ta beslutninger. Designmønsteret verktøybruk brukes ofte i situasjoner som krever dynamisk samhandling med eksterne systemer, for eksempel databaser, nettjenester eller kodefortolkere. Denne muligheten er nyttig for en rekke ulike bruksområder, blant annet:

- **Dynamisk informasjonsinnhenting:** Agenter kan spørre eksterne API-er eller databaser for å hente oppdaterte data (f.eks. spørre en SQLite-database for dataanalyse eller hente aksjekurser eller værinformasjon).
- **Kodekjøring og fortolkning:** Agenter kan kjøre kode eller skript for å løse matematiske problemer, generere rapporter eller utføre simuleringer.
- **Arbeidsflytautomatisering:** Automatisering av gjentakende arbeidsflyter eller arbeidsflyter med flere trinn ved å integrere verktøy som oppgaveplanleggere, e-posttjenester eller datapipelines.
- **Kundestøtte:** Agenter kan samhandle med CRM-systemer, supportsystemer eller kunnskapsbaser for å løse brukernes spørsmål.
- **Innholdsgenerering og redigering:** Agenter kan bruke verktøy som grammatikkontroll, tekstsammendrag eller verktøy for evaluering av innholdssikkerhet til å hjelpe med innholdsproduksjon.

## Hva er elementene/og byggeklossene som trengs for å implementere designmønsteret verktøybruk?

Disse byggeklossene gjør det mulig for AI-agenten å utføre et bredt spekter av oppgaver. La oss se på de viktigste elementene som trengs for å implementere designmønsteret verktøybruk:

- **Funksjons-/og verktøyskjemaer**: Detaljerte definisjoner av tilgjengelige verktøy, inkludert funksjonsnavn, formål, obligatoriske parametere og forventede utdata. Disse skjemaene gjør det mulig for LLM-en å forstå hvilke verktøy som er tilgjengelige, og hvordan den kan lage gyldige forespørsler.

- **Logikk for funksjonskjøring**: Styrer hvordan og når verktøy kalles, basert på brukerens hensikt og samtalekonteksten. Dette kan omfatte planleggingsmoduler, rutingsmekanismer eller betingede flyter som avgjør dynamisk når verktøy skal brukes.

- **Meldingshåndteringssystem**: Komponenter som håndterer samtaleflyten mellom brukerinndata, LLM-svar, verktøykall og verktøyutdata.

- **Rammeverk for verktøyintegrering**: Infrastruktur som kobler agenten til ulike verktøy, enten det er enkle funksjoner eller komplekse eksterne tjenester.

- **Feilhåndtering og validering**: Mekanismer for å håndtere feil ved kjøring av verktøy, validere parametere og håndtere uventede svar.

- **Tilstandshåndtering**: Holder oversikt over samtalekonteksten, tidligere verktøyinteraksjoner og vedvarende data for å sikre konsistens gjennom samtaler med flere turer.

Deretter skal vi se nærmere på funksjons-/og verktøykall.
 
### Funksjons-/og verktøykall

Funksjonskall er den viktigste måten vi lar store språkmodeller (LLM-er) samhandle med verktøy på. Du vil ofte se «Function» og «Tool» brukt om hverandre, fordi «funksjoner» (blokker med gjenbrukbar kode) er «verktøyene» agentene bruker til å utføre oppgaver. For at koden til en funksjon skal kunne kjøres, må en LLM sammenligne brukerens forespørsel med beskrivelsen av funksjonen. For å gjøre dette sendes et skjema med beskrivelser av alle tilgjengelige funksjoner til LLM-en. LLM-en velger deretter den funksjonen som passer best til oppgaven, og returnerer navnet og argumentene. Den valgte funksjonen kjøres, og svaret fra den sendes tilbake til LLM-en, som bruker informasjonen til å besvare brukerens forespørsel.

For å implementere funksjonskall for agenter trenger utviklere:

1. En LLM-modell som støtter funksjonskall
2. Et skjema med funksjonsbeskrivelser
3. Koden for hver funksjon som beskrives

La oss bruke eksempelet med å hente gjeldende klokkeslett i en by for å illustrere dette:

1. **Initialiser en LLM som støtter funksjonskall:**

    Ikke alle modeller støtter funksjonskall, så det er viktig å sjekke at LLM-en du bruker, gjør det.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> støtter funksjonskall. Vi kan begynne med å initialisere OpenAI-klienten mot Azure OpenAI **Responses API** (det stabile `/openai/v1/` endepunktet – ingen `api_version` er nødvendig). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Opprett et funksjonsskjema**:

    Deretter definerer vi et JSON-skjema som inneholder funksjonsnavnet, en beskrivelse av hva funksjonen gjør, og navnene på og beskrivelsene av funksjonsparametrene.
    Deretter sender vi dette skjemaet til klienten vi opprettet tidligere, sammen med brukerens forespørsel om å finne klokkeslettet i San Francisco. Det er viktig å merke seg at et **verktøykall** er det som returneres, **ikke** det endelige svaret på spørsmålet. Som nevnt tidligere returnerer LLM-en navnet på funksjonen den valgte for oppgaven, samt argumentene som skal sendes til den.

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
  
1. **Funksjonskoden som trengs for å utføre oppgaven:**

    Når LLM-en har valgt hvilken funksjon som skal kjøres, må koden som utfører oppgaven, implementeres og kjøres.
    Vi kan implementere koden for å hente gjeldende klokkeslett i Python. Vi må også skrive kode for å hente ut navnet og argumentene fra response_message for å få det endelige resultatet.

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

Funksjonskall står sentralt i de fleste, om ikke alle, designmønstre for verktøybruk i agenter, men det kan noen ganger være utfordrende å implementere dem fra bunnen av.
Som vi lærte i [leksjon 2](../../../02-explore-agentic-frameworks) gir agentrammeverk oss ferdigbygde byggeklosser for å implementere verktøybruk.
 
## Eksempler på verktøybruk med agentrammeverk

Her er noen eksempler på hvordan du kan implementere designmønsteret verktøybruk ved hjelp av ulike agentrammeverk:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> er et åpen kildekode-rammeverk for å bygge AI-agenter. Det forenkler bruken av funksjonskall ved at du kan definere verktøy som Python-funksjoner med `@tool` dekoratoren. Rammeverket håndterer kommunikasjonen fram og tilbake mellom modellen og koden din. Det gir også tilgang til forhåndsbygde verktøy som File Search og Code Interpreter gjennom `FoundryChatClient`.

Følgende diagram viser hvordan funksjonskall fungerer med Microsoft Agent Framework:

![funksjonskall](../../../translated_images/no/functioncalling-diagram.a84006fc287f6014.webp)

I Microsoft Agent Framework defineres verktøy som funksjoner med dekoratorer. Vi kan gjøre om `get_current_time` funksjonen vi så på tidligere til et verktøy ved å bruke `@tool` dekoratoren. Rammeverket serialiserer automatisk funksjonen og parameterne, og oppretter skjemaet som skal sendes til LLM-en.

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

#### Verktøy fra en MCP-server

Verktøy trenger ikke å være funksjoner i din egen kode. En server som støtter Model Context Protocol (MCP, som omtales i [leksjon 11](../11-agentic-protocols/README.md)) publiserer verktøyene sine sammen med skjemaene deres, og rammeverket kan laste dem inn på samme måte som det serialiserer en funksjon med dekorator. `MCPStreamableHTTPTool` kobler seg til en slik server over HTTP, leser verktøyskjemaene og gjør dem tilgjengelige for modellen sammen med eventuelle lokale verktøy.

Eksempelet nedenfor bruker nettsøkeserveren som driftes av <a href="https://keenable.ai" target="_blank">Keenable</a>. Den er gratis å bruke uten konto eller API-nøkkel (forespørsler har en hastighetsbegrensning per IP-adresse), så den eneste påloggingsinformasjonen du trenger, er den for modellen din. Som med alle eksterne verktøy sendes spørsmålene modellen formulerer, til denne serveren.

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

Serveren publiserer to verktøy, `search_web_pages` og `fetch_page_content`. Når et spørsmål krever oppdatert informasjon, kaller modellen `search_web_pages`, får tilbake titler, URL-adresser og tekstutdrag, og formulerer svaret basert på dem. Dette er den samme løkken som i `get_current_time` eksempelet ovenfor.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) er en administrert tjeneste, ikke et eget agentrammeverk. Det har betydning hvor et verktøy kjøres: Foundry kjører driftede verktøy som Code Interpreter, mens programmet ditt må kjøre et egendefinert funksjonskall og returnere resultatet. En samtale kan lagre historikken på tvers av turer; det klassiske/run-API-et for tråder er ikke nødvendig.

Se for deg en salgsanalytiker hos Contoso. En lokal funksjon kan hente godkjente salgstall. Deretter kan et driftet verktøy analysere tallene uten å kjøre modellgenerert kode på analytikerens arbeidsstasjon.

![Agenttjenesten i praksis](../../../translated_images/no/agent-service-in-action.34fb465c9a84659e.webp)

Eksempelet nedenfor viser bare analysetrinnet, med syntetiske tall. Det kaller prosjektets Responses API direkte, uten å opprette en vedvarende agent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) krever en støttet modell og region og kan medføre en separat kostnad for beholderen. Det er **ikke** nødvendig for leksjonens notatblokk.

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

## Hvilke særlige hensyn må tas når designmønsteret verktøybruk brukes til å bygge pålitelige AI-agenter?

Et vanlig problem med SQL som LLM-er genererer dynamisk, er sikkerheten, særlig risikoen for SQL-injeksjon eller ondsinnede handlinger, for eksempel å slette eller manipulere databasen. Selv om disse bekymringene er berettigede, kan de håndteres effektivt ved å konfigurere tilgangstillatelsene til databasen riktig. For de fleste databaser innebærer dette at databasen konfigureres som skrivebeskyttet. For databasetjenester som PostgreSQL eller Azure SQL bør appen tildeles en skrivebeskyttet (SELECT) rolle.

Kjøring av appen i et sikkert miljø gir ytterligere beskyttelse. I virksomheter hentes data vanligvis ut fra operative systemer og transformeres til en skrivebeskyttet database eller et datavarehus med et brukervennlig skjema. Dette sikrer at dataene er trygge og optimalisert for ytelse og tilgjengelighet, og at appen har begrenset, skrivebeskyttet tilgang.

## Eksempelkode

Fullfør oppsettet av [Foundry-notatblokken](../00-course-setup/README.md#verify-your-setup). Python-notatblokken bruker lokale verktøyfunksjoner; den trenger verken en ekstern verktøyserver eller en modell-API-nøkkel.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Har du flere spørsmål om designmønstre for verktøybruk?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Flere ressurser

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop om Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop om Contoso Creative Writer med flere agenter</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversikt over Microsoft Agent Framework</a>

## Røyk-testing av denne agenten (Valgfritt)

Når du har lært å distribuere agenter i [leksjon 16](../16-deploying-scalable-agents/README.md), kan du røyk-teste agenten fra denne leksjonen: `TravelToolAgent` (kaller den fortsatt verktøyene sine og svarer?) med [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for å finne ut hvordan du kjører den.

## Forrige leksjon

[Forstå agentiske designmønstre](../03-agentic-design-patterns/README.md)

## Neste leksjon

[Agentisk RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->