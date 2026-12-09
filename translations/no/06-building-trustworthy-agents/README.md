[![Pålitelig AI-agent](../../../translated_images/no/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klikk på bildet over for å se videoen til denne leksjonen)_

# Bygging av pålitelige AI-agenter

## Introduksjon

Denne leksjonen dekker:

- Hvordan bygge og distribuere trygge og effektive AI-agenter
- Viktige sikkerhetshensyn ved utvikling av AI-agenter.
- Hvordan ivareta data- og personvern når du utvikler AI-agenter.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Identifisere og redusere risikoer når du oppretter AI-agenter.
- Implementere sikkerhetstiltak for å sikre at data og tilgang håndteres på riktig måte.
- Opprette AI-agenter som ivaretar personvernet og gir en god brukeropplevelse.

## Sikkerhet

La oss først se på hvordan vi bygger trygge agentbaserte applikasjoner. Sikkerhet betyr at AI-agenten fungerer slik den er utformet. Som utviklere av agentbaserte applikasjoner har vi metoder og verktøy for å maksimere sikkerheten:

### Bygge et rammeverk for systemmeldinger

Hvis du noen gang har bygget en AI-applikasjon ved hjelp av store språkmodeller (LLM-er), kjenner du til hvor viktig det er å utforme en robust systemprompt eller systemmelding. Disse promptene fastsetter metareglene, instruksjonene og retningslinjene for hvordan LLM-en skal samhandle med brukeren og dataene.

For AI-agenter er systemprompten enda viktigere, siden AI-agentene trenger svært spesifikke instruksjoner for å fullføre oppgavene vi har utformet for dem.

For å lage systemprompter som kan skaleres, kan vi bruke et rammeverk for systemmeldinger til å bygge én eller flere agenter i applikasjonen vår:

![Bygge et rammeverk for systemmeldinger](../../../translated_images/no/system-message-framework.3a97368c92d11d68.webp)

#### Trinn 1: Opprett en metasystemmelding 

Metaprompten brukes av en LLM til å generere systempromptene for agentene vi oppretter. Vi utformer den som en mal, slik at vi enkelt kan opprette flere agenter ved behov.

Her er et eksempel på en metasystemmelding vi ville gitt til LLM-en:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Trinn 2: Opprett en grunnleggende prompt

Neste trinn er å opprette en grunnleggende prompt som beskriver AI-agenten. Du bør inkludere agentens rolle, oppgavene agenten skal utføre, og eventuelle andre ansvarsområder agenten har.

Her er et eksempel:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Trinn 3: Gi LLM-en en grunnleggende systemmelding

Nå kan vi optimalisere denne systemmeldingen ved å bruke metasystemmeldingen som systemmelding, sammen med den grunnleggende systemmeldingen vår.

Dette gir en systemmelding som er bedre utformet for å veilede AI-agentene våre:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Trinn 4: Iterer og forbedre

Verdien av dette rammeverket for systemmeldinger er at det gjør det enklere å skalere opprettelsen av systemmeldinger for flere agenter, samtidig som du kan forbedre systemmeldingene over tid. Det er sjelden at en systemmelding fungerer første gang for hele bruksområdet ditt. Ved å gjøre små justeringer og forbedringer i den grunnleggende systemmeldingen og kjøre den gjennom systemet kan du sammenligne og evaluere resultatene.

## Forstå trusler

For å bygge pålitelige AI-agenter er det viktig å forstå og redusere risikoene og truslene mot AI-agenten din. La oss se på noen av de ulike truslene mot AI-agenter, og hvordan du kan planlegge og forberede deg bedre på dem.

![Forstå trusler](../../../translated_images/no/understanding-threats.89edeada8a97fc0f.webp)

### Oppgaver og instruksjoner

**Beskrivelse:** Angripere forsøker å endre instruksjonene eller målene til AI-agenten ved hjelp av prompting eller ved å manipulere inndata.

**Tiltak**: Utfør valideringskontroller og bruk inndatafiltre for å oppdage potensielt farlige prompter før AI-agenten behandler dem. Siden disse angrepene vanligvis krever gjentatt samhandling med agenten, er det også mulig å forhindre slike angrep ved å begrense antall turer i en samtale.

### Tilgang til kritiske systemer

**Beskrivelse**: Hvis en AI-agent har tilgang til systemer og tjenester som lagrer sensitive data, kan angripere kompromittere kommunikasjonen mellom agenten og disse tjenestene. Dette kan være direkte angrep eller indirekte forsøk på å innhente informasjon om disse systemene gjennom agenten.

**Tiltak**: AI-agenter bør bare ha tilgang til systemer når det er nødvendig, for å forhindre slike angrep. Kommunikasjonen mellom agenten og systemet bør også være sikker. Implementering av autentisering og tilgangskontroll er en annen måte å beskytte denne informasjonen på.

### Overbelastning av ressurser og tjenester

**Beskrivelse:** AI-agenter kan få tilgang til ulike verktøy og tjenester for å fullføre oppgaver. Angripere kan utnytte denne muligheten til å angripe tjenestene ved å sende et stort antall forespørsler gjennom AI-agenten, noe som kan føre til systemfeil eller høye kostnader.

**Tiltak:** Implementer retningslinjer som begrenser antall forespørsler en AI-agent kan sende til en tjeneste. Å begrense antall samtaleturer og forespørsler til AI-agenten din er en annen måte å forhindre slike angrep på.

### Forgiftning av kunnskapsbasen

**Beskrivelse:** Denne typen angrep retter seg ikke direkte mot AI-agenten, men mot kunnskapsbasen og andre tjenester som AI-agenten bruker. Det kan innebære å ødelegge dataene eller informasjonen AI-agenten bruker til å fullføre en oppgave, noe som fører til partiske eller utilsiktede svar til brukeren.

**Tiltak:** Kontroller jevnlig dataene AI-agenten bruker i arbeidsflytene sine. Sørg for at tilgangen til disse dataene er sikker, og at de bare endres av betrodde personer, for å unngå denne typen angrep.

### Kaskadefeil

**Beskrivelse:** AI-agenter bruker ulike verktøy og tjenester for å fullføre oppgaver. Feil forårsaket av angripere kan føre til at andre systemer AI-agenten er koblet til, svikter. Dette kan gjøre angrepet mer omfattende og vanskeligere å feilsøke.

**Tiltak**: En måte å unngå dette på er å la AI-agenten operere i et begrenset miljø, for eksempel ved å utføre oppgaver i en Docker-beholder, for å forhindre direkte systemangrep. Det er også mulig å forhindre større systemfeil ved å opprette reservemekanismer og logikk for nye forsøk når enkelte systemer svarer med en feil.

## Menneske-i-løkken

En annen effektiv måte å bygge pålitelige AI-agentsystemer på er å bruke et menneske-i-løkken-oppsett. Dette skaper en arbeidsflyt der brukerne kan gi tilbakemelding til agentene mens de kjører. Brukerne fungerer i praksis som agenter i et multiagentsystem ved å godkjenne eller avslutte prosessen som kjører.

![Menneske i løkken](../../../translated_images/no/human-in-the-loop.5f0068a678f62f4f.webp)

Her er et kodeutdrag som bruker Microsoft Agent Framework for å vise hvordan dette konseptet implementeres:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Konklusjon

Bygging av pålitelige AI-agenter krever grundig utforming, robuste sikkerhetstiltak og kontinuerlig iterasjon. Ved å implementere strukturerte metapromptsystemer, forstå potensielle trusler og ta i bruk strategier for risikoreduksjon kan utviklere lage AI-agenter som både er trygge og effektive. I tillegg bidrar en menneske-i-løkken-tilnærming til at AI-agentene forblir i tråd med brukernes behov, samtidig som risikoen minimeres. Etter hvert som AI utvikler seg, blir en proaktiv tilnærming til sikkerhet, personvern og etiske hensyn viktig for å fremme tillit til og pålitelighet i AI-drevne systemer.

## Kodeeksempler

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Trinnvis demonstrasjon av rammeverket for metaprompt og systemmeldinger.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Godkjenningsporter før handlinger, risikoklassifisering og revisjonslogging for pålitelige agenter.

### Har du flere spørsmål om hvordan du bygger pålitelige AI-agenter?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Tilleggsressurser

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarlig AI for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluering og observerbarhet i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Systemmeldinger for sikkerhet</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Mal for risikovurdering</a>

## Forrige leksjon

[Agentisk RAG](../05-agentic-rag/README.md)

## Neste leksjon

[Designmønster for planlegging](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->