[![Többügynökös tervezés](../../../translated_images/hu/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(A lecke videójának megtekintéséhez kattints a fenti képre)_
# Metakogníció az AI-ügynökökben

## Bevezetés

A [Python-jegyzetfüzet](./code_samples/09-python-agent-framework.ipynb) egy Foundry-projektben fut a CLI-bejelentkezésed használatával. Kövesd a [kurzus beállítására vonatkozó útmutatót](../00-course-setup/README.md#verify-your-setup); az alábbi külön példában látható API-kulcsra nincs szükség a jegyzetfüzethez.

Üdvözlünk az AI-ügynökök metakogníciójáról szóló leckében! Ez a fejezet azoknak a kezdőknek készült, akiket érdekel, hogyan gondolkodhatnak az AI-ügynökök a saját gondolkodási folyamataikról. A lecke végére megérted az alapvető fogalmakat, és gyakorlati példák segítségével alkalmazhatod a metakogníciót az AI-ügynökök tervezése során.

## Tanulási célok

A lecke elvégzése után képes leszel:

1. Megérteni az ügynökdefiníciókban szereplő gondolkodási ciklusok következményeit.
2. Tervezési és értékelési technikákat használni az önkorrekcióra képes ügynökök támogatásához.
3. Saját ügynököket létrehozni, amelyek képesek kódot módosítani feladatok elvégzéséhez.

## Bevezetés a metakognícióba

A metakogníció magasabb rendű kognitív folyamatokra utal, amelyek során a saját gondolkodásunkról gondolkodunk. Az AI-ügynökök esetében ez azt jelenti, hogy képesek értékelni és módosítani a cselekvéseiket az öntudatosságuk és a korábbi tapasztalataik alapján. A metakogníció, vagyis a „gondolkodásról való gondolkodás” fontos fogalom az ágensalapú AI-rendszerek fejlesztésében. Lényege, hogy az AI-rendszerek tudatában vannak saját belső folyamataiknak, és képesek ennek megfelelően megfigyelni, szabályozni és módosítani a viselkedésüket. Hasonlóan ahhoz, ahogy mi is felmérjük a helyzetet vagy megvizsgálunk egy problémát. Ez az öntudatosság segíthet az AI-rendszereknek jobb döntéseket hozni, hibákat felismerni és idővel javítani a teljesítményüket – ismét visszakapcsolva a Turing-teszthez és ahhoz a vitához, hogy az AI átveszi-e majd az uralmat.

Az ágensalapú AI-rendszerek esetében a metakogníció több kihívás megoldásában segíthet, például:
- Átláthatóság: Annak biztosítása, hogy az AI-rendszerek meg tudják magyarázni az érvelésüket és a döntéseiket.
- Érvelés: Az AI-rendszerek információszintézisre és megalapozott döntések meghozatalára való képességének javítása.
- Alkalmazkodás: Lehetővé tenni az AI-rendszerek számára, hogy alkalmazkodjanak az új környezetekhez és a változó feltételekhez.
- Észlelés: Az AI-rendszerek pontosságának javítása a környezetükből származó adatok felismerése és értelmezése során.

### Mi a metakogníció?

A metakogníció, vagyis a „gondolkodásról való gondolkodás” egy magasabb rendű kognitív folyamat, amely magában foglalja a saját kognitív folyamataink tudatosítását és önszabályozását. Az AI területén a metakogníció képessé teszi az ügynököket arra, hogy értékeljék és módosítsák stratégiáikat és cselekvéseiket, ezáltal javítva problémamegoldó és döntéshozó képességüket. A metakogníció megértésével olyan AI-ügynököket tervezhetsz, amelyek nemcsak intelligensebbek, hanem alkalmazkodóbbak és hatékonyabbak is. A valódi metakogníció során az AI kifejezetten a saját érveléséről érvel.

Példa: „Az olcsóbb járatokat részesítettem előnyben, mert… Lehet, hogy lemaradok a közvetlen járatokról, úgyhogy nézzük meg újra.”
Követi, hogyan vagy miért választott egy adott útvonalat.
- Megjegyzi, hogy hibázott, mert túlságosan a felhasználó legutóbbi preferenciáira támaszkodott, ezért nem csupán a végső ajánlást, hanem a döntéshozatali stratégiáját is módosítja.
- Olyan mintákat tár fel, mint például: „Valahányszor a felhasználó azt mondja, hogy »túl zsúfolt«, nemcsak bizonyos látványosságokat kell kihagynom, hanem azt is át kell gondolnom, hogy hibás-e a módszerem a »legnépszerűbb látványosságok« kiválasztására, ha mindig népszerűség szerint rangsorolok.”

### A metakogníció jelentősége az AI-ügynökökben

A metakogníció több okból is kulcsfontosságú az AI-ügynökök tervezésében:

![A metakogníció jelentősége](../../../translated_images/hu/importance-of-metacognition.b381afe9aae352f7.webp)

- Önreflexió: Az ügynökök felmérhetik saját teljesítményüket, és azonosíthatják a fejlesztendő területeket.
- Alkalmazkodóképesség: Az ügynökök a korábbi tapasztalataik és a változó környezet alapján módosíthatják stratégiáikat.
- Hibajavítás: Az ügynökök önállóan észlelhetik és kijavíthatják a hibákat, így pontosabb eredményekhez jutnak.
- Erőforrás-gazdálkodás: Az ügynökök a cselekvéseik megtervezésével és értékelésével optimalizálhatják az erőforrások, például az idő és a számítási kapacitás felhasználását.

## Az AI-ügynök összetevői

Mielőtt belemennénk a metakognitív folyamatokba, fontos megérteni az AI-ügynökök alapvető összetevőit. Egy AI-ügynök jellemzően a következőkből áll:

- Személyiség: Az ügynök személyisége és jellemzői, amelyek meghatározzák, hogyan kommunikál a felhasználókkal.
- Eszközök: Az ügynök által végrehajtható képességek és funkciók.
- Készségek: Az ügynök birtokában lévő tudás és szakértelem.

Ezek az összetevők együtt egy „szakértelem-egységet” alkotnak, amely meghatározott feladatok elvégzésére képes.

**Példa**:
Gondoljunk egy utazási ügynökre: ez egy olyan ügynökszolgáltatás, amely nemcsak megtervezi a nyaralásodat, hanem az útvonalát is módosítja a valós idejű adatok és az ügyfelek korábbi utazási tapasztalatai alapján.

### Példa: metakogníció egy utazási ügynöki szolgáltatásban

Képzeld el, hogy egy AI-alapú utazási ügynöki szolgáltatást tervezel. Ez az „Travel Agent” nevű ügynök segít a felhasználóknak megtervezni a nyaralásukat. A metakogníció beépítéséhez a Travel Agentnek az öntudatossága és korábbi tapasztalatai alapján kell értékelnie és módosítania a cselekvéseit. Íme, hogyan játszhat szerepet a metakogníció:

#### Aktuális feladat

Az aktuális feladat egy párizsi utazás megtervezésében segíteni a felhasználónak.

#### A feladat elvégzésének lépései

1. **A felhasználói preferenciák összegyűjtése**: Kérdezd meg a felhasználót az utazás időpontjáról, a költségkeretéről, az érdeklődési köreiről (pl. múzeumok, konyha, vásárlás) és az esetleges különleges igényeiről.
2. **Információk lekérése**: Keress a felhasználó preferenciáinak megfelelő repülőjáratokat, szállásokat, látványosságokat és éttermeket.
3. **Ajánlások összeállítása**: Készíts személyre szabott útitervet a járatok adataival, a szállodafoglalásokkal és a javasolt programokkal.
4. **Módosítás a visszajelzések alapján**: Kérj visszajelzést a felhasználótól az ajánlásokról, és végezd el a szükséges módosításokat.

#### Szükséges erőforrások

- Hozzáférés a repülőjegy- és szállodafoglalási adatbázisokhoz.
- Információk a párizsi látványosságokról és éttermekről.
- Korábbi interakciókból származó felhasználói visszajelzések.

#### Tapasztalat és önreflexió

A Travel Agent a metakogníció segítségével értékeli a teljesítményét, és tanul a korábbi tapasztalataiból. Például:

1. **A felhasználói visszajelzések elemzése**: A Travel Agent áttekinti a felhasználói visszajelzéseket, hogy megállapítsa, mely ajánlások nyerték el a felhasználók tetszését, és melyek nem. Ennek megfelelően módosítja a jövőbeli javaslatait.
2. **Alkalmazkodóképesség**: Ha egy felhasználó korábban jelezte, hogy nem szereti a zsúfolt helyeket, a Travel Agent a jövőben elkerüli a népszerű turistalátványosságok ajánlását csúcsidőben.
3. **Hibajavítás**: Ha a Travel Agent hibázott egy korábbi foglalás során, például már teljesen lefoglalt szállodát ajánlott, megtanulja, hogy ajánlások megtétele előtt alaposabban ellenőrizze a szabad helyeket.

#### Gyakorlati példa fejlesztőknek

Íme egy leegyszerűsített példa arra, hogyan nézhet ki a Travel Agent kódja a metakogníció beépítésekor:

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

#### Miért fontos a metakogníció?

- **Önreflexió**: Az ügynökök elemezhetik a teljesítményüket, és azonosíthatják a fejlesztendő területeket.
- **Alkalmazkodóképesség**: Az ügynökök a visszajelzések és a változó feltételek alapján módosíthatják stratégiáikat.
- **Hibajavítás**: Az ügynökök önállóan észlelhetik és kijavíthatják a hibákat.
- **Erőforrás-gazdálkodás**: Az ügynökök optimalizálhatják az erőforrások, például az idő és a számítási kapacitás felhasználását.

A metakogníció beépítésével a Travel Agent személyre szabottabb és pontosabb utazási ajánlásokat tud adni, javítva ezzel az általános felhasználói élményt.

---

## 2. Tervezés az ügynökökben

A tervezés az AI-ügynökök viselkedésének egyik alapvető eleme. Magában foglalja a cél eléréséhez szükséges lépések felvázolását az aktuális állapot, az erőforrások és a lehetséges akadályok figyelembevételével.

### A tervezés elemei

- **Aktuális feladat**: Határozd meg egyértelműen a feladatot.
- **A feladat elvégzésének lépései**: Bontsd a feladatot kezelhető lépésekre.
- **Szükséges erőforrások**: Azonosítsd a szükséges erőforrásokat.
- **Tapasztalat**: Használd fel a korábbi tapasztalatokat a tervezéshez.

**Példa**:
Íme azok a lépések, amelyeket a Travel Agentnek meg kell tennie ahhoz, hogy hatékonyan segítsen a felhasználónak az utazás megtervezésében:

### A Travel Agent lépései

1. **A felhasználói preferenciák összegyűjtése**
   - Kérdezd meg a felhasználót az utazás időpontjáról, a költségkeretéről, az érdeklődési köreiről és az esetleges különleges igényeiről.
   - Példák: „Mikor tervezel utazni?” „Mekkora a költségkereted?” „Milyen tevékenységeket szeretsz nyaralás közben?”

2. **Információk lekérése**
   - Keress a felhasználói preferenciáknak megfelelő utazási lehetőségeket.
   - **Repülőjáratok**: Keress a felhasználó költségkeretének és a számára megfelelő utazási időpontoknak megfelelő elérhető járatokat.
   - **Szállások**: Keress a felhasználó elhelyezkedésre, árra és szolgáltatásokra vonatkozó preferenciáinak megfelelő szállodákat vagy kiadó ingatlanokat.
   - **Látványosságok és éttermek**: Azonosítsd azokat a népszerű látványosságokat, programokat és étkezési lehetőségeket, amelyek megfelelnek a felhasználó érdeklődési köreinek.

3. **Ajánlások összeállítása**
   - Állítsd össze a lekért információkból a személyre szabott útitervet.
   - Add meg a járatokra vonatkozó lehetőségeket, a szállodafoglalásokat és a javasolt programokat, és ügyelj arra, hogy az ajánlásokat a felhasználó preferenciáihoz igazítsd.

4. **Az útiterv bemutatása a felhasználónak**
   - Oszd meg a javasolt útitervet a felhasználóval, hogy átnézhesse.
   - Példa: „Íme egy javasolt útiterv a párizsi utazásodhoz. Tartalmazza a járatok adatait, a szállodafoglalásokat, valamint az ajánlott programok és éttermek listáját. Mondd el, mit gondolsz!”

5. **Visszajelzés kérése**
   - Kérj visszajelzést a felhasználótól a javasolt útitervről.
   - Példák: „Tetszenek a járatlehetőségek?” „Megfelel az igényeidnek a szálloda?” „Van olyan program, amelyet hozzáadnál vagy törölnél?”

6. **Módosítás a visszajelzések alapján**
   - Módosítsd az útitervet a felhasználó visszajelzései alapján.
   - Végezd el a szükséges módosításokat a repülőjáratokra, a szállásokra és a programokra vonatkozó ajánlásokon, hogy jobban megfeleljenek a felhasználó preferenciáinak.

7. **Végső megerősítés**
   - Mutasd be a frissített útitervet a felhasználónak végső jóváhagyásra.
   - Példa: „A visszajelzésed alapján elvégeztem a módosításokat. Íme a frissített útiterv. Minden rendben van?”

8. **Foglalás és visszaigazolás**
   - Miután a felhasználó jóváhagyta az útitervet, foglald le a repülőjáratokat, a szállásokat és az előre megtervezett programokat.
   - Küldd el a visszaigazolás részleteit a felhasználónak.

9. **Folyamatos támogatás nyújtása**
   - Maradj elérhető, hogy segíts a felhasználónak az utazás előtt és alatt felmerülő módosításokkal vagy további kérésekkel.
   - Példa: „Ha az utazásod alatt további segítségre van szükséged, bármikor fordulj hozzám!”

### Példapárbeszéd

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

## 3. Korrekciós RAG-rendszer

Először kezdjük azzal, hogy megértjük a RAG-eszköz és az előzetes kontextusbetöltés közötti különbséget.

![RAG és kontextusbetöltés](../../../translated_images/hu/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

A RAG egyesíti a visszakereső rendszert egy generatív modellel. Amikor lekérdezést küldenek be, a visszakereső rendszer releváns dokumentumokat vagy adatokat kér le egy külső forrásból, majd ezeket a lekért információkat a generatív modell bemenetének kiegészítésére használja. Ez segít a modellnek pontosabb és a kontextus szempontjából relevánsabb válaszokat generálni.

Egy RAG-rendszerben az ügynök releváns információkat keres vissza egy tudásbázisból, és ezeket használja fel megfelelő válaszok vagy műveletek generálására.

### Korrekciós RAG-megközelítés

A korrekciós RAG-megközelítés arra összpontosít, hogy a RAG-technikák segítségével kijavítsa a hibákat és javítsa az AI-ügynökök pontosságát. Ennek részei:

1. **Promptolási technika**: Konkrét promptok használata, amelyek irányítják az ügynököt a releváns információk visszakeresésében.
2. **Eszköz**: Algoritmusok és mechanizmusok megvalósítása, amelyek lehetővé teszik az ügynök számára a lekért információk relevanciájának értékelését és pontos válaszok generálását.
3. **Értékelés**: Az ügynök teljesítményének folyamatos felmérése és módosítások végrehajtása a pontosság és a hatékonyság javítása érdekében.

#### Példa: korrekciós RAG egy keresőügynökben

Vegyünk egy keresőügynököt, amely a weben keres információkat a felhasználói kérdések megválaszolásához. A korrekciós RAG-megközelítés a következőket foglalhatja magában:

1. **Promptolási technika**: Keresési lekérdezések megfogalmazása a felhasználó bemenete alapján.
2. **Eszköz**: Természetesnyelv-feldolgozási és gépi tanulási algoritmusok használata a keresési eredmények rangsorolására és szűrésére.
3. **Értékelés**: A felhasználói visszajelzések elemzése a lekért információk pontatlanságainak felismerésére és kijavítására.

### Korrekciós RAG a Travel Agentben

A korrekciós RAG (Retrieval-Augmented Generation) javítja az AI információ-visszakeresési és -generálási képességét, miközben kijavítja az esetleges pontatlanságokat. Nézzük meg, hogyan használhatja a Travel Agent a korrekciós RAG-megközelítést pontosabb és relevánsabb utazási ajánlások nyújtására.

Ennek részei:

- **Promptolási technika:** Konkrét promptok használata, amelyek irányítják az ügynököt a releváns információk visszakeresésében.
- **Eszköz:** Algoritmusok és mechanizmusok megvalósítása, amelyek lehetővé teszik az ügynök számára a lekért információk relevanciájának értékelését és pontos válaszok generálását.
- **Értékelés:** Az ügynök teljesítményének folyamatos felmérése és módosítások végrehajtása a pontosság és a hatékonyság javítása érdekében.

#### A korrekciós RAG megvalósításának lépései a Travel Agentben

1. **Kezdeti interakció a felhasználóval**
   - A Travel Agent összegyűjti a felhasználó kezdeti preferenciáit, például az úti célt, az utazás időpontját, a költségkeretet és az érdeklődési köröket.
   - Példa:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Információk visszakeresése**
   - A Travel Agent a felhasználói preferenciák alapján információkat keres a repülőjáratokról, a szállásokról, a látványosságokról és az éttermekről.
   - Példa:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Kezdeti ajánlások összeállítása**
   - A Travel Agent a lekért információk segítségével személyre szabott útitervet állít össze.
   - Példa:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Felhasználói visszajelzés gyűjtése**
   - A Travel Agent visszajelzést kér a felhasználótól a kezdeti ajánlásokról.
   - Példa:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrekciós RAG-folyamat**
   - **Promptolási technika**: A Travel Agent a felhasználói visszajelzések alapján új keresési lekérdezéseket fogalmaz meg.
     - Példa:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Eszköz**: A Travel Agent algoritmusokkal rangsorolja és szűri az új keresési eredményeket, a felhasználói visszajelzések alapján hangsúlyozva a relevanciát.
     - Példa:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Értékelés**: A Travel Agent folyamatosan értékeli ajánlásai relevanciáját és pontosságát a felhasználói visszajelzések elemzésével, és elvégzi a szükséges módosításokat.
     - Példa:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Gyakorlati példa

Íme egy leegyszerűsített Python-kódpélda, amely a korrekciós RAG-megközelítést alkalmazza a Travel Agentben:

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

### Proaktív kontextusbetöltés

A proaktív kontextusbetöltés során a modell egy lekérdezés feldolgozása előtt betölti a releváns kontextust vagy háttérinformációkat. Ez azt jelenti, hogy a modell kezdettől fogva hozzáfér ezekhez az információkhoz, így megalapozottabb válaszokat tud generálni anélkül, hogy a folyamat során további adatokat kellene lekérnie.

Íme egy leegyszerűsített példa arra, hogyan nézhet ki a proaktív kontextusbetöltés egy Pythonban készült utazási ügynöki alkalmazás esetében:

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

#### Magyarázat

1. **Inicializálás (`__init__` metódus)**: A `TravelAgent` osztály előre betölt egy szótárat, amely olyan népszerű úti célokról tartalmaz információkat, mint Párizs, Tokió, New York és Sydney. A szótár minden úti cél esetében olyan adatokat tartalmaz, mint az ország, a pénznem, a nyelv és a főbb látnivalók.

2. **Információk lekérése (`get_destination_info` metódus)**: Amikor a felhasználó egy adott úti célról kérdez, a `get_destination_info` metódus lekéri a releváns információkat az előre betöltött kontextusszótárból.

A kontextus előzetes betöltésével az utazási ügynöki alkalmazás gyorsan válaszolhat a felhasználók kérdéseire anélkül, hogy valós időben külső forrásból kellene lekérnie ezeket az információkat. Ez hatékonyabbá és gyorsabbá teszi az alkalmazást.

### A terv elindítása egy céllal, majd iterálás

A terv cél alapján történő elindítása azt jelenti, hogy egyértelmű céllal vagy kívánt eredménnyel kezdünk. A cél előzetes meghatározásával a modell irányelvként használhatja azt az iteratív folyamat során. Ez segít biztosítani, hogy minden iteráció közelebb vigyen a kívánt eredmény eléréséhez, így a folyamat hatékonyabb és fókuszáltabb lesz.

Íme egy példa arra, hogyan indíthatunk el egy utazási tervet egy céllal, majd finomíthatjuk iterációval egy Pythonban készült utazási ügynöki alkalmazásban:

### Forgatókönyv

Egy utazási ügynök személyre szabott nyaralást szeretne tervezni egy ügyfélnek. A cél olyan útiterv készítése, amely az ügyfél preferenciái és költségkerete alapján maximalizálja az elégedettségét.

### Lépések

1. Határozza meg az ügyfél preferenciáit és költségkeretét.
2. Készítse el a kezdeti tervet ezek alapján a preferenciák alapján.
3. Finomítsa a tervet iterációval, az ügyfél elégedettségének optimalizálásával.

#### Python-kód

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

#### A kód magyarázata

1. **Inicializálás (`__init__` metódus)**: A `TravelAgent` osztály potenciális úti célok listájával inicializálódik. Minden úti cél olyan attribútumokkal rendelkezik, mint a név, a költség és a tevékenység típusa.

2. **A terv elindítása (`bootstrap_plan` metódus)**: Ez a metódus kezdeti utazási tervet készít az ügyfél preferenciái és költségkerete alapján. Végigiterál az úti célok listáján, és hozzáadja őket a tervhez, ha megfelelnek az ügyfél preferenciáinak, és beleférnek a költségkeretbe.

3. **Preferenciák egyeztetése (`match_preferences` metódus)**: Ez a metódus ellenőrzi, hogy egy úti cél megfelel-e az ügyfél preferenciáinak.

4. **A terv iterálása (`iterate_plan` metódus)**: Ez a metódus finomítja a kezdeti tervet úgy, hogy megpróbálja a terv minden úti célját egy jobb egyezéssel rendelkezőre cserélni, figyelembe véve az ügyfél preferenciáit és költségkeretét.

5. **Költség kiszámítása (`calculate_cost` metódus)**: Ez a metódus kiszámítja az aktuális terv teljes költségét, beleértve egy lehetséges új úti célt is.

#### Példahasználat

- **Kezdeti terv**: Az utazási ügynök kezdeti tervet készít az ügyfél városnézés iránti preferenciái és 2000 dolláros költségkerete alapján.
- **Finomított terv**: Az utazási ügynök iterál a terven, optimalizálva azt az ügyfél preferenciáihoz és költségkeretéhez.

Azzal, hogy az utazási ügynök egyértelmű céllal (például az ügyfél elégedettségének maximalizálásával) indítja el a tervet, majd iterációval finomítja azt, személyre szabott és optimalizált útitervet készíthet az ügyfél számára. Ez a megközelítés biztosítja, hogy az utazási terv már a kezdetektől igazodjon az ügyfél preferenciáihoz és költségkeretéhez, majd minden iterációval tovább javuljon.

### Az LLM használata az újrarangsoroláshoz és a pontozáshoz

A nagy nyelvi modellek (LLM-ek) a lekért dokumentumok vagy generált válaszok relevanciájának és minőségének értékelésével használhatók újrarangsorolásra és pontozásra. Így működik:

**Lekérés:** A kezdeti lekérési lépés a lekérdezés alapján lekéri a lehetséges dokumentumok vagy válaszok egy csoportját.

**Újrarangsorolás:** Az LLM kiértékeli ezeket a lehetséges elemeket, és relevanciájuk, valamint minőségük alapján újrarangsorolja őket. Ez a lépés biztosítja, hogy a legrelevánsabb és legjobb minőségű információk jelenjenek meg elsőként.

**Pontozás:** Az LLM pontszámot rendel minden lehetséges elemhez, tükrözve azok relevanciáját és minőségét. Ez segít kiválasztani a felhasználó számára legjobb választ vagy dokumentumot.

Az LLM-ek újrarangsorolásra és pontozásra való felhasználásával a rendszer pontosabb és a kontextus szempontjából relevánsabb információkat nyújthat, javítva a felhasználói élményt.

Íme egy példa arra, hogyan használhat egy utazási ügynök nagy nyelvi modellt (LLM) a felhasználói preferenciák alapján kiválasztott úti célok újrarangsorolására és pontozására Pythonban:

#### Forgatókönyv – Utazás a preferenciák alapján

Egy utazási ügynök a felhasználó preferenciái alapján szeretné ajánlani a legjobb úti célokat az ügyfélnek. Az LLM segít újrarangsorolni és pontozni az úti célokat, hogy a legrelevánsabb lehetőségek jelenjenek meg.

#### Lépések:

1. Gyűjtse össze a felhasználói preferenciákat.
2. Kérje le a lehetséges úti célok listáját.
3. Használja az LLM-et az úti célok felhasználói preferenciák alapján történő újrarangsorolásához és pontozásához.

Így módosíthatja az előző példát az Azure OpenAI Services használatához:

#### Követelmények

1. Rendelkeznie kell Azure-előfizetéssel.
2. Hozzon létre egy Azure OpenAI-erőforrást, és szerezze be az API-kulcsát.

#### Példa Python-kód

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

#### A kód magyarázata – Preferenciaértékelő

1. **Inicializálás**: A `TravelAgent` osztály a lehetséges úti célok listájával inicializálódik; mindegyik olyan attribútumokkal rendelkezik, mint a név és a leírás.

2. **Ajánlások lekérése (`get_recommendations` metódus)**: Ez a metódus a felhasználó preferenciái alapján promptot állít elő az Azure OpenAI szolgáltatás számára, majd HTTP POST-kérést küld az Azure OpenAI API-nak az újrarangsorolt és pontozott úti célok lekéréséhez.

3. **Prompt generálása (`generate_prompt` metódus)**: Ez a metódus promptot állít össze az Azure OpenAI számára, beleértve a felhasználó preferenciáit és az úti célok listáját. A prompt arra irányítja a modellt, hogy a megadott preferenciák alapján rangsorolja újra és pontozza az úti célokat.

4. **API-hívás**: A `requests` könyvtár HTTP POST-kérés küldésére szolgál az Azure OpenAI API-végpontjára. A válasz az újrarangsorolt és pontozott úti célokat tartalmazza.

5. **Példahasználat**: Az utazási ügynök összegyűjti a felhasználói preferenciákat (például a városnézés és a sokszínű kultúra iránti érdeklődést), majd az Azure OpenAI szolgáltatással újrarangsorolt és pontozott utazási ajánlásokat kér le.

Ne felejtse el a `your_azure_openai_api_key` helyére a tényleges Azure OpenAI API-kulcsát, a `https://your-endpoint.com/...` helyére pedig az Azure OpenAI-telepítés tényleges végpont-URL-jét írni.

Az LLM újrarangsorolásra és pontozásra való felhasználásával az utazási ügynök személyre szabottabb és relevánsabb utazási ajánlásokat nyújthat az ügyfeleknek, javítva az általános élményt.

### RAG: promptolási technika vagy eszköz

A visszakereséssel kiegészített generálás (RAG) egyszerre lehet promptolási technika és eszköz az AI-ügynökök fejlesztésében. A kettő közötti különbség megértése segíthet abban, hogy hatékonyabban használd a RAG-et a projektjeidben.

#### A RAG mint promptolási technika

**Mi ez?**

- Promptolási technikaként a RAG konkrét lekérdezések vagy promptok megfogalmazását jelenti, amelyek egy nagy korpuszból vagy adatbázisból származó releváns információk lekérését irányítják. Ezt az információt ezután válaszok vagy műveletek előállítására használják fel.

**Hogyan működik:**

1. **Promptok megfogalmazása**: Hozzon létre jól strukturált promptokat vagy lekérdezéseket az adott feladat vagy a felhasználó bemenete alapján.
2. **Információk lekérése**: A promptok segítségével keressen releváns adatokat egy meglévő tudásbázisból vagy adathalmazból.
3. **Válasz generálása**: A lekért információkat generatív AI-modellekkel kombinálva átfogó és összefüggő választ állíthat elő.

**Példa egy utazási ügynök esetében**:

- Felhasználói bemenet: „Párizsi múzeumokat szeretnék meglátogatni.”
- Prompt: „Keresse meg Párizs legjobb múzeumait.”
- Lekért információk: Adatok a Louvre-ról, a Musée d'Orsay-ról stb.
- Generált válasz: „Íme néhány Párizs legjobb múzeuma közül: a Louvre, a Musée d'Orsay és a Centre Pompidou.”

#### A RAG mint eszköz

**Mi ez?**

- Eszközként a RAG egy integrált rendszer, amely automatizálja a lekérési és generálási folyamatot, így a fejlesztők könnyebben valósíthatnak meg összetett AI-funkciókat anélkül, hogy minden lekérdezéshez kézzel kellene promptokat készíteniük.

**Hogyan működik:**

1. **Integráció**: Ágyazza be a RAG-et az AI-ügynök architektúrájába, így az automatikusan kezelheti a lekérési és generálási feladatokat.
2. **Automatizálás**: Az eszköz a teljes folyamatot kezeli a felhasználói bemenet fogadásától a végső válasz generálásáig, anélkül, hogy minden lépéshez külön promptokra lenne szükség.
3. **Hatékonyság**: A lekérési és generálási folyamat egyszerűsítésével javítja az ügynök teljesítményét, és gyorsabb, pontosabb válaszokat tesz lehetővé.

**Példa egy utazási ügynök esetében**:

- Felhasználói bemenet: „Párizsi múzeumokat szeretnék meglátogatni.”
- RAG-eszköz: Automatikusan lekéri a múzeumokkal kapcsolatos információkat, és választ generál.
- Generált válasz: „Íme néhány Párizs legjobb múzeuma közül: a Louvre, a Musée d'Orsay és a Centre Pompidou.”

### Összehasonlítás

| Szempont                | Promptolási technika                                        | Eszköz                                                |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Kézi vagy automatikus**| Promptok kézi megfogalmazása minden lekérdezéshez.         | Automatizált lekérési és generálási folyamat.         |
| **Irányítás**            | Nagyobb irányítást biztosít a lekérési folyamat felett.     | Egyszerűsíti és automatizálja a lekérést és a generálást.|
| **Rugalmasság**          | Lehetővé teszi az egyedi igényekhez igazított promptok használatát. | Hatékonyabb nagy léptékű megvalósítások esetén.       |
| **Összetettség**         | A promptok megírását és finomhangolását igényli.            | Könnyebben integrálható az AI-ügynök architektúrájába. |

### Gyakorlati példák

**Példa promptolási technikára:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Példa eszközre:**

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

### A relevancia értékelése

A relevancia értékelése kulcsfontosságú az AI-ügynök teljesítménye szempontjából. Biztosítja, hogy az ügynök által lekért és generált információk megfelelőek, pontosak és hasznosak legyenek a felhasználó számára. Nézzük meg, hogyan értékelhető a relevancia az AI-ügynökökben, gyakorlati példákkal és technikákkal együtt.

#### A relevancia értékelésének kulcsfogalmai

1. **Kontextusérzékenység**:
   - Az ügynöknek meg kell értenie a felhasználói lekérdezés kontextusát ahhoz, hogy releváns információkat kérjen le és állítson elő.
   - Példa: Ha a felhasználó „Párizs legjobb éttermeiről” kérdez, az ügynöknek figyelembe kell vennie a felhasználó preferenciáit, például a konyha típusát és a költségkeretet.

2. **Pontosság**:
   - Az ügynök által nyújtott információknak tényszerűen helyesnek és naprakésznek kell lenniük.
   - Példa: Jelenleg nyitva tartó, jó értékelésű éttermek ajánlása elavult vagy bezárt lehetőségek helyett.

3. **Felhasználói szándék**:
   - Az ügynöknek következtetnie kell a lekérdezés mögötti felhasználói szándékra, hogy a legrelevánsabb információkat nyújthassa.
   - Példa: Ha a felhasználó „megfizethető szállodákat” keres, az ügynöknek a kedvező árú lehetőségeket kell előnyben részesítenie.

4. **Visszacsatolási kör**:
   - A felhasználói visszajelzések folyamatos gyűjtése és elemzése segít az ügynöknek finomítani a relevanciaértékelési folyamatát.
   - Példa: A korábbi ajánlásokra adott felhasználói értékelések és visszajelzések beépítése a későbbi válaszok javítása érdekében.

#### Gyakorlati technikák a relevancia értékelésére

1. **Relevanciapontozás**:
   - Rendeljen relevanciapontszámot minden lekért elemhez aszerint, hogy mennyire felel meg a felhasználó lekérdezésének és preferenciáinak.
   - Példa:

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

2. **Szűrés és rangsorolás**:
   - Szűrje ki a nem releváns elemeket, és rangsorolja a többit a relevanciapontszámuk alapján.
   - Példa:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Természetesnyelv-feldolgozás (NLP)**:
   - Használjon NLP-technikákat a felhasználó lekérdezésének megértéséhez és a releváns információk lekéréséhez.
   - Példa:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Felhasználói visszajelzések integrálása**:
   - Gyűjtsön felhasználói visszajelzéseket a megadott ajánlásokról, és használja fel őket a későbbi relevanciaértékelések módosítására.
   - Példa:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Példa: A relevancia értékelése egy utazási ügynökben

Íme egy gyakorlati példa arra, hogyan értékelheti a Travel Agent az utazási ajánlások relevanciáját:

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

### Keresés a szándék alapján

A szándék alapján történő keresés során megértjük és értelmezzük a felhasználói lekérdezés mögötti célt vagy szándékot, hogy a legrelevánsabb és leghasznosabb információkat kérjük le és állítsuk elő. Ez a megközelítés túlmutat a kulcsszavak egyszerű egyeztetésén: a felhasználó tényleges igényeinek és kontextusának megértésére összpontosít.

#### A szándék alapján történő keresés kulcsfogalmai

1. **A felhasználói szándék megértése**:
   - A felhasználói szándék három fő típusba sorolható: információs, navigációs és tranzakciós.
     - **Információs szándék**: A felhasználó egy témáról keres információt (például: „Melyek Párizs legjobb múzeumai?”).
     - **Navigációs szándék**: A felhasználó egy adott webhelyre vagy oldalra szeretne eljutni (például: „A Louvre Múzeum hivatalos webhelye”).
     - **Tranzakciós szándék**: A felhasználó tranzakciót szeretne végrehajtani, például repülőjegyet foglalni vagy vásárolni (például: „Foglaljon repülőjegyet Párizsba”).

2. **Kontextusérzékenység**:
   - A felhasználói lekérdezés kontextusának elemzése segít a szándék pontos azonosításában. Ennek része a korábbi interakciók, a felhasználói preferenciák és az aktuális lekérdezés konkrét részleteinek figyelembevétele.

3. **Természetesnyelv-feldolgozás (NLP)**:
   - Az NLP-technikák segítségével megérthetők és értelmezhetők a felhasználók természetes nyelven megfogalmazott lekérdezései. Ide tartozik például az entitásfelismerés, az érzelemelemzés és a lekérdezések elemzése.

4. **Személyre szabás**:
   - A keresési eredményeknek a felhasználó előzményei, preferenciái és visszajelzései alapján történő személyre szabása növeli a lekért információk relevanciáját.

#### Gyakorlati példa: Keresés a szándék alapján egy utazási ügynökben

Nézzük meg a Travel Agent példáján, hogyan valósítható meg a szándék alapján történő keresés.

1. **Felhasználói preferenciák összegyűjtése**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **A felhasználói szándék megértése**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kontextusérzékenység**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Eredmények keresése és személyre szabása**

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

5. **Példa a használatra**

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

## 4. Kódgenerálás eszközként

A kódgeneráló ügynökök AI-modelleket használnak kód írására és futtatására, összetett problémák megoldására és feladatok automatizálására.

### Kódgeneráló ügynökök

A kódgeneráló ügynökök generatív AI-modelleket használnak kód írására és futtatására. Ezek az ügynökök összetett problémákat oldhatnak meg, feladatokat automatizálhatnak, valamint értékes betekintést nyújthatnak azáltal, hogy különböző programozási nyelveken kódot generálnak és futtatnak.

#### Gyakorlati alkalmazások

1. **Automatizált kódgenerálás**: Kódrészletek generálása konkrét feladatokhoz, például adatelemzéshez, webes adatgyűjtéshez vagy gépi tanuláshoz.
2. **SQL mint RAG**: SQL-lekérdezések használata adatok adatbázisokból való lekérésére és kezelésére.
3. **Problémamegoldás**: Kód létrehozása és futtatása konkrét problémák megoldására, például algoritmusok optimalizálására vagy adatok elemzésére.

#### Példa: Kódgeneráló ügynök adatelemzéshez

Képzelje el, hogy egy kódgeneráló ügynököt tervez. Így működhet:

1. **Feladat**: Egy adatkészlet elemzése trendek és mintázatok azonosításához.
2. **Lépések**:
   - Az adatkészlet betöltése egy adatelemző eszközbe.
   - SQL-lekérdezések generálása az adatok szűréséhez és összesítéséhez.
   - A lekérdezések végrehajtása és az eredmények lekérése.
   - Az eredmények felhasználása vizualizációk és meglátások létrehozásához.
3. **Szükséges erőforrások**: Hozzáférés az adatkészlethez, adatelemző eszközökhöz és SQL-funkciókhoz.
4. **Tapasztalat**: A korábbi elemzések eredményeinek felhasználása a jövőbeli elemzések pontosságának és relevanciájának javítására.

### Példa: Kódgeneráló ügynök utazási ügynökként

Ebben a példában egy Travel Agent nevű kódgeneráló ügynököt tervezünk, amely kód generálásával és végrehajtásával segíti a felhasználókat utazásaik megtervezésében. Ez az ügynök olyan feladatokat tud kezelni, mint az utazási lehetőségek lekérése, az eredmények szűrése és egy útiterv összeállítása generatív AI segítségével.

#### A kódgeneráló ügynök áttekintése

1. **Felhasználói preferenciák összegyűjtése**: Összegyűjti a felhasználói adatokat, például az úti célt, az utazás dátumait, a költségkeretet és az érdeklődési köröket.
2. **Adatlekérő kód generálása**: Kódrészleteket generál a repülőjáratokra, szállodákra és látnivalókra vonatkozó adatok lekéréséhez.
3. **A generált kód végrehajtása**: Futtatja a generált kódot, hogy valós idejű információkat kérjen le.
4. **Útiterv generálása**: A lekért adatokat személyre szabott utazási tervvé állítja össze.
5. **Módosítás a visszajelzések alapján**: Fogadja a felhasználói visszajelzéseket, és szükség esetén újragenerálja a kódot az eredmények finomításához.

#### Lépésről lépésre történő megvalósítás

1. **Felhasználói preferenciák összegyűjtése**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Adatlekérő kód generálása**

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

3. **A generált kód végrehajtása**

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

4. **Útiterv generálása**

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

5. **Módosítás a visszajelzések alapján**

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

### A környezetérzékenység és a következtetés kihasználása

A tábla sémájának figyelembevétele valóban javíthatja a lekérdezések generálásának folyamatát a környezetérzékenység és a következtetés kihasználásával.

Íme egy példa arra, hogyan lehet ezt megvalósítani:

1. **A séma megértése**: A rendszer megérti a tábla sémáját, és ezt az információt használja fel a lekérdezés-generálás megalapozásához.
2. **Módosítás a visszajelzések alapján**: A rendszer a visszajelzések alapján módosítja a felhasználói preferenciákat, és következtet arra, hogy a séma mely mezőit kell frissíteni.
3. **Lekérdezések generálása és végrehajtása**: A rendszer lekérdezéseket generál és hajt végre, hogy az új preferenciák alapján frissített repülőjárat- és szállodaadatokat kérjen le.

Íme egy frissített Python-kódpélda, amely megvalósítja ezeket az elveket:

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

#### Magyarázat – Foglalás visszajelzés alapján

1. **Sémaismeret**: A `schema` szótár meghatározza, hogyan kell a visszajelzések alapján módosítani a preferenciákat. Olyan mezőket tartalmaz, mint a `favorites` és a `avoid`, valamint a hozzájuk tartozó módosításokat.
2. **Preferenciák módosítása (`adjust_based_on_feedback` metódus)**: Ez a metódus a felhasználói visszajelzések és a séma alapján módosítja a preferenciákat.
3. **Környezetalapú módosítások (`adjust_based_on_environment` metódus)**: Ez a metódus a séma és a visszajelzések alapján testre szabja a módosításokat.
4. **Lekérdezések generálása és végrehajtása**: A rendszer kódot generál a módosított preferenciák alapján frissített repülőjárat- és szállodaadatok lekéréséhez, majd szimulálja e lekérdezések végrehajtását.
5. **Útiterv generálása**: A rendszer frissített útitervet készít az új repülőjárat-, szálloda- és látnivalóadatok alapján.

A rendszert környezetérzékennyé téve és a séma alapján következtetve pontosabb és relevánsabb lekérdezéseket lehet generálni, ami jobb utazási ajánlásokat és személyre szabottabb felhasználói élményt eredményez.

### Az SQL használata visszakereséssel kiegészített generálási (RAG) technikaként

Az SQL (Structured Query Language) az adatbázisokkal való interakció hatékony eszköze. A visszakereséssel kiegészített generálási (RAG) megközelítés részeként használva az SQL releváns adatokat kérhet le az adatbázisokból, amelyek segítenek az AI-ügynökök válaszainak vagy műveleteinek kialakításában és generálásában. Nézzük meg, hogyan használható az SQL RAG-technikaként a Travel Agent kontextusában.

#### Alapfogalmak

1. **Interakció az adatbázissal**:
   - Az SQL adatbázisok lekérdezésére, releváns információk lekérésére és adatok kezelésére szolgál.
   - Példa: Repülőjáratok részleteinek, szállodai információknak és látnivalóknak a lekérése egy utazási adatbázisból.

2. **Integráció a RAG-gal**:
   - Az SQL-lekérdezések a felhasználói bemenetek és preferenciák alapján jönnek létre.
   - A lekért adatok ezután személyre szabott ajánlások vagy műveletek generálására szolgálnak.

3. **Dinamikus lekérdezés-generálás**:
   - Az AI-ügynök a kontextus és a felhasználói igények alapján dinamikus SQL-lekérdezéseket generál.
   - Példa: SQL-lekérdezések testre szabása az eredmények költségkeret, dátumok és érdeklődési körök szerinti szűréséhez.

#### Alkalmazások

- **Automatizált kódgenerálás**: Kódrészletek generálása konkrét feladatokhoz.
- **SQL mint RAG**: SQL-lekérdezések használata adatok kezelésére.
- **Problémamegoldás**: Kód létrehozása és végrehajtása problémák megoldására.

**Példa**:
Adatelemző ügynök:

1. **Feladat**: Egy adatkészlet elemzése trendek kereséséhez.
2. **Lépések**:
   - Az adatkészlet betöltése.
   - SQL-lekérdezések generálása az adatok szűréséhez.
   - A lekérdezések végrehajtása és az eredmények lekérése.
   - Vizualizációk és meglátások generálása.
3. **Erőforrások**: Hozzáférés az adatkészlethez, SQL-funkciók.
4. **Tapasztalat**: A korábbi eredmények felhasználása a jövőbeli elemzések javítására.

#### Gyakorlati példa: SQL használata a Travel Agentben

1. **Felhasználói preferenciák összegyűjtése**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL-lekérdezések generálása**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL-lekérdezések végrehajtása**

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

4. **Ajánlások generálása**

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

#### Példa SQL-lekérdezések

1. **Repülőjárat-lekérdezés**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Szállodai lekérdezés**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Látnivaló-lekérdezés**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Az SQL-t a visszakereséssel kiegészített generálás (RAG) technikájának részeként használva az olyan AI-ügynökök, mint a Travel Agent, dinamikusan kérhetnek le és használhatnak fel releváns adatokat pontos és személyre szabott ajánlások nyújtásához.

### Példa a metakognícióra

A metakogníció megvalósításának bemutatásához hozzunk létre egy egyszerű ügynököt, amely egy probléma megoldása közben *reflektál a döntéshozatali folyamatára*. Ebben a példában egy olyan rendszert építünk, amelyben az ügynök megpróbálja optimalizálni a szállodaválasztást, majd értékeli saját következtetéseit, és módosítja a stratégiáját, ha hibázik vagy nem optimális döntéseket hoz.

Ezt egy egyszerű példával szimuláljuk, amelyben az ügynök az ár és a minőség kombinációja alapján választ szállodát, de „reflektál” a döntéseire, és ennek megfelelően módosítja azokat.

#### Hogyan szemlélteti ez a metakogníciót:

1. **Kezdeti döntés**: Az ügynök a legolcsóbb szállodát választja, anélkül hogy felmérné a minőség hatását.
2. **Reflexió és értékelés**: A kezdeti választás után az ügynök a felhasználói visszajelzés alapján ellenőrzi, hogy a szálloda „rossz” választás volt-e. Ha azt tapasztalja, hogy a szálloda minősége túl alacsony volt, átgondolja a következtetéseit.
3. **Stratégia módosítása**: Az ügynök a reflexiója alapján módosítja a stratégiáját, a „legolcsóbb”-ról a „legjobb minőségű”-re vált, így javítja a döntéshozatali folyamatát a későbbi iterációk során.

Íme egy példa:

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

#### Az ügynökök metakognitív képességei

A lényeg az ügynök azon képessége, hogy:
- Értékelje korábbi döntéseit és döntéshozatali folyamatát.
- A reflexió alapján módosítsa a stratégiáját, vagyis a metakogníciót a gyakorlatban alkalmazza.

Ez a metakogníció egyszerű formája, amelyben a rendszer képes a belső visszajelzések alapján módosítani a következtetési folyamatát.

### Összegzés

A metakogníció hatékony eszköz, amely jelentősen növelheti az AI-ügynökök képességeit. A metakognitív folyamatok beépítésével intelligensebb, alkalmazkodóképesebb és hatékonyabb ügynököket tervezhet. A további források segítségével mélyebben is felfedezheti a metakogníció izgalmas világát az AI-ügynökökben.

### További kérdései vannak a metakogníciós tervezési mintával kapcsolatban?

Csatlakozzon a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) közösséghez, ismerkedjen meg más tanulókkal, vegyen részt fogadóórákon, és kapjon választ az AI-ügynökökkel kapcsolatos kérdéseire.

## Előző lecke

[Többügynökös tervezési minta](../08-multi-agent/README.md)

## Következő lecke

[AI-ügynökök éles környezetben](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->