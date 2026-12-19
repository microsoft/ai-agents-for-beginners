# Tekoälyagentit aloittelijoille – opas opiskeluun

Käytä tätä opasta käytännön tukena kurssin aikana. Sen tarkoitus ei ole
korvata oppitunteja. Se auttaa valitsemaan, mistä aloittaa, mihin kullakin
oppitunnilla kannattaa kiinnittää huomiota ja miten ideat yhdistetään pieneksi toimivaksi agenttidemoksi
.

Jos olet täällä ensimmäistä kertaa, aloita yksinkertaisesti:

1. Lue [Kurssin käyttöönotto](./00-course-setup/README.md).
2. Suorita oppitunnit 01–06 järjestyksessä.
3. Pidä mielessäsi yksi pieni demoidea oppiessasi.
4. Kysy jokaisen oppitunnin jälkeen: ”Mitä agenttini osaa nyt tehdä, mitä se ei osannut tehdä
   aiemmin?”

## Yksinkertainen demo mielessä pidettäväksi

Hyvä tapa oppia agenteista on seurata yhtä demoideaa koko kurssin ajan.

Esimerkkidemo: **kurssiapuriagentti**.

Käyttäjä kysyy:

> ”Haluan oppia, miten agentit käyttävät työkaluja. Etsi sopivat oppitunnit, tiivistä, mitä
> minun kannattaa lukea ensin, ja anna minulle lyhyt harjoitustehtävä.”

Tavallinen chatbot voi vastata sen perusteella, mitä se jo tietää. Agentti voi tehdä enemmän:

1. **Lukea tai hakea kurssin tiedostoista** sopivat oppitunnit.
2. **Käyttää työkaluja** oppituntien linkkien, esimerkkien tai tukimateriaalin hakemiseen.
3. **Suunnitella** lyhyen oppimispolun sen sijaan, että antaisi yhden pitkän vastauksen.
4. **Käyttää nykyisen keskustelun kontekstia** pysyäkseen keskittyneenä oppijan
   tavoitteeseen.
5. **Muistaa hyödyllisiä mieltymyksiä** jos sovellus tukee muistia.
6. **Näyttää jäljet, viittaukset tai lokit** jotta käyttäjä ymmärtää, mitä tapahtui.
7. **Soveltaa suojatoimia** ennen riskialttiisiin toimiin ryhtymistä tai arkaluonteisten tietojen käyttöä.

Palaa jokaista oppituntia opiskellessasi tähän demoon ja kysy: mitä uutta kyvykkyyttä
tämä oppitunti toisi siihen?

## Mitä olet rakentamassa

Kurssin lopussa sinun pitäisi pystyä selittämään ja rakentamaan agenttijärjestelmiä,
joissa yhdistyvät nämä osat:

| Osa | Merkitys selkokielellä | Demossa |
|------|------------------------|-------------|
| Malli | Päättelymoottori, joka tulkitsee käyttäjän pyynnön | Ymmärtää, että oppija haluaa oppitunteja työkalujen käytöstä |
| Työkalut | Funktiot, API:t, tiedostot, selaimet tai palvelut, joita agentti voi käyttää | Hakee tietoa repositoriosta tai noutaa oppituntien sisältöä |
| Tietämys | Vastauksen pohjana käytettävät asiakirjat tai tiedot | Kurssin README-tiedostot ja oppimateriaali |
| Konteksti | Tietoa, joka sisällytetään seuraavaan mallikutsuun | Käyttäjän tavoite ja työkalujen tulokset |
| Muisti | Myöhempää käyttöä varten tallennetut tiedot | Oppija pitää käytännönläheisistä Python-esimerkeistä |
| Suunnittelu | Laajemman tavoitteen pilkkominen pienempiin vaiheisiin | Etsi oppitunnit, tiivistä ne ja ehdota harjoitusta |
| Orkestrointi | Työn ohjaaminen työkalujen, vaiheiden tai agenttien välillä | Suunnittelija kutsuu hakutyökalua ja sen jälkeen tiivistäjää |
| Luottamus | Turvallisuus, tietoturva, arviointi ja havainnoitavuus | Kirjaa työkalukutsut ja kysyy ennen merkittäviä toimia |

## Mallit, palveluntarjoajat ja kirjautuminen

Useimmissa pilvipalvelua käyttävissä Python-esimerkeissä käytetään **Microsoft Agent Frameworkia (MAF)** ja mallin käyttöönottoa
`FoundryChatClient` - sekä mallin käyttöönottoa **Microsoft Foundry** -projektissa.
Agenttikoodi ja työkalut suoritetaan sovelluksessasi tai muistikirjan ytimessä; kutsuminen
`as_agent()` ei luo tallennettua Foundry-agenttia. Muutamalla oppitunnilla kutsutaan Azure
OpenAI:ta suoraan Responses API:n kautta, kun taas oppitunnilla 17 toimitaan paikallisesti
Foundry Localin avulla. Noudata kunkin oppitunnin edellytyksiä ja [Kurssin käyttöönotto -ohjeita](./00-course-setup/README.md).

Kirjaudu Foundryta varten sisään käyttäen `az login` samassa ympäristössä kuin Jupyter-
ydintäsi. Henkilökohtainen Microsoft-tili, johon kuuluu Azure-tilaus, käy;
et tarvitse työ- tai koulutiliä etkä uutta vuokraajaa. Foundry-projektin
on oltava valitussa vuokraajassa ja tilauksessa, ja sisäänkirjautuneella käyttäjällä on oltava
rooli **Foundry User** rooli (aiemmin nimeltään **Azure AI User**) tai vastaavat hallintatason
käyttöoikeudet projektiin. Kurssin käyttöönotto -ohjeissa selitetään vuokraajan valinta, valinnainen
`AZURE_TENANT_ID`, roolin määritys ja käyttöönoton tarkistus.

Kurssi lukitsee SDK:n keskeisten riippuvuuksien versiot tiedostossa [`requirements.txt`](../../requirements.txt).
Joillakin oppitunneilla on erilliset edellytykset. Esimerkiksi oppitunnin 11 työnkulku
esittelee saman prosessin sisäistä yhteistyötä eikä vaadi A2A SDK:ta; asenna
erikseen määritetyt [valinnaiset A2A-vaatimukset](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
vain silloin, kun muodostat yhteyden etäkäytössä olevaan A2A-agenttiin.

Valitse palveluntarjoaja oppitunnin ja ympäristösi perusteella:

- **Microsoft Foundry** — agenttikehyksen muistikirjojen ensisijainen pilvipalvelupolku.
- **Azure OpenAI** — käytössä suoraan tietyissä esimerkeissä; sen päätepiste- ja käyttöönotto-
  asetukset ovat erillään Foundry-projektin asetuksista.
- **Foundry Local** — suorittaa malleja laitteella OpenAI-yhteensopivan API:n kautta,
  ilman pilviprojektia. Katso [Kurssin käyttöönotto](./00-course-setup/README.md).
- **MiniMax** — valinnainen OpenAI-yhteensopiva palveluntarjoaja tiettyihin esimerkkeihin.

Kurssin esimerkeissä ei enää käytetä GitHub Modelsia, jonka toiminta päättyi heinäkuussa 2026 ja
joka ei tue Responses API:a. Vanhoissa julkaisutiedoissa saatetaan yhä mainita
siirtymä.

Kun vertailet **Foundryn prompt-agentteja**, **ylläpidettyjä agentteja**, ja valinnaista
**Microsoft Copilot -ajoympäristöä** , aloita [oppitunnin 02 agenttityyppien
yleiskatsauksesta](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Ajoympäristö on prompt-agentin toteutusvaihtoehto, ei erillinen agenttityyppi;
se on edelleen esiversio, eikä sitä suositella tuotantokäyttöön.

## Valitse oppimispolkusi

Voit käydä koko kurssin läpi järjestyksessä tai siirtyä polulle sen mukaan, mitä haluat
rakentaa.

| Jos tavoitteesi on... | Aloita tästä | Jatka näihin aiheisiin |
|-----------------------|------------|------------|
| Ymmärtää, mitä agentit ovat | 01, 02, 03 | 04, 05, 06 |
| Rakentaa työkaluja käyttävä agentti | 04 | 05, 07, 14 |
| Rakentaa RAG-pohjainen agentti | 05 | 04, 06, 12 |
| Suunnitella monivaiheisia työnkulkuja | 07 | 08, 09, 14 |
| Ymmärtää moniagenttijärjestelmiä | 08 | 07, 09, 11 |
| Valmistella agentteja tuotantokäyttöön | 06, 10 | 12, 13, 16, 18 |
| Ottaa agentteja käyttöön Foundryssa ja skaalata niitä | 10, 16 | 06, 13, 18 |
| Rakentaa paikallisia / offline-ensimmäisiä agentteja | 17 | 04, 05, 11 |
| Tutustua protokolliin ja selaimen automatisointiin | 11, 15 | 10, 18 |

Vinkki: jos agentit ovat sinulle uusi aihe, älä ohita oppitunteja 01–06. Niissä opit
sanaston, jota tarvitset kurssin loppuosassa.

## Opas oppitunti kerrallaan

| Oppitunti | Mitä opit | Kokeile tätä oppitunnin jälkeen |
|--------|----------------|---------------------------|
| [01 - Johdanto tekoälyagentteihin](./01-intro-to-ai-agents/README.md) | Mikä erottaa agentin yksinkertaisesta chatbotista. | Kuvaile demoideaasi agenttina, älä pelkkänä chat-sovelluksena. |
| [02 - Agenttikehykset](./02-explore-agentic-frameworks/README.md) | Miten kehykset tukevat malleja, työkaluja, tilaa ja työnkulkuja sekä miten Microsoftin agenttityypit eroavat toisistaan. | Valitse, tarvitseeko demosovelluksesi saman prosessin sisäisen agentin, tallennetun prompt-agentin, esiversiovaiheen ajoympäristön vai ylläpidetyn agentin. |
| [03 - Agenttien suunnittelumallit](./03-agentic-design-patterns/README.md) | Yleisiä malleja agenttien toiminnan suunnitteluun. | Luonnostele käyttäjän polku ennen koodin kirjoittamista. |
| [04 - Työkalujen käyttö](./04-tool-use/README.md) | Miten agentit kutsuvat työkaluja tietojen hakemiseen tai toimien suorittamiseen. | Määrittele yksi työkalu, jota demoagenttisi tarvitsisi. |
| [05 - Agenttinen RAG](./05-agentic-rag/README.md) | Miten haku perustaa agentin vastaukset asiakirjoihin tai tietoihin. | Päätä, mitä tietolähdettä demosovelluksesi pitäisi hakea. |
| [06 - Luotettavat agentit](./06-building-trustworthy-agents/README.md) | Miten lisätä suojatoimia, valvontaa ja turvallisempaa toimintaa. | Lisää sääntö sille, milloin agentin pitäisi ensin kysyä käyttäjältä. |
| [07 - Suunnittelun suunnittelu](./07-planning-design/README.md) | Miten agentit pilkkovat laajemmat tavoitteet pienempiin vaiheisiin. | Kirjoita kolmen vaiheen suunnitelma demopyynnöllesi. |
| [08 - Moniagenttien suunnittelu](./08-multi-agent/README.md) | Miten peräkkäiset riippuvuudet ja rinnakkainen fan-out-/fan-in-työnkulku koordinoivat erikoistuneita agentteja. | Päätä, voivatko agentit työskennellä itsenäisesti vai pitääkö yhden saada toisen tuloste. |
| [09 - Metakognitio](./09-metacognition/README.md) | Miten agentit voivat arvioida ja parantaa omaa tulostaan. | Lisää lopuksi itsearviointi ennen agentin vastausta. |
| [10 - Tekoälyagentit tuotannossa](./10-ai-agents-production/README.md) | Mitä muuttuu, kun agentti siirtyy demosta tuotantoon. | Luettele, mitä valvoisit: laatua, kustannuksia, viivettä ja virheitä. |
| [11 - Agenttiprotokollat](./11-agentic-protocols/README.md) | Miten MCP, A2A ja NLWeb yhdistävät agentteja työkaluihin, tietoihin ja muihin agentteihin. MCP-esimerkeissä käytetään nykyistä Python SDK:n 2.x-versiota; muistikirjan työnkulku toimii saman prosessin sisällä, ja etä-A2A-riippuvuudet ovat valinnaisia. | Tunnista, missä standardiprotokolla voisi yksinkertaistaa integrointia, ja erota paikallinen yhteistyö etä-A2A-viestinnästä. |
| [12 - Kontekstin suunnittelu](./12-context-engineering/README.md) | Miten konteksti valitaan, rajataan, eristetään ja sitä hallitaan. | Päätä, mikä kuuluu promptiin ja mikä kannattaa jättää pois. |
| [13 - Agentin muisti](./13-agent-memory/README.md) | Miten agentit voivat tallentaa hyödyllisiä tietoja vuorovaikutusten välillä. | Valitse yksi turvallinen mieltymys, jonka demosovellus voisi muistaa. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Agenttien ja työnkulkujen kehyskohtaiset rakennuspalikat sekä LangChain- ja/LangGraph-agenttien isännöinti Microsoft Foundryssa. | Yhdistä demon vaiheet kehyksen käsitteisiin. |
| [15 - Tietokonetta käyttävät agentit](./15-browser-use/README.md) | Miten agentit voivat käyttää selainta tai käyttöliittymää, myös tosielämän esimerkeissä, kuten Microsoft Project Opalissa. | Valitse yksi selaimessa suoritettava tehtävä, joka vaatii yhä käyttäjän vahvistuksen. |
| [16 - Skaalautuvien agenttien käyttöönotto](./16-deploying-scalable-agents/README.md) | Miten agentti viedään prototyypistä skaalautuvaan, havainnoitavaan tuotantokäyttöön Microsoft Foundryssa (ylläpidetyt agentit, mallien reititys, välimuisti, arviointitarkistukset ja savutestit). | Luettele tuotantoon siirtymiseen liittyvät asiat, joita demostasi vielä puuttuu: isännöinti, reititys, kustannukset ja arviointi. |
| [17 - Paikallisten tekoälyagenttien luominen](./17-creating-local-ai-agents/README.md) | Miten rakentaa paikallisuuteen perustuvia agentteja, jotka toimivat kokonaan omalla laitteellasi Foundry Localin ja Qwenin avulla (paikalliset työkalut, paikallinen RAG ja paikallinen MCP). | Päätä, mitkä demon osat pitäisi pitää yksityisinä ja suorittaa paikallisesti. |
| [18 - Tekoälyagenttien suojaaminen](./18-securing-ai-agents/README.md) | Miten agenttien toimista tehdään helpommin auditoitavia ja väärentämisen paljastavia. | Päätä, mitkä demon toiminnot pitäisi kirjata lokiin tai varustaa kuittauksella. |

## Käyttöönotettujen agenttien validointi savutesteillä

Kun otat agentin käyttöön (oppitunnin 16 mukaisesti), **savutesti** on edullisin ensimmäinen
tarkistus sen varmistamiseksi, että käyttöönotettu agentti todella vastaa. Tämä repo sisältää valmiit, suoritettavat
luettelot hakemistossa [tests/](./tests/README.md) oppituntien 01, 04, 05 ja 16 käyttöönotettaville agenteille; ne on liitetty
niihin
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub-
Actioniin. Suorita testit **Actions-** välilehdellä oppitunnin agentin käyttöönoton jälkeen.
Savutestit ovat ensimmäinen tarkistuspiste — offline- ja online-arviointi (oppitunneilla 10 ja 16)
kertoo, miten *hyvä* agentti on.

## Keskeiset ideat aloittelijaystävällisesti

### Työkalut

Työkalu on jotakin, jota agentti voi kutsua tehdäkseen mallin ulkopuolista työtä. Hyvällä työkalulla
on selkeä nimi ja rajattu tehtävä, tyypitetyt syötteet, ennustettava tuloste ja turvallinen tapa
käsitellä virheitä.

Kurssiapuridemon työkalu voisi olla esimerkiksi:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ja tietämys

RAG auttaa agenttia vastaamaan lähdemateriaalin perusteella arvailun sijaan. Tällä
kurssilla lähdemateriaalia voivat olla oppituntien README-tiedostot, koodiesimerkit tai oppitunneilla linkitetyt ulkoiset
resurssit.

Käytä RAG:ia, kun vastauksen pitäisi perustua asiakirjoihin, tietoihin tai ajantasaisiin
projektitiedostoihin.

### Suunnittelu

Suunnittelu on hyödyllistä, kun pyynnössä on useampi kuin yksi vaihe. Pidä suunnitelmat lyhyinä ja
riittävän selkeinä, jotta kehittäjä tai käyttäjä voi tarkastella niitä.

Demon suunnitelma voisi olla esimerkiksi:

1. Etsi oppitunteja, jotka liittyvät työkalujen käyttöön.
2. Tiivistä tärkeimmät oppitunnit.
3. Suosittele yhtä harjoitustehtävää.

### Konteksti

Konteksti on se, mitä malli näkee juuri nyt. Liian vähäinen konteksti voi saada agentin
sivuuttamaan tärkeitä yksityiskohtia. Liian suuri määrä kontekstia voi hidastaa agenttia, lisätä kustannuksia
tai tehdä siitä alttiimman sekaannuksille.

Hyvä kontekstin suunnittelu tarkoittaa, että seuraavaa mallikutsua varten valitaan oikeat
tiedot.

### Muisti

Muistiin tallennetaan tietoa myöhempää käyttöä varten. Älä tallenna kaikkea. Tallenna tietoa
vain, jos siitä on hyötyä, se on turvallista ja se on helppo päivittää tai poistaa.

Esimerkiksi tieto ”oppija pitää Python-esimerkeistä” voi olla hyödyllinen.
Arkaluonteisten henkilötietojen muistaminen ei yleensä ole.

### Arviointi ja havainnoitavuus

Arvioinnissa kysytään: toimiko agentti oikein?

Havainnoitavuudessa kysytään: näemmekö, miten se tapahtui?

Tuotantokäytössä olevien agenttien kohdalla seuraa mallikutsuja, työkalukutsuja, haettua kontekstia,
viivettä, kustannuksia, virheitä ja käyttäjäpalautetta.

### Luottamus ja tietoturva

Luotettavat agentit tarvitsevat muutakin kuin hyödyllisen kehotteen. Käytä vähimpien oikeuksien periaatetta noudattavia työkaluja,
ihmisen hyväksyntää merkittäviin toimiin, tarvittaessa tietojen peittämistä sekä lokeja tai
tositteita toimista, jotka on voitava auditoida.

## 15 minuutin kertausrutiini

Käytä tätä rutiinia jokaisen oppitunnin jälkeen:

1. **Tiivistä oppitunti yhteen lauseeseen.**
2. **Nimeä agentin uusi kyvykkyys.** Esimerkiksi työkalujen käyttö, tiedonhaku,
   suunnittelu, muisti, havainnoitavuus tai tietoturva.
3. **Lisää se kurssiavustajan demoon.** Mikä demossa muuttuu nyt?
4. **Etsi riski.** Mikä voisi mennä pieleen, jos tätä kyvykkyyttä käytetään väärin?
5. **Kirjoita yksi testikysymys.** Miten tarkistaisit, että agentti toimii hyvin?

## Pikatesti

Yritä vastata näihin kysymyksiin ennen kuin jatkat:

1. Mitä agentti voi tehdä itse, mitä tavallinen chatbot ei voi?
2. Mitä työkalua agenttisi tarvitsee ensimmäiseksi ja miksi?
3. Minkä tietolähteen tulisi toimia agentin vastauksen perustana?
4. Mitä kontekstia seuraavaan mallikutsuun tulisi sisällyttää?
5. Mitä agentin tulisi muistaa ja mitä sen tulisi välttää tallentamasta?
6. Milloin agentin tulisi pyytää ihmisen hyväksyntää?
7. Mitkä lokit, jäljet tai kuitit auttaisivat sinua myöhemmin agentin virheiden selvittämisessä tai auditoinnissa?

## Ehdotus lopputyöksi

Rakenna kurssin lopussa pieni agentti, joka auttaa oppijaa navigoimaan tässä
repositoriossa.

Vähimmäisversio:

- Ota käyttäjältä vastaan aihe.
- Etsi olennaisimmat oppitunnit.
- Tiivistä, mitä kannattaa lukea ensin.
- Ehdota yhtä käytännön harjoitustehtävää.
- Näytä, mitä oppituntitiedostoja tai linkkejä käytettiin.

Laajennettu versio:

- Muista oppijan suosima ohjelmointikieli.
- Laadi yksinkertainen suunnitelma ennen vastaamista.
- Lisää itsearviointivaihe ennen lopullista vastausta.
- Kirjaa työkalukutsut ja haetut lähteet lokiin.
- Pyydä vahvistus ennen selaimen avaamista tai käyttöliittymän automatisointitehtäviä.

Näin saat pienen mutta realistisen tavan harjoitella työkaluja, RAG:ia, suunnittelua,
kontekstia, muistia, havainnoitavuutta ja luottamusta yhdessä projektissa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->