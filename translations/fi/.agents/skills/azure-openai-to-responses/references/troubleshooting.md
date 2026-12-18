# Vianmääritys, riskitaulukko ja sudenkuopat

## 400-virheiden vianmääritys

| Virhe | Korjaus |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Työkalun määrittely käyttää vanhaa Chat Completions -sisäkkäismuotoa | Litistä muodosta `{"type": "function", "function": {"name": ...}}` muotoon `{"type": "function", "name": ..., "parameters": ...}` — nimi, kuvaus ja parametrit ylimmälle tasolle |
| `unknown_parameter: input[N].tool_calls` | Monen vuoron työkalutulokset käyttävät vanhaa Chat Completions -muotoa | Korvaa `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` arvolla `response.output` kohteet + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` työkalu puuttuu `required` taulukko | Kun `strict: true`, kaikki ominaisuudet on lueteltava kohteessa `required` ja `additionalProperties: false` on asetettava |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` työkalu puuttuu `additionalProperties: false` | Lisää `"additionalProperties": false` parametriobjektiin |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Muutaman esimerkin function_call tunnuksen etuliite on väärä | Funktiokutsujen tunnusten on alettava etuliitteellä `fc_` (esim. `fc_example1`), ei etuliitteellä `call_` |
| `missing_required_parameter: text.format.name` | Lisää `"name"` avain format-sanakirjaan (esim. `"name": "Output"`) |
| `invalid_type: text.format` | Varmista, että `text.format` on sanakirja, jossa on `type`, `name`, `strict`, `schema` avaimet — ei merkkijono |
| `invalid input content type` | Käytä `input_text`/`output_text` sisältötyyppejä Chat-muotojen sijaan `text` |
| `invalid input content type` (kuva) | Kuvan sisältö käyttää edelleen `"type": "image_url"` | Muuta muotoon `"type": "input_image"` |
| `Expected object, got string` kohteessa `image_url` | `image_url` on edelleen sisäkkäinen objekti `{"url": "..."}` | Litistä tavalliseksi merkkijonoksi: `"image_url": "https://..."` tai `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` kohteelle `max_output_tokens` | Vähimmäisarvo on **16** Azure OpenAI:ssa. Käytä testeissä vähintään arvoa 50 ja tuotannossa vähintään arvoa 1000. |
| `429 Too Many Requests` suoratoiston aikana | Rajoita nopeutta. Kääri suoratoisto kohteeseen `try/except`, välitä virhe JSON-muodossa käyttöliittymälle ja toteuta viiveellä tehtävät uudelleenyritykset/uudelleenyritys. |
| `KeyError: 'innererror'` sisältösuodatinvirheen yhteydessä | Sisältösuodatinvirheen vastausrakenne muuttui Responses API:ssa | Chat Completions käytti muotoa `error.body["innererror"]["content_filter_result"]`; Responses API käyttää muotoa `error.body["content_filters"][0]["content_filter_results"]` (monikossa taulukon sisällä). Päivitä kaikki `innererror` käyttökohteet. |

---

## Siirtymän riskitaulukko

| Oire | Todennäköinen virhe | Korjaus |
|---------|---------------|-----|
| Tyhjä `output_text` / katkennut vastaus | `max_output_tokens` liian pieni päättelymalleille | Aseta arvoksi `max_output_tokens=1000` tai suurempi — päättelytokenit lasketaan mukaan rajaan |
| `400 invalid_type: text.format` | Välitetty `response_format` merkkijono arvon `text.format` sijaan | Käytä arvoa `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` kohteessa `/openai/v1/responses` | Väärä `base_url` — puuttuva pääte `/openai/v1/` pääte | Varmista, että arvo on `base_url=f"{endpoint}/openai/v1/"` (ja päättyy vinoviivaan) |
| `401 Unauthorized` vaihtamisen jälkeen `OpenAI()` | `api_key` ei ole asetettu tai token-palveluntarjoajaa ei välitetä oikein | EntraID:lle: `api_key=token_provider` (kutsuttava kohde). API-avaimelle: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Malli palauttaa `deployment not found` | `model` parametri ei vastaa Azure-käyttöönoton nimeäsi | Käytä arvoa `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — tämä on käyttöönoton nimi, ei mallin nimi |
| `json.loads(resp.output_text)` aiheuttaa virheen `JSONDecodeError` | skeemaa ei valvota tai malli ei tue strict JSON -muotoa | Varmista, että `"strict": True` on skeemassa ja tarkista, että malli tukee jäsenneltyä tulostetta |
| Suoratoisto ei tuota `delta` tapahtumia | Tarkistetaan väärää tapahtumatyyppiä | Suodata arvon `event.type == "response.output_text.delta"`perusteella, älä Chatin arvon `chat.completion.chunk` |
| `400` virhe kuvan syötteessä siirtymän jälkeen | Kuvan sisältötyyppiä ei ole päivitetty | Muuta `"type": "image_url"` → `"type": "input_image"` ja litistä `"image_url": {"url": "..."}` → `"image_url": "..."` (tavalliseksi merkkijonoksi) |
| Työkalukutsut jäävät ikuiseen silmukkaan | Työkalun tulos puuttuu jatkopyynnöstä `input` | Lisää työkalun suorittamisen jälkeen `{"type": "function_call_output", "call_id": ..., "output": ...}` kohde arvoon `input` seuraavassa pyynnössä |
| `temperature` virhe GPT-5- tai o-sarjan mallien kanssa | Eksplisiittinen `temperature` arvo, joka ei ole 1 | Poista `temperature` tai aseta arvoksi `1` GPT-5- ja o-sarjan malleissa (o1, o3-mini, o3, o4-mini) |
| `top_p` virhe o-sarjan mallien kanssa | `top_p` ei tuettu | Poista `top_p` o-sarjan malleja käytettäessä |
| `max_completion_tokens` ei tunnisteta | Käytössä on Azure-kohtainen parametri | Korvaa `max_completion_tokens` arvolla `max_output_tokens`. Aseta arvoksi vähintään 4096 o-sarjan malleille (päättelytokenit lasketaan mukaan rajaan). |
| Tyhjä/o-sarjan mallin tuloste on katkennut | `max_output_tokens` liian pieni | O-sarja käyttää sisäisesti päättelytokeneita. Aseta arvoksi `max_output_tokens=4096` tai suurempi — ei 500–1000. |
| `400 integer_below_min_value` kohteelle `max_output_tokens` | Arvo on alle 16 | Azure OpenAI vaatii vähintään arvon `max_output_tokens >= 16`. Käytä testiajoissa vähintään arvoa 50 ja tuotannossa vähintään arvoa 1000. |
| `429 Too Many Requests` suoratoiston aikana | Azure OpenAI rajoittaa nopeutta | Suoratoisto katkeaa hiljaa ilman virheenkäsittelyä. Kääri aina `async for event in await coroutine:` kohteeseen `try/except` ja välitä `{"error": str(e)}` käyttöliittymälle. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Väärä vuokraaja tai et ole kirjautunut sisään | Välitä `tenant_id=os.getenv("AZURE_TENANT_ID")` eksplisiittisesti. Suorita `azd auth login --tenant <tenant-id>` paikallisesti. |
| `404 Not Found` käytettäessä GitHub Modelsia (`models.github.ai`) | GitHub Models ei tue Responses API:a | Poista GitHub Models -koodipolku kokonaan. Käytä Azure OpenAIa, OpenAIta tai yhteensopivaa paikallista päätepistettä (esim. Ollamaa, jossa on Responses-tuki). |
| MAF `OpenAIChatCompletionClient` käyttää edelleen Chat Completionsia | Käytössä on vanha MAF-asiakasversiossa 1.0.0+ | MAF 1.0.0+:ssa `OpenAIChatClient` käyttää oletusarvoisesti Responses API:a. Korvaa `OpenAIChatCompletionClient` arvolla `OpenAIChatClient`. Päivitä ennen versiota 1.0.0 käyttämäsi versio muotoon `agent-framework-openai>=1.0.0`. |
| LangChain-agentti palauttaa tyhjän tuloksen tai epäonnistuu työkalukutsujen yhteydessä | `ChatOpenAI` ei käytä Responses API:a | Lisää `use_responses_api=True` kohteeseen `ChatOpenAI(...)`. Muuta myös `.content` → `.text` vastausviesteissä. |
| `KeyError: 'innererror'` sisältösuodatinvirheen käsittelijässä | Virheen vastausrakenne muuttui Responses API:ssa | Päivitä `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` kääre on poistettu; sisältösuodattimen tiedot ovat nyt ylimmän tason `content_filters` taulukossa, jonka alkiot sisältävät `content_filter_results` (monikkomuodon) kunkin alkion sisällä. |
| Suora HTTP-kutsu kohteeseen `/openai/deployments/.../chat/completions` palauttaa 404-virheen | Vanha Chat Completions -REST-päätepiste | Päivitä URL-osoite muotoon `/openai/v1/responses`. Muuta pyynnön runkoa: `messages` → `input`, lisää `max_output_tokens` + `store: false`, poista `api-version` kyselyparametri. Muuta vastauksen jäsentämistä: `choices[0].message.content` → `output[0].content[0].text` (huomaa: `output_text` on SDK:n apuominaisuus, jota ei ole raakamuotoisessa REST-JSONissa). |

---

## Sudenkuopat

1. Jos käytit aiemmin Chat Completionsia keskustelutilan hallintaan, hallitse tilaa itse eksplisiittisesti Responsesin avulla.
2. Suosi arvoa `max_output_tokens` vanhan arvon sijaan `max_tokens`.
3. Kun siirryt käyttämään kohdetta `gpt-5`, varmista, että `temperature` ei ole määritetty tai sen arvoksi on asetettu `1`.
4. Korvaa Chat `content[].type: "text"` Responsesilla `content[].type: "input_text"` käyttäjän/ja järjestelmän syötteissä.
5. Kohteelle `text.format`anna kelvollinen sanakirja (esim. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), älä tavallista merkkijonoa.
6. Parametri `seed` ei ole tuettu Responsesissa; poista se pyynnöistä.
7. **Päättely**: Sisällytä vain `reasoning` jos alkuperäinen koodi käytti sitä jo. Älä lisää parametria `reasoning` API-kutsuihin, joissa sitä ei ollut — monet päättelyä käyttämättömät mallit eivät tue tätä parametria.
8. **`max_output_tokens` koon määrittäminen**: Päättelymalleissa (GPT-5-mini, GPT-5, o-sarja)käytä arvoa `max_output_tokens=4096` tai suurempaa — älä 50–1000. Malli käyttää sisäisesti päättelytokeneita ennen näkyvän tulosteen luomista; liian pienet rajat aiheuttavat katkenneita tai tyhjiä vastauksia.
9. **O-sarja `max_completion_tokens`**: Jos alkuperäinen koodi käytti arvoa `max_completion_tokens` (o-sarjalle Azure-kohtaisena), korvaa se arvolla `max_output_tokens`. Responses API ei hyväksy arvoa `max_completion_tokens`.
10. **O-sarjan mallit `reasoning_effort`**: Jos alkuperäinen koodi käyttää arvoa `reasoning_effort` (low/medium/high), siirrä se kohteeseen `reasoning={"effort": "<value>"}` Responses API -kutsussa.
11. **O-sarjan suoratoiston viive**: O-sarjan mallit tekevät sisäistä päättelyä ennen tulosteen luomista. Suoratoistossa ensimmäisen tapahtuman saapumista on odotettava tavallista kauemmin `response.output_text.delta` tapahtuma. Tämä on normaalia — malli päättelee eikä ole jumissa.
9. **`_azure_ad_token_provider` on poistettu**: `AsyncOpenAI` / `OpenAI` ei ole `_azure_ad_token_provider` attribuuttia. Tätä attribuuttia käyttävät testit tai koodi epäonnistuvat virheeseen `AttributeError`. Token-palveluntarjoaja välitetään parametrina `api_key` eikä sitä voi tarkastella asiakasobjektista.
10. **Tilannevedosten / vertailutiedostot**: Jos testisarja käyttää tilannevedostestausta, **kaikki** Chat Completions -suoratoistomuotoja sisältävät tilannevedostiedostot (`choices[0]`, `content_filter_results`, `function_call`jne.) on päivitettävä uuteen Responses-muotoon. Tämä on helppo unohtaa, ja se aiheuttaa tilannevedosvertailujen epäonnistumisia.
11. **Mockin monkeypatch-polku**: Monkeypatch-kohde vaihtuu arvosta `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (tai `Responses.create` synkronisessa käytössä). Vanhan polun käyttäminen ei tee mitään — mock ei sieppaa kutsua, jolloin testit osuvat oikeaan API:in tai epäonnistuvat.
12. **`input` ei `messages`**: Mock-funktioiden on luettava arvo `kwargs.get("input")` eikä arvoa `kwargs.get("messages")`. Responses API käyttää `input` keskusteluhistoriana.
13. **Ympäristömuuttujan nimeäminen**: Azure Identity SDK käyttää arvoa `AZURE_CLIENT_ID` (ei arvoa `AZURE_OPENAI_CLIENT_ID`) kohteelle `ManagedIdentityCredential(client_id=...)`. Nimeä uudelleen testeissä, `.env` tiedostoissa, sovellusasetuksissa ja Bicep-/infrassa.
14. **`max_output_tokens` vähimmäisarvo on 16**: Azure OpenAI hylkää alle 16:n arvot virheellä `400 integer_below_min_value`. Käytä arvoa `50` testiajoissa ja arvoa `1000`+ tuotannossa. Vanhalle `max_tokens` ei ollut tällaista vähimmäisarvoa.
15. **`tenant_id` kohteelle `AzureDeveloperCliCredential`**: Kun Azure OpenAI -resurssi on eri vuokraajassa, sinun **on** välitettävä `tenant_id` eksplisiittisesti — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Muuten tunnistetiedot käyttävät huomaamatta väärää vuokraajaa ja palauttavat `401`.
16. **Nopeusrajoitukset ilmenevät suoratoistossa eri tavalla**: Chat Completionsin yhteydessä 429-virhe esti yleensä suoratoiston alkamisen. Responses API -suoratoistossa 429-virhe voi ilmetä **kesken suoratoiston** — asynkroninen iteraattori nostaa poikkeuksen. Kääri suoratoistosilmukka aina kohteeseen `try/except` ja välitä virhe JSON-rivinä, jotta käyttöliittymä voi käsitellä virheen hallitusti.
17. **Suoratoiston virheenkäsittely on verkkosovelluksissa välttämätöntä**: Malli `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` on ratkaisevan tärkeä. Ilman sitä SSE-/JSONL-virta katkeaa palvelinpuolen virheen sattuessa hiljaa, ja käyttöliittymä jää odottamaan.
18. **Työkalujen määrittelyissä on käytettävä litteää muotoa**: Responses API odottaa muotoa `{"type": "function", "name": ..., "parameters": ...}` — ei Chat Completionsin sisäkkäistä muotoa `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Tämä on yleisin siirtymävirhe funktiokutsuja käyttävässä koodissa.
19. **`pydantic_function_tool()` ei ole yhteensopiva**: Apuohjelma `openai.pydantic_function_tool()` tuottaa edelleen vanhan sisäkkäisen muodon. Älä käytä sitä yhdessä kohteen `responses.create()`kanssa. Määrittele työkalujen skeemat itse tai litistä tuloste.
20. **Työkalutuloksissa käytetään `function_call_output`, ei `role: tool`**: Työkalun suorittamisen jälkeen lisää `{"type": "function_call_output", "call_id": ..., "output": ...}` — älä `{"role": "tool", "tool_call_id": ..., "content": ...}`. Avustajan työkalupyyntöön käytä `messages.extend(response.output)` — älä manuaalista `{"role": "assistant", "tool_calls": [...]}` sanakirjaa.
21. **`strict: true` edellyttää `required` + `additionalProperties: false`**: Kun käytät `strict: true` työkalussa, jokainen ominaisuus on lueteltava `required` taulukossa, ja `additionalProperties` on oltava `false`. Jos jompikumpi puuttuu, seurauksena on 400-virhe.
22. **Funktiokutsujen tunnisteilla on tietyt etuliitteet**: Kun annat few-shot- `function_call` kohteita kohteessa `input`, `id` kentän on alettava merkkijonolla `fc_` ja `call_id` kentän on alettava merkkijonolla `call_` (esim. `"id": "fc_example1", "call_id": "call_example1"`). Vanhan Chat Completions `call_` etuliitteen käyttäminen `id` hylätään.
23. **GitHub Models ei tue Responses APIa**: Jos sovelluksessa on GitHub Models -koodipolku (`base_url` joka osoittaa kohteeseen `models.github.ai` tai `models.inference.ai.azure.com`), poista se kokonaan. Siirtymäpolkua ei ole — vaihda Azure OpenAIhin, OpenAIhin tai yhteensopivaan paikalliseen päätepisteeseen.
24. **Sisältösuodattimen virherungon rakenne on muuttunut**: Chat Completions -virheissä käytettiin `error.body["innererror"]["content_filter_result"]` (yksikkömuotoa). Responses API -virheissä käytetään `error.body["content_filters"][0]["content_filter_results"]` (monikkoa taulukon sisällä). `innererror` avainta ei enää ole. Koodi, joka käyttää suoraan `innererror` nostaa `KeyError` ajonaikaisen poikkeuksen — tämä on helppo ohittaa migraatiossa, sillä ongelma ilmenee vasta, kun sisältösuodatin todella laukeaa. Etsi aina `innererror` migraation aikana.
25. **Raakatason HTTP-kutsut vaativat URL-osoitteen ja rungon uudelleenkirjoituksen**: Sovellusten, jotka kutsuvat suoraan Azure OpenAI REST -rajapintaa (osoitteessa `requests`, `httpx`, `aiohttp`) käyttäen `/openai/deployments/{name}/chat/completions?api-version=...` on vaihdettava kohteeseen `/openai/v1/responses`Pyynnön rungossa käytetään `input` sijaan `messages`edellyttää `max_output_tokens` ja `store`, ja `api-version` kyselyparametri jätetään pois. Vastausrungon teksti löytyy kohdasta `output[0].content[0].text` — **ei** `output_text`, joka on SDK:n tarjoama kätevyysominaisuus, jota ei ole raakamuotoisessa REST JSONissa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->