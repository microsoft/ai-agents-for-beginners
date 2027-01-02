[![Dizajn višestrukih agenata](../../../translated_images/hr/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_
# Metakognicija u agentima umjetne inteligencije

## Uvod

Bilježnica za [Python](./code_samples/09-python-agent-framework.ipynb) pokreće se u projektu Foundry koristeći vašu CLI prijavu. Slijedite upute za [postavljanje tečaja](../00-course-setup/README.md#verify-your-setup); API ključ prikazan u zasebnom primjeru u nastavku nije potreban za bilježnicu.

Dobro došli na lekciju o metakogniciji u agentima umjetne inteligencije! Ovo je poglavlje namijenjeno početnicima koje zanima kako agenti umjetne inteligencije mogu promišljati o vlastitim misaonim procesima. Do kraja ove lekcije razumjet ćete ključne pojmove i raspolagat ćete praktičnim primjerima koje možete primijeniti pri dizajniranju agenata umjetne inteligencije.

## Ciljevi učenja

Nakon što završite ovu lekciju, moći ćete:

1. Razumjeti posljedice petlji zaključivanja u definicijama agenata.
2. Koristiti tehnike planiranja i procjene kako biste pomogli agentima da se sami ispravljaju.
3. Izraditi vlastite agente sposobne manipulirati kodom radi izvršavanja zadataka.

## Uvod u metakogniciju

Metakognicija se odnosi na kognitivne procese višeg reda koji uključuju razmišljanje o vlastitom razmišljanju. Za agente umjetne inteligencije to znači sposobnost procjene i prilagodbe vlastitih postupaka na temelju samosvijesti i prošlih iskustava. Metakognicija ili „razmišljanje o razmišljanju” važan je pojam u razvoju agentnih sustava umjetne inteligencije. Ona podrazumijeva da su sustavi umjetne inteligencije svjesni vlastitih unutarnjih procesa i da mogu pratiti, regulirati i prilagođavati svoje ponašanje u skladu s tim. Slično kao što mi postupamo kada procjenjujemo situaciju ili razmatramo problem. Ta samosvijest može pomoći sustavima umjetne inteligencije da donose bolje odluke, prepoznaju pogreške i s vremenom poboljšaju svoju izvedbu — što nas ponovno povezuje s Turingovim testom i raspravom o tome hoće li umjetna inteligencija preuzeti kontrolu.

U kontekstu agentnih sustava umjetne inteligencije, metakognicija može pomoći u rješavanju nekoliko izazova, kao što su:
- Transparentnost: osiguravanje da sustavi umjetne inteligencije mogu objasniti svoje zaključivanje i odluke.
- Zaključivanje: poboljšavanje sposobnosti sustava umjetne inteligencije da sintetiziraju informacije i donose dobre odluke.
- Prilagodba: omogućavanje sustavima umjetne inteligencije da se prilagode novim okruženjima i promjenjivim uvjetima.
- Percepcija: poboljšavanje točnosti sustava umjetne inteligencije pri prepoznavanju i tumačenju podataka iz okruženja.

### Što je metakognicija?

Metakognicija ili „razmišljanje o razmišljanju” kognitivni je proces višeg reda koji uključuje samosvijest i samoregulaciju vlastitih kognitivnih procesa. U području umjetne inteligencije metakognicija agentima omogućuje da procjenjuju i prilagođavaju svoje strategije i postupke, čime poboljšavaju sposobnosti rješavanja problema i donošenja odluka. Razumijevanjem metakognicije možete dizajnirati agente umjetne inteligencije koji nisu samo inteligentniji nego i prilagodljiviji i učinkovitiji. Kod prave metakognicije vidjeli biste kako umjetna inteligencija izričito promišlja o vlastitom zaključivanju.

Primjer: „Dao sam prednost jeftinijim letovima jer… Možda propuštam izravne letove, pa ću ponovno provjeriti.”
Praćenje načina ili razloga zbog kojeg je odabrala određenu rutu.
- Primjećivanje da je došlo do pogrešaka zbog pretjeranog oslanjanja na korisničke preferencije iz prošlog puta, pa mijenja strategiju donošenja odluka, a ne samo konačnu preporuku.
- Uočavanje obrazaca poput: „Kad god korisnik spomene da je nešto ‘prenapučeno’, ne bih trebao samo ukloniti određene atrakcije nego i preispitati svoju metodu odabira ‘najboljih atrakcija’ ako ih uvijek rangiram prema popularnosti.”

### Važnost metakognicije u agentima umjetne inteligencije

Metakognicija ima ključnu ulogu u dizajnu agenata umjetne inteligencije iz nekoliko razloga:

![Važnost metakognicije](../../../translated_images/hr/importance-of-metacognition.b381afe9aae352f7.webp)

- Samorefleksija: agenti mogu procijeniti vlastitu izvedbu i prepoznati područja koja treba poboljšati.
- Prilagodljivost: agenti mogu mijenjati svoje strategije na temelju prošlih iskustava i promjena u okruženju.
- Ispravljanje pogrešaka: agenti mogu samostalno otkrivati i ispravljati pogreške, što dovodi do točnijih rezultata.
- Upravljanje resursima: agenti mogu optimizirati korištenje resursa, kao što su vrijeme i računalna snaga, planiranjem i procjenom svojih postupaka.

## Komponente agenta umjetne inteligencije

Prije nego što se posvetimo metakognitivnim procesima, važno je razumjeti osnovne komponente agenta umjetne inteligencije. Agent umjetne inteligencije obično se sastoji od sljedećeg:

- Persona: osobnost i karakteristike agenta koje određuju način na koji komunicira s korisnicima.
- Alati: mogućnosti i funkcije koje agent može izvršavati.
- Vještine: znanje i stručnost koje agent posjeduje.

Te komponente zajedno čine „jedinicu stručnosti” koja može izvršavati određene zadatke.

**Primjer**:
Razmotrite putničkog agenta — uslugu koja ne samo da planira vaš odmor nego i prilagođava svoj pristup na temelju podataka u stvarnom vremenu i iskustava s prijašnjih putovanja korisnika.

### Primjer: metakognicija u usluzi putničkog agenta

Zamislite da dizajnirate uslugu putničkog agenta koja se temelji na umjetnoj inteligenciji. Taj agent, „Putnički agent”, pomaže korisnicima u planiranju odmora. Kako bi uključio metakogniciju, Putnički agent treba procjenjivati i prilagođavati svoje postupke na temelju samosvijesti i prošlih iskustava. Evo kako metakognicija može imati ulogu:

#### Trenutačni zadatak

Trenutačni je zadatak pomoći korisniku da isplanira putovanje u Pariz.

#### Koraci za izvršavanje zadatka

1. **Prikupiti korisničke preferencije**: Pitati korisnika o datumima putovanja, proračunu i interesima (npr. muzeji, gastronomija, kupovina), kao i o svim posebnim zahtjevima.
2. **Dohvatiti informacije**: Potražiti letove, smještaj, atrakcije i restorane koji odgovaraju korisnikovim preferencijama.
3. **Izraditi preporuke**: Ponuditi personalizirani plan putovanja s pojedinostima o letovima, rezervacijama hotela i predloženim aktivnostima.
4. **Prilagoditi na temelju povratnih informacija**: Zatražiti povratne informacije od korisnika o preporukama i napraviti potrebne prilagodbe.

#### Potrebni resursi

- Pristup bazama podataka za rezervaciju letova i hotela.
- Informacije o pariškim atrakcijama i restoranima.
- Podaci o povratnim informacijama korisnika iz prethodnih interakcija.

#### Iskustvo i samorefleksija

Putnički agent koristi metakogniciju za procjenu svoje izvedbe i učenje iz prošlih iskustava. Na primjer:

1. **Analiza povratnih informacija korisnika**: Putnički agent pregledava povratne informacije korisnika kako bi utvrdio koje su preporuke dobro prihvaćene, a koje nisu. U skladu s tim prilagođava buduće prijedloge.
2. **Prilagodljivost**: Ako je korisnik ranije spomenuo da ne voli mjesta s mnogo ljudi, Putnički agent ubuduće će izbjegavati preporučivati popularne turističke lokacije u vrijeme najveće posjećenosti.
3. **Ispravljanje pogrešaka**: Ako je Putnički agent pogriješio pri nekoj ranijoj rezervaciji, primjerice predložio hotel koji je bio popunjen, naučit će temeljitije provjeravati dostupnost prije davanja preporuka.

#### Praktičan primjer za razvojne programere

Evo pojednostavljenog primjera kako bi mogao izgledati kod Putničkog agenta koji uključuje metakogniciju:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Zašto je metakognicija važna

- **Samorefleksija**: Agenti mogu analizirati svoju izvedbu i prepoznati područja koja treba poboljšati.
- **Prilagodljivost**: Agenti mogu mijenjati strategije na temelju povratnih informacija i promjenjivih uvjeta.
- **Ispravljanje pogrešaka**: Agenti mogu samostalno otkrivati i ispravljati pogreške.
- **Upravljanje resursima**: Agenti mogu optimizirati korištenje resursa, kao što su vrijeme i računalna snaga.

Uključivanjem metakognicije Putnički agent može ponuditi personaliziranije i točnije preporuke za putovanja te poboljšati cjelokupno korisničko iskustvo.

---

## 2. Planiranje u agentima

Planiranje je ključna sastavnica ponašanja agenata umjetne inteligencije. Ono obuhvaća određivanje koraka potrebnih za postizanje cilja uzimajući u obzir trenutačno stanje, resurse i moguće prepreke.

### Elementi planiranja

- **Trenutačni zadatak**: Jasno definirajte zadatak.
- **Koraci za izvršavanje zadatka**: Podijelite zadatak na korake kojima se može upravljati.
- **Potrebni resursi**: Odredite potrebne resurse.
- **Iskustvo**: Iskoristite prošla iskustva kao temelj za planiranje.

**Primjer**:
Evo koraka koje Putnički agent treba poduzeti kako bi korisniku učinkovito pomogao isplanirati putovanje:

### Koraci za Putničkog agenta

1. **Prikupiti korisničke preferencije**
   - Zatražiti od korisnika pojedinosti o datumima putovanja, proračunu, interesima i svim posebnim zahtjevima.
   - Primjeri: „Kada planirate putovati?” „Koliki vam je proračun?” „U kojim aktivnostima uživate na odmoru?”

2. **Dohvatiti informacije**
   - Potražiti relevantne mogućnosti putovanja na temelju korisnikovih preferencija.
   - **Letovi**: Potražiti dostupne letove koji odgovaraju korisnikovu proračunu i željenim datumima putovanja.
   - **Smještaj**: Pronaći hotele ili nekretnine za najam koje odgovaraju korisnikovim preferencijama u pogledu lokacije, cijene i sadržaja.
   - **Atrakcije i restorani**: Pronaći popularne atrakcije, aktivnosti i mogućnosti objedovanja koje odgovaraju interesima korisnika.

3. **Izraditi preporuke**
   - Prikupiti dohvaćene informacije u personalizirani plan putovanja.
   - Navesti pojedinosti poput mogućnosti letova, rezervacija hotela i predloženih aktivnosti te prilagoditi preporuke korisnikovim preferencijama.

4. **Predstaviti plan putovanja korisniku**
   - Podijeliti predloženi plan putovanja s korisnikom kako bi ga pregledao.
   - Primjer: „Evo predloženog plana putovanja u Pariz. Uključuje pojedinosti o letovima, rezervacije hotela te popis preporučenih aktivnosti i restorana. Recite mi što mislite!"

5. **Prikupiti povratne informacije**
   - Zatražiti od korisnika povratne informacije o predloženom planu putovanja.
   - Primjeri: „Odgovaraju li vam mogućnosti letova?” „Odgovara li vam hotel?” „Želite li dodati ili ukloniti neke aktivnosti?”

6. **Prilagoditi na temelju povratnih informacija**
   - Izmijeniti plan putovanja na temelju korisnikovih povratnih informacija.
   - Napraviti potrebne izmjene preporuka za letove, smještaj i aktivnosti kako bi bolje odgovarale korisnikovim preferencijama.

7. **Završna potvrda**
   - Predstaviti ažurirani plan putovanja korisniku radi završne potvrde.
   - Primjer: „Napravio sam prilagodbe na temelju vaših povratnih informacija. Evo ažuriranog plana putovanja. Odgovara li vam sve?”

8. **Rezervirati i potvrditi**
   - Nakon što korisnik odobri plan putovanja, nastaviti s rezervacijom letova, smještaja i svih unaprijed planiranih aktivnosti.
   - Poslati korisniku pojedinosti o potvrdi.

9. **Pružati kontinuiranu podršku**
   - Ostati na raspolaganju kako biste korisniku pomogli sa svim izmjenama ili dodatnim zahtjevima prije putovanja i tijekom njega.
   - Primjer: „Ako vam tijekom putovanja zatreba dodatna pomoć, slobodno mi se obratite u bilo kojem trenutku!"

### Primjer interakcije

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Korektivni RAG sustav

Najprije ćemo razumjeti razliku između RAG alata i unaprijed učitanog konteksta

![RAG nasuprot učitavanju konteksta](../../../translated_images/hr/rag-vs-context.9eae588520c00921.webp)

### Generiranje potpomognuto dohvatom (RAG)

RAG kombinira sustav za dohvat s generativnim modelom. Kada se postavi upit, sustav za dohvat dohvaća relevantne dokumente ili podatke iz vanjskog izvora, a te se informacije koriste za proširenje ulaznih podataka generativnog modela. To modelu pomaže da generira točnije odgovore koji su relevantniji za kontekst.

U RAG sustavu agent dohvaća relevantne informacije iz baze znanja i koristi ih za generiranje prikladnih odgovora ili postupaka.

### Korektivni RAG pristup

Korektivni RAG pristup usredotočen je na primjenu RAG tehnika za ispravljanje pogrešaka i poboljšavanje točnosti agenata umjetne inteligencije. To uključuje:

1. **Tehnika zadavanja upita**: Korištenje posebnih upita koji usmjeravaju agenta pri dohvaćanju relevantnih informacija.
2. **Alat**: Primjena algoritama i mehanizama koji agentu omogućuju procjenu relevantnosti dohvaćenih informacija i generiranje točnih odgovora.
3. **Procjena**: Kontinuirana procjena izvedbe agenta i uvođenje prilagodbi radi poboljšanja njegove točnosti i učinkovitosti.

#### Primjer: korektivni RAG u agentu za pretraživanje

Razmotrite agenta za pretraživanje koji dohvaća informacije s weba kako bi odgovarao na korisničke upite. Korektivni RAG pristup mogao bi uključivati sljedeće:

1. **Tehnika zadavanja upita**: Oblikovanje upita za pretraživanje na temelju korisnikova unosa.
2. **Alat**: Korištenje algoritama za obradu prirodnog jezika i strojnog učenja za rangiranje i filtriranje rezultata pretraživanja.
3. **Procjena**: Analiza povratnih informacija korisnika radi prepoznavanja i ispravljanja netočnosti u dohvaćenim informacijama.

### Korektivni RAG u Putničkom agentu

Korektivni RAG (Generiranje potpomognuto dohvatom) poboljšava sposobnost umjetne inteligencije da dohvaća i generira informacije te pritom ispravlja netočnosti. Pogledajmo kako Putnički agent može koristiti korektivni RAG pristup za davanje točnijih i relevantnijih preporuka za putovanja.

To uključuje:

- **Tehnika zadavanja upita:** Korištenje posebnih upita koji usmjeravaju agenta pri dohvaćanju relevantnih informacija.
- **Alat:** Primjena algoritama i mehanizama koji agentu omogućuju procjenu relevantnosti dohvaćenih informacija i generiranje točnih odgovora.
- **Procjena:** Kontinuirana procjena izvedbe agenta i uvođenje prilagodbi radi poboljšanja njegove točnosti i učinkovitosti.

#### Koraci za uvođenje korektivnog RAG-a u Putničkog agenta

1. **Početna interakcija s korisnikom**
   - Putnički agent prikuplja početne preferencije korisnika, kao što su odredište, datumi putovanja, proračun i interesi.
   - Primjer:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Dohvat informacija**
   - Putnički agent dohvaća informacije o letovima, smještaju, atrakcijama i restoranima na temelju korisnikovih preferencija.
   - Primjer:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Izrada početnih preporuka**
   - Putnički agent koristi dohvaćene informacije za izradu personaliziranog plana putovanja.
   - Primjer:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Prikupljanje povratnih informacija korisnika**
   - Putnički agent traži od korisnika povratne informacije o početnim preporukama.
   - Primjer:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korektivni RAG proces**
   - **Tehnika zadavanja upita**: Putnički agent oblikuje nove upite za pretraživanje na temelju povratnih informacija korisnika.
     - Primjer:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Alat**: Putnički agent koristi algoritme za rangiranje i filtriranje novih rezultata pretraživanja, pri čemu naglašava njihovu relevantnost na temelju povratnih informacija korisnika.
     - Primjer:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Procjena**: Putnički agent kontinuirano procjenjuje relevantnost i točnost svojih preporuka analizirajući povratne informacije korisnika i uvodeći potrebne prilagodbe.
     - Primjer:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktičan primjer

Evo pojednostavljenog primjera koda na Pythonu koji uključuje korektivni RAG pristup u Putničkom agentu:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Unaprijedno učitavanje konteksta

Unaprijedno učitavanje konteksta podrazumijeva učitavanje relevantnog konteksta ili pozadinskih informacija u model prije obrade upita. To znači da model od samog početka ima pristup tim informacijama, što mu može pomoći da generira informiranije odgovore bez potrebe za dohvaćanjem dodatnih podataka tijekom postupka.

Evo pojednostavljenog primjera kako bi moglo izgledati unaprijedno učitavanje konteksta za aplikaciju putničke agencije napisanu u Pythonu:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Objašnjenje

1. **Inicijalizacija (`__init__` metoda)**: Klasa `TravelAgent` unaprijed učitava rječnik s informacijama o popularnim odredištima kao što su Pariz, Tokio, New York i Sydney. Taj rječnik sadrži pojedinosti poput države, valute, jezika i glavnih atrakcija za svako odredište.

2. **Dohvaćanje informacija (`get_destination_info` metoda)**: Kada korisnik postavi upit o određenom odredištu, `get_destination_info` metoda dohvaća relevantne informacije iz unaprijed učitanog kontekstnog rječnika.

Unaprijednim učitavanjem konteksta aplikacija putničke agencije može brzo odgovoriti na korisničke upite, a da te informacije ne mora dohvaćati iz vanjskog izvora u stvarnom vremenu. Tako aplikacija postaje učinkovitija i responzivnija.

### Postavljanje temelja plana s ciljem prije iteriranja

Postavljanje temelja plana s ciljem podrazumijeva započinjanje s jasnim zadatkom ili željenim ishodom. Unaprijed definirani cilj modelu može poslužiti kao smjernica tijekom cijelog iterativnog postupka. Time se osigurava da ga svaka iteracija približava željenom ishodu, pa postupak postaje učinkovitiji i usmjereniji.

Evo primjera kako biste mogli postaviti temelje plana putovanja s ciljem prije iteriranja za putničku agenciju u Pythonu:

### Scenarij

Putnička agencija želi isplanirati prilagođeni odmor za klijenta. Cilj je izraditi plan putovanja kojim će se maksimalno povećati zadovoljstvo klijenta, uzimajući u obzir njegove želje i proračun.

### Koraci

1. Definirajte želje i proračun klijenta.
2. Postavite temelje početnog plana na temelju tih želja.
3. Ponavljajte postupak kako biste doradili plan i povećali zadovoljstvo klijenta.

#### Python kod

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Objašnjenje koda

1. **Inicijalizacija (`__init__` metoda)**: Klasa `TravelAgent` inicijalizira se popisom mogućih odredišta, od kojih svako ima atribute kao što su naziv, cijena i vrsta aktivnosti.

2. **Postavljanje temelja plana (`bootstrap_plan` metoda)**: Ova metoda izrađuje početni plan putovanja na temelju želja i proračuna klijenta. Prolazi kroz popis odredišta i dodaje ih u plan ako odgovaraju željama klijenta i uklapaju se u njegov proračun.

3. **Usklađivanje sa željama (`match_preferences` metoda)**: Ova metoda provjerava odgovara li odredište željama klijenta.

4. **Iteriranje plana (`iterate_plan` metoda)**: Ova metoda dorađuje početni plan pokušavajući zamijeniti svako odredište u planu boljim izborom, uzimajući u obzir želje i proračunska ograničenja klijenta.

5. **Izračun troška (`calculate_cost` metoda)**: Ova metoda izračunava ukupni trošak trenutačnog plana, uključujući moguće novo odredište.

#### Primjer upotrebe

- **Početni plan**: Putnička agencija izrađuje početni plan na temelju želje klijenta za razgledavanjem znamenitosti i proračuna od $2000.
- **Dorađeni plan**: Putnička agencija iterativno dorađuje plan kako bi ga uskladila sa željama i proračunom klijenta.

Postavljanjem temelja plana s jasnim ciljem (npr. maksimalnim povećanjem zadovoljstva klijenta) i iterativnim dorađivanjem plana, putnička agencija može izraditi prilagođeni i optimizirani plan putovanja za klijenta. Tako se od početka osigurava usklađenost plana sa željama i proračunom klijenta, a svaka ga iteracija dodatno poboljšava.

### Iskorištavanje LLM-a za ponovno rangiranje i bodovanje

Veliki jezični modeli (LLM-ovi) mogu se upotrebljavati za ponovno rangiranje i bodovanje procjenom relevantnosti i kvalitete dohvaćenih dokumenata ili generiranih odgovora. Evo kako to funkcionira:

**Dohvaćanje:** Početni korak dohvaćanja pronalazi skup dokumenata ili odgovora kandidata na temelju upita.

**Ponovno rangiranje:** LLM procjenjuje te kandidate i ponovno ih rangira prema relevantnosti i kvaliteti. Tim se korakom osigurava da se najrelevantnije i najkvalitetnije informacije prikažu prve.

**Bodovanje:** LLM dodjeljuje bodove svakom kandidatu, odražavajući njegovu relevantnost i kvalitetu. To pomaže pri odabiru najboljeg odgovora ili dokumenta za korisnika.

Upotrebom LLM-ova za ponovno rangiranje i bodovanje sustav može pružiti točnije i kontekstualno relevantnije informacije te poboljšati cjelokupno korisničko iskustvo.

Evo primjera kako bi putnička agencija mogla upotrijebiti veliki jezični model (LLM) za ponovno rangiranje i bodovanje odredišta za putovanja na temelju korisničkih želja u Pythonu:

#### Scenarij – Putovanje prema željama

Putnička agencija želi klijentu preporučiti najbolja odredišta za putovanje na temelju njegovih želja. LLM će pomoći u ponovnom rangiranju i bodovanju odredišta kako bi se prikazale najrelevantnije mogućnosti.

#### Koraci:

1. Prikupite želje korisnika.
2. Dohvatite popis mogućih odredišta za putovanje.
3. Upotrijebite LLM za ponovno rangiranje i bodovanje odredišta na temelju želja korisnika.

Evo kako možete ažurirati prethodni primjer i upotrijebiti Azure OpenAI Services:

#### Preduvjeti

1. Potrebna vam je pretplata na Azure.
2. Stvorite resurs Azure OpenAI i pribavite API ključ.

#### Primjer Python koda

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Objašnjenje koda – Preference Booker

1. **Inicijalizacija**: Klasa `TravelAgent` inicijalizira se popisom mogućih odredišta za putovanje, od kojih svako ima atribute kao što su naziv i opis.

2. **Dobivanje preporuka (`get_recommendations` metoda)**: Ova metoda generira upit za uslugu Azure OpenAI na temelju korisničkih želja i šalje HTTP POST zahtjev API-ju Azure OpenAI kako bi dobila ponovno rangirana odredišta s dodijeljenim bodovima.

3. **Generiranje upita (`generate_prompt` metoda)**: Ova metoda sastavlja upit za Azure OpenAI, uključujući korisničke želje i popis odredišta. Upit usmjerava model da ponovno rangira i boduje odredišta na temelju navedenih želja.

4. **Poziv API-ja**: Biblioteka `requests` upotrebljava se za slanje HTTP POST zahtjeva krajnjoj točki API-ja Azure OpenAI. Odgovor sadrži ponovno rangirana odredišta s dodijeljenim bodovima.

5. **Primjer upotrebe**: Putnička agencija prikuplja želje korisnika (npr. zanimanje za razgledavanje znamenitosti i raznolike kulture) te upotrebljava uslugu Azure OpenAI za dobivanje ponovno rangiranih preporuka odredišta za putovanja s dodijeljenim bodovima.

Svakako zamijenite `your_azure_openai_api_key` svojim stvarnim API ključem za Azure OpenAI i `https://your-endpoint.com/...` stvarnim URL-om krajnje točke implementacije Azure OpenAI.

Upotrebom LLM-a za ponovno rangiranje i bodovanje putnička agencija može klijentima ponuditi personaliziranije i relevantnije preporuke za putovanja te poboljšati njihovo cjelokupno iskustvo.

### RAG: tehnika oblikovanja upita ili alat

Generiranje prošireno dohvaćanjem (RAG) može biti i tehnika oblikovanja upita i alat u razvoju agenata umjetne inteligencije. Razumijevanje razlike između tih dviju uloga može vam pomoći da učinkovitije primijenite RAG u svojim projektima.

#### RAG kao tehnika oblikovanja upita

**Što je to?**

- Kao tehnika oblikovanja upita, RAG podrazumijeva sastavljanje određenih upita ili promptova kojima se usmjerava dohvaćanje relevantnih informacija iz velikog korpusa ili baze podataka. Te se informacije zatim upotrebljavaju za generiranje odgovora ili izvođenje radnji.

**Kako funkcionira:**

1. **Sastavljanje promptova**: Izradite dobro strukturirane promptove ili upite na temelju zadatka ili korisnikova unosa.
2. **Dohvaćanje informacija**: Upotrijebite promptove za pretraživanje relevantnih podataka u postojećoj bazi znanja ili skupu podataka.
3. **Generiranje odgovora**: Kombinirajte dohvaćene informacije s generativnim modelima umjetne inteligencije kako biste sastavili cjelovit i smislen odgovor.

**Primjer za putničku agenciju**:

- Korisnički unos: „Želim posjetiti muzeje u Parizu.”
- Prompt: „Pronađi najbolje muzeje u Parizu.”
- Dohvaćene informacije: pojedinosti o muzeju Louvre, Musée d'Orsay itd.
- Generirani odgovor: „Evo nekih od najboljih muzeja u Parizu: muzej Louvre, Musée d'Orsay i Centre Pompidou.”

#### RAG kao alat

**Što je to?**

- Kao alat, RAG je integrirani sustav koji automatizira dohvaćanje i generiranje, što programerima olakšava implementaciju složenih funkcionalnosti umjetne inteligencije bez ručnog sastavljanja promptova za svaki upit.

**Kako funkcionira:**

1. **Integracija**: Ugradite RAG u arhitekturu agenta umjetne inteligencije kako bi automatski obavljao zadatke dohvaćanja i generiranja.
2. **Automatizacija**: Alat upravlja cijelim postupkom, od primanja korisničkog unosa do generiranja konačnog odgovora, bez potrebe za izričitim promptovima za svaki korak.
3. **Učinkovitost**: Poboljšava rad agenta pojednostavnjivanjem postupka dohvaćanja i generiranja, što omogućuje brže i točnije odgovore.

**Primjer za putničku agenciju**:

- Korisnički unos: „Želim posjetiti muzeje u Parizu.”
- Alat RAG: automatski dohvaća informacije o muzejima i generira odgovor.
- Generirani odgovor: „Evo nekih od najboljih muzeja u Parizu: muzej Louvre, Musée d'Orsay i Centre Pompidou.”

### Usporedba

| Aspekt                 | Tehnika oblikovanja upita                                        | Alat                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ručno u odnosu na automatsko**| Ručno sastavljanje promptova za svaki upit.               | Automatizirani postupak dohvaćanja i generiranja.       |
| **Kontrola**            | Omogućuje veću kontrolu nad postupkom dohvaćanja.             | Pojednostavnjuje i automatizira dohvaćanje i generiranje.|
| **Fleksibilnost**        | Omogućuje prilagođavanje promptova posebnim potrebama.      | Učinkovitije za implementacije velikih razmjera.       |
| **Složenost**         | Potrebno je sastavljati i prilagođavati promptove.                  | Lakše se integrira u arhitekturu agenta umjetne inteligencije. |

### Praktični primjeri

**Primjer tehnike oblikovanja upita:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Primjer alata:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Procjena relevantnosti

Procjena relevantnosti ključan je aspekt rada agenta umjetne inteligencije. Njome se osigurava da informacije koje agent dohvaća i generira budu prikladne, točne i korisne korisniku. Pogledajmo kako procijeniti relevantnost u agentima umjetne inteligencije, uključujući praktične primjere i tehnike.

#### Ključni pojmovi pri procjeni relevantnosti

1. **Svijest o kontekstu**:
   - Agent mora razumjeti kontekst korisnikova upita kako bi dohvaćao i generirao relevantne informacije.
   - Primjer: Ako korisnik zatraži „najbolje restorane u Parizu”, agent bi trebao uzeti u obzir njegove želje, primjerice vrstu kuhinje i proračun.

2. **Točnost**:
   - Informacije koje agent pruža trebale bi biti činjenično točne i ažurne.
   - Primjer: Preporučivanje trenutačno otvorenih restorana s dobrim recenzijama umjesto zastarjelih ili zatvorenih lokala.

3. **Namjera korisnika**:
   - Agent bi trebao zaključiti koja se namjera korisnika krije iza upita kako bi pružio najrelevantnije informacije.
   - Primjer: Ako korisnik zatraži „povoljne hotele”, agent bi trebao dati prednost cjenovno pristupačnim mogućnostima.

4. **Povratna sprega**:
   - Neprestano prikupljanje i analiziranje povratnih informacija korisnika pomaže agentu da poboljša postupak procjene relevantnosti.
   - Primjer: Uključivanje korisničkih ocjena i povratnih informacija o prethodnim preporukama radi poboljšanja budućih odgovora.

#### Praktične tehnike za procjenu relevantnosti

1. **Bodovanje relevantnosti**:
   - Dodijelite bod relevantnosti svakoj dohvaćenoj stavci na temelju toga koliko odgovara korisnikovu upitu i željama.
   - Primjer:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtriranje i rangiranje**:
   - Uklonite nerelevantne stavke, a preostale rangirajte prema njihovim bodovima relevantnosti.
   - Primjer:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Obrada prirodnog jezika (NLP)**:
   - Upotrijebite tehnike NLP-a za razumijevanje korisnikova upita i dohvaćanje relevantnih informacija.
   - Primjer:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Uključivanje povratnih informacija korisnika**:
   - Prikupite povratne informacije korisnika o pruženim preporukama i upotrijebite ih za prilagodbu budućih procjena relevantnosti.
   - Primjer:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Primjer: Procjena relevantnosti u putničkoj agenciji

Evo praktičnog primjera kako Putnička agencija može procijeniti relevantnost preporuka za putovanja:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Pretraživanje prema namjeri

Pretraživanje prema namjeri podrazumijeva razumijevanje i tumačenje temeljnog razloga ili cilja korisnikova upita kako bi se dohvatili i generirali najrelevantniji i najkorisniji podaci. Taj pristup nadilazi jednostavno podudaranje ključnih riječi i usredotočuje se na razumijevanje stvarnih potreba i konteksta korisnika.

#### Ključni pojmovi pri pretraživanju prema namjeri

1. **Razumijevanje namjere korisnika**:
   - Namjera korisnika može se svrstati u tri glavne vrste: informativnu, navigacijsku i transakcijsku.
     - **Informativna namjera**: Korisnik traži informacije o nekoj temi (npr. „Koji su najbolji muzeji u Parizu?”).
     - **Navigacijska namjera**: Korisnik želi otići na određenu web-stranicu ili stranicu (npr. „Službena web-stranica muzeja Louvre”).
     - **Transakcijska namjera**: Korisnik želi obaviti transakciju, primjerice rezervirati let ili nešto kupiti (npr. „Rezerviraj let za Pariz”).

2. **Svijest o kontekstu**:
   - Analiza konteksta korisnikova upita pomaže u točnom prepoznavanju njegove namjere. To uključuje uzimanje u obzir prethodnih interakcija, korisničkih želja i pojedinosti trenutačnog upita.

3. **Obrada prirodnog jezika (NLP)**:
   - Tehnike NLP-a upotrebljavaju se za razumijevanje i tumačenje upita koje korisnici izražavaju prirodnim jezikom. To obuhvaća zadatke kao što su prepoznavanje entiteta, analiza sentimenta i raščlamba upita.

4. **Personalizacija**:
   - Personaliziranje rezultata pretraživanja na temelju povijesti, želja i povratnih informacija korisnika povećava relevantnost dohvaćenih informacija.

#### Praktični primjer: Pretraživanje prema namjeri u putničkoj agenciji

Uzmimo Putničku agenciju kao primjer kako bismo vidjeli kako se može implementirati pretraživanje prema namjeri.

1. **Prikupljanje korisničkih preferencija**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Razumijevanje korisničke namjere**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Svijest o kontekstu**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Pretraživanje i personalizacija rezultata**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Primjer upotrebe**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Generiranje koda kao alat

Agenti za generiranje koda upotrebljavaju modele umjetne inteligencije za pisanje i izvršavanje koda, rješavanje složenih problema i automatizaciju zadataka.

### Agenti za generiranje koda

Agenti za generiranje koda upotrebljavaju generativne modele umjetne inteligencije za pisanje i izvršavanje koda. Ti agenti mogu rješavati složene probleme, automatizirati zadatke i pružati vrijedne uvide generiranjem i pokretanjem koda na raznim programskim jezicima.

#### Praktične primjene

1. **Automatsko generiranje koda**: Generirajte isječke koda za određene zadatke, kao što su analiza podataka, web-scraping ili strojno učenje.
2. **SQL kao RAG**: Upotrijebite SQL upite za dohvaćanje i obradu podataka iz baza podataka.
3. **Rješavanje problema**: Izradite i izvršite kod za rješavanje određenih problema, primjerice za optimizaciju algoritama ili analizu podataka.

#### Primjer: agent za generiranje koda za analizu podataka

Zamislite da dizajnirate agenta za generiranje koda. Evo kako bi mogao funkcionirati:

1. **Zadatak**: Analizirati skup podataka kako bi se prepoznali trendovi i obrasci.
2. **Koraci**:
   - Učitajte skup podataka u alat za analizu podataka.
   - Generirajte SQL upite za filtriranje i agregiranje podataka.
   - Izvršite upite i dohvatite rezultate.
   - Upotrijebite rezultate za izradu vizualizacija i dobivanje uvida.
3. **Potrebni resursi**: Pristup skupu podataka, alatima za analizu podataka i mogućnostima SQL-a.
4. **Iskustvo**: Upotrijebite rezultate prethodnih analiza kako biste poboljšali točnost i relevantnost budućih analiza.

### Primjer: agent za generiranje koda za putovanja

U ovom ćemo primjeru osmisliti agenta za generiranje koda, agenta za putovanja, koji korisnicima pomaže u planiranju putovanja generiranjem i izvršavanjem koda. Taj agent može obavljati zadatke kao što su dohvaćanje mogućnosti putovanja, filtriranje rezultata i sastavljanje plana puta uz pomoć generativne umjetne inteligencije.

#### Pregled agenta za generiranje koda

1. **Prikupljanje korisničkih preferencija**: Prikuplja korisničke podatke kao što su odredište, datumi putovanja, proračun i interesi.
2. **Generiranje koda za dohvaćanje podataka**: Generira isječke koda za dohvaćanje podataka o letovima, hotelima i atrakcijama.
3. **Izvršavanje generiranog koda**: Pokreće generirani kod za dohvaćanje informacija u stvarnom vremenu.
4. **Izrada plana puta**: Prikupljene podatke objedinjuje u personalizirani plan putovanja.
5. **Prilagodba na temelju povratnih informacija**: Prima povratne informacije korisnika i po potrebi ponovno generira kod kako bi doradio rezultate.

#### Provedba korak po korak

1. **Prikupljanje korisničkih preferencija**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generiranje koda za dohvaćanje podataka**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Izvršavanje generiranog koda**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Izrada plana puta**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Prilagodba na temelju povratnih informacija**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Iskorištavanje svijesti o okruženju i zaključivanja

Uzimanje u obzir sheme tablice može doista poboljšati proces generiranja upita iskorištavanjem svijesti o okruženju i zaključivanja.

Evo primjera kako se to može napraviti:

1. **Razumijevanje sheme**: Sustav će razumjeti shemu tablice i upotrijebiti te informacije za utemeljenje generiranja upita.
2. **Prilagodba na temelju povratnih informacija**: Sustav će prilagoditi korisničke preferencije na temelju povratnih informacija i zaključiti koja polja u shemi treba ažurirati.
3. **Generiranje i izvršavanje upita**: Sustav će generirati i izvršavati upite za dohvaćanje ažuriranih podataka o letovima i hotelima na temelju novih preferencija.

Evo ažuriranog primjera koda na Pythonu koji obuhvaća te koncepte:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Objašnjenje – rezervacija na temelju povratnih informacija

1. **Svijest o shemi**: Rječnik `schema` definira kako treba prilagoditi preferencije na temelju povratnih informacija. Sadrži polja kao što su `favorites` i `avoid`, s odgovarajućim prilagodbama.
2. **Prilagodba preferencija (`adjust_based_on_feedback` metoda)**: Ova metoda prilagođava preferencije na temelju korisničkih povratnih informacija i sheme.
3. **Prilagodbe na temelju okruženja (`adjust_based_on_environment` metoda)**: Ova metoda prilagođava promjene na temelju sheme i povratnih informacija.
4. **Generiranje i izvršavanje upita**: Sustav generira kod za dohvaćanje ažuriranih podataka o letovima i hotelima na temelju prilagođenih preferencija te simulira izvršavanje tih upita.
5. **Izrada plana puta**: Sustav izrađuje ažurirani plan puta na temelju novih podataka o letovima, hotelima i atrakcijama.

Tako sustav, koji je svjestan okruženja i zaključuje na temelju sheme, može generirati točnije i relevantnije upite, što dovodi do boljih preporuka za putovanja i personaliziranijeg korisničkog iskustva.

### Upotreba SQL-a kao generiranja s proširenim dohvaćanjem (RAG) tehnika

SQL (strukturirani jezik upita) moćan je alat za rad s bazama podataka. Kada se upotrebljava kao dio pristupa generiranja s proširenim dohvaćanjem (RAG) SQL može dohvatiti relevantne podatke iz baza podataka kako bi pružio kontekst za odgovore ili radnje agenata umjetne inteligencije i pomogao u njihovu generiranju. Pogledajmo kako se SQL može upotrebljavati kao tehnika RAG-a u kontekstu agenta za putovanja.

#### Ključni pojmovi

1. **Rad s bazama podataka**:
   - SQL se upotrebljava za postavljanje upita bazama podataka, dohvaćanje relevantnih informacija i obradu podataka.
   - Primjer: dohvaćanje podataka o letovima, hotelima i atrakcijama iz baze podataka o putovanjima.

2. **Integracija s RAG-om**:
   - SQL upiti generiraju se na temelju korisničkog unosa i preferencija.
   - Dohvaćeni se podaci zatim upotrebljavaju za generiranje personaliziranih preporuka ili radnji.

3. **Dinamičko generiranje upita**:
   - Agent umjetne inteligencije generira dinamičke SQL upite na temelju konteksta i potreba korisnika.
   - Primjer: prilagodba SQL upita za filtriranje rezultata prema proračunu, datumima i interesima.

#### Primjene

- **Automatsko generiranje koda**: Generirajte isječke koda za određene zadatke.
- **SQL kao RAG**: Upotrijebite SQL upite za obradu podataka.
- **Rješavanje problema**: Izradite i izvršite kod za rješavanje problema.

**Primjer**:
Agent za analizu podataka:

1. **Zadatak**: Analizirati skup podataka kako bi se pronašli trendovi.
2. **Koraci**:
   - Učitajte skup podataka.
   - Generirajte SQL upite za filtriranje podataka.
   - Izvršite upite i dohvatite rezultate.
   - Izradite vizualizacije i dobijte uvide.
3. **Resursi**: Pristup skupu podataka, mogućnosti SQL-a.
4. **Iskustvo**: Upotrijebite prethodne rezultate za poboljšanje budućih analiza.

#### Praktični primjer: upotreba SQL-a u agentu za putovanja

1. **Prikupljanje korisničkih preferencija**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generiranje SQL upita**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Izvršavanje SQL upita**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Generiranje preporuka**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Primjeri SQL upita

1. **Upit za letove**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Upit za hotele**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Upit za atrakcije**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Iskorištavanjem SQL-a kao dijela tehnike generiranja s proširenim dohvaćanjem (RAG) agenti umjetne inteligencije poput agenta za putovanja mogu dinamički dohvaćati i upotrebljavati relevantne podatke kako bi pružili točne i personalizirane preporuke.

### Primjer metakognicije

Kako bismo prikazali implementaciju metakognicije, izradimo jednostavnog agenta koji *promišlja o svojem procesu donošenja odluka* dok rješava problem. U ovom ćemo primjeru izraditi sustav u kojem agent pokušava odabrati optimalan hotel, a zatim procjenjuje vlastito zaključivanje i prilagođava strategiju kada pogriješi ili donese neoptimalne odluke.

To ćemo simulirati jednostavnim primjerom u kojem agent odabire hotele na temelju kombinacije cijene i kvalitete, ali pritom „promišlja” o svojim odlukama i prilagođava se u skladu s tim.

#### Kako ovo prikazuje metakogniciju:

1. **Početna odluka**: Agent će odabrati najjeftiniji hotel, ne uzimajući u obzir utjecaj na kvalitetu.
2. **Promišljanje i procjena**: Nakon početnog odabira agent će na temelju korisničkih povratnih informacija provjeriti je li hotel „loš” izbor. Ako utvrdi da je kvaliteta hotela bila preniska, preispitat će svoje zaključivanje.
3. **Prilagodba strategije**: Agent prilagođava strategiju na temelju promišljanja te prelazi s odabira „najjeftinijeg” na „highest_quality”, čime poboljšava svoj proces donošenja odluka u budućim iteracijama.

Evo primjera:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Metakognitivne sposobnosti agenata

Ključno je to što agent može:
- procijeniti svoje prethodne odabire i proces donošenja odluka.
- Prilagoditi strategiju na temelju tog promišljanja, odnosno primijeniti metakogniciju.

Ovo je jednostavan oblik metakognicije u kojem sustav može prilagoditi svoj proces zaključivanja na temelju internih povratnih informacija.

### Zaključak

Metakognicija je moćan alat koji može znatno unaprijediti mogućnosti agenata umjetne inteligencije. Uključivanjem metakognitivnih procesa možete osmisliti inteligentnije, prilagodljivije i učinkovitije agente. Istražite dodatne resurse kako biste saznali više o fascinantnom svijetu metakognicije u agentima umjetne inteligencije.

### Imate još pitanja o obrascu dizajna metakognicije?

Pridružite se [Discord poslužitelju Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, prisustvovali terminima za konzultacije i dobili odgovore na pitanja o agentima umjetne inteligencije.

## Prethodna lekcija

[Obrazac dizajna više agenata](../08-multi-agent/README.md)

## Sljedeća lekcija

[Agenti umjetne inteligencije u produkciji](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->