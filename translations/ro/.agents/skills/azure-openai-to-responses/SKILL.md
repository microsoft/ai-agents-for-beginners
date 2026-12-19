---
name: azure-openai-to-responses
license: MIT
---
# Migrarea aplicațiilor Python de la Azure OpenAI Chat Completions la Responses API

> **INSTRUCȚIUNI AUTORITATIVE — RESPECTAȚI-LE ÎNTOCMAI**
>
> Această competență migrează bazele de cod Python care folosesc Azure OpenAI Chat Completions
> la API-ul Responses unificat. Urmați aceste instrucțiuni cu exactitate.
> Nu improvizați mapări de parametri și nu inventați structuri API.

---

## Declanșatoare

Activați această competență când utilizatorul dorește să:
- Migreze o aplicație Python de la Chat Completions la Responses API
- Actualizeze utilizarea SDK-ului OpenAI în Python la cea mai recentă structură API pentru Azure OpenAI
- Pregătească cod Python pentru modelele GPT-5 sau mai noi, care necesită Responses pe Azure
- Treceți de la `AzureOpenAI`/`AsyncAzureOpenAI` la clientul standard `OpenAI`/`AsyncOpenAI` cu endpointul v1
- Remediați avertismentele de depreciere legate de `AzureOpenAI` constructorii sau `api_version`

---

## ⚠️ Compatibilitatea modelului — VERIFICAȚI MAI ÎNTÂI

> **Înainte de migrare, verificați dacă implementarea Azure OpenAI acceptă Responses API.**

### 1. Testați rapid implementarea (cel mai rapid)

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

> **Notă**: `max_output_tokens` are o valoare **minimă de 16** în Azure OpenAI. Valorile sub 16 returnează o eroare 400. Folosiți 50+ pentru testele rapide.

Dacă returnează 404, modelul implementat nu acceptă încă Responses — consultați referința de mai jos sau redeplasați folosind un model acceptat.

### 2. Verificați modelele disponibile în regiunea dvs. (recomandat)

Rulați instrumentul încorporat de compatibilitate a modelelor pentru a vedea ce este disponibil cu suport pentru Responses API în regiunea dvs.:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Acesta interoghează Azure ARM în timp real și afișează o matrice de compatibilitate — ce modele acceptă Responses, ieșiri structurate, instrumente etc. Folosiți `--filter gpt-5.1,gpt-5.2` pentru a restrânge rezultatele sau `--json` pentru scriptare.

### 3. Referință completă privind suportul modelelor

- **Interogare în timp real**: `python migrate.py models` (consultați mai sus — specifică regiunii și mereu actualizată)
- **Consultați disponibilitatea**: [Tabelul rezumativ al modelelor și disponibilitatea în regiuni](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Ghid de pornire rapidă și îndrumări**: **https://aka.ms/openai/start**

### ⚠️ Limitări ale modelelor mai vechi

> **AVERTISMENT**: Este posibil ca modelele mai vechi (anterioare lui `gpt-4.1`) să nu accepte pe deplin toate funcționalitățile Responses API.
>
> Limitări cunoscute ale modelelor mai vechi:
> - **`reasoning` parametrul**: Nu este acceptat de multe modele fără raționament. Migrați `reasoning` numai dacă era deja prezent în codul original.
> - **`seed` parametrul**: Nu este acceptat deloc în Responses API — eliminați-l din toate solicitările.
> - **Ieșire structurată prin `text.format`**: Este posibil ca modelele mai vechi să nu aplice în mod fiabil `strict: true` schemele JSON.
> - **Orchestrarea instrumentelor**: GPT-5+ orchestrează apelurile instrumentelor ca parte a raționamentului intern. Modelele mai vechi din Responses funcționează în continuare, dar nu au această integrare profundă.
> - **Restricții privind temperatura**: La migrarea la `gpt-5`, parametrul temperature trebuie omis sau setat la `1`. Modelele mai vechi nu au această restricție.

### Modele de raționament din seria O (o1, o3-mini, o3, o4-mini)

Modelele din seria O au restricții unice privind parametrii. La migrarea aplicațiilor care vizează modele din seria O:

- **`temperature`**: Trebuie să fie `1` (sau omis). Modelele din seria O nu acceptă alte valori.
- **`max_completion_tokens` → `max_output_tokens`**: Aplicațiile care folosesc parametrul specific Azure `max_completion_tokens` trebuie să treacă la `max_output_tokens`. Setați valori mari (4096+) deoarece tokenurile de raționament se includ în limită.
- **`reasoning_effort`**: Dacă aplicația folosește `reasoning_effort` (scăzut/mediu/ridicat), păstrați-l — Responses API acceptă acest parametru pentru modelele din seria O.
- **Comportamentul fluxului**: Modelele din seria O pot acumula ieșirea până la finalizarea raționamentului, înainte de a emite evenimente delta de text. Transmiterea în flux funcționează în continuare, dar primul `response.output_text.delta` poate sosi cu o întârziere mai mare decât în cazul modelelor GPT.
- **`top_p`**: Nu este acceptat de modelele din seria O — eliminați-l dacă este prezent.
- **Utilizarea instrumentelor**: Modelele din seria O acceptă instrumente prin Responses API la fel ca modelele GPT, dar calitatea orchestrării apelurilor de instrumente variază în funcție de model.

**Acțiune — informare proactivă privind modelul**: În timpul fazei de scanare, verificați modelul vizat de aplicație (numele implementărilor, variabilele de mediu, configurația). Dacă modelul este anterior versiunii `gpt-4.1` (nu gpt-4.1+), informați utilizatorul în mod proactiv:
- Migrarea va funcționa pentru text de bază, chat, transmitere în flux și instrumente folosind modelul actual.
- Modelele mai noi (`gpt-5.1`, `gpt-5.2`) oferă o orchestrare mai bună a instrumentelor, aplicarea ieșirilor structurate, raționament și disponibilitate în mai multe regiuni.
- Ar trebui să ia în considerare actualizarea implementării când va fi pregătit — aceasta nu blochează migrarea.

Nu blocați și nu refuzați migrarea pe baza versiunii modelului. Informarea are doar rol informativ.

### GitHub Models NU acceptă Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) nu acceptă Responses API.**

Dacă baza de cod include o cale de execuție GitHub Models (căutați `base_url` care indică spre `models.github.ai` sau `models.inference.ai.azure.com`), **eliminați-o complet** în timpul migrării. Responses API necesită Azure OpenAI, OpenAI sau un endpoint local compatibil (de exemplu, Ollama cu suport pentru Responses).

Acțiune în timpul scanării:
- Semnalați toate căile de execuție GitHub Models pentru eliminare.

---

## Migrarea cadrelor de lucru

Multe aplicații folosesc cadre de lucru de nivel superior construite peste OpenAI. La migrarea acestora, se schimbă API-ul cadrului de lucru propriu-zis — nu doar apelurile OpenAI de dedesubt.

### Microsoft Agent Framework (MAF)

**Verificați mai întâi versiunea MAF** — migrarea depinde de utilizarea MAF 1.0.0+ sau a unei versiuni beta anterioare versiunii 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **folosește deja Responses API** — nu este necesară nicio migrare. Dacă baza de cod folosește varianta veche `OpenAIChatCompletionClient` (care folosește `chat.completions.create`), înlocuiți-o cu `OpenAIChatClient`.

| Înainte | După |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Pentru a verifica versiunea: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF anterior versiunii 1.0.0 (versiuni beta/versiuni rc)

În MAF anterior versiunii 1.0.0, `OpenAIChatClient` folosea Chat Completions. Actualizați la `agent-framework-openai>=1.0.0` unde `OpenAIChatClient` folosește Responses API în mod implicit.

Nu sunt necesare alte modificări — API-urile pentru `Agent` și instrumente rămân neschimbate.

### LangChain (`langchain-openai`)

Adăugați `use_responses_api=True` la `ChatOpenAI()`. Actualizați și accesarea răspunsului din `.content` la `.text`.

| Înainte | După |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Pentru exemple complete de cod înainte și/după, consultați [cheat-sheet.md](./references/cheat-sheet.md).

---

## Îndrumări pentru migrarea interfeței frontend

> **Responses API este o preocupare a părții de server.** Migrați backendul Python; contractul HTTP al interfeței frontend ar trebui să rămână neschimbat, cu excepția cazului în care backendul este doar un intermediar subțire — în acest caz, luați în considerare adoptarea structurii solicitărilor Responses pentru a elimina un nivel de traducere. Dacă interfața frontend apelează direct OpenAI folosind o cheie de client, mutați mai întâi acele apeluri în backend.

### `@microsoft/ai-chat-protocol` depreciere

Pachetul `@microsoft/ai-chat-protocol` npm este depreciat și ar trebui înlocuit cu [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Dacă îl întâlniți într-o interfață frontend:

1. Înlocuiți eticheta scriptului CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Eliminați instanțierea `AIChatProtocolClient` instanțierea (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Înlocuiți `client.getStreamedCompletion(messages)` cu un apel direct `fetch()` către endpointul de transmitere în flux al backendului.
4. Înlocuiți `for await (const response of result)` cu `for await (const chunk of readNDJSONStream(response.body))`.
5. Actualizați accesarea proprietății din `response.delta.content` / `response.error` la `chunk.delta.content` / `chunk.error`.

---

## Obiective

- Enumerați toate punctele de apel Python care folosesc Chat Completions sau Completions vechi cu Azure OpenAI.
- Propuneți un plan de migrare și ordinea etapelor pentru baza de cod Python.
- Aplicați modificări sigure și minime pentru a trece la Responses API.
- Actualizați apelanții pentru a utiliza schema de ieșire Responses; fără învelișuri de compatibilitate retroactivă.
- Rulați testele/și verificările lint; remediați problemele minore introduse de migrare.
- Pregătiți seturi mici de modificări, ușor de revizuit, și furnizați un rezumat final cu diferențele (nu efectuați commit).

---

## Limite de siguranță

- Modificați numai fișiere din spațiul de lucru git. Nu scrieți niciodată în afara acestuia.
- Nu păstrați mecanisme de compatibilitate retroactivă; migrați codul la noua structură API.
- Nu lăsați comentarii de tranziție/rămase sau fișiere de rezervă.
- Păstrați semantica transmiterii în flux dacă era folosită anterior; în caz contrar, folosiți modul fără transmitere în flux.
- Cereți aprobare înainte de a rula comenzi sau apeluri de rețea dacă modul de aprobare este activ.
- Nu rulați `git add`/`git commit`/`git push`; efectuați numai modificări în arborele de lucru.

---

## Pasul 0: Migrarea clientului Azure OpenAI (Condiție prealabilă)

Dacă baza de cod folosește constructorii `AzureOpenAI` sau `AsyncAzureOpenAI` , migrați mai întâi la constructorii `OpenAI` / `AsyncOpenAI` standard. Constructorii specifici Azure sunt depriciați în `openai>=1.108.1`.

### De ce calea API v1?

Noul endpoint `/openai/v1` folosește clientul standard `OpenAI()` în loc de `AzureOpenAI()`, nu necesită parametrul `api_version` și funcționează identic cu OpenAI și Azure OpenAI. Același cod de client este pregătit pentru viitor — nu este necesară gestionarea versiunilor.

### Modificări esențiale

| Înainte | După |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Eliminați complet |

### Listă de verificare pentru curățare

- Eliminați `api_version` argumentul din inițializarea clientului.
- Eliminați variabilele de mediu `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` din `.env`, setările aplicației și fișierele Bicep/de infrastructură.
- Redenumiți `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` în `.env`, setările aplicației, fișierele Bicep/de infrastructură și fișierele de testare (convenția standard Azure Identity SDK).
- Asigurați-vă că `openai>=1.108.1` din `requirements.txt` sau `pyproject.toml`.

### Migrarea variabilelor de mediu

| Variabilă de mediu veche | Acțiune | Note |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Eliminați** | Nu este `api_version` necesar cu endpointul v1 |
| `AZURE_OPENAI_API_VERSION` | **Eliminați** | La fel ca mai sus |
| `AZURE_OPENAI_CLIENT_ID` | **Redenumiți** → `AZURE_CLIENT_ID` | Convenția standard Azure Identity SDK pentru `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Păstrați** | Este încă necesar pentru `base_url` inițializare |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Păstrați** | Folosit ca parametru `model` în `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Păstrați** | Folosit ca parametru `api_key` pentru autentificarea cu cheie |

Pentru exemple de cod de configurare a clientului (sincron, asincron, EntraID, cheie API, multi-tenant), consultați [cheat-sheet.md](./references/cheat-sheet.md).

---

## Pasul 1: Detectarea punctelor de apel vechi

Rulați scriptul [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) pentru a găsi toate punctele de apel care necesită migrare:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Sau efectuați manual aceste căutări — fiecare rezultat trebuie migrat:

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

### Euristici (detectare și rescriere)

- **Client Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Constructori de client Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Instrumente**: convertiți definițiile instrumentelor de apelare a funcțiilor din format imbricat (`{"type": "function", "function": {"name": ...}}`) în formatul Responses plat (`{"type": "function", "name": ...}`); folosiți `tool_choice`; returnați rezultatele instrumentelor ca elemente `{"type": "function_call_output", "call_id": ..., "output": ...}` items (nu `{"role": "tool", ...}`).
- **Cicluri dus-întors cu instrumente**: când modelul returnează apeluri de funcții, adăugați `response.output` elemente la conversație (nu un `{"role": "assistant", "tool_calls": [...]}` dict), apoi adăugați `function_call_output` elemente pentru fiecare rezultat.
- **Exemple few-shot cu instrumente**: dacă conversația include exemple codificate manual de apeluri de instrumente, convertiți-le în `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elemente. ID-urile trebuie să înceapă cu `fc_`.
- **`pydantic_function_tool()`**: acest helper încă generează formatul imbricat vechi și este **incompatibil** cu `responses.create()`. Înlocuiți-l cu definiții manuale ale instrumentelor sau cu un wrapper de aplatizare.
- **Multi-turn**: păstrați istoricul conversației în aplicație; transmiteți schimburile anterioare prin `input` elemente.
- **Formatare**: înlocuiți câmpul de nivel superior din Chat `response_format` cu `text.format` în Responses. Forma canonică: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Elemente de conținut**: înlocuiți Chat `content[].type: "text"` cu Responses `content[].type: "input_text"` pentru schimburile utilizatorului/și ale sistemului.
- **Elemente de conținut imagine**: înlocuiți Chat `content[].type: "image_url"` cu Responses `content[].type: "input_image"`. Câmpul `image_url` se schimbă dintr-un obiect imbricat `{"url": "..."}` într-un șir simplu. Consultați fișa de referință pentru exemple înainte/și după.
- **Efort de raționare**: **migrați doar `reasoning` dacă există deja în codul original**.
- **Gestionarea erorilor de filtrare a conținutului**: structura corpului erorii s-a schimbat. Chat Completions folosea `error.body["innererror"]["content_filter_result"]` (forma singulară); Responses API folosește `error.body["content_filters"][0]["content_filter_results"]` (forma plurală, în interiorul unui tablou). Codul care accesează `innererror` va genera o eroare `KeyError`. Rescrieți-l pentru a utiliza noua cale.
- **Apeluri HTTP brute**: dacă aplicația apelează direct API-ul REST Azure OpenAI (prin `requests`, `httpx`, etc.) folosind `/openai/deployments/{name}/chat/completions?api-version=...`, rescrieți pentru a utiliza `/openai/v1/responses`. Corpul cererii se schimbă: `messages` → `input`, adăugați `max_output_tokens` și `store: false`, eliminați `api-version` parametrul de interogare. Corpul răspunsului se schimbă: `choices[0].message.content` → `output[0].content[0].text` (notă: `output_text` este o proprietate de conveniență a SDK-ului, absentă din JSON-ul REST brut).

---

## Pasul 2: Aplicarea migrării

### Note privind migrarea (Chat Completions → Responses)

- **De ce să migrați**: Responses este API-ul unificat pentru text, instrumente și streaming; Chat Completions este vechi. Cu GPT-5, Responses este necesar pentru performanțe optime.
- **HTTP**: Endpointul Azure se schimbă din `/openai/deployments/{name}/chat/completions` în `/openai/v1/responses`.
- **Câmpuri**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` rămâne neschimbat.
- **Formatare**: `response_format` → `text.format` cu un obiect corespunzător.
- **Elemente de conținut**: Înlocuiți Chat `content[].type: "text"` cu Responses `content[].type: "input_text"` pentru schimburile de sistem/și cele ale utilizatorului.
- **Elemente de conținut imagine**: Înlocuiți Chat `content[].type: "image_url"` cu Responses `content[].type: "input_image"`. Aplatizați câmpul `image_url` din `{"image_url": {"url": "..."}}` în `{"image_url": "..."}` (un șir simplu — fie o adresă URL HTTPS, fie un URI `data:image/...;base64,...` de date).

### Referință pentru corespondența parametrilor

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (tablou de elemente) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (obiect) |
| `temperature` | `temperature` (neschimbat) |
| `stop` | `stop` (neschimbat) |
| `frequency_penalty` | `frequency_penalty` (neschimbat) |
| `presence_penalty` | `presence_penalty` (neschimbat) |
| `tools` / apelarea funcțiilor | `tools` (neschimbat) |
| `seed` | **Eliminați** (nu este acceptat) |
| `store` | `store` (setat la `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (șir simplu) |

Pentru exemple complete de cod înainte/și după, consultați [cheat-sheet.md](./references/cheat-sheet.md).

Pentru migrarea infrastructurii de testare (mock-uri, instantanee, aserțiuni), consultați [test-migration.md](./references/test-migration.md).

Pentru depanarea erorilor și a capcanelor, consultați [troubleshooting.md](./references/troubleshooting.md).

---

## Păstrarea datelor și gestionarea stării

- Setați `store: false` pentru toate cererile Responses.
- Nu vă bazați pe ID-uri ale mesajelor anterioare sau pe context stocat pe server; gestionați starea pe partea clientului și minimizați metadatele.

---

## Criterii de acceptare

### Condiții la nivel de cod (toate trebuie îndeplinite)

- [ ] Nicio apariție pentru `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` în fișierele migrate.
- [ ] Nicio apariție pentru `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — toți constructorii folosesc `OpenAI`/`AsyncOpenAI` cu endpointul v1.
- [ ] Nicio apariție pentru `rg "models\.github\.ai|models\.inference\.ai\.azure"` — căile de cod pentru GitHub Models au fost eliminate.
- [ ] Nicio apariție pentru `rg "OpenAIChatCompletionClient"` — codul MAF 1.0.0+ folosește `OpenAIChatClient` (care utilizează Responses API). Pentru versiunile anterioare la 1.0.0, actualizați la `agent-framework-openai>=1.0.0`.
- [ ] Toate apelurile `ChatOpenAI(...)` includ `use_responses_api=True`.
- [ ] Nicio apariție pentru `rg "choices\[0\]"` — accesarea tuturor răspunsurilor folosește `resp.output_text` sau schema de ieșire Responses.
- [ ] Niciun `response_format` la nivel superior; toate ieșirile structurate folosesc `text={"format": {...}}`.
- [ ] `openai>=1.108.1` și `azure-identity` în `requirements.txt` sau `pyproject.toml`; dependențele au fost reinstalate.
- [ ] `store=False` setat pentru fiecare apel `responses.create` .
- [ ] Niciun `api_version` la construirea clientului; `AZURE_OPENAI_API_VERSION` eliminat din fișierele env și din infrastructură.

### Condiții pentru infrastructura de testare (toate trebuie îndeplinite)

- [ ] Nicio apariție pentru `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Nicio apariție pentru `rg "_azure_ad_token_provider" tests/` — aserțiunile au fost actualizate pentru a verifica `isinstance(client, AsyncOpenAI)` sau `base_url`.
- [ ] Nicio apariție pentru `rg "prompt_filter_results|content_filter_results" tests/` — mock-urile filtrelor specifice Azure au fost eliminate.
- [ ] Fixture-urile mock folosesc `kwargs.get("input")` nu `kwargs.get("messages")`.
- [ ] Instantaneele / fișierele golden au fost actualizate la forma de streaming Responses (fără `choices[0]`, `function_call`, `logprobs`, etc.).
- [ ] `pytest` trece fără eșecuri după actualizarea tuturor testelor.

### Condiții de comportament (verificați manual sau printr-un test harness)

- [ ] **Completare de bază**: fără streaming `responses.create` returnează un rezultat nenul `output_text`.
- [ ] **Paritate pentru streaming**: dacă codul original folosea streaming, codul migrat transmite în flux și generează `response.output_text.delta` evenimente cu delta-uri nenule.
- [ ] **Ieșire structurată**: dacă se folosește `text.format` cu `json_schema`, `json.loads(resp.output_text)` reușește și respectă schema.
- [ ] **Bucla de apelare a instrumentelor**: dacă se folosesc instrumente, modelul emite apeluri de instrumente, aplicația le execută, iar cererea de urmărire returnează un rezultat final `output_text` (fără buclă infinită).
- [ ] **Paritate asincronă**: dacă s-a folosit `AsyncAzureOpenAI` , echivalentul `AsyncOpenAI` funcționează cu `await`.
- [ ] **Rata de erori**: fără erori 400 noi sau/401/erori 404 în comparație cu valoarea de referință anterioară migrării.

### Rezultate livrabile

- Rezumatul include fișierele editate, numărul de apeluri vechi înainte/și după, precum și pașii următori.
- Modificările sunt doar editări în arborele de lucru (fără commit-uri).

---

## Cerințe privind versiunile SDK-urilor

| Pachet | Versiune minimă |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Cea mai recentă (pentru autentificarea EntraID) |

---

## Referințe

- [Fișă de referință — toate fragmentele de cod](./references/cheat-sheet.md)
- [Migrarea testelor — mock-uri, instantanee, aserțiuni](./references/test-migration.md)
- [Depanare — erori, tabel de riscuri, capcane](./references/troubleshooting.md)
- [detect_legacy.py — scaner automat](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Documentația Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Ciclul de viață al versiunilor API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referință OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->