# Tekoälyagentit tuotannossa: havainnoitavuus ja arviointi

[![Tekoälyagentit tuotannossa](../../../translated_images/fi/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kun tekoälyagentit siirtyvät kokeellisista prototyypeistä tosielämän sovelluksiin, on tärkeää pystyä ymmärtämään niiden toimintaa, seuraamaan niiden suorituskykyä ja arvioimaan niiden tuloksia järjestelmällisesti.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat/ymmärtää:
- Agenttien havainnoitavuuden ja arvioinnin keskeiset käsitteet
- Tekniikoita agenttien suorituskyvyn, kustannusten ja tehokkuuden parantamiseen
- Mitä tekoälyagenteista kannattaa arvioida ja miten se tehdään järjestelmällisesti
- Miten kustannuksia hallitaan, kun tekoälyagentteja otetaan käyttöön tuotannossa
- Miten Microsoft Agent Frameworkilla rakennettuihin agentteihin lisätään mittausinstrumentointi

Tavoitteena on antaa sinulle tietoa, jonka avulla voit muuttaa ”mustan laatikon” agentit läpinäkyviksi, hallittaviksi ja luotettaviksi järjestelmiksi.

_**Huomautus:** On tärkeää ottaa käyttöön turvallisia ja luotettavia tekoälyagentteja. Tutustu myös oppituntiin [Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md) .._

## Jäljet ja spanit

Havainnoitavuustyökalut, kuten [Langfuse](https://langfuse.com/) tai [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) esittävät agentin suoritusajot yleensä jälkinä ja spaneina.

- **Jälki** kuvaa agentin koko tehtävän alusta loppuun (esimerkiksi käyttäjän kyselyyn vastaamisen).
- **Spanit** ovat jäljen yksittäisiä vaiheita (kuten kielimallin kutsuminen tai tietojen hakeminen).

![Jälkipuu Langfusessa](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ilman havainnoitavuutta tekoälyagentti voi tuntua ”mustalta laatikolta”: sen sisäinen tila ja päättely ovat läpinäkymättömiä, mikä vaikeuttaa ongelmien diagnosointia ja suorituskyvyn optimointia. Havainnoitavuuden ansiosta agenteista tulee ”lasilaatikoita”, jotka tarjoavat läpinäkyvyyttä. Se on ratkaisevan tärkeää luottamuksen rakentamiseksi ja sen varmistamiseksi, että agentit toimivat tarkoitetulla tavalla. 

## Miksi havainnoitavuudella on merkitystä tuotantoympäristöissä

Tekoälyagenttien siirtäminen tuotantoympäristöihin tuo mukanaan uusia haasteita ja vaatimuksia. Havainnoitavuus ei ole enää vain mukava lisä, vaan kriittinen ominaisuus:

*   **Virheenkorjaus ja juurisyyn analysointi**: Kun agentti epäonnistuu tai tuottaa odottamattoman tuloksen, havainnoitavuustyökalut tarjoavat jäljet, joiden avulla virheen lähde voidaan paikantaa. Tämä on erityisen tärkeää monimutkaisissa agenteissa, joihin voi sisältyä useita LLM-kutsuja, työkalujen käyttöä ja ehdollista logiikkaa.
*   **Viiveiden ja kustannusten hallinta**: Tekoälyagentit tukeutuvat usein LLM-malleihin ja muihin ulkoisiin rajapintoihin, joiden käytöstä laskutetaan token- tai kutsukohtaisesti. Havainnoitavuus mahdollistaa näiden kutsujen tarkan seurannan ja auttaa tunnistamaan toiminnot, jotka ovat poikkeuksellisen hitaita tai kalliita. Näin tiimit voivat optimoida kehotteita, valita tehokkaampia malleja tai suunnitella työnkulkuja uudelleen käyttökustannusten hallitsemiseksi ja hyvän käyttökokemuksen varmistamiseksi.
*   **Luottamus, turvallisuus ja vaatimustenmukaisuus**: Monissa sovelluksissa on tärkeää varmistaa, että agentit toimivat turvallisesti ja eettisesti. Havainnoitavuus tarjoaa tarkastusjäljen agenttien toimista ja päätöksistä. Sen avulla voidaan havaita ja lieventää esimerkiksi kehoteinjektioihin, haitallisen sisällön tuottamiseen tai henkilötietojen virheelliseen käsittelyyn liittyviä ongelmia (PII). Voit esimerkiksi tarkastella jälkiä ja selvittää, miksi agentti antoi tietyn vastauksen tai käytti tiettyä työkalua.
*   **Jatkuvan parantamisen kehät**: Havainnoitavuustiedot ovat iteratiivisen kehitysprosessin perusta. Seuraamalla agenttien toimintaa tosielämässä tiimit voivat tunnistaa parannuskohteita, kerätä tietoa mallien hienosäätöä varten ja arvioida muutosten vaikutuksia. Näin syntyy palautesilmukka, jossa verkkokäytön arvioinnista saadut tuotantotiedot ohjaavat offline-kokeiluja ja jatkokehitystä, mikä parantaa agenttien suorituskykyä asteittain.

## Seurattavat keskeiset mittarit

Agenttien toiminnan seuraamiseksi ja ymmärtämiseksi kannattaa seurata erilaisia mittareita ja signaaleja. Mittarit voivat vaihdella agentin käyttötarkoituksen mukaan, mutta jotkin niistä ovat yleisesti tärkeitä.

Tässä on joitakin yleisimpiä havainnoitavuustyökalujen seuraamia mittareita:

**Viive:** Kuinka nopeasti agentti vastaa? Pitkät odotusajat heikentävät käyttökokemusta. Mittaa tehtävien ja yksittäisten vaiheiden viiveitä jäljittämällä agentin suorituksia. Jos esimerkiksi agentilta kuluu kaikkiin mallikutsuihin 20 sekuntia, sitä voidaan nopeuttaa käyttämällä nopeampaa mallia tai suorittamalla mallikutsut rinnakkain.

**Kustannukset:** Paljonko yksi agentin suoritusajo maksaa? Tekoälyagentit käyttävät LLM-kutsuja, joista laskutetaan token-kohtaisesti, sekä ulkoisia rajapintoja. Toistuva työkalujen käyttö tai useat kehotteet voivat kasvattaa kustannuksia nopeasti. Jos agentti esimerkiksi kutsuu LLM-mallia viisi kertaa vain vähäisen laadunparannuksen vuoksi, kannattaa arvioida, ovatko kustannukset perusteltuja vai voiko kutsujen määrää vähentää tai käyttää halvempaa mallia. Reaaliaikainen seuranta voi myös auttaa tunnistamaan odottamattomia kustannuspiikkejä (esimerkiksi virheitä, jotka aiheuttavat liiallisia API-kutsusilmukoita).

**Pyyntövirheet:** Kuinka monta pyyntöä agentti epäonnistui käsittelemään? Tähän voivat sisältyä API-virheet tai epäonnistuneet työkalukutsut. Voit tehdä agentista tuotannossa kestävämmän määrittämällä varamenettelyjä tai uudelleenyrityksiä. Jos esimerkiksi LLM-palveluntarjoaja A ei ole käytettävissä, voit siirtyä varalla olevaan LLM-palveluntarjoajaan B.

**Käyttäjäpalaute:** Suorien käyttäjäarvioiden kerääminen antaa arvokkaita tietoja. Niitä voivat olla esimerkiksi nimenomaiset arviot (👍 peukku ylös/👎 peukku alas, ⭐ 1–5 tähteä) tai tekstimuotoiset kommentit. Jatkuva kielteinen palaute on syytä ottaa huomioon, sillä se kertoo, ettei agentti toimi odotetulla tavalla. 

**Epäsuora käyttäjäpalaute:** Käyttäjien toiminta antaa epäsuoraa palautetta myös ilman nimenomaisia arvioita. Tähän voi kuulua kysymyksen muotoileminen heti uudelleen, toistuvat kyselyt tai uudelleenyrityspainikkeen napsauttaminen. Jos käyttäjät esimerkiksi kysyvät toistuvasti samaa asiaa, se kertoo, ettei agentti toimi odotetulla tavalla.

**Tarkkuus:** Kuinka usein agentti tuottaa oikeita tai toivottuja tuloksia? Tarkkuuden määritelmät vaihtelevat (esimerkiksi ongelmanratkaisun oikeellisuus, tiedonhaun tarkkuus tai käyttäjätyytyväisyys). Ensimmäiseksi on määriteltävä, miltä onnistuminen näyttää kyseisen agentin kohdalla. Tarkkuutta voi seurata automaattisilla tarkistuksilla, arviointipisteillä tai tehtävän valmistumista kuvaavilla tunnisteilla. Jäljet voi esimerkiksi merkitä tunnisteilla ”onnistui” tai ”epäonnistui”. 

**Automaattiset arviointimittarit:** Voit myös määrittää automaattisia arviointeja. Voit esimerkiksi käyttää LLM-mallia agentin tuloksen pisteyttämiseen sen perusteella, onko se hyödyllinen, tarkka vai ei. Saatavilla on myös useita avoimen lähdekoodin kirjastoja, joiden avulla agentin eri ominaisuuksia voidaan pisteyttää. Esimerkiksi [RAGAS](https://docs.ragas.io/) RAG-agenteille tai [LLM Guard](https://github.com/protectai/llm-guard) haitallisen kielen tai kehoteinjektioiden havaitsemiseen. 

Käytännössä nämä mittarit yhdessä antavat kattavimman kuvan tekoälyagentin kunnosta. Tässä luvussa [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb)näytämme, miltä mittarit näyttävät käytännön esimerkeissä. Ensin opimme kuitenkin, millainen tyypillinen arviointityönkulku on.

## Lisää agenttiin mittausinstrumentointi

Jäljitietojen keräämistä varten koodiin on lisättävä mittausinstrumentointi. Tavoitteena on saada agentin koodi tuottamaan jälkiä ja mittareita, joita havainnoitavuusalusta voi tallentaa, käsitellä ja visualisoida.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) on vakiinnuttanut asemansa LLM-havainnoitavuuden alan standardina. Se tarjoaa API-rajapintoja, SDK-paketteja ja työkaluja telemetriatietojen tuottamiseen, keräämiseen ja vientiin. 

Saatavilla on monia mittausinstrumentointikirjastoja, jotka kietovat olemassa olevat agenttikehykset ja helpottavat OpenTelemetry-spanien vientiä havainnoitavuustyökaluun. Microsoft Agent Framework sisältää natiivin OpenTelemetry-integraation. Alla on esimerkki MAF-agentin mittausinstrumentoinnista:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Tämän luvun [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb) näytetään, miten MAF-agenttiin lisätään mittausinstrumentointi.

**Spanien luominen manuaalisesti:** Mittausinstrumentointikirjastot tarjoavat hyvän perustan, mutta toisinaan tarvitaan tarkempia tai mukautettuja tietoja. Voit luoda spaneja manuaalisesti sovelluslogiikan mukauttamista varten. Vielä tärkeämpää on, että niiden avulla automaattisesti tai manuaalisesti luotuihin spaneihin voidaan lisätä mukautettuja attribuutteja (joita kutsutaan myös tunnisteiksi tai metatiedoiksi). Nämä attribuutit voivat sisältää liiketoimintakohtaisia tietoja, välilaskelmia tai kontekstia, josta voi olla hyötyä virheenkorjauksessa tai analysoinnissa, kuten `user_id`, `session_id`, tai `model_version`.

Esimerkki jälkien ja spanien manuaalisesta luomisesta [Langfusen Python SDK:lla](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentin arviointi

Havainnoitavuus antaa meille mittareita, mutta arvioinnissa analysoidaan näitä tietoja (ja tehdään testejä) sen määrittämiseksi, kuinka hyvin tekoälyagentti toimii ja miten sitä voidaan parantaa. Toisin sanoen: kun jäljet ja mittarit ovat käytettävissäsi, miten käytät niitä agentin arviointiin ja päätöksentekoon? 

Säännöllinen arviointi on tärkeää, sillä tekoälyagenttien toiminta ei usein ole determinististä ja ne voivat muuttua (päivitysten tai mallin toiminnan ajautumisen myötä) – ilman arviointia et tiedä, tekeekö ”älykäs agenttisi” todella työnsä hyvin vai onko sen suorituskyky heikentynyt.

Tekoälyagenttien arvioinnit jakautuvat kahteen luokkaan: **verkkokäytön arviointiin** ja **offline-arviointiin**. Molemmat ovat hyödyllisiä ja täydentävät toisiaan. Aloitamme yleensä offline-arvioinnista, sillä se on vähimmäisvaatimus ennen minkään agentin käyttöönottoa.

### Offline-arviointi

![Langfusen aineistokohteet](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Tässä agenttia arvioidaan hallitussa ympäristössä, yleensä testiaineistoilla eikä oikeilla käyttäjäkyselyillä. Käytössä on kuratoituja aineistoja, joiden odotetut tulokset tai oikea toimintatapa tunnetaan. Sen jälkeen agenttia suoritetaan näiden aineistojen avulla. 

Jos olet esimerkiksi rakentanut matemaattisten sanallisten tehtävien agentin, sinulla voi olla [testiaineisto](https://huggingface.co/datasets/openai/gsm8k) , jossa on 100 tehtävää ja niiden tunnetut vastaukset. Offline-arviointia tehdään usein kehityksen aikana (ja se voi olla osa CI/CD-putkia) parannusten tarkistamiseksi tai suorituskyvyn heikkenemisen ehkäisemiseksi. Sen etuna on, että se on **toistettavissa ja tuottaa selkeät tarkkuusmittarit, koska oikeat vastaukset tunnetaan**. Voit myös simuloida käyttäjäkyselyitä ja verrata agentin vastauksia ihanteellisiin vastauksiin tai käyttää edellä kuvattuja automaattisia mittareita. 

Offline-arvioinnin keskeinen haaste on varmistaa, että testiaineisto on kattava ja pysyy ajantasaisena: agentti voi toimia hyvin kiinteässä testijoukossa mutta kohdata tuotannossa hyvin erilaisia kyselyitä. Testijoukkoja kannattaa siksi päivittää uusilla poikkeustapauksilla ja tosielämän tilanteita kuvaavilla esimerkeillä. Pienten ”savustestitapausten” ja laajempien arviointijoukkojen yhdistelmä on hyödyllinen: pienillä joukoilla voidaan tehdä nopeita tarkistuksia ja laajoilla arvioida suorituskykyä kattavammin.

### Verkkokäytön arviointi 

![Havainnoitavuusmittareiden yleiskatsaus](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tässä agenttia arvioidaan reaaliaikaisessa tosielämän ympäristössä eli sen varsinaisen tuotantokäytön aikana. Verkkokäytön arvioinnissa seurataan agentin suoriutumista todellisissa käyttäjätilanteissa ja analysoidaan tuloksia jatkuvasti. 

Voit esimerkiksi seurata onnistumisprosentteja, käyttäjätyytyväisyyspisteitä tai muita mittareita reaaliaikaisesta liikenteestä. Verkkokäytön arvioinnin etuna on, että se **paljastaa asioita, joita et ehkä osannut ennakoida testiympäristössä** – voit havaita mallin toiminnan ajautumista ajan mittaan (jos agentin tehokkuus heikkenee syötemallien muuttuessa) ja huomata odottamattomia kyselyitä tai tilanteita, joita testiaineistossa ei ollut. Näin saadaan todellinen kuva siitä, miten agentti toimii käytännössä. 

Verkkokäytön arviointiin kuuluu usein epäsuoran ja suoran käyttäjäpalautteen kerääminen, kuten edellä kuvattiin, sekä mahdollisesti varjotestien tai A/B-testien (suorittaminen siten, että agentin uusi versio toimii rinnakkain vanhan version kanssa vertailua varten). Haasteena on, että luotettavien tunnisteiden tai pisteiden saaminen reaaliaikaisista vuorovaikutustilanteista voi olla hankalaa: palautetta voidaan joutua arvioimaan käyttäjäpalautteen tai myöhempien mittareiden perusteella (esimerkiksi sen perusteella, napsauttiko käyttäjä tulosta). 

### Näiden kahden yhdistäminen

Verkkokäytön arviointi ja offline-arviointi eivät sulje toisiaan pois, vaan täydentävät toisiaan erinomaisesti. Verkkoseurannasta saadut havainnot (esimerkiksi uudenlaiset käyttäjäkyselyt, joiden kanssa agentti suoriutuu heikosti) voidaan hyödyntää offline-testiaineistojen täydentämiseen ja parantamiseen. Vastaavasti offline-testeissä hyvin suoriutuvat agentit voidaan ottaa käyttöön luottavaisin mielin ja niiden toimintaa voidaan seurata verkkokäytössä. 

Monet tiimit ottavatkin käyttöön seuraavan kehän: 

_arvioi offline-tilassa –> ota käyttöön –> seuraa verkkokäytössä –> kerää uusia epäonnistumistapauksia –> lisää ne offline-aineistoon –> kehitä agenttia –> toista_.

## Yleisiä ongelmia

Kun otat tekoälyagentteja käyttöön tuotannossa, voit kohdata erilaisia haasteita. Tässä on joitakin yleisiä ongelmia ja niiden mahdollisia ratkaisuja:

| **Ongelma**    | **Mahdollinen ratkaisu**   |
| ------------- | ------------------ |
| Tekoälyagentti ei suorita tehtäviä johdonmukaisesti | - Tarkenna tekoälyagentille annettua kehotetta ja ilmaise tavoitteet selkeästi.<br>- Selvitä, voisiko tehtävien jakaminen osatehtäviksi ja niiden käsitteleminen useilla agenteilla auttaa. |
| Tekoälyagentti jää jatkuvaan silmukkaan  | - Määritä selkeät lopetusehdot, jotta agentti tietää, milloin prosessi on pysäytettävä.<br>- Käytä päättelytehtäviin erikoistunutta suurempaa mallia monimutkaisiin tehtäviin, jotka vaativat päättelyä ja suunnittelua. |
| Tekoälyagentin työkalukutsut toimivat heikosti   | - Testaa ja validoi työkalun tulos agenttijärjestelmän ulkopuolella.<br>- Tarkenna määritettyjä parametreja, kehotteita ja työkalujen nimeämistä.  |
| Moniagenttijärjestelmä ei toimi johdonmukaisesti | - Tarkenna kullekin agentille annettuja kehotteita ja varmista, että ne ovat yksilöllisiä ja eroavat toisistaan.<br>- Rakenna hierarkkinen järjestelmä, jossa ”reititysagentti” eli ohjainagentti valitsee sopivan agentin. |

Monet näistä ongelmista voidaan tunnistaa tehokkaammin, kun havainnoitavuus on käytössä. Aiemmin käsitellyt jäljet ja mittarit auttavat paikantamaan tarkasti, missä agentin työnkulussa ongelmia ilmenee, mikä tehostaa huomattavasti virheenkorjausta ja optimointia.

## Kustannusten hallinta

Tässä on muutamia strategioita tekoälyagenttien tuotantokäytön kustannusten hallintaan:

**Pienempien mallien käyttö:** Pienet kielimallit (SLM:t) voivat toimia hyvin tietyissä agenttisovelluksissa ja vähentää kustannuksia merkittävästi. Kuten aiemmin mainittiin, arviointijärjestelmän rakentaminen suorituskyvyn määrittämiseksi ja vertaamiseksi suurempiin malleihin on paras tapa ymmärtää, miten hyvin SLM toimii käyttötapauksessasi. Harkitse SLM:ien käyttöä yksinkertaisempiin tehtäviin, kuten aikomusten luokitteluun tai parametrien poimintaan, ja jätä suuremmat mallit monimutkaiseen päättelyyn.

**Reititinmallin käyttö:** Samankaltainen strategia on käyttää erilaisia ja erikokoisia malleja. Voit käyttää LLM:ää,/SLM:ää tai palvelimetonta funktiota pyyntöjen reitittämiseen niiden monimutkaisuuden perusteella parhaiten sopiville malleille. Tämä auttaa myös vähentämään kustannuksia ja varmistamaan samalla suorituskyvyn oikeissa tehtävissä. Reititä esimerkiksi yksinkertaiset kyselyt pienemmille ja nopeammille malleille ja käytä kalliita suuria malleja vain monimutkaisiin päättelytehtäviin.

**Vastausten välimuistiin tallentaminen:** Yleisten pyyntöjen ja tehtävien tunnistaminen sekä vastausten tarjoaminen ennen niiden käsittelyä agenttijärjestelmässäsi on hyvä tapa vähentää samankaltaisten pyyntöjen määrää. Voit jopa toteuttaa työnkulun, jossa perustason tekoälymalleilla selvitetään, kuinka samankaltainen pyyntö on välimuistiin tallennettujen pyyntöjen kanssa. Tämä strategia voi vähentää merkittävästi usein kysyttyjen kysymysten tai yleisten työnkulkujen kustannuksia.

## Katsotaan, miten tämä toimii käytännössä

Suorittaaksesi [Foundryn arviointimuistikirjan](./code_samples/10-python-agent-framework.ipynb), suorita [kurssin määritys](../00-course-setup/README.md#verify-your-setup). Sen arvioija käyttää samaa mallin käyttöönottoa eikä vaadi ulkoista telemetriapalvelua.

Tämän osion [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb)näemme esimerkkejä siitä, miten voimme käyttää havainnointityökaluja agenttimme valvontaan ja arviointiin.


### Onko sinulla lisää kysymyksiä tuotantokäytössä olevista tekoälyagenteista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoajoille ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Valmiina julkaisuun?

Nyt tiedät, miten agenttia havainnoidaan jälkien, spanien ja mittareiden avulla sekä miten sitä arvioidaan offline- ja online-tilassa. Näitä ideoita kehitetään edelleen myöhemmillä oppitunneilla, muun muassa oppitunnilla 16, jossa käsitellään käyttöönottoa suuressa mittakaavassa. Jos haluat erillisen, päästä päähän etenevän kurssin, joka kokoaa tuotantokäytännöt yhteen agenttiin, tutustu seuraavaan:

**[Tekoälyagenttien rakentaminen alusta tuotantoon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on suunniteltu käytäväksi järjestyksessä yhden esimerkin avulla: **kehittäjien perehdytysagentti**. Kurssilla agentti viedään läpi koko elinkaaren:

- **Suunnittele**, ja **rakenna** Microsoft Agent Frameworkin avulla.
- **Arvioi** Microsoft Foundryssa soveltamalla tämän oppitunnin offline- ja online-arvioinnin ideoita.
- **Ota käyttöön** isännöitynä agenttina ja valmistele se tuotantokäyttöön: hallinta, muisti, MCP:n kautta käytettävä työkalupakki ja A2A.

Tällä kurssilla esitellään tuotantokäytön käsitteitä useilla oppitunneilla, kun taas Zero To Production kokoaa ne yhteen päästä päähän eteneväksi matkaksi yhden agentin kanssa.

## Edellinen oppitunti

[Metakognition suunnittelumalli](../09-metacognition/README.md)

## Seuraava oppitunti

[Agenttiprotokollat](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->