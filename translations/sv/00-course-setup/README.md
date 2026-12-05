# Kursinställning

## Introduktion

Denna lektion kommer att täcka hur du kör kodexemplen för denna kurs.

## Gå med andra elever och få hjälp

Innan du börjar klona ditt repo, gå med i [AI Agents For Beginners Discord-kanal](https://aka.ms/ai-agents/discord) för att få hjälp med installation, frågor om kursen eller för att connecta med andra elever.

## Klona eller Forka detta Repo

För att börja, klona eller forka GitHub-repositoryt. Detta gör en egen version av kursmaterialet så att du kan köra, testa och justera koden!

Detta kan göras genom att klicka på länken för att <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forka repot</a>

Du bör nu ha din egen forkade version av denna kurs på följande länk:

![Forked Repo](../../../translated_images/sv/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (rekommenderas för workshop / Codespaces)

  >Det fullständiga repositoryt kan vara stort (~3 GB) när du laddar ner full historik och alla filer. Om du bara deltar i workshopen eller bara behöver några lektionsmappar, laddar en shallow clone (eller ett sparsam klon) ner mycket mindre.

#### Snabb shallow clone — minimal historik, alla filer

Ersätt `<your-username>` i kommandona nedan med din fork URL (eller upstream URL om du föredrar).

För att klona endast den senaste commit historiken (liten nedladdning):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

För att klona en specifik gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partiell (sparsam) klon — minimala blobs + endast valda mappar

Detta använder partiell klon och sparse-checkout (kräver Git 2.25+ och rekommenderas med modern Git med stöd för partiell klon):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå in i repots mapp:

```bash
cd ai-agents-for-beginners
```

Ange sedan vilka mappar du vill ha (exemplet nedan visar två mappar):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Efter kloning och verifiering av filerna, om du endast behöver filer och vill frigöra utrymme (ingen git-historik), ta bort då repots metadata (💀irreversibelt — du kommer att förlora all Git-funktionalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Använda GitHub Codespaces (rekommenderas för att undvika stora lokala nedladdningar)

- Skapa ett nytt Codespace för detta repo via [GitHub UI](https://github.com/codespaces).  

- I terminalen för det nyskapade codespacet, kör något av shallow/sparse clone kommandona ovan för att bara ta in de lektionsmappar du behöver in i Codespace arbetsytan.
- Valfritt: efter kloning inuti Codespaces, ta bort .git för att frigöra extra utrymme (se borttagningskommandon ovan).
- Observera: Om du föredrar att öppna repot direkt i Codespaces (utan extra kloning) ska du vara medveten om att Codespaces skapar devcontainer-miljön och kan ändå provisionera mer än du behöver.

#### Tips

- Byt alltid ut klon-URL med din fork om du vill redigera/committa.
- Om du senare behöver mer historik eller fler filer kan du hämta dem eller justera sparse-checkout för att inkludera fler mappar.

## Köra koden

Denna kurs erbjuder en serie Jupyter Notebooks som du kan köra för att få praktisk erfarenhet av att bygga AI-agenter.

Kodexemplen använder **Microsoft Agent Framework (MAF)** med `FoundryChatClient`, som kopplar upp sig mot **Microsoft Foundry Agent Service V2** (Responses API) via **Microsoft Foundry**.

Alla Python-notebooks är märkta `*-python-agent-framework.ipynb`.

## Krav

- Python 3.12+
  - **NOTERA**: Om du inte har Python3.12 installerat, se till att installera det. Skapa sedan ditt venv med python3.12 för att säkerställa att rätt versioner installeras från requirements.txt-filen.
  
    >Exempel

    Skapa Python venv-mapp:

    ```bash
    python -m venv venv
    ```

    Aktivera sedan venv-miljön för:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: För exempel-koder som använder .NET, se till att installera [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller senare. Kontrollera sedan din installerade .NET SDK-version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Krävs för autentisering. Installera från [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-prenumeration** — För åtkomst till Microsoft Foundry och Microsoft Foundry Agent Service.
- **Microsoft Foundry-projekt** — Ett projekt med en distribuerad modell (t.ex. `gpt-5-mini`). Se [Steg 1](#step-1-create-a-microsoft-foundry-project) nedan.

Vi har inkluderat en `requirements.txt`-fil i roten av detta repository som innehåller alla nödvändiga Python-paket för att köra kodexemplen.

Du kan installera dem genom att köra följande kommando i din terminal i repositoryts rot:

```bash
pip install -r requirements.txt
```

Vi rekommenderar att du skapar en Python virtuell miljö för att undvika eventuella konflikter och problem.

## Ställa in VSCode

Se till att du använder rätt version av Python i VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Ställ in Microsoft Foundry och Microsoft Foundry Agent Service

### Steg 1: Skapa ett Microsoft Foundry-projekt

Du behöver ett Microsoft Foundry **projekt** med en distribuerad modell för att köra notebooks. Skapa projektet direkt i den nuvarande Microsoft Foundry-upplevelsen; ett nav krävs inte.

1. Gå till [ai.azure.com](https://ai.azure.com) och logga in med ditt Azure-konto.
2. Välj **Skapa projekt** och följ instruktionerna för att skapa ditt projekt.
3. I projektet, distribuera en modell (t.ex. `gpt-5-mini`) från **Modeller + Endpoints** → **Distribuera modell**.

### Steg 2: Hämta ditt projekt endpunkt och modell-distributionsnamn

Från ditt projekt i Microsoft Foundry-portalen:

- **Projektavslutspunkt** — Gå till **Översikts**-sidan och kopiera endpoint-URL.

![Project Connection String](../../../translated_images/sv/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modell-distributionsnamn** — Gå till **Modeller + Endpoints**, välj din distribuerade modell och notera **Distributionsnamn** (t.ex. `gpt-5-mini`).

### Steg 3: Logga in till Azure med `az login`

De flesta notebooks autentiserar via din **Azure CLI-inloggning** — med `AzureCliCredential` eller `DefaultAzureCredential` (båda plockar upp din `az login` session) från `azure-identity`-paketet — så de kräver inga API-nycklar. Några lektioner och valfria integrationer använder API-nycklar; kolla varje lektions förutsättningar för eventuella ytterligare miljövariabler. Detta kräver att du är inloggad via Azure CLI.

1. **Installera Azure CLI** om du inte redan gjort det: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Logga in** genom att köra:

    ```bash
    az login
    ```

    Eller om du är i en fjärr-/Codespace-miljö utan webbläsare:

    ```bash
    az login --use-device-code
    ```

3. **Välj din prenumeration** om du uppmanas — välj den som innehåller ditt Foundry-projekt.

4. **Verifiera** att du är inloggad:

    ```bash
    az account show
    ```

> **Varför `az login`?** Notebooks autentiserar via `AzureCliCredential` (eller `DefaultAzureCredential`, som också plockar upp din Azure CLI-inloggning) från `azure-identity`-paketet. Detta innebär att din Azure CLI-session tillhandahåller autentiseringsuppgifter — inga API-nycklar eller hemligheter i din `.env`-fil. Detta är en [säkerhetsbästa praxis](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Steg 4: Skapa din `.env`-fil

Kopiera exempel-filen:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Öppna `.env` och fyll i dessa två värden:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → ditt projekt → **Översikts**-sidan |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Modeller + Endpoints** → ditt distribuerade modells namn |

Det är allt för de flesta lektioner! Notebooks kommer att autentisera automatiskt via din `az login`-session.

### Steg 5: Installera Python-beroenden

```bash
pip install -r requirements.txt
```

Vi rekommenderar att köra detta inuti den virtuella miljö du skapade tidigare.

## Valfri installation: Azure AI Search (Lektion 5 och 16)

Lektion 5 (Agentic RAG) och Lektion 16 notebooks körs direkt med en **minnesbaserad kunskapsbas** — inga extra Azure-resurser behövs. Om du vill backa dem med en riktig **Azure AI Search**-index, notera att **Lektion 16 notebook just nu använder nyckelbaserad autentisering**: den växlar från minnesbaserad sökning till Azure AI Search endast när **både** `AZURE_SEARCH_SERVICE_ENDPOINT` **och** `AZURE_SEARCH_API_KEY` är inställda, annars stannar den kvar på minnesbaserad sökning — så för att köra den mot ett riktigt index måste du sätta admin-nyckeln också. Nyckellös autentisering med Microsoft Entra ID (RBAC) är rekommenderad för din egen produktionskod, i linje med `az login`-flödet som används överallt annars i denna kurs.

RBAC-stegen nedan gäller installationsguideexemplen och din egen kod. De aktiverar inte nyckellös autentisering i Lektion 16 notebook; Lektion 16 kräver fortfarande både endpoint och admin-nyckel för att använda Azure AI Search.

1. **Aktivera rollbaserad åtkomst** på din söktjänst:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tilldela dig själv nödvändiga roller** (skapa/ladda index och fråga):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lägg till endpoint** i din `.env`-fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → din **Azure AI Search**-resurs → **Översikt** → URL |
| `AZURE_SEARCH_API_KEY` | Krävs (med endpoint) för att aktivera Azure AI Search i Lektion 16 notebook, som använder nyckelbaserad autentisering. Azure-portalen → **Inställningar** → **Nycklar** → primär admin-nyckel |

> **Varför nyckellöst?** Admin-nycklar ger fullständig skrivåtkomst till din söktjänst och kan läcka via `.env`-filer. Med RBAC används istället din `az login`-identitet — samma nyckellösa Entra ID-mönster som kursens notebooks använder (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Anslut till Azure AI Search med roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [Azure AI Search installationsguide](./AzureSearch.md) för fullständiga index-skapande exempel i Python och .NET.

## Ytterligare installation för Lektioner som anropar Azure OpenAI direkt (Lektion 6 och 8)

Vissa notebooks i lektion 6 och 8 anropar **Azure OpenAI** direkt (med **Responses API**) istället för att gå via ett Microsoft Foundry-projekt. Dessa exempel använde tidigare GitHub-modeller, som är föråldrade och inte stöder Responses API. Lägg till dessa variabler i din `.env`-fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI**-resurs → **Nycklar och Endpunkt** → Endpoint (t.ex. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Namnet på din distribuerade modell (t.ex. `gpt-5-mini`) som stöder Responses API |
| `AZURE_OPENAI_API_KEY` | Valfritt — endast om du använder nyckelbaserad autentisering istället för `az login` / Entra ID |

> Responses API använder den stabila `/openai/v1/` endpoint, så ingen `api-version` krävs. Logga in med `az login` för att använda nyckellös Entra ID-autentisering.

## Alternativ leverantör: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) erbjuder stora-kontekstmodeller (upp till 204K tokens) via ett OpenAI-kompatibelt API. Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med vilken OpenAI-kompatibel endpoint som helst, kan du använda MiniMax som ett plug-and-play-alternativ för lektioner som använder `OpenAIChatClient`.

Lägg till dessa variabler i din `.env`-fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Plattform](https://platform.minimaxi.com/) → API-nycklar |
| `MINIMAX_BASE_URL` | Använd `https://api.minimax.io/v1` (standardvärde) |
| `MINIMAX_MODEL_ID` | Modellnamn att använda (t.ex. `MiniMax-M3`) |

**Exempelmodeller**: `MiniMax-M3` (rekommenderad), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (snabbare svar). Modellnamn och tillgänglighet kan ändras över tid, och åtkomst till en viss modell kan bero på ditt konto.

Kodexemplen som använder `OpenAIChatClient` (t.ex. Lektion 14 hotelbokningsflöde) kommer automatiskt att upptäcka och använda din MiniMax-konfiguration när `MINIMAX_API_KEY` är angivet.

## Alternativ leverantör: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tillhandahåller ett OpenAI-kompatibelt API för open-source och frontlinje-LLM:er (DeepSeek, Llama, Qwen och fler). Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med vilken OpenAI-kompatibel slutpunkt som helst, kan du använda Novita AI som ett drop-in-alternativ till Azure OpenAI eller OpenAI.

Lägg till dessa variabler i din `.env` fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API-nycklar |
| `NOVITA_BASE_URL` | Använd `https://api.novita.ai/openai/v1` (standardvärde) |
| `NOVITA_MODEL_ID` | Modellnamn att använda (t.ex. `moonshotai/kimi-k3`) |

**Exempelmodeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI hostar också många andra open-source modellsfamiljer (Llama, Qwen, GLM och fler) — kolla [Novita AI modellbibliotek](https://novita.ai/llm-api) för den aktuella listan över tillgängliga modeller och deras modell-ID:n.

De nuvarande exemplen använder inte automatiskt `NOVITA_*` variabler. För att använda Novita AI, skicka dessa värden uttryckligen när du konstruerar `OpenAIChatClient` i exemplet du kör.

## Alternativ leverantör: Foundry Local (Kör modeller lokalt)

[Foundry Local](https://foundrylocal.ai) är en lättviktig runtime som laddar ner, hanterar och serverar språkliga modeller **helt på din egen maskin** genom ett OpenAI-kompatibelt API — ingen molntjänst krävs.

Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med vilken OpenAI-kompatibel slutpunkt som helst, är Foundry Local ett lokalt drop-in-alternativ till Azure OpenAI.

**1. Installera Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Ladda ner och kör en modell** (detta startar även den lokala tjänsten):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installera Python SDK som används för att ladda modellen och starta den lokala slutpunkten:**

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Rikt Microsoft Agent Framework mot din lokala modell:**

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

> **Notera:** Foundry Local exponerar en OpenAI-kompatibel **Chat Completions** slutpunkt. Använd den för lokal utveckling och offline-scenarier. För hela **Responses API** funktionaliteten (tillståndsbaserade konversationer, etc.), använd Azure OpenAI eller ett Microsoft Foundry-projekt.

## Ytterligare inställningar för Lektion 8 (Bing Grounding Workflow)

Det villkorliga arbetsflödesanteckningsboken i lektion 8 använder **Bing grounding** via Microsoft Foundry. Om du planerar att köra det exemplet, lägg till denna variabel i din `.env` fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry-portal → ditt projekt → **Management** → **Connected resources** → din Bing-anslutning → kopiera anslutnings-ID |

## Felsökning

### SSL-certifikatverifieringsfel på macOS

Om du använder macOS och får ett felmeddelande som:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Detta är ett känt problem med Python på macOS där systemets SSL-certifikat inte automatiskt accepteras. Prova följande lösningar i ordning:

**Alternativ 1: Kör Pythons Install Certificates-script (rekommenderat)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Alternativ 2: Använd `connection_verify=False` i din anteckningsbok (endast för GitHub Models-anteckningsböcker)**

I Lektion 6-anteckningsboken (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) finns en utkommenterad lösning redan inkluderad. Avkommentera `connection_verify=False` om du stöter på certifikatfel:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Varning:** Att inaktivera SSL-verifiering (`connection_verify=False`) minskar säkerheten genom att hoppa över certifikatvalidering. Använd detta endast som en temporär lösning i utvecklingsmiljöer. Aldrig i produktion.

**Alternativ 3: Installera och använd `truststore`**

```bash
pip install truststore
```

Lägg sedan till följande högst upp i din anteckningsbok eller skript innan några nätverksanrop görs:

```python
import truststore
truststore.inject_into_ssl()
```

## Fast någonstans?

Om du har några problem med att köra denna uppsättning, hoppa in i vår <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">skapa en issue</a>.

## Nästa lektion

Du är nu redo att köra koden för denna kurs. Lycka till med att lära dig mer om världen av AI-agenter!

[Introduktion till AI-agenter och användningsfall för agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->