[![Pålitliga AI-agenter](../../../translated_images/sv/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klicka på bilden ovan för att se en video av den här lektionen)_

# Skapa pålitliga AI-agenter

## Introduktion

Den här lektionen handlar om:

- Hur du skapar och distribuerar säkra och effektiva AI-agenter
- Viktiga säkerhetsaspekter vid utveckling av AI-agenter.
- Hur du skyddar data och användarnas integritet när du utvecklar AI-agenter.

## Lärandemål

När du har slutfört den här lektionen vet du hur du:

- Identifierar och hanterar risker när du skapar AI-agenter.
- Implementerar säkerhetsåtgärder för att se till att data och åtkomst hanteras på rätt sätt.
- Skapar AI-agenter som skyddar dataintegriteten och ger en kvalitativ användarupplevelse.

## Säkerhet

Låt oss först titta på hur man skapar säkra agentbaserade program. Säkerhet innebär att AI-agenten fungerar som avsett. Som utvecklare av agentbaserade program har vi metoder och verktyg för att maximera säkerheten:

### Skapa ett ramverk för systemmeddelanden

Om du någon gång har skapat ett AI-program med stora språkmodeller (LLM:er) känner du till hur viktigt det är att utforma en robust systemprompt eller ett systemmeddelande. Dessa prompter fastställer metaregler, instruktioner och riktlinjer för hur LLM:en ska interagera med användaren och data.

För AI-agenter är systemprompten ännu viktigare eftersom AI-agenterna behöver mycket specifika instruktioner för att slutföra de uppgifter vi har utformat dem för.

För att skapa skalbara systemprompter kan vi använda ett ramverk för systemmeddelanden när vi bygger en eller flera agenter i vårt program:

![Skapa ett ramverk för systemmeddelanden](../../../translated_images/sv/system-message-framework.3a97368c92d11d68.webp)

#### Steg 1: Skapa ett metasystemmeddelande 

Metaprompten används av en LLM för att generera systemprompterna för de agenter vi skapar. Vi utformar den som en mall så att vi enkelt kan skapa flera agenter vid behov.

Här är ett exempel på ett metasystemmeddelande som vi skulle ge till LLM:en:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Steg 2: Skapa en grundläggande prompt

Nästa steg är att skapa en grundläggande prompt som beskriver AI-agenten. Du bör inkludera agentens roll, uppgifterna som agenten ska slutföra och eventuella andra ansvarsområden för agenten.

Här är ett exempel:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Steg 3: Ge LLM:en ett grundläggande systemmeddelande

Nu kan vi optimera det här systemmeddelandet genom att ange metasystemmeddelandet som systemmeddelande tillsammans med vårt grundläggande systemmeddelande.

Detta ger ett systemmeddelande som är bättre utformat för att vägleda våra AI-agenter:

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

#### Steg 4: Iterera och förbättra

Värdet med det här ramverket för systemmeddelanden är att det gör det enklare att skala upp skapandet av systemmeddelanden för flera agenter och att förbättra systemmeddelandena över tid. Det är ovanligt att ett systemmeddelande fungerar för hela ditt användningsfall redan första gången. Genom att göra små justeringar och förbättringar i det grundläggande systemmeddelandet och köra det genom systemet kan du jämföra och utvärdera resultaten.

## Förstå hot

För att skapa pålitliga AI-agenter är det viktigt att förstå och hantera risker och hot mot AI-agenten. Låt oss titta på några av de olika hoten mot AI-agenter och hur du bättre kan planera och förbereda dig för dem.

![Förstå hot](../../../translated_images/sv/understanding-threats.89edeada8a97fc0f.webp)

### Uppgifter och instruktioner

**Beskrivning:** Angripare försöker ändra AI-agentens instruktioner eller mål genom att skriva prompter eller manipulera indata.

**Åtgärder**: Utför valideringskontroller och använd indatafilter för att upptäcka potentiellt farliga prompter innan AI-agenten behandlar dem. Eftersom dessa attacker vanligtvis kräver frekvent interaktion med agenten är det också ett sätt att förhindra den här typen av attacker att begränsa antalet turer i en konversation.

### Åtkomst till kritiska system

**Beskrivning**: Om en AI-agent har åtkomst till system och tjänster som lagrar känsliga data kan angripare kompromettera kommunikationen mellan agenten och dessa tjänster. Det kan handla om direkta attacker eller indirekta försök att få information om systemen via agenten.

**Åtgärder**: AI-agenter bör endast ha åtkomst till de system de behöver för att förhindra den här typen av attacker. Kommunikationen mellan agenten och systemet bör också vara säker. Att implementera autentisering och åtkomstkontroll är ett annat sätt att skydda informationen.

### Överbelastning av resurser och tjänster

**Beskrivning:** AI-agenter kan använda olika verktyg och tjänster för att slutföra uppgifter. Angripare kan utnyttja den här förmågan för att attackera tjänsterna genom att skicka en stor mängd förfrågningar via AI-agenten, vilket kan leda till systemfel eller höga kostnader.

**Åtgärder:** Implementera principer som begränsar antalet förfrågningar som en AI-agent kan göra till en tjänst. Att begränsa antalet konversationsturer och förfrågningar till AI-agenten är ett annat sätt att förhindra den här typen av attacker.

### Förgiftning av kunskapsbasen

**Beskrivning:** Den här typen av attack riktar sig inte direkt mot AI-agenten utan mot kunskapsbasen och andra tjänster som AI-agenten använder. Det kan handla om att förvanska de data eller den information som AI-agenten använder för att slutföra en uppgift, vilket leder till partiska eller oavsiktliga svar till användaren.

**Åtgärder:** Verifiera regelbundet de data som AI-agenten använder i sina arbetsflöden. Se till att åtkomsten till dessa data är säker och att endast betrodda personer kan ändra dem för att undvika den här typen av attack.

### Fel som sprider sig

**Beskrivning:** AI-agenter använder olika verktyg och tjänster för att slutföra uppgifter. Fel som orsakas av angripare kan leda till att andra system som AI-agenten är ansluten till slutar fungera, vilket gör att attacken sprids vidare och blir svårare att felsöka.

**Åtgärder**: Ett sätt att undvika detta är att låta AI-agenten arbeta i en begränsad miljö, till exempel genom att utföra uppgifter i en Docker-container, för att förhindra direkta systemattacker. Att skapa reservmekanismer och logik för nya försök när vissa system svarar med ett fel är ett annat sätt att förhindra större systemfel.

## Människan i loopen

Ett annat effektivt sätt att skapa pålitliga AI-agentsystem är att låta en människa vara med i loopen. Då skapas ett flöde där användare kan ge återkoppling till agenterna medan de körs. Användarna fungerar i praktiken som agenter i ett system med flera agenter genom att godkänna eller avsluta den pågående processen.

![Människan i loopen](../../../translated_images/sv/human-in-the-loop.5f0068a678f62f4f.webp)

Här är ett kodavsnitt som använder Microsoft Agent Framework för att visa hur det här konceptet implementeras:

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

## Slutsats

Att skapa pålitliga AI-agenter kräver noggrann utformning, robusta säkerhetsåtgärder och kontinuerlig iteration. Genom att implementera strukturerade system för metapromptning, förstå potentiella hot och tillämpa strategier för att hantera dem kan utvecklare skapa AI-agenter som är både säkra och effektiva. Genom att även inkludera människan i loopen säkerställer man att AI-agenterna förblir anpassade efter användarnas behov samtidigt som riskerna minimeras. I takt med att AI fortsätter att utvecklas blir ett proaktivt förhållningssätt till säkerhet, integritet och etiska överväganden avgörande för att skapa förtroende för och tillförlitlighet hos AI-drivna system.

## Kodexempel

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Stegvis demonstration av ramverket för metapromptning och systemmeddelanden.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Godkännandesteg före åtgärder, risknivåindelning och granskningsloggning för pålitliga agenter.

### Fler frågor om att skapa pålitliga AI-agenter?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarsfull AI för Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Utvärdering och observerbarhet i Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Systemmeddelanden för säkerhet</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Mall för riskbedömning</a>

## Föregående lektion

[Agentbaserad RAG](../05-agentic-rag/README.md)

## Nästa lektion

[Designmönster för planering](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->