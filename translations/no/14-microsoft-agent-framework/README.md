# Utforsk Microsoft Agent Framework

![Agentrammeverk](../../../translated_images/no/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Innledning

Denne leksjonen dekker:

- Forstå Microsoft Agent Framework: Viktige funksjoner og verdi  
- Utforske de viktigste konseptene i Microsoft Agent Framework
- Avanserte MAF-mønstre: arbeidsflyter, mellomvare og minne

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Bygge produksjonsklare AI-agenter ved hjelp av Microsoft Agent Framework
- Bruke kjernefunksjonene i Microsoft Agent Framework i dine agentbaserte bruksområder
- Bruke avanserte mønstre, inkludert arbeidsflyter, mellomvare og observerbarhet

## Kodeeksempler 

Kodeeksempler for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finnes i dette repositoriet under filene `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Forstå Microsoft Agent Framework

![Introduksjon til rammeverket](../../../translated_images/no/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts enhetlige rammeverk for å bygge AI-agenter. Det tilbyr fleksibilitet til å håndtere det store mangfoldet av agentbaserte bruksområder i både produksjons- og forskningsmiljøer, inkludert:

- **Sekvensiell agentorkestrering** i situasjoner der trinnvise arbeidsflyter er nødvendige.
- **Samtidig orkestrering** i situasjoner der agenter må fullføre oppgaver samtidig.
- **Gruppechatorkestrering** i situasjoner der agenter kan samarbeide om én oppgave.
- **Overleveringsorkestrering** i situasjoner der agenter overleverer oppgaven til hverandre etter hvert som deloppgavene fullføres.
- **Magnetisk orkestrering** i situasjoner der en lederagent oppretter og endrer en oppgaveliste og koordinerer underagenter for å fullføre oppgaven.

For å levere AI-agenter i produksjon inneholder MAF også funksjoner for:

- **Observerbarhet** gjennom bruk av OpenTelemetry, der hver handling utført av AI-agenten spores, inkludert verktøykall, orkestreringstrinn og resonneringsflyt, i tillegg til ytelsesovervåking via Microsoft Foundry-dashbord.
- **Sikkerhet** ved å være vert for agenter direkte på Microsoft Foundry, som omfatter sikkerhetskontroller som rollebasert tilgang, håndtering av private data og innebygd innholdssikkerhet.
- **Robusthet** ettersom agenttråder og arbeidsflyter kan settes på pause, gjenopptas og gjenopprettes etter feil, noe som muliggjør prosesser som kjører over lengre tid.
- **Kontroll** ettersom arbeidsflyter med menneskelig involvering støttes, der oppgaver merkes med at de krever godkjenning fra et menneske.

Microsoft Agent Framework fokuserer også på interoperabilitet ved å:

- **Være skyuavhengig** – Agenter kan kjøre i containere, lokalt og på tvers av flere ulike skyer.
- **Være leverandøruavhengig** – Agenter kan opprettes med SDK-en du foretrekker, inkludert Azure OpenAI og OpenAI
- **Integrere åpne standarder** – Agenter kan bruke protokoller som Agent-to-Agent(A2A) og Model Context Protocol (MCP) til å oppdage og bruke andre agenter og verktøy.
- **Programtillegg og koblinger** – Tilkoblinger kan opprettes til data- og minnetjenester som Microsoft Fabric, SharePoint, Pinecone og Qdrant.

La oss se på hvordan disse funksjonene brukes i noen av kjernebegrepene i Microsoft Agent Framework.

Kjør Microsoft Agent Framework-koden lokalt, distribuer den til Microsoft Foundry som en agent som driftes der, eller koble den til en Foundry-promptagent. Når du bruker en promptagent, kjører Foundry orkestreringen for agenten. Når du distribuerer en agent som driftes på Foundry, står koden din for orkestreringen, mens Foundry håndterer driften. Les [Microsofts agenttyper på et øyeblikk i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) for å skille valget av rammeverk fra valgene av kjøretid og drift.

## Viktige konsepter i Microsoft Agent Framework

### Agenter

![Agentrammeverk](../../../translated_images/no/agent-components.410a06daf87b4fef.webp)

**Opprette agenter**

Agenter opprettes ved å definere inferenstjenesten (LLM-leverandøren), et
sett med instruksjoner AI-agenten skal følge, og en tilordnet `name`.
Installer kursavhengighetene og konfigurer Microsoft Foundry-prosjektet
ditt ved hjelp av [oppsettveiledningen for kurset](../00-course-setup/README.md) før du kjører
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

For et frittstående Azure OpenAI-endepunkt kan du se [Azure OpenAI-eksempelet i leksjon 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Hvis du også bruker OpenAI, angir du `OPENAI_API_KEY` i miljøet. `OpenAIChatClient`
bruker Responses API, og `OpenAIChatCompletionClient` bruker Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

For et OpenAI-kompatibelt Chat Completions-endepunkt angir du basis-URL-en og modellen.
Dette [MiniMax](https://platform.minimaxi.com/)-eksempelet krever også `MINIMAX_API_KEY`.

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

Hver agentkjøring kan også ha alternativer for å tilpasse parametere, for eksempel `max_tokens` som agenten bruker, `tools` agenten kan kalle, og til og med selve `model` som brukes for agenten.

Dette er nyttig i tilfeller der bestemte modeller eller verktøy er nødvendige for å fullføre brukerens oppgave.

**Verktøy**

Verktøy kan defineres når agenten defineres:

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

og også når agenten kjøres:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentøkter**

Bruk `agent.create_session()`, og send den samme økten til hver kjøring for å bevare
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

Agenter samhandler med verktøy og LLM-er for å fullføre brukerens oppgaver. I enkelte situasjoner ønsker vi å utføre eller spore handlinger mellom disse samhandlingene. Agentmellomvare gjør dette mulig gjennom:

*Funksjonsmellomvare*

Denne mellomvaren gjør det mulig for oss å utføre en handling mellom agenten og en funksjon eller et verktøy den skal kalle. Et eksempel på bruk er når du vil logge et funksjonskall.

I koden nedenfor angir `next` om den neste mellomvaren eller selve funksjonen skal kalles.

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

Denne mellomvaren gjør det mulig for oss å utføre eller logge en handling mellom agenten og forespørslene til LLM-en.

Dette inneholder viktig informasjon, for eksempel `messages` som sendes til AI-tjenesten.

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

Som omtalt i `Agentic Memory`-leksjonen er minne viktig for at agenten skal kunne arbeide på tvers av ulike kontekster. MAF tilbyr flere ulike minnetyper:

*Lagring i minnet*

Dette er minnet som lagres i økter mens programmet kjører.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Vedvarende meldinger*

Dette minnet brukes til å lagre samtalehistorikk på tvers av ulike økter. Det defineres ved hjelp av `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Dynamisk minne*

Dette minnet legges til i konteksten før agenter kjøres. Minnet kan lagres i eksterne tjenester som mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Observerbarhet for agenter**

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

MAF tilbyr arbeidsflyter med forhåndsdefinerte trinn for å fullføre en oppgave, der AI-agenter inngår som komponenter i disse trinnene.

Arbeidsflyter består av ulike komponenter som gir bedre kontroll over flyten. Arbeidsflyter muliggjør også **orkestrering av flere agenter** og **kontrollpunkter** for å lagre tilstanden til arbeidsflyten.

Kjernekomponentene i en arbeidsflyt er:

**Utførere**

Utførere mottar inndatameldinger, utfører de tildelte oppgavene sine og produserer deretter en utdatamelding. Dette fører arbeidsflyten videre mot fullføring av den overordnede oppgaven. Utførere kan være enten AI-agenter eller egendefinert logikk.

**Kanter**

Kanter brukes til å definere meldingsflyten i en arbeidsflyt. Disse kan være:

*Direkte kanter* – Enkle koblinger én til én mellom utførere:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Betingede kanter* – Aktiveres når en bestemt betingelse er oppfylt. Hvis hotellrom for eksempel ikke er tilgjengelige, kan en utfører foreslå andre alternativer.

*Switch-case-kanter* – Ruter meldinger til ulike utførere basert på definerte betingelser. For eksempel kan oppgaver for reisekunder med prioritert tilgang håndteres gjennom en annen arbeidsflyt.

*Fan-out-kanter* – Sender én melding til flere mål.

*Fan-in-kanter* – Samler flere meldinger fra ulike utførere og sender dem til ett mål.

**Hendelser**

For å gi bedre observerbarhet i arbeidsflyter tilbyr MAF innebygde hendelser for kjøring, inkludert:

- `WorkflowStartedEvent`  - Arbeidsflytkjøringen starter
- `WorkflowOutputEvent` - Arbeidsflyten produserer et resultat
- `WorkflowErrorEvent` - Arbeidsflyten støter på en feil
- `ExecutorInvokeEvent`  - Utføreren starter behandlingen
- `ExecutorCompleteEvent`  - Utføreren fullfører behandlingen
- `RequestInfoEvent` - En forespørsel sendes

## Avanserte MAF-mønstre

Avsnittene ovenfor dekker de viktigste konseptene i Microsoft Agent Framework. Når du bygger mer komplekse agenter, er dette noen avanserte mønstre du bør vurdere:

- **Sammensetting av mellomvare**: Kjed sammen flere mellomvarebehandlere (logging, autentisering, hastighetsbegrensning) ved hjelp av funksjons- og chatmellomvare for detaljert kontroll over agentens atferd.
- **Kontrollpunkter i arbeidsflyter**: Bruk arbeidsflythendelser og serialisering til å lagre og gjenoppta agentprosesser som kjører over lang tid.
- **Dynamisk verktøyvalg**: Kombiner RAG over verktøybeskrivelser med MAFs verktøyregistrering for bare å vise relevante verktøy for hver forespørsel.
- **Overlevering mellom flere agenter**: Bruk arbeidsflytkanter og betinget ruting til å orkestrere overleveringer mellom spesialiserte agenter.

## Drift av LangChain- / LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **kompatibelt med andre rammeverk** — du er ikke begrenset til agenter skrevet med MAF. Hvis du allerede har bygget en agent med **LangChain** eller **LangGraph**, kan du kjøre den som en **agent driftet på Microsoft Foundry**. Da håndterer Foundry kjøretidsmiljø, økter, skalering, identitet og protokollendepunkter for deg, mens agentlogikken fortsatt ligger i LangGraph.

Dette gjøres med pakken `langchain_azure_ai.agents.hosting`, som eksponerer en kompilert LangGraph-graf via de samme protokollene som Foundry-agenter bruker.

**1. Installer tillegget for drift:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tillegget `hosting` installerer Foundry-protokollbibliotekene: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses`-endepunktet) og `azure-ai-agentserver-invocations` (det generiske `/invocations`-endepunktet).

**2. Velg en driftsprotokoll:**

| Protokoll | Vertsklasse | Endepunkt | Bruk når |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, strømming, svarhistorikk og samtaletråding — det anbefalte standardvalget for samtaleagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du trenger en egendefinert JSON-form, et endepunkt av webhook-typen eller behandling som ikke er samtalebasert. |

Siden **Responses API er det primære API-et for agentbasert utvikling i Foundry**, bør du starte med `ResponsesHostServer` for de fleste agenter.

**3. Konfigurer miljøvariabler** (`az login` først, slik at `DefaultAzureCredential` kan autentisere):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Når agenten senere kjører som en agent driftet på Foundry, setter plattformen inn `FOUNDRY_PROJECT_ENDPOINT` automatisk.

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

- **Samtaler**: Klienter fortsetter en samtale ved å sende `previous_response_id` eller en ID for `conversation`. Hvis grafen er kompilert med en LangGraph-sjekkpunkthåndterer, knytter Foundry samtaletilstanden til kontrollpunktet (bruk en varig sjekkpunkthåndterer i produksjon; `MemorySaver` fungerer fint for lokal testing).
- **Menneskelig involvering**: Hvis grafen bruker LangGraph `interrupt()`, viser `ResponsesHostServer` det ventende avbruddet som et Responses-element av typen `function_call` / `mcp_approval_request`, og klienter gjenopptar med en samsvarende `function_call_output` / `mcp_approval_response`.
- **Distribuer til Foundry**: Dette lokale `ResponsesHostServer`-eksempelet er ikke i seg selv en distribusjonsmal for Foundry. For en faktisk distribusjon følger du den gjeldende [hurtigstartveiledningen for agenter driftet på Foundry](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), velger LangChain-/LangGraph-banen og bruker det vedlikeholdte [eksempelet på en agent driftet på Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Distribusjon krever rollen **Foundry Project Manager** og ytterligere prosjektforutsetninger. Gå gjennom malen før du klargjør ressurser.

En kjørbar lokal versjon av dette eksemplet finnes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Du finner en fullstendig gjennomgang av LangGraph-hosting, inkludert Invocations-protokollen, egendefinerte forespørselsskjemaer og feilsøking, i [Vert LangGraph-agenter som Foundry-agenter](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodeeksempler 

Kodeeksempler for Microsoft Agent Framework finnes i dette repositoriet under filene `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Har du flere spørsmål om Microsoft Agent Framework?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmålene dine om AI-agenter.
## Forrige leksjon

[Minne for AI-agenter](../13-agent-memory/README.md)

## Neste leksjon

[Bygging av agenter som bruker datamaskiner (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->