[![Návrh viacerých agentov](../../../translated_images/sk/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_
# Metakognícia v agentoch AI

## Úvod

[Python notebook](./code_samples/09-python-agent-framework.ipynb) sa spúšťa v projekte Foundry pomocou prihlásenia cez CLI. Postupujte podľa [nastavenia kurzu](../00-course-setup/README.md#verify-your-setup); kľúč API uvedený v samostatnom príklade nižšie nie je pre notebook potrebný.

Vitajte na lekcii o metakognícii v agentoch AI! Táto kapitola je určená začiatočníkom, ktorých zaujíma, ako môžu agenti AI premýšľať o vlastných procesoch myslenia. Po skončení tejto lekcie budete rozumieť kľúčovým pojmom a získate praktické príklady, ktoré vám pomôžu uplatniť metakogníciu pri navrhovaní agentov AI.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

1. Pochopiť dôsledky cyklov uvažovania v definíciách agentov.
2. Využívať techniky plánovania a hodnotenia, ktoré pomáhajú agentom vykonávať samoopravu.
3. Vytvárať vlastných agentov schopných upravovať kód na plnenie úloh.

## Úvod do metakognície

Metakognícia označuje kognitívne procesy vyššieho rádu, ktoré zahŕňajú premýšľanie o vlastnom myslení. V prípade agentov AI to znamená schopnosť vyhodnocovať a upravovať svoje činnosti na základe sebauvedomenia a predchádzajúcich skúseností. Metakognícia alebo „premýšľanie o premýšľaní“ je dôležitým pojmom pri vývoji agentických systémov AI. Zahŕňa uvedomovanie si vlastných vnútorných procesov systémami AI a ich schopnosť monitorovať, regulovať a prispôsobovať svoje správanie. Podobne ako keď si všímame atmosféru v miestnosti alebo sa zamýšľame nad problémom. Toto sebauvedomenie môže systémom AI pomôcť prijímať lepšie rozhodnutia, identifikovať chyby a postupne zlepšovať ich výkon – opäť to súvisí s Turingovým testom a diskusiou o tom, či AI prevezme vládu.

V kontexte agentických systémov AI môže metakognícia pomôcť riešiť viaceré výzvy, napríklad:
- Transparentnosť: Zabezpečenie toho, aby systémy AI dokázali vysvetliť svoje uvažovanie a rozhodnutia.
- Uvažovanie: Zlepšenie schopnosti systémov AI syntetizovať informácie a prijímať správne rozhodnutia.
- Prispôsobovanie: Umožnenie systémom AI prispôsobiť sa novým prostrediam a meniacim sa podmienkam.
- Vnímanie: Zlepšenie presnosti systémov AI pri rozpoznávaní a interpretácii údajov z ich prostredia.

### Čo je metakognícia?

Metakognícia alebo „premýšľanie o premýšľaní“ je kognitívny proces vyššieho rádu, ktorý zahŕňa sebauvedomenie a samoreguláciu vlastných kognitívnych procesov. V oblasti AI umožňuje metakognícia agentom vyhodnocovať a prispôsobovať svoje stratégie a činnosti, čím zlepšuje ich schopnosť riešiť problémy a prijímať rozhodnutia. Vďaka porozumeniu metakognícii môžete navrhovať agentov AI, ktorí sú nielen inteligentnejší, ale aj prispôsobivejší a efektívnejší. Pri skutočnej metakognícii by ste videli, ako AI výslovne uvažuje o vlastnom uvažovaní.

Príklad: „Uprednostnil som lacnejšie lety, pretože… Možno prichádzam o priame lety, tak to ešte raz skontrolujem.“.
Sledovanie toho, ako alebo prečo si vybral konkrétnu trasu.
- Všímanie si, že došlo k chybám, pretože sa príliš spoliehal na používateľove preferencie z minula, a následná úprava stratégie rozhodovania, nielen konečného odporúčania.
- Rozpoznávanie vzorcov, napríklad: „Vždy, keď používateľ povie ‚príliš preplnené‘, nemal by som len vynechať niektoré atrakcie, ale aj sa zamyslieť nad tým, že môj spôsob výberu ‚najlepších atrakcií‘ je chybný, ak ich vždy zoradím podľa obľúbenosti.“

### Význam metakognície v agentoch AI

Metakognícia zohráva pri navrhovaní agentov AI kľúčovú úlohu z viacerých dôvodov:

![Význam metakognície](../../../translated_images/sk/importance-of-metacognition.b381afe9aae352f7.webp)

- Sebareflexia: Agenti môžu hodnotiť vlastný výkon a určovať oblasti, ktoré treba zlepšiť.
- Prispôsobivosť: Agenti môžu upravovať svoje stratégie na základe predchádzajúcich skúseností a meniacich sa prostredí.
- Oprava chýb: Agenti môžu samostatne zisťovať a opravovať chyby, čo vedie k presnejším výsledkom.
- Správa zdrojov: Agenti môžu optimalizovať využitie zdrojov, ako sú čas a výpočtový výkon, plánovaním a vyhodnocovaním svojich činností.

## Zložky agenta AI

Predtým, než sa pustíme do metakognitívnych procesov, je dôležité porozumieť základným zložkám agenta AI. Agent AI zvyčajne pozostáva z týchto zložiek:

- Persona: Osobnosť a vlastnosti agenta, ktoré určujú, ako komunikuje s používateľmi.
- Nástroje: Schopnosti a funkcie, ktoré agent dokáže využívať.
- Zručnosti: Znalosti a odbornosť, ktorými agent disponuje.

Tieto zložky spolu vytvárajú „jednotku odborných znalostí“, ktorá dokáže vykonávať konkrétne úlohy.

**Príklad**:
Predstavte si cestovnú agentúru, ktorej služby nielen plánujú vašu dovolenku, ale aj upravujú jej priebeh na základe údajov v reálnom čase a skúseností z ciest predchádzajúcich zákazníkov.

### Príklad: Metakognícia v službe cestovnej agentúry

Predstavte si, že navrhujete službu cestovnej agentúry poháňanú AI. Tento agent s názvom „Travel Agent“ pomáha používateľom plánovať dovolenky. Aby bolo možné uplatniť metakogníciu, Travel Agent musí vyhodnocovať a upravovať svoje činnosti na základe sebauvedomenia a predchádzajúcich skúseností. Pozrime sa, ako môže metakognícia pomôcť:

#### Aktuálna úloha

Aktuálnou úlohou je pomôcť používateľovi naplánovať cestu do Paríža.

#### Kroky na splnenie úlohy

1. **Zistenie preferencií používateľa**: Spýtajte sa používateľa na termíny cesty, rozpočet, záujmy (napr. múzeá, gastronómia, nakupovanie) a prípadné konkrétne požiadavky.
2. **Získanie informácií**: Vyhľadajte možnosti letov, ubytovania, atrakcie a reštaurácie zodpovedajúce preferenciám používateľa.
3. **Vytvorenie odporúčaní**: Poskytnite personalizovaný itinerár s podrobnosťami o letoch, rezerváciami hotelov a navrhovanými aktivitami.
4. **Úprava na základe spätnej väzby**: Požiadajte používateľa o spätnú väzbu k odporúčaniam a vykonajte potrebné úpravy.

#### Potrebné zdroje

- Prístup k databázam rezervácií letov a hotelov.
- Informácie o parížskych atrakciách a reštauráciách.
- Údaje o spätnej väzbe používateľov z predchádzajúcich interakcií.

#### Skúsenosti a sebareflexia

Travel Agent využíva metakogníciu na vyhodnocovanie svojho výkonu a učenie sa z predchádzajúcich skúseností. Napríklad:

1. **Analýza spätnej väzby používateľov**: Travel Agent kontroluje spätnú väzbu používateľov, aby zistil, ktoré odporúčania prijali pozitívne a ktoré nie. Podľa toho upravuje budúce návrhy.
2. **Prispôsobivosť**: Ak používateľ už skôr spomenul, že nemá rád preplnené miesta, Travel Agent sa v budúcnosti vyhne odporúčaniu obľúbených turistických miest počas najrušnejších hodín.
3. **Oprava chýb**: Ak Travel Agent v minulosti urobil chybu pri rezervácii, napríklad navrhol hotel, ktorý bol plne obsadený, naučí sa pred vytvorením odporúčaní dôkladnejšie kontrolovať dostupnosť.

#### Praktický príklad pre vývojárov

Zjednodušený príklad kódu Travel Agent s uplatnením metakognície môže vyzerať takto:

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

- **Sebareflexia**: Agenti môžu analyzovať svoj výkon a určovať oblasti, ktoré treba zlepšiť.
- **Prispôsobivosť**: Agenti môžu upravovať svoje stratégie na základe spätnej väzby a meniacich sa podmienok.
- **Oprava chýb**: Agenti dokážu samostatne zisťovať a opravovať chyby.
- **Správa zdrojov**: Agenti môžu optimalizovať využívanie zdrojov, ako sú čas a výpočtový výkon.

Uplatnením metakognície môže Travel Agent poskytovať personalizovanejšie a presnejšie odporúčania týkajúce sa cestovania, čím zlepšuje celkový používateľský zážitok.

---

## 2. Plánovanie v agentoch

Plánovanie je kľúčovou súčasťou správania agentov AI. Zahŕňa určenie krokov potrebných na dosiahnutie cieľa s ohľadom na aktuálny stav, zdroje a možné prekážky.

### Prvky plánovania

- **Aktuálna úloha**: Jasne definujte úlohu.
- **Kroky na splnenie úlohy**: Rozdeľte úlohu na zvládnuteľné kroky.
- **Potrebné zdroje**: Určte potrebné zdroje.
- **Skúsenosti**: Využite predchádzajúce skúsenosti pri plánovaní.

**Príklad**:
Tu sú kroky, ktoré musí Travel Agent vykonať, aby používateľovi účinne pomohol naplánovať cestu:

### Kroky pre Travel Agent

1. **Zistenie preferencií používateľa**
   - Spýtajte sa používateľa na podrobnosti o termínoch cesty, rozpočte, záujmoch a prípadných konkrétnych požiadavkách.
   - Príklady: „Kedy plánujete cestovať?“ „Aký je váš rozpočet?“ „Akým aktivitám sa radi venujete na dovolenke?“

2. **Získanie informácií**
   - Na základe preferencií používateľa vyhľadajte vhodné možnosti cestovania.
   - **Lety**: Vyhľadajte dostupné lety v rámci rozpočtu používateľa a v ním preferovaných termínoch cesty.
   - **Ubytovanie**: Nájdite hotely alebo prenájmy zodpovedajúce preferenciám používateľa, pokiaľ ide o polohu, cenu a vybavenie.
   - **Atrakcie a reštaurácie**: Určte obľúbené atrakcie, aktivity a možnosti stravovania, ktoré zodpovedajú záujmom používateľa.

3. **Vytvorenie odporúčaní**
   - Zhromaždené informácie zostavte do personalizovaného itinerára.
   - Uveďte podrobnosti, ako sú možnosti letov, rezervácie hotelov a navrhované aktivity, a odporúčania prispôsobte preferenciám používateľa.

4. **Predstavenie itinerára používateľovi**
   - Zdieľajte navrhovaný itinerár s používateľom, aby si ho mohol prezrieť.
   - Príklad: „Tu je návrh itinerára vašej cesty do Paríža. Zahŕňa podrobnosti o letoch, rezervácie hotelov a zoznam odporúčaných aktivít a reštaurácií. Dajte mi vedieť, čo si o ňom myslíte!“

5. **Zhromaždenie spätnej väzby**
   - Požiadajte používateľa o spätnú väzbu k navrhovanému itineráru.
   - Príklady: „Páčia sa vám možnosti letov?“ „Vyhovuje vám hotel?“ „Chceli by ste pridať alebo odstrániť nejaké aktivity?“

6. **Úprava na základe spätnej väzby**
   - Upravte itinerár na základe spätnej väzby používateľa.
   - Vykonajte potrebné zmeny v odporúčaniach letov, ubytovania a aktivít, aby lepšie zodpovedali preferenciám používateľa.

7. **Záverečné potvrdenie**
   - Predložte používateľovi upravený itinerár na záverečné potvrdenie.
   - Príklad: „Na základe vašej spätnej väzby som vykonal úpravy. Tu je aktualizovaný itinerár. Vyzerá všetko v poriadku?“

8. **Rezervácia a potvrdenie**
   - Keď používateľ itinerár schváli, pokračujte rezerváciou letov, ubytovania a všetkých vopred naplánovaných aktivít.
   - Pošlite používateľovi podrobnosti potvrdenia.

9. **Priebežná podpora**
   - Buďte k dispozícii a pomáhajte používateľovi so všetkými zmenami alebo ďalšími požiadavkami pred cestou aj počas nej.
   - Príklad: „Ak budete počas cesty potrebovať ďalšiu pomoc, kedykoľvek sa na mňa obráťte!“

### Príklad interakcie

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

## 3. Korektívny systém RAG

Najprv začnime tým, že pochopíme rozdiel medzi nástrojom RAG a vopred načítaným kontextom.

![RAG verzus načítanie kontextu](../../../translated_images/sk/rag-vs-context.9eae588520c00921.webp)

### Generovanie s rozšíreným vyhľadávaním (RAG)

RAG kombinuje systém vyhľadávania s generatívnym modelom. Keď používateľ zadá otázku, systém vyhľadávania načíta relevantné dokumenty alebo údaje z externého zdroja a tieto získané informácie sa použijú na rozšírenie vstupu generatívneho modelu. Model tak môže vytvárať presnejšie odpovede, ktoré lepšie zodpovedajú kontextu.

V systéme RAG agent vyhľadáva relevantné informácie v znalostnej báze a používa ich na vytváranie vhodných odpovedí alebo činností.

### Prístup korektívneho RAG

Prístup korektívneho RAG sa zameriava na používanie techník RAG na opravovanie chýb a zlepšovanie presnosti agentov AI. Zahŕňa:

1. **Technika tvorby promptov**: Používanie konkrétnych promptov, ktoré agentovi pomáhajú vyhľadávať relevantné informácie.
2. **Nástroj**: Implementácia algoritmov a mechanizmov, ktoré agentovi umožňujú vyhodnocovať relevantnosť získaných informácií a vytvárať presné odpovede.
3. **Hodnotenie**: Priebežné posudzovanie výkonu agenta a vykonávanie úprav na zlepšenie jeho presnosti a efektívnosti.

#### Príklad: Korektívny RAG vo vyhľadávacom agentovi

Predstavte si vyhľadávacieho agenta, ktorý získava informácie z webu na zodpovedanie otázok používateľov. Prístup korektívneho RAG môže zahŕňať:

1. **Technika tvorby promptov**: Vytváranie vyhľadávacích dopytov na základe vstupu používateľa.
2. **Nástroj**: Používanie algoritmov spracovania prirodzeného jazyka a strojového učenia na zoradenie a filtrovanie výsledkov vyhľadávania.
3. **Hodnotenie**: Analýza spätnej väzby používateľov s cieľom identifikovať a opraviť nepresnosti v získaných informáciách.

### Korektívny RAG v Travel Agent

Korektívny RAG (generovanie s rozšíreným vyhľadávaním) zlepšuje schopnosť AI získavať a vytvárať informácie a zároveň opravovať prípadné nepresnosti. Pozrime sa, ako môže Travel Agent využívať prístup korektívneho RAG na poskytovanie presnejších a relevantnejších odporúčaní týkajúcich sa cestovania.

Zahŕňa:

- **Technika tvorby promptov:** Používanie konkrétnych promptov, ktoré agentovi pomáhajú vyhľadávať relevantné informácie.
- **Nástroj:** Implementácia algoritmov a mechanizmov, ktoré agentovi umožňujú vyhodnocovať relevantnosť získaných informácií a vytvárať presné odpovede.
- **Hodnotenie:** Priebežné posudzovanie výkonu agenta a vykonávanie úprav na zlepšenie jeho presnosti a efektívnosti.

#### Kroky na implementáciu korektívneho RAG v Travel Agent

1. **Úvodná interakcia s používateľom**
   - Travel Agent zisťuje úvodné preferencie používateľa, napríklad cieľovú destináciu, termíny cesty, rozpočet a záujmy.
   - Príklad:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Získanie informácií**
   - Travel Agent získava informácie o letoch, ubytovaní, atrakciách a reštauráciách na základe preferencií používateľa.
   - Príklad:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Vytvorenie úvodných odporúčaní**
   - Travel Agent na základe získaných informácií vytvára personalizovaný itinerár.
   - Príklad:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Zhromaždenie spätnej väzby používateľa**
   - Travel Agent požiada používateľa o spätnú väzbu k úvodným odporúčaniam.
   - Príklad:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proces korektívneho RAG**
   - **Technika tvorby promptov**: Travel Agent vytvára nové vyhľadávacie dopyty na základe spätnej väzby používateľa.
     - Príklad:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Nástroj**: Travel Agent používa algoritmy na zoradenie a filtrovanie nových výsledkov vyhľadávania, pričom kladie dôraz na relevantnosť vzhľadom na spätnú väzbu používateľa.
     - Príklad:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Hodnotenie**: Travel Agent priebežne posudzuje relevantnosť a presnosť svojich odporúčaní, analyzuje spätnú väzbu používateľa a vykonáva potrebné úpravy.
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

Tu je zjednodušený príklad kódu v jazyku Python, ktorý uplatňuje prístup korektívneho RAG v Travel Agent:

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

Predbežné načítanie kontextu zahŕňa načítanie relevantného kontextu alebo podkladových informácií do modelu pred spracovaním dopytu. To znamená, že model má k týmto informáciám prístup hneď od začiatku, čo mu môže pomôcť vytvárať informovanejšie odpovede bez potreby získavať počas spracovania ďalšie údaje.

Tu je zjednodušený príklad, ako by mohlo vyzerať predbežné načítanie kontextu v aplikácii cestovnej agentúry v Pythone:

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

1. **Inicializácia (metóda `__init__`)**: Trieda `TravelAgent` vopred načíta slovník obsahujúci informácie o obľúbených destináciách, ako sú Paríž, Tokio, New York a Sydney. Tento slovník obsahuje podrobnosti, ako sú krajina, mena, jazyk a hlavné atrakcie pre každú destináciu.

2. **Získavanie informácií (metóda `get_destination_info`)**: Keď sa používateľ opýta na konkrétnu destináciu, metóda `get_destination_info` načíta relevantné informácie z vopred načítaného kontextového slovníka.

Vďaka predbežnému načítaniu kontextu môže aplikácia cestovnej agentúry rýchlo odpovedať na otázky používateľov bez toho, aby musela tieto informácie v reálnom čase získavať z externého zdroja. Vďaka tomu je aplikácia efektívnejšia a pohotovejšia.

### Vytvorenie východiskového plánu s cieľom pred iteráciami

Vytvorenie východiskového plánu s cieľom znamená začať s jasným zámerom alebo cieľovým výsledkom. Vopred definovaný cieľ môže model používať ako hlavný princíp počas celého iteratívneho procesu. Pomáha to zabezpečiť, aby sa každá iterácia približovala k dosiahnutiu želaného výsledku, čím sa proces stáva efektívnejším a cielenejším.

Tu je príklad, ako by ste mohli vytvoriť východiskový cestovný plán s cieľom pred iteráciami pre cestovnú agentúru v Pythone:

### Scenár

Cestovná agentúra chce klientovi naplánovať dovolenku na mieru. Cieľom je vytvoriť cestovný itinerár, ktorý maximalizuje spokojnosť klienta na základe jeho preferencií a rozpočtu.

### Kroky

1. Definujte preferencie a rozpočet klienta.
2. Vytvorte východiskový plán na základe týchto preferencií.
3. Vylepšujte plán iteráciami a optimalizujte ho tak, aby bol klient čo najspokojnejší.

#### Kód v Pythone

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

1. **Inicializácia (metóda `__init__`)**: Trieda `TravelAgent` sa inicializuje zoznamom možných destinácií, z ktorých každá má atribúty, ako sú názov, cena a typ aktivity.

2. **Vytvorenie východiskového plánu (metóda `bootstrap_plan`)**: Táto metóda vytvorí východiskový cestovný plán na základe preferencií a rozpočtu klienta. Prechádza zoznam destinácií a pridáva ich do plánu, ak zodpovedajú preferenciám klienta a zmestia sa do rozpočtu.

3. **Zhoda s preferenciami (metóda `match_preferences`)**: Táto metóda kontroluje, či destinácia zodpovedá preferenciám klienta.

4. **Iterovanie plánu (metóda `iterate_plan`)**: Táto metóda vylepšuje východiskový plán tým, že sa pokúša nahradiť každú destináciu v pláne vhodnejšou alternatívou, pričom zohľadňuje preferencie klienta a obmedzenia rozpočtu.

5. **Výpočet nákladov (metóda `calculate_cost`)**: Táto metóda vypočíta celkové náklady aktuálneho plánu vrátane prípadnej novej destinácie.

#### Príklad použitia

- **Východiskový plán**: Cestovná agentúra vytvorí východiskový plán na základe klientových preferencií týkajúcich sa pamiatok a rozpočtu 2000 $.
- **Vylepšený plán**: Cestovná agentúra iteráciami optimalizuje plán podľa preferencií a rozpočtu klienta.

Vytvorením východiskového plánu s jasným cieľom (napr. maximalizovať spokojnosť klienta) a jeho následným vylepšovaním pomocou iterácií môže cestovná agentúra pripraviť cestovný itinerár na mieru a optimalizovaný pre klienta. Tento prístup zabezpečuje, že cestovný plán od začiatku zodpovedá preferenciám a rozpočtu klienta a s každou iteráciou sa zlepšuje.

### Využitie LLM na zmenu poradia a hodnotenie

Veľké jazykové modely (LLM) možno použiť na zmenu poradia a hodnotenie tak, že posúdia relevantnosť a kvalitu získaných dokumentov alebo vygenerovaných odpovedí. Funguje to takto:

**Vyhľadávanie:** Počiatočný krok vyhľadávania získa na základe dopytu skupinu kandidátskych dokumentov alebo odpovedí.

**Zmena poradia:** LLM vyhodnotí týchto kandidátov a zmení ich poradie podľa relevantnosti a kvality. Tento krok zabezpečí, že sa najrelevantnejšie a najkvalitnejšie informácie zobrazia ako prvé.

**Hodnotenie:** LLM priradí každému kandidátovi skóre, ktoré vyjadruje jeho relevantnosť a kvalitu. To pomáha vybrať pre používateľa najlepšiu odpoveď alebo dokument.

Využitím LLM na zmenu poradia a hodnotenie môže systém poskytovať presnejšie a kontextovo relevantnejšie informácie, čím sa zlepšuje celková používateľská skúsenosť.

Tu je príklad, ako by cestovná agentúra mohla v Pythone použiť veľký jazykový model (LLM) na zmenu poradia a hodnotenie cestovných destinácií na základe preferencií používateľa:

#### Scenár – cestovanie podľa preferencií

Cestovná agentúra chce klientovi odporučiť najlepšie cestovné destinácie na základe jeho preferencií. LLM pomôže zmeniť poradie destinácií a ohodnotiť ich, aby sa zobrazili najrelevantnejšie možnosti.

#### Kroky:

1. Zozbierajte preferencie používateľa.
2. Získajte zoznam možných cestovných destinácií.
3. Pomocou LLM zmeňte poradie destinácií a ohodnoťte ich na základe preferencií používateľa.

Tu je návod, ako môžete upraviť predchádzajúci príklad a použiť služby Azure OpenAI:

#### Požiadavky

1. Musíte mať predplatné Azure.
2. Vytvorte zdroj Azure OpenAI a získajte kľúč API.

#### Ukážkový kód v Pythone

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

1. **Inicializácia**: Trieda `TravelAgent` sa inicializuje zoznamom možných cestovných destinácií, z ktorých každá má atribúty, ako sú názov a opis.

2. **Získanie odporúčaní (metóda `get_recommendations`)**: Táto metóda vytvorí výzvu pre službu Azure OpenAI na základe preferencií používateľa a odošle požiadavku HTTP POST do rozhrania Azure OpenAI API, aby získala destinácie s upraveným poradím a prideleným skóre.

3. **Generovanie výzvy (metóda `generate_prompt`)**: Táto metóda zostaví výzvu pre Azure OpenAI vrátane preferencií používateľa a zoznamu destinácií. Výzva nasmeruje model, aby zmenil poradie destinácií a ohodnotil ich na základe zadaných preferencií.

4. **Volanie API**: Knižnica `requests` sa používa na odoslanie požiadavky HTTP POST na koncový bod Azure OpenAI API. Odpoveď obsahuje destinácie s upraveným poradím a prideleným skóre.

5. **Príklad použitia**: Cestovná agentúra zhromaždí preferencie používateľa (napr. záujem o pamiatky a rozmanitú kultúru) a pomocou služby Azure OpenAI získa odporúčania cestovných destinácií s upraveným poradím a prideleným skóre.

Nezabudnite nahradiť `your_azure_openai_api_key` skutočným kľúčom Azure OpenAI API a `https://your-endpoint.com/...` skutočnou URL adresou koncového bodu nasadenia Azure OpenAI.

Využitím LLM na zmenu poradia a hodnotenie môže cestovná agentúra poskytovať klientom personalizovanejšie a relevantnejšie cestovné odporúčania, čím zlepší ich celkovú skúsenosť.

### RAG: technika tvorby výziev verzus nástroj

Generovanie rozšírené o vyhľadávanie (RAG) môže byť pri vývoji agentov AI technikou tvorby výziev aj nástrojom. Pochopenie rozdielu medzi nimi vám môže pomôcť efektívnejšie využívať RAG vo vašich projektoch.

#### RAG ako technika tvorby výziev

**Čo to je?**

- Ako technika tvorby výziev zahŕňa RAG formulovanie konkrétnych dopytov alebo výziev, ktoré usmerňujú vyhľadávanie relevantných informácií vo veľkom korpuse alebo databáze. Tieto informácie sa potom používajú na generovanie odpovedí alebo akcií.

**Ako to funguje:**

1. **Formulovanie výziev**: Vytvorte dobre štruktúrované výzvy alebo dopyty na základe aktuálnej úlohy alebo vstupu používateľa.
2. **Získavanie informácií**: Pomocou výziev vyhľadajte relevantné údaje v existujúcej znalostnej báze alebo súbore údajov.
3. **Generovanie odpovede**: Skombinujte získané informácie s generatívnymi modelmi AI a vytvorte komplexnú a ucelenú odpoveď.

**Príklad z cestovnej agentúry**:

- Vstup používateľa: "Chcem navštíviť múzeá v Paríži."
- Výzva: "Nájdi najlepšie múzeá v Paríži."
- Získané informácie: Podrobnosti o múzeu Louvre, Musée d'Orsay atď.
- Vygenerovaná odpoveď: "Tu je niekoľko najlepších múzeí v Paríži: múzeum Louvre, Musée d'Orsay a Centre Pompidou."

#### RAG ako nástroj

**Čo to je?**

- Ako nástroj je RAG integrovaný systém, ktorý automatizuje proces vyhľadávania a generovania, vďaka čomu môžu vývojári jednoduchšie implementovať komplexné funkcie AI bez ručného vytvárania výziev pre každý dopyt.

**Ako to funguje:**

1. **Integrácia**: Začleňte RAG do architektúry agenta AI, aby mohol automaticky vykonávať úlohy vyhľadávania a generovania.
2. **Automatizácia**: Nástroj spravuje celý proces od prijatia vstupu používateľa až po vygenerovanie konečnej odpovede bez potreby zadávať konkrétne výzvy pre každý krok.
3. **Efektívnosť**: Zvyšuje výkon agenta zjednodušením procesu vyhľadávania a generovania, čo umožňuje rýchlejšie a presnejšie odpovede.

**Príklad z cestovnej agentúry**:

- Vstup používateľa: "Chcem navštíviť múzeá v Paríži."
- Nástroj RAG: Automaticky vyhľadá informácie o múzeách a vygeneruje odpoveď.
- Vygenerovaná odpoveď: "Tu je niekoľko najlepších múzeí v Paríži: múzeum Louvre, Musée d'Orsay a Centre Pompidou."

### Porovnanie

| Aspekt                 | Technika tvorby výziev                                    | Nástroj                                               |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ručné vs. automatické**| Ručné formulovanie výziev pre každý dopyt.                  | Automatizovaný proces vyhľadávania a generovania.      |
| **Kontrola**            | Poskytuje väčšiu kontrolu nad procesom vyhľadávania.        | Zjednodušuje a automatizuje vyhľadávanie a generovanie.|
| **Flexibilita**        | Umožňuje vytvárať výzvy na mieru podľa konkrétnych potrieb. | Efektívnejšie pri rozsiahlych implementáciách.         |
| **Zložitosť**         | Vyžaduje vytváranie a dolaďovanie výziev.                   | Jednoduchšie sa integruje do architektúry agenta AI.   |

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

Vyhodnocovanie relevantnosti je kľúčovým aspektom výkonu agenta AI. Zabezpečuje, aby informácie získané a vytvorené agentom boli vhodné, presné a užitočné pre používateľa. Pozrime sa, ako vyhodnocovať relevantnosť agentov AI vrátane praktických príkladov a techník.

#### Kľúčové pojmy pri vyhodnocovaní relevantnosti

1. **Vnímanie kontextu**:
   - Agent musí pochopiť kontext dopytu používateľa, aby mohol získať a vytvoriť relevantné informácie.
   - Príklad: Ak používateľ požiada o "najlepšie reštaurácie v Paríži", agent by mal zohľadniť jeho preferencie, napríklad typ kuchyne a rozpočet.

2. **Presnosť**:
   - Informácie poskytnuté agentom by mali byť fakticky správne a aktuálne.
   - Príklad: Odporúčanie reštaurácií, ktoré sú momentálne otvorené a majú dobré recenzie, namiesto zastaraných alebo zatvorených podnikov.

3. **Zámer používateľa**:
   - Agent by mal odhadnúť zámer používateľa, ktorý sa skrýva za dopytom, a poskytnúť tak čo najrelevantnejšie informácie.
   - Príklad: Ak používateľ požiada o "cenovo dostupné hotely", agent by mal uprednostniť lacnejšie možnosti.

4. **Spätná väzba**:
   - Priebežné zhromažďovanie a analyzovanie spätnej väzby od používateľov pomáha agentovi zdokonaľovať proces vyhodnocovania relevantnosti.
   - Príklad: Zohľadňovanie hodnotení a spätnej väzby používateľov k predchádzajúcim odporúčaniam na zlepšenie budúcich odpovedí.

#### Praktické techniky vyhodnocovania relevantnosti

1. **Bodovanie relevantnosti**:
   - Každej získanej položke priraďte skóre relevantnosti podľa toho, ako dobre zodpovedá dopytu a preferenciám používateľa.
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
   - Odstráňte nerelevantné položky a zostávajúce zoraďte podľa skóre relevantnosti.
   - Príklad:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Spracovanie prirodzeného jazyka (NLP)**:
   - Pomocou techník NLP porozumejte dopytu používateľa a získajte relevantné informácie.
   - Príklad:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Začlenenie spätnej väzby od používateľov**:
   - Zhromažďujte spätnú väzbu používateľov k poskytnutým odporúčaniam a využívajte ju na úpravu budúcich vyhodnotení relevantnosti.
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

#### Príklad: vyhodnocovanie relevantnosti v cestovnej agentúre

Tu je praktický príklad, ako môže cestovná agentúra vyhodnocovať relevantnosť cestovných odporúčaní:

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

Vyhľadávanie podľa zámeru zahŕňa pochopenie a interpretáciu skrytého účelu alebo cieľa, ktorý sa skrýva za dopytom používateľa, s cieľom získať a vytvoriť čo najrelevantnejšie a najužitočnejšie informácie. Tento prístup prekračuje rámec jednoduchého porovnávania kľúčových slov a zameriava sa na pochopenie skutočných potrieb a kontextu používateľa.

#### Kľúčové pojmy pri vyhľadávaní podľa zámeru

1. **Pochopenie zámeru používateľa**:
   - Zámer používateľa možno rozdeliť do troch hlavných typov: informačný, navigačný a transakčný.
     - **Informačný zámer**: Používateľ hľadá informácie o téme (napr. "Ktoré múzeá v Paríži sú najlepšie?").
     - **Navigačný zámer**: Používateľ chce prejsť na konkrétnu webovú lokalitu alebo stránku (napr. "Oficiálna webová lokalita múzea Louvre").
     - **Transakčný zámer**: Používateľ chce uskutočniť transakciu, napríklad rezervovať let alebo nakúpiť (napr. "Rezervovať let do Paríža").

2. **Vnímanie kontextu**:
   - Analýza kontextu dopytu používateľa pomáha presne určiť jeho zámer. Zahŕňa zohľadnenie predchádzajúcich interakcií, preferencií používateľa a konkrétnych podrobností aktuálneho dopytu.

3. **Spracovanie prirodzeného jazyka (NLP)**:
   - Na pochopenie a interpretáciu dopytov v prirodzenom jazyku, ktoré zadávajú používatelia, sa používajú techniky NLP. Patria sem úlohy, ako je rozpoznávanie entít, analýza sentimentu a parsovanie dopytov.

4. **Personalizácia**:
   - Personalizácia výsledkov vyhľadávania na základe histórie, preferencií a spätnej väzby používateľa zvyšuje relevantnosť získaných informácií.

#### Praktický príklad: vyhľadávanie podľa zámeru v cestovnej agentúre

Pozrime sa na príklad cestovnej agentúry a ukážme si, ako možno implementovať vyhľadávanie podľa zámeru.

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

4. **Vyhľadávanie a prispôsobenie výsledkov**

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

Agenti generujúci kód používajú modely AI na písanie a spúšťanie kódu, riešenie zložitých problémov a automatizáciu úloh.

### Agenti generujúci kód

Agenti generujúci kód používajú generatívne modely AI na písanie a spúšťanie kódu. Títo agenti dokážu riešiť zložité problémy, automatizovať úlohy a poskytovať cenné poznatky generovaním a spúšťaním kódu v rôznych programovacích jazykoch.

#### Praktické použitia

1. **Automatické generovanie kódu**: Generovanie úryvkov kódu na konkrétne úlohy, napríklad analýzu údajov, web scraping alebo strojové učenie.
2. **SQL ako RAG**: Používanie dotazov SQL na získavanie a manipuláciu s údajmi z databáz.
3. **Riešenie problémov**: Vytváranie a spúšťanie kódu na riešenie konkrétnych problémov, napríklad optimalizáciu algoritmov alebo analýzu údajov.

#### Príklad: Agent generujúci kód na analýzu údajov

Predstavte si, že navrhujete agenta generujúceho kód. Mohol by fungovať takto:

1. **Úloha**: Analyzovať súbor údajov s cieľom identifikovať trendy a vzory.
2. **Kroky**:
   - Načítať súbor údajov do nástroja na analýzu údajov.
   - Vygenerovať dotazy SQL na filtrovanie a agregáciu údajov.
   - Spustiť dotazy a načítať výsledky.
   - Použiť výsledky na vytvorenie vizualizácií a získanie poznatkov.
3. **Potrebné zdroje**: Prístup k súboru údajov, nástroje na analýzu údajov a možnosti práce s SQL.
4. **Skúsenosti**: Použiť výsledky predchádzajúcich analýz na zlepšenie presnosti a relevantnosti budúcich analýz.

### Príklad: Agent generujúci kód pre cestovnú kanceláriu

V tomto príklade navrhneme agenta generujúceho kód s názvom Travel Agent, ktorý bude používateľom pomáhať plánovať cesty generovaním a spúšťaním kódu. Tento agent dokáže pomocou generatívnej AI zvládať úlohy, ako je získavanie možností cestovania, filtrovanie výsledkov a zostavovanie itinerára.

#### Prehľad agenta generujúceho kód

1. **Zhromažďovanie preferencií používateľa**: Zbiera vstupy od používateľa, napríklad cieľ cesty, dátumy cestovania, rozpočet a záujmy.
2. **Generovanie kódu na získavanie údajov**: Generuje úryvky kódu na získavanie údajov o letoch, hoteloch a atrakciách.
3. **Spúšťanie vygenerovaného kódu**: Spúšťa vygenerovaný kód na získanie informácií v reálnom čase.
4. **Generovanie itinerára**: Zostavuje získané údaje do prispôsobeného cestovného plánu.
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

### Využitie environmentálneho povedomia a uvažovania

Zohľadnenie schémy tabuľky môže skutočne zlepšiť proces generovania dotazov využitím environmentálneho povedomia a uvažovania.

Tu je príklad, ako to možno urobiť:

1. **Porozumenie schéme**: Systém porozumie schéme tabuľky a použije tieto informácie na ukotvenie generovania dotazov.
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

1. **Povedomie o schéme**: Slovník `schema` určuje, ako sa majú preferencie upravovať na základe spätnej väzby. Zahŕňa polia ako `favorites` a `avoid` so zodpovedajúcimi úpravami.
2. **Úprava preferencií (metóda `adjust_based_on_feedback`)**: Táto metóda upravuje preferencie na základe spätnej väzby od používateľa a schémy.
3. **Úpravy na základe prostredia (metóda `adjust_based_on_environment`)**: Táto metóda prispôsobuje úpravy na základe schémy a spätnej väzby.
4. **Generovanie a spúšťanie dotazov**: Systém vygeneruje kód na získanie aktualizovaných údajov o letoch a hoteloch na základe upravených preferencií a simuluje spustenie týchto dotazov.
5. **Generovanie itinerára**: Systém vytvorí aktualizovaný itinerár na základe nových údajov o letoch, hoteloch a atrakciách.

Ak systém dokáže vnímať svoje prostredie a uvažovať na základe schémy, môže generovať presnejšie a relevantnejšie dotazy, čo vedie k lepším odporúčaniam na cestovanie a osobnejšiemu používateľskému zážitku.

### Používanie SQL ako techniky generovania s rozšíreným vyhľadávaním (RAG)

SQL (Structured Query Language) je výkonný nástroj na prácu s databázami. Ak sa SQL použije ako súčasť prístupu generovania s rozšíreným vyhľadávaním (RAG), môže z databáz získavať relevantné údaje, na základe ktorých možno vytvárať odpovede alebo akcie v agentoch AI. Pozrime sa, ako možno SQL použiť ako techniku RAG v kontexte agenta Travel Agent.

#### Kľúčové koncepty

1. **Práca s databázou**:
   - SQL sa používa na vytváranie dotazov do databáz, získavanie relevantných informácií a manipuláciu s údajmi.
   - Príklad: Získavanie podrobností o letoch, informácií o hoteloch a atrakciách z cestovnej databázy.

2. **Integrácia s RAG**:
   - Dotazy SQL sa generujú na základe vstupov a preferencií používateľa.
   - Získané údaje sa potom používajú na generovanie prispôsobených odporúčaní alebo akcií.

3. **Dynamické generovanie dotazov**:
   - Agent AI generuje dynamické dotazy SQL na základe kontextu a potrieb používateľa.
   - Príklad: Prispôsobenie dotazov SQL na filtrovanie výsledkov podľa rozpočtu, dátumov a záujmov.

#### Použitia

- **Automatické generovanie kódu**: Generovanie úryvkov kódu na konkrétne úlohy.
- **SQL ako RAG**: Používanie dotazov SQL na manipuláciu s údajmi.
- **Riešenie problémov**: Vytváranie a spúšťanie kódu na riešenie problémov.

**Príklad**:
Agent na analýzu údajov:

1. **Úloha**: Analyzovať súbor údajov a nájsť trendy.
2. **Kroky**:
   - Načítať súbor údajov.
   - Vygenerovať dotazy SQL na filtrovanie údajov.
   - Spustiť dotazy a načítať výsledky.
   - Vytvoriť vizualizácie a získať poznatky.
3. **Zdroje**: Prístup k súboru údajov, možnosti práce s SQL.
4. **Skúsenosti**: Použiť predchádzajúce výsledky na zlepšenie budúcich analýz.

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

Využitím SQL ako súčasti techniky generovania s rozšíreným vyhľadávaním (RAG) môžu agenti AI, ako napríklad Travel Agent, dynamicky získavať a používať relevantné údaje na poskytovanie presných a prispôsobených odporúčaní.

### Príklad metakognície

Na ukážku implementácie metakognície vytvorme jednoduchého agenta, ktorý *premýšľa o svojom rozhodovacom procese* pri riešení problému. V tomto príklade vytvoríme systém, v ktorom sa agent pokúša optimalizovať výber hotela, potom však zhodnotí vlastné uvažovanie a upraví svoju stratégiu, keď urobí chybu alebo zvolí neoptimálne riešenie.

Nasimulujeme to pomocou jednoduchého príkladu, v ktorom agent vyberá hotely na základe kombinácie ceny a kvality, no zároveň svoje rozhodnutia „reflektuje“ a podľa toho ich upravuje.

#### Ako to ilustruje metakogníciu:

1. **Počiatočné rozhodnutie**: Agent vyberie najlacnejší hotel bez toho, aby chápal vplyv na kvalitu.
2. **Reflexia a vyhodnotenie**: Po počiatočnom výbere agent pomocou spätnej väzby od používateľa skontroluje, či je hotel „zlou“ voľbou. Ak zistí, že kvalita hotela bola príliš nízka, zamyslí sa nad svojím uvažovaním.
3. **Úprava stratégie**: Na základe reflexie agent zmení svoju stratégiu z „najlacnejší“ na „najvyššia_kvalita“, čím zlepší svoj rozhodovací proces v budúcich opakovaniach.

Tu je príklad:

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

#### Schopnosti agentov v oblasti metakognície

Kľúčová je schopnosť agenta:
- Vyhodnocovať svoje predchádzajúce rozhodnutia a rozhodovací proces.
- Upravovať svoju stratégiu na základe tejto reflexie, teda prejavovať metakogníciu v praxi.

Ide o jednoduchú formu metakognície, pri ktorej je systém schopný upravovať svoj proces uvažovania na základe internej spätnej väzby.

### Záver

Metakognícia je výkonný nástroj, ktorý môže výrazne rozšíriť schopnosti agentov AI. Začlenením metakognitívnych procesov môžete navrhovať inteligentnejších, prispôsobivejších a efektívnejších agentov. Pomocou ďalších zdrojov sa môžete podrobnejšie oboznámiť s fascinujúcim svetom metakognície v agentoch AI.

### Máte ďalšie otázky o návrhovom vzore metakognície?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o agentoch AI.

## Predchádzajúca lekcia

[Návrhový vzor pre viacerých agentov](../08-multi-agent/README.md)

## Nasledujúca lekcia

[Agenti AI v produkcii](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->