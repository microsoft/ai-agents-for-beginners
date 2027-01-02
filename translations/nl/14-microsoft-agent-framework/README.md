# Microsoft Agent Framework verkennen

![Agent Framework](../../../translated_images/nl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Inleiding

In deze les behandelen we:

- Inzicht in Microsoft Agent Framework: belangrijkste functies en waarde  
- De belangrijkste concepten van Microsoft Agent Framework verkennen
- Geavanceerde MAF-patronen: workflows, middleware en geheugen

## Leerdoelen

Na afloop van deze les weet je hoe je:

- Productierijpe AI-agents bouwt met Microsoft Agent Framework
- De kernfuncties van Microsoft Agent Framework toepast op je agentische gebruiksscenario's
- Geavanceerde patronen gebruikt, waaronder workflows, middleware en observeerbaarheid

## Codevoorbeelden 

Codevoorbeelden voor [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) vind je in deze repository onder de bestanden `xx-python-agent-framework` en `xx-dotnet-agent-framework`.

## Inzicht in Microsoft Agent Framework

![Framework Intro](../../../translated_images/nl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) is het uniforme framework van Microsoft voor het bouwen van AI-agents. Het biedt de flexibiliteit om uiteenlopende agentische gebruiksscenario's aan te pakken, zowel in productie- als onderzoeksomgevingen, waaronder:

- **Orchestratie van opeenvolgende agents** in scenario's waarin stapsgewijze workflows nodig zijn.
- **Gelijktijdige orchestratie** in scenario's waarin agents taken tegelijkertijd moeten voltooien.
- **Orchestratie via groepschat** in scenario's waarin agents kunnen samenwerken aan één taak.
- **Overdrachtsorchestratie** in scenario's waarin agents de taak aan elkaar overdragen zodra de subtaken zijn voltooid.
- **Magnetische orchestratie** in scenario's waarin een manageragent een takenlijst maakt en wijzigt en de coördinatie van subagents verzorgt om de taak te voltooien.

Om AI-agents in productie te leveren, bevat MAF ook functies voor:

- **Observeerbaarheid** door het gebruik van OpenTelemetry, waarbij elke actie van de AI-agent wordt bijgehouden, inclusief het aanroepen van tools, orchestratiestappen, redeneerprocessen en prestatiebewaking via Microsoft Foundry-dashboards.
- **Beveiliging** door agents native te hosten op Microsoft Foundry, dat beveiligingsmaatregelen biedt zoals op rollen gebaseerde toegang, verwerking van privégegevens en ingebouwde inhoudsveiligheid.
- **Duurzaamheid**, omdat agentthreads en workflows kunnen worden gepauzeerd, hervat en hersteld na fouten, waardoor processen langer kunnen doorlopen.
- **Controle**, omdat workflows met een mens in de lus worden ondersteund, waarbij taken worden gemarkeerd als taken die menselijke goedkeuring vereisen.

Microsoft Agent Framework richt zich ook op interoperabiliteit door:

- **Cloudonafhankelijk te zijn** - Agents kunnen worden uitgevoerd in containers, on-premises en in meerdere verschillende clouds.
- **Provideronafhankelijk te zijn** - Agents kunnen worden gemaakt met de SDK van je voorkeur, waaronder Azure OpenAI en OpenAI
- **Open standaarden te integreren** - Agents kunnen protocollen zoals Agent-to-Agent(A2A) en Model Context Protocol (MCP) gebruiken om andere agents en tools te vinden en te gebruiken.
- **Plug-ins en connectors** - Er kunnen verbindingen worden gemaakt met gegevens- en geheugendiensten zoals Microsoft Fabric, SharePoint, Pinecone en Qdrant.

Laten we bekijken hoe deze functies worden toegepast op enkele kernconcepten van Microsoft Agent Framework.

Voer je Microsoft Agent Framework-code lokaal uit, implementeer deze als een gehoste agent op Microsoft Foundry of verbind deze met een Foundry-promptagent. Met een promptagent voert Foundry de orchestratie van die agent uit; als je een gehoste agent implementeert, beheert je code de orchestratie en verzorgt Foundry de hosting. Bekijk [Microsoft-agenttypen in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) om je frameworkkeuze te onderscheiden van je runtime- en hostingkeuzes.

## Kernconcepten van Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/nl/agent-components.410a06daf87b4fef.webp)

**Agents maken**

Een agent maak je door de inferentieservice (LLM-provider) te definiëren, een
set instructies op te geven die de AI-agent moet volgen en een `name` toe te wijzen.
Installeer de cursusafhankelijkheden en configureer je Microsoft Foundry-project
met behulp van de [installatiehandleiding van de cursus](../00-course-setup/README.md) voordat je
deze voorbeelden uitvoert.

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

Zie voor een zelfstandig Azure OpenAI-eindpunt het [Azure OpenAI-voorbeeld bij les 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework bevat ook twee OpenAI-clients. Het verschil tussen beide is welke
API ze aanroepen:

• **`OpenAIChatClient`**: Gebruikt de Responses API, de nieuwere API die deze cursus gebruikt voor agents en tools.

• **`OpenAIChatCompletionClient`**: Gebruikt de Chat Completions API, de oudere API waarbij je 'berichten verstuurt en een bericht terugkrijgt', die veel bestaande apps nog gebruiken.

In deze cursus maken beide clients verbinding met een modelimplementatie in Microsoft Foundry. Je geeft ze
`azure_endpoint` en `credential` mee, met de waarden `AZURE_OPENAI_ENDPOINT` en
`AZURE_OPENAI_DEPLOYMENT` uit de [installatiehandleiding van de cursus](../00-course-setup/README.md):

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

Als je niet zeker weet welke je moet kiezen, kies dan `OpenAIChatClient`. De waarde `model` is de
naam van je Foundry-implementatie, dus deze volgt het
[uitfaseringsschema voor Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
en niet dat van OpenAI.

Geef voor een OpenAI-compatibel Chat Completions-eindpunt de basis-URL en het model op.
Voor dit [MiniMax](https://platform.minimaxi.com/)-voorbeeld is ook `MINIMAX_API_KEY` vereist.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Zie voor externe agents die het A2A-protocol gebruiken het [A2A-voorbeeld bij les 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agents uitvoeren**

Gebruik `agent.run()` voor een volledig antwoord. Als je updates wilt ontvangen zodra ze binnenkomen,
herhaal je de items in `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Elke agentuitvoering kan ook opties hebben om parameters aan te passen, zoals de `max_tokens` die de agent gebruikt, de `tools` die deze agent mag aanroepen en zelfs de `model` die voor de agent zelf wordt gebruikt.

Dit is handig wanneer specifieke modellen of tools nodig zijn om de taak van een gebruiker te voltooien.

**Tools**

Tools kunnen worden gedefinieerd bij het definiëren van de agent:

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

maar ook bij het uitvoeren van de agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessies**

Gebruik `agent.create_session()` en geef dezelfde sessie mee aan elke uitvoering om de
gespreksstatus tussen beurten te behouden. Een uitvoering zonder sessie deelt geen context
met een latere uitvoering.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Je kunt de sessie vervolgens serialiseren om deze voor later gebruik op te slaan:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentmiddleware**

Agents gebruiken tools en LLM's om taken van gebruikers te voltooien. In bepaalde scenario's willen we acties uitvoeren of bijhouden tijdens deze interacties. Met agentmiddleware kunnen we dit doen via:

*Functiemiddleware*

Met deze middleware kunnen we een actie uitvoeren tussen de agent en een functie/tool die deze aanroept. Een voorbeeld hiervan is wanneer je de functieaanroep wilt loggen.

In de onderstaande code bepaalt `next` of de volgende middleware of de daadwerkelijke functie moet worden aangeroepen.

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

*Chatmiddleware*

Met deze middleware kunnen we een actie uitvoeren of loggen tussen de agent en de verzoeken aan de LLM.

Dit bevat belangrijke informatie, zoals de `messages` die naar de AI-service worden verzonden.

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

**Agentgeheugen**

In de [les over agentgeheugen](../13-agent-memory/README.md) zag je waarom geheugen belangrijk is:
het stelt een agent in staat te onthouden wat je hebt verteld, zodat je jezelf niet hoeft te herhalen.
Microsoft Agent Framework biedt drie bouwstenen voor geheugen, waarbij elke bouwsteen
voortbouwt op de vorige. Je hebt ze niet alle drie tegelijk nodig. Begin met sessies en
voeg de andere toe wanneer je agent ze nodig heeft.

*Kortetermijngeheugen met sessies*

Een **sessie** bevat de geschiedenis van één gesprek. Zie het als een notitieblok dat de agent
bijhoudt terwijl je praat. Sessies kwamen eerder aan bod in het gedeelte Agentsessies:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Je hoeft niets extra's in te stellen. Agent Framework bewaart de berichten voor je in de sessie,
met behulp van een ingebouwde **geschiedenisprovider** (een onderdeel dat berichten laadt en opslaat)
met de naam `InMemoryHistoryProvider`. Dit notitieblok blijft alleen bestaan zolang je programma actief is.

*Een gesprek bewaren voor later*

Als je een gesprek wilt voortzetten nadat je app opnieuw is gestart, sla je de sessie op en laad je deze opnieuw.
`to_dict()` zet de sessie, inclusief de geschiedenis, om in gewone gegevens die je als JSON kunt opslaan:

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

De agent kan 'Lissabon' antwoorden omdat de herstelde sessie de eerdere
berichten nog steeds bevat. Een echte app bewaart doorgaans één opgeslagen sessie per gebruiker in een database,
in plaats van in een lokaal bestand.

*Langetermijngeheugen met contextproviders*

Soms moet een agent een feit onthouden tussen *verschillende* gesprekken door, zoals de
favoriete stoel van een reiziger. Een **contextprovider** regelt dit. Het is een kleine klasse met
twee hooks die Agent Framework bij elke uitvoering aanroept:

• **`before_run`**: Wordt uitgevoerd voordat het model wordt aangeroepen. Gebruik deze om toe te voegen wat de agent moet onthouden, zoals 'Deze reiziger heeft voorkeur voor een stoel bij het raam'.

• **`after_run`**: Wordt uitgevoerd nadat het model heeft geantwoord. Gebruik deze om nieuwe feiten op te sporen die het bewaren waard zijn.

Hier is een kleine provider die één soort voorkeur onthoudt:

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

Om deze te gebruiken, geef je de provider mee aan `as_agent()` met dezelfde `client` die je aan het
begin van deze les hebt gemaakt:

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

De tweede uitvoering begint met een nieuwe sessie, dus deze kan het eerste gesprek niet zien. De
agent stelt nog steeds een stoel bij het raam voor, omdat `before_run` de opgeslagen voorkeur
aan de instructies heeft toegevoegd. Sessies blijven ook werken zoals voorheen: Agent Framework voegt
automatisch de ingebouwde geschiedenisprovider toe, tenzij je zelf een provider opgeeft.

In dit voorbeeld worden voorkeuren voor elke gebruiker in het geheugen bewaard, wat prima is om te leren.
In een echte app sla je ze per gebruiker op in een database. Kant-en-klare geheugendiensten kunnen
op dezelfde manier worden aangesloten. Het optionele pakket `agent-framework-mem0` (een prerelease
op het moment van schrijven) biedt bijvoorbeeld `Mem0ContextProvider`, dat herinneringen opslaat in
[Mem0](../13-agent-memory/README.md#mem0).

**Observeerbaarheid van agents**

Observeerbaarheid is belangrijk voor het bouwen van betrouwbare en onderhoudbare agentische systemen. MAF integreert met OpenTelemetry om traces en meetwaarden te bieden voor betere observeerbaarheid.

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

MAF biedt workflows met vooraf gedefinieerde stappen om een taak te voltooien, waarin AI-agents als onderdelen van die stappen zijn opgenomen.

Workflows bestaan uit verschillende onderdelen die een betere controle over de uitvoeringsstroom bieden. Workflows maken ook **orchestratie met meerdere agents** en **checkpointing** mogelijk om de workflowstatus op te slaan.

De kernonderdelen van een workflow zijn:

**Executors**

Executors ontvangen invoerberichten, voeren de toegewezen taken uit en produceren vervolgens een uitvoerbericht. Zo wordt de workflow verder geleid naar het voltooien van de grotere taak. Executors kunnen AI-agents of aangepaste logica zijn.

**Edges**

Edges worden gebruikt om de berichtenstroom in een workflow te definiëren. Dit kunnen zijn:

*Directe edges* - Eenvoudige één-op-éénverbindingen tussen executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Voorwaardelijke edges* - Worden geactiveerd zodra aan een bepaalde voorwaarde is voldaan. Als er bijvoorbeeld geen hotelkamers beschikbaar zijn, kan een executor andere opties voorstellen.

*Switch-case-edges* - Leiden berichten naar verschillende executors op basis van vastgelegde voorwaarden. Bijvoorbeeld: als een reiziger prioriteitstoegang heeft, worden diens taken via een andere workflow afgehandeld.

*Fan-out-edges* - Sturen één bericht naar meerdere doelen.

*Fan-in-edges* - Verzamelen meerdere berichten van verschillende executors en sturen deze naar één doel.

**Gebeurtenissen**

Controleer `event.type` bij elke `WorkflowEvent` om te zien wat er is gebeurd:

- `started` - De workflowuitvoering begint
- `output` - De workflow produceert een uitvoer in `event.data`
- `failed` - De workflow wordt beëindigd met een fout
- `executor_invoked` - Een executor begint met verwerken
- `executor_completed` - Een executor is klaar met verwerken
- `request_info` - Een executor vraagt om invoer. Gebruik `event.request_id` om het antwoord te verzenden.

## Geavanceerde MAF-patronen

De bovenstaande secties behandelen de belangrijkste concepten van Microsoft Agent Framework. Houd bij het bouwen van complexere agents rekening met de volgende geavanceerde patronen:

- **Middleware samenstellen**: Koppel meerdere middlewarehandlers (logging, authenticatie, snelheidsbeperking) met functie- en chatmiddleware voor fijnmazige controle over het gedrag van agents.
- **Workflow-checkpointing**: Gebruik workflowgebeurtenissen en serialisatie om langlopende agentprocessen op te slaan en te hervatten.
- **Dynamische toolselectie**: Combineer RAG op basis van toolbeschrijvingen met de toolregistratie van MAF om per query alleen relevante tools beschikbaar te stellen.
- **Overdracht tussen meerdere agents**: Gebruik workflowedges en voorwaardelijke routering om overdrachten tussen gespecialiseerde agents te orchestreren.

## LangChain- / LangGraph-agents hosten op Microsoft Foundry

Microsoft Agent Framework is **frameworkoverstijgend** — je bent niet beperkt tot agents die met MAF zijn geschreven. Als je al een agent hebt die is gebouwd met **LangChain** of **LangGraph**, kun je die uitvoeren als een **door Microsoft Foundry gehoste agent**, zodat Foundry de runtime, sessies, schaalbaarheid, identiteit en protocol-eindpunten voor je beheert, terwijl je agentlogica in LangGraph blijft.

Dit doe je met het pakket `langchain_azure_ai.agents.hosting`, dat een gecompileerde LangGraph-grafiek beschikbaar maakt via dezelfde protocollen die door Foundry-gehoste agents worden gebruikt.

**1. Installeer de hosting-extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

De extra `hosting` installeert de Foundry-protocolbibliotheken: `azure-ai-agentserver-responses` (het OpenAI-compatibele `/responses`-eindpunt) en `azure-ai-agentserver-invocations` (het generieke `/invocations`-eindpunt).

**2. Kies een hostingprotocol:**

| Protocol | Hostklasse | Eindpunt | Gebruik wanneer |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Je OpenAI-compatibele chat, streaming, responsgeschiedenis en conversatie-inbedding wilt — de aanbevolen standaard voor conversationele agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Je een aangepaste JSON-structuur, een webhookachtig eindpunt of niet-conversationele verwerking nodig hebt. |

Omdat de **Responses API de primaire API is voor ontwikkeling van agentachtige toepassingen in Foundry**, begin je voor de meeste agents met `ResponsesHostServer`.

**3. Configureer omgevingsvariabelen** (`az login` eerst, zodat `DefaultAzureCredential` zich kan verifiëren):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wanneer de agent later als gehoste agent in Foundry wordt uitgevoerd, voegt het platform `FOUNDRY_PROJECT_ENDPOINT` automatisch toe.

**4. Stel een LangGraph-agent beschikbaar via het Responses-protocol:**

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

Voer het lokaal uit met `python main.py` en verstuur vervolgens een Responses-aanvraag naar `http://localhost:8088/responses`.

**Belangrijkste gedrag:**

- **Conversaties**: Clients zetten een conversatie voort door `previous_response_id` of een `conversation`-ID mee te geven. Als je grafiek is gecompileerd met een LangGraph-checkpointer, koppelt Foundry de conversatiestatus aan het checkpoint (gebruik in productie een duurzame checkpointer; `MemorySaver` volstaat voor lokaal testen).
- **Mens-in-de-lus**: Als je grafiek LangGraph `interrupt()` gebruikt, geeft `ResponsesHostServer` de openstaande onderbreking weer als een Responses-item `function_call` / `mcp_approval_request`, waarna clients de uitvoering hervatten met een overeenkomende `function_call_output` / `mcp_approval_response`.
- **Implementeren in Foundry**: Dit lokale voorbeeld met `ResponsesHostServer` is op zichzelf geen implementatiesjabloon voor Foundry. Volg voor een daadwerkelijke implementatie de actuele [snelstartgids voor gehoste agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), kies het LangChain/LangGraph-pad en gebruik het onderhouden [voorbeeld voor Foundry-gehoste agents](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Voor implementatie zijn de rol **Foundry Project Manager** en aanvullende projectvereisten nodig; bekijk het sjabloon voordat je resources inricht.

Een lokaal uitvoerbare versie van dit voorbeeld staat in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Zie [LangGraph-agents hosten als Foundry-gehoste agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) voor de volledige uitleg over LangGraph-hosting, inclusief het Invocations-protocol, aangepaste aanvraagschema's en probleemoplossing.

## Codevoorbeelden 

Codevoorbeelden voor Microsoft Agent Framework vind je in deze repository in de bestanden `xx-python-agent-framework` en `xx-dotnet-agent-framework`.

## Heb je nog vragen over Microsoft Agent Framework?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoorden op je vragen over AI-agents te krijgen.
## Vorige les

[Geheugen voor AI-agents](../13-agent-memory/README.md)

## Volgende les

[Computergebruikagents bouwen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->