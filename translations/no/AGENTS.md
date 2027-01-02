# AGENTS.md

## Prosjektoversikt

Dette repositoriet inneholder «AI Agents for Beginners» – et omfattende opplæringskurs som lærer deg alt du trenger for å bygge KI-agenter. Kurset består av 18 leksjoner (nummerert 00–18) som dekker grunnleggende konsepter, designmønstre, rammeverk, produksjonssetting, lokale/agenter på enheten og sikkerhet for KI-agenter.

**Nøkkelteknologier:**
- Python 3.12+
- Jupyter-notatbøker for interaktiv læring
- KI-rammeverk: Microsoft Agent Framework (MAF)
- Skyplattform: Microsoft Foundry og Microsoft Foundry Agent Service

**Arkitektur:**
- Leksjonsbasert struktur (Katalogene 00–18)
- Hver leksjon inneholder: README-dokumentasjon og kodeeksempler (Jupyter-notatbøker)og bilder
- Flerspråklig støtte via et automatisert oversettelsessystem
- Python-notatbøker på tvers av leksjonene, hovedsakelig med Microsoft Agent Framework for eksempler i skyen, med unntak for leverandørspesifikke løsninger og lokale kjøremiljøer

## Oppsettskommandoer

### Forutsetninger
- Python 3.12 eller nyere
- Azure-abonnement (for Microsoft Foundry)
- Azure CLI installert og autentisert (`az login`)

### Første oppsett

1. **Klon eller forgren repositoriet:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Opprett og aktiver et virtuelt Python-miljø:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installer avhengigheter:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Konfigurer miljøvariabler:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Nødvendige miljøvariabler

For **Microsoft Foundry** (Obligatorisk):
- `AZURE_AI_PROJECT_ENDPOINT` - Endepunkt for Microsoft Foundry-prosjektet
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Navn på modelldistribusjon (f.eks. gpt-5-mini)

For den **valgfrie søkeintegrasjonen i leksjon 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) tjenesteendepunkt
- `AZURE_SEARCH_API_KEY` - Spørringsnøkkel for en eksisterende indeks. Python-notatboken i leksjon 05 bruker data i minnet.

Autentisering: Kjør `az login` før du kjører notatbøkene (bruker `AzureCliCredential`).

## Utviklingsarbeidsflyt

### Kjøre Jupyter-notatbøker

Hver leksjon inneholder flere Jupyter-notatbøker for ulike rammeverk:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Gå til en leksjonskatalog** (f.eks. `01-intro-to-ai-agents/code_samples/`)

3. **Åpne og kjør notatbøkene:**
   - `*-python-agent-framework.ipynb` - Med Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Med Microsoft Agent Framework (.NET)

### Arbeide med Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Krever Azure-abonnement
- Bruker `FoundryChatClient` for prosjektets Responses API; `as_agent()` oppretter en agent i prosessen, ikke en portalressurs.
- Klar for produksjon med innebygd observerbarhet
- Filnavnmønster: `*-python-agent-framework.ipynb`

## Instruksjoner for testing

Dette er et opplæringsrepository med eksempelkode, ikke produksjonskode med automatiserte tester. Slik kan du kontrollere oppsettet og endringene dine:

### Manuell testing

1. **Test Python-miljøet:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Test kjøring av notatbøker:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Kontroller miljøvariabler:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Kjøre enkeltstående notatbøker

Åpne notatbøker i Jupyter og kjør cellene i rekkefølge. Hver notatbok er selvstendig og inneholder:
- Importsetninger
- Konfigurasjonslasting
- Eksempelimplementasjoner av agenter
- Forventede resultater i Markdown-celler

### Røykprøving av distribuerte agenter

For leksjoner der en agent distribueres som en Microsoft Foundry-agent driftet i skyen (01, 04, 05, 16), inneholder repositoriet kataloger med røykprøver under `tests/` som kjøres av `.github/workflows/smoke-test.yml` arbeidsflyten via handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Dette er en enkel kontroll etter distribusjon (er agenten tilgjengelig og følger den grunnleggende forventninger til ledetekster?), som supplerer evalueringsarbeidsflyten i leksjon 10 og 16. Se [testenes/README.md](./tests/README.md) for oversikten som kobler kataloger, leksjoner og agenter. Leksjon 17 kjøres lokalt med Foundry Local og har ikke noe driftet endepunkt, så den valideres ved å kjøre notatboken direkte.

## Kodestil

### Python-konvensjoner

- **Python-versjon**: 3.12+
- **Kodestil**: Følg standardkonvensjonene i Python PEP 8
- **Notatbøker**: Bruk tydelige Markdown-celler til å forklare konsepter
- **Importer**: Grupper etter standardbibliotek, tredjepartsbiblioteker og lokale importer

### Konvensjoner for Jupyter-notatbøker

- Legg inn beskrivende Markdown-celler før kodeceller
- Legg til eksempler på resultater i notatbøkene som referanse
- Bruk tydelige variabelnavn som samsvarer med leksjonens konsepter
- Hold kjørerekkefølgen for notatboken lineær (celle 1 → 2 → 3...)

### Filorganisering

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Bygging og distribusjon

### Bygge dokumentasjon

Dette repositoriet bruker Markdown til dokumentasjon:
- README.md-filer i hver leksjonsmappe
- Hovedfilen README.md i roten av repositoriet
- Automatisert oversettelsessystem via GitHub Actions

### CI/CD-arbeidsflyt

Ligger i `.github/workflows/`:

1. **co-op-translator.yml** - Automatisk oversettelse til over 50 språk
2. **welcome-issue.yml** - Ønsker nye opprettere av saker velkommen
3. **welcome-pr.yml** - Ønsker bidragsytere til nye pull-forespørsler velkommen

### Distribusjon

Dette er et opplæringsrepository – det finnes ingen distribusjonsprosess. Brukere kan:
1. Forgrene eller klone repositoriet
2. Kjøre notatbøker lokalt eller i GitHub Codespaces
3. Lære ved å endre og eksperimentere med eksemplene

## Retningslinjer for pull-forespørsler

### Før du sender inn

1. **Test endringene dine:**
   - Kjør alle berørte notatbøker fra start til slutt
   - Kontroller at alle celler kjøres uten feil
   - Kontroller at resultatene er passende

2. **Oppdateringer av dokumentasjon:**
   - Oppdater README.md hvis du legger til nye konsepter
   - Legg til kommentarer i notatbøker for kompleks kode
   - Sørg for at Markdown-cellene forklarer formålet

3. **Filendringer:**
   - Unngå å legge til `.env` filer i versjonskontroll (bruk `.env.example`)
   - Ikke legg til `venv/` eller `__pycache__/` kataloger i versjonskontroll
   - Behold resultatene fra notatbøker når de demonstrerer konsepter
   - Fjern midlertidige filer og sikkerhetskopier av notatbøker (`*-backup.ipynb`)

### Format for PR-titler

Bruk beskrivende titler:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Påkrevde kontroller

- Notatbøker skal kunne kjøres uten feil
- README-filer skal være tydelige og korrekte
- Følg eksisterende kodemønstre i repositoriet
- Sørg for konsistens med andre leksjoner

## Flere merknader

### Vanlige fallgruver

1. **Uoverensstemmelse i Python-versjon:**
   - Kontroller at Python 3.12+ brukes
   - Noen pakker fungerer kanskje ikke med eldre versjoner
   - Bruk `python3 -m venv` for å angi Python-versjonen eksplisitt

2. **Miljøvariabler:**
   - Opprett alltid `.env` fra `.env.example`
   - Ikke legg til `.env` filen i versjonskontroll (den ligger i `.gitignore`)
   - Logg på med `az login` for nøkkelfri Entra ID-autentisering

3. **Pakkekonflikter:**
   - Bruk et nytt virtuelt miljø
   - Installer fra `requirements.txt` i stedet for enkeltpakker
   - Noen notatbøker kan kreve flere pakker som er nevnt i Markdown-cellene

4. **Azure-tjenester:**
   - Azure AI-tjenester krever et aktivt abonnement
   - Noen funksjoner er regionspesifikke
   - Kontroller at Azure OpenAI-modelldistribusjonen støtter Responses API

### Læringsløp

Anbefalt progresjon gjennom leksjonene:
1. **00-course-setup** - Begynn her for å sette opp miljøet
2. **01-intro-to-ai-agents** - Forstå det grunnleggende om KI-agenter
3. **02-explore-agentic-frameworks** - Lær om ulike rammeverk
4. **03-agentic-design-patterns** - Sentrale designmønstre
5. Fortsett sekvensielt gjennom de nummererte leksjonene

### Valg av rammeverk

Velg rammeverk og kjøremiljø ut fra målene dine:
- **De fleste Python-eksemplene for skyen**: Microsoft Agent Framework (MAF) med `FoundryChatClient`; `as_agent()` oppretter en agent i prosessen.
- **Unntak**: Noen eksempler kaller Azure OpenAI direkte, og leksjon 17 bruker Foundry Local. Se leksjonens README for forutsetningene.
- **Ledetekstagenter på serversiden** krever et eksplisitt kall for å opprette en agentversjon. Drift av rammeverkskode er et separat distribusjonstrinn; se leksjon 02 og 16.

### Få hjelp

- Bli med i [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Se README-filene for leksjonene for spesifikk veiledning
- Sjekk hovedfilen [README.md](./README.md) for en oversikt over kurset
- Se [Kursoppsett](./00-course-setup/README.md) for detaljerte instruksjoner for oppsett

### Bidra

Dette er et åpent opplæringsprosjekt. Bidrag er velkomne:
- Forbedre kodeeksempler
- Rett skrivefeil eller feil
- Legg til forklarende kommentarer
- Foreslå nye leksjonsemner
- Oversett til flere språk

Se [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) for aktuelle behov.

## Prosjektspesifikk kontekst

### Støtte for flere språk

Dette repositoriet bruker et automatisert oversettelsessystem:
- Støtte for over 50 språk
- Oversettelser i `/translations/<lang-code>/` kataloger
- GitHub Actions-arbeidsflyten håndterer oversettelsesoppdateringer
- Kildefilene er på engelsk i roten av repositoriet

### Leksjonsstruktur

Hver leksjon følger et konsekvent mønster:
1. Videominiatyrbilde med lenke
2. Skriftlig leksjonsinnhold (README.md)
3. Kodeeksempler i flere rammeverk
4. Læringsmål og forutsetninger
5. Lenker til ekstra læringsressurser

### Navngiving av kodeeksempler

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Leksjon 1, MAF Python
- `14-sequential.ipynb` - Leksjon 14, avanserte MAF-mønstre
- `16-python-agent-framework.ipynb` - Leksjon 16, kundestøtteagent for produksjon
- `17-local-agent-foundry-local.ipynb` - Leksjon 17, lokal agent med Foundry Local + Qwen

### Spesialkataloger

- `translated_images/` - Lokaliserte bilder for oversettelser
- `images/` - Originalbilder for engelsk innhold
- `.devcontainer/` - Konfigurasjon for VS Code-utviklingscontainer
- `.github/` - GitHub Actions-arbeidsflyter og maler

### Avhengigheter

Viktige pakker fra `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework og kursintegrasjoner
- `azure-ai-projects` - Microsoft Foundry-prosjekter og agentversjoner
- `azure-identity` - Azure-autentisering (AzureCliCredential)
- `azure-search-documents` - Azure AI Search-integrasjon
- `mcp[cli]` - Støtte for Model Context Protocol

Valgfrie eksterne A2A-klienter bruker `agent-framework-a2a` og `a2a-sdk`, festet separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->