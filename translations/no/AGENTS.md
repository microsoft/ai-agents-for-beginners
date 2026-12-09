# AGENTS.md

## Prosjektoversikt

Dette repositoriet inneholder «AI Agents for Beginners» – et omfattende opplæringskurs som dekker alt som trengs for å bygge AI-agenter. Kurset består av 18 leksjoner (nummerert 00–18) som dekker grunnleggende konsepter, designmønstre, rammeverk, produksjonsutrulling, lokale/enhetsbaserte agenter og sikkerhet for AI-agenter.

**Viktige teknologier:**
- Python 3.12+
- Jupyter Notebooks for interaktiv læring
- AI-rammeverk: Microsoft Agent Framework (MAF)
- Skyplattform: Microsoft Foundry og Microsoft Foundry Agent Service

**Arkitektur:**
- Leksjonsbasert struktur (katalogene 00–18)
- Hver leksjon inneholder: README-dokumentasjon, kodeeksempler (Jupyter-notatbøker), og bilder
- Støtte for flere språk via et automatisert oversettelsessystem
- Python-notatbøker i leksjonene, hovedsakelig med Microsoft Agent Framework for skyeksempler, med unntak for leverandørspesifikke og lokale kjøremiljøer

## Oppsettkommandoer

### Forutsetninger
- Python 3.12 eller nyere
- Azure-abonnement (for Microsoft Foundry)
- Azure CLI installert og autentisert (`az login`)

### Første oppsett

1. **Klon eller opprett en fork av repositoriet:**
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

4. **Sett opp miljøvariabler:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Påkrevde miljøvariabler

For **Microsoft Foundry** (Påkrevd):
- `AZURE_AI_PROJECT_ENDPOINT` - endepunkt for Microsoft Foundry-prosjektet
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - navn på modellutrullingen (f.eks. gpt-5-mini)

For den **valgfrie søkeintegrasjonen i leksjon 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - tjenesteendepunkt for Foundry IQ (Azure AI Search) tjenesten
- `AZURE_SEARCH_API_KEY` - spørringsnøkkel for en eksisterende indeks. Python-notatboken i leksjon 05 bruker data i minnet.

Autentisering: Kjør `az login` før du kjører notatbøker (bruker `AzureCliCredential`).

## Utviklingsarbeidsflyt

### Kjøre Jupyter-notatbøker

Hver leksjon inneholder flere Jupyter-notatbøker for ulike rammeverk:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Gå til en leksjonskatalog** (f.eks. `01-intro-to-ai-agents/code_samples/`)

3. **Åpne og kjør notatbøker:**
   - `*-python-agent-framework.ipynb` - Bruker Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Bruker Microsoft Agent Framework (.NET)

### Arbeide med Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Krever Azure-abonnement
- Bruker `FoundryChatClient` for prosjektets Responses API; `as_agent()` oppretter en agent i prosessen, ikke en portalressurs.
- Klar for produksjon med innebygd observerbarhet
- Filmønster: `*-python-agent-framework.ipynb`

## Testinstruksjoner

Dette er et opplæringsrepositorium med eksempelkode, ikke produksjonskode med automatiserte tester. Slik kontrollerer du oppsettet og endringene:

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

3. **Kontroller miljøvariablene:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Kjøre enkeltstående notatbøker

Åpne notatbøkene i Jupyter og kjør cellene i rekkefølge. Hver notatbok er selvstendig og inneholder:
- Importsetninger
- Innlasting av konfigurasjon
- Eksempler på agentimplementeringer
- Forventede resultater i Markdown-celler

### Røyktesting av utrullede agenter

For leksjoner der en agent er utrullet som en driftet Microsoft Foundry-agent (01, 04, 05, 16), inneholder repositoriet røyktestkataloger under `tests/` som kjøres av arbeidsflyten `.github/workflows/smoke-test.yml` via handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Disse er en enkel kontroll etter utrulling (er agenten tilgjengelig og følger den grunnleggende forventninger til promptene?), som supplerer evalueringspipelinen i leksjon 10 og 16. Se [tests/README.md](./tests/README.md) for koblingen mellom katalog, leksjon og agent. Leksjon 17 kjører lokalt med Foundry Local og har ikke noe driftet endepunkt, så den valideres ved å kjøre notatboken direkte.

## Kodestil

### Python-konvensjoner

- **Python-versjon**: 3.12+
- **Kodestil**: Følg standardkonvensjonene i Python PEP 8
- **Notatbøker**: Bruk tydelige Markdown-celler til å forklare konsepter
- **Importer**: Grupper importer etter standardbibliotek, tredjeparter og lokale moduler

### Konvensjoner for Jupyter-notatbøker

- Ta med beskrivende Markdown-celler før kodeceller
- Legg til eksempler på utdata i notatbøkene som referanse
- Bruk tydelige variabelnavn som samsvarer med leksjonens konsepter
- Hold kjøringsrekkefølgen i notatboken lineær (celle 1 → 2 → 3...)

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

## Bygging og utrulling

### Bygge dokumentasjon

Dette repositoriet bruker Markdown til dokumentasjon:
- README.md-filer i hver leksjonsmappe
- Hovedfilen README.md i rotkatalogen til repositoriet
- Automatisert oversettelsessystem via GitHub Actions

### CI/CD-pipeline

Ligger i `.github/workflows/`:

1. **co-op-translator.yml** - Automatisk oversettelse til over 50 språk
2. **welcome-issue.yml** - Ønsker nye som oppretter saker, velkommen
3. **welcome-pr.yml** - Ønsker nye bidragsytere med pull requests velkommen

### Utrulling

Dette er et opplæringsrepositorium – det har ingen utrullingsprosess. Brukere:
1. Oppretter en fork eller kloner repositoriet
2. Kjører notatbøker lokalt eller i GitHub Codespaces
3. Lærer ved å endre og eksperimentere med eksemplene

## Retningslinjer for pull requests

### Før innsending

1. **Test endringene dine:**
   - Kjør berørte notatbøker i sin helhet
   - Kontroller at alle celler kjøres uten feil
   - Kontroller at utdataene er passende

2. **Dokumentasjonsoppdateringer:**
   - Oppdater README.md hvis du legger til nye konsepter
   - Legg til kommentarer i notatbøker for kompleks kode
   - Sørg for at Markdown-cellene forklarer formålet

3. **Filendringer:**
   - Unngå å sjekke inn `.env` -filer (bruk `.env.example`)
   - Ikke sjekk inn `venv/` eller `__pycache__/` -kataloger
   - Behold utdata fra notatbøker når de demonstrerer konsepter
   - Fjern midlertidige filer og sikkerhetskopier av notatbøker (`*-backup.ipynb`)

### Format for PR-tittel

Bruk beskrivende titler:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Påkrevde kontroller

- Notatbøker skal kunne kjøres uten feil
- README-filer skal være tydelige og korrekte
- Følg eksisterende kodemønstre i repositoriet
- Oppretthold samsvar med andre leksjoner

## Ytterligere merknader

### Vanlige fallgruver

1. **Feil Python-versjon:**
   - Sørg for at Python 3.12+ brukes
   - Noen pakker fungerer kanskje ikke med eldre versjoner
   - Bruk `python3 -m venv` for å angi Python-versjonen eksplisitt

2. **Miljøvariabler:**
   - Opprett alltid `.env` fra `.env.example`
   - Ikke sjekk inn `.env` -filen (den er i `.gitignore`)
   - Logg inn med `az login` for nøkkelfri Entra ID-autentisering

3. **Pakkekonflikter:**
   - Bruk et nytt virtuelt miljø
   - Installer fra `requirements.txt` i stedet for enkeltpakker
   - Noen notatbøker kan kreve ekstra pakker som er nevnt i Markdown-cellene

4. **Azure-tjenester:**
   - Azure AI-tjenester krever et aktivt abonnement
   - Noen funksjoner er regionspesifikke
   - Sørg for at Azure OpenAI-modellutrullingen støtter Responses API

### Læringsløp

Anbefalt progresjon gjennom leksjonene:
1. **00-course-setup** - Start her for å sette opp miljøet
2. **01-intro-to-ai-agents** - Forstå det grunnleggende om AI-agenter
3. **02-explore-agentic-frameworks** - Lær om ulike rammeverk
4. **03-agentic-design-patterns** - Grunnleggende designmønstre
5. Fortsett gjennom de nummererte leksjonene i rekkefølge

### Valg av rammeverk

Velg rammeverk og kjøremiljø ut fra målene dine:
- **De fleste Python-eksempler for skyen**: Microsoft Agent Framework (MAF) med `FoundryChatClient`; `as_agent()` oppretter en agent i prosessen.
- **Unntak**: Noen eksempler kaller Azure OpenAI direkte, og leksjon 17 bruker Foundry Local. Se leksjonens README for forutsetningene.
- **Promptbaserte agenter på serversiden** krever et eksplisitt kall for å opprette en agentversjon. Drift av rammeverkskode er et separat utrullingstrinn; se leksjon 02 og 16.

### Få hjelp

- Bli med i [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Se leksjonenes README-filer for spesifikk veiledning
- Se hovedfilen [README.md](./README.md) for en kursoversikt
- Se [Kursoppsett](./00-course-setup/README.md) for detaljerte oppsettinstruksjoner

### Bidra

Dette er et åpent opplæringsprosjekt. Bidrag er velkomne:
- Forbedre kodeeksempler
- Rett skrivefeil eller andre feil
- Legg til oppklarende kommentarer
- Foreslå nye leksjonstemaer
- Oversett til flere språk

Se [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) for aktuelle behov.

## Prosjektspesifikk kontekst

### Støtte for flere språk

Dette repositoriet bruker et automatisert oversettelsessystem:
- Støtter over 50 språk
- Oversettelser i `/translations/<lang-code>/` -kataloger
- En GitHub Actions-arbeidsflyt håndterer oversettelsesoppdateringer
- Kildefilene er på engelsk og ligger i rotkatalogen til repositoriet

### Leksjonsstruktur

Hver leksjon følger et fast mønster:
1. Miniatyrbilde av video med lenke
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

### Spesielle kataloger

- `translated_images/` - Lokaliserte bilder for oversettelser
- `images/` - Originalbilder for engelsk innhold
- `.devcontainer/` - Konfigurasjon av utviklingscontainer for VS Code
- `.github/` - GitHub Actions-arbeidsflyter og maler

### Avhengigheter

Viktige pakker fra `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework og kursintegrasjoner
- `azure-ai-projects` - Microsoft Foundry-prosjekter og agentversjoner
- `azure-identity` - Azure-autentisering (AzureCliCredential)
- `azure-search-documents` - Azure AI Search-integrasjon
- `mcp[cli]` - støtte for Model Context Protocol

Valgfrie eksterne A2A-klienter bruker `agent-framework-a2a` og `a2a-sdk`, som er versjonslåst separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->