# Tekoälyagentit tuotannossa: havainnoitavuus ja arviointi

[![Tekoälyagentit tuotannossa](../../../translated_images/fi/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kun tekoälyagentit siirtyvät kokeellisista prototyypeistä todellisiin sovelluksiin, niiden toiminnan ymmärtäminen, suorituskyvyn seuraaminen ja tulosten järjestelmällinen arviointi ovat tärkeitä.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat ymmärtää seuraavat asiat:
- Agenttien havainnoitavuuden ja arvioinnin keskeiset käsitteet
- Tekniikoita agenttien suorituskyvyn, kustannusten ja tehokkuuden parantamiseen
- Mitä ja miten tekoälyagenttejasi arvioidaan järjestelmällisesti
- Miten kustannuksia hallitaan, kun tekoälyagentteja otetaan käyttöön tuotannossa
- Miten Microsoft Agent Frameworkilla rakennettuihin agentteihin lisätään instrumentointi

Tavoitteena on antaa sinulle tiedot, joiden avulla voit muuttaa ”mustan laatikon” agenttisi läpinäkyviksi, hallittaviksi ja luotettaviksi järjestelmiksi.

_**Huomautus:** On tärkeää ottaa käyttöön turvallisia ja luotettavia tekoälyagentteja. Tutustu myös oppituntiin [Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md)._

## Jäljet ja jaksot

Havainnoitavuustyökalut, kuten [Langfuse](https://langfuse.com/) tai [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), esittävät agenttien suoritukset yleensä jälkinä ja jaksoina.

- **Jälki** kuvaa agentin koko tehtävän alusta loppuun (kuten käyttäjän kyselyyn vastaamisen).
- **Jaksot** ovat jäljen yksittäisiä vaiheita (kuten kielimallin kutsuminen tai tietojen hakeminen).

![Jälkipuu Langfusessa](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ilman havainnoitavuutta tekoälyagentti voi tuntua ”mustalta laatikolta” – sen sisäinen tila ja päättely ovat hämärän peitossa, minkä vuoksi ongelmien diagnosointi tai suorituskyvyn optimointi on vaikeaa. Havainnoitavuuden ansiosta agenteista tulee ”lasilaatikoita”, jotka tarjoavat läpinäkyvyyttä. Se on välttämätöntä luottamuksen rakentamiseksi ja sen varmistamiseksi, että agentit toimivat tarkoitetulla tavalla.

## Miksi havainnoitavuus on tärkeää tuotantoympäristöissä

Tekoälyagenttien siirtäminen tuotantoympäristöihin tuo mukanaan uusia haasteita ja vaatimuksia. Havainnoitavuus ei ole enää ”kiva lisä” vaan kriittinen ominaisuus:

*   **Virheenkorjaus ja juurisyiden analysointi**: Kun agentti epäonnistuu tai tuottaa odottamattoman tuloksen, havainnoitavuustyökalut tarjoavat jäljet, joiden avulla virheen lähde voidaan paikantaa. Tämä on erityisen tärkeää monimutkaisissa agenteissa, joihin voi sisältyä useita LLM-kutsuja, työkalujen käyttöä ja ehdollista logiikkaa.
*   **Viiveen ja kustannusten hallinta**: Tekoälyagentit käyttävät usein LLM:iä ja muita ulkoisia rajapintoja, joista veloitetaan tokenien tai kutsujen määrän mukaan. Havainnoitavuus mahdollistaa näiden kutsujen tarkan seurannan ja auttaa tunnistamaan toiminnot, jotka ovat kohtuuttoman hitaita tai kalliita. Näin tiimit voivat optimoida kehotteita, valita tehokkaampia malleja tai suunnitella työnkulkuja uudelleen käyttökustannusten hallitsemiseksi ja hyvän käyttökokemuksen varmistamiseksi.
*   **Luottamus, turvallisuus ja vaatimustenmukaisuus**: Monissa sovelluksissa on tärkeää varmistaa, että agentit toimivat turvallisesti ja eettisesti. Havainnoitavuus tarjoaa tarkastusketjun agentin toimista ja päätöksistä. Sen avulla voidaan havaita ja lieventää esimerkiksi kehotteiden injektointiin, haitallisen sisällön tuottamiseen tai henkilötietojen (PII) virheelliseen käsittelyyn liittyviä ongelmia. Voit esimerkiksi tarkastella jälkiä ja selvittää, miksi agentti antoi tietyn vastauksen tai käytti tiettyä työkalua.
*   **Jatkuvan parantamisen syklit**: Havainnoitavuustiedot ovat iteratiivisen kehitysprosessin perusta. Seuraamalla agenttien toimintaa todellisessa maailmassa tiimit voivat tunnistaa parannuskohteita, kerätä tietoja mallien hienosäätöä varten ja varmistaa muutosten vaikutukset. Näin syntyy palautesykli, jossa tuotannon aikaiset havainnot verkkopohjaisesta arvioinnista ohjaavat offline-kokeiluja ja -parannuksia, mikä johtaa agenttien suorituskyvyn asteittaiseen paranemiseen.

## Seurattavat keskeiset mittarit

Agenttien toiminnan seuraamiseksi ja ymmärtämiseksi tulee seurata useita mittareita ja signaaleja. Vaikka käytettävät mittarit voivat vaihdella agentin tarkoituksen mukaan, jotkin niistä ovat yleisesti tärkeitä.

Tässä on joitakin yleisimpiä mittareita, joita havainnoitavuustyökalut seuraavat:

**Viive:** Kuinka nopeasti agentti vastaa? Pitkät odotusajat heikentävät käyttökokemusta. Tehtävien ja yksittäisten vaiheiden viiveitä kannattaa mitata jäljittämällä agentin suorituksia. Jos agentilta kuluu esimerkiksi 20 sekuntia kaikkiin mallikutsuihin, sitä voidaan nopeuttaa käyttämällä nopeampaa mallia tai suorittamalla mallikutsut rinnakkain.

**Kustannukset:** Paljonko yksi agentin suoritus maksaa? Tekoälyagentit käyttävät LLM-kutsuja, joista veloitetaan tokenien määrän mukaan, tai ulkoisia rajapintoja. Toistuva työkalujen käyttö tai useat kehotteet voivat kasvattaa kustannuksia nopeasti. Jos agentti esimerkiksi kutsuu LLM:ää viisi kertaa laadun vain vähäistä parantamista varten, on arvioitava, ovatko kustannukset perusteltuja vai voiko kutsujen määrää vähentää tai käyttää edullisempaa mallia. Reaaliaikainen seuranta voi myös auttaa tunnistamaan odottamattomia piikkejä (esim. virheitä, jotka aiheuttavat liiallisia API-kutsusilmukoita).

**Pyyntövirheet:** Kuinka monessa pyynnössä agentti epäonnistui? Näihin voivat kuulua API-virheet tai epäonnistuneet työkalukutsut. Voit parantaa agentin kykyä sietää näitä tuotannossa ottamalla käyttöön vararatkaisuja tai uudelleenyrityksiä. Esimerkiksi jos LLM-palveluntarjoaja A ei ole käytettävissä, vaihdat varalla olevaan LLM-palveluntarjoajaan B.

**Käyttäjien palaute:** Suorien käyttäjäarvioiden kerääminen tarjoaa arvokkaita havaintoja. Palaute voi sisältää nimenomaisia arvioita (👍peukku ylös/👎alas, ⭐1–5 tähteä) tai tekstimuotoisia kommentteja. Jatkuvan kielteisen palautteen tulisi herättää huomiosi, sillä se on merkki siitä, ettei agentti toimi odotetusti.

**Käyttäjien epäsuora palaute:** Käyttäjien toiminta antaa epäsuoraa palautetta myös ilman nimenomaisia arvioita. Tähän voivat kuulua kysymyksen välitön muotoileminen uudelleen, toistuvat kyselyt tai uudelleenyrityspainikkeen napsauttaminen. Jos esimerkiksi huomaat käyttäjien kysyvän samaa kysymystä toistuvasti, se on merkki siitä, ettei agentti toimi odotetusti.

**Tarkkuus:** Kuinka usein agentti tuottaa oikeita tai toivottuja tuloksia? Tarkkuuden määritelmät vaihtelevat (esim. ongelmanratkaisun oikeellisuus, tiedonhaun tarkkuus tai käyttäjätyytyväisyys). Ensimmäiseksi on määriteltävä, miltä onnistuminen näyttää agenttisi kohdalla. Tarkkuutta voi seurata automaattisilla tarkistuksilla, arviointipisteillä tai tehtävän suorittamista kuvaavilla merkinnöillä. Jäljet voi esimerkiksi merkitä ”onnistuneiksi” tai ”epäonnistuneiksi”.

**Automaattisen arvioinnin mittarit:** Voit myös määrittää automaattisia arviointeja. Voit esimerkiksi käyttää LLM:ää pisteyttämään agentin tuloksen ja arvioimaan, onko se hyödyllinen, tarkka vai ei. Saatavilla on myös useita avoimen lähdekoodin kirjastoja, joiden avulla voi pisteyttää agentin eri ominaisuuksia. Esimerkiksi [RAGAS](https://docs.ragas.io/) RAG-agenteille tai [LLM Guard](https://github.com/protectai/llm-guard) haitallisen kielen tai kehotteiden injektoinnin havaitsemiseen.

Käytännössä näiden mittareiden yhdistelmä antaa kattavimman kuvan tekoälyagentin tilasta. Tässä luvussa olevassa [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb) näytämme, miltä nämä mittarit näyttävät todellisissa esimerkeissä, mutta ensin perehdymme tyypilliseen arviointityönkulkuun.

## Lisää agenttiisi instrumentointi

Jäljitystietojen keräämiseksi koodiin on lisättävä instrumentointi. Tavoitteena on instrumentoinnin avulla saada agenttikoodi tuottamaan jälkiä ja mittareita, jotka havainnoitavuusalusta voi tallentaa, käsitellä ja visualisoida.

**OpenTelemetry (OTel):** [OpenTelemetrystä](https://opentelemetry.io/) on tullut alan standardi LLM-havainnoitavuudelle. Se tarjoaa joukon rajapintoja, SDK:ita ja työkaluja telemetriatietojen tuottamiseen, keräämiseen ja viemiseen.

On olemassa monia instrumentointikirjastoja, jotka käärivät olemassa olevia agenttikehyksiä ja helpottavat OpenTelemetry-jaksojen viemistä havainnoitavuustyökaluun. Microsoft Agent Framework sisältää natiivin OpenTelemetry-integraation. Alla on esimerkki MAF-agentin instrumentoinnista:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Tämän luvun [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb) näytetään, miten MAF-agenttiin lisätään instrumentointi.

**Jaksojen luominen manuaalisesti:** Vaikka instrumentointikirjastot tarjoavat hyvän lähtökohdan, joskus tarvitaan tarkempia tai mukautettuja tietoja. Voit luoda jaksoja manuaalisesti mukautetun sovelluslogiikan lisäämiseksi. Vielä tärkeämpää on, että niillä voi rikastaa automaattisesti tai manuaalisesti luotuja jaksoja mukautetuilla määritteillä (joita kutsutaan myös tunnisteiksi tai metatiedoiksi). Määritteisiin voi sisältyä liiketoimintakohtaisia tietoja, välivaiheen laskutoimituksia tai virheenkorjauksessa tai analysoinnissa hyödyllistä kontekstia, kuten `user_id`, `session_id` tai `model_version`.

Esimerkki jälkien ja jaksojen manuaalisesta luomisesta [Langfuse Python SDK:lla](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentin arviointi

Havainnoitavuus antaa meille mittareita, mutta arvioinnissa analysoidaan näitä tietoja (ja suoritetaan testejä), jotta voidaan selvittää, miten hyvin tekoälyagentti toimii ja miten sitä voidaan parantaa. Toisin sanoen, kun sinulla on jäljet ja mittarit, miten käytät niitä agentin arvioimiseen ja päätösten tekemiseen?

Säännöllinen arviointi on tärkeää, koska tekoälyagentit eivät usein ole deterministisiä ja ne voivat muuttua (päivitysten tai mallin toiminnan muuttumisen myötä) – ilman arviointia et tietäisi, hoitaako ”älykäs agenttisi” tehtävänsä hyvin vai onko sen suorituskyky heikentynyt.

Tekoälyagenttien arvioinnit jaetaan kahteen luokkaan: **online-arviointiin** ja **offline-arviointiin**. Molemmat ovat hyödyllisiä ja täydentävät toisiaan. Aloitamme yleensä offline-arvioinnilla, sillä se on vähimmäisvaatimus ennen minkä tahansa agentin käyttöönottoa.

### Offline-arviointi

![Tietojoukon kohteet Langfusessa](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Tässä agenttia arvioidaan hallitussa ympäristössä, tavallisesti testitietojoukkojen eikä todellisten käyttäjäkyselyjen avulla. Käytössä on kuratoituja tietojoukkoja, joiden odotetut tulokset tai oikeanlainen toiminta tunnetaan, ja agentti suoritetaan niiden avulla.

Jos olet esimerkiksi rakentanut matemaattisia sanallisia tehtäviä ratkaisevan agentin, sinulla voi olla [testitietojoukko](https://huggingface.co/datasets/openai/gsm8k), joka sisältää 100 tehtävää ja niiden tunnetut vastaukset. Offline-arviointi tehdään usein kehityksen aikana (ja se voi olla osa CI/CD-putkia), jotta voidaan tarkistaa parannukset tai havaita suorituskyvyn heikkeneminen. Sen etuna on, että se on **toistettavissa ja mahdollistaa selkeiden tarkkuusmittareiden saamisen, koska käytössä ovat oikeat vastaukset**. Voit myös simuloida käyttäjäkyselyitä ja verrata agentin vastauksia ihannevastauksiin tai käyttää edellä kuvattuja automaattisia mittareita.

Offline-arvioinnin keskeinen haaste on varmistaa, että testitietojoukko on kattava ja pysyy ajankohtaisena – agentti voi toimia hyvin kiinteässä testijoukossa mutta kohdata tuotannossa hyvin erilaisia kyselyitä. Siksi testijoukkoja tulee päivittää uusilla reunatapauksilla ja todellisia tilanteita vastaavilla esimerkeillä​. Pienten ”savustestitapausten” ja suurempien arviointijoukkojen yhdistelmä on hyödyllinen: pienet joukot nopeisiin tarkistuksiin ja suuremmat laajempien suorituskykymittareiden saamiseen​.

### Online-arviointi

![Havainnoitavuuden mittareiden yleiskatsaus](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tällä tarkoitetaan agentin arviointia todellisessa käyttöympäristössä eli tuotannon aikaisen käytön aikana. Online-arvioinnissa seurataan agentin suorituskykyä todellisissa käyttäjävuorovaikutuksissa ja analysoidaan tuloksia jatkuvasti.

Voit esimerkiksi seurata onnistumisprosentteja, käyttäjätyytyväisyyspisteitä tai muita mittareita todellisessa liikenteessä. Online-arvioinnin etuna on, että se **tuo esiin asioita, joita et ehkä osannut ennakoida testiympäristössä** – voit havaita mallin toiminnan muutoksia ajan myötä (jos agentin tehokkuus heikkenee syötemallien muuttuessa) ja tunnistaa odottamattomia kyselyitä tai tilanteita, joita ei ollut testitiedoissa​. Se antaa todellisen kuvan siitä, miten agentti toimii käytännössä.

Online-arvioinnissa kerätään usein edellä käsiteltyä epäsuoraa ja suoraa käyttäjäpalautetta, ja siinä voidaan myös suorittaa varjotestejä tai A/B-testejä (joissa agentin uusi versio suoritetaan vanhan rinnalla vertailua varten). Haasteena on, että todellisten käyttäjävuorovaikutusten luotettavien merkintöjen tai pisteytysten saaminen voi olla hankalaa – apuna voidaan käyttää käyttäjäpalautetta tai jatkomittareita (kuten sitä, napsauttiko käyttäjä tulosta).

### Näiden yhdistäminen

Online- ja offline-arvioinnit eivät sulje toisiaan pois, vaan täydentävät toisiaan erinomaisesti. Online-seurannasta saadut havainnot (esim. uudenlaiset käyttäjäkyselyt, joiden kanssa agentti suoriutuu huonosti) voivat auttaa täydentämään ja parantamaan offline-testitietojoukkoja. Kääntäen offline-testeissä hyvin suoriutuvat agentit voidaan ottaa käyttöön luottavaisemmin ja niitä voidaan seurata online-ympäristössä.

Monet tiimit käyttävätkin seuraavaa sykliä:

_arvioi offline-tilassa -> ota käyttöön -> seuraa online-tilassa -> kerää uusia virhetapauksia -> lisää ne offline-tietojoukkoon -> kehitä agenttia -> toista_.

## Yleisiä ongelmia

Kun otat tekoälyagentteja käyttöön tuotannossa, voit kohdata erilaisia haasteita. Tässä on joitakin yleisiä ongelmia ja niiden mahdollisia ratkaisuja:

| **Ongelma**    | **Mahdollinen ratkaisu**   |
| ------------- | ------------------ |
| Tekoälyagentti ei suorita tehtäviä johdonmukaisesti | - Tarkenna tekoälyagentille annettua kehotetta; ilmaise tavoitteet selkeästi.<br>- Selvitä, auttaisiko tehtävien jakaminen alitehtäviksi ja niiden käsittely useilla agenteilla. |
| Tekoälyagentti joutuu jatkuvaan silmukkaan  | - Varmista, että agentilla on selkeät päättymisehdot, jotta se tietää, milloin prosessi lopetetaan.<br>- Käytä monimutkaisissa päättelyä ja suunnittelua vaativissa tehtävissä suurempaa mallia, joka on erikoistunut päättelytehtäviin. |
| Tekoälyagentin työkalukutsut eivät toimi hyvin   | - Testaa ja validoi työkalun tulos agenttijärjestelmän ulkopuolella.<br>- Tarkenna työkalujen määriteltyjä parametreja, kehotteita ja nimiä.  |
| Moniagenttijärjestelmä ei toimi johdonmukaisesti | - Tarkenna kullekin agentille annettuja kehotteita, jotta ne ovat täsmällisiä ja erottuvat toisistaan.<br>- Rakenna hierarkkinen järjestelmä, jossa ”reititysagentti” tai ohjainagentti määrittää, mikä agentti on oikea. |

Monet näistä ongelmista voidaan tunnistaa tehokkaammin, kun havainnoitavuus on käytössä. Aiemmin käsitellyt jäljet ja mittarit auttavat paikantamaan tarkasti, missä kohtaa agentin työnkulkua ongelmia ilmenee, mikä tehostaa huomattavasti virheenkorjausta ja optimointia.

## Kustannusten hallinta

Tässä on joitakin strategioita tekoälyagenttien tuotantoon käyttöönoton kustannusten hallintaan:

**Pienempien mallien käyttö:** Pienet kielimallit (SLM) voivat toimia hyvin tietyissä agenttisissa käyttötapauksissa ja pienentää kustannuksia merkittävästi. Kuten aiemmin mainittiin, arviointijärjestelmän rakentaminen suorituskyvyn määrittämiseksi ja vertaamiseksi suurempiin malleihin on paras tapa selvittää, miten hyvin SLM toimii käyttötapauksessasi. Harkitse SLM-mallien käyttöä yksinkertaisemmissa tehtävissä, kuten aikomusten luokittelussa tai parametrien poiminnassa, ja varaa suuremmat mallit monimutkaiseen päättelyyn.

**Reititinmallin käyttö:** Samankaltainen strategia on käyttää erilaisia malleja ja erikokoisia malleja. Voit käyttää LLM- tai SLM-mallia tai palvelimetonta funktiota pyyntöjen reitittämiseen niiden monimutkaisuuden perusteella parhaiten sopiville malleille. Tämä auttaa myös pienentämään kustannuksia ja varmistamaan samalla suorituskyvyn oikeissa tehtävissä. Reititä esimerkiksi yksinkertaiset kyselyt pienempiin ja nopeampiin malleihin ja käytä kalliita suuria malleja vain monimutkaisiin päättelytehtäviin.

**Vastausten välimuistiin tallentaminen:** Yleisten pyyntöjen ja tehtävien tunnistaminen ja niihin vastaaminen ennen kuin ne kulkevat agenttisen järjestelmäsi läpi on hyvä tapa vähentää samankaltaisten pyyntöjen määrää. Voit jopa toteuttaa työnkulun, jossa perusluonteisempien tekoälymallien avulla tunnistetaan, kuinka samankaltainen pyyntö on välimuistiin tallennettujen pyyntöjesi kanssa. Tämä strategia voi pienentää kustannuksia merkittävästi usein kysyttyjen kysymysten tai yleisten työnkulkujen kohdalla.

## Katsotaan, miten tämä toimii käytännössä

Suorita [Foundryn arviointimuistikirja](./code_samples/10-python-agent-framework.ipynb) suorittamalla [kurssin määritys](../00-course-setup/README.md#verify-your-setup). Sen arvioija käyttää samaa mallin käyttöönottoa eikä vaadi ulkoista telemetriapalvelua.

Tässä osiossa olevassa [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb) näemme esimerkkejä siitä, miten voimme käyttää havainnointityökaluja agenttimme valvontaan ja arviointiin.


### Onko sinulla lisää kysymyksiä tuotantokäytössä olevista tekoälyagenteista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tutustuaksesi muihin oppijoihin, osallistuaksesi päivystystunneille ja saadaksesi vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Edellinen oppitunti

[Metakognition suunnittelumalli](../09-metacognition/README.md)

## Seuraava oppitunti

[Agenttiset protokollat](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->