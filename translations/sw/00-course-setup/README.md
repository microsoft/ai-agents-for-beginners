# Usanidi wa Kozi

## Utangulizi

Somo hili litaeleza jinsi ya kuendesha mifano ya msimbo ya kozi hii.

## Jiunge na Wanafunzi Wengine na Upate Usaidizi

Kabla ya kuanza kukloni repo yako, jiunge na [chaneli ya Discord ya AI Agents For Beginners](https://aka.ms/ai-agents/discord) ili kupata usaidizi wa usanidi, kuuliza maswali kuhusu kozi, au kuwasiliana na wanafunzi wengine.

## Kloni au Unda Fork ya Repo Hii

Ili kuanza, tafadhali kloni au unda fork ya hifadhi ya GitHub. Hii itakupa nakala yako mwenyewe ya nyenzo za kozi ili uweze kuendesha, kujaribu na kurekebisha msimbo!

Unaweza kufanya hivi kwa kubofya kiungo cha <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">kuunda fork ya repo</a>

Sasa unapaswa kuwa na nakala yako ya fork ya kozi hii kwenye kiungo kifuatacho:

![Repo Iliyofanyiwa Fork](../../../translated_images/sw/forked-repo.33f27ca1901baa6a.webp)

### Kloni Fupi (inapendekezwa kwa warsha / Codespaces)

  >Hifadhi nzima inaweza kuwa kubwa (~GB 3) unapopakua historia kamili na faili zote. Ikiwa unahudhuria warsha tu au unahitaji folda chache za masomo, kloni fupi (au kloni ya sehemu zilizochaguliwa) hupakua data kidogo zaidi.

#### Kloni fupi ya haraka — historia ndogo, faili zote

Badilisha `<your-username>` katika amri zilizo hapa chini kwa URL ya fork yako (au URL ya hifadhi asili ukipenda).

Ili kukloni historia ya commit ya hivi karibuni pekee (upakuaji mdogo):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ili kukloni tawi maalum:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Kloni ya sehemu (sparse) — blob chache na folda zilizochaguliwa pekee

Hii hutumia partial clone na sparse-checkout (inahitaji Git 2.25+ na inapendekezwa kutumia Git ya kisasa inayotumia partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ingia kwenye folda ya repo:

```bash
cd ai-agents-for-beginners
```

Kisha bainisha folda unazotaka (mfano hapa chini unaonyesha folda mbili):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Baada ya kukloni na kuthibitisha faili, ikiwa unahitaji faili tu na unataka kuondoa matumizi ya nafasi (hakuna historia ya Git), tafadhali futa metadata ya hifadhi (💀haiwezi kutenduliwa — utapoteza utendaji wote wa Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Kutumia GitHub Codespaces (inapendekezwa ili kuepuka upakuaji mkubwa kwenye kifaa chako)

- Unda Codespace mpya ya repo hii kupitia [kiolesura cha GitHub](https://github.com/codespaces).  

- Katika terminal ya Codespace iliyoundwa hivi karibuni, endesha mojawapo ya amri za kloni fupi/au sparse clone zilizo hapo juu ili kuleta folda za masomo unazohitaji pekee kwenye eneo la kazi la Codespace.
- Si lazima: baada ya kukloni ndani ya Codespaces, ondoa .git ili kupata nafasi zaidi (tazama amri za kuondoa hapo juu).
- Kumbuka: Ikiwa unapendelea kufungua repo moja kwa moja katika Codespaces (bila kloni ya ziada), fahamu kuwa Codespaces itaunda mazingira ya devcontainer na huenda ikaweka zaidi ya unavyohitaji.

#### Vidokezo

- Daima badilisha URL ya kloni kwa ile ya fork yako ikiwa unataka kuhariri/au kufanya commit.
- Ikiwa baadaye utahitaji historia au faili zaidi, unaweza kuzileta au kurekebisha sparse-checkout ili kujumuisha folda za ziada.

## Kuendesha Msimbo

Kozi hii inatoa mfululizo wa Jupyter Notebooks unazoweza kuendesha ili kupata uzoefu wa vitendo wa kuunda AI Agents.

Notebook za Foundry zinatumia **Microsoft Agent Framework (MAF)**. `FoundryChatClient` hutuma maombi kwa **Responses API kwenye mradi wako wa Foundry**. Agent na zana zake za Python huendeshwa kwenye kernel; kuita `as_agent()` hakuchapishi agent inayopangishwa.

Maelekezo yaliyo hapa chini yanatumika kwa notebook za `*-python-agent-framework.ipynb` . Sampuli nyingine za Python, zikiwemo notebook tofauti za Azure OpenAI na modeli za ndani, zina mahitaji yake ya awali.

## Mahitaji

- Python 3.12+
  - **KUMBUKA**: Ikiwa hujasakinisha Python3.12, hakikisha unaisakinisha. Kisha unda venv yako kwa kutumia python3.12 ili kuhakikisha matoleo sahihi yanasakinishwa kutoka faili ya requirements.txt.
  
    >Mfano

    Unda saraka ya Python venv:

    ```bash
    python -m venv venv
    ```

    Kisha washa mazingira ya venv kwa:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Kwa mifano ya msimbo inayotumia .NET, hakikisha unasakinisha [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo la baadaye. Kisha, angalia toleo la .NET SDK ulilosakinisha:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Inahitajika kwa uthibitishaji. Isakinishe kutoka [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Usajili wa Azure** — Kwa kupata huduma za Microsoft Foundry na Microsoft Foundry Agent Service.
- **Mradi wa Microsoft Foundry** — Mradi wenye modeli iliyotumwa (kwa mfano, `gpt-5-mini`). Tazama [Hatua ya 1](#step-1-create-a-microsoft-foundry-project) hapa chini.

Tumejumuisha faili ya `requirements.txt` katika mzizi wa hifadhi hii ambayo ina vifurushi vyote vya Python vinavyohitajika kuendesha mifano ya msimbo.

Unaweza kuvisakinisha kwa kuendesha amri ifuatayo kwenye terminal yako ukiwa kwenye mzizi wa hifadhi:

```bash
pip install -r requirements.txt
```

Tunapendekeza kuunda mazingira pepe ya Python ili kuepuka migongano na matatizo yoyote.

## Sanidi VSCode

Hakikisha unatumia toleo sahihi la Python katika VSCode.

![picha](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Sanidi Microsoft Foundry na Microsoft Foundry Agent Service

### Hatua ya 1: Unda Mradi wa Microsoft Foundry

Unahitaji **mradi** wa Microsoft Foundry wenye modeli iliyotumwa ili kuendesha notebook. Ikiwa tayari unaweza kufikia mradi huo, nenda kwenye Hatua ya 2. Vinginevyo, unda mradi katika mazingira ya sasa ya Microsoft Foundry; hub haihitajiki.

1. Nenda kwenye [ai.azure.com](https://ai.azure.com) na uingie kwa akaunti yako ya Azure.
2. Chagua **Create project** na ufuate maelekezo ili kuunda mradi wako.
3. Katika mradi, nenda kwenye **Build** → **Models**, chagua modeli inayotumika na uitume.

### Hatua ya 2: Pata Endpoint ya Mradi Wako na Jina la Usambazaji wa Modeli

Kutoka kwenye mradi wako katika tovuti ya Microsoft Foundry:

- **Endpoint ya Mradi** — Nenda kwenye ukurasa wa **Overview** na unakili URL ya endpoint.

![Mfuatano wa Muunganisho wa Mradi](../../../translated_images/sw/project-endpoint.8cf04c9975bbfbf1.webp)

- **Jina la Usambazaji wa Modeli** — Nenda kwenye **Build** → **Models**, chagua modeli uliyotuma na uandike jina lake la usambazaji.

### Hatua ya 3: Ingia kwenye Azure kwa kutumia `az login`

Endesha `az login` kwenye terminal **katika mashine au Codespace inayoendesha Jupyter kernel yako**. Chagua usajili wenye mradi wa Hatua ya 1.

#### Akaunti binafsi za Microsoft

Akaunti binafsi ya Microsoft (kama vile `@hotmail.com` au `@outlook.com`) yenye usajili wa Azure wa bure au wa kulipa kadri unavyotumia inaweza kutumia notebook hizi. **Huhitaji** akaunti ya kazini au shuleni wala tenant mpya. Usajili wako tayari umehusishwa na tenant ya Microsoft Entra, mara nyingi huitwa **Default Directory**. Bado unahitaji modeli iliyotumwa na quota inayopatikana; miito ya modeli inaweza kutozwa.

Katika tovuti ya Azure, badili hadi saraka yenye usajili wako na unakili **Microsoft Entra ID → Overview → Tenant ID**. Ikiwa CLI tayari imechagua usajili sahihi, `az account show --query tenantId -o tsv` hutoa ID hiyo hiyo. Badilisha viwakilishi vilivyo hapa chini (pamoja na mabano ya pembe):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Kwa nini `az login`?** Notebook hizi hutumia `AzureCliCredential` hivyo hutumia utambulisho wa CLI uliouchagua, si akaunti nyingine iliyohifadhiwa na kihariri chako. Ufunguo wa API ya modeli hauhitajiki. Kwa kawaida **huhitaji** kupitisha `--scope`: SDK huomba token ya huduma. Ikiwa CLI inakuomba waziwazi uingie tena kwa hadhira ya Foundry, tumia `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Hifadhi kiambishi awali cha `https://` .

#### Mpe mwanafunzi ufikiaji wa mradi

Ili kuendesha notebook hizi dhidi ya usambazaji uliopo, tumia **Foundry User** (zamani ikiitwa **Azure AI User**) kwenye **mradi wa Foundry**, au ruhusa sawa za data-plane zilizorithiwa kutoka rasilimali yake kuu. Jukumu hili linawezesha inference ya mradi na uundaji wa agent. Ruhusa ya kuona au kusimamia rasilimali ya Azure yenyewe haitoi ufikiaji wa data-plane. Kuunda mradi na kutuma modeli katika Hatua ya 1 ni kazi tofauti za kiutawala.

Katika sehemu ya **Access control (IAM)**, ya mradi, angalia ufikiaji wa mwanafunzi kabla ya kuongeza jukumu. Ikihitajika, mwombe mtu mwenye ruhusa ya kugawa majukumu katika wigo huo (kwa mfano, **Owner** katika wigo huo) aendeshe amri ifuatayo. Tumia **object ID ya mtumiaji wa mwanafunzi katika tenant ya mradi**, si barua pepe yake, tenant ID au subscription ID. Mwanafunzi anaweza kuipata baada ya kuingia kwa kutumia `az ad signed-in-user show --query id -o tsv`. Nakili **resource ID** (inayoishia kwa `/accounts/<account>/projects/<project>`) kamili ya Azure ya mradi kutoka kwenye sifa zake katika tovuti; **si** endpoint ya HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Hii ndiyo role ID thabiti inayopendekezwa katika [Microsoft Learn: udhibiti wa ufikiaji unaotegemea majukumu kwa Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Subiri dakika chache ili ugawaji mpya uanze kutumika.

### Hatua ya 4: Unda Faili Yako ya `.env` :

Nakili faili ya mfano:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Fungua `.env` na ujaze thamani hizi mbili:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Kigezo | Mahali pa kukipata |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Tovuti ya Foundry → mradi wako → ukurasa wa **Overview** wa mradi |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Tovuti ya Foundry → **Build** → **Models** → jina la usambazaji wa modeli yako iliyotumwa |
| `AZURE_TENANT_ID` (si lazima) | Weka tenant ID kutoka Hatua ya 3 ili kuelekeza maombi ya token kwenye saraka ya mradi. Acha bila kuweka ili kutumia saraka ya CLI inayotumika. |

Hayo yanatosha kwa masomo mengi! Notebook zitajithibitisha kiotomatiki kupitia kipindi chako cha `az login` .

### Hatua ya 5: Sakinisha Vitegemezi vya Python

```bash
pip install -r requirements.txt
```

Endesha hii ndani ya mazingira pepe uliyounda awali, kisha chagua mazingira hayo kama Jupyter kernel ya notebook.

### Thibitisha usanidi wako

- [ ] Endesha `az account show` katika mazingira ya kernel. Angalia `tenantId` na usajili `id` ukilinganisha na saraka na usajili ulioonyeshwa kwa mradi wa Foundry katika tovuti ya Azure.
- [ ] Endesha `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Muhuri wa muda unamaanisha Entra imetoa token ya Foundry; hoja huepuka kuonyesha token yenyewe. Hii **haijaribu** ruhusa za mradi.
- [ ] Fungua rasilimali ya Foundry na mradi wa usajili huo. Linganisha **Overview → Project endpoint** yake na `AZURE_AI_PROJECT_ENDPOINT` katika `.env`yako, ikijumuisha jina la host la akaunti na `/api/projects/<project-name>`. Angalia jina la usambazaji katika mradi huo huo. URL pekee haitambui usajili au tenant.
- [ ] Baada ya `az login`, `az account set` au kuhariri `.env` , anzisha upya Jupyter kernel, kisha endesha notebook kuanzia seli ya kwanza. Ukaguzi wa awali hukagua usanidi na upatikanaji wa token; uendeshaji wa kwanza wa agent hukagua ufikiaji wa huduma. Usishiriki token au matokeo ya akaunti ambayo hayajafichwa taarifa nyeti unapoomba usaidizi.

## Usanidi wa Hiari: Foundry IQ (Azure AI Search; Masomo ya 5 na 16)

Masomo ya 5 na 16 hutumia **hifadhi ya maarifa iliyo kwenye kumbukumbu** kwa chaguo-msingi. Somo la 5 haliwasiliani kamwe na huduma ya Search. Somo la 16 hubadilisha hadi index iliyopo tu wakati **vyote viwili** `AZURE_SEARCH_SERVICE_ENDPOINT` na `AZURE_SEARCH_API_KEY` vimewekwa. Hufanya maswali kwenye index pekee, kwa hiyo tumia **ufunguo wa kuuliza**, si ufunguo wa msimamizi. Tazama [mahitaji ya awali ya Somo la 16](../16-deploying-scalable-agents/README.md#prerequisites) kwa sehemu za index.

Hatua za RBAC zilizo hapa chini zinatumika kwa mwongozo tofauti wa kuunda index na msimbo wako mwenyewe. Ziachie notebook za masomo; haziwezeshi Search bila ufunguo katika Somo la 16.

1. **Washa ufikiaji unaotegemea majukumu** kwenye huduma yako ya utafutaji:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Jipe majukumu yanayohitajika** (kuunda/kupakia index na kufanya maswali):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Ongeza endpoint** kwenye faili yako ya `.env` :

| Kigezo | Mahali pa kukipata |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Tovuti ya Azure → rasilimali yako ya **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Kwa muunganisho wa hiari wa Somo la 16: Tovuti ya Azure → huduma yako ya utafutaji → **Settings** → **Keys** → **Manage query keys** |

> **Kwa nini utumie ufikiaji bila ufunguo?** Funguo za msimamizi hutoa ufikiaji kamili wa kuandika kwenye huduma yako ya utafutaji na zinaweza kuvuja kupitia faili za `.env` . Kwa RBAC, utambulisho wako wa `az login` hutumika badala yake — mtindo ule ule wa Entra ID bila ufunguo unaotumiwa na notebook za kozi (kupitia `AzureCliCredential` / `DefaultAzureCredential`). Tazama [Kuunganisha kwenye Azure AI Search kwa kutumia majukumu](https://learn.microsoft.com/azure/search/search-security-rbac).

Tazama [mwongozo wa usanidi wa Azure AI Search](./AzureSearch.md) kwa mifano kamili ya kuunda index katika Python na .NET.

## Usanidi wa Ziada kwa Notebook Zinazoita Azure OpenAI Moja kwa Moja

Lahaja ya Azure OpenAI katika Somo la 2 na daftari la ujumbe wa mfumo katika Somo la 6 huita **Azure OpenAI** moja kwa moja badala ya kupitia mradi wa Foundry. Weka tu vigeu vifuatavyo kwa sampuli zinazovitumia; havihitajiki kwa `*-python-agent-framework.ipynb`.

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Tovuti ya Azure → rasilimali yako ya **Azure OpenAI** → **Keys and Endpoint** → Endpoint (kwa mfano, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Jina la modeli yako iliyowekwa (kwa mfano, `gpt-5-mini`) inayotumia API ya Responses |
| `AZURE_OPENAI_API_KEY` | Si lazima — ikiwa tu unatumia uthibitishaji unaotegemea ufunguo badala ya `az login` / Entra ID |

> API ya Responses hutumia endpoint thabiti ya `/openai/v1/`, kwa hivyo `api-version` haihitajiki. Ingia ukitumia `az login` ili kutumia uthibitishaji wa Entra ID usiohitaji ufunguo.

## Mtoa Huduma Mbadala: MiniMax (Inaoana na OpenAI)

[MiniMax](https://platform.minimaxi.com/) hutoa modeli zenye muktadha mkubwa (hadi tokeni 204K) kupitia API inayoana na OpenAI. Kwa kuwa `OpenAIChatClient` ya Microsoft Agent Framework hufanya kazi na endpoint yoyote inayoana na OpenAI, unaweza kutumia MiniMax kama mbadala wa moja kwa moja kwa masomo yanayotumia `OpenAIChatClient`.

Ongeza vigeu hivi kwenye faili yako ya `.env`:

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Jukwaa la MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Tumia `https://api.minimax.io/v1` (thamani chaguomsingi) |
| `MINIMAX_MODEL_ID` | Jina la modeli ya kutumia (kwa mfano, `MiniMax-M3`) |

**Modeli za mfano**: `MiniMax-M3` (inayopendekezwa), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (majibu ya haraka zaidi). Majina na upatikanaji wa modeli yanaweza kubadilika kadiri muda unavyopita, na ufikiaji wa modeli fulani unaweza kutegemea akaunti yako.

Sampuli za msimbo zinazotumia `OpenAIChatClient` (kwa mfano, mtiririko wa kazi wa kuweka nafasi ya hoteli katika Somo la 14) zitatambua na kutumia usanidi wako wa MiniMax kiotomatiki wakati `MINIMAX_API_KEY` imewekwa.

## Mtoa Huduma Mbadala: Novita AI (Inaoana na OpenAI)

[Novita AI](https://novita.ai/llm-api) hutoa API inayoana na OpenAI kwa LLM za chanzo huria na za kisasa (DeepSeek, Llama, Qwen, na nyinginezo). Kwa kuwa `OpenAIChatClient` ya Microsoft Agent Framework hufanya kazi na endpoint yoyote inayoana na OpenAI, unaweza kutumia Novita AI kama mbadala wa moja kwa moja wa Azure OpenAI au OpenAI.

Ongeza vigeu hivi kwenye faili yako ya `.env`:

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `NOVITA_API_KEY` | [Dashibodi ya Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Tumia `https://api.novita.ai/openai/v1` (thamani chaguomsingi) |
| `NOVITA_MODEL_ID` | Jina la modeli ya kutumia (kwa mfano, `moonshotai/kimi-k3`) |

**Modeli za mfano**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI pia hupangisha familia nyingine nyingi za modeli za chanzo huria (Llama, Qwen, GLM, na nyinginezo) — angalia [maktaba ya modeli za Novita AI](https://novita.ai/llm-api) kwa orodha ya sasa ya modeli zinazopatikana na vitambulisho vyake.

Sampuli za sasa hazitumii vigeu vya `NOVITA_*` kiotomatiki. Ili kutumia Novita AI, pitisha thamani hizi waziwazi unapounda `OpenAIChatClient` katika sampuli unayoendesha.

## Mtoa Huduma Mbadala: Foundry Local (Endesha Modeli Kwenye Kifaa)

[Foundry Local](https://foundrylocal.ai) ni programu nyepesi ya wakati wa utekelezaji inayopakua, kudhibiti na kutoa modeli za lugha **kwenye mashine yako mwenyewe kabisa** kupitia API inayoana na OpenAI — hakuna wingu linalohitajika.

Kwa kuwa `OpenAIChatClient` ya Microsoft Agent Framework hufanya kazi na endpoint yoyote inayoana na OpenAI, Foundry Local ni mbadala wa moja kwa moja unaofanya kazi ndani ya kifaa chako badala ya Azure OpenAI.

**1. Sakinisha Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Pakua na uendeshe modeli** (hii pia huanzisha huduma ya ndani):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Sakinisha Python SDK** inayotumika kupakia modeli na kuanzisha endpoint ya ndani:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Elekeza Microsoft Agent Framework kwenye modeli yako ya ndani:**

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

> **Kumbuka:** Foundry Local hutoa endpoint ya **Chat Completions** inayoana na OpenAI. Itumie kwa uundaji wa ndani na hali za kufanya kazi bila mtandao. Ili kupata seti kamili ya vipengele vya API ya **Responses** (mazungumzo yenye hali, n.k.), tumia Azure OpenAI au mradi wa Microsoft Foundry.

## Usanidi wa Ziada wa Somo la 8 (Mtiririko wa Kazi wa Bing Grounding)

Sampuli ya mtiririko wa kazi wa masharti katika Somo la 8 hutumia **Grounding with Bing Search**. Inahitaji rasilimali tofauti ya Bing inayolipiwa na kuunganishwa na mradi wako wa Foundry, pamoja na uwekaji wa modeli unaotumia zana hiyo. Mwombe msimamizi wa mradi aandae na kuunganisha rasilimali hiyo; watumiaji wa kawaida wa daftari wanahitaji tu ruhusa ya kutumia muunganisho uliopo wa mradi. Tazama [Kuweka mawakala msingi kwa zana za Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) kwa hatua za sasa za usanidi.

Weka kigeu hiki katika `.env` ikiwa unapanga kuendesha sampuli:

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `BING_CONNECTION_ID` | Katika mradi wako wa Foundry, fungua **Connections**, chagua muunganisho wa Bing Search, na unakili kitambulisho kamili cha muunganisho wa mradi. Tazama [mwongozo wa usanidi wa Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Utatuzi wa Matatizo

### “Uthibitishaji umeshindwa dhidi ya tenant” au hitilafu za AADSTS

Angalia saraka ya mradi, kisha endesha `az login --tenant "<tenant-id>"` na uchague tena usajili wake. Ikiwa umeweka `AZURE_TENANT_ID`, lazima ilingane. Kamilisha kidokezo chochote cha MFA au idhini kinachohitaji hatua zako. Hitilafu ikiendelea, tumia msimbo mahususi wa AADSTS kuitambua; kuunda saraka mpya hakutoi ufikiaji wa mradi uliopo.

### Ruhusa ya 401 au 403 Imenyimwa

**401** kwa kawaida humaanisha kuwa huduma haikukubali tokeni: angalia kuingia, tenant, endpoint ya mradi na hadhira ya tokeni katika [Thibitisha usanidi wako](#verify-your-setup). **403** baada ya kupata tokeni kwa mafanikio kwa kawaida humaanisha kuwa akaunti iliyoingia haina jukumu la **Foundry User** kwenye mradi huo. Angalia jukumu lililotolewa kwa ufanisi, upeo wake na muda wa kusambazwa kabla ya kujaribu tena. Kuita modeli ya Azure OpenAI moja kwa moja kwa mafanikio hakuthibitishi ufikiaji wa Foundry Agent Service.

### Terminal inafanya kazi lakini daftari halifanyi kazi

Katika VS Code, tumia **Select Kernel** kuchagua mazingira ya Python ambamo ulisakinisha `requirements.txt`. Ikiwa huna uhakika, angalia `import sys; print(sys.executable)` kwenye daftari. Terminal ya ndani, kernel ya mbali na Codespace zinaweza kuwa na vipindi tofauti vya CLI. Ingia katika mazingira ambamo kernel inaendeshwa, angalia kama kuna vigeu vya zamani vya shell vinavyobatilisha `.env`, anzisha upya kernel na uendeshe tena kuanzia kisanduku cha kwanza. Akaunti ya Azure ya VS Code inaweza kuwa tofauti na `az account show`; madaftari haya hutumia akaunti hiyo ya pili kimakusudi.

Ikiwa sampuli nyingine inatumia `DefaultAzureCredential`, [mnyororo wake wa vitambulisho](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) unaweza kuchagua mkuu wa huduma aliyesanidiwa kwenye mazingira, utambulisho unaodhibitiwa au utambulisho uliohifadhiwa wa VS Code kabla ya CLI. Angalia ni utambulisho upi ulio na jukumu la mradi. Kwa zoezi la ndani linalotegemea CLI, tumia `AzureCliCredential` badala ya kukabidhi ruhusa kwa utambulisho usiokusudiwa.

### Dirisha la kuingia halifanyi kazi kwenye Windows au haliwezi kufunguka kwa mbali

Kwa hitilafu ya Windows Web Account Manager (WAM), jaribu kuingia kupitia kivinjari: endesha `az config set core.enable_broker_on_windows=false`, kisha `az login --tenant "<tenant-id>"`. Rudisha chaguo kuwa `true` ili kurejesha WAM. Kwa Codespaces, SSH au mazingira mengine yasiyo na kivinjari, endesha `az login --tenant "<tenant-id>" --use-device-code` **kwenye terminal ya mbali** na ufuate maagizo yake. Tazama [kuingia kwa maingiliano kwa Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Hitilafu za Uthibitishaji wa Cheti cha SSL kwenye macOS

Ikiwa unatumia macOS na unakumbana na hitilafu kama hii:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Hili ni tatizo linalojulikana la Python kwenye macOS ambapo vyeti vya SSL vya mfumo haviaminikiwi kiotomatiki. Jaribu suluhisho zifuatazo kwa mpangilio:

**Chaguo la 1: Endesha hati ya Install Certificates ya Python (inapendekezwa)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Chaguo la 2: Sakinisha na utumie `truststore`**

```bash
pip install truststore
```

Kisha ongeza yafuatayo juu ya daftari au hati yako kabla ya kufanya miito yoyote ya mtandao:

```python
import truststore
truststore.inject_into_ssl()
```

## Umekwama Mahali Fulani?

Ikiwa una matatizo yoyote ya kuendesha usanidi huu, jiunge nasi kwenye <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord ya Jumuiya ya Azure AI</a> au <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">fungua suala</a>.

## Somo Linalofuata

Sasa uko tayari kuendesha msimbo wa kozi hii. Furahia kujifunza zaidi kuhusu ulimwengu wa Mawakala wa AI! 

[Utangulizi wa Mawakala wa AI na Matumizi ya Mawakala](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->