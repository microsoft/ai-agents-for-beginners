# Oppsett av kurset

## Introduksjon

Denne leksjonen tar for seg hvordan du kjører kodeeksemplene i dette kurset.

## Bli med andre kursdeltakere og få hjelp

Før du begynner å klone repoet ditt, kan du bli med i [Discord-kanalen for AI Agents For Beginners](https://aka.ms/ai-agents/discord) for å få hjelp med oppsettet, stille spørsmål om kurset eller komme i kontakt med andre kursdeltakere.

## Klon eller forking av dette repoet

Begynn med å klone eller forke GitHub-repositoriet. Da får du din egen versjon av kursmaterialet, slik at du kan kjøre, teste og tilpasse koden!

Dette gjør du ved å klikke på lenken for å <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forke repoet</a>

Nå skal du ha din egen forkede versjon av dette kurset på følgende lenke:

![Forket repo](../../../translated_images/no/forked-repo.33f27ca1901baa6a.webp)

### Grunn kloning (anbefalt for workshop / Codespaces)

  >Hele repositoriet kan være stort (~3 GB) når du laster ned all historikk og alle filer. Hvis du bare deltar på workshopen eller trenger noen få leksjonsmapper, laster en grunn kloning (eller en delvis kloning) ned mye mindre.

#### Rask grunn kloning — minimal historikk, alle filer

Erstatt `<your-username>` i kommandoene nedenfor med URL-en til forken din (eller URL-en til det opprinnelige repoet hvis du foretrekker det).

Slik kloner du bare den nyeste commit-historikken (liten nedlasting):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Slik kloner du en bestemt gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delvis (sparsom) kloning — minimale blobs + bare utvalgte mapper

Dette bruker delvis kloning og sparse-checkout (krever Git 2.25+; en moderne Git-versjon med støtte for delvis kloning anbefales):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå inn i repo-mappen:

```bash
cd ai-agents-for-beginners
```

Angi deretter hvilke mapper du vil ha (eksempelet nedenfor viser to mapper):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Når du har klonet og bekreftet filene, kan du slette metadataene for repositoriet hvis du bare trenger filene og vil frigjøre plass (ingen Git-historikk): (💀irreversibelt — du mister all Git-funksjonalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Bruke GitHub Codespaces (anbefalt for å unngå store lokale nedlastinger)

- Opprett et nytt Codespace for dette repoet via [GitHub-grensesnittet](https://github.com/codespaces).  

- Kjør en av kommandoene for grunn eller delvis kloning ovenfor i terminalen til det nyopprettede Codespace-miljøet, slik at bare leksjonsmappene du trenger, hentes inn i Codespace-arbeidsområdet.
- Valgfritt: Etter kloning i Codespaces kan du fjerne .git for å frigjøre ekstra plass (se kommandoene for fjerning ovenfor).
- Merk: Hvis du foretrekker å åpne repoet direkte i Codespaces (uten en ekstra kloning), må du være klar over at Codespaces oppretter devcontainer-miljøet og kanskje likevel klargjør mer enn du trenger.

#### Tips

- Erstatt alltid klonings-URL-en med URL-en til forken din hvis du vil redigere eller committe.
- Hvis du senere trenger mer historikk eller flere filer, kan du hente dem eller justere sparse-checkout slik at flere mapper inkluderes.

## Kjøre koden

Dette kurset tilbyr en rekke Jupyter-notatbøker som du kan kjøre for å få praktisk erfaring med å bygge AI-agenter.

Foundry-notatbøkene bruker **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sender forespørsler til **Responses API i Foundry-prosjektet ditt**. Agenten og Python-verktøyene kjører i kjernen; et kall til `as_agent()` publiserer ikke en agent som en vertstjeneste.

Instruksjonene nedenfor gjelder notatbøkene for `*-python-agent-framework.ipynb`. Andre Python-eksempler, inkludert de separate notatbøkene for Azure OpenAI og lokale modeller, har egne forutsetninger.

## Krav

- Python 3.12+
  - **MERK**: Hvis du ikke har Python 3.12 installert, må du sørge for å installere det. Opprett deretter det virtuelle miljøet med python3.12 for å sikre at de riktige versjonene installeres fra requirements.txt-filen.
  
    >Eksempel

    Opprett en mappe for Python-virtuelle miljøet:

    ```bash
    python -m venv venv
    ```

    Aktiver deretter det virtuelle miljøet for:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: For kodeeksemplene som bruker .NET, må du sørge for å installere [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere. Kontroller deretter hvilken versjon av .NET SDK som er installert:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Kreves for autentisering. Installer fra [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — Gir tilgang til Microsoft Foundry og Microsoft Foundry Agent Service.
- **Microsoft Foundry-prosjekt** — Et prosjekt med en utrullet modell (f.eks. `gpt-5-mini`). Se [trinn 1](#step-1-create-a-microsoft-foundry-project) nedenfor.

Vi har inkludert en `requirements.txt`-fil i roten av dette repositoriet som inneholder alle Python-pakkene som kreves for å kjøre kodeeksemplene.

Du kan installere dem ved å kjøre følgende kommando i terminalen fra roten av repositoriet:

```bash
pip install -r requirements.txt
```

Vi anbefaler at du oppretter et virtuelt Python-miljø for å unngå konflikter og problemer.

## Konfigurer VSCode

Kontroller at du bruker riktig Python-versjon i VSCode.

![bilde](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurer Microsoft Foundry og Microsoft Foundry Agent Service

### Trinn 1: Opprett et Microsoft Foundry-prosjekt

Du trenger et Microsoft Foundry-**prosjekt** med en utrullet modell for å kjøre notatbøkene. Hvis du allerede har tilgang til et, hopper du til trinn 2. Hvis ikke, oppretter du prosjektet i den gjeldende Microsoft Foundry-opplevelsen; du trenger ikke et hub.

1. Gå til [ai.azure.com](https://ai.azure.com) og logg på med Azure-kontoen din.
2. Velg **Create project** og følg instruksjonene for å opprette prosjektet.
3. Gå til **Build** → **Models** i prosjektet, velg en støttet modell og rull den ut.

### Trinn 2: Hent prosjektendepunktet og navnet på modellutrullingen

Fra prosjektet ditt i Microsoft Foundry-portalen:

- **Prosjektendepunkt** — Gå til **Overview**-siden og kopier endepunkt-URL-en.

![Prosjekttilkoblingsstreng](../../../translated_images/no/project-endpoint.8cf04c9975bbfbf1.webp)

- **Navn på modellutrulling** — Gå til **Build** → **Models**, velg den utrullede modellen og noter navnet på utrullingen.

### Trinn 3: Logg på Azure med `az login`

Kjør `az login` i en terminal **på maskinen eller i Codespace-miljøet der Jupyter-kjernen kjører**. Velg abonnementet som inneholder prosjektet fra trinn 1.

#### Personlige Microsoft-kontoer

Du kan bruke disse notatbøkene med en personlig Microsoft-konto (for eksempel `@hotmail.com` eller `@outlook.com`) som har et gratis Azure-abonnement eller et forbruksbasert abonnement. Du **trenger ikke** en jobb- eller skolekonto eller en ny tenant. Abonnementet ditt er allerede knyttet til en Microsoft Entra-tenant, ofte kalt **Default Directory**. Du trenger fortsatt en tilgjengelig modellutrulling og kvote; modellkall kan medføre kostnader.

Bytt til katalogen som inneholder abonnementet ditt i Azure-portalen, og kopier **Microsoft Entra ID → Overview → Tenant ID**. Hvis CLI-en allerede har valgt riktig abonnement, gir `az account show --query tenantId -o tsv` samme ID. Erstatt plassholderne nedenfor (inkludert vinkelparentesene):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Hvorfor `az login`?** Disse notatbøkene bruker `AzureCliCredential`, slik at de bruker CLI-identiteten du valgte, ikke en annen konto som redigeringsprogrammet har bufret. Ingen API-nøkkel for modellen kreves. Vanligvis skal du **ikke** angi `--scope`: SDK-en ber tjenesten om et token. Hvis CLI-en uttrykkelig ber deg logge på igjen for Foundry-målgruppen, bruker du `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behold prefikset `https://`.

#### Gi kursdeltakeren tilgang til prosjektet

Hvis du vil kjøre disse notatbøkene mot en eksisterende utrulling, bruker du **Foundry User** (tidligere **Azure AI User**) på **Foundry-prosjektet**, eller tilsvarende dataplattillatelser som arves fra overordnet ressurs. Denne rollen gir støtte for inferens i prosjektet og bygging av agenter. Tillatelse til å vise eller administrere Azure-ressursen gir ikke i seg selv tilgang til dataplanet. Å opprette et prosjekt og rulle ut en modell i trinn 1 er separate administrative oppgaver.

Sjekk kursdeltakerens tilgang under **Access control (IAM)** i prosjektet før du legger til en rolle. Be om nødvendig noen med tillatelse til å tildele roller på dette omfanget (for eksempel en **Owner** der) om å kjøre følgende kommando. Bruk kursdeltakerens **brukerobjekt-ID i prosjektets tenant**, ikke e-postadressen, tenant-ID-en eller abonnements-ID-en. Kursdeltakeren kan hente den etter pålogging med `az ad signed-in-user show --query id -o tsv`. Kopier prosjektets fullstendige Azure-**ressurs-ID** (som slutter på `/accounts/<account>/projects/<project>`) fra egenskapene i portalen; det er **ikke** HTTPS-endepunktet.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dette er den stabile rolle-ID-en som anbefales i [Microsoft Learn: rollebasert tilgangskontroll for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Vent noen minutter til en ny rolletildeling trer i kraft.

### Trinn 4: Opprett `.env`-filen

Kopier eksempelfilen:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Åpne `.env` og fyll inn disse to verdiene:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → prosjektet ditt → **Overview**-siden |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Build** → **Models** → utrullingsnavnet til den utrullede modellen |
| `AZURE_TENANT_ID` (valgfritt) | Angi tenant-ID-en fra trinn 3 for å rette tokenforespørsler mot prosjektets katalog. La feltet stå tomt for å bruke den aktive CLI-katalogen. |

Det er alt du trenger for de fleste leksjonene! Notatbøkene autentiseres automatisk via `az login`-økten din.

### Trinn 5: Installer Python-avhengigheter

```bash
pip install -r requirements.txt
```

Kjør dette i det virtuelle miljøet du opprettet tidligere, og velg deretter dette miljøet som Jupyter-kjerne for notatboken.

### Bekreft oppsettet

- [ ] Kjør `az account show` i kjernens miljø. Kontroller `tenantId` og abonnementet `id` mot katalogen og abonnementet som vises for Foundry-prosjektet i Azure-portalen.
- [ ] Kjør `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Et tidsstempel betyr at Entra utstedte et Foundry-token; spørringen unngår å skrive ut selve tokenet. Dette tester **ikke** prosjekttillatelser.
- [ ] Åpne Foundry-ressursen og prosjektet i dette abonnementet. Sammenlign **Overview → Project endpoint** med `AZURE_AI_PROJECT_ENDPOINT` i `.env`, inkludert vertsnavnet for kontoen og `/api/projects/<project-name>`. Kontroller utrullingsnavnet i det samme prosjektet. URL-en alene identifiserer ikke abonnementet eller tenanten.
- [ ] Etter `az login`, `az account set` eller en redigering av `.env` starter du Jupyter-kjernen på nytt og kjører deretter notatboken fra den første cellen. Forhåndskontrollene bekrefter konfigurasjon og innhenting av token; den første agentkjøringen kontrollerer tilgang til tjenesten. Ikke del token eller kontoutdata uten sladding når du ber om hjelp.

## Valgfritt oppsett: Foundry IQ (Azure AI Search; leksjon 5 og 16)

Leksjon 5 og 16 bruker en **minnebasert kunnskapsbase** som standard. Leksjon 5 kontakter aldri en Search-tjeneste. Leksjon 16 bytter til en eksisterende indeks bare når **begge** `AZURE_SEARCH_SERVICE_ENDPOINT` og `AZURE_SEARCH_API_KEY` er angitt. Den spør bare mot indeksen, så bruk en **spørringsnøkkel**, ikke en administrasjonsnøkkel. Se [forutsetningene for leksjon 16](../16-deploying-scalable-agents/README.md#prerequisites) for indeksfeltene.

RBAC-trinnene nedenfor gjelder den separate veiledningen for oppretting av indekser og din egen kode. Hopp over dem for leksjonsnotatbøkene; de aktiverer ikke nøkkelfri Search i leksjon 16.

1. **Aktiver rollebasert tilgang** på søketjenesten:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tildel deg selv de nødvendige rollene** (opprette/laste inn indekser og utføre spørringer):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Legg til endepunktet** i `.env`-filen din:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → **Azure AI Search**-ressursen din → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | For den valgfrie integrasjonen med leksjon 16: Azure-portalen → søketjenesten din → **Settings** → **Keys** → **Manage query keys** |

> **Hvorfor nøkkelfritt?** Administrasjonsnøkler gir full skrivetilgang til søketjenesten din og kan lekke via `.env`-filer. Med RBAC brukes `az login`-identiteten din i stedet — det samme nøkkelfrie Entra ID-mønsteret som kursnotatbøkene bruker (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Koble til Azure AI Search ved hjelp av roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [oppsettveiledningen for Azure AI Search](./AzureSearch.md) for komplette eksempler på oppretting av indekser i Python og .NET.

## Ekstra oppsett for notatbøker som kaller Azure OpenAI direkte

Varianten med Azure OpenAI i leksjon 2 og notatboken med systemmeldinger i leksjon 6 kaller **Azure OpenAI** direkte i stedet for å gå via et Foundry-prosjekt. Angi bare følgende variabler for eksempler som bruker dem; de er ikke nødvendige for `*-python-agent-framework.ipynb`.

| Variabel | Hvor finner du den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI** ressurs → **Nøkler og endepunkt** → Endepunkt (f.eks. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Navnet på den distribuerte modellen din (f.eks. `gpt-5-mini`) som støtter Responses API |
| `AZURE_OPENAI_API_KEY` | Valgfritt – bare hvis du bruker nøkkelbasert autentisering i stedet for `az login` / Entra ID |

> Responses API bruker det stabile `/openai/v1/` endepunktet, så ingen `api-version` er nødvendig. Logg på med `az login` for å bruke nøkkelløs Entra ID-autentisering.

## Alternativ leverandør: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) tilbyr modeller med stor kontekstvindu (opptil 204K tokens) via et OpenAI-kompatibelt API. Siden Microsoft Agent Frameworks `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, kan du bruke MiniMax som et direkte alternativ i leksjoner som bruker `OpenAIChatClient`.

Legg til disse variablene i `.env` filen:

| Variabel | Hvor finner du den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax-plattformen](https://platform.minimaxi.com/) → API-nøkler |
| `MINIMAX_BASE_URL` | Bruk `https://api.minimax.io/v1` (standardverdien) |
| `MINIMAX_MODEL_ID` | Modellnavnet som skal brukes (f.eks. `MiniMax-M3`) |

**Eksempelmodeller**: `MiniMax-M3` (anbefalt), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (raskere svar). Modellnavn og tilgjengelighet kan endres over tid, og tilgang til en gitt modell kan avhenge av kontoen din.

Kodeeksemplene som bruker `OpenAIChatClient` (f.eks. arbeidsflyten for hotellbestilling i leksjon 14) vil automatisk oppdage og bruke MiniMax-konfigurasjonen din når `MINIMAX_API_KEY` er angitt.

## Alternativ leverandør: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tilbyr et OpenAI-kompatibelt API for åpen kildekode-LLM-er og avanserte LLM-er (DeepSeek, Llama, Qwen med flere). Siden Microsoft Agent Frameworks `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, kan du bruke Novita AI som et direkte alternativ til Azure OpenAI eller OpenAI.

Legg til disse variablene i `.env` filen:

| Variabel | Hvor finner du den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI-kontrollpanelet](https://novita.ai/settings/key-management) → API-nøkler |
| `NOVITA_BASE_URL` | Bruk `https://api.novita.ai/openai/v1` (standardverdien) |
| `NOVITA_MODEL_ID` | Modellnavnet som skal brukes (f.eks. `moonshotai/kimi-k3`) |

**Eksempelmodeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI drifter også mange andre familier av modeller med åpen kildekode (Llama, Qwen, GLM med flere) – se [Novita AI-modellbiblioteket](https://novita.ai/llm-api) for en oppdatert liste over tilgjengelige modeller og modell-ID-ene deres.

De gjeldende eksemplene bruker ikke automatisk `NOVITA_*` variabler. Hvis du vil bruke Novita AI, må du sende disse verdiene eksplisitt når du oppretter `OpenAIChatClient` i eksempelet du kjører.

## Alternativ leverandør: Foundry Local (Kjør modeller på enheten)

[Foundry Local](https://foundrylocal.ai) er et lettvektskjøremiljø som laster ned, administrerer og leverer språkmodeller **helt på din egen maskin** via et OpenAI-kompatibelt API – ingen sky nødvendig.

Fordi Microsoft Agent Frameworks `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, er Foundry Local et direkte lokalt alternativ til Azure OpenAI.

**1. Installer Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Last ned og kjør en modell** (dette starter også den lokale tjenesten):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installer Python SDK** som brukes til å laste inn modellen og starte det lokale endepunktet:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Pek Microsoft Agent Framework mot den lokale modellen:**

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

> **Merk:** Foundry Local tilbyr et OpenAI-kompatibelt **Chat Completions** endepunkt. Bruk det til lokal utvikling og scenarioer uten nett. For hele funksjonssettet til **Responses API** funksjoner (tilstandsstyrte samtaler osv.), bruk Azure OpenAI eller et Microsoft Foundry-prosjekt.

## Ytterligere oppsett for leksjon 8 (Arbeidsflyt for Bing Grounding)

Eksempelet med betinget arbeidsflyt i leksjon 8 bruker **Grounding med Bing Search**. Det krever en separat, betalt Bing-ressurs som er koblet til Foundry-prosjektet ditt, samt en modelldistribusjon som støtter verktøyet. Be en prosjektadministrator om å klargjøre og koble til ressursen. Brukere av notatboken trenger bare tillatelse til å bruke den eksisterende prosjektkoblingen. Se [Grounding-agenter med Bing Search-verktøy](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) for de nyeste trinnene for oppsett.

Angi denne variabelen i `.env` hvis du planlegger å kjøre eksempelet:

| Variabel | Hvor finner du den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Åpne **Tilkoblinger**, i Foundry-prosjektet, velg Bing Search-tilkoblingen og kopier hele prosjektets tilkoblings-ID. Se [veiledningen for oppsett av Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Feilsøking

### «Autentisering mislyktes mot tenant» eller AADSTS-feil

Kontroller prosjektets katalog, og kjør deretter `az login --tenant "<tenant-id>"` og velg abonnementet på nytt. Hvis du har angitt `AZURE_TENANT_ID`, må den samsvare. Fullfør eventuelle interaktive MFA- eller samtykkemeldinger. Hvis feilen vedvarer, kan du bruke den spesifikke AADSTS-koden til å diagnostisere den. Å opprette en ny katalog gir ikke tilgang til det eksisterende prosjektet.

### 401- eller 403-feilen PermissionDenied

En **401** betyr vanligvis at tjenesten ikke godtok tokenet: kontroller pålogging, tenant, prosjektendepunkt og tokenmålgruppe i [Bekreft oppsettet ditt](#verify-your-setup). En **403** etter vellykket innhenting av token betyr vanligvis at den påloggede identiteten mangler rollen **Foundry User** på prosjektet. Kontroller den effektive tildelingen, omfanget og tiden det tar før tildelingen trer i kraft før du prøver igjen. Et vellykket direkte modellkall til Azure OpenAI beviser ikke at du har tilgang til Foundry Agent Service.

### Terminalen fungerer, men notatboken gjør det ikke

I VS Code bruker du **Velg kjerne** for å velge Python-miljøet der du installerte `requirements.txt`. Kontroller `import sys; print(sys.executable)` i notatboken hvis du er usikker. En lokal terminal, ekstern kjerne og Codespace kan hver ha ulike CLI-økter. Logg på der kjernen kjører, se etter utdaterte skallvariabler som overstyrer `.env`, start kjernen på nytt og kjør alt på nytt fra den første cellen. Azure-kontoen i VS Code kan være en annen enn `az account show`. Disse notatbøkene bruker med hensikt sistnevnte.

Hvis et annet eksempel bruker `DefaultAzureCredential`, [legitimasjonskjeden](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) kan den velge en tjenestekontohaver konfigurert i miljøet, en administrert identitet eller en bufret VS Code-identitet før CLI-en. Kontroller hvilken identitet som har prosjekttilgangen. For en lokal øvelse som bruker CLI, bruk `AzureCliCredential` i stedet for å tildele tillatelser til en utilsiktet identitet.

### Påloggingsvinduet mislykkes på Windows eller kan ikke åpnes eksternt

Ved en feil med Windows Web Account Manager (WAM) kan du prøve å logge på i nettleseren: kjør `az config set core.enable_broker_on_windows=false`, og deretter `az login --tenant "<tenant-id>"`. Sett alternativet tilbake til `true` for å gjenopprette WAM. For Codespaces, SSH eller et annet miljø uten nettleser kjører du `az login --tenant "<tenant-id>" --use-device-code` **i den eksterne terminalen** og følger instruksjonene. Se [interaktiv pålogging med Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Feil ved SSL-sertifikatverifisering på macOS

Hvis du bruker macOS og får en feil som denne:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dette er et kjent problem med Python på macOS, der systemets SSL-sertifikater ikke automatisk blir klarert. Prøv følgende løsninger i denne rekkefølgen:

**Alternativ 1: Kjør skriptet Install Certificates for Python (anbefalt)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Alternativ 2: Installer og bruk `truststore`**

```bash
pip install truststore
```

Legg deretter til følgende øverst i notatboken eller skriptet før du foretar nettverkskall:

```python
import truststore
truststore.inject_into_ssl()
```

## Står du fast?

Hvis du får problemer med å kjøre dette oppsettet, kan du bli med i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">opprette en sak</a>.

## Neste leksjon

Du er nå klar til å kjøre koden for dette kurset. God fornøyelse med å lære mer om AI-agentenes verden! 

[Introduksjon til AI-agenter og brukstilfeller for agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->