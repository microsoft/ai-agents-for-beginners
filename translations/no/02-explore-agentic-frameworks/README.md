[![Utforske AI-agentrammeverk](../../../translated_images/no/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klikk på bildet over for å se videoen til denne leksjonen)_

# Utforsk AI-agentrammeverk

AI-agentrammeverk er programvareplattformer designet for å forenkle opprettelse, utrulling og administrasjon av AI-agenter. Disse rammeverkene gir utviklere forhåndsbygde komponenter, abstraksjoner og verktøy som effektiviserer utviklingen av komplekse AI-systemer.

Disse rammeverkene hjelper utviklere med å fokusere på de unike aspektene ved applikasjonene sine ved å tilby standardiserte tilnærminger til vanlige utfordringer i utviklingen av AI-agenter. De forbedrer skalerbarhet, tilgjengelighet og effektivitet i bygging av AI-systemer.

## Introduksjon

Denne leksjonen vil dekke:

- Hva er AI-agentrammeverk og hva gjør de det mulig for utviklere å oppnå?
- Hvordan kan team bruke disse til å raskt prototype, iterere og forbedre agentens funksjonalitet?
- Hva er forskjellene mellom rammeverkene og verktøyene utviklet av Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> og <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jeg integrere mine eksisterende Azure-økosystemverktøy direkte, eller trenger jeg frittstående løsninger?
- Hva er Microsoft Foundry Agent Service og hvordan hjelper det meg?
- Hvilke Microsoft-agenttyper passer dine behov, og hvordan endrer Microsoft Copilot-harness (preview) kjøretiden?

## Læringsmål

Målene med denne leksjonen er å hjelpe deg å forstå:

- Rollen til AI-agentrammeverk i AI-utvikling.
- Hvordan utnytte AI-agentrammeverk for å bygge intelligente agenter.
- Nøkkelfunksjoner som AI-agentrammeverk muliggjør.
- Forskjellene mellom Microsoft Agent Framework og Microsoft Foundry Agent Service.
- Hvordan velge Microsoft-agenttyper basert på hvem som eier orkestrering og kjøretid, og skille en agenttype fra Microsoft Copilot-harness (preview).

## Hva er AI-agentrammeverk og hva gjør de det mulig for utviklere å gjøre?

Tradisjonelle AI-rammeverk kan hjelpe deg med å integrere AI i apper og gjøre disse appene bedre på følgende måter:

- **Personalisering**: AI kan analysere brukeradferd og preferanser for å tilby personlige anbefalinger, innhold og opplevelser.
Eksempel: Strømmetjenester som Netflix bruker AI for å foreslå filmer og serier basert på seerhistorikk, noe som øker brukerengasjement og tilfredshet.
- **Automatisering og effektivitet**: AI kan automatisere repetitive oppgaver, strømlinjeforme arbeidsflyter og forbedre driftseffektiviteten.
Eksempel: Kundeserviceapper bruker AI-drevne chatboter for å håndtere vanlige henvendelser, redusere svartider og frigjøre menneskelige agenter til mer komplekse problemer.
- **Forbedret brukeropplevelse**: AI kan forbedre den generelle brukeropplevelsen ved å tilby intelligente funksjoner som talegjenkjenning, naturlig språkbehandling og prediktiv tekst.
Eksempel: Virtuelle assistenter som Siri og Google Assistant bruker AI for å forstå og svare på talekommandoer, noe som gjør det enklere for brukere å samhandle med enhetene sine.

### Det høres jo flott ut, men hvorfor trenger vi AI-agentrammeverket?

AI-agentrammeverk representerer noe mer enn bare AI-rammeverk. De er designet for å muliggjøre skapelsen av intelligente agenter som kan samhandle med brukere, andre agenter og miljøet for å oppnå spesifikke mål. Disse agentene kan vise autonom oppførsel, ta beslutninger og tilpasse seg endrede forhold. La oss se på noen nøkkelfunksjoner som AI-agentrammeverk muliggjør:

- **Agent-samarbeid og koordinering**: Muliggjør opprettelse av flere AI-agenter som kan samarbeide, kommunisere og koordinere for å løse komplekse oppgaver.
- **Oppgaveautomatisering og administrasjon**: Tilbyr mekanismer for å automatisere flertrinns arbeidsflyter, oppgavetildeling og dynamisk oppgaveadministrasjon mellom agenter.
- **Kontekstuell forståelse og tilpasning**: Utrust agentene med evne til å forstå kontekst, tilpasse seg endrende miljøer og ta beslutninger basert på sanntidsinformasjon.

Oppsummert tillater agenter deg å gjøre mer, å ta automatisering til neste nivå, å skape mer intelligente systemer som kan tilpasse seg og lære fra miljøet sitt.

## Hvordan raskt prototype, iterere og forbedre agentens funksjonalitet?

Dette er et raskt bevegelig landskap, men det finnes noen felles elementer i de fleste AI-agentrammeverk som kan hjelpe deg å raskt prototype og iterere, nemlig modulære komponenter, samarbeidsverktøy og sanntidslæring. La oss dykke ned i disse:

- **Bruk modulære komponenter**: AI SDK-er tilbyr forhåndsbygde komponenter som AI- og minne-tilkoblinger, funksjonskall via naturlig språk eller kode-plugins, prompt-maler og mer.
- **Utnytt samarbeidsverktøy**: Design agenter med spesifikke roller og oppgaver, slik at de kan teste og forbedre samarbeidende arbeidsflyter.
- **Lær i sanntid**: Implementer tilbakemeldingssløyfer der agenter lærer av interaksjoner og justerer atferden dynamisk.

### Bruk modulære komponenter

SDK-er som Microsoft Agent Framework tilbyr forhåndsbygde komponenter som AI-tilkoblinger, verktøydefinisjoner og agentadministrasjon.

**Hvordan team kan bruke disse**: Team kan raskt samle disse komponentene for å lage en funksjonell prototype uten å starte fra bunnen, noe som muliggjør rask eksperimentering og iterasjon.

**Slik fungerer det i praksis**: Du kan bruke en forhåndsbygget parser for å trekke ut informasjon fra brukerinput, en minnemodul for å lagre og hente data, og en promptgenerator for å samhandle med brukere, alt uten å måtte bygge disse komponentene fra bunnen.

**Eksempelkode**. La oss se på et eksempel på hvordan du kan bruke Microsoft Agent Framework med `FoundryChatClient` for å la modellen svare på brukerinput med verktøykall:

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

Det du kan se fra dette eksempelet er hvordan du kan utnytte en forhåndsbygget parser for å trekke ut nøkkelinformasjon fra brukerinput, som avgangssted, destinasjon og dato for en flybestillingsforespørsel. Denne modulære tilnærmingen lar deg fokusere på den overordnede logikken.

### Utnytt samarbeidsverktøy

Rammeverk som Microsoft Agent Framework legger til rette for opprettelsen av flere agenter som kan jobbe sammen.

**Hvordan team kan bruke disse**: Team kan designe agenter med spesifikke roller og oppgaver, slik at de kan teste og forbedre samarbeidsflyter og øke systemets samlede effektivitet.

**Slik fungerer det i praksis**: Du kan lage et team av agenter der hver agent har en spesialisert funksjon, som datainnhenting, analyse eller beslutningstaking. Disse agentene kan kommunisere og dele informasjon for å oppnå et felles mål, som å besvare en brukerhenvendelse eller fullføre en oppgave.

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

Det du ser i den forrige koden er hvordan du kan lage en oppgave som involverer flere agenter som samarbeider om å analysere data. Hver agent utfører en bestemt funksjon, og oppgaven gjennomføres ved å koordinere agentene for å oppnå ønsket resultat. Ved å opprette dedikerte agenter med spesialiserte roller kan du forbedre effektivitet og ytelse på oppgavene.

### Lær i sanntid

Avanserte rammeverk gir funksjoner for sanntidskontekstforståelse og tilpasning.

**Hvordan team kan bruke disse**: Team kan implementere tilbakemeldingssløyfer hvor agenter lærer fra interaksjoner og justerer atferden dynamisk, noe som fører til kontinuerlig forbedring og finjustering av funksjonalitet.

**Slik fungerer det i praksis**: Agentene kan analysere brukerfeedback, miljødata og oppgaveutfall for å oppdatere sin kunnskapsbase, justere beslutningsalgoritmer og forbedre ytelsen over tid. Denne iterative læringsprosessen gjør at agentene kan tilpasse seg endrede forhold og brukerpreferanser, og øke systemets totale effektivitet.

## Hva er forskjellene mellom Microsoft Agent Framework og Microsoft Foundry Agent Service?

Det finnes mange måter å sammenligne disse tilnærmingene på, men la oss se på noen nøkkelforskjeller når det gjelder design, funksjonalitet og målrettede bruksområder:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tilbyr en strømlinjeformet SDK for å bygge AI-agenter ved bruk av `FoundryChatClient`. Det gjør utviklere i stand til å lage agenter som bruker Azure OpenAI-modeller med innebygd verktøykalling, konversasjonsadministrasjon og sikkerhet på bedriftsnivå gjennom Azure-identitet.

**Bruksområder**: Bygge produksjonsklare AI-agenter med verktøybruk, flertrinns arbeidsflyter og bedriftsintegrasjonsscenarier.

Her er noen viktige kjernebegreper i Microsoft Agent Framework:

- **Agenter**. En agent opprettes via `FoundryChatClient` og konfigureres med navn, instruksjoner og verktøy. Agenten kan:
  - **Behandle brukerbeskjeder** og generere svar ved bruk av Azure OpenAI-modeller.
  - **Kalle verktøy** automatisk basert på samtalekontekst.
  - **Opprettholde samtalestatus** over flere interaksjoner.

  Her er et kodeeksempel som viser hvordan man oppretter en agent:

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

- **Verktøy**. Rammeverket støtter definisjon av verktøy som Python-funksjoner som agenten kan kalle automatisk. Verktøy registreres når agenten opprettes:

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

- **Samarbeid mellom flere agenter**. Du kan opprette flere agenter med ulike spesialiseringer og koordinere deres arbeid:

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

- **Azure-identitetsintegrasjon**. Rammeverket bruker `AzureCliCredential` (eller `DefaultAzureCredential`) for sikker, nøkkelfri autentisering, og eliminerer behovet for å håndtere API-nøkler direkte.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidligere Azure AI Agent Service) er en administrert plattform for å bygge, distribuere og skalere agenter. Den støtter prompt-agenter, stemmebaserte prompt-agenter og hostede agenter, med modeller og verktøy støttet av Microsoft Foundry.

Foundry tilbyr identitet, skalering og observasjon. Valget ditt av agenttype avgjør om Foundry håndterer orkestreringen eller om du kjører egen agentkode.

Dette kurset bruker Microsoft Agent Framework med Foundry Agent Service V2. Distribuer rammeverkets kode som en hostet agent når du ønsker hosting administrert av Foundry.

Forhåndsvisningsstatus avhenger av funksjonaliteten. Microsoft Copilot-harness (preview) er en valgfri kjøretid, ikke statusen til hele tjenesten.

SDK-kodesnuttene og tråd-/kjørekonseptene nedenfor illustrerer den eldre Agent Service API-en, ikke kursens V2 Responses API-stack. Bruk den lenkede [gjeldende prompt-agent-dokumentasjonen](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) for den modellen. Det eldre eksempelet oppretter en agent med et brukerdefinert verktøy:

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

### Kjernebegreper

Microsoft Foundry Agent Service har følgende kjernebegreper:

- **Agent**. Microsoft Foundry Agent Service integreres med Microsoft Foundry. Innen Microsoft Foundry fungerer en AI-agent som en "smart" mikrotjeneste som kan brukes til å besvare spørsmål (RAG), utføre handlinger eller fullstendig automatisere arbeidsflyter. Dette oppnås ved å kombinere kraften i generative AI-modeller med verktøy som gir tilgang til og interaksjon med datakilder i den virkelige verden. Her er et eksempel på en agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    I dette eksempelet opprettes en agent med modellen `gpt-5-mini`, et navn `my-agent`, og instruksjoner `You are helpful agent`. Agenten er utstyrt med verktøy og ressurser for å utføre kodefortolkingsoppgaver.

- **Tråd og meldinger**. Tråden er et annet viktig begrep. Den representerer en samtale eller interaksjon mellom en agent og en bruker. Tråder kan brukes til å spore samtalens fremdrift, lagre kontekstinformasjon og administrere statusen til interaksjonen. Her er et eksempel på en tråd:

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

    I den foregående koden opprettes en tråd. Deretter sendes en melding til tråden. Ved å kalle `create_and_process_run` blir agenten bedt om å utføre arbeid i tråden. Til slutt hentes og logges meldingene for å se agentens svar. Meldingene viser fremdriften i samtalen mellom bruker og agent. Det er også viktig å forstå at meldingene kan være av ulike typer som tekst, bilde eller fil, som agentens arbeid har resultert i, for eksempel et bilde eller en tekstrespons. Som utvikler kan du da bruke denne informasjonen til videre behandling eller presentasjon for brukeren.

- **Integrerer med Microsoft Agent Framework**. Microsoft Foundry Agent Service fungerer sømløst sammen med Microsoft Agent Framework, noe som betyr at du kan bygge agenter ved hjelp av `FoundryChatClient` og distribuere dem gjennom Agent Service for produksjonsscenarioer.

**Bruksområder**: Microsoft Foundry Agent Service er designet for bedriftsapplikasjoner som krever sikker, skalerbar og fleksibel AI-agentdistribusjon.

## Hva er forskjellen mellom disse tilnærmingene?
 
Det kan høres ut som det er overlapp, men det er noen nøkkelforskjeller når det gjelder design, funksjonalitet og målrettede bruksområder:
 
- **Microsoft Agent Framework (MAF)**: Er en produksjonsklar SDK for å bygge AI-agenter. Den gir en strømlinjeformet API for å opprette agenter med verktøykalling, samtaleadministrasjon og Azure-identitetsintegrasjon.
- **Microsoft Foundry Agent Service**: Er en plattform og distribusjonstjeneste i Microsoft Foundry for agenter. Den tilbyr innebygd tilkobling til tjenester som Azure OpenAI, Azure AI Search, Bing Search og kodeutførelse.
 
Er du fortsatt usikker på hvilken du skal velge?

### Bruksområder
 
La oss se om vi kan hjelpe deg ved å gå gjennom noen vanlige bruksområder:
 
> Spørsmål: Jeg bygger produksjonsapplikasjoner med AI-agenter og ønsker å komme raskt i gang
>

>Svar: Microsoft Agent Framework er et godt valg. Det tilbyr en enkel, Python-aktig API via `FoundryChatClient` som lar deg definere agenter med verktøy og instruksjoner i bare noen få kodelinjer.

>Spørsmål: Jeg trenger distribusjon med bedriftsnivå integrasjoner som Search og kodeutførelse i Azure
>
> Svar: Microsoft Foundry Agent Service er det beste valget. Det er en plattformtjeneste som tilbyr innebygde funksjoner for flere modeller, Azure AI Search, Bing Search og Azure Functions. Det gjør det enkelt å bygge agentene dine i Foundry-portalen og distribuere dem i stor skala.
 
> Spørsmål: Jeg er fortsatt forvirret, gi meg bare ett alternativ
>
> Svar: Start med Microsoft Agent Framework for å bygge agentene dine, og bruk deretter Microsoft Foundry Agent Service når du trenger å distribuere og skalere dem i produksjon. Denne tilnærmingen lar deg iterere raskt på agentlogikken samtidig som du har en klar vei til bedriftsdistribusjon.
 
La oss oppsummere de viktigste forskjellene i en tabell:

| Rammeverk | Fokus | Kjernebegreper | Bruksområder |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Strømlinjeformet agent-SDK med verktøykalling | Agenter, Verktøy, Azure Identity | Bygging av AI-agenter, bruk av verktøy, flertrinns arbeidsflyter |
| Microsoft Foundry Agent Service | Fleksible modeller, bedriftsikkerhet, kodegenerering, verktøykalling | Modularitet, Samarbeid, Prosessorkestrering | Sikker, skalerbar og fleksibel distribusjon av AI-agenter |

## Oversikt over Microsoft-agenttyper

Microsoft klassifiserer agenter etter plattform, så samme ord kan beskrive ulike valg. Start med ett spørsmål: **hvem eier orkestreringen og kjøretiden — Microsoft eller du?** Orkestrering betyr å bestemme hva som skjer videre: kalle en modell, bruke et verktøy eller delegere arbeid. Kjøretiden er miljøet som utfører disse trinnene.

Hold det spørsmålet adskilt fra de atferdsbaserte agenttypene i Lekse 01. En målbasert reiseassistent kan bruke flere forskjellige Microsoft-plattformer. Her velger du hvordan du bygger og kjører den, ikke endrer målet. Bestem først hvor mye av agentens utførelse du trenger å eie, og sammenlign deretter plattformalternativene.

### Microsoft 365 Copilot

Hvis brukerne dine jobber i Microsoft 365 Copilot, velger du mellom å utvide Copilots egen motor og å koble til en agent med sin egen motor. Begge tilnærmingene kan plassere en agent der folk jobber; den viktige forskjellen er hvem som kontrollerer modellene og orkestreringen.

| Type | Hva det er | Hvem kjører det | Bygg med |
| --- | --- | --- | --- |
| Deklarativ agent | Legger til dine instruksjoner, kunnskap og handlinger til Copilots orkestrator og modeller. Arver Microsoft 365s sikkerhet, samsvar og ansvarlige AI-krav. | Microsoft kjører motoren i Microsoft 365. Ingen ekstra agenthosting. | Agent Builder eller Copilot Studio; Work IQ Dev Tools er den nåværende anbefalingen for støttede pro-kode scenarier. |
| Egendefinert motoragent | Lar deg velge modeller, orkestrering, kunnskap og ferdigheter for komplekse, autonome eller agent-til-agent scenarier. | Din valgte motor kjører utenfor Copilots innebygde orkestrering. Egendefinerte løsninger krever hosting utenfor Microsoft 365; Copilot Studio tilbyr et administrert alternativ. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Velg ikke bare etter appen der agenten vises. En Teams- eller Outlook-opplevelse betyr ikke automatisk en deklarativ agent. Hvis du trenger egne modeller og orkestrering bak den opplevelsen, bør du vurdere en egendefinert motoragent i stedet. Med en egendefinert motor er du også ansvarlig for å sikre at løsningen din møter krav til sikkerhet, samsvar og ansvarlig AI.

### Microsoft Foundry Agent Service

I Azure tilbyr Foundry Agent Service et lignende valg mellom konfigurasjon og kode. Velg en prompt-agent når instruksjoner, en modell og verktøy beskriver hva du trenger. Velg en hosted agent når applikasjonen din må levere rammeverket og orkestreringen.

| Type | Hva det er | Hvem kjører det | Velg den når |
| --- | --- | --- | --- |
| Prompt-agent | En versjonert konfigurasjon av modell, instruksjoner og verktøy, kalt via Responses API. | Foundry kjører orkestrering og kjøretid. | Du vil ha den raskeste veien uten å distribuere orkestreringskode. |
| Tale-basert prompt-agent | En sanntids talebasert agent koblet via Voice Live. | Foundry håndterer taleorkestrering. | Du trenger munnlige interaksjoner uten hosting av taleorkestrering. |
| Hosted agent | Din kode og rammeverk, som Microsoft Agent Framework eller LangGraph, kjørende i en container. | Du eier agentlogikken; Foundry leverer endepunkt, identitet, skalering og observabilitet. | Du trenger eget rammeverk, tilstand, mellomvare eller fleragent-orkestrering. Dette er distribusjonsveien for kursets Agent Framework-kode. |

Å kalle Foundry krever ikke en lagret agent. Kall Responses API direkte hvis applikasjonen din leverer modellen, instruksjonene og verktøyene for hver forespørsel. Hold dette alternativet adskilt fra en lagret prompt-agent: agentdefinisjonen lever i applikasjonen din fremfor i en versjonert Foundry-agentressurs.

> [!NOTE]
> Foundry deklarative arbeidsflyter (forhåndsvisning) ble avviklet 1. desember 2026. Bruk kodebasert orkestrering med Microsoft Agent Framework i stedet. Denne avviklingen påvirker ikke kodebasert orkestrering i hosted agents. Se [veiledning for arbeidsflytmigrering](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — en kjøretid, ikke en ny agenttype

En harness er motoren rundt modellen som kjører agentløkken. **Microsoft Copilot harness (forhåndsvisning)** bestemmer neste steg ved kjøretid, kaller verktøy, anvender ferdigheter, jobber med filer i en sandkasse og delegerer oppgaver til subagenter. Microsoft kjører den løkken og sandkassen; du leverer kunnskap, ferdigheter og verktøy.

**I Foundry (offentlig forhåndsvisning)**, annonsert 28. oktober 2026, er harness et valgfrie kjøretid for prompt-agenter. Ressursen din forblir en prompt-agent, og du kaller fortsatt via Responses API. Å velge denne kjøretiden gjør ikke om agenten din til en hosted agent.

Den legger til innebygde filsystem-, shell-, web-henting- og subagent-verktøy, sammen med støttede MCP-verktøy og gjenbrukbare ferdigheter pakket som mapper med `SKILL.md`. Hver samtale får et eget sandkassearbeidsområde. Knytt denne ideen til [kontekst-engineering i Lekse 12](../12-context-engineering/README.md): ferdigheter gir agenten gjenbrukbare prosedyrer og støtte for dens arbeid.

**I Copilot Studio (forhåndsvisning)** er harness et alternativ til standard harness. Beskriv agenten i naturlig språk fremfor å skrive eksplisitte samtaletemaer. Ferdigheter erstatter prompt-verktøy, kroker erstatter temaer, og kodeinterpreter er innebygget. Minne (forhåndsvisning) tilfører kontekst fra tidligere interaksjoner; se [Lekse 13](../13-agent-memory/README.md) for underliggende minnekonsepter. Bygging, testing, evaluering og bruk av disse agentene kan konsumere Copilot Credits via bruksbasert fakturering.

Sjekk forhåndsvisningsgrenser før du velger det. I Foundry velger du harness bare ved opprettelse; du kan ikke bytte en eksisterende agent, og bring-your-own-model støttes ikke. I Copilot Studio velger du også ved opprettelse, men gjeldende dokumentasjon støtter opprettelse av en harness-drevet agent fra en standard-harness agent; tilbakeoverføring støttes ikke. Ikke anta at de to plattformene har identiske migrasjonsmuligheter. Microsoft anbefaler ikke Foundry harness forhåndsvisning for produksjonsarbeidsmengder.

### Hva bør jeg velge?

> Q: Min agent lever i Teams eller Outlook, og jeg vil at Microsoft skal kjøre alt.
>
> A: Velg en deklarativ agent som bruker Microsoft 365 Copilots motor.

> Q: Jeg ønsker den raskeste styrte agenten i Azure.
>
> A: Start med en Foundry prompt-agent.

> Q: Min prompt-agent trenger flertrinns arbeid med filer, verktøy og ferdigheter, og forhåndsvisning er ok.
>
> A: Vurder en prompt-agent med Microsoft Copilot harness (forhåndsvisning).

> Q: Jeg trenger eget rammeverk, tilstand, mellomvare eller fleragent-orkestrering.
>
> A: Velg en Foundry hosted agent.

> Q: Jeg trenger egne modeller og orkestrering, men brukerne møter agenten i Microsoft 365 Copilot.
>
> A: Velg en egendefinert motoragent.

Regel: **Vil du at Microsoft skal kjøre hjernen? Deklarativ eller prompt-agent. Må du eie hjernen? Egendefinert motor eller hosted agent.** Her betyr "hjerne" orkestrering, ikke bare modellvalg.

### Kunnskapssjekk

**1. Er Microsoft Copilot harness en ny agenttype?**

<details>
<summary>Svar</summary>

Nei. Det er et valg av kjøretid; en Foundry prompt-agent forblir en prompt-agent.
</details>

**2. Hvilken Foundry-agenttype distribuerer Microsoft Agent Framework-kode?**

<details>
<summary>Svar</summary>

En hosted agent.
</details>

**3. Hvilken Microsoft 365-agenttype bruker Copilots egen orkestrator?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jeg integrere mine eksisterende Azure-økosystemverktøy direkte, eller trenger jeg selvstendige løsninger?

Svaret er ja, du kan integrere dine eksisterende Azure-økosystemverktøy direkte, spesielt med Microsoft Foundry Agent Service, ettersom det er bygd for å fungere sømløst med andre Azure-tjenester. Du kan for eksempel integrere Bing, Azure AI Search og Azure Functions. Det finnes også dyp integrasjon med Microsoft Foundry.

Microsoft Agent Framework integrerer også med Azure-tjenester gjennom `FoundryChatClient` og Azure identity, noe som lar deg kalle Azure-tjenester direkte fra agentverktøyene dine.

## Eksempelkoder

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du flere spørsmål om AI Agent Frameworks?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre elever, delta på kontortid og få spørsmål om AI-agenter besvart.

## Referanser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversikt over Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Sammenligning av Microsoft 365 Copilot deklarative og egendefinerte motoragenter</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Bruk Microsoft Copilot harness med prompt-agenter (forhåndsvisning)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annonsering av Microsoft Copilot harness i Foundry (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness i Copilot Studio (forhåndsvisning)</a>

## Forrige lekse

[Introduksjon til AI-agenter og agentbrukstilfeller](../01-intro-to-ai-agents/README.md)

## Neste lekse

[Forstå agentiske designmønstre](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->