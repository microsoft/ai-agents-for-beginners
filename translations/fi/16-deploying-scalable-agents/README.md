# Skaalautuvien agenttien käyttöönotto Microsoft Foundrylla

![Skaalautuvien agenttien käyttöönotto](../../../translated_images/fi/lesson-16-thumbnail.d78cace536bc5d50.webp)

Tähän mennessä kurssilla olet rakentanut agentteja, jotka toimivat kannettavallasi muistikirjan sisällä ja joita ohjaavat `az login` ja muutamat ympäristömuuttujat. Juuri näin kannattaa oppia. Tämä ei kuitenkaan ole oikea tapa käyttää agenttia, johon tuhannet asiakkaat luottavat aamuyöllä kello kolmelta.

Tässä oppitunnissa käsitellään kuilua ”toimii omalla koneellani” -tilanteen ja sen välillä, että ”toimii luotettavasti ja edullisesti tuotannossa”. Kuromme kuilun umpeen **Microsoft Foundryn** ja **Microsoft Foundry Agent Servicen** avulla rakentamalla oikean asiakastukiagentin, jossa on työkalut, haku, muisti, arviointi ja seuranta.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- **Prototyyppiagentin** ja **käyttöönotetun agentin** välinen ero sekä se, miksi siirtymässä on enimmäkseen kyse kaikesta siitä, mikä ympäröi mallia.
- Agenttien **käyttöönottomallit**: asiakkaan isännöimät agentit, palvelun isännöimät agentit (Hosted Agents) ja työnkulkujen orkestrointi.
- **Agentin elinkaari** Microsoft Foundryssa — luonti, versiointi, käyttöönotto, arviointi, havainnointi ja käytöstä poistaminen.
- **Skaalausstrategiat**: mallien reititys, välimuisti, samanaikaisuus ja tilaton suunnittelu.
- **Havainnoitavuus** OpenTelemetryn ja Foundry-jäljityksen avulla.
- **Kustannusten optimointi** mallivalinnan, reitityksen ja arviointiporttien avulla.
- **Yrityskäyttöön liittyvät seikat**: hallinta, ihmisen hyväksyntä ja MCP-palvelimien turvallinen käyttö tuotannossa.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Valita oikean käyttöönottomallin tietylle agenttikuormalle.
- Ottaa agentin käyttöön Microsoft Foundry Agent Servicessä niin, että se on versioitu, hallittu ja havainnoitavissa.
- Lisätä agenttiin jäljityksen ja määrittää arviointiputken, joka suoritetaan ennen jokaista julkaisua.
- Käyttää mallien reititystä ja välimuistia viiveen ja kustannusten hallintaan mittakaavan kasvaessa.
- Lisätä ihmisen hyväksyntäportin riskialttiille toiminnoille ja integroida MCP-palvelimen tuotantoturvallisesti.

## Esitiedot

Tässä oppitunnissa oletetaan, että olet suorittanut aiemmat oppitunnit ja hallitset seuraavat asiat:

- Agenttien rakentaminen [Microsoft Agent Frameworkilla](../14-microsoft-agent-framework/README.md) (oppitunti 14).
- [Työkalujen käyttö](../04-tool-use/README.md) (oppitunti 4) ja [agenttinen RAG](../05-agentic-rag/README.md) (oppitunti 5).
- [Agentin muisti](../13-agent-memory/README.md) (oppitunti 13) ja [agenttiset protokollat / MCP](../11-agentic-protocols/README.md) (oppitunti 11).
- [Havainnoitavuus ja arviointi](../10-ai-agents-production/README.md) (oppitunti 10) — tämä oppitunti rakentuu suoraan sen varaan.

Tarvitset myös seuraavat:

- **Azure-tilauksen** ja **Microsoft Foundry -projektin**, jossa on käytössä vähintään yksi chat-malli.
- **Azure CLI:n**, joka on kirjautuneena projektin hakemistoon, ja projektiin määritetyn **Foundry User** -roolin. Noudata [kurssin käyttöönotto- ja kirjautumistarkistuksia](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ja repositoriossa [`requirements.txt`](../../../requirements.txt) luetellut paketit.

Yksi käyttöönotto ja muistissa oleva käytäntötieto riittävät koko muistikirjaan. Jos haluat kokeilla kahta reititystasoa, määritä `AZURE_AI_SMALL_MODEL` ja `AZURE_AI_LARGE_MODEL` saman projektin todellisiksi käyttöönottotunnuksiksi. Jos haluat käyttää Azure AI Searchia, anna sekä `AZURE_SEARCH_SERVICE_ENDPOINT` että vain luku -käyttöön tarkoitettu kyselyavain kohdassa `AZURE_SEARCH_API_KEY`. Olemassa olevan indeksin (`contoso-policies` tai `AZURE_SEARCH_INDEX_NAME`) on sisällettävä haettavaa käytäntötekstiä ja palautettava se noudettavassa `content`-kentässä. Muistikirja tekee kyselyjä indeksille; se ei luo eikä täytä sitä.

## Prototyypistä tuotantoon: mikä oikeasti muuttuu

Prototyyppiagentilla ja tuotantoagentilla on sama ydinprosessi — päättely, työkalujen kutsuminen ja vastaaminen. Muutos koskee kaikkea, mikä ympäröi tätä prosessia. Malli muodostaa ehkä 20 % tuotantoagentista; loput 80 % on operatiivista runkoa.

| Huomioitava asia | Prototyyppi | Tuotanto |
| --- | --- | --- |
| **Isännöinti** | Toimii muistikirjassasi | Toimii isännöitynä palveluna, versioituna ja vaiheittain julkaistuna |
| **Identiteetti** | Sinun `az login`-tunnuksesi | Hallittu identiteetti, jolla on rajattu RBAC-käyttöoikeus |
| **Tila** | Muistissa, katoaa uudelleenkäynnistyksessä | Ulkoistettu (säikeiden tallennuspalvelu, muistipalvelu) |
| **Virhetilanteet** | Näet jäljityksen | Uudelleenyritykset, varajärjestelyt, virheviestijono ja hälytykset |
| **Kustannukset** | ”Se maksaa vain muutaman sentin” | Seurataan pyyntökohtaisesti, reititetään, välimuistitetaan ja budjetoidaan |
| **Laatu** | Tarkistat tulosteen silmämääräisesti | Arvioidaan automaattisesti ennen jokaista julkaisua |
| **Luotettavuus** | Hyväksyt jokaisen toiminnon | Käytännöt + ihmisen osallistuminen riskialttiissa toiminnoissa |

Pidä tämä taulukko mielessä. Jokainen alla oleva osio liittyy yhteen sen riveistä.

## Agenttien käyttöönottomallit

Käytössäsi on kolme mallia, joita usein yhdistellään.

Ennen tuotantoympäristön valintaa tutustu [Microsoftin agenttityyppeihin yhdellä silmäyksellä oppitunnilla 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Valitse Foundryn prompt-agentti, kun malli, ohjeet ja työkalut riittävät, tai isännöity agentti, kun tarvitset oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin. Microsoft Copilot -suoritinympäristöllä varustettu prompt-agentti (esiversio) lisää hallitut monivaiheiset tiedosto-, työkalu- ja taitotoiminnot, mutta Microsoft ei suosittele tätä esiversiota tuotantokuormille. Suoritinympäristö on prompt-agentin valinta, ei erillinen agenttityyppi.

### 1. Asiakkaan isännöimät agentit

Agenttiobjekti on *oman* sovelluksesi prosessin sisällä. Koodisi kutsuu suoraan mallipalveluntarjoajaa; päättelysilmukka suoritetaan palvelussasi. Näin on tehty jokaisessa aiemmassa oppitunnissa.

- **Käytä tätä, kun** tarvitset silmukan täyden hallinnan, mukautetun väliohjelmiston tai upotat agentin olemassa olevaan taustajärjestelmään.
- **Kompromissi**: vastaat itse skaalauksesta, tilasta ja vikasietoisuudesta.

### 2. Isännöidyt agentit (Foundry Agent Service)

Paketoi oma agenttikoodisi ja kehys konttiin. Koodisi hallitsee päättelysilmukkaa ja orkestrointia; Foundry suorittaa kontin ja tarjoaa päätepisteen, identiteetin, skaalauksen ja havainnoitavuuden. Tämä eroaa prompt-agentista, jossa Foundry hallitsee myös orkestrointia.

- **Käytä tätä, kun** tarvitset oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin Foundryn hallinnoimassa ympäristössä.
- **Kompromissi**: ylläpidät edelleen agenttilogiikkaasi ja riippuvuuksiasi, vaikka Foundry hallinnoi isännöintiä.

### 3. Agenttityönkulut

Useita agentteja (ja työkaluja) yhdistetään graafiksi, jossa on eksplisiittinen ohjausvirta — peräkkäiset vaiheet, haarautuminen, ihmisen hyväksyntäsolmut ja pysyvät tarkistuspisteet, jotka voivat keskeyttää ja jatkaa suoritusta. Tämä on Microsoft Agent Frameworkin **Workflows**-ominaisuus käyttöönoton mittakaavassa.

- **Käytä tätä, kun** yksittäinen tehtävä kattaa useita erikoistuneita agentteja tai vaatii hyväksyntävaiheen kesken suorituksen.
- **Kompromissi**: enemmän osia; vaatii orkestrointitason havainnoitavuutta.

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

Agentin käyttöönotto ei ole kertaluonteinen `push`. Se on silmukka, joka muistuttaa paljon ohjelmiston julkaisusykliä, koska juuri siitä on kyse.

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

Oppitunnilta [10](../10-ai-agents-production/README.md) tuttu keskeinen ajatus: **offline-arviointi on portti, ei jälkikäteen tehtävä lisäys.** Uutta agenttiversiota ei julkaista, ellei se läpäise arviointikynnyksiäsi. Verkossa tapahtuva havainnointi syöttää sitten todellisista virhetilanteista saadut tiedot takaisin offline-testijoukkoosi. Siinä koko silmukka.

## Skaalausstrategiat

Agentin skaalaaminen eroaa tilattoman verkko-API:n skaalaamisesta, koska jokainen pyyntö voi käynnistää useita kalliita malli- ja työkalukutsuja. Neljä tekniikkaa hoitaa suurimman osan kuormasta.

**Tilaton pyyntöjen käsittely.** Älä säilytä käyttäjäkohtaista tilaa prosessisi muistissa. Tallenna keskustelusäikeet Foundryn säikeiden tallennuspalveluun tai muistipalveluun, jotta mikä tahansa instanssi voi käsitellä minkä tahansa pyynnön. Näin voit skaalata vaakasuunnassa — lisää instansseja ilman istuntosidonnaisuutta.

**Mallien reititys.** Jokainen pyyntö ei tarvitse kyvykkäintä (ja kalleinta) malliasi. Ohjaa yksinkertaiset pyynnöt — tarkoituksen luokittelu ja lyhyet faktavastaukset — pieneen ja nopeaan malliin ja varaa suuri malli varsinaista päättelyä vaativiin tehtäviin. Foundryn **Model Router** voi tehdä tämän puolestasi, tai voit toteuttaa kevyen luokittelijan itse. Rakennat itse tehdyn version harjoituksessa.

**Vastausten välimuisti.** Monet tukikyselyt ovat lähes identtisiä (”miten vaihdan salasanani?”). Tallenna yleisten kysymysten vastaukset välimuistiin ja tarjoile ne ilman mallin kutsumista. Jo vaatimaton välimuistin osumaprosentti pienentää merkittävästi kustannuksia ja viivettä.

**Samanaikaisuus ja vastapaine.** Mallipalveluntarjoajilla on nopeusrajoituksia. Rajoita samanaikaisuutta, käytä eksponentiaalista viivettä hyödyntäviä uudelleenyrityksiä ja käsittele virheet hallitusti (jonoon laitettu ”hoidamme asian” -vastaus on parempi kuin 500-virhe).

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

Et voi ylläpitää sellaista, mitä et näe. Oppitunnilla 10 käsitellyn mukaisesti Microsoft Agent Framework tuottaa **OpenTelemetry**-jäljityksiä suoraan — jokaisesta mallikutsusta, työkalun kutsumisesta ja orkestrointivaiheesta syntyy span. Tuotannossa viet nämä spanit Microsoft Foundryyn (tai mihin tahansa OTel-yhteensopivaan taustajärjestelmään), jotta voit:

- Jäljittää yhden asiakasvalituksen päästä päähän kaikkien malli- ja työkalukutsujen läpi.
- Seurata p50/p95-viivettä ja pyyntökohtaisia kustannuksia ajan mittaan.
- Saada hälytyksen virheprosentin piikeistä ja kustannuspoikkeamista ennen kuin käyttäjät (tai talousosastosi) huomaavat ne.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Määritteet, kuten `customer.tier` ja `routed.model`, muuttavat jäljitysten massan kysymyksiksi, joihin voi vastata (”ohjataanko yritysasiakkaita liian usein pieneen malliin?”).

## Kustannusten optimointi

Tuotantoagenttien kustannuksia hallitsevat tokenit. Kolme keinoa kustannusten pienentämiseen, vaikutuksen mukaisessa järjestyksessä:

1. **Valitse mallin koko oikein.** Arviointiporttisi läpäisevä pieni malli on lähes aina halvempi kuin suuren mallin käyttäminen, vaikka sekin läpäisisi portin. Käytä arviointia *osoittamaan*, että pieni malli on riittävän hyvä, sen sijaan että valitsisit varmuuden vuoksi oletusarvoisesti suurimman mallin.
2. **Reititä monimutkaisuuden mukaan.** Kuten edellä — maksa suuren mallin hinta vain pyynnöistä, jotka vaativat suuren mallin päättelykykyä.
3. **Hyödynnä välimuistia tehokkaasti.** Halvin mallikutsu on se, jota ei koskaan tehdä.

Arviointiportit ja kustannusten hallinta ovat saman toimintatavan kaksi puolta: arviointi määrittää *laadun alarajan*, ja reititys sekä välimuisti pitävät kustannukset mahdollisimman lähellä tätä *alarajaa*.

## Yrityskäyttöön liittyviä käyttöönottoseikkoja

**Hallinta.** Isännöidyt agentit perivät Foundryn RBAC:n, sisällön turvallisuuden ja auditointilokituksen. Määritä kullekin agentille hallittu identiteetti, jolla on vain sen tarvitsemat vähimmät käyttöoikeudet — vain luku -käyttöoikeus tietämyskantaan, rajattu käyttöoikeus tikettienhallinnan APIin, eikä mitään muuta.

**Ihmisen osallistuminen.** Joitakin toimintoja ei pidä automatisoida suoraan, koska niiden seuraukset ovat liian merkittäviä — hyvityksen myöntäminen, tilin poistaminen tai asian siirtäminen lakitiimille. Microsoft Agent Framework tukee **hyväksyntää vaativia** työkaluja: agentti ehdottaa toimintoa, suoritus keskeytetään, ihminen hyväksyy tai hylkää ehdotuksen ja työnkulku jatkuu. Näit tämän perusominaisuuden [oppitunnilla 6](../06-building-trustworthy-agents/README.md); tässä otat sen käyttöön.

**MCP tuotannossa.** [MCP](../11-agentic-protocols/README.md) antaa agentillesi mahdollisuuden käyttää ulkoisia työkaluja vakiomuotoisen rajapinnan kautta. Tuotannossa jokaista MCP-palvelinta on käsiteltävä epäluotettavana rajana: lukitse palvelinversio, suorita palvelinta rajatulla identiteetillä, validoi sen tulosteet äläkä koskaan paljasta sille salaisuuksia. MCP-palvelin on riippuvuus, ja riippuvuudet on päivitettävä, auditoitava ja nopeusrajoitettava.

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

Nämä kolme kaaviota — kehitys, käyttöönotto ja suoritus — kuvaavat samaa agenttia sen elinkaaren kolmessa vaiheessa. Seuraavassa harjoituksessa rakennat agentin.

## Käytännön harjoitus: tuotantovalmis asiakastukiagentti

Avaa [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ja käy se läpi alusta loppuun. Kokoat **Contoso-asiakastukiagentin**, johon on kytketty kaikki tuotantokäytön edellyttämät ominaisuudet:

1. **Työkalujen kutsuminen** — tilauksen tilan tarkistus ja tukipyyntöjen avaaminen.
2. **RAG** — käytäntökysymyksiin vastaaminen tietämyskannasta (Azure AI Search, ja muistissa oleva vararatkaisu, jonka ansiosta muistikirja toimii ilman Search-resurssia).
3. **Muisti** — asiakkaan muistaminen keskustelun vuorojen välillä.
4. **Mallien reititys** — monimutkaisuusluokittelija ohjaa jokaisen pyynnön pieneen tai suureen malliin.
5. **Vastausten välimuisti** — toistuvat kysymykset vastataan välimuistista.
6. **Ihmisen hyväksyntä** — tietyn rajan ylittävät hyvitykset keskeytetään ihmisen hyväksynnän ajaksi.
7. **Arviointiputki** — pieni offline-testijoukko pisteyttää agentin ja toimii julkaisun porttina.
8. **Havainnoitavuus** — OpenTelemetry-jäljitys jokaisen pyynnön ympärillä.

### Vaiheittainen esittely

Muistikirja on järjestetty niin, että jokainen tuotantokäytön huomio on omassa itsenäisessä, suoritettavassa osiossaan. Sen keskiössä on reitityksen ja välimuistin yhdistävä pyyntökäsittelijä:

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

Lue jokainen rivi — muistikirjan perustoiminnot on tarkoituksella pidetty pieninä, jotta mikään ei jää piiloon kehyskutsun taakse.

## Käyttöönotetun agentin validointi savutesteillä

Yllä oleva arviointiportti suoritetaan *offline-tilassa* agenttiobjektia vasten. Kun agentti on otettu käyttöön isännöitynä agenttina, tarvitset vielä yhden, entistä edullisemman tarkistuksen: **vastaako käyttöönotettu päätepiste oikeasti?**

Onnistunut käyttöönotto osoittaa vain, että ohjaustaso hyväksyi määrityksen – se ei osoita agentin vastaavan. Puuttuva riippuvuus, virheellinen mallireititys tai vanhentunut yhteys voi johtaa siihen, että käyttöönotto näyttää onnistuneelta mutta agentti ei palauta mitään. **Savutesti** havaitsee tämän sekunneissa jokaisen käyttöönoton yhteydessä ilman täyden arvioinnin kustannuksia.

Tämä repositorio sisältää käyttövalmiin savutestiputken, joka perustuu seuraavaan GitHub Actioniin: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Toimintoon kuuluvat:

- **Luettelo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisältää Contoson tukiajentille suunnatut kehotteet ja tarkistukset (käytäntöihin perustuvat vastaukset, tilaushaku, aiheessa pysyminen ja monivuoroisen keskusteluketjun jatkuvuus). Muiden oppituntien agenttien luettelot löytyvät sen rinnalta – katso [`tests/README.md`](../tests/README.md).
- **Työnkulku** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) kirjautuu sisään Azure OIDC:llä ja lähettää jokaisen kehotteen POST-pyynnöllä agentin Responses-päätepisteeseen. Tehtävä epäonnistuu, jos yksikin tarkistus ei täyty.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Suorita se **Actions** -välilehdeltä, kun agentti on otettu käyttöön, ja anna Foundry-projektisi päätepiste ja agentin nimi. Federoitu identiteetti kutsuu päätepistettä muuttamatta agenttia: anna sille rooli **Foundry Agent Consumer** agentissa tai projektissa, jos haluat testata useita agentteja. Ajattele kerroksia pyramidina: savutestit (onko se tavoitettavissa ja vastaako se?) suoritetaan jokaisen käyttöönoton yhteydessä, offline-arviointi (onko se riittävän hyvä julkaistavaksi?) suoritetaan ennen siirtämistä seuraavaan vaiheeseen ja online-arviointi (miten se toimii todellisessa käytössä?) on jatkuvaa.

## Osaamisen tarkistus

Testaa ymmärryksesi ennen kuin siirryt tehtävään.

**1. Kuinka suuri osa tuotantoagentista on karkeasti arvioiden ”malli”, ja mistä loppu koostuu?**

<details>
<summary>Vastaus</summary>

Malli on pienempi osa järjestelmää – sen osuudeksi mainitaan usein noin 20 %. Loppu on operatiivista perusrakennetta: isännöintiä ja versiointia, identiteetin ja RBAC:n hallintaa, ulkoistettua tilaa, virheiden käsittelyä, kustannusten seurantaa, arviointia ja ihmisen osallistumista edellyttäviä kontrolleja. Tuotantoon siirtymisessä on enimmäkseen kyse kaiken rakentamisesta *päättelysilmukan* ympärille.
</details>

**2. Milloin valitsisit Hosted Agentin asiakassovelluksen isännöimän agentin sijaan?**

<details>
<summary>Vastaus</summary>

Valitse isännöity agentti, kun haluat säilyttää oman viitekehyksesi ja päättelysilmukkasi samalla, kun Foundry hallitsee säiliöiden isännöintiä, päätepistettä, skaalausta, identiteettiä ja havainnoitavuutta. Ylläpidät edelleen omaa koodiasi ja riippuvuuksiasi. Valitse asiakassovelluksen isännöimä agentti, kun koodin on pysyttävä oman sovelluksesi prosessissa. Valitse kehoteagentti, kun haluat Foundryn vastaavan myös orkestroinnista.
</details>

**3. Miksi skaalautuvan agentin on oltava tilaton oman prosessinsa muistissa?**

<details>
<summary>Vastaus</summary>

Jotta mikä tahansa instanssi voi käsitellä minkä tahansa pyynnön, mikä mahdollistaa horisontaalisen skaalauksen ilman pysyviä istuntosidoksia. Käyttäjäkohtainen keskustelutila ulkoistetaan keskusteluketjujen tallennuspaikkaan tai muistipalveluun. Jos tila olisi prosessin muistissa, se katoaisi uudelleenkäynnistyksessä eikä kuormaa voisi jakaa vapaasti.
</details>

**4. Minkä ongelman mallireititys ratkaisee, ja miten se liittyy arviointiin?**

<details>
<summary>Vastaus</summary>

Reititys ohjaa yksinkertaiset pyynnöt pienelle, edulliselle ja nopealle mallille ja varaa suuren mallin varsinaista päättelyä varten, mikä hillitsee sekä viivettä että kustannuksia. Se liittyy arviointiin, koska arviointi *osoittaa* pienen mallin olevan riittävän hyvä tietynlaisille pyynnöille – reititys ilman arviointia on arvailua.
</details>

**5. Mikä on ”arviointiportti” ja missä kohtaa elinkaarta se sijaitsee?**

<details>
<summary>Vastaus</summary>

Arviointiportti suorittaa offline-testijoukon uudella agenttiversiolla ja estää käyttöönoton, ellei läpäisyaste ylitä kynnysarvoa. Se sijaitsee elinkaaressa versioinnin ja käyttöönoton välissä, joten laatu on julkaisun edellytys eikä asia, joka tarkistetaan vasta julkaisun jälkeen.
</details>

**6. Miksi MCP-palvelinta on tuotannossa pidettävä epäluotettavana rajapintana?**

<details>
<summary>Vastaus</summary>

Koska se on ulkoinen riippuvuus, jota agenttisi kutsuu. Sen versio on lukittava, sitä on ajettava rajatuilla oikeuksilla varustetulla identiteetillä, sen tuotokset on validoitava, sen kutsumäärää on rajoitettava eikä sille saa koskaan paljastaa salaisuuksia – aivan kuten minkä tahansa kolmannen osapuolen riippuvuuden kohdalla. Sen tuotokset vaikuttavat agenttisi päättelyyn, joten niiden luottaminen ilman validointia on turvallisuusriski.
</details>

**7. Millä yksittäisellä muutoksella on yleensä suurin vaikutus tuotantoagentin kustannuksiin ja miksi?**

<details>
<summary>Vastaus</summary>

Mallin oikealla mitoituksella eli käyttämällä pienintä mallia, joka läpäisee arviointiportin. Kustannukset määräytyvät pääosin tokenien mukaan, ja laatuvaatimukset täyttävä pienempi malli on lähes aina edullisempi kuin suurempi. Välimuistin käyttö ja reititys vähentävät kustannuksia edelleen, mutta oikean perusmallin valinnalla on suurin välitön vaikutus.
</details>

**8. Mikä rooli span-attribuuteilla, kuten `customer.tier` ja `routed.model` on havainnoitavuudessa?**

<details>
<summary>Vastaus</summary>

Ne muuttavat raakajäljitteet liiketoimintakysymyksiksi, joihin voidaan vastata. Ilman attribuutteja käytössä on vain suuri määrä spaneja; niiden avulla voidaan kysyä esimerkiksi ”reititetäänkö yritysasiakkaat pienelle mallille liian usein?” tai ”mikä malli käsittelee hitaimmat pyyntömme?”. Attribuuttien avulla telemetriaa voidaan tarkastella toiminnan kannalta olennaisten ulottuvuuksien mukaan.
</details>

## Tehtävä

Ota harjoituksen asiakastukiagentti ja vahvista se tiettyä käyttötapausta varten: **SaaS-yrityksen tilauslaskutuksen tukiagentiksi.**

Palautuksesi tulee sisältää seuraavat asiat:

1. **Korvaa työkalut** laskutukseen liittyvillä työkaluilla: `get_subscription_status`, `get_invoice`ja `issue_credit` (yli $50:n hyvitykset vaativat ihmisen hyväksynnän).
2. **Lisää kolme RAG-dokumenttia** joissa käsitellään yrityksen hyvityskäytäntöä, laskutussykliä ja peruutuskäytäntöä.
3. **Laajenna arviointijoukkoa** vähintään kahdeksaan tapaukseen, joista vähintään kahden *tulee* käynnistää ihmisen hyväksyntää edellyttävä polku, ja varmista, että arviointiportti hyväksyy tai hylkää tapaukset oikein.
4. **Lisää kustannusraportti**: kun olet suorittanut agentilla kymmenen erilaista kyselyä, tulosta, kuinka monta ohjattiin pienelle mallille, kuinka monta suurelle mallille ja kuinka moneen vastattiin välimuistista.

Kirjoita lyhyt kappale (Markdown-soluun) jossa kerrot, minkä mallireitityssäännön valitsit ja miten validoisit sen todellisella liikenteellä. Yhtä oikeaa vastausta ei ole – arvioinnissa tarkastellaan, oletko yhdistänyt tuotannon eri näkökohdat johdonmukaisesti.

## Yhteenveto

Tällä oppitunnilla siirsit agentin prototyypistä tuotantoon Microsoft Foundryn avulla:

- Tuotantoon siirtymisessä on enimmäkseen kyse mallia ympäröivästä **operatiivisesta perusrakenteesta** – isännöinnistä, identiteetistä, tilasta, virheiden käsittelystä, kustannuksista, laadusta ja luottamuksesta.
- Opit kolme **käyttöönottomallia** – asiakassovelluksen isännöimät agentit, Hosted Agents ja Agent Workflows – sekä sen, milloin kukin sopii käyttöön.
- Kävit läpi **agentin elinkaaren**, jossa offline- **arviointi toimii julkaisuporttina** ja online-havainnoitavuus tuottaa tiedot virheistä takaisin testijoukkoon.
- Sovelsit **skaalausstrategioita** – tilatonta suunnittelua, mallireititystä, välimuistin käyttöä ja rajattua rinnakkaisuutta – ja yhdistit ne **kustannusten optimointiin**.
- Otit käyttöön **yritystason kontrollit**: RBAC:n, ihmisen tekemän hyväksynnän ja tuotantokäyttöön turvallisen MCP-integraation.
- Rakensit **tuotantovalmiin asiakastukiagentin** joka yhdistää kaikki nämä näkökohdat suoritettavaksi koodiksi.

Seuraavalla oppitunnilla kuljetaan päinvastaiseen suuntaan: sen sijaan, että skaalaisit agentteja pilveen, tuot ne *alas* yhdelle kehittäjän koneelle ja suoritat ne kokonaan paikallisesti.

## Lisäresurssit

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundryn dokumentaatio</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Servicen yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Edellinen oppitunti

[Tietokoneen käyttöön tarkoitettujen agenttien rakentaminen (CUA)](../15-browser-use/README.md)

## Seuraava oppitunti

[Paikallisten tekoälyagenttien luominen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->