# Smoketests voor agents

## Regressiecontroles voor de notebookrunner

Voer uit `python -m unittest discover -s tests -p test_validate_notebooks.py` met
PowerShell (`pwsh`) in PATH. Deze offline controles gebruiken een stubinterpreter en
tijdelijke notebooks; ze voeren geen notebookcellen uit, gebruiken geen Azure-referenties
en vereisen geen cursusafhankelijkheden. Ze controleren of uitvoering expliciete
vertrouwens- en selectiekeuzes vereist, terwijl `-List` nooit Python start. Live uitvoering van notebooks
staat hier los van en vereist dat je eerst de runner en geselecteerde notebooks controleert; zie
de [validatiehandleiding](../.agents/skills/testing-course-samples/SKILL.md).

## Smoketests voor gehoste agents

Deze map bevat **smoketestcatalogi** voor de agents die je in de cursus bouwt.
Een smoketest is een snelle, goedkope controle of een **geïmplementeerde, door Microsoft Foundry gehoste
agent** bereikbaar is, reageert en zich aan de meest basale promptverwachtingen houdt
is. Het is een eerste controle — geen vervanging voor de volledige evaluatie
pipeline die je leert in [Les 10](../10-ai-agents-production/README.md) en
[Les 16](../16-deploying-scalable-agents/README.md).

De catalogi worden gebruikt door de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action via de [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Uitvoeren

1. **Implementeer de agent van de les** in Microsoft Foundry als gehoste agent (zie
   Les 16 voor de implementatieworkflow). Noteer de **agentnaam** en je
   **Foundry-projectendpoint**.
2. Voeg deze repositorygeheimen toe (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. De gefedereerde
   identiteit roept alleen de geïmplementeerde agent aan; wijs de rol **Foundry Agent Consumer**
   toe op agentniveau, of op projectniveau als de test meerdere agents uitvoert. De identiteit
   heeft de rol van de ontwikkelaar **Foundry User** niet nodig. Zie [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Ga naar het tabblad **Actions** en voer **Smoke-test hosted agents** uit; kies vervolgens de
   `tests_file` voor de les en geef daarna de bijbehorende `agent_name` en
   `project_endpoint`.

## Catalog → lesson → agent name

| Catalogus | Les | Implementeer agent als |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introductie tot AI-agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Toolgebruik](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentische RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Schaalbare agents implementeren](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Voor welke lessen zijn er smoketests?

Smoketests zijn bedoeld voor lessen waarin je **een agent implementeert** waarvan de tekstuele antwoorden kunnen
worden vergeleken met bekende inhoud. Lessen die conceptueel zijn, alleen lokaal worden uitgevoerd
of niet-deterministische creatieve uitvoer opleveren, zijn bewust uitgesloten:

- **Les 17 (Lokale AI-agents maken)** wordt volledig uitgevoerd op je werkstation met
  Foundry Local en stelt geen **Foundry Responses-endpoint** beschikbaar, dus deze
  actie is niet van toepassing. Valideer de les door de notebook lokaal uit te voeren.
- Lessen over ontwerppatronen en theorie (02, 03, 06, 07, 09, 12) leveren geen afzonderlijke
  implementeerbare agent op om met een smoketest te controleren.

## Catalogusschema (snel naslagoverzicht)

Elke catalogus is een JSON-document met een `tests` array op het hoogste niveau. Elke vermelding verstuurt een POST-verzoek met
één prompt en controleert het antwoord:

| Veld | Betekenis |
|-------|---------|
| `id` | Unieke stapidentificatie die in het logboek wordt weergegeven. |
| `description` | Leesbaar doel. |
| `prompt` | Het bericht dat naar de agent wordt verzonden. |
| `assertions.status` | Verwachte HTTP-status (standaardwaarde 200). |
| `assertions.contains_any` | Geslaagd als het antwoord een van deze tekenreeksen bevat. |
| `assertions.contains_all` | Geslaagd als het antwoord elke tekenreeks bevat. |
| `assertions.contains_none` | Geslaagd als het antwoord geen van deze tekenreeksen bevat. |
| `save_response_id_as` | Sla de antwoord-id op voor een latere stap met meerdere beurten. |
| `use_previous_response_id` | Verstuur deze beurt gekoppeld aan een opgeslagen antwoord-id. |

Controles op tekenreeksen zijn niet hoofdlettergevoelig. Zie de
[documentatie van de actie](https://github.com/marketplace/actions/ai-smoke-test) voor
het volledige schema, inclusief door Foundry beheerde gespreksbronnen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->