---
name: local-ai-agents
license: MIT
---
# Oppretting av lokale KI-agenter med Foundry Local og Qwen

> Kompetanse som supplement til [Leksjon 17 – Oppretting av lokale KI-agenter](../../../17-creating-local-ai-agents/README.md).
> Bruk den til å hjelpe en elev med å bygge en agent som resonnerer, kaller verktøy og søker i
> dokumentasjon utelukkende på sin egen maskin – uten inferens i skyen. Forankre alle
> anbefalinger i leksjonsinnholdet og den kjørbare notatboken.

## Utløsere

Aktiver denne kompetansen når en elev vil:
- Kjøre en agent **fullstendig på enheten** av hensyn til personvern, kostnader eller bruk uten nettilgang.
- Kjøre en modell lokalt med **Foundry Local** og koble den til via det OpenAI-kompatible endepunktet.
- Bruke en **Qwen-modell for funksjonskall** til å håndtere pålitelige lokale verktøykall.
- Legge til **lokal RAG** (Chroma) eller en **lokal MCP-server**.
- Utforme en **hybrid** lokal/skybasert rutingsstrategi.

## Grunnleggende mental modell

En SLM gir avkall på bredde til fordel for personvern, lave kostnader og bruk uten nettilgang. Den beste
strategien er å **la SLM-en koordinere og la verktøyene gjøre grovarbeidet.** Modellen
trenger ikke å *kjenne* kodebasen – den må vite når den skal kalle
`read_file` og `search_docs`. Det utnytter styrken til en SLM (avgrensede beslutninger
som valg av verktøy) og unngår dens svakhet (bred kunnskap, langvarig resonnering i flere trinn
resonnering).

## Hvorfor akkurat disse komponentene

- **Foundry Local** eksponerer et **OpenAI-kompatibelt HTTP-endepunkt**, slik at agentkode for skyen kan overføres ved bare å endre `base_url` (og bruke en lokal plassholder-API-nøkkel). Den velger også automatisk det beste bygget (CPU/GPU/NPU) for maskinen.
- **Qwen** Modeller er trent for funksjonskall og genererer konsekvent velformede verktøykall – det er dette som gjør en lokal *chatte-* modell til en lokal *agent*.
- **Chroma** kjører i prosessen og lagrer vektorer på disk, slik at hele RAG-pipelinen (innebygging → lagring → henting → resonnering) forblir lokal.
- **MCP** er en transportmekanisme, ikke en skytjeneste: en MCP-server kan kjøres lokalt over `stdio`.

## Viktige forberedelser

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM er et realistisk minimum; en GPU/eller NPU hjelper, men er ikke nødvendig.

## Viktige mønstre som skal gjenskapes

Vis eleven til notatboken
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandboxede verktøy**: alle filverktøy løser opp stier og avviser alt som er utenfor én enkelt prosjektrot – selv lokalt kjøres et verktøy med brukerens tillatelser.
- **Løkke for verktøykall**: registrer verktøy med OpenAI-skjemaet for verktøy, kjør de forespurte verktøyene lokalt, send resultatene tilbake, og gjenta til du får et endelig svar.
- **Lokal RAG**: legg dokumenter inn i en Chroma-samling med upsert; `search_docs` returnerer de øverste k-utdragene.
- **Lokal MCP**: koble til en lokal server over `stdio`; avgrens den til en prosjektkatalog og valider resultatene.

## Hybrid ruting (lokal som én av modellene)

| Situasjon | Hvor den kjører |
|-----------|---------------|
| Sensitive data / uten nettilgang | Lokal SLM |
| Enkel, avgrenset oppgave | Lokal SLM (billig, rask) |
| Krevende resonnering i flere trinn med data som ikke er sensitive | Skybasert modell |
| Skybrudd | Lokal SLM (gradvis redusert funksjonalitet) |

Dette gjenspeiler ideen om modellruting fra leksjon 16, med arbeidsstasjonen som én
av rutene. Foretrekk løsninger som går over til lokal kjøring, slik at agenten får
lavere kvalitet i stedet for å feile helt.

## Sikkerhetstiltak for assistenten

- Begrens alle fil-/operasjoner i verktøy til en sandbokset prosjektkatalog.
- Ikke send kode eller data til skyen når elevens uttalte mål er personvern/eller bruk uten nettilgang – hold hele pipelinen lokal.
- Sett realistiske forventninger til kvaliteten på SLM-er; baser deg på verktøy og RAG framfor modellens memorerte kunnskap.
- Merk at leksjon 17 ikke har noe **Foundry Responses-endepunkt** , så handlingen for skybasert røyketest er ikke relevant – valider ved å kjøre notatboken lokalt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->