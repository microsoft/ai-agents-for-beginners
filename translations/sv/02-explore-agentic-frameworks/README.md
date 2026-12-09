[![Utforska ramverk för AI-agenter](../../../translated_images/sv/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klicka på bilden ovan för att se videon av den här lektionen)_

# Utforska ramverk för AI-agenter

Ramverk för AI-agenter är programvaruplattformar som är utformade för att förenkla skapandet, distributionen och hanteringen av AI-agenter. Dessa ramverk förser utvecklare med förbyggda komponenter, abstraktioner och verktyg som effektiviserar utvecklingen av komplexa AI-system.

Dessa ramverk hjälper utvecklare att fokusera på de unika aspekterna av sina program genom att tillhandahålla standardiserade metoder för vanliga utmaningar inom utveckling av AI-agenter. De förbättrar skalbarheten, tillgängligheten och effektiviteten när man bygger AI-system.

## Introduktion 

Den här lektionen tar upp:

- Vad är ramverk för AI-agenter och vad gör de möjligt för utvecklare att åstadkomma?
- Hur kan team använda dessa för att snabbt skapa prototyper, iterera och förbättra agentens funktioner?
- Vilka skillnader finns det mellan ramverken och verktygen som skapats av Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> och <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jag integrera mina befintliga verktyg i Azure-ekosystemet direkt, eller behöver jag fristående lösningar?
- Vad är Microsoft Foundry Agent Service och hur hjälper den mig?
- Vilka Microsoft-agenttyper passar dina behov, och hur förändrar Microsoft Copilot-harnessen (förhandsversion) körningen?

## Lärandemål

Målen med den här lektionen är att hjälpa dig förstå:

- AI-agentramverkens roll i AI-utveckling.
- Hur man använder AI-agentramverk för att bygga intelligenta agenter.
- Viktiga funktioner som möjliggörs av AI-agentramverk.
- Skillnaderna mellan Microsoft Agent Framework och Microsoft Foundry Agent Service.
- Hur man väljer Microsoft-agenttyper utifrån vem som ansvarar för orkestreringen och körningen, och skiljer en agenttyp från Microsoft Copilot-harnessen (förhandsversion).

## Vad är ramverk för AI-agenter och vad gör de möjligt för utvecklare att göra?

Traditionella AI-ramverk kan hjälpa dig att integrera AI i dina appar och förbättra apparna på följande sätt:

- **Personanpassning**: AI kan analysera användarbeteende och preferenser för att ge personanpassade rekommendationer, innehåll och upplevelser.
Exempel: Streamingtjänster som Netflix använder AI för att föreslå filmer och serier baserat på visningshistorik, vilket ökar användarnas engagemang och nöjdhet.
- **Automatisering och effektivitet**: AI kan automatisera repetitiva uppgifter, effektivisera arbetsflöden och förbättra den operativa effektiviteten.
Exempel: Kundtjänstappar använder AI-drivna chattbotar för att hantera vanliga frågor, vilket minskar svarstiderna och frigör mänskliga agenter för mer komplexa problem.
- **Förbättrad användarupplevelse**: AI kan förbättra den övergripande användarupplevelsen genom att erbjuda intelligenta funktioner som röstigenkänning, naturlig språkbehandling och prediktiv text.
Exempel: Virtuella assistenter som Siri och Google Assistant använder AI för att förstå och svara på röstkommandon, vilket gör det enklare för användare att interagera med sina enheter.

### Allt det här låter ju bra, men varför behöver vi då ett ramverk för AI-agenter?

Ramverk för AI-agenter är mer än bara AI-ramverk. De är utformade för att möjliggöra skapandet av intelligenta agenter som kan interagera med användare, andra agenter och omgivningen för att uppnå specifika mål. Dessa agenter kan uppvisa autonomt beteende, fatta beslut och anpassa sig till förändrade förhållanden. Låt oss titta på några viktiga funktioner som möjliggörs av ramverk för AI-agenter:

- **Agentsamarbete och samordning**: Gör det möjligt att skapa flera AI-agenter som kan samarbeta, kommunicera och samordna sig för att lösa komplexa uppgifter.
- **Automatisering och hantering av uppgifter**: Tillhandahåller mekanismer för att automatisera arbetsflöden i flera steg, delegera uppgifter och hantera uppgifter dynamiskt mellan agenter.
- **Kontextuell förståelse och anpassning**: Ger agenter förmågan att förstå sammanhang, anpassa sig till föränderliga miljöer och fatta beslut utifrån information i realtid.

Sammanfattningsvis gör agenter alltså att du kan göra mer, ta automatiseringen till nästa nivå och skapa mer intelligenta system som kan anpassa sig och lära sig av omgivningen.

## Hur skapar man snabbt prototyper, itererar och förbättrar agentens funktioner?

Det här är ett snabbt föränderligt område, men det finns några gemensamma saker i de flesta ramverk för AI-agenter som kan hjälpa dig att snabbt skapa prototyper och iterera, nämligen modulkomponenter, samarbetsverktyg och inlärning i realtid. Låt oss gå igenom dem:

- **Använd modulära komponenter**: AI SDK:er erbjuder förbyggda komponenter som AI- och minnesanslutningar, funktionsanrop med naturligt språk eller kodplugin-program, promptmallar och annat.
- **Använd samarbetsverktyg**: Utforma agenter med specifika roller och uppgifter så att de kan testa och förfina samarbetande arbetsflöden.
- **Lär dig i realtid**: Implementera återkopplingsloopar där agenter lär sig av interaktioner och dynamiskt anpassar sitt beteende.

### Använd modulära komponenter

SDK:er som Microsoft Agent Framework erbjuder förbyggda komponenter som AI-anslutningar, verktygsdefinitioner och agenthantering.

**Så här kan team använda dem**: Team kan snabbt sätta samman dessa komponenter för att skapa en fungerande prototyp utan att börja från noll, vilket möjliggör snabba experiment och iterationer.

**Så här fungerar det i praktiken**: Du kan använda en förbyggd parser för att extrahera information från användarindata, en minnesmodul för att lagra och hämta data och en promptgenerator för att interagera med användare, utan att behöva bygga komponenterna från grunden.

**Exempelkod**. Låt oss titta på ett exempel på hur du kan använda Microsoft Agent Framework med `FoundryChatClient` för att låta modellen svara på användarindata med verktygsanrop:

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

Det här exemplet visar hur du kan använda en förbyggd parser för att extrahera viktig information från användarindata, till exempel avreseort, destination och datum i en flygbokningsförfrågan. Med det här modulära tillvägagångssättet kan du fokusera på logiken på hög nivå.

### Använd samarbetsverktyg

Ramverk som Microsoft Agent Framework gör det enklare att skapa flera agenter som kan samarbeta.

**Så här kan team använda dem**: Team kan utforma agenter med specifika roller och uppgifter, så att de kan testa och förfina samarbetande arbetsflöden och förbättra systemets övergripande effektivitet.

**Så här fungerar det i praktiken**: Du kan skapa ett team med agenter där varje agent har en specialiserad funktion, till exempel datahämtning, analys eller beslutsfattande. Agenterna kan kommunicera och dela information för att uppnå ett gemensamt mål, som att besvara en användarfråga eller slutföra en uppgift.

**Exempelkod (Microsoft Agent Framework)**:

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

Den föregående koden visar hur du kan skapa en uppgift som omfattar flera agenter som samarbetar för att analysera data. Varje agent utför en specifik funktion, och uppgiften genomförs genom att agenterna samordnas för att uppnå önskat resultat. Genom att skapa särskilda agenter med specialiserade roller kan du förbättra uppgiftens effektivitet och prestanda.

### Lär dig i realtid

Avancerade ramverk erbjuder funktioner för kontextförståelse och anpassning i realtid.

**Så här kan team använda dem**: Team kan implementera återkopplingsloopar där agenter lär sig av interaktioner och dynamiskt anpassar sitt beteende, vilket leder till kontinuerlig förbättring och förfining av funktionerna.

**Så här fungerar det i praktiken**: Agenter kan analysera användaråterkoppling, miljödata och uppgiftsresultat för att uppdatera sin kunskapsbas, justera algoritmer för beslutsfattande och förbättra prestandan över tid. Den här iterativa inlärningsprocessen gör att agenter kan anpassa sig till förändrade förhållanden och användarpreferenser, vilket förbättrar systemets övergripande effektivitet.

## Vilka skillnader finns det mellan Microsoft Agent Framework och Microsoft Foundry Agent Service?

Det finns många sätt att jämföra dessa tillvägagångssätt, men låt oss titta på några viktiga skillnader när det gäller utformning, funktioner och avsedda användningsområden:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tillhandahåller SDK:er för att bygga agenter och arbetsflöden med flera agenter. `FoundryChatClient` ansluter ditt program till en modelldistribution i ett Foundry-projekt; det skapar eller publicerar inte en agent som hanteras av Foundry. Koden och verktygen körs i den anropande processen, och Azure-identitet ger nyckellös åtkomst.

**Användningsområden**: Bygga produktionsklara AI-agenter med verktygsanvändning, arbetsflöden i flera steg och scenarier för företagsintegrering.

Här är några viktiga grundbegrepp i Microsoft Agent Framework:

- **Agenter**. `FoundryChatClient` är modellklienten. När du anropar `provider.as_agent()` skapas en Agent Framework-agent i ditt program, konfigurerad med ett namn, instruktioner och verktyg. Agenten kan:
  - **Bearbeta användarmeddelanden** och generera svar med en modelldistribution i ditt Foundry-projekt.
  - **Anropa verktyg** automatiskt baserat på konversationskontexten.
  - **Fortsätta en konversation** när programmet återanvänder samma tråd.

  Här är ett kodavsnitt som visar hur man skapar en agent:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Verktyg**. Ramverket stöder definition av verktyg som Python-funktioner som agenten kan anropa automatiskt. Verktyg registreras när agenten skapas:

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

- **Samordning mellan flera agenter**. Du kan skapa flera agenter med olika specialiseringar och samordna deras arbete:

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

- **Integrering med Azure-identitet**. Ramverket använder `AzureCliCredential` (eller `DefaultAzureCredential`) för säker, nyckellös autentisering, så att du slipper hantera API-nycklar direkt.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidigare Azure AI Agent Service) är en hanterad plattform för att bygga, distribuera och skala agenter. Den stöder promptagenter, röstbaserade promptagenter och värdbaserade agenter, med modeller och verktyg som stöds av Microsoft Foundry.

Foundry tillhandahåller identitet, skalning och observerbarhet. Valet av agenttyp avgör om Foundry hanterar orkestreringen eller kör din egen agentkod.

Den huvudsakliga Python-anteckningsboken kör agenten i din kernel och skickar förfrågningar till projektets Responses API. Om du i stället vill köra agenten i Foundry skapar du en hanterad promptagent eller distribuerar ramverkskoden som en värdbaserad agent.

### Skapa en hanterad promptagent

Till skillnad från `provider.as_agent()` sparar `project.agents.create_version()` en versionshanterad definition i projektet. Det här exemplet använder konfigurationen från [Kurskonfiguration](../00-course-setup/README.md). Det ställer två frågor till en menyassistent i samma konversation och tar sedan bort konversationen och den version som det skapade.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Skapa en promptagent med Microsoft Copilot-harnessen (förhandsversion)

Harnessen är en valfri körmiljö för en **ny promptagent**, inte en annan agenttyp. Kör [exemplet för att skapa och anropa harnessen](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) från lagringsplatsens rot efter att du har slutfört [Kurskonfiguration](../00-course-setup/README.md). Exemplet använder projektets slutpunkt och modelldistribution i `.env`, skapar en promptagent med ett unikt namn, anropar den via en Responses-klient som är avgränsad till agenten och tar sedan bort konversationen och agenten.

Exemplet ber harnessen att skapa och läsa en fiktiv resplan i sin isolerade arbetsyta. De inbyggda arbetsyteverktygen är aktiverade som standard, men tillgången till modeller och verktyg beror på projektregionen och tjänstens policy. Projektet behöver rollen **Foundry User**, och modellen måste ha stöd för resonemang och verktygsanrop i en region som stöder harnessen. Funktioner i förhandsversion kan ändras, och Microsoft rekommenderar inte Foundry-harnessen i förhandsversion för produktion. Harnessen kräver en uttrycklig konversation och en agentavgränsad slutpunkt; ersätt den inte med projektets Responses-slutpunkt eller `previous_response_id`.

### Distribuera en värdbaserad agent

En värdbaserad agent kör din ramverkskod i Foundry. Till skillnad från promptagentexemplet ovan paketerar och distribuerar den här metoden programkod och kräver rollen **Foundry Project Manager**, ett kompatibelt projekt/en kompatibel modell och förutsättningar för värdbaserade agenter, till exempel Application Insights. Följ [snabbstarten för värdbaserade agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) och dess [Microsoft Agent Framework Responses-exempel](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) för ett aktuellt arbetsflöde från början till slut för att skapa, distribuera, anropa och rensa upp.

Den befintliga [Lesson 14 LangGraph Responses-värden](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) visar hur ramverkskod kan hantera Responses-protokollet lokalt; den är inte i sig en Foundry-distribution. Se [Lesson 16](../16-deploying-scalable-agents/README.md) för mönster för produktionsdistribution.

### Grundbegrepp

- **Agentversion**: modellen, instruktionerna och verktygen som lagras i Foundry. När du refererar till agenten med namn kan tjänsten använda den definitionen vid varje tur.
- **Konversation**: historiken på tjänstsidan som delas av båda anropen. Om du återanvänder dess ID kan menyassistenten förstå vad ”det” syftar på.
- **Svar**: resultatet av en tur, vilket kan innehålla text och verktygsanrop. Läs `output_text` för ett textsvar.

Se [snabbstarten för promptagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) för tjänstens livscykel och exempel på andra språk.

**Användningsområden**: Microsoft Foundry Agent Service är utformad för företagsprogram som kräver säker, skalbar och flexibel distribution av AI-agenter.

## Vad är skillnaden mellan dessa tillvägagångssätt?
 
Det verkar finnas en viss överlappning, men det finns några viktiga skillnader när det gäller utformning, funktioner och avsedda användningsområden:
 
- **Microsoft Agent Framework (MAF)**: Är ett produktionsklart SDK för att bygga AI-agenter. Det erbjuder ett strömlinjeformat API för att skapa agenter med verktygsanrop, konversationshantering och integrering med Azure-identitet.
- **Microsoft Foundry Agent Service**: Är en plattform och distributionstjänst i Microsoft Foundry för agenter. Den erbjuder inbyggd anslutning till tjänster som Azure OpenAI, Azure AI Search, Bing Search och kodkörning.
 
Är du fortfarande osäker på vilket du ska välja?

### Användningsområden
 
Låt oss se om vi kan hjälpa dig genom att gå igenom några vanliga användningsområden:
 
> F: Jag bygger AI-agentprogram för produktion och vill komma igång snabbt
>

>S: Microsoft Agent Framework är ett utmärkt val. Det erbjuder ett enkelt, Python-anpassat API via `FoundryChatClient` som låter dig definiera agenter med verktyg och instruktioner på bara några rader kod.

>F: Jag behöver driftsättning på företagsnivå med Azure-integreringar som Search och kodkörning
>
> A: Microsoft Foundry Agent Service passar bäst. Det är en plattformstjänst som tillhandahåller inbyggda funktioner för flera modeller, Azure AI Search, Bing Search och Azure Functions. Den gör det enkelt att skapa dina agenter i Foundry Portal och distribuera dem i stor skala.
 
> Q: Jag är fortfarande förvirrad, ge mig bara ett alternativ
>
> A: Börja med Microsoft Agent Framework för att skapa dina agenter och använd sedan Microsoft Foundry Agent Service när du behöver distribuera dem och skala upp dem i produktion. Med den här metoden kan du snabbt iterera på agentlogiken och samtidigt ha en tydlig väg till företagsdistribution.
 
Låt oss sammanfatta de viktigaste skillnaderna i en tabell:

| Ramverk | Fokus | Grundläggande begrepp | Användningsfall |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Effektiviserat agent-SDK med verktygsanrop | Agenter, verktyg, Azure Identity | Skapa AI-agenter, använda verktyg, arbetsflöden i flera steg |
| Microsoft Foundry Agent Service | Flexibla modeller, företagssäkerhet, kodgenerering, verktygsanrop | Modularitet, samarbete, processorkestrering | Säker, skalbar och flexibel distribution av AI-agenter |

## Microsofts agenttyper i korthet

Microsoft klassificerar agenter efter plattform, så samma ord kan beskriva olika alternativ. Börja med en fråga: **vem ansvarar för orkestreringen och körmiljön — Microsoft eller du?** Orkestrering innebär att bestämma vad som händer härnäst: anropa en modell, använda ett verktyg eller delegera arbete. Körmiljön är miljön som utför dessa steg.

Håll den frågan åtskild från de beteendebaserade agenttyperna i lektion 01. En målstyrd reseassistent kan använda flera olika Microsoft-plattformar. Här väljer du hur du ska bygga och köra den, inte ändra dess mål. Bestäm först hur mycket av agentens körning du behöver ansvara för och jämför sedan plattformsalternativen.

### Microsoft 365 Copilot

Om dina användare arbetar i Microsoft 365 Copilot kan du välja mellan att utöka Copilots egen motor och att ansluta en agent med en egen motor. Båda metoderna kan ge en agent en plats där människor arbetar; den viktiga skillnaden är vem som styr dess modeller och orkestrering.

| Typ | Vad det är | Vem kör den | Bygg med |
| --- | --- | --- | --- |
| Deklarativ agent | Lägger till dina instruktioner, din kunskap och dina åtgärder i Copilots orkestrerare och modeller. Ärver Microsoft 365:s krav på säkerhet, efterlevnad och ansvarsfull AI. | Microsoft kör motorn i Microsoft 365. Ingen ytterligare agentvärdtjänst krävs. | Agent Builder eller Copilot Studio; Work IQ Dev Tools är den aktuella rekommendationen för scenarier med professionell kodutveckling som stöds. |
| Agent med anpassad motor | Låter dig välja modeller, orkestrering, kunskap och färdigheter för komplexa, autonoma scenarier eller scenarier mellan agenter. | Din valda motor körs utanför Copilots inbyggda orkestrering. Anpassade lösningar kräver värdtjänster utanför Microsoft 365; Copilot Studio erbjuder ett hanterat alternativ. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Välj inte enbart utifrån appen där agenten visas. En upplevelse i Teams eller Outlook innebär inte automatiskt att det är en deklarativ agent. Om du behöver använda egna modeller och orkestrering bakom upplevelsen kan du i stället överväga en agent med anpassad motor. Med en anpassad motor ansvarar du också för att säkerställa att lösningen uppfyller kraven på säkerhet, efterlevnad och ansvarsfull AI.

### Microsoft Foundry Agent Service

I Azure erbjuder Foundry Agent Service ett liknande val mellan konfiguration och kod. Välj en promptagent när instruktioner, en modell och verktyg beskriver vad du behöver. Välj en agent med värdtjänst när programmet behöver tillhandahålla ramverket och orkestreringen.

| Typ | Vad det är | Vem kör den | Välj den när |
| --- | --- | --- | --- |
| Promptagent | En versionshanterad konfiguration av modell, instruktioner och verktyg som anropas via Responses API. | Foundry hanterar orkestrering och körmiljö. | Du vill ha den snabbaste vägen utan att distribuera orkestreringskod. |
| Promptagent med Microsoft Copilot-harness (förhandsversion) | Samma typ av promptagent, med en valfri hanterad harness-körmiljö. | Foundry kör harnessen och dess isolerade arbetsyta. | Du behöver arbetsflöden i flera steg med filer, verktyg eller färdigheter som stöds och accepterar begränsningarna i förhandsversionen. |
| Röstbaserad promptagent | En röstagent i realtid som ansluts via Voice Live. | Foundry hanterar röstorkestreringen. | Du behöver talbaserade interaktioner utan att vara värd för röstorkestreringen. |
| Agent med värdtjänst | Din kod och ditt ramverk, till exempel Microsoft Agent Framework eller LangGraph, körs i en container. | Du ansvarar för agentlogiken; Foundry tillhandahåller slutpunkten, identiteten, skalningen och observerbarheten. | Du behöver ett eget ramverk, tillstånd, mellanprogramvara eller orkestrering av flera agenter. Detta är distributionsvägen för kursens Agent Framework-kod. |

Du behöver inte ha en sparad agent för att anropa Foundry. Anropa Responses API direkt om programmet tillhandahåller modellen, instruktionerna och verktygen för varje begäran. Håll det här alternativet åtskilt från en sparad promptagent: agentdefinitionen finns i programmet i stället för i en versionshanterad Foundry-agentresurs.

> [!NOTE]
> Deklarativa Foundry-arbetsflöden (förhandsversion) avvecklades den 1 december 2026. Använd kodbaserad orkestrering med Microsoft Agent Framework i stället. Avvecklingen påverkar inte kodbaserad orkestrering i agenter med värdtjänst. Se [vägledningen för migrering av arbetsflöden](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-harness — en körmiljö, inte en ny agenttyp

En harness är motorn runt modellen som kör agentloopen. **Microsoft Copilot-harness (förhandsversion)** bestämmer nästa steg vid körning, anropar verktyg, tillämpar färdigheter, arbetar med filer i en sandlåda och delegerar uppgifter till underagenter. Microsoft kör loopen och sandlådan; du tillhandahåller kunskapen, färdigheterna och verktygen.

**I Foundry (offentlig förhandsversion)**, som annonserades den 28 oktober 2026, är harnessen en valfri körmiljö för promptagenter. Din resurs förblir en promptagent, och du anropar den fortfarande via Responses API. Om du väljer den här körmiljön blir agenten inte en agent med värdtjänst.

Den lägger till inbyggda filsystem-, skal-, webbhämtnings- och underagentverktyg, tillsammans med MCP-verktyg som stöds och återanvändbara färdigheter paketerade som mappar med `SKILL.md`. Varje konversation får en separat arbetsyta i en sandlåda. Koppla det här till [kontextteknik i lektion 12](../12-context-engineering/README.md): färdigheter ger agenten återanvändbara procedurer och stödjande kontext för arbetet.

**I Copilot Studio (förhandsversion)** är harnessen ett alternativ till standardharnessen. Beskriv agenten på naturligt språk i stället för att skapa uttryckliga konversationsämnen. Färdigheter ersätter promptverktyg, hooks ersätter ämnen och kodtolken är inbyggd. Minne (förhandsversion) lägger till kontext från tidigare interaktioner; läs [lektion 13](../13-agent-memory/README.md) för de underliggande minnesbegreppen. Att skapa, testa, utvärdera och använda dessa agenter kan förbruka Copilot Credits via användningsbaserad fakturering.

Kontrollera begränsningarna för förhandsversionen innan du väljer den. I Foundry väljer du harnessen endast när du skapar agenten; du kan inte byta för en befintlig agent, och det går inte att använda en egen modell. I Copilot Studio väljer du också vid skapandet, men den aktuella dokumentationen stöder att skapa en agent med harness från en agent med standardharness; det stöds inte att byta tillbaka. Utgå inte från att de två plattformarna har identiska migreringsalternativ. Microsoft rekommenderar inte Foundry-harnessen i förhandsversion för produktionsarbetsbelastningar.

### Vilken ska jag välja?

> Q: Min agent finns i Teams eller Outlook, och jag vill att Microsoft ska köra allt.
>
> A: Välj en deklarativ agent som använder Microsoft 365 Copilots motor.

> Q: Jag vill ha den snabbaste styrda agenten i Azure.
>
> A: Börja med en Foundry-promptagent.

> Q: Min promptagent behöver arbeta med filer, verktyg och färdigheter i flera steg, och förhandsversion går bra.
>
> A: Överväg en promptagent med Microsoft Copilot-harness (förhandsversion).

> Q: Jag behöver ett eget ramverk, tillstånd, mellanprogramvara eller orkestrering av flera agenter.
>
> A: Välj en Foundry-agent med värdtjänst.

> Q: Jag behöver egna modeller och orkestrering, men användarna möter agenten i Microsoft 365 Copilot.
>
> A: Välj en agent med anpassad motor.

Tumregel: **Vill du att Microsoft ska köra hjärnan? Deklarativ agent eller promptagent. Behöver du själv styra hjärnan? Agent med anpassad motor eller agent med värdtjänst.** Här betyder ”hjärnan” orkestrering, inte bara modellval.

### Kunskapskontroll

**1. Är Microsoft Copilot-harness en ny agenttyp?**

<details>
<summary>Svar</summary>

Nej. Det är ett val av körmiljö; en Foundry-promptagent förblir en promptagent.
</details>

**2. Vilken Foundry-agenttyp distribuerar Microsoft Agent Framework-kod?**

<details>
<summary>Svar</summary>

En agent med värdtjänst.
</details>

**3. Vilken Microsoft 365-agenttyp använder Copilots egen orkestrerare?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jag integrera mina befintliga verktyg i Azure-ekosystemet direkt, eller behöver jag fristående lösningar?

Svaret är ja, du kan integrera dina befintliga verktyg i Azure-ekosystemet direkt, särskilt med Microsoft Foundry Agent Service, eftersom den har byggts för att fungera smidigt med andra Azure-tjänster. Du kan till exempel integrera Bing, Azure AI Search och Azure Functions. Det finns också en djupgående integration med Microsoft Foundry.

Microsoft Agent Framework integreras också med Azure-tjänster via `FoundryChatClient` och Azure-identitet, vilket gör att du kan anropa Azure-tjänster direkt från agentens verktyg.

## Exempelkod

För Foundry-anteckningsboken slutför du [kursinställningarna och inloggningskontrollerna](../00-course-setup/README.md#verify-your-setup). Den separata Azure OpenAI-anteckningsboken anropar en modell direkt; en lyckad körning där kontrollerar inte åtkomsten till Foundry-projektet.

- Portalövning: [Skapa en agent i Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Skapa och anropa en Foundry-promptagent med Copilot-harness (förhandsversion)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Distribuera en Agent Framework-agent med värdtjänst](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du fler frågor om AI-agentramverk?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Referenser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Översikt över Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Jämför deklarativa agenter och agenter med anpassad motor i Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Översikt över Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptagenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Distribuera en agent med värdtjänst</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exempel på Microsoft Agent Framework-agent med värdtjänst</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Använd Microsoft Copilot-harness med promptagenter (förhandsversion)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Tillkännagivande av Microsoft Copilot-harness i Foundry (28 oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot-harness i Copilot Studio (förhandsversion)</a>

## Föregående lektion

[Introduktion till AI-agenter och användningsfall för agenter](../01-intro-to-ai-agents/README.md)

## Nästa lektion

[Förstå agentiska designmönster](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->