# Pag-set up ng Kurso

## Panimula

Tatalakayin sa araling ito kung paano patakbuhin ang mga sample ng code sa kursong ito.

## Makipag-ugnayan sa Iba Pang Mag-aaral at Humingi ng Tulong

Bago mo simulan ang pag-clone ng iyong repo, sumali sa [Discord channel ng AI Agents For Beginners](https://aka.ms/ai-agents/discord) para makakuha ng tulong sa pag-set up, makapagtanong tungkol sa kurso, o makakonekta sa ibang mag-aaral.

## I-clone o I-fork ang Repo na Ito

Para magsimula, i-clone o i-fork ang GitHub Repository. Gagawa ito ng sarili mong bersyon ng mga materyal ng kurso para mapatakbo, masubukan, at mabago mo ang code!

Magagawa ito sa pamamagitan ng pag-click sa link para <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">i-fork ang repo</a>

Dapat ay mayroon ka na ngayong sariling fork ng kursong ito sa sumusunod na link:

![Na-fork na Repo](../../../translated_images/tl/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (inirerekomenda para sa workshop / Codespaces)

  >Maaaring malaki ang buong repository (~3 GB) kapag dina-download mo ang buong history at lahat ng file. Kung dadalo ka lang sa workshop o iilang folder lang ng aralin ang kailangan mo, mas kaunti ang dina-download ng shallow clone (o sparse clone) .

#### Mabilis na shallow clone — kaunting history lang, lahat ng file

Palitan ang `<your-username>` sa mga command sa ibaba ng URL ng fork mo (o ng URL ng upstream kung iyon ang gusto mo).

Para i-clone lang ang pinakabagong commit history (maliit na download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Para i-clone ang isang partikular na branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Bahagyang (sparse) clone — kaunting blob lang + mga napiling folder lang

Gumagamit ito ng partial clone at sparse-checkout (nangangailangan ng Git 2.25+; inirerekomenda ang modernong Git na may suporta sa partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pumunta sa folder ng repo:

```bash
cd ai-agents-for-beginners
```

Pagkatapos, tukuyin kung aling mga folder ang gusto mo (dalawang folder ang ipinapakita sa halimbawa sa ibaba):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Pagkatapos mag-clone at mag-verify ng mga file, kung mga file lang ang kailangan mo at gusto mong magbakante ng espasyo (walang git history), pakibura ang metadata ng repository (💀hindi na mababawi — mawawala sa iyo ang lahat ng functionality ng Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Paggamit ng GitHub Codespaces (inirerekomenda para maiwasan ang malalaking lokal na download)

- Gumawa ng bagong Codespace para sa repo na ito sa pamamagitan ng [GitHub UI](https://github.com/codespaces).  

- Sa terminal ng bagong Codespace, patakbuhin ang isa sa mga shallow o/sparse clone command sa itaas para maidagdag lang sa workspace ng Codespace ang mga folder ng araling kailangan mo.
- Opsyonal: pagkatapos mag-clone sa Codespaces, alisin ang .git para makapagbakante pa ng espasyo (tingnan ang mga command sa itaas para sa pag-aalis nito).
- Tandaan: Kung mas gusto mong buksan ang repo nang direkta sa Codespaces (nang walang karagdagang clone), tandaan na gagawin ng Codespaces ang devcontainer environment at maaari pa rin itong maglaan ng mas maraming resource kaysa kailangan mo.

#### Mga Tip

- Palaging palitan ang clone URL ng URL ng fork mo kung gusto mong mag-edit at/mag-commit.
- Kung kailangan mo pa ng history o mga file sa susunod, maaari mong kunin ang mga ito o baguhin ang sparse-checkout para maisama ang mga karagdagang folder.

## Pagpapatakbo ng Code

May serye ng mga Jupyter Notebook ang kursong ito na maaari mong patakbuhin para magkaroon ng praktikal na karanasan sa paggawa ng mga AI Agent.

Gumagamit ang mga Foundry notebook ng **Microsoft Agent Framework (MAF)**. `FoundryChatClient` at nagpapadala ng mga request sa **Responses API sa iyong Foundry project**. Tumatakbo sa kernel ang agent at ang mga Python tool nito; ang pagtawag sa `as_agent()` ay hindi nagpa-publish ng naka-host na agent.

Nalalapat ang mga tagubilin sa ibaba sa mga `*-python-agent-framework.ipynb` notebook. May sarili namang mga kinakailangan ang iba pang Python sample, kabilang ang magkahiwalay na Azure OpenAI at mga notebook para sa lokal na modelo.

## Mga Kinakailangan

- Python 3.12+
  - **PAALALA**: Kung hindi naka-install ang Python3.12, tiyaking i-install ito. Pagkatapos, gamitin ang python3.12 sa paggawa ng venv para matiyak na mai-install ang mga tamang bersyon mula sa requirements.txt file.
  
    >Halimbawa

    Gumawa ng direktoryo para sa Python venv:

    ```bash
    python -m venv venv
    ```

    Pagkatapos, i-activate ang venv environment para sa:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Para sa mga sample code na gumagamit ng .NET, tiyaking naka-install ang [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o mas bago. Pagkatapos, tingnan ang bersyon ng naka-install mong .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Kailangan para sa pagpapatotoo. I-install mula sa [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — Para magkaroon ng access sa Microsoft Foundry at Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — Isang project na may naka-deploy na modelo (hal., `gpt-5-mini`). Tingnan ang [Hakbang 1](#step-1-create-a-microsoft-foundry-project) sa ibaba.

Nagsama kami ng `requirements.txt` file sa root ng repository na ito na naglalaman ng lahat ng Python package na kailangan para patakbuhin ang mga sample ng code.

Maaari mong i-install ang mga ito sa pamamagitan ng pagpapatakbo ng sumusunod na command sa terminal mo, mula sa root ng repository:

```bash
pip install -r requirements.txt
```

Inirerekomenda namin ang paggawa ng Python virtual environment para maiwasan ang mga salungatan at problema.

## Pag-set up ng VSCode

Tiyaking ginagamit mo ang tamang bersyon ng Python sa VSCode.

![larawan](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Pag-set up ng Microsoft Foundry at Microsoft Foundry Agent Service

### Hakbang 1: Gumawa ng Microsoft Foundry Project

Kailangan mo ng Microsoft Foundry **project** na may naka-deploy na modelo para mapatakbo ang mga notebook. Kung may access ka na sa isa, lumaktaw sa Hakbang 2. Kung wala pa, gawin ang project sa kasalukuyang Microsoft Foundry; hindi kailangan ng hub.

1. Pumunta sa [ai.azure.com](https://ai.azure.com) at mag-sign in gamit ang Azure account mo.
2. Piliin ang **Gumawa ng project** at sundin ang mga prompt para gawin ang iyong project.
3. Sa project, pumunta sa **Build** → **Models**, pumili ng suportadong modelo at i-deploy ito.

### Hakbang 2: Kunin ang Endpoint ng Project at ang Pangalan ng Deployment ng Modelo

Mula sa project mo sa Microsoft Foundry portal:

- **Endpoint ng Project** — Pumunta sa pahina ng **Overview** at kopyahin ang endpoint URL.

![Connection String ng Project](../../../translated_images/tl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Pangalan ng Deployment ng Modelo** — Pumunta sa **Build** → **Models**, piliin ang naka-deploy mong modelo at itala ang pangalan ng deployment nito.

### Hakbang 3: Mag-sign in sa Azure gamit ang `az login`

Patakbuhin ang `az login` sa terminal **sa machine o Codespace na nagpapatakbo ng Jupyter kernel mo**. Piliin ang subscription na naglalaman ng project mula sa Hakbang 1.

#### Mga Personal na Microsoft Account

Maaaring gamitin ang mga notebook na ito gamit ang personal na Microsoft account (gaya ng `@hotmail.com` o `@outlook.com`) na may Azure free o pay-as-you-go subscription. Hindi mo **kailangang** gumamit ng pangtrabaho o pang-eskuwelang account o bagong tenant. May kaugnayan na ang subscription mo sa isang Microsoft Entra tenant, na madalas tawaging **Default Directory**. Kailangan mo pa rin ng available na model deployment at quota; maaaring may bayad ang mga pagtawag sa modelo.

Sa Azure portal, lumipat sa directory na naglalaman ng subscription mo at kopyahin ang **Microsoft Entra ID → Overview → Tenant ID**. Kung napili na sa CLI ang tamang subscription, `az account show --query tenantId -o tsv` ay nagbibigay ng kaparehong ID. Palitan ang mga placeholder sa ibaba (kasama ang mga angle bracket):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Bakit `az login`?** Ginagamit ng mga notebook na ito ang `AzureCliCredential` kaya ginagamit nila ang CLI identity na pinili mo, hindi ang ibang account na naka-cache sa editor mo. Hindi kailangan ng model API key. Karaniwan, hindi mo **kailangang** ipasa ang `--scope`: humihingi ang SDK ng token para sa serbisyo. Kung tahasang hihilingin ng CLI na mag-sign in ka ulit para sa Foundry audience, gamitin ang `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Panatilihin ang `https://` prefix.

#### Bigyan ng access sa project ang mag-aaral

Para patakbuhin ang mga notebook na ito gamit ang kasalukuyang deployment, gamitin ang **Foundry User** (na dating tinatawag na **Azure AI User**) sa **Foundry project**, o katumbas na mga pahintulot sa data plane na minana mula sa parent resource nito. Sinusuportahan ng role na ito ang project inference at paggawa ng mga agent. Hindi awtomatikong nagbibigay ng access sa data plane ang pahintulot na tingnan o pamahalaan ang Azure resource. Magkahiwalay na administratibong gawain ang paggawa ng project at pag-deploy ng modelo sa Hakbang 1.

Sa **Access control (ng project (IAM))**, tingnan muna kung may access ang mag-aaral bago magdagdag ng role. Kung kailangan, magpatulong sa may pahintulot na magtalaga ng mga role sa saklaw na iyon (halimbawa, sa isang **Owner** doon) para patakbuhin ang sumusunod na command. Gamitin ang **user object ID ng mag-aaral sa tenant ng project**, hindi ang email, tenant ID o subscription ID niya. Makukuha ito ng mag-aaral pagkatapos mag-sign in gamit ang `az ad signed-in-user show --query id -o tsv`. Kopyahin ang buong Azure **resource ID** (na nagtatapos sa `/accounts/<account>/projects/<project>`) mula sa mga property nito sa portal; hindi ito ang **HTTPS** endpoint.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ito ang stable role ID na inirerekomenda sa [Microsoft Learn: role-based access control para sa Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Maghintay nang ilang minuto para magkabisa ang bagong pagtatalaga.

### Hakbang 4: Gumawa ng Iyong `.env` File

Kopyahin ang halimbawang file:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Buksan ang `.env` at ilagay ang dalawang value na ito:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Kung saan ito makikita |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → ang project mo → **Overview** page |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → pangalan ng deployment ng naka-deploy mong modelo |
| `AZURE_TENANT_ID` (opsyonal) | Itakda ang tenant ID mula sa Hakbang 3 para maitakda sa directory ng project ang mga request ng token. Huwag itong itakda kung gusto mong gamitin ang aktibong CLI directory. |

Iyon lang para sa karamihan ng mga aralin! Awtomatikong magpapatotoo ang mga notebook sa pamamagitan ng iyong `az login` session.

### Hakbang 5: I-install ang mga Python Dependency

```bash
pip install -r requirements.txt
```

Patakbuhin ito sa virtual environment na ginawa mo kanina, pagkatapos ay piliin ang environment na iyon bilang Jupyter kernel ng notebook.

### Tiyaking tama ang iyong setup

- [ ] Patakbuhin ang `az account show` sa environment ng kernel. Tingnan ang `tenantId` at ang subscription `id` at tiyaking tumutugma ang mga ito sa directory at subscription na nakasaad para sa Foundry project sa Azure portal.
- [ ] Patakbuhin ang `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Ipinapahiwatig ng timestamp na nagbigay ang Entra ng Foundry token; hindi inilalabas ng query ang mismong token. Hindi nito **sinusubukan ang** mga pahintulot sa project.
- [ ] Buksan ang Foundry resource at project ng subscription na iyon. Ihambing ang **Overview → Project endpoint** nito sa `AZURE_AI_PROJECT_ENDPOINT` nasa `.env`mo, kasama ang hostname ng account at `/api/projects/<project-name>`. Tingnan ang pangalan ng deployment sa mismong project na iyon. Hindi matutukoy ng URL lang ang subscription o tenant.
- [ ] Pagkatapos ng `az login`, `az account set` o pag- `.env` edit, i-restart ang Jupyter kernel, saka patakbuhin ang notebook mula sa unang cell. Sinusuri ng mga paunang pagsusuri ang configuration at pagkuha ng token; sinusuri naman ng unang pagpapatakbo ng agent ang access sa serbisyo. Huwag magbahagi ng mga token o hindi na-redact na output ng account kapag humihingi ng tulong.

## Opsyonal na Setup: Foundry IQ (Azure AI Search; Mga Aralin 5 at 16)

Gumagamit ang Mga Aralin 5 at 16 ng **knowledge base na nasa memorya** bilang default. Hindi kailanman kumokonekta ang Aralin 5 sa Search service. Lilipat lang ang Aralin 16 sa kasalukuyang index kapag nakatakda ang **parehong** `AZURE_SEARCH_SERVICE_ENDPOINT` at `AZURE_SEARCH_API_KEY` . Nagba-query lang ito sa index, kaya gumamit ng **query key**, hindi admin key. Tingnan ang [mga kinakailangan para sa Aralin 16](../16-deploying-scalable-agents/README.md#prerequisites) para sa mga field ng index.

Nalalapat ang mga hakbang sa RBAC sa ibaba sa hiwalay na gabay sa paggawa ng index at sa sarili mong code. Laktawan ang mga ito para sa mga notebook ng aralin; hindi nito pinapagana ang Search na walang key sa Aralin 16.

1. **Paganahin ang role-based access** sa iyong search service:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Italaga sa sarili mo ang mga kinakailangang role** (gumawa/at mag-load ng mga index at mag-query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Idagdag ang endpoint** sa iyong `.env` file:

| Variable | Kung saan ito makikita |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → ang **Azure AI Search** resource mo → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Para sa opsyonal na integrasyon sa Aralin 16: Azure portal → ang search service mo → **Settings** → **Keys** → **Manage query keys** |

> **Bakit gumamit ng keyless?** Nagbibigay ng ganap na pahintulot sa pagsulat sa search service mo ang mga admin key, at maaaring mailantad ang mga ito sa pamamagitan ng mga `.env` file. Sa RBAC, ang `az login` identity mo ang ginagamit sa halip — kapareho ito ng keyless Entra ID pattern na ginagamit ng mga notebook sa kurso (sa pamamagitan ng `AzureCliCredential` / `DefaultAzureCredential`). Tingnan ang [Kumonekta sa Azure AI Search gamit ang mga role](https://learn.microsoft.com/azure/search/search-security-rbac).

Tingnan ang [gabay sa pag-set up ng Azure AI Search](./AzureSearch.md) para sa kumpletong mga sample sa paggawa ng index sa Python at .NET.

## Karagdagang Setup para sa mga Notebook na Direktang Tumatawag sa Azure OpenAI

Direktang tumatawag sa **Azure OpenAI** ang variant na Azure OpenAI sa Lesson 2 at ang system-message notebook sa Lesson 6 sa halip na dumaan sa isang Foundry project. Itakda lang ang mga sumusunod na variable para sa mga sample na gumagamit ng mga ito; hindi kinakailangan ang mga ito para sa `*-python-agent-framework.ipynb`.

| Variable | Saan ito mahahanap |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → ang resource mong **Azure OpenAI** → **Keys and Endpoint** → Endpoint (hal. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Pangalan ng naka-deploy mong modelo (hal. `gpt-5-mini`) na sumusuporta sa Responses API |
| `AZURE_OPENAI_API_KEY` | Opsyonal — kung key-based na pagpapatotoo lang ang ginagamit mo sa halip na `az login` / Entra ID |

> Gumagamit ang Responses API ng stable na `/openai/v1/` endpoint, kaya hindi kailangan ang `api-version`. Mag-sign in gamit ang `az login` para magamit ang keyless na pagpapatotoo ng Entra ID.

## Alternatibong Provider: MiniMax (Tugma sa OpenAI)

Nagbibigay ang [MiniMax](https://platform.minimaxi.com/) ng mga modelong may malaking konteksto (hanggang 204K token) sa pamamagitan ng API na tugma sa OpenAI. Dahil gumagana ang `OpenAIChatClient` ng Microsoft Agent Framework sa anumang endpoint na tugma sa OpenAI, magagamit mo ang MiniMax bilang pamalit para sa mga lesson na gumagamit ng `OpenAIChatClient`.

Idagdag ang mga variable na ito sa `.env` file mo:

| Variable | Saan ito mahahanap |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Gamitin ang `https://api.minimax.io/v1` (default na value) |
| `MINIMAX_MODEL_ID` | Pangalan ng modelong gagamitin (hal., `MiniMax-M3`) |

**Mga halimbawang modelo**: `MiniMax-M3` (inirerekomenda), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (mas mabilis ang mga tugon). Maaaring magbago sa paglipas ng panahon ang mga pangalan at availability ng modelo, at maaaring nakadepende sa account mo ang access sa isang partikular na modelo.

Awtomatikong matutukoy at magagamit ng mga code sample na gumagamit ng `OpenAIChatClient` (hal., ang workflow sa pagbu-book ng hotel sa Lesson 14) ang configuration mo ng MiniMax kapag nakatakda ang `MINIMAX_API_KEY`.

## Alternatibong Provider: Novita AI (Tugma sa OpenAI)

Nagbibigay ang [Novita AI](https://novita.ai/llm-api) ng API na tugma sa OpenAI para sa mga open-source at makabagong LLM (DeepSeek, Llama, Qwen, at iba pa). Dahil gumagana ang `OpenAIChatClient` ng Microsoft Agent Framework sa anumang endpoint na tugma sa OpenAI, magagamit mo ang Novita AI bilang pamalit sa Azure OpenAI o OpenAI.

Idagdag ang mga variable na ito sa `.env` file mo:

| Variable | Saan ito mahahanap |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Gamitin ang `https://api.novita.ai/openai/v1` (default na value) |
| `NOVITA_MODEL_ID` | Pangalan ng modelong gagamitin (hal., `moonshotai/kimi-k3`) |

**Mga halimbawang modelo**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Nagho-host din ang Novita AI ng marami pang ibang pamilya ng open-source na modelo (Llama, Qwen, GLM, at iba pa) — tingnan ang [library ng mga modelo ng Novita AI](https://novita.ai/llm-api) para sa kasalukuyang listahan ng mga available na modelo at kanilang mga model ID.

Hindi awtomatikong ginagamit ng kasalukuyang mga sample ang mga variable na `NOVITA_*`. Para magamit ang Novita AI, tahasang ipasa ang mga value na ito kapag binubuo ang `OpenAIChatClient` sa sample na pinapatakbo mo.

## Alternatibong Provider: Foundry Local (Magpatakbo ng mga Modelo sa Device)

Ang [Foundry Local](https://foundrylocal.ai) ay isang magaan na runtime na nagda-download, namamahala, at naghahain ng mga modelo ng wika **nang buo sa sarili mong makina** sa pamamagitan ng API na tugma sa OpenAI — hindi kailangan ang cloud.

Dahil gumagana ang `OpenAIChatClient` ng Microsoft Agent Framework sa anumang endpoint na tugma sa OpenAI, nagsisilbing lokal na pamalit sa Azure OpenAI ang Foundry Local.

**1. I-install ang Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Mag-download at magpatakbo ng modelo** (sisimulan din nito ang lokal na serbisyo):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. I-install ang Python SDK** na ginagamit para i-load ang modelo at simulan ang lokal na endpoint:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Ituro ang Microsoft Agent Framework sa lokal mong modelo:**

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

> **Tandaan:** Nagbibigay ang Foundry Local ng endpoint na **Chat Completions** na tugma sa OpenAI. Gamitin ito para sa lokal na pag-develop at mga sitwasyong offline. Para sa buong hanay ng feature ng **Responses API** (mga stateful na pag-uusap, atbp.), gamitin ang Azure OpenAI o isang Microsoft Foundry project.

## Karagdagang Pag-setup para sa Lesson 8 (Workflow ng Bing Grounding)

Gumagamit ang conditional workflow sample sa Lesson 8 ng **Grounding with Bing Search**. Nangangailangan ito ng hiwalay at may bayad na Bing resource na nakakonekta sa Foundry project mo, pati na rin ng deployment ng modelo na sumusuporta sa tool. Hilingin sa project administrator na maglaan at magkonekta ng resource; kailangan lang ng pahintulot ang mga araw-araw na gumagamit ng notebook para magamit ang kasalukuyang koneksyon ng project. Tingnan ang [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) para sa kasalukuyang mga hakbang sa pag-setup.

Itakda ang variable na ito sa `.env` kung balak mong patakbuhin ang sample:

| Variable | Saan ito mahahanap |
|----------|-----------------|
| `BING_CONNECTION_ID` | Sa Foundry project mo, buksan ang **Connections**, piliin ang koneksyon ng Bing Search, at kopyahin ang buong project connection ID nito. Tingnan ang [gabay sa pag-setup ng Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Pag-troubleshoot

### “Nabigo ang pagpapatotoo laban sa tenant” o mga error na AADSTS

Suriin ang directory ng project, pagkatapos ay patakbuhin ang `az login --tenant "<tenant-id>"` at piliin muli ang subscription nito. Kung itinakda mo ang `AZURE_TENANT_ID`, dapat tumugma ito. Kumpletuhin ang anumang interactive na MFA o prompt ng pahintulot. Kung magpapatuloy ang error, gamitin ang partikular na AADSTS code para masuri ito; hindi nagbibigay ng access sa kasalukuyang project ang paggawa ng bagong directory.

### 401 o 403 PermissionDenied

Karaniwang nangangahulugan ang **401** na hindi tinanggap ng serbisyo ang token: suriin ang pag-sign in, tenant, endpoint ng project at audience ng token sa [I-verify ang pag-setup mo](#verify-your-setup). Karaniwang nangangahulugan ang **403** pagkatapos ng matagumpay na pagkuha ng token na walang **Foundry User** role sa project ang naka-sign in na principal. Suriin ang epektibong pagtatalaga, scope at oras ng pagpapalaganap bago subukang muli. Hindi patunay ng access sa Foundry Agent Service ang matagumpay na direktang pagtawag sa modelo ng Azure OpenAI.

### Gumagana ang terminal pero hindi ang notebook

Sa VS Code, gamitin ang **Select Kernel** para piliin ang Python environment kung saan mo na-install ang `requirements.txt`. Tingnan ang `import sys; print(sys.executable)` sa notebook kung hindi ka sigurado. Maaaring magkaiba ang mga CLI session ng lokal na terminal, remote kernel at Codespace. Mag-sign in sa lokasyon kung saan tumatakbo ang kernel, tingnan kung may lumang shell variable na pumapatong sa `.env`, i-restart ang kernel at patakbuhin muli mula sa unang cell. Maaaring iba ang Azure account sa VS Code sa `az account show`; sadyang ang huli ang ginagamit ng mga notebook na ito.

Kung gumagamit ang ibang sample ng `DefaultAzureCredential`, maaaring mauna sa CLI ang isang service principal na itinakda sa environment, managed identity o naka-cache na VS Code identity na pinili ng [credential chain nito](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains). Suriin kung aling identity ang may project role. Para sa lokal na pagsasanay na gumagamit ng CLI, gamitin ang `AzureCliCredential` sa halip na magtalaga ng mga pahintulot sa hindi nilalayong identity.

### Nabigo ang window ng pag-sign in sa Windows o hindi ito mabuksan nang remote

Kung nagkaroon ng error sa Windows Web Account Manager (WAM), subukan ang pag-sign in sa browser: patakbuhin ang `az config set core.enable_broker_on_windows=false`, pagkatapos ay `az login --tenant "<tenant-id>"`. Ibalik ang opsyon sa `true` para muling magamit ang WAM. Para sa Codespaces, SSH o iba pang environment na walang browser, patakbuhin ang `az login --tenant "<tenant-id>" --use-device-code` **sa remote terminal** at sundin ang mga tagubilin nito. Tingnan ang [interactive na pag-sign in sa Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Mga Error sa Pag-verify ng SSL Certificate sa macOS

Kung gumagamit ka ng macOS at makatagpo ng error na tulad nito:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Kilalang isyu ito sa Python sa macOS kung saan hindi awtomatikong pinagkakatiwalaan ang mga SSL certificate ng system. Subukan ang mga sumusunod na solusyon ayon sa pagkakasunod-sunod:

**Opsyon 1: Patakbuhin ang script ng Python na Install Certificates (inirerekomenda)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opsyon 2: I-install at gamitin ang `truststore`**

```bash
pip install truststore
```

Pagkatapos, idagdag ang sumusunod sa pinakataas ng notebook o script mo bago gumawa ng anumang network call:

```python
import truststore
truststore.inject_into_ssl()
```

## May Hindi Ka Maayos?

Kung nagkakaproblema ka sa pagpapatakbo ng pag-setup na ito, pumunta sa aming <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> o <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">gumawa ng isyu</a>.

## Susunod na Aralin

Handa ka na ngayong patakbuhin ang code para sa kursong ito. Maligayang pag-aaral pa tungkol sa mundo ng mga AI Agent! 

[Panimula sa mga AI Agent at mga Gamit ng Agent](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->