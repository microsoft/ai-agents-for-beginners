# AGENTS.md

## Projectoverzicht

Deze repository bevat "AI Agents for Beginners" - een uitgebreide educatieve cursus waarin alles wordt behandeld wat nodig is om AI-agents te bouwen. De cursus bestaat uit 18 lessen (genummerd van 00 tot en met 18) over de grondbeginselen, ontwerppatronen, frameworks, implementatie in productie, lokale/agents op het apparaat en beveiliging van AI-agents.

**Belangrijke technologieën:**
- Python 3.12+
- Jupyter-notebooks voor interactief leren
- AI-frameworks: Microsoft Agent Framework (MAF)
- Cloudplatform: Microsoft Foundry en Microsoft Foundry Agent Service

**Architectuur:**
- Opbouw per les (mappen 00-18)
- Elke les bevat: README-documentatie, codevoorbeelden (Jupyter-notebooks)en afbeeldingen
- Ondersteuning voor meerdere talen via een geautomatiseerd vertaalsysteem
- Python-notebooks verspreid over de lessen, voornamelijk met Microsoft Agent Framework voor cloudvoorbeelden, met uitzonderingen voor specifieke providers en lokale runtimes

## Installatieopdrachten

### Vereisten
- Python 3.12 of hoger
- Azure-abonnement (voor Microsoft Foundry)
- Azure CLI geïnstalleerd en aangemeld (`az login`)

### Eerste installatie

1. **Kloon of fork de repository:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Maak een virtuele Python-omgeving aan en activeer deze:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installeer de afhankelijkheden:**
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
- `AZURE_AI_PROJECT_ENDPOINT` - Eindpunt van het Microsoft Foundry-project
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Naam van de modelimplementatie (bijv. gpt-5-mini)

Voor de **optionele zoekintegratie in les 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) service-eindpunt
- `AZURE_SEARCH_API_KEY` - Querysleutel voor een bestaande index. De Python-notebook van les 05 gebruikt gegevens in het geheugen.

Verificatie: voer `az login` uit voordat je de notebooks start (gebruikt `AzureCliCredential`).

## Ontwikkelworkflow

### Jupyter-notebooks uitvoeren

Elke les bevat meerdere Jupyter-notebooks voor verschillende frameworks:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Ga naar een lesmap** (bijv. `01-intro-to-ai-agents/code_samples/`)

3. **Open en voer notebooks uit:**
   - `*-python-agent-framework.ipynb` - Met Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Met Microsoft Agent Framework (.NET)

### Werken met Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure-abonnement vereist
- Gebruikt `FoundryChatClient` voor de Responses API van het project; `as_agent()` maakt een agent binnen het proces aan, geen portalresource.
- Klaar voor productie, met ingebouwde waarneembaarheid
- Bestandspatroon: `*-python-agent-framework.ipynb`

## Testinstructies

Dit is een educatieve repository met voorbeeldcode, geen productiecode met geautomatiseerde tests. Controleer je installatie en wijzigingen als volgt:

### Handmatig testen

1. **Test de Python-omgeving:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Test de uitvoering van notebooks:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Controleer de omgevingsvariabelen:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Afzonderlijke notebooks uitvoeren

Open notebooks in Jupyter en voer de cellen achtereenvolgens uit. Elke notebook is zelfstandig en bevat:
- Importinstructies
- Configuratie laden
- Voorbeeldimplementaties van agents
- Verwachte uitvoer in Markdown-cellen

### In productie geïmplementeerde agents snel testen

Voor lessen waarin een agent wordt geïmplementeerd als een door Microsoft Foundry gehoste agent (01, 04, 05, 16), bevat de repository catalogi met rooktests onder `tests/` die worden uitgevoerd door de `.github/workflows/smoke-test.yml` workflow via de [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) actie. Dit is een lichte controle na de implementatie (is de agent bereikbaar en volgt deze de basisverwachtingen voor prompts?), als aanvulling op de evaluatiepipeline in les 10 en 16. Zie [tests/README.md](./tests/README.md) voor de koppeling tussen catalogus, les en agent. Les 17 wordt lokaal uitgevoerd met Foundry Local en heeft geen gehost eindpunt; controleer deze daarom door de notebook rechtstreeks uit te voeren.

## Codestijl

### Python-conventies

- **Python-versie**: 3.12+
- **Codestijl**: Volg de standaardconventies van Python PEP 8
- **Notebooks**: Gebruik duidelijke Markdown-cellen om concepten toe te lichten
- **Imports**: Groepeer imports uit de standaardbibliotheek, externe pakketten en lokale modules

### Conventies voor Jupyter-notebooks

- Voeg beschrijvende Markdown-cellen toe vóór codecellen
- Voeg uitvoervoorbeelden toe aan notebooks ter referentie
- Gebruik duidelijke variabelenamen die aansluiten bij de lesconcepten
- Houd de uitvoeringsvolgorde van notebooks lineair (cel 1 → 2 → 3...)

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

## Bouwen en implementeren

### Documentatie bouwen

Deze repository gebruikt Markdown voor documentatie:
- README.md-bestanden in elke lesmap
- Het hoofd-README.md-bestand in de hoofdmap van de repository
- Geautomatiseerd vertaalsysteem via GitHub Actions

### CI/CI/CD-pipeline

Te vinden in `.github/workflows/`:

1. **co-op-translator.yml** - Automatische vertaling naar meer dan 50 talen
2. **welcome-issue.yml** - Verwelkomt mensen die een issue openen
3. **welcome-pr.yml** - Verwelkomt bijdragers die een pull request indienen

### Implementatie

Dit is een educatieve repository - er is geen implementatieproces. Gebruikers kunnen:
1. De repository forken of klonen
2. Notebooks lokaal of in GitHub Codespaces uitvoeren
3. Leren door voorbeelden aan te passen en ermee te experimenteren

## Richtlijnen voor pull requests

### Voordat je een bijdrage indient

1. **Test je wijzigingen:**
   - Voer de betrokken notebooks volledig uit
   - Controleer of alle cellen zonder fouten worden uitgevoerd
   - Controleer of de uitvoer geschikt is

2. **Documentatie bijwerken:**
   - Werk README.md bij als je nieuwe concepten toevoegt
   - Voeg opmerkingen toe aan notebooks voor complexe code
   - Zorg dat Markdown-cellen het doel toelichten

3. **Bestandswijzigingen:**
   - Voorkom dat je `.env` bestanden (in een commit opneemt; gebruik `.env.example`)
   - Neem `venv/` of `__pycache__/` mappen niet op in een commit
   - Behoud notebookuitvoer wanneer die concepten verduidelijkt
   - Verwijder tijdelijke bestanden en back-upnotebooks (`*-backup.ipynb`)

### Indeling van PR-titels

Gebruik beschrijvende titels:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Vereiste controles

- Notebooks moeten zonder fouten worden uitgevoerd
- README-bestanden moeten duidelijk en correct zijn
- Volg bestaande codepatronen in de repository
- Zorg voor consistentie met andere lessen

## Aanvullende opmerkingen

### Veelvoorkomende valkuilen

1. **Verkeerde Python-versie:**
   - Zorg dat je Python 3.12+ gebruikt
   - Sommige pakketten werken mogelijk niet met oudere versies
   - Gebruik `python3 -m venv` om de Python-versie expliciet op te geven

2. **Omgevingsvariabelen:**
   - Maak altijd `.env` aan vanuit `.env.example`
   - Commit `.env` bestand niet (het staat in `.gitignore`)
   - Meld je aan met `az login` voor Entra ID-verificatie zonder sleutel

3. **Pakketconflicten:**
   - Gebruik een nieuwe virtuele omgeving
   - Installeer vanuit `requirements.txt` in plaats van afzonderlijke pakketten
   - Voor sommige notebooks zijn extra pakketten nodig; deze worden vermeld in de Markdown-cellen

4. **Azure-services:**
   - Voor Azure AI-services is een actief abonnement vereist
   - Sommige functies zijn regiogebonden
   - Zorg ervoor dat de implementatie van je Azure OpenAI-model de Responses API ondersteunt

### Leerpad

Aanbevolen volgorde van de lessen:
1. **00-course-setup** - Begin hier om je omgeving in te stellen
2. **01-intro-to-ai-agents** - Leer de basisprincipes van AI-agents kennen
3. **02-explore-agentic-frameworks** - Maak kennis met verschillende frameworks
4. **03-agentic-design-patterns** - De belangrijkste ontwerppatronen
5. Ga verder met de genummerde lessen in de aangegeven volgorde

### Een framework kiezen

Kies een framework en runtime op basis van je doelen:
- **De meeste cloudvoorbeelden in Python**: Microsoft Agent Framework (MAF) met `FoundryChatClient`; `as_agent()` maakt een agent binnen het proces aan.
- **Uitzonderingen**: Sommige voorbeelden roepen Azure OpenAI rechtstreeks aan en les 17 gebruikt Foundry Local. Raadpleeg de README van de les voor de vereisten.
- **Agents met prompts aan de serverzijde** vereisen een expliciete aanroep om een agentversie aan te maken. Het hosten van frameworkcode is een afzonderlijke implementatiestap; zie les 02 en 16.

### Hulp krijgen

- Word lid van de [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Raadpleeg de README-bestanden van de lessen voor specifieke richtlijnen
- Bekijk de hoofd- [README.md](./README.md) voor een overzicht van de cursus
- Raadpleeg [Course Setup](./00-course-setup/README.md) voor gedetailleerde installatie-instructies

### Bijdragen

Dit is een open educatief project. Bijdragen zijn welkom:
- Codevoorbeelden verbeteren
- Typefouten of fouten corrigeren
- Verduidelijkende opmerkingen toevoegen
- Nieuwe lesthema's voorstellen
- Vertalen naar andere talen

Bekijk [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) voor actuele behoeften.

## Projectspecifieke context

### Ondersteuning voor meerdere talen

Deze repository gebruikt een geautomatiseerd vertaalsysteem:
- Ondersteuning voor meer dan 50 talen
- Vertalingen staan in `/translations/<lang-code>/` mappen
- De GitHub Actions-workflow verwerkt vertaalupdates
- De bronbestanden staan in het Engels in de hoofdmap van de repository

### Lesstructuur

Elke les volgt een vaste structuur:
1. Videominiatuur met link
2. Geschreven lesmateriaal (README.md)
3. Codevoorbeelden in meerdere frameworks
4. Leerdoelen en vereisten
5. Extra leermiddelen met links

### Naamgeving van codevoorbeelden

Indeling: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Les 1, MAF Python
- `14-sequential.ipynb` - Les 14, geavanceerde MAF-patronen
- `16-python-agent-framework.ipynb` - Les 16, productieklare agent voor klantondersteuning
- `17-local-agent-foundry-local.ipynb` - Les 17, lokale agent met Foundry Local + Qwen

### Speciale mappen

- `translated_images/` - Gelokaliseerde afbeeldingen voor vertalingen
- `images/` - Originele afbeeldingen voor Engelstalige inhoud
- `.devcontainer/` - Configuratie van de ontwikkelcontainer voor VS Code
- `.github/` - GitHub Actions-workflows en -sjablonen

### Afhankelijkheden

Belangrijke pakketten uit `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework en cursusintegraties
- `azure-ai-projects` - Microsoft Foundry-projecten en agentversies
- `azure-identity` - Azure-verificatie (AzureCliCredential)
- `azure-search-documents` - Integratie met Azure AI Search
- `mcp[cli]` - Ondersteuning voor Model Context Protocol

Optionele externe A2A-clients gebruiken `agent-framework-a2a` en `a2a-sdk`, afzonderlijk vastgepind in `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->