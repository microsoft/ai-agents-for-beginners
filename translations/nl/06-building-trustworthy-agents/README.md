[![Betrouwbare AI-agenten](../../../translated_images/nl/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Betrouwbare AI-agenten bouwen

## Inleiding

In deze les behandelen we:

- Hoe je veilige en effectieve AI-agenten bouwt en implementeert
- Belangrijke beveiligingsoverwegingen bij het ontwikkelen van AI-agenten.
- Hoe je gegevens en de privacy van gebruikers beschermt bij het ontwikkelen van AI-agenten.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- Risico's identificeert en beperkt bij het maken van AI-agenten.
- Beveiligingsmaatregelen implementeert om ervoor te zorgen dat gegevens en toegang goed worden beheerd.
- AI-agenten maakt die de privacy van gegevens beschermen en een kwalitatieve gebruikerservaring bieden.

## Veiligheid

Laten we eerst kijken naar het bouwen van veilige agentische toepassingen. Veiligheid betekent dat de AI-agent werkt zoals ontworpen. Als bouwers van agentische toepassingen hebben we methoden en hulpmiddelen om de veiligheid te maximaliseren:

### Een systeemberichtframework bouwen

Als je ooit een AI-toepassing hebt gebouwd met Large Language Models (LLM's), weet je hoe belangrijk het is om een robuuste systeemprompt of een robuust systeembericht te ontwerpen. Deze prompts leggen de metaregels, instructies en richtlijnen vast voor de manier waarop de LLM met de gebruiker en gegevens omgaat.

Voor AI-agenten is de systeemprompt nog belangrijker, omdat de AI-agenten zeer specifieke instructies nodig hebben om de taken uit te voeren die we voor ze hebben ontworpen.

Om schaalbare systeemprompts te maken, kunnen we een systeemberichtframework gebruiken om een of meer agenten in onze toepassing te bouwen:

![Een systeemberichtframework bouwen](../../../translated_images/nl/system-message-framework.3a97368c92d11d68.webp)

#### Stap 1: Een metasysteembericht maken 

De metaprompt wordt door een LLM gebruikt om de systeemprompts te genereren voor de agenten die we maken. We ontwerpen deze als een sjabloon, zodat we indien nodig efficiënt meerdere agenten kunnen maken.

Hier volgt een voorbeeld van een metasysteembericht dat we aan de LLM zouden geven:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Stap 2: Een basisprompt maken

De volgende stap is het maken van een basisprompt waarin de AI-agent wordt beschreven. Je moet de rol van de agent, de taken die de agent zal uitvoeren en eventuele andere verantwoordelijkheden van de agent opnemen.

Hier volgt een voorbeeld:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Stap 3: Een basis-systeembericht aan de LLM geven

Nu kunnen we dit systeembericht optimaliseren door het metasysteembericht als systeembericht op te geven, samen met ons basissysteembericht.

Dit levert een systeembericht op dat beter is ontworpen om onze AI-agenten aan te sturen:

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

#### Stap 4: Herhalen en verbeteren

Het voordeel van dit systeemberichtframework is dat je het maken van systeemberichten voor meerdere agenten gemakkelijker kunt opschalen en je systeemberichten na verloop van tijd kunt verbeteren. Het komt zelden voor dat een systeembericht meteen werkt voor je volledige gebruiksscenario. Door kleine aanpassingen en verbeteringen aan te brengen in het basissysteembericht en dit opnieuw door het systeem te halen, kun je de resultaten vergelijken en evalueren.

## Bedreigingen begrijpen

Om betrouwbare AI-agenten te bouwen, is het belangrijk om de risico's en bedreigingen voor je AI-agent te begrijpen en te beperken. Laten we slechts enkele van de verschillende bedreigingen voor AI-agenten bekijken en zien hoe je je hier beter op kunt voorbereiden.

![Bedreigingen begrijpen](../../../translated_images/nl/understanding-threats.89edeada8a97fc0f.webp)

### Taken en instructies

**Beschrijving:** Aanvallers proberen de instructies of doelen van de AI-agent te veranderen door middel van prompts of door invoer te manipuleren.

**Beperking**: Voer validatiecontroles uit en gebruik invoerfilters om mogelijk gevaarlijke prompts te detecteren voordat ze door de AI-agent worden verwerkt. Omdat deze aanvallen doorgaans regelmatige interactie met de agent vereisen, is het beperken van het aantal beurten in een gesprek een andere manier om dit soort aanvallen te voorkomen.

### Toegang tot kritieke systemen

**Beschrijving**: Als een AI-agent toegang heeft tot systemen en services waarin gevoelige gegevens worden opgeslagen, kunnen aanvallers de communicatie tussen de agent en deze services compromitteren. Dit kunnen directe aanvallen zijn of indirecte pogingen om via de agent informatie over deze systemen te verkrijgen.

**Beperking**: AI-agenten mogen alleen toegang hebben tot systemen wanneer dat nodig is, om dit soort aanvallen te voorkomen. De communicatie tussen de agent en het systeem moet ook beveiligd zijn. Het implementeren van verificatie en toegangsbeheer is een andere manier om deze informatie te beschermen.

### Overbelasting van resources en services

**Beschrijving:** AI-agenten hebben toegang tot verschillende hulpmiddelen en services om taken uit te voeren. Aanvallers kunnen deze mogelijkheid gebruiken om deze services aan te vallen door een groot aantal verzoeken via de AI-agent te versturen, wat kan leiden tot systeemstoringen of hoge kosten.

**Beperking:** Implementeer beleidsregels om het aantal verzoeken dat een AI-agent naar een service kan sturen te beperken. Het beperken van het aantal gespreksbeurten en verzoeken aan je AI-agent is een andere manier om dit soort aanvallen te voorkomen.

### Vergiftiging van de kennisbank

**Beschrijving:** Dit type aanval richt zich niet rechtstreeks op de AI-agent, maar op de kennisbank en andere services die de AI-agent zal gebruiken. Hierbij kunnen de gegevens of informatie die de AI-agent gebruikt om een taak uit te voeren, worden beschadigd, wat kan leiden tot bevooroordeelde of onbedoelde antwoorden aan de gebruiker.

**Beperking:** Controleer regelmatig de gegevens die de AI-agent in zijn workflows zal gebruiken. Zorg ervoor dat de toegang tot deze gegevens beveiligd is en dat alleen vertrouwde personen de gegevens kunnen wijzigen, om dit type aanval te voorkomen.

### Cascadefouten

**Beschrijving:** AI-agenten gebruiken verschillende hulpmiddelen en services om taken uit te voeren. Fouten veroorzaakt door aanvallers kunnen leiden tot storingen in andere systemen waarmee de AI-agent is verbonden, waardoor de aanval zich verder kan verspreiden en moeilijker op te lossen is.

**Beperking**: Een manier om dit te voorkomen, is de AI-agent in een beperkte omgeving te laten werken, bijvoorbeeld door taken uit te voeren in een Docker-container, om directe systeemaanvallen te voorkomen. Het maken van terugvalmechanismen en retrylogica wanneer bepaalde systemen met een fout reageren, is een andere manier om grotere systeemstoringen te voorkomen.

## Human-in-the-loop

Een andere effectieve manier om betrouwbare AI-agentsystemen te bouwen, is door een mens in de lus te betrekken. Zo ontstaat een proces waarin gebruikers tijdens de uitvoering feedback aan de agenten kunnen geven. Gebruikers fungeren in feite als agenten in een multi-agentsysteem door goedkeuring te geven aan het lopende proces of dit te beëindigen.

![Mens in de lus](../../../translated_images/nl/human-in-the-loop.5f0068a678f62f4f.webp)

Hier volgt een codefragment met het Microsoft Agent Framework dat laat zien hoe dit concept wordt geïmplementeerd:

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

## Conclusie

Voor het bouwen van betrouwbare AI-agenten zijn zorgvuldig ontwerp, robuuste beveiligingsmaatregelen en voortdurende iteratie nodig. Door gestructureerde metapromptingsystemen te implementeren, mogelijke bedreigingen te begrijpen en strategieën voor risicobeperking toe te passen, kunnen ontwikkelaars AI-agenten maken die zowel veilig als effectief zijn. Bovendien zorgt een aanpak waarbij een mens in de lus wordt betrokken ervoor dat AI-agenten afgestemd blijven op de behoeften van gebruikers en dat risico's worden beperkt. Naarmate AI zich blijft ontwikkelen, is een proactieve houding ten aanzien van beveiliging, privacy en ethische overwegingen essentieel om vertrouwen en betrouwbaarheid in AI-gestuurde systemen te bevorderen.

## Codevoorbeelden

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Stapsgewijze demonstratie van het framework voor metaprompts en systeemberichten.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Goedkeuringscontroles vóór acties, risicoclassificatie en auditregistratie voor betrouwbare agenten.

### Heb je nog vragen over het bouwen van betrouwbare AI-agenten?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoorden op je vragen over AI-agenten te krijgen.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwoorde AI voor Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluatie en waarneembaarheid in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Systeemberichten voor veiligheid</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Sjabloon voor risicobeoordeling</a>

## Vorige les

[Agentische RAG](../05-agentic-rag/README.md)

## Volgende les

[Ontwerppatroon voor planning](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->