# Mga Smoke Test ng Agent

## Mga pagsusuri sa regression ng runner ng notebook

Patakbuhin `python -m unittest discover -s tests -p test_validate_notebooks.py` gamit ang
PowerShell (`pwsh`) na nasa PATH. Gumagamit ang mga offline na pagsusuring ito ng stub interpreter at
mga pansamantalang notebook; hindi ine-execute ng mga ito ang mga cell ng notebook, gumagamit ng mga kredensyal ng Azure,
o nangangailangan ng mga dependency ng kurso. Tinitiyak ng mga ito na nangangailangan ang execution ng tahasang
pagtitiwala at pagpili, samantalang `-List` hindi kailanman nagsisimula ng Python. Hiwalay ang live na execution ng notebook
at nangangailangan munang suriin ang runner at mga napiling notebook; tingnan ang
ang [gabay sa validation](../.agents/skills/testing-course-samples/SKILL.md).

## Mga smoke test ng naka-host na agent

Naglalaman ang folder na ito ng **mga katalogo ng smoke test** para sa mga agent na binubuo mo sa kurso.
Ang smoke test ay isang mura at mabilis na pagsusuri kung ang isang **na-deploy na naka-host na Microsoft Foundry
agent** ay naaabot, tumutugon, at sumusunod sa pinakapangunahing inaasahan sa prompt
nito. Ito ang unang gate — hindi kapalit ng buong pipeline ng evaluation
na matututuhan mo sa [Aralin 10](../10-ai-agents-production/README.md) at
[Aralin 16](../16-deploying-scalable-agents/README.md).

Ginagamit ang mga katalogo ng [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action sa pamamagitan ng [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Paano patakbuhin

1. **I-deploy ang agent ng aralin** sa Microsoft Foundry bilang naka-host na agent (tingnan
   ang Aralin 16 para sa workflow ng deployment). Itala ang **pangalan ng agent** at endpoint ng iyong
   **proyekto sa Foundry**.
2. Idagdag ang mga repository secret na ito (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`Ang federated
   identity ay tumatawag lamang sa naka-deploy na agent; italaga ang **Foundry Agent Consumer**
   sa saklaw ng agent, o sa saklaw ng proyekto kung sumusubok ito ng maraming agent. Hindi nito
   kailangan ang tungkulin ng developer na **Foundry User** . Tingnan ang [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Mula sa tab na **Actions** , patakbuhin ang **Smoke-test hosted agents** at piliin ang
   `tests_file` para sa aralin, pagkatapos ay ibigay ang katugmang `agent_name` at
   `project_endpoint`.

## Katalogo → aralin → pangalan ng agent

| Katalogo | Aralin | I-deploy ang agent bilang |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Panimula sa AI Agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Paggamit ng Tool](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Pag-deploy ng mga Scalable Agent](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Aling mga aralin ang may smoke test?

Isinasagawa ang mga smoke test sa mga araling **nagde-deploy ka ng agent** na ang mga tekstuwal na tugon ay maaaring
suriin batay sa kilalang nilalaman. Sadyang hindi kasama ang mga araling konseptuwal, lokal lang pinapatakbo,
o lumilikha ng hindi deterministikong malikhaing output:

- **Aralin 17 (Paglikha ng mga Lokal na AI Agent)** ay ganap na tumatakbo sa iyong workstation gamit ang
  Foundry Local at **hindi** naglalantad ng Foundry Responses endpoint, kaya hindi naaangkop ang
  aksyong ito. Patunayan ito sa pamamagitan ng pagpapatakbo ng notebook nang lokal.
- Mga aralin tungkol sa mga pattern ng disenyo at teorya (02, 03, 06, 07, 09, 12) ay hindi naglalaman ng iisang
  agent na maaaring i-deploy para sa smoke test.

## Schema ng katalogo (mabilisang sanggunian)

Ang bawat katalogo ay isang JSON na dokumento na may top-level na `tests` array. Nagpapadala ng POST ang bawat entry sa
isang prompt at sinusuri ang tugon:

| Field | Kahulugan |
|-------|---------|
| `id` | Natatanging identifier ng hakbang na ipinapakita sa log. |
| `description` | Layuning madaling maunawaan. |
| `prompt` | Mensahe na ipinapadala sa agent. |
| `assertions.status` | Inaasahang HTTP status (default na 200). |
| `assertions.contains_any` | Pumapasa kung naglalaman ang tugon ng alinman sa mga substring na ito. |
| `assertions.contains_all` | Pumapasa kung naglalaman ang tugon ng bawat substring. |
| `assertions.contains_none` | Pumapasa kung walang laman sa tugon ang alinman sa mga substring na ito. |
| `save_response_id_as` | I-save ang reply id para sa susunod na multi-turn na hakbang. |
| `use_previous_response_id` | Ipadala ang turn na ito nang naka-chain sa naka-save na reply id. |

Hindi sensitibo sa malaki o maliit na titik ang mga pagsusuri sa substring. Tingnan ang
[dokumentasyon ng action](https://github.com/marketplace/actions/ai-smoke-test) para sa
buong schema, kasama ang mga resource ng pag-uusap na pinamamahalaan ng Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->