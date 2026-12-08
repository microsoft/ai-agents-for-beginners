---
name: deploying-scalable-agents
license: MIT
---
# Distribuera skalbara agenter med Microsoft Foundry

> Kompletterande färdighet för [Lektion 16 – Distribuera skalbara agenter](../../../16-deploying-scalable-agents/README.md).
> Använd den för att hjälpa en deltagare att ta en agent från prototyp till en skalbar och observerbar
> produktionsdistribution. Förankra varje rekommendation i lektionsinnehållet och
> den körbara anteckningsboken; hitta inte på Foundry-API:er.

## Utlösare

Aktivera den här färdigheten när en deltagare vill:
- Distribuera en agent till Microsoft Foundry som en **värdbaserad agent** och göra den versionshanterad/observerbar.
- Välja mellan distributionsmönstren **klientvärd, värdbaserad agent och agentarbetsflöde**.
- Lägga till **modellroutning**, **svarscachning** eller **begränsad samtidighet** för att styra svarstid och kostnad.
- Lägga till en **utvärderingsspärr** så att en undermålig agentversion inte kan lanseras.
- Lägga till ett steg med **människa i loopen-godkännande** för åtgärder med hög risk.
- Instrumentera en agent med **OpenTelemetry**-spårning för observerbarhet i produktion.
- **Röktesta** en distribuerad agent som en snabb spärr efter distribution.

## Grundläggande mental modell

En produktionsagent består till största delen av den operativa stommen *runt* modellen (~80 %),
inte av själva modellen. Koppla varje rekommendation till ett av dessa områden:

| Område | Prototyp → Produktion |
|---------|------------------------|
| Värdhantering | anteckningsbok → versionshanterad värdtjänst |
| Identitet | din `az login` → hanterad identitet + avgränsad RBAC |
| Tillstånd | i minnet → extern lagring av trådar/minne |
| Fel | stackspårning → återförsök, reservlösningar, aviseringar |
| Kostnad | "några cent" → spårad, routad, cachad, budgeterad |
| Kvalitet | ögonmått → automatiserad utvärderingsspärr |
| Förtroende | du godkänner → policy + människa i loopen |

## Distributionsmönster (välj ett eller kombinera)

1. **Klientvärd** — resonemangsslingan körs i din process. Maximal kontroll; du ansvarar för skalning/tillstånd.
2. **Värdbaserad agent (Foundry Agent Service)** — Foundry är värd för slingan, lagrar trådar, tillämpar RBAC/innehållssäkerhet och visar agenten i portalen. Mindre kontroll, betydligt mindre operativt ansvar.
3. **Agentarbetsflöde** — flera agenter/verktyg kombineras i en graf med förgreningar, godkännandenoder och beständiga kontrollpunkter.

## Livscykel (loopen som lanserar en agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline-utvärdering är en spärr, inte något man tar itu med i efterhand** — en version lanseras inte
om den inte klarar tröskelvärdet. Onlineobserverbarhet för tillbaka verkliga fel
till offline-testuppsättningen.

## Skalnings- och kostnadsreglage (i prioritetsordning)

1. **Anpassa modellen efter behovet** — använd den minsta modellen som klarar utvärderingsspärren.
2. **Routa efter komplexitet** — liten/snabb modell för enkla förfrågningar, stor modell för verkligt resonemang (egen klassificerare eller Foundry Model Router).
3. **Cacha** — hantera nästan identiska förfrågningar utan att anropa en modell.
4. **Tillståndslös design + begränsad samtidighet** — lagra tillstånd externt; gör återförsök med exponentiell väntetid.

## Viktiga mönster att återskapa

Hänvisa deltagaren till dessa i anteckningsboken
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Förfrågningshanterare**: cache → routa efter komplexitet → spårningsspan → kör → cache.
- **Utvärderingsspärr**: poängsätt en offline-testuppsättning; returnera `pass_rate >= threshold` och distribuera endast om värdet är sant.
- **Mänskligt godkännande**: `@tool(approval_mode="always_require")` för åtgärder som stora återbetalningar.
- **Spårning**: omslut varje förfrågan med `tracer.start_as_current_span(...)` och ange attribut som `routed.model`, `customer.id`.

## Röktesta en distribuerad agent

Kontrollera efter distributionen att slutpunkten faktiskt svarar (en grön distributionsstatus kan ändå vara
tyst). Använd åtgärden [AI-röktest](https://github.com/marketplace/actions/ai-smoke-test)
via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
med katalogen i [`tests/`](../../../tests/README.md). Köraren skickar varje
prompt med POST till `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
och kontrollerar svarstexten. Använd **Foundry Agent Consumer** för agenten, eller
för projektet om det finns flera agenter. Begär en token för Foundry-målgruppen.

Lägg spärrarna i lager: **röktest** (nåbar/svarande, vid varje distribution) → **offline-
utvärdering** (tillräckligt bra för lansering, före befordran) → **onlineutvärdering** (hur
fungerar den i verkligheten, kontinuerligt).

## Företagskontroller

- **RBAC**: ge varje värdbaserad agent en hanterad identitet med minsta möjliga behörighet.
- **MCP i produktion**: behandla varje MCP-server som en obetrodd gräns — lås versionen, avgränsa dess identitet, validera utdata, begränsa anropsfrekvensen och exponera aldrig hemligheter.

## Skyddsräcken för assistenten

- Föredra det kanoniska mönstret `FoundryChatClient(...)` + `provider.as_agent(...)` som används i hela kursen.
- Lova inte resultat från Azure i realtid som du inte har verifierat; rekommendera arbetsflödet för röktestning för att bekräfta en distribution.
- Håll råd om utvärdering och kostnad sammanlänkade: utvärderingen sätter kvalitetsgolvet, medan routning/cachning håller kostnaden nära det golvet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->