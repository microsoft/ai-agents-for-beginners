# Oppretting av lokale AI-agenter med Microsoft Foundry Local og Qwen

![Oppretting av lokale AI-agenter](../../../translated_images/no/lesson-17-thumbnail.f86434c595a408fc.webp)

Forrige leksjon skalerte agenter *opp* i skyen. Denne flytter dem *ned* til én enkelt maskin. Når du er ferdig, har du en fungerende ingeniørassistent som resonerer, kaller verktøy, leser filene dine og søker i dokumentasjonen din — **uten et eneste inferenskall til skyen.**

Hvorfor vil du ha det? Her er tre grunner som stadig dukker opp i reelt ingeniørarbeid:

- **Personvern.** Koden og dokumentene forlater aldri maskinen. Ingen prompt, kodebit eller kundedata krysser nettverksgrensen.
- **Kostnad.** Lokal inferens har ingen kostnad per token. Du kan iterere hele dagen for prisen av strømmen.
- **Frakoblet.** På et fly, i et sikkert anlegg eller under et strømbrudd fungerer agenten fortsatt.

Ulempen er at du bytter ut en grensemodell i skyen med en **liten språkmodell (SLM)** som kjører på CPU-en, GPU-en eller NPU-en din. Denne leksjonen handler om å bygge agenter som er *gode* innenfor denne begrensningen, i stedet for å late som om begrensningen ikke finnes.

## Innledning

Denne leksjonen tar for seg:

- **Små språkmodeller (SLM-er)** — hva de er, hva de egner seg godt til, og hva de ikke egner seg til.
- **Microsoft Foundry Local** — et kjøretidsmiljø som laster ned og kjører modeller på enheten via et **OpenAI-kompatibelt API**.
- **Qwen-modeller med funksjonskall** — SLM-er som produserer pålitelige verktøykall, noe som gjør lokale *agenter* (ikke bare lokal chat) mulig.
- **Lokale verktøy, lokal RAG og lokal MCP** — gir agenten funksjonalitet uten skyen.
- **Hybridmønstre** — når du bør holde ting lokalt, og når du bør bruke skyen.

## Læringsmål

Etter å ha fullført denne leksjonen vet du hvordan du kan:

- Forklare avveiningene ved SLM-er og velge passende bruksområder for lokale agenter.
- Kjøre en Qwen-modell lokalt med Foundry Local og koble til via det OpenAI-kompatible endepunktet.
- Bygge en agent med verktøykall som kjører utelukkende på arbeidsstasjonen din.
- Legge til lokal RAG over dine egne dokumenter ved hjelp av en lokal vektordatabase (Chroma).
- Koble agenten til en lokal MCP-server og vurdere hybride lokale/skyløsninger.

## Forkunnskaper

Denne leksjonen forutsetter at du har fullført de tidligere leksjonene og er komfortabel med:

- [Bruk av verktøy](../04-tool-use/README.md) (leksjon 4) og [agentisk RAG](../05-agentic-rag/README.md) (leksjon 5).
- [Agentiske protokoller / MCP](../11-agentic-protocols/README.md) (leksjon 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (leksjon 14).

Du trenger også:

- En utviklerarbeidsstasjon. **8 GB RAM er et realistisk minimum**; 16 GB+ er komfortabelt. En GPU eller NPU er til hjelp, men ikke nødvendig.
- **Microsoft Foundry Local** installert (se installasjonsdelen nedenfor).
- Python 3.12+ og pakkene i repoet [`requirements.txt`](../../../requirements.txt), i tillegg til `foundry-local-sdk` (2.x), `openai` og `chromadb` for denne leksjonen.

## Små språkmodeller: Det rette verktøyet for lokalt arbeid

En grensemodell i skyen har hundrevis av milliarder parametere og et datasenter bak seg. En SLM har noen få milliarder parametere og må få plass i RAM-en på den bærbare datamaskinen din. Denne forskjellen gir tydelige forventninger.

**SLM-er er gode på:**

- Strukturerte, avgrensede oppgaver — klassifisering, uttrekk og oppsummering av et kjent dokument.
- **Verktøykall** — å avgjøre hvilken funksjon som skal kalles, og med hvilke argumenter.
- Rask, rimelig og privat iterering på egne data.

**SLM-er er svakere på:**

- Åpen resonnering i flere trinn på tvers av en stor kontekst.
- Bred allmennkunnskap (de har sett mindre og glemmer mer).

Den beste strategien for lokale agenter er derfor: **la SLM-en orkestrere, og la verktøyene gjøre det tunge arbeidet.** Modellen trenger ikke å *kjenne* kodebasen din — den trenger å vite når den skal kalle `read_file` og `search_docs`. Det utnytter styrkene til en SLM direkte.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** er et lettvekts kjøretidsmiljø som laster ned, administrerer og kjører modeller fullstendig på maskinen din. Den viktigste funksjonen for oss er at det tilbyr et **OpenAI-kompatibelt HTTP-endepunkt** — det betyr at OpenAI SDK og OpenAI-klienten i Microsoft Agent Framework fungerer med det, med bare en endring av `base_url`. Alt du har lært om å bygge agenter, kan overføres direkte; det eneste som flyttes, er endepunktet fra skyen til `localhost`.

Foundry Local velger også automatisk den beste modellversjonen for maskinvaren din — en CPU-versjon, en CUDA/GPU-versjon eller en NPU-versjon — slik at du slipper å optimalisere manuelt for hver maskin.

### Oppsett

Installer Foundry Local (se [dokumentasjonen](https://learn.microsoft.com/azure/foundry-local/get-started) for operativsystemet ditt), og kontroller deretter at det fungerer:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Når tjenesten kjører, har du et lokalt, OpenAI-kompatibelt endepunkt (vanligvis `http://localhost:PORT/v1`). Notatboken bruker `foundry-local-sdk` til å laste ned og laste inn modellen og starte selve endepunktet, og henter deretter URL-en fra SDK-et, så du trenger ikke å hardkode porten.

## Qwen-funksjonskall: Hvorfor det er viktig

En agent er bare en agent hvis den kan kalle verktøy. Mange SLM-er kan chatte, men produserer upålitelige eller feilformaterte verktøykall. **Qwen**-modeller er trent for funksjonskall og sender ut velformaterte verktøykallstrukturer pålitelig — og det er nettopp det som gjør en lokal chatmodell til en lokal *agent*.

Flyten følger den vanlige løkken for verktøykall som du allerede kjenner, bare på enheten:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Lokal RAG

Dokumentsøk er der lokale agenter virkelig gjør nytte for seg. I stedet for å håpe at SLM-en har lært dokumentasjonen til rammeverket ditt utenat, kan du bygge inn dokumentasjonen i en **lokal vektordatabase** og la agenten hente relevante tekstbiter ved behov.

Vi bruker **Chroma**, et innebygd vektorlager som kjører i samme prosess og ikke krever noen serveradministrasjon. Hele prosessen er lokal: lokal innebyggingsmodell → lokale vektorer → lokalt søk → lokal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dette er det samme agentiske RAG-mønsteret fra leksjon 5 — den eneste forskjellen er at alle komponentene kjører på maskinen din.

## Lokale MCP-servere

[MCP](../11-agentic-protocols/README.md) er en transportmekanisme, ikke en skytjeneste. En MCP-server kan kjøre som en lokal prosess på `stdio` og gjøre verktøy tilgjengelige for agenten din via standardprotokollen. Dermed kan du bruke det stadig voksende økosystemet av MCP-servere — tilgang til filsystemet, git-operasjoner og databaseforespørsler — helt uten nett.

Sikkerhetsbildet er annerledes enn i skyen, men det betyr ikke at det ikke finnes: En lokal MCP-server kjører fortsatt med rettighetene til brukeren din. Begrens derfor hva den kan få tilgang til (en prosjektmappe, ikke hele hjemmemappen din), og behandle resultatene som data som må valideres.

## Hybride mønstre for sky og lokalt

Lokal først betyr ikke bare lokalt. Modne systemer ruter etter sensitivitet og vanskelighetsgrad:

| Situasjon | Hvor det kjøres |
| --- | --- |
| Sensitiv kode / data eller frakoblet bruk | **Lokal SLM** |
| Enkel, avgrenset oppgave | **Lokal SLM** (rimelig, rask) |
| Vanskelig resonnering i flere trinn på ikke-sensitive data | **Skymodell** |
| Alt, under et tjenesteavbrudd | **Lokal SLM** (smidig degradering) |

Dette gjenspeiler ideen om **modellruting** fra leksjon 16 — bortsett fra at en av «modellene» nå er din egen maskin. Et robust design går over til lokal kjøring når skyen ikke er tilgjengelig, slik at kvaliteten på agenten svekkes i stedet for at den slutter å fungere helt.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Praktisk lab: En lokal ingeniørassistent

Åpne [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) og følg oppgavene. Du skal bygge en **lokal ingeniørassistent** som kjører utelukkende på arbeidsstasjonen din og kan:

1. **Kalle verktøy** — via Qwen-funksjonskall gjennom Foundry Local.
2. **Utføre lokale filoperasjoner** — liste opp og lese filer i en prosjektmappe.
3. **Analysere kode** — rapportere grunnleggende måltall for en kildefil.
4. **Søke i dokumentasjon** — lokal RAG over en dokumentasjonsmappe med Chroma.
5. **Bruke MCP** — koble til en lokal MCP-server (med et ryddig hopp over trinnet hvis ingen er konfigurert).

Ingen inferens i skyen brukes på noe tidspunkt.

### Gjennomgang

Assistenten kobler til Foundry Local via det OpenAI-kompatible endepunktet, så agentkoden ser nesten identisk ut med koden fra skybaserte leksjoner — det er bare klienten som endres:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Verktøyene er vanlige Python-funksjoner som er avgrenset til en prosjektmappe:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Legg merke til sandkassesjekken — selv lokalt er et verktøy som leser vilkårlige filbaner en risiko. Notatboken begrenser hvert verktøy til én enkelt prosjektrot.

## Kunnskapstest

Test forståelsen din før du går videre til oppgaven.

**1. Oppgi to konkrete grunner til å kjøre en agent lokalt i stedet for i skyen.**

<details>
<summary>Svar</summary>

To av følgende: **personvern** (kode og data forlater aldri maskinen), **kostnad** (ingen inferenskostnad per token) og **mulighet for frakoblet bruk** (fungerer uten nettverk — på et fly, i et sikkert anlegg eller under et tjenesteavbrudd). Regelverks- eller samsvarskrav som forbyr å sende data bort fra enheten, er en vanlig årsak til personvernhensynet.
</details>

**2. Hva er den anbefalte arbeidsdelingen mellom en SLM og verktøyene dens i en lokal agent, og hvorfor?**

<details>
<summary>Svar</summary>

La SLM-en **orkestrere** (bestemme hvilket verktøy som skal kalles og med hvilke argumenter), og la **verktøyene gjøre det tunge arbeidet** (lese filer, hente dokumenter, beregne resultater). SLM-er er gode på avgrensede beslutninger som valg av verktøy, men svakere på bred kunnskap og lang resonnering i flere trinn. Å lene seg på verktøy utnytter derfor styrkene deres.
</details>

**3. Hva gjør det mulig å gjenbruke agentkode fra skyen med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local tilbyr et **OpenAI-kompatibelt HTTP-endepunkt**. OpenAI SDK og OpenAI-klienten i Agent Framework fungerer med det ved å endre bare `base_url` (og bruke en lokal plassholder-API-nøkkel). Alt annet i agentkoden forblir det samme.
</details>

**4. Hvorfor bruker vi spesifikt en Qwen-modell med funksjonskall i stedet for en hvilken som helst SLM?**

<details>
<summary>Svar</summary>

Fordi en agent må produsere pålitelige, velformaterte **verktøykall**. Mange SLM-er kan chatte, men sender ut feilformaterte eller inkonsekvente verktøykallstrukturer. Qwen-modeller er trent for funksjonskall og produserer konsistente verktøykall, noe som gjør en lokal chatmodell til en fungerende lokal agent.
</details>

**5. Hvilke komponenter i den lokale RAG-prosessen kjører på maskinen?**

<details>
<summary>Svar</summary>

Alle sammen: innebyggingsmodellen, vektordatabasen (Chroma, på disk), søketrinnet og SLM-en. Dokumenter bygges inn lokalt, lagres lokalt, hentes lokalt og behandles av en lokal modell — ingen komponent er i kontakt med skyen.
</details>

**6. En lokal MCP-server kjører på maskinen din. Gjør det den automatisk trygg? Hvilke forholdsregler bør du fortsatt ta?**

<details>
<summary>Svar</summary>

Nei. En lokal MCP-server kjører med rettighetene til brukeren din, så den kan få tilgang til alt du selv kan. Begrens tilgangen til det den trenger (for eksempel én enkelt prosjektmappe i stedet for hele hjemmemappen din), og behandle resultatene som data som må valideres før du handler på dem.
</details>

**7. Beskriv en fornuftig rutingsregel som inkluderer en lokal modell.**

<details>
<summary>Svar</summary>

Rute sensitive forespørsler eller forespørsler uten nett til den lokale SLM-en; rute enkle, avgrensede oppgaver til den lokale SLM-en for hastighet og lav kostnad; rute krevende resonnering i flere trinn på ikke-sensitive data til en skymodell; og gå tilbake til den lokale SLM-en hvis skyen ikke er tilgjengelig, slik at agenten degraderes på en smidig måte i stedet for å slutte å fungere. Dette er modellruting (leksjon 16), med den lokale maskinen som en av modellene.
</details>

**8. Hva er et realistisk minimum for RAM når du kjører den lokale agenten i denne leksjonen, og hva får du med mer RAM?**

<details>
<summary>Svar</summary>

Rundt **8 GB** er et realistisk minimum; 16 GB+ er komfortabelt. Med mer RAM kan du kjøre større og mer kapable modeller og ha mer kontekst i minnet. En GPU eller NPU gir raskere inferens, men er ikke nødvendig — Foundry Local velger en CPU-versjon når ingen akselerator er tilgjengelig.
</details>

## Oppgave

Utvid den lokale ingeniørassistenten til en **lokal dokumentasjonsgjennomgår** for et lite prosjekt du velger (bruk gjerne en av leksjonsmappene i dette repoet).

Innleveringen skal:

1. **Indeksere en ekte dokumentasjons-/kodemappe** i Chroma (minst fem filer).
2. **Legg til et `find_todos`-verktøy** som skanner prosjektet etter kommentarer av typen `TODO`/`FIXME` og returnerer dem med fil- og linjenummer — med samme sandkassekontroll som `read_file`.
3. **Still agenten tre spørsmål** som tvinger den til å kombinere verktøy: ett rent RAG-spørsmål, ett som krever at den leser en bestemt fil, og ett som krever at den finner TODO-er.
4. **Mål det**: Ta tiden på hvert av de tre svarene, og noter dem i en markdown-celle. Kommenter om responstiden er akseptabel for arbeidsflyten du har tenkt deg.

Skriv deretter et kort avsnitt om **hva du ville flyttet til skyen, og hva du ville beholdt lokalt** for denne kodegjennomgangsagenten, og hvorfor. Du vurderes ut fra om de lokale komponentene er koblet riktig sammen, og om hybridresonnementet ditt er godt — ikke ut fra modellkvalitet.

## Oppsummering

I denne leksjonen bygde du en agent som kjører utelukkende på din egen maskin:

- **SLM-er** bytter bredde mot personvern, kostnader og frakoblet bruk — og utmerker seg når de **orkestrerer verktøy** i stedet for å inneholde all kunnskapen selv.
- **Foundry Local** kjører modeller på enheten via et **OpenAI-kompatibelt endepunkt**, slik at agentkoden din for skyen kan overføres med én linje endret.
- **Qwen-modeller med funksjonskall** gjør pålitelig lokal bruk av verktøy mulig — og dermed også lokale *agenter*.
- **Lokal RAG** (Chroma) og **lokal MCP** gir agenten funksjonalitet uten at noe forlater maskinen.
- **Hybridmønstre** lar deg rute etter sensitivitet og vanskelighetsgrad, med lokal kjøring som en smidig reserve.

Dette fullfører utrullingsløpet: Leksjon 16 skalerte agenter opp til Microsoft Foundry, og denne leksjonen skalerte dem ned til én enkelt arbeidsstasjon. Neste leksjon handler om å holde utrullede agenter sikre.

## Ytterligere ressurser

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasjon for Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasjon for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasjon for Qwen-funksjonskall</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vektordatabase</a>

## Forrige leksjon

[Utrulling av skalerbare agenter](../16-deploying-scalable-agents/README.md)

## Neste leksjon

[Sikring av AI-agenter](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->