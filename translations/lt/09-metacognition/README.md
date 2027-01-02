[![Kelių agentų projektavimas](../../../translated_images/lt/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Spustelėkite viršuje esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_
# Metakognicija dirbtinio intelekto agentuose

## Įvadas

Ši [Python užrašinė](./code_samples/09-python-agent-framework.ipynb) veikia Foundry projekte naudojant jūsų CLI prisijungimą. Vadovaukitės [kurso sąrankos instrukcijomis](../00-course-setup/README.md#verify-your-setup); toliau pateiktame atskirame pavyzdyje nurodyto API rakto užrašinei nereikia.

Sveiki atvykę į pamoką apie metakogniciją dirbtinio intelekto agentuose! Šis skyrius skirtas pradedantiesiems, kuriems įdomu, kaip dirbtinio intelekto agentai gali mąstyti apie savo mąstymo procesus. Baigę šią pamoką suprasite pagrindines sąvokas ir turėsite praktinių pavyzdžių, kuriuos galėsite pritaikyti kurdami metakognityvius dirbtinio intelekto agentus.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

1. Suprasti samprotavimo ciklų reikšmę agentų apibrėžimuose.
2. Taikyti planavimo ir vertinimo metodus, padedančius agentams savarankiškai taisyti savo veiksmus.
3. Sukurti savo agentus, gebančius manipuliuoti kodu užduotims atlikti.

## Metakognicijos įvadas

Metakognicija – tai aukštesnio lygmens kognityviniai procesai, apimantys mąstymą apie savo paties mąstymą. Dirbtinio intelekto agentams tai reiškia gebėjimą įvertinti ir koreguoti savo veiksmus, remiantis savivoka ir ankstesne patirtimi. Metakognicija, arba „mąstymas apie mąstymą“, yra svarbi agentinių DI sistemų kūrimo sąvoka. Ji apima DI sistemų gebėjimą suvokti savo vidinius procesus, juos stebėti, valdyti ir atitinkamai keisti savo elgesį. Panašiai kaip mes, kai įvertiname situaciją ar apmąstome problemą. Ši savivoka gali padėti DI sistemoms priimti geresnius sprendimus, pastebėti klaidas ir ilgainiui pagerinti veikimą – taip vėl grįžtama prie Tiuringo testo ir diskusijų, ar DI perims valdžią.

Agentinėse DI sistemose metakognicija gali padėti spręsti keletą iššūkių, pavyzdžiui:
- Skaidrumas: užtikrinti, kad DI sistemos galėtų paaiškinti savo samprotavimus ir sprendimus.
- Samprotavimas: sustiprinti DI sistemų gebėjimą apibendrinti informaciją ir priimti pagrįstus sprendimus.
- Prisitaikymas: suteikti DI sistemoms galimybę prisiderinti prie naujos aplinkos ir kintančių sąlygų.
- Suvokimas: pagerinti DI sistemų gebėjimą tiksliai atpažinti ir interpretuoti aplinkos duomenis.

### Kas yra metakognicija?

Metakognicija, arba „mąstymas apie mąstymą“, yra aukštesnio lygmens kognityvinis procesas, apimantis savivoką ir savo kognityvinių procesų savireguliaciją. DI srityje metakognicija suteikia agentams galimybę įvertinti ir pritaikyti savo strategijas bei veiksmus, taip pagerinant problemų sprendimą ir sprendimų priėmimą. Suprasdami metakogniciją, galite kurti ne tik išmanesnius, bet ir lengviau prisitaikančius bei efektyvesnius DI agentus. Tikros metakognicijos atveju DI aiškiai samprotautų apie savo paties samprotavimą.

Pavyzdys: „Pirmenybę teikiau pigesniems skrydžiams, nes… Galbūt praleidžiu tiesioginius skrydžius, tad patikrinsiu dar kartą.“
Stebėti, kaip ir kodėl buvo pasirinktas tam tikras maršrutas.
- Pastebėti, kad buvo padaryta klaidų, nes pernelyg pasikliauta ankstesnio karto naudotojo pageidavimais, ir atitinkamai pakeisti sprendimų priėmimo strategiją, o ne vien galutinę rekomendaciją.
- Diagnozuoti dėsningumus, pavyzdžiui: „Kai tik naudotojas pamini, kad vieta „perpildyta“, turėčiau ne tik pašalinti tam tikras lankytinas vietas, bet ir suprasti, kad mano „populiariausių lankytinų vietų“ parinkimo metodas yra ydingas, jei visada jas rikiuoju pagal populiarumą.“

### Metakognicijos svarba dirbtinio intelekto agentuose

Metakognicija atlieka svarbų vaidmenį kuriant DI agentus dėl kelių priežasčių:

![Metakognicijos svarba](../../../translated_images/lt/importance-of-metacognition.b381afe9aae352f7.webp)

- Savirefleksija: agentai gali įvertinti savo veikimą ir nustatyti, ką reikėtų tobulinti.
- Prisitaikymas: agentai gali keisti savo strategijas, remdamiesi ankstesne patirtimi ir kintančia aplinka.
- Klaidų taisymas: agentai gali savarankiškai aptikti ir ištaisyti klaidas, todėl rezultatai būna tikslesni.
- Išteklių valdymas: planuodami ir vertindami savo veiksmus agentai gali optimizuoti išteklių, pavyzdžiui, laiko ir skaičiavimo galios, naudojimą.

## DI agento komponentai

Prieš nagrinėjant metakognityvinius procesus, svarbu suprasti pagrindinius DI agento komponentus. DI agentą paprastai sudaro:

- Persona: agento asmenybė ir savybės, apibrėžiančios, kaip jis bendrauja su naudotojais.
- Įrankiai: agento gebėjimai ir funkcijos, kurias jis gali atlikti.
- Įgūdžiai: agento turimos žinios ir kompetencija.

Šie komponentai veikia kartu ir sudaro „kompetencijų visumą“, galinčią atlikti konkrečias užduotis.

**Pavyzdys**:
Pavyzdžiui, kelionių agento paslauga ne tik suplanuoja jūsų atostogas, bet ir koreguoja savo veiksmus pagal tiesioginius duomenis bei ankstesnę klientų kelionių patirtį.

### Pavyzdys: metakognicija kelionių agento paslaugoje

Įsivaizduokite, kad kuriate DI pagrįstą kelionių agento paslaugą. Šis agentas „Travel Agent“ padeda naudotojams planuoti atostogas. Kad būtų įdiegta metakognicija, „Travel Agent“ turi vertinti ir koreguoti savo veiksmus, remdamasis savivoka ir ankstesne patirtimi. Štai kaip metakognicija galėtų būti pritaikyta:

#### Dabartinė užduotis

Dabartinė užduotis – padėti naudotojui suplanuoti kelionę į Paryžių.

#### Užduoties atlikimo veiksmai

1. **Sužinoti naudotojo pageidavimus**: Paklausti naudotojo apie kelionės datas, biudžetą ir pomėgius (pvz., muziejus, virtuvę, apsipirkimą)bei konkrečius reikalavimus.
2. **Gauti informaciją**: Ieškoti skrydžių, apgyvendinimo, lankytinų vietų ir restoranų, atitinkančių naudotojo pageidavimus.
3. **Pateikti rekomendacijas**: Pateikti asmeninį kelionės planą su skrydžio informacija, viešbučio rezervacija ir siūlomomis veiklomis.
4. **Koreguoti atsižvelgiant į atsiliepimus**: Paprašyti naudotojo įvertinti rekomendacijas ir atlikti reikiamus pakeitimus.

#### Reikalingi ištekliai

- Prieiga prie skrydžių ir viešbučių rezervavimo duomenų bazių.
- Informacija apie Paryžiaus lankytinas vietas ir restoranus.
- Ankstesnių sąveikų metu gauti naudotojų atsiliepimai.

#### Patirtis ir savirefleksija

„Travel Agent“ pasitelkia metakogniciją, kad įvertintų savo veikimą ir pasimokytų iš ankstesnės patirties. Pavyzdžiui:

1. **Naudotojų atsiliepimų analizė**: „Travel Agent“ peržiūri naudotojų atsiliepimus, kad nustatytų, kurios rekomendacijos buvo palankiai įvertintos, o kurios – ne. Atitinkamai koreguoja būsimas rekomendacijas.
2. **Prisitaikymas**: Jei naudotojas anksčiau minėjo nemėgstantis perpildytų vietų, „Travel Agent“ ateityje vengs rekomenduoti populiarias turistines vietas piko valandomis.
3. **Klaidų taisymas**: Jei „Travel Agent“ anksčiau padarė klaidą rezervuodamas, pavyzdžiui, pasiūlė viešbutį, kuriame nebebuvo vietų, jis išmoks prieš teikdamas rekomendacijas atidžiau tikrinti laisvas vietas.

#### Praktinis pavyzdys kūrėjams

Štai supaprastintas pavyzdys, kaip galėtų atrodyti „Travel Agent“ kodas, kuriame taikoma metakognicija:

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

#### Kodėl metakognicija svarbi

- **Savirefleksija**: Agentai gali analizuoti savo veikimą ir nustatyti, ką reikėtų tobulinti.
- **Prisitaikymas**: Agentai gali keisti strategijas, atsižvelgdami į atsiliepimus ir kintančias sąlygas.
- **Klaidų taisymas**: Agentai gali savarankiškai aptikti ir ištaisyti klaidas.
- **Išteklių valdymas**: Agentai gali optimizuoti išteklių, pavyzdžiui, laiko ir skaičiavimo galios, naudojimą.

Taikydamas metakogniciją, „Travel Agent“ gali teikti labiau pritaikytas ir tikslesnes kelionių rekomendacijas, taip pagerindamas bendrą naudotojo patirtį.

---

## 2. Agentų planavimas

Planavimas yra itin svarbi DI agentų elgesio dalis. Jis apima tikslo siekimui reikalingų veiksmų numatymą, atsižvelgiant į dabartinę situaciją, išteklius ir galimas kliūtis.

### Planavimo elementai

- **Dabartinė užduotis**: Aiškiai apibrėžti užduotį.
- **Užduoties atlikimo veiksmai**: Suskirstyti užduotį į įveikiamus veiksmus.
- **Reikalingi ištekliai**: Nustatyti reikalingus išteklius.
- **Patirtis**: Pasitelkti ankstesnę patirtį planuojant.

**Pavyzdys**:
Štai kokių veiksmų „Travel Agent“ turi imtis, kad veiksmingai padėtų naudotojui suplanuoti kelionę:

### „Travel Agent“ veiksmai

1. **Sužinoti naudotojo pageidavimus**
   - Paprašyti naudotojo nurodyti kelionės datas, biudžetą, pomėgius ir konkrečius reikalavimus.
   - Pavyzdžiai: „Kada planuojate keliauti?“ „Koks jūsų biudžetas?“ „Kokia veikla mėgstate užsiimti per atostogas?“

2. **Gauti informaciją**
   - Ieškoti tinkamų kelionių variantų pagal naudotojo pageidavimus.
   - **Skrydžiai**: Ieškoti laisvų skrydžių, atitinkančių naudotojo biudžetą ir pageidaujamas kelionės datas.
   - **Apgyvendinimas**: Rasti viešbučių arba nuomojamų būstų, atitinkančių naudotojo pageidavimus dėl vietos, kainos ir patogumų.
   - **Lankytinos vietos ir restoranai**: Nustatyti populiarias lankytinas vietas, veiklas ir maitinimo įstaigas, atitinkančias naudotojo pomėgius.

3. **Pateikti rekomendacijas**
   - Surinktą informaciją sudėti į asmeninį kelionės planą.
   - Pateikti išsamią informaciją, pavyzdžiui, skrydžių variantus, viešbučių rezervacijas ir siūlomas veiklas, pasirūpinant, kad rekomendacijos atitiktų naudotojo pageidavimus.

4. **Pristatyti naudotojui kelionės planą**
   - Pateikti naudotojui siūlomą kelionės planą peržiūrėti.
   - Pavyzdys: „Štai siūlomas jūsų kelionės į Paryžių planas. Jame pateikiama informacija apie skrydžius, viešbučių rezervacijas ir rekomenduojamų veiklų bei restoranų sąrašas. Praneškite, ką manote!"

5. **Surinkti atsiliepimus**
   - Paprašyti naudotojo pateikti atsiliepimų apie siūlomą kelionės planą.
   - Pavyzdžiai: „Ar jums tinka skrydžių variantai?“ „Ar viešbutis atitinka jūsų poreikius?“ „Ar yra veiklų, kurias norėtumėte įtraukti arba pašalinti?“

6. **Koreguoti atsižvelgiant į atsiliepimus**
   - Pakeisti kelionės planą pagal naudotojo atsiliepimus.
   - Atlikti reikiamus skrydžių, apgyvendinimo ir veiklų rekomendacijų pakeitimus, kad jos geriau atitiktų naudotojo pageidavimus.

7. **Galutinis patvirtinimas**
   - Pateikti naudotojui atnaujintą kelionės planą galutinai patvirtinti.
   - Pavyzdys: „Atlikau pakeitimus pagal jūsų atsiliepimus. Štai atnaujintas kelionės planas. Ar viskas jums tinka?“

8. **Užsakyti ir patvirtinti rezervacijas**
   - Kai naudotojas patvirtins kelionės planą, užsakyti skrydžius, apgyvendinimą ir iš anksto numatytas veiklas.
   - Nusiųsti naudotojui patvirtinimo informaciją.

9. **Teikti nuolatinę pagalbą**
   - Būti pasirengusiam padėti naudotojui atlikti pakeitimus ar pateikti papildomų pageidavimų prieš kelionę ir jos metu.
   - Pavyzdys: „Jei kelionės metu prireiktų papildomos pagalbos, bet kada kreipkitės į mane!"

### Pokalbio pavyzdys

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

## 3. Korekcinė RAG sistema

Pirmiausia išsiaiškinkime, kuo skiriasi RAG įrankis ir išankstinis konteksto įkėlimas

![RAG ir konteksto įkėlimas](../../../translated_images/lt/rag-vs-context.9eae588520c00921.webp)

### Generavimas, papildytas paieška (RAG)

RAG sujungia paieškos sistemą su generatyviniu modeliu. Pateikus užklausą, paieškos sistema iš išorinio šaltinio gauna susijusius dokumentus ar duomenis, o ši gauta informacija naudojama generatyvinio modelio įvesčiai papildyti. Tai padeda modeliui generuoti tikslesnius ir kontekstui aktualesnius atsakymus.

RAG sistemoje agentas iš žinių bazės gauna susijusią informaciją ir pasitelkia ją tinkamiems atsakymams arba veiksmams parengti.

### Korekcinis RAG metodas

Korekcinis RAG metodas taiko RAG būdus klaidoms taisyti ir DI agentų tikslumui didinti. Tai apima:

1. **Raginimo metodas**: Naudoti konkrečius raginimus, kad agentas būtų nukreiptas gauti susijusią informaciją.
2. **Įrankis**: Įdiegti algoritmus ir mechanizmus, leidžiančius agentui įvertinti gautos informacijos aktualumą ir generuoti tikslius atsakymus.
3. **Vertinimas**: Nuolat vertinti agento veikimą ir atlikti pakeitimus, kad padidėtų jo tikslumas bei efektyvumas.

#### Pavyzdys: korekcinis RAG paieškos agente

Panagrinėkime paieškos agentą, kuris, atsakydamas į naudotojų užklausas, gauna informaciją iš žiniatinklio. Korekcinis RAG metodas galėtų apimti:

1. **Raginimo metodas**: Formuluoti paieškos užklausas pagal naudotojo įvestį.
2. **Įrankis**: Naudoti natūraliosios kalbos apdorojimo ir mašininio mokymosi algoritmus paieškos rezultatams reitinguoti ir filtruoti.
3. **Vertinimas**: Analizuoti naudotojų atsiliepimus, kad būtų galima nustatyti ir ištaisyti gautos informacijos netikslumus.

### Korekcinis RAG „Travel Agent“ sistemoje

Korekcinis RAG (Generavimas, papildytas paieška) didina DI gebėjimą gauti ir generuoti informaciją bei taisyti netikslumus. Pažiūrėkime, kaip „Travel Agent“ gali taikyti korekcinį RAG metodą, kad pateiktų tikslesnes ir aktualesnes kelionių rekomendacijas.

Tai apima:

- **Raginimo metodas:** Naudoti konkrečius raginimus, kad agentas būtų nukreiptas gauti susijusią informaciją.
- **Įrankis:** Įdiegti algoritmus ir mechanizmus, leidžiančius agentui įvertinti gautos informacijos aktualumą ir generuoti tikslius atsakymus.
- **Vertinimas:** Nuolat vertinti agento veikimą ir atlikti pakeitimus, kad padidėtų jo tikslumas bei efektyvumas.

#### Korekcinio RAG diegimo „Travel Agent“ sistemoje veiksmai

1. **Pradinė sąveika su naudotoju**
   - „Travel Agent“ išsiaiškina pradinius naudotojo pageidavimus, pavyzdžiui, kelionės tikslą, datas, biudžetą ir pomėgius.
   - Pavyzdys:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Informacijos gavimas**
   - „Travel Agent“ pagal naudotojo pageidavimus gauna informaciją apie skrydžius, apgyvendinimą, lankytinas vietas ir restoranus.
   - Pavyzdys:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Pradinių rekomendacijų generavimas**
   - „Travel Agent“ gautą informaciją panaudoja asmeniniam kelionės planui parengti.
   - Pavyzdys:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Naudotojo atsiliepimų rinkimas**
   - „Travel Agent“ paprašo naudotojo pateikti atsiliepimų apie pradines rekomendacijas.
   - Pavyzdys:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korekcinio RAG procesas**
   - **Raginimo metodas**: „Travel Agent“ pagal naudotojo atsiliepimus suformuluoja naujas paieškos užklausas.
     - Pavyzdys:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Įrankis**: „Travel Agent“ naudoja algoritmus naujiems paieškos rezultatams reitinguoti ir filtruoti, daugiau dėmesio skirdamas jų atitikčiai naudotojo atsiliepimams.
     - Pavyzdys:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vertinimas**: „Travel Agent“ nuolat vertina savo rekomendacijų aktualumą ir tikslumą, analizuodamas naudotojo atsiliepimus ir atlikdamas reikiamus pakeitimus.
     - Pavyzdys:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktinis pavyzdys

Štai supaprastintas Python kodo pavyzdys, kuriame „Travel Agent“ taikomas korekcinis RAG metodas:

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

### Išankstinis konteksto įkėlimas

Išankstinis konteksto įkėlimas – tai svarbaus konteksto ar pagrindinės informacijos įkėlimas į modelį prieš apdorojant užklausą. Tai reiškia, kad modelis nuo pat pradžių turi prieigą prie šios informacijos, todėl gali generuoti geriau pagrįstus atsakymus ir proceso metu neturi gauti papildomų duomenų.

Štai supaprastintas pavyzdys, kaip išankstinis konteksto įkėlimas galėtų atrodyti kelionių agento programoje, parašytoje Python:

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

#### Paaiškinimas

1. **Inicializavimo (`__init__` metodas)**: Klasė `TravelAgent` iš anksto įkelia žodyną su informacija apie populiarias vietas, tokias kaip Paryžius, Tokijas, Niujorkas ir Sidnėjus. Žodyne pateikiama informacija apie kiekvienos vietos šalį, valiutą, kalbą ir pagrindines lankytinas vietas.

2. **Informacijos gavimo (`get_destination_info` metodas)**: Kai naudotojas pateikia užklausą apie konkrečią vietą, `get_destination_info` metodas gauna reikiamą informaciją iš iš anksto įkelto konteksto žodyno.

Iš anksto įkėlus kontekstą, kelionių agento programa gali greitai atsakyti į naudotojų užklausas ir realiuoju laiku negauti šios informacijos iš išorinio šaltinio. Taip programa veikia efektyviau ir greičiau reaguoja.

### Plano pradinis parengimas prieš kartojant

Plano pradinio parengimo tikslas – pradėti turint aiškų uždavinį arba norimą rezultatą. Iš anksto apibrėžęs šį tikslą, modelis gali vadovautis juo viso iteracinio proceso metu. Taip užtikrinama, kad kiekviena iteracija priartintų prie norimo rezultato, o procesas taptų efektyvesnis ir tikslingesnis.

Štai pavyzdys, kaip kelionių agentas galėtų iš anksto parengti kelionės planą pagal tikslą, prieš pradėdamas jį kartoti, naudodamas Python:

### Scenarijus

Kelionių agentas nori suplanuoti klientui pritaikytas atostogas. Tikslas – sudaryti kelionės maršrutą, kuris kuo labiau patenkintų klientą, atsižvelgiant į jo pomėgius ir biudžetą.

### Veiksmai

1. Apibrėžkite kliento pomėgius ir biudžetą.
2. Pagal šiuos pomėgius parenkite pradinį planą.
3. Kartokite procesą, tobulindami planą ir siekdami kuo labiau patenkinti klientą.

#### Python kodas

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

#### Kodo paaiškinimas

1. **Inicializavimo (`__init__` metodas)**: Klasė `TravelAgent` inicijuojama su galimų kelionės vietų sąrašu; kiekviena vieta turi tokius atributus kaip pavadinimas, kaina ir veiklos tipas.

2. **Plano pradinio parengimo (`bootstrap_plan` metodas)**: Šis metodas sudaro pradinį kelionės planą pagal kliento pomėgius ir biudžetą. Jis peržiūri kelionės vietų sąrašą ir įtraukia jas į planą, jei jos atitinka kliento pomėgius ir telpa į biudžetą.

3. **Pomėgių atitikimo (`match_preferences` metodas)**: Šis metodas patikrina, ar kelionės vieta atitinka kliento pomėgius.

4. **Plano iteravimo (`iterate_plan` metodas)**: Šis metodas patobulina pradinį planą, bandydamas kiekvieną jame esančią kelionės vietą pakeisti tinkamesne, atsižvelgdamas į kliento pomėgius ir biudžeto apribojimus.

5. **Kainos apskaičiavimo (`calculate_cost` metodas)**: Šis metodas apskaičiuoja bendrą dabartinio plano kainą, įskaitant galimą naują kelionės vietą.

#### Naudojimo pavyzdys

- **Pradinis planas**: Kelionių agentas sudaro pradinį planą pagal kliento pomėgį lankytis lankytinose vietose ir $2000.
- **Patobulintas planas**: Kelionių agentas kartoja plano sudarymo procesą ir tobulina jį pagal kliento pomėgius bei biudžetą.

Iš anksto parengęs planą pagal aiškų tikslą (pvz., kuo labiau patenkinti klientą) ir kartodamas procesą, kad jį patobulintų, kelionių agentas gali sudaryti klientui pritaikytą ir optimizuotą kelionės maršrutą. Taip užtikrinama, kad kelionės planas nuo pat pradžių atitiktų kliento pomėgius ir biudžetą bei būtų tobulinamas su kiekviena iteracija.

### LLM panaudojimas pakartotiniam reitingavimui ir vertinimui

Didieji kalbos modeliai (LLM) galima naudoti dokumentams ar generuojamiems atsakymams pakartotinai reitinguoti ir vertinti pagal jų aktualumą bei kokybę. Štai kaip tai veikia:

**Informacijos gavimas:** Pradiniu gavimo etapu pagal užklausą atrenkamas galimų dokumentų arba atsakymų rinkinys.

**Pakartotinis reitingavimas:** LLM įvertina šiuos kandidatus ir iš naujo juos surikiuoja pagal aktualumą ir kokybę. Taip užtikrinama, kad pirmiausia būtų pateikta aktualiausia ir kokybiškiausia informacija.

**Vertinimas:** LLM kiekvienam kandidatui priskiria balą, atspindintį jo aktualumą ir kokybę. Tai padeda parinkti naudotojui tinkamiausią atsakymą arba dokumentą.

Panaudojus LLM pakartotiniam reitingavimui ir vertinimui, sistema gali pateikti tikslesnę ir labiau kontekstą atitinkančią informaciją, taip pagerindama bendrą naudotojo patirtį.

Štai pavyzdys, kaip kelionių agentas galėtų panaudoti didįjį kalbos modelį (LLM) kelionės vietoms pakartotinai reitinguoti ir vertinti pagal naudotojo pomėgius, naudojant Python:

#### Scenarijus – kelionė pagal pomėgius

Kelionių agentas nori rekomenduoti klientui tinkamiausias kelionės vietas pagal jo pomėgius. LLM padės iš naujo reitinguoti ir įvertinti kelionės vietas, kad būtų pateikti aktualiausi variantai.

#### Veiksmai:

1. Surinkite naudotojo pomėgius.
2. Gaukite galimų kelionės vietų sąrašą.
3. Naudodami LLM, iš naujo reitinguokite ir įvertinkite kelionės vietas pagal naudotojo pomėgius.

Štai kaip galite atnaujinti ankstesnį pavyzdį, kad jame būtų naudojamos Azure OpenAI paslaugos:

#### Reikalavimai

1. Turite turėti Azure prenumeratą.
2. Sukurkite Azure OpenAI išteklių ir gaukite API raktą.

#### Python kodo pavyzdys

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

#### Kodo paaiškinimas – Preference Booker

1. **Inicializavimas**: Klasė `TravelAgent` inicijuojama su galimų kelionės vietų sąrašu; kiekviena vieta turi tokius atributus kaip pavadinimas ir aprašas.

2. **Rekomendacijų gavimo (`get_recommendations` metodas)**: Šis metodas pagal naudotojo pomėgius sukuria užklausą Azure OpenAI paslaugai ir siunčia HTTP POST užklausą į Azure OpenAI API, kad gautų iš naujo reitinguotas ir įvertintas kelionės vietas.

3. **Užklausos generavimo (`generate_prompt` metodas)**: Šis metodas parengia užklausą Azure OpenAI, įtraukdamas naudotojo pomėgius ir kelionės vietų sąrašą. Užklausa nurodo modeliui iš naujo reitinguoti ir įvertinti kelionės vietas pagal pateiktus pomėgius.

4. **API iškvietimas**: Biblioteka `requests` naudojama HTTP POST užklausai į Azure OpenAI API galinį punktą siųsti. Atsakyme pateikiamos iš naujo reitinguotos ir įvertintos kelionės vietos.

5. **Naudojimo pavyzdys**: Kelionių agentas surenka naudotojo pomėgius (pvz., susidomėjimą lankytinomis vietomis ir įvairialype kultūra) ir pasitelkia Azure OpenAI paslaugą, kad gautų iš naujo reitinguotas ir įvertintas kelionės vietų rekomendacijas.

Nepamirškite pakeisti `your_azure_openai_api_key` savo tikruoju Azure OpenAI API raktu, o `https://your-endpoint.com/...` – tikruoju Azure OpenAI diegimo galinio punkto URL.

Panaudojęs LLM pakartotiniam reitingavimui ir vertinimui, kelionių agentas gali klientams pateikti labiau suasmenintas ir aktualesnes kelionių rekomendacijas, taip pagerindamas bendrą jų patirtį.

### RAG: užklausų formulavimo metodas ar įrankis

Paieška papildytas generavimas (RAG) gali būti naudojamas tiek kaip užklausų formulavimo metodas, tiek kaip įrankis kuriant DI agentus. Supratę šių dviejų naudojimo būdų skirtumą, galėsite veiksmingiau taikyti RAG savo projektuose.

#### RAG kaip užklausų formulavimo metodas

**Kas tai?**

- Kaip užklausų formulavimo metodas, RAG apima konkrečių užklausų ar komandų sudarymą, kad iš didelio dokumentų rinkinio ar duomenų bazės būtų atrinkta aktuali informacija. Ši informacija vėliau naudojama atsakymams arba veiksmams generuoti.

**Kaip tai veikia:**

1. **Suformuluokite užklausas**: Sukurkite gerai struktūruotas užklausas arba komandas, atsižvelgdami į atliekamą užduotį ar naudotojo įvestį.
2. **Gaukite informaciją**: Naudodami užklausas, ieškokite aktualių duomenų esamoje žinių bazėje arba duomenų rinkinyje.
3. **Sugeneruokite atsakymą**: Sujunkite gautą informaciją su generatyvinio DI modeliais, kad sukurtumėte išsamų ir nuoseklų atsakymą.

**Pavyzdys kelionių agento atveju**:

- Naudotojo įvestis: „Noriu aplankyti muziejus Paryžiuje.“
- Užklausa: „Raskite geriausius muziejus Paryžiuje.“
- Gauta informacija: informacija apie Luvro muziejų, Musée d'Orsay ir kt.
- Sugeneruotas atsakymas: „Štai keletas geriausių Paryžiaus muziejų: Luvro muziejus, Musée d'Orsay ir Centre Pompidou.“

#### RAG kaip įrankis

**Kas tai?**

- Kaip įrankis, RAG yra integruota sistema, automatizuojanti informacijos gavimo ir generavimo procesą. Ji padeda kūrėjams įdiegti sudėtingas DI funkcijas, nes nebereikia rankiniu būdu kurti užklausų kiekvienai užklausai.

**Kaip tai veikia:**

1. **Integravimas**: Integruokite RAG į DI agento architektūrą, kad jis galėtų automatiškai atlikti informacijos gavimo ir generavimo užduotis.
2. **Automatizavimas**: Įrankis valdo visą procesą – nuo naudotojo įvesties gavimo iki galutinio atsakymo generavimo – ir kiekvienam etapui nereikia atskirai pateikti užklausų.
3. **Efektyvumas**: Padidina agento našumą, supaprastindamas informacijos gavimo ir generavimo procesą, todėl atsakymai pateikiami greičiau ir tiksliau.

**Pavyzdys kelionių agento atveju**:

- Naudotojo įvestis: „Noriu aplankyti muziejus Paryžiuje.“
- RAG įrankis: automatiškai gauna informaciją apie muziejus ir sugeneruoja atsakymą.
- Sugeneruotas atsakymas: „Štai keletas geriausių Paryžiaus muziejų: Luvro muziejus, Musée d'Orsay ir Centre Pompidou.“

### Palyginimas

| Aspektas                 | Užklausų formulavimo metodas                                        | Įrankis                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Rankinis ar automatinis**| Kiekvienai užklausai rankiniu būdu sudaromos užklausos.               | Automatizuotas informacijos gavimo ir generavimo procesas.       |
| **Valdymas**            | Suteikia daugiau galimybių valdyti informacijos gavimo procesą.             | Supaprastina ir automatizuoja informacijos gavimą bei generavimą.|
| **Lankstumas**        | Leidžia kurti pagal konkrečius poreikius pritaikytas užklausas.      | Veiksmingesnis didelio masto diegimams.       |
| **Sudėtingumas**         | Reikia kurti ir koreguoti užklausas.                  | Lengviau integruoti į DI agento architektūrą. |

### Praktiniai pavyzdžiai

**Užklausų formulavimo metodo pavyzdys:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Įrankio pavyzdys:**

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

### Aktualumo vertinimas

Aktualumo vertinimas yra itin svarbus DI agento veikimo aspektas. Jis padeda užtikrinti, kad agento gauta ir sugeneruota informacija būtų tinkama, tiksli ir naudinga naudotojui. Aptarkime, kaip vertinti DI agentų pateikiamos informacijos aktualumą, įskaitant praktinius pavyzdžius ir metodus.

#### Pagrindinės aktualumo vertinimo sąvokos

1. **Konteksto supratimas**:
   - Agentas turi suprasti naudotojo užklausos kontekstą, kad galėtų gauti ir generuoti aktualią informaciją.
   - Pavyzdys: jei naudotojas klausia „geriausi restoranai Paryžiuje“, agentas turėtų atsižvelgti į naudotojo pomėgius, pavyzdžiui, virtuvės tipą ir biudžetą.

2. **Tikslumas**:
   - Agento pateikiama informacija turi būti faktiškai teisinga ir naujausia.
   - Pavyzdys: rekomenduoti šiuo metu veikiančius, gerai įvertintus restoranus, o ne pasenusius ar uždarytus variantus.

3. **Naudotojo ketinimas**:
   - Agentas turėtų nustatyti, ko naudotojas siekia pateikdamas užklausą, kad galėtų pateikti aktualiausią informaciją.
   - Pavyzdys: jei naudotojas klausia apie „nebrangius viešbučius“, agentas turėtų teikti pirmenybę prieinamų kainų variantams.

4. **Grįžtamojo ryšio ciklas**:
   - Nuolatinis naudotojų atsiliepimų rinkimas ir analizavimas padeda agentui tobulinti aktualumo vertinimo procesą.
   - Pavyzdys: atsižvelgti į naudotojų ankstesnių rekomendacijų įvertinimus ir atsiliepimus, kad būtų galima pagerinti būsimus atsakymus.

#### Praktiniai aktualumo vertinimo metodai

1. **Aktualumo balų skyrimas**:
   - Kiekvienam gautam elementui skirkite aktualumo balą pagal tai, kaip gerai jis atitinka naudotojo užklausą ir pomėgius.
   - Pavyzdys:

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

2. **Filtravimas ir reitingavimas**:
   - Pašalinkite neaktualius elementus, o likusius surikiuokite pagal jų aktualumo balus.
   - Pavyzdys:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Natūraliosios kalbos apdorojimas (NLP)**:
   - Naudokite NLP metodus, kad suprastumėte naudotojo užklausą ir gautumėte aktualią informaciją.
   - Pavyzdys:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Naudotojų atsiliepimų integravimas**:
   - Rinkite naudotojų atsiliepimus apie pateiktas rekomendacijas ir naudokite juos būsimiems aktualumo vertinimams koreguoti.
   - Pavyzdys:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Pavyzdys: aktualumo vertinimas kelionių agente

Štai praktinis pavyzdys, kaip Travel Agent gali įvertinti kelionių rekomendacijų aktualumą:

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

### Paieška pagal ketinimą

Paieška pagal ketinimą apima naudotojo užklausos pagrindinio tikslo ar siekio supratimą ir interpretavimą, kad būtų galima rasti bei generuoti kuo aktualesnę ir naudingesnę informaciją. Taikant šį metodą neapsiribojama vien raktinių žodžių atitikmenų paieška – stengiamasi suprasti tikruosius naudotojo poreikius ir kontekstą.

#### Pagrindinės paieškos pagal ketinimą sąvokos

1. **Naudotojo ketinimo supratimas**:
   - Naudotojo ketinimą galima suskirstyti į tris pagrindinius tipus: informacinį, navigacinį ir transakcinį.
     - **Informacinis ketinimas**: Naudotojas ieško informacijos apie temą (pvz., „Kokie yra geriausi Paryžiaus muziejai?“).
     - **Navigacinis ketinimas**: Naudotojas nori patekti į konkrečią svetainę ar puslapį (pvz., „Oficiali Luvro muziejaus svetainė“).
     - **Transakcinis ketinimas**: Naudotojas siekia atlikti operaciją, pavyzdžiui, užsisakyti skrydį arba ką nors nusipirkti (pvz., „Užsisakyti skrydį į Paryžių“).

2. **Konteksto supratimas**:
   - Naudotojo užklausos konteksto analizė padeda tiksliai nustatyti jo ketinimą. Reikia atsižvelgti į ankstesnius pokalbius, naudotojo pomėgius ir konkrečią dabartinės užklausos informaciją.

3. **Natūraliosios kalbos apdorojimas (NLP)**:
   - Naudotojų pateiktoms natūraliosios kalbos užklausoms suprasti ir interpretuoti naudojami NLP metodai. Jie apima tokias užduotis kaip esybių atpažinimas, nuotaikų analizė ir užklausų analizavimas.

4. **Suasmeninimas**:
   - Paieškos rezultatų suasmeninimas pagal naudotojo istoriją, pomėgius ir atsiliepimus padidina gaunamos informacijos aktualumą.

#### Praktinis pavyzdys: paieška pagal ketinimą kelionių agente

Pateiksime Travel Agent pavyzdį ir pažiūrėsime, kaip galima įgyvendinti paiešką pagal ketinimą.

1. **Naudotojo nuostatų rinkimas**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Naudotojo ketinimų supratimas**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Konteksto suvokimas**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Paieška ir rezultatų personalizavimas**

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

5. **Naudojimo pavyzdys**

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

## 4. Kodo generavimas kaip įrankis

Kodą generuojantys agentai naudoja DI modelius kodui rašyti ir vykdyti, taip spręsdami sudėtingas problemas ir automatizuodami užduotis.

### Kodą generuojantys agentai

Kodą generuojantys agentai naudoja generatyvinio DI modelius kodui rašyti ir vykdyti. Šie agentai gali spręsti sudėtingas problemas, automatizuoti užduotis ir teikti vertingų įžvalgų, generuodami bei vykdydami įvairiomis programavimo kalbomis parašytą kodą.

#### Praktinis pritaikymas

1. **Automatizuotas kodo generavimas**: Generuokite kodo fragmentus konkrečioms užduotims, pavyzdžiui, duomenų analizei, žiniatinklio duomenų rinkimui ar mašininiam mokymuisi.
2. **SQL kaip RAG**: Naudokite SQL užklausas duomenims iš duomenų bazių gauti ir apdoroti.
3. **Problemų sprendimas**: Kurkite ir vykdykite kodą konkrečioms problemoms spręsti, pavyzdžiui, algoritmams optimizuoti ar duomenims analizuoti.

#### Pavyzdys: duomenų analizės kodą generuojantis agentas

Įsivaizduokite, kad kuriate kodą generuojantį agentą. Štai kaip jis galėtų veikti:

1. **Užduotis**: Išanalizuoti duomenų rinkinį ir nustatyti tendencijas bei dėsningumus.
2. **Veiksmai**:
   - Įkelti duomenų rinkinį į duomenų analizės įrankį.
   - Generuoti SQL užklausas duomenims filtruoti ir agreguoti.
   - Vykdyti užklausas ir gauti rezultatus.
   - Naudoti rezultatus vizualizacijoms ir įžvalgoms generuoti.
3. **Reikalingi ištekliai**: Prieiga prie duomenų rinkinio, duomenų analizės įrankiai ir SQL galimybės.
4. **Patirtis**: Naudoti ankstesnės analizės rezultatus būsimų analizių tikslumui ir aktualumui pagerinti.

### Pavyzdys: kelionių agentui skirtas kodą generuojantis agentas

Šiame pavyzdyje sukursime kodą generuojantį agentą „Travel Agent“, kuris padės naudotojams planuoti keliones, generuodamas ir vykdydamas kodą. Šis agentas gali atlikti tokias užduotis kaip kelionių variantų paieška, rezultatų filtravimas ir maršruto sudarymas naudojant generatyvinį DI.

#### Kodą generuojančio agento apžvalga

1. **Naudotojo nuostatų rinkimas**: Renka naudotojo pateiktą informaciją, pavyzdžiui, kelionės tikslą, datas, biudžetą ir pomėgius.
2. **Kodo duomenims gauti generavimas**: Generuoja kodo fragmentus skrydžių, viešbučių ir lankytinų vietų duomenims gauti.
3. **Sugeneruoto kodo vykdymas**: Vykdo sugeneruotą kodą, kad gautų naujausią informaciją.
4. **Kelionės plano sudarymas**: Surinktus duomenis sujungia į personalizuotą kelionės planą.
5. **Koregavimas pagal atsiliepimus**: Gauna naudotojo atsiliepimus ir, jei reikia, iš naujo generuoja kodą, kad patikslintų rezultatus.

#### Įgyvendinimas žingsnis po žingsnio

1. **Naudotojo nuostatų rinkimas**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Kodo duomenims gauti generavimas**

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

3. **Sugeneruoto kodo vykdymas**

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

4. **Kelionės plano sudarymas**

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

5. **Koregavimas pagal atsiliepimus**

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

### Aplinkos suvokimo ir samprotavimo panaudojimas

Užklausų generavimo procesą galima patobulinti pasitelkiant lentelės schemą, aplinkos suvokimą ir samprotavimą.

Štai pavyzdys, kaip tai galima padaryti:

1. **Schemos supratimas**: Sistema supras lentelės schemą ir pasinaudos šia informacija, kad užklausų generavimas būtų pagrįstas schema.
2. **Koregavimas pagal atsiliepimus**: Sistema koreguos naudotojo nuostatas pagal atsiliepimus ir nustatys, kuriuos schemos laukus reikia atnaujinti.
3. **Užklausų generavimas ir vykdymas**: Sistema generuos ir vykdys užklausas, kad pagal naujas nuostatas gautų atnaujintus skrydžių ir viešbučių duomenis.

Štai atnaujintas Python kodo pavyzdys, kuriame įgyvendintos šios sąvokos:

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

#### Paaiškinimas – užsakymas pagal atsiliepimus

1. **Schemos suvokimas**: Žodynas `schema` apibrėžia, kaip reikėtų koreguoti nuostatas pagal atsiliepimus. Jame yra tokie laukai kaip `favorites` ir `avoid`, su atitinkamais koregavimais.
2. **Nuostatų koregavimas (`adjust_based_on_feedback` metodas)**: Šis metodas koreguoja nuostatas pagal naudotojo atsiliepimus ir schemą.
3. **Aplinkos nulemti koregavimai (`adjust_based_on_environment` metodas)**: Šis metodas pritaiko koregavimus pagal schemą ir atsiliepimus.
4. **Užklausų generavimas ir vykdymas**: Sistema generuoja kodą, kad pagal pakoreguotas nuostatas gautų atnaujintus skrydžių ir viešbučių duomenis, ir imituoja šių užklausų vykdymą.
5. **Kelionės plano sudarymas**: Sistema sudaro atnaujintą kelionės planą pagal naujus skrydžių, viešbučių ir lankytinų vietų duomenis.

Pritaikius sistemą prie aplinkos ir leidus jai samprotauti pagal schemą, galima generuoti tikslesnes ir aktualesnes užklausas, todėl kelionių rekomendacijos bus geresnės, o naudotojo patirtis – labiau suasmeninta.

### SQL naudojimas kaip papildyta informacija generavimo technika (RAG) technika

SQL (Struktūrinė užklausų kalba) yra galingas įrankis darbui su duomenų bazėmis. Naudojant SQL kaip papildyta informacija generavimo (RAG) metodo dalį, SQL gali gauti iš duomenų bazių aktualius duomenis, kuriais DI agentai gali pagrįsti ir generuoti atsakymus ar veiksmus. Panagrinėkime, kaip SQL galima naudoti kaip RAG techniką „Travel Agent“ kontekste.

#### Pagrindinės sąvokos

1. **Sąveika su duomenų baze**:
   - SQL naudojama duomenų bazėms teikti užklausas, aktualiai informacijai gauti ir duomenims apdoroti.
   - Pavyzdys: skrydžių informacijos, viešbučių duomenų ir lankytinų vietų paieška kelionių duomenų bazėje.

2. **Integravimas su RAG**:
   - SQL užklausos generuojamos pagal naudotojo įvestį ir nuostatas.
   - Gauti duomenys vėliau naudojami personalizuotoms rekomendacijoms ar veiksmams generuoti.

3. **Dinaminis užklausų generavimas**:
   - DI agentas generuoja dinamines SQL užklausas pagal kontekstą ir naudotojo poreikius.
   - Pavyzdys: SQL užklausų pritaikymas rezultatams filtruoti pagal biudžetą, datas ir pomėgius.

#### Pritaikymas

- **Automatizuotas kodo generavimas**: Generuokite kodo fragmentus konkrečioms užduotims.
- **SQL kaip RAG**: Naudokite SQL užklausas duomenims apdoroti.
- **Problemų sprendimas**: Kurkite ir vykdykite kodą problemoms spręsti.

**Pavyzdys**:
Duomenų analizės agentas:

1. **Užduotis**: Išanalizuoti duomenų rinkinį ir rasti tendencijas.
2. **Veiksmai**:
   - Įkelti duomenų rinkinį.
   - Generuoti SQL užklausas duomenims filtruoti.
   - Vykdyti užklausas ir gauti rezultatus.
   - Generuoti vizualizacijas ir įžvalgas.
3. **Ištekliai**: Prieiga prie duomenų rinkinio, SQL galimybės.
4. **Patirtis**: Naudoti ankstesnius rezultatus būsimoms analizėms tobulinti.

#### Praktinis pavyzdys: SQL naudojimas „Travel Agent“

1. **Naudotojo nuostatų rinkimas**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL užklausų generavimas**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL užklausų vykdymas**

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

4. **Rekomendacijų generavimas**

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

#### SQL užklausų pavyzdžiai

1. **Skrydžio užklausa**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Viešbučio užklausa**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Lankytinos vietos užklausa**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Naudodami SQL kaip papildyta informacija generavimo (RAG) metodo dalį, DI agentai, tokie kaip „Travel Agent“, gali dinamiškai gauti ir panaudoti aktualius duomenis, kad pateiktų tikslias ir personalizuotas rekomendacijas.

### Metakognicijos pavyzdys

Norėdami pademonstruoti metakognicijos įgyvendinimą, sukurkime paprastą agentą, kuris *apmąsto savo sprendimų priėmimo procesą* spręsdamas problemą. Šiame pavyzdyje sukursime sistemą, kurioje agentas bando parinkti optimalų viešbutį, o tada įvertina savo samprotavimus ir pakeičia strategiją, kai suklysta arba pasirenka ne patį geriausią variantą.

Imituosime tai paprastu pavyzdžiu, kuriame agentas renkasi viešbučius pagal kainos ir kokybės derinį, tačiau „apmąsto“ savo sprendimus ir atitinkamai juos koreguoja.

#### Kaip tai iliustruoja metakogniciją:

1. **Pradinis sprendimas**: Agentas pasirinks pigiausią viešbutį, neatsižvelgdamas į kokybės įtaką.
2. **Apmąstymas ir įvertinimas**: Po pirminio pasirinkimo agentas, remdamasis naudotojų atsiliepimais, patikrins, ar viešbutis nėra „prastas“ pasirinkimas. Jei paaiškės, kad viešbučio kokybė buvo pernelyg žema, jis apmąstys savo samprotavimus.
3. **Strategijos koregavimas**: Agentas, remdamasis savo apmąstymais, koreguoja strategiją ir pereina nuo „pigiausio“ prie „highest_quality“, taip pagerindamas savo sprendimų priėmimo procesą būsimose iteracijose.

Štai pavyzdys:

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

#### Agentų metakognityviniai gebėjimai

Svarbiausia čia yra agento gebėjimas:
- Įvertinti ankstesnius pasirinkimus ir sprendimų priėmimo procesą.
- Koreguoti strategiją remiantis tais apmąstymais, t. y. taikyti metakogniciją.

Tai paprasta metakognicijos forma, kai sistema gali koreguoti savo samprotavimo procesą, remdamasi vidiniais atsiliepimais.

### Išvada

Metakognicija yra galingas įrankis, galintis gerokai išplėsti DI agentų galimybes. Įtraukdami metakognityvinius procesus galite kurti išmanesnius, lengviau prisitaikančius ir efektyvesnius agentus. Pasinaudokite papildomais ištekliais ir toliau tyrinėkite įdomų DI agentų metakognicijos pasaulį.

### Turite daugiau klausimų apie metakognicijos projektavimo šabloną?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijose bei gaukite atsakymus į klausimus apie DI agentus.

## Ankstesnė pamoka

[Kelių agentų projektavimo šablonas](../08-multi-agent/README.md)

## Kita pamoka

[DI agentai gamybinėje aplinkoje](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->