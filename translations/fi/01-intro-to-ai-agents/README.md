[![Intro to AI Agents](../../../translated_images/fi/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Napsauta yllä olevaa kuvaa katsoaksesi tämän oppitunnin videon)_

# Johdanto tekoälyagentteihin ja agenttien käyttötapauksiin

Tervetuloa **AI Agents for Beginners** -kurssille! Tämä kurssi antaa sinulle perustiedot — ja toimivan koodin — aloittaaksesi tekoälyagenttien rakentamisen alusta lähtien.

Tule sanomaan hei <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> -yhteisöön — siellä on paljon oppijoita ja tekoälyn rakentajia, jotka ilomielin vastaavat kysymyksiin.

Ennen kuin aloitamme rakentamisen, varmistetaan, että ymmärrämme oikeasti, mikä tekoälyagentti *on* ja milloin sen käyttäminen on järkevää.

---

## Johdanto

Tässä oppitunnissa käsitellään:

- Mitä tekoälyagentit ovat ja millaisia eri tyyppejä on olemassa
- Millaisiin tehtäviin tekoälyagentit sopivat parhaiten
- Ydinosat, joita käytät suunnitellessasi agenttista ratkaisua

## Oppimistavoitteet

Tämän oppitunnin lopussa sinun pitäisi osata:

- Selittää, mikä tekoälyagentti on ja miten se eroaa perinteisestä tekoälyratkaisusta
- Tietää, milloin kannattaa käyttää tekoälyagenttia (ja milloin ei)
- Luonnostella perusrakenne agenttiselle ratkaisulle todelliseen ongelmaan

---

## Tekoälyagenttien määrittely ja tekoälyagenttien tyypit

### Mitä ovat tekoälyagentit?

Tässä yksinkertainen tapa ajatella asiaa:

> **Tekoälyagentit ovat järjestelmiä, jotka antavat suurille kielimalleille (LLM) mahdollisuuden tosiasiallisesti *tehdä asioita* — antamalla niille työkaluja ja tietoa toimia maailmassa, eivät vain vastata kehotteisiin.**

Puretaan tämä hieman:

- **Järjestelmä** — Tekoälyagentti ei ole pelkkä yksittäinen asia. Se on kokoelma osia, jotka toimivat yhdessä. Jokaisella agentilla on kolme ydinosaa:
  - **Ympäristö** — tila, jossa agentti toimii. Matkavarauksia tekevä agentti toimii esimerkiksi varausalustalla.
  - **Sensorit** — miten agentti tulkitsee ympäristönsä nykytilan. Matka-agentti voisi tarkistaa hotellien saatavuuden tai lentohinnat.
  - **Toimijat** — miten agentti tekee toimintoja. Matka-agentti voisi varata huoneen, lähettää vahvistuksen tai peruuttaa varauksen.

![Mitkä ovat tekoälyagentteja?](../../../translated_images/fi/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Suuret kielimallit** — Agentteja oli jo ennen suuria kielimalleja, mutta LLM:t tekevät modernista agentista niin tehokkaan. Ne ymmärtävät luonnollista kieltä, pystyvät päättelyyn ja muuttavat epämääräisen käyttäjäpyynnön konkreettiseksi toimintasuunnitelmaksi.

- **Suorita toimintoja** — Ilman agenttijärjestelmää LLM tuottaa vain tekstiä. Agenttijärjestelmässä LLM voi *suorittaa* vaiheita — hakea tietokannasta, kutsua API:a, lähettää viestin.

- **Pääsy työkaluihin** — Mitä työkaluja agentti voi käyttää, riippuu (1) ympäristöstä, jossa se toimii, ja (2) mitä kehittäjä on antanut sille. Matka-agentti voi esimerkiksi hakea lentoja, mutta ei muokata asiakastietoja — kaikki riippuu kytkennöistä.

- **Muisti + tieto** — Agenteilla voi olla lyhytaikaista muistia (käynnissä oleva keskustelu) ja pitkäaikaista muistia (asiakastietokanta, aiemmat vuorovaikutukset). Matka-agentti voi "muistaa", että pidät ikkunapaikoista.

---

### Eri tyyppisiä tekoälyagentteja

Kaikki agentit eivät ole samanlaisia. Tässä on erittely päälajeista käyttäen matkavarauksen agenttia esimerkkinä:

| **Agenttityyppi** | **Mitä se tekee** | **Matkavarauksen esimerkki** |
|---|---|---|
| **Yksinkertaiset refleksiajentit** | Seuraa kiinteitä sääntöjä — ei muistia, ei suunnittelua. | Näkee valitusviestin → ohjaa asiakaspalveluun. Siinä kaikki. |
| **Mallipohjaiset refleksiajentit** | Pitää sisäistä mallia maailmasta ja päivittää sitä muutosten myötä. | Seuraa lentojen historiallisia hintoja ja merkitsee reittejä, jotka yhtäkkiä kallistuvat. |
| **Tavoiteperusteiset agentit** | On tavoite mielessä ja selvittää askel askeleelta, miten siihen päästään. | Varaa koko matkan (lennot, auto, hotelli) nykyisestä sijainnistasi määränpäähäsi. |
| **Hyötypohjaiset agentit** | Ei vain löydä *yhtä* ratkaisua — löytää *parhaan* punniten vaihtoehtoja. | Tasapainottaa kustannukset ja mukavuuden löytääkseen matkan, joka parhaiten vastaa mieltymyksiäsi. |
| **Oppivat agentit** | Kehittyy ajan myötä oppimalla palautteesta. | Säätää tulevia varausehdotuksia jälkikäteen tehtyjen kyselyiden perusteella. |
| **Hierarkkiset agentit** | Korkean tason agentti jakaa työn alatehtäviin ja delegoi alemman tason agenteille. | "Peruuta matka" -pyyntö jaetaan: peru lennot, hotelli ja autonvuokraus — jokainen hoidetaan eri agentin toimesta. |
| **Moni-agenttijärjestelmät (MAS)** | Useat itsenäiset agentit työskentelevät yhdessä (tai kilpailevat). | Yhteistyössä: erilliset agentit hoitavat hotellit, lennot ja viihteen. Kilpailu: useat agentit kilpailevat hotellihuoneista parhaalla hinnalla. |

Microsoftin alustat luokittelevat agentit myös sen mukaan, kuka hallinnoi orkestrointia — logiikkaa, joka päättää, mikä vaihe tapahtuu seuraavaksi. Nämä alustavaihtoehdot ovat erillisiä käyttäytymispohjaisista tyypeistä yllä: matkatoimistosi voi käyttää Microsoftin orkestrointia tai omaa koodia. Vertaa vaihtoehtoja [Microsoft agent types at a glance in Lesson 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Milloin käyttää tekoälyagentteja

Pelkkä se, että voit käyttää tekoälyagenttia, ei tarkoita, että aina pitäisi. Tässä tilanteet, joissa agentit todella loistavat:

![Milloin käyttää tekoälyagentteja?](../../../translated_images/fi/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Avoimet ongelmat** — Kun ongelman ratkaisutapat eivät voi olla valmiiksi ohjelmoituja. Tarvitset LLM:n selvittämään polun dynaamisesti.
- **Monivaiheiset prosessit** — Tehtävät, jotka vaativat työkalujen käyttöä usealla vuorolla, ei vain yksittäistä hakua tai generointia.
- **Parantuminen ajan myötä** — Kun haluat järjestelmän älykkäämmäksi käyttäjäpalautteen tai ympäristösignaalien perusteella.

Syvennymme tarkemmin, milloin (ja milloin *ei*) käyttää tekoälyagentteja myöhemmässä **Building Trustworthy AI Agents** -oppitunnissa.

---

## Agenttisten ratkaisujen perusteet

### Agentin kehitys

Ensimmäinen asia agenttia rakentaessa on määritellä *mitä se voi tehdä* — sen työkalut, toiminnot ja käyttäytymiset.

Tässä kurssissa käytämme pääalustana **Microsoft Foundry Agent Serviceä**. Se tukee:

- Mallit toimittajilta kuten OpenAI, Mistral ja Meta (Llama)
- Lisensoidut tiedot toimittajilta kuten Tripadvisor
- Standardoidut OpenAPI 3.0 -työkalumäärittelyt

### Agenttiset kuviot

Viestit LLM:ien kanssa kehotteiden avulla. Agenteilla et aina voi käsin tehdä jokaista kehotetta — agentin on toimittava monilla vaiheilla. Tässä **Agenttiset kuviot** astuvat kuvaan. Ne ovat uudelleenkäytettäviä strategioita kehotteiden ja LLM:n orkestroinnin skaalautumiseen ja luotettavuuteen.

Tämä kurssi on rakennettu yleisimpien ja hyödyllisimpien agenttisten kuvioiden ympärille.

### Agenttikehykset

Agenttikehykset tarjoavat kehittäjille valmiita malleja, työkaluja ja infrastruktuuria agenttien rakentamiseen. Ne helpottavat:

- Työkalujen ja ominaisuuksien yhteenkytkentää
- Agentin toimintojen havainnointia (ja virheenkorjausta kun jotain menee pieleen)
- Yhteistyötä useiden agenttien kesken

Tässä kurssissa keskitymme **Microsoft Agent Framework (MAF)** -kehykseen tuotantovalmiiden agenttien rakentamiseen.

---

## Koodiesimerkit

Valmis näkemään toimintaa? Tässä tämän oppitunnin koodiesimerkit:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Onko kysyttävää?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) yhdistääksesi muihin oppijoihin, osallistuaksesi toimistoaikoihin ja saadaksesi yhteisöltä vastauksia tekoälyagenttikysymyksiisi.


---

## Agentin nopea testaus (valinnainen)

Kun opit agenttien käyttöönoton [Lesson 16:ssa](../16-deploying-scalable-agents/README.md), voit lisätä nopean toimivuustarkistuksen tälle oppitunnin `TravelAgent`:lle valmiin katalogin [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) avulla. Katso [`tests/README.md`](../tests/README.md) ohjeet suoritukseen.

---

## Edellinen oppitunti

[Course Setup](../00-course-setup/README.md)

## Seuraava oppitunti

[Exploring Agentic Frameworks](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->