[![Mitme agendi disain](../../../translated_images/et/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Selle tunni video vaatamiseks klõpsake ülaloleval pildil)_
# Metakognitsioon tehisintellekti agentides

## Sissejuhatus

[Pythoni märkmik](./code_samples/09-python-agent-framework.ipynb) töötab Foundry projektis, kasutades teie CLI-sisselogimist. Järgige [kursuse seadistamise juhiseid](../00-course-setup/README.md#verify-your-setup); allpool eraldi näites näidatud API-võtit pole märkmiku jaoks vaja.

Tere tulemast tundi, kus käsitleme metakognitsiooni tehisintellekti agentides! See peatükk on mõeldud algajatele, kes tunnevad huvi selle vastu, kuidas tehisintellekti agendid saavad oma mõtlemisprotsesse analüüsida. Tunni lõpuks mõistate peamisi mõisteid ja oskate kasutada praktilisi näiteid metakognitsiooni rakendamiseks tehisintellekti agentide disainis.

## Õpieesmärgid

Pärast selle tunni läbimist oskate:

1. Mõista arutlusahelate mõju agentide määratlustele.
2. Kasutada kavandamise ja hindamise võtteid enesekorrigeerivate agentide abistamiseks.
3. Luua oma agendid, mis suudavad ülesannete täitmiseks koodi muuta.

## Metakognitsiooni sissejuhatus

Metakognitsioon viitab kõrgema järgu kognitiivsetele protsessidele, mis hõlmavad enda mõtlemise üle mõtlemist. Tehisintellekti agentide puhul tähendab see võimet hinnata ja kohandada oma tegevust eneseteadlikkuse ja varasemate kogemuste põhjal. Metakognitsioon ehk „mõtlemine mõtlemisest“ on agentsete tehisintellektisüsteemide arendamisel oluline mõiste. See tähendab, et tehisintellektisüsteemid on teadlikud oma sisemistest protsessidest ning suudavad vastavalt oma käitumist jälgida, reguleerida ja kohandada. Sarnaselt meiega, kui tajume õhustikku või vaatleme probleemi. Selline eneseteadlikkus aitab tehisintellektisüsteemidel teha paremaid otsuseid, tuvastada vigu ja aja jooksul oma sooritust parandada – see seostub taas Turingi testi ja vaidlusega selle üle, kas tehisintellekt hakkab võimu üle võtma.

Agentsete tehisintellektisüsteemide kontekstis aitab metakognitsioon lahendada mitmeid probleeme, näiteks:
- Läbipaistvus: tagada, et tehisintellektisüsteemid suudavad selgitada oma arutluskäiku ja otsuseid.
- Arutlus: parandada tehisintellektisüsteemide võimet teavet sünteesida ja põhjendatud otsuseid teha.
- Kohanemine: võimaldada tehisintellektisüsteemidel kohaneda uute keskkondade ja muutuvate oludega.
- Taju: parandada tehisintellektisüsteemide täpsust keskkonnast pärinevate andmete äratundmisel ja tõlgendamisel.

### Mis on metakognitsioon?

Metakognitsioon ehk „mõtlemine mõtlemisest“ on kõrgema järgu kognitiivne protsess, mis hõlmab eneseteadlikkust ja oma kognitiivsete protsesside eneseregulatsiooni. Tehisintellekti valdkonnas võimaldab metakognitsioon agentidel oma strateegiaid ja tegevusi hinnata ning kohandada, parandades seeläbi probleemide lahendamise ja otsuste tegemise võimet. Metakognitsiooni mõistmine võimaldab teil kujundada tehisintellekti agente, mis on mitte ainult intelligentsemad, vaid ka kohanemisvõimelisemad ja tõhusamad. Ehtsa metakognitsiooni korral näeksite, kuidas tehisintellekt arutleb otsesõnu omaenda arutluskäigu üle.

Näide: „Seadsin odavamad lennud esikohale, sest… võib-olla jäävad otse-lennud mul märkamata, seega kontrollin uuesti.“
Meenutab, kuidas või miks ta konkreetse marsruudi valis.
- Märgib, et tegi vigu, kuna tugines liigselt kasutaja varasematele eelistustele, ning muudab seetõttu oma otsustusstrateegiat, mitte ainult lõplikku soovitust.
- Tuvastab mustreid, näiteks: „Kui kasutaja ütleb „liiga rahvarohke“, ei peaks ma üksnes teatud vaatamisväärsusi eemaldama, vaid ka mõtlema sellele, et minu viis „populaarseimate vaatamisväärsuste“ valimiseks on vigane, kui järjestan neid alati populaarsuse järgi.“

### Metakognitsiooni tähtsus tehisintellekti agentides

Metakognitsioonil on tehisintellekti agentide disainis mitu olulist rolli:

![Metakognitsiooni tähtsus](../../../translated_images/et/importance-of-metacognition.b381afe9aae352f7.webp)

- Eneseanalüüs: agendid saavad hinnata enda sooritust ja leida valdkondi, mida parandada.
- Kohanemisvõime: agendid saavad oma strateegiaid varasemate kogemuste ja muutuvate keskkondade põhjal muuta.
- Vigade parandamine: agendid saavad vigu iseseisvalt tuvastada ja parandada, saavutades täpsemaid tulemusi.
- Ressursside haldamine: agendid saavad tegevusi kavandades ja hinnates optimeerida ressursside, näiteks aja ja arvutusvõimsuse kasutamist.

## Tehisintellekti agendi komponendid

Enne metakognitiivsete protsesside käsitlemist on oluline mõista tehisintellekti agendi põhikomponente. Tehisintellekti agent koosneb tavaliselt järgmisest:

- Isiksus: agendi isiksus ja omadused, mis määravad, kuidas ta kasutajatega suhtleb.
- Tööriistad: agendi võimed ja funktsioonid.
- Oskused: agendi teadmised ja asjatundlikkus.

Need komponendid toimivad koos, moodustades „asjatundlikkuse üksuse“, mis saab täita konkreetseid ülesandeid.

**Näide**:
Mõelge reisibüroo agendile, teenusele, mis ei kavanda üksnes teie puhkust, vaid kohandab ka oma tegevust reaalajas andmete ja varasemate klientide reisikogemuste põhjal.

### Näide: metakognitsioon reisibüroo teenuses

Kujutage ette, et kujundate tehisintellektil põhinevat reisibüroo teenust. See agent „Travel Agent“ aitab kasutajatel puhkust kavandada. Metakognitsiooni rakendamiseks peab Travel Agent oma tegevust eneseteadlikkuse ja varasemate kogemuste põhjal hindama ja kohandama. Metakognitsioon võib toimida järgmiselt:

#### Praegune ülesanne

Praegune ülesanne on aidata kasutajal kavandada reisi Pariisi.

#### Ülesande täitmise sammud

1. **Kasutaja eelistuste väljaselgitamine**: küsige kasutajalt reisikuupäevade, eelarve, huvide (nt muuseumid, toit, ostlemine) ja erinõuete kohta.
2. **Teabe hankimine**: otsige kasutaja eelistustele vastavaid lennuvariante, majutuskohti, vaatamisväärsusi ja restorane.
3. **Soovituste koostamine**: esitage isikupärastatud reisikava, mis sisaldab lennu üksikasju, hotellibroneeringuid ja soovitatud tegevusi.
4. **Tagasiside põhjal kohandamine**: küsige kasutajalt soovituste kohta tagasisidet ja tehke vajalikud muudatused.

#### Vajalikud ressursid

- Juurdepääs lendude ja hotellide broneerimisandmebaasidele.
- Teave Pariisi vaatamisväärsuste ja restoranide kohta.
- Varasemate suhtluste käigus kogutud kasutajate tagasiside.

#### Kogemused ja eneseanalüüs

Travel Agent kasutab metakognitsiooni oma soorituse hindamiseks ja varasematest kogemustest õppimiseks. Näiteks:

1. **Kasutajate tagasiside analüüsimine**: Travel Agent vaatab kasutajate tagasiside üle, et teha kindlaks, millised soovitused võeti hästi vastu ja millised mitte. See kohandab selle põhjal oma tulevasi soovitusi.
2. **Kohanemisvõime**: kui kasutaja on varem maininud, et talle ei meeldi rahvarohked kohad, väldib Travel Agent edaspidi tipptundidel populaarsete turismiobjektide soovitamist.
3. **Vigade parandamine**: kui Travel Agent tegi varasema broneeringu puhul vea, näiteks soovitas hotelli, kus polnud enam vabu kohti, õpib see enne soovituste tegemist saadavust põhjalikumalt kontrollima.

#### Praktiline näide arendajatele

Siin on lihtsustatud näide sellest, milline võib välja näha Travel Agenti kood metakognitsiooni rakendamisel:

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

#### Miks metakognitsioon on oluline

- **Eneseanalüüs**: agendid saavad oma sooritust analüüsida ja leida valdkondi, mida parandada.
- **Kohanemisvõime**: agendid saavad oma strateegiaid tagasiside ja muutuvate olude põhjal muuta.
- **Vigade parandamine**: agendid saavad vigu iseseisvalt tuvastada ja parandada.
- **Ressursside haldamine**: agendid saavad optimeerida ressursside, näiteks aja ja arvutusvõimsuse kasutamist.

Metakognitsiooni rakendamisega saab Travel Agent pakkuda isikupärasemaid ja täpsemaid reisisoovitusi ning parandada üldist kasutajakogemust.

---

## 2. Agentide kavandamine

Kavandamine on tehisintellekti agendi käitumise oluline osa. See hõlmab eesmärgi saavutamiseks vajalike sammude määratlemist, võttes arvesse hetkeseisu, ressursse ja võimalikke takistusi.

### Kavandamise elemendid

- **Praegune ülesanne**: määratlege ülesanne selgelt.
- **Ülesande täitmise sammud**: jaotage ülesanne hallatavateks sammudeks.
- **Vajalikud ressursid**: tehke kindlaks vajalikud ressursid.
- **Kogemused**: kasutage varasemaid kogemusi kavandamise suunamiseks.

**Näide**:
Järgnevalt on toodud sammud, mida Travel Agent peab astuma, et aidata kasutajal reisi tõhusalt kavandada:

### Travel Agenti sammud

1. **Kasutaja eelistuste väljaselgitamine**
   - Küsige kasutajalt reisikuupäevade, eelarve, huvide ja erinõuete kohta.
   - Näited: „Millal kavatsete reisida?“ „Milline on teie eelarvevahemik?“ „Milliseid tegevusi teile puhkusel meeldib teha?“

2. **Teabe hankimine**
   - Otsige kasutaja eelistuste põhjal sobivaid reisivõimalusi.
   - **Lennud**: otsige saadaolevaid lende, mis jäävad kasutaja eelarve piiresse ja sobivad tema eelistatud reisikuupäevadega.
   - **Majutus**: leidke hotelle või üüripindu, mis vastavad kasutaja asukoha-, hinna- ja mugavuseelistustele.
   - **Vaatamisväärsused ja restoranid**: tehke kindlaks populaarsed vaatamisväärsused, tegevused ja söögikohad, mis sobivad kasutaja huvidega.

3. **Soovituste koostamine**
   - Koondage hangitud teave isikupärastatud reisikavaks.
   - Esitage lennuvariantide, hotellibroneeringute ja soovitatud tegevuste üksikasjad ning kohandage soovitused kindlasti kasutaja eelistustega.

4. **Reisikava kasutajale esitamine**
   - Jagage kavandatud reisikava kasutajaga ülevaatamiseks.
   - Näide: „Siin on teie Pariisi reisi reisikava. See sisaldab lennu üksikasju, hotellibroneeringuid ning soovitatud tegevuste ja restoranide loendit. Andke teada, mida arvate!“

5. **Tagasiside kogumine**
   - Küsige kasutajalt kavandatud reisikava kohta tagasisidet.
   - Näited: „Kas lennuvariandid meeldivad teile?“ „Kas hotell vastab teie vajadustele?“ „Kas soovite mõne tegevuse lisada või eemaldada?“

6. **Tagasiside põhjal kohandamine**
   - Muutke reisikava kasutaja tagasiside põhjal.
   - Tehke lendude, majutuse ja tegevuste soovitustes vajalikud muudatused, et need vastaksid paremini kasutaja eelistustele.

7. **Lõplik kinnitus**
   - Esitage uuendatud reisikava kasutajale lõplikuks kinnitamiseks.
   - Näide: „Tegin teie tagasiside põhjal muudatused. Siin on uuendatud reisikava. Kas kõik tundub sobiv?“

8. **Broneeringute tegemine ja kinnitamine**
   - Kui kasutaja on reisikava heaks kiitnud, jätkake lendude, majutuse ja kavandatud tegevuste broneerimisega.
   - Saatke kasutajale kinnituse üksikasjad.

9. **Pidev tugi**
   - Olge valmis aitama kasutajat muudatuste või lisasoovide korral enne reisi ja reisi ajal.
   - Näide: „Kui vajate reisi ajal veel abi, võtke minuga igal ajal ühendust!“

### Näidisvestlus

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

## 3. Korrigeeriv RAG-süsteem

Alustuseks mõistame RAG-tööriista ja ennetava konteksti laadimise erinevust.

![RAG ja konteksti laadimine](../../../translated_images/et/rag-vs-context.9eae588520c00921.webp)

### Otsinguga täiendatud genereerimine (RAG)

RAG ühendab otsingusüsteemi generatiivse mudeliga. Päringu esitamisel hangib otsingusüsteem välisest allikast asjakohaseid dokumente või andmeid ning hangitud teavet kasutatakse generatiivse mudeli sisendi täiendamiseks. See aitab mudelil luua täpsemaid ja kontekstiga paremini sobivaid vastuseid.

RAG-süsteemis hangib agent teadmistebaasist asjakohast teavet ning kasutab seda sobivate vastuste või tegevuste loomiseks.

### Korrigeeriv RAG-lähenemine

Korrigeeriv RAG-lähenemine keskendub RAG-tehnikate kasutamisele vigade parandamiseks ja tehisintellekti agentide täpsuse suurendamiseks. See hõlmab järgmist:

1. **Juhiste andmise tehnika**: konkreetsete viipade kasutamine, et suunata agenti asjakohast teavet hankima.
2. **Tööriist**: algoritmide ja mehhanismide rakendamine, mis võimaldavad agendil hinnata hangitud teabe asjakohasust ja luua täpseid vastuseid.
3. **Hindamine**: agendi soorituse pidev hindamine ja muudatuste tegemine selle täpsuse ning tõhususe parandamiseks.

#### Näide: korrigeeriv RAG otsinguagendis

Mõelge otsinguagendile, mis hangib veebist teavet kasutajate päringutele vastamiseks. Korrigeeriv RAG-lähenemine võib hõlmata järgmist:

1. **Juhiste andmise tehnika**: otsingupäringute koostamine kasutaja sisendi põhjal.
2. **Tööriist**: loomuliku keele töötluse ja masinõppe algoritmide kasutamine otsingutulemuste järjestamiseks ja filtreerimiseks.
3. **Hindamine**: kasutajate tagasiside analüüsimine, et leida hangitud teabes ebatäpsusi ja need parandada.

### Korrigeeriv RAG Travel Agentis

Korrigeeriv RAG (otsinguga täiendatud genereerimine) parandab tehisintellekti võimet teavet hankida ja luua, parandades samal ajal ebatäpsusi. Vaatame, kuidas Travel Agent saab korrigeeriva RAG-lähenemise abil pakkuda täpsemaid ja asjakohasemaid reisisoovitusi.

See hõlmab järgmist:

- **Juhiste andmise tehnika:** konkreetsete viipade kasutamine, et suunata agenti asjakohast teavet hankima.
- **Tööriist:** algoritmide ja mehhanismide rakendamine, mis võimaldavad agendil hinnata hangitud teabe asjakohasust ja luua täpseid vastuseid.
- **Hindamine:** agendi soorituse pidev hindamine ja muudatuste tegemine selle täpsuse ning tõhususe parandamiseks.

#### Korrigeeriva RAG-i rakendamise sammud Travel Agentis

1. **Esialgne suhtlus kasutajaga**
   - Travel Agent selgitab kasutajalt välja esialgsed eelistused, näiteks sihtkoha, reisikuupäevad, eelarve ja huvid.
   - Näide:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Teabe hankimine**
   - Travel Agent hangib kasutaja eelistuste põhjal teavet lendude, majutuskohtade, vaatamisväärsuste ja restoranide kohta.
   - Näide:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Esialgsete soovituste koostamine**
   - Travel Agent kasutab hangitud teavet isikupärastatud reisikava koostamiseks.
   - Näide:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Kasutaja tagasiside kogumine**
   - Travel Agent küsib kasutajalt esialgsete soovituste kohta tagasisidet.
   - Näide:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrigeeriva RAG-i protsess**
   - **Juhiste andmise tehnika**: Travel Agent koostab kasutaja tagasiside põhjal uued otsingupäringud.
     - Näide:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tööriist**: Travel Agent kasutab algoritme uute otsingutulemuste järjestamiseks ja filtreerimiseks, rõhutades kasutaja tagasiside põhjal nende asjakohasust.
     - Näide:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Hindamine**: Travel Agent hindab pidevalt oma soovituste asjakohasust ja täpsust, analüüsides kasutaja tagasisidet ning tehes vajalikke muudatusi.
     - Näide:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktiline näide

Siin on lihtsustatud Pythoni koodinäide, kus Travel Agent rakendab korrigeerivat RAG-lähenemist:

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

### Konteksti ennetav laadimine

Konteksti ennetav laadimine tähendab asjakohase konteksti või taustteabe laadimist mudelisse enne päringu töötlemist. See tähendab, et mudelil on see teave algusest peale olemas, mis aitab tal koostada teadlikumaid vastuseid, ilma et oleks vaja protsessi käigus täiendavaid andmeid hankida.

Siin on lihtsustatud näide sellest, milline võiks näha välja konteksti ennetav laadimine Pythoni reisibüroo rakenduses:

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

#### Selgitus

1. **Initsialiseerimine (`__init__` meetod)**: `TravelAgent` klass laadib eellaaditult sõnastiku, mis sisaldab teavet populaarsete sihtkohtade, näiteks Pariisi, Tokyo, New Yorgi ja Sydney kohta. See sõnastik sisaldab iga sihtkoha kohta üksikasju, näiteks riigi, valuuta, keele ja peamiste vaatamisväärsuste kohta.

2. **Teabe hankimine (`get_destination_info` meetod)**: Kui kasutaja esitab päringu konkreetse sihtkoha kohta, hangib `get_destination_info` meetod eellaaditud kontekstisõnastikust asjakohase teabe.

Konteksti eellaadimise abil saab reisibüroo rakendus kasutajate päringutele kiiresti vastata, ilma et peaks seda teavet reaalajas välisest allikast hankima. See muudab rakenduse tõhusamaks ja kiiremini reageerivaks.

### Plaani käivitamine eesmärgiga enne kordamist

Eesmärgiga plaani käivitamine tähendab alustamist selge sihi või soovitud tulemusega. Kui see eesmärk eelnevalt määratleda, saab mudel kasutada seda korduva protsessi juhtpõhimõttena. See aitab tagada, et iga kordus viib soovitud tulemuse saavutamisele lähemale, muutes protsessi tõhusamaks ja sihipärasemaks.

Siin on näide sellest, kuidas võiks Pythoni reisibüroo jaoks enne kordamist eesmärgiga reisiplaani käivitada:

### Stsenaarium

Reisibüroo soovib kliendile kavandada kohandatud puhkuse. Eesmärk on koostada reisikava, mis maksimeerib kliendi rahulolu tema eelistuste ja eelarve põhjal.

### Sammud

1. Määratlege kliendi eelistused ja eelarve.
2. Käivitage nende eelistuste põhjal esialgne plaan.
3. Korrake ja täiustage plaani, optimeerides selle kliendi rahulolu silmas pidades.

#### Pythoni kood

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

#### Koodi selgitus

1. **Initsialiseerimine (`__init__` meetod)**: `TravelAgent` klass initsialiseeritakse võimalike sihtkohtade loendiga, millest igaühel on sellised atribuudid nagu nimi, maksumus ja tegevuse tüüp.

2. **Plaani käivitamine (`bootstrap_plan` meetod)**: See meetod koostab kliendi eelistuste ja eelarve põhjal esialgse reisiplaani. See käib läbi sihtkohtade loendi ja lisab need plaani, kui need vastavad kliendi eelistustele ja mahuvad eelarvesse.

3. **Eelistustele vastavuse kontrollimine (`match_preferences` meetod)**: See meetod kontrollib, kas sihtkoht vastab kliendi eelistustele.

4. **Plaani kordamine (`iterate_plan` meetod)**: See meetod täiustab esialgset plaani, püüdes asendada iga plaanis oleva sihtkoha paremini sobivaga, arvestades kliendi eelistusi ja eelarvepiiranguid.

5. **Maksumuse arvutamine (`calculate_cost` meetod)**: See meetod arvutab praeguse plaani kogumaksumuse, sealhulgas võimaliku uue sihtkoha maksumuse.

#### Kasutusnäide

- **Esialgne plaan**: Reisibüroo koostab esialgse plaani, mis põhineb kliendi vaatamisväärsuste külastamise eelistusel ja 2000 dollari suurusel eelarvel.
- **Täiustatud plaan**: Reisibüroo kordab plaani, optimeerides seda kliendi eelistuste ja eelarve järgi.

Käivitades plaani selge eesmärgiga (nt kliendi rahulolu maksimeerimine) ja seda täiustamiseks korrates, saab reisibüroo koostada kliendile kohandatud ja optimeeritud reisikava. See lähenemine tagab, et reisiplaan vastab kliendi eelistustele ja eelarvele algusest peale ning paraneb iga kordusega.

### LLM-i kasutamine ümberjärjestamiseks ja hindamiseks

Suuri keelemudeleid (LLM-e) saab kasutada ümberjärjestamiseks ja hindamiseks, hinnates hangitud dokumentide või loodud vastuste asjakohasust ja kvaliteeti. Toimimine käib järgmiselt:

**Hankimine:** Esialgse hankimise etapis leitakse päringu põhjal kandidaatdokumentide või -vastuste kogum.

**Ümberjärjestamine:** LLM hindab neid kandidaate ning järjestab need asjakohasuse ja kvaliteedi põhjal ümber. See etapp tagab, et kõige asjakohasemat ja kvaliteetsemat teavet näidatakse esimesena.

**Hindamine:** LLM annab igale kandidaadile hinde, mis kajastab selle asjakohasust ja kvaliteeti. See aitab valida kasutajale parima vastuse või dokumendi.

Kasutades LLM-e ümberjärjestamiseks ja hindamiseks, saab süsteem pakkuda täpsemat ja kontekstiga paremini sobivat teavet, parandades üldist kasutajakogemust.

Siin on näide sellest, kuidas reisibüroo võiks kasutada suurt keelemudelit (LLM) reisisihtkohtade ümberjärjestamiseks ja hindamiseks kasutaja eelistuste põhjal Pythonis:

#### Stsenaarium – reisimine eelistuste põhjal

Reisibüroo soovib soovitada kliendile tema eelistuste põhjal parimaid reisisihtkohti. LLM aitab sihtkohad ümber järjestada ja neile hindeid anda, tagades, et esitatakse kõige asjakohasemad valikud.

#### Sammud:

1. Koguge kasutaja eelistused.
2. Hankige võimalike reisisihtkohtade loend.
3. Kasutage LLM-i sihtkohtade ümberjärjestamiseks ja hindamiseks kasutaja eelistuste põhjal.

Eelmise näite Azure OpenAI teenuste kasutamiseks muutmiseks toimige järgmiselt:

#### Nõuded

1. Teil peab olema Azure'i tellimus.
2. Looge Azure OpenAI ressurss ja hankige oma API-võti.

#### Pythoni koodi näide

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

#### Koodi selgitus – Preference Booker

1. **Initsialiseerimine**: `TravelAgent` klass initsialiseeritakse võimalike reisisihtkohtade loendiga, millest igaühel on sellised atribuudid nagu nimi ja kirjeldus.

2. **Soovituste hankimine (`get_recommendations` meetod)**: See meetod loob kasutaja eelistuste põhjal Azure OpenAI teenusele viiba ja saadab Azure OpenAI API-le HTTP POST-päringu, et saada ümberjärjestatud ja hinnatud sihtkohad.

3. **Viiba koostamine (`generate_prompt` meetod)**: See meetod koostab Azure OpenAI jaoks viiba, mis sisaldab kasutaja eelistusi ja sihtkohtade loendit. Viip suunab mudelit sihtkohti esitatud eelistuste põhjal ümber järjestama ja hindama.

4. **API-päring**: Teeki `requests` kasutatakse Azure OpenAI API lõpp-punktile HTTP POST-päringu saatmiseks. Vastus sisaldab ümberjärjestatud ja hinnatud sihtkohti.

5. **Kasutusnäide**: Reisibüroo kogub kasutaja eelistused (nt huvi vaatamisväärsuste ja mitmekesise kultuuri vastu) ning kasutab Azure OpenAI teenust, et saada ümberjärjestatud ja hinnatud reisisihtkohtade soovitused.

Asendage `your_azure_openai_api_key` kindlasti oma tegeliku Azure OpenAI API-võtmega ja `https://your-endpoint.com/...` Azure OpenAI juurutuse tegeliku lõpp-punkti URL-iga.

Kasutades LLM-i ümberjärjestamiseks ja hindamiseks, saab reisibüroo pakkuda klientidele isikupärasemaid ja asjakohasemaid reisisoovitusi ning parandada nende üldist kogemust.

### RAG: viibatehnika või tööriist

Otsinguga täiendatud genereerimine (RAG) võib tehisintellekti agentide arendamisel olla nii viibatehnika kui ka tööriist. Nende kahe erinevuse mõistmine aitab teil RAG-i oma projektides tõhusamalt kasutada.

#### RAG viibatehnikana

**Mis see on?**

- Viibatehnikana hõlmab RAG konkreetsete päringute või viipade koostamist, et suunata suurest korpusest või andmebaasist asjakohase teabe hankimist. Seejärel kasutatakse seda teavet vastuste või toimingute loomiseks.

**Kuidas see toimib:**

1. **Viipade koostamine**: Looge ülesande või kasutaja sisendi põhjal hästi struktureeritud viibad või päringud.
2. **Teabe hankimine**: Kasutage viipasid, et otsida asjakohaseid andmeid olemasolevast teadmistebaasist või andmestikust.
3. **Vastuse loomine**: Ühendage hangitud teave generatiivsete tehisintellekti mudelitega, et koostada põhjalik ja sidus vastus.

**Näide reisibüroos**:

- Kasutaja sisend: "Soovin külastada Pariisi muuseume."
- Viip: "Leia Pariisi parimad muuseumid."
- Hangitud teave: Üksikasjad Louvre'i muuseumi, Musée d'Orsay jne kohta.
- Loodud vastus: "Siin on mõned Pariisi parimad muuseumid: Louvre'i muuseum, Musée d'Orsay ja Centre Pompidou."

#### RAG tööriistana

**Mis see on?**

- Tööriistana on RAG integreeritud süsteem, mis automatiseerib hankimise ja genereerimise protsessi, muutes arendajatele keerukate tehisintellekti funktsioonide rakendamise lihtsamaks, ilma et nad peaksid iga päringu jaoks käsitsi viipasid koostama.

**Kuidas see toimib:**

1. **Integreerimine**: Manustage RAG tehisintellekti agendi arhitektuuri, et see saaks hankimise ja genereerimise ülesandeid automaatselt täita.
2. **Automatiseerimine**: Tööriist haldab kogu protsessi alates kasutaja sisendi vastuvõtmisest kuni lõpliku vastuse loomiseni, ilma et igas etapis oleks vaja eraldi viipasid.
3. **Tõhusus**: Parandab agendi jõudlust, lihtsustades hankimise ja genereerimise protsessi ning võimaldades kiiremaid ja täpsemaid vastuseid.

**Näide reisibüroos**:

- Kasutaja sisend: "Soovin külastada Pariisi muuseume."
- RAG-tööriist: Hangib automaatselt teavet muuseumide kohta ja koostab vastuse.
- Loodud vastus: "Siin on mõned Pariisi parimad muuseumid: Louvre'i muuseum, Musée d'Orsay ja Centre Pompidou."

### Võrdlus

| Aspekt                 | Viibatehnika                                                | Tööriist                                               |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Käsitsi vs automaatne**| Viipade käsitsi koostamine iga päringu jaoks.               | Automatiseeritud hankimise ja genereerimise protsess.       |
| **Juhtimine**            | Pakub hankimise protsessi üle suuremat kontrolli.             | Lihtsustab ja automatiseerib hankimist ja genereerimist.|
| **Paindlikkus**        | Võimaldab koostada kohandatud viipasid konkreetsete vajaduste põhjal.      | Tõhusam suuremahuliste rakenduste puhul.       |
| **Keerukus**         | Nõuab viipade koostamist ja kohandamist.                  | Lihtsam integreerida tehisintellekti agendi arhitektuuri. |

### Praktilised näited

**Viibatehnika näide:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Tööriista näide:**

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

### Asjakohasuse hindamine

Asjakohasuse hindamine on tehisintellekti agendi jõudluse oluline aspekt. See tagab, et agendi hangitud ja loodud teave on kasutajale sobiv, täpne ja kasulik. Vaatame, kuidas tehisintellekti agentide asjakohasust hinnata, sealhulgas praktilisi näiteid ja tehnikaid.

#### Asjakohasuse hindamise põhimõisted

1. **Konteksti arvestamine**:
   - Agent peab mõistma kasutaja päringu konteksti, et hankida ja luua asjakohast teavet.
   - Näide: Kui kasutaja küsib "Pariisi parimate restoranide" kohta, peaks agent arvestama kasutaja eelistustega, näiteks köögi tüübi ja eelarvega.

2. **Täpsus**:
   - Agendi esitatud teave peab olema faktiliselt õige ja ajakohane.
   - Näide: Soovitada praegu avatud ja heade arvustustega restorane, mitte vananenud või suletud valikuid.

3. **Kasutaja kavatsus**:
   - Agent peaks järeldama kasutaja päringu taga oleva kavatsuse, et pakkuda kõige asjakohasemat teavet.
   - Näide: Kui kasutaja küsib "soodsate hotellide" kohta, peaks agent eelistama taskukohaseid valikuid.

4. **Tagasisideahel**:
   - Kasutajate tagasiside pidev kogumine ja analüüsimine aitab agendil oma asjakohasuse hindamise protsessi täiustada.
   - Näide: Kasutajate hinnangute ja varasemate soovituste kohta antud tagasiside arvestamine, et tulevasi vastuseid parandada.

#### Praktilised asjakohasuse hindamise meetodid

1. **Asjakohasuse hindamine punktidega**:
   - Andke igale hangitud üksusele asjakohasushinne selle põhjal, kui hästi see vastab kasutaja päringule ja eelistustele.
   - Näide:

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

2. **Filtreerimine ja järjestamine**:
   - Eemaldage ebaolulised üksused ja järjestage ülejäänud nende asjakohasushinnete põhjal.
   - Näide:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Loomuliku keele töötlemine (NLP)**:
   - Kasutage NLP-tehnikaid kasutaja päringu mõistmiseks ja asjakohase teabe hankimiseks.
   - Näide:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Kasutajate tagasiside integreerimine**:
   - Koguge kasutajate tagasisidet esitatud soovituste kohta ja kasutage seda tulevaste asjakohasuse hinnangute kohandamiseks.
   - Näide:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Näide: asjakohasuse hindamine reisibüroos

Siin on praktiline näide sellest, kuidas reisibüroo saab reisisoovituste asjakohasust hinnata:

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

### Otsing kavatsuse põhjal

Kavatsuse põhjal otsimine hõlmab kasutaja päringu taga oleva eesmärgi või sihi mõistmist ja tõlgendamist, et hankida ja luua kõige asjakohasemat ja kasulikumat teavet. See lähenemine läheb kaugemale lihtsalt märksõnade sobitamisest ning keskendub kasutaja tegelike vajaduste ja konteksti mõistmisele.

#### Kavatsuse põhjal otsimise põhimõisted

1. **Kasutaja kavatsuse mõistmine**:
   - Kasutaja kavatsuse saab jagada kolme põhitüüpi: teabeotsinguline, navigeeriv ja tehinguline.
     - **Teabeotsinguline kavatsus**: Kasutaja otsib teavet mingi teema kohta (nt "Millised on Pariisi parimad muuseumid?").
     - **Navigeeriv kavatsus**: Kasutaja soovib navigeerida kindlale veebisaidile või lehele (nt "Louvre'i muuseumi ametlik veebisait").
     - **Tehinguline kavatsus**: Kasutaja soovib sooritada tehingut, näiteks broneerida lennu või teha ostu (nt "Broneeri lend Pariisi").

2. **Konteksti arvestamine**:
   - Kasutaja päringu konteksti analüüsimine aitab tema kavatsust täpselt tuvastada. See hõlmab varasemate suhtluste, kasutaja eelistuste ja praeguse päringu üksikasjade arvestamist.

3. **Loomuliku keele töötlemine (NLP)**:
   - Kasutajate esitatud loomuliku keele päringute mõistmiseks ja tõlgendamiseks kasutatakse NLP-tehnikaid. See hõlmab selliseid ülesandeid nagu olemituvastus, sentimentanalüüs ja päringute parsimine.

4. **Isikupärastamine**:
   - Otsingutulemuste isikupärastamine kasutaja ajaloo, eelistuste ja tagasiside põhjal suurendab hangitud teabe asjakohasust.

#### Praktiline näide: kavatsuse põhjal otsimine reisibüroos

Võtame näiteks reisibüroo ja vaatame, kuidas kavatsuse põhjal otsimist rakendada.

1. **Kasutaja eelistuste kogumine**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Kasutaja kavatsuse mõistmine**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Konteksti arvestamine**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Otsing ja tulemuste isikupärastamine**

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

5. **Kasutusnäide**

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

## 4. Koodi genereerimine tööriistana

Koodi genereerivad agendid kasutavad tehisintellekti mudeleid koodi kirjutamiseks ja käivitamiseks, lahendades keerukaid probleeme ning automatiseerides ülesandeid.

### Koodi genereerivad agendid

Koodi genereerivad agendid kasutavad generatiivse tehisintellekti mudeleid koodi kirjutamiseks ja käivitamiseks. Need agendid suudavad lahendada keerukaid probleeme, automatiseerida ülesandeid ja anda väärtuslikku teavet, genereerides ning käivitades koodi eri programmeerimiskeeltes.

#### Praktilised rakendused

1. **Automaatne koodi genereerimine**: genereeri koodilõike konkreetsete ülesannete jaoks, näiteks andmeanalüüsiks, veebi kraapimiseks või masinõppeks.
2. **SQL kui RAG**: kasuta andmebaasidest andmete hankimiseks ja töötlemiseks SQL-päringuid.
3. **Probleemide lahendamine**: loo ja käivita koodi konkreetsete probleemide lahendamiseks, näiteks algoritmide optimeerimiseks või andmete analüüsimiseks.

#### Näide: andmeanalüüsi koodi genereeriv agent

Kujutle, et kavandad koodi genereerivat agenti. See võiks töötada järgmiselt:

1. **Ülesanne**: analüüsi andmestikku suundumuste ja mustrite tuvastamiseks.
2. **Sammud**:
   - Laadi andmestik andmeanalüüsi tööriista.
   - Genereeri SQL-päringud andmete filtreerimiseks ja koondamiseks.
   - Käivita päringud ja hangi tulemused.
   - Kasuta tulemusi visualiseeringute ja järelduste loomiseks.
3. **Vajalikud ressursid**: juurdepääs andmestikule, andmeanalüüsi tööriistad ja SQL-i võimalused.
4. **Kogemus**: kasuta varasema analüüsi tulemusi tulevaste analüüside täpsuse ja asjakohasuse parandamiseks.

### Näide: koodi genereeriv reisiplaneerimise agent

Selles näites kavandame koodi genereeriva agendi Travel Agent, mis aitab kasutajatel reise planeerida, genereerides ja käivitades koodi. See agent saab generatiivse tehisintellekti abil täita selliseid ülesandeid nagu reisivõimaluste hankimine, tulemuste filtreerimine ja reisikava koostamine.

#### Koodi genereeriva agendi ülevaade

1. **Kasutaja eelistuste kogumine**: kogub kasutajalt teavet, näiteks sihtkoha, reisikuupäevade, eelarve ja huvide kohta.
2. **Andmete hankimiseks koodi genereerimine**: genereerib koodilõike lendude, hotellide ja vaatamisväärsuste kohta käivate andmete hankimiseks.
3. **Genereeritud koodi käivitamine**: käivitab genereeritud koodi reaalajas teabe hankimiseks.
4. **Reisikava koostamine**: koondab hangitud andmed isikupärastatud reisiplaaniks.
5. **Tagasiside põhjal kohandamine**: saab kasutajalt tagasisidet ja genereerib vajaduse korral tulemuste täpsustamiseks koodi uuesti.

#### Samm-sammuline teostus

1. **Kasutaja eelistuste kogumine**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Andmete hankimiseks koodi genereerimine**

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

3. **Genereeritud koodi käivitamine**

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

4. **Reisikava koostamine**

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

5. **Tagasiside põhjal kohandamine**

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

### Keskkonnateadlikkuse ja arutlusvõime rakendamine

Tabeli skeem võib keskkonnateadlikkust ja arutlusvõimet rakendades päringute genereerimise protsessi tõepoolest täiustada.

Näide selle kohta, kuidas seda teha:

1. **Skeemi mõistmine**: süsteem mõistab tabeli skeemi ja kasutab seda teavet päringute genereerimisel alusena.
2. **Tagasiside põhjal kohandamine**: süsteem kohandab tagasiside põhjal kasutaja eelistusi ja otsustab, milliseid skeemi välju tuleb uuendada.
3. **Päringute genereerimine ja käivitamine**: süsteem genereerib ja käivitab päringud, et hankida uute eelistuste alusel uuendatud lennu- ja hotelliandmed.

Siin on uuendatud Pythoni koodinäide, mis rakendab neid mõisteid:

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

#### Selgitus – tagasiside põhjal broneerimine

1. **Skeemiteadlikkus**: sõnastik `schema` määratleb, kuidas tuleks eelistusi tagasiside põhjal kohandada. See sisaldab selliseid välju nagu `favorites` ja `avoid` ning neile vastavaid kohandusi.
2. **Eelistuste kohandamine (`adjust_based_on_feedback` meetod)**: see meetod kohandab eelistusi kasutaja tagasiside ja skeemi põhjal.
3. **Keskkonnapõhised kohandused (`adjust_based_on_environment` meetod)**: see meetod kohandab muudatusi skeemi ja tagasiside põhjal.
4. **Päringute genereerimine ja käivitamine**: süsteem genereerib koodi uuendatud lennu- ja hotelliandmete hankimiseks kohandatud eelistuste alusel ning simuleerib nende päringute käivitamist.
5. **Reisikava koostamine**: süsteem loob uuendatud reisikava uute lennu-, hotelli- ja vaatamisväärsuste andmete põhjal.

Muutes süsteemi keskkonnateadlikuks ja lastes sel skeemi põhjal arutleda, saab see genereerida täpsemaid ja asjakohasemaid päringuid, mille tulemuseks on paremad reisisoovitused ja isikupärasem kasutajakogemus.

### SQL-i kasutamine otsinguga täiendatud genereerimise (RAG) meetodina

SQL (Structured Query Language ehk struktureeritud päringukeel) on võimas tööriist andmebaasidega suhtlemiseks. Kui SQL-i kasutatakse osana otsinguga täiendatud genereerimise (RAG) lähenemisviisist, saab selle abil andmebaasidest asjakohaseid andmeid hankida ning kasutada neid tehisintellekti agentide vastuste või tegevuste suunamiseks ja genereerimiseks. Vaatame, kuidas saab SQL-i RAG-meetodina kasutada Travel Agenti kontekstis.

#### Põhimõisted

1. **Andmebaasiga suhtlemine**:
   - SQL-i kasutatakse andmebaasidest päringute tegemiseks, asjakohase teabe hankimiseks ja andmete töötlemiseks.
   - Näide: lennuandmete, hotelliinfo ja vaatamisväärsuste hankimine reisiandmebaasist.

2. **Integreerimine RAG-iga**:
   - SQL-päringud genereeritakse kasutaja sisendi ja eelistuste põhjal.
   - Seejärel kasutatakse hangitud andmeid isikupärastatud soovituste või tegevuste loomiseks.

3. **Dünaamiline päringute genereerimine**:
   - Tehisintellekti agent genereerib konteksti ja kasutaja vajaduste põhjal dünaamilisi SQL-päringuid.
   - Näide: SQL-päringute kohandamine tulemuste filtreerimiseks eelarve, kuupäevade ja huvide alusel.

#### Rakendused

- **Automaatne koodi genereerimine**: genereeri konkreetsete ülesannete jaoks koodilõike.
- **SQL kui RAG**: kasuta andmete töötlemiseks SQL-päringuid.
- **Probleemide lahendamine**: loo ja käivita koodi probleemide lahendamiseks.

**Näide**:
Andmeanalüüsi agent:

1. **Ülesanne**: analüüsi andmestikku suundumuste leidmiseks.
2. **Sammud**:
   - Laadi andmestik.
   - Genereeri andmete filtreerimiseks SQL-päringud.
   - Käivita päringud ja hangi tulemused.
   - Loo visualiseeringuid ja järeldusi.
3. **Ressursid**: juurdepääs andmestikule, SQL-i võimalused.
4. **Kogemus**: kasuta varasemaid tulemusi tulevaste analüüside täiustamiseks.

#### Praktiline näide: SQL-i kasutamine Travel Agentis

1. **Kasutaja eelistuste kogumine**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL-päringute genereerimine**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL-päringute käivitamine**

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

4. **Soovituste genereerimine**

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

#### SQL-päringute näited

1. **Lennupäring**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotellipäring**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Vaatamisväärsuste päring**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Kasutades SQL-i osana otsinguga täiendatud genereerimise (RAG) meetodist, saavad tehisintellekti agendid, nagu Travel Agent, dünaamiliselt hankida ja kasutada asjakohaseid andmeid täpsete ja isikupärastatud soovituste andmiseks.

### Metakognitsiooni näide

Metakognitsiooni teostuse näitlikustamiseks loome lihtsa agendi, mis *mõtiskleb oma otsustusprotsessi üle* probleemi lahendamise ajal. Selles näites ehitame süsteemi, kus agent püüab optimeerida hotellivalikut, kuid seejärel hindab oma arutluskäiku ja kohandab strateegiat, kui teeb vigu või ebaoptimaalseid valikuid.

Simuleerime seda lihtsa näite abil, kus agent valib hotelle hinna ja kvaliteedi kombinatsiooni alusel, kuid „mõtiskleb” oma otsuste üle ja kohandab neid vastavalt.

#### Kuidas see metakognitsiooni ilmestab:

1. **Esialgne otsus**: agent valib odavaima hotelli, mõistmata selle kvaliteedi mõju.
2. **Mõtisklemine ja hindamine**: pärast esialgset valikut kontrollib agent kasutaja tagasiside põhjal, kas hotell oli „halb” valik. Kui selgub, et hotelli kvaliteet oli liiga madal, mõtiskleb agent oma arutluskäigu üle.
3. **Strateegia kohandamine**: agent kohandab oma strateegiat oma mõtiskluse põhjal ja vahetab valiku „odavaim” valiku „highest_quality” vastu, parandades nii oma otsustusprotsessi järgmistes kordustes.

Siin on näide:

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

#### Agentide metakognitiivsed võimed

Oluline on agendi võime:
- Hinnata oma varasemaid valikuid ja otsustusprotsessi.
- Kohandada oma strateegiat selle mõtiskluse põhjal, st rakendada metakognitsiooni.

See on metakognitsiooni lihtne vorm, kus süsteem suudab oma arutlusprotsessi sisemise tagasiside põhjal kohandada.

### Kokkuvõte

Metakognitsioon on võimas tööriist, mis võib tehisintellekti agentide võimekust märkimisväärselt suurendada. Metakognitiivseid protsesse kaasates saad kavandada intelligentsemaid, kohanemisvõimelisemaid ja tõhusamaid agente. Kasuta lisamaterjale, et uurida lähemalt tehisintellekti agentide põnevat metakognitsiooni maailma.

### Kas teil on metakognitsiooni kujundusmustri kohta veel küsimusi?

Liitu [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide küsimustele.

## Eelmine õppetund

[Mitme agendi kujundusmuster](../08-multi-agent/README.md)

## Järgmine õppetund

[Tehisintellekti agendid tootmiskeskkonnas](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->