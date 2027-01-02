# Mfano wa Seva ya Github MCP

## Maelezo

Hii ilikuwa onyesho lililoundwa kwa ajili ya Hackathon ya Mawakala wa AI iliyoandaliwa kupitia Microsoft Reactor.

Zana hii hutumika kupendekeza miradi ya hackathon kulingana na hazina za Github za mtumiaji.
Hili hufanywa kwa:

1. **Wakala wa Github** - Kutumia Seva ya Github MCP kupata hazina na maelezo kuhusu hazina hizo.
2. **Wakala wa Hackathon** - Huchukua data kutoka kwa Wakala wa Github na kubuni mawazo bunifu ya miradi ya hackathon kulingana na miradi, lugha zinazotumiwa na mtumiaji na maeneo ya mradi ya hackathon ya Mawakala wa AI.
3. **Wakala wa Matukio** - Kulingana na pendekezo la wakala wa hackathon, wakala wa matukio atapendekeza matukio husika kutoka mfululizo wa Hackathon ya Mawakala wa AI.
## Kuendesha msimbo 

### Sakinisha vitegemezi

Kiolesura hiki cha hiari cha Chainlit hutumia muunganisho wa MCP uliojengewa ndani wa Chainlit. Chainlit
2.12.0 kwa sasa inahitaji `mcp<2`, ilhali mifano mingine ya MCP ya kozi hutumia
MCP SDK 2.3.0. Hifadhi onyesho hili katika mazingira yake ya pekee ya mtandaoni:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Vigezo vya Mazingira

Onyesho hili hutumia Microsoft Agent Framework, Azure OpenAI Service, Seva ya Github MCP na Azure AI Search.

Hakikisha kuwa umeweka vigezo sahihi vya mazingira ili kutumia zana hizi:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Kuendesha Seva ya Chainlit

Ili kuunganisha kwenye seva ya MCP, onyesho hili hutumia Chainlit kama kiolesura cha mazungumzo. 

Ili kuendesha seva, tumia amri ifuatayo kwenye terminal yako:

```bash
chainlit run app.py -w
```

Hii inapaswa kuanzisha seva yako ya Chainlit kwenye `localhost:8000` na pia kujaza Fahirisi yako ya Azure AI Search kwa `event-descriptions.md` maudhui. 

## Kuunganisha kwenye Seva ya MCP

Ili kuunganisha kwenye Seva ya Github MCP, chagua ikoni ya "plug" chini ya kisanduku cha mazungumzo cha "Andika ujumbe wako hapa..":

![Unganisha MCP](../../../../../translated_images/sw/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Kutoka hapo unaweza kubofya "Unganisha MCP" ili kuongeza amri ya kuunganisha kwenye Seva ya Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Badilisha "[YOUR PERSONAL ACCESS TOKEN]" kwa Tokeni yako halisi ya Ufikiaji Binafsi. 

Baada ya kuunganisha, unapaswa kuona (1) karibu na ikoni ya plug ili kuthibitisha kuwa imeunganishwa. Ikiwa sivyo, jaribu kuwasha upya seva ya chainlit kwa kutumia `chainlit run app.py -w`.

## Kutumia Onyesho 

Ili kuanzisha mtiririko wa kazi wa wakala wa kupendekeza miradi ya hackathon, unaweza kuandika ujumbe kama: 

"Pendekeza miradi ya hackathon kwa mtumiaji wa Github koreyspace"

Wakala wa Kipanga Njia atachanganua ombi lako na kubaini mchanganyiko upi wa mawakala (GitHub, Hackathon, na Matukio) unafaa zaidi kushughulikia swali lako. Mawakala hushirikiana kutoa mapendekezo ya kina kulingana na uchanganuzi wa hazina za GitHub, ubunifu wa mawazo ya miradi na matukio husika ya teknolojia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->