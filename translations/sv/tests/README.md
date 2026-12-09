# Snabbtester för agenter

Den här mappen innehåller **kataloger med snabbtester** för agenterna du bygger under kursen.
Ett snabbtest är en enkel, snabb kontroll av att en **driftsatt Microsoft Foundry-värdbaserad
agent** är nåbar, svarar och följer de mest grundläggande förväntningarna på promptar.
Det är en första kontroll — inte en ersättning för den fullständiga utvärderingsprocess
som du lär dig i [Lektion 10](../10-ai-agents-production/README.md) och
[Lektion 16](../16-deploying-scalable-agents/README.md).

Katalogerna används av GitHub-åtgärden [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
via arbetsflödet [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Så här kör du

1. **Driftsätt lektionens agent** till Microsoft Foundry som en värdbaserad agent (se
   Lektion 16 för arbetsflödet för driftsättning). Notera **agentnamnet** och din
   **Foundry-projektslutpunkt**.
2. Lägg till dessa hemligheter i databasen (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Den federerade
   identiteten anropar endast den driftsatta agenten; tilldela **Foundry Agent Consumer**
   på agentnivå, eller på projektnivå om den testar flera agenter. Den behöver inte
   utvecklarens roll **Foundry User**. Se [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Kör **Smoke-test hosted agents** från fliken **Actions** och välj
   `tests_file` för lektionen. Ange sedan motsvarande `agent_name` och
   `project_endpoint`.

## Katalog → lektion → agentnamn

| Katalog | Lektion | Driftsätt agenten som |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introduktion till AI-agenter](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Verktygsanvändning](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentisk RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Driftsättning av skalbara agenter](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Vilka lektioner har snabbtester?

Snabbtester används för lektioner där du **driftsätter en agent** vars textsvar kan
jämföras med känt innehåll. Lektioner som är konceptuella, endast körs lokalt
eller producerar icke-deterministiska kreativa resultat är avsiktligt undantagna:

- **Lektion 17 (Skapa lokala AI-agenter)** körs helt och hållet på din arbetsstation med
  Foundry Local och exponerar **inte** någon Foundry Responses-slutpunkt, så den här
  åtgärden är inte tillämplig. Validera den genom att köra anteckningsboken lokalt.
- Lektioner om designmönster och teori (02, 03, 06, 07, 09, 12) innehåller inte en enda
  driftsättningsbar agent att snabbtesta.

## Katalogschema (snabbreferens)

Varje katalog är ett JSON-dokument med en `tests`-array på toppnivå. Varje post skickar en POST-begäran med
en prompt och gör ett påstående om svaret:

| Fält | Betydelse |
|-------|---------|
| `id` | Unik identifierare för steget som skrivs ut i loggen. |
| `description` | Syfte uttryckt på begripligt språk. |
| `prompt` | Meddelandet som skickas till agenten. |
| `assertions.status` | Förväntad HTTP-status (standardvärde 200). |
| `assertions.contains_any` | Godkänn om svaret innehåller någon av dessa delsträngar. |
| `assertions.contains_all` | Godkänn om svaret innehåller varje delsträng. |
| `assertions.contains_none` | Godkänn om svaret inte innehåller någon av dessa delsträngar. |
| `save_response_id_as` | Spara svars-ID:t för ett senare steg med flera turer. |
| `use_previous_response_id` | Skicka den här turen kopplad till ett sparat svars-ID. |

Påståenden är skiftlägesokänsliga kontroller av delsträngar. Se
[dokumentationen för åtgärden](https://github.com/marketplace/actions/ai-smoke-test) för
hela schemat, inklusive konversationsresurser som hanteras av Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->