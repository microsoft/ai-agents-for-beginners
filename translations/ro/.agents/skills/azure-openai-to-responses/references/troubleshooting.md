# Depanare, tabelul riscurilor și capcane

## Depanarea erorilor 400

| Eroare | Remediere |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definiția instrumentului folosește formatul imbricat vechi Chat Completions | Aplatizați din `{"type": "function", "function": {"name": ...}}` în `{"type": "function", "name": ..., "parameters": ...}` — numele, descrierea și parametrii merg la nivelul superior |
| `unknown_parameter: input[N].tool_calls` | Rezultatele instrumentelor din mai multe ture folosesc formatul vechi Chat Completions | Înlocuiți `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` cu `response.output` elemente + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` lipsește instrumentul `required` matrice | Când `strict: true`, toate proprietățile trebuie enumerate în `required` și `additionalProperties: false` trebuie setat |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` lipsește instrumentul `additionalProperties: false` | Adăugați `"additionalProperties": false` la obiectul parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID-ul are prefixul greșit | ID-urile apelurilor de funcții trebuie să înceapă cu `fc_` (de exemplu, `fc_example1`), nu cu `call_` |
| `missing_required_parameter: text.format.name` | Adăugați `"name"` cheia la dicționarul format (de exemplu, `"name": "Output"`) |
| `invalid_type: text.format` | Asigurați-vă că `text.format` este un dicționar cu chei `type`, `name`, `strict`, `schema` — nu un șir |
| `invalid input content type` | Folosiți `input_text`/`output_text` tipuri de conținut în loc de Chat `text` |
| `invalid input content type` (imagine) | Conținutul imaginii folosește în continuare `"type": "image_url"` | Schimbați în `"type": "input_image"` |
| `Expected object, got string` pe `image_url` | `image_url` este încă un obiect imbricat `{"url": "..."}` | Aplatizați într-un șir simplu: `"image_url": "https://..."` sau `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` pentru `max_output_tokens` | Minimul este **16** pentru Azure OpenAI. Folosiți peste 50 pentru teste și peste 1000 în producție. |
| `429 Too Many Requests` în timpul transmiterii în flux | Limitat de rată. Încadrați transmiterea în flux într-un `try/except`, transmiteți JSON-ul de eroare către frontend și implementați backoff/reîncercare. |
| `KeyError: 'innererror'` la eroarea filtrului de conținut | Structura corpului erorii filtrului de conținut s-a schimbat în Responses API | Chat Completions folosea `error.body["innererror"]["content_filter_result"]`; Responses API folosește `error.body["content_filters"][0]["content_filter_results"]` (plural, într-o matrice). Rescrieți toate `innererror` accesările. |

---

## Tabelul riscurilor migrării

| Simptom | Greșeală probabilă | Remediere |
|---------|---------------|-----|
| Gol `output_text` / răspuns trunchiat | `max_output_tokens` prea mic pentru modelele de raționament | Setați `max_output_tokens=1000` sau mai mult — tokenurile de raționament se scad din limită |
| `400 invalid_type: text.format` | S-a transmis `response_format` un șir în loc de `text.format` dicționar | Folosiți `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` pe `/openai/v1/responses` | Greșit `base_url` — lipsește sufixul `/openai/v1/` sufix | Asigurați-vă că `base_url=f"{endpoint}/openai/v1/"` (cu bară oblică finală) |
| `401 Unauthorized` după trecerea la `OpenAI()` | `api_key` nu este setat sau furnizorul de tokenuri nu a fost transmis corect | Pentru EntraID: `api_key=token_provider` (apelabilul). Pentru cheia API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modelul returnează `deployment not found` | `model` parametrul nu corespunde numelui implementării Azure | Folosiți `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — acesta este numele implementării, nu numele modelului |
| `json.loads(resp.output_text)` generează o eroare `JSONDecodeError` | Schema nu este impusă sau modelul nu acceptă JSON strict | Asigurați-vă că `"strict": True` este în schemă și verificați dacă modelul acceptă ieșire structurată |
| Transmiterea în flux nu produce evenimente `delta` evenimente | Se verifică tipul greșit de eveniment | Filtrați după `event.type == "response.output_text.delta"`, nu după `chat.completion.chunk` |
| `400` eroare la introducerea imaginii după migrare | Tipul conținutului imaginii nu a fost actualizat | Schimbați `"type": "image_url"` → `"type": "input_image"` și aplatizați `"image_url": {"url": "..."}` → `"image_url": "..."` (șir simplu) |
| Apelurile instrumentului intră într-o buclă infinită | Lipsește rezultatul instrumentului din solicitarea ulterioară `input` | După executarea unui instrument, adăugați un element `{"type": "function_call_output", "call_id": ..., "output": ...}` la `input` în următoarea solicitare |
| `temperature` eroare cu GPT-5 sau seria o | Explicit `temperature` valoare diferită de 1 | Eliminați `temperature` sau setați la `1` pentru modelele GPT-5 și din seria o (o1, o3-mini, o3, o4-mini) |
| `top_p` eroare cu seria o | `top_p` nu este acceptat | Eliminați `top_p` când vizați modele din seria o |
| `max_completion_tokens` nu este recunoscut | Se folosește un parametru specific Azure | Înlocuiți `max_completion_tokens` cu `max_output_tokens`. Setați la 4096+ pentru seria o (tokenurile de raționament se scad din limită). |
| Gol/ieșire trunchiată de la seria o | `max_output_tokens` prea mic | Seria o folosește tokenuri de raționament intern. Setați `max_output_tokens=4096` sau mai mult — nu 500–1000. |
| `400 integer_below_min_value` pentru `max_output_tokens` | Valoare sub 16 | Azure OpenAI impune `max_output_tokens >= 16`. Folosiți peste 50 pentru teste smoke și peste 1000 în producție. |
| `429 Too Many Requests` la mijlocul fluxului | Limitat de Azure OpenAI | Fluxul se întrerupe în tăcere fără gestionarea erorilor. Încadrați întotdeauna `async for event in await coroutine:` în `try/except` și transmiteți `{"error": str(e)}` către frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Locatar greșit sau nu sunteți autentificat | Transmiteți `tenant_id=os.getenv("AZURE_TENANT_ID")` explicit. Rulați `azd auth login --tenant <tenant-id>` local. |
| `404 Not Found` folosind GitHub Models (`models.github.ai`) | GitHub Models nu acceptă Responses API | Eliminați complet calea de cod GitHub Models. Folosiți Azure OpenAI, OpenAI sau un endpoint local compatibil (de exemplu, Ollama cu suport pentru Responses). |
| MAF `OpenAIChatCompletionClient` folosește încă Chat Completions | Se folosește clientul MAF vechi în versiunea 1.0.0+ | În MAF 1.0.0+, `OpenAIChatClient` folosește Responses API în mod implicit. Înlocuiți `OpenAIChatCompletionClient` cu `OpenAIChatClient`. Pentru versiunile anterioare lui 1.0.0, actualizați la `agent-framework-openai>=1.0.0`. |
| Agentul LangChain returnează un rezultat gol sau eșuează la apelurile instrumentelor | `ChatOpenAI` nu folosește Responses API | Adăugați `use_responses_api=True` la `ChatOpenAI(...)`. Schimbați și `.content` → `.text` în mesajele de răspuns. |
| `KeyError: 'innererror'` în handlerul erorilor filtrului de conținut | Structura corpului erorii s-a schimbat în Responses API | Rescrieți `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Wrapperul `innererror` a dispărut; detaliile filtrului de conținut sunt acum într-o matrice de nivel superior `content_filters` matrice cu `content_filter_results` (la plural) în fiecare intrare. |
| Apel HTTP brut către `/openai/deployments/.../chat/completions` returnează 404 | Endpoint-ul REST vechi Chat Completions | Rescrieți URL-ul în `/openai/v1/responses`. Schimbați corpul solicitării: `messages` → `input`, adăugați `max_output_tokens` + `store: false`, eliminați `api-version` parametrul de interogare. Schimbați parsarea răspunsului: `choices[0].message.content` → `output[0].content[0].text` (notă: `output_text` este o proprietate utilitară a SDK-ului, nu apare în JSON-ul REST brut). |

---

## Capcane

1. Dacă foloseați anterior Chat Completions pentru starea conversației, gestionați explicit starea proprie cu Responses.
2. Preferați `max_output_tokens` în locul celui vechi `max_tokens`.
3. La migrarea la `gpt-5`, asigurați-vă că `temperature` nu este specificat sau este setat la `1`.
4. Înlocuiți Chat `content[].type: "text"` cu Responses `content[].type: "input_text"` pentru intrările utilizatorului și/de sistem.
5. Pentru `text.format`, furnizați un dicționar adecvat (de exemplu, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), nu un șir simplu.
6. Parametrul `seed` nu este acceptat în Responses; eliminați-l din solicitări.
7. **Raționament**: Includeți numai `reasoning` dacă îl folosea deja codul original. Nu adăugați `reasoning` la apelurile API care nu îl aveau — multe modele fără raționament nu acceptă acest parametru.
8. **`max_output_tokens` dimensionare**: Pentru modelele de raționament (GPT-5-mini, GPT-5, seria o), folosiți `max_output_tokens=4096` sau mai mult — nu 50–1000. Modelul folosește tokenuri de raționament intern înainte de a genera ieșirea vizibilă; limitele prea mici duc la răspunsuri trunchiate sau goale.
9. **Seria o `max_completion_tokens`**: Dacă codul original folosea `max_completion_tokens` (specific Azure pentru seria o), înlocuiți cu `max_output_tokens`. Responses API nu acceptă `max_completion_tokens`.
10. **Seria o `reasoning_effort`**: Dacă codul original folosește `reasoning_effort` (low/medium/high), migrați-l la `reasoning={"effort": "<value>"}` în apelul Responses API.
11. **Întârzierea transmiterii în flux pentru seria o**: Modelele din seria o efectuează raționamente interne înainte de a genera ieșirea. La transmiterea în flux, așteptați-vă la o întârziere mai mare înainte de primul `response.output_text.delta` eveniment. Este normal — modelul raționează, nu s-a blocat.
9. **`_azure_ad_token_provider` a dispărut**: `AsyncOpenAI` / `OpenAI` nu au atributul `_azure_ad_token_provider` . Testele sau codul care accesează acest atribut vor eșua cu `AttributeError`. Furnizorul de tokenuri este transmis ca `api_key` și nu poate fi inspectat pe obiectul clientului.
10. **Instantaneu / fișiere de referință**: Dacă suita de teste folosește testarea cu instantanee, **toate** fișierele instantaneelor care conțin formele de transmitere în flux Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, etc.) trebuie actualizate la noua formă Responses. Este ușor să nu observați acest lucru, iar testele de aserțiune pentru instantanee vor eșua.
11. **Calea pentru monkeypatch-ul mock**: Ținta monkeypatch-ului se schimbă din `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (sau `Responses.create` pentru apeluri sincrone). Folosirea căii vechi nu face nimic în tăcere — mock-ul nu va intercepta, iar testele vor apela API-ul real sau vor eșua.
12. **`input` nu `messages`**: Funcțiile mock trebuie să citească `kwargs.get("input")` nu `kwargs.get("messages")`. Responses API folosește `input` pentru istoricul conversației.
13. **Denumirea variabilelor de mediu**: Azure Identity SDK folosește `AZURE_CLIENT_ID` (nu `AZURE_OPENAI_CLIENT_ID`) pentru `ManagedIdentityCredential(client_id=...)`. Redenumiți în teste, `.env` fișiere, setările aplicației și Bicep/infrastructură.
14. **`max_output_tokens` valoarea minimă este 16**: Azure OpenAI respinge valorile sub 16 cu `400 integer_below_min_value`. Folosiți `50` pentru teste smoke, `1000`+ pentru producție. Vechiul `max_tokens` nu avea o astfel de valoare minimă.
15. **`tenant_id` pentru `AzureDeveloperCliCredential`**: Când resursa Azure OpenAI se află într-un alt locatar, **trebuie să** transmiteți `tenant_id` explicit — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Fără aceasta, acreditarea folosește în tăcere locatarul greșit și returnează `401`.
16. **Limitele de rată se manifestă diferit la transmiterea în flux**: Cu Chat Completions, un 429 împiedica de obicei pornirea fluxului. La transmiterea în flux cu Responses API, un 429 poate apărea **la mijlocul fluxului** — iteratorul asincron generează o excepție. Încadrați întotdeauna bucla de transmitere în flux într-un `try/except` și transmiteți o linie JSON de eroare, astfel încât frontendul să o poată gestiona corect.
17. **Gestionarea erorilor de transmitere în flux este obligatorie pentru aplicațiile web**: Modelul `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` este esențial. Fără el, fluxul SSE/JSONL se întrerupe în tăcere la orice eroare de pe server, iar frontendul se blochează.
18. **Definițiile instrumentelor trebuie să folosească formatul plat**: Responses API se așteaptă la `{"type": "function", "name": ..., "parameters": ...}` — nu la formatul imbricat Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Aceasta este cea mai frecventă eroare de migrare pentru codul care apelează funcții.
19. **`pydantic_function_tool()` este incompatibil**: Helperul `openai.pydantic_function_tool()` generează în continuare formatul imbricat vechi. Nu îl folosiți cu `responses.create()`. Definiți manual schemele instrumentelor sau aplatizați rezultatul.
20. **Rezultatele instrumentelor folosesc `function_call_output`, nu `role: tool`**: După executarea unui instrument, adăugați `{"type": "function_call_output", "call_id": ..., "output": ...}` — nu `{"role": "tool", "tool_call_id": ..., "content": ...}`. Pentru apelul de instrument al asistentului, folosiți `messages.extend(response.output)` — nu un `{"role": "assistant", "tool_calls": [...]}` dicționar manual.
21. **`strict: true` necesită `required` + `additionalProperties: false`**: La utilizarea `strict: true` pentru un instrument, fiecare proprietate trebuie enumerată în matricea `required` și `additionalProperties` trebuie să fie `false`. Lipsa oricăruia dintre ele provoacă o eroare 400.
22. **ID-urile apelurilor de funcții au prefixe specifice**: Atunci când furnizați exemple few-shot `function_call` elemente în `input`, câmpul `id` trebuie să înceapă cu `fc_` iar câmpul `call_id` trebuie să înceapă cu `call_` (de exemplu, `"id": "fc_example1", "call_id": "call_example1"`). Utilizarea prefixului vechi Chat Completions `call_` pentru `id` este respins.
23. **GitHub Models nu acceptă Responses API**: Dacă aplicația are o cale de cod pentru GitHub Models (`base_url` care indică spre `models.github.ai` sau `models.inference.ai.azure.com`), eliminați-o complet. Nu există o cale de migrare — treceți la Azure OpenAI, OpenAI sau la un endpoint local compatibil.
24. **Structura corpului răspunsului la erorile filtrului de conținut s-a schimbat**: Erorile Chat Completions foloseau `error.body["innererror"]["content_filter_result"]` (forma singulară). Erorile Responses API folosesc `error.body["content_filters"][0]["content_filter_results"]` (forma plurală, într-o matrice). Cheia `innererror` nu mai există. Codul care accesează direct `innererror` va genera o eroare `KeyError` în timpul execuției — acest lucru este ușor de omis la migrare, deoarece apare doar atunci când filtrul de conținut este declanșat efectiv. Căutați întotdeauna `innererror` în timpul migrării.
25. **Apelurile HTTP brute necesită rescrierea URL-ului și a corpului**: Aplicațiile care apelează direct REST Azure OpenAI (prin `requests`, `httpx`, `aiohttp`) folosind `/openai/deployments/{name}/chat/completions?api-version=...` trebuie să treacă la `/openai/v1/responses`. Corpul solicitării folosește `input` în loc de `messages`, necesită `max_output_tokens` și `store`, iar parametrul de interogare `api-version` este eliminat. Textul corpului răspunsului se află la `output[0].content[0].text` — **nu** `output_text`, care este o proprietate convenabilă a SDK-ului, absentă din JSON-ul REST brut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->