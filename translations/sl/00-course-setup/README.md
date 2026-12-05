# Nastavitev kurza

## Uvod

Ta lekcija bo zajemala, kako zagnati primere kode tega kurza.

## Pridružite se drugim udeležencem in pridobite pomoč

Preden začnete s kloniranjem vašega repozitorija, se pridružite [AI Agents For Beginners Discord kanalu](https://aka.ms/ai-agents/discord), da dobite pomoč pri nastavitvi, odgovore na vprašanja o kurzu, ali pa da se povežete z drugimi udeleženci.

## Klonirajte ali forknite ta repozitorij

Začnite tako, da klonirate ali forknite GitHub repozitorij. Tako boste imeli svojo kopijo gradiva kurza, ki jo lahko zaženete, testirate in prilagajate kodo!

To lahko storite tako, da kliknete na povezavo za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork repozitorija</a>

Zdaj bi morali imeti svojo forknjeno različico tega kurza na naslednji povezavi:

![Forked Repo](../../../translated_images/sl/forked-repo.33f27ca1901baa6a.webp)

### Plitki klon (priporočljivo za delavnice / Codespaces)

  >Celoten repozitorij je lahko velik (~3 GB), če prenesete celotno zgodovino in vse datoteke. Če se udeležujete le delavnice ali potrebujete le nekaj map lekcij, plitki klon (ali redki klon) prenese bistveno manj.

#### Hiter plitki klon — minimalna zgodovina, vse datoteke

V spodnjih ukazih zamenjajte `<your-username>` z URL-jem vašega forka (ali url-jem upstream, če želite).

Za kloniranje samo zadnje zgodovine commita (majhen prenos):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Za kloniranje določene veje:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delni (redki) klon — minimalni blobi + samo izbrane mape

To uporablja delni klon in sparse-checkout (zahteva Git 2.25+ in priporočljiva sodobna različica Gita s podporo delnega klona):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pomaknite se v mapo repozitorija:

```bash
cd ai-agents-for-beginners
```

Nato določite, katere mape želite (primer spodaj prikazuje dve mapi):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Po kloniranju in preverjanju datotek, če potrebujete samo datoteke in želite sprostiti prostor (brez git zgodovine), prosim izbrišite metapodatke repozitorija (💀nepovratno — izgubili boste vse git funkcionalnosti):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Uporaba GitHub Codespaces (priporočljivo za izogib lokalnim velikim prenosom)

- Ustvarite nov Codespace za ta repozitorij preko [GitHub UI](https://github.com/codespaces).  

- V terminalu novo ustvarjenega codespace zaženite enega izmed ukazov za plitki ali redki klon zgoraj, da pripeljete samo mape lekcij, ki jih potrebujete, v delovno okolje Codespace.
- Neobvezno: po kloniranju znotraj Codespaces odstranite .git za pridobitev dodatnega prostora (glejte ukaze za odstranjevanje zgoraj).
- Opomba: Če raje odprete repozitorij neposredno v Codespaces (brez dodatnega klona), vedite, da bo Codespaces ustvaril okolje devcontainer in morda pripravil več, kot potrebujete.

#### Nasveti

- Vedno zamenjajte URL klona z vašim forkom, če želite urejati/komentirati.
- Če boste kasneje potrebovali več zgodovine ali datotek, jih lahko pridobite (fetch) ali prilagodite sparse-checkout, da vključite dodatne mape.

## Zagon kode

Ta tečaj ponuja vrsto Jupyter zvezkov, ki jih lahko zaženete za praktične izkušnje pri gradnji AI agentov.

Primeri kode uporabljajo **Microsoft Agent Framework (MAF)** z `FoundryChatClient`, ki se povezuje na **Microsoft Foundry Agent Service V2** (Responses API) preko **Microsoft Foundry**.

Vsi Python zvezki so označeni z `*-python-agent-framework.ipynb`.

## Zahteve

- Python 3.12+
  - **OPOMBA**: Če nimate nameščenega Python3.12, poskrbite, da ga namestite. Nato ustvarite vaš venv s python3.12, da zagotovite pravilne različice, nameščene iz datoteke requirements.txt.
  
    >Primer

    Ustvarite Python venv mapo:

    ```bash
    python -m venv venv
    ```

    Nato aktivirajte venv okolje za:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Za vzorčne kode z .NET poskrbite, da namestite [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši. Nato preverite nameščeno različico .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Potrebno za avtentikacijo. Namestite iz [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure naročnina** — Za dostop do Microsoft Foundry in Microsoft Foundry Agent Service.
- **Microsoft Foundry projekt** — Projekt z nameščenim modelom (npr. `gpt-5-mini`). Glej [Korak 1](#step-1-create-a-microsoft-foundry-project) spodaj.

Vključili smo datoteko `requirements.txt` v korenu tega repozitorija, ki vsebuje vse potrebne Python pakete za zagon primerov kode.

Namestite jih lahko z zagonom naslednjega ukaza v vašem terminalu v korenu repozitorija:

```bash
pip install -r requirements.txt
```

Priporočamo ustvarjanje virtualnega Python okolja, da se izognete morebitnim konfliktom in težavam.

## Nastavitev VSCode

Prepričajte se, da uporabljate pravo različico Pythona v VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavitev Microsoft Foundry in Microsoft Foundry Agent Service

### Korak 1: Ustvarite Microsoft Foundry projekt

Potrebujete Microsoft Foundry **projekt** z nameščenim modelom, da zaženete zvezke. Ustvarite projekt neposredno v trenutni izkušnji Microsoft Foundry; hub ni potreben.

1. Pojdite na [ai.azure.com](https://ai.azure.com) in se prijavite z vašim Azure računom.
2. Izberite **Create project** in sledite navodilom za ustvarjanje projekta.
3. V projektu namestite model (npr. `gpt-5-mini`) iz **Models + Endpoints** → **Deploy model**.

### Korak 2: Pridobite vaš projektni endpoint in ime nameščenega modela

Iz vašega projekta v Microsoft Foundry portalu:

- **Project Endpoint** — Pojdite na stran **Overview** in kopirajte URL endpointa.

![Project Connection String](../../../translated_images/sl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Pojdite na **Models + Endpoints**, izberite nameščeni model in zabeležite **Deployment name** (npr. `gpt-5-mini`).

### Korak 3: Prijava v Azure z `az login`

Večina zvezkov se avtenticira preko vaše **prijave v Azure CLI** — z uporabo `AzureCliCredential` ali `DefaultAzureCredential` (oba pridobita vašo sejo `az login`) iz paketa `azure-identity` — zato ne zahtevajo API ključev. Nekaj lekcij in opcijskih integracij uporablja API ključe; preverite posamezna predpogoja za dodatne okoljske spremenljivke. Za to potrebujete prijavo preko Azure CLI.

1. **Namestite Azure CLI**, če še niste: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Prijavite se** z zagonom:

    ```bash
    az login
    ```

    Ali če ste v oddaljenem/Codespace okolju brez brskalnika:

    ```bash
    az login --use-device-code
    ```

3. **Izberite vašo naročnino**, če se prikaže poziv — izberite tisto, ki vsebuje vaš Foundry projekt.

4. **Preverite** vašo prijavo:

    ```bash
    az account show
    ```

> **Zakaj `az login`?** Zvezki se avtenticirajo z uporabo `AzureCliCredential` (ali `DefaultAzureCredential`, ki prav tako upošteva vašo prijavo v Azure CLI) iz paketa `azure-identity`. To pomeni, da vaša seja Azure CLI zagotavlja poverilnice — brez API ključev ali skrivnosti v vaši `.env` datoteki. To je [priporočena varnostna praksa](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Korak 4: Ustvarite vašo `.env` datoteko

Kopirajte datoteko vzorca:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Odprite `.env` in izpolnite ti dve vrednosti:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Spremenljivka | Kje jo najti |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → vaš projekt → **Povzetek** stran |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Modeli + Končne točke** → ime vašega nameščenega modela |

To je vse za večino lekcij! Zvezki se bodo samodejno overili prek vaše `az login` seje.

### Korak 5: Namestitev Python odvisnosti

```bash
pip install -r requirements.txt
```

Priporočamo, da to izvedete v okviru virtualnega okolja, ki ste ga prej ustvarili.

## Izbirna nastavitev: Azure AI Search (5. in 16. lekcija)

Zvezki iz 5. lekcije (Agentic RAG) in 16. lekcije delujejo takoj s **podatkovno bazo v pomnilniku** — brez dodatnih Azure virov. Če jih želite povezati z dejanskim **Azure AI Search** indeksom, upoštevajte, da **zvezek iz 16. lekcije trenutno uporablja avtentikacijo na osnovi ključa**: preklaplja z iskanja v pomnilniku na Azure AI Search samo, če sta nastavljena **tako** `AZURE_SEARCH_SERVICE_ENDPOINT` **kot** `AZURE_SEARCH_API_KEY`, sicer ostane na iskanju v pomnilniku — zato morate za uporabo pravega indeksa nastaviti tudi administratorski ključ. Priporočeni pristop za avtentikacijo brez ključa v vaši produkcijski kodi je Microsoft Entra ID (RBAC), kar je skladno s tokom `az login`, ki se uporablja povsod drugje v tem tečaju.

Spodnji koraki RBAC veljajo za vzorčne primere iz vodnika za nastavitev in vašo lastno kodo. Ne omogočajo avtentikacije brez ključa v zvezku 16. lekcije; ta še vedno zahteva tako končno točko kot administratorski ključ za uporabo Azure AI Search.

1. **Omogočite dostop na osnovi vlog** za vašo iskalno storitev:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Dodelite si zahtevane vloge** (ustvarjanje/nalaganje indeksov in poizvedbe):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodajte končno točko** v vašo `.env` datoteko:

| Spremenljivka | Kje jo najti |
|--------------|------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → vaš **Azure AI Search** vir → **Pregled** → URL |
| `AZURE_SEARCH_API_KEY` | Potrebno (s končno točko) za omogočanje Azure AI Search v zvezku Lekcija 16, ki uporablja preverjanje pristnosti na osnovi ključa. Azure portal → **Nastavitve** → **Ključi** → primarni skrbniški ključ |

> **Zakaj brez ključa?** Skrbniški ključi omogočajo poln zapisovalni dostop do vaše iskalne storitve in se lahko razkrijejo preko `.env` datotek. Z RBAC se namesto tega uporablja vaša `az login` identiteta — isti vzorec brezključne Entra ID, ki ga uporabljajo zvezki tečaja (prek `AzureCliCredential` / `DefaultAzureCredential`). Glejte [Povezovanje z Azure AI Search z uporabo vlog](https://learn.microsoft.com/azure/search/search-security-rbac).

Glejte [navodila za nastavitev Azure AI Search](./AzureSearch.md) za polne primere ustvarjanja indeksov v Pythonu in .NET.

## Dodatna nastavitev za lekcije, ki neposredno kličejo Azure OpenAI (lekcije 6 in 8)

Nekateri zvezki v lekcijah 6 in 8 kličejo **Azure OpenAI** neposredno (z uporabo **Responses API**) namesto, da bi šli skozi Microsoft Foundry projekt. Ti primeri so prej uporabljali GitHub modele, ki so zastareli in ne podpirajo Responses API. Dodajte te spremenljivke v vašo datoteko `.env`:

| Spremenljivka | Kje jo najti |
|-------------|-------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → vaš **Azure OpenAI** vir → **Tipke in Endpoint** → Endpoint (npr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Ime vašega nameščenega modela (npr. `gpt-5-mini`), ki podpira Responses API |
| `AZURE_OPENAI_API_KEY` | Izbirno — samo če uporabljate preverjanje pristnosti preko ključev namesto `az login` / Entra ID |

> Responses API uporablja stabilen `/openai/v1/` endpoint, zato `api-version` ni potreben. Prijavite se z `az login` za uporabo preverjanja pristnosti Entra ID brez ključa.

## Alternativni ponudnik: MiniMax (združljiv z OpenAI)

[MiniMax](https://platform.minimaxi.com/) ponuja modele z velikim kontekstom (do 204K tokenov) preko API-ja, združljivega z OpenAI. Ker Microsoft Agent Frameworkov `OpenAIChatClient` deluje z vsakim endpointom, združljivim z OpenAI, lahko MiniMax uporabite kot nadomestek za lekcije, ki uporabljajo `OpenAIChatClient`.

Dodajte te spremenljivke v vašo `.env` datoteko:

| Spremenljivka | Kje jo najti |
|-------------|------------|
| `MINIMAX_API_KEY` | [MiniMax Platforma](https://platform.minimaxi.com/) → API Tipke |
| `MINIMAX_BASE_URL` | Uporabite `https://api.minimax.io/v1` (privzeta vrednost) |
| `MINIMAX_MODEL_ID` | Ime modela za uporabo (npr. `MiniMax-M3`) |

**Primer modeli**: `MiniMax-M3` (priporočeno), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (hitrejši odgovori). Imena modelov in razpoložljivost se lahko spreminjata skozi čas, dostop do določenega modela pa je lahko odvisen od vašega računa.

Vzorce kode, ki uporabljajo `OpenAIChatClient` (npr. delovni tok rezervacije hotela lekcije 14), bodo samodejno zaznali in uporabili vašo MiniMax konfiguracijo, ko bo nastavljeno `MINIMAX_API_KEY`.

## Alternativni ponudnik: Novita AI (združljiv z OpenAI)

[Novita AI](https://novita.ai/llm-api) zagotavlja OpenAI združljiv API za odprtokodne in napredne LLM-je (DeepSeek, Llama, Qwen in več). Ker Microsoft Agent Frameworkjev `OpenAIChatClient` deluje z vsakim OpenAI združljivim končnim točkam, lahko Novita AI uporabljate kot neposredno alternativo Azure OpenAI ali OpenAI.

Dodajte te spremenljivke v vašo datoteko `.env`:

| Spremenljivka | Kje jo najti |
|--------------|--------------|
| `NOVITA_API_KEY` | [Novita AI nadzorna plošča](https://novita.ai/settings/key-management) → API ključi |
| `NOVITA_BASE_URL` | Uporabi `https://api.novita.ai/openai/v1` (privzeta vrednost) |
| `NOVITA_MODEL_ID` | Ime modela za uporabo (npr. `moonshotai/kimi-k3`) |

**Primer modeli**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI gosti tudi številne druge odprtokodne družine modelov (Llama, Qwen, GLM in več) — poglejte [Novita AI knjižnico modelov](https://novita.ai/llm-api) za trenutni seznam razpoložljivih modelov in njihovih ID-jev.

Trenutni vzorci samodejno ne uporabljajo `NOVITA_*` spremenljivk. Za uporabo Novita AI posredujte te vrednosti izrecno pri sestavljanju `OpenAIChatClient` v vzorcu, ki ga izvajate.

## Alternativni ponudnik: Foundry Local (Zaganjanje modelov na napravi)

[Foundry Local](https://foundrylocal.ai) je lahkotno runtime okolje, ki prenese, upravlja in streže jezikovne modele **popolnoma na vaši lastni napravi** preko OpenAI združljivega API-ja — brez potrebe po oblaku.

Ker Microsoft Agent Frameworkjev `OpenAIChatClient` deluje z vsakim OpenAI združljivim končnim točkam, je Foundry Local neposredna lokalna alternativa Azure OpenAI.

**1. Namestite Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Prenesite in zaženite model** (to prav tako zažene lokalno storitev):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Namestite Python SDK**, ki se uporablja za nalaganje modela in zagon lokalne končne točke:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Usmerite Microsoft Agent Framework na vaš lokalni model:**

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

> **Opomba:** Foundry Local ponuja OpenAI združljivo končno točko za **Chat Completions**. Uporabljajte jo za lokalni razvoj in primere brez povezave. Za poln nabor funkcij **Responses API** (statični pogovori itd.) uporabite Azure OpenAI ali Microsoft Foundry projekt.

## Dodatna nastavitev za lekcijo 8 (Bing Grounding Workflow)

Pogojni potek dela v lekciji 8 uporablja **Bing grounding** preko Microsoft Foundry. Če nameravate zagnati ta vzorec, dodajte to spremenljivko v vašo datoteko `.env`:

| Spremenljivka | Kje jo najti |
|--------------|--------------|
| `BING_CONNECTION_ID` | Microsoft Foundry portal → vaš projekt → **Management** → **Connected resources** → vaša Bing povezava → kopirajte ID povezave |

## Odpravljanje težav

### Napake preverjanja SSL certifikata na macOS

Če uporabljate macOS in naletite na napako, kot je:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

To je poznana težava s Pythonom na macOS, kjer sistemskih SSL certifikatov ni samodejno zaupanja vrednih. Poskusite naslednje rešitve po vrstnem redu:

**Možnost 1: Zaženite Pythonov skript za namestitev certifikatov (priporočeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnost 2: Uporabite `connection_verify=False` v vašem zvezku (samo za GitHub Models zvezke)**

V zvezku Lekcija 6 (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) je že vključen komentiran obvoz. Odkomentirajte `connection_verify=False`, ko naletite na napake s certifikati:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Opozorilo:** Onemogočanje preverjanja SSL (`connection_verify=False`) zmanjša varnost, saj preskoči validacijo certifikata. Uporabljajte to le kot začasno rešitev v razvojnih okoljih. Nikoli ga ne uporabljajte v produkciji.

**Možnost 3: Namestite in uporabite `truststore`**

```bash
pip install truststore
```

Nato dodajte naslednje na začetek vašega zvezka ali skripte pred izvajanjem omrežnih klicev:

```python
import truststore
truststore.inject_into_ssl()
```

## Zagozdeni nekje?

Če imate težave pri izvajanju te nastavitve, pridružite se našemu <a href="https://discord.gg/kzRShWzttr" target="_blank">Discordu Azure AI Skupnosti</a> ali <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ustvarite težavo</a>.

## Naslednja lekcija

Sedaj ste pripravljeni za zagon kode za ta tečaj. Veselo raziskovanje sveta AI agentov!

[Uvod v AI agente in primere uporabe agentov](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->