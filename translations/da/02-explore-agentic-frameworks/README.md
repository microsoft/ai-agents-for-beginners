[![Udforskning af AI-agentframeworks](../../../translated_images/da/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik på billedet ovenfor for at se videoen af denne lektion)_

# Udforsk AI-agentframeworks

AI-agentframeworks er softwareplatforme, der er designet til at forenkle oprettelsen, implementeringen og administrationen af AI-agenter. Disse frameworks giver udviklere forudbyggede komponenter, abstraktioner og værktøjer, der effektiviserer udviklingen af komplekse AI-systemer.

Disse frameworks hjælper udviklere med at fokusere på de unikke aspekter af deres applikationer ved at tilbyde standardiserede tilgange til almindelige udfordringer inden for udvikling af AI-agenter. De forbedrer skalerbarheden, tilgængeligheden og effektiviteten ved opbygning af AI-systemer.

## Introduktion 

Denne lektion gennemgår:

- Hvad er AI-agentframeworks, og hvad gør de det muligt for udviklere at opnå?
- Hvordan kan teams bruge dem til hurtigt at udvikle prototyper, foretage gentagelser og forbedre agentens funktioner?
- Hvad er forskellene mellem de frameworks og værktøjer, der er udviklet af Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> og <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jeg integrere mine eksisterende værktøjer i Azure-økosystemet direkte, eller har jeg brug for selvstændige løsninger?
- Hvad er Microsoft Foundry Agent Service, og hvordan hjælper det mig?
- Hvilke Microsoft-agenttyper passer til dine behov, og hvordan ændrer Microsoft Copilot-harness (forhåndsvisning) kørselsmiljøet?

## Læringsmål

Målet med denne lektion er at hjælpe dig med at forstå:

- AI-agentframeworks' rolle i AI-udvikling.
- Hvordan du udnytter AI-agentframeworks til at bygge intelligente agenter.
- Vigtige funktioner, der understøttes af AI-agentframeworks.
- Forskellene mellem Microsoft Agent Framework og Microsoft Foundry Agent Service.
- Hvordan du vælger Microsoft-agenttyper ud fra, hvem der ejer orkestreringen og kørselsmiljøet, og skelner mellem en agenttype og Microsoft Copilot-harness (forhåndsvisning).

## Hvad er AI-agentframeworks, og hvad gør de det muligt for udviklere at gøre?

Traditionelle AI-frameworks kan hjælpe dig med at integrere AI i dine apps og gøre disse apps bedre på følgende måder:

- **Personalisering**: AI kan analysere brugeradfærd og præferencer for at give personlige anbefalinger, indhold og oplevelser.
Eksempel: Streamingplatforme som Netflix bruger AI til at foreslå film og serier baseret på visningshistorik, hvilket øger brugerengagementet og -tilfredsheden.
- **Automatisering og effektivitet**: AI kan automatisere gentagne opgaver, effektivisere arbejdsgange og forbedre den operationelle effektivitet.
Eksempel: Kundeserviceapps bruger AI-drevne chatbots til at håndtere almindelige forespørgsler, hvilket reducerer svartiderne og frigør menneskelige agenter til mere komplekse problemer.
- **Forbedret brugeroplevelse**: AI kan forbedre den samlede brugeroplevelse ved at tilbyde intelligente funktioner såsom stemmegenkendelse, naturlig sprogbehandling og forudsigende tekst.
Eksempel: Virtuelle assistenter som Siri og Google Assistant bruger AI til at forstå og reagere på stemmekommandoer, så det bliver nemmere for brugerne at interagere med deres enheder.

### Det lyder jo alt sammen fantastisk, så hvorfor har vi brug for AI-agentframeworket?

AI-agentframeworks er mere end blot AI-frameworks. De er designet til at gøre det muligt at oprette intelligente agenter, der kan interagere med brugere, andre agenter og omgivelserne for at nå bestemte mål. Disse agenter kan udvise autonom adfærd, træffe beslutninger og tilpasse sig skiftende forhold. Lad os se på nogle af de vigtigste funktioner, som AI-agentframeworks understøtter:

- **Agentsamarbejde og -koordinering**: Gør det muligt at oprette flere AI-agenter, der kan arbejde sammen, kommunikere og koordinere for at løse komplekse opgaver.
- **Opgaveautomatisering og -administration**: Tilbyder mekanismer til automatisering af arbejdsgange med flere trin, delegering af opgaver og dynamisk administration af opgaver mellem agenter.
- **Kontekstforståelse og tilpasning**: Udstyrer agenter med evnen til at forstå kontekst, tilpasse sig skiftende miljøer og træffe beslutninger baseret på oplysninger i realtid.

Kort sagt giver agenter dig mulighed for at gøre mere, løfte automatiseringen til næste niveau og skabe mere intelligente systemer, der kan tilpasse sig deres omgivelser og lære af dem.

## Hvordan udvikler man hurtigt prototyper, foretager gentagelser og forbedrer agentens funktioner?

Dette område udvikler sig hurtigt, men der er nogle ting, som går igen i de fleste AI-agentframeworks, og som kan hjælpe dig med hurtigt at udvikle prototyper og foretage gentagelser, nemlig modulære komponenter, samarbejdsværktøjer og læring i realtid. Lad os se nærmere på disse:

- **Brug modulære komponenter**: AI-SDK'er tilbyder forudbyggede komponenter såsom AI- og hukommelsesforbindelser, funktionskald ved hjælp af naturligt sprog eller kodeplugins, promptskabeloner og meget mere.
- **Udnyt samarbejdsværktøjer**: Design agenter med specifikke roller og opgaver, så de kan teste og forfine samarbejdsbaserede arbejdsgange.
- **Lær i realtid**: Implementer feedbacksløjfer, hvor agenter lærer af interaktioner og justerer deres adfærd dynamisk.

### Brug modulære komponenter

SDK'er som Microsoft Agent Framework tilbyder forudbyggede komponenter såsom AI-forbindelser, værktøjsdefinitioner og agentadministration.

**Sådan kan teams bruge dem**: Teams kan hurtigt sammensætte disse komponenter for at skabe en funktionel prototype uden at starte fra bunden, hvilket giver mulighed for hurtig eksperimentering og gentagelser.

**Sådan fungerer det i praksis**: Du kan bruge en forudbygget parser til at udtrække oplysninger fra brugerinput, et hukommelsesmodul til at gemme og hente data og en promptgenerator til at interagere med brugerne – uden at skulle bygge disse komponenter fra bunden.

**Eksempelkode**. Lad os se på et eksempel på, hvordan du kan bruge Microsoft Agent Framework med `FoundryChatClient` til at få modellen til at svare på brugerinput ved hjælp af værktøjskald:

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

Dette eksempel viser, hvordan du kan udnytte en forudbygget parser til at udtrække vigtige oplysninger fra brugerinput, f.eks. afrejsested, destination og dato for en flybestilling. Denne modulære tilgang giver dig mulighed for at fokusere på logikken på højt niveau.

### Udnyt samarbejdsværktøjer

Frameworks som Microsoft Agent Framework gør det nemmere at oprette flere agenter, der kan arbejde sammen.

**Sådan kan teams bruge dem**: Teams kan designe agenter med specifikke roller og opgaver, så de kan teste og forfine samarbejdsbaserede arbejdsgange og forbedre systemets samlede effektivitet.

**Sådan fungerer det i praksis**: Du kan oprette et team af agenter, hvor hver agent har en specialiseret funktion, f.eks. datahentning, analyse eller beslutningstagning. Disse agenter kan kommunikere og dele oplysninger for at nå et fælles mål, f.eks. at besvare en brugerforespørgsel eller udføre en opgave.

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

Den foregående kode viser, hvordan du kan oprette en opgave, hvor flere agenter arbejder sammen om at analysere data. Hver agent udfører en bestemt funktion, og opgaven udføres ved at koordinere agenterne for at opnå det ønskede resultat. Ved at oprette dedikerede agenter med specialiserede roller kan du forbedre opgavernes effektivitet og ydeevne.

### Lær i realtid

Avancerede frameworks tilbyder funktioner til forståelse af kontekst i realtid og tilpasning.

**Sådan kan teams bruge dem**: Teams kan implementere feedbacksløjfer, hvor agenter lærer af interaktioner og justerer deres adfærd dynamisk, hvilket fører til løbende forbedring og forfinelse af funktionerne.

**Sådan fungerer det i praksis**: Agenter kan analysere brugerfeedback, miljødata og opgaveresultater for at opdatere deres vidensbase, justere beslutningsalgoritmer og forbedre ydeevnen over tid. Denne iterative læringsproces gør det muligt for agenter at tilpasse sig skiftende forhold og brugerpræferencer, hvilket øger systemets samlede effektivitet.

## Hvad er forskellene mellem Microsoft Agent Framework og Microsoft Foundry Agent Service?

Der er mange måder at sammenligne disse tilgange på, men lad os se på nogle af de vigtigste forskelle med hensyn til design, funktioner og målrettede anvendelsesområder:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework leverer SDK'er til opbygning af agenter og arbejdsgange med flere agenter. `FoundryChatClient` forbinder din applikation med en modelimplementering i et Foundry-projekt; den opretter eller publicerer ikke en Foundry-administreret agent. Koden og værktøjerne kører i den proces, der foretager kaldet, og Azure-identitet giver adgang uden nøgler.

**Anvendelsesområder**: Opbygning af produktionsklare AI-agenter med værktøjsbrug, arbejdsgange med flere trin og scenarier med virksomhedsintegration.

Her er nogle vigtige kernebegreber i Microsoft Agent Framework:

- **Agenter**. `FoundryChatClient` er modelklienten. Når du kalder `provider.as_agent()`, oprettes der en Agent Framework-agent i din applikation, som konfigureres med et navn, instruktioner og værktøjer. Agenten kan:
  - **Behandle brugermeddelelser** og generere svar ved hjælp af en modelimplementering i dit Foundry-projekt.
  - **Kalder værktøjer** automatisk baseret på samtalens kontekst.
  - **Fortsætte en samtale**, når din applikation genbruger den samme tråd.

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

- **Koordinering af flere agenter**. Du kan oprette flere agenter med forskellige specialiseringer og koordinere deres arbejde:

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

- **Azure-identitetsintegration**. Frameworket bruger `AzureCliCredential` (eller `DefaultAzureCredential`) til sikker godkendelse uden nøgler, så det ikke er nødvendigt at administrere API-nøgler direkte.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidligere Azure AI Agent Service) er en administreret platform til opbygning, implementering og skalering af agenter. Den understøtter promptagenter, stemmebaserede promptagenter og hostede agenter med understøttede modeller og værktøjer fra Microsoft Foundry.

Foundry leverer identitet, skalering og observerbarhed. Dit valg af agenttype afgør, om Foundry administrerer orkestreringen eller kører din egen agentkode.

Den primære Python-notesbog kører agenten i din kerne og sender anmodninger til projektets Responses API. Hvis du vil køre agenten i Foundry i stedet, skal du oprette en administreret promptagent eller implementere din frameworkkode som en hostet agent.

### Opret en administreret promptagent

I modsætning til `provider.as_agent()` gemmer `project.agents.create_version()` en versionsstyret definition i dit projekt. Dette eksempel bruger konfigurationen fra [Kursusopsætning](../00-course-setup/README.md). Det stiller en menuassistent to spørgsmål i den samme samtale og fjerner derefter samtalen og den version, det oprettede.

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

### Opret en promptagent med Microsoft Copilot-harness (forhåndsvisning)

Harnessen er et valgfrit kørselsmiljø til en **ny promptagent**, ikke en anden agenttype. Kør [eksemplet på oprettelse og aktivering af harnessen](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) fra rodmappen i lageret, når du har fuldført [Kursusopsætning](../00-course-setup/README.md). Det bruger projektets slutpunkt og modelimplementeringen i `.env`, opretter en promptagent med et unikt navn, aktiverer den via en agentafgrænset Responses-klient og sletter derefter samtalen og agenten.

Eksemplet beder harnessen om at oprette og læse en fiktiv rejseplan i sit isolerede arbejdsområde. De indbyggede arbejdsområdeværktøjer er som standard aktiveret, men tilgængeligheden af modeller og værktøjer afhænger af projektets område og tjenestepolitik. Projektet kræver rollen **Foundry User**, og modellen skal understøtte ræsonnering og værktøjskald i et område, der understøtter harnessen. Funktioner i forhåndsvisning kan ændres, og Microsoft anbefaler ikke Foundry-harnessen i forhåndsvisning til produktion. Harnessen kræver en eksplicit samtale og det agentafgrænsede slutpunkt; erstat den ikke med Responses-slutpunktet på projektniveau eller `previous_response_id`.

### Implementer en hostet agent

En hostet agent kører din frameworkkode i Foundry. I modsætning til promptagenteksemplet ovenfor pakker og implementerer denne løsning applikationskode og kræver rollen **Foundry Project Manager**, et kompatibelt projekt/en kompatibel model og forudsætninger for hostede agenter, såsom Application Insights. Følg [hurtigstarten for hostede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og dens [Microsoft Agent Framework Responses-eksempel](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) for at få en aktuel arbejdsgang fra start til slut til oprettelse, implementering, aktivering og oprydning.

Den eksisterende [Lesson 14 LangGraph Responses-vært](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) demonstrerer, hvordan frameworkkode kan betjene Responses-protokollen lokalt; i sig selv er den ikke en Foundry-implementering. Se [Lesson 16](../16-deploying-scalable-agents/README.md) for mønstre til produktionsimplementering.

### Kernebegreber

- **Agentversion**: Modellen, instruktionerne og værktøjerne, der er gemt i Foundry. Når agenten refereres til ved navn, kan tjenesten bruge denne definition ved hver tur.
- **Samtale**: Historikken på tjenestesiden, der deles af begge kald. Hvis du genbruger dens ID, kan menuassistenten forstå, hvad “det” henviser til.
- **Svar**: Resultatet af én tur, som kan omfatte tekst og værktøjskald. Læs `output_text` for at få et tekstsvar.

Se [hurtigstarten til promptagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for at få oplysninger om tjenestens livscyklus og eksempler på andre sprog.

**Anvendelsesområder**: Microsoft Foundry Agent Service er designet til virksomhedsapplikationer, der kræver sikker, skalerbar og fleksibel implementering af AI-agenter.

## Hvad er forskellen på disse tilgange?
 
Det lyder, som om der er overlap, men der er nogle vigtige forskelle med hensyn til design, funktioner og målrettede anvendelsesområder:
 
- **Microsoft Agent Framework (MAF)**: Er et produktionsklart SDK til opbygning af AI-agenter. Det tilbyder et strømlinet API til oprettelse af agenter med værktøjskald, samtaleadministration og Azure-identitetsintegration.
- **Microsoft Foundry Agent Service**: Er en platform og implementeringstjeneste i Microsoft Foundry til agenter. Den tilbyder indbygget forbindelse til tjenester som Azure OpenAI, Azure AI Search, Bing Search og kodekørsel.
 
Er du stadig i tvivl om, hvilken du skal vælge?

### Anvendelsesområder
 
Lad os se, om vi kan hjælpe dig ved at gennemgå nogle almindelige anvendelsesområder:
 
> Q: Jeg bygger produktionsklare AI-agentapplikationer og vil hurtigt i gang
>

>A: Microsoft Agent Framework er et godt valg. Det tilbyder et enkelt, Python-idiomatisk API via `FoundryChatClient`, der gør det muligt at definere agenter med værktøjer og instruktioner på blot nogle få linjer kode.

>Q: Jeg har brug for implementering på virksomhedsniveau med Azure-integrationer som Search og kodekørsel
>
> A: Microsoft Foundry Agent Service passer bedst. Det er en platformtjeneste, der indeholder indbyggede funktioner til flere modeller, Azure AI Search, Bing Search og Azure Functions. Den gør det nemt at bygge dine agenter i Foundry-portalen og implementere dem i stor skala.
 
> Q: Jeg er stadig forvirret, giv mig bare én mulighed
>
> A: Start med Microsoft Agent Framework for at bygge dine agenter, og brug derefter Microsoft Foundry Agent Service, når du skal implementere dem og skalere dem i produktion. Med denne tilgang kan du hurtigt gentage din agentlogik, samtidig med at du har en tydelig vej til implementering i virksomheder.
 
Lad os opsummere de vigtigste forskelle i en tabel:

| Framework | Fokus | Centrale begreber | Anvendelsestilfælde |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Strømlinet agent-SDK med værktøjskald | Agenter, værktøjer, Azure Identity | Bygning af AI-agenter, brug af værktøjer, arbejdsforløb med flere trin |
| Microsoft Foundry Agent Service | Fleksible modeller, virksomhedssikkerhed, kodegenerering, værktøjskald | Modularitet, samarbejde, procesorkestrering | Sikker, skalerbar og fleksibel implementering af AI-agenter |

## Microsofts agenttyper på et øjeblik

Microsoft klassificerer agenter efter platform, så det samme ord kan beskrive forskellige valgmuligheder. Start med ét spørgsmål: **Hvem ejer orkestreringen og kørselsmiljøet — Microsoft eller dig?** Orkestrering betyder at beslutte, hvad der skal ske som det næste: kalde en model, bruge et værktøj eller uddelegere arbejde. Kørselsmiljøet er det miljø, der udfører disse trin.

Hold dette spørgsmål adskilt fra de adfærdsbaserede agenttyper i lektion 01. En målbaseret rejseassistent kan bruge flere forskellige Microsoft-platforme. Her vælger du, hvordan du bygger og kører den, ikke hvordan du ændrer dens mål. Beslut først, hvor meget af agentens udførelse du selv skal stå for, og sammenlign derefter platformmulighederne.

### Microsoft 365 Copilot

Hvis dine brugere arbejder i Microsoft 365 Copilot, skal du vælge mellem at udvide Copilots egen motor og at forbinde en agent med sin egen motor. Begge tilgange kan placere en agent dér, hvor folk arbejder; den vigtige forskel er, hvem der styrer dens modeller og orkestrering.

| Type | Hvad det er | Hvem kører den | Byg med |
| --- | --- | --- | --- |
| Deklarativ agent | Føjer dine instruktioner, din viden og dine handlinger til Copilots orkestrator og modeller. Arver Microsoft 365's krav til sikkerhed, overholdelse af regler og ansvarlig AI. | Microsoft kører motoren i Microsoft 365. Ingen ekstra hosting af agenter. | Agent Builder eller Copilot Studio; Work IQ Dev Tools er den aktuelle anbefaling til understøttede pro-code-scenarier. |
| Agent med brugerdefineret motor | Giver dig mulighed for at vælge modeller, orkestrering, viden og færdigheder til komplekse, autonome scenarier eller scenarier med agenter, der samarbejder. | Din valgte motor kører uden for Copilots indbyggede orkestrering. Brugerdefinerede løsninger kræver hosting uden for Microsoft 365; Copilot Studio tilbyder en administreret mulighed. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Vælg ikke kun ud fra den app, hvor agenten vises. En oplevelse i Teams eller Outlook betyder ikke automatisk, at der er tale om en deklarativ agent. Hvis du har brug for dine egne modeller og din egen orkestrering bag denne oplevelse, bør du i stedet overveje en agent med brugerdefineret motor. Med en brugerdefineret motor er du også ansvarlig for at sikre, at din løsning opfylder kravene til sikkerhed, overholdelse af regler og ansvarlig AI.

### Microsoft Foundry Agent Service

I Azure tilbyder Foundry Agent Service et lignende valg mellem konfiguration og kode. Vælg en promptagent, når instruktioner, en model og værktøjer beskriver det, du har brug for. Vælg en hostet agent, når din applikation skal levere frameworket og orkestreringen.

| Type | Hvad det er | Hvem kører den | Vælg den, når |
| --- | --- | --- | --- |
| Promptagent | En versionsstyret konfiguration af model, instruktioner og værktøjer, der kaldes via Responses API. | Foundry kører orkestreringen og kørselsmiljøet. | Du vil have den hurtigste vej uden at implementere orkestreringskode. |
| Promptagent med Microsoft Copilot-harness (forhåndsversion) | Samme type promptagent med et valgfrit administreret harness-kørselsmiljø. | Foundry kører harness-miljøet og dets isolerede arbejdsområde. | Du har brug for understøttet arbejde i flere trin med filer, værktøjer eller færdigheder og accepterer begrænsningerne ved forhåndsversionen. |
| Stemmebaseret promptagent | En stemmeagent i realtid, der er forbundet via Voice Live. | Foundry administrerer stemmeorkestreringen. | Du har brug for talebaserede interaktioner uden at hoste stemmeorkestreringen. |
| Hostet agent | Din kode og dit framework, f.eks. Microsoft Agent Framework eller LangGraph, der kører i en container. | Du ejer agentlogikken; Foundry leverer slutpunktet, identiteten, skaleringen og observerbarheden. | Du har brug for dit eget framework, din egen tilstand, middleware eller orkestrering af flere agenter. Dette er implementeringsvejen for kursets Agent Framework-kode. |

Det er ikke nødvendigt at gemme en agent for at kalde Foundry. Kald Responses API direkte, hvis din applikation leverer modellen, instruktionerne og værktøjerne ved hver anmodning. Skeln mellem denne mulighed og en gemt promptagent: Agentdefinitionen ligger i din applikation i stedet for i en versionsstyret Foundry-agentressource.

> [!NOTE]
> Foundrys deklarative arbejdsforløb (forhåndsversion) blev udfaset den 1. december 2026. Brug kodebaseret orkestrering med Microsoft Agent Framework i stedet. Denne udfasning påvirker ikke kodebaseret orkestrering i hostede agenter. Se [vejledningen til migrering af arbejdsforløb](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-harness — et kørselsmiljø, ikke en ny agenttype

Et harness er motoren omkring modellen, der kører agentens løkke. **Microsoft Copilot-harness (forhåndsversion)** bestemmer det næste trin under kørslen, kalder værktøjer, anvender færdigheder, arbejder med filer i en sandkasse og uddelegerer opgaver til underagenter. Microsoft kører denne løkke og sandkasse; du leverer viden, færdigheder og værktøjer.

**I Foundry (offentlig forhåndsversion)**, der blev annonceret den 28. oktober 2026, er harness-miljøet et valgfrit kørselsmiljø for promptagenter. Din ressource forbliver en promptagent, og du kalder den stadig via Responses API. Valget af dette kørselsmiljø gør ikke din agent til en hostet agent.

Det tilføjer indbyggede værktøjer til filsystem, shell, webhentning og underagenter samt understøttede MCP-værktøjer og genanvendelige færdigheder, der er pakket som mapper med `SKILL.md`. Hver samtale får sit eget sandkassebaserede arbejdsområde. Knyt dette til [kontekstteknik i lektion 12](../12-context-engineering/README.md): Færdigheder giver agenten genanvendelige procedurer og understøttende kontekst til arbejdet.

**I Copilot Studio (forhåndsversion)** er harness-miljøet et alternativ til standard-harness-miljøet. Beskriv agenten på naturligt sprog i stedet for at skrive eksplicitte samtaleemner. Færdigheder erstatter promptværktøjer, hooks erstatter emner, og code interpreter er indbygget. Hukommelse (forhåndsversion) tilføjer kontekst fra tidligere interaktioner; se [lektion 13](../13-agent-memory/README.md) for de underliggende hukommelseskoncepter. Bygning, test, evaluering og brug af disse agenter kan medføre forbrug af Copilot Credits via forbrugsbaseret fakturering.

Undersøg begrænsningerne ved forhåndsversionen, før du vælger den. I Foundry skal du vælge harness-miljøet, når du opretter agenten; du kan ikke skifte en eksisterende agent, og brug af egen model understøttes ikke. I Copilot Studio vælger du det også ved oprettelsen, men den aktuelle dokumentation understøtter oprettelse af en agent med harness fra en agent med standard-harness; overførsel tilbage understøttes ikke. Gå ikke ud fra, at de to platforme har identiske muligheder for migrering. Microsoft anbefaler ikke Foundry-harnessens forhåndsversion til produktionsbelastninger.

### Hvilken skal jeg vælge?

> Q: Min agent findes i Teams eller Outlook, og jeg vil have, at Microsoft kører alt.
>
> A: Vælg en deklarativ agent, der bruger Microsoft 365 Copilots motor.

> Q: Jeg vil have den hurtigste, styringsmæssigt godkendte agent i Azure.
>
> A: Start med en Foundry-promptagent.

> Q: Min promptagent har brug for arbejde i flere trin med filer, værktøjer og færdigheder, og en forhåndsversion er acceptabel.
>
> A: Overvej en promptagent med Microsoft Copilot-harness (forhåndsversion).

> Q: Jeg har brug for mit eget framework, min egen tilstand, middleware eller orkestrering af flere agenter.
>
> A: Vælg en hostet Foundry-agent.

> Q: Jeg har brug for mine egne modeller og min egen orkestrering, men brugerne møder agenten i Microsoft 365 Copilot.
>
> A: Vælg en agent med brugerdefineret motor.

Tommelfingerregel: **Vil du have, at Microsoft kører hjernen? Vælg en deklarativ agent eller promptagent. Har du brug for selv at eje hjernen? Vælg en agent med brugerdefineret motor eller en hostet agent.** Her betyder "hjernen" orkestreringen, ikke kun valget af model.

### Test din viden

**1. Er Microsoft Copilot-harness en ny agenttype?**

<details>
<summary>Svar</summary>

Nej. Det er et valg af kørselsmiljø; en Foundry-promptagent forbliver en promptagent.
</details>

**2. Hvilken Foundry-agenttype implementerer Microsoft Agent Framework-kode?**

<details>
<summary>Svar</summary>

En hostet agent.
</details>

**3. Hvilken Microsoft 365-agenttype bruger Copilots egen orkestrator?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jeg integrere mine eksisterende værktøjer i Azure-økosystemet direkte, eller har jeg brug for selvstændige løsninger?

Svaret er ja, du kan integrere dine eksisterende værktøjer i Azure-økosystemet direkte, især med Microsoft Foundry Agent Service, da den er udviklet til at fungere problemfrit sammen med andre Azure-tjenester. Du kan f.eks. integrere Bing, Azure AI Search og Azure Functions. Der er også en dyb integration med Microsoft Foundry.

Microsoft Agent Framework integreres også med Azure-tjenester via `FoundryChatClient` og Azure-identitet, så du kan kalde Azure-tjenester direkte fra dine agentværktøjer.

## Eksempelkode

Fuldfør [kursusopsætningen og logonkontrollerne](../00-course-setup/README.md#verify-your-setup) for Foundry-notesbogen. Den separate Azure OpenAI-notesbog kalder en model direkte; en vellykket kørsel dér kontrollerer ikke adgangen til dit Foundry-projekt.

- Portaløvelse: [Opret en agent i Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Opret og kald en Foundry-promptagent med Copilot-harness (forhåndsversion)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementer en hostet Agent Framework-agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du flere spørgsmål om AI-agentframeworks?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Referencer

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversigt over Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Sammenlign deklarative agenter og agenter med brugerdefineret motor i Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Oversigt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptagenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementer en hostet agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Eksempel på en hostet agent med Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Brug Microsoft Copilot-harness med promptagenter (forhåndsversion)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Meddelelse om Microsoft Copilot-harness i Foundry (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot-harness i Copilot Studio (forhåndsversion)</a>

## Forrige lektion

[Introduktion til AI-agenter og anvendelsestilfælde for agenter](../01-intro-to-ai-agents/README.md)

## Næste lektion

[Forstå agentiske designmønstre](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->