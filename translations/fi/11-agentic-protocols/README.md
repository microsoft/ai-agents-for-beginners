# Agenttiprotokollien käyttö (MCP, A2A ja NLWeb)

[![Agenttiprotokollat](../../../translated_images/fi/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

Tekoälyagenttien käytön yleistyessä kasvaa myös standardoinnin ja turvallisuuden varmistavien sekä avointa innovaatiota tukevien protokollien tarve. Tässä oppitunnissa käsittelemme kolmea protokollaa, joilla pyritään vastaamaan tähän tarpeeseen: Model Context Protocol (MCP), Agent to Agent (A2A) ja Natural Language Web (NLWeb).

## Johdanto

Tässä oppitunnissa käsittelemme seuraavia aiheita:

• Miten **MCP** mahdollistaa tekoälyagenttien pääsyn ulkoisiin työkaluihin ja tietoihin käyttäjän tehtävien suorittamiseksi.

•  Miten **A2A** mahdollistaa eri tekoälyagenttien välisen viestinnän ja yhteistyön.

• Miten **NLWeb** tuo luonnollisen kielen käyttöliittymät mille tahansa verkkosivustolle, jolloin tekoälyagentit voivat löytää ja käsitellä sen sisältöä.

## Oppimistavoitteet

• **Tunnista** MCP:n, A2A:n ja NLWebin keskeinen tarkoitus ja hyödyt tekoälyagenttien yhteydessä.

• **Selitä**, miten kukin protokolla mahdollistaa LLM-mallien, työkalujen ja muiden agenttien välisen viestinnän ja vuorovaikutuksen.

• **Tunnista**, millainen rooli kullakin protokollalla on monimutkaisten agenttijärjestelmien rakentamisessa.

## Model Context Protocol

**Model Context Protocol (MCP)** on avoin standardi, joka tarjoaa standardoidun tavan sovelluksille välittää LLM-malleille kontekstia ja työkaluja. Se toimii ”yleissovittimena” erilaisiin tietolähteisiin ja työkaluihin, joihin tekoälyagentit voivat muodostaa yhteyden yhdenmukaisella tavalla.

Tarkastellaan MCP:n komponentteja, sen hyötyjä suoraan API-rajapintojen käyttöön verrattuna sekä esimerkkiä siitä, miten tekoälyagentit voivat käyttää MCP-palvelinta.

### MCP:n keskeiset komponentit

MCP toimii **asiakas-palvelinarkkitehtuurilla**, ja sen keskeiset komponentit ovat:

• **Isännät** ovat LLM-sovelluksia (esimerkiksi VSCode-tyyppinen koodieditori), jotka käynnistävät yhteydet MCP-palvelimeen.

• **Asiakkaat** ovat isäntäsovelluksen komponentteja, jotka ylläpitävät yksi-yhteen-yhteyksiä palvelimiin.

• **Palvelimet** ovat kevyitä ohjelmia, jotka tarjoavat tiettyjä toimintoja.

Protokollaan sisältyy kolme keskeistä primitiiviä eli MCP-palvelimen tarjoamaa toimintoa:

• **Työkalut**: Nämä ovat yksittäisiä toimintoja tai funktioita, joita tekoälyagentti voi kutsua tehtävän suorittamiseksi. Esimerkiksi sääpalvelu voi tarjota ”hae sää” -työkalun tai verkkokauppapalvelin ”osta tuote” -työkalun. MCP-palvelimet ilmoittavat kunkin työkalun nimen, kuvauksen sekä syöte- ja tulostemääritykset toimintoluettelossaan.

• **Resurssit**: Nämä ovat vain luku -muotoisia tietoja tai asiakirjoja, joita MCP-palvelin voi tarjota ja joita asiakkaat voivat noutaa tarpeen mukaan. Esimerkkejä ovat tiedostojen sisältö, tietokantatietueet ja lokitiedostot. Resurssit voivat olla tekstiä (kuten koodia tai JSON-tietoja) tai binaarimuotoisia (kuten kuvia tai PDF-tiedostoja).

• **Kehotteet**: Nämä ovat ennalta määritettyjä malleja, jotka tarjoavat ehdotettuja kehotteita ja mahdollistavat monimutkaisemmat työnkulut.

### MCP:n hyödyt

MCP tarjoaa merkittäviä etuja tekoälyagenteille:

• **Dynaaminen työkalujen löytäminen**: Agentit voivat saada palvelimelta dynaamisesti luettelon käytettävissä olevista työkaluista sekä kuvaukset niiden toiminnoista. Tämä eroaa perinteisistä API-rajapinnoista, joissa integrointien toteutus vaatii usein staattista koodausta, minkä vuoksi API-muutokset edellyttävät koodin päivittämistä. MCP tarjoaa ”integroi kerran” -lähestymistavan, joka lisää mukautuvuutta.

• **Yhteentoimivuus eri LLM-mallien välillä**: MCP toimii eri LLM-mallien kanssa, joten perusmalleja voi vaihtaa parempaa suorituskykyä arvioitaessa.

• **Standardoitu tietoturva**: MCP sisältää standardoidun todennusmenetelmän, joka helpottaa laajentamista, kun käyttöoikeuksia lisätään muihin MCP-palvelimiin. Tämä on yksinkertaisempaa kuin erilaisten avainten ja todennustapojen hallinta useita perinteisiä API-rajapintoja varten.

### Esimerkki MCP:n käytöstä

![MCP-kaavio](../../../translated_images/fi/mcp-diagram.e4ca1cbd551444a1.webp)

Kuvitellaan, että käyttäjä haluaa varata lennon MCP:tä käyttävän tekoälyavustajan avulla.

1. **Yhteyden muodostaminen**: Tekoälyavustaja (MCP-asiakas) muodostaa yhteyden lentoyhtiön tarjoamaan MCP-palvelimeen.

2. **Työkalujen löytäminen**: Asiakas kysyy lentoyhtiön MCP-palvelimelta: ”Mitä työkaluja teillä on käytettävissä?” Palvelin vastaa esimerkiksi työkaluilla ”etsi lentoja” ja ”varaa lentoja”.

3. **Työkalun kutsuminen**: Pyydät sitten tekoälyavustajaa: ”Etsi lento Portlandista Honoluluun.” Tekoälyavustaja tunnistaa LLM-mallinsa avulla, että sen on kutsuttava ”etsi lentoja” -työkalua, ja välittää tarvittavat parametrit (lähtöpaikka, määränpää) MCP-palvelimelle.

4. **Suoritus ja vastaus**: MCP-palvelin toimii kääreenä ja tekee varsinaisen kutsun lentoyhtiön sisäiseen varaus-API-rajapintaan. Se vastaanottaa sitten lentotiedot (esimerkiksi JSON-tiedot) ja lähettää ne takaisin tekoälyavustajalle.

5. **Jatkovuorovaikutus**: Tekoälyavustaja esittelee lentovaihtoehdot. Kun valitset lennon, avustaja voi kutsua saman MCP-palvelimen ”varaa lento” -työkalua ja viimeistellä varauksen.

## Agent-to-Agent Protocol (A2A)

MCP keskittyy LLM-mallien yhdistämiseen työkaluihin, kun taas **Agent-to-Agent (A2A) -protokolla** vie asiaa pidemmälle mahdollistamalla eri tekoälyagenttien välisen viestinnän ja yhteistyön. A2A yhdistää tekoälyagentteja eri organisaatioissa, ympäristöissä ja teknologiaympäristöissä yhteisen tehtävän suorittamiseksi.

Tarkastelemme A2A:n komponentteja ja hyötyjä sekä esimerkkiä sen soveltamisesta matkailusovelluksessamme.

[Matka-agentti-muistikirja](./code_samples/11-a2a-agent-framework.ipynb) välittää viestejä agenttien välillä yhdessä Python-prosessissa. Se käyttää [kurssin vakiomäärityksiä](../00-course-setup/README.md), ei A2A-asiakasta tai -palvelinta.

Jos haluat muodostaa yhteyden etäkäyttöiseen A2A-agenttiin, asenna samaan ympäristöön [valinnaiset A2A-vaatimukset](../../../11-agentic-protocols/code_samples/requirements-a2a.txt). Suorita komento `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` repositorion juuresta. Tämä asentaa Microsoftin esikatseluvaiheessa olevan `agent-framework-a2a`-sovittimen ja yhteensopivan `a2a-sdk`-protokollakirjaston. Katso kohdasta [Yhteyden muodostaminen A2A-agenttiin](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) esimerkki asiakkaasta.

### A2A:n keskeiset komponentit

A2A keskittyy mahdollistamaan agenttien välisen viestinnän ja niiden yhteistyön käyttäjän osatehtävän suorittamiseksi. Protokollan jokainen komponentti edistää tätä:

#### Agenttikortti

Agenttikortti sisältää samaan tapaan kuin MCP-palvelimen työkaluluettelo seuraavat tiedot:
- Agentin nimi.
- **Kuvaus yleisistä tehtävistä**, joita se suorittaa.
- **Luettelo tietyistä taidoista** kuvauksineen, jotta muut agentit (tai jopa ihmiset) ymmärtävät, milloin ja miksi ne haluaisivat kutsua kyseistä agenttia.
- Agentin **nykyinen päätepisteen URL-osoite**
- Agentin **versio** ja **ominaisuudet**, kuten suoratoistovastaukset ja push-ilmoitukset.

#### Agentin suorittaja

Agentin suorittaja vastaa **käyttäjän keskustelun kontekstin välittämisestä etäagentille**, sillä etäagentti tarvitsee sitä ymmärtääkseen suoritettavan tehtävän. A2A-palvelimessa agentti käyttää omaa suurta kielimalliaan (LLM) saapuvien pyyntöjen tulkitsemiseen ja tehtävien suorittamiseen omilla sisäisillä työkaluillaan.

#### Artefakti

Kun etäagentti on suorittanut pyydetyn tehtävän, sen työn tuloksena syntyy artefakti. Artefakti **sisältää agentin työn tuloksen**, **kuvauksen suoritetusta tehtävästä** sekä **protokollan kautta lähetettävän tekstikontekstin**. Kun artefakti on lähetetty, yhteys etäagenttiin suljetaan, kunnes sitä tarvitaan uudelleen.

#### Tapahtumajono

Tätä komponenttia käytetään **päivitysten käsittelyyn ja viestien välittämiseen**. Se on erityisen tärkeä tuotantokäytössä agenttijärjestelmissä, jotta agenttien välinen yhteys ei katkea ennen tehtävän suorittamista, etenkin jos tehtävän suorittaminen kestää kauan.

### A2A:n hyödyt

• **Tehostettu yhteistyö**: Se mahdollistaa eri toimittajien ja alustojen agenttien vuorovaikutuksen, kontekstin jakamisen ja yhteistyön sekä helpottaa saumatonta automatisointia järjestelmien välillä, jotka ovat perinteisesti olleet erillään.

• **Joustavuus mallin valinnassa**: Kukin A2A-agentti voi päättää, mitä LLM-mallia se käyttää pyyntöjen käsittelyyn, jolloin agenttikohtaisesti voidaan optimoida tai hienosäätää malleja toisin kuin joissakin MCP-skenaarioissa, joissa käytössä on yksi LLM-yhteys.

• **Sisäänrakennettu todennus**: Todennus on integroitu suoraan A2A-protokollaan, mikä tarjoaa vankan tietoturvakehyksen agenttien väliselle vuorovaikutukselle.

### Esimerkki A2A:n käytöstä

![A2A-kaavio](../../../translated_images/fi/A2A-Diagram.8666928d648acc26.webp)

Laajennetaan matkan varaus -esimerkkiämme, mutta käytetään tällä kertaa A2A:ta.

1. **Käyttäjän pyyntö monen agentin järjestelmälle**: Käyttäjä keskustelee ”Matka-agentti”-A2A-asiakkaan/agentin kanssa ja sanoo esimerkiksi: ”Varaa minulle koko matka Honoluluun ensi viikolle, mukaan lukien lennot, hotelli ja vuokra-auto.”

2. **Matka-agentin koordinointi**: Matka-agentti vastaanottaa tämän monimutkaisen pyynnön. Se päättelee tehtävän LLM-mallinsa avulla ja selvittää, että sen on oltava yhteydessä muihin erikoistuneisiin agentteihin.

3. **Agenttien välinen viestintä**: Matka-agentti muodostaa sitten A2A-protokollan avulla yhteyden alempana toimiviin agentteihin, kuten ”Lentoyhtiö-agenttiin”, ”Hotelli-agenttiin” ja ”Autovuokraamo-agenttiin”, jotka ovat eri yritysten luomia.

4. **Tehtävien delegointi**: Matka-agentti lähettää näille erikoistuneille agenteille tiettyjä tehtäviä (esim. ”Etsi lennot Honoluluun”, ”Varaa hotelli”, ”Vuokraa auto”). Kukin erikoistunut agentti suorittaa oman osuutensa varauksesta käyttämällä omia LLM-mallejaan ja työkalujaan (jotka voivat itsessään olla MCP-palvelimia).

5. **Koottu vastaus**: Kun kaikki alempana toimivat agentit ovat suorittaneet tehtävänsä, matka-agentti kokoaa tulokset (lentotiedot, hotellivahvistuksen ja autonvuokrausvarauksen) ja lähettää käyttäjälle kattavan, chat-tyylisen vastauksen.

## Natural Language Web (NLWeb)

Verkkosivustot ovat jo pitkään olleet käyttäjien ensisijainen tapa käyttää internetin tietoja ja sisältöä.

Tarkastellaan NLWebin eri komponentteja ja hyötyjä sekä esimerkkiä siitä, miten NLWeb toimii matkailusovelluksessamme.

### NLWebin komponentit

- **NLWeb-sovellus (ydinpalvelun koodi)**: Järjestelmä, joka käsittelee luonnollisella kielellä esitettyjä kysymyksiä. Se yhdistää alustan eri osat vastausten muodostamiseksi. Sitä voi ajatella **verkkosivuston luonnollisen kielen toimintojen moottorina**.

- **NLWeb-protokolla**: Tämä on **perussäännöstö luonnollisen kielen vuorovaikutukseen** verkkosivuston kanssa. Se palauttaa vastaukset JSON-muodossa (usein Schema.org-määritystä käyttäen). Sen tarkoituksena on luoda yksinkertainen perusta ”tekoälyverkolle” samalla tavoin kuin HTML mahdollisti asiakirjojen jakamisen verkossa.

- **MCP-palvelin (Model Context Protocol -päätepiste)**: Jokainen NLWeb-kokoonpano toimii myös **MCP-palvelimena**. Tämä tarkoittaa, että se voi **jakaa työkaluja (kuten ”kysy”-menetelmän) ja tietoja** muiden tekoälyjärjestelmien kanssa. Käytännössä tämä mahdollistaa tekoälyagenttien pääsyn verkkosivuston sisältöön ja toimintoihin, jolloin sivustosta tulee osa laajempaa ”agenttiekosysteemiä”.

- **Upotusmallit**: Näitä malleja käytetään **muuntamaan verkkosivuston sisältö numeerisiksi esityksiksi, joita kutsutaan vektoreiksi** (upotuksiksi). Vektorit tallentavat merkityksen muotoon, jota tietokoneet voivat vertailla ja hakea. Ne tallennetaan erityiseen tietokantaan, ja käyttäjät voivat valita, mitä upotusmallia haluavat käyttää.

- **Vektoritietokanta (hakumekanismi)**: Tämä tietokanta **tallentaa verkkosivuston sisällön upotukset**. Kun joku esittää kysymyksen, NLWeb tarkistaa vektoritietokannasta nopeasti tärkeimmät tiedot. Se palauttaa nopeasti luettelon mahdollisista vastauksista samankaltaisuuden mukaan järjestettyinä. NLWeb toimii erilaisten vektorien tallennusjärjestelmien kanssa, kuten Qdrant, Snowflake, Milvus, Azure AI Search ja Elasticsearch.

### NLWeb esimerkkinä

![NLWeb](../../../translated_images/fi/nlweb-diagram.c1e2390b310e5fe4.webp)

Tarkastellaan uudelleen matkojen varausverkkosivustoamme, mutta tällä kertaa se toimii NLWebin avulla.

1. **Tietojen käsittely**: Matkailusivuston olemassa olevat tuoteluettelot (esim. lentotarjonta, hotellien kuvaukset ja matkapaketit) muotoillaan Schema.org-määrityksen avulla tai ladataan RSS-syötteiden kautta. NLWebin työkalut tuovat nämä rakenteiset tiedot järjestelmään, luovat upotukset ja tallentavat ne paikalliseen tai etäkäyttöiseen vektoritietokantaan.

2. **Luonnollisen kielen kysely (ihminen)**: Käyttäjä siirtyy verkkosivustolle ja valikoissa liikkumisen sijaan kirjoittaa keskustelukäyttöliittymään: ”Etsi minulle perheystävällinen hotelli Honolulusta, jossa on uima-allas ensi viikolle.”

3. **NLWebin käsittely**: NLWeb-sovellus vastaanottaa kyselyn. Se lähettää kyselyn LLM-mallille tulkittavaksi ja etsii samalla vektoritietokannastaan sopivia hotellilistauksia.

4. **Tarkat tulokset**: LLM-malli auttaa tulkitsemaan tietokannan hakutuloksia, löytämään parhaat vaihtoehdot ”perheystävällinen”-, ”uima-allas”- ja ”Honolulu”-kriteerien perusteella sekä muotoilemaan vastauksen luonnollisella kielellä. Mikä tärkeintä, vastaus viittaa verkkosivuston luettelossa oleviin oikeisiin hotelleihin, eikä sisällä keksittyjä tietoja.

5. **Tekoälyagentin vuorovaikutus**: Koska NLWeb toimii MCP-palvelimena, ulkoinen tekoälymatka-agentti voi myös muodostaa yhteyden tämän verkkosivuston NLWeb-instanssiin. Tekoälyagentti voi sitten käyttää `ask`-MCP-menetelmää kysyäkseen suoraan verkkosivustolta: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instanssi käsittelisi pyynnön hyödyntäen ravintolatietokantaansa (jos sellainen on ladattu) ja palauttaisi rakenteisen JSON-vastauksen.

### Lisää kysymyksiä MCP:stä, A2A:sta tai NLWebistä?

Liity [Microsoft Foundry Discord -palvelimelle](https://discord.com/invite/ATgtXmAS5D), niin voit tavata muita oppijoita, osallistua vastaanottoajoille ja saada vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Resurssit

- [MCP aloittelijoille](https://aka.ms/mcp-for-beginners)  
- [Agent Frameworkin MCP-työkalut](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Siirtyminen MCP SDK 2.x:ään](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repositorio](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Edellinen oppitunti

[Tekoälyagentit tuotantoympäristössä](../10-ai-agents-production/README.md)

## Seuraava oppitunti

[Kontekstisuunnittelu tekoälyagenteille](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->