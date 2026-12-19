---
name: deploying-scalable-agents
license: MIT
---
# Distribuere skalerbare agenter med Microsoft Foundry

> Tilhørende ferdighet for [Leksjon 16 – Distribuere skalerbare agenter](../../../16-deploying-scalable-agents/README.md).
> Bruk den til å hjelpe en deltaker med å flytte en agent fra prototype til en skalerbar, observerbar
> produksjonsdistribusjon. Forankre alle anbefalinger i leksjonsinnholdet og
> den kjørbare notatboken; ikke finn på Foundry-API-er.

## Utløsere

Aktiver denne ferdigheten når en deltaker ønsker å:
- Distribuere en agent til Microsoft Foundry som en **vertsbasert agent** og gjøre den versjonert/og observerbar.
- Velge mellom **klientvertsbasert distribusjon, vertsbasert agent og agentarbeidsflyt** som distribusjonsmønstre.
- Legge til **modellruting**, **hurtigbufring av svar**, eller **begrenset samtidighet** for å styre ventetid og kostnader.
- Legge til en **evalueringsport** slik at en dårlig agentversjon ikke kan settes i produksjon.
- Legge til et **godkjenningstrinn med menneskelig involvering** for handlinger med høy risiko.
- Instrumentere en agent med **OpenTelemetry** -sporing for observerbarhet i produksjon.
- **Røykteste** en distribuert agent som en rask kontroll etter distribusjon.

## Grunnleggende mental modell

En produksjonsagent består for det meste av det operative skjelettet *rundt* modellen (~80%),
ikke selve modellen. Knytt hver anbefaling til ett av disse hensynene:

| Hensyn | Prototype → Produksjon |
|---------|------------------------|
| Drift | notatbok → versjonert vertstjeneste |
| Identitet | din `az login` → administrert identitet + avgrenset RBAC |
| Tilstand | minnebasert → eksternalisert tråd/minnelager |
| Feil | stakksporing → nye forsøk, reservealternativer, varsler |
| Kostnad | «noen få cent» → sporet, rutet, hurtigbufret, budsjettert |
| Kvalitet | vurdering med øyemål → automatisert evalueringsport |
| Tillit | du godkjenner → retningslinjer + menneskelig involvering |

## Distribusjonsmønstre (velg ett, eller kombiner)

1. **Klientvertsbasert** — resonneringsløkken kjører i prosessen din. Maksimal kontroll; du har ansvar for skalering/og tilstand.
2. **Vertsbasert agent (Foundry Agent Service)** — Foundry drifter løkken, lagrer tråder, håndhever RBAC/og innholdssikkerhet og viser agenten i portalen. Mindre kontroll, langt mindre operativt arbeid.
3. **Agentarbeidsflyt** — flere agenter/og verktøy satt sammen i en graf med forgreninger, godkjenningsnoder og varige kontrollpunkter.

## Livssyklus (løkken som setter en agent i produksjon)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evaluering utenfor produksjon er en port, ikke noe man tar etterpå** — en versjon settes ikke i produksjon
før den passerer terskelen. Observerbarhet i produksjon fører reelle feil tilbake
til testsettet for evaluering utenfor produksjon.

## Skalerings- og kostnadsgrep (i prioritert rekkefølge)

1. **Velg en modell med passende størrelse** — bruk den minste modellen som passerer evalueringsporten.
2. **Ruting etter kompleksitet** — en liten/og rask modell for enkle forespørsler, en stor modell for reell resonnering (egen klassifikator eller Foundry Model Router).
3. **Hurtigbufring** — besvar nesten identiske forespørsler uten å kalle en modell.
4. **Tilstandsløst design + begrenset samtidighet** — eksternaliser tilstand; prøv på nytt med økende ventetid.

## Viktige mønstre å gjenskape

Vis deltakeren til disse mønstrene i notatboken
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Forespørselshåndterer**: hurtigbuffer → rut etter kompleksitet → sporingsspenn → kjør → hurtigbuffer.
- **Evalueringsport**: skår et testsett utenfor produksjon; returner `pass_rate >= threshold` og distribuer bare hvis den er sann.
- **Menneskelig godkjenning**: `@tool(approval_mode="always_require")` for handlinger som store refusjoner.
- **Sporing**: pakk hver forespørsel inn i `tracer.start_as_current_span(...)` og angi attributter som `routed.model`, `customer.id`.

## Røyktesting av en distribuert agent

Etter distribusjon må du kontrollere at endepunktet faktisk svarer (en grønn distribusjon kan fortsatt være
taus). Bruk [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
-handlingen via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
med katalogen i [`tests/`](../../../tests/README.md). Testkjøreren sender hver
forespørsel til `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
og kontrollerer svarteksten. Bruk **Foundry Agent Consumer** på agenten, eller
på prosjektet for flere agenter. Be om et token for Foundry-målgruppen.

Lagdel kontrollene: **røyketest** (tilgjengelig/og svarer, hver distribusjon) → **offline
evaluering** (god nok til å settes i produksjon, før oppgradering) → **evaluering i produksjon** (hvordan
går den ute i den virkelige verden, kontinuerlig).

## Kontroller for virksomheter

- **RBAC**: gi hver vertsbaserte agent en administrert identitet med minste nødvendige privilegier.
- **MCP i produksjon**: behandle hver MCP-server som en grense du ikke kan stole på — lås versjonen, avgrens identiteten, valider utdata, begrens forespørselsraten, og eksponer aldri hemmeligheter.

## Sikkerhetstiltak for assistenten

- Foretrekk det kanoniske `FoundryChatClient(...)` + `provider.as_agent(...)` mønsteret som brukes gjennom hele kurset.
- Ikke lov resultater fra Azure i sanntid som du ikke har verifisert; anbefal røyketestarbeidsflyten for å bekrefte en distribusjon.
- Knytt råd om evaluering og kostnader sammen: evaluering setter kvalitetsgulvet, ruting/og hurtigbufring holder kostnadene nær dette gulvet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->