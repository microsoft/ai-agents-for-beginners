# Unda wakala katika Microsoft Foundry

Katika zoezi hili, unaunda wakala wa prompt katika mradi wa Microsoft Foundry na kumjaribu kwa maelezo ya kubuni kuhusu safari za ndege. Foundry huhifadhi toleo la modeli, maagizo na zana, kisha huendesha mzunguko wa wakala wa prompt unapouanzisha. Zoezi hili haliunganishi na shirika halisi la ndege wala kuweka nafasi za safari za ndege.

## Mahitaji ya awali

- Usajili wa Azure na mradi wa Microsoft Foundry wenye modeli ya mazungumzo iliyowekwa.
- Jukumu la **Foundry User** kwenye mradi. Fuata [Usanidi wa kozi](../00-course-setup/README.md) ili uingie na uthibitishe ufikiaji.
- Uwekaji wa modeli unaopatikana katika eneo la mradi wako. Miito ya modeli inaweza kusababisha gharama.

## Unda wakala wa prompt

1. Fungua [Microsoft Foundry](https://ai.azure.com) na uchague mradi wako.
2. Kwenye ukurasa wa nyumbani wa mradi, chini ya **Jenga wakala**, chagua **Unda wakala**.
3. Weka jina la kipekee la wakala, kama vile `flight-assistant-demo`.
4. Chagua modeli iliyowekwa.
5. Ongeza maagizo kama vile:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Chagua **Unda** ili kufungua uwanja wa majaribio wa wakala. Kagua na uhifadhi ufafanuzi wa wakala ukiombwa.

## Jaribu mazungumzo ya zamu nyingi

1. Uliza: `What time does Northstar 204 depart?`
2. Uliza swali la kufuatilia: `Which cities does it connect?`
3. Thibitisha kwamba wakala anajibu kulingana na maagizo ya kubuni na anaelewa swali la kufuatilia katika mazungumzo hayo hayo.

Wakala hana data ya safari za ndege ya wakati halisi. Majibu yake yanaonyesha jinsi wakala wa prompt unaotegemea maagizo unavyofanya kazi; si maelezo ya usafiri.

## Jaribu onyesho la kukagua la Microsoft Copilot harness

Microsoft Copilot harness ni mazingira ya hiari ya uendeshaji kwa **wakala mpya wa prompt**, wala si aina tofauti ya wakala. Ili kuijaribu kwenye tovuti, unda wakala mwingine wa prompt na uchague **Tumia Microsoft Copilot harness** wakati wa kuunda. Huwezi kubadilisha wakala uliopo ili utumie mazingira haya ya uendeshaji katika onyesho la kukagua la sasa.

Mradi lazima uwe katika eneo linalotumika na uwe na modeli inayounga mkono hoja na miito ya zana. Onyesho la kukagua huwezesha zana za nafasi ya kazi zilizotengwa kwa chaguomsingi, kulingana na sera ya huduma na shirika. Jaribu kwa data ya kubuni, angalia vikwazo vya onyesho la kukagua katika [mwongozo wa Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), na usitumie onyesho hili la kukagua kwa mizigo ya kazi ya uzalishaji.

Kwa njia ya SDK, tazama [mfano wa prompt-agent harness unaoweza kuendeshwa](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Huunda wakala mwenye jina la kipekee, humwita kupitia mwisho wa Responses unaohusishwa na wakala na kuondoa mazungumzo na wakala.

## Chagua wakala mwenyeji unapohitaji msimbo wako mwenyewe

Wakala mwenyeji ni njia tofauti ya uwekaji: unatoa msimbo wa programu na mfumo wake, na Foundry huendesha huduma inayotokana. Uwekaji unahitaji ruhusa za ziada za mradi na usanidi wa huduma; ufafanuzi wa wakala wa prompt au wakala wa ndani `ResponsesHostServer` peke yake hauweki msimbo.

Fuata mwongozo wa sasa wa [haraka wa wakala mwenyeji](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) na [mfano wa Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Unaeleza ruhusa za mradi, mahitaji ya awali ya modeli na ufuatiliaji, uwekaji, uanzishaji na usafishaji. Kwa tofauti kati ya mawakala wa mfumo wa ndani na mawakala waliowekwa, tazama [Somo la 16](../16-deploying-scalable-agents/README.md).

## Safisha

Futa wakala wa onyesho uliouunda pekee ikiwa huhitaji tena. Hifadhi mradi ulioshirikiwa na uwekaji wa modeli ikiwa vinatumiwa na masomo au wanafunzi wengine. Mfano wa SDK harness huondoa kiotomatiki toleo na mazungumzo iliyounda.

## Usomaji zaidi

- [Unda wakala wa prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Mawakala wa prompt katika Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Tumia Microsoft Copilot harness pamoja na mawakala wa prompt (onyesho la kukagua)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Weka wakala mwenyeji](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Udhibiti wa ufikiaji unaotegemea majukumu wa Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->