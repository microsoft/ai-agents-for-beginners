# Undersøgelse af Microsoft Agent Framework

![Agent Framework](../../../translated_images/da/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

Denne lektion vil dække:

- Forstå Microsoft Agent Framework: Nøglefunktioner og værdi  
- Undersøgelse af nøglebegreber i Microsoft Agent Framework
- Avancerede MAF-mønstre: Workflows, middleware og hukommelse

## Læringsmål

Efter at have gennemført denne lektion ved du, hvordan du:

- Bygger produktionsklare AI-agenter ved hjælp af Microsoft Agent Framework
- Anvender kernefunktionerne i Microsoft Agent Framework på dine agentrelaterede anvendelsestilfælde
- Bruger avancerede mønstre inklusive workflows, middleware og observerbarhed

## Kodeeksempler 

Kodeeksempler for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) kan findes i dette repository under filerne `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Forståelse af Microsoft Agent Framework

![Framework Intro](../../../translated_images/da/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts samlede framework til at bygge AI-agenter. Det tilbyder fleksibilitet til at imødekomme den brede vifte af agentrelaterede anvendelser, der ses i både produktions- og forskningsmiljøer, herunder:

- **Sekventiel agentorkestrering** i scenarier hvor trin-for-trin workflows er nødvendige.
- **Samtidig orkestrering** i scenarier hvor agenter skal fuldføre opgaver samtidigt.
- **Gruppechat orkestrering** i scenarier hvor agenter kan samarbejde om én opgave.
- **Overdragelsesorkestrering** i scenarier hvor agenter afleverer opgaven til hinanden, efterhånden som underopgaverne bliver fuldført.
- **Magnetisk orkestrering** i scenarier hvor en lederagent skaber og ændrer en opgaveliste og håndterer koordineringen af underagenter til at fuldføre opgaven.

For at levere AI-agenter i produktion har MAF også inkluderet funktioner til:

- **Observerbarhed** gennem brug af OpenTelemetry, hvor hver handling fra AI-agenten inklusive værktøjsindkaldelse, orkestreringstrin, ræsonnement og ydelsesovervågning gennem Microsoft Foundry dashboards.
- **Sikkerhed** ved at hoste agenter nativt på Microsoft Foundry, som inkluderer sikkerhedskontroller såsom rollebaseret adgang, privat databehandling og indbygget indholdssikkerhed.
- **Holdbarhed** da agenttråde og workflows kan pause, genoptage og gendanne fra fejl, hvilket muliggør længere kørende processer.
- **Kontrol** da human-in-the-loop workflows understøttes, hvor opgaver markeres som krævende menneskelig godkendelse.

Microsoft Agent Framework fokuserer også på at være interoperabel ved at:

- **Være cloud-agnostisk** - Agenter kan køre i containere, on-premises og på tværs af flere forskellige clouds.
- **Være leverandøruafhængig** - Agenter kan oprettes gennem dit foretrukne SDK, inklusiv Azure OpenAI og OpenAI
- **Integrere åbne standarder** - Agenter kan bruge protokoller som Agent-til-Agent (A2A) og Model Context Protocol (MCP) til at opdage og bruge andre agenter og værktøjer.
- **Plugins og connectorer** - Forbindelser kan laves til data- og hukommelsestjenester som Microsoft Fabric, SharePoint, Pinecone og Qdrant.

Lad os se på, hvordan disse funktioner anvendes på nogle af kernebegreberne i Microsoft Agent Framework.

Kør din Microsoft Agent Framework-kode lokalt, deployér den til Microsoft Foundry som en hostet agent, eller forbind den til en Foundry prompt-agent. Ved at bruge en prompt-agent kører Foundry den agents orkestrering; ved at deployere en hostet agent ejer din kode orkestreringen, mens Foundry håndterer hosting. Gennemgå [Microsoft agent typer på et øjeblik i Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agenttyper-på-et-øjeblik) for at skelne dit frameworkvalg fra dine runtime- og hostingvalg.

## Nøglebegreber i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/da/agent-components.410a06daf87b4fef.webp)

**Oprettelse af agenter**

Agentoprettelse sker ved at definere inferencetjenesten (LLM-udbyder), et
sæt instruktioner, som AI-agenten skal følge, og et tildelt `name`.
Installer kursusafhængighederne og konfigurer dit Microsoft Foundry-projekt
ved hjælp af [kursusopsætningsguiden](../00-course-setup/README.md) inden du kører
disse eksempler.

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

For et standalone Azure OpenAI-endpoint, se [Lektion 2 Azure OpenAI-eksempel](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Hvis du også bruger OpenAI, sæt `OPENAI_API_KEY` i dit miljø. `OpenAIChatClient`
bruger Responses API'en og `OpenAIChatCompletionClient` bruger Chat Completions API'en.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

For et OpenAI-kompatibelt Chat Completions-endpoint, angiv dets base-URL og model.
Dette [MiniMax](https://platform.minimaxi.com/) eksempel kræver også `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For fjerne agenter, der bruger A2A-protokollen, se [Lektion 11 A2A-eksempel](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Kørsel af agenter**

Brug `agent.run()` for et komplet svar. For at modtage opdateringer efterhånden som de kommer,
iterér over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Hver agenekørsel kan også have muligheder for at tilpasse parametre som `max_tokens`, der bruges af agenten, `tools`, som agenten kan kalde, og endda selve `model`, der bruges af agenten.

Dette er nyttigt i tilfælde, hvor specifikke modeller eller værktøjer kræves for at fuldføre en brugers opgave.

**Værktøjer**

Værktøjer kan defineres både ved oprettelse af agenten:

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

og også ved kørsel af agenten:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent-sessioner**

Brug `agent.create_session()` og aflever den samme session til hver kørsel for at bevare
samtalestatus på tværs af omgange. En kørsel uden session deler ikke kontekst
med en senere kørsel.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan derefter serialisere sessionen for at gemme den til senere brug:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent-middleware**

Agenter interagerer med værktøjer og LLM'er for at fuldføre brugerens opgaver. I visse scenarier ønsker vi at udføre eller registrere noget midt i disse interaktioner. Agent-middleware gør det muligt gennem:

*Funktionsmiddleware*

Denne middleware tillader os at udføre en handling mellem agenten og en funktion/værktøj, som den vil kalde. Et eksempel på brug er, når man ønsker at logge funktionskaldet.

I koden nedenfor definerer `next` om den næste middleware eller den faktiske funktion skal kaldes.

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

*Chat Middleware*

Denne middleware tillader os at udføre eller logge en handling mellem agenten og anmodningerne til LLM'en.

Dette indeholder vigtige oplysninger såsom `messages`, som sendes til AI-tjenesten.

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

**Agenthukommelse**

Som dækket i `Agentic Memory` lektionen, er hukommelse et vigtigt element for at gøre agenten i stand til at operere over forskellige kontekster. MAF tilbyder flere forskellige typer hukommelser:

*In-Memory Storage*

Dette er hukommelsen, der lagres i sessioner under applikationens runtime.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Vedvarende beskeder*

Denne hukommelse bruges til at gemme samtalehistorik på tværs af forskellige sessioner. Den defineres ved hjælp af `chat_message_store_factory` :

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

*Dynamisk hukommelse*

Denne hukommelse tilføjes konteksten, før agenter køres. Disse hukommelser kan lagres i eksterne tjenester som mem0:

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

**Agent-observerbarhed**

Observerbarhed er vigtigt for at bygge pålidelige og vedligeholdbare agentbaserede systemer. MAF integreres med OpenTelemetry for at levere tracing og målinger for bedre observerbarhed.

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

### Workflows

MAF tilbyder workflows, som er prædefinerede trin til at fuldføre en opgave og inkluderer AI-agenter som komponenter i disse trin.

Workflows består af forskellige komponenter, der tillader bedre kontrolflow. Workflows muliggør også **multi-agent orkestrering** og **checkpointing** for at gemme workflow-tilstande.

Kernekomponenterne i et workflow er:

**Udførere**

Udførere modtager inputbeskeder, udfører deres tildelte opgaver og producerer derefter en outputbesked. Dette bevæger workflowet frem mod at fuldføre den større opgave. Udførere kan være enten AI-agent eller brugerdefineret logik.

**Kanter**

Kanter bruges til at definere flowet af beskeder i et workflow. Disse kan være:

*Direkte kanter* - Simple én-til-én forbindelse mellem udførere:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Betingede kanter* - Aktiveres efter at en bestemt betingelse er opfyldt. For eksempel når hotelværelser ikke er tilgængelige, kan en udfører foreslå andre muligheder.

*Switch-case kanter* - Leder beskeder til forskellige udførere baseret på definerede betingelser. For eksempel, hvis en rejsekunde har prioriteret adgang, vil deres opgaver blive håndteret gennem et andet workflow.

*Fan-out kanter* - Sender én besked til flere mål.

*Fan-in kanter* - Samler flere beskeder fra forskellige udførere og sender til ét mål.

**Begivenheder**

For at skabe bedre observerbarhed i workflows tilbyder MAF indbyggede begivenheder for eksekvering, herunder:

- `WorkflowStartedEvent`  - Workflow-eksekvering begynder
- `WorkflowOutputEvent` - Workflow producerer et output
- `WorkflowErrorEvent` - Workflow møder en fejl
- `ExecutorInvokeEvent`  - Udfører starter behandling
- `ExecutorCompleteEvent`  -  Udfører færdiggør behandling
- `RequestInfoEvent` - En forespørgsel afgives

## Avancerede MAF-mønstre

Sektionerne ovenfor dækker nøglebegreberne i Microsoft Agent Framework. Når du bygger mere komplekse agenter, er her nogle avancerede mønstre at overveje:

- **Middleware-sammensætning**: Kæd flere middleware-håndteringer (logning, godkendelse, hastighedsbegrænsning) ved hjælp af funktions- og chatmiddleware for finmasket kontrol over agentadfærd.
- **Workflow checkpointing**: Brug workflow-begivenheder og serialisering til at gemme og genoptage langvarige agentprocesser.
- **Dynamisk værktøjsvalg**: Kombiner RAG over værktøjsbeskrivelser med MAF's værktøjsregistrering for kun at præsentere relevante værktøjer pr. forespørgsel.
- **Multi-agent overdragelse**: Brug workflow-kanter og betinget routing til at orkestrere overdragelser mellem specialiserede agenter.

## Hosting af LangChain / LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **framework-interoperabelt** — du er ikke begrænset til agenter skrevet med MAF. Hvis du allerede har en agent bygget med **LangChain** eller **LangGraph**, kan du køre den som en **Microsoft Foundry-hostet agent**, så Foundry administrerer runtime, sessioner, skalering, identitet og protokolendpoints for dig, mens din agentlogik forbliver i LangGraph.

Dette sker med `langchain_azure_ai.agents.hosting` pakken, som eksponerer en kompileret LangGraph-graf over de samme protokoller, som Foundry-hostede agenter bruger.

**1. Installer hosting-udvidelsen:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` udvidelsen installerer Foundry-protokollibraries: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses` endpoint) og `azure-ai-agentserver-invocations` (det generiske `/invocations` endpoint).

**2. Vælg en hosting-protokol:**

| Protokol | Hostklasse | Endpoint | Brug når |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, streaming, respons-historik og samtaletråding — den anbefalede standard for konverserende agenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du har brug for et brugerdefineret JSON-format, et webhook-style endpoint eller ikke-konverserende behandling. |

Da **Responses API er den primære API for agentstiludvikling i Foundry**, start med `ResponsesHostServer` for de fleste agenter.

**3. Konfigurer miljøvariabler** (`az login` først, så `DefaultAzureCredential` kan godkende):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Når agenten senere kører som hostet agent i Foundry, indsætter platformen automatisk `FOUNDRY_PROJECT_ENDPOINT`.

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

Kør den lokalt med `python main.py`, og send så en Responses-forespørgsel til `http://localhost:8088/responses`.

**Nøgleadfærd:**

- **Samtaler**: Klienter fortsætter en samtale ved at sende `previous_response_id` eller et `conversation`-ID. Hvis din graf er kompileret med en LangGraph-checkpointer, nøgleordner Foundry samtalestatus til checkpointet (brug en holdbar checkpointer i produktion; `MemorySaver` er fint til lokal test).
- **Human-in-the-loop**: Hvis din graf bruger LangGraph `interrupt()`, fremviser `ResponsesHostServer` den afventende afbrydelse som et Responses `function_call` / `mcp_approval_request` element, og klienter genoptager med et matchende `function_call_output` / `mcp_approval_response`.
- **Deploy til Foundry**: Brug Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokalt, kræver Docker), derefter `azd provision` og `azd deploy`. Hosting af hostet-agent kræver **Foundry Project Manager**-rollen.

En kørbar version af dette eksempel findes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). For den fulde gennemgang (Invocations-protokol, brugerdefinerede anmodningsskemaer og fejlfinding), se [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodeeksempler 

Kodeeksempler til Microsoft Agent Framework kan findes i dette lager under `xx-python-agent-framework` og `xx-dotnet-agent-framework` filer.

## Har du flere spørgsmål om Microsoft Agent Framework?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre elever, deltage i kontortimer og få svar på dine spørgsmål om AI Agents.
## Forrige lektion

[Hukommelse for AI Agents](../13-agent-memory/README.md)

## Næste lektion

[Opbygning af Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->