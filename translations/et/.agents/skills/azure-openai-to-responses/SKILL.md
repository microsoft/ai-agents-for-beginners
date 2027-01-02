---
name: azure-openai-to-responses
license: MIT
---
# Migreeri Pythoni rakendused Azure OpenAI Chat Completionsilt Responses API-le

> **AUTORITEETSED JUHISED — JÄRGI TÄPSELT**
>
> See oskus migreerib Pythoni koodibaase, mis kasutavad Azure OpenAI Chat Completionsi
> ühtsele Responses API-le. Järgi neid juhiseid täpselt.
> Ära improviseeri parameetrite vastendamisel ega mõtle välja API kuju.

---

## Käivitajad

Aktiveeri see oskus, kui kasutaja soovib:
- Migreerida Pythoni rakenduse Azure OpenAI Chat Completionsilt Responses API-le
- Uuendada Pythoni OpenAI SDK kasutust uusima API kujuga Azure OpenAI jaoks
- Valmistada Pythoni kood ette GPT-5 või uuemate mudelite jaoks, mis nõuavad Azure'is Responses API-t
- Vahetada välja `AzureOpenAI`/`AsyncAzureOpenAI` tavalise `OpenAI`/`AsyncOpenAI` kliendi vastu, kasutades v1 lõpp-punkti
- Parandada aegumise hoiatusi, mis on seotud `AzureOpenAI` konstruktorite või `api_version`

---

## ⚠️ Mudelite ühilduvus — KONTROLLI ESMALT

> **Enne migreerimist kontrolli, kas sinu Azure OpenAI juurutus toetab Responses API-t.**

### 1. Testi juurutust kiirelt (kiireim)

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

> **Märkus**: `max_output_tokens` on Azure OpenAI-s vähemalt väärtusega **16** Alla 16 väärtused annavad 400 vea. Kiirtestide jaoks kasuta vähemalt 50 väärtust.

Kui tagastatakse 404, ei toeta juurutuse mudel veel Responses API-t — vaata allolevat viidet või juuruta toetatud mudel uuesti.

### 2. Kontrolli sinu piirkonnas saadaolevaid mudeleid (soovitatav)

Käivita sisseehitatud mudelite ühilduvustööriist, et näha, millised mudelid toetavad Responses API-t sinu konkreetses piirkonnas:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

See pärib Azure ARM-ilt reaalajas andmeid ja kuvab ühilduvusmaatriksi — millised mudelid toetavad Responses API-t, struktureeritud väljundit, tööriistu jne. Kasuta `--filter gpt-5.1,gpt-5.2` tulemuste kitsendamiseks või `--json` skriptimiseks.

### 3. Mudelite täielik toeviide

- **Reaalajas päring**: `python migrate.py models` (vt ülal — piirkonnapõhine ja alati ajakohane)
- **Sirvi saadavust**: [Mudelite kokkuvõtlik tabel ja saadavus piirkonniti](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Kiirjuhend ja juhised**: **https://aka.ms/openai/start**

### ⚠️ Vanemate mudelite piirangud

> **HOIATUS**: Vanemad mudelid (need, mis on varasemad kui `gpt-4.1`) ei pruugi kõiki Responses API funktsioone täielikult toetada.
>
> Teadaolevad piirangud vanemate mudelite puhul:
> - **`reasoning` parameeter**: Paljud mittearutlevad mudelid seda ei toeta. Migreeri `reasoning` ainult juhul, kui see oli algses koodis juba olemas.
> - **`seed` parameeter**: Responses API ei toeta seda üldse — eemalda see kõigist päringutest.
> - **Struktureeritud väljund funktsiooniga `text.format`**: Vanemad mudelid ei pruugi `strict: true` JSON-skeeme usaldusväärselt jõustada.
> - **Tööriistade orkestreerimine**: GPT-5+ orkestreerib tööriistakutseid sisemise arutluse osana. Vanemad Responses API-ga töötavad mudelid toimivad samuti, kuid neil puudub see sügav integratsioon.
> - **Temperatuuri piirangud**: Migreerimisel mudelile `gpt-5`jäta temperatuur määramata või määra selle väärtuseks `1`. Vanematel mudelitel sellist piirangut pole.

### O-seeria arutlusmudelid (o1, o3-mini, o3, o4-mini)

O-seeria mudelitel on parameetritele omased piirangud. O-seeria mudeleid kasutavate rakenduste migreerimisel:

- **`temperature`**: Peab olema `1` (või määramata). O-seeria mudelid muid väärtusi ei aktsepteeri.
- **`max_completion_tokens` → `max_output_tokens`**: Azure'ile omast `max_completion_tokens` kasutavad rakendused peavad vahetama selle `max_output_tokens`vastu. Määra suured väärtused, (4096+) sest arutlustokenid arvestatakse limiidi sisse.
- **`reasoning_effort`**: Kui rakendus kasutab `reasoning_effort` (madalat/keskmist/kõrget)väärtust, jäta see nii — Responses API toetab seda parameetrit O-seeria mudelite puhul.
- **Voogedastuse käitumine**: O-seeria mudelid võivad väljundit puhverdada, kuni arutlus on lõpetatud, enne kui väljastavad teksti delta-sündmusi. Voogedastus töötab endiselt, kuid esimene `response.output_text.delta` võib saabuda hiljem kui GPT-mudelite puhul.
- **`top_p`**: O-seeria mudelid seda ei toeta — eemalda see, kui see on olemas.
- **Tööriistade kasutamine**: O-seeria mudelid toetavad tööriistu Responses API kaudu samamoodi nagu GPT-mudelid, kuid tööriistakutsete orkestreerimise kvaliteet on mudeliti erinev.

**Tegevus — anna mudeli kohta ennetavalt nõu**: Kontrolli skannimise käigus, millist mudelit rakendus kasutab (juurutuste nimed, keskkonnamuutujad, konfiguratsioon). Kui mudel on vanem kui `gpt-4.1` (mitte gpt-4.1 või uuem), teavita kasutajat ennetavalt:
- Migreerimine toimib praeguse mudeliga tavateksti, vestluse, voogedastuse ja tööriistade puhul.
- Uuemad mudelid (`gpt-5.1`, `gpt-5.2`) pakuvad paremat tööriistade orkestreerimist, struktureeritud väljundi jõustamist, arutlusvõimet ja kättesaadavust eri piirkondades.
- Kasutaja võiks kaaluda juurutuse uuendamist, kui selleks on sobiv aeg — see ei takista migreerimist.

Ära takista ega keeldu migreerimisest mudeli versiooni põhjal. See teavitus on üksnes informatiivne.

### GitHub Models EI toeta Responses API-t

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ei toeta Responses API-t.**

Kui koodibaasis on GitHub Modelsi koodirada (otsi `base_url` viitavat `models.github.ai` või `models.inference.ai.azure.com`), **eemalda see migreerimise käigus täielikult** Responses API nõuab Azure OpenAI-t, OpenAI-t või ühilduvat kohalikku lõpp-punkti (nt Ollama, mis toetab Responses API-t).

Skannimise käigus:
- Märgi eemaldamiseks kõik GitHub Modelsi koodirajad.

---

## Raamistike migreerimine

Paljud rakendused kasutavad OpenAI peal kõrgema taseme raamistikke. Nende migreerimisel muutub raamistiku enda API, mitte ainult aluseks olevad OpenAI kutsed.

### Microsoft Agent Framework (MAF)

**Kontrolli esmalt oma MAF-i versiooni** — migreerimine sõltub sellest, kas kasutusel on MAF 1.0.0+ või varasem 1.0.0 beetaversioon/või väljalaskekandidaat.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **kasutab juba Responses API-t** — migreerimine pole vajalik. Kui koodibaas kasutab pärandvarianti `OpenAIChatCompletionClient` (mis kasutab `chat.completions.create`), asenda see variandiga `OpenAIChatClient`.

| Enne | Pärast |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Versiooni kontrollimiseks: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF enne versiooni 1.0.0 (beeta-/ja väljalaskekandidaadi versioonides)

kasutas MAF enne versiooni 1.0.0 `OpenAIChatClient` Chat Completionsi. Uuenda versioonile `agent-framework-openai>=1.0.0` kus `OpenAIChatClient` kasutab vaikimisi Responses API-t.

Muid muudatusi pole vaja — `Agent` ja tööriistade API-d jäävad samaks.

### LangChain (`langchain-openai`)

Lisa `use_responses_api=True` -sse `ChatOpenAI()`. Uuenda ka vastuse lugemist alates `.content` kuni `.text`.

| Enne | Pärast |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Täielikke enne ja pärast koodinäiteid/vaata failist [cheat-sheet.md](./references/cheat-sheet.md).

---

## Juhised kasutajaliidese migreerimiseks

> **Responses API puudutab serveripoolset osa.** Migreeri Pythoni tagarakendus; kasutajaliidese HTTP-leping peaks jääma muutumatuks, välja arvatud juhul, kui tagarakendus on pelgalt vahendaja — sel juhul kaalu Responses API päringu kuju kasutuselevõttu, et eemaldada tõlkekiht. Kui kasutajaliides kutsub OpenAI-t otse kliendipoolse võtmega, vii need kutsed esmalt tagarakendusse.

### `@microsoft/ai-chat-protocol` aegumisega seotud

Pakett `@microsoft/ai-chat-protocol` npm on aegunud ja see tuleks asendada paketiga [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Kui kohtad seda kasutajaliideses:

1. Asenda CDN-i skriptisilt:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Eemalda `AIChatProtocolClient` instantsimine (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Asenda `client.getStreamedCompletion(messages)` otse `fetch()` kutsega tagarakenduse voogedastuse lõpp-punktile.
4. Asenda `for await (const response of result)` funktsiooniga `for await (const chunk of readNDJSONStream(response.body))`.
5. Uuenda atribuudi lugemine alates `response.delta.content` / `response.error` kuni `chunk.delta.content` / `chunk.error`.

---

## Eesmärgid

- Loetle kõik Pythoni koodikohad, mis kasutavad Azure OpenAI puhul Chat Completionsi või pärandfunktsiooni Completions.
- Paku välja Pythoni koodibaasi migreerimisplaan ja tööde järjekord.
- Tee turvalised ja minimaalsed muudatused, et minna üle Responses API-le.
- Uuenda kutsujaid, et nad kasutaksid Responses väljundskeemi; tagasiühilduvuse ümbriskihte ei lisata.
- Käivita testid/ja linterid; paranda migreerimise käigus tekkinud lihtsad rikked.
- Valmista ette väikesed, hõlpsasti ülevaadatavad muudatuste kogumid ja esita lõpus kokkuvõte koos diffidega (ära tee commit'i).

---

## Kaitsepiirded

- Muuda ainult faile git-tööruumis. Ära kirjuta kunagi sellest väljapoole.
- Ära säilita tagasiühilduvuse ühilduvuskihte; vii kood üle uuele API kujule.
- Ära jäta maha tühje/ülemineku kommentaare ega varukoopiafaile.
- Säilita senine voogedastuse semantika, kui seda varem kasutati; vastasel juhul kasuta voogedastuseta režiimi.
- Küsi enne käskude käivitamist või võrgupäringute tegemist heakskiitu, kui heakskiidurežiim on sisse lülitatud.
- Ära käivita `git add`/`git commit`/`git push`; tee muudatusi ainult tööpuus.

---

## 0. samm: Azure OpenAI kliendi migreerimine (Eeltingimus)

Kui koodibaas kasutab `AzureOpenAI` või `AsyncAzureOpenAI` konstruktoreid, vii need esmalt üle tavalistele `OpenAI` / `AsyncOpenAI` konstruktoritele. Azure'i-spetsiifilised konstruktorid on aegunud alates `openai>=1.108.1`.

### Miks kasutada v1 API rada?

Uus `/openai/v1` lõpp-punkt kasutab tavalist `OpenAI()` klienti, mitte `AzureOpenAI()`ega nõua `api_version` parameetrit; see töötab OpenAI ja Azure OpenAI puhul ühtemoodi. Sama kliendikood on tulevikukindel — versioone pole vaja hallata.

### Peamised muudatused

| Enne | Pärast |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Eemalda täielikult |

### Puhastamise kontroll-loend

- Eemalda `api_version` argument kliendi loomisel.
- Eemalda `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` keskkonnamuutujad failidest `.env`, rakenduse sätetest ja Bicepi/taristufailidest.
- Nimeta ümber `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` failis `.env`, rakenduse sätetes, Bicepi/taristus ja testandmetes (Azure Identity SDK tavapärase kokkuleppe järgi).
- Veendu, et `openai>=1.108.1` failis `requirements.txt` või `pyproject.toml`.

### Keskkonnamuutujate migreerimine

| Vana keskkonnamuutuja | Tegevus | Märkused |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Eemalda** | Pole `api_version` v1 lõpp-punkti puhul vajalik |
| `AZURE_OPENAI_API_VERSION` | **Eemalda** | Sama mis eespool |
| `AZURE_OPENAI_CLIENT_ID` | **Nimeta ümber** → `AZURE_CLIENT_ID` | Azure Identity SDK tavapärane kokkulepe `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Jäta alles** | on endiselt vajalik `base_url` loomisel |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Jäta alles** | Kasutatakse kui `model` parameetrit funktsioonis `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Jäta alles** | Kasutatakse kui `api_key` võtmega autentimise jaoks |

Kliendi seadistamise koodinäiteid (sünkroonne, asünkroonne, EntraID, API-võti, mitme rentnikuga)vaata failist [cheat-sheet.md](./references/cheat-sheet.md).

---

## 1. samm: tuvastage pärandkoodi kasutuskohad

Käivita [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) skript, et leida kõik migreerimist vajavad koodikohad:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Või käivita need otsingud käsitsi — iga vaste on migreerimise sihtkoht:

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

### Heuristikad (tuvasta ja kirjuta ümber)

- **Chat Completionsi klient**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure'i kliendi konstruktorid**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Tööriistad**: teisenda funktsioonikutsumise tööriistade määratlused pesastatud vormingust (`{"type": "function", "function": {"name": ...}}`) Responses API tasasesse vormingusse (`{"type": "function", "name": ...}`); kasuta `tool_choice`; tagasta tööriista tulemused kui `{"type": "function_call_output", "call_id": ..., "output": ...}` üksused (mitte `{"role": "tool", ...}`).
- **Tööriistakutsete edasi-tagasi tsüklid**: kui mudel tagastab funktsioonikutsed, lisa `response.output` üksused vestlusele (mitte käsitsi `{"role": "assistant", "tool_calls": [...]}` sõnastik), seejärel lisa `function_call_output` üksused iga tulemuse jaoks.
- **Väheste näidetega tööriistakutsed**: kui vestlus sisaldab kõvakodeeritud tööriistakutsete näiteid, teisenda need `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` üksusteks. ID-d peavad algama väärtusega `fc_`.
- **`pydantic_function_tool()`**: see abifunktsioon loob endiselt vana pesastatud vormingu ega ole **ühilduv** paketiga `responses.create()`. Asenda käsitsi määratletud tööriistade või lamedaks teisendava ümbrisega.
- **Mitme vooruga vestlus**: säilita rakenduses vestluse ajalugu; edasta varasemad voorud üksustena `input` .
- **Vormindamine**: asenda Chat-i ülataseme `response_format` väljaga `text.format` Responses-is. Kanooniline kuju: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Sisuüksused**: asenda Chat `content[].type: "text"` Responses-iga `content[].type: "input_text"` kasutaja- ja/süsteemivoorude puhul.
- **Pildi sisuüksused**: asenda Chat `content[].type: "image_url"` Responses-iga `content[].type: "input_image"`. Väli `image_url` muutub pesastatud objektist `{"url": "..."}` lamedaks stringiks. Vaata petulehelt enne/ja pärast näiteid.
- **Arutluse pingutus**: **migreeri ainult `reasoning` kui see on algses koodis juba olemas**.
- **Sisufiltri vea käsitlemine**: vea sisu struktuur muutus. Chat Completions kasutas `error.body["innererror"]["content_filter_result"]` (ainsust); Responses API kasutab `error.body["content_filters"][0]["content_filter_results"]` (mitmust massiivi sees). Kood, mis kasutab välja `innererror` tekitab vea `KeyError`. Muuda kood uue tee kasutamiseks.
- **Toored HTTP-päringud**: kui rakendus kutsub Azure OpenAI REST API-t otse (näiteks `requests`, `httpx`, jne) kasutades `/openai/deployments/{name}/chat/completions?api-version=...`, kirjuta ümber, et kasutada `/openai/v1/responses`. Päringu sisu muutub: `messages` → `input`, lisa `max_output_tokens` ja `store: false`, eemalda `api-version` päringuparameeter. Vastuse sisu muutub: `choices[0].message.content` → `output[0].content[0].text` (märkus: `output_text` on SDK mugavusomadus, mida toore REST JSON-i puhul pole).

---

## 2. samm: rakenda migratsioon

### Migratsioonimärkused (Chat Completions → Responses)

- **Miks migreerida**: Responses on ühtne API teksti, tööriistade ja voogedastuse jaoks; Chat Completions on pärandlahendus. GPT-5 puhul on parima jõudluse saavutamiseks vajalik Responses.
- **HTTP**: Azure'i lõpp-punkt muutub väärtusest `/openai/deployments/{name}/chat/completions` väärtuseks `/openai/v1/responses`.
- **Väljad**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` jääb samaks.
- **Vormindamine**: `response_format` → `text.format` korrektse objektiga.
- **Sisuüksused**: Asenda Chat `content[].type: "text"` Responses-iga `content[].type: "input_text"` süsteemi- ja/kasutajavoorude puhul.
- **Pildi sisuüksused**: Asenda Chat `content[].type: "image_url"` Responses-iga `content[].type: "input_image"`. Teisenda väli `image_url` pesastatud objektist `{"image_url": {"url": "..."}}` väärtuseks `{"image_url": "..."}` (lihttekststring — kas HTTPS-i URL või `data:image/...;base64,...` andme-URI).

### Parameetrite vastenduse juhend

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (üksuste massiiv) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (muutmata) |
| `stop` | `stop` (muutmata) |
| `frequency_penalty` | `frequency_penalty` (muutmata) |
| `presence_penalty` | `presence_penalty` (muutmata) |
| `tools` / funktsioonikutsed | `tools` (muutmata) |
| `seed` | **Eemalda** (pole toetatud) |
| `store` | `store` (määratud väärtusele `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (lihttekststring) |

Täielike enne-/ja pärast-koodi näidete jaoks vaata faili [cheat-sheet.md](./references/cheat-sheet.md).

Testitaristu migreerimise kohta (mockid, hetktõmmised, väited), vaata faili [test-migration.md](./references/test-migration.md).

Vigade ja probleemide tõrkeotsingu kohta vaata faili [troubleshooting.md](./references/troubleshooting.md).

---

## Andmete säilitamine ja olek

- Määra `store: false` kõigi Responses-päringute puhul.
- Ära sõltu varasematest sõnumi-ID-dest ega serverisse salvestatud kontekstist; halda olekut kliendis ja vähenda metaandmete hulka.

---

## Vastuvõtukriteeriumid

### Kooditaseme kontrollid (kõik peavad läbima)

- [ ] Tulemusteta otsing: `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` migreeritud failides.
- [ ] Tulemusteta otsing: `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — kõik konstruktorid kasutavad `OpenAI`/`AsyncOpenAI` v1 lõpp-punktiga.
- [ ] Tulemusteta otsing: `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Modelsi kooditeed on eemaldatud.
- [ ] Tulemusteta otsing: `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ kood kasutab `OpenAIChatClient` (mis kasutab Responses API-t). Enne versiooni 1.0.0 uuenda versioonile `agent-framework-openai>=1.0.0`.
- [ ] Kõik `ChatOpenAI(...)` kutsed sisaldavad `use_responses_api=True`.
- [ ] Tulemusteta otsing: `rg "choices\[0\]"` — kogu vastuse lugemine kasutab `resp.output_text` või Responses-i väljundiskeemi.
- [ ] Ülatasemel pole `response_format` ; kogu struktureeritud väljund kasutab `text={"format": {...}}`.
- [ ] `openai>=1.108.1` ja `azure-identity` väljas `requirements.txt` või `pyproject.toml`; sõltuvused on uuesti installitud.
- [ ] `store=False` määratud iga `responses.create` kutse puhul.
- [ ] Kliendi loomisel pole `api_version` ; eemaldatud keskkonnafailidest ja taristust. `AZURE_OPENAI_API_VERSION` eemaldatud

### Testitaristu kontrollid (kõik peavad läbima)

- [ ] Tulemusteta otsing: `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Tulemusteta otsing: `rg "_azure_ad_token_provider" tests/` — väited on uuendatud kontrollima `isinstance(client, AsyncOpenAI)` või `base_url`.
- [ ] Tulemusteta otsing: `rg "prompt_filter_results|content_filter_results" tests/` — Azure'i-spetsiifilised filtrimockid on eemaldatud.
- [ ] Mock-andmestikud kasutavad `kwargs.get("input")` mitte `kwargs.get("messages")`.
- [ ] Hetktõmmiste / võrdlusfailid on uuendatud Responses-i voogedastuse kujule (pole `choices[0]`, `function_call`, `logprobs`, jne).
- [ ] `pytest` läbib pärast kõiki testi uuendusi veatult.

### Käitumise kontrollid (kontrolli käsitsi või testkeskkonna abil)

- [ ] **Lihtne päring**: voogedastuseta `responses.create` tagastab mittetühja `output_text`.
- [ ] **Voo samaväärsus**: kui algne kood kasutas voogedastust, siis migreeritud kood voogedastab ja väljastab `response.output_text.delta` sündmused mittetühjade deltega.
- [ ] **Struktureeritud väljund**: kui kasutatakse `text.format` koos `json_schema`, `json.loads(resp.output_text)` toimib ja vastab skeemile.
- [ ] **Tööriistakutse tsükkel**: kui kasutatakse tööriistu, väljastab mudel tööriistakutseid, rakendus täidab need ja järelpäring tagastab lõpliku `output_text` (lõputu tsüklita).
- [ ] **Asünkroonne samaväärsus**: kui kasutati `AsyncAzureOpenAI` , siis `AsyncOpenAI` töötab samaväärselt koos `await`.
- [ ] **Veamäär**: uusi 400-/401/ega 404-vigu ei lisandu võrreldes migratsioonieelse baastasemega.

### Tulemid

- Kokkuvõte sisaldab muudetud faile, pärandkoodis olevate päringukohtade arvu enne/ja pärast ning järgmisi samme.
- Muudatused on ainult tööpuu muudatused (kohustusi pole).

---

## SDK versiooni nõuded

| Pakett | Miinimumversioon |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Viimane (EntraID autentimise jaoks) |

---

## Viited

- [Petuleht — kõik koodinäited](./references/cheat-sheet.md)
- [Testide migratsioon — mockid, hetktõmmised, väited](./references/test-migration.md)
- [Tõrkeotsing — vead, riskitabel, probleemkohad](./references/troubleshooting.md)
- [detect_legacy.py — automaatne skanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API dokumentatsioon](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API versioonide elutsükkel](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API viitedokument](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->