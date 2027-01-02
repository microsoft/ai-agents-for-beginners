# पाठ्यक्रम सेटअप

## परिचय

यस पाठमा यस पाठ्यक्रमका कोड नमुनाहरू कसरी चलाउने भन्ने कुरा समेटिनेछ।

## अन्य विद्यार्थीहरूसँग जोडिनुहोस् र सहायता पाउनुहोस्

आफ्नो repo क्लोन गर्नुअघि, [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) सेटअपमा सहायता पाउन, पाठ्यक्रमबारे कुनै प्रश्न सोध्न वा अन्य विद्यार्थीसँग जोडिनुहोस्।

## यो Repo क्लोन वा फोर्क गर्नुहोस्

सुरु गर्न, कृपया GitHub Repository क्लोन वा फोर्क गर्नुहोस्। यसले पाठ्यक्रम सामग्रीको तपाईंको आफ्नै संस्करण बनाउनेछ, जसलाई तपाईं चलाउन, परीक्षण गर्न र परिवर्तन गर्न सक्नुहुन्छ!

यसका लागि <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo फोर्क गर्नुहोस्</a>

अब तपाईंसँग यस पाठ्यक्रमको आफ्नै फोर्क गरिएको संस्करण यहाँ हुनुपर्छ:

![फोर्क गरिएको Repo](../../../translated_images/ne/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (कार्यशालाका लागि सिफारिस गरिएको / Codespaces)

  >पूरै repository ठूलो हुन सक्छ (~3 GB) पूरा इतिहास र सबै फाइलहरू डाउनलोड गर्दा। यदि तपाईं कार्यशालामा मात्र सहभागी हुँदै हुनुहुन्छ वा केही पाठका फोल्डरहरू मात्र चाहिन्छ भने, shallow clone (वा sparse clone) ले धेरै कम सामग्री डाउनलोड गर्छ।

#### छिटो shallow clone — न्यूनतम इतिहास, सबै फाइलहरू

तलका आदेशहरूमा `<your-username>` लाई आफ्नो fork URL ले बदल्नुहोस् (वा चाहनुहुन्छ भने upstream URL ले).

नयाँ commit इतिहास मात्र क्लोन गर्न (सानो डाउनलोड):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

विशिष्ट branch क्लोन गर्न:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### आंशिक (sparse) clone — न्यूनतम blobs र चयन गरिएका फोल्डरहरू मात्र

यसले partial clone र sparse-checkout प्रयोग गर्छ (यसका लागि Git 2.25+ चाहिन्छ; partial clone समर्थन भएको आधुनिक Git प्रयोग गर्न सिफारिस गरिन्छ):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo फोल्डरभित्र जानुहोस्:

```bash
cd ai-agents-for-beginners
```

त्यसपछि चाहिने फोल्डरहरू तोक्नुहोस् (तलको उदाहरणमा दुईवटा फोल्डर छन्):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

क्लोन गरेपछि र फाइलहरू प्रमाणित गरेपछि, यदि तपाईंलाई फाइलहरू मात्र चाहिन्छ र खाली ठाउँ बनाउन चाहनुहुन्छ भने (git इतिहासबिना), कृपया repository मेटाडेटा हटाउनुहोस् (💀अपरिवर्तनीय — तपाईंले Git का सबै कार्यक्षमता गुमाउनुहुनेछ):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces प्रयोग गर्दै (स्थानीय रूपमा ठूला डाउनलोडहरूबाट बच्न सिफारिस गरिएको)

- यस repo का लागि नयाँ Codespace सिर्जना गर्नुहोस् [GitHub UI](https://github.com/codespaces).  

- नयाँ सिर्जना गरिएको codespace को टर्मिनलमा, आवश्यक पाठका फोल्डरहरू मात्र Codespace workspace मा ल्याउन माथिका shallow/sparse clone आदेशहरूमध्ये एउटा चलाउनुहोस्।
- ऐच्छिक: Codespaces भित्र क्लोन गरेपछि थप ठाउँ खाली गर्न .git हटाउनुहोस् (माथिका हटाउने आदेशहरू हेर्नुहोस्).
- टिप्पणी: यदि तपाईं repo लाई सिधै Codespaces मा खोल्न चाहनुहुन्छ भने (थप clone नगरी), ध्यान दिनुहोस् कि Codespaces ले devcontainer वातावरण तयार पार्नेछ र तपाईंलाई चाहिनेभन्दा बढी स्रोतहरू उपलब्ध गराउन सक्छ।

#### सुझावहरू

- यदि तपाईं सम्पादन गर्न चाहनुहुन्छ भने clone URL लाई सधैँ आफ्नो fork URL ले बदल्नुहोस्/commit गर्नुहोस्।
- पछि थप इतिहास वा फाइलहरू चाहिएमा, तिनलाई fetch गर्न वा थप फोल्डरहरू समावेश गर्न sparse-checkout मिलाउन सक्नुहुन्छ।

## कोड चलाउने

यस पाठ्यक्रममा Jupyter Notebooks को एउटा शृङ्खला छ, जसलाई चलाएर AI Agents निर्माण गर्ने व्यावहारिक अनुभव लिन सक्नुहुन्छ।

Foundry notebooks ले **Microsoft Agent Framework (MAF)**. `FoundryChatClient` मा अनुरोधहरू पठाउँछ **तपाईंको Foundry project को Responses API**. agent र यसका Python tools kernel मा चल्छन्; यसलाई कल गर्दा `as_agent()` होस्ट गरिएको agent प्रकाशित हुँदैन।

तलका निर्देशनहरू लागू हुन्छन् `*-python-agent-framework.ipynb` notebooks मा। Azure OpenAI र स्थानीय मोडेलसम्बन्धी छुट्टाछुट्टै notebooks लगायत अन्य Python नमुनाहरूका आफ्नै पूर्वापेक्षाहरू छन्।

## आवश्यकताहरू

- Python 3.12+
  - **ध्यान दिनुहोस्**: यदि Python3.12 स्थापना गरिएको छैन भने, यसलाई स्थापना गर्नुहोस्। requirements.txt फाइलमा भएका सही संस्करणहरू स्थापना हुने सुनिश्चित गर्न python3.12 प्रयोग गरी आफ्नो venv सिर्जना गर्नुहोस्।
  
    >उदाहरण

    Python venv डाइरेक्टरी सिर्जना गर्नुहोस्:

    ```bash
    python -m venv venv
    ```

    त्यसपछि यसका लागि venv वातावरण सक्रिय गर्नुहोस्:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET प्रयोग गर्ने नमुना कोडहरूका लागि, स्थापना गर्नुभएको सुनिश्चित गर्नुहोस् [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) वा सोभन्दा नयाँ संस्करण। त्यसपछि, स्थापना गरिएको .NET SDK संस्करण जाँच गर्नुहोस्:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — प्रमाणीकरणका लागि आवश्यक। यहाँबाट स्थापना गर्नुहोस् [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — Microsoft Foundry र Microsoft Foundry Agent Service पहुँच गर्नका लागि।
- **Microsoft Foundry Project** — डिप्लोय गरिएको मोडेल भएको project (जस्तै, `gpt-5-mini`)। हेर्नुहोस् [चरण 1](#step-1-create-a-microsoft-foundry-project) तल।

हामीले यस `requirements.txt` repository को मूल डाइरेक्टरीमा फाइल समावेश गरेका छौँ, जसमा कोड नमुनाहरू चलाउन आवश्यक सबै Python प्याकेजहरू छन्।

repository को मूल डाइरेक्टरीमा रहेको टर्मिनलमा तलको आदेश चलाएर ती स्थापना गर्न सक्नुहुन्छ:

```bash
pip install -r requirements.txt
```

कुनै द्वन्द्व वा समस्या नहोस् भनेर Python भर्चुअल वातावरण सिर्जना गर्न सिफारिस गर्छौँ।

## VSCode सेटअप गर्नुहोस्

VSCode मा Python को सही संस्करण प्रयोग गरिरहनुभएको सुनिश्चित गर्नुहोस्।

![तस्बिर](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry र Microsoft Foundry Agent Service सेटअप गर्नुहोस्

### चरण 1: Microsoft Foundry Project सिर्जना गर्नुहोस्

Notebooks चलाउन, डिप्लोय गरिएको मोडेलसहितको Microsoft Foundry **project** चाहिन्छ। तपाईंसँग पहिल्यै एउटामा पहुँच छ भने चरण 2 मा जानुहोस्। नभए, हालको Microsoft Foundry अनुभवमा project सिर्जना गर्नुहोस्; hub आवश्यक छैन।

1. जानुहोस् [ai.azure.com](https://ai.azure.com) र आफ्नो Azure खाताबाट साइन इन गर्नुहोस्।
2. छान्नुहोस् **Create project** र project सिर्जना गर्न देखाइएका निर्देशनहरू पालना गर्नुहोस्।
3. Project भित्र, जानुहोस् **Build** → **Models**, समर्थित मोडेल छानेर डिप्लोय गर्नुहोस्।

### चरण 2: आफ्नो Project Endpoint र Model Deployment Name प्राप्त गर्नुहोस्

Microsoft Foundry पोर्टलमा रहेको आफ्नो project बाट:

- **Project Endpoint** — जानुहोस् **Overview** पृष्ठमा गएर endpoint URL प्रतिलिपि गर्नुहोस्।

![Project Connection String](../../../translated_images/ne/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — जानुहोस् **Build** → **Models**, आफूले डिप्लोय गरेको मोडेल छानेर त्यसको deployment name टिप्नुहोस्।

### चरण 3: Azure मा साइन इन गर्नुहोस् `az login`

चलाउनुहोस् `az login` टर्मिनलमा **तपाईंको Jupyter kernel चलिरहेको मेसिन वा Codespace मा**. चरण 1 को project भएको subscription छान्नुहोस्।

#### व्यक्तिगत Microsoft खाताहरू

व्यक्तिगत Microsoft खाता (जस्तै `@hotmail.com` वा `@outlook.com`) Azure free वा pay-as-you-go subscription भएको खाताले यी notebooks प्रयोग गर्न सक्छ। तपाईंलाई **होइन** कम्पनी वा विद्यालयको खाता अथवा नयाँ tenant चाहिँदैन। तपाईंको subscription पहिले नै Microsoft Entra tenant सँग सम्बन्धित छ, जसलाई प्रायः **Default Directory**. भनिन्छ। तपाईंलाई अझै पनि उपलब्ध model deployment र quota चाहिन्छ; मोडेल कल गर्दा शुल्क लाग्न सक्छ।

Azure portal मा, आफ्नो subscription भएको directory मा जानुहोस् र प्रतिलिपि गर्नुहोस् **Microsoft Entra ID → Overview → Tenant ID**. CLI मा सही subscription पहिल्यै चयन गरिएको छ भने, `az account show --query tenantId -o tsv` ले उही ID दिन्छ। तलका placeholder हरू बदल्नुहोस् (कोणीय कोष्ठकसहित):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **किन `az login`?** यी notebooks ले `AzureCliCredential` प्रयोग गर्छन्, त्यसैले तपाईंको editor मा क्यास भएको अर्को खाताको सट्टा तपाईंले छानेको CLI पहिचान प्रयोग हुन्छ। मोडेल API key आवश्यक पर्दैन। सामान्यतया तपाईंले **होइन** पास गर्नुहुन्न `--scope`: SDK ले सेवाका लागि token माग्छ। CLI ले Foundry audience का लागि फेरि साइन इन गर्न स्पष्ट रूपमा भनेमा, प्रयोग गर्नुहोस् `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`। `https://` prefix जस्ताको तस्तै राख्नुहोस्।

#### विद्यार्थीलाई project पहुँच दिनुहोस्

कुनै विद्यमान deployment मा यी notebooks चलाउन, प्रयोग गर्नुहोस् **Foundry User** (पहिले भनिने **Azure AI User**) भूमिका **Foundry project**, मा, वा यसको अभिभावक स्रोतबाट प्राप्त समकक्ष data-plane अनुमतिहरू। यो भूमिकाले project inference र agents निर्माण गर्न समर्थन गर्छ। Azure स्रोत हेर्न वा व्यवस्थापन गर्ने अनुमतिले मात्र data-plane पहुँच दिँदैन। चरण 1 मा project सिर्जना गर्ने र मोडेल डिप्लोय गर्ने कामहरू छुट्टै प्रशासनिक कार्य हुन्।

Project को **Access control (IAM)**, मा भूमिका थप्नुअघि विद्यार्थीको पहुँच जाँच्नुहोस्। आवश्यक भएमा, त्यस scope मा भूमिका तोक्ने अनुमति भएको व्यक्तिलाई सोध्नुहोस् (उदाहरणका लागि, त्यहाँको **Owner** लाई) तलको आदेश चलाउन। विद्यार्थीको **project को tenant मा रहेको user object ID**, प्रयोग गर्नुहोस्; इमेल, tenant ID वा subscription ID होइन। विद्यार्थीले साइन इन गरेपछि यो प्राप्त गर्न सक्छ `az ad signed-in-user show --query id -o tsv`। Azure को पूरा **resource ID** (मा समाप्त हुने `/accounts/<account>/projects/<project>`) प्रतिलिपि गर्नुहोस्; यो पोर्टलको properties मा हुन्छ। यो **होइन** HTTPS endpoint।

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

यो स्थिर role ID को सिफारिस यहाँ गरिएको छ [Microsoft Learn: Foundry का लागि role-based access control](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)। नयाँ assignment लागू हुन केही मिनेट लाग्न सक्छ।

### चरण 4: आफ्नो `.env` फाइल सिर्जना गर्नुहोस्

उदाहरण फाइल प्रतिलिपि गर्नुहोस्:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

खोल्नुहोस् `.env` र यी दुई मान भर्नुहोस्:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| चर | कहाँ फेला पार्ने |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry पोर्टल → तपाईंको project → **Overview** पृष्ठ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry पोर्टल → **Build** → **Models** → तपाईंले डिप्लोय गरेको मोडेलको deployment name |
| `AZURE_TENANT_ID` (ऐच्छिक) | token अनुरोधहरूलाई project को directory मा सीमित गर्न चरण 3 को tenant ID राख्नुहोस्। सक्रिय CLI directory प्रयोग गर्न खाली छोड्नुहोस्। |

अधिकांश पाठका लागि यति नै हो! Notebooks ले तपाईंको `az login` session मार्फत स्वतः प्रमाणीकरण गर्नेछन्।

### चरण 5: Python Dependencies स्थापना गर्नुहोस्

```bash
pip install -r requirements.txt
```

पहिले सिर्जना गर्नुभएको भर्चुअल वातावरणभित्र यो चलाउनुहोस्, त्यसपछि त्यो वातावरणलाई notebook को Jupyter kernel का रूपमा छान्नुहोस्।

### आफ्नो सेटअप जाँच्नुहोस्

- [ ] चलाउनुहोस् `az account show` kernel को वातावरणमा। जाँच्नुहोस् `tenantId` र subscription लाई `id` Azure portal मा Foundry project का लागि देखाइएको directory र subscription सँग मिलाउनुहोस्।
- [ ] चलाउनुहोस् `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`। Timestamp देखिएमा Entra ले Foundry token जारी गरेको बुझिन्छ; यस query ले token नै प्रिन्ट गर्दैन। यसले **होइन** project का अनुमतिहरू जाँच्दैन।
- [ ] त्यो subscription को Foundry resource र project खोल्नुहोस्। तुलना गर्नुहोस् **Overview → Project endpoint** सँग `AZURE_AI_PROJECT_ENDPOINT` तपाईंको `.env`मा, खाताको hostname र `/api/projects/<project-name>`समेत मिलाएर। त्यही project मा deployment name जाँच्नुहोस्। URL मात्रले subscription वा tenant पहिचान गर्दैन।
- [ ] पछि `az login`, `az account set` वा कुनै `.env` सम्पादन गरेपछि, Jupyter kernel पुनः सुरु गर्नुहोस् र notebook पहिलो सेलबाट चलाउनुहोस्। प्रारम्भिक जाँचले configuration र token प्राप्ति जाँच्छ; पहिलो agent सञ्चालनले सेवाको पहुँच जाँच्छ। सहायता माग्दा token वा नछोपिएको खाता विवरण साझा नगर्नुहोस्।

## ऐच्छिक सेटअप: Foundry IQ (Azure AI Search; पाठ 5 र 16)

पाठ 5 र 16 ले पूर्वनिर्धारित रूपमा **मेमोरीमा रहेको knowledge base** प्रयोग गर्छन्। पाठ 5 ले Search service सँग कहिल्यै सम्पर्क गर्दैन। पाठ 16 ले मात्र **दुवै** `AZURE_SEARCH_SERVICE_ENDPOINT` र `AZURE_SEARCH_API_KEY` सेट गरिएको अवस्थामा विद्यमान index प्रयोग गर्छ। यसले index मा query मात्र गर्छ, त्यसैले प्रयोग गर्नुहोस् **query key**, admin key होइन। हेर्नुहोस् [पाठ 16 का पूर्वापेक्षाहरू](../16-deploying-scalable-agents/README.md#prerequisites) index का field हरूका लागि।

तलका RBAC चरणहरू छुट्टै index-creation guide र तपाईंको आफ्नै code का लागि हुन्। पाठका notebooks का लागि यी चरण छोड्नुहोस्; तिनले पाठ 16 मा key बिनाको Search सक्षम गर्दैनन्।

1. **Role-based access सक्षम गर्नुहोस्** आफ्नो search service मा:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **आफूलाई आवश्यक भूमिकाहरू तोक्नुहोस्** (सिर्जना गर्न/index लोड गर्न र query गर्न):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **endpoint थप्नुहोस्** आफ्नो `.env` फाइलमा:

| चर | कहाँ फेला पार्ने |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → तपाईंको **Azure AI Search** स्रोत → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | ऐच्छिक पाठ 16 integration का लागि: Azure portal → तपाईंको search service → **Settings** → **Keys** → **Manage query keys** |

> **किन key बिनाको पहुँच?** Admin keys ले तपाईंको search service मा पूर्ण लेख्ने पहुँच दिन्छन् र यीमार्फत चुहिन सक्छन् `.env` फाइलहरू। RBAC प्रयोग गर्दा तपाईंको `az login` पहिचान प्रयोग हुन्छ — पाठ्यक्रमका notebooks ले प्रयोग गर्ने उही key बिनाको Entra ID ढाँचा (मार्फत `AzureCliCredential` / `DefaultAzureCredential`)। हेर्नुहोस् [भूमिकाहरू प्रयोग गरेर Azure AI Search मा जडान गर्नुहोस्](https://learn.microsoft.com/azure/search/search-security-rbac).

हेर्नुहोस् [Azure AI Search सेटअप गाइड](./AzureSearch.md) Python र .NET मा index सिर्जना गर्ने पूरा नमुनाहरूका लागि।

## Azure OpenAI लाई सिधै कल गर्ने Notebooks का लागि थप सेटअप

Lesson 2 को Azure OpenAI संस्करण र Lesson 6 को system-message notebook ले **Azure OpenAI** Foundry project मार्फत नगई सीधै कल गर्छन्। तिनको प्रयोग गर्ने नमुनाहरूका लागि मात्र निम्न variables सेट गर्नुहोस्; यी `*-python-agent-framework.ipynb`.

| Variable | कहाँ फेला पार्ने |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → तपाईंको **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (जस्तै, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | तपाईंले deploy गरेको model को नाम (जस्तै, `gpt-5-mini`) जसले Responses API समर्थन गर्छ |
| `AZURE_OPENAI_API_KEY` | ऐच्छिक — यदि तपाईंले `az login` / Entra ID |

> Responses API ले स्थिर `/openai/v1/` endpoint प्रयोग गर्छ, त्यसैले `api-version` आवश्यक पर्दैन। keyless Entra ID प्रमाणीकरण प्रयोग गर्न `az login` मार्फत साइन इन गर्नुहोस्।

## वैकल्पिक प्रदायक: MiniMax (OpenAI-सँग मिल्दो)

[MiniMax](https://platform.minimaxi.com/) ठूलो सन्दर्भ-क्षमताका model हरू उपलब्ध गराउँछ (२०४K token सम्म) OpenAI-सँग मिल्दो API मार्फत। Microsoft Agent Framework को `OpenAIChatClient` कुनै पनि OpenAI-सँग मिल्दो endpoint मा काम गर्ने भएकाले, तपाईं MiniMax लाई प्रयोग गर्ने पाठहरूमा सोझै प्रतिस्थापनका रूपमा प्रयोग गर्न सक्नुहुन्छ `OpenAIChatClient`.

यी variables आफ्नो `.env` file मा थप्नुहोस्:

| Variable | कहाँ फेला पार्ने |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | प्रयोग गर्नुहोस् `https://api.minimax.io/v1` (पूर्वनिर्धारित मान) |
| `MINIMAX_MODEL_ID` | प्रयोग गर्नुपर्ने model को नाम (जस्तै, `MiniMax-M3`) |

**उदाहरणका model हरू**: `MiniMax-M3` (सिफारिस गरिएको), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (छिटो जवाफहरू)। समयसँगै model का नाम र उपलब्धता परिवर्तन हुन सक्छन्, र कुनै निश्चित model प्रयोग गर्ने पहुँच तपाईंको खातामा निर्भर हुन सक्छ।

प्रयोग गर्ने code नमुनाहरूले `OpenAIChatClient` (जस्तै, Lesson 14 को होटल बुकिङ कार्यप्रवाह) सेट भएको बेला तपाईंको MiniMax configuration स्वतः पत्ता लगाएर प्रयोग `MINIMAX_API_KEY` गर्नेछन्।

## वैकल्पिक प्रदायक: Novita AI (OpenAI-सँग मिल्दो)

[Novita AI](https://novita.ai/llm-api) खुला स्रोतका र अत्याधुनिक LLM हरूका लागि OpenAI-सँग मिल्दो API उपलब्ध गराउँछ (DeepSeek, Llama, Qwen लगायत)। Microsoft Agent Framework को `OpenAIChatClient` कुनै पनि OpenAI-सँग मिल्दो endpoint मा काम गर्ने भएकाले, तपाईं Azure OpenAI वा OpenAI को सोझै प्रतिस्थापनका रूपमा Novita AI प्रयोग गर्न सक्नुहुन्छ।

यी variables आफ्नो `.env` file मा थप्नुहोस्:

| Variable | कहाँ फेला पार्ने |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | प्रयोग गर्नुहोस् `https://api.novita.ai/openai/v1` (पूर्वनिर्धारित मान) |
| `NOVITA_MODEL_ID` | प्रयोग गर्नुपर्ने model को नाम (जस्तै, `moonshotai/kimi-k3`) |

**उदाहरणका model हरू**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`। Novita AI ले अन्य धेरै खुला स्रोतका model परिवारहरू पनि होस्ट गर्छ (Llama, Qwen, GLM लगायत) — हाल उपलब्ध model र तिनका model ID को सूचीका लागि [Novita AI model library](https://novita.ai/llm-api) हेर्नुहोस्।

हालका नमुनाहरूले `NOVITA_*` variables स्वतः प्रयोग गर्दैनन्। Novita AI प्रयोग गर्न, तपाईंले चलाइरहेको नमुनामा `OpenAIChatClient` निर्माण गर्दा यी मानहरू स्पष्ट रूपमा पास गर्नुहोस्।

## वैकल्पिक प्रदायक: Foundry Local (यन्त्रमै model चलाउनुहोस्)

[Foundry Local](https://foundrylocal.ai) भाषा model डाउनलोड, व्यवस्थापन र सेवा प्रदान गर्ने हलुका runtime हो **तपाईंको आफ्नै मेसिनमा पूर्ण रूपमा** OpenAI-सँग मिल्दो API मार्फत — cloud आवश्यक पर्दैन।

Microsoft Agent Framework को `OpenAIChatClient` कुनै पनि OpenAI-सँग मिल्दो endpoint मा काम गर्ने भएकाले, Foundry Local Azure OpenAI को सोझै प्रयोग गर्न सकिने स्थानीय विकल्प हो।

**१. Foundry Local स्थापना गर्नुहोस्**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**२. कुनै model डाउनलोड गरी चलाउनुहोस्** (यसले स्थानीय सेवा पनि सुरु गर्छ):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**३. Python SDK स्थापना गर्नुहोस्** model लोड गर्न र स्थानीय endpoint सुरु गर्न प्रयोग गरिने:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**४. Microsoft Agent Framework लाई आफ्नो स्थानीय model तर्फ निर्देशित गर्नुहोस्:**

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

> **ध्यान दिनुहोस्:** Foundry Local ले OpenAI-सँग मिल्दो **Chat Completions** endpoint उपलब्ध गराउँछ। यसलाई स्थानीय विकास र अफलाइन अवस्थाहरूका लागि प्रयोग गर्नुहोस्। पूर्ण **Responses API** सुविधा-समूहका लागि (स्टेटफुल कुराकानी आदि)प्रयोग गर्न Azure OpenAI वा Microsoft Foundry project प्रयोग गर्नुहोस्।

## Lesson 8 का लागि थप सेटअप (Bing Grounding कार्यप्रवाह)

Lesson 8 को ससर्त कार्यप्रवाह नमुनाले **Bing Search मार्फत Grounding**. प्रयोग गर्छ। यसका लागि तपाईंको Foundry project मा जडान गरिएको छुट्टै सशुल्क Bing resource र उक्त tool समर्थन गर्ने model deployment आवश्यक हुन्छ। resource उपलब्ध गराई जडान गर्न project प्रशासकलाई अनुरोध गर्नुहोस्; दैनिक रूपमा notebook प्रयोग गर्नेहरूलाई भने विद्यमान project connection प्रयोग गर्ने अनुमति मात्र चाहिन्छ। हेर्नुहोस् [Bing Search tools सहितका grounding agent हरू](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) हालका सेटअप चरणहरूका लागि।

यदि तपाईं नमुना चलाउने योजना बनाउनुहुन्छ भने `.env` मा यो variable सेट गर्नुहोस्:

| Variable | कहाँ फेला पार्ने |
|----------|-----------------|
| `BING_CONNECTION_ID` | आफ्नो Foundry project मा **Connections**, खोल्नुहोस्, Bing Search connection छान्नुहोस् र यसको पूरा project connection ID प्रतिलिपि गर्नुहोस्। हेर्नुहोस् [Bing Search सेटअप मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## समस्या निवारण

### “Authentication failed against tenant” वा AADSTS त्रुटिहरू

project को directory जाँच्नुहोस्, त्यसपछि `az login --tenant "<tenant-id>"` चलाएर त्यसको subscription फेरि छान्नुहोस्। यदि तपाईंले `AZURE_TENANT_ID`सेट गर्नुभएको छ भने, यो मिल्नुपर्छ। अन्तरक्रियात्मक MFA वा सहमति अनुरोध पूरा गर्नुहोस्। त्रुटि जारी रहेमा, यसको निदान गर्न सम्बन्धित AADSTS code प्रयोग गर्नुहोस्; नयाँ directory बनाउँदा विद्यमान project मा पहुँच प्राप्त हुँदैन।

### 401 वा 403 PermissionDenied

एउटा **401** को अर्थ सामान्यतः सेवाले token स्वीकार गरेन भन्ने हुन्छ: [Verify your setup](#verify-your-setup)मा साइन-इन, tenant, project endpoint र token audience जाँच्नुहोस्। **403** token सफलतापूर्वक प्राप्त भएपछि देखिने **Foundry User** को अर्थ प्रायः साइन इन गरिएको principal सँग उक्त project मा यो भूमिका छैन भन्ने हुन्छ। फेरि प्रयास गर्नुअघि प्रभावकारी assignment, scope र लागू हुन लाग्ने समय जाँच्नुहोस्। Azure OpenAI model मा सीधा गरिएको सफल call ले Foundry Agent Service को पहुँच प्रमाणित गर्दैन।

### टर्मिनलले काम गर्छ तर notebook ले गर्दैन

VS Code मा **Select Kernel** चुनेर `requirements.txt`स्थापना गर्नुभएको Python environment चयन गर्नुहोस्। निश्चित नभए notebook मा `import sys; print(sys.executable)` जाँच्नुहोस्। स्थानीय टर्मिनल, remote kernel र Codespace मा फरक CLI session हुन सक्छन्। kernel चलिरहेको ठाउँमा साइन इन गर्नुहोस्, पुराना shell variable ले `.env`लाई अधिलेखन गरिरहेका छन् कि जाँच्नुहोस्, kernel पुनः सुरु गर्नुहोस् र पहिलो cell देखि फेरि चलाउनुहोस्। VS Code को Azure खाता `az account show`भन्दा फरक हुन सक्छ; यी notebook ले जानाजानी पछिल्लो खाता प्रयोग गर्छन्।

यदि अर्को नमुनाले `DefaultAzureCredential`, [को credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) प्रयोग गर्छ भने, त्यसले CLI भन्दा पहिले environment मा सेट गरिएको service principal, managed identity वा VS Code को क्यास गरिएको पहिचान चयन गर्न सक्छ। project भूमिका भएको पहिचान जाँच्नुहोस्। स्थानीय CLI-आधारित अभ्यासका लागि, अनपेक्षित पहिचानलाई अनुमति दिनुको सट्टा `AzureCliCredential` प्रयोग गर्नुहोस्।

### Windows मा साइन-इन विन्डो असफल हुन्छ वा टाढाबाट खोल्न सकिँदैन

Windows Web Account Manager (WAM) त्रुटि आएमा, browser बाट साइन-इन गर्ने प्रयास गर्नुहोस्: `az config set core.enable_broker_on_windows=false`चलाउनुहोस्, त्यसपछि `az login --tenant "<tenant-id>"`। WAM पुनः सक्रिय गर्न विकल्पलाई `true` मा फर्काउनुहोस्। Codespaces, SSH वा browser नभएको अन्य वातावरणका लागि `az login --tenant "<tenant-id>" --use-device-code` **remote terminal मा** चलाउनुहोस् र यसका निर्देशन पालना गर्नुहोस्। हेर्नुहोस् [अन्तरक्रियात्मक Azure CLI साइन-इन](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS मा SSL प्रमाणपत्र प्रमाणीकरण त्रुटिहरू

यदि तपाईं macOS प्रयोग गर्दै हुनुहुन्छ र यस्तो त्रुटि देखापर्छ भने:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

यो macOS मा Python सँग सम्बन्धित ज्ञात समस्या हो, जहाँ प्रणालीका SSL प्रमाणपत्रहरू स्वतः विश्वसनीय मानिँदैनन्। निम्न समाधानहरू क्रमैसँग प्रयास गर्नुहोस्:

**विकल्प १: Python को Install Certificates script चलाउनुहोस् (सिफारिस गरिएको)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**विकल्प २: स्थापना गरेर प्रयोग गर्नुहोस् `truststore`**

```bash
pip install truststore
```

त्यसपछि कुनै पनि network call गर्नुअघि आफ्नो notebook वा script को सुरुमा निम्न कुरा थप्नुहोस्:

```python
import truststore
truststore.inject_into_ssl()
```

## कुनै ठाउँमा अड्किनुभयो?

यो सेटअप चलाउँदा कुनै समस्या आएमा, हाम्रो <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> मा आउनुहोस् वा <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">issue सिर्जना गर्नुहोस्</a>.

## अर्को पाठ

अब तपाईं यो पाठ्यक्रमका code चलाउन तयार हुनुहुन्छ। AI Agent को संसारबारे अझ धेरै सिक्दै रमाइलो गर्नुहोस्! 

[AI Agent र Agent प्रयोगका अवस्थाहरूको परिचय](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->