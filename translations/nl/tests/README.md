# Smoketests voor agents

Deze map bevat **smoketestcatalogi** voor de agents die je tijdens de cursus bouwt.
Een smoketest is een goedkope, snelle controle om na te gaan of een **geïmplementeerde, door Microsoft Foundry gehoste
agent** bereikbaar is, reageert en zich houdt aan de meest basale verwachtingen voor prompts.
Het is een eerste controle — geen vervanging voor de volledige evaluatiepipeline
die je leert in [Les 10](../10-ai-agents-production/README.md) en
[Les 16](../16-deploying-scalable-agents/README.md).

De catalogi worden gebruikt door de GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
via de workflow [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Uitvoeren

1. **Implementeer de agent van de les** in Microsoft Foundry als gehoste agent (zie
   Les 16 voor de implementatieworkflow). Noteer de **agentnaam** en het **Foundry-projecteindpunt**.

2. Voeg deze geheimen toe aan de repository (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. De gefedereerde
   identiteit roept alleen de geïmplementeerde agent aan; wijs **Foundry Agent Consumer**
   toe op agentniveau, of op projectniveau als er meerdere agents worden getest. De identiteit
   heeft de rol **Foundry User** van de ontwikkelaar niet nodig. Zie [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Voer vanuit het tabblad **Actions** **Smoke-test hosted agents** uit en kies de
   `tests_file` voor de les. Geef vervolgens de bijbehorende `agent_name` en
   `project_endpoint` op.

## Catalogus → les → agentnaam

| Catalogus | Les | Agent implementeren als |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introductie tot AI-agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tools gebruiken](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Schaalbare agents implementeren](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Welke lessen hebben smoketests?

Smoketests zijn van toepassing op lessen waarin je **een agent implementeert** waarvan de tekstuele antwoorden
kunnen worden gecontroleerd aan de hand van bekende inhoud. Lessen die conceptueel zijn, alleen lokaal worden uitgevoerd
of niet-deterministische creatieve uitvoer produceren, zijn bewust uitgesloten:

- **Les 17 (Lokale AI-agents maken)** wordt volledig op je werkstation uitgevoerd met
  Foundry Local en biedt **geen** Foundry Responses-eindpunt, dus deze
  actie is niet van toepassing. Valideer de les door het notebook lokaal uit te voeren.
- Lessen over ontwerppatronen en theorie (02, 03, 06, 07, 09, 12) leveren geen enkele
  implementeerbare agent om met een smoketest te testen.

## Catalogusschema (beknopt overzicht)

Elke catalogus is een JSON-document met een array `tests` op het hoogste niveau. Elke invoer verstuurt met POST
één prompt en controleert het antwoord:

| Veld | Betekenis |
|-------|---------|
| `id` | Unieke stap-ID die in het logboek wordt weergegeven. |
| `description` | Doel, in leesbare tekst. |
| `prompt` | Het bericht dat naar de agent wordt gestuurd. |
| `assertions.status` | Verwachte HTTP-status (standaard 200). |
| `assertions.contains_any` | Geslaagd als het antwoord een van deze deelstrings bevat. |
| `assertions.contains_all` | Geslaagd als het antwoord alle deelstrings bevat. |
| `assertions.contains_none` | Geslaagd als het antwoord geen van deze deelstrings bevat. |
| `save_response_id_as` | Sla de antwoord-ID op voor een latere stap met meerdere beurten. |
| `use_previous_response_id` | Verzend deze beurt gekoppeld aan een opgeslagen antwoord-ID. |

Controles op deelstrings zijn niet hoofdlettergevoelig. Zie de
[documentatie van de actie](https://github.com/marketplace/actions/ai-smoke-test) voor
het volledige schema, inclusief gespreksresources die door Foundry worden beheerd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->