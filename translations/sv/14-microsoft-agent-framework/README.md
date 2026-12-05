# Utforska Microsoft Agent Framework

![Agent Framework](../../../translated_images/sv/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

Denna lektion kommer att täcka:

- Förstå Microsoft Agent Framework: Viktiga funktioner och värde  
- Utforska de nyckelbegrepp som finns i Microsoft Agent Framework
- Avancerade MAF-mönster: Arbetsflöden, middleware och minne

## Lärandemål

Efter att ha slutfört denna lektion kommer du att veta hur du:

- Skapar produktionsklara AI-agenter med Microsoft Agent Framework
- Använder kärnfunktionerna i Microsoft Agent Framework för dina agentbaserade användningsfall
- Använder avancerade mönster inklusive arbetsflöden, middleware och observerbarhet

## Kodexempel 

Kodexempel för [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finns i detta repository under filerna `xx-python-agent-framework` och `xx-dotnet-agent-framework`.

## Förstå Microsoft Agent Framework

![Framework Intro](../../../translated_images/sv/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) är Microsofts enhetliga ramverk för att bygga AI-agenter. Det erbjuder flexibilitet för att hantera den stora variation av agentbaserade användningsfall som ses i både produktions- och forskningsmiljöer inklusive:

- **Sekventiell agentorkestrering** i scenarier där steg-för-steg arbetsflöden behövs.
- **Samtidig orkestrering** i scenarier där agenter behöver utföra uppgifter samtidigt.
- **Gruppchattorskestrering** i scenarier där agenter kan samarbeta på en uppgift.
- **Överlämningsorkestrering** i scenarier där agenter lämnar över uppgifter till varandra när deluppgifterna är klara.
- **Magnetisk orkestrering** i scenarier där en chefagent skapar och ändrar en uppgiftslista och hanterar koordineringen av underagenter för att slutföra uppgiften.

För att leverera AI-agenter i produktion, har MAF också inkluderat funktioner för:

- **Observerbarhet** genom användning av OpenTelemetry där varje handling av AI-agenten inklusive verktygsanrop, orkestreringssteg, resonemangsflöden och prestandaövervakning via Microsoft Foundry-instrumentpaneler.
- **Säkerhet** genom att köra agenterna lokalt i Microsoft Foundry vilket inkluderar säkerhetskontroller såsom rollbaserad åtkomst, hantering av privata data och inbyggd innehållssäkerhet.
- **Hållbarhet** eftersom agenttrådar och arbetsflöden kan pausas, återupptas och återhämta sig från fel vilket möjliggör processer som körs under längre tid.
- **Kontroll** eftersom arbetsflöden med mänsklig insyn stöds där uppgifter markeras som kräver mänskligt godkännande.

Microsoft Agent Framework fokuserar också på att vara interoperabel genom att:

- **Varit molnoberoende** - Agenter kan köras i containrar, lokalt och över flera olika moln.
- **Varit leverantörsoberoende** - Agenter kan skapas via ditt föredragna SDK inklusive Azure OpenAI och OpenAI.
- **Integrera öppna standarder** - Agenter kan använda protokoll som Agent-to-Agent(A2A) och Model Context Protocol (MCP) för att upptäcka och använda andra agenter och verktyg.
- **Plugins och anslutningar** - Anslutningar kan göras till data- och minnestjänster såsom Microsoft Fabric, SharePoint, Pinecone och Qdrant.

Låt oss titta på hur dessa funktioner tillämpas på några av kärnbegreppen i Microsoft Agent Framework.

Kör din Microsoft Agent Framework-kod lokalt, distribuera den till Microsoft Foundry som en värdagent, eller anslut den till en Foundry prompt-agent. Att använda en prompt-agent innebär att Foundry kör agentens orkestrering; att distribuera en värdagent innebär att din kod hanterar orkestreringen medan Foundry ansvarar för hosting. Granska [Microsoft agenttyper i översikt i Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) för att särskilja ditt ramverksval från dina runtime- och hostingval.

## Nyckelbegrepp i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/sv/agent-components.410a06daf87b4fef.webp)

**Skapa agenter**

Agentskapande görs genom att definiera inferenstjänsten (LLM-leverantören), en
uppsättning instruktioner för AI-agenten att följa, och en tilldelad `name`.
Installera kursens beroenden och konfigurera ditt Microsoft Foundry-projekt
med hjälp av [kursuppsättningsguiden](../00-course-setup/README.md) innan du kör
dessa exempel.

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

För en fristående Azure OpenAI-endpoint, se [Lektion 2 Azure OpenAI-exempel](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Om du även använder OpenAI, ställ in `OPENAI_API_KEY` i din miljö. `OpenAIChatClient`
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

För en OpenAI-kompatibel Chat Completions-endpoint, ange dess bas-URL och modell.
Detta [MiniMax](https://platform.minimaxi.com/) exempel kräver också `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

För fjärragenter som använder A2A-protokollet, se [Lektion 11 A2A-exempel](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Köra agenter**

Använd `agent.run()` för ett komplett svar. För att ta emot uppdateringar när de anländer,
iterera över `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Varje agentkörning kan också ha alternativ för att anpassa parametrar som `max_tokens` som agenten använder, `tools` som agenten kan anropa, och till och med `model` själv som används för agenten.

Detta är användbart i fall där specifika modeller eller verktyg krävs för att slutföra en användares uppgift.

**Verktyg**

Verktyg kan definieras både vid agentdefinition:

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

och även vid körning av agenten:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent-sessioner**

Använd `agent.create_session()` och skicka samma session till varje körning för att behålla
konversationstillstånd över flera turer. En körning utan session delar inte kontext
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

**Agent-middleware**

Agenter interagerar med verktyg och LLM:er för att slutföra användarens uppgifter. I vissa scenarier vill vi utföra eller spåra mellan dessa interaktioner. Agent-middleware gör detta möjligt genom:

*Funktionsmiddleware*

Denna middleware tillåter oss att utföra en åtgärd mellan agenten och en funktion/verktyg som den kommer att anropa. Ett exempel på när detta skulle användas är om du vill logga funktionsanropet.

I koden nedan definierar `next` om nästa middleware eller själva funktionen ska anropas.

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

*Chattmiddleware*

Denna middleware gör det möjligt att utföra eller logga en åtgärd mellan agenten och förfrågningarna mellan LLM.

Den här innehåller viktig information såsom `messages` som skickas till AI-tjänsten.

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

Som behandlats i `Agentic Memory`-lektionen, är minne ett viktigt element för att möjliggöra agentens funktion över olika kontexter. MAF erbjuder flera olika typer av minnen:

*Minneslagring i minnet*

Detta är minnet som lagras i sessioner under applikationens körning.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistenta meddelanden*

Detta minne används för att lagra konversationshistorik över olika sessioner. Det definieras med hjälp av `chat_message_store_factory`:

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

Detta minne läggs till kontexten innan agenter körs. Dessa minnen kan lagras i externa tjänster såsom mem0:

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

Observerbarhet är viktigt för att bygga pålitliga och underhållbara agentbaserade system. MAF integreras med OpenTelemetry för att tillhandahålla spårning och mätare för bättre observerbarhet.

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

MAF erbjuder arbetsflöden som är fördefinierade steg för att slutföra en uppgift och inkluderar AI-agenter som komponenter i dessa steg.

Arbetsflöden består av olika komponenter som möjliggör bättre kontrollflöde. Arbetsflöden möjliggör också **multi-agent orkestrering** och **checkpoints** för att spara arbetsflödets tillstånd.

Kärnkomponenterna i ett arbetsflöde är:

**Utförare**

Utförare tar emot indata-meddelanden, utför sina tilldelade uppgifter, och producerar sedan ett utdata-meddelande. Detta driver arbetsflödet framåt mot att slutföra den större uppgiften. Utförare kan vara antingen AI-agent eller anpassad logik.

**Kanter**

Kanter används för att definiera flödet av meddelanden i ett arbetsflöde. Dessa kan vara:

*Direkta kanter* - Enkla en-till-en-anslutningar mellan utförare:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Villkorade kanter* - Aktiveras efter att vissa villkor är uppfyllda. Till exempel, när hotellrum är otillgängliga, kan en utförare föreslå andra alternativ.

*Switch-case kanter* - Dirigerar meddelanden till olika utförare baserat på definierade villkor. Till exempel, om en resekund har prioriterad åtkomst hanteras deras uppgifter genom ett annat arbetsflöde.

*Fan-out kanter* - Skickar ett meddelande till flera mål.

*Fan-in kanter* - Samlar flera meddelanden från olika utförare och skickar till ett mål.

**Händelser**

För att erbjuda bättre observerbarhet i arbetsflöden, erbjuder MAF inbyggda händelser för exekvering inklusive:

- `WorkflowStartedEvent`  - Arbetsflödesexekvering börjar
- `WorkflowOutputEvent` - Arbetsflöde producerar ett utdata
- `WorkflowErrorEvent` - Arbetsflöde stöter på ett fel
- `ExecutorInvokeEvent`  - Utförare börjar behandla
- `ExecutorCompleteEvent`  - Utförare slutför behandling
- `RequestInfoEvent` - En förfrågan skickas

## Avancerade MAF-mönster

Sektionerna ovan täcker nyckelbegrepp i Microsoft Agent Framework. När du bygger mer komplexa agenter, här är några avancerade mönster att överväga:

- **Middleware-komposition**: Kjedja flera middleware-hanterare (loggning, autentisering, hastighetsbegränsning) med funktions- och chattmiddleware för finjusterad kontroll över agentens beteende.
- **Arbetsflödes-checkpointing**: Använd arbetsflödeshändelser och serialisering för att spara och återuppta långvariga agentprocesser.
- **Dynamiskt verktygsval**: Kombinera RAG över verktygsbeskrivningar med MAF:s verktygsregistrering för att endast presentera relevanta verktyg per fråga.
- **Multi-agent överlämning**: Använd arbetsflödeskanter och villkorad dirigering för att orkestrera överlämningar mellan specialiserade agenter.

## Hostning av LangChain / LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework är **ramverksinteroperabelt** — du är inte begränsad till agenter skrivna med MAF. Om du redan har en agent byggd med **LangChain** eller **LangGraph**, kan du köra den som en **Microsoft Foundry värdagent** så att Foundry hanterar runtime, sessioner, skalning, identitet och protokollendpoints åt dig, medan din agentlogik förblir i LangGraph.

Detta görs med `langchain_azure_ai.agents.hosting`-paketet, som exponerar en kompilerad LangGraph-graf över samma protokoll som Foundry värdagenter använder.

**1. Installera hosting-extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` extra installerar Foundry-protokollbiblioteken: `azure-ai-agentserver-responses` (den OpenAI-kompatibla `/responses`-endpointen) och `azure-ai-agentserver-invocations` (den generiska `/invocations`-endpointen).

**2. Välj ett hosting-protokoll:**

| Protokoll | Hostklass | Endpoint | Används när |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du vill ha OpenAI-kompatibel chatt, streaming, svarshistorik, och konversationstrådar — den rekommenderade standarden för konversationsagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du behöver en anpassad JSON-form, en webhook-liknande endpoint, eller icke-konversationsbaserad bearbetning. |

Eftersom **Responses API är det primära API:et för agentstilutveckling i Foundry**, börja med `ResponsesHostServer` för de flesta agenter.

**3. Konfigurera miljövariabler** (`az login` först så att `DefaultAzureCredential` kan autentisera):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

När agenten senare körs som en värdagent i Foundry injicerar plattformen `FOUNDRY_PROJECT_ENDPOINT` automatiskt.

**4. Exponera en LangGraph-agent över Responses-protokollet:**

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

Kör den lokalt med `python main.py`, skicka sedan en Responses-förfrågan till `http://localhost:8088/responses`.

**Viktiga beteenden:**

- **Samtal**: Klienter fortsätter en konversation genom att skicka `previous_response_id` eller en `conversation` ID. Om din graf är kompilerad med en LangGraph-checkpointer, kopplar Foundry konversationstillståndet till checkpointen (använd en hållbar checkpointer i produktion; `MemorySaver` är okej för lokal testning).
- **Människa-i-slingan**: Om din graf använder LangGraph `interrupt()`, visar `ResponsesHostServer` den väntande avbrottet som en Responses `function_call` / `mcp_approval_request`-post, och klienter återupptar med en matchande `function_call_output` / `mcp_approval_response`.
- **Distribuera till Foundry**: Använd Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokalt, kräver Docker), sedan `azd provision` och `azd deploy`. Värdagentdistribution kräver rollen **Foundry Project Manager**.

En körbar version av detta exempel finns i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). För fullständig genomgång (Invocations-protokoll, anpassade förfrågningsscheman och felsökning), se [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodexempel 

Kodexempel för Microsoft Agent Framework finns i detta arkiv under filerna `xx-python-agent-framework` och `xx-dotnet-agent-framework`.

## Fler frågor om Microsoft Agent Framework?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra elever, delta i kontorstider och få dina frågor om AI-agenter besvarade.
## Föregående lektion

[Minnet för AI-agenter](../13-agent-memory/README.md)

## Nästa lektion

[Bygga agenter för datoranvändning (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->