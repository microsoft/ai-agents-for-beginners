[![Moniagenttisuunnittelu](../../../translated_images/fi/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Katso oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Moniagenttisuunnittelumallit

Heti kun alat työskennellä projektissa, jossa on useita agentteja, sinun on otettava huomioon moniagenttisuunnittelumalli. Ei kuitenkaan välttämättä ole heti selvää, milloin kannattaa siirtyä moniagenttijärjestelmään ja mitä etuja siitä on.

## Johdanto

Tässä [moniagenttimuistikirjassa](./code_samples/08-python-agent-framework.ipynb) käytetään kaikille agenteille yhtä Foundry-käyttöönottoa. Suorita [kurssin määritys](../00-course-setup/README.md#verify-your-setup); tähän muistikirjaan ei tarvita Bing-yhteyttä.

Tällä oppitunnilla pyrimme vastaamaan seuraaviin kysymyksiin:

- Millaisiin tilanteisiin moniagenttijärjestelmät soveltuvat?
- Mitä etuja moniagenttijärjestelmien käytöstä on verrattuna siihen, että yksi agentti suorittaa useita tehtäviä?
- Mitkä ovat moniagenttisuunnittelumallin toteuttamisen rakennuspalikat?
- Miten voimme nähdä, miten useat agentit ovat vuorovaikutuksessa keskenään?

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Tunnistaa tilanteet, joihin moniagenttijärjestelmät soveltuvat
- Tunnistaa moniagenttijärjestelmien edut yhteen agenttiin verrattuna.
- Ymmärtää moniagenttisuunnittelumallin toteuttamisen rakennuspalikat.

Mikä on kokonaiskuva?

*Moniagenttijärjestelmät ovat suunnittelumalli, jonka avulla useat agentit voivat työskennellä yhdessä yhteisen tavoitteen saavuttamiseksi*.

Tätä mallia käytetään laajalti monilla aloilla, kuten robotiikassa, autonomisissa järjestelmissä ja hajautetussa tietojenkäsittelyssä.

## Tilanteet, joihin moniagenttijärjestelmät soveltuvat

Millaisiin tilanteisiin moniagenttijärjestelmien käyttö siis sopii? Moniagenttijärjestelmistä on hyötyä monissa tilanteissa, erityisesti seuraavissa tapauksissa:

- **Suuret työmäärät**: Suuret työmäärät voidaan jakaa pienempiin tehtäviin ja osoittaa eri agenteille, mikä mahdollistaa rinnakkaisen käsittelyn ja tehtävien nopeamman suorittamisen. Esimerkkinä on laaja tietojenkäsittelytehtävä.
- **Monimutkaiset tehtävät**: Monimutkaiset tehtävät voidaan suurten työmäärien tavoin jakaa pienemmiksi alitehtäviksi ja osoittaa eri agenteille, joista kukin erikoistuu tiettyyn tehtävän osa-alueeseen. Hyvä esimerkki tästä ovat autonomiset ajoneuvot, joissa eri agentit vastaavat navigoinnista, esteiden tunnistamisesta ja viestinnästä muiden ajoneuvojen kanssa.
- **Monipuolinen asiantuntemus**: Eri agenteilla voi olla monipuolista asiantuntemusta, minkä ansiosta ne pystyvät käsittelemään tehtävän eri osa-alueita tehokkaammin kuin yksi agentti. Hyvä esimerkki tästä on terveydenhuolto, jossa agentit voivat vastata diagnostiikasta, hoitosuunnitelmista ja potilaiden seurannasta.

## Moniagenttijärjestelmien edut yhteen agenttiin verrattuna

Yhden agentin järjestelmä voi toimia hyvin yksinkertaisissa tehtävissä, mutta monimutkaisemmissa tehtävissä useiden agenttien käytöstä voi olla useita etuja:

- **Erikoistuminen**: Kukin agentti voidaan erikoistaa tiettyyn tehtävään. Jos yksi agentti ei ole erikoistunut mihinkään, se voi osata tehdä kaikkea mutta hämmentyä siitä, mitä sen pitäisi tehdä monimutkaisen tehtävän edessä. Se saattaa esimerkiksi päätyä tekemään tehtävän, johon se ei sovellu parhaiten.
- **Skaalautuvuus**: Järjestelmiä on helpompi skaalata lisäämällä agentteja kuin kuormittamalla yhtä agenttia liikaa.
- **Vikasietoisuus**: Jos yksi agentti vikaantuu, muut voivat jatkaa toimintaansa, mikä varmistaa järjestelmän luotettavuuden.

Otetaan esimerkiksi käyttäjän matkan varaaminen. Yhden agentin järjestelmän pitäisi hoitaa matkan varaamisen kaikki vaiheet lentojen etsimisestä hotellien ja vuokra-autojen varaamiseen. Yhden agentin pitäisi pystyä tähän, joten sillä täytyisi olla työkalut kaikkien näiden tehtävien hoitamiseen. Tuloksena voi olla monimutkainen ja monoliittinen järjestelmä, jota on vaikea ylläpitää ja skaalata. Moniagenttijärjestelmässä taas eri agentit voisivat erikoistua lentojen etsimiseen, hotellien varaamiseen ja vuokra-autojen varaamiseen. Näin järjestelmästä tulisi modulaarisempi, helpommin ylläpidettävä ja skaalattava.

Vertaa tätä matkatoimistoon, jota pyörittää perheyritys, ja franchising-matkatoimistoon. Perheyrityksessä yksi agentti hoitaisi matkan varaamisen kaikki vaiheet, kun taas franchising-toimistossa eri agentit hoitaisivat matkan varaamisen eri vaiheita.

## Moniagenttisuunnittelumallin toteuttamisen rakennuspalikat

Ennen kuin voit toteuttaa moniagenttisuunnittelumallin, sinun on ymmärrettävä mallin muodostavat rakennuspalikat.

Havainnollistetaan asiaa konkreettisemmin palaamalla esimerkkiin, jossa käyttäjälle varataan matka. Tässä tapauksessa rakennuspalikoihin kuuluvat:

- **Agenttien välinen viestintä**: Lentoja etsivien agenttien sekä hotelleja ja vuokra-autoja varaavien agenttien on viestittävä keskenään ja jaettava tietoa käyttäjän mieltymyksistä ja rajoitteista. Sinun on päätettävä tämän viestinnän protokollista ja menetelmistä. Käytännössä tämä tarkoittaa sitä, että lentoja etsivän agentin on viestittävä hotelleja varaavan agentin kanssa, jotta hotelli varataan samoille päiville kuin lento. Agenttien on siis jaettava tietoa käyttäjän matkapäivistä, joten sinun on päätettävä, *mitkä agentit jakavat tietoja ja miten ne jakavat niitä*.
- **Koordinointimekanismit**: Agenttien on koordinoitava toimintaansa, jotta käyttäjän mieltymykset ja rajoitteet täyttyvät. Käyttäjä voi esimerkiksi toivoa hotellia lentoaseman läheltä, kun taas rajoitteena voi olla, että vuokra-autoja on saatavilla vain lentoasemalla. Hotelleja varaavan agentin on siis koordinoitava toimintaansa vuokra-autoja varaavan agentin kanssa, jotta käyttäjän mieltymykset ja rajoitteet täyttyvät. Sinun on siis päätettävä, *miten agentit koordinoivat toimintaansa*.
- **Agenttiarkkitehtuuri**: Agenttien sisäisen rakenteen on mahdollistettava päätöksenteko ja vuorovaikutuksesta käyttäjän kanssa oppiminen. Tämä tarkoittaa, että lentoja etsivällä agentilla on oltava sisäinen rakenne, joka mahdollistaa päätösten tekemisen siitä, mitä lentoja käyttäjälle suositellaan. Sinun on siis päätettävä, *miten agentit tekevät päätöksiä ja oppivat vuorovaikutuksestaan käyttäjän kanssa*. Esimerkki agentin oppimisesta ja kehittymisestä: lentoja etsivä agentti voi käyttää koneoppimismallia suositellakseen käyttäjälle lentoja tämän aiempien mieltymysten perusteella.
- **Näkyvyys moniagenttien väliseen vuorovaikutukseen**: Sinun on voitava nähdä, miten useat agentit ovat vuorovaikutuksessa keskenään. Tämä edellyttää työkaluja ja tekniikoita agenttien toiminnan ja vuorovaikutuksen seurantaan. Näitä voivat olla esimerkiksi lokitus- ja valvontatyökalut, visualisointityökalut sekä suorituskykymittarit.
- **Moniagenttimallit**: Moniagenttijärjestelmien toteuttamiseen on erilaisia malleja, kuten keskitettyjä, hajautettuja ja hybridiarkkitehtuureja. Sinun on valittava käyttötapaukseesi parhaiten sopiva malli.
- **Ihminen osana prosessia**: Useimmissa tapauksissa ihminen osallistuu prosessiin, ja sinun on ohjeistettava agentteja siitä, milloin niiden tulee pyytää ihmisen apua. Käyttäjä voi esimerkiksi pyytää tiettyä hotellia tai lentoa, jota agentit eivät ole suositelleet, tai pyytää vahvistusta ennen lennon tai hotellin varaamista.

## Näkyvyys moniagenttien väliseen vuorovaikutukseen

On tärkeää, että voit nähdä, miten useat agentit ovat vuorovaikutuksessa keskenään. Tämä näkyvyys on olennaista virheenkorjauksen ja optimoinnin kannalta sekä koko järjestelmän tehokkuuden varmistamiseksi. Tätä varten tarvitset työkaluja ja tekniikoita agenttien toiminnan ja vuorovaikutuksen seuraamiseen. Näitä voivat olla esimerkiksi lokitus- ja valvontatyökalut, visualisointityökalut sekä suorituskykymittarit.

Kun käyttäjälle varataan matka, voit esimerkiksi luoda koontinäytön, jossa näkyvät kunkin agentin tila, käyttäjän mieltymykset ja rajoitteet sekä agenttien välinen vuorovaikutus. Koontinäytössä voivat näkyä käyttäjän matkapäivät, lentoagentin suosittelemat lennot, hotelliagentin suosittelemat hotellit sekä vuokra-autoagentin suosittelemat vuokra-autot. Näin saat selkeän kuvan siitä, miten agentit toimivat vuorovaikutuksessa keskenään ja täyttyvätkö käyttäjän mieltymykset ja rajoitteet.

Tarkastellaan kutakin näistä osa-alueista tarkemmin.

- **Lokitus- ja valvontatyökalut**: Jokaisesta agentin suorittamasta toiminnosta kannattaa luoda lokimerkintä. Lokimerkintään voidaan tallentaa tiedot toiminnon suorittaneesta agentista, suoritetusta toiminnosta, sen suoritusajasta ja lopputuloksesta. Näitä tietoja voidaan sitten käyttää virheenkorjaukseen, optimointiin ja muuhun.

- **Visualisointityökalut**: Visualisointityökalujen avulla voit tarkastella agenttien välistä vuorovaikutusta havainnollisemmin. Voit esimerkiksi laatia kaavion, joka näyttää tiedonkulun agenttien välillä. Sen avulla voit tunnistaa järjestelmän pullonkauloja, tehottomuutta ja muita ongelmia.

- **Suorituskykymittarit**: Suorituskykymittareiden avulla voit seurata moniagenttijärjestelmän tehokkuutta. Voit esimerkiksi seurata tehtävän suorittamiseen kuluvaa aikaa, aikayksikössä suoritettujen tehtävien määrää ja agenttien antamien suositusten tarkkuutta. Näiden tietojen avulla voit tunnistaa kehityskohteita ja optimoida järjestelmää.

## Moniagenttimallit

Tutustutaan konkreettisiin malleihin, joita voimme käyttää moniagenttisovellusten luomiseen. Tässä on joitakin kiinnostavia malleja:

### Ryhmäkeskustelu

Tämä malli sopii ryhmäkeskustelusovelluksen luomiseen, jossa useat agentit voivat viestiä keskenään. Mallin tyypillisiä käyttökohteita ovat tiimityö, asiakastuki ja sosiaalinen verkostoituminen.

Tässä mallissa kukin agentti edustaa ryhmäkeskustelun käyttäjää, ja agentit vaihtavat viestejä viestintäprotokollan avulla. Agentit voivat lähettää viestejä ryhmäkeskusteluun, vastaanottaa niitä ryhmäkeskustelusta ja vastata muiden agenttien viesteihin.

Tämä malli voidaan toteuttaa keskitetyllä arkkitehtuurilla, jossa kaikki viestit kulkevat keskitetyn palvelimen kautta, tai hajautetulla arkkitehtuurilla, jossa viestit vaihdetaan suoraan.

![Ryhmäkeskustelu](../../../translated_images/fi/multi-agent-group-chat.ec10f4cde556babd.webp)

### Tehtävän siirto

Tämä malli sopii sovelluksen luomiseen, jossa useat agentit voivat siirtää tehtäviä toisilleen.

Mallin tyypillisiä käyttökohteita ovat asiakastuki, tehtävienhallinta ja työnkulkujen automatisointi.

Tässä mallissa kukin agentti edustaa tehtävää tai työnkulun vaihetta, ja agentit voivat siirtää tehtäviä toisille agenteille ennalta määritettyjen sääntöjen perusteella.

![Tehtävän siirto](../../../translated_images/fi/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Yhteistoiminnallinen suodatus

Tämä malli sopii sovelluksen luomiseen, jossa useat agentit voivat tehdä yhteistyötä suositusten antamiseksi käyttäjille.

Useiden agenttien kannattaa tehdä yhteistyötä, koska niillä voi olla erilaista asiantuntemusta ja ne voivat osallistua suositusten laatimiseen eri tavoin.

Otetaan esimerkiksi tilanne, jossa käyttäjä haluaa suosituksen parhaasta osakkeesta, johon sijoittaa pörssissä.

- **Toimialan asiantuntija**:. Yksi agenteista voi olla tietyn toimialan asiantuntija.
- **Tekninen analyysi**: Toinen agentti voi olla teknisen analyysin asiantuntija.
- **Fundamenttianalyysi**: ja toinen agentti voi olla fundamenttianalyysin asiantuntija. Yhteistyössä nämä agentit voivat antaa käyttäjälle kattavamman suosituksen.

![Suositus](../../../translated_images/fi/multi-agent-filtering.d959cb129dc9f608.webp)

## Tilanne: hyvitysprosessi

Tarkastellaan tilannetta, jossa asiakas yrittää saada tuotteesta hyvitystä. Prosessiin voi osallistua useita agentteja, mutta jaetaan ne tässä prosessissa erityisesti tarvittaviin agentteihin ja yleisiin agentteihin, joita voidaan käyttää myös muissa prosesseissa.

**Hyvitysprosessiin liittyvät agentit**:

Seuraavat agentit voivat osallistua hyvitysprosessiin:

- **Asiakasagentti**: Tämä agentti edustaa asiakasta ja vastaa hyvitysprosessin aloittamisesta.
- **Myyjäagentti**: Tämä agentti edustaa myyjää ja vastaa hyvityksen käsittelystä.
- **Maksuagentti**: Tämä agentti edustaa maksuprosessia ja vastaa asiakkaan maksun palauttamisesta.
- **Ratkaisuagentti**: Tämä agentti edustaa ongelmien ratkaisuprosessia ja vastaa hyvitysprosessin aikana ilmenevien ongelmien ratkaisemisesta.
- **Vaatimustenmukaisuusagentti**: Tämä agentti edustaa vaatimustenmukaisuusprosessia ja vastaa siitä, että hyvitysprosessi noudattaa säädöksiä ja käytäntöjä.

**Yleiset agentit**:

Näitä agentteja voidaan käyttää yrityksesi muissa osissa.

- **Toimitusagentti**: Tämä agentti edustaa toimitusprosessia ja vastaa tuotteen lähettämisestä takaisin myyjälle. Tätä agenttia voidaan käyttää sekä hyvitysprosessissa että esimerkiksi tuotteen tavallisessa toimituksessa ostotapahtuman yhteydessä.
- **Palautetta keräävä agentti**: Tämä agentti edustaa palautteenkeruuprosessia ja vastaa asiakaspalautteen keräämisestä. Palautetta voidaan kerätä milloin tahansa, ei vain hyvitysprosessin aikana.
- **Eskalointiagentti**: Tämä agentti edustaa eskalointiprosessia ja vastaa ongelmien siirtämisestä tuen ylemmälle tasolle. Tällaista agenttia voidaan käyttää kaikissa prosesseissa, joissa ongelma on eskaloitava.
- **Ilmoitusagentti**: Tämä agentti edustaa ilmoitusprosessia ja vastaa ilmoitusten lähettämisestä asiakkaalle hyvitysprosessin eri vaiheissa.
- **Analytiikka-agentti**: Tämä agentti edustaa analytiikkaprosessia ja vastaa hyvitysprosessiin liittyvien tietojen analysoinnista.
- **Tarkastusagentti**: Tämä agentti edustaa tarkastusprosessia ja vastaa hyvitysprosessin tarkastamisesta sen varmistamiseksi, että se toteutetaan oikein.
- **Raportointiagentti**: Tämä agentti edustaa raportointiprosessia ja vastaa hyvitysprosessia koskevien raporttien luomisesta.
- **Tietämysagentti**: Tämä agentti edustaa tiedonhallintaprosessia ja vastaa hyvitysprosessiin liittyviä tietoja sisältävän tietämyskannan ylläpidosta. Agentti voi tuntea sekä hyvitykset että yrityksesi muut osa-alueet.
- **Tietoturva-agentti**: Tämä agentti edustaa tietoturvaprosessia ja vastaa hyvitysprosessin turvallisuuden varmistamisesta.
- **Laatuagentti**: Tämä agentti edustaa laadunhallintaprosessia ja vastaa hyvitysprosessin laadun varmistamisesta.

Edellä mainittuja agentteja on melko paljon: osa liittyy nimenomaan hyvitysprosessiin, kun taas yleisiä agentteja voidaan käyttää yrityksesi muissa osissa. Toivottavasti tämä auttaa sinua päättämään, mitä agentteja moniagenttijärjestelmässäsi kannattaa käyttää.

## Tehtävä

Suunnittele asiakastukiprosessia varten moniagenttijärjestelmä. Tunnista prosessiin osallistuvat agentit, niiden roolit ja vastuut sekä se, miten ne toimivat vuorovaikutuksessa keskenään. Pohdi sekä asiakastukiprosessiin liittyviä erityisagentteja että yleiskäyttöisiä agentteja, joita voidaan käyttää myös yrityksesi muissa osissa.

> Pohdi asiaa ennen kuin luet seuraavan ratkaisun. Saatat tarvita enemmän agentteja kuin arvaatkaan.

> VINKKI: Mieti asiakastukiprosessin eri vaiheita ja pohdi myös, mitä agentteja järjestelmässä tarvitaan.

## Ratkaisu

[Ratkaisu](./solution/solution.md)

## Tietotarkistukset

### Kysymys 1

Mikä seuraavista tilanteista soveltuu parhaiten moniagenttijärjestelmään?

- [ ] A1: Tukibotti vastaa yleisiin kysymyksiin yhden tietämyskannan ja pienen työkalujoukon avulla.
- [ ] A2: Hyvitysprosessi edellyttää erillisiä petosten torjunnan, maksujen ja vaatimustenmukaisuuden rooleja, joilla kullakin on omat työkalunsa, ja niiden tuloksia on koordinoitava.
- [ ] A3: Sama yksinkertainen luokittelupyyntö saapuu tuhansia kertoja tunnissa.

### Kysymys 2

Milloin yksi agentti on yleensä parempi valinta?

- [ ] A1: Tehtävä voidaan hoitaa yhdellä ohjeiden ja työkalujen kokonaisuudella ilman erikoistuneiden agenttien välisiä siirtoja.
- [ ] A2: Agentilla on käytössään useampi kuin yksi työkalu.
- [ ] A3: Työnkulku edellyttää erillisiä rooleja, joilla on eri käyttöoikeudet ja itsenäiset tarkastusketjut.

[Tietovisan ratkaisut](./solution/solution-quiz.md)

## Yhteenveto

Tässä oppitunnissa tarkastelimme moniagenttisuunnittelumallia, tilanteita, joissa moniagenttiratkaisuja kannattaa käyttää, niiden etuja yksittäiseen agenttiin verrattuna, moniagenttisuunnittelumallin toteutuksen rakennuspalikoita sekä sitä, miten useiden agenttien välistä vuorovaikutusta voidaan seurata.

### Onko sinulla lisää kysymyksiä moniagenttisuunnittelumallista?

Liity [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) iin tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkin dokumentaatio</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agenttisen tekoälyn suunnittelumallit</a>


## Edellinen oppitunti

[Suunnittelun suunnittelu](../07-planning-design/README.md)

## Seuraava oppitunti

[Metakognitio tekoälyagenteissa](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->