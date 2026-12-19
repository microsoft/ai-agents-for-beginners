# Utatuzi wa matatizo, Jedwali la Hatari na Mambo ya Kuzingatia

## Kutatua hitilafu za 400

| Hitilafu | Suluhisho |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Ufafanuzi wa zana unatumia umbizo la zamani lililopachikwa la Chat Completions | Badilisha kutoka `{"type": "function", "function": {"name": ...}}` kuwa `{"type": "function", "name": ..., "parameters": ...}` — jina, maelezo na vigezo viwekwe katika kiwango cha juu |
| `unknown_parameter: input[N].tool_calls` | Matokeo ya zana katika mazungumzo ya zamu nyingi yanatumia umbizo la zamani la Chat Completions | Badilisha `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` na `response.output` vipengee + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` zana haipo `required` safu | Wakati `strict: true`, sifa zote lazima ziwe zimeorodheshwa katika `required` na `additionalProperties: false` lazima iwekwe |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` zana haipo `additionalProperties: false` | Ongeza `"additionalProperties": false` kwenye kipengee cha vigezo |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Mfano wa mafunzo machache function_call ID ina kiambishi awali kisicho sahihi | Vitambulisho vya miito ya vitendaji lazima vianze na `fc_` (kwa mfano, `fc_example1`), si `call_` |
| `missing_required_parameter: text.format.name` | Ongeza `"name"` ufunguo kwenye kamusi ya umbizo (kwa mfano, `"name": "Output"`) |
| `invalid_type: text.format` | Hakikisha `text.format` ni kamusi yenye `type`, `name`, `strict`, `schema` vitufe — si mfuatano wa herufi |
| `invalid input content type` | Tumia `input_text`/`output_text` aina za maudhui badala ya aina za Chat `text` |
| `invalid input content type` (picha) | Maudhui ya picha bado yanatumia `"type": "image_url"` | Badilisha kuwa `"type": "input_image"` |
| `Expected object, got string` kwenye `image_url` | `image_url` bado ni kitu kilichopachikwa `{"url": "..."}` | Badilisha kuwa mfuatano wa maandishi wa kawaida: `"image_url": "https://..."` au `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` kwa `max_output_tokens` | Kiwango cha chini ni **16** kwenye Azure OpenAI. Tumia 50+ kwa majaribio, na 1000+ katika mazingira ya uzalishaji. |
| `429 Too Many Requests` wakati wa kutiririsha | Kikomo cha kiwango kimefikiwa. Funga utiririshaji ndani ya `try/except`, toa JSON ya hitilafu kwa kiolesura cha mbele, na utekeleze kuchelewesha majaribio tena/jaribu tena. |
| `KeyError: 'innererror'` wakati wa hitilafu ya kichujio cha maudhui | Muundo wa mwili wa hitilafu ya kichujio cha maudhui umebadilika katika Responses API | Chat Completions ilitumia `error.body["innererror"]["content_filter_result"]`; Responses API hutumia `error.body["content_filters"][0]["content_filter_results"]` (wingi, ndani ya safu). Andika upya zote `innererror` ufikiaji. |

---

## Jedwali la Hatari za Uhamishaji

| Dalili | Kosa linalowezekana | Suluhisho |
|---------|---------------|-----|
| Tupu `output_text` / jibu limekatizwa | `max_output_tokens` ni ndogo mno kwa modeli za reasoning | Weka `max_output_tokens=1000` au zaidi — tokeni za reasoning huhesabiwa katika kikomo |
| `400 invalid_type: text.format` | Imepitishwa `response_format` mfuatano wa herufi badala ya `text.format` kamusi | Tumia `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` kwenye `/openai/v1/responses` | Si sahihi `base_url` — kiambishi tamati cha `/openai/v1/` hakipo | Hakikisha `base_url=f"{endpoint}/openai/v1/"` (ina mkwaju wa mwisho) |
| `401 Unauthorized` baada ya kubadili kwenda `OpenAI()` | `api_key` haijawekwa au mtoa tokeni hajapitishwa kwa usahihi | Kwa EntraID: `api_key=token_provider` (inayoweza kuitwa). Kwa ufunguo wa API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Modeli inarejesha `deployment not found` | `model` kigezo hailingani na jina la upelekaji wako wa Azure | Tumia `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — hili ni jina la upelekaji, si jina la modeli |
| `json.loads(resp.output_text)` husababisha hitilafu `JSONDecodeError` | Schema haijatekelezwa au modeli haitumii JSON kali | Hakikisha `"strict": True` iko kwenye schema, na uthibitishe kwamba modeli inatumia matokeo yenye muundo |
| Utiririshaji hautoi `delta` matukio | Kuangalia aina isiyo sahihi ya tukio | Chuja kwa `event.type == "response.output_text.delta"`, si ya Chat `chat.completion.chunk` |
| `400` hitilafu ya ingizo la picha baada ya uhamishaji | Aina ya maudhui ya picha haijasasishwa | Badilisha `"type": "image_url"` → `"type": "input_image"` na uweke maudhui bapa `"image_url": {"url": "..."}` → `"image_url": "..."` (mfuatano wa maandishi wa kawaida) |
| Miito ya zana huzunguka bila kikomo | Matokeo ya zana hayapo katika ombi la ufuatiliaji `input` | Baada ya kutekeleza zana, ongeza `{"type": "function_call_output", "call_id": ..., "output": ...}` kipengee kwenye `input` katika ombi linalofuata |
| `temperature` hitilafu kwenye GPT-5 au modeli za mfululizo wa o | Wazi `temperature` thamani nyingine isipokuwa 1 | Ondoa `temperature` au weka kuwa `1` kwa modeli za GPT-5 na mfululizo wa o (o1, o3-mini, o3, o4-mini) |
| `top_p` hitilafu kwenye modeli za mfululizo wa o | `top_p` haitumiki | Ondoa `top_p` unapolenga modeli za mfululizo wa o |
| `max_completion_tokens` haitambuliwi | Kutumia kigezo mahususi cha Azure | Badilisha `max_completion_tokens` na `max_output_tokens`. Weka kuwa 4096+ kwa modeli za mfululizo wa o (tokeni za reasoning huhesabiwa katika kikomo). |
| Tupu/matokeo yaliyokatizwa kutoka kwa modeli za mfululizo wa o | `max_output_tokens` ni ndogo mno | Modeli za mfululizo wa o hutumia tokeni za reasoning ndani. Weka `max_output_tokens=4096` au zaidi — si 500–1000. |
| `400 integer_below_min_value` kwa `max_output_tokens` | Thamani chini ya 16 | Azure OpenAI hutekeleza `max_output_tokens >= 16`. Tumia 50+ kwa majaribio ya haraka, na 1000+ katika mazingira ya uzalishaji. |
| `429 Too Many Requests` katikati ya utiririshaji | Kikomo cha kiwango kimewekwa na Azure OpenAI | Mtiririko hukatika kimyakimya bila ushughulikiaji wa hitilafu. Funga kila mara `async for event in await coroutine:` ndani ya `try/except` na utoe `{"error": str(e)}` kwa kiolesura cha mbele. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Tenant si sahihi au hujaingia | Pitisha `tenant_id=os.getenv("AZURE_TENANT_ID")` waziwazi. Endesha `azd auth login --tenant <tenant-id>` ndani ya mazingira yako. |
| `404 Not Found` kutumia GitHub Models (`models.github.ai`) | GitHub Models haitumii Responses API | Ondoa kabisa njia ya msimbo ya GitHub Models. Tumia Azure OpenAI, OpenAI, au endpoint ya ndani inayooana (kwa mfano, Ollama yenye usaidizi wa Responses). |
| MAF `OpenAIChatCompletionClient` bado inatumia Chat Completions | Kutumia mteja wa zamani wa MAF katika 1.0.0+ | Katika MAF 1.0.0+, `OpenAIChatClient` hutumia Responses API kwa chaguomsingi. Badilisha `OpenAIChatCompletionClient` na `OpenAIChatClient`. Kwa matoleo ya kabla ya 1.0.0, sasisha hadi `agent-framework-openai>=1.0.0`. |
| Wakala wa LangChain hurejesha tupu au hushindwa kwenye miito ya zana | `ChatOpenAI` haitumii Responses API | Ongeza `use_responses_api=True` kwenye `ChatOpenAI(...)`. Pia badilisha `.content` → `.text` kwenye ujumbe wa majibu. |
| `KeyError: 'innererror'` katika kidhibiti cha hitilafu ya kichujio cha maudhui | Muundo wa mwili wa hitilafu umebadilika katika Responses API | Andika upya `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` kifuniko kimeondolewa; maelezo ya kichujio cha maudhui sasa yako kwenye safu ya kiwango cha juu `content_filters` yenye `content_filter_results` (wingi) ndani ya kila ingizo. |
| Mwito ghafi wa HTTP kwa `/openai/deployments/.../chat/completions` hurejesha 404 | Endpoint ya zamani ya REST ya Chat Completions | Andika upya URL kuwa `/openai/v1/responses`. Badilisha mwili wa ombi: `messages` → `input`, ongeza `max_output_tokens` + `store: false`, ondoa `api-version` kigezo cha query. Badilisha uchanganuzi wa jibu: `choices[0].message.content` → `output[0].content[0].text` (kumbuka: `output_text` ni sifa ya urahisi ya SDK, haipo katika JSON ghafi ya REST). |

---

## Mambo ya Kuzingatia

1. Ikiwa hapo awali ulitumia Chat Completions kwa hali ya mazungumzo, dhibiti hali yako mwenyewe waziwazi kwa kutumia Responses.
2. Pendelea `max_output_tokens` badala ya `max_tokens`.
3. Unapohamia kwenye `gpt-5`, hakikisha `temperature` haijabainishwa au imewekwa kuwa `1`.
4. Badilisha Chat `content[].type: "text"` na Responses `content[].type: "input_text"` kwa ingizo la mtumiaji/na la mfumo.
5. Kwa `text.format`, toa kamusi sahihi (kwa mfano, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), si mfuatano wa maandishi wa kawaida.
6. Kigezo cha `seed` hakitumiki katika Responses; kiondoe kwenye maombi.
7. **Reasoning**: Jumuisha tu `reasoning` ikiwa msimbo asilia ulikitumia tayari. Usiongeze `reasoning` kwenye miito ya API ambayo haikuwa nacho — modeli nyingi zisizotumia reasoning haziungi mkono kigezo hiki.
8. **`max_output_tokens` ukubwa**: Kwa modeli za reasoning (GPT-5-mini, GPT-5, modeli za mfululizo wa o), tumia `max_output_tokens=4096` au zaidi — si 50–1000. Modeli hutumia tokeni za reasoning ndani kabla ya kutoa matokeo yanayoonekana; vikomo vidogo mno husababisha majibu yaliyokatizwa au tupu.
9. **Modeli za mfululizo wa o `max_completion_tokens`**: Ikiwa msimbo asilia ulitumia `max_completion_tokens` (mahususi kwa Azure kwa modeli za mfululizo wa o), badilisha na `max_output_tokens`. Responses API haikubali `max_completion_tokens`.
10. **Modeli za mfululizo wa o `reasoning_effort`**: Ikiwa msimbo asilia unatumia `reasoning_effort` (chini/wastani/juu), ihamishe hadi `reasoning={"effort": "<value>"}` katika mwito wa Responses API.
11. **Kuchelewa kwa utiririshaji wa modeli za mfululizo wa o**: Modeli za mfululizo wa o hufanya reasoning ya ndani kabla ya kutoa matokeo. Wakati wa kutiririsha, tarajia kuchelewa zaidi kabla ya tukio la kwanza la `response.output_text.delta` . Hili ni la kawaida — modeli inafanya reasoning, haijakwama.
9. **`_azure_ad_token_provider` imeondolewa**: `AsyncOpenAI` / `OpenAI` hazina sifa ya `_azure_ad_token_provider` . Majaribio au msimbo unaofikia sifa hii utashindwa kwa `AttributeError`. Mtoa tokeni hupitishwa kama `api_key` na haiwezi kukaguliwa kwenye kitu cha mteja.
10. **Picha-fupi / faili za rejeleo**: Ikiwa mkusanyiko wa majaribio unatumia upimaji wa picha-fupi, **faili zote za** picha-fupi zilizo na miundo ya utiririshaji ya Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, na kadhalika,) lazima zisasishwe ili zilingane na muundo mpya wa Responses. Hili ni rahisi kusahaulika na husababisha madai ya picha-fupi kushindwa.
11. **Njia ya monkeypatch ya mock**: Lengo la monkeypatch hubadilika kutoka `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (au `Responses.create` kwa hali ya ulandanishi). Kutumia njia ya zamani hakufanyi chochote kimyakimya — mock haitanasa mwito, na majaribio yatafikia API halisi au kushindwa.
12. **`input` si `messages`**: Vitendaji vya mock lazima visome `kwargs.get("input")` si `kwargs.get("messages")`. Responses API hutumia `input` kwa historia ya mazungumzo.
13. **Majina ya vigezo vya mazingira**: Azure Identity SDK hutumia `AZURE_CLIENT_ID` (si `AZURE_OPENAI_CLIENT_ID`) kwa `ManagedIdentityCredential(client_id=...)`. Badilisha majina katika majaribio, `.env` faili, mipangilio ya programu na miundombinu ya Bicep/.
14. **`max_output_tokens` kiwango cha chini ni 16**: Azure OpenAI hukataa thamani zilizo chini ya 16 kwa `400 integer_below_min_value`. Tumia `50` kwa majaribio ya haraka, `1000`+ kwa mazingira ya uzalishaji. Ya zamani `max_tokens` haikuwa na kiwango cha chini kama hicho.
15. **`tenant_id` kwa `AzureDeveloperCliCredential`**: Wakati rasilimali ya Azure OpenAI iko kwenye tenant tofauti, **lazima** uipitishe `tenant_id` waziwazi — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Bila kufanya hivyo, kitambulisho hutumia tenant isiyo sahihi kimyakimya na kurejesha `401`.
16. **Vikomo vya kiwango hujitokeza kwa namna tofauti katika utiririshaji**: Kwa Chat Completions, hitilafu ya 429 kwa kawaida ilizuia mtiririko kuanza. Katika utiririshaji wa Responses API, hitilafu ya 429 inaweza kutokea **katikati ya utiririshaji** — kijenzi cha async iterator hutupa hitilafu. Funga kila mara kitanzi cha utiririshaji ndani ya `try/except` na utoe mstari wa JSON wa hitilafu ili kiolesura cha mbele kiushughulikie ipasavyo.
17. **Ushughulikiaji wa hitilafu za utiririshaji ni wa lazima kwa programu za wavuti**: Muundo wa `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ni muhimu sana. Bila huo, mtiririko wa SSE/wa JSONL hufa kimyakimya panapotokea hitilafu yoyote upande wa seva, na kiolesura cha mbele huganda.
18. **Ufafanuzi wa zana lazima utumie umbizo tambarare**: Responses API inatarajia `{"type": "function", "name": ..., "parameters": ...}` — si umbizo la Chat Completions lililopachikwa `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Hili ndilo kosa la kawaida zaidi la uhamishaji kwenye msimbo wa miito ya vitendaji.
19. **`pydantic_function_tool()` haliendani**: Kisaidizi cha `openai.pydantic_function_tool()` bado huzalisha umbizo la zamani lililopachikwa. Usikitumie na `responses.create()`. Bainisha schema za zana wewe mwenyewe au ufanye matokeo yawe tambarare.
20. **Matokeo ya zana hutumia `function_call_output`, si `role: tool`**: Baada ya kutekeleza zana, ongeza `{"type": "function_call_output", "call_id": ..., "output": ...}` — si `{"role": "tool", "tool_call_id": ..., "content": ...}`. Kwa ombi la zana la assistant, tumia `messages.extend(response.output)` — si `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` inahitajika `required` + `additionalProperties: false`**: Unapotumia `strict: true` kwenye zana, kila sifa lazima iorodheshwe katika `required` array na `additionalProperties` lazima iwe `false`. Kukosa mojawapo husababisha hitilafu ya 400.
22. **Vitambulisho vya miito ya chaguo za kukokotoa vina viambishi awali maalum**: Unapotoa `function_call` vipengee vya few-shot katika `input`sehemu ya `id` lazima ianze na `fc_` na sehemu ya `call_id` lazima ianze na `call_` (kwa mfano, `"id": "fc_example1", "call_id": "call_example1"`). Kutumia kiambishi awali cha zamani cha Chat Completions kwa `call_` kunakataliwa. `id` kunakataliwa.
23. **GitHub Models haitumii Responses API**: Ikiwa programu ina njia ya msimbo ya GitHub Models (`base_url` inayoelekeza kwenye `models.github.ai` au `models.inference.ai.azure.com`), iondoe kabisa. Hakuna njia ya kuhamia — badili utumie Azure OpenAI, OpenAI, au endpoint ya ndani inayooana.
24. **Muundo wa mwili wa hitilafu ya kichujio cha maudhui umebadilika**: Hitilafu za Chat Completions zilitumia `error.body["innererror"]["content_filter_result"]` (umoja). Hitilafu za Responses API hutumia `error.body["content_filters"][0]["content_filter_results"]` (wingi, ndani ya array). Kitufe cha `innererror` hakipo tena. Msimbo unaofikia moja kwa moja `innererror` utasababisha hitilafu ya `KeyError` wakati wa utekelezaji — hili ni rahisi kukosa unapohamia kwa kuwa hujitokeza tu kichujio cha maudhui kinapowashwa. Tafuta kila mara `innererror` wakati wa uhamishaji.
25. **Miito ghafi ya HTTP inahitaji URL + mwili kuandikwa upya**: Programu zinazopiga Azure OpenAI REST moja kwa moja (kupitia `requests`, `httpx`, `aiohttp`) kwa kutumia `/openai/deployments/{name}/chat/completions?api-version=...` lazima zibadilishe na kutumia `/openai/v1/responses`. Mwili wa ombi hutumia `input` badala ya `messages`unahitaji `max_output_tokens` na `store`, na kigezo cha `api-version` query huondolewa. Maandishi ya mwili wa jibu yako kwenye `output[0].content[0].text` — **si** `output_text`, ambalo ni sifa ya urahisishaji ya SDK lisilopatikana kwenye JSON ghafi ya REST.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->