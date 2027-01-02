---
name: deploying-scalable-agents
license: MIT
---
# Schaalbare agents implementeren met Microsoft Foundry

> Begeleidende vaardigheid voor [Les 16 – Schaalbare agents implementeren](../../../16-deploying-scalable-agents/README.md).
> Gebruik dit om een cursist te helpen een agent van prototype naar een schaalbare, observeerbare
> productie-implementatie te brengen. Baseer elke aanbeveling op de lesinhoud en
> het uitvoerbare notebook; verzin geen Foundry-API's.

## Triggers

Activeer deze vaardigheid wanneer een cursist het volgende wil:
- Een agent implementeren in Microsoft Foundry als **gehoste agent** en deze voorzien van versiebeheer en/observability.
- Kiezen tussen de implementatiepatronen **client-hosted, hosted-agent en agent-workflow** .
- Modelroutering **respons in de cache opslaan**, **of**, begrensde gelijktijdigheid **toevoegen** om latentie en kosten te beheersen.
- Een **evaluatiepoort** toevoegen zodat een slechte agentversie niet kan worden uitgebracht.
- Een **goedkeuringsstap met een human-in-the-loop** toevoegen voor risicovolle acties.
- Een agent instrumenteren met **OpenTelemetry** tracering voor observability in productie.
- **Een rooktest uitvoeren op** een geïmplementeerde agent als snelle controle na de implementatie.

## Kernmodel

Een productieagent bestaat grotendeels uit het operationele raamwerk *rondom* het model (~80%),
zelf. Koppel elke aanbeveling aan een van deze aandachtspunten:

| Aandachtspunt | Prototype → productie |
|---------|------------------------|
| Hosting | notebook → versiebeheerde gehoste service |
| Identiteit | uw `az login` → beheerde identiteit + RBAC met beperkte reikwijdte |
| Status | in geheugen → geëxternaliseerde thread-/geheugenopslag |
| Fouten | stacktrace → nieuwe pogingen, terugvalopties, waarschuwingen |
| Kosten | "een paar cent" → bijgehouden, gerouteerd, in de cache opgeslagen, gebudgetteerd |
| Kwaliteit | beoordeling op het oog → geautomatiseerde evaluatiepoort |
| Vertrouwen | u keurt goed → beleid + human-in-the-loop |

## Implementatiepatronen (kies er één of combineer ze)

1. **Client-hosted** — de redeneerloop wordt in uw proces uitgevoerd. Maximale controle; u beheert de schaalvergroting van de/status.
2. **Hosted agent (Foundry Agent Service)** — Foundry host de loop, slaat threads op, dwingt RBAC en/inhoudsveiligheid af en toont de agent in de portal. Minder controle, veel minder operationele overhead.
3. **Agentworkflow** — meerdere agents en/tools samengevoegd in een graaf met vertakkingen, goedkeuringsknooppunten en duurzame controlepunten.

## Levenscyclus (de cyclus waarmee een agent wordt uitgebracht)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline-evaluatie is een poort, geen bijzaak** — een versie wordt niet uitgebracht
tenzij deze de drempel haalt. Observability online koppelt echte fouten terug
aan de offline testset.

## Hulpmiddelen voor schaalvergroting en kostenbeheersing (in volgorde van prioriteit)

1. **Kies de juiste modelgrootte** — gebruik het kleinste model dat de evaluatiepoort haalt.
2. **Routeer op basis van complexiteit** — een klein/snel model voor eenvoudige verzoeken, een groot model voor echt redeneren (een zelfgebouwde classifier of Foundry Model Router).
3. **Cache** — verwerk bijna identieke verzoeken zonder een model aan te roepen.
4. **Stateless ontwerp + begrensde gelijktijdigheid** — externaliseer de status; probeer het opnieuw met exponentiële wachttijd.

## Belangrijke patronen om over te nemen

Wijs de cursist hier vanuit het notebook op
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Verzoekhandler**: cache → routeer op basis van complexiteit → trace-span → voer uit → cache.
- **Evaluatiepoort**: scoor een offline testset; retourneer `pass_rate >= threshold` en implementeer alleen als dit waar is.
- **Goedkeuring door een mens**: `@tool(approval_mode="always_require")` voor acties zoals hoge terugbetalingen.
- **Tracering**: wikkel elk verzoek in `tracer.start_as_current_span(...)` en stel kenmerken in zoals `routed.model`, `customer.id`.

## Een geïmplementeerde agent testen

Controleer na de implementatie of het eindpunt daadwerkelijk antwoord geeft ((een geslaagde implementatie kan nog steeds
stil blijven)). Gebruik de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
-actie via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
met de catalogus in [`tests/`](../../../tests/README.md). De runner verstuurt elke
prompt naar `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
en controleert de antwoordtekst. Gebruik **Foundry Agent Consumer** voor de agent, of
voor het project als er meerdere agents zijn. Vraag een token aan voor de Foundry-doelgroep.

Stapel de poorten: **smoketest** (bereikbaar/en reagerend, elke implementatie) → **offline
evaluatie** (goed genoeg om uit te brengen, vóór promotie) → **online evaluatie** (hoe
doet deze het in de praktijk, doorlopend).

## Bedrijfsmaatregelen

- **RBAC**: geef elke gehoste agent een beheerde identiteit met minimale bevoegdheden.
- **MCP in productie**: behandel elke MCP-server als een niet-vertrouwde grens — zet de versie vast, beperk de reikwijdte van de identiteit, valideer uitvoer, beperk het aantal verzoeken en stel nooit geheimen beschikbaar.

## Richtlijnen voor de assistent

- Geef de voorkeur aan het canonieke `FoundryChatClient(...)` + `provider.as_agent(...)` patroon dat in de hele cursus wordt gebruikt.
- Beloof geen live-Azure-resultaten die u niet hebt geverifieerd; raad de smoketestworkflow aan om een implementatie te bevestigen.
- Houd advies over evaluatie en kosten met elkaar verbonden: evaluatie bepaalt de kwaliteitsondergrens, routering/caching houden de kosten dicht bij die ondergrens.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->