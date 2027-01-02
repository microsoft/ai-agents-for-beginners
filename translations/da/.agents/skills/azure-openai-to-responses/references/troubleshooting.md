# Fejlfinding, risikotabel og faldgruber

## Fejlfinding af 400-fejl

| Fejl | Løsning |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Værktøjsdefinition bruger det gamle indlejrede Chat Completions-format | Fladgør fra `{"type": "function", "function": {"name": ...}}` til `{"type": "function", "name": ..., "parameters": ...}` — name, description og parameters skal ligge på øverste niveau |
| `unknown_parameter: input[N].tool_calls` | Resultater fra værktøjer i flere runder bruger det gamle Chat Completions-format | Erstat `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` med `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` mangler `required` array | Når `strict: true`skal alle properties være angivet i `required` og `additionalProperties: false` skal være sat |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` mangler `additionalProperties: false` | Tilføj `"additionalProperties": false` til parameters-objektet |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID har forkert præfiks | Funktionskalds-ID'er skal begynde med `fc_` (f.eks. `fc_example1`), ikke `call_` |
| `missing_required_parameter: text.format.name` | Tilføj `"name"` nøglen til format-dict'en (f.eks. `"name": "Output"`) |
| `invalid_type: text.format` | Sørg for, at `text.format` er en dict med `type`, `name`, `strict`, `schema` nøgler — ikke en streng |
| `invalid input content type` | Brug `input_text`/`output_text` indholdstyper i stedet for Chat `text` |
| `invalid input content type` (image) | Billedindhold bruger stadig `"type": "image_url"` | Skift til `"type": "input_image"` |
| `Expected object, got string` på `image_url` | `image_url` er stadig et indlejret objekt `{"url": "..."}` | Fladgør til en almindelig streng: `"image_url": "https://..."` eller `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` for `max_output_tokens` | Minimum er **16** på Azure OpenAI. Brug 50+ til tests og 1000+ til produktion. |
| `429 Too Many Requests` under streaming | Begrænset af hastighedsgrænse. Pak streaming ind i `try/except`, send fejl-JSON til frontend, og implementer backoff/retry. |
| `KeyError: 'innererror'` ved fejl i indholdsfilter | Strukturen af fejlindholdet for indholdsfilter er ændret i Responses API | Chat Completions brugte `error.body["innererror"]["content_filter_result"]`; Responses API bruger `error.body["content_filters"][0]["content_filter_results"]` (flertal, inde i et array). Omskriv al `innererror` adgang. |

---

## Migrationens risikotabel

| Symptom | Sandsynlig fejl | Løsning |
|---------|---------------|-----|
| Tomt `output_text` / afkortet svar | `max_output_tokens` for lavt til reasoning-modeller | Sæt `max_output_tokens=1000` eller højere — reasoning-tokens tæller med i grænsen |
| `400 invalid_type: text.format` | Videregav `response_format` streng i stedet for `text.format` dict | Brug `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` på `/openai/v1/responses` | Forkert `base_url` — manglende `/openai/v1/` suffiks | Sørg for `base_url=f"{endpoint}/openai/v1/"` (med afsluttende skråstreg) |
| `401 Unauthorized` efter skift til `OpenAI()` | `api_key` ikke sat, eller token-provider er ikke videregivet korrekt | For EntraID: `api_key=token_provider` (den callable). For API-nøgle: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modellen returnerer `deployment not found` | `model` param matcher ikke dit Azure-implementeringsnavn | Brug `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — dette er implementeringsnavnet, ikke modelnavnet |
| `json.loads(resp.output_text)` rejser `JSONDecodeError` | Schema håndhæves ikke, eller modellen understøtter ikke strict JSON | Sørg for `"strict": True` i schemaet, og kontrollér, at modellen understøtter struktureret output |
| Streaming udsender ingen `delta` hændelser | Kontrollerer forkert hændelsestype | Filtrér på `event.type == "response.output_text.delta"`, ikke Chat's `chat.completion.chunk` |
| `400` fejl ved billedinput efter migrering | Billedindholdstypen er ikke opdateret | Skift `"type": "image_url"` → `"type": "input_image"` og fladgør `"image_url": {"url": "..."}` → `"image_url": "..."` (almindelig streng) |
| Værktøjskald kører i en uendelig løkke | Manglende værktøjsresultat i opfølgende kald `input` | Når du har kørt et værktøj, skal du tilføje et `{"type": "function_call_output", "call_id": ..., "output": ...}` item til `input` i den næste anmodning |
| `temperature` fejl med GPT-5 eller o-series | Eksplicit `temperature` værdi forskellig fra 1 | Fjern `temperature` eller sæt til `1` for GPT-5- og o-series-modeller (o1, o3-mini, o3, o4-mini) |
| `top_p` fejl med o-series | `top_p` understøttes ikke | Fjern `top_p` ved brug af o-series-modeller |
| `max_completion_tokens` genkendes ikke | Bruger Azure-specifik parameter | Erstat `max_completion_tokens` med `max_output_tokens`. Sæt til 4096+ for o-series (reasoning-tokens tæller med i grænsen). |
| Tomt/afkortet output fra o-series | `max_output_tokens` for lavt | O-series bruger reasoning-tokens internt. Sæt `max_output_tokens=4096` eller højere — ikke 500–1000. |
| `400 integer_below_min_value` for `max_output_tokens` | Værdi under 16 | Azure OpenAI håndhæver `max_output_tokens >= 16`. Brug 50+ til smoke-tests og 1000+ til produktion. |
| `429 Too Many Requests` midt i strømmen | Begrænset af Azure OpenAIs hastighedsgrænse | Streamen afbrydes lydløst uden fejlhåndtering. Pak altid `async for event in await coroutine:` ind i `try/except` og send `{"error": str(e)}` til frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Forkert tenant eller ikke logget ind | Videregiv `tenant_id=os.getenv("AZURE_TENANT_ID")` eksplicit. Kør `azd auth login --tenant <tenant-id>` lokalt. |
| `404 Not Found` bruger GitHub Models (`models.github.ai`) | GitHub Models understøtter ikke Responses API | Fjern hele kodevejen for GitHub Models. Brug Azure OpenAI, OpenAI eller et kompatibelt lokalt endpoint (f.eks. Ollama med understøttelse af Responses). |
| MAF `OpenAIChatCompletionClient` bruger stadig Chat Completions | Bruger den ældre MAF-klient i 1.0.0+ | I MAF 1.0.0+ `OpenAIChatClient` bruger Responses API som standard. Erstat `OpenAIChatCompletionClient` med `OpenAIChatClient`. For versioner før 1.0.0 skal du opgradere til `agent-framework-openai>=1.0.0`. |
| LangChain-agent returnerer tomt resultat eller fejler med værktøjskald | `ChatOpenAI` bruger ikke Responses API | Tilføj `use_responses_api=True` til `ChatOpenAI(...)`. Skift også `.content` → `.text` på response-meddelelser. |
| `KeyError: 'innererror'` i fejlhåndteringen for indholdsfilter | Strukturen af fejlindholdet er ændret i Responses API | Omskriv `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Den `innererror` wrapper er væk; oplysninger om indholdsfilter findes nu i et topniveau- `content_filters` array med `content_filter_results` (flertal) i hvert element. |
| Råt HTTP-kald til `/openai/deployments/.../chat/completions` returnerer 404 | Gammelt REST-endpoint for Chat Completions | Omskriv URL'en til `/openai/v1/responses`. Skift anmodningens body: `messages` → `input`, tilføj `max_output_tokens` + `store: false`, fjern `api-version` forespørgselsparameter. Skift parsing af svaret: `choices[0].message.content` → `output[0].content[0].text` (bemærk: `output_text` er en praktisk SDK-egenskab, ikke en del af den rå REST-JSON). |

---

## Faldgruber

1. Hvis du tidligere brugte Chat Completions til samtaletilstand, skal du selv administrere tilstanden eksplicit med Responses.
2. Foretræk `max_output_tokens` frem for den ældre `max_tokens`.
3. Ved migrering til `gpt-5`skal du sikre, at `temperature` ikke er angivet eller er sat til `1`.
4. Erstat Chat `content[].type: "text"` med Responses `content[].type: "input_text"` for bruger-/og systeminput.
5. For `text.format`skal du angive en korrekt dict (f.eks. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), ikke en almindelig streng.
6. Parameteren `seed` understøttes ikke i Responses; fjern den fra anmodningerne.
7. **Reasoning**: Medtag kun `reasoning` hvis den oprindelige kode allerede brugte den. Tilføj ikke `reasoning` til API-kald, der ikke havde den — mange modeller uden reasoning understøtter ikke denne parameter.
8. **`max_output_tokens` størrelsesangivelse**: For reasoning-modeller (GPT-5-mini, GPT-5, o-series)skal du bruge `max_output_tokens=4096` eller højere — ikke 50–1000. Modellen bruger reasoning-tokens internt, før den genererer synligt output; for lave grænser fører til afkortede eller tomme svar.
9. **O-series `max_completion_tokens`**: Hvis den oprindelige kode brugte `max_completion_tokens` (Azure-specifik for o-series)skal du erstatte med `max_output_tokens`. Responses API accepterer ikke `max_completion_tokens`.
10. **O-series `reasoning_effort`**: Hvis den oprindelige kode bruger `reasoning_effort` (low/medium/high)skal du overføre det til `reasoning={"effort": "<value>"}` i Responses API-kaldet.
11. **Forsinkelse ved O-series-streaming**: O-series-modeller udfører intern reasoning, før de genererer output. Ved streaming kan du forvente længere forsinkelse før den første `response.output_text.delta` hændelse. Det er normalt — modellen ræsonnerer, den er ikke gået i stå.
9. **`_azure_ad_token_provider` er væk**: `AsyncOpenAI` / `OpenAI` har ingen `_azure_ad_token_provider` attribut. Tests eller kode, der tilgår denne attribut, vil fejle med `AttributeError`. Token-provideren videregives som `api_key` og kan ikke inspiceres på klientobjektet.
10. **Snapshot- / golden-filer**: Hvis testsuiten bruger snapshot-test, **skal alle** snapshot-filer, der indeholder streaming-former fra Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, osv.) opdateres til den nye Responses-form. Det er let at overse og medfører fejl i snapshot-assertions.
11. **Sti til mock-monkeypatch**: Monkeypatch-målet ændres fra `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (eller `Responses.create` for sync). Hvis den gamle sti bruges, sker der intet uden varsel — mocken opfanger ikke kaldet, og tests rammer det rigtige API eller fejler.
12. **`input` ikke `messages`**: Mock-funktioner skal læse `kwargs.get("input")` ikke `kwargs.get("messages")`. Responses API bruger `input` til samtalehistorik.
13. **Navngivning af miljøvariabler**: Azure Identity SDK bruger `AZURE_CLIENT_ID` (ikke `AZURE_OPENAI_CLIENT_ID`) til `ManagedIdentityCredential(client_id=...)`. Omdøb i tests, `.env` filer, appindstillinger og Bicep/infrastruktur.
14. **`max_output_tokens` minimum er 16**: Azure OpenAI afviser værdier under 16 med `400 integer_below_min_value`. Brug `50` til smoke-tests, `1000`+ til produktion. Den gamle `max_tokens` havde ikke en sådan minimumsgrænse.
15. **`tenant_id` for `AzureDeveloperCliCredential`**: Når Azure OpenAI-ressourcen er i en anden tenant, **skal du** videregive `tenant_id` eksplicit — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Uden dette bruger legitimationsoplysningerne lydløst den forkerte tenant og returnerer `401`.
16. **Hastighedsbegrænsninger håndteres anderledes ved streaming**: Med Chat Completions forhindrede en 429 typisk streamen i at starte. Ved streaming med Responses API kan en 429 opstå **midt i strømmen** — den asynkrone iterator udløser en undtagelse. Pak altid streamingløkken ind i `try/except` og send en fejl-JSON-linje, så frontend kan håndtere det på en ordentlig måde.
17. **Fejlhåndtering af streaming er obligatorisk for webapps**: Mønstret `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` er afgørende. Uden det dør SSE-/JSONL-streamen lydløst ved enhver fejl på serversiden, og frontend hænger.
18. **Værktøjsdefinitioner skal bruge fladt format**: Responses API forventer `{"type": "function", "name": ..., "parameters": ...}` — ikke den indlejrede Chat Completions- `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Dette er den mest almindelige migreringsfejl i kode, der kalder funktioner.
19. **`pydantic_function_tool()` er inkompatibel**: Hjælpefunktionen `openai.pydantic_function_tool()` genererer stadig det gamle indlejrede format. Brug den ikke sammen med `responses.create()`. Definér værktøjsskemaer manuelt, eller fladgør outputtet.
20. **Værktøjsresultater bruger `function_call_output`, ikke `role: tool`**: Efter udførelse af et værktøj skal du tilføje `{"type": "function_call_output", "call_id": ..., "output": ...}` — ikke `{"role": "tool", "tool_call_id": ..., "content": ...}`. Til assistentens værktøjsanmodning skal du bruge `messages.extend(response.output)` — ikke en manuel `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` kræver `required` + `additionalProperties: false`**: Når du bruger `strict: true` på et værktøj skal alle egenskaber være angivet i `required` arrayet og `additionalProperties` skal være `false`. Hvis en af dem mangler, opstår der en 400-fejl.
22. **Funktionskalds-id'er har bestemte præfikser**: Når du angiver few-shot `function_call` eksempler i `input`, skal `id` feltet begynde med `fc_` og `call_id` feltet begynde med `call_` (f.eks. `"id": "fc_example1", "call_id": "call_example1"`). Brug af det gamle Chat Completions- `call_` præfiks til `id` afvises.
23. **GitHub Models understøtter ikke Responses API**: Hvis appen har en GitHub Models-kodesti (`base_url` der peger på `models.github.ai` eller `models.inference.ai.azure.com`), skal du fjerne den helt. Der er ingen migreringssti — skift til Azure OpenAI, OpenAI eller et kompatibelt lokalt endpoint.
24. **Strukturen af indholdsfiltres fejlbody er ændret**: Chat Completions-fejl brugte `error.body["innererror"]["content_filter_result"]` (ental). Responses API-fejl bruger `error.body["content_filters"][0]["content_filter_results"]` (flertal, inde i et array). Nøglen `innererror` findes ikke længere. Kode, der tilgår direkte `innererror` vil udløse `KeyError` ved kørsel — dette er let at overse ved migreringen, da det kun viser sig, når indholdsfiltret faktisk udløses. Søg altid efter `innererror` under migreringen.
25. **Direkte HTTP-kald kræver omskrivning af URL + body**: Apps, der kalder Azure OpenAI REST direkte (via `requests`, `httpx`, `aiohttp`) med `/openai/deployments/{name}/chat/completions?api-version=...` skal skifte til `/openai/v1/responses`. Anmodningens body bruger `input` i stedet for `messages`, kræver `max_output_tokens` og `store`, og `api-version` query-parametret fjernes. Svarets body-tekst findes på `output[0].content[0].text` — **ikke** `output_text`, som er en praktisk SDK-egenskab, der ikke findes i den rå REST-JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->