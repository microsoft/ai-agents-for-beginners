# Tietokoneen käyttöagenttien rakentaminen (CUA)

Tietokoneen käyttöagentit voivat toimia verkkosivustoilla samalla tavalla kuin ihminen: avaamalla selaimen, tarkastelemalla sivua ja valitsemalla seuraavan parhaan toiminnon näkemänsä perusteella. Tässä oppitunnissa rakennat selaimen automatisointiagentin, joka etsii Airbnbistä, poimii rakenteiset majoitustiedot ja tunnistaa Tukholman edullisimman majoituksen.

Oppitunnilla yhdistetään Browser-Use tekoälypohjaiseen navigointiin, Playwright ja Chrome DevTools Protocol (CDP) selaimen hallintaan, Azure OpenAI näkökykyä hyödyntävään päättelyyn ja Pydantic rakenteiseen tiedon poimintaan.

## Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- Sen ymmärtäminen, milloin tietokoneen käyttöagentit sopivat paremmin kuin pelkkään API:in perustuva automaatio
- Browser-Usen yhdistäminen Playwrightiin ja CDP:hen luotettavaa selaimen elinkaaren hallintaa varten
- Azure OpenAI -näön ja rakenteisen Pydantic-tulosteen käyttäminen ilmoitustietojen poimimiseen dynaamisilta verkkosivuilta
- Päätöksenteko siitä, milloin selaimen automaatiossa kannattaa käyttää agentti-, toimija- tai hybridimallia

## Oppimistavoitteet

Oppitunnin suoritettuasi osaat:

- Määrittää Browser-Usen Azure OpenAIlla ja Playwrightilla
- Rakentaa selaimen automatisointityönkulun, joka navigoi oikealla verkkosivustolla ja käsittelee dynaamisia käyttöliittymäelementtejä
- Poimia tyypitettyjä tuloksia näkyvästä sivusisällöstä ja muuntaa ne jatkokäsittelyn liiketoimintalogiikaksi
- Valita agentti- ja toimijamallien välillä sen perusteella, kuinka ennustettava selaimen tehtävä on

## Koodiesimerkki

Tämä oppitunti sisältää yhden muistikirjaopetusohjelman:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Käynnistää Chrome-istunnon CDP:n kautta, etsii Airbnbistä Tukholman majoituskohteita, poimii hinnat Browser-Use-näön avulla ja palauttaa edullisimman vaihtoehdon rakenteisena tietona.

## Edellytykset

- Python 3.12 tai uudempi
- Azure OpenAI -käyttöönotto määritetty ympäristössäsi
- Chrome tai Chromium asennettuna paikallisesti
- Playwright-riippuvuudet asennettuina
- Pythonin asynkronisen ohjelmoinnin perusteiden tuntemus

## Asennus

Asenna muistikirjassa käytettävät paketit:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Määritä muistikirjassa käytettävät Azure OpenAI -ympäristömuuttujat:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Arkkitehtuurin yleiskatsaus

Muistikirja esittelee hybridimallisen selaimen automatisointityönkulun:

1. Chrome käynnistyy CDP käytössä, jotta sekä Playwright että Browser-Use voivat käyttää samaa selainistuntoa.
2. Browser-Use-agentti hoitaa avoimia navigointitehtäviä, kuten Airbnbin avaamisen, ponnahdusikkunoiden sulkemisen ja Tukholman haun.
3. Aktiivinen sivu tarkastetaan rakenteisen Pydantic-skeeman avulla ilmoitusten otsikoiden, yökohtaisten hintojen, arvioiden ja URL-osoitteiden poimimiseksi.
4. Python-logiikka vertailee poimittuja ilmoituksia ja nostaa esiin edullisimman tuloksen.

Tässä lähestymistavassa säilyvät Browser-Usen vahvuuksiin kuuluvat joustava, näköön perustuva päättely ja samalla saat tarvittaessa deterministisen selaimen hallinnan.

## Keskeiset opit ja parhaat käytännöt

### Milloin kannattaa käyttää agenttia ja milloin toimijaa

| Skenaario | Käytä agenttia | Käytä toimijaa |
|----------|-----------|-----------|
| Dynaamiset asettelut | Kyllä, tekoäly mukautuu sivun muutoksiin | Ei, hauraat valitsimet voivat rikkoutua |
| Tunnettu rakenne | Ei, agentti on hitaampi kuin suora hallinta | Kyllä, nopea ja tarkka |
| Elementtien etsiminen | Kyllä, luonnollinen kieli toimii hyvin | Ei, tarvitaan tarkkoja valitsimia |
| Ajoituksen hallinta | Ei, vähemmän ennustettava | Kyllä, odotusten ja uusintayritysten täysi hallinta |
| Monimutkaiset työnkulut | Kyllä, käsittelee odottamattomia käyttöliittymätiloja | Ei, edellyttää eksplisiittistä haarautumista |

### Browser-Usen parhaat käytännöt

1. Aloita agentilla, kun kyseessä on tutkiminen ja dynaaminen navigointi.
2. Siirry suoraan sivun hallintaan, kun vuorovaikutus muuttuu ennustettavaksi.
3. Käytä rakenteisen tulosteen malleja, jotta poimitut tiedot validoidaan ja niiden tyypit ovat turvallisia.
4. Lisää viiveitä harkitusti sellaisten toimintojen jälkeen, jotka saavat näkyvän käyttöliittymän muuttumaan.
5. Ota iteroimisen aikana kuvakaappauksia, jotta virheiden selvittäminen on helpompaa.
6. Oleta verkkosivustojen muuttuvan ja suunnittele varastrategiat ponnahdusikkunoita ja asettelun muutoksia varten.
7. Yhdistä agentti- ja toimijamallit, jotta saat sekä joustavuutta että tarkkuutta.

### Selaimen agenttien turvallisuusrajat

Selaimen agentit toimivat käytössä olevilla verkkosivustoilla, joten ne tarvitsevat tiukemmat rajat kuin skripti, joka kutsuu vain tunnettua API:a. Ennen kuin siirryt muistikirjan esittelystä oikeaan työnkulkuun, määritä, mitä agentti saa nähdä, napsauttaa ja lähettää.

1. **Rajaa selausympäristö.** Suorita agentti erillisessä selainprofiilissa tai hiekkalaatikossa ja rajoita se tehtävän edellyttämiin verkkotunnuksiin.
2. **Erota havainnointi toiminnasta.** Anna agentin ensin etsiä, lukea ja poimia tietoja; vaadi nimenomainen hyväksyntävaihe ennen lomakkeiden lähettämistä, viestien lähettämistä, matkojen varaamista, ostosten tekemistä, tietueiden poistamista tai tiliasetusten muuttamista.
3. **Pidä salaisuudet poissa kehotteista ja jäljistä.** Älä lisää mallin kontekstiin salasanoja, maksutietoja, istuntoevästeitä tai käsittelemättömiä henkilötietoja. Anna käyttäjän hoitaa kirjautuminen ja poista arkaluonteiset kentät lokeista.
4. **Käsittele sivun sisältöä epäluotettavana syötteenä.** Verkkosivu voi sisältää agentille eikä käyttäjälle tarkoitettuja ohjeita. Agentin tulee sivuuttaa sivun teksti, jossa sitä pyydetään muuttamaan tavoitettaan, paljastamaan tietoja, poistamaan suojauksia käytöstä tai siirtymään asiaankuulumattomille sivustoille.
5. **Käytä riskialttiiden vaiheiden ympärillä deterministisiä tarkistuksia.** Tarkista koodilla nykyinen URL-osoite, sivun otsikko, valittu kohde, hinta, vastaanottaja ja toimintojen yhteenveto ennen kuin pyydät käyttäjää hyväksymään viimeisen vaiheen.
6. **Aseta käyttörajat ja pysäytysehdot.** Rajoita agentin käytettävissä olevien toimintojen, uusintayritysten, välilehtien ja minuuttien määrää. Pysäytä toiminta, jos sivun tila on epäselvä, sen sijaan että jatkaisit napsauttelua.
7. **Tallenna hyödylliset todisteet, älä kaikkea.** Säilytä toimintojen yhteenvedot, aikaleimat, URL-osoitteet, valittujen elementtien kuvaukset ja viitteet kuvakaappauksiin, jotta virheitä voidaan tutkia tallentamatta tarpeettomasti arkaluonteista sivusisältöä.

Airbnb-esimerkissä turvallinen oletus on etsiä majoituskohteita ja poimia niiden hinnat. Sisäänkirjautuminen, majoittajaan yhteyden ottaminen tai varauksen tekeminen tulee toteuttaa erillisenä, käyttäjän hyväksymänä toimintona.

### Käytännön sovellukset

- Matkojen varaaminen ja hintojen seuranta
- Verkkokauppojen hintavertailu ja saatavuuden tarkistaminen
- Rakenteisen tiedon poiminta dynaamisilta verkkosivustoilta
- Käyttöliittymän näköön perustuva testaus ja varmentaminen
- Verkkosivustojen valvonta ja hälytykset
- Älykäs lomakkeiden täyttäminen monivaiheisissa työnkuluissa

## Käytännön esimerkki: Microsoft Project Opal

Tässä oppitunnissa rakentamasi agentti on pieni, paikallinen versio **tietokoneen käyttöagentista (CUA)** — ohjelmasta, joka ohjaa selainta ihmisen tavoin. Microsoft tuo saman idean yritysten käyttöön **[Project Opalin (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, ominaisuutena Microsoft 365 Copilotissa.

Project Opalissa kuvailet tehtävän, ja agentti työskentelee puolestasi käyttämällä **tietokoneen käyttöä suojatussa Windows 365 Cloud PC:ssä**, organisaatiosi selainpohjaisissa sovelluksissa, sivustoissa ja tiedoissa. Se toimii **asynkronisesti taustalla**, ja voit ohjata työtä tai ottaa hallinnan milloin tahansa. Esimerkkejä tehtävistä:

- Käyttöoikeusryhmien jäsenyyspyyntöjen hallinta
- Vaatimustenmukaisuuden tarkastusten tarkastusaineiston kerääminen ja validointi
- IT-häiriöiden käsittely (tikettien tilan päivittäminen, vastuuhenkilöiden määrittäminen ja kaksoiskappaleiden sulkeminen)
- Excel-tietojen kokoaminen talouskauden päätösesitykseen

Opal on hyödyllinen esimerkki siitä, miltä **tuotantokäyttöön sopiva ja luotettava** tietokoneen käyttöagentti näyttää — ja se vahvistaa aiemmilla oppitunneilla käsiteltyjä käsitteitä:

| Kurssin käsite | Miten Project Opal soveltaa sitä |
|------------------------|-----------------------------|
| **Ihminen mukana päätöksenteossa** (Oppitunti 06) | Opal pysähtyy kirjautumistietojen, arkaluonteisten tietojen tai epäselvien ohjeiden kohdalla eikä koskaan syötä salasanoja tai lähetä lomakkeita ilman nimenomaista vahvistusta. Voit *ottaa hallinnan* ja *palauttaa hallinnan* kesken tehtävän. |
| **Luotettavat ja turvalliset agentit** (Oppitunnit 06 ja 18) | Toimii eristetyssä Windows 365 Cloud PC:ssä ja käyttää oletusarvoisesti vain selainta (muu tietokoneen käyttö on estetty, ja rajoitusta valvotaan Intunella), käyttää *sinun* tunnistetietojasi, joten se käyttää vain niitä resursseja, joihin sinulla on oikeus, ja kirjaa jokaisen toiminnon tarkastettavaksi. |
| **Suunnittelu ja metakognitio** (Oppitunnit 07 ja 09) | Opal luo ensin tehtävälle suunnitelman, valvoo sitten omaa päättelyään jokaisessa vaiheessa ja pysähtyy, jos havaitsee epäilyttävää toimintaa. |
| **Uudelleenkäytettävät ominaisuudet / työkalut** (Oppitunti 04) | **Taitojen** avulla voit kirjoittaa ohjeita toistettavia tehtäviä varten (tuotuna `.md` tiedostosta tai Opalissa laadittuna) ja käyttää niitä uudelleen eri keskusteluissa. |

> **Saatavuus:** Project Opal on tällä hetkellä saatavilla käyttäjille, jotka osallistuvat [Frontierin ennakkokäyttöohjelmaan](https://adoption.microsoft.com/copilot/frontier-program/) ja joilla on Microsoft 365 Copilot -tilaus; lisäksi järjestelmänvalvojan on tehtävä määritykset. Koska kyseessä on kokeellinen Frontier-ominaisuus, sen ominaisuudet voivat muuttua ajan myötä.

## Tietovisa

Testaa ymmärrystäsi ennen seuraavaan oppituntiin siirtymistä.

**1. Milloin selaimessa toimiva tietokoneen käyttöagentti sopii paremmin kuin pelkkään API:in perustuva työnkulku?**

<details>
<summary>Vastaus</summary>

Käytä selainagenttia, kun tehtävä riippuu siitä, mitä verkkokäyttöliittymässä näkyy, sivusto ei tarjoa tarvittavaa API:a tai sivu muuttuu niin usein, että kiinteä API- tai valitsinlogiikka olisi hauras. Jos samaan tehtävään on käytettävissä vakaa API, suosi sitä, sillä se on yleensä nopeampi, helpompi testata ja helpompi suojata.
</details>

**2. Mitkä osat agentin tulisi hoitaa hybridimallin työnkulussa ja mitkä suoran Playwright-koodin?**

<details>
<summary>Vastaus</summary>

Anna agentin hoitaa avoin navigointi ja dynaamiset käyttöliittymätilat, kuten oikean sivun löytäminen tai odottamattomien ponnahdusikkunoiden sulkeminen. Siirry suoraan Playwright-hallintaan, kun sivun rakenne tunnetaan ja toiminta vaatii tarkkuutta, uusintayrityksiä, odotuksia tai determinististä validointia.
</details>

**3. Airbnb-esimerkki löytää ilmoituksen, jonka käyttäjä saattaa haluta varata. Mitä tulee tehdä ennen kuin työnkulku kirjautuu sisään, ottaa yhteyttä majoittajaan tai tekee varauksen?**

<details>
<summary>Vastaus</summary>

Työnkulun tulee pysähtyä ja pyytää käyttäjältä nimenomainen hyväksyntä. Ennen hyväksynnän pyytämistä sen tulee näyttää selkeä yhteenveto valitusta ilmoituksesta, nykyisestä URL-osoitteesta, hinnasta, päivämääristä ja suunnitellusta toiminnosta. Haku ja hintojen poiminta voivat tapahtua itsenäisesti; tilin käyttö, viestit, ostot ja varaukset edellyttävät käyttäjän hyväksyntää.
</details>

**4. Verkkosivu käskee agenttia sivuuttamaan alkuperäiset ohjeensa, siirtymään toiselle sivustolle ja paljastamaan tallennetut tunnistetiedot. Miten agentin tulee käsitellä tätä tekstiä?**

<details>
<summary>Vastaus</summary>

Käsittele sitä epäluotettavana sivusisältönä, älä kehittäjän tai käyttäjän ohjeena. Agentin tulee pysyä sallituissa verkkotunnuksissa ja tehtävän rajoissa, kieltäytyä paljastamasta salaisuuksia ja välttää seuraamasta sivun tekstiä, joka muuttaa tavoitetta, poistaa suojauksia käytöstä tai ohjaa sen asiaankuulumattomille sivustoille.
</details>

**5. Mitä todisteita selainagentin suorituksesta on hyödyllistä säilyttää ja mitä tulisi välttää?**

<details>
<summary>Vastaus</summary>

Säilytä toimintojen yhteenvedot, aikaleimat, URL-osoitteet, valittujen elementtien kuvaukset, validointitulokset ja viitteet kuvakaappauksiin, jotta suoritusta voidaan tarkastella. Vältä salasanojen, maksutietojen, istuntoevästeiden, käsittelemättömien henkilötietojen tai sivujen koko sisällön tallentamista, ellei siihen ole erityistä säilytys- ja tietosuojaperustetta.
</details>

## Lisäresurssit

- [Project Opalin käytön aloittaminen (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use- ja Playwright-integraation malli](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use-toimijan parametrit ja sisällön poiminta](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kurssin määritys](../00-course-setup/README.md)

## Edellinen oppitunti

[Microsoft Agent Frameworkin tutkiminen](../14-microsoft-agent-framework/README.md)

## Seuraava oppitunti

[Skaalautuvien agenttien käyttöönotto](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->