# Smoketests af agenter

Denne mappe indeholder **smoketestkataloger** for de agenter, du bygger på kurset.
En smoketest er en billig, hurtig kontrol af, om en **udrullet Microsoft Foundry-hostet
agent** kan nås, svarer og følger de mest grundlæggende forventninger til
prompten. Det er en første kontrol — ikke en erstatning for den fulde evaluerings-
pipeline, du lærer om i [Lektion 10](../10-ai-agents-production/README.md) og
[Lektion 16](../16-deploying-scalable-agents/README.md).

Katalogerne bruges af GitHub-handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
via workflowen [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Sådan køres den

1. **Udrul lektionens agent** til Microsoft Foundry som en hostet agent (se
   Lektion 16 for udrulningsworkflowen). Notér **agentens navn** og dit
   **Foundry-projektslutpunkt**.
2. Tilføj disse hemmeligheder til repositoriet (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Den fødererede
   identitet kalder kun den udrullede agent; tildel **Foundry Agent Consumer**
   på agentomfang eller på projektomfang, hvis den tester flere agenter. Den
   har ikke brug for udviklerens rolle som **Foundry User**. Se [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Kør **Smoke-test hosted agents** fra fanen **Actions**, og vælg
   `tests_file` for lektionen, og angiv derefter den tilhørende `agent_name` og
   `project_endpoint`.

## Katalog → lektion → agentnavn

| Katalog | Lektion | Udrul agent som |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introduktion til AI-agenter](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Brug af værktøjer](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentisk RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Udrulning af skalerbare agenter](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Hvilke lektioner har smoketests?

Smoketests gælder for lektioner, hvor du **udruller en agent**, hvis tekstsvar kan
kontrolleres i forhold til kendt indhold. Lektioner, der er konceptuelle, kun køres lokalt
eller producerer ikke-deterministisk kreativt output, er bevidst udeladt:

- **Lektion 17 (Oprettelse af lokale AI-agenter)** køres helt på din arbejdsstation med
  Foundry Local og eksponerer **ikke** et Foundry Responses-slutpunkt, så denne
  handling gælder ikke. Validér den ved at køre notesbogen lokalt.
- Lektioner om designmønstre og teori (02, 03, 06, 07, 09, 12) indeholder ikke én enkelt
  agent, der kan udrulles og smoketestes.

## Katalogskema (hurtig reference)

Hvert katalog er et JSON-dokument med et array på øverste niveau, `tests`. Hvert element sender en POST-anmodning med
én prompt og kontrollerer svaret:

| Felt | Betydning |
|-------|---------|
| `id` | Unik trinidentifikator, der vises i loggen. |
| `description` | Formål beskrevet i et letforståeligt sprog. |
| `prompt` | Meddelelsen, der sendes til agenten. |
| `assertions.status` | Forventet HTTP-status (standard er 200). |
| `assertions.contains_any` | Bestået, hvis svaret indeholder en af disse delstrenge. |
| `assertions.contains_all` | Bestået, hvis svaret indeholder alle delstrenge. |
| `assertions.contains_none` | Bestået, hvis svaret ikke indeholder nogen af disse delstrenge. |
| `save_response_id_as` | Gem svar-id'et til et senere trin med flere turtagninger. |
| `use_previous_response_id` | Send denne tur kædet sammen med et gemt svar-id. |

Kontrollerne for delstrenge skelner ikke mellem store og små bogstaver. Se
[dokumentationen til handlingen](https://github.com/marketplace/actions/ai-smoke-test) for
hele skemaet, herunder samtaleressourcer, der administreres af Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->