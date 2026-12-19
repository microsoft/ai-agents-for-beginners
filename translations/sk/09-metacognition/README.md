[![Návrh s viacerými agentmi](../../../translated_images/sk/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknutím na obrázok vyššie zobrazíte video k tejto lekcii)_
# Metakognícia v agentoch AI

## Úvod

Poznámkový blok [Python](./code_samples/09-python-agent-framework.ipynb) sa spúšťa v projekte Foundry pomocou prihlásenia cez CLI. Postupujte podľa pokynov v časti [nastavenie kurzu](../00-course-setup/README.md#verify-your-setup); kľúč API uvedený v samostatnom príklade nižšie nie je pre poznámkový blok potrebný.

Vitajte v lekcii o metakognícii v agentoch AI! Táto kapitola je určená začiatočníkom, ktorých zaujíma, ako môžu agenti AI premýšľať o vlastných myšlienkových procesoch. Na konci tejto lekcie budete rozumieť kľúčovým pojmom a získate praktické príklady, ktoré môžete uplatniť pri návrhu agentov AI.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

1. Porozumieť dôsledkom uvažovacích slučiek v definíciách agentov.
2. Používať plánovacie a vyhodnocovacie techniky na podporu samoopravných agentov.
3. Vytvárať vlastných agentov, ktorí dokážu manipulovať s kódom na plnenie úloh.

## Úvod do metakognície

Metakognícia označuje kognitívne procesy vyššieho rádu, ktoré zahŕňajú premýšľanie o vlastnom premýšľaní. Pre agentov AI to znamená schopnosť vyhodnocovať a upravovať svoje činnosti na základe sebauvedomenia a minulých skúseností. Metakognícia alebo „premýšľanie o premýšľaní“ je dôležitým pojmom pri vývoji agentových systémov AI. Znamená, že systémy AI si uvedomujú svoje vlastné vnútorné procesy a dokážu podľa toho monitorovať, regulovať a prispôsobovať svoje správanie. Podobne ako my, keď odhadujeme náladu v miestnosti alebo sa zamýšľame nad problémom. Toto sebauvedomenie môže systémom AI pomôcť robiť lepšie rozhodnutia, identifikovať chyby a časom zlepšovať výkon – a opäť nás privádza k Turingovmu testu a diskusii o tom, či AI prevezme vládu.

V kontexte agentových systémov AI môže metakognícia pomôcť riešiť viacero výziev, napríklad:
- Transparentnosť: Zabezpečenie toho, aby systémy AI dokázali vysvetliť svoje uvažovanie a rozhodnutia.
- Uvažovanie: Posilnenie schopnosti systémov AI syntetizovať informácie a robiť správne rozhodnutia.
- Prispôsobovanie: Umožnenie systémom AI prispôsobovať sa novým prostrediam a meniacim sa podmienkam.
- Vnímanie: Zlepšenie presnosti systémov AI pri rozpoznávaní a interpretácii údajov z prostredia.

### Čo je metakognícia?

Metakognícia alebo „premýšľanie o premýšľaní“ je kognitívny proces vyššieho rádu, ktorý zahŕňa sebauvedomenie a sebareguláciu vlastných kognitívnych procesov. V oblasti AI umožňuje metakognícia agentom vyhodnocovať a prispôsobovať svoje stratégie a činnosti, čím zlepšuje ich schopnosť riešiť problémy a rozhodovať sa. Ak porozumiete metakognícii, môžete navrhovať agentov AI, ktorí sú nielen inteligentnejší, ale aj prispôsobivejší a efektívnejší. Pri skutočnej metakognícii by ste videli, ako AI výslovne uvažuje o svojom vlastnom uvažovaní.

Príklad: „Uprednostnil som lacnejšie lety, pretože… Možno mi unikajú priame lety, tak to ešte raz skontrolujem.“
Sledovanie toho, ako alebo prečo si vybral určitú trasu.
- Uvedomenie si, že robil chyby, pretože sa príliš spoliehal na preferencie používateľa z minula, a následná úprava stratégie rozhodovania, nielen konečného odporúčania.
- Diagnostikovanie vzorcov, napríklad: „Vždy, keď používateľ spomenie ‚príliš veľa ľudí‘, nemal by som len odstrániť niektoré atrakcie, ale aj zvážiť, či nie je chybná moja metóda výberu ‚najlepších atrakcií‘, ak ich vždy radím podľa obľúbenosti.“

### Význam metakognície v agentoch AI

Metakognícia zohráva pri návrhu agentov AI kľúčovú úlohu z niekoľkých dôvodov:

![Význam metakognície](../../../translated_images/sk/importance-of-metacognition.b381afe9aae352f7.webp)

- Sebareflexia: Agenti môžu hodnotiť vlastný výkon a identifikovať oblasti, ktoré treba zlepšiť.
- Prispôsobivosť: Agenti môžu upravovať svoje stratégie na základe minulých skúseností a meniacich sa prostredí.
- Oprava chýb: Agenti dokážu samostatne zisťovať a opravovať chyby, čo vedie k presnejším výsledkom.
- Správa zdrojov: Agenti môžu optimalizovať využívanie zdrojov, napríklad času a výpočtového výkonu, plánovaním a vyhodnocovaním svojich činností.

## Komponenty agenta AI

Predtým, ako sa pustíme do metakognitívnych procesov, je dôležité porozumieť základným komponentom agenta AI. Agent AI zvyčajne pozostáva z týchto častí:

- Persona: Osobnosť a vlastnosti agenta, ktoré určujú, ako komunikuje s používateľmi.
- Nástroje: Schopnosti a funkcie, ktoré agent dokáže vykonávať.
- Zručnosti: Znalosti a odbornosť, ktoré agent má.

Tieto komponenty spoločne tvoria „jednotku odbornosti“, ktorá dokáže vykonávať konkrétne úlohy.

**Príklad**:
Predstavte si cestovného agenta – službu, ktorá nielen plánuje vašu dovolenku, ale aj upravuje svoj postup na základe údajov v reálnom čase a skúseností z predchádzajúcich ciest zákazníkov.

### Príklad: Metakognícia v službe cestovného agenta

Predstavte si, že navrhujete službu cestovného agenta poháňanú AI. Tento agent „Cestovný agent“ pomáha používateľom plánovať dovolenky. Aby služba využívala metakogníciu, cestovný agent musí vyhodnocovať a upravovať svoje činnosti na základe sebauvedomenia a minulých skúseností. Metakognícia by sa mohla uplatniť takto:

#### Aktuálna úloha

Aktuálnou úlohou je pomôcť používateľovi naplánovať cestu do Paríža.

#### Kroky potrebné na splnenie úlohy

1. **Zistenie preferencií používateľa**: Opýtajte sa používateľa na dátumy cesty, rozpočet a záujmy (napr. múzeá, kuchyňa, nakupovanie)a na všetky osobitné požiadavky.
2. **Získanie informácií**: Vyhľadajte možnosti letov, ubytovania, atrakcie a reštaurácie, ktoré zodpovedajú preferenciám používateľa.
3. **Vytvorenie odporúčaní**: Pripravte personalizovaný itinerár s podrobnosťami o letoch, rezerváciami hotelov a navrhovanými aktivitami.
4. **Úprava na základe spätnej väzby**: Požiadajte používateľa o spätnú väzbu k odporúčaniam a vykonajte potrebné úpravy.

#### Potrebné zdroje

- Prístup k databázam na rezerváciu letov a hotelov.
- Informácie o parížskych atrakciách a reštauráciách.
- Údaje o spätnej väzbe používateľov z predchádzajúcich interakcií.

#### Skúsenosti a sebareflexia

Cestovný agent využíva metakogníciu na vyhodnocovanie svojho výkonu a učenie sa z minulých skúseností. Napríklad:

1. **Analýza spätnej väzby používateľov**: Cestovný agent kontroluje spätnú väzbu používateľov, aby zistil, ktoré odporúčania prijali dobre a ktoré nie. Podľa toho upravuje budúce návrhy.
2. **Prispôsobivosť**: Ak používateľ už skôr spomenul, že nemá rád preplnené miesta, cestovný agent sa v budúcnosti vyhne odporúčaniu obľúbených turistických miest v čase najväčšej návštevnosti.
3. **Oprava chýb**: Ak cestovný agent urobil chybu pri predchádzajúcej rezervácii, napríklad navrhol hotel, ktorý bol plne obsadený, naučí sa pred odporúčaním dôkladnejšie overovať dostupnosť.

#### Praktický príklad pre vývojárov

Tu je zjednodušený príklad toho, ako by mohol vyzerať kód cestovného agenta, ktorý využíva metakogníciu:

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

#### Prečo je metakognícia dôležitá

- **Sebareflexia**: Agenti môžu analyzovať svoj výkon a identifikovať oblasti, ktoré treba zlepšiť.
- **Prispôsobivosť**: Agenti môžu upravovať stratégie na základe spätnej väzby a meniacich sa podmienok.
- **Oprava chýb**: Agenti dokážu samostatne zisťovať a opravovať chyby.
- **Správa zdrojov**: Agenti môžu optimalizovať využívanie zdrojov, napríklad času a výpočtového výkonu.

Vďaka metakognícii môže cestovný agent poskytovať personalizovanejšie a presnejšie cestovné odporúčania, čím zlepšuje celkovú používateľskú skúsenosť.

---

## 2. Plánovanie v agentoch

Plánovanie je kľúčovou súčasťou správania agentov AI. Zahŕňa načrtnutie krokov potrebných na dosiahnutie cieľa s ohľadom na aktuálny stav, zdroje a možné prekážky.

### Prvky plánovania

- **Aktuálna úloha**: Jasne definujte úlohu.
- **Kroky potrebné na splnenie úlohy**: Rozdeľte úlohu na zvládnuteľné kroky.
- **Potrebné zdroje**: Určte potrebné zdroje.
- **Skúsenosti**: Pri plánovaní využite predchádzajúce skúsenosti.

**Príklad**:
Tu sú kroky, ktoré musí cestovný agent vykonať, aby používateľovi účinne pomohol naplánovať cestu:

### Kroky cestovného agenta

1. **Zistenie preferencií používateľa**
   - Požiadajte používateľa o podrobnosti o dátumoch cesty, rozpočte, záujmoch a prípadných osobitných požiadavkách.
   - Príklady: „Kedy plánujete cestovať?“ „Aký je váš rozpočet?“ „Aké aktivity máte na dovolenke radi?“

2. **Získanie informácií**
   - Vyhľadajte relevantné možnosti cestovania na základe preferencií používateľa.
   - **Lety**: Vyhľadajte dostupné lety v rámci rozpočtu používateľa a v preferovaných termínoch cesty.
   - **Ubytovanie**: Nájdite hotely alebo prenajímané nehnuteľnosti, ktoré zodpovedajú preferenciám používateľa, pokiaľ ide o polohu, cenu a vybavenie.
   - **Atrakcie a reštaurácie**: Určte obľúbené atrakcie, aktivity a možnosti stravovania, ktoré zodpovedajú záujmom používateľa.

3. **Vytvorenie odporúčaní**
   - Zhromaždené informácie zostavte do personalizovaného itinerára.
   - Uveďte podrobnosti, napríklad možnosti letov, rezervácie hotelov a navrhované aktivity, a odporúčania prispôsobte preferenciám používateľa.

4. **Predloženie itinerára používateľovi**
   - Predložte používateľovi navrhovaný itinerár na posúdenie.
   - Príklad: „Tu je návrh itinerára vašej cesty do Paríža. Obsahuje podrobnosti o letoch, rezervácie hotelov a zoznam odporúčaných aktivít a reštaurácií. Dajte mi vedieť, čo si o ňom myslíte!"

5. **Zhromaždenie spätnej väzby**
   - Požiadajte používateľa o spätnú väzbu k navrhovanému itineráru.
   - Príklady: „Vyhovujú vám možnosti letov?“ „Je hotel vhodný pre vaše potreby?“ „Chceli by ste niektoré aktivity pridať alebo odstrániť?“

6. **Úprava na základe spätnej väzby**
   - Upravte itinerár podľa spätnej väzby používateľa.
   - Vykonajte potrebné zmeny v odporúčaniach letov, ubytovania a aktivít, aby lepšie zodpovedali preferenciám používateľa.

7. **Záverečné potvrdenie**
   - Predložte používateľovi aktualizovaný itinerár na záverečné potvrdenie.
   - Príklad: „Urobil som úpravy na základe vašej spätnej väzby. Tu je aktualizovaný itinerár. Vyhovuje vám všetko?“

8. **Rezervácia a potvrdenie**
   - Keď používateľ schváli itinerár, pokračujte rezerváciou letov, ubytovania a všetkých vopred naplánovaných aktivít.
   - Odošlite používateľovi podrobnosti potvrdenia.

9. **Priebežná podpora**
   - Zostaňte používateľovi k dispozícii pre prípadné zmeny alebo ďalšie požiadavky pred cestou aj počas nej.
   - Príklad: „Ak budete počas cesty potrebovať ďalšiu pomoc, kedykoľvek sa na mňa obráťte!"

### Ukážková interakcia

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

## 3. Korekčný systém RAG

Najprv si vysvetlíme rozdiel medzi nástrojom RAG a vopred načítaným kontextom

![RAG verzus načítanie kontextu](../../../translated_images/sk/rag-vs-context.9eae588520c00921.webp)

### Generovanie s podporou vyhľadávania (RAG)

RAG spája systém na vyhľadávanie s generatívnym modelom. Keď používateľ zadá požiadavku, systém na vyhľadávanie načíta relevantné dokumenty alebo údaje z externého zdroja a tieto informácie použije na doplnenie vstupu generatívneho modelu. Model tak môže vytvárať presnejšie odpovede, ktoré lepšie zodpovedajú kontextu.

V systéme RAG agent načíta relevantné informácie z vedomostnej databázy a použije ich na vytvorenie vhodných odpovedí alebo vykonanie činností.

### Korekčný prístup RAG

Korekčný prístup RAG sa zameriava na využitie techník RAG na opravu chýb a zlepšenie presnosti agentov AI. Zahŕňa:

1. **Technika tvorby výziev**: Používanie konkrétnych výziev na usmernenie agenta pri vyhľadávaní relevantných informácií.
2. **Nástroj**: Implementácia algoritmov a mechanizmov, ktoré agentovi umožňujú vyhodnocovať relevantnosť načítaných informácií a vytvárať presné odpovede.
3. **Vyhodnocovanie**: Priebežné hodnotenie výkonu agenta a vykonávanie úprav na zlepšenie jeho presnosti a efektívnosti.

#### Príklad: Korekčný RAG vo vyhľadávacom agentovi

Predstavte si vyhľadávacieho agenta, ktorý načítava informácie z webu, aby odpovedal na otázky používateľov. Korekčný prístup RAG by mohol zahŕňať:

1. **Technika tvorby výziev**: Formulovanie vyhľadávacích dopytov na základe vstupu používateľa.
2. **Nástroj**: Používanie algoritmov spracovania prirodzeného jazyka a strojového učenia na zoradenie a filtrovanie výsledkov vyhľadávania.
3. **Vyhodnocovanie**: Analýza spätnej väzby používateľov s cieľom identifikovať a opraviť nepresnosti v načítaných informáciách.

### Korekčný RAG v cestovnom agentovi

Korekčný RAG (Generovanie s podporou vyhľadávania) zlepšuje schopnosť AI načítavať a vytvárať informácie a zároveň opravovať prípadné nepresnosti. Pozrime sa, ako môže cestovný agent využiť korekčný prístup RAG na poskytovanie presnejších a relevantnejších cestovných odporúčaní.

Zahŕňa to:

- **Technika tvorby výziev:** Používanie konkrétnych výziev na usmernenie agenta pri vyhľadávaní relevantných informácií.
- **Nástroj:** Implementácia algoritmov a mechanizmov, ktoré agentovi umožňujú vyhodnocovať relevantnosť načítaných informácií a vytvárať presné odpovede.
- **Vyhodnocovanie:** Priebežné hodnotenie výkonu agenta a vykonávanie úprav na zlepšenie jeho presnosti a efektívnosti.

#### Postup zavedenia korekčného RAG v cestovnom agentovi

1. **Úvodná interakcia s používateľom**
   - Cestovný agent zistí od používateľa úvodné preferencie, napríklad cieľ cesty, termíny, rozpočet a záujmy.
   - Príklad:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Načítanie informácií**
   - Cestovný agent na základe preferencií používateľa načíta informácie o letoch, ubytovaní, atrakciách a reštauráciách.
   - Príklad:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Vytvorenie úvodných odporúčaní**
   - Cestovný agent použije načítané informácie na vytvorenie personalizovaného itinerára.
   - Príklad:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Zhromaždenie spätnej väzby používateľa**
   - Cestovný agent požiada používateľa o spätnú väzbu k úvodným odporúčaniam.
   - Príklad:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proces korekčného RAG**
   - **Technika tvorby výziev**: Cestovný agent na základe spätnej väzby používateľa vytvorí nové vyhľadávacie dopyty.
     - Príklad:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Nástroj**: Cestovný agent pomocou algoritmov zoradí a vyfiltruje nové výsledky vyhľadávania, pričom ich relevantnosť určí na základe spätnej väzby používateľa.
     - Príklad:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vyhodnocovanie**: Cestovný agent priebežne posudzuje relevantnosť a presnosť svojich odporúčaní, analyzuje spätnú väzbu používateľa a vykonáva potrebné úpravy.
     - Príklad:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktický príklad

Tu je zjednodušený príklad kódu v jazyku Python, ktorý využíva korekčný prístup RAG v cestovnom agentovi:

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

### Predbežné načítanie kontextu

Predbežné načítanie kontextu spočíva v načítaní relevantného kontextu alebo informácií na pozadí do modelu ešte pred spracovaním otázky. Model tak má tieto informácie k dispozícii hneď od začiatku, čo mu môže pomôcť vytvárať informovanejšie odpovede bez potreby získavať počas spracovania ďalšie údaje.

Tu je zjednodušený príklad toho, ako by mohlo vyzerať predbežné načítanie kontextu v aplikácii cestovnej kancelárie v jazyku Python:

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

#### Vysvetlenie

1. **Inicializačná (`__init__` metóda)**: Trieda `TravelAgent` vopred načíta slovník obsahujúci informácie o obľúbených destináciách, ako sú Paríž, Tokio, New York a Sydney. Tento slovník zahŕňa podrobnosti, napríklad krajinu, menu, jazyk a hlavné atrakcie pre každú destináciu.

2. **Získavanie informácií (`get_destination_info` metóda)**: Keď sa používateľ opýta na konkrétnu destináciu, `get_destination_info` metóda načíta príslušné informácie z vopred načítaného kontextového slovníka.

Vďaka predbežnému načítaniu kontextu môže aplikácia cestovnej kancelárie rýchlo odpovedať na otázky používateľov bez toho, aby musela tieto informácie získavať v reálnom čase z externého zdroja. Aplikácia je tak efektívnejšia a pohotovejšia.

### Vytvorenie základného plánu s cieľom ešte pred iteráciou

Vytvorenie základného plánu s cieľom znamená začať s jasným zámerom alebo požadovaným výsledkom. Ak model tento cieľ určí vopred, môže sa ním počas iteratívneho procesu riadiť. Pomáha to zabezpečiť, aby každá iterácia približovala proces k dosiahnutiu požadovaného výsledku, vďaka čomu je efektívnejší a cielenejší.

Tu je príklad toho, ako môžete v jazyku Python vytvoriť základný cestovný plán s cieľom ešte pred iteráciou pre aplikáciu cestovnej kancelárie:

### Scenár

Cestovná kancelária chce klientovi naplánovať dovolenku na mieru. Cieľom je vytvoriť cestovný itinerár, ktorý maximalizuje spokojnosť klienta na základe jeho preferencií a rozpočtu.

### Postup

1. Určite preferencie a rozpočet klienta.
2. Na základe týchto preferencií vytvorte základný plán.
3. Opakovaným vylepšovaním plánu optimalizujte spokojnosť klienta.

#### Kód v jazyku Python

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

#### Vysvetlenie kódu

1. **Inicializačná (`__init__` metóda)**: Trieda `TravelAgent` sa inicializuje zoznamom možných destinácií, z ktorých každá má atribúty, ako sú názov, cena a typ aktivít.

2. **Vytvorenie základného plánu (`bootstrap_plan` metóda)**: Táto metóda vytvorí počiatočný cestovný plán na základe preferencií a rozpočtu klienta. Prechádza zoznam destinácií a pridáva ich do plánu, ak zodpovedajú preferenciám klienta a zmestia sa do rozpočtu.

3. **Porovnávanie preferencií (`match_preferences` metóda)**: Táto metóda overuje, či destinácia zodpovedá preferenciám klienta.

4. **Iteratívne vylepšovanie plánu (`iterate_plan` metóda)**: Táto metóda vylepšuje počiatočný plán tým, že sa pokúša nahradiť každú destináciu v pláne vhodnejšou alternatívou, pričom zohľadňuje preferencie klienta a obmedzenia rozpočtu.

5. **Výpočet nákladov (`calculate_cost` metóda)**: Táto metóda vypočíta celkové náklady aktuálneho plánu vrátane prípadnej novej destinácie.

#### Príklad použitia

- **Počiatočný plán**: Cestovná kancelária vytvorí počiatočný plán na základe klientových preferencií týkajúcich sa poznávania pamiatok a rozpočtu vo výške $2000.
- **Vylepšený plán**: Cestovná kancelária plán iteratívne vylepšuje a optimalizuje ho podľa preferencií klienta a jeho rozpočtu.

Vytvorením základného plánu s jasným cieľom (napríklad maximalizovať spokojnosť klienta) a jeho následným vylepšovaním môže cestovná kancelária vytvoriť cestovný itinerár na mieru, ktorý je optimalizovaný pre klienta. Tento prístup zabezpečuje, že cestovný plán od začiatku zodpovedá preferenciám a rozpočtu klienta a s každou iteráciou sa zlepšuje.

### Využitie LLM na zmenu poradia a bodovanie

Veľké jazykové modely (LLM) možno použiť na zmenu poradia a bodovanie vyhodnocovaním relevantnosti a kvality načítaných dokumentov alebo vygenerovaných odpovedí. Funguje to takto:

**Načítanie:** Počiatočný krok načítania získa na základe otázky množinu kandidátskych dokumentov alebo odpovedí.

**Zmena poradia:** LLM vyhodnotí týchto kandidátov a zmení ich poradie podľa relevantnosti a kvality. Vďaka tomu sa najrelevantnejšie a najkvalitnejšie informácie zobrazia ako prvé.

**Bodovanie:** LLM priradí každému kandidátovi skóre vyjadrujúce jeho relevantnosť a kvalitu. Pomáha to vybrať pre používateľa najlepšiu odpoveď alebo dokument.

Využitím LLM na zmenu poradia a bodovanie môže systém poskytovať presnejšie a kontextovo relevantnejšie informácie, čím zlepšuje celkovú používateľskú skúsenosť.

Tu je príklad toho, ako by cestovná kancelária mohla využiť veľký jazykový model (LLM) na zmenu poradia a bodovanie cestovných destinácií podľa preferencií používateľa v jazyku Python:

#### Scenár – cestovanie podľa preferencií

Cestovná kancelária chce klientovi odporučiť najvhodnejšie cestovné destinácie podľa jeho preferencií. LLM pomôže zmeniť poradie destinácií a prideliť im skóre, aby sa zobrazili najrelevantnejšie možnosti.

#### Postup:

1. Zozbierajte preferencie používateľa.
2. Načítajte zoznam možných cestovných destinácií.
3. Pomocou LLM zmeňte poradie destinácií a ohodnoťte ich podľa preferencií používateľa.

Tu je postup, ako môžete upraviť predchádzajúci príklad a použiť služby Azure OpenAI:

#### Požiadavky

1. Potrebujete predplatné Azure.
2. Vytvorte prostriedok Azure OpenAI a získajte kľúč API.

#### Príklad kódu v jazyku Python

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

#### Vysvetlenie kódu – Preference Booker

1. **Inicializačná**: Trieda `TravelAgent` sa inicializuje zoznamom možných cestovných destinácií, z ktorých každá má atribúty, ako sú názov a opis.

2. **Získavanie odporúčaní (`get_recommendations` metóda)**: Táto metóda vytvorí výzvu pre službu Azure OpenAI na základe preferencií používateľa a odošle požiadavku HTTP POST do rozhrania Azure OpenAI API, aby získala destinácie s upraveným poradím a prideleným skóre.

3. **Vytváranie výzvy (`generate_prompt` metóda)**: Táto metóda zostaví výzvu pre Azure OpenAI vrátane preferencií používateľa a zoznamu destinácií. Výzva navedie model, aby zmenil poradie destinácií a ohodnotil ich podľa zadaných preferencií.

4. **Volanie API**: Knižnica `requests` sa používa na odoslanie požiadavky HTTP POST do koncového bodu Azure OpenAI API. Odpoveď obsahuje destinácie s upraveným poradím a prideleným skóre.

5. **Príklad použitia**: Cestovná kancelária zhromaždí preferencie používateľa (napríklad záujem o poznávanie pamiatok a rôznorodé kultúry) a pomocou služby Azure OpenAI získa odporúčania cestovných destinácií s upraveným poradím a prideleným skóre.

Nezabudnite nahradiť `your_azure_openai_api_key` skutočným kľúčom Azure OpenAI API a `https://your-endpoint.com/...` skutočnou adresou URL koncového bodu nasadenia Azure OpenAI.

Využitím LLM na zmenu poradia a bodovanie môže cestovná kancelária poskytovať klientom personalizovanejšie a relevantnejšie cestovné odporúčania, čím zlepšuje ich celkovú skúsenosť.

### RAG: technika tvorby výziev alebo nástroj

Generovanie s rozšíreným vyhľadávaním (RAG) môže byť pri vývoji agentov AI technikou tvorby výziev aj nástrojom. Pochopenie rozdielu medzi týmito dvoma možnosťami vám pomôže efektívnejšie využívať RAG vo vašich projektoch.

#### RAG ako technika tvorby výziev

**Čo to je?**

- Ako technika tvorby výziev zahŕňa RAG zostavovanie konkrétnych otázok alebo výziev, ktoré usmerňujú vyhľadávanie relevantných informácií vo veľkom korpuse alebo databáze. Tieto informácie sa potom používajú na vytvorenie odpovedí alebo akcií.

**Ako to funguje:**

1. **Formulovanie výziev**: Vytvorte dobre štruktúrované výzvy alebo otázky na základe zadania alebo vstupu používateľa.
2. **Načítanie informácií**: Pomocou výziev vyhľadajte relevantné údaje v existujúcej znalostnej báze alebo súbore údajov.
3. **Generovanie odpovede**: Spojte načítané informácie s generatívnymi modelmi AI a vytvorte komplexnú a súvislú odpoveď.

**Príklad pre cestovnú kanceláriu**:

- Vstup používateľa: „Chcem navštíviť múzeá v Paríži.“
- Výzva: „Nájdi najlepšie múzeá v Paríži.“
- Načítané informácie: Podrobnosti o múzeu Louvre, Musée d'Orsay atď.
- Vygenerovaná odpoveď: „Tu sú niektoré z najlepších múzeí v Paríži: múzeum Louvre, Musée d'Orsay a Centre Pompidou.“

#### RAG ako nástroj

**Čo to je?**

- Ako nástroj je RAG integrovaný systém, ktorý automatizuje proces načítania a generovania. Vývojárom tak uľahčuje implementáciu komplexných funkcií AI bez potreby ručne vytvárať výzvy pre každú otázku.

**Ako to funguje:**

1. **Integrácia**: Začleňte RAG do architektúry agenta AI, aby automaticky spracovával úlohy načítania a generovania.
2. **Automatizácia**: Nástroj riadi celý proces od prijatia vstupu používateľa až po vytvorenie konečnej odpovede bez potreby zadávať osobitné výzvy pre každý krok.
3. **Efektívnosť**: Zvyšuje výkon agenta zjednodušením procesu načítania a generovania, čo umožňuje rýchlejšie a presnejšie odpovede.

**Príklad pre cestovnú kanceláriu**:

- Vstup používateľa: „Chcem navštíviť múzeá v Paríži.“
- Nástroj RAG: Automaticky načíta informácie o múzeách a vytvorí odpoveď.
- Vygenerovaná odpoveď: „Tu sú niektoré z najlepších múzeí v Paríži: múzeum Louvre, Musée d'Orsay a Centre Pompidou.“

### Porovnanie

| Aspekt                 | Technika tvorby výziev                                        | Nástroj                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ručné verzus automatické**| Ručné zostavovanie výziev pre každú otázku.               | Automatizovaný proces načítania a generovania.       |
| **Kontrola**            | Poskytuje väčšiu kontrolu nad procesom načítania.             | Zjednodušuje a automatizuje načítanie a generovanie.|
| **Flexibilita**        | Umožňuje prispôsobiť výzvy konkrétnym potrebám.      | Efektívnejší pri rozsiahlych implementáciách.       |
| **Zložitosť**         | Vyžaduje tvorbu a dolaďovanie výziev.                  | Jednoduchšia integrácia do architektúry agenta AI. |

### Praktické príklady

**Príklad techniky tvorby výziev:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Príklad nástroja:**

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

### Vyhodnocovanie relevantnosti

Vyhodnocovanie relevantnosti je kľúčovým aspektom výkonu agenta AI. Zabezpečuje, že informácie, ktoré agent načíta a vytvorí, sú pre používateľa vhodné, presné a užitočné. Pozrime sa, ako vyhodnocovať relevantnosť agentov AI vrátane praktických príkladov a techník.

#### Kľúčové pojmy pri vyhodnocovaní relevantnosti

1. **Vnímanie kontextu**:
   - Agent musí porozumieť kontextu otázky používateľa, aby mohol načítať a vytvoriť relevantné informácie.
   - Príklad: Ak sa používateľ opýta na „najlepšie reštaurácie v Paríži“, agent by mal zohľadniť jeho preferencie, napríklad typ kuchyne a rozpočet.

2. **Presnosť**:
   - Informácie poskytnuté agentom by mali byť fakticky správne a aktuálne.
   - Príklad: Odporúčanie reštaurácií, ktoré sú momentálne otvorené a majú dobré recenzie, namiesto zastaraných alebo zatvorených možností.

3. **Zámer používateľa**:
   - Agent by mal odhadnúť zámer používateľa, ktorý stojí za otázkou, aby poskytol čo najrelevantnejšie informácie.
   - Príklad: Ak sa používateľ opýta na „cenovo dostupné hotely“, agent by mal uprednostniť lacnejšie možnosti.

4. **Spätná väzba**:
   - Priebežné zhromažďovanie a analýza spätnej väzby od používateľov pomáha agentovi zdokonaľovať proces vyhodnocovania relevantnosti.
   - Príklad: Zohľadnenie hodnotení a spätnej väzby používateľov k predchádzajúcim odporúčaniam s cieľom zlepšiť budúce odpovede.

#### Praktické techniky vyhodnocovania relevantnosti

1. **Bodovanie relevantnosti**:
   - Každej načítanej položke priraďte skóre relevantnosti podľa toho, ako dobre zodpovedá otázke a preferenciám používateľa.
   - Príklad:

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

2. **Filtrovanie a zoraďovanie**:
   - Odstráňte nerelevantné položky a zoraďte zostávajúce podľa skóre relevantnosti.
   - Príklad:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Spracovanie prirodzeného jazyka (NLP)**:
   - Pomocou techník NLP porozumejte otázke používateľa a načítajte relevantné informácie.
   - Príklad:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Zohľadnenie spätnej väzby používateľov**:
   - Zhromažďujte spätnú väzbu používateľov na poskytnuté odporúčania a využívajte ju na úpravu budúceho vyhodnocovania relevantnosti.
   - Príklad:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Príklad: vyhodnocovanie relevantnosti v aplikácii cestovnej kancelárie

Tu je praktický príklad toho, ako môže aplikácia cestovnej kancelárie vyhodnocovať relevantnosť cestovných odporúčaní:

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

### Vyhľadávanie podľa zámeru

Vyhľadávanie podľa zámeru spočíva v pochopení a interpretácii skrytého účelu alebo cieľa otázky používateľa s cieľom načítať a vytvoriť čo najrelevantnejšie a najužitočnejšie informácie. Tento prístup presahuje jednoduché párovanie kľúčových slov a zameriava sa na skutočné potreby a kontext používateľa.

#### Kľúčové pojmy pri vyhľadávaní podľa zámeru

1. **Pochopenie zámeru používateľa**:
   - Zámer používateľa možno rozdeliť do troch hlavných typov: informačný, navigačný a transakčný.
     - **Informačný zámer**: Používateľ hľadá informácie o určitej téme (napr. „Ktoré múzeá v Paríži sú najlepšie?“).
     - **Navigačný zámer**: Používateľ chce prejsť na konkrétnu webovú stránku alebo stránku webu (napr. „Oficiálna webová stránka múzea Louvre“).
     - **Transakčný zámer**: Používateľ chce vykonať transakciu, napríklad rezervovať let alebo uskutočniť nákup (napr. „Rezervovať let do Paríža“).

2. **Vnímanie kontextu**:
   - Analýza kontextu otázky používateľa pomáha presne určiť jeho zámer. Zahŕňa zohľadnenie predchádzajúcich interakcií, preferencií používateľa a konkrétnych podrobností aktuálnej otázky.

3. **Spracovanie prirodzeného jazyka (NLP)**:
   - Techniky NLP sa používajú na pochopenie a interpretáciu otázok v prirodzenom jazyku, ktoré zadávajú používatelia. Zahŕňa to úlohy, ako je rozpoznávanie entít, analýza sentimentu a syntaktická analýza otázok.

4. **Personalizácia**:
   - Prispôsobenie výsledkov vyhľadávania na základe histórie, preferencií a spätnej väzby používateľa zvyšuje relevantnosť načítaných informácií.

#### Praktický príklad: vyhľadávanie podľa zámeru v aplikácii cestovnej kancelárie

Pozrime sa na aplikáciu cestovnej kancelárie ako na príklad implementácie vyhľadávania podľa zámeru.

1. **Zhromažďovanie preferencií používateľa**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Porozumenie zámeru používateľa**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Povedomie o kontexte**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Vyhľadávanie a prispôsobovanie výsledkov**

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

5. **Príklad použitia**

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

## 4. Generovanie kódu ako nástroj

Agenti generujúci kód využívajú modely AI na písanie a spúšťanie kódu, čím riešia zložité problémy a automatizujú úlohy.

### Agenti generujúci kód

Agenti generujúci kód využívajú generatívne modely AI na písanie a spúšťanie kódu. Dokážu riešiť zložité problémy, automatizovať úlohy a poskytovať cenné poznatky generovaním a spúšťaním kódu v rôznych programovacích jazykoch.

#### Praktické využitie

1. **Automatické generovanie kódu**: Generovanie úryvkov kódu na konkrétne úlohy, napríklad na analýzu údajov, web scraping alebo strojové učenie.
2. **SQL ako RAG**: Používanie dotazov SQL na získavanie a manipuláciu s údajmi v databázach.
3. **Riešenie problémov**: Vytváranie a spúšťanie kódu na riešenie konkrétnych problémov, napríklad na optimalizáciu algoritmov alebo analýzu údajov.

#### Príklad: Agent na generovanie kódu na analýzu údajov

Predstavte si, že navrhujete agenta na generovanie kódu. Mohol by fungovať takto:

1. **Úloha**: Analyzovať súbor údajov s cieľom identifikovať trendy a vzorce.
2. **Postup**:
   - Načítať súbor údajov do nástroja na analýzu údajov.
   - Generovať dotazy SQL na filtrovanie a agregáciu údajov.
   - Spustiť dotazy a získať výsledky.
   - Použiť výsledky na vytvorenie vizualizácií a získanie poznatkov.
3. **Potrebné zdroje**: Prístup k súboru údajov, nástroje na analýzu údajov a podpora SQL.
4. **Skúsenosti**: Využívať výsledky predchádzajúcich analýz na zvýšenie presnosti a relevantnosti budúcich analýz.

### Príklad: Agent na generovanie kódu pre cestovnú agentúru

V tomto príklade navrhneme agenta na generovanie kódu s názvom Travel Agent, ktorý bude používateľom pomáhať plánovať cesty generovaním a spúšťaním kódu. Tento agent zvládne úlohy, ako je získavanie možností cestovania, filtrovanie výsledkov a zostavovanie itinerára pomocou generatívnej AI.

#### Prehľad agenta na generovanie kódu

1. **Zhromažďovanie preferencií používateľa**: Zhromažďuje údaje od používateľa, napríklad cieľ cesty, dátumy cestovania, rozpočet a záujmy.
2. **Generovanie kódu na získavanie údajov**: Generuje úryvky kódu na získavanie údajov o letoch, hoteloch a atrakciách.
3. **Spúšťanie vygenerovaného kódu**: Spúšťa vygenerovaný kód na získanie aktuálnych informácií.
4. **Generovanie itinerára**: Zostavuje získané údaje do personalizovaného cestovného plánu.
5. **Úpravy na základe spätnej väzby**: Prijíma spätnú väzbu od používateľa a v prípade potreby znova generuje kód, aby spresnil výsledky.

#### Implementácia krok za krokom

1. **Zhromažďovanie preferencií používateľa**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generovanie kódu na získavanie údajov**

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

3. **Spúšťanie vygenerovaného kódu**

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

4. **Generovanie itinerára**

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

5. **Úpravy na základe spätnej väzby**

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

### Využitie povedomia o prostredí a uvažovania

Využitie schémy tabuľky spolu s povedomím o prostredí a uvažovaním môže skutočne zlepšiť proces generovania dotazov.

Tu je príklad, ako to možno dosiahnuť:

1. **Porozumenie schéme**: Systém porozumie schéme tabuľky a použije tieto informácie ako základ na generovanie dotazov.
2. **Úpravy na základe spätnej väzby**: Systém upraví preferencie používateľa na základe spätnej väzby a určí, ktoré polia v schéme treba aktualizovať.
3. **Generovanie a spúšťanie dotazov**: Systém vygeneruje a spustí dotazy na získanie aktualizovaných údajov o letoch a hoteloch na základe nových preferencií.

Tu je aktualizovaný príklad kódu v jazyku Python, ktorý zahŕňa tieto koncepty:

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

#### Vysvetlenie – rezervácia na základe spätnej väzby

1. **Povedomie o schéme**: Slovník `schema` definuje, ako sa majú upravovať preferencie na základe spätnej väzby. Obsahuje polia, ako sú `favorites` a `avoid`, s príslušnými úpravami.
2. **Úprava preferencií (`adjust_based_on_feedback` metóda)**: Táto metóda upravuje preferencie na základe spätnej väzby od používateľa.
3. **Úpravy podľa prostredia (`adjust_based_on_environment` metóda)**: Táto metóda prispôsobuje úpravy schéme a spätnej väzbe.
4. **Generovanie a spúšťanie dotazov**: Systém vygeneruje kód na získanie aktualizovaných údajov o letoch a hoteloch na základe upravených preferencií a simuluje spustenie týchto dotazov.
5. **Generovanie itinerára**: Systém vytvorí aktualizovaný itinerár na základe nových údajov o letoch, hoteloch a atrakciách.

Ak systém získa povedomie o prostredí a bude uvažovať na základe schémy, dokáže generovať presnejšie a relevantnejšie dotazy, čo povedie k lepším odporúčaniam na cestovanie a personalizovanejšiemu používateľskému zážitku.

### Používanie SQL ako generovania s rozšíreným vyhľadávaním (RAG) technika

SQL (štruktúrovaný dopytovací jazyk) je výkonný nástroj na prácu s databázami. Ak sa použije ako súčasť generovania s rozšíreným vyhľadávaním (RAG) SQL dokáže v rámci tohto prístupu získavať relevantné údaje z databáz, ktoré pomáhajú pri tvorbe odpovedí alebo vykonávaní činností agentmi AI. Pozrime sa, ako možno SQL použiť ako techniku RAG v kontexte agenta Travel Agent.

#### Kľúčové koncepty

1. **Práca s databázou**:
   - SQL sa používa na dopytovanie databáz, získavanie relevantných informácií a manipuláciu s údajmi.
   - Príklad: Získavanie podrobností o letoch, informácií o hoteloch a údajov o atrakciách z cestovnej databázy.

2. **Integrácia s RAG**:
   - Dotazy SQL sa generujú na základe vstupu a preferencií používateľa.
   - Získané údaje sa potom používajú na vytváranie personalizovaných odporúčaní alebo vykonávanie činností.

3. **Dynamické generovanie dotazov**:
   - Agent AI generuje dynamické dotazy SQL na základe kontextu a potrieb používateľa.
   - Príklad: Prispôsobenie dotazov SQL na filtrovanie výsledkov podľa rozpočtu, dátumov a záujmov.

#### Využitie

- **Automatické generovanie kódu**: Generovanie úryvkov kódu na konkrétne úlohy.
- **SQL ako RAG**: Používanie dotazov SQL na manipuláciu s údajmi.
- **Riešenie problémov**: Vytváranie a spúšťanie kódu na riešenie problémov.

**Príklad**:
Agent na analýzu údajov:

1. **Úloha**: Analyzovať súbor údajov a nájsť trendy.
2. **Postup**:
   - Načítať súbor údajov.
   - Generovať dotazy SQL na filtrovanie údajov.
   - Spustiť dotazy a získať výsledky.
   - Vytvoriť vizualizácie a získať poznatky.
3. **Zdroje**: Prístup k súboru údajov, podpora SQL.
4. **Skúsenosti**: Využívať predchádzajúce výsledky na zlepšenie budúcich analýz.

#### Praktický príklad: Používanie SQL v agentovi Travel Agent

1. **Zhromažďovanie preferencií používateľa**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generovanie dotazov SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Spúšťanie dotazov SQL**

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

4. **Generovanie odporúčaní**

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

#### Príklady dotazov SQL

1. **Dotaz na lety**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Dotaz na hotely**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Dotaz na atrakcie**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Využívaním SQL ako súčasti generovania s rozšíreným vyhľadávaním (RAG) môžu agenti AI, ako je Travel Agent, dynamicky získavať a využívať relevantné údaje, aby poskytovali presné a personalizované odporúčania.

### Príklad metakognície

Na ukážku implementácie metakognície vytvorme jednoduchého agenta, ktorý *reflektuje svoj rozhodovací proces* pri riešení problému. V tomto príklade vytvoríme systém, v ktorom sa agent pokúsi vybrať optimálny hotel, potom vyhodnotí vlastné uvažovanie a upraví svoju stratégiu, keď urobí chyby alebo zvolí neoptimálne možnosti.

Nasimulujeme to na jednoduchom príklade, v ktorom agent vyberá hotely na základe kombinácie ceny a kvality, no zároveň bude svoje rozhodnutia „reflektovať“ a podľa toho ich upravovať.

#### Ako to ilustruje metakogníciu:

1. **Počiatočné rozhodnutie**: Agent vyberie najlacnejší hotel bez toho, aby zohľadnil vplyv na kvalitu.
2. **Reflexia a vyhodnotenie**: Po počiatočnom výbere agent pomocou spätnej väzby od používateľa overí, či ide o „zlú“ voľbu. Ak zistí, že kvalita hotela bola príliš nízka, zamyslí sa nad svojím uvažovaním.
3. **Úprava stratégie**: Agent na základe reflexie upraví svoju stratégiu a v ďalších iteráciách prejde od možnosti „najlacnejšie“ k možnosti „highest_qualitynajvyššia_kvalita

“, čím zlepší svoj rozhodovací proces.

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

#### Metakognitívne schopnosti agentov

Kľúčová je schopnosť agenta:
- Vyhodnocovať svoje predchádzajúce voľby a rozhodovací proces.
- Upravovať svoju stratégiu na základe tejto reflexie, teda uplatňovať metakogníciu v praxi.

Ide o jednoduchú formu metakognície, pri ktorej je systém schopný upravovať svoj proces uvažovania na základe internej spätnej väzby.

### Záver

Metakognícia je účinný nástroj, ktorý môže výrazne rozšíriť možnosti agentov AI. Začlenením metakognitívnych procesov môžete navrhovať inteligentnejších, prispôsobivejších a efektívnejších agentov. Preskúmajte ďalšie zdroje a dozviete sa viac o fascinujúcom svete metakognície v agentoch AI.

### Máte ďalšie otázky o návrhovom vzore metakognície?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch AI.

## Predchádzajúca lekcia

[Návrhový vzor viacerých agentov](../08-multi-agent/README.md)

## Nasledujúca lekcia

[Agenti AI v produkcii](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->