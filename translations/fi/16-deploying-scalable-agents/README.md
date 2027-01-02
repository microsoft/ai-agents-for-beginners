# Skaalautuvien agenttien käyttöönotto Microsoft Foundryssa

![Skaalautuvien agenttien käyttöönotto](../../../translated_images/fi/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tähän asti kurssilla olet rakentanut agentteja, jotka toimivat kannettavassasi muistikirjan sisällä ja joita ohjaa `az login` ja muutama ympäristömuuttuja. Se on juuri oikea tapa oppia. Se ei kuitenkaan ole oikea tapa käyttää agenttia, johon tuhannet asiakkaat luottavat aamuyöllä kello kolmelta.

Tässä oppitunnissa käsitellään kuilua sen välillä, että ”se toimii omalla koneellani” ja että ”se toimii tuotannossa luotettavasti ja kohtuuhintaisesti”. Kuromme kuilun umpeen käyttämällä **Microsoft Foundrya** ja **Microsoft Foundry Agent Serviceä**, rakentamalla oikean asiakastukiagentin, jolla on työkalut, tiedonhaku, muisti, arviointi ja valvonta.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- ero **prototyyppiagentin** ja **käyttöönotetun agentin**, välillä sekä sitä, miksi siirtymässä on enimmäkseen kyse kaikesta siitä, mikä on *mallin* ympärillä.
- **Agenttien käyttöönottomallit** : asiakkaan isännöimät, palvelun isännöimät (isännöidyt agentit)sekä työnkulun ohjaamat agentit.
- Agentin **elinkaari** Microsoft Foundryssa – luominen, versiointi, käyttöönotto, arviointi, havainnointi ja käytöstä poistaminen.
- **Skaalausstrategiat**: mallien reititys, välimuistitus, samanaikaisuus ja tilaton rakenne.
- **Havainnoitavuus** OpenTelemetryn ja Foundryn jäljityksen avulla.
- **Kustannusten optimointi** mallin valinnan, reitityksen ja arviointiporttien avulla.
- **Yrityskäyttöön liittyvät näkökohdat**: hallinta, ihmisen hyväksyntä ja MCP-palvelimien turvallinen suorittaminen tuotannossa.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Valita sopivan käyttöönottomallin agentin käyttötapaukseen.
- Ottaa agentin käyttöön Microsoft Foundry Agent Servicessä niin, että se on versioitu, hallittu ja havainnoitavissa.
- Instrumentoida agentin jäljitystä varten ja kytkeä käyttöönottoputkeen arviointiputken, joka suoritetaan ennen jokaista julkaisua.
- Käyttää mallien reititystä ja välimuistia viiveen ja kustannusten hallintaan suuressa mittakaavassa.
- Lisätä suuren riskin toiminnoille ihmisen hyväksyntäportti ja integroida MCP-palvelin turvallisesti tuotantokäyttöön.

## Edellytykset

Tämä oppitunti edellyttää, että olet suorittanut aiemmat oppitunnit ja hallitset seuraavat asiat:

- Agenttien rakentaminen [Microsoft Agent Frameworkilla](../14-microsoft-agent-framework/README.md) (oppitunti 14).
- [Työkalujen käyttö](../04-tool-use/README.md) (oppitunti 4) sekä [agenttinen RAG](../05-agentic-rag/README.md) (oppitunti 5).
- [Agentin muisti](../13-agent-memory/README.md) (oppitunti 13) sekä [agenttiprotokollat / MCP](../11-agentic-protocols/README.md) (oppitunti 11).
- [Havainnoitavuus ja arviointi](../10-ai-agents-production/README.md) (oppitunti 10) — tämä oppitunti rakentuu suoraan sen varaan.

Tarvitset lisäksi seuraavat:

- Azure- **tilaus** ja **Microsoft Foundry -projekti** jossa on otettu käyttöön vähintään yksi keskustelumalli.
- Azure- **CLI** kirjautuneena projektin hakemistoon ja **Foundry User -rooli** projektissa. Noudata [kurssin asennus- ja kirjautumistarkistuksia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ja repositoriossa olevat paketit [`requirements.txt`](../../../requirements.txt).

Koko muistikirjaan riittää yksi käyttöönotto ja muistissa olevat käytäntötiedot. Jos haluat kokeilla kahta reititystasoa, määritä `AZURE_AI_SMALL_MODEL` ja `AZURE_AI_LARGE_MODEL` saman projektin todellisten käyttöönottokohteiden nimiksi, esimerkiksi `gpt-6-luna` pienen tason nimeksi ja `gpt-5-mini` suuren tason nimeksi. Tarkista [Foundryn mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ennen valintaa. Jos käytät valinnaista Azure AI Searchia, anna sekä `AZURE_SEARCH_SERVICE_ENDPOINT` että vain luku -oikeuksin varustettu kyselyavain kohteessa `AZURE_SEARCH_API_KEY`. Olemassa olevan indeksin (`contoso-policies`tai `AZURE_SEARCH_INDEX_NAME`) on sisällettävä haettavaa käytäntötekstiä ja palautettava se noudettavassa `content` kentässä. Muistikirja tekee kyselyitä indeksistä, mutta ei luo tai täytä sitä.

## Prototyypistä tuotantoon: mikä oikeastaan muuttuu

Prototyyppiagentilla ja tuotantoagentilla on sama perussilmukka – päättely, työkalujen kutsuminen ja vastaaminen. Muuttuu kaikki, mikä ympäröi tätä silmukkaa. Malli muodostaa ehkä 20 % tuotantoagentista; loput 80 % on sen operatiivista runkoa.

| Näkökulma | Prototyyppi | Tuotanto |
| --- | --- | --- |
| **Isännöinti** | Toimii muistikirjassa | Toimii isännöitynä palveluna, versioituna ja vaiheittain julkaistuna |
| **Identiteetti** | Oma `az login` käyttöoikeustunnuksesi | Hallittu identiteetti ja rajatut RBAC-oikeudet |
| **Tila** | Muistissa, katoaa uudelleenkäynnistyksessä | Ulkopuolelle (siirretty säikeiden tallennus, muistipalvelu) |
| **Virhetilanteet** | Näet jäljityksen | Uudelleenyritykset, varajärjestelyt, virheviestien jono ja hälytykset |
| **Kustannukset** | ”Se maksaa muutaman sentin” | Seurataan pyyntökohtaisesti, reititetään, välimuistitetaan ja budjetoidaan |
| **Laatu** | Arvioit tuloksen itse | Arvioidaan automaattisesti ennen jokaista julkaisua |
| **Luottamus** | Hyväksyt jokaisen toiminnon | Käytännöt ja ihmisen osallistuminen riskialttiissa toimissa |

Pidä tämä taulukko mielessä. Jokainen alla oleva osio liittyy yhteen sen riveistä.

## Agenttien käyttöönottomallit

Käytät kolmea mallia, usein yhdessä.

Vertaa ennen tuotantoajonaikaisen ympäristön valintaa [Microsoftin agenttityyppejä yhdellä silmäyksellä oppitunnissa 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Valitse Foundryn kehoteagentti, kun malli, ohjeet ja työkalut riittävät, tai isännöity agentti, kun tarvitset oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin. Kehoteagentti, jossa käytetään Microsoft Copilot -ajoympäristöä (esiversio) mahdollistaa hallitun monivaiheisen tiedosto-, työkalu- ja taitokäsittelyn, mutta Microsoft ei suosittele tätä esiversiota tuotantokuormille. Ajoympäristö on kehoteagentin ajonaikainen valinta, ei erillinen agenttityyppi.

### 1. Asiakkaan isännöimät agentit

Agenttiobjekti sijaitsee *sovelluksesi* prosessin sisällä. Koodisi kutsuu mallipalvelua suoraan, ja päättelysilmukka suoritetaan palvelussasi. Näin on toimittu kaikissa aiemmissa oppitunneissa.

- **Käytä tätä, kun** tarvitset silmukan täyden hallinnan, mukautettua väliohjelmistoa tai upotat agentin olemassa olevaan taustajärjestelmään.
- **Kompromissi**: vastaat itse skaalauksesta, tilasta ja vikasietoisuudesta.

### 2. Isännöidyt agentit (Foundry Agent Service)

Paketoi oma agenttikoodisi ja kehyksesi säilöön. Koodisi hallitsee päättelysilmukkaa ja orkestrointia; Foundry suorittaa säilön ja tarjoaa päätepisteen, identiteetin, skaalauksen ja havainnoitavuuden. Tämä eroaa kehoteagentista, jonka orkestrointia myös Foundry hallitsee.

- **Käytä tätä, kun** tarvitset oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin Foundryn hallinnoimassa isännöintiympäristössä.
- **Kompromissi**: ylläpidät edelleen agenttisi logiikkaa ja riippuvuuksia, vaikka Foundry hallinnoi isännöintiä.

### 3. Agenttien työnkulut

Useita agentteja (ja työkaluja) yhdistetään graafiksi, jossa on selkeä ohjausvirta – peräkkäisiä vaiheita, haarautumista, ihmisen hyväksyntäsolmuja sekä pysyviä tarkistuspisteitä, joista voidaan keskeytyksen jälkeen jatkaa. Tämä on Microsoft Agent Frameworkin **Workflows-** ominaisuus käytettynä käyttöönottolaajuisesti.

- **Käytä tätä, kun** yksi tehtävä jakautuu usealle erikoistuneelle agentille tai edellyttää hyväksyntävaihetta kesken työnkulun.
- **Kompromissi**: enemmän liikkuvia osia; edellyttää orkestrointitason havainnoitavuutta.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Agentin elinkaari Microsoft Foundryssa

Agentin käyttöönotto ei ole kertaluonteinen `push`. Se on silmukka ja muistuttaa paljon ohjelmiston julkaisusykliä, koska juuri siitä on kyse.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Keskeinen ajatus on peräisin kohteesta [oppitunti 10](../10-ai-agents-production/README.md): **offline-arviointi on portti, ei jälkikäteen lisättävä asia.** Uutta agenttiversiota ei julkaista, ellei se läpäise arviointikynnyksiäsi. Verkkovalvonta palauttaa sitten todellisen maailman virheet offline-testijoukkoosi. Siinä on koko silmukka.

## Skaalausstrategiat

Agentin skaalaus eroaa tilattoman verkkosovellusliittymän skaalauksesta, sillä jokainen pyyntö voi käynnistää useita kalliita malli- ja työkalukutsuja. Neljä tekniikkaa kattaa suurimman osan tarpeista.

**Tilaton pyyntöjen käsittely.** Älä säilytä käyttäjäkohtaista tilaa prosessisi muistissa. Tallenna keskustelusäikeet Foundryn säietallennukseen tai muistipalveluun, jotta mikä tahansa instanssi voi käsitellä minkä tahansa pyynnön. Näin skaalaus vaakasuunnassa onnistuu: lisää instansseja ilman istuntojen sitomista tiettyihin instansseihin.

**Mallien reititys.** Kaikki pyynnöt eivät vaadi kyvykkäintä (ja kalleinta) malliasi. Reititä yksinkertaiset pyynnöt – tarkoituksen luokittelu ja lyhyet faktavastaukset – pieneen, nopeaan malliin ja varaa suuri malli varsinaiseen päättelyyn. Foundryn **Model Router** voi tehdä tämän puolestasi, tai voit toteuttaa yksinkertaisen luokittelijan itse. Rakennat itse toteutetun version harjoituksessa.

**Vastausten välimuistitus.** Monet tukikyselyt ovat lähes samanlaisia (”miten vaihdan salasanani?”). Tallenna vastaukset yleisiin kysymyksiin välimuistiin ja tarjoa ne ilman mallin kutsumista. Jo maltillinen osumaprosentti pienentää merkittävästi kustannuksia ja viivettä.

**Samanaikaisuus ja ylikuormituksen hallinta.** Mallipalveluntarjoajilla on nopeusrajoituksia. Rajoita samanaikaisten pyyntöjen määrää, käytä uudelleenyrityksiä eksponentiaalisella viiveellä ja käsittele virheet hallitusti (jonossa oleva ”hoidamme asian” -vastaus on parempi kuin 500-virhe).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Havainnoitavuus tuotannossa

Et voi käyttää järjestelmää, jota et näe. Kuten oppitunnissa 10 käsiteltiin, Microsoft Agent Framework tuottaa **OpenTelemetry-** jäljityksiä natiivisti – jokaisesta mallikutsusta, työkalukutsusta ja orkestrointivaiheesta muodostuu span. Tuotannossa viet nämä spanit Microsoft Foundryyn (tai mihin tahansa OTel-yhteensopivaan taustajärjestelmään) jotta voit:

- Jäljittää yksittäisen asiakasvalituksen päästä päähän kaikkien malli- ja työkalukutsujen läpi.
- Seurata p50- ja/p95-viivettä ja pyyntökohtaisia kustannuksia ajan mittaan.
- Hälyttää virheiden määrän äkillisestä kasvusta ja kustannuspoikkeamista ennen kuin käyttäjäsi (tai talousosastosi) huomaavat ne.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Määritteet, kuten `customer.tier` ja `routed.model` muuttavat jäljitystietojen tulvan kysymyksiksi, joihin voi vastata (”reititetäänkö yritysasiakkaat liian usein pieneen malliin?”).

## Kustannusten optimointi

Tuotantoagenttien kustannukset määräytyvät pääasiassa tokenien mukaan. Kolme vaikutuskeinoa tärkeysjärjestyksessä:

1. **Valitse mallin koko oikein.** Pieni malli, joka läpäisee arviointiporttisi, on lähes aina edullisempi kuin suuri malli, joka myös läpäisee sen. Käytä arviointia siihen, että *osoitat* pienen mallin riittävän hyväksi sen sijaan, että valitsisit varmuuden vuoksi oletusarvoisesti suurimman mallin.
2. **Reititä monimutkaisuuden mukaan.** Kuten edellä: maksa suuren mallin hinta vain pyynnöistä, jotka edellyttävät suuren mallin päättelykykyä.
3. **Hyödynnä välimuistia tehokkaasti.** Halvin mallikutsu on se, jota ei koskaan tehdä.

Arviointiportit ja kustannusten hallinta ovat sama toimintatapa kahdesta näkökulmasta: arviointi kertoo *laadun vähimmäistason*, ja reititys sekä välimuistitus auttavat pysymään mahdollisimman lähellä tämän vähimmäistason *kustannuksia* .

## Yrityskäyttöönoton huomioitavat asiat

**Hallinta.** Isännöidyt agentit perivät Foundryn RBAC-oikeudet, sisällön turvallisuuden ja tarkastuslokit. Anna kullekin agentille hallittu identiteetti, jolla on vain tarvittavat vähimmät oikeudet – vain luku -oikeus tietämyskantaan, rajatut oikeudet tikettien käsittelyn APIin eikä mitään muuta.

**Ihmisen osallistuminen.** Joitakin toimia on liian merkityksellisiä automatisoitavaksi kokonaan – hyvityksen myöntäminen, tilin poistaminen tai asian siirtäminen lakiosastolle. Microsoft Agent Framework tukee **hyväksyntää edellyttäviä** työkaluja: agentti ehdottaa toimintoa, suoritus keskeytetään, ihminen hyväksyy tai hylkää ehdotuksen ja työnkulku jatkuu. Näit tämän perustoiminnon [oppitunnissa 6](../06-building-trustworthy-agents/README.md); tässä otat sen käyttöön.

**MCP tuotannossa.** [MCP](../11-agentic-protocols/README.md) antaa agentillesi mahdollisuuden käyttää ulkoisia työkaluja vakiomuotoisen rajapinnan kautta. Käsittele tuotannossa jokaista MCP-palvelinta epäluotettuna rajana: lukitse palvelinversio, suorita palvelin rajatulla identiteetillä, validoi sen tulosteet äläkä koskaan paljasta sille salaisuuksia. MCP-palvelin on riippuvuus, ja riippuvuudet paikataan, tarkastetaan ja niiden käyttöä rajoitetaan.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Nämä kolme kaaviota – kehitys, käyttöönotto ja ajonaikainen toiminta – kuvaavat samaa agenttia sen elinkaaren kolmessa vaiheessa. Seuraava harjoitus opastaa sinua sen rakentamisessa.

## Käytännön harjoitus: tuotantovalmis asiakastukiagentti

Avaa [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ja käy se alusta loppuun. Kokoat yhteen **Contoson asiakastukiagentin** ja liität mukaan kaikki tuotantokäytön huomioitavat asiat:

1. **Työkalukutsut** – tilauksen tilan tarkistaminen ja tukitikettien avaaminen.
2. **RAG** – käytäntökysymyksiin vastaaminen tietämyskannan avulla (Azure AI Search, jossa on muistissa oleva vararatkaisu, jotta muistikirja toimii ilman Search-resurssia).
3. **Muisti** – asiakkaan muistaminen keskustelun eri vaiheissa.
4. **Mallien reititys** – monimutkaisuusluokitin reitittää jokaisen pyynnön pieneen tai suureen malliin.
5. **Vastausten välimuistitus** – toistuviin kysymyksiin vastataan välimuistista.
6. **Ihmisen hyväksyntä** – jokainen hyvityspyyntö keskeytetään päätöstä varten, ja kynnysarvon ylittävät hyvitykset lähetetään ihmiselle hyväksyttäväksi.
7. **Arviointiputki** – pieni offline-testijoukko pisteyttää agentin ja toimii julkaisun porttina.
8. **Havainnoitavuus** – OpenTelemetry-jäljitys jokaisen pyynnön ympärillä.

### Opastus

Muistikirja on järjestetty niin, että jokainen tuotantokäytön huomioitava asia on omassa, itsenäisesti suoritettavassa osiossaan. Sen ytimessä on reitityksen ja välimuistin yhdistävä pyyntöjen käsittelijä:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Julkaisua valvova arviointiportti näyttää tältä:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Lue jokainen rivi – muistikirjassa perustoiminnot pidetään tarkoituksella pieninä, jotta mikään ei jää piiloon kehyskirjastokutsun taakse.

## Käyttöönotetun agentin validointi smoke-testeillä

Yllä oleva arviointiportti suorittaa testit *offline-tilassa* agenttiobjektillesi. Kun agentti on otettu käyttöön Hosted Agent -agenttina, tarvitset vielä yhden, vielä edullisemman tarkistuksen: **vastaako käyttöönotettu päätepiste todella?**

”Onnistunut” käyttöönotto todistaa vain, että hallintataso hyväksyi määrityksen — se ei todista, että agentti vastaa. Puuttuva riippuvuus, virheellinen mallin reititys tai vanhentunut yhteys voi johtaa vihreään käyttöönottoon, joka ei palauta mitään. A **smoke-testi** havaitsee tämän sekunneissa jokaisessa käyttöönotossa ilman täyden arvioinnin kustannuksia.

Tässä repositoriossa on käyttövalmis smoke-testiputki, joka perustuu [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actioniin:

- **Luettelo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisältää kehotteita ja tarkistuksia Contoson tukiagentille (käytäntöihin perustuvia vastauksia, tilauksen haun, aiheessa pysymisen ja moniviestisen keskusteluketjun jatkuvuuden). Muiden oppituntien agenteille tarkoitetut luettelot ovat sen rinnalla — katso [`tests/README.md`](../tests/README.md).
- **Työnkulku** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) kirjautuu sisään Azure OIDC:llä ja lähettää kunkin kehotteen POST-pyynnöllä agentin Responses-päätepisteeseen. Tehtävä epäonnistuu, jos jokin tarkistus ei täyty.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Suorita se **Actions** -välilehdeltä, kun agenttisi on otettu käyttöön. Anna Foundry-projektin päätepiste ja agentin nimi. Federated identity kutsuu päätepistettä muuttamatta agenttia: anna sille **Foundry Agent Consumer** agentille tai projektille, jos haluat testata useita agentteja. Ajattele tasoja pyramidina: smoke-testit (ovatko ne tavoitettavissa ja vastaavatko ne?) suoritetaan jokaisessa käyttöönotossa, offline-arviointi (onko laatu riittävä julkaistavaksi?) suoritetaan ennen julkaisuun hyväksymistä, ja online-arviointi (miten se pärjää käytännössä?) suoritetaan jatkuvasti.

## Tietotesti

Testaa ymmärryksesi ennen tehtävään siirtymistä.

**1. Kuinka suuri osa tuotantoagentista on suunnilleen ”mallia”, ja mitä loppuosa on?**

<details>
<summary>Vastaus</summary>

Malli on järjestelmästä vähemmistö — usein sanotaan, että sen osuus on noin 20 %. Loppu on operatiivinen runko: isännöinti ja versiointi, identiteetti ja RBAC, ulkoistettu tila, virheenkäsittely, kustannusten seuranta, arviointi ja ihmisen osallistumisen ohjaimet. Tuotantoon siirtyminen tarkoittaa pääosin kaiken rakentamista *päättelysilmukan* ympärille.
</details>

**2. Milloin valitsisit Hosted Agentin asiakkaan isännöimän agentin sijaan?**

<details>
<summary>Vastaus</summary>

Valitse isännöity agentti, kun haluat pitää oman kehikkosi ja päättelysilmukkasi käytössä mutta antaa Foundryn hallita säilön isännöintiä, päätepistettä, skaalausta, identiteettiä ja havainnoitavuutta. Ylläpidät silti koodiasi ja riippuvuuksiasi. Valitse asiakkaan isännöimä agentti, kun koodin on pysyttävä omassa sovellusprosessissasi; valitse kehoteagentti, kun haluat Foundryn hoitavan myös orkestroinnin.
</details>

**3. Miksi skaalautuvan agentin on oltava tilaton oman prosessinsa muistissa?**

<details>
<summary>Vastaus</summary>

Jotta mikä tahansa instanssi voi käsitellä minkä tahansa pyynnön. Näin voidaan skaalata horisontaalisesti ilman istuntojen sitomista tiettyihin instansseihin. Käyttäjäkohtainen keskustelutila ulkoistetaan keskusteluketjuvarastoon tai muistipalveluun. Jos tila olisi prosessin muistissa, se katoaisi uudelleenkäynnistyksessä eikä kuormaa voisi jakaa vapaasti.
</details>

**4. Minkä ongelman mallin reititys ratkaisee, ja miten se liittyy arviointiin?**

<details>
<summary>Vastaus</summary>

Reititys ohjaa yksinkertaiset pyynnöt pieneen, edulliseen ja nopeaan malliin ja varaa suuren mallin varsinaiseen päättelyyn, mikä auttaa hallitsemaan sekä viivettä että kustannuksia. Se liittyy arviointiin, koska arviointi *todistaa* että pieni malli riittää tietyn tyyppisiin pyyntöihin — reititys ilman arviointia on arvailua.
</details>

**5. Mikä on ”arviointiportti” ja missä se sijaitsee elinkaaressa?**

<details>
<summary>Vastaus</summary>

Arviointiportti suorittaa offline-testijoukon agentin uutta versiota vasten ja estää käyttöönoton, ellei läpäisyprosentti ylitä kynnysarvoa. Se sijaitsee elinkaaren ”version” ja ”käyttöönoton” välissä, jolloin laadusta tulee julkaisun ennakkoehto sen sijaan, että sitä tarkistettaisiin vasta julkaisun jälkeen.
</details>

**6. Miksi MCP-palvelinta pitäisi tuotannossa käsitellä epäluotettuna rajapintana?**

<details>
<summary>Vastaus</summary>

Koska se on ulkoinen riippuvuus, jota agenttisi kutsuu. Sen versio kannattaa lukita, sitä tulee käyttää rajatulla identiteetillä, sen tulosteet validoida ja pyyntömäärää rajoittaa. Älä koskaan paljasta sille salaisuuksia — noudata samaa kurinalaisuutta kuin minkä tahansa kolmannen osapuolen riippuvuuden kanssa. Sen tulosteet vaikuttavat agentin päättelyyn, joten validoimaton luottamus on tietoturvariski.
</details>

**7. Millä yksittäisellä muutoksella on yleensä suurin vaikutus tuotantoagentin kustannuksiin, ja miksi?**

<details>
<summary>Vastaus</summary>

Mallin koon mitoittaminen oikein — käytä pienintä mallia, joka läpäisee arviointiporttisi. Kustannuksia hallitsevat tokenit, ja laatuvaatimukset täyttävä pienempi malli on lähes aina suurempaa edullisempi. Välimuistitus ja reititys pienentävät kustannuksia edelleen, mutta oikean perusmallin valinnalla on suurin ensisijainen vaikutus.
</details>

**Millainen rooli span-attribuuteilla, kuten `customer.tier` ja `routed.model` on havainnoitavuudessa?**

<details>
<summary>Vastaus</summary>

Ne muuttavat raakajäljet liiketoimintakysymyksiksi, joihin voidaan vastata. Ilman attribuutteja näet vain joukon span-osia; niiden avulla voit kysyä ”ohjataanko yritysasiakkaita liian usein pieneen malliin?” tai ”mikä malli käsittelee hitaimmat pyyntömme?” Attribuuttien avulla telemetriaa voidaan eritellä toimintasi kannalta tärkeiden ulottuvuuksien mukaan.
</details>

## Tehtävä

Ota laboratorion asiakastukiagentti ja vahvista se tiettyä käyttötapausta varten: **SaaS-yrityksen tilauslaskutuksen tukiagentti.**

Palautuksesi tulee sisältää:

1. **Korvaa työkalut** laskutukseen sopivilla työkaluilla: `get_subscription_status`, `get_invoice`ja `issue_credit` (yli 50 krediittiä $edellyttää ihmisen hyväksyntää).
2. **Lisää kolme RAG-asiakirjaa** joissa käsitellään yrityksen hyvityskäytäntöä, laskutusjaksoa ja peruutuskäytäntöä.
3. **Laajenna arviointijoukko** vähintään kahdeksaan tapaukseen, joista ainakin kahden *pitäisi* käynnistää ihmisen hyväksyntäpolku, ja varmista, että arviointiporttisi läpäisee tai hylkää tapaukset oikein.
4. **Lisää yksi kustannusraportti**: joka tulostaa kymmenen sekalaisen kyselyn suorittamisen jälkeen, kuinka moni ohjattiin pieneen malliin, kuinka moni suureen malliin ja kuinka moni vastauksista saatiin välimuistista.

Kirjoita lyhyt kappale (Markdown-soluun) jossa selität, minkä mallin reitityssäännön valitsit ja miten validoisit sen oikealla liikenteellä. Yhtä oikeaa vastausta ei ole — arvioinnissa tarkastellaan, onko tuotantoon liittyvät näkökohdat yhdistetty johdonmukaisesti.

## Yhteenveto

Tässä oppitunnissa siirsit agentin prototyypistä tuotantoon Microsoft Foundryn avulla:

- Siirtyminen tuotantoon tarkoittaa pääosin **operatiivisen rungon** rakentamista mallin ympärille — isännöinti, identiteetti, tila, virheenkäsittely, kustannukset, laatu ja luottamus.
- Opit kolme **käyttöönottomallia** — asiakkaan isännöimät agentit, Hosted Agents ja Agent Workflows — sekä sen, milloin kukin sopii.
- Kävit läpi **agentin elinkaaren,**, jossa offline- **arviointi toimii julkaisun porttina** ja online-havainnoitavuus palauttaa havaitut virheet testijoukkoon.
- Sovelsit **skaalausstrategioita** — tilatonta suunnittelua, mallin reititystä, välimuistitusta ja rajattua samanaikaisuutta — ja yhdistit ne **kustannusten optimointiin**.
- Otit käyttöön **yritystason hallintakeinot:**: RBAC:n, ihmisen hyväksynnän ja tuotantoturvallisen MCP-integraation.
- Rakensit **tuotantovalmiin asiakastukiagentin,** joka yhdistää kaikki nämä näkökohdat suoritettavaksi koodiksi.

Seuraavalla oppitunnilla kuljetaan vastakkaiseen suuntaan: sen sijaan, että skaalaisit agentteja pilveen, tuot ne *alas* yhdelle kehittäjän koneelle ja suoritat ne kokonaan paikallisesti.

## Lisäresurssit

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundryn dokumentaatio</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Servicen yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Valmis julkaisuun?

Olet tutustunut tuotantoagentin operatiiviseen runkoon: käyttöönottomalleihin, arviointiportteihin, havainnoitavuuteen, kustannusten hallintaan ja yritystason suojatoimiin. Oppitunnit 17 ja 18 jatkavat kurssia paikallisilla agenteilla ja agenttien tietoturvalla. Jos haluat erillisen, päästä päähän ulottuvan tuotantopolun, joka kokoaa nämä käytännöt yhteen agenttiin, tutustu tähän:

**[Tekoälyagenttien rakentaminen nollasta tuotantoon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on suunniteltu käytäväksi järjestyksessä yhden esimerkin avulla: **kehittäjän perehdytysagentti**. Se vie agentin läpi koko elinkaaren:

- **Suunnittele**, ja sitten **rakenna** Microsoft Agent Frameworkin avulla.
- **Arvioi** Microsoft Foundryssa samalla julkaisun portin ajatuksella, jota käytit tässä oppitunnissa.
- **Ota käyttöön** isännöitynä agenttina ja valmistele se tuotantoa varten: hallinta, muisti, MCP:n työkalupakki ja A2A.

Kurssi yhdistää tässä käsitellyt tuotantonäkökohdat yhden agentin koko elinkaaren kautta.

## Edellinen oppitunti

[Tietokoneen käyttöagenttien rakentaminen (CUA)](../15-browser-use/README.md)

## Seuraava oppitunti

[Paikallisten tekoälyagenttien luominen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->