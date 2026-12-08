[![Zasnova večagentnega sistema](../../../translated_images/sl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_
# Metakognicija pri agentih umetne inteligence

## Uvod

[Beležnica Python](./code_samples/09-python-agent-framework.ipynb) se izvaja v projektu Foundry z uporabo prijave prek CLI-ja. Upoštevajte [navodila za nastavitev tečaja](../00-course-setup/README.md#verify-your-setup); ključ API, prikazan v ločenem spodnjem primeru, za beležnico ni potreben.

Dobrodošli v lekciji o metakogniciji pri agentih umetne inteligence! To poglavje je namenjeno začetnikom, ki jih zanima, kako lahko agenti umetne inteligence razmišljajo o svojih miselnih procesih. Ob koncu te lekcije boste razumeli ključne pojme in poznali praktične primere za uporabo metakognicije pri zasnovi agentov umetne inteligence.

## Cilji učenja

Po zaključku te lekcije boste znali:

1. Razumeti posledice zank sklepanja v definicijah agentov.
2. Uporabiti tehnike načrtovanja in vrednotenja za pomoč agentom, ki se samopopravljajo.
3. Ustvariti lastne agente, ki lahko spreminjajo kodo za izvajanje nalog.

## Uvod v metakognicijo

Metakognicija se nanaša na kognitivne procese višjega reda, ki vključujejo razmišljanje o lastnem razmišljanju. Pri agentih umetne inteligence to pomeni, da lahko vrednotijo in prilagajajo svoja dejanja na podlagi samozavedanja in preteklih izkušenj. Metakognicija ali »razmišljanje o razmišljanju« je pomemben pojem pri razvoju agentnih sistemov umetne inteligence. Vključuje zavedanje sistemov umetne inteligence o njihovih lastnih notranjih procesih ter zmožnost spremljanja, uravnavanja in ustreznega prilagajanja njihovega vedenja. Podobno kot mi, ko začutimo vzdušje v prostoru ali si ogledamo težavo. To samozavedanje lahko sistemom umetne inteligence pomaga pri sprejemanju boljših odločitev, prepoznavanju napak in izboljševanju njihove učinkovitosti skozi čas – s tem pa nas znova povezuje s Turingovim testom in razpravo o tem, ali bo umetna inteligenca prevzela nadzor.

V kontekstu agentnih sistemov umetne inteligence lahko metakognicija pomaga pri reševanju več izzivov, kot so:
- Transparentnost: Zagotavljanje, da sistemi umetne inteligence znajo pojasniti svoje sklepanje in odločitve.
- Sklepanje: Izboljšanje sposobnosti sistemov umetne inteligence za sintezo informacij in sprejemanje utemeljenih odločitev.
- Prilagajanje: Omogočanje sistemom umetne inteligence, da se prilagodijo novim okoljem in spreminjajočim se razmeram.
- Zaznavanje: Izboljšanje natančnosti sistemov umetne inteligence pri prepoznavanju in razlagi podatkov iz njihovega okolja.

### Kaj je metakognicija?

Metakognicija ali »razmišljanje o razmišljanju« je kognitivni proces višjega reda, ki vključuje samozavedanje in samouravnavanje lastnih kognitivnih procesov. Na področju umetne inteligence metakognicija agentom omogoča vrednotenje in prilagajanje njihovih strategij in dejanj, kar izboljšuje njihove zmožnosti reševanja problemov in sprejemanja odločitev. Z razumevanjem metakognicije lahko zasnujete agente umetne inteligence, ki niso le pametnejši, temveč tudi bolj prilagodljivi in učinkoviti. Pri resnični metakogniciji bi videli, da umetna inteligenca izrecno razmišlja o svojem lastnem sklepanju.

Primer: »Dal sem prednost cenejšim letom, ker … Morda zamujam neposredne lete, zato bom to še enkrat preveril.«.
Sledenje temu, kako ali zakaj je izbral določeno pot.
- Opažanje, da je delal napake, ker se je preveč zanašal na uporabnikove preference iz prejšnjega primera, zato spremeni svojo strategijo odločanja, ne le končnega priporočila.
- Prepoznavanje vzorcev, kot je: »Kadar koli vidim, da uporabnik omeni ‘preveliko gnečo’, ne smem zgolj odstraniti določenih znamenitosti, ampak moram tudi ugotoviti, da je moj način izbiranja ‘najboljših znamenitosti’ pomanjkljiv, če jih vedno razvrščam po priljubljenosti.«

### Pomen metakognicije pri agentih umetne inteligence

Metakognicija ima pri zasnovi agentov umetne inteligence ključno vlogo iz več razlogov:

![Pomen metakognicije](../../../translated_images/sl/importance-of-metacognition.b381afe9aae352f7.webp)

- Samorefleksija: Agenti lahko ocenijo lastno učinkovitost in prepoznajo področja za izboljšave.
- Prilagodljivost: Agenti lahko spreminjajo svoje strategije na podlagi preteklih izkušenj in spreminjajočih se okolij.
- Odpravljanje napak: Agenti lahko samostojno zaznajo in odpravijo napake, kar vodi do natančnejših rezultatov.
- Upravljanje virov: Agenti lahko z načrtovanjem in vrednotenjem svojih dejanj optimizirajo uporabo virov, kot sta čas in računska moč.

## Sestavni deli agenta umetne inteligence

Preden se poglobimo v metakognitivne procese, je pomembno razumeti osnovne sestavne dele agenta umetne inteligence. Agent umetne inteligence običajno sestavljajo:

- Persona: Osebnost in značilnosti agenta, ki določajo, kako komunicira z uporabniki.
- Orodja: Zmožnosti in funkcije, ki jih agent lahko izvaja.
- Veščine: Znanje in strokovno znanje, ki ga ima agent.

Ti sestavni deli skupaj tvorijo »enoto strokovnega znanja«, ki lahko izvaja določene naloge.

**Primer**:
Predstavljajte si potovalnega agenta, storitev z agenti, ki ne le načrtuje vaše počitnice, temveč svojo pot prilagaja tudi na podlagi podatkov v realnem času in preteklih izkušenj strank s potovanji.

### Primer: Metakognicija v storitvi potovalnega agenta

Predstavljajte si, da zasnujete storitev potovalnega agenta, ki jo poganja umetna inteligenca. Ta agent, »Travel Agent«, uporabnikom pomaga pri načrtovanju počitnic. Za vključitev metakognicije mora Travel Agent vrednotiti in prilagajati svoja dejanja na podlagi samozavedanja in preteklih izkušenj. Tako bi lahko metakognicija vplivala na njegovo delovanje:

#### Trenutna naloga

Trenutna naloga je pomagati uporabniku načrtovati potovanje v Pariz.

#### Koraki za dokončanje naloge

1. **Zbiranje uporabnikovih preferenc**: Uporabnika vprašajte o datumih potovanja, proračunu, interesih (npr. muzeji, kulinarika, nakupovanje) in morebitnih posebnih zahtevah.
2. **Pridobivanje informacij**: Poiščite možnosti letov, nastanitev, znamenitosti in restavracij, ki ustrezajo uporabnikovim preferencam.
3. **Priprava priporočil**: Pripravite prilagojen načrt potovanja s podrobnostmi o letih, rezervacijami hotelov in predlaganimi dejavnostmi.
4. **Prilagajanje na podlagi povratnih informacij**: Uporabnika prosite za povratne informacije o priporočilih in izvedite potrebne prilagoditve.

#### Potrebni viri

- Dostop do podatkovnih zbirk za rezervacijo letov in hotelov.
- Informacije o pariških znamenitostih in restavracijah.
- Podatki o povratnih informacijah uporabnikov iz preteklih interakcij.

#### Izkušnje in samorefleksija

Travel Agent uporablja metakognicijo za vrednotenje svoje učinkovitosti in učenje iz preteklih izkušenj. Na primer:

1. **Analiza povratnih informacij uporabnikov**: Travel Agent pregleda povratne informacije uporabnikov in ugotovi, katera priporočila so bila dobro sprejeta in katera ne. Temu ustrezno prilagodi prihodnje predloge.
2. **Prilagodljivost**: Če je uporabnik v preteklosti omenil, da ne mara gneče, Travel Agent v prihodnje ne bo priporočal priljubljenih turističnih znamenitosti v času največje obiskanosti.
3. **Odpravljanje napak**: Če je Travel Agent v pretekli rezervaciji naredil napako, na primer predlagal hotel, ki je bil že polno zaseden, se nauči, da mora pred pripravo priporočil natančneje preveriti razpoložljivost.

#### Praktični primer za razvijalce

Tukaj je poenostavljen primer, kako bi lahko bila videti koda za Travel Agent, ki vključuje metakognicijo:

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

- **Samorefleksija**: Agenti lahko analizirajo svojo učinkovitost in prepoznajo področja za izboljšave.
- **Prilagodljivost**: Agenti lahko spreminjajo strategije na podlagi povratnih informacij in spreminjajočih se razmer.
- **Odpravljanje napak**: Agenti lahko samostojno zaznajo in odpravijo napake.
- **Upravljanje virov**: Agenti lahko optimizirajo porabo virov, kot sta čas in računska moč.

Z vključitvijo metakognicije lahko Travel Agent pripravi bolj prilagojena in natančna priporočila za potovanja ter tako izboljša celotno uporabniško izkušnjo.

---

## 2. Načrtovanje pri agentih

Načrtovanje je ključni del vedenja agenta umetne inteligence. Vključuje opredelitev korakov, potrebnih za dosego cilja, ob upoštevanju trenutnega stanja, virov in morebitnih ovir.

### Elementi načrtovanja

- **Trenutna naloga**: Jasno opredelite nalogo.
- **Koraki za dokončanje naloge**: Nalogo razdelite na obvladljive korake.
- **Potrebni viri**: Določite potrebne vire.
- **Izkušnje**: Pri načrtovanju uporabite pretekle izkušnje.

**Primer**:
Tukaj so koraki, ki jih mora izvesti Travel Agent, da uporabniku učinkovito pomaga načrtovati potovanje:

### Koraki za Travel Agent

1. **Zbiranje uporabnikovih preferenc**
   - Uporabnika prosite za podrobnosti o datumih potovanja, proračunu, interesih in morebitnih posebnih zahtevah.
   - Primeri: »Kdaj nameravate potovati?« »Kakšen je vaš proračun?« »Katere dejavnosti so vam všeč na počitnicah?«

2. **Pridobivanje informacij**
   - Na podlagi uporabnikovih preferenc poiščite ustrezne možnosti za potovanje.
   - **Leti**: Poiščite razpoložljive lete znotraj uporabnikovega proračuna in v želenih terminih potovanja.
   - **Nastanitve**: Poiščite hotele ali nepremičnine za najem, ki ustrezajo uporabnikovim preferencam glede lokacije, cene in opreme.
   - **Znamenitosti in restavracije**: Določite priljubljene znamenitosti, dejavnosti in restavracije, ki ustrezajo uporabnikovim interesom.

3. **Priprava priporočil**
   - Zbrane informacije sestavite v prilagojen načrt potovanja.
   - Navedite podrobnosti, kot so možnosti letov, rezervacije hotelov in predlagane dejavnosti, pri čemer priporočila prilagodite uporabnikovim preferencam.

4. **Predstavitev načrta potovanja uporabniku**
   - Predlagani načrt potovanja delite z uporabnikom, da ga pregleda.
   - Primer: »Tukaj je predlagani načrt vašega potovanja v Pariz. Vključuje podrobnosti o letih, hotelske rezervacije ter seznam priporočenih dejavnosti in restavracij. Sporočite mi, kaj menite!«

5. **Zbiranje povratnih informacij**
   - Uporabnika prosite za povratne informacije o predlaganem načrtu potovanja.
   - Primeri: »So vam možnosti letov všeč?« »Ali hotel ustreza vašim potrebam?« »Bi želeli kakšno dejavnost dodati ali odstraniti?«

6. **Prilagajanje na podlagi povratnih informacij**
   - Načrt potovanja spremenite na podlagi uporabnikovih povratnih informacij.
   - Po potrebi spremenite priporočila za lete, nastanitve in dejavnosti, da bodo bolje ustrezala uporabnikovim preferencam.

7. **Končna potrditev**
   - Posodobljeni načrt potovanja predstavite uporabniku v končno potrditev.
   - Primer: »Izvedel sem prilagoditve na podlagi vaših povratnih informacij. Tukaj je posodobljeni načrt potovanja. Je vse videti v redu?«

8. **Rezervacija in potrditev**
   - Ko uporabnik odobri načrt potovanja, nadaljujte z rezervacijo letov, nastanitev in vseh vnaprej načrtovanih dejavnosti.
   - Uporabniku pošljite podrobnosti potrditve.

9. **Nadaljnja podpora**
   - Uporabniku ostanite na voljo za pomoč pri morebitnih spremembah ali dodatnih zahtevah pred potovanjem in med njim.
   - Primer: »Če boste med potovanjem potrebovali dodatno pomoč, se lahko kadar koli obrnete name!«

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

## 3. Sistem korektivnega RAG

Najprej začnimo z razumevanjem razlike med orodjem RAG in predhodnim nalaganjem konteksta

![RAG v primerjavi z nalaganjem konteksta](../../../translated_images/sl/rag-vs-context.9eae588520c00921.webp)

### Generiranje, podprto s pridobivanjem (RAG)

RAG združuje sistem za pridobivanje informacij z generativnim modelom. Ko uporabnik odda poizvedbo, sistem za pridobivanje iz zunanjega vira pridobi ustrezne dokumente ali podatke, te pridobljene informacije pa uporabijo za razširitev vhodnih podatkov generativnega modela. Tako lahko model pripravi natančnejše in kontekstualno ustreznejše odgovore.

V sistemu RAG agent pridobi ustrezne informacije iz baze znanja in jih uporabi za pripravo ustreznih odgovorov ali dejanj.

### Pristop korektivnega RAG

Pristop korektivnega RAG se osredotoča na uporabo tehnik RAG za popravljanje napak in izboljšanje natančnosti agentov umetne inteligence. Vključuje:

1. **Tehnika pozivanja**: Uporaba posebnih pozivov za usmerjanje agenta pri pridobivanju ustreznih informacij.
2. **Orodje**: Uvedba algoritmov in mehanizmov, ki agentu omogočajo, da oceni ustreznost pridobljenih informacij in pripravi natančne odgovore.
3. **Vrednotenje**: Nenehno ocenjevanje učinkovitosti agenta ter izvajanje prilagoditev za izboljšanje njegove natančnosti in učinkovitosti.

#### Primer: Korektivni RAG v iskalnem agentu

Oglejmo si iskalnega agenta, ki pridobiva informacije s spleta, da odgovarja na uporabniške poizvedbe. Pristop korektivnega RAG bi lahko vključeval:

1. **Tehnika pozivanja**: Oblikovanje iskalnih poizvedb na podlagi uporabnikovega vnosa.
2. **Orodje**: Uporaba algoritmov za obdelavo naravnega jezika in strojno učenje za razvrščanje in filtriranje rezultatov iskanja.
3. **Vrednotenje**: Analiza povratnih informacij uporabnikov za prepoznavanje in odpravljanje netočnosti v pridobljenih informacijah.

### Korektivni RAG v Travel Agent

Korektivni RAG (generiranje, podprto s pridobivanjem) izboljšuje zmožnost umetne inteligence za pridobivanje in ustvarjanje informacij ter hkrati odpravlja morebitne netočnosti. Poglejmo, kako lahko Travel Agent uporabi pristop korektivnega RAG za pripravo natančnejših in ustreznejših priporočil za potovanja.

To vključuje:

- **Tehnika pozivanja:** Uporaba posebnih pozivov za usmerjanje agenta pri pridobivanju ustreznih informacij.
- **Orodje:** Uvedba algoritmov in mehanizmov, ki agentu omogočajo, da oceni ustreznost pridobljenih informacij in pripravi natančne odgovore.
- **Vrednotenje:** Nenehno ocenjevanje učinkovitosti agenta ter izvajanje prilagoditev za izboljšanje njegove natančnosti in učinkovitosti.

#### Koraki za uvedbo korektivnega RAG v Travel Agent

1. **Začetna interakcija z uporabnikom**
   - Travel Agent zbere začetne preference uporabnika, kot so cilj potovanja, datumi potovanja, proračun in interesi.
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
   - Travel Agent na podlagi uporabnikovih preferenc pridobi informacije o letih, nastanitvah, znamenitostih in restavracijah.
   - Primer:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Priprava začetnih priporočil**
   - Travel Agent uporabi pridobljene informacije za pripravo prilagojenega načrta potovanja.
   - Primer:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Zbiranje povratnih informacij uporabnika**
   - Travel Agent uporabnika prosi za povratne informacije o začetnih priporočilih.
   - Primer:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Postopek korektivnega RAG**
   - **Tehnika pozivanja**: Travel Agent na podlagi povratnih informacij uporabnika oblikuje nove iskalne poizvedbe.
     - Primer:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Orodje**: Travel Agent uporabi algoritme za razvrščanje in filtriranje novih rezultatov iskanja, pri čemer daje prednost ustreznosti glede na povratne informacije uporabnika.
     - Primer:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vrednotenje**: Travel Agent nenehno ocenjuje ustreznost in natančnost svojih priporočil z analizo povratnih informacij uporabnika in izvajanjem potrebnih prilagoditev.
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

#### Praktični primer

Tukaj je poenostavljen primer kode Python, ki vključuje pristop korektivnega RAG v Travel Agent:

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

### Predhodno nalaganje konteksta

Predhodno nalaganje konteksta vključuje nalaganje ustreznega konteksta ali osnovnih informacij v model pred obdelavo poizvedbe. To pomeni, da ima model dostop do teh informacij že od začetka, kar mu lahko pomaga ustvarjati bolje informirane odgovore, ne da bi mu bilo treba med postopkom pridobivati dodatne podatke.

Tukaj je poenostavljen primer, kako bi lahko bilo videti predhodno nalaganje konteksta za aplikacijo potovalnega agenta v Pythonu:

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

1. **Inicializacija (metoda `__init__`)**: Razred `TravelAgent` vnaprej naloži slovar z informacijami o priljubljenih destinacijah, kot so Pariz, Tokio, New York in Sydney. Slovar vključuje podrobnosti, kot so država, valuta, jezik in glavne znamenitosti posamezne destinacije.

2. **Pridobivanje informacij (metoda `get_destination_info`)**: Ko uporabnik poizveduje o določeni destinaciji, metoda `get_destination_info` pridobi ustrezne informacije iz vnaprej naloženega kontekstnega slovarja.

S predhodnim nalaganjem konteksta se lahko aplikacija potovalnega agenta hitro odzove na uporabniške poizvedbe, ne da bi morala te informacije sproti pridobivati iz zunanjega vira. Tako je aplikacija učinkovitejša in odzivnejša.

### Začetna priprava načrta s ciljem pred ponavljanjem

Začetna priprava načrta s ciljem pomeni, da začnemo z jasnim namenom ali želenim izidom. Če cilj določimo vnaprej, ga lahko model med iterativnim postopkom uporablja kot vodilo. To pomaga zagotoviti, da se vsaka iteracija približa želenemu izidu, zaradi česar je postopek učinkovitejši in bolj osredotočen.

Tukaj je primer, kako bi lahko potovalni agent v Pythonu pripravil potovalni načrt s ciljem pred iteriranjem:

### Scenarij

Potovalni agent želi za stranko načrtovati počitnice po meri. Cilj je ustvariti potovalni načrt, ki bo na podlagi strankinih želja in proračuna kar najbolj povečal njeno zadovoljstvo.

### Koraki

1. Določite strankine želje in proračun.
2. Na podlagi teh želja pripravite začetni načrt.
3. Z iteracijami izpopolnite načrt in ga optimizirajte za strankino zadovoljstvo.

#### Koda v Pythonu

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

1. **Inicializacija (metoda `__init__`)**: Razred `TravelAgent` je inicializiran s seznamom možnih destinacij, od katerih ima vsaka atribute, kot so ime, strošek in vrsta dejavnosti.

2. **Priprava načrta (metoda `bootstrap_plan`)**: Ta metoda ustvari začetni potovalni načrt na podlagi strankinih želja in proračuna. Pregleda seznam destinacij in jih doda v načrt, če ustrezajo strankinim željam in se prilegajo proračunu.

3. **Ujemanje želja (metoda `match_preferences`)**: Ta metoda preveri, ali se destinacija ujema s strankinimi željami.

4. **Iteriranje načrta (metoda `iterate_plan`)**: Ta metoda izpopolni začetni načrt tako, da poskusi vsako destinacijo v načrtu zamenjati z ustreznejšo, pri čemer upošteva strankine želje in omejitve proračuna.

5. **Izračun stroškov (metoda `calculate_cost`)**: Ta metoda izračuna skupne stroške trenutnega načrta, vključno z morebitno novo destinacijo.

#### Primer uporabe

- **Začetni načrt**: Potovalni agent ustvari začetni načrt na podlagi strankinih želja po ogledih znamenitosti in proračuna v višini 2000 $.
- **Izpopolnjen načrt**: Potovalni agent z iteracijami izpopolni načrt in ga optimizira glede na strankine želje in proračun.

Če potovalni agent načrt pripravi z jasnim ciljem (npr. kar najbolj povečati strankino zadovoljstvo) in ga z iteracijami izpopolnjuje, lahko za stranko ustvari prilagojen in optimiziran potovalni načrt. Ta pristop zagotavlja, da je potovalni načrt že od začetka usklajen s strankinimi željami in proračunom ter se z vsako iteracijo izboljšuje.

### Uporaba LLM za ponovno razvrščanje in točkovanje

Velike jezikovne modele (LLM) lahko uporabimo za ponovno razvrščanje in točkovanje, tako da ocenijo ustreznost in kakovost pridobljenih dokumentov ali ustvarjenih odgovorov. Deluje takole:

**Pridobivanje:** Začetni korak pridobivanja na podlagi poizvedbe pridobi nabor kandidatnih dokumentov ali odgovorov.

**Ponovno razvrščanje:** LLM oceni te kandidate in jih znova razvrsti glede na njihovo ustreznost in kakovost. Tako zagotovi, da so najprej prikazane najustreznejše in najkakovostnejše informacije.

**Točkovanje:** LLM vsakemu kandidatu dodeli oceno, ki odraža njegovo ustreznost in kakovost. To pomaga izbrati najboljši odgovor ali dokument za uporabnika.

Z uporabo LLM za ponovno razvrščanje in točkovanje lahko sistem zagotavlja natančnejše informacije, ki so bolj relevantne glede na kontekst, ter tako izboljša celotno uporabniško izkušnjo.

Tukaj je primer, kako bi lahko potovalni agent uporabil velik jezikovni model (LLM) za ponovno razvrščanje in točkovanje potovalnih destinacij glede na uporabnikove želje v Pythonu:

#### Scenarij – potovanje glede na želje

Potovalni agent želi stranki priporočiti najboljše potovalne destinacije glede na njene želje. LLM bo pomagal znova razvrstiti in točkovati destinacije ter tako zagotoviti, da bodo prikazane najustreznejše možnosti.

#### Koraki:

1. Zberite uporabnikove želje.
2. Pridobite seznam možnih potovalnih destinacij.
3. Uporabite LLM za ponovno razvrščanje in točkovanje destinacij glede na uporabnikove želje.

Tukaj je, kako lahko prejšnji primer posodobite za uporabo storitev Azure OpenAI:

#### Zahteve

1. Imeti morate naročnino Azure.
2. Ustvarite vir Azure OpenAI in pridobite ključ API.

#### Primer kode v Pythonu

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

#### Razlaga kode – Izbirnik želja

1. **Inicializacija**: Razred `TravelAgent` je inicializiran s seznamom možnih potovalnih destinacij, od katerih ima vsaka atribute, kot sta ime in opis.

2. **Pridobivanje priporočil (metoda `get_recommendations`)**: Ta metoda na podlagi uporabnikovih želja ustvari poziv za storitev Azure OpenAI in pošlje zahtevo HTTP POST API-ju Azure OpenAI, da pridobi ponovno razvrščene destinacije z dodeljenimi ocenami.

3. **Ustvarjanje poziva (metoda `generate_prompt`)**: Ta metoda sestavi poziv za Azure OpenAI, ki vključuje uporabnikove želje in seznam destinacij. Poziv usmerja model k ponovnemu razvrščanju in točkovanju destinacij na podlagi podanih želja.

4. **Klic API-ja**: Knjižnica `requests` se uporablja za pošiljanje zahteve HTTP POST končni točki API-ja Azure OpenAI. Odgovor vsebuje ponovno razvrščene destinacije z dodeljenimi ocenami.

5. **Primer uporabe**: Potovalni agent zbere uporabnikove želje (npr. zanimanje za oglede znamenitosti in raznoliko kulturo) ter s storitvijo Azure OpenAI pridobi ponovno razvrščena priporočila za potovalne destinacije z dodeljenimi ocenami.

Ne pozabite zamenjati `your_azure_openai_api_key` z dejanskim ključem API-ja Azure OpenAI in `https://your-endpoint.com/...` z dejanskim URL-jem končne točke vaše uvedbe Azure OpenAI.

Z uporabo LLM za ponovno razvrščanje in točkovanje lahko potovalni agent strankam zagotovi bolj osebna in ustrezna potovalna priporočila ter tako izboljša njihovo celotno izkušnjo.

### RAG: tehnika pozivanja ali orodje

Generiranje z dopolnjevanjem s pridobivanjem (RAG) je lahko tako tehnika pozivanja kot tudi orodje pri razvoju agentov umetne inteligence. Razumevanje razlike med njima vam lahko pomaga učinkoviteje uporabljati RAG v svojih projektih.

#### RAG kot tehnika pozivanja

**Kaj je to?**

- Kot tehnika pozivanja RAG vključuje oblikovanje specifičnih poizvedb ali pozivov, ki usmerjajo pridobivanje ustreznih informacij iz obsežnega korpusa ali zbirke podatkov. Te informacije se nato uporabijo za ustvarjanje odgovorov ali izvajanje dejanj.

**Kako deluje:**

1. **Oblikujte pozive**: Ustvarite dobro strukturirane pozive ali poizvedbe glede na trenutno nalogo ali uporabnikov vnos.
2. **Pridobite informacije**: S pozivi poiščite ustrezne podatke v obstoječi bazi znanja ali naboru podatkov.
3. **Ustvarite odgovor**: Združite pridobljene informacije z generativnimi modeli UI, da ustvarite celovit in skladen odgovor.

**Primer za potovalnega agenta**:

- Uporabniški vnos: "Želim obiskati muzeje v Parizu."
- Poziv: "Poišči najboljše muzeje v Parizu."
- Pridobljene informacije: Podrobnosti o muzeju Louvre, Musée d'Orsay itd.
- Ustvarjeni odgovor: "Tukaj je nekaj najboljših muzejev v Parizu: muzej Louvre, Musée d'Orsay in Centre Pompidou."

#### RAG kot orodje

**Kaj je to?**

- Kot orodje je RAG integriran sistem, ki avtomatizira postopek pridobivanja in generiranja, zato razvijalci lažje uvedejo kompleksne funkcionalnosti UI, ne da bi morali za vsako poizvedbo ročno oblikovati pozive.

**Kako deluje:**

1. **Integracija**: Vgradite RAG v arhitekturo agenta UI, da lahko samodejno upravlja naloge pridobivanja in generiranja.
2. **Avtomatizacija**: Orodje upravlja celoten postopek, od prejema uporabniškega vnosa do ustvarjanja končnega odgovora, ne da bi za vsak korak potrebovalo izrecne pozive.
3. **Učinkovitost**: Izboljša delovanje agenta s poenostavitvijo postopka pridobivanja in generiranja, kar omogoča hitrejše in natančnejše odgovore.

**Primer za potovalnega agenta**:

- Uporabniški vnos: "Želim obiskati muzeje v Parizu."
- Orodje RAG: Samodejno pridobi informacije o muzejih in ustvari odgovor.
- Ustvarjeni odgovor: "Tukaj je nekaj najboljših muzejev v Parizu: muzej Louvre, Musée d'Orsay in Centre Pompidou."

### Primerjava

| Vidik                  | Tehnika pozivanja                                         | Orodje                                                |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ročno ali samodejno**| Ročno oblikovanje pozivov za vsako poizvedbo.               | Samodejni postopek pridobivanja in generiranja.       |
| **Nadzor**             | Omogoča večji nadzor nad postopkom pridobivanja.             | Poenostavi in avtomatizira pridobivanje in generiranje.|
| **Prilagodljivost**    | Omogoča prilagojene pozive glede na posebne potrebe.         | Učinkovitejše za obsežne uvedbe.                       |
| **Kompleksnost**       | Zahteva oblikovanje in prilagajanje pozivov.                 | Lažje vključevanje v arhitekturo agenta UI.            |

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

### Ocenjevanje ustreznosti

Ocenjevanje ustreznosti je ključen vidik delovanja agentov UI. Zagotavlja, da so informacije, ki jih agent pridobi in ustvari, primerne, točne in uporabne za uporabnika. Oglejmo si, kako ocenjevati ustreznost pri agentih UI, vključno s praktičnimi primeri in tehnikami.

#### Ključni pojmi pri ocenjevanju ustreznosti

1. **Zavedanje konteksta**:
   - Agent mora razumeti kontekst uporabnikove poizvedbe, da lahko pridobi in ustvari ustrezne informacije.
   - Primer: Če uporabnik vpraša po »najboljših restavracijah v Parizu«, mora agent upoštevati njegove želje, na primer vrsto kulinarike in proračun.

2. **Natančnost**:
   - Informacije, ki jih zagotovi agent, morajo biti dejansko pravilne in posodobljene.
   - Primer: Priporočanje trenutno odprtih restavracij z dobrimi ocenami namesto zastarelih ali zaprtih možnosti.

3. **Namen uporabnika**:
   - Agent mora sklepati o namenu uporabnika za poizvedbo, da zagotovi najustreznejše informacije.
   - Primer: Če uporabnik vpraša po »cenovno ugodnih hotelih«, mora agent dati prednost ugodnim možnostim.

4. **Povratna zanka**:
   - Z nenehnim zbiranjem in analiziranjem povratnih informacij uporabnikov lahko agent izboljšuje postopek ocenjevanja ustreznosti.
   - Primer: Upoštevanje uporabniških ocen in povratnih informacij o prejšnjih priporočilih za izboljšanje prihodnjih odgovorov.

#### Praktične tehnike za ocenjevanje ustreznosti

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
   - Izločite neustrezne elemente, preostale pa razvrstite glede na njihove ocene ustreznosti.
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
   - Zbirajte povratne informacije uporabnikov o podanih priporočilih in jih uporabite za prilagajanje prihodnjih ocen ustreznosti.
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

#### Primer: Ocenjevanje ustreznosti pri potovalnem agentu

Tukaj je praktičen primer, kako lahko potovalni agent oceni ustreznost potovalnih priporočil:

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

Iskanje z upoštevanjem namena vključuje razumevanje in razlago skritega namena ali cilja uporabnikove poizvedbe, da bi pridobili in ustvarili najustreznejše in najuporabnejše informacije. Ta pristop presega preprosto ujemanje ključnih besed in se osredotoča na razumevanje dejanskih potreb in konteksta uporabnika.

#### Ključni pojmi pri iskanju z upoštevanjem namena

1. **Razumevanje namena uporabnika**:
   - Namen uporabnika lahko razvrstimo v tri glavne vrste: informativni, navigacijski in transakcijski.
     - **Informativni namen**: Uporabnik išče informacije o temi (npr. »Kateri so najboljši muzeji v Parizu?«).
     - **Navigacijski namen**: Uporabnik se želi pomakniti na določeno spletno mesto ali stran (npr. »uradno spletno mesto muzeja Louvre«).
     - **Transakcijski namen**: Uporabnik želi opraviti transakcijo, na primer rezervirati let ali opraviti nakup (npr. »Rezerviraj let v Pariz«).

2. **Zavedanje konteksta**:
   - Analiza konteksta uporabnikove poizvedbe pomaga natančno prepoznati njegov namen. Pri tem je treba upoštevati prejšnje interakcije, uporabnikove želje in podrobnosti trenutne poizvedbe.

3. **Obdelava naravnega jezika (NLP)**:
   - Za razumevanje in razlago poizvedb, ki jih uporabniki podajo v naravnem jeziku, se uporabljajo tehnike NLP. To vključuje naloge, kot so prepoznavanje entitet, analiza čustev in razčlenjevanje poizvedb.

4. **Prilagajanje posamezniku**:
   - Prilagajanje rezultatov iskanja glede na zgodovino, želje in povratne informacije uporabnika poveča ustreznost pridobljenih informacij.

#### Praktičen primer: Iskanje z upoštevanjem namena pri potovalnem agentu

Za primer si oglejmo, kako je mogoče iskanje z upoštevanjem namena uporabiti pri potovalnem agentu.

1. **Zbiranje uporabniških želja**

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

## 4. Generiranje kode kot orodje

Agenti za generiranje kode uporabljajo modele umetne inteligence za pisanje in izvajanje kode, reševanje zapletenih problemov ter avtomatizacijo opravil.

### Agenti za generiranje kode

Agenti za generiranje kode uporabljajo generativne modele umetne inteligence za pisanje in izvajanje kode. Ti agenti lahko rešujejo zapletene probleme, avtomatizirajo opravila in zagotavljajo dragocene vpoglede z generiranjem in izvajanjem kode v različnih programskih jezikih.

#### Praktične uporabe

1. **Samodejno generiranje kode**: Generirajte delčke kode za določena opravila, kot so analiza podatkov, spletno strganje ali strojno učenje.
2. **SQL kot RAG**: Uporabite poizvedbe SQL za pridobivanje in obdelavo podatkov iz zbirk podatkov.
3. **Reševanje problemov**: Ustvarite in izvedite kodo za reševanje določenih problemov, kot sta optimizacija algoritmov ali analiza podatkov.

#### Primer: Agent za generiranje kode za analizo podatkov

Predstavljajte si, da načrtujete agenta za generiranje kode. Deloval bi lahko takole:

1. **Opravilo**: Analizirajte nabor podatkov, da prepoznate trende in vzorce.
2. **Koraki**:
   - Naložite nabor podatkov v orodje za analizo podatkov.
   - Ustvarite poizvedbe SQL za filtriranje in združevanje podatkov.
   - Izvedite poizvedbe in pridobite rezultate.
   - Uporabite rezultate za ustvarjanje vizualizacij in vpogledov.
3. **Potrebni viri**: Dostop do nabora podatkov, orodja za analizo podatkov in zmogljivosti SQL.
4. **Izkušnje**: Uporabite rezultate preteklih analiz za izboljšanje natančnosti in ustreznosti prihodnjih analiz.

### Primer: Agent za generiranje kode za potovalnega agenta

V tem primeru bomo zasnovali agenta za generiranje kode Travel Agent, ki bo uporabnikom pomagal načrtovati potovanja z generiranjem in izvajanjem kode. Ta agent lahko z generativno umetno inteligenco opravlja naloge, kot so pridobivanje potovalnih možnosti, filtriranje rezultatov in priprava načrta potovanja.

#### Pregled agenta za generiranje kode

1. **Zbiranje uporabniških želja**: Zbira uporabniški vnos, kot so cilj potovanja, datumi potovanja, proračun in zanimanja.
2. **Generiranje kode za pridobivanje podatkov**: Generira delčke kode za pridobivanje podatkov o letih, hotelih in znamenitostih.
3. **Izvajanje generirane kode**: Zažene generirano kodo za pridobivanje sprotnih informacij.
4. **Ustvarjanje načrta potovanja**: Združi pridobljene podatke v prilagojen načrt potovanja.
5. **Prilagajanje na podlagi povratnih informacij**: Prejema povratne informacije uporabnika in po potrebi znova generira kodo za izboljšanje rezultatov.

#### Izvedba po korakih

1. **Zbiranje uporabniških želja**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generiranje kode za pridobivanje podatkov**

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

3. **Izvajanje generirane kode**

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

Uporaba sheme tabele lahko resnično izboljša postopek generiranja poizvedb z izkoriščanjem zavedanja okolja in sklepanja.

Takole lahko to storite:

1. **Razumevanje sheme**: Sistem bo razumel shemo tabele in te informacije uporabil kot podlago za generiranje poizvedb.
2. **Prilagajanje na podlagi povratnih informacij**: Sistem bo na podlagi povratnih informacij prilagodil uporabniške želje in sklepal o tem, katera polja v shemi je treba posodobiti.
3. **Generiranje in izvajanje poizvedb**: Sistem bo na podlagi novih želja ustvaril in izvedel poizvedbe za pridobivanje posodobljenih podatkov o letih in hotelih.

Tukaj je posodobljen primer kode Python, ki vključuje te koncepte:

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

1. **Poznavanje sheme**: Slovar `schema` določa, kako je treba želje prilagoditi na podlagi povratnih informacij. Vključuje polji, kot sta `favorites` in `avoid`, ter ustrezne prilagoditve.
2. **Prilagajanje želja (metoda `adjust_based_on_feedback`)**: Ta metoda prilagodi želje na podlagi uporabnikovih povratnih informacij in sheme.
3. **Prilagoditve na podlagi okolja (metoda `adjust_based_on_environment`)**: Ta metoda prilagodi spremembe glede na shemo in povratne informacije.
4. **Generiranje in izvajanje poizvedb**: Sistem ustvari kodo za pridobivanje posodobljenih podatkov o letih in hotelih na podlagi prilagojenih želja ter simulira izvajanje teh poizvedb.
5. **Ustvarjanje načrta potovanja**: Sistem ustvari posodobljen načrt potovanja na podlagi novih podatkov o letih, hotelih in znamenitostih.

Če sistemu omogočimo zavedanje okolja in sklepanje na podlagi sheme, lahko ustvari natančnejše in ustreznejše poizvedbe, kar vodi do boljših potovalnih priporočil in bolj prilagojene uporabniške izkušnje.

### Uporaba SQL kot tehnike generiranja z razširjenim pridobivanjem (RAG)

SQL (Structured Query Language) je zmogljivo orodje za interakcijo z zbirkami podatkov. Če ga uporabimo kot del pristopa generiranja z razširjenim pridobivanjem (RAG), lahko SQL pridobi ustrezne podatke iz zbirk podatkov, ki služijo kot podlaga za oblikovanje odgovorov ali dejanj agentov umetne inteligence. Oglejmo si, kako je mogoče SQL uporabiti kot tehniko RAG v kontekstu agenta Travel Agent.

#### Ključni pojmi

1. **Interakcija z zbirko podatkov**:
   - SQL se uporablja za poizvedovanje po zbirkah podatkov, pridobivanje ustreznih informacij in obdelavo podatkov.
   - Primer: Pridobivanje podrobnosti o letih, informacij o hotelih in znamenitostih iz potovalne zbirke podatkov.

2. **Integracija z RAG**:
   - Poizvedbe SQL se ustvarijo na podlagi uporabniškega vnosa in želja.
   - Pridobljeni podatki se nato uporabijo za ustvarjanje prilagojenih priporočil ali dejanj.

3. **Dinamično generiranje poizvedb**:
   - Agent umetne inteligence ustvarja dinamične poizvedbe SQL na podlagi konteksta in potreb uporabnika.
   - Primer: Prilagajanje poizvedb SQL za filtriranje rezultatov glede na proračun, datume in zanimanja.

#### Uporabe

- **Samodejno generiranje kode**: Ustvarite delčke kode za določena opravila.
- **SQL kot RAG**: Uporabite poizvedbe SQL za obdelavo podatkov.
- **Reševanje problemov**: Ustvarite in izvedite kodo za reševanje problemov.

**Primer**:
Agent za analizo podatkov:

1. **Opravilo**: Analizirajte nabor podatkov, da poiščete trende.
2. **Koraki**:
   - Naložite nabor podatkov.
   - Ustvarite poizvedbe SQL za filtriranje podatkov.
   - Izvedite poizvedbe in pridobite rezultate.
   - Ustvarite vizualizacije in vpoglede.
3. **Viri**: Dostop do nabora podatkov, zmogljivosti SQL.
4. **Izkušnje**: Uporabite pretekle rezultate za izboljšanje prihodnjih analiz.

#### Praktični primer: Uporaba SQL v agentu Travel Agent

1. **Zbiranje uporabniških želja**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generiranje poizvedb SQL**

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

1. **Poizvedba za let**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Poizvedba za hotel**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Poizvedba za znamenitost**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Z uporabo SQL kot dela tehnike generiranja z razširjenim pridobivanjem (RAG) lahko agenti umetne inteligence, kot je Travel Agent, dinamično pridobivajo in uporabljajo ustrezne podatke za zagotavljanje natančnih in prilagojenih priporočil.

### Primer metakognicije

Za prikaz izvedbe metakognicije ustvarimo preprostega agenta, ki *razmišlja o svojem procesu odločanja* med reševanjem problema. V tem primeru bomo izdelali sistem, v katerem agent poskuša optimizirati izbiro hotela, nato pa ovrednoti lastno sklepanje in prilagodi svojo strategijo, kadar naredi napake ali sprejme neoptimalne odločitve.

To bomo simulirali z osnovnim primerom, v katerem agent izbira hotele na podlagi kombinacije cene in kakovosti, vendar bo »razmišljal« o svojih odločitvah in se ustrezno prilagajal.

#### Kako to ponazarja metakognicijo:

1. **Začetna odločitev**: Agent bo izbral najcenejši hotel, ne da bi upošteval vpliv kakovosti.
2. **Razmislek in vrednotenje**: Po začetni izbiri bo agent na podlagi uporabnikovih povratnih informacij preveril, ali je hotel »slaba« izbira. Če ugotovi, da je bila kakovost hotela prenizka, bo premislil o svojem sklepanju.
3. **Prilagajanje strategije**: Na podlagi razmisleka agent prilagodi svojo strategijo in preklopi z »najcenejšega« na »najvišjo_kakovost«, s čimer izboljša svoj proces odločanja v prihodnjih ponovitvah.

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

#### Metakognitivne zmožnosti agentov

Ključna je agentova zmožnost:
- Vrednotiti svoje prejšnje izbire in proces odločanja.
- Prilagoditi svojo strategijo na podlagi tega razmisleka, torej uporabiti metakognicijo v praksi.

To je preprosta oblika metakognicije, pri kateri je sistem sposoben prilagajati svoj proces sklepanja na podlagi notranjih povratnih informacij.

### Zaključek

Metakognicija je zmogljivo orodje, ki lahko znatno izboljša zmožnosti agentov umetne inteligence. Z vključevanjem metakognitivnih procesov lahko zasnujete agente, ki so inteligentnejši, prilagodljivejši in učinkovitejši. Z dodatnimi viri še podrobneje raziščite zanimivi svet metakognicije pri agentih umetne inteligence.

### Imate še vprašanja o vzorcu načrtovanja metakognicije?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer boste spoznali druge udeležence, se udeležili uradnih ur in dobili odgovore na vprašanja o agentih umetne inteligence.

## Prejšnja lekcija

[Vzorec načrtovanja večagentnega sistema](../08-multi-agent/README.md)

## Naslednja lekcija

[Agenti umetne inteligence v produkciji](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->