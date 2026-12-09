# Unda wakala katika Microsoft Foundry

Katika zoezi hili, utaunda wakala wa prompt katika mradi wa Microsoft Foundry na kuujaribu kwa kutumia taarifa za kubuni kuhusu safari za ndege. Foundry huhifadhi toleo la modeli, maagizo na zana, kisha huendesha mzunguko wa wakala wa prompt unapomwita. Zoezi hili haliunganishi na shirika halisi la ndege wala kuweka nafasi za ndege.

## Mahitaji ya awali

- Usajili wa Azure na mradi wa Microsoft Foundry wenye modeli ya mazungumzo iliyowekwa.
- Jukumu la **Foundry User** kwenye mradi. Fuata [Usanidi wa kozi](../00-course-setup/README.md) ili uingie na uthibitishe ufikiaji.
- Uwekaji wa modeli unaopatikana katika eneo la mradi wako. Matumizi ya modeli yanaweza kutozwa.

## Unda wakala wa prompt

1. Fungua [Microsoft Foundry](https://ai.azure.com) na uchague mradi wako.
2. Kwenye ukurasa wa nyumbani wa mradi, chini ya **Unda wakala**, chagua **Unda wakala**.
3. Weka jina la kipekee la wakala, kama vile `flight-assistant-demo`.
4. Chagua modeli iliyowekwa.
5. Ongeza maagizo kama vile:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Chagua **Unda** ili ufungue uwanja wa majaribio wa wakala. Kagua na uhifadhi ufafanuzi wa wakala ukitakiwa.

## Jaribu mazungumzo ya zamu nyingi

1. Uliza: `What time does Northstar 204 depart?`
2. Uliza swali la kufuatilia: `Which cities does it connect?`
3. Thibitisha kuwa wakala anajibu kulingana na maagizo ya kubuni na anaelewa swali la kufuatilia katika mazungumzo hayo hayo.

Wakala hana data ya safari za ndege ya wakati halisi. Majibu yake yanaonyesha jinsi wakala wa prompt unaotegemea maagizo unavyofanya kazi; si taarifa za usafiri.

## Jaribu onyesho la kuchungulia la Microsoft Copilot harness

Microsoft Copilot harness ni mazingira ya hiari ya uendeshaji kwa **wakala mpya wa prompt**, si aina tofauti ya wakala. Ili kuijaribu kwenye tovuti ya usimamizi, unda wakala mwingine wa prompt na uchague **Tumia Microsoft Copilot harness** wakati wa kuunda. Katika onyesho la kuchungulia la sasa, huwezi kubadilisha wakala uliopo utumie mazingira haya ya uendeshaji.

Mradi lazima uwe katika eneo linalotumika na uwe na modeli inayotumia uwezo wa kufikiri na kuita zana. Kwa chaguo-msingi, onyesho la kuchungulia huwasha zana za nafasi ya kazi iliyotengwa, kwa kutegemea sera za huduma na shirika. Jaribu kwa kutumia data ya kubuni, angalia vikwazo vya onyesho la kuchungulia katika [mwongozo wa Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), na usitumie onyesho hili la kuchungulia kwa mzigo wa kazi wa uzalishaji.

Kwa njia ya SDK, tazama [sampuli ya harness ya wakala wa prompt inayoweza kuendeshwa](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Inaunda wakala mwenye jina la kipekee, humwita kupitia sehemu ya mwisho ya Responses inayohusu wakala, na kuondoa mazungumzo na wakala.

## Chagua wakala mwenyeji unapohitaji msimbo wako mwenyewe

Wakala mwenyeji ni njia tofauti ya uwekaji: unatoa msimbo wa programu na mfumo wa uundaji, na Foundry huendesha huduma inayotokana na hivyo. Uwekaji unahitaji ruhusa za ziada za mradi na usanidi wa huduma; ufafanuzi wa wakala wa prompt au `ResponsesHostServer` ya ndani pekee hauweki msimbo.

Fuata [mwongozo wa haraka wa sasa wa wakala mwenyeji](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) na [sampuli yake ya Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Inaeleza ruhusa za mradi, mahitaji ya awali ya modeli na ufuatiliaji, uwekaji, uombaji na usafishaji. Kwa tofauti kati ya mawakala wa mfumo wa uundaji wa ndani na mawakala waliowekwa, tazama [Somo la 16](../16-deploying-scalable-agents/README.md).

## Safisha

Futa wakala wa onyesho pekee uliyouunda ikiwa humhitaji tena. Hifadhi mradi unaoshirikiwa na uwekaji wa modeli ikiwa vinatumiwa na masomo au wanafunzi wengine. Sampuli ya SDK harness huondoa kiotomatiki toleo na mazungumzo iliyounda.

## Usomaji zaidi

- [Unda wakala wa prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Mawakala wa prompt katika Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Tumia Microsoft Copilot harness pamoja na mawakala wa prompt (hakikisho)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Weka wakala mwenyeji](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Udhibiti wa ufikiaji kulingana na jukumu katika Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->