[![Kelių agentų projektavimas](../../../translated_images/lt/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_
# Metakognicija DI agentuose

## Įvadas

[Python užrašinė](./code_samples/09-python-agent-framework.ipynb) veikia „Foundry“ projekte, naudojant jūsų prisijungimą per CLI. Vadovaukitės [kurso sąrankos instrukcijomis](../00-course-setup/README.md#verify-your-setup); API rakto, pateikto atskirame toliau esančiame pavyzdyje, užrašinei nereikia.

Sveiki atvykę į pamoką apie metakogniciją DI agentuose! Šis skyrius skirtas pradedantiesiems, norintiems sužinoti, kaip DI agentai gali apmąstyti savo mąstymo procesus. Baigę šią pamoką suprasite pagrindines sąvokas ir turėsite praktinių pavyzdžių, kuriuos galėsite pritaikyti kurdami DI agentus su metakognicijos galimybėmis.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

1. Suprasti samprotavimo ciklų poveikį agentų apibrėžimams.
2. Naudoti planavimo ir vertinimo metodus, kad padėtumėte agentams pasitaisyti patiems.
3. Kurti savo agentus, galinčius manipuliuoti kodu užduotims atlikti.

## Įvadas į metakogniciją

Metakognicija – tai aukštesnio lygmens kognityviniai procesai, apimantys mąstymą apie savo mąstymą. DI agentams tai reiškia gebėjimą įvertinti ir pakoreguoti savo veiksmus, remiantis savimone ir ankstesne patirtimi. Metakognicija arba „mąstymas apie mąstymą“ yra svarbi agentinio DI sistemų kūrimo sąvoka. Ji apima DI sistemų gebėjimą suvokti savo vidinius procesus, juos stebėti, reguliuoti ir atitinkamai pritaikyti savo elgseną. Panašiai kaip ir mes, kai perprantame situaciją arba nagrinėjame problemą. Ši savimonė gali padėti DI sistemoms priimti geresnius sprendimus, pastebėti klaidas ir ilgainiui pagerinti savo veikimą – vėl susiedama tai su Tiuringo testu ir diskusijomis apie tai, ar DI užvaldys pasaulį.

Agentinio DI sistemų kontekste metakognicija gali padėti spręsti keletą iššūkių, pavyzdžiui:
- Skaidrumas: užtikrinti, kad DI sistemos galėtų paaiškinti savo samprotavimus ir sprendimus.
- Samprotavimas: sustiprinti DI sistemų gebėjimą apibendrinti informaciją ir priimti pagrįstus sprendimus.
- Prisitaikymas: suteikti DI sistemoms galimybę prisitaikyti prie naujos aplinkos ir besikeičiančių sąlygų.
- Suvokimas: pagerinti DI sistemų tikslumą atpažįstant ir interpretuojant aplinkos duomenis.

### Kas yra metakognicija?

Metakognicija arba „mąstymas apie mąstymą“ yra aukštesnio lygmens kognityvinis procesas, apimantis savo kognityvinių procesų savimonę ir savireguliaciją. DI srityje metakognicija leidžia agentams įvertinti ir pritaikyti savo strategijas bei veiksmus, taip pagerinant gebėjimą spręsti problemas ir priimti sprendimus. Suprasdami metakogniciją galite kurti DI agentus, kurie yra ne tik išmanesni, bet ir lengviau prisitaiko bei veikia efektyviau. Esant tikrai metakognicijai, DI aiškiai samprotautų apie savo pačios samprotavimus.

Pavyzdys: „Pirmenybę teikiau pigesniems skrydžiams, nes… Galbūt praleidžiu tiesioginius skrydžius, tad patikrinsiu dar kartą.“
Stebima, kaip ir kodėl buvo pasirinktas konkretus maršrutas.
- Pastebima, kad klaidų padaryta per daug pasikliovus praėjusio karto naudotojo pageidavimais, todėl keičiama ne tik galutinė rekomendacija, bet ir sprendimų priėmimo strategija.
- Nustatomi pasikartojantys dėsningumai, pavyzdžiui: „Kai tik naudotojas pasako „per daug žmonių“, turėčiau ne tik pašalinti tam tikras lankytinas vietas, bet ir įvertinti, ar mano „populiariausių lankytinų vietų“ atrankos metodas nėra ydingas, jei visada rikiuoju pagal populiarumą.“

### Metakognicijos svarba DI agentuose

Metakognicija yra labai svarbi kuriant DI agentus dėl kelių priežasčių:

![Metakognicijos svarba](../../../translated_images/lt/importance-of-metacognition.b381afe9aae352f7.webp)

- Savirefleksija: agentai gali įvertinti savo veikimą ir nustatyti, ką reikėtų tobulinti.
- Gebėjimas prisitaikyti: agentai gali keisti savo strategijas, remdamiesi ankstesne patirtimi ir besikeičiančia aplinka.
- Klaidų taisymas: agentai gali savarankiškai aptikti ir ištaisyti klaidas, todėl rezultatai tampa tikslesni.
- Išteklių valdymas: agentai gali optimizuoti išteklių, pavyzdžiui, laiko ir skaičiavimo galios, naudojimą planuodami ir vertindami savo veiksmus.

## DI agento komponentai

Prieš nagrinėjant metakognityvinius procesus, svarbu suprasti pagrindinius DI agento komponentus. DI agentą paprastai sudaro:

- Asmenybė: agento asmenybė ir savybės, apibrėžiančios, kaip jis sąveikauja su naudotojais.
- Įrankiai: agento galimybės ir funkcijos.
- Įgūdžiai: agento turimos žinios ir kompetencija.

Šie komponentai veikia kartu ir sudaro „kompetencijų vienetą“, galintį atlikti konkrečias užduotis.

**Pavyzdys**:
Įsivaizduokite kelionių agentą – agento paslaugą, kuri ne tik suplanuoja jūsų atostogas, bet ir koreguoja maršrutą pagal realiojo laiko duomenis bei ankstesnę klientų kelionių patirtį.

### Pavyzdys: metakognicija kelionių agento paslaugoje

Įsivaizduokite, kad kuriate DI pagrįstą kelionių agento paslaugą. Šis agentas „Travel Agent“ padeda naudotojams planuoti atostogas. Kad būtų galima pasitelkti metakogniciją, „Travel Agent“ turi įvertinti ir koreguoti savo veiksmus, remdamasis savimone ir ankstesne patirtimi. Štai kaip galėtų pasireikšti metakognicija:

#### Dabartinė užduotis

Dabartinė užduotis – padėti naudotojui suplanuoti kelionę į Paryžių.

#### Užduoties atlikimo žingsniai

1. **Išsiaiškinti naudotojo pageidavimus**: paklausti naudotojo apie kelionės datas, biudžetą, pomėgius (pvz., muziejus, virtuvę, apsipirkimą) ir konkrečius poreikius.
2. **Surinkti informaciją**: ieškoti naudotojo pageidavimus atitinkančių skrydžių, apgyvendinimo vietų, lankytinų objektų ir restoranų.
3. **Pateikti rekomendacijas**: pasiūlyti asmeninį kelionės planą su skrydžių informacija, viešbučio rezervacijomis ir siūlomomis veiklomis.
4. **Koreguoti pagal atsiliepimus**: paprašyti naudotojo įvertinti rekomendacijas ir atlikti reikiamus pakeitimus.

#### Reikalingi ištekliai

- Prieiga prie skrydžių ir viešbučių rezervavimo duomenų bazių.
- Informacija apie Paryžiaus lankytinas vietas ir restoranus.
- Ankstesnių sąveikų metu gauti naudotojų atsiliepimų duomenys.

#### Patirtis ir savirefleksija

„Travel Agent“ naudoja metakogniciją savo veikimui įvertinti ir mokytis iš ankstesnės patirties. Pavyzdžiui:

1. **Naudotojų atsiliepimų analizė**: „Travel Agent“ peržiūri naudotojų atsiliepimus ir nustato, kurios rekomendacijos jiems patiko, o kurios – ne. Atitinkamai koreguoja būsimus pasiūlymus.
2. **Gebėjimas prisitaikyti**: jei naudotojas anksčiau minėjo, kad nemėgsta perpildytų vietų, ateityje „Travel Agent“ vengs rekomenduoti populiarias turistines vietas piko valandomis.
3. **Klaidų taisymas**: jei „Travel Agent“ anksčiau suklydo rezervuodamas, pavyzdžiui, pasiūlė jau užimtą viešbutį, jis išmoksta nuodugniau patikrinti užimtumą prieš pateikdamas rekomendacijas.

#### Praktinis pavyzdys kūrėjams

Štai supaprastintas pavyzdys, kaip galėtų atrodyti „Travel Agent“ kodas, naudojantis metakogniciją:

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

- **Savirefleksija**: agentai gali analizuoti savo veikimą ir nustatyti, ką reikėtų tobulinti.
- **Gebėjimas prisitaikyti**: agentai gali keisti strategijas, atsižvelgdami į atsiliepimus ir besikeičiančias sąlygas.
- **Klaidų taisymas**: agentai gali savarankiškai aptikti ir ištaisyti klaidas.
- **Išteklių valdymas**: agentai gali optimizuoti išteklių, pavyzdžiui, laiko ir skaičiavimo galios, naudojimą.

Pasitelkęs metakogniciją, „Travel Agent“ gali teikti labiau pritaikytas ir tikslesnes kelionių rekomendacijas, taip pagerindamas bendrą naudotojo patirtį.

---

## 2. Agentų planavimas

Planavimas yra esminė DI agento elgsenos dalis. Jis apima tikslo siekimui reikalingų veiksmų išdėstymą, atsižvelgiant į esamą situaciją, išteklius ir galimas kliūtis.

### Planavimo elementai

- **Dabartinė užduotis**: aiškiai apibrėžti užduotį.
- **Užduoties atlikimo žingsniai**: suskaidyti užduotį į įveikiamus žingsnius.
- **Reikalingi ištekliai**: nustatyti būtinus išteklius.
- **Patirtis**: planuojant pasinaudoti ankstesne patirtimi.

**Pavyzdys**:
Štai kokių veiksmų turi imtis „Travel Agent“, kad veiksmingai padėtų naudotojui suplanuoti kelionę:

### „Travel Agent“ veiksmai

1. **Išsiaiškinti naudotojo pageidavimus**
   - Paklausti naudotojo apie kelionės datas, biudžetą, pomėgius ir konkrečius poreikius.
   - Pavyzdžiai: „Kada planuojate keliauti?“ „Koks jūsų biudžetas?“ „Kokios veiklos jums patinka per atostogas?“

2. **Surinkti informaciją**
   - Ieškoti tinkamų kelionės variantų pagal naudotojo pageidavimus.
   - **Skrydžiai**: ieškoti laisvų skrydžių, atitinkančių naudotojo biudžetą ir pageidaujamas kelionės datas.
   - **Apgyvendinimas**: rasti viešbučių ar nuomojamų būstų, atitinkančių naudotojo vietos, kainos ir patogumų pageidavimus.
   - **Lankytinos vietos ir restoranai**: nustatyti populiarius lankytinus objektus, veiklas ir maitinimo įstaigas, atitinkančias naudotojo pomėgius.

3. **Pateikti rekomendacijas**
   - Surinktą informaciją sudėti į asmeninį kelionės planą.
   - Pateikti skrydžių variantų, viešbučių rezervacijų ir siūlomų veiklų informaciją, rekomendacijas pritaikant naudotojo pageidavimams.

4. **Pristatyti naudotojui kelionės planą**
   - Pasidalyti siūlomu kelionės planu, kad naudotojas jį peržiūrėtų.
   - Pavyzdys: „Štai siūlomas jūsų kelionės į Paryžių planas. Jame pateikiama informacija apie skrydžius, viešbučių rezervacijas ir rekomenduojamų veiklų bei restoranų sąrašas. Praneškite, ką manote!“

5. **Surinkti atsiliepimus**
   - Paprašyti naudotojo pateikti atsiliepimų apie siūlomą kelionės planą.
   - Pavyzdžiai: „Ar jums tinka skrydžių variantai?“ „Ar viešbutis atitinka jūsų poreikius?“ „Ar norėtumėte įtraukti arba pašalinti kokių nors veiklų?“

6. **Koreguoti pagal atsiliepimus**
   - Pakeisti kelionės planą pagal naudotojo atsiliepimus.
   - Atlikti reikiamus skrydžių, apgyvendinimo ir veiklų rekomendacijų pakeitimus, kad jos labiau atitiktų naudotojo pageidavimus.

7. **Galutinis patvirtinimas**
   - Pateikti naudotojui atnaujintą kelionės planą galutiniam patvirtinimui.
   - Pavyzdys: „Atlikau pakeitimus pagal jūsų atsiliepimus. Štai atnaujintas kelionės planas. Ar viskas atrodo gerai?“

8. **Rezervuoti ir patvirtinti**
   - Kai naudotojas patvirtina kelionės planą, rezervuoti skrydžius, apgyvendinimą ir visas iš anksto suplanuotas veiklas.
   - Nusiųsti naudotojui patvirtinimo informaciją.

9. **Teikti nuolatinę pagalbą**
   - Būti pasirengusiam padėti naudotojui atlikti pakeitimus ar patenkinti papildomus prašymus prieš kelionę ir jos metu.
   - Pavyzdys: „Jei kelionės metu prireiktų papildomos pagalbos, bet kada kreipkitės į mane!“

### Sąveikos pavyzdys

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

Pirmiausia išsiaiškinkime, kuo skiriasi RAG įrankis ir išankstinis konteksto įkėlimas.

![RAG ir konteksto įkėlimas](../../../translated_images/lt/rag-vs-context.9eae588520c00921.webp)

### Generavimas, papildytas paieška (RAG)

RAG sujungia informacijos paieškos sistemą su generatyviniu modeliu. Pateikus užklausą, paieškos sistema gauna aktualius dokumentus ar duomenis iš išorinio šaltinio, o ši gauta informacija panaudojama generatyvinio modelio įvesčiai papildyti. Tai padeda modeliui generuoti tikslesnius ir kontekstui aktualesnius atsakymus.

RAG sistemoje agentas gauna aktualią informaciją iš žinių bazės ir naudoja ją tinkamiems atsakymams ar veiksmams generuoti.

### Korekcinis RAG metodas

Korekcinio RAG metodo tikslas – naudoti RAG metodus klaidoms taisyti ir DI agentų tikslumui gerinti. Tai apima:

1. **Užklausų formavimo būdas**: naudoti konkrečias užklausas, kad agentas būtų nukreiptas ieškoti aktualios informacijos.
2. **Įrankis**: įgyvendinti algoritmus ir mechanizmus, leidžiančius agentui įvertinti gautos informacijos aktualumą ir generuoti tikslius atsakymus.
3. **Vertinimas**: nuolat vertinti agento veikimą ir atlikti pakeitimus, kad būtų pagerintas jo tikslumas ir efektyvumas.

#### Pavyzdys: korekcinis RAG paieškos agente

Panagrinėkime paieškos agentą, kuris gauna informaciją iš žiniatinklio atsakydamas į naudotojų užklausas. Korekcinis RAG metodas galėtų apimti:

1. **Užklausų formavimo būdas**: formuluoti paieškos užklausas pagal naudotojo įvestį.
2. **Įrankis**: naudoti natūraliosios kalbos apdorojimo ir mašininio mokymosi algoritmus paieškos rezultatams reitinguoti ir filtruoti.
3. **Vertinimas**: analizuoti naudotojų atsiliepimus, kad būtų galima nustatyti ir ištaisyti gautos informacijos netikslumus.

### Korekcinis RAG „Travel Agent“ sistemoje

Korekcinis RAG (generavimas, papildytas paieška) pagerina DI gebėjimą gauti ir generuoti informaciją, kartu taisant netikslumus. Pažiūrėkime, kaip „Travel Agent“ gali pasitelkti korekcinį RAG metodą ir pateikti tikslesnes bei aktualesnes kelionių rekomendacijas.

Tai apima:

- **Užklausų formavimo būdas:** naudoti konkrečias užklausas, kad agentas būtų nukreiptas ieškoti aktualios informacijos.
- **Įrankis:** įgyvendinti algoritmus ir mechanizmus, leidžiančius agentui įvertinti gautos informacijos aktualumą ir generuoti tikslius atsakymus.
- **Vertinimas:** nuolat vertinti agento veikimą ir atlikti pakeitimus, kad būtų pagerintas jo tikslumas ir efektyvumas.

#### Korekcinio RAG įgyvendinimo „Travel Agent“ sistemoje žingsniai

1. **Pradinė sąveika su naudotoju**
   - „Travel Agent“ surenka pradinius naudotojo pageidavimus, pavyzdžiui, kelionės tikslą, datas, biudžetą ir pomėgius.
   - Pavyzdys:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Informacijos paieška**
   - „Travel Agent“ pagal naudotojo pageidavimus ieško informacijos apie skrydžius, apgyvendinimą, lankytinas vietas ir restoranus.
   - Pavyzdys:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Pradinių rekomendacijų generavimas**
   - „Travel Agent“ naudoja rastą informaciją asmeniniam kelionės planui parengti.
   - Pavyzdys:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Naudotojo atsiliepimų rinkimas**
   - „Travel Agent“ prašo naudotojo pateikti atsiliepimų apie pradines rekomendacijas.
   - Pavyzdys:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korekcinio RAG procesas**
   - **Užklausų formavimo būdas**: „Travel Agent“ pagal naudotojo atsiliepimus suformuluoja naujas paieškos užklausas.
     - Pavyzdys:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Įrankis**: „Travel Agent“ naudoja algoritmus naujiems paieškos rezultatams reitinguoti ir filtruoti, išskirdamas jų aktualumą pagal naudotojo atsiliepimus.
     - Pavyzdys:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Vertinimas**: „Travel Agent“ nuolat vertina rekomendacijų aktualumą ir tikslumą, analizuodamas naudotojų atsiliepimus ir atlikdamas reikiamus pakeitimus.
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

Išankstinis konteksto įkėlimas apima modeliui aktualaus konteksto arba foninės informacijos įkėlimą prieš apdorojant užklausą. Tai reiškia, kad modelis turi prieigą prie šios informacijos nuo pat pradžių, todėl gali pateikti labiau pagrįstus atsakymus ir proceso metu nebereikia gauti papildomų duomenų.

Štai supaprastintas pavyzdys, kaip galėtų atrodyti išankstinis konteksto įkėlimas kelionių agento programoje, sukurtoje naudojant Python:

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

1. **Inicializavimas (`__init__` metodas)**: `TravelAgent` klasė iš anksto įkelia žodyną, kuriame pateikiama informacija apie populiarias vietas, tokias kaip Paryžius, Tokijas, Niujorkas ir Sidnėjus. Šiame žodyne pateikiama informacija apie kiekvienos vietos šalį, valiutą, kalbą ir pagrindines lankytinas vietas.

2. **Informacijos gavimas (`get_destination_info` metodas)**: kai naudotojas pateikia užklausą apie konkrečią vietą, `get_destination_info` metodas iš anksto įkelto konteksto žodyne randa aktualią informaciją.

Iš anksto įkėlus kontekstą, kelionių agento programa gali greitai atsakyti į naudotojų užklausas ir jai nereikia šios informacijos realiuoju laiku gauti iš išorinio šaltinio. Taip programa veikia efektyviau ir greičiau reaguoja.

### Plano parengimas prieš iteravimą, apibrėžus tikslą

Rengiant planą, svarbu pradėti nuo aiškaus tikslo arba siekiamo rezultato. Iš anksto apibrėžęs šį tikslą, modelis gali juo vadovautis per visą iteravimo procesą. Tai padeda užtikrinti, kad kiekviena iteracija priartintų prie norimo rezultato, o procesas būtų efektyvesnis ir labiau sutelktas.

Štai pavyzdys, kaip kelionių agentui, sukurtam naudojant Python, galima parengti kelionės planą, prieš iteruojant apibrėžus tikslą:

### Scenarijus

Kelionių agentas nori suplanuoti klientui pritaikytas atostogas. Tikslas – sudaryti kelionės maršrutą, kuris, atsižvelgiant į kliento pageidavimus ir biudžetą, maksimaliai padidintų jo pasitenkinimą.

### Veiksmai

1. Apibrėžkite kliento pageidavimus ir biudžetą.
2. Pagal šiuos pageidavimus parenkite pradinį planą.
3. Iteruokite, tobulindami planą ir siekdami didesnio kliento pasitenkinimo.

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

1. **Inicializavimas (`__init__` metodas)**: `TravelAgent` klasė inicializuojama galimų kelionės vietų sąrašu. Kiekvienai vietai priskiriami tokie atributai kaip pavadinimas, kaina ir veiklos tipas.

2. **Plano parengimas (`bootstrap_plan` metodas)**: šis metodas, atsižvelgdamas į kliento pageidavimus ir biudžetą, sukuria pradinį kelionės planą. Jis peržiūri kelionės vietų sąrašą ir įtraukia jas į planą, jei jos atitinka kliento pageidavimus ir telpa į biudžetą.

3. **Pageidavimų atitikimas (`match_preferences` metodas)**: šis metodas patikrina, ar kelionės vieta atitinka kliento pageidavimus.

4. **Plano iteravimas (`iterate_plan` metodas)**: šis metodas tobulina pradinį planą, bandydamas pakeisti kiekvieną į jį įtrauktą kelionės vietą tinkamesne, atsižvelgdamas į kliento pageidavimus ir biudžeto apribojimus.

5. **Kainos apskaičiavimas (`calculate_cost` metodas)**: šis metodas apskaičiuoja bendrą dabartinio plano kainą, įskaitant galimą naują kelionės vietą.

#### Naudojimo pavyzdys

- **Pradinis planas**: kelionių agentas sudaro pradinį planą pagal kliento pageidavimą apžiūrėti lankytinas vietas ir 2000 $ biudžetą.
- **Patobulintas planas**: kelionių agentas iteruoja planą, atsižvelgdamas į kliento pageidavimus ir biudžetą.

Parengęs planą, kuriuo siekiama aiškaus tikslo (pvz., maksimaliai padidinti kliento pasitenkinimą), ir jį iteruodamas bei tobulindamas, kelionių agentas gali sudaryti klientui pritaikytą ir optimizuotą kelionės maršrutą. Taip užtikrinama, kad kelionės planas nuo pat pradžių atitiktų kliento pageidavimus ir biudžetą, o kiekviena iteracija jį dar labiau patobulintų.

### LLM panaudojimas rezultatams perrikiuoti ir įvertinti

Dideli kalbos modeliai (LLM) gali būti naudojami rezultatams perrikiuoti ir įvertinti, nustatant gautų dokumentų arba sugeneruotų atsakymų aktualumą ir kokybę. Štai kaip tai veikia:

**Gavimas:** pradiniu gavimo etapu pagal užklausą atrenkami galimi dokumentai arba atsakymai.

**Perrikiavimas:** LLM įvertina šiuos kandidatus ir perrikiuoja juos pagal aktualumą ir kokybę. Taip užtikrinama, kad aktualiausia ir kokybiškiausia informacija būtų pateikta pirmiausia.

**Įvertinimas:** LLM kiekvienam kandidatui priskiria įvertį, atspindintį jo aktualumą ir kokybę. Tai padeda naudotojui parinkti geriausią atsakymą arba dokumentą.

Pasitelkus LLM rezultatams perrikiuoti ir įvertinti, sistema gali pateikti tikslesnę ir kontekstui aktualesnę informaciją, taip pagerindama bendrą naudotojo patirtį.

Štai pavyzdys, kaip kelionių agentas galėtų naudoti didelį kalbos modelį (LLM), kad pagal naudotojo pageidavimus perrikiuotų ir įvertintų kelionės vietas, naudodamas Python:

#### Scenarijus – kelionė pagal pageidavimus

Kelionių agentas nori rekomenduoti klientui geriausias kelionės vietas pagal jo pageidavimus. LLM padės perrikiuoti ir įvertinti šias vietas, kad būtų pateikti aktualiausi variantai.

#### Veiksmai:

1. Surinkite naudotojo pageidavimus.
2. Gaukite galimų kelionės vietų sąrašą.
3. Naudokite LLM, kad pagal naudotojo pageidavimus perrikiuotumėte ir įvertintumėte kelionės vietas.

Štai kaip galite atnaujinti ankstesnį pavyzdį, kad būtų naudojamos „Azure OpenAI Services“:

#### Reikalavimai

1. Jums reikia „Azure“ prenumeratos.
2. Sukurkite „Azure OpenAI“ išteklių ir gaukite API raktą.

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

#### Kodo paaiškinimas – „Preference Booker“

1. **Inicializavimas**: `TravelAgent` klasė inicializuojama galimų kelionės vietų sąrašu. Kiekvienai vietai priskiriami tokie atributai kaip pavadinimas ir aprašymas.

2. **Rekomendacijų gavimas (`get_recommendations` metodas)**: šis metodas, atsižvelgdamas į naudotojo pageidavimus, parengia užklausą „Azure OpenAI“ paslaugai ir siunčia HTTP POST užklausą į „Azure OpenAI“ API, kad gautų perrikiuotas ir įvertintas kelionės vietas.

3. **Užklausos generavimas (`generate_prompt` metodas)**: šis metodas parengia užklausą „Azure OpenAI“, įtraukiant naudotojo pageidavimus ir kelionės vietų sąrašą. Užklausa nurodo modeliui pagal pateiktus pageidavimus perrikiuoti ir įvertinti kelionės vietas.

4. **API iškvietimas**: `requests` biblioteka naudojama HTTP POST užklausai siųsti į „Azure OpenAI“ API galinį punktą. Atsakyme pateikiamos perrikiuotos ir įvertintos kelionės vietos.

5. **Naudojimo pavyzdys**: kelionių agentas surenka naudotojo pageidavimus (pvz., norą apžiūrėti lankytinas vietas ir domėjimąsi įvairiomis kultūromis) ir pasitelkia „Azure OpenAI“ paslaugą, kad gautų perrikiuotas ir įvertintas kelionės vietų rekomendacijas.

Būtinai pakeiskite `your_azure_openai_api_key` tikruoju „Azure OpenAI“ API raktu, o `https://your-endpoint.com/...` – tikruoju „Azure OpenAI“ diegimo galinio punkto URL.

Pasitelkęs LLM rezultatams perrikiuoti ir įvertinti, kelionių agentas gali pateikti klientams labiau suasmenintas ir aktualesnes kelionių rekomendacijas, taip pagerindamas bendrą jų patirtį.

### RAG: užklausų rengimo būdas ar įrankis

Paieška papildytas generavimas (RAG) gali būti ir užklausų rengimo būdas, ir įrankis dirbtinio intelekto agentams kurti. Supratę šių dviejų variantų skirtumą, galėsite veiksmingiau pasitelkti RAG savo projektuose.

#### RAG kaip užklausų rengimo būdas

**Kas tai?**

- Kaip užklausų rengimo būdas, RAG apima konkrečių užklausų arba raginimų formulavimą, kad iš didelės duomenų bazės ar tekstyno būtų gauta aktuali informacija. Ši informacija vėliau naudojama atsakymams arba veiksmams generuoti.

**Kaip tai veikia:**

1. **Suformuluokite užklausas**: pagal atliekamą užduotį arba naudotojo įvestį sukurkite aiškios struktūros raginimus arba užklausas.
2. **Gaukite informaciją**: naudodami raginimus, ieškokite aktualių duomenų esamoje žinių bazėje arba duomenų rinkinyje.
3. **Sugeneruokite atsakymą**: sujunkite gautą informaciją su generatyviniais DI modeliais, kad pateiktumėte išsamų ir nuoseklų atsakymą.

**Pavyzdys kelionių agente**:

- Naudotojo įvestis: „Noriu aplankyti Paryžiaus muziejus.“
- Raginimas: „Raskite geriausius Paryžiaus muziejus.“
- Gauta informacija: informacija apie Luvro muziejų, Musée d'Orsay ir kt.
- Sugeneruotas atsakymas: „Štai keli geriausi Paryžiaus muziejai: Luvro muziejus, Musée d'Orsay ir Centre Pompidou.“

#### RAG kaip įrankis

**Kas tai?**

- Kaip įrankis, RAG yra integruota sistema, automatizuojanti informacijos gavimo ir generavimo procesą. Ji padeda kūrėjams įdiegti sudėtingas DI funkcijas ir nebereikia kiekvienai užklausai rankiniu būdu kurti raginimų.

**Kaip tai veikia:**

1. **Integravimas**: integruokite RAG į DI agento architektūrą, kad jis galėtų automatiškai atlikti informacijos gavimo ir generavimo užduotis.
2. **Automatizavimas**: įrankis valdo visą procesą – nuo naudotojo įvesties gavimo iki galutinio atsakymo generavimo – ir kiekvienam etapui nereikia atskirų raginimų.
3. **Efektyvumas**: supaprastina informacijos gavimo ir generavimo procesą, pagerina agento veikimą ir leidžia greičiau bei tiksliau atsakyti.

**Pavyzdys kelionių agente**:

- Naudotojo įvestis: „Noriu aplankyti Paryžiaus muziejus.“
- RAG įrankis: automatiškai gauna informaciją apie muziejus ir sugeneruoja atsakymą.
- Sugeneruotas atsakymas: „Štai keli geriausi Paryžiaus muziejai: Luvro muziejus, Musée d'Orsay ir Centre Pompidou.“

### Palyginimas

| Aspektas               | Užklausų rengimo būdas                                      | Įrankis                                               |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Rankinis ar automatinis**| Rankinis kiekvienos užklausos raginimų formulavimas.               | Automatizuotas informacijos gavimo ir generavimo procesas.       |
| **Valdymas**            | Suteikia daugiau galimybių valdyti informacijos gavimo procesą.             | Supaprastina ir automatizuoja informacijos gavimą bei generavimą.|
| **Lankstumas**        | Leidžia kurti konkrečius poreikius atitinkančius raginimus.      | Efektyviau tinka didelio masto įgyvendinimams.       |
| **Sudėtingumas**         | Reikia kurti ir koreguoti raginimus.                  | Lengviau integruoti į DI agento architektūrą. |

### Praktiniai pavyzdžiai

**Užklausų rengimo būdo pavyzdys:**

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

Aktualumo vertinimas yra itin svarbus DI agento veikimo aspektas. Jis užtikrina, kad agento gaunama ir generuojama informacija būtų tinkama, tiksli ir naudinga naudotojui. Panagrinėkime, kaip vertinti DI agentų pateikiamos informacijos aktualumą, ir aptarkime praktinius pavyzdžius bei metodus.

#### Pagrindinės aktualumo vertinimo sąvokos

1. **Konteksto suvokimas**:
   - Agentas turi suprasti naudotojo užklausos kontekstą, kad galėtų gauti ir generuoti aktualią informaciją.
   - Pavyzdys: jei naudotojas klausia apie „geriausius Paryžiaus restoranus“, agentas turėtų atsižvelgti į jo pageidavimus, pavyzdžiui, virtuvės tipą ir biudžetą.

2. **Tikslumas**:
   - Agentas turėtų pateikti faktiškai teisingą ir naujausią informaciją.
   - Pavyzdys: rekomenduoti šiuo metu veikiančius gerai įvertintus restoranus, o ne pasenusius ar uždarytus variantus.

3. **Naudotojo ketinimas**:
   - Agentas turėtų nustatyti, kokio tikslo naudotojas siekia pateikdamas užklausą, kad galėtų pateikti aktualiausią informaciją.
   - Pavyzdys: jei naudotojas klausia apie „nebrangius viešbučius“, agentas turėtų teikti pirmenybę įperkamiems variantams.

4. **Grįžtamojo ryšio ciklas**:
   - Nuolatinis naudotojų atsiliepimų rinkimas ir analizavimas padeda agentui tobulinti aktualumo vertinimo procesą.
   - Pavyzdys: atsižvelgti į naudotojų įvertinimus ir atsiliepimus apie ankstesnes rekomendacijas, kad ateityje būtų galima pateikti geresnius atsakymus.

#### Praktiniai aktualumo vertinimo metodai

1. **Aktualumo įvertinimas**:
   - Kiekvienam gautam elementui priskirkite aktualumo įvertį, atsižvelgdami į tai, kaip gerai jis atitinka naudotojo užklausą ir pageidavimus.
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
   - Pašalinkite neaktualius elementus ir likusius surikiuokite pagal jų aktualumo įverčius.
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
   - Surinkite naudotojų atsiliepimus apie pateiktas rekomendacijas ir pasinaudokite jais koreguodami būsimus aktualumo vertinimus.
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

Štai praktinis pavyzdys, kaip kelionių agentas gali įvertinti kelionių rekomendacijų aktualumą:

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

Ieškant pagal ketinimą, reikia suprasti ir interpretuoti naudotojo užklausos tikrąjį tikslą, kad būtų galima gauti ir pateikti aktualiausią bei naudingiausią informaciją. Šis metodas neapsiriboja vien raktažodžių atitikmenų paieška – juo siekiama suprasti tikruosius naudotojo poreikius ir kontekstą.

#### Pagrindinės paieškos pagal ketinimą sąvokos

1. **Naudotojo ketinimo supratimas**:
   - Naudotojo ketinimai skirstomi į tris pagrindines rūšis: informacinius, navigacinius ir transakcinius.
     - **Informacinis ketinimas**: naudotojas ieško informacijos tam tikra tema (pvz., „Kokie yra geriausi Paryžiaus muziejai?“).
     - **Navigacinis ketinimas**: naudotojas nori pereiti į konkrečią svetainę arba puslapį (pvz., „Oficiali Luvro muziejaus svetainė“).
     - **Transakcinis ketinimas**: naudotojas siekia atlikti operaciją, pavyzdžiui, užsisakyti skrydį arba ką nors įsigyti (pvz., „Užsisakyti skrydį į Paryžių“).

2. **Konteksto suvokimas**:
   - Analizuojant naudotojo užklausos kontekstą lengviau tiksliai nustatyti jo ketinimą. Reikia atsižvelgti į ankstesnes sąveikas, naudotojo pageidavimus ir konkrečią dabartinės užklausos informaciją.

3. **Natūraliosios kalbos apdorojimas (NLP)**:
   - Naudotojų pateiktoms natūraliosios kalbos užklausoms suprasti ir interpretuoti naudojami NLP metodai. Tai apima tokias užduotis kaip esybių atpažinimas, nuotaikų analizė ir užklausų analizavimas.

4. **Suasmeninimas**:
   - Suasmeninus paieškos rezultatus pagal naudotojo istoriją, pageidavimus ir atsiliepimus, padidėja gaunamos informacijos aktualumas.

#### Praktinis pavyzdys: paieška pagal ketinimą kelionių agente

Paimkime kelionių agentą kaip pavyzdį ir pažiūrėkime, kaip galima įgyvendinti paiešką pagal ketinimą.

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

4. **Paieška ir rezultatų pritaikymas**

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

Kodą generuojantys agentai naudoja DI modelius kodui rašyti ir vykdyti, sudėtingoms problemoms spręsti ir užduotims automatizuoti.

### Kodą generuojantys agentai

Kodą generuojantys agentai naudoja generatyvinio DI modelius kodui rašyti ir vykdyti. Šie agentai gali spręsti sudėtingas problemas, automatizuoti užduotis ir teikti vertingų įžvalgų generuodami bei vykdydami kodą įvairiomis programavimo kalbomis.

#### Praktinis pritaikymas

1. **Automatinis kodo generavimas**: Generuokite kodo fragmentus konkrečioms užduotims, pavyzdžiui, duomenų analizei, žiniatinklio duomenų rinkimui ar mašininiam mokymuisi.
2. **SQL kaip RAG**: Naudokite SQL užklausas duomenims iš duomenų bazių gauti ir apdoroti.
3. **Problemų sprendimas**: Kurkite ir vykdykite kodą konkrečioms problemoms spręsti, pavyzdžiui, algoritmams optimizuoti arba duomenims analizuoti.

#### Pavyzdys: kodą generuojantis duomenų analizės agentas

Įsivaizduokite, kad kuriate kodą generuojantį agentą. Štai kaip jis galėtų veikti:

1. **Užduotis**: Išanalizuoti duomenų rinkinį ir nustatyti tendencijas bei dėsningumus.
2. **Veiksmai**:
   - Įkelti duomenų rinkinį į duomenų analizės įrankį.
   - Generuoti SQL užklausas duomenims filtruoti ir apibendrinti.
   - Vykdyti užklausas ir gauti rezultatus.
   - Naudoti rezultatus vizualizacijoms ir įžvalgoms generuoti.
3. **Reikalingi ištekliai**: Prieiga prie duomenų rinkinio, duomenų analizės įrankiai ir SQL galimybės.
4. **Patirtis**: Naudoti ankstesnių analizių rezultatus būsimų analizių tikslumui ir aktualumui didinti.

### Pavyzdys: kelionių agento kodą generuojantis agentas

Šiame pavyzdyje sukursime kodą generuojantį agentą „Travel Agent“, kuris padės naudotojams planuoti keliones generuodamas ir vykdydamas kodą. Šis agentas, naudodamas generatyvinį DI, gali atlikti tokias užduotis kaip kelionės variantų paieška, rezultatų filtravimas ir kelionės maršruto sudarymas.

#### Kodą generuojančio agento apžvalga

1. **Naudotojo nuostatų rinkimas**: Surenka naudotojo pateiktą informaciją, pavyzdžiui, kelionės tikslą, datas, biudžetą ir pomėgius.
2. **Kodo duomenims gauti generavimas**: Generuoja kodo fragmentus skrydžių, viešbučių ir lankytinų vietų duomenims gauti.
3. **Sugeneruoto kodo vykdymas**: Vykdo sugeneruotą kodą ir gauna naujausią informaciją.
4. **Kelionės maršruto sudarymas**: Surinktus duomenis sujungia į asmeninį kelionės planą.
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

4. **Kelionės maršruto sudarymas**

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

Lentelės schemos panaudojimas iš tiesų gali pagerinti užklausų generavimo procesą, pasitelkiant aplinkos suvokimą ir samprotavimą.

Štai pavyzdys, kaip tai galima padaryti:

1. **Schemos supratimas**: Sistema supras lentelės schemą ir pasinaudos šia informacija, kad generuojamos užklausos būtų pagrįstos.
2. **Koregavimas pagal atsiliepimus**: Sistema koreguos naudotojo nuostatas pagal atsiliepimus ir nustatys, kuriuos schemos laukus reikia atnaujinti.
3. **Užklausų generavimas ir vykdymas**: Sistema sugeneruos ir vykdys užklausas, kad pagal naujas nuostatas gautų atnaujintus skrydžių ir viešbučių duomenis.

Štai atnaujintas „Python“ kodo pavyzdys, kuriame pritaikytos šios sąvokos:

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

1. **Schemos suvokimas**: Žodynas `schema` apibrėžia, kaip nuostatos turėtų būti koreguojamos atsižvelgiant į atsiliepimus. Jame yra tokie laukai kaip `favorites` ir `avoid` bei atitinkami koregavimai.
2. **Nuostatų koregavimas (`adjust_based_on_feedback` metodas)**: Šis metodas koreguoja nuostatas pagal naudotojo atsiliepimus ir schemą.
3. **Aplinkos nulemti koregavimai (`adjust_based_on_environment` metodas)**: Šis metodas pritaiko koregavimus pagal schemą ir atsiliepimus.
4. **Užklausų generavimas ir vykdymas**: Sistema generuoja kodą atnaujintiems skrydžių ir viešbučių duomenims gauti pagal pakoreguotas nuostatas ir imituoja šių užklausų vykdymą.
5. **Kelionės maršruto sudarymas**: Sistema sudaro atnaujintą maršrutą pagal naujus skrydžių, viešbučių ir lankytinų vietų duomenis.

Padarius sistemą suvokiančią aplinką ir samprotavimus grindžiant schema, ji gali generuoti tikslesnes ir aktualesnes užklausas, todėl kelionių rekomendacijos bus geresnės, o naudotojo patirtis – labiau pritaikyta asmeniškai.

### SQL naudojimas kaip paieška papildyto generavimo (RAG) metodas

SQL (struktūrinė užklausų kalba) yra galingas įrankis sąveikai su duomenų bazėmis. Naudojant SQL kaip paieška papildyto generavimo (RAG) metodo dalį, galima iš duomenų bazių gauti aktualius duomenis, kuriais DI agentai remiasi generuodami atsakymus ar atlikdami veiksmus. Panagrinėkime, kaip SQL galima naudoti kaip RAG metodą „Travel Agent“ kontekste.

#### Pagrindinės sąvokos

1. **Sąveika su duomenų baze**:
   - SQL naudojamas duomenų bazėms užklausti, aktualiai informacijai gauti ir duomenims apdoroti.
   - Pavyzdys: skrydžių informacijos, viešbučių duomenų ir lankytinų vietų gavimas iš kelionių duomenų bazės.

2. **Integravimas su RAG**:
   - SQL užklausos generuojamos pagal naudotojo įvestus duomenis ir nuostatas.
   - Tada gauti duomenys naudojami suasmenintoms rekomendacijoms ar veiksmams generuoti.

3. **Dinaminis užklausų generavimas**:
   - DI agentas generuoja dinamines SQL užklausas pagal kontekstą ir naudotojo poreikius.
   - Pavyzdys: SQL užklausų pritaikymas rezultatams filtruoti pagal biudžetą, datas ir pomėgius.

#### Pritaikymas

- **Automatinis kodo generavimas**: Generuokite kodo fragmentus konkrečioms užduotims.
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

Naudodami SQL kaip paieška papildyto generavimo (RAG) metodo dalį, DI agentai, tokie kaip „Travel Agent“, gali dinamiškai gauti ir panaudoti aktualius duomenis, kad pateiktų tikslias ir suasmenintas rekomendacijas.

### Metakognicijos pavyzdys

Norėdami pademonstruoti metakognicijos įgyvendinimą, sukurkime paprastą agentą, kuris *apmąsto savo sprendimų priėmimo procesą* spręsdamas problemą. Šiame pavyzdyje sukursime sistemą, kurioje agentas mėgina parinkti optimalų viešbutį, tada įvertina savo samprotavimus ir pakeičia strategiją, kai padaro klaidų arba priima neoptimalius sprendimus.

Tai imituosime naudodami paprastą pavyzdį, kuriame agentas viešbučius renkasi pagal kainos ir kokybės derinį, tačiau „apmąsto“ savo sprendimus ir atitinkamai juos koreguoja.

#### Kaip čia atskleidžiama metakognicija:

1. **Pradinis sprendimas**: Agentas pasirinks pigiausią viešbutį, neatsižvelgdamas į kokybės poveikį.
2. **Apmąstymas ir vertinimas**: Pasirinkęs viešbutį, agentas pagal naudotojo atsiliepimus patikrins, ar šis pasirinkimas nėra „blogas“. Jei paaiškės, kad viešbučio kokybė buvo per prasta, jis apmąstys savo samprotavimus.
3. **Strategijos koregavimas**: Apmąstęs savo sprendimą, agentas pakeis strategiją iš „pigiausias“ į „aukščiausios_kokybės“ ir taip pagerins sprendimų priėmimo procesą būsimose iteracijose.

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
- Remiantis šiuo apmąstymu koreguoti strategiją, t. y. praktiškai taikyti metakogniciją.

Tai paprasta metakognicijos forma, kai sistema gali koreguoti savo samprotavimo procesą remdamasi vidiniais atsiliepimais.

### Išvada

Metakognicija yra galingas įrankis, galintis gerokai išplėsti DI agentų galimybes. Įtraukdami metakognityvinius procesus, galite kurti protingesnius, lengviau prisitaikančius ir efektyvesnius agentus. Pasinaudokite papildomais ištekliais ir toliau tyrinėkite įdomų DI agentų metakognicijos pasaulį.

### Turite daugiau klausimų apie metakognicijos projektavimo šabloną?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijose ir gaukite atsakymus į klausimus apie DI agentus.

## Ankstesnė pamoka

[Kelių agentų projektavimo šablonas](../08-multi-agent/README.md)

## Kita pamoka

[DI agentai gamybinėje aplinkoje](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->