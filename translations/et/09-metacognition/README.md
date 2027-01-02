[![Mitme agendi disain](../../../translated_images/et/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klõpsa ülaloleval pildil, et vaadata selle õppetunni videot)_
# Metakognitsioon tehisintellekti agentides

## Sissejuhatus

See [Pythoni märkmik](./code_samples/09-python-agent-framework.ipynb) töötab Foundry projektis, kasutades sinu CLI sisselogimist. Järgi [kursuse seadistamise juhiseid](../00-course-setup/README.md#verify-your-setup); allpool eraldi näites näidatud API-võtit pole märkmiku jaoks vaja.

Tere tulemast õppetundi metakognitsioonist tehisintellekti agentides! See peatükk on mõeldud algajatele, kes soovivad teada, kuidas tehisintellekti agendid saavad oma mõtteprotsesse analüüsida. Õppetunni lõpuks mõistad põhimõisteid ning oskad metakognitsiooni tehisintellekti agentide disainis praktiliste näidete abil rakendada.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

1. Mõista arutlusahelate mõju agentide määratlustele.
2. Kasutada planeerimis- ja hindamisvõtteid, et aidata agentidel end ise korrigeerida.
3. Luua agente, mis suudavad ülesannete täitmiseks koodiga manipuleerida.

## Sissejuhatus metakognitsiooni

Metakognitsioon tähendab kõrgema järgu kognitiivseid protsesse, mis hõlmavad enda mõtlemise üle mõtlemist. Tehisintellekti agentide puhul tähendab see võimet hinnata ja kohandada oma tegevust eneseteadlikkuse ning varasemate kogemuste põhjal. Metakognitsioon ehk „mõtlemine mõtlemisest“ on oluline mõiste agentsete tehisintellektisüsteemide arendamisel. See tähendab, et tehisintellektisüsteemid on teadlikud oma sisemistest protsessidest ning suudavad oma käitumist jälgida, reguleerida ja vastavalt kohandada. See sarnaneb sellega, kuidas meie loeme olukorda või uurime probleemi. Selline eneseteadlikkus aitab tehisintellektisüsteemidel teha paremaid otsuseid, tuvastada vigu ja aja jooksul oma jõudlust parandada – seostudes taas Turingi testiga ja aruteluga selle üle, kas tehisintellekt hakkab võimust võtma.

Agentsete tehisintellektisüsteemide kontekstis võib metakognitsioon aidata lahendada mitmeid probleeme, näiteks:
- Läbipaistvus: tagada, et tehisintellektisüsteemid suudavad oma arutluskäike ja otsuseid selgitada.
- Arutlusvõime: parandada tehisintellektisüsteemide võimet teavet sünteesida ja teha põhjendatud otsuseid.
- Kohanemine: võimaldada tehisintellektisüsteemidel kohaneda uue keskkonna ja muutuvate tingimustega.
- Taju: parandada tehisintellektisüsteemide täpsust keskkonnast pärinevate andmete äratundmisel ja tõlgendamisel.

### Mis on metakognitsioon?

Metakognitsioon ehk „mõtlemine mõtlemisest“ on kõrgema järgu kognitiivne protsess, mis hõlmab enda kognitiivsete protsesside teadvustamist ja reguleerimist. Tehisintellekti valdkonnas võimaldab metakognitsioon agentidel hinnata ja kohandada oma strateegiaid ning tegevust, parandades probleemide lahendamise ja otsuste tegemise võimet. Metakognitsiooni mõistmine aitab sul disainida tehisintellekti agente, mis pole mitte ainult intelligentsemad, vaid ka kohanemisvõimelisemad ja tõhusamad. Tõelise metakognitsiooni korral arutleks tehisintellekt sõnaselgelt omaenda arutluskäigu üle.

Näide: „Eelistasin odavamaid lende, sest… Võib-olla jäid mul otselennud märkamata, nii et kontrollin uuesti.“
Jälgib, kuidas või miks ta konkreetse marsruudi valis.
- Märkab, et tegi vigu, sest tugines liiga palju kasutaja eelmise korra eelistustele, ning muudab seetõttu oma otsustusstrateegiat, mitte ainult lõplikku soovitust.
- Diagnoosib mustreid, näiteks: „Kui kasutaja ütleb „liiga rahvarohke“, ei peaks ma üksnes teatud vaatamisväärsusi eemaldama, vaid ka märkama, et minu „populaarseimate vaatamisväärsuste“ valimise meetod on vigane, kui järjestan need alati populaarsuse järgi.“

### Metakognitsiooni tähtsus tehisintellekti agentides

Metakognitsioonil on tehisintellekti agentide disainis mitu olulist rolli:

![Metakognitsiooni tähtsus](../../../translated_images/et/importance-of-metacognition.b381afe9aae352f7.webp)

- Eneseanalüüs: agendid saavad hinnata oma jõudlust ja leida valdkonnad, mida parandada.
- Kohanemisvõime: agendid saavad varasemate kogemuste ja keskkonnamuutuste põhjal oma strateegiaid muuta.
- Vigade parandamine: agendid saavad vigu iseseisvalt tuvastada ja parandada, saavutades täpsemaid tulemusi.
- Ressursside haldamine: agendid saavad oma tegevust planeerides ja hinnates optimeerida selliste ressursside kasutamist nagu aeg ja arvutusvõimsus.

## Tehisintellekti agendi komponendid

Enne metakognitiivsete protsesside juurde asumist on oluline mõista tehisintellekti agendi põhikomponente. Tehisintellekti agent koosneb tavaliselt järgmisest:

- Persoon: agendi isiksus ja omadused, mis määravad, kuidas ta kasutajatega suhtleb.
- Tööriistad: agendi võimalused ja funktsioonid.
- Oskused: agendi teadmised ja asjatundlikkus.

Need komponendid töötavad koos, luues „asjatundlikkuse üksuse“, mis suudab täita konkreetseid ülesandeid.

**Näide**:
Mõtle reisibüroole – agenditeenusele, mis mitte ainult ei planeeri sinu puhkust, vaid kohandab ka oma tegevussuunda reaalajas andmete ja varasemate klienditeekondade kogemuste põhjal.

### Näide: metakognitsioon reisibüroo teenuses

Kujuta ette, et disainid tehisintellektil põhinevat reisibüroo teenust. See agent nimega „Reisiagent“ aitab kasutajatel puhkust planeerida. Metakognitsiooni rakendamiseks peab Reisiagent hindama ja kohandama oma tegevust eneseteadlikkuse ning varasemate kogemuste põhjal. Vaatame, kuidas metakognitsioon võiks siin rolli mängida:

#### Praegune ülesanne

Praegune ülesanne on aidata kasutajal Pariisi reisi planeerida.

#### Ülesande täitmise sammud

1. **Kasutaja eelistuste kogumine**: Küsi kasutajalt reisi kuupäevade, eelarve ja huvide kohta (nt muuseumid, köök, ostlemine)ning võimalike erinõuete kohta.
2. **Teabe hankimine**: Otsi kasutaja eelistustele vastavaid lennuvõimalusi, majutuskohti, vaatamisväärsusi ja restorane.
3. **Soovituste koostamine**: Koosta isikupärastatud reisikava, mis sisaldab lennu üksikasju, hotellibroneeringuid ja soovitatud tegevusi.
4. **Tagasiside põhjal kohandamine**: Küsi kasutajalt soovituste kohta tagasisidet ja tee vajalikud muudatused.

#### Vajalikud ressursid

- Juurdepääs lendude ja hotellide broneerimise andmebaasidele.
- Teave Pariisi vaatamisväärsuste ja restoranide kohta.
- Varasematest suhtlustest pärinevad kasutajate tagasisideandmed.

#### Kogemused ja eneseanalüüs

Reisiagent kasutab metakognitsiooni oma jõudluse hindamiseks ja varasematest kogemustest õppimiseks. Näiteks:

1. **Kasutajate tagasiside analüüsimine**: Reisiagent vaatab kasutajate tagasiside üle, et teha kindlaks, millised soovitused võeti hästi vastu ja millised mitte. See kohandab selle põhjal oma tulevasi soovitusi.
2. **Kohanemisvõime**: Kui kasutaja on varem maininud, et talle ei meeldi rahvarohked kohad, väldib Reisiagent edaspidi populaarsete turismiobjektide soovitamist tipptundidel.
3. **Vigade parandamine**: Kui Reisiagent tegi varasemas broneeringus vea, näiteks soovitas hotelli, kus polnud enam vabu kohti, õpib ta enne soovituste tegemist saadavust põhjalikumalt kontrollima.

#### Praktiline näide arendajale

Siin on lihtsustatud näide sellest, milline võiks Reisiagendi kood metakognitsiooni rakendamisel välja näha:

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

#### Miks metakognitsioon oluline on

- **Eneseanalüüs**: Agendid saavad oma jõudlust analüüsida ja leida valdkonnad, mida parandada.
- **Kohanemisvõime**: Agendid saavad tagasiside ja muutuvate tingimuste põhjal strateegiaid muuta.
- **Vigade parandamine**: Agendid saavad vigu iseseisvalt tuvastada ja parandada.
- **Ressursside haldamine**: Agendid saavad optimeerida ressursside, näiteks aja ja arvutusvõimsuse kasutamist.

Metakognitsiooni rakendades saab Reisiagent pakkuda isikupärasemaid ja täpsemaid reisisoovitusi ning parandada üldist kasutajakogemust.

---

## 2. Planeerimine agentides

Planeerimine on tehisintellekti agendi käitumise oluline osa. See hõlmab eesmärgi saavutamiseks vajalike sammude kavandamist, võttes arvesse praegust olukorda, ressursse ja võimalikke takistusi.

### Planeerimise osad

- **Praegune ülesanne**: Määratle ülesanne selgelt.
- **Ülesande täitmise sammud**: Jaga ülesanne jõukohasteks sammudeks.
- **Vajalikud ressursid**: Tuvasta vajalikud ressursid.
- **Kogemused**: Kasuta planeerimisel varasemaid kogemusi.

**Näide**:
Siin on sammud, mida Reisiagent peab astuma, et aidata kasutajal reisi tõhusalt planeerida:

### Reisiagendi sammud

1. **Kasutaja eelistuste kogumine**
   - Küsi kasutajalt reisi kuupäevade, eelarve, huvide ja võimalike erinõuete kohta.
   - Näited: „Millal plaanite reisida?“ „Milline on teie eelarve?“ „Millised tegevused teile puhkusel meeldivad?“

2. **Teabe hankimine**
   - Otsi kasutaja eelistuste põhjal sobivaid reisivõimalusi.
   - **Lennud**: Otsi kasutaja eelarvele ja eelistatud reisikuupäevadele vastavaid saadaolevaid lende.
   - **Majutus**: Leia kasutaja asukoha-, hinna- ja mugavuseelistustele vastavaid hotelle või üürimaju.
   - **Vaatamisväärsused ja restoranid**: Tuvasta populaarsed vaatamisväärsused, tegevused ja söögikohad, mis sobivad kasutaja huvidega.

3. **Soovituste koostamine**
   - Koonda hangitud teave isikupärastatud reisikavaks.
   - Esita üksikasjad, näiteks lennuvõimalused, hotellibroneeringud ja soovitatud tegevused, kohandades soovitused kindlasti kasutaja eelistustele.

4. **Reisikava kasutajale esitamine**
   - Jaga kasutajaga kavandatud reisikava ülevaatamiseks.
   - Näide: „Siin on sinu Pariisi reisi soovituslik reisikava. See sisaldab lennu üksikasju, hotellibroneeringuid ning soovitatud tegevuste ja restoranide loetelu. Anna teada, mida arvad!"

5. **Tagasiside kogumine**
   - Küsi kasutajalt kavandatud reisikava kohta tagasisidet.
   - Näited: „Kas lennuvõimalused sobivad?“ „Kas hotell vastab teie vajadustele?“ „Kas soovite mõnda tegevust lisada või eemaldada?“

6. **Tagasiside põhjal kohandamine**
   - Muuda reisikava kasutaja tagasiside põhjal.
   - Tee lendude, majutuse ja tegevuste soovitustes vajalikud muudatused, et need vastaksid paremini kasutaja eelistustele.

7. **Lõplik kinnitus**
   - Esita kasutajale uuendatud reisikava lõplikuks kinnitamiseks.
   - Näide: „Tegin sinu tagasiside põhjal muudatused. Siin on uuendatud reisikava. Kas kõik sobib?“

8. **Broneeringute tegemine ja kinnitamine**
   - Kui kasutaja on reisikava heaks kiitnud, jätka lendude, majutuse ja kavandatud tegevuste broneerimisega.
   - Saada kasutajale broneeringute kinnitusandmed.

9. **Jätkuv tugi**
   - Ole valmis aitama kasutajat muudatuste või lisasoovidega enne reisi ja reisi ajal.
   - Näide: „Kui vajad reisi ajal veel abi, võta minuga igal ajal ühendust!"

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

Alustuseks vaatame, mis vahe on RAG-tööriistal ja ennetaval konteksti laadimisel

![RAG ja konteksti laadimine](../../../translated_images/et/rag-vs-context.9eae588520c00921.webp)

### Otsinguga täiendatud genereerimine (RAG)

RAG ühendab otsingusüsteemi generatiivse mudeliga. Päringu esitamisel hangib otsingusüsteem välisest allikast asjakohased dokumendid või andmed ning seda teavet kasutatakse generatiivse mudeli sisendi täiendamiseks. See aitab mudelil luua täpsemaid ja kontekstiga paremini sobivaid vastuseid.

RAG-süsteemis hangib agent teadmistebaasist asjakohast teavet ja kasutab seda sobivate vastuste või tegevuste koostamiseks.

### Korrigeeriva RAG-i lähenemine

Korrigeeriva RAG-i lähenemise eesmärk on kasutada RAG-tehnikaid vigade parandamiseks ja tehisintellekti agentide täpsuse suurendamiseks. See hõlmab järgmist:

1. **Viibastamise tehnika**: Konkreetsete viipade kasutamine agendi suunamiseks asjakohase teabe hankimisel.
2. **Tööriist**: Algoritmide ja mehhanismide rakendamine, mis võimaldavad agendil hinnata hangitud teabe asjakohasust ja luua täpseid vastuseid.
3. **Hindamine**: Agendi jõudluse pidev hindamine ja muudatuste tegemine selle täpsuse ning tõhususe parandamiseks.

#### Näide: korrigeeriv RAG otsinguagendis

Mõtle otsinguagendile, mis hangib veebist teavet kasutajate päringutele vastamiseks. Korrigeeriv RAG-i lähenemine võib hõlmata järgmist:

1. **Viibastamise tehnika**: Otsingupäringute koostamine kasutaja sisendi põhjal.
2. **Tööriist**: Loomuliku keele töötlemise ja masinõppe algoritmide kasutamine otsingutulemuste järjestamiseks ja filtreerimiseks.
3. **Hindamine**: Kasutajate tagasiside analüüsimine, et leida ja parandada hangitud teabe ebatäpsusi.

### Korrigeeriv RAG Reisiagendis

Korrigeeriv RAG (Otsinguga täiendatud genereerimine) parandab tehisintellekti võimet teavet hankida ja luua ning samal ajal ebatäpsusi korrigeerida. Vaatame, kuidas Reisiagent saab korrigeerivat RAG-i kasutada täpsemate ja asjakohasemate reisisoovituste andmiseks.

See hõlmab järgmist:

- **Viibastamise tehnika:** Konkreetsete viipade kasutamine agendi suunamiseks asjakohase teabe hankimisel.
- **Tööriist:** Algoritmide ja mehhanismide rakendamine, mis võimaldavad agendil hinnata hangitud teabe asjakohasust ja luua täpseid vastuseid.
- **Hindamine:** Agendi jõudluse pidev hindamine ja muudatuste tegemine selle täpsuse ning tõhususe parandamiseks.

#### Korrigeeriva RAG-i rakendamise sammud Reisiagendis

1. **Esialgne suhtlus kasutajaga**
   - Reisiagent kogub kasutajalt esmased eelistused, näiteks sihtkoha, reisikuupäevad, eelarve ja huvid.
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
   - Reisiagent hangib kasutaja eelistuste põhjal teavet lendude, majutuskohtade, vaatamisväärsuste ja restoranide kohta.
   - Näide:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Esialgsete soovituste koostamine**
   - Reisiagent kasutab hangitud teavet isikupärastatud reisikava koostamiseks.
   - Näide:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Kasutaja tagasiside kogumine**
   - Reisiagent küsib kasutajalt esialgsete soovituste kohta tagasisidet.
   - Näide:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrigeeriv RAG-protsess**
   - **Viibastamise tehnika**: Reisiagent koostab kasutaja tagasiside põhjal uued otsingupäringud.
     - Näide:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tööriist**: Reisiagent kasutab algoritme uute otsingutulemuste järjestamiseks ja filtreerimiseks, arvestades kasutaja tagasisidest tulenevat asjakohasust.
     - Näide:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Hindamine**: Reisiagent hindab pidevalt oma soovituste asjakohasust ja täpsust, analüüsides kasutajate tagasisidet ja tehes vajalikke muudatusi.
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

Siin on lihtsustatud Pythoni koodinäide, mis rakendab korrigeeriva RAG-i lähenemist Reisiagendis:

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

### Ennetav konteksti laadimine

Ennetava konteksti laadimise korral laaditakse asjakohane kontekst või taustteave mudelisse enne päringu töötlemist. See tähendab, et mudelil on see teave algusest peale olemas ning ta saab anda teadlikumaid vastuseid, ilma et peaks töötlemise käigus lisateavet hankima.

Järgnevalt on lihtsustatud näide sellest, kuidas võiks Pythoni reisibüroo rakenduses ennetav konteksti laadimine välja näha:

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

1. **Initsialiseerimine (`__init__` meetod)**: Klass `TravelAgent` laadib eellaaditult sõnastiku, mis sisaldab teavet populaarsete sihtkohtade, näiteks Pariisi, Tokyo, New Yorgi ja Sydney kohta. Sõnastik sisaldab iga sihtkoha kohta näiteks riiki, valuutat, keelt ja peamisi vaatamisväärsusi.

2. **Teabe hankimine (`get_destination_info` meetod)**: Kui kasutaja esitab päringu konkreetse sihtkoha kohta, `get_destination_info` meetod hangib asjakohase teabe eellaaditud konteksti sisaldavast sõnastikust.

Konteksti eellaadimise abil saab reisibüroo rakendus kasutajate päringutele kiiresti vastata, ilma et peaks seda teavet reaalajas välisest allikast hankima. See muudab rakenduse tõhusamaks ja kiiremaks.

### Plaani algväärtustamine eesmärgiga enne kordamist

Eesmärgiga plaani algväärtustamine tähendab alustamist selge eesmärgi või soovitud tulemusega. Eesmärgi eelnev määratlemine aitab mudelil kasutada seda korduva protsessi suunamiseks. Nii liigub iga kordus soovitud tulemuse saavutamisele lähemale ning protsess on tõhusam ja sihipärasem.

Järgnevalt on näide sellest, kuidas võiks Pythoni reisibüroo rakenduses reisiplaani enne kordamist eesmärgi abil algväärtustada:

### Stsenaarium

Reisibüroo soovib koostada kliendile kohandatud puhkuseplaani. Eesmärk on luua reisikava, mis maksimeerib kliendi rahulolu, arvestades tema eelistusi ja eelarvet.

### Sammud

1. Määratlege kliendi eelistused ja eelarve.
2. Algväärtustage nende eelistuste põhjal esialgne plaan.
3. Täiustage plaani kordamise teel, optimeerides seda kliendi rahulolu saavutamiseks.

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

1. **Initsialiseerimine (`__init__` meetod)**: Klass `TravelAgent` initsialiseeritakse võimalike sihtkohtade loendiga, mille igal kirjel on sellised atribuudid nagu nimi, maksumus ja tegevuse tüüp.

2. **Plaani algväärtustamine (`bootstrap_plan` meetod)**: See meetod koostab esialgse reisiplaani kliendi eelistuste ja eelarve põhjal. See läbib sihtkohtade loendi ning lisab need plaani, kui need vastavad kliendi eelistustele ja mahuvad eelarvesse.

3. **Eelistustele vastavuse kontrollimine (`match_preferences` meetod)**: See meetod kontrollib, kas sihtkoht vastab kliendi eelistustele.

4. **Plaani kordamine (`iterate_plan` meetod)**: See meetod täiustab esialgset plaani, püüdes asendada iga sihtkoha plaanis paremini sobivaga, arvestades kliendi eelistusi ja eelarvepiiranguid.

5. **Maksumuse arvutamine (`calculate_cost` meetod)**: See meetod arvutab praeguse plaani kogumaksumuse, sealhulgas võimaliku uue sihtkoha maksumuse.

#### Kasutusnäide

- **Esialgne plaan**: Reisibüroo koostab esialgse plaani kliendi vaatamisväärsuste külastamise eelistuse ja eelarve põhjal, mille suurus on $2000.
- **Täiustatud plaan**: Reisibüroo kordab plaani, optimeerides seda kliendi eelistuste ja eelarve järgi.

Algväärtustades plaani selge eesmärgiga (nt kliendi rahulolu maksimeerimisega) ning täiustades plaani kordamise teel, saab reisibüroo koostada kliendile kohandatud ja optimeeritud reisikava. Selline lähenemine tagab, et reisiplaan vastab algusest peale kliendi eelistustele ja eelarvele ning täiustub iga kordusega.

### LLM-i kasutamine tulemuste ümberjärjestamiseks ja hindamiseks

Suuri keelemudeleid (LLM-e) saab kasutada tulemuste ümberjärjestamiseks ja hindamiseks, analüüsides hangitud dokumentide või loodud vastuste asjakohasust ja kvaliteeti. See toimib järgmiselt:

**Hankimine:** Esialgse hankimise käigus leitakse päringu põhjal kandidaatdokumentide või -vastuste kogum.

**Ümberjärjestamine:** LLM hindab kandidaate ja järjestab need ümber nende asjakohasuse ja kvaliteedi põhjal. Nii tagatakse, et kõige asjakohasem ja kvaliteetsem teave esitatakse esimesena.

**Hindamine:** LLM määrab igale kandidaadile hinde, mis väljendab selle asjakohasust ja kvaliteeti. See aitab valida kasutajale parima vastuse või dokumendi.

Kasutades LLM-e ümberjärjestamiseks ja hindamiseks, saab süsteem pakkuda täpsemat ja kontekstiga paremini sobivat teavet ning parandada üldist kasutajakogemust.

Järgnevalt on näide sellest, kuidas reisibüroo võiks kasutada suurt keelemudelit (LLM-i) reisisihtkohtade ümberjärjestamiseks ja hindamiseks kasutaja eelistuste põhjal Pythonis:

#### Stsenaarium – eelistustel põhinev reisimine

Reisibüroo soovib soovitada kliendile tema eelistuste põhjal parimaid reisisihtkohti. LLM aitab sihtkohad ümber järjestada ja neile hindeid anda, et esile tuua kõige asjakohasemad valikud.

#### Sammud:

1. Koguge kasutaja eelistused.
2. Hankige võimalike reisisihtkohtade loend.
3. Kasutage LLM-i sihtkohtade ümberjärjestamiseks ja hindamiseks kasutaja eelistuste põhjal.

Eelmise näite Azure OpenAI teenuste kasutamiseks muutmiseks tehke järgmist:

#### Nõuded

1. Teil peab olema Azure’i tellimus.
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

#### Koodi selgitus – eelistuste põhine reisisoovitaja

1. **Initsialiseerimine**: Klass `TravelAgent` initsialiseeritakse võimalike reisisihtkohtade loendiga, mille igal kirjel on näiteks nimi ja kirjeldus.

2. **Soovituste hankimine (`get_recommendations` meetod)**: See meetod koostab kasutaja eelistuste põhjal Azure OpenAI teenuse jaoks viiba ning saadab Azure OpenAI API-le HTTP POST-päringu, et saada ümber järjestatud ja hinnatud sihtkohad.

3. **Viiba koostamine (`generate_prompt` meetod)**: See meetod koostab Azure OpenAI jaoks viiba, lisades kasutaja eelistused ja sihtkohtade loendi. Viip suunab mudelit sihtkohti esitatud eelistuste põhjal ümber järjestama ja hindama.

4. **API-päring**: Teek `requests` kasutatakse HTTP POST-päringu saatmiseks Azure OpenAI API lõpp-punkti. Vastus sisaldab ümber järjestatud ja hinnatud sihtkohti.

5. **Kasutusnäide**: Reisibüroo kogub kasutaja eelistused (nt huvi vaatamisväärsuste ja mitmekesise kultuuri vastu) ning kasutab Azure OpenAI teenust reisisihtkohtade kohta ümber järjestatud ja hinnatud soovituste saamiseks.

Asendage kindlasti `your_azure_openai_api_key` oma tegeliku Azure OpenAI API-võtmega ja `https://your-endpoint.com/...` Azure OpenAI juurutuse tegeliku lõpp-punkti URL-iga.

Kasutades LLM-i ümberjärjestamiseks ja hindamiseks, saab reisibüroo pakkuda klientidele personaalsemaid ja asjakohasemaid reisisoovitusi ning parandada nende üldist kogemust.

### RAG: viibatehnika või tööriist

Otsinguga täiendatud genereerimine (RAG) võib tehisintellekti agentide arendamisel olla nii viibatehnika kui ka tööriist. Nende eristamine aitab teil RAG-i oma projektides tõhusamalt kasutada.

#### RAG viibatehnikana

**Mis see on?**

- Viibatehnikana tähendab RAG konkreetsete päringute või viipade koostamist, et suunata asjakohase teabe hankimist suurest korpusest või andmebaasist. Seejärel kasutatakse seda teavet vastuste või tegevuste loomiseks.

**Kuidas see toimib:**

1. **Viipade koostamine**: Koostage käsiloleva ülesande või kasutaja sisendi põhjal hästi struktureeritud viibad või päringud.
2. **Teabe hankimine**: Kasutage viipasid asjakohaste andmete otsimiseks olemasolevast teadmistebaasist või andmestikust.
3. **Vastuse loomine**: Ühendage hangitud teave generatiivse tehisintellekti mudelitega, et luua põhjalik ja sidus vastus.

**Näide reisibüroo kohta**:

- Kasutaja sisend: »Soovin külastada Pariisi muuseume.«
- Viip: »Leia Pariisi parimad muuseumid.«
- Hangitud teave: andmed Louvre’i muuseumi, Musée d'Orsay ja teiste kohta.
- Loodud vastus: »Siin on mõned Pariisi parimad muuseumid: Louvre’i muuseum, Musée d'Orsay ja Centre Pompidou.«

#### RAG tööriistana

**Mis see on?**

- Tööriistana on RAG integreeritud süsteem, mis automatiseerib hankimise ja genereerimise protsessi. Nii on arendajatel lihtsam rakendada keerukaid tehisintellekti funktsioone, ilma et nad peaksid iga päringu jaoks viipasid käsitsi koostama.

**Kuidas see toimib:**

1. **Integreerimine**: Integreerige RAG tehisintellekti agendi arhitektuuri, et see saaks hankimise ja genereerimise ülesandeid automaatselt täita.
2. **Automatiseerimine**: Tööriist haldab kogu protsessi alates kasutaja sisendi saamisest kuni lõpliku vastuse loomiseni, ilma et oleks vaja iga sammu jaoks eraldi viipasid.
3. **Tõhusus**: Parandab agendi jõudlust, muutes hankimise ja genereerimise protsessi sujuvamaks ning võimaldades kiiremaid ja täpsemaid vastuseid.

**Näide reisibüroo kohta**:

- Kasutaja sisend: »Soovin külastada Pariisi muuseume.«
- RAG-tööriist: hangib automaatselt muuseumide kohta teavet ja koostab vastuse.
- Loodud vastus: »Siin on mõned Pariisi parimad muuseumid: Louvre’i muuseum, Musée d'Orsay ja Centre Pompidou.«

### Võrdlus

| Aspekt                 | Viibatehnika                                        | Tööriist                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Käsitsi või automaatselt**| Iga päringu jaoks koostatakse viibad käsitsi.               | Hankimine ja genereerimine on automatiseeritud.       |
| **Juhtimine**            | Pakub hankimisprotsessi üle suuremat kontrolli.             | Muudab hankimise ja genereerimise sujuvamaks ning automatiseerib need.|
| **Paindlikkus**        | Võimaldab koostada vajadustele vastavaid kohandatud viipasid.      | Suuremahuliste rakenduste puhul tõhusam.       |
| **Keerukus**         | Viipade koostamine ja kohandamine on vajalik.                  | Lihtsam integreerida tehisintellekti agendi arhitektuuri. |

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

Asjakohasuse hindamine on tehisintellekti agendi jõudluse oluline osa. See tagab, et agendi hangitud ja loodud teave on kasutaja jaoks sobiv, täpne ja kasulik. Vaatame, kuidas hinnata tehisintellekti agentide asjakohasust, sealhulgas praktiliste näidete ja tehnikate abil.

#### Asjakohasuse hindamise põhikontseptsioonid

1. **Konteksti arvestamine**:
   - Agent peab mõistma kasutaja päringu konteksti, et hankida ja luua asjakohast teavet.
   - Näide: kui kasutaja küsib »Parimad restoranid Pariisis«, peaks agent arvestama kasutaja eelistustega, näiteks köögi tüübi ja eelarvega.

2. **Täpsus**:
   - Agendi esitatud teave peab olema faktiliselt õige ja ajakohane.
   - Näide: aegunud või suletud restoranide asemel soovitatakse praegu avatud restorane, millel on head arvustused.

3. **Kasutaja kavatsus**:
   - Agent peaks tuletama päringust kasutaja kavatsuse, et pakkuda kõige asjakohasemat teavet.
   - Näide: kui kasutaja küsib »Soodsad hotellid«, peaks agent eelistama taskukohaseid valikuid.

4. **Tagasisideahel**:
   - Kasutajate tagasiside pidev kogumine ja analüüsimine aitab agendil asjakohasuse hindamist täiustada.
   - Näide: varasemate soovituste kohta antud kasutajahinnangute ja tagasiside arvestamine tulevaste vastuste parandamiseks.

#### Asjakohasuse hindamise praktilised võtted

1. **Asjakohasuse hindamine punktidega**:
   - Määrake igale hangitud üksusele asjakohasuse hinne selle põhjal, kui hästi see vastab kasutaja päringule ja eelistustele.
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
   - Eemaldage ebaolulised üksused ning järjestage ülejäänud asjakohasuse hinnete alusel.
   - Näide:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Loomuliku keele töötlemine (NLP)**:
   - Kasutage kasutaja päringu mõistmiseks ja asjakohase teabe hankimiseks loomuliku keele töötlemise võtteid.
   - Näide:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Kasutajate tagasiside kaasamine**:
   - Koguge esitatud soovituste kohta kasutajate tagasisidet ja kasutage seda tulevaste asjakohasushinnangute kohandamiseks.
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

Järgnevalt on praktiline näide sellest, kuidas reisibüroo saab reisisoovituste asjakohasust hinnata:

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

### Kavatsusepõhine otsing

Kavatsusepõhine otsing hõlmab kasutaja päringu aluseks oleva eesmärgi või otstarbe mõistmist ja tõlgendamist, et hankida ja luua kõige asjakohasemat ja kasulikumat teavet. See lähenemine läheb märksõnade lihtsast sobitamisest kaugemale ning keskendub kasutaja tegelike vajaduste ja konteksti mõistmisele.

#### Kavatsusepõhise otsingu põhikontseptsioonid

1. **Kasutaja kavatsuse mõistmine**:
   - Kasutaja kavatsused võib jagada kolme põhitüüpi: teabeotsing, navigeerimine ja tehingu sooritamine.
     - **Teabeotsingu kavatsus**: Kasutaja otsib teavet teema kohta (nt »Millised on Pariisi parimad muuseumid?«.).
     - **Navigeerimiskavatsus**: Kasutaja soovib jõuda konkreetse veebisaidi või leheni (nt »Louvre’i muuseumi ametlik veebisait«.).
     - **Tehingukavatsus**: Kasutaja soovib sooritada tehingut, näiteks broneerida lennu või teha ostu (nt »Broneeri lend Pariisi«.).

2. **Konteksti arvestamine**:
   - Kasutaja päringu konteksti analüüsimine aitab tema kavatsust täpselt tuvastada. Arvesse tuleb võtta varasemaid suhtlusi, kasutaja eelistusi ja praeguse päringu üksikasju.

3. **Loomuliku keele töötlemine (NLP)**:
   - Kasutajate esitatud loomulikus keeles päringute mõistmiseks ja tõlgendamiseks kasutatakse NLP-võtteid. Nende hulka kuuluvad näiteks olemite tuvastamine, sentimentanalüüs ja päringute parsimine.

4. **Personaliseerimine**:
   - Otsingutulemuste kohandamine kasutaja ajaloo, eelistuste ja tagasiside põhjal suurendab hangitud teabe asjakohasust.

#### Praktiline näide: kavatsusepõhine otsing reisibüroos

Vaatame reisibüroo näitel, kuidas kavatsusepõhist otsingut rakendada.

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

4. **Tulemuste otsimine ja isikupärastamine**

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

Koodi genereerivad agendid kasutavad generatiivse tehisintellekti mudeleid koodi kirjutamiseks ja käivitamiseks. Need agendid suudavad lahendada keerukaid probleeme, automatiseerida ülesandeid ning pakkuda väärtuslikke teadmisi, genereerides ja käivitades eri programmeerimiskeeltes koodi.

#### Praktilised rakendused

1. **Automaatne koodi genereerimine**: Genereeri koodilõike konkreetsete ülesannete jaoks, näiteks andmeanalüüsiks, veebi kraapimiseks või masinõppeks.
2. **SQL kui RAG**: Kasuta andmebaasidest andmete hankimiseks ja töötlemiseks SQL-päringuid.
3. **Probleemide lahendamine**: Loo ja käivita koodi konkreetsete probleemide lahendamiseks, näiteks algoritmide optimeerimiseks või andmete analüüsimiseks.

#### Näide: andmeanalüüsi jaoks koodi genereeriv agent

Kujutame ette, et kavandad koodi genereerivat agenti. See võiks töötada järgmiselt:

1. **Ülesanne**: Analüüsida andmestikku, et tuvastada suundumusi ja mustreid.
2. **Sammud**:
   - Laadi andmestik andmeanalüüsi tööriista.
   - Genereeri andmete filtreerimiseks ja koondamiseks SQL-päringud.
   - Käivita päringud ja hangi tulemused.
   - Kasuta tulemusi visualiseeringute ja järelduste loomiseks.
3. **Vajalikud ressursid**: Juurdepääs andmestikule, andmeanalüüsi tööriistadele ja SQL-i võimalustele.
4. **Kogemus**: Kasuta varasemaid analüüsitulemusi tulevaste analüüside täpsuse ja asjakohasuse parandamiseks.

### Näide: reisibüroo jaoks koodi genereeriv agent

Selles näites kavandame koodi genereeriva agendi nimega Travel Agent, mis aitab kasutajatel reise planeerida, genereerides ja käivitades koodi. See agent saab täita selliseid ülesandeid nagu reisivõimaluste hankimine, tulemuste filtreerimine ja reisikava koostamine generatiivse tehisintellekti abil.

#### Koodi genereeriva agendi ülevaade

1. **Kasutaja eelistuste kogumine**: Kogub kasutajalt sisendi, näiteks sihtkoha, reisikuupäevade, eelarve ja huvide kohta.
2. **Andmete hankimiseks koodi genereerimine**: Genereerib koodilõike lendude, hotellide ja vaatamisväärsuste andmete hankimiseks.
3. **Genereeritud koodi käivitamine**: Käivitab genereeritud koodi reaalajas teabe hankimiseks.
4. **Reisikava koostamine**: Koostab hangitud andmetest isikupärastatud reisiplaani.
5. **Tagasiside põhjal kohandamine**: Võtab vastu kasutaja tagasisidet ja vajaduse korral genereerib tulemuste täpsustamiseks koodi uuesti.

#### Rakendamine samm-sammult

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

Tabeli skeemi põhjal saab päringute genereerimist tõepoolest täiustada, rakendades keskkonnateadlikkust ja arutlusvõimet.

Siin on näide, kuidas seda teha:

1. **Skeemi mõistmine**: Süsteem mõistab tabeli skeemi ja kasutab seda teavet päringute genereerimise aluseks.
2. **Tagasiside põhjal kohandamine**: Süsteem kohandab kasutaja eelistusi tagasiside põhjal ja arutleb, milliseid skeemi välju tuleb uuendada.
3. **Päringute genereerimine ja käivitamine**: Süsteem genereerib ja käivitab päringuid, et uute eelistuste põhjal uuendatud lennu- ja hotelliandmeid hankida.

Siin on uuendatud Pythoni koodinäide, mis neid mõisteid rakendab:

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

#### Selgitus – broneerimine tagasiside põhjal

1. **Skeemi arvestamine**: Sõnastik `schema` määratleb, kuidas eelistusi tagasiside põhjal kohandada. See sisaldab selliseid välju nagu `favorites` ja `avoid`, koos vastavate kohandustega.
2. **Eelistuste kohandamine (`adjust_based_on_feedback` meetod)**: See meetod kohandab eelistusi kasutaja tagasiside ja skeemi põhjal.
3. **Keskkonnapõhised kohandused (`adjust_based_on_environment` meetod)**: See meetod kohandab muudatusi skeemi ja tagasiside põhjal.
4. **Päringute genereerimine ja käivitamine**: Süsteem genereerib koodi uuendatud eelistuste põhjal lennu- ja hotelliandmete hankimiseks ning simuleerib nende päringute käivitamist.
5. **Reisikava koostamine**: Süsteem loob uute lennu-, hotelli- ja vaatamisväärsuste andmete põhjal uuendatud reisikava.

Kui süsteem arvestab keskkonnaga ja teeb skeemi põhjal järeldusi, suudab see genereerida täpsemaid ja asjakohasemaid päringuid, mille tulemusel saavad reisisoovitused olla paremad ning kasutuskogemus isikupärasem.

### SQL-i kasutamine otsinguga täiendatud genereerimise tehnikana (RAG) tehnika

SQL (struktureeritud päringukeel) on võimas vahend andmebaasidega suhtlemiseks. Otsinguga täiendatud genereerimise (RAG) lähenemise osana kasutatuna saab SQL andmebaasidest hankida asjakohaseid andmeid, mille põhjal tehisintellekti agendid vastuseid või toiminguid koostavad. Vaatame, kuidas saab SQL-i reisibüroo Travel Agent kontekstis RAG-tehnikana kasutada.

#### Põhimõisted

1. **Andmebaasiga suhtlemine**:
   - SQL-i kasutatakse andmebaasidest päringute tegemiseks, asjakohase teabe hankimiseks ja andmete töötlemiseks.
   - Näide: lennuandmete, hotelliteabe ja vaatamisväärsuste hankimine reisiandmebaasist.

2. **RAG-iga lõimimine**:
   - SQL-päringud genereeritakse kasutaja sisendi ja eelistuste põhjal.
   - Seejärel kasutatakse hangitud andmeid isikupärastatud soovituste või toimingute koostamiseks.

3. **Dünaamiline päringute genereerimine**:
   - Tehisintellekti agent genereerib konteksti ja kasutaja vajaduste põhjal dünaamilisi SQL-päringuid.
   - Näide: SQL-päringute kohandamine tulemuste filtreerimiseks eelarve, kuupäevade ja huvide põhjal.

#### Rakendused

- **Automaatne koodi genereerimine**: Genereeri koodilõike konkreetsete ülesannete jaoks.
- **SQL kui RAG**: Kasuta andmete töötlemiseks SQL-päringuid.
- **Probleemide lahendamine**: Loo ja käivita probleemide lahendamiseks koodi.

**Näide**:
Andmeanalüüsi agent:

1. **Ülesanne**: Analüüsida andmestikku suundumuste leidmiseks.
2. **Sammud**:
   - Laadi andmestik.
   - Genereeri andmete filtreerimiseks SQL-päringud.
   - Käivita päringud ja hangi tulemused.
   - Loo visualiseeringuid ja leia andmetest järeldusi.
3. **Ressursid**: Juurdepääs andmestikule, SQL-i võimalused.
4. **Kogemus**: Kasuta varasemaid tulemusi tulevaste analüüside täiustamiseks.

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

4. **Soovituste koostamine**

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

Kasutades SQL-i otsinguga täiendatud genereerimise (RAG) tehnika osana saavad tehisintellekti agendid, näiteks Travel Agent, dünaamiliselt asjakohaseid andmeid hankida ja kasutada, et pakkuda täpseid ning isikupärastatud soovitusi.

### Metakognitsiooni näide

Metakognitsiooni rakendamise näitlikustamiseks loome lihtsa agendi, mis *mõtiskleb oma otsustusprotsessi üle* probleemi lahendamise käigus. Selles näites loome süsteemi, milles agent püüab leida parima hotelli, hindab seejärel enda arutluskäiku ning muudab oma strateegiat, kui teeb vigu või langetab ebaoptimaalseid otsuseid.

Simuleerime seda lihtsa näitega, kus agent valib hotelle hinna ja kvaliteedi kombinatsiooni põhjal, kuid „mõtiskleb” oma otsuste üle ja kohandab vastavalt oma valikuid.

#### Kuidas see metakognitsiooni näitlikustab:

1. **Esialgne otsus**: Agent valib odavaima hotelli, arvestamata selle kvaliteedi mõju.
2. **Mõtisklemine ja hindamine**: Pärast esialgset valikut kontrollib agent kasutaja tagasiside põhjal, kas hotell oli „halb” valik. Kui selgub, et hotelli kvaliteet oli liiga madal, mõtiskleb agent oma arutluskäigu üle.
3. **Strateegia kohandamine**: Agent kohandab oma strateegiat refleksiooni põhjal, minnes valikult „odavaim” üle valikule „highest_quality”, parandades nii oma otsustusprotsessi järgmiste korduste käigus.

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

Võtmetähtis on agendi võime:
- Hinnata oma varasemaid valikuid ja otsustusprotsessi.
- Kohandada oma strateegiat selle refleksiooni põhjal ehk rakendada metakognitsiooni.

See on metakognitsiooni lihtne vorm, kus süsteem suudab sisemise tagasiside põhjal oma arutlusprotsessi kohandada.

### Kokkuvõte

Metakognitsioon on võimas vahend, mis võib tehisintellekti agentide võimekust märkimisväärselt suurendada. Metakognitiivseid protsesse kaasates saad kavandada intelligentsemaid, kohanemisvõimelisemaid ja tõhusamaid agente. Kasuta lisamaterjale, et uurida lähemalt tehisintellekti agentide metakognitsiooni põnevat maailma.

### Kas teil on metakognitsiooni disainimustri kohta veel küsimusi?

Liitu [Microsoft Foundry Discordi kogukonnaga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda nõustamistundides ja saada vastused oma tehisintellekti agente puudutavatele küsimustele.

## Eelmine õppetund

[Mitme agendi disainimuster](../08-multi-agent/README.md)

## Järgmine õppetund

[Tehisintellekti agendid tootmiskeskkonnas](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->