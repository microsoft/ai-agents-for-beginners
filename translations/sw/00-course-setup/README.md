# Usanidi wa Kozi

## Utangulizi

Somo hili litashughulikia jinsi ya kuendesha sampuli za msimbo za kozi hii.

## Jiunge na Wanafunzi Wengine na Upate Usaidizi

Kabla ya kuanza kuunda nakala ya repo yako, jiunge na [Kituo cha Discord cha AI Agents For Beginners](https://aka.ms/ai-agents/discord) ili upate usaidizi wowote wa usanidi, majibu ya maswali kuhusu kozi, au uwasiliane na wanafunzi wengine.

## Unda Nakala au Fork ya Repo Hii

Ili kuanza, tafadhali unda nakala au fork ya GitHub Repository. Hii itakuundia toleo lako la nyenzo za kozi ili uweze kuendesha, kujaribu na kurekebisha msimbo!

Unaweza kufanya hivyo kwa kubofya kiungo cha <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">kufanya fork ya repo</a>

Sasa unapaswa kuwa na toleo lako lililofanyiwa fork la kozi hii kwenye kiungo kifuatacho:

![Repo Iliyofanyiwa Fork](../../../translated_images/sw/forked-repo.33f27ca1901baa6a.webp)

### Klonia ya Kina Kidogo (inapendekezwa kwa warsha / Codespaces)

  >Repo kamili inaweza kuwa kubwa (~GB 3) unapopakua historia kamili na faili zote. Ikiwa unahudhuria warsha pekee au unahitaji folda chache tu za masomo, klonia ya kina kidogo (au klonia iliyochaguliwa kwa sehemu) hupakua kiasi kidogo zaidi.

#### Klonia ya haraka ya kina kidogo — historia ndogo, faili zote

Badilisha `<your-username>` katika amri zilizo hapa chini kwa URL ya fork yako (au URL ya upstream ukipendelea).

Ili ku-klonia historia ya commit ya hivi karibuni pekee (upakuaji mdogo):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ili ku-klonia tawi maalum:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Klonia (sehemu) — blobs chache na folda zilizochaguliwa pekee

Hii hutumia partial clone na sparse-checkout (inahitajika Git 2.25+ na inapendekezwa kutumia Git ya kisasa inayotumia partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Nenda ndani ya folda ya repo:

```bash
cd ai-agents-for-beginners
```

Kisha bainisha folda unazotaka (mfano ulio hapa chini unaonyesha folda mbili):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Baada ya ku-klonia na kuthibitisha faili, ikiwa unahitaji faili pekee na unataka kuachia nafasi (bila historia ya git), tafadhali futa metadata ya repo (💀haiwezi kutenduliwa — utapoteza utendaji wote wa Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Kutumia GitHub Codespaces (inapendekezwa ili kuepuka upakuaji mkubwa kwenye kompyuta yako)

- Unda Codespace mpya ya repo hii kupitia [kiolesura cha GitHub](https://github.com/codespaces).  

- Katika terminal ya Codespace mpya, endesha mojawapo ya amri za klonia ya kina kidogo/au klonia ya sehemu zilizo hapo juu ili kuleta folda za masomo unazohitaji pekee kwenye nafasi ya kazi ya Codespace.
- Si lazima: baada ya ku-klonia ndani ya Codespaces, ondoa .git ili kuachia nafasi zaidi (tazama amri za uondoaji hapo juu).
- Dokezo: Ukipendelea kufungua repo moja kwa moja katika Codespaces (bila klonia ya ziada), fahamu kwamba Codespaces itaunda mazingira ya devcontainer na bado inaweza kuandaa zaidi ya unachohitaji.

#### Vidokezo

- Badilisha URL ya klonia kila mara iwe ya fork yako ikiwa unataka kuhariri/na kufanya commit.
- Ukipata hitaji la historia au faili zaidi baadaye, unaweza kuzichukua au kurekebisha sparse-checkout ili ijumuisha folda za ziada.

## Kuendesha Msimbo

Kozi hii inatoa mfululizo wa Jupyter Notebooks unazoweza kutumia ili upate uzoefu wa vitendo wa kuunda AI Agents.

Notebooks za Foundry hutumia **Microsoft Agent Framework (MAF)**. `FoundryChatClient` hutuma maombi kwa **Responses API katika mradi wako wa Foundry**. Agent na zana zake za Python huendeshwa kwenye kernel; kuita `as_agent()` hakuchapishi agent inayopangishwa.

Maelekezo yaliyo hapa chini yanatumika kwa `*-python-agent-framework.ipynb` notebooks. Sampuli nyingine za Python, zikiwemo notebooks tofauti za Azure OpenAI na modeli za ndani, zina mahitaji yake ya awali.

## Mahitaji

- Python 3.12+
  - **KUMBUKA**: Ikiwa huna Python3.12 iliyosakinishwa, hakikisha umeisakinisha. Kisha unda venv yako kwa kutumia python3.12 ili kuhakikisha kuwa matoleo sahihi yanasakinishwa kutoka kwenye faili ya requirements.txt.
  
    >Mfano

    Unda folda ya Python venv:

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

- .NET 10+: Kwa sampuli za msimbo zinazotumia .NET, hakikisha umesakinisha [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) au toleo jipya zaidi. Kisha, angalia toleo la .NET SDK lililosakinishwa:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Inahitajika kwa uthibitishaji. Isakinishe kutoka [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Usajili wa Azure** — Kwa ufikiaji wa Microsoft Foundry na Microsoft Foundry Agent Service.
- **Mradi wa Microsoft Foundry** — Mradi wenye modeli iliyosambazwa (kwa mfano, `gpt-5-mini`). Tazama [Hatua ya 1](#step-1-create-a-microsoft-foundry-project) hapa chini.

Tumejumuisha faili ya `requirements.txt` katika mzizi wa repo hii iliyo na vifurushi vyote vya Python vinavyohitajika kuendesha sampuli za msimbo.

Unaweza kuvisakinisha kwa kuendesha amri ifuatayo kwenye terminal yako ukiwa kwenye mzizi wa repo:

```bash
pip install -r requirements.txt
```

Tunapendekeza uunde mazingira pepe ya Python ili kuepuka migongano na matatizo.

## Sanidi VSCode

Hakikisha unatumia toleo sahihi la Python katika VSCode.

![picha](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Sanidi Microsoft Foundry na Microsoft Foundry Agent Service

### Hatua ya 1: Unda Mradi wa Microsoft Foundry

Unahitaji **mradi wa Microsoft Foundry** wenye modeli iliyosambazwa ili kuendesha notebooks. Ikiwa tayari una ufikiaji wa mradi, ruka hadi Hatua ya 2. Vinginevyo, unda mradi katika matumizi ya sasa ya Microsoft Foundry; hub haihitajiki.

1. Nenda kwenye [ai.azure.com](https://ai.azure.com) na uingie kwa kutumia akaunti yako ya Azure.
2. Chagua **Unda mradi** na ufuate maelekezo ili kuunda mradi wako.
3. Katika mradi, nenda kwenye **Build** → **Models**, chagua modeli inayotumika na uisambaze.

### Hatua ya 2: Pata Endpoint ya Mradi Wako na Jina la Usambazaji wa Modeli

Kutoka kwenye mradi wako katika tovuti ya Microsoft Foundry:

- **Endpoint ya Mradi** — Nenda kwenye ukurasa wa **Muhtasari** na unakili URL ya endpoint.

![Mfuatano wa Muunganisho wa Mradi](../../../translated_images/sw/project-endpoint.8cf04c9975bbfbf1.webp)

- **Jina la Usambazaji wa Modeli** — Nenda kwenye **Build** → **Models**, chagua modeli uliyosambaza na uandike jina lake la usambazaji.

### Hatua ya 3: Ingia kwenye Azure ukitumia `az login`

Endesha `az login` kwenye terminal **ya mashine au Codespace inayoendesha Jupyter kernel yako**. Chagua usajili ulio na mradi wa Hatua ya 1.

#### Akaunti binafsi za Microsoft

Akaunti binafsi ya Microsoft (kama vile `@hotmail.com` au `@outlook.com`) yenye usajili wa Azure wa bila malipo au wa kulipia kadri unavyotumia inaweza kutumia notebooks hizi. Huhitaji **si** akaunti ya kazini au shuleni au tenant mpya. Usajili wako tayari umehusishwa na tenant ya Microsoft Entra, ambayo mara nyingi huitwa **Default Directory**. Bado unahitaji usambazaji wa modeli na quota inayopatikana; matumizi ya modeli yanaweza kutozwa.

Katika tovuti ya Azure, badilisha hadi saraka iliyo na usajili wako na unakili **Microsoft Entra ID → Overview → Tenant ID**. Ikiwa CLI tayari imechagua usajili sahihi, `az account show --query tenantId -o tsv` hutoa ID ileile. Badilisha nafasi za vishikiliaji hapa chini (pamoja na alama za pembe):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Kwa nini `az login`?** Notebooks hizi hutumia `AzureCliCredential` kwa hiyo hutumia utambulisho wa CLI uliochagua, wala si akaunti nyingine iliyohifadhiwa na kihariri chako. Hakuna ufunguo wa API wa modeli unaohitajika. Kwa kawaida huhitaji **si** kupitisha `--scope`: SDK huomba tokeni ya huduma. Ikiwa CLI itakuomba wazi uingie tena kwa ajili ya hadhira ya Foundry, tumia `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Hifadhi kiambishi awali cha `https://` .

#### Mpe mwanafunzi ufikiaji wa mradi

Ili kuendesha notebooks hizi kwa kutumia usambazaji uliopo, tumia jukumu la **Foundry User** (lililojulikana awali kama **Azure AI User**) kwenye **mradi wa Foundry**, au ruhusa sawa za data-plane zilizorithiwa kutoka kwenye rasilimali yake kuu. Jukumu hili huruhusu uingizaji wa hitimisho wa mradi na ujenzi wa mawakala. Ruhusa ya kutazama au kudhibiti rasilimali ya Azure pekee haitoi ufikiaji wa data-plane. Kuunda mradi na kusambaza modeli katika Hatua ya 1 ni kazi tofauti za usimamizi.

Katika sehemu ya mradi ya **Udhibiti wa ufikiaji (IAM)**, angalia ufikiaji wa mwanafunzi kabla ya kumpa jukumu. Ikihitajika, mwombe mtu mwenye ruhusa ya kugawa majukumu katika kiwango hicho (kwa mfano, **Owner** hapo) aendeshe amri ifuatayo. Tumia **kitambulisho cha object ya mtumiaji cha mwanafunzi katika tenant ya mradi**, si barua pepe yake, tenant ID au subscription ID. Mwanafunzi anaweza kukipata baada ya kuingia kwa kutumia `az ad signed-in-user show --query id -o tsv`. Nakili Azure **resource ID** (kamili ya mradi inayoishia kwa `/accounts/<account>/projects/<project>`) kutoka kwenye sifa zake katika tovuti; hii ni **si** endpoint ya HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Hii ndiyo role ID thabiti inayopendekezwa katika [Microsoft Learn: udhibiti wa ufikiaji unaotegemea jukumu kwa Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Subiri dakika chache ili jukumu jipya lianze kutumika.

### Hatua ya 4: Unda Faili Yako ya `.env` Faili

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
| `AZURE_AI_PROJECT_ENDPOINT` | Tovuti ya Foundry → mradi wako → **Muhtasari** ukurasa |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Tovuti ya Foundry → **Build** → **Models** → jina la usambazaji wa modeli uliyosambaza |
| `AZURE_TENANT_ID` (si lazima) | Weka tenant ID kutoka Hatua ya 3 ili kuelekeza maombi ya tokeni kwenye saraka ya mradi. Acha bila kuweka ili kutumia saraka inayotumika ya CLI. |

Hayo ndiyo yote yanayohitajika kwa masomo mengi! Notebooks zitajithibitisha kiotomatiki kupitia kipindi chako cha `az login` .

### Hatua ya 5: Sakinisha Vitegemezi vya Python

```bash
pip install -r requirements.txt
```

Endesha hili ndani ya mazingira pepe uliyounda awali, kisha chagua mazingira hayo kama Jupyter kernel ya notebook.

### Thibitisha usanidi wako

- [ ] Endesha `az account show` katika mazingira ya kernel. Linganisha `tenantId` na usajili `id` na saraka na usajili unaoonyeshwa kwa mradi wa Foundry katika tovuti ya Azure.
- [ ] Endesha `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Muhuri wa muda unaonyesha kuwa Entra imetoa tokeni ya Foundry; swali hili halionyeshi tokeni yenyewe. Hili **hali** jaribu ruhusa za mradi.
- [ ] Fungua rasilimali ya Foundry ya usajili huo na mradi wake. Linganisha **Muhtasari → Endpoint ya mradi** na `AZURE_AI_PROJECT_ENDPOINT` katika yako `.env`, ikijumuisha jina la seva pangishi la akaunti na `/api/projects/<project-name>`. Angalia jina la usambazaji katika mradi huohuo. URL pekee haibainishi usajili au tenant.
- [ ] Baada ya `az login`, `az account set` au `.env` kuhariri, anzisha upya Jupyter kernel, kisha endesha notebook kuanzia kisanduku cha kwanza. Ukaguzi wa awali hukagua usanidi na upatikanaji wa tokeni; uendeshaji wa kwanza wa agent hukagua ufikiaji wa huduma. Usishiriki tokeni au matokeo ya akaunti yasiyofichwa unapoomba usaidizi.

## Usanidi wa Hiari: Foundry IQ (Azure AI Search; Masomo ya 5 na 16)

Masomo ya 5 na 16 hutumia **hifadhidata ya maarifa ya ndani ya kumbukumbu** kwa chaguomsingi. Somo la 5 haliwasiliani kamwe na huduma ya Search. Somo la 16 hutumia faharasa iliyopo tu wakati **vyote viwili** `AZURE_SEARCH_SERVICE_ENDPOINT` na `AZURE_SEARCH_API_KEY` vimewekwa. Hufanya tu utafutaji kwenye faharasa, kwa hiyo tumia **ufunguo wa swala**, si ufunguo wa msimamizi. Tazama [mahitaji ya awali ya Somo la 16](../16-deploying-scalable-agents/README.md#prerequisites) kwa sehemu za faharasa.

Hatua za RBAC zilizo hapa chini zinahusu mwongozo tofauti wa kuunda faharasa na msimbo wako mwenyewe. Ziruke kwa notebooks za masomo; haziwezeshi Search bila ufunguo katika Somo la 16.

1. **Washa ufikiaji unaotegemea jukumu** kwenye huduma yako ya utafutaji:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Jipangie majukumu yanayohitajika** (kuunda/kupakia faharasa na kufanya utafutaji):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Ongeza endpoint** kwenye yako `.env` faili:

| Kigezo | Mahali pa kukipata |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Tovuti ya Azure → rasilimali yako ya **Azure AI Search** → **Muhtasari** → URL |
| `AZURE_SEARCH_API_KEY` | Kwa muunganisho wa hiari wa Somo la 16: Tovuti ya Azure → huduma yako ya utafutaji → **Mipangilio** → **Funguo** → **Dhibiti funguo za utafutaji** |

> **Kwa nini utumie bila ufunguo?** Funguo za msimamizi hutoa ufikiaji kamili wa kuandika kwenye huduma yako ya utafutaji na zinaweza kuvuja kupitia faili za `.env` . Kwa kutumia RBAC, utambulisho wako `az login` hutumika badala yake — mfumo huohuo wa Entra ID bila ufunguo unaotumiwa na notebooks za kozi (kupitia `AzureCliCredential` / `DefaultAzureCredential`). Tazama [Unganisha kwenye Azure AI Search ukitumia majukumu](https://learn.microsoft.com/azure/search/search-security-rbac).

Tazama [mwongozo wa usanidi wa Azure AI Search](./AzureSearch.md) kwa sampuli kamili za kuunda faharasa katika Python na .NET.

## Usanidi wa Ziada kwa Notebooks Zinazoita Azure OpenAI Moja kwa Moja

Lahaja ya Azure OpenAI katika Somo la 2 na daftari la ujumbe wa mfumo katika Somo la 6 huita **Azure OpenAI** moja kwa moja badala ya kupitia mradi wa Foundry. Weka tu vigeu vifuatavyo kwa sampuli zinazovitumia; havihitajiki kwa `*-python-agent-framework.ipynb`.

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Lango la Azure → rasilimali yako ya **Azure OpenAI** → **Vifunguo na Endpoint** → Endpoint (k.m. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Jina la modeli uliyosambaza (k.m. `gpt-5-mini`) inayotumia Responses API |
| `AZURE_OPENAI_API_KEY` | Si lazima — ikiwa tu unatumia uthibitishaji wa kutumia ufunguo badala ya `az login` / Entra ID |

> Responses API hutumia endpoint thabiti ya `/openai/v1/` endpoint, kwa hiyo hakuna `api-version` kinachohitajika. Ingia kwa kutumia `az login` ili utumie uthibitishaji wa Entra ID bila ufunguo.

## Mtoa Huduma Mbadala: MiniMax (Inayooana na OpenAI)

[MiniMax](https://platform.minimaxi.com/) hutoa modeli zenye muktadha mpana (hadi tokeni 204K) kupitia API inayooana na OpenAI. Kwa kuwa `OpenAIChatClient` hufanya kazi na endpoint yoyote inayooana na OpenAI, unaweza kutumia MiniMax kama mbadala wa moja kwa moja kwa masomo yanayotumia `OpenAIChatClient`.

Ongeza vigeu hivi kwenye faili yako ya `.env` faili:

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Jukwaa la MiniMax](https://platform.minimaxi.com/) → Vifunguo vya API |
| `MINIMAX_BASE_URL` | Tumia `https://api.minimax.io/v1` (thamani chaguomsingi) |
| `MINIMAX_MODEL_ID` | Jina la modeli ya kutumia (k.m., `MiniMax-M3`) |

**Modeli za Mfano**: `MiniMax-M3` (inayopendekezwa), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (majibu ya haraka). Majina ya modeli na upatikanaji wake vinaweza kubadilika kadiri muda unavyopita, na upatikanaji wa modeli fulani unaweza kutegemea akaunti yako.

Sampuli za msimbo zinazotumia `OpenAIChatClient` (k.m., mtiririko wa kazi wa kuhifadhi hoteli wa Somo la 14) zitagundua na kutumia kiotomatiki usanidi wako wa MiniMax ikiwa `MINIMAX_API_KEY` imewekwa.

## Mtoa Huduma Mbadala: Novita AI (Inayooana na OpenAI)

[Novita AI](https://novita.ai/llm-api) hutoa API inayooana na OpenAI kwa LLM huria na za kisasa zaidi (DeepSeek, Llama, Qwen na nyinginezo). Kwa kuwa `OpenAIChatClient` hufanya kazi na endpoint yoyote inayooana na OpenAI, unaweza kutumia Novita AI kama mbadala wa moja kwa moja wa Azure OpenAI au OpenAI.

Ongeza vigeu hivi kwenye faili yako ya `.env` faili:

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `NOVITA_API_KEY` | [Dashibodi ya Novita AI](https://novita.ai/settings/key-management) → Vifunguo vya API |
| `NOVITA_BASE_URL` | Tumia `https://api.novita.ai/openai/v1` (thamani chaguomsingi) |
| `NOVITA_MODEL_ID` | Jina la modeli ya kutumia (k.m., `moonshotai/kimi-k3`) |

**Modeli za Mfano**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI pia huandaa familia nyingine nyingi za modeli huria (Llama, Qwen, GLM na nyinginezo) — angalia [Maktaba ya modeli za Novita AI](https://novita.ai/llm-api) kwa orodha ya sasa ya modeli zinazopatikana na vitambulisho vyake.

Sampuli za sasa hazitumii kiotomatiki vigeu vya `NOVITA_*` . Ili kutumia Novita AI, pitisha thamani hizi waziwazi wakati wa kuunda `OpenAIChatClient` katika sampuli unayoendesha.

## Mtoa Huduma Mbadala: Foundry Local (Endesha Modeli Kwenye Kifaa Chako)

[Foundry Local](https://foundrylocal.ai) ni mazingira mepesi ya uendeshaji yanayopakua, kusimamia na kutoa huduma kwa modeli za lugha **kwenye mashine yako mwenyewe pekee** kupitia API inayooana na OpenAI — bila kuhitaji wingu.

Kwa kuwa `OpenAIChatClient` hufanya kazi na endpoint yoyote inayooana na OpenAI, Foundry Local ni mbadala wa ndani wa Azure OpenAI unaoweza kutumia moja kwa moja.

**1. Sakinisha Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Pakua na uendeshe modeli** (hatua hii pia huwasha huduma ya ndani):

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

> **Kumbuka:** Foundry Local hutoa endpoint ya **Chat Completions** . Itumie kwa uundaji wa ndani na hali za matumizi bila intaneti. Ili kupata vipengele vyote vya **Responses API** seti ya vipengele (mazungumzo yenye hali, n.k.), tumia Azure OpenAI au mradi wa Microsoft Foundry.

## Usanidi wa Ziada kwa Somo la 8 (Mtiririko wa Kazi wa Bing Grounding)

Sampuli ya mtiririko wa kazi wenye masharti katika Somo la 8 hutumia **Grounding kwa Bing Search**. Inahitaji rasilimali tofauti ya Bing inayolipiwa, iliyounganishwa na mradi wako wa Foundry, pamoja na usambazaji wa modeli unaotumia zana hiyo. Mwombe msimamizi wa mradi aandae na kuunganisha rasilimali hiyo; watumiaji wa daftari wa kila siku wanahitaji tu ruhusa ya kutumia muunganisho uliopo wa mradi. Angalia [Kuweka mawakala wa Grounding kwa kutumia zana za Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) kwa hatua za sasa za usanidi.

Weka kigeu hiki katika `.env` ikiwa unapanga kuendesha sampuli hii:

| Kigeu | Mahali pa kukipata |
|----------|-----------------|
| `BING_CONNECTION_ID` | Katika mradi wako wa Foundry, fungua **Miunganisho**, chagua muunganisho wa Bing Search, kisha nakili kitambulisho kamili cha muunganisho wa mradi. Angalia [Mwongozo wa usanidi wa Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Utatuzi wa Matatizo

### “Uthibitishaji dhidi ya tenant umeshindwa” au hitilafu za AADSTS

Kagua saraka ya mradi, kisha endesha `az login --tenant "<tenant-id>"` na uchague tena usajili wake. Ikiwa umeweka `AZURE_TENANT_ID`, lazima ilingane. Kamilisha kidokezo chochote cha MFA au idhini kinachoonekana. Hitilafu ikiendelea, tumia msimbo mahususi wa AADSTS kuitambua; kuunda saraka mpya hakutoi ufikiaji wa mradi uliopo.

### Hitilafu ya 401 au 403 PermissionDenied

Kwa kawaida **401** humaanisha kuwa huduma haikukubali tokeni: kagua kuingia, tenant, endpoint ya mradi na hadhira ya tokeni katika [Thibitisha usanidi wako](#verify-your-setup). Hata hivyo, **403** baada ya kupata tokeni kwa mafanikio kwa kawaida humaanisha kuwa mkuu aliyetumia kuingia hana jukumu la **Mtumiaji wa Foundry** kwenye mradi huo. Kagua jukumu lililotumika, upeo na muda wa kuenezwa kwa mabadiliko kabla ya kujaribu tena. Kupiga modeli ya Azure OpenAI moja kwa moja kwa mafanikio hakuthibitishi kuwa una ufikiaji wa Foundry Agent Service.

### Terminal inafanya kazi lakini daftari halifanyi kazi

Katika VS Code, tumia **Chagua Kernel** ili uchague mazingira ya Python ambamo ulisakinisha `requirements.txt`. Ikiwa huna uhakika, kagua `import sys; print(sys.executable)` ndani ya daftari. Terminal ya ndani, kernel ya mbali na Codespace zinaweza kuwa na vipindi tofauti vya CLI. Ingia katika mazingira ambamo kernel inaendeshwa, kagua kama vigeu vya zamani vya shell vinafanya kazi badala ya `.env`, anzisha upya kernel na uendeshe tena kuanzia kisanduku cha kwanza. Akaunti ya Azure katika VS Code inaweza kutofautiana na `az account show`; daftari hizi hutumia akaunti hiyo ya mwisho kimakusudi.

Ikiwa sampuli nyingine inatumia `DefaultAzureCredential`, [mnyororo wake wa kitambulisho](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) unaweza kuchagua principal ya huduma iliyosanidiwa kwenye mazingira, utambulisho unaosimamiwa au utambulisho uliohifadhiwa wa VS Code kabla ya CLI. Kagua ni utambulisho upi ulio na jukumu la mradi. Kwa zoezi la ndani linalotumia CLI, tumia `AzureCliCredential` badala ya kutoa ruhusa kwa utambulisho usiokusudiwa.

### Dirisha la kuingia linashindwa kwenye Windows au haliwezi kufunguka kwa mbali

Kwa hitilafu ya Windows Web Account Manager (WAM) jaribu kuingia kupitia kivinjari: endesha `az config set core.enable_broker_on_windows=false`, kisha `az login --tenant "<tenant-id>"`. Rudisha chaguo kuwa `true` ili kuwezesha tena WAM. Kwa Codespaces, SSH au mazingira mengine yasiyo na kivinjari, endesha `az login --tenant "<tenant-id>" --use-device-code` **kwenye terminal ya mbali** na ufuate maelekezo yake. Angalia [Kuingia kwa Azure CLI kwa njia shirikishi](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Hitilafu za Uthibitishaji wa Cheti cha SSL kwenye macOS

Ikiwa unatumia macOS na unakumbana na hitilafu kama hii:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Hili ni tatizo linalojulikana la Python kwenye macOS ambapo vyeti vya SSL vya mfumo haviwekwi alama ya kuaminika kiotomatiki. Jaribu suluhisho zifuatazo kwa mpangilio:

**Chaguo la 1: Endesha hati ya Install Certificates ya Python (inayopendekezwa)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Chaguo la 2: Sakinisha na utumie `truststore`**

```bash
pip install truststore
```

Kisha ongeza yafuatayo mwanzoni mwa daftari au hati yako kabla ya kufanya miito yoyote ya mtandao:

```python
import truststore
truststore.inject_into_ssl()
```

## Umekwama Mahali Fulani?

Ikiwa unakumbana na matatizo yoyote unapoendesha usanidi huu, jiunge nasi kwenye <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord ya Jumuiya ya Azure AI</a> au <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">fungua suala</a>.

## Somo Linalofuata

Sasa uko tayari kuendesha msimbo wa kozi hii. Furahia kujifunza zaidi kuhusu ulimwengu wa Mawakala wa AI! 

[Utangulizi wa Mawakala wa AI na Matumizi ya Mawakala](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->