# Kontekstisuunnittelu tekoälyagenteille

[![Kontekstisuunnittelu](../../../translated_images/fi/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Napsauta yllä olevaa kuvaa katsoaksesi tämän oppitunnin videon)_

Sen sovelluksen monimutkaisuuden ymmärtäminen, jota varten rakennat tekoälyagenttia, on tärkeää luotettavan agentin luomiseksi. Meidän on rakennettava tekoälyagentteja, jotka hallitsevat tietoa tehokkaasti vastatakseen monimutkaisiin tarpeisiin pelkkää kehotetekniikkaa laajemmin.

Tässä oppitunnissa tarkastelemme, mitä kontekstisuunnittelu tarkoittaa ja mikä sen rooli on tekoälyagenttien rakentamisessa.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

• **Mitä kontekstisuunnittelu on** ja miten se eroaa kehotetekniikasta.

• **Tehokkaan kontekstisuunnittelun strategiat**, mukaan lukien tiedon kirjoittaminen, valitseminen, tiivistäminen ja eristäminen.

• **Yleiset kontekstin virhetilanteet** jotka voivat suistaa tekoälyagenttisi raiteiltaan, ja niiden korjaaminen.

## Oppimistavoitteet

Oppitunnin suoritettuasi ymmärrät, miten voit:

• **Määritellä kontekstisuunnittelun** ja erottaa sen kehotetekniikasta.

• **Tunnistaa kontekstin keskeiset osat** suurissa kielimalleissa (LLM) käyttävissä sovelluksissa.

• **Soveltaa kontekstin kirjoittamisen, valitsemisen, tiivistämisen ja eristämisen strategioita** agentin suorituskyvyn parantamiseksi.

• **Tunnistaa yleiset kontekstin virhetilanteet** kuten myrkyttymisen, häiriintymisen, sekaannuksen ja ristiriidan, sekä toteuttaa niiden lieventämiseen tarkoitettuja tekniikoita.

## Mitä kontekstisuunnittelu on?

Tekoälyagenteille konteksti ohjaa tekoälyagentin suunnittelua ja saa sen suorittamaan tiettyjä toimia. Kontekstisuunnittelussa varmistetaan, että tekoälyagentilla on tehtävän seuraavan vaiheen suorittamiseen tarvittavat tiedot. Konteksti-ikkunan koko on rajallinen, joten agenttien rakentajina meidän on kehitettävä järjestelmiä ja prosesseja, joilla konteksti-ikkunaan lisättävää tietoa hallitaan, siitä poistetaan tietoa ja sitä tiivistetään.

### Kehotetekniikka ja kontekstisuunnittelu

Kehotetekniikassa keskitytään yhteen staattiseen ohjekokonaisuuteen, jolla tekoälyagentteja ohjataan tehokkaasti sääntöjen avulla. Kontekstisuunnittelussa hallitaan dynaamista tietokokonaisuutta, johon sisältyy myös alkuperäinen kehote, jotta tekoälyagentilla on tarvitsemansa tiedot ajan mittaan. Kontekstisuunnittelun keskeisenä ajatuksena on tehdä tästä prosessista toistettava ja luotettava.

### Kontekstin tyypit

[![Kontekstin tyypit](../../../translated_images/fi/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

On tärkeää muistaa, ettei konteksti ole vain yksi asia. Tekoälyagentin tarvitsemat tiedot voivat olla peräisin monista eri lähteistä, ja meidän tehtävämme on varmistaa, että agentilla on pääsy näihin lähteisiin:

Tekoälyagentin hallinnoitaviin kontekstitietoihin voivat kuulua seuraavat:

• **Ohjeet:** Nämä ovat kuin agentin ”säännöt” – kehotteita, järjestelmäviestejä ja muutaman esimerkin kehotteita, (jotka näyttävät tekoälylle, miten jokin asia tehdään), sekä kuvauksia työkaluista, joita se voi käyttää. Tässä kehotetekniikan painopiste yhdistyy kontekstisuunnitteluun.

• **Tietämys:** Tähän sisältyvät tosiasiat, tietokannoista haetut tiedot ja agentin ajan mittaan kartuttamat pitkäaikaiset muistot. Tähän kuuluu myös Retrieval Augmented Generation -järjestelmän integrointi (RAG) jos agentin on päästävä käsiksi eri tietämysvarastoihin ja tietokantoihin.

• **Työkalut:** Nämä ovat ulkoisten funktioiden, API-rajapintojen ja MCP-palvelimien määrityksiä, joita agentti voi kutsua, sekä niistä saatavaa palautetta (tuloksia) niiden käytöstä.

• **Keskusteluhistoria:** Käyttäjän kanssa käyty jatkuva vuoropuhelu. Ajan mittaan nämä keskustelut pitenevät ja monimutkaistuvat, jolloin ne vievät tilaa konteksti-ikkunassa.

• **Käyttäjän mieltymykset:** Ajan mittaan opitut tiedot käyttäjän mieltymyksistä ja vastenmielisyyksistä. Ne voidaan tallentaa ja ottaa käyttöön keskeisiä päätöksiä tehtäessä käyttäjän auttamiseksi.

## Tehokkaan kontekstisuunnittelun strategiat

### Suunnittelustrategiat

[![Kontekstisuunnittelun parhaat käytännöt](../../../translated_images/fi/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Hyvä kontekstisuunnittelu alkaa hyvästä suunnittelusta. Seuraava lähestymistapa auttaa sinua pohtimaan, miten kontekstisuunnittelua voi soveltaa:

1. **Määritä selkeät tulokset** – Tekoälyagenteille annettavien tehtävien tulokset on määriteltävä selkeästi. Vastaa kysymykseen: ”Miltä maailma näyttää, kun tekoälyagentti on saanut tehtävänsä valmiiksi?” Toisin sanoen, mikä muutos, tieto tai vastaus käyttäjällä pitäisi olla tekoälyagentin kanssa asioinnin jälkeen?
2. **Kartoita konteksti** – Kun olet määritellyt tekoälyagentin tulokset, sinun on vastattava kysymykseen: ”Mitä tietoja tekoälyagentti tarvitsee tämän tehtävän suorittamiseen?” Näin voit alkaa kartoittaa, mistä nämä tiedot löytyvät.
3. **Luo kontekstiputket** – Kun nyt tiedät, mistä tiedot löytyvät, sinun on vastattava kysymykseen: ”Miten agentti saa nämä tiedot?” Tämä voidaan toteuttaa monella tavalla, kuten RAG:n, MCP-palvelimien ja muiden työkalujen avulla.

### Käytännön strategiat

Suunnittelu on tärkeää, mutta kun tietoa alkaa virrata agentin konteksti-ikkunaan, tarvitsemme käytännön strategioita sen hallintaan:

#### Kontekstin hallinta

Vaikka osa tiedoista lisätään konteksti-ikkunaan automaattisesti, kontekstisuunnittelussa otetaan näiden tietojen käsittelyssä aktiivisempi rooli. Tämä voidaan toteuttaa muutamilla strategioilla:

 1. **Agentin muistiinpanotila**
 Tämän avulla tekoälyagentti voi tehdä muistiinpanoja nykyiseen tehtävään ja käyttäjän kanssa käytävään vuorovaikutukseen liittyvistä tiedoista yhden istunnon aikana. Muistiinpanot tulee tallentaa konteksti-ikkunan ulkopuolelle tiedostoon tai suorituksenaikaiseen objektiin, josta agentti voi tarvittaessa hakea ne myöhemmin saman istunnon aikana.

 2. **Muistit**
 Muistiinpanotila soveltuu hyvin yhden istunnon tietojen hallintaan konteksti-ikkunan ulkopuolella. Muistien avulla agentit voivat tallentaa ja hakea olennaisia tietoja useiden istuntojen välillä. Tällaisia tietoja voivat olla yhteenvedot, käyttäjän mieltymykset ja palaute, jonka avulla toimintaa voidaan parantaa tulevaisuudessa.

 3. **Kontekstin tiivistäminen**
  Kun konteksti-ikkuna kasvaa ja lähestyy rajaa, voidaan käyttää esimerkiksi yhteenvetojen tekemistä ja sisällön karsimista. Tällöin säilytetään vain olennaisimmat tiedot tai poistetaan vanhempia viestejä.
  
 4. **Moniagenttijärjestelmät**
  Moniagenttijärjestelmän kehittäminen on yksi kontekstisuunnittelun muoto, sillä jokaisella agentilla on oma konteksti-ikkunansa. Näitä järjestelmiä rakennettaessa on myös suunniteltava, miten konteksti jaetaan ja välitetään eri agenteille.
  
 5. **Hiekkalaatikkoympäristöt**
  Jos agentin on suoritettava koodia tai käsiteltävä asiakirjan suuria tietomääriä, tulosten käsittely voi kuluttaa paljon tokeneita. Sen sijaan, että kaikki tallennettaisiin konteksti-ikkunaan, agentti voi käyttää hiekkalaatikkoympäristöä, jossa koodi suoritetaan ja josta luetaan vain tulokset ja muut olennaiset tiedot.
  
 6. **Suorituksenaikaiset tilaoliot**
   Tämä toteutetaan luomalla tietosäiliöitä tilanteisiin, joissa agentin on päästävä käsiksi tiettyihin tietoihin. Monimutkaisessa tehtävässä agentti voi tallentaa kunkin alitehtävän tulokset vaihe vaiheelta, jolloin konteksti liittyy vain kyseiseen alitehtävään.

#### Kontekstin tarkastelu

Kun olet soveltanut jotakin näistä strategioista, kannattaa tarkistaa, mitä seuraava mallikutsu todella vastaanotti. Hyödyllinen virheenjäljityskysymys on:

> Latasiko agentti liikaa kontekstia, vääränlaista kontekstia vai jäikö siltä puuttumaan tarvitsemansa konteksti?

Tähän kysymykseen vastaaminen ei edellytä raakamuotoisten kehotteiden, työkalujen tulosteiden tai muistisisältöjen kirjaamista lokiin. Tuotantokäytössä kannattaa tallentaa pieniä kontekstin tarkastelutietueita, joihin kirjataan määrät, tunnisteet, tiivisteet ja käytäntömerkinnät:

- **Valinta:** Seuraa, kuinka monta ehdokaspalaa, työkalua tai muistia harkittiin, kuinka monta valittiin ja mikä sääntö tai pistemäärä aiheutti muiden suodattamisen pois.
- **Tiivistäminen:** Kirjaa lähdealue tai jäljitystunniste, yhteenvetotunniste, arvioitu tokenmäärä ennen tiivistämistä ja sen jälkeen sekä tieto siitä, jätettiinkö raakasisältö pois seuraavasta kutsusta.
- **Eristäminen:** Merkitse, mikä alitehtävä suoritettiin erillisessä agentissa, istunnossa tai hiekkalaatikossa, millainen rajattu yhteenveto palautettiin ja pysyikö suuri työkalutuloste pääagentin kontekstin ulkopuolella.
- **Muisti ja RAG:** Tallenna haettujen asiakirjojen tunnisteet, muistitunnisteet, pisteet, valitut tunnisteet ja tietojen peittämisen tila koko haetun tekstin sijaan.
- **Turvallisuus ja yksityisyys:** Suosi tiivisteitä, tunnisteita, tokenmääriä ja käytäntömerkintöjä arkaluonteisten kehotetekstien, työkalujen argumenttien, työkalujen tulosten tai käyttäjän muistisisältöjen sijaan.

Tavoitteena ei ole säilyttää enemmän kontekstia. Tarkoituksena on jättää riittävästi näyttöä, jotta kehittäjä voi selvittää, mitä kontekstistrategiaa käytettiin ja muuttiko se seuraavaa mallikutsua aiotulla tavalla.

### Esimerkki kontekstisuunnittelusta

Oletetaan, että haluamme tekoälyagentin **"varaavan minulle matkan Pariisiin."**

• Yksinkertainen agentti, joka käyttää vain kehotetekniikkaa, saattaisi vastata vaikkapa näin: **"Selvä, milloin haluaisit matkustaa Pariisiin?**". Se käsitteli vain suoran kysymyksesi sillä hetkellä, kun käyttäjä sen esitti.

• Kontekstisuunnittelustrategioita käyttävä agentti toimisi paljon laajemmin. Ennen vastaamista sen järjestelmä voisi esimerkiksi:

  ◦ **Tarkistaa kalenterisi** vapaiden päivien varalta (ja hakea ajantasaisia tietoja).

 ◦ **Palauttaa mieleen aiemmat matkustusmieltymyksesi** (pitkäaikaisesta muistista) kuten suosikkilentoyhtiösi, budjettisi ja sen, suositko suoria lentoja.

 ◦ **Tunnistaa käytettävissä olevat työkalut** lentojen ja hotellien varaamiseen.

- Esimerkkivastaus voisi sitten olla: ”Hei [Your Name]! Näen, että olet vapaa lokakuun ensimmäisellä viikolla. Etsinkö suoria lentoja Pariisiin [Preferred Airline] tavanomaisen budjettisi puitteissa [Budget]?” Tämä rikkaampi, kontekstitietoinen vastaus havainnollistaa kontekstisuunnittelun voimaa.

## Yleiset kontekstin virhetilanteet

### Kontekstin myrkyttyminen

**Mitä se on:** Kun hallusinaatio (LLM:n tuottama virheellinen tieto) tai virhe päätyy kontekstiin ja siihen viitataan toistuvasti, agentti voi alkaa tavoitella mahdottomia päämääriä tai kehittää järjettömiä strategioita.

**Mitä tehdä:** Ota käyttöön **kontekstin validointi** ja **karanteeni**. Tarkista tiedot ennen niiden lisäämistä pitkäaikaiseen muistiin. Jos mahdollinen myrkyttyminen havaitaan, aloita uudet kontekstiketjut, jotta virheellinen tieto ei leviä.

**Esimerkki lentomatkan varaamisesta:** Agenttisi kuvittelee **suoran lennon pieneltä paikalliselta lentoasemalta kaukaiseen kansainväliseen kaupunkiin** vaikka lentoasemalta ei todellisuudessa ole kansainvälisiä lentoja. Tämä olematon lentoyhteys tallentuu kontekstiin. Kun myöhemmin pyydät agenttia tekemään varauksen, se yrittää jatkuvasti löytää lippuja tälle mahdottomalle reitille, mikä johtaa toistuviin virheisiin.

**Ratkaisu:** Toteuta vaihe, joka **varmistaa lentojen olemassaolon ja reitit reaaliaikaisen API:n avulla** _ennen kuin_ lentotieto lisätään agentin työskentelykontekstiin. Jos validointi epäonnistuu, virheellinen tieto ”asetetaan karanteeniin” eikä sitä enää käytetä.

### Kontekstin aiheuttama häiriintyminen

**Mitä se on:** Kun konteksti kasvaa niin suureksi, että malli keskittyy liikaa kertyneeseen historiaan sen sijaan, että hyödyntäisi koulutuksessa oppimaansa, seurauksena voi olla toistuvaa tai hyödytöntä toimintaa. Mallit saattavat alkaa tehdä virheitä jo ennen konteksti-ikkunan täyttymistä.

**Mitä tehdä:** Käytä **kontekstin tiivistämistä**. Tiivistä kertyneet tiedot ajoittain lyhyemmiksi yhteenvedoiksi, joissa tärkeät yksityiskohdat säilyvät ja toisteinen historia poistetaan. Tämä auttaa ”palauttamaan” fokuksen.

**Esimerkki lentomatkan varaamisesta:** Olet keskustellut pitkään monista unelmiesi matkakohteista ja kertonut yksityiskohtaisesti kahden vuoden takaisesta reppureissustasi. Kun lopulta pyydät agenttia **"etsimään minulle edullisen lennon** **ensi kuulle****,"** agentti juuttuu vanhoihin ja epäolennaisiin yksityiskohtiin ja kyselee jatkuvasti reppureissusi varusteista tai aiemmista matkasuunnitelmista nykyisen pyyntösi sijaan.

**Ratkaisu:** Tietyn vuoromäärän jälkeen tai kontekstin kasvaessa liian suureksi agentin pitäisi **tehdä yhteenveto keskustelun uusimmista ja olennaisimmista osista** – keskittyä nykyisiin matkapäiviisi ja määränpäähäsi – ja käyttää tiivistettyä yhteenvetoa seuraavassa LLM-kutsussa sekä hylätä vähemmän olennainen aiempi keskustelu.

### Kontekstin aiheuttama sekaannus

**Mitä se on:** Kun tarpeeton konteksti, usein liian suuri määrä käytettävissä olevia työkaluja, saa mallin tuottamaan huonoja vastauksia tai kutsumaan epäolennaisia työkaluja. Pienet mallit ovat erityisen alttiita tälle.

**Mitä tehdä:** Ota käyttöön **työkalujen valikoiman hallinta** RAG-tekniikoita hyödyntäen. Tallenna työkalujen kuvaukset vektoritietokantaan ja valitse _vain_ kullekin tehtävälle olennaisimmat työkalut. Tutkimusten mukaan valittavien työkalujen määrä kannattaa rajata alle 30:een.

**Esimerkki lentomatkan varaamisesta:** Agentillasi on käytössään kymmeniä työkaluja: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, ja niin edelleen. Kysyt: **"Mikä on paras tapa liikkua Pariisissa?"** Työkalujen suuren määrän vuoksi agentti hämmentyy ja yrittää kutsua `book_flight` _Pariisin sisällä_ tai `rent_car` vaikka suosit julkista liikennettä, sillä työkalujen kuvaukset voivat mennä päällekkäin tai agentti ei yksinkertaisesti osaa valita parasta vaihtoehtoa.

**Ratkaisu:** Käytä **RAG:ia työkalujen kuvausten hakuun**. Kun kysyt, miten Pariisissa kannattaa liikkua, järjestelmä hakee dynaamisesti _vain_ olennaisimmat työkalut, kuten `rent_car` tai `public_transport_info` kyselysi perusteella ja esittää LLM:lle rajatun työkalukokoelman.

### Kontekstin ristiriita

**Mitä se on:** Kun konteksti sisältää ristiriitaista tietoa, mikä johtaa epäjohdonmukaiseen päättelyyn tai huonoihin lopullisiin vastauksiin. Näin käy usein, kun tietoa saapuu vaiheittain ja virheelliset alkuoletukset jäävät kontekstiin.

**Mitä tehdä:** Käytä **kontekstin karsimista** ja **tietojen siirtämistä sivuun**. Karsiminen tarkoittaa vanhentuneen tai ristiriitaisen tiedon poistamista uusien tietojen saapuessa. Tietojen siirtäminen sivuun antaa mallille erillisen ”muistiinpanotilan”, jossa se voi käsitellä tietoa sotkematta pääkontekstia.

**Matkavarauksen esimerkki:** Kerrot aluksi agentillesi, **"Haluan lentää turistiluokassa."** Myöhemmin keskustelussa muutat mielesi ja sanot, **"Itse asiassa tällä matkalla haluan matkustaa bisnesluokassa."** Jos molemmat ohjeet jäävät kontekstiin, agentti voi saada ristiriitaisia hakutuloksia tai hämmentyä siitä, kumpaa mieltymystä sen pitäisi painottaa.

**Ratkaisu:** Ota käyttöön **kontekstin karsiminen**. Kun uusi ohje on ristiriidassa vanhan kanssa, vanhempi ohje poistetaan kontekstista tai korvataan siinä nimenomaisesti. Vaihtoehtoisesti agentti voi käyttää **väliaikaista muistia** ristiriitaisten mieltymysten yhteensovittamiseen ennen päätöksentekoa, jotta sen toimintaa ohjaa vain lopullinen, johdonmukainen ohje.

## Onko sinulla lisää kysymyksiä kontekstisuunnittelusta?

Liity [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) tavataksesi muita oppijoita, osallistuaksesi kyselytunneille ja saadaksesi vastauksia tekoälyagentteja koskeviin kysymyksiisi.
## Edellinen oppitunti

[Agenttiprotokollat](../11-agentic-protocols/README.md)

## Seuraava oppitunti

[Tekoälyagenttien muisti](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->