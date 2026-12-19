[![Utforsk rammeverk for AI-agenter](../../../translated_images/no/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

# Utforsk rammeverk for AI-agenter

Rammeverk for AI-agenter er programvareplattformer som er utviklet for å gjøre det enklere å opprette, distribuere og administrere AI-agenter. Disse rammeverkene gir utviklere forhåndsbygde komponenter, abstraksjoner og verktøy som effektiviserer utviklingen av komplekse AI-systemer.

Disse rammeverkene hjelper utviklere med å fokusere på de unike aspektene ved applikasjonene sine ved å tilby standardiserte tilnærminger til vanlige utfordringer i utviklingen av AI-agenter. De forbedrer skalerbarheten, tilgjengeligheten og effektiviteten ved bygging av AI-systemer.

## Introduksjon 

Denne leksjonen tar for seg:

- Hva er rammeverk for AI-agenter, og hva gjør de det mulig for utviklere å oppnå?
- Hvordan kan team bruke disse til raskt å lage prototyper, videreutvikle og forbedre agentens funksjoner?
- Hva er forskjellene mellom rammeverkene og verktøyene som er laget av Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> og <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jeg integrere de eksisterende verktøyene i Azure-økosystemet direkte, eller trenger jeg frittstående løsninger?
- Hva er Microsoft Foundry Agent Service, og hvordan hjelper det meg?
- Hvilke typer Microsoft-agenter passer til behovene dine, og hvordan påvirker Microsoft Copilot-hylsteret (forhåndsversjonen) kjøretiden?

## Læringsmål

Målet med denne leksjonen er å hjelpe deg med å forstå:

- Rollen rammeverk for AI-agenter spiller i AI-utvikling.
- Hvordan du kan bruke rammeverk for AI-agenter til å bygge intelligente agenter.
- Viktige funksjoner som rammeverk for AI-agenter muliggjør.
- Forskjellene mellom Microsoft Agent Framework og Microsoft Foundry Agent Service.
- Hvordan du velger Microsoft-agenttyper ut fra hvem som eier orkestreringen og kjøretiden, og skiller en agenttype fra Microsoft Copilot-hylsteret (forhåndsversjonen).

## Hva er rammeverk for AI-agenter, og hva gjør de det mulig for utviklere å gjøre?

Tradisjonelle AI-rammeverk kan hjelpe deg med å integrere AI i appene dine og gjøre dem bedre på følgende måter:

- **Personalisering**: AI kan analysere brukeratferd og preferanser for å tilby personlige anbefalinger, innhold og opplevelser.
Eksempel: Strømmetjenester som Netflix bruker AI til å foreslå filmer og serier basert på seerhistorikken, noe som øker brukerengasjementet og tilfredsheten.
- **Automatisering og effektivitet**: AI kan automatisere repetitive oppgaver, effektivisere arbeidsflyter og forbedre driftseffektiviteten.
Eksempel: Kundeserviceapper bruker AI-drevne chatroboter til å håndtere vanlige henvendelser, noe som reduserer svartiden og frigjør menneskelige kundebehandlere til mer komplekse saker.
- **Forbedret brukeropplevelse**: AI kan forbedre den samlede brukeropplevelsen ved å tilby intelligente funksjoner som talegjenkjenning, naturlig språkbehandling og prediktiv tekst.
Eksempel: Virtuelle assistenter som Siri og Google Assistant bruker AI til å forstå og svare på talekommandoer, slik at brukerne enklere kan samhandle med enhetene sine.

### Alt dette høres jo flott ut, så hvorfor trenger vi rammeverk for AI-agenter?

Rammeverk for AI-agenter er mer enn bare AI-rammeverk. De er utviklet for å gjøre det mulig å opprette intelligente agenter som kan samhandle med brukere, andre agenter og omgivelsene for å oppnå bestemte mål. Disse agentene kan opptre selvstendig, ta avgjørelser og tilpasse seg endrede forhold. La oss se på noen viktige funksjoner som rammeverk for AI-agenter muliggjør:

- **Samarbeid og koordinering mellom agenter**: Gjør det mulig å opprette flere AI-agenter som kan samarbeide, kommunisere og koordinere for å løse komplekse oppgaver.
- **Automatisering og administrasjon av oppgaver**: Tilbyr mekanismer for automatisering av arbeidsflyter med flere trinn, delegering av oppgaver og dynamisk oppgaveadministrasjon mellom agenter.
- **Kontekstforståelse og tilpasning**: Gir agenter evnen til å forstå kontekst, tilpasse seg endrede omgivelser og ta avgjørelser basert på informasjon i sanntid.

Kort sagt gjør agenter det mulig å gjøre mer, ta automatisering til neste nivå og lage mer intelligente systemer som kan tilpasse seg og lære av omgivelsene.

## Hvordan raskt lage prototyper, videreutvikle og forbedre agentens funksjoner?

Dette er et felt i rask utvikling, men det er noen fellestrekk ved de fleste rammeverk for AI-agenter som kan hjelpe deg med å lage prototyper og videreutvikle raskt: modulære komponenter, samarbeidsverktøy og læring i sanntid. La oss se nærmere på disse:

- **Bruk modulære komponenter**: AI-SDK-er tilbyr forhåndsbygde komponenter, for eksempel AI- og minnetilkoblinger, funksjonskall via naturlig språk eller kodeutvidelser, ledetekstmaler og mer.
- **Bruk samarbeidsverktøy**: Utform agenter med bestemte roller og oppgaver, slik at de kan teste og forbedre samarbeidsbaserte arbeidsflyter.
- **Lær i sanntid**: Implementer tilbakemeldingssløyfer der agenter lærer av samhandling og justerer atferden sin dynamisk.

### Bruk modulære komponenter

SDK-er som Microsoft Agent Framework tilbyr forhåndsbygde komponenter, for eksempel AI-tilkoblinger, verktøydefinisjoner og agentadministrasjon.

**Slik kan team bruke disse**: Team kan raskt sette sammen disse komponentene for å lage en fungerende prototype uten å starte fra bunnen av, noe som legger til rette for rask eksperimentering og videreutvikling.

**Slik fungerer det i praksis**: Du kan bruke en forhåndsbygd parser til å hente ut informasjon fra brukerinndata, en minnemodul til å lagre og hente data og en ledetekstgenerator til å samhandle med brukere – uten å måtte bygge disse komponentene fra bunnen av.

**Eksempelkode**. La oss se på et eksempel på hvordan du kan bruke Microsoft Agent Framework sammen med `FoundryChatClient` for å få modellen til å svare på brukerinndata med verktøykall:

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

Dette eksemplet viser hvordan du kan bruke en forhåndsbygd parser til å hente ut viktig informasjon fra brukerinndata, for eksempel avreisested, reisemål og dato i en forespørsel om flybestilling. Denne modulære tilnærmingen gjør at du kan fokusere på logikken på overordnet nivå.

### Bruk samarbeidsverktøy

Rammeverk som Microsoft Agent Framework gjør det enklere å opprette flere agenter som kan samarbeide.

**Slik kan team bruke disse**: Team kan utforme agenter med bestemte roller og oppgaver, slik at de kan teste og forbedre samarbeidsbaserte arbeidsflyter og øke den samlede systemeffektiviteten.

**Slik fungerer det i praksis**: Du kan opprette et team av agenter der hver agent har en spesialisert funksjon, for eksempel datahenting, analyse eller beslutningstaking. Agentene kan kommunisere og dele informasjon for å nå et felles mål, for eksempel å svare på en brukerforespørsel eller fullføre en oppgave.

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

Koden ovenfor viser hvordan du kan opprette en oppgave der flere agenter samarbeider om å analysere data. Hver agent utfører en bestemt funksjon, og oppgaven gjennomføres ved å koordinere agentene for å oppnå ønsket resultat. Ved å opprette egne agenter med spesialiserte roller kan du forbedre oppgaveeffektiviteten og ytelsen.

### Lær i sanntid

Avanserte rammeverk har funksjoner for kontekstforståelse og tilpasning i sanntid.

**Slik kan team bruke disse**: Team kan implementere tilbakemeldingssløyfer der agenter lærer av samhandling og justerer atferden sin dynamisk, noe som fører til kontinuerlig forbedring og videreutvikling av funksjonene.

**Slik fungerer det i praksis**: Agenter kan analysere tilbakemeldinger fra brukere, miljødata og resultater av oppgaver for å oppdatere kunnskapsbasen, justere algoritmer for beslutningstaking og forbedre ytelsen over tid. Denne iterative læringsprosessen gjør at agentene kan tilpasse seg endrede forhold og brukerpreferanser og dermed forbedre systemets samlede effektivitet.

## Hva er forskjellene mellom Microsoft Agent Framework og Microsoft Foundry Agent Service?

Det finnes mange måter å sammenligne disse tilnærmingene på, men la oss se på noen viktige forskjeller når det gjelder utforming, funksjoner og tiltenkte bruksområder:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tilbyr SDK-er for å bygge agenter og arbeidsflyter med flere agenter. `FoundryChatClient` kobler applikasjonen din til en modelldistribusjon i et Foundry-prosjekt; det oppretter eller publiserer ikke en agent som administreres av Foundry. Koden og verktøyene kjøres i prosessen som foretar kallet, og Azure-identitet gir tilgang uten nøkler.

**Bruksområder**: Bygging av produksjonsklare AI-agenter med verktøybruk, arbeidsflyter med flere trinn og integrasjon med virksomhetssystemer.

Her er noen viktige grunnbegreper i Microsoft Agent Framework:

- **Agenter**. `FoundryChatClient` er modellklienten. Et kall til `provider.as_agent()` oppretter en Agent Framework-agent i applikasjonen din, konfigurert med et navn, instruksjoner og verktøy. Agenten kan:
  - **Behandle brukermeldinger** og generere svar ved hjelp av en modelldistribusjon i Foundry-prosjektet ditt.
  - **Kalle verktøy** automatisk basert på samtalekonteksten.
  - **Fortsette en samtale** når applikasjonen din bruker den samme tråden på nytt.

  Her er et kodeutdrag som viser hvordan du oppretter en agent:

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

- **Verktøy**. Rammeverket støtter definering av verktøy som Python-funksjoner agenten kan kalle automatisk. Verktøy registreres når agenten opprettes:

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

- **Koordinering av flere agenter**. Du kan opprette flere agenter med ulike spesialiseringer og koordinere arbeidet deres:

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

- **Integrasjon med Azure-identitet**. Rammeverket bruker `AzureCliCredential` (eller `DefaultAzureCredential`) for sikker autentisering uten nøkler, slik at du slipper å administrere API-nøkler direkte.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidligere Azure AI Agent Service) er en administrert plattform for å bygge, distribuere og skalere agenter. Den støtter ledetekstagenter, stemmebaserte ledetekstagenter og vertsbaserte agenter, med modeller og verktøy som støttes av Microsoft Foundry.

Foundry tilbyr identitet, skalering og observerbarhet. Agenttypen du velger, avgjør om Foundry administrerer orkestreringen eller kjører din egen agentkode.

Den viktigste Python-notatblokken kjører agenten i kjernen din og sender forespørsler til Responses API i prosjektet. Hvis du vil kjøre agenten i Foundry i stedet, oppretter du en administrert ledetekstagent eller distribuerer rammeverkskoden som en vertsbasert agent.

### Opprett en administrert ledetekstagent

I motsetning til `provider.as_agent()`, `project.agents.create_version()` lagrer [Kursoppsett](../00-course-setup/README.md)en versjonert definisjon i prosjektet. Dette eksemplet bruker konfigurasjonen fra . Det stiller en menyassistent to spørsmål i samme samtale, og fjerner deretter samtalen og versjonen det opprettet.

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

### Opprett en ledetekstagent med Microsoft Copilot-hylsteret (forhåndsversjon)

Hylsteret er en valgfri kjøretid for en **ny ledetekstagent**, og ikke en egen agenttype. Kjør [eksemplet for oppretting og bruk av hylsteret](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) fra rotmappen til repositoriet etter at du har fullført [Kursoppsett](../00-course-setup/README.md). Det bruker prosjektendepunktet og modelldistribusjonen i `.env`, oppretter en ledetekstagent med et unikt navn, kaller den via en Responses-klient som er knyttet til agenten og sletter deretter samtalen og agenten.

Eksemplet ber hylsteret opprette og lese en fiktiv reiserute i det isolerte arbeidsområdet sitt. De innebygde arbeidsområdeverktøyene er aktivert som standard, men tilgjengeligheten av modeller og verktøy avhenger av prosjektregionen og tjenestens retningslinjer. Prosjektet trenger rollen **Foundry User**, og modellen må støtte resonnering og verktøykall i en region som støtter hylsteret. Forhåndsversjonsfunksjoner kan endres, og Microsoft anbefaler ikke Foundry-hylsterets forhåndsversjon for produksjonsbruk. Hylsteret krever en eksplisitt samtale og endepunktet som er knyttet til agenten; ikke erstatt dette med Responses-endepunktet på prosjektnivå eller `previous_response_id`.

### Distribuer en vertsbasert agent

En vertsbasert agent kjører rammeverkskoden din i Foundry. I motsetning til eksemplet med ledetekstagenten ovenfor, pakker og distribuerer denne metoden applikasjonskode og krever rollen **Foundry Project Manager** et kompatibelt prosjekt/en modell og forutsetninger for vertsbaserte agenter, for eksempel Application Insights. Følg [hurtigstartveiledningen for vertsbaserte agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og [Responses-eksemplet for Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) for en oppdatert arbeidsflyt fra start til slutt for oppretting, distribusjon, bruk og opprydding.

Den eksisterende [Responses-verten LangGraph i leksjon 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) viser hvordan rammeverkskode kan betjene Responses-protokollen lokalt. Dette er ikke i seg selv en Foundry-distribusjon. Se [leksjon 16](../16-deploying-scalable-agents/README.md) for mønstre for produksjonsdistribusjon.

### Grunnbegreper

- **Agentversjon**: modellen, instruksjonene og verktøyene som er lagret i Foundry. Når du refererer til agenten ved navn, bruker tjenesten denne definisjonen for hver tur.
- **Samtale**: historikken på tjenestesiden som deles av begge kallene. Hvis du bruker ID-en på nytt, forstår menyassistenten hva «den» viser til.
- **Svar**: resultatet av én tur, som kan inneholde tekst og verktøykall. Les `output_text` for å få et tekstsvar.

Se [hurtigstartveiledningen for ledetekstagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for informasjon om tjenestens livssyklus og eksempler på andre språk.

**Bruksområder**: Microsoft Foundry Agent Service er utviklet for virksomhetsapplikasjoner som krever sikker, skalerbar og fleksibel distribusjon av AI-agenter.

## Hva er forskjellen mellom disse tilnærmingene?
 
Det kan virke som om det er en viss overlapping, men det finnes noen viktige forskjeller når det gjelder utforming, funksjoner og tiltenkte bruksområder:
 
- **Microsoft Agent Framework (MAF)**: er et produksjonsklart SDK for bygging av AI-agenter. Det tilbyr et strømlinjeformet API for å opprette agenter med verktøykall, samtaleadministrasjon og integrasjon med Azure-identitet.
- **Microsoft Foundry Agent Service**: er en plattform og distribusjonstjeneste for agenter i Microsoft Foundry. Den tilbyr innebygd tilkobling til tjenester som Azure OpenAI, Azure AI Search, Bing Search og kodekjøring.
 
Er du fortsatt usikker på hvilken du skal velge?

### Bruksområder
 
La oss se om vi kan hjelpe ved å gå gjennom noen vanlige bruksområder:
 
> Sp: Jeg bygger produksjonsklare AI-agentapplikasjoner og vil komme raskt i gang
>

>Sv: Microsoft Agent Framework er et godt valg. Det tilbyr et enkelt, Python-idiomatisk API via `FoundryChatClient` som lar deg definere agenter med verktøy og instruksjoner med bare noen få linjer kode.

>Sp: Jeg trenger distribusjon på virksomhetsnivå med Azure-integrasjoner som Search og kodekjøring
>
> A: Microsoft Foundry Agent Service passer best. Det er en plattformtjeneste som tilbyr innebygde funksjoner for flere modeller, Azure AI Search, Bing Search og Azure Functions. Den gjør det enkelt å bygge agenter i Foundry Portal og distribuere dem i stor skala.
 
> Q: Jeg er fortsatt forvirret, bare gi meg ett alternativ
>
> A: Begynn med Microsoft Agent Framework for å bygge agentene dine, og bruk deretter Microsoft Foundry Agent Service når du trenger å distribuere dem og skalere dem i produksjon. Med denne tilnærmingen kan du raskt forbedre agentlogikken samtidig som du har en tydelig vei til utrulling i en virksomhet.
 
La oss oppsummere de viktigste forskjellene i en tabell:

| Rammetverk | Fokus | Kjernebegreper | Bruksområder |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Strømlinjeformet SDK for agenter med verktøykall | Agenter, verktøy, Azure-identitet | Bygging av AI-agenter, bruk av verktøy, arbeidsflyter med flere trinn |
| Microsoft Foundry Agent Service | Fleksible modeller, sikkerhet for virksomheter, kodegenerering, verktøykall | Modularitet, samarbeid, prosessorkestrering | Sikker, skalerbar og fleksibel distribusjon av AI-agenter |

## Microsoft-agenttyper på et øyeblikk

Microsoft klassifiserer agenter etter plattform, så det samme ordet kan beskrive ulike valg. Begynn med ett spørsmål: **hvem har ansvaret for orkestreringen og kjøremiljøet – Microsoft eller du?** Orkestrering betyr å bestemme hva som skal skje videre: kalle en modell, bruke et verktøy eller delegere arbeid. Kjøremiljøet er miljøet som utfører disse trinnene.

Hold dette spørsmålet atskilt fra de atferdsbaserte agenttypene i leksjon 01. En målstyrt reiseassistent kan bruke flere ulike Microsoft-plattformer. Her velger du hvordan du skal bygge og kjøre den, ikke hvordan du endrer målet. Bestem først hvor mye av agentens kjøring du selv må ha ansvar for, og sammenlign deretter plattformalternativene.

### Microsoft 365 Copilot

Hvis brukerne dine arbeider i Microsoft 365 Copilot, kan du velge mellom å utvide Copilots egen motor og å koble til en agent med egen motor. Begge tilnærmingene kan gjøre en agent tilgjengelig der folk arbeider; den viktige forskjellen er hvem som styrer modellene og orkestreringen.

| Type | Hva det er | Hvem kjører den | Bygg med |
| --- | --- | --- | --- |
| Deklarativ agent | Legger instruksjonene, kunnskapen og handlingene dine til Copilots orkestrator og modeller. Følger kravene til sikkerhet, samsvar og ansvarlig AI i Microsoft 365. | Microsoft kjører motoren i Microsoft 365. Ingen ekstra agenthosting. | Agent Builder eller Copilot Studio; Work IQ Dev Tools er den gjeldende anbefalingen for støttede pro-code-scenarioer. |
| Agent med egendefinert motor | Lar deg velge modeller, orkestrering, kunnskap og ferdigheter for komplekse, autonome scenarioer eller scenarioer mellom agenter. | Den valgte motoren din kjører utenfor Copilots innebygde orkestrering. Egendefinerte løsninger må driftes utenfor Microsoft 365; Copilot Studio tilbyr et administrert alternativ. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ikke velg bare ut fra hvilken app agenten vises i. En opplevelse i Teams eller Outlook betyr ikke automatisk at det er en deklarativ agent. Hvis du trenger egne modeller og egen orkestrering bak denne opplevelsen, bør du vurdere en agent med egendefinert motor i stedet. Med en egendefinert motor har du også ansvar for å sikre at løsningen oppfyller kravene til sikkerhet, samsvar og ansvarlig AI.

### Microsoft Foundry Agent Service

I Azure tilbyr Foundry Agent Service et tilsvarende valg mellom konfigurasjon og kode. Velg en promptagent når instruksjoner, en modell og verktøy beskriver det du trenger. Velg en vertet agent når programmet ditt må levere rammeverket og orkestreringen.

| Type | Hva det er | Hvem kjører den | Velg den når |
| --- | --- | --- | --- |
| Promptagent | En versjonert konfigurasjon av modell, instruksjoner og verktøy, kalt via Responses API. | Foundry kjører orkestreringen og kjøremiljøet. | Du ønsker den raskeste veien uten å distribuere orkestreringskode. |
| Promptagent med Microsoft Copilot-harness (forhåndsversjon) | Samme type promptagent, med et valgfritt administrert harness-kjøremiljø. | Foundry kjører harnessen og det isolerte arbeidsområdet. | Du trenger støttet arbeid med filer, verktøy eller ferdigheter i flere trinn, og godtar begrensningene ved forhåndsversjonen. |
| Stemmebasert promptagent | En stemmeagent i sanntid som er koblet til via Voice Live. | Foundry administrerer stemmeorkestreringen. | Du trenger talebaserte interaksjoner uten å drifte stemmeorkestreringen. |
| Vertet agent | Koden og rammeverket ditt, for eksempel Microsoft Agent Framework eller LangGraph, som kjører i en container. | Du eier agentlogikken; Foundry tilbyr endepunktet, identiteten, skaleringen og observerbarheten. | Du trenger ditt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter. Dette er distribusjonsbanen for kursets Agent Framework-kode. |

Du trenger ikke en lagret agent for å kalle Foundry. Kall Responses API direkte hvis programmet ditt leverer modellen, instruksjonene og verktøyene for hver forespørsel. Skill dette alternativet fra en lagret promptagent: Agentdefinisjonen ligger i programmet ditt, ikke i en versjonert Foundry-agentressurs.

> [!NOTE]
> Foundry-deklarative arbeidsflyter (forhåndsversjon) ble avviklet 1. desember 2026. Bruk kodebasert orkestrering med Microsoft Agent Framework i stedet. Denne avviklingen påvirker ikke kodebasert orkestrering i vertede agenter. Se [veiledningen for migrering av arbeidsflyter](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot-harness – et kjøremiljø, ikke en ny agenttype

En harness er motoren rundt modellen som kjører agentløkken. « **Microsoft Copilot-harness (forhåndsversjon)** bestemmer neste trinn under kjøring, kaller verktøy, bruker ferdigheter, arbeider med filer i en sandkasse og delegerer oppgaver til underagenter. Microsoft kjører denne løkken og sandkassen; du leverer kunnskapen, ferdighetene og verktøyene.

**I Foundry (offentlig forhåndsversjon)**, ble kunngjort 28. oktober 2026. Harnessen er et valgfritt kjøremiljø for promptagenter. Ressursen din forblir en promptagent, og du kaller den fortsatt via Responses API. Hvis du velger dette kjøremiljøet, blir ikke agenten din en vertet agent.

Den legger til innebygde verktøy for filsystem, skall, netthenting og underagenter, sammen med støttede MCP-verktøy og gjenbrukbare ferdigheter pakket som mapper med `SKILL.md`. Hver samtale får et eget, sandkassebasert arbeidsområde. Knytt dette til [konteksteknikk i leksjon 12](../12-context-engineering/README.md): ferdigheter gir agenten gjenbrukbare prosedyrer og støttekontekst for arbeidet.

**I Copilot Studio (forhåndsversjon)**, er harnessen et alternativ til standardharnessen. Beskriv agenten på naturlig språk i stedet for å skrive eksplisitte samtaleemner. Ferdigheter erstatter promptverktøy, hooks erstatter emner, og kodefortolker er innebygd. Minne (forhåndsversjon) legger til kontekst fra tidligere interaksjoner; se gjennom [leksjon 13](../13-agent-memory/README.md) for de grunnleggende minnekonseptene. Bygging, testing, evaluering og bruk av disse agentene kan forbruke Copilot Credits via forbruksbasert fakturering.

Sjekk begrensningene for forhåndsversjoner før du velger dette. I Foundry velger du harnessen bare når du oppretter agenten; du kan ikke bytte for en eksisterende agent, og bruk av egen modell støttes ikke. I Copilot Studio velger du også dette ved opprettelsen, men gjeldende dokumentasjon støtter oppretting av en agent med harness basert på en agent med standardharness; overføring tilbake støttes ikke. Ikke gå ut fra at de to plattformene har identiske migreringsalternativer. Microsoft anbefaler ikke Foundry-harnessen i forhåndsversjon for produksjonsarbeidsbelastninger.

### Hvilken bør jeg velge?

> Q: Agenten min er i Teams eller Outlook, og jeg vil at Microsoft skal kjøre alt.
>
> A: Velg en deklarativ agent som bruker motoren til Microsoft 365 Copilot.

> Q: Jeg vil ha den raskeste styrte agenten i Azure.
>
> A: Begynn med en Foundry-promptagent.

> Q: Promptagenten min trenger arbeid med filer, verktøy og ferdigheter i flere trinn, og forhåndsversjon er greit.
>
> A: Vurder en promptagent med Microsoft Copilot-harness (forhåndsversjon).

> Q: Jeg trenger mitt eget rammeverk, tilstand, mellomvare eller orkestrering av flere agenter.
>
> A: Velg en vertet Foundry-agent.

> Q: Jeg trenger mine egne modeller og min egen orkestrering, men brukerne møter agenten i Microsoft 365 Copilot.
>
> A: Velg en agent med egendefinert motor.

Tommelfingerregel: **Vil du at Microsoft skal kjøre hjernen? Velg en deklarativ agent eller promptagent. Trenger du å eie hjernen? Velg en agent med egendefinert motor eller en vertet agent.** Her betyr «hjerne» orkestrering, ikke bare valg av modell.

### Kunnskapstest

**1. Er Microsoft Copilot-harnessen en ny agenttype?**

<details>
<summary>Svar</summary>

Nei. Dette er et valg av kjøremiljø; en Foundry-promptagent forblir en promptagent.
</details>

**2. Hvilken Foundry-agenttype distribuerer Microsoft Agent Framework-kode?**

<details>
<summary>Svar</summary>

En vertet agent.
</details>

**3. Hvilken Microsoft 365-agenttype bruker Copilots egen orkestrator?**

<details>
<summary>Svar</summary>

En deklarativ agent.
</details>

## Kan jeg integrere verktøyene i det eksisterende Azure-økosystemet direkte, eller trenger jeg frittstående løsninger?

Svaret er ja: Du kan integrere verktøyene i det eksisterende Azure-økosystemet direkte, særlig med Microsoft Foundry Agent Service, som er utviklet for å fungere sømløst med andre Azure-tjenester. Du kan for eksempel integrere Bing, Azure AI Search og Azure Functions. Det finnes også dyp integrasjon med Microsoft Foundry.

Microsoft Agent Framework integreres også med Azure-tjenester via `FoundryChatClient` og Azure-identitet, slik at du kan kalle Azure-tjenester direkte fra agentverktøyene dine.

## Eksempelkode

For Foundry-notatboken fullfører du [kursoppsettet og påloggingskontrollene](../00-course-setup/README.md#verify-your-setup). Den separate Azure OpenAI-notatboken kaller en modell direkte; en vellykket kjøring der kontrollerer ikke tilgangen til Foundry-prosjektet ditt.

- Portaløvelse: [Opprett en agent i Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Opprett og kall en Foundry-promptagent med Copilot-harnessen (forhåndsversjon)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Distribuer en vertet Agent Framework-agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du flere spørsmål om AI-agentrammeverk?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Referanser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversikt over Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Sammenligning av deklarative agenter og agenter med egendefinert motor i Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Promptagenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Distribuere en vertet agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Eksempel på en vertet agent med Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Bruk Microsoft Copilot-harnessen med promptagenter (forhåndsversjon)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Kunngjøring av Microsoft Copilot-harness i Foundry (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot-harness i Copilot Studio (forhåndsversjon)</a>

## Forrige leksjon

[Introduksjon til AI-agenter og bruksområder for agenter](../01-intro-to-ai-agents/README.md)

## Neste leksjon

[Forstå agentiske designmønstre](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->