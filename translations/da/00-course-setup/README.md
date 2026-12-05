# Kursusopsætning

## Introduktion

Denne lektion vil dække, hvordan du kører kodeeksemplerne i dette kursus.

## Deltag i andre lærende og få hjælp

Før du begynder at klone dit repo, kan du tilslutte dig [AI Agents For Beginners Discord-kanalen](https://aka.ms/ai-agents/discord) for at få hjælp til opsætning, stille spørgsmål om kurset eller for at forbinde med andre lærende.

## Klon eller Fork dette Repo

For at begynde, bedes du klone eller forke GitHub-repositoriet. Dette laver din egen version af kursusmaterialet, så du kan køre, teste og tilpasse koden!

Dette kan gøres ved at klikke på linket til <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">at forke repoen</a>

Du skulle nu have din egen forkede version af dette kursus på følgende link:

![Forked Repo](../../../translated_images/da/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (anbefalet til workshop / Codespaces)

  >Det fulde repository kan være stort (~3 GB) når du downloader hele historien og alle filer. Hvis du kun deltager i workshoppen eller kun behøver nogle få lektionmapper, downloader en shallow clone (eller en sparse clone) meget mindre.

#### Hurtig shallow clone — minimal historik, alle filer

Erstat `<your-username>` i kommandoerne nedenfor med din fork-URL (eller upstream URL, hvis du foretrækker det).

For kun at klone den seneste commit-historik (lille download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

For at klone en specifik gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delvis (sparse) clone — minimale blobs + kun udvalgte mapper

Dette bruger partial clone og sparse-checkout (kræver Git 2.25+ og anbefalet moderne Git med partial clone support):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå ind i repo-mappen:

```bash
cd ai-agents-for-beginners
```

Angiv så hvilke mapper du ønsker (eksemplet nedenfor viser to mapper):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Efter kloning og verifikation af filerne, hvis du kun behøver filerne og vil frigøre plads (ingen git-historik), så slet repository metadata (💀irreversibelt — du mister al Git-funktionalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Brug af GitHub Codespaces (anbefalet for at undgå lokale store downloads)

- Opret et nyt Codespace for dette repo via [GitHub UI](https://github.com/codespaces).  

- I terminalen i det nyskabte Codespace, kør en af de ovenstående shallow/sparse clone kommandoer for kun at bringe de lektionmapper, du har brug for, ind i Codespace arbejdsmiljøet.
- Valgfrit: efter kloning inden for Codespaces, fjern .git for at genvinde ekstra plads (se fjernelseskommandoerne ovenfor).
- Bemærk: Hvis du foretrækker at åbne repoen direkte i Codespaces (uden ekstra kloning), vær opmærksom på at Codespaces vil konstruere devcontainer miljøet og kan stadig provisionere mere end du har behov for.

#### Tips

- Udskift altid clone URL med din fork, hvis du ønsker at redigere/committe.
- Hvis du senere har brug for mere historik eller filer, kan du hente dem eller justere sparse-checkout til at inkludere yderligere mapper.

## Køre koden

Dette kursus tilbyder en serie Jupyter Notebooks, som du kan køre for at få praktisk erfaring med at bygge AI-agenter.

Kodeeksemplerne bruger **Microsoft Agent Framework (MAF)** med `FoundryChatClient`, som forbinder til **Microsoft Foundry Agent Service V2** (Responses API) gennem **Microsoft Foundry**.

Alle Python-notebooks er mærket `*-python-agent-framework.ipynb`.

## Krav

- Python 3.12+
  - **BEMÆRK**: Hvis du ikke har Python3.12 installeret, sørg for at installere det. Opret derefter dit venv med python3.12 for at sikre de korrekte versioner installeres fra requirements.txt filen.
  
    >Eksempel

    Opret Python venv-mappe:

    ```bash
    python -m venv venv
    ```

    Aktiver derefter venv-miljøet for:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: For eksempel-koder der bruger .NET, sørg for at installere [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere. Tjek derefter din installerede .NET SDK version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Påkrævet for autentificering. Installer fra [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — For adgang til Microsoft Foundry og Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — Et projekt med en deployeret model (fx `gpt-5-mini`). Se [Trin 1](#step-1-create-a-microsoft-foundry-project) nedenfor.

Vi har inkluderet en `requirements.txt` fil i roden af dette repository, som indeholder alle krævede Python-pakker til kørsel af kodeeksemplerne.

Du kan installere dem ved at køre følgende kommando i din terminal i roden af repositoryet:

```bash
pip install -r requirements.txt
```

Vi anbefaler at oprette et Python virtuelt miljø for at undgå konflikter og problemer.

## Opsæt VSCode

Sørg for at du bruger den rigtige version af Python i VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Opsæt Microsoft Foundry og Microsoft Foundry Agent Service

### Trin 1: Opret et Microsoft Foundry Projekt

Du skal bruge et Microsoft Foundry **projekt** med en deployeret model for at køre notebooks. Opret projektet direkte i den nuværende Microsoft Foundry oplevelse; et hub er ikke nødvendigt.

1. Gå til [ai.azure.com](https://ai.azure.com) og log ind med din Azure-konto.
2. Vælg **Create project** og følg instruktionerne for at oprette dit projekt.
3. I projektet deployer du en model (fx `gpt-5-mini`) fra **Models + Endpoints** → **Deploy model**.

### Trin 2: Hent din projekts endepunkt og model deployment navn

Fra dit projekt i Microsoft Foundry portalen:

- **Project Endpoint** — Gå til siden **Overview** og kopier endpoint URL.

![Project Connection String](../../../translated_images/da/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Gå til **Models + Endpoints**, vælg din deployerede model, og notér **Deployment name** (fx `gpt-5-mini`).

### Trin 3: Log ind i Azure med `az login`

De fleste notebooks autentificerer via din **Azure CLI log-ind** — ved brug af `AzureCliCredential` eller `DefaultAzureCredential` (begge bruger din `az login` session) fra `azure-identity` pakken — så de kræver ikke API-nøgler. Nogle få lektioner og valgfrie integrationer bruger API-nøgler; tjek hver lektion for forudsætninger for eventuelle ekstra miljøvariabler. Dette kræver, at du er logget ind via Azure CLI.

1. **Installer Azure CLI** hvis du ikke allerede har det: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Log ind** ved at køre:

    ```bash
    az login
    ```

    Eller hvis du er i et remote/Codespace miljø uden browser:

    ```bash
    az login --use-device-code
    ```

3. **Vælg dit abonnement** hvis du bliver bedt om det — vælg det der indeholder dit Foundry projekt.

4. **Bekræft** at du er logget ind:

    ```bash
    az account show
    ```

> **Hvorfor `az login`?** Notebooks autentificerer ved hjælp af `AzureCliCredential` (eller `DefaultAzureCredential` som også bruger din Azure CLI log-ind) fra `azure-identity` pakken. Det betyder, at din Azure CLI session leverer legitimationsoplysningerne — ingen API-nøgler eller hemmeligheder i din `.env` fil. Dette er en [sikkerhedspraksis](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Trin 4: Opret din `.env` fil

Kopiér eksempel-filen:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Åbn `.env` og udfyld disse to værdier:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Hvor findes den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → dit projekt → **Overview** side |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Models + Endpoints** → navnet på din deployerede model |

Det er det for de fleste lektioner! Notebooks vil autentificere automatisk gennem din `az login` session.

### Trin 5: Installer Python-afhængigheder

```bash
pip install -r requirements.txt
```

Vi anbefaler at køre dette inde i det virtuelle miljø, du oprettede tidligere.

## Valgfri opsætning: Azure AI Search (Lektion 5 og 16)

Lektion 5 (Agentic RAG) og Lektion 16 notebooks kører direkte med en **in-memory knowledge base** — ingen ekstra Azure-ressourcer nødvendige. Hvis du vil understøtte dem med en rigtig **Azure AI Search** indeks, bemærk at **Lektion 16-notebooken bruger i øjeblikket key-baseret autentificering**: den skifter fra in-memory search til Azure AI Search kun når **både** `AZURE_SEARCH_SERVICE_ENDPOINT` **og** `AZURE_SEARCH_API_KEY` er sat, og ellers forbliver ved in-memory søgning — så for at køre den mod et rigtigt indeks skal du også sætte admin-nøglen. Keyless autentificering med Microsoft Entra ID (RBAC) er den anbefalede metode til din egen produktionskode i overensstemmelse med `az login` flowet brugt i resten af kurset.

RBAC-trinene nedenfor gælder for opsætningsguide-eksemplerne og din egen kode. De aktiverer ikke keyless autentificering i Lektion 16-notebooken; Lektion 16 kræver stadig både endpoint og admin-nøgle for at bruge Azure AI Search.

1. **Aktivér rollebaseret adgang** på din søgetjeneste:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tildel dig selv de nødvendige roller** (opret/indlæs indeks og søg):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Tilføj endpoint** til din `.env` fil:

| Variabel | Hvor findes den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → din **Azure AI Search** ressource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Krævet (sammen med endpoint) for at aktivere Azure AI Search i Lektion 16-notebook, som bruger nøglebaseret autentificering. Azure portal → **Settings** → **Keys** → primær admin-nøgle |

> **Hvorfor keyless?** Admin-nøgler giver fuld skriveadgang til din søgetjeneste og kan lække via `.env` filer. Med RBAC bruges i stedet din `az login` identitet — samme keyless Entra ID mønster som kursusnotebooks bruger (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [Azure AI Search opsætningsguide](./AzureSearch.md) for fulde indeksoprettelses-eksempler i Python og .NET.

## Yderligere opsætning for lektioner der kalder Azure OpenAI direkte (Lektion 6 og 8)

Nogle notebooks i lektion 6 og 8 kalder **Azure OpenAI** direkte (bruges **Responses API**) i stedet for at gå igennem et Microsoft Foundry projekt. Disse eksempler brugte tidligere GitHub Models, som er udfaset og ikke understøtter Responses API. Tilføj disse variabler i din `.env` fil:

| Variabel | Hvor findes den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → din **Azure OpenAI** ressource → **Keys and Endpoint** → Endpoint (fx `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Navnet på din deployerede model (fx `gpt-5-mini`) som understøtter Responses API |
| `AZURE_OPENAI_API_KEY` | Valgfri — kun hvis du bruger nøglebaseret autentificering i stedet for `az login` / Entra ID |

> Responses API bruger det stabile `/openai/v1/` endpoint, så ingen `api-version` er nødvendig. Log ind med `az login` for at bruge keyless Entra ID autentificering.

## Alternativ leverandør: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) leverer store-kontekst modeller (op til 204K tokens) gennem en OpenAI-kompatibel API. Fordi Microsoft Agent Frameworks `OpenAIChatClient` fungerer med enhver OpenAI-kompatibel endpoint, kan du bruge MiniMax som er plug-and-play alternativ for lektioner der bruger `OpenAIChatClient`.

Tilføj disse variabler til din `.env` fil:

| Variabel | Hvor findes den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Brug `https://api.minimax.io/v1` (standardværdi) |
| `MINIMAX_MODEL_ID` | Modelnavn der skal bruges (fx `MiniMax-M3`) |

**Eksempelmodeller**: `MiniMax-M3` (anbefalet), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (hurtigere svar). Modelnavne og tilgængelighed kan ændre sig over tid, og adgangen til en given model kan afhænge af din konto.

Kodeeksemplerne der bruger `OpenAIChatClient` (fx Lektion 14 hotelbooking workflow) vil automatisk detektere og bruge din MiniMax konfiguration, når `MINIMAX_API_KEY` er sat.

## Alternativ leverandør: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tilbyder en OpenAI-kompatibel API til open source og grænseflade-LLM'er (DeepSeek, Llama, Qwen og flere). Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med enhver OpenAI-kompatibel endpoint, kan du bruge Novita AI som et plug-and-play-alternativ til Azure OpenAI eller OpenAI.

Tilføj disse variabler til din `.env`-fil:

| Variabel | Hvor du finder den |
|----------|-------------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API-nøgler |
| `NOVITA_BASE_URL` | Brug `https://api.novita.ai/openai/v1` (standardværdi) |
| `NOVITA_MODEL_ID` | Modelnavn, der skal bruges (f.eks. `moonshotai/kimi-k3`) |

**Eksempelm™odeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI huser også mange andre open source-modelfamilier (Llama, Qwen, GLM og flere) — se [Novita AI modelbiblioteket](https://novita.ai/llm-api) for den aktuelle liste over tilgængelige modeller og deres model-ID'er.

De nuværende eksempler bruger ikke automatisk `NOVITA_*`-variabler. For at bruge Novita AI, giv disse værdier eksplicit, når du opretter `OpenAIChatClient` i den prøve, du kører.

## Alternativ udbyder: Foundry Local (Kør modeller på enheden)

[Foundry Local](https://foundrylocal.ai) er en let runtime, der downloader, administrerer og servicerer sprogmodeller **helt på din egen maskine** via en OpenAI-kompatibel API — ingen sky nødvendig.

Fordi Microsoft Agent Frameworks `OpenAIChatClient` fungerer med enhver OpenAI-kompatibel endpoint, er Foundry Local et plug-and-play lokalt alternativ til Azure OpenAI.

**1. Installer Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download og kør en model** (dette starter også den lokale service):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installer Python SDK'en** brugt til at indlæse modellen og starte den lokale endpoint:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Peg Microsoft Agent Framework mod din lokale model:**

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

> **Bemærk:** Foundry Local eksponerer en OpenAI-kompatibel **Chat Completions**-endpoint. Brug den til lokal udvikling og offline-scenarier. For det fulde **Responses API** funktionssæt (tilstandsholdte samtaler osv.), brug Azure OpenAI eller et Microsoft Foundry-projekt.

## Yderligere opsætning for lektion 8 (Bing Grounding Workflow)

Den betingede workflow-notebook i lektion 8 bruger **Bing grounding** via Microsoft Foundry. Hvis du planlægger at køre det eksempel, tilføj denne variabel til din `.env`-fil:

| Variabel | Hvor du finder den |
|----------|-------------------|
| `BING_CONNECTION_ID` | Microsoft Foundry-portal → dit projekt → **Management** → **Connected resources** → din Bing-forbindelse → kopier forbindelses-ID |

## Fejlfinding

### SSL-certifikatvalideringsfejl på macOS

Hvis du bruger macOS og støder på en fejl som:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dette er et kendt problem med Python på macOS, hvor systemets SSL-certifikater ikke automatisk bliver tillid til. Prøv følgende løsninger i rækkefølge:

**Mulighed 1: Kør Pythons Install Certificates-script (anbefalet)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Mulighed 2: Brug `connection_verify=False` i din notebook (kun for GitHub Models-notebooks)**

I Lesson 6-notebooken (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) er en kommenteret løsning allerede inkluderet. Fjern kommenteringen af `connection_verify=False`, når du rammer certifikatfejl:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Advarsel:** Deaktivering af SSL-verifikation (`connection_verify=False`) reducerer sikkerheden ved at springe certifikatvalidering over. Brug dette kun som en midlertidig løsning i udviklingsmiljøer. Brug det aldrig i produktion.

**Mulighed 3: Installer og brug `truststore`**

```bash
pip install truststore
```

Tilføj derefter følgende øverst i din notebook eller script, før du foretager netværksopkald:

```python
import truststore
truststore.inject_into_ssl()
```

## Sidder du fast et sted?

Hvis du har problemer med at køre denne opsætning, så hop ind i vores <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">opret en sag</a>.

## Næste lektion

Du er nu klar til at køre koden til dette kursus. God fornøjelse med at lære mere om AI-agenternes verden!

[Introduktion til AI-agenter og agentanvendelsestilfælde](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->