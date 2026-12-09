# Udforsk Microsoft Agent Framework

![Agent Framework](../../../translated_images/da/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

Denne lektion gennemgår:

- Forståelse af Microsoft Agent Framework: Nøglefunktioner og værdi  
- Udforskning af nøglebegreberne i Microsoft Agent Framework
- Avancerede MAF-mønstre: arbejdsgange, middleware og hukommelse

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du:

- Bygger produktionsklare AI-agenter ved hjælp af Microsoft Agent Framework
- Anvender kernefunktionerne i Microsoft Agent Framework til dine agentbaserede brugsscenarier
- Bruger avancerede mønstre, herunder arbejdsgange, middleware og observerbarhed

## Kodeeksempler 

Kodeeksempler til [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) findes i dette repository i filerne `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Forståelse af Microsoft Agent Framework

![Framework Intro](../../../translated_images/da/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts samlede framework til at bygge AI-agenter. Det giver fleksibilitet til at håndtere den brede vifte af agentbaserede brugsscenarier, der ses i både produktions- og forskningsmiljøer, herunder:

- **Orkestrering af sekventielle agenter** i scenarier, hvor arbejdsgange trin for trin er nødvendige.
- **Samtidig orkestrering** i scenarier, hvor agenter skal fuldføre opgaver på samme tid.
- **Orkestrering af gruppechat** i scenarier, hvor agenter kan samarbejde om én opgave.
- **Overdragelsesorkestrering** i scenarier, hvor agenter overdrager opgaven til hinanden, efterhånden som underopgaverne fuldføres.
- **Magnetisk orkestrering** i scenarier, hvor en manager-agent opretter og ændrer en opgaveliste og koordinerer underagenterne, så opgaven fuldføres.

For at levere AI-agenter i produktion indeholder MAF også funktioner til:

- **Observerbarhed** via brug af OpenTelemetry, hvor alle AI-agentens handlinger, herunder værktøjskald, orkestreringstrin og ræsonnement, spores, og ydeevnen overvåges via Microsoft Foundry-dashboards.
- **Sikkerhed** ved at hoste agenterne direkte på Microsoft Foundry, som omfatter sikkerhedskontroller såsom rollebaseret adgang, håndtering af private data og indbygget indholdssikkerhed.
- **Robusthed** da agenttråde og arbejdsgange kan sættes på pause, genoptages og gendannes efter fejl, hvilket muliggør længerevarende processer.
- **Kontrol** da arbejdsgange med menneskelig indblanding understøttes, hvor opgaver markeres som krævende menneskelig godkendelse.

Microsoft Agent Framework fokuserer også på interoperabilitet ved at:

- **Være clouduafhængigt** - Agenter kan køre i containere, lokalt og på tværs af flere forskellige clouds.
- **Være udbyderuafhængigt** - Agenter kan oprettes via dit foretrukne SDK, herunder Azure OpenAI og OpenAI
- **Integrere åbne standarder** - Agenter kan bruge protokoller som Agent-to-Agent(A2A) og Model Context Protocol (MCP) til at finde og bruge andre agenter og værktøjer.
- **Plugins og forbindelser** - Der kan oprettes forbindelser til data- og hukommelsestjenester såsom Microsoft Fabric, SharePoint, Pinecone og Qdrant.

Lad os se på, hvordan disse funktioner anvendes i nogle af kernebegreberne i Microsoft Agent Framework.

Kør din Microsoft Agent Framework-kode lokalt, udrul den til Microsoft Foundry som en hostet agent, eller forbind den til en Foundry-promptagent. Når du bruger en promptagent, kører Foundry agentens orkestrering; når du udruller en hostet agent, styrer din kode orkestreringen, mens Foundry håndterer hosting. Se [Microsoft-agenttyper på et øjeblik i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) for at skelne dit valg af framework fra dine valg af runtime og hosting.

## Nøglebegreber i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/da/agent-components.410a06daf87b4fef.webp)

**Oprettelse af agenter**

Agenter oprettes ved at definere inferenstjenesten (LLM-udbyderen), et
sæt instruktioner, som AI-agenten skal følge, og en tildelt `name`.
Installer kursets afhængigheder, og konfigurer dit Microsoft Foundry-projekt
ved hjælp af [kursets opsætningsvejledning](../00-course-setup/README.md), før du kører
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

Se [Azure OpenAI-eksemplet fra lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) for et selvstændigt Azure OpenAI-slutpunkt.
Hvis du også bruger OpenAI, skal du angive `OPENAI_API_KEY` i dit miljø. `OpenAIChatClient`
bruger Responses API, og `OpenAIChatCompletionClient` bruger Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Angiv basis-URL'en og modellen for et Chat Completions-slutpunkt, der er kompatibelt med OpenAI.
Dette [MiniMax](https://platform.minimaxi.com/)-eksempel kræver også `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Se [A2A-eksemplet fra lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) for fjernagenter, der bruger A2A-protokollen.

**Kørsel af agenter**

Brug `agent.run()` for at få et komplet svar. Hvis du vil modtage opdateringer, efterhånden som de kommer,
skal du gennemløbe `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Hver agentkørsel kan også have indstillinger til at tilpasse parametre såsom `max_tokens`, som agenten bruger, `tools`, som agenten kan kalde, og endda selve `model`, der bruges til agenten.

Dette er nyttigt i tilfælde, hvor der kræves bestemte modeller eller værktøjer for at fuldføre en brugers opgave.

**Værktøjer**

Værktøjer kan defineres både, når agenten defineres:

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

og når agenten køres:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessioner**

Brug `agent.create_session()`, og send den samme session til hver kørsel for at bevare
samtaletilstanden på tværs af ture. En kørsel uden en session deler ikke kontekst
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

**Agentmiddleware**

Agenter interagerer med værktøjer og LLM'er for at fuldføre brugernes opgaver. I visse scenarier vil vi gerne udføre handlinger eller spore det, der sker imellem disse interaktioner. Agentmiddleware gør det muligt via:

*Funktionsmiddleware*

Denne middleware giver os mulighed for at udføre en handling mellem agenten og en funktion/et værktøj, som den skal kalde. Et eksempel på, hvornår det kan bruges, er, hvis du vil logge funktionskaldet.

I koden nedenfor afgør `next`, om den næste middleware eller selve funktionen skal kaldes.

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

*Chatmiddleware*

Denne middleware giver os mulighed for at udføre en handling eller logge den mellem agenten og forespørgslerne til LLM'en.

Den indeholder vigtige oplysninger såsom de `messages`, der sendes til AI-tjenesten.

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

Som gennemgået i lektionen `Agentic Memory` er hukommelse et vigtigt element, der gør agenten i stand til at arbejde på tværs af forskellige kontekster. MAF tilbyder flere forskellige typer hukommelse:

*Hukommelse i hukommelsen*

Dette er den hukommelse, der gemmes i sessioner under programmets kørsel.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Vedvarende meddelelser*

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

Denne hukommelse føjes til konteksten, før agenterne køres. Disse hukommelser kan gemmes i eksterne tjenester såsom mem0:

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

**Observerbarhed for agenter**

Observerbarhed er vigtig for at bygge pålidelige og vedligeholdelsesvenlige agentbaserede systemer. MAF integreres med OpenTelemetry for at levere sporing og målinger, der giver bedre observerbarhed.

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

### Arbejdsgange

MAF tilbyder arbejdsgange med foruddefinerede trin til at fuldføre en opgave, hvor AI-agenter indgår som komponenter i trinnene.

Arbejdsgange består af forskellige komponenter, der giver bedre kontrol over flowet. Arbejdsgange muliggør også **orkestrering af flere agenter** og **kontrolpunkter**, så arbejdsgangens tilstande kan gemmes.

Kernekomponenterne i en arbejdsgang er:

**Eksekutorer**

Eksekutorer modtager inputmeddelelser, udfører deres tildelte opgaver og producerer derefter en outputmeddelelse. Dette fører arbejdsgangen videre mod fuldførelsen af den overordnede opgave. Eksekutorer kan enten være AI-agenter eller brugerdefineret logik.

**Kanter**

Kanter bruges til at definere meddelelsesflowet i en arbejdsgang. De kan være:

*Direkte kanter* - Enkle forbindelser én til én mellem eksekutorer:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Betingede kanter* - Aktiveres, når en bestemt betingelse er opfyldt. Hvis hotelværelserne f.eks. ikke er ledige, kan en eksekutor foreslå andre muligheder.

*Switch-case-kanter* - Dirigerer meddelelser til forskellige eksekutorer baseret på definerede betingelser. Hvis en rejsende kunde f.eks. har prioritetsadgang, håndteres vedkommendes opgaver i en anden arbejdsgang.

*Fan-out-kanter* - Sender én meddelelse til flere mål.

*Fan-in-kanter* - Indsamler flere meddelelser fra forskellige eksekutorer og sender dem til ét mål.

**Hændelser**

For at give bedre observerbarhed af arbejdsgange tilbyder MAF indbyggede hændelser for udførelse, herunder:

- `WorkflowStartedEvent`  - Udførelsen af arbejdsgangen begynder
- `WorkflowOutputEvent` - Arbejdsgangen producerer et output
- `WorkflowErrorEvent` - Der opstår en fejl i arbejdsgangen
- `ExecutorInvokeEvent`  - Eksekutoren begynder behandlingen
- `ExecutorCompleteEvent`  - Eksekutoren afslutter behandlingen
- `RequestInfoEvent` - En anmodning sendes

## Avancerede MAF-mønstre

Afsnittene ovenfor gennemgår nøglebegreberne i Microsoft Agent Framework. Når du bygger mere komplekse agenter, er her nogle avancerede mønstre, du kan overveje:

- **Sammensætning af middleware**: Kæd flere middleware-behandlere (logning, godkendelse, hastighedsbegrænsning) sammen ved hjælp af funktions- og chatmiddleware for at styre agentens adfærd mere præcist.
- **Kontrolpunkter i arbejdsgange**: Brug hændelser fra arbejdsgange og serialisering til at gemme og genoptage langvarige agentprocesser.
- **Dynamisk valg af værktøjer**: Kombinér RAG over værktøjsbeskrivelser med MAF's værktøjsregistrering, så kun relevante værktøjer vises for hver forespørgsel.
- **Overdragelse mellem flere agenter**: Brug kanter i arbejdsgange og betinget dirigering til at orkestrere overdragelser mellem specialiserede agenter.

## Hosting af LangChain- / LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **kompatibelt med andre frameworks** — du er ikke begrænset til agenter, der er skrevet med MAF. Hvis du allerede har bygget en agent med **LangChain** eller **LangGraph**, kan du køre den som en **hostet Microsoft Foundry-agent**, så Foundry håndterer runtime, sessioner, skalering, identitet og protokolslutpunkter for dig, mens agentens logik forbliver i LangGraph.

Dette gøres med pakken `langchain_azure_ai.agents.hosting`, som eksponerer en kompileret LangGraph-graf via de samme protokoller, som hostede Foundry-agenter bruger.

**1. Installér hosting-ekstraudstyret:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ekstraudstyret `hosting` installerer Foundry-protokolbibliotekerne: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses`-slutpunkt) og `azure-ai-agentserver-invocations` (det generiske `/invocations`-slutpunkt).

**2. Vælg en hostingprotokol:**

| Protokol | Hostklasse | Slutpunkt | Bruges når |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, streaming, svarhistorik og samtaletråde — det anbefalede standardvalg for samtaleagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du har brug for en brugerdefineret JSON-struktur, et webhook-lignende slutpunkt eller ikke-samtalebaseret behandling. |

Da **Responses API er den primære API til agentbaseret udvikling i Foundry**, bør du starte med `ResponsesHostServer` til de fleste agenter.

**3. Konfigurér miljøvariabler** (`az login` først, så `DefaultAzureCredential` kan godkende):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Når agenten senere kører som en hostet agent i Foundry, indsætter platformen automatisk `FOUNDRY_PROJECT_ENDPOINT`.

**4. Eksponér en LangGraph-agent via Responses-protokollen:**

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

Kør den lokalt med `python main.py`, og send derefter en Responses-anmodning til `http://localhost:8088/responses`.

**Vigtig adfærd:**

- **Samtaler**: Klienter fortsætter en samtale ved at sende `previous_response_id` eller et `conversation`-ID. Hvis din graf er kompileret med en LangGraph-checkpointer, knytter Foundry samtaletilstanden til kontrolpunktet (brug en vedvarende checkpointer i produktion; `MemorySaver` er fint til lokal test).
- **Menneskelig indblanding**: Hvis din graf bruger LangGraph `interrupt()`, viser `ResponsesHostServer` den afventende afbrydelse som et Responses `function_call` / `mcp_approval_request`-element, og klienter genoptager med et tilsvarende `function_call_output` / `mcp_approval_response`.
- **Udrulning til Foundry**: Dette lokale `ResponsesHostServer`-eksempel er ikke i sig selv en skabelon til Foundry-udrulning. Følg den aktuelle [hurtigstart til hostede agenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) for en faktisk udrulning, vælg dens LangChain/LangGraph-forløb, og brug det vedligeholdte [Foundry-eksempel på en hostet agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Udrulning kræver rollen **Foundry Project Manager** og yderligere projektforudsætninger; gennemgå skabelonen, før du klargør ressourcer.

En version af dette eksempel, der kan køres lokalt, findes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Se [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) for en komplet gennemgang af hosting af LangGraph, herunder Invocations-protokollen, brugerdefinerede anmodningsskemaer og fejlfinding.

## Kodeeksempler 

Kodeeksempler til Microsoft Agent Framework findes i dette repository under filerne `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Har du flere spørgsmål om Microsoft Agent Framework?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der er i gang med at lære, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.
## Forrige lektion

[Hukommelse til AI-agenter](../13-agent-memory/README.md)

## Næste lektion

[Opbygning af agenter, der kan bruge computere (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->