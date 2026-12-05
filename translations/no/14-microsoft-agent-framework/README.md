# Utforske Microsoft Agent Framework

![Agent Framework](../../../translated_images/no/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduksjon

Denne leksjonen vil dekke:

- Forstå Microsoft Agent Framework: Nøkkelegenskaper og verdi  
- Utforske nøkkelkonseptene i Microsoft Agent Framework
- Avanserte MAF-mønstre: Arbeidsflyter, mellomvare og minne

## Læringsmål

Etter å ha fullført denne leksjonen vil du vite hvordan du:

- Bygger produksjonsklare AI-agenter ved bruk av Microsoft Agent Framework
- Anvender kjernefunksjonene i Microsoft Agent Framework til dine agentiske brukstilfeller
- Bruker avanserte mønstre inkludert arbeidsflyter, mellomvare og observabilitet

## Kodeeksempler 

Kodeeksempler for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finnes i dette depotet under `xx-python-agent-framework` og `xx-dotnet-agent-framework` filene.

## Forstå Microsoft Agent Framework

![Framework Intro](../../../translated_images/no/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts enhetlige rammeverk for å bygge AI-agenter. Det tilbyr fleksibilitet til å håndtere det brede spekteret av agentiske brukstilfeller som sees både i produksjons- og forskningsmiljøer inkludert:

- **Sekvensiell agentorkestrering** i scenarier hvor trinnvise arbeidsflyter er nødvendig.
- **Samtidig orkestrering** i scenarier hvor agenter må utføre oppgaver samtidig.
- **Gruppechat orkestrering** i scenarier hvor agenter kan samarbeide om én oppgave.
- **Overleveringsorkestrering** i scenarier hvor agenter overleverer oppgaven til hverandre etter hvert som deloppgavene er fullført.
- **Magnetisk orkestrering** i scenarier hvor en lederagent oppretter og modifiserer en oppgaveliste og håndterer koordineringen av underagenter for å fullføre oppgaven.

For å levere AI-agenter i produksjon, har MAF også inkludert funksjoner for:

- **Observabilitet** gjennom bruk av OpenTelemetry hvor hver handling fra AI-agenten inklusive verktøysanrop, orkestreringstrinn, resonneringsflyter og ytelsesovervåking gjennom Microsoft Foundry-dashboards.
- **Sikkerhet** ved å være vert for agenter lokalt på Microsoft Foundry som inkluderer sikkerhetskontroller som rollebasert tilgang, håndtering av private data og innebygd innholdssikkerhet.
- **Holdbarhet** da agenttråder og arbeidsflyter kan pause, gjenoppta og komme seg etter feil som muliggjør lengre kjørende prosesser.
- **Kontroll** da menneske-i-løkken arbeidsflyter støttes der oppgaver merkes som krever menneskelig godkjenning.

Microsoft Agent Framework fokuserer også på å være interoperabel ved:

- **Å være sky-agnostisk** - Agenter kan kjøre i containere, on-prem og på tvers av flere forskjellige skyer.
- **Å være leverandør-agnostisk** - Agenter kan opprettes gjennom ditt foretrukne SDK inkludert Azure OpenAI og OpenAI
- **Integrerende åpne standarder** - Agenter kan bruke protokoller som Agent-til-Agent (A2A) og Model Context Protocol (MCP) for å oppdage og bruke andre agenter og verktøy.
- **Plugins og tilkoblinger** - Forbindelser kan lages til data- og minnetjenester som Microsoft Fabric, SharePoint, Pinecone og Qdrant.

La oss se på hvordan disse funksjonene brukes i noen av kjernebegrepene i Microsoft Agent Framework.

Kjør din Microsoft Agent Framework-kode lokalt, distribuer den til Microsoft Foundry som en hostet agent, eller koble den til en Foundry prompt-agent. Å bruke en prompt-agent betyr at Foundry kjører agentens orkestrering; å distribuere en hostet agent betyr at din kode eier orkestreringen mens Foundry håndterer hosting. Se gjennom [Microsoft agenttyper på et blikk i Leksjon 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) for å skille ditt rammeverksvalg fra dine kjøretids- og hostingvalg.

## Nøkkelkonsepter i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/no/agent-components.410a06daf87b4fef.webp)

**Opprette agenter**

Agentopprettelse gjøres ved å definere inferenstjenesten (LLM-leverandør), et
sett med instruksjoner for AI-agenten å følge, og en tildelt `name`.
Installer kursavhengighetene og konfigurer Microsoft Foundry-prosjektet ditt
ved bruk av [kursoppsettveiledningen](../00-course-setup/README.md) før du kjører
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

For en frittstående Azure OpenAI-endepunkt, se [Leksjon 2 Azure OpenAI-eksempel](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Hvis du også bruker OpenAI, sett `OPENAI_API_KEY` i miljøet ditt. `OpenAIChatClient`
bruker Responses API og `OpenAIChatCompletionClient` bruker Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

For et OpenAI-kompatibelt Chat Completions-endepunkt, spesifiser base-URL og modell.
Dette [MiniMax](https://platform.minimaxi.com/) eksemplet krever også `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For eksterne agenter som bruker A2A-protokollen, se [Leksjon 11 A2A-eksempel](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Kjøre agenter**

Bruk `agent.run()` for komplett svar. For å motta oppdateringer etter hvert som de kommer,
iterer over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Hver agentkjøring kan også ha alternativer for å tilpasse parametere som `max_tokens` brukt av agenten, `tools` agenten kan kalle, og til og med `model` selv som brukes for agenten.

Dette er nyttig i tilfeller hvor spesifikke modeller eller verktøy kreves for å fullføre en brukers oppgave.

**Verktøy**

Verktøy kan defineres både ved agentdefinisjon:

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

Bruk `agent.create_session()` og pass samme økt til hver kjøring for å beholde
samtalestatus på tvers av runder. En kjøring uten økt deler ikke kontekst
med en senere kjøring.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan så serialisere økten for lagring til senere bruk:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent-mellomvare**

Agenter interagerer med verktøy og LLM for å fullføre brukerens oppgaver. I visse scenarier ønsker vi å utføre eller spore mellom disse interaksjonene. Agent-mellomvare gjør dette mulig ved:

*Funksjons-mellomvare*

Denne mellomvaren lar oss utføre en handling mellom agenten og en funksjon/verktøy som den skal kalle. Et eksempel på bruk er logging ved funksjonskall.

I koden under definerer `next` om neste mellomvare eller den faktiske funksjonen skal kalles.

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

*Chat-mellomvare*

Denne mellomvaren lar oss utføre eller logge en handling mellom agenten og forespørslene mellom LLM.

Dette inneholder viktig informasjon som `messages` som sendes til AI-tjenesten.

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

**Agent-minne**

Som dekket i `Agentic Memory`-leksjonen, er minnet et viktig element for at agenten skal operere over ulike kontekster. MAF tilbyr flere forskjellige typer minner:

*Minne i minnet (In-Memory Storage)*

Dette er minnet som lagres i økter under applikasjonens kjøring.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Vedvarende meldinger*

Dette minnet brukes ved lagring av samtalehistorikk over ulike økter. Det defineres ved bruk av `chat_message_store_factory` :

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

Dette minnet tilføres konteksten før agenter kjører. Disse minnene kan lagres i eksterne tjenester som mem0:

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

**Agentobservabilitet**

Observabilitet er viktig for å bygge pålitelige og vedlikeholdbare agentiske systemer. MAF integreres med OpenTelemetry for å tilby sporing og målinger for bedre observabilitet.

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

MAF tilbyr arbeidsflyter som er forhåndsdefinerte trinn for å fullføre en oppgave og inkluderer AI-agenter som komponenter i disse trinnene.

Arbeidsflyter består av ulike komponenter som gir bedre kontrollflyt. Arbeidsflyter muliggjør også **multi-agent orkestrering** og **checkpointing** for å lagre arbeidsflytstatus.

Kjernen i en arbeidsflyt er:

**Utførere**

Utførere mottar innkommende meldinger, utfører sine tildelte oppgaver, og produserer så en utgående melding. Dette flytter arbeidsflyten fremover mot å fullføre den større oppgaven. Utførere kan være enten AI-agent eller tilpasset logikk.

**Kanter**

Kanter brukes til å definere flyten av meldinger i en arbeidsflyt. Disse kan være:

*Direkte kanter* – Enkle én-til-én koblinger mellom utførere:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Betingede kanter* – Aktiveres etter at en viss betingelse er oppfylt. For eksempel, når hotellrom ikke er tilgjengelige, kan en utfører foreslå andre alternativer.

*Switch-case kanter* – Ruter meldinger til ulike utførere basert på definerte betingelser. For eksempel, hvis en reisende har prioritert tilgang og deres oppgaver håndteres gjennom en annen arbeidsflyt.

*Fan-out kanter* – Sender én melding til flere mottakere.

*Fan-in kanter* – Samler flere meldinger fra forskjellige utførere og sender til én mottaker.

**Hendelser**

For å gi bedre observabilitet i arbeidsflyter, tilbyr MAF innebygde hendelser for utførelse inkludert:

- `WorkflowStartedEvent`  – Arbeidsflyt utførelse starter
- `WorkflowOutputEvent` – Arbeidsflyt produserer et utdata
- `WorkflowErrorEvent` – Arbeidsflyt støter på en feil
- `ExecutorInvokeEvent`  – Utfører starter behandling
- `ExecutorCompleteEvent`  – Utfører ferdigstiller behandling
- `RequestInfoEvent` – En forespørsel sendes

## Avanserte MAF-mønstre

Delene over dekker kjernkonseptene for Microsoft Agent Framework. Når du bygger mer komplekse agenter, er her noen avanserte mønstre å vurdere:

- **Mellomvarekomposisjon**: Kjed flere mellomvarehåndterere (logging, autentisering, rate-begrensning) ved bruk av funksjons- og chat-mellomvare for finmasket kontroll over agentens oppførsel.
- **Arbeidsflyt checkpointing**: Bruk arbeidsflythendelser og serialisering for å lagre og gjenoppta langvarige agentprosesser.
- **Dynamisk verktøyvalg**: Kombiner RAG over verktøybeskrivelser med MAFs verktøyregistrering for å presentere kun relevante verktøy per forespørsel.
- **Multi-agent overlevering**: Bruk arbeidsflytkantene og betinget ruting for å orkestrere overleveringer mellom spesialiserte agenter.

## Hosting LangChain / LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **rammeverksinteroperabel** — du er ikke begrenset til agenter skrevet med MAF. Hvis du allerede har en agent bygget med **LangChain** eller **LangGraph**, kan du kjøre den som en **Microsoft Foundry-hostet agent** slik at Foundry håndterer kjøretid, økter, skalering, identitet og protokollendepunkter for deg, mens agentlogikken din forblir i LangGraph.

Dette gjøres med `langchain_azure_ai.agents.hosting`-pakken, som eksponerer en kompilert LangGraph-graf over de samme protokollene som Foundry-hostede agenter bruker.

**1. Installer hosting-ekstra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting`-ekstrat installerer Foundry-protokollbibliotekene: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses` endepunktet) og `azure-ai-agentserver-invocations` (det generiske `/invocations` endepunktet).

**2. Velg en hostingprotokoll:**

| Protokoll | Host-klasse | Endepunkt | Brukes når |
|----------|-------------|-----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, streaming, svarhistorikk og samtaletråding — anbefalt standard for samtaleagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du trenger en tilpasset JSON-form, et webhook-lignende endepunkt, eller ikke-samtalebasert behandling. |

Fordi **Responses API er hoved-API for agentstil utvikling i Foundry**, start med `ResponsesHostServer` for de fleste agenter.

**3. Konfigurer miljøvariabler** (`az login` først slik at `DefaultAzureCredential` kan autentisere):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Når agenten senere kjører som hostet agent i Foundry, injiserer plattformen automatisk `FOUNDRY_PROJECT_ENDPOINT`.

**4. Eksponer en LangGraph-agent over Responses-protokollen:**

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

**Nøkkeloppførsel:**

- **Samtaler**: Klienter fortsetter en samtale ved å sende med `previous_response_id` eller en `conversation` ID. Hvis grafen din er kompilert med en LangGraph checkpoint, nøkkelfester Foundry samtalestatus til sjekkpunktet (bruk en holdbar checkpoint i produksjon; `MemorySaver` er fint for lokal testing).
- **Menneske-i-løkken**: Hvis grafen din bruker LangGraph `interrupt()`, presenterer `ResponsesHostServer` den ventende avbrytelsen som en Responses `function_call` / `mcp_approval_request`-element, og klienter fortsetter med et matchende `function_call_output` / `mcp_approval_response`.
- **Distribuer til Foundry**: Bruk Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokalt, krever Docker), deretter `azd provision` og `azd deploy`. Distribusjon av hostede agenter krever **Foundry Project Manager**-rollen.

En kjørbar versjon av dette eksemplet finnes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). For full gjennomgang (Invocations-protokoll, tilpassede forespørselskjemaer og feilsøking), se [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodeeksempler 

Kodeeksempler for Microsoft Agent Framework kan finnes i dette depotet under filene `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Har du flere spørsmål om Microsoft Agent Framework?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre lærende, delta på kontortid og få svar på dine spørsmål om AI-agenter.
## Forrige leksjon

[Minne for AI-agenter](../13-agent-memory/README.md)

## Neste leksjon

[Bygge agenter for databruk (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->