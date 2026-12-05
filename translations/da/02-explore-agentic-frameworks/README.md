[![Udforskning af AI Agent Frameworks](../../../translated_images/da/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Udforsk AI Agent Frameworks

AI agent frameworks er softwareplatforme designet til at forenkle oprettelsen, udrulningen og styringen af AI-agenter. Disse frameworks giver udviklere forudbyggede komponenter, abstraktioner og værktøjer, der effektiviserer udviklingen af komplekse AI-systemer.

Disse frameworks hjælper udviklere med at fokusere på de unikke aspekter af deres applikationer ved at tilbyde standardiserede tilgange til almindelige udfordringer i udviklingen af AI-agenter. De forbedrer skalerbarhed, tilgængelighed og effektivitet i opbygningen af AI-systemer.

## Introduktion 

Denne lektion vil dække:

- Hvad er AI Agent Frameworks, og hvad gør de det muligt for udviklere at opnå?
- Hvordan kan teams bruge disse til hurtigt at prototype, iterere og forbedre deres agents kapaciteter?
- Hvad er forskellene mellem frameworkene og værktøjerne skabt af Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> og <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jeg integrere mine eksisterende Azure økosystemværktøjer direkte, eller har jeg brug for selvstændige løsninger?
- Hvad er Microsoft Foundry Agent Service, og hvordan hjælper det mig?
- Hvilke Microsoft agenttyper passer til dine behov, og hvordan ændrer Microsoft Copilot harness (preview) runtime?

## Læringsmål

Målet med denne lektion er at hjælpe dig med at forstå:

- Rollen af AI Agent Frameworks i AI-udvikling.
- Hvordan man udnytter AI Agent Frameworks til at bygge intelligente agenter.
- Nøglefunktioner, der muliggøres af AI Agent Frameworks.
- Forskellene mellem Microsoft Agent Framework og Microsoft Foundry Agent Service.
- Hvordan man vælger Microsoft agenttyper baseret på, hvem der ejer orkestrering og runtime, og skelner en agenttype fra Microsoft Copilot harness (preview).

## Hvad er AI Agent Frameworks, og hvad gør de det muligt for udviklere at gøre?

Traditionelle AI Frameworks kan hjælpe dig med at integrere AI i dine apps og gøre disse apps bedre på følgende måder:

- **Personalisering**: AI kan analysere brugeradfærd og præferencer for at tilbyde personlige anbefalinger, indhold og oplevelser.
Eksempel: Streamingtjenester som Netflix bruger AI til at foreslå film og shows baseret på visningshistorik, hvilket øger brugerengagement og tilfredshed.
- **Automatisering og effektivitet**: AI kan automatisere gentagne opgaver, strømline arbejdsgange og forbedre operationel effektivitet.
Eksempel: Kundeserviceapps bruger AI-drevne chatbots til at håndtere almindelige forespørgsler, hvilket reducerer svartider og frigør menneskelige agenter til mere komplekse sager.
- **Forbedret brugeroplevelse**: AI kan forbedre den samlede brugeroplevelse ved at tilbyde intelligente funktioner som stemmegenkendelse, naturlig sprogbehandling og forudsigende tekst.
Eksempel: Virtuelle assistenter som Siri og Google Assistant bruger AI til at forstå og svare på stemmekommandoer, hvilket gør det lettere for brugere at interagere med deres enheder.

### Det lyder jo godt, så hvorfor har vi brug for AI Agent Framework?

AI Agent frameworks repræsenterer noget mere end bare AI frameworks. De er designet til at muliggøre oprettelsen af intelligente agenter, der kan interagere med brugere, andre agenter og miljøet for at opnå specifikke mål. Disse agenter kan udvise autonom adfærd, træffe beslutninger og tilpasse sig ændrede betingelser. Lad os se på nogle nøglefunktioner, som AI Agent Frameworks muliggør:

- **Agent-samarbejde og koordinering**: Muliggør oprettelse af flere AI-agenter, der kan arbejde sammen, kommunikere og koordinere for at løse komplekse opgaver.
- **Automatisering og styring af opgaver**: Tilbyder mekanismer til at automatisere flertrins-arbejdsgange, opgavedelegering og dynamisk opgavestyring blandt agenter.
- **Kontekstuel forståelse og tilpasning**: Udruster agenter med evnen til at forstå kontekst, tilpasse sig skiftende miljøer og træffe beslutninger baseret på realtidsinformation.

Så kort sagt, agenter giver dig mulighed for at gøre mere, tage automatisering til næste niveau, skabe mere intelligente systemer, der kan tilpasse sig og lære af deres miljø.

## Hvordan kan man hurtigt prototype, iterere og forbedre agentens kapaciteter?

Dette er en hurtigt udviklende industri, men der er nogle ting, der er fælles for de fleste AI Agent Frameworks, som kan hjælpe dig med hurtigt at prototype og iterere, nemlig modulære komponenter, samarbejdsværktøjer og læring i realtid. Lad os dykke ned i dem:

- **Brug modulære komponenter**: AI SDK'er tilbyder forudbyggede komponenter såsom AI- og hukommelsesforbindelser, funktionkald ved hjælp af naturligt sprog eller kode-plugins, promptskabeloner med mere.
- **Udnyt samarbejdsværktøjer**: Design agenter med specifikke roller og opgaver, hvilket gør det muligt for dem at teste og forfine samarbejdsprocesser.
- **Lær i realtid**: Implementer feedback-sløjfer, hvor agenter lærer af interaktioner og justerer deres adfærd dynamisk.

### Brug modulære komponenter

SDK'er som Microsoft Agent Framework tilbyder forudbyggede komponenter såsom AI-forbindelser, værktøjsdefinitioner og agentstyring.

**Hvordan teams kan bruge disse**: Teams kan hurtigt samle disse komponenter for at skabe en funktionel prototype uden at starte fra bunden, hvilket tillader hurtig eksperimentering og iteration.

**Hvordan det fungerer i praksis**: Du kan bruge en forudbygget parser til at ekstrahere information fra brugerinput, en hukommelsesmodul til at gemme og hente data, samt en prompt-generator til at interagere med brugere, alt sammen uden at skulle bygge disse komponenter fra bunden.

**Eksempelkode**. Lad os se på et eksempel på, hvordan du kan bruge Microsoft Agent Framework med `FoundryChatClient` for at få modellen til at svare på brugerinput med værktøjskald:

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

Hvad du kan se fra dette eksempel, er hvordan du kan udnytte en forudbygget parser til at ekstrahere nøgleinformation fra brugerinput, såsom oprindelse, destination og dato for en flybestillingsforespørgsel. Denne modulære tilgang tillader dig at fokusere på det overordnede logikniveau.

### Udnyt samarbejdsværktøjer

Frameworks som Microsoft Agent Framework muliggør oprettelse af flere agenter, der kan arbejde sammen.

**Hvordan teams kan bruge disse**: Teams kan designe agenter med specifikke roller og opgaver, hvilket gør det muligt at teste og forfine samarbejdsprocesser og forbedre systemets samlede effektivitet.

**Hvordan det fungerer i praksis**: Du kan skabe et team af agenter, hvor hver agent har en specialiseret funktion, såsom dataindhentning, analyse eller beslutningstagning. Disse agenter kan kommunikere og dele information for at opnå et fælles mål, såsom at besvare en brugerspørgsmål eller fuldføre en opgave.

**Eksempelkode (Microsoft Agent Framework)**:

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

Hvad du ser i den foregående kode, er, hvordan du kan oprette en opgave, der involverer flere agenter, der arbejder sammen for at analysere data. Hver agent udfører en specifik funktion, og opgaven udføres ved at koordinere agenterne for at opnå det ønskede resultat. Ved at oprette dedikerede agenter med specialiserede roller kan du forbedre opgavernes effektivitet og ydeevne.

### Lær i realtid

Avancerede frameworks tilbyder muligheder for realtids kontekstforståelse og tilpasning.

**Hvordan teams kan bruge disse**: Teams kan implementere feedback-sløjfer, hvor agenter lærer af interaktioner og justerer deres adfærd dynamisk, hvilket fører til kontinuerlig forbedring og forfining af kapaciteter.

**Hvordan det fungerer i praksis**: Agenter kan analysere brugerfeedback, miljødata og opgaveudfald for at opdatere deres vidensbase, justere beslutningsalgoritmer og forbedre ydeevnen over tid. Denne iterative læringsproces gør, at agenter kan tilpasse sig ændrede betingelser og brugerpræferencer, hvilket øger systemets samlede effektivitet.

## Hvad er forskellene mellem Microsoft Agent Framework og Microsoft Foundry Agent Service?

Der er mange måder at sammenligne disse tilgange på, men lad os se på nogle nøgleforskelle hvad angår design, kapaciteter og målrettede anvendelsestilfælde:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework leverer et strømlinet SDK til at bygge AI-agenter ved hjælp af `FoundryChatClient`. Det gør det muligt for udviklere at skabe agenter, der udnytter Azure OpenAI-modeller med indbygget værktøjskald, samtalestyring og enterprise-niveau sikkerhed gennem Azure-identity.

**Anvendelsestilfælde**: Bygning af produktionsklare AI-agenter med brug af værktøjer, flertrins workflows og enterprise integrationsscenarier.

Her er nogle vigtige kernekoncepter i Microsoft Agent Framework:

- **Agenter**. En agent oprettes via `FoundryChatClient` og konfigureres med et navn, instruktioner og værktøjer. Agenten kan:
  - **Behandle brugermeddelelser** og generere svar ved brug af Azure OpenAI-modeller.
  - **Kalder værktøjer** automatisk baseret på samtalekontekst.
  - **Vedligeholde samtalestate** over flere interaktioner.

  Her er et kodestykke, der viser, hvordan man opretter en agent:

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

- **Værktøjer**. Frameworket støtter definition af værktøjer som Python-funktioner, som agenten kan kalde automatisk. Værktøjer registreres ved oprettelse af agenten:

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

- **Multi-agent koordinering**. Du kan oprette flere agenter med forskellige specialiseringer og koordinere deres arbejde:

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

- **Azure Identity Integration**. Frameworket bruger `AzureCliCredential` (eller `DefaultAzureCredential`) til sikker, nøglefri autentificering, hvilket eliminerer behovet for direkte at håndtere API-nøgler.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidligere Azure AI Agent Service) er en managed platform for opbygning, udrulning og skalering af agenter. Den understøtter prompt-agenter, stemmebaserede prompt-agenter og hostede agenter med understøttede modeller og værktøjer fra Microsoft Foundry.

Foundry håndterer identitet, skalering og observabilitet. Dit valg af agenttype bestemmer, om Foundry håndterer orkestreringen eller kører din egen agentkode.

Dette kursus bruger Microsoft Agent Framework med Foundry Agent Service V2. Udrul din frameworkkode som en hostet agent, når du ønsker Foundry-administreret hosting.

Preview-status afhænger af funktionen. Microsoft Copilot harness (preview) er en valgfri runtime, ikke status for hele tjenesten.

SDK-koderne og thread/run-koncepterne nedenfor illustrerer den ældre Agent Service API, ikke kursus' V2 Responses API-stak. Brug den linkede [aktuelle prompt-agent dokumentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) for den model. Det ældre eksempel opretter en agent med et brugerdefineret værktøj:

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

### Kernekoncepter

Microsoft Foundry Agent Service har følgende kernekoncepter:

- **Agent**. Microsoft Foundry Agent Service integreres med Microsoft Foundry. Inden for Microsoft Foundry fungerer en AI Agent som en "smart" microservice, der kan bruges til at besvare spørgsmål (RAG), udføre handlinger eller fuldstændigt automatisere arbejdsprocesser. Dette opnås ved at kombinere kraften af generative AI-modeller med værktøjer, der tillader adgang til og interaktion med datakilder fra den virkelige verden. Her er et eksempel på en agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    I dette eksempel oprettes en agent med modellen `gpt-5-mini`, et navn `my-agent` og instruktioner `You are helpful agent`. Agenten er udstyret med værktøjer og ressourcer til at udføre kodefortolkningsopgaver.

- **Thread og beskeder**. Thread er et andet vigtigt begreb. Den repræsenterer en samtale eller interaktion mellem en agent og en bruger. Threads kan bruges til at følge samtalens forløb, gemme kontekstinformation og håndtere tilstanden for interaktionen. Her er et eksempel på en thread:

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

    I den foregående kode oprettes en thread. Derefter sendes en besked til threaden. Ved at kalde `create_and_process_run` bliver agenten anmodet om at udføre arbejde på threaden. Til sidst hentes beskederne og logges for at se agentens svar. Beskederne angiver samtalens forløb mellem bruger og agent. Det er også vigtigt at forstå, at beskeder kan være af forskellige typer såsom tekst, billede eller fil, som agentens arbejde for eksempel har resulteret i; f.eks. et billede eller et tekstsvar. Som udvikler kan du så bruge disse informationer til yderligere at behandle svaret eller præsentere det for brugeren.

- **Integreres med Microsoft Agent Framework**. Microsoft Foundry Agent Service fungerer problemfrit med Microsoft Agent Framework, hvilket betyder, at du kan bygge agenter ved brug af `FoundryChatClient` og udrulle dem gennem Agent Service til produktionsscenarier.

**Anvendelsestilfælde**: Microsoft Foundry Agent Service er designet til virksomhedsapplikationer, der kræver sikker, skalerbar og fleksibel AI agent udrulning.

## Hvad er forskellen på disse tilgange?
 
Det lyder som om der er overlap, men der er nogle nøgleforskelle hvad angår design, kapaciteter og målrettede anvendelsestilfælde:
 
- **Microsoft Agent Framework (MAF)**: Er et produktionsklart SDK til at bygge AI-agenter. Det tilbyder et strømlinet API til at oprette agenter med værktøjskald, samtalestyring og Azure identitetsintegration.
- **Microsoft Foundry Agent Service**: Er en platform og udrulningstjeneste i Microsoft Foundry for agenter. Den tilbyder indbygget forbindelse til tjenester som Azure OpenAI, Azure AI Search, Bing Search og kodeeksekvering.
 
Er du stadig i tvivl om, hvilken du skal vælge?

### Anvendelsestilfælde
 
Lad os se, om vi kan hjælpe dig ved at gennemgå nogle almindelige anvendelsestilfælde:
 
> Q: Jeg bygger produktions- AI agent applikationer og vil hurtigt i gang
>

>A: Microsoft Agent Framework er et fremragende valg. Det tilbyder et enkelt, Pythonisk API via `FoundryChatClient`, der lader dig definere agenter med værktøjer og instruktioner på få linjer kode.

>Q: Jeg har brug for enterprise-niveau udrulning med Azure-integrationer som Search og kodeeksekvering
>
> A: Microsoft Foundry Agent Service er det bedste valg. Det er en platformtjeneste, der tilbyder indbyggede kapaciteter til flere modeller, Azure AI Search, Bing Search og Azure Functions. Det gør det nemt at bygge dine agenter i Foundry-portalen og udrulle dem i stor skala.
 
> Q: Jeg er stadig forvirret, giv mig bare én mulighed
>
> A: Start med Microsoft Agent Framework til at bygge dine agenter, og brug så Microsoft Foundry Agent Service, når du skal udrulle og skalere dem i produktion. Denne tilgang giver dig mulighed for hurtigt at iterere på agentlogikken samtidig med, at du har en klar vej til enterprise-udrulning.
 
Lad os opsummere de vigtigste forskelle i en tabel:

| Framework | Fokus | Kernekoncepter | Anvendelsestilfælde |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Strømlinet agent-SDK med værkstøjskald | Agenter, Værktøjer, Azure Identity | Bygning af AI-agenter, brug af værktøjer, flertrins-arbejdsgange |
| Microsoft Foundry Agent Service | Fleksible modeller, virksomhedssikkerhed, kodegenerering, værkstøjskald | Modularitet, Samarbejde, Procesorkestrering | Sikker, skalerbar og fleksibel AI-agent-implementering |

## Microsoft agenttyper på et øjeblik

Microsoft klassificerer agenter efter platform, så det samme ord kan beskrive forskellige valg. Start med et spørgsmål: **hvem ejer orkestreringen og runtime — Microsoft eller dig?** Orkestrering betyder at beslutte, hvad der sker næste: kalde en model, bruge et værktøj eller delegere arbejde. Runtime er det miljø, der udfører disse trin.

Hold det spørgsmål adskilt fra de adfærdsbaserede agenttyper i Lektion 01. En målbaseret rejseassistent kan bruge flere forskellige Microsoft-platforme. Her vælger du, hvordan du bygger og kører den, ikke ændrer dens mål. Beslut først, hvor meget af agentens udførelse du skal eje, og sammenlign derefter platformmulighederne.

### Microsoft 365 Copilot

Hvis dine brugere arbejder i Microsoft 365 Copilot, vælg mellem at udvide Copilots egen motor og forbinde en agent med sin egen motor. Begge tilgange kan placere en agent, hvor folk arbejder; den vigtige forskel er, hvem der kontrollerer dens modeller og orkestrering.

| Type | Hvad det er | Hvem kører det | Byg med |
| --- | --- | --- | --- |
| Deklarativ agent | Tilføjer dine instruktioner, viden og handlinger til Copilots orkestrator og modeller. Arver Microsoft 365's sikkerheds-, overholdelses- og Responsible AI-krav. | Microsoft kører motoren i Microsoft 365. Ingen ekstra agent-hosting. | Agent Builder eller Copilot Studio; Work IQ Dev Tools er den nuværende anbefaling til understøttede pro-kode scenarier. |
| Agent med egen motor | Lader dig vælge modeller, orkestrering, viden og færdigheder til komplekse, autonome eller agent-til-agent scenarier. | Din valgte motor kører uden for Copilots indbyggede orkestrering. Tilpassede løsninger kræver hosting uden for Microsoft 365; Copilot Studio giver en administreret mulighed. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Vælg ikke kun ud fra den app, hvor agenten vises. En Teams- eller Outlook-oplevelse betyder ikke automatisk en deklarativ agent. Hvis du har brug for dine egne modeller og orkestrering bag den oplevelse, overvej en agent med egen motor i stedet. Med en agent med egen motor er du også ansvarlig for at sikre, at din løsning opfylder dens sikkerheds-, overholdelses- og Responsible AI-krav.

### Microsoft Foundry Agent Service

I Azure tilbyder Foundry Agent Service et lignende valg mellem konfiguration og kode. Vælg en prompt-agent, når instruktioner, en model og værktøjer beskriver, hvad du har brug for. Vælg en hosted agent, når din applikation skal levere framework og orkestrering.

| Type | Hvad det er | Hvem kører det | Vælg det når |
| --- | --- | --- | --- |
| Prompt-agent | En versioneret konfiguration af model, instruktioner og værktøjer, kaldt gennem Responses API. | Foundry kører orkestrering og runtime. | Du ønsker den hurtigste vej uden at implementere orkestreringskode. |
| Stemmebaseret prompt-agent | En realtid-stemmeagent forbundet via Voice Live. | Foundry håndterer stemme-orkestrering. | Du har brug for talte interaktioner uden hosting af stemme-orkestrering. |
| Hosted agent | Din kode og framework, såsom Microsoft Agent Framework eller LangGraph, der kører i en container. | Du ejer agentlogikken; Foundry leverer endepunkt, identitet, skalering og overvågning. | Du har brug for dit eget framework, tilstand, middleware eller multi-agent orkestrering. Dette er implementeringsvejen for kursusets Agent Framework-kode. |

At kalde Foundry kræver ikke en gemt agent. Kald Responses API direkte, hvis din applikation leverer model, instruktioner og værktøjer ved hver anmodning. Hold denne mulighed adskilt fra en gemt prompt-agent: agentdefinitionen lever i din applikation i stedet for i en versioneret Foundry-agentressource.

> [!NOTE]
> Foundrys deklarative arbejdsgange (preview) blev udfaset den 1. december 2026. Brug kodebaseret orkestrering med Microsoft Agent Framework i stedet. Denne udfasning påvirker ikke kodebaseret orkestrering i hosted agenter. Se [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — en runtime, ikke en ny agenttype

En harness er motoren omkring modellen, der kører agent-loopet. Den **Microsoft Copilot harness (preview)** beslutter næste skridt ved runtime, kalder værktøjer, anvender færdigheder, arbejder med filer i en sandbox og delegerer opgaver til subagenter. Microsoft kører dette loop og sandbox; du leverer viden, færdigheder og værktøjer.

**I Foundry (offentlig preview)**, annonceret den 28. oktober 2026, er harness en valgfri runtime til prompt-agenter. Din ressource forbliver en prompt-agent, og du kalder den stadig gennem Responses API. Valget af denne runtime ændrer ikke din agent til en hosted agent.

Den tilføjer indbyggede filsystem-, shell-, web-fetch- og subagent-værktøjer, sammen med understøttede MCP-værktøjer og genanvendelige færdigheder pakket som mapper med `SKILL.md`. Hver samtale får et separat sandboxed arbejdsområde. Forbind denne idé til [context engineering i Lektion 12](../12-context-engineering/README.md): færdigheder giver agenten genanvendelige procedurer og støttende kontekst til dens arbejde.

**I Copilot Studio (preview)** er harness et alternativ til standard-harness. Beskriv agenten i naturligt sprog i stedet for at forfatte eksplicitte samtaletemaer. Færdigheder erstatter prompt-værktøjer, hooks erstatter temaer, og kodefortolker er indbygget. Hukommelse (preview) tilføjer kontekst fra tidligere interaktioner; se [Lektion 13](../13-agent-memory/README.md) for de underliggende hukommelsesbegreber. Bygning, test, evaluering og brug af disse agenter kan forbruge Copilot Credits gennem forbrugsbaseret fakturering.

Tjek preview-grænser før valg. I Foundry vælg harness kun ved oprettelse af agenten; du kan ikke skifte en eksisterende agent, og bring-your-own-model understøttes ikke. I Copilot Studio vælger du også ved oprettelse, men den nuværende dokumentation understøtter at oprette en harness-drevet agent fra en standard-harness agent; tilbageførsel understøttes ikke. Antag ikke, at de to platforme har identiske migrationsmuligheder. Microsoft anbefaler ikke Foundry harness preview til produktionsarbejdsbelastninger.

### Hvilken skal jeg vælge?

> Q: Min agent lever i Teams eller Outlook, og jeg ønsker, at Microsoft kører alting.
>
> A: Vælg en deklarativ agent, der bruger Microsoft 365 Copilots motor.

> Q: Jeg vil have den hurtigste styrede agent i Azure.
>
> A: Start med en Foundry prompt-agent.

> Q: Min prompt-agent har brug for flertrins arbejde med filer, værktøjer og færdigheder, og preview er OK.
>
> A: Overvej en prompt-agent med Microsoft Copilot harness (preview).

> Q: Jeg har brug for mit eget framework, tilstand, middleware eller multi-agent orkestrering.
>
> A: Vælg en Foundry hosted agent.

> Q: Jeg har brug for mine egne modeller og orkestrering, men brugere møder agenten i Microsoft 365 Copilot.
>
> A: Vælg en agent med egen motor.

Regel: **Vil du have, at Microsoft skal køre hjernen? Deklarativ eller prompt-agent. Har du brug for at eje hjernen? Agent med egen motor eller hosted agent.** Her betyder "hjerne" orkestrering, ikke blot modelvalg.

### Videnstest

**1. Er Microsoft Copilot harness en ny agenttype?**

<details>
<summary>Svar</summary>

Nej. Det er et runtime-valg; en Foundry prompt-agent forbliver en prompt-agent.
</details>

**2. Hvilken Foundry agenttype deployer Microsoft Agent Framework-kode?**

<details>
<summary>Svar</summary>

En hosted agent.
</details>

**3. Hvilken Microsoft 365 agenttype bruger Copilots egen orkestrator?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jeg integrere mine eksisterende Azure-økosystemværktøjer direkte, eller har jeg brug for selvstændige løsninger?

Svaret er ja, du kan integrere dine eksisterende Azure-økosystemværktøjer direkte især med Microsoft Foundry Agent Service, da den er bygget til at fungere problemfrit med andre Azure-tjenester. Du kan for eksempel integrere Bing, Azure AI Search og Azure Functions. Der er også dyb integration med Microsoft Foundry.

Microsoft Agent Framework integrerer også med Azure-tjenester gennem `FoundryChatClient` og Azure identity, hvilket lader dig kalde Azure-tjenester direkte fra dine agentværktøjer.

## Eksempelkoder

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du flere spørgsmål om AI Agent Frameworks?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre lærende, deltage i kontortid og få svar på dine spørgsmål om AI-agenter.

## Referencer

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversigt over Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Sammenlign Microsoft 365 Copilot deklarative og agenttyper med egen motor</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Oversigt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Brug Microsoft Copilot harness med prompt-agenter (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness i Foundry annoncering (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness i Copilot Studio (preview)</a>

## Forrige lektion

[Introduktion til AI-agenter og anvendelsestilfælde](../01-intro-to-ai-agents/README.md)

## Næste lektion

[Forstå agentiske designmønstre](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->