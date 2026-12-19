# Snabbtester för agenter

## Regressionstester för notebook-köraren

Kör `python -m unittest discover -s tests -p test_validate_notebooks.py` med
PowerShell (`pwsh`) i PATH. Dessa offlinekontroller använder en stubbtolk och
tillfälliga notebooks; de kör inte notebook-celler, använder inte Azure-autentiseringsuppgifter
och kräver inte kursens beroenden. De verifierar att körning kräver uttryckligt
godkännande och urval, medan `-List` aldrig startar Python. Körning av notebooks i en live-miljö
är separat och kräver att du först granskar köraren och de valda notebook-filerna. Se
den [valideringsguiden](../.agents/skills/testing-course-samples/SKILL.md).

## Snabbtester för agenter i en värdmiljö

Den här mappen innehåller **kataloger med snabbtester** för de agenter som du skapar under kursen.
Ett snabbtest är en enkel, snabb kontroll av att en **distribuerad Microsoft Foundry-agent i en värdmiljö
är tillgänglig, svarar och följer de grundläggande förväntningarna på prompten** som ställts på den
Det är en första kontroll – inte en ersättning för den fullständiga utvärderings
pipeline som du lär dig i [Lektion 10](../10-ai-agents-production/README.md) och
[Lektion 16](../16-deploying-scalable-agents/README.md).

Katalogerna används av [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub-åtgärden via [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
arbetsflödet.

## Så här kör du

1. **Distribuera lektionens agent** till Microsoft Foundry som en agent i en värdmiljö (se
   Lektion 16 för arbetsflödet för distribution). Notera **agentnamnet** och projektets
   **Foundry-slutpunkt**.
2. Lägg till dessa hemligheter i lagringsplatsen (Inställningar → Hemligheter och variabler → Åtgärder):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Den federerade
   identiteten anropar endast den distribuerade agenten. Tilldela rollen **Foundry Agent Consumer**
   på agentnivå, eller på projektnivå om den testar flera agenter. Den behöver inte
   utvecklarens **Foundry User** roll. Se [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. På fliken **Actions** kör du **Smoke-test hosted agents** och väljer
   `tests_file` för lektionen. Ange sedan motsvarande `agent_name` och
   `project_endpoint`.

## Katalog → lektion → agentnamn

| Katalog | Lektion | Distribuera agent som |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introduktion till AI-agenter](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Verktygsanvändning](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentisk RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Distribuera skalbara agenter](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Vilka lektioner har snabbtester?

Snabbtester används för lektioner där du **distribuerar en agent** vars textsvar kan
kontrolleras mot känt innehåll. Lektioner som är teoretiska, endast körs lokalt
eller ger icke-deterministiska kreativa resultat är avsiktligt undantagna:

- **Lektion 17 (Skapa lokala AI-agenter)** körs helt och hållet på din arbetsstation med
  Foundry Local och exponerar **inte** en Foundry Responses-slutpunkt, så den här
  åtgärden är inte tillämplig. Validera den genom att köra notebook-filen lokalt.
- Lektioner om designmönster och teori (02, 03, 06, 07, 09, 12) innehåller inte en enda
  agent som kan distribueras och snabbtestas.

## Katalogschema (snabbreferens)

Varje katalog är ett JSON-dokument med en överordnad `tests` matris. Varje post skickar en POST-begäran med
en prompt och kontrollerar svaret:

| Fält | Betydelse |
|-------|---------|
| `id` | Unik identifierare för steget som skrivs ut i loggen. |
| `description` | Beskrivning av syftet i klartext. |
| `prompt` | Meddelandet som skickas till agenten. |
| `assertions.status` | Förväntad HTTP-statuskod (standardvärde 200). |
| `assertions.contains_any` | Godkänns om svaret innehåller någon av dessa delsträngar. |
| `assertions.contains_all` | Godkänns om svaret innehåller alla delsträngar. |
| `assertions.contains_none` | Godkänns om svaret inte innehåller någon av dessa delsträngar. |
| `save_response_id_as` | Spara svar-ID:t för ett senare steg med flera turer. |
| `use_previous_response_id` | Skicka den här turen kopplad till ett sparat svar-ID. |

Kontrollerna av delsträngar är inte skiftlägeskänsliga. Se
[dokumentationen för åtgärden](https://github.com/marketplace/actions/ai-smoke-test) för
hela schemat, inklusive konversationsresurser som hanteras av Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->