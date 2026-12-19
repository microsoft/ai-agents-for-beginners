# Feilsøking, risikotabell og fallgruver

## Feilsøking av 400-feil

| Feil | Løsning |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Verktøydefinisjonen bruker det gamle nestede formatet fra Chat Completions | Flat ut fra `{"type": "function", "function": {"name": ...}}` til `{"type": "function", "name": ..., "parameters": ...}` — navn, beskrivelse og parametere skal ligge på øverste nivå |
| `unknown_parameter: input[N].tool_calls` | Verktøyresultater i flere omganger bruker det gamle formatet fra Chat Completions | Erstatt `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` med `response.output` elementer + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` verktøy mangler `required` matrise | Når `strict: true`må alle egenskaper være oppført i `required` og `additionalProperties: false` må være satt |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` verktøy mangler `additionalProperties: false` | Legg til `"additionalProperties": false` i parameterobjektet |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Eksempel med få eksempler function_call ID-en har feil prefiks | ID-er for funksjonskall må begynne med `fc_` (f.eks. `fc_example1`), ikke `call_` |
| `missing_required_parameter: text.format.name` | Legg til `"name"` nøkkelen i formatordboken (f.eks. `"name": "Output"`) |
| `invalid_type: text.format` | Sørg for at `text.format` er en ordbok med `type`, `name`, `strict`, `schema` nøkler — ikke en streng |
| `invalid input content type` | Bruk `input_text`/`output_text` innholdstyper i stedet for Chat `text` |
| `invalid input content type` (bilde) | Bildeinnhold bruker fortsatt `"type": "image_url"` | Endre til `"type": "input_image"` |
| `Expected object, got string` på `image_url` | `image_url` er fortsatt et nestet objekt `{"url": "..."}` | Flat ut til en enkel streng: `"image_url": "https://..."` eller `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` for `max_output_tokens` | Minimum er **16** på Azure OpenAI. Bruk 50+ for tester og 1000+ for produksjon. |
| `429 Too Many Requests` under strømming | Begrenset av hastighetsgrensen. Pakk strømmingen inn i `try/except`, send feil-JSON til grensesnittet og implementer gradvis ny prøving/på nytt. |
| `KeyError: 'innererror'` ved feil i innholdsfilteret | Strukturen til brødteksten ved feil i innholdsfilteret er endret i Responses API | Chat Completions brukte `error.body["innererror"]["content_filter_result"]`; Responses API bruker `error.body["content_filters"][0]["content_filter_results"]` (flertall, inni en matrise). Skriv om all `innererror` tilgang. |

---

## Risikotabell for migrering

| Symptom | Sannsynlig feil | Løsning |
|---------|---------------|-----|
| Tomt `output_text` / avkortet svar | `max_output_tokens` for lavt for resonneringsmodeller | Sett `max_output_tokens=1000` eller høyere — resonneringstokener teller med i grensen |
| `400 invalid_type: text.format` | Sendte inn `response_format` streng i stedet for `text.format` ordbok | Bruk `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` på `/openai/v1/responses` | Feil `base_url` — mangler `/openai/v1/` suffiks | Sørg for at `base_url=f"{endpoint}/openai/v1/"` (med avsluttende skråstrek) |
| `401 Unauthorized` etter bytte til `OpenAI()` | `api_key` ikke satt, eller tokenleverandøren er ikke sendt inn riktig | For EntraID: `api_key=token_provider` (det kallbare objektet). For API-nøkkel: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modellen returnerer `deployment not found` | `model` param samsvarer ikke med Azure-distribusjonsnavnet ditt | Bruk `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — dette er distribusjonsnavnet, ikke modellnavnet |
| `json.loads(resp.output_text)` utløser `JSONDecodeError` | Skjemaet håndheves ikke, eller modellen støtter ikke strict JSON | Sørg for at `"strict": True` er i skjemaet, og bekreft at modellen støtter strukturert utdata |
| Strømming gir ingen `delta` hendelser | Kontrollerer feil hendelsestype | Filtrer på `event.type == "response.output_text.delta"`, ikke Chat sin `chat.completion.chunk` |
| `400` feil ved bildeboks etter migrering | Bildets innholdstype er ikke oppdatert | Endre `"type": "image_url"` → `"type": "input_image"` og flat ut `"image_url": {"url": "..."}` → `"image_url": "..."` (enkel streng) |
| Verktøykall går i uendelig løkke | Mangler verktøyresultat i oppfølgingsforespørselen `input` | Etter at du har kjørt et verktøy, legger du til et `{"type": "function_call_output", "call_id": ..., "output": ...}` element i `input` i neste forespørsel |
| `temperature` feil med GPT-5 eller o-serien | Eksplisitt `temperature` verdi ulik 1 | Fjern `temperature` eller sett til `1` for GPT-5- og o-seriemodeller (o1, o3-mini, o3, o4-mini) |
| `top_p` feil med o-serien | `top_p` støttes ikke | Fjern `top_p` ved bruk av o-seriemodeller |
| `max_completion_tokens` gjenkjennes ikke | Bruker Azure-spesifikk parameter | Erstatt `max_completion_tokens` med `max_output_tokens`. Sett til 4096+ for o-serien (resonneringstokener teller med i grensen). |
| Tomt/avkortet utdata fra o-serien | `max_output_tokens` for lavt | O-serien bruker resonneringstokener internt. Sett `max_output_tokens=4096` eller høyere — ikke 500–1000. |
| `400 integer_below_min_value` for `max_output_tokens` | Verdi under 16 | Azure OpenAI håndhever `max_output_tokens >= 16`. Bruk 50+ for røykprøver, 1000+ for produksjon. |
| `429 Too Many Requests` midt i strømmingen | Azure OpenAI har begrenset hastigheten | Strømmen avbrytes i stillhet uten feilhåndtering. Pakk alltid `async for event in await coroutine:` inn i `try/except` og send `{"error": str(e)}` til grensesnittet. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Feil tenant eller ikke logget inn | Send `tenant_id=os.getenv("AZURE_TENANT_ID")` eksplisitt. Kjør `azd auth login --tenant <tenant-id>` lokalt. |
| `404 Not Found` bruker GitHub Models (`models.github.ai`) | GitHub Models støtter ikke Responses API | Fjern hele kodebanen for GitHub Models. Bruk Azure OpenAI, OpenAI eller et kompatibelt lokalt endepunkt (f.eks. Ollama med støtte for Responses). |
| MAF `OpenAIChatCompletionClient` bruker fortsatt Chat Completions | Bruker eldre MAF-klient i versjon 1.0.0+ | I MAF 1.0.0+ `OpenAIChatClient` bruker Responses API som standard. Erstatt `OpenAIChatCompletionClient` med `OpenAIChatClient`. For versjoner før 1.0.0 oppgraderer du til `agent-framework-openai>=1.0.0`. |
| LangChain-agenten returnerer tomt resultat eller feiler med verktøykall | `ChatOpenAI` bruker ikke Responses API | Legg til `use_responses_api=True` i `ChatOpenAI(...)`. Endre også `.content` → `.text` på svarmeldinger. |
| `KeyError: 'innererror'` i feilhåndtereren for innholdsfilterfeil | Strukturen til feilbrødteksten er endret i Responses API | Skriv om `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` innpakningen er borte; detaljer om innholdsfilteret ligger nå i en toppnivå- `content_filters` matrise med `content_filter_results` (flertall) inni hver oppføring. |
| Rått HTTP-kall til `/openai/deployments/.../chat/completions` returnerer 404 | Gammelt REST-endepunkt for Chat Completions | Skriv om URL-en til `/openai/v1/responses`. Endre forespørselsteksten: `messages` → `input`, legg til `max_output_tokens` + `store: false`, fjern `api-version` spørringsparameteren. Endre tolkningen av svaret: `choices[0].message.content` → `output[0].content[0].text` (merk: `output_text` er en praktisk egenskap i SDK-et, ikke i rå JSON fra REST). |

---

## Fallgruver

1. Hvis du tidligere brukte Chat Completions for samtaletilstand, må du håndtere tilstanden selv eksplisitt med Responses.
2. Foretrekk `max_output_tokens` framfor eldre `max_tokens`.
3. Når du migrerer til `gpt-5`, må du sørge for at `temperature` ikke er angitt eller er satt til `1`.
4. Erstatt Chat `content[].type: "text"` med Responses `content[].type: "input_text"` for bruker-/og systeminndata.
5. For `text.format`oppgir du en ordentlig ordbok (f.eks. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), ikke en enkel streng.
6. Parameteren `seed` støttes ikke i Responses; fjern den fra forespørslene.
7. **Resonnering**: Ta bare med `reasoning` hvis den opprinnelige koden allerede brukte den. Ikke legg til `reasoning` i API-kall som ikke hadde den — mange modeller uten resonnering støtter ikke denne parameteren.
8. **`max_output_tokens` størrelsesbegrensning**: For resonneringsmodeller (GPT-5-mini, GPT-5, o-serien)bruk `max_output_tokens=4096` eller høyere — ikke 50–1000. Modellen bruker resonneringstokener internt før den genererer synlig utdata; for lave grenser fører til avkortede eller tomme svar.
9. **O-serien `max_completion_tokens`**: Hvis den opprinnelige koden brukte `max_completion_tokens` (Azure-spesifikk for o-serien), erstatt med `max_output_tokens`. Responses API godtar ikke `max_completion_tokens`.
10. **O-serien `reasoning_effort`**: Hvis den opprinnelige koden bruker `reasoning_effort` (lav/middels/høy), overfører du den til `reasoning={"effort": "<value>"}` i Responses API-kallet.
11. **Forsinkelse ved strømming av o-serien**: O-seriemodeller utfører intern resonnering før de genererer utdata. Ved strømming må du regne med lengre forsinkelse før den første `response.output_text.delta` hendelsen. Dette er normalt — modellen resonnerer, den har ikke hengt seg opp.
9. **`_azure_ad_token_provider` er borte**: `AsyncOpenAI` / `OpenAI` har ingen `_azure_ad_token_provider` attributt. Tester eller kode som bruker dette attributtet, vil feile med `AttributeError`. Tokenleverandøren sendes inn som `api_key` og kan ikke inspiseres på klientobjektet.
10. **Øyeblikksbilder / golden-filer**: Hvis testpakken bruker øyeblikksbildetesting, **alle** øyeblikksbildefiler som inneholder strømmeformer fra Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, osv.) må oppdateres til den nye Responses-formen. Dette er lett å overse og fører til feil i øyeblikksbildepåstander.
11. **Monkeypatch-bane for mock**: Monkeypatch-målet endres fra `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (eller `Responses.create` for synkron). Bruk av den gamle banen gjør ingenting i stillhet — mocken fanger ikke opp kallet, og testene treffer det virkelige API-et eller feiler.
12. **`input` ikke `messages`**: Mock-funksjoner må lese `kwargs.get("input")` ikke `kwargs.get("messages")`. Responses API bruker `input` for samtalehistorikk.
13. **Navngiving av miljøvariabler**: Azure Identity SDK bruker `AZURE_CLIENT_ID` (ikke `AZURE_OPENAI_CLIENT_ID`) for `ManagedIdentityCredential(client_id=...)`. Gi variablene nytt navn i tester, `.env` filer, appinnstillinger og Bicep/infrastruktur.
14. **`max_output_tokens` minimum er 16**: Azure OpenAI avviser verdier under 16 med `400 integer_below_min_value`. Bruk `50` for røykprøver, `1000`+ for produksjon. Den gamle `max_tokens` hadde ingen slik minimumsgrense.
15. **`tenant_id` for `AzureDeveloperCliCredential`**: Når Azure OpenAI-ressursen er i en annen tenant, **må du** sende inn `tenant_id` eksplisitt — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Uten dette bruker legitimasjonen feil tenant i stillhet og returnerer `401`.
16. **Hastighetsbegrensninger håndteres annerledes under strømming**: Med Chat Completions hindret en 429 vanligvis strømmingen i å starte. Med Responses API-strømming kan en 429 oppstå **midt i strømmingen** — den asynkrone iteratoren utløser et unntak. Pakk alltid strømmeløkken inn i `try/except` og send en feil-JSON-linje, slik at grensesnittet kan håndtere feilen på en god måte.
17. **Feilhåndtering av strømming er obligatorisk for nettapper**: Mønsteret `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` er avgjørende. Uten det dør SSE-//JSONL-strømmen i stillhet ved enhver feil på serversiden, og grensesnittet blir hengende.
18. **Verktøydefinisjoner må bruke flatt format**: Responses API forventer `{"type": "function", "name": ..., "parameters": ...}` — ikke den nestede formen fra Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Dette er den vanligste migreringsfeilen i kode som bruker funksjonskall.
19. **`pydantic_function_tool()` er inkompatibel**: Hjelpefunksjonen `openai.pydantic_function_tool()` genererer fortsatt det gamle nestede formatet. Ikke bruk den med `responses.create()`. Definer verktøyskjemaene manuelt eller flat ut resultatet.
20. **Verktøyresultater bruker `function_call_output`, ikke `role: tool`**: Etter at et verktøy er kjørt, legg til `{"type": "function_call_output", "call_id": ..., "output": ...}` — ikke `{"role": "tool", "tool_call_id": ..., "content": ...}`. For assistentens verktøyforespørsel bruker du `messages.extend(response.output)` — ikke en manuell `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` krever `required` + `additionalProperties: false`**: Når du bruker `strict: true` for et verktøy må hver egenskap være oppført i `required` matrisen og `additionalProperties` må være `false`. Hvis én av dem mangler, oppstår en 400-feil.
22. **ID-er for funksjonskall har bestemte prefikser**: Når du oppgir few-shot `function_call` elementer i `input`feltet `id` må begynne med `fc_` og feltet `call_id` må begynne med `call_` (f.eks., `"id": "fc_example1", "call_id": "call_example1"`). Bruk av det gamle Chat Completions `call_` prefikset for `id` avvises.
23. **GitHub Models støtter ikke Responses API**: Hvis appen har en kodebane for GitHub Models (`base_url` som peker på `models.github.ai` eller `models.inference.ai.azure.com`), fjern den helt. Det finnes ingen migreringsbane — bytt til Azure OpenAI, OpenAI eller et kompatibelt lokalt endepunkt.
24. **Strukturen til innholdsfilterets feilsvar har endret seg**: Feil fra Chat Completions brukte `error.body["innererror"]["content_filter_result"]` (entallsformen). Feil fra Responses API bruker `error.body["content_filters"][0]["content_filter_results"]` (flertallsformen, inne i en matrise). Nøkkelen `innererror` finnes ikke lenger. Kode som åpner direkte `innererror` vil utløse `KeyError` under kjøring — dette er lett å overse under migreringen, siden det bare viser seg når innholdsfilteret faktisk utløses. Søk alltid etter `innererror` under migreringen.
25. **Direkte HTTP-kall krever omskriving av URL og body**: Apper som kaller Azure OpenAI REST direkte (via `requests`, `httpx`, `aiohttp`) med `/openai/deployments/{name}/chat/completions?api-version=...` må bytte til `/openai/v1/responses`. Forespørselskroppen bruker `input` i stedet for `messages`, krever `max_output_tokens` og `store`, og `api-version` spørringsparameteren er fjernet. Svarteksten i body finnes på `output[0].content[0].text` — **ikke** `output_text`, som er en bekvemmelighetsegenskap i SDK-et som ikke finnes i rå REST-JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->