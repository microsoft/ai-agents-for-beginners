[![Utforsk rammeverk for AI-agenter](../../../translated_images/no/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

# Utforsk rammeverk for AI-agenter

Rammeverk for AI-agenter er programvareplattformer som er utviklet for å forenkle oppretting, distribusjon og administrering av AI-agenter. Disse rammeverkene gir utviklere forhåndsbygde komponenter, abstraksjoner og verktøy som effektiviserer utviklingen av komplekse AI-systemer.

Disse rammeverkene hjelper utviklere med å fokusere på de unike aspektene ved applikasjonene sine ved å tilby standardiserte tilnærminger til vanlige utfordringer i utviklingen av AI-agenter. De forbedrer skalerbarheten, tilgjengeligheten og effektiviteten ved bygging av AI-systemer.

## Introduksjon 

Denne leksjonen tar for seg:

- Hva er rammeverk for AI-agenter, og hva gjør de det mulig for utviklere å oppnå?
- Hvordan kan team bruke disse til raskt å lage prototyper, iterere og forbedre funksjonene til agentene sine?
- Hva er forskjellene mellom rammeverkene og verktøyene som er laget av Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> og <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kan jeg integrere eksisterende verktøy i Azure-økosystemet direkte, eller trenger jeg frittstående løsninger?
- Hva er Microsoft Foundry Agent Service, og hvordan hjelper dette meg?
- Hvilke typer Microsoft-agenter passer til behovene dine, og hvordan endrer Microsoft Copilot-harnessen (forhåndsversjon) kjøretiden?

## Læringsmål

Målet med denne leksjonen er å hjelpe deg med å forstå:

- Rollen rammeverk for AI-agenter spiller i AI-utvikling.
- Hvordan du kan utnytte rammeverk for AI-agenter til å bygge intelligente agenter.
- Viktige funksjoner som muliggjøres av rammeverk for AI-agenter.
- Forskjellene mellom Microsoft Agent Framework og Microsoft Foundry Agent Service.
- Hvordan du velger typer Microsoft-agenter ut fra hvem som eier orkestreringen og kjøretiden, og hvordan du skiller en agenttype fra Microsoft Copilot-harnessen (forhåndsversjon).

## Hva er rammeverk for AI-agenter, og hva gjør de det mulig for utviklere å gjøre?

Tradisjonelle AI-rammeverk kan hjelpe deg med å integrere AI i appene dine og gjøre dem bedre på følgende måter:

- **Personalisering**: AI kan analysere brukeratferd og preferanser for å gi personlige anbefalinger, innhold og opplevelser.
Eksempel: Strømmetjenester som Netflix bruker AI til å foreslå filmer og serier basert på seerhistorikken, noe som øker brukerengasjementet og -tilfredsheten.
- **Automatisering og effektivitet**: AI kan automatisere repetitive oppgaver, effektivisere arbeidsflyter og forbedre driftseffektiviteten.
Eksempel: Kundeserviceapper bruker AI-drevne chatboter til å håndtere vanlige henvendelser, noe som reduserer svartiden og frigjør menneskelige agenter til å håndtere mer komplekse saker.
- **Forbedret brukeropplevelse**: AI kan forbedre den generelle brukeropplevelsen ved å tilby intelligente funksjoner som talegjenkjenning, naturlig språkbehandling og prediktiv tekst.
Eksempel: Virtuelle assistenter som Siri og Google Assistant bruker AI til å forstå og svare på talekommandoer, slik at det blir enklere for brukerne å samhandle med enhetene sine.

### Det høres jo flott ut, så hvorfor trenger vi rammeverk for AI-agenter?

Rammeverk for AI-agenter er mer enn bare AI-rammeverk. De er utviklet for å muliggjøre oppretting av intelligente agenter som kan samhandle med brukere, andre agenter og omgivelsene for å oppnå bestemte mål. Disse agentene kan opptre autonomt, ta beslutninger og tilpasse seg endrede forhold. La oss se på noen viktige funksjoner som muliggjøres av rammeverk for AI-agenter:

- **Agentsamarbeid og koordinering**: Gjør det mulig å opprette flere AI-agenter som kan samarbeide, kommunisere og koordinere for å løse komplekse oppgaver.
- **Automatisering og administrering av oppgaver**: Tilbyr mekanismer for automatisering av arbeidsflyter med flere trinn, delegering av oppgaver og dynamisk oppgaveadministrering mellom agenter.
- **Kontekstforståelse og tilpasning**: Gir agenter muligheten til å forstå kontekst, tilpasse seg endrede omgivelser og ta beslutninger basert på sanntidsinformasjon.

Kort oppsummert lar agenter deg gjøre mer, løfte automatiseringen til neste nivå og skape mer intelligente systemer som kan tilpasse seg og lære av omgivelsene sine.

## Hvordan raskt lage prototyper, iterere og forbedre funksjonene til agentene?

Dette landskapet utvikler seg raskt, men det er noen ting som går igjen i de fleste rammeverk for AI-agenter, og som kan hjelpe deg med raskt å lage prototyper og iterere, nemlig modulære komponenter, samarbeidsverktøy og læring i sanntid. La oss se nærmere på disse:

- **Bruk modulære komponenter**: AI-SDK-er tilbyr forhåndsbygde komponenter som AI- og minnekoblinger, funksjonskall med naturlig språk eller kodeprogramtillegg, ledetekstmaler med mer.
- **Utnytt samarbeidsverktøy**: Utform agenter med spesifikke roller og oppgaver, slik at de kan teste og forbedre samarbeidsbaserte arbeidsflyter.
- **Lær i sanntid**: Implementer tilbakemeldingssløyfer der agenter lærer av samhandlinger og justerer atferden sin dynamisk.

### Bruk modulære komponenter

SDK-er som Microsoft Agent Framework tilbyr forhåndsbygde komponenter som AI-koblinger, verktøydefinisjoner og agentadministrering.

**Slik kan team bruke disse**: Team kan raskt sette sammen disse komponentene for å lage en fungerende prototype uten å begynne fra bunnen av, noe som muliggjør rask eksperimentering og iterering.

**Slik fungerer det i praksis**: Du kan bruke en forhåndsbygd parser til å hente ut informasjon fra brukerinndata, en minnemodul til å lagre og hente data og en ledetekstgenerator til å samhandle med brukere – uten å måtte bygge disse komponentene fra bunnen av.

**Eksempelkode**. La oss se på et eksempel på hvordan du kan bruke Microsoft Agent Framework med `FoundryChatClient` for å få modellen til å svare på brukerinndata ved hjelp av verktøykall:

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

Dette eksemplet viser hvordan du kan utnytte en forhåndsbygd parser til å hente ut viktig informasjon fra brukerinndata, for eksempel avreisested, reisemål og dato fra en flybestilling. Denne modulære tilnærmingen lar deg fokusere på logikken på høyt nivå.

### Utnytt samarbeidsverktøy

Rammeverk som Microsoft Agent Framework legger til rette for å opprette flere agenter som kan samarbeide.

**Slik kan team bruke disse**: Team kan utforme agenter med spesifikke roller og oppgaver, slik at de kan teste og forbedre samarbeidsbaserte arbeidsflyter og øke den samlede effektiviteten i systemet.

**Slik fungerer det i praksis**: Du kan opprette et team av agenter der hver agent har en spesialisert funksjon, for eksempel datainnhenting, analyse eller beslutningstaking. Agentene kan kommunisere og dele informasjon for å oppnå et felles mål, for eksempel å svare på et brukerspørsmål eller fullføre en oppgave.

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

Koden ovenfor viser hvordan du kan opprette en oppgave der flere agenter samarbeider om å analysere data. Hver agent utfører en bestemt funksjon, og oppgaven utføres ved å koordinere agentene for å oppnå ønsket resultat. Ved å opprette egne agenter med spesialiserte roller kan du forbedre oppgaveeffektiviteten og ytelsen.

### Lær i sanntid

Avanserte rammeverk tilbyr funksjoner for sanntidsforståelse av kontekst og tilpasning.

**Slik kan team bruke disse**: Team kan implementere tilbakemeldingssløyfer der agenter lærer av samhandlinger og justerer atferden sin dynamisk, noe som fører til kontinuerlig forbedring og videreutvikling av funksjonene.

**Slik fungerer det i praksis**: Agenter kan analysere tilbakemeldinger fra brukere, miljødata og oppgaveresultater for å oppdatere kunnskapsbasen sin, justere algoritmer for beslutningstaking og forbedre ytelsen over tid. Denne iterative læringsprosessen gjør det mulig for agenter å tilpasse seg endrede forhold og brukerpreferanser, og forbedrer dermed systemets samlede effektivitet.

## Hva er forskjellene mellom Microsoft Agent Framework og Microsoft Foundry Agent Service?

Det finnes mange måter å sammenligne disse tilnærmingene på, men la oss se på noen viktige forskjeller når det gjelder utforming, funksjoner og tiltenkte bruksområder:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tilbyr SDK-er for å bygge agenter og arbeidsflyter med flere agenter. `FoundryChatClient` kobler applikasjonen din til en modelldistribusjon i et Foundry-prosjekt; den oppretter eller publiserer ikke en agent som administreres av Foundry. Koden og verktøyene kjører i prosessen som kaller dem, og Azure-identitet gir nøkkelfri tilgang.

**Bruksområder**: Bygging av produksjonsklare AI-agenter med verktøybruk, arbeidsflyter med flere trinn og integrasjonsscenarioer for bedrifter.

Her er noen viktige grunnleggende konsepter i Microsoft Agent Framework:

- **Agenter**. `FoundryChatClient` er modellklienten. Ved å kalle `provider.as_agent()` oppretter du en Agent Framework-agent i applikasjonen din, konfigurert med et navn, instruksjoner og verktøy. Agenten kan:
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

- **Integrasjon med Azure-identitet**. Rammeverket bruker `AzureCliCredential` (eller `DefaultAzureCredential`) for sikker, nøkkelfri autentisering, slik at du slipper å administrere API-nøkler direkte.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (tidligere Azure AI Agent Service) er en administrert plattform for å bygge, distribuere og skalere agenter. Den støtter ledetekstagenter, talebaserte ledetekstagenter og vertsbaserte agenter, med modeller og verktøy som støttes av Microsoft Foundry.

Foundry tilbyr identitet, skalering og observerbarhet. Valget av agenttype avgjør om Foundry administrerer orkestreringen eller kjører din egen agentkode.

Den viktigste Python-notatboken kjører agenten i kjernen din og sender forespørsler til Responses API-et for prosjektet. Hvis du vil kjøre agenten i Foundry i stedet, oppretter du en administrert ledetekstagent eller distribuerer rammeverkskoden din som en vertsbasert agent.

### Opprett en administrert ledetekstagent

I motsetning til `provider.as_agent()` lagrer `project.agents.create_version()` en versjonert definisjon i prosjektet ditt. Dette eksemplet bruker konfigurasjonen fra [Kursoppsett](../00-course-setup/README.md). Det stiller en menyassistent to spørsmål i samme samtale og fjerner deretter samtalen og versjonen det opprettet.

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

### Opprett en ledetekstagent med Microsoft Copilot-harnessen (forhåndsversjon)

Harnessen er en valgfri kjøretid for en **ny ledetekstagent**, ikke en annen agenttype. Kjør [eksempelet på oppretting og aktivering av harnessen](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) fra roten av repositoriet etter at du har fullført [Kursoppsett](../00-course-setup/README.md). Det bruker prosjektsluttpunktet og modelldistribusjonen i `.env`, oppretter en ledetekstagent med et unikt navn, aktiverer den via en agentavgrenset Responses-klient og sletter deretter samtalen og agenten.

Eksempelet ber harnessen opprette og lese en fiktiv reiserute i det isolerte arbeidsområdet sitt. De innebygde arbeidsområdeverktøyene er aktivert som standard, men tilgjengeligheten av modeller og verktøy avhenger av prosjektregionen og tjenestepolicyen. Prosjektet trenger rollen **Foundry User**, og modellen må støtte resonnering og verktøykall i en region som støtter harnessen. Funksjoner i forhåndsversjon kan endres, og Microsoft anbefaler ikke Foundry-harnessen i forhåndsversjon for produksjonsbruk. Harnessen krever en eksplisitt samtale og det agentavgrensede endepunktet; ikke erstatt det med prosjektets Responses-endepunkt eller `previous_response_id`.

### Distribuer en vertsbasert agent

En vertsbasert agent kjører rammeverkskoden din i Foundry. I motsetning til eksempelet med ledetekstagent ovenfor pakker og distribuerer denne fremgangsmåten applikasjonskode, og den krever rollen **Foundry Project Manager**, et kompatibelt prosjekt/en kompatibel modell og forutsetninger for vertsbaserte agenter, for eksempel Application Insights. Følg [hurtigstarten for vertsbaserte agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og [Microsoft Agent Framework Responses-eksempelet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) for en oppdatert arbeidsflyt fra start til slutt for oppretting, distribusjon, aktivering og opprydding.

Det eksisterende [Lesson 14 LangGraph Responses-verten](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) viser hvordan rammeverkskode kan betjene Responses-protokollen lokalt; i seg selv er den ikke en Foundry-distribusjon. Se [Lesson 16](../16-deploying-scalable-agents/README.md) for mønstre for produksjonsdistribusjon.

### Grunnleggende konsepter

- **Agentversjon**: modellen, instruksjonene og verktøyene som er lagret i Foundry. Når du refererer til agenten med navn, kan tjenesten bruke denne definisjonen i hver tur.
- **Samtale**: historikken på tjenestesiden som deles av begge kallene. Hvis du bruker ID-en på nytt, kan menyassistenten forstå hva «det» viser til.
- **Svar**: resultatet av én tur, som kan inneholde tekst og verktøykall. Les `output_text` for et tekstsvar.

Se [hurtigstarten for Microsoft Foundry-ledetekstagenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) for tjenestens livssyklus og eksempler på andre språk.

**Bruksområder**: Microsoft Foundry Agent Service er utviklet for bedriftsapplikasjoner som krever sikker, skalerbar og fleksibel distribusjon av AI-agenter.

## Hva er forskjellen mellom disse tilnærmingene?
 
Det høres kanskje ut som om det er overlapp mellom dem, men det er noen viktige forskjeller når det gjelder utforming, funksjoner og tiltenkte bruksområder:
 
- **Microsoft Agent Framework (MAF)**: Er et produksjonsklart SDK for å bygge AI-agenter. Det tilbyr et strømlinjeformet API for å opprette agenter med verktøykall, samtaleadministrering og integrasjon med Azure-identitet.
- **Microsoft Foundry Agent Service**: Er en plattform og distribusjonstjeneste i Microsoft Foundry for agenter. Den tilbyr innebygd tilkobling til tjenester som Azure OpenAI, Azure AI Search, Bing Search og kodekjøring.
 
Er du fortsatt usikker på hvilken du skal velge?

### Bruksområder
 
La oss se om vi kan hjelpe deg ved å gå gjennom noen vanlige bruksområder:
 
> Q: Jeg bygger produksjonsapplikasjoner med AI-agenter og vil raskt komme i gang
>

>A: Microsoft Agent Framework er et godt valg. Det tilbyr et enkelt, Python-idiomatisk API via `FoundryChatClient`, som lar deg definere agenter med verktøy og instruksjoner på bare noen få kodelinjer.

>Q: Jeg trenger distribusjon i bedriftsklasse med Azure-integrasjoner som Search og kodekjøring
>
> Svar: Microsoft Foundry Agent Service passer best. Det er en plattformtjeneste som tilbyr innebygde funksjoner for flere modeller, Azure AI Search, Bing Search og Azure Functions. Den gjør det enkelt å bygge agentene dine i Foundry Portal og distribuere dem i stor skala.
 
> Spørsmål: Jeg er fortsatt forvirret, bare gi meg ett alternativ
>
> Svar: Begynn med Microsoft Agent Framework for å bygge agentene dine, og bruk deretter Microsoft Foundry Agent Service når du trenger å distribuere og skalere dem i produksjon. Med denne tilnærmingen kan du raskt iterere på agentlogikken samtidig som du har en tydelig vei til virksomhetsdistribusjon.
 
La oss oppsummere de viktigste forskjellene i en tabell:

| Rammeverk | Fokus | Kjernebegreper | Bruksområder |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Effektivisert agent-SDK med verktøykall | Agenter, verktøy, Azure Identity | Bygging av AI-agenter, verktøybruk, arbeidsflyter med flere trinn |
| Microsoft Foundry Agent Service | Fleksible modeller, sikkerhet for virksomheter, kodegenerering, verktøykall | Modularitet, samarbeid, prosessorkestrering | Sikker, skalerbar og fleksibel distribusjon av AI-agenter |

## Microsoft-agenttyper ved første øyekast

Microsoft klassifiserer agenter etter plattform, så det samme ordet kan beskrive ulike valg. Begynn med ett spørsmål: **hvem styrer orkestreringen og kjøretiden — Microsoft eller du?** Orkestrering betyr å bestemme hva som skjer videre: kalle en modell, bruke et verktøy eller delegere arbeid. Kjøretiden er miljøet som utfører disse trinnene.

Hold dette spørsmålet adskilt fra de atferdsbaserte agenttypene i leksjon 01. En målstyrt reiseassistent kan bruke flere ulike Microsoft-plattformer. Her velger du hvordan du skal bygge og kjøre agenten, ikke endre målet dens. Bestem først hvor mye av agentens kjøring du trenger å styre selv, og sammenlign deretter plattformalternativene.

### Microsoft 365 Copilot

Hvis brukerne dine arbeider i Microsoft 365 Copilot, kan du velge mellom å utvide Copilots egen motor og å koble til en agent med sin egen motor. Begge tilnærmingene kan gjøre en agent tilgjengelig der folk arbeider; den viktige forskjellen er hvem som styrer modellene og orkestreringen.

| Type | Hva det er | Hvem kjører den | Bygg med |
| --- | --- | --- | --- |
| Deklarativ agent | Legger til instruksjonene, kunnskapen og handlingene dine i Copilots orkestrator og modeller. Arver kravene til sikkerhet, samsvar og ansvarlig AI for Microsoft 365. | Microsoft kjører motoren i Microsoft 365. Ingen ekstra agentvertstjeneste er nødvendig. | Agent Builder eller Copilot Studio; Work IQ Dev Tools er den gjeldende anbefalingen for støttede pro-code-scenarioer. |
| Agent med egendefinert motor | Lar deg velge modeller, orkestrering, kunnskap og ferdigheter for komplekse, autonome scenarioer eller scenarioer mellom agenter. | Den valgte motoren kjører utenfor Copilots innebygde orkestrering. Egendefinerte løsninger krever vertstjeneste utenfor Microsoft 365; Copilot Studio tilbyr et administrert alternativ. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ikke velg bare ut fra appen der agenten vises. En Teams- eller Outlook-opplevelse betyr ikke automatisk at det er en deklarativ agent. Hvis du trenger egne modeller og egen orkestrering bak denne opplevelsen, bør du vurdere en agent med egendefinert motor i stedet. Med en egendefinert motor er du også ansvarlig for å sikre at løsningen oppfyller kravene til sikkerhet, samsvar og ansvarlig AI.

### Microsoft Foundry Agent Service

I Azure tilbyr Foundry Agent Service et tilsvarende valg mellom konfigurasjon og kode. Velg en prompt-agent når instruksjoner, en modell og verktøy beskriver det du trenger. Velg en vertet agent når programmet ditt må levere rammeverket og orkestreringen.

| Type | Hva det er | Hvem kjører den | Velg den når |
| --- | --- | --- | --- |
| Prompt-agent | En versjonert konfigurasjon av modell, instruksjoner og verktøy, som kalles via Responses API. | Foundry kjører orkestreringen og kjøretiden. | Du vil ha den raskeste veien uten å distribuere orkestreringskode. |
| Prompt-agent med Microsoft Copilot harness (forhåndsversjon) | Samme type prompt-agent, med et valgfritt administrert kjøretidsmiljø. | Foundry kjører kjøretidsmiljøet og det isolerte arbeidsområdet. | Du trenger støttet arbeid med filer, verktøy eller ferdigheter over flere trinn og godtar begrensningene for forhåndsversjonen. |
| Stemmebasert prompt-agent | En sanntidsstemmeagent som er koblet til via Voice Live. | Foundry administrerer taleorkestreringen. | Du trenger talebaserte interaksjoner uten å drifte taleorkestreringen. |
| Vertet agent | Koden og rammeverket ditt, for eksempel Microsoft Agent Framework eller LangGraph, som kjører i en beholder. | Du eier agentlogikken; Foundry leverer endepunktet, identiteten, skaleringen og observerbarheten. | Du trenger ditt eget rammeverk, din egen tilstand, mellomvare eller orkestrering av flere agenter. Dette er distribusjonsmåten for Agent Framework-koden i kurset. |

Det er ikke nødvendig å ha en lagret agent for å kalle Foundry. Kall Responses API direkte hvis programmet ditt angir modellen, instruksjonene og verktøyene for hver forespørsel. Skill dette alternativet fra en lagret prompt-agent: agentdefinisjonen ligger i programmet ditt i stedet for i en versjonert Foundry-agentressurs.

> [!NOTE]
> Deklarative arbeidsflyter i Foundry (forhåndsversjon) ble avviklet 1. desember 2026. Bruk kodebasert orkestrering med Microsoft Agent Framework i stedet. Denne avviklingen påvirker ikke kodebasert orkestrering i vertede agenter. Se [veiledningen for migrering av arbeidsflyter](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — et kjøretidsmiljø, ikke en ny agenttype

Et harness er motoren rundt modellen som kjører agentløkken. **Microsoft Copilot harness (forhåndsversjon)** bestemmer neste trinn under kjøring, kaller verktøy, bruker ferdigheter, arbeider med filer i en sandkasse og delegerer oppgaver til underagenter. Microsoft kjører løkken og sandkassen; du leverer kunnskapen, ferdighetene og verktøyene.

**I Foundry (offentlig forhåndsversjon)**, kunngjort 28. oktober 2026, er harness et valgfritt kjøretidsmiljø for prompt-agenter. Ressursen din forblir en prompt-agent, og du kaller den fortsatt via Responses API. Hvis du velger dette kjøretidsmiljøet, blir ikke agenten din til en vertet agent.

Det legger til innebygde verktøy for filsystem, skall, netthenting og underagenter, i tillegg til støttede MCP-verktøy og gjenbrukbare ferdigheter pakket som mapper med `SKILL.md`. Hver samtale får et eget sandkasseisolert arbeidsområde. Knytt dette til [konteksteknikk i leksjon 12](../12-context-engineering/README.md): ferdigheter gir agenten gjenbrukbare prosedyrer og støttende kontekst for arbeidet.

**I Copilot Studio (forhåndsversjon)** er harness et alternativ til standard-harnesset. Beskriv agenten med naturlig språk i stedet for å lage eksplisitte samtaleemner. Ferdigheter erstatter prompt-verktøy, hooks erstatter emner, og kodefortolker er innebygd. Minne (forhåndsversjon) legger til kontekst fra tidligere interaksjoner; se [leksjon 13](../13-agent-memory/README.md) for de grunnleggende minnebegrepene. Bygging, testing, evaluering og bruk av disse agentene kan forbruke Copilot Credits gjennom forbruksbasert fakturering.

Undersøk begrensningene for forhåndsversjonen før du velger den. I Foundry velger du harness bare når du oppretter agenten; du kan ikke bytte for en eksisterende agent, og bruk av din egen modell støttes ikke. I Copilot Studio velger du også ved opprettelsen, men den gjeldende dokumentasjonen støtter opprettelse av en harness-basert agent fra en agent med standard-harness; overføring tilbake støttes ikke. Ikke anta at de to plattformene har identiske migreringsalternativer. Microsoft anbefaler ikke Foundry-harness i forhåndsversjon for produksjonsarbeidsbelastninger.

### Hvilken bør jeg velge?

> Spørsmål: Agenten min er i Teams eller Outlook, og jeg vil at Microsoft skal kjøre alt.
>
> Svar: Velg en deklarativ agent som bruker motoren i Microsoft 365 Copilot.

> Spørsmål: Jeg vil ha den raskeste styrte agenten i Azure.
>
> Svar: Begynn med en Foundry-prompt-agent.

> Spørsmål: Prompt-agenten min trenger arbeid med filer, verktøy og ferdigheter over flere trinn, og forhåndsversjon er greit.
>
> Svar: Vurder en prompt-agent med Microsoft Copilot harness (forhåndsversjon).

> Spørsmål: Jeg trenger mitt eget rammeverk, min egen tilstand, mellomvare eller orkestrering av flere agenter.
>
> Svar: Velg en vertet Foundry-agent.

> Spørsmål: Jeg trenger egne modeller og egen orkestrering, men brukerne møter agenten i Microsoft 365 Copilot.
>
> Svar: Velg en agent med egendefinert motor.

Tommelfingerregel: **Vil du at Microsoft skal kjøre hjernen? Deklarativ agent eller prompt-agent. Trenger du å eie hjernen? Agent med egendefinert motor eller vertet agent.** Her betyr «hjernen» orkestrering, ikke bare valg av modell.

### Kunnskapstest

**1. Er Microsoft Copilot harness en ny agenttype?**

<details>
<summary>Svar</summary>

Nei. Det er et valg av kjøretidsmiljø; en Foundry-prompt-agent forblir en prompt-agent.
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

Svaret er ja, du kan integrere verktøyene i det eksisterende Azure-økosystemet direkte, særlig med Microsoft Foundry Agent Service, ettersom den er utviklet for å fungere sømløst med andre Azure-tjenester. Du kan for eksempel integrere Bing, Azure AI Search og Azure Functions. Det er også dyp integrasjon med Microsoft Foundry.

Microsoft Agent Framework integreres også med Azure-tjenester gjennom `FoundryChatClient` og Azure-identitet, slik at du kan kalle Azure-tjenester direkte fra agentverktøyene dine.

## Eksempelkode

For Foundry-notatblokken fullfører du [kursoppsettet og påloggingskontrollene](../00-course-setup/README.md#verify-your-setup). Den separate Azure OpenAI-notatblokken kaller en modell direkte; en vellykket kjøring der bekrefter ikke at du har tilgang til Foundry-prosjektet ditt.

- Portaløvelse: [Opprett en agent i Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Opprett og kall en Foundry-prompt-agent med Copilot harness (forhåndsversjon)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Distribuer en vertet Agent Framework-agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Har du flere spørsmål om AI-agentrammeverk?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Referanser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Oversikt over Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Sammenlign deklarative agenter og agenter med egendefinert motor i Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Oversikt over Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agenter i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Distribuer en vertet agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Eksempel på en vertet Microsoft Agent Framework-agent</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Bruk Microsoft Copilot harness med prompt-agenter (forhåndsversjon)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Kunngjøring av Microsoft Copilot harness i Foundry (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness i Copilot Studio (forhåndsversjon)</a>

## Forrige leksjon

[Introduksjon til AI-agenter og bruksområder for agenter](../01-intro-to-ai-agents/README.md)

## Neste leksjon

[Forstå agentiske designmønstre](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->