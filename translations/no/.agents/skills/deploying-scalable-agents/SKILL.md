---
name: deploying-scalable-agents
license: MIT
---
# Distribuere skalerbare agenter med Microsoft Foundry

> Tilhørende ferdighet for [Leksjon 16 – Distribuere skalerbare agenter](../../../16-deploying-scalable-agents/README.md).
> Bruk den til å hjelpe en deltaker med å flytte en agent fra prototype til en skalerbar og observerbar
> produksjonsdistribusjon. Forankre alle anbefalinger i leksjonsinnholdet og
> den kjørbare notatboken; ikke finn på Foundry-API-er.

## Utløsere

Aktiver denne ferdigheten når en deltaker vil:
- Distribuere en agent til Microsoft Foundry som en **vertsbasert agent** og gjøre den versjonert/observerbar.
- Velge mellom distribusjonsmønstrene **klientvertsbasert, vertsbasert agent og agentarbeidsflyt**.
- Legge til **modellruting**, **responsbufring** eller **begrenset samtidighet** for å kontrollere forsinkelse og kostnader.
- Legge til en **evalueringsport** slik at en dårlig agentversjon ikke kan settes i produksjon.
- Legge til et **godkjenningstrinn med menneskelig medvirkning** for handlinger med høy risiko.
- Instrumentere en agent med **OpenTelemetry**-sporing for observerbarhet i produksjon.
- **Røykteste** en distribuert agent som en rask kontroll etter distribusjon.

## Grunnleggende tankemodell

En produksjonsagent består for det meste av det operative skjelettet *rundt* modellen (~80 %),
ikke av selve modellen. Knytt alle anbefalinger til ett av disse hensynene:

| Hensyn | Prototype → Produksjon |
|---------|------------------------|
| Hosting | notatbok → versjonert, vertsbasert tjeneste |
| Identitet | din `az login` → administrert identitet + avgrenset RBAC |
| Tilstand | i minnet → ekstern lagring av tråder/minne |
| Feil | sporingstilbakeslag → forsøk på nytt, reservealternativer, varsler |
| Kostnad | «noen få cent» → sporet, rutet, bufret, budsjettert |
| Kvalitet | vurdering med det blotte øye → automatisert evalueringsport |
| Tillit | du godkjenner → retningslinjer + menneskelig medvirkning |

## Distribusjonsmønstre (velg ett, eller kombiner)

1. **Klientvertsbasert** — resonneringsløkken kjører i prosessen din. Maksimal kontroll; du har ansvaret for skalering/tilstand.
2. **Vertsbasert agent (Foundry Agent Service)** — Foundry er vert for løkken, lagrer tråder, håndhever RBAC og innholdssikkerhet, og viser agenten i portalen. Mindre kontroll, mye mindre operasjonell overflate.
3. **Agentarbeidsflyt** — flere agenter/verktøy satt sammen i en graf med forgreninger, godkjenningsnoder og varige kontrollpunkter.

## Livssyklus (løkken som setter en agent i produksjon)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Frakoblet evaluering er en port, ikke en ettertanke** — en versjon settes ikke i produksjon
med mindre den klarer terskelen. Observasjon på nett gir reelle feil tilbake
til det frakoblede testsettet.

## Spaker for skalering og kostnader (i prioritert rekkefølge)

1. **Tilpass modellstørrelsen** — bruk den minste modellen som passerer evalueringsporten.
2. **Ruting etter kompleksitet** — liten/rask modell for enkle forespørsler, stor modell for reell resonnering (egen klassifikator eller Foundry Model Router).
3. **Bufring** — håndter nesten identiske forespørsler uten å kalle en modell.
4. **Tilstandsløst design + begrenset samtidighet** — flytt tilstanden ut; prøv på nytt med økende ventetid.

## Viktige mønstre som skal gjenskapes

Vis deltakeren disse mønstrene i notatboken
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Forespørselshåndterer**: buffer → rute etter kompleksitet → sporingsspenn → kjør → buffer.
- **Evalueringsport**: vurder et frakoblet testsett; returner `pass_rate >= threshold` og distribuer bare hvis det er sant.
- **Menneskelig godkjenning**: `@tool(approval_mode="always_require")` for handlinger som store refusjoner.
- **Sporing**: pakk hver forespørsel inn i `tracer.start_as_current_span(...)` og angi attributter som `routed.model`, `customer.id`.

## Røyktesting av en distribuert agent

Etter distribusjonen må du kontrollere at endepunktet faktisk svarer (en grønn distribusjon kan fortsatt være
taus). Bruk handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
med katalogen i [`tests/`](../../../tests/README.md). Kjørerprogrammet sender hver
forespørsel med POST til `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
og kontrollerer svarteksten. Bruk **Foundry Agent Consumer** på agenten, eller
på prosjektet hvis det er flere agenter. Be om et token for Foundry-målgruppen.

Legg kontrollene i lag: **røyktest** (tilgjengelig/svarer, ved hver distribusjon) → **frakoblet
evaluering** (god nok til å settes i produksjon, før promotering) → **evaluering på nett** (hvordan
fungerer den i praksis, kontinuerlig).

## Kontroller for virksomheter

- **RBAC**: Gi hver vertsbaserte agent en administrert identitet med minst mulige rettigheter.
- **MCP i produksjon**: Behandle hver MCP-server som en ikke-betrodd grense — lås versjonen, avgrens identiteten, valider utdata, begrens forespørselsfrekvensen, og ikke eksponer hemmeligheter.

## Sikkerhetstiltak for assistenten

- Foretrekk det kanoniske mønsteret `FoundryChatClient(...)` + `provider.as_agent(...)` som brukes i hele kurset.
- Ikke lov resultater fra Azure i sanntid som du ikke har bekreftet; anbefal røyktestarbeidsflyten for å bekrefte en distribusjon.
- Knytt alltid råd om evaluering og kostnader sammen: Evalueringen setter kvalitetsgulvet, mens ruting/bufring holder kostnadene nær dette gulvet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->