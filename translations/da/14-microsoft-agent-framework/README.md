# Udforskning af Microsoft Agent Framework

![Agent Framework](../../../translated_images/da/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

Denne lektion dækker:

- Forståelse af Microsoft Agent Framework: Vigtige funktioner og værdi  
- Udforskning af de vigtigste koncepter i Microsoft Agent Framework
- Avancerede MAF-mønstre: workflows, middleware og hukommelse

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du:

- Bygger produktionsklare AI-agenter med Microsoft Agent Framework
- Anvender kernefunktionerne i Microsoft Agent Framework til dine agentbaserede anvendelsestilfælde
- Bruger avancerede mønstre, herunder workflows, middleware og observerbarhed

## Kodeeksempler 

Kodeeksempler til [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) findes i dette repository under filerne `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Forståelse af Microsoft Agent Framework

![Framework Intro](../../../translated_images/da/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) er Microsofts samlede framework til opbygning af AI-agenter. Det giver fleksibilitet til at håndtere den brede vifte af agentbaserede anvendelsestilfælde, der findes i både produktions- og forskningsmiljøer, herunder:

- **Sekventiel agentorkestrering** i scenarier, hvor der er brug for workflows trin for trin.
- **Samtidig orkestrering** i scenarier, hvor agenter skal udføre opgaver på samme tid.
- **Gruppechatorkestrering** i scenarier, hvor agenter kan samarbejde om én opgave.
- **Overdragelsesorkestrering** i scenarier, hvor agenter overdrager opgaven til hinanden, efterhånden som delopgaverne bliver færdige.
- **Magnetisk orkestrering** i scenarier, hvor en manageragent opretter og ændrer en opgaveliste og koordinerer underagenter, så opgaven bliver fuldført.

For at kunne levere AI-agenter i produktion indeholder MAF også funktioner til:

- **Observerbarhed** gennem brug af OpenTelemetry, hvor hver handling, som AI-agenten udfører, spores, herunder værktøjskald, orkestreringstrin og ræsonneringsforløb, og hvor ydeevnen overvåges via Microsoft Foundry-dashboards.
- **Sikkerhed** ved at være agenter hostet direkte på Microsoft Foundry, som omfatter sikkerhedskontroller såsom rollebaseret adgang, håndtering af private data og indbygget indholdssikkerhed.
- **Robusthed** da agenttråde og workflows kan sættes på pause, genoptages og gendannes efter fejl, hvilket muliggør processer med længere køretid.
- **Kontrol** da workflows med menneskelig indblanding understøttes, hvor opgaver markeres som krævende menneskelig godkendelse.

Microsoft Agent Framework fokuserer også på interoperabilitet ved at:

- **Være clouduafhængigt** - Agenter kan køre i containere, lokalt og på tværs af flere forskellige clouds.
- **Være udbyderuafhængigt** - Agenter kan oprettes via dit foretrukne SDK, herunder Azure OpenAI og OpenAI
- **Integrere åbne standarder** - Agenter kan bruge protokoller såsom Agent-to-Agent(A2A) og Model Context Protocol (MCP) til at finde og bruge andre agenter og værktøjer.
- **Plugins og connectors** - Der kan oprettes forbindelser til data- og hukommelsestjenester såsom Microsoft Fabric, SharePoint, Pinecone og Qdrant.

Lad os se på, hvordan disse funktioner anvendes på nogle af kernekoncepterne i Microsoft Agent Framework.

Kør din Microsoft Agent Framework-kode lokalt, udrul den til Microsoft Foundry som en hostet agent, eller tilslut den til en Foundry-promptagent. Når du bruger en promptagent, står Foundry for agentens orkestrering; når du udruller en hostet agent, styrer din kode orkestreringen, mens Foundry står for hosting. Se [Microsofts agenttyper på et øjeblik i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) for at skelne dit valg af framework fra dine valg af runtime og hosting.

## Vigtige koncepter i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/da/agent-components.410a06daf87b4fef.webp)

**Oprettelse af agenter**

Agenter oprettes ved at definere inferenstjenesten (LLM-udbyderen), et
sæt instruktioner, som AI-agenten skal følge, og en tildelt `name`.
Installer kursusafhængighederne, og konfigurer dit Microsoft Foundry-projekt
ved hjælp af [kursusvejledningen til opsætning](../00-course-setup/README.md), før du kører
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

Agent Framework indeholder også to OpenAI-klienter. Forskellen på dem er, hvilket
API de kalder:

• **`OpenAIChatClient`**: Bruger Responses API, det nyere API, som dette kursus anvender til agenter og værktøjer.

• **`OpenAIChatCompletionClient`**: Bruger Chat Completions API, det ældre API, hvor man "sender beskeder og får en besked tilbage", som mange eksisterende apps stadig bruger.

I dette kursus opretter begge klienter forbindelse til en modeludrulning i Microsoft Foundry. Du angiver
`azure_endpoint` og `credential` for dem ved hjælp af værdierne `AZURE_OPENAI_ENDPOINT` og
`AZURE_OPENAI_DEPLOYMENT` fra [kursusvejledningen til opsætning](../00-course-setup/README.md):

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

Hvis du er usikker på, hvilken du skal vælge, så vælg `OpenAIChatClient`. Værdien `model` er
navnet på din Foundry-udrulning, så den følger
[Foundrys tidsplan for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
snarere end OpenAIs.

For et OpenAI-kompatibelt Chat Completions-slutpunkt skal du angive dets basis-URL og model.
Dette eksempel med [MiniMax](https://platform.minimaxi.com/) kræver også `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Se [A2A-eksemplet fra lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) for fjernagenter, der bruger A2A-protokollen.

**Kørsel af agenter**

Brug `agent.run()` til at få et komplet svar. Hvis du vil modtage opdateringer, efterhånden som de kommer,
skal du iterere over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Hver agentkørsel kan også have indstillinger, der tilpasser parametre såsom `max_tokens`, som agenten bruger, `tools`, som agenten kan kalde, og endda selve `model`, der bruges til agenten.

Dette er nyttigt i tilfælde, hvor bestemte modeller eller værktøjer er nødvendige for at fuldføre en brugers opgave.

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

og også, når agenten køres:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessioner**

Brug `agent.create_session()`, og angiv den samme session ved hver kørsel for at bevare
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

**Agent-middleware**

Agenter interagerer med værktøjer og LLM'er for at fuldføre brugernes opgaver. I visse scenarier vil vi gerne udføre eller spore handlinger mellem disse interaktioner. Agent-middleware gør dette muligt gennem:

*Funktions-middleware*

Denne middleware gør det muligt at udføre en handling mellem agenten og en funktion/et værktøj, som den kalder. Den kan for eksempel bruges, hvis du vil logge et funktionskald.

I koden nedenfor definerer `next`, om den næste middleware eller selve funktionen skal kaldes.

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

*Chat-middleware*

Denne middleware gør det muligt at udføre eller logge en handling mellem agenten og anmodningerne til LLM'en.

Dette indeholder vigtige oplysninger, såsom de `messages`, der sendes til AI-tjenesten.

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

**Agenthukommelse**

I [lektionen om agenthukommelse](../13-agent-memory/README.md) så du, hvorfor hukommelse er vigtig:
den gør det muligt for en agent at huske, hvad du har fortalt den, så du ikke behøver at gentage dig selv.
Microsoft Agent Framework giver dig tre byggesten til hukommelse, og hver enkelt
bygger videre på den foregående. Du behøver ikke bruge alle tre på én gang. Start med sessioner, og
tilføj de andre, når din agent har brug for dem.

*Korttidshukommelse med sessioner*

En **session** indeholder historikken for én samtale. Tænk på den som en notesblok, agenten
bruger, mens I taler. Du mødte sessioner i afsnittet Agentsessioner ovenfor:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Der er ikke noget ekstra, du skal konfigurere. Agent Framework gemmer beskederne i sessionen
for dig ved hjælp af en indbygget **historikudbyder** (en komponent, der indlæser og gemmer beskeder),
som hedder `InMemoryHistoryProvider`. Denne notesblok findes kun, mens dit program kører.

*Gem en samtale til senere*

Hvis du vil fortsætte en samtale, efter at din app er genstartet, skal du gemme sessionen og indlæse den igen.
`to_dict()` omdanner sessionen, herunder dens historik, til almindelige data, som du kan gemme som JSON:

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

Agenten kan svare "Lissabon", fordi den gendannede session stadig indeholder de tidligere
beskeder. En rigtig app ville normalt gemme én session pr. bruger i en database i stedet
for i en lokal fil.

*Langtidshukommelse med kontekstprovidere*

Nogle gange bør en agent huske en oplysning på tværs af *forskellige* samtaler, f.eks. en
rejsendes foretrukne sæde. En **kontekstprovider** håndterer dette. Det er en lille klasse med
to hooks, som Agent Framework kalder ved hver kørsel:

• **`before_run`**: Kører, før modellen kaldes. Brug den til at tilføje det, agenten skal huske, f.eks. "Denne rejsende foretrækker et vinduessæde".

• **`after_run`**: Kører, efter at modellen har svaret. Brug den til at finde nye oplysninger, der er værd at gemme.

Her er en lille provider, der husker én type præference:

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

For at bruge den skal du angive provideren til `as_agent()` sammen med den samme `client`, som du oprettede i
starten af denne lektion:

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

Den anden kørsel starter en ny session, så den kan ikke se den første samtale. Agenten
foreslår stadig et vinduessæde, fordi `before_run` føjede den gemte præference
til instruktionerne. Sessioner fungerer også stadig som før: Agent Framework tilføjer automatisk sin
indbyggede historikprovider, medmindre du angiver din egen.

Dette eksempel gemmer præferencer i hukommelsen for alle brugere, hvilket er fint til læring.
I en rigtig app ville du gemme dem pr. bruger i en database. Færdige hukommelsestjenester kan tilsluttes
på samme måde. For eksempel giver den valgfrie pakke `agent-framework-mem0` (en forhåndsudgivelse
på det tidspunkt, hvor dette skrives) `Mem0ContextProvider`, som gemmer minder i
[Mem0](../13-agent-memory/README.md#mem0).

**Observerbarhed for agenter**

Observerbarhed er vigtig for at opbygge pålidelige og vedligeholdelsesvenlige agentbaserede systemer. MAF integreres med OpenTelemetry for at levere sporing og målinger, der giver bedre observerbarhed.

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

MAF tilbyder workflows med foruddefinerede trin til at fuldføre en opgave, hvor AI-agenter indgår som komponenter i disse trin.

Workflows består af forskellige komponenter, der giver bedre kontrol over flowet. Workflows muliggør også **orkestrering af flere agenter** og **kontrolpunkter** til at gemme workflowtilstande.

Kernekomponenterne i et workflow er:

**Executors**

Executors modtager inputbeskeder, udfører de tildelte opgaver og producerer derefter en outputbesked. Dette fører workflowet videre mod fuldførelsen af den overordnede opgave. Executors kan enten være AI-agenter eller brugerdefineret logik.

**Kanter**

Kanter bruges til at definere beskedflowet i et workflow. Disse kan være:

*Direkte kanter* - Enkle forbindelser én til én mellem executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Betingede kanter* - Aktiveres, når en bestemt betingelse er opfyldt. Hvis hotelværelser f.eks. ikke er ledige, kan en executor foreslå andre muligheder.

*Switch-case-kanter* - Dirigerer beskeder til forskellige executors baseret på definerede betingelser. Hvis en rejsekunde f.eks. har prioriteret adgang, håndteres kundens opgaver via et andet workflow.

*Fan-out-kanter* - Sender én besked til flere mål.

*Fan-in-kanter* - Indsamler flere beskeder fra forskellige executors og sender dem til ét mål.

**Hændelser**

Tjek `event.type` på hver `WorkflowEvent` for at se, hvad der skete:

- `started` - Workflowkørslen begynder
- `output` - Workflowet producerer et output i `event.data`
- `failed` - Workflowet afsluttes med en fejl
- `executor_invoked` - En executor begynder behandlingen
- `executor_completed` - En executor afslutter behandlingen
- `request_info` - En executor anmoder om input. Brug `event.request_id` til at sende svaret.

## Avancerede MAF-mønstre

Afsnittene ovenfor gennemgår de vigtigste koncepter i Microsoft Agent Framework. Når du bygger mere komplekse agenter, kan du overveje følgende avancerede mønstre:

- **Sammensætning af middleware**: Kæd flere middleware-handlere sammen (logning, godkendelse, hastighedsbegrænsning) ved hjælp af funktions- og chat-middleware for at få præcis kontrol over agentens adfærd.
- **Kontrolpunkter i workflows**: Brug workflowhændelser og serialisering til at gemme og genoptage langvarige agentprocesser.
- **Dynamisk værktøjsvalg**: Kombiner RAG over værktøjsbeskrivelser med MAF's værktøjsregistrering for kun at vise relevante værktøjer for hver forespørgsel.
- **Overdragelse mellem flere agenter**: Brug workflowkanter og betinget routing til at orkestrere overdragelser mellem specialiserede agenter.

## Hosting af LangChain-/LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework er **framework-interoperabelt** — du er ikke begrænset til agenter, der er skrevet med MAF. Hvis du allerede har en agent, der er bygget med **LangChain** eller **LangGraph**, kan du køre den som en **Microsoft Foundry-hostet agent**, så Foundry administrerer runtime, sessioner, skalering, identitet og protokolendpoints for dig, mens din agentlogik forbliver i LangGraph.

Dette gøres med pakken `langchain_azure_ai.agents.hosting`, der eksponerer en kompileret LangGraph-graf via de samme protokoller, som Foundry-hostede agenter bruger.

**1. Installer hosting-ekstraudstyret:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ekstraudstyret `hosting` installerer Foundry-protokolbibliotekerne: `azure-ai-agentserver-responses` (det OpenAI-kompatible `/responses`-endpoint) og `azure-ai-agentserver-invocations` (det generiske `/invocations`-endpoint).

**2. Vælg en hostingprotokol:**

| Protokol | Værtsklasse | Endpoint | Bruges når |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du ønsker OpenAI-kompatibel chat, streaming, svarhistorik og samtaletråde — det anbefalede standardvalg for samtaleagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du har brug for en brugerdefineret JSON-struktur, et webhook-lignende endpoint eller ikke-samtalebaseret behandling. |

Da **Responses API er den primære API til agentbaseret udvikling i Foundry**, skal du starte med `ResponsesHostServer` til de fleste agenter.

**3. Konfigurer miljøvariabler** (`az login` først, så `DefaultAzureCredential` kan godkende):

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

- **Samtaler**: Klienter fortsætter en samtale ved at angive `previous_response_id` eller et `conversation`-ID. Hvis din graf er kompileret med en LangGraph-checkpointer, knytter Foundry samtaletilstanden til checkpointet (brug en vedvarende checkpointer i produktion; `MemorySaver` er fint til lokal test).
- **Menneske i løkken**: Hvis din graf bruger LangGraph `interrupt()`, eksponerer `ResponsesHostServer` den afventende afbrydelse som et Responses `function_call` / `mcp_approval_request`-element, og klienter genoptager med et tilsvarende `function_call_output` / `mcp_approval_response`.
- **Udrul til Foundry**: Dette lokale eksempel med `ResponsesHostServer` er ikke i sig selv en Foundry-udrulningsskabelon. Følg den aktuelle [hurtigstart til hostede agenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) for en egentlig udrulning, vælg stien til LangChain/LangGraph, og brug det vedligeholdte [eksempel på en Foundry-hostet agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Udrulning kræver rollen **Foundry Project Manager** og yderligere projektforudsætninger; gennemgå skabelonen, før du klargør ressourcer.

En version af dette eksempel, der kan køres lokalt, findes i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Se [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) for en komplet gennemgang af hosting af LangGraph, herunder Invocations-protokollen, brugerdefinerede anmodningsskemaer og fejlfinding.

## Kodeeksempler 

Kodeeksempler til Microsoft Agent Framework findes i dette repository under filerne `xx-python-agent-framework` og `xx-dotnet-agent-framework`.

## Har du flere spørgsmål om Microsoft Agent Framework?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der lærer, deltage i åbne træffetider og få svar på dine spørgsmål om AI-agenter.
## Forrige lektion

[Hukommelse til AI-agenter](../13-agent-memory/README.md)

## Næste lektion

[Opbygning af computerbrugsagenter (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->