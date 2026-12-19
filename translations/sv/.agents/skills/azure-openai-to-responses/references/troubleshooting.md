# Felsökning, risktabell och fallgropar

## Felsökning av 400-fel

| Fel | Åtgärd |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Verktygsdefinitionen använder det gamla kapslade formatet från Chat Completions | Platta till från `{"type": "function", "function": {"name": ...}}` till `{"type": "function", "name": ..., "parameters": ...}` — namn, beskrivning och parametrar ska ligga på den översta nivån |
| `unknown_parameter: input[N].tool_calls` | Verktygsresultat i flera turer använder det gamla Chat Completions-formatet | Ersätt `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` med `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` verktyg saknas `required` array | När `strict: true`måste alla egenskaper anges i `required` och `additionalProperties: false` måste vara inställt |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` verktyg saknas `additionalProperties: false` | Lägg till `"additionalProperties": false` i parameterobjektet |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Exempel med få skott function_call ID:t har fel prefix | Funktionsanrops-ID:n måste börja med `fc_` (t.ex. `fc_example1`), inte `call_` |
| `missing_required_parameter: text.format.name` | Lägg till `"name"` nyckeln i formatordboken (t.ex. `"name": "Output"`) |
| `invalid_type: text.format` | Se till att `text.format` är en ordbok med `type`, `name`, `strict`, `schema` nycklar — inte en sträng |
| `invalid input content type` | Använd `input_text`/`output_text` innehållstyper i stället för Chat `text` |
| `invalid input content type` (bild) | Bildinnehåll använder fortfarande `"type": "image_url"` | Ändra till `"type": "input_image"` |
| `Expected object, got string` på `image_url` | `image_url` är fortfarande ett kapslat objekt `{"url": "..."}` | Platta till till en enkel sträng: `"image_url": "https://..."` eller `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` för `max_output_tokens` | Minsta värdet är **16** på Azure OpenAI. Använd 50+ för tester och 1000+ i produktion. |
| `429 Too Many Requests` under strömning | Begränsad hastighet. Omslut strömningen i `try/except`, skicka fel-JSON till frontend och implementera exponentiell väntetid/försök igen. |
| `KeyError: 'innererror'` vid fel i innehållsfiltret | Strukturen för feltexten ändrades i Responses API | Chat Completions använde `error.body["innererror"]["content_filter_result"]`; Responses API använder `error.body["content_filters"][0]["content_filter_results"]` (plural, inuti en array). Skriv om all `innererror` åtkomst. |

---

## Migrationens risktabell

| Symptom | Troligt misstag | Åtgärd |
|---------|---------------|-----|
| Tomt `output_text` / avkortat svar | `max_output_tokens` för lågt för resonemangsmodeller | Ange `max_output_tokens=1000` eller högre — resonemangstoken räknas in i gränsen |
| `400 invalid_type: text.format` | Skickade `response_format` sträng i stället för `text.format` ordbok | Använd `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` på `/openai/v1/responses` | Felaktig `base_url` — suffixet `/openai/v1/` saknas | Se till att `base_url=f"{endpoint}/openai/v1/"` (har ett avslutande snedstreck) |
| `401 Unauthorized` efter övergången till `OpenAI()` | `api_key` inte angiven eller tokenprovidern skickas inte korrekt | För EntraID: `api_key=token_provider` (den anropbara funktionen). För API-nyckel: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modellen returnerar `deployment not found` | `model` parametern matchar inte Azure-distributionens namn | Använd `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — det här är distributionsnamnet, inte modellnamnet |
| `json.loads(resp.output_text)` ger upphov till `JSONDecodeError` | Schemat verkställs inte eller modellen har inte stöd för strikt JSON | Se till att `"strict": True` finns i schemat och kontrollera att modellen stöder strukturerad utdata |
| Strömningen ger inga `delta` händelser | Kontrollerar fel händelsetyp | Filtrera på `event.type == "response.output_text.delta"`, inte Chats `chat.completion.chunk` |
| `400` fel vid bildindata efter migreringen | Bildens innehållstyp har inte uppdaterats | Ändra `"type": "image_url"` → `"type": "input_image"` och platta till `"image_url": {"url": "..."}` → `"image_url": "..."` (enkel sträng) |
| Verktygsanrop loopar oändligt | Verktygsresultat saknas i uppföljningen `input` | När du har kört ett verktyg lägger du till ett `{"type": "function_call_output", "call_id": ..., "output": ...}` objekt i `input` i nästa begäran |
| `temperature` fel med GPT-5 eller o-seriemodeller | Uttryckligt `temperature` värde annat än 1 | Ta bort `temperature` eller ange `1` för GPT-5- och o-seriemodeller (o1, o3-mini, o3, o4-mini) |
| `top_p` fel med o-seriemodeller | `top_p` stöds inte | Ta bort `top_p` när du använder o-seriemodeller |
| `max_completion_tokens` känns inte igen | Azure-specifik parameter används | Ersätt `max_completion_tokens` med `max_output_tokens`. Ange 4096+ för o-seriemodeller (resonemangstoken räknas in i gränsen). |
| Tom/avkortad utdata från o-seriemodeller | `max_output_tokens` för lågt | O-serien använder resonemangstoken internt. Ange `max_output_tokens=4096` eller högre — inte 500–1000. |
| `400 integer_below_min_value` för `max_output_tokens` | Värde under 16 | Azure OpenAI kräver minst `max_output_tokens >= 16`. Använd 50+ för snabbtester och 1000+ i produktion. |
| `429 Too Many Requests` mitt under strömningen | Begränsad hastighet av Azure OpenAI | Strömmen avbryts tyst utan felhantering. Omslut alltid `async for event in await coroutine:` i `try/except` och skicka `{"error": str(e)}` till frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Fel klientorganisation eller inte inloggad | Skicka `tenant_id=os.getenv("AZURE_TENANT_ID")` uttryckligen. Kör `azd auth login --tenant <tenant-id>` lokalt. |
| `404 Not Found` med GitHub Models (`models.github.ai`) | GitHub Models stöder inte Responses API | Ta bort GitHub Models-kodvägen helt. Använd Azure OpenAI, OpenAI eller en kompatibel lokal slutpunkt (t.ex. Ollama med stöd för Responses). |
| MAF `OpenAIChatCompletionClient` använder fortfarande Chat Completions | Använder den äldre MAF-klienten i version 1.0.0+ | I MAF 1.0.0+ `OpenAIChatClient` använder Responses API som standard. Ersätt `OpenAIChatCompletionClient` med `OpenAIChatClient`. För versioner före 1.0.0 uppgraderar du till `agent-framework-openai>=1.0.0`. |
| LangChain-agenten returnerar tomt resultat eller misslyckas med verktygsanrop | `ChatOpenAI` använder inte Responses API | Lägg till `use_responses_api=True` i `ChatOpenAI(...)`. Ändra även `.content` → `.text` i svarsmeddelanden. |
| `KeyError: 'innererror'` i felhanteraren för innehållsfilter | Strukturen för feltexten ändrades i Responses API | Skriv om `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Omslutningen `innererror` är borta; information om innehållsfilter finns nu i en array på den översta nivån `content_filters` med `content_filter_results` (plural) inuti varje post. |
| Rått HTTP-anrop till `/openai/deployments/.../chat/completions` returnerar 404 | Gammal REST-slutpunkt för Chat Completions | Skriv om URL:en till `/openai/v1/responses`. Ändra begärandetexten: `messages` → `input`, lägg till `max_output_tokens` + `store: false`, ta bort `api-version` frågeparametern. Ändra svarsparsningen: `choices[0].message.content` → `output[0].content[0].text` (obs! `output_text` är en bekvämlighetsegenskap i SDK:t, inte en del av rå REST-JSON). |

---

## Fallgropar

1. Om du tidigare använde Chat Completions för konversationstillstånd ska du hantera tillståndet själv uttryckligen med Responses.
2. Föredra `max_output_tokens` framför den äldre `max_tokens`.
3. Vid migrering till `gpt-5`ska du se till att `temperature` inte anges eller anges som `1`.
4. Ersätt Chat `content[].type: "text"` med Responses `content[].type: "input_text"` för användar-/och systemindata.
5. För `text.format`anger du en korrekt ordbok (t.ex. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), inte en enkel sträng.
6. Parametern `seed` stöds inte i Responses; ta bort den från begäranden.
7. **Resonemang**: Ta bara med `reasoning` om den ursprungliga koden redan använde den. Lägg inte till `reasoning` i API-anrop som saknade den — många modeller utan resonemang stöder inte den här parametern.
8. **`max_output_tokens` storleksinställning**: För resonemangsmodeller (GPT-5-mini, GPT-5, o-serien)använder du `max_output_tokens=4096` eller högre — inte 50–1000. Modellen använder resonemangstoken internt innan den genererar synlig utdata; för låga gränser leder till avkortade eller tomma svar.
9. **O-serien `max_completion_tokens`**: Om den ursprungliga koden använde `max_completion_tokens` (Azure-specifikt för o-serien)ersätter du med `max_output_tokens`. Responses API godtar inte `max_completion_tokens`.
10. **O-serien `reasoning_effort`**: Om den ursprungliga koden använder `reasoning_effort` (låg/medel/hög)migrerar du till `reasoning={"effort": "<value>"}` i anropet till Responses API.
11. **Fördröjning vid strömning med o-serien**: O-seriemodeller utför internt resonemang innan de genererar utdata. Vid strömning kan du förvänta dig en längre fördröjning innan den första `response.output_text.delta` händelsen. Det är normalt — modellen resonerar, den har inte hängt sig.
9. **`_azure_ad_token_provider` finns inte längre**: `AsyncOpenAI` / `OpenAI` har inget `_azure_ad_token_provider` attribut. Tester eller kod som använder det här attributet misslyckas med `AttributeError`. Tokenprovidern skickas som `api_key` och kan inte inspekteras på klientobjektet.
10. **Ögonblicksbilder / golden-filer**: Om testsviten använder ögonblicksbildstestning måste **alla** ögonblicksbildsfiler som innehåller strömningsformer från Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, osv.) uppdateras till den nya Responses-formen. Det är lätt att missa och leder till misslyckade ögonblicksbildsassertioner.
11. **Sökväg för mock-monkeypatch**: Monkeypatch-målet ändras från `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (eller `Responses.create` för synkrona anrop). Om den gamla sökvägen används händer ingenting — mocken fångar inte upp anropet, och testerna anropar det riktiga API:t eller misslyckas.
12. **`input` inte `messages`**: Mockfunktioner måste läsa `kwargs.get("input")` inte `kwargs.get("messages")`. Responses API använder `input` för konversationshistorik.
13. **Namngivning av miljövariabler**: Azure Identity SDK använder `AZURE_CLIENT_ID` (inte `AZURE_OPENAI_CLIENT_ID`) för `ManagedIdentityCredential(client_id=...)`. Byt namn i tester, `.env` filer, appinställningar och Bicep-/infrastruktur.
14. **`max_output_tokens` minimivärdet är 16**: Azure OpenAI avvisar värden under 16 med `400 integer_below_min_value`. Använd `50` för snabbtester, `1000`+ i produktion. Den gamla `max_tokens` hade inget sådant minimivärde.
15. **`tenant_id` för `AzureDeveloperCliCredential`**: När Azure OpenAI-resursen finns i en annan klientorganisation **måste du** skicka `tenant_id` uttryckligen — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Utan det använder autentiseringsuppgiften i tysthet fel klientorganisation och returnerar `401`.
16. **Hastighetsbegränsningar visar sig på olika sätt vid strömning**: Med Chat Completions hindrade ett 429-fel vanligtvis strömmen från att starta. Vid strömning med Responses API kan ett 429-fel uppstå **mitt under strömningen** — den asynkrona iteratorn utlöser ett undantag. Omslut alltid strömningsloopen i `try/except` och skicka en felrad i JSON så att frontend kan hantera felet på ett smidigt sätt.
17. **Felhantering vid strömning är obligatorisk för webbappar**: Mönstret `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` är avgörande. Utan det avbryts SSE-/JSONL-strömmen tyst vid alla fel på serversidan, och frontend hänger sig.
18. **Verktygsdefinitioner måste använda ett platt format**: Responses API förväntar sig `{"type": "function", "name": ..., "parameters": ...}` — inte det kapslade formatet från Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Det här är det vanligaste migreringsfelet i kod som anropar funktioner.
19. **`pydantic_function_tool()` är inkompatibel**: Hjälpfunktionen `openai.pydantic_function_tool()` skapar fortfarande det gamla kapslade formatet. Använd den inte med `responses.create()`. Definiera verktygsscheman manuellt eller platta till utdata.
20. **Verktygsresultat använder `function_call_output`, inte `role: tool`**: Efter att ha kört ett verktyg lägger du till `{"type": "function_call_output", "call_id": ..., "output": ...}` — inte `{"role": "tool", "tool_call_id": ..., "content": ...}`För assistentens verktygsbegäran använder du `messages.extend(response.output)` — inte en manuell `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` kräver `required` + `additionalProperties: false`**: När du använder `strict: true` på ett verktyg måste varje egenskap anges i `required` matrisen och `additionalProperties` måste vara `false`. Om någon av dem saknas uppstår ett 400-fel.
22. **Funktionsanrops-ID:n har specifika prefix**: När du anger few-shot `function_call` objekt i `input`, måste `id` fältet börja med `fc_` och `call_id` fältet börja med `call_` (t.ex. `"id": "fc_example1", "call_id": "call_example1"`). Att använda det gamla Chat Completions- `call_` prefixet för `id` avvisas.
23. **GitHub Models stöder inte Responses API**: Om appen har en kodväg för GitHub Models (`base_url` som pekar på `models.github.ai` eller `models.inference.ai.azure.com`), ta bort den helt. Det finns ingen migreringsväg — byt till Azure OpenAI, OpenAI eller en kompatibel lokal slutpunkt.
24. **Felens struktur för innehållsfilter har ändrats**: Chat Completions-fel använde `error.body["innererror"]["content_filter_result"]` (singular)Responses API-fel använder `error.body["content_filters"][0]["content_filter_results"]` (plural, i en matris)Nyckeln `innererror` finns inte längre. Kod som använder `innererror` kommer att ge `KeyError` vid körning — detta är lätt att missa vid migreringen eftersom det bara märks när innehållsfiltret faktiskt aktiveras. Sök alltid efter `innererror` under migreringen.
25. **Råa HTTP-anrop kräver att URL och brödtext skrivs om**: Appar som anropar Azure OpenAI REST direkt (via `requests`, `httpx`, `aiohttp`) med `/openai/deployments/{name}/chat/completions?api-version=...` måste byta till `/openai/v1/responses`Begärandebrödtexten använder `input` i stället för `messages`kräver `max_output_tokens` och `store`och frågeparametern `api-version` Brödtexten i svaret finns i `output[0].content[0].text` — **inte** `output_text`, vilket är en bekvämlighetsegenskap i SDK:t som inte finns i rå JSON från REST.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->