[![Pålidelige AI-agenter](../../../translated_images/da/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klik på billedet ovenfor for at se en video af denne lektion)_

# Sådan bygger du pålidelige AI-agenter

## Introduktion

Denne lektion gennemgår:

- Sådan bygger og udruller du sikre og effektive AI-agenter
- Vigtige sikkerhedsovervejelser ved udvikling af AI-agenter.
- Sådan beskytter du data og brugernes privatliv, når du udvikler AI-agenter.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan:

- Identificere og mindske risici, når du opretter AI-agenter.
- Implementere sikkerhedsforanstaltninger for at sikre, at data og adgang administreres korrekt.
- Oprette AI-agenter, der beskytter dataenes privatliv og giver en brugeroplevelse af høj kvalitet.

## Sikkerhed

Lad os først se på, hvordan man bygger sikre agentbaserede applikationer. Sikkerhed betyder, at AI-agenten fungerer som tilsigtet. Som udviklere af agentbaserede applikationer har vi metoder og værktøjer til at maksimere sikkerheden:

### Opbygning af et systemmeddelelsesrammeværk

Hvis du nogensinde har bygget en AI-applikation ved hjælp af store sprogmodeller (LLM'er), kender du betydningen af at udforme en robust systemprompt eller systemmeddelelse. Disse prompter fastlægger metareglerne, instruktionerne og retningslinjerne for, hvordan LLM'en interagerer med brugeren og dataene.

For AI-agenter er systemprompten endnu vigtigere, da AI-agenterne har brug for meget specifikke instruktioner for at udføre de opgaver, vi har udformet til dem.

For at skabe skalerbare systemprompter kan vi bruge et systemmeddelelsesrammeværk til at bygge en eller flere agenter i vores applikation:

![Opbygning af et systemmeddelelsesrammeværk](../../../translated_images/da/system-message-framework.3a97368c92d11d68.webp)

#### Trin 1: Opret en metasystemmeddelelse 

Metaprompten bruges af en LLM til at generere systemprompterne for de agenter, vi opretter. Vi udformer den som en skabelon, så vi nemt kan oprette flere agenter, hvis det er nødvendigt.

Her er et eksempel på en metasystemmeddelelse, som vi ville give LLM'en:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Trin 2: Opret en grundlæggende prompt

Næste trin er at oprette en grundlæggende prompt, der beskriver AI-agenten. Du bør angive agentens rolle, de opgaver, agenten skal udføre, samt eventuelle andre ansvarsområder, den har.

Her er et eksempel:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Trin 3: Giv LLM'en en grundlæggende systemmeddelelse

Nu kan vi optimere denne systemmeddelelse ved at angive metasystemmeddelelsen som systemmeddelelse sammen med vores grundlæggende systemmeddelelse.

Dette giver en systemmeddelelse, der er bedre udformet til at vejlede vores AI-agenter:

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

#### Trin 4: Gentag og forbedr

Fordelen ved dette systemmeddelelsesrammeværk er, at det gør det nemmere at skalere oprettelsen af systemmeddelelser til flere agenter og samtidig forbedre dine systemmeddelelser over tid. Det er sjældent, at du har en systemmeddelelse, der fungerer første gang til hele dit anvendelsestilfælde. Muligheden for at foretage små justeringer og forbedringer ved at ændre den grundlæggende systemmeddelelse og køre den gennem systemet giver dig mulighed for at sammenligne og evaluere resultaterne.

## Forstå trusler

For at bygge pålidelige AI-agenter er det vigtigt at forstå og mindske de risici og trusler, din AI-agent udsættes for. Lad os se på nogle af de forskellige trusler mod AI-agenter, og hvordan du bedre kan planlægge og forberede dig på dem.

![Forstå trusler](../../../translated_images/da/understanding-threats.89edeada8a97fc0f.webp)

### Opgaver og instruktioner

**Beskrivelse:** Angribere forsøger at ændre AI-agentens instruktioner eller mål ved hjælp af prompts eller ved at manipulere input.

**Afbødning**: Udfør valideringstjek, og brug inputfiltre til at registrere potentielt farlige prompts, før AI-agenten behandler dem. Da disse angreb typisk kræver hyppig interaktion med agenten, er det også en måde at forhindre denne type angreb på at begrænse antallet af samtaleture.

### Adgang til kritiske systemer

**Beskrivelse**: Hvis en AI-agent har adgang til systemer og tjenester, der lagrer følsomme data, kan angribere kompromittere kommunikationen mellem agenten og disse tjenester. Det kan være direkte angreb eller indirekte forsøg på at få oplysninger om disse systemer via agenten.

**Afbødning**: AI-agenter bør kun have adgang til de systemer, de har brug for, for at forhindre denne type angreb. Kommunikationen mellem agenten og systemet bør også være sikker. Implementering af godkendelse og adgangskontrol er en anden måde at beskytte disse oplysninger på.

### Overbelastning af ressourcer og tjenester

**Beskrivelse:** AI-agenter kan få adgang til forskellige værktøjer og tjenester for at udføre opgaver. Angribere kan udnytte denne mulighed til at angribe disse tjenester ved at sende et stort antal anmodninger via AI-agenten, hvilket kan føre til systemfejl eller høje omkostninger.

**Afbødning:** Implementer politikker, der begrænser antallet af anmodninger, en AI-agent kan sende til en tjeneste. Begrænsning af antallet af samtaleture og anmodninger til din AI-agent er en anden måde at forhindre denne type angreb på.

### Forgiftning af vidensbasen

**Beskrivelse:** Denne type angreb retter sig ikke direkte mod AI-agenten, men mod vidensbasen og andre tjenester, som AI-agenten bruger. Det kan indebære at ødelægge de data eller oplysninger, som AI-agenten bruger til at udføre en opgave, hvilket kan føre til skæve eller utilsigtede svar til brugeren.

**Afbødning:** Kontrollér regelmæssigt de data, som AI-agenten bruger i sine arbejdsgange. Sørg for, at adgangen til disse data er sikker, og at kun betroede personer kan ændre dem, så denne type angreb undgås.

### Kaskadefejl

**Beskrivelse:** AI-agenter bruger forskellige værktøjer og tjenester til at udføre opgaver. Fejl forårsaget af angribere kan føre til svigt i andre systemer, som AI-agenten er forbundet med, så angrebet spredes yderligere og bliver sværere at fejlfinde.

**Afbødning**: En måde at undgå dette på er at lade AI-agenten arbejde i et begrænset miljø, f.eks. ved at udføre opgaver i en Docker-container, så direkte systemangreb forhindres. Oprettelse af reservemekanismer og gentagelseslogik, når bestemte systemer melder en fejl, er en anden måde at forhindre større systemfejl på.

## Mennesket i løkken

En anden effektiv måde at bygge pålidelige AI-agentsystemer på er at inddrage et menneske i løkken. Det skaber et forløb, hvor brugerne kan give feedback til agenterne under kørslen. Brugerne fungerer i praksis som agenter i et system med flere agenter ved at godkende eller afbryde den igangværende proces.

![Mennesket i løkken](../../../translated_images/da/human-in-the-loop.5f0068a678f62f4f.webp)

Her er et kodestykke, der viser, hvordan dette koncept implementeres ved hjælp af Microsoft Agent Framework:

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

## Konklusion

Det kræver omhyggelig udformning, robuste sikkerhedsforanstaltninger og løbende gentagelser at bygge pålidelige AI-agenter. Ved at implementere strukturerede systemer til metaprompting, forstå potentielle trusler og anvende strategier til at mindske dem kan udviklere skabe AI-agenter, der både er sikre og effektive. Ved også at inddrage et menneske i løkken sikres det, at AI-agenterne fortsat er i overensstemmelse med brugernes behov, samtidig med at risiciene minimeres. I takt med at AI udvikler sig, bliver det afgørende at have en proaktiv tilgang til sikkerhed, privatliv og etiske overvejelser for at fremme tillid til og pålidelighed af AI-drevne systemer.

## Kodeeksempler

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Trinvis demonstration af rammeværket til metapromptning og systemmeddelelser.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Godkendelsespunkter før handlinger, risikokategorisering og revisionslogning for pålidelige agenter.

### Har du flere spørgsmål om at bygge pålidelige AI-agenter?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarlig AI til Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluering og observerbarhed i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Sikkerhedssystemmeddelelser</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Skabelon til risikovurdering</a>

## Forrige lektion

[Agentbaseret RAG](../05-agentic-rag/README.md)

## Næste lektion

[Designmønster for planlægning](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->