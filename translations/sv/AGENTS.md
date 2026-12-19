# AGENTS.md

## Projektöversikt

Det här kodförrådet innehåller ”AI Agents for Beginners” – en omfattande utbildningskurs som lär ut allt som behövs för att bygga AI-agenter. Kursen består av 18 lektioner (numrerade 00–18) som täcker grunderna, designmönster, ramverk, produktionsdistribution, lokala/agenter på enheten och säkerhet för AI-agenter.

**Viktig teknik:**
- Python 3.12+
- Jupyter-anteckningsböcker för interaktivt lärande
- AI-ramverk: Microsoft Agent Framework (MAF)
- Molnplattform: Microsoft Foundry och Microsoft Foundry Agent Service

**Arkitektur:**
- Lektionsbaserad struktur (katalogerna 00–18)
- Varje lektion innehåller: README-dokumentation, kodexempel (Jupyter-anteckningsböcker)och bilder
- Stöd för flera språk via automatiserat översättningssystem
- Python-anteckningsböcker genom lektionerna, främst med Microsoft Agent Framework för molnexempel, med undantag för vissa leverantörsspecifika lösningar och lokala körmiljöer

## Installationskommandon

### Förutsättningar
- Python 3.12 eller senare
- Azure-prenumeration (för Microsoft Foundry)
- Azure CLI installerat och autentiserat (`az login`)

### Inledande konfiguration

1. **Klona eller förgrena kodförrådet:**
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

För **Microsoft Foundry** (obligatoriskt):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry-projektets slutpunkt
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Modellens distributionsnamn (t.ex. gpt-5-mini)

För den **valfria sökintegrationen i lektion 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) tjänstens slutpunkt
- `AZURE_SEARCH_API_KEY` - Frågenyckel för ett befintligt index. Python-anteckningsboken i lektion 05 använder data i minnet.

Autentisering: Kör `az login` innan du kör anteckningsböcker (använder `AzureCliCredential`).

## Utvecklingsarbetsflöde

### Köra Jupyter-anteckningsböcker

Varje lektion innehåller flera Jupyter-anteckningsböcker för olika ramverk:

1. **Starta Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Gå till en lektionskatalog** (t.ex. `01-intro-to-ai-agents/code_samples/`)

3. **Öppna och kör anteckningsböcker:**
   - `*-python-agent-framework.ipynb` - Med Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Med Microsoft Agent Framework (.NET)

### Arbeta med Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Kräver Azure-prenumeration
- Använder `FoundryChatClient` för projektets Responses API; `as_agent()` skapar en agent i processen, inte en portalresurs.
- Redo för produktion med inbyggd observerbarhet
- Filnamnsmönster: `*-python-agent-framework.ipynb`

## Instruktioner för testning

Det här är ett utbildningskodförråd med exempelkod, inte produktionskod med automatiserade tester. Så här verifierar du konfigurationen och ändringarna:

### Manuell testning

1. **Testa Python-miljön:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testa körning av anteckningsböcker:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifiera miljövariabler:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Köra enskilda anteckningsböcker

Öppna anteckningsböcker i Jupyter och kör cellerna i ordning. Varje anteckningsbok är fristående och innehåller:
- Importsatser
- Inläsning av konfiguration
- Exempel på agentimplementationer
- Förväntade resultat i Markdown-celler

### Snabbtesta distribuerade agenter

För lektioner där en agent distribueras som en värdbaserad Microsoft Foundry-agent (01, 04, 05, 16), innehåller kodförrådet kataloger med snabbtestkataloger under `tests/` som körs av `.github/workflows/smoke-test.yml` arbetsflödet via åtgärden [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . De fungerar som en enkel kontroll efter distributionen: (är agenten nåbar och följer den grundläggande förväntningar i prompten?), och kompletterar utvärderingsflödet i lektion 10 och 16. Se [tester/README.md](./tests/README.md) för kopplingen mellan kataloger, lektioner och agenter. Lektion 17 körs lokalt med Foundry Local och saknar en värdbaserad slutpunkt, så den valideras genom att köra dess anteckningsbok direkt.

## Kodstil

### Python-konventioner

- **Python-version**: 3.12+
- **Kodstil**: Följ standardkonventionerna i Python PEP 8
- **Anteckningsböcker**: Använd tydliga Markdown-celler för att förklara begrepp
- **Importer**: Gruppera efter standardbibliotek, tredjepartsbibliotek och lokala importer

### Konventioner för Jupyter-anteckningsböcker

- Lägg till beskrivande Markdown-celler före kodceller
- Lägg till exempel på utdata i anteckningsböcker som referens
- Använd tydliga variabelnamn som motsvarar lektionsbegreppen
- Se till att körordningen i anteckningsboken är linjär (cell 1 → 2 → 3...)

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

## Byggande och distribution

### Bygga dokumentation

Det här kodförrådet använder Markdown för dokumentation:
- README.md-filer i varje lektionsmapp
- Huvudfilen README.md i kodförrådets rot
- Automatiserat översättningssystem via GitHub Actions

### CI/CD-pipeline

Finns i `.github/workflows/`:

1. **co-op-translator.yml** - Automatisk översättning till över 50 språk
2. **welcome-issue.yml** - Välkomnar dem som skapar nya ärenden
3. **welcome-pr.yml** - Välkomnar bidragsgivare till nya pull-begäranden

### Distribution

Det här är ett utbildningskodförråd – det finns ingen distributionsprocess. Användare kan:
1. Förgrena eller klona kodförrådet
2. Köra anteckningsböcker lokalt eller i GitHub Codespaces
3. Lära sig genom att ändra och experimentera med exemplen

## Riktlinjer för pull-begäranden

### Innan du skickar in

1. **Testa ändringarna:**
   - Kör berörda anteckningsböcker helt
   - Verifiera att alla celler körs utan fel
   - Kontrollera att resultaten är lämpliga

2. **Dokumentationsuppdateringar:**
   - Uppdatera README.md om du lägger till nya begrepp
   - Lägg till kommentarer i anteckningsböcker för komplex kod
   - Se till att Markdown-cellerna förklarar syftet

3. **Filändringar:**
   - Undvik att checka in `.env` filer (använd `.env.example`)
   - Checka inte in `venv/` eller `__pycache__/` kataloger
   - Behåll utdata i anteckningsböcker när de visar begrepp
   - Ta bort tillfälliga filer och säkerhetskopior av anteckningsböcker (`*-backup.ipynb`)

### Format för PR-titel

Använd beskrivande titlar:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Obligatoriska kontroller

- Anteckningsböcker ska kunna köras utan fel
- README-filer ska vara tydliga och korrekta
- Följ befintliga kodmönster i kodförrådet
- Var konsekvent med övriga lektioner

## Ytterligare anteckningar

### Vanliga fallgropar

1. **Felaktig Python-version:**
   - Se till att Python 3.12+ används
   - Vissa paket kanske inte fungerar med äldre versioner
   - Använd `python3 -m venv` för att ange Python-versionen uttryckligen

2. **Miljövariabler:**
   - Skapa alltid `.env` från `.env.example`
   - Checka inte in `.env` filen (den finns i `.gitignore`)
   - Logga in med `az login` för nyckellös Entra ID-autentisering

3. **Paketkonflikter:**
   - Använd en ny virtuell miljö
   - Installera från `requirements.txt` i stället för enskilda paket
   - Vissa anteckningsböcker kan kräva ytterligare paket som anges i deras Markdown-celler

4. **Azure-tjänster:**
   - Azure AI-tjänster kräver en aktiv prenumeration
   - Vissa funktioner är regionsspecifika
   - Se till att din Azure OpenAI-modelldistribution har stöd för Responses API

### Lärväg

Rekommenderad ordningsföljd för lektionerna:
1. **00-course-setup** - Börja här med att konfigurera miljön
2. **01-intro-to-ai-agents** - Förstå grunderna i AI-agenter
3. **02-explore-agentic-frameworks** - Lär dig om olika ramverk
4. **03-agentic-design-patterns** - Centrala designmönster
5. Fortsätt genom de numrerade lektionerna i ordning

### Val av ramverk

Välj ramverk och körmiljö utifrån dina mål:
- **De flesta Python-exemplen för molnet**: Microsoft Agent Framework (MAF) med `FoundryChatClient`; `as_agent()` skapar en agent i processen.
- **Undantag**: Vissa exempel anropar Azure OpenAI direkt, och lektion 17 använder Foundry Local. Kontrollera lektionsfilen README för förutsättningarna.
- **Serverbaserade promptagenter** kräver ett uttryckligt anrop för att skapa en agentversion. Att vara värd för ramverkskod är ett separat distributionssteg; se lektion 02 och 16.

### Få hjälp

- Gå med i [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Läs lektionsfilerna README för specifik vägledning
- Kontrollera huvudfilen [README.md](./README.md) för en kursöversikt
- Se [Kurskonfiguration](./00-course-setup/README.md) för detaljerade installationsanvisningar

### Bidra

Det här är ett öppet utbildningsprojekt. Bidrag är välkomna:
- Förbättra kodexempel
- Rätta stavfel eller fel
- Lägg till förtydligande kommentarer
- Föreslå nya lektionsämnen
- Översätt till fler språk

Se [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) för aktuella behov.

## Projektspecifik information

### Stöd för flera språk

Det här kodförrådet använder ett automatiserat översättningssystem:
- Stöd för över 50 språk
- Översättningar i `/translations/<lang-code>/` kataloger
- GitHub Actions-arbetsflödet hanterar uppdateringar av översättningar
- Källfilerna är på engelska i kodförrådets rot

### Lektionsstruktur

Varje lektion följer ett enhetligt mönster:
1. Videominiatyr med länk
2. Skriftligt lektionsinnehåll (README.md)
3. Kodexempel i flera ramverk
4. Lärandemål och förutsättningar
5. Länkar till ytterligare lärresurser

### Namngivning av kodexempel

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lektion 1, MAF Python
- `14-sequential.ipynb` - Lektion 14, avancerade MAF-mönster
- `16-python-agent-framework.ipynb` - Lektion 16, kundsupportagent för produktion
- `17-local-agent-foundry-local.ipynb` - Lektion 17, lokal agent med Foundry Local + Qwen

### Särskilda kataloger

- `translated_images/` - Lokaliserade bilder för översättningar
- `images/` - Originalbilder för engelskt innehåll
- `.devcontainer/` - Konfiguration för utvecklingscontainrar i VS Code
- `.github/` - Arbetsflöden och mallar för GitHub Actions

### Beroenden

Viktiga paket från `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework och kursintegreringar
- `azure-ai-projects` - Microsoft Foundry-projekt och agentversioner
- `azure-identity` - Azure-autentisering (AzureCliCredential)
- `azure-search-documents` - Azure AI Search-integrering
- `mcp[cli]` - Stöd för Model Context Protocol

Valfria fjärrklienter för A2A använder `agent-framework-a2a` och `a2a-sdk`som versionslåses separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->