# Kurskonfiguration

## Introduktion

I den här lektionen går vi igenom hur du kör kursens kodexempel.

## Gå med andra deltagare och få hjälp

Innan du börjar klona ditt repo går du med i [Discord-kanalen AI Agents For Beginners](https://aka.ms/ai-agents/discord) för att få hjälp med konfigurationen, ställa frågor om kursen eller få kontakt med andra deltagare.

## Klona eller forka det här repot

Börja med att klona eller forka GitHub-repot. Då får du en egen version av kursmaterialet som du kan köra, testa och ändra!

Det gör du genom att klicka på länken för att <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forka repot</a>

Nu bör du ha en egen forkad version av kursen på följande länk:

![Forkat repo](../../../translated_images/sv/forked-repo.33f27ca1901baa6a.webp)

### Ytlig kloning (rekommenderas för workshoppen / Codespaces)

  >Hela repot kan vara stort (~3 GB) när du hämtar all historik och alla filer. Om du bara deltar i workshoppen eller bara behöver några få lektionsmappar kan en ytlig kloning (eller en gles kloning) ladda ner betydligt mindre.

#### Snabb ytlig kloning — minimal historik, alla filer

Ersätt `<your-username>` i kommandona nedan med din fork-URL (eller URL:en till originalrepot om du föredrar det).

Så här klonar du endast den senaste commit-historiken (liten nedladdning):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Så här klonar du en viss gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partiell (gles) kloning — minimalt med blobbar och endast valda mappar

Detta använder partiell kloning och sparse-checkout (kräver Git 2.25+ och en modern Git-version med stöd för partiell kloning rekommenderas):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå till repomappen:

```bash
cd ai-agents-for-beginners
```

Ange sedan vilka mappar du vill ha (exemplet nedan visar två mappar):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Om du efter kloningen och kontrollen av filerna bara behöver filerna och vill frigöra utrymme (ingen Git-historik), ta bort repots metadata (💀oåterkalleligt — du förlorar all Git-funktionalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Använda GitHub Codespaces (rekommenderas för att undvika stora lokala nedladdningar)

- Skapa en ny Codespace för det här repot via [GitHub-gränssnittet](https://github.com/codespaces).  

- Kör ett av kommandona för ytlig kloning eller gles kloning/i terminalen i den nyskapade Codespace-miljön för att hämta endast de lektionsmappar du behöver till Codespace-arbetsytan.
- Valfritt: ta bort .git efter kloningen i Codespaces för att frigöra mer utrymme (se kommandona ovan för borttagning).
- Obs! Om du föredrar att öppna repot direkt i Codespaces (utan en extra kloning), tänk på att Codespaces konfigurerar utvecklingscontainermiljön och ändå kan tillhandahålla mer än du behöver.

#### Tips

- Ersätt alltid klonings-URL:en med URL:en till din fork om du vill redigera och/göra en commit.
- Om du senare behöver mer historik eller fler filer kan du hämta dem eller ändra sparse-checkout så att fler mappar inkluderas.

## Köra koden

Kursen innehåller en serie Jupyter-notebook-filer som du kan köra för att få praktisk erfarenhet av att bygga AI-agenter.

Foundry-notebook-filerna använder **Microsoft Agent Framework (MAF)**. `FoundryChatClient` skickar begäranden till **Responses API i ditt Foundry-projekt**. Agenten och dess Python-verktyg körs i kärnan; ett anrop till `as_agent()` publicerar inte en agent som värdtjänst.

Anvisningarna nedan gäller `*-python-agent-framework.ipynb` notebook-filerna. Andra Python-exempel, inklusive separata notebook-filer för Azure OpenAI och lokala modeller, har egna förutsättningar.

## Krav

- Python 3.12+
  - **OBS**: Om du inte har Python3.12 installerat ska du installera det. Skapa sedan din virtuella miljö med python3.12 så att rätt versioner installeras från filen requirements.txt.
  
    >Exempel

    Skapa en katalog för den virtuella Python-miljön:

    ```bash
    python -m venv venv
    ```

    Aktivera sedan den virtuella miljön för:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: För kodexempel som använder .NET ska du installera [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller senare. Kontrollera sedan vilken .NET SDK-version du har installerad:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Krävs för autentisering. Installera från [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-prenumeration** — För åtkomst till Microsoft Foundry och Microsoft Foundry Agent Service.
- **Microsoft Foundry-projekt** — Ett projekt med en distribuerad modell (t.ex. `gpt-5-mini`). Se [Steg 1](#step-1-create-a-microsoft-foundry-project) nedan.

Vi har lagt till en `requirements.txt` fil i roten av det här repot som innehåller alla Python-paket som behövs för att köra kodexemplen.

Du kan installera dem genom att köra följande kommando i terminalen från repots rot:

```bash
pip install -r requirements.txt
```

Vi rekommenderar att du skapar en virtuell Python-miljö för att undvika konflikter och problem.

## Konfigurera VSCode

Kontrollera att du använder rätt Python-version i VSCode.

![bild](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurera Microsoft Foundry och Microsoft Foundry Agent Service

### Steg 1: Skapa ett Microsoft Foundry-projekt

Du behöver ett Microsoft Foundry **projekt** med en distribuerad modell för att köra notebook-filerna. Om du redan har åtkomst till ett sådant går du vidare till steg 2. Annars skapar du projektet i den aktuella Microsoft Foundry-miljön; någon hubb krävs inte.

1. Gå till [ai.azure.com](https://ai.azure.com) och logga in med ditt Azure-konto.
2. Välj **Skapa projekt** och följ anvisningarna för att skapa projektet.
3. Gå till **Bygg** → **Modeller**, i projektet, välj en modell som stöds och distribuera den.

### Steg 2: Hämta projektets slutpunkt och modellens distributionsnamn

I projektet i Microsoft Foundry-portalen:

- **Projektslutpunkt** — Gå till sidan **Översikt** och kopiera slutpunktens URL.

![Projektanslutningssträng](../../../translated_images/sv/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modellens distributionsnamn** — Gå till **Bygg** → **Modeller**, välj den distribuerade modellen och anteckna dess distributionsnamn.

### Steg 3: Logga in på Azure med `az login`

Kör `az login` i en terminal **på datorn eller i den Codespace-miljö där Jupyter-kärnan körs**. Välj den prenumeration som innehåller projektet från steg 1.

#### Personliga Microsoft-konton

Ett personligt Microsoft-konto (till exempel `@hotmail.com` eller `@outlook.com`) med en Azure-prenumeration med kostnadsfri användning eller betala efter användning kan användas med dessa notebook-filer. Du **behöver inte** ett arbets- eller skolkonto eller en ny klientorganisation. Din prenumeration är redan kopplad till en Microsoft Entra-klientorganisation, ofta kallad **Standardkatalog**. Du behöver fortfarande en tillgänglig modelldistribution och kvot; modellanrop kan medföra kostnader.

Byt till katalogen som innehåller din prenumeration i Azure-portalen och kopiera **Microsoft Entra ID → Översikt → Klientorganisations-ID**. Om CLI redan har rätt prenumeration vald ger `az account show --query tenantId -o tsv` samma ID. Ersätt platshållarna nedan (inklusive vinkelparenteserna):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Varför `az login`?** Dessa notebook-filer använder `AzureCliCredential` så de använder CLI-identiteten du valde, inte ett annat konto som din redigerare har cachelagrat. Ingen modell-API-nyckel krävs. Normalt **behöver du inte** skicka `--scope`: SDK:t begär en token för tjänsten. Om CLI uttryckligen ber dig logga in igen för Foundry-målgruppen använder du `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behåll `https://` prefixet.

#### Ge deltagaren åtkomst till projektet

Om du vill köra dessa notebook-filer mot en befintlig distribution använder du **Foundry-användare** (tidigare **Azure AI-användare**) för **Foundry-projektet**, eller motsvarande behörigheter för dataplansåtkomst som ärvts från den överordnade resursen. Den här rollen ger stöd för inferens i projektet och för att skapa agenter. Behörighet att visa eller hantera Azure-resursen ger inte i sig åtkomst till dataplanet. Att skapa ett projekt och distribuera en modell i steg 1 är separata administrativa uppgifter.

I projektets **Åtkomstkontroll (IAM)**, kontrollerar du deltagarens åtkomst innan du tilldelar en roll. Be vid behov någon med behörighet att tilldela roller på den aktuella nivån (till exempel en **ägare** där) att köra följande kommando. Använd deltagarens **användarobjekt-ID i projektets klientorganisation**, inte e-postadress, klientorganisations-ID eller prenumerations-ID. Deltagaren kan hämta det efter inloggning med `az ad signed-in-user show --query id -o tsv`. Kopiera projektets fullständiga Azure- **resurs-ID** (som slutar på `/accounts/<account>/projects/<project>`) från dess egenskaper i portalen; det är **inte** HTTPS-slutpunkten.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Detta är det stabila roll-ID som rekommenderas i [Microsoft Learn: rollbaserad åtkomstkontroll för Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Vänta några minuter på att en ny tilldelning ska börja gälla.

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
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → ditt projekt → **Översikt** sidan |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Bygg** → **Modeller** → distributionsnamnet för den distribuerade modellen |
| `AZURE_TENANT_ID` (valfritt) | Ange klientorganisations-ID:t från steg 3 för att låsa tokenbegäranden till projektets katalog. Lämna tomt om du vill använda den aktiva CLI-katalogen. |

Det var allt för de flesta lektioner! Notebook-filerna autentiseras automatiskt via din `az login` session.

### Steg 5: Installera Python-beroenden

```bash
pip install -r requirements.txt
```

Kör detta i den virtuella miljö du skapade tidigare och välj sedan den miljön som notebook-filens Jupyter-kärna.

### Verifiera konfigurationen

- [ ] Kör `az account show` i kärnans miljö. Kontrollera `tenantId` och prenumerationen `id` mot katalogen och prenumerationen som visas för Foundry-projektet i Azure-portalen.
- [ ] Kör `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. En tidsstämpel betyder att Entra utfärdade en Foundry-token; frågan undviker att skriva ut själva token. Detta **testar inte** projektbehörigheter.
- [ ] Öppna Foundry-resursen och projektet för den prenumerationen. Jämför **Översikt → Projektslutpunkt** med `AZURE_AI_PROJECT_ENDPOINT` i din `.env`, inklusive kontots värdnamn och `/api/projects/<project-name>`. Kontrollera distributionsnamnet i samma projekt. URL:en ensam identifierar inte prenumerationen eller klientorganisationen.
- [ ] Efter `az login`, `az account set` eller en `.env` redigering startar du om Jupyter-kärnan och kör sedan notebook-filen från den första cellen. Förkontrollerna verifierar konfigurationen och hämtningen av en token; den första agentkörningen kontrollerar åtkomsten till tjänsten. Dela inte token eller oredigerade kontoutdata när du ber om hjälp.

## Valfri konfiguration: Foundry IQ (Azure AI Search; lektion 5 och 16)

Lektion 5 och 16 använder en **kunskapsbas i minnet** som standard. Lektion 5 kontaktar aldrig en Search-tjänst. Lektion 16 växlar till ett befintligt index endast när **både** `AZURE_SEARCH_SERVICE_ENDPOINT` och `AZURE_SEARCH_API_KEY` är angivna. Den frågar bara indexet, så använd en **frågenyckel**, inte en administratörsnyckel. Se [förutsättningarna för lektion 16](../16-deploying-scalable-agents/README.md#prerequisites) för indexfälten.

RBAC-stegen nedan gäller den separata guiden för att skapa index och din egen kod. Hoppa över dem för lektionsnotebook-filerna; de aktiverar inte nyckellös Search i lektion 16.

1. **Aktivera rollbaserad åtkomst** på din söktjänst:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tilldela dig själv de roller som krävs för att** (skapa/läsa in index och skicka frågor):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lägg till slutpunkten** i din `.env` fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → din **Azure AI Search-** resurs → **Översikt** → URL |
| `AZURE_SEARCH_API_KEY` | För den valfria integreringen i lektion 16: Azure-portalen → din söktjänst → **Inställningar** → **Nycklar** → **Hantera frågenycklar** |

> **Varför nyckellös åtkomst?** Administratörsnycklar ger full skrivåtkomst till söktjänsten och kan läcka via `.env` filer. Med RBAC används i stället din `az login` identitet — samma nyckellösa Entra ID-mönster som kursens notebook-filer använder (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Anslut till Azure AI Search med roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [konfigurationsguiden för Azure AI Search](./AzureSearch.md) för fullständiga exempel på hur index skapas i Python och .NET.

## Ytterligare konfiguration för notebook-filer som anropar Azure OpenAI direkt

Azure OpenAI-varianten i lektion 2 och anteckningsboken med systemmeddelanden i lektion 6 anropar **Azure OpenAI** direkt i stället för via ett Foundry-projekt. Ange bara följande variabler för exempel som använder dem; de krävs inte för `*-python-agent-framework.ipynb`.

| Variabel | Var du hittar den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI** -resurs → **Keys and Endpoint** → Endpoint (t.ex. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Namnet på din distribuerade modell (t.ex. `gpt-5-mini`) som stöder Responses API |
| `AZURE_OPENAI_API_KEY` | Valfritt — endast om du använder nyckelbaserad autentisering i stället för `az login` / Entra ID |

> Responses API använder den stabila `/openai/v1/` slutpunkten, så ingen `api-version` krävs. Logga in med `az login` för att använda nyckellös Entra ID-autentisering.

## Alternativ leverantör: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) tillhandahåller modeller med stort kontextfönster (upp till 204K token) via ett OpenAI-kompatibelt API. Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med alla OpenAI-kompatibla slutpunkter kan du använda MiniMax som ett direkt alternativ för lektioner som använder `OpenAIChatClient`.

Lägg till dessa variabler i din `.env` fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Använd `https://api.minimax.io/v1` (standardvärdet) |
| `MINIMAX_MODEL_ID` | Modellnamn att använda (t.ex. `MiniMax-M3`) |

**Exempel på modeller**: `MiniMax-M3` (rekommenderas), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (snabbare svar). Modellnamn och tillgänglighet kan förändras över tid, och åtkomst till en viss modell kan bero på ditt konto.

Kodexemplen som använder `OpenAIChatClient` (t.ex. arbetsflödet för hotellbokning i lektion 14) identifierar och använder automatiskt din MiniMax-konfiguration när `MINIMAX_API_KEY` är angiven.

## Alternativ leverantör: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tillhandahåller ett OpenAI-kompatibelt API för LLM:er med öppen källkod och avancerade modeller (DeepSeek, Llama, Qwen med flera). Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med alla OpenAI-kompatibla slutpunkter kan du använda Novita AI som ett direkt alternativ till Azure OpenAI eller OpenAI.

Lägg till dessa variabler i din `.env` fil:

| Variabel | Var du hittar den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Använd `https://api.novita.ai/openai/v1` (standardvärdet) |
| `NOVITA_MODEL_ID` | Modellnamn att använda (t.ex. `moonshotai/kimi-k3`) |

**Exempel på modeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI har även många andra modellfamiljer med öppen källkod (Llama, Qwen, GLM med flera) — se [Novita AI-modellbiblioteket](https://novita.ai/llm-api) för en aktuell lista över tillgängliga modeller och deras modell-ID:n.

De aktuella exemplen använder inte automatiskt `NOVITA_*` variabler. Om du vill använda Novita AI skickar du dessa värden uttryckligen när du skapar `OpenAIChatClient` i exemplet du kör.

## Alternativ leverantör: Foundry Local (Kör modeller lokalt på enheten)

[Foundry Local](https://foundrylocal.ai) är en lättviktig körmiljö som laddar ned, hanterar och tillhandahåller språkmodeller **helt på din egen dator** via ett OpenAI-kompatibelt API — ingen molntjänst krävs.

Eftersom Microsoft Agent Frameworks `OpenAIChatClient` fungerar med alla OpenAI-kompatibla slutpunkter är Foundry Local ett direkt lokalt alternativ till Azure OpenAI.

**1. Installera Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Ladda ned och kör en modell** (detta startar även den lokala tjänsten):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installera Python SDK** som används för att läsa in modellen och starta den lokala slutpunkten:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Rikta Microsoft Agent Framework mot din lokala modell:**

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

> **Obs!:** Foundry Local tillhandahåller en OpenAI-kompatibel **Chat Completions** -slutpunkt. Använd den för lokal utveckling och scenarier utan internetanslutning. För hela funktionsuppsättningen i **Responses API** funktioner (tillståndsbaserade konversationer osv.)använder du Azure OpenAI eller ett Microsoft Foundry-projekt.

## Ytterligare konfiguration för lektion 8 (Arbetsflöde för Bing Grounding)

Det villkorade arbetsflödesexemplet i lektion 8 använder **Grounding med Bing Search**. Det kräver en separat, avgiftsbelagd Bing-resurs som är ansluten till ditt Foundry-projekt samt en modelldistribution som stöder verktyget. Be en projektadministratör att tillhandahålla och ansluta resursen. Notebookanvändare behöver bara behörighet att använda den befintliga projektanslutningen. Se [Grounding-agenter med Bing Search-verktyg](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) för de aktuella konfigurationsstegen.

Ange den här variabeln i `.env` om du tänker köra exemplet:

| Variabel | Var du hittar den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Öppna **Connections**, i ditt Foundry-projekt, välj Bing Search-anslutningen och kopiera dess fullständiga projektanslutnings-ID. Se [konfigurationsguiden för Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Felsökning

### ”Autentiseringen mot klientorganisationen misslyckades” eller AADSTS-fel

Kontrollera projektets katalog och kör sedan `az login --tenant "<tenant-id>"` och välj prenumerationen igen. Om du har angett `AZURE_TENANT_ID`måste värdet stämma överens. Slutför eventuella interaktiva MFA- eller samtyckesfrågor. Om felet kvarstår kan du använda den specifika AADSTS-koden för att diagnostisera det. Att skapa en ny katalog ger inte åtkomst till det befintliga projektet.

### 401- eller 403-felet PermissionDenied

Ett **401** betyder vanligtvis att tjänsten inte accepterade tokenen: kontrollera inloggningen, klientorganisationen, projektets slutpunkt och tokenens målgrupp i [Verifiera konfigurationen](#verify-your-setup). Ett **403** efter att tokenen har hämtats utan fel betyder vanligtvis att den inloggade identiteten saknar rollen **Foundry User** för projektet. Kontrollera den effektiva rolltilldelningen, omfattningen och spridningstiden innan du försöker igen. Ett lyckat direktanrop till en Azure OpenAI-modell bevisar inte att du har åtkomst till Foundry Agent Service.

### Terminalen fungerar men notebooken gör det inte

I VS Code använder du **Select Kernel** för att välja Python-miljön där du installerade `requirements.txt`. Kontrollera `import sys; print(sys.executable)` i notebooken om du är osäker. En lokal terminal, fjärrkärna och Codespace kan alla ha olika CLI-sessioner. Logga in där kärnan körs, kontrollera om gamla skalmiljövariabler åsidosätter `.env`, starta om kärnan och kör igen från den första cellen. Azure-kontot i VS Code kan skilja sig från `az account show`. Dessa notebookar använder avsiktligt det sistnämnda.

Om ett annat exempel använder `DefaultAzureCredential`, [dess autentiseringskedja](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) kan välja en tjänsteprincipal som konfigurerats i miljön, en hanterad identitet eller en cachad VS Code-identitet före CLI:t. Kontrollera vilken identitet som har projektsrollen. För en lokal övning som använder CLI:t ska du använda `AzureCliCredential` i stället för att tilldela behörigheter till en oavsiktlig identitet.

### Inloggningsfönstret fungerar inte i Windows eller kan inte öppnas via fjärranslutning

Om du får ett fel med Windows Web Account Manager (WAM) kan du prova webbläsarinloggning: kör `az config set core.enable_broker_on_windows=false`, och sedan `az login --tenant "<tenant-id>"`. Återställ alternativet till `true` för att återgå till WAM. I Codespaces, via SSH eller i en annan miljö utan webbläsare kör du `az login --tenant "<tenant-id>" --use-device-code` **i fjärrterminalen** och följer instruktionerna. Se [interaktiv inloggning med Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fel vid verifiering av SSL-certifikat på macOS

Om du använder macOS och stöter på ett fel av följande typ:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Det här är ett känt problem med Python på macOS där systemets SSL-certifikat inte automatiskt betros. Prova följande lösningar i ordning:

**Alternativ 1: Kör Pythons skript för installation av certifikat (rekommenderas)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Alternativ 2: Installera och använd `truststore`**

```bash
pip install truststore
```

Lägg sedan till följande överst i notebooken eller skriptet innan du gör några nätverksanrop:

```python
import truststore
truststore.inject_into_ssl()
```

## Kört fast någonstans?

Om du har problem med att köra den här konfigurationen kan du gå med i vår <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">skapa ett ärende</a>.

## Nästa lektion

Nu kan du köra koden för den här kursen. Lycka till med att lära dig mer om AI-agenternas värld! 

[Introduktion till AI-agenter och användningsfall för agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->