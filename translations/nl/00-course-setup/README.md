# Cursus instellen

## Inleiding

In deze les leer je hoe je de codevoorbeelden van deze cursus uitvoert.

## Kom in contact met andere cursisten en krijg hulp

Voordat je begint met het klonen van je repository, kun je deelnemen aan het [Discord-kanaal AI Agents For Beginners](https://aka.ms/ai-agents/discord) voor hulp bij de installatie, vragen over de cursus of contact met andere cursisten.

## Deze repository klonen of forken

Kloon of fork eerst de GitHub-repository. Zo krijg je een eigen versie van het cursusmateriaal waarmee je de code kunt uitvoeren, testen en aanpassen!

Dit kan door op de link te klikken om <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">de repository te forken</a>

Je zou nu via de volgende link je eigen geforkte versie van deze cursus moeten hebben:

![Geforkte repository](../../../translated_images/nl/forked-repo.33f27ca1901baa6a.webp)

### Shallow clone (aanbevolen voor de workshop / Codespaces)

  >De volledige repository kan groot zijn (~3 GB) wanneer je de volledige geschiedenis en alle bestanden downloadt. Als je alleen de workshop volgt of slechts enkele lesmappen nodig hebt, downloadt een shallow clone (of een sparse clone) veel minder.

#### Snelle shallow clone — minimale geschiedenis, alle bestanden

Vervang `<your-username>` in de onderstaande opdrachten door de URL van je fork (of desgewenst de URL van de upstream-repository).

Om alleen de recentste commitgeschiedenis te klonen (kleine download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Om een specifieke branch te klonen:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — minimale blobs en alleen geselecteerde mappen

Dit gebruikt partial clone en sparse-checkout (vereist Git 2.25+; een moderne versie van Git met ondersteuning voor partial clone wordt aanbevolen):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ga naar de repositorymap:

```bash
cd ai-agents-for-beginners
```

Geef vervolgens aan welke mappen je wilt (het onderstaande voorbeeld toont twee mappen):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Als je na het klonen en controleren van de bestanden alleen de bestanden nodig hebt en ruimte wilt vrijmaken (geen Git-geschiedenis), verwijder dan de metadata van de repository (💀onomkeerbaar — je verliest alle Git-functionaliteit):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces gebruiken (aanbevolen om grote lokale downloads te voorkomen)

- Maak een nieuwe Codespace voor deze repository via de [GitHub-interface](https://github.com/codespaces).  

- Voer in de terminal van de nieuw gemaakte Codespace een van de bovenstaande shallow/sparse clone-opdrachten uit om alleen de benodigde lesmappen naar de werkruimte van de Codespace te halen.
- Optioneel: verwijder na het klonen binnen Codespaces .git om extra ruimte vrij te maken (zie de verwijderopdrachten hierboven).
- Let op: als je de repository liever rechtstreeks in Codespaces opent (zonder extra kloon), houd er dan rekening mee dat Codespaces de devcontainer-omgeving opbouwt en mogelijk nog steeds meer beschikbaar stelt dan je nodig hebt.

#### Tips

- Vervang de clone-URL altijd door die van je fork als je wijzigingen wilt aanbrengen/committen.
- Als je later meer geschiedenis of bestanden nodig hebt, kun je die ophalen of sparse-checkout aanpassen om extra mappen op te nemen.

## De code uitvoeren

Deze cursus bevat een reeks Jupyter Notebooks waarmee je praktische ervaring kunt opdoen met het bouwen van AI-agents.

De Foundry-notebooks gebruiken **Microsoft Agent Framework (MAF)**. `FoundryChatClient` stuurt verzoeken naar de **Responses API van je Foundry-project**. De agent en zijn Python-tools draaien in de kernel; het aanroepen van `as_agent()` publiceert geen gehoste agent.

De onderstaande instructies gelden voor de `*-python-agent-framework.ipynb` notebooks. Andere Python-voorbeelden, waaronder de afzonderlijke notebooks voor Azure OpenAI en lokale modellen, hebben hun eigen vereisten.

## Vereisten

- Python 3.12+
  - **LET OP**: Als je Python 3.12 niet hebt geïnstalleerd, zorg dan dat je dit installeert. Maak vervolgens je venv aan met python3.12 om ervoor te zorgen dat de juiste versies uit het bestand requirements.txt worden geïnstalleerd.
  
    >Voorbeeld

    Maak een Python-venv-map aan:

    ```bash
    python -m venv venv
    ```

    Activeer vervolgens de venv-omgeving voor:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: installeer voor de voorbeeldcode met .NET de [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) of hoger. Controleer vervolgens de geïnstalleerde versie van de .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Vereist voor authenticatie. Installeer via [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — Voor toegang tot Microsoft Foundry en Microsoft Foundry Agent Service.
- **Microsoft Foundry-project** — Een project met een geïmplementeerd model (bijvoorbeeld `gpt-5-mini`). Zie [Stap 1](#step-1-create-a-microsoft-foundry-project) hieronder.

We hebben een `requirements.txt` bestand opgenomen in de hoofdmap van deze repository dat alle Python-pakketten bevat die nodig zijn om de codevoorbeelden uit te voeren.

Je kunt ze installeren door de volgende opdracht uit te voeren in je terminal, vanuit de hoofdmap van de repository:

```bash
pip install -r requirements.txt
```

We raden aan een virtuele Python-omgeving aan te maken om conflicten en problemen te voorkomen.

## VSCode instellen

Zorg ervoor dat je de juiste versie van Python gebruikt in VSCode.

![afbeelding](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry en Microsoft Foundry Agent Service instellen

### Stap 1: Een Microsoft Foundry-project maken

Je hebt een Microsoft Foundry- **project** met een geïmplementeerd model nodig om de notebooks uit te voeren. Als je al toegang hebt tot zo'n project, ga dan verder met stap 2. Maak anders het project in de huidige Microsoft Foundry-omgeving; een hub is niet vereist.

1. Ga naar [ai.azure.com](https://ai.azure.com) en meld je aan met je Azure-account.
2. Selecteer **Create project** en volg de aanwijzingen om je project te maken.
3. Ga in het project naar **Build** → **Models**, selecteer een ondersteund model en implementeer het.

### Stap 2: Je projecteindpunt en de naam van je modelimplementatie ophalen

Vanuit je project in de Microsoft Foundry-portal:

- **Projecteindpunt** — Ga naar de pagina **Overview** en kopieer de eindpunt-URL.

![Projectverbindingsreeks](../../../translated_images/nl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Naam van de modelimplementatie** — Ga naar **Build** → **Models**, selecteer je geïmplementeerde model en noteer de naam van de implementatie.

### Stap 3: Aanmelden bij Azure met `az login`

Voer `az login` uit in een terminal **op de machine of in de Codespace waarop je Jupyter-kernel draait**. Kies het abonnement dat het project uit stap 1 bevat.

#### Persoonlijke Microsoft-accounts

Een persoonlijk Microsoft-account (zoals `@hotmail.com` of `@outlook.com`) met een gratis Azure-abonnement of een abonnement met betalen naar gebruik kan deze notebooks gebruiken. Je hebt **geen** werk- of schoolaccount of nieuwe tenant nodig. Je abonnement is al gekoppeld aan een Microsoft Entra-tenant, vaak **Default Directory**. genoemd. Je hebt nog wel een beschikbare modelimplementatie en quotum nodig; modelaanroepen kunnen kosten met zich meebrengen.

Schakel in de Azure-portal over naar de directory die je abonnement bevat en kopieer **Microsoft Entra ID → Overview → Tenant ID**. Als in de CLI het juiste abonnement al is geselecteerd, geeft `az account show --query tenantId -o tsv` dezelfde ID. Vervang de onderstaande tijdelijke aanduidingen (inclusief de punthaken):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Waarom `az login`?** Deze notebooks gebruiken `AzureCliCredential` zodat ze de door jou gekozen CLI-identiteit gebruiken en niet een ander account dat door je editor in de cache is opgeslagen. Er is geen model-API-sleutel nodig. Normaal gesproken geef je **geen** waarde door voor `--scope`: de SDK vraagt een token aan voor de service. Als de CLI je expliciet vraagt je opnieuw aan te melden voor de Foundry-audience, gebruik dan `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behoud het `https://` voorvoegsel.

#### De cursist toegang geven tot het project

Gebruik de rol **Foundry User** (voorheen **Azure AI User**) op het **Foundry-project**, of gelijkwaardige data-plane-machtigingen die zijn overgenomen van de bovenliggende resource om deze notebooks met een bestaande implementatie uit te voeren. Deze rol ondersteunt inferentie binnen het project en het bouwen van agents. Machtiging om de Azure-resource te bekijken of te beheren geeft op zichzelf geen toegang tot de data plane. Het maken van een project en het implementeren van een model in stap 1 zijn afzonderlijke beheertaken.

Controleer in **Access control (IAM)**, van het project de toegang van de cursist voordat je een rol toevoegt. Vraag indien nodig iemand met toestemming om op dat bereik rollen toe te wijzen (bijvoorbeeld een **Owner** op dat bereik) om de volgende opdracht uit te voeren. Gebruik de **gebruikersobject-ID van de cursist in de tenant van het project**, niet het e-mailadres, de tenant-ID of de abonnements-ID. De cursist kan deze na aanmelding ophalen met `az ad signed-in-user show --query id -o tsv`. Kopieer de volledige Azure- **resource-ID** (die eindigt op `/accounts/<account>/projects/<project>`) uit de portaleigenschappen van het project; dit is **niet** het HTTPS-eindpunt.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dit is de stabiele rol-ID die wordt aanbevolen in [Microsoft Learn: op rollen gebaseerd toegangsbeheer voor Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Het kan enkele minuten duren voordat een nieuwe toewijzing van kracht wordt.

### Stap 4: Je `.env` bestand maken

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
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabele | Waar je deze vindt |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portal → je project → pagina **Overview** van het project |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portal → **Build** → **Models** → de implementatienaam van je geïmplementeerde model |
| `AZURE_TENANT_ID` (optioneel) | Stel in op de tenant-ID uit stap 3 om tokenaanvragen aan de directory van het project te koppelen. Laat leeg om de actieve CLI-directory te gebruiken. |

Dat is alles voor de meeste lessen! De notebooks worden automatisch geauthenticeerd via je `az login` sessie.

### Stap 5: Python-afhankelijkheden installeren

```bash
pip install -r requirements.txt
```

Voer dit uit binnen de virtuele omgeving die je eerder hebt gemaakt en selecteer die omgeving vervolgens als de Jupyter-kernel van het notebook.

### Je instellingen controleren

- [ ] Voer `az account show` uit in de omgeving van de kernel. Vergelijk `tenantId` en het abonnement `id` met de directory en het abonnement die voor het Foundry-project in de Azure-portal worden weergegeven.
- [ ] Voer `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`uit. Een tijdstempel betekent dat Entra een Foundry-token heeft uitgegeven; de query voorkomt dat het token zelf wordt weergegeven. Dit test de projectmachtigingen **niet** op toegang.
- [ ] Open de Foundry-resource en het project van dat abonnement. Vergelijk de **Overview → Project endpoint** met `AZURE_AI_PROJECT_ENDPOINT` in je `.env`, inclusief de hostnaam van het account en `/api/projects/<project-name>`. Controleer de implementatienaam in hetzelfde project. De URL alleen identificeert het abonnement of de tenant niet.
- [ ] Na `az login`, `az account set` of een wijziging in `.env` start je de Jupyter-kernel opnieuw en voer je het notebook uit vanaf de eerste cel. De voorafgaande controle verifieert de configuratie en het verkrijgen van tokens; de eerste uitvoering van de agent controleert de toegang tot de service. Deel geen tokens of onbewerkte accountuitvoer wanneer je om hulp vraagt.

## Optionele installatie: Foundry IQ (Azure AI Search; lessen 5 en 16)

Lessen 5 en 16 gebruiken standaard een **kennisbank in het geheugen** . Les 5 maakt nooit verbinding met een Search-service. Les 16 schakelt alleen over naar een bestaande index als **zowel** `AZURE_SEARCH_SERVICE_ENDPOINT` als `AZURE_SEARCH_API_KEY` zijn ingesteld. Er worden alleen query's op de index uitgevoerd, dus gebruik een **querysleutel**, geen beheerderssleutel. Zie de [vereisten voor les 16](../16-deploying-scalable-agents/README.md#prerequisites) voor de indexvelden.

De onderstaande RBAC-stappen gelden voor de afzonderlijke handleiding voor het maken van indexen en voor je eigen code. Sla ze over voor de lesnotebooks; ze schakelen sleutelloze Search in les 16 niet in.

1. **Schakel op rollen gebaseerde toegang in** op je zoekservice:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Wijs jezelf de vereiste rollen toe** (indexen maken/laden en bevragen):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Voeg het eindpunt toe** aan je `.env` bestand:

| Variabele | Waar je deze vindt |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portal → je **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Voor de optionele integratie in les 16: Azure-portal → je zoekservice → **Settings** → **Keys** → **Manage query keys** |

> **Waarom zonder sleutel?** Beheerderssleutels geven volledige schrijftoegang tot je zoekservice en kunnen uitlekken via `.env` bestanden. Met RBAC wordt in plaats daarvan je `az login` identiteit gebruikt — hetzelfde sleutelloze Entra ID-patroon dat de cursusnotebooks gebruiken (via `AzureCliCredential` / `DefaultAzureCredential`). Zie [Verbinding maken met Azure AI Search met behulp van rollen](https://learn.microsoft.com/azure/search/search-security-rbac).

Zie de [installatiehandleiding voor Azure AI Search](./AzureSearch.md) voor volledige voorbeelden van het maken van indexen in Python en .NET.

## Aanvullende instellingen voor notebooks die Azure OpenAI rechtstreeks aanroepen

De Azure OpenAI-variant in Les 2 en het notebook met systeemberichten in Les 6 roepen **Azure OpenAI** rechtstreeks aan in plaats van via een Foundry-project. Stel de volgende variabelen alleen in voor voorbeelden die ze gebruiken; ze zijn niet vereist voor `*-python-agent-framework.ipynb`.

| Variabele | Waar te vinden |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → je **Azure OpenAI**-resource → **Keys and Endpoint** → Endpoint (bijv. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | De naam van je geïmplementeerde model (bijv. `gpt-5-mini`) dat de Responses API ondersteunt |
| `AZURE_OPENAI_API_KEY` | Optioneel — alleen als je verificatie op basis van sleutels gebruikt in plaats van `az login` / Entra ID |

> De Responses API gebruikt het stabiele `/openai/v1/`-endpoint, dus `api-version` is niet vereist. Meld je aan met `az login` om Entra ID-verificatie zonder sleutel te gebruiken.

## Alternatieve provider: MiniMax (compatibel met OpenAI)

[MiniMax](https://platform.minimaxi.com/) biedt modellen met een grote context (tot 204K tokens) via een API die compatibel is met OpenAI. Omdat `OpenAIChatClient` van Microsoft Agent Framework met elk OpenAI-compatibel endpoint werkt, kun je MiniMax gebruiken als direct inzetbaar alternatief voor lessen die `OpenAIChatClient` gebruiken.

Voeg deze variabelen toe aan je bestand `.env`:

| Variabele | Waar te vinden |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Gebruik `https://api.minimax.io/v1` (standaardwaarde) |
| `MINIMAX_MODEL_ID` | De te gebruiken modelnaam (bijv. `MiniMax-M3`) |

**Voorbeeldmodellen**: `MiniMax-M3` (aanbevolen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (snellere antwoorden). Modelnamen en beschikbaarheid kunnen in de loop der tijd veranderen, en toegang tot een bepaald model kan afhankelijk zijn van je account.

De codevoorbeelden die `OpenAIChatClient` gebruiken (bijv. de hotelboekingsworkflow in Les 14) detecteren en gebruiken je MiniMax-configuratie automatisch wanneer `MINIMAX_API_KEY` is ingesteld.

## Alternatieve provider: Novita AI (compatibel met OpenAI)

[Novita AI](https://novita.ai/llm-api) biedt een API die compatibel is met OpenAI voor open-source- en geavanceerde LLM's (DeepSeek, Llama, Qwen en meer). Omdat `OpenAIChatClient` van Microsoft Agent Framework met elk OpenAI-compatibel endpoint werkt, kun je Novita AI gebruiken als direct inzetbaar alternatief voor Azure OpenAI of OpenAI.

Voeg deze variabelen toe aan je bestand `.env`:

| Variabele | Waar te vinden |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Gebruik `https://api.novita.ai/openai/v1` (standaardwaarde) |
| `NOVITA_MODEL_ID` | De te gebruiken modelnaam (bijv. `moonshotai/kimi-k3`) |

**Voorbeeldmodellen**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI host ook veel andere open-source modelfamilies (Llama, Qwen, GLM en meer) — raadpleeg de [modelbibliotheek van Novita AI](https://novita.ai/llm-api) voor de actuele lijst met beschikbare modellen en hun model-ID's.

De huidige voorbeelden gebruiken `NOVITA_*`-variabelen niet automatisch. Om Novita AI te gebruiken, geef je deze waarden expliciet door bij het aanmaken van `OpenAIChatClient` in het voorbeeld dat je uitvoert.

## Alternatieve provider: Foundry Local (modellen lokaal uitvoeren)

[Foundry Local](https://foundrylocal.ai) is een lichtgewicht runtime die taalmodellen **volledig op je eigen computer** downloadt, beheert en aanbiedt via een OpenAI-compatibele API — de cloud is niet nodig.

Omdat `OpenAIChatClient` van Microsoft Agent Framework met elk OpenAI-compatibel endpoint werkt, is Foundry Local een direct inzetbaar lokaal alternatief voor Azure OpenAI.

**1. Foundry Local installeren**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Een model downloaden en uitvoeren** (hiermee wordt ook de lokale service gestart):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. De Python SDK installeren** die wordt gebruikt om het model te laden en het lokale endpoint te starten:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework naar je lokale model laten verwijzen:**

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

> **Opmerking:** Foundry Local biedt een OpenAI-compatibel **Chat Completions**-endpoint. Gebruik dit voor lokale ontwikkeling en scenario's zonder internetverbinding. Gebruik Azure OpenAI of een Microsoft Foundry-project voor de volledige functionaliteit van de **Responses API** (statusbehoudende gesprekken enz.).

## Aanvullende configuratie voor Les 8 (Bing Grounding-workflow)

Het voorbeeld van een voorwaardelijke workflow in Les 8 gebruikt **Grounding with Bing Search**. Hiervoor is een afzonderlijke, betaalde Bing-resource nodig die is verbonden met je Foundry-project, evenals een modelimplementatie die de tool ondersteunt. Vraag een projectbeheerder om de resource beschikbaar te stellen en te verbinden; dagelijkse notebookgebruikers hebben alleen toestemming nodig om de bestaande projectverbinding te gebruiken. Raadpleeg [Agents gronden met Bing Search-tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) voor de actuele configuratiestappen.

Stel deze variabele in `.env` in als je van plan bent het voorbeeld uit te voeren:

| Variabele | Waar te vinden |
|----------|-----------------|
| `BING_CONNECTION_ID` | Open in je Foundry-project **Connections**, selecteer de Bing Search-verbinding en kopieer de volledige projectverbindings-ID. Raadpleeg de [configuratiehandleiding voor Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Problemen oplossen

### 'Verificatie bij tenant mislukt' of AADSTS-fouten

Controleer de directory van het project, voer vervolgens `az login --tenant "<tenant-id>"` uit en selecteer het abonnement opnieuw. Als je `AZURE_TENANT_ID` hebt ingesteld, moet deze overeenkomen. Voltooi eventuele interactieve MFA- of toestemmingsprompt. Als de fout aanhoudt, gebruik je de specifieke AADSTS-code om de oorzaak vast te stellen; een nieuwe directory aanmaken geeft geen toegang tot het bestaande project.

### 401- of 403 PermissionDenied

Een **401** betekent meestal dat de service het token niet heeft geaccepteerd: controleer de aanmelding, tenant, projectendpoint en tokenaudience in [Je configuratie controleren](#verify-your-setup). Een **403** na succesvolle tokenverwerving betekent meestal dat de aangemelde principal niet de rol **Foundry User** heeft voor dat project. Controleer de effectieve toewijzing, het bereik en de propagatietijd voordat je het opnieuw probeert. Dat een directe Azure OpenAI-modelaanroep slaagt, bewijst niet dat je toegang hebt tot Foundry Agent Service.

### De terminal werkt, maar het notebook niet

Gebruik in VS Code **Kernel selecteren** om de Python-omgeving te kiezen waarin je `requirements.txt` hebt geïnstalleerd. Controleer `import sys; print(sys.executable)` in het notebook als je twijfelt. Een lokale terminal, externe kernel en Codespace kunnen elk een andere CLI-sessie hebben. Meld je aan op de plek waar de kernel draait, controleer op verouderde shellvariabelen die `.env` overschrijven, start de kernel opnieuw en voer alles vanaf de eerste cel opnieuw uit. Het Azure-account in VS Code kan verschillen van `az account show`; deze notebooks gebruiken bewust die laatste.

Als een ander voorbeeld `DefaultAzureCredential` gebruikt, kan [de bijbehorende referentieketen](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) vóór de CLI een serviceprincipal configureren via omgevingsvariabelen, een beheerde identiteit of een in VS Code opgeslagen identiteit selecteren. Controleer welke identiteit de projectrol heeft. Gebruik voor een lokale oefening op basis van de CLI `AzureCliCredential` in plaats van machtigingen toe te wijzen aan een onbedoelde identiteit.

### Het aanmeldvenster werkt niet op Windows of kan niet extern worden geopend

Probeer bij een Windows Web Account Manager (WAM)-fout browseraanmelding: voer `az config set core.enable_broker_on_windows=false` uit en daarna `az login --tenant "<tenant-id>"`. Stel de optie weer in op `true` om WAM te herstellen. Voer voor Codespaces, SSH of een andere omgeving zonder browser `az login --tenant "<tenant-id>" --use-device-code` uit **in de externe terminal** en volg de instructies. Raadpleeg [interactief aanmelden bij Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fouten bij SSL-certificaatverificatie op macOS

Als je macOS gebruikt en een fout zoals deze tegenkomt:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dit is een bekend probleem met Python op macOS, waarbij de systeem-SSL-certificaten niet automatisch worden vertrouwd. Probeer de volgende oplossingen in deze volgorde:

**Optie 1: Voer het script Install Certificates van Python uit (aanbevolen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Optie 2: Installeer en gebruik `truststore`**

```bash
pip install truststore
```

Voeg vervolgens het volgende toe bovenaan je notebook of script, voordat je netwerkverzoeken doet:

```python
import truststore
truststore.inject_into_ssl()
```

## Loop je ergens vast?

Als je problemen ondervindt bij het uitvoeren van deze configuratie, kun je terecht op onze <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> of <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">een probleem melden</a>.

## Volgende les

Je bent nu klaar om de code voor deze cursus uit te voeren. Veel plezier met meer leren over de wereld van AI-agents! 

[Inleiding tot AI-agents en toepassingsvoorbeelden van agents](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->