# Røyketester for agenter

Denne mappen inneholder **røyketestkataloger** for agentene du bygger i kurset.
En røyketest er en enkel og rask kontroll av at en **utrullet Microsoft Foundry-vertet
agent** er tilgjengelig, svarer og følger de mest grunnleggende forventningene til
instruksjoner. Den er en første kontroll — ikke en erstatning for den fullstendige evaluerings-
pipelinen du lærer om i [leksjon 10](../10-ai-agents-production/README.md) og
[leksjon 16](../16-deploying-scalable-agents/README.md).

Katalogene brukes av GitHub-handlingen [AI-røyketest](https://github.com/marketplace/actions/ai-smoke-test)
via arbeidsflyten [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Slik kjører du

1. **Distribuer agenten fra leksjonen** til Microsoft Foundry som en vertet agent (se
   leksjon 16 for distribusjonsarbeidsflyten). Noter deg **agentnavnet** og
   **Foundry-prosjektendepunktet** ditt.
2. Legg til disse hemmelighetene i repositoriet (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Den fødererte
   identiteten kaller bare den utrullede agenten; tilordne **Foundry Agent Consumer**
   på agentomfang, eller på prosjektomfang hvis den tester flere agenter. Den trenger ikke
   utviklerens **Foundry User**-rolle. Se [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Kjør **Røyketest av vertede agenter** fra fanen **Actions**, og velg
   `tests_file` for leksjonen. Oppgi deretter tilhørende `agent_name` og
   `project_endpoint`.

## Katalog → leksjon → agentnavn

| Katalog | Leksjon | Distribuer agenten som |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introduksjon til AI-agenter](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Bruk av verktøy](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentisk RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Distribusjon av skalerbare agenter](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Hvilke leksjoner har røyketester?

Røyketester brukes for leksjoner der du **distribuerer en agent** med tekstsvar som kan
kontrolleres mot kjent innhold. Leksjoner som er konseptuelle, bare kjøres lokalt
eller gir ikke-deterministiske, kreative resultater, er bevisst utelatt:

- **Leksjon 17 (Oppretting av lokale AI-agenter)** kjøres utelukkende på arbeidsstasjonen din med
  Foundry Local og eksponerer **ikke** et Foundry Responses-endepunkt, så denne
  handlingen gjelder ikke. Valider den ved å kjøre notatblokken lokalt.
- Leksjoner om designmønstre og teori (02, 03, 06, 07, 09, 12) leveres ikke med én enkelt
  agent som kan distribueres og røyketestes.

## Katalogskjema (hurtigreferanse)

Hver katalog er et JSON-dokument med en `tests`-matrise på øverste nivå. Hver oppføring sender
én instruksjon og kontrollerer svaret:

| Felt | Betydning |
|-------|---------|
| `id` | Unik trinnidentifikator som vises i loggen. |
| `description` | Formål beskrevet i klartekst. |
| `prompt` | Meldingen som sendes til agenten. |
| `assertions.status` | Forventet HTTP-status (standardverdi 200). |
| `assertions.contains_any` | Bestått hvis svaret inneholder en av disse delstrengene. |
| `assertions.contains_all` | Bestått hvis svaret inneholder alle delstrengene. |
| `assertions.contains_none` | Bestått hvis svaret ikke inneholder noen av disse delstrengene. |
| `save_response_id_as` | Lagre svar-ID-en for et senere trinn med flere turer. |
| `use_previous_response_id` | Send denne turen i en kjede med en lagret svar-ID. |

Kontroller av delstrenger skiller ikke mellom store og små bokstaver. Se
[dokumentasjonen for handlingen](https://github.com/marketplace/actions/ai-smoke-test) for
hele skjemaet, inkludert samtaleressurser som administreres av Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->