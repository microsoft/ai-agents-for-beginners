# Agent-smoketests

## Regressionstjek af notebook-runneren

Kør `python -m unittest discover -s tests -p test_validate_notebooks.py` med
PowerShell (`pwsh`) på PATH. Disse offlinekontroller bruger en stubfortolker og
midlertidige notebooks; de kører ikke notebook-celler, bruger ikke Azure-legitimationsoplysninger
eller kræver kursusafhængigheder. De bekræfter, at kørsel kræver eksplicit
tillid og valg, mens `-List` aldrig starter Python. Livekørsel af notebooks
er separat og kræver, at runneren og de valgte notebooks gennemgås først; se
den [valideringsvejledning](../.agents/skills/testing-course-samples/SKILL.md).

## Smoketests for hostede agenter

Denne mappe indeholder **smoketestkataloger** for de agenter, du bygger på kurset.
En smoketest er en billig og hurtig kontrol af, at en **udrullet Microsoft Foundry-hostet
agent** er tilgængelig, svarer og følger de mest grundlæggende promptforventninger
Den er en første kontrol — ikke en erstatning for den fulde evaluerings
pipeline, du lærer om i [Lektion 10](../10-ai-agents-production/README.md) og
[Lektion 16](../16-deploying-scalable-agents/README.md).

Katalogerne bruges af [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action via [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflowen.

## Sådan køres den

1. **Udrul lektionens agent** til Microsoft Foundry som en hostet agent (se
   Lektion 16 for udrulningsarbejdsgangen). Notér **agentnavnet** og dit
   **Foundry-projektendepunkt**.
2. Tilføj disse repository-hemmeligheder (Indstillinger → Hemmeligheder og variabler → Handlinger):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Den fødererede
   identitet kalder kun den udrullede agent; tildel rollen **Foundry Agent Consumer**
   på agentniveau eller projektniveau, hvis den tester flere agenter. Den behøver ikke
   udviklerens **Foundry User** rolle. Se [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Gå til fanen **Handlinger** kør **Smoke-test hosted agents** og vælg
   `tests_file` for lektionen, og angiv derefter det tilsvarende `agent_name` og
   `project_endpoint`.

## Katalog → lektion → agentnavn

| Katalog | Lektion | Udrul agent som |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Intro to AI Agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tool Use](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Deploying Scalable Agents](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Hvilke lektioner har smoketests?

Smoketests gælder for lektioner, hvor du **udruller en agent** hvis tekstsvar kan
kontrolleres mod kendt indhold. Lektioner, der er teoretiske, kun køres lokalt
eller producerer ikke-deterministiske kreative resultater, er bevidst udeladt:

- **Lektion 17 (Creating Local AI Agents)** køres udelukkende på din arbejdsstation med
  Foundry Local og eksponerer ikke et **Foundry Responses-endepunkt** , så denne
  handling gælder ikke. Validér den ved at køre notebooken lokalt.
- Lektioner om designmønstre og teori (02, 03, 06, 07, 09, 12) indeholder ikke én enkelt
  agent, der kan udrulles og smoketestes.

## Katalogskema (hurtig reference)

Hvert katalog er et JSON-dokument med et øverste niveau `tests` array. Hver post sender en POST-anmodning med
én prompt og kontrollerer svaret:

| Felt | Betydning |
|-------|---------|
| `id` | Entydig trinidentifikator, der udskrives i loggen. |
| `description` | Formål beskrevet i et letforståeligt sprog. |
| `prompt` | Meddelelsen, der sendes til agenten. |
| `assertions.status` | Forventet HTTP-status (standardværdi 200). |
| `assertions.contains_any` | Bestået, hvis svaret indeholder en vilkårlig af disse delstrenge. |
| `assertions.contains_all` | Bestået, hvis svaret indeholder alle delstrenge. |
| `assertions.contains_none` | Bestået, hvis svaret ikke indeholder nogen af disse delstrenge. |
| `save_response_id_as` | Gem svar-id'et til et senere flertrinstrin. |
| `use_previous_response_id` | Send denne tur kædet sammen med et gemt svar-id. |

Kontrollerne for delstrenge skelner ikke mellem store og små bogstaver. Se
[handlingsdokumentationen](https://github.com/marketplace/actions/ai-smoke-test) for
det fulde skema, herunder samtaleressourcer, der administreres af Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->