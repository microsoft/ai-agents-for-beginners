# Odpravljanje težav, tabela tveganj in pasti

## Odpravljanje napak 400

| Napaka | Popravek |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definicija orodja uporablja staro ugnezdeno obliko Chat Completions | Sploščite iz `{"type": "function", "function": {"name": ...}}` v `{"type": "function", "name": ..., "parameters": ...}` — ime, opis in parametri morajo biti na najvišji ravni |
| `unknown_parameter: input[N].tool_calls` | Rezultati orodij v večobratnem pogovoru uporabljajo staro obliko Chat Completions | Zamenjajte `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` z `response.output` elementi + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` orodje manjka `required` matriki | Ko je `strict: true`, morajo biti vse lastnosti navedene v `required` in `additionalProperties: false` mora biti nastavljen |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` orodje manjka `additionalProperties: false` | Dodajte `"additionalProperties": false` predmetu parametrov |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Primeri za učenje function_call ID ima napačno predpono | ID-ji klicev funkcij se morajo začeti z `fc_` (npr. `fc_example1`), ne z `call_` |
| `missing_required_parameter: text.format.name` | Dodajte `"name"` ključ v slovar format (npr. `"name": "Output"`) |
| `invalid_type: text.format` | Zagotovite, da je `text.format` slovar s `type`, `name`, `strict`, `schema` ključi — ne niz |
| `invalid input content type` | Uporabite `input_text`/`output_text` vrste vsebine namesto Chat `text` |
| `invalid input content type` (slika) | Vsebina slike še vedno uporablja `"type": "image_url"` | Spremenite v `"type": "input_image"` |
| `Expected object, got string` na `image_url` | `image_url` je še vedno ugnezden predmet `{"url": "..."}` | Sploščite v navaden niz: `"image_url": "https://..."` ali `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` za `max_output_tokens` | Najmanjša vrednost je **16** v Azure OpenAI. Za teste uporabite 50+, za produkcijo pa 1000+. |
| `429 Too Many Requests` med pretakanjem | Omejitev hitrosti. Pretakanje ovijte v `try/except`, pošljite napako JSON vmesniku in uvedite eksponentno čakanje/ponovni poskus. |
| `KeyError: 'innererror'` ob napaki filtra vsebine | Struktura telesa napake filtra vsebine se je v Responses API spremenila | Chat Completions je uporabljal `error.body["innererror"]["content_filter_result"]`; Responses API uporablja `error.body["content_filters"][0]["content_filter_results"]` (množinsko obliko, znotraj matrike). Prepišite vse `innererror` dostope. |

---

## Tabela tveganj pri selitvi

| Simptom | Verjetna napaka | Popravek |
|---------|---------------|-----|
| Prazen `output_text` / odgovor je odrezan | `max_output_tokens` prenizka vrednost za modele za sklepanje | Nastavite `max_output_tokens=1000` ali več — žetoni za sklepanje se vštevajo v omejitev |
| `400 invalid_type: text.format` | Posredovano kot `response_format` niz namesto `text.format` slovarja | Uporabite `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` na `/openai/v1/responses` | Napačen `base_url` — manjka pripona `/openai/v1/` Pripona | Zagotovite, da je `base_url=f"{endpoint}/openai/v1/"` (s poševnico na koncu) |
| `401 Unauthorized` po preklopu na `OpenAI()` | `api_key` ni nastavljen ali ponudnik žetona ni pravilno posredovan | Za EntraID: `api_key=token_provider` (klicno funkcijo). Za ključ API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model vrne `deployment not found` | `model` parameter se ne ujema z imenom vaše uvedbe Azure | Uporabite `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — to je ime uvedbe, ne ime modela |
| `json.loads(resp.output_text)` sproži napako `JSONDecodeError` | Shema ni uveljavljena ali model ne podpira strogega JSON | Zagotovite, da je `"strict": True` v shemi, in preverite, ali model podpira strukturiran izhod |
| Pretakanje ne oddaja `delta` dogodkov | Preverjanje napačne vrste dogodka | Filtrirajte po `event.type == "response.output_text.delta"`, ne po Chat `chat.completion.chunk` |
| `400` napaka pri vnosu slike po selitvi | Vrsta vsebine slike ni posodobljena | Spremenite `"type": "image_url"` → `"type": "input_image"` in sploščite `"image_url": {"url": "..."}` → `"image_url": "..."` (navaden niz) |
| Zanka klicev orodij se ponavlja v nedogled | V nadaljnjem zahtevku manjka rezultat orodja `input` | Po izvedbi orodja dodajte element `{"type": "function_call_output", "call_id": ..., "output": ...}` v `input` v naslednjem zahtevku |
| `temperature` napaka pri GPT-5 ali seriji o | Izrecna vrednost `temperature` vrednost, ki ni 1 | Odstranite `temperature` ali nastavite na `1` za modele GPT-5 in serije o (o1, o3-mini, o3, o4-mini) |
| `top_p` napaka pri seriji o | `top_p` ni podprto | Odstranite `top_p` pri uporabi modelov serije o |
| `max_completion_tokens` ni prepoznan | Uporaba parametra, specifičnega za Azure | Zamenjajte `max_completion_tokens` z `max_output_tokens`. Za serijo o nastavite na 4096 ali več (žetoni za sklepanje se vštevajo v omejitev). |
| Prazen/izhod serije o je odrezan | `max_output_tokens` prenizka vrednost | Serija o interno uporablja žetone za sklepanje. Nastavite `max_output_tokens=4096` ali več — ne 500–1000. |
| `400 integer_below_min_value` za `max_output_tokens` | Vrednost pod 16 | Azure OpenAI uveljavlja `max_output_tokens >= 16`. Za osnovne teste uporabite 50+, za produkcijo pa 1000+. |
| `429 Too Many Requests` sredi pretakanja | Azure OpenAI je omejil hitrost | Tok se brez obravnave napak tiho prekine. Vedno ovijte `async for event in await coroutine:` v `try/except` in pošljite `{"error": str(e)}` vmesniku. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Napačen najemnik ali neprijavljena seja | Izrecno posredujte `tenant_id=os.getenv("AZURE_TENANT_ID")` . Zaženite `azd auth login --tenant <tenant-id>` lokalno. |
| `404 Not Found` z uporabo GitHub Models (`models.github.ai`) | GitHub Models ne podpira Responses API | Popolnoma odstranite pot kode GitHub Models. Uporabite Azure OpenAI, OpenAI ali združljivo lokalno končno točko (npr. Ollama s podporo za Responses). |
| MAF `OpenAIChatCompletionClient` še vedno uporablja Chat Completions | Uporaba odjemalca MAF za starejšo različico v 1.0.0+ | V MAF 1.0.0+ `OpenAIChatClient` privzeto uporablja Responses API. Zamenjajte `OpenAIChatCompletionClient` z `OpenAIChatClient`. Za različice pred 1.0.0 nadgradite na `agent-framework-openai>=1.0.0`. |
| Agent LangChain vrne prazen rezultat ali odpove pri klicih orodij | `ChatOpenAI` ne uporablja Responses API | Dodajte `use_responses_api=True` v `ChatOpenAI(...)`. Spremenite tudi `.content` → `.text` v sporočilih odgovorov. |
| `KeyError: 'innererror'` v obravnavalniku napake filtra vsebine | Struktura telesa napake se je v Responses API spremenila | Prepišite `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Ovojnice `innererror` ni več; podrobnosti filtra vsebine so zdaj v matriki najvišje ravni `content_filters` z `content_filter_results` (množinsko obliko) znotraj vsakega vnosa. |
| Neposredni klic HTTP v `/openai/deployments/.../chat/completions` vrne 404 | Stara končna točka REST za Chat Completions | Prepišite URL v `/openai/v1/responses`. Spremenite telo zahtevka: `messages` → `input`, dodajte `max_output_tokens` + `store: false`, odstranite `api-version` parameter poizvedbe. Spremenite razčlenjevanje odgovora: `choices[0].message.content` → `output[0].content[0].text` (opomba: `output_text` je priročna lastnost SDK-ja, ki je ni v neobdelanem JSON-u REST). |

---

## Pasti

1. Če ste za stanje pogovora prej uporabljali Chat Completions, stanje upravljajte sami in izrecno z Responses.
2. Dajte prednost `max_output_tokens` pred zastarelim `max_tokens`.
3. Pri selitvi na `gpt-5`zagotovite, da `temperature` ni naveden ali je nastavljen na `1`.
4. Zamenjajte Chat `content[].type: "text"` z Responses `content[].type: "input_text"` za uporabniške/in sistemske vnose.
5. Za `text.format`navedite ustrezen slovar (npr. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), ne navadnega niza.
6. Parameter `seed` v Responses ni podprt; odstranite ga iz zahtevkov.
7. **Sklepanje**: Vključite samo `reasoning` če ga je uporabljala že izvirna koda. Ne dodajajte `reasoning` klicem API-ja, ki ga prej niso vsebovali — številni modeli brez sklepanja tega parametra ne podpirajo.
8. **`max_output_tokens` velikost**: Za modele za sklepanje (GPT-5-mini, GPT-5, serija o)uporabite `max_output_tokens=4096` ali več — ne 50–1000. Model pred ustvarjanjem vidnega izhoda interno uporablja žetone za sklepanje; prenizke omejitve povzročijo odrezane ali prazne odgovore.
9. **Serija o `max_completion_tokens`**: Če je izvirna koda uporabljala `max_completion_tokens` (specifično za Azure pri seriji o), zamenjajte z `max_output_tokens`. Responses API ne sprejema `max_completion_tokens`.
10. **Serija o `reasoning_effort`**: Če izvirna koda uporablja `reasoning_effort` (nizka/srednja/visoka), jo pri klicu Responses API preslikajte v `reasoning={"effort": "<value>"}` .
11. **Zakasnitev pretakanja pri seriji o**: Modeli serije o pred ustvarjanjem izhoda izvedejo notranje sklepanje. Pri pretakanju pričakujte daljši zamik pred prvim `response.output_text.delta` dogodkom. To je običajno — model sklepa, ni obstal.
9. **`_azure_ad_token_provider` ne obstaja več**: `AsyncOpenAI` / `OpenAI` nimajo atributa `_azure_ad_token_provider` . Testi ali koda, ki dostopajo do tega atributa, bodo odpovedali z `AttributeError`. Ponudnik žetona se posreduje kot `api_key` in ga ni mogoče pregledati na predmetu odjemalca.
10. **posnetki stanja / referenčne datoteke**: Če testni nabor uporablja testiranje s posnetki stanja, **vse** datoteke s posnetki stanja, ki vsebujejo oblike pretakanja Chat Completions (`choices[0]`, `content_filter_results`, `function_call`itd.) je treba posodobiti na novo obliko Responses. To zlahka spregledate, kar povzroči napake pri preverjanju posnetkov stanja.
11. **Pot do opičjega popravka za ponarejanje**: Cilj opičjega popravka se spremeni iz `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ali `Responses.create` za sinhrono). Uporaba stare poti nima nobenega učinka — ponarejanje ne bo prestreglo klica, testi pa bodo zadeli pravi API ali odpovedali.
12. **`input` ne `messages`**: Funkcije za ponarejanje morajo brati `kwargs.get("input")` ne `kwargs.get("messages")`. Responses API za zgodovino pogovora uporablja `input` .
13. **Poimenovanje spremenljivk okolja**: Azure Identity SDK uporablja `AZURE_CLIENT_ID` (ne `AZURE_OPENAI_CLIENT_ID`) za `ManagedIdentityCredential(client_id=...)`. Preimenujte v testih, `.env` datotekah, nastavitvah aplikacije in infrastrukturi Bicep/.
14. **`max_output_tokens` najmanjša vrednost je 16**: Azure OpenAI zavrne vrednosti pod 16 z napako `400 integer_below_min_value`. Za osnovne teste uporabite `50` , za produkcijo pa `1000`ali več. Stari `max_tokens` ni imel takšne najmanjše vrednosti.
15. **`tenant_id` za `AzureDeveloperCliCredential`**: Ko je vir Azure OpenAI v drugem najemniku, **morate** izrecno posredovati `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Brez tega poverilnica tiho uporabi napačnega najemnika in vrne `401`.
16. **Omejitve hitrosti se pri pretakanju pokažejo drugače**: Pri Chat Completions je napaka 429 običajno preprečila začetek pretakanja. Pri pretakanju Responses API pa se napaka 429 lahko pojavi **sredi pretakanja** — asinhroni iterator sproži izjemo. Zanko pretakanja vedno ovijte v `try/except` in pošljite vrstico JSON z napako, da jo bo vmesnik lahko pravilno obravnaval.
17. **Obravnava napak pretakanja je za spletne aplikacije obvezna**: Vzorec `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` je ključen. Brez njega se tok SSE/JSONL ob vsaki napaki na strani strežnika tiho prekine, vmesnik pa obvisi.
18. **Definicije orodij morajo uporabljati sploščeno obliko**: Responses API pričakuje `{"type": "function", "name": ..., "parameters": ...}` — ne ugnezdene oblike Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. To je najpogostejša napaka pri selitvi kode za klicanje funkcij.
19. **`pydantic_function_tool()` ni združljiv**: Pomožna funkcija `openai.pydantic_function_tool()` še vedno ustvari staro ugnezdeno obliko. Ne uporabljajte je z `responses.create()`. Sheme orodij določite ročno ali sploščite izhod.
20. **Rezultati orodij uporabljajo `function_call_output`, ne `role: tool`**: Po izvedbi orodja dodajte `{"type": "function_call_output", "call_id": ..., "output": ...}` — ne `{"role": "tool", "tool_call_id": ..., "content": ...}`Za zahtevo pomočnika za orodje uporabite `messages.extend(response.output)` — ne ročnega `{"role": "assistant", "tool_calls": [...]}` slovarja.
21. **`strict: true` zahteva `required` + `additionalProperties: false`**: Pri uporabi `strict: true` pri orodju mora biti vsaka lastnost navedena v `required` polju in `additionalProperties` mora biti `false`. Če manjka katero koli od obeh, pride do napake 400.
22. **ID-ji klicev funkcij imajo posebne predpone**: Pri navajanju primerov few-shot `function_call` elementov v `input`, mora `id` polje začeti z `fc_` in `call_id` polje začeti z `call_` (npr. `"id": "fc_example1", "call_id": "call_example1"`). Uporaba stare predpone Chat Completions `call_` predpono za `id` je zavrnjena.
23. **GitHub Models ne podpira API-ja Responses**: Če ima aplikacija pot kode za GitHub Models (`base_url` ki kaže na `models.github.ai` ali `models.inference.ai.azure.com`), jo v celoti odstranite. Migracijske poti ni — preklopite na Azure OpenAI, OpenAI ali združljivo lokalno končno točko.
24. **Struktura telesa napake filtra vsebine se je spremenila**: Napake Chat Completions so uporabljale `error.body["innererror"]["content_filter_result"]` (ednino). Napake API-ja Responses uporabljajo `error.body["content_filters"][0]["content_filter_results"]` (množino znotraj polja). Ključ `innererror` ne obstaja več. Koda, ki neposredno dostopa do `innererror` bo sprožila `KeyError` med izvajanjem — to je pri selitvi zlahka spregledati, saj se pokaže šele, ko se filter vsebine dejansko sproži. Med selitvijo vedno poiščite `innererror` med selitvijo.
25. **Neposredni klici HTTP zahtevajo prilagoditev URL-ja in telesa**: Aplikacije, ki neposredno kličejo REST API Azure OpenAI (prek `requests`, `httpx`, `aiohttp`) z uporabo `/openai/deployments/{name}/chat/completions?api-version=...` morajo preiti na `/openai/v1/responses`. Telo zahteve uporablja `input` namesto `messages`, zahteva `max_output_tokens` in `store`, poizvedbeni parameter `api-version` je odstranjen. Besedilo telesa odgovora je v `output[0].content[0].text` — **in ne** `output_text`, ki je priročna lastnost SDK-ja, ki je v surovem JSON-u REST API-ja ni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->