[![Johdanto tekoälyagentteihin](../../../translated_images/fi/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Johdatus tekoälyagentteihin ja niiden käyttötapauksiin

Tervetuloa **Aloittelijan opas tekoälyagentteihin** -kurssille! Tämä kurssi tarjoaa perustiedot — ja toimivaa esimerkkikoodia — joiden avulla pääset rakentamaan tekoälyagentteja alusta alkaen.

Tule tervehtimään <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord -yhteisössä</a> — siellä on paljon oppijoita ja tekoälyn rakentajia, jotka vastaavat mielellään kysymyksiin.

Ennen kuin ryhdymme rakentamaan, varmistetaan, että todella ymmärrämme, mitä tekoälyagentti *on* ja milloin sitä kannattaa käyttää.

---

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Mitä tekoälyagentit ovat ja millaisia agentteja on olemassa
- Millaisiin tehtäviin tekoälyagentit soveltuvat parhaiten
- Agenttipohjaisen ratkaisun suunnittelussa käytettävät keskeiset rakennuspalikat

## Oppimistavoitteet

Tämän oppitunnin lopussa osaat:

- Selittää, mikä tekoälyagentti on ja miten se eroaa tavallisesta tekoälyratkaisusta
- Tietää, milloin tekoälyagenttia kannattaa käyttää (ja milloin ei)
- Luonnostella perusmuotoisen agenttipohjaisen ratkaisun todelliseen ongelmaan

---

## Tekoälyagenttien määritelmä ja tyypit

### Mitä tekoälyagentit ovat?

Yksinkertainen tapa ajatella asiaa on tämä:

> **Tekoälyagentit ovat järjestelmiä, joiden avulla suuret kielimallit (LLM:t) todella *toimivat* — antamalla niille työkaluja ja tietoa, joiden avulla ne voivat vaikuttaa ympäristöönsä eivätkä vain vastata kehotteisiin.**

Avataan asiaa hieman:

- **Järjestelmä** — Tekoälyagentti ei ole vain yksi asia. Se koostuu yhdessä toimivista osista. Jokaisessa agentissa on kolme keskeistä osaa:
  - **Ympäristö** — Tila, jossa agentti toimii. Matkavarausagentille tämä olisi itse varausalusta.
  - **Anturit** — Tapa, jolla agentti lukee ympäristönsä nykytilaa. Matka-agenttimme voisi tarkistaa hotellien saatavuuden tai lentojen hinnat.
  - **Toimilaitteet** — Tapa, jolla agentti toimii. Matka-agentti voisi varata huoneen, lähettää vahvistuksen tai peruuttaa varauksen.

![Mitä tekoälyagentit ovat?](../../../translated_images/fi/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Suuret kielimallit** — Agentteja oli olemassa jo ennen suuria kielimalleja, mutta juuri ne tekevät nykyagenteista niin tehokkaita. Ne ymmärtävät luonnollista kieltä ja kontekstia sekä muuttavat epämääräisen käyttäjäpyynnön konkreettiseksi toimintasuunnitelmaksi.

- **Toimintojen suorittaminen** — Ilman agenttijärjestelmää kielimalli tuottaa vain tekstiä. Agenttijärjestelmässä kielimalli voi todella *suorittaa* vaiheita — tehdä hakuja tietokannasta, kutsua rajapintaa ja lähettää viestin.

- **Työkalujen käyttö** — Agentin käytettävissä olevat työkalut määräytyvät sen mukaan, (1) missä ympäristössä se toimii ja (2) mitä kehittäjä on antanut sen käyttöön. Matka-agentti saattaa pystyä etsimään lentoja mutta ei muokkaamaan asiakastietoja — kaikki riippuu siitä, mitä olet kytkenyt siihen.

- **Muisti ja tietämys** — Agenteilla voi olla lyhytkestoinen muisti (nykyinen keskustelu) ja pitkäkestoinen muisti (asiakastietokanta, aiemmat vuorovaikutukset). Matka-agentti saattaa ”muistaa”, että pidät ikkunapaikoista.

---

### Tekoälyagenttien eri tyypit

Kaikkia agentteja ei rakenneta samalla tavalla. Tässä on yhteenveto tärkeimmistä tyypeistä käyttäen esimerkkinä matkavarausagenttia:

| **Agenttityyppi** | **Toiminta** | **Esimerkki matka-agentista** |
|---|---|---|
| **Yksinkertaiset refleksiagentit** | Noudattavat kovakoodattuja sääntöjä — ei muistia eikä suunnittelua. | Näkee valitussähköpostin → välittää sen asiakaspalveluun. Siinä kaikki. |
| **Mallipohjaiset refleksiagentit** | Ylläpitää sisäistä maailmamallia ja päivittää sitä tilanteiden muuttuessa. | Seuraa lentojen hintahistoriaa ja ilmoittaa reiteistä, joiden hinnat nousevat äkillisesti. |
| **Tavoitepohjaiset agentit** | Tavoittelee tiettyä päämäärää ja selvittää vaihe vaiheelta, miten se saavutetaan. | Varaa koko matkan (lennot, auton ja hotellin) nykyisestä sijainnistasi määränpäähäsi. |
| **Hyötypohjaiset agentit** | Ei vain löydä *yhtä* ratkaisua — vaan parhaan *mahdollisen* punnitsemalla eri vaihtoehtoja. | Tasapainottaa kustannuksia ja mukavuutta löytääkseen mieltymyksiisi parhaiten sopivan matkan. |
| **Oppivat agentit** | Kehittyy ajan mittaan palautteesta oppimalla. | Mukauttaa tulevia varausehdotuksia matkan jälkeisten kyselyiden tulosten perusteella. |
| **Hierarkkiset agentit** | Ylemmän tason agentti jakaa työn alitehtäviin ja delegoi ne alemman tason agenteille. | ”Peru matka” -pyyntö jaetaan osiin: lennon peruutus, hotellin peruutus ja autonvuokrauksen peruutus — kukin osa-agentin hoidettavaksi. |
| **Moniagenttijärjestelmät (MAS)** | Useat itsenäiset agentit toimivat yhdessä (tai kilpailevat keskenään). | Yhteistyössä erilliset agentit huolehtivat hotelleista, lennoista ja viihteestä. Kilpailutilanteessa useat agentit kilpailevat hotellihuoneiden varaamisesta parhaaseen hintaan. |

Myös Microsoftin alustoilla agentit luokitellaan sen mukaan, kuka suorittaa orkestroinnin — eli logiikan, joka päättää, mikä vaihe tehdään seuraavaksi. Nämä alustavaihtoehdot ovat erillisiä edellä kuvatuista toimintaan perustuvista tyypeistä: matka-avustajasi voi käyttää Microsoftin orkestrointia tai omaa koodiasi. Vertaa vaihtoehtoja kohdassa [Microsoftin agenttityypit yhdellä silmäyksellä oppitunnilla 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Milloin tekoälyagentteja kannattaa käyttää

Se, että *voit* käyttää tekoälyagenttia, ei tarkoita, että sinun aina *pitäisi*. Näissä tilanteissa agenteista on erityisesti hyötyä:

![Milloin tekoälyagentteja kannattaa käyttää?](../../../translated_images/fi/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Avoimet ongelmat** — Kun ongelman ratkaisemisen vaiheita ei voi ohjelmoida etukäteen. Tarvitset kielimallia selvittämään reitin dynaamisesti.
- **Monivaiheiset prosessit** — Tehtävät, joissa työkaluja käytetään usean vuoron aikana, eivätkä ne ole vain yksittäisiä hakuja tai sisällön tuottamista.
- **Kehittyminen ajan mittaan** — Kun haluat järjestelmän kehittyvän käyttäjäpalautteen tai ympäristön signaalien perusteella.

Syvennymme tarkemmin siihen, milloin (ja milloin *ei*) tekoälyagentteja kannattaa käyttää kurssin myöhemmässä oppitunnissa **Luotettavien tekoälyagenttien rakentaminen** .

---

## Agenttipohjaisten ratkaisujen perusteet

### Agenttien kehittäminen

Agenttia rakentaessa määritellään ensin, *mitä se voi tehdä* — eli sen työkalut, toiminnot ja käyttäytyminen.

Tällä kurssilla käytämme pääasiallisena alustana **Microsoft Foundry Agent Serviceä** . Se tukee seuraavia:

- Mallit palveluntarjoajilta, kuten OpenAI, Mistral ja Meta (Llama)
- Palveluntarjoajien, kuten Tripadvisorin, lisensoimat tiedot
- Standardoidut OpenAPI 3.0 -työkalumääritykset

### Agenttipohjaiset toimintamallit

Viestit kielimallien kanssa kehotteiden avulla. Agenttien kohdalla kaikkia kehotteita ei voi aina laatia käsin — agentin on pystyttävä toimimaan monivaiheisesti. Tässä tulevat avuksi **agenttipohjaiset toimintamallit** . Ne ovat uudelleenkäytettäviä strategioita, joiden avulla kielimalleja kehotetaan ja orkestroidaan skaalautuvammin ja luotettavammin.

Tämä kurssi rakentuu yleisimpien ja hyödyllisimpien agenttipohjaisten toimintamallien ympärille.

### Agenttikehykset

Agenttikehykset tarjoavat kehittäjille valmiita malleja, työkaluja ja infrastruktuuria agenttien rakentamiseen. Niiden avulla on helpompi:

- Liittää työkalut ja ominaisuudet käyttöön
- Seurata, mitä agentti tekee (ja selvittää virhetilanteita)
- Tehdä yhteistyötä useiden agenttien kesken

Tällä kurssilla keskitymme **Microsoft Agent Frameworkiin (MAF)** tuotantovalmiiden agenttien rakentamisessa.

---

## Koodiesimerkit

Ennen Python-muistikirjan suorittamista tee [kurssin käyttöönottoon ja kirjautumiseen liittyvät tarkistukset](../00-course-setup/README.md#verify-your-setup). Henkilökohtainen Microsoft-tili, jolla on pääsy Foundry-projektiin, riittää.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Kysyttävää?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) ja tutustu muihin oppijoihin, osallistu vastaanottoajoille ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi yhteisöltä.


---

## Agentin savutestaus (Valinnainen)

Kun olet oppinut ottamaan agentteja käyttöön [oppitunnilla 16](../16-deploying-scalable-agents/README.md), voit lisätä tämän oppitunnin agentille nopean käyttöönoton jälkeisen kuntotarkistuksen `TravelAgent` valmiin luettelon avulla [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Katso [`tests/README.md`](../tests/README.md) ohjeet sen suorittamiseen.

---

## Edellinen oppitunti

[Kurssin käyttöönotto](../00-course-setup/README.md)

## Seuraava oppitunti

[Agenttikehyksiin tutustuminen](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->