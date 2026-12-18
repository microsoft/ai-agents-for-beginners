# Opsætning af kurset

## Introduktion

Denne lektion gennemgår, hvordan du kører kursets kodeeksempler.

## Deltag med andre kursister, og få hjælp

Før du begynder at klone dit repo, skal du deltage i [Discord-kanalen AI Agents For Beginners](https://aka.ms/ai-agents/discord) for at få hjælp til opsætningen, stille spørgsmål om kurset eller komme i kontakt med andre kursister.

## Klon eller fork dette repo

Start med at klone eller forke GitHub-repoet. Så får du din egen version af kursusmaterialet, hvor du kan køre, teste og tilpasse koden!

Det kan du gøre ved at klikke på linket til <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">at forke repoet</a>

Du bør nu have din egen forkede version af dette kursus på følgende link:

![Forket repo](../../../translated_images/da/forked-repo.33f27ca1901baa6a.webp)

### Overfladisk kloning (anbefales til workshop / Codespaces)

  >Hele repoet kan være stort (~3 GB) når du downloader hele historikken og alle filerne. Hvis du kun deltager i workshoppen eller kun har brug for nogle få lektionsmapper, fylder en overfladisk kloning (eller en sparsom kloning) meget mindre.

#### Hurtig overfladisk kloning — minimal historik, alle filer

Erstat `<your-username>` i kommandoerne nedenfor med URL'en til din fork (eller upstream-URL'en, hvis du foretrækker det).

Klon kun den seneste commit-historik (lille download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Klon en bestemt gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delvis (sparsom) kloning — minimale blobs og kun udvalgte mapper

Dette bruger delvis kloning og sparse-checkout (kræver Git 2.25+; en moderne Git-version med understøttelse af delvis kloning anbefales):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå ind i repoets mappe:

```bash
cd ai-agents-for-beginners
```

Angiv derefter, hvilke mapper du vil have (eksemplet nedenfor viser to mapper):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Når du har klonet og kontrolleret filerne, kan du frigøre plads, hvis du kun har brug for filerne (ingen Git-historik), ved at slette repoets metadata (💀uigenkaldeligt — du mister al Git-funktionalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Brug af GitHub Codespaces (anbefales for at undgå store lokale downloads)

- Opret et nyt Codespace for dette repo via [GitHub-brugergrænsefladen](https://github.com/codespaces).  

- Kør en af de overfladiske eller sparsomme kloningskommandoer ovenfor i terminalen i det nyoprettede Codespace/for kun at hente de lektionsmapper, du har brug for, til Codespace-arbejdsområdet.
- Valgfrit: Fjern .git efter kloning i Codespaces for at frigøre ekstra plads (se fjernelseskommandoerne ovenfor).
- Bemærk: Hvis du foretrækker at åbne repoet direkte i Codespaces (uden en ekstra kloning), skal du være opmærksom på, at Codespaces opretter devcontainer-miljøet og stadig kan klargøre mere, end du har brug for.

#### Tip

- Erstat altid klonings-URL'en med URL'en til din fork, hvis du vil redigere/og committe.
- Hvis du senere får brug for mere historik eller flere filer, kan du hente dem eller justere sparse-checkout, så yderligere mapper medtages.

## Kør koden

Dette kursus indeholder en række Jupyter-notesbøger, som du kan køre for at få praktisk erfaring med at bygge AI-agenter.

Foundry-notesbøgerne bruger **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sender forespørgsler til **Responses API i dit Foundry-projekt**. Agenten og dens Python-værktøjer kører i kernen; et kald til `as_agent()` publicerer ikke en hostet agent.

Instruktionerne nedenfor gælder for `*-python-agent-framework.ipynb` notesbøgerne. Andre Python-eksempler, herunder de separate Azure OpenAI- og lokale model-notesbøger, har deres egne forudsætninger.

## Krav

- Python 3.12+
  - **BEMÆRK**: Hvis du ikke har Python 3.12 installeret, skal du installere det. Opret derefter dit venv med python3.12 for at sikre, at de korrekte versioner installeres fra requirements.txt-filen.
  
    >Eksempel

    Opret en mappe til Python venv:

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

- .NET 10+: Sørg for at installere [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere til kodeeksemplerne, der bruger .NET. Kontrollér derefter den installerede .NET SDK-version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Påkrævet til godkendelse. Installer fra [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — Giver adgang til Microsoft Foundry og Microsoft Foundry Agent Service.
- **Microsoft Foundry-projekt** — Et projekt med en udrullet model (f.eks. `gpt-5-mini`). Se [Trin 1](#step-1-create-a-microsoft-foundry-project) nedenfor.

Vi har inkluderet en `requirements.txt` fil i roden af dette repo, som indeholder alle de nødvendige Python-pakker til at køre kodeeksemplerne.

Du kan installere dem ved at køre følgende kommando i terminalen fra repoets rodmappe:

```bash
pip install -r requirements.txt
```

Vi anbefaler, at du opretter et virtuelt Python-miljø for at undgå konflikter og problemer.

## Opsæt VSCode

Sørg for, at du bruger den rigtige version af Python i VSCode.

![billede](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurer Microsoft Foundry og Microsoft Foundry Agent Service

### Trin 1: Opret et Microsoft Foundry-projekt

Du skal bruge et Microsoft Foundry **projekt** med en udrullet model for at køre notesbøgerne. Hvis du allerede har adgang til et, kan du gå videre til trin 2. Ellers skal du oprette projektet i den aktuelle Microsoft Foundry-oplevelse; et hub er ikke nødvendigt.

1. Gå til [ai.azure.com](https://ai.azure.com) og log på med din Azure-konto.
2. Vælg **Opret projekt** og følg anvisningerne for at oprette dit projekt.
3. Gå til **Build** → **Models**, i projektet, vælg en understøttet model, og udrul den.

### Trin 2: Hent projektets endpoint og modeludrulningens navn

Fra dit projekt i Microsoft Foundry-portalen:

- **Projektets endpoint** — Gå til siden **Oversigt** og kopiér endpoint-URL'en.

![Projektets forbindelsesstreng](../../../translated_images/da/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modeludrulningens navn** — Gå til **Build** → **Models**, vælg den udrullede model, og notér dens udrulningsnavn.

### Trin 3: Log på Azure med `az login`

Kør `az login` i en terminal **på den maskine eller i det Codespace, der kører din Jupyter-kerne**. Vælg det abonnement, der indeholder projektet fra trin 1.

#### Personlige Microsoft-konti

En personlig Microsoft-konto (såsom `@hotmail.com` eller `@outlook.com`) med et gratis Azure-abonnement eller et abonnement med betaling efter forbrug kan bruge disse notesbøger. Du **behøver ikke** en arbejds- eller skolekonto eller en ny tenant. Dit abonnement er allerede knyttet til en Microsoft Entra-tenant, ofte kaldet **Standardmappe**. Du skal stadig have en tilgængelig modeludrulning og kvote; modelkald kan medføre omkostninger.

Skift til den mappe, der indeholder dit abonnement, i Azure-portalen, og kopiér **Microsoft Entra ID → Oversigt → Tenant-ID**. Hvis CLI allerede har valgt det rigtige abonnement, giver `az account show --query tenantId -o tsv` det samme ID. Erstat pladsholderne nedenfor (inklusive vinkelparenteserne):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Hvorfor `az login`?** Disse notesbøger bruger `AzureCliCredential` så de bruger den CLI-identitet, du valgte, og ikke en anden konto, som din editor har cachelagret. Der kræves ingen model-API-nøgle. Normalt skal du ikke **ikke** angive `--scope`: SDK'et anmoder om et token til tjenesten. Hvis CLI'en udtrykkeligt beder dig om at logge på igen for Foundry-målgruppen, skal du bruge `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behold `https://` præfikset.

#### Giv kursisten adgang til projektet

Hvis du vil køre disse notesbøger mod en eksisterende udrulning, skal du bruge **Foundry User** (tidligere **Azure AI User**) på **Foundry-projektet**, eller tilsvarende dataadgangstilladelser, der er nedarvet fra den overordnede ressource. Denne rolle understøtter projektslutninger og opbygning af agenter. Tilladelse til at få vist eller administrere Azure-ressourcen giver ikke i sig selv adgang til dataplansfunktioner. Oprettelse af et projekt og udrulning af en model i trin 1 er separate administrative opgaver.

I projektets **Adgangskontrol (IAM)**, skal du kontrollere kursistens adgang, før du tilføjer en rolle. Bed om nødvendigt en person med tilladelse til at tildele roller på det pågældende niveau (for eksempel en **Owner** på det niveau) om at køre følgende kommando. Brug kursistens **brugerobjekt-id i projektets tenant**, ikke vedkommendes e-mail, tenant-id eller abonnements-id. Kursisten kan hente det efter at være logget på med `az ad signed-in-user show --query id -o tsv`. Kopiér projektets fulde Azure **ressource-id** (der slutter med `/accounts/<account>/projects/<project>`) fra egenskaberne i portalen; det er **ikke** HTTPS-endpointet.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dette er det stabile rolle-id, der anbefales i [Microsoft Learn: rollebaseret adgangskontrol for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Det kan tage et par minutter, før en ny tildeling træder i kraft.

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

| Variabel | Hvor finder du den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → dit projekt → siden **Oversigt** side |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Build** → **Models** → navnet på din udrullede models udrulning |
| `AZURE_TENANT_ID` (valgfrit) | Angiv tenant-id'et fra trin 3 for at rette tokenanmodninger mod projektets mappe. Lad feltet være tomt for at bruge den aktive CLI-mappe. |

Det er alt, hvad der kræves til de fleste lektioner! Notesbøgerne godkender automatisk via din `az login` session.

### Trin 5: Installer Python-afhængigheder

```bash
pip install -r requirements.txt
```

Kør dette i det virtuelle miljø, du oprettede tidligere, og vælg derefter dette miljø som notesbogens Jupyter-kerne.

### Kontrollér opsætningen

- [ ] Kør `az account show` i kernens miljø. Kontrollér `tenantId` og abonnementet `id` i forhold til den mappe og det abonnement, der vises for Foundry-projektet i Azure-portalen.
- [ ] Kør `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Et tidsstempel betyder, at Entra har udstedt et Foundry-token; forespørgslen undgår at udskrive selve tokenet. Dette tester **ikke** projekttilladelser.
- [ ] Åbn abonnementets Foundry-ressource og projekt. Sammenlign dets **Oversigt → Projektendpoint** med `AZURE_AI_PROJECT_ENDPOINT` i din `.env`, herunder kontoværtsnavnet og `/api/projects/<project-name>`. Kontrollér udrulningsnavnet i det samme projekt. URL'en alene identificerer ikke abonnementet eller tenanten.
- [ ] Efter `az login`, `az account set` eller en `.env` ændring skal du genstarte Jupyter-kernen og derefter køre notesbogen fra den første celle. Forhåndskontrollen kontrollerer konfigurationen og hentning af token; den første agentkørsel kontrollerer tjenesteadgang. Del ikke tokens eller uredigerede kontooplysninger, når du beder om hjælp.

## Valgfri opsætning: Foundry IQ (Azure AI Search; lektion 5 og 16)

Lektion 5 og 16 bruger som standard en **vidensbase i hukommelsen** Lektion 5 opretter aldrig forbindelse til en Search-tjeneste. Lektion 16 skifter kun til et eksisterende indeks, når både **både** `AZURE_SEARCH_SERVICE_ENDPOINT` og `AZURE_SEARCH_API_KEY` er angivet. Den forespørger kun indekset, så brug en **forespørgselsnøgle**, ikke en administratornøgle. Se [forudsætningerne for lektion 16](../16-deploying-scalable-agents/README.md#prerequisites) for indeksfelterne.

RBAC-trinnene nedenfor gælder den separate vejledning til oprettelse af indeks og din egen kode. Spring dem over for lektionsnotebøgerne; de aktiverer ikke nøglefri Search i lektion 16.

1. **Aktivér rollebaseret adgang** på din Search-tjeneste:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tildel dig selv de nødvendige roller** (oprette/indekser samt indlæse og forespørge på dem):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Føj endpointet** til din `.env` fil:

| Variabel | Hvor finder du den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → din **Azure AI Search** ressource → **Oversigt** → URL |
| `AZURE_SEARCH_API_KEY` | Til den valgfrie integration i lektion 16: Azure-portalen → din Search-tjeneste → **Indstillinger** → **Nøgler** → **Administrer forespørgselsnøgler** |

> **Hvorfor nøglefri adgang?** Administrationsnøgler giver fuld skriveadgang til din Search-tjeneste og kan lække via `.env` filer. Med RBAC bruges din `az login` identitet i stedet — samme nøglefri Entra ID-mønster, som kursusnotebøgerne bruger (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Opret forbindelse til Azure AI Search med roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [opsætningsvejledningen til Azure AI Search](./AzureSearch.md) for komplette eksempler på oprettelse af indeks i Python og .NET.

## Yderligere opsætning af notesbøger, der kalder Azure OpenAI direkte

Varianten til Azure OpenAI i lektion 2 og notesbogen med systemmeddelelser i lektion 6 kalder **Azure OpenAI** direkte i stedet for at gå gennem et Foundry-projekt. Angiv kun følgende variabler for eksempler, der bruger dem; de er ikke påkrævet for `*-python-agent-framework.ipynb`.

| Variabel | Hvor du finder den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI** ressource → **Nøgler og slutpunkt** → Slutpunkt (f.eks. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Navnet på din udrullede model (f.eks. `gpt-5-mini`) der understøtter Responses API |
| `AZURE_OPENAI_API_KEY` | Valgfrit — kun hvis du bruger nøglebaseret godkendelse i stedet for `az login` / Entra ID |

> Responses API bruger det stabile `/openai/v1/` slutpunkt, så ingen `api-version` er påkrævet. Log ind med `az login` for at bruge nøglefri Entra ID-godkendelse.

## Alternativ udbyder: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) tilbyder modeller med stor kontekst (op til 204 K tokens) via et OpenAI-kompatibelt API. Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med ethvert OpenAI-kompatibelt slutpunkt, kan du bruge MiniMax som et direkte alternativ til lektioner, der bruger `OpenAIChatClient`.

Føj disse variabler til din `.env` fil:

| Variabel | Hvor du finder den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax-platformen](https://platform.minimaxi.com/) → API-nøgler |
| `MINIMAX_BASE_URL` | Brug `https://api.minimax.io/v1` (standardværdien) |
| `MINIMAX_MODEL_ID` | Modelnavn, der skal bruges (f.eks. `MiniMax-M3`) |

**Eksempelmodeller**: `MiniMax-M3` (anbefalet), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (hurtigere svar). Modelnavne og tilgængelighed kan ændre sig over tid, og adgang til en given model kan afhænge af din konto.

Kodeeksemplerne, der bruger `OpenAIChatClient` (f.eks. hotelbookingsarbejdsgangen i lektion 14) registrerer og bruger automatisk din MiniMax-konfiguration, når `MINIMAX_API_KEY` er angivet.

## Alternativ udbyder: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tilbyder et OpenAI-kompatibelt API til open source-modeller og avancerede LLM'er (DeepSeek, Llama, Qwen og flere). Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med ethvert OpenAI-kompatibelt slutpunkt, kan du bruge Novita AI som et direkte alternativ til Azure OpenAI eller OpenAI.

Føj disse variabler til din `.env` fil:

| Variabel | Hvor du finder den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI-dashboardet](https://novita.ai/settings/key-management) → API-nøgler |
| `NOVITA_BASE_URL` | Brug `https://api.novita.ai/openai/v1` (standardværdien) |
| `NOVITA_MODEL_ID` | Modelnavn, der skal bruges (f.eks. `moonshotai/kimi-k3`) |

**Eksempelmodeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI hoster også mange andre open source-modelfamilier (Llama, Qwen, GLM og flere) — se [Novita AIs modelbibliotek](https://novita.ai/llm-api) for den aktuelle liste over tilgængelige modeller og deres model-id'er.

De aktuelle eksempler bruger ikke automatisk `NOVITA_*` variabler. Hvis du vil bruge Novita AI, skal du angive disse værdier eksplicit, når du opretter `OpenAIChatClient` i det eksempel, du kører.

## Alternativ udbyder: Foundry Local (Kør modeller på enheden)

[Foundry Local](https://foundrylocal.ai) er et letvægtsruntime, der downloader, administrerer og leverer sprogmodeller **helt på din egen maskine** via et OpenAI-kompatibelt API — ingen cloud er påkrævet.

Da Microsoft Agent Frameworks `OpenAIChatClient` fungerer med ethvert OpenAI-kompatibelt slutpunkt, er Foundry Local et direkte lokalt alternativ til Azure OpenAI.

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

**3. Installer Python SDK'et** som bruges til at indlæse modellen og starte det lokale slutpunkt:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Forbind Microsoft Agent Framework med din lokale model:**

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

> **Bemærk:** Foundry Local stiller et OpenAI-kompatibelt **Chat Completions** slutpunkt til rådighed. Brug det til lokal udvikling og offline-scenarier. Hvis du vil bruge hele funktionssættet i **Responses API** funktioner (tilstandsfyldte samtaler osv.), skal du bruge Azure OpenAI eller et Microsoft Foundry-projekt.

## Yderligere konfiguration til lektion 8 (Arbejdsgang med Bing Grounding)

Eksemplet på betinget arbejdsgang i lektion 8 bruger **Grounding med Bing Search**. Det kræver en separat, betalt Bing-ressource, der er tilknyttet dit Foundry-projekt, samt en modeludrulning, der understøtter værktøjet. Bed en projektadministrator om at klargøre og tilknytte ressourcen; notebook-brugere behøver kun tilladelse til at bruge den eksisterende projekttilknytning. Se [Grounding-agenter med Bing Search-værktøjer](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) for de aktuelle konfigurationstrin.

Angiv denne variabel i `.env` hvis du planlægger at køre eksemplet:

| Variabel | Hvor du finder den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Åbn **Forbindelser**, i dit Foundry-projekt, vælg Bing Search-forbindelsen, og kopiér dens fulde projektforbindelses-id. Se [vejledningen til konfiguration af Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Fejlfinding

### »Godkendelse mislykkedes mod tenant« eller AADSTS-fejl

Kontrollér projektets mappe, og kør derefter `az login --tenant "<tenant-id>"` og vælg dets abonnement igen. Hvis du har angivet `AZURE_TENANT_ID`, skal værdien stemme overens. Gennemfør eventuelle interaktive MFA- eller samtykkeprompter. Hvis fejlen fortsætter, skal du bruge den specifikke AADSTS-kode til at diagnosticere den; oprettelse af en ny mappe giver ikke adgang til det eksisterende projekt.

### 401- eller 403-fejlen PermissionDenied

En **401** betyder normalt, at tjenesten ikke accepterede tokenet: kontrollér logon, tenant, projektets slutpunkt og tokenets målgruppe i [Bekræft din konfiguration](#verify-your-setup). En **403** efter vellykket hentning af tokenet betyder normalt, at den indloggede identitet mangler rollen **Foundry User** på det pågældende projekt. Kontrollér den effektive tildeling, omfanget og udbredelsestiden, før du prøver igen. Et vellykket direkte Azure OpenAI-modelkald beviser ikke, at du har adgang til Foundry Agent Service.

### Terminalen virker, men notesbogen gør ikke

I VS Code skal du bruge **Vælg kerne** til at vælge det Python-miljø, hvor du installerede `requirements.txt`. Kontrollér `import sys; print(sys.executable)` i notesbogen, hvis du er i tvivl. En lokal terminal, en ekstern kerne og et Codespace kan hver have forskellige CLI-sessioner. Log ind dér, hvor kernen kører, kontrollér, om gamle shell-variabler tilsidesætter `.env`, genstart kernen, og kør igen fra den første celle. Azure-kontoen i VS Code kan være en anden end `az account show`; disse notesbøger bruger bevidst sidstnævnte.

Hvis et andet eksempel bruger `DefaultAzureCredential`, [dens legitimationskæde](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) kan den vælge en tjenesteprincipal, administreret identitet eller cachelagret VS Code-identitet, der er konfigureret i miljøet, før CLI'en. Kontrollér, hvilken identitet der har projekttildelingen. Brug `AzureCliCredential` til en lokal øvelse, der er baseret på CLI'en, i stedet for at tildele tilladelser til en utilsigtet identitet.

### Logonvinduet fejler på Windows eller kan ikke åbnes eksternt

Hvis du får en fejl med Windows Web Account Manager (WAM) kan du prøve at logge ind via browseren: kør `az config set core.enable_broker_on_windows=false`, og derefter `az login --tenant "<tenant-id>"`. Sæt indstillingen tilbage til `true` for at gendanne WAM. I Codespaces, via SSH eller i et andet miljø uden browser skal du køre `az login --tenant "<tenant-id>" --use-device-code` **i den eksterne terminal** og følge vejledningen. Se [interaktivt Azure CLI-logon](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fejl ved bekræftelse af SSL-certifikat på macOS

Hvis du bruger macOS og støder på en fejl som:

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

## Gået i stå?

Hvis du har problemer med at køre denne konfiguration, kan du besøge vores <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">oprette et issue</a>.

## Næste lektion

Du er nu klar til at køre kursets kode. God fornøjelse med at lære mere om AI-agenternes verden! 

[Introduktion til AI-agenter og anvendelsesmuligheder for agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->