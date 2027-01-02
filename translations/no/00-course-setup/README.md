# Klargjøring av kurset

## Introduksjon

Denne leksjonen viser hvordan du kjører kodeeksemplene i dette kurset.

## Bli med andre deltakere og få hjelp

Før du begynner å klone repositoriet, kan du bli med i [AI Agents For Beginners Discord-kanalen](https://aka.ms/ai-agents/discord) for å få hjelp med oppsettet, stille spørsmål om kurset eller komme i kontakt med andre deltakere.

## Klon eller forgren dette repositoriet

Begynn med å klone eller forgrene GitHub-repositoriet. Da får du din egen versjon av kursmaterialet, slik at du kan kjøre, teste og tilpasse koden!

Dette kan du gjøre ved å klikke på lenken for å <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forgrene repositoriet</a>

Nå skal du ha din egen forgrenede versjon av dette kurset på følgende lenke:

![Forgrenet repo](../../../translated_images/no/forked-repo.33f27ca1901baa6a.webp)

### Overflatisk kloning (anbefales for workshopen / Codespaces)

  >Hele repositoriet kan være stort (~3 GB) når du laster ned hele historikken og alle filene. Hvis du bare deltar på workshopen eller bare trenger noen få leksjonsmapper, laster en overflatisk kloning (eller en sparsom kloning) ned mye mindre.

#### Rask overflatisk kloning – minimal historikk, alle filer

Erstatt `<your-username>` i kommandoene nedenfor med URL-en til forgreningen din (eller URL-en til det opprinnelige repositoriet hvis du foretrekker det).

Slik kloner du bare den nyeste commit-historikken (liten nedlasting):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Slik kloner du en bestemt gren:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delvis (sparsom) kloning – minimale blobber og bare utvalgte mapper

Dette bruker delvis kloning og sparse-checkout (krever Git 2.25 eller nyere. En moderne Git-versjon med støtte for delvis kloning anbefales):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå inn i repo-mappen:

```bash
cd ai-agents-for-beginners
```

Velg deretter hvilke mapper du vil ha (eksempelet nedenfor viser to mapper):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Når du har klonet og kontrollert filene, kan du slette metadataene for repositoriet hvis du bare trenger filene og vil frigjøre plass (ingen Git-historikk), for å frigjøre plass (💀kan ikke angres – du mister all Git-funksjonalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Bruke GitHub Codespaces (anbefales for å unngå store lokale nedlastinger)

- Opprett et nytt Codespace for dette repoet via [GitHub-grensesnittet](https://github.com/codespaces).  

- Kjør en av de overflatiske/kommandoene for sparsom kloning ovenfor i terminalen til det nyopprettede Codespace-miljøet for å hente bare leksjonsmappene du trenger, inn i Codespace-arbeidsområdet.
- Valgfritt: Etter kloning i Codespaces kan du fjerne .git for å frigjøre ekstra plass (se kommandoene for fjerning ovenfor).
- Merk: Hvis du heller vil åpne repoet direkte i Codespaces (uten en ekstra kloning), må du være klar over at Codespaces oppretter devcontainer-miljøet, og at det fortsatt kan klargjøre mer enn du trenger.

#### Tips

- Erstatt alltid klone-URL-en med URL-en til forgreningen din hvis du vil redigere/og committe.
- Hvis du senere trenger mer historikk eller flere filer, kan du hente dem eller endre sparse-checkout slik at flere mapper inkluderes.

## Kjøre koden

Dette kurset inneholder en serie Jupyter-notatbøker som du kan kjøre for å få praktisk erfaring med å bygge AI-agenter.

Foundry-notatbøkene bruker **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sender forespørsler til **Responses API i Foundry-prosjektet ditt**. Agenten og Python-verktøyene kjører i kjernen; et kall til `as_agent()` publiserer ikke en driftet agent.

Instruksjonene nedenfor gjelder for `*-python-agent-framework.ipynb` notatbøkene. Andre Python-eksempler, inkludert de separate notatbøkene for Azure OpenAI og lokale modeller, har egne forutsetninger.

## Krav

- Python 3.12 eller nyere
  - **MERK**: Hvis Python 3.12 ikke er installert, må du installere det. Opprett deretter det virtuelle miljøet med python3.12 for å sikre at riktige versjoner installeres fra requirements.txt-filen.
  
    >Eksempel

    Opprett en mappe for det virtuelle Python-miljøet:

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

- .NET 10 eller nyere: For kodeeksemplene som bruker .NET, må du installere [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere. Kontroller deretter hvilken .NET SDK-versjon som er installert:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** – Kreves for autentisering. Installeres fra [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** – Gir tilgang til Microsoft Foundry og Microsoft Foundry Agent Service.
- **Microsoft Foundry-prosjekt** – Et prosjekt med en distribuert modell (f.eks. `gpt-5-mini`). Se [trinn 1](#step-1-create-a-microsoft-foundry-project) nedenfor.

Vi har inkludert en `requirements.txt` fil i roten av dette repositoriet med alle Python-pakkene som trengs for å kjøre kodeeksemplene.

Du kan installere dem ved å kjøre følgende kommando i terminalen fra roten av repositoriet:

```bash
pip install -r requirements.txt
```

Vi anbefaler at du oppretter et virtuelt Python-miljø for å unngå konflikter og problemer.

## Konfigurere VSCode

Kontroller at du bruker riktig Python-versjon i VSCode.

![bilde](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurer Microsoft Foundry og Microsoft Foundry Agent Service

### Trinn 1: Opprett et Microsoft Foundry-prosjekt

Du trenger et Microsoft Foundry- **prosjekt** med en distribuert modell for å kjøre notatbøkene. Hvis du allerede har tilgang til et slikt prosjekt, går du videre til trinn 2. Hvis ikke, oppretter du prosjektet i den nåværende Microsoft Foundry-opplevelsen; en hub er ikke nødvendig.

1. Gå til [ai.azure.com](https://ai.azure.com) og logg på med Azure-kontoen din.
2. Velg **Opprett prosjekt** og følg instruksjonene for å opprette prosjektet.
3. Gå til **Bygg** → **Modeller**, i prosjektet, velg en støttet modell og distribuer den.

### Trinn 2: Finn prosjektendepunktet og navnet på modelldistribusjonen

Fra prosjektet ditt i Microsoft Foundry-portalen:

- **Prosjektendepunkt** – Gå til siden **Oversikt** og kopier endepunkt-URL-en.

![Prosjektets tilkoblingsstreng](../../../translated_images/no/project-endpoint.8cf04c9975bbfbf1.webp)

- **Navn på modelldistribusjon** – Gå til **Bygg** → **Modeller**, velg den distribuerte modellen og noter distribusjonsnavnet.

### Trinn 3: Logg på Azure med `az login`

Kjør `az login` i en terminal **på maskinen eller i Codespace-miljøet som kjører Jupyter-kjernen**. Velg abonnementet som inneholder prosjektet fra trinn 1.

#### Personlige Microsoft-kontoer

En personlig Microsoft-konto (for eksempel `@hotmail.com` eller `@outlook.com`) med et gratis Azure-abonnement eller et abonnement med betal etter bruk kan bruke disse notatbøkene. Du **trenger ikke** en jobb- eller skolekonto eller en ny leier. Abonnementet ditt er allerede knyttet til en Microsoft Entra-leier, ofte kalt **Standardkatalog**. Du trenger fortsatt en tilgjengelig modelldistribusjon og kvote; modellkall kan medføre kostnader.

Bytt til katalogen som inneholder abonnementet ditt i Azure-portalen, og kopier **Microsoft Entra ID → Oversikt → Leier-ID**. Hvis CLI allerede har valgt riktig abonnement, gir `az account show --query tenantId -o tsv` samme ID. Erstatt plassholderne nedenfor (inkludert vinkelparentesene):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Hvorfor `az login`?** Disse notatbøkene bruker `AzureCliCredential` og dermed CLI-identiteten du valgte, ikke en annen konto som er bufret av redigeringsprogrammet. Ingen modell-API-nøkkel kreves. Vanligvis trenger du ikke å **sende** med `--scope`: SDK-en ber om et token for tjenesten. Hvis CLI uttrykkelig ber deg om å logge på igjen for Foundry-målgruppen, bruker du `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behold `https://` prefikset.

#### Gi eleven tilgang til prosjektet

Hvis du vil kjøre disse notatbøkene mot en eksisterende distribusjon, bruker du rollen **Foundry User** (tidligere kalt **Azure AI User**) på **Foundry-prosjektet**, eller tilsvarende dataplattformtillatelser som er arvet fra den overordnede ressursen. Denne rollen støtter prosjektinferens og bygging av agenter. Tillatelse til å vise eller administrere Azure-ressursen gir ikke i seg selv tilgang til dataplattformen. Å opprette et prosjekt og distribuere en modell i trinn 1 er separate administrative oppgaver.

I prosjektets **Tilgangskontroll ((IAM),)**, kontrollerer du elevens tilgang før du legger til en rolle. Be om nødvendig noen med tillatelse til å tildele roller på dette omfangsnivået (for eksempel en **Owner** der) om å kjøre følgende kommando. Bruk elevens **brukerobjekt-ID i prosjektets leier**, ikke e-postadressen, leier-ID-en eller abonnements-ID-en. Eleven kan hente den etter pålogging med `az ad signed-in-user show --query id -o tsv`. Kopier prosjektets fullstendige Azure- **ressurs-ID** (som slutter på `/accounts/<account>/projects/<project>`) fra egenskapene i portalen; den er **ikke** HTTPS-endepunktet.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dette er den stabile rolle-ID-en som anbefales i [Microsoft Learn: rollebasert tilgangskontroll for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Vent noen minutter før en ny rolletildeling trer i kraft.

### Trinn 4: Opprett filen `.env` din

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
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → prosjektet ditt → siden **Oversikt** side |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Bygg** → **Modeller** → distribusjonsnavnet til den distribuerte modellen |
| `AZURE_TENANT_ID` (valgfritt) | Sett denne til leier-ID-en fra trinn 3 for å rette tokenforespørsler mot prosjektets katalog. La den stå tom for å bruke den aktive CLI-katalogen. |

Det er alt du trenger for de fleste leksjonene! Notatbøkene autentiseres automatisk gjennom `az login` økten din.

### Trinn 5: Installer Python-avhengigheter

```bash
pip install -r requirements.txt
```

Kjør dette i det virtuelle miljøet du opprettet tidligere, og velg deretter dette miljøet som Jupyter-kjernen for notatboken.

### Kontroller oppsettet

- [ ] Kjør `az account show` i kjernens miljø. Kontroller at `tenantId` og abonnementet `id` stemmer med katalogen og abonnementet som vises for Foundry-prosjektet i Azure-portalen.
- [ ] Kjør `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Et tidsstempel betyr at Entra har utstedt et Foundry-token; spørringen unngår å skrive ut selve tokenet. Dette **tester ikke** prosjekttillatelser.
- [ ] Åpne Foundry-ressursen og prosjektet for dette abonnementet. Sammenlign **Prosjektendepunkt under Oversikt** med `AZURE_AI_PROJECT_ENDPOINT` i `.env`din `/api/projects/<project-name>`, inkludert vertsnavnet for kontoen og
- [ ] kontroller distribusjonsnavnet i det samme prosjektet. URL-en alene identifiserer ikke abonnementet eller leieren. `az login`, `az account set` Etter `.env` eller en

## endring starter du Jupyter-kjernen på nytt og kjører deretter notatboken fra den første cellen. Forhåndskontrollene sjekker konfigurasjonen og innhentingen av tokenet; den første agentkjøringen sjekker tilgangen til tjenesten. Ikke del token eller kontoutdata som ikke er sladdet når du ber om hjelp. (Valgfritt oppsett: Foundry IQ)

Azure AI Search; leksjon 5 og 16 **Leksjon 5 og 16 bruker som standard en** kunnskapsbase i minnet. Leksjon 5 kobler seg aldri til en Search-tjeneste. Leksjon 16 bytter til en eksisterende indeks bare når både **og** `AZURE_SEARCH_SERVICE_ENDPOINT` er angitt. Den spør bare mot indeksen, så bruk en `AZURE_SEARCH_API_KEY` spørringsnøkkel **ikke en administratornøkkel. Se**, forutsetningene for leksjon 16 [for indeksfeltene.](../16-deploying-scalable-agents/README.md#prerequisites) RBAC-trinnene nedenfor gjelder den separate veiledningen for oppretting av indekser og din egen kode. Hopp over dem for leksjonsnotatbøkene; de aktiverer ikke nøkkelløs Search i leksjon 16.

Aktiver rollebasert tilgang

1. **på søketjenesten din:** Tildel deg selv de nødvendige rollene

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **opprette** (laste inn indekser og søke/Legg til endepunktet):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **i** filen `.env` :

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → **Azure AI Search** ressursen din → **Oversikt** → URL |
| `AZURE_SEARCH_API_KEY` | For den valgfrie integrasjonen i leksjon 16: Azure-portalen → søketjenesten din → **Innstillinger** → **Nøkler** → **Administrer spørringsnøkler** |

> **Hvorfor nøkkelløs tilgang?** Administratornøkler gir full skrivetilgang til søketjenesten din og kan komme på avveie via `.env` filer. Med RBAC brukes i stedet `az login` identiteten din – det samme nøkkelløse Entra ID-mønsteret som brukes i kursets notatbøker (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Koble til Azure AI Search med roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [veiledningen for oppsett av Azure AI Search](./AzureSearch.md) for fullstendige eksempler på oppretting av indekser i Python og .NET.

## Ekstra oppsett for notatbøker som kaller Azure OpenAI direkte

Varianten av Azure OpenAI i leksjon 2 og notatboken med systemmeldinger i leksjon 6 kaller **Azure OpenAI** direkte i stedet for å gå via et Foundry-prosjekt. Angi bare følgende variabler for eksempler som bruker dem; de er ikke nødvendige for `*-python-agent-framework.ipynb`.

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI** ressurs → **Keys and Endpoint** → Endpoint (f.eks. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Navnet på modellen du har distribuert (f.eks. `gpt-5-mini`) som støtter Responses API |
| `AZURE_OPENAI_API_KEY` | Valgfritt – bare hvis du bruker nøkkelbasert autentisering i stedet for `az login` / Entra ID |

> Responses API bruker det stabile `/openai/v1/` endepunktet, så ingen `api-version` er nødvendig. Logg på med `az login` for å bruke nøkkelløs Entra ID-autentisering.

## Alternativ leverandør: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) tilbyr modeller med stort kontekstvindu (opptil 204K tokens) via et OpenAI-kompatibelt API. Siden `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, kan du bruke MiniMax som en direkte erstatning i leksjoner som bruker `OpenAIChatClient`.

Legg til disse variablene i `.env` filen:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Bruk `https://api.minimax.io/v1` (standardverdien) |
| `MINIMAX_MODEL_ID` | Modellnavnet som skal brukes (f.eks. `MiniMax-M3`) |

**Eksempelmodeller**: `MiniMax-M3` (anbefalt), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (raskere svar). Modellnavn og tilgjengelighet kan endres over tid, og tilgang til en bestemt modell kan avhenge av kontoen din.

Kodeeksemplene som bruker `OpenAIChatClient` (f.eks. arbeidsflyten for hotellbestilling i leksjon 14) vil automatisk oppdage og bruke MiniMax-konfigurasjonen din når `MINIMAX_API_KEY` er angitt.

## Alternativ leverandør: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tilbyr et OpenAI-kompatibelt API for åpen kildekode-modeller og avanserte LLM-er (DeepSeek, Llama, Qwen og flere). Siden `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, kan du bruke Novita AI som en direkte erstatning for Azure OpenAI eller OpenAI.

Legg til disse variablene i `.env` filen:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Bruk `https://api.novita.ai/openai/v1` (standardverdien) |
| `NOVITA_MODEL_ID` | Modellnavnet som skal brukes (f.eks. `moonshotai/kimi-k3`) |

**Eksempelmodeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI tilbyr også mange andre familier av åpen kildekode-modeller (Llama, Qwen, GLM og flere) – se [Novita AI-modellbiblioteket](https://novita.ai/llm-api) for en oppdatert liste over tilgjengelige modeller og modell-ID-ene deres.

De gjeldende eksemplene bruker ikke automatisk `NOVITA_*` variablene. Hvis du vil bruke Novita AI, sender du disse verdiene eksplisitt når du oppretter `OpenAIChatClient` i eksempelet du kjører.

## Alternativ leverandør: Foundry Local (Kjør modeller lokalt på enheten)

[Foundry Local](https://foundrylocal.ai) er et lettvekts kjøremiljø som laster ned, administrerer og leverer språkmodeller **utelukkende på din egen maskin** via et OpenAI-kompatibelt API – uten behov for skyen.

Siden `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, er Foundry Local et direkte lokalt alternativ til Azure OpenAI.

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

**4. Koble Microsoft Agent Framework til den lokale modellen:**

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

> **Merk:** Foundry Local tilbyr et OpenAI-kompatibelt **Chat Completions** endepunkt. Bruk det til lokal utvikling og frakoblede scenarioer. For hele **Responses API** funksjonssettet (tilstandsstyrte samtaler osv.), bruk Azure OpenAI eller et Microsoft Foundry-prosjekt.

## Ytterligere oppsett for leksjon 8 (Bing Grounding-arbeidsflyt)

Det betingede arbeidsflyteksempelet i leksjon 8 bruker **Grounding with Bing Search**. Det krever en separat, betalbar Bing-ressurs som er koblet til Foundry-prosjektet ditt, samt en modelldistribusjon som støtter verktøyet. Be en prosjektadministrator om å klargjøre og koble til ressursen; brukere av notatboken trenger til daglig bare tillatelse til å bruke den eksisterende prosjektkoblingen. Se [Grounding-agenter med Bing Search-verktøy](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) for gjeldende oppsettinstruksjoner.

Angi denne variabelen i `.env` hvis du planlegger å kjøre eksempelet:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Åpne **Connections**, i Foundry-prosjektet ditt, velg Bing Search-koblingen, og kopier hele prosjektkoblings-ID-en. Se [veiledningen for oppsett av Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Feilsøking

### «Autentisering mot leier mislyktes» eller AADSTS-feil

Kontroller prosjektets katalog, og kjør deretter `az login --tenant "<tenant-id>"` og velg abonnementet på nytt. Hvis du har angitt `AZURE_TENANT_ID`må det samsvare. Fullfør eventuelle interaktive MFA- eller samtykkemeldinger. Hvis feilen vedvarer, kan du bruke den spesifikke AADSTS-koden til å diagnostisere den. Å opprette en ny katalog gir ikke tilgang til det eksisterende prosjektet.

### 401- eller 403-feilen PermissionDenied

En **401** betyr vanligvis at tjenesten ikke godtok tokenet: kontroller pålogging, leier, prosjektendepunkt og tokenmålgruppe i [Bekreft konfigurasjonen](#verify-your-setup). En **403** etter vellykket tokeninnhenting betyr vanligvis at den påloggede identiteten mangler rollen **Foundry User** for dette prosjektet. Kontroller den effektive rolletildelingen, omfanget og propagasjonstiden før du prøver på nytt. Et vellykket direkte Azure OpenAI-modellkall beviser ikke tilgang til Foundry Agent Service.

### Terminalen fungerer, men notatboken gjør det ikke

I VS Code bruker du **Select Kernel** for å velge Python-miljøet der du installerte `requirements.txt`. Kontroller `import sys; print(sys.executable)` i notatboken hvis du er usikker. En lokal terminal, ekstern kjerne og Codespace kan hver ha ulike CLI-økter. Logg på der kjernen kjører, se etter utdaterte skallvariabler som overstyrer `.env`, start kjernen på nytt og kjør på nytt fra den første cellen. Azure-kontoen i VS Code kan være en annen enn `az account show`; disse notatbøkene bruker sistnevnte med hensikt.

Hvis et annet eksempel bruker `DefaultAzureCredential`, [legitimasjonskjede](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) kan den velge en miljøkonfigurert tjenestekontohaver, en administrert identitet eller en bufret VS Code-identitet før CLI-en. Kontroller hvilken identitet som har prosjekttilordningen. For en lokal CLI-basert øvelse bruker du `AzureCliCredential` i stedet for å tildele tillatelser til en utilsiktet identitet.

### Påloggingsvinduet mislykkes i Windows eller kan ikke åpnes eksternt

Hvis du får en feil med Windows Web Account Manager (WAM) kan du prøve nettleserpålogging: kjør `az config set core.enable_broker_on_windows=false`og deretter `az login --tenant "<tenant-id>"`. Sett alternativet tilbake til `true` for å gjenopprette WAM. For Codespaces, SSH eller et annet miljø uten nettleser kjører du `az login --tenant "<tenant-id>" --use-device-code` **i den eksterne terminalen** og følger instruksjonene. Se [interaktiv Azure CLI-pålogging](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Feil ved SSL-sertifikatverifisering på macOS

Hvis du bruker macOS og får en feil som denne:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dette er et kjent problem med Python på macOS, der systemets SSL-sertifikater ikke automatisk anses som klarerte. Prøv følgende løsninger i denne rekkefølgen:

**Alternativ 1: Kjør Python-skriptet Install Certificates (anbefalt)**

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

Hvis du har problemer med å kjøre dette oppsettet, kan du bli med i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">opprette en sak</a>.

## Neste leksjon

Du er nå klar til å kjøre koden for dette kurset. God fornøyelse med å lære mer om AI-agentenes verden! 

[Introduksjon til AI-agenter og bruksområder for agenter](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->