# Utforska Microsoft Agent Framework

![Agent Framework](../../../translated_images/sv/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduktion

I den här lektionen går vi igenom:

- Förstå Microsoft Agent Framework: viktiga funktioner och värde  
- Utforska de centrala begreppen i Microsoft Agent Framework
- Avancerade MAF-mönster: arbetsflöden, middleware och minne

## Lärandemål

När du har slutfört den här lektionen vet du hur du kan:

- Bygga produktionsklara AI-agenter med Microsoft Agent Framework
- Använda de centrala funktionerna i Microsoft Agent Framework för dina agentbaserade användningsfall
- Använda avancerade mönster, inklusive arbetsflöden, middleware och observerbarhet

## Kodexempel 

Kodexempel för [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finns i det här arkivet under `xx-python-agent-framework` och `xx-dotnet-agent-framework` filer.

## Förstå Microsoft Agent Framework

![Introduktion till ramverket](../../../translated_images/sv/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) är Microsofts enhetliga ramverk för att bygga AI-agenter. Det erbjuder flexibilitet för att hantera de många olika agentbaserade användningsfall som förekommer både i produktions- och forskningsmiljöer, bland annat:

- **Sekventiell agentorkestrering** i situationer där arbetsflöden i flera steg behövs.
- **Samtidig orkestrering** i situationer där agenter behöver utföra uppgifter samtidigt.
- **Gruppchattorkestrering** i situationer där agenter kan samarbeta kring en uppgift.
- **Överlämningsorkestrering** i situationer där agenter lämnar över uppgiften till varandra allteftersom deluppgifterna slutförs.
- **Magnetisk orkestrering** i situationer där en hanteraragent skapar och ändrar en uppgiftslista och samordnar underagenterna så att uppgiften slutförs.

För att kunna leverera AI-agenter i produktion har MAF även funktioner för:

- **Observerbarhet** genom användning av OpenTelemetry, där varje åtgärd som AI-agenten utför kan följas, inklusive verktygsanrop, orkestreringssteg och resonemangsförlopp, samt prestandaövervakning via Microsoft Foundry-instrumentpaneler.
- **Säkerhet** genom att agenter körs inbyggt i Microsoft Foundry, som innehåller säkerhetskontroller såsom rollbaserad åtkomst, hantering av privata data och inbyggt innehållsskydd.
- **Robusthet** eftersom agenttrådar och arbetsflöden kan pausas, återupptas och återställas efter fel, vilket möjliggör processer som körs under längre tid.
- **Kontroll** eftersom arbetsflöden med människa i loopen stöds, där uppgifter markeras som sådana som kräver mänskligt godkännande.

Microsoft Agent Framework fokuserar också på interoperabilitet genom att:

- **vara molnoberoende** – Agenter kan köras i containrar, lokalt och i flera olika moln.
- **vara leverantörsoberoende** – Agenter kan skapas med det SDK du föredrar, däribland Azure OpenAI och OpenAI
- **integrera öppna standarder** – Agenter kan använda protokoll som Agent-to-Agent(A2A) och Model Context Protocol (MCP) för att hitta och använda andra agenter och verktyg.
- **Plugin-program och anslutningsappar** – Anslutningar kan skapas till data- och minnestjänster som Microsoft Fabric, SharePoint, Pinecone och Qdrant.

Nu ska vi titta på hur dessa funktioner tillämpas på några av de centrala begreppen i Microsoft Agent Framework.

Kör Microsoft Agent Framework-koden lokalt, distribuera den till Microsoft Foundry som en agent med värdtjänst eller anslut den till en Foundry-promptagent. Om du använder en promptagent kör Foundry agentens orkestrering. Om du distribuerar en agent med värdtjänst ansvarar din kod för orkestreringen, medan Foundry hanterar värdtjänsten. Läs [en översikt över Microsofts agenttyper i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) för att skilja valet av ramverk från valet av körningsmiljö och värdtjänst.

## Centrala begrepp i Microsoft Agent Framework

### Agenter

![Agent Framework](../../../translated_images/sv/agent-components.410a06daf87b4fef.webp)

**Skapa agenter**

En agent skapas genom att definiera inferenstjänsten (LLM-leverantören), en
uppsättning instruktioner som AI-agenten ska följa och en tilldelad `name`.
Installera kursens beroenden och konfigurera Microsoft Foundry-projektet
med hjälp av [kursens konfigurationsguide](../00-course-setup/README.md) innan du kör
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

Information om en fristående Azure OpenAI-slutpunkt finns i [Azure OpenAI-exemplet i lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework innehåller även två OpenAI-klienter. Skillnaden mellan dem är vilket
API de anropar:

• **`OpenAIChatClient`**: Använder Responses API, det nyare API:t som kursen använder för agenter och verktyg.

• **`OpenAIChatCompletionClient`**: Använder Chat Completions API, det äldre API:t där man ”skickar meddelanden och får ett meddelande tillbaka”, som många befintliga appar fortfarande använder.

I den här kursen ansluter båda klienterna till en modelldistribution i Microsoft Foundry. Du skickar med
dem `azure_endpoint` och `credential`, med hjälp av `AZURE_OPENAI_ENDPOINT` och
`AZURE_OPENAI_DEPLOYMENT` värdena från [kursens konfigurationsguide](../00-course-setup/README.md):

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

Om du är osäker på vilken du ska välja, välj `OpenAIChatClient`. Värdet `model` är namnet på din Foundry-distribution och följer därför
schemat för utfasning av Foundry-modeller
[i stället för OpenAI:s.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
För en OpenAI-kompatibel Chat Completions-slutpunkt anger du basadressen och modellen.

Det här
MiniMax- [exemplet kräver också](https://platform.minimaxi.com/) För fjärragenter som använder A2A-protokollet, se `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A-exemplet i lektion 11 [Köra agenter](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Använd**

för ett fullständigt svar. Om du vill få uppdateringar allteftersom de kommer `agent.run()` itererar du över
Varje agentkörning kan också ha alternativ för att anpassa parametrar, till exempel `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

som används av agenten, `max_tokens` som agenten kan anropa och till och med `tools` själva `model` som används för agenten.

Det här är användbart när särskilda modeller eller verktyg krävs för att slutföra en användares uppgift.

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

Använd `agent.create_session()` och skicka samma session till varje körning för att behålla
samtalstillståndet mellan turerna. En körning utan session delar inte kontext
med en senare körning.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Du kan sedan serialisera sessionen och spara den för senare användning:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent-middleware**

Agenter samverkar med verktyg och LLM:er för att utföra användarens uppgifter. I vissa situationer vill vi utföra eller spåra åtgärder mellan dessa interaktioner. Agent-middleware gör det möjligt genom:

*Funktions-middleware*

Med den här middlewaren kan vi utföra en åtgärd mellan agenten och en funktions-/som den kommer att anropa. Ett exempel är när du vill logga funktionsanropet.

I koden nedan `next` avgör om nästa middleware eller själva funktionen ska anropas.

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

*Chatt-middleware*

Med den här middlewaren kan vi utföra eller logga en åtgärd mellan agenten och förfrågningarna till LLM:en.

Det här innehåller viktig information, till exempel `messages` som skickas till AI-tjänsten.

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

I lektionen om [agentminne](../13-agent-memory/README.md)såg du varför minnet är viktigt:
det gör att en agent kan komma ihåg vad du har berättat, så att du slipper upprepa dig.
Microsoft Agent Framework ger dig tre byggstenar för minne, där varje byggsten
bygger vidare på den föregående. Du behöver inte använda alla tre på en gång. Börja med sessioner och
lägg till de andra när agenten behöver dem.

*Korttidsminne med sessioner*

En **session** innehåller historiken för ett samtal. Tänk på den som ett anteckningsblock som agenten
använder medan ni pratar. Du såg sessioner tidigare i avsnittet Agentsessioner:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Du behöver inte konfigurera något extra. Agent Framework sparar meddelandena åt
dig i sessionen med hjälp av en inbyggd **historikprovider** (en komponent som läser in och sparar meddelanden)
som heter `InMemoryHistoryProvider`. Anteckningsblocket finns bara kvar medan programmet körs.

*Spara ett samtal för senare*

Om du vill fortsätta ett samtal efter att appen har startats om sparar du sessionen och läser in den igen.
`to_dict()` omvandlar sessionen, inklusive historiken, till vanliga data som du kan lagra som JSON:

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
meddelandena. I en riktig app skulle man vanligtvis spara en session per användare i en databas i stället
för i en lokal fil.

*Långtidsminne med kontextproviders*

Ibland bör en agent komma ihåg en uppgift mellan *olika* samtal, till exempel en
resenärs favoritplats. En **kontextprovider** hanterar detta. Det är en liten klass med
två hookar som Agent Framework anropar vid varje körning:

• **`before_run`**: Körs innan modellen anropas. Använd den för att lägga till det agenten bör komma ihåg, till exempel ”Den här resenären föredrar en fönsterplats”.

• **`after_run`**: Körs efter att modellen har svarat. Använd den för att hitta nya uppgifter som kan vara värda att spara.

Här är en enkel provider som kommer ihåg en typ av preferens:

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

Om du vill använda den skickar du providern till `as_agent()` med samma `client` som du skapade i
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

Den andra körningen startar en ny session, så den kan inte se det första samtalet. Agenten
föreslår ändå en fönsterplats, eftersom `before_run` lade till den sparade preferensen
i instruktionerna. Sessioner fungerar som vanligt: Agent Framework lägger automatiskt till sin
inbyggda historikprovider om du inte anger en egen.

Det här exemplet sparar preferenser i minnet för alla användare, vilket fungerar bra för inlärning.
I en riktig app skulle du spara dem per användare i en databas. Färdiga minnestjänster kan kopplas in
på samma sätt. Till exempel tillhandahåller det valfria `agent-framework-mem0` paketet (en förhandsversion
när detta skrivs) , som lagrar minnen i `Mem0ContextProvider`,
[Mem0](../13-agent-memory/README.md#mem0).

**Agentobserverbarhet**

Observerbarhet är viktig för att bygga tillförlitliga och underhållbara agentbaserade system. MAF integreras med OpenTelemetry för att tillhandahålla spårning och mätvärden som förbättrar observerbarheten.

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

MAF erbjuder arbetsflöden med fördefinierade steg för att slutföra en uppgift och som inkluderar AI-agenter som komponenter i dessa steg.

Arbetsflöden består av olika komponenter som ger bättre kontroll över flödet. Arbetsflöden möjliggör också **orkestrering av flera agenter** och **kontrollpunkter** för att spara arbetsflödestillstånd.

De centrala komponenterna i ett arbetsflöde är:

**Exekverare**

Exekverare tar emot indatameddelanden, utför sina tilldelade uppgifter och producerar sedan ett utdatameddelande. Det för arbetsflödet framåt mot slutförandet av den övergripande uppgiften. Exekverare kan vara AI-agenter eller anpassad logik.

**Kanter**

Kanter används för att definiera meddelandeflödet i ett arbetsflöde. De kan vara:

*Direkta kanter* – Enkla en-till-en-anslutningar mellan exekverare:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Villkorsstyrda kanter* – Aktiveras när ett visst villkor uppfylls. Om hotellrum till exempel inte är tillgängliga kan en exekverare föreslå andra alternativ.

*Switch-case-kanter* – Dirigerar meddelanden till olika exekverare utifrån angivna villkor. Om en resenär till exempel har prioriterad åtkomst kan hens uppgifter hanteras i ett annat arbetsflöde.

*Fan-out-kanter* – Skickar ett meddelande till flera mål.

*Fan-in-kanter* – Samlar in flera meddelanden från olika exekverare och skickar dem till ett mål.

**Händelser**

För att förbättra observerbarheten i arbetsflöden erbjuder MAF inbyggda händelser för körning, bland annat:

- `WorkflowStartedEvent`  – Arbetsflödeskörningen startar
- `WorkflowOutputEvent` – Arbetsflödet producerar ett resultat
- `WorkflowErrorEvent` – Arbetsflödet stöter på ett fel
- `ExecutorInvokeEvent`  – Exekveraren börjar bearbeta
- `ExecutorCompleteEvent`  – Exekveraren har slutfört bearbetningen
- `RequestInfoEvent` – En begäran skickas

## Avancerade MAF-mönster

Avsnitten ovan tar upp de centrala begreppen i Microsoft Agent Framework. När du bygger mer komplexa agenter kan du överväga följande avancerade mönster:

- **Sammansättning av middleware**: Kedja ihop flera middleware-hanterare (för loggning, autentisering och hastighetsbegränsning) med hjälp av funktions- och chatt-middleware för detaljerad kontroll över agentens beteende.
- **Kontrollpunkter i arbetsflöden**: Använd arbetsflödeshändelser och serialisering för att spara och återuppta agentprocesser som körs länge.
- **Dynamiskt val av verktyg**: Kombinera RAG över verktygsbeskrivningar med MAF:s verktygsregistrering för att bara visa relevanta verktyg för varje fråga.
- **Överlämning mellan flera agenter**: Använd arbetsflödeskanter och villkorsstyrd dirigering för att orkestrera överlämningar mellan specialiserade agenter.

## Värdtjänst för LangChain / -agenter i LangGraph på Microsoft Foundry

Microsoft Agent Framework är **kompatibelt mellan ramverk** — du är inte begränsad till agenter skrivna med MAF. Om du redan har en agent byggd med **LangChain** eller **LangGraph**, kan du köra den som en **Microsoft Foundry-värdbaserad agent** så att Foundry hanterar körmiljö, sessioner, skalning, identitet och protokollslutpunkter åt dig, medan agentlogiken ligger kvar i LangGraph.

Detta görs med `langchain_azure_ai.agents.hosting` paketet, som exponerar en kompilerad LangGraph-graf via samma protokoll som Foundrys värdbaserade agenter använder.

**1. Installera hosting-tillägget:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tillägget `hosting` installerar Foundry-protokollbiblioteken: `azure-ai-agentserver-responses` (den OpenAI-kompatibla `/responses` slutpunkten) och `azure-ai-agentserver-invocations` (den generiska `/invocations` slutpunkten).

**2. Välj ett hosting-protokoll:**

| Protokoll | Värdklass | Slutpunkt | Använd när |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Du vill ha OpenAI-kompatibel chatt, strömning, svarshistorik och konversationstrådar — det rekommenderade standardvalet för konversationsagenter. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Du behöver en anpassad JSON-struktur, en webhook-liknande slutpunkt eller icke-konversationsbaserad bearbetning. |

Eftersom **Responses API är det primära API:t för agentbaserad utveckling i Foundry**, börja med `ResponsesHostServer` för de flesta agenter.

**3. Konfigurera miljövariabler** (`az login` först så att `DefaultAzureCredential` kan autentisera):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

När agenten senare körs som en värdbaserad agent i Foundry injicerar plattformen `FOUNDRY_PROJECT_ENDPOINT` automatiskt.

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

Kör den lokalt med `python main.py`, och skicka sedan en Responses-begäran till `http://localhost:8088/responses`.

**Viktiga beteenden:**

- **Konversationer**: Klienter fortsätter en konversation genom att skicka med `previous_response_id` eller ett `conversation` ID. Om grafen kompileras med en LangGraph-kontrollpunktshanterare knyter Foundry konversationstillståndet till kontrollpunkten (använd en beständig kontrollpunktshanterare i produktion; `MemorySaver` fungerar bra för lokal testning).
- **Människa i loopen**: Om grafen använder LangGraph `interrupt()`, `ResponsesHostServer` visar den väntande avbrottssignalen som ett Responses- `function_call` / `mcp_approval_request` objekt, och klienter återupptar med ett matchande `function_call_output` / `mcp_approval_response`.
- **Distribuera till Foundry**: Det här lokala `ResponsesHostServer` exemplet är inte i sig en mall för Foundry-distribution. För en faktisk distribution följer du den aktuella [snabbstartsguiden för värdbaserade agenter](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), väljer dess LangChain-/LangGraph-sökväg och använder det underhållna [exemplet med värdbaserade Foundry-agenter](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Distributionen kräver rollen **Foundry Project Manager** och ytterligare projektförutsättningar; granska mallen innan du etablerar resurser.

En körbar lokal version av det här exemplet finns i [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). För en fullständig genomgång av LangGraph-hosting, inklusive Invocations-protokollet, anpassade begärandescheman och felsökning, se [Värdhantera LangGraph-agenter som värdbaserade Foundry-agenter](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodexempel 

Kodexempel för Microsoft Agent Framework finns i det här arkivet under `xx-python-agent-framework` och `xx-dotnet-agent-framework` filer.

## Har du fler frågor om Microsoft Agent Framework?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.
## Föregående lektion

[Minne för AI-agenter](../13-agent-memory/README.md)

## Nästa lektion

[Skapa agenter som kan använda datorer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->