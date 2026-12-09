# Mga Smoke Test ng Agent

Naglalaman ang folder na ito ng **mga katalogo ng smoke test** para sa mga agent na binubuo mo sa kurso.
Ang smoke test ay isang mura at mabilis na pagsusuri kung ang **naka-deploy at naka-host sa Microsoft Foundry na
agent** ay naaabot, tumutugon, at sumusunod sa pinakapangunahing inaasahan ng prompt nito
Isa itong paunang pagsusuri—hindi kapalit ng buong pipeline ng pagsusuri
na matututunan mo sa [Aralin 10](../10-ai-agents-production/README.md) at
[Aralin 16](../16-deploying-scalable-agents/README.md).

Ginagamit ang mga katalogo ng [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action sa pamamagitan ng [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow na ito.

## Paano patakbuhin

1. **I-deploy ang agent ng aralin** sa Microsoft Foundry bilang naka-host na agent (tingnan ang
   Aralin 16 para sa workflow ng deployment). Itala ang **pangalan ng agent** at ang
   **endpoint ng proyekto sa Foundry**.
2. Idagdag ang mga repository secret na ito (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Ang federated
   identity ay tumatawag lamang sa naka-deploy na agent; italaga ang **Foundry Agent Consumer**
   sa antas ng agent, o sa antas ng proyekto kung sinusubukan nito ang ilang agent. Hindi nito
   kailangan ang papel na **Foundry User** role. Tingnan ang [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Mula sa **Actions** tab, patakbuhin ang **Smoke-test hosted agents** at piliin ang
   `tests_file` para sa aralin, pagkatapos ay ibigay ang katugmang `agent_name` at
   `project_endpoint`.

## Katalogo → aralin → pangalan ng agent

| Katalogo | Aralin | I-deploy ang agent bilang |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Panimula sa mga AI Agent](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Paggamit ng Tool](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Pag-deploy ng mga Nasusukat na Agent](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Aling mga aralin ang may smoke test?

Nalalapat ang mga smoke test sa mga aralin kung saan **nagde-deploy ka ng agent** na ang mga text na tugon ay maaaring
mapatunayan batay sa kilalang nilalaman. Sadyang hindi kasama ang mga araling konseptuwal, lokal lang pinapatakbo,
o gumagawa ng malikhaing output na hindi deterministic:

- **Aralin 17 (Paglikha ng mga Lokal na AI Agent)** ay tumatakbo nang buo sa iyong workstation gamit ang
  Foundry Local at **hindi** naglalantad ng endpoint ng Foundry Responses, kaya hindi naaangkop ang
  aksiyong ito. I-validate ito sa pamamagitan ng pagpapatakbo ng notebook nang lokal.
- Mga aralin tungkol sa mga pattern ng disenyo at teorya (02, 03, 06, 07, 09, 12) walang kasamang iisang
  agent na maaaring i-deploy para sa smoke test.

## Schema ng katalogo (mabilisang sanggunian)

Bawat katalogo ay isang JSON na dokumento na may top-level na `tests` array. Nagpapadala ng POST ang bawat entry sa
isang prompt at nagsasagawa ng pagsusuri sa tugon:

| Patlang | Kahulugan |
|-------|---------|
| `id` | Natatanging identifier ng hakbang na ipinapakita sa log. |
| `description` | Layuning nababasa ng tao. |
| `prompt` | Mensaheng ipinapadala sa agent. |
| `assertions.status` | Inaasahang status ng HTTP (default na 200). |
| `assertions.contains_any` | Pumasa kung naglalaman ang tugon ng alinman sa mga substring na ito. |
| `assertions.contains_all` | Pumasa kung naglalaman ang tugon ng lahat ng substring. |
| `assertions.contains_none` | Pumasa kung walang nilalamang alinman sa mga substring na ito ang tugon. |
| `save_response_id_as` | I-store ang ID ng tugon para sa susunod na multi-turn na hakbang. |
| `use_previous_response_id` | Ipadala ang turn na ito na nakaugnay sa naka-save na ID ng tugon. |

Ang mga assertion ay mga pagsusuri ng substring na hindi tumitingin sa pagkakaiba ng malaking at maliit na titik. Tingnan ang
[dokumentasyon ng action](https://github.com/marketplace/actions/ai-smoke-test) para sa
buong schema, kasama ang mga resource ng pag-uusap na pinamamahalaan ng Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->