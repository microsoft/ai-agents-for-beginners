# Utforska Microsoft Agent Framework

![Agentramverk](../../../translated_images/sv/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

Den här lektionen behandlar:

- Förstå Microsoft Agent Framework: viktiga funktioner och värde  
- Utforska de grundläggande begreppen i Microsoft Agent Framework
- Avancerade MAF-mönster: arbetsflöden, middleware och minne

## Lärandemål

När du har slutfört den här lektionen vet du hur du:

- Bygger produktionsklara AI-agenter med Microsoft Agent Framework
- Tillämpa kärnfunktionerna i Microsoft Agent Framework på dina agentbaserade användningsfall
- Använder avancerade mönster, däribland arbetsflöden, middleware och observerbarhet

## Kodexempel 

Kodexempel för [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finns i det här arkivet i filerna `xx-python-agent-framework` och `xx-dotnet-agent-framework`.

## Förstå Microsoft Agent Framework

![Introduktion till ramverket](../../../translated_images/sv/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) är Microsofts enhetliga ramverk för att bygga AI-agenter. Det erbjuder flexibilitet för att hantera de många olika agentbaserade användningsfall som förekommer i både produktions- och forskningsmiljöer, bland annat:

- **Sekventiell agentorkestrering** i situationer där arbetsflöden steg för steg behövs.
- **Samtidig orkestrering** i situationer där agenter behöver slutföra uppgifter samtidigt.
- **Gruppchattorkestrering** i situationer där agenter kan samarbeta kring en och samma uppgift.
- **Överlämningsorkestrering** i situationer där agenter överlämnar uppgiften till varandra när deluppgifterna slutförs.
- **Magnetisk orkestrering** i situationer där en manageragent skapar och ändrar en uppgiftslista samt samordnar underagenter för att slutföra uppgiften.

För att leverera AI-agenter i produktion innehåller MAF även funktioner för:

- **Observerbarhet** genom användning av OpenTelemetry, där varje åtgärd som AI-agenten utför spåras, inklusive verktygsanrop, orkestreringssteg och resonemangsförlopp, samt prestandaövervakning via Microsoft Foundry-instrumentpaneler.
- **Säkerhet** genom att agenter körs direkt på Microsoft Foundry, som innehåller säkerhetskontroller såsom rollbaserad åtkomst, hantering av privata data och inbyggd innehållssäkerhet.
- **Hållbarhet** eftersom agenttrådar och arbetsflöden kan pausas, återupptas och återställas efter fel, vilket möjliggör längre processer.
- **Kontroll** genom stöd för arbetsflöden med mänsklig medverkan, där uppgifter markeras som sådana som kräver mänskligt godkännande.

Microsoft Agent Framework fokuserar också på interoperabilitet genom att:

- **Vara molnoberoende** – agenter kan köras i containrar, lokalt och i flera olika moln.
- **Vara leverantörsoberoende** – agenter kan skapas med ditt föredragna SDK, inklusive Azure OpenAI och OpenAI
- **Integrera öppna standarder** – agenter kan använda protokoll som Agent-to-Agent(A2A) och Model Context Protocol (MCP) för att hitta och använda andra agenter och verktyg.
- **Plugin-program och anslutningsprogram** – anslutningar kan göras till data- och minnestjänster som Microsoft Fabric, SharePoint, Pinecone och Qdrant.

Nu ska vi titta på hur dessa funktioner tillämpas på några av Microsoft Agent Frameworks grundläggande begrepp.

Kör din Microsoft Agent Framework-kod lokalt, distribuera den till Microsoft Foundry som en agent med värdtjänst eller anslut den till en Foundry-promptagent. Om du använder en promptagent sköter Foundry orkestreringen för den agenten. Om du distribuerar en agent med värdtjänst äger din kod orkestreringen, medan Foundry hanterar värdtjänsten. Läs [Microsoft-agenttyper i korthet i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) för att skilja ditt val av ramverk från dina val av körmiljö och värdtjänst.

## Grundläggande begrepp i Microsoft Agent Framework

### Agenter

![Agentramverk](../../../translated_images/sv/agent-components.410a06daf87b4fef.webp)

**Skapa agenter**

Agenter skapas genom att definiera inferenstjänsten (LLM-leverantören), en
uppsättning instruktioner som AI-agenten ska följa och en tilldelad `name`.
Installera kursens beroenden och konfigurera ditt Microsoft Foundry-projekt
med hjälp av [kursens installationsguide](../00-course-setup/README.md) innan du kör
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

Om du använder en fristående Azure OpenAI-slutpunkt kan du läsa [Azure OpenAI-exemplet i lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework innehåller också två OpenAI-klienter. Skillnaden mellan dem är vilket
API de anropar:

• **`OpenAIChatClient`**: Använder Responses API, det nyare API som kursen använder för agenter och verktyg.

• **`OpenAIChatCompletionClient`**: Använder Chat Completions API, det äldre API:t för att ”skicka meddelanden och få ett meddelande tillbaka” som många befintliga appar fortfarande använder.

I den här kursen ansluter båda klienterna till en modelldistribution i Microsoft Foundry. Du skickar
dem `azure_endpoint` och `credential`, med värdena `AZURE_OPENAI_ENDPOINT` och
`AZURE_OPENAI_DEPLOYMENT` från [kursens installationsguide](../00-course-setup/README.md):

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

Om du är osäker på vilken du ska välja väljer du `OpenAIChatClient`. Värdet `model` är
namnet på din Foundry-distribution, så det följer
[Foundrys schema för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
snarare än OpenAI:s.

För en OpenAI-kompatibel Chat Completions-slutpunkt anger du dess bas-URL och modell.
Det här [MiniMax](https://platform.minimaxi.com/)-exemplet kräver även `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

För fjärragenter som använder A2A-protokollet kan du läsa [A2A-exemplet i lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Köra agenter**

Använd `agent.run()` för ett fullständigt svar. Om du vill ta emot uppdateringar efter hand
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

Varje agentkörning kan också ha alternativ för att anpassa parametrar, till exempel `max_tokens` som används av agenten, `tools` som agenten kan anropa och till och med själva `model` som används för agenten.

Detta är användbart när specifika modeller eller verktyg krävs för att slutföra en användares uppgift.

**Verktyg**

Verktyg kan definieras när agenten definieras:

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

och även när agenten körs:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsessioner**

Använd `agent.create_session()` och skicka samma session till varje körning för att bevara
konversationstillståndet mellan olika turer. En körning utan session delar inte kontext
med en senare körning.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan sedan serialisera sessionen för att spara den och använda den senare:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent-middleware**

Agenter interagerar med verktyg och LLM:er för att slutföra användarens uppgifter. I vissa situationer vill vi utföra eller spåra åtgärder däremellan. Agent-middleware gör det möjligt med:

*Funktions-middleware*

Den här middleware-komponenten gör att vi kan utföra en åtgärd mellan agenten och en funktion/ett verktyg som den ska anropa. Ett exempel på när detta kan användas är om du vill logga funktionsanropet.

I koden nedan anger `next` om nästa middleware-komponent eller själva funktionen ska anropas.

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

*Chatt-middleware*

Den här middleware-komponenten gör att vi kan utföra eller logga en åtgärd mellan agenten och begärandena till LLM:en.

Här ingår viktig information, till exempel `messages` som skickas till AI-tjänsten.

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

**Agentminne**

I [lektionen om agentminne](../13-agent-memory/README.md) såg du varför minne är viktigt:
det gör att en agent kan komma ihåg vad du har berättat, så att du inte behöver upprepa dig.
Microsoft Agent Framework ger dig tre byggstenar för minne, och var och en
bygger vidare på den föregående. Du behöver inte använda alla tre på en gång. Börja med sessioner och
lägg till de andra när agenten behöver dem.

*Korttidsminne med sessioner*

En **session** innehåller historiken för en konversation. Tänk på den som en anteckningsbok som agenten
använder medan ni pratar. Du såg sessioner i avsnittet Agentsessioner ovan:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Du behöver inte konfigurera något mer. Agent Framework sparar meddelandena åt dig i sessionen
med hjälp av en inbyggd **historikleverantör** (en komponent som läser in och sparar meddelanden)
som heter `InMemoryHistoryProvider`. Den här anteckningsboken finns bara kvar medan programmet körs.

*Spara en konversation för senare*

Om du vill fortsätta en konversation efter att appen startats om sparar du sessionen och läser in den igen.
`to_dict()` omvandlar sessionen, inklusive dess historik, till vanliga data som du kan lagra som JSON:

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

Agenten kan svara ”Lissabon” eftersom den återställda sessionen fortfarande innehåller de tidigare
meddelandena. En riktig app skulle vanligtvis lagra en sparad session per användare i en databas i stället
för i en lokal fil.

*Långtidsminne med kontextleverantörer*

Ibland bör en agent komma ihåg en uppgift mellan *olika* konversationer, till exempel en
resenärs favoritplats. En **kontextleverantör** hanterar detta. Det är en liten klass med
två krokar som Agent Framework anropar vid varje körning:

• **`before_run`**: Körs innan modellen anropas. Använd den för att lägga till sådant agenten bör komma ihåg, till exempel ”Den här resenären föredrar en fönsterplats”.

• **`after_run`**: Körs efter att modellen har svarat. Använd den för att hitta nya uppgifter som är värda att spara.

Här är en liten leverantör som kommer ihåg en typ av preferens:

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

Om du vill använda den skickar du leverantören till `as_agent()` tillsammans med samma `client` som du skapade i
början av den här lektionen:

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

Den andra körningen startar en ny session, så den kan inte se den första konversationen. Agenten
föreslår ändå en fönsterplats eftersom `before_run` lade till den sparade preferensen
i instruktionerna. Sessioner fungerar också som tidigare: Agent Framework lägger automatiskt till sin
inbyggda historikleverantör om du inte anger en egen.

I det här exemplet lagras preferenser i minnet för alla användare, vilket fungerar bra för inlärning.
I en riktig app skulle du spara dem per användare i en databas. Färdiga minnestjänster kan anslutas
på samma sätt. Det valfria paketet `agent-framework-mem0` (en förhandsversion
när detta skrivs) innehåller till exempel `Mem0ContextProvider`, som lagrar minnen i
[Mem0](../13-agent-memory/README.md#mem0).

**Agentobserverbarhet**

Observerbarhet är viktigt för att bygga tillförlitliga agentbaserade system som är enkla att underhålla. MAF integreras med OpenTelemetry för att tillhandahålla spårning och mätvärden som förbättrar observerbarheten.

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

Arbetsflöden består av olika komponenter som ger bättre kontroll över flödet. Arbetsflöden möjliggör även **orkestrering av flera agenter** och **kontrollpunkter** för att spara arbetsflödestillstånd.

De grundläggande komponenterna i ett arbetsflöde är:

**Exekverare**

Exekverare tar emot indatameddelanden, utför sina tilldelade uppgifter och skapar sedan ett utdatameddelande. På så sätt förs arbetsflödet framåt mot slutförandet av den större uppgiften. Exekverare kan vara antingen AI-agenter eller anpassad logik.

**Kanter**

Kanter används för att definiera meddelandeflödet i ett arbetsflöde. De kan vara:

*Direkta kanter* – Enkla en-till-en-anslutningar mellan exekverare:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Villkorliga kanter* – Aktiveras när ett visst villkor uppfylls. Om hotellrum till exempel inte är tillgängliga kan en exekverare föreslå andra alternativ.

*Switch-case-kanter* – Dirigerar meddelanden till olika exekverare utifrån definierade villkor. Om en resenär till exempel har prioriterad åtkomst hanteras uppgifterna i ett annat arbetsflöde.

*Fan-out-kanter* – Skickar ett meddelande till flera mål.

*Fan-in-kanter* – Samlar in flera meddelanden från olika exekverare och skickar dem till ett mål.

**Händelser**

Kontrollera `event.type` för varje `WorkflowEvent` för att se vad som hände:

- `started` – Arbetsflödeskörningen börjar
- `output` – Arbetsflödet skapar ett utdataresultat i `event.data`
- `failed` – Arbetsflödet avslutas med ett fel
- `executor_invoked` – En exekverare börjar bearbeta
- `executor_completed` – En exekverare slutför bearbetningen
- `request_info` – En exekverare begär indata. Använd `event.request_id` för att skicka svaret.

## Avancerade MAF-mönster

Avsnitten ovan behandlar de grundläggande begreppen i Microsoft Agent Framework. När du bygger mer komplexa agenter kan du överväga följande avancerade mönster:

- **Sammansättning av middleware**: Kedja flera middleware-hanterare (loggning, autentisering, hastighetsbegränsning) med funktions- och chatt-middleware för detaljerad kontroll över agentens beteende.
- **Kontrollpunkter i arbetsflöden**: Använd arbetsflödeshändelser och serialisering för att spara och återuppta långvariga agentprocesser.
- **Dynamiskt verktygsval**: Kombinera RAG över verktygsbeskrivningar med MAF:s verktygsregistrering för att bara visa relevanta verktyg för varje fråga.
- **Överlämning mellan flera agenter**: Använd arbetsflödeskanter och villkorsstyrd dirigering för att samordna överlämningar mellan specialiserade agenter.

## Värdtjänst för LangChain-/LangGraph-agenter på Microsoft Foundry

Microsoft Agent Framework är **interoperabelt mellan ramverk** — du är inte begränsad till agenter som är skrivna med MAF. Om du redan har en agent som är byggd med **LangChain** eller **LangGraph**, kan du köra den som en **Microsoft Foundry-värdagent** så att Foundry hanterar körmiljön, sessionerna, skalningen, identiteten och protokollslutpunkterna åt dig, medan agentlogiken förblir i LangGraph.

Detta görs med paketet `langchain_azure_ai.agents.hosting`, som exponerar en kompilerad LangGraph-graf via samma protokoll som Foundrys värdagenter använder.

**1. Installera värdtillägget:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tillägget `hosting` installerar Foundrys protokollbibliotek: `azure-ai-agentserver-responses` (den OpenAI-kompatibla slutpunkten `/responses`) och `azure-ai-agentserver-invocations` (den generiska slutpunkten `/invocations`).

**2. Välj ett värdprotokoll:**

| Protokoll | Värdklass | Slutpunkt | Använd när |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du vill ha OpenAI-kompatibel chatt, strömning, svarshistorik och konversationstrådning — det rekommenderade standardvalet för konversationsagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du behöver en anpassad JSON-struktur, en webhook-liknande slutpunkt eller icke-konversationell bearbetning. |

Eftersom **Responses API är det primära API:et för agentbaserad utveckling i Foundry** bör du börja med `ResponsesHostServer` för de flesta agenter.

**3. Konfigurera miljövariabler** (`az login` först så att `DefaultAzureCredential` kan autentisera):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

När agenten senare körs som en värdagent i Foundry injicerar plattformen `FOUNDRY_PROJECT_ENDPOINT` automatiskt.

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

- **Konversationer**: Klienter fortsätter en konversation genom att skicka `previous_response_id` eller ett `conversation`-ID. Om din graf kompileras med en LangGraph-kontrollpunktshanterare kopplar Foundry konversationstillståndet till kontrollpunkten (använd en beständig kontrollpunktshanterare i produktion; `MemorySaver` fungerar bra för lokal testning).
- **Människa i loopen**: Om din graf använder LangGraphs `interrupt()` visar `ResponsesHostServer` det väntande avbrottet som ett Responses-objekt av typen `function_call` / `mcp_approval_request`, och klienter återupptar med ett matchande `function_call_output` / `mcp_approval_response`.
- **Distribuera till Foundry**: Det här lokala `ResponsesHostServer`-exemplet är inte i sig en distributionsmall för Foundry. För en faktisk distribution följer du den aktuella [snabbstarten för värdagenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), väljer sökvägen för LangChain/LangGraph och använder det underhållna [exemplet på en Foundry-värdagent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Distributionen kräver rollen **Foundry Project Manager** och ytterligare projektförutsättningar; granska mallen innan du etablerar resurser.

En körbar lokal version av det här exemplet finns i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Den fullständiga genomgången av värdhantering för LangGraph, inklusive Invocations-protokollet, anpassade begärandescheman och felsökning, finns i [Värdhantera LangGraph-agenter som Foundry-värdagenter](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodexempel 

Kodexempel för Microsoft Agent Framework finns i det här arkivet under filerna `xx-python-agent-framework` och `xx-dotnet-agent-framework`.

## Har du fler frågor om Microsoft Agent Framework?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.
## Föregående lektion

[Minne för AI-agenter](../13-agent-memory/README.md)

## Nästa lektion

[Bygga datoranvändande agenter (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->