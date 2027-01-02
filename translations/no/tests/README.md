# Røyktester for agenter

## Regresjonstester for notebook-kjøreren

Kjør `python -m unittest discover -s tests -p test_validate_notebooks.py` med
PowerShell (`pwsh`) i PATH. Disse frakoblede kontrollene bruker en stubbetolk og
midlertidige notatbøker; de kjører ikke notebook-celler, bruker ikke Azure-legitimasjon
eller krever kursavhengigheter. De bekrefter at kjøring krever eksplisitt
tillit og utvalg, mens `-List` aldri starter Python. Live-kjøring av notebook
er separat og krever at du først gjennomgår kjøreren og de valgte notatbøkene; se
den [valideringsveiledningen](../.agents/skills/testing-course-samples/SKILL.md).

## Røyktester for vertsbaserte agenter

Denne mappen inneholder **røyketestkataloger** for agentene du bygger i kurset.
En røyketest er en billig, rask kontroll av at en **distribuert vertsbasert
agent i Microsoft Foundry** er tilgjengelig, svarer og følger de mest grunnleggende instruksjons
forventningene. Det er en første port – ikke en erstatning for den fullstendige evaluerings
pipelinen du lærer om i [Leksjon 10](../10-ai-agents-production/README.md) og
[Leksjon 16](../16-deploying-scalable-agents/README.md).

Katalogene brukes av [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action via [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
arbeidsflyten.

## Slik kjører du

1. **Distribuer agenten fra leksjonen** til Microsoft Foundry som en vertsbasert agent (se
   Leksjon 16 for distribusjonsarbeidsflyten). Merk deg **agentnavnet** og endepunktet til
   **Foundry-prosjektet**.
2. Legg til disse hemmelighetene i repositoriet (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Den fødererte
   identiteten kaller bare den distribuerte agenten; tilordne rollen **Foundry Agent Consumer**
   på agentomfang, eller på prosjektomfang hvis den tester flere agenter. Den trenger ikke
   utviklerens **Foundry User** rolle. Se [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Fra fanen **Actions** kjør **Smoke-test hosted agents** og velg
   `tests_file` for leksjonen, og oppgi deretter den tilhørende `agent_name` og
   `project_endpoint`.

## Katalog → leksjon → agentnavn

| Katalog | Leksjon | Distribuer agent som |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introduksjon til AI-agenter](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Bruk av verktøy](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentisk RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Distribusjon av skalerbare agenter](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Hvilke leksjoner har røyktester?

Røyktester gjelder leksjoner der du **distribuerer en agent** der tekstsvarene kan
verifiseres mot kjent innhold. Leksjoner som er konseptuelle, bare kjøres lokalt
eller gir ikke-deterministiske kreative resultater, er med vilje utelatt:

- **Leksjon 17 (Oppretting av lokale AI-agenter)** kjøres fullstendig på arbeidsstasjonen din med
  Foundry Local og eksponerer ikke et **ikke** Foundry Responses-endepunkt, så denne
  handlingen gjelder ikke. Valider den ved å kjøre notatboken lokalt.
- Leksjoner om designmønstre og teori (02, 03, 06, 07, 09, 12) leveres ikke med én enkelt
  distribuerbar agent som kan røyketestes.

## Katalogskjema (hurtigreferanse)

Hver katalog er et JSON-dokument med en toppnivå- `tests` matrise. Hver oppføring sender en POST
med én ledetekst og kontrollerer svaret:

| Felt | Betydning |
|-------|---------|
| `id` | Unik trinnidentifikator som skrives ut i loggen. |
| `description` | Formål skrevet for mennesker. |
| `prompt` | Meldingen som sendes til agenten. |
| `assertions.status` | Forventet HTTP-status (standardverdi 200). |
| `assertions.contains_any` | Bestått hvis svaret inneholder noen av disse delstrengene. |
| `assertions.contains_all` | Bestått hvis svaret inneholder alle delstrengene. |
| `assertions.contains_none` | Bestått hvis svaret ikke inneholder noen av disse delstrengene. |
| `save_response_id_as` | Lagre svar-ID-en for et senere flertrinnssteg. |
| `use_previous_response_id` | Send denne turen koblet til en lagret svar-ID. |

Kontrollene skiller ikke mellom store og små bokstaver og sjekker delstrenger. Se
[dokumentasjonen for handlingen](https://github.com/marketplace/actions/ai-smoke-test) for
hele skjemaet, inkludert samtaleressurser som administreres av Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->