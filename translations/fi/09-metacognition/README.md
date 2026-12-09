[![Multiagenttien suunnittelu](../../../translated_images/fi/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_
# Metakognitio tekoälyagenteissa

## Johdanto

[Python-muistikirja](./code_samples/09-python-agent-framework.ipynb) suoritetaan Foundry-projektissa CLI-kirjautumisesi avulla. Noudata [kurssin käyttöönotto-ohjeita](../00-course-setup/README.md#verify-your-setup); alla erillisessä esimerkissä näkyvää API-avainta ei tarvita muistikirjaan.

Tervetuloa oppitunnille, jossa käsitellään tekoälyagenttien metakognitiota! Tämä luku on suunniteltu aloittelijoille, joita kiinnostaa, miten tekoälyagentit voivat pohtia omia ajatteluprosessejaan. Oppitunnin lopussa ymmärrät keskeiset käsitteet ja osaat soveltaa metakognitiota tekoälyagenttien suunnittelussa käytännön esimerkkien avulla.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

1. Ymmärtää agenttien määritelmissä olevien päättelysilmukoiden vaikutukset.
2. Käyttää suunnittelu- ja arviointitekniikoita itseään korjaavien agenttien tukena.
3. Luoda omia agentteja, jotka pystyvät käsittelemään koodia tehtävien suorittamiseksi.

## Johdanto metakognitioon

Metakognitiolla tarkoitetaan korkeamman tason kognitiivisia prosesseja, joihin kuuluu oman ajattelun ajatteleminen. Tekoälyagenteille tämä tarkoittaa kykyä arvioida ja mukauttaa toimintaansa itsetuntemuksen ja aiempien kokemusten perusteella. Metakognitio eli ”ajattelun ajatteleminen” on tärkeä käsite agenttipohjaisten tekoälyjärjestelmien kehittämisessä. Siihen kuuluu, että tekoälyjärjestelmät ovat tietoisia omista sisäisistä prosesseistaan ja pystyvät tarkkailemaan, säätelemään ja mukauttamaan käyttäytymistään sen mukaisesti. Tämä muistuttaa sitä, miten me luemme tilannetta tai tarkastelemme ongelmaa. Tällainen itsetuntemus voi auttaa tekoälyjärjestelmiä tekemään parempia päätöksiä, tunnistamaan virheitä ja parantamaan suorituskykyään ajan mittaan – ja kytkeytyy jälleen Turingin testiin ja keskusteluun siitä, aikooko tekoäly ottaa vallan.

Agenttipohjaisten tekoälyjärjestelmien yhteydessä metakognitio voi auttaa vastaamaan useisiin haasteisiin, kuten:
- Läpinäkyvyys: Varmistetaan, että tekoälyjärjestelmät pystyvät selittämään päättelynsä ja päätöksensä.
- Päättely: Parannetaan tekoälyjärjestelmien kykyä yhdistellä tietoa ja tehdä perusteltuja päätöksiä.
- Mukautuminen: Annetaan tekoälyjärjestelmille mahdollisuus sopeutua uusiin ympäristöihin ja muuttuviin olosuhteisiin.
- Havaitseminen: Parannetaan tekoälyjärjestelmien tarkkuutta niiden tunnistaessa ja tulkitessa ympäristöstään saatavaa dataa.

### Mitä metakognitio on?

Metakognitio eli ”ajattelun ajatteleminen” on korkeamman tason kognitiivinen prosessi, johon kuuluu oman kognitiivisen toiminnan tiedostaminen ja sääteleminen. Tekoälyn alalla metakognitio antaa agenteille valmiudet arvioida ja mukauttaa strategioitaan ja toimintaansa, mikä parantaa ongelmanratkaisu- ja päätöksentekokykyä. Kun ymmärrät metakognition, voit suunnitella tekoälyagentteja, jotka eivät ole ainoastaan älykkäämpiä vaan myös mukautuvampia ja tehokkaampia. Aidossa metakognitiossa tekoäly päättelisi nimenomaisesti omaa päättelyään.

Esimerkki: ”Asetin halvemmat lennot etusijalle, koska… Saatan jättää suorat lennot huomioimatta, joten tarkistan asian uudelleen.”.
Oman toiminnan seuraaminen: miten tai miksi agentti valitsi tietyn reitin.
- Sen huomaaminen, että agentti teki virheitä, koska se tukeutui liikaa käyttäjän aiempiin mieltymyksiin, ja päätöksentekostrategian muuttaminen pelkän lopullisen suosituksen muuttamisen sijaan.
- Sellaisten toimintamallien tunnistaminen kuin ”Aina kun käyttäjä sanoo, että ’liikaa väkeä’, minun ei pidä vain poistaa tiettyjä nähtävyyksiä, vaan myös pohtia, onko tapani valita ’suosituimmat nähtävyydet’ virheellinen, jos järjestän ne aina suosion perusteella.”

### Metakognition merkitys tekoälyagenteissa

Metakognitiolla on tärkeä rooli tekoälyagenttien suunnittelussa useista syistä:

![Metakognition merkitys](../../../translated_images/fi/importance-of-metacognition.b381afe9aae352f7.webp)

- Itsereflektio: Agentit voivat arvioida omaa suorituskykyään ja tunnistaa kehityskohteita.
- Mukautuvuus: Agentit voivat muuttaa strategioitaan aiempien kokemusten ja muuttuvien ympäristöjen perusteella.
- Virheiden korjaaminen: Agentit voivat havaita ja korjata virheitä itsenäisesti, mikä johtaa tarkempiin tuloksiin.
- Resurssienhallinta: Agentit voivat optimoida resurssien, kuten ajan ja laskentatehon, käyttöä suunnittelemalla ja arvioimalla toimintaansa.

## Tekoälyagentin osat

Ennen metakognitiivisiin prosesseihin syventymistä on tärkeää ymmärtää tekoälyagentin perusosat. Tekoälyagentti koostuu tyypillisesti seuraavista osista:

- Persoona: Agentin persoonallisuus ja ominaisuudet, jotka määrittävät sen vuorovaikutuksen käyttäjien kanssa.
- Työkalut: Ominaisuudet ja toiminnot, joita agentti pystyy käyttämään.
- Taidot: Agentin tiedot ja asiantuntemus.

Nämä osat muodostavat yhdessä ”asiantuntijayksikön”, joka pystyy suorittamaan tiettyjä tehtäviä.

**Esimerkki**:
Kuvitellaan matkatoimistoagentti, joka ei ainoastaan suunnittele lomaasi, vaan myös muuttaa reittiään reaaliaikaisen datan ja aiempien asiakkaiden matkakokemusten perusteella.

### Esimerkki: Metakognitio matkatoimistopalvelussa

Kuvittele suunnittelevasi tekoälyllä toimivaa matkatoimistopalvelua. Tämä ”Travel Agent” -agentti auttaa käyttäjiä lomien suunnittelussa. Metakognition sisällyttämiseksi Travel Agentin on arvioitava ja mukautettava toimintaansa itsetuntemuksen ja aiempien kokemusten perusteella. Metakognitiota voisi hyödyntää esimerkiksi näin:

#### Nykyinen tehtävä

Nykyisenä tehtävänä on auttaa käyttäjää suunnittelemaan matka Pariisiin.

#### Tehtävän suorittamisen vaiheet

1. **Käyttäjän mieltymysten selvittäminen**: Kysy käyttäjältä matkapäivistä, budjetista, kiinnostuksenkohteista (esim. museot, ruoka, ostokset) ja mahdollisista erityisvaatimuksista.
2. **Tietojen hakeminen**: Etsi käyttäjän mieltymyksiä vastaavia lentoja, majoitusvaihtoehtoja, nähtävyyksiä ja ravintoloita.
3. **Suositusten laatiminen**: Laadi henkilökohtainen matkasuunnitelma, joka sisältää lentotiedot, hotellivaraukset ja ehdotettuja aktiviteetteja.
4. **Muutosten tekeminen palautteen perusteella**: Pyydä käyttäjältä palautetta suosituksista ja tee tarvittavat muutokset.

#### Tarvittavat resurssit

- Pääsy lento- ja hotellivaraustietokantoihin.
- Tietoa Pariisin nähtävyyksistä ja ravintoloista.
- Aiemmista vuorovaikutustilanteista saatu käyttäjäpalaute.

#### Kokemus ja itsereflektio

Travel Agent arvioi metakognition avulla suorituskykyään ja oppii aiemmista kokemuksista. Esimerkiksi:

1. **Käyttäjäpalautteen analysointi**: Travel Agent tarkastelee käyttäjäpalautetta selvittääkseen, mitkä suositukset otettiin hyvin vastaan ja mitkä eivät. Se muokkaa tulevia ehdotuksiaan palautteen perusteella.
2. **Mukautuvuus**: Jos käyttäjä on aiemmin kertonut, ettei pidä ruuhkaisista paikoista, Travel Agent välttää jatkossa suosittujen matkailunähtävyyksien suosittelemista ruuhka-aikoina.
3. **Virheiden korjaaminen**: Jos Travel Agent teki aiemmassa varauksessa virheen, kuten ehdotti hotellia, joka oli täyteen varattu, se oppii tarkistamaan saatavuuden huolellisemmin ennen suositusten antamista.

#### Käytännön esimerkki kehittäjille

Tässä on yksinkertaistettu esimerkki siitä, miltä Travel Agentin koodi voisi näyttää, kun siihen sisällytetään metakognitio:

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

#### Miksi metakognitiolla on merkitystä

- **Itsereflektio**: Agentit voivat analysoida suorituskykyään ja tunnistaa kehityskohteita.
- **Mukautuvuus**: Agentit voivat muuttaa strategioitaan palautteen ja muuttuvien olosuhteiden perusteella.
- **Virheiden korjaaminen**: Agentit voivat havaita ja korjata virheitä itsenäisesti.
- **Resurssienhallinta**: Agentit voivat optimoida resurssien, kuten ajan ja laskentatehon, käyttöä.

Sisällyttämällä metakognition Travel Agent voi tarjota henkilökohtaisempia ja tarkempia matkasuosituksia ja parantaa näin käyttäjäkokemusta kokonaisuudessaan.

---

## 2. Suunnittelu agenteissa

Suunnittelu on keskeinen osa tekoälyagentin toimintaa. Siinä hahmotellaan tavoitteen saavuttamiseksi tarvittavat vaiheet ottaen huomioon nykytilanne, resurssit ja mahdolliset esteet.

### Suunnittelun osatekijät

- **Nykyinen tehtävä**: Määrittele tehtävä selkeästi.
- **Tehtävän suorittamisen vaiheet**: Jaa tehtävä hallittaviin vaiheisiin.
- **Tarvittavat resurssit**: Tunnista tarvittavat resurssit.
- **Kokemus**: Hyödynnä aiempia kokemuksia suunnittelussa.

**Esimerkki**:
Seuraavassa ovat vaiheet, jotka Travel Agentin on suoritettava auttaakseen käyttäjää suunnittelemaan matkansa tehokkaasti:

### Travel Agentin vaiheet

1. **Käyttäjän mieltymysten selvittäminen**
   - Kysy käyttäjältä matkapäivistä, budjetista, kiinnostuksenkohteista ja mahdollisista erityisvaatimuksista.
   - Esimerkkejä: ”Milloin aiot matkustaa?” ”Minkä suuruinen budjettisi on?” ”Mistä aktiviteeteista nautit lomalla?”

2. **Tietojen hakeminen**
   - Etsi käyttäjän mieltymysten perusteella sopivia matkavaihtoehtoja.
   - **Lennot**: Etsi käyttäjän budjettiin ja toivottuihin matkapäiviin sopivia lentoja.
   - **Majoitus**: Etsi käyttäjän sijaintia, hintaa ja mukavuuksia koskevia mieltymyksiä vastaavia hotelleja tai vuokra-asuntoja.
   - **Nähtävyydet ja ravintolat**: Tunnista suosittuja nähtävyyksiä, aktiviteetteja ja ruokailupaikkoja, jotka vastaavat käyttäjän kiinnostuksenkohteita.

3. **Suositusten laatiminen**
   - Kokoa haetut tiedot henkilökohtaiseksi matkasuunnitelmaksi.
   - Anna tietoja, kuten lentovaihtoehtoja, hotellivarauksia ja ehdotettuja aktiviteetteja, ja räätälöi suositukset käyttäjän mieltymysten mukaan.

4. **Matkasuunnitelman esittäminen käyttäjälle**
   - Jaa ehdotettu matkasuunnitelma käyttäjän tarkasteltavaksi.
   - Esimerkki: ”Tässä on ehdotus Pariisin-matkasi matkasuunnitelmaksi. Se sisältää lentotiedot, hotellivaraukset ja luettelon suositelluista aktiviteeteista ja ravintoloista. Kerro, mitä mieltä olet!”

5. **Palautteen kerääminen**
   - Pyydä käyttäjältä palautetta ehdotetusta matkasuunnitelmasta.
   - Esimerkkejä: ”Pidätkö lentovaihtoehdoista?” ”Sopiiko hotelli tarpeisiisi?” ”Haluaisitko lisätä tai poistaa joitakin aktiviteetteja?”

6. **Muutosten tekeminen palautteen perusteella**
   - Muokkaa matkasuunnitelmaa käyttäjän palautteen perusteella.
   - Muuta lentoja, majoitusta ja aktiviteetteja koskevia suosituksia tarvittaessa, jotta ne vastaavat paremmin käyttäjän mieltymyksiä.

7. **Lopullinen vahvistus**
   - Esitä päivitetty matkasuunnitelma käyttäjälle lopullista vahvistusta varten.
   - Esimerkki: ”Tein muutokset palautteesi perusteella. Tässä on päivitetty matkasuunnitelma. Näyttääkö kaikki hyvältä?”

8. **Varausten tekeminen ja vahvistaminen**
   - Kun käyttäjä hyväksyy matkasuunnitelman, varaa lennot, majoitus ja mahdolliset ennalta suunnitellut aktiviteetit.
   - Lähetä vahvistustiedot käyttäjälle.

9. **Jatkuvan tuen tarjoaminen**
   - Auta käyttäjää mahdollisissa muutoksissa ja lisäpyynnöissä ennen matkaa ja matkan aikana.
   - Esimerkki: ”Jos tarvitset matkasi aikana lisäapua, ota rohkeasti yhteyttä milloin tahansa!”

### Esimerkkivuorovaikutus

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

## 3. Korjaava RAG-järjestelmä

Aloitetaan ensin ymmärtämällä RAG-työkalun ja ennakoivan kontekstin lataamisen välinen ero.

![RAG ja kontekstin lataaminen](../../../translated_images/fi/rag-vs-context.9eae588520c00921.webp)

### Haun tehostama generointi (RAG)

RAG yhdistää hakujärjestelmän ja generatiivisen mallin. Kun käyttäjä esittää kyselyn, hakujärjestelmä hakee ulkoisesta lähteestä asiaankuuluvia asiakirjoja tai tietoja, joita käytetään generatiivisen mallin syötteen täydentämiseen. Näin malli voi tuottaa tarkempia ja asiayhteyteen paremmin sopivia vastauksia.

RAG-järjestelmässä agentti hakee asiaankuuluvia tietoja tietämyskannasta ja käyttää niitä sopivien vastausten tai toimintojen tuottamiseen.

### Korjaavan RAG:n lähestymistapa

Korjaavassa RAG-lähestymistavassa hyödynnetään RAG-tekniikoita virheiden korjaamiseen ja tekoälyagenttien tarkkuuden parantamiseen. Siihen kuuluu:

1. **Kehotustekniikka**: Käytetään tiettyjä kehotteita ohjaamaan agenttia asiaankuuluvien tietojen hakemisessa.
2. **Työkalu**: Toteutetaan algoritmeja ja mekanismeja, joiden avulla agentti voi arvioida haettujen tietojen merkityksellisyyttä ja tuottaa tarkkoja vastauksia.
3. **Arviointi**: Arvioidaan jatkuvasti agentin suorituskykyä ja tehdään muutoksia sen tarkkuuden ja tehokkuuden parantamiseksi.

#### Esimerkki: Korjaava RAG hakutietoja etsivässä agentissa

Tarkastellaan hakutietoja etsivää agenttia, joka hakee verkosta tietoja vastatakseen käyttäjien kysymyksiin. Korjaavaan RAG-lähestymistapaan voisi kuulua:

1. **Kehotustekniikka**: Muodostetaan hakukyselyjä käyttäjän syötteen perusteella.
2. **Työkalu**: Käytetään luonnollisen kielen käsittelyn ja koneoppimisen algoritmeja hakutulosten järjestämiseen ja suodattamiseen.
3. **Arviointi**: Analysoidaan käyttäjäpalautetta haetuissa tiedoissa olevien virheiden tunnistamiseksi ja korjaamiseksi.

### Korjaava RAG Travel Agentissa

Korjaava RAG (haun tehostama generointi) parantaa tekoälyn kykyä hakea ja tuottaa tietoa sekä korjata mahdollisia epätarkkuuksia. Katsotaan, miten Travel Agent voi hyödyntää korjaavaa RAG-lähestymistapaa tarkempien ja osuvampien matkasuositusten tarjoamiseen.

Tähän kuuluu:

- **Kehotustekniikka:** Käytetään tiettyjä kehotteita ohjaamaan agenttia asiaankuuluvien tietojen hakemisessa.
- **Työkalu:** Toteutetaan algoritmeja ja mekanismeja, joiden avulla agentti voi arvioida haettujen tietojen merkityksellisyyttä ja tuottaa tarkkoja vastauksia.
- **Arviointi:** Arvioidaan jatkuvasti agentin suorituskykyä ja tehdään muutoksia sen tarkkuuden ja tehokkuuden parantamiseksi.

#### Korjaavan RAG:n käyttöönoton vaiheet Travel Agentissa

1. **Alustava vuorovaikutus käyttäjän kanssa**
   - Travel Agent selvittää käyttäjän alustavat mieltymykset, kuten matkakohteen, matkapäivät, budjetin ja kiinnostuksenkohteet.
   - Esimerkki:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Tietojen hakeminen**
   - Travel Agent hakee käyttäjän mieltymysten perusteella tietoja lennoista, majoituksista, nähtävyyksistä ja ravintoloista.
   - Esimerkki:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Alustavien suositusten laatiminen**
   - Travel Agent laatii henkilökohtaisen matkasuunnitelman haettujen tietojen perusteella.
   - Esimerkki:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Käyttäjäpalautteen kerääminen**
   - Travel Agent pyytää käyttäjältä palautetta alustavista suosituksista.
   - Esimerkki:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korjaavan RAG:n prosessi**
   - **Kehotustekniikka**: Travel Agent muodostaa uusia hakukyselyjä käyttäjäpalautteen perusteella.
     - Esimerkki:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Työkalu**: Travel Agent käyttää algoritmeja uusien hakutulosten järjestämiseen ja suodattamiseen sekä painottaa käyttäjäpalautteen mukaista merkityksellisyyttä.
     - Esimerkki:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Arviointi**: Travel Agent arvioi suositustensa merkityksellisyyttä ja tarkkuutta jatkuvasti analysoimalla käyttäjäpalautetta ja tekemällä tarvittavia muutoksia.
     - Esimerkki:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Käytännön esimerkki

Tässä on yksinkertaistettu esimerkki Python-koodista, jossa Travel Agentissa hyödynnetään korjaavaa RAG-lähestymistapaa:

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

### Kontekstin ennakkolataus

Kontekstin ennakkolatauksessa malliin ladataan kyselyä varten olennaista kontekstia tai taustatietoa ennen kyselyn käsittelyä. Näin malli saa tiedot käyttöönsä heti alusta alkaen ja voi tuottaa niiden pohjalta paremmin informoituja vastauksia ilman, että sen tarvitsee hakea prosessin aikana lisää tietoa.

Tässä on yksinkertaistettu esimerkki siitä, miltä kontekstin ennakkolataus voisi näyttää Pythonilla toteutetussa matkatoimistosovelluksessa:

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

#### Selitys

1. **Alustus (`__init__`-metodi)**: `TravelAgent`-luokka lataa etukäteen sanakirjan, joka sisältää tietoja suosituista kohteista, kuten Pariisista, Tokiosta, New Yorkista ja Sydneystä. Sanakirjassa on kunkin kohteen tiedot, kuten maa, valuutta, kieli ja tärkeimmät nähtävyydet.

2. **Tietojen hakeminen (`get_destination_info`-metodi)**: Kun käyttäjä kysyy tietystä kohteesta, `get_destination_info`-metodi hakee olennaiset tiedot etukäteen ladatusta kontekstisanakirjasta.

Kun konteksti ladataan etukäteen, matkatoimistosovellus voi vastata nopeasti käyttäjien kyselyihin ilman, että sen tarvitsee hakea tietoja ulkoisesta lähteestä reaaliajassa. Tämä tekee sovelluksesta tehokkaamman ja nopeammin reagoivan.

### Suunnitelman pohjustaminen tavoitteella ennen iteroimista

Suunnitelman pohjustaminen tavoitteella tarkoittaa selkeän päämäärän tai tavoitellun lopputuloksen määrittämistä ennen aloittamista. Kun tavoite määritellään etukäteen, malli voi käyttää sitä ohjenuorana koko iteratiivisen prosessin ajan. Näin jokainen iteraatio vie lähemmäs haluttua lopputulosta, mikä tekee prosessista tehokkaamman ja tavoitteellisemman.

Tässä on esimerkki siitä, miten matkatoimiston matkasuunnitelman voisi pohjustaa tavoitteella ennen iteroimista Pythonilla:

### Käyttötapaus

Matkatoimisto haluaa suunnitella asiakkaalle räätälöidyn loman. Tavoitteena on luoda matkasuunnitelma, joka maksimoi asiakkaan tyytyväisyyden tämän mieltymysten ja budjetin perusteella.

### Vaiheet

1. Määritä asiakkaan mieltymykset ja budjetti.
2. Pohjusta alustava suunnitelma näiden mieltymysten perusteella.
3. Iteroi suunnitelmaa ja hio sitä asiakkaan tyytyväisyyden maksimoimiseksi.

#### Python-koodi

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

#### Koodin selitys

1. **Alustus (`__init__`-metodi)**: `TravelAgent`-luokka alustetaan mahdollisten matkakohteiden luettelolla. Kullakin kohteella on ominaisuuksia, kuten nimi, hinta ja aktiviteetin tyyppi.

2. **Suunnitelman pohjustaminen (`bootstrap_plan`-metodi)**: Tämä metodi luo alustavan matkasuunnitelman asiakkaan mieltymysten ja budjetin perusteella. Se käy kohdeluettelon läpi ja lisää kohteet suunnitelmaan, jos ne vastaavat asiakkaan mieltymyksiä ja sopivat budjettiin.

3. **Mieltymysten vastaavuus (`match_preferences`-metodi)**: Tämä metodi tarkistaa, vastaako kohde asiakkaan mieltymyksiä.

4. **Suunnitelman iteroiminen (`iterate_plan`-metodi)**: Tämä metodi hioo alustavaa suunnitelmaa yrittämällä korvata jokaisen suunnitelmassa olevan kohteen paremmin sopivalla vaihtoehdolla asiakkaan mieltymykset ja budjettirajoitukset huomioiden.

5. **Kustannusten laskeminen (`calculate_cost`-metodi)**: Tämä metodi laskee nykyisen suunnitelman kokonaiskustannukset, mukaan lukien mahdollisen uuden kohteen.

#### Käyttöesimerkki

- **Alustava suunnitelma**: Matkatoimisto luo alustavan suunnitelman asiakkaan nähtävyyksiä koskevien mieltymysten ja 2 000 dollarin budjetin perusteella.
- **Hiottu suunnitelma**: Matkatoimisto iteroi suunnitelmaa ja optimoi sen asiakkaan mieltymysten ja budjetin mukaiseksi.

Pohjustamalla suunnitelman selkeällä tavoitteella (esim. asiakkaan tyytyväisyyden maksimointi) ja hiomalla sitä iteroimalla matkatoimisto voi luoda asiakkaalle räätälöidyn ja optimoidun matkasuunnitelman. Näin varmistetaan, että matkasuunnitelma vastaa asiakkaan mieltymyksiä ja budjettia alusta alkaen ja paranee jokaisella iteraatiolla.

### LLM:n hyödyntäminen uudelleenjärjestelyssä ja pisteytyksessä

Suuria kielimalleja (LLM) voidaan käyttää uudelleenjärjestelyyn ja pisteytykseen arvioimalla haettujen dokumenttien tai luotujen vastausten relevanssia ja laatua. Näin se toimii:

**Haku:** Alkuvaiheen hakuvaihe noutaa kyselyn perusteella joukon ehdokasdokumentteja tai -vastauksia.

**Uudelleenjärjestely:** LLM arvioi ehdokkaat ja järjestää ne uudelleen niiden relevanssin ja laadun perusteella. Näin varmistetaan, että olennaisimmat ja laadukkaimmat tiedot esitetään ensin.

**Pisteytys:** LLM antaa kullekin ehdokkaalle pistemäärän, joka kuvastaa sen relevanssia ja laatua. Tämä auttaa valitsemaan käyttäjälle parhaan vastauksen tai dokumentin.

Hyödyntämällä LLM:iä uudelleenjärjestelyssä ja pisteytyksessä järjestelmä voi tarjota tarkempaa ja kontekstiin paremmin liittyvää tietoa, mikä parantaa käyttäjäkokemusta kokonaisuudessaan.

Tässä on esimerkki siitä, miten matkatoimisto voisi käyttää suurta kielimallia (LLM) matkakohteiden uudelleenjärjestelyyn ja pisteytykseen käyttäjän mieltymysten perusteella Pythonilla:

#### Käyttötapaus – Matkustaminen mieltymysten perusteella

Matkatoimisto haluaa suositella asiakkaalle parhaita matkakohteita tämän mieltymysten perusteella. LLM auttaa järjestämään kohteet uudelleen ja pisteyttämään ne, jotta esiin nostetaan olennaisimmat vaihtoehdot.

#### Vaiheet:

1. Kerää käyttäjän mieltymykset.
2. Hae luettelo mahdollisista matkakohteista.
3. Järjestä kohteet uudelleen ja pisteytä ne LLM:n avulla käyttäjän mieltymysten perusteella.

Näin voit päivittää edellistä esimerkkiä Azure OpenAI Services -palvelun käyttöä varten:

#### Vaatimukset

1. Tarvitset Azure-tilauksen.
2. Luo Azure OpenAI -resurssi ja hanki API-avaimesi.

#### Python-koodiesimerkki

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

#### Koodin selitys – Preference Booker

1. **Alustus**: `TravelAgent`-luokka alustetaan mahdollisten matkakohteiden luettelolla. Kullakin kohteella on ominaisuuksia, kuten nimi ja kuvaus.

2. **Suositusten hakeminen (`get_recommendations`-metodi)**: Tämä metodi luo Azure OpenAI -palvelulle kehotteen käyttäjän mieltymysten perusteella ja lähettää HTTP POST -pyynnön Azure OpenAI -rajapintaan saadakseen uudelleenjärjestetyt ja pisteytetyt kohteet.

3. **Kehotteen luominen (`generate_prompt`-metodi)**: Tämä metodi muodostaa kehotteen Azure OpenAI -palvelulle. Kehotteeseen sisältyvät käyttäjän mieltymykset ja kohdeluettelo. Kehote ohjaa mallia järjestämään kohteet uudelleen ja pisteyttämään ne annettujen mieltymysten perusteella.

4. **API-kutsu**: `requests`-kirjastoa käytetään HTTP POST -pyynnön lähettämiseen Azure OpenAI -rajapinnan päätepisteeseen. Vastaus sisältää uudelleenjärjestetyt ja pisteytetyt kohteet.

5. **Käyttöesimerkki**: Matkatoimisto kerää käyttäjän mieltymykset (esim. kiinnostus nähtävyyksiin ja monimuotoiseen kulttuuriin) ja käyttää Azure OpenAI -palvelua saadakseen uudelleenjärjestellyt ja pisteytetyt matkakohdesuositukset.

Muista korvata `your_azure_openai_api_key` varsinaisella Azure OpenAI -API-avaimellasi ja `https://your-endpoint.com/...` Azure OpenAI -käyttöönoton varsinaisella päätepisteen URL-osoitteella.

Hyödyntämällä LLM:ää uudelleenjärjestelyssä ja pisteytyksessä matkatoimisto voi tarjota asiakkaille yksilöllisempiä ja olennaisempia matkasuosituksia ja parantaa näin heidän kokonaiskokemustaan.

### RAG: kehotetekniikka vai työkalu

Hakuun perustuvaa generointia (RAG) voidaan käyttää tekoälyagenttien kehityksessä sekä kehotetekniikkana että työkaluna. Näiden erojen ymmärtäminen auttaa hyödyntämään RAG:ia tehokkaammin projekteissasi.

#### RAG kehotetekniikkana

**Mitä se tarkoittaa?**

- Kehotetekniikkana RAG tarkoittaa täsmällisten kyselyjen tai kehotteiden laatimista, jotta suuresta tietokokoelmasta tai tietokannasta haetaan olennaista tietoa. Tätä tietoa käytetään sitten vastausten tai toimintojen tuottamiseen.

**Miten se toimii:**

1. **Kehotteiden laatiminen**: Luo hyvin jäsenneltyjä kehotteita tai kyselyjä käsillä olevan tehtävän tai käyttäjän syötteen perusteella.
2. **Tietojen hakeminen**: Hae kehotteiden avulla olennaisia tietoja olemassa olevasta tietämyskannasta tai tietojoukosta.
3. **Vastauksen luominen**: Yhdistä haetut tiedot generatiivisiin tekoälymalleihin kattavan ja johdonmukaisen vastauksen tuottamiseksi.

**Esimerkki matkatoimistosta**:

- Käyttäjän syöte: "Haluan käydä Pariisin museoissa."
- Kehote: "Etsi Pariisin parhaat museot."
- Haetut tiedot: Tietoja Louvresta, Musée d'Orsaysta jne.
- Luotu vastaus: "Tässä on joitakin Pariisin parhaista museoista: Louvre, Musée d'Orsay ja Centre Pompidou."

#### RAG työkaluna

**Mitä se tarkoittaa?**

- Työkaluna RAG on integroitu järjestelmä, joka automatisoi haku- ja generointiprosessin. Sen ansiosta kehittäjien on helpompi toteuttaa monimutkaisia tekoälytoimintoja laatimatta manuaalisesti kehotteita jokaista kyselyä varten.

**Miten se toimii:**

1. **Integrointi**: Upota RAG osaksi tekoälyagentin arkkitehtuuria, jolloin se hoitaa haku- ja generointitehtävät automaattisesti.
2. **Automaatio**: Työkalu hallitsee koko prosessin käyttäjän syötteen vastaanottamisesta lopullisen vastauksen luomiseen ilman, että jokaiseen vaiheeseen tarvitaan erillisiä kehotteita.
3. **Tehokkuus**: Parantaa agentin suorituskykyä tehostamalla haku- ja generointiprosessia, mikä mahdollistaa nopeammat ja tarkemmat vastaukset.

**Esimerkki matkatoimistosta**:

- Käyttäjän syöte: "Haluan käydä Pariisin museoissa."
- RAG-työkalu: Hakee automaattisesti tietoja museoista ja luo vastauksen.
- Luotu vastaus: "Tässä on joitakin Pariisin parhaista museoista: Louvre, Musée d'Orsay ja Centre Pompidou."

### Vertailu

| Osa-alue               | Kehotetekniikka                                            | Työkalu                                               |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuaalinen vs. automaattinen**| Kehotteet laaditaan manuaalisesti kutakin kyselyä varten.               | Haku- ja generointiprosessi on automatisoitu.       |
| **Hallinta**            | Tarjoaa enemmän hallintaa hakuprosessiin.             | Tehostaa ja automatisoi hakua ja generointia.|
| **Joustavuus**        | Mahdollistaa tarpeisiin räätälöityjen kehotteiden laatimisen.      | Tehokkaampi suurissa toteutuksissa.       |
| **Monimutkaisuus**         | Edellyttää kehotteiden laatimista ja hienosäätöä.                  | Helpompi integroida osaksi tekoälyagentin arkkitehtuuria. |

### Käytännön esimerkkejä

**Kehotetekniikan esimerkki:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Työkaluesimerkki:**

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

### Relevanssin arviointi

Relevanssin arviointi on keskeinen osa tekoälyagentin suorituskykyä. Se varmistaa, että agentin hakemat ja luomat tiedot ovat käyttäjälle sopivia, täsmällisiä ja hyödyllisiä. Tarkastellaan, miten tekoälyagenttien relevanssia voidaan arvioida käytännön esimerkkien ja tekniikoiden avulla.

#### Relevanssin arvioinnin keskeiset käsitteet

1. **Kontekstin ymmärtäminen**:
   - Agentin on ymmärrettävä käyttäjän kyselyn konteksti, jotta se voi hakea ja luoda olennaista tietoa.
   - Esimerkki: Jos käyttäjä kysyy "Parhaat ravintolat Pariisissa", agentin tulee ottaa huomioon käyttäjän mieltymykset, kuten ruokalaji ja budjetti.

2. **Täsmällisyys**:
   - Agentin antamien tietojen tulee olla tosiasioiltaan oikeita ja ajan tasalla.
   - Esimerkki: Suositellaan parhaillaan avoinna olevia ja hyviä arvosteluja saaneita ravintoloita vanhentuneiden tai suljettujen vaihtoehtojen sijaan.

3. **Käyttäjän aikomus**:
   - Agentin tulee päätellä kyselyn taustalla oleva käyttäjän aikomus, jotta se voi tarjota olennaisimmat tiedot.
   - Esimerkki: Jos käyttäjä kysyy "edullisia hotelleja", agentin tulee asettaa etusijalle kohtuuhintaiset vaihtoehdot.

4. **Palautesilmukka**:
   - Käyttäjäpalautteen jatkuva kerääminen ja analysointi auttaa agenttia hiomaan relevanssin arviointiprosessiaan.
   - Esimerkki: Käyttäjien aiemmista suosituksista antamien arvioiden ja palautteen hyödyntäminen tulevien vastausten parantamiseksi.

#### Käytännön tekniikoita relevanssin arviointiin

1. **Relevanssipisteytys**:
   - Anna kullekin haetulle kohteelle relevanssipisteet sen perusteella, kuinka hyvin se vastaa käyttäjän kyselyä ja mieltymyksiä.
   - Esimerkki:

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

2. **Suodatus ja järjestäminen**:
   - Suodata epäolennaiset kohteet pois ja järjestä jäljelle jääneet niiden relevanssipisteiden mukaan.
   - Esimerkki:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Luonnollisen kielen käsittely (NLP)**:
   - Käytä NLP-tekniikoita käyttäjän kyselyn ymmärtämiseen ja olennaisten tietojen hakemiseen.
   - Esimerkki:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Käyttäjäpalautteen integrointi**:
   - Kerää käyttäjiltä palautetta annetuista suosituksista ja käytä sitä tulevien relevanssiarvioiden säätämiseen.
   - Esimerkki:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Esimerkki: relevanssin arviointi matkatoimistossa

Tässä on käytännön esimerkki siitä, miten Travel Agent voi arvioida matkasuositusten relevanssia:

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

### Haku aikomuksen perusteella

Aikomuksen perusteella tehtävässä haussa ymmärretään ja tulkitaan käyttäjän kyselyn taustalla oleva tarkoitus tai tavoite, jotta voidaan hakea ja luoda mahdollisimman olennaista ja hyödyllistä tietoa. Tämä lähestymistapa menee pelkkää avainsanojen vastaavuutta pidemmälle ja keskittyy käyttäjän todellisten tarpeiden ja kontekstin ymmärtämiseen.

#### Aikomuksen perusteella tehtävän haun keskeiset käsitteet

1. **Käyttäjän aikomuksen ymmärtäminen**:
   - Käyttäjän aikomus voidaan luokitella kolmeen päätyyppiin: tiedonhakuun, navigointiin ja asiointiin.
     - **Tiedonhakuaikomus**: Käyttäjä etsii tietoa aiheesta (esim. "Mitkä ovat Pariisin parhaat museot?").
     - **Navigointiaikomus**: Käyttäjä haluaa siirtyä tietylle verkkosivustolle tai sivulle (esim. "Louvren museon virallinen verkkosivusto").
     - **Asiointiaikomus**: Käyttäjä aikoo tehdä jonkin toiminnon, kuten varata lennon tai ostaa jotakin (esim. "Varaa lento Pariisiin").

2. **Kontekstin ymmärtäminen**:
   - Käyttäjän kyselyn kontekstin analysointi auttaa tunnistamaan hänen aikomuksensa tarkasti. Tässä otetaan huomioon aiemmat vuorovaikutukset, käyttäjän mieltymykset ja nykyisen kyselyn yksityiskohdat.

3. **Luonnollisen kielen käsittely (NLP)**:
   - Käyttäjien luonnollisella kielellä esittämien kyselyjen ymmärtämiseen ja tulkitsemiseen käytetään NLP-tekniikoita. Näihin kuuluvat esimerkiksi entiteettien tunnistaminen, tunneanalyysi ja kyselyjen jäsentäminen.

4. **Personointi**:
   - Hakutulosten personointi käyttäjän historian, mieltymysten ja palautteen perusteella parantaa haettujen tietojen relevanssia.

#### Käytännön esimerkki: aikomuksen perusteella tehtävä haku Travel Agentissa

Tarkastellaan Travel Agentia esimerkkinä siitä, miten aikomuksen perusteella tehtävä haku voidaan toteuttaa.

1. **Käyttäjän mieltymysten kerääminen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Käyttäjän aikomuksen ymmärtäminen**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kontekstin huomioiminen**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Tulosten hakeminen ja personointi**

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

5. **Käyttöesimerkki**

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

## 4. Koodin tuottaminen työkaluna

Koodia tuottavat agentit käyttävät tekoälymalleja koodin kirjoittamiseen ja suorittamiseen, monimutkaisten ongelmien ratkaisemiseen ja tehtävien automatisointiin.

### Koodia tuottavat agentit

Koodia tuottavat agentit käyttävät generatiivisia tekoälymalleja koodin kirjoittamiseen ja suorittamiseen. Nämä agentit voivat ratkaista monimutkaisia ongelmia, automatisoida tehtäviä ja tarjota arvokkaita oivalluksia luomalla ja suorittamalla koodia eri ohjelmointikielillä.

#### Käytännön sovellukset

1. **Automaattinen koodin generointi**: Luo koodikatkelmia tiettyjä tehtäviä, kuten data-analyysia, verkkosivujen haravointia tai koneoppimista varten.
2. **SQL RAG-tekniikkana**: Käytä SQL-kyselyitä tietojen hakemiseen tietokannoista ja niiden muokkaamiseen.
3. **Ongelmanratkaisu**: Luo ja suorita koodia tiettyjen ongelmien, kuten algoritmien optimoinnin tai tietojen analysoinnin, ratkaisemiseksi.

#### Esimerkki: Data-analyysiin tarkoitettu koodia tuottava agentti

Kuvittele, että suunnittelet koodia tuottavaa agenttia. Se voisi toimia näin:

1. **Tehtävä**: Analysoi tietojoukko trendien ja kaavojen tunnistamiseksi.
2. **Vaiheet**:
   - Lataa tietojoukko data-analyysityökaluun.
   - Luo SQL-kyselyitä tietojen suodattamiseen ja koostamiseen.
   - Suorita kyselyt ja hae tulokset.
   - Luo tulosten avulla visualisointeja ja oivalluksia.
3. **Tarvittavat resurssit**: Pääsy tietojoukkoon, data-analyysityökalut ja SQL-ominaisuudet.
4. **Kokemus**: Hyödynnä aiempien analyysien tuloksia tulevien analyysien tarkkuuden ja osuvuuden parantamiseksi.

### Esimerkki: Matkatoimistoagentti, joka tuottaa koodia

Tässä esimerkissä suunnittelemme koodia tuottavan Matkatoimistoagentin, joka auttaa käyttäjiä matkojen suunnittelussa luomalla ja suorittamalla koodia. Tämä agentti voi hoitaa tehtäviä, kuten matkavaihtoehtojen hakemista, tulosten suodattamista ja matkasuunnitelman kokoamista generatiivisen tekoälyn avulla.

#### Yleiskatsaus koodia tuottavaan agenttiin

1. **Käyttäjän mieltymysten kerääminen**: Kerää käyttäjän antamia tietoja, kuten kohteen, matkapäivät, budjetin ja kiinnostuksen kohteet.
2. **Tiedonhakukoodin tuottaminen**: Luo koodikatkelmia lentoja, hotelleja ja nähtävyyksiä koskevien tietojen hakemiseen.
3. **Luodun koodin suorittaminen**: Suorittaa luodun koodin reaaliaikaisten tietojen hakemiseksi.
4. **Matkasuunnitelman luominen**: Kokoaa haetut tiedot yksilölliseksi matkasuunnitelmaksi.
5. **Palautteen perusteella mukauttaminen**: Vastaanottaa käyttäjän palautetta ja luo tarvittaessa koodin uudelleen tulosten tarkentamiseksi.

#### Toteutus vaihe vaiheelta

1. **Käyttäjän mieltymysten kerääminen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Tiedonhakukoodin tuottaminen**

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

3. **Luodun koodin suorittaminen**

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

4. **Matkasuunnitelman luominen**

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

5. **Palautteen perusteella mukauttaminen**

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

### Ympäristön huomioimisen ja päättelyn hyödyntäminen

Taulun skeemaan perustuva toiminta voi tosiaan tehostaa kyselyiden luontiprosessia hyödyntämällä ympäristön huomioimista ja päättelyä.

Näin se voidaan tehdä:

1. **Skeeman ymmärtäminen**: Järjestelmä ymmärtää taulun skeeman ja käyttää näitä tietoja kyselyiden luonnin perustana.
2. **Palautteen perusteella mukauttaminen**: Järjestelmä mukauttaa käyttäjän mieltymyksiä palautteen perusteella ja päättelee, mitä skeeman kenttiä pitää päivittää.
3. **Kyselyiden luominen ja suorittaminen**: Järjestelmä luo ja suorittaa kyselyitä päivitettyjen lento- ja hotellitietojen hakemiseksi uusien mieltymysten perusteella.

Tässä on päivitetty Python-koodiesimerkki, jossa nämä käsitteet ovat mukana:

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

#### Selitys – palautteeseen perustuva varaaminen

1. **Skeeman huomioiminen**: `schema`-sanakirja määrittää, miten mieltymyksiä tulisi mukauttaa palautteen perusteella. Se sisältää kenttiä, kuten `favorites` ja `avoid`, sekä niitä vastaavat mukautukset.
2. **Mieltymysten mukauttaminen (`adjust_based_on_feedback`-metodi)**: Tämä metodi mukauttaa mieltymyksiä käyttäjän palautteen ja skeeman perusteella.
3. **Ympäristöön perustuvat mukautukset (`adjust_based_on_environment`-metodi)**: Tämä metodi mukauttaa muutoksia skeeman ja palautteen perusteella.
4. **Kyselyiden luominen ja suorittaminen**: Järjestelmä luo koodia päivitettyjen lento- ja hotellitietojen hakemiseksi mukautettujen mieltymysten perusteella ja simuloi näiden kyselyiden suorittamista.
5. **Matkasuunnitelman luominen**: Järjestelmä luo päivitetyn matkasuunnitelman uusien lento-, hotelli- ja nähtävyystietojen perusteella.

Kun järjestelmä saadaan huomioimaan ympäristö ja päättelemään skeeman perusteella, se voi luoda tarkempia ja osuvampia kyselyitä, mikä johtaa parempiin matkasuosituksiin ja yksilöllisempään käyttökokemukseen.

### SQL:n käyttö hakuun täydennetyn generoinnin (RAG) tekniikkana

SQL (Structured Query Language) on tehokas työkalu tietokantojen käsittelyyn. Kun SQL:ää käytetään osana hakuun täydennetyn generoinnin (RAG) lähestymistapaa, sillä voidaan hakea tietokannoista olennaisia tietoja, joiden avulla tekoälyagentit voivat tuottaa vastauksia tai toimintoja. Tutustutaan siihen, miten SQL:ää voidaan käyttää RAG-tekniikkana Matkatoimistoagentin yhteydessä.

#### Keskeiset käsitteet

1. **Tietokannan käsittely**:
   - SQL:ää käytetään tietokantojen kyselyihin, olennaisten tietojen hakemiseen ja tietojen muokkaamiseen.
   - Esimerkki: Lentotietojen, hotellitietojen ja nähtävyyksien hakeminen matkatietokannasta.

2. **Integrointi RAG-menetelmään**:
   - SQL-kyselyt luodaan käyttäjän syötteiden ja mieltymysten perusteella.
   - Haettuja tietoja käytetään sitten yksilöllisten suositusten tai toimintojen luomiseen.

3. **Dynaaminen kyselyiden luonti**:
   - Tekoälyagentti luo dynaamisia SQL-kyselyitä kontekstin ja käyttäjän tarpeiden perusteella.
   - Esimerkki: SQL-kyselyiden mukauttaminen tulosten suodattamiseksi budjetin, päivämäärien ja kiinnostuksen kohteiden perusteella.

#### Sovellukset

- **Automaattinen koodin generointi**: Luo koodikatkelmia tiettyjä tehtäviä varten.
- **SQL RAG-tekniikkana**: Käytä SQL-kyselyitä tietojen muokkaamiseen.
- **Ongelmanratkaisu**: Luo ja suorita koodia ongelmien ratkaisemiseksi.

**Esimerkki**:
Data-analyysiagentti:

1. **Tehtävä**: Analysoi tietojoukko trendien löytämiseksi.
2. **Vaiheet**:
   - Lataa tietojoukko.
   - Luo SQL-kyselyitä tietojen suodattamiseksi.
   - Suorita kyselyt ja hae tulokset.
   - Luo visualisointeja ja oivalluksia.
3. **Resurssit**: Pääsy tietojoukkoon ja SQL-ominaisuudet.
4. **Kokemus**: Hyödynnä aiempia tuloksia tulevien analyysien parantamiseksi.

#### Käytännön esimerkki: SQL:n käyttö Matkatoimistoagentissa

1. **Käyttäjän mieltymysten kerääminen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL-kyselyiden luominen**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL-kyselyiden suorittaminen**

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

4. **Suositusten luominen**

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

#### Esimerkkejä SQL-kyselyistä

1. **Lentokysely**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotellikysely**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Nähtävyyskysely**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Kun SQL:ää hyödynnetään osana hakuun täydennetyn generoinnin (RAG) tekniikkaa, Matkatoimistoagentin kaltaiset tekoälyagentit voivat hakea ja hyödyntää dynaamisesti olennaisia tietoja tarkkojen ja yksilöllisten suositusten tarjoamiseksi.

### Esimerkki metakognitiosta

Havainnollistetaan siis metakognition toteutusta luomalla yksinkertainen agentti, joka *arvioi päätöksentekoprosessiaan* ongelmaa ratkaistessaan. Tässä esimerkissä rakennamme järjestelmän, jossa agentti yrittää optimoida hotellin valintaa, mutta arvioi sitten omaa päättelyään ja mukauttaa strategiaansa tehdessään virheitä tai epäoptimaalisia valintoja.

Simuloimme tätä yksinkertaisella esimerkillä, jossa agentti valitsee hotelleja hinnan ja laadun yhdistelmän perusteella, mutta ”pohtii” päätöksiään ja mukauttaa toimintaansa sen mukaisesti.

#### Miten tämä havainnollistaa metakognitiota:

1. **Alkuperäinen päätös**: Agentti valitsee halvimman hotellin huomioimatta laadun vaikutusta.
2. **Pohdinta ja arviointi**: Alkuperäisen valinnan jälkeen agentti tarkistaa käyttäjän palautteen avulla, oliko hotelli ”huono” valinta. Jos se huomaa hotellin laadun olleen liian heikko, se pohtii päättelyään.
3. **Strategian mukauttaminen**: Agentti muuttaa strategiaansa pohdintansa perusteella ja vaihtaa ”halvimmasta” vaihtoehdosta ”korkeimpaan_laatuun”, mikä parantaa sen päätöksentekoprosessia tulevilla kierroksilla.

Tässä on esimerkki:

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

#### Agenttien metakognitiiviset kyvyt

Tärkeintä tässä on agentin kyky:
- Arvioida aiempia valintojaan ja päätöksentekoprosessiaan.
- Mukauttaa strategiaansa tämän pohdinnan perusteella eli toteuttaa metakognitiota käytännössä.

Tämä on metakognition yksinkertainen muoto, jossa järjestelmä pystyy mukauttamaan päättelyprosessiaan sisäisen palautteen perusteella.

### Yhteenveto

Metakognitio on tehokas työkalu, joka voi merkittävästi parantaa tekoälyagenttien kyvykkyyksiä. Kun mukaan sisällytetään metakognitiivisia prosesseja, voit suunnitella älykkäämpiä, mukautumiskykyisempiä ja tehokkaampia agentteja. Tutustu lisäresurssien avulla tekoälyagenttien metakognition kiehtovaan maailmaan.

### Lisää kysymyksiä metakognition suunnittelumallista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Edellinen oppitunti

[Moniagenttijärjestelmien suunnittelumalli](../08-multi-agent/README.md)

## Seuraava oppitunti

[Tekoälyagentit tuotantokäytössä](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->