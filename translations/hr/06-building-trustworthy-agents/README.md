[![Pouzdani AI agenti](../../../translated_images/hr/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

# Izgradnja pouzdanih AI agenata

## Uvod

U ovoj ćemo lekciji obraditi:

- Kako izgraditi i implementirati sigurne i učinkovite AI agente
- Važna sigurnosna pitanja pri razvoju AI agenata.
- Kako zaštititi podatke i privatnost korisnika pri razvoju AI agenata.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Prepoznati i ublažiti rizike pri izradi AI agenata.
- Uvesti sigurnosne mjere kako bi se osiguralo pravilno upravljanje podacima i pristupom.
- Izraditi AI agente koji štite privatnost podataka i pružaju kvalitetno korisničko iskustvo.

## Sigurnost

Pogledajmo najprije kako izraditi sigurne agentske aplikacije. Sigurnost znači da AI agent radi onako kako je predviđeno. Kao graditelji agentskih aplikacija, na raspolaganju su nam metode i alati kojima možemo povećati sigurnost:

### Izrada okvira za sistemsku poruku

Ako ste ikada izradili AI aplikaciju pomoću velikih jezičnih modela (LLM-ova), znate koliko je važno osmisliti robusni sistemski upit ili sistemsku poruku. Ti upiti određuju metapravila, upute i smjernice prema kojima će LLM komunicirati s korisnikom i podacima.

Za AI agente sistemski je upit još važniji jer će AI agentima trebati vrlo precizne upute za izvršavanje zadataka koje smo za njih osmislili.

Za izradu skalabilnih sistemskih upita možemo koristiti okvir za sistemske poruke koji služi za izradu jednog agenta ili više njih u našoj aplikaciji:

![Izrada okvira za sistemsku poruku](../../../translated_images/hr/system-message-framework.3a97368c92d11d68.webp)

#### 1. korak: Izrada metaprompta za sistemsku poruku 

Metaprompt će LLM koristiti za generiranje sistemskih upita za agente koje izrađujemo. Osmislit ćemo ga kao predložak kako bismo po potrebi mogli učinkovito izraditi više agenata.

Evo primjera metaprompta za sistemsku poruku koji bismo dali LLM-u:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. korak: Izrada osnovnog upita

Sljedeći je korak izrada osnovnog upita koji opisuje AI agenta. Trebali biste navesti ulogu agenta, zadatke koje će agent izvršavati i sve ostale odgovornosti agenta.

Evo primjera:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. korak: Davanje osnovne sistemske poruke LLM-u

Sada možemo optimizirati ovu sistemsku poruku tako da kao sistemsku poruku zadamo metaprompt za sistemsku poruku i našu osnovnu sistemsku poruku.

Tako ćemo dobiti sistemsku poruku koja je bolje osmišljena za usmjeravanje naših AI agenata:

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

#### 4. korak: Ponavljanje i poboljšavanje

Vrijednost ovog okvira za sistemske poruke leži u tome što olakšava skaliranje izrade sistemskih poruka za više agenata te omogućuje njihovo kontinuirano poboljšavanje. Rijetko će se dogoditi da sistemska poruka iz prve odgovara cijelom vašem slučaju upotrebe. Mogućnost unošenja malih prilagodbi i poboljšanja izmjenom osnovne sistemske poruke i njezinim ponovnim pokretanjem kroz sustav omogućit će vam usporedbu i procjenu rezultata.

## Razumijevanje prijetnji

Za izradu pouzdanih AI agenata važno je razumjeti i ublažiti rizike i prijetnje kojima je vaš AI agent izložen. Pogledajmo samo neke od različitih prijetnji AI agentima i načine na koje se možete bolje planirati i pripremiti za njih.

![Razumijevanje prijetnji](../../../translated_images/hr/understanding-threats.89edeada8a97fc0f.webp)

### Zadaci i upute

**Opis:** Napadači pokušavaju promijeniti upute ili ciljeve AI agenta pomoću prompta ili manipuliranjem ulaznim podacima.

**Mjere ublažavanja**: Provedite provjere valjanosti i filtre ulaznih podataka kako biste otkrili potencijalno opasne upite prije nego što ih AI agent obradi. Budući da ti napadi obično zahtijevaju čestu interakciju s agentom, ograničavanje broja poteza u razgovoru još je jedan način sprječavanja takvih napada.

### Pristup kritičnim sustavima

**Opis**: Ako AI agent ima pristup sustavima i uslugama u kojima se pohranjuju osjetljivi podaci, napadači mogu kompromitirati komunikaciju između agenta i tih usluga. To mogu biti izravni napadi ili neizravni pokušaji prikupljanja informacija o tim sustavima putem agenta.

**Mjere ublažavanja**: AI agenti trebali bi imati pristup sustavima samo kada je to nužno, kako bi se spriječile takve vrste napada. Komunikacija između agenta i sustava također bi trebala biti sigurna. Uvođenje provjere autentičnosti i kontrole pristupa još je jedan način zaštite tih informacija.

### Preopterećenje resursa i usluga

**Opis:** AI agenti mogu pristupati različitim alatima i uslugama radi izvršavanja zadataka. Napadači mogu iskoristiti tu mogućnost za napad na te usluge slanjem velikog broja zahtjeva putem AI agenta, što može uzrokovati kvarove sustava ili velike troškove.

**Mjere ublažavanja:** Uvedite pravila kojima se ograničava broj zahtjeva koje AI agent može poslati usluzi. Ograničavanje broja poteza u razgovoru i zahtjeva upućenih vašem AI agentu još je jedan način sprječavanja takvih napada.

### Trovanje baze znanja

**Opis:** Ova vrsta napada nije usmjerena izravno na AI agenta, već na bazu znanja i druge usluge koje će AI agent koristiti. To može uključivati oštećivanje podataka ili informacija koje će AI agent koristiti za izvršavanje zadatka, što dovodi do pristranih ili neželjenih odgovora korisniku.

**Mjere ublažavanja:** Redovito provjeravajte podatke koje će AI agent upotrebljavati u svojim tijekovima rada. Osigurajte da je pristup tim podacima siguran i da ih mogu mijenjati samo osobe od povjerenja kako biste izbjegli takvu vrstu napada.

### Lančane pogreške

**Opis:** AI agenti pristupaju raznim alatima i uslugama radi izvršavanja zadataka. Pogreške koje uzrokuju napadači mogu dovesti do kvarova u drugim sustavima s kojima je AI agent povezan, čime se napad može proširiti i postati ga teže otkloniti.

**Mjere ublažavanja**: Jedan od načina za izbjegavanje toga jest ograničiti okruženje u kojem AI agent radi, primjerice tako da zadatke izvršava u Dockerovu spremniku, čime se sprječavaju izravni napadi na sustav. Izrada rezervnih mehanizama i logike ponovnog pokušaja kada određeni sustavi vrate pogrešku još je jedan način sprječavanja većih kvarova sustava.

## Čovjek u petlji

Još jedan učinkovit način izrade pouzdanih sustava AI agenata jest primjena pristupa s čovjekom u petlji. Time se stvara tijek rada u kojem korisnici tijekom izvođenja mogu davati povratne informacije agentima. Korisnici u biti djeluju kao agenti u sustavu s više agenata tako što odobravaju ili prekidaju proces koji je u tijeku.

![Čovjek u petlji](../../../translated_images/hr/human-in-the-loop.5f0068a678f62f4f.webp)

Evo isječka koda koji prikazuje implementaciju tog koncepta pomoću okvira Microsoft Agent Framework:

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

Izrada pouzdanih AI agenata zahtijeva pažljivo osmišljavanje, robusne sigurnosne mjere i kontinuirano ponavljanje. Primjenom strukturiranih sustava metapromptova, razumijevanjem mogućih prijetnji i strategijama za njihovo ublažavanje razvojni inženjeri mogu stvoriti AI agente koji su i sigurni i učinkoviti. Uz to, pristup s čovjekom u petlji osigurava da AI agenti i dalje budu usklađeni s potrebama korisnika, a istodobno smanjuje rizike. Kako se AI nastavlja razvijati, proaktivan pristup sigurnosti, privatnosti i etičkim pitanjima bit će ključan za izgradnju povjerenja u sustave koji se temelje na AI-ju i osiguravanje njihove pouzdanosti.

## Primjeri koda

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstracija okvira za metaprompt i sistemsku poruku, korak po korak.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Pouzdani agenti uz odobrenja prije radnji, razvrstavanje rizika po razinama i zapisivanje revizijskog traga.

### Imate još pitanja o izradi pouzdanih AI agenata?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima otvorenih konzultacija i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odgovorna umjetna inteligencija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluacija i vidljivost u Microsoft Foundryju</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Sigurnosne sistemske poruke</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Predložak za procjenu rizika</a>

## Prethodna lekcija

[Agentski RAG](../05-agentic-rag/README.md)

## Sljedeća lekcija

[Obrazac dizajna planiranja](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->