[![Zasnova z več agenti](../../../translated_images/sl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknite zgornjo sliko, da si ogledate videoposnetek te lekcije)_
# Metakognicija pri agentih UI

## Uvod

Pythonov [zvezek](./code_samples/09-python-agent-framework.ipynb) se izvaja v projektu Foundry z uporabo vaše prijave CLI. Upoštevajte [navodila za nastavitev tečaja](../00-course-setup/README.md#verify-your-setup); ključ API-ja, prikazan v ločenem spodnjem primeru, za zvezek ni potreben.

Dobrodošli pri lekciji o metakogniciji pri agentih UI! To poglavje je namenjeno začetnikom, ki jih zanima, kako lahko agenti UI razmišljajo o svojih miselnih procesih. Ob koncu te lekcije boste razumeli ključne koncepte in poznali praktične primere za uporabo metakognicije pri načrtovanju agentov UI.

## Učni cilji

Po koncu te lekcije boste znali:

1. Razumeti posledice zank sklepanja v definicijah agentov.
2. Uporabljati tehnike načrtovanja in vrednotenja za pomoč agentom, ki se sami popravljajo.
3. Ustvariti lastne agente, ki lahko za izvajanje nalog manipulirajo s kodo.

## Uvod v metakognicijo

Metakognicija se nanaša na kognitivne procese višjega reda, ki vključujejo razmišljanje o lastnem razmišljanju. Pri agentih UI to pomeni, da lahko na podlagi samozavedanja in preteklih izkušenj ocenjujejo in prilagajajo svoja dejanja. Metakognicija oziroma »razmišljanje o razmišljanju« je pomemben koncept pri razvoju agentnih sistemov UI. Pomeni, da se sistemi UI zavedajo svojih notranjih procesov ter lahko ustrezno spremljajo in uravnavajo svoje vedenje ter se mu prilagajajo. Podobno kot mi, ko zaznamo vzdušje v prostoru ali preučimo težavo. To samozavedanje lahko sistemom UI pomaga sprejemati boljše odločitve, prepoznati napake in sčasoma izboljšati njihovo delovanje – znova se tako navezuje na Turingov test in razpravo o tem, ali bo UI prevzela oblast.

V kontekstu agentnih sistemov UI lahko metakognicija pomaga pri reševanju več izzivov, kot so:
- Transparentnost: zagotavljanje, da lahko sistemi UI pojasnijo svoje sklepanje in odločitve.
- Sklepanje: izboljšanje sposobnosti sistemov UI za sintezo informacij in sprejemanje utemeljenih odločitev.
- Prilagajanje: omogočanje sistemom UI, da se prilagodijo novim okoljem in spreminjajočim se razmeram.
- Zaznavanje: izboljšanje natančnosti sistemov UI pri prepoznavanju in razlaganju podatkov iz njihovega okolja.

### Kaj je metakognicija?

Metakognicija oziroma »razmišljanje o razmišljanju« je kognitivni proces višjega reda, ki vključuje samozavedanje in samouravnavanje lastnih kognitivnih procesov. Na področju UI metakognicija agentom omogoča, da ocenjujejo in prilagajajo svoje strategije in dejanja, s čimer izboljšujejo sposobnosti reševanja problemov in sprejemanja odločitev. Z razumevanjem metakognicije lahko načrtujete agente UI, ki niso le inteligentnejši, temveč tudi prilagodljivejši in učinkovitejši. Pri pravi metakogniciji bi UI izrecno razmišljala o svojem lastnem sklepanju.

Primer: »Dal sem prednost cenejšim letom, ker … Morda spregledam direktne lete, zato bom še enkrat preveril.«
Spremljanje, kako ali zakaj je izbral določeno pot.
- Ugotavljanje, da je delal napake, ker se je preveč zanašal na uporabnikove preference iz prejšnjega pogovora, zato spremeni svojo strategijo odločanja, ne le končnega priporočila.
- Diagnosticiranje vzorcev, kot je: »Kadar uporabnik omeni, da je nekaj preveč obljudeno, ne smem zgolj odstraniti nekaterih znamenitosti, temveč moram tudi upoštevati, da je moj način izbire ‘najboljših znamenitosti’ pomanjkljiv, če jih vedno razvrščam po priljubljenosti.«

### Pomen metakognicije pri agentih UI

Metakognicija ima pri načrtovanju agentov UI ključno vlogo iz več razlogov:

![Pomen metakognicije](../../../translated_images/sl/importance-of-metacognition.b381afe9aae352f7.webp)

- Samorefleksija: agenti lahko ocenijo svoje delovanje in prepoznajo področja za izboljšave.
- Prilagodljivost: agenti lahko spreminjajo svoje strategije na podlagi preteklih izkušenj in spreminjajočih se okolij.
- Odpravljanje napak: agenti lahko samostojno zaznajo in odpravijo napake, kar vodi do natančnejših rezultatov.
- Upravljanje virov: agenti lahko z načrtovanjem in vrednotenjem svojih dejanj optimizirajo porabo virov, kot sta čas in računska moč.

## Sestavni deli agenta UI

Preden se poglobimo v metakognitivne procese, je pomembno razumeti osnovne sestavne dele agenta UI. Agent UI običajno sestavljajo:

- Persona: osebnost in značilnosti agenta, ki določajo, kako komunicira z uporabniki.
- Orodja: zmogljivosti in funkcije, ki jih agent lahko izvaja.
- Veščine: znanje in strokovno znanje, ki ju agent premore.

Ti sestavni deli skupaj tvorijo »enoto strokovnega znanja«, ki lahko izvaja določene naloge.

**Primer**:
Predstavljajte si potovalno agencijo oziroma storitev agenta, ki ne načrtuje le vaših počitnic, temveč tudi prilagaja svojo pot na podlagi podatkov v realnem času in preteklih izkušenj strank s potovanji.

### Primer: metakognicija v storitvi potovalnega agenta

Predstavljajte si, da načrtujete potovalno storitev, ki jo poganja UI. Ta agent, »Potovalni agent«, uporabnikom pomaga načrtovati počitnice. Za vključitev metakognicije morajo potovalni agenti ocenjevati in prilagajati svoja dejanja na podlagi samozavedanja in preteklih izkušenj. Takole bi lahko metakognicija prišla do izraza:

#### Trenutna naloga

Trenutna naloga je uporabniku pomagati načrtovati potovanje v Pariz.

#### Koraki za dokončanje naloge

1. **Zbiranje uporabnikovih preferenc**: Uporabnika vprašajte o datumih potovanja, proračunu in interesih (npr. muzeji, kulinarika, nakupovanje)ter morebitnih posebnih zahtevah.
2. **Pridobivanje informacij**: Poiščite možnosti letov, nastanitve, znamenitosti in restavracije, ki ustrezajo uporabnikovim preferencam.
3. **Priprava priporočil**: Pripravite prilagojen načrt potovanja s podrobnostmi o letih, hotelskimi rezervacijami in predlaganimi dejavnostmi.
4. **Prilagajanje na podlagi povratnih informacij**: Uporabnika prosite za mnenje o priporočilih in izvedite potrebne prilagoditve.

#### Potrebni viri

- Dostop do podatkovnih zbirk za rezervacijo letov in hotelov.
- Informacije o pariških znamenitostih in restavracijah.
- Podatki o povratnih informacijah uporabnikov iz prejšnjih interakcij.

#### Izkušnje in samorefleksija

Potovalni agent z metakognicijo ocenjuje svoje delovanje in se uči iz preteklih izkušenj. Na primer:

1. **Analiza povratnih informacij uporabnikov**: Potovalni agent pregleda povratne informacije uporabnikov, da ugotovi, katera priporočila so bila dobro sprejeta in katera ne. Temu ustrezno prilagodi prihodnje predloge.
2. **Prilagodljivost**: Če je uporabnik že omenil, da ne mara obljudenih krajev, mu Potovalni agent v prihodnje ne bo priporočal priljubljenih turističnih točk v času največje gneče.
3. **Odpravljanje napak**: Če je Potovalni agent pri pretekli rezervaciji naredil napako, na primer predlagal hotel, ki je bil že zaseden, se nauči, da mora pred pripravo priporočil temeljiteje preveriti razpoložljivost.

#### Praktičen primer za razvijalce

Tukaj je poenostavljen primer, kako bi lahko bila videti koda potovalnih agentov z vključeno metakognicijo:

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

#### Zakaj je metakognicija pomembna

- **Samorefleksija**: Agenti lahko analizirajo svoje delovanje in prepoznajo področja za izboljšave.
- **Prilagodljivost**: Agenti lahko spreminjajo strategije na podlagi povratnih informacij in spreminjajočih se razmer.
- **Odpravljanje napak**: Agenti lahko samostojno zaznajo in odpravijo napake.
- **Upravljanje virov**: Agenti lahko optimizirajo porabo virov, kot sta čas in računska moč.

Z vključitvijo metakognicije lahko Potovalni agent pripravi bolj prilagojena in natančna potovalna priporočila ter tako izboljša splošno uporabniško izkušnjo.

---

## 2. Načrtovanje pri agentih

Načrtovanje je ključna sestavina vedenja agenta UI. Vključuje določitev korakov, potrebnih za dosego cilja, ob upoštevanju trenutnega stanja, virov in morebitnih ovir.

### Elementi načrtovanja

- **Trenutna naloga**: Jasno opredelite nalogo.
- **Koraki za dokončanje naloge**: Nalogo razdelite na obvladljive korake.
- **Potrebni viri**: Določite potrebne vire.
- **Izkušnje**: Pri načrtovanju uporabite pretekle izkušnje.

**Primer**:
Tukaj so koraki, ki jih mora izvesti Potovalni agent, da uporabniku učinkovito pomaga načrtovati potovanje:

### Koraki za Potovalnega agenta

1. **Zbiranje uporabnikovih preferenc**
   - Uporabnika prosite za podrobnosti o datumih potovanja, proračunu, interesih in morebitnih posebnih zahtevah.
   - Primeri: »Kdaj načrtujete potovanje?« »Kakšen je vaš proračun?« »Katere dejavnosti radi počnete na počitnicah?«

2. **Pridobivanje informacij**
   - Na podlagi uporabnikovih preferenc poiščite ustrezne možnosti za potovanje.
   - **Leti**: Poiščite razpoložljive lete, ki ustrezajo uporabnikovemu proračunu in želenim datumom potovanja.
   - **Nastanitve**: Poiščite hotele ali počitniške nastanitve, ki ustrezajo uporabnikovim željam glede lokacije, cene in opreme.
   - **Znamenitosti in restavracije**: Poiščite priljubljene znamenitosti, dejavnosti in restavracije, ki ustrezajo uporabnikovim interesom.

3. **Priprava priporočil**
   - Pridobljene informacije združite v prilagojen načrt potovanja.
   - Navedite podrobnosti, kot so možnosti letov, hotelske rezervacije in predlagane dejavnosti, ter poskrbite, da bodo priporočila prilagojena uporabnikovim željam.

4. **Predstavitev načrta potovanja uporabniku**
   - Uporabniku posredujte predlagani načrt potovanja v pregled.
   - Primer: »Tukaj je predlagani načrt za vaše potovanje v Pariz. Vključuje podrobnosti o letih, hotelske rezervacije ter seznam priporočenih dejavnosti in restavracij. Povejte mi, kaj menite!"

5. **Zbiranje povratnih informacij**
   - Uporabnika prosite za mnenje o predlaganem načrtu potovanja.
   - Primeri: »Ali so vam možnosti letov všeč?« »Ali hotel ustreza vašim potrebam?« »Bi želeli dodati ali odstraniti kakšno dejavnost?«

6. **Prilagajanje na podlagi povratnih informacij**
   - Načrt potovanja spremenite na podlagi uporabnikovih povratnih informacij.
   - Izvedite potrebne spremembe priporočil za lete, nastanitve in dejavnosti, da bodo bolje ustrezala uporabnikovim željam.

7. **Končna potrditev**
   - Uporabniku predstavite posodobljeni načrt potovanja v končno potrditev.
   - Primer: »Na podlagi vaših povratnih informacij sem izvedel prilagoditve. Tukaj je posodobljeni načrt potovanja. Je vse videti v redu?«

8. **Rezervacija in potrditev**
   - Ko uporabnik odobri načrt potovanja, rezervirajte lete, nastanitve in vse vnaprej načrtovane dejavnosti.
   - Uporabniku pošljite podrobnosti potrditve.

9. **Stalna podpora**
   - Pred potovanjem in med njim bodite na voljo za pomoč pri spremembah ali dodatnih zahtevah uporabnika.
   - Primer: »Če med potovanjem potrebujete dodatno pomoč, se lahko kadar koli obrnete name!"

### Primer interakcije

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

## 3. Sistem RAG s korekcijo

Najprej spoznajmo razliko med orodjem RAG in vnaprejšnjim nalaganjem konteksta

![RAG v primerjavi z nalaganjem konteksta](../../../translated_images/sl/rag-vs-context.9eae588520c00921.webp)

### Generiranje, podprto z iskanjem (RAG)

RAG združuje sistem za iskanje z generativnim modelom. Ko uporabnik pošlje poizvedbo, sistem za iskanje iz zunanjega vira pridobi ustrezne dokumente ali podatke, te informacije pa nato dopolnijo vhodne podatke generativnega modela. Tako model lažje ustvari natančnejše in kontekstualno ustreznejše odgovore.

V sistemu RAG agent iz baze znanja pridobi ustrezne informacije ter jih uporabi za oblikovanje primernih odgovorov ali dejanj.

### Pristop RAG s korekcijo

Pristop RAG s korekcijo uporablja tehnike RAG za odpravljanje napak in izboljšanje natančnosti agentov UI. To vključuje:

1. **Tehnika pozivanja**: Uporaba posebnih pozivov za usmerjanje agenta pri pridobivanju ustreznih informacij.
2. **Orodje**: Izvajanje algoritmov in mehanizmov, ki agentu omogočajo, da oceni ustreznost pridobljenih informacij in pripravi natančne odgovore.
3. **Vrednotenje**: Nenehno ocenjevanje delovanja agenta in izvajanje prilagoditev za izboljšanje njegove natančnosti in učinkovitosti.

#### Primer: RAG s korekcijo pri iskalnem agentu

Predstavljajte si iskalnega agenta, ki za odgovarjanje na uporabniške poizvedbe pridobiva informacije s spleta. Pristop RAG s korekcijo bi lahko vključeval:

1. **Tehnika pozivanja**: Oblikovanje iskalnih poizvedb na podlagi uporabnikovega vnosa.
2. **Orodje**: Uporaba algoritmov za obdelavo naravnega jezika in strojno učenje za razvrščanje in filtriranje rezultatov iskanja.
3. **Vrednotenje**: Analiza povratnih informacij uporabnikov za prepoznavanje in odpravljanje netočnosti v pridobljenih informacijah.

### RAG s korekcijo pri Potovalnem agentu

RAG s korekcijo (Generiranje, podprto z iskanjem) izboljša zmožnost UI za pridobivanje in ustvarjanje informacij ter hkrati odpravljanje netočnosti. Poglejmo, kako lahko Potovalni agent uporabi pristop RAG s korekcijo za pripravo natančnejših in ustreznejših potovalnih priporočil.

To vključuje:

- **Tehnika pozivanja:** Uporaba posebnih pozivov za usmerjanje agenta pri pridobivanju ustreznih informacij.
- **Orodje:** Izvajanje algoritmov in mehanizmov, ki agentu omogočajo, da oceni ustreznost pridobljenih informacij in pripravi natančne odgovore.
- **Vrednotenje:** Nenehno ocenjevanje delovanja agenta in izvajanje prilagoditev za izboljšanje njegove natančnosti in učinkovitosti.

#### Koraki za uvedbo RAG s korekcijo pri Potovalnem agentu

1. **Začetna interakcija z uporabnikom**
   - Potovalni agent zbere začetne želje uporabnika, kot so cilj, datumi potovanja, proračun in interesi.
   - Primer:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Pridobivanje informacij**
   - Potovalni agent na podlagi uporabnikovih preferenc pridobi informacije o letih, nastanitvah, znamenitostih in restavracijah.
   - Primer:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Priprava začetnih priporočil**
   - Potovalni agent uporabi pridobljene informacije za pripravo prilagojenega načrta potovanja.
   - Primer:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Zbiranje povratnih informacij uporabnika**
   - Potovalni agent uporabnika prosi za mnenje o začetnih priporočilih.
   - Primer:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Postopek RAG s korekcijo**
   - **Tehnika pozivanja**: Potovalni agent na podlagi povratnih informacij uporabnika oblikuje nove iskalne poizvedbe.
     - Primer:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Orodje**: Potovalni agent uporabi algoritme za razvrščanje in filtriranje novih rezultatov iskanja ter pri tem na podlagi povratnih informacij uporabnika poudari njihovo ustreznost.
     - Primer:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vrednotenje**: Potovalni agent z analizo povratnih informacij uporabnika nenehno ocenjuje ustreznost in natančnost priporočil ter izvede potrebne prilagoditve.
     - Primer:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktičen primer

Tukaj je poenostavljen primer kode Python, ki pri Potovalnem agentu vključuje pristop RAG s korekcijo:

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

### Vnaprejšnje nalaganje konteksta

Vnaprejšnje nalaganje konteksta pomeni, da se v model pred obdelavo poizvedbe naložijo ustrezni kontekstualni podatki ali osnovne informacije. Tako ima model te informacije na voljo že od začetka, kar mu lahko pomaga ustvariti bolj informirane odgovore, ne da bi moral med postopkom pridobivati dodatne podatke.

Tukaj je poenostavljen primer, kako bi lahko bilo videti vnaprejšnje nalaganje konteksta za aplikacijo potovalnega agenta v Pythonu:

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

#### Razlaga

1. **Inicializacija (`__init__` metoda)**: Razred `TravelAgent` vnaprej naloži slovar z informacijami o priljubljenih destinacijah, kot so Pariz, Tokio, New York in Sydney. Slovar vključuje podrobnosti, kot so država, valuta, jezik in glavne znamenitosti posamezne destinacije.

2. **Pridobivanje informacij (`get_destination_info` metoda)**: Ko uporabnik poizveduje o določeni destinaciji, `get_destination_info` metoda pridobi ustrezne informacije iz vnaprej naloženega kontekstnega slovarja.

Z vnaprejšnjim nalaganjem konteksta se lahko aplikacija potovalnega agenta hitro odzove na uporabniške poizvedbe, ne da bi morala te informacije sproti pridobivati iz zunanjega vira. Tako je aplikacija učinkovitejša in odzivnejša.

### Začetna priprava načrta s ciljem pred iteracijami

Začetna priprava načrta s ciljem pomeni, da začnemo z jasno opredeljenim ciljem ali želenim rezultatom. Če ta cilj določimo vnaprej, ga lahko model med iterativnim postopkom uporablja kot vodilo. Tako vsaka iteracija prispeva k doseganju želenega rezultata, postopek pa postane učinkovitejši in bolj osredotočen.

Tukaj je primer, kako bi lahko potovalni agent v Pythonu pred iteracijami pripravil potovalni načrt s ciljem:

### Scenarij

Potovalni agent želi stranki načrtovati počitnice po meri. Cilj je ustvariti potovalni načrt, ki bo glede na želje in proračun stranke kar najbolj povečal njeno zadovoljstvo.

### Koraki

1. Določite želje in proračun stranke.
2. Na podlagi teh želja pripravite začetni načrt.
3. Z iteracijami izboljšujte načrt, da bo stranka z njim kar najbolj zadovoljna.

#### Koda Python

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

#### Razlaga kode

1. **Inicializacija (`__init__` metoda)**: Razred `TravelAgent` se inicializira s seznamom možnih destinacij, od katerih ima vsaka atribute, kot so ime, cena in vrsta dejavnosti.

2. **Začetna priprava načrta (`bootstrap_plan` metoda)**: Ta metoda ustvari začetni potovalni načrt na podlagi želja in proračuna stranke. Pregleda seznam destinacij in jih doda v načrt, če ustrezajo željam stranke in se prilegajo proračunu.

3. **Ujemanje z željami (`match_preferences` metoda)**: Ta metoda preveri, ali destinacija ustreza željam stranke.

4. **Iterativno izboljševanje načrta (`iterate_plan` metoda)**: Ta metoda izboljša začetni načrt tako, da poskuša vsako destinacijo v njem zamenjati z ustreznejšo, pri čemer upošteva želje stranke in proračunske omejitve.

5. **Izračun stroškov (`calculate_cost` metoda)**: Ta metoda izračuna skupne stroške trenutnega načrta, vključno z morebitno novo destinacijo.

#### Primer uporabe

- **Začetni načrt**: Potovalni agent ustvari začetni načrt na podlagi želje stranke po ogledih znamenitosti in proračuna v višini $2000.
- **Izboljšani načrt**: Potovalni agent iterativno izboljšuje načrt in ga prilagaja željam stranke ter njenemu proračunu.

Z začetno pripravo načrta z jasno opredeljenim ciljem (npr. kar največje zadovoljstvo stranke) in njegovim izboljševanjem z iteracijami lahko potovalni agent za stranko pripravi potovalni načrt po meri, ki je kar najbolj prilagojen njenim potrebam. Tako je potovalni načrt že od začetka skladen z željami in proračunom stranke, z vsako iteracijo pa se še izboljša.

### Uporaba LLM za ponovno razvrščanje in točkovanje

Veliki jezikovni modeli (LLM) se lahko uporabljajo za ponovno razvrščanje in točkovanje, tako da ocenjujejo ustreznost in kakovost pridobljenih dokumentov ali ustvarjenih odgovorov. Postopek poteka tako:

**Pridobivanje:** Začetni korak pridobivanja na podlagi poizvedbe poišče nabor dokumentov ali odgovorov, ki pridejo v poštev.

**Ponovno razvrščanje:** LLM oceni te kandidate in jih znova razvrsti glede na njihovo ustreznost in kakovost. Tako se najprej prikažejo najprimernejše in najkakovostnejše informacije.

**Točkovanje:** LLM vsakemu kandidatu dodeli oceno, ki odraža njegovo ustreznost in kakovost. To pomaga izbrati najboljši odgovor ali dokument za uporabnika.

Z uporabo LLM za ponovno razvrščanje in točkovanje lahko sistem zagotovi natančnejše informacije, ki so bolje prilagojene kontekstu, ter tako izboljša splošno uporabniško izkušnjo.

Tukaj je primer, kako bi lahko potovalni agent uporabil veliki jezikovni model (LLM) za ponovno razvrščanje in točkovanje potovalnih destinacij glede na želje uporabnika v Pythonu:

#### Scenarij – potovanje glede na želje

Potovalni agent želi stranki priporočiti najprimernejše potovalne destinacije glede na njene želje. LLM bo pomagal znova razvrstiti destinacije in jim dodeliti ocene, da bodo prikazane najustreznejše možnosti.

#### Koraki:

1. Zberite želje uporabnika.
2. Pridobite seznam možnih potovalnih destinacij.
3. Z LLM znova razvrstite destinacije in jim dodelite ocene glede na želje uporabnika.

Tukaj je prikazano, kako lahko prejšnji primer prilagodite za uporabo storitve Azure OpenAI:

#### Zahteve

1. Potrebujete naročnino na Azure.
2. Ustvarite vir Azure OpenAI in pridobite ključ API.

#### Primer kode Python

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

#### Razlaga kode – Preference Booker

1. **Inicializacija**: Razred `TravelAgent` se inicializira s seznamom možnih potovalnih destinacij, od katerih ima vsaka atribute, kot sta ime in opis.

2. **Pridobivanje priporočil (`get_recommendations` metoda)**: Ta metoda na podlagi uporabnikovih želja pripravi poziv za storitev Azure OpenAI in pošlje zahtevo HTTP POST API-ju Azure OpenAI, da pridobi znova razvrščene destinacije z dodeljenimi ocenami.

3. **Ustvarjanje poziva (`generate_prompt` metoda)**: Ta metoda sestavi poziv za Azure OpenAI, ki vključuje uporabnikove želje in seznam destinacij. Poziv usmerja model, da destinacije znova razvrsti in jim dodeli ocene glede na podane želje.

4. **Klic API-ja**: Knjižnica `requests` se uporablja za pošiljanje zahteve HTTP POST na končno točko API-ja Azure OpenAI. Odgovor vsebuje znova razvrščene destinacije z dodeljenimi ocenami.

5. **Primer uporabe**: Potovalni agent zbere želje uporabnika (npr. zanimanje za oglede znamenitosti in raznoliko kulturo) ter uporabi storitev Azure OpenAI za pridobivanje znova razvrščenih priporočil za potovalne destinacije z dodeljenimi ocenami.

Ne pozabite zamenjati `your_azure_openai_api_key` z dejanskim ključem API za Azure OpenAI in `https://your-endpoint.com/...` z dejanskim URL-jem končne točke vaše uvedbe Azure OpenAI.

Z uporabo LLM za ponovno razvrščanje in točkovanje lahko potovalni agent strankam ponudi bolj prilagojena in ustrezna potovalna priporočila ter tako izboljša njihovo celotno izkušnjo.

### RAG: tehnika pozivanja ali orodje

Generiranje, podprto s pridobivanjem (RAG) je lahko pri razvoju agentov umetne inteligence tako tehnika pozivanja kot tudi orodje. Če razumete razliko med njima, lahko RAG v svojih projektih uporabite učinkoviteje.

#### RAG kot tehnika pozivanja

**Kaj je to?**

- Kot tehnika pozivanja RAG vključuje oblikovanje specifičnih poizvedb ali pozivov, ki usmerjajo pridobivanje ustreznih informacij iz obsežnega korpusa ali zbirke podatkov. Te informacije se nato uporabijo za ustvarjanje odgovorov ali izvajanje dejanj.

**Kako deluje:**

1. **Oblikovanje pozivov**: Na podlagi trenutne naloge ali uporabnikovega vnosa sestavite dobro strukturirane pozive ali poizvedbe.
2. **Pridobivanje informacij**: S pozivi poiščite ustrezne podatke v obstoječi bazi znanja ali naboru podatkov.
3. **Ustvarjanje odgovora**: Združite pridobljene informacije z generativnimi modeli umetne inteligence, da ustvarite celovit in skladen odgovor.

**Primer pri potovalnem agentu**:

- Vnos uporabnika: »Obiskati želim muzeje v Parizu.«
- Poziv: »Poišči najboljše muzeje v Parizu.«
- Pridobljene informacije: podrobnosti o muzeju Louvre, muzeju Musée d'Orsay itd.
- Ustvarjeni odgovor: »Tukaj je nekaj najboljših muzejev v Parizu: muzej Louvre, Musée d'Orsay in Centre Pompidou.«

#### RAG kot orodje

**Kaj je to?**

- Kot orodje je RAG integriran sistem, ki avtomatizira pridobivanje informacij in ustvarjanje odgovorov. Razvijalcem tako olajša uvedbo kompleksnih funkcionalnosti umetne inteligence, ne da bi morali ročno oblikovati poziv za vsako poizvedbo.

**Kako deluje:**

1. **Integracija**: Vgradite RAG v arhitekturo agenta umetne inteligence, da bo ta samodejno opravljal naloge pridobivanja informacij in ustvarjanja odgovorov.
2. **Avtomatizacija**: Orodje upravlja celoten postopek, od prejema uporabniškega vnosa do ustvarjanja končnega odgovora, ne da bi za vsak korak potrebovalo izrecne pozive.
3. **Učinkovitost**: Izboljša delovanje agenta, saj poenostavi postopek pridobivanja informacij in ustvarjanja odgovorov ter omogoča hitrejše in natančnejše odzive.

**Primer pri potovalnem agentu**:

- Vnos uporabnika: »Obiskati želim muzeje v Parizu.«
- Orodje RAG: samodejno pridobi informacije o muzejih in ustvari odgovor.
- Ustvarjeni odgovor: »Tukaj je nekaj najboljših muzejev v Parizu: muzej Louvre, Musée d'Orsay in Centre Pompidou.«

### Primerjava

| Vidik                 | Tehnika pozivanja                                        | Orodje                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ročno ali samodejno**| Ročno oblikovanje pozivov za vsako poizvedbo.               | Avtomatiziran postopek pridobivanja informacij in ustvarjanja odgovorov.       |
| **Nadzor**            | Omogoča večji nadzor nad postopkom pridobivanja informacij.             | Poenostavi in avtomatizira pridobivanje informacij ter ustvarjanje odgovorov.|
| **Prilagodljivost**        | Omogoča prilagajanje pozivov posebnim potrebam.      | Učinkovitejše pri uvedbah v velikem obsegu.       |
| **Kompleksnost**         | Zahteva oblikovanje in prilagajanje pozivov.                  | Lažje jo je vključiti v arhitekturo agenta umetne inteligence. |

### Praktični primeri

**Primer tehnike pozivanja:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Primer orodja:**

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

### Vrednotenje ustreznosti

Vrednotenje ustreznosti je ključen vidik delovanja agenta umetne inteligence. Zagotavlja, da so informacije, ki jih agent pridobi in ustvari, primerne, točne in uporabne za uporabnika. Oglejmo si, kako vrednotiti ustreznost pri agentih umetne inteligence, vključno s praktičnimi primeri in tehnikami.

#### Ključni pojmi pri vrednotenju ustreznosti

1. **Zavedanje konteksta**:
   - Agent mora razumeti kontekst uporabnikove poizvedbe, da lahko pridobi in ustvari ustrezne informacije.
   - Primer: Če uporabnik vpraša po »najboljših restavracijah v Parizu«, mora agent upoštevati njegove želje, kot sta vrsta kulinarike in proračun.

2. **Točnost**:
   - Informacije, ki jih posreduje agent, morajo biti dejansko pravilne in posodobljene.
   - Primer: Priporočanje trenutno odprtih restavracij z dobrimi ocenami namesto zastarelih ali zaprtih možnosti.

3. **Namen uporabnika**:
   - Agent mora sklepati o namenu uporabnika na podlagi poizvedbe in tako zagotoviti najprimernejše informacije.
   - Primer: Če uporabnik išče »cenovno ugodne hotele«, mora agent dati prednost ugodnim možnostim.

4. **Povratna zanka**:
   - Z nenehnim zbiranjem in analiziranjem povratnih informacij uporabnikov lahko agent izboljšuje postopek vrednotenja ustreznosti.
   - Primer: Upoštevanje ocen uporabnikov in povratnih informacij o prejšnjih priporočilih za izboljšanje prihodnjih odgovorov.

#### Praktične tehnike za vrednotenje ustreznosti

1. **Točkovanje ustreznosti**:
   - Vsakemu pridobljenemu elementu dodelite oceno ustreznosti glede na to, kako dobro se ujema z uporabnikovo poizvedbo in željami.
   - Primer:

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

2. **Filtriranje in razvrščanje**:
   - Odstranite neustrezne elemente, preostale pa razvrstite glede na njihove ocene ustreznosti.
   - Primer:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Obdelava naravnega jezika (NLP)**:
   - Uporabite tehnike NLP za razumevanje uporabnikove poizvedbe in pridobivanje ustreznih informacij.
   - Primer:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Vključevanje povratnih informacij uporabnikov**:
   - Zbirajte povratne informacije uporabnikov o posredovanih priporočilih in jih uporabite za prilagajanje prihodnjih ocen ustreznosti.
   - Primer:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Primer: vrednotenje ustreznosti pri potovalnem agentu

Tukaj je praktičen primer, kako lahko Travel Agent vrednoti ustreznost potovalnih priporočil:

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

### Iskanje z upoštevanjem namena

Iskanje z upoštevanjem namena vključuje razumevanje in razlago skritega razloga ali cilja uporabnikove poizvedbe, da bi pridobili in ustvarili najprimernejše in najuporabnejše informacije. Ta pristop presega zgolj ujemanje ključnih besed in se osredotoča na razumevanje dejanskih potreb in konteksta uporabnika.

#### Ključni pojmi pri iskanju z upoštevanjem namena

1. **Razumevanje namena uporabnika**:
   - Namen uporabnika lahko razvrstimo v tri glavne vrste: informacijski, navigacijski in transakcijski.
     - **Informacijski namen**: Uporabnik išče informacije o neki temi (npr. »Kateri so najboljši muzeji v Parizu?«).
     - **Navigacijski namen**: Uporabnik želi odpreti določeno spletno mesto ali stran (npr. »Uradna spletna stran muzeja Louvre«).
     - **Transakcijski namen**: Uporabnik želi opraviti transakcijo, na primer rezervirati let ali nekaj kupiti (npr. »Rezerviraj let v Pariz«).

2. **Zavedanje konteksta**:
   - Analiza konteksta uporabnikove poizvedbe pomaga natančno prepoznati njegov namen. Pri tem je treba upoštevati prejšnje interakcije, uporabnikove želje in podrobnosti trenutne poizvedbe.

3. **Obdelava naravnega jezika (NLP)**:
   - Tehnike NLP se uporabljajo za razumevanje in razlago poizvedb uporabnikov v naravnem jeziku. To vključuje naloge, kot so prepoznavanje entitet, analiza sentimenta in razčlenjevanje poizvedb.

4. **Personalizacija**:
   - S prilagajanjem rezultatov iskanja na podlagi zgodovine, želja in povratnih informacij uporabnika se poveča ustreznost pridobljenih informacij.

#### Praktični primer: iskanje z upoštevanjem namena pri potovalnem agentu

Oglejmo si potovalnega agenta kot primer uporabe iskanja z upoštevanjem namena.

1. **Zbiranje uporabniških nastavitev**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Razumevanje uporabnikovega namena**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Zavedanje konteksta**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Iskanje in prilagajanje rezultatov**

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

5. **Primer uporabe**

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

## 4. Ustvarjanje kode kot orodje

Agenti za ustvarjanje kode uporabljajo modele umetne inteligence za pisanje in izvajanje kode, s katero rešujejo zapletene probleme in avtomatizirajo opravila.

### Agenti za ustvarjanje kode

Agenti za ustvarjanje kode uporabljajo generativne modele umetne inteligence za pisanje in izvajanje kode. Ti agenti lahko rešujejo zapletene probleme, avtomatizirajo opravila in zagotavljajo dragocene vpoglede z ustvarjanjem in izvajanjem kode v različnih programskih jezikih.

#### Praktične uporabe

1. **Samodejno ustvarjanje kode**: Ustvarjanje delčkov kode za določena opravila, kot so analiza podatkov, zajemanje podatkov s spleta ali strojno učenje.
2. **SQL kot RAG**: Uporaba poizvedb SQL za pridobivanje in obdelavo podatkov iz podatkovnih zbirk.
3. **Reševanje problemov**: Ustvarjanje in izvajanje kode za reševanje določenih problemov, kot sta optimizacija algoritmov ali analiza podatkov.

#### Primer: agent za ustvarjanje kode za analizo podatkov

Predstavljajte si, da snujete agenta za ustvarjanje kode. Deloval bi lahko takole:

1. **Opravilo**: Analizirati nabor podatkov, da bi prepoznali trende in vzorce.
2. **Koraki**:
   - Naložite nabor podatkov v orodje za analizo podatkov.
   - Ustvarite poizvedbe SQL za filtriranje in združevanje podatkov.
   - Izvedite poizvedbe in pridobite rezultate.
   - Rezultate uporabite za pripravo vizualizacij in vpogledov.
3. **Potrebni viri**: Dostop do nabora podatkov, orodja za analizo podatkov in zmožnosti SQL.
4. **Izkušnje**: Uporabite rezultate preteklih analiz za izboljšanje natančnosti in ustreznosti prihodnjih analiz.

### Primer: agent za ustvarjanje kode za potovalnega agenta

V tem primeru bomo zasnovali agenta za ustvarjanje kode, Travel Agent, ki bo uporabnikom pomagal načrtovati potovanja z ustvarjanjem in izvajanjem kode. Ta agent lahko obravnava opravila, kot so pridobivanje možnosti potovanja, filtriranje rezultatov in sestavljanje načrta potovanja z uporabo generativne umetne inteligence.

#### Pregled agenta za ustvarjanje kode

1. **Zbiranje uporabniških nastavitev**: Zbira uporabniške vnose, kot so cilj potovanja, datumi potovanja, proračun in zanimanja.
2. **Ustvarjanje kode za pridobivanje podatkov**: Ustvarja delčke kode za pridobivanje podatkov o letih, hotelih in znamenitostih.
3. **Izvajanje ustvarjene kode**: Izvaja ustvarjeno kodo za pridobivanje sprotnih informacij.
4. **Ustvarjanje načrta potovanja**: Pridobljene podatke združi v prilagojen načrt potovanja.
5. **Prilagajanje na podlagi povratnih informacij**: Prejema povratne informacije uporabnikov in po potrebi znova ustvari kodo, da izboljša rezultate.

#### Postopna izvedba

1. **Zbiranje uporabniških nastavitev**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Ustvarjanje kode za pridobivanje podatkov**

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

3. **Izvajanje ustvarjene kode**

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

4. **Ustvarjanje načrta potovanja**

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

5. **Prilagajanje na podlagi povratnih informacij**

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

### Izkoriščanje zavedanja okolja in sklepanja

Uporaba sheme tabele lahko bistveno izboljša ustvarjanje poizvedb, saj omogoča izkoriščanje zavedanja okolja in sklepanja.

Tukaj je primer, kako je to mogoče izvesti:

1. **Razumevanje sheme**: Sistem bo razumel shemo tabele in te informacije uporabil kot podlago za ustvarjanje poizvedb.
2. **Prilagajanje na podlagi povratnih informacij**: Sistem bo na podlagi povratnih informacij prilagodil uporabniške nastavitve in sklepal, katera polja v shemi je treba posodobiti.
3. **Ustvarjanje in izvajanje poizvedb**: Sistem bo ustvaril in izvedel poizvedbe za pridobivanje posodobljenih podatkov o letih in hotelih na podlagi novih nastavitev.

Tukaj je posodobljen primer kode Python, ki vključuje te zamisli:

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

#### Pojasnilo – rezervacija na podlagi povratnih informacij

1. **Zavedanje sheme**: Slovar `schema` določa, kako je treba prilagoditi nastavitve. Vključuje polja, kot sta `favorites` in `avoid`, z ustreznimi prilagoditvami.
2. **Prilagajanje nastavitev (`adjust_based_on_feedback` metoda)**: Ta metoda prilagodi nastavitve na podlagi povratnih informacij uporabnika in sheme.
3. **Prilagoditve na podlagi okolja (`adjust_based_on_environment` metoda)**: Ta metoda prilagodi nastavitve glede na shemo in povratne informacije.
4. **Ustvarjanje in izvajanje poizvedb**: Sistem ustvari kodo za pridobivanje posodobljenih podatkov o letih in hotelih na podlagi prilagojenih nastavitev ter simulira izvajanje teh poizvedb.
5. **Ustvarjanje načrta potovanja**: Sistem ustvari posodobljen načrt potovanja na podlagi novih podatkov o letih, hotelih in znamenitostih.

Če sistem upošteva okolje in sklepa na podlagi sheme, lahko ustvarja natančnejše in ustreznejše poizvedbe, kar vodi do boljših priporočil za potovanja in bolj prilagojene uporabniške izkušnje.

### Uporaba SQL kot generiranja z razširjenim pridobivanjem (RAG) tehnika

SQL (strukturirani poizvedovalni jezik) je zmogljivo orodje za delo s podatkovnimi zbirkami. Če se uporablja kot del pristopa generiranja z razširjenim pridobivanjem (RAG) lahko SQL pridobiva ustrezne podatke iz podatkovnih zbirk za informiranje in ustvarjanje odgovorov ali dejanj agentov umetne inteligence. Oglejmo si, kako je mogoče SQL uporabiti kot tehniko RAG v okviru agenta Travel Agent.

#### Ključni pojmi

1. **Delo s podatkovno zbirko**:
   - SQL se uporablja za poizvedovanje po podatkovnih zbirkah, pridobivanje ustreznih informacij in obdelavo podatkov.
   - Primer: pridobivanje podrobnosti o letih, informacij o hotelih in znamenitostih iz podatkovne zbirke za potovanja.

2. **Integracija z RAG**:
   - Poizvedbe SQL se ustvarijo na podlagi uporabnikovega vnosa in nastavitev.
   - Pridobljeni podatki se nato uporabijo za ustvarjanje prilagojenih priporočil ali dejanj.

3. **Dinamično ustvarjanje poizvedb**:
   - Agent umetne inteligence ustvarja dinamične poizvedbe SQL glede na kontekst in potrebe uporabnika.
   - Primer: prilagajanje poizvedb SQL za filtriranje rezultatov glede na proračun, datume in zanimanja.

#### Uporabe

- **Samodejno ustvarjanje kode**: Ustvarjanje delčkov kode za določena opravila.
- **SQL kot RAG**: Uporaba poizvedb SQL za obdelavo podatkov.
- **Reševanje problemov**: Ustvarjanje in izvajanje kode za reševanje problemov.

**Primer**:
Agent za analizo podatkov:

1. **Opravilo**: Analizirati nabor podatkov in poiskati trende.
2. **Koraki**:
   - Naložiti nabor podatkov.
   - Ustvariti poizvedbe SQL za filtriranje podatkov.
   - Izvesti poizvedbe in pridobiti rezultate.
   - Ustvariti vizualizacije in vpoglede.
3. **Viri**: Dostop do nabora podatkov, zmožnosti SQL.
4. **Izkušnje**: Uporabiti pretekle rezultate za izboljšanje prihodnjih analiz.

#### Praktični primer: uporaba SQL v agentu Travel Agent

1. **Zbiranje uporabniških nastavitev**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Ustvarjanje poizvedb SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Izvajanje poizvedb SQL**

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

4. **Ustvarjanje priporočil**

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

#### Primeri poizvedb SQL

1. **Poizvedba za lete**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Poizvedba za hotele**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Poizvedba za znamenitosti**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Z uporabo SQL kot dela tehnike generiranja z razširjenim pridobivanjem (RAG) lahko agenti umetne inteligence, kot je Travel Agent, dinamično pridobivajo in uporabljajo ustrezne podatke za zagotavljanje natančnih in prilagojenih priporočil.

### Primer metakognicije

Za prikaz izvedbe metakognicije ustvarimo preprostega agenta, ki *razmišlja o svojem procesu odločanja* med reševanjem problema. V tem primeru bomo izdelali sistem, v katerem agent poskuša izbrati najboljši hotel, nato pa oceni svoje sklepanje in prilagodi strategijo, kadar naredi napake ali sprejme neoptimalne odločitve.

To bomo simulirali s preprostim primerom, v katerem agent izbere hotel na podlagi kombinacije cene in kakovosti, vendar nato »razmisli« o svojih odločitvah in se ustrezno prilagodi.

#### Kako je to primer metakognicije:

1. **Začetna odločitev**: Agent bo izbral najcenejši hotel, ne da bi upošteval vpliv kakovosti.
2. **Razmislek in ocena**: Po začetni izbiri bo agent na podlagi povratnih informacij uporabnika preveril, ali je hotel »slaba« izbira. Če ugotovi, da je bila kakovost hotela prenizka, bo ponovno premislil o svojem sklepanju.
3. **Prilagajanje strategije**: Agent na podlagi razmisleka prilagodi svojo strategijo in preide z »najcenejšega« na »highest_quality«, s čimer izboljša postopek odločanja v prihodnjih ponovitvah.

Tukaj je primer:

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

#### Zmožnosti metakognicije agentov

Ključno je, da agent lahko:
- oceni svoje pretekle izbire in postopek odločanja.
- na podlagi tega razmisleka prilagodi svojo strategijo – to je metakognicija v praksi.

To je preprosta oblika metakognicije, pri kateri lahko sistem prilagodi svoj postopek sklepanja na podlagi notranjih povratnih informacij.

### Zaključek

Metakognicija je zmogljivo orodje, ki lahko bistveno izboljša zmožnosti agentov umetne inteligence. Z vključitvijo metakognitivnih procesov lahko zasnujete inteligentnejše, prilagodljivejše in učinkovitejše agente. Z dodatnimi viri lahko še bolje raziščete fascinantni svet metakognicije pri agentih umetne inteligence.

### Imate še vprašanja o oblikovnem vzorcu metakognicije?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) in spoznajte druge udeležence, udeležite se uradnih ur ter dobite odgovore na vprašanja o agentih umetne inteligence.

## Prejšnja lekcija

[Oblikovni vzorec večagentnega sistema](../08-multi-agent/README.md)

## Naslednja lekcija

[Agenti umetne inteligence v produkciji](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->