---
name: deploying-scalable-agents
license: MIT
---
# Distribuera skalbara agenter med Microsoft Foundry

> Kompletterande färdighet för [Lektion 16 – Distribuera skalbara agenter](../../../16-deploying-scalable-agents/README.md).
> Använd den för att hjälpa en deltagare att ta en agent från prototyp till en skalbar, observerbar
> produktionsdistribution. Förankra varje rekommendation i lektionsinnehållet och
> den körbara anteckningsboken; hitta inte på Foundry-API:er.

## Utlösare

Aktivera denna färdighet när en deltagare vill:
- Distribuera en agent till Microsoft Foundry som en **värdbaserad agent** och göra den versionshanterad och/observerbar.
- Välja mellan **klientvärdbaserade, värdbaserade agent- och agentarbetsflödesmönster** för distribution.
- Lägga till **modellroutning**, **cachesvar**, eller **begränsad samtidighet** för att styra svarstid och kostnader.
- Lägga till en **utvärderingsspärr** så att en dålig agentversion inte kan tas i drift.
- Lägga till ett **godkännandesteg med människa i loopen** för högriskåtgärder.
- Instrumentera en agent med **OpenTelemetry** spårning för observerbarhet i produktion.
- **Röktesta** en distribuerad agent som en snabb kontroll efter driftsättning.

## Grundläggande mental modell

En produktionsagent består till största delen av det operativa skelettet *runt* modellen (~80%),
inte modellen i sig. Koppla varje rekommendation till någon av dessa aspekter:

| Aspekt | Prototyp → produktion |
|---------|------------------------|
| Värdskap | anteckningsbok → versionshanterad värdtjänst |
| Identitet | din `az login` → hanterad identitet + begränsad RBAC |
| Tillstånd | i minnet → extern/trådminneslagring |
| Fel | stackspårning → återförsök, reservlösningar, aviseringar |
| Kostnad | ”några cent” → spårad, routad, cachad, budgeterad |
| Kvalitet | visuell granskning → automatiserad utvärderingsspärr |
| Förtroende | du godkänner → policy + människa i loopen |

## Distributionsmönster (välj ett eller kombinera)

1. **Klientvärdbaserad** — resonemangsloopen körs i din process. Maximal kontroll; du ansvarar för skalning och/tillstånd.
2. **Värdbaserad agent (Foundry Agent Service)** — Foundry är värd för loopen, lagrar trådar, tillämpar RBAC/och innehållssäkerhet samt visar agenten i portalen. Mindre kontroll, betydligt mindre operativt arbete.
3. **Agentarbetsflöde** — flera agenter/och verktyg som kombineras i en graf med förgreningar, godkännandenoder och beständiga kontrollpunkter.

## Livscykel (loopen som driftsätter en agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offlineutvärdering är en spärr, inte något man lägger till i efterhand** — en version driftsätts inte
om den inte klarar tröskelvärdet. Observerbarhet online för tillbaka verkliga fel
till offline-testuppsättningen.

## Verktyg för skalning och kostnadskontroll (i prioritetsordning)

1. **Välj en modell i rätt storlek** — använd den minsta modell som klarar utvärderingsspärren.
2. **Routa efter komplexitet** — en liten/snabb modell för enkla förfrågningar, en stor modell för verkligt resonemang (egen klassificerare eller Foundry Model Router).
3. **Cachelagra** — hantera nästan identiska förfrågningar utan att anropa en modell.
4. **Tillståndslös design + begränsad samtidighet** — flytta tillståndet externt; försök igen med exponentiell väntetid.

## Viktiga mönster att återskapa

Hänvisa deltagaren till dessa delar av anteckningsboken
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Förfrågningshanterare**: cache → routa efter komplexitet → spårningsspann → kör → cachelagra.
- **Utvärderingsspärr**: poängsätt en offline-testuppsättning; returnera `pass_rate >= threshold` och driftsätt endast om värdet är sant.
- **Mänskligt godkännande**: `@tool(approval_mode="always_require")` för åtgärder som stora återbetalningar.
- **Spårning**: omslut varje förfrågan i `tracer.start_as_current_span(...)` och ange attribut som `routed.model`, `customer.id`.

## Röktesta en distribuerad agent

Efter driftsättningen kontrollerar du att slutpunkten faktiskt svarar (en grön driftsättning kan fortfarande vara
tyst). Använd [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
-åtgärden via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
med katalogen i [`tests/`](../../../tests/README.md). Testköraren skickar varje
prompt till `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
och kontrollerar svarstexten. Använd **Foundry Agent Consumer** för agenten, eller
för projektet om det finns flera agenter. Begär en token för Foundry-målgruppen.

Lägg spärrarna i lager: **röktest** (åtkomlig/och svarar, vid varje driftsättning) → **offline
utvärdering** (tillräckligt bra för driftsättning före befordran) → **onlineutvärdering** (hur
fungerar den i verkligheten, kontinuerligt).

## Kontroller för företag

- **RBAC**: ge varje värdbaserad agent en hanterad identitet med minsta möjliga behörighet.
- **MCP i produktion**: behandla varje MCP-server som en otillförlitlig gräns — lås fast versionen, begränsa dess identitet, validera utdata, begränsa anropsfrekvensen och exponera aldrig hemligheter.

## Skyddsräcken för assistenten

- Föredra det kanoniska `FoundryChatClient(...)` + `provider.as_agent(...)` mönstret som används i hela kursen.
- Lova inte resultat från Azure i realtid som du inte har verifierat; rekommendera arbetsflödet för röktestning för att bekräfta en distribution.
- Håll utvärderings- och kostnadsråd sammankopplade: utvärderingen fastställer kvalitetsgolvet, routning/och cachelagring håller kostnaden nära det golvet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->