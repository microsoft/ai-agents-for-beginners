# Kursuse seadistamine

## Sissejuhatus

Selles õppetükis käsitletakse, kuidas kursuse koodinäiteid käivitada&#46;

## Liitu teiste õppijatega ja küsi abi

Enne hoidla kloonimist liitu [AI Agents For Beginnersi Discordi kanaliga](https://aka.ms/ai-agents/discord) et saada abi seadistamisel, küsida kursuse kohta või suhelda teiste õppijatega&#46;

## Klooni see hoidla või tee sellest fork

Alustamiseks klooni GitHubi hoidla või tee sellest fork&#46; Nii saad kursuse materjalidest enda versiooni, mida käivitada, testida ja kohandada!

Selleks klõpsa lingil <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">tee hoidlast fork</a>

Nüüd peaks sul olema kursusest oma fork järgmise lingi kaudu&#58;

![Forkitud hoidla](../../../translated_images/et/forked-repo.33f27ca1901baa6a.webp)

### Pinnapealne kloonimine (soovitatav töötoa jaoks / Codespaces)

  >Kogu hoidla võib olla suur (~3 GB) kui laadid alla kogu ajaloo ja kõik failid&#46; Kui osaled ainult töötoas või vajad vaid mõne õppetüki kaustu, laadib pinnapealne kloonimine (või osaline kloonimine) alla palju vähem andmeid&#46;

#### Kiire pinnapealne kloonimine — minimaalne ajalugu, kõik failid

Asenda `<your-username>` allolevates käskudes oma forgi URL&#45;iga (või soovi korral algse hoidla URL&#45;iga).

Ainult kõige uuema muudatuste ajaloo kloonimiseks (väike allalaaditav maht):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Kindla haru kloonimiseks&#58;

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Osaline (hõre) kloonimine — minimaalsed failisisud ja ainult valitud kaustad

See kasutab osalist kloonimist ja hõredat väljavõtet (vajab Git 2&#46;25 või uuemat versiooni; soovitatav on uuem Git, mis toetab osalist kloonimist):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Liigu hoidla kausta&#58;

```bash
cd ai-agents-for-beginners
```

Seejärel määra, milliseid kaustu soovid (allolevas näites on kaks kausta):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Pärast kloonimist ja failide kontrollimist, kui vajad ainult faile ning soovid kettaruumi vabastada (ilma Giti ajaloota), kustuta hoidla metaandmed (💀tagasipöördumatu — kaotad kõik Giti funktsioonid):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespacesi kasutamine (soovitatav, et vältida suurte failide kohalikku allalaadimist)

- Loo selle hoidla jaoks uus Codespace, kasutades [GitHubi kasutajaliidest](https://github.com/codespaces).  

- käivita vastloodud Codespace&#39;i terminalis üks ülaltoodud pinnapealse või/hõreda kloonimise käskudest, et tuua Codespace&#39;i tööruumi ainult vajalikud õppetükkide kaustad&#46;
- Valikuline&#58; pärast Codespacesis kloonimist eemalda &#46;git, et lisaruumi vabastada (vaata ülaltoodud eemaldamiskäske).
- Märkus&#46; Kui eelistad avada hoidla otse Codespacesis (ilma täiendava kloonimiseta), arvesta, et Codespaces loob arenduskonteineri keskkonna ja võib siiski eraldada rohkem ressursse, kui vajad&#46;

#### Nõuanded

- Kui soovid muudatusi teha ja need sisse kanda/asenda kloonimise URL alati oma forgi URL&#45;iga&#46;
- Kui vajad hiljem rohkem ajalugu või faile, saad need hankida või kohandada hõredat väljavõtet nii, et see hõlmaks lisakaustu&#46;

## Koodi käivitamine

See kursus sisaldab Jupyteri märkmikke, mille abil saad praktilise kogemuse tehisintellekti agentide loomisel&#46;

Foundry märkmikud kasutavad **Microsoft Agent Frameworki (MAF)**. `FoundryChatClient` saadab päringud sinu Foundry projekti **Responses API&#45;le&#46;**. Agent ja selle Pythoni tööriistad töötavad tuumas; väljakutse `as_agent()` ei avalda majutatud agenti&#46;

Alltoodud juhised kehtivad `*-python-agent-framework.ipynb` märkmikele&#46; Teistel Pythoni näidetel, sealhulgas eraldi Azure OpenAI ja kohalike mudelite märkmikel, on oma eeltingimused&#46;

## Nõuded

- Python 3&#46;12 või uuem
  - **MÄRKUS**: Kui Python 3&#46;12 pole installitud, installi see kindlasti&#46; Seejärel loo virtuaalkeskkond käsuga python3&#46;12, et requirements&#46;txt&#45;failist paigaldataks õiged versioonid&#46;
  
    >Näide

    Loo Pythoni virtuaalkeskkonna kaust&#58;

    ```bash
    python -m venv venv
    ```

    Seejärel aktiveeri virtuaalkeskkond&#58;

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- &#46;NET 10 või uuem&#58; &#46;NET&#45;i kasutavate koodinäidete jaoks installi kindlasti [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem versioon&#46; Seejärel kontrolli installitud &#46;NET SDK versiooni&#58;

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — vajalik autentimiseks&#46; Installi aadressilt [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure&#39;i tellimus** — Microsoft Foundry ja Microsoft Foundry Agent Service&#39;i kasutamiseks&#46;
- **Microsoft Foundry projekt** — juurutatud mudeliga projekt (nt `gpt-5-mini`)&#46; Vaata allpool [1&#46; sammu](#step-1-create-a-microsoft-foundry-project) &#46;

Selle hoidla juurkaustas on `requirements.txt` fail, mis sisaldab koodinäidete käivitamiseks vajalikke Pythoni pakette&#46;

Saad need installida, käivitades terminalis hoidla juurkaustas järgmise käsu&#58;

```bash
pip install -r requirements.txt
```

Soovitame luua Pythoni virtuaalkeskkonna, et vältida konflikte ja probleeme&#46;

## VSCode&#39;i seadistamine

Veendu, et kasutad VSCode&#39;is õiget Pythoni versiooni&#46;

![pilt](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ja Microsoft Foundry Agent Service&#39;i seadistamine

### 1&#46; samm&#58; loo Microsoft Foundry projekt

Märkmike käivitamiseks on vaja Microsoft Foundry **projekti** juurutatud mudeliga&#46; Kui sul on juba sellisele projektile juurdepääs, jätka 2&#46; sammuga&#46; Vastasel juhul loo projekt praeguses Microsoft Foundry keskkonnas; keskust pole vaja&#46;

1. Ava [ai.azure.com](https://ai.azure.com) ja logi sisse oma Azure&#39;i kontoga&#46;
2. Vali **Loo projekt** ja järgi projekti loomiseks kuvatavaid juhiseid&#46;
3. Ava projektis **Koosta** → **Mudelid**, vali toetatud mudel ja juuruta see&#46;

### 2&#46; samm&#58; leia projekti lõpp&#45;punkt ja mudeli juurutuse nimi

Microsoft Foundry portaalis ava oma projekt&#58;

- **Projekti lõpp&#45;punkt** — ava **Ülevaade** leht ja kopeeri lõpp&#45;punkti URL&#46;

![Projekti ühendusstring](../../../translated_images/et/project-endpoint.8cf04c9975bbfbf1.webp)

- **Mudeli juurutuse nimi** — ava **Koosta** → **Mudelid**, vali juurutatud mudel ja märgi üles selle juurutuse nimi&#46;

### 3&#46; samm&#58; logi Azure&#39;i sisse käsuga `az login`

Käivita `az login` terminalis **arvutis või Codespace&#39;is, kus töötab sinu Jupyteri tuum**. Vali 1&#46; sammus loodud projekti sisaldav tellimus&#46;

#### Isiklikud Microsofti kontod

Isikliku Microsofti kontoga (näiteks `@hotmail.com` või `@outlook.com`) saab neid märkmikke kasutada Azure&#39;i tasuta või tarbimispõhise tellimusega&#46; Sa ei **pea** kasutama töö&#45; ega koolikontot või looma uut rentnikku&#46; Sinu tellimus on juba seotud Microsoft Entra rentnikuga, mida sageli nimetatakse **vaikekataloogiks**. Sul on endiselt vaja saadaolevat mudelijuurutust ja kvooti; mudelipäringud võivad olla tasulised&#46;

Azure&#39;i portaalis lülitu oma tellimust sisaldavasse kataloogi ja kopeeri **Microsoft Entra ID → Ülevaade → Rentniku ID**. Kui CLI&#45;s on juba valitud õige tellimus, annab `az account show --query tenantId -o tsv` sama ID&#46; Asenda allolevad kohatäited (sealhulgas nurksulgudes olevad kohatäited):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Miks? `az login`?** Need märkmikud kasutavad `AzureCliCredential` ja seega CLI&#45;s valitud identiteeti, mitte muud sinu redaktoris vahemällu salvestatud kontot&#46; Mudeli API&#45;võtit pole vaja&#46; Tavaliselt ei **pea** edastama `--scope`&#58; SDK hangib teenuse jaoks loa&#46; Kui CLI palub sul Foundry sihtrühma jaoks selgesõnaliselt uuesti sisse logida, kasuta `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`&#46; Säilita `https://` prefiks&#46;

#### Anna õppijale projektile juurdepääs

Nende märkmike käivitamiseks olemasoleva juurutuse vastu kasuta rolli **Foundry kasutaja** (varasema nimega **Azure AI kasutaja**) sellel **Foundry projektil**, või samaväärseid andmetasandi õigusi, mis päranduvad selle emaressursilt&#46; See roll võimaldab teha projektipäringuid ja luua agente&#46; Azure&#39;i ressursi vaatamise või haldamise õigus ei anna iseenesest andmetasandi juurdepääsu&#46; Projekti loomine ja mudeli juurutamine 1&#46; sammus on eraldi haldustoimingud&#46;

Projekti jaotises **Juurdepääsu reguleerimine (IAM)**, kontrolli enne rolli lisamist õppija juurdepääsu&#46; Vajaduse korral palu kellelgi, kellel on selle ulatuse rollide määramise õigus (näiteks **omanikul** seal) käivitada järgmine käsk&#46; Kasuta õppija **kasutajaobjekti ID&#45;d projekti rentnikus**, mitte tema e&#45;posti aadressi, rentniku ID&#45;d ega tellimuse ID&#45;d&#46; Õppija saab selle pärast sisselogimist käsuga `az ad signed-in-user show --query id -o tsv`&#46; Kopeeri projekti täielik Azure&#39;i **ressursi ID** (mis lõpeb väärtusega `/accounts/<account>/projects/<project>`) portaalis kuvatud atribuutidest; see **ei ole** HTTPS&#45;lõpp&#45;punkt&#46;

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

See on stabiilne rolli ID, mida soovitatakse juhendis [Microsoft Learn&#58; Foundry rollipõhine juurdepääsu reguleerimine](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)&#46; Uue määrangu jõustumiseks võib kuluda mõni minut&#46;

### 4&#46; samm&#58; loo oma `.env` fail

Kopeeri näidisfail&#58;

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Ava `.env` ja täida need kaks väärtust&#58;

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Muutuja | Kust leida |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portaal → sinu projekt → **Ülevaade** leht |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portaal → **Koosta** → **Mudelid** → juurutatud mudeli juurutuse nimi |
| `AZURE_TENANT_ID` (valikuline) | Määra väärtuseks 3&#46; sammus leitud rentniku ID, et suunata loa päringud projekti kataloogi&#46; Jäta määramata, kui soovid kasutada CLI aktiivset kataloogi&#46; |

Enamiku õppetükkide jaoks sellest piisab! Märkmikud autendivad automaatselt sinu `az login` seansi kaudu&#46;

### 5&#46; samm&#58; installi Pythoni sõltuvused

```bash
pip install -r requirements.txt
```

Käivita see varem loodud virtuaalkeskkonnas ja vali seejärel see keskkond märkmiku Jupyteri tuumaks&#46;

### Kontrolli seadistust

- [ ] Käivita `az account show` tuuma keskkonnas&#46; Kontrolli, et `tenantId` ja tellimus `id` vastaksid Azure&#39;i portaalis Foundry projekti juures näidatud kataloogile ja tellimusele&#46;
- [ ] Käivita `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`&#46; Ajatempel tähendab, et Entra väljastas Foundry loa; päring väldib loa enda kuvamist&#46; See ei **kontrolli** projektiõigusi&#46;
- [ ] Ava selle tellimuse Foundry ressurss ja projekt&#46; Võrdle selle **Ülevaade → Projekti lõpp&#45;punkti** väärtust muutujaga `AZURE_AI_PROJECT_ENDPOINT` oma `.env`failis, sealhulgas konto hostinime ja `/api/projects/<project-name>`&#46; Kontrolli sama projekti juurutuse nime&#46; Ainuüksi URL ei näita tellimust ega rentnikku&#46;
- [ ] Pärast `az login`, `az account set` või `.env` muutmist taaskäivita Jupyteri tuum ja käivita märkmik seejärel esimesest lahtrist&#46; Eelkontroll kontrollib seadistust ja loa hankimist; teenusele juurdepääsu kontrollib esimene agendi käivitamine&#46; Abi küsides ära jaga lube ega redigeerimata kontoteavet&#46;

## Valikuline seadistus&#58; Foundry IQ (Azure AI Search; 5&#46; ja 16&#46; õppetükk)

5&#46; ja 16&#46; õppetükis kasutatakse vaikimisi **mälusisest teadmistebaasi** &#46; 5&#46; õppetükk ei võta Searchi teenusega kunagi ühendust&#46; 16&#46; õppetükk kasutab olemasolevat indeksit ainult siis, kui määratud on **mõlemad** `AZURE_SEARCH_SERVICE_ENDPOINT` ja `AZURE_SEARCH_API_KEY` &#46; See teeb indeksis ainult päringuid, seega kasuta **päringuvõtit**, mitte administraatorivõtit&#46; Vaata [16&#46; õppetüki eeltingimusi](../16-deploying-scalable-agents/README.md#prerequisites) indeksi väljade kohta&#46;

Alltoodud RBAC&#45;i juhised kehtivad eraldi indeksi loomise juhendi ja sinu enda koodi kohta&#46; Jäta need märkmike puhul vahele; need ei luba 16&#46; õppetükis Searchi võtmeta kasutamist&#46;

1. **Luba rollipõhine juurdepääs** oma otsinguteenuses&#58;

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Määra endale vajalikud rollid** (loomiseks/indeksite laadimiseks ja päringute tegemiseks):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lisa lõpp&#45;punkt** oma `.env` faili&#58;

| Muutuja | Kust leida |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure&#39;i portaal → sinu **Azure AI Searchi** ressurss → **Ülevaade** → URL |
| `AZURE_SEARCH_API_KEY` | Valikulise 16&#46; õppetüki integratsiooni jaoks&#58; Azure&#39;i portaal → sinu otsinguteenus → **Sätted** → **Võtmed** → **Päringuvõtmete haldamine** |

> **Miks kasutada võtmeteta autentimist??** Administraatorivõtmed annavad täieliku kirjutusõiguse sinu otsinguteenusele ja võivad lekkida `.env` failide kaudu&#46; RBAC&#45;i korral kasutatakse hoopis sinu `az login` identiteeti — sama võtmeteta Entra ID mustrit, mida kasutavad kursuse märkmikud (kaudu `AzureCliCredential` / `DefaultAzureCredential`)&#46; Vaata [Azure AI Searchiga ühenduse loomine rollide abil](https://learn.microsoft.com/azure/search/search-security-rbac).

Vaata [Azure AI Searchi seadistusjuhendist](./AzureSearch.md) täielikke indeksi loomise näiteid Pythoni ja &#46;NET&#45;i kohta&#46;

## Täiendav seadistus märkmikele, mis kasutavad otse Azure OpenAI&#45;d

Õppetunni 2 Azure OpenAI variant ja õppetunni 6 süsteemiteate märkmik kutsuvad **Azure OpenAI** otse, mitte Foundry projekti kaudu. Määra järgmised muutujad ainult nende näidiste jaoks, mis neid kasutavad; need pole vajalikud `*-python-agent-framework.ipynb`.

| Muutuja | Kust see leida |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure’i portaal → sinu **Azure OpenAI** ressurss → **Võtmed ja lõpp-punkt** → lõpp-punkt (nt `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | juurutatud mudeli nimi (nt `gpt-5-mini`) mis toetab Responses API-t |
| `AZURE_OPENAI_API_KEY` | Valikuline — ainult juhul, kui kasutad võtmega autentimist, mitte `az login` / Entra ID |

> Responses API kasutab stabiilset `/openai/v1/` lõpp-punkti, seega `api-version` pole vaja. Logi sisse kasutades `az login` et kasutada võtmeta Entra ID autentimist.

## Alternatiivne pakkuja: MiniMax (OpenAI-ga ühilduv)

[MiniMax](https://platform.minimaxi.com/) pakub suure kontekstiaknaga mudeleid (kuni 204K tokeniga) OpenAI-ga ühilduva API kaudu. Kuna Microsoft Agent Frameworki `OpenAIChatClient` toimib mis tahes OpenAI-ga ühilduva lõpp-punktiga, saad MiniMaxi kasutada otseasendusena õppetundides, kus kasutatakse `OpenAIChatClient`.

Lisa need muutujad oma `.env` faili:

| Muutuja | Kust see leida |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMaxi platvorm](https://platform.minimaxi.com/) → API-võtmed |
| `MINIMAX_BASE_URL` | Kasuta `https://api.minimax.io/v1` (vaikeväärtust) |
| `MINIMAX_MODEL_ID` | Kasutatav mudeli nimi (nt `MiniMax-M3`) |

**Näidismudelid**: `MiniMax-M3` (soovitatav), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (kiiremad vastused). Mudelite nimed ja saadavus võivad aja jooksul muutuda ning konkreetse mudeli kasutusõigus võib sõltuda sinu kontost.

Koodinäidised, mis kasutavad `OpenAIChatClient` (nt õppetunni 14 hotelli broneerimise töövoog) tuvastavad ja kasutavad sinu MiniMaxi konfiguratsiooni automaatselt, kui `MINIMAX_API_KEY` on määratud.

## Alternatiivne pakkuja: Novita AI (OpenAI-ga ühilduv)

[Novita AI](https://novita.ai/llm-api) pakub avatud lähtekoodiga ja tipptasemel LLM-ide jaoks OpenAI-ga ühilduvat API-t (DeepSeek, Llama, Qwen ja muud). Kuna Microsoft Agent Frameworki `OpenAIChatClient` toimib mis tahes OpenAI-ga ühilduva lõpp-punktiga, saad Novita AI-d kasutada Azure OpenAI või OpenAI otseasendusena.

Lisa need muutujad oma `.env` faili:

| Muutuja | Kust see leida |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI juhtpaneel](https://novita.ai/settings/key-management) → API-võtmed |
| `NOVITA_BASE_URL` | Kasuta `https://api.novita.ai/openai/v1` (vaikeväärtust) |
| `NOVITA_MODEL_ID` | Kasutatav mudeli nimi (nt `moonshotai/kimi-k3`) |

**Näidismudelid**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI majutab ka paljusid teisi avatud lähtekoodiga mudeliperesid (Llama, Qwen, GLM ja muud) — vaata [Novita AI mudelite kogu](https://novita.ai/llm-api) et näha praegust saadaolevate mudelite loendit ja nende mudeli-ID-sid.

Praegused näidised ei kasuta automaatselt `NOVITA_*` muutujaid. Novita AI kasutamiseks edasta need väärtused selgesõnaliselt, kui lood `OpenAIChatClient` käivitatavas näites.

## Alternatiivne pakkuja: Foundry Local (Käivita mudeleid seadmes)

[Foundry Local](https://foundrylocal.ai) on kerge käituskeskkond, mis laadib keelemudeleid alla, haldab neid ja pakub neid kasutamiseks **täielikult sinu enda arvutis** OpenAI-ga ühilduva API kaudu — pilve pole vaja.

Kuna Microsoft Agent Frameworki `OpenAIChatClient` toimib mis tahes OpenAI-ga ühilduva lõpp-punktiga, on Foundry Local Azure OpenAI otseasendaja sinu arvutis.

**1. Paigalda Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Laadi mudel alla ja käivita see** (see käivitab ka kohaliku teenuse):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Paigalda Pythoni SDK** mida kasutatakse mudeli laadimiseks ja kohaliku lõpp-punkti käivitamiseks:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Suuna Microsoft Agent Framework oma kohaliku mudeli juurde:**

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

> **Märkus:** Foundry Local pakub OpenAI-ga ühilduvat **Chat Completionsi** lõpp-punkti. Kasuta seda kohalikuks arenduseks ja võrguühenduseta olukordades. Täieliku **Responses API** funktsioonide komplekti jaoks (olekupõhised vestlused jne)kasuta Azure OpenAI-d või Microsoft Foundry projekti.

## Õppetunni 8 täiendav seadistus (Bing Groundingi töövoog)

Õppetunni 8 tingimusliku töövoo näidis kasutab funktsiooni **Grounding with Bing Search**. Selleks on vaja eraldi tasulist Bingi ressurssi, mis on sinu Foundry projektiga ühendatud, ning tööriista toetavat mudelijuurutust. Palu projekti administraatoril ressurss ette valmistada ja ühendada; igapäevased märkmiku kasutajad vajavad ainult luba olemasoleva projektiühenduse kasutamiseks. Vt [Bing Searchi tööriistadega Grounding-agendid](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) praeguseid seadistamisjuhiseid.

Määra see muutuja failis `.env` kui plaanid näidist käivitada:

| Muutuja | Kust see leida |
|----------|-----------------|
| `BING_CONNECTION_ID` | Ava oma Foundry projektis **Ühendused**, vali Bingi otsingu ühendus ja kopeeri selle täielik projektiühenduse ID. Vt [Bing Searchi seadistusjuhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Tõrkeotsing

### „Autentimine rentniku vastu nurjus” või AADSTS-i vead

Kontrolli projekti kataloogi, seejärel käivita `az login --tenant "<tenant-id>"` ja vali selle tellimus uuesti. Kui määrasid `AZURE_TENANT_ID`, peab see ühtima. Lõpeta kõik interaktiivsed MFA- või nõusolekutoimingud. Kui viga püsib, kasuta selle diagnoosimiseks konkreetset AADSTS-koodi; uue kataloogi loomine ei anna juurdepääsu olemasolevale projektile.

### 401 või 403 PermissionDenied

Tavaliselt **401** tähendab, et teenus ei aktsepteerinud luba: kontrolli sisselogimist, rentnikku, projekti lõpp-punkti ja loa sihtrühma jaotises [Seadistuse kontrollimine](#verify-your-setup). Eduka loa hankimise järel saadud **403** tähendab tavaliselt, et sisselogitud identiteedil puudub selle projekti jaoks roll **Foundry User** . Kontrolli enne uuesti proovimist tegelikku määrangut, ulatust ja levimiseks kuluvat aega. Azure OpenAI mudeli otsekutse edukus ei tõesta juurdepääsu Foundry Agent Service’ile.

### Terminal töötab, aga märkmik mitte

Kasuta VS Code’is valikut **Vali kernel** et valida Pythoni keskkond, kuhu paigaldasid `requirements.txt`. Kui sa pole kindel, kontrolli seda `import sys; print(sys.executable)` märkmikus. Kohalikul terminalil, kaugkernelil ja Codespace’il võivad olla erinevad CLI seansid. Logi sisse seal, kus kernel töötab, kontrolli, ega kestamuutujad pole aegunud, ning veendu, et need ei kirjuta üle `.env`, taaskäivita kernel ja käivita uuesti alates esimesest lahtrist. VS Code’i Azure’i konto võib erineda kontost `az account show`; need märkmikud kasutavad teadlikult viimast.

Kui mõni teine näidis kasutab `DefaultAzureCredential`, [selle mandaadiketis](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) võidakse enne CLI-d valida keskkonnas seadistatud teenuseidentiteet, hallatav identiteet või vahemällu salvestatud VS Code’i identiteet. Kontrolli, millisel identiteedil on projektiroll. Kohalikus CLI-põhises harjutuses kasuta `AzureCliCredential` selle asemel, et määrata õigused valele identiteedile.

### Windowsis sisselogimisaken ei tööta või ei avane kaugkeskkonnas

Windowsi veebikontode halduri (WAM-i) vea korral proovi brauseriga sisselogimist: käivita `az config set core.enable_broker_on_windows=false`, seejärel `az login --tenant "<tenant-id>"`. WAM-i taastamiseks määra suvand tagasi väärtusele `true` . Codespace’i, SSH või muu brauserita keskkonna puhul käivita kaugterminalis `az login --tenant "<tenant-id>" --use-device-code` **ja järgi selle juhiseid. Vt** interaktiivset Azure CLI-sse sisselogimist [juhiseid.](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL-sertifikaadi kontrollimise vead macOS-is

Kui kasutad macOS-i ja ilmneb näiteks järgmine viga:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

See on teadaolev Pythoni probleem macOS-is, kus süsteemi SSL-sertifikaate ei usaldata automaatselt. Proovi järgmisi lahendusi järjest:

**1. võimalus: käivita Pythoni sertifikaatide paigaldamise skript (soovitatav)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2. võimalus: paigalda ja kasuta `truststore`**

```bash
pip install truststore
```

Seejärel lisa enne võrgupäringute tegemist oma märkmiku või skripti algusesse järgmine:

```python
import truststore
truststore.inject_into_ssl()
```

## Kuskil takerdusid?

Kui selle seadistuse käivitamisel tekib probleeme, liitu meiega <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discordis</a> või <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">loo probleemikirje</a>.

## Järgmine õppetund

Nüüd saad selle kursuse koodi käivitada. Head AI-agentide maailma tundmaõppimist! 

[Sissejuhatus AI-agentidesse ja agentide kasutusjuhtudesse](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->