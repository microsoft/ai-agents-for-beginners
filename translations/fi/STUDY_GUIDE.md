# Tekoälyagentit aloittelijoille – opinto-opas

Käytä tätä opasta käytännön apuna kurssin edetessä. Sitä
ei ole tarkoitettu korvaamaan oppitunteja. Se auttaa sinua päättämään, mistä aloittaa, mitä
kullakin oppitunnilla kannattaa etsiä ja miten ideat yhdistetään pieneksi toimivaksi agentti-
demoksi.

Jos olet täällä ensimmäistä kertaa, aloita yksinkertaisesti:

1. Lue [Kurssin käyttöönotto](./00-course-setup/README.md).
2. Suorita oppitunnit 01–06 järjestyksessä.
3. Pidä oppiessasi mielessä yksi pieni demoidea.
4. Kysy jokaisen oppitunnin jälkeen: ”Mitä agenttini osaa nyt, mitä se ei osannut
   aiemmin?”

## Yksinkertainen demo mielessä pidettäväksi

Hyvä tapa oppia agenteista on seurata yhtä demoideaa koko kurssin ajan.

Esimerkkidemo: **kurssin apuagentti**.

Käyttäjä kysyy:

> ”Haluan oppia, miten agentit käyttävät työkaluja. Etsi oikeat oppitunnit, tiivistä, mitä
> minun kannattaa lukea ensin, ja anna lyhyt harjoitustehtävä.”

Tavallinen keskustelubotti voi vastata ennestään tietämänsä perusteella. Agentti pystyy enempään:

1. **Lukea kurssin tiedostoja tai hakea niistä** löytääkseen oikeat oppitunnit.
2. **Käyttää työkaluja** oppituntilinkkien, esimerkkien tai tukimateriaalin hakemiseen.
3. **Suunnitella** lyhyen oppimispolun sen sijaan, että antaisi yhden pitkän vastauksen.
4. **Hyödyntää kontekstia** nykyisestä keskustelusta pysyäkseen keskittyneenä oppijan
   tavoitteeseen.
5. **Muistaa hyödyllisiä mieltymyksiä** jos sovellus tukee muistia.
6. **Näyttää suoritusjälkiä, lähdeviitteitä tai lokeja** jotta käyttäjä ymmärtää, mitä tapahtui.
7. **Soveltaa turvarajoituksia** ennen riskialttiita toimia tai arkaluonteisten tietojen käyttöä.

Palaa tähän demoon jokaisen oppitunnin aikana ja kysy: minkä uuden kyvyn
tämä oppitunti lisäisi?

## Mitä olet rakentamassa

Kurssin lopussa sinun pitäisi osata selittää ja rakentaa agenttijärjestelmiä,
jotka yhdistävät nämä osat:

| Osa | Merkitys selkokielellä | Demossa |
|------|------------------------|-------------|
| Malli | Päättelymoottori, joka tulkitsee käyttäjän pyynnön | Ymmärtää, että oppija haluaa oppitunteja työkalujen käytöstä |
| Työkalut | Funktiot, API-rajapinnat, tiedostot, selaimet tai palvelut, joita agentti voi käyttää | Hakee repositoriosta tai noutaa oppituntien sisältöä |
| Tietopohja | Asiakirjat tai data, joihin vastaus perustetaan | Kurssin README-tiedostot ja oppituntien materiaalit |
| Konteksti | Seuraavaan mallikutsuun sisällytetyt tiedot | Käyttäjän tavoite ja työkalujen tulokset |
| Muisti | Myöhempää käyttöä varten tallennetut tiedot | Oppija suosii käytännönläheisiä Python-esimerkkejä |
| Suunnittelu | Suuremman tavoitteen jakaminen pienempiin vaiheisiin | Etsi oppitunnit, tiivistä ne ja ehdota harjoitusta |
| Orkestrointi | Työn ohjaaminen työkalujen, vaiheiden tai agenttien välillä | Suunnittelija kutsuu ensin hakutyökalua ja sitten tiivistäjää |
| Luottamus | Turvallisuus, tietoturva, arviointi ja havainnoitavuus | Kirjaa työkalukutsut ja kysyy ennen merkittäviä toimia |

## Mallit, palveluntarjoajat ja kirjautuminen

Useimmissa pilvessä toimivissa Python-esimerkeissä käytetään **Microsoft Agent Framework (MAF)** -kehystä yhdessä seuraavan kanssa:
`FoundryChatClient` sekä mallin käyttöönottoa **Microsoft Foundry** -projektissa.
Agentin koodi ja työkalut toimivat sovelluksessasi tai muistikirjan kernelissä;
`as_agent()` -kutsu ei luo tallennettua Foundry-agenttia. Muutamilla oppitunneilla kutsutaan Azure
OpenAI -palvelua suoraan Responses API:n kautta, kun taas oppitunti 17 suoritetaan paikallisesti
Foundry Local -ympäristössä. Noudata kunkin oppitunnin esitietovaatimuksia sekä ohjetta [Kurssin käyttöönotto](./00-course-setup/README.md).

Kirjaudu Foundryyn komennolla `az login` samassa ympäristössä kuin Jupyter
kernel. Henkilökohtaista Microsoft-tiliä, jolla on Azure-tilaus, tuetaan;
et tarvitse työpaikan tai oppilaitoksen tiliä tai uutta tenantia. Foundry-projektin
on oltava valitussa tenantissa ja tilauksessa, ja kirjautuneella käyttäjällä on oltava
projektissa **Foundry User** -rooli (aiemmin **Azure AI User**) tai vastaavat datatason
käyttöoikeudet. Kurssin käyttöönotto -ohjeessa selitetään tenantin valinta, valinnainen
`AZURE_TENANT_ID`, roolin määritys ja käyttöönoton varmistaminen.

Kurssin keskeisten SDK-riippuvuuksien versiot on lukittu tiedostossa [`requirements.txt`](../../requirements.txt).
Joillakin oppitunneilla on erillisiä esitietovaatimuksia. Esimerkiksi oppitunnin 11 työnkulku
havainnollistaa prosessin sisäistä yhteistyötä eikä vaadi A2A SDK:ta; asenna
erikseen versiolukitut [valinnaiset A2A-riippuvuudet](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
vain, kun muodostat yhteyden etä-A2A-agenttiin.

Valitse palveluntarjoaja oppitunnin ja ympäristösi mukaan:

- **Microsoft Foundry** — agent-framework-muistikirjojen ensisijainen pilvivaihtoehto.
- **Azure OpenAI** — tietyt esimerkit käyttävät sitä suoraan; sen päätepiste- ja käyttöönottoasetukset
  ovat erillään Foundry-projektin asetuksista.
- **Foundry Local** — suorittaa malleja laitteessa OpenAI-yhteensopivan API:n kautta
  ilman pilviprojektia. Katso [Kurssin käyttöönotto](./00-course-setup/README.md).
- **MiniMax** — valinnainen OpenAI-yhteensopiva palveluntarjoaja tietyille esimerkeille.

Kurssin esimerkit eivät enää käytä GitHub Models -palvelua, joka poistui käytöstä heinäkuussa 2026
eikä tue Responses API:a. Vanhoissa julkaisutiedoissa saatetaan edelleen mainita
siirtyminen.

Jos haluat vertailla seuraavia: **Foundry-kehoteagentit**, **isännöidyt agentit**, ja valinnainen
**Microsoft Copilot harness** -suoritusympäristö, aloita tästä: [oppitunnin 02 agenttityyppien
yleiskatsaus](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness on kehoteagentin suoritusympäristövaihtoehto, ei erillinen agenttityyppi;
se on edelleen esikatseluvaiheessa eikä sitä suositella tuotantokäyttöön.

## Valitse oppimispolkusi

Voit suorittaa koko kurssin järjestyksessä tai siirtyä polulle sen mukaan, mitä haluat
rakentaa.

| Jos tavoitteenasi on... | Aloita näistä | Opiskele sitten |
|-----------------------|------------|------------|
| Ymmärtää, mitä agentit ovat | 01, 02, 03 | 04, 05, 06 |
| Rakentaa työkaluja käyttävä agentti | 04 | 05, 07, 14 |
| Rakentaa RAG-pohjainen agentti | 05 | 04, 06, 12 |
| Suunnitella monivaiheisia työnkulkuja | 07 | 08, 09, 14 |
| Ymmärtää usean agentin järjestelmiä | 08 | 07, 09, 11 |
| Valmistella agentteja tuotantoon | 06, 10 | 12, 13, 16, 18 |
| Ottaa agentteja käyttöön ja skaalata niitä Foundryssa | 10, 16 | 06, 13, 18 |
| Rakentaa paikallisia / ensisijaisesti offline-tilassa toimivia agentteja | 17 | 04, 05, 11 |
| Tutustua protokolliin ja selainautomaatioon | 11, 15 | 10, 18 |

Vinkki: jos agentit ovat sinulle uusia, älä ohita oppitunteja 01–06. Niistä saat
sanaston, jota tarvitset kurssin loppuosassa.

## Oppituntikohtainen opas

| Oppitunti | Mitä opit | Kokeile tätä oppitunnin jälkeen |
|--------|----------------|---------------------------|
| [01 - Johdatus tekoälyagentteihin](./01-intro-to-ai-agents/README.md) | Mikä erottaa agentin tavallisesta keskustelubotista. | Kuvaile demoideasi agenttina, ei vain keskustelusovelluksena. |
| [02 - Agenttikehykset](./02-explore-agentic-frameworks/README.md) | Miten kehykset auttavat mallien, työkalujen, tilan ja työnkulkujen kanssa sekä miten Microsoftin agenttityypit eroavat toisistaan. | Valitse, tarvitseeko demosi prosessin sisäisen agentin, tallennetun kehoteagentin, esikatseluvaiheessa olevan harness-suoritusympäristön vai isännöidyn agentin. |
| [03 - Agenttien suunnittelumallit](./03-agentic-design-patterns/README.md) | Yleisiä malleja agenttien toiminnan suunnitteluun. | Hahmottele käyttäjän polku ennen koodin kirjoittamista. |
| [04 - Työkalujen käyttö](./04-tool-use/README.md) | Miten agentit kutsuvat työkaluja tiedon hakemiseksi tai toimintojen suorittamiseksi. | Määrittele yksi työkalu, jonka demoagenttisi tarvitsisi. |
| [05 - Agenttipohjainen RAG](./05-agentic-rag/README.md) | Miten tiedonhaku perustaa agentin vastaukset asiakirjoihin tai dataan. | Päätä, mistä tietolähteestä demosi pitäisi hakea. |
| [06 - Luotettavat agentit](./06-building-trustworthy-agents/README.md) | Miten lisätä turvarajoituksia, valvontaa ja turvallisempaa toimintaa. | Lisää yksi sääntö siitä, milloin agentin pitää kysyä ensin käyttäjältä. |
| [07 - Suunnittelun suunnittelumallit](./07-planning-design/README.md) | Miten agentit jakavat suuremmat tavoitteet pienempiin vaiheisiin. | Kirjoita kolmivaiheinen suunnitelma demosi pyynnölle. |
| [08 - Usean agentin järjestelmien suunnittelu](./08-multi-agent/README.md) | Miten peräkkäiset riippuvuudet ja rinnakkaiset haarautumis-/yhdistämistyönkulut koordinoivat erikoistuneita agentteja. | Päätä, voivatko agentit toimia itsenäisesti vai pitääkö yhden saada toisen tulos. |
| [09 - Metakognitio](./09-metacognition/README.md) | Miten agentit voivat tarkistaa ja parantaa omia tuotoksiaan. | Lisää lopullinen itsetarkistus ennen agentin vastausta. |
| [10 - Tekoälyagentit tuotannossa](./10-ai-agents-production/README.md) | Mikä muuttuu, kun agentti siirtyy demosta tuotantoon. | Listaa, mitä seuraisit: laatu, kustannukset, viive ja virheet. |
| [11 - Agenttiprotokollat](./11-agentic-protocols/README.md) | Miten MCP, A2A ja NLWeb yhdistävät agentit työkaluihin, dataan ja muihin agentteihin. MCP-esimerkit käyttävät nykyistä 2.x Python SDK:ta; muistikirjan työnkulku toimii prosessin sisällä, ja etä-A2A-riippuvuudet ovat valinnaisia. | Tunnista, missä vakioprotokolla voisi yksinkertaistaa integraatiota, ja erota paikallinen yhteistyö etä-A2A-viestinnästä. |
| [12 - Kontekstin suunnittelu](./12-context-engineering/README.md) | Miten kontekstia valitaan, rajataan, eristetään ja hallitaan. | Päätä, mitä kehotteeseen kuuluu ja mitä siitä pitäisi jättää pois. |
| [13 - Agentin muisti](./13-agent-memory/README.md) | Miten agentit voivat tallentaa hyödyllistä tietoa vuorovaikutuskertojen välillä. | Valitse yksi turvallinen mieltymys, jonka demosi voisi muistaa. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Kehyskohtaiset rakennusosat agenteille ja työnkuluille sekä LangChain/LangGraph-agenttien isännöinti Microsoft Foundryssa. | Yhdistä demosi vaiheet kehyksen käsitteisiin. |
| [15 - Tietokonetta käyttävät agentit](./15-browser-use/README.md) | Miten agentit voivat käyttää selainta tai käyttöliittymiä, mukaan lukien käytännön esimerkit kuten Microsoft Project Opal. | Valitse yksi selaintehtävä, jonka pitäisi edelleen vaatia käyttäjän vahvistus. |
| [16 - Skaalautuvien agenttien käyttöönotto](./16-deploying-scalable-agents/README.md) | Miten agentti viedään prototyypistä skaalautuvaan ja havainnoitavaan tuotantokäyttöön Microsoft Foundryssa (isännöidyt agentit, mallien reititys, välimuistitus, arviointiportit, savutestit). | Listaa tuotantoon liittyvät asiat, jotka demosi tarvitsee vielä: isännöinti, reititys, kustannukset ja arviointi. |
| [17 - Paikallisten tekoälyagenttien luominen](./17-creating-local-ai-agents/README.md) | Miten rakennetaan ensisijaisesti paikallisia agentteja, jotka toimivat kokonaan omalla koneellasi Foundry Localin ja Qwenin avulla (paikalliset työkalut, paikallinen RAG, paikallinen MCP). | Päätä, mitkä demosi osat pitäisi pitää yksityisinä ja suorittaa paikallisesti. |
| [18 - Tekoälyagenttien suojaaminen](./18-securing-ai-agents/README.md) | Miten agenttien toimista tehdään helpommin auditoitavia ja niiden peukaloinnista havaittavaa. | Päätä, mitkä demosi toimet pitäisi kirjata lokiin tai joista pitäisi tuottaa kuitti. |

## Käyttöönotettujen agenttien validointi savutesteillä

Kun otat agentin käyttöön (oppitunti 16), **savutesti** on edullisin ensimmäinen
tarkistus sen varmistamiseksi, että käyttöönotettu agentti todella vastaa. Tämä repositorio sisältää valmiiksi suoritettavia
testikokoelmia hakemistossa [tests/](./tests/README.md) oppituntien
01, 04, 05 ja 16 käyttöönotettaville agenteille. Ne on yhdistetty
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Actioniin. Suorita ne **Actions** -välilehdeltä oppitunnin agentin käyttöönoton jälkeen.
Savutestit ovat ensimmäinen tarkistusportti — offline- ja online-arviointi (oppitunnit 10 ja 16)
kertovat, kuinka *hyvä* agentti on.

## Keskeiset ideat aloittelijaystävällisesti

### Työkalut

Työkalu on jotain, mitä agentti voi kutsua tehdäkseen työtä mallin ulkopuolella. Hyvällä työkalulla
on selkeä nimi, rajattu tehtävä, tyypitetyt syötteet, ennakoitava tulos ja turvallinen tapa
käsitellä virhetilanteita.

Kurssin apuagenttidemossa työkalu voisi olla:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ja tietopohja

RAG auttaa agenttia vastaamaan lähdemateriaalin perusteella arvaamisen sijaan. Tällä
kurssilla lähdemateriaalia voisivat olla oppituntien README-tiedostot, koodiesimerkit tai ulkoiset
resurssit, joihin oppitunneilta linkitetään.

Käytä RAGia, kun vastauksen pitäisi perustua asiakirjoihin, dataan tai ajantasaisiin
projektitiedostoihin.

### Suunnittelu

Suunnittelu on hyödyllistä, kun pyynnössä on useampi kuin yksi vaihe. Pidä suunnitelmat lyhyinä ja
riittävän näkyvinä, jotta kehittäjä tai käyttäjä voi tarkistaa ne.

Demossa suunnitelma voisi olla:

1. Etsi työkalujen käyttöön liittyvät oppitunnit.
2. Tiivistä olennaisimmat oppitunnit.
3. Suosittele yhtä harjoitustehtävää.

### Konteksti

Konteksti on se, mitä malli näkee juuri nyt. Liian vähäinen konteksti voi saada agentin
sivuuttamaan tärkeitä yksityiskohtia. Liiallinen konteksti voi tehdä agentista hitaamman, kalliimman
tai helpommin sekoitettavan.

Hyvä kontekstin suunnittelu tarkoittaa oikeiden tietojen valitsemista seuraavaa malli-
kutsua varten.

### Muisti

Muisti on myöhempää käyttöä varten tallennettua tietoa. Älä tallenna kaikkea. Tallenna tietoa
vain, kun se on hyödyllistä, turvallista ja helppo päivittää tai poistaa.

Esimerkiksi tiedon ”oppija suosii Python-esimerkkejä” muistaminen voi olla hyödyllistä.
Arkaluonteisten henkilötietojen muistaminen ei yleensä ole.

### Arviointi ja havainnoitavuus

Arvioinnissa kysytään: toimiko agentti oikein?

Havainnoitavuudessa kysytään: näemmekö, miten se tapahtui?

Tuotantoagenttien kohdalla seuraa mallikutsuja, työkalukutsuja, haettua kontekstia,
viivettä, kustannuksia, virheitä ja käyttäjäpalautetta.

### Luottamus ja tietoturva

Luotettavat agentit tarvitsevat muutakin kuin hyödyllisen kehotteen. Käytä vähimpien oikeuksien työkaluja,
ihmisen hyväksyntää vaikuttaville toimille, tietojen peittämistä tarvittaessa sekä lokeja tai
kuitteja toimista, jotka on voitava auditoida.

## 15 minuutin kertausrutiini

Käytä tätä rutiinia jokaisen oppitunnin jälkeen:

1. **Tiivistä oppitunti yhteen virkkeeseen.**
2. **Nimeä agentin uusi kyvykkyys.** Esimerkiksi: työkalujen käyttö, tiedonhaku,
   suunnittelu, muisti, havainnoitavuus tai tietoturva.
3. **Lisää se kurssin apuagentin demoon.** Mikä demossa muuttuu nyt?
4. **Tunnista riski.** Mikä voisi mennä pieleen, jos tätä kyvykkyyttä käytetään väärin?
5. **Kirjoita yksi testikysymys.** Miten tarkistaisit, että agentti toimii hyvin?

## Pikatesti

Yritä vastata näihin kysymyksiin ennen kuin jatkat:

1. Mitä agentti voi tehdä, mitä tavallinen chatbot ei voi tehdä itsenäisesti?
2. Mitä työkalua agenttisi tarvitsee ensimmäiseksi ja miksi?
3. Minkä tietolähteen pitäisi perustella agentin vastaus?
4. Mitä kontekstia pitäisi sisällyttää seuraavaan mallikutsuun?
5. Mitä agentin pitäisi muistaa ja mitä sen pitäisi välttää tallentamasta?
6. Milloin agentin pitäisi pyytää ihmisen hyväksyntää?
7. Mitkä lokit, jäljet tai kuitit auttaisivat sinua myöhemmin virheiden selvittämisessä tai agentin auditoinnissa?

## Ehdotettu loppuharjoitus

Rakenna kurssin lopuksi pieni agentti, joka auttaa oppijaa tutustumaan tähän
tietovarastoon.

Vähimmäisversio:

- Hyväksyy käyttäjältä aiheen.
- Etsii aiheeseen liittyvimmät oppitunnit.
- Tiivistää, mitä kannattaa lukea ensin.
- Ehdottaa yhtä käytännön harjoitustehtävää.
- Näyttää, mitä oppituntitiedostoja tai linkkejä käytettiin.

Laajennettu versio:

- Muistaa oppijan suosiman ohjelmointikielen.
- Käyttää yksinkertaista suunnitelmaa ennen vastaamista.
- Lisää itsearviointivaiheen ennen lopullista vastausta.
- Kirjaa työkalukutsut ja haetut lähteet.
- Pyytää vahvistusta ennen selaimen avaamista tai käyttöliittymän automatisointitehtäviä.

Näin saat pienen mutta realistisen tavan harjoitella työkaluja, RAG:ia, suunnittelua,
kontekstia, muistia, havainnoitavuutta ja luottamusta yhdessä projektissa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->