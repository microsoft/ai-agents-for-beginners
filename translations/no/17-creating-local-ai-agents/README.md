# Oppretting av lokale AI-agenter med Microsoft Foundry Local og Qwen

![Oppretting av lokale AI-agenter](../../../translated_images/no/lesson-17-thumbnail.f86434c595a408fc.webp)

I forrige leksjon skalerte vi agenter *opp* til skyen. Denne gangen tar vi dem *ned* til én enkelt maskin. Når du er ferdig, har du en fungerende ingeniørassistent som resonnerer, bruker verktøy, leser filene dine og søker i dokumentasjonen din — **uten ett eneste inferenskall til skyen.**

Hvorfor skulle du ønske det? Her er tre grunner som stadig dukker opp i praktisk ingeniørarbeid:

- **Personvern.** Koden og dokumentene forlater aldri maskinen. Ingen ledetekst, kodebit eller kundedata krysser nettverksgrensen.
- **Kostnad.** Lokal inferens har ingen kostnad per token. Du kan iterere hele dagen for prisen av strømmen.
- **Frakoblet.** På et fly, i et sikkert anlegg eller under et avbrudd fungerer agenten fortsatt.

Ulempen er at du bytter ut en avansert skymodell med en **liten språkmodell (SLM)** som kjører på CPU-en, GPU-en eller NPU-en din. Denne leksjonen handler om å bygge agenter som er *gode* innenfor denne begrensningen, i stedet for å late som om den ikke finnes.

## Innledning

Denne leksjonen dekker:

- **Små språkmodeller (SLM-er)** — hva de er, hva de egner seg godt til, og hva de ikke egner seg til.
- **Microsoft Foundry Local** — en kjøretid som laster ned og kjører modeller på enheten gjennom et **OpenAI-kompatibelt API**.
- **Qwen-modeller for funksjonskall** — SLM-er som pålitelig genererer verktøykall, noe som gjør lokale *agenter* (til mer enn lokal chat) mulige.
- **Lokale verktøy, lokal RAG og lokal MCP** — gir agenten funksjonalitet uten skyen.
- **Hybride mønstre** — når du bør holde ting lokalt, og når du bør bruke skyen.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Forklare avveiningene ved SLM-er og velge passende bruksområder for lokale agenter.
- Kjøre en Qwen-modell lokalt med Foundry Local og koble til via det OpenAI-kompatible endepunktet.
- Bygge en verktøykallende agent som kjører utelukkende på arbeidsstasjonen din.
- Legge til lokal RAG over dine egne dokumenter ved hjelp av en lokal vektordatabase (Chroma).
- Koble agenten til en lokal MCP-server og vurdere hybride lokale/skyutforminger.

## Forutsetninger

Denne leksjonen forutsetter at du har fullført de tidligere leksjonene og er komfortabel med:

- [Verktøybruk](../04-tool-use/README.md) (Leksjon 4) og [Agentisk RAG](../05-agentic-rag/README.md) (Leksjon 5).
- [Agentprotokoller / MCP](../11-agentic-protocols/README.md) (Leksjon 11).
- Microsoft [Agent Framework](../14-microsoft-agent-framework/README.md) (Leksjon 14).

Du trenger også:

- En utviklerarbeidsstasjon. **8 GB RAM er et realistisk minimum**; 16 GB eller mer gir god plass. En GPU eller NPU hjelper, men er ikke nødvendig.
- **Microsoft Foundry Local** installert (se installasjonsdelen nedenfor).
- Python 3.12+ og pakkene i repositoriet [`requirements.txt`](../../../requirements.txt), samt `foundry-local-sdk` (2.x), `openai`, og `chromadb` for denne leksjonen.

## Små språkmodeller: Riktig verktøy for lokalt arbeid

En avansert skymodell har hundrevis av milliarder parametere og et datasenter i ryggen. En SLM har noen få milliarder parametere og må få plass i RAM-en på den bærbare datamaskinen din. Denne forskjellen gir tydelige forventninger.

**SLM-er egner seg godt til:**

- Strukturerte, avgrensede oppgaver — klassifisering, uttrekk og oppsummering av et kjent dokument.
- **Verktøykall** — avgjøre hvilken funksjon som skal kalles, og med hvilke argumenter.
- Rask, rimelig og privat iterering på dine egne data.

**SLM-er er svakere på:**

- Åpen resonnering i flere trinn over en stor kontekst.
- Bred verdenskunnskap (de har sett mindre og glemmer mer).

Den beste strategien for lokale agenter er derfor: **la SLM-en koordinere, og la verktøyene gjøre det tunge arbeidet.** Modellen trenger ikke å *kjenne* kodebasen din — den trenger å vite når den skal kalle `read_file` og `search_docs`. Det passer rett inn i styrkene til en SLM.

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

**Microsoft Foundry Local** er en lettvekts kjøretid som laster ned, administrerer og kjører modeller utelukkende på maskinen din. Den viktigste funksjonen for oss er at den tilbyr et **OpenAI-kompatibelt HTTP-endepunkt** — det betyr at OpenAI SDK og OpenAI-klienten i Microsoft Agent Framework fungerer med den ved kun å endre `base_url`. Alt du har lært om å bygge agenter, kan overføres direkte; det er bare endepunktet som flyttes fra skyen til `localhost`.

Foundry Local velger også automatisk den beste byggvarianten av en modell for maskinvaren din — en CPU-byggvariant, en CUDA-/GPU-byggvariant eller en NPU-byggvariant — slik at du slipper å optimalisere manuelt for hver maskin.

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

Når tjenesten kjører, har du et lokalt, OpenAI-kompatibelt endepunkt (vanligvis `http://localhost:PORT/v1`). Notatblokken bruker `foundry-local-sdk` til å laste ned og laste inn modellen og starte selve endepunktet, og leser deretter URL-en fra SDK-en, så du trenger ikke å hardkode porten.

## Qwen-funksjonskall: Hvorfor det er viktig

En agent er bare en agent hvis den kan kalle verktøy. Mange SLM-er kan chatte, men genererer upålitelige eller feilformaterte verktøykall. **Qwen** -modeller er trent for funksjonskall og genererer konsekvent velutformede verktøykallstrukturer — og det er nettopp dette som gjør en lokal chatmodell til en lokal *agent*.

Flyten er den vanlige løkken for verktøykall som du allerede kjenner, bare kjørt på enheten:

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

Dokumentsøk er der lokale agenter virkelig kommer til sin rett. I stedet for å håpe at SLM-en husker dokumentasjonen til rammeverket ditt, bygger du inn dokumentene i en **lokal vektordatabase** og lar agenten hente de relevante tekstutdragene ved behov.

Vi bruker **Chroma**, et innebygd vektorlager som kjører i samme prosess, uten noen server å administrere. Hele pipelinen er lokal: lokal innebyggingsmodell → lokale vektorer → lokal gjenfinning → lokal SLM.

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

[MCP](../11-agentic-protocols/README.md) er en transport, ikke en skytjeneste. En MCP-server kan kjøre som en lokal prosess på `stdio`, og eksponere verktøy for agenten via standardprotokollen. Dermed kan du bruke det voksende økosystemet av MCP-servere — filsystemtilgang, git-operasjoner og databasespørringer — helt frakoblet.

Sikkerhetsbildet er annerledes enn i skyen, men sikkerhet er ikke fraværende: En lokal MCP-server kjører fortsatt med brukerrettighetene dine, så avgrens hva den får tilgang til (en prosjektmappe, ikke hele hjemmemappen din) og behandle resultatene som inndata som må valideres.

## Hybride mønstre med sky og lokalt

Lokal først betyr ikke bare lokalt. Modne systemer ruter etter sensitivitet og vanskelighetsgrad:

| Situasjon | Hvor det kjøres |
| --- | --- |
| Sensitiv kode / data eller frakoblet | **Lokal SLM** |
| Enkel, avgrenset oppgave | **Lokal SLM** (rimelig, rask) |
| Vanskelig resonnering i flere trinn med ikke-sensitive data | **Skymodell** |
| Alt under et avbrudd | **Lokal SLM** (smidig degradering) |

Dette gjenspeiler **modellruting** ideen fra leksjon 16 — bortsett fra at én av «modellene» nå er din egen maskin. Et robust design går over til lokalt når skyen ikke er tilgjengelig, slik at agentens kvalitet svekkes i stedet for at den slutter å fungere helt.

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

## Praktisk øvelse: En lokal ingeniørassistent

Åpne [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) og jobb deg gjennom den. Du skal bygge en **lokal ingeniørassistent** som kjører utelukkende på arbeidsstasjonen din, og som kan:

1. **Kalle verktøy** — via Qwen-funksjonskall gjennom Foundry Local.
2. **Utføre lokale filoperasjoner** — liste opp og lese filer i en prosjektmappe.
3. **Analysere kode** — rapportere grunnleggende måltall for en kildefil.
4. **Søke i dokumentasjon** — lokal RAG over en dokumentasjonsmappe med Chroma.
5. **Bruke MCP** — koble til en lokal MCP-server (med et ryddig hopp over hvis ingen er konfigurert).

Ingen inferens i skyen brukes på noe tidspunkt.

### Gjennomgang

Assistenten kobler til Foundry Local via det OpenAI-kompatible endepunktet, så agentkoden ser nesten identisk ut med koden fra sky-leksjonene — det er bare klienten som endres:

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

Legg merke til sandkassesjekken — selv lokalt er et verktøy som leser vilkårlige filstier en risiko. Notatblokken avgrenser hvert verktøy til én enkelt prosjekthovedmappe.

## Kunnskapstest

Test forståelsen din før du går videre til oppgaven.

**1. Oppgi to konkrete grunner til å kjøre en agent lokalt i stedet for i skyen.**

<details>
<summary>Svar</summary>

To av følgende: **personvern** (kode og data forlater aldri maskinen), **kostnad** (ingen inferenskostnad per token)og **mulighet for frakoblet bruk** (fungerer uten nettverk — på et fly, i et sikkert anlegg eller under et avbrudd). Lovpålagte/krav om etterlevelse som forbyr at data sendes ut av enheten, er en vanlig grunn til å prioritere personvern.
</details>

**2. Hva er den anbefalte arbeidsdelingen mellom en SLM og verktøyene dens i en lokal agent, og hvorfor?**

<details>
<summary>Svar</summary>

La SLM-en **koordinere** (avgjøre hvilket verktøy som skal kalles, og med hvilke argumenter) og la **verktøyene gjøre det tunge arbeidet** (lese filer, hente dokumenter og beregne resultater). SLM-er er gode på avgrensede beslutninger, som valg av verktøy, men svakere på bred kunnskap og langvarig resonnering i flere trinn. Å lene seg på verktøy utnytter derfor styrkene deres.
</details>

**3. Hva gjør det mulig å bruke agentkode fra skyen på nytt med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local tilbyr et **OpenAI-kompatibelt HTTP-endepunkt**. OpenAI SDK og OpenAI-klienten i Agent Framework fungerer med det ved kun å endre `base_url` (og bruke en lokal plassholder for API-nøkkelen). Alt annet ved agentkoden forblir uendret.
</details>

**4. Hvorfor bruker vi spesifikt en Qwen-modell for funksjonskall i stedet for en hvilken som helst SLM?**

<details>
<summary>Svar</summary>

Fordi en agent må kunne generere pålitelige, velutformede **verktøykall**. Mange SLM-er kan chatte, men genererer feilformaterte eller inkonsekvente verktøykallstrukturer. Qwen-modeller er trent for funksjonskall og genererer konsekvente verktøykall, noe som gjør en lokal chatmodell til en fungerende lokal agent.
</details>

**5. Hvilke komponenter kjøres på maskinen i den lokale RAG-pipelinen?**

<details>
<summary>Svar</summary>

Alle: innebyggingsmodellen, vektordatabasen (Chroma, på disk), gjenfinningssteget og SLM-en. Dokumenter bygges inn lokalt, lagres lokalt og hentes lokalt, og en lokal modell resonnerer over dem — ingen komponent berører skyen.
</details>

**6. En lokal MCP-server kjører på maskinen din. Betyr det at den automatisk er trygg? Hvilket forholdsregler bør du fortsatt ta?**

<details>
<summary>Svar</summary>

Nei. En lokal MCP-server kjører med brukerrettighetene dine, så den kan få tilgang til alt du selv kan. Begrens den til det den trenger (for eksempel én enkelt prosjektmappe i stedet for hele hjemmemappen din) og behandle resultatene som inndata som må valideres før du handler på dem.
</details>

**7. Beskriv en fornuftig rutingsregel som kombinerer lokal modell og sky.**

<details>
<summary>Svar</summary>

Ruting av sensitive forespørsler eller forespørsler uten nettilgang til den lokale SLM-en; ruting av enkle, avgrensede oppgaver til den lokale SLM-en for hastighet og kostnad; ruting av krevende resonnering i flere trinn med ikke-sensitive data til en skymodell; og bruk av den lokale SLM-en som reserve hvis skyen ikke er tilgjengelig, slik at agentens kvalitet svekkes på en kontrollert måte i stedet for at den slutter å fungere. Dette er modellruting (leksjon 16) med den lokale maskinen som én av modellene.
</details>

**8. Hva er et realistisk minimum for RAM når du kjører den lokale agenten i denne leksjonen, og hva får du med mer RAM?**

<details>
<summary>Svar</summary>

Rundt **8 GB** er et realistisk minimum; 16 GB eller mer gir god plass. Mer RAM lar deg kjøre større og mer kapable modeller og holde mer kontekst i minnet. En GPU eller NPU gjør inferensen raskere, men er ikke nødvendig — Foundry Local velger en CPU-byggvariant når ingen akselerator er tilgjengelig.
</details>

## Oppgave

Videreutvikle den lokale ingeniørassistenten til en **lokal dokumentasjonskontrollør** for et lite prosjekt du velger selv (bruk gjerne en av leksjonsmappene i dette repositoriet).

Innleveringen skal:

1. **Indeksere en ekte dokumentasjons-/kode-mappe** i Chroma (med minst fem filer).
2. **Legg til et `find_todos` tool** som skanner prosjektet etter `TODO`/`FIXME` kommentarer og returnerer dem med fil- og linjenummer – med samme sandbox-kontroll som `read_file`.
3. **Still agenten tre spørsmål** som tvinger den til å kombinere verktøy: ett rent RAG-spørsmål, ett som krever at den leser en bestemt fil, og ett som krever at den finner TODO-er.
4. **Mål det**: ta tiden på hvert av de tre svarene og noter dem i en Markdown-celle. Kommenter om ventetiden er akseptabel for arbeidsflyten du har tenkt å bruke.

Skriv deretter et kort avsnitt om **hva du ville flyttet til skyen, og hva du ville beholdt lokalt** for denne løsningen, og hvorfor. Du blir vurdert ut fra om de lokale komponentene er koblet riktig sammen, og om den hybride resonneringen din er god – ikke ut fra modellkvaliteten.

## Oppsummering

I denne leksjonen bygde du en agent som kjører helt på din egen maskin:

- **SLM-er** bytter bredde ut med personvern, lave kostnader og offline-drift – og utmerker seg når de **orkestrerer verktøy** i stedet for å inneha all kunnskapen selv.
- **Foundry Local** betjener modeller på enheten via et **OpenAI-kompatibelt endepunkt**, slik at skykoden for agenten din kan overføres med én linjes endring.
- **Qwen-modeller for funksjonskall** gjør pålitelig lokal verktøybruk mulig – og dermed blir lokale *agenter* mulige.
- **Lokal RAG** (Chroma) og **lokal MCP** gir agenten funksjonalitet uten at noe forlater maskinen.
- **Hybride mønstre** lar deg rute etter sensitivitet og vanskelighetsgrad, med lokal kjøring som et fleksibelt reservealternativ.

Dette fullfører utrullingsforløpet: I leksjon 16 skalerte du agenter opp til Microsoft Foundry, og i denne leksjonen skalerte du dem ned til én enkelt arbeidsstasjon. Neste leksjon handler om å holde utrullede agenter sikre.

## Ytterligere ressurser

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasjon for Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasjon for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasjon for Qwen-funksjonskall</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektordatabase</a>

## Forrige leksjon

[Distribuere skalerbare agenter](../16-deploying-scalable-agents/README.md)

## Neste leksjon

[Sikre AI-agenter](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->