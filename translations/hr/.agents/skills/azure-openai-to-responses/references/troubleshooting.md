# Otklanjanje poteškoća, tablica rizika i zamke

## Otklanjanje poteškoća s odgovorima 400

| Pogreška | Rješenje |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definicija alata koristi stari ugniježđeni format Chat Completions | Pretvorite iz `{"type": "function", "function": {"name": ...}}` u `{"type": "function", "name": ..., "parameters": ...}` — naziv, opis i parametri idu na najvišu razinu |
| `unknown_parameter: input[N].tool_calls` | Rezultati alata u višekružnoj konverzaciji koriste stari format Chat Completions | Zamijenite `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` s `response.output` stavkama + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` nedostaje alat `required` nizom | Kada `strict: true`sva svojstva moraju biti navedena u `required` i `additionalProperties: false` mora biti postavljeno |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` nedostaje alat `additionalProperties: false` | Dodajte `"additionalProperties": false` objektu parametara |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Primjer s nekoliko primjera function_call ID ima pogrešan prefiks | ID-ovi poziva funkcija moraju počinjati s `fc_` (npr. `fc_example1`)a ne s `call_` |
| `missing_required_parameter: text.format.name` | Dodajte `"name"` ključ u rječnik formata (npr. `"name": "Output"`) |
| `invalid_type: text.format` | Provjerite je li `text.format` rječnik s ključevima `type`, `name`, `strict`, `schema` — a ne niz |
| `invalid input content type` | Koristite `input_text`/`output_text` vrste sadržaja umjesto Chat `text` |
| `invalid input content type` (slika) | Sadržaj slike i dalje koristi `"type": "image_url"` | Promijenite u `"type": "input_image"` |
| `Expected object, got string` na `image_url` | `image_url` i dalje je ugniježđeni objekt `{"url": "..."}` | Pretvorite u običan niz: `"image_url": "https://..."` ili `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` za `max_output_tokens` | Minimum je **16** u Azure OpenAI. Za testove koristite 50 ili više, a za produkciju 1000 ili više. |
| `429 Too Many Requests` tijekom strujanja | Ograničenje brzine. Omotajte strujanje u `try/except`, šaljite JSON s pogreškom sučelju i implementirajte odgodu između ponovnih pokušaja/ponovni pokušaj. |
| `KeyError: 'innererror'` u slučaju pogreške filtra sadržaja | Struktura tijela pogreške filtra sadržaja promijenila se u Responses API-ju | Chat Completions koristio je `error.body["innererror"]["content_filter_result"]`; Responses API koristi `error.body["content_filters"][0]["content_filter_results"]` (množinu, unutar niza). Prepišite sve `innererror` pristupe. |

---

## Tablica rizika migracije

| Simptom | Vjerojatna pogreška | Rješenje |
|---------|---------------|-----|
| Prazan `output_text` / skraćen odgovor | `max_output_tokens` prenizak za modele koji razmišljaju | Postavite `max_output_tokens=1000` ili više — tokeni za razmišljanje računaju se u ograničenje |
| `400 invalid_type: text.format` | Proslijeđen je `response_format` niz umjesto `text.format` rječnika | Koristite `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` na `/openai/v1/responses` | Pogrešan `base_url` — nedostaje nastavak `/openai/v1/` sufiks | Provjerite je li `base_url=f"{endpoint}/openai/v1/"` (s kosom crtom na kraju) |
| `401 Unauthorized` nakon prelaska na `OpenAI()` | `api_key` nije postavljen ili davatelj tokena nije ispravno proslijeđen | Za EntraID: `api_key=token_provider` (pozivni objekt). Za ključ API-ja: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model vraća `deployment not found` | `model` parametar ne odgovara nazivu vaše implementacije na Azureu | Koristite `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — to je naziv implementacije, a ne naziv modela |
| `json.loads(resp.output_text)` izaziva `JSONDecodeError` | Shema se ne provodi ili model ne podržava strogi JSON | Provjerite je li `"strict": True` u shemi te provjerite podržava li model strukturirani izlaz |
| Strujanje ne daje događaje `delta` događaja | Provjerava se pogrešna vrsta događaja | Filtrirajte prema `event.type == "response.output_text.delta"`, a ne prema Chatovom `chat.completion.chunk` |
| `400` pogreška pri unosu slike nakon migracije | Vrsta sadržaja slike nije ažurirana | Promijenite `"type": "image_url"` → `"type": "input_image"` i pretvorite `"image_url": {"url": "..."}` → `"image_url": "..."` (u običan niz) |
| Pozivi alata vrte se u beskonačnoj petlji | Nedostaje rezultat alata u naknadnom zahtjevu `input` | Nakon izvršavanja alata dodajte stavku `{"type": "function_call_output", "call_id": ..., "output": ...}` u `input` u sljedećem zahtjevu |
| `temperature` pogreška s GPT-5 ili modelima serije o | Izričita vrijednost `temperature` različita od 1 | Uklonite `temperature` ili postavite na `1` za modele GPT-5 i serije o (o1, o3-mini, o3, o4-mini) |
| `top_p` pogreška s modelima serije o | `top_p` nije podržano | Uklonite `top_p` pri ciljanju modela serije o |
| `max_completion_tokens` nije prepoznato | Upotreba parametra specifičnog za Azure | Zamijenite `max_completion_tokens` s `max_output_tokens`. Za modele serije o postavite na 4096 ili više (tokeni za razmišljanje računaju se u ograničenje). |
| Prazan/skraćen izlaz modela serije o | `max_output_tokens` prenizak | Modeli serije o interno koriste tokene za razmišljanje. Postavite `max_output_tokens=4096` ili više — ne 500–1000. |
| `400 integer_below_min_value` za `max_output_tokens` | Vrijednost manja od 16 | Azure OpenAI nameće minimum od `max_output_tokens >= 16`. Za probne testove koristite 50 ili više, a za produkciju 1000 ili više. |
| `429 Too Many Requests` usred strujanja | Azure OpenAI ograničio je brzinu | Strujanje se prekida bez upozorenja ako nema obrade pogrešaka. Uvijek omotajte `async for event in await coroutine:` u `try/except` i pošaljite `{"error": str(e)}` sučelju. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Pogrešan klijent ili niste prijavljeni | Izričito proslijedite `tenant_id=os.getenv("AZURE_TENANT_ID")` . Pokrenite `azd auth login --tenant <tenant-id>` lokalno. |
| `404 Not Found` pri korištenju GitHub Models (`models.github.ai`) | GitHub Models ne podržava Responses API | U potpunosti uklonite putanju koda za GitHub Models. Koristite Azure OpenAI, OpenAI ili kompatibilnu lokalnu krajnju točku (npr. Ollama s podrškom za Responses). |
| MAF `OpenAIChatCompletionClient` i dalje koristi Chat Completions | Upotrebljava se naslijeđeni MAF klijent u verziji 1.0.0 ili novijoj | U MAF-u 1.0.0 i novijim verzijama, `OpenAIChatClient` zadano koristi Responses API. Zamijenite `OpenAIChatCompletionClient` s `OpenAIChatClient`. Za verzije prije 1.0.0 nadogradite na `agent-framework-openai>=1.0.0`. |
| LangChain agent vraća prazan rezultat ili ne uspijeva pri pozivima alata | `ChatOpenAI` ne koristi Responses API | Dodajte `use_responses_api=True` u `ChatOpenAI(...)`. Također promijenite `.content` → `.text` u porukama odgovora. |
| `KeyError: 'innererror'` u rukovatelju pogrešaka filtra sadržaja | Struktura tijela pogreške promijenila se u Responses API-ju | Prepišite `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Omotač `innererror` je uklonjen; pojedinosti filtra sadržaja sada su u najvišoj razini `content_filters` niza s `content_filter_results` (množinom) unutar svakog unosa. |
| Izravni HTTP poziv na `/openai/deployments/.../chat/completions` vraća 404 | Stara krajnja točka REST API-ja Chat Completions | Prepišite URL u `/openai/v1/responses`. Promijenite tijelo zahtjeva: `messages` → `input`, dodajte `max_output_tokens` + `store: false`, uklonite `api-version` parametar upita. Promijenite obradu odgovora: `choices[0].message.content` → `output[0].content[0].text` (napomena: `output_text` svojstvo je pogodnost SDK-a i ne nalazi se u sirovom JSON-u REST odgovora). |

---

## Zamke

1. Ako ste prije koristili Chat Completions za stanje konverzacije, izričito upravljajte vlastitim stanjem pomoću Responsesa.
2. Dajte prednost `max_output_tokens` u odnosu na naslijeđeni `max_tokens`.
3. Pri migraciji na `gpt-5`provjerite da `temperature` nije naveden ili je postavljen na `1`.
4. Zamijenite Chat `content[].type: "text"` s Responses `content[].type: "input_text"` za korisničke/i sistemske unose.
5. Za `text.format`proslijedite ispravan rječnik (npr. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), a ne običan niz.
6. Parametar `seed` nije podržan u Responsesu; uklonite ga iz zahtjeva.
7. **Razmišljanje**: Uključite `reasoning` samo ako ga je izvorni kod već koristio. Nemojte dodavati `reasoning` pozivima API-ja koji ga prije nisu imali — mnogi modeli bez mogućnosti razmišljanja ne podržavaju taj parametar.
8. **`max_output_tokens` ograničenja veličine**: Za modele s mogućnostima razmišljanja (GPT-5-mini, GPT-5, serija o)koristite `max_output_tokens=4096` ili više — ne 50–1000. Model interno koristi tokene za razmišljanje prije generiranja vidljivog izlaza; preniska ograničenja uzrokuju skraćene ili prazne odgovore.
9. **Modeli serije o `max_completion_tokens`**: Ako se u izvornom kodu koristio `max_completion_tokens` (specifičan za Azure za modele serije o)zamijenite ga s `max_output_tokens`. Responses API ne prihvaća `max_completion_tokens`.
10. **Modeli serije o `reasoning_effort`**: Ako izvorni kod koristi `reasoning_effort` (nisko/srednje/visoko)migrirajte to u `reasoning={"effort": "<value>"}` u pozivu Responses API-ja.
11. **Odgoda strujanja modela serije o**: Modeli serije o interno razmišljaju prije generiranja izlaza. Pri strujanju očekujte dulju odgodu prije prvog `response.output_text.delta` događaja. To je normalno — model razmišlja, nije zapeo.
9. **`_azure_ad_token_provider` više ne postoji**: `AsyncOpenAI` / `OpenAI` nemaju atribut `_azure_ad_token_provider` . Testovi ili kod koji pristupaju tom atributu neće uspjeti s `AttributeError`. Davatelj tokena prosljeđuje se kao `api_key` i nije moguće pregledati ga na objektu klijenta.
10. **Snimke / referentne datoteke**: Ako paket testova koristi testiranje snimkama, **sve** datoteke snimaka koje sadrže oblike strujanja Chat Completionsa (`choices[0]`, `content_filter_results`, `function_call`i slično) moraju se ažurirati na novi oblik Responsesa. To se lako previdi i uzrokuje neuspješne provjere snimaka.
11. **Putanja za zakrpavanje mockova**: Cilj zakrpavanja mijenja se iz `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ili `Responses.create` za sinkrono izvođenje). Korištenje stare putanje nema vidljiv učinak — mock neće presresti poziv, pa će testovi pozvati stvarni API ili neće uspjeti.
12. **`input` ne `messages`**: Mock funkcije moraju čitati `kwargs.get("input")` a ne `kwargs.get("messages")`. Responses API za povijest konverzacije koristi `input` .
13. **Nazivi varijabli okruženja**: Azure Identity SDK koristi `AZURE_CLIENT_ID` (a ne `AZURE_OPENAI_CLIENT_ID`) za `ManagedIdentityCredential(client_id=...)`. Preimenujte u testovima, `.env` datotekama, postavkama aplikacije i infrastrukturi Bicep/.
14. **`max_output_tokens` minimum je 16**: Azure OpenAI odbija vrijednosti manje od 16 s pogreškom `400 integer_below_min_value`. Koristite `50` za probne testove, `1000`ili više za produkciju. Stari `max_tokens` nije imao takav minimum.
15. **`tenant_id` za `AzureDeveloperCliCredential`**: Kada se resurs Azure OpenAI nalazi u drugom klijentu, **morate** izričito proslijediti `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Bez toga vjerodajnica tiho koristi pogrešnog klijenta i vraća `401`.
16. **Ograničenja brzine drukčije se očituju pri strujanju**: Uz Chat Completions, odgovor 429 obično je sprječavao početak strujanja. Pri strujanju Responses API-ja odgovor 429 može se pojaviti **usred strujanja** — asinkroni iterator izbacuje iznimku. Uvijek omotajte petlju strujanja u `try/except` i pošaljite redak JSON-a s pogreškom kako bi je sučelje moglo pravilno obraditi.
17. **Obrada pogrešaka strujanja obvezna je za web-aplikacije**: Uzorak `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ključan je. Bez njega SSE/strujanje JSONL-a tiho se prekida pri svakoj pogrešci na strani poslužitelja, a sučelje se blokira.
18. **Definicije alata moraju koristiti ravni format**: Responses API očekuje `{"type": "function", "name": ..., "parameters": ...}` — a ne ugniježđeni format Chat Completionsa `{"type": "function", "function": {"name": ..., "parameters": ...}}`. To je najčešća pogreška pri migraciji koda koji poziva funkcije.
19. **`pydantic_function_tool()` nije kompatibilan**: Pomoćna funkcija `openai.pydantic_function_tool()` i dalje generira stari ugniježđeni format. Nemojte je koristiti s `responses.create()`. Ručno definirajte sheme alata ili pretvorite izlaz u ravni format.
20. **Rezultati alata upotrebljavaju `function_call_output`, a ne `role: tool`**: Nakon izvršavanja alata dodajte `{"type": "function_call_output", "call_id": ..., "output": ...}` — ne `{"role": "tool", "tool_call_id": ..., "content": ...}`. Za zahtjev asistenta prema alatu upotrijebite `messages.extend(response.output)` — ne ručni `{"role": "assistant", "tool_calls": [...]}` rječnik.
21. **`strict: true` zahtijeva `required` + `additionalProperties: false`**: Pri upotrebi `strict: true` na alatu svako svojstvo mora biti navedeno u `required` nizu i `additionalProperties` mora biti `false`. Izostanak bilo čega od toga uzrokuje pogrešku 400.
22. **ID-ovi poziva funkcija imaju posebne prefikse**: Pri navođenju few-shot `function_call` stavki u `input`, polje `id` mora počinjati s `fc_` i polje `call_id` mora počinjati s `call_` (npr., `"id": "fc_example1", "call_id": "call_example1"`). Korištenje starog prefiksa Chat Completions za `call_` pozive funkcija `id` nije dopušteno.
23. **GitHub Models ne podržava Responses API**: Ako aplikacija ima putanju koda za GitHub Models (`base_url` koja upućuje na `models.github.ai` ili `models.inference.ai.azure.com`), u potpunosti je uklonite. Ne postoji put za migraciju — prijeđite na Azure OpenAI, OpenAI ili kompatibilnu lokalnu krajnju točku.
24. **Struktura tijela pogreške filtra sadržaja promijenila se**: Pogreške Chat Completions upotrebljavale su `error.body["innererror"]["content_filter_result"]` (jedninu). Pogreške Responses API-ja upotrebljavaju `error.body["content_filters"][0]["content_filter_results"]` (množinu unutar niza). Ključ `innererror` više ne postoji. Kod koji izravno pristupa `innererror` uzrokovat će `KeyError` tijekom izvođenja — to je lako previdjeti tijekom migracije jer se pojavljuje samo kada se filtar sadržaja doista aktivira. Tijekom migracije uvijek pretražite `innererror` tijekom migracije.
25. **Izravni HTTP pozivi zahtijevaju preinaku URL-a i tijela zahtjeva**: Aplikacije koje izravno pozivaju Azure OpenAI REST API (putem `requests`, `httpx`, `aiohttp`) i upotrebljavaju `/openai/deployments/{name}/chat/completions?api-version=...` moraju prijeći na `/openai/v1/responses`Tijelo zahtjeva upotrebljava `input` umjesto `messages`zahtijeva `max_output_tokens` i `store`, a `api-version` parametar upita izostavlja se. Tekst tijela odgovora nalazi se u `output[0].content[0].text` — **ne** `output_text`, što je pomoćno svojstvo SDK-a koje nije prisutno u sirovom JSON-u REST API-ja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->