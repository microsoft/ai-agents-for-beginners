# Microsoft Agent Framework verkennen

![Agent Framework](../../../translated_images/nl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Inleiding

In deze les behandelen we:

- Microsoft Agent Framework begrijpen: belangrijkste functies en voordelen  
- De belangrijkste concepten van Microsoft Agent Framework verkennen
- Geavanceerde MAF-patronen: workflows, middleware en geheugen

## Leerdoelen

Na afloop van deze les weet je hoe je:

- Productieklaar AI-agents bouwt met Microsoft Agent Framework
- De belangrijkste functies van Microsoft Agent Framework toepast op je agentic toepassingen
- Geavanceerde patronen gebruikt, waaronder workflows, middleware en observeerbaarheid

## Codevoorbeelden 

Codevoorbeelden voor [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zijn in deze repository te vinden onder de `xx-python-agent-framework` en `xx-dotnet-agent-framework` bestanden.

## Microsoft Agent Framework begrijpen

![Introductie van Agent Framework](../../../translated_images/nl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) is het uniforme framework van Microsoft voor het bouwen van AI-agents. Het biedt de flexibiliteit om uiteenlopende agentic toepassingen aan te pakken die zowel in productieomgevingen als in onderzoeksomgevingen voorkomen, waaronder:

- **Sequentiële agentorkestratie** voor scenario's waarin stapsgewijze workflows nodig zijn.
- **Gelijktijdige orkestratie** voor scenario's waarin agents taken tegelijkertijd moeten voltooien.
- **Groepschatorkestratie** voor scenario's waarin agents samen aan één taak kunnen werken.
- **Overdrachtsorkestratie** voor scenario's waarin agents taken aan elkaar overdragen wanneer subtaken zijn voltooid.
- **Magnetische orkestratie** voor scenario's waarin een manageragent een takenlijst aanmaakt en aanpast en de coördinatie van subagents verzorgt om de taak te voltooien.

Om AI-agents in productie te kunnen inzetten, bevat MAF ook functies voor:

- **Observeerbaarheid** via OpenTelemetry, waarmee elke actie van de AI-agent wordt vastgelegd, waaronder het aanroepen van tools, orkestratiestappen, redeneerprocessen en prestatiemonitoring via Microsoft Foundry-dashboards.
- **Beveiliging** door agents native te hosten op Microsoft Foundry, met beveiligingsmaatregelen zoals op rollen gebaseerde toegang, verwerking van privégegevens en ingebouwde inhoudsveiligheid.
- **Duurzaamheid** omdat agentthreads en workflows kunnen worden gepauzeerd, hervat en hersteld na fouten, zodat processen langer kunnen doorlopen.
- **Controle** omdat workflows met menselijke tussenkomst worden ondersteund, waarbij taken kunnen worden gemarkeerd als taken die menselijke goedkeuring vereisen.

Microsoft Agent Framework richt zich ook op interoperabiliteit door:

- **Cloudonafhankelijk te zijn** - Agents kunnen worden uitgevoerd in containers, on-premises en in meerdere verschillende clouds.
- **Provideronafhankelijk te zijn** - Agents kunnen worden gemaakt met de SDK van je voorkeur, waaronder Azure OpenAI en OpenAI
- **Open standaarden te integreren** - Agents kunnen protocollen gebruiken zoals Agent-to-Agent(A2A) en Model Context Protocol (MCP) om andere agents en tools te vinden en te gebruiken.
- **Plug-ins en connectors** - Er kunnen verbindingen worden gemaakt met gegevens- en geheugendiensten zoals Microsoft Fabric, SharePoint, Pinecone en Qdrant.

Laten we bekijken hoe deze functies worden toegepast op enkele van de belangrijkste concepten van Microsoft Agent Framework.

Voer je Microsoft Agent Framework-code lokaal uit, implementeer deze als gehoste agent op Microsoft Foundry of verbind deze met een Foundry-promptagent. Bij een promptagent verzorgt Foundry de orkestratie van die agent; bij implementatie als gehoste agent beheert je code de orkestratie en verzorgt Foundry de hosting. Bekijk [de verschillende typen Microsoft-agents in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) om je keuze voor een framework te onderscheiden van je keuzes voor runtime en hosting.

## Belangrijke concepten van Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/nl/agent-components.410a06daf87b4fef.webp)

**Agents maken**

Een agent maak je door de inferentieservice te definiëren (LLM-provider), een
reeks instructies die de AI-agent moet volgen, en een toegewezen `name`.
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

Zie voor een zelfstandig Azure OpenAI-eindpunt het [Azure OpenAI-voorbeeld uit les 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework bevat ook twee OpenAI-clients. Het verschil tussen deze clients is welke
API ze aanroepen:

• **`OpenAIChatClient`**: Gebruikt de Responses API, de nieuwere API die deze cursus gebruikt voor agents en tools.

• **`OpenAIChatCompletionClient`**: Gebruikt de Chat Completions API, de oudere API waarbij je berichten verstuurt en een bericht terugkrijgt, die veel bestaande apps nog gebruiken.

In deze cursus maken beide clients verbinding met een modelimplementatie in Microsoft Foundry. Geef
ze `azure_endpoint` en `credential`mee, met behulp van de `AZURE_OPENAI_ENDPOINT` en
`AZURE_OPENAI_DEPLOYMENT` waarden uit de [installatiehandleiding van de cursus](../00-course-setup/README.md):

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
Voor dit [MiniMax-](https://platform.minimaxi.com/) voorbeeld is ook `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Zie voor externe agents die het A2A-protocol gebruiken het [A2A-voorbeeld uit les 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agents uitvoeren**

Gebruik `agent.run()` voor een volledig antwoord. Als je updates wilt ontvangen zodra ze binnenkomen,
doorloop je `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Elke agentuitvoering kan ook opties hebben waarmee je parameters aanpast, zoals het `max_tokens` gebruikte model, de `tools` tools die de agent mag aanroepen en zelfs de `model` agent zelf.

Dit is handig in gevallen waarin specifieke modellen of tools nodig zijn om een taak van een gebruiker uit te voeren.

**Tools**

Tools kunnen zowel bij het definiëren van de agent worden opgegeven:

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

Gebruik `agent.create_session()` en geef dezelfde sessie door aan elke uitvoering om de
gespreksstatus tussen beurten te behouden. Een uitvoering zonder sessie deelt geen context
met een latere uitvoering.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Je kunt de sessie vervolgens serialiseren om deze op te slaan voor later gebruik:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentmiddleware**

Agents werken met tools en LLM's om taken van gebruikers uit te voeren. In bepaalde scenario's willen we tussen deze interacties handelingen uitvoeren of ze volgen. Agentmiddleware maakt dit mogelijk via:

*Functiemiddleware*

Met deze middleware kunnen we een handeling uitvoeren tussen de agent en een functie/die als tool wordt aangeroepen. Je kunt dit bijvoorbeeld gebruiken om functieaanroepen te loggen.

In de onderstaande code `next` bepaalt of de volgende middleware of de functie zelf moet worden aangeroepen.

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

Met deze middleware kunnen we een handeling uitvoeren of loggen tussen de agent en de verzoeken aan de LLM.

Dit bevat belangrijke informatie, zoals de `messages` die naar de AI-service worden verzonden.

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

In de les over [agentgeheugen](../13-agent-memory/README.md)heb je gezien waarom geheugen belangrijk is:
zo kan een agent onthouden wat je hebt verteld, zodat je jezelf niet steeds hoeft te herhalen.
Microsoft Agent Framework biedt drie bouwstenen voor geheugen, die elk
voortbouwen op de vorige. Je hebt ze niet alle drie tegelijk nodig. Begin met sessies en
voeg de andere toe wanneer je agent ze nodig heeft.

*Kortetermijngeheugen met sessies*

Een **sessie** bewaart de geschiedenis van één gesprek. Je kunt het zien als een notitieblok dat de agent
bijhoudt terwijl je praat. Sessies kwamen hierboven aan bod in het onderdeel Agentsessies:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Je hoeft niets extra's in te stellen. Agent Framework bewaart de berichten voor je in de sessie
met behulp van een ingebouwde **geschiedenisprovider** (een onderdeel dat berichten laadt en opslaat)
genaamd `InMemoryHistoryProvider`. Dit notitieblok blijft alleen bestaan zolang je programma actief is.

*Een gesprek later voortzetten*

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
berichten nog bevat. Een echte app zou meestal per gebruiker een sessie opslaan in een database
in plaats van in een lokaal bestand.

*Langetermijngeheugen met contextproviders*

Soms moet een agent een feit onthouden in verschillende *verschillende* gesprekken, zoals de
favoriete stoel van een reiziger. Een **contextprovider** regelt dit. Het is een kleine klasse met
twee hooks die Agent Framework bij elke uitvoering aanroept:

• **`before_run`**: Wordt uitgevoerd voordat het model wordt aangeroepen. Gebruik dit om toe te voegen wat de agent moet onthouden, zoals 'Deze reiziger heeft een voorkeur voor een stoel bij het raam'.

• **`after_run`**: Wordt uitgevoerd nadat het model heeft geantwoord. Gebruik dit om nieuwe feiten te herkennen die het waard zijn om te bewaren.

Hier is een eenvoudige provider die één soort voorkeur onthoudt:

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

Geef de provider door aan `as_agent()` om deze te gebruiken, samen met dezelfde `client` die je aan het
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

De tweede uitvoering begint een nieuwe sessie en kan het eerste gesprek dus niet zien. De
agent stelt nog steeds een stoel bij het raam voor, omdat `before_run` de opgeslagen voorkeur heeft toegevoegd
aan de instructies. Sessies blijven ook gewoon werken: Agent Framework voegt de
ingebouwde geschiedenisprovider automatisch toe, tenzij je zelf een provider opgeeft.

In dit voorbeeld worden voorkeuren voor alle gebruikers in het geheugen bewaard, wat prima is om te leren.
In een echte app zou je ze per gebruiker in een database opslaan. Kant-en-klare geheugendiensten kunnen
op dezelfde manier worden aangesloten. Zo biedt het optionele `agent-framework-mem0` pakket (een prerelease
op het moment van schrijven) de functionaliteit `Mem0ContextProvider`, waarmee herinneringen worden opgeslagen in
[Mem0](../13-agent-memory/README.md#mem0).

**Observeerbaarheid van agents**

Observeerbaarheid is belangrijk voor het bouwen van betrouwbare en onderhoudbare agentic systemen. MAF integreert met OpenTelemetry om tracing en metingen te bieden voor betere observeerbaarheid.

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

Workflows bestaan uit verschillende onderdelen die een betere controle over de gegevensstroom bieden. Workflows maken ook mogelijk: **orkestratie van meerdere agents** en **checkpointing** om workflowstatussen op te slaan.

De belangrijkste onderdelen van een workflow zijn:

**Uitvoerders**

Uitvoerders ontvangen invoerberichten, voeren hun toegewezen taken uit en produceren vervolgens een uitvoerbericht. Zo komt de workflow dichter bij het voltooien van de grotere taak. Uitvoerders kunnen AI-agents of aangepaste logica zijn.

**Verbindingslijnen**

Verbindingslijnen bepalen de stroom van berichten in een workflow. Dit kunnen zijn:

*Directe verbindingen* - Eenvoudige één-op-éénverbindingen tussen uitvoerders:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Voorwaardelijke verbindingen* - Worden geactiveerd wanneer aan een bepaalde voorwaarde is voldaan. Als er bijvoorbeeld geen hotelkamers beschikbaar zijn, kan een uitvoerder andere opties voorstellen.

*Switch-case-verbindingen* - Leiden berichten op basis van vooraf gedefinieerde voorwaarden naar verschillende uitvoerders. Als een reiziger bijvoorbeeld prioriteitstoegang heeft, kunnen diens taken via een andere workflow worden afgehandeld.

*Fan-outverbindingen* - Versturen één bericht naar meerdere doelen.

*Fan-inverbindingen* - Verzamelen meerdere berichten van verschillende uitvoerders en versturen deze naar één doel.

**Gebeurtenissen**

Voor betere observeerbaarheid van workflows biedt MAF ingebouwde gebeurtenissen voor de uitvoering, waaronder:

- `WorkflowStartedEvent`  - De uitvoering van een workflow begint
- `WorkflowOutputEvent` - De workflow produceert een uitvoer
- `WorkflowErrorEvent` - De workflow loopt tegen een fout aan
- `ExecutorInvokeEvent`  - Een uitvoerder begint met verwerken
- `ExecutorCompleteEvent`  - Een uitvoerder is klaar met verwerken
- `RequestInfoEvent` - Er wordt een verzoek ingediend

## Geavanceerde MAF-patronen

De bovenstaande onderdelen behandelen de belangrijkste concepten van Microsoft Agent Framework. Naarmate je complexere agents bouwt, kun je de volgende geavanceerde patronen overwegen:

- **Middlewarecompositie**: Koppel meerdere middlewarehandlers aan elkaar (zoals logging, verificatie en snelheidsbeperking) met functie- en chatmiddleware voor gedetailleerde controle over het gedrag van agents.
- **Workflow-checkpointing**: Gebruik workflowgebeurtenissen en serialisatie om langlopende agentprocessen op te slaan en te hervatten.
- **Dynamische toolselectie**: Combineer RAG op basis van toolbeschrijvingen met de toolregistratie van MAF om per vraag alleen relevante tools aan te bieden.
- **Overdracht tussen meerdere agents**: Gebruik workflowverbindingen en voorwaardelijke routering om overdrachten tussen gespecialiseerde agents te orkestreren.

## LangChain-agents hosten / LangGraph-agents op Microsoft Foundry

Microsoft Agent Framework is **framework-interoperabel** — je bent niet beperkt tot agents die met MAF zijn geschreven. Als je al een agent hebt gebouwd met **LangChain** of **LangGraph**, kun je die uitvoeren als een **door Microsoft Foundry gehoste agent** zodat Foundry de runtime, sessies, schaalbaarheid, identiteit en protocol-eindpunten voor je beheert, terwijl je agentlogica in LangGraph blijft.

Dit doe je met het `langchain_azure_ai.agents.hosting` pakket, dat een gecompileerde LangGraph-grafiek beschikbaar maakt via dezelfde protocollen die door Foundry-hosted agents worden gebruikt.

**1. Installeer de hosting-extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

De `hosting` extra installeert de Foundry-protocolbibliotheken: `azure-ai-agentserver-responses` (het OpenAI-compatibele `/responses` eindpunt) en `azure-ai-agentserver-invocations` (het generieke `/invocations` eindpunt).

**2. Kies een hostingprotocol:**

| Protocol | Hostklasse | Eindpunt | Gebruik wanneer |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Je OpenAI-compatibele chat, streaming, responsgeschiedenis en conversatiethreads wilt — de aanbevolen standaard voor conversationele agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Je een aangepaste JSON-structuur, een webhookachtig eindpunt of niet-conversationele verwerking nodig hebt. |

Omdat de **Responses API de belangrijkste API is voor agentgerichte ontwikkeling in Foundry**, begin je voor `ResponsesHostServer` de meeste agents met

**3. Configureer omgevingsvariabelen** (`az login` eerst, zodat `DefaultAzureCredential` zich kan authenticeren):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wanneer de agent later als gehoste agent in Foundry wordt uitgevoerd, injecteert het platform `FOUNDRY_PROJECT_ENDPOINT` automatisch.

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

Voer deze lokaal uit met `python main.py`, en stuur vervolgens een Responses-aanvraag naar `http://localhost:8088/responses`.

**Belangrijke gedragingen:**

- **Conversaties**: Clients zetten een conversatie voort door `previous_response_id` of een `conversation` ID door te geven. Als je grafiek is gecompileerd met een LangGraph-checkpointer, koppelt Foundry de conversatiestatus aan het checkpoint (gebruik in productie een duurzame checkpointer; `MemorySaver` is geschikt voor lokaal testen).
- **Menselijke tussenkomst**: Als je grafiek LangGraph gebruikt `interrupt()`, `ResponsesHostServer` presenteert `function_call` / `mcp_approval_request` de openstaande onderbreking als een Responses-item, en clients hervatten met een overeenkomende `function_call_output` / `mcp_approval_response`.
- **Implementeren naar Foundry**: Dit lokale `ResponsesHostServer` voorbeeld is op zichzelf geen Foundry-implementatiesjabloon. Volg voor een daadwerkelijke implementatie de actuele [snelstartgids voor gehoste agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selecteer het LangChain-/LangGraph-pad en gebruik het onderhouden voorbeeld voor [Foundry-hosted agents](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Voor implementatie zijn de rol **Foundry Project Manager** en aanvullende projectvereisten nodig; bekijk het sjabloon voordat je resources beschikbaar stelt.

Een uitvoerbare lokale versie van dit voorbeeld staat in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Zie voor de volledige walkthrough voor LangGraph-hosting, inclusief het Invocations-protocol, aangepaste aanvraagschema's en probleemoplossing, [LangGraph-agents hosten als Foundry-hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Codevoorbeelden 

Codevoorbeelden voor Microsoft Agent Framework vind je in deze repository onder `xx-python-agent-framework` en `xx-dotnet-agent-framework` bestanden.

## Heb je nog vragen over Microsoft Agent Framework?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan vragenuurtjes en antwoorden op je vragen over AI-agents te krijgen.
## Vorige les

[Geheugen voor AI-agents](../13-agent-memory/README.md)

## Volgende les

[Agents voor computergebruik bouwen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->