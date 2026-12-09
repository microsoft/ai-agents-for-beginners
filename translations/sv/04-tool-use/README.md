[![Så här utformar du bra AI-agenter](../../../translated_images/sv/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

# Designmönstret verktygsanvändning

Verktyg är intressanta eftersom de gör det möjligt för AI-agenter att få ett bredare utbud av förmågor. I stället för att agenten har en begränsad uppsättning åtgärder som den kan utföra, kan agenten utföra många olika åtgärder när ett verktyg läggs till. I det här kapitlet ska vi titta på designmönstret verktygsanvändning, som beskriver hur AI-agenter kan använda specifika verktyg för att nå sina mål.

## Introduktion

I den här lektionen ska vi försöka besvara följande frågor:

- Vad är designmönstret verktygsanvändning?
- Vilka användningsfall kan det tillämpas på?
- Vilka element/byggstenar behövs för att implementera designmönstret?
- Vilka särskilda överväganden bör göras när designmönstret verktygsanvändning används för att bygga tillförlitliga AI-agenter?

## Lärandemål

När du har slutfört den här lektionen kommer du att kunna:

- Definiera designmönstret verktygsanvändning och dess syfte.
- Identifiera användningsfall där designmönstret verktygsanvändning är tillämpligt.
- Förstå de viktigaste elementen som krävs för att implementera designmönstret.
- Känna igen överväganden för att säkerställa tillförlitlighet hos AI-agenter som använder det här designmönstret.

## Vad är designmönstret verktygsanvändning?

**Designmönstret verktygsanvändning** fokuserar på att ge LLM:er möjligheten att interagera med externa verktyg för att uppnå specifika mål. Verktyg är kod som en agent kan köra för att utföra åtgärder. Ett verktyg kan vara en enkel funktion, till exempel en kalkylator, eller ett API-anrop till en tredjepartstjänst, till exempel för att hämta aktiekurser eller väderprognoser. Inom AI-agenter utformas verktyg för att köras av agenter som svar på **funktionsanrop som genererats av modellen**.

## Vilka användningsfall kan det tillämpas på?

AI-agenter kan använda verktyg för att utföra komplexa uppgifter, hämta information eller fatta beslut. Designmönstret verktygsanvändning används ofta i situationer som kräver dynamisk interaktion med externa system, till exempel databaser, webbtjänster eller kodtolkar. Den här förmågan är användbar i många olika användningsfall, bland annat:

- **Dynamisk informationshämtning:** Agenter kan fråga externa API:er eller databaser för att hämta aktuella data (t.ex. fråga en SQLite-databas för dataanalys, hämta aktiekurser eller väderinformation).
- **Kodkörning och tolkning:** Agenter kan köra kod eller skript för att lösa matematiska problem, generera rapporter eller utföra simuleringar.
- **Automatisering av arbetsflöden:** Automatisera repetitiva arbetsflöden eller arbetsflöden i flera steg genom att integrera verktyg som aktivitetsschemaläggare, e-posttjänster eller datapipelines.
- **Kundsupport:** Agenter kan interagera med CRM-system, ärendehanteringsplattformar eller kunskapsbaser för att lösa användarfrågor.
- **Innehållsgenerering och redigering:** Agenter kan använda verktyg som grammatikkontroller, textsammanfattare eller utvärderare av innehållssäkerhet för att hjälpa till med uppgifter kring innehållsskapande.

## Vilka element/byggstenar behövs för att implementera designmönstret verktygsanvändning?

Med hjälp av dessa byggstenar kan AI-agenten utföra många olika uppgifter. Låt oss titta på de viktigaste elementen som krävs för att implementera designmönstret verktygsanvändning:

- **Funktions-/verktygsscheman**: Detaljerade definitioner av tillgängliga verktyg, inklusive funktionsnamn, syfte, obligatoriska parametrar och förväntade utdata. Med dessa scheman kan LLM:en förstå vilka verktyg som finns tillgängliga och hur giltiga förfrågningar ska utformas.

- **Logik för funktionskörning**: Styr hur och när verktyg anropas utifrån användarens avsikt och konversationskontexten. Detta kan omfatta planeringsmoduler, routningsmekanismer eller villkorliga flöden som avgör verktygsanvändningen dynamiskt.

- **Meddelandesystem**: Komponenter som hanterar konversationsflödet mellan användarinmatningar, LLM-svar, verktygsanrop och verktygsutdata.

- **Ramverk för verktygsintegrering**: Infrastruktur som kopplar agenten till olika verktyg, oavsett om det rör sig om enkla funktioner eller komplexa externa tjänster.

- **Felhantering och validering**: Mekanismer för att hantera fel vid verktygskörning, validera parametrar och hantera oväntade svar.

- **Tillståndshantering**: Håller reda på konversationskontext, tidigare verktygsinteraktioner och beständiga data för att säkerställa konsekvens mellan interaktioner med flera turer.

Nu ska vi titta närmare på funktions-/verktygsanrop.
 
### Funktions-/verktygsanrop

Funktionsanrop är det främsta sättet att göra det möjligt för stora språkmodeller (LLM:er) att interagera med verktyg. Du kommer ofta att se ”funktion” och ”verktyg” användas omväxlande eftersom ”funktioner” (block med återanvändbar kod) är de ”verktyg” som agenter använder för att utföra uppgifter. För att en funktions kod ska kunna anropas måste en LLM jämföra användarens begäran med funktionsbeskrivningen. För att göra detta skickas ett schema med beskrivningar av alla tillgängliga funktioner till LLM:en. LLM:en väljer sedan den funktion som passar bäst för uppgiften och returnerar dess namn och argument. Den valda funktionen anropas och dess svar skickas tillbaka till LLM:en, som använder informationen för att besvara användarens begäran.

För att implementera funktionsanrop för agenter behöver utvecklare:

1. En LLM-modell som stöder funktionsanrop
2. Ett schema som innehåller funktionsbeskrivningar
3. Koden för varje beskriven funktion

Låt oss använda exemplet att hämta aktuell tid i en stad för att illustrera:

1. **Initiera en LLM som stöder funktionsanrop:**

    Alla modeller stöder inte funktionsanrop, så det är viktigt att kontrollera att den LLM du använder gör det.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> stöder funktionsanrop. Vi kan börja med att initiera OpenAI-klienten mot Azure OpenAI **Responses API** (den stabila slutpunkten `/openai/v1/` — inget `api_version` behövs). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Skapa ett funktionsschema**:

    Därefter definierar vi ett JSON-schema som innehåller funktionsnamnet, en beskrivning av vad funktionen gör samt namn och beskrivningar för funktionsparametrarna.
    Sedan skickar vi schemat till klienten som skapades tidigare, tillsammans med användarens begäran om att ta reda på tiden i San Francisco. Det är viktigt att notera att det som returneras är ett **verktygsanrop**, **inte** det slutliga svaret på frågan. Som nämnts tidigare returnerar LLM:en namnet på den funktion den valde för uppgiften och argumenten som ska skickas till den.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Funktionskoden som krävs för att utföra uppgiften:**

    Nu när LLM:en har valt vilken funktion som ska köras måste koden som utför uppgiften implementeras och köras.
    Vi kan implementera koden för att hämta aktuell tid i Python. Vi måste också skriva kod för att extrahera namnet och argumenten från response_message och få fram det slutliga resultatet.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Funktionsanrop är centrala i de flesta, om inte alla, designmönster för verktygsanvändning hos agenter, men det kan ibland vara en utmaning att implementera dem från grunden.
Som vi lärde oss i [Lektion 2](../../../02-explore-agentic-frameworks) ger agentramverk oss färdiga byggstenar för att implementera verktygsanvändning.
 
## Exempel på verktygsanvändning med agentramverk

Här följer några exempel på hur du kan implementera designmönstret verktygsanvändning med olika agentramverk:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> är ett ramverk med öppen källkod för att bygga AI-agenter. Det förenklar funktionsanrop genom att låta dig definiera verktyg som Python-funktioner med dekoratorn `@tool`. Ramverket hanterar kommunikationen fram och tillbaka mellan modellen och din kod. Det ger också tillgång till färdiga verktyg som File Search och Code Interpreter via `FoundryChatClient`.

Följande diagram illustrerar processen för funktionsanrop med Microsoft Agent Framework:

![funktionsanrop](../../../translated_images/sv/functioncalling-diagram.a84006fc287f6014.webp)

I Microsoft Agent Framework definieras verktyg som funktioner med dekoratorer. Vi kan omvandla funktionen `get_current_time` som vi såg tidigare till ett verktyg genom att använda dekoratorn `@tool`. Ramverket serialiserar automatiskt funktionen och dess parametrar och skapar schemat som ska skickas till LLM:en.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Verktyg från en MCP-server

Verktyg behöver inte vara funktioner i din egen kod. En server som använder Model Context Protocol (MCP, som tas upp i [Lektion 11](../11-agentic-protocols/README.md)) publicerar sina verktyg tillsammans med deras scheman, och ramverket kan läsa in dem på samma sätt som det serialiserar en funktion med dekorator. `MCPStreamableHTTPTool` ansluter till en sådan server via HTTP, läser verktygsschemana och erbjuder dem till modellen tillsammans med eventuella lokala verktyg.

Exemplet nedan använder webb­sökservern som tillhandahålls av <a href="https://keenable.ai" target="_blank">Keenable</a>. Den är kostnadsfri att använda utan konto eller API-nyckel (förfrågningar begränsas per IP-adress), så de enda autentiseringsuppgifter du behöver är för din modell. Precis som med alla fjärrverktyg skickas modellens sökfrågor till den servern.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Servern publicerar två verktyg, `search_web_pages` och `fetch_page_content`. När en fråga kräver aktuell information anropar modellen `search_web_pages`, hämtar titlar, URL:er och textutdrag och skriver sitt svar utifrån dem, i samma flöde som i exemplet med `get_current_time` ovan.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) är en hanterad tjänst, inte ett andra agentramverk. Var ett verktyg körs spelar roll: Foundry kör värdbaserade verktyg som Code Interpreter, medan din applikation måste köra ett anpassat funktionsanrop och returnera resultatet. En konversation kan lagra historiken mellan turer; det klassiska API:et för trådar och körningar behövs inte.

Föreställ dig en försäljningsanalytiker på Contoso. En lokal funktion kan hämta auktoriserade försäljningssiffror. Ett värdbaserat verktyg kan sedan analysera dessa siffror utan att köra modellgenererad kod på analytikerns arbetsstation.

![Agenttjänst i praktiken](../../../translated_images/sv/agent-service-in-action.34fb465c9a84659e.webp)

Följande exempel avgränsar analyssteget genom att använda syntetiska siffror. Det anropar projektets Responses API direkt, utan att skapa en beständig agent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) kräver en modell och region som stöds och kan medföra en separat kostnad för containern. Det krävs **inte** för lektionsanteckningsboken.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Vilka särskilda överväganden bör göras när designmönstret verktygsanvändning används för att bygga tillförlitliga AI-agenter?

En vanlig farhåga när LLM:er genererar SQL dynamiskt gäller säkerhet, särskilt risken för SQL-injektion eller skadliga åtgärder, såsom att ta bort eller manipulera databasen. Även om dessa farhågor är befogade kan de effektivt minskas genom att konfigurera databasåtkomstbehörigheter på rätt sätt. För de flesta databaser innebär detta att konfigurera databasen som skrivskyddad. För databastjänster som PostgreSQL eller Azure SQL bör appen tilldelas en skrivskyddad (SELECT)-roll.

Att köra appen i en säker miljö förbättrar skyddet ytterligare. I företagsscenarier extraheras och omvandlas data vanligtvis från operativa system till en skrivskyddad databas eller ett datalager med ett användarvänligt schema. På så sätt säkerställs att data är skyddade och optimerade för prestanda och tillgänglighet, samtidigt som appen får begränsad, skrivskyddad åtkomst.

## Exempelkod

Slutför [konfigurationen av Foundry-anteckningsboken](../00-course-setup/README.md#verify-your-setup). Python-anteckningsboken använder lokala verktygsfunktioner; den behöver ingen fjärrverktygsserver eller API-nyckel för modellen.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Har du fler frågor om designmönstren för verktygsanvändning?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop om Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop om Contoso Creative Writer med flera agenter</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Översikt över Microsoft Agent Framework</a>

## Röktestning av den här agenten (valfritt)

När du har lärt dig att distribuera agenter i [Lektion 16](../16-deploying-scalable-agents/README.md) kan du röktesta den här lektionens `TravelToolAgent` (anropar den fortfarande sina verktyg och svarar?) med [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) för information om hur du kör det.

## Föregående lektion

[Förstå agentbaserade designmönster](../03-agentic-design-patterns/README.md)

## Nästa lektion

[Agentbaserad RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->