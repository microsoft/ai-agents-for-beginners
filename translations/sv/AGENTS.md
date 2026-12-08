# AGENTS.md

## Projektöversikt

Det här arkivet innehåller "AI Agents for Beginners" – en omfattande utbildningskurs som lär ut allt som behövs för att bygga AI-agenter. Kursen består av 18 lektioner (numrerade 00–18) som täcker grunder, designmönster, ramverk, produktionsdriftsättning, lokala/enhetsbaserade agenter och säkerhet för AI-agenter.

**Nyckeltekniker:**
- Python 3.12+
- Jupyter Notebooks för interaktivt lärande
- AI-ramverk: Microsoft Agent Framework (MAF)
- Molnplattform: Microsoft Foundry och Microsoft Foundry Agent Service

**Arkitektur:**
- Lektionsbaserad struktur (katalogerna 00–18)
- Varje lektion innehåller: README-dokumentation, kodexempel (Jupyter-notebookar), och bilder
- Stöd för flera språk via ett automatiserat översättningssystem
- Python-notebookar i lektionerna använder främst Microsoft Agent Framework för molnexempel, med undantag för specifika leverantörer och lokala körmiljöer

## Installationskommandon

### Förutsättningar
- Python 3.12 eller senare
- Azure-prenumeration (för Microsoft Foundry)
- Azure CLI installerat och autentiserat (`az login`)

### Inledande installation

1. **Klona eller forka arkivet:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Skapa och aktivera en virtuell Python-miljö:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installera beroenden:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Konfigurera miljövariabler:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Nödvändiga miljövariabler

För **Microsoft Foundry** (Obligatoriskt):
- `AZURE_AI_PROJECT_ENDPOINT` – slutpunkt för Microsoft Foundry-projektet
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – namn på modelldistributionen (t.ex. gpt-5-mini)

För den **valfria sökintegrationen i lektion 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – slutpunkt för tjänsten Foundry IQ (Azure AI Search) som används för sökning
- `AZURE_SEARCH_API_KEY` – frågenyckel för ett befintligt index. Python-notebooken i lektion 05 använder data i minnet.

Autentisering: Kör `az login` innan du kör notebookar (använder `AzureCliCredential`).

## Utvecklingsarbetsflöde

### Köra Jupyter-notebookar

Varje lektion innehåller flera Jupyter-notebookar för olika ramverk:

1. **Starta Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Navigera till en lektionskatalog** (t.ex. `01-intro-to-ai-agents/code_samples/`)

3. **Öppna och kör notebookar:**
   - `*-python-agent-framework.ipynb` – Använder Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` – Använder Microsoft Agent Framework (.NET)

### Arbeta med Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Kräver Azure-prenumeration
- Använder `FoundryChatClient` för projektets Responses API; `as_agent()` skapar en agent i samma process, inte en resurs i portalen.
- Redo för produktion med inbyggd observerbarhet
- Filmönster: `*-python-agent-framework.ipynb`

## Testinstruktioner

Det här är ett utbildningsarkiv med exempelkod snarare än produktionskod med automatiserade tester. Så här verifierar du din installation och dina ändringar:

### Manuell testning

1. **Testa Python-miljön:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testa körning av notebookar:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifiera miljövariabler:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Köra enskilda notebookar

Öppna notebookar i Jupyter och kör cellerna i tur och ordning. Varje notebook är fristående och innehåller:
- Importsatser
- Inläsning av konfiguration
- Exempel på agentimplementationer
- Förväntade resultat i Markdown-celler

### Grundläggande tester av driftsatta agenter

För lektioner där en agent driftsätts som en värdbaserad agent i Microsoft Foundry (01, 04, 05, 16)innehåller arkivet kataloger för grundläggande tester under `tests/` som körs av arbetsflödet `.github/workflows/smoke-test.yml` via åtgärden [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Dessa utgör en enkel kontroll efter driftsättning (går det att nå agenten och följer den grundläggande förväntningar på promptar?), som kompletterar utvärderingspipelinen i lektionerna 10 och 16. Se [tests/README.md](./tests/README.md) för kopplingen mellan katalog, lektion och agent. Lektion 17 körs lokalt med Foundry Local och har ingen värdbaserad slutpunkt, så den verifieras genom att köra dess notebook direkt.

## Kodstil

### Python-konventioner

- **Python-version**: 3.12+
- **Kodstil**: Följ standardkonventionerna i Python PEP 8
- **Notebookar**: Använd tydliga Markdown-celler för att förklara begrepp
- **Importer**: Gruppera efter standardbibliotek, tredjepartsimporter och lokala importer

### Konventioner för Jupyter-notebookar

- Inkludera beskrivande Markdown-celler före kodceller
- Lägg till utdataexempel i notebookar som referens
- Använd tydliga variabelnamn som motsvarar lektionens begrepp
- Håll körordningen för notebooken linjär (cell 1 → 2 → 3...)

### Filorganisation

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Bygge och driftsättning

### Bygga dokumentation

Det här arkivet använder Markdown för dokumentation:
- README.md-filer i varje lektionsmapp
- Huvudfilen README.md i arkivets rot
- Automatiserat översättningssystem via GitHub Actions

### CI/CD-pipeline

Finns i `.github/workflows/`:

1. **co-op-translator.yml** – Automatisk översättning till fler än 50 språk
2. **welcome-issue.yml** – Välkomnar personer som skapar nya ärenden
3. **welcome-pr.yml** – Välkomnar personer som bidrar med nya pull requests

### Driftsättning

Det här är ett utbildningsarkiv – ingen driftsättningsprocess finns. Användare:
1. Forkar eller klonar arkivet
2. Kör notebookar lokalt eller i GitHub Codespaces
3. Lär sig genom att ändra och experimentera med exempel

## Riktlinjer för pull requests

### Före inskickning

1. **Testa dina ändringar:**
   - Kör berörda notebookar i sin helhet
   - Verifiera att alla celler körs utan fel
   - Kontrollera att resultaten är lämpliga

2. **Dokumentationsuppdateringar:**
   - Uppdatera README.md om du lägger till nya begrepp
   - Lägg till kommentarer i notebookar för komplex kod
   - Se till att Markdown-celler förklarar syftet

3. **Filändringar:**
   - Undvik att checka in `.env` -filer (använd `.env.example`)
   - Checka inte in `venv/` eller `__pycache__/` -kataloger
   - Behåll utdata i notebookar när de visar begrepp
   - Ta bort temporära filer och säkerhetskopior av notebookar (`*-backup.ipynb`)

### Format för PR-titlar

Använd beskrivande titlar:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Obligatoriska kontroller

- Notebookar ska kunna köras utan fel
- README-filer ska vara tydliga och korrekta
- Följ befintliga kodmönster i arkivet
- Behåll konsekvens med andra lektioner

## Ytterligare information

### Vanliga fallgropar

1. **Fel Python-version:**
   - Se till att Python 3.12+ används
   - Vissa paket kanske inte fungerar med äldre versioner
   - Använd `python3 -m venv` för att ange Python-version uttryckligen

2. **Miljövariabler:**
   - Skapa alltid `.env` från `.env.example`
   - Checka inte in `.env` -filen (den finns i `.gitignore`)
   - Logga in med `az login` för nyckellös Entra ID-autentisering

3. **Paketkonflikter:**
   - Använd en ny virtuell miljö
   - Installera från `requirements.txt` i stället för enskilda paket
   - Vissa notebookar kan kräva ytterligare paket som nämns i deras Markdown-celler

4. **Azure-tjänster:**
   - Azure AI-tjänster kräver en aktiv prenumeration
   - Vissa funktioner är regionspecifika
   - Se till att din Azure OpenAI-modelldistribution stöder Responses API

### Inlärningsväg

Rekommenderad ordning för lektionerna:
1. **00-course-setup** – Börja här för att konfigurera miljön
2. **01-intro-to-ai-agents** – Förstå grunderna för AI-agenter
3. **02-explore-agentic-frameworks** – Lär dig om olika ramverk
4. **03-agentic-design-patterns** – Grundläggande designmönster
5. Fortsätt genom de numrerade lektionerna i ordning

### Val av ramverk

Välj ramverk och körmiljö utifrån dina mål:
- **De flesta Python-exempel i molnet**: Microsoft Agent Framework (MAF) med `FoundryChatClient`; `as_agent()` skapar en agent i samma process.
- **Undantag**: Vissa exempel anropar Azure OpenAI direkt, och lektion 17 använder Foundry Local. Kontrollera lektionens README för dess förutsättningar.
- **Promptbaserade agenter på serversidan** kräver ett uttryckligt anrop för att skapa en agentversion. Att vara värd för ramverkskod är ett separat driftsättningssteg; se lektionerna 02 och 16.

### Få hjälp

- Gå med i [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Läs lektionernas README-filer för specifik vägledning
- Se huvudfilen [README.md](./README.md) för en kursöversikt
- Se [Course Setup](./00-course-setup/README.md) för detaljerade installationsinstruktioner

### Bidra

Det här är ett öppet utbildningsprojekt. Bidrag välkomnas:
- Förbättra kodexempel
- Rätta stavfel eller andra fel
- Lägg till förtydligande kommentarer
- Föreslå nya lektionsämnen
- Översätt till fler språk

Se [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) för aktuella behov.

## Projektspecifik information

### Stöd för flera språk

Det här arkivet använder ett automatiserat översättningssystem:
- Stöd för fler än 50 språk
- Översättningar finns i `/translations/<lang-code>/` -kataloger
- Ett GitHub Actions-arbetsflöde hanterar översättningsuppdateringar
- Källfilerna är på engelska och finns i arkivets rot

### Lektionsstruktur

Varje lektion följer ett enhetligt mönster:
1. Videominiatyr med länk
2. Skriftligt lektionsinnehåll (README.md)
3. Kodexempel i flera ramverk
4. Lärandemål och förutsättningar
5. Länkar till extra lärresurser

### Namngivning av kodexempel

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – Lektion 1, MAF Python
- `14-sequential.ipynb` – Lektion 14, avancerade MAF-mönster
- `16-python-agent-framework.ipynb` – Lektion 16, kundsupportagent för produktion
- `17-local-agent-foundry-local.ipynb` – Lektion 17, lokal agent med Foundry Local + Qwen

### Särskilda kataloger

- `translated_images/` – Lokaliserade bilder för översättningar
- `images/` – Originalbilder för engelskt innehåll
- `.devcontainer/` – Konfiguration för VS Code-utvecklingscontainer
- `.github/` – GitHub Actions-arbetsflöden och mallar

### Beroenden

Viktiga paket från `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework och kursintegrationer
- `azure-ai-projects` – Microsoft Foundry-projekt och agentversioner
- `azure-identity` – Azure-autentisering (AzureCliCredential)
- `azure-search-documents` – Azure AI Search-integration
- `mcp[cli]` – Stöd för Model Context Protocol

Valfria fjärrklienter för A2A använder `agent-framework-a2a` och `a2a-sdk`, som versionslåses separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->