[![Zaupanja vredni agenti umetne inteligence](../../../translated_images/sl/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Izdelava zaupanja vrednih agentov umetne inteligence

## Uvod

V tej lekciji bomo obravnavali:

- Kako izdelati in uvesti varne in učinkovite agente umetne inteligence
- Pomembne varnostne vidike pri razvoju agentov umetne inteligence.
- Kako zaščititi zasebnost podatkov in uporabnikov pri razvoju agentov umetne inteligence.

## Cilji učenja

Po koncu te lekcije boste znali:

- Prepoznati in ublažiti tveganja pri ustvarjanju agentov umetne inteligence.
- Izvesti varnostne ukrepe za ustrezno upravljanje podatkov in dostopa.
- Ustvariti agente umetne inteligence, ki varujejo zasebnost podatkov in zagotavljajo kakovostno uporabniško izkušnjo.

## Varnost

Najprej si oglejmo, kako izdelati varne agentne aplikacije. Varnost pomeni, da agent umetne inteligence deluje tako, kot je zasnovan. Kot razvijalci agentnih aplikacij lahko varnost čim bolj povečamo z naslednjimi metodami in orodji:

### Izdelava ogrodja sistemskih sporočil

Če ste že kdaj ustvarili aplikacijo umetne inteligence z uporabo velikih jezikovnih modelov (LLMs), veste, kako pomembno je zasnovati robusten sistemski poziv ali sistemsko sporočilo. Ti pozivi določajo metapravila, navodila in smernice za interakcijo jezikovnega modela LLM z uporabnikom in podatki.

Pri agentih umetne inteligence je sistemski poziv še pomembnejši, saj potrebujejo zelo natančna navodila za izvajanje nalog, ki smo jim jih namenili.

Za pripravo sistemskih pozivov, ki jih je mogoče preprosto prilagajati, lahko uporabimo ogrodje sistemskih sporočil za izdelavo enega ali več agentov v naši aplikaciji:

![Izdelava ogrodja sistemskih sporočil](../../../translated_images/sl/system-message-framework.3a97368c92d11d68.webp)

#### 1. korak: Ustvarite meta sistemsko sporočilo 

Metapoziv bo jezikovni model LLM uporabil za ustvarjanje sistemskih pozivov za agente, ki jih izdelamo. Zasnovan je kot predloga, da lahko po potrebi učinkovito ustvarimo več agentov.

Tukaj je primer meta sistemskega sporočila, ki bi ga posredovali jezikovnemu modelu LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. korak: Ustvarite osnovni poziv

Naslednji korak je priprava osnovnega poziva, ki opiše agenta umetne inteligence. Vključite vlogo agenta, naloge, ki jih bo opravljal, in morebitne druge odgovornosti.

Tukaj je primer:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. korak: Posredujte jezikovnemu modelu LLM osnovno sistemsko sporočilo

Zdaj lahko to sistemsko sporočilo optimiziramo tako, da kot sistemsko sporočilo posredujemo meta sistemsko sporočilo in naše osnovno sistemsko sporočilo.

Tako bomo dobili sistemsko sporočilo, ki bo bolje usmerjalo naše agente umetne inteligence:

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

#### 4. korak: Ponavljajte in izboljšujte

Prednost tega ogrodja sistemskih sporočil je, da omogoča lažje prilagajanje njihovega ustvarjanja za več agentov in tudi postopno izboljševanje sistemskih sporočil. Redko se zgodi, da sistemsko sporočilo že prvič deluje za celoten primer uporabe. Z majhnimi prilagoditvami in izboljšavami osnovnega sistemskega sporočila ter njegovim ponovnim zagonom v sistemu lahko primerjate in ocenjujete rezultate.

## Razumevanje groženj

Za izdelavo zaupanja vrednih agentov umetne inteligence je pomembno razumeti in ublažiti tveganja ter grožnje, ki jim je izpostavljen vaš agent. Oglejmo si le nekaj različnih groženj agentom umetne inteligence in načine, kako se lahko nanje bolje pripravite.

![Razumevanje groženj](../../../translated_images/sl/understanding-threats.89edeada8a97fc0f.webp)

### Naloge in navodila

**Opis:** Napadalci poskušajo s pozivi ali manipulacijo vhodnih podatkov spremeniti navodila ali cilje agenta umetne inteligence.

**Ublažitev**: Pred obdelavo agenta umetne inteligence izvedite preverjanja veljavnosti in filtriranje vhodnih podatkov, da zaznate morebitne nevarne pozive. Ker ti napadi običajno zahtevajo pogosto interakcijo z agentom, jih lahko preprečite tudi tako, da omejite število izmenjav v pogovoru.

### Dostop do kritičnih sistemov

**Opis**: Če ima agent umetne inteligence dostop do sistemov in storitev, v katerih so shranjeni občutljivi podatki, lahko napadalci ogrozijo komunikacijo med agentom in temi storitvami. Napadi so lahko neposredni ali pa gre za posredne poskuse pridobivanja informacij o teh sistemih prek agenta.

**Ublažitev**: Da preprečite tovrstne napade, naj imajo agenti umetne inteligence dostop do sistemov le, kadar ga potrebujejo. Tudi komunikacija med agentom in sistemom mora biti varna. Za zaščito teh informacij lahko uvedete tudi preverjanje pristnosti in nadzor dostopa.

### Preobremenitev virov in storitev

**Opis:** Agenti umetne inteligence lahko za dokončanje nalog dostopajo do različnih orodij in storitev. Napadalci lahko to zmožnost izkoristijo za napad na te storitve tako, da prek agenta umetne inteligence pošljejo veliko število zahtev, kar lahko povzroči odpovedi sistema ali visoke stroške.

**Ublažitev:** Uvedite pravilnike, ki omejujejo število zahtev, ki jih agent umetne inteligence lahko pošlje storitvi. Tovrstne napade lahko preprečite tudi tako, da omejite število izmenjav v pogovoru in zahtev, ki jih lahko pošlje vaš agent umetne inteligence.

### Zastrupljanje baze znanja

**Opis:** Ta vrsta napada ne cilja neposredno na agenta umetne inteligence, temveč na bazo znanja in druge storitve, ki jih bo agent uporabljal. To lahko vključuje poškodovanje podatkov ali informacij, ki jih bo agent uporabil za dokončanje naloge, zaradi česar lahko uporabniku posreduje pristranske ali neželene odgovore.

**Ublažitev:** Redno preverjajte podatke, ki jih bo agent umetne inteligence uporabljal v svojih delovnih procesih. Poskrbite, da je dostop do teh podatkov varen in da jih spreminjajo samo zaupanja vredne osebe, da preprečite tovrstne napade.

### Verižne napake

**Opis:** Agenti umetne inteligence za dokončanje nalog dostopajo do različnih orodij in storitev. Napake, ki jih povzročijo napadalci, lahko privedejo do odpovedi drugih sistemov, s katerimi je agent povezan, zaradi česar se napad lahko razširi in ga je težje odpraviti.

**Ublažitev**: Temu se lahko izognete tako, da agent umetne inteligence deluje v omejenem okolju, na primer tako, da naloge izvaja v vsebniku Docker, in s tem preprečite neposredne napade na sistem. Večje odpovedi sistema lahko preprečite tudi z vzpostavitvijo nadomestnih mehanizmov in logike ponovnih poskusov, kadar se nekateri sistemi odzovejo z napako.

## Človek v zanki

Drug učinkovit način za izdelavo zaupanja vrednih sistemov agentov umetne inteligence je uporaba pristopa »človek v zanki«. Tako nastane potek, v katerem lahko uporabniki agentom med izvajanjem posredujejo povratne informacije. Uporabniki v večagentnem sistemu v bistvu prevzamejo vlogo agentov, saj lahko odobrijo izvajanje procesa ali ga prekinejo.

![Človek v zanki](../../../translated_images/sl/human-in-the-loop.5f0068a678f62f4f.webp)

Tukaj je izsek kode, ki prikazuje uporabo tega pristopa z ogrodjem Microsoft Agent Framework:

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

## Zaključek

Izdelava zaupanja vrednih agentov umetne inteligence zahteva skrbno zasnovo, zanesljive varnostne ukrepe in nenehno izboljševanje. Z uporabo strukturiranih sistemov metapozivov, razumevanjem morebitnih groženj in izvajanjem strategij za njihovo ublažitev lahko razvijalci ustvarijo varne in učinkovite agente umetne inteligence. Poleg tega pristop »človek v zanki« zagotavlja, da agenti umetne inteligence ostanejo usklajeni s potrebami uporabnikov, hkrati pa se tveganja zmanjšajo. Z nadaljnjim razvojem umetne inteligence bo proaktiven pristop k varnosti, zasebnosti in etičnim vidikom ključnega pomena za krepitev zaupanja in zanesljivosti sistemov, ki temeljijo na umetni inteligenci.

## Primeri kode

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Prikaz uporabe ogrodja meta poziva in sistemskega sporočila po korakih.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Točke odobritve pred dejanjem, razvrščanje po stopnji tveganja in beleženje revizij za zaupanja vredne agente.

### Imate še kakšno vprašanje o izdelavi zaupanja vrednih agentov umetne inteligence?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) in spoznajte druge udeležence, udeležite se uradnih ur ter dobite odgovore na vprašanja o agentih umetne inteligence.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna umetna inteligenca za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vrednotenje in opazljivost v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Varnostna sistemska sporočila</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Predloga za oceno tveganja</a>

## Prejšnja lekcija

[Agentni RAG](../05-agentic-rag/README.md)

## Naslednja lekcija

[Načrtovalski vzorec načrtovanja](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->