[![Moniagenttisuunnittelu](../../../translated_images/fi/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Moniagenttisuunnittelun mallit

Heti kun alat työskennellä projektissa, jossa on useita agentteja, sinun on harkittava moniagenttisuunnittelun mallia. Aina ei kuitenkaan ole heti selvää, milloin kannattaa siirtyä käyttämään useita agentteja ja mitä etuja siitä on.

## Johdanto

[Moniagenttimuistikirjassa](./code_samples/08-python-agent-framework.ipynb) käytetään yhtä Foundry-käyttöönottoa kaikkien agenttien käyttöön. Suorita [kurssin määritys](../00-course-setup/README.md#verify-your-setup); tähän muistikirjaan ei tarvita Bing-yhteyttä.

Tällä oppitunnilla pyrimme vastaamaan seuraaviin kysymyksiin:

- Millaisiin tilanteisiin useiden agenttien käyttö sopii?
- Mitä etuja useiden agenttien käytöstä on siihen verrattuna, että yksi agentti suorittaa useita tehtäviä?
- Mitkä ovat moniagenttisuunnittelun mallin toteutuksen rakennuspalikat?
- Miten voimme tarkastella, miten useat agentit ovat vuorovaikutuksessa keskenään?

## Oppimistavoitteet

Tämän oppitunnin jälkeen sinun pitäisi osata:

- Tunnistaa tilanteet, joihin useiden agenttien käyttö sopii
- Tunnistaa useiden agenttien käytön edut yksittäiseen agenttiin verrattuna.
- Ymmärtää moniagenttisuunnittelun mallin toteutuksen rakennuspalikat.

Mikä on kokonaiskuva?

*Moniagenttisuus on suunnittelumalli, jonka avulla useat agentit voivat työskennellä yhdessä yhteisen tavoitteen saavuttamiseksi*.

Tätä mallia käytetään laajalti eri aloilla, kuten robotiikassa, autonomisissa järjestelmissä ja hajautetussa tietojenkäsittelyssä.

## Tilanteet, joihin useiden agenttien käyttö sopii

Millaisissa tilanteissa useiden agenttien käyttö on siis hyödyllistä? Useiden agenttien käyttö on eduksi monissa tilanteissa, erityisesti seuraavissa tapauksissa:

- **Suuret työkuormat**: Suuret työkuormat voidaan jakaa pienempiin tehtäviin ja antaa eri agenteille, mikä mahdollistaa rinnakkaisen käsittelyn ja nopeamman valmistumisen. Esimerkiksi suuri tietojenkäsittelytehtävä sopii tällaiseen käyttöön.
- **Monimutkaiset tehtävät**: Monimutkaiset tehtävät voidaan suurten työkuormien tavoin jakaa pienempiin osatehtäviin ja antaa eri agenteille, jotka erikoistuvat tehtävän eri osa-alueisiin. Hyvä esimerkki ovat autonomiset ajoneuvot, joissa eri agentit huolehtivat navigoinnista, esteiden tunnistamisesta ja viestinnästä muiden ajoneuvojen kanssa.
- **Monipuolinen asiantuntemus**: Eri agenteilla voi olla monipuolista asiantuntemusta, minkä ansiosta ne voivat käsitellä tehtävän eri osa-alueita tehokkaammin kuin yksi agentti. Tästä hyvä esimerkki on terveydenhuolto, jossa agentit voivat huolehtia diagnostiikasta, hoitosuunnitelmista ja potilaiden seurannasta.

## Useiden agenttien käytön edut yksittäiseen agenttiin verrattuna

Yhden agentin järjestelmä voi toimia hyvin yksinkertaisissa tehtävissä, mutta monimutkaisemmissa tehtävissä useiden agenttien käyttö voi tarjota useita etuja:

- **Erikoistuminen**: Kukin agentti voidaan erikoistaa tiettyä tehtävää varten. Jos yksittäinen agentti ei ole erikoistunut, se voi osata tehdä kaikkea, mutta hämmentyä monimutkaisen tehtävän edessä siitä, mitä sen pitäisi tehdä. Se voi esimerkiksi päätyä tekemään tehtävän, johon se ei sovellu parhaiten.
- **Skaalautuvuus**: Järjestelmiä on helpompi skaalata lisäämällä agentteja kuin kuormittamalla yhtä agenttia liikaa.
- **Vikasietoisuus**: Jos yksi agentti vikaantuu, muut voivat jatkaa toimintaansa, mikä varmistaa järjestelmän luotettavuuden.

Otetaan esimerkiksi matkan varaaminen käyttäjälle. Yhden agentin järjestelmän pitäisi hoitaa kaikki matkanvarausprosessin osa-alueet lentojen etsimisestä hotellien ja vuokra-autojen varaamiseen. Jotta yksi agentti pystyisi tähän, sillä pitäisi olla työkalut kaikkien näiden tehtävien hoitamiseen. Tuloksena voi olla monimutkainen ja monoliittinen järjestelmä, jota on vaikea ylläpitää ja skaalata. Moniagenttijärjestelmässä taas voisi olla eri agentit, jotka erikoistuvat lentojen etsimiseen, hotellien varaamiseen ja vuokra-autojen varaamiseen. Näin järjestelmä olisi modulaarisempi, helpompi ylläpitää ja skaalata.

Vertaa tätä perheyrityksenä toimivaan matkatoimistoon ja franchising-periaatteella toimivaan matkatoimistoon. Perheyrityksessä yksi agentti hoitaisi kaikki matkanvarausprosessin osa-alueet, kun taas franchising-toimistossa eri agentit hoitaisivat prosessin eri osa-alueita.

## Moniagenttisuunnittelun mallin toteutuksen rakennuspalikat

Ennen kuin voit toteuttaa moniagenttisuunnittelun mallin, sinun on ymmärrettävä sen muodostavat rakennuspalikat.

Konkretisoidaan asiaa tarkastelemalla jälleen esimerkkiä, jossa käyttäjälle varataan matka. Tässä tapauksessa rakennuspalikoihin kuuluisivat:

- **Agenttien välinen viestintä**: Lentojen etsimiseen, hotellien varaamiseen ja vuokra-autojen varaamiseen tarkoitettujen agenttien on viestittävä keskenään ja jaettava tietoa käyttäjän mieltymyksistä ja rajoitteista. Sinun on päätettävä viestinnässä käytettävistä protokollista ja menetelmistä. Käytännössä tämä tarkoittaa, että lentoja etsivän agentin on viestittävä hotelleja varaavan agentin kanssa, jotta hotelli varataan samoille päiville kuin lento. Agenttien on siis jaettava tietoa käyttäjän matkapäivistä, joten sinun on päätettävä, *mitkä agentit jakavat tietoa ja miten ne jakavat sitä*.
- **Koordinointimekanismit**: Agenttien on koordinoitava toimintaansa varmistaakseen, että käyttäjän mieltymykset ja rajoitteet otetaan huomioon. Käyttäjä voi esimerkiksi haluta hotellin lentokentän läheltä, kun taas rajoitteena voi olla, että vuokra-autoja on saatavilla vain lentokentällä. Hotelleja varaavan agentin on siis koordinoitava toimintaansa vuokra-autoja varaavan agentin kanssa varmistaakseen, että käyttäjän mieltymykset ja rajoitteet otetaan huomioon. Sinun on siis päätettävä, *miten agentit koordinoivat toimintaansa*.
- **Agenttiarkkitehtuuri**: Agenttien sisäisen rakenteen on mahdollistettava päätöksenteko ja vuorovaikutuksesta oppiminen. Tämä tarkoittaa, että lentoja etsivän agentin sisäisen rakenteen on mahdollistettava päätökset siitä, mitä lentoja käyttäjälle suositellaan. Sinun on siis päätettävä, *miten agentit tekevät päätöksiä ja oppivat vuorovaikutuksesta käyttäjän kanssa*. Esimerkki agentin oppimisesta ja kehittymisestä voisi olla se, että lentoja etsivä agentti käyttää koneoppimismallia suositellakseen käyttäjälle lentoja tämän aiempien mieltymysten perusteella.
- **Moniagenttivuorovaikutuksen näkyvyys**: Sinun on voitava tarkastella, miten useat agentit ovat vuorovaikutuksessa keskenään. Tämä tarkoittaa, että tarvitset työkaluja ja menetelmiä agenttien toiminnan ja vuorovaikutuksen seurantaan. Näitä voivat olla esimerkiksi lokien keräämis- ja valvontatyökalut, visualisointityökalut ja suorituskykymittarit.
- **Moniagenttimallit**: Moniagenttijärjestelmien toteuttamiseen on erilaisia malleja, kuten keskitettyjä, hajautettuja ja yhdistelmäarkkitehtuureja. Sinun on valittava käyttötapaukseesi parhaiten sopiva malli.
- **Ihminen mukana prosessissa**: Useimmissa tapauksissa prosessissa on mukana ihminen, ja sinun on ohjeistettava agentteja siitä, milloin niiden tulee pyytää ihmisen apua. Käyttäjä voi esimerkiksi pyytää tiettyä hotellia tai lentoa, jota agentit eivät ole suositelleet, tai pyytää vahvistusta ennen lennon tai hotellin varaamista.

## Moniagenttivuorovaikutuksen näkyvyys

On tärkeää, että voit tarkastella, miten useat agentit ovat vuorovaikutuksessa keskenään. Tämä näkyvyys on olennaista vianmäärityksen ja optimoinnin kannalta sekä järjestelmän yleisen tehokkuuden varmistamiseksi. Tätä varten tarvitset työkaluja ja menetelmiä agenttien toiminnan ja vuorovaikutuksen seurantaan. Näitä voivat olla esimerkiksi lokien keräämis- ja valvontatyökalut, visualisointityökalut ja suorituskykymittarit.

Kun käyttäjälle varataan matkaa, käytössä voisi esimerkiksi olla koontinäyttö, joka näyttää kunkin agentin tilan, käyttäjän mieltymykset ja rajoitteet sekä agenttien välisen vuorovaikutuksen. Koontinäytössä voitaisiin näyttää käyttäjän matkapäivät, lentoagentin suosittelemat lennot, hotelliagentin suosittelemat hotellit ja vuokra-autoagentin suosittelemat vuokra-autot. Näin saisit selkeän kuvan siitä, miten agentit ovat vuorovaikutuksessa keskenään ja täyttyvätkö käyttäjän mieltymykset ja rajoitteet.

Tarkastellaan näitä osa-alueita tarkemmin.

- **Lokien keräämis- ja valvontatyökalut**: Jokaisesta agentin suorittamasta toiminnosta kannattaa kerätä lokitietoja. Lokimerkintään voidaan tallentaa tieto toiminnon suorittaneesta agentista, suoritetusta toiminnosta, sen suoritusajasta ja tuloksesta. Näitä tietoja voidaan sitten käyttää vianmääritykseen, optimointiin ja muuhun.

- **Visualisointityökalut**: Visualisointityökalujen avulla agenttien välistä vuorovaikutusta voi tarkastella havainnollisemmin. Voit esimerkiksi käyttää kaaviota, joka näyttää tiedonkulun agenttien välillä. Sen avulla voit tunnistaa järjestelmän pullonkauloja, tehottomuuksia ja muita ongelmia.

- **Suorituskykymittarit**: Suorituskykymittareiden avulla voit seurata moniagenttijärjestelmän tehokkuutta. Voit esimerkiksi seurata tehtävän suorittamiseen kuluvaa aikaa, aikayksikössä suoritettujen tehtävien määrää ja agenttien antamien suositusten tarkkuutta. Näiden tietojen avulla voit tunnistaa kehityskohteita ja optimoida järjestelmää.

## Moniagenttimallit

Tutustutaan konkreettisiin malleihin, joiden avulla voimme luoda moniagenttisovelluksia. Tässä on muutamia kiinnostavia malleja:

### Ryhmäkeskustelu

Tämä malli sopii ryhmäkeskustelusovellukseen, jossa useat agentit voivat viestiä keskenään. Mallin tyypillisiä käyttökohteita ovat tiimityö, asiakastuki ja sosiaalinen verkostoituminen.

Tässä mallissa kukin agentti edustaa ryhmäkeskustelun käyttäjää, ja agentit vaihtavat viestejä viestintäprotokollan avulla. Agentit voivat lähettää viestejä ryhmäkeskusteluun, vastaanottaa viestejä siitä ja vastata muiden agenttien viesteihin.

Tämä malli voidaan toteuttaa käyttämällä keskitettyä arkkitehtuuria, jossa kaikki viestit kulkevat keskitetyn palvelimen kautta, tai hajautettua arkkitehtuuria, jossa viestit vaihdetaan suoraan.

![Ryhmäkeskustelu](../../../translated_images/fi/multi-agent-group-chat.ec10f4cde556babd.webp)

### Tehtävän siirto

Tämä malli sopii sovellukseen, jossa useat agentit voivat siirtää tehtäviä toisilleen.

Mallin tyypillisiä käyttökohteita ovat asiakastuki, tehtävienhallinta ja työnkulkujen automatisointi.

Tässä mallissa kukin agentti edustaa tehtävää tai työnkulun vaihetta, ja agentit voivat siirtää tehtäviä toisille agenteille ennalta määritettyjen sääntöjen perusteella.

![Tehtävän siirto](../../../translated_images/fi/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Yhteistoiminnallinen suodatus

Tämä malli sopii sovellukseen, jossa useat agentit voivat tehdä yhteistyötä suositusten antamiseksi käyttäjille.

Useiden agenttien yhteistyö on hyödyllistä, koska kullakin agentilla voi olla erilaista asiantuntemusta ja ne voivat osallistua suositusten laatimiseen eri tavoin.

Otetaan esimerkiksi tilanne, jossa käyttäjä haluaa suosituksen parhaasta osakkeesta, jonka voisi ostaa osakemarkkinoilta.

- **Toimialan asiantuntija**:. Yksi agentti voisi olla tietyn toimialan asiantuntija.
- **Tekninen analyysi**: Toinen agentti voisi olla teknisen analyysin asiantuntija.
- **Fundamenttianalyysi**: ja toinen agentti voisi olla fundamenttianalyysin asiantuntija. Yhteistyön ansiosta nämä agentit voivat antaa käyttäjälle kattavamman suosituksen.

![Suositus](../../../translated_images/fi/multi-agent-filtering.d959cb129dc9f608.webp)

## Skenaario: hyvitysprosessi

Tarkastellaan tilannetta, jossa asiakas yrittää saada tuotteesta hyvitystä. Prosessiin voi osallistua useita agentteja, mutta jaetaan ne tätä prosessia varten suunniteltuihin agentteihin ja yleisiin agentteihin, joita voidaan käyttää myös muissa prosesseissa.

**Hyvitysprosessiin tarkoitetut agentit**:

Seuraavat agentit voisivat osallistua hyvitysprosessiin:

- **Asiakasagentti**: Tämä agentti edustaa asiakasta ja vastaa hyvitysprosessin käynnistämisestä.
- **Myyjäagentti**: Tämä agentti edustaa myyjää ja vastaa hyvityksen käsittelystä.
- **Maksuagentti**: Tämä agentti edustaa maksuprosessia ja vastaa asiakkaan maksun hyvittämisestä.
- **Ratkaisuagentti**: Tämä agentti edustaa ongelmanratkaisuprosessia ja vastaa hyvitysprosessin aikana ilmenevien ongelmien ratkaisemisesta.
- **Vaatimustenmukaisuusagentti**: Tämä agentti edustaa vaatimustenmukaisuusprosessia ja vastaa sen varmistamisesta, että hyvitysprosessi noudattaa määräyksiä ja käytäntöjä.

**Yleiset agentit**:

Näitä agentteja voidaan käyttää liiketoimintasi muissa osissa.

- **Toimitusagentti**: Tämä agentti edustaa toimitusprosessia ja vastaa tuotteen palauttamisesta myyjälle. Tätä agenttia voidaan käyttää sekä hyvitysprosessissa että esimerkiksi ostetun tuotteen yleisessä toimittamisessa.
- **Palautteenkeruuagentti**: Tämä agentti edustaa palautteenkeruuprosessia ja vastaa asiakkaan palautteen keräämisestä. Palautetta voidaan kerätä milloin tahansa, ei vain hyvitysprosessin aikana.
- **Eskalointiagentti**: Tämä agentti edustaa eskalointiprosessia ja vastaa ongelmien siirtämisestä ylemmälle tukitasolle. Tämäntyyppistä agenttia voidaan käyttää kaikissa prosesseissa, joissa ongelma on eskaloitava.
- **Ilmoitusagentti**: Tämä agentti edustaa ilmoitusprosessia ja vastaa ilmoitusten lähettämisestä asiakkaalle hyvitysprosessin eri vaiheissa.
- **Analytiikka-agentti**: Tämä agentti edustaa analytiikkaprosessia ja vastaa hyvitysprosessiin liittyvien tietojen analysoinnista.
- **Tarkastusagentti**: Tämä agentti edustaa tarkastusprosessia ja vastaa hyvitysprosessin tarkastamisesta sen varmistamiseksi, että se toteutetaan oikein.
- **Raportointiagentti**: Tämä agentti edustaa raportointiprosessia ja vastaa hyvitysprosessia koskevien raporttien luomisesta.
- **Tietämysagentti**: Tämä agentti edustaa tietämyksenhallintaprosessia ja vastaa hyvitysprosessiin liittyvien tietojen tietämyskannan ylläpidosta. Tämä agentti voi tuntea hyvin sekä hyvityksiin että liiketoimintasi muihin osa-alueisiin liittyvät asiat.
- **Tietoturva-agentti**: Tämä agentti edustaa tietoturvaprosessia ja vastaa hyvitysprosessin tietoturvan varmistamisesta.
- **Laatuagentti**: Tämä agentti edustaa laadunhallintaprosessia ja vastaa hyvitysprosessin laadun varmistamisesta.

Edellä lueteltiin melko monta agenttia sekä hyvitysprosessiin että muihin liiketoimintasi osa-alueisiin käytettäviksi. Toivottavasti tämä auttaa sinua hahmottamaan, miten voit päättää, mitä agentteja moniagenttijärjestelmässäsi kannattaa käyttää.

## Tehtävä

Suunnittele moniagenttijärjestelmä asiakastukiprosessia varten. Tunnista prosessiin osallistuvat agentit, niiden roolit ja vastuut sekä se, miten ne ovat vuorovaikutuksessa keskenään. Ota huomioon sekä asiakastukiprosessiin liittyvät agentit että yleiset agentit, joita voidaan käyttää liiketoimintasi muissa osissa.

> Pohdi asiaa ennen kuin luet seuraavan ratkaisun; saatat tarvita enemmän agentteja kuin luulet.

> VINKKI: Mieti asiakastukiprosessin eri vaiheita ja pohdi myös, mitä agentteja tarvitaan missä tahansa järjestelmässä.

## Ratkaisu

[Ratkaisu](./solution/solution.md)

## Osaamisen tarkistukset

### Kysymys 1

Mikä skenaario sopii parhaiten moniagenttijärjestelmään?

- [ ] A1: Tukibotti vastaa yleisiin kysymyksiin yhden tietämyskannan ja pienen työkalujoukon avulla.
- [ ] A2: Hyvitysprosessissa tarvitaan erilliset petosten torjunnan, maksujen ja vaatimustenmukaisuuden roolit, joilla kullakin on omat työkalunsa ja joiden tulokset on koordinoitava.
- [ ] A3: Sama yksinkertainen luokittelupyyntö saapuu tuhansia kertoja tunnissa.

### Kysymys 2

Milloin yksittäinen agentti on yleensä parempi valinta?

- [ ] A1: Tehtävä voidaan hoitaa yhdellä ohje- ja työkalujoukolla ilman asiantuntijoiden välisiä siirtoja.
- [ ] A2: Agentilla on käytössään useampi kuin yksi työkalu.
- [ ] A3: Työnkulku edellyttää erillisiä rooleja, joilla on erilaiset käyttöoikeudet ja itsenäiset tarkastusketjut.

[Tietovisan ratkaisu](./solution/solution-quiz.md)

## Yhteenveto

Tässä oppitunnissa tarkastelimme moniagenttisuunnittelumallia, mukaan lukien tilanteita, joissa moniagenttijärjestelmät soveltuvat käyttöön, moniagenttijärjestelmien etuja yksittäiseen agenttiin verrattuna, moniagenttisuunnittelumallin toteuttamisen rakennuspalikoita sekä sitä, miten useiden agenttien keskinäistä vuorovaikutusta voidaan seurata.

### Lisää kysymyksiä moniagenttisuunnittelumallista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) ja tapaa muita oppijoita, osallistu vastaanottoajoille ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkin dokumentaatio</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agenttisuunnittelumallit</a>


## Edellinen oppitunti

[Suunnittelun suunnittelu](../07-planning-design/README.md)

## Seuraava oppitunti

[Metakognitio tekoälyagenteissa](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->