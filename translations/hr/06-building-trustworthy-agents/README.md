[![Pouzdani AI agenti](../../../translated_images/hr/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

# Izrada pouzdanih AI agenata

## Uvod

U ovoj ćete lekciji naučiti:

- Kako izraditi i implementirati sigurne i učinkovite AI agente
- Važna sigurnosna pitanja pri razvoju AI agenata.
- Kako zaštititi privatnost podataka i korisnika pri razvoju AI agenata.

## Ciljevi učenja

Nakon što završite ovu lekciju, znat ćete kako:

- Prepoznati i ublažiti rizike pri izradi AI agenata.
- Implementirati sigurnosne mjere kako bi se osiguralo pravilno upravljanje podacima i pristupom.
- Izraditi AI agente koji štite privatnost podataka i pružaju kvalitetno korisničko iskustvo.

## Sigurnost

Najprije ćemo pogledati kako izraditi sigurne agentne aplikacije. Sigurnost znači da AI agent radi prema očekivanjima. Kao tvorci agentnih aplikacija, raspolažemo metodama i alatima za povećanje sigurnosti:

### Izrada okvira za sistemske poruke

Ako ste ikada izradili aplikaciju umjetne inteligencije koristeći velike jezične modele (LLM-ova), znate koliko je važno osmisliti robusni sistemski upit ili sistemsku poruku. Ti upiti definiraju metapravila, upute i smjernice prema kojima će LLM komunicirati s korisnikom i podacima.

Za AI agente sistemski je upit još važniji jer će im trebati vrlo precizne upute za izvršavanje zadataka koje smo osmislili za njih.

Da bismo izradili skalabilne sistemske upite, možemo koristiti okvir za sistemske poruke pri izradi jednog ili više agenata u aplikaciji:

![Izrada okvira za sistemske poruke](../../../translated_images/hr/system-message-framework.3a97368c92d11d68.webp)

#### 1. korak: izradite metasisemsku poruku 

Metaupit će LLM koristiti za generiranje sistemskih upita za agente koje izrađujemo. Osmislit ćemo ga kao predložak kako bismo po potrebi mogli učinkovito izraditi više agenata.

Evo primjera metasisemske poruke koju bismo dali LLM-u:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. korak: izradite osnovni upit

Sljedeći je korak izrada osnovnog upita koji opisuje AI agenta. Trebali biste navesti ulogu agenta, zadatke koje će izvršavati i sve druge njegove odgovornosti.

Evo primjera:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. korak: proslijedite osnovnu sistemsku poruku LLM-u

Sada možemo optimizirati ovu sistemsku poruku tako da metasisemsku poruku postavimo kao sistemsku poruku, a zatim dodamo svoju osnovnu sistemsku poruku.

Tako ćemo dobiti sistemsku poruku bolje osmišljenu za usmjeravanje naših AI agenata:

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

#### 4. korak: ponavljajte i poboljšavajte

Prednost ovog okvira za sistemske poruke jest to što olakšava izradu sistemskih poruka za više agenata i omogućuje njihovo poboljšavanje tijekom vremena. Rijetko ćete imati sistemsku poruku koja će odmah odgovarati svim vašim potrebama. Mogućnost uvođenja manjih izmjena i poboljšanja u osnovnu sistemsku poruku te njezina ponovna primjena u sustavu omogućuje vam usporedbu i procjenu rezultata.

## Razumijevanje prijetnji

Da biste izradili pouzdane AI agente, važno je razumjeti rizike i prijetnje kojima je vaš AI agent izložen te ih ublažiti. Pogledajmo samo neke od različitih prijetnji AI agentima i načine na koje se možete bolje planirati i pripremiti za njih.

![Razumijevanje prijetnji](../../../translated_images/hr/understanding-threats.89edeada8a97fc0f.webp)

### Zadaci i upute

**Opis:** Napadači pokušavaju promijeniti upute ili ciljeve AI agenta pomoću upita ili manipuliranjem unosima.

**Mjere ublažavanja**: Provedite provjere valjanosti i filtriranje unosa kako biste otkrili potencijalno opasne upite prije nego što ih AI agent obradi. Budući da ti napadi obično zahtijevaju čestu interakciju s agentom, ograničavanje broja poruka u razgovoru još je jedan način za sprječavanje takvih napada.

### Pristup kritičnim sustavima

**Opis**: Ako AI agent ima pristup sustavima i uslugama u kojima se pohranjuju osjetljivi podaci, napadači mogu ugroziti komunikaciju između agenta i tih usluga. To mogu biti izravni napadi ili neizravni pokušaji prikupljanja informacija o tim sustavima putem agenta.

**Mjere ublažavanja**: AI agenti trebali bi imati pristup sustavima samo kada im je potreban, kako bi se spriječili takvi napadi. Komunikacija između agenta i sustava također bi trebala biti sigurna. Uvođenje provjere autentičnosti i kontrole pristupa još je jedan način zaštite tih informacija.

### Preopterećenje resursa i usluga

**Opis:** AI agenti mogu pristupati raznim alatima i uslugama radi izvršavanja zadataka. Napadači mogu iskoristiti tu mogućnost za napad na te usluge slanjem velikog broja zahtjeva putem AI agenta, što može dovesti do kvarova sustava ili velikih troškova.

**Mjere ublažavanja:** Uvedite pravila kojima se ograničava broj zahtjeva koje AI agent može poslati usluzi. Ograničavanje broja poruka u razgovorima i zahtjeva upućenih AI agentu još je jedan način za sprječavanje takvih napada.

### Otrovanje baze znanja

**Opis:** Ova vrsta napada nije usmjerena izravno na AI agenta, već na bazu znanja i druge usluge koje će AI agent koristiti. Može uključivati oštećivanje podataka ili informacija koje će AI agent upotrijebiti za izvršavanje zadatka, što može dovesti do pristranih ili neželjenih odgovora korisniku.

**Mjere ublažavanja:** Redovito provjeravajte podatke koje će AI agent koristiti u svojim tijekovima rada. Pobrinite se da pristup tim podacima bude siguran i da ih mogu mijenjati samo pouzdane osobe kako bi se izbjegla ova vrsta napada.

### Kaskadne pogreške

**Opis:** AI agenti pristupaju raznim alatima i uslugama radi izvršavanja zadataka. Pogreške koje uzrokuju napadači mogu dovesti do kvarova u drugim sustavima s kojima je AI agent povezan, zbog čega se napad može proširiti i postati teži za otklanjanje.

**Mjere ublažavanja**: Jedan od načina da se to izbjegne jest ograničiti okruženje u kojem AI agent radi, primjerice izvršavati zadatke u Docker spremniku, kako bi se spriječili izravni napadi na sustav. Uvođenje rezervnih mehanizama i logike ponovnog pokušaja kada određeni sustavi vrate pogrešku još je jedan način za sprječavanje većih kvarova sustava.

## Čovjek u petlji

Još jedan učinkovit način izrade pouzdanih sustava s AI agentima jest pristup s čovjekom u petlji. Time se stvara tijek rada u kojem korisnici mogu davati povratne informacije agentima tijekom izvođenja. Korisnici zapravo djeluju kao agenti u sustavu s više agenata te mogu odobriti ili prekinuti postupak koji je u tijeku.

![Čovjek u petlji](../../../translated_images/hr/human-in-the-loop.5f0068a678f62f4f.webp)

Evo isječka koda koji prikazuje implementaciju ovog koncepta pomoću okvira Microsoft Agent Framework:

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

## Zaključak

Izrada pouzdanih AI agenata zahtijeva pažljivo osmišljavanje, robusne sigurnosne mjere i stalno ponavljanje. Primjenom strukturiranih sustava metauputa, razumijevanjem mogućih prijetnji i primjenom strategija za njihovo ublažavanje, razvojni programeri mogu izraditi AI agente koji su i sigurni i učinkoviti. Osim toga, pristup s čovjekom u petlji pomaže da AI agenti ostanu usklađeni s potrebama korisnika i da se rizici svedu na najmanju mjeru. Kako se umjetna inteligencija nastavlja razvijati, proaktivan pristup sigurnosti, privatnosti i etičkim pitanjima bit će ključan za izgradnju povjerenja u sustave koji se temelje na umjetnoj inteligenciji i njihovu pouzdanost.

## Primjeri koda

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): demonstracija okvira za sistemske poruke s metaupitom, korak po korak.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): kontrolne točke za odobrenje prije radnje, razvrstavanje prema razini rizika i zapisivanje u nadzorni dnevnik za pouzdane agente.

### Imate još pitanja o izradi pouzdanih AI agenata?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali na terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna umjetna inteligencija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluacija i vidljivost u Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Sigurnosne sistemske poruke</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Predložak za procjenu rizika</a>

## Prethodna lekcija

[Agentic RAG](../05-agentic-rag/README.md)

## Sljedeća lekcija

[Obrazac za planiranje dizajna](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->