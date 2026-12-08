# Kursförberedelser

## Introduktion

Den här lektionen handlar om hur du kör kodexemplen i kursen.

## Träffa andra kursdeltagare och få hjälp

Innan du börjar klona ditt repo, gå med i [Discord-kanalen AI Agents For Beginners](https://aka.ms/ai-agents/discord) för att få hjälp med installationen, ställa frågor om kursen eller komma i kontakt med andra kursdeltagare.

## Klona eller forka detta repo

Börja med att klona eller forka GitHub-repot. Då får du en egen version av kursmaterialet så att du kan köra, testa och anpassa koden!

Du kan göra detta genom att klicka på länken för att <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forka repot</a>

Du bör nu ha en egen forkad version av kursen på följande länk:

![Forkat repo](../../../translated_images/sv/forked-repo.33f27ca1901baa6a.webp)

### Grund klon (rekommenderas för workshop / Codespaces)

  >Hela repot kan vara stort (~3 GB) när du laddar ner hela historiken och alla filer. Om du bara deltar i workshopen eller bara behöver några lektionsmappar laddar en grund klon (eller en gles klon) ner betydligt mindre.

#### Snabb grund klon – minimal historik, alla filer

Ersätt `<your-username>` i kommandona nedan med URL:en till din fork (eller URL:en till uppströmsrepot om du föredrar det).

För att klona enbart den senaste committen (liten nedladdning):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

För att klona en specifik gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partiell (gles) klon – minimalt antal blobbar och endast utvalda mappar

Detta använder partiell kloning och sparse-checkout (kräver Git 2.25+ och en modern version av Git med stöd för partiell kloning rekommenderas):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå till repots mapp:

```bash
cd ai-agents-for-beginners
```

Ange sedan vilka mappar du vill ha (exemplet nedan visar två mappar):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Om du bara behöver filerna och vill frigöra utrymme efter att ha klonat och verifierat dem (ingen Git-historik), radera repots metadata (💀oåterkalleligt – du förlorar all Git-funktionalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Använda GitHub Codespaces (rekommenderas för att undvika stora lokala nedladdningar)

- Skapa en ny Codespace för detta repo via [GitHub-gränssnittet](https://github.com/codespaces).  

- Kör ett av kommandona för grund/gles kloning ovan i terminalen i den nyskapade codespace-miljön för att bara hämta de lektionsmappar du behöver till Codespace-arbetsytan.
- Valfritt: ta bort .git efter kloning i Codespaces för att frigöra mer utrymme (se borttagningskommandona ovan).
- Observera: Om du föredrar att öppna repot direkt i Codespaces (utan en extra kloning), tänk på att Codespaces bygger devcontainer-miljön och fortfarande kan tilldela mer än du behöver.

#### Tips

- Ersätt alltid klonings-URL:en med din forks URL om du vill redigera/committa.
- Om du senare behöver mer historik eller fler filer kan du hämta dem eller justera sparse-checkout så att fler mappar inkluderas.

## Köra koden

Kursen innehåller en serie Jupyter-notebookar som du kan köra för att få praktisk erfarenhet av att bygga AI-agenter.

Foundry-notebookarna använder **Microsoft Agent Framework (MAF)**. `FoundryChatClient` skickar förfrågningar till **Responses API i ditt Foundry-projekt**. Agenten och dess Python-verktyg körs i kärnan; ett anrop till `as_agent()` publicerar inte en hostad agent.

Instruktionerna nedan gäller för `*-python-agent-framework.ipynb` notebookarna. Andra Python-exempel, inklusive de separata notebookarna för Azure OpenAI och lokala modeller, har egna förutsättningar.

## Krav

- Python 3.12+
  - **OBS**: Om du inte har Python3.12 installerat, installera det. Skapa sedan din venv med python3.12 för att säkerställa att rätt versioner installeras från filen requirements.txt.
  
    >Exempel

    Skapa en katalog för Python venv:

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

- .NET 10+: För kodexemplen som använder .NET, se till att installera [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller senare. Kontrollera sedan vilken .NET SDK-version du har installerad:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** – Krävs för autentisering. Installera från [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-prenumeration** – För åtkomst till Microsoft Foundry och Microsoft Foundry Agent Service.
- **Microsoft Foundry-projekt** – Ett projekt med en distribuerad modell (t.ex. `gpt-5-mini`). Se [steg 1](#step-1-create-a-microsoft-foundry-project) nedan.

Vi har inkluderat en `requirements.txt` fil i roten av detta repo som innehåller alla Python-paket som krävs för att köra kodexemplen.

Du kan installera dem genom att köra följande kommando i terminalen från repots rot:

```bash
pip install -r requirements.txt
```

Vi rekommenderar att du skapar en virtuell Python-miljö för att undvika konflikter och problem.

## Konfigurera VSCode

Se till att du använder rätt version av Python i VSCode.

![bild](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurera Microsoft Foundry och Microsoft Foundry Agent Service

### Steg 1: Skapa ett Microsoft Foundry-projekt

Du behöver ett Microsoft Foundry- **projekt** med en distribuerad modell för att köra notebookarna. Om du redan har tillgång till ett, gå vidare till steg 2. Skapa annars projektet i den aktuella Microsoft Foundry-miljön; en hubb krävs inte.

1. Gå till [ai.azure.com](https://ai.azure.com) och logga in med ditt Azure-konto.
2. Välj **Create project** och följ anvisningarna för att skapa ditt projekt.
3. Gå i projektet till **Build** → **Models**, välj en modell som stöds och distribuera den.

### Steg 2: Hämta projektets slutpunkt och modellens distributionsnamn

Från ditt projekt i Microsoft Foundry-portalen:

- **Projektets slutpunkt** – Gå till sidan **Overview** och kopiera slutpunktens URL.

![Projektets anslutningssträng](../../../translated_images/sv/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modellens distributionsnamn** – Gå till **Build** → **Models**, välj din distribuerade modell och notera dess distributionsnamn.

### Steg 3: Logga in på Azure med `az login`

Kör `az login` i en terminal **på den dator eller i den Codespace som kör din Jupyter-kärna**. Välj den prenumeration som innehåller projektet från steg 1.

#### Personliga Microsoft-konton

Ett personligt Microsoft-konto (såsom `@hotmail.com` eller `@outlook.com`) med en kostnadsfri Azure-prenumeration eller en betala per användning-prenumeration kan använda dessa notebookar. Du behöver **inte** ett arbets- eller skolkonto eller en ny klientorganisation. Din prenumeration är redan kopplad till en Microsoft Entra-klientorganisation, ofta kallad **Default Directory**. Du behöver fortfarande en tillgänglig modelldistribution och kvot; modellanrop kan medföra kostnader.

Växla i Azure-portalen till den katalog som innehåller din prenumeration och kopiera **Microsoft Entra ID → Overview → Tenant ID**. Om rätt prenumeration redan är vald i CLI ger `az account show --query tenantId -o tsv` samma ID. Ersätt platshållarna nedan (inklusive vinkelparenteserna):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Varför `az login`?** Dessa notebookar använder `AzureCliCredential` så att de använder den CLI-identitet du valde, inte ett annat konto som din redigerare har cachelagrat. Ingen modell-API-nyckel krävs. Normalt ska du **inte** skicka med `--scope`: SDK:n begär en token för tjänsten. Om CLI uttryckligen ber dig att logga in igen för Foundry-målgruppen använder du `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behåll `https://` prefixet.

#### Ge kursdeltagaren åtkomst till projektet

För att köra dessa notebookar mot en befintlig distribution, använd **Foundry User** (tidigare **Azure AI User**) på **Foundry-projektet**, eller motsvarande dataplansbehörigheter som ärvts från dess överordnade resurs. Den här rollen ger stöd för inferens i projektet och för att bygga agenter. Behörighet att visa eller hantera Azure-resursen ger inte i sig åtkomst till dataplanet. Att skapa ett projekt och distribuera en modell i steg 1 är separata administrativa uppgifter.

Kontrollera kursdeltagarens åtkomst under projektets **Access control (IAM)**, innan du lägger till en roll. Be vid behov någon som har behörighet att tilldela roller på den nivån (till exempel en **Owner** där) att köra följande kommando. Använd kursdeltagarens **användarobjekt-ID i projektets klientorganisation**, inte deras e-postadress, klientorganisations-ID eller prenumerations-ID. Kursdeltagaren kan hämta det efter inloggning med `az ad signed-in-user show --query id -o tsv`. Kopiera projektets fullständiga Azure- **resurs-ID** (som slutar på `/accounts/<account>/projects/<project>`) från dess egenskaper i portalen; det är **inte** HTTPS-slutpunkten.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Detta är det stabila roll-ID som rekommenderas i [Microsoft Learn: rollbaserad åtkomstkontroll för Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Det kan ta några minuter innan en ny tilldelning börjar gälla.

### Steg 4: Skapa din `.env` fil

Kopiera exempelfilen:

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
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → ditt projekt → sidan **Overview** för projektet |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Build** → **Models** → distributionsnamnet för din distribuerade modell |
| `AZURE_TENANT_ID` (valfritt) | Ange klientorganisations-ID från steg 3 för att styra tokenförfrågningar till projektets katalog. Lämna det oangivet för att använda den aktiva CLI-katalogen. |

Det är allt som behövs för de flesta lektioner! Notebookarna autentiseras automatiskt genom din `az login` session.

### Steg 5: Installera Python-beroenden

```bash
pip install -r requirements.txt
```

Kör detta i den virtuella miljö du skapade tidigare och välj sedan den miljön som notebookens Jupyter-kärna.

### Verifiera din konfiguration

- [ ] Kör `az account show` i kärnans miljö. Kontrollera `tenantId` och prenumerationen `id` mot den katalog och prenumeration som visas för Foundry-projektet i Azure-portalen.
- [ ] Kör `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. En tidsstämpel betyder att Entra har utfärdat en Foundry-token; frågan undviker att skriva ut själva tokenen. Detta testar **inte** projektbehörigheterna.
- [ ] Öppna prenumerationens Foundry-resurs och projekt. Jämför dess **Overview → Project endpoint** med `AZURE_AI_PROJECT_ENDPOINT` i din `.env`, inklusive kontots värdnamn och `/api/projects/<project-name>`. Kontrollera distributionsnamnet i samma projekt. Enbart URL:en identifierar inte prenumerationen eller klientorganisationen.
- [ ] Efter `az login`, `az account set` eller en ändring i `.env` startar du om Jupyter-kärnan och kör sedan notebooken från den första cellen. Förkontrollen granskar konfigurationen och hämtningen av token; den första agentkörningen kontrollerar åtkomsten till tjänsten. Dela inte token eller omaskerade kontoutdata när du ber om hjälp.

## Valfri konfiguration: Foundry IQ (Azure AI Search; lektion 5 och 16)

Lektion 5 och 16 använder som standard en **kunskapsbas i minnet** . Lektion 5 kontaktar aldrig en Search-tjänst. Lektion 16 växlar till ett befintligt index endast när **både** `AZURE_SEARCH_SERVICE_ENDPOINT` och `AZURE_SEARCH_API_KEY` är angivna. Den ställer endast frågor mot indexet, så använd en **frågenyckel**, inte en administratörsnyckel. Se [förutsättningarna för lektion 16](../16-deploying-scalable-agents/README.md#prerequisites) för indexfälten.

RBAC-stegen nedan gäller den separata guiden för att skapa index och din egen kod. Hoppa över dem för lektionsnotebookarna; de aktiverar inte nyckellös Search i lektion 16.

1. **Aktivera rollbaserad åtkomst** på din söktjänst:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tilldela dig själv de roller som krävs** (skapa/läsa in index och ställa frågor):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lägg till slutpunkten** i din `.env` fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → din **Azure AI Search** resurs → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | För den valfria integreringen i lektion 16: Azure-portalen → din söktjänst → **Settings** → **Keys** → **Manage query keys** |

> **Varför nyckellöst?** Administratörsnycklar ger fullständig skrivåtkomst till din söktjänst och kan läcka via `.env` filer. Med RBAC används i stället din `az login` identitet – samma nyckellösa Entra ID-mönster som kursens notebookar använder (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Anslut till Azure AI Search med roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [konfigurationsguiden för Azure AI Search](./AzureSearch.md) för fullständiga exempel på hur man skapar index i Python och .NET.

## Ytterligare konfiguration för notebookar som anropar Azure OpenAI direkt

Azure OpenAI-varianten i lektion 2 och anteckningsboken för systemmeddelanden i lektion 6 anropar **Azure OpenAI** direkt i stället för att gå via ett Foundry-projekt. Ange bara följande variabler för exempel som använder dem; de krävs inte för `*-python-agent-framework.ipynb`.

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI**-resurs → **Keys and Endpoint** → Endpoint (t.ex. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Namnet på din distribuerade modell (t.ex. `gpt-5-mini`) som stöder Responses API |
| `AZURE_OPENAI_API_KEY` | Valfritt — endast om du använder nyckelbaserad autentisering i stället för `az login` / Entra ID |

> Responses API använder den stabila slutpunkten `/openai/v1/`, så ingen `api-version` krävs. Logga in med `az login` för att använda nyckellös Entra ID-autentisering.

## Alternativ leverantör: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) tillhandahåller modeller med stor kontext (upp till 204K token) via ett OpenAI-kompatibelt API. Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med alla OpenAI-kompatibla slutpunkter kan du använda MiniMax som ett direkt alternativ för lektioner som använder `OpenAIChatClient`.

Lägg till dessa variabler i din `.env`-fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Använd `https://api.minimax.io/v1` (standardvärde) |
| `MINIMAX_MODEL_ID` | Modellnamn att använda (t.ex. `MiniMax-M3`) |

**Exempel på modeller**: `MiniMax-M3` (rekommenderad), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (snabbare svar). Modellnamn och tillgänglighet kan förändras över tid, och åtkomst till en viss modell kan bero på ditt konto.

Kodexemplen som använder `OpenAIChatClient` (t.ex. arbetsflödet för hotellbokning i lektion 14) identifierar och använder automatiskt din MiniMax-konfiguration när `MINIMAX_API_KEY` har angetts.

## Alternativ leverantör: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tillhandahåller ett OpenAI-kompatibelt API för LLM:er med öppen källkod och avancerade LLM:er (DeepSeek, Llama, Qwen med flera). Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med alla OpenAI-kompatibla slutpunkter kan du använda Novita AI som ett direkt alternativ till Azure OpenAI eller OpenAI.

Lägg till dessa variabler i din `.env`-fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Använd `https://api.novita.ai/openai/v1` (standardvärde) |
| `NOVITA_MODEL_ID` | Modellnamn att använda (t.ex. `moonshotai/kimi-k3`) |

**Exempel på modeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI erbjuder även många andra modellfamiljer med öppen källkod (Llama, Qwen, GLM med flera) — se [Novita AI:s modellbibliotek](https://novita.ai/llm-api) för den aktuella listan över tillgängliga modeller och deras modell-ID:n.

De aktuella exemplen använder inte automatiskt `NOVITA_*`-variabler. Om du vill använda Novita AI skickar du dessa värden uttryckligen när du skapar `OpenAIChatClient` i exemplet du kör.

## Alternativ leverantör: Foundry Local (kör modeller på enheten)

[Foundry Local](https://foundrylocal.ai) är en lättviktig körmiljö som hämtar, hanterar och kör språkmodeller **helt på din egen dator** via ett OpenAI-kompatibelt API — ingen molntjänst krävs.

Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med alla OpenAI-kompatibla slutpunkter är Foundry Local ett direkt lokalt alternativ till Azure OpenAI.

**1. Installera Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Hämta och kör en modell** (detta startar även den lokala tjänsten):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installera Python-SDK:t** som används för att läsa in modellen och starta den lokala slutpunkten:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Anslut Microsoft Agent Framework till din lokala modell:**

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

> **Obs!** Foundry Local tillhandahåller en OpenAI-kompatibel slutpunkt för **Chat Completions**. Använd den för lokal utveckling och scenarier utan internetanslutning. För hela funktionsuppsättningen i **Responses API** (tillståndsbaserade konversationer osv.) använder du Azure OpenAI eller ett Microsoft Foundry-projekt.

## Ytterligare konfiguration för lektion 8 (arbetsflöde med Bing Grounding)

Exemplet med villkorsstyrt arbetsflöde i lektion 8 använder **Grounding with Bing Search**. Det kräver en separat, avgiftsbelagd Bing-resurs som är ansluten till ditt Foundry-projekt, samt en modelldistribution som stöder verktyget. Be en projektadministratör att etablera och ansluta resursen; användare som arbetar med anteckningsboken till vardags behöver bara behörighet att använda den befintliga projektanslutningen. Se [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) för aktuella konfigurationssteg.

Ange den här variabeln i `.env` om du planerar att köra exemplet:

| Variabel | Var du hittar den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Öppna **Connections** i ditt Foundry-projekt, välj Bing Search-anslutningen och kopiera dess fullständiga projektanslutnings-ID. Se [konfigurationsguiden för Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Felsökning

### ”Autentiseringen mot klientorganisationen misslyckades” eller AADSTS-fel

Kontrollera projektets katalog, kör sedan `az login --tenant "<tenant-id>"` och välj prenumerationen igen. Om du har angett `AZURE_TENANT_ID` måste den stämma överens. Slutför eventuella interaktiva MFA- eller samtyckesfrågor. Om felet kvarstår använder du den specifika AADSTS-koden för att diagnostisera det; att skapa en ny katalog ger inte åtkomst till det befintliga projektet.

### 401 eller 403 PermissionDenied

En **401** betyder vanligtvis att tjänsten inte accepterade tokenen: kontrollera inloggning, klientorganisation, projektets slutpunkt och tokenens målgrupp i [Verifiera din konfiguration](#verify-your-setup). En **403** efter att tokenen har hämtats betyder vanligtvis att den inloggade identiteten saknar rollen **Foundry User** för det projektet. Kontrollera den faktiska tilldelningen, omfattningen och spridningstiden innan du försöker igen. Ett lyckat direktanrop till en Azure OpenAI-modell bevisar inte att du har åtkomst till Foundry Agent Service.

### Terminalen fungerar, men anteckningsboken gör det inte

I VS Code väljer du **Select Kernel** och väljer Python-miljön där du installerade `requirements.txt`. Kontrollera `import sys; print(sys.executable)` i anteckningsboken om du är osäker. En lokal terminal, en fjärrkärna och en Codespace kan ha olika CLI-sessioner. Logga in där kärnan körs, kontrollera om inaktuella skalvariabler åsidosätter `.env`, starta om kärnan och kör om från den första cellen. Azure-kontot i VS Code kan skilja sig från `az account show`; dessa anteckningsböcker använder medvetet det senare.

Om ett annat exempel använder `DefaultAzureCredential` kan [dess autentiseringsuppgiftskedja](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) välja en tjänsthuvudman som konfigurerats via miljövariabler, en hanterad identitet eller en cachad VS Code-identitet före CLI:t. Kontrollera vilken identitet som har projekrollen. För en lokal övning baserad på CLI använder du `AzureCliCredential` i stället för att tilldela behörigheter till en oavsiktlig identitet.

### Inloggningsfönstret misslyckas i Windows eller kan inte öppnas på distans

Om du får ett fel med Windows Web Account Manager (WAM) kan du prova webbläsarinloggning: kör `az config set core.enable_broker_on_windows=false` och kör sedan `az login --tenant "<tenant-id>"`. Återställ alternativet till `true` för att aktivera WAM igen. För Codespaces, SSH eller en annan miljö utan webbläsare kör du `az login --tenant "<tenant-id>" --use-device-code` **i fjärrterminalen** och följer instruktionerna. Se [interaktiv inloggning med Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fel vid verifiering av SSL-certifikat i macOS

Om du använder macOS och stöter på ett fel av typen:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Detta är ett känt problem med Python i macOS, där systemets SSL-certifikat inte automatiskt betraktas som betrodda. Prova följande lösningar i tur och ordning:

**Alternativ 1: Kör Pythons skript för installation av certifikat (rekommenderas)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Alternativ 2: Installera och använd `truststore`**

```bash
pip install truststore
```

Lägg sedan till följande högst upp i anteckningsboken eller skriptet innan du gör några nätverksanrop:

```python
import truststore
truststore.inject_into_ssl()
```

## Kör fast?

Om du har problem med att köra den här konfigurationen kan du gå med i vår <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">skapa ett ärende</a>.

## Nästa lektion

Nu är du redo att köra koden för den här kursen. Lycka till med att lära dig mer om AI-agenternas värld! 

[Introduktion till AI-agenter och användningsområden för agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->