# Paikallisten tekoälyagenttien luominen Microsoft Foundry Localin ja Qwenin avulla

![Paikallisten tekoälyagenttien luominen](../../../translated_images/fi/lesson-17-thumbnail.f86434c595a408fc.webp)

Edellisessä oppitunnissa agentteja skaalattiin *ylöspäin* pilveen. Tässä ne tuodaan *alas* yhdelle koneelle. Oppitunnin lopuksi sinulla on toimiva suunnitteluavustaja, joka päättelee, kutsuu työkaluja, lukee tiedostojasi ja hakee dokumentaatiosta — **ilman yhtäkään pilvessä tehtyä päättelykutsua.**

Miksi haluaisit tehdä niin? Tässä on kolme syytä, jotka tulevat jatkuvasti vastaan käytännön suunnittelutyössä:

- **Tietosuoja.** Koodi ja dokumentit eivät koskaan poistu koneelta. Kehotteet, koodinpätkät tai asiakastiedot eivät ylitä verkkorajaa.
- **Kustannukset.** Paikallisesta päättelystä ei tule tokenikohtaista laskua. Voit iteroida vaikka koko päivän sähkön hinnalla.
- **Verkkoyhteyden puuttuminen.** Lentokoneessa, turvallisessa laitoksessa tai käyttökatkon aikana agentti toimii silti.

Haittapuolena on, että vaihdat pilven huippumallin **pieneen kielimalliin (SLM)**, joka toimii suorittimellasi, näytönohjaimellasi tai neuroprosessorillasi. Tässä oppitunnissa rakennetaan agentteja, jotka ovat *hyviä* näissä rajoissa sen sijaan, että teeskenneltäisiin, ettei rajoituksia ole.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- **Pienet kielimallit (SLM:t)** — mitä ne ovat, missä ne loistavat ja missä eivät.
- **Microsoft Foundry Local** — suoritusympäristö, joka lataa ja tarjoaa laitteessa käytettäviä malleja **OpenAI-yhteensopivan API:n** kautta.
- **Qwenin funktiokutsumalleja** — SLM:iä, jotka tuottavat luotettavasti työkalukutsuja, minkä ansiosta paikalliset *agentit* (eivät vain paikallinen keskustelu) ovat mahdollisia.
- **Paikallisia työkaluja, paikallista RAG:ia ja paikallista MCP:tä** — agentin kyvykkyyksien lisäämistä ilman pilveä.
- **Hybridimalleja** — milloin asiat kannattaa pitää paikallisina ja milloin turvautua pilveen.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Selittää SLM:ien kompromissit ja valita sopivia paikallisten agenttien käyttötapauksia.
- Tarjota Qwen-mallia paikallisesti Foundry Localin avulla ja muodostaa siihen yhteyden OpenAI-yhteensopivan päätepisteen kautta.
- Rakentaa työkalukutsuja tekevän agentin, joka toimii kokonaan työasemallasi.
- Lisätä paikallisen RAG:n omien dokumenttiesi päälle paikallista vektoritietokantaa (Chroma) käyttäen.
- Yhdistää agentin paikalliseen MCP-palvelimeen ja pohtia paikallisen ja pilven yhdistäviä suunnitelmia.

## Edellytykset

Tämä oppitunti olettaa, että olet suorittanut aiemmat oppitunnit ja hallitset seuraavat asiat:

- [Työkalujen käyttö](../04-tool-use/README.md) (oppitunti 4) ja [Agenttipohjainen RAG](../05-agentic-rag/README.md) (oppitunti 5).
- [Agenttiprotokollat / MCP](../11-agentic-protocols/README.md) (oppitunti 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (oppitunti 14).

Tarvitset myös seuraavat:

- Kehittäjän työaseman. **8 Gt RAM-muistia on realistinen vähimmäismäärä**; vähintään 16 Gt on mukava määrä. Näytönohjain tai neuroprosessori auttaa, mutta ei ole välttämätön.
- **Microsoft Foundry Localin** asennettuna (katso alla oleva asennusosio).
- Python 3.12+ ja arkiston paketit [`requirements.txt`](../../../requirements.txt) sekä tämän oppitunnin paketit `foundry-local-sdk` (2.x), `openai` ja `chromadb`.

## Pienet kielimallit: oikea työkalu paikalliseen työhön

Pilven huippumallissa on satoja miljardeja parametreja ja sen taustalla on datakeskus. Pienen kielimallin parametreja on muutamia miljardeja, ja sen on mahduttava kannettavan tietokoneesi RAM-muistiin. Tämä ero asettaa selkeät odotukset.

**SLM:t soveltuvat hyvin seuraaviin:**

- Rajattuihin, jäsenneltyihin tehtäviin — luokitteluun, poimintaan ja tunnetun dokumentin tiivistämiseen.
- **Työkalukutsuihin** — sen päättämiseen, mitä funktiota kutsutaan ja millä argumenteilla.
- Nopeaan, edulliseen ja yksityiseen iterointiin omalla datallasi.

**SLM:t ovat heikompia seuraavissa:**

- Avoimessa, monivaiheisessa päättelyssä laajan kontekstin pohjalta.
- Laajassa yleistiedossa (ne ovat nähneet vähemmän ja unohtavat enemmän).

Paikallisten agenttien toimiva strategia on siis seuraava: **anna SLM:n orkestroida ja anna työkalujen tehdä raskas työ.** Mallin ei tarvitse *tuntea* koodikantaasi — sen pitää tietää, milloin kutsua funktioita `read_file` ja `search_docs`. Tämä sopii suoraan SLM:n vahvuuksiin.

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

**Microsoft Foundry Local** on kevyt suoritusympäristö, joka lataa, hallinnoi ja tarjoaa malleja kokonaan koneellasi. Meidän kannaltamme sen tärkein ominaisuus on **OpenAI-yhteensopivan HTTP-päätepisteen** tarjoaminen — eli OpenAI SDK ja Microsoft Agent Frameworkin OpenAI-asiakasohjelma toimivat sen kanssa, kunhan muutat vain asetusta `base_url`. Kaikki oppimasi agenttien rakentamisesta siirtyy suoraan käyttöön; vain päätepiste siirtyy pilvestä kohteeseen `localhost`.

Foundry Local valitsee myös automaattisesti laitteistollesi parhaiten sopivan malliversion — suoritin-, CUDA-/näytönohjain- tai neuroprosessoriversion — joten sinun ei tarvitse optimoida mallia erikseen jokaiselle koneelle.

### Asennus

Asenna Foundry Local (katso käyttöjärjestelmääsi koskevat [ohjeet](https://learn.microsoft.com/azure/foundry-local/get-started)) ja varmista sitten, että se toimii:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kun palvelu on käynnissä, käytettävissäsi on paikallinen, OpenAI-yhteensopiva päätepiste (yleensä `http://localhost:PORT/v1`). Muistikirja lataa ja ottaa mallin käyttöön sekä käynnistää päätepisteen itse `foundry-local-sdk`-ohjelmointirajapinnan avulla ja lukee sitten URL-osoitteen SDK:sta, joten porttia ei tarvitse kovakoodata.

## Qwenin funktiokutsut: miksi niillä on merkitystä

Agentti on agentti vain, jos se pystyy kutsumaan työkaluja. Monet SLM:t pystyvät keskustelemaan, mutta tuottavat epäluotettavia ja virheellisiä työkalukutsuja. **Qwen**-malleja on koulutettu funktiokutsuihin, ja ne tuottavat johdonmukaisesti oikeanmuotoisia työkalukutsurakenteita — juuri tämä muuttaa paikallisen keskustelumallin paikalliseksi *agentiksi*.

Työkalukutsujen kulku noudattaa tuttua perussilmukkaa, mutta suoritetaan laitteella:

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

Dokumentaation haku on paikallisten agenttien tärkeimpiä käyttökohteita. Sen sijaan, että toivoisit SLM:n muistavan viitekehyksesi dokumentaation, upotat dokumentit **paikalliseen vektoritietokantaan** ja annat agentin hakea tarvittavat tekstiosat tarpeen mukaan.

Käytämme **Chromaa**, upotettua vektorivarastoa, joka toimii prosessin sisällä ilman hallittavaa palvelinta. Koko putki toimii paikallisesti: paikallinen upotusmalli → paikalliset vektorit → paikallinen haku → paikallinen SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Tämä on sama agenttipohjainen RAG-malli kuin oppitunnilla 5 — ainoa ero on, että jokainen osa toimii koneellasi.

## Paikalliset MCP-palvelimet

[MCP](../11-agentic-protocols/README.md) on siirtotapa, ei pilvipalvelu. MCP-palvelin voi toimia paikallisena prosessina kohteessa `stdio` ja tarjota työkaluja agentillesi vakioprotokollan kautta. Näin voit käyttää kasvavaa MCP-palvelinten ekosysteemiä — tiedostojärjestelmän käyttöä, git-toimintoja ja tietokantakyselyjä — kokonaan offline-tilassa.

Tietoturvanäkökulma on erilainen kuin pilvessä, mutta sitä ei pidä unohtaa: paikallinen MCP-palvelin toimii edelleen käyttäjän oikeuksilla, joten rajaa sen käyttöoikeudet (esimerkiksi projektihakemistoon koko kotikansion sijaan) ja käsittele sen tuloksia validoitavina syötteinä.

## Pilven ja paikallisen ympäristön hybridimallit

Paikallisuus etusijalla ei tarkoita vain paikallista käyttöä. Kehittyneet järjestelmät reitittävät pyynnöt arkaluontoisuuden ja vaikeuden perusteella:

| Tilanne | Suorituspaikka |
| --- | --- |
| Arkaluontoinen koodi / data tai verkkoyhteyden puuttuminen | **Paikallinen SLM** |
| Yksinkertainen, rajattu tehtävä | **Paikallinen SLM** (edullinen ja nopea) |
| Vaikea monivaiheinen päättely ei-arkaluontoisella datalla | **Pilvimalli** |
| Kaikki käyttökatkon aikana | **Paikallinen SLM** (toiminnan hallittu heikkeneminen) |

Tämä vastaa oppitunnin 16 **mallien reititys** -ajatusta — paitsi että yksi ”malleista” on nyt oma koneesi. Luotettava suunnitelma siirtyy paikalliseen käyttöön, kun pilvi ei ole saatavilla, jolloin agentin laatu heikkenee sen sijaan, että se lakkaisi toimimasta kokonaan.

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

## Käytännön harjoitus: paikallinen suunnitteluavustaja

Avaa [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ja suorita sen vaiheet. Rakennat **paikallisen suunnitteluavustajan**, joka toimii kokonaan työasemallasi ja pystyy seuraaviin:

1. **Kutsumaan työkaluja** — Qwenin funktiokutsujen avulla Foundry Localin kautta.
2. **Suorittamaan paikallisia tiedostotoimintoja** — luettelemaan ja lukemaan projektihakemiston tiedostoja.
3. **Analysoimaan koodia** — raportoimaan lähdetiedoston perustunnuslukuja.
4. **Etsimään dokumentaatiosta** — hakemaan paikallisesti dokumenttikansiosta Chroma-järjestelmän avulla.
5. **Käyttämään MCP:tä** — muodostamaan yhteyden paikalliseen MCP-palvelimeen (ja ohittamaan sen hallitusti, jos sellaista ei ole määritetty).

Pilvipäättelyä ei käytetä missään vaiheessa.

### Vaiheittainen ohje

Avustaja muodostaa yhteyden Foundry Local -palveluun OpenAI-yhteensopivan päätepisteen kautta, joten agentin koodi näyttää lähes samalta kuin pilvioppitunneilla — vain asiakasohjelma muuttuu:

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

Huomaa hiekkalaatikkotarkistus — myös paikallisesti mielivaltaisia polkuja lukeva työkalu on tietoturvariski. Muistikirjassa jokaisen työkalun käyttö on rajattu yhteen projektin juurihakemistoon.

## Osaamisen tarkistus

Testaa osaamisesi ennen tehtävään siirtymistä.

**1. Kerro kaksi konkreettista syytä käyttää agenttia paikallisesti pilven sijaan.**

<details>
<summary>Vastaus</summary>

Kaksi seuraavista: **tietosuoja** (koodi ja data eivät koskaan poistu koneelta), **kustannukset** (ei tokenikohtaista päättelylaskua) ja **offline-käyttömahdollisuus** (toimii ilman verkkoyhteyttä — lentokoneessa, turvallisessa laitoksessa tai käyttökatkon aikana). Tietosuojaan liittyvä yleinen syy on lainsäädännöllinen tai vaatimustenmukaisuuteen liittyvä rajoitus, joka kieltää datan lähettämisen laitteen ulkopuolelle.
</details>

**2. Miten työ jakautuu suosituksen mukaan paikallisen agentin SLM:n ja sen työkalujen välillä, ja miksi?**

<details>
<summary>Vastaus</summary>

Anna SLM:n **orkestroida** (päättää, mitä työkalua kutsutaan ja millä argumenteilla) ja anna **työkalujen tehdä raskas työ** (lukea tiedostoja, hakea dokumentteja ja laskea tuloksia). SLM:t osaavat hyvin rajattuja päätöksiä, kuten työkalujen valintaa, mutta ovat heikompia laajan tietämyksen ja pitkän monivaiheisen päättelyn tehtävissä, joten työkalujen käyttäminen hyödyntää niiden vahvuuksia.
</details>

**3. Mikä mahdollistaa pilviagenttien koodin uudelleenkäytön Foundry Localin kanssa?**

<details>
<summary>Vastaus</summary>

Foundry Local tarjoaa **OpenAI-yhteensopivan HTTP-päätepisteen**. OpenAI SDK ja Agent Frameworkin OpenAI-asiakasohjelma toimivat sen kanssa, kun muutat vain asetusta `base_url` (ja käytät paikallista paikkamerkki-API-avainta). Muilta osin agenttikoodi pysyy samana.
</details>

**4. Miksi käytämme nimenomaan Qwenin funktiokutsumallia emmekä mitä tahansa SLM:ää?**

<details>
<summary>Vastaus</summary>

Koska agentin on tuotettava luotettavia, oikeanmuotoisia **työkalukutsuja**. Monet SLM:t osaavat keskustella, mutta tuottavat virheellisiä tai epäjohdonmukaisia työkalukutsurakenteita. Qwen-malleja on koulutettu funktiokutsuihin, ja ne tuottavat johdonmukaisia työkalukutsuja, mikä muuttaa paikallisen keskustelumallin toimivaksi paikalliseksi agentiksi.
</details>

**5. Mitkä paikallisen RAG-putken osat toimivat koneella?**

<details>
<summary>Vastaus</summary>

Kaikki osat: upotusmalli, vektoritietokanta (Chroma levyllä), hakuvaihe ja SLM. Dokumentit upotetaan, tallennetaan ja haetaan paikallisesti, ja paikallinen malli päättelee niiden pohjalta — mikään osa ei käytä pilveä.
</details>

**6. Paikallinen MCP-palvelin toimii koneellasi. Tekeekö se siitä automaattisesti turvallisen? Mihin varotoimeen sinun pitäisi silti ryhtyä?**

<details>
<summary>Vastaus</summary>

Ei. Paikallinen MCP-palvelin toimii käyttäjän oikeuksilla, joten se voi käsitellä kaikkea, mihin sinullakin on pääsy. Rajaa sen käyttöoikeudet tarpeelliseen (esimerkiksi yhteen projektihakemistoon koko kotikansion sijaan) ja validoi sen tulokset ennen niiden käyttämistä.
</details>

**7. Kuvaile järkevä reitityssääntö, jossa käytetään paikallista mallia.**

<details>
<summary>Vastaus</summary>

Reititä arkaluontoiset tai offline-pyynnöt paikalliselle SLM:lle; reititä yksinkertaiset, rajatut tehtävät paikalliselle SLM:lle nopeuden ja edullisuuden vuoksi; reititä vaikea monivaiheinen päättely ei-arkaluontoisella datalla pilvimallille; ja siirry takaisin paikalliseen SLM:ään, jos pilvi ei ole käytettävissä, jotta agentin toiminta heikkenee hallitusti eikä lakkaa. Tämä on mallien reititystä (oppitunti 16), jossa yksi malleista on paikallinen kone.
</details>

**8. Mikä on realistinen vähimmäismäärä RAM-muistia tämän oppitunnin paikallisen agentin suorittamiseen, ja mitä lisämuisti mahdollistaa?**

<details>
<summary>Vastaus</summary>

Noin **8 Gt** on realistinen vähimmäismäärä; vähintään 16 Gt on mukava määrä. Lisämuistin avulla voit käyttää suurempia ja kyvykkäämpiä malleja sekä pitää enemmän kontekstia muistissa. Näytönohjain tai neuroprosessori nopeuttaa päättelyä, mutta ei ole välttämätön — Foundry Local valitsee suoritinversion, jos käytettävissä ei ole kiihdytintä.
</details>

## Tehtävä

Laajenna paikallinen suunnitteluavustaja **paikalliseksi dokumentaation tarkistajaksi** valitsemaasi pieneen projektiin (voit halutessasi käyttää jotakin tämän arkiston oppituntikansiota).

Palautuksesi tulee sisältää seuraavat:

1. **Indeksoi oikea dokumentaatio- tai koodikansio** Chromaan (vähintään viisi tiedostoa).
2. **Lisää `find_todos`-työkalu**, joka etsii projektista `TODO`/`FIXME`-kommentteja ja palauttaa ne tiedoston ja rivinumeron kanssa — käyttäen samaa hiekkalaatikkotarkistusta kuin `read_file`.
3. **Esitä agentille kolme kysymystä**, jotka pakottavat sen yhdistelemään työkaluja: yksi puhtaasti RAG-kysymys, yksi, joka edellyttää tietyn tiedoston lukemista, ja yksi, joka edellyttää TODO-merkintöjen etsimistä.
4. **Mittaa se**: ota aika jokaisesta kolmesta vastauksesta ja kirjaa ne Markdown-soluun. Kommentoi, onko viive hyväksyttävä suunnittelemaasi työnkulkuun.

Kirjoita sitten lyhyt kappale siitä, **mitä siirtäisit pilveen ja mitä pitäisit paikallisena** tämän koodintarkastajan kohdalla, ja miksi. Arvioinnissa katsotaan, onko paikalliset komponentit yhdistetty oikein ja onko hybridipäättelysi järkevää — ei mallin laatua.

## Yhteenveto

Tässä oppitunnissa rakensit agentin, joka toimii kokonaan omalla koneellasi:

- **SLM-mallit** vaihtavat laaja-alaisuuden yksityisyyteen, edullisuuteen ja offline-käyttöön — ja loistavat, kun ne **orkestroivat työkaluja** sen sijaan, että sisältäisivät itse kaiken tiedon.
- **Foundry Local** tarjoaa malleja laitteessa **OpenAI-yhteensopivan päätepisteen** kautta, joten pilviagenttisi koodi siirtyy käyttöön yhden rivin muutoksella.
- **Qwenin funktiokutsumalleilla** työkalujen luotettava paikallinen kutsuminen — ja siten paikalliset *agentit* — on mahdollista.
- **Paikallinen RAG** (Chroma) ja **paikallinen MCP** antavat agentille kyvykkyyksiä poistumatta koneelta.
- **Hybridimallit** mahdollistavat reitityksen arkaluonteisuuden ja vaikeustason perusteella, ja paikallinen järjestelmä toimii joustavana vararatkaisuna.

Tämä täydentää käyttöönoton kaaren: oppitunnissa 16 skaalasit agentteja ylöspäin Microsoft Foundryyn, ja tässä oppitunnissa skaalasit ne alaspäin yhdelle työasemalle. Seuraavassa oppitunnissa keskitytään käyttöönotettujen agenttien suojaamiseen.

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