# Utforsk Microsoft Agent Framework

![Agent Framework](../../../translated_images/no/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduksjon

Denne leksjonen tar for seg:

- Forstå Microsoft Agent Framework: viktige funksjoner og fordeler  
- Utforske nøkkelbegrepene i Microsoft Agent Framework
- Avanserte MAF-mønstre: arbeidsflyter, mellomvare og minne

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Bygge produksjonsklare AI-agenter med Microsoft Agent Framework
- Bruke kjernefunksjonene i Microsoft Agent Framework i dine agentbaserte bruksområder
- Bruke avanserte mønstre, inkludert arbeidsflyter, mellomvare og observerbarhet

## Kodeeksempler 

Kodeeksempler for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finner du i dette repositoriet under `xx-python-agent-framework` og `xx-dotnet-agent-framework` filer.

## Forstå Microsoft Agent Framework

![Introduksjon til rammeverket](../../../translated_images/no/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts enhetlige rammeverk for å bygge AI-agenter. Det tilbyr fleksibiliteten som trengs for å håndtere et bredt spekter av agentbaserte bruksområder i både produksjons- og forskningsmiljøer, blant annet:

- **Sekvensiell agentorkestrering** i situasjoner der det er behov for trinnvise arbeidsflyter.
- **Samtidig orkestrering** i situasjoner der agenter må utføre oppgaver samtidig.
- **Orkestrering med gruppechat** i situasjoner der agenter kan samarbeide om én oppgave.
- **Overleveringsorkestrering** i situasjoner der agenter overleverer oppgaven til hverandre etter hvert som deloppgavene fullføres.
- **Magnetisk orkestrering** i situasjoner der en lederagent oppretter og endrer en oppgaveliste og koordinerer underagenter som skal fullføre oppgaven.

For å sette AI-agenter i produksjon har MAF også funksjoner for:

- **Observerbarhet** gjennom bruk av OpenTelemetry, som gir oversikt over alle handlingene til AI-agenten, inkludert verktøykall, orkestreringstrinn og resonneringsforløp, samt ytelsesovervåking via Microsoft Foundry-dashbord.
- **Sikkerhet** ved å drifte agenter direkte på Microsoft Foundry, som har sikkerhetskontroller som rollebasert tilgang, håndtering av private data og innebygd innholdssikkerhet.
- **Robusthet** siden agenttråder og arbeidsflyter kan pauses, gjenopptas og gjenopprettes etter feil, slik at prosesser kan kjøre over lengre tid.
- **Kontroll** siden arbeidsflyter med menneskelig medvirkning støttes, slik at oppgaver kan merkes med krav om menneskelig godkjenning.

Microsoft Agent Framework legger også vekt på interoperabilitet ved å:

- **være skyuavhengig** – Agenter kan kjøre i containere, lokalt og på tvers av flere ulike skyer.
- **være leverandøruavhengig** – Agenter kan opprettes med SDK-en du foretrekker, inkludert Azure OpenAI og OpenAI
- **integrere åpne standarder** – Agenter kan bruke protokoller som Agent-to-Agent(A2A) og Model Context Protocol (MCP) til å finne og bruke andre agenter og verktøy.
- **Programtillegg og koblinger** – Tilkoblinger kan opprettes til data- og minnetjenester som Microsoft Fabric, SharePoint, Pinecone og Qdrant.

La oss se på hvordan disse funksjonene brukes i noen av kjernebegrepene i Microsoft Agent Framework.

Kjør Microsoft Agent Framework-koden lokalt, distribuer den til Microsoft Foundry som en driftet agent, eller koble den til en Foundry-promptagent. Med en promptagent håndterer Foundry orkestreringen av agenten. Når du distribuerer en driftet agent, styrer koden din orkestreringen, mens Foundry håndterer driften. Se [en oversikt over Microsoft-agenttypene i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) for å skille valget av rammeverk fra valgene av kjøremiljø og drift.

## Nøkkelbegreper i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/no/agent-components.410a06daf87b4fef.webp)

**Opprette agenter**

Agenter opprettes ved å definere inferenstjenesten (LLM-leverandør), et sett med instruksjoner som AI-agenten skal følge, og en tilordnet
Installer avhengighetene for kurset, og konfigurer Microsoft Foundry-prosjektet ditt `name`.
Installer avhengighetene for kurset, og konfigurer Microsoft Foundry-prosjektet ditt
med [veiledningen for konfigurering av kurset](../00-course-setup/README.md) før du kjører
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

Hvis du bruker et frittstående Azure OpenAI-endepunkt, kan du se [Azure OpenAI-eksempelet i leksjon 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework inneholder også to OpenAI-klienter. Forskjellen mellom dem er hvilket
API de kaller:

• **`OpenAIChatClient`**: Bruker Responses API, det nyere API-et som dette kurset bruker for agenter og verktøy.

• **`OpenAIChatCompletionClient`**: Bruker Chat Completions API, det eldre API-et for å «sende meldinger og få en melding tilbake», som fortsatt brukes av mange eksisterende apper.

I dette kurset kobler begge klientene til en modelldistribusjon i Microsoft Foundry. Du angir
dem `azure_endpoint` og `credential`, med verdiene fra `AZURE_OPENAI_ENDPOINT` og
`AZURE_OPENAI_DEPLOYMENT` verdiene fra [veiledningen for konfigurering av kurset](../00-course-setup/README.md):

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

Hvis du er usikker på hvilken du skal velge, velger du `OpenAIChatClient`. `model` verdien er
navnet på Foundry-distribusjonen din, så den følger
[tidsplanen for avvikling av Foundry-modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
i stedet for OpenAIs.

For et OpenAI-kompatibelt Chat Completions-endepunkt angir du basis-URL-en og modellen.
Dette [MiniMax](https://platform.minimaxi.com/) eksempelet krever også `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For eksterne agenter som bruker A2A-protokollen, kan du se [A2A-eksempelet i leksjon 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Kjøre agenter**

Bruk `agent.run()` for å få et fullstendig svar. Hvis du vil motta oppdateringer etter hvert som de kommer,
går du gjennom `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Hver agentkjøring kan også ha alternativer for å tilpasse parametere, for eksempel `max_tokens` som agenten bruker, `tools` som agenten kan kalle, og til og med `model` selve agenten.

Dette er nyttig når bestemte modeller eller verktøy kreves for å fullføre en brukers oppgave.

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

**Agentøkter**

Bruk `agent.create_session()` og send den samme økten til hver kjøring for å bevare
samtaletilstanden mellom turene. En kjøring uten en økt deler ikke kontekst
med en senere kjøring.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan deretter serialisere økten for å lagre den til senere bruk:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentmellomvare**

Agenter samhandler med verktøy og LLM-er for å fullføre brukernes oppgaver. I enkelte situasjoner ønsker vi å utføre eller spore handlinger mellom disse samhandlingene. Agentmellomvare gjør dette mulig gjennom:

*Funksjonsmellomvare*

Denne mellomvaren lar oss utføre en handling mellom agenten og en funksjon/som den skal kalle. Et eksempel på bruk er når du vil logge funksjonskallet.

I koden nedenfor `next` angir om den neste mellomvaren eller selve funksjonen skal kalles.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Chatmellomvare*

Denne mellomvaren lar oss utføre eller logge en handling mellom agenten og forespørslene til LLM-en.

Dette inneholder viktig informasjon, som `messages` som sendes til AI-tjenesten.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Agentminne**

I leksjonen om [agentminne](../13-agent-memory/README.md)så du hvorfor minne er viktig:
Det gjør at en agent kan huske hva du har fortalt den, slik at du slipper å gjenta deg selv.
Microsoft Agent Framework gir deg tre byggeklosser for minne, og hver av dem
bygger videre på den forrige. Du trenger ikke alle tre samtidig. Begynn med økter, og
legg til de andre når agenten trenger dem.

*Korttidsminne med økter*

En **økt** inneholder historikken fra én samtale. Se på den som en notatblokk agenten
bruker mens dere snakker. Du ble kjent med økter i delen om agentøkter ovenfor:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Det er ikke noe mer du trenger å sette opp. Agent Framework lagrer meldingene i økten for
deg, ved hjelp av en innebygd **historikkleverandør** (en komponent som laster inn og lagrer meldinger)
som kalles `InMemoryHistoryProvider`. Denne notatblokken varer bare så lenge programmet kjører.

*Lagre en samtale for senere*

Hvis du vil fortsette en samtale etter at appen starter på nytt, lagrer du økten og laster den inn igjen.
`to_dict()` gjør økten, inkludert historikken, om til vanlige data som du kan lagre som JSON:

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

Agenten kan svare «Lisboa» fordi den gjenopprettede økten fortsatt inneholder de tidligere
meldingene. I en ekte app lagrer man vanligvis én økt per bruker i en database i stedet
for i en lokal fil.

*Langtidsminne med kontekstleverandører*

Noen ganger bør en agent huske en opplysning på tvers av *ulike* samtaler, for eksempel en
reisendes favorittsete. En **kontekstleverandør** håndterer dette. Det er en liten klasse med
to kroker som Agent Framework kaller ved hver kjøring:

• **`before_run`**: Kjøres før modellen kalles. Bruk den til å legge til det agenten bør huske, for eksempel «Denne reisende foretrekker vindusplass».

• **`after_run`**: Kjøres etter at modellen har svart. Bruk den til å finne nye opplysninger det er verdt å ta vare på.

Her er en enkel leverandør som husker én type preferanse:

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

Bruk den ved å sende leverandøren til `as_agent()` med den samme `client` som du opprettet ved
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

Den andre kjøringen starter en ny økt, så den kan ikke se den første samtalen. Likevel foreslår
agenten vindusplass, fordi `before_run` la den lagrede preferansen til
instruksjonene sine. Økter fungerer fortsatt som før: Agent Framework legger automatisk til sin
innebygde historikkleverandør, med mindre du oppgir din egen.

Dette eksempelet lagrer preferanser i minnet for alle brukere, noe som fungerer fint for læring.
I en ekte app ville du lagret dem per bruker i en database. Ferdige minnetjenester kan kobles
til på samme måte. For eksempel tilbyr den valgfrie `agent-framework-mem0` pakken (en forhåndsversjon
på tidspunktet dette skrives) « `Mem0ContextProvider`», som lagrer minner i
[Mem0](../13-agent-memory/README.md#mem0).

**Agentobserverbarhet**

Observerbarhet er viktig for å bygge pålitelige og vedlikeholdbare agentbaserte systemer. MAF integreres med OpenTelemetry for å tilby sporing og målinger som gir bedre observerbarhet.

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

MAF tilbyr arbeidsflyter med forhåndsdefinerte trinn for å fullføre en oppgave, der AI-agenter inngår som komponenter i trinnene.

Arbeidsflyter består av ulike komponenter som gir bedre kontroll over flyten. Arbeidsflyter muliggjør også **orkestrering av flere agenter** og **kontrollpunkter** for å lagre tilstanden til arbeidsflyter.

Kjernekomponentene i en arbeidsflyt er:

**Utførere**

Utførere mottar inndatameldinger, utfører de tildelte oppgavene sine og produserer deretter en utdatamelding. Dette fører arbeidsflyten videre mot fullføringen av den overordnede oppgaven. Utførere kan være AI-agenter eller egendefinert logikk.

**Kanter**

Kanter brukes til å definere meldingsflyten i en arbeidsflyt. De kan være:

*Direkte kanter* – Enkle koblinger én til én mellom utførere:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Betingede kanter* – Aktiveres når en bestemt betingelse er oppfylt. Hvis det for eksempel ikke er ledige hotellrom, kan en utfører foreslå andre alternativer.

*Switch-case-kanter* – Ruter meldinger til ulike utførere basert på definerte betingelser. For eksempel kan en reisende med prioritert tilgang få oppgavene sine håndtert av en annen arbeidsflyt.

*Fan-out-kanter* – Sender én melding til flere mål.

*Fan-in-kanter* – Samler flere meldinger fra ulike utførere og sender dem til ett mål.

**Hendelser**

For å gi bedre observerbarhet i arbeidsflyter tilbyr MAF innebygde hendelser for kjøring, blant annet:

- `WorkflowStartedEvent`  – Arbeidsflytkjøringen starter
- `WorkflowOutputEvent` – Arbeidsflyten produserer et resultat
- `WorkflowErrorEvent` – Det oppstår en feil i arbeidsflyten
- `ExecutorInvokeEvent`  – Utføreren begynner behandlingen
- `ExecutorCompleteEvent`  – Utføreren fullfører behandlingen
- `RequestInfoEvent` – En forespørsel sendes

## Avanserte MAF-mønstre

Delene ovenfor dekker nøkkelbegrepene i Microsoft Agent Framework. Når du bygger mer komplekse agenter, bør du vurdere disse avanserte mønstrene:

- **Sammensetting av mellomvare**: Kjed sammen flere mellomvarebehandlere (logging, autentisering, hastighetsbegrensning) ved hjelp av funksjons- og chatmellomvare for detaljert kontroll over agentens atferd.
- **Kontrollpunkter i arbeidsflyter**: Bruk arbeidsflythendelser og serialisering til å lagre og gjenoppta langvarige agentprosesser.
- **Dynamisk valg av verktøy**: Kombiner RAG over verktøybeskrivelser med MAFs verktøyregistrering for å bare vise relevante verktøy for hver forespørsel.
- **Overlevering mellom flere agenter**: Bruk arbeidsflytkanter og betinget ruting for å orkestrere overleveringer mellom spesialiserte agenter.

## Drift av LangChain / - og LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **rammeverkskompatibelt** — du er ikke begrenset til agenter skrevet med MAF. Hvis du allerede har bygget en agent med **LangChain** eller **LangGraph**, kan du kjøre den som en **Foundry-agent med driftstjeneste** slik at Foundry håndterer kjøremiljøet, øktene, skaleringen, identiteten og protokollendepunktene for deg, mens agentlogikken din fortsatt ligger i LangGraph.

Dette gjøres med `langchain_azure_ai.agents.hosting` pakken, som eksponerer en kompilert LangGraph-graf via de samme protokollene som Foundry-agenter med driftstjeneste bruker.

**1. Installer tillegget for driftstjeneste:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tillegget `hosting` installerer Foundry-protokollbibliotekene: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses` endepunktet) og `azure-ai-agentserver-invocations` (det generiske `/invocations` endepunktet).

**2. Velg en driftsprotokoll:**

| Protokoll | Vertsklasse | Endepunkt | Brukes når |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, strømming, svarhistorikk og tråder for samtaler — det anbefalte standardvalget for samtaleagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du trenger et tilpasset JSON-format, et endepunkt av webhook-typen eller behandling som ikke er samtalebasert. |

Siden **Responses API er den primære API-en for agentbasert utvikling i Foundry**, begynn med `ResponsesHostServer` for de fleste agenter.

**3. Konfigurer miljøvariabler** (`az login` først, slik at `DefaultAzureCredential` kan autentisere):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Når agenten senere kjører som en agent med driftstjeneste i Foundry, setter plattformen inn `FOUNDRY_PROJECT_ENDPOINT` automatisk.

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

**Viktige egenskaper:**

- **Samtaler**: Klienter fortsetter en samtale ved å sende med `previous_response_id` eller en `conversation` ID. Hvis grafen er kompilert med en LangGraph-kontrollpunktsmekanisme, knytter Foundry samtaletilstanden til kontrollpunktet (bruk en varig kontrollpunktsmekanisme i produksjon; `MemorySaver` er tilstrekkelig for lokal testing).
- **Menneske-i-løkken**: Hvis grafen bruker LangGraph `interrupt()`, `ResponsesHostServer` eksponerer det ventende avbruddet som et Responses- `function_call` / `mcp_approval_request` element, og klienter fortsetter med en tilsvarende `function_call_output` / `mcp_approval_response`.
- **Distribuer til Foundry**: Dette lokale `ResponsesHostServer` eksemplet er ikke i seg selv en mal for Foundry-distribusjon. Følg den gjeldende [hurtigstarten for agenter med driftstjeneste](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), velg LangChain-/LangGraph-banen, og bruk det vedlikeholdte [eksempelet på Foundry-agenter med driftstjeneste](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Distribusjon krever rollen **Foundry Project Manager** og ytterligere prosjektforutsetninger; gå gjennom malen før du klargjør ressurser.

En kjørbar lokal versjon av dette eksemplet finnes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Du finner en fullstendig veiledning i hvordan du setter opp LangGraph-agenter med driftstjeneste, inkludert Invocations-protokollen, egendefinerte forespørselsskjemaer og feilsøking, under [Driftsett LangGraph-agenter som Foundry-agenter med driftstjeneste](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodeeksempler 

Kodeeksempler for Microsoft Agent Framework finnes i dette repositoriet under `xx-python-agent-framework` og `xx-dotnet-agent-framework` filer.

## Har du flere spørsmål om Microsoft Agent Framework?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmålene dine om AI-agenter.
## Forrige leksjon

[Minne for AI-agenter](../13-agent-memory/README.md)

## Neste leksjon

[Bygge agenter som bruker datamaskinen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->