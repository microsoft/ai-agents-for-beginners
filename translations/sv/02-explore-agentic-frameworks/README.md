[![Utforska AI Agentramverk](../../../translated_images/sv/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klicka på bilden ovan för att se videon för denna lektion)_

# Utforska AI Agentramverk

AI-agentramverk är mjukvaruplattformar utformade för att förenkla skapandet, distributionen och hanteringen av AI-agenter. Dessa ramverk ger utvecklare förbyggda komponenter, abstraktioner och verktyg som effektiviserar utvecklingen av komplexa AI-system.

Dessa ramverk hjälper utvecklare att fokusera på de unika aspekterna av deras applikationer genom att tillhandahålla standardiserade tillvägagångssätt för vanliga utmaningar inom AI-agentutveckling. De förbättrar skalbarhet, tillgänglighet och effektivitet vid byggandet av AI-system.

## Introduktion 

Denna lektion täcker:

- Vad är AI Agentramverk och vad möjliggör de för utvecklare?
- Hur kan team använda dessa för att snabbt prototypa, iterera och förbättra sin agents kapabiliteter?
- Vilka är skillnaderna mellan ramverken och verktygen skapade av Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> och <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jag integrera mina befintliga verktyg i Azure-ekosystemet direkt, eller behöver jag fristående lösningar?
- Vad är Microsoft Foundry Agent Service och hur hjälper detta mig?
- Vilka Microsoft agenttyper passar dina behov, och hur förändrar Microsoft Copilot harness (preview) runtime?

## Lärandemål

Målen med denna lektion är att hjälpa dig förstå:

- AI Agentramverks roll i AI-utveckling.
- Hur man använder AI Agentramverk för att bygga intelligenta agenter.
- Nyckelfunktioner som möjliggörs av AI Agentramverk.
- Skillnaderna mellan Microsoft Agent Framework och Microsoft Foundry Agent Service.
- Hur man väljer Microsoft agenttyper baserat på vem som ansvarar för orkestrering och runtime, och skiljer en agenttyp från Microsoft Copilot harness (preview).

## Vad är AI Agentramverk och vad möjliggör de för utvecklare?

Traditionella AI-ramverk kan hjälpa dig att integrera AI i dina appar och förbättra dessa appar på följande sätt:

- **Personalisering**: AI kan analysera användarbeteende och preferenser för att ge personliga rekommendationer, innehåll och upplevelser.
Exempel: Streamingtjänster som Netflix använder AI för att föreslå filmer och program baserat på tittarhistorik, vilket ökar användarengagemang och tillfredsställelse.
- **Automatisering och effektivitet**: AI kan automatisera repetitiva uppgifter, effektivisera arbetsflöden och förbättra drifteffektiviteten.
Exempel: Kundtjänstappar använder AI-drivna chatbots för att hantera vanliga frågor, minska svarstider och frigöra mänskliga agenter för mer komplexa ärenden.
- **Förbättrad användarupplevelse**: AI kan förbättra den övergripande användarupplevelsen genom att erbjuda intelligenta funktioner som röstigenkänning, naturlig språkbehandling och förutsägande text.
Exempel: Virtuella assistenter som Siri och Google Assistant använder AI för att förstå och svara på röstkommandon, vilket gör det enklare för användare att interagera med sina enheter.

### Det låter ju toppen, så varför behöver vi AI Agent Framework?

AI Agentramverk representerar något mer än bara AI-ramverk. De är utformade för att möjliggöra skapandet av intelligenta agenter som kan interagera med användare, andra agenter och miljön för att uppnå specifika mål. Dessa agenter kan uppvisa autonomt beteende, fatta beslut och anpassa sig till förändrade förhållanden. Låt oss titta på några nyckelfunktioner som möjliggörs av AI Agentramverk:

- **Agent-samarbete och samordning**: Möjliggör skapandet av flera AI-agenter som kan arbeta tillsammans, kommunicera och koordinera för att lösa komplexa uppgifter.
- **Uppgiftsautomatisering och hantering**: Tillhandahåller mekanismer för att automatisera flerstegsarbetsflöden, uppgiftsdelegering och dynamisk uppgiftshantering mellan agenter.
- **Kontextuell förståelse och anpassning**: Utrusta agenter med förmågan att förstå kontext, anpassa sig till förändrade miljöer och fatta beslut baserat på realtidsinformation.

Sammanfattningsvis tillåter agenter dig att göra mer, ta automatisering till nästa nivå och skapa mer intelligenta system som kan anpassa sig och lära sig från sin miljö.

## Hur prototypar, itererar och förbättrar man agentens kapabiliteter snabbt?

Detta är ett snabbt föränderligt område, men det finns några gemensamma saker i de flesta AI Agentramverk som kan hjälpa dig att snabbt prototypa och iterera, nämligen modulära komponenter, samarbetsverktyg och realtidsinlärning. Låt oss gå igenom dessa:

- **Använd modulära komponenter**: AI-SDK:er erbjuder förbyggda komponenter som AI- och minneskopplingar, funktionsanrop med naturligt språk eller kodtillägg, promptmallar med mera.
- **Utnyttja samarbetsverktyg**: Designa agenter med specifika roller och uppgifter, vilket möjliggör testning och förfining av samarbetande arbetsflöden.
- **Lär i realtid**: Implementera feedbackloopar där agenter lär sig från interaktioner och dynamiskt justerar sitt beteende.

### Använd modulära komponenter

SDK:er som Microsoft Agent Framework erbjuder förbyggda komponenter som AI-kopplingar, verktygsdefinitioner och agenthantering.

**Hur team kan använda dessa**: Team kan snabbt sätta ihop dessa komponenter för att skapa en fungerande prototyp utan att börja från noll, vilket möjliggör snabb experimentering och iteration.

**Hur det fungerar i praktiken**: Du kan använda en förbyggd parser för att extrahera information från användarinput, en minnesmodul för att lagra och hämta data och en promptgenerator för att interagera med användare, allt utan att behöva bygga dessa komponenter från grunden.

**Kodexempel**. Låt oss se ett exempel på hur du kan använda Microsoft Agent Framework med `FoundryChatClient` för att få modellen att svara på användarinput med verktygsanrop:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Vad du kan se från detta exempel är hur du kan utnyttja en förbyggd parser för att extrahera nyckelinformation från användarinput, såsom ursprung, destination och datum för en flygbokningsförfrågan. Det modulära tillvägagångssättet låter dig fokusera på högre logiknivå.

### Utnyttja samarbetsverktyg

Ramverk som Microsoft Agent Framework möjliggör skapandet av flera agenter som kan arbeta tillsammans.

**Hur team kan använda dessa**: Team kan designa agenter med specifika roller och uppgifter, vilket gör det möjligt att testa och förfina samarbetande arbetsflöden och förbättra systemets effektivitet.

**Hur det fungerar i praktiken**: Du kan skapa ett team av agenter där varje agent har en specialiserad funktion, såsom datainsamling, analys eller beslutsfattande. Dessa agenter kan kommunicera och dela information för att uppnå ett gemensamt mål, som att besvara en användarfråga eller slutföra en uppgift.

**Kodexempel (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Vad du ser i den föregående koden är hur du kan skapa en uppgift som involverar flera agenter som arbetar tillsammans för att analysera data. Varje agent utför en specifik funktion, och uppgiften utförs genom att koordinera agenterna för att nå önskat resultat. Genom att skapa dedikerade agenter med specialiserade roller kan du förbättra uppgiftseffektivitet och prestanda.

### Lär i realtid

Avancerade ramverk erbjuder möjligheter till realtidsförståelse av kontext och anpassning.

**Hur team kan använda dessa**: Team kan implementera feedbackloopar där agenter lär sig av interaktioner och dynamiskt justerar sitt beteende, vilket leder till kontinuerlig förbättring och förfining av kapabiliteter.

**Hur det fungerar i praktiken**: Agenter kan analysera användarfeedback, miljödata och uppgiftsresultat för att uppdatera sin kunskapsbas, justera beslutsalgoritmer och förbättra prestanda över tid. Denna iterativa inlärningsprocess gör det möjligt för agenter att anpassa sig till förändrade förhållanden och användarpreferenser, vilket förbättrar systemets totala effektivitet.

## Vilka är skillnaderna mellan Microsoft Agent Framework och Microsoft Foundry Agent Service?

Det finns många sätt att jämföra dessa tillvägagångssätt, men låt oss titta på några nyckelskillnader vad gäller design, kapabiliteter och målgruppsanvändningsfall:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework erbjuder ett strömlinjeformat SDK för att bygga AI-agenter med hjälp av `FoundryChatClient`. Det möjliggör för utvecklare att skapa agenter som använder Azure OpenAI-modeller med inbyggd verktygsanropning, konversationshantering och företagsklassad säkerhet via Azure-identitet.

**Användningsområden**: Bygga produktionsklara AI-agenter med verktygsanvändning, flerstegsarbetsflöden och företagsintegrationsscenarier.

Här är några viktiga kärnbegrepp i Microsoft Agent Framework:

- **Agenter**. En agent skapas via `FoundryChatClient` och konfigureras med namn, instruktioner och verktyg. Agenten kan:
  - **Bearbeta användarmeddelanden** och generera svar med hjälp av Azure OpenAI-modeller.
  - **Anropa verktyg** automatiskt baserat på kontext i konversationen.
  - **Behålla konversationsstatus** över flera interaktioner.

  Här är en kodsnutt som visar hur man skapar en agent:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Verktyg**. Ramverket stöder definition av verktyg som Python-funktioner som agenten kan anropa automatiskt. Verktygen registreras när agenten skapas:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Koordinering av flera agenter**. Du kan skapa flera agenter med olika specialiseringar och koordinera deras arbete:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Integrering med Azure-identitet**. Ramverket använder `AzureCliCredential` (eller `DefaultAzureCredential`) för säker, nyckelfri autentisering, vilket eliminerar behovet av att hantera API-nycklar direkt.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidigare Azure AI Agent Service) är en hanterad plattform för att bygga, distribuera och skala agenter. Den stöder prompt-agenter, röstbaserade prompt-agenter och hostade agenter, med stödda modeller och verktyg från Microsoft Foundry.

Foundry tillhandahåller identitet, skalning och observabilitet. Ditt val av agenttyp avgör om Foundry hanterar orkestrering eller om du kör egen agentkod.

Denna kurs använder Microsoft Agent Framework med Foundry Agent Service V2. Distribuera din ramverkskod som en hostad agent när du vill ha Foundry-hanterad hosting.

Förhandsgranskningsstatus beror på kapabilitet. Microsoft Copilot harness (preview) är en valfri runtime, inte status för hela tjänsten.

SDK-exemplen och tråd-/körkoncepten nedan illustrerar den äldre Agent Service API:n, inte kursens V2 Responses API-stack. Använd den länkade [aktuella prompt-agentdokumentationen](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) för det nya mönstret. Det äldre exemplet skapar en agent med ett användardefinierat verktyg:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Kärnbegrepp

Microsoft Foundry Agent Service har följande kärnbegrepp:

- **Agent**. Microsoft Foundry Agent Service integreras med Microsoft Foundry. Inom Microsoft Foundry fungerar en AI Agent som en "smart" mikrotjänst som kan användas för att besvara frågor (RAG), utföra åtgärder eller helt automatisera arbetsflöden. Detta uppnås genom att kombinera kraften från generativa AI-modeller med verktyg som tillåter åtkomst till och interaktion med verkliga datakällor. Här är ett exempel på en agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    I detta exempel skapas en agent med modellen `gpt-5-mini`, namnet `my-agent` och instruktionerna `You are helpful agent`. Agenten är utrustad med verktyg och resurser för att utföra kodtolkningsuppgifter.

- **Tråd och meddelanden**. Tråden är ett annat viktigt begrepp. Den representerar en konversation eller interaktion mellan en agent och en användare. Trådar kan användas för att följa konversationens förlopp, lagra kontextinformation och hantera interaktionens status. Här är ett exempel på en tråd:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    I den föregående koden skapas en tråd. Därefter skickas ett meddelande till tråden. Genom att anropa `create_and_process_run` ombeds agenten att utföra arbete i tråden. Slutligen hämtas och loggas meddelandena för att se agentens svar. Meddelandena indikerar konversationens förlopp mellan användare och agent. Det är också viktigt att förstå att meddelanden kan ha olika typer som text, bild eller fil, dvs. agentens arbete kan ha resulterat i t.ex. en bild eller ett textsvar. Som utvecklare kan du sedan använda denna information för att vidarebearbeta svaret eller presentera det för användaren.

- **Integreras med Microsoft Agent Framework**. Microsoft Foundry Agent Service fungerar sömlöst med Microsoft Agent Framework, vilket innebär att du kan bygga agenter med `FoundryChatClient` och distribuera dem via Agent Service för produktionsscenarier.

**Användningsområden**: Microsoft Foundry Agent Service är utformat för företagsapplikationer som kräver säker, skalbar och flexibel distribution av AI-agenter.

## Vad är skillnaden mellan dessa tillvägagångssätt?
 
Det låter som att det finns överlappning, men det finns några viktiga skillnader vad gäller design, kapabiliteter och målgruppsanvändningsfall:
 
- **Microsoft Agent Framework (MAF)**: Är ett produktionsklart SDK för att bygga AI-agenter. Det erbjuder ett strömlinjeformat API för att skapa agenter med verktygsanrop, konversationshantering och Azure-identitetsintegration.
- **Microsoft Foundry Agent Service**: Är en plattform och distributionsservice i Microsoft Foundry för agenter. Den erbjuder inbyggd anslutning till tjänster som Azure OpenAI, Azure AI Search, Bing Search och kodkörning.
 
Osäker på vilken du ska välja?

### Användningsfall
 
Låt oss se om vi kan hjälpa dig genom att gå igenom några vanliga användningsfall:
 
> F: Jag bygger produktionsklara AI-agentapplikationer och vill börja snabbt
>

>S: Microsoft Agent Framework är ett utmärkt val. Det erbjuder ett enkelt, pythoniskt API via `FoundryChatClient` som låter dig definiera agenter med verktyg och instruktioner på bara några kodrader.

>F: Jag behöver företagsklassad distribution med Azure-integrationer som Search och kodkörning
>
> S: Microsoft Foundry Agent Service är bästa valet. Det är en plattformstjänst som tillhandahåller inbyggda kapabiliteter för flera modeller, Azure AI Search, Bing Search och Azure Functions. Det gör det enkelt att bygga dina agenter i Foundry-portalen och distribuera dem i skala.
 
> F: Jag är fortfarande osäker, ge mig bara ett alternativ
>
> S: Börja med Microsoft Agent Framework för att bygga dina agenter, och använd sedan Microsoft Foundry Agent Service när du behöver distribuera och skala dem i produktion. Detta tillvägagångssätt låter dig iterera snabbt på agentlogiken medan du har en tydlig väg till företagsdistribution.
 
Låt oss summera de viktigaste skillnaderna i en tabell:

| Ramverk | Fokus | Kärnbegrepp | Användningsfall |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Strömlinjeformad agent-SDK med verktygsanrop | Agenter, Verktyg, Azure Identity | Skapa AI-agenter, verktygsanvändning, flerstegsarbetsflöden |
| Microsoft Foundry Agent Service | Flexibla modeller, företagsäkerhet, Kodgenerering, Verktygsanrop | Modularitet, Samarbete, Processorkestrering | Säker, skalbar och flexibel distribution av AI-agenter |

## Microsoft agenttyper i korthet

Microsoft klassificerar agenter efter plattform, så samma ord kan beskriva olika val. Börja med en fråga: **vem äger orkestreringen och runtime — Microsoft eller du?** Orkestrering innebär att bestämma vad som händer härnäst: anropa en modell, använda ett verktyg eller delegera arbete. Runtime är miljön som genomför dessa steg.

Håll denna fråga åtskild från de beteendebaserade agenttyperna i Lektion 01. En målinriktad reseassistent kan använda flera olika Microsoft-plattformar. Här väljer du hur du bygger och kör den, inte ändrar dess mål. Bestäm först hur mycket av agentens körning du behöver äga, jämför sedan plattformsvalen.

### Microsoft 365 Copilot

Om dina användare arbetar i Microsoft 365 Copilot, välj mellan att utöka Copilots egen motor eller att ansluta en agent med egen motor. Båda metoderna kan placera en agent där människor arbetar; den viktiga skillnaden är vem som kontrollerar dess modeller och orkestrering.

| Typ | Vad det är | Vem kör den | Bygg med |
| --- | --- | --- | --- |
| Deklarativ agent | Lägger till dina instruktioner, kunskap och åtgärder till Copilots orkestrator och modeller. Ärver Microsoft 365:s säkerhets-, efterlevnads- och Ansvarsfull AI-krav. | Microsoft kör motorn i Microsoft 365. Ingen extra agenthostning. | Agent Builder eller Copilot Studio; Work IQ Dev Tools är nuvarande rekommendation för stöd för pro-kod-scenarier. |
| Agent med anpassad motor | Låter dig välja modeller, orkestrering, kunskap och färdigheter för komplexa, autonoma eller agent-till-agent-scenarier. | Din valda motor körs utanför Copilots inbyggda orkestrering. Anpassade lösningar kräver hosting utanför Microsoft 365; Copilot Studio erbjuder ett hanterat alternativ. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Välj inte bara efter appen där agenten syns. En upplevelse i Teams eller Outlook betyder inte automatiskt en deklarativ agent. Om du behöver egna modeller och orkestrering bakom den upplevelsen, överväg en agent med anpassad motor istället. Med anpassad motor ansvarar du också för att din lösning uppfyller dess säkerhets-, efterlevnads- och Ansvarsfull AI-krav.

### Microsoft Foundry Agent Service

I Azure erbjuder Foundry Agent Service ett liknande val mellan konfiguration och kod. Välj en prompt-agent när instruktioner, en modell och verktyg beskriver vad du behöver. Välj en hostad agent när din applikation måste tillhandahålla ramverk och orkestrering.

| Typ | Vad det är | Vem kör den | Välj när |
| --- | --- | --- | --- |
| Prompt-agent | En versionerad konfiguration av modell, instruktioner och verktyg, anropad via Responses API. | Foundry kör orkestrering och runtime. | Du vill ha snabbaste vägen utan att distribuera orkestreringskod. |
| Röstbaserad prompt-agent | En realtidsröst-agent ansluten via Voice Live. | Foundry hanterar röstorkestrering. | Du behöver talade interaktioner utan att hosta röstorkestrering. |
| Hostad agent | Din kod och ramverk, såsom Microsoft Agent Framework eller LangGraph, som körs i en container. | Du äger agentlogiken; Foundry tillhandahåller endpoint, identitet, skalning och observabilitet. | Du behöver eget ramverk, state, middleware eller multi-agent orkestrering. Detta är distributionsvägen för kursens Agent Framework-kod. |

Att anropa Foundry kräver inte en sparad agent. Anropa Responses API direkt om din applikation tillhandahåller modell, instruktioner och verktyg vid varje begäran. Håll detta alternativ åtskilt från en sparad prompt-agent: agentdefinitionen finns i din applikation snarare än i en versionerad Foundry-agentresurs.

> [!NOTE]
> Foundrys deklarativa arbetsflöden (förhandsgranskning) pensionerades den 1 december 2026. Använd kodbaserad orkestrering med Microsoft Agent Framework istället. Denna pensionering påverkar inte kodbaserad orkestrering i hostade agenter. Se [vägledningen för arbetsflödesmigration](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — en runtime, inte en ny agenttyp

En harness är motorn runt modellen som kör agentens loop. **Microsoft Copilot harness (förhandsgranskning)** bestämmer nästa steg vid runtime, anropar verktyg, tillämpar färdigheter, arbetar med filer i en sandbox och delegerar uppgifter till subagenter. Microsoft kör den loopen och sandboxen; du tillhandahåller kunskap, färdigheter och verktyg.

**I Foundry (offentlig förhandsgranskning)**, tillkännagiven 28 oktober 2026, är harness en valfri runtime för prompt-agenter. Din resurs förblir en prompt-agent och du anropar den fortfarande via Responses API. Att välja denna runtime gör inte din agent till en hostad agent.

Den lägger till inbyggda verktyg för filsystem, shell, webbförfrågningar och subagenter, tillsammans med stödda MCP-verktyg och återanvändbara färdigheter paketerade som mappar med `SKILL.md`. Varje konversation får en separat sandboxad arbetsyta. Koppla detta till [kontextteknik i Lektion 12](../12-context-engineering/README.md): färdigheter ger agenten återanvändbara procedurer och stödjande kontext för dess arbete.

**I Copilot Studio (förhandsgranskning)** är harness ett alternativ till standardharnessen. Beskriv agenten på naturligt språk istället för att skapa explicita samtalsämnen. Färdigheter ersätter prompt-verktyg, hooks ersätter ämnen, och kodtolk är inbyggd. Minne (förhandsgranskning) lägger till kontext från tidigare interaktioner; se [Lektion 13](../13-agent-memory/README.md) för de underliggande minneskoncepten. Att bygga, testa, utvärdera och använda dessa agenter kan förbruka Copilot Credits genom användningsbaserad fakturering.

Kontrollera förhandsgranskningsgränser innan du väljer den. I Foundry välj harness endast vid agentens skapande; du kan inte byta befintlig agent, och bring-your-own-model stöds inte. I Copilot Studio väljer du också vid skapande, men aktuell dokumentation stöder att skapa en harness-driven agent från en standardharness-agent; återgång stöds inte. Anta inte att de två plattformarna har identiska migreringsalternativ. Microsoft rekommenderar inte Foundry harness-förhandsgranskningen för produktionsarbetsbelastningar.

### Vilken ska jag välja?

> F: Min agent finns i Teams eller Outlook, och jag vill att Microsoft ska köra allt.
>
> S: Välj en deklarativ agent som använder Microsoft 365 Copilots motor.

> F: Jag vill ha den snabbaste styrda agenten i Azure.
>
> S: Börja med en Foundry prompt-agent.

> F: Min prompt-agent behöver flerstegsarbete med filer, verktyg och färdigheter, och förhandsgranskning är OK.
>
> S: Överväg en prompt-agent med Microsoft Copilot harness (förhandsgranskning).

> F: Jag behöver eget ramverk, state, middleware eller multi-agent orkestrering.
>
> S: Välj en Foundry hostad agent.

> F: Jag behöver egna modeller och orkestrering, men användarna möter agenten i Microsoft 365 Copilot.
>
> S: Välj en agent med anpassad motor.

Tumregel: **Vill du att Microsoft ska köra hjärnan? Deklarativ eller prompt-agent. Behöver du äga hjärnan? Anpassad motor eller hostad agent.** Här betyder "hjärnan" orkestrering, inte bara modellval.

### Kunskapskontroll

**1. Är Microsoft Copilot harness en ny agenttyp?**

<details>
<summary>Svar</summary>

Nej. Det är ett runtime-val; en Foundry prompt-agent förblir en prompt-agent.
</details>

**2. Vilken Foundry-agenttyp distribuerar Microsoft Agent Framework-kod?**

<details>
<summary>Svar</summary>

En hostad agent.
</details>

**3. Vilken Microsoft 365-agenttyp använder Copilots egen orkestrator?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jag integrera mina befintliga Azure-ekosystemverktyg direkt, eller behöver jag fristående lösningar?

Svaret är ja, du kan integrera dina befintliga Azure-ekosystemverktyg direkt med Microsoft Foundry Agent Service särskilt, eftersom det är byggt för att fungera sömlöst med andra Azure-tjänster. Du kan till exempel integrera Bing, Azure AI Search och Azure Functions. Det finns också djup integration med Microsoft Foundry.

Microsoft Agent Framework integreras också med Azure-tjänster via `FoundryChatClient` och Azure identity, vilket låter dig anropa Azure-tjänster direkt från dina agentverktyg.

## Exempelkoder

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Fler frågor om AI Agent Frameworks?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra elever, delta i kontorstid och få svar på dina frågor om AI-agenter.

## Referenser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Översikt av Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Jämför Microsoft 365 Copilot deklarativa och anpassade motor-agenter</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Översikt av Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Använd Microsoft Copilot harness med prompt-agenter (förhandsgranskning)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Tillkännagivande av Microsoft Copilot harness i Foundry (28 oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness i Copilot Studio (förhandsgranskning)</a>

## Föregående lektion

[Introduktion till AI-agenter och agentanvändningsfall](../01-intro-to-ai-agents/README.md)

## Nästa lektion

[Förstå agentiska designmönster](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->