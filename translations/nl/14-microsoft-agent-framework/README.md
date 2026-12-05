# Verkenning van het Microsoft Agent Framework

![Agent Framework](../../../translated_images/nl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Inleiding

Deze les behandelt:

- Begrip van Microsoft Agent Framework: belangrijkste kenmerken en waarde  
- Verkenning van de kernconcepten van Microsoft Agent Framework
- Geavanceerde MAF-patronen: workflows, middleware en geheugen

## Leerdoelen

Na het voltooien van deze les weet je hoe:

- Productieklaar AI-agenten te bouwen met behulp van Microsoft Agent Framework
- De kernfuncties van Microsoft Agent Framework toe te passen op jouw agentgerichte gebruikssituaties
- Gebruik te maken van geavanceerde patronen zoals workflows, middleware en observeerbaarheid

## Codevoorbeelden 

Codevoorbeelden voor [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zijn te vinden in deze repository onder de bestanden `xx-python-agent-framework` en `xx-dotnet-agent-framework`.

## Begrip van Microsoft Agent Framework

![Framework Intro](../../../translated_images/nl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) is Microsofts uniforme framework voor het bouwen van AI-agenten. Het biedt de flexibiliteit om de grote variëteit aan agentgerichte gebruikssituaties aan te pakken die zowel in productie- als onderzoeksomgevingen voorkomen, waaronder:

- **Sequentiële agentorkestratie** in scenario's waarin stap-voor-stap workflows nodig zijn.
- **Gelijktijdige orkestratie** in scenario's waarin agenten taken tegelijk moeten voltooien.
- **Groepschatorkestratie** in scenario's waar agenten samenwerken aan één taak.
- **Overdrachtsorkestratie** in scenario's waar agenten de taak aan elkaar overdragen terwijl de subtaken voltooid worden.
- **Magnetische orkestratie** in scenario's waar een manager-agent een takenlijst aanmaakt en wijzigt en de coördinatie van subagenten beheert om de taak te voltooien.

Voor het leveren van AI-agenten in productie bevat MAF ook functies voor:

- **Observeerbaarheid** door gebruik van OpenTelemetry waarbij elke actie van de AI-agent gevolgd wordt, inclusief tool-aanroepen, orkestratiestappen, redeneerstromen en prestatiemonitoring via Microsoft Foundry dashboards.
- **Beveiliging** door agenten native te hosten op Microsoft Foundry, inclusief beveiligingsmaatregelen zoals op rollen gebaseerde toegang, privacyeisen voor gegevens en ingebouwde inhoudsveiligheid.
- **Duurzaamheid** doordat agentthreads en workflows kunnen pauzeren, hervatten en herstellen van fouten, wat langere processen mogelijk maakt.
- **Controle** doordat workflows met menselijke tussenkomst worden ondersteund, waarbij taken als goedkeuring door een mens gemarkeerd kunnen worden.

Microsoft Agent Framework richt zich ook op interoperabiliteit door:

- **Cloud-agnostisch** te zijn - agenten kunnen draaien in containers, on-premise en op meerdere verschillende clouds.
- **Provider-agnostisch** te zijn - agenten kunnen worden gemaakt met je voorkeurs-SDK, waaronder Azure OpenAI en OpenAI.
- **Open standaarden te integreren** - agenten kunnen protocollen zoals Agent-to-Agent (A2A) en Model Context Protocol (MCP) gebruiken om andere agenten en tools te ontdekken en te gebruiken.
- **Plugins en connectors** - verbindingen kunnen worden gemaakt met data- en geheugendiensten zoals Microsoft Fabric, SharePoint, Pinecone en Qdrant.

Laten we bekijken hoe deze functies worden toegepast op enkele kernconcepten van Microsoft Agent Framework.

Voer je Microsoft Agent Framework-code lokaal uit, zet het uit als een gehoste agent in Microsoft Foundry of verbind het met een Foundry prompt agent. Het gebruik van een prompt agent betekent dat Foundry de orkestratie van die agent runt; bij het implementeren van een gehoste agent beheert je code zelf de orkestratie terwijl Foundry de hosting verzorgt. Bekijk [Microsoft agent types in Vogelvlucht in Les 02](../02-explore-agentic-frameworks/README.md#microsoft-agenttypes-in-één-oogopslag) om je frameworkkeuze te scheiden van je runtime- en hostingopties.

## Kernconcepten van Microsoft Agent Framework

### Agenten

![Agent Framework](../../../translated_images/nl/agent-components.410a06daf87b4fef.webp)

**Agenten maken**

Het maken van een agent gebeurt door het definiëren van de inferentieservice (LLM-provider), een
set instructies voor de AI-agent om te volgen, en een toegewezen `name`.
Installeer de cursusafhankelijkheden en configureer je Microsoft Foundry-project
met behulp van de [cursusopzetgids](../00-course-setup/README.md) voordat je
deze voorbeelden draait.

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

Voor een zelfstandige Azure OpenAI-endpoint, zie de [Les 2 Azure OpenAI voorbeeld](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Als je ook OpenAI gebruikt, stel dan `OPENAI_API_KEY` in je omgeving in. `OpenAIChatClient`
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

Voor een OpenAI-compatibel Chat Completions endpoint, specificeer de basis-URL en het model.
Dit [MiniMax](https://platform.minimaxi.com/) voorbeeld vereist ook `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Voor remote agenten die het A2A-protocol gebruiken, zie de [Les 11 A2A voorbeeld](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agenten uitvoeren**

Gebruik `agent.run()` voor een volledig antwoord. Om updates te ontvangen zodra ze binnenkomen,
itereren over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Elke agent run kan ook opties bevatten om parameters aan te passen zoals `max_tokens` gebruikt door de agent, `tools` die die agent kan aanroepen, en zelfs de `model` zelf die voor de agent wordt gebruikt.

Dit is nuttig in gevallen waar specifieke modellen of tools vereist zijn voor het voltooien van een gebruikersopdracht.

**Tools**

Tools kunnen worden gedefinieerd zowel bij het definiëren van de agent:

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

als ook bij het uitvoeren van de agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessies**

Gebruik `agent.create_session()` en geef dezelfde sessie door aan elke run om
de conversatiestatus over beurten heen te behouden. Een run zonder sessie deelt geen context
met een latere run.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Je kunt vervolgens de sessie serialiseren om deze later op te slaan:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agenten interageren met tools en LLM's om taken van gebruikers te voltooien. In bepaalde scenario's willen we tussen deze interacties acties uitvoeren of volgen. Agentmiddleware maakt dit mogelijk via:

*Functie Middleware*

Deze middleware stelt ons in staat een actie uit te voeren tussen de agent en een functie/tool die hij zal aanroepen. Een voorbeeld hiervan is wanneer je logging wilt uitvoeren op de functie-aanroep.

In de onderstaande code definieert `next` of de volgende middleware of de werkelijke functie moet worden aangeroepen.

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

Deze middleware maakt het mogelijk om een actie uit te voeren of te loggen tussen de agent en de verzoeken aan de LLM.

Dit bevat belangrijke informatie zoals de `messages` die naar de AI-service worden gestuurd.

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

Zoals behandeld in de `Agentic Memory` les, is geheugen een belangrijk element om de agent over verschillende contexten te laten functioneren. MAF biedt verschillende soorten geheugen:

*In-Memory Opslag*

Dit is geheugen opgeslagen in sessies tijdens de applicatieruntime.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistente Berichten*

Dit geheugen wordt gebruikt om gespreksgeschiedenis op te slaan over verschillende sessies heen. Het wordt gedefinieerd met behulp van de `chat_message_store_factory` :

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

*Dynamisch Geheugen*

Dit geheugen wordt toegevoegd aan de context voordat agenten worden uitgevoerd. Deze geheugens kunnen worden opgeslagen in externe diensten zoals mem0:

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

**Agent Observeerbaarheid**

Observeerbaarheid is belangrijk om betrouwbare en onderhoudbare agentsystemen te bouwen. MAF integreert met OpenTelemetry om tracing en meters te bieden voor betere observeerbaarheid.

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

MAF biedt workflows die vooraf gedefinieerde stappen zijn om een taak te voltooien en AI-agenten als componenten in deze stappen omvatten.

Workflows bestaan uit verschillende componenten die een betere controle over de stroom mogelijk maken. Workflows maken ook **multi-agent orkestratie** en **checkpointing** mogelijk om workflow-statussen op te slaan.

De kernonderdelen van een workflow zijn:

**Executors**

Executors ontvangen inkomende berichten, voeren hun toegewezen taken uit en produceren vervolgens een uitvoerend bericht. Dit brengt de workflow vooruit richting de voltooiing van de grotere taak. Executors kunnen een AI-agent of aangepaste logica zijn.

**Edges**

Edges worden gebruikt om de stroom van berichten in een workflow te definiëren. Deze kunnen zijn:

*Directe Edges* - eenvoudige één-op-één verbindingen tussen executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditionele Edges* - geactiveerd nadat aan een bepaalde voorwaarde is voldaan. Bijvoorbeeld als hotelkamers niet beschikbaar zijn, kan een executor andere opties voorstellen.

*Switch-case Edges* - leiden berichten naar verschillende executors op basis van gedefinieerde voorwaarden. Bijvoorbeeld als een reisklant voorrangstoegang heeft en hun taken via een andere workflow worden afgehandeld.

*Fan-out Edges* - verzendt één bericht naar meerdere doelen.

*Fan-in Edges* - verzamelt meerdere berichten van verschillende executors en stuurt ze naar één doel.

**Events**

Om betere observeerbaarheid in workflows te bieden, biedt MAF ingebouwde events voor uitvoering waaronder:

- `WorkflowStartedEvent`  - Workflowuitvoering begint
- `WorkflowOutputEvent` - Workflow produceert een output
- `WorkflowErrorEvent` - Workflow ondervindt een fout
- `ExecutorInvokeEvent`  - Executor begint verwerking
- `ExecutorCompleteEvent`  - Executor voltooit verwerking
- `RequestInfoEvent` - Een verzoek wordt ingediend

## Geavanceerde MAF-patronen

De bovenstaande secties behandelen de kernconcepten van Microsoft Agent Framework. Naarmate je complexere agenten bouwt, zijn hier enkele geavanceerde patronen om te overwegen:

- **Middleware-compositie**: Keten meerdere middleware handlers (logging, authenticatie, snelheidsbeperking) via functie- en chatmiddleware voor fijnmazige controle over het gedrag van de agent.
- **Workflow-checkpointing**: Gebruik workflowevents en serialisatie om langdurige agentprocessen op te slaan en te hervatten.
- **Dynamische toolselectie**: Combineer RAG over toolbeschrijvingen met MAF's toolregistratie om alleen relevante tools per query te presenteren.
- **Multi-agent overdracht**: Gebruik workflowedges en conditionele routering om overdrachten tussen gespecialiseerde agenten te orkestreren.

## Hosting LangChain / LangGraph Agenten op Microsoft Foundry

Microsoft Agent Framework is **framework-interoperabel** — je bent niet beperkt tot agenten geschreven met MAF. Als je al een agent hebt gebouwd met **LangChain** of **LangGraph**, kun je deze draaien als een **Microsoft Foundry gehoste agent**, zodat Foundry runtime, sessies, schaalbaarheid, identiteit en protocolendpunten voor je beheert, terwijl je agentlogica in LangGraph blijft.

Dit gebeurt met het `langchain_azure_ai.agents.hosting` pakket, dat een gecompileerde LangGraph-grafiek blootstelt via dezelfde protocollen die Foundry gehoste agenten gebruiken.

**1. Installeer de hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

De `hosting` extra installeert de Foundry protocolbibliotheken: `azure-ai-agentserver-responses` (de OpenAI-compatibele `/responses` endpoint) en `azure-ai-agentserver-invocations` (de generieke `/invocations` endpoint).

**2. Kies een hostingprotocol:**

| Protocol | Hostklasse | Endpoint | Gebruik wanneer |
|----------|-----------|----------|---------------|
| **Responses** | `ResponsesHostServer` | `/responses` | Je wilt OpenAI-compatibele chat, streaming, antwoordgeschiedenis en conversatiedraad — de aanbevolen standaard voor conversatie-agenten. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Je hebt een aangepast JSON-formaat, een webhook-stijl endpoint of niet-conversatieverwerking nodig. |

Omdat de **Responses API de primaire API is voor agent-ontwikkeling in Foundry**, begin met `ResponsesHostServer` voor de meeste agenten.

**3. Configureer omgevingsvariabelen** (`az login` eerst zodat `DefaultAzureCredential` kan authenticeren):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wanneer de agent later draait als gehoste agent in Foundry, injecteert het platform `FOUNDRY_PROJECT_ENDPOINT` automatisch.

**4. Stel een LangGraph-agent bloot via het Responses-protocol:**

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

Draai lokaal met `python main.py`, stuur daarna een Responses-verzoek naar `http://localhost:8088/responses`.

**Belangrijke gedragingen:**

- **Conversaties**: Clients zetten een conversatie voort door `previous_response_id` of een `conversation` ID door te geven. Als je grafiek is gecompileerd met een LangGraph checkpoint, koppelt Foundry de conversatiestatus aan het checkpoint (gebruik een duurzaam checkpoint in productie; `MemorySaver` is prima voor lokaal testen).
- **Mens-in-de-lus**: Als je grafiek LangGraph `interrupt()` gebruikt, toont `ResponsesHostServer` de lopende onderbreking als een Responses `function_call` / `mcp_approval_request` item, en clients hervatten met een bijpassende `function_call_output` / `mcp_approval_response`.
- **Implementeren naar Foundry**: Gebruik de Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokaal, vereist Docker), dan `azd provision` en `azd deploy`. Het implementeren van gehoste agenten vereist de rol **Foundry Project Manager**.

Een uitvoerbare versie van dit voorbeeld staat in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Voor de volledige walkthrough (Invocations-protocol, aangepaste verzoekschema's en probleemoplossing), zie [Host LangGraph-agenten als Foundry gehoste agenten](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Codevoorbeelden 

Voorbeelden van code voor het Microsoft Agent Framework zijn te vinden in deze repository onder de bestanden `xx-python-agent-framework` en `xx-dotnet-agent-framework`.

## Meer vragen over het Microsoft Agent Framework?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere learners te ontmoeten, deel te nemen aan kantooruren en antwoord te krijgen op je vragen over AI Agents.
## Vorige les

[Geheugen voor AI Agents](../13-agent-memory/README.md)

## Volgende les

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->