[![Többügynökös tervezés](../../../translated_images/hu/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kattints a fenti képre az oktatóvideó megtekintéséhez)_
# Metakogníció az MI-ügynökökben

## Bevezetés

A [Python-jegyzetfüzet](./code_samples/09-python-agent-framework.ipynb) a CLI-bejelentkezéseddel egy Foundry-projektben fut. Kövesd a [kurzus beállítási útmutatóját](../00-course-setup/README.md#verify-your-setup); az alábbi külön példában bemutatott API-kulcsra nincs szükség a jegyzetfüzet használatához.

Üdvözlünk az MI-ügynökök metakogníciójáról szóló leckében! Ez a fejezet azoknak a kezdőknek szól, akiket érdekel, hogyan gondolkodhatnak az MI-ügynökök a saját gondolkodási folyamataikról. A lecke végére megérted a legfontosabb fogalmakat, és gyakorlati példák segítségével alkalmazhatod a metakogníciót az MI-ügynökök tervezésében.

## Tanulási célok

A lecke elvégzése után képes leszel:

1. Megérteni az ügynökdefiníciókban szereplő gondolkodási ciklusok következményeit.
2. Tervezési és értékelési technikákat alkalmazni az önkorrekcióra képes ügynökök támogatására.
3. Saját ügynököket létrehozni, amelyek feladatok elvégzéséhez kódot tudnak módosítani.

## Bevezetés a metakognícióba

A metakogníció magasabb rendű kognitív folyamatokat jelent, amelyek során a saját gondolkodásunkról gondolkodunk. Az MI-ügynökök esetében ez azt jelenti, hogy képesek értékelni és módosítani a cselekvéseiket önismeretük és korábbi tapasztalataik alapján. A metakogníció, vagyis a „gondolkodásról való gondolkodás” fontos fogalom az ágensalapú MI-rendszerek fejlesztésében. Azt jelenti, hogy az MI-rendszerek tisztában vannak saját belső folyamataikkal, és képesek ennek megfelelően figyelemmel kísérni, szabályozni és módosítani a viselkedésüket. Hasonlóan ahhoz, ahogyan mi is felmérjük a helyzetet, vagy megvizsgálunk egy problémát. Ez az önismeret segíthet az MI-rendszereknek jobb döntéseket hozni, felismerni a hibákat és idővel javítani a teljesítményüket – ismét visszakapcsolva a Turing-teszthez és ahhoz a vitához, hogy átveszi-e az MI az irányítást.

Az ágensalapú MI-rendszerekben a metakogníció számos kihívás kezelésében segíthet, például:
- Átláthatóság: annak biztosítása, hogy az MI-rendszerek meg tudják magyarázni az érvelésüket és a döntéseiket.
- Következtetés: az MI-rendszerek információszintetizáló és megalapozott döntéseket hozó képességének fejlesztése.
- Alkalmazkodás: annak lehetővé tétele, hogy az MI-rendszerek alkalmazkodjanak az új környezetekhez és a változó körülményekhez.
- Észlelés: az MI-rendszerek környezetükből származó adatok felismerésének és értelmezésének pontossá tétele.

### Mi a metakogníció?

A metakogníció, vagyis a „gondolkodásról való gondolkodás” olyan magasabb rendű kognitív folyamat, amely magában foglalja a kognitív folyamatainkkal kapcsolatos önismeretet és azok önszabályozását. Az MI területén a metakogníció képessé teszi az ügynököket stratégiáik és cselekvéseik értékelésére és módosítására, ezáltal javítva problémamegoldó és döntéshozó képességeiket. A metakogníció megértésével olyan MI-ügynököket tervezhetsz, amelyek nemcsak intelligensebbek, hanem alkalmazkodóképesebbek és hatékonyabbak is. Valódi metakogníció esetén az MI kifejezetten a saját érveléséről gondolkodik.

Példa: „Az olcsóbb járatokat részesítettem előnyben, mert… Lehet, hogy lemaradok a közvetlen járatokról, ezért nézzük meg újra.”
Nyomon követi, hogyan vagy miért választott egy adott útvonalat.
- Felismeri, hogy azért hibázott, mert túlzottan támaszkodott a felhasználó korábbi preferenciáira, ezért nem csupán a végső ajánlást, hanem a döntéshozatali stratégiáját is módosítja.
- Olyan mintázatokat azonosít, mint például: „Valahányszor a felhasználó azt mondja, hogy »túl zsúfolt«, nemcsak bizonyos látnivalókat kell kihagynom, hanem azt is át kell gondolnom, hogy hibás a »legnépszerűbb látnivalók« kiválasztási módszerem, ha mindig a népszerűség alapján rangsorolok.”

### A metakogníció jelentősége az MI-ügynökökben

A metakogníció több okból is kulcsszerepet játszik az MI-ügynökök tervezésében:

![A metakogníció jelentősége](../../../translated_images/hu/importance-of-metacognition.b381afe9aae352f7.webp)

- Önreflexió: az ügynökök értékelhetik saját teljesítményüket, és azonosíthatják a fejlesztendő területeket.
- Alkalmazkodóképesség: az ügynökök korábbi tapasztalataik és a változó környezet alapján módosíthatják stratégiáikat.
- Hibajavítás: az ügynökök önállóan észlelhetik és kijavíthatják a hibákat, így pontosabb eredményeket érhetnek el.
- Erőforrás-kezelés: az ügynökök tevékenységeik megtervezésével és értékelésével optimalizálhatják az erőforrások, például az idő és a számítási kapacitás felhasználását.

## Az MI-ügynök összetevői

Mielőtt belevágnánk a metakognitív folyamatokba, fontos megérteni az MI-ügynök alapvető összetevőit. Egy MI-ügynök jellemzően a következőkből áll:

- Perszóna: az ügynök személyisége és jellemzői, amelyek meghatározzák, hogyan lép kapcsolatba a felhasználókkal.
- Eszközök: az ügynök által végrehajtható képességek és funkciók.
- Készségek: az ügynök birtokában lévő tudás és szakértelem.

Ezek az összetevők együtt alkotnak egy „szakértelmi egységet”, amely konkrét feladatok végrehajtására képes.

**Példa**:
Vegyünk például egy utazási ügynököt, egy olyan ügynöki szolgáltatást, amely nemcsak megtervezi a nyaralásodat, hanem valós idejű adatok és korábbi ügyfélutazások tapasztalatai alapján az útvonalát is módosítja.

### Példa: metakogníció egy utazási ügynöki szolgáltatásban

Képzeld el, hogy egy MI-alapú utazási ügynöki szolgáltatást tervezel. Ez az „Utazási ügynök” segít a felhasználóknak megtervezni a nyaralásukat. A metakogníció beépítéséhez az Utazási ügynöknek önismerete és korábbi tapasztalatai alapján kell értékelnie és módosítania a cselekvéseit. Így működhet a metakogníció:

#### Aktuális feladat

Az aktuális feladat egy Párizsba utazó felhasználó útjának megtervezése.

#### A feladat elvégzésének lépései

1. **A felhasználói preferenciák felmérése**: Kérdezd meg a felhasználótól az utazás időpontját, a költségkeretét és az érdeklődési köreit (például múzeumok, gasztronómia, vásárlás), valamint az esetleges különleges igényeit.
2. **Információk lekérése**: Keress a felhasználó preferenciáinak megfelelő repülőjáratokat, szállásokat, látnivalókat és éttermeket.
3. **Ajánlások összeállítása**: Készíts személyre szabott útitervet a repülőjáratok adataival, a szállodafoglalásokkal és a javasolt programokkal.
4. **Módosítás a visszajelzések alapján**: Kérj visszajelzést a felhasználótól az ajánlásokról, és végezd el a szükséges módosításokat.

#### Szükséges erőforrások

- Hozzáférés a repülőjegy- és szállodafoglalási adatbázisokhoz.
- Információk a párizsi látnivalókról és éttermekről.
- A korábbi interakciókból származó felhasználói visszajelzések.

#### Tapasztalat és önreflexió

Az Utazási ügynök metakogníció segítségével értékeli a teljesítményét és tanul a korábbi tapasztalatokból. Például:

1. **A felhasználói visszajelzések elemzése**: Az Utazási ügynök áttekinti a felhasználói visszajelzéseket, hogy megállapítsa, mely ajánlások tetszettek a felhasználóknak, és melyek nem. Ennek megfelelően módosítja a jövőbeli javaslatait.
2. **Alkalmazkodóképesség**: Ha a felhasználó korábban jelezte, hogy nem szereti a zsúfolt helyeket, az Utazási ügynök a jövőben elkerüli a népszerű turistalátványosságok ajánlását a csúcsidőszakokban.
3. **Hibajavítás**: Ha az Utazási ügynök korábban hibázott egy foglalás során – például egy már teljesen lefoglalt szállodát javasolt –, megtanulja, hogy az ajánlások előtt alaposabban ellenőrizze az elérhetőséget.

#### Gyakorlati fejlesztői példa

Íme egy egyszerűsített példa arra, hogyan nézhet ki az Utazási ügynök kódja, ha metakogníciót építünk bele:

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

- **Önreflexió**: Az ügynökök elemezhetik saját teljesítményüket, és azonosíthatják a fejlesztendő területeket.
- **Alkalmazkodóképesség**: Az ügynökök visszajelzések és a változó körülmények alapján módosíthatják stratégiáikat.
- **Hibajavítás**: Az ügynökök önállóan észlelhetik és kijavíthatják a hibákat.
- **Erőforrás-kezelés**: Az ügynökök optimalizálhatják az erőforrások, például az idő és a számítási kapacitás felhasználását.

A metakogníció beépítésével az Utazási ügynök személyre szabottabb és pontosabb utazási ajánlásokat készíthet, javítva ezzel a felhasználói élmény egészét.

---

## 2. Tervezés az ügynökökben

A tervezés kulcsfontosságú része az MI-ügynökök viselkedésének. A cél eléréséhez szükséges lépések meghatározását jelenti, figyelembe véve a jelenlegi állapotot, az erőforrásokat és a lehetséges akadályokat.

### A tervezés elemei

- **Aktuális feladat**: Határozd meg egyértelműen a feladatot.
- **A feladat elvégzésének lépései**: Bontsd a feladatot kezelhető lépésekre.
- **Szükséges erőforrások**: Azonosítsd a szükséges erőforrásokat.
- **Tapasztalat**: A tervezés során használd fel a korábbi tapasztalatokat.

**Példa**:
Az alábbiakban bemutatjuk, milyen lépéseket kell megtennie az Utazási ügynöknek ahhoz, hogy hatékonyan segítsen a felhasználónak megtervezni az utazását:

### Az Utazási ügynök lépései

1. **A felhasználói preferenciák felmérése**
   - Kérdezd meg a felhasználótól az utazás időpontját, a költségkeretét, az érdeklődési köreit és az esetleges különleges igényeit.
   - Példák: „Mikor tervezel utazni?” „Mekkora a költségkereted?” „Milyen tevékenységeket szeretsz nyaralás közben?”

2. **Információk lekérése**
   - Keress a felhasználói preferenciáknak megfelelő utazási lehetőségeket.
   - **Repülőjáratok**: Keress a felhasználó költségkeretének és előnyben részesített utazási időpontjainak megfelelő elérhető járatokat.
   - **Szálláshelyek**: Keress olyan szállodákat vagy bérelhető szállásokat, amelyek megfelelnek a felhasználó elhelyezkedésre, árra és szolgáltatásokra vonatkozó preferenciáinak.
   - **Látnivalók és éttermek**: Azonosítsd azokat a népszerű látnivalókat, programokat és étkezési lehetőségeket, amelyek illeszkednek a felhasználó érdeklődési köréhez.

3. **Ajánlások összeállítása**
   - Állítsd össze a lekért információkból a személyre szabott útitervet.
   - Add meg a repülőjáratokra, szállodafoglalásokra és javasolt programokra vonatkozó részleteket, ügyelve arra, hogy az ajánlásokat a felhasználó preferenciáihoz igazítsd.

4. **Az útiterv bemutatása a felhasználónak**
   - Oszd meg a javasolt útitervet a felhasználóval, hogy átnézhesse.
   - Példa: „Íme egy javasolt útiterv a párizsi utazásodhoz. Tartalmazza a repülőjáratok adatait, a szállodafoglalásokat, valamint az ajánlott programok és éttermek listáját. Mondd el, mit gondolsz róla!"

5. **Visszajelzés gyűjtése**
   - Kérj visszajelzést a felhasználótól a javasolt útitervről.
   - Példák: „Tetszenek a repülőjáratokra vonatkozó lehetőségek?” „Megfelelnek az igényeidnek a szálláshelyek?” „Van olyan program, amelyet hozzáadnál vagy kihagynál?”

6. **Módosítás a visszajelzések alapján**
   - Módosítsd az útitervet a felhasználó visszajelzései alapján.
   - Végezd el a szükséges módosításokat a repülőjáratokkal, a szállással és a programokkal kapcsolatos ajánlásokon, hogy azok jobban megfeleljenek a felhasználó preferenciáinak.

7. **Végső megerősítés**
   - Mutasd be a frissített útitervet a felhasználónak végső jóváhagyásra.
   - Példa: „A visszajelzésed alapján elvégeztem a módosításokat. Íme a frissített útiterv. Minden megfelelőnek tűnik?”

8. **Foglalások véglegesítése és visszaigazolása**
   - Miután a felhasználó jóváhagyta az útitervet, foglald le a repülőjáratokat, a szállásokat és az előre megtervezett programokat.
   - Küldd el a visszaigazolás részleteit a felhasználónak.

9. **Folyamatos támogatás biztosítása**
   - Az utazás előtt és közben is maradj elérhető, hogy segíts a felhasználónak a módosításokban és az egyéb kérésekben.
   - Példa: „Ha további segítségre van szükséged az utazásod során, bármikor fordulj hozzám!"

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

## 3. Helyesbítő RAG-rendszer

Először is nézzük meg, miben különbözik a RAG-eszköz az előzetes kontextusbetöltéstől

![RAG és kontextusbetöltés](../../../translated_images/hu/rag-vs-context.9eae588520c00921.webp)

### Visszakereséssel kiegészített generálás (RAG)

A RAG egyesíti a visszakereső rendszert egy generatív modellel. Lekérdezés esetén a visszakereső rendszer külső forrásból szerzi meg a releváns dokumentumokat vagy adatokat, majd ezek az információk kiegészítik a generatív modell bemenetét. Ez segíti a modellt abban, hogy pontosabb, a kontextushoz jobban illeszkedő válaszokat adjon.

A RAG-rendszerben az ügynök releváns információkat kér le egy tudásbázisból, majd ezeket használja fel megfelelő válaszok vagy műveletek létrehozásához.

### A helyesbítő RAG-megközelítés

A helyesbítő RAG-megközelítés a RAG-technikák használatára összpontosít az MI-ügynökök hibáinak javítása és pontosságának növelése érdekében. Ennek részei:

1. **Promptolási technika**: Konkrét promptok használata az ügynök releváns információk lekérésének irányítására.
2. **Eszköz**: Olyan algoritmusok és mechanizmusok megvalósítása, amelyek lehetővé teszik az ügynök számára a lekért információk relevanciájának értékelését és pontos válaszok létrehozását.
3. **Értékelés**: Az ügynök teljesítményének folyamatos felmérése, valamint módosítások végrehajtása a pontosság és a hatékonyság növelése érdekében.

#### Példa: helyesbítő RAG egy keresőügynökben

Vegyünk egy keresőügynököt, amely a felhasználói kérdések megválaszolásához információkat kér le az internetről. A helyesbítő RAG-megközelítés például a következőket foglalhatja magában:

1. **Promptolási technika**: Keresőkifejezések megfogalmazása a felhasználó megadott szövege alapján.
2. **Eszköz**: Természetesnyelv-feldolgozási és gépi tanulási algoritmusok használata a keresési eredmények rangsorolására és szűrésére.
3. **Értékelés**: A felhasználói visszajelzések elemzése a lekért információk pontatlanságainak azonosítása és kijavítása érdekében.

### Helyesbítő RAG az Utazási ügynökben

Helyesbítő RAG (A visszakereséssel kiegészített generálás) növeli az MI képességét az információk lekérésére és létrehozására, miközben kijavítja a pontatlanságokat. Nézzük meg, hogyan használhatja az Utazási ügynök a helyesbítő RAG-megközelítést pontosabb és relevánsabb utazási ajánlások készítéséhez.

Ennek lépései:

- **Promptolási technika:** Konkrét promptok használata az ügynök releváns információk lekérésének irányítására.
- **Eszköz:** Olyan algoritmusok és mechanizmusok megvalósítása, amelyek lehetővé teszik az ügynök számára a lekért információk relevanciájának értékelését és pontos válaszok létrehozását.
- **Értékelés:** Az ügynök teljesítményének folyamatos felmérése, valamint módosítások végrehajtása a pontosság és a hatékonyság növelése érdekében.

#### A helyesbítő RAG megvalósításának lépései az Utazási ügynökben

1. **Első kapcsolatfelvétel a felhasználóval**
   - Az Utazási ügynök összegyűjti a felhasználó kezdeti preferenciáit, például az úti célt, az utazás időpontját, a költségkeretet és az érdeklődési köröket.
   - Példa:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Információk lekérése**
   - Az Utazási ügynök a felhasználó preferenciái alapján információkat kér le a repülőjáratokról, a szállásokról, a látnivalókról és az éttermekről.
   - Példa:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Kezdeti ajánlások összeállítása**
   - Az Utazási ügynök a lekért információk felhasználásával személyre szabott útitervet készít.
   - Példa:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Felhasználói visszajelzések gyűjtése**
   - Az Utazási ügynök visszajelzést kér a felhasználótól a kezdeti ajánlásokról.
   - Példa:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **A helyesbítő RAG folyamata**
   - **Promptolási technika**: Az Utazási ügynök a felhasználói visszajelzések alapján új keresőkifejezéseket fogalmaz meg.
     - Példa:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Eszköz**: Az Utazási ügynök algoritmusok segítségével rangsorolja és szűri az új keresési eredményeket, a felhasználói visszajelzések alapján kiemelve a relevánsakat.
     - Példa:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Értékelés**: Az Utazási ügynök a felhasználói visszajelzések elemzésével folyamatosan értékeli ajánlásai relevanciáját és pontosságát, és elvégzi a szükséges módosításokat.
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

Íme egy egyszerűsített Python-kódpélda, amely a helyesbítő RAG-megközelítést alkalmazza az Utazási ügynökben:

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

### Előzetes kontextusbetöltés

Az előzetes kontextusbetöltés során a lekérdezés feldolgozása előtt releváns kontextust vagy háttér-információkat töltünk be a modellbe. Ez azt jelenti, hogy a modell már a kezdetektől hozzáfér ezekhez az információkhoz, így további adatok lekérése nélkül is tájékozottabb válaszokat tud adni.

Íme egy egyszerűsített példa arra, hogyan nézhet ki egy előzetes kontextusbetöltés egy Pythonban írt utazási ügynök alkalmazásban:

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

1. **Inicializálás (`__init__` metódus)**: Az `TravelAgent` osztály előre betölt egy szótárat, amely olyan népszerű úti célokról tartalmaz információkat, mint Párizs, Tokió, New York és Sydney. A szótár minden úti cél esetén olyan adatokat tartalmaz, mint az ország, a pénznem, a nyelv és a főbb látnivalók.

2. **Információk lekérése (`get_destination_info` metódus)**: Amikor a felhasználó egy adott úti célról kérdez, a `get_destination_info` metódus kikeresi a releváns információkat az előre betöltött kontextusszótárból.

A kontextus előzetes betöltésével az utazási ügynök alkalmazás gyorsan válaszolhat a felhasználói kérdésekre anélkül, hogy valós időben külső forrásból kellene lekérnie az információkat. Ez hatékonyabbá és gyorsabb reakcióképességűvé teszi az alkalmazást.

### A terv elindítása egy céllal az iteráció előtt

A terv célkitűzéssel történő elindítása azt jelenti, hogy egyértelmű céllal vagy kívánt eredménnyel kezdünk. Ha ezt a célt előre meghatározzuk, a modell az iteratív folyamat során vezérelvként használhatja. Ez segít biztosítani, hogy minden iteráció közelebb vigyen a kívánt eredmény eléréséhez, így a folyamat hatékonyabbá és fókuszáltabbá válik.

Íme egy példa arra, hogyan indíthatunk el egy utazási tervet egy céllal az iteráció előtt egy Pythonban írt utazási ügynök esetében:

### Forgatókönyv

Egy utazási ügynök személyre szabott nyaralást szeretne megtervezni egy ügyfél számára. A cél olyan útiterv összeállítása, amely az ügyfél preferenciái és költségkerete alapján maximalizálja az elégedettségét.

### Lépések

1. Határozza meg az ügyfél preferenciáit és költségkeretét.
2. Indítsa el a kezdeti tervet ezek alapján a preferenciák alapján.
3. Finomítsa iteratív módon a tervet az ügyfél elégedettségének optimalizálásához.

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

1. **Inicializálás (`__init__` metódus)**: Az `TravelAgent` osztály egy lehetséges úti célokat tartalmazó listával inicializálódik; minden úti cél olyan attribútumokkal rendelkezik, mint a név, a költség és a tevékenység típusa.

2. **A terv elindítása (`bootstrap_plan` metódus)**: Ez a metódus az ügyfél preferenciái és költségkerete alapján elkészíti a kezdeti utazási tervet. Végigiterál az úti célok listáján, és hozzáadja azokat a tervhez, amelyek megfelelnek az ügyfél preferenciáinak, és beleférnek a költségkeretbe.

3. **A preferenciák egyeztetése (`match_preferences` metódus)**: Ez a metódus ellenőrzi, hogy egy úti cél megfelel-e az ügyfél preferenciáinak.

4. **A terv iteratív finomítása (`iterate_plan` metódus)**: Ez a metódus úgy finomítja a kezdeti tervet, hogy megpróbálja a benne szereplő úti célokat jobban megfelelőkre cserélni, figyelembe véve az ügyfél preferenciáit és költségkeretét.

5. **A költség kiszámítása (`calculate_cost` metódus)**: Ez a metódus kiszámítja a jelenlegi terv teljes költségét, beleértve egy esetleges új úti célt is.

#### Példahasználat

- **Kezdeti terv**: Az utazási ügynök az ügyfél városnézés iránti preferenciái és a $2000.
- **Finomított terv**: Az utazási ügynök iteratív módon finomítja a tervet, optimalizálva azt az ügyfél preferenciái és költségkerete alapján.

Azzal, hogy a tervet egyértelmű céllal indítja el (például az ügyfél elégedettségének maximalizálásával) és iteratív módon finomítja azt, az utazási ügynök személyre szabott és optimalizált útitervet készíthet az ügyfélnek. Ez a megközelítés biztosítja, hogy az utazási terv már kezdetben is megfeleljen az ügyfél preferenciáinak és költségkeretének, majd minden iterációval tovább javuljon.

### A nagy nyelvi modellek használata újrarangsorolásra és pontozásra

A nagy nyelvi modellek (LLM-ek) használhatók újrarangsorolásra és pontozásra a lekért dokumentumok vagy létrehozott válaszok relevanciájának és minőségének értékelésével. Így működik:

**Lekérés:** A kezdeti lekérési lépés a lekérdezés alapján lekéri a lehetséges dokumentumok vagy válaszok egy csoportját.

**Újrarangsorolás:** Az LLM értékeli ezeket a jelölteket, majd relevanciájuk és minőségük alapján újrarangsorolja őket. Ez a lépés biztosítja, hogy először a legrelevánsabb és legjobb minőségű információk jelenjenek meg.

**Pontozás:** Az LLM pontszámot rendel minden jelölthöz, amely tükrözi annak relevanciáját és minőségét. Ez segít kiválasztani a felhasználó számára legjobb választ vagy dokumentumot.

Az LLM-ek újrarangsorolásra és pontozásra való használatával a rendszer pontosabb és kontextus szempontjából relevánsabb információkat tud nyújtani, javítva ezzel az általános felhasználói élményt.

Íme egy példa arra, hogyan használhat egy utazási ügynök egy nagy nyelvi modellt (LLM-et) az úti célok felhasználói preferenciák szerinti újrarangsorolására és pontozására Pythonban:

#### Forgatókönyv – Utazás a preferenciák alapján

Egy utazási ügynök az ügyfél preferenciái alapján szeretné ajánlani a legjobb úti célokat. Az LLM segít újrarangsorolni és pontozni az úti célokat, hogy a legrelevánsabb lehetőségek jelenjenek meg.

#### Lépések:

1. Gyűjtse össze a felhasználói preferenciákat.
2. Kérje le a lehetséges úti célok listáját.
3. Az LLM segítségével rangsorolja újra és pontozza az úti célokat a felhasználói preferenciák alapján.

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

#### Kódmagyarázat – Preference Booker

1. **Inicializálás**: Az `TravelAgent` osztály egy lehetséges úti célokat tartalmazó listával inicializálódik; minden úti cél olyan attribútumokkal rendelkezik, mint a név és a leírás.

2. **Ajánlások lekérése (`get_recommendations` metódus)**: Ez a metódus a felhasználó preferenciái alapján promptot állít össze az Azure OpenAI szolgáltatás számára, majd HTTP POST-kérést küld az Azure OpenAI API-nak, hogy megkapja az újrarangsorolt és pontozott úti célokat.

3. **A prompt létrehozása (`generate_prompt` metódus)**: Ez a metódus összeállít egy promptot az Azure OpenAI számára, amely tartalmazza a felhasználó preferenciáit és az úti célok listáját. A prompt arra kéri a modellt, hogy a megadott preferenciák alapján rangsorolja újra és pontozza az úti célokat.

4. **API-hívás**: A `requests` könyvtár HTTP POST-kérés küldésére szolgál az Azure OpenAI API-végpontjára. A válasz az újrarangsorolt és pontozott úti célokat tartalmazza.

5. **Példahasználat**: Az utazási ügynök összegyűjti a felhasználói preferenciákat (például a városnézés és a sokszínű kultúra iránti érdeklődést) majd az Azure OpenAI szolgáltatással újrarangsorolt és pontozott utazási ajánlásokat kér le.

Ne felejtse el lecserélni a `your_azure_openai_api_key` értéket a tényleges Azure OpenAI API-kulcsára, a `https://your-endpoint.com/...` értéket pedig az Azure OpenAI-telepítés tényleges végpont-URL-címére.

Az LLM újrarangsorolásra és pontozásra való használatával az utazási ügynök személyre szabottabb és relevánsabb utazási ajánlásokat adhat az ügyfeleknek, javítva ezzel az általános élményüket.

### RAG: promptolási technika vagy eszköz

A visszakereséssel kiegészített generálás ((RAG)) az AI-ügynökök fejlesztése során promptolási technikaként és eszközként is használható. A kettő közötti különbség megértése segíthet abban, hogy hatékonyabban alkalmazza a RAG-et a projektjeiben.

#### A RAG mint promptolási technika

**Mi ez?**

- Promptolási technikaként a RAG konkrét lekérdezések vagy promptok megfogalmazását jelenti, amelyek egy nagy korpuszból vagy adatbázisból származó releváns információk lekérését irányítják. Ezeket az információkat aztán válaszok vagy műveletek létrehozására használják.

**Hogyan működik:**

1. **Promptok megfogalmazása**: Hozzon létre az adott feladat vagy a felhasználói bemenet alapján jól strukturált promptokat vagy lekérdezéseket.
2. **Információk lekérése**: A promptok segítségével keressen releváns adatokat egy meglévő tudásbázisból vagy adathalmazból.
3. **Válasz létrehozása**: A lekért információkat generatív AI-modellekkel kombinálva hozzon létre átfogó és koherens választ.

**Példa utazási ügynök esetén**:

- Felhasználói bemenet: „Szeretnék múzeumokat meglátogatni Párizsban.”
- Prompt: „Keresse meg Párizs legjobb múzeumait.”
- Lekért információk: adatok a Louvre-ról, a Musée d'Orsay-ról stb.
- Létrehozott válasz: „Íme Párizs néhány legjobb múzeuma: a Louvre, a Musée d'Orsay és a Centre Pompidou.”

#### A RAG mint eszköz

**Mi ez?**

- Eszközként a RAG egy integrált rendszer, amely automatizálja a lekérési és generálási folyamatot, így a fejlesztők könnyebben valósíthatnak meg összetett AI-funkciókat anélkül, hogy minden lekérdezéshez manuálisan kellene promptokat készíteniük.

**Hogyan működik:**

1. **Integráció**: Építse be a RAG-et az AI-ügynök architektúrájába, így az automatikusan kezeli a lekérési és generálási feladatokat.
2. **Automatizálás**: Az eszköz a teljes folyamatot kezeli a felhasználói bemenet fogadásától a végső válasz létrehozásáig, anélkül, hogy minden lépéshez külön promptokra lenne szükség.
3. **Hatékonyság**: A lekérési és generálási folyamat egyszerűsítésével javítja az ügynök teljesítményét, és gyorsabb, pontosabb válaszokat tesz lehetővé.

**Példa utazási ügynök esetén**:

- Felhasználói bemenet: „Szeretnék múzeumokat meglátogatni Párizsban.”
- RAG-eszköz: Automatikusan lekéri a múzeumokról szóló információkat, és választ generál.
- Létrehozott válasz: „Íme Párizs néhány legjobb múzeuma: a Louvre, a Musée d'Orsay és a Centre Pompidou.”

### Összehasonlítás

| Szempont                 | Promptolási technika                                        | Eszköz                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuális vagy automatikus**| A promptok manuális megfogalmazása minden lekérdezéshez.               | Automatizált lekérési és generálási folyamat.       |
| **Szabályozás**            | Nagyobb szabályozást biztosít a lekérési folyamat felett.             | Egyszerűsíti és automatizálja a lekérést és a generálást.|
| **Rugalmasság**        | Egyedi igények alapján testre szabott promptokat tesz lehetővé.      | Nagy léptékű megvalósítások esetén hatékonyabb.       |
| **Összetettség**         | A promptok megfogalmazását és finomhangolását igényli.                  | Könnyebben integrálható az AI-ügynök architektúrájába. |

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

A relevancia értékelése az AI-ügynökök teljesítményének alapvető eleme. Biztosítja, hogy az ügynök által lekért és létrehozott információk megfelelőek, pontosak és hasznosak legyenek a felhasználó számára. Nézzük meg, hogyan értékelhető a relevancia az AI-ügynököknél, gyakorlati példákkal és technikákkal együtt.

#### A relevanciaértékelés alapfogalmai

1. **Kontextusérzékenység**:
   - Az ügynöknek meg kell értenie a felhasználói lekérdezés kontextusát ahhoz, hogy releváns információkat kérjen le és állítson elő.
   - Példa: Ha a felhasználó „Párizs legjobb éttermeiről” kérdez, az ügynöknek figyelembe kell vennie a felhasználó preferenciáit, például a konyha típusát és a költségkeretet.

2. **Pontosság**:
   - Az ügynök által közölt információknak tényszerűen helyesnek és naprakésznek kell lenniük.
   - Példa: Jelenleg nyitva tartó, jó értékelésű éttermek ajánlása elavult vagy bezárt lehetőségek helyett.

3. **Felhasználói szándék**:
   - Az ügynöknek következtetnie kell a lekérdezés mögötti felhasználói szándékra, hogy a legrelevánsabb információkat nyújthassa.
   - Példa: Ha a felhasználó „kedvező árú szállodákról” kérdez, az ügynöknek a megfizethető lehetőségeket kell előnyben részesítenie.

4. **Visszacsatolási ciklus**:
   - A felhasználói visszajelzések folyamatos gyűjtése és elemzése segít az ügynöknek finomítani a relevanciaértékelési folyamatot.
   - Példa: A korábbi ajánlásokra adott értékelések és visszajelzések felhasználása a jövőbeli válaszok javítására.

#### Gyakorlati technikák a relevancia értékelésére

1. **Relevanciapontozás**:
   - Rendeljen relevanciapontszámot minden lekért elemhez annak alapján, hogy mennyire felel meg a felhasználó lekérdezésének és preferenciáinak.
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
   - Szűrje ki a nem releváns elemeket, a többit pedig rangsorolja a relevanciapontszáma alapján.
   - Példa:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Természetesnyelv-feldolgozás (NLP)**:
   - Használjon NLP-technikákat a felhasználói lekérdezés megértésére és releváns információk lekérésére.
   - Példa:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Felhasználói visszajelzés integrálása**:
   - Gyűjtsön felhasználói visszajelzéseket a megadott ajánlásokról, és használja fel azokat a jövőbeli relevanciaértékelések módosítására.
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

A szándék szerinti keresés során megértjük és értelmezzük a felhasználói lekérdezés mögötti célt vagy szándékot, hogy a lehető legrelevánsabb és leghasznosabb információkat kérjük le és állítsuk elő. Ez a megközelítés túlmutat az egyszerű kulcsszó-egyeztetésen, és a felhasználó tényleges igényeinek, valamint kontextusának megértésére összpontosít.

#### A szándék szerinti keresés alapfogalmai

1. **A felhasználói szándék megértése**:
   - A felhasználói szándék három fő típusba sorolható: információs, navigációs és tranzakciós.
     - **Információs szándék**: A felhasználó egy témáról szeretne információt szerezni (például: „Melyek Párizs legjobb múzeumai?”).
     - **Navigációs szándék**: A felhasználó egy adott webhelyre vagy oldalra szeretne eljutni (például: „A Louvre hivatalos webhelye”).
     - **Tranzakciós szándék**: A felhasználó tranzakciót szeretne végrehajtani, például repülőjegyet foglalni vagy vásárolni (például: „Foglaljon repülőjegyet Párizsba”).

2. **Kontextusérzékenység**:
   - A felhasználói lekérdezés kontextusának elemzése segít pontosan azonosítani a szándékot. Ennek része a korábbi interakciók, a felhasználói preferenciák és az aktuális lekérdezés konkrét részleteinek figyelembevétele.

3. **Természetesnyelv-feldolgozás (NLP)**:
   - Az NLP-technikák segítségével értelmezzük a felhasználók által megadott természetes nyelvű lekérdezéseket. Ide tartoznak többek között az entitásfelismerés, a szentimentelemzés és a lekérdezés feldolgozása.

4. **Személyre szabás**:
   - A keresési eredmények felhasználó előzményei, preferenciái és visszajelzései alapján történő személyre szabása növeli a lekért információk relevanciáját.

#### Gyakorlati példa: Keresés a szándék alapján egy utazási ügynökben

Nézzük meg a Travel Agent példáján keresztül, hogyan valósítható meg a szándék szerinti keresés.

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

4. **Keresés és az eredmények személyre szabása**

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

5. **Példahasználat**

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

A kódgeneráló ügynökök AI-modelleket használnak kód írására és végrehajtására, összetett problémák megoldására és feladatok automatizálására.

### Kódgeneráló ügynökök

A kódgeneráló ügynökök generatív AI-modellekkel írnak és hajtanak végre kódot. Ezek az ügynökök összetett problémákat oldhatnak meg, feladatokat automatizálhatnak, és értékes betekintést nyújthatnak azáltal, hogy különböző programozási nyelveken kódot generálnak és futtatnak.

#### Gyakorlati alkalmazások

1. **Automatikus kódgenerálás**: Kódrészletek generálása adott feladatokhoz, például adatelemzéshez, webkaparáshoz vagy gépi tanuláshoz.
2. **SQL RAG-ként**: SQL-lekérdezések használata adatbázisokból történő adatok lekérésére és kezelésére.
3. **Problémamegoldás**: Kód létrehozása és végrehajtása konkrét problémák megoldására, például algoritmusok optimalizálására vagy adatok elemzésére.

#### Példa: adatelemző kódgeneráló ügynök

Képzeljük el, hogy egy kódgeneráló ügynököt tervezünk. Így működhet:

1. **Feladat**: Egy adatkészlet elemzése trendek és mintázatok azonosítására.
2. **Lépések**:
   - Az adatkészlet betöltése egy adatelemző eszközbe.
   - SQL-lekérdezések generálása az adatok szűréséhez és összesítéséhez.
   - A lekérdezések végrehajtása és az eredmények lekérése.
   - Az eredmények felhasználása vizualizációk és elemzések készítéséhez.
3. **Szükséges erőforrások**: Hozzáférés az adatkészlethez, adatelemző eszközökhöz és SQL-funkciókhoz.
4. **Tapasztalat**: Korábbi elemzési eredmények felhasználása a későbbi elemzések pontosságának és relevanciájának javítására.

### Példa: kódgeneráló utazási ügynök

Ebben a példában egy Travel Agent nevű kódgeneráló ügynököt tervezünk, amely kód generálásával és végrehajtásával segíti a felhasználókat az utazás megtervezésében. Az ügynök olyan feladatokat tud ellátni, mint az utazási lehetőségek lekérése, az eredmények szűrése és az útiterv összeállítása generatív AI segítségével.

#### A kódgeneráló ügynök áttekintése

1. **Felhasználói preferenciák összegyűjtése**: Összegyűjti a felhasználói adatokat, például az úti célt, az utazás dátumait, a költségkeretet és az érdeklődési köröket.
2. **Adatlekérő kód generálása**: Kódrészleteket generál a repülőjáratokra, szállodákra és látnivalókra vonatkozó adatok lekéréséhez.
3. **A generált kód végrehajtása**: Futtatja a generált kódot, hogy valós idejű információkat kérjen le.
4. **Útiterv készítése**: A lekért adatokat személyre szabott utazási tervvé állítja össze.
5. **Visszajelzés alapján történő módosítás**: Fogadja a felhasználói visszajelzéseket, és szükség esetén újragenerálja a kódot az eredmények finomításához.

#### Megvalósítás lépésről lépésre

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

4. **Útiterv készítése**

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

5. **Visszajelzés alapján történő módosítás**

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

### A környezetérzékelés és az érvelés kiaknázása

A táblázat sémájának figyelembevétele valóban javíthatja a lekérdezésgenerálási folyamatot a környezetérzékelés és az érvelés kiaknázásával.

Íme egy példa arra, hogyan valósítható meg ez:

1. **A séma megértése**: A rendszer megérti a táblázat sémáját, és ezt az információt használja a lekérdezésgenerálás megalapozására.
2. **Visszajelzés alapján történő módosítás**: A rendszer a visszajelzés alapján módosítja a felhasználói preferenciákat, és megállapítja, hogy a séma mely mezőit kell frissíteni.
3. **Lekérdezések generálása és végrehajtása**: A rendszer lekérdezéseket generál és hajt végre, hogy az új preferenciák alapján frissített repülőjárat- és szállodai adatokat kérjen le.

Íme egy frissített Python-kódpélda, amely ezeket a fogalmakat is tartalmazza:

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

#### Magyarázat – visszajelzésen alapuló foglalás

1. **Sémaérzékenység**: A `schema` szótár határozza meg, hogyan kell módosítani a preferenciákat a visszajelzés alapján. Olyan mezőket tartalmaz, mint a `favorites` és a `avoid`, a hozzájuk tartozó módosításokkal együtt.
2. **Preferenciák módosítása (`adjust_based_on_feedback` metódus)**: Ez a metódus a felhasználói visszajelzés és a séma alapján módosítja a preferenciákat.
3. **Környezetalapú módosítások (`adjust_based_on_environment` metódus)**: Ez a metódus a sémához és a visszajelzéshez igazítja a módosításokat.
4. **Lekérdezések generálása és végrehajtása**: A rendszer kódot generál, amely a módosított preferenciák alapján lekéri a frissített repülőjárat- és szállodai adatokat, majd szimulálja e lekérdezések végrehajtását.
5. **Útiterv készítése**: A rendszer az új repülőjárat-, szálloda- és látnivalóadatok alapján frissített útitervet állít össze.

Ha a rendszert környezetérzékennyé tesszük, és a séma alapján érvel, pontosabb és relevánsabb lekérdezéseket tud generálni, ami jobb utazási ajánlásokhoz és személyre szabottabb felhasználói élményhez vezet.

### Az SQL használata a visszakereséssel bővített generálásban (RAG) technika

Az SQL (Structured Query Language) az adatbázisokkal való interakció hatékony eszköze. Ha a visszakereséssel bővített generálás (RAG) megközelítés részeként használják, az SQL releváns adatokat kérhet le az adatbázisokból, amelyek az AI-ügynökök válaszainak vagy műveleteinek megalapozására és létrehozására szolgálnak. Nézzük meg, hogyan használható az SQL RAG-technikaként a Travel Agent kontextusában.

#### Alapfogalmak

1. **Adatbázisokkal való interakció**:
   - Az SQL-lel lekérdezhetők az adatbázisok, visszakereshetők a releváns információk és kezelhetők az adatok.
   - Példa: repülőjáratok részleteinek, szállodai információknak és látnivalóknak a lekérése egy utazási adatbázisból.

2. **Integráció a RAG-gal**:
   - Az SQL-lekérdezések a felhasználói bemenet és preferenciák alapján készülnek.
   - A lekért adatokat ezután személyre szabott ajánlások vagy műveletek létrehozására használják.

3. **Dinamikus lekérdezésgenerálás**:
   - Az AI-ügynök a kontextus és a felhasználói igények alapján dinamikus SQL-lekérdezéseket generál.
   - Példa: az SQL-lekérdezések testreszabása a költségkeret, a dátumok és az érdeklődési körök szerinti szűréshez.

#### Alkalmazások

- **Automatikus kódgenerálás**: Kódrészletek generálása adott feladatokhoz.
- **SQL RAG-ként**: SQL-lekérdezések használata az adatok kezelésére.
- **Problémamegoldás**: Kód létrehozása és végrehajtása problémák megoldásához.

**Példa**:
Egy adatelemző ügynök:

1. **Feladat**: Egy adatkészlet elemzése trendek feltárására.
2. **Lépések**:
   - Az adatkészlet betöltése.
   - SQL-lekérdezések generálása az adatok szűrésére.
   - A lekérdezések végrehajtása és az eredmények lekérése.
   - Vizualizációk és elemzések készítése.
3. **Erőforrások**: Hozzáférés az adatkészlethez, SQL-funkciók.
4. **Tapasztalat**: A korábbi eredmények felhasználása a jövőbeli elemzések javítására.

#### Gyakorlati példa: az SQL használata a Travel Agentben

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

4. **Ajánlások készítése**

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

Az SQL használatával a visszakereséssel bővített generálás (RAG) technikájának részeként az olyan AI-ügynökök, mint a Travel Agent, dinamikusan kérhetnek le és használhatnak fel releváns adatokat, hogy pontos és személyre szabott ajánlásokat nyújtsanak.

### Példa a metakognícióra

A metakogníció megvalósításának bemutatásához hozzunk létre egy egyszerű ügynököt, amely *reflektál a döntéshozatali folyamatára* egy probléma megoldása közben. Ebben a példában egy olyan rendszert építünk, amelyben az ügynök megpróbálja kiválasztani a legjobb szállodát, majd értékeli saját érvelését, és módosítja stratégiáját, ha hibázik vagy nem optimális döntést hoz.

Ezt egy egyszerű példán keresztül szimuláljuk: az ügynök az ár és a minőség kombinációja alapján választ szállodákat, de „reflektál” a döntéseire, és ennek megfelelően módosítja azokat.

#### Így szemlélteti ez a metakogníciót:

1. **Kezdeti döntés**: Az ügynök a legolcsóbb szállodát választja, anélkül, hogy figyelembe venné a minőség hatását.
2. **Reflexió és értékelés**: A kezdeti választás után az ügynök felhasználói visszajelzés alapján ellenőrzi, hogy a szálloda „rossz” választás-e. Ha úgy találja, hogy a szálloda minősége túl alacsony volt, felülvizsgálja az érvelését.
3. **Stratégia módosítása**: Az ügynök a reflexiója alapján módosítja a stratégiáját, és a „legolcsóbb” helyett a „highest_quality” lehetőséget választja, így a későbbi lépésekben javítja a döntéshozatali folyamatát.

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
- A reflexió alapján módosítsa a stratégiáját, vagyis metakogníciót alkalmazzon.

Ez a metakogníció egyszerű formája, amelyben a rendszer képes belső visszajelzés alapján módosítani az érvelési folyamatát.

### Összegzés

A metakogníció hatékony eszköz, amely jelentősen bővítheti az AI-ügynökök képességeit. Metakognitív folyamatok beépítésével intelligensebb, alkalmazkodóképesebb és hatékonyabb ügynököket tervezhet. A metakogníció AI-ügynökökben való alkalmazásának további megismeréséhez tekintse meg a kiegészítő forrásokat.

### További kérdései vannak a metakogníciós tervezési mintával kapcsolatban?

Csatlakozzon a [Microsoft Foundry Discord-közösséghez](https://discord.com/invite/ATgtXmAS5D) hogy találkozzon más tanulókkal, részt vegyen fogadóórákon, és választ kapjon az AI-ügynökökkel kapcsolatos kérdéseire.

## Előző lecke

[Többügynökös tervezési minta](../08-multi-agent/README.md)

## Következő lecke

[AI-ügynökök éles környezetben](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->