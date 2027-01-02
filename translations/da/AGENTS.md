# AGENTS.md

## Projektoversigt

Dette arkiv indeholder "AI Agents for Beginners" – et omfattende undervisningsforløb, der lærer dig alt, hvad du skal bruge for at bygge AI-agenter. Forløbet består af 18 lektioner (nummereret 00-18) der dækker grundlæggende begreber, designmønstre, frameworks, produktionsudrulning, lokale/agenter på enheden og sikkerhed for AI-agenter.

**Nøgleteknologier:**
- Python 3.12+
- Jupyter Notebooks til interaktiv læring
- AI-frameworks: Microsoft Agent Framework (MAF)
- Cloudplatform: Microsoft Foundry og Microsoft Foundry Agent Service

**Arkitektur:**
- Lektionsbaseret struktur (mapperne 00-18)
- Hver lektion indeholder: README-dokumentation, kodeeksempler (Jupyter-notebooks)og billeder
- Flersproget understøttelse via et automatiseret oversættelsessystem
- Python-notebooks på tværs af lektionerne, primært med Microsoft Agent Framework til cloud-eksempler, med undtagelser for udbyderspecifikke løsninger og lokale runtime-miljøer

## Opsætningskommandoer

### Forudsætninger
- Python 3.12 eller nyere
- Azure-abonnement (til Microsoft Foundry)
- Azure CLI installeret og godkendt (`az login`)

### Indledende opsætning

1. **Klon eller fork arkivet:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Opret og aktivér et virtuelt Python-miljø:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installer afhængigheder:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Konfigurer miljøvariabler:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Påkrævede miljøvariabler

Til **Microsoft Foundry** (Påkrævet):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry-projektets slutpunkt
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Modeludrulningens navn (f.eks. gpt-5-mini)

Til den **valgfrie søgeintegration i lektion 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) tjenestens slutpunkt
- `AZURE_SEARCH_API_KEY` - Forespørgselsnøgle til et eksisterende indeks. Python-notebooken i lektion 05 bruger data i hukommelsen.

Godkendelse: Kør `az login` før du kører notebooks (bruger `AzureCliCredential`).

## Udviklingsworkflow

### Kørsel af Jupyter-notebooks

Hver lektion indeholder flere Jupyter-notebooks til forskellige frameworks:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Gå til en lektionsmappe** (f.eks. `01-intro-to-ai-agents/code_samples/`)

3. **Åbn og kør notebooks:**
   - `*-python-agent-framework.ipynb` - Med Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Med Microsoft Agent Framework (.NET)

### Arbejde med Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Kræver et Azure-abonnement
- Bruger `FoundryChatClient` til projektets Responses API; `as_agent()` opretter en agent i processen, ikke en portalressource.
- Produktionsklar med indbygget observerbarhed
- Filnavnemønster: `*-python-agent-framework.ipynb`

## Testvejledning

Dette er et undervisningsarkiv med eksempelkode snarere end produktionskode med automatiserede tests. Sådan kan du kontrollere din opsætning og dine ændringer:

### Manuel test

1. **Test Python-miljøet:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Test kørsel af notebooks:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Kontrollér miljøvariabler:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Kørsel af individuelle notebooks

Åbn notebooks i Jupyter, og kør cellerne i rækkefølge. Hver notebook er selvstændig og indeholder:
- Import-sætninger
- Indlæsning af konfiguration
- Eksempler på agentimplementeringer
- Forventede output i Markdown-celler

### Smoke-test af udrullede agenter

For lektioner, hvor en agent udrulles som en Microsoft Foundry-hostet agent (01, 04, 05, 16)indeholder arkivet smoke-testkataloger under `tests/` som køres af `.github/workflows/smoke-test.yml` workflowet via handlingen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Disse fungerer som en letvægtskontrol efter udrulning (er agenten tilgængelig og følger den grundlæggende forventninger til prompts?)og supplerer evalueringspipelinen i lektion 10 og 16. Se [testenes/README.md](./tests/README.md) for en oversigt over sammenhængen mellem katalog, lektion og agent. Lektion 17 køres lokalt med Foundry Local og har intet hostet slutpunkt, så den valideres ved at køre dens notebook direkte.

## Kodestil

### Python-konventioner

- **Python-version**: 3.12+
- **Kodestil**: Følg standardkonventionerne i Python PEP 8
- **Notebooks**: Brug tydelige Markdown-celler til at forklare begreber
- **Imports**: Gruppér imports efter standardbibliotek, tredjepart og lokale imports

### Konventioner for Jupyter-notebooks

- Medtag beskrivende Markdown-celler før kodeceller
- Tilføj eksempler på output i notebooks til reference
- Brug tydelige variabelnavne, der passer til lektionens begreber
- Hold rækkefølgen for kørsel af notebooks lineær (celle 1 → 2 → 3...)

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

## Build og udrulning

### Opbygning af dokumentation

Dette arkiv bruger Markdown til dokumentation:
- README.md-filer i hver lektionsmappe
- Den primære README.md i arkivets rodmappe
- Automatiseret oversættelsessystem via GitHub Actions

### CI/CD-pipeline

Findes i `.github/workflows/`:

1. **co-op-translator.yml** - Automatisk oversættelse til mere end 50 sprog
2. **welcome-issue.yml** - Byder nye oprettere af issues velkommen
3. **welcome-pr.yml** - Byder bidragydere til nye pull requests velkommen

### Udrulning

Dette er et undervisningsarkiv – der er ingen udrulningsproces. Brugere kan:
1. Forke eller klone arkivet
2. Køre notebooks lokalt eller i GitHub Codespaces
3. Lære ved at ændre og eksperimentere med eksemplerne

## Retningslinjer for pull requests

### Før indsendelse

1. **Test dine ændringer:**
   - Kør alle berørte notebooks helt igennem
   - Kontrollér, at alle celler køres uden fejl
   - Kontrollér, at outputtene er passende

2. **Dokumentationsopdateringer:**
   - Opdater README.md, hvis du tilføjer nye begreber
   - Tilføj kommentarer i notebooks til kompleks kode
   - Sørg for, at Markdown-cellerne forklarer formålet

3. **Filændringer:**
   - Undgå at indsende `.env` filer (brug `.env.example`)
   - Indsend ikke `venv/` eller `__pycache__/` mapper
   - Behold notebook-output, når de illustrerer begreber
   - Fjern midlertidige filer og sikkerhedskopier af notebooks (`*-backup.ipynb`)

### Format for PR-titel

Brug beskrivende titler:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Påkrævede kontroller

- Notebooks skal kunne køres uden fejl
- README-filer skal være tydelige og korrekte
- Følg eksisterende kodemønstre i arkivet
- Oprethold ensartethed med de øvrige lektioner

## Yderligere bemærkninger

### Almindelige faldgruber

1. **Uoverensstemmelse mellem Python-versioner:**
   - Sørg for at bruge Python 3.12+
   - Nogle pakker fungerer muligvis ikke med ældre versioner
   - Brug `python3 -m venv` til at angive Python-versionen eksplicit

2. **Miljøvariabler:**
   - Opret altid `.env` fra `.env.example`
   - Indsend ikke `.env` filen (den findes i `.gitignore`)
   - Log på med `az login` til nøglefri Entra ID-godkendelse

3. **Pakkekonflikter:**
   - Brug et nyt virtuelt miljø
   - Installer fra `requirements.txt` i stedet for individuelle pakker
   - Nogle notebooks kræver muligvis yderligere pakker, som er nævnt i deres Markdown-celler

4. **Azure-tjenester:**
   - Azure AI-tjenester kræver et aktivt abonnement
   - Nogle funktioner er regionsspecifikke
   - Sørg for, at din Azure OpenAI-modeludrulning understøtter Responses API

### Læringsforløb

Anbefalet rækkefølge gennem lektionerne:
1. **00-course-setup** - Start her for at konfigurere miljøet
2. **01-intro-to-ai-agents** - Forstå grundlæggende begreber inden for AI-agenter
3. **02-explore-agentic-frameworks** - Lær om forskellige frameworks
4. **03-agentic-design-patterns** - Grundlæggende designmønstre
5. Fortsæt sekventielt gennem de nummererede lektioner

### Valg af framework

Vælg framework og runtime ud fra dine mål:
- **De fleste cloud-eksempler i Python**: Microsoft Agent Framework (MAF) med `FoundryChatClient`; `as_agent()` opretter en agent i processen.
- **Undtagelser**: Nogle eksempler kalder Azure OpenAI direkte, og lektion 17 bruger Foundry Local. Se lektionens README for dens forudsætninger.
- **Serverbaserede prompt-agenter** kræver et eksplicit kald til oprettelse af en agentversion. Hosting af framework-kode er et separat udrulningstrin; se lektion 02 og 16.

### Få hjælp

- Deltag i [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Se lektionsmappernes README-filer for specifik vejledning
- Se den primære [README.md](./README.md) for en oversigt over kurset
- Se [Kursusopsætning](./00-course-setup/README.md) for detaljerede opsætningsinstruktioner

### Bidrag

Dette er et åbent undervisningsprojekt. Bidrag er velkomne:
- Forbedr kodeeksempler
- Ret slåfejl eller fejl
- Tilføj forklarende kommentarer
- Foreslå nye emner til lektioner
- Oversæt til flere sprog

Se [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) for aktuelle behov.

## Projektspecifik kontekst

### Flersproget understøttelse

Dette arkiv bruger et automatiseret oversættelsessystem:
- Understøttelse af mere end 50 sprog
- Oversættelser i `/translations/<lang-code>/` mapper
- GitHub Actions-workflow håndterer oversættelsesopdateringer
- Kildefilerne er på engelsk i arkivets rodmappe

### Lektionsstruktur

Hver lektion følger et ensartet mønster:
1. Videominiaturebillede med link
2. Skrevet lektionsindhold (README.md)
3. Kodeeksempler i flere frameworks
4. Læringsmål og forudsætninger
5. Links til yderligere læringsressourcer

### Navngivning af kodeeksempler

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lektion 1, MAF Python
- `14-sequential.ipynb` - Lektion 14, avancerede MAF-mønstre
- `16-python-agent-framework.ipynb` - Lektion 16, produktionsklar kundesupportagent
- `17-local-agent-foundry-local.ipynb` - Lektion 17, lokal agent med Foundry Local + Qwen

### Særlige mapper

- `translated_images/` - Lokaliserede billeder til oversættelser
- `images/` - Originale billeder til indhold på engelsk
- `.devcontainer/` - Konfiguration af udviklingscontainer til VS Code
- `.github/` - GitHub Actions-workflows og -skabeloner

### Afhængigheder

Vigtige pakker fra `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework og kursusintegrationer
- `azure-ai-projects` - Microsoft Foundry-projekter og agentversioner
- `azure-identity` - Azure-godkendelse (AzureCliCredential)
- `azure-search-documents` - Azure AI Search-integration
- `mcp[cli]` - Understøttelse af Model Context Protocol

Valgfrie eksterne A2A-klienter bruger `agent-framework-a2a` og `a2a-sdk`, som er fastlåst separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->