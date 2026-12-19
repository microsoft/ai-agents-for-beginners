# Probleemoplossing, risicotabel en valkuilen

## Problemen met 400-fouten oplossen

| Fout | Oplossing |
|-------|-----|
| `missing_required_parameter: tools[0].name` | De tooldefinitie gebruikt de oude geneste Chat Completions-indeling | Vlak af van `{"type": "function", "function": {"name": ...}}` naar `{"type": "function", "name": ..., "parameters": ...}` — naam, beschrijving en parameters staan op het hoogste niveau |
| `unknown_parameter: input[N].tool_calls` | Resultaten van tools in meerdere beurten gebruiken de oude Chat Completions-indeling | Vervang `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` door `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool ontbreekt `required` array | Wanneer `strict: true`, moeten alle eigenschappen worden vermeld in `required` en `additionalProperties: false` moet worden ingesteld |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool ontbreekt `additionalProperties: false` | Voeg `"additionalProperties": false` toe aan het parameterobject |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID heeft het verkeerde voorvoegsel | ID's van functieaanroepen moeten beginnen met `fc_` (bijv. `fc_example1`), niet met `call_` |
| `missing_required_parameter: text.format.name` | Voeg `"name"` sleutel toe aan de indelingsdict (bijv. `"name": "Output"`) |
| `invalid_type: text.format` | Zorg ervoor dat `text.format` een dict is met `type`, `name`, `strict`, `schema` sleutels — geen tekenreeks |
| `invalid input content type` | Gebruik `input_text`/`output_text` inhoudstypen in plaats van Chat `text` |
| `invalid input content type` (afbeelding) | Afbeeldingsinhoud gebruikt nog steeds `"type": "image_url"` | Wijzig dit in `"type": "input_image"` |
| `Expected object, got string` op `image_url` | `image_url` is nog steeds een genest object `{"url": "..."}` | Maak er een gewone tekenreeks van: `"image_url": "https://..."` of `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` voor `max_output_tokens` | Het minimum is **16** bij Azure OpenAI. Gebruik 50+ voor tests en 1000+ voor productie. |
| `429 Too Many Requests` tijdens streaming | Beperkt door snelheidslimiet. Omhul streaming met `try/except`, geef fout-JSON door aan de frontend en implementeer back-off/opnieuw proberen. |
| `KeyError: 'innererror'` bij een fout van het inhoudsfilter | De structuur van de hoofdtekst van de inhoudsfilterfout is gewijzigd in de Responses API | Chat Completions gebruikte `error.body["innererror"]["content_filter_result"]`; de Responses API gebruikt `error.body["content_filters"][0]["content_filter_results"]` (meervoud, binnen een array). Herschrijf alle `innererror` toegang. |

---

## Migratierisicotabel

| Symptoom | Waarschijnlijke fout | Oplossing |
|---------|---------------|-----|
| Leeg `output_text` / afgekapt antwoord | `max_output_tokens` te laag voor redeneermodellen | Stel `max_output_tokens=1000` of hoger in — redeneertokens tellen mee voor de limiet |
| `400 invalid_type: text.format` | Doorgegeven `response_format` tekenreeks in plaats van `text.format` dict | Gebruik `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` op `/openai/v1/responses` | Verkeerde `base_url` — ontbrekend `/openai/v1/` achtervoegsel | Zorg ervoor dat `base_url=f"{endpoint}/openai/v1/"` (met afsluitende slash) |
| `401 Unauthorized` na het overschakelen naar `OpenAI()` | `api_key` niet ingesteld of tokenprovider niet correct doorgegeven | Voor EntraID: `api_key=token_provider` (de aanroepbare). Voor een API-sleutel: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model retourneert `deployment not found` | `model` parameter komt niet overeen met de naam van je Azure-implementatie | Gebruik `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — dit is de implementatienaam, niet de modelnaam |
| `json.loads(resp.output_text)` geeft een fout `JSONDecodeError` | Schema wordt niet afgedwongen of model ondersteunt geen strikte JSON | Zorg ervoor dat `"strict": True` in het schema staat en controleer of het model gestructureerde uitvoer ondersteunt |
| Streaming levert geen `delta` gebeurtenissen op | Verkeerd gebeurtenistype gecontroleerd | Filter op `event.type == "response.output_text.delta"`, niet op Chat's `chat.completion.chunk` |
| `400` fout bij afbeeldingsinvoer na migratie | Afbeeldingstype inhoud niet bijgewerkt | Wijzig `"type": "image_url"` → `"type": "input_image"` en maak `"image_url": {"url": "..."}` → `"image_url": "..."` (platte tekenreeks) |
| Toolaanroepen blijven oneindig doorgaan | Resultaat van tool ontbreekt in vervolgverzoek `input` | Voeg na het uitvoeren van een tool een `{"type": "function_call_output", "call_id": ..., "output": ...}` item toe aan `input` in het volgende verzoek |
| `temperature` fout met GPT-5 of o-series | Expliciete `temperature` waarde anders dan 1 | Verwijder `temperature` of stel in op `1` voor GPT-5- en o-series-modellen (o1, o3-mini, o3, o4-mini) |
| `top_p` fout met o-series | `top_p` niet ondersteund | Verwijder `top_p` wanneer je o-series-modellen gebruikt |
| `max_completion_tokens` niet herkend | Azure-specifieke parameter gebruikt | Vervang `max_completion_tokens` door `max_output_tokens`. Stel in op 4096+ voor o-series (redeneertokens tellen mee voor de limiet). |
| Lege/afgekapt uitvoerresultaat van o-series | `max_output_tokens` te laag | O-series gebruikt intern redeneertokens. Stel in op `max_output_tokens=4096` of hoger — niet 500–1000. |
| `400 integer_below_min_value` voor `max_output_tokens` | Waarde lager dan 16 | Azure OpenAI dwingt `max_output_tokens >= 16`af. Gebruik 50+ voor rooktests en 1000+ voor productie. |
| `429 Too Many Requests` halverwege de stream | Snelheidslimiet van Azure OpenAI bereikt | De stream wordt stilzwijgend onderbroken zonder foutafhandeling. Omhul `async for event in await coroutine:` met `try/except` en geef `{"error": str(e)}` door aan de frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Verkeerde tenant of niet aangemeld | Geef `tenant_id=os.getenv("AZURE_TENANT_ID")` expliciet door. Voer `azd auth login --tenant <tenant-id>` lokaal uit. |
| `404 Not Found` met GitHub Models (`models.github.ai`) | GitHub Models ondersteunt de Responses API niet | Verwijder het GitHub Models-codepad volledig. Gebruik Azure OpenAI, OpenAI of een compatibel lokaal eindpunt (bijv. Ollama met ondersteuning voor Responses). |
| MAF `OpenAIChatCompletionClient` gebruikt nog steeds Chat Completions | Verouderde MAF-client gebruikt in 1.0.0+ | In MAF 1.0.0+ `OpenAIChatClient` gebruikt de Responses API standaard. Vervang `OpenAIChatCompletionClient` door `OpenAIChatClient`. Upgrade voor versies ouder dan 1.0.0 naar `agent-framework-openai>=1.0.0`. |
| LangChain-agent retourneert niets of mislukt bij toolaanroepen | `ChatOpenAI` gebruikt de Responses API niet | Voeg `use_responses_api=True` toe aan `ChatOpenAI(...)`. Wijzig ook `.content` → `.text` in responsberichten. |
| `KeyError: 'innererror'` in foutafhandelaar voor inhoudsfilterfouten | De structuur van de hoofdtekst van de fout is gewijzigd in de Responses API | Herschrijf `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. De `innererror` wrapper is verdwenen; details van inhoudsfilterfouten staan nu in een array op het hoogste niveau met `content_filters` array met `content_filter_results` (meervoud) binnen elk item. |
| Ruwe HTTP-aanroep naar `/openai/deployments/.../chat/completions` retourneert 404 | Oud REST-eindpunt van Chat Completions | Herschrijf de URL naar `/openai/v1/responses`. Wijzig de hoofdtekst van het verzoek: `messages` → `input`, voeg toe `max_output_tokens` + `store: false`, verwijder `api-version` queryparameter. Wijzig het parsen van de respons: `choices[0].message.content` → `output[0].content[0].text` (opmerking: `output_text` is een handige SDK-eigenschap en staat niet in de ruwe REST-JSON). |

---

## Valkuilen

1. Als je eerder Chat Completions gebruikte voor de gespreksstatus, beheer je de status dan expliciet zelf met Responses.
2. Geef de voorkeur aan `max_output_tokens` boven verouderde `max_tokens`.
3. Controleer bij het migreren naar `gpt-5`dat `temperature` niet is opgegeven of is ingesteld op `1`.
4. Vervang Chat `content[].type: "text"` door Responses `content[].type: "input_text"` voor gebruikers-/en systeeminvoer.
5. Voor `text.format`geef je een geldige dict op (bijv. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), geen gewone tekenreeks.
6. De `seed` parameter wordt niet ondersteund in Responses; verwijder deze uit verzoeken.
7. **Redenering**: Neem alleen `reasoning` op als de oorspronkelijke code deze al gebruikte. Voeg `reasoning` niet toe aan API-aanroepen die deze parameter niet hadden — veel niet-redeneermodellen ondersteunen deze parameter niet.
8. **`max_output_tokens` grootte**: Gebruik voor redeneermodellen (GPT-5-mini, GPT-5, o-series)of hoger — niet 50–1000. Het model gebruikt intern redeneertokens voordat het zichtbare uitvoer genereert; te lage limieten veroorzaken afgekorte of lege antwoorden. `max_output_tokens=4096` O-series
9. **Als de oorspronkelijke code `max_completion_tokens`**: gebruikte, vervang dan `max_completion_tokens` (Azure-specifiek voor o-series)door `max_output_tokens`. De Responses API accepteert `max_completion_tokens`.
10. **O-series `reasoning_effort`**: Als de oorspronkelijke code `reasoning_effort` (laag/gemiddeld/hoog)gebruikte, migreer dit dan naar `reasoning={"effort": "<value>"}` in de Responses API-aanroep.
11. **Vertraging bij o-series-streaming**: O-series-modellen voeren interne redeneringen uit voordat ze uitvoer genereren. Verwacht bij streaming een langere vertraging voordat de eerste `response.output_text.delta` gebeurtenis verschijnt. Dit is normaal — het model redeneert en is niet vastgelopen.
9. **`_azure_ad_token_provider` is verdwenen**: `AsyncOpenAI` / `OpenAI` hebben geen `_azure_ad_token_provider` kenmerk. Tests of code die dit kenmerk gebruiken, mislukken met `AttributeError`. De tokenprovider wordt doorgegeven als `api_key` en is niet inspecteerbaar op het clientobject.
10. **Snapshot- / goldenbestanden**: Als de testsuite snapshottests gebruikt, moeten **alle** snapshotbestanden met streamingstructuren van Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, enz.) worden bijgewerkt naar de nieuwe Responses-structuur. Dit is gemakkelijk over het hoofd te zien en veroorzaakt mislukte snapshotasserties.
11. **Pad voor mock-monkeypatch**: Het doel van de monkeypatch verandert van `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (of `Responses.create` voor sync). Het oude pad gebruiken doet stilzwijgend niets — de mock onderschept de aanroep niet en tests roepen de echte API aan of mislukken.
12. **`input` niet `messages`**: Mockfuncties moeten `kwargs.get("input")` lezen, niet `kwargs.get("messages")`. De Responses API gebruikt `input` voor de gespreksgeschiedenis.
13. **Naamgeving van omgevingsvariabelen**: De Azure Identity SDK gebruikt `AZURE_CLIENT_ID` (niet `AZURE_OPENAI_CLIENT_ID`) voor `ManagedIdentityCredential(client_id=...)`. Hernoem in tests, `.env` bestanden, app-instellingen en Bicep-/infrastructuur.
14. **`max_output_tokens` het minimum is 16**: Azure OpenAI weigert waarden lager dan 16 met `400 integer_below_min_value`. Gebruik `50` voor rooktests en `1000`+ voor productie. De oude `max_tokens` had geen dergelijke minimumwaarde.
15. **`tenant_id` voor `AzureDeveloperCliCredential`**: Wanneer de Azure OpenAI-resource zich in een andere tenant bevindt, moet je **expliciet** doorgeven — `tenant_id` . Zonder deze instelling gebruikt de referentie stilzwijgend de verkeerde tenant en retourneert `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. `401`.
16. **Snelheidslimieten komen bij streaming anders tot uiting**: Bij Chat Completions verhinderde een 429 doorgaans dat de stream startte. Bij streaming met de Responses API kan een 429 **halverwege de stream optreden** — de asynchrone iterator genereert een uitzondering. Omhul de streaminglus altijd met `try/except` en geef een JSON-regel met de fout door, zodat de frontend deze netjes kan afhandelen.
17. **Foutafhandeling voor streaming is essentieel voor webapps**: Het patroon `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` is essentieel. Zonder dit patroon stopt de SSE-/JSONL-stream stilzwijgend bij elke fout aan de serverzijde en loopt de frontend vast.
18. **Tooldefinities moeten een vlakke indeling gebruiken**: De Responses API verwacht `{"type": "function", "name": ..., "parameters": ...}` — niet de geneste indeling van Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Dit is de meest voorkomende migratiefout in code die functieaanroepen gebruikt.
19. **`pydantic_function_tool()` is incompatibel**: De `openai.pydantic_function_tool()` helper genereert nog steeds de oude geneste indeling. Gebruik deze niet met `responses.create()`. Definieer toolschema's handmatig of vlak de uitvoer af.
20. **Toolresultaten gebruiken `function_call_output`, niet `role: tool`**: Na het uitvoeren van een tool moet je `{"type": "function_call_output", "call_id": ..., "output": ...}` — niet `{"role": "tool", "tool_call_id": ..., "content": ...}`Voor het toolverzoek van de assistant gebruik je `messages.extend(response.output)` — geen handmatige `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` vereist `required` + `additionalProperties: false`**: Bij gebruik van `strict: true` voor een tool moet elke eigenschap worden vermeld in de `required` array en `additionalProperties` moet `false`zijn ingesteld. Als een van beide ontbreekt, leidt dat tot een 400-fout.
22. **Functieaanroep-ID's hebben specifieke voorvoegsels**: Bij het opgeven van few-shot `function_call` items in `input`moet het `id` veld beginnen met `fc_` en het `call_id` veld moet beginnen met `call_` (bijv., `"id": "fc_example1", "call_id": "call_example1"`). Het gebruik van het oude voorvoegsel van Chat Completions voor `call_` voorvoegsel voor `id` wordt afgewezen.
23. **GitHub Models ondersteunt de Responses API niet**: Als de app een codepad voor GitHub Models heeft (`base_url` dat verwijst naar `models.github.ai` of `models.inference.ai.azure.com`)verwijder dit dan volledig. Er is geen migratiepad — stap over op Azure OpenAI, OpenAI of een compatibel lokaal eindpunt.
24. **De structuur van de hoofdtekst van contentfilterfouten is gewijzigd**: Fouten van Chat Completions gebruikten `error.body["innererror"]["content_filter_result"]` (het enkelvoud)Fouten van de Responses API gebruiken `error.body["content_filters"][0]["content_filter_results"]` (het meervoud, binnen een array)De `innererror` sleutel bestaat niet meer. Code die rechtstreeks toegang krijgt tot `innererror` zal opwerpen `KeyError` tijdens runtime — dit is gemakkelijk over het hoofd te zien tijdens de migratie, omdat het alleen aan het licht komt wanneer het contentfilter daadwerkelijk wordt geactiveerd. Zoek altijd met grep naar `innererror` tijdens de migratie.
25. **Ruwe HTTP-aanroepen vereisen een herschrijving van URL + body**: Apps die de Azure OpenAI REST API rechtstreeks aanroepen (via `requests`, `httpx`, `aiohttp`) met `/openai/deployments/{name}/chat/completions?api-version=...` moeten overschakelen op `/openai/v1/responses`. De request body gebruikt `input` in plaats van `messages`vereist `max_output_tokens` en `store`, en de `api-version` queryparameter vervalt. De tekst van de response body staat op `output[0].content[0].text` — **niet** `output_text`, een gemakseigenschap van de SDK die niet aanwezig is in de ruwe REST-JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->