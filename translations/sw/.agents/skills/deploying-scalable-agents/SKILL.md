---
name: deploying-scalable-agents
license: MIT
---
# Kupeleka Ajenti Zinazoweza Kuongezeka Kwa Urahisi kwa kutumia Microsoft Foundry

> Ujuzi wa ziada kwa [Somo la 16 – Kupeleka Ajenti Zinazoweza Kuongezeka Kwa Urahisi](../../../16-deploying-scalable-agents/README.md).
> Utumie kumsaidia mwanafunzi kuhamisha ajenti kutoka mfano wa awali hadi upelekaji wa
> uzalishaji unaoweza kuongezeka kwa urahisi na unaoonekana. Egemeza kila pendekezo kwenye maudhui
> ya somo na daftari linaloweza kuendeshwa; usibuni API za Foundry.

## Vichochezi

Washa ujuzi huu mwanafunzi anapotaka:
- Kupeleka ajenti kwenye Microsoft Foundry kama **ajenti mwenyeji** na kuifanya iwe na matoleo/ione keki.
- Kuchagua kati ya mifumo ya upelekaji ya **mwenyeji mteja, ajenti mwenyeji, na mtiririko wa kazi wa ajenti**.
- Kuongeza **uelekezaji wa modeli**, **uhifadhi wa majibu kwenye akiba**, au **uendeshaji sambamba wenye mipaka** ili kudhibiti muda wa kusubiri na gharama.
- Kuongeza **kizuizi cha tathmini** ili toleo baya la ajenti lisiweze kutolewa.
- Kuongeza hatua ya **idhini ya binadamu kwenye mchakato** kwa vitendo vyenye hatari kubwa.
- Kuweka kifuatiliaji cha **OpenTelemetry** kwenye ajenti kwa ajili ya uonekano katika uzalishaji.
- **Kujaribu kwa haraka** ajenti iliyowekwa ili iwe kizuizi cha haraka baada ya upelekaji.

## Mfano mkuu wa kufikiri

Ajenti ya uzalishaji kwa kiasi kikubwa ni kiunzi cha uendeshaji *kinachozunguka* modeli (~80%),
si modeli yenyewe. Linganisha kila pendekezo na mojawapo ya masuala haya:

| Suala | Mfano wa awali → Uzalishaji |
|---------|------------------------|
| Uenyeji | daftari → huduma mwenyeji yenye matoleo |
| Utambulisho | yako `az login` → utambulisho unaosimamiwa + RBAC yenye wigo maalum |
| Hali | katika kumbukumbu → hifadhi ya nje ya nyuzi/kumbukumbu |
| Hitilafu | ufuatiliaji wa hitilafu → majaribio tena, njia mbadala, arifa |
| Gharama | "senti chache" → inafuatiliwa, inaelekezwa, inawekwa kwenye akiba, inawekewa bajeti |
| Ubora | kutazama tu → kizuizi cha tathmini kiotomatiki |
| Uaminifu | unaidhinisha → sera + binadamu kwenye mchakato |

## Mifumo ya upelekaji (chagua mmoja, au changanya)

1. **Mwenyeji mteja** — mzunguko wa kufanya hoja huendeshwa katika mchakato wako. Udhibiti wa juu zaidi; unasimamia kuongeza uwezo na hali.
2. **Ajenti mwenyeji (Foundry Agent Service)** — Foundry huandaa mzunguko, huhifadhi nyuzi, hutekeleza RBAC/usalama wa maudhui, na huonyesha ajenti kwenye tovuti ya usimamizi. Udhibiti mdogo, shughuli za uendeshaji chache zaidi.
3. **Mtiririko wa kazi wa ajenti** — ajenti/zana nyingi huunganishwa kuwa grafu yenye matawi, nodi za idhini na vituo vya ukaguzi vinavyohifadhiwa.

## Mzunguko wa maisha (mzunguko unaowezesha kutoa ajenti)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Tathmini ya nje ya mtandao ni kizuizi, si jambo la kufikiria baadaye** — toleo halitolewi
isipokuwa lipite kiwango kinachohitajika. Uonekano wa mtandaoni hurudisha hitilafu halisi
kwenye seti ya majaribio ya nje ya mtandao.

## Njia za kuongeza uwezo na kudhibiti gharama (kwa mpangilio wa kipaumbele)

1. **Chagua ukubwa unaofaa wa modeli** — tumia modeli ndogo zaidi inayopita kizuizi cha tathmini.
2. **Elekeza kulingana na uchangamano** — modeli ndogo/ya haraka kwa maombi rahisi, modeli kubwa kwa ufanyaji hoja halisi (ainishaji wa kujitengenezea au Foundry Model Router).
3. **Weka akiba** — toa majibu kwa maombi yanayokaribiana sana bila kuita modeli.
4. **Muundo usiotegemea hali + uendeshaji sambamba wenye mipaka** — hamishia hali kwenye hifadhi ya nje; jaribu tena kwa kuchelewesha kunakoongezeka.

## Miundo muhimu ya kunakili

Mwelekeze mwanafunzi kwenye hizi kutoka kwenye daftari
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Kishughulikiaji cha ombi**: hifadhi ya akiba → elekeza kulingana na uchangamano → sehemu ya ufuatiliaji → endesha → hifadhi ya akiba.
- **Kizuizi cha tathmini**: pima seti ya majaribio ya nje ya mtandao; rudisha `pass_rate >= threshold` na peleka tu ikiwa ni kweli.
- **Idhini ya binadamu**: `@tool(approval_mode="always_require")` kwa vitendo kama vile kurejesha kiasi kikubwa cha fedha.
- **Ufuatiliaji**: funga kila ombi ndani ya `tracer.start_as_current_span(...)` na weka sifa kama vile `routed.model`, `customer.id`.

## Kujaribu ajenti iliyowekwa

Baada ya upelekaji, hakikisha kwamba sehemu ya mwisho inajibu kweli (upelekaji wenye alama ya kijani bado unaweza
kunyamaza). Tumia kitendo cha [Jaribio la Haraka la AI](https://github.com/marketplace/actions/ai-smoke-test)
kupitia [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
pamoja na katalogi iliyo katika [`tests/`](../../../tests/README.md). Kioneshaji hutuma kila
kidokezo kwa POST kwenda `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
na hukagua maandishi ya jibu. Tumia **Foundry Agent Consumer** kwenye ajenti, au
kwenye mradi kwa ajenti nyingi. Omba tokeni ya hadhira ya Foundry.

Weka vizuizi kwa tabaka: **jaribio la haraka** (inafikiwa/inajibu, kila upelekaji) → **tathmini ya nje ya
mtandao** (inatosha kutolewa, kabla ya kupandishwa daraja) → **tathmini ya mtandaoni** (inafanya
kazi vipi kwenye matumizi halisi, mfululizo).

## Vidhibiti vya biashara

- **RBAC**: ipa kila ajenti mwenyeji utambulisho unaosimamiwa wenye ruhusa za kiwango cha chini zaidi.
- **MCP katika uzalishaji**: chukulia kila seva ya MCP kama mpaka usioaminika — bana toleo, punguza wigo wa utambulisho wake, thibitisha matokeo, punguza kiwango cha maombi, usifichue siri kamwe.

## Vizuizi vya msaidizi

- Pendelea muundo sanifu wa `FoundryChatClient(...)` + `provider.as_agent(...)` unaotumika katika kozi nzima.
- Usiahidi matokeo ya Azure ya moja kwa moja ambayo hujayathibitisha; pendekeza mtiririko wa kazi wa jaribio la haraka ili kuthibitisha upelekaji.
- Unganisha ushauri kuhusu tathmini na gharama: tathmini huweka kiwango cha chini cha ubora, uelekezaji/uhifadhi wa akiba huweka gharama karibu na kiwango hicho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->