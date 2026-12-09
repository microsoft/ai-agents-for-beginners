# Microsoft Agent Framework verkennen

![Agent Framework](../../../translated_images/nl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Inleiding

In deze les behandelen we:

- Microsoft Agent Framework begrijpen: belangrijkste functies en voordelen  
- De belangrijkste concepten van Microsoft Agent Framework verkennen
- Geavanceerde MAF-patronen: workflows, middleware en geheugen

## Leerdoelen

Na deze les weet je hoe je:

- Productieklare AI-agents bouwt met Microsoft Agent Framework
- De kernfuncties van Microsoft Agent Framework toepast op je agentische toepassingen
- Geavanceerde patronen gebruikt, waaronder workflows, middleware en waarneembaarheid

## Codevoorbeelden 

Codevoorbeelden voor [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zijn in deze repository te vinden in de bestanden `xx-python-agent-framework` en `xx-dotnet-agent-framework`.

## Microsoft Agent Framework begrijpen

![Framework Intro](../../../translated_images/nl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) is het uniforme framework van Microsoft voor het bouwen van AI-agents. Het biedt de flexibiliteit om in te spelen op de grote verscheidenheid aan agentische toepassingen in zowel productie- als onderzoeksomgevingen, waaronder:

- **Sequentiële agentorkestratie** in scenario's waarin stapsgewijze workflows nodig zijn.
- **Gelijktijdige orkestratie** in scenario's waarin agents taken tegelijkertijd moeten voltooien.
- **Orkestratie via groepschat** in scenario's waarin agents samen aan één taak kunnen werken.
- **Overdrachtsorkestratie** in scenario's waarin agents de taak aan elkaar overdragen zodra de subtaken zijn voltooid.
- **Magnetische orkestratie** in scenario's waarin een manageragent een takenlijst aanmaakt en wijzigt en de coördinatie van subagents verzorgt om de taak te voltooien.

Om AI-agents in productie te kunnen inzetten, bevat MAF ook functies voor:

- **Waarneembaarheid** via OpenTelemetry, waarbij elke actie van de AI-agent wordt gevolgd, waaronder het aanroepen van tools, orkestratiestappen, redeneerprocessen en prestatiemonitoring via Microsoft Foundry-dashboards.
- **Beveiliging** door agents native te hosten op Microsoft Foundry, dat beveiligingsmaatregelen biedt zoals op rollen gebaseerde toegang, verwerking van privégegevens en ingebouwde inhoudsveiligheid.
- **Duurzaamheid**, omdat agentthreads en workflows kunnen pauzeren, hervatten en herstellen van fouten, waardoor processen langer kunnen doorlopen.
- **Controle**, omdat workflows met een mens in de lus worden ondersteund, waarbij taken worden gemarkeerd als taken waarvoor menselijke goedkeuring nodig is.

Microsoft Agent Framework is ook gericht op interoperabiliteit door:

- **Cloudonafhankelijk te zijn** - Agents kunnen worden uitgevoerd in containers, on-premises en in verschillende clouds.
- **Provideronafhankelijk te zijn** - Agents kunnen worden gemaakt met je voorkeur-SDK, waaronder Azure OpenAI en OpenAI
- **Open standaarden te integreren** - Agents kunnen protocollen zoals Agent-to-Agent(A2A) en Model Context Protocol (MCP) gebruiken om andere agents en tools te ontdekken en te gebruiken.
- **Plug-ins en connectors** - Er kunnen verbindingen worden gemaakt met gegevens- en geheugendiensten zoals Microsoft Fabric, SharePoint, Pinecone en Qdrant.

Laten we bekijken hoe deze functies worden toegepast op enkele kernconcepten van Microsoft Agent Framework.

Voer je Microsoft Agent Framework-code lokaal uit, implementeer deze op Microsoft Foundry als een gehoste agent of verbind deze met een Foundry-promptagent. Bij gebruik van een promptagent verzorgt Foundry de orkestratie van die agent; bij implementatie als gehoste agent verzorgt je code de orkestratie en beheert Foundry de hosting. Bekijk [Microsoft-agenttypen in een oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) om je keuze van framework te onderscheiden van je keuzes voor runtime en hosting.

## Kernconcepten van Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/nl/agent-components.410a06daf87b4fef.webp)

**Agents maken**

Een agent wordt gemaakt door de inferentieservice (LLM-provider) te definiëren, een
reeks instructies op te geven die de AI-agent moet volgen en een `name` toe te wijzen.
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

Raadpleeg voor een zelfstandig Azure OpenAI-eindpunt het [Azure OpenAI-voorbeeld van les 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Als je ook OpenAI gebruikt, stel je `OPENAI_API_KEY` in je omgeving in. `OpenAIChatClient`
gebruikt de Responses API en `OpenAIChatCompletionClient` gebruikt de Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Geef voor een OpenAI-compatibel Chat Completions-eindpunt de basis-URL en het model op.
Dit voorbeeld van [MiniMax](https://platform.minimaxi.com/) vereist ook `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Raadpleeg voor externe agents die het A2A-protocol gebruiken het [A2A-voorbeeld van les 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

Elke agentuitvoering kan ook opties hebben om parameters aan te passen, zoals de `max_tokens` die door de agent wordt gebruikt, de `tools` die de agent kan aanroepen en zelfs de `model` zelf die voor de agent wordt gebruikt.

Dit is handig wanneer specifieke modellen of tools nodig zijn om de taak van een gebruiker te voltooien.

**Tools**

Tools kunnen zowel worden gedefinieerd bij het definiëren van de agent:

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

als bij het uitvoeren van de agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessies**

Gebruik `agent.create_session()` en geef dezelfde sessie door aan elke uitvoering om
de gespreksstatus tussen beurten te behouden. Een uitvoering zonder sessie deelt geen context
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

Agents werken met tools en LLM's om taken van gebruikers te voltooien. In bepaalde scenario's willen we tussen deze interacties acties uitvoeren of bijhouden. Agentmiddleware maakt dit mogelijk via:

*Functiemiddleware*

Met deze middleware kunnen we een actie uitvoeren tussen de agent en een functie/tool die deze gaat aanroepen. Een voorbeeld van een situatie waarin dit wordt gebruikt, is wanneer je de functieaanroep wilt loggen.

In de onderstaande code bepaalt `next` of de volgende middleware of de daadwerkelijke functie moet worden aangeroepen.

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

Met deze middleware kunnen we acties uitvoeren of loggen tussen de agent en de verzoeken aan de LLM.

Deze middleware bevat belangrijke informatie, zoals de `messages` die naar de AI-service worden verzonden.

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

**Agentgeheugen**

Zoals behandeld in de les `Agentic Memory` is geheugen een belangrijk onderdeel om de agent in verschillende contexten te laten werken. MAF biedt verschillende soorten geheugen:

*Opslag in het geheugen*

Dit is het geheugen dat tijdens de uitvoering van de toepassing in sessies wordt opgeslagen.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistente berichten*

Dit geheugen wordt gebruikt om de gespreksgeschiedenis tussen verschillende sessies op te slaan. Het wordt gedefinieerd met behulp van `chat_message_store_factory` :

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

*Dynamisch geheugen*

Dit geheugen wordt aan de context toegevoegd voordat agents worden uitgevoerd. Dit geheugen kan worden opgeslagen in externe services zoals mem0:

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

**Waarneembaarheid van agents**

Waarneembaarheid is belangrijk voor het bouwen van betrouwbare en onderhoudbare agentische systemen. MAF integreert met OpenTelemetry om tracing en meetwaarden te bieden voor betere waarneembaarheid.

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

MAF biedt workflows met vooraf gedefinieerde stappen om een taak te voltooien, waarbij AI-agents als onderdelen in die stappen worden opgenomen.

Workflows bestaan uit verschillende componenten die een betere controle over de uitvoeringsstroom mogelijk maken. Workflows maken ook **orkestratie met meerdere agents** en **checkpointing** mogelijk om workflowstatussen op te slaan.

De kerncomponenten van een workflow zijn:

**Uitvoerders**

Uitvoerders ontvangen invoerberichten, voeren de toegewezen taken uit en produceren vervolgens een uitvoerbericht. Zo wordt de workflow verdergebracht naar de voltooiing van de grotere taak. Uitvoerders kunnen AI-agents of aangepaste logica zijn.

**Verbindingen**

Verbindingen worden gebruikt om de berichtenstroom in een workflow te definiëren. Dit kunnen zijn:

*Directe verbindingen* - Eenvoudige één-op-éénverbindingen tussen uitvoerders:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Voorwaardelijke verbindingen* - Worden geactiveerd zodra aan een bepaalde voorwaarde is voldaan. Wanneer er bijvoorbeeld geen hotelkamers beschikbaar zijn, kan een uitvoerder andere opties voorstellen.

*Switch-case-verbindingen* - Sturen berichten naar verschillende uitvoerders op basis van gedefinieerde voorwaarden. Als een reisklant bijvoorbeeld prioriteitstoegang heeft, worden diens taken via een andere workflow afgehandeld.

*Fan-out-verbindingen* - Sturen één bericht naar meerdere doelen.

*Fan-in-verbindingen* - Verzamelen meerdere berichten van verschillende uitvoerders en sturen deze naar één doel.

**Gebeurtenissen**

Om workflows beter waarneembaar te maken, biedt MAF ingebouwde gebeurtenissen voor de uitvoering, waaronder:

- `WorkflowStartedEvent`  - De workflowuitvoering begint
- `WorkflowOutputEvent` - De workflow produceert een uitvoer
- `WorkflowErrorEvent` - De workflow treedt een fout tegen
- `ExecutorInvokeEvent`  - De uitvoerder begint met verwerken
- `ExecutorCompleteEvent`  -  De uitvoerder is klaar met verwerken
- `RequestInfoEvent` - Er wordt een verzoek ingediend

## Geavanceerde MAF-patronen

In de bovenstaande secties zijn de belangrijkste concepten van Microsoft Agent Framework behandeld. Houd bij het bouwen van complexere agents rekening met de volgende geavanceerde patronen:

- **Middleware samenstellen**: Koppel meerdere middlewarehandlers (logging, verificatie, snelheidsbeperking) met behulp van functie- en chatmiddleware voor fijnmazige controle over agentgedrag.
- **Workflow-checkpointing**: Gebruik workflowgebeurtenissen en serialisatie om langlopende agentprocessen op te slaan en te hervatten.
- **Dynamische toolselectie**: Combineer RAG op basis van toolbeschrijvingen met de toolregistratie van MAF om per query alleen relevante tools beschikbaar te stellen.
- **Overdracht tussen meerdere agents**: Gebruik workflowverbindingen en voorwaardelijke routering om overdrachten tussen gespecialiseerde agents te orkestreren.

## LangChain-/LangGraph-agents hosten op Microsoft Foundry

Microsoft Agent Framework is **framework-interoperabel** — je bent niet beperkt tot agents die met MAF zijn geschreven. Als je al een agent hebt gebouwd met **LangChain** of **LangGraph**, kun je deze uitvoeren als een **op Microsoft Foundry gehoste agent**, zodat Foundry de runtime, sessies, schaalbaarheid, identiteit en protocol-eindpunten voor je beheert, terwijl je agentlogica in LangGraph blijft.

Dit doe je met het pakket `langchain_azure_ai.agents.hosting`, dat een gecompileerde LangGraph-grafiek beschikbaar maakt via dezelfde protocollen die door gehoste Foundry-agents worden gebruikt.

**1. Installeer de hosting-extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

De extra `hosting` installeert de Foundry-protocollibraries: `azure-ai-agentserver-responses` (het OpenAI-compatibele `/responses`-eindpunt) en `azure-ai-agentserver-invocations` (het algemene `/invocations`-eindpunt).

**2. Kies een hostingprotocol:**

| Protocol | Hostklasse | Eindpunt | Gebruik wanneer |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Je OpenAI-compatibele chat, streaming, antwoordgeschiedenis en gespreksdraden wilt — de aanbevolen standaard voor conversatieagents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Je een aangepaste JSON-structuur, een eindpunt in webhookstijl of niet-conversationele verwerking nodig hebt. |

Omdat de **Responses API de primaire API is voor agentgerichte ontwikkeling in Foundry**, kun je voor de meeste agents het beste beginnen met `ResponsesHostServer`.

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

Voer de agent lokaal uit met `python main.py` en stuur vervolgens een Responses-verzoek naar `http://localhost:8088/responses`.

**Belangrijk gedrag:**

- **Gesprekken**: Clients zetten een gesprek voort door `previous_response_id` of een `conversation`-ID mee te geven. Als je grafiek is gecompileerd met een LangGraph-checkpointer, koppelt Foundry de gespreksstatus aan het checkpoint (gebruik in productie een duurzame checkpointer; `MemorySaver` volstaat voor lokale tests).
- **Mens in de lus**: Als je grafiek LangGraph `interrupt()` gebruikt, toont `ResponsesHostServer` de openstaande onderbreking als een Responses-`function_call`- / `mcp_approval_request`-item, en hervatten clients met een overeenkomende `function_call_output` / `mcp_approval_response`.
- **Implementeren op Foundry**: Dit lokale voorbeeld met `ResponsesHostServer` is op zichzelf geen Foundry-implementatiesjabloon. Volg voor een daadwerkelijke implementatie de actuele [snelstartgids voor gehoste agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecteer het LangChain-/LangGraph-pad en gebruik het onderhouden [voorbeeld van een gehoste Foundry-agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Voor implementatie zijn de rol **Foundry Project Manager** en aanvullende projectvereisten nodig; bekijk het sjabloon voordat je resources inricht.

Een lokaal uitvoerbare versie van dit voorbeeld staat in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Zie [LangGraph-agents hosten als door Foundry gehoste agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) voor de volledige rondleiding over het hosten van LangGraph, inclusief het Invocations-protocol, aangepaste aanvraagschema's en probleemoplossing.

## Codevoorbeelden 

Codevoorbeelden voor Microsoft Agent Framework zijn in deze repository te vinden onder de bestanden `xx-python-agent-framework` en `xx-dotnet-agent-framework`.

## Heb je nog vragen over Microsoft Agent Framework?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.
## Vorige les

[Geheugen voor AI-agents](../13-agent-memory/README.md)

## Volgende les

[Agents voor computergebruik bouwen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->