[![Moniagenttisuunnittelu](../../../translated_images/fi/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_
# Metakognitio tekoälyagenteissa

## Johdanto

Tämä [Python-muistikirja](./code_samples/09-python-agent-framework.ipynb) toimii Foundry-projektissa CLI-kirjautumistasi käyttäen. Seuraa [kurssin määritysohjeita](../00-course-setup/README.md#verify-your-setup); alla erillisessä esimerkissä näytettyä API-avainta ei tarvita muistikirjassa.

Tervetuloa oppitunnille, joka käsittelee tekoälyagenttien metakognitiota! Tämä luku on tarkoitettu aloittelijoille, joita kiinnostaa, miten tekoälyagentit voivat pohtia omia ajatteluprosessejaan. Oppitunnin lopussa ymmärrät keskeiset käsitteet ja osaat soveltaa metakognitiota tekoälyagenttien suunnitteluun käytännön esimerkkien avulla.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

1. Ymmärtää agenttien määrittelyssä käytettävien päättelysilmukoiden merkityksen.
2. Käyttää suunnittelu- ja arviointitekniikoita itseään korjaavien agenttien tukemiseen.
3. Luoda omia agentteja, jotka pystyvät käsittelemään koodia tehtävien suorittamiseksi.

## Johdatus metakognitioon

Metakognitiolla tarkoitetaan korkeamman tason kognitiivisia prosesseja, joihin kuuluu oman ajattelun pohtiminen. Tekoälyagenttien kohdalla tämä tarkoittaa kykyä arvioida ja mukauttaa toimintaansa itsetuntemuksen ja aiempien kokemusten perusteella. Metakognitio eli ”ajattelun ajatteleminen” on tärkeä käsite agenttisen tekoälyn järjestelmien kehittämisessä. Siihen kuuluu, että tekoälyjärjestelmät tiedostavat omat sisäiset prosessinsa ja pystyvät seuraamaan, säätelemään ja mukauttamaan toimintaansa sen mukaisesti. Näin toimimme myös itse, kun luemme tilannetta tai tarkastelemme ongelmaa. Tämä itsetuntemus voi auttaa tekoälyjärjestelmiä tekemään parempia päätöksiä, tunnistamaan virheitä ja parantamaan suorituskykyään ajan mittaan – ja kytkeytyy jälleen Turingin testiin ja keskusteluun siitä, aikooko tekoäly ottaa vallan.

Agenttisen tekoälyn järjestelmien yhteydessä metakognitio voi auttaa ratkaisemaan useita haasteita, kuten:
- Läpinäkyvyys: Varmistetaan, että tekoälyjärjestelmät pystyvät selittämään päättelynsä ja päätöksensä.
- Päättely: Parannetaan tekoälyjärjestelmien kykyä yhdistellä tietoa ja tehdä perusteltuja päätöksiä.
- Mukautuminen: Annetaan tekoälyjärjestelmille mahdollisuus mukautua uusiin ympäristöihin ja muuttuviin olosuhteisiin.
- Havainnointi: Parannetaan tekoälyjärjestelmien tarkkuutta niiden tunnistaessa ja tulkitessa ympäristöstään saatavaa dataa.

### Mitä metakognitio on?

Metakognitio eli ”ajattelun ajatteleminen” on korkeamman tason kognitiivinen prosessi, johon kuuluu omien kognitiivisten prosessien tiedostaminen ja sääteleminen. Tekoälyn alalla metakognitio antaa agenteille valmiudet arvioida ja mukauttaa strategioitaan ja toimintaansa, mikä parantaa niiden ongelmanratkaisu- ja päätöksentekokykyä. Kun ymmärrät metakognitiota, voit suunnitella tekoälyagentteja, jotka ovat paitsi älykkäämpiä myös mukautuvampia ja tehokkaampia. Aidossa metakognitiossa tekoälyn voisi nähdä pohtivan nimenomaisesti omaa päättelyään.

Esimerkki: ”Asetin halvemmat lennot etusijalle, koska… Saatan jättää suorat lennot huomioimatta, joten tarkistan asian uudelleen.”
Sen seuraaminen, miten tai miksi tietty reitti valittiin.
- Sen huomaaminen, että virheitä syntyi, koska edellisen kerran käyttäjän mieltymyksiin luotettiin liikaa. Tämän perusteella agentti muuttaa päätöksentekostrategiaansa eikä vain lopullista suositusta.
- Mallien tunnistaminen, esimerkiksi: ”Aina kun käyttäjä mainitsee, että jokin on ’liian ruuhkainen’, minun ei pitäisi vain poistaa tiettyjä nähtävyyksiä vaan myös huomata, että tapani valita ’suosituimmat nähtävyydet’ on virheellinen, jos järjestän ne aina suosion mukaan.”

### Metakognition merkitys tekoälyagenteissa

Metakognitiolla on tekoälyagenttien suunnittelussa keskeinen rooli useista syistä:

![Metakognition merkitys](../../../translated_images/fi/importance-of-metacognition.b381afe9aae352f7.webp)

- Itsereflektio: Agentit voivat arvioida omaa suorituskykyään ja tunnistaa parannuskohteita.
- Mukautuvuus: Agentit voivat muuttaa strategioitaan aiempien kokemusten ja ympäristön muutosten perusteella.
- Virheiden korjaaminen: Agentit voivat havaita ja korjata virheitä itsenäisesti, mikä johtaa tarkempiin tuloksiin.
- Resurssienhallinta: Agentit voivat optimoida resurssien, kuten ajan ja laskentatehon, käyttöä suunnittelemalla ja arvioimalla toimintaansa.

## Tekoälyagentin osat

Ennen metakognitiivisiin prosesseihin syventymistä on tärkeää ymmärtää tekoälyagentin perusosat. Tekoälyagentti koostuu yleensä seuraavista:

- Persoona: Agentin persoonallisuus ja ominaisuudet, jotka määrittävät, miten se on vuorovaikutuksessa käyttäjien kanssa.
- Työkalut: Agentin kyvyt ja toiminnot.
- Taido: Agentin hallitsema tieto ja asiantuntemus.

Nämä osat toimivat yhdessä ja muodostavat ”asiantuntijayksikön”, joka pystyy suorittamaan tiettyjä tehtäviä.

**Esimerkki**:
Ajatellaan matkailuagenttia, joka ei ainoastaan suunnittele lomaasi vaan myös muuttaa suunnitelmaansa reaaliaikaisen datan ja asiakkaiden aiempien matkakokemusten perusteella.

### Esimerkki: Metakognitio matkailuagenttipalvelussa

Kuvittele suunnittelevasi tekoälyllä toimivaa matkailuagenttipalvelua. Tämä ”Travel Agent” auttaa käyttäjiä suunnittelemaan lomiaan. Metakognition hyödyntämiseksi Travel Agentin on arvioitava ja mukautettava toimintaansa itsetuntemuksen ja aiempien kokemusten perusteella. Metakognitiota voidaan hyödyntää esimerkiksi näin:

#### Nykyinen tehtävä

Nykyisenä tehtävänä on auttaa käyttäjää suunnittelemaan matka Pariisiin.

#### Tehtävän suorittamisen vaiheet

1. **Käyttäjän mieltymysten selvittäminen**: Kysy käyttäjältä matkapäivistä, budjetista ja kiinnostuksen kohteista (kuten museoista, ruoasta ja ostoksista)sekä erityisvaatimuksista.
2. **Tietojen hakeminen**: Etsi käyttäjän mieltymyksiä vastaavia lentoja, majoituksia, nähtävyyksiä ja ravintoloita.
3. **Suositusten laatiminen**: Laadi henkilökohtainen matkasuunnitelma, joka sisältää lentotiedot, hotellivaraukset ja ehdotuksia aktiviteeteiksi.
4. **Palautteen perusteella mukauttaminen**: Pyydä käyttäjältä palautetta suosituksista ja tee tarvittavat muutokset.

#### Tarvittavat resurssit

- Pääsy lentojen ja hotellien varauspalveluiden tietokantoihin.
- Tiedot pariisilaisista nähtävyyksistä ja ravintoloista.
- Aiemmista vuorovaikutustilanteista saatu käyttäjäpalaute.

#### Kokemus ja itsereflektio

Travel Agent hyödyntää metakognitiota suorituskykynsä arvioimiseen ja aiemmista kokemuksista oppimiseen. Esimerkiksi:

1. **Käyttäjäpalautteen analysointi**: Travel Agent tarkastelee käyttäjäpalautetta selvittääkseen, mitkä suositukset saivat hyvän vastaanoton ja mitkä eivät. Se mukauttaa tulevia ehdotuksiaan tämän perusteella.
2. **Mukautuvuus**: Jos käyttäjä on aiemmin kertonut välttelevänsä ruuhkaisia paikkoja, Travel Agent välttää jatkossa suosittelemasta suosittuja nähtävyyksiä ruuhka-aikoina.
3. **Virheiden korjaaminen**: Jos Travel Agent teki aiemmassa varauksessa virheen, esimerkiksi suositteli hotellia, joka oli täyteen varattu, se oppii tarkistamaan saatavuuden huolellisemmin ennen suositusten tekemistä.

#### Käytännön esimerkki kehittäjille

Tässä on yksinkertaistettu esimerkki siitä, miltä Travel Agentin koodi voisi näyttää, kun siihen lisätään metakognitiota:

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

#### Miksi metakognitio on tärkeää

- **Itsereflektio**: Agentit voivat analysoida suorituskykyään ja tunnistaa parannuskohteita.
- **Mukautuvuus**: Agentit voivat muuttaa strategioitaan palautteen ja muuttuvien olosuhteiden perusteella.
- **Virheiden korjaaminen**: Agentit voivat havaita ja korjata virheitä itsenäisesti.
- **Resurssienhallinta**: Agentit voivat optimoida resurssien, kuten ajan ja laskentatehon, käyttöä.

Metakognition avulla Travel Agent voi antaa yksilöllisempiä ja tarkempia matkasuosituksia ja parantaa näin käyttäjäkokemusta kokonaisuudessaan.

---

## 2. Suunnittelu agenteissa

Suunnittelu on olennainen osa tekoälyagentin toimintaa. Siinä hahmotellaan tavoitteen saavuttamiseen tarvittavat vaiheet ottaen huomioon nykytilanne, resurssit ja mahdolliset esteet.

### Suunnittelun osatekijät

- **Nykyinen tehtävä**: Määrittele tehtävä selkeästi.
- **Tehtävän suorittamisen vaiheet**: Jaa tehtävä hallittaviin vaiheisiin.
- **Tarvittavat resurssit**: Tunnista tarvittavat resurssit.
- **Kokemus**: Hyödynnä aiempia kokemuksia suunnittelussa.

**Esimerkki**:
Seuraavassa ovat vaiheet, jotka Travel Agentin on suoritettava auttaakseen käyttäjää suunnittelemaan matkansa tehokkaasti:

### Travel Agentin vaiheet

1. **Käyttäjän mieltymysten selvittäminen**
   - Kysy käyttäjältä matkapäivistä, budjetista, kiinnostuksen kohteista ja erityisvaatimuksista.
   - Esimerkkejä: ”Milloin aiot matkustaa?” ”Minkä suuruinen budjettisi on?” ”Mistä aktiviteeteista pidät lomalla?”

2. **Tietojen hakeminen**
   - Etsi käyttäjän mieltymysten mukaisia matkustusvaihtoehtoja.
   - **Lennot**: Etsi saatavilla olevia lentoja käyttäjän budjetin ja toivottujen matkapäivien puitteissa.
   - **Majoitus**: Etsi hotelleja tai vuokrakohteita, jotka vastaavat käyttäjän sijaintia, hintaa ja palveluita koskevia toiveita.
   - **Nähtävyydet ja ravintolat**: Tunnista suosittuja nähtävyyksiä, aktiviteetteja ja ruokailuvaihtoehtoja, jotka vastaavat käyttäjän kiinnostuksen kohteita.

3. **Suositusten laatiminen**
   - Kokoa haetut tiedot henkilökohtaiseksi matkasuunnitelmaksi.
   - Anna esimerkiksi lentovaihtoehtoja, hotellivarauksia ja ehdotuksia aktiviteeteiksi ja varmista, että suositukset vastaavat käyttäjän mieltymyksiä.

4. **Matkasuunnitelman esittäminen käyttäjälle**
   - Jaa ehdotettu matkasuunnitelma käyttäjälle tarkistettavaksi.
   - Esimerkki: ”Tässä on ehdotus matkasuunnitelmaksi Pariisin-matkallesi. Se sisältää lentotiedot, hotellivaraukset sekä luettelon suositelluista aktiviteeteista ja ravintoloista. Kerro, mitä mieltä olet!"

5. **Palautteen kerääminen**
   - Pyydä käyttäjältä palautetta ehdotetusta matkasuunnitelmasta.
   - Esimerkkejä: ”Pidätkö lentovaihtoehdoista?” ”Sopiiko hotelli tarpeisiisi?” ”Haluaisitko lisätä tai poistaa joitakin aktiviteetteja?”

6. **Palautteen perusteella mukauttaminen**
   - Muokkaa matkasuunnitelmaa käyttäjän palautteen perusteella.
   - Tee tarvittavat muutokset lento-, majoitus- ja aktiviteettisuosituksiin, jotta ne vastaavat paremmin käyttäjän mieltymyksiä.

7. **Lopullinen vahvistus**
   - Esitä päivitetty matkasuunnitelma käyttäjälle lopullista vahvistusta varten.
   - Esimerkki: ”Tein palautteesi perusteella muutokset. Tässä on päivitetty matkasuunnitelma. Näyttääkö kaikki hyvältä?”

8. **Varausten tekeminen ja vahvistaminen**
   - Kun käyttäjä hyväksyy matkasuunnitelman, varaa lennot, majoitus ja mahdolliset etukäteen suunnitellut aktiviteetit.
   - Lähetä varausvahvistuksen tiedot käyttäjälle.

9. **Jatkuvan tuen tarjoaminen**
   - Ole käyttäjän käytettävissä, jos tämä tarvitsee muutoksia tai muuta apua ennen matkaa tai sen aikana.
   - Esimerkki: ”Jos tarvitset matkasi aikana lisäapua, ota minuun yhteyttä milloin tahansa!"

### Esimerkkikeskustelu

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

Aloitetaan tarkastelemalla RAG-työkalun ja ennakoivan kontekstin lataamisen eroa

![RAG ja kontekstin lataaminen](../../../translated_images/fi/rag-vs-context.9eae588520c00921.webp)

### Hakuavusteinen tekstin generointi (RAG)

RAG yhdistää hakujärjestelmän ja generatiivisen mallin. Kun käyttäjä tekee kyselyn, hakujärjestelmä hakee ulkoisesta lähteestä asiaankuuluvia asiakirjoja tai tietoja, joita käytetään generatiivisen mallin syötteen täydentämiseen. Tämä auttaa mallia tuottamaan tarkempia ja asiayhteyteen paremmin sopivia vastauksia.

RAG-järjestelmässä agentti hakee tietämyskannasta olennaista tietoa ja käyttää sitä sopivien vastausten tai toimintojen tuottamiseen.

### Korjaavan RAG:n lähestymistapa

Korjaavassa RAG-lähestymistavassa RAG-tekniikoita käytetään virheiden korjaamiseen ja tekoälyagenttien tarkkuuden parantamiseen. Tähän kuuluu:

1. **Kehotetekniikka**: Käytetään täsmällisiä kehotteita ohjaamaan agenttia olennaisen tiedon hakemisessa.
2. **Työkalu**: Toteutetaan algoritmeja ja mekanismeja, joiden avulla agentti voi arvioida haetun tiedon olennaisuutta ja tuottaa tarkkoja vastauksia.
3. **Arviointi**: Arvioidaan jatkuvasti agentin suorituskykyä ja tehdään muutoksia sen tarkkuuden ja tehokkuuden parantamiseksi.

#### Esimerkki: Korjaava RAG hakuagentissa

Tarkastellaan hakuagenttia, joka hakee verkosta tietoa vastatakseen käyttäjien kysymyksiin. Korjaava RAG-lähestymistapa voisi sisältää seuraavaa:

1. **Kehotetekniikka**: Muodostetaan hakukyselyjä käyttäjän syötteen perusteella.
2. **Työkalu**: Järjestetään ja suodatetaan hakutuloksia luonnollisen kielen käsittelyn ja koneoppimisalgoritmien avulla.
3. **Arviointi**: Analysoidaan käyttäjäpalautetta haetun tiedon epätarkkuuksien tunnistamiseksi ja korjaamiseksi.

### Korjaava RAG Travel Agentissa

Korjaava RAG (Hakuavusteinen tekstin generointi) parantaa tekoälyn kykyä hakea ja tuottaa tietoa sekä korjata mahdolliset epätarkkuudet. Katsotaan, miten Travel Agent voi hyödyntää korjaavaa RAG-lähestymistapaa tarkempien ja olennaisempien matkasuositusten antamiseen.

Tähän kuuluu:

- **Kehotetekniikka:** Käytetään täsmällisiä kehotteita ohjaamaan agenttia olennaisen tiedon hakemisessa.
- **Työkalu:** Toteutetaan algoritmeja ja mekanismeja, joiden avulla agentti voi arvioida haetun tiedon olennaisuutta ja tuottaa tarkkoja vastauksia.
- **Arviointi:** Arvioidaan jatkuvasti agentin suorituskykyä ja tehdään muutoksia sen tarkkuuden ja tehokkuuden parantamiseksi.

#### Korjaavan RAG:n käyttöönoton vaiheet Travel Agentissa

1. **Ensimmäinen vuorovaikutus käyttäjän kanssa**
   - Travel Agent selvittää käyttäjän alustavat mieltymykset, kuten matkakohteen, matkapäivät, budjetin ja kiinnostuksen kohteet.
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
   - Travel Agent hakee käyttäjän mieltymysten perusteella tietoa lennoista, majoituksista, nähtävyyksistä ja ravintoloista.
   - Esimerkki:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Alustavien suositusten laatiminen**
   - Travel Agent käyttää haettuja tietoja henkilökohtaisen matkasuunnitelman laatimiseen.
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
   - **Kehotetekniikka**: Travel Agent muodostaa uusia hakukyselyjä käyttäjäpalautteen perusteella.
     - Esimerkki:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Työkalu**: Travel Agent käyttää algoritmeja uusien hakutulosten järjestämiseen ja suodattamiseen ja painottaa käyttäjäpalautteen mukaista olennaisuutta.
     - Esimerkki:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Arviointi**: Travel Agent arvioi jatkuvasti suositustensa olennaisuutta ja tarkkuutta analysoimalla käyttäjäpalautetta ja tekemällä tarvittavat muutokset.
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

Tässä on yksinkertaistettu Python-koodiesimerkki, jossa korjaavaa RAG-lähestymistapaa hyödynnetään Travel Agentissa:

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

### Ennakoiva kontekstin lataaminen

Ennakoivassa kontekstin lataamisessa malliin ladataan olennaista kontekstia tai taustatietoa ennen kyselyn käsittelyä. Näin malli saa nämä tiedot käyttöönsä heti alusta alkaen, mikä voi auttaa sitä tuottamaan paremmin perusteltuja vastauksia ilman, että sen tarvitsee hakea lisätietoja käsittelyn aikana.

Tässä on yksinkertaistettu esimerkki siitä, miltä ennakoiva kontekstin lataaminen voisi näyttää Pythonilla toteutetussa matkatoimistosovelluksessa:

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

1. **Alustus (`__init__` metodi)**: Luokka `TravelAgent` lataa valmiiksi sanakirjan, joka sisältää tietoja suosituista matkakohteista, kuten Pariisista, Tokiosta, New Yorkista ja Sydneystä. Sanakirja sisältää kunkin kohteen tiedot, kuten maan, valuutan, kielen ja tärkeimmät nähtävyydet.

2. **Tietojen hakeminen (`get_destination_info` metodi)**: Kun käyttäjä kysyy tietystä matkakohteesta, `get_destination_info` metodi hakee olennaiset tiedot valmiiksi ladatusta kontekstisanakirjasta.

Kun konteksti ladataan valmiiksi, matkatoimistosovellus voi vastata käyttäjien kysymyksiin nopeasti ilman, että sen tarvitsee hakea näitä tietoja ulkoisesta lähteestä reaaliajassa. Tämä tehostaa sovellusta ja tekee siitä responsiivisemman.

### Suunnitelman pohjustaminen tavoitteella ennen iterointia

Suunnitelman pohjustaminen tavoitteella tarkoittaa sitä, että työ aloitetaan mielessä selkeä päämäärä tai tavoiteltu lopputulos. Määrittämällä tavoitteen etukäteen malli voi käyttää sitä ohjenuorana koko iteratiivisen prosessin ajan. Näin jokainen iteraatio vie kohti haluttua lopputulosta, mikä tekee prosessista tehokkaamman ja tavoitteellisemman.

Tässä on esimerkki siitä, miten Pythonilla toteutettu matkatoimisto voisi pohjustaa matkasuunnitelman tavoitteella ennen sen iteratiivista kehittämistä:

### Tilanne

Matkatoimisto haluaa suunnitella asiakkaalle yksilöllisen loman. Tavoitteena on luoda matkasuunnitelma, joka maksimoi asiakkaan tyytyväisyyden hänen mieltymystensä ja budjettinsa perusteella.

### Vaiheet

1. Määritä asiakkaan mieltymykset ja budjetti.
2. Pohjusta alustava suunnitelma näiden mieltymysten perusteella.
3. Tarkenna suunnitelmaa iteroimalla ja optimoi se asiakkaan tyytyväisyyden mukaan.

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

1. **Alustus (`__init__` metodi)**: Luokka `TravelAgent` alustetaan mahdollisten matkakohteiden luettelolla. Kullakin kohteella on ominaisuuksia, kuten nimi, hinta ja aktiviteetin tyyppi.

2. **Suunnitelman pohjustaminen (`bootstrap_plan` metodi)**: Tämä metodi luo alustavan matkasuunnitelman asiakkaan mieltymysten ja budjetin perusteella. Se käy läpi matkakohteiden luettelon ja lisää suunnitelmaan kohteet, jotka vastaavat asiakkaan mieltymyksiä ja sopivat budjettiin.

3. **Mieltymysten vastaavuuden tarkistaminen (`match_preferences` metodi)**: Tämä metodi tarkistaa, vastaako matkakohde asiakkaan mieltymyksiä.

4. **Suunnitelman iteroiminen (`iterate_plan` metodi)**: Tämä metodi tarkentaa alustavaa suunnitelmaa yrittämällä korvata suunnitelman jokaisen matkakohteen sopivammalla vaihtoehdolla asiakkaan mieltymysten ja budjettirajoitusten perusteella.

5. **Kustannusten laskeminen (`calculate_cost` metodi)**: Tämä metodi laskee nykyisen suunnitelman kokonaiskustannukset, mahdollinen uusi matkakohde mukaan lukien.

#### Esimerkin käyttö

- **Alustava suunnitelma**: Matkatoimisto luo alustavan suunnitelman asiakkaan nähtävyyksiin tutustumista koskevien mieltymysten ja $2000.
- **Tarkennettu suunnitelma**: Matkatoimisto iteroi suunnitelmaa ja optimoi sen asiakkaan mieltymysten ja budjetin mukaan.

Pohjustamalla suunnitelman selkeällä tavoitteella (esimerkiksi maksimoimalla asiakkaan tyytyväisyys) ja tarkentamalla sitä iteroimalla matkatoimisto voi luoda asiakkaalle yksilöllisen ja optimoidun matkasuunnitelman. Tällä lähestymistavalla varmistetaan, että matkasuunnitelma vastaa asiakkaan mieltymyksiä ja budjettia alusta alkaen ja paranee jokaisen iteraation myötä.

### LLM:n hyödyntäminen uudelleenjärjestämiseen ja pisteytykseen

Suuria kielimalleja (LLM:iä) voidaan käyttää uudelleenjärjestämiseen ja pisteytykseen arvioimalla haettujen asiakirjojen tai tuotettujen vastausten relevanssia ja laatua. Näin se toimii:

**Haku:** Alkuvaiheen haussa noudetaan kyselyn perusteella joukko ehdokasasiakirjoja tai -vastauksia.

**Uudelleenjärjestäminen:** LLM arvioi ehdokkaat ja järjestää ne uudelleen niiden relevanssin ja laadun perusteella. Näin varmistetaan, että olennaisimmat ja laadukkaimmat tiedot esitetään ensin.

**Pisteytys:** LLM antaa kullekin ehdokkaalle sen relevanssia ja laatua kuvaavan pistemäärän. Tämä auttaa valitsemaan käyttäjälle parhaan vastauksen tai asiakirjan.

Hyödyntämällä LLM:iä uudelleenjärjestämiseen ja pisteytykseen järjestelmä voi tarjota tarkempaa ja kontekstin kannalta olennaisempaa tietoa, mikä parantaa käyttäjäkokemusta kokonaisuudessaan.

Tässä on esimerkki siitä, miten matkatoimisto voisi käyttää suurta kielimallia (LLM:ää) matkakohteiden uudelleenjärjestämiseen ja pisteytykseen käyttäjän mieltymysten perusteella Pythonilla:

#### Tilanne – matkustaminen mieltymysten perusteella

Matkatoimisto haluaa suositella asiakkaalle parhaita matkakohteita hänen mieltymystensä perusteella. LLM auttaa järjestämään kohteet uudelleen ja pisteyttämään ne, jotta esille nousevat olennaisimmat vaihtoehdot.

#### Vaiheet:

1. Kerää käyttäjän mieltymykset.
2. Hae luettelo mahdollisista matkakohteista.
3. Järjestä kohteet uudelleen ja pisteytä ne LLM:n avulla käyttäjän mieltymysten perusteella.

Näin voit päivittää edellisen esimerkin Azure OpenAI Services -palvelun käyttöä varten:

#### Vaatimukset

1. Sinulla on oltava Azure-tilaus.
2. Luo Azure OpenAI -resurssi ja hanki sen API-avain.

#### Esimerkkikoodi Pythonilla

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

1. **Alustus**: Luokka `TravelAgent` alustetaan mahdollisten matkakohteiden luettelolla. Kullakin kohteella on ominaisuuksia, kuten nimi ja kuvaus.

2. **Suositusten hakeminen (`get_recommendations` metodi)**: Tämä metodi muodostaa käyttäjän mieltymysten perusteella kehotteen Azure OpenAI -palvelulle ja lähettää HTTP POST -pyynnön Azure OpenAI API:lle saadakseen uudelleenjärjestetyt ja pisteytetyt matkakohteet.

3. **Kehotteen muodostaminen (`generate_prompt` metodi)**: Tämä metodi muodostaa Azure OpenAI -palvelulle kehotteen, joka sisältää käyttäjän mieltymykset ja matkakohteiden luettelon. Kehote ohjaa mallia järjestämään matkakohteet uudelleen ja pisteyttämään ne annettujen mieltymysten perusteella.

4. **API-kutsu**: Tätä `requests` kirjastoa käytetään HTTP POST -pyynnön lähettämiseen Azure OpenAI API -päätepisteeseen. Vastauksessa ovat uudelleenjärjestetyt ja pisteytetyt matkakohteet.

5. **Esimerkin käyttö**: Matkatoimisto kerää käyttäjän mieltymykset (esimerkiksi kiinnostuksen nähtävyyksiin tutustumiseen ja monimuotoisiin kulttuureihin) ja käyttää Azure OpenAI -palvelua saadakseen uudelleenjärjestetyt ja pisteytetyt matkakohdesuositukset.

Muista korvata `your_azure_openai_api_key` omalla Azure OpenAI API -avaimellasi ja `https://your-endpoint.com/...` Azure OpenAI -käyttöönoton todellisella päätepisteen URL-osoitteella.

Hyödyntämällä LLM:ää uudelleenjärjestämiseen ja pisteytykseen matkatoimisto voi tarjota asiakkaille yksilöllisempiä ja olennaisempia matkasuosituksia, mikä parantaa heidän kokonaiskokemustaan.

### RAG: kehottamistekniikka vai työkalu

Hakuun täydennettyä generointia (RAG:ia) voidaan käyttää tekoälyagenttien kehityksessä sekä kehottamistekniikkana että työkaluna. Näiden kahden eron ymmärtäminen auttaa hyödyntämään RAG:ia tehokkaammin projekteissasi.

#### RAG kehottamistekniikkana

**Mitä se on?**

- Kehottamistekniikkana RAG tarkoittaa sellaisten kyselyjen tai kehotteiden muotoilemista, jotka ohjaavat olennaisten tietojen hakemista suuresta tietovarannosta tai tietokannasta. Näitä tietoja käytetään sitten vastausten tai toimintojen tuottamiseen.

**Miten se toimii:**

1. **Kehotteiden muotoilu**: Luo tehtävän tai käyttäjän syötteen perusteella hyvin jäsenneltyjä kehotteita tai kyselyitä.
2. **Tietojen hakeminen**: Etsi kehotteiden avulla olennaisia tietoja olemassa olevasta tietopohjasta tai aineistosta.
3. **Vastauksen tuottaminen**: Yhdistä haetut tiedot generatiivisiin tekoälymalleihin kattavan ja johdonmukaisen vastauksen tuottamiseksi.

**Esimerkki matkatoimistosta**:

- Käyttäjän syöte: "Haluan käydä museoissa Pariisissa."
- Kehote: "Etsi Pariisin parhaat museot."
- Haetut tiedot: tietoja Louvresta, Musée d'Orsaysta ja muista museoista.
- Tuotettu vastaus: "Tässä on Pariisin parhaita museoita: Louvre, Musée d'Orsay ja Centre Pompidou."

#### RAG työkaluna

**Mitä se on?**

- Työkaluna RAG on integroitu järjestelmä, joka automatisoi hakemisen ja generoinnin. Näin kehittäjien on helpompi toteuttaa monimutkaisia tekoälytoimintoja muotoilematta kehotteita manuaalisesti jokaista kyselyä varten.

**Miten se toimii:**

1. **Integrointi**: Upota RAG tekoälyagentin arkkitehtuuriin, jolloin se hoitaa haku- ja generointitehtävät automaattisesti.
2. **Automaatio**: Työkalu hallitsee koko prosessia käyttäjän syötteen vastaanottamisesta lopullisen vastauksen tuottamiseen ilman, että jokaiseen vaiheeseen tarvitaan erillisiä kehotteita.
3. **Tehokkuus**: Parantaa agentin suorituskykyä sujuvoittamalla haku- ja generointiprosessia, mikä mahdollistaa nopeammat ja tarkemmat vastaukset.

**Esimerkki matkatoimistosta**:

- Käyttäjän syöte: "Haluan käydä museoissa Pariisissa."
- RAG-työkalu: hakee automaattisesti museotietoja ja tuottaa vastauksen.
- Tuotettu vastaus: "Tässä on Pariisin parhaita museoita: Louvre, Musée d'Orsay ja Centre Pompidou."

### Vertailu

| Ominaisuus                 | Kehottamistekniikka                                        | Työkalu                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuaalinen vs. automaattinen**| Kehotteet muotoillaan manuaalisesti jokaista kyselyä varten.               | Haku- ja generointiprosessi on automatisoitu.       |
| **Hallinta**            | Tarjoaa enemmän hallintaa hakuprosessiin.             | Sujuvoittaa ja automatisoi hakua ja generointia.|
| **Joustavuus**        | Mahdollistaa tarpeisiin mukautettujen kehotteiden luomisen.      | Tehokkaampi laajamittaisissa toteutuksissa.       |
| **Monimutkaisuus**         | Edellyttää kehotteiden laatimista ja hienosäätöä.                  | Helpompi integroida tekoälyagentin arkkitehtuuriin. |

### Käytännön esimerkkejä

**Esimerkki kehottamistekniikasta:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Esimerkki työkalusta:**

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

Relevanssin arviointi on olennainen osa tekoälyagentin suorituskykyä. Sen avulla varmistetaan, että agentin hakemat ja tuottamat tiedot ovat käyttäjälle sopivia, tarkkoja ja hyödyllisiä. Tarkastellaan, miten relevanssia voidaan arvioida tekoälyagenteissa, ja tutustutaan käytännön esimerkkeihin ja tekniikoihin.

#### Relevanssin arvioinnin keskeiset käsitteet

1. **Kontekstin ymmärtäminen**:
   - Agentin on ymmärrettävä käyttäjän kyselyn konteksti, jotta se voi hakea ja tuottaa olennaisia tietoja.
   - Esimerkki: Jos käyttäjä kysyy "Parhaat ravintolat Pariisissa", agentin tulisi ottaa huomioon käyttäjän mieltymykset, kuten ruokalaji ja budjetti.

2. **Tarkkuus**:
   - Agentin tarjoamien tietojen tulee olla tosiasioiltaan oikeita ja ajan tasalla.
   - Esimerkki: Suosittele tällä hetkellä avoinna olevia ravintoloita, joilla on hyvät arvostelut, vanhentuneiden tai suljettujen vaihtoehtojen sijaan.

3. **Käyttäjän aikomus**:
   - Agentin tulisi päätellä käyttäjän kyselyn taustalla oleva aikomus, jotta se voi tarjota mahdollisimman olennaisia tietoja.
   - Esimerkki: Jos käyttäjä kysyy "edullisia hotelleja", agentin tulisi painottaa kohtuuhintaisia vaihtoehtoja.

4. **Palautesilmukka**:
   - Jatkuva käyttäjäpalautteen kerääminen ja analysointi auttaa agenttia kehittämään relevanssin arviointiprosessiaan.
   - Esimerkki: Sisällytä käyttäjien aiemmista suosituksista antamat arviot ja palaute tulevien vastausten parantamiseksi.

#### Käytännön tekniikoita relevanssin arviointiin

1. **Relevanssipisteytys**:
   - Anna kullekin haetulle kohteelle relevanssipistemäärä sen perusteella, kuinka hyvin se vastaa käyttäjän kyselyä ja mieltymyksiä.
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
   - Suodata epäolennaiset kohteet pois ja järjestä loput relevanssipisteiden mukaan.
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
   - Kerää käyttäjäpalautetta annetuista suosituksista ja käytä sitä tulevien relevanssiarviointien säätämiseen.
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

Aikomuksen perusteella tehtävässä haussa ymmärretään ja tulkitaan käyttäjän kyselyn taustalla oleva tarkoitus tai tavoite, jotta voidaan hakea ja tuottaa mahdollisimman olennaisia ja hyödyllisiä tietoja. Tässä lähestymistavassa mennään pelkkää avainsanojen täsmäämistä pidemmälle ja pyritään ymmärtämään käyttäjän todelliset tarpeet ja konteksti.

#### Aikomuksen perusteella tehtävän haun keskeiset käsitteet

1. **Käyttäjän aikomuksen ymmärtäminen**:
   - Käyttäjän aikomukset voidaan jakaa kolmeen päätyyppiin: tiedonhakuun, navigointiin ja asiointiin.
     - **Tiedonhakuaikomus**: Käyttäjä etsii tietoa aiheesta (esim. "Mitkä ovat Pariisin parhaat museot?").
     - **Navigointiaikomus**: Käyttäjä haluaa siirtyä tietylle verkkosivustolle tai sivulle (esim. "Louvren virallinen verkkosivusto").
     - **Asiointiaikomus**: Käyttäjä haluaa tehdä jonkin toimen, kuten varata lennon tai tehdä ostoksen (esim. "Varaa lento Pariisiin").

2. **Kontekstin ymmärtäminen**:
   - Käyttäjän kyselyn kontekstin analysointi auttaa tunnistamaan aikomuksen tarkasti. Siinä otetaan huomioon aiemmat vuorovaikutustilanteet, käyttäjän mieltymykset ja nykyisen kyselyn yksityiskohdat.

3. **Luonnollisen kielen käsittely (NLP)**:
   - NLP-tekniikoita käytetään käyttäjien esittämien luonnollisen kielen kyselyiden ymmärtämiseen ja tulkitsemiseen. Tällaisia tehtäviä ovat esimerkiksi entiteettien tunnistaminen, tunneanalyysi ja kyselyn jäsentäminen.

4. **Personointi**:
   - Hakutulosten personointi käyttäjän historian, mieltymysten ja palautteen perusteella parantaa haettujen tietojen relevanssia.

#### Käytännön esimerkki: aikomuksen perusteella tehtävä haku matkatoimistossa

Katsotaan Travel Agentia esimerkkinä siitä, miten aikomuksen perusteella tehtävä haku voidaan toteuttaa.

1. **Käyttäjän mieltymysten kerääminen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Käyttäjän tarkoituksen ymmärtäminen**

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

4. **Tulosten hakeminen ja mukauttaminen**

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

5. **Esimerkin käyttö**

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

Koodia tuottavat agentit käyttävät generatiivisia tekoälymalleja koodin kirjoittamiseen ja suorittamiseen. Nämä agentit voivat ratkaista monimutkaisia ongelmia, automatisoida tehtäviä ja tarjota arvokkaita oivalluksia tuottamalla ja suorittamalla koodia eri ohjelmointikielillä.

#### Käytännön sovellukset

1. **Automaattinen koodin generointi**: Luo koodinpätkiä tiettyjä tehtäviä varten, kuten data-analyysiin, verkkosivujen tietojen poimintaan tai koneoppimiseen.
2. **SQL RAG-tekniikkana**: Hae ja käsittele tietokantojen tietoja SQL-kyselyillä.
3. **Ongelmanratkaisu**: Luo ja suorita koodia tiettyjen ongelmien ratkaisemiseksi, esimerkiksi algoritmien optimointiin tai tietojen analysointiin.

#### Esimerkki: data-analyysiin tarkoitettu koodia tuottava agentti

Kuvittele, että suunnittelet koodia tuottavaa agenttia. Se voisi toimia näin:

1. **Tehtävä**: Analysoi tietojoukko trendien ja mallien tunnistamiseksi.
2. **Vaiheet**:
   - Lataa tietojoukko data-analyysityökaluun.
   - Luo SQL-kyselyitä tietojen suodattamista ja koostamista varten.
   - Suorita kyselyt ja hae tulokset.
   - Luo tulosten avulla visualisointeja ja oivalluksia.
3. **Tarvittavat resurssit**: Pääsy tietojoukkoon, data-analyysityökalut ja SQL-ominaisuudet.
4. **Kokemus**: Paranna tulevien analyysien tarkkuutta ja osuvuutta aiempien analyysitulosten avulla.

### Esimerkki: koodia tuottava matka-agentti

Tässä esimerkissä suunnittelemme koodia tuottavan agentin, matka-agentin, joka auttaa käyttäjiä matkojen suunnittelussa tuottamalla ja suorittamalla koodia. Agentti voi hoitaa esimerkiksi matkavaihtoehtojen hakemisen, tulosten suodattamisen ja matkasuunnitelman kokoamisen generatiivisen tekoälyn avulla.

#### Koodia tuottavan agentin yleiskatsaus

1. **Käyttäjän mieltymysten kerääminen**: Kerää käyttäjän antamia tietoja, kuten määränpään, matkapäivät, budjetin ja kiinnostuksenkohteet.
2. **Tiedonhakukoodin tuottaminen**: Tuottaa koodinpätkiä lentoja, hotelleja ja nähtävyyksiä koskevien tietojen hakemiseen.
3. **Tuotetun koodin suorittaminen**: Suorittaa tuotetun koodin reaaliaikaisten tietojen hakemiseksi.
4. **Matkasuunnitelman laatiminen**: Kokoaa haetut tiedot yksilölliseksi matkasuunnitelmaksi.
5. **Palautteen perusteella mukauttaminen**: Vastaanottaa käyttäjän palautetta ja tuottaa tarvittaessa koodin uudelleen tulosten tarkentamiseksi.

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

3. **Tuotetun koodin suorittaminen**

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

4. **Matkasuunnitelman laatiminen**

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

Taulun skeeman perusteella kyselyiden generointia voidaan tehostaa hyödyntämällä ympäristön huomioimista ja päättelyä.

Tässä on esimerkki siitä, miten tämä voidaan tehdä:

1. **Skeeman ymmärtäminen**: Järjestelmä ymmärtää taulun skeeman ja käyttää näitä tietoja kyselyiden generoinnin pohjana.
2. **Palautteen perusteella mukauttaminen**: Järjestelmä mukauttaa käyttäjän mieltymyksiä palautteen perusteella ja päättelee, mitä skeeman kenttiä on päivitettävä.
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

#### Selitys – palautteen perusteella tehtävä varaaminen

1. **Skeeman huomioiminen**: Sanakirja `schema` määrittää, miten mieltymyksiä mukautetaan palautteen perusteella. Se sisältää kenttiä, kuten `favorites` ja `avoid`, sekä niihin liittyvät mukautukset.
2. **Mieltymysten mukauttaminen (`adjust_based_on_feedback` metodi)**: Tämä metodi mukauttaa mieltymyksiä käyttäjän palautteen ja skeeman perusteella.
3. **Ympäristöön perustuvat mukautukset (`adjust_based_on_environment` metodi)**: Tämä metodi mukauttaa muutokset skeeman ja palautteen perusteella.
4. **Kyselyiden luominen ja suorittaminen**: Järjestelmä tuottaa koodia päivitettyjen lento- ja hotellitietojen hakemiseen mukautettujen mieltymysten perusteella ja simuloi kyselyiden suorittamista.
5. **Matkasuunnitelman laatiminen**: Järjestelmä luo päivitetyn matkasuunnitelman uusien lento-, hotelli- ja nähtävyystietojen perusteella.

Kun järjestelmä huomioi ympäristön ja päättelee skeeman perusteella, se voi luoda tarkempia ja osuvampia kyselyitä. Tämä johtaa parempiin matkasuosituksiin ja yksilöllisempään käyttökokemukseen.

### SQL:n käyttö hakuvahvisteisessa generoinnissa (RAG) tekniikkana

SQL (Structured Query Language) on tehokas työkalu tietokantojen käsittelyyn. Kun SQL:ää käytetään osana hakuvahvisteista generointia (RAG) -lähestymistapaa, sillä voidaan hakea tietokannoista olennaisia tietoja, joiden perusteella tekoälyagentit voivat muodostaa vastauksia tai toimia. Tutustutaan siihen, miten SQL:ää voidaan käyttää RAG-tekniikkana matka-agentin yhteydessä.

#### Keskeiset käsitteet

1. **Tietokannan käsittely**:
   - SQL:ää käytetään tietokantojen kyselyihin, olennaisten tietojen hakemiseen ja tietojen käsittelyyn.
   - Esimerkki: lentotietojen, hotellitietojen ja nähtävyyksien hakeminen matkatietokannasta.

2. **RAG-integraatio**:
   - SQL-kyselyt muodostetaan käyttäjän syötteiden ja mieltymysten perusteella.
   - Haettuja tietoja käytetään sitten yksilöllisten suositusten tai toimintojen tuottamiseen.

3. **Dynaaminen kyselyiden generointi**:
   - Tekoälyagentti luo dynaamisia SQL-kyselyitä kontekstin ja käyttäjän tarpeiden perusteella.
   - Esimerkki: SQL-kyselyiden mukauttaminen tulosten suodattamiseksi budjetin, päivämäärien ja kiinnostuksenkohteiden perusteella.

#### Sovellukset

- **Automaattinen koodin generointi**: Luo koodinpätkiä tiettyjä tehtäviä varten.
- **SQL RAG-tekniikkana**: Käsittele tietoja SQL-kyselyillä.
- **Ongelmanratkaisu**: Luo ja suorita koodia ongelmien ratkaisemiseksi.

**Esimerkki**:
Data-analyysiagentti:

1. **Tehtävä**: Analysoi tietojoukko trendien löytämiseksi.
2. **Vaiheet**:
   - Lataa tietojoukko.
   - Luo SQL-kyselyitä tietojen suodattamista varten.
   - Suorita kyselyt ja hae tulokset.
   - Luo visualisointeja ja oivalluksia.
3. **Resurssit**: Pääsy tietojoukkoon ja SQL-ominaisuudet.
4. **Kokemus**: Paranna tulevia analyysejä aiempien tulosten avulla.

#### Käytännön esimerkki: SQL:n käyttö matka-agentissa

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

4. **Suositusten laatiminen**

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

Hyödyntämällä SQL:ää osana hakuvahvisteista generointia (RAG) -tekniikkana matka-agentin kaltaiset tekoälyagentit voivat hakea ja hyödyntää dynaamisesti olennaisia tietoja tarkkojen ja yksilöllisten suositusten antamiseksi.

### Esimerkki metakognitiosta

Metakognition toteutuksen havainnollistamiseksi luodaan yksinkertainen agentti, joka *arvioi päätöksentekoprosessiaan* ratkaistessaan ongelmaa. Tässä esimerkissä rakennamme järjestelmän, jossa agentti pyrkii valitsemaan parhaan hotellin mutta arvioi sitten omaa päättelyään ja mukauttaa strategiaansa tehdessään virheitä tai epäoptimaalisia valintoja.

Simuloimme tätä yksinkertaisella esimerkillä, jossa agentti valitsee hotellin hinnan ja laadun yhdistelmän perusteella mutta ”arvioi” päätöksiään ja mukauttaa toimintaansa sen mukaan.

#### Näin metakognitio ilmenee:

1. **Alkuperäinen päätös**: Agentti valitsee halvimman hotellin huomioimatta laadun vaikutusta.
2. **Pohdinta ja arviointi**: Alkuvalinnan jälkeen agentti tarkistaa käyttäjän palautteen perusteella, oliko hotelli ”huono” valinta. Jos se huomaa hotellin laadun olleen liian heikko, se arvioi uudelleen päättelyään.
3. **Strategian mukauttaminen**: Agentti mukauttaa strategiaansa pohdintansa perusteella ja siirtyy valintaperusteesta ”halvin” perusteeseen ”highest_quality”, mikä parantaa sen päätöksentekoprosessia tulevilla kerroilla.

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

Keskeistä tässä on agentin kyky:
- arvioida aiempia valintojaan ja päätöksentekoprosessiaan.
- mukauttaa strategiaansa tämän pohdinnan perusteella eli käyttää metakognitiota käytännössä.

Tämä on yksinkertainen metakognition muoto, jossa järjestelmä pystyy mukauttamaan päättelyprosessiaan sisäisen palautteen perusteella.

### Yhteenveto

Metakognitio on tehokas työkalu, joka voi merkittävästi parantaa tekoälyagenttien kyvykkyyttä. Metakognitiivisten prosessien avulla voit suunnitella älykkäämpiä, mukautuvampia ja tehokkaampia agentteja. Tutustu lisäresurssien avulla tarkemmin tekoälyagenttien kiehtovaan metakognition maailmaan.

### Onko sinulla lisää kysymyksiä metakognition suunnittelumallista?

Liity [Microsoft Foundry Discord -palvelimelle](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Edellinen oppitunti

[Moniagenttien suunnittelumalli](../08-multi-agent/README.md)

## Seuraava oppitunti

[Tekoälyagentit tuotantokäytössä](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->