# Gedimų šalinimas, rizikų lentelė ir dažnos klaidos

## 400 klaidų šalinimas

| Klaida | Sprendimas |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Įrankio apibrėžtyje naudojamas senasis įdėtinis Chat Completions formatas | Išskleiskite iš `{"type": "function", "function": {"name": ...}}` į `{"type": "function", "name": ..., "parameters": ...}` — pavadinimas, aprašas ir parametrai turi būti aukščiausiame lygyje |
| `unknown_parameter: input[N].tool_calls` | Kelių ėjimų įrankio rezultatuose naudojamas senasis Chat Completions formatas | Pakeiskite `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` į `response.output` items ir `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` trūksta tool `required` masyvo | Kai `strict: true`, visos ypatybės turi būti išvardytos `required` ir `additionalProperties: false` turi būti nustatyta |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` trūksta tool `additionalProperties: false` | Pridėkite `"additionalProperties": false` prie parametrų objekto |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Kelių pavyzdžių function_call ID turi netinkamą prefiksą | Funkcijos iškvietimo ID turi prasidėti `fc_` (pvz., `fc_example1`), o ne `call_` |
| `missing_required_parameter: text.format.name` | Pridėkite `"name"` raktą į formato žodyną (pvz., `"name": "Output"`) |
| `invalid_type: text.format` | Įsitikinkite, kad `text.format` yra žodynas su `type`, `name`, `strict`, `schema` raktais, o ne eilutė |
| `invalid input content type` | Naudokite `input_text`/`output_text` turinio tipus, o ne Chat tipus `text` |
| `invalid input content type` (vaizdo) | Vaizdo turinyje vis dar naudojama `"type": "image_url"` | Pakeiskite į `"type": "input_image"` |
| `Expected object, got string` lauke `image_url` | `image_url` vis dar yra įdėtasis objektas `{"url": "..."}` | Išskleiskite į paprastą eilutę: `"image_url": "https://..."` arba `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` skirta `max_output_tokens` | Mažiausia reikšmė yra **16** Azure OpenAI. Testams naudokite 50+, o gamybinėje aplinkoje – 1000+. |
| `429 Too Many Requests` srautinio perdavimo metu | Taikomas dažnio ribojimas. Apgaubkite srautinį perdavimą `try/except`, perduokite klaidos JSON sąsajai ir įgyvendinkite laukimo intervalų didinimą/bandant dar kartą. |
| `KeyError: 'innererror'` įvykus turinio filtro klaidai | Responses API pasikeitė turinio filtro klaidos atsakymo struktūra | Chat Completions naudojo `error.body["innererror"]["content_filter_result"]`; Responses API naudoja `error.body["content_filters"][0]["content_filter_results"]` (daugiskaitos formą, masyve). Perrašykite visus `innererror` prieigos būdus. |

---

## Perėjimo rizikų lentelė

| Požymis | Tikėtina klaida | Sprendimas |
|---------|---------------|-----|
| Tuščias `output_text` / sutrumpintas atsakymas | `max_output_tokens` per maža reikšmė mąstymo modeliams | Nustatykite `max_output_tokens=1000` arba didesnę reikšmę — mąstymo žetonai įskaičiuojami į limitą |
| `400 invalid_type: text.format` | Perduota `response_format` eilutė, o ne `text.format` žodynas | Naudokite `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` lauke `/openai/v1/responses` | Netinkamas `base_url` — trūksta galūnės `/openai/v1/` priesagos | Įsitikinkite, kad `base_url=f"{endpoint}/openai/v1/"` (su galiniu pasviruoju brūkšniu) |
| `401 Unauthorized` perjungus į `OpenAI()` | `api_key` nenustatytas arba netinkamai perduotas žetonų teikėjas | Naudojant EntraID: `api_key=token_provider` (iškviečiamą objektą). Naudojant API raktą: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modelis grąžina `deployment not found` | `model` parametras neatitinka Azure diegimo pavadinimo | Naudokite `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — tai diegimo, o ne modelio pavadinimas |
| `json.loads(resp.output_text)` sukelia klaidą `JSONDecodeError` | Schema nepriverstinai taikoma arba modelis nepalaiko griežto JSON formato | Įsitikinkite, kad schemoje yra `"strict": True` , ir patikrinkite, ar modelis palaiko struktūrizuotą išvestį |
| Srautinis perdavimas nepateikia `delta` įvykių | Tikrinamas netinkamas įvykio tipas | Filtruokite pagal `event.type == "response.output_text.delta"`, o ne Chat įvykį `chat.completion.chunk` |
| `400` įvesties vaizdo klaida po perėjimo | Vaizdo turinio tipas neatnaujintas | Pakeiskite `"type": "image_url"` → `"type": "input_image"` ir išskleiskite `"image_url": {"url": "..."}` → `"image_url": "..."` (į paprastą eilutę) |
| Įrankių iškvietimai vyksta be galo | Tolesniame užklausoje trūksta įrankio rezultato `input` | Įvykdę įrankį, pridėkite `{"type": "function_call_output", "call_id": ..., "output": ...}` elementą prie `input` kitos užklausos |
| `temperature` klaida naudojant GPT-5 arba o serijos modelius | Aiškiai nurodyta `temperature` reikšmė, kuri nėra 1 | Pašalinkite `temperature` arba nustatykite į `1` GPT-5 ir o serijos modeliams (o1, o3-mini, o3, o4-mini) |
| `top_p` klaida naudojant o serijos modelius | `top_p` nepalaikomas | Pašalinkite `top_p` naudodami o serijos modelius |
| `max_completion_tokens` neatpažįstamas | Naudojamas Azure specifinis parametras | Pakeiskite `max_completion_tokens` į `max_output_tokens`. O serijos modeliams nustatykite 4096 ar didesnę reikšmę (mąstymo žetonai įskaičiuojami į limitą). |
| Tuščia/sutrumpinta o serijos modelių išvestis | `max_output_tokens` per maža reikšmė | O serijos modeliai viduje naudoja mąstymo žetonus. Nustatykite `max_output_tokens=4096` arba didesnę reikšmę, ne 500–1000. |
| `400 integer_below_min_value` parametrui `max_output_tokens` | Reikšmė mažesnė nei 16 | Azure OpenAI taiko `max_output_tokens >= 16`. Bandomiesiems testams naudokite 50+, o gamybinėje aplinkoje – 1000+. |
| `429 Too Many Requests` srauto viduryje | Azure OpenAI taiko dažnio ribojimą | Srautas nutrūksta tyliai, jei neapdorojamos klaidos. Visada apgaubkite `async for event in await coroutine:` į `try/except` ir perduokite `{"error": str(e)}` sąsajai. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Netinkamas nuomotojas arba neprisijungta | Aiškiai perduokite `tenant_id=os.getenv("AZURE_TENANT_ID")` . Paleiskite `azd auth login --tenant <tenant-id>` vietoje. |
| `404 Not Found` naudojant GitHub Models (`models.github.ai`) | GitHub Models nepalaiko Responses API | Visiškai pašalinkite GitHub Models kodo kelią. Naudokite Azure OpenAI, OpenAI arba suderinamą vietinį galinį tašką (pvz., Ollama su Responses palaikymu). |
| MAF `OpenAIChatCompletionClient` vis dar naudoja Chat Completions | Naudojamas senasis MAF klientas 1.0.0+ versijoje | MAF 1.0.0+ versijoje `OpenAIChatClient` pagal numatytuosius nustatymus naudoja Responses API. Pakeiskite `OpenAIChatCompletionClient` į `OpenAIChatClient`. Jei naudojate ankstesnę nei 1.0.0 versiją, atnaujinkite į `agent-framework-openai>=1.0.0`. |
| LangChain agentas grąžina tuščią atsakymą arba nesėkmingai apdoroja įrankių iškvietimus | `ChatOpenAI` nenaudoja Responses API | Pridėkite `use_responses_api=True` prie `ChatOpenAI(...)`. Taip pat pakeiskite `.content` → `.text` atsakymų pranešimuose. |
| `KeyError: 'innererror'` turinio filtro klaidų apdorojimo funkcijoje | Responses API pasikeitė klaidos atsakymo struktūra | Perrašykite `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Nebėra `innererror` apvalkalo; turinio filtro informacija dabar pateikiama aukščiausio lygio `content_filters` masyve su `content_filter_results` (daugiskaitos forma) kiekviename įraše. |
| Neapdorotas HTTP iškvietimas į `/openai/deployments/.../chat/completions` grąžina 404 klaidą | Senasis Chat Completions REST galinis taškas | Pakeiskite URL į `/openai/v1/responses`. Pakeiskite užklausos turinį: `messages` → `input`, pridėkite `max_output_tokens` + `store: false`, pašalinkite `api-version` užklausos parametrą. Pakeiskite atsakymo apdorojimą: `choices[0].message.content` → `output[0].content[0].text` (pastaba: `output_text` yra SDK patogumo ypatybė, kurios nėra neapdorotame REST JSON). |

---

## Dažnos klaidos

1. Jei anksčiau pokalbio būsenai valdyti naudojote Chat Completions, būseną Responses aplinkoje tvarkykite patys ir aiškiai.
2. Pirmenybę teikite `max_output_tokens` o ne senajam `max_tokens`.
3. Perėję prie `gpt-5`, įsitikinkite, kad `temperature` nenurodytas arba nustatytas į `1`.
4. Pakeiskite Chat `content[].type: "text"` į Responses `content[].type: "input_text"` naudotojo/sąnaudoms.
5. Jei naudojate `text.format`, pateikite tinkamą žodyną (pvz., `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), o ne paprastą eilutę.
6. Parametras `seed` Responses nepalaikomas; pašalinkite jį iš užklausų.
7. **Mąstymas**: Įtraukite tik `reasoning` , jei jis jau buvo naudojamas pradiniame kode. Nepridėkite `reasoning` prie API iškvietimų, kuriuose jo nebuvo — daugelis mąstymo nenaudojančių modelių šio parametro nepalaiko.
8. **`max_output_tokens` dydžio nustatymas**: Mąstymo modeliams (GPT-5-mini, GPT-5, o serijos modeliams)naudokite `max_output_tokens=4096` arba didesnę reikšmę, ne 50–1000. Prieš generuodamas matomą išvestį modelis viduje naudoja mąstymo žetonus; dėl per mažų limitų atsakymai sutrumpinami arba lieka tušti.
9. **O serijos modeliai `max_completion_tokens`**: Jei pradiniame kode naudotas `max_completion_tokens` (o serijos modeliams skirtas Azure parametras), pakeiskite jį į `max_output_tokens`. Responses API nepriima `max_completion_tokens`.
10. **O serijos modeliai `reasoning_effort`**: Jei pradiniame kode naudojamas `reasoning_effort` (low/medium/high), perkelkite jį į `reasoning={"effort": "<value>"}` Responses API iškvietime.
11. **O serijos modelių srautinio perdavimo delsa**: O serijos modeliai prieš generuodami išvestį atlieka vidinį mąstymą. Perduodant srautą tikėkitės ilgesnės delsos iki pirmojo `response.output_text.delta` įvykio. Tai normalu — modelis mąsto, o ne yra užstrigęs.
9. **`_azure_ad_token_provider` nebeegzistuoja**: `AsyncOpenAI` / `OpenAI` neturi `_azure_ad_token_provider` atributo. Testai arba kodas, pasiekiantys šį atributą, sukels klaidą `AttributeError`. Žetonų teikėjas perduodamas kaip `api_key` ir jo negalima patikrinti kliento objekte.
10. **Momentinės kopijos / etaloniniai failai**: Jei testų rinkinyje naudojami momentinių kopijų testai, **visi** momentinių kopijų failai, kuriuose pateikiamos Chat Completions srautinio perdavimo struktūros (`choices[0]`, `content_filter_results`, `function_call`, ir pan.) turi būti atnaujinti į naują Responses struktūrą. Tai lengva pražiūrėti, todėl nepavyksta momentinių kopijų patikros.
11. **Maketo pakeitimo pataisos kelias**: Pataisos taikinys pakeičiamas iš `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (arba `Responses.create` sinchroniniam veikimui). Naudojant senąjį kelią nieko neįvyksta — maketas neperima iškvietimo, todėl testai pasiekia tikrąją API arba nepavyksta.
12. **`input` ne `messages`**: Maketo funkcijos turi nuskaityti `kwargs.get("input")` o ne `kwargs.get("messages")`. Pokalbio istorijai Responses API naudoja `input` .
13. **Aplinkos kintamųjų pavadinimai**: Azure Identity SDK naudoja `AZURE_CLIENT_ID` (o ne `AZURE_OPENAI_CLIENT_ID`) skirtą `ManagedIdentityCredential(client_id=...)`. Pervadinkite testuose, `.env` failuose, programos parametruose ir Bicep/infrastruktūroje.
14. **`max_output_tokens` minimali reikšmė yra 16**: Azure OpenAI atmeta mažesnes nei 16 reikšmes ir pateikia `400 integer_below_min_value`klaidą. Naudokite `50` bandomiesiems testams, `1000`ar daugiau – gamybinėje aplinkoje. Senajame `max_tokens` tokio minimalaus limito nebuvo.
15. **`tenant_id` skirta `AzureDeveloperCliCredential`**: Kai Azure OpenAI išteklius yra kitame nuomotojuje, **būtinai** perduokite `tenant_id` aiškiai — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Jei to nepadarysite, kredencialas nepastebimai naudos netinkamą nuomotoją ir grąžins `401`.
16. **Srautinio perdavimo dažnio ribojimas pasireiškia kitaip**: Naudojant Chat Completions, 429 klaida paprastai neleisdavo srautui prasidėti. Responses API srautiniame perdavime 429 klaida gali įvykti **srauto viduryje** — asinchroninis iteratorius sukelia išimtį. Srautinio perdavimo ciklą visada apgaubkite `try/except` ir perduokite klaidos JSON eilutę, kad sąsaja galėtų ją tinkamai apdoroti.
17. **Žiniatinklio programose būtina apdoroti srautinio perdavimo klaidas**: Šablonas `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` yra kritiškai svarbus. Be jo SSE/JSONL srautas tyliai nutrūksta įvykus bet kokiai serverio klaidai, o sąsaja užstringa.
18. **Įrankių apibrėžtys turi būti plokščio formato**: Responses API tikisi `{"type": "function", "name": ..., "parameters": ...}` — ne Chat Completions įdėtinio formato `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Tai dažniausia funkcijų iškvietimo kodo perkėlimo klaida.
19. **`pydantic_function_tool()` nesuderinamas**: Pagalbinė funkcija `openai.pydantic_function_tool()` vis dar generuoja seną įdėtinį formatą. Nenaudokite jos su `responses.create()`. Įrankių schemas apibrėžkite rankiniu būdu arba išskleiskite sugeneruotą išvestį.
20. **Įrankių rezultatuose naudojamas `function_call_output`, o ne `role: tool`**: Įvykdę įrankį, pridėkite `{"type": "function_call_output", "call_id": ..., "output": ...}` — ne `{"role": "tool", "tool_call_id": ..., "content": ...}`Asistento įrankio užklausai naudokite `messages.extend(response.output)` — o ne rankinį `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` reikalauja `required` + `additionalProperties: false`**: Naudojant `strict: true` su įrankiu, kiekviena ypatybė turi būti nurodyta `required` masyve, o `additionalProperties` turi būti `false`. Jei trūksta bet kurio iš jų, pateikiama 400 klaida.
22. **Funkcijų iškvietimų ID turi konkrečius prefiksus**: Pateikiant kelių pavyzdžių `function_call` elementus `input`, o `id` laukas turi prasidėti `fc_` ir `call_id` laukas turi prasidėti `call_` (pavyzdžiui, `"id": "fc_example1", "call_id": "call_example1"`). Senojo Chat Completions `call_` prefikso, skirto `id` naudojimas atmetamas.
23. **GitHub Models nepalaiko Responses API**: Jei programoje yra GitHub Models kodo kelias (`base_url` nukreiptas į `models.github.ai` arba `models.inference.ai.azure.com`), visiškai pašalinkite jį. Migracijos kelio nėra — pereikite prie Azure OpenAI, OpenAI arba suderinamo vietinio galinio punkto.
24. **Pasikeitė turinio filtro klaidos struktūra**: Chat Completions klaidose buvo naudojama `error.body["innererror"]["content_filter_result"]` (vienaskaita)Responses API klaidose naudojama `error.body["content_filters"][0]["content_filter_results"]` (daugiskaita, masyvo viduje)Raktas `innererror` nebeegzistuoja. Kodas, kuris tiesiogiai pasiekia `innererror` sukels `KeyError` vykdymo metu — tai lengva praleisti migruojant, nes ši problema iškyla tik tada, kai turinio filtras iš tikrųjų suveikia. Visada ieškokite `innererror` migruojant.
25. **Tiesioginėms HTTP užklausoms reikia pakeisti URL ir turinį**: Programos, tiesiogiai kviečiančios Azure OpenAI REST API (per `requests`, `httpx`, `aiohttp`) naudojančios `/openai/deployments/{name}/chat/completions?api-version=...` turi pereiti prie `/openai/v1/responses`Užklausos turinyje naudojamas `input` vietoj `messages`, reikia `max_output_tokens` ir `store`, o `api-version` užklausos parametras nebenaudojamas. Atsakymo turinio tekstas pateikiamas `output[0].content[0].text` — **o ne** `output_text`, tai SDK patogumo savybė, kurios nėra neapdorotame REST JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->