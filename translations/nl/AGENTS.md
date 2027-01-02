# AGENTS.md

## Projectoverzicht

Deze repository bevat 'AI Agents for Beginners' - een uitgebreide educatieve cursus waarin alles wordt geleerd wat nodig is om AI-agents te bouwen. De cursus bestaat uit 18 lessen (genummerd 00-18) over de basisprincipes, ontwerppatronen, frameworks, implementatie in productie, lokale/agents op het apparaat en de beveiliging van AI-agents.

**Belangrijke technologieën:**
- Python 3.12+
- Jupyter-notebooks voor interactief leren
- AI-frameworks: Microsoft Agent Framework (MAF)
- Cloudplatform: Microsoft Foundry en Microsoft Foundry Agent Service

**Architectuur:**
- Structuur op basis van lessen (Mappen 00-18)
- Elke les bevat: README-documentatie, codevoorbeelden (Jupyter-notebooks), en afbeeldingen
- Ondersteuning voor meerdere talen via een geautomatiseerd vertaalsysteem
- Python-notebooks verspreid over de lessen, voornamelijk met Microsoft Agent Framework voor cloudvoorbeelden, met uitzonderingen voor specifieke providers en lokale runtimes

## Installatieopdrachten

### Vereisten
- Python 3.12 of hoger
- Azure-abonnement (voor Microsoft Foundry)
- Azure CLI geïnstalleerd en geverifieerd (`az login`)

### Eerste installatie

1. **Kloon of fork de repository:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Maak een virtuele Python-omgeving en activeer deze:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installeer afhankelijkheden:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Stel omgevingsvariabelen in:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Vereiste omgevingsvariabelen

Voor **Microsoft Foundry** (Vereist):
- `AZURE_AI_PROJECT_ENDPOINT` - Projecteindpunt van Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Implementatienaam van het model (bijv. gpt-5-mini)

Voor de **optionele zoekintegratie in les 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) service-eindpunt
- `AZURE_SEARCH_API_KEY` - Query-sleutel voor een bestaande index. De Python-notebook van les 05 gebruikt gegevens in het geheugen.

Verificatie: voer uit `az login` voordat je notebooks uitvoert (gebruikt `AzureCliCredential`).

## Ontwikkelworkflow

### Jupyter-notebooks uitvoeren

Elke les bevat meerdere Jupyter-notebooks voor verschillende frameworks:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Ga naar een lesmap** (bijv. `01-intro-to-ai-agents/code_samples/`)

3. **Open notebooks en voer ze uit:**
   - `*-python-agent-framework.ipynb` - Met Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Met Microsoft Agent Framework (.NET)

### Werken met Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure-abonnement vereist
- Gebruikt `FoundryChatClient` voor de Responses API van het project; `as_agent()` maakt een agent in het proces aan, geen resource in de portal.
- Productieklaar met ingebouwde waarneembaarheid
- Bestandspatroon: `*-python-agent-framework.ipynb`

## Testinstructies

Dit is een educatieve repository met voorbeeldcode en geen productiecode met geautomatiseerde tests. Controleer je installatie en wijzigingen als volgt:

### Handmatig testen

1. **Python-omgeving testen:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Uitvoering van notebooks testen:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Omgevingsvariabelen controleren:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Afzonderlijke notebooks uitvoeren

Open notebooks in Jupyter en voer de cellen achtereenvolgens uit. Elke notebook is zelfstandig en bevat:
- Importinstructies
- Configuratieladen
- Voorbeeldimplementaties van agents
- Verwachte uitvoer in markdowncellen

### Smoketests voor geïmplementeerde agents

Voor lessen waarin een agent wordt geïmplementeerd als een door Microsoft Foundry gehoste agent (01, 04, 05, 16), bevat de repository smoketestcatalogi onder `tests/` die worden uitgevoerd door de `.github/workflows/smoke-test.yml` workflow via de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) actie. Dit is een lichte controle na de implementatie: (is de agent bereikbaar en voldoet deze aan de basisverwachtingen voor prompts?), als aanvulling op de evaluatiepipeline in lessen 10 en 16. Zie [tests/README.md](./tests/README.md) voor de koppeling tussen catalogi, lessen en agents. Les 17 wordt lokaal uitgevoerd met Foundry Local en heeft geen gehost eindpunt; valideer deze les daarom door de notebook rechtstreeks uit te voeren.

## Codestijl

### Python-conventies

- **Python-versie**: 3.12+
- **Codestijl**: Volg de standaardconventies van Python PEP 8
- **Notebooks**: Gebruik duidelijke markdowncellen om concepten uit te leggen
- **Imports**: Groepeer imports in standaardbibliotheek, externe bibliotheken en lokale imports

### Conventies voor Jupyter-notebooks

- Voeg beschrijvende markdowncellen toe vóór codecellen
- Voeg uitvoervoorbeelden ter referentie toe aan notebooks
- Gebruik duidelijke variabelenamen die aansluiten bij de lesconcepten
- Houd de uitvoervolgorde van notebooks lineair (cel 1 → 2 → 3...)

### Bestandsindeling

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Build en implementatie

### Documentatie bouwen

Deze repository gebruikt Markdown voor documentatie:
- README.md-bestanden in elke lesmap
- Het hoofdbestand README.md in de hoofdmap van de repository
- Geautomatiseerd vertaalsysteem via GitHub Actions

### CI/CD-pipeline

Te vinden in `.github/workflows/`:

1. **co-op-translator.yml** - Automatische vertaling naar meer dan 50 talen
2. **welcome-issue.yml** - Verwelkomt mensen die nieuwe issues aanmaken
3. **welcome-pr.yml** - Verwelkomt bijdragers aan nieuwe pull requests

### Implementatie

Dit is een educatieve repository - er is geen implementatieproces. Gebruikers kunnen:
1. De repository forken of klonen
2. Notebooks lokaal of in GitHub Codespaces uitvoeren
3. Leren door voorbeelden aan te passen en ermee te experimenteren

## Richtlijnen voor pull requests

### Voordat je een bijdrage indient

1. **Test je wijzigingen:**
   - Voer de gewijzigde notebooks volledig uit
   - Controleer of alle cellen zonder fouten worden uitgevoerd
   - Controleer of de uitvoer passend is

2. **Documentatie bijwerken:**
   - Werk README.md bij als je nieuwe concepten toevoegt
   - Voeg opmerkingen toe aan notebooks voor complexe code
   - Zorg dat markdowncellen het doel uitleggen

3. **Bestandswijzigingen:**
   - Voorkom dat je `.env` bestanden (commit; gebruik `.env.example`)
   - Commit niet `venv/` of `__pycache__/` mappen
   - Behoud notebookuitvoer wanneer die concepten illustreert
   - Verwijder tijdelijke bestanden en back-upnotebooks (`*-backup.ipynb`)

### Indeling van PR-titels

Gebruik beschrijvende titels:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Vereiste controles

- Notebooks moeten zonder fouten kunnen worden uitgevoerd
- README-bestanden moeten duidelijk en correct zijn
- Volg bestaande codepatronen in de repository
- Zorg voor consistentie met andere lessen

## Aanvullende opmerkingen

### Veelvoorkomende valkuilen

1. **Verkeerde Python-versie:**
   - Zorg dat Python 3.12+ wordt gebruikt
   - Sommige pakketten werken mogelijk niet met oudere versies
   - Gebruik `python3 -m venv` om de Python-versie expliciet op te geven

2. **Omgevingsvariabelen:**
   - Maak altijd `.env` aan vanuit `.env.example`
   - Commit niet `.env` bestand (het staat in `.gitignore`)
   - Meld je aan met `az login` voor Entra ID-verificatie zonder sleutels

3. **Pakketconflicten:**
   - Gebruik een nieuwe virtuele omgeving
   - Installeer vanuit `requirements.txt` in plaats van afzonderlijke pakketten
   - Voor sommige notebooks zijn mogelijk extra pakketten nodig die in de markdowncellen worden vermeld

4. **Azure-services:**
   - Voor Azure AI-services is een actief abonnement vereist
   - Sommige functies zijn regiospecifiek
   - Zorg ervoor dat je Azure OpenAI-modelimplementatie de Responses API ondersteunt

### Leertraject

Aanbevolen volgorde van lessen:
1. **00-course-setup** - Begin hier om de omgeving in te stellen
2. **01-intro-to-ai-agents** - Begrijp de basisprincipes van AI-agents
3. **02-explore-agentic-frameworks** - Leer meer over verschillende frameworks
4. **03-agentic-design-patterns** - Belangrijke ontwerppatronen
5. Ga vervolgens verder met de genummerde lessen, in volgorde

### Een framework kiezen

Kies een framework en runtime op basis van je doelen:
- **De meeste Python-cloudvoorbeelden**: Microsoft Agent Framework (MAF) met `FoundryChatClient`; `as_agent()` maakt een agent in het proces aan.
- **Uitzonderingen**: Sommige voorbeelden roepen Azure OpenAI rechtstreeks aan, en les 17 gebruikt Foundry Local. Raadpleeg de README van de les voor de vereisten.
- **Agents met server-side prompts** vereisen een expliciete aanroep om een agentversie aan te maken. Het hosten van frameworkcode is een afzonderlijke implementatiestap; zie lessen 02 en 16.

### Hulp krijgen

- Word lid van de [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Raadpleeg de README-bestanden van de lessen voor specifieke richtlijnen
- Bekijk de hoofd- [README.md](./README.md) voor een overzicht van de cursus
- Raadpleeg [Course Setup](./00-course-setup/README.md) voor gedetailleerde installatie-instructies

### Bijdragen

Dit is een open educatief project. Bijdragen zijn welkom:
- Verbeter codevoorbeelden
- Corrigeer typefouten of fouten
- Voeg verduidelijkende opmerkingen toe
- Stel onderwerpen voor nieuwe lessen voor
- Vertaal naar meer talen

Zie [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) voor actuele behoeften.

## Projectspecifieke context

### Ondersteuning voor meerdere talen

Deze repository gebruikt een geautomatiseerd vertaalsysteem:
- Ondersteuning voor meer dan 50 talen
- Vertalingen in `/translations/<lang-code>/` mappen
- De GitHub Actions-workflow verwerkt vertaalupdates
- De bronbestanden zijn Engelstalig en staan in de hoofdmap van de repository

### Lesstructuur

Elke les volgt een vaste structuur:
1. Videominiatuur met link
2. Geschreven lesinhoud (README.md)
3. Codevoorbeelden in meerdere frameworks
4. Leerdoelen en vereisten
5. Links naar extra leermateriaal

### Naamgeving van codevoorbeelden

Indeling: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Les 1, MAF Python
- `14-sequential.ipynb` - Les 14, geavanceerde MAF-patronen
- `16-python-agent-framework.ipynb` - Les 16, productieklare agent voor klantenondersteuning
- `17-local-agent-foundry-local.ipynb` - Les 17, lokale agent met Foundry Local + Qwen

### Speciale mappen

- `translated_images/` - Gelokaliseerde afbeeldingen voor vertalingen
- `images/` - Originele afbeeldingen voor Engelstalige inhoud
- `.devcontainer/` - Configuratie van de ontwikkelcontainer voor VS Code
- `.github/` - GitHub Actions-workflows en sjablonen

### Afhankelijkheden

Belangrijke pakketten uit `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework en cursusintegraties
- `azure-ai-projects` - Microsoft Foundry-projecten en agentversies
- `azure-identity` - Azure-verificatie (AzureCliCredential)
- `azure-search-documents` - Integratie met Azure AI Search
- `mcp[cli]` - Ondersteuning voor Model Context Protocol

Optionele externe A2A-clients gebruiken `agent-framework-a2a` en `a2a-sdk`, afzonderlijk vastgezet in `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->