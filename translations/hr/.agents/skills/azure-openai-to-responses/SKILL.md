---
name: azure-openai-to-responses
license: MIT
---
# Migracija Python aplikacija s Azure OpenAI Chat Completions na Responses API

> **AUTORITATIVNE UPUTE — TOČNO IH SLIJEDITE**
>
> Ova vještina migrira Python kodne baze koje koriste Azure OpenAI Chat Completions
> na objedinjeni Responses API. Točno slijedite ove upute.
> Nemojte improvizirati mapiranja parametara ni izmišljati oblike API-ja.

---

## Okidači

Aktivirajte ovu vještinu kada korisnik želi:
- Migrirati Python aplikaciju s Azure OpenAI Chat Completions na Responses API
- Nadograditi upotrebu Python OpenAI SDK-a na najnoviji oblik API-ja za Azure OpenAI
- Pripremiti Python kod za modele GPT-5 ili novije koji na Azureu zahtijevaju Responses
- Prebaciti se s `AzureOpenAI`/`AsyncAzureOpenAI` na standardni `OpenAI`/`AsyncOpenAI` klijent s krajnjom točkom v1
- Ispraviti upozorenja o zastarjelosti povezana s `AzureOpenAI` konstruktorima ili `api_version`

---

## ⚠️ Kompatibilnost modela — PRVO PROVJERITE

> **Prije migracije provjerite podržava li vaša implementacija Azure OpenAI-ja Responses API.**

### 1. Testirajte implementaciju (najbrže)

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

> **Napomena**: `max_output_tokens` ima **minimalnu vrijednost 16** u Azure OpenAI-ju. Vrijednosti manje od 16 uzrokuju pogrešku 400. Za testove upotrijebite 50 ili više.

Ako se vrati pogreška 404, model implementacije još ne podržava Responses — provjerite referencu u nastavku ili ponovno implementirajte podržani model.

### 2. Provjerite dostupne modele u svojoj regiji (preporučeno)

Pokrenite ugrađeni alat za provjeru kompatibilnosti modela da biste vidjeli koji su modeli s podrškom za Responses API dostupni u vašoj regiji:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Ovim se uživo upituje Azure ARM i prikazuje matrica kompatibilnosti — koji modeli podržavaju Responses, strukturirani izlaz, alate itd. Upotrijebite `--filter gpt-5.1,gpt-5.2` za sužavanje rezultata ili `--json` za skriptiranje.

### 3. Potpuna referenca podrške za modele

- **Upit uživo**: `python migrate.py models` (pogledajte iznad — specifično za regiju i uvijek ažurno)
- **Pregled dostupnosti**: [Sažeta tablica modela i dostupnost po regijama](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Brzi početak i smjernice**: **https://aka.ms/openai/start**

### ⚠️ Ograničenja starijih modela

> **UPOZORENJE**: Stariji modeli (oni koji prethode `gpt-4.1`) možda neće u potpunosti podržavati sve značajke Responses API-ja.
>
> Poznata ograničenja starijih modela:
> - **`reasoning` parametar**: Nije podržan u mnogim modelima koji ne koriste zaključivanje. Migrirajte `reasoning` samo ako je već bio prisutan u izvornom kodu.
> - **`seed` parametar**: Uopće nije podržan u Responses API-ju — uklonite ga iz svih zahtjeva.
> - **Strukturirani izlaz putem `text.format`**: Stariji modeli možda neće pouzdano primjenjivati `strict: true` JSON sheme.
> - **Orkestracija alata**: GPT-5+ orkestrira pozive alata kao dio internog zaključivanja. Stariji modeli u Responsesu i dalje rade, ali nemaju tu duboku integraciju.
> - **Ograničenja temperature**: Pri migraciji na `gpt-5`, parametar temperature mora se izostaviti ili postaviti na `1`. Za starije modele takvog ograničenja nema.

### Modeli zaključivanja serije O (o1, o3-mini, o3, o4-mini)

Modeli serije O imaju jedinstvena ograničenja parametara. Pri migraciji aplikacija koje ciljaju modele serije O:

- **`temperature`**: Mora biti `1` (ili izostavljen). Modeli serije O ne prihvaćaju druge vrijednosti.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikacije koje koriste Azureov specifični parametar `max_completion_tokens` moraju prijeći na `max_output_tokens`. Postavite visoke vrijednosti (4096+) jer se tokeni zaključivanja uračunavaju u ograničenje.
- **`reasoning_effort`**: Ako aplikacija upotrebljava `reasoning_effort` (nisko/srednje/visoko), zadržite ga — Responses API podržava ovaj parametar za modele serije O.
- **Ponašanje strujanja**: Modeli serije O mogu zadržati izlaz u međuspremniku dok se ne dovrši zaključivanje, a zatim emitirati događaje delta teksta. Strujanje i dalje radi, ali prvi `response.output_text.delta` može stići s većim kašnjenjem nego kod modela GPT.
- **`top_p`**: Nije podržano u modelima serije O — uklonite ako je prisutno.
- **Upotreba alata**: Modeli serije O podržavaju alate putem Responses API-ja jednako kao modeli GPT, ali kvaliteta orkestracije poziva alata razlikuje se ovisno o modelu.

**Postupak — proaktivno informiranje o modelu**: Tijekom faze pregleda provjerite koji model aplikacija cilja (nazivi implementacija, varijable okruženja, konfiguracija). Ako je model stariji od `gpt-4.1` (ne gpt-4.1+), proaktivno obavijestite korisnika:
- Migracija će raditi za osnovni tekst, čavrljanje, strujanje i alate na vašem trenutačnom modelu.
- Noviji modeli (`gpt-5.1`, `gpt-5.2`) nude bolju orkestraciju alata, nametanje strukturiranog izlaza, zaključivanje i dostupnost u više regija.
- Kad bude spreman, korisnik bi trebao razmotriti nadogradnju implementacije — to ne sprječava migraciju.

Nemojte blokirati ni odbijati migraciju na temelju verzije modela. Savjet je samo informativan.

### GitHub Models NE podržava Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ne podržava Responses API.**

Ako kodna baza sadrži putanju koda za GitHub Models (potražite `base_url` koji upućuje na `models.github.ai` ili `models.inference.ai.azure.com`), **potpuno ga uklonite** tijekom migracije. Responses API zahtijeva Azure OpenAI, OpenAI ili kompatibilnu lokalnu krajnju točku (npr. Ollama s podrškom za Responses).

Postupak tijekom pregleda:
- Označite sve putanje koda za GitHub Models radi uklanjanja.

---

## Migracija okvira

Mnoge aplikacije upotrebljavaju okvire više razine povrh OpenAI-ja. Pri njihovoj migraciji mijenja se vlastiti API okvira — ne samo temeljni pozivi OpenAI-ja.

### Microsoft Agent Framework (MAF)

**Najprije provjerite verziju MAF-a** — migracija ovisi o tome koristite li MAF 1.0.0+ ili beta verziju prije 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **već upotrebljava Responses API** — migracija nije potrebna. Ako kodna baza koristi naslijeđeni `OpenAIChatCompletionClient` (koji upotrebljava `chat.completions.create`), zamijenite ga s `OpenAIChatClient`.

| Prije | Poslije |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Da biste provjerili svoju verziju: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF prije 1.0.0 (beta/rc izdanja)

U MAF-u prije verzije 1.0.0, `OpenAIChatClient` koristio je Chat Completions. Nadogradite na `agent-framework-openai>=1.0.0` gdje `OpenAIChatClient` prema zadanim postavkama upotrebljava Responses API.

Nisu potrebne druge promjene — `Agent` i API-ji alata ostaju isti.

### LangChain (`langchain-openai`)

Dodajte `use_responses_api=True` u `ChatOpenAI()`. Također ažurirajte pristup odgovoru s `.content` na `.text`.

| Prije | Poslije |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Za potpune primjere koda prije/i poslije pogledajte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Smjernice za migraciju sučelja

> **Responses API odnosi se na poslužiteljsku stranu.** Migrirajte Python pozadinski sustav; HTTP ugovor sučelja trebao bi ostati nepromijenjen, osim ako je vaš pozadinski sustav samo tanki prolaz — u tom slučaju razmotrite prihvaćanje oblika zahtjeva Responses kako biste uklonili sloj prevođenja. Ako sučelje izravno poziva OpenAI ključem na strani klijenta, najprije premjestite te pozive u pozadinski sustav.

### `@microsoft/ai-chat-protocol` zastarjelosti

Paket `@microsoft/ai-chat-protocol` npm je zastario i treba ga zamijeniti s [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ako naiđete na njega u sučelju:

1. Zamijenite CDN oznaku skripte:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Uklonite `AIChatProtocolClient` instanciranje (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Zamijenite `client.getStreamedCompletion(messages)` izravnim `fetch()` pozivom krajnje točke za strujanje u pozadinskom sustavu.
4. Zamijenite `for await (const response of result)` s `for await (const chunk of readNDJSONStream(response.body))`.
5. Ažurirajte pristup svojstvima s `response.delta.content` / `response.error` na `chunk.delta.content` / `chunk.error`.

---

## Ciljevi

- Nabrojite sva mjesta poziva u Pythonu koja upotrebljavaju Chat Completions ili naslijeđeni Completions s Azure OpenAI-jem.
- Predložite plan migracije i redoslijed koraka za Python kodnu bazu.
- Primijenite sigurne i minimalne izmjene za prelazak na Responses API.
- Ažurirajte pozivatelje da obrađuju shemu izlaza Responses; nemojte dodavati omotnice za povratnu kompatibilnost.
- Pokrenite testove/i provjere kvalitete koda; ispravite jednostavne probleme nastale migracijom.
- Pripremite male, pregledne skupove izmjena i završni sažetak s razlikama (nemojte stvarati commit).

---

## Zaštitne mjere

- Mijenjajte samo datoteke unutar git radnog prostora. Nikad ne zapisujte izvan njega.
- Nemojte zadržavati pomoćne slojeve za povratnu kompatibilnost; migrirajte kod na novi oblik API-ja.
- Nemojte ostavljati zastarjele/komentare o prijelazu ni sigurnosne kopije datoteka.
- Zadržite semantiku strujanja ako se prethodno upotrebljavala; u suprotnom koristite način bez strujanja.
- Zatražite odobrenje prije pokretanja naredbi ili mrežnih poziva ako je uključen način odobravanja.
- Nemojte pokretati `git add`/`git commit`/`git push`; mijenjajte samo radno stablo.

---

## Korak 0: Migracija klijenta Azure OpenAI (Preduvjet)

Ako kodna baza koristi `AzureOpenAI` ili `AsyncAzureOpenAI` konstruktore, najprije migrirajte na standardne `OpenAI` / `AsyncOpenAI` konstruktore. Azureovi specifični konstruktori zastarjeli su u `openai>=1.108.1`.

### Zašto putanja API-ja v1?

Nova `/openai/v1` krajnja točka koristi standardni `OpenAI()` klijent umjesto `AzureOpenAI()`, ne zahtijeva parametar `api_version` i jednako radi za OpenAI i Azure OpenAI. Isti je klijentski kod spreman i za budućnost — upravljanje verzijama nije potrebno.

### Ključne promjene

| Prije | Poslije |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Ukloniti u potpunosti |

### Kontrolni popis čišćenja

- Uklonite `api_version` argument iz konstrukcije klijenta.
- Uklonite `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` varijable okruženja iz `.env`, postavki aplikacije i Bicep/infrastrukturnih datoteka.
- Preimenujte `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` u `.env`, postavkama aplikacije, Bicep/infrastrukturi i testnim podacima (standardna konvencija Azure Identity SDK-a).
- Provjerite da je `openai>=1.108.1` u `requirements.txt` ili `pyproject.toml`.

### Migracija varijabli okruženja

| Stara varijabla okruženja | Radnja | Napomene |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Ukloniti** | Nije `api_version` potreban uz krajnju točku v1 |
| `AZURE_OPENAI_API_VERSION` | **Ukloniti** | Isto kao gore |
| `AZURE_OPENAI_CLIENT_ID` | **Preimenovati** → `AZURE_CLIENT_ID` | Standardna konvencija Azure Identity SDK-a za `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Zadržati** | I dalje je potreban za `base_url` konstrukciju |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Zadržati** | Upotrebljava se kao `model` parametar u `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Zadržati** | Upotrebljava se kao `api_key` za provjeru autentičnosti ključem |

Primjere koda za postavljanje klijenta (sinkronizacija, asinkroni način, EntraID, ključ API-ja, više klijenata), potražite u [cheat-sheet.md](./references/cheat-sheet.md).

---

## Korak 1: Otkrivanje mjesta naslijeđenih poziva

Pokrenite skriptu [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) da biste pronašli sva mjesta poziva koja treba migrirati:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Ili ručno pokrenite ova pretraživanja — svaki rezultat treba migrirati:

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

### Heuristike (otkrivanje i prepisivanje)

- **Klijent Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Konstruktori klijenta Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Alati**: pretvorite definicije alata za pozivanje funkcija iz ugniježđenog oblika (`{"type": "function", "function": {"name": ...}}`) u plosnati oblik Responses (`{"type": "function", "name": ...}`); upotrijebite `tool_choice`; vratite rezultate alata kao `{"type": "function_call_output", "call_id": ..., "output": ...}` stavke (a ne `{"role": "tool", ...}`).
- **Kružna razmjena s alatima**: kada model vrati pozive funkcija, dodajte `response.output` stavke u razgovor (a ne ručni `{"role": "assistant", "tool_calls": [...]}` rječnik), a zatim dodajte `function_call_output` stavke za svaki rezultat.
- **Primjeri poziva alata s nekoliko primjera**: ako razgovor uključuje hardkodirane primjere poziva alata, pretvorite ih u `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` stavke. ID-jevi moraju počinjati s `fc_`.
- **`pydantic_function_tool()`**: ovaj pomoćni program i dalje generira stari ugniježđeni format i **nije kompatibilan** s `responses.create()`. Zamijenite ga ručnim definicijama alata ili omotačem za izravnavanje.
- **Više poteza**: održavajte povijest razgovora u aplikaciji; proslijedite prethodne poteze putem `input` stavki.
- **Oblikovanje**: zamijenite Chatovu najvišu razinu `response_format` s `text.format` u Responses. Kanonski oblik: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Stavke sadržaja**: zamijenite Chat `content[].type: "text"` s Responses `content[].type: "input_text"` za korisničke/i sistemske poteze.
- **Stavke slikovnog sadržaja**: Zamijenite Chat `content[].type: "image_url"` s Responses `content[].type: "input_image"`. Polje `image_url` mijenja se iz ugniježđenog objekta `{"url": "..."}` u ravni niz. U šalabahteru pogledajte primjere prije/i poslije.
- **Razina napora zaključivanja**: **migrirajte samo `reasoning` ako već postoji u izvornom kodu**.
- **Obrada pogrešaka filtra sadržaja**: struktura tijela pogreške promijenila se. Chat Completions koristio je `error.body["innererror"]["content_filter_result"]` (jedninu); Responses API koristi `error.body["content_filters"][0]["content_filter_results"]` (množinu, unutar polja). Kod koji pristupa `innererror` izazvat će `KeyError`. Prepravite kod tako da koristi novu putanju.
- **Izravni HTTP pozivi**: ako aplikacija izravno poziva Azure OpenAI REST API (putem `requests`, `httpx`itd.) koristeći `/openai/deployments/{name}/chat/completions?api-version=...`prepravite tako da koristi `/openai/v1/responses`Tijelo zahtjeva mijenja se: `messages` → `input`dodajte `max_output_tokens` i `store: false`uklonite `api-version` parametar upita. Tijelo odgovora mijenja se: `choices[0].message.content` → `output[0].content[0].text` (napomena: `output_text` svojstvo je SDK-a radi praktičnosti i nije prisutno u sirovom REST JSON-u).

---

## Korak 2: Primijenite migraciju

### Napomene o migraciji (Chat Completions → Responses)

- **Zašto migrirati**: Responses je jedinstveni API za tekst, alate i streaming; Chat Completions je zastario. Za GPT-5 Responses je obavezan za najbolje performanse.
- **HTTP**: Azure krajnja točka mijenja se iz `/openai/deployments/{name}/chat/completions` u `/openai/v1/responses`.
- **Polja**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` ostaje.
- **Oblikovanje**: `response_format` → `text.format` s odgovarajućim objektom.
- **Stavke sadržaja**: Zamijenite Chat `content[].type: "text"` s Responses `content[].type: "input_text"` za sistemske/i korisničke poteze.
- **Stavke slikovnog sadržaja**: Zamijenite Chat `content[].type: "image_url"` s Responses `content[].type: "input_image"`. Izravnajte polje `image_url` iz `{"image_url": {"url": "..."}}` u `{"image_url": "..."}` (običan niz — HTTPS URL ili `data:image/...;base64,...` podatkovni URI).

### Referentna tablica parametara

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (polje stavki) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (nepromijenjeno) |
| `stop` | `stop` (nepromijenjeno) |
| `frequency_penalty` | `frequency_penalty` (nepromijenjeno) |
| `presence_penalty` | `presence_penalty` (nepromijenjeno) |
| `tools` / pozivanje funkcija | `tools` (nepromijenjeno) |
| `seed` | **Ukloniti** (nije podržano) |
| `store` | `store` (postavljeno na `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ravan niz) |

Za potpune primjere koda prije/i poslije pogledajte [cheat-sheet.md](./references/cheat-sheet.md).

Za migraciju testne infrastrukture (mockove, snimke stanja, tvrdnje), pogledajte [test-migration.md](./references/test-migration.md).

Za otklanjanje poteškoća s pogreškama i poznatim zamkama pogledajte [troubleshooting.md](./references/troubleshooting.md).

---

## Zadržavanje podataka i stanje

- Postavite `store: false` u svim zahtjevima Responses.
- Nemojte se oslanjati na prethodne ID-jeve poruka ni kontekst pohranjen na poslužitelju; upravljajte stanjem na strani klijenta i svedite metapodatke na najmanju mjeru.

---

## Kriteriji prihvaćanja

### Provjere na razini koda (sve moraju proći)

- [ ] Nula podudaranja za `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` u migriranim datotekama.
- [ ] Nula podudaranja za `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — svi konstruktori koriste `OpenAI`/`AsyncOpenAI` s krajnjom točkom v1.
- [ ] Nula podudaranja za `rg "models\.github\.ai|models\.inference\.ai\.azure"` — uklonjene su putanje koda za GitHub Models.
- [ ] Nula podudaranja za `rg "OpenAIChatCompletionClient"` — kod MAF 1.0.0+ koristi `OpenAIChatClient` (koji koristi Responses API). U verzijama prije 1.0.0 nadogradite na `agent-framework-openai>=1.0.0`.
- [ ] Svi `ChatOpenAI(...)` pozivi uključuju `use_responses_api=True`.
- [ ] Nula podudaranja za `rg "choices\[0\]"` — sav pristup odgovorima koristi `resp.output_text` ili shemu izlaza Responses.
- [ ] Nema `response_format` na najvišoj razini; sav strukturirani izlaz koristi `text={"format": {...}}`.
- [ ] `openai>=1.108.1` i `azure-identity` u `requirements.txt` ili `pyproject.toml`; ovisnosti su ponovno instalirane.
- [ ] `store=False` postavite pri svakom `responses.create` pozivu.
- [ ] Nema `api_version` u konstrukciji klijenta; `AZURE_OPENAI_API_VERSION` uklonjeno iz datoteka okruženja i infrastrukture.

### Provjere testne infrastrukture (sve moraju proći)

- [ ] Nula podudaranja za `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Nula podudaranja za `rg "_azure_ad_token_provider" tests/` — tvrdnje su ažurirane tako da provjeravaju `isinstance(client, AsyncOpenAI)` ili `base_url`.
- [ ] Nula podudaranja za `rg "prompt_filter_results|content_filter_results" tests/` — uklonjeni su mockovi filtra specifični za Azure.
- [ ] Mock fixturei koriste `kwargs.get("input")` ne `kwargs.get("messages")`.
- [ ] Datoteke / sa zlatnim uzorcima ažurirane su na oblik Responses streaminga (bez `choices[0]`, `function_call`, `logprobs`, itd.).
- [ ] `pytest` prolazi bez pogrešaka nakon svih ažuriranja testova.

### Provjere ponašanja (provjerite ručno ili putem testnog okruženja)

- [ ] **Osnovni dovršetak**: bez streaminga `responses.create` vraća neprazan `output_text`.
- [ ] **Usklađenost streaminga**: ako je izvorni kod koristio streaming, migrirani kod streama i generira `response.output_text.delta` događaje s nepraznim deltama.
- [ ] **Strukturirani izlaz**: ako se koristi `text.format` s `json_schema`, `json.loads(resp.output_text)` uspijeva i odgovara shemi.
- [ ] **Petlja poziva alata**: ako se koriste alati, model izdaje pozive alata, aplikacija ih izvršava, a naknadni zahtjev vraća konačni `output_text` (nema beskonačne petlje).
- [ ] **Usklađenost asinkronog načina rada**: ako se `AsyncAzureOpenAI` koristio, `AsyncOpenAI` istovjetno rješenje funkcionira s `await`.
- [ ] **Stopa pogrešaka**: nema novih pogrešaka 400/401/ni pogrešaka 404 u usporedbi s osnovnim stanjem prije migracije.

### Isporuke

- Sažetak obuhvaća uređene datoteke, broj mjesta poziva zastarjelih značajki prije/i poslije te sljedeće korake.
- Promjene su samo izmjene u radnom stablu (bez predaja).

---

## Zahtjevi za verziju SDK-a

| Paket | Minimalna verzija |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Najnovija verzija (za autentifikaciju putem Entra ID-a) |

---

## Reference

- [Šalabahter — svi isječci koda](./references/cheat-sheet.md)
- [Migracija testova — mockovi, snimke stanja, tvrdnje](./references/test-migration.md)
- [Otklanjanje poteškoća — pogreške, tablica rizika, poznate zamke](./references/troubleshooting.md)
- [detect_legacy.py — automatizirani skener](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Početni komplet za Azure OpenAI](https://aka.ms/openai/start)
- [Dokumentacija za Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Životni ciklus verzija Azure OpenAI API-ja](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referenca za OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->