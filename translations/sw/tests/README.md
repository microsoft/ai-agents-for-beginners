# Majaribio ya Haraka ya Agent

## Ukaguzi wa urejeshaji wa runner ya Notebook

Endesha `python -m unittest discover -s tests -p test_validate_notebooks.py` kwa
PowerShell (`pwsh`) kwenye PATH. Ukaguzi huu wa nje ya mtandao hutumia mkalimani bandia na
madaftari ya muda; hayatekelezi visanduku vya notebook, hayatumii stakabadhi za Azure,
wala hayahitaji vitegemezi vya kozi. Huthibitisha kwamba utekelezaji unahitaji idhini
na uteuzi wazi, ilhali `-List` hauanzishi Python kamwe. Utekelezaji wa moja kwa moja wa notebook
ni tofauti na unahitaji kukagua runner na madaftari yaliyochaguliwa kwanza; tazama
mwongozo wa [uthibitishaji](../.agents/skills/testing-course-samples/SKILL.md).

## Majaribio ya Haraka ya Agent Wenyeji

Folda hii ina **katalogi za majaribio ya haraka** za agent unaowaunda kwenye kozi.
Jaribio la haraka ni ukaguzi wa gharama ndogo na wa haraka unaohakikisha kwamba **agent mwenyeji wa Microsoft Foundry aliyepelekwa
agent** anapatikana, anajibu, na anafuata matarajio ya msingi kabisa ya prompt yake.
Ni lango la kwanza — si mbadala wa bomba kamili la tathmini
unalojifunza katika [Somo la 10](../10-ai-agents-production/README.md) na
[Somo la 16](../16-deploying-scalable-agents/README.md).

Katalogi hizi hutumiwa na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action kupitia [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Jinsi ya kuendesha

1. **Peleka agent wa somo** kwenye Microsoft Foundry kama agent mwenyeji (tazama
   Somo la 16 kuhusu mtiririko wa kazi wa upelekaji). Kumbuka **jina la agent** na endpoint ya mradi wako wa
   **Foundry**.
2. Ongeza siri hizi kwenye hazina (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Utambulisho wa shirikisho
   huita tu agent iliyowekwa; mpe jukumu la **Foundry Agent Consumer**
   katika kiwango cha agent, au kiwango cha mradi ikiwa inajaribu agent kadhaa. Haihitaji
   jukumu la msanidi la **Foundry User** . Tazama [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Kutoka kwenye kichupo cha **Actions** , endesha **Smoke-test hosted agents** na uchague
   `tests_file` ya somo, kisha toa inayolingana `agent_name` na
   `project_endpoint`.

## Katalogi → somo → jina la agent

| Katalogi | Somo | Peleka agent kama |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Utangulizi wa Agent za AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Matumizi ya Zana](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG ya Kiwakala](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Upelekaji wa Agent Zinazoweza Kupanuka](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Ni masomo gani yana majaribio ya haraka?

Majaribio ya haraka hutumika kwa masomo ambayo **unapeleka agent** ambaye majibu yake ya maandishi yanaweza
kulinganishwa na maudhui yanayojulikana. Masomo ya dhana, yanayoendeshwa ndani ya kompyuta pekee,
au yanayotoa matokeo ya ubunifu yasiyotabirika yameachwa kimakusudi:

- **Somo la 17 (Kuunda Agent za AI za Ndani)** huendeshwa kikamilifu kwenye kituo chako cha kazi kwa kutumia
  Foundry Local na haitoi **kamwe** endpoint ya Foundry Responses, kwa hivyo
  kitendo hiki hakitumiki. Kithibitishe kwa kuendesha notebook ndani ya kompyuta yako.
- Masomo ya mifumo ya usanifu na nadharia (02, 03, 06, 07, 09, 12) hayatoi agent hata mmoja
  anayeweza kupelekwa ili afanyiwe jaribio la haraka.

## Muundo wa Katalogi (marejeleo ya haraka)

Kila katalogi ni hati ya JSON yenye `tests` array ya kiwango cha juu. Kila ingizo hutuma POST
prompt moja na hukagua jibu:

| Sehemu | Maana |
|-------|---------|
| `id` | Kitambulisho cha kipekee cha hatua kinachoonyeshwa kwenye kumbukumbu. |
| `description` | Madhumuni yanayoeleweka kwa urahisi. |
| `prompt` | Ujumbe unaotumwa kwa agent. |
| `assertions.status` | Msimbo wa hali ya HTTP unaotarajiwa (chaguomsingi 200). |
| `assertions.contains_any` | Hufaulu ikiwa jibu lina mojawapo ya vifungu hivi vidogo. |
| `assertions.contains_all` | Hufaulu ikiwa jibu lina kila kifungu kidogo. |
| `assertions.contains_none` | Hufaulu ikiwa jibu halina kifungu chochote kati ya hivi vidogo. |
| `save_response_id_as` | Hifadhi kitambulisho cha jibu kwa hatua ya baadaye ya zamu nyingi. |
| `use_previous_response_id` | Tuma zamu hii ikiwa imeunganishwa na kitambulisho cha jibu kilichohifadhiwa. |

Ukaguzi wa vifungu vidogo haujali herufi kubwa au ndogo. Tazama
[hati za kitendo](https://github.com/marketplace/actions/ai-smoke-test) kwa
muundo kamili, ikijumuisha rasilimali za mazungumzo zinazosimamiwa na Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->