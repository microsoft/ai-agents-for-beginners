# Cursusopzet

## Introductie

Deze les behandelt hoe je de codesamples van deze cursus kunt uitvoeren.

## Doe mee met andere leerlingen en krijg hulp

Voordat je begint met het klonen van je repo, sluit je aan bij het [AI Agents For Beginners Discord-kanaal](https://aka.ms/ai-agents/discord) om hulp te krijgen bij de setup, vragen te stellen over de cursus, of om in contact te komen met andere leerlingen.

## Clone of Fork deze Repo

Om te beginnen, clone of fork je de GitHub repository. Dit maakt een eigen versie van het cursusmateriaal zodat je de code kunt uitvoeren, testen en aanpassen!

Dit kan door te klikken op de link naar <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork de repo</a>

Je zou nu je eigen geforkte versie van deze cursus moeten hebben via de volgende link:

![Geforkte Repo](../../../translated_images/nl/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (aanbevolen voor workshop / Codespaces)

  >De volledige repository kan groot zijn (~3 GB) als je de volledige geschiedenis en alle bestanden downloadt. Als je alleen de workshop bijwoont of slechts een paar lesmappen nodig hebt, downloadt een shallow clone (of sparse clone) veel minder.

#### Snelle shallow clone — minimale geschiedenis, alle bestanden

Vervang `<your-username>` in onderstaande commando's met je fork-URL (of de upstream URL als je dat liever hebt).

Om alleen de nieuwste commitgeschiedenis te clonen (kleine download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Om een specifieke branch te clonen:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Gedeeltelijke (sparse) clone — minimale blobs + alleen geselecteerde mappen

Dit gebruikt gedeeltelijke clone en sparse-checkout (vereist Git 2.25+ en aanbevolen moderne Git met ondersteuning voor gedeeltelijke clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ga naar de repo map:

```bash
cd ai-agents-for-beginners
```

Geef vervolgens op welke mappen je wilt (voorbeeld hieronder toont twee mappen):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Na het clonen en verifiëren van de bestanden, als je alleen bestanden nodig hebt en ruimte wilt vrijmaken (geen git-geschiedenis), verwijder dan de repository-metadata (💀onomkeerbaar — je verliest alle Git-functionaliteit):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Gebruik van GitHub Codespaces (aanbevolen om lokale grote downloads te vermijden)

- Maak een nieuwe Codespace voor deze repo via de [GitHub UI](https://github.com/codespaces).  

- Voer in de terminal van de nieuw aangemaakte codespace een van de bovenstaande shallow/sparse clone commando's uit om alleen de benodigde lesmappen in de Codespace werkruimte te brengen.
- Optioneel: verwijder na het clonen binnen Codespaces .git om extra ruimte vrij te maken (zie verwijdercommando's hierboven).
- Opmerking: als je de repo liever direct opent in Codespaces (zonder extra clone), wees ervan bewust dat Codespaces de devcontainer-omgeving zal opzetten en mogelijk nog meer provisioneert dan je nodig hebt.

#### Tips

- Vervang altijd de clone URL met je fork als je wilt editen/commiten.
- Als je later meer geschiedenis of bestanden nodig hebt, kun je deze ophalen of sparse-checkout aanpassen om extra mappen op te nemen.

## De Code Uitvoeren

Deze cursus biedt een reeks Jupyter Notebooks die je kunt uitvoeren om hands-on ervaring op te doen met het bouwen van AI Agents.

De codesamples gebruiken **Microsoft Agent Framework (MAF)** met de `FoundryChatClient`, die verbinding maakt met **Microsoft Foundry Agent Service V2** (de Responses API) via **Microsoft Foundry**.

Alle Python notebooks zijn gelabeld `*-python-agent-framework.ipynb`.

## Vereisten

- Python 3.12+
  - **OPMERKING**: Als je Python3.12 niet geïnstalleerd hebt, zorg dan dat je het installeert. Maak vervolgens je venv aan met python3.12 om te zorgen dat de juiste versies worden geïnstalleerd vanuit het requirements.txt-bestand.
  
    >Voorbeeld

    Maak Python venv map aan:

    ```bash
    python -m venv venv
    ```

    Activeer dan de venv omgeving voor:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Voor de voorbeeldcodes die .NET gebruiken, zorg dat je [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) of later installeert. Controleer dan je geïnstalleerde .NET SDK-versie:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Vereist voor authenticatie. Installeer van [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — Voor toegang tot Microsoft Foundry en Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — Een project met een uitgerold model (bijv. `gpt-5-mini`). Zie [Stap 1](#step-1-create-a-microsoft-foundry-project) hieronder.

We hebben een `requirements.txt` bestand opgenomen in de root van deze repository met alle benodigde Python pakketten om de codesamples uit te voeren.

Je kunt ze installeren door het volgende commando in je terminal te draaien in de root van de repository:

```bash
pip install -r requirements.txt
```

We raden aan een Python virtuele omgeving aan te maken om conflicten en problemen te vermijden.

## Setup VSCode

Zorg ervoor dat je de juiste Python-versie gebruikt in VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry en Microsoft Foundry Agent Service Instellen

### Stap 1: Maak een Microsoft Foundry-project aan

Je hebt een Microsoft Foundry **project** nodig met een uitgerold model om de notebooks uit te voeren. Maak het project direct aan in de huidige Microsoft Foundry-omgeving; een hub is niet vereist.

1. Ga naar [ai.azure.com](https://ai.azure.com) en meld je aan met je Azure-account.
2. Selecteer **Project maken** en volg de instructies om je project aan te maken.
3. Rol in het project een model uit (bijv. `gpt-5-mini`) via **Modellen + Eindpunten** → **Model uitrollen**.

### Stap 2: Haal je project-eindpunt en model-uitrolnaam op

Vanuit je project in het Microsoft Foundry-portaal:

- **Project-eindpunt** — Ga naar de **Overzicht**-pagina en kopieer de eindpunt-URL.

![Project connectiestring](../../../translated_images/nl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modeluitrolnaam** — Ga naar **Modellen + Eindpunten**, selecteer je uitgerolde model en noteer de **Uitrolnaam** (bijv. `gpt-5-mini`).

### Stap 3: Meld je aan bij Azure met `az login`

De meeste notebooks authenticeren via je **Azure CLI-aanmelding** — met gebruik van `AzureCliCredential` of `DefaultAzureCredential` (beide gebruiken je `az login` sessie) uit het `azure-identity` pakket — dus ze hebben geen API-sleutels nodig. Een paar lessen en optionele integraties gebruiken API-sleutels; check de vereisten van elke les voor eventuele extra omgevingsvariabelen. Dit vergt dat je bent ingelogd via de Azure CLI.

1. **Installeer de Azure CLI** als je dat nog niet gedaan hebt: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Log in** door het volgende uit te voeren:

    ```bash
    az login
    ```

    Of als je in een remote/Codespace-omgeving bent zonder browser:

    ```bash
    az login --use-device-code
    ```

3. **Selecteer je abonnement** als je daarom wordt gevraagd — kies die met je Foundry-project.

4. **Controleer** dat je bent ingelogd:

    ```bash
    az account show
    ```

> **Waarom `az login`?** De notebooks authenticeren met `AzureCliCredential` (of `DefaultAzureCredential`, die ook je Azure CLI-aanmelding oppikt) uit het `azure-identity` pakket. Dit betekent dat je Azure CLI-sessie de credentials levert — geen API-sleutels of geheimen in je `.env` bestand. Dit is een [beveiligingsbest practice](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Stap 4: Maak je `.env` bestand aan

Kopieer het voorbeeldbestand:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Open `.env` en vul deze twee waarden in:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabele | Waar te vinden |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portaal → je project → **Overzicht** pagina |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portaal → **Modellen + Eindpunten** → naam van je uitgerolde model |

Dat is het voor de meeste lessen! De notebooks authenticeren automatisch via je `az login` sessie.

### Stap 5: Installeer Python-afhankelijkheden

```bash
pip install -r requirements.txt
```

We raden aan dit binnen de virtuele omgeving te doen die je eerder hebt aangemaakt.

## Optionele Setup: Azure AI Search (Lessen 5 en 16)

De Lesson 5 (Agentic RAG) en Lesson 16 notebooks werken direct met een **in-memory kennisbasis** — geen extra Azure-bronnen nodig. Als je ze wilt ondersteunen met een echte **Azure AI Search** index, let dan op dat de **Lesson 16 notebook momenteel key-gebaseerde authenticatie gebruikt**: hij schakelt van in-memory zoek naar Azure AI Search alleen als **zowel** `AZURE_SEARCH_SERVICE_ENDPOINT` **als** `AZURE_SEARCH_API_KEY` zijn ingesteld, en blijft anders bij in-memory zoek — dus om deze te gebruiken tegen een echte index moet je ook de admin-sleutel instellen. Keyless authenticatie met Microsoft Entra ID (RBAC) is de aanbevolen aanpak voor je eigen productiecode, consistent met de `az login` flow die overal anders in deze cursus wordt gebruikt.

De RBAC-stappen hieronder gelden voor de setup-guide samples en je eigen code. Ze schakelen geen keyless authenticatie in voor de Lesson 16 notebook; Lesson 16 vereist nog steeds zowel het eindpunt als de admin-sleutel om Azure AI Search te gebruiken.

1. **Schakel rolgebaseerde toegang in** op je zoekservice:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Ken jezelf de vereiste rollen toe** (indexen maken/laden en query's uitvoeren):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Voeg het eindpunt toe** aan je `.env` bestand:

| Variabele | Waar te vinden |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → je **Azure AI Search** resource → **Overzicht** → URL |
| `AZURE_SEARCH_API_KEY` | Vereist (met het eindpunt) om Azure AI Search mogelijk te maken in de Lesson 16 notebook, die key-gebaseerde auth gebruikt. Azure portal → **Instellingen** → **Sleutels** → primaire admin-sleutel |

> **Waarom keyless?** Admin-sleutels geven volledige schrijfrechten op je zoekservice en kunnen lekken via `.env` bestanden. Met RBAC wordt in plaats daarvan je `az login` identiteit gebruikt — hetzelfde keyless Entra ID-patroon dat de cursusnotebooks gebruiken (via `AzureCliCredential` / `DefaultAzureCredential`). Zie [Verbinden met Azure AI Search via rollen](https://learn.microsoft.com/azure/search/search-security-rbac).

Zie de [Azure AI Search setup-gids](./AzureSearch.md) voor volledige index-creatievoorbeelden in Python en .NET.

## Extra Setup voor Lessen die Azure OpenAI Direct Aanroepen (Lessen 6 en 8)

Sommige notebooks in lessen 6 en 8 roepen **Azure OpenAI** direct aan (met de **Responses API**) in plaats van via een Microsoft Foundry-project. Deze samples gebruikten eerder GitHub Models, die zijn verouderd en de Responses API niet ondersteunen. Voeg deze variabelen toe aan je `.env` bestand:

| Variabele | Waar te vinden |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → je **Azure OpenAI** resource → **Sleutels en Eindpunt** → Eindpunt (bijv. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | De naam van je uitgerolde model (bijv. `gpt-5-mini`) die de Responses API ondersteunt |
| `AZURE_OPENAI_API_KEY` | Optioneel — alleen als je key-gebaseerde auth gebruikt in plaats van `az login` / Entra ID |

> De Responses API gebruikt het stabiele `/openai/v1/` eindpunt, dus geen `api-version` is vereist. Meld je aan met `az login` om keyless Entra ID authenticatie te gebruiken.

## Alternatieve Provider: MiniMax (OpenAI-compatibel)

[MiniMax](https://platform.minimaxi.com/) biedt grote contextmodellen (tot 204K tokens) via een OpenAI-compatibele API. Aangezien de Microsoft Agent Framework's `OpenAIChatClient` werkt met elke OpenAI-compatibele endpoint, kun je MiniMax als drop-in alternatief gebruiken voor lessen die `OpenAIChatClient` gebruiken.

Voeg deze variabelen toe aan je `.env` bestand:

| Variabele | Waar te vinden |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Sleutels |
| `MINIMAX_BASE_URL` | Gebruik `https://api.minimax.io/v1` (standaardwaarde) |
| `MINIMAX_MODEL_ID` | Modelnaam om te gebruiken (bijv. `MiniMax-M3`) |

**Voorbeeldmodellen**: `MiniMax-M3` (aanbevolen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (snellere reacties). Modelnamen en beschikbaarheid kunnen in de loop der tijd veranderen, en toegang tot een model kan afhankelijk zijn van je account.

De codesamples die `OpenAIChatClient` gebruiken (bijv. Les 14 hotelboekingsworkflow) detecteren en gebruiken automatisch je MiniMax-configuratie wanneer `MINIMAX_API_KEY` is ingesteld.

## Alternatieve Provider: Novita AI (OpenAI-compatibel)

[Novita AI](https://novita.ai/llm-api) biedt een OpenAI-compatibele API voor open-source en geavanceerde LLM's (DeepSeek, Llama, Qwen en meer). Omdat het `OpenAIChatClient` van het Microsoft Agent Framework werkt met elk OpenAI-compatibel eindpunt, kun je Novita AI gebruiken als een drop-in alternatief voor Azure OpenAI of OpenAI.

Voeg deze variabelen toe aan je `.env` bestand:

| Variabele | Waar te vinden |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Gebruik `https://api.novita.ai/openai/v1` (standaardwaarde) |
| `NOVITA_MODEL_ID` | Modelnaam om te gebruiken (bijv. `moonshotai/kimi-k3`) |

**Voorbeeldmodellen**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI host ook vele andere open-source modelfamilies (Llama, Qwen, GLM en meer) — bekijk de [Novita AI modelbibliotheek](https://novita.ai/llm-api) voor de actuele lijst van beschikbare modellen en hun model-ID's.

De huidige voorbeelden gebruiken niet automatisch `NOVITA_*` variabelen. Om Novita AI te gebruiken, geef deze waarden expliciet door bij het aanmaken van `OpenAIChatClient` in het voorbeeld dat je draait.

## Alternatieve Provider: Foundry Local (Modellen lokaal draaien)

[Foundry Local](https://foundrylocal.ai) is een lichte runtime die taalmodellen **geheel op je eigen machine** downloadt, beheert en serveert via een OpenAI-compatibele API — geen cloud vereist.

Omdat het `OpenAIChatClient` van het Microsoft Agent Framework werkt met elk OpenAI-compatibel eindpunt, is Foundry Local een lokaal drop-in alternatief voor Azure OpenAI.

**1. Installeer Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download en start een model** (dit start ook de lokale service):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installeer de Python SDK** die wordt gebruikt om het model te laden en het lokale eindpunt te starten:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Richt het Microsoft Agent Framework naar je lokale model:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Opmerking:** Foundry Local biedt een OpenAI-compatibel **Chat Completions** eindpunt. Gebruik dit voor lokale ontwikkeling en offline scenario's. Voor het volledige **Responses API** functieset (statushoudende gesprekken, enz.), gebruik Azure OpenAI of een Microsoft Foundry-project.

## Extra Setup voor Les 8 (Bing Grounding Workflow)

De voorwaardelijke workflow-notebook in les 8 gebruikt **Bing grounding** via Microsoft Foundry. Als je van plan bent dat voorbeeld te draaien, voeg dan deze variabele toe aan je `.env` bestand:

| Variabele | Waar te vinden |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry portal → je project → **Management** → **Connected resources** → je Bing-verbinding → kopieer de connection ID |

## Problemen oplossen

### SSL-certificaatverificatiefouten op macOS

Als je op macOS bent en een fout krijgt zoals:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dit is een bekend probleem met Python op macOS waarbij de systeem-SSL-certificaten niet automatisch vertrouwd worden. Probeer de volgende oplossingen achtereenvolgens:

**Optie 1: Voer de Install Certificates script van Python uit (aanbevolen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Optie 2: Gebruik `connection_verify=False` in je notebook (alleen voor GitHub Models notebooks)**

In de Lesson 6 notebook (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) is een uitgecommentarieerde workaround al opgenomen. Haal de commentaar weg bij `connection_verify=False` als je certificaatfouten krijgt:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Waarschuwing:** Het uitschakelen van SSL-verificatie (`connection_verify=False`) vermindert de veiligheid doordat certificaatvalidatie wordt overgeslagen. Gebruik dit alleen als tijdelijke workaround in ontwikkelomgevingen. Nooit in productie.

**Optie 3: Installeer en gebruik `truststore`**

```bash
pip install truststore
```

Voeg dan het volgende toe bovenaan je notebook of script vóór het maken van netwerkverbindingen:

```python
import truststore
truststore.inject_into_ssl()
```

## Vastgelopen?

Als je problemen hebt met deze setup, kom dan naar onze <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> of <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">maak een issue aan</a>.

## Volgende les

Je bent nu klaar om de code van deze cursus te draaien. Veel plezier met het leren over de wereld van AI-agenten! 

[Introductie tot AI-agenten en gebruiksscenario's](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->