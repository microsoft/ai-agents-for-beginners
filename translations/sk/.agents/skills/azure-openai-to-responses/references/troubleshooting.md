# Riešenie problémov, tabuľka rizík a úskalia

## Riešenie problémov s chybami 400

| Chyba | Náprava |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definícia nástroja používa starý vnorený formát Chat Completions | Preveďte na plochý formát z `{"type": "function", "function": {"name": ...}}` na `{"type": "function", "name": ..., "parameters": ...}` — názov, popis a parametre patria na najvyššiu úroveň |
| `unknown_parameter: input[N].tool_calls` | Výsledky nástrojov vo viacerých ťahoch používajú starý formát Chat Completions | Nahraďte `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` za `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` chýba tool `required` pole | Keď `strict: true`, všetky vlastnosti musia byť uvedené v `required` a `additionalProperties: false` musia byť nastavené |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` chýba tool `additionalProperties: false` | Pridajte `"additionalProperties": false` do objektu parametrov |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Príklad function_call ID má nesprávnu predponu | ID volaní funkcií sa musia začínať na `fc_` (napr. `fc_example1`), nie na `call_` |
| `missing_required_parameter: text.format.name` | Pridajte `"name"` kľúč do slovníka formátu (napr. `"name": "Output"`) |
| `invalid_type: text.format` | Uistite sa, že `text.format` je slovník s kľúčmi `type`, `name`, `strict`, `schema` — nie reťazec |
| `invalid input content type` | Použite `input_text`/`output_text` typy obsahu namiesto Chat `text` |
| `invalid input content type` (obrázok) | Obsah obrázka stále používa `"type": "image_url"` | Zmeňte na `"type": "input_image"` |
| `Expected object, got string` v `image_url` | `image_url` je stále vnorený objekt `{"url": "..."}` | Preveďte na obyčajný reťazec: `"image_url": "https://..."` alebo `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` pre `max_output_tokens` | Minimum je **16** v Azure OpenAI. Na testy použite 50+, v produkcii 1000+. |
| `429 Too Many Requests` počas streamovania | Obmedzenie frekvencie. Obaľte streamovanie do `try/except`, odošlite chybový JSON frontendu a implementujte exponenciálne čakanie/opakovanie. |
| `KeyError: 'innererror'` pri chybe filtra obsahu | Štruktúra tela chyby filtra obsahu sa v Responses API zmenila | Chat Completions používalo `error.body["innererror"]["content_filter_result"]`; Responses API používa `error.body["content_filters"][0]["content_filter_results"]` (v množnom čísle, vnútri poľa). Prepíšte všetky `innererror` prístupy. |

---

## Tabuľka rizík migrácie

| Príznak | Pravdepodobná chyba | Náprava |
|---------|---------------|-----|
| Prázdna `output_text` / skrátená odpoveď | `max_output_tokens` príliš nízka hodnota pre modely uvažovania | Nastavte `max_output_tokens=1000` alebo vyššiu hodnotu — tokeny uvažovania sa započítavajú do limitu |
| `400 invalid_type: text.format` | Odovzdaný `response_format` reťazec namiesto `text.format` slovníka | Použite `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` na `/openai/v1/responses` | Nesprávny `base_url` — chýba prípona `/openai/v1/` prípona | Uistite sa, že `base_url=f"{endpoint}/openai/v1/"` (má koncovú lomku) |
| `401 Unauthorized` po prechode na `OpenAI()` | `api_key` nie je nastavený alebo poskytovateľ tokenu nebol odovzdaný správne | Pre EntraID: `api_key=token_provider` (volateľnú funkciu). Pre kľúč API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model vráti `deployment not found` | `model` parameter sa nezhoduje s názvom nasadenia v Azure | Použite `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — toto je názov nasadenia, nie názov modelu |
| `json.loads(resp.output_text)` vyvolá `JSONDecodeError` | Schéma sa nevynucuje alebo model nepodporuje striktný JSON | Uistite sa, že `"strict": True` je v schéme, a overte, či model podporuje štruktúrovaný výstup |
| Streamovanie nevytvára žiadne udalosti `delta` udalosti | Kontrola nesprávneho typu udalosti | Filtrujte podľa `event.type == "response.output_text.delta"`, nie podľa `chat.completion.chunk` |
| `400` chyba pri vstupe s obrázkom po migrácii | Typ obsahu obrázka nebol aktualizovaný | Zmeňte `"type": "image_url"` → `"type": "input_image"` a preveďte na obyčajný reťazec `"image_url": {"url": "..."}` → `"image_url": "..."` (obyčajný reťazec) |
| Volania nástrojov sa opakujú donekonečna | V následnej požiadavke chýba výsledok nástroja `input` | Po vykonaní nástroja pridajte položku `{"type": "function_call_output", "call_id": ..., "output": ...}` do `input` v nasledujúcej požiadavke |
| `temperature` chyba pri GPT-5 alebo modeloch série o | Explicitná hodnota `temperature` iná ako 1 | Odstráňte `temperature` alebo nastavte na `1` pre modely GPT-5 a série o (o1, o3-mini, o3, o4-mini) |
| `top_p` chyba pri modeloch série o | `top_p` nie je podporované | Odstráňte `top_p` pri použití modelov série o |
| `max_completion_tokens` sa nerozpozná | Používa sa parameter špecifický pre Azure | Nahraďte `max_completion_tokens` za `max_output_tokens`. Pre modely série o nastavte hodnotu na 4096+ (tokeny uvažovania sa započítavajú do limitu). |
| Prázdny/skrátený výstup modelov série o | `max_output_tokens` príliš nízka hodnota | Modely série o interne používajú tokeny uvažovania. Nastavte `max_output_tokens=4096` alebo vyššiu hodnotu — nie 500–1000. |
| `400 integer_below_min_value` pre `max_output_tokens` | Hodnota nižšia ako 16 | Azure OpenAI vyžaduje minimálne hodnotu `max_output_tokens >= 16`. Na rýchle testy použite 50+, v produkcii 1000+. |
| `429 Too Many Requests` uprostred streamovania | Azure OpenAI obmedzilo frekvenciu požiadaviek | Streamovanie sa bez spracovania chýb potichu preruší. Vždy obaľte `async for event in await coroutine:` do `try/except` a odošlite `{"error": str(e)}` frontendu. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Nesprávny tenant alebo používateľ nie je prihlásený | Odovzdajte `tenant_id=os.getenv("AZURE_TENANT_ID")` explicitne. Spustite `azd auth login --tenant <tenant-id>` lokálne. |
| `404 Not Found` pri použití GitHub Models (`models.github.ai`) | GitHub Models nepodporuje Responses API | Úplne odstráňte cestu kódu pre GitHub Models. Použite Azure OpenAI, OpenAI alebo kompatibilný lokálny koncový bod (napr. Ollama s podporou Responses). |
| MAF `OpenAIChatCompletionClient` stále používa Chat Completions | Používa sa starý klient MAF vo verzii 1.0.0+ | V MAF 1.0.0+ `OpenAIChatClient` štandardne používa Responses API. Nahraďte `OpenAIChatCompletionClient` za `OpenAIChatClient`. Pri verzii staršej ako 1.0.0 aktualizujte na `agent-framework-openai>=1.0.0`. |
| Agent LangChain vracia prázdny výsledok alebo zlyhá pri volaniach nástrojov | `ChatOpenAI` nepoužíva Responses API | Pridajte `use_responses_api=True` do `ChatOpenAI(...)`. Zmeňte aj `.content` → `.text` v správach odpovede. |
| `KeyError: 'innererror'` v obslužnej funkcii chyby filtra obsahu | Štruktúra tela chyby sa v Responses API zmenila | Prepíšte `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Obal `innererror` už neexistuje; podrobnosti o filtri obsahu sú teraz v poli najvyššej úrovne `content_filters` s `content_filter_results` (v množnom čísle) vnútri každej položky. |
| Priame volanie HTTP na `/openai/deployments/.../chat/completions` vracia chybu 404 | Starý koncový bod REST API Chat Completions | Prepíšte URL na `/openai/v1/responses`. Zmeňte telo požiadavky: `messages` → `input`, pridajte `max_output_tokens` + `store: false`, odstráňte `api-version` parameter dopytu. Zmeňte spracovanie odpovede: `choices[0].message.content` → `output[0].content[0].text` (poznámka: `output_text` je pomocná vlastnosť SDK, nie je súčasťou nespracovaného JSON-u REST API). |

---

## Úskalia

1. Ak ste predtým používali Chat Completions na správu stavu konverzácie, spravujte stav explicitne sami pomocou Responses.
2. Uprednostnite `max_output_tokens` pred starším `max_tokens`.
3. Pri migrácii na `gpt-5`sa uistite, že `temperature` nie je zadané alebo je nastavené na `1`.
4. Nahraďte Chat `content[].type: "text"` za Responses `content[].type: "input_text"` pre vstupy používateľa/a systému.
5. Pre `text.format`poskytnite správny slovník (napr. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), nie obyčajný reťazec.
6. Parameter `seed` nie je v Responses podporovaný; odstráňte ho z požiadaviek.
7. **Uvažovanie**: Zahrňte iba `reasoning` ak ho používal už pôvodný kód. Nepridávajte `reasoning` do volaní API, ktoré ho predtým nepoužívali — mnohé modely bez uvažovania tento parameter nepodporujú.
8. **`max_output_tokens` nastavenie veľkosti**: Pri modeloch uvažovania (GPT-5-mini, GPT-5, modely série o)použite `max_output_tokens=4096` alebo vyššiu hodnotu — nie 50–1000. Model pred vytvorením viditeľného výstupu interne používa tokeny uvažovania; príliš nízke limity spôsobujú skrátené alebo prázdne odpovede.
9. **Modely série o `max_completion_tokens`**: Ak pôvodný kód používal `max_completion_tokens` (špecifický pre Azure pri modeloch série o), nahraďte ho za `max_output_tokens`. Responses API neprijíma `max_completion_tokens`.
10. **Modely série o `reasoning_effort`**: Ak pôvodný kód používa `reasoning_effort` (nízku/strednú/vysokú), preveďte ju na `reasoning={"effort": "<value>"}` vo volaní Responses API.
11. **Oneskorenie streamovania modelov série o**: Modely série o vykonávajú interné uvažovanie pred vytvorením výstupu. Pri streamovaní počítajte s dlhším oneskorením pred prvou `response.output_text.delta` udalosťou. Je to normálne — model uvažuje, nezasekol sa.
9. **`_azure_ad_token_provider` už neexistuje**: `AsyncOpenAI` / `OpenAI` nemajú atribút `_azure_ad_token_provider` . Testy alebo kód, ktoré pristupujú k tomuto atribútu, zlyhajú s chybou `AttributeError`. Poskytovateľ tokenu sa odovzdáva ako `api_key` a nemožno ho zistiť z objektu klienta.
10. **Snímky / referenčné súbory**: Ak testovacia súprava používa testovanie pomocou snímok, **všetky** súbory snímok obsahujúce tvary streamovania Chat Completions (`choices[0]`, `content_filter_results`, `function_call`atď.) sa musia aktualizovať na nový tvar Responses. Ľahko sa na to zabudne, čo spôsobí zlyhania pri porovnávaní snímok.
11. **Cieľ monkeypatchu pre mocky**: Cieľ monkeypatchu sa mení z `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (alebo `Responses.create` pre synchronné volania). Pri použití starej cesty sa nič nestane — mock nezachytí volanie a testy zasiahnu skutočné API alebo zlyhajú.
12. **`input` nie `messages`**: Mockovacie funkcie musia čítať `kwargs.get("input")` nie `kwargs.get("messages")`. Responses API používa `input` pre históriu konverzácie.
13. **Pomenovanie premenných prostredia**: Azure Identity SDK používa `AZURE_CLIENT_ID` (nie `AZURE_OPENAI_CLIENT_ID`) pre `ManagedIdentityCredential(client_id=...)`. Premenujte ich v testoch, `.env` súboroch, nastaveniach aplikácie a infraštruktúre Bicep/infraštruktúre.
14. **`max_output_tokens` minimum je 16**: Azure OpenAI odmieta hodnoty nižšie ako 16 s chybou `400 integer_below_min_value`. Na rýchle testy použite `50` , `1000`+ v produkcii. Starý `max_tokens` nemal takéto minimum.
15. **`tenant_id` pre `AzureDeveloperCliCredential`**: Keď je prostriedok Azure OpenAI v inom tenante, **musíte** odovzdať `tenant_id` explicitne — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Bez neho prihlasovacie údaje potichu použijú nesprávny tenant a vrátia chybu `401`.
16. **Obmedzenia frekvencie sa pri streamovaní prejavujú inak**: Pri Chat Completions chyba 429 zvyčajne zabránila spusteniu streamu. Pri streamovaní Responses API sa chyba 429 môže vyskytnúť **uprostred streamovania** — asynchrónny iterátor vyvolá výnimku. Vždy obaľte cyklus streamovania do `try/except` a odošlite riadok JSON s chybou, aby ju frontend mohol správne spracovať.
17. **Spracovanie chýb streamovania je vo webových aplikáciách povinné**: Vzor `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` je kľúčový. Bez neho sa stream SSE/JSONL potichu ukončí pri akejkoľvek chybe na strane servera a frontend zostane visieť.
18. **Definície nástrojov musia používať plochý formát**: Responses API očakáva `{"type": "function", "name": ..., "parameters": ...}` — nie vnorený formát Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Toto je najčastejšia chyba migrácie kódu, ktorý volá funkcie.
19. **`pydantic_function_tool()` nie je kompatibilný**: Pomocná funkcia `openai.pydantic_function_tool()` stále vytvára starý vnorený formát. Nepoužívajte ju s `responses.create()`. Schémy nástrojov definujte ručne alebo výstup preveďte na plochý formát.
20. **Výsledky nástrojov používajú `function_call_output`, nie `role: tool`**: Po vykonaní nástroja pridajte `{"type": "function_call_output", "call_id": ..., "output": ...}` — nie `{"role": "tool", "tool_call_id": ..., "content": ...}`. Pre požiadavku asistenta na použitie nástroja použite `messages.extend(response.output)` — nie manuálny `{"role": "assistant", "tool_calls": [...]}` slovník.
21. **`strict: true` vyžaduje `required` + `additionalProperties: false`**: Pri použití `strict: true` na nástroji musí byť každá vlastnosť uvedená v poli `required` a `additionalProperties` musí byť `false`. Ak chýba ktorákoľvek z týchto vecí, dôjde k chybe 400.
22. **ID volaní funkcií majú špecifické predpony**: Pri zadávaní príkladov few-shot `function_call` položiek v `input`pole `id` musí začínať na `fc_` a pole `call_id` musí začínať na `call_` (napr. `"id": "fc_example1", "call_id": "call_example1"`). Použitie starej predpony Chat Completions pre `call_` je odmietnuté. `id` je odmietnuté.
23. **GitHub Models nepodporuje Responses API**: Ak aplikácia obsahuje cestu kódu pre GitHub Models (`base_url` smerujúcu na `models.github.ai` alebo `models.inference.ai.azure.com`), úplne ju odstráňte. Neexistuje spôsob migrácie — prejdite na Azure OpenAI, OpenAI alebo kompatibilný lokálny endpoint.
24. **Zmenila sa štruktúra tela chyby filtra obsahu**: Chyby Chat Completions používali `error.body["innererror"]["content_filter_result"]` (jednotné číslo)Chyby Responses API používajú `error.body["content_filters"][0]["content_filter_results"]` (množné číslo v poli). Kľúč `innererror` už neexistuje. Kód, ktorý priamo pristupuje k `innererror` vyvolá `KeyError` za behu — pri migrácii si to možno ľahko nevšimnúť, pretože sa to prejaví iba vtedy, keď sa skutočne aktivuje filter obsahu. Počas migrácie vždy vyhľadajte `innererror` počas migrácie.
25. **Pri priamych volaniach HTTP treba prepísať URL aj telo požiadavky**: Aplikácie, ktoré priamo volajú Azure OpenAI REST (cez `requests`, `httpx`, `aiohttp`) pomocou `/openai/deployments/{name}/chat/completions?api-version=...` musia prejsť na `/openai/v1/responses`. Telo požiadavky používa `input` namiesto `messages`, vyžaduje `max_output_tokens` a `store`, pričom parameter `api-version` query sa vypúšťa. Text tela odpovede sa nachádza v `output[0].content[0].text` — **nie** `output_text`, čo je pomocná vlastnosť SDK, ktorá v surovom JSON REST nie je dostupná.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->