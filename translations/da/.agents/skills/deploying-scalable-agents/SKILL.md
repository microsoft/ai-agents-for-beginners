---
name: deploying-scalable-agents
license: MIT
---
# Implementering af skalerbare agenter med Microsoft Foundry

> Supplerende færdighed til [Lektion 16 – Implementering af skalerbare agenter](../../../16-deploying-scalable-agents/README.md).
> Brug den til at hjælpe en kursist med at flytte en agent fra prototype til en
> skalerbar produktionsimplementering med observerbarhed. Forankr alle anbefalinger i lektionens indhold og
> den kørbare notebook; opfind ikke Foundry-API'er.

## Udløsere

Aktivér denne færdighed, når en kursist vil:
- Implementere en agent i Microsoft Foundry som en **hostet agent** og gøre den versionsstyret og observerbar.
- Vælge mellem implementeringsmønstrene **klienthostet, hostet agent og agentarbejdsforløb**.
- Tilføje **modelrouting**, **responscaching** eller **begrænset samtidighed** for at styre latenstid og omkostninger.
- Tilføje en **evalueringsport**, så en dårlig agentversion ikke kan sættes i drift.
- Tilføje et trin med **menneskelig godkendelse** for handlinger med høj risiko.
- Instrumentere en agent med **OpenTelemetry**-sporing for observerbarhed i produktion.
- **Smoke-teste** en implementeret agent som en hurtig kontrol efter implementeringen.

## Grundlæggende mental model

En produktionsagent består for det meste af det operationelle skelet *omkring* modellen (~80 %),
ikke af selve modellen. Knyt hver anbefaling til et af disse hensyn:

| Hensyn | Prototype → Produktion |
|---------|------------------------|
| Hosting | notebook → versionsstyret hostet tjeneste |
| Identitet | din `az login` → administreret identitet + begrænset RBAC |
| Tilstand | i hukommelsen → eksternaliseret tråd-/hukommelseslager |
| Fejl | traceback → gentagne forsøg, reserver, alarmer |
| Omkostninger | "et par cent" → sporet, routet, cachet, budgetteret |
| Kvalitet | vurdering med øjemål → automatiseret evalueringsport |
| Tillid | du godkender → politik + menneskelig kontrol |

## Implementeringsmønstre (vælg ét, eller kombinér)

1. **Klienthostet** — ræsonneringsløkken kører i din proces. Maksimal kontrol; du står for skalering/tilstand.
2. **Hostet agent (Foundry Agent Service)** — Foundry hoster løkken, gemmer tråde, håndhæver RBAC/sikkerhed for indhold og viser agenten i portalen. Mindre kontrol, langt mindre operationelt arbejde.
3. **Agentarbejdsforløb** — flere agenter/værktøjer sammensat i en graf med forgreninger, godkendelsesnoder og holdbare kontrolpunkter.

## Livscyklus (løkken, der sætter en agent i drift)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offlineevaluering er en port, ikke noget, der kommer bagefter** — en version sættes ikke i drift,
medmindre den klarer tærsklen. Onlineobserverbarhed sender faktiske fejl tilbage
til offline-testdatasættet.

## Greb til skalering og omkostninger (i prioriteret rækkefølge)

1. **Tilpas modellens størrelse** — brug den mindste model, der klarer evalueringsporten.
2. **Rout efter kompleksitet** — lille/hurtig model til simple anmodninger, stor model til egentlig ræsonnering (DIY-klassifikator eller Foundry Model Router).
3. **Cache** — håndter næsten identiske anmodninger uden et modelkald.
4. **Tilstandsfuldt design + begrænset samtidighed** — eksternaliser tilstand; gentag forsøget med eksponentiel ventetid.

## Vigtige mønstre, der skal genskabes

Henvis kursisten til disse fra notebooken
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Anmodningshandler**: cache → rout efter kompleksitet → sporingsspan → kør → cache.
- **Evalueringsport**: bedøm et offline-testdatasæt; returnér `pass_rate >= threshold` og implementér kun, hvis værdien er sand.
- **Menneskelig godkendelse**: `@tool(approval_mode="always_require")` for handlinger som store tilbagebetalinger.
- **Sporing**: pak hver anmodning ind i `tracer.start_as_current_span(...)`, og angiv attributter som `routed.model`, `customer.id`.

## Smoke-test af en implementeret agent

Efter implementeringen skal du kontrollere, at slutpunktet faktisk svarer (en grøn implementering kan stadig være
tavs). Brug handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
med kataloget i [`tests/`](../../../tests/README.md). Testprogrammet sender hvert
prompt med POST til `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
og kontrollerer svarteksten. Brug **Foundry Agent Consumer** på agenten eller
på projektet for flere agenter. Anmod om et token til Foundry-målgruppen.

Lag kontrollerne: **smoke-test** (kan nås/svarer, ved hver implementering) → **offline-
evaluering** (god nok til at blive sat i drift, før promovering) → **onlineevaluering** (hvordan
klarer den sig i virkeligheden, løbende).

## Virksomhedskontroller

- **RBAC**: giv hver hostet agent en administreret identitet med mindst mulige rettigheder.
- **MCP i produktion**: betragt hver MCP-server som en ikke-betroet grænse — fastlås versionen, begræns dens identitet, valider output, begræns anmodningsraten, og eksponér aldrig hemmeligheder.

## Sikkerhedsforanstaltninger for assistenten

- Foretræk det kanoniske mønster `FoundryChatClient(...)` + `provider.as_agent(...)`, der bruges på tværs af kurset.
- Lov ikke resultater fra Azure i realtid, som du ikke har verificeret; anbefal smoke-test-arbejdsgangen for at bekræfte en implementering.
- Knyt altid råd om evaluering og omkostninger sammen: evaluering fastsætter kvalitetsniveauet, mens routing/caching holder omkostningerne tæt på dette niveau.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->