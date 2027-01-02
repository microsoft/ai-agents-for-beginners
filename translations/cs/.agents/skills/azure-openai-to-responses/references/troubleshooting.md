# Řešení problémů, tabulka rizik a úskalí

## Řešení chyb 400

| Chyba | Oprava |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definice nástroje používá starý vnořený formát Chat Completions | Zploštěte z `{"type": "function", "function": {"name": ...}}` na `{"type": "function", "name": ..., "parameters": ...}` — name, description a parameters patří na nejvyšší úroveň |
| `unknown_parameter: input[N].tool_calls` | Výsledky nástrojů ve více tazích používají starý formát Chat Completions | Nahraďte `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` za `response.output` položky + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` chybí tool `required` pole | Když `strict: true`musí být všechny vlastnosti uvedeny v `required` a `additionalProperties: false` musí být nastaveno |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` chybí tool `additionalProperties: false` | Přidejte `"additionalProperties": false` do objektu parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID má nesprávnou předponu | ID volání funkce musí začínat na `fc_` (např. `fc_example1`), nikoli na `call_` |
| `missing_required_parameter: text.format.name` | Přidejte `"name"` klíč do slovníku formátu (např. `"name": "Output"`) |
| `invalid_type: text.format` | Zajistěte, aby `text.format` byl slovník s klíči `type`, `name`, `strict`, `schema` — nikoli řetězec |
| `invalid input content type` | Použijte `input_text`/`output_text` typy obsahu namísto Chat `text` |
| `invalid input content type` (image) | Obsah obrázku stále používá `"type": "image_url"` | Změňte na `"type": "input_image"` |
| `Expected object, got string` v `image_url` | `image_url` je stále vnořený objekt `{"url": "..."}` | Zploštěte na prostý řetězec: `"image_url": "https://..."` nebo `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` pro `max_output_tokens` | Minimum je **16** pro Azure OpenAI. Pro testy použijte 50+, pro produkční prostředí 1000+. |
| `429 Too Many Requests` během streamování | Omezeno rychlostí. Obalte streamování do `try/except`, posílejte frontendu JSON s chybou a implementujte exponenciální prodlevu/opakování. |
| `KeyError: 'innererror'` při chybě filtru obsahu | Struktura těla chyby filtru obsahu se v Responses API změnila | Chat Completions používalo `error.body["innererror"]["content_filter_result"]`; Responses API používá `error.body["content_filters"][0]["content_filter_results"]` (množné číslo, uvnitř pole). Přepište veškerý přístup k `innererror` access. |

---

## Tabulka rizik migrace

| Příznak | Pravděpodobná chyba | Oprava |
|---------|---------------|-----|
| Prázdná `output_text` / zkrácená odpověď | `max_output_tokens` příliš nízká hodnota pro modely s uvažováním | Nastavte `max_output_tokens=1000` nebo vyšší hodnotu — tokeny uvažování se započítávají do limitu |
| `400 invalid_type: text.format` | Předán `response_format` řetězec namísto `text.format` slovníku | Použijte `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` v `/openai/v1/responses` | Nesprávné `base_url` — chybí přípona `/openai/v1/` přípona | Zajistěte, aby `base_url=f"{endpoint}/openai/v1/"` (končilo lomítkem) |
| `401 Unauthorized` po přepnutí na `OpenAI()` | `api_key` není nastaveno nebo poskytovatel tokenu není předán správně | Pro EntraID: `api_key=token_provider` (volatelnou funkci). Pro klíč API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model vrací `deployment not found` | `model` param neodpovídá názvu nasazení v Azure | Použijte `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — jde o název nasazení, nikoli modelu |
| `json.loads(resp.output_text)` vyvolá `JSONDecodeError` | Schéma není vynuceno nebo model nepodporuje strict JSON | Zajistěte, aby `"strict": True` bylo ve schématu, a ověřte, že model podporuje strukturovaný výstup |
| Streamování nevydává žádné `delta` události | Kontroluje se nesprávný typ události | Filtrujte podle `event.type == "response.output_text.delta"`, nikoli podle Chat `chat.completion.chunk` |
| `400` chyba při vstupu s obrázkem po migraci | Typ obsahu obrázku nebyl aktualizován | Změňte `"type": "image_url"` → `"type": "input_image"` a zploštěte `"image_url": {"url": "..."}` → `"image_url": "..."` (prostý řetězec) |
| Volání nástrojů se opakuje donekonečna | V následné žádosti chybí výsledek nástroje `input` | Po provedení nástroje připojte položku `{"type": "function_call_output", "call_id": ..., "output": ...}` do `input` v následující žádosti |
| `temperature` chyba s GPT-5 nebo řadou o | Explicitní `temperature` hodnota jiná než 1 | Odeberte `temperature` nebo nastavte na `1` pro modely GPT-5 a řady o (o1, o3-mini, o3, o4-mini) |
| `top_p` chyba s řadou o | `top_p` není podporováno | Odeberte `top_p` při použití modelů řady o |
| `max_completion_tokens` nerozpoznáno | Používá se parametr specifický pro Azure | Nahraďte `max_completion_tokens` za `max_output_tokens`. Pro řadu o nastavte hodnotu na 4096+ (tokeny uvažování se započítávají do limitu). |
| Prázdný/zkrácený výstup řady o | `max_output_tokens` příliš nízká | Modely řady o interně používají tokeny uvažování. Nastavte `max_output_tokens=4096` nebo vyšší hodnotu — ne 500–1000. |
| `400 integer_below_min_value` pro `max_output_tokens` | Hodnota nižší než 16 | Azure OpenAI vynucuje minimum `max_output_tokens >= 16`. Pro smoke testy použijte 50+, pro produkční prostředí 1000+. |
| `429 Too Many Requests` uprostřed streamu | Omezeno rychlostí Azure OpenAI | Stream se bez ošetření chyb tiše přeruší. Vždy obalte `async for event in await coroutine:` do `try/except` a posílejte `{"error": str(e)}` frontendu. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Nesprávný tenant nebo nejste přihlášeni | Předávejte `tenant_id=os.getenv("AZURE_TENANT_ID")` explicitně. Spusťte `azd auth login --tenant <tenant-id>` lokálně. |
| `404 Not Found` při použití GitHub Models (`models.github.ai`) | GitHub Models nepodporuje Responses API | Úplně odstraňte cestu pro GitHub Models. Použijte Azure OpenAI, OpenAI nebo kompatibilní místní endpoint (např. Ollama s podporou Responses). |
| MAF `OpenAIChatCompletionClient` stále používá Chat Completions | Používá se starší klient MAF ve verzi 1.0.0+ | V MAF 1.0.0+ `OpenAIChatClient` ve výchozím nastavení používá Responses API. Nahraďte `OpenAIChatCompletionClient` za `OpenAIChatClient`. U verzí před 1.0.0 proveďte upgrade na `agent-framework-openai>=1.0.0`. |
| Agent LangChain vrací prázdný výsledek nebo selhává při volání nástrojů | `ChatOpenAI` nepoužívá Responses API | Přidejte `use_responses_api=True` do `ChatOpenAI(...)`. Změňte také `.content` → `.text` u zpráv odpovědi. |
| `KeyError: 'innererror'` v obslužné rutině chyby filtru obsahu | Struktura těla chyby se v Responses API změnila | Přepište `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Obálka `innererror` zmizela; podrobnosti o filtru obsahu jsou nyní v poli nejvyšší úrovně `content_filters` s `content_filter_results` (v množném čísle) uvnitř každé položky. |
| Nezpracované volání HTTP na `/openai/deployments/.../chat/completions` vrací 404 | Starý koncový bod REST API Chat Completions | Přepište URL na `/openai/v1/responses`. Změňte tělo požadavku: `messages` → `input`, přidejte `max_output_tokens` + `store: false`, odeberte `api-version` parametr dotazu. Změňte parsování odpovědi: `choices[0].message.content` → `output[0].content[0].text` (poznámka: `output_text` je pomocná vlastnost SDK, v nezpracovaném JSON REST API není). |

---

## Úskalí

1. Pokud jste dříve používali Chat Completions pro stav konverzace, spravujte stav explicitně sami pomocí Responses.
2. Upřednostněte `max_output_tokens` před starším `max_tokens`.
3. Při migraci na `gpt-5`zajistěte, aby `temperature` nebylo zadáno nebo bylo nastaveno na `1`.
4. Nahraďte Chat `content[].type: "text"` za Responses `content[].type: "input_text"` pro uživatelské/a systémové vstupy.
5. U `text.format`zadejte správný slovník (např. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), nikoli prostý řetězec.
6. Parametr `seed` není v Responses podporován; odeberte jej z požadavků.
7. **Uvažování**: Zahrnujte pouze `reasoning` pokud jej používal už původní kód. Nepřidávejte `reasoning` do volání API, která jej dříve neobsahovala — mnoho modelů bez uvažování tento parametr nepodporuje.
8. **`max_output_tokens` velikost**: U modelů s uvažováním (GPT-5-mini, GPT-5, řada o)použijte `max_output_tokens=4096` nebo vyšší hodnotu — ne 50–1000. Model před generováním viditelného výstupu interně používá tokeny uvažování; příliš nízké limity způsobují zkrácené nebo prázdné odpovědi.
9. **Řada o `max_completion_tokens`**: Pokud původní kód používal `max_completion_tokens` (specifické pro Azure u řady o)nahraďte jej za `max_output_tokens`. Responses API nepřijímá `max_completion_tokens`.
10. **Řada o `reasoning_effort`**: Pokud původní kód používá `reasoning_effort` (low/medium/high), převeďte jej na `reasoning={"effort": "<value>"}` ve volání Responses API.
11. **Prodleva při streamování řady o**: Modely řady o před generováním výstupu provádějí interní uvažování. Při streamování počítejte s delší prodlevou před první `response.output_text.delta` událostí. Je to normální — model uvažuje, nikoli že by se zasekl.
9. **`_azure_ad_token_provider` je pryč**: `AsyncOpenAI` / `OpenAI` nemají atribut `_azure_ad_token_provider` . Testy nebo kód, které k tomuto atributu přistupují, selžou s `AttributeError`. Poskytovatel tokenu se předává jako `api_key` a z objektu klienta jej nelze zjistit.
10. **Soubory snapshotů / pro referenční hodnoty**: Pokud testovací sada používá testování pomocí snapshotů, **všechny** soubory snapshotů obsahující tvary streamování Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, atd.) je třeba aktualizovat na nový tvar Responses. Snadno se na to zapomene a způsobuje to selhání kontrol snapshotů.
11. **Cesta monkeypatch mocku**: Cíl monkeypatch se mění z `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (nebo `Responses.create` pro synchronní volání). Použití staré cesty tiše nic neudělá — mock nezachytí volání a testy zasáhnou skutečné API nebo selžou.
12. **`input` ne `messages`**: Mockovací funkce musí číst `kwargs.get("input")` nikoli `kwargs.get("messages")`. Responses API používá `input` pro historii konverzace.
13. **Pojmenování proměnných prostředí**: Azure Identity SDK používá `AZURE_CLIENT_ID` (nikoli `AZURE_OPENAI_CLIENT_ID`) pro `ManagedIdentityCredential(client_id=...)`. Přejmenujte v testech, `.env` souborech, nastaveních aplikace a infrastruktuře Bicep/.
14. **`max_output_tokens` minimum je 16**: Azure OpenAI odmítá hodnoty nižší než 16 chybou `400 integer_below_min_value`. Pro smoke testy použijte `50` , `1000`+ pro produkční prostředí. Starý `max_tokens` takové minimum neměl.
15. **`tenant_id` pro `AzureDeveloperCliCredential`**: Pokud je prostředek Azure OpenAI v jiném tenantovi, **musíte** předat `tenant_id` explicitně — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Jinak přihlašovací údaje tiše použijí nesprávného tenanta a vrátí `401`.
16. **Omezení rychlosti se při streamování projevují odlišně**: U Chat Completions chyba 429 obvykle zabránila spuštění streamu. Při streamování přes Responses API se chyba 429 může objevit **uprostřed streamu** — asynchronní iterátor vyvolá výjimku. Vždy obalte smyčku streamování do `try/except` a posílejte řádek JSON s chybou, aby ji frontend mohl správně zpracovat.
17. **Ošetření chyb streamování je pro webové aplikace povinné**: Vzor `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` je zásadní. Bez něj se proud SSE/JSONL při jakékoli chybě na straně serveru tiše ukončí a frontend zůstane viset.
18. **Definice nástrojů musí používat plochý formát**: Responses API očekává `{"type": "function", "name": ..., "parameters": ...}` — nikoli vnořený formát Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Jde o nejčastější chybu při migraci kódu pro volání funkcí.
19. **`pydantic_function_tool()` není kompatibilní**: Pomocná funkce `openai.pydantic_function_tool()` stále generuje starý vnořený formát. Nepoužívejte ji s `responses.create()`. Schémata nástrojů definujte ručně nebo výstup zploštěte.
20. **Výsledky nástrojů používají `function_call_output`, nikoli `role: tool`**: Po spuštění nástroje připojte `{"type": "function_call_output", "call_id": ..., "output": ...}` — nikoli `{"role": "tool", "tool_call_id": ..., "content": ...}`U požadavku asistenta na nástroj použijte `messages.extend(response.output)` — nikoli ruční `{"role": "assistant", "tool_calls": [...]}` slovník.
21. **`strict: true` vyžaduje `required` + `additionalProperties: false`**: Při použití `strict: true` u nástroje musí být každá vlastnost uvedena v poli `required` a `additionalProperties` musí být `false`. Vynechání kteréhokoli z nich způsobí chybu 400.
22. **ID volání funkcí mají specifické prefixy**: Při uvádění několika ukázkových `function_call` položek v `input`, pole `id` musí začínat na `fc_` a pole `call_id` musí začínat na `call_` (např. `"id": "fc_example1", "call_id": "call_example1"`). Použití starého prefixu Chat Completions pro `call_` je odmítnuto. `id` je odmítnuto.
23. **GitHub Models nepodporuje Responses API**: Pokud aplikace obsahuje větev kódu pro GitHub Models (`base_url` směřující na `models.github.ai` nebo `models.inference.ai.azure.com`), zcela ji odstraňte. Neexistuje žádná cesta migrace — přejděte na Azure OpenAI, OpenAI nebo kompatibilní lokální endpoint.
24. **Struktura těla chyby filtru obsahu se změnila**: Chyby Chat Completions používaly `error.body["innererror"]["content_filter_result"]` (jednotné číslo). Chyby Responses API používají `error.body["content_filters"][0]["content_filter_results"]` (množné číslo, uvnitř pole). Klíč `innererror` už neexistuje. Kód, který přímo přistupuje k `innererror` vyvolá `KeyError` za běhu — při migraci si toho lze snadno nevšimnout, protože se to projeví pouze tehdy, když se skutečně aktivuje filtr obsahu. Vždy vyhledejte `innererror` během migrace.
25. **Volání HTTP přímo vyžadují přepis URL a těla požadavku**: Aplikace, které přímo volají REST API Azure OpenAI (přes `requests`, `httpx`, `aiohttp`) pomocí `/openai/deployments/{name}/chat/completions?api-version=...` musí přejít na `/openai/v1/responses`Tělo požadavku používá `input` místo `messages`vyžaduje `max_output_tokens` a `store`a parametr dotazu `api-version` se vypouští. Text těla odpovědi je v `output[0].content[0].text` — **nikoli** `output_text`, což je pomocná vlastnost SDK, která v surovém JSONu REST API není.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->