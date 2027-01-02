# Cursus instellen

## Inleiding

In deze les leer je hoe je de codevoorbeelden van deze cursus uitvoert.

## Sluit je aan bij andere cursisten en vraag om hulp

Voordat je je repository kloont, kun je je aansluiten bij het [Discord-kanaal AI Agents For Beginners](https://aka.ms/ai-agents/discord) voor hulp bij de installatie, vragen over de cursus of om contact te leggen met andere cursisten.

## Deze repository klonen of forken

Kloon of fork om te beginnen de GitHub-repository. Zo maak je een eigen versie van het cursusmateriaal die je kunt uitvoeren, testen en aanpassen!

Dit doe je door op de link te klikken om de repository te <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forken</a>

Je zou nu een eigen geforkte versie van deze cursus moeten hebben via de volgende link:

![Geforkte repository](../../../translated_images/nl/forked-repo.33f27ca1901baa6a.webp)

### Ondiepe kloon (aanbevolen voor de workshop / Codespaces)

  >De volledige repository kan groot zijn (~3 GB) wanneer je de volledige geschiedenis en alle bestanden downloadt. Als je alleen de workshop volgt of maar een paar lesmappen nodig hebt, downloadt een ondiepe kloon (of een sparse kloon) veel minder.

#### Snelle ondiepe kloon — minimale geschiedenis, alle bestanden

Vervang `<your-username>` in de onderstaande opdrachten door de URL van je fork (of de upstream-URL als je dat liever hebt).

Alleen de meest recente commitgeschiedenis klonen (kleine download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Een specifieke branch klonen:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Gedeeltelijke (sparse) kloon — minimale blobs en alleen geselecteerde mappen

Dit maakt gebruik van gedeeltelijk klonen en sparse-checkout (vereist Git 2.25+; een moderne Git-versie met ondersteuning voor gedeeltelijk klonen wordt aanbevolen):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Navigeer naar de repositorymap:

```bash
cd ai-agents-for-beginners
```

Geef vervolgens op welke mappen je wilt (het onderstaande voorbeeld toont twee mappen):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Als je na het klonen en controleren van de bestanden alleen de bestanden nodig hebt en ruimte wilt vrijmaken (geen Git-geschiedenis), verwijder dan de metagegevens van de repository (💀onomkeerbaar — je verliest alle Git-functionaliteit):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces gebruiken (aanbevolen om grote lokale downloads te vermijden)

- Maak voor deze repository een nieuwe Codespace via de [GitHub-interface](https://github.com/codespaces).  

- Voer in de terminal van de nieuw aangemaakte Codespace een van de bovenstaande opdrachten voor ondiep klonen of/sparse klonen uit om alleen de lesmappen die je nodig hebt naar de Codespace-werkruimte te kopiëren.
- Optioneel: verwijder na het klonen in Codespaces .git om extra ruimte vrij te maken (zie de bovenstaande verwijderingsopdrachten).
- Opmerking: als je de repository liever rechtstreeks in Codespaces opent (zonder extra kloon), houd er dan rekening mee dat Codespaces de devcontainer-omgeving opzet en mogelijk alsnog meer inricht dan je nodig hebt.

#### Tips

- Vervang de kloon-URL altijd door die van je fork als je wijzigingen wilt aanbrengen en/committen.
- Als je later meer geschiedenis of bestanden nodig hebt, kun je die ophalen of sparse-checkout aanpassen om extra mappen op te nemen.

## De code uitvoeren

Deze cursus bevat een reeks Jupyter Notebooks waarmee je praktische ervaring kunt opdoen met het bouwen van AI-agents.

De Foundry-notebooks gebruiken **Microsoft Agent Framework (MAF)**. `FoundryChatClient` stuurt aanvragen naar de **Responses API in je Foundry-project**. De agent en de Python-tools worden in de kernel uitgevoerd; aanroepen `as_agent()` publiceert geen gehoste agent.

De onderstaande instructies zijn van toepassing op de `*-python-agent-framework.ipynb` notebooks. Voor andere Python-voorbeelden, waaronder de afzonderlijke notebooks voor Azure OpenAI en lokale modellen, gelden eigen vereisten.

## Vereisten

- Python 3.12+
  - **OPMERKING**: Als Python 3.12 niet is geïnstalleerd, installeer dit dan. Maak vervolgens je venv met python3.12 aan, zodat de juiste versies uit het bestand requirements.txt worden geïnstalleerd.
  
    >Voorbeeld

    Maak een map voor de Python-venv aan:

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

- .NET 10+: installeer voor de codevoorbeelden die .NET gebruiken [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) of hoger. Controleer vervolgens welke versie van de .NET SDK is geïnstalleerd:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Vereist voor verificatie. Installeer via [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — Voor toegang tot Microsoft Foundry en Microsoft Foundry Agent Service.
- **Microsoft Foundry-project** — Een project met een geïmplementeerd model (bijv. `gpt-5-mini`). Zie [Stap 1](#step-1-create-a-microsoft-foundry-project) hieronder.

We hebben een `requirements.txt` bestand opgenomen in de hoofdmap van deze repository met alle benodigde Python-pakketten om de codevoorbeelden uit te voeren.

Je kunt ze installeren door de volgende opdracht uit te voeren in een terminal in de hoofdmap van de repository:

```bash
pip install -r requirements.txt
```

We raden aan een virtuele Python-omgeving te maken om conflicten en problemen te voorkomen.

## VSCode instellen

Zorg ervoor dat je in VSCode de juiste versie van Python gebruikt.

![afbeelding](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry en Microsoft Foundry Agent Service instellen

### Stap 1: een Microsoft Foundry-project maken

Je hebt een Microsoft Foundry **project** met een geïmplementeerd model nodig om de notebooks uit te voeren. Als je al toegang hebt tot een dergelijk project, ga dan naar stap 2. Maak anders het project aan in de huidige Microsoft Foundry-ervaring; een hub is niet vereist.

1. Ga naar [ai.azure.com](https://ai.azure.com) en meld je aan met je Azure-account.
2. Selecteer **Project maken** en volg de aanwijzingen om je project te maken.
3. Ga in het project naar **Bouwen** → **Modellen**, selecteer een ondersteund model en implementeer dit.

### Stap 2: het projecteindpunt en de naam van de modelimplementatie ophalen

Ga in de Microsoft Foundry-portal naar je project:

- **Projecteindpunt** — Ga naar de pagina **Overzicht** en kopieer de eindpunt-URL.

![Verbindingsreeks van het project](../../../translated_images/nl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Naam van de modelimplementatie** — Ga naar **Bouwen** → **Modellen**, selecteer het geïmplementeerde model en noteer de implementatienaam.

### Stap 3: meld je met `az login`

aan bij Azure `az login` Voer dit uit in een terminal **op de machine of in de Codespace waarop je Jupyter-kernel draait**. Kies het abonnement met het project uit stap 1.

#### Persoonlijke Microsoft-accounts

Een persoonlijk Microsoft-account (zoals `@hotmail.com` of `@outlook.com`) met een Azure Free- of Pay-As-You-Go-abonnement kan deze notebooks gebruiken. Je **hoeft** geen werk- of schoolaccount of nieuwe tenant te hebben. Je abonnement is al gekoppeld aan een Microsoft Entra-tenant, vaak aangeduid als **Default Directory**. Je hebt nog steeds een beschikbare modelimplementatie en quotum nodig; voor modelaanroepen kunnen kosten in rekening worden gebracht.

Schakel in de Azure-portal over naar de directory met je abonnement en kopieer **Microsoft Entra ID → Overzicht → Tenant-ID**. Als in de CLI al het juiste abonnement is geselecteerd, geeft `az account show --query tenantId -o tsv` dezelfde ID. Vervang de tijdelijke aanduidingen hieronder (inclusief de punthaken):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Waarom `az login`?** Deze notebooks gebruiken `AzureCliCredential` zodat ze de CLI-identiteit gebruiken die je hebt gekozen, en niet een ander account dat in je editor is opgeslagen. Er is geen modelsleutel vereist. Normaal gesproken **hoef je** geen `--scope`mee te geven: de SDK vraagt een token aan voor de service. Als de CLI je expliciet vraagt om je opnieuw aan te melden voor de Foundry-doelgroep, gebruik dan `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behoud het `https://` voorvoegsel.

#### Geef de cursist toegang tot het project

Gebruik om deze notebooks uit te voeren met een bestaande implementatie de rol **Foundry User** (voorheen **Azure AI User**) voor het **Foundry-project**, of gelijkwaardige data-plane-machtigingen die van de bovenliggende resource zijn overgenomen. Deze rol biedt ondersteuning voor inferentie in projecten en het bouwen van agents. Toestemming om de Azure-resource te bekijken of te beheren geeft op zichzelf geen toegang tot de data-plane. Een project maken en een model implementeren in stap 1 zijn afzonderlijke beheertaken.

Controleer in het project onder **Toegangsbeheer (IAM)**, de toegang van de cursist voordat je een rol toevoegt. Vraag zo nodig iemand met machtiging om rollen op dat bereik toe te wijzen (bijvoorbeeld een **Owner** op dat niveau) om de volgende opdracht uit te voeren. Gebruik de **object-ID van de gebruiker in de tenant van het project**, niet het e-mailadres, de tenant-ID of de abonnements-ID. De cursist kan deze na het aanmelden ophalen met `az ad signed-in-user show --query id -o tsv`. Kopieer de volledige Azure- **resource-ID** (die eindigt op `/accounts/<account>/projects/<project>`) uit de projecteigenschappen in de portal; dit is **niet** het HTTPS-eindpunt.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dit is de stabiele rol-ID die wordt aanbevolen in [Microsoft Learn: op rollen gebaseerde toegangscontrole voor Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Het kan enkele minuten duren voordat een nieuwe toewijzing van kracht wordt.

### Stap 4: maak je `.env` bestand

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

| Variabele | Waar te vinden |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portal → je project → **Overzicht** pagina |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portal → **Bouwen** → **Modellen** → implementatienaam van het geïmplementeerde model |
| `AZURE_TENANT_ID` (optioneel) | Stel dit in op de tenant-ID uit stap 3 om tokenaanvragen aan de directory van het project te koppelen. Laat dit leeg om de actieve CLI-directory te gebruiken. |

Dat is alles voor de meeste lessen! De notebooks worden automatisch geverifieerd via je `az login` sessie.

### Stap 5: Python-afhankelijkheden installeren

```bash
pip install -r requirements.txt
```

Voer dit uit in de virtuele omgeving die je eerder hebt gemaakt en selecteer die omgeving vervolgens als Jupyter-kernel voor het notebook.

### Controleer je installatie

- [ ] Voer `az account show` uit in de omgeving van de kernel. Controleer `tenantId` en het abonnement `id` aan de hand van de directory en het abonnement die voor het Foundry-project in de Azure-portal worden weergegeven.
- [ ] Voer `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`uit. Een tijdstempel betekent dat Entra een Foundry-token heeft uitgegeven; met de query wordt voorkomen dat het token zelf wordt afgedrukt. Hiermee **worden** projectmachtigingen niet getest.
- [ ] Open de Foundry-resource en het project van dat abonnement. Vergelijk het **Overzicht → Projecteindpunt** met `AZURE_AI_PROJECT_ENDPOINT` in je `.env`, inclusief de account-hostnaam en `/api/projects/<project-name>`. Controleer de implementatienaam in hetzelfde project. Alleen aan de URL kun je het abonnement of de tenant niet herkennen.
- [ ] Voer na `az login`, `az account set` of een `.env` bewerking de Jupyter-kernel opnieuw uit en voer het notebook daarna vanaf de eerste cel uit. De voorafgaande controles controleren de configuratie en het ophalen van een token; de eerste agentuitvoering controleert de servicetoegang. Deel geen tokens of niet-geanonimiseerde accountgegevens wanneer je om hulp vraagt.

## Optionele installatie: Foundry IQ (Azure AI Search; lessen 5 en 16)

In lessen 5 en 16 wordt standaard een **kennisbank in het geheugen** gebruikt. Les 5 maakt nooit verbinding met een Search-service. Les 16 gebruikt alleen een bestaande index als **zowel** `AZURE_SEARCH_SERVICE_ENDPOINT` als `AZURE_SEARCH_API_KEY` zijn ingesteld. De index wordt alleen bevraagd; gebruik daarom een **querysleutel**, en geen beheerderssleutel. Zie de [vereisten voor les 16](../16-deploying-scalable-agents/README.md#prerequisites) voor de indexvelden.

De RBAC-stappen hieronder zijn bedoeld voor de afzonderlijke handleiding voor het maken van een index en voor je eigen code. Sla ze over voor de lesnotebooks; ze schakelen keyless Search in les 16 niet in.

1. **Schakel op je Search-service toegang op basis van rollen** in:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Wijs jezelf de vereiste rollen toe** (maken/indexen laden en query's uitvoeren):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Voeg het eindpunt toe** aan je `.env` bestand:

| Variabele | Waar te vinden |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portal → je **Azure AI Search** resource → **Overzicht** → URL |
| `AZURE_SEARCH_API_KEY` | Voor de optionele integratie met les 16: Azure-portal → je Search-service → **Instellingen** → **Sleutels** → **Querysleutels beheren** |

> **Waarom keyless?** Beheerderssleutels geven volledige schrijftoegang tot je Search-service en kunnen via `.env` bestanden uitlekken. Met RBAC wordt in plaats daarvan je `az login` identiteit gebruikt — hetzelfde keyless Entra ID-patroon dat de cursusnotebooks gebruiken (via `AzureCliCredential` / `DefaultAzureCredential`). Zie [Verbinding maken met Azure AI Search met behulp van rollen](https://learn.microsoft.com/azure/search/search-security-rbac).

Zie de [installatiehandleiding voor Azure AI Search](./AzureSearch.md) voor volledige voorbeelden voor het maken van indexen in Python en .NET.

## Aanvullende installatie voor notebooks die rechtstreeks Azure OpenAI aanroepen

De Azure OpenAI-variant in les 2 en het notebook met systeemberichten in les 6 roepen **Azure OpenAI** rechtstreeks aan in plaats van via een Foundry-project te werken. Stel de volgende variabelen alleen in voor voorbeelden die ze gebruiken; ze zijn niet vereist voor `*-python-agent-framework.ipynb`.

| Variabele | Waar u deze vindt |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → uw **Azure OpenAI** -resource → **Sleutels en eindpunt** → Eindpunt (bijv. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | De naam van uw geïmplementeerde model (bijv. `gpt-5-mini`) dat de Responses API ondersteunt |
| `AZURE_OPENAI_API_KEY` | Optioneel — alleen als u verificatie met een sleutel gebruikt in plaats van `az login` / Entra ID |

> De Responses API gebruikt het stabiele `/openai/v1/` eindpunt, dus er is geen `api-version` vereist. Meld u aan met `az login` om Entra ID-verificatie zonder sleutel te gebruiken.

## Alternatieve provider: MiniMax (Compatibel met OpenAI)

[MiniMax](https://platform.minimaxi.com/) biedt modellen met een grote contextlengte (tot 204K tokens) via een OpenAI-compatibele API. Omdat de `OpenAIChatClient` van het Microsoft Agent Framework werkt met elk OpenAI-compatibel eindpunt, kunt u MiniMax gebruiken als direct alternatief voor lessen die `OpenAIChatClient`.

Voeg deze variabelen toe aan uw `.env` bestand:

| Variabele | Waar u deze vindt |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax-platform](https://platform.minimaxi.com/) → API-sleutels |
| `MINIMAX_BASE_URL` | Gebruik de `https://api.minimax.io/v1` (standaardwaarde) |
| `MINIMAX_MODEL_ID` | Te gebruiken modelnaam (bijv. `MiniMax-M3`) |

**Voorbeeldmodellen**: `MiniMax-M3` (aanbevolen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (snellere reacties). Modelnamen en beschikbaarheid kunnen in de loop der tijd veranderen, en toegang tot een bepaald model kan afhankelijk zijn van uw account.

De codevoorbeelden die `OpenAIChatClient` (bijv. de hotelboekingsworkflow in les 14) gebruiken, detecteren automatisch uw MiniMax-configuratie en gebruiken deze wanneer `MINIMAX_API_KEY` is ingesteld.

## Alternatieve provider: Novita AI (Compatibel met OpenAI)

[Novita AI](https://novita.ai/llm-api) biedt een OpenAI-compatibele API voor open-source- en geavanceerde LLM's (DeepSeek, Llama, Qwen en meer). Omdat de `OpenAIChatClient` van het Microsoft Agent Framework werkt met elk OpenAI-compatibel eindpunt, kunt u Novita AI gebruiken als direct alternatief voor Azure OpenAI of OpenAI.

Voeg deze variabelen toe aan uw `.env` bestand:

| Variabele | Waar u deze vindt |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI-dashboard](https://novita.ai/settings/key-management) → API-sleutels |
| `NOVITA_BASE_URL` | Gebruik de `https://api.novita.ai/openai/v1` (standaardwaarde) |
| `NOVITA_MODEL_ID` | Te gebruiken modelnaam (bijv. `moonshotai/kimi-k3`) |

**Voorbeeldmodellen**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI host ook veel andere open-source-modelfamilies (Llama, Qwen, GLM en meer) — bekijk de [Novita AI-modelbibliotheek](https://novita.ai/llm-api) voor de actuele lijst met beschikbare modellen en hun model-ID's.

De huidige voorbeelden gebruiken de `NOVITA_*` -variabelen niet automatisch. Om Novita AI te gebruiken, geeft u deze waarden expliciet mee bij het aanmaken van `OpenAIChatClient` in het voorbeeld dat u uitvoert.

## Alternatieve provider: Foundry Local (Modellen lokaal uitvoeren)

[Foundry Local](https://foundrylocal.ai) is een lichtgewicht runtime die taalmodellen downloadt, beheert en beschikbaar maakt **volledig op uw eigen computer** via een OpenAI-compatibele API — zonder cloud.

Omdat de `OpenAIChatClient` van het Microsoft Agent Framework met elk OpenAI-compatibel eindpunt werkt, is Foundry Local een direct lokaal alternatief voor Azure OpenAI.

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

**3. De Python-SDK installeren** die wordt gebruikt om het model te laden en het lokale eindpunt te starten:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Het Microsoft Agent Framework verbinden met uw lokale model:**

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

> **Opmerking:** Foundry Local biedt een OpenAI-compatibel **Chat Completions-** eindpunt. Gebruik dit voor lokale ontwikkeling en offline scenario's. Voor de volledige functionaliteit van de **Responses API** (zoals (statusbehoudende gesprekken enz.)), gebruikt u Azure OpenAI of een Microsoft Foundry-project.

## Aanvullende configuratie voor les 8 (Workflow met Bing Grounding)

Het voorwaardelijke workflowvoorbeeld in les 8 gebruikt **Grounding met Bing Search**. Hiervoor is een afzonderlijke, betaalde Bing-resource nodig die is verbonden met uw Foundry-project, evenals een modelimplementatie die deze tool ondersteunt. Vraag een projectbeheerder om de resource in te richten en te verbinden; notebookgebruikers hebben alleen toestemming nodig om de bestaande projectverbinding te gebruiken. Zie [Grounding-agents met Bing Search-tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) voor de actuele configuratiestappen.

Stel deze variabele in `.env` als u van plan bent het voorbeeld uit te voeren:

| Variabele | Waar u deze vindt |
|----------|-----------------|
| `BING_CONNECTION_ID` | Open in uw Foundry-project **Verbindingen**, selecteer de Bing Search-verbinding en kopieer de volledige projectverbindings-ID. Zie de [configuratiehandleiding voor Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Probleemoplossing

### ‘Verificatie bij tenant mislukt’ of AADSTS-fouten

Controleer de map van het project en voer vervolgens `az login --tenant "<tenant-id>"` uit om de bijbehorende subscription opnieuw te selecteren. Als u `AZURE_TENANT_ID`hebt ingesteld, moet deze overeenkomen. Voltooi eventuele interactieve MFA- of toestemmingsprompt. Als de fout blijft bestaan, gebruik dan de specifieke AADSTS-code om de oorzaak vast te stellen; een nieuwe map maken geeft geen toegang tot het bestaande project.

### 401- of 403-fout: PermissionDenied

Een **401** betekent meestal dat de service het token niet heeft geaccepteerd: controleer de aanmelding, tenant, projecteindpunt en token-doelgroep in [Uw configuratie controleren](#verify-your-setup). Een **403** na een geslaagde tokenverwerving betekent meestal dat de aangemelde principal niet beschikt over de rol **Foundry User** voor dat project. Controleer de effectieve toewijzing, het bereik en de verwerkingstijd voordat u het opnieuw probeert. Een geslaagde rechtstreekse Azure OpenAI-modelaanroep bewijst niet dat u toegang hebt tot Foundry Agent Service.

### De terminal werkt, maar het notebook niet

Gebruik in VS Code **Kernel selecteren** om de Python-omgeving te kiezen waarin u `requirements.txt`hebt geïnstalleerd. Controleer `import sys; print(sys.executable)` in het notebook als u twijfelt. Een lokale terminal, externe kernel en Codespace kunnen elk verschillende CLI-sessies hebben. Meld u aan op de locatie waar de kernel wordt uitgevoerd, controleer of verouderde shellvariabelen `.env`overschrijven en start de kernel opnieuw voordat u vanaf de eerste cel opnieuw uitvoert. Het Azure-account in VS Code kan verschillen van `az account show`; deze notebooks gebruiken bewust die laatste.

Als een ander voorbeeld `DefaultAzureCredential`, [de bijbehorende referentieketen](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) gebruikt, kan deze vóór de CLI een service-principal, beheerde identiteit of in VS Code opgeslagen identiteit selecteren die via de omgeving is geconfigureerd. Controleer welke identiteit de projectrol heeft. Gebruik voor een lokale oefening op basis van de CLI `AzureCliCredential` in plaats van machtigingen toe te wijzen aan een onbedoelde identiteit.

### Het aanmeldvenster werkt niet op Windows of kan niet op afstand worden geopend

Probeer bij een Windows Web Account Manager- ((WAM)-) fout aanmelden via de browser: voer `az config set core.enable_broker_on_windows=false`uit en vervolgens `az login --tenant "<tenant-id>"`. Zet de optie terug op `true` om WAM weer in te schakelen. Voer voor Codespaces, SSH of een andere omgeving zonder browser `az login --tenant "<tenant-id>" --use-device-code` **uit in de externe terminal** en volg de instructies. Zie [interactief aanmelden via Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fouten bij SSL-certificaatverificatie op macOS

Als u macOS gebruikt en een fout zoals deze tegenkomt:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dit is een bekend probleem met Python op macOS, waarbij de SSL-certificaten van het systeem niet automatisch worden vertrouwd. Probeer de volgende oplossingen in deze volgorde:

**Optie 1: Voer het script Install Certificates van Python uit (aanbevolen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Optie 2: Installeer en gebruik `truststore`**

```bash
pip install truststore
```

Voeg vervolgens het volgende bovenaan uw notebook of script toe voordat u netwerkverzoeken uitvoert:

```python
import truststore
truststore.inject_into_ssl()
```

## Komt u er niet uit?

Als u problemen ondervindt bij het uitvoeren van deze configuratie, kom dan langs op onze <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> of <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">maak een issue aan</a>.

## Volgende les

U kunt nu de code voor deze cursus uitvoeren. Veel plezier met meer leren over de wereld van AI-agents! 

[Inleiding tot AI-agents en toepassingsvoorbeelden](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->