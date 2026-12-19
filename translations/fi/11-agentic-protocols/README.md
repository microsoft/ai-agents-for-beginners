# Agenttiprotokollien käyttö (MCP, A2A ja NLWeb)

[![Agenttiprotokollat](../../../translated_images/fi/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

Tekoälyagenttien käytön yleistyessä kasvaa myös tarve protokollille, jotka varmistavat standardoinnin ja turvallisuuden sekä tukevat avointa innovointia. Tässä oppitunnissa käsittelemme kolmea protokollaa, joilla pyritään vastaamaan tähän tarpeeseen: Model Context Protocol (MCP), Agent to Agent (A2A) ja Natural Language Web (NLWeb).

## Johdanto

Tässä oppitunnissa käsittelemme seuraavia aiheita:

• Miten **MCP** mahdollistaa tekoälyagenttien pääsyn ulkoisiin työkaluihin ja tietoihin käyttäjien tehtävien suorittamista varten.

• Miten **A2A** mahdollistaa viestinnän ja yhteistyön eri tekoälyagenttien välillä.

• Miten **NLWeb** tuo luonnollisen kielen käyttöliittymät mille tahansa verkkosivustolle ja mahdollistaa tekoälyagenttien löytää sisältöä ja olla vuorovaikutuksessa sen kanssa.

## Oppimistavoitteet

• **Tunnista** MCP:n, A2A:n ja NLWebin keskeinen tarkoitus ja hyödyt tekoälyagenttien yhteydessä.

• **Selitä** miten kukin protokolla helpottaa viestintää ja vuorovaikutusta LLM-mallien, työkalujen ja muiden agenttien välillä.

• **Tunnista** kunkin protokollan oma rooli monimutkaisten agenttijärjestelmien rakentamisessa.

## Model Context Protocol

Model Context Protocol eli **Model Context Protocol (MCP)** on avoin standardi, joka tarjoaa sovelluksille standardoidun tavan välittää kontekstia ja työkaluja LLM-malleille. Tämä toimii eri tietolähteisiin ja työkaluihin yhdistävänä ”yleissovittimena”, johon tekoälyagentit voivat muodostaa yhteyden yhdenmukaisella tavalla.

Tarkastellaan MCP:n osia, sen etuja suoriin API-kutsuihin verrattuna sekä esimerkkiä siitä, miten tekoälyagentit voisivat käyttää MCP-palvelinta.

### MCP:n keskeiset osat

MCP toimii **asiakas-palvelin-arkkitehtuurilla** ja sen keskeisiä osia ovat:

• **Isännät** ovat LLM-sovelluksia (esimerkiksi VSCode-kaltainen koodieditori,) jotka aloittavat yhteydet MCP-palvelimeen.

• **Asiakkaat** ovat isäntäsovelluksen osia, jotka ylläpitävät yksi yhteen -yhteyksiä palvelimiin.

• **Palvelimet** ovat kevyitä ohjelmia, jotka tarjoavat tiettyjä toimintoja.

Protokollaan sisältyy kolme keskeistä primitiiviä eli MCP-palvelimen tarjoamaa toimintoa:

• **Työkalut**: Nämä ovat yksittäisiä toimintoja, joita tekoälyagentti voi kutsua suorittaakseen tehtävän. Esimerkiksi sääpalvelu voi tarjota ”hae sää” -työkalun tai verkkokauppapalvelin ”osta tuote” -työkalun. MCP-palvelimet ilmoittavat kunkin työkalun nimen, kuvauksen ja syötteen/ja tulosteen skeeman toimintojen luettelossaan.

• **Resurssit**: Nämä ovat vain luettavia tietoja tai asiakirjoja, joita MCP-palvelin voi tarjota ja jotka asiakkaat voivat noutaa tarpeen mukaan. Esimerkkejä ovat tiedostojen sisältö, tietokantatietueet ja lokitiedostot. Resurssit voivat olla tekstiä, (kuten koodia tai JSON-tietoja,) tai binäärimuotoisia, (kuten kuvia tai PDF-tiedostoja.).

• **Kehotteet**: Nämä ovat valmiita malleja, jotka tarjoavat ehdotettuja kehotteita ja mahdollistavat siten monimutkaisemmat työnkulut.

### MCP:n edut

MCP tarjoaa tekoälyagenteille merkittäviä etuja:

• **Dynaaminen työkalujen haku**: Agentit voivat saada palvelimelta dynaamisesti luettelon käytettävissä olevista työkaluista ja niiden kuvaukset. Tämä eroaa perinteisistä API-rajapinnoista, joiden integrointi vaatii usein staattista koodausta, joten kaikki API-muutokset edellyttävät koodin päivittämistä. MCP:n ”integroi kerran” -lähestymistapa lisää mukautuvuutta.

• **Yhteentoimivuus eri LLM-mallien välillä**: MCP toimii eri LLM-mallien kanssa, joten keskeisiä malleja voidaan vaihtaa suorituskyvyn arvioimiseksi ja parantamiseksi.

• **Standardoitu tietoturva**: MCP sisältää standardoidun todennusmenetelmän, mikä helpottaa käytön laajentamista lisättäessä pääsyä muihin MCP-palvelimiin. Tämä on yksinkertaisempaa kuin eri avainten ja todennustapojen hallinta useille perinteisille API-rajapinnoille.

### Esimerkki MCP:n käytöstä

![MCP-kaavio](../../../translated_images/fi/mcp-diagram.e4ca1cbd551444a1.webp)

Kuvittele, että käyttäjä haluaa varata lennon MCP:tä käyttävän tekoälyavustajan avulla.

1. **Yhteyden muodostaminen**: Tekoälyavustaja (MCP-asiakas) muodostaa yhteyden lentoyhtiön tarjoamaan MCP-palvelimeen.

2. **Työkalujen haku**: Asiakas kysyy lentoyhtiön MCP-palvelimelta: ”Mitä työkaluja on käytettävissä?” Palvelin vastaa esimerkiksi ”etsi lentoja” ja ”varaa lentoja” -työkaluilla.

3. **Työkalun kutsuminen**: Pyydät sitten tekoälyavustajaa: ”Etsi lento Portlandista Honoluluun.” LLM-malliaan käyttävä tekoälyavustaja päättelee, että sen on kutsuttava ”etsi lentoja” -työkalua, ja välittää tarvittavat parametrit, (lähtöpaikan ja määränpään,) MCP-palvelimelle.

4. **Suoritus ja vastaus**: MCP-palvelin toimii kääreenä ja tekee varsinaisen kutsun lentoyhtiön sisäiseen varaus-APIin. Sen jälkeen se vastaanottaa lentotiedot, (esimerkiksi JSON-tiedot,) ja lähettää ne takaisin tekoälyavustajalle.

5. **Jatkovuorovaikutus**: Tekoälyavustaja esittää lentovaihtoehdot. Kun olet valinnut lennon, avustaja voi kutsua saman MCP-palvelimen ”varaa lento” -työkalua ja viimeistellä varauksen.

## Agenttien välinen protokolla (A2A)

MCP keskittyy LLM-mallien yhdistämiseen työkaluihin, kun taas **Agent-to-Agent- eli (A2A) -protokolla** vie tätä pidemmälle mahdollistamalla eri tekoälyagenttien välisen viestinnän ja yhteistyön. A2A yhdistää eri organisaatioiden, ympäristöjen ja teknologiapinojen tekoälyagentteja yhteisen tehtävän suorittamiseksi.

Tarkastelemme A2A:n osia ja etuja sekä esimerkkiä sen soveltamisesta matkailusovelluksessamme.

Matka- [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) välittää viestejä agenttien välillä yhdessä Python-prosessissa. Se käyttää [kurssin vakiomääritystä](../00-course-setup/README.md), ei A2A-asiakasta eikä -palvelinta.

Jos haluat sen sijaan muodostaa yhteyden etäiseen A2A-agenttiin, asenna [valinnaiset A2A-riippuvuudet](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) samaan ympäristöön. Suorita tietovaraston juuresta komento `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Tämä asentaa Microsoftin esiversion `agent-framework-a2a` sovittimen ja yhteensopivan `a2a-sdk` protokollakirjaston. Katso [Yhdistä A2A-agenttiin](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) asiakasesimerkki.

### A2A:n keskeiset osat

A2A:n tavoitteena on mahdollistaa agenttien välinen viestintä ja yhteistyö käyttäjän tehtävän osatehtävän suorittamiseksi. Protokollan jokainen osa edistää tätä:

#### Agenttikortti

Kuten MCP-palvelin jakaa luettelon työkaluista, agenttikortti sisältää seuraavat tiedot:
- Agentin nimi.
- Yleiskuvaus **suoritettavista tehtävistä** .
- Luettelo **tietyistä taidoista** kuvauksineen, jotta muut agentit (tai jopa ihmiset) ymmärtävät, milloin ja miksi kyseistä agenttia kannattaa kutsua.
- Agentin **nykyinen päätepisteen URL-osoite** .
- Agentin **versio** ja **toiminnot,** kuten vastausten suoratoisto ja push-ilmoitukset.

#### Agentin suorittaja

Agentin suorittaja vastaa siitä, että **käyttäjän keskustelun konteksti välitetään etäagentille;**, etäagentti tarvitsee sen ymmärtääkseen suoritettavan tehtävän. A2A-palvelimessa agentti käyttää omaa suurta kielimalliaan ((LLM)) saapuvien pyyntöjen jäsentämiseen ja tehtävien suorittamiseen omilla sisäisillä työkaluillaan.

#### Artefakti

Kun etäagentti on suorittanut pyydetyn tehtävän, sen työn tuloksena luodaan artefakti. Artefakti **sisältää agentin työn tuloksen,**, sen **kuvauksen, mitä saatiin valmiiksi,**, sekä **tekstikontekstin,** joka välitetään protokollan kautta. Kun artefakti on lähetetty, yhteys etäagenttiin suljetaan, kunnes sitä tarvitaan uudelleen.

#### Tapahtumajono

Tätä osaa käytetään **päivitysten käsittelyyn ja viestien välittämiseen.**. Se on erityisen tärkeä tuotantoympäristöissä agenttijärjestelmien yhteyden ylläpitämiseksi, kunnes tehtävä on valmis. Tämä on tärkeää etenkin silloin, kun tehtävän suorittaminen voi kestää pitkään.

### A2A:n edut

• **Tehostettu yhteistyö**: Sen avulla eri toimittajien ja alustojen agentit voivat olla vuorovaikutuksessa, jakaa kontekstia ja tehdä yhteistyötä. Tämä mahdollistaa saumattoman automaation järjestelmien välillä, jotka ovat perinteisesti olleet erillään.

• **Joustavuus mallin valinnassa**: Kukin A2A-agentti voi valita pyyntöjensä käsittelyyn käyttämänsä LLM-mallin, jolloin kullekin agentille voidaan valita optimoitu tai hienosäädetty malli. Tämä eroaa joistakin MCP-skenaarioista, joissa käytössä on yksi LLM-yhteys.

• **Sisäänrakennettu todennus**: Todennus on integroitu suoraan A2A-protokollaan, mikä tarjoaa vankan tietoturvakehyksen agenttien väliseen vuorovaikutukseen.

### Esimerkki A2A:n käytöstä

![A2A-kaavio](../../../translated_images/fi/A2A-Diagram.8666928d648acc26.webp)

Laajennetaan matkavarauksen esimerkkiä, mutta käytetään tällä kertaa A2A:ta.

1. **Käyttäjän pyyntö moniagenttijärjestelmälle**: Käyttäjä on vuorovaikutuksessa ”Matkatoimisto”-nimisen A2A-asiakasagentin kanssa,/esimerkiksi pyytämällä: ”Varaa ensi viikoksi koko matka Honoluluun: lennot, hotelli ja vuokra-auto.”

2. **Matkatoimiston suorittama orkestrointi**: Matkatoimisto vastaanottaa tämän monimutkaisen pyynnön. Se päättelee LLM-mallinsa avulla tehtävän vaatimukset ja sen, että sen on oltava yhteydessä muihin erikoistuneisiin agentteihin.

3. **Agenttien välinen viestintä**: Matkatoimisto käyttää sitten A2A-protokollaa yhteyden muodostamiseen jatkoketjun agenteille, kuten eri yritysten kehittämille ”Lentoyhtiöagentille”, ”Hotelliagentille” ja ”Autovuokraamoagentille”.

4. **Delegoitujen tehtävien suoritus**: Matkatoimisto lähettää näille erikoistuneille agenteille yksittäisiä tehtäviä, (kuten ”Etsi lentoja Honoluluun”, ”Varaa hotelli” ja ”Vuokraa auto”). Kukin erikoistunut agentti käyttää omaa LLM-malliaan ja omia työkalujaan, (jotka voivat itsekin olla MCP-palvelimia,)ja suorittaa oman osuutensa varauksesta.

5. **Koottu vastaus**: Kun kaikki jatkoketjun agentit ovat suorittaneet tehtävänsä, Matkatoimisto kokoaa tulokset, (kuten lentotiedot, hotellivarauksen vahvistuksen ja autonvuokrausvarauksen,) ja lähettää käyttäjälle kattavan keskustelumuotoisen vastauksen.

## Luonnollisen kielen verkko (NLWeb)

Verkkosivustot ovat jo pitkään olleet käyttäjien ensisijainen tapa käyttää tietoja ja sisältöä internetissä.

Tarkastellaan NLWebin eri osia ja etuja sekä esimerkkiä siitä, miten NLWeb toimii matkailusovelluksessamme.

### NLWebin osat

- **NLWeb-sovellus (Ydinpalvelun koodi)**: Järjestelmä, joka käsittelee luonnollisen kielen kyselyitä. Se yhdistää alustan eri osat vastausten muodostamista varten. Sitä voi ajatella verkkosivuston luonnollisen kielen ominaisuuksia käyttävänä **moottorina,** .

- **NLWeb-protokolla**: Tämä on **luonnollisen kielen vuorovaikutuksen perussäännöstö** verkkosivuston kanssa. Se palauttaa vastaukset JSON-muodossa, (usein Schema.orgia käyttäen.)Sen tarkoituksena on luoda yksinkertainen perusta ”tekoälyverkolle”, samalla tavoin kuin HTML mahdollisti asiakirjojen jakamisen verkossa.

- **MCP-palvelin (Model Context Protocol -päätepiste)**: Jokainen NLWeb-toteutus toimii myös **MCP-palvelimena.**. Tämä tarkoittaa, että se voi **jakaa työkaluja, (kuten ”kysy”-menetelmän,) ja tietoja** muiden tekoälyjärjestelmien kanssa. Käytännössä tämä tekee verkkosivuston sisällöstä ja toiminnoista tekoälyagenttien käytettävissä ja liittää sivuston osaksi laajempaa ”agenttiekosysteemiä”.

- **Upotusmallit**: Näitä malleja käytetään **muuntamaan verkkosivuston sisältö numeerisiksi esityksiksi eli vektoreiksi,** (upotuksiksi,). Vektorit kuvaavat merkityksiä tavalla, jota tietokoneet voivat vertailla ja hakea. Ne tallennetaan erityiseen tietokantaan, ja käyttäjät voivat valita haluamansa upotusmallin.

- **Vektoritietokanta (Hakumekanismi)**: Tämä tietokanta **tallentaa verkkosivuston sisällön upotukset.**. Kun joku esittää kysymyksen, NLWeb etsii vektoritietokannasta nopeasti olennaisimmat tiedot. Se palauttaa nopeasti luettelon mahdollisista vastauksista samankaltaisuuden mukaiseen järjestykseen lajiteltuna. NLWeb toimii erilaisten vektoritallennusjärjestelmien, kuten Qdrantin, Snowflaken, Milvuksen, Azure AI Searchin ja Elasticsearchin, kanssa.

### NLWeb käytännössä

![NLWeb](../../../translated_images/fi/nlweb-diagram.c1e2390b310e5fe4.webp)

Tarkastellaan taas matkavaraussivustoamme, mutta tällä kertaa NLWebin avulla toteutettuna.

1. **Tietojen lataaminen**: Matkailusivuston nykyiset tuotekatalogit, (kuten lentoluettelot, hotellien kuvaukset ja matkapakettien tiedot,) muotoillaan Schema.orgin avulla tai ladataan RSS-syötteistä. NLWebin työkalut ottavat nämä rakenteiset tiedot, luovat upotukset ja tallentavat ne paikalliseen tai etäiseen vektoritietokantaan.

2. **Luonnollisen kielen kysely (Ihminen)**: Käyttäjä siirtyy verkkosivustolle ja valikoissa liikkumisen sijaan kirjoittaa keskustelukäyttöliittymään: ”Etsi minulle perheystävällinen hotelli Honolulusta, jossa on uima-allas ensi viikolle.”

3. **NLWebin käsittely**: NLWeb-sovellus vastaanottaa kyselyn. Se lähettää kyselyn LLM-mallille tulkittavaksi ja etsii samalla vektoritietokannastaan sopivia hotellitietoja.

4. **Tarkat tulokset**: LLM-malli auttaa tulkitsemaan tietokannan hakutuloksia, tunnistamaan parhaat osumat ”perheystävällinen”, ”uima-allas” ja ”Honolulu” -ehtojen perusteella sekä muotoilemaan vastauksen luonnollisella kielellä. Olennaista on, että vastaus viittaa sivuston luettelossa oleviin todellisiin hotelleihin eikä keksi tietoja.

5. **Tekoälyagentin vuorovaikutus**: Koska NLWeb toimii MCP-palvelimena, ulkoinen tekoälymatka-agentti voi myös muodostaa yhteyden tämän verkkosivuston NLWeb-instanssiin. Tekoälyagentti voi sitten käyttää `ask` MCP-menetelmää kyselyn lähettämiseen suoraan verkkosivustolle: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instanssi käsittelisi kyselyn hyödyntäen ravintolatietokantaansa, (jos sellainen on ladattu,)ja palauttaisi rakenteisen JSON-vastauksen.

### Onko sinulla lisää kysymyksiä MCP:stä,/A2A:sta/tai NLWebistä?

Liity [Microsoft Foundry Discord -palvelimeen](https://discord.com/invite/ATgtXmAS5D) ja tapaa muita oppijoita, osallistu vastaanottoajoille ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Resurssit

- [MCP aloittelijoille](https://aka.ms/mcp-for-beginners)  
- [Agent Frameworkin MCP-työkalut](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Siirry MCP SDK 2.x -versioon](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repositorio](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Edellinen oppitunti

[Tekoälyagentit tuotantokäytössä](../10-ai-agents-production/README.md)

## Seuraava oppitunti

[Tekoälyagenttien kontekstisuunnittelu](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->