# Kursuse seadistamine

## Sissejuhatus

Selles õppetükis käsitleme, kuidas käivitada selle kursuse koodinäiteid&#46;

## Liitu teiste õppijatega ja saa abi

Enne hoidla kloonimist liitu [AI Agents For Beginnersi Discordi kanaliga](https://aka.ms/ai-agents/discord) et saada abi seadistamisel, esitada kursuse kohta küsimusi või suhelda teiste õppijatega&#46;

## Klooni või hargi see hoidla

Alustamiseks klooni või hargi GitHubi hoidla&#46; Nii saad kursusematerjalist oma versiooni, milles saad koodi käivitada, katsetada ja muuta!

Seda saad teha, klõpsates lingil <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">hargi hoidla</a>

Nüüd peaks sul olema selle kursuse enda hargitud versioon järgmisel lingil&#58;

![Hargitud hoidla](../../../translated_images/et/forked-repo.33f27ca1901baa6a.webp)

### Pinnapealne kloonimine (töötoa jaoks soovitatav / Codespaces)

  >Kogu hoidla võib olla suur (~3 GB) kui laadid alla kogu ajaloo ja kõik failid&#46; Kui osaled ainult töötoas või vajad vaid mõne õppetüki kaustu, laadib pinnapealne kloonimine (või valikuline kloonimine) alla palju vähem&#46;

#### Kiire pinnapealne kloonimine — minimaalne ajalugu, kõik failid

Asenda `<your-username>` allolevates käskudes oma hargi URL&#45;iga (või soovi korral algse hoidla URL&#45;iga).

Ainult viimaste sissekannete ajaloo kloonimiseks (väike allalaaditav maht):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Kindla haru kloonimiseks&#58;

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Osaline (valikuline) kloonimine — minimaalselt faile ja ainult valitud kaustad

See kasutab osalist kloonimist ja valikulist väljavõtet (vajab Git 2&#46;25 või uuemat; soovitatav on kasutada tänapäevast Giti, mis toetab osalist kloonimist):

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

Kui kloonimine on lõpetatud ja failid kontrollitud ning vajad ainult faile ja soovid ruumi vabastada (ilma Giti ajaloota), kustuta hoidla metaandmed (💀tagasipööramatu toiming — kaotad kõik Giti funktsioonid):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespacesi kasutamine (soovitatav, et vältida suuri kohalikke allalaadimisi)

- Loo sellele hoidlale uus Codespace, kasutades [GitHubi kasutajaliidest](https://github.com/codespaces).  

- Käivita äsja loodud Codespace&#39;i terminalis üks ülaltoodud pinnapealse või/valikulise kloonimise käskudest, et tuua Codespace&#39;i tööruumi ainult vajalikud õppetükkide kaustad&#46;
- Valikuline&#58; pärast Codespacesis kloonimist eemalda &#46;git, et lisaruumi vabastada (vaata eemaldamiskäske ülalt).
- Märkus&#46; Kui eelistad avada hoidla otse Codespacesis (ilma täiendava kloonimiseta), arvesta, et Codespaces loob arenduskeskkonna ja võib siiski ette valmistada rohkem, kui vajad&#46;

#### Nõuanded

- Kui soovid muudatusi teha ja sisse kanda, asenda kloonimise URL alati oma hargi URL&#45;iga/sissekanne&#46;
- Kui vajad hiljem rohkem ajalugu või faile, saad need alla laadida või muuta valikulist väljavõtet nii, et see hõlmaks lisakaustu&#46;

## Koodi käivitamine

See kursus sisaldab Jupyteri märkmikke, mida saad kasutada praktiliseks AI&#45;agentide loomise kogemuseks&#46;

Foundry märkmikud kasutavad **Microsoft Agent Frameworki (MAF)**. `FoundryChatClient` saadab päringuid sinu Foundry projekti **Responses API&#45;le**. Agendi ja selle Pythoni tööriistad käivitatakse tuumas; funktsiooni kutsumine `as_agent()` ei avalda majutatud agenti&#46;

Alltoodud juhised kehtivad `*-python-agent-framework.ipynb` märkmike kohta&#46; Teistel Pythoni näidetel, sealhulgas eraldi Azure OpenAI ja kohaliku mudeli märkmikel, on omad eeltingimused&#46;

## Nõuded

- Python 3&#46;12 või uuem
  - **MÄRKUS**: Kui Python 3&#46;12 pole installitud, installi see kindlasti&#46; Seejärel loo virtuaalkeskkond käsuga python3&#46;12, et failis requirements&#46;txt määratud versioonid õigesti installitaks&#46;
  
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

- &#46;NET 10 või uuem&#58; &#46;NET&#45;i kasutavate koodinäidete jaoks installi kindlasti [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem&#46; Seejärel kontrolli installitud &#46;NET SDK versiooni&#58;

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — vajalik autentimiseks&#46; Installi aadressilt [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure&#39;i tellimus** — juurdepääsuks Microsoft Foundryle ja Microsoft Foundry Agent Service&#39;ile&#46;
- **Microsoft Foundry projekt** — projekt juurutatud mudeliga (nt `gpt-5-mini`)&#46; Vt [1&#46; sammu](#step-1-create-a-microsoft-foundry-project) allpool&#46;

Oleme lisanud hoidla juurkausta `requirements.txt` faili, mis sisaldab kõiki koodinäidete käivitamiseks vajalikke Pythoni pakette&#46;

Saad need installida, käivitades hoidla juurkaustas terminalis järgmise käsu&#58;

```bash
pip install -r requirements.txt
```

Soovitame luua Pythoni virtuaalkeskkonna, et vältida konflikte ja probleeme&#46;

## VSCode&#39;i seadistamine

Veendu, et kasutad VSCode&#39;is õiget Pythoni versiooni&#46;

![pilt](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ja Microsoft Foundry Agent Service&#39;i seadistamine

### 1&#46; samm&#58; loo Microsoft Foundry projekt

Märkmike käivitamiseks vajad Microsoft Foundry **projekti** juurutatud mudeliga&#46; Kui sul on juba juurdepääs sobivale projektile, jätka 2&#46; sammuga&#46; Vastasel juhul loo projekt praeguses Microsoft Foundry keskkonnas; keskust pole vaja&#46;

1. Mine aadressile [ai.azure.com](https://ai.azure.com) ja logi sisse oma Azure&#39;i kontoga&#46;
2. Vali **Loo projekt** ja järgi projekti loomiseks kuvatavaid juhiseid&#46;
3. Mine projektis jaotisse **Build** → **Models**, vali toetatud mudel ja juuruta see&#46;

### 2&#46; samm&#58; hangi oma projekti lõpp&#45;punkt ja mudeli juurutuse nimi

Microsoft Foundry portaalis oma projektis&#58;

- **Projekti lõpp&#45;punkt** — mine lehele **Overview** ja kopeeri lõpp&#45;punkti URL&#46;

![Projekti ühendusstring](../../../translated_images/et/project-endpoint.8cf04c9975bbfbf1.webp)

- **Mudeli juurutuse nimi** — mine jaotisse **Build** → **Models**, vali juurutatud mudel ja pane selle juurutuse nimi kirja&#46;

### 3&#46; samm&#58; logi Azure&#39;i sisse käsuga `az login`

Käivita `az login` terminalis **arvutis või Codespace&#39;is, kus töötab sinu Jupyteri tuum**. Vali tellimus, mis sisaldab 1&#46; sammus loodud projekti&#46;

#### Isiklikud Microsofti kontod

Isikliku Microsofti kontoga (näiteks `@hotmail.com` või `@outlook.com`) Azure&#39;i tasuta või tasulise tellimusega saab neid märkmikke kasutada&#46; Sa **ei** vaja töö&#45; ega koolikontot ega uut rentnikku&#46; Sinu tellimus on juba seotud Microsoft Entra rentnikuga, mida nimetatakse sageli **vaikekataloogiks**. Sul peab siiski olema saadaval mudeli juurutus ja kvoot; mudeli päringud võivad olla tasulised&#46;

Azure&#39;i portaalis lülitu kataloogi, mis sisaldab sinu tellimust, ning kopeeri **Microsoft Entra ID → Overview → Tenant ID**. Kui CLI&#45;s on juba valitud õige tellimus, annab `az account show --query tenantId -o tsv` sama ID&#46; Asenda allolevad kohatäited (sealhulgas nurksulgudes kohatäited):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Miks? `az login`?** Need märkmikud kasutavad `AzureCliCredential` seega kasutavad need sinu valitud CLI identiteeti, mitte muud sinu redaktoris vahemällu salvestatud kontot&#46; Mudeli API&#45;võtit pole vaja&#46; Tavaliselt sa **ei** anna kaasa `--scope`&#58; SDK taotleb teenuse jaoks tunnust&#46; Kui CLI palub sul Foundry sihtrühma jaoks selgesõnaliselt uuesti sisse logida, kasuta `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`&#46; Säilita `https://` eesliide&#46;

#### Anna õppijale juurdepääs projektile

Nende märkmike käitamiseks olemasoleva juurutuse vastu kasuta rolli **Foundry User** (varasema nimega **Azure AI User**) selles **Foundry projektis**, või samaväärseid emaressursilt päritud andmetasandi õigusi&#46; See roll võimaldab projektis järeldamist ja agentide loomist&#46; Azure&#39;i ressursi vaatamise või haldamise õigus ei anna iseenesest andmetasandi juurdepääsu&#46; 1&#46; sammus projekti loomine ja mudeli juurutamine on eraldi haldustoimingud&#46;

Projekti jaotises **Access control (IAM)**, kontrolli enne rolli lisamist õppija juurdepääsu&#46; Vajaduse korral palu kellelgi, kellel on selles ulatuses rollide määramise õigus, (näiteks **Owneri roll** selles ulatuses) käivitada järgmine käsk&#46; Kasuta õppija **kasutajaobjekti ID&#45;d projekti rentnikus**, mitte tema e&#45;posti aadressi, rentniku ID&#45;d ega tellimuse ID&#45;d&#46; Õppija saab selle pärast sisselogimist käsuga `az ad signed-in-user show --query id -o tsv`&#46; Kopeeri projekti täielik Azure&#39;i **ressursi ID** (mis lõpeb väärtusega `/accounts/<account>/projects/<project>`) portaali atribuutidest; see **ei ole** HTTPS&#45;i lõpp&#45;punkt&#46;

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

See on stabiilne rolli ID, mida soovitatakse juhendis [Microsoft Learn&#58; rollipõhine juurdepääsu reguleerimine Foundry jaoks](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)&#46; Uue määrangu jõustumiseks võib kuluda mõni minut&#46;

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

| Muutuja | Kust selle leida |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portaal → sinu projekt → **Overview** leht |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portaal → **Build** → **Models** → sinu juurutatud mudeli juurutuse nimi |
| `AZURE_TENANT_ID` (valikuline) | Määra see 3&#46; sammus saadud rentniku ID&#45;ks, et suunata tunnusepäringud projekti kataloogi&#46; Kui jätad selle määramata, kasutatakse aktiivset CLI kataloogi&#46; |

Enamiku õppetükkide jaoks ongi kõik valmis! Märkmikud autendivad automaatselt sinu `az login` seansi kaudu&#46;

### 5&#46; samm&#58; installi Pythoni sõltuvused

```bash
pip install -r requirements.txt
```

Käivita see varem loodud virtuaalkeskkonnas ja seejärel vali see keskkond märkmiku Jupyteri tuumaks&#46;

### Kontrolli seadistust

- [ ] Käivita `az account show` tuuma keskkonnas&#46; Kontrolli, et `tenantId` ja tellimus `id` vastaksid Azure&#39;i portaalis Foundry projekti juures näidatud kataloogile ja tellimusele&#46;
- [ ] Käivita `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`&#46; Ajatempel näitab, et Entra väljastas Foundry tunnuse; päring väldib tunnuse enda kuvamist&#46; See **ei** kontrolli projekti õigusi&#46;
- [ ] Ava selle tellimuse Foundry ressurss ja projekt&#46; Võrdle nende **Overview → Project endpoint** väärtust muutujaga `AZURE_AI_PROJECT_ENDPOINT` oma `.env`failis, sealhulgas konto hostinime ja `/api/projects/<project-name>`&#46; Kontrolli mudeli juurutuse nime samas projektis&#46; Ainult URL&#45;i põhjal ei saa tellimust ega rentnikku kindlaks teha&#46;
- [ ] Pärast `az login`, `az account set` või `.env` muutmist taaskäivita Jupyteri tuum ja seejärel käivita märkmik esimesest lahtrist&#46; Eelkontrollid kontrollivad seadistust ja tunnuse hankimist; esimene agendi käivitamine kontrollib teenusele juurdepääsu&#46; Abi küsides ära jaga tunnuseid ega redigeerimata kontoteavet&#46;

## Valikuline seadistus&#58; Foundry IQ (Azure AI Search; 5&#46; ja 16&#46; õppetükk)

5&#46; ja 16&#46; õppetükis kasutatakse vaikimisi **mälus olevat teadmistebaasi** &#46; 5&#46; õppetükk ei loo kunagi ühendust Searchi teenusega&#46; 16&#46; õppetükk kasutab olemasolevat indeksit ainult siis, kui määratud on **mõlemad** `AZURE_SEARCH_SERVICE_ENDPOINT` ja `AZURE_SEARCH_API_KEY` &#46; Indeksist tehakse ainult päringuid, seega kasuta **päringuvõtit**, mitte administraatori võtit&#46; Vt [16&#46; õppetüki eeltingimusi](../16-deploying-scalable-agents/README.md#prerequisites) indeksi väljade kohta&#46;

Allolevad RBAC&#45;i toimingud kehtivad eraldi indeksi loomise juhendi ja sinu enda koodi kohta&#46; Jäta need märkmike puhul vahele; need ei võimalda 16&#46; õppetükis võtmeta Searchi kasutamist&#46;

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

| Muutuja | Kust selle leida |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure&#39;i portaal → sinu **Azure AI Searchi** ressurss → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Valikulise 16&#46; õppetüki integratsiooni jaoks&#58; Azure&#39;i portaal → sinu otsinguteenus → **Settings** → **Keys** → **Manage query keys** |

> **Miks kasutada võtmeta ühendust??** Administraatori võtmed annavad täieliku kirjutusõiguse sinu otsinguteenusele ja võivad lekkida `.env` failide kaudu&#46; RBAC&#45;i korral kasutatakse hoopis sinu `az login` identiteeti — sama võtmeta Entra ID mustrit, mida kursuse märkmikud kasutavad (abil `AzureCliCredential` / `DefaultAzureCredential`)&#46; Vt [Azure AI Searchiga ühenduse loomine rollide abil](https://learn.microsoft.com/azure/search/search-security-rbac).

Vaata [Azure AI Searchi seadistamise juhendist](./AzureSearch.md) täielikke indeksi loomise näiteid Pythonis ja &#46;NET&#45;is&#46;

## Lisaseadistus märkmikele, mis kutsuvad Azure OpenAI&#45;d otse

2. õppetunni Azure OpenAI variant ja 6. õppetunni süsteemisõnumi märkmik kasutavad **Azure OpenAI**-d otse, mitte Foundry projekti kaudu. Määra järgmised muutujad ainult näidiste jaoks, mis neid kasutavad; need pole `*-python-agent-framework.ipynb` jaoks vajalikud.

| Muutuja | Kust see leida |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure’i portaal → sinu **Azure OpenAI** ressurss → **Keys and Endpoint** → Endpoint (nt `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Juurutatud mudeli nimi (nt `gpt-5-mini`), mis toetab Responses API-t |
| `AZURE_OPENAI_API_KEY` | Valikuline — ainult siis, kui kasutad võtmega autentimist, mitte `az login` / Entra ID-d |

> Responses API kasutab stabiilset `/openai/v1/` lõpp-punkti, seega pole `api-version` vajalik. Võtmeta Entra ID autentimiseks logi sisse käsuga `az login`.

## Alternatiivne teenusepakkuja: MiniMax (OpenAI-ga ühilduv)

[MiniMax](https://platform.minimaxi.com/) pakub OpenAI-ga ühilduva API kaudu suure kontekstimahuga mudeleid (kuni 204K tokenit). Kuna Microsoft Agent Frameworki `OpenAIChatClient` töötab mis tahes OpenAI-ga ühilduva lõpp-punktiga, saad kasutada MiniMaxi asendusena õppetundides, kus kasutatakse `OpenAIChatClient`.

Lisa need muutujad oma `.env` faili:

| Muutuja | Kust see leida |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMaxi platvorm](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Kasuta väärtust `https://api.minimax.io/v1` (vaikeväärtus) |
| `MINIMAX_MODEL_ID` | Kasutatava mudeli nimi (nt `MiniMax-M3`) |

**Näidismudelid**: `MiniMax-M3` (soovitatav), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (kiiremad vastused). Mudelite nimed ja kättesaadavus võivad aja jooksul muutuda ning ligipääs konkreetsele mudelile võib sõltuda sinu kontost.

Näidised, kus kasutatakse `OpenAIChatClient` (nt 14. õppetunni hotellibroneeringu töövoog), tuvastavad sinu MiniMaxi konfiguratsiooni automaatselt ja kasutavad seda, kui `MINIMAX_API_KEY` on määratud.

## Alternatiivne teenusepakkuja: Novita AI (OpenAI-ga ühilduv)

[Novita AI](https://novita.ai/llm-api) pakub avatud lähtekoodiga ja tipptasemel LLM-ide (DeepSeek, Llama, Qwen ja muud) jaoks OpenAI-ga ühilduvat API-t. Kuna Microsoft Agent Frameworki `OpenAIChatClient` töötab mis tahes OpenAI-ga ühilduva lõpp-punktiga, saad kasutada Novita AI-d Azure OpenAI või OpenAI asendusena.

Lisa need muutujad oma `.env` faili:

| Muutuja | Kust see leida |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI juhtpaneel](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Kasuta väärtust `https://api.novita.ai/openai/v1` (vaikeväärtus) |
| `NOVITA_MODEL_ID` | Kasutatava mudeli nimi (nt `moonshotai/kimi-k3`) |

**Näidismudelid**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI majutab ka paljusid teisi avatud lähtekoodiga mudeliperekondi (Llama, Qwen, GLM ja muud) — vaata [Novita AI mudeliteeki](https://novita.ai/llm-api), et näha praegust saadaolevate mudelite ja nende mudeli-ID-de loendit.

Praegused näidised ei kasuta muutujaid `NOVITA_*` automaatselt. Novita AI kasutamiseks anna need väärtused käivitatavas näidises `OpenAIChatClient` loomisel selgesõnaliselt edasi.

## Alternatiivne teenusepakkuja: Foundry Local (käivita mudeleid seadmes)

[Foundry Local](https://foundrylocal.ai) on kerge käituskeskkond, mis laadib alla, haldab ja pakub keelemudeleid **täielikult sinu enda masinas** OpenAI-ga ühilduva API kaudu — pilve pole vaja.

Kuna Microsoft Agent Frameworki `OpenAIChatClient` töötab mis tahes OpenAI-ga ühilduva lõpp-punktiga, on Foundry Local Azure OpenAI asendav kohalik alternatiiv.

**1. Installi Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Laadi alla mudel ja käivita see** (see käivitab ka kohaliku teenuse):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installi Pythoni SDK**, mida kasutatakse mudeli laadimiseks ja kohaliku lõpp-punkti käivitamiseks:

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

> **Märkus:** Foundry Local pakub OpenAI-ga ühilduvat **Chat Completions**-i lõpp-punkti. Kasuta seda kohalikuks arenduseks ja võrguühenduseta olukordades. Kõigi **Responses API** funktsioonide (olekupõhised vestlused jne) kasutamiseks kasuta Azure OpenAI-d või Microsoft Foundry projekti.

## 8. õppetunni täiendav seadistamine (Bing Groundingu töövoog)

8. õppetunni tingimusliku töövoo näidis kasutab **Grounding with Bing Searchi**. Selleks on vaja eraldi tasulist Bingi ressurssi, mis on ühendatud sinu Foundry projektiga, ning tööriista toetavat mudelijuurutust. Palu projekti administraatoril ressurss kasutamiseks ette valmistada ja ühendada; märkmike igapäevased kasutajad vajavad ainult õigust olemasolevat projektiühendust kasutada. Praeguseid seadistamise samme vaata juhendist [Agentide grounding Bing Searchi tööriistadega](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Kui plaanid näidist käivitada, määra see muutuja failis `.env`:

| Muutuja | Kust see leida |
|----------|-----------------|
| `BING_CONNECTION_ID` | Ava Foundry projektis **Connections**, vali Bing Searchi ühendus ja kopeeri selle täielik projektiühenduse ID. Vaata [Bing Searchi seadistusjuhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Tõrkeotsing

### „Autentimine rentniku vastu nurjus” või AADSTS-i vead

Kontrolli projekti kataloogi, seejärel käivita `az login --tenant "<tenant-id>"` ja vali tellimus uuesti. Kui määrad `AZURE_TENANT_ID`, peab see vastama. Lõpeta kõik interaktiivsed MFA- või nõusolekupäringud. Kui viga püsib, kasuta selle diagnoosimiseks konkreetset AADSTS-koodi; uue kataloogi loomine ei anna ligipääsu olemasolevale projektile.

### 401 või 403 PermissionDenied

**401** tähendab tavaliselt, et teenus ei aktsepteerinud luba: kontrolli sisselogimist, rentnikku, projekti lõpp-punkti ja loa sihtrühma jaotises [Kontrolli seadistust](#verify-your-setup). **403** pärast loa edukat hankimist tähendab tavaliselt, et sisselogitud põhikasutajal puudub selle projekti jaoks **Foundry User**-i roll. Enne uuesti proovimist kontrolli tegelikku määrangut, ulatust ja levimiseks kuluvat aega. Azure OpenAI mudelile tehtud edukas otsepäring ei tõenda ligipääsu Foundry Agent Service’ile.

### Terminal töötab, kuid märkmik mitte

Vali VS Code’is suvandiga **Select Kernel** Pythoni keskkond, kuhu installisid `requirements.txt`. Kui sa pole kindel, kontrolli märkmikus väärtust `import sys; print(sys.executable)`. Kohalikul terminalil, kaugkernelil ja Codespace’il võivad kõigil olla erinevad CLI-seansid. Logi sisse seal, kus kernel töötab, kontrolli, kas aegunud kesta muutujad kirjutavad väärtuse `.env` üle, taaskäivita kernel ja käivita kõik lahtrid uuesti alates esimesest. VS Code’i Azure’i konto võib erineda väärtusest `az account show`; need märkmikud kasutavad teadlikult viimast.

Kui mõni teine näidis kasutab `DefaultAzureCredential`, võib [selle mandaadiahel](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) valida keskkonnas konfigureeritud teenusepõhise identiteedi, hallatava identiteedi või vahemällu salvestatud VS Code’i identiteedi enne CLI-d. Kontrolli, millisel identiteedil on projektiroll. Kohaliku CLI-põhise harjutuse jaoks kasuta käsku `AzureCliCredential`, selle asemel et anda õigused soovimatule identiteedile.

### Sisselogimisaken ei tööta Windowsis või ei avane kaugkeskkonnas

Windows Web Account Manageri (WAM) vea korral proovi brauseriga sisselogimist: käivita `az config set core.enable_broker_on_windows=false` ja seejärel `az login --tenant "<tenant-id>"`. WAM-i taastamiseks määra suvandiks tagasi `true`. Codespace’i, SSH või mõne muu brauserita keskkonna puhul käivita `az login --tenant "<tenant-id>" --use-device-code` **kaugterminalis** ja järgi juhiseid. Vaata [interaktiivse Azure CLI-sisselogimise juhendit](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL-sertifikaadi kontrollimise vead macOS-is

Kui kasutad macOS-i ja näed näiteks järgmist viga:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

See on teadaolev Pythoni probleem macOS-is, kus süsteemi SSL-sertifikaate ei usaldata automaatselt. Proovi järgmisi lahendusi esitatud järjekorras:

**1. võimalus: käivita Pythoni sertifikaatide installimise skript (soovitatav)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2. võimalus: installi ja kasuta `truststore`**

```bash
pip install truststore
```

Seejärel lisa järgmine kood märkmiku või skripti algusse enne võrgupäringute tegemist:

```python
import truststore
truststore.inject_into_ssl()
```

## Jäid hätta?

Kui sul tekib selle seadistuse käivitamisel probleeme, liitu meie <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discordi serveriga</a> või <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">loo probleemipilet</a>.

## Järgmine õppetund

Nüüd oled valmis selle kursuse koodi käivitama. Edu AI-agentide maailma avastamisel!

[Sissejuhatus AI-agentidesse ja agentide kasutusjuhtudesse](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->