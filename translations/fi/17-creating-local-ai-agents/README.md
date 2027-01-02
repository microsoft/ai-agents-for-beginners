# Paikallisten tekoälyagenttien luominen Microsoft Foundry Localin ja Qwenin avulla

![Paikallisten tekoälyagenttien luominen](../../../translated_images/fi/lesson-17-thumbnail.f86434c595a408fc.webp)

Edellisellä oppitunnilla agentit skaalattiin *ylöspäin* pilveen. Tällä oppitunnilla ne tuodaan *alas* yhteen tietokoneeseen. Oppitunnin päätteeksi sinulla on toimiva tekninen avustaja, joka päättelee, kutsuu työkaluja, lukee tiedostojasi ja hakee dokumentaatiosta — **ilman yhtäkään pilvessä tehtävää päättelykutsua.**

Miksi haluaisit tämän? Tässä kolme syytä, joita tulee jatkuvasti vastaan käytännön insinöörityössä:

- **Tietosuoja.** Koodi ja dokumentit eivät koskaan poistu tietokoneelta. Yksikään kehote, koodinpätkä tai asiakastieto ei ylitä verkkorajaa.
- **Kustannukset.** Paikallisessa päättelyssä ei ole token-kohtaista laskua. Voit iteroida koko päivän sähkön hinnalla.
- **Verkottomuus.** Lentokoneessa, suojatussa tilassa tai käyttökatkon aikana agentti toimii edelleen.

Kääntöpuolena on se, että vaihdat huipputason pilvimallin **pieneen kielimalliin (SLM)** , joka toimii suorittimella, grafiikkasuorittimella tai NPU:lla. Tällä oppitunnilla rakennetaan agentteja, jotka ovat *hyviä* näissä rajoissa sen sijaan, että teeskenneltäisiin, ettei rajoituksia ole.

## Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- **Pienet kielimallit (SLM:t)** — mitä ne ovat, missä ne loistavat ja missä eivät.
- **Microsoft Foundry Local** — ajonaikainen ympäristö, joka lataa ja tarjoaa malleja laitteella **OpenAI-yhteensopivan API:n**.
- **Qwenin funktiokutsumallit** — SLM:t, jotka tuottavat luotettavasti työkalukutsuja, mikä mahdollistaa paikallisten *agenttien* (eikä vain paikallisen keskustelun) käytön.
- **Paikalliset työkalut, paikallinen RAG ja paikallinen MCP** — agentille ominaisuuksien antaminen ilman pilveä.
- **Hybridimallit** — milloin kannattaa pysyä paikallisessa ympäristössä ja milloin käyttää pilveä.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Selittää SLM:ien kompromissit ja valita sopivia paikallisen agentin käyttökohteita.
- Tarjota Qwen-mallia paikallisesti Foundry Localin avulla ja yhdistää siihen OpenAI-yhteensopivan päätepisteen kautta.
- Rakentaa työkalukutsuja tekevän agentin, joka toimii kokonaan työasemallasi.
- Lisätä paikallisen RAG-haun omista dokumenteistasi paikallisen vektoritietokannan avulla (Chroma).
- Yhdistää agentin paikalliseen MCP-palvelimeen ja arvioida paikallisen ja/pilven yhdistelmäratkaisuja.

## Esitiedot

Tällä oppitunnilla oletetaan, että olet suorittanut aiemmat oppitunnit ja hallitset seuraavat asiat:

- [Työkalujen käyttö](../04-tool-use/README.md) (Oppitunti 4) ja [Agenttinen RAG](../05-agentic-rag/README.md) (Oppitunti 5).
- [Agenttiprotokollat / MCP](../11-agentic-protocols/README.md) (Oppitunti 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Oppitunti 14).

Tarvitset myös seuraavat:

- Kehittäjän työasema. **8 Gt RAM-muistia on realistinen vähimmäismäärä**; 16 Gt tai enemmän on mukava määrä. Grafiikkasuoritin tai NPU auttaa, mutta ei ole välttämätön.
- **Microsoft Foundry Local** asennettuna (katso alla oleva asennusosio).
- Python 3.12+ sekä repositorion paketit [`requirements.txt`](../../../requirements.txt), sekä `foundry-local-sdk` (2.x), `openai`ja `chromadb` tätä oppituntia varten.

## Pienet kielimallit: oikea työkalu paikalliseen työhön

Huipputason pilvimallissa on satoja miljardeja parametreja ja sen taustalla datakeskus. SLM:ssä on muutamia miljardeja parametreja, ja sen on mahduttava kannettavan tietokoneesi RAM-muistiin. Tämä ero asettaa odotuksille selkeät rajat.

**SLM:t soveltuvat hyvin seuraaviin::**

- Rajatut, tarkkarajaiset tehtävät — luokittelu, poiminta ja tunnetun dokumentin tiivistäminen.
- **Työkalukutsut** — päätökset siitä, mitä funktiota kutsutaan ja millä argumenteilla.
- Nopea, edullinen ja yksityinen iterointi omilla tiedoillasi.

**SLM:t ovat heikompia seuraavissa::**

- Avoin, useita päättelyvaiheita sisältävä päättely laajassa kontekstissa.
- Laaja-alainen maailmantieto (ne ovat nähneet vähemmän ja unohtavat enemmän).

Siksi paikallisten agenttien toimiva strategia on seuraava: **anna SLM:n ohjata toimintaa ja anna työkalujen hoitaa raskas työ.** Mallin ei tarvitse *tuntea* koodikantaasi — sen pitää tietää, milloin kutsua `read_file` ja `search_docs`. Tämä hyödyntää suoraan SLM:n vahvuuksia.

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

**Microsoft Foundry Local** on kevyt ajonaikainen ympäristö, joka lataa, hallinnoi ja tarjoaa malleja kokonaan tietokoneellasi. Meille sen tärkein ominaisuus on, että se tarjoaa **OpenAI-yhteensopivan HTTP-päätepisteen** — eli OpenAI SDK ja Microsoft Agent Frameworkin OpenAI-asiakas toimivat sen kanssa, kun vain `base_url`vaihdetaan. Kaikki oppimasi agenttien rakentamisesta siirtyy suoraan käyttöön; vain päätepiste siirtyy pilvestä `localhost`.

Foundry Local valitsee myös automaattisesti laitteistollesi parhaan malliversion — CPU-version, CUDA-/GPU-version tai NPU-version — joten sinun ei tarvitse optimoida erikseen jokaista tietokonetta varten.

### Asennus

Asenna Foundry Local (katso [dokumentaatiosta](https://learn.microsoft.com/azure/foundry-local/get-started) käyttöjärjestelmääsi koskevat ohjeet), ja varmista sitten, että se toimii:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kun palvelu on käynnissä, käytettävissäsi on paikallinen, OpenAI-yhteensopiva päätepiste (yleensä `http://localhost:PORT/v1`). Muistikirja käyttää `foundry-local-sdk` mallin lataamiseen ja käyttöönottoon sekä päätepisteen käynnistämiseen. Se lukee URL-osoitteen SDK:sta, joten sinun ei tarvitse määrittää porttia suoraan.

## Qwenin funktiokutsut: miksi niillä on merkitystä

Agentti on agentti vain, jos se pystyy kutsumaan työkaluja. Monet SLM:t pystyvät keskustelemaan, mutta niiden työkalukutsut ovat epäluotettavia tai virheellisesti muodostettuja. **Qwen** -mallit on koulutettu funktiokutsuihin, ja ne tuottavat johdonmukaisesti hyvin muodostettuja työkalukutsurakenteita — juuri tämä muuttaa paikallisen keskustelumallin paikalliseksi *agentiksi*.

Työnkulku on tavallinen, jo tuntemasi työkalukutsusilmukka, mutta se suoritetaan laitteella:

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

Dokumentaation haku on alue, jolla paikalliset agentit pääsevät oikeuksiinsa. Sen sijaan, että toivoisit SLM:n muistavan kehysrakenteesi dokumentaation, upotat dokumentaation **paikalliseen vektoritietokantaan** ja annat agentin hakea olennaiset tekstikatkelmat tarpeen mukaan.

Käytämme **Chromaa**, , prosessin sisällä toimivaa upotettua vektoritietokantaa, jonka hallintaan ei tarvita palvelinta. Koko käsittelyketju on paikallinen: paikallinen upotusmalli → paikalliset vektorit → paikallinen haku → paikallinen SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Tämä on sama agenttisen RAG:n malli kuin oppitunnilla 5 — ainoana erona on, että kaikki osat toimivat tietokoneellasi.

## Paikalliset MCP-palvelimet

[MCP](../11-agentic-protocols/README.md) on siirtoprotokolla, ei pilvipalvelu. MCP-palvelin voi toimia paikallisena prosessina `stdio`, ja tarjota työkaluja agentillesi vakioprotokollan kautta. Näin voit käyttää uudelleen kasvavaa MCP-palvelinten ekosysteemiä — tiedostojärjestelmän käyttöä, git-toimintoja ja tietokantakyselyitä — kokonaan verkotta.

Tietoturvanäkökulma on erilainen kuin pilvessä, mutta turvallisuutta tarvitaan silti: paikallinen MCP-palvelin toimii edelleen käyttäjän oikeuksilla, joten rajaa, mihin se voi päästä käsiksi (esimerkiksi projektihakemistoon, ei koko kotihakemistoosi) ja käsittele sen tuloksia syötteinä, jotka on tarkistettava.

## Pilven ja paikallisen ympäristön yhdistelmämallit

Paikallisuus etusijalla ei tarkoita, että kaiken pitäisi toimia vain paikallisesti. Kypsät järjestelmät reitittävät pyynnöt tietojen arkaluonteisuuden ja tehtävän vaikeuden mukaan:

| Tilanne | Suorituspaikka |
| --- | --- |
| Arkaluonteinen koodi / tai tiedot, tai verkkoyhteyttä ei ole | **Paikallinen SLM** |
| Yksinkertainen, tarkkarajainen tehtävä | **Paikallinen SLM** (edullinen ja nopea) |
| Vaikea, useita päättelyvaiheita sisältävä päättely ei-arkaluonteisilla tiedoilla | **Pilvimalli** |
| Kaikki tehtävät käyttökatkon aikana | **Paikallinen SLM** (toiminnan hallittu heikentyminen) |

Tämä vastaa **mallien reitityksen** ajatusta oppitunnilta 16 — paitsi että yksi ”malleista” on nyt oma tietokoneesi. Vankka ratkaisu siirtyy paikalliseen käyttöön, kun pilvi ei ole saatavilla, jolloin agentin laatu heikkenee sen sijaan, että se lakkaisi toimimasta kokonaan.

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

## Käytännön harjoitus: paikallinen tekninen avustaja

Avaa [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ja tee harjoitus. Rakennat **paikallisen teknisen avustajan** , joka toimii kokonaan työasemallasi ja pystyy seuraaviin:

1. **Kutsumaan työkaluja** — Qwenin funktiokutsujen kautta Foundry Localilla.
2. **Suorittamaan paikallisia tiedostotoimintoja** — luettelemaan ja lukemaan projektihakemiston tiedostoja.
3. **Analysoimaan koodia** — raportoimaan lähdetiedoston perustietoja.
4. **Hakemaan dokumentaatiosta** — paikallinen RAG-haku dokumentaatiokansiosta Chroman avulla.
5. **Käyttämään MCP:tä** — yhdistämään paikalliseen MCP-palvelimeen (ja ohittamaan toiminnon hallitusti, jos palvelinta ei ole määritetty).

Pilvipäättelyä ei käytetä missään vaiheessa.

### Vaiheittainen esittely

Avustaja yhdistyy Foundry Local -palveluun OpenAI-yhteensopivan päätepisteen kautta, joten agenttikoodi näyttää lähes samalta kuin pilveä käsittelevillä oppitunneilla — vain asiakas vaihtuu:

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

Työkalut ovat tavallisia Python-funktioita, joiden käyttö on rajattu projektihakemistoon:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Huomaa hiekkalaatikkotarkistus — myös paikallisessa käytössä mielivaltaisia polkuja lukeva työkalu on riski. Muistikirja rajaa jokaisen työkalun yhteen projektin juurihakemistoon.

## Osaamisen tarkistus

Testaa osaamisesi ennen tehtävän aloittamista.

**1. Kerro kaksi konkreettista syytä käyttää agenttia paikallisesti pilven sijaan.**

<details>
<summary>Vastaus</summary>

Kaksi seuraavista: **tietosuoja** (koodi ja tiedot eivät koskaan poistu tietokoneelta), **kustannukset** (ei token-kohtaista päättelylaskua), ja **offline-toiminta** (toimii ilman verkkoyhteyttä — lentokoneessa, suojatussa tilassa tai käyttökatkon aikana). Sääntelyyn liittyvät/vaatimukset, jotka kieltävät tietojen lähettämisen laitteen ulkopuolelle, ovat yleinen tietosuojaan liittyvä syy.
</details>

**2. Miten SLM:n ja sen työkalujen tehtävät kannattaa jakaa paikallisessa agentissa, ja miksi?**

<details>
<summary>Vastaus</summary>

Anna SLM:n **ohjata toimintaa** (eli päättää, mitä työkalua kutsutaan ja millä argumenteilla) ja anna **työkalujen hoitaa raskas työ** (kuten tiedostojen lukeminen, dokumenttien hakeminen ja tulosten laskeminen). SLM:t ovat hyviä rajatuissa päätöksissä, kuten työkalun valinnassa, mutta heikompia laaja-alaisessa tietämyksessä ja pitkissä, useita päättelyvaiheita sisältävissä tehtävissä. Työkaluihin tukeutuminen hyödyntää siis niiden vahvuuksia.
</details>

**3. Mikä mahdollistaa pilviagenttikoodin käyttämisen uudelleen Foundry Localin kanssa?**

<details>
<summary>Vastaus</summary>

Foundry Local tarjoaa **OpenAI-yhteensopivan HTTP-päätepisteen**. OpenAI SDK ja Agent Frameworkin OpenAI-asiakas toimivat sen kanssa, kun vaihdetaan vain `base_url` (ja käytetään paikallista paikkamerkki-API-avainta). Kaikki muu agenttikoodissa pysyy ennallaan.
</details>

**4. Miksi käytämme nimenomaan Qwenin funktiokutsumallia emmekä mitä tahansa SLM:ää?**

<details>
<summary>Vastaus</summary>

Koska agentin täytyy tuottaa luotettavia ja oikein muodostettuja **työkalukutsuja**. Monet SLM:t pystyvät keskustelemaan, mutta tuottavat virheellisiä tai epäjohdonmukaisia työkalukutsurakenteita. Qwen-mallit on koulutettu funktiokutsuihin, ja ne tuottavat johdonmukaisia työkalukutsuja, mikä muuttaa paikallisen keskustelumallin toimivaksi paikalliseksi agentiksi.
</details>

**5. Mitkä osat paikallisessa RAG-käsittelyketjussa toimivat tietokoneella?**

<details>
<summary>Vastaus</summary>

Kaikki osat: upotusmalli, vektoritietokanta (Chroma levyllä), hakuvaihe ja SLM. Dokumentit upotetaan, tallennetaan ja haetaan paikallisesti, ja paikallinen malli käsittelee niitä — mikään osa ei käytä pilveä.
</details>

**6. Paikallinen MCP-palvelin toimii tietokoneellasi. Tekeekö se siitä automaattisesti turvallisen? Mihin varotoimeen sinun pitäisi silti ryhtyä?**

<details>
<summary>Vastaus</summary>

Ei. Paikallinen MCP-palvelin toimii käyttäjän oikeuksilla, joten se voi käsitellä mitä tahansa, mihin sinäkin pääset käsiksi. Rajaa sen käyttöoikeudet tarpeellisiin kohteisiin (esimerkiksi yhteen projektihakemistoon koko kotihakemiston sijaan) ja käsittele sen tuloksia syötteinä, jotka on tarkistettava ennen kuin toimit niiden perusteella.
</details>

**7. Kuvaile järkevä reitityssääntö, jossa käytetään myös paikallista mallia.**

<details>
<summary>Vastaus</summary>

Reititä arkaluonteiset pyynnöt ja verkkoyhteyttä vailla olevat pyynnöt paikalliselle SLM:lle; reititä yksinkertaiset, tarkkarajaiset tehtävät paikalliselle SLM:lle nopeuden ja kustannusten vuoksi; reititä vaikea, useita päättelyvaiheita sisältävä päättely ei-arkaluonteisilla tiedoilla pilvimallille; ja siirry paikalliseen SLM:ään, jos pilvi ei ole saatavilla, jotta agentin suorituskyky heikkenee hallitusti eikä toiminta lakkaa. Kyse on mallien reitityksestä (oppitunnilta 16) , jossa paikallinen tietokone on yksi malleista.
</details>

**8. Mikä on realistinen vähimmäismäärä RAM-muistia tämän oppitunnin paikallisen agentin suorittamiseen, ja mitä lisämuisti mahdollistaa?**

<details>
<summary>Vastaus</summary>

Noin **8 Gt** on realistinen vähimmäismäärä; 16 Gt tai enemmän on mukava määrä. Lisämuistin ansiosta voit käyttää suurempia ja tehokkaampia malleja sekä pitää enemmän kontekstia muistissa. Grafiikkasuoritin tai NPU nopeuttaa päättelyä, mutta ei ole välttämätön — jos kiihdytintä ei ole käytettävissä, Foundry Local valitsee CPU-version.
</details>

## Tehtävä

Laajenna paikallinen tekninen avustaja **paikalliseksi dokumentaation tarkistajaksi** valitsemaasi pientä projektia varten (voit halutessasi käyttää jotakin tämän repositorion oppituntikansiota).

Palautuksesi tulee sisältää seuraavat:

1. **Indeksoi todellinen dokumentaation/koodikansio** Chroma-tietokantaan (vähintään viisi tiedostoa).
2. **Lisää `find_todos` työkalu** joka etsii projektista `TODO`/`FIXME` kommentteja ja palauttaa ne tiedosto- ja rivinumeroineen — säilyttäen saman hiekkalaatikkotarkistuksen kuin `read_file`.
3. **Esitä agentille kolme kysymystä** jotka pakottavat sen yhdistelemään työkaluja: yksi puhtaasti RAG-pohjainen kysymys, yksi tietyn tiedoston lukemista vaativa kysymys ja yksi TODO-merkintöjen etsimistä vaativa kysymys.
4. **Mittaa se**: Mittaa kunkin kolmen vastauksen kesto ja kirjaa ajat Markdown-soluun. Kommentoi, ovatko viiveet hyväksyttäviä suunnittelemaasi työnkulkuun.

Kirjoita sitten lyhyt kappale siitä, **mitä siirtäisit pilveen ja mitä pitäisit paikallisena** tämän tarkistajan kohdalla ja miksi. Arvioinnissa huomioidaan, onko paikalliset komponentit kytketty oikein yhteen ja onko hybridipäättelysi perusteltua — ei mallin laatua.

## Yhteenveto

Tässä oppitunnissa rakensit agentin, joka toimii kokonaan omalla koneellasi:

- **Pienet kielimallit** vaihtavat laaja-alaisuuden yksityisyyteen, edullisuuteen ja offline-käyttöön — ja loistavat, kun ne **orkestroivat työkaluja** sen sijaan, että sisältäisivät kaiken tiedon itse.
- **Foundry Local** tarjoaa malleja laitteessa **OpenAI-yhteensopivan päätepisteen**, kautta, joten pilviagenttisi koodi siirtyy käyttöön yhden rivin muutoksella.
- **Qwenin funktiokutsumallit** mahdollistavat luotettavan paikallisen työkalukutsunnan — ja siten paikalliset *agentit* mahdollisiksi.
- **Paikallinen RAG** (Chroma) ja **paikallinen MCP** antavat agentille uusia kykyjä ilman, että mitään poistuu koneelta.
- **Hybridiratkaisut** mahdollistavat reitityksen arkaluonteisuuden ja vaikeustason mukaan, ja paikallinen käsittely toimii joustavana varavaihtoehtona.

Tämä päättää käyttöönoton kehityskaaren: oppitunnissa 16 laajensit agentteja Microsoft Foundryyn, ja tässä oppitunnissa supistit ne yhdelle työasemalle. Seuraavassa oppitunnissa käsitellään käyttöönotettujen agenttien suojaamista.

## Lisäresurssit

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Localin dokumentaatio</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundryn dokumentaatio</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwenin funktiokutsujen dokumentaatio</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vektoritietokanta</a>

## Edellinen oppitunti

[Skaalautuvien agenttien käyttöönotto](../16-deploying-scalable-agents/README.md)

## Seuraava oppitunti

[Tekoälyagenttien suojaaminen](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->