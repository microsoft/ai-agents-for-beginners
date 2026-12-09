---
name: deploying-scalable-agents
license: MIT
---
# Schaalbare agents implementeren met Microsoft Foundry

> Aanvullende vaardigheid bij [Les 16 – Schaalbare agents implementeren](../../../16-deploying-scalable-agents/README.md).
> Gebruik deze vaardigheid om een lerende te helpen een agent van prototype naar een schaalbare, observeerbare
> productie-implementatie te brengen. Baseer elke aanbeveling op de lesinhoud en
> het uitvoerbare notebook; verzin geen Foundry-API's.

## Triggers

Activeer deze vaardigheid wanneer een lerende het volgende wil:
- Een agent implementeren naar Microsoft Foundry als een **gehoste agent** en deze versiebeheer/observeerbaarheid geven.
- Kiezen tussen implementatiepatronen voor **client-gehoste agents, gehoste agents en agentworkflows**.
- **Modelroutering**, **responscaching** of **begrensde gelijktijdigheid** toevoegen om latentie en kosten te beheersen.
- Een **evaluatiepoort** toevoegen zodat een slechte agentversie niet kan worden uitgebracht.
- Een stap voor **goedkeuring door een mens** toevoegen voor acties met een hoog risico.
- Een agent instrumenteren met **OpenTelemetry**-tracering voor observeerbaarheid in productie.
- Een geïmplementeerde agent **smoketesten** als snelle controle na implementatie.

## Kernmodel

Een productieagent bestaat grotendeels uit het operationele raamwerk *rondom* het model (~80%),
niet uit het model zelf. Koppel elke aanbeveling aan een van deze aandachtspunten:

| Aandachtspunt | Prototype → Productie |
|---------|------------------------|
| Hosting | notebook → service met versiebeheer |
| Identiteit | jouw `az login` → beheerde identiteit + RBAC met beperkte rechten |
| Status | in het geheugen → externe thread-/geheugenopslag |
| Fouten | traceback → nieuwe pogingen, terugvalopties, waarschuwingen |
| Kosten | "een paar cent" → bijgehouden, gerouteerd, gecachet, gebudgetteerd |
| Kwaliteit | handmatig beoordelen → geautomatiseerde evaluatiepoort |
| Vertrouwen | jij keurt goed → beleid + mens in de lus |

## Implementatiepatronen (kies er één of combineer ze)

1. **Client-gehost** — de redeneerloop draait in je proces. Maximale controle; jij beheert schaling/status.
2. **Gehoste agent (Foundry Agent Service)** — Foundry host de loop, slaat threads op, dwingt RBAC/inhoudsveiligheid af en toont de agent in de portal. Minder controle, veel minder operationele overhead.
3. **Agentworkflow** — meerdere agents/tools samengesteld in een graaf met vertakkingen, goedkeuringsknooppunten en duurzame controlepunten.

## Levenscyclus (de cyclus waarin een agent wordt uitgebracht)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline-evaluatie is een poort, geen bijzaak** — een versie wordt niet uitgebracht
tenzij deze de drempel haalt. Online observeerbaarheid voert echte fouten terug
naar de offline testset.

## Schaal- en kostenmaatregelen (in volgorde van prioriteit)

1. **Kies de juiste modelgrootte** — gebruik het kleinste model dat de evaluatiepoort haalt.
2. **Routeer op basis van complexiteit** — een klein/snel model voor eenvoudige verzoeken, een groot model voor echt redeneren (eigen classifier of Foundry Model Router).
3. **Cache** — verwerk vrijwel identieke verzoeken zonder een model aan te roepen.
4. **Stateless ontwerp + begrensde gelijktijdigheid** — externaliseer de status; probeer het opnieuw met toenemende wachttijd.

## Belangrijke patronen om over te nemen

Wijs de lerende op deze patronen in het notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Verzoekafhandelaar**: cache → routeer op basis van complexiteit → trace-span → voer uit → cache.
- **Evaluatiepoort**: geef een score aan een offline testset; retourneer `pass_rate >= threshold` en implementeer alleen als dit waar is.
- **Menselijke goedkeuring**: `@tool(approval_mode="always_require")` voor acties zoals grote terugbetalingen.
- **Tracering**: plaats elk verzoek in een `tracer.start_as_current_span(...)` en stel kenmerken in zoals `routed.model`, `customer.id`.

## Een geïmplementeerde agent smoketesten

Controleer na de implementatie of het eindpunt daadwerkelijk antwoord geeft (een groene implementatie kan nog steeds
stil zijn). Gebruik de actie [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
met de catalogus in [`tests/`](../../../tests/README.md). De runner POST elk
verzoek naar `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
en controleert de antwoordtekst. Gebruik **Foundry Agent Consumer** voor de agent, of
voor het project als er meerdere agents zijn. Vraag een token aan voor de Foundry-doelgroep.

Stapel de controles: **smoketest** (bereikbaar/antwoordt, bij elke implementatie) → **offline-
evaluatie** (goed genoeg om uit te brengen, vóór promotie) → **online-evaluatie** (hoe
presteert deze in de praktijk, continu).

## Bedrijfscontroles

- **RBAC**: geef elke gehoste agent een beheerde identiteit met minimale bevoegdheden.
- **MCP in productie**: behandel elke MCP-server als een niet-vertrouwde grens — zet de versie vast, beperk de identiteit, valideer uitvoer, beperk het aantal verzoeken en stel nooit geheimen bloot.

## Richtlijnen voor de assistent

- Gebruik bij voorkeur het canonieke patroon `FoundryChatClient(...)` + `provider.as_agent(...)` dat in de hele cursus wordt gebruikt.
- Beloof geen live Azure-resultaten die je niet hebt geverifieerd; adviseer de smoketestworkflow om een implementatie te bevestigen.
- Koppel advies over evaluatie en kosten aan elkaar: evaluatie bepaalt de kwaliteitsbodem, routering/caching houden de kosten dicht bij die bodem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->