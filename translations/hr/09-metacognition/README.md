[![Dizajn više agenata](../../../translated_images/hr/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_
# Metakognicija u agentima umjetne inteligencije

## Uvod

[Pythonova bilježnica](./code_samples/09-python-agent-framework.ipynb) pokreće se u projektu Foundry pomoću prijave putem CLI-ja. Slijedite [upute za postavljanje tečaja](../00-course-setup/README.md#verify-your-setup); API ključ prikazan u zasebnom primjeru u nastavku nije potreban za bilježnicu.

Dobro došli na lekciju o metakogniciji u agentima umjetne inteligencije! Ovo je poglavlje namijenjeno početnicima koje zanima kako agenti umjetne inteligencije mogu razmišljati o vlastitim procesima razmišljanja. Do kraja ove lekcije razumjet ćete ključne pojmove i imat ćete praktične primjere za primjenu metakognicije u dizajnu agenata umjetne inteligencije.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

1. Razumjeti implikacije petlji zaključivanja u definicijama agenata.
2. Upotrebljavati tehnike planiranja i evaluacije kako biste pomogli agentima koji se samostalno ispravljaju.
3. Izraditi vlastite agente koji mogu manipulirati kodom radi izvršavanja zadataka.

## Uvod u metakogniciju

Metakognicija se odnosi na kognitivne procese višeg reda koji uključuju razmišljanje o vlastitom razmišljanju. Za agente umjetne inteligencije to znači da mogu procjenjivati i prilagođavati svoje postupke na temelju samosvijesti i prethodnih iskustava. Metakognicija, odnosno „razmišljanje o razmišljanju”, važan je pojam u razvoju agentnih sustava umjetne inteligencije. Podrazumijeva da sustavi umjetne inteligencije budu svjesni vlastitih unutarnjih procesa te da mogu nadzirati, regulirati i prilagođavati svoje ponašanje u skladu s tim. Slično kao što i mi postupamo kad procijenimo atmosferu u prostoriji ili promotrimo neki problem. Ta samosvijest može pomoći sustavima umjetne inteligencije da donose bolje odluke, prepoznaju pogreške i s vremenom poboljšaju svoju izvedbu – što nas ponovno povezuje s Turingovim testom i raspravom o tome hoće li umjetna inteligencija preuzeti kontrolu.

U kontekstu agentnih sustava umjetne inteligencije metakognicija može pomoći u rješavanju nekoliko izazova, kao što su:
- Transparentnost: osiguravanje da sustavi umjetne inteligencije mogu objasniti svoje zaključivanje i odluke.
- Zaključivanje: unaprjeđivanje sposobnosti sustava umjetne inteligencije da sintetiziraju informacije i donose utemeljene odluke.
- Prilagodba: omogućavanje sustavima umjetne inteligencije da se prilagode novim okruženjima i promjenjivim uvjetima.
- Percepcija: poboljšavanje točnosti sustava umjetne inteligencije u prepoznavanju i tumačenju podataka iz okruženja.

### Što je metakognicija?

Metakognicija, odnosno „razmišljanje o razmišljanju”, kognitivni je proces višeg reda koji uključuje samosvijest i samoregulaciju vlastitih kognitivnih procesa. U području umjetne inteligencije metakognicija omogućuje agentima da procjenjuju i prilagođavaju svoje strategije i postupke, što dovodi do boljih sposobnosti rješavanja problema i donošenja odluka. Razumijevanjem metakognicije možete dizajnirati agente umjetne inteligencije koji nisu samo inteligentniji, nego su i prilagodljiviji i učinkovitiji. U pravoj metakogniciji vidjeli biste kako umjetna inteligencija izričito razmišlja o vlastitom zaključivanju.

Primjer: „Dao sam prednost jeftinijim letovima jer… možda propuštam izravne letove, pa ću ponovno provjeriti.”.
Praćenje toga kako ili zašto je odabrala određenu rutu.
- Uočavanje da je griješila jer se previše oslanjala na korisnikove prošle preferencije pa mijenja svoju strategiju donošenja odluka, a ne samo konačnu preporuku.
- Prepoznavanje obrazaca poput: „Kad god korisnik spomene da je nešto ‘previše napučeno’, ne bih trebao samo ukloniti određene atrakcije, već i razmisliti o tome je li moj način odabira ‘najboljih atrakcija’ pogrešan ako ih uvijek rangiram prema popularnosti.”

### Važnost metakognicije u agentima umjetne inteligencije

Metakognicija ima ključnu ulogu u dizajnu agenata umjetne inteligencije iz nekoliko razloga:

![Važnost metakognicije](../../../translated_images/hr/importance-of-metacognition.b381afe9aae352f7.webp)

- Samorefleksija: agenti mogu procjenjivati vlastitu izvedbu i prepoznavati područja koja treba poboljšati.
- Prilagodljivost: agenti mogu mijenjati svoje strategije na temelju prošlih iskustava i promjenjivih okruženja.
- Ispravljanje pogrešaka: agenti mogu samostalno otkrivati i ispravljati pogreške, što dovodi do točnijih rezultata.
- Upravljanje resursima: agenti mogu optimizirati upotrebu resursa, kao što su vrijeme i računalna snaga, planiranjem i procjenom svojih postupaka.

## Komponente agenta umjetne inteligencije

Prije nego što se posvetimo metakognitivnim procesima, važno je razumjeti osnovne komponente agenta umjetne inteligencije. Agent umjetne inteligencije obično se sastoji od:

- Osobnosti: osobnost i značajke agenta koje određuju kako komunicira s korisnicima.
- Alati: mogućnosti i funkcije koje agent može izvršavati.
- Vještine: znanje i stručnost koje agent posjeduje.

Te komponente zajedno čine „jedinicu stručnosti” koja može obavljati određene zadatke.

**Primjer**:
Zamislite putničku agenciju, odnosno uslugu agenta koja ne samo da planira vaš odmor nego prilagođava i svoju rutu na temelju podataka u stvarnom vremenu i iskustava s putovanjima prijašnjih klijenata.

### Primjer: metakognicija u usluzi putničkog agenta

Zamislite da dizajnirate uslugu putničkog agenta koju pokreće umjetna inteligencija. Taj agent, „Putnički agent”, pomaže korisnicima pri planiranju odmora. Da bi uključio metakogniciju, Putnički agent mora procjenjivati i prilagođavati svoje postupke na temelju samosvijesti i prošlih iskustava. Evo kako bi metakognicija mogla imati ulogu:

#### Trenutačni zadatak

Trenutačni zadatak jest pomoći korisniku isplanirati putovanje u Pariz.

#### Koraci za izvršavanje zadatka

1. **Prikupite korisnikove preferencije**: pitajte korisnika o datumima putovanja, budžetu, interesima (npr. muzeji, kuhinja, kupovina) i svim posebnim zahtjevima.
2. **Dohvatite informacije**: potražite mogućnosti letova, smještaj, atrakcije i restorane koji odgovaraju korisnikovim preferencijama.
3. **Izradite preporuke**: ponudite personalizirani plan puta s pojedinostima o letovima, hotelskim rezervacijama i predloženim aktivnostima.
4. **Prilagodite na temelju povratnih informacija**: zatražite od korisnika povratne informacije o preporukama i unesite potrebne izmjene.

#### Potrebni resursi

- Pristup bazama podataka za rezervacije letova i hotela.
- Informacije o pariškim atrakcijama i restoranima.
- Podaci o povratnim informacijama korisnika iz prethodnih interakcija.

#### Iskustvo i samorefleksija

Putnički agent koristi metakogniciju za procjenu svoje izvedbe i učenje iz prošlih iskustava. Na primjer:

1. **Analiza povratnih informacija korisnika**: Putnički agent pregledava povratne informacije korisnika kako bi utvrdio koje su preporuke bile dobro prihvaćene, a koje nisu. U skladu s tim prilagođava buduće prijedloge.
2. **Prilagodljivost**: ako je korisnik ranije spomenuo da ne voli mjesta s mnogo ljudi, Putnički agent ubuduće će izbjegavati preporučivanje popularnih turističkih mjesta u vrijeme najveće gužve.
3. **Ispravljanje pogrešaka**: ako je Putnički agent pogriješio prilikom neke prijašnje rezervacije, primjerice predložio hotel koji je bio popunjen, naučit će temeljitije provjeravati raspoloživost prije davanja preporuka.

#### Praktični primjer za razvojne programere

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

- **Samorefleksija**: agenti mogu analizirati svoju izvedbu i prepoznavati područja koja treba poboljšati.
- **Prilagodljivost**: agenti mogu mijenjati strategije na temelju povratnih informacija i promjenjivih uvjeta.
- **Ispravljanje pogrešaka**: agenti mogu samostalno otkrivati i ispravljati pogreške.
- **Upravljanje resursima**: agenti mogu optimizirati upotrebu resursa, kao što su vrijeme i računalna snaga.

Uključivanjem metakognicije Putnički agent može pružiti personaliziranije i točnije preporuke za putovanja te poboljšati cjelokupno korisničko iskustvo.

---

## 2. Planiranje u agentima

Planiranje je ključna sastavnica ponašanja agenata umjetne inteligencije. Ono podrazumijeva određivanje koraka potrebnih za postizanje cilja uzimajući u obzir trenutačno stanje, resurse i moguće prepreke.

### Elementi planiranja

- **Trenutačni zadatak**: jasno definirajte zadatak.
- **Koraci za izvršavanje zadatka**: razložite zadatak na korake kojima se može upravljati.
- **Potrebni resursi**: odredite potrebne resurse.
- **Iskustvo**: iskoristite prošla iskustva kao temelj za planiranje.

**Primjer**:
Ovo su koraci koje Putnički agent treba poduzeti kako bi korisniku učinkovito pomogao isplanirati putovanje:

### Koraci za Putničkog agenta

1. **Prikupite korisnikove preferencije**
   - Pitajte korisnika o datumima putovanja, budžetu, interesima i svim posebnim zahtjevima.
   - Primjeri: „Kada planirate putovati?” „Koliki vam je budžet?” „U kojim aktivnostima uživate na odmoru?”

2. **Dohvatite informacije**
   - Potražite relevantne mogućnosti putovanja na temelju korisnikovih preferencija.
   - **Letovi**: potražite dostupne letove unutar korisnikova budžeta i na željene datume putovanja.
   - **Smještaj**: pronađite hotele ili smještaje za najam koji odgovaraju korisnikovim preferencijama u pogledu lokacije, cijene i sadržaja.
   - **Atrakcije i restorani**: pronađite popularne atrakcije, aktivnosti i restorane koji odgovaraju korisnikovim interesima.

3. **Izradite preporuke**
   - Objedinite dohvaćene informacije u personalizirani plan puta.
   - Navedite pojedinosti kao što su mogućnosti letova, hotelske rezervacije i predložene aktivnosti te preporuke prilagodite korisnikovim preferencijama.

4. **Predstavite plan puta korisniku**
   - Podijelite predloženi plan puta s korisnikom kako bi ga pregledao.
   - Primjer: „Evo prijedloga plana puta za vaše putovanje u Pariz. Uključuje pojedinosti o letovima, hotelske rezervacije te popis preporučenih aktivnosti i restorana. Javite mi što mislite!”

5. **Prikupite povratne informacije**
   - Zatražite od korisnika povratne informacije o predloženom planu puta.
   - Primjeri: „Sviđaju li vam se ponuđene mogućnosti letova?” „Odgovara li vam hotel?” „Želite li dodati ili ukloniti neku aktivnost?”

6. **Prilagodite na temelju povratnih informacija**
   - Izmijenite plan puta na temelju korisnikovih povratnih informacija.
   - Po potrebi promijenite preporuke za letove, smještaj i aktivnosti kako bi bolje odgovarale korisnikovim preferencijama.

7. **Konačna potvrda**
   - Predstavite ažurirani plan puta korisniku na konačnu potvrdu.
   - Primjer: „Unio sam izmjene na temelju vaših povratnih informacija. Evo ažuriranog plana puta. Odgovara li vam sve?”

8. **Rezervirajte i potvrdite rezervacije**
   - Nakon što korisnik odobri plan puta, nastavite s rezervacijom letova, smještaja i svih unaprijed isplaniranih aktivnosti.
   - Pošaljite korisniku pojedinosti o potvrdi.

9. **Pružajte stalnu podršku**
   - Budite dostupni kako biste korisniku pomogli sa svim izmjenama ili dodatnim zahtjevima prije putovanja i tijekom njega.
   - Primjer: „Ako vam tijekom putovanja zatreba dodatna pomoć, slobodno mi se javite u bilo kojem trenutku!”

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

Najprije ćemo razjasniti razliku između RAG alata i unaprijed učitanog konteksta.

![RAG u odnosu na učitavanje konteksta](../../../translated_images/hr/rag-vs-context.9eae588520c00921.webp)

### Generiranje potpomognuto dohvaćanjem (RAG)

RAG objedinjuje sustav za dohvaćanje i generativni model. Kada se postavi upit, sustav za dohvaćanje dohvaća relevantne dokumente ili podatke iz vanjskog izvora, a ti se dohvaćeni podaci upotrebljavaju za proširivanje ulaznih podataka generativnog modela. To modelu pomaže da generira točnije odgovore koji su relevantniji za kontekst.

U RAG sustavu agent dohvaća relevantne informacije iz baze znanja i upotrebljava ih za generiranje prikladnih odgovora ili postupaka.

### Pristup korektivnog RAG-a

Pristup korektivnog RAG-a usredotočen je na upotrebu RAG tehnika za ispravljanje pogrešaka i poboljšanje točnosti agenata umjetne inteligencije. To obuhvaća:

1. **Tehnika upita**: upotrebu posebnih upita koji usmjeravaju agenta pri dohvaćanju relevantnih informacija.
2. **Alat**: primjenu algoritama i mehanizama koji agentu omogućuju procjenu relevantnosti dohvaćenih informacija i generiranje točnih odgovora.
3. **Evaluacija**: kontinuiranu procjenu izvedbe agenta i uvođenje izmjena radi poboljšanja njegove točnosti i učinkovitosti.

#### Primjer: korektivni RAG u agentu za pretraživanje

Razmotrimo agenta za pretraživanje koji dohvaća informacije s weba kako bi odgovorio na korisničke upite. Pristup korektivnog RAG-a mogao bi obuhvaćati:

1. **Tehnika upita**: oblikovanje upita za pretraživanje na temelju korisnikova unosa.
2. **Alat**: upotrebu algoritama za obradu prirodnog jezika i strojnog učenja za rangiranje i filtriranje rezultata pretraživanja.
3. **Evaluacija**: analizu povratnih informacija korisnika radi prepoznavanja i ispravljanja netočnosti u dohvaćenim informacijama.

### Korektivni RAG u Putničkom agentu

Korektivni RAG (generiranje potpomognuto dohvaćanjem) poboljšava sposobnost umjetne inteligencije da dohvaća i generira informacije te pritom ispravlja netočnosti. Pogledajmo kako Putnički agent može upotrebljavati pristup korektivnog RAG-a za pružanje točnijih i relevantnijih preporuka za putovanja.

To obuhvaća:

- **Tehnika upita:** upotrebu posebnih upita koji usmjeravaju agenta pri dohvaćanju relevantnih informacija.
- **Alat:** primjenu algoritama i mehanizama koji agentu omogućuju procjenu relevantnosti dohvaćenih informacija i generiranje točnih odgovora.
- **Evaluacija:** kontinuiranu procjenu izvedbe agenta i uvođenje izmjena radi poboljšanja njegove točnosti i učinkovitosti.

#### Koraci za primjenu korektivnog RAG-a u Putničkom agentu

1. **Početna interakcija s korisnikom**
   - Putnički agent prikuplja početne korisnikove preferencije, kao što su odredište, datumi putovanja, budžet i interesi.
   - Primjer:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Dohvaćanje informacija**
   - Putnički agent dohvaća informacije o letovima, smještaju, atrakcijama i restoranima na temelju korisnikovih preferencija.
   - Primjer:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Izrada početnih preporuka**
   - Putnički agent upotrebljava dohvaćene informacije za izradu personaliziranog plana puta.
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

5. **Postupak korektivnog RAG-a**
   - **Tehnika upita**: Putnički agent oblikuje nove upite za pretraživanje na temelju povratnih informacija korisnika.
     - Primjer:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Alat**: Putnički agent upotrebljava algoritme za rangiranje i filtriranje novih rezultata pretraživanja, pri čemu naglašava relevantnost na temelju povratnih informacija korisnika.
     - Primjer:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluacija**: Putnički agent kontinuirano procjenjuje relevantnost i točnost svojih preporuka analizirajući povratne informacije korisnika i uvodeći potrebne izmjene.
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

#### Praktični primjer

Evo pojednostavljenog primjera koda u Pythonu koji uključuje pristup korektivnog RAG-a u Putničkom agentu:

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

### Unaprijed učitavanje konteksta

Unaprijed učitavanje konteksta uključuje učitavanje relevantnog konteksta ili pozadinskih informacija u model prije obrade upita. To znači da model od samog početka ima pristup tim informacijama, što mu može pomoći da generira informiranije odgovore bez potrebe za dohvaćanjem dodatnih podataka tijekom procesa.

Evo pojednostavljenog primjera kako bi unaprijed učitavanje konteksta moglo izgledati u aplikaciji putničkog agenta u Pythonu:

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

1. **Inicijalizacija (metoda `__init__`)**: Klasa `TravelAgent` unaprijed učitava rječnik koji sadrži informacije o popularnim odredištima kao što su Pariz, Tokio, New York i Sydney. Taj rječnik sadrži pojedinosti kao što su država, valuta, jezik i glavne atrakcije za svako odredište.

2. **Dohvaćanje informacija (metoda `get_destination_info`)**: Kada korisnik pošalje upit o određenom odredištu, metoda `get_destination_info` dohvaća relevantne informacije iz unaprijed učitanog kontekstnog rječnika.

Unaprijed učitavanje konteksta omogućuje aplikaciji putničkog agenta da brzo odgovori na korisničke upite bez potrebe za dohvaćanjem tih informacija iz vanjskog izvora u stvarnom vremenu. To aplikaciju čini učinkovitijom i responzivnijom.

### Pokretanje plana s ciljem prije iteriranja

Pokretanje plana s ciljem podrazumijeva započinjanje s jasnim ciljem ili željenim ishodom. Unaprijed definirajući taj cilj, model ga može koristiti kao vodeće načelo tijekom iterativnog procesa. To pomaže osigurati da se svakom iteracijom približi ostvarenju željenog ishoda, čime proces postaje učinkovitiji i usmjereniji.

Evo primjera kako biste mogli pokrenuti plan putovanja s ciljem prije iteriranja za putničkog agenta u Pythonu:

### Scenarij

Putnički agent želi isplanirati prilagođeni odmor za klijenta. Cilj je izraditi plan putovanja kojim se maksimalno povećava zadovoljstvo klijenta na temelju njegovih preferencija i budžeta.

### Koraci

1. Definirajte klijentove preferencije i budžet.
2. Pokrenite početni plan na temelju tih preferencija.
3. Iterirajte kako biste doradili plan i optimizirali ga za klijentovo zadovoljstvo.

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

1. **Inicijalizacija (metoda `__init__`)**: Klasa `TravelAgent` inicijalizira se popisom mogućih odredišta, od kojih svako ima atribute kao što su naziv, cijena i vrsta aktivnosti.

2. **Pokretanje plana (metoda `bootstrap_plan`)**: Ova metoda stvara početni plan putovanja na temelju klijentovih preferencija i budžeta. Iterira kroz popis odredišta i dodaje ih u plan ako odgovaraju klijentovim preferencijama i uklapaju se u budžet.

3. **Usklađivanje preferencija (metoda `match_preferences`)**: Ova metoda provjerava odgovara li odredište klijentovim preferencijama.

4. **Iteriranje plana (metoda `iterate_plan`)**: Ova metoda dorađuje početni plan tako što pokušava zamijeniti svako odredište u planu boljim izborom, uzimajući u obzir klijentove preferencije i ograničenja budžeta.

5. **Izračun cijene (metoda `calculate_cost`)**: Ova metoda izračunava ukupnu cijenu trenutačnog plana, uključujući moguće novo odredište.

#### Primjer uporabe

- **Početni plan**: Putnički agent izrađuje početni plan na temelju klijentovih preferencija za razgledavanje znamenitosti i budžeta od 2000 USD.
- **Dorađeni plan**: Putnički agent iterira plan kako bi ga optimizirao u skladu s klijentovim preferencijama i budžetom.

Pokretanjem plana s jasnim ciljem (npr. maksimalnim povećanjem klijentova zadovoljstva) i iteriranjem radi njegove dorade, putnički agent može izraditi prilagođeni i optimizirani plan putovanja za klijenta. Ovim se pristupom osigurava da je plan putovanja od početka usklađen s klijentovim preferencijama i budžetom te se poboljšava svakom iteracijom.

### Iskorištavanje LLM-a za ponovno rangiranje i bodovanje

Veliki jezični modeli (LLM-ovi) mogu se koristiti za ponovno rangiranje i bodovanje procjenom relevantnosti i kvalitete dohvaćenih dokumenata ili generiranih odgovora. Evo kako to funkcionira:

**Dohvaćanje:** Početni korak dohvaćanja pronalazi skup kandidatskih dokumenata ili odgovora na temelju upita.

**Ponovno rangiranje:** LLM procjenjuje te kandidate i ponovno ih rangira na temelju njihove relevantnosti i kvalitete. Ovim se korakom osigurava da se najrelevantnije i najkvalitetnije informacije prikažu prve.

**Bodovanje:** LLM dodjeljuje bodove svakom kandidatu koji odražavaju njegovu relevantnost i kvalitetu. To pomaže odabrati najbolji odgovor ili dokument za korisnika.

Iskorištavanjem LLM-ova za ponovno rangiranje i bodovanje, sustav može pružiti točnije i kontekstualno relevantnije informacije te poboljšati cjelokupno korisničko iskustvo.

Evo primjera kako bi putnički agent mogao upotrijebiti veliki jezični model (LLM) za ponovno rangiranje i bodovanje odredišta na temelju korisničkih preferencija u Pythonu:

#### Scenarij – putovanje na temelju preferencija

Putnički agent želi preporučiti klijentu najbolja odredišta na temelju njegovih preferencija. LLM će pomoći ponovno rangirati i bodovati odredišta kako bi se osiguralo da se prikažu najrelevantnije mogućnosti.

#### Koraci:

1. Prikupite korisničke preferencije.
2. Dohvatite popis mogućih odredišta za putovanje.
3. Upotrijebite LLM za ponovno rangiranje i bodovanje odredišta na temelju korisničkih preferencija.

Evo kako možete ažurirati prethodni primjer da biste koristili Azure OpenAI Services:

#### Preduvjeti

1. Morate imati pretplatu na Azure.
2. Izradite resurs Azure OpenAI i pribavite svoj API ključ.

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

#### Objašnjenje koda – alat za odabir

1. **Inicijalizacija**: Klasa `TravelAgent` inicijalizira se popisom mogućih odredišta za putovanje, od kojih svako ima atribute kao što su naziv i opis.

2. **Dohvaćanje preporuka (metoda `get_recommendations`)**: Ova metoda generira prompt za uslugu Azure OpenAI na temelju korisnikovih preferencija i šalje HTTP POST zahtjev API-ju Azure OpenAI kako bi dobila ponovno rangirana odredišta s dodijeljenim bodovima.

3. **Generiranje prompta (metoda `generate_prompt`)**: Ova metoda sastavlja prompt za Azure OpenAI, uključujući korisnikove preferencije i popis odredišta. Prompt usmjerava model da ponovno rangira i boduje odredišta na temelju navedenih preferencija.

4. **Poziv API-ja**: Biblioteka `requests` koristi se za slanje HTTP POST zahtjeva krajnjoj točki API-ja Azure OpenAI. Odgovor sadrži ponovno rangirana odredišta s dodijeljenim bodovima.

5. **Primjer uporabe**: Putnički agent prikuplja korisničke preferencije (npr. zanimanje za razgledavanje znamenitosti i raznoliku kulturu) te koristi uslugu Azure OpenAI za dobivanje ponovno rangiranih preporuka odredišta s dodijeljenim bodovima.

Obavezno zamijenite `your_azure_openai_api_key` stvarnim API ključem za Azure OpenAI, a `https://your-endpoint.com/...` stvarnim URL-om krajnje točke vaše implementacije usluge Azure OpenAI.

Iskorištavanjem LLM-a za ponovno rangiranje i bodovanje, putnički agent može klijentima pružiti personaliziranije i relevantnije preporuke za putovanja te poboljšati njihovo cjelokupno iskustvo.

### RAG: tehnika promptanja u odnosu na alat

Generiranje potpomognuto dohvaćanjem (RAG) može biti i tehnika promptanja i alat u razvoju agenata umjetne inteligencije. Razumijevanje razlike između tih dviju mogućnosti može vam pomoći da učinkovitije iskoristite RAG u svojim projektima.

#### RAG kao tehnika promptanja

**Što je to?**

- Kao tehnika promptanja, RAG uključuje oblikovanje konkretnih upita ili promptova kojima se usmjerava dohvaćanje relevantnih informacija iz velikog korpusa ili baze podataka. Te se informacije zatim koriste za generiranje odgovora ili radnji.

**Kako funkcionira:**

1. **Oblikujte promptove**: Izradite dobro strukturirane promptove ili upite na temelju zadatka ili korisnikova unosa.
2. **Dohvatite informacije**: Upotrijebite promptove za pretraživanje relevantnih podataka u postojećoj bazi znanja ili skupu podataka.
3. **Generirajte odgovor**: Kombinirajte dohvaćene informacije s generativnim modelima umjetne inteligencije kako biste izradili sveobuhvatan i koherentan odgovor.

**Primjer u putničkom agentu**:

- Korisnički unos: "Želim posjetiti muzeje u Parizu."
- Prompt: "Pronađi najbolje muzeje u Parizu."
- Dohvaćene informacije: Pojedinosti o muzeju Louvre, Musée d'Orsay itd.
- Generirani odgovor: "Evo nekih od najboljih muzeja u Parizu: muzej Louvre, Musée d'Orsay i Centre Pompidou."

#### RAG kao alat

**Što je to?**

- Kao alat, RAG je integrirani sustav koji automatizira proces dohvaćanja i generiranja, što razvojnim inženjerima olakšava implementaciju složenih funkcionalnosti umjetne inteligencije bez ručnog sastavljanja promptova za svaki upit.

**Kako funkcionira:**

1. **Integracija**: Ugradite RAG u arhitekturu agenta umjetne inteligencije kako bi automatski obrađivao zadatke dohvaćanja i generiranja.
2. **Automatizacija**: Alat upravlja cijelim procesom, od primanja korisničkog unosa do generiranja konačnog odgovora, bez potrebe za izričitim promptovima za svaki korak.
3. **Učinkovitost**: Poboljšava rad agenta pojednostavljujući proces dohvaćanja i generiranja te omogućujući brže i točnije odgovore.

**Primjer u putničkom agentu**:

- Korisnički unos: "Želim posjetiti muzeje u Parizu."
- Alat RAG: Automatski dohvaća informacije o muzejima i generira odgovor.
- Generirani odgovor: "Evo nekih od najboljih muzeja u Parizu: muzej Louvre, Musée d'Orsay i Centre Pompidou."

### Usporedba

| Aspekt                 | Tehnika promptanja                                        | Alat                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ručno u odnosu na automatsko**| Ručno oblikovanje promptova za svaki upit.               | Automatizirani proces dohvaćanja i generiranja.       |
| **Kontrola**            | Omogućuje veću kontrolu nad procesom dohvaćanja.             | Pojednostavljuje i automatizira dohvaćanje i generiranje.|
| **Fleksibilnost**        | Omogućuje prilagođene promptove prema konkretnim potrebama.      | Učinkovitije za implementacije velikih razmjera.       |
| **Složenost**         | Zahtijeva sastavljanje i prilagođavanje promptova.                  | Lakše se integrira u arhitekturu agenta umjetne inteligencije. |

### Praktični primjeri

**Primjer tehnike promptanja:**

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

Procjena relevantnosti ključan je aspekt rada agenta umjetne inteligencije. Njome se osigurava da su informacije koje agent dohvaća i generira primjerene, točne i korisne korisniku. Pogledajmo kako procijeniti relevantnost u agentima umjetne inteligencije, uključujući praktične primjere i tehnike.

#### Ključni pojmovi za procjenu relevantnosti

1. **Svijest o kontekstu**:
   - Agent mora razumjeti kontekst korisnikova upita kako bi dohvaćao i generirao relevantne informacije.
   - Primjer: Ako korisnik zatraži "najbolje restorane u Parizu", agent bi trebao uzeti u obzir njegove preferencije, kao što su vrsta kuhinje i budžet.

2. **Točnost**:
   - Informacije koje agent pruža trebale bi biti činjenično točne i ažurne.
   - Primjer: Preporučivanje restorana koji su trenutačno otvoreni i imaju dobre recenzije umjesto zastarjelih ili zatvorenih opcija.

3. **Korisnička namjera**:
   - Agent bi trebao zaključiti korisnikovu namjeru iza upita kako bi pružio najrelevantnije informacije.
   - Primjer: Ako korisnik zatraži "povoljne hotele", agent bi trebao dati prednost cjenovno pristupačnim opcijama.

4. **Povratna sprega**:
   - Kontinuirano prikupljanje i analiziranje povratnih informacija korisnika pomaže agentu da poboljša postupak procjene relevantnosti.
   - Primjer: Uključivanje korisničkih ocjena i povratnih informacija o prethodnim preporukama radi poboljšanja budućih odgovora.

#### Praktične tehnike za procjenu relevantnosti

1. **Bodovanje relevantnosti**:
   - Dodijelite ocjenu relevantnosti svakoj dohvaćenoj stavci na temelju toga koliko dobro odgovara korisnikovu upitu i preferencijama.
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
   - Filtrirajte nerelevantne stavke, a preostale rangirajte na temelju njihovih ocjena relevantnosti.
   - Primjer:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Obrada prirodnog jezika (NLP)**:
   - Koristite tehnike NLP-a za razumijevanje korisnikova upita i dohvaćanje relevantnih informacija.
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

#### Primjer: procjena relevantnosti u putničkom agentu

Evo praktičnog primjera kako putnički agent može procijeniti relevantnost preporuka za putovanja:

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

Pretraživanje prema namjeri podrazumijeva razumijevanje i tumačenje svrhe ili cilja koji stoji iza korisnikova upita kako bi se dohvatili i generirali najrelevantniji i najkorisniji podaci. Ovaj pristup nadilazi jednostavno podudaranje ključnih riječi i usredotočuje se na razumijevanje stvarnih potreba korisnika i konteksta.

#### Ključni pojmovi u pretraživanju prema namjeri

1. **Razumijevanje korisničke namjere**:
   - Korisnička namjera može se podijeliti u tri glavne vrste: informativnu, navigacijsku i transakcijsku.
     - **Informativna namjera**: Korisnik traži informacije o nekoj temi (npr. "Koji su najbolji muzeji u Parizu?").
     - **Navigacijska namjera**: Korisnik želi otići na određeno web-mjesto ili stranicu (npr. "Službena web-stranica muzeja Louvre").
     - **Transakcijska namjera**: Korisnik želi izvršiti transakciju, kao što je rezervacija leta ili kupnja (npr. "Rezerviraj let za Pariz").

2. **Svijest o kontekstu**:
   - Analiza konteksta korisnikova upita pomaže točno utvrditi njegovu namjeru. To uključuje razmatranje prethodnih interakcija, korisničkih preferencija i konkretnih pojedinosti trenutačnog upita.

3. **Obrada prirodnog jezika (NLP)**:
   - Za razumijevanje i tumačenje upita koje korisnici postavljaju prirodnim jezikom koriste se tehnike NLP-a. To uključuje zadatke kao što su prepoznavanje entiteta, analiza sentimenta i raščlanjivanje upita.

4. **Personalizacija**:
   - Personalizacija rezultata pretraživanja na temelju korisnikove povijesti, preferencija i povratnih informacija povećava relevantnost dohvaćenih informacija.

#### Praktičan primjer: pretraživanje prema namjeri u putničkom agentu

Uzmimo putničkog agenta kao primjer i pogledajmo kako se može primijeniti pretraživanje prema namjeri.

1. **Prikupljanje korisničkih preferencija**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Razumijevanje korisnikove namjere**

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

Agenti koji generiraju kod koriste modele umjetne inteligencije za pisanje i izvršavanje koda, rješavanje složenih problema i automatizaciju zadataka.

### Agenti koji generiraju kod

Agenti koji generiraju kod koriste generativne modele umjetne inteligencije za pisanje i izvršavanje koda. Ti agenti mogu rješavati složene probleme, automatizirati zadatke i pružati korisne uvide generiranjem i pokretanjem koda u različitim programskim jezicima.

#### Praktične primjene

1. **Automatsko generiranje koda**: Generiranje isječaka koda za određene zadatke, kao što su analiza podataka, prikupljanje podataka s weba ili strojno učenje.
2. **SQL kao RAG**: Upotreba SQL upita za dohvaćanje i manipuliranje podacima iz baza podataka.
3. **Rješavanje problema**: Stvaranje i izvršavanje koda za rješavanje konkretnih problema, kao što su optimizacija algoritama ili analiza podataka.

#### Primjer: agent za generiranje koda za analizu podataka

Zamislite da osmišljavate agenta koji generira kod. Evo kako bi mogao funkcionirati:

1. **Zadatak**: Analizirati skup podataka kako bi se utvrdili trendovi i obrasci.
2. **Koraci**:
   - Učitati skup podataka u alat za analizu podataka.
   - Generirati SQL upite za filtriranje i agregiranje podataka.
   - Izvršiti upite i dohvatiti rezultate.
   - Upotrijebiti rezultate za generiranje vizualizacija i uvida.
3. **Potrebni resursi**: Pristup skupu podataka, alatima za analizu podataka i mogućnostima SQL-a.
4. **Iskustvo**: Upotrijebiti rezultate prethodnih analiza kako bi se poboljšala točnost i relevantnost budućih analiza.

### Primjer: agent koji generira kod za putničkog agenta

U ovom ćemo primjeru osmisliti agenta koji generira kod, Travel Agent, kako bi korisnicima pomogao u planiranju putovanja generiranjem i izvršavanjem koda. Taj agent može obavljati zadatke kao što su dohvaćanje mogućnosti putovanja, filtriranje rezultata i sastavljanje plana putovanja pomoću generativne umjetne inteligencije.

#### Pregled agenta koji generira kod

1. **Prikupljanje korisničkih preferencija**: Prikuplja korisničke podatke kao što su odredište, datumi putovanja, proračun i interesi.
2. **Generiranje koda za dohvaćanje podataka**: Generira isječke koda za dohvaćanje podataka o letovima, hotelima i atrakcijama.
3. **Izvršavanje generiranog koda**: Pokreće generirani kod za dohvaćanje informacija u stvarnom vremenu.
4. **Generiranje plana putovanja**: Prikupljene podatke sastavlja u personalizirani plan putovanja.
5. **Prilagodba na temelju povratnih informacija**: Prima povratne informacije korisnika i, po potrebi, ponovno generira kod kako bi doradio rezultate.

#### Implementacija korak po korak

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

4. **Generiranje plana putovanja**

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

Utemeljenje na shemi tablice doista može poboljšati postupak generiranja upita iskorištavanjem svijesti o okruženju i zaključivanja.

Evo primjera kako se to može učiniti:

1. **Razumijevanje sheme**: Sustav će razumjeti shemu tablice i upotrijebiti te informacije kao temelj za generiranje upita.
2. **Prilagodba na temelju povratnih informacija**: Sustav će prilagoditi korisničke preferencije na temelju povratnih informacija i zaključiti koja polja u shemi treba ažurirati.
3. **Generiranje i izvršavanje upita**: Sustav će generirati i izvršavati upite za dohvaćanje ažuriranih podataka o letovima i hotelima na temelju novih preferencija.

Ovdje je ažurirani primjer koda u Pythonu koji obuhvaća te koncepte:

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

1. **Svijest o shemi**: Rječnik `schema` definira kako treba prilagoditi preferencije na temelju povratnih informacija. Uključuje polja kao što su `favorites` i `avoid`, s odgovarajućim prilagodbama.
2. **Prilagodba preferencija (metoda `adjust_based_on_feedback`)**: Ova metoda prilagođava preferencije na temelju korisničkih povratnih informacija i sheme.
3. **Prilagodbe na temelju okruženja (metoda `adjust_based_on_environment`)**: Ova metoda prilagođava prilagodbe prema shemi i povratnim informacijama.
4. **Generiranje i izvršavanje upita**: Sustav generira kod za dohvaćanje ažuriranih podataka o letovima i hotelima na temelju prilagođenih preferencija te simulira izvršavanje tih upita.
5. **Generiranje plana putovanja**: Sustav stvara ažurirani plan putovanja na temelju novih podataka o letovima, hotelima i atrakcijama.

Ako sustav učinimo svjesnim okruženja i omogućimo mu zaključivanje na temelju sheme, može generirati točnije i relevantnije upite, što dovodi do boljih preporuka za putovanja i personaliziranijeg korisničkog iskustva.

### Upotreba SQL-a kao tehnike generiranja potpomognutog dohvaćanjem (RAG)

SQL (strukturirani jezik upita) moćan je alat za interakciju s bazama podataka. Kada se upotrebljava kao dio pristupa generiranja potpomognutog dohvaćanjem (RAG), SQL može dohvaćati relevantne podatke iz baza podataka radi oblikovanja odgovora ili postupaka agenata umjetne inteligencije. Istražimo kako se SQL može upotrijebiti kao tehnika RAG-a u kontekstu agenta Travel Agent.

#### Ključni koncepti

1. **Interakcija s bazom podataka**:
   - SQL se upotrebljava za slanje upita bazama podataka, dohvaćanje relevantnih informacija i manipuliranje podacima.
   - Primjer: Dohvaćanje pojedinosti o letovima, informacija o hotelima i atrakcija iz baze podataka o putovanjima.

2. **Integracija s RAG-om**:
   - SQL upiti generiraju se na temelju korisničkog unosa i preferencija.
   - Dohvaćeni podaci zatim se upotrebljavaju za generiranje personaliziranih preporuka ili postupaka.

3. **Dinamičko generiranje upita**:
   - Agent umjetne inteligencije generira dinamičke SQL upite na temelju konteksta i korisničkih potreba.
   - Primjer: Prilagodba SQL upita za filtriranje rezultata na temelju proračuna, datuma i interesa.

#### Primjene

- **Automatsko generiranje koda**: Generiranje isječaka koda za određene zadatke.
- **SQL kao RAG**: Upotreba SQL upita za manipuliranje podacima.
- **Rješavanje problema**: Stvaranje i izvršavanje koda za rješavanje problema.

**Primjer**:
Agent za analizu podataka:

1. **Zadatak**: Analizirati skup podataka kako bi se pronašli trendovi.
2. **Koraci**:
   - Učitati skup podataka.
   - Generirati SQL upite za filtriranje podataka.
   - Izvršiti upite i dohvatiti rezultate.
   - Generirati vizualizacije i uvide.
3. **Resursi**: Pristup skupu podataka i mogućnosti SQL-a.
4. **Iskustvo**: Upotrijebiti prethodne rezultate za poboljšanje budućih analiza.

#### Praktičan primjer: upotreba SQL-a u agentu Travel Agent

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

Iskorištavanjem SQL-a kao dijela tehnike generiranja potpomognutog dohvaćanjem (RAG), agenti umjetne inteligencije poput agenta Travel Agent mogu dinamički dohvaćati i upotrebljavati relevantne podatke kako bi pružili točne i personalizirane preporuke.

### Primjer metakognicije

Kako bismo prikazali implementaciju metakognicije, izradimo jednostavnog agenta koji *promišlja o svojem postupku donošenja odluka* dok rješava problem. U ovom ćemo primjeru izgraditi sustav u kojem agent pokušava optimizirati izbor hotela, a zatim procjenjuje vlastito zaključivanje i prilagođava strategiju kada pogriješi ili donese neoptimalne odluke.

To ćemo simulirati osnovnim primjerom u kojem agent bira hotele na temelju kombinacije cijene i kvalitete, ali će „promišljati” o svojim odlukama i prilagođavati se u skladu s tim.

#### Kako ovo prikazuje metakogniciju:

1. **Početna odluka**: Agent će odabrati najjeftiniji hotel, ne uzimajući u obzir utjecaj kvalitete.
2. **Promišljanje i procjena**: Nakon početnog odabira agent će na temelju povratnih informacija korisnika provjeriti je li hotel „loš” izbor. Ako utvrdi da je kvaliteta hotela bila preniska, promislit će o svojem zaključivanju.
3. **Prilagodba strategije**: Na temelju promišljanja agent mijenja strategiju s „najjeftinijeg” na „najviše kvalitete”, čime poboljšava svoj postupak donošenja odluka u budućim ponavljanjima.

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

Ključna je agentova sposobnost da:
- Procijeni svoje prethodne odluke i postupak donošenja odluka.
- Prilagodi svoju strategiju na temelju tog promišljanja, odnosno da primjenjuje metakogniciju.

Ovo je jednostavan oblik metakognicije u kojem sustav može prilagoditi svoj postupak zaključivanja na temelju unutarnjih povratnih informacija.

### Zaključak

Metakognicija je moćan alat koji može znatno unaprijediti mogućnosti agenata umjetne inteligencije. Uključivanjem metakognitivnih procesa možete osmisliti inteligentnije, prilagodljivije i učinkovitije agente. Upotrijebite dodatne resurse kako biste dodatno istražili fascinantan svijet metakognicije u agentima umjetne inteligencije.

### Imate još pitanja o obrascu dizajna metakognicije?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u konzultacijama i dobili odgovore na pitanja o agentima umjetne inteligencije.

## Prethodna lekcija

[Obrazac dizajna više agenata](../08-multi-agent/README.md)

## Sljedeća lekcija

[Agenti umjetne inteligencije u produkciji](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->