# Paikallisten tekoälyagenttien luominen Microsoft Foundry Localin ja Qwenin avulla

![Paikallisten tekoälyagenttien luominen](../../../translated_images/fi/lesson-17-thumbnail.f86434c595a408fc.webp)

Edellisessä oppitunnissa skaalattiin agentteja *pilveen*. Tämä tuo ne *alas* yhdelle koneelle. Lopuksi sinulla on toimiva insinööriassistentti, joka tekee päättelyjä, kutsuu työkaluja, lukee tiedostojasi ja etsii dokumentaatiota — **ilman yhtään pilvipohjaista inferenssikutsua.**

Miksi haluaisit tämän? Kolme syytä, jotka tulevat jatkuvasti esiin todellisessa insinöörityössä:

- **Yksityisyys.** Koodi ja dokumentit eivät koskaan poistu koneelta. Ei kehotetta, ei leikettä, ei asiakasdataa ylitä verkkorajaa.
- **Kustannukset.** Paikallinen inferenssi ei aiheuta token-kohtaista laskutusta. Voit toistaa prosessia koko päivän sähkön hinnalla.
- **Offline-tila.** Lentokoneessa, suojatussa tilassa tai häiriön aikana agentti toimii silti.

Kiista on siinä, että vaihdat huippumallisen pilvimallin **Pieneen kielimalliin (SLM)**, joka pyörii CPU:lla, GPU:lla tai NPU:lla. Tämä oppitunti käsittelee agenttien rakentamista, jotka ovat *hyviä* tämän rajoitteen puitteissa sen sijaan, että tekisit kuin rajoitetta ei olisi.

## Johdanto

Tämä oppitunti kattaa:

- **Pienet kielimallit (SLM)** — mitä ne ovat, missä ne loistavat ja missä eivät.
- **Microsoft Foundry Local** — runtime, joka lataa ja palvelee malleja laitteella **OpenAI-yhteensopivan API:n** kautta.
- **Qwen-funktiokutsumallit** — SLM-malleja, jotka luotettavasti tuottavat työkalukutsuja, mikä tekee paikallisista *agenteista* (ei pelkästään paikallisesta chatista) mahdollisia.
- **Paikalliset työkalut, paikallinen RAG ja paikallinen MCP** — antamassa agentille kykyjä ilman pilveä.
- **Hybridimallit** — milloin pitää asiat paikallisina ja milloin käyttää pilveä.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Selittää SLM:ien kompromissit ja valita sopivia paikallisen agentin käyttötapauksia.
- Palvella Qwen-mallia paikallisesti Foundry Localilla ja muodostaa yhteys siihen OpenAI-yhteensopivan päätteen kautta.
- Rakentaa työkalukutsuvan agentin, joka toimii kokonaan työasemallasi.
- Lisätä paikallinen RAG omien dokumenttiesi päälle paikallisella vektorikirjastolla (Chroma).
- Yhdistää agentti paikalliseen MCP-palvelimeen ja pohtia hybridi paikallinen/pilvi -rakenteita.

## Edellytykset

Tämä oppitunti olettaa, että olet käynyt läpi aikaisemmat oppitunnit ja hallitset seuraavat asiat:

- [Työkalujen käyttö](../04-tool-use/README.md) (Oppitunti 4) ja [Agenttinen RAG](../05-agentic-rag/README.md) (Oppitunti 5).
- [Agenttiset protokollat / MCP](../11-agentic-protocols/README.md) (Oppitunti 11).
- [Microsoft Agent Frameworkin](../14-microsoft-agent-framework/README.md) (Oppitunti 14).

Tarvitset myös:

- Kehittäjätyöaseman. **8 GB RAM on realistinen minimi**; 16 GB+ tekee työskentelystä mukavaa. GPU tai NPU auttaa, mutta ei ole välttämätön.
- **Microsoft Foundry Local** asennettuna (katso alla oleva asennusosio).
- Python 3.12+ ja tämän repositorion paketit [`requirements.txt`](../../../requirements.txt), sekä `foundry-local-sdk` (2.x), `openai` ja `chromadb` tätä oppitunnin koodia varten.

## Pienet kielimallit: oikea työkalu paikalliseen työhön

Huippuluokan pilvimallissa on satoja miljardeja parametreja ja datakeskus sen takana. Pienellä kielimallilla on muutama miljardi parametria ja sen täytyy mahtua kannettavan muistiin. Tämä ero asettaa selkeät odotukset.

**SLM:t ovat hyviä:**

- Rakenteellisissa, rajatuissa tehtävissä — luokittelu, tiedon poiminta, yhteenvedon tekeminen tunnetusta dokumentista.
- **Työkalukutsuissa** — päätetään, mitä funktiota kutsutaan ja millä argumenteilla.
- Nopeissa, halvoissa ja yksityisissä iteraatioissa omalla datallasi.

**SLM:t ovat heikompia:**

- Avoimissa, moniportaisissa päättelyissä laajan kontekstin yli.
- Laajassa maailmantuntemuksessa (ne ovat nähneet vähemmän ja unohtavat enemmän).

Paikallisten agenttien voittostrategia on siis: **anna SLM:n orkestroida ja anna työkalujen tehdä raskas työ.** Mallin ei tarvitse *tuntea* koodikantaasi — sen täytyy tietää, milloin kutsua `read_file` ja `search_docs`. Tämä hyödyntää suoraan SLM:n vahvuuksia.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** on kevyt runtime, joka lataa, hallinnoi ja palvelee malleja kokonaan koneellasi. Sen meille tärkein ominaisuus on, että se tarjoaa **OpenAI-yhteensopivan HTTP-päätteen** — mikä tarkoittaa, että OpenAI SDK ja Microsoft Agent Frameworkin OpenAI-asiakas toimivat siten muokkaamalla vain `base_url`. Kaikki opittu agenttien rakentamisesta siirtyy suoraan; ainoa muutos on se, että pääte siirtyy pilvestä `localhost`.

Foundry Local valitsee myös automaattisesti parhaan mallin kokoonpanon laitteistollesi — oli se sitten CPU, CUDA/GPU tai NPU — niin sinun ei tarvitse tehdä laitekohtaisia optimointeja.

### Asennus

Asenna Foundry Local (katso [dokumentaatio](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) käyttöjärjestelmällesi) ja varmista sitten, että se toimii:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kun palvelu on käynnissä, sinulla on paikallinen OpenAI-yhteensopiva pääte (tyypillisesti `http://localhost:PORT/v1`). Muistikirja käyttää `foundry-local-sdk` mallin lataamiseen ja päätteen käynnistämiseen, ja lukee URL-osoitteen SDK:sta, joten sinun ei tarvitse määrittää porttia kovakoodattuna.

## Qwen-funktiokutsut: miksi ne ovat tärkeitä

Agentti on vain agentti, jos se osaa kutsua työkaluja. Monet SLM:t pystyvät keskustelemaan, mutta tuottavat epäluotettavia, virheellisiä työkalukutsuja. **Qwen**-mallit on koulutettu funktiokutsuihin ja ne tuottavat johdonmukaisesti hyvin muodostettuja työkalukutsu-rakenteita — mikä tekee paikallisesta chat-mallista paikallisen *agentin*.

Prosessi on se tuttu työkalukutsusilmukka, jonka tunnet, mutta ajetaan paikallisesti laitteella:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Paikallinen RAG

Dokumentaation haku on paikka, jossa paikalliset agentit ansaitsevat paikkansa. Sen sijaan, että toivot SLM:n muistaneen kehysdokumenttisi, upotat ne **paikalliseen vektorikantaan** ja annat agentin hakea tarvittavat osat pyynnön mukaan.

Käytämme **Chromaa**, upotettua vektorivarastoa, joka pyörii prosessissa ilman hallittavaa palvelinta. Pipeline on täysin paikallinen: paikallinen upotusmalli → paikalliset vektorit → paikallinen haku → paikallinen SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Tämä on sama Agentic RAG -malli kuin Oppitunnissa 5 — ainoa muutos on, että kaikki komponentit ajetaan omalla koneellasi.

## Paikalliset MCP-palvelimet

[MCP](../11-agentic-protocols/README.md) on siirtoprotokolla, ei pilvipalvelu. MCP-palvelin voi toimia paikallisena prosessina `stdio`:lla, tarjoten työkaluja agentillesi standardiprotokollan kautta. Tämä antaa sinun hyödyntää kasvavaa MCP-palvelimien ekosysteemiä — tiedostojärjestelmän käyttöä, git-toimintoja, tietokantahakuja — kokonaan offline-tilassa.

Turvallisuusnäkökulma on erilainen kuin pilvessä, mutta ei poissa: paikallinen MCP-palvelin toimii käyttäjäoikeuksillasi, joten rajoita, mitä se saa käsitellä (projektihakemisto, ei koko kotihakemistosi) ja käsittele sen tuottamat tulokset syötteinä, jotka pitää validoida.

## Hybridit pilvi- ja paikallismallit

Paikallisuus ensin ei tarkoita pelkästään paikallista. Kypsät järjestelmät reitittävät herkkyyden ja vaikeuden mukaan:

| Tilanne | Missä ajetaan |
| --- | --- |
| Herkkä koodi/data tai offline-tila | **Paikallinen SLM** |
| Yksinkertainen, rajattu tehtävä | **Paikallinen SLM** (halpa, nopea) |
| Vaikea moniportainen päättely ei-herkällä datalla | **Pilvimalli** |
| Kaikki, häiriön aikana | **Paikallinen SLM** (sulavasti heikentyvä) |

Tämä peilaa mallin reititystä (Lesson 16) — paitsi että yksi "malleista" on nyt oma koneesi. Vankka toteutus varautuu paikalliseen ajamiseen, jos pilvi ei ole saatavilla, jolloin agentti heikkenee laadultaan sulavasti sen sijaan, että epäonnistuu kokonaan.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Käytännön työpaja: paikallinen insinööriassistentti

Avaa [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ja käy läpi se. Rakennat **paikallisen insinööriassistentin**, joka toimii kokonaan työasemallasi ja voi:

1. **Kutsua työkaluja** — Qwen-funktiokutsuilla Foundry Localin kautta.
2. **Tehdä paikallisia tiedostotoimia** — listata ja lukea tiedostoja projektihakemistossa.
3. **Analysoida koodia** — raportoida perusmittareita lähdetiedostosta.
4. **Etsiä dokumentaatiota** — paikallisesti RAG Chroman avulla docs-kansiosta.
5. **Käyttää MCP:tä** — yhdistää paikalliseen MCP-palvelimeen (hyväksyen pehmeän hypyn, jos sitä ei ole määritetty).

Pilvipohjaista inferenssiä ei käytetä missään vaiheessa.

### Kävely läpi

Assistentti yhdistyy Foundry Localiin OpenAI-yhteensopivan päätteen kautta, joten agenttikoodi näyttää lähes identtiseltä kuin pilviopetuksissa — ainoastaan asiakas muuttuu:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Työkalut ovat tavallisia Python-funktioita, jotka on rajattu projektihakemistoon:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Huomioi hiekkalaatikkotarkistus — jopa paikallisesti työkalu, joka lukee mielivaltaisia polkuja, on riski. Muistikirja rajaa kaikki työkalut yhteen projektin juureen.

## Tietotarkastus

Testaa ymmärrystäsi ennen tehtävään siirtymistä.

**1. Anna kaksi konkreettista syytä ajaa agentti paikallisesti pilven sijaan.**

<details>
<summary>Vastaus</summary>

Mikä tahansa kaksi seuraavista: **yksityisyys** (koodi ja data eivät koskaan poistu koneelta), **kustannukset** (ei token-kohtaista laskutusta inferenssistä) ja **offline-toiminta** (toimii ilman verkkoa — lentokoneessa, suojattuna tilana tai häiriön aikana). Sääntelyvaatimukset, jotka kieltävät datan lähettämisen laitteesta ulos, ovat tavallinen yksityisyyden syy.
</details>

**2. Mikä on suositeltu työnjako SLM:n ja sen työkalujen välillä paikallisessa agentissa ja miksi?**

<details>
<summary>Vastaus</summary>

Anna SLM:n **orkestroida** (päättää, mitä työkalua kutsutaan ja millä argumenteilla) ja anna **työkalujen tehdä raskas työ** (lukea tiedostoja, hakea dokumentteja, laskea tuloksia). SLM:t ovat vahvoja rajattujen päätösten, kuten työkalujen valinnan, tekemisessä, mutta heikompia laajassa tiedon hallinnassa ja monivaiheisessa päättelyssä, joten työkaluihin tukeutuminen hyödyntää niiden vahvuuksia.
</details>

**3. Mikä mahdollistaa pilviagenttikoodin uudelleenkäytön Foundry Localin kanssa?**

<details>
<summary>Vastaus</summary>

Foundry Local tarjoaa **OpenAI-yhteensopivan HTTP-päätteen**. OpenAI SDK ja Agent Frameworkin OpenAI-asiakas toimivat sen kanssa vaihtamalla ainoastaan `base_url` (ja käyttämällä paikallista paikkamerkki-API-avainta). Muuten agenttikoodi pysyy samana.
</details>

**4. Miksi juuri Qwen-funktiokutsumallia käytetään eikä mitä tahansa SLM:ää?**

<details>
<summary>Vastaus</summary>

Koska agentin täytyy tuottaa luotettavia, hyvin muodostettuja **työkalukutsuja**. Monet SLM:t voivat keskustella, mutta tuottavat usein väärinmuotoiltuja tai epäjohdonmukaisia työkalukutsurakenteita. Qwen-mallit on koulutettu funktiokutsuihin ja ne tuottavat johdonmukaisia kutsuja, mikä muuttaa paikallisen chat-mallin toimivaksi paikalliseksi agentiksi.
</details>

**5. Mitkä komponentit paikallisessa RAG-pipelinessa ajetaan koneellasi?**

<details>
<summary>Vastaus</summary>

Kaikki: upotusmalli, vektorikanta (Chroma, levyllä), hakuvaihe ja SLM. Dokumentit upotetaan paikallisesti, tallennetaan paikallisesti, haetaan paikallisesti ja niistä päättelyt suorittaa paikallinen malli — mikään komponentti ei ota yhteyttä pilveen.
</details>

**6. Paikallinen MCP-palvelin toimii koneellasi. Onko se automaattisesti turvallinen? Mitä varotoimia sinun silti tulisi tehdä?**

<details>
<summary>Vastaus</summary>

Ei. Paikallinen MCP-palvelin toimii käyttäjäoikeuksillasi, joten se voi käsitellä kaikkea, mihin sinulla on oikeus. Rajoita sen käyttöä tarpeeseen (esim. yksittäiseen projektihakemistoon koko kotihakemiston sijaan) ja käsittele sen tulokset syötteinä, jotka pitää validoida ennen toimia.
</details>

**7. Kuvaile järkevä hybridireitityssääntö, joka sisältää paikallisen mallin.**

<details>
<summary>Vastaus</summary>

Reititä herkät tai offline-pyynnöt paikalliselle SLM:lle; reititä yksinkertaiset rajatut tehtävät paikalliselle SLM:lle nopeuden ja kustannusten vuoksi; reititä vaikea moniportainen päättely ei-herkällä datalla pilvimallille; ja palaudu paikalliseen SLM:ään, jos pilvi ei ole saatavilla, jolloin agentti heikkenee sulavasti sen sijaan, että epäonnistuu kokonaan. Tämä on mallin reititys (Oppitunti 16), jossa paikallinen kone on yksi malleista.
</details>

**8. Mikä on realistinen minimimäärä RAMia paikallisen agentin ajamiselle tässä oppitunnissa, ja mitä enemmän RAMia antaa sinulle?**

<details>
<summary>Vastaus</summary>

Noin **8 GB** on realistinen minimi; 16 GB+ on mukavampi. Enemmän RAMia antaa sinun ajaa suurempia ja kykenevämpiä malleja sekä pitää enemmän kontekstia muistissa. GPU tai NPU nopeuttaa inferenssiä, mutta ei ole välttämätön — Foundry Local valitsee CPU-rakenteen, jos kiihdytintä ei ole.
</details>

## Tehtävä

Laajenna paikallinen insinööriassistentti **paikalliseksi dokumentaation tarkastajaksi** pienessä valitsemassasi projektissa (voit käyttää tätä repositoriota opetuskansionaan).

Palautuksesi tulisi:

1. **Indeksoida oikea docs/koodikansio** Chromaan (vähintään viisi tiedostoa).
2. **Lisää `find_todos`-työkalu**, joka skannaa projektin `TODO`/`FIXME`-kommenttien varalta ja palauttaa ne tiedoston ja rivinumeron kanssa — säilyttäen saman hiekkalaatikon tarkistuksen kuin `read_file`.
3. **Kysy agentilta kolme kysymystä**, jotka pakottavat sen yhdistämään työkalut: yksi puhdas RAG-kysymys, yksi, joka vaatii tietyn tiedoston lukemista, ja yksi, joka vaatii TODO-listojen löytämistä.
4. **Mittaa se**: aikatauluta jokainen kolmesta vastauksesta ja kirjaa ne markdown-soluun. Kommentoi, onko viive hyväksyttävissä suunnitellussa työnkulussasi.

Kirjoita sitten lyhyt kappale siitä, **mitä siirrät pilveen ja mitä pidät paikallisena** tälle tarkastajalle ja miksi. Sinua arvioidaan siitä, ovatko paikalliset komponentit yhdistetty oikein ja onko hybridi-päättelysi perusteltua — ei mallin laadusta.

## Yhteenveto

Tässä oppitunnissa rakensit agentin, joka toimii kokonaan omalla koneellasi:

- **SLM:t** vaihtavat laajuuden yksityisyyteen, kustannuksiin ja offline-toimintaan — ja loistavat, kun ne **orchestroi työkaluja** sen sijaan, että kantaisivat kaiken tiedon itse.
- **Foundry Local** palvelee malleja laitteessa **OpenAI-yhteensopivan rajapinnan** takana, joten pilviagenttikoodisi siirtyy yhdellä rivin muutoksella.
- **Qwen-funktioiden kutsumismallit** tekevät luotettavan paikallisen työkalukutsun — ja siten paikallisten *agenttien* — mahdolliseksi.
- **Local RAG** (Chroma) ja **local MCP** antavat agentille kyvykkyyden ilman koneesta poistumista.
- **Hybridimallit** antavat ohjata herkkyyden ja vaikeuden mukaan, paikallisen toimiessa sulavasti varafall-backinä.

Tämä täydentää käyttöönoton kehän: Oppitunti 16 skaalasi agentteja Microsoft Foundryyn, ja tämä oppitunti skaalaa ne alas yhdelle työasemalle. Seuraava oppitunti käsittelee käyttöönotettujen agenttien suojaamista.

## Lisäresurssit

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local -dokumentaatio</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry -dokumentaatio</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen-funktiokutsujen dokumentaatio</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vektoritietokanta</a>

## Edellinen oppitunti

[Skaalautuvien agenttien käyttöönotto](../16-deploying-scalable-agents/README.md)

## Seuraava oppitunti

[AI-agenttien suojaaminen](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->