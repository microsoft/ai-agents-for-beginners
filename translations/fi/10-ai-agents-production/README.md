# Tekoälyagentit tuotannossa: havainnoitavuus ja arviointi

[![Tekoälyagentit tuotannossa](../../../translated_images/fi/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Kun tekoälyagentit siirtyvät kokeellisista prototyypeistä todellisiin sovelluksiin, niiden toiminnan ymmärtämisestä, suorituskyvyn seuraamisesta ja tulosten järjestelmällisestä arvioinnista tulee tärkeää.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat/ymmärtää:
- Agenttien havainnoitavuuden ja arvioinnin keskeiset käsitteet
- Tekniikoita agenttien suorituskyvyn, kustannusten ja tehokkuuden parantamiseen
- Mitä tekoälyagenteissa tulee arvioida ja miten arviointi tehdään järjestelmällisesti
- Miten kustannuksia hallitaan tekoälyagentteja tuotantoon vietäessä
- Miten Microsoft Agent Frameworkilla rakennettuja agentteja instrumentoinaan

Tavoitteena on antaa sinulle tiedot, joiden avulla voit muuttaa ”mustan laatikon” agentit läpinäkyviksi, hallittaviksi ja luotettaviksi järjestelmiksi.

_**Huomautus:** On tärkeää ottaa käyttöön turvallisia ja luotettavia tekoälyagentteja. Tutustu myös oppituntiin [Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md) .._

## Jäljitykset ja jaksot

Havainnoitavuustyökalut, kuten [Langfuse](https://langfuse.com/) tai [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) esittävät agenttien suoritukset yleensä jäljityksinä ja jaksoina.

- **Jäljitys** kuvaa agentin koko tehtävän alusta loppuun (esimerkiksi käyttäjän kyselyyn vastaamisen).
- **Jaksot** ovat jäljityksen yksittäisiä vaiheita (kuten kielimallin kutsuminen tai tietojen hakeminen).

![Jäljityspuu Langfusessa](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ilman havainnoitavuutta tekoälyagentti voi tuntua ”mustalta laatikolta” – sen sisäinen tila ja päättely ovat läpinäkymättömiä, jolloin ongelmien diagnosointi ja suorituskyvyn optimointi on vaikeaa. Havainnoitavuuden ansiosta agenteista tulee ”lasilaatikoita”, jotka tarjoavat läpinäkyvyyttä. Se on olennaista luottamuksen rakentamiseksi ja sen varmistamiseksi, että agentit toimivat odotetulla tavalla. 

## Miksi havainnoitavuudella on merkitystä tuotantoympäristöissä

Tekoälyagenttien siirtäminen tuotantoympäristöihin tuo mukanaan uusia haasteita ja vaatimuksia. Havainnoitavuus ei ole enää ”kiva lisä”, vaan kriittinen ominaisuus:

*   **Virheiden jäljitys ja juurisyiden analysointi**: Kun agentti epäonnistuu tai tuottaa odottamattoman tuloksen, havainnoitavuustyökalut tarjoavat jäljitystietoja, joiden avulla virheen lähde voidaan paikantaa. Tämä on erityisen tärkeää monimutkaisissa agenteissa, joissa voi olla useita LLM-kutsuja, työkalujen käyttöä ja ehdollista logiikkaa.
*   **Viiveen ja kustannusten hallinta**: Tekoälyagentit käyttävät usein LLM-malleja ja muita ulkoisia rajapintoja, joiden käytöstä laskutetaan tokenien tai kutsujen määrän mukaan. Havainnoitavuuden avulla näitä kutsuja voidaan seurata tarkasti, mikä auttaa tunnistamaan kohtuuttoman hitaita tai kalliita toimintoja. Näin tiimit voivat optimoida kehotteita, valita tehokkaampia malleja tai suunnitella työnkulkuja uudelleen toimintakustannusten hallitsemiseksi ja hyvän käyttökokemuksen varmistamiseksi.
*   **Luottamus, turvallisuus ja vaatimustenmukaisuus**: Monissa sovelluksissa on tärkeää varmistaa, että agentit toimivat turvallisesti ja eettisesti. Havainnoitavuus tarjoaa tarkastusketjun agentin toimista ja päätöksistä. Sen avulla voidaan havaita ja ehkäistä ongelmia, kuten kehotteiden injektointia, haitallisen sisällön tuottamista tai henkilötietojen virheellistä käsittelyä (PII). Voit esimerkiksi tarkastella jäljityksiä ja selvittää, miksi agentti antoi tietyn vastauksen tai käytti tiettyä työkalua.
*   **Jatkuvan parantamisen palautesilmukat**: Havainnoitavuustiedot ovat iteratiivisen kehitysprosessin perusta. Seuraamalla agenttien toimintaa todellisessa käytössä tiimit voivat tunnistaa parannuskohteita, kerätä tietoa mallien hienosäätöä varten ja arvioida muutosten vaikutuksia. Näin muodostuu palautesilmukka, jossa verkkokäytön arvioinnista saadut tuotantoympäristön havainnot ohjaavat offline-kokeiluja ja hienosäätöä, mikä parantaa agenttien suorituskykyä vähitellen.

## Seurattavat keskeiset mittarit

Agentin toiminnan seuraamiseksi ja ymmärtämiseksi tulee seurata erilaisia mittareita ja signaaleja. Vaikka tietyt mittarit voivat vaihdella agentin käyttötarkoituksen mukaan, jotkin niistä ovat yleisesti tärkeitä.

Tässä on joitakin yleisimpiä havainnoitavuustyökalujen seuraamia mittareita:

**Viive:** Kuinka nopeasti agentti vastaa? Pitkät odotusajat heikentävät käyttökokemusta. Mittaa tehtävien ja yksittäisten vaiheiden viivettä jäljittämällä agentin suorituksia. Esimerkiksi agenttia, jonka kaikki mallikutsut kestävät yhteensä 20 sekuntia, voidaan nopeuttaa käyttämällä nopeampaa mallia tai suorittamalla mallikutsut rinnakkain.

**Kustannukset:** Paljonko yksi agentin suoritus maksaa? Tekoälyagentit käyttävät LLM-kutsuja, joista laskutetaan tokenien määrän mukaan, tai ulkoisia rajapintoja. Toistuva työkalujen käyttö tai useat kehotteet voivat kasvattaa kustannuksia nopeasti. Jos agentti esimerkiksi kutsuu LLM-mallia viisi kertaa vain vähäisen laatuhyödyn vuoksi, on arvioitava, ovatko kustannukset perusteltuja vai voisiko kutsujen määrää vähentää tai käyttää edullisempaa mallia. Reaaliaikainen seuranta voi auttaa havaitsemaan myös odottamattomat kustannuspiikit (esim. virheet, jotka aiheuttavat liiallisia rajapintakutsusilmukoita).

**Pyyntövirheet:** Kuinka monta pyyntöä agentti epäonnistui käsittelemään? Näihin voivat sisältyä rajapintavirheet tai epäonnistuneet työkalukutsut. Voit parantaa agentin toimintavarmuutta tuotannossa ottamalla käyttöön vararatkaisuja tai uudelleenyrityksiä. Jos esimerkiksi LLM-palveluntarjoaja A ei ole käytettävissä, voit vaihtaa varalla olevaan LLM-palveluntarjoajaan B.

**Käyttäjäpalaute:** Suorat käyttäjäarviot tarjoavat arvokasta tietoa. Niihin voi sisältyä nimenomaisia arvioita (👍 peukku ylös/👎 peukku alas, ⭐ 1–5 tähteä) tai tekstimuotoisia kommentteja. Jatkuva kielteinen palaute on syytä ottaa vakavasti, sillä se voi kertoa siitä, ettei agentti toimi odotetusti. 

**Epäsuora käyttäjäpalaute:** Käyttäjien toiminta antaa epäsuoraa palautetta silloinkin, kun he eivät anna nimenomaisia arvioita. Tähän voi kuulua kysymyksen välitön muotoileminen uudelleen, saman kysymyksen esittäminen toistuvasti tai uudelleenyrityspainikkeen napsauttaminen. Jos esimerkiksi huomaat käyttäjien kysyvän toistuvasti samaa kysymystä, se voi kertoa siitä, ettei agentti toimi odotetusti.

**Tarkkuus:** Kuinka usein agentti tuottaa oikeita tai toivottuja tuloksia? Tarkkuuden määritelmät vaihtelevat (esim. ongelmanratkaisun oikeellisuus, tiedonhaun tarkkuus tai käyttäjätyytyväisyys). Ensimmäiseksi on määriteltävä, miltä onnistuminen näyttää kyseisen agentin kohdalla. Tarkkuutta voi seurata automaattisilla tarkistuksilla, arviointipisteillä tai tehtävän suorittamista kuvaavilla tunnisteilla. Jäljitykset voidaan esimerkiksi merkitä ”onnistuneiksi” tai ”epäonnistuneiksi”. 

**Automaattiset arviointimittarit:** Voit myös ottaa käyttöön automaattisia arviointeja. Voit esimerkiksi käyttää LLM-mallia agentin tuloksen pisteyttämiseen ja arvioida, onko se hyödyllinen, tarkka tai jotakin muuta. Saatavilla on myös useita avoimen lähdekoodin kirjastoja, joiden avulla voi pisteyttää agentin eri ominaisuuksia. Esimerkiksi [RAGAS](https://docs.ragas.io/) RAG-agenteille tai [LLM Guard](https://github.com/protectai/llm-guard) haitallisen kielen tai kehotteiden injektoinnin havaitsemiseen. 

Käytännössä näiden mittareiden yhdistelmä antaa parhaan kuvan tekoälyagentin tilasta. Tässä luvussa [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb)näytämme, miltä nämä mittarit näyttävät käytännön esimerkeissä. Ensin kuitenkin perehdymme tyypilliseen arviointityönkulkuun.

## Instrumentoi agenttisi

Jäljitystietojen keräämistä varten koodisi on instrumentoitava. Tavoitteena on instrumentointi, joka tuottaa jäljityksiä ja mittareita havainnoitavuusalustalla kerättäväksi, käsiteltäväksi ja visualisoitavaksi.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) on vakiinnuttanut asemansa LLM-havainnoitavuuden alan standardina. Se tarjoaa rajapintoja, SDK:ita ja työkaluja telemetriatietojen tuottamiseen, keräämiseen ja viemiseen. 

Saatavilla on monia instrumentointikirjastoja, jotka kääritään olemassa olevien agenttikehysten ympärille ja joiden avulla OpenTelemetry-jaksot on helppo viedä havainnoitavuustyökaluun. Microsoft Agent Framework sisältää natiivin OpenTelemetry-integraation. Alla on esimerkki MAF-agentin instrumentoinnista:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Tämän luvun [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb) näytetään, miten MAF-agentti instrumentoidaan.

**Jaksojen luominen manuaalisesti:** Vaikka instrumentointikirjastot tarjoavat hyvän perustan, joskus tarvitaan yksityiskohtaisempia tai mukautettuja tietoja. Voit luoda jaksoja manuaalisesti ja lisätä niihin mukautettua sovelluslogiikkaa. Vielä tärkeämpää on, että niiden avulla automaattisesti tai manuaalisesti luotuja jaksoja voidaan täydentää mukautetuilla määritteillä (joita kutsutaan myös tunnisteiksi tai metatiedoiksi). Nämä määritteet voivat sisältää liiketoimintakohtaisia tietoja, välivaiheen laskelmia tai muuta virheenkorjauksessa tai analysoinnissa hyödyllistä kontekstia, kuten `user_id`, `session_id`, tai `model_version`.

Esimerkki jäljitysten ja jaksojen luomisesta manuaalisesti [Langfuse Python SDK:lla](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentin arviointi

Havainnoitavuus tuottaa mittareita, mutta arviointi tarkoittaa näiden tietojen analysointia (ja testien tekemistä) sen selvittämiseksi, kuinka hyvin tekoälyagentti toimii ja miten sitä voidaan parantaa. Toisin sanoen: kun jäljitykset ja mittarit ovat käytettävissäsi, miten hyödynnät niitä agentin arvioimiseen ja päätöksentekoon? 

Säännöllinen arviointi on tärkeää, koska tekoälyagentit ovat usein epädeterministisiä ja voivat muuttua (päivitysten tai mallin toiminnan muuttumisen vuoksi) – ilman arviointia et tietäisi, tekeekö ”älykäs agenttisi” todella työnsä hyvin vai onko sen suorituskyky heikentynyt.

Tekoälyagenttien arvioinnit jakautuvat kahteen luokkaan: **verkkokäytön arviointi** ja **offline-arviointi**. Molemmat ovat hyödyllisiä ja täydentävät toisiaan. Aloitamme yleensä offline-arvioinnilla, sillä se on vähimmäisvaatimus ennen minkään agentin käyttöönottoa.

### Offline-arviointi

![Tietojoukon alkiot Langfusessa](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Tässä agenttia arvioidaan hallituissa olosuhteissa, yleensä testitietojoukkojen avulla eikä käyttäjien todellisilla kyselyillä. Käytössä on kuratoituja tietojoukkoja, joiden odotettu tulos tai oikea toimintatapa tunnetaan. Agentti suoritetaan näillä aineistoilla. 

Jos olet esimerkiksi rakentanut matematiikan sanallisia tehtäviä ratkaisevan agentin, sinulla voisi olla [testitietojoukko](https://huggingface.co/datasets/openai/gsm8k) jossa on 100 tehtävää ja niiden tunnetut vastaukset. Offline-arviointi tehdään usein kehityksen aikana (ja se voi olla osa CI-/CD-putkia) parannusten tarkistamiseksi tai regressioiden ehkäisemiseksi. Sen etuna on, että se on **toistettavissa ja tarkkuusmittarit ovat selkeitä, koska oikeat vastaukset tunnetaan**. Voit myös simuloida käyttäjien kyselyitä ja verrata agentin vastauksia ihanteellisiin vastauksiin tai käyttää edellä kuvattuja automaattisia mittareita. 

Offline-arvioinnin keskeinen haaste on varmistaa, että testitietojoukko on kattava ja pysyy ajantasaisena. Agentti voi toimia hyvin kiinteällä testiaineistolla mutta kohdata tuotannossa hyvin erilaisia kyselyitä. Siksi testijoukkoja tulee päivittää lisäämällä niihin uusia erikoistapauksia ja todellisia tilanteita kuvaavia esimerkkejä. Pienistä savutestitapauksista ja suuremmista arviointijoukoista koostuva yhdistelmä on hyödyllinen: pienillä joukoilla voidaan tehdä nopeita tarkistuksia ja suuremmilla arvioida suorituskykyä kattavammin.

### Verkkokäytön arviointi 

![Havainnoitavuusmittareiden yleiskatsaus](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Tällä tarkoitetaan agentin arviointia todellisessa ympäristössä eli sen käytön aikana tuotannossa. Verkkokäytön arviointi sisältää agentin suoriutumisen seuraamisen todellisissa käyttäjätilanteissa ja tulosten jatkuvan analysoinnin. 

Voit esimerkiksi seurata onnistumisprosentteja, käyttäjätyytyväisyyttä tai muita mittareita todellisessa liikenteessä. Verkkokäytön arvioinnin etuna on, että se **paljastaa asioita, joita et ehkä osannut ennakoida testiympäristössä** – voit havaita mallin toiminnan muuttumisen ajan mittaan (jos agentin tehokkuus heikkenee syötemallien muuttuessa) ja tunnistaa odottamattomia kyselyitä tai tilanteita, joita ei ollut testiaineistossa. Näin saadaan todellinen kuva siitä, miten agentti toimii käytännössä. 

Verkkokäytön arviointiin kuuluu usein edellä käsitellyn epäsuoran ja suoran käyttäjäpalautteen kerääminen sekä mahdollisesti varjotestien tai A/B-testien (suorittaminen, jolloin agentin uutta versiota käytetään rinnakkain vanhan version kanssa vertailua varten). Haasteena on, että luotettavien luokitusten tai pisteytysten saaminen todellisista käyttäjätilanteista voi olla hankalaa – palautetta voidaan joutua keräämään käyttäjiltä tai hyödyntämään jatkovaiheen mittareita (kuten sitä, napsauttiko käyttäjä tulosta). 

### Näiden yhdistäminen

Verkkokäytön ja offline-arviointi eivät sulje toisiaan pois, vaan täydentävät vahvasti toisiaan. Verkkoseurannasta saadut havainnot (esim. uudenlaiset käyttäjäkyselyt, joiden käsittelyssä agentti toimii heikosti) voidaan hyödyntää offline-testiaineistojen täydentämiseen ja parantamiseen. Vastaavasti offline-testeissä hyvin toimivat agentit voidaan ottaa käyttöön ja niiden toimintaa seurata verkossa luottavaisemmin. 

Monet tiimit noudattavatkin tällaista kehää: 

_arvioi offline-ympäristössä –> ota käyttöön –> seuraa verkossa –> kerää uusia epäonnistumistapauksia –> lisää ne offline-aineistoon –> hienosäädä agenttia –> toista_.

## Yleisiä ongelmia

Tekoälyagenttien käyttöönotossa tuotantoympäristössä voi ilmetä erilaisia haasteita. Tässä on joitakin yleisiä ongelmia ja mahdollisia ratkaisuja:

| **Ongelma**    | **Mahdollinen ratkaisu**   |
| ------------- | ------------------ |
| Tekoälyagentti ei suorita tehtäviä johdonmukaisesti | - Tarkenna tekoälyagentille annettua kehotetta ja määritä tavoitteet selkeästi.<br>- Selvitä, voisiko tehtävien jakaminen osatehtäviin ja niiden käsittely useilla agenteilla auttaa. |
| Tekoälyagentti joutuu jatkuvaan silmukkaan  | - Määritä selkeät päättymisehdot, jotta agentti tietää, milloin prosessi on lopetettava.<br>- Käytä päättelyä ja suunnittelua vaativiin monimutkaisiin tehtäviin suurempaa mallia, joka on erikoistunut päättelytehtäviin. |
| Tekoälyagentin työkalukutsut eivät toimi hyvin   | - Testaa ja validoi työkalun tulos agenttijärjestelmän ulkopuolella.<br>- Tarkenna määriteltyjä parametreja, kehotteita ja työkalujen nimiä.  |
| Multi-Agent-järjestelmä ei toimi johdonmukaisesti | - Tarkenna kullekin agentille annettuja kehotteita ja varmista, että ne ovat täsmällisiä ja eroavat toisistaan.<br>- Rakenna hierarkkinen järjestelmä, jossa ”reitittävä” agentti tai ohjain määrittää, mikä agentti on tehtävään sopiva. |

Monet näistä ongelmista voidaan tunnistaa tehokkaammin, kun havainnoitavuus on käytössä. Aiemmin käsiteltyjen jäljitysten ja mittareiden avulla voidaan paikantaa täsmälleen, missä agentin työnkulussa ongelmia ilmenee, mikä tehostaa huomattavasti virheenkorjausta ja optimointia.

## Kustannusten hallinta

Tässä on joitakin strategioita tekoälyagenttien tuotantoon viennin kustannusten hallintaan:

**Pienempien mallien käyttö:** Pienet kielimallit (SLM:t) voivat toimia hyvin tietyissä agenttipohjaisissa käyttötapauksissa ja vähentää kustannuksia merkittävästi. Kuten aiemmin mainittiin, arviointijärjestelmän rakentaminen suorituskyvyn määrittämiseksi ja vertaamiseksi suurempiin malleihin on paras tapa selvittää, miten hyvin SLM toimii käyttötapauksessasi. Harkitse SLM:ien käyttöä yksinkertaisempiin tehtäviin, kuten tarkoituksen luokitteluun tai parametrien poimintaan, ja varaa suuremmat mallit monimutkaiseen päättelyyn.

**Reititinmallin käyttö:** Samankaltainen strategia on käyttää erilaisia malleja ja kokoja. Voit käyttää LLM:ää,/SLM:ää tai palvelimetonta funktiota pyyntöjen reitittämiseen niiden monimutkaisuuden perusteella parhaiten sopiville malleille. Tämä auttaa myös vähentämään kustannuksia ja varmistamaan samalla suorituskyvyn oikeissa tehtävissä. Esimerkiksi yksinkertaiset kyselyt voidaan reitittää pienempiin ja nopeampiin malleihin, ja kalliita suuria malleja käyttää vain monimutkaisiin päättelytehtäviin.

**Vastausten välimuistiin tallentaminen:** Yleisten pyyntöjen ja tehtävien tunnistaminen sekä vastausten tarjoaminen ennen niiden käsittelyä agenttipohjaisessa järjestelmässä on hyvä tapa vähentää samankaltaisten pyyntöjen määrää. Voit jopa toteuttaa työnkulun, joka tunnistaa yksinkertaisempien tekoälymallien avulla, kuinka samankaltainen pyyntö on välimuistiin tallennettujen pyyntöjen kanssa. Tämä strategia voi vähentää merkittävästi usein kysyttyjen kysymysten tai yleisten työnkulkujen kustannuksia.

## Katsotaan, miten tämä toimii käytännössä

Suorittaaksesi [Foundry-arviointimuistikirjan](./code_samples/10-python-agent-framework.ipynb), suorita [kurssin määritys](../00-course-setup/README.md#verify-your-setup). Sen arvioija käyttää samaa mallin käyttöönottoa eikä tarvitse ulkoista telemetriapalvelua.

Tämän osion [esimerkkimuistikirjassa](./code_samples/10-expense_claim-demo.ipynb)näemme esimerkkejä siitä, miten havainnointityökaluilla voidaan valvoa ja arvioida agenttiamme.


### Onko sinulla lisää kysyttävää tekoälyagenteista tuotantokäytössä?

Liity [Microsoft Foundry Discord -palvelimelle](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Valmiina julkaisemaan?

Tiedät nyt, miten agenttia havainnoidaan jäljitysten, spanien ja metriikoiden avulla sekä miten sitä arvioidaan offline- ja online-tilassa. Näitä ideoita syvennetään myöhemmillä oppitunneilla, muun muassa oppitunnilla 16, joka käsittelee käyttöönottoa suuressa mittakaavassa. Jos haluat erillisen päästä päähän -kurssin, jossa tuotantokäytännöt kootaan yhteen yhden agentin avulla, tutustu tähän:

**[Tekoälyagenttien rakentaminen alusta tuotantokäyttöön](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on suunniteltu käytäväksi järjestyksessä yhden esimerkin avulla: **kehittäjien perehdytysagentti**. Kurssilla tämä agentti viedään läpi koko elinkaaren:

- **Suunnittele**, ja sitten **rakenna se** Microsoft Agent Frameworkin avulla.
- **Arvioi** Microsoft Foundryssa soveltamalla tämän oppitunnin offline- ja online-arviointia koskevia ideoita.
- **Ota käyttöön** hostattuna agenttina ja valmistele se tuotantokäyttöön: hallintamalli, muisti, MCP:n kautta käytettävä työkalupakki ja A2A.

Tämä kurssi esittelee tuotantokäytön käsitteitä useilla oppitunneilla, kun taas Zero To Production kokoaa ne yhteen päästä päähän -matkaksi yhden agentin avulla.

## Edellinen oppitunti

[Metakognition suunnittelumalli](../09-metacognition/README.md)

## Seuraava oppitunti

[Agenttipohjaiset protokollat](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->