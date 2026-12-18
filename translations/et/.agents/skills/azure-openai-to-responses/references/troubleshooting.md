# Tõrkeotsing, riskitabel ja lõksud

## 400-tõrgete tõrkeotsing

| Tõrge | Lahendus |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Tööriista määratlus kasutab vana Chat Completionsi pesastatud vormingut | Lamenda kujult `{"type": "function", "function": {"name": ...}}` kujule `{"type": "function", "name": ..., "parameters": ...}` — nimi, kirjeldus ja parameetrid lähevad tipptasemele |
| `unknown_parameter: input[N].tool_calls` | Mitme vooru tööriistatulemused kasutavad vana Chat Completionsi vormingut | Asenda `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` järgnevaga `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool puudub `required` massiivis | Kui `strict: true`, tuleb kõik omadused loetleda väljas `required` ja `additionalProperties: false` peab olema määratud |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool puudub `additionalProperties: false` | Lisa `"additionalProperties": false` parameetrite objektile |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID-l on vale prefiks | Funktsioonikutse ID-d peavad algama prefiksiga `fc_` (nt `fc_example1`), mitte `call_` |
| `missing_required_parameter: text.format.name` | Lisa `"name"` võti vormingusõnastikku (nt `"name": "Output"`) |
| `invalid_type: text.format` | Veendu, et `text.format` on sõnastik, millel on võtmed `type`, `name`, `strict`, `schema` — mitte string |
| `invalid input content type` | Kasuta `input_text`/`output_text` sisuvorminguid, mitte Chati `text` |
| `invalid input content type` (image) | Pildi sisu kasutab endiselt `"type": "image_url"` | Muuda kujule `"type": "input_image"` |
| `Expected object, got string` väljal `image_url` | `image_url` on endiselt pesastatud objekt `{"url": "..."}` | Lamenda lihttekstiks: `"image_url": "https://..."` või `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` jaoks `max_output_tokens` | Miinimum on **16** Azure OpenAI puhul. Kasuta testides vähemalt 50, tootmises vähemalt 1000. |
| `429 Too Many Requests` voogedastuse ajal | Piiratud päringusagedus. Mähi voogedastus `try/except`sisse, saada kasutajaliidesele veateate JSON ja rakenda korduskatsete viivitust/uuesti proovimisega. |
| `KeyError: 'innererror'` sisufiltri tõrke korral | Sisufiltri tõrke keha struktuur muutus Responses API-s | Chat Completions kasutas `error.body["innererror"]["content_filter_result"]`; Responses API kasutab `error.body["content_filters"][0]["content_filter_results"]` (mitmuses, massiivi sees). Kirjuta kõik `innererror` juurdepääsud ümber. |

---

## Migratsiooniriskide tabel

| Sümptom | Tõenäoline viga | Lahendus |
|---------|---------------|-----|
| Tühi `output_text` / kärbitud vastus | `max_output_tokens` liiga väike arutlusmudeleid kasutades | Määra väärtuseks `max_output_tokens=1000` või suurem — arutlustokenid lähevad limiidi arvestusse |
| `400 invalid_type: text.format` | Edastati `response_format` stringina, mitte `text.format` sõnastikuna | Kasuta `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` väljal `/openai/v1/responses` | Vale `base_url` — puudub järelliide `/openai/v1/` sufiks | Veendu, et `base_url=f"{endpoint}/openai/v1/"` (lõpus oleks kaldkriips) |
| `401 Unauthorized` pärast üleminekut `OpenAI()` | `api_key` pole määratud või tokenipakkuja pole õigesti edastatud | EntraID puhul: `api_key=token_provider` (väljakutsutav funktsioon). API-võtme puhul: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Mudel tagastab `deployment not found` | `model` parameeter ei vasta sinu Azure'i juurutuse nimele | Kasuta `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — see on juurutuse nimi, mitte mudeli nimi |
| `json.loads(resp.output_text)` tekitab tõrke `JSONDecodeError` | Skeemi ei jõustata või mudel ei toeta ranget JSON-vormingut | Veendu, et `"strict": True` on skeemis, ja kontrolli, kas mudel toetab struktureeritud väljundit |
| Voogedastus ei väljasta `delta` sündmusi | Kontrollitakse valet sündmuse tüüpi | Filtreeri `event.type == "response.output_text.delta"`järgi, mitte Chati `chat.completion.chunk` |
| `400` tõrge pärast migratsiooni pilti sisestades | Pildi sisutüüpi ei uuendatud | Muuda `"type": "image_url"` → `"type": "input_image"` ja lamenda `"image_url": {"url": "..."}` → `"image_url": "..."` (lihttekstiks) |
| Tööriistakutsed korduvad lõputult | Järelpäringus puudub tööriista tulemus `input` | Pärast tööriista käivitamist lisa `{"type": "function_call_output", "call_id": ..., "output": ...}` üksus päringu `input` järgmisesse päringusse |
| `temperature` tõrge GPT-5 või o-seeria mudelitega | Selgesõnaline `temperature` väärtus, mis pole 1 | Eemalda `temperature` või määra väärtuseks `1` GPT-5 ja o-seeria mudelite puhul (o1, o3-mini, o3, o4-mini) |
| `top_p` tõrge o-seeria mudelitega | `top_p` pole toetatud | Eemalda `top_p` o-seeria mudelite kasutamisel |
| `max_completion_tokens` ei tuvastata | Kasutatakse Azure'i spetsiifilist parameetrit | Asenda `max_completion_tokens` järgnevaga `max_output_tokens`. Määra o-seeria mudelite puhul väärtuseks vähemalt 4096 (arutlustokenid lähevad limiidi arvestusse). |
| Tühi/kärbitud o-seeria mudeli väljund | `max_output_tokens` liiga väike | O-seeria kasutab sisemiselt arutlustokeneid. Määra väärtuseks `max_output_tokens=4096` või suurem — mitte 500–1000. |
| `400 integer_below_min_value` jaoks `max_output_tokens` | Väärtus alla 16 | Azure OpenAI nõuab väärtuseks vähemalt `max_output_tokens >= 16`. Kasuta suitsutestides vähemalt 50, tootmises vähemalt 1000. |
| `429 Too Many Requests` voo keskel | Azure OpenAI piirab päringusagedust | Voog katkeb veakäsitluseta vaikselt. Mähi alati `async for event in await coroutine:` sisse `try/except` ja väljasta `{"error": str(e)}` kasutajaliidesele. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Vale rentnik või kasutaja pole sisse logitud | Edasta `tenant_id=os.getenv("AZURE_TENANT_ID")` selgesõnaliselt. Käivita kohalikult. `azd auth login --tenant <tenant-id>` kohapeal. |
| `404 Not Found` kasutades GitHub Modelsi (`models.github.ai`) | GitHub Models ei toeta Responses API-t | Eemalda GitHub Modelsi kooditee täielikult. Kasuta Azure OpenAI-d, OpenAI-d või ühilduvat kohalikku lõpp-punkti (nt Ollama, mis toetab Responses API-t). |
| MAF `OpenAIChatCompletionClient` kasutab endiselt Chat Completionsi | Kasutusel on pärand-MAF-i klient versioonis 1.0.0+ | MAF-i versioonis 1.0.0+ `OpenAIChatClient` kasutab vaikimisi Responses API-t. Asenda `OpenAIChatCompletionClient` järgnevaga `OpenAIChatClient`. Enne versiooni 1.0.0 kasuta versiooniuuenduseks `agent-framework-openai>=1.0.0`. |
| LangChaini agent tagastab tühja vastuse või tööriistakutsete korral nurjub | `ChatOpenAI` ei kasuta Responses API-t | Lisa `use_responses_api=True` sisse `ChatOpenAI(...)`. Muuda ka `.content` → `.text` vastussõnumitel. |
| `KeyError: 'innererror'` sisufiltri tõrke käsitlejas | Tõrke keha struktuur muutus Responses API-s | Kirjuta ümber `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` ümbris on kadunud; sisufiltri üksikasjad asuvad nüüd tipptaseme `content_filters` massiivis, mille elementidel on `content_filter_results` (mitmuses) . |
| Toores HTTP-päring aadressile `/openai/deployments/.../chat/completions` tagastab 404 | Vana Chat Completionsi REST-lõpp-punkt | Kirjuta URL ümber kujule `/openai/v1/responses`. Muuda päringu keha: `messages` → `input`, lisa `max_output_tokens` + `store: false`, eemalda `api-version` päringuparameeter. Muuda vastuse parsimist: `choices[0].message.content` → `output[0].content[0].text` (märkus: `output_text` on SDK mugavusomadus, mida toore REST-i JSON-is pole). |

---

## Lõksud

1. Kui kasutasid varem vestluse oleku jaoks Chat Completionsi, halda olekut Responsesi abil ise ja selgesõnaliselt.
2. Eelista `max_output_tokens` pärandvariandile `max_tokens`.
3. Kui lähed üle versioonile `gpt-5`, veendu, et `temperature` pole määratud või on väärtuseks määratud `1`.
4. Asenda Chat `content[].type: "text"` Responsesiga `content[].type: "input_text"` kasutaja/ja süsteemi sisendite jaoks.
5. Kasutades `text.format`, anna korralik sõnastik (nt `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), mitte lihttekst.
6. Parameetrit `seed` Responses ei toeta; eemalda see päringutest.
7. **Arutlus**: Lisa ainult `reasoning` juhul, kui algne kood seda juba kasutas. Ära lisa `reasoning` API-kutsetele, kus seda polnud — paljud arutluseta mudelid seda parameetrit ei toeta.
8. **`max_output_tokens` suuruse määramine**: Arutlusmudelite puhul (GPT-5-mini, GPT-5, o-seeria)kasuta `max_output_tokens=4096` või suuremat väärtust — mitte 50–1000. Mudel kasutab enne nähtava väljundi loomist sisemiselt arutlustokeneid; liiga väikesed limiidid põhjustavad kärbitud või tühje vastuseid.
9. **O-seeria `max_completion_tokens`**: Kui algne kood kasutas `max_completion_tokens` (o-seeria jaoks Azure'i spetsiifilist varianti), asenda see väärtusega `max_output_tokens`. Responses API ei aktsepteeri `max_completion_tokens`.
10. **O-seeria `reasoning_effort`**: Kui algne kood kasutab väärtust `reasoning_effort` (low/medium/high), teisenda see väärtuseks `reasoning={"effort": "<value>"}` Responses API kutses.
11. **O-seeria voogedastuse viivitus**: O-seeria mudelid teevad enne väljundi loomist sisemist arutlust. Voogedastuse korral arvesta pikema viivitusega enne esimest `response.output_text.delta` sündmust. See on normaalne — mudel arutleb, mitte ei ole hangunud.
9. **`_azure_ad_token_provider` on eemaldatud**: `AsyncOpenAI` / `OpenAI` puudub `_azure_ad_token_provider` atribuut. Testid või kood, mis sellele atribuudile ligi pääsevad, nurjuvad veaga `AttributeError`. Tokenipakkuja edastatakse kui `api_key` ja seda ei saa kliendiobjektil kontrollida.
10. **Hetktõmmised / kuldstandardfailid**: Kui testikomplekt kasutab hetktõmmiste võrdlemist, **kõik** Chat Completionsi voogedastusstruktuure sisaldavad hetktõmmisfailid (`choices[0]`, `content_filter_results`, `function_call`jne) tuleb uuendada uuele Responsesi vormingule. Seda on lihtne märkamata jätta ja see põhjustab hetktõmmiste võrdlemise väite nurjumise.
11. **Mocki monkeypatchi sihttee**: Monkeypatchi siht muutub kujult `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (või `Responses.create` sünkroonse variandi puhul). Vana tee kasutamine ei tee midagi — mock ei sekku ning testid pöörduvad päris API poole või nurjuvad.
12. **`input` mitte `messages`**: Mock-funktsioonid peavad lugema `kwargs.get("input")` mitte `kwargs.get("messages")`. Responses API kasutab vestlusajaloo jaoks `input` .
13. **Keskkonnamuutuja nimi**: Azure Identity SDK kasutab `AZURE_CLIENT_ID` (mitte `AZURE_OPENAI_CLIENT_ID`) jaoks `ManagedIdentityCredential(client_id=...)`. Nimeta see testides ümber, `.env` failides, rakenduse sätetes ja Bicepi/taristus.
14. **`max_output_tokens` miinimum on 16**: Azure OpenAI lükkab alla 16 väärtused tagasi veaga `400 integer_below_min_value`. Kasuta `50` suitsutestides, `1000`+ tootmises. Vanal `max_tokens` sellist miinimumi polnud.
15. **`tenant_id` jaoks `AzureDeveloperCliCredential`**: Kui Azure OpenAI ressurss asub teises rentnikus, **pead** edastama `tenant_id` selgesõnaliselt — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Vastasel juhul kasutab mandaat vaikselt valet rentnikku ja tagastab `401`.
16. **Päringupiirangud avalduvad voogedastuses erinevalt**: Chat Completionsi puhul takistas 429 tavaliselt voo käivitumist. Responses API voogedastuse korral võib 429 tekkida **voo keskel** — asünkroonne iteraator tõstatab erandi. Mähi voogedastuse tsükkel alati `try/except` sisse ja väljasta veateatega JSON-rida, et kasutajaliides saaks sellega sujuvalt toime tulla.
17. **Voogedastuse tõrgete käsitlemine on veebirakendustes kohustuslik**: Muster `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` on kriitilise tähtsusega. Ilma selleta/JSONL-voog katkeb serveripoolse vea korral vaikselt ja kasutajaliides jääb ootama.
18. **Tööriistade määratlused peavad kasutama lamedat vormingut**: Responses API eeldab `{"type": "function", "name": ..., "parameters": ...}` — mitte Chat Completionsi pesastatud `{"type": "function", "function": {"name": ..., "parameters": ...}}`. See on funktsioonikutsete koodi puhul kõige levinum migratsiooniviga.
19. **`pydantic_function_tool()` ei ühildu**: Abiline `openai.pydantic_function_tool()` koostab endiselt vana pesastatud vormingu. Ära kasuta seda koos `responses.create()`. Määra tööriistade skeemid käsitsi või lamenda väljund.
20. **Tööriista tulemused kasutavad `function_call_output`, mitte `role: tool`**: Pärast tööriista käivitamist lisa `{"type": "function_call_output", "call_id": ..., "output": ...}` — mitte `{"role": "tool", "tool_call_id": ..., "content": ...}`. Assistendi tööriistapäringu jaoks kasuta `messages.extend(response.output)` — mitte käsitsi loodud `{"role": "assistant", "tool_calls": [...]}` sõnastikku.
21. **`strict: true` nõuab `required` + `additionalProperties: false`**: Kui kasutad `strict: true` tööriistal, tuleb kõik atribuudid loetleda `required` massiivis ning `additionalProperties` peab olema `false`. Kummagi puudumine põhjustab 400 vea.
22. **Funktsioonikutsete ID-del on kindlad eesliited**: Kui lisad few-shot `function_call` sõnumeid `input`, peab `id` väli algama `fc_` ning `call_id` väli algama `call_` ((nt `"id": "fc_example1", "call_id": "call_example1"`)). Vana Chat Completionsi `call_` eesliite kasutamine `id` jaoks lükatakse tagasi.
23. **GitHub Models ei toeta Responses API-t**: Kui rakendusel on GitHub Modelsi kooditee (`base_url` mis osutab `models.github.ai` või `models.inference.ai.azure.com`), eemalda see täielikult. Üleminekutee puudub — mine üle Azure OpenAI-le, OpenAI-le või ühilduvale kohalikule lõpp-punktile.
24. **Sisufiltri tõrke keha struktuur on muutunud**: Chat Completionsi tõrked kasutasid `error.body["innererror"]["content_filter_result"]` (ainsust)Responses API tõrked kasutavad `error.body["content_filters"][0]["content_filter_results"]` (mitmust massiivi sees)Võti `innererror` ei eksisteeri enam. Kood, mis pääseb otse ligi `innererror` põhjustab käitusajal `KeyError` — see on migreerimisel lihtne märkamata jätta, sest see ilmneb ainult siis, kui sisufilter tegelikult rakendub. Otsi migreerimise ajal alati `innererror` migreerimise ajal.
25. **Toored HTTP-kutsed nõuavad URL-i ja keha ümberkirjutamist**: Rakendused, mis kutsuvad Azure OpenAI REST-i otse (kaudu `requests`, `httpx`, `aiohttp`) kasutades `/openai/deployments/{name}/chat/completions?api-version=...` peavad üle minema `/openai/v1/responses`. Päringu keha kasutab `input` asemel `messages`, nõuab `max_output_tokens` ja `store`ning `api-version` päringuparameeter jäetakse ära. Vastuse keha tekst asub `output[0].content[0].text` — **mitte** `output_text`, mis on SDK mugavusomadus, mida toore REST JSON-i vastuses pole.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->