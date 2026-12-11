# Skaalautuvien agenttien käyttöönotto Microsoft Foundryn avulla

![Skaalautuvien agenttien käyttöönotto](../../../translated_images/fi/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tähän asti kurssilla olet rakentanut agentteja, jotka toimivat kannettavassasi muistikirjan sisällä ja joita ohjataan komennolla `az login` ja muutamalla ympäristömuuttujalla. Se on juuri oikea tapa oppia. Se ei kuitenkaan ole oikea tapa käyttää agenttia, johon tuhannet asiakkaat luottavat aamuyöllä kello kolmelta.

Tässä oppitunnissa käsitellään eroa sen välillä, että "se toimii omalla koneellani" ja että "se toimii luotettavasti ja kohtuuhintaisesti tuotannossa". Kuromme tämän eron umpeen käyttämällä **Microsoft Foundrya** ja **Microsoft Foundry Agent Serviceä**, rakentamalla oikean asiakastukiagentin, jolla on työkalut, tiedonhaku, muisti, arviointi ja valvonta.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- eroa **prototyyppiagentin** ja **käyttöönotetun agentin**, välillä sekä sitä, miksi siirtymä koskee enimmäkseen kaikkea sitä, mikä on *mallin* ympärillä.
- **Agenttien käyttöönottomallit** : asiakkaan isännöimät ja palvelun isännöimät (isännöidyt agentit), sekä työnkulkujen orkestrointi.
- Agentin **elinkaari** Microsoft Foundryssa – luonti, versionhallinta, käyttöönotto, arviointi, havainnointi ja käytöstä poistaminen.
- **Skaalausstrategiat**: mallin reititys, välimuisti, samanaikaisuus ja tilaton suunnittelu.
- **Havainnoitavuus** OpenTelemetryn ja Foundryn jäljityksen avulla.
- **Kustannusten optimointi** mallin valinnalla, reitityksellä ja arviointirajoilla.
- **Yrityskäyttöön liittyvät näkökohdat**: hallinta, ihmisen hyväksyntä ja MCP-palvelinten turvallinen käyttö tuotannossa.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Valita sopivan käyttöönottomallin tiettyä agenttikuormaa varten.
- Ottaa agentin käyttöön Microsoft Foundry Agent Servicessä niin, että sen versioita hallitaan ja sen hallinta ja havainnoitavuus ovat kunnossa.
- Instrumentoida agentin jäljitystä varten ja kytkeä käyttöön arviointiputki, joka suoritetaan ennen jokaista julkaisua.
- Käyttää mallin reititystä ja välimuistia viiveen ja kustannusten hallintaan suuressa mittakaavassa.
- Lisätä suuririskisille toiminnoille ihmisen hyväksyntäportti ja integroida MCP-palvelin tuotannon turvallisuusvaatimusten mukaisesti.

## Edellytykset

Tämä oppitunti edellyttää, että olet suorittanut aiemmat oppitunnit ja hallitset seuraavat asiat:

- Agenttien rakentaminen [Microsoft Agent Frameworkilla](../14-microsoft-agent-framework/README.md) (Oppitunti 14).
- [Työkalujen käyttö](../04-tool-use/README.md) (Oppitunti 4) ja [agenttipohjainen RAG](../05-agentic-rag/README.md) (Oppitunti 5).
- [Agentin muisti](../13-agent-memory/README.md) (Oppitunti 13) ja [agenttiprotokollat / MCP](../11-agentic-protocols/README.md) (Oppitunti 11).
- [Havainnoitavuus ja arviointi](../10-ai-agents-production/README.md) (Oppitunti 10) — tämä oppitunti rakentuu suoraan sen varaan.

Tarvitset lisäksi:

- Azure-tilauksen **sekä** Microsoft Foundry -projektin **jossa on otettu käyttöön vähintään yksi keskustelumalli.** vähintään yhdellä käyttöönotetulla keskustelumallilla.
- Azure CLI:n **joka on kirjautunut projektin hakemistoon ja jolla on projektissa rooli** Foundry User **Seuraa** kurssin asennus- ja kirjautumistarkistuksia [Python 3.12+ ja repositoriossa luetellut paketit](../00-course-setup/README.md#verify-your-setup).
- Koko muistikirjan käyttöön riittää yksi käyttöönotto ja muistissa pidettävä käytäntötieto. Jos haluat kokeilla kahta reititystasoa, aseta [`requirements.txt`](../../../requirements.txt).

ja `AZURE_AI_SMALL_MODEL` todellisten käyttöönottojen nimiksi samassa projektissa. Jos haluat käyttää valinnaista Azure AI Searchia, anna sekä `AZURE_AI_LARGE_MODEL` että vain luku -kyselyavain kohteessa `AZURE_SEARCH_SERVICE_ENDPOINT` . Olemassa olevan indeksin `AZURE_SEARCH_API_KEY`, tai (`contoso-policies`on sisällettävä haettavissa olevaa käytäntötekstiä ja palautettava se noudettavassa `AZURE_SEARCH_INDEX_NAME`) kentässä. Muistikirja tekee kyselyitä indeksille; se ei luo eikä täytä sitä. `content` Prototyypistä tuotantoon: mikä oikeasti muuttuu

## Prototyyppiagentilla ja tuotantoagentilla on sama ydin: päättely, työkalujen kutsuminen ja vastaaminen. Muuttuu kaikki tämän ytimen ympärillä. Mallin osuus tuotantoagentista on ehkä 20 prosenttia; loput 80 prosenttia muodostavat operatiiviset rakenteet.

Huolenaihe

| Prototyyppi | Tuotanto | Isännöinti |
| --- | --- | --- |
| **Toimii muistikirjassasi** | Toimii isännöitynä palveluna, jonka versioita hallitaan ja joka otetaan käyttöön vaiheittain | Identiteetti |
| **Sinun** | tunnuksesi `az login` Hallittu identiteetti ja rajattu RBAC-käyttöoikeus | Tila |
| **Muistissa, katoaa uudelleenkäynnistyksessä** | Tallennettu ulkoiseen järjestelmään | säievarasto, muistipalvelu (Virhetilanteet) |
| **Näet pinon jäljityksen** | Uusintayritykset, vararatkaisut, virheviestijono ja hälytykset | Kustannukset |
| **"Se maksaa vain muutaman sentin"** | Seurataan pyyntökohtaisesti, reititetään, välimuistitetaan ja budjetoidaan | Laatu |
| **Tarkastelet tulostetta silmämääräisesti** | Arvioidaan automaattisesti ennen jokaista julkaisua | Luottamus |
| **Hyväksyt jokaisen toiminnon** | Käytäntö ja ihmisen osallistuminen riskialttiissa toiminnoissa | Pidä tämä taulukko mielessä. Jokainen alla oleva osio liittyy johonkin näistä riveistä. |

Agenttien käyttöönottomallit

## Käytössäsi on kolme mallia, usein yhdessä käytettyinä.

Ennen tuotantoympäristön valintaa vertaile

Microsoftin agenttityyppejä yhdellä silmäyksellä oppitunnissa 02 [. Valitse Foundryn kehoteagentti, kun malli, ohjeet ja työkalut riittävät, tai isännöity agentti, kun tarvitset oman viitekehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin. Kehoteagentti, jossa on Microsoft Copilot -hallintakerros](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)esiversiossa (lisää hallitun tuen monivaiheiselle tiedosto-, työkalu- ja taitotyöskentelylle, mutta Microsoft ei suosittele tätä esiversiota tuotantokuormille. Hallintakerros on kehoteagentin suoritusympäristövalinta, ei erillinen agenttityyppi.) 1. Asiakkaan isännöimät agentit

### Agenttiobjekti sijaitsee

sovelluksesi *prosessin sisällä. Koodisi kutsuu mallipalveluntarjoajaa suoraan; päättelysilmukka suoritetaan palvelussasi. Näin on toimittu kaikissa aiemmissa oppitunneissa.* Käytä tätä, kun

- **tarvitset täyden hallinnan silmukkaan ja mukautettua väliohjelmistoa tai upotat agentin olemassa olevaan taustapalveluun.** Kompromissi
- **skaalaus, tila ja vikasietoisuus jäävät omalle vastuullesi.**: 2. Isännöidyt agentit

### Foundry Agent Service (Paketoi oma agenttikoodisi ja viitekehyksesi säilöön. Koodisi vastaa päättelysilmukasta ja orkestroinnista; Foundry suorittaa säilön ja tarjoaa päätepisteen, identiteetin, skaalauksen ja havainnoitavuuden. Tämä eroaa kehoteagentista, jonka orkestroinnista vastaa myös Foundry.)

Käytä tätä, kun

- **tarvitset oman viitekehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin Foundryn hallinnoimassa isännöintipalvelussa.** Kompromissi
- **ylläpidät yhä agentin logiikkaa ja riippuvuuksia, vaikka Foundry hallinnoi isännöintiä.**: 3. Agenttityönkulut

### Useita agentteja

ja työkaluja (yhdistetään graafiksi, jossa on eksplisiittinen ohjausvirta: peräkkäisiä vaiheita, haarautumista, ihmisen hyväksyntäsolmuja sekä pysyviä tarkistuspisteitä, joissa suoritus voidaan keskeyttää ja jatkaa. Tämä on Microsoft Agent Frameworkin) Workflows **-ominaisuus käytössä käyttöönottotason mittakaavassa.** Käytä tätä, kun

- **yksi tehtävä ulottuu useaan erikoistuneeseen agenttiin tai vaatii hyväksyntävaiheen kesken työnkulun.** Kompromissi
- **enemmän liikkuvia osia; vaatii orkestrointitason havainnoitavuutta.**: Agentin elinkaari Microsoft Foundryssa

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

## Agentin käyttöönotto ei ole kertaluonteinen

. Se on silmukka, joka muistuttaa paljon ohjelmiston julkaisusykliä, koska juuri siitä on kyse. `push`Keskeinen ajatus, joka on peräisin oppitunnilta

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

10 [: offline-arviointi on hyväksyntäportti, ei jälkikäteen lisättävä vaihe](../10-ai-agents-production/README.md): **Uutta agenttiversiota ei julkaista, ellei se läpäise arviointikynnyksiäsi. Verkkoympäristön havainnoitavuus puolestaan palauttaa todelliset virhetilanteet offline-testijoukkoosi. Siinä on koko silmukka..** Skaalausstrategiat

## Agentin skaalaaminen eroaa tilattoman verkkorajapinnan skaalaamisesta, koska jokainen pyyntö voi käynnistää useita kalliita mallin ja työkalujen kutsuja. Neljä tekniikkaa hoitaa suurimman osan kuormasta.

Tilaton pyyntöjen käsittely

**Älä säilytä käyttäjäkohtaista tilaa prosessisi muistissa. Tallenna keskustelusäikeet Foundryn säievarastoon tai muistipalveluun, jotta mikä tahansa instanssi voi käsitellä minkä tahansa pyynnön. Näin voit skaalata vaakasuunnassa: lisätä instansseja ilman istuntokohtaista reititystä..** Mallin reititys

**Kaikki pyynnöt eivät tarvitse tehokkainta.** ja kalleinta (malliasi. Reititä yksinkertaiset pyynnöt – tarkoituksen luokittelu ja lyhyet faktavastaukset – pieneen, nopeaan malliin ja varaa suuri malli varsinaista päättelyä vaativiin tehtäviin. Foundryn) Model Router **voi tehdä tämän puolestasi, tai voit toteuttaa itse kevyen luokittelijan. Rakennat itse toteutettavan version harjoituksessa.** Vastausten välimuisti

**Monet tukipyynnöt ovat lähes samanlaisia.** "miten vaihdan salasanani?" (. Tallenna vastaukset yleisiin kysymyksiin välimuistiin ja palauta ne ilman mallin kutsumista. Jo kohtuullinen osumaprosentti vähentää merkittävästi kustannuksia ja viivettä.)Samanaikaisuus ja kuormituksen hallinta

**Mallipalveluntarjoajilla on nopeusrajoituksia. Rajoita samanaikaisuutta, käytä uusintayrityksiä eksponentiaalisella viiveellä ja käsittele virheet hallitusti.** jonoon asetettu "hoidamme asian" -vastaus on parempi kuin 500-virhe (Havainnoitavuus tuotannossa).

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

## Et voi hallita sitä, mitä et näe. Kuten oppitunnissa 10 käsiteltiin, Microsoft Agent Framework tuottaa

OpenTelemetry **jäljityksiä natiivisti: jokaisesta mallikutsusta, työkalun suorituksesta ja orkestroinnin vaiheesta muodostuu span. Tuotannossa viet nämä spanit Microsoft Foundryyn** tai mihin tahansa OTel-yhteensopivaan taustajärjestelmään (jotta voit:) Jäljittää yksittäisen asiakasvalituksen alusta loppuun kaikkien malli- ja työkalukutsujen läpi.

- Seurata p50-
- ja p95-viivettä sekä pyyntökohtaisia kustannuksia ajan mittaan./Hälyttää virheprosentin piikeistä ja kustannuspoikkeamista ennen kuin käyttäjät
- tai talousosastosi (huomaavat ne.) Attribuutit, kuten

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

ja `customer.tier` muuttavat jäljitystulvan kysymyksiksi, joihin voi vastata `routed.model` "reititetäänkö yritysasiakkaat liian usein pieneen malliin?" (Kustannusten optimointi).

## Tuotantoagenttien kustannuksia hallitsevat tokenit. Kolme keinoa vaikutuksen mukaan:

Valitse sopivan kokoinen malli

1. **Pieni malli, joka läpäisee arviointirajasi, on lähes aina halvempi kuin suuri malli, joka myös läpäisee sen. Käytä arviointia.** osoittamaan *että pieni malli on riittävän hyvä, sen sijaan että valitsisit varmuuden vuoksi aina suurimman mallin.* Reititä monimutkaisuuden mukaan
2. **Kuten edellä: maksa suurten mallien hintoja vain pyynnöistä, jotka tarvitsevat suuren mallin päättelykykyä..** Hyödynnä välimuistia tehokkaasti
3. **Halvin mallikutsu on se, jota ei koskaan tehdä..** Arviointirajat ja kustannusten hallinta ovat sama toimintatapa kahdesta eri näkökulmasta: arviointi kertoo sinulle

laadun vähimmäistason *ja reititys sekä välimuisti pitävät kustannukset mahdollisimman lähellä tämän tason*, kustannuksia *.* Yrityskäyttöönoton huomioitavat seikat

## Hallinta

**Isännöidyt agentit perivät Foundryn RBAC:n, sisällön turvallisuuden ja auditointilokituksen. Anna jokaiselle agentille hallittu identiteetti, jolla on vain sen tarvitsemat vähimmät oikeudet: vain luku -oikeus tietämyskannassa, rajattu käyttöoikeus tikettirajapintaan eikä mitään muuta..** Ihmisen osallistuminen

**Jotkin toiminnot ovat liian merkittäviä automatisoitaviksi suoraan, kuten hyvityksen myöntäminen, tilin poistaminen tai asian siirtäminen lakitiimille. Microsoft Agent Framework tukee.** hyväksyntää vaativia **työkaluja: agentti ehdottaa toimintoa, suoritus keskeytyy, ihminen hyväksyy tai hylkää ehdotuksen ja työnkulku jatkuu. Näit tämän perustoiminnon** oppitunnissa 6 [; tässä otat sen käyttöön.](../06-building-trustworthy-agents/README.md)MCP tuotannossa

**MCP:n avulla.** [agenttisi voi käyttää ulkoisia työkaluja vakiomuotoisen rajapinnan kautta. Käsittele tuotannossa jokaista MCP-palvelinta epäluotettuna rajana: lukitse palvelinversio, käytä rajattua identiteettiä, validoi tulosteet äläkä koskaan anna palvelimelle salaisuuksia. MCP-palvelin on riippuvuus, ja riippuvuudet on päivitettävä, auditoitava ja nopeusrajoitettava.](../11-agentic-protocols/README.md) Nuo kolme kaaviota – kehitys, käyttöönotto ja suoritus – kuvaavat samaa agenttia sen elinkaaren kolmessa vaiheessa. Seuraava harjoitus opastaa sinua sen rakentamisessa.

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

Käytännön harjoitus: tuotantovalmis asiakastukiagentti

## Avaa

ja käy se läpi alusta loppuun. Kokoat [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) Contoson asiakastukiagentin **johon on kytketty kaikki tuotantokäytön kannalta tärkeä:** Työkalujen kutsuminen

1. **— tilauksen tilan tarkistaminen ja tukipyyntöjen avaaminen.** RAG
2. **— käytäntökysymyksiin vastaaminen tietämyskannan perusteella** Azure AI Search, ja muistissa oleva vararatkaisu, jotta muistikirja toimii ilman Search-resurssia (Muisti).
3. **— asiakkaan muistaminen keskustelun eri vuorojen ajan.** Mallin reititys
4. **— monimutkaisuusluokittelija reitittää kunkin pyynnön pieneen tai suureen malliin.** Vastausten välimuisti
5. **— toistuviin kysymyksiin vastataan välimuistista.** Ihmisen hyväksyntä
6. **— kynnysarvon ylittävät hyvitykset keskeytetään, kunnes ihminen hyväksyy ne.** Arviointiputki
7. **— pieni offline-testijoukko pisteyttää agentin ja toimii julkaisun hyväksyntäporttina.** Havainnoitavuus
8. **— OpenTelemetry-jäljitys jokaisen pyynnön ympärillä.** Opastettu läpikäynti

### Muistikirja on järjestetty niin, että kukin tuotantokäytön huolenaihe muodostaa itsenäisen, suoritettavan osion. Sen ydin on reitityksen ja välimuistin yhdistävä pyyntöjen käsittelijä:

Julkaisua suojaava arviointiportti näyttää tältä:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Lue jokainen rivi – muistikirjassa perustoiminnot pidetään tarkoituksella pieninä, jotta mikään ei jää viitekehyksen kutsun taakse piiloon.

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

Käyttöönotetun agentin validointi savutesteillä

## Yllä oleva arviointiportti suoritetaan

offline-tilassa *agenttiobjektillesi. Kun agentti on otettu käyttöön isännöitynä agenttina, tarvitset vielä yhden, entistä edullisemman tarkistuksen:* vastaako käyttöönotettu päätepiste todella pyyntöihin? **??**

Käyttöönoton onnistuminen todistaa vain, että hallintataso hyväksyi määritelmän — se ei todista, että agentti vastaa. Puuttuva riippuvuus, virheellinen mallin reititys tai vanhentunut yhteys voi johtaa vihreään käyttöönottoon, joka ei palauta mitään. Yksi **savukoe** paljastaa tämän sekunneissa jokaisessa käyttöönotossa ilman täysimittaisen arvioinnin kustannuksia.

Tässä repositoriossa on valmis savutestausputki, joka perustuu [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actioniin:

- **Luettelo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisältää kehotteita ja tarkistuksia Contoson tukagentille (käytäntöihin perustuvia vastauksia, tilauksen hakemisen, aiheessa pysymisen ja monivuorovaikutteisen keskusteluketjun jatkuvuuden testaamiseen). Muiden oppituntien agenteille tarkoitetut luettelot ovat sen vieressä — katso [`tests/README.md`](../tests/README.md).
- **Työnkulku** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) kirjautuu sisään Azure OIDC:llä ja lähettää kunkin kehotteen POST-pyynnöllä agentin Responses-päätepisteeseen. Työ epäonnistuu, jos jokin tarkistus ei läpäise.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Suorita se **Actions** -välilehdeltä, kun agenttisi on otettu käyttöön. Anna Foundry-projektisi päätepiste ja agentin nimi. Federatiivinen identiteetti kutsuu päätepistettä muuttamatta agenttia: anna sille **Foundry Agent Consumer** agentissa tai projektissa, jos haluat testata useita agentteja. Ajattele kerroksia pyramidina: savutesteillä tarkistetaan, (onko agentti tavoitettavissa ja vastaako se?) suoritetaan jokaisessa käyttöönotossa, offline-arvioinnilla tarkistetaan, (onko se riittävän hyvä julkaistavaksi?) suoritetaan ennen julkaisua, ja online-arvioinnilla selvitetään, (miten se suoriutuu käytössä?) sitä suoritetaan jatkuvasti.

## Tietotesti

Testaa ymmärryksesi ennen tehtävän aloittamista.

**1. Kuinka suuri osa tuotantokäyttöön tarkoitetusta agentista on karkeasti ottaen ”mallia”, ja mitä loppuosa on?**

<details>
<summary>Vastaus</summary>

Malli on vain pieni osa järjestelmää — usein sen osuudeksi mainitaan noin 20 %. Loppu on toiminnan runko: ylläpito ja versiointi, identiteetti ja RBAC, ulkoistettu tila, virheiden käsittely, kustannusten seuranta, arviointi sekä ihmisen osallistumisen hallintatoiminnot. Tuotantokäyttöön siirtymisessä on enimmäkseen kyse kaiken muun rakentamisesta *päättelysilmukan* ympärille.
</details>

**2. Milloin valitsisit Hosted Agentin asiakkaan ylläpitämän agentin sijaan?**

<details>
<summary>Vastaus</summary>

Valitse Hosted Agent, kun haluat käyttää omaa kehystäsi ja päättelysilmukkaasi samalla, kun Foundry hallinnoi konttien ylläpitoa, päätepistettä, skaalautuvuutta, identiteettiä ja havainnoitavuutta. Ylläpidät silti itse koodiasi ja riippuvuuksiasi. Valitse asiakkaan ylläpitämä agentti, kun koodin täytyy pysyä omassa sovellusprosessissasi; valitse prompt-agentti, kun haluat Foundryn hallinnoivan myös orkestrointia.
</details>

**3. Miksi skaalautuvan agentin on oltava tilaton oman prosessinsa muistissa?**

<details>
<summary>Vastaus</summary>

Näin mikä tahansa instanssi voi käsitellä minkä tahansa pyynnön, mikä mahdollistaa horisontaalisen skaalauksen ilman istuntojen sitomista tiettyyn instanssiin. Käyttäjäkohtainen keskustelutila tallennetaan ulkoiseen keskusteluketjuvarastoon tai muistipalveluun. Jos tila olisi prosessin muistissa, se katoaisi uudelleenkäynnistyksessä, eikä kuormaa voisi jakaa vapaasti.
</details>

**4. Minkä ongelman mallin reititys ratkaisee ja miten se liittyy arviointiin?**

<details>
<summary>Vastaus</summary>

Reititys ohjaa yksinkertaiset pyynnöt pienelle, edulliselle ja nopealle mallille ja varaa suuren mallin varsinaista päättelyä vaativiin tehtäviin. Näin hallitaan sekä viivettä että kustannuksia. Reititys liittyy arviointiin, koska arviointi *osoittaa* pienen mallin riittävän hyväksi tietynlaisille pyynnöille — reititys ilman arviointia on arvailua.
</details>

**5. Mikä on ”arviointiportti” ja missä kohdassa elinkaarta se sijaitsee?**

<details>
<summary>Vastaus</summary>

Arviointiportti suorittaa offline-testijoukon agentin uutta versiota vasten ja estää käyttöönoton, ellei läpäisyprosentti ylitä kynnysarvoa. Se sijaitsee elinkaaressa kohtien ”versiointi” ja ”käyttöönotto” välissä, jolloin laatu on julkaisun edellytys eikä asia, joka tarkistetaan vasta julkaisun jälkeen.
</details>

**6. Miksi MCP-palvelinta on käsiteltävä tuotantoympäristössä epäluotettavana rajapintana?**

<details>
<summary>Vastaus</summary>

Koska se on ulkoinen riippuvuus, jota agenttisi kutsuu. Sen versio kannattaa lukita, sitä kannattaa käyttää rajatulla identiteetillä ja sen tulokset validoida ja pyynnöt rajoittaa. Älä koskaan paljasta sille salaisuuksia — noudata samaa varovaisuutta kuin minkä tahansa kolmannen osapuolen riippuvuuden kanssa. Sen tulokset vaikuttavat agentin päättelyyn, joten luottamus niihin ilman validointia on tietoturvariski.
</details>

**7. Millä yksittäisellä muutoksella on yleensä suurin vaikutus tuotantoagentin kustannuksiin ja miksi?**

<details>
<summary>Vastaus</summary>

Mallin koon valitseminen oikein — käytä pienintä mallia, joka läpäisee arviointiporttisi. Kustannuksia määrittävät ennen kaikkea tokenit, ja laatuvaatimukset täyttävä pienempi malli on lähes aina suurempaa edullisempi. Välimuisti ja reititys pienentävät kustannuksia entisestään, mutta oikean perusmallin valinnalla on suurin ensisijainen vaikutus.
</details>

**8. Mikä rooli span-attribuuteilla, kuten `customer.tier` ja `routed.model` on havainnoitavuudessa?**

<details>
<summary>Vastaus</summary>

Niiden avulla raakahavaintojäljistä voi esittää vastattavia liiketoimintakysymyksiä. Ilman attribuutteja edessäsi on seinällinen span-tietueita; niiden avulla voit kysyä esimerkiksi ”reititetäänkö yritysasiakkaita liian usein pienelle mallille?” tai ”mikä malli käsittelee hitaimmat pyyntömme?” Attribuuttien avulla telemetriatietoja voidaan eritellä toimintasi kannalta olennaisten ulottuvuuksien mukaan.
</details>

## Tehtävä

Ota laboratorion asiakastukiagentti ja vahvista se tiettyä käyttötapausta varten: **SaaS-yrityksen tilauslaskutuksen tukiagentti.**

Palautuksesi tulee sisältää seuraavat:

1. **Korvaa työkalut** laskutukseen sopivilla työkaluilla: `get_subscription_status`, `get_invoice`, ja `issue_credit` (yli 50:n hyvityksille $vaaditaan ihmisen hyväksyntä).
2. **Lisää kolme RAG-asiakirjaa** yrityksen hyvityskäytännöstä, laskutusjaksosta ja peruutuskäytännöstä.
3. **Laajenna arviointijoukko** vähintään kahdeksaan tapaukseen. Sisällytä vähintään kaksi tapausta, joiden *pitäisi* käynnistää ihmisen hyväksyntää vaativa käsittelypolku, ja varmista, että arviointiporttisi läpäisee tai hylkää ne oikein.
4. **Lisää yksi kustannusraportti**: joka tulostaa, kuinka moni kymmenestä agentin kautta ajetusta erityyppisestä kyselystä meni pienelle mallille ja kuinka moni suurelle mallille, sekä kuinka monessa käytettiin välimuistia.

Kirjoita lyhyt kappale (Markdown-soluun) ja selitä, minkä mallin reitityssäännön valitsit ja miten validoisit sen todellisella liikenteellä. Oikeaa vastausta ei ole — arvioinnissa tarkastellaan, onko tuotantoon liittyvät näkökohdat kytketty toisiinsa johdonmukaisesti.

## Yhteenveto

Tällä oppitunnilla veit agentin prototyypistä tuotantoon Microsoft Foundryn avulla:

- Tuotantokäyttöön siirtymisessä on enimmäkseen kyse **toiminnan rungosta** mallin ympärillä — ylläpidosta, identiteetistä, tilasta, virheiden käsittelystä, kustannuksista, laadusta ja luottamuksesta.
- Opit kolme **käyttöönottomallia** — asiakkaan ylläpitämät agentit, Hosted Agents ja Agent Workflows — ja milloin kukin niistä sopii.
- Kävit läpi **agentin elinkaaren,**, jossa offline- **arviointi toimii julkaisun portinvartijana** ja online-havainnoitavuuden avulla virheet palautuvat testijoukkoon.
- Sovelsit **skaalausstrategioita** — tilatonta suunnittelua, mallin reititystä, välimuistia ja rajoitettua samanaikaisuutta — ja yhdistit ne **kustannusten optimointiin.**.
- Lisäsit järjestelmään **yritystason hallintatoiminnot**: eli RBAC:n, ihmisen hyväksynnän työnkulkuun ja MCP:n turvallisen integroinnin tuotantokäyttöön.
- Rakensit **tuotantovalmiin asiakastukiagentin,** joka yhdistää kaikki nämä näkökohdat suoritettavaksi koodiksi.

Seuraavalla oppitunnilla kuljetaan päinvastaiseen suuntaan: sen sijaan, että agentteja skaalattaisiin pilveen, tuot ne *alas* yhden kehittäjän koneelle ja ajat niitä kokonaan paikallisesti.

## Lisämateriaalit

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundryn dokumentaatio</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Yleiskatsaus Microsoft Foundry Agent Serviceen</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Valmis julkaisuun?

Olet tutustunut tuotantoagentin toiminnan runkoon: käyttöönottomalleihin, arviointiportteihin, havainnoitavuuteen, kustannusten hallintaan ja yritystason suojatoimiin. Oppitunneilla 17 ja 18 kurssi jatkuu paikallisilla agenteilla ja agenttien tietoturvalla. Jos haluat tutustua erilliseen, alusta loppuun etenevään tuotantokäyttöön siirtymiseen, jossa nämä käytännöt yhdistyvät yhden agentin ympärille, tutustu tähän:

**[Tekoälyagenttien rakentaminen alusta tuotantoon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on suunniteltu suoritettavaksi järjestyksessä yhden esimerkin avulla: **kehittäjien perehdytysagentti**. Se vie agentin läpi koko elinkaaren:

- **Suunnittele**, ja sitten **rakenna se** Microsoft Agent Frameworkilla.
- **Arvioi se** Microsoft Foundryssa käyttäen samaa julkaisun portinvartijan periaatetta kuin tällä oppitunnilla.
- **Ota se käyttöön** isännöitynä agenttina ja valmistele se tuotantokäyttöön: hallinta, muisti, MCP-pohjainen työkalupakki ja A2A.

Kurssi kokoaa tässä käsitellyt tuotantokäytön näkökohdat yhteen agentin koko elinkaaren kautta.

## Edellinen oppitunti

[Tietokoneen käyttöagenttien rakentaminen (CUA)](../15-browser-use/README.md)

## Seuraava oppitunti

[Paikallisten tekoälyagenttien luominen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->