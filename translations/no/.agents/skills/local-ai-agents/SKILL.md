---
name: local-ai-agents
license: MIT
---
# Lage lokale AI-agenter med Foundry Local og Qwen

> Følgesvenn-ferdighet for [Leksjon 17 – Lage lokale AI-agenter](../../../17-creating-local-ai-agents/README.md).
> Bruk den til å hjelpe en lærende med å bygge en agent som resonerer, kaller verktøy og søker
> dokumentasjon helt på egen maskin — uten skyinferenz. Underbygg alle
> anbefalinger med innholdet i leksjonen og den kjørbare notatboken.

## Triggere

Aktiver denne ferdigheten når en lærende ønsker å:
- Kjøre en agent **helt lokalt på enheten** av hensyn til personvern, kostnad eller frakoblet bruk.
- Tjene en modell lokalt med **Foundry Local** og koble via OpenAI-kompatibelt endepunkt.
- Bruke en **Qwen funksjonskallende** modell for å utføre pålitelige lokale verktøysanrop.
- Legge til **lokal RAG** (Chroma) eller en **lokal MCP-server**.
- Designe en **hybrid** lokal/sky-rutingsstrategi.

## Kjerne tankemodell

En SLM bytter ut bredde med personvern, kostnad og frakoblet drift. Den vinnende
strategien: **la SLMen orkestrere og la verktøyene gjøre det tunge løftet.** Modellen
trenger ikke å *kjenne til* kodebasen — den må vite når den skal kalle
`read_file` og `search_docs`. Dette spiller på styrken til en SLM (avgrensede beslutninger
som valg av verktøy) og unngår dens svakhet (bred kunnskap, lange flertrinns
resonnementer).

## Hvorfor akkurat disse delene

- **Foundry Local** eksponerer et **OpenAI-kompatibelt HTTP-endepunkt**, så skyagentkode overføres ved bare å endre `base_url` (og bruke en lokal midlertidig API-nøkkel). Den velger også automatisk beste bygg (CPU/GPU/NPU) for maskinen.
- **Qwen**-modellene er trent for funksjonskall og avgir konsekvent godt formede verktøysanrop — dette er det som forvandler en lokal *chat*-modell til en lokal *agent*.
- **Chroma** kjøres i prosessen og lagrer vektorer på disk, så hele RAG-pipelinen (embed → lagre → hente → resonnere) forblir lokal.
- **MCP** er en transport, ikke en skytjeneste: en MCP-server kan kjøre lokalt over `stdio`.

## Oppsett essensielt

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

~8 GB RAM er et realistisk minimum; en GPU/NPU hjelper, men er ikke påkrevd.

## Viktige mønstre å gjenskape

Pek den lærende til notatboken
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandkasse-verktøy**: hvert filverktøy løser stier og avviser alt utenfor et enkelt prosjektrot — selv lokalt kjører et verktøy med brukerens tillatelser.
- **Verktøysanropsløyfe**: registrer verktøy med OpenAI verktøyskjema, kjør forespurte verktøy lokalt, mat tilbake resultatene, gjenta til endelig svar.
- **Lokal RAG**: sett inn dokumenter i en Chroma-samling; `search_docs` returnerer topp-k biter.
- **Lokal MCP**: koble til en lokal server over `stdio`; avgrens til en prosjektmappe og valider output.

## Hybrid ruting (lokal som en av modellene)

| Situasjon | Hvor den kjører |
|-----------|---------------|
| Sensitiv data / offline | Lokal SLM |
| Enkle, avgrensede oppgaver | Lokal SLM (billig, rask) |
| Vanskelig flertrinns resonnering på ikke-sensitiv data | Skymodell |
| Skyutfall | Lokal SLM (gradvis degradering) |

Dette speiler modellruteideen fra Leksjon 16, med arbeidsstasjonen som en av rutene. Foretrekk design som faller tilbake til lokal så agenten degraderer i
kvalitet i stedet for å feile helt.


## Beskyttelsesregler for assistenten

- Hold alle fil-/verktøyoperasjoner avgrenset til en sandkasse-prosjektmappe.
- Ikke send kode eller data til skyen når den lærendes uttalte mål er personvern/frakoblet — hold hele pipelinen lokal.
- Sett realistiske forventninger til SLM-kvalitet; støtt deg på verktøy og RAG fremfor modellens memoriserte kunnskap.
- Merk at Leksjon 17 ikke har noe Foundry Responses-endepunkt, så skyens røyktest-aksjon gjelder ikke — valider ved å kjøre notatboken lokalt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->