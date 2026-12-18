---
name: deploying-scalable-agents
license: MIT
---
# Udrulning af skalerbare agenter med Microsoft Foundry

> Supplerende færdighed til [Lektion 16 – Udrulning af skalerbare agenter](../../../16-deploying-scalable-agents/README.md).
> Brug den til at hjælpe en kursist med at flytte en agent fra prototype til en skalerbar og observerbar
> produktionsudrulning. Forankr alle anbefalinger i lektionens indhold og
> den kørbare notebook; opfind ikke Foundry-API'er.

## Udløsere

Aktivér denne færdighed, når en kursist vil:
- Udrulle en agent til Microsoft Foundry som en **hostet agent** og gøre den versionsstyret/og observerbar.
- Vælge mellem **klienthostede, hostede agent- og agentworkflow-** udrulningsmønstre.
- Tilføje **modelrouting**, **responscaching**, eller **begrænset samtidighed** for at styre svartid og omkostninger.
- Tilføje en **evalueringsport** så en dårlig agentversion ikke kan sættes i drift.
- Tilføje et **godkendelsestrin med menneskelig involvering** for handlinger med høj risiko.
- Instrumentere en agent med **OpenTelemetry** sporing for observerbarhed i produktion.
- **Røgteste** en udrullet agent som en hurtig kontrol efter udrulning.

## Grundlæggende mental model

En produktionsagent består for det meste af det operationelle skelet *omkring* modellen (~80%),
ikke selve modellen. Knyt hver anbefaling til et af disse hensyn:

| Hensyn | Prototype → Produktion |
|---------|------------------------|
| Hosting | notebook → versionsstyret hostet tjeneste |
| Identitet | din `az login` → administreret identitet + afgrænset RBAC |
| Tilstand | hukommelse i hukommelsen → eksterniseret tråd-/hukommelseslager |
| Fejl | stacktrace → gentagne forsøg, reserver, alarmer |
| Omkostninger | "et par cent" → sporet, routet, cachet, budgetteret |
| Kvalitet | skønsmæssig vurdering → automatiseret evalueringsport |
| Tillid | du godkender → politik + menneskelig involvering |

## Udrulningsmønstre (vælg ét, eller kombinér)

1. **Klienthostet** — ræsonneringsløkken kører i din proces. Maksimal kontrol; du ejer skaleringen/og tilstanden.
2. **Hostet agent (Foundry Agent Service)** — Foundry hoster løkken, gemmer tråde, håndhæver RBAC/og indholdssikkerhed og viser agenten i portalen. Mindre kontrol, langt mindre operationelt arbejde.
3. **Agentworkflow** — flere agenter/og værktøjer sammensat til en graf med forgreninger, godkendelsesnoder og varige kontrolpunkter.

## Livscyklus (løkken, der sender en agent i produktion)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offlineevaluering er en port, ikke en eftertanke** — en version sættes ikke i drift
medmindre den klarer tærsklen. Online-observerbarhed fører reelle fejl tilbage
til det offline testsæt.

## Skalerings- og omkostningsgreb (i prioriteret rækkefølge)

1. **Tilpas modellens størrelse** — brug den mindste model, der består evalueringsporten.
2. **Vælg model efter kompleksitet** — en lille/hurtig model til enkle forespørgsler, en stor model til egentlig ræsonnering (hjemmelavet klassifikator eller Foundry Model Router).
3. **Cachelagring** — besvar næsten identiske forespørgsler uden et modelkald.
4. **Tilstandsløst design + begrænset samtidighed** — eksternisér tilstanden; prøv igen med eksponentiel ventetid.

## Vigtige mønstre, der skal genskabes

Henvis kursisten til disse mønstre i notebooken
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Forespørgselshåndtering**: cache → vælg model efter kompleksitet → sporingsspan → kør → cache.
- **Evalueringsport**: bedøm et offline testsæt; returnér `pass_rate >= threshold` og udrul kun, hvis det er sandt.
- **Menneskelig godkendelse**: `@tool(approval_mode="always_require")` for handlinger som store tilbagebetalinger.
- **Sporing**: indpak hver forespørgsel i `tracer.start_as_current_span(...)` og angiv attributter som `routed.model`, `customer.id`.

## Røgtest af en udrullet agent

Kontrollér efter udrulningen, at slutpunktet faktisk svarer (en udrulning, der ser grøn ud, kan stadig være
tavs). Brug [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
handlingen via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
med kataloget i [`tests/`](../../../tests/README.md). Testprogrammet sender en POST-anmodning for hver
prompt til `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
og kontrollerer svarteksten. Brug **Foundry Agent Consumer** på agenten eller
på projektet for flere agenter. Anmod om et token til Foundry-målgruppen.

Sæt portene i lag: **røgtest** (tilgængelig/og svarer; hver udrulning) → **offline
evaluering** (god nok til at sætte i drift før promovering) → **onlineevaluering** (hvordan
klarer den sig i praksis, løbende).

## Virksomhedskontroller

- **RBAC**: giv hver hostet agent en administreret identitet med mindst mulige rettigheder.
- **MCP i produktion**: behandl hver MCP-server som en ikke-betroet grænse — fastlås versionen, afgræns dens identitet, validér output, begræns hastigheden, og eksponér aldrig hemmeligheder.

## Sikkerhedsforanstaltninger for assistenten

- Foretræk det kanoniske `FoundryChatClient(...)` + `provider.as_agent(...)` mønster, der bruges på tværs af kurset.
- Lov ikke resultater fra en live Azure-udrulning, som du ikke har verificeret; anbefal arbejdsgangen for røgt test for at bekræfte en udrulning.
- Hold evaluering og omkostningsråd tæt forbundet: evalueringen fastlægger kvalitetsgulvet, routing/og caching holder omkostningerne tæt på dette gulv.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->