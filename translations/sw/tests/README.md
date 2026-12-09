# Majaribio ya Haraka ya Wakala

Folda hii ina **katalogi za majaribio ya haraka** kwa mawakala unaounda katika kozi hii.
Jaribio la haraka ni ukaguzi wa gharama nafuu na wa haraka unaothibitisha kuwa **wakala mwenyeji wa Microsoft Foundry aliyowekwa
wakala** anaweza kufikiwa, anajibu, na anafuata matarajio yake ya msingi zaidi ya maelekezo
Ni kizingiti cha kwanza — si mbadala wa mchakato kamili wa tathmini unaojifunza katika
mchakato unaojifunza katika [Somo la 10](../10-ai-agents-production/README.md) na
[Somo la 16](../16-deploying-scalable-agents/README.md).

Katalogi hutumiwa na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action kupitia [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
mtiririko wa kazi.

## Jinsi ya kuendesha

1. **Weka wakala wa somo** kwenye Microsoft Foundry kama wakala mwenyeji (tazama
   Somo la 16 kwa mtiririko wa kazi wa uwekaji). Zingatia **jina la wakala** na
   **mwisho wa API wa mradi wako wa Foundry**.
2. Ongeza siri hizi kwenye hazina (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Utambulisho wa shirikisho
   hutumia tu wakala aliyowekwa; mpe jukumu la **Foundry Agent Consumer**
   katika upeo wa wakala, au upeo wa mradi iwapo unajaribu mawakala kadhaa. Hauhitaji jukumu la
   msanidi programu la **Foundry User** . Tazama [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Kutoka kwenye kichupo cha **Actions** , endesha **Smoke-test hosted agents** na uchague
   `tests_file` wa somo husika, kisha utoe inayolingana `agent_name` na
   `project_endpoint`.

## Katalogi → somo → jina la wakala

| Katalogi | Somo | Weka wakala kama |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Utangulizi wa Mawakala wa AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Matumizi ya Zana](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Urejeshaji wa Taarifa wa Kiwakala (Agentic RAG)](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Uwekaji wa Mawakala Wanaoweza Kupanuka](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Ni masomo yapi yana majaribio ya haraka?

Majaribio ya haraka yanatumika kwa masomo ambamo **unamweka wakala** ambaye majibu yake ya maandishi yanaweza
kuthibitishwa dhidi ya maudhui yanayojulikana. Masomo ya dhana, yanayoendeshwa kwenye kompyuta ya ndani pekee,
au yanayozalisha matokeo bunifu yasiyotabirika hayajajumuishwa kimakusudi:

- **Somo la 17 (Kuunda Mawakala wa AI wa Ndani)** huendeshwa kabisa kwenye kompyuta yako ya kazi kwa kutumia
  Foundry Local na haitoi **jibu la** mwisho wa API wa Foundry Responses, kwa hiyo kitendo hiki
  hakihusiki. Thibitisha kwa kuendesha daftari la msimbo kwenye kompyuta yako ya ndani.
- Masomo ya mifumo ya usanifu na nadharia (02, 03, 06, 07, 09, 12) hayajumuishi wakala mmoja unaoweza
  kuwekwa ili kufanyiwa jaribio la haraka.

## Muundo wa katalogi (marejeleo ya haraka)

Kila katalogi ni hati ya JSON yenye safu ya `tests` kiwango cha juu. Kila ingizo hutuma POST
kidokezo kimoja na huthibitisha jibu:

| Sehemu | Maana |
|-------|---------|
| `id` | Kitambulisho cha kipekee cha hatua kinachoonyeshwa kwenye kumbukumbu. |
| `description` | Madhumuni yanayoeleweka kwa urahisi. |
| `prompt` | Ujumbe unaotumwa kwa wakala. |
| `assertions.status` | Msimbo wa hali ya HTTP unaotarajiwa (chaguomsingi ni 200). |
| `assertions.contains_any` | Hufaulu ikiwa jibu lina mojawapo ya sehemu hizi za maandishi. |
| `assertions.contains_all` | Hufaulu ikiwa jibu lina kila sehemu ya maandishi. |
| `assertions.contains_none` | Hufaulu ikiwa jibu halina sehemu yoyote kati ya hizi za maandishi. |
| `save_response_id_as` | Hifadhi kitambulisho cha jibu kwa hatua ya baadaye ya zamu nyingi. |
| `use_previous_response_id` | Tuma zamu hii ikiwa imeunganishwa na kitambulisho cha jibu kilichohifadhiwa. |

Uthibitishaji hulinganisha sehemu za maandishi bila kujali herufi kubwa au ndogo. Tazama
[nyaraka za kitendo](https://github.com/marketplace/actions/ai-smoke-test) kwa
muundo kamili, ikijumuisha rasilimali za mazungumzo zinazosimamiwa na Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->