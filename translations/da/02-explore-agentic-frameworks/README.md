[![Udforskning af AI-agentframeworks](../../../translated_images/da/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Udforsk AI-agentframeworks

AI-agentframeworks er softwareplatforme, der er udviklet til at gøre det nemmere at oprette, implementere og administrere AI-agenter. Disse frameworks giver udviklere forudbyggede komponenter, abstraktioner og værktøjer, der effektiviserer udviklingen af komplekse AI-systemer.

Disse frameworks hjælper udviklere med at fokusere på de unikke aspekter af deres applikationer ved at tilbyde standardiserede metoder til almindelige udfordringer i udviklingen af AI-agenter. De øger skalerbarheden, tilgængeligheden og effektiviteten ved opbygning af AI-systemer.

## Introduktion 

Denne lektion gennemgår:

- Hvad er AI-agentframeworks, og hvad gør de udviklere i stand til?
- Hvordan kan teams bruge dem til hurtigt at prototype, iterere og forbedre agentens funktioner?
- Hvad er forskellene mellem de frameworks og værktøjer, der er udviklet af Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> og <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jeg integrere mine eksisterende værktøjer i Azure-økosystemet direkte, eller har jeg brug for selvstændige løsninger?
- Hvad er Microsoft Foundry Agent Service, og hvordan hjælper det mig?
- Hvilke Microsoft-agenttyper passer til dine behov, og hvordan påvirker Microsoft Copilot-harnessen (preview) runtime-miljøet?

## Læringsmål

Målet med denne lektion er at hjælpe dig med at forstå:

- AI-agentframeworks' rolle i AI-udvikling.
- Hvordan man udnytter AI-agentframeworks til at bygge intelligente agenter.
- Vigtige funktioner, som AI-agentframeworks muliggør.
- Forskellene mellem Microsoft Agent Framework og Microsoft Foundry Agent Service.
- Hvordan man vælger Microsoft-agenttyper ud fra, hvem der ejer orkestreringen og runtime-miljøet, og skelner mellem en agenttype og Microsoft Copilot-harnessen (preview).

## Hvad er AI-agentframeworks, og hvad gør de udviklere i stand til?

Traditionelle AI-frameworks kan hjælpe dig med at integrere AI i dine apps og gøre dem bedre på følgende måder:

- **Personalisering**: AI kan analysere brugeradfærd og præferencer for at give personlige anbefalinger, indhold og oplevelser.
Eksempel: Streamingtjenester som Netflix bruger AI til at foreslå film og serier baseret på visningshistorik, hvilket øger brugernes engagement og tilfredshed.
- **Automatisering og effektivitet**: AI kan automatisere gentagne opgaver, strømline arbejdsgange og forbedre driftseffektiviteten.
Eksempel: Kundeserviceapps bruger AI-drevne chatbots til at håndtere almindelige forespørgsler, reducere svartider og frigøre menneskelige agenter til mere komplekse opgaver.
- **Forbedret brugeroplevelse**: AI kan forbedre den samlede brugeroplevelse ved at levere intelligente funktioner som talegenkendelse, naturlig sprogbehandling og forudsigende tekst.
Eksempel: Virtuelle assistenter som Siri og Google Assistant bruger AI til at forstå og besvare stemmekommandoer, hvilket gør det nemmere for brugerne at interagere med deres enheder.

### Det lyder jo alt sammen fantastisk, så hvorfor har vi brug for AI-agentframeworket?

AI-agentframeworks er mere end blot AI-frameworks. De er udviklet til at gøre det muligt at skabe intelligente agenter, der kan interagere med brugere, andre agenter og omgivelserne for at nå bestemte mål. Disse agenter kan udvise selvstændig adfærd, træffe beslutninger og tilpasse sig ændrede forhold. Lad os se på nogle af de vigtigste funktioner, som AI-agentframeworks muliggør:

- **Samarbejde og koordinering mellem agenter**: Gør det muligt at oprette flere AI-agenter, der kan arbejde sammen, kommunikere og koordinere for at løse komplekse opgaver.
- **Automatisering og håndtering af opgaver**: Tilbyder mekanismer til automatisering af arbejdsgange med flere trin, uddelegering af opgaver og dynamisk opgavestyring mellem agenter.
- **Kontekstforståelse og tilpasning**: Giver agenter evnen til at forstå konteksten, tilpasse sig ændrede miljøer og træffe beslutninger på baggrund af oplysninger i realtid.

Kort sagt giver agenter dig mulighed for at gøre mere, tage automatisering til næste niveau og skabe mere intelligente systemer, der kan tilpasse sig og lære af deres omgivelser.

## Hvordan kan man hurtigt prototype, iterere og forbedre agentens funktioner?

Dette område udvikler sig hurtigt, men mange AI-agentframeworks har fælles træk, der kan hjælpe dig med hurtigt at prototype og iterere, nemlig modulære komponenter, samarbejdsværktøjer og læring i realtid. Lad os se nærmere på dem:

- **Brug modulære komponenter**: AI-SDK'er tilbyder forudbyggede komponenter såsom AI- og hukommelsesconnectorer, funktionskald via naturligt sprog eller kodeplugins, promptskabeloner og meget mere.
- **Udnyt samarbejdsværktøjer**: Design agenter med specifikke roller og opgaver, så de kan teste og finpudse samarbejdsbaserede arbejdsgange.
- **Lær i realtid**: Implementer feedbacksløjfer, hvor agenter lærer af interaktioner og dynamisk tilpasser deres adfærd.

### Brug modulære komponenter

SDK'er som Microsoft Agent Framework tilbyder forudbyggede komponenter såsom AI-connectorer, værktøjsdefinitioner og agentstyring.

**Sådan kan teams bruge dem**: Teams kan hurtigt samle disse komponenter til en funktionel prototype uden at starte fra bunden, så de kan eksperimentere og iterere hurtigt.

**Sådan fungerer det i praksis**: Du kan bruge en forudbygget parser til at udtrække oplysninger fra brugerinput, et hukommelsesmodul til at gemme og hente data og en promptgenerator til at interagere med brugere – uden at skulle bygge disse komponenter fra bunden.

**Eksempelkode**. Lad os se på et eksempel på, hvordan du kan bruge Microsoft Agent Framework sammen med `FoundryChatClient` til at få modellen til at besvare brugerinput ved hjælp af værktøjskald:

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

Dette eksempel viser, hvordan du kan udnytte en forudbygget parser til at udtrække vigtige oplysninger fra brugerinput, såsom afgangssted, destination og dato fra en forespørgsel om flybooking. Denne modulære tilgang lader dig fokusere på logikken på højt niveau.

### Udnyt samarbejdsværktøjer

Frameworks som Microsoft Agent Framework gør det nemmere at oprette flere agenter, der kan arbejde sammen.

**Sådan kan teams bruge dem**: Teams kan designe agenter med specifikke roller og opgaver, så de kan teste og finpudse samarbejdsbaserede arbejdsgange og forbedre systemets samlede effektivitet.

**Sådan fungerer det i praksis**: Du kan oprette et team af agenter, hvor hver agent har en specialiseret funktion, f.eks. datahentning, analyse eller beslutningstagning. Agenterne kan kommunikere og dele oplysninger for at nå et fælles mål, f.eks. at besvare en brugerforespørgsel eller fuldføre en opgave.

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

Den foregående kode viser, hvordan du kan oprette en opgave, hvor flere agenter arbejder sammen om at analysere data. Hver agent udfører en bestemt funktion, og opgaven udføres ved at koordinere agenterne, så det ønskede resultat nås. Ved at oprette dedikerede agenter med specialiserede roller kan du forbedre opgavens effektivitet og ydeevne.

### Lær i realtid

Avancerede frameworks har funktioner til forståelse af kontekst og tilpasning i realtid.

**Sådan kan teams bruge dem**: Teams kan implementere feedbacksløjfer, hvor agenter lærer af interaktioner og dynamisk tilpasser deres adfærd, hvilket fører til løbende forbedringer og videreudvikling af funktionerne.

**Sådan fungerer det i praksis**: Agenter kan analysere brugerfeedback, miljødata og opgaveresultater for at opdatere deres vidensbase, justere beslutningsalgoritmer og forbedre ydeevnen over tid. Denne iterative læringsproces gør det muligt for agenter at tilpasse sig ændrede forhold og brugerpræferencer og dermed øge systemets samlede effektivitet.

## Hvad er forskellene mellem Microsoft Agent Framework og Microsoft Foundry Agent Service?

Der er mange måder at sammenligne disse tilgange på, men lad os se på nogle vigtige forskelle med hensyn til design, funktioner og målrettede anvendelsestilfælde:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework leverer SDK'er til at bygge agenter og arbejdsgange med flere agenter. `FoundryChatClient` forbinder din applikation med en modelimplementering i et Foundry-projekt; det opretter eller publicerer ikke en agent, der administreres af Foundry. Koden og værktøjerne kører i den kaldende proces, og Azure-identitet giver adgang uden nøgler.

**Anvendelsestilfælde**: Opbygning af produktionsklare AI-agenter med værktøjsbrug, arbejdsgange med flere trin og scenarier med integration til virksomheder.

Her er nogle vigtige grundbegreber i Microsoft Agent Framework:

- **Agenter**. `FoundryChatClient` er modelklienten. Når du kalder `provider.as_agent()` oprettes der en Agent Framework-agent i din applikation, konfigureret med et navn, instruktioner og værktøjer. Agenten kan:
  - **Behandle brugerbeskeder** og generere svar ved hjælp af en modelimplementering i dit Foundry-projekt.
  - **Kalder værktøjer** automatisk ud fra samtalens kontekst.
  - **Fortsætte en samtale** når din applikation genbruger den samme tråd.

  Her er et kodestykke, der viser, hvordan du opretter en agent:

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

- **Værktøjer**. Frameworket understøtter definition af værktøjer som Python-funktioner, som agenten automatisk kan kalde. Værktøjer registreres, når agenten oprettes:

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

- **Koordinering mellem flere agenter**. Du kan oprette flere agenter med forskellige specialiseringer og koordinere deres arbejde:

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

- **Azure-identitetsintegration**. Frameworket bruger `AzureCliCredential` (eller `DefaultAzureCredential`) til sikker godkendelse uden nøgler, så du ikke behøver at administrere API-nøgler direkte.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidligere Azure AI Agent Service) er en administreret platform til at bygge, implementere og skalere agenter. Den understøtter promptagenter, stemmebaserede promptagenter og hostede agenter samt modeller og værktøjer, der understøttes af Microsoft Foundry.

Foundry leverer identitet, skalering og observerbarhed. Dit valg af agenttype afgør, om Foundry administrerer orkestreringen, eller om din egen agentkode køres.

Den primære Python-notesbog kører agenten i din kerne og sender anmodninger til projektets Responses API. Hvis agenten i stedet skal køre i Foundry, skal du oprette en administreret promptagent eller implementere din frameworkkode som en hostet agent.

### Opret en administreret promptagent

I modsætning til `provider.as_agent()`, `project.agents.create_version()` gemmer en versioneret definition i dit projekt. Dette eksempel bruger konfigurationen fra [Kursusopsætning](../00-course-setup/README.md). Det stiller en menuassistent to spørgsmål i den samme samtale og fjerner derefter samtalen og den version, det oprettede.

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

### Opret en promptagent med Microsoft Copilot-harnessen (preview)

Harnessen er et valgfrit runtime-miljø for en **ny promptagent**, og ikke en anden agenttype. Kør [eksemplet på oprettelse og kald af harnessen](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) fra roden af repositoriet, når du har gennemført [Kursusopsætning](../00-course-setup/README.md). Det bruger projektets endpoint og modelimplementering i `.env`, opretter en promptagent med et unikt navn, kalder den via en agentafgrænset Responses-klient og sletter derefter samtalen og agenten.

Eksemplet beder harnessen om at oprette og læse en fiktiv rejseplan i sit isolerede arbejdsområde. De indbyggede arbejdsområdeværktøjer er aktiveret som standard, men tilgængeligheden af modeller og værktøjer afhænger af projektets område og tjenestens politik. Projektet kræver **Foundry User**, og modellen skal understøtte ræsonnering og værktøjskald i et område, der understøtter harnessen. Preview-funktioner kan ændres, og Microsoft anbefaler ikke Foundry-harnessens preview til produktion. Harnessen kræver en eksplicit samtale og det agentafgrænsede endpoint; erstat det ikke med projektets Responses-endpoint eller `previous_response_id`.

### Implementer en hostet agent

En hostet agent kører din frameworkkode i Foundry. I modsætning til promptagenteksemplet ovenfor pakkes og implementeres applikationskode med denne metode, og den kræver rollen **Foundry Project Manager** i et kompatibelt projekt/samt forudsætninger for hostede agenter, f.eks. Application Insights. Følg [hurtigstarten for hostede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og dens [Microsoft Agent Framework Responses-eksempel](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) for at se en aktuel arbejdsgang fra start til slut til oprettelse, implementering, kald og oprydning.

Den eksisterende [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) viser, hvordan frameworkkode lokalt kan levere Responses-protokollen; i sig selv er det ikke en Foundry-implementering. Se [Lesson 16](../16-deploying-scalable-agents/README.md) for mønstre til produktionsimplementering.

### Grundbegreber

- **Agentversion**: modellen, instruktionerne og værktøjerne, der er gemt i Foundry. Når du refererer til agenten ved navn, kan tjenesten bruge denne definition ved hver tur.
- **Samtale**: historikken på tjenestesiden, som deles af begge kald. Hvis du genbruger dens ID, kan menuassistenten forstå, hvad »den« henviser til.
- **Svar**: resultatet af én tur, som kan indeholde tekst og værktøjskald. Læs `output_text` for at få et tekstsvar.

Se [hurtigstarten for Microsoft Foundry-promptagenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for at få oplysninger om tjenestens livscyklus og eksempler på andre sprog.

**Anvendelsestilfælde**: Microsoft Foundry Agent Service er udviklet til virksomhedsapplikationer, der kræver sikker, skalerbar og fleksibel implementering af AI-agenter.

## Hvad er forskellen på disse tilgange?
 
Det lyder ganske vist, som om der er overlap, men der er nogle vigtige forskelle med hensyn til design, funktioner og målrettede anvendelsestilfælde:
 
- **Microsoft Agent Framework (MAF)**: Er et produktionsklart SDK til at bygge AI-agenter. Det har et strømlinet API til oprettelse af agenter med værktøjskald, samtalestyring og Azure-identitetsintegration.
- **Microsoft Foundry Agent Service**: Er en platform og implementeringstjeneste i Microsoft Foundry til agenter. Den har indbygget forbindelse til tjenester som Azure OpenAI, Azure AI Search, Bing Search og kodekørsel.
 
Er du stadig usikker på, hvad du skal vælge?

### Anvendelsestilfælde
 
Lad os se, om vi kan hjælpe ved at gennemgå nogle almindelige anvendelsestilfælde:
 
> Spørgsmål: Jeg bygger AI-agentapplikationer til produktion og vil hurtigt i gang
>

>Svar: Microsoft Agent Framework er et godt valg. Det tilbyder et enkelt, Python-idiomatisk API via `FoundryChatClient` som lader dig definere agenter med værktøjer og instruktioner på blot nogle få kodelinjer.

>Spørgsmål: Jeg har brug for implementering på virksomhedsniveau med Azure-integrationer som Search og kodekørsel
>
> A: Microsoft Foundry Agent Service passer bedst. Det er en platformstjeneste med indbyggede funktioner til flere modeller, Azure AI Search, Bing Search og Azure Functions. Den gør det nemt at bygge dine agenter i Foundry Portal og udrulle dem i stor skala.
 
> Q: Jeg er stadig forvirret, giv mig bare én mulighed
>
> A: Start med Microsoft Agent Framework for at bygge dine agenter, og brug derefter Microsoft Foundry Agent Service, når du har brug for at udrulle og skalere dem i produktion. Denne tilgang lader dig hurtigt videreudvikle agentens logik, samtidig med at du har en tydelig vej til virksomhedsuDrulning.
 
Lad os opsummere de vigtigste forskelle i en tabel:

| Framework | Fokus | Centrale begreber | Anvendelsesområder |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Strømlinet agent-SDK med værktøjskald | Agenter, værktøjer, Azure Identity | Udvikling af AI-agenter, brug af værktøjer, arbejdsgange med flere trin |
| Microsoft Foundry Agent Service | Fleksible modeller, virksomhedssikkerhed, kodegenerering, værktøjskald | Modularitet, samarbejde, procesorkestrering | Sikker, skalerbar og fleksibel udrulning af AI-agenter |

## Et hurtigt overblik over Microsofts agenttyper

Microsoft klassificerer agenter efter platform, så det samme ord kan beskrive forskellige valg. Start med ét spørgsmål: **hvem styrer orkestreringen og runtime-miljøet — Microsoft eller dig?** Orkestrering betyder, at man beslutter, hvad der skal ske som det næste: kalde en model, bruge et værktøj eller uddelegere arbejde. Runtime-miljøet er det miljø, der udfører disse trin.

Hold dette spørgsmål adskilt fra de adfærdsbaserede agenttyper i lektion 01. En målbaseret rejseassistent kan bruge flere forskellige Microsoft-platforme. Her vælger du, hvordan du bygger og kører den, ikke hvordan dens mål ændres. Beslut først, hvor meget af agentens udførelse du selv skal stå for, og sammenlign derefter platformmulighederne.

### Microsoft 365 Copilot

Hvis dine brugere arbejder i Microsoft 365 Copilot, skal du vælge mellem at udvide Copilots egen motor og at forbinde en agent med sin egen motor. Begge tilgange kan placere en agent dér, hvor folk arbejder; den vigtige forskel er, hvem der styrer dens modeller og orkestrering.

| Type | Hvad det er | Hvem kører den | Byg med |
| --- | --- | --- | --- |
| Deklarativ agent | Føjer dine instruktioner, din viden og dine handlinger til Copilots orkestrator og modeller. Arver Microsoft 365-kravene til sikkerhed, overholdelse af regler og Responsible AI. | Microsoft kører motoren i Microsoft 365. Kræver ikke separat agenthosting. | Agent Builder eller Copilot Studio; Work IQ Dev Tools er den aktuelle anbefaling til understøttede pro-code-scenarier. |
| Agent med brugerdefineret motor | Lader dig vælge modeller, orkestrering, viden og færdigheder til komplekse, autonome scenarier eller scenarier mellem agenter. | Den valgte motor kører uden for Copilots indbyggede orkestrering. Brugerdefinerede løsninger skal hostes uden for Microsoft 365; Copilot Studio tilbyder en administreret mulighed. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Vælg ikke kun ud fra den app, hvor agenten vises. En Teams- eller Outlook-oplevelse betyder ikke automatisk, at der er tale om en deklarativ agent. Hvis du har brug for dine egne modeller og din egen orkestrering bag oplevelsen, bør du overveje en agent med brugerdefineret motor i stedet. Med en brugerdefineret motor er du også ansvarlig for at sikre, at løsningen opfylder kravene til sikkerhed, overholdelse af regler og Responsible AI.

### Microsoft Foundry Agent Service

I Azure tilbyder Foundry Agent Service et tilsvarende valg mellem konfiguration og kode. Vælg en promptagent, når instruktioner, en model og værktøjer dækker dine behov. Vælg en hostet agent, når din applikation skal levere frameworket og orkestreringen.

| Type | Hvad det er | Hvem kører den | Vælg den, når |
| --- | --- | --- | --- |
| Promptagent | En versionsstyret konfiguration af model, instruktioner og værktøjer, der kaldes via Responses API. | Foundry kører orkestreringen og runtime-miljøet. | Du ønsker den hurtigste vej uden at udrulle orkestreringskode. |
| Promptagent med Microsoft Copilot-harness (forhåndsvisning) | Samme promptagenttype med et valgfrit administreret harness-runtime-miljø. | Foundry kører harnesset og dets isolerede arbejdsområde. | Du har brug for understøttet arbejde i flere trin med filer, værktøjer eller færdigheder og accepterer begrænsningerne ved forhåndsvisningen. |
| Stemmebaseret promptagent | En stemmeagent i realtid, der er forbundet via Voice Live. | Foundry administrerer stemmeorkestreringen. | Du har brug for talebaserede interaktioner uden selv at hoste stemmeorkestreringen. |
| Hostet agent | Din kode og dit framework, f.eks. Microsoft Agent Framework eller LangGraph, der kører i en container. | Du ejer agentlogikken; Foundry leverer slutpunktet, identiteten, skaleringen og observerbarheden. | Du har brug for dit eget framework, din egen tilstand eller middleware eller orkestrering af flere agenter. Dette er udrulningsvejen for kursets Agent Framework-kode. |

Det er ikke nødvendigt at have en gemt agent for at kalde Foundry. Kald Responses API direkte, hvis din applikation leverer modellen, instruktionerne og værktøjerne ved hver anmodning. Skeln mellem denne mulighed og en gemt promptagent: Agentdefinitionen findes i din applikation i stedet for i en versionsstyret Foundry-agentressource.

> [!NOTE]
> Deklarative Foundry-arbejdsgange (forhåndsvisning) udgår den 1. december 2026. Brug i stedet kodebaseret orkestrering med Microsoft Agent Framework. Denne udfasning påvirker ikke kodebaseret orkestrering i hostede agenter. Se [vejledningen til migrering af arbejdsgange](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-harness — et runtime-miljø, ikke en ny agenttype

Et harness er motoren omkring modellen, der kører agentløkken. **Microsoft Copilot-harness (forhåndsvisning)** beslutter det næste trin ved kørsel, kalder værktøjer, anvender færdigheder, arbejder med filer i et sandkassemiljø og uddelegerer opgaver til underagenter. Microsoft kører løkken og sandkassemiljøet; du leverer viden, færdigheder og værktøjer.

**I Foundry (offentlig forhåndsvisning)**, blev harnesset annonceret den 28. oktober 2026 som et valgfrit runtime-miljø til promptagenter. Din ressource forbliver en promptagent, og du kalder den stadig via Responses API. Hvis du vælger dette runtime-miljø, bliver agenten ikke til en hostet agent.

Det tilføjer indbyggede værktøjer til filsystem, shell, webhentning og underagenter samt understøttede MCP-værktøjer og genanvendelige færdigheder, der er pakket som mapper med `SKILL.md`. Hver samtale får et separat arbejdsområde i et sandkassemiljø. Knyt denne idé til [kontekstudvikling i lektion 12](../12-context-engineering/README.md): færdigheder giver agenten genanvendelige procedurer og understøttende kontekst til arbejdet.

**I Copilot Studio (forhåndsvisning)**, er harnesset et alternativ til standardharnesset. Beskriv agenten på naturligt sprog i stedet for at oprette eksplicitte samtaleemner. Færdigheder erstatter promptværktøjer, hooks erstatter emner, og code interpreter er indbygget. Hukommelse (forhåndsvisning) tilføjer kontekst fra tidligere interaktioner; se [lektion 13](../13-agent-memory/README.md) for de underliggende hukommelsesbegreber. Udvikling, test, evaluering og brug af disse agenter kan forbruge Copilot Credits via forbrugsbaseret fakturering.

Undersøg begrænsningerne ved forhåndsvisningen, før du vælger den. I Foundry skal du vælge harnesset, når du opretter agenten; du kan ikke skifte en eksisterende agent, og brug af egen model understøttes ikke. I Copilot Studio vælger du det også ved oprettelsen, men den aktuelle dokumentation understøtter oprettelse af en harnessdrevet agent ud fra en agent med standardharness; overførsel tilbage understøttes ikke. Gå ikke ud fra, at de to platforme har identiske muligheder for migrering. Microsoft anbefaler ikke Foundry-harnessens forhåndsvisning til produktionsbelastninger.

### Hvilken skal jeg vælge?

> Q: Min agent findes i Teams eller Outlook, og jeg vil have, at Microsoft står for det hele.
>
> A: Vælg en deklarativ agent, der bruger Microsoft 365 Copilots motor.

> Q: Jeg vil have den hurtigste, styrede agent i Azure.
>
> A: Start med en Foundry-promptagent.

> Q: Min promptagent har brug for arbejde i flere trin med filer, værktøjer og færdigheder, og forhåndsvisning er acceptabelt.
>
> A: Overvej en promptagent med Microsoft Copilot-harness (forhåndsvisning).

> Q: Jeg har brug for mit eget framework, min egen tilstand eller middleware eller orkestrering af flere agenter.
>
> A: Vælg en hostet Foundry-agent.

> Q: Jeg har brug for mine egne modeller og min egen orkestrering, men brugerne møder agenten i Microsoft 365 Copilot.
>
> A: Vælg en agent med brugerdefineret motor.

Tommelfingerregel: **Vil du have, at Microsoft styrer hjernen? Vælg en deklarativ agent eller promptagent. Har du brug for selv at styre hjernen? Vælg en agent med brugerdefineret motor eller en hostet agent.** Her betyder »hjerne« orkestrering, ikke kun valg af model.

### Videnstjek

**1. Er Microsoft Copilot-harnesset en ny agenttype?**

<details>
<summary>Svar</summary>

Nej. Det er et valg af runtime-miljø; en Foundry-promptagent forbliver en promptagent.
</details>

**2. Hvilken Foundry-agenttype udruller Microsoft Agent Framework-kode?**

<details>
<summary>Svar</summary>

En hostet agent.
</details>

**3. Hvilken Microsoft 365-agenttype bruger Copilots egen orkestrator?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jeg integrere mine eksisterende værktøjer i Azure-økosystemet direkte, eller skal jeg bruge selvstændige løsninger?

Svaret er ja: Du kan integrere dine eksisterende værktøjer i Azure-økosystemet direkte, især med Microsoft Foundry Agent Service, da den er udviklet til at fungere problemfrit med andre Azure-tjenester. Du kan f.eks. integrere Bing, Azure AI Search og Azure Functions. Der er også en dyb integration med Microsoft Foundry.

Microsoft Agent Framework integrerer også med Azure-tjenester via `FoundryChatClient` og Azure Identity, så du kan kalde Azure-tjenester direkte fra dine agentværktøjer.

## Eksempelkode

For Foundry-notesbogen skal du gennemføre [kursets konfigurations- og logontjek](../00-course-setup/README.md#verify-your-setup). Den separate Azure OpenAI-notesbog kalder en model direkte; en vellykket kørsel dér kontrollerer ikke adgangen til dit Foundry-projekt.

- Øvelse i portalen: [Opret en agent i Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Opret og kald en Foundry-promptagent med Copilot-harnesset (forhåndsvisning)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Udrul en hostet Agent Framework-agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du flere spørgsmål om AI-agentframeworks?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Referencer

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversigt over Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Sammenlign deklarative agenter og agenter med brugerdefineret motor i Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Oversigt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptagenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Udrul en hostet agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Eksempel på en hostet agent med Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Brug Microsoft Copilot-harnesset med promptagenter (forhåndsvisning)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Meddelelse om Microsoft Copilot-harness i Foundry (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot-harness i Copilot Studio (forhåndsvisning)</a>

## Forrige lektion

[Introduktion til AI-agenter og anvendelsesområder for agenter](../01-intro-to-ai-agents/README.md)

## Næste lektion

[Forstå agentbaserede designmønstre](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->