---
name: azure-openai-to-responses
license: MIT
---
# Siirrä Python-sovellukset Azure OpenAI Chat Completionsista Responses APIin

> **VIRALLISET OHJEET — NOUDATA TÄSMÄLLISESTI**
>
> Tämä taito siirtää Azure OpenAI Chat Completionsia käyttäviä Python-koodikantoja
> yhtenäiseen Responses APIin. Noudata näitä ohjeita täsmällisesti.
> Älä keksi parametrien vastaavuuksia tai API:n rakennetta.

---

## Käynnistimet

Ota tämä taito käyttöön, kun käyttäjä haluaa:
- Siirtää Python-sovelluksen Azure OpenAI Chat Completionsista Responses APIin
- Päivittää Pythonin OpenAI SDK -käytön uusimpaan API-muotoon Azure OpenAIa varten
- Valmistella Python-koodin GPT-5:tä tai uudempia malleja varten, jotka edellyttävät Azurella Responses APIa
- Siirtyä `AzureOpenAI`/`AsyncAzureOpenAI` tavalliseen `OpenAI`/`AsyncOpenAI` asiakasohjelmaan v1-päätepisteellä
- Korjata vanhentumisvaroitukset, jotka liittyvät `AzureOpenAI` konstruktoreihin tai `api_version`

---

## ⚠️ Mallien yhteensopivuus — TARKISTA ENSIN

> **Varmista ennen siirtoa, että Azure OpenAI -käyttöönotto tukee Responses APIa.**

### 1. Testaa käyttöönotto nopeasti (nopein tapa)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Huomautus**: `max_output_tokens` on Azure OpenAIssa **vähintään 16** arvon. Tätä pienemmät arvot aiheuttavat 400-virheen. Käytä pikatesteissä vähintään arvoa 50.

Jos tuloksena on 404, käyttöönoton malli ei vielä tue Responses APIa — tarkista alla oleva viite tai ota käyttöön tuettu malli.

### 2. Tarkista alueellasi saatavilla olevat mallit (suositeltu)

Suorita sisäänrakennettu mallien yhteensopivuustyökalu, niin näet, mitkä mallit tukevat Responses APIa omalla alueellasi:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Tämä hakee tiedot reaaliaikaisesti Azure ARMista ja näyttää yhteensopivuustaulukon — mitkä mallit tukevat Responses APIa, jäsenneltyä tulostetta, työkaluja jne. Rajaa tuloksia komennolla `--filter gpt-5.1,gpt-5.2` tai käytä komentoa `--json` komentosarjoissa.

### 3. Mallien täydellinen yhteensopivuusviite

- **Reaaliaikainen kysely**: `python migrate.py models` (katso yllä — aluekohtainen ja aina ajan tasalla)
- **Selaa saatavuutta**: [Mallien yhteenvetotaulukko ja saatavuus alueittain](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Pika-aloitus ja ohjeet**: **https://aka.ms/openai/start**

### ⚠️ Vanhempien mallien rajoitukset

> **VAROITUS**: Vanhemmat mallit (eli ennen versiota `gpt-4.1`) eivät välttämättä tue kaikkia Responses API -ominaisuuksia täysin.
>
> Tunnettuja vanhempien mallien rajoituksia:
> - **`reasoning` parametri**: Ei tuettu monissa malleissa, jotka eivät käytä päättelyä. Siirrä `reasoning` vain, jos se oli jo alkuperäisessä koodissa.
> - **`seed` parametri**: Ei tuettu Responses APIssa lainkaan — poista se kaikista pyynnöistä.
> - **Jäsennelty tuloste ominaisuudella `text.format`**: Vanhemmat mallit eivät välttämättä noudata `strict: true` JSON-skeemoja luotettavasti.
> - **Työkalujen orkestrointi**: GPT-5 ja uudemmat mallit orkestroivat työkalukutsut osana sisäistä päättelyä. Vanhemmat Responses APIa käyttävät mallit toimivat edelleen, mutta niistä puuttuu tämä syvä integraatio.
> - **Lämpötilarajoitukset**: Kun siirryt käyttämään `gpt-5`-mallia, temperature-parametri on jätettävä pois tai asetettava arvoon `1`. Vanhemmilla malleilla ei ole tätä rajoitusta.

### O-sarjan päättelymallit (o1, o3-mini, o3, o4-mini)

O-sarjan malleilla on yksilöllisiä parametrirajoituksia. Kun siirrät O-sarjan malleja käyttäviä sovelluksia:

- **`temperature`**: Arvon on oltava `1` (tai parametri on jätettävä pois). O-sarjan mallit eivät hyväksy muita arvoja.
- **`max_completion_tokens` → `max_output_tokens`**: Azure-kohtaista parametria `max_completion_tokens` käyttävien sovellusten on siirryttävä käyttämään parametria `max_output_tokens`. Aseta suuret arvot (4096+) koska päättelytokenit lasketaan mukaan rajaan.
- **`reasoning_effort`**: Jos sovellus käyttää parametria `reasoning_effort` (low/medium/high), säilytä se — Responses API tukee tätä parametria O-sarjan malleissa.
- **Suoratoiston toiminta**: O-sarjan mallit saattavat puskuroida tulostetta, kunnes päättely on valmis, ennen tekstin delta-tapahtumien lähettämistä. Suoratoisto toimii edelleen, mutta ensimmäinen `response.output_text.delta` voi saapua pidemmällä viiveellä kuin GPT-malleilla.
- **`top_p`**: Ei tuettu O-sarjassa — poista, jos se on käytössä.
- **Työkalujen käyttö**: O-sarjan mallit tukevat työkaluja Responses APIssa samalla tavalla kuin GPT-mallit, mutta työkalukutsujen orkestroinnin laatu vaihtelee mallin mukaan.

**Toimi näin — anna ennakoiva mallihuomautus**: Tarkista kartoitusvaiheessa, mitä mallia sovellus käyttää (käyttöönottojen nimet, ympäristömuuttujat ja asetukset). Jos malli on vanhempi kuin `gpt-4.1` (ei gpt-4.1 tai uudempi), kerro käyttäjälle ennakoivasti:
- Siirto toimii nykyisellä mallilla perustason tekstin, keskustelun, suoratoiston ja työkalujen osalta.
- Uudemmat mallit (`gpt-5.1`, `gpt-5.2`) tarjoavat paremman työkalujen orkestroinnin, jäsennellyn tulosteen pakotuksen, päättelyominaisuudet ja saatavuuden useammilla alueilla.
- Käyttöönoton päivittämistä kannattaa harkita sopivassa vaiheessa — se ei estä siirtoa.

Älä estä tai kieltäydy siirtämästä sovellusta malliversion perusteella. Huomautus on vain tiedoksi.

### GitHub Models EI tue Responses APIa

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ei tue Responses APIa.**

Jos koodikannassa on GitHub Models -koodipolku (etsi `base_url` joka osoittaa kohteeseen `models.github.ai` tai `models.inference.ai.azure.com`), **poista se kokonaan** siirron aikana. Responses API edellyttää Azure OpenAIa, OpenAIta tai yhteensopivaa paikallista päätepistettä (esimerkiksi Ollamaa, jossa on Responses-tuki).

Toimi kartoituksen aikana näin:
- Merkitse poistettaviksi kaikki GitHub Models -koodipolut.

---

## Kehysten siirto

Monet sovellukset käyttävät OpenAI:n päällä korkeamman tason kehyksiä. Niitä siirrettäessä muuttuu myös kehyksen oma API — ei vain taustalla olevat OpenAI-kutsut.

### Microsoft Agent Framework (MAF)

**Tarkista ensin MAF-versiosi** — siirtotapa riippuu siitä, käytätkö MAF-versiota 1.0.0 tai uudempaa vai sitä edeltävää beta-/rc-versiota.

#### MAF 1.0.0 tai uudempi (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **käyttää jo Responses APIa** — siirtoa ei tarvita. Jos koodikanta käyttää vanhaa `OpenAIChatCompletionClient` (joka käyttää `chat.completions.create`), korvaa se tällä: `OpenAIChatClient`.

| Ennen | Jälkeen |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Tarkista versio seuraavasti: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF ennen versiota 1.0.0 (beta-/rc-julkaisut)

MAF:n versioissa ennen 1.0.0:aa `OpenAIChatClient` käytti Chat Completionsia. Päivitä versioon `agent-framework-openai>=1.0.0` jossa `OpenAIChatClient` käyttää oletusarvoisesti Responses APIa.

Muita muutoksia ei tarvita — `Agent` ja työkalu-API:t pysyvät samoina.

### LangChain (`langchain-openai`)

Lisää `use_responses_api=True` kohteeseen `ChatOpenAI()`. Päivitä myös vastauksen käsittely kohdasta `.content` kohtaan `.text`.

| Ennen | Jälkeen |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Katso täydelliset ennen- ja/jälkeen-esimerkit tiedostosta [cheat-sheet.md](./references/cheat-sheet.md).

---

## Ohjeita käyttöliittymän siirtoon

> **Responses API koskee palvelinpuolta.** Siirrä Python-taustajärjestelmä; käyttöliittymän HTTP-sopimuksen tulee pysyä ennallaan, paitsi jos taustajärjestelmä vain välittää pyynnöt — siinä tapauksessa kannattaa harkita Responses-pyyntömuodon käyttöönottoa muunnoskerroksen poistamiseksi. Jos käyttöliittymä kutsuu OpenAIta suoraan asiakaspuolen avaimella, siirrä kutsut ensin taustajärjestelmään.

### `@microsoft/ai-chat-protocol` vanhentunut

Paketti `@microsoft/ai-chat-protocol` npm on vanhentunut, ja se tulee korvata paketilla [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Jos kohtaat sen käyttöliittymässä:

1. Korvaa CDN-komentosarjatunniste:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Poista `AIChatProtocolClient` alustus (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Korvaa `client.getStreamedCompletion(messages)` suoralla `fetch()` kutsulla taustajärjestelmän suoratoistopäätepisteeseen.
4. Korvaa `for await (const response of result)` arvolla `for await (const chunk of readNDJSONStream(response.body))`.
5. Päivitä ominaisuuden käyttö kohdasta `response.delta.content` / `response.error` kohtaan `chunk.delta.content` / `chunk.error`.

---

## Tavoitteet

- Luettele kaikki Pythonin kutsukohdat, joissa käytetään Chat Completionsia tai vanhaa Completionsia Azure OpenAIa vasten.
- Ehdota Python-koodikannan siirtosuunnitelmaa ja vaiheistusta.
- Tee turvalliset ja minimaaliset muutokset Responses APIin siirtymiseksi.
- Päivitä kutsujat käsittelemään Responses-tulosteen skeemaa; älä lisää taaksepäinyhteensopivuuden kääreitä.
- Suorita testit/ja lint-tarkistukset; korjaa siirron aiheuttamat vähäiset ongelmat.
- Valmistele pieniä, helposti tarkistettavia muutoksia ja anna lopuksi yhteenveto diff-muutoksista (älä tee commitia).

---

## Suojakaiteet

- Muokkaa vain git-työtilan sisällä olevia tiedostoja. Älä koskaan kirjoita sen ulkopuolelle.
- Älä säilytä taaksepäinyhteensopivuuskerroksia; siirrä koodi uuteen API-muotoon.
- Älä jätä jäljelle poistomerkintöjä/siirtymäkommentteja tai varmuuskopiotiedostoja.
- Säilytä suoratoiston semantiikka, jos sitä käytettiin aiemmin; muussa tapauksessa käytä suoratoistotonta käsittelyä.
- Pyydä hyväksyntä ennen komentojen suorittamista tai verkkokutsujen tekemistä, jos hyväksyntätila on käytössä.
- Älä suorita komentoa `git add`/`git commit`/`git push`; tee ainoastaan muutoksia työpuuhun.

---

## Vaihe 0: Azure OpenAI -asiakasohjelman siirto (Edellytys)

Jos koodikanta käyttää `AzureOpenAI` tai `AsyncAzureOpenAI` konstruktoreita, siirrä ne ensin tavallisiin `OpenAI` / `AsyncOpenAI` konstruktoreihin. Azure-kohtaiset konstruktorit ovat vanhentuneita `openai>=1.108.1`.

### Miksi v1-API-polku?

Uusi `/openai/v1` päätepiste käyttää tavallista `OpenAI()` asiakasohjelmaa seuraavan sijaan `AzureOpenAI()`, ei edellytä parametria `api_version` ja toimii samalla tavalla OpenAIssa ja Azure OpenAIssa. Sama asiakasohjelmakoodi on tulevaisuudenkestävä — versioita ei tarvitse hallita.

### Keskeiset muutokset

| Ennen | Jälkeen |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Poista kokonaan |

### Siivouksen tarkistuslista

- Poista `api_version` argumentti asiakasohjelmaa luotaessa.
- Poista `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` ympäristömuuttujat kohteista `.env`, sovellusasetuksista ja Bicep-/infrastruktuuritiedostoista.
- Nimeä uudelleen `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` kohteessa `.env`, sovellusasetuksissa, Bicep-/infrastruktuurissa ja testiaineistoissa (Azure Identity SDK:n vakiintuneen käytännön mukaisesti).
- Varmista `openai>=1.108.1` kohteessa `requirements.txt` tai `pyproject.toml`.

### Ympäristömuuttujien siirto

| Vanha ympäristömuuttuja | Toiminto | Huomautukset |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Poista** | Ei `api_version` tarvita v1-päätepisteen kanssa |
| `AZURE_OPENAI_API_VERSION` | **Poista** | Sama kuin yllä |
| `AZURE_OPENAI_CLIENT_ID` | **Nimeä uudelleen** → `AZURE_CLIENT_ID` | Azure Identity SDK:n vakiintunut käytäntö parametrille `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Säilytä** | Tarvitaan edelleen parametrin `base_url` luomiseen |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Säilytä** | Käytetään parametrina `model` kohteessa `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Säilytä** | Käytetään parametrina `api_key` avaintunnistautumiseen |

Katso asiakasohjelman asetusten koodiesimerkit (synkroninen, asynkroninen, EntraID, API-avain, useita vuokraajia)tiedostosta [cheat-sheet.md](./references/cheat-sheet.md).

---

## Vaihe 1: Etsi vanhat kutsukohdat

Suorita komentosarja [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) löytääksesi kaikki siirtoa vaativat kutsukohdat:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Voit myös tehdä haut manuaalisesti — jokainen osuma on siirtokohde:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Tunnusmerkit (havaitse ja kirjoita uudelleen)

- **Chat Completions -asiakasohjelma**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-asiakasohjelman konstruktorit**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Työkalut**: muunna funktionkutsutyökalujen määrittelyt sisäkkäisestä muodosta (`{"type": "function", "function": {"name": ...}}`) Responses API:n litteään muotoon (`{"type": "function", "name": ...}`); käytä `tool_choice`; palauta työkalujen tulokset muodossa `{"type": "function_call_output", "call_id": ..., "output": ...}` kohteet (ei `{"role": "tool", ...}`).
- **Työkalukutsujen kierrokset**: kun malli palauttaa funktiokutsuja, lisää `response.output` kohteet keskusteluun (ei manuaalista `{"role": "assistant", "tool_calls": [...]}` dict), lisää sitten `function_call_output` kohteet kullekin tulokselle.
- **Few-shot-työkaluesimerkit**: jos keskustelu sisältää kovakoodattuja työkalukutsuesimerkkejä, muunna ne `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` kohteiksi. Tunnusten on alettava merkillä `fc_`.
- **`pydantic_function_tool()`**: tämä apufunktio tuottaa edelleen vanhan sisäkkäisen muodon, eikä se ole **yhteensopiva** kanssa `responses.create()`. Korvaa manuaalisilla työkalumäärityksillä tai litistävällä kääreellä.
- **Monivuoroinen käyttö**: säilytä keskusteluhistoria sovelluksessa; välitä aiemmat vuorot `input` kohteiden kautta.
- **Muotoilu**: korvaa Chatin ylimmän tason `response_format` kenttä `text.format` Responsesissa. Kanoninen muoto: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Sisältökohteet**: korvaa Chat `content[].type: "text"` Responsesilla `content[].type: "input_text"` käyttäjän/ja järjestelmän vuoroissa.
- **Kuvien sisältökohteet**: korvaa Chat `content[].type: "image_url"` Responsesilla `content[].type: "input_image"`. `image_url` kenttä muuttuu sisäkkäisestä objektista `{"url": "..."}` litteäksi merkkijonoksi. Katso pikaoppaasta ennen/ja jälkeen -esimerkit.
- **Päättelytaso**: **siirrä vain `reasoning` jos se on jo alkuperäisessä koodissa**.
- **Sisältösuodatuksen virheiden käsittely**: virherungon rakenne muuttui. Chat Completions käytti `error.body["innererror"]["content_filter_result"]` (yksikkömuotoa), Responses API käyttää `error.body["content_filters"][0]["content_filter_results"]` (monikkomuotoa taulukon sisällä). Koodi, joka käyttää `innererror` aiheuttaa virheen `KeyError`. Muuta koodi käyttämään uutta polkua.
- **Suorat HTTP-kutsut**: jos sovellus kutsuu Azure OpenAI REST APIa suoraan (esimerkiksi `requests`, `httpx`, ym.) käyttäen `/openai/deployments/{name}/chat/completions?api-version=...`, muuta käyttämään `/openai/v1/responses`. Pyyntörunko muuttuu: `messages` → `input`, lisää `max_output_tokens` ja `store: false`, poista `api-version` kyselyparametri. Vastausrunko muuttuu: `choices[0].message.content` → `output[0].content[0].text` (huomaa: `output_text` on SDK:n tarjoama apuominaisuus, jota ei ole raakamuotoisessa REST JSONissa).

---

## Vaihe 2: Ota migraatio käyttöön

### Migraatiohuomiot (Chat Completions → Responses)

- **Miksi migroida**: Responses on yhtenäinen rajapinta tekstille, työkaluille ja suoratoistolle; Chat Completions on vanhentunut. GPT-5:n kanssa Responses on välttämätön parhaan suorituskyvyn saavuttamiseksi.
- **HTTP**: Azure-päätepiste vaihtuu arvosta `/openai/deployments/{name}/chat/completions` arvoon `/openai/v1/responses`.
- **Kentät**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` säilyy ennallaan.
- **Muotoilu**: `response_format` → `text.format` asianmukaisella objektilla.
- **Sisältökohteet**: Korvaa Chat `content[].type: "text"` Responsesilla `content[].type: "input_text"` järjestelmän/ja käyttäjän vuoroissa.
- **Kuvien sisältökohteet**: Korvaa Chat `content[].type: "image_url"` Responsesilla `content[].type: "input_image"`. Litistä `image_url` kenttä muodosta `{"image_url": {"url": "..."}}` muotoon `{"image_url": "..."}` (tavallinen merkkijono — joko HTTPS-URL tai `data:image/...;base64,...` data-URI).

### Parametrien vastaavuustaulukko

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (kohteiden taulukko) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekti) |
| `temperature` | `temperature` (ennallaan) |
| `stop` | `stop` (ennallaan) |
| `frequency_penalty` | `frequency_penalty` (ennallaan) |
| `presence_penalty` | `presence_penalty` (ennallaan) |
| `tools` / funktiokutsut | `tools` (ennallaan) |
| `seed` | **Poista** (ei tuettu) |
| `store` | `store` (asetetaan arvoon `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (litteä merkkijono) |

Katso täydelliset ennen/ja jälkeen -koodiesimerkit tiedostosta [cheat-sheet.md](./references/cheat-sheet.md).

Testi-infrastruktuurin migraatio-ohjeet (mockit, tilannekuvat, assertiot)löytyvät tiedostosta [test-migration.md](./references/test-migration.md).

Virheiden ja sudenkuoppien vianmääritysohjeet ovat tiedostossa [troubleshooting.md](./references/troubleshooting.md).

---

## Tietojen säilytys ja tila

- Aseta `store: false` kaikkiin Responses-pyyntöihin.
- Älä luota aiempien viestien tunnuksiin tai palvelimelle tallennettuun kontekstiin; hallitse tila asiakaspuolella ja minimoi metatiedot.

---

## Hyväksymiskriteerit

### Kooditason tarkistukset (kaikkien on läpäistävä)

- [ ] Ei yhtään osumaa haulle `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` migroiduissa tiedostoissa.
- [ ] Ei yhtään osumaa haulle `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — kaikki konstruktorit käyttävät `OpenAI`/`AsyncOpenAI` v1-päätepisteen kanssa.
- [ ] Ei yhtään osumaa haulle `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models -koodipolut on poistettu.
- [ ] Ei yhtään osumaa haulle `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+:n koodi käyttää `OpenAIChatClient` (joka käyttää Responses APIa). Päivitä versiota 1.0.0 edeltävissä versioissa versioon `agent-framework-openai>=1.0.0`.
- [ ] Kaikki `ChatOpenAI(...)` kutsut sisältävät `use_responses_api=True`.
- [ ] Ei yhtään osumaa haulle `rg "choices\[0\]"` — kaikki vastausten käsittely käyttää `resp.output_text` tai Responses-tulosteen skeemaa.
- [ ] Ei `response_format` ylimmällä tasolla; kaikki rakenteinen tulostus käyttää `text={"format": {...}}`.
- [ ] `openai>=1.108.1` ja `azure-identity` muodossa `requirements.txt` tai `pyproject.toml`; riippuvuudet on asennettu uudelleen.
- [ ] `store=False` asetetaan jokaisessa `responses.create` kutsussa.
- [ ] Ei `api_version` asiakkaan luonnissa; `AZURE_OPENAI_API_VERSION` poistettu ympäristötiedostoista ja infrastruktuurista.

### Testi-infrastruktuurin tarkistukset (kaikkien on läpäistävä)

- [ ] Ei yhtään osumaa haulle `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Ei yhtään osumaa haulle `rg "_azure_ad_token_provider" tests/` — assertionit on päivitetty tarkistamaan `isinstance(client, AsyncOpenAI)` tai `base_url`.
- [ ] Ei yhtään osumaa haulle `rg "prompt_filter_results|content_filter_results" tests/` — Azure-kohtaiset suodatinmockit on poistettu.
- [ ] Mock-vahvistimet käyttävät `kwargs.get("input")` eivät `kwargs.get("messages")`.
- [ ] Tilannekuvien / golden-tiedostot päivitetty Responses-suoratoistomuotoon (ei `choices[0]`, `function_call`, `logprobs`, ym.).
- [ ] `pytest` läpäisee ilman virheitä, kun kaikki testit on päivitetty.

### Toiminnalliset tarkistukset (tarkista manuaalisesti tai testikehyksen avulla)

- [ ] **Perusvastaus**: ei-suoratoistava `responses.create` palauttaa muuta kuin tyhjää `output_text`.
- [ ] **Suoratoiston vastaavuus**: jos alkuperäinen koodi käytti suoratoistoa, migroitu koodi suoratoistaa ja tuottaa `response.output_text.delta` tapahtumia, joiden delta-arvot eivät ole tyhjiä.
- [ ] **Rakenteinen tulostus**: jos käytössä on `text.format` ja `json_schema`, `json.loads(resp.output_text)` onnistuu ja vastaa skeemaa.
- [ ] **Työkalukutsusilmukka**: jos työkaluja käytetään, malli tekee työkalukutsuja, sovellus suorittaa ne ja jatkopyyntö palauttaa lopullisen `output_text` (ei ääretöntä silmukkaa).
- [ ] **Asynkronisen toiminnan vastaavuus**: jos `AsyncAzureOpenAI` oli käytössä, `AsyncOpenAI` vastaava toimii myös kanssa `await`.
- [ ] **Virheiden määrä**: ei uusia 400- tai/401/404-virheitä verrattuna migraatiota edeltävään lähtötasoon.

### Toimitettavat tuotokset

- Yhteenveto sisältää muokatut tiedostot, ennen-/ja jälkeen-luvut vanhoista kutsukohdista sekä seuraavat vaiheet.
- Muutokset ovat vain työpuun muokkauksia (ei committeja).

---

## SDK-versiovaatimukset

| Paketti | Vähimmäisversio |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Uusin (EntraID-todennusta varten) |

---

## Viitteet

- [Pikaopas — kaikki koodiesimerkit](./references/cheat-sheet.md)
- [Testien migraatio — mockit, tilannekuvat, assertionit](./references/test-migration.md)
- [Vianmääritys — virheet, riskitaulukko, sudenkuopat](./references/troubleshooting.md)
- [detect_legacy.py — automaattinen skanneri](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI -aloituspaketti](https://aka.ms/openai/start)
- [Azure OpenAI Responses API -ohjeet](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API -versioiden elinkaari](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API -viite](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->