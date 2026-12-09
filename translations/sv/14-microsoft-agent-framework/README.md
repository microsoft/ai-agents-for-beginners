# Utforska Microsoft Agent Framework

![Agentramverket](../../../translated_images/sv/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

Den här lektionen behandlar:

- Förstå Microsoft Agent Framework: nyckelfunktioner och värde  
- Utforska de viktigaste begreppen i Microsoft Agent Framework
- Avancerade MAF-mönster: arbetsflöden, mellanprogramvara och minne

## Lärandemål

När du har slutfört den här lektionen vet du hur du:

- Bygger produktionsklara AI-agenter med Microsoft Agent Framework
- Använder de centrala funktionerna i Microsoft Agent Framework för dina agentbaserade användningsfall
- Använder avancerade mönster, däribland arbetsflöden, mellanprogramvara och observerbarhet

## Kodexempel 

Kodexempel för [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finns i det här arkivet i filerna `xx-python-agent-framework` och `xx-dotnet-agent-framework`.

## Förstå Microsoft Agent Framework

![Introduktion till ramverket](../../../translated_images/sv/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) är Microsofts enhetliga ramverk för att bygga AI-agenter. Det erbjuder flexibilitet för att hantera den stora variationen av agentbaserade användningsfall som förekommer både i produktions- och forskningsmiljöer, däribland:

- **Sekventiell agentorkestrering** i situationer där arbetsflöden steg för steg behövs.
- **Samtidig orkestrering** i situationer där agenter behöver slutföra uppgifter samtidigt.
- **Gruppchattorkestrering** i situationer där agenter kan samarbeta kring en och samma uppgift.
- **Överlämningsorkestrering** i situationer där agenter lämnar över uppgiften till varandra allt eftersom deluppgifterna slutförs.
- **Magnetisk orkestrering** i situationer där en manageragent skapar och ändrar en uppgiftslista och samordnar underagenter för att slutföra uppgiften.

För att kunna leverera AI-agenter i produktion innehåller MAF även funktioner för:

- **Observerbarhet** med hjälp av OpenTelemetry, där varje AI-agents åtgärd spåras, inklusive verktygsanrop, orkestreringssteg och resonemangsförlopp, samt prestandaövervakning via Microsoft Foundry-instrumentpaneler.
- **Säkerhet** genom att agenterna körs inbyggt i Microsoft Foundry, som innefattar säkerhetskontroller såsom rollbaserad åtkomst, hantering av privata data och inbyggd innehållssäkerhet.
- **Tillförlitlighet** eftersom agenttrådar och arbetsflöden kan pausas, återupptas och återställas efter fel, vilket möjliggör processer som körs under längre tid.
- **Kontroll** eftersom arbetsflöden med människa i loopen stöds och uppgifter kan markeras som att de kräver mänskligt godkännande.

Microsoft Agent Framework fokuserar också på interoperabilitet genom att:

- **Vara molnoberoende** – agenter kan köras i containrar, lokalt och i flera olika moln.
- **Vara leverantörsoberoende** – agenter kan skapas med ditt föredragna SDK, däribland Azure OpenAI och OpenAI
- **Integrera öppna standarder** – agenter kan använda protokoll som Agent-to-Agent(A2A) och Model Context Protocol (MCP) för att hitta och använda andra agenter och verktyg.
- **Tillägg och anslutningsprogram** – anslutningar kan skapas till data- och minnestjänster som Microsoft Fabric, SharePoint, Pinecone och Qdrant.

Låt oss titta på hur dessa funktioner används med några av kärnbegreppen i Microsoft Agent Framework.

Kör din Microsoft Agent Framework-kod lokalt, distribuera den till Microsoft Foundry som en agent med värdtjänst eller anslut den till en Foundry-promptagent. Med en promptagent hanterar Foundry agentens orkestrering. När du distribuerar en agent med värdtjänst ansvarar din kod för orkestreringen medan Foundry hanterar värdtjänsten. Läs [En snabb överblick över Microsofts agenttyper i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) för att skilja valet av ramverk från valen av körmiljö och värdtjänst.

## Viktiga begrepp i Microsoft Agent Framework

### Agenter

![Agentramverket](../../../translated_images/sv/agent-components.410a06daf87b4fef.webp)

**Skapa agenter**

Agenter skapas genom att definiera inferenstjänsten (LLM-leverantören), en
uppsättning instruktioner som AI-agenten ska följa och en tilldelad `name`.
Installera kursens beroenden och konfigurera ditt Microsoft Foundry-projekt
med hjälp av [kursens installationsguide](../00-course-setup/README.md) innan du kör
de här exemplen.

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

För en fristående Azure OpenAI-slutpunkt, se [Azure OpenAI-exemplet från lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Om du också använder OpenAI anger du `OPENAI_API_KEY` i din miljö. `OpenAIChatClient`
använder Responses API och `OpenAIChatCompletionClient` använder Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

För en OpenAI-kompatibel Chat Completions-slutpunkt anger du dess bas-URL och modell.
Det här [MiniMax](https://platform.minimaxi.com/)-exemplet kräver också `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

För fjärragenter som använder A2A-protokollet, se [A2A-exemplet från lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Köra agenter**

Använd `agent.run()` för ett fullständigt svar. Om du vill ta emot uppdateringar allt eftersom de kommer,
itererar du över `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Varje agentkörning kan också ha alternativ för att anpassa parametrar, till exempel `max_tokens` som agenten använder, `tools` som agenten kan anropa och till och med själva `model` som används för agenten.

Detta är användbart när specifika modeller eller verktyg krävs för att slutföra en användares uppgift.

**Verktyg**

Verktyg kan definieras både när agenten definieras:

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

och när agenten körs:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessioner**

Använd `agent.create_session()` och skicka samma session till varje körning för att bevara
konversationstillståndet mellan turerna. En körning utan session delar inte kontext
med en senare körning.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan sedan serialisera sessionen för att spara den för senare användning:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentmellanprogramvara**

Agenter samverkar med verktyg och LLM:er för att slutföra användarens uppgifter. I vissa situationer vill vi utföra eller spåra åtgärder mellan dessa interaktioner. Agentmellanprogramvara gör det möjligt genom:

*Funktionsmellanprogramvara*

Den här mellanprogramvaran gör att vi kan utföra en åtgärd mellan agenten och en funktion eller ett verktyg som den ska anropa. Ett exempel på när detta kan användas är om du vill logga funktionsanropet.

I koden nedan anger `next` om nästa mellanprogramvara eller själva funktionen ska anropas.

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

*Chattmellanprogramvara*

Den här mellanprogramvaran gör att vi kan utföra eller logga en åtgärd mellan agenten och förfrågningarna till LLM:en.

Den innehåller viktig information, till exempel `messages` som skickas till AI-tjänsten.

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

Som beskrivs i lektionen `Agentic Memory` är minne en viktig komponent för att agenten ska kunna arbeta med olika kontexter. MAF erbjuder flera olika typer av minne:

*Minneslagring*

Detta är minnet som lagras i sessioner under programmets körning.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Beständiga meddelanden*

Detta minne används för att lagra konversationshistorik mellan olika sessioner. Det definieras med `chat_message_store_factory` :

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

*Dynamiskt minne*

Detta minne läggs till i kontexten innan agenterna körs. Det kan lagras i externa tjänster, till exempel mem0:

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

**Agentobserverbarhet**

Observerbarhet är viktig för att bygga tillförlitliga och underhållbara agentbaserade system. MAF integreras med OpenTelemetry för att tillhandahålla spårning och mätvärden för bättre observerbarhet.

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

### Arbetsflöden

MAF erbjuder arbetsflöden med fördefinierade steg för att slutföra en uppgift, där AI-agenter ingår som komponenter i stegen.

Arbetsflöden består av olika komponenter som ger bättre kontroll över flödet. Arbetsflöden möjliggör också **orkestrering med flera agenter** och **kontrollpunkter** för att spara arbetsflödestillstånd.

Arbetsflödets centrala komponenter är:

**Exekverare**

Exekverare tar emot indatameddelanden, utför sina tilldelade uppgifter och producerar sedan ett utdatameddelande. Det för arbetsflödet framåt mot att slutföra den övergripande uppgiften. Exekverare kan vara AI-agenter eller anpassad logik.

**Kanter**

Kanter används för att definiera meddelandeflödet i ett arbetsflöde. De kan vara:

*Direkta kanter* – enkla en-till-en-anslutningar mellan exekverare:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Villkorliga kanter* – aktiveras när ett visst villkor uppfylls. Om hotellrum till exempel inte är tillgängliga kan en exekverare föreslå andra alternativ.

*Switch-case-kanter* – skickar meddelanden till olika exekverare baserat på angivna villkor. Om en resenär till exempel har prioriterad åtkomst hanteras uppgifterna i ett annat arbetsflöde.

*Förgreningskanter* – skickar ett meddelande till flera mål.

*Sammanfogningskanter* – samlar in flera meddelanden från olika exekverare och skickar dem till ett enda mål.

**Händelser**

För att ge bättre observerbarhet i arbetsflöden erbjuder MAF inbyggda händelser för körning, bland annat:

- `WorkflowStartedEvent`  – arbetsflödeskörningen börjar
- `WorkflowOutputEvent` – arbetsflödet producerar ett resultat
- `WorkflowErrorEvent` – arbetsflödet stöter på ett fel
- `ExecutorInvokeEvent`  – exekveraren börjar bearbeta
- `ExecutorCompleteEvent`  – exekveraren har slutfört bearbetningen
- `RequestInfoEvent` – en förfrågan skickas

## Avancerade MAF-mönster

Avsnitten ovan behandlar de viktigaste begreppen i Microsoft Agent Framework. När du bygger mer komplexa agenter bör du överväga följande avancerade mönster:

- **Sammansättning av mellanprogramvara**: Kedja flera hanterare för mellanprogramvara (loggning, autentisering, hastighetsbegränsning) med funktions- och chattmellanprogramvara för detaljerad kontroll över agentens beteende.
- **Kontrollpunkter i arbetsflöden**: Använd arbetsflödeshändelser och serialisering för att spara och återuppta agentprocesser som körs under lång tid.
- **Dynamiskt verktygsval**: Kombinera RAG över verktygsbeskrivningar med MAF:s verktygsregistrering för att bara visa relevanta verktyg för varje fråga.
- **Överlämning mellan flera agenter**: Använd arbetsflödeskanter och villkorsstyrd dirigering för att samordna överlämningar mellan specialiserade agenter.

## Värdbaserade LangChain- / LangGraph-agenter i Microsoft Foundry

Microsoft Agent Framework är **interoperabelt mellan ramverk** – du är inte begränsad till agenter som skrivits med MAF. Om du redan har byggt en agent med **LangChain** eller **LangGraph** kan du köra den som en **agent med värdtjänst i Microsoft Foundry**, så att Foundry hanterar körmiljö, sessioner, skalning, identitet och protokollslutpunkter åt dig, samtidigt som agentlogiken ligger kvar i LangGraph.

Detta görs med paketet `langchain_azure_ai.agents.hosting`, som exponerar en kompilerad LangGraph-graf via samma protokoll som Foundrys agenter med värdtjänst använder.

**1. Installera tillägget för värdtjänsten:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tillägget `hosting` installerar Foundrys protokollbibliotek: `azure-ai-agentserver-responses` (den OpenAI-kompatibla slutpunkten `/responses`) och `azure-ai-agentserver-invocations` (den generiska slutpunkten `/invocations`).

**2. Välj ett värdprotokoll:**

| Protokoll | Värdklass | Slutpunkt | Använd när |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du vill ha OpenAI-kompatibel chatt, strömning, svarshistorik och konversationstrådning – det rekommenderade standardvalet för konversationsagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du behöver ett anpassat JSON-format, en slutpunkt av webhook-typ eller icke-konversationsbaserad bearbetning. |

Eftersom **Responses API är det primära API:et för agentbaserad utveckling i Foundry** bör du börja med `ResponsesHostServer` för de flesta agenter.

**3. Konfigurera miljövariabler** (`az login` först så att `DefaultAzureCredential` kan autentisera):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

När agenten senare körs som en agent med värdtjänst i Foundry lägger plattformen automatiskt till `FOUNDRY_PROJECT_ENDPOINT`.

**4. Exponera en LangGraph-agent via Responses-protokollet:**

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

Kör den lokalt med `python main.py` och skicka sedan en Responses-begäran till `http://localhost:8088/responses`.

**Viktiga beteenden:**

- **Konversationer**: Klienter fortsätter en konversation genom att skicka `previous_response_id` eller ett `conversation`-ID. Om grafen har kompilerats med en LangGraph-kontrollpunktshanterare kopplar Foundry konversationstillståndet till kontrollpunkten (använd en beständig kontrollpunktshanterare i produktion; `MemorySaver` fungerar bra för lokal testning).
- **Människa i loopen**: Om grafen använder LangGraph `interrupt()` visar `ResponsesHostServer` det väntande avbrottet som ett Responses-objekt av typen `function_call` / `mcp_approval_request`, och klienter återupptar med ett matchande `function_call_output` / `mcp_approval_response`.
- **Distribuera till Foundry**: Det här lokala exemplet med `ResponsesHostServer` är inte i sig en distributionsmall för Foundry. Följ den aktuella [snabbstartsguiden för agenter med värdtjänst](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) för en faktisk distribution, välj dess LangChain-/LangGraph-väg och använd det underhållna [exemplet på en Foundry-agent med värdtjänst](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Distributionen kräver rollen **Foundry Project Manager** och ytterligare projektförutsättningar. Granska mallen innan du etablerar resurser.

En körbar lokal version av det här exemplet finns i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Se [Värd för LangGraph-agenter som Foundry-värdagenter](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) för en fullständig genomgång av värdtjänsten för LangGraph, inklusive protokollet Invocations, anpassade begärandescheman och felsökning.

## Kodexempel 

Kodexempel för Microsoft Agent Framework finns i det här arkivet under filerna `xx-python-agent-framework` och `xx-dotnet-agent-framework`.

## Har du fler frågor om Microsoft Agent Framework?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.
## Föregående lektion

[Minne för AI-agenter](../13-agent-memory/README.md)

## Nästa lektion

[Bygga agenter för datoranvändning (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->