[![Johdanto tekoälyagentteihin](../../../translated_images/fi/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Johdanto tekoälyagentteihin ja agenttien käyttötapauksiin

Tervetuloa **Tekoälyagentit aloittelijoille** -kurssille! Tällä kurssilla saat perustiedot — ja toimivaa koodia — joiden avulla voit alkaa rakentaa tekoälyagentteja alusta alkaen.

Tule moikkaamaan <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord -yhteisössä</a> — siellä on paljon oppijoita ja tekoälykehittäjiä, jotka vastaavat mielellään kysymyksiin.

Ennen kuin ryhdymme rakentamaan, varmistetaan, että todella ymmärrämme, mitä tekoälyagentti *on* ja milloin sitä kannattaa käyttää.

---

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Mitä tekoälyagentit ovat ja millaisia tyyppejä niistä on olemassa
- Millaisiin tehtäviin tekoälyagentit sopivat parhaiten
- Agenttipohjaisen ratkaisun suunnittelussa käytettävät keskeiset rakennuspalikat

## Oppimistavoitteet

Oppitunnin lopussa sinun pitäisi osata:

- Selittää, mikä tekoälyagentti on ja miten se eroaa tavallisesta tekoälyratkaisusta
- Tietää, milloin kannattaa käyttää tekoälyagenttia (ja milloin ei)
- Hahmotella perustason agenttipohjaisen ratkaisun todelliseen ongelmaan

---

## Tekoälyagenttien määritelmä ja tekoälyagenttien tyypit

### Mitä tekoälyagentit ovat?

Asiaa voi ajatella yksinkertaisesti näin:

> **Tekoälyagentit ovat järjestelmiä, joiden avulla suuret kielimallit (LLM:t) voivat todella *tehdä asioita* — antamalla niille työkaluja ja tietoa, joiden avulla ne voivat toimia ympäristössä sen sijaan, että ne vain vastaisivat kehotteisiin.**

Avataan tätä hieman:

- **Järjestelmä** — Tekoälyagentti ei ole vain yksi asia. Se on kokoelma osia, jotka toimivat yhdessä. Jokaisen agentin ytimessä on kolme osaa:
  - **Ympäristö** — Tila, jossa agentti toimii. Matkavarausagentin ympäristö olisi varausalusta.
  - **Anturit** — Tapa, jolla agentti lukee ympäristönsä nykyistä tilaa. Matka-agenttimme voisi tarkistaa hotellien saatavuuden tai lentojen hinnat.
  - **Toimilaitteet** — Tapa, jolla agentti toimii. Matka-agentti voisi varata huoneen, lähettää vahvistuksen tai peruuttaa varauksen.

![Mitä tekoälyagentit ovat?](../../../translated_images/fi/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Suuret kielimallit** — Agentteja oli olemassa jo ennen LLM:iä, mutta juuri LLM:t tekevät nykyaikaisista agenteista niin tehokkaita. Ne ymmärtävät luonnollista kieltä, päättelevät asiayhteyden perusteella ja muuntavat epämääräisen käyttäjäpyynnön konkreettiseksi toimintasuunnitelmaksi.

- **Toimintojen suorittaminen** — Ilman agenttijärjestelmää LLM tuottaa vain tekstiä. Agenttijärjestelmässä LLM voi todella *suorittaa* vaiheita — tehdä hakuja tietokannasta, kutsua API:a ja lähettää viestin.

- **Työkalujen käyttö** — Agentin käytettävissä olevat työkalut riippuvat (1) sen toimintaympäristöstä ja (2) siitä, mitä kehittäjä on päättänyt antaa sen käyttöön. Matka-agentti voi pystyä etsimään lentoja, mutta ei muokkaamaan asiakastietoja — ratkaisevaa on, mitä olet kytkenyt siihen.

- **Muisti + tietämys** — Agenteilla voi olla lyhytkestoinen muisti (nykyinen keskustelu) ja pitkäkestoinen muisti (asiakastietokanta, aiemmat vuorovaikutukset). Matka-agentti saattaa "muistaa", että pidät ikkunapaikoista.

---

### Tekoälyagenttien eri tyypit

Kaikkia agentteja ei rakenneta samalla tavalla. Tässä on yleiskatsaus päätyyppeihin, käyttäen esimerkkinä matkavarausagenttia:

| **Agenttityyppi** | **Mitä se tekee** | **Esimerkki matka-agentista** |
|---|---|---|
| **Yksinkertaiset refleksiagentit** | Noudattaa kovakoodattuja sääntöjä — ei muistia eikä suunnittelua. | Havaitsee valitussähköpostin → välittää sen asiakaspalveluun. Siinä kaikki. |
| **Mallipohjaiset refleksiagentit** | Ylläpitää sisäistä mallia maailmasta ja päivittää sitä tilanteiden muuttuessa. | Seuraa lentohintojen kehitystä ja merkitsee reitit, joiden hinnat nousevat äkillisesti. |
| **Tavoitepohjaiset agentit** | Tietää tavoitteensa ja selvittää vaihe vaiheelta, miten se saavutetaan. | Varaa koko matkan (lennot, auton ja hotellin) nykyisestä sijainnistasi kohteeseen. |
| **Hyötyperustaiset agentit** | Ei etsi vain *yhtä* ratkaisua — vaan etsii *parhaan* punnitsemalla vaihtoehtoja. | Punnitsee kustannuksia ja mukavuutta löytääkseen matkan, joka vastaa parhaiten mieltymyksiäsi. |
| **Oppivat agentit** | Kehittyy ajan mittaan palautteesta oppimalla. | Mukauttaa tulevia varaus­suosituksia matkan jälkeisten kyselyjen tulosten perusteella. |
| **Hierarkkiset agentit** | Ylemmän tason agentti jakaa työn alitehtäviin ja delegoi ne alemman tason agenteille. | "Peruuta matka" -pyyntö jaetaan tehtäviin: peruuta lento, peruuta hotelli ja peruuta autonvuokraus — kunkin hoitaa aliagentti. |
| **Moniagenttijärjestelmät (MAS)** | Useita itsenäisiä agentteja työskentelee yhdessä (tai kilpailee keskenään). | Yhteistyö: erilliset agentit huolehtivat hotelleista, lennoista ja viihteestä. Kilpailu: useat agentit kilpailevat hotellihuoneiden täyttämisestä parhaaseen hintaan. |

Microsoftin alustat luokittelevat agentteja myös sen perusteella, kuka suorittaa orkestroinnin — logiikan, joka päättää, mikä vaihe tapahtuu seuraavaksi. Nämä alustavalinnat ovat erillisiä edellä kuvatuista käyttäytymiseen perustuvista tyypeistä: matka-avustajasi voi käyttää Microsoftin orkestrointia tai omaa koodiasi. Vertaa vaihtoehtoja kohdassa [Microsoftin agenttityypit lyhyesti, oppitunti 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Milloin tekoälyagentteja kannattaa käyttää

Se, että *voit* käyttää tekoälyagenttia, ei tarkoita, että sitä aina *kannattaa* käyttää. Agentit loistavat erityisesti seuraavissa tilanteissa:

![Milloin tekoälyagentteja kannattaa käyttää?](../../../translated_images/fi/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Avoimet ongelmat** — Kun ongelman ratkaisuvaiheita ei voi ohjelmoida ennalta. LLM:n on selvitettävä toimintatapa dynaamisesti.
- **Monivaiheiset prosessit** — Tehtävät, joissa työkaluja on käytettävä usean vuoron aikana, eivätkä ne ratkea yhdellä haulla tai sisällön tuottamisella.
- **Kehittyminen ajan myötä** — Kun haluat järjestelmän kehittyvän käyttäjäpalautteen tai ympäristön signaalien perusteella.

Syvennymme siihen, milloin tekoälyagentteja kannattaa (ja *ei* kannata) käyttää, myöhemmin kurssilla **Luotettavien tekoälyagenttien rakentaminen** -oppitunnissa.

---

## Agenttipohjaisten ratkaisujen perusteet

### Agenttien kehittäminen

Ensimmäinen asia agenttia rakennettaessa on määritellä, *mitä se voi tehdä* — sen työkalut, toiminnot ja käyttäytyminen.

Tällä kurssilla käytämme pääalustanamme **Microsoft Foundry Agent Service** -palvelua. Se tukee seuraavia:

- Mallit sellaisilta palveluntarjoajilta kuin OpenAI, Mistral ja Meta (Llama)
- Lisensoidut tiedot sellaisilta palveluntarjoajilta kuin Tripadvisor
- Standardoidut OpenAPI 3.0 -työkalumääritykset

### Agenttipohjaiset mallit

Viestit LLM:ien kanssa kehotteiden avulla. Agenttien kohdalla et voi aina laatia jokaista kehotetta käsin — agentin on toimittava useassa vaiheessa. Tässä tulevat mukaan **agenttipohjaiset mallit**. Ne ovat uudelleenkäytettäviä strategioita LLM:ien kehottamiseen ja orkestrointiin skaalautuvammin ja luotettavammin.

Tämä kurssi rakentuu yleisimpien ja hyödyllisimpien agenttipohjaisten mallien ympärille.

### Agenttikehykset

Agenttikehykset tarjoavat kehittäjille valmiita malleja, työkaluja ja infrastruktuurin agenttien rakentamiseen. Ne helpottavat seuraavia asioita:

- Työkalujen ja ominaisuuksien liittäminen käyttöön
- Agentin toiminnan seuraaminen (ja virheiden jäljittäminen)
- Yhteistyö useiden agenttien välillä

Tällä kurssilla keskitymme **Microsoft Agent Framework (MAF)** -kehykseen tuotantovalmiiden agenttien rakentamisessa.

---

## Koodiesimerkit

Suorita ennen Python-muistikirjan käynnistämistä [kurssin määritykset ja kirjautumistarkistukset](../00-course-setup/README.md#verify-your-setup). Henkilökohtainen Microsoft-tili, jolla on käyttöoikeus Foundry-projektiin, riittää.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Onko kysyttävää?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tutustuaksesi muihin oppijoihin, osallistuaksesi ohjaustunneille ja saadaksesi yhteisöltä vastauksia tekoälyagentteja koskeviin kysymyksiisi.


---

## Tämän agentin savutestaus (valinnainen)

Kun opit ottamaan agentteja käyttöön [oppitunnissa 16](../16-deploying-scalable-agents/README.md), voit lisätä tämän oppitunnin `TravelAgent` -kohteelle nopean käyttöönoton jälkeisen kuntotarkistuksen valmiilla luettelolla [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Katso kohdasta [`tests/README.md`](../tests/README.md), miten se suoritetaan.

---

## Edellinen oppitunti

[Kurssin määritys](../00-course-setup/README.md)

## Seuraava oppitunti

[Agenttikehyksiin tutustuminen](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->