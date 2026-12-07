# Oppsett av kurs

## Introduksjon

Denne leksjonen vil dekke hvordan man kjører kodeeksemplene i dette kurset.

## Bli med andre elever og få hjelp

Før du begynner å klone repoen din, bli med i [AI Agents For Beginners Discord-kanalen](https://aka.ms/ai-agents/discord) for å få hjelp med oppsett, spørsmål om kurset eller for å knytte kontakt med andre elever.

## Klon eller fork dette repoet

For å begynne, vennligst klon eller fork GitHub-repositoriet. Dette vil lage din egen versjon av kursmaterialet slik at du kan kjøre, teste og justere koden!

Dette kan gjøres ved å klikke på lenken for å <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forke repoet</a>

Du skal nå ha din egen forkede versjon av dette kurset på følgende lenke:

![Forket Repo](../../../translated_images/no/forked-repo.33f27ca1901baa6a.webp)

### Grunnleggende kloning (anbefalt for workshop / Codespaces)

  >Det fullstendige repositoriet kan være stort (~3 GB) når du laster ned full historikk og alle filer. Hvis du bare deltar på workshoppen eller kun trenger noen få leksjonsmapper, laster en grunnleggende kloning (eller en sparsom kloning) ned mye mindre.

#### Rask grunnleggende kloning — minimal historikk, alle filer

Bytt ut `<your-username>` i kommandoene nedenfor med din fork URL (eller upstream URL om du foretrekker det).

For å klone kun den nyeste commit-historikken (liten nedlasting):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

For å klone en spesifikk branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delvis (sparsom) kloning — minimale blobs + kun valgte mapper

Dette bruker delvis kloning og sparse-checkout (krever Git 2.25+ og anbefalt moderne Git med støtte for delvis kloning):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Gå inn i repo-mappen:

```bash
cd ai-agents-for-beginners
```

Deretter spesifiser hvilke mapper du ønsker (eksempel nedenfor viser to mapper):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Etter kloning og bekreftelse av filene, hvis du kun trenger filene og vil frigjøre plass (ingen git-historikk), vennligst slett repositoriets metadata (💀uforstyrrelig – du vil miste all Git-funksjonalitet):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Bruk av GitHub Codespaces (anbefalt for å unngå store lokale nedlastinger)

- Opprett et nytt Codespace for dette repoet via [GitHub UI](https://github.com/codespaces).  

- I terminalen i den nylig opprettede codespacen, kjør en av de grunnleggende/sparsomkloningskommandoene ovenfor for å hente kun leksjonsmappene du trenger inn i Codespaces-arbeidsområdet.
- Valgfritt: etter kloning inne i Codespaces, fjern .git for å gjenvinne ekstra plass (se fjerningskommandoer ovenfor).
- Merk: Hvis du foretrekker å åpne repoet direkte i Codespaces (uten en ekstra kloning), vær oppmerksom på at Codespaces vil konstruere devcontainer-miljøet og fortsatt kan provisjonere mer enn du trenger.

#### Tips

- Bytt alltid ut klone-URL med din fork hvis du ønsker å redigere/committe.
- Hvis du senere trenger mer historikk eller filer, kan du hente dem eller tilpasse sparse-checkout for å inkludere ekstra mapper.

## Kjøring av koden

Dette kurset tilbyr en serie med Jupyter Notebooks som du kan kjøre for å få praktisk erfaring med å bygge AI-agenter.

Kodeeksemplene bruker **Microsoft Agent Framework (MAF)** med `FoundryChatClient`, som kobler til **Microsoft Foundry Agent Service V2** (Responses API) gjennom **Microsoft Foundry**.

Alle Python-notebooks er merket `*-python-agent-framework.ipynb`.

## Krav

- Python 3.12+
  - **MERK**: Hvis du ikke har Python3.12 installert, må du sørge for å installere det. Opprett deretter ditt venv med python3.12 for å sikre at riktige versjoner installeres fra requirements.txt-filen.
  
    >Eksempel

    Opprett Python venv-mappe:

    ```bash
    python -m venv venv
    ```

    Aktiver deretter venv-miljøet for:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: For eksempel koder som bruker .NET, sørg for å installere [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere. Sjekk deretter installert .NET SDK-versjon:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Påkrevd for autentisering. Installer fra [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-abonnement** — For tilgang til Microsoft Foundry og Microsoft Foundry Agent Service.
- **Microsoft Foundry-prosjekt** — Et prosjekt med en distribuert modell (f.eks. `gpt-5-mini`). Se [Trinn 1](#step-1-create-a-microsoft-foundry-project) nedenfor.

Vi har inkludert en `requirements.txt` fil i roten av dette repositoriet som inneholder alle nødvendige Python-pakker for å kjøre kodeeksemplene.

Du kan installere dem ved å kjøre følgende kommando i terminalen din i repositoriets rot:

```bash
pip install -r requirements.txt
```

Vi anbefaler å opprette et Python virtuelt miljø for å unngå konflikter og problemer.

## Sett opp VSCode

Sørg for at du bruker riktig Python-versjon i VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Sett opp Microsoft Foundry og Microsoft Foundry Agent Service

### Trinn 1: Opprett et Microsoft Foundry-prosjekt

Du trenger et Microsoft Foundry **prosjekt** med en distribuert modell for å kjøre notebooks. Opprett prosjektet direkte i dagens Microsoft Foundry-opplevelse; en hub er ikke nødvendig.

1. Gå til [ai.azure.com](https://ai.azure.com) og logg inn med Azure-kontoen din.
2. Velg **Create project** og følg instruksjonene for å opprette prosjektet ditt.
3. I prosjektet, distribuer en modell (f.eks. `gpt-5-mini`) fra **Models + Endpoints** → **Deploy model**.

### Trinn 2: Hent prosjektets endepunkt og modellnavn for distribusjon

Fra prosjektet ditt i Microsoft Foundry-portalen:

- **Project Endpoint** — Gå til **Oversikt**-siden og kopier endepunkt-URLen.

![Project Connection String](../../../translated_images/no/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Gå til **Models + Endpoints**, velg din distribuerte modell, og noter **Deployment name** (f.eks. `gpt-5-mini`).

### Trinn 3: Logg inn til Azure med `az login`

De fleste notebooks autentiserer gjennom din **Azure CLI-pålogging** — ved bruk av `AzureCliCredential` eller `DefaultAzureCredential` (begge bruker din `az login`-økt) fra `azure-identity` pakken — så de krever ikke API-nøkler. Noen leksjoner og valgfrie integrasjoner bruker API-nøkler; sjekk forutsetningene for hver leksjon for eventuelle ekstra miljøvariabler. Dette krever at du har logget inn via Azure CLI.

1. **Installer Azure CLI** hvis du ikke har det allerede: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Logg inn** ved å kjøre:

    ```bash
    az login
    ```

    Eller hvis du er i et fjern-/Codespace-miljø uten nettleser:

    ```bash
    az login --use-device-code
    ```

3. **Velg abonnement** om du blir spurt – velg det som inneholder Foundry-prosjektet ditt.

4. **Bekreft** at du er pålogget:

    ```bash
    az account show
    ```

> **Hvorfor `az login`?** Notebooks autentiserer med `AzureCliCredential` (eller `DefaultAzureCredential`, som også bruker din Azure CLI-pålogging) fra `azure-identity`-pakken. Dette betyr at din Azure CLI-økt leverer legitimasjonene – ingen API-nøkler eller hemmeligheter i din `.env`-fil. Dette er en [sikkerhetsbeste praksis](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Trinn 4: Opprett din `.env` fil

Kopier eksempel-filen:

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
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portalen → ditt prosjekt → **Oversikt**-side |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portalen → **Models + Endpoints** → navnet på din distribuerte modell |

Det er alt for de fleste leksjoner! Notebooks vil autentisere automatisk gjennom din `az login`-økt.

### Trinn 5: Installer Python-avhengigheter

```bash
pip install -r requirements.txt
```

Vi anbefaler å kjøre dette inne i det virtuelle miljøet du opprettet tidligere.

## Valgfritt oppsett: Azure AI Search (Leksjoner 5 og 16)

Leksjon 5 (Agentic RAG) og Leksjon 16-notebooks kjører direkte med en **minnebasert kunnskapsbase** — ingen ekstra Azure-ressurser kreves. Hvis du ønsker å støtte dem med en ekte **Azure AI Search**-indeks, merk at **Leksjon 16-notebooken for øyeblikket bruker nøkkelbasert autentisering**: den bytter fra minnesøk til Azure AI Search først når **både** `AZURE_SEARCH_SERVICE_ENDPOINT` **og** `AZURE_SEARCH_API_KEY` er satt, og forblir ellers på minnesøk — så for å kjøre mot en ekte indeks må du også sette admin-nøkkelen. Nøkkelfri autentisering med Microsoft Entra ID (RBAC) er anbefalt tilnærming for egen produksjonskode, i tråd med `az login` flyten brukt ellers i kurset.

RBAC-trinnene nedenfor gjelder oppsettsprøvene og egen kode. De aktiverer ikke nøkkelfri autentisering i Leksjon 16-notebooken; den krever fortsatt både endepunkt og admin-nøkkel for å bruke Azure AI Search.

1. **Aktiver rollebasert tilgang** på søketjenesten din:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tildel deg selv nødvendige roller** (opprett/last indekser og spør):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Legg til endepunkt** i din `.env` fil:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portalen → din **Azure AI Search**-ressurs → **Oversikt** → URL |
| `AZURE_SEARCH_API_KEY` | Påkrevd (med endepunkt) for Azure AI Search i Leksjon 16-notebook, som bruker nøkkelbasert autentisering. Azure-portalen → **Innstillinger** → **Nøkler** → primær adminnøkkel |

> **Hvorfor nøkkelfri?** Admin-nøkler gir full skrivetilgang til søketjenesten din og kan lekke via `.env` filer. Med RBAC brukes i stedet din `az login` identitet — samme nøkkelfrie Entra ID-mønster som kursnotebooks bruker (via `AzureCliCredential` / `DefaultAzureCredential`). Se [Koble til Azure AI Search ved bruk av roller](https://learn.microsoft.com/azure/search/search-security-rbac).

Se [oppsettveiledning for Azure AI Search](./AzureSearch.md) for komplette indeksopprettelseseksempler i Python og .NET.

## Ekstra oppsett for leksjoner som kaller Azure OpenAI direkte (Leksjoner 6 og 8)

Noen notebooks i leksjon 6 og 8 kaller **Azure OpenAI** direkte (ved bruk av **Responses API**) i stedet for gjennom et Microsoft Foundry-prosjekt. Disse eksemplene brukte tidligere GitHub-modeller, som er utfaset og støtter ikke Responses API. Legg til disse variablene i din `.env`-fil:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portalen → din **Azure OpenAI**-ressurs → **Nøkler og Endepunkt** → Endepunkt (f.eks. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Navnet på din distribuerte modell (f.eks. `gpt-5-mini`) som støtter Responses API |
| `AZURE_OPENAI_API_KEY` | Valgfritt — kun hvis du bruker nøkkelbasert autentisering i stedet for `az login` / Entra ID |

> Responses API bruker det stabile `/openai/v1/` endepunktet, så ingen `api-version` er påkrevd. Logg inn med `az login` for å bruke nøkkelfri Entra ID-autentisering.

## Alternativ leverandør: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) tilbyr modeller med stor kontekst (opptil 204K tokens) gjennom en OpenAI-kompatibel API. Siden Microsoft Agent Frameworks `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, kan du bruke MiniMax som drop-in-alternativ for leksjoner som bruker `OpenAIChatClient`.

Legg til disse variablene i din `.env` fil:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API-nøkler |
| `MINIMAX_BASE_URL` | Bruk `https://api.minimax.io/v1` (standardverdi) |
| `MINIMAX_MODEL_ID` | Modellnavn som skal brukes (f.eks. `MiniMax-M3`) |

**Eksempelmodeller**: `MiniMax-M3` (anbefalt), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (raskere responser). Modellnavn og tilgjengelighet kan endres over tid, og tilgang til en gitt modell kan avhenge av din konto.

Kodeeksemplene som bruker `OpenAIChatClient` (f.eks. Leksjon 14 hotellbookingsflyt) vil automatisk oppdage og bruke MiniMax-konfigurasjonen din når `MINIMAX_API_KEY` er satt.

## Alternativ leverandør: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) tilbyr en OpenAI-kompatibel API for open-source og banebrytende LLM-er (DeepSeek, Llama, Qwen og flere). Siden Microsoft Agent Frameworks `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, kan du bruke Novita AI som en direkte erstatning for Azure OpenAI eller OpenAI.

Legg til disse variablene i din `.env` fil:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API-nøkler |
| `NOVITA_BASE_URL` | Bruk `https://api.novita.ai/openai/v1` (standardverdi) |
| `NOVITA_MODEL_ID` | Modellnavn som skal brukes (f.eks. `moonshotai/kimi-k3`) |

**Eksempelmodeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI tilbyr også mange andre open-source modellfamilier (Llama, Qwen, GLM og flere) — se [Novita AI modellbibliotek](https://novita.ai/llm-api) for gjeldende liste over tilgjengelige modeller og deres modell-ID-er.

De nåværende eksemplene bruker ikke automatisk `NOVITA_*` variabler. For å bruke Novita AI, send disse verdiene eksplisitt når du konstruerer `OpenAIChatClient` i eksemplet du kjører.

## Alternativ leverandør: Foundry Local (Kjør modeller på enheten)

[Foundry Local](https://foundrylocal.ai) er en lettvekts-runtime som laster ned, styrer og betjener språkmodeller **helt på din egen maskin** gjennom en OpenAI-kompatibel API — ingen sky nødvendig.

Fordi Microsoft Agent Frameworks `OpenAIChatClient` fungerer med alle OpenAI-kompatible endepunkter, er Foundry Local et lokalt alternativ til Azure OpenAI.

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

**3. Installer Python SDK** som brukes for å laste modellen og starte det lokale endepunktet:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Pek Microsoft Agent Framework mot din lokale modell:**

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

> **Merk:** Foundry Local eksponerer et OpenAI-kompatibelt **Chat Completions**-endepunkt. Bruk det for lokal utvikling og frakoblete scenarier. For hele **Responses API** funksjonssettet (tilstandsholdte samtaler, osv.), bruk Azure OpenAI eller et Microsoft Foundry-prosjekt.

## Tilleggsoppsett for leksjon 8 (Bing Grounding Workflow)

Den betingede arbeidsflytnotatboken i leksjon 8 bruker **Bing grounding** via Microsoft Foundry. Hvis du planlegger å kjøre det eksemplet, legg til denne variabelen i din `.env` fil:

| Variabel | Hvor du finner den |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry-portalen → ditt prosjekt → **Management** → **Connected resources** → din Bing-tilkobling → kopier tilkoblings-ID-en |

## Feilsøking

### SSL-sertifikatverifiseringsfeil på macOS

Hvis du bruker macOS og møter en feil som:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dette er et kjent problem med Python på macOS hvor systemets SSL-sertifikater ikke automatisk stoles på. Prøv følgende løsninger i rekkefølge:

**Alternativ 1: Kjør Pythons Install Certificates-skript (anbefalt)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Alternativ 2: Bruk `connection_verify=False` i notatboken din (kun for GitHub Models-notatbøker)**

I leksjon 6 notatboken (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) er en kommentert omgåelse allerede inkludert. Fjern kommentaren for `connection_verify=False` når du får sertifikatfeil:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Advarsel:** Å deaktivere SSL-verifisering (`connection_verify=False`) reduserer sikkerheten ved å hoppe over sertifikatvalidering. Bruk dette kun som en midlertidig omgåelse i utviklingsmiljøer. Bruk aldri i produksjon.

**Alternativ 3: Installer og bruk `truststore`**

```bash
pip install truststore
```

Legg deretter til følgende øverst i notatboken eller skriptet ditt før du gjør noen nettverkskall:

```python
import truststore
truststore.inject_into_ssl()
```

## Stuck et sted?

Hvis du har problemer med å kjøre dette oppsettet, bli med i vår <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> eller <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">opprett en sak</a>.

## Neste leksjon

Du er nå klar til å kjøre koden for dette kurset. Lykke til med å lære mer om AI-agenter! 

[Introduksjon til AI-agenter og Agentbrukstilfeller](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->