---
name: deploying-scalable-agents
license: MIT
---
# Kusambaza Mawakala Wanaoweza Kupanuliwa kwa Microsoft Foundry

> Ujuzi saidizi wa [Somo la 16 – Kusambaza Mawakala Wanaoweza Kupanuliwa](../../../16-deploying-scalable-agents/README.md).
> Tumia kusaidia mwanafunzi kuhamisha wakala kutoka mfano wa awali hadi usambazaji unaoweza kupanuliwa na kuangaliwa
> katika mazingira ya uzalishaji. Weka kila pendekezo kwenye maudhui ya somo na
> daftari linaloweza kuendeshwa; usibuni API za Foundry.

## Vichochezi

Washa ujuzi huu mwanafunzi anapotaka:
- Kusambaza wakala kwenye Microsoft Foundry kama **wakala anayepangishwa** na kuuweka wenye matoleo/na unaoweza kuangaliwa.
- Kuchagua kati ya **mifumo ya usambazaji inayopangishwa na mteja, wakala anayepangishwa, na mtiririko wa kazi wa wakala** .
- Kuongeza **uelekezaji wa modeli**, **akiba ya majibu**, au **ulinganifu wa wakati mmoja wenye kikomo** ili kudhibiti ucheleweshaji na gharama.
- Kuongeza **kizuizi cha tathmini** ili toleo baya la wakala lisiweze kusambazwa.
- Kuongeza hatua ya **idhini ya binadamu katika mchakato** kwa vitendo vilivyo na hatari kubwa.
- Kuweka vifaa vya ufuatiliaji kwa wakala kwa kutumia **ufuatiliaji wa OpenTelemetry** ili kuuwezesha uangalizi katika mazingira ya uzalishaji.
- **Kufanya majaribio ya haraka** ya wakala aliyesambazwa kama kizuizi cha haraka baada ya usambazaji.

## Mfano mkuu wa kiakili

Wakala wa uzalishaji kwa kiasi kikubwa ni mifupa ya kiutendaji *inayozunguka* modeli (~80%),
si modeli yenyewe. Linganisha kila pendekezo na mojawapo ya masuala haya:

| Suala | Mfano wa awali → Uzalishaji |
|---------|------------------------|
| Upangishaji | daftari → huduma iliyopangishwa yenye matoleo |
| Utambulisho | wako `az login` → utambulisho unaodhibitiwa + RBAC yenye wigo maalum |
| Hali | kumbukumbu ya mazungumzo iliyo kwenye kumbukumbu ya muda mfupi → ya nje/hifadhi ya kumbukumbu |
| Hitilafu | ufuatiliaji wa hitilafu → majaribio upya, njia mbadala, arifa |
| Gharama | "senti chache" → hufuatiliwa, kuelekezwa, kuhifadhiwa akibani na kupangiwa bajeti |
| Ubora | kukagua kwa macho → kizuizi cha tathmini ya kiotomatiki |
| Uaminifu | unaidhinisha → sera + idhini ya binadamu katika mchakato |

## Mifumo ya usambazaji (chagua mmoja, au changanya)

1. **Inapangishwa na mteja** — mzunguko wa hoja huendeshwa katika mchakato wako. Udhibiti wa juu zaidi; jukumu la kuongeza uwezo ni lako/pamoja na hali.
2. **Wakala anayepangishwa (Huduma ya Wakala ya Foundry)** — Foundry hupangisha mzunguko, huhifadhi nyuzi za mazungumzo, hutekeleza RBAC/usalama wa maudhui, na huonyesha wakala kwenye tovuti ya usimamizi. Udhibiti mdogo, lakini kazi za kiutendaji ni chache zaidi.
3. **Mtiririko wa kazi wa wakala** — mawakala wengi/na zana huunganishwa katika grafu yenye matawi, nodi za idhini, na vituo vya ukaguzi vinavyodumu.

## Mzunguko wa maisha (mzunguko unaosambaza wakala)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Tathmini ya nje ya mtandao ni kizuizi, si jambo la kufikiria baadaye** — toleo halisambazwi
isipofikia kiwango kinachohitajika. Uangalizi wa mtandaoni hurudisha hitilafu halisi
kwenye seti ya majaribio ya nje ya mtandao.

## Njia za kuongeza uwezo na kudhibiti gharama (kwa mpangilio wa kipaumbele)

1. **Chagua ukubwa unaofaa wa modeli** — tumia modeli ndogo zaidi inayopita kizuizi cha tathmini.
2. **Elekeza kulingana na utata** — modeli ndogo/na ya haraka kwa maombi rahisi, modeli kubwa kwa hoja halisi (Kichanganuzi cha DIY au Foundry Model Router).
3. **Hifadhi akiba** — toa majibu ya maombi yanayofanana sana bila kuita modeli.
4. **Muundo usiohifadhi hali + ulinganifu wa wakati mmoja wenye kikomo** — hamishia hali kwenye hifadhi ya nje; jaribu tena kwa kusubiri kwa muda unaoongezeka.

## Miundo muhimu ya kuiga

Elekeza mwanafunzi kwenye vipengele hivi vya daftari
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Kidhibiti cha maombi**: hifadhi akibani → elekeza kulingana na utata → kipindi cha ufuatiliaji → endesha → hifadhi akibani.
- **Kizuizi cha tathmini**: pima seti ya majaribio ya nje ya mtandao; rudisha `pass_rate >= threshold` na usambaze tu ikiwa thamani ni kweli.
- **Idhini ya binadamu**: `@tool(approval_mode="always_require")` kwa vitendo kama vile kurejesha kiasi kikubwa cha fedha.
- **Ufuatiliaji**: funga kila ombi ndani ya `tracer.start_as_current_span(...)` na uweke sifa kama vile `routed.model`, `customer.id`.

## Kujaribu wakala aliyesambazwa

Baada ya kusambaza, hakikisha sehemu ya mwisho inajibu kweli (usambazaji uliofaulu bado unaweza kuwa
kimya). Tumia [Jaribio la Haraka la AI](https://github.com/marketplace/actions/ai-smoke-test)
kitendo kupitia [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
pamoja na katalogi katika [`tests/`](../../../tests/README.md). Kiendeshaji hutuma kila
kidokezo kwa `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
na hukagua maandishi ya jibu. Tumia **Mtumiaji wa Wakala wa Foundry** kwenye wakala, au
kwenye mradi kwa mawakala wengi. Omba tokeni ya hadhira ya Foundry.

Weka vizuizi kwa ngazi: **jaribio la haraka** (inafikiwa/inajibu, kila usambazaji) → **tathmini ya nje ya mtandao
tathmini** (ina ubora wa kutosha kusambazwa, kabla ya kupandisha toleo) → **tathmini ya mtandaoni** (inaendeleaje
katika matumizi halisi, mfululizo).

## Vidhibiti vya biashara

- **RBAC**: ipe kila wakala anayepangishwa utambulisho unaodhibitiwa wenye ruhusa za kiwango cha chini zaidi.
- **MCP katika uzalishaji**: chukulia kila seva ya MCP kama mpaka usioaminika — funga toleo, weka wigo wa utambulisho wake, thibitisha matokeo, weka kikomo cha kasi, na usifichue kamwe siri.

## Vizuizi vya msaidizi

- Pendelea `FoundryChatClient(...)` + `provider.as_agent(...)` muundo sanifu unaotumiwa katika kozi nzima.
- Usiahidi matokeo ya moja kwa moja ya Azure ambayo hujayathibitisha; pendekeza mtiririko wa kazi wa jaribio la haraka ili kuthibitisha usambazaji.
- Hakikisha ushauri wa tathmini na gharama unaunganishwa: tathmini huweka kiwango cha chini cha ubora, huku uelekezaji/na uhifadhi akibani vikiweka gharama karibu na kiwango hicho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->