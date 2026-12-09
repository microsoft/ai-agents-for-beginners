# Kursusopsætning

## Introduktion

Denne lektion gennemgår, hvordan du kører kursets kodeeksempler.

## Mød andre deltagere og få hjælp

Før du begynder at klone dit repo, kan du deltage i [Discord-kanalen AI Agents For Beginners](https://aka.ms/ai-agents/discord) for at få hjælp til opsætningen, stille spørgsmål om kurset eller komme i kontakt med andre deltagere.

## Klon eller lav en fork af dette repo

Begynd med at klone eller lave en fork af GitHub-repositoriet. Så får du din egen version af kursusmaterialet, hvor du kan køre, teste og tilpasse koden!

Det kan du gøre ved at klikke på linket til at <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">lave en fork af repoet</a>

Du bør nu have din egen fork af dette kursus på følgende link:

![Fork af repoet](../../../translated_images/da/forked-repo.33f27ca1901baa6a.webp)

### Overfladisk klon (anbefales til workshoppen / Codespaces)

  >Hele repositoriet kan være stort (~3 GB) når du downloader hele historikken og alle filer. Hvis du kun deltager i workshoppen eller kun har brug for nogle få lektionsmapper, vil en overfladisk klon (eller en sparse-klon) downloade langt mindre.

#### Hurtig overfladisk klon — minimal historik, alle filer

Erstat `<your-username>` i kommandoerne nedenfor med URL'en til din fork (eller URL'en til det oprindelige repo, hvis du foretrækker det).

Sådan kloner du kun den seneste commit (lille download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Sådan kloner du en bestemt branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delvis (sparse) klon — minimale blobs og kun udvalgte mapper

Dette bruger delvis kloning og sparse-checkout (kræver Git 2.25+ og helst en nyere Git-version med understøttelse af delvis kloning):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå til repoets mappe:

```bash
cd ai-agents-for-beginners
```

Angiv derefter, hvilke mapper du vil have (eksemplet nedenfor viser to mapper):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Når du har klonet og kontrolleret filerne, kan du frigøre plads, hvis du kun har brug for filerne (ingen git-historik), ved at slette repositoriets metadata (💀kan ikke fortrydes — du mister al Git-funktionalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Brug af GitHub Codespaces (anbefales for at undgå store lokale downloads)

- Opret et nyt Codespace til dette repo via [GitHub-grænsefladen](https://github.com/codespaces).  

- Kør en af kommandoerne til overfladisk kloning/sparse-kloning ovenfor i terminalen i det nyoprettede Codespace for kun at hente de lektionsmapper, du har brug for, til Codespace-arbejdsområdet.
- Valgfrit: Fjern .git efter kloning i Codespaces for at frigøre yderligere plads (se kommandoerne til fjernelse ovenfor).
- Bemærk: Hvis du foretrækker at åbne repoet direkte i Codespaces (uden en ekstra klon), skal du være opmærksom på, at Codespaces opretter devcontainer-miljøet og muligvis stadig klargør mere, end du har brug for.

#### Tips

- Erstat altid klonings-URL'en med URL'en til din fork, hvis du vil redigere/foretage commits.
- Hvis du senere har brug for mere historik eller flere filer, kan du hente dem eller justere sparse-checkout, så flere mapper medtages.

## Kørsel af koden

Dette kursus indeholder en række Jupyter Notebooks, som du kan køre for at få praktisk erfaring med at bygge AI-agenter.

Foundry-notebooks bruger **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sender anmodninger til **Responses API i dit Foundry-projekt**. Agenten og dens Python-værktøjer kører i kernelen; et kald til `as_agent()` udgiver ikke en hostet agent.

Vejledningen nedenfor gælder for `*-python-agent-framework.ipynb` notebooks. Andre Python-eksempler, herunder de separate notebooks til Azure OpenAI og lokale modeller, har deres egne forudsætninger.

## Krav

- Python 3.12+
  - **BEMÆRK**: Hvis du ikke har Python3.12 installeret, skal du installere det. Opret derefter dit venv med python3.12 for at sikre, at de korrekte versioner installeres fra filen requirements.txt.
  
    >Eksempel

    Opret en Python-venv-mappe:

    ```bash
    python -m venv venv
    ```

    Aktivér derefter venv-miljøet for:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Sørg for at installere [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere til kodeeksemplerne med .NET. Kontrollér derefter den installerede version af .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Påkrævet til godkendelse. Installér fra [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — Til adgang til Microsoft Foundry og Microsoft Foundry Agent Service.
- **Microsoft Foundry-projekt** — Et projekt med en udrullet model (f.eks. `gpt-5-mini`). Se [Trin 1](#step-1-create-a-microsoft-foundry-project) nedenfor.

Vi har inkluderet en `requirements.txt` fil i roden af dette repositorium, som indeholder alle de Python-pakker, der kræves for at køre kodeeksemplerne.

Du kan installere dem ved at køre følgende kommando i din terminal fra roden af repositoriet:

```bash
pip install -r requirements.txt
```

Vi anbefaler at oprette et virtuelt Python-miljø for at undgå konflikter og problemer.

## Opsætning af VSCode

Sørg for, at du bruger den rigtige version af Python i VSCode.

![billede](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Opsæt Microsoft Foundry og Microsoft Foundry Agent Service

### Trin 1: Opret et Microsoft Foundry-projekt

Du skal bruge et Microsoft Foundry- **projekt** med en udrullet model for at køre notebooks. Hvis du allerede har adgang til et, kan du gå videre til trin 2. Ellers skal du oprette projektet i den nuværende Microsoft Foundry-grænseflade; en hub er ikke påkrævet.

1. Gå til [ai.azure.com](https://ai.azure.com) og log ind med din Azure-konto.
2. Vælg **Create project** og følg anvisningerne for at oprette dit projekt.
3. Gå i projektet til **Build** → **Models**, vælg en understøttet model, og udrul den.

### Trin 2: Find dit projektendpoint og modellens udrulningsnavn

Fra dit projekt i Microsoft Foundry-portalen:

- **Projektendpoint** — Gå til siden **Overview** og kopiér endpointets URL.

![Projektets forbindelsesstreng](../../../translated_images/da/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modellens udrulningsnavn** — Gå til **Build** → **Models**, vælg din udrullede model, og notér dens udrulningsnavn.

### Trin 3: Log ind på Azure med `az login`

Kør `az login` i en terminal **på den maskine eller i det Codespace, der kører din Jupyter-kernel**. Vælg det abonnement, der indeholder projektet fra trin 1.

#### Personlige Microsoft-konti

En personlig Microsoft-konto (såsom `@hotmail.com` eller `@outlook.com`) med et gratis Azure-abonnement eller et forbrugsbaseret abonnement kan bruges til disse notebooks. Du har **ikke** brug for en arbejds- eller skolekonto eller en ny tenant. Dit abonnement er allerede knyttet til en Microsoft Entra-tenant, som ofte kaldes **Default Directory**. Du har stadig brug for en tilgængelig modeludrulning og kvote; modelkald kan medføre omkostninger.

Skift i Azure-portalen til den mappe, der indeholder dit abonnement, og kopiér **Microsoft Entra ID → Overview → Tenant ID**. Hvis det rigtige abonnement allerede er valgt i CLI'en, giver `az account show --query tenantId -o tsv` det samme ID. Erstat pladsholderne nedenfor (inklusive vinkelparenteserne):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Hvorfor `az login`?** Disse notebooks bruger `AzureCliCredential` så de bruger den CLI-identitet, du valgte, og ikke en anden konto, som din editor har gemt i cachen. Der kræves ingen API-nøgle til modellen. Normalt skal du **ikke** angive `--scope`: SDK'et anmoder om et token til tjenesten. Hvis CLI'en udtrykkeligt beder dig om at logge ind igen til Foundry-målgruppen, skal du bruge `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behold `https://` som præfiks.

#### Giv kursisten adgang til projektet

For at køre disse notebooks mod en eksisterende udrulning skal du bruge **Foundry User** (tidligere **Azure AI User**) på **Foundry-projektet**, eller tilsvarende dataplantilladelser, der er nedarvet fra den overordnede ressource. Denne rolle understøtter inferens i projektet og opbygning af agenter. Tilladelse til at se eller administrere Azure-ressourcen giver ikke i sig selv adgang til dataplanet. Oprettelse af et projekt og udrulning af en model i trin 1 er separate administrative opgaver.

Under projektets **Access control (IAM)**, skal du kontrollere kursistens adgang, før du tilføjer en rolle. Bed om nødvendigt en person med tilladelse til at tildele roller på dette omfang (for eksempel en **Owner** på dette niveau) om at køre følgende kommando. Brug kursistens **brugerobjekt-ID i projektets tenant**, ikke vedkommendes e-mail, tenant-ID eller abonnements-ID. Kursisten kan hente det efter login med `az ad signed-in-user show --query id -o tsv`. Kopiér projektets fulde Azure- **ressource-ID** (som slutter på `/accounts/<account>/projects/<project>`) fra dets egenskaber i portalen; det er **ikke** HTTPS-endpointet.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dette er det stabile rolle-ID, der anbefales i [Microsoft Learn: rollebaseret adgangskontrol for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Vent et par minutter, indtil en ny tildeling træder i kraft.

### Trin 4: Opret din `.env` fil

Kopiér eksempelfilen:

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
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Hvor du finder den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → dit projekt → **Overview** -siden |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Build** → **Models** → udrulningsnavnet for din udrullede model |
| `AZURE_TENANT_ID` (valgfri) | Angiv tenant-ID'et fra trin 3 for at knytte tokenanmodninger til projektets mappe. Lad den være udeladt for at bruge den aktive CLI-mappe. |

Det er alt for de fleste lektioner! Notebooks godkendes automatisk via din `az login` session.

### Trin 5: Installér Python-afhængigheder

```bash
pip install -r requirements.txt
```

Kør dette i det virtuelle miljø, du oprettede tidligere, og vælg derefter miljøet som notebookens Jupyter-kernel.

### Kontrollér din opsætning

- [ ] Kør `az account show` i kernelens miljø. Kontrollér `tenantId` og abonnementet `id` mod den mappe og det abonnement, der vises for Foundry-projektet i Azure-portalen.
- [ ] Kør `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Et tidsstempel betyder, at Entra har udstedt et Foundry-token; forespørgslen undlader at udskrive selve tokenet. Dette tester **ikke** projekttilladelser.
- [ ] Åbn abonnementets Foundry-ressource og -projekt. Sammenlign projektets **Overview → Project endpoint** med `AZURE_AI_PROJECT_ENDPOINT` i din `.env`, inklusive kontoens værtsnavn og `/api/projects/<project-name>`. Kontrollér udrulningsnavnet i samme projekt. URL'en alene identificerer ikke abonnementet eller tenanten.
- [ ] Efter `az login`, `az account set` eller en redigering af `.env` skal du genstarte Jupyter-kernelen og derefter køre notebooken fra den første celle. Den indledende kontrol undersøger konfigurationen og hentning af token; den første agentkørsel kontrollerer adgangen til tjenesten. Del ikke tokens eller kontooplysninger uden sløring, når du beder om hjælp.

## Valgfri opsætning: Foundry IQ (Azure AI Search; lektion 5 og 16)

Lektion 5 og 16 bruger som standard en **vidensbase i hukommelsen** . Lektion 5 kontakter aldrig en søgetjeneste. Lektion 16 skifter kun til et eksisterende indeks, når **både** `AZURE_SEARCH_SERVICE_ENDPOINT` og `AZURE_SEARCH_API_KEY` er angivet. Den forespørger kun indekset, så brug en **forespørgselsnøgle**, ikke en administratornøgle. Se [forudsætningerne for lektion 16](../16-deploying-scalable-agents/README.md#prerequisites) for indeksfelterne.

RBAC-trinnene nedenfor gælder for den separate vejledning til oprettelse af indekser og din egen kode. Spring dem over for lektionernes notebooks; de aktiverer ikke nøglefri Search i lektion 16.

1. **Aktivér rollebaseret adgang** på din søgetjeneste:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tildel dig selv de nødvendige roller** (opret/indlæs indekser og forespørg):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Tilføj endpointet** til din `.env` fil:

| Variabel | Hvor du finder den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → din **Azure AI Search** -ressource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Til den valgfri integration i lektion 16: Azure-portalen → din søgetjeneste → **Settings** → **Keys** → **Manage query keys** |

> **Hvorfor nøglefri?** Administratornøgler giver fuld skriveadgang til din søgetjeneste og kan blive lækket via `.env` filer. Med RBAC bruges din `az login` identitet i stedet — det samme nøglefri Entra ID-mønster, som kursets notebooks bruger (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Opret forbindelse til Azure AI Search ved hjælp af roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [opsætningsvejledningen til Azure AI Search](./AzureSearch.md) for komplette eksempler på oprettelse af indekser i Python og .NET.

## Yderligere opsætning for notebooks, der kalder Azure OpenAI direkte

Azure OpenAI-varianten i lektion 2 og notesbogen med systemmeddelelser i lektion 6 kalder **Azure OpenAI** direkte i stedet for at gå gennem et Foundry-projekt. Angiv kun følgende variabler for eksempler, der bruger dem; de er ikke påkrævet for `*-python-agent-framework.ipynb`.

| Variabel | Hvor finder du den? |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI**-ressource → **Keys and Endpoint** → Endpoint (f.eks. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Navnet på din udrullede model (f.eks. `gpt-5-mini`), som understøtter Responses API |
| `AZURE_OPENAI_API_KEY` | Valgfrit — kun hvis du bruger nøglebaseret godkendelse i stedet for `az login` / Entra ID |

> Responses API bruger det stabile `/openai/v1/`-endpoint, så der kræves ikke noget `api-version`. Log på med `az login` for at bruge nøglefri Entra ID-godkendelse.

## Alternativ udbyder: MiniMax (kompatibel med OpenAI)

[MiniMax](https://platform.minimaxi.com/) leverer modeller med stor kontekst (op til 204K tokens) via et OpenAI-kompatibelt API. Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med ethvert OpenAI-kompatibelt endpoint, kan du bruge MiniMax som en direkte erstatning i lektioner, der bruger `OpenAIChatClient`.

Føj disse variabler til din `.env`-fil:

| Variabel | Hvor finder du den? |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Brug `https://api.minimax.io/v1` (standardværdi) |
| `MINIMAX_MODEL_ID` | Modelnavn, der skal bruges (f.eks. `MiniMax-M3`) |

**Eksempelmodeller**: `MiniMax-M3` (anbefalet), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (hurtigere svar). Modelnavne og tilgængelighed kan ændre sig over tid, og adgang til en given model kan afhænge af din konto.

Kodeeksemplerne, der bruger `OpenAIChatClient` (f.eks. arbejdsgangen til hotelbooking i lektion 14), registrerer og bruger automatisk din MiniMax-konfiguration, når `MINIMAX_API_KEY` er angivet.

## Alternativ udbyder: Novita AI (kompatibel med OpenAI)

[Novita AI](https://novita.ai/llm-api) leverer et OpenAI-kompatibelt API til open source- og frontier-LLM'er (DeepSeek, Llama, Qwen m.fl.). Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med ethvert OpenAI-kompatibelt endpoint, kan du bruge Novita AI som en direkte erstatning for Azure OpenAI eller OpenAI.

Føj disse variabler til din `.env`-fil:

| Variabel | Hvor finder du den? |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Brug `https://api.novita.ai/openai/v1` (standardværdi) |
| `NOVITA_MODEL_ID` | Modelnavn, der skal bruges (f.eks. `moonshotai/kimi-k3`) |

**Eksempelmodeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI er også vært for mange andre open source-modelserier (Llama, Qwen, GLM m.fl.) — se [Novita AI-modelbiblioteket](https://novita.ai/llm-api) for den aktuelle liste over tilgængelige modeller og deres model-id'er.

De aktuelle eksempler bruger ikke automatisk `NOVITA_*`-variabler. Hvis du vil bruge Novita AI, skal du angive disse værdier eksplicit, når du opretter `OpenAIChatClient` i det eksempel, du kører.

## Alternativ udbyder: Foundry Local (kør modeller på enheden)

[Foundry Local](https://foundrylocal.ai) er et letvægtsruntime, der downloader, administrerer og betjener sprogmodeller **udelukkende på din egen maskine** via et OpenAI-kompatibelt API — ingen sky kræves.

Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med ethvert OpenAI-kompatibelt endpoint, er Foundry Local et direkte lokalt alternativ til Azure OpenAI.

**1. Installer Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download og kør en model** (dette starter også den lokale tjeneste):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installer Python-SDK'et**, der bruges til at indlæse modellen og starte det lokale endpoint:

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

> **Bemærk:** Foundry Local eksponerer et OpenAI-kompatibelt **Chat Completions**-endpoint. Brug det til lokal udvikling og scenarier uden internetforbindelse. Hvis du vil bruge det fulde funktionssæt i **Responses API** (tilstandsbevarende samtaler osv.), skal du bruge Azure OpenAI eller et Microsoft Foundry-projekt.

## Yderligere opsætning til lektion 8 (arbejdsgang med Bing-grounding)

Eksemplet på betinget arbejdsgang i lektion 8 bruger **Grounding with Bing Search**. Det kræver en separat, betalt Bing-ressource, der er forbundet med dit Foundry-projekt, samt en modeludrulning, der understøtter værktøjet. Bed en projektadministrator om at klargøre og forbinde ressourcen; brugere af notesbogen behøver kun tilladelse til at bruge den eksisterende projektforbindelse. Se [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) for de aktuelle opsætningstrin.

Angiv denne variabel i `.env`, hvis du planlægger at køre eksemplet:

| Variabel | Hvor finder du den? |
|----------|-----------------|
| `BING_CONNECTION_ID` | Åbn **Connections** i dit Foundry-projekt, vælg Bing Search-forbindelsen, og kopiér dens fulde projektforbindelses-id. Se [vejledningen til opsætning af Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Fejlfinding

### “Authentication failed against tenant” eller AADSTS-fejl

Kontrollér projektets mappe, kør derefter `az login --tenant "<tenant-id>"`, og vælg abonnementet igen. Hvis du har angivet `AZURE_TENANT_ID`, skal det stemme overens. Gennemfør eventuelle interaktive MFA- eller samtykkeprompter. Hvis fejlen fortsætter, skal du bruge den specifikke AADSTS-kode til at diagnosticere den; oprettelse af en ny mappe giver ikke adgang til det eksisterende projekt.

### 401 eller 403 PermissionDenied

En **401** betyder som regel, at tjenesten ikke accepterede tokenet: kontrollér logon, tenant, projektets endpoint og tokenets målgruppe under [Bekræft din opsætning](#verify-your-setup). En **403** efter vellykket hentning af tokenet betyder som regel, at den indloggede principal mangler rollen **Foundry User** på projektet. Kontrollér den gældende tildeling, dens omfang og udbredelsestid, før du prøver igen. Et vellykket direkte Azure OpenAI-modelkald beviser ikke, at du har adgang til Foundry Agent Service.

### Terminalen virker, men notesbogen gør ikke

I VS Code skal du bruge **Select Kernel** til at vælge det Python-miljø, hvor du installerede `requirements.txt`. Kontrollér `import sys; print(sys.executable)` i notesbogen, hvis du er i tvivl. En lokal terminal, en fjernkerne og et Codespace kan hver have forskellige CLI-sessioner. Log på dér, hvor kernen kører, kontrollér, om forældede shellvariabler tilsidesætter `.env`, genstart kernen, og kør igen fra den første celle. Azure-kontoen i VS Code kan være en anden end `az account show`; disse notesbøger bruger bevidst sidstnævnte.

Hvis et andet eksempel bruger `DefaultAzureCredential`, kan [dets legitimationskæde](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) vælge en miljøkonfigureret tjenesteprincipal, en administreret identitet eller en cachelagret VS Code-identitet før CLI'en. Kontrollér, hvilken identitet der har projekttildelingen. Brug `AzureCliCredential` til en lokal øvelse baseret på CLI i stedet for at tildele tilladelser til en utilsigtet identitet.

### Logonvinduet fejler i Windows eller kan ikke åbnes eksternt

Prøv browserlogon ved fejl med Windows Web Account Manager (WAM): kør `az config set core.enable_broker_on_windows=false` og derefter `az login --tenant "<tenant-id>"`. Sæt indstillingen tilbage til `true` for at genaktivere WAM. Kør `az login --tenant "<tenant-id>" --use-device-code` **i den eksterne terminal**, og følg vejledningen, hvis du bruger Codespaces, SSH eller et andet miljø uden en browser. Se [interaktivt logon med Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fejl ved bekræftelse af SSL-certifikat på macOS

Hvis du bruger macOS og støder på en fejl som denne:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dette er et kendt problem med Python på macOS, hvor systemets SSL-certifikater ikke automatisk betragtes som betroede. Prøv følgende løsninger i rækkefølge:

**Mulighed 1: Kør Pythons script til installation af certifikater (anbefalet)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Mulighed 2: Installer og brug `truststore`**

```bash
pip install truststore
```

Tilføj derefter følgende øverst i din notesbog eller dit script, før du foretager netværkskald:

```python
import truststore
truststore.inject_into_ssl()
```

## Kørt fast?

Hvis du har problemer med at køre denne opsætning, kan du hoppe ind på vores <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">oprette en sag</a>.

## Næste lektion

Du er nu klar til at køre koden til dette kursus. God fornøjelse med at lære mere om AI-agenternes verden! 

[Introduktion til AI-agenter og anvendelsesområder for agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->