# Utforsk Microsoft Agent Framework

![Agentrammeverk](../../../translated_images/no/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduksjon

Denne leksjonen dekker:

- Forstå Microsoft Agent Framework: viktige funksjoner og verdi  
- Utforske nøkkelbegrepene i Microsoft Agent Framework
- Avanserte MAF-mønstre: arbeidsflyter, mellomvare og minne

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Bygge produksjonsklare AI-agenter med Microsoft Agent Framework
- Bruke kjernefunksjonene i Microsoft Agent Framework i dine agentbaserte bruksområder
- Bruke avanserte mønstre, inkludert arbeidsflyter, mellomvare og observerbarhet

## Kodeeksempler 

Kodeeksempler for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finnes i dette repositoriet i filene `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Forstå Microsoft Agent Framework

![Introduksjon til rammeverket](../../../translated_images/no/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts enhetlige rammeverk for å bygge AI-agenter. Det gir fleksibiliteten som trengs for å håndtere det store mangfoldet av agentbaserte bruksområder i både produksjons- og forskningsmiljøer, inkludert:

- **Sekvensiell agentorkestrering** i situasjoner der det er behov for trinnvise arbeidsflyter.
- **Samtidig orkestrering** i situasjoner der agenter må fullføre oppgaver samtidig.
- **Gruppechatorkestrering** i situasjoner der agenter kan samarbeide om én oppgave.
- **Overleveringsorkestrering** i situasjoner der agenter overleverer oppgaven til hverandre etter hvert som deloppgavene fullføres.
- **Magnetisk orkestrering** i situasjoner der en lederagent oppretter og endrer en oppgaveliste og koordinerer underagenter for å fullføre oppgaven.

For å levere AI-agenter i produksjon har MAF også funksjoner for:

- **Observerbarhet** gjennom bruk av OpenTelemetry, der hver handling fra AI-agenten spores, inkludert verktøykall, orkestreringstrinn og resonneringsforløp, samt ytelsesovervåking via Microsoft Foundry-dashbord.
- **Sikkerhet** ved å være vert for agenter direkte på Microsoft Foundry, som inkluderer sikkerhetskontroller som rollebasert tilgang, håndtering av private data og innebygd innholdssikkerhet.
- **Robusthet** ved at agenttråder og arbeidsflyter kan settes på pause, gjenopptas og gjenopprettes etter feil, noe som muliggjør prosesser som kjører over lengre tid.
- **Kontroll** ved at arbeidsflyter med menneskelig medvirkning støttes, der oppgaver merkes med at de krever godkjenning fra en person.

Microsoft Agent Framework er også utviklet for å kunne samhandle med andre systemer ved å:

- **Være skyuavhengig** - Agenter kan kjøre i containere, lokalt og på tvers av flere ulike skyer.
- **Være leverandøruavhengig** - Agenter kan opprettes med SDK-en du foretrekker, inkludert Azure OpenAI og OpenAI
- **Integrere åpne standarder** - Agenter kan bruke protokoller som Agent-to-Agent(A2A) og Model Context Protocol (MCP) for å oppdage og bruke andre agenter og verktøy.
- **Programtillegg og koblinger** - Tilkoblinger kan opprettes til data- og minnetjenester som Microsoft Fabric, SharePoint, Pinecone og Qdrant.

La oss se på hvordan disse funksjonene brukes i noen av kjernebegrepene i Microsoft Agent Framework.

Kjør Microsoft Agent Framework-koden lokalt, distribuer den til Microsoft Foundry som en agent med vertstjeneste, eller koble den til en Foundry-forespørselsagent. Når du bruker en forespørselsagent, kjører Foundry orkestreringen for agenten. Når du distribuerer en agent med vertstjeneste, styrer koden din orkestreringen, mens Foundry håndterer vertstjenesten. Se [Microsofts agenttyper på et øyeblikk i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) for å skille valget av rammeverk fra valgene av kjøretid og vertstjeneste.

## Nøkkelbegreper i Microsoft Agent Framework

### Agenter

![Agentrammeverk](../../../translated_images/no/agent-components.410a06daf87b4fef.webp)

**Opprette agenter**

Agenter opprettes ved å definere inferenstjenesten (LLM-leverandøren), et
sett med instruksjoner som AI-agenten skal følge, og en tilordnet `name`.
Installer kursavhengighetene og konfigurer Microsoft Foundry-prosjektet ditt
ved hjelp av [veiledningen for kursoppsett](../00-course-setup/README.md) før du kjører
disse eksemplene.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Se [Azure OpenAI-eksempelet i leksjon 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) for et frittstående Azure OpenAI-endepunkt.

Agent Framework inneholder også to OpenAI-klienter. Forskjellen mellom dem er hvilket
API de kaller:

• **`OpenAIChatClient`**: Bruker Responses API, det nyere API-et som dette kurset bruker for agenter og verktøy.

• **`OpenAIChatCompletionClient`**: Bruker Chat Completions API, det eldre API-et for å «sende meldinger og få en melding tilbake», som mange eksisterende apper fortsatt bruker.

I dette kurset kobler begge klientene seg til en modelldistribusjon i Microsoft Foundry. Du sender
dem `azure_endpoint` og `credential` ved hjelp av verdiene `AZURE_OPENAI_ENDPOINT` og
`AZURE_OPENAI_DEPLOYMENT` fra [veiledningen for kursoppsett](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Hvis du er usikker på hvilken du skal velge, velger du `OpenAIChatClient`. Verdien `model` er
navnet på Foundry-distribusjonen din, så den følger
[Foundrys tidsplan for avvikling av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
i stedet for OpenAIs.

For et OpenAI-kompatibelt Chat Completions-endepunkt angir du basis-URL-en og modellen.
Dette [MiniMax](https://platform.minimaxi.com/)-eksempelet krever også `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Se [A2A-eksempelet i leksjon 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) for eksterne agenter som bruker A2A-protokollen.

**Kjøre agenter**

Bruk `agent.run()` for å få et fullstendig svar. Hvis du vil motta oppdateringer etter hvert som de kommer,
itererer du over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Hver agentkjøring kan også ha alternativer for å tilpasse parametere som `max_tokens` agenten bruker, `tools` agenten kan kalle, og til og med selve `model` som brukes for agenten.

Dette er nyttig i tilfeller der bestemte modeller eller verktøy er nødvendige for å fullføre brukerens oppgave.

**Verktøy**

Verktøy kan defineres både når agenten defineres:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

og når agenten kjøres:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsesjoner**

Bruk `agent.create_session()` og send den samme sesjonen til hver kjøring for å bevare
samtaletilstanden mellom turene. En kjøring uten en sesjon deler ikke kontekst
med en senere kjøring.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan deretter serialisere sesjonen for å lagre den til senere bruk:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentmellomvare**

Agenter samhandler med verktøy og LLM-er for å fullføre brukeroppgaver. I enkelte situasjoner ønsker vi å utføre eller spore handlinger mellom disse samhandlingene. Agentmellomvare gjør dette mulig gjennom:

*Funksjonsmellomvare*

Denne mellomvaren lar oss utføre en handling mellom agenten og en funksjon eller et verktøy som den skal kalle. Et eksempel på bruk er når du vil logge et funksjonskall.

I koden nedenfor angir `next` om den neste mellomvaren eller selve funksjonen skal kalles.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Chatmellomvare*

Denne mellomvaren lar oss utføre eller logge en handling mellom agenten og forespørslene til LLM-en.

Den inneholder viktig informasjon, for eksempel `messages` som sendes til AI-tjenesten.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Agentminne**

I [leksjonen om agentminne](../13-agent-memory/README.md) så du hvorfor minne er viktig:
Det lar en agent huske det du har fortalt den, slik at du slipper å gjenta deg selv.
Microsoft Agent Framework gir deg tre byggeklosser for minne, og hver av dem
bygger videre på den forrige. Du trenger ikke alle tre med en gang. Begynn med sesjoner og
legg til de andre når agenten trenger dem.

*Korttidsminne med sesjoner*

En **sesjon** inneholder historikken for én samtale. Tenk på den som en notatblokk agenten
bruker mens dere snakker. Du ble kjent med sesjoner i delen Agentsesjoner ovenfor:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Du trenger ikke å sette opp noe ekstra. Agent Framework lagrer meldingene i sesjonen for
deg ved hjelp av en innebygd **historikkleverandør** (en komponent som laster inn og lagrer meldinger)
kalt `InMemoryHistoryProvider`. Denne notatblokken varer bare så lenge programmet kjører.

*Lagre en samtale for senere*

Hvis du vil fortsette en samtale etter at appen starter på nytt, lagrer du sesjonen og laster den inn igjen.
`to_dict()` gjør sesjonen, inkludert historikken, om til vanlige data som du kan lagre som JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Agenten kan svare «Lisboa» fordi den gjenopprettede sesjonen fortsatt inneholder de tidligere
meldingene. I en ekte app ville du vanligvis lagret én sesjon per bruker i en database i stedet
for i en lokal fil.

*Langtidsminne med kontekstleverandører*

Noen ganger bør en agent huske en opplysning på tvers av *ulike* samtaler, for eksempel
hvilken type sete en reisende foretrekker. Dette håndteres av en **kontekstleverandør**. Det er en liten klasse med
to kroker som Agent Framework kaller ved hver kjøring:

• **`before_run`**: Kjøres før modellen kalles. Bruk den til å legge til det agenten bør huske, for eksempel «Denne reisende foretrekker vindusplass».

• **`after_run`**: Kjøres etter at modellen har svart. Bruk den til å finne nye opplysninger det er verdt å ta vare på.

Her er en liten leverandør som husker én type preferanse:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Bruk den ved å sende leverandøren til `as_agent()` sammen med den samme `client` som du opprettet i
begynnelsen av denne leksjonen:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Den andre kjøringen starter en ny sesjon, så den kan ikke se den første samtalen. Agenten
foreslår likevel vindusplass, fordi `before_run` la den lagrede preferansen
til instruksjonene sine. Sesjoner fungerer fortsatt som før: Agent Framework legger automatisk til den innebygde
historikkleverandøren, med mindre du oppgir din egen.

Dette eksempelet lagrer preferanser i minnet for alle brukere, noe som fungerer fint når du lærer.
I en ekte app ville du lagret dem per bruker i en database. Ferdige minnetjenester kobles til
på samme måte. For eksempel tilbyr den valgfrie pakken `agent-framework-mem0` (en forhåndsversjon
på tidspunktet denne teksten ble skrevet) `Mem0ContextProvider`, som lagrer minner i
[Mem0](../13-agent-memory/README.md#mem0).

**Observerbarhet for agenter**

Observerbarhet er viktig for å bygge pålitelige og vedlikeholdbare agentbaserte systemer. MAF integreres med OpenTelemetry for å tilby sporing og måledata som gir bedre observerbarhet.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Arbeidsflyter

MAF tilbyr arbeidsflyter med forhåndsdefinerte trinn for å fullføre en oppgave, der AI-agenter kan inngå som komponenter i trinnene.

Arbeidsflyter består av ulike komponenter som gir bedre kontroll over flyten. De muliggjør også **orkestrering med flere agenter** og **kontrollpunkter** for å lagre tilstanden til arbeidsflyten.

Kjernekomponentene i en arbeidsflyt er:

**Utførere**

Utførere mottar inndatameldinger, utfører de tildelte oppgavene sine og produserer deretter en utdata melding. Dette fører arbeidsflyten videre mot fullføringen av den overordnede oppgaven. Utførere kan være enten AI-agenter eller egendefinert logikk.

**Kanter**

Kanter brukes til å definere meldingsflyten i en arbeidsflyt. De kan være:

*Direkte kanter* - Enkle forbindelser én til én mellom utførere:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Betingede kanter* - Aktiveres når en bestemt betingelse er oppfylt. Hvis hotellrom for eksempel ikke er tilgjengelige, kan en utfører foreslå andre alternativer.

*Switch-case-kanter* - Ruter meldinger til ulike utførere basert på definerte betingelser. Hvis en reisekunde for eksempel har prioritert tilgang, kan oppgavene håndteres gjennom en annen arbeidsflyt.

*Fan-out-kanter* - Sender én melding til flere mål.

*Fan-in-kanter* - Samler flere meldinger fra ulike utførere og sender dem til ett mål.

**Hendelser**

Sjekk `event.type` på hver `WorkflowEvent` for å se hva som skjedde:

- `started` - Arbeidsflyten starter
- `output` - Arbeidsflyten produserer utdata i `event.data`
- `failed` - Arbeidsflyten avsluttes med en feil
- `executor_invoked` - En utfører begynner å behandle
- `executor_completed` - En utfører fullfører behandlingen
- `request_info` - En utfører ber om inndata. Bruk `event.request_id` til å sende svaret.

## Avanserte MAF-mønstre

Delene ovenfor dekker nøkkelbegrepene i Microsoft Agent Framework. Når du bygger mer komplekse agenter, er dette noen avanserte mønstre du kan vurdere:

- **Sammensetting av mellomvare**: Kjed sammen flere mellomvarebehandlere (logging, autentisering, hastighetsbegrensning) ved hjelp av funksjons- og chatmellomvare for detaljert kontroll over agentens atferd.
- **Kontrollpunkter i arbeidsflyter**: Bruk arbeidsflythendelser og serialisering til å lagre og gjenoppta agentprosesser som kjører over lengre tid.
- **Dynamisk verktøyvalg**: Kombiner RAG over verktøybeskrivelser med MAFs verktøyregistrering for å vise bare relevante verktøy for hver forespørsel.
- **Overlevering mellom flere agenter**: Bruk arbeidsflytkanter og betinget ruting til å orkestrere overleveringer mellom spesialiserte agenter.

## Drift av LangChain- / LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **interoperabelt med rammeverk** — du er ikke begrenset til agenter skrevet med MAF. Hvis du allerede har en agent bygget med **LangChain** eller **LangGraph**, kan du kjøre den som en **Microsoft Foundry-hostet agent**, slik at Foundry håndterer kjøretidsmiljøet, økter, skalering, identitet og protokollendepunkter for deg, mens agentlogikken din forblir i LangGraph.

Dette gjøres med pakken `langchain_azure_ai.agents.hosting`, som eksponerer en kompilert LangGraph-graf via de samme protokollene som Foundry-hostede agenter bruker.

**1. Installer hosting-tillegget:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tillegget `hosting` installerer Foundry-protokollbibliotekene: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses`-endepunktet) og `azure-ai-agentserver-invocations` (det generiske `/invocations`-endepunktet).

**2. Velg en hostingprotokoll:**

| Protokoll | Vertsklasse | Endepunkt | Bruk når |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, strømming, svarhistorikk og samtaletråder — det anbefalte standardvalget for samtaleagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du trenger en tilpasset JSON-struktur, et webhook-lignende endepunkt eller ikke-samtalebasert behandling. |

Fordi **Responses API er det primære API-et for agentbasert utvikling i Foundry**, bør du begynne med `ResponsesHostServer` for de fleste agenter.

**3. Konfigurer miljøvariabler** (`az login` først, slik at `DefaultAzureCredential` kan autentisere):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Når agenten senere kjører som en hostet agent i Foundry, setter plattformen inn `FOUNDRY_PROJECT_ENDPOINT` automatisk.

**4. Eksponer en LangGraph-agent via Responses-protokollen:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Kjør den lokalt med `python main.py`, og send deretter en Responses-forespørsel til `http://localhost:8088/responses`.

**Viktig virkemåte:**

- **Samtaler**: Klienter fortsetter en samtale ved å sende `previous_response_id` eller en `conversation`-ID. Hvis grafen din er kompilert med en LangGraph-sjekkpunktbehandler, knytter Foundry samtaletilstanden til sjekkpunktet (bruk en varig sjekkpunktbehandler i produksjon; `MemorySaver` fungerer fint for lokal testing).
- **Menneske-i-løkken**: Hvis grafen din bruker LangGraph `interrupt()`, viser `ResponsesHostServer` det ventende avbruddet som et Responses-element av typen `function_call` / `mcp_approval_request`, og klienter fortsetter med en samsvarende `function_call_output` / `mcp_approval_response`.
- **Distribuer til Foundry**: Dette lokale `ResponsesHostServer`-eksempelet er ikke i seg selv en mal for Foundry-distribusjon. Følg den gjeldende [hurtigstartveiledningen for hostede agenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) for en faktisk distribusjon, velg LangChain/LangGraph-banen, og bruk det vedlikeholdte [eksempelet på Foundry-hostet agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Distribusjon krever rollen **Foundry Project Manager** og flere prosjektforutsetninger; gå gjennom malen før du klargjør ressurser.

En kjørbar lokal versjon av dette eksempelet finnes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Se [Vert LangGraph-agenter som Foundry-hostede agenter](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) for en fullstendig gjennomgang av LangGraph-hosting, inkludert Invocations-protokollen, egendefinerte forespørselsskjemaer og feilsøking.

## Kodeeksempler 

Kodeeksempler for Microsoft Agent Framework finnes i dette repositoriet under filene `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Har du flere spørsmål om Microsoft Agent Framework?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.
## Forrige leksjon

[Minne for AI-agenter](../13-agent-memory/README.md)

## Neste leksjon

[Bygging av agenter for datamaskinbruk (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->