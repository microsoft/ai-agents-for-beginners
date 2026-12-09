# पाठ्यक्रमको तयारी

## परिचय

यस पाठमा यस पाठ्यक्रमका कोड नमूनाहरू कसरी चलाउने भन्ने सिकाइनेछ।

## अन्य शिक्षार्थीहरूसँग जोडिनुहोस् र मद्दत लिनुहोस्

आफ्नो repo क्लोन गर्न सुरु गर्नुअघि, [AI Agents For Beginners Discord च्यानलमा](https://aka.ms/ai-agents/discord) जोडिनुहोस्, जहाँ सेटअपसम्बन्धी मद्दत लिन, पाठ्यक्रमबारे प्रश्न सोध्न वा अन्य शिक्षार्थीहरूसँग जोडिन सक्नुहुन्छ।

## यो Repo क्लोन वा फोर्क गर्नुहोस्

सुरु गर्न, कृपया GitHub Repository क्लोन वा फोर्क गर्नुहोस्। यसले पाठ्यक्रम सामग्रीको आफ्नै प्रतिलिपि बनाउँछ, जसमा तपाईं कोड चलाउन, परीक्षण गर्न र परिमार्जन गर्न सक्नुहुन्छ!

यो काम तलको लिङ्कमा क्लिक गरेर गर्न सकिन्छ: <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo फोर्क गर्नुहोस्</a>

अब तलको लिङ्कमा यस पाठ्यक्रमको तपाईंको आफ्नै फोर्क गरिएको प्रतिलिपि हुनुपर्छ:

![फोर्क गरिएको Repo](../../../translated_images/ne/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (कार्यशालाका लागि सिफारिस गरिएको / Codespaces)

  >पूरा इतिहास र सबै फाइल डाउनलोड गर्दा पूरा repository ठूलो हुन सक्छ (~३ GB) । यदि तपाईं कार्यशालामा मात्र सहभागी हुँदै हुनुहुन्छ वा केही पाठका फोल्डर मात्र चाहिन्छ भने, shallow clone (वा sparse clone) ले निकै कम डाउनलोड गर्छ।

#### छिटो shallow clone — न्यूनतम इतिहास, सबै फाइल

तलका कमाण्डहरूमा `<your-username>` लाई आफ्नो fork URL ले बदल्नुहोस् (वा चाहेमा upstream URL प्रयोग गर्नुहोस्).

पछिल्लो commit इतिहास मात्र क्लोन गर्न (सानो डाउनलोड):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

कुनै निश्चित branch क्लोन गर्न:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — न्यूनतम blobs र छानिएका फोल्डर मात्र

यसले partial clone र sparse-checkout प्रयोग गर्छ (Git 2.25+ आवश्यक छ र partial clone समर्थन गर्ने आधुनिक Git सिफारिस गरिन्छ):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo फोल्डरमा प्रवेश गर्नुहोस्:

```bash
cd ai-agents-for-beginners
```

त्यसपछि आफूलाई चाहिने फोल्डरहरू निर्दिष्ट गर्नुहोस् (तलको उदाहरणमा दुई फोल्डर देखाइएको छ):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

क्लोन गरेर फाइलहरू प्रमाणित गरेपछि, यदि फाइल मात्र चाहिन्छ र ठाउँ खाली गर्न चाहनुहुन्छ भने (git इतिहास रहने छैन), कृपया repository को metadata हटाउनुहोस् (💀फिर्ता गर्न नसकिने — तपाईंले Git का सबै कार्यक्षमता गुमाउनुहुनेछ):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces प्रयोग गर्ने (स्थानीय रूपमा ठूलो डाउनलोडबाट बच्न सिफारिस गरिएको)

- यस repo का लागि नयाँ Codespace सिर्जना गर्न [GitHub UI प्रयोग गर्नुहोस्](https://github.com/codespaces).  

- नयाँ बनाइएको codespace को टर्मिनलमा, माथिका shallow/sparse clone कमाण्डहरूमध्ये एउटा चलाएर आवश्यक पाठका फोल्डर मात्र Codespace workspace मा ल्याउनुहोस्।
- वैकल्पिक: Codespaces भित्र क्लोन गरेपछि थप ठाउँ खाली गर्न .git हटाउनुहोस् (माथिका हटाउने कमाण्डहरू हेर्नुहोस्).
- नोट: यदि तपाईं repo सिधै Codespaces मा खोल्न चाहनुहुन्छ भने (थप क्लोन नगरी), Codespaces ले devcontainer वातावरण बनाउनेछ र तपाईंलाई चाहिनेभन्दा बढी स्रोत उपलब्ध गराउन सक्छ भन्ने ध्यान दिनुहोस्।

#### सुझावहरू

- यदि तपाईं सम्पादन गर्न/commit गर्न चाहनुहुन्छ भने सधैं clone URL लाई आफ्नो fork ले बदल्नुहोस्।
- पछि थप इतिहास वा फाइलहरू चाहिएको खण्डमा, ती fetch गर्न वा थप फोल्डर समावेश गर्न sparse-checkout समायोजन गर्न सक्नुहुन्छ।

## कोड चलाउने

यस पाठ्यक्रममा AI Agents बनाउन व्यावहारिक अनुभव लिन चलाउन सकिने Jupyter Notebooks को शृङ्खला छ।

Foundry notebooks ले प्रयोग गर्छन्: **Microsoft Agent Framework (MAF)**. `FoundryChatClient` ले अनुरोध पठाउँछ **तपाईंको Foundry परियोजनाको Responses API मा**. एजेन्ट र त्यसका Python tools kernel मा चल्छन्; `as_agent()` कल गर्दा hosted agent प्रकाशित हुँदैन।

तलका निर्देशनहरू यी `*-python-agent-framework.ipynb` notebooks मा लागू हुन्छन्। छुट्टै Azure OpenAI र local-model notebooks सहित अन्य Python नमूनाका आफ्नै पूर्वआवश्यकताहरू छन्।

## आवश्यकताहरू

- Python 3.12+
  - **नोट**: यदि Python3.12 इन्स्टल गरिएको छैन भने, इन्स्टल गर्नुहोस्। त्यसपछि requirements.txt फाइलबाट सही संस्करणहरू इन्स्टल भएको सुनिश्चित गर्न python3.12 प्रयोग गरेर आफ्नो venv बनाउनुहोस्।
  
    >उदाहरण

    Python venv डाइरेक्टरी बनाउनुहोस्:

    ```bash
    python -m venv venv
    ```

    त्यसपछि निम्नका लागि venv वातावरण सक्रिय गर्नुहोस्:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET प्रयोग गर्ने नमूना कोडहरूका लागि, [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) वा पछिल्लो संस्करण इन्स्टल गर्नुहोस्। त्यसपछि इन्स्टल गरिएको .NET SDK संस्करण जाँच गर्नुहोस्:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — प्रमाणीकरणका लागि आवश्यक। यहाँबाट इन्स्टल गर्नुहोस्: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — Microsoft Foundry र Microsoft Foundry Agent Service मा पहुँचका लागि।
- **Microsoft Foundry Project** — डिप्लोय गरिएको मोडेल भएको परियोजना (उदाहरणका लागि, `gpt-5-mini`)। तलको [चरण १](#step-1-create-a-microsoft-foundry-project) हेर्नुहोस्।

हामीले यस repository को root मा `requirements.txt` फाइल समावेश गरेका छौँ, जसमा कोड नमूनाहरू चलाउन आवश्यक सबै Python प्याकेजहरू छन्।

repository को root मा रहेको टर्मिनलमा निम्न कमाण्ड चलाएर ती इन्स्टल गर्न सक्नुहुन्छ:

```bash
pip install -r requirements.txt
```

द्वन्द्व र समस्याहरूबाट बच्न Python virtual environment बनाउन सिफारिस गर्छौँ।

## VSCode सेटअप गर्नुहोस्

VSCode मा Python को सही संस्करण प्रयोग गरिरहनुभएको सुनिश्चित गर्नुहोस्।

![तस्बिर](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry र Microsoft Foundry Agent Service सेटअप गर्नुहोस्

### चरण १: Microsoft Foundry Project बनाउनुहोस्

notebooks चलाउन डिप्लोय गरिएको मोडेल भएको Microsoft Foundry **परियोजना** चाहिन्छ। पहिले नै एउटामा पहुँच छ भने चरण २ मा जानुहोस्। अन्यथा, हालको Microsoft Foundry अनुभवमा परियोजना बनाउनुहोस्; hub आवश्यक पर्दैन।

1. यहाँ जानुहोस्: [ai.azure.com](https://ai.azure.com) र आफ्नो Azure खाताबाट साइन इन गर्नुहोस्।
2. छान्नुहोस्: **Create project** र आफ्नो परियोजना बनाउन निर्देशनहरू पालना गर्नुहोस्।
3. परियोजनामा यहाँ जानुहोस्: **Build** → **Models**, समर्थित मोडेल छान्नुहोस् र डिप्लोय गर्नुहोस्।

### चरण २: आफ्नो Project Endpoint र Model Deployment Name प्राप्त गर्नुहोस्

Microsoft Foundry पोर्टलमा आफ्नो परियोजनाबाट:

- **Project Endpoint** — यस पृष्ठमा जानुहोस्: **Overview** र endpoint URL प्रतिलिपि गर्नुहोस्।

![Project Connection String](../../../translated_images/ne/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — यहाँ जानुहोस्: **Build** → **Models**, आफ्नो डिप्लोय गरिएको मोडेल छान्नुहोस् र त्यसको deployment name टिप्नुहोस्।

### चरण ३: Azure मा यसबाट साइन इन गर्नुहोस्: `az login`

चलाउनुहोस्: `az login` टर्मिनलमा, **तपाईंको Jupyter kernel चलाउने मेसिन वा Codespace मा**. चरण १ को परियोजना भएको subscription छान्नुहोस्।

#### व्यक्तिगत Microsoft खाताहरू

व्यक्तिगत Microsoft खाता (जस्तै, `@hotmail.com` वा `@outlook.com`) सँग Azure free वा pay-as-you-go subscription भए यी notebooks प्रयोग गर्न सकिन्छ। तपाईंलाई कार्यस्थल वा विद्यालयको खाता वा नयाँ tenant **आवश्यक पर्दैन** । तपाईंको subscription पहिले नै Microsoft Entra tenant सँग सम्बन्धित हुन्छ, जसलाई प्रायः भनिन्छ: **Default Directory**. तपाईंलाई अझै उपलब्ध model deployment र quota चाहिन्छ; model calls मा शुल्क लाग्न सक्छ।

Azure पोर्टलमा आफ्नो subscription भएको directory मा स्विच गर्नुहोस् र यो प्रतिलिपि गर्नुहोस्: **Microsoft Entra ID → Overview → Tenant ID**. यदि CLI मा सही subscription पहिले नै छानिएको छ भने, `az account show --query tenantId -o tsv` ले उही ID दिन्छ। तलका placeholders बदल्नुहोस् (angle brackets सहित):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **किन `az login`?** यी notebooks ले प्रयोग गर्छन्: `AzureCliCredential` त्यसैले तिनले तपाईंको editor मा क्यास भएको अर्को खाता नभई तपाईंले छानेको CLI identity प्रयोग गर्छन्। model API key आवश्यक पर्दैन। सामान्यतया तपाईंले **पर्दैन** पास गर्न `--scope`: SDK ले सेवाका लागि token अनुरोध गर्छ। यदि CLI ले Foundry audience का लागि फेरि साइन इन गर्न स्पष्ट रूपमा अनुरोध गर्छ भने, यो प्रयोग गर्नुहोस्: `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`। कायम राख्नुहोस्: `https://` prefix।

#### शिक्षार्थीलाई परियोजनामा पहुँच दिनुहोस्

यी notebooks विद्यमान deployment सँग चलाउन, प्रयोग गर्नुहोस्: **Foundry User** (पहिले **Azure AI User**) यसमा: **Foundry project**, वा त्यसको parent resource बाट प्राप्त समकक्ष data-plane अनुमतिहरू। यस भूमिकाले project inference र एजेन्ट निर्माणलाई समर्थन गर्छ। Azure resource हेर्ने वा व्यवस्थापन गर्ने अनुमतिले मात्र data-plane पहुँच दिँदैन। चरण १ मा परियोजना बनाउने र मोडेल डिप्लोय गर्ने काम छुट्टै प्रशासनिक कार्य हुन्।

परियोजनाको **Access control (IAM)**, मा भूमिका थप्नुअघि शिक्षार्थीको पहुँच जाँच गर्नुहोस्। आवश्यक परे त्यस scope मा भूमिका तोक्ने अनुमति भएको व्यक्तिलाई (उदाहरणका लागि, त्यहाँको **Owner** लाई) निम्न कमाण्ड चलाउन भन्नुहोस्। शिक्षार्थीको यो प्रयोग गर्नुहोस्: **परियोजनाको tenant मा रहेको user object ID**, उनीहरूको इमेल, tenant ID वा subscription ID होइन। शिक्षार्थीले साइन इन गरेपछि यसबाट प्राप्त गर्न सक्छन्: `az ad signed-in-user show --query id -o tsv`। परियोजनाको पूरा Azure **resource ID** (जसको अन्त्य यसमा हुन्छ: `/accounts/<account>/projects/<project>`) पोर्टलका properties बाट प्रतिलिपि गर्नुहोस्; यो **होइन** HTTPS endpoint।

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

यो स्थिर role ID यहाँ सिफारिस गरिएको छ: [Microsoft Learn: Foundry का लागि role-based access control](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)। नयाँ assignment लागू हुन केही मिनेट पर्खनुहोस्।

### चरण ४: आफ्नो `.env` फाइल बनाउनुहोस्

उदाहरण फाइल प्रतिलिपि गर्नुहोस्:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

खोल्नुहोस्: `.env` र यी दुई मान भर्नुहोस्:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | कहाँ भेटिन्छ |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry पोर्टल → तपाईंको परियोजना → **Overview** पृष्ठ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry पोर्टल → **Build** → **Models** → तपाईंको डिप्लोय गरिएको मोडेलको deployment name |
| `AZURE_TENANT_ID` (वैकल्पिक) | token अनुरोधहरूलाई परियोजनाको directory मा सीमित गर्न चरण ३ को tenant ID सेट गर्नुहोस्। सक्रिय CLI directory प्रयोग गर्न सेट नगरी छोड्नुहोस्। |

अधिकांश पाठका लागि यति नै हो! notebooks ले तपाईंको `az login` सत्रमार्फत स्वतः प्रमाणीकरण गर्नेछन्।

### चरण ५: Python Dependencies इन्स्टल गर्नुहोस्

```bash
pip install -r requirements.txt
```

यो पहिले बनाएको virtual environment भित्र चलाउनुहोस्, त्यसपछि त्यही वातावरणलाई notebook को Jupyter kernel का रूपमा छान्नुहोस्।

### आफ्नो सेटअप प्रमाणित गर्नुहोस्

- [ ] चलाउनुहोस्: `az account show` kernel को वातावरणमा। जाँच गर्नुहोस्: `tenantId` र subscription `id` लाई Azure पोर्टलमा Foundry project का लागि देखाइएका directory र subscription सँग।
- [ ] चलाउनुहोस्: `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`। timestamp देखिनुको अर्थ Entra ले Foundry token जारी गरेको हो; यो query ले token आफैं प्रिन्ट गर्दैन। यसले परियोजनाका अनुमतिहरू परीक्षण **गर्दैन** ।
- [ ] त्यो subscription को Foundry resource र project खोल्नुहोस्। यसको **Overview → Project endpoint** लाई तुलना गर्नुहोस् `AZURE_AI_PROJECT_ENDPOINT` यसमा भएको मानसँग: `.env`, खाता hostname र `/api/projects/<project-name>`सहित। त्यही परियोजनामा deployment name जाँच गर्नुहोस्। URL ले मात्र subscription वा tenant पहिचान गर्दैन।
- [ ] यसपछि: `az login`, `az account set` वा `.env` सम्पादन गरेपछि Jupyter kernel पुनः सुरु गर्नुहोस्, त्यसपछि notebook पहिलो cell बाट चलाउनुहोस्। preflight ले configuration र token प्राप्ति जाँच गर्छ; पहिलो agent run ले सेवाको पहुँच जाँच गर्छ। मद्दत माग्दा tokens वा नलुकाइएका खाता विवरण साझा नगर्नुहोस्।

## वैकल्पिक सेटअप: Foundry IQ (Azure AI Search; पाठ ५ र १६)

पाठ ५ र १६ ले पूर्वनिर्धारित रूपमा **in-memory knowledge base** प्रयोग गर्छन्। पाठ ५ ले Search सेवामा कहिल्यै सम्पर्क गर्दैन। पाठ १६ ले विद्यमान index मा तब मात्र स्विच गर्छ जब **दुवै** `AZURE_SEARCH_SERVICE_ENDPOINT` र `AZURE_SEARCH_API_KEY` सेट गरिएका हुन्छन्। यसले index मा query मात्र गर्ने भएकाले **query key**, प्रयोग गर्नुहोस्, admin key होइन। index fields का लागि हेर्नुहोस्: [पाठ १६ का पूर्वआवश्यकताहरू](../16-deploying-scalable-agents/README.md#prerequisites) ।

तलका RBAC चरणहरू छुट्टै index-creation guide र तपाईंको आफ्नै कोडमा लागू हुन्छन्। पाठका notebooks का लागि ती छोड्नुहोस्; तिनले पाठ १६ मा keyless Search सक्षम गर्दैनन्।

1. **role-based access सक्षम गर्नुहोस्** आफ्नो search service मा:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **आफूलाई आवश्यक भूमिकाहरू तोक्नुहोस्** (index बनाउने/लोड गर्ने र query गर्ने):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **endpoint थप्नुहोस्** आफ्नो `.env` फाइलमा:

| Variable | कहाँ भेटिन्छ |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure पोर्टल → तपाईंको **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | वैकल्पिक पाठ १६ integration का लागि: Azure पोर्टल → तपाईंको search service → **Settings** → **Keys** → **Manage query keys** |

> **keyless किन?** Admin keys ले तपाईंको search service मा पूर्ण लेखन पहुँच दिन्छन् र यीमार्फत चुहिन सक्छन्: `.env` फाइलहरू। RBAC मा यसको सट्टा तपाईंको `az login` identity प्रयोग हुन्छ — पाठ्यक्रमका notebooks ले प्रयोग गर्ने उही keyless Entra ID ढाँचा (यसबाट: `AzureCliCredential` / `DefaultAzureCredential`)। हेर्नुहोस्: [भूमिकाहरू प्रयोग गरेर Azure AI Search मा जडान गर्नुहोस्](https://learn.microsoft.com/azure/search/search-security-rbac).

हेर्नुहोस्: [Azure AI Search सेटअप गाइड](./AzureSearch.md) Python र .NET मा पूरा index-creation नमूनाहरूका लागि।

## Azure OpenAI सिधै कल गर्ने Notebooks का लागि थप सेटअप

पाठ २ को Azure OpenAI भेरियन्ट र पाठ ६ को system-message नोटबुकले **Azure OpenAI** Foundry project मार्फत नभई सिधै प्रयोग गर्छन्। प्रयोग हुने नमुनाका लागि मात्र निम्न भेरिएबलहरू सेट गर्नुहोस्; यी आवश्यक पर्दैनन् `*-python-agent-framework.ipynb`.

| भेरिएबल | कहाँबाट प्राप्त गर्ने |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → तपाईंको **Azure OpenAI** स्रोत → **Keys and Endpoint** → Endpoint (जस्तै `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | तपाईंले डिप्लोय गरेको मोडेलको नाम (जस्तै `gpt-5-mini`) जसले Responses API लाई समर्थन गर्छ |
| `AZURE_OPENAI_API_KEY` | वैकल्पिक — यदि तपाईंले आधारित प्रमाणीकरणको सट्टा key-आधारित प्रमाणीकरण प्रयोग गर्नुहुन्छ भने मात्र `az login` / Entra ID |

> Responses API ले स्थिर `/openai/v1/` endpoint प्रयोग गर्ने भएकाले `api-version` आवश्यक पर्दैन। साइन इन गर्नुहोस् `az login` keyless Entra ID प्रमाणीकरण प्रयोग गर्न।

## वैकल्पिक प्रदायक: MiniMax (OpenAI-सँग मिल्दो)

[MiniMax](https://platform.minimaxi.com/) ठूलो सन्दर्भ क्षमता भएका मोडेलहरू उपलब्ध गराउँछ (अधिकतम 204K टोकनसम्म) OpenAI-सँग मिल्दो API मार्फत। Microsoft Agent Framework को `OpenAIChatClient` कुनै पनि OpenAI-सँग मिल्दो endpoint सँग काम गर्ने भएकाले, प्रयोग हुने पाठहरूका लागि MiniMax लाई सोझै प्रतिस्थापन गर्न सकिने विकल्पका रूपमा प्रयोग गर्न सक्नुहुन्छ `OpenAIChatClient`.

यी भेरिएबलहरू आफ्नो `.env` फाइलमा थप्नुहोस्:

| भेरिएबल | कहाँबाट प्राप्त गर्ने |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | प्रयोग गर्नुहोस् `https://api.minimax.io/v1` (पूर्वनिर्धारित मान) |
| `MINIMAX_MODEL_ID` | प्रयोग गर्नुपर्ने मोडेलको नाम (जस्तै, `MiniMax-M3`) |

**उदाहरणका मोडेलहरू**: `MiniMax-M3` (सिफारिस गरिएको), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (छिटो प्रतिक्रिया)। समयसँगै मोडेलका नाम र उपलब्धता परिवर्तन हुन सक्छन्, र कुनै मोडेलमा पहुँच तपाईंको खातामा निर्भर हुन सक्छ।

प्रयोग गर्ने कोड नमुनाहरू `OpenAIChatClient` (जस्तै, पाठ १४ को होटल बुकिङ कार्यप्रवाह) तपाईंको MiniMax कन्फिगरेसन स्वतः पहिचान गरी प्रयोग गर्नेछन्, जब `MINIMAX_API_KEY` सेट गरिएको हुन्छ।

## वैकल्पिक प्रदायक: Novita AI (OpenAI-सँग मिल्दो)

[Novita AI](https://novita.ai/llm-api) खुला-स्रोत र अत्याधुनिक LLM हरूका लागि OpenAI-सँग मिल्दो API उपलब्ध गराउँछ (DeepSeek, Llama, Qwen र अन्य)। Microsoft Agent Framework को `OpenAIChatClient` कुनै पनि OpenAI-सँग मिल्दो endpoint सँग काम गर्ने भएकाले, Azure OpenAI वा OpenAI को सोझै प्रतिस्थापन गर्न सकिने विकल्पका रूपमा Novita AI प्रयोग गर्न सक्नुहुन्छ।

यी भेरिएबलहरू आफ्नो `.env` फाइलमा थप्नुहोस्:

| भेरिएबल | कहाँबाट प्राप्त गर्ने |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | प्रयोग गर्नुहोस् `https://api.novita.ai/openai/v1` (पूर्वनिर्धारित मान) |
| `NOVITA_MODEL_ID` | प्रयोग गर्नुपर्ने मोडेलको नाम (जस्तै, `moonshotai/kimi-k3`) |

**उदाहरणका मोडेलहरू**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`। Novita AI ले अन्य धेरै खुला-स्रोत मोडेल परिवारहरू पनि होस्ट गर्छ (Llama, Qwen, GLM र अन्य) — हाल उपलब्ध मोडेलहरू र तिनका मोडेल ID हरूको सूचीका लागि [Novita AI मोडेल पुस्तकालय](https://novita.ai/llm-api) हेर्नुहोस्।

हालका नमुनाहरूले स्वतः प्रयोग गर्दैनन् `NOVITA_*` भेरिएबलहरू। Novita AI प्रयोग गर्न, चलाइरहेको नमुनामा `OpenAIChatClient` निर्माण गर्दा यी मानहरू स्पष्ट रूपमा पास गर्नुहोस्।

## वैकल्पिक प्रदायक: Foundry Local (यन्त्रमै मोडेलहरू चलाउनुहोस्)

[Foundry Local](https://foundrylocal.ai) भाषा मोडेलहरू डाउनलोड, व्यवस्थापन र सेवा गर्ने हलुका रनटाइम हो **पूर्ण रूपमा आफ्नै मेसिनमा** OpenAI-सँग मिल्दो API मार्फत — क्लाउड आवश्यक पर्दैन।

Microsoft Agent Framework को `OpenAIChatClient` कुनै पनि OpenAI-सँग मिल्दो endpoint सँग काम गर्ने भएकाले, Azure OpenAI को स्थानीय विकल्पका रूपमा Foundry Local लाई सोझै प्रयोग गर्न सक्नुहुन्छ।

**१. Foundry Local इन्स्टल गर्नुहोस्**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**२. मोडेल डाउनलोड गरी चलाउनुहोस्** (यसले स्थानीय सेवा पनि सुरु गर्छ):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**३. Python SDK इन्स्टल गर्नुहोस्** मोडेल लोड गर्न र स्थानीय endpoint सुरु गर्न प्रयोग हुने:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**४. Microsoft Agent Framework लाई आफ्नो स्थानीय मोडेलतर्फ निर्देशित गर्नुहोस्:**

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

> **ध्यान दिनुहोस्:** Foundry Local ले OpenAI-सँग मिल्दो **Chat Completions** endpoint उपलब्ध गराउँछ। यसलाई स्थानीय विकास र अफलाइन अवस्थाहरूमा प्रयोग गर्नुहोस्। पूर्ण **Responses API** सुविधाहरूका लागि (स्टेटफुल कुराकानी आदि)Azure OpenAI वा Microsoft Foundry project प्रयोग गर्नुहोस्।

## पाठ ८ का लागि थप सेटअप (Bing Grounding कार्यप्रवाह)

पाठ ८ को ससर्त कार्यप्रवाह नमुनाले प्रयोग गर्छ **Bing Search मार्फत Grounding**. यसका लागि Foundry project सँग जोडिएको छुट्टै सशुल्क Bing स्रोत, साथै त्यो टुललाई समर्थन गर्ने मोडेल डिप्लोयमेन्ट आवश्यक हुन्छ। स्रोत उपलब्ध गराई जोड्न project प्रशासकलाई अनुरोध गर्नुहोस्; दैनिक रूपमा नोटबुक प्रयोग गर्नेहरूलाई भने विद्यमान project जडान प्रयोग गर्ने अनुमति मात्र चाहिन्छ। हेर्नुहोस् [Bing Search टुलहरूसँग grounding एजेन्टहरू](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) हालका सेटअप चरणहरूका लागि।

यो भेरिएबल सेट गर्नुहोस् `.env` यदि नमुना चलाउने योजना छ भने:

| भेरिएबल | कहाँबाट प्राप्त गर्ने |
|----------|-----------------|
| `BING_CONNECTION_ID` | आफ्नो Foundry project मा, खोल्नुहोस् **Connections**, Bing Search जडान चयन गर्नुहोस् र त्यसको पूरा project connection ID प्रतिलिपि गर्नुहोस्। हेर्नुहोस् [Bing Search सेटअप मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## समस्या निवारण

### “टेनन्टविरुद्ध प्रमाणीकरण असफल भयो” वा AADSTS त्रुटिहरू

Project को directory जाँच्नुहोस्, त्यसपछि चलाउनुहोस् `az login --tenant "<tenant-id>"` र त्यसको subscription फेरि चयन गर्नुहोस्। यदि तपाईंले सेट गर्नुभएको छ भने `AZURE_TENANT_ID`, यो मिल्नुपर्छ। देखापर्ने MFA वा सहमति प्रम्प्ट पूरा गर्नुहोस्। त्रुटि जारी रहेमा, निदान गर्न निर्दिष्ट AADSTS कोड प्रयोग गर्नुहोस्; नयाँ directory सिर्जना गर्दा विद्यमान project मा पहुँच प्राप्त हुँदैन।

### 401 वा 403 PermissionDenied

एउटा **401** ले सामान्यतया सेवाले टोकन स्वीकार नगरेको जनाउँछ: [आफ्नो सेटअप जाँच्नुहोस्](#verify-your-setup)मा साइन-इन, टेनन्ट, project endpoint र टोकन audience जाँच्नुहोस्। एउटा **403** टोकन सफलतापूर्वक प्राप्त भएपछि देखिने त्रुटिले सामान्यतया साइन-इन भएको principal सँग **Foundry User** भूमिका त्यस project मा नभएको जनाउँछ। फेरि प्रयास गर्नुअघि प्रभावकारी assignment, scope र लागू हुन लाग्ने समय जाँच्नुहोस्। Azure OpenAI मोडेलमा सिधै गरिएको सफल कलले Foundry Agent Service मा पहुँच भएको प्रमाणित गर्दैन।

### टर्मिनल चल्छ, तर नोटबुक चल्दैन

VS Code मा, प्रयोग गर्नुहोस् **Select Kernel** तपाईंले इन्स्टल गरेको Python वातावरण रोज्न `requirements.txt`। निश्चित नभए नोटबुकमा `import sys; print(sys.executable)` जाँच्नुहोस्। स्थानीय टर्मिनल, रिमोट कर्नेल र Codespace का CLI सत्रहरू फरक हुन सक्छन्। कर्नेल चलिरहेको ठाउँमा साइन इन गर्नुहोस्, पुराना shell भेरिएबलहरूले `.env`लाई प्रतिस्थापन गरिरहेका छन् कि जाँच्नुहोस्, कर्नेल पुनः सुरु गर्नुहोस् र पहिलो सेलबाट फेरि चलाउनुहोस्। VS Code को Azure खाता `az account show`भन्दा फरक हुन सक्छ; यी नोटबुकहरूले जानाजानी पछिल्लो प्रयोग गर्छन्।

यदि अर्को नमुनाले `DefaultAzureCredential`, [को credential chain प्रयोग गर्छ भने](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) यसले CLI भन्दा पहिले वातावरणमा कन्फिगर गरिएको service principal, managed identity वा क्यास गरिएको VS Code identity चयन गर्न सक्छ। कुन identity सँग project भूमिका छ जाँच्नुहोस्। स्थानीय CLI-आधारित अभ्यासका लागि, अनपेक्षित identity लाई अनुमति दिनुको सट्टा `AzureCliCredential` प्रयोग गर्नुहोस्।

### Windows मा साइन-इन विन्डो असफल हुन्छ वा रिमोट रूपमा खुल्दैन

Windows Web Account Manager (WAM) त्रुटि आएमा, ब्राउजरबाट साइन-इन गर्ने प्रयास गर्नुहोस्: चलाउनुहोस् `az config set core.enable_broker_on_windows=false`, त्यसपछि `az login --tenant "<tenant-id>"`। WAM पुनःस्थापित गर्न विकल्पलाई फेरि `true` मा सेट गर्नुहोस्। Codespaces, SSH वा ब्राउजर नभएको अर्को वातावरणका लागि, रिमोट टर्मिनलमा `az login --tenant "<tenant-id>" --use-device-code` **चलाउनुहोस्** र यसका निर्देशनहरू पालना गर्नुहोस्। हेर्नुहोस् [अन्तर्क्रियात्मक Azure CLI साइन-इन](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS मा SSL प्रमाणपत्र प्रमाणीकरण त्रुटिहरू

यदि तपाईं macOS प्रयोग गर्दै हुनुहुन्छ र यस्तो त्रुटि देख्नुभयो भने:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

यो macOS मा Python सँग देखिने ज्ञात समस्या हो, जहाँ प्रणालीका SSL प्रमाणपत्रहरूलाई स्वतः विश्वासयोग्य मानिँदैन। निम्न समाधानहरू क्रमअनुसार प्रयास गर्नुहोस्:

**विकल्प १: Python को Install Certificates स्क्रिप्ट चलाउनुहोस् (सिफारिस गरिएको)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**विकल्प २: इन्स्टल गरी प्रयोग गर्नुहोस् `truststore`**

```bash
pip install truststore
```

त्यसपछि कुनै पनि नेटवर्क कल गर्नुअघि आफ्नो नोटबुक वा स्क्रिप्टको सुरुमा निम्न कुरा थप्नुहोस्:

```python
import truststore
truststore.inject_into_ssl()
```

## कुनै ठाउँमा अड्किनुभयो?

यो सेटअप चलाउँदा कुनै समस्या आएमा, हाम्रो <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> मा आउनुहोस् वा <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">समस्या दर्ता गर्नुहोस्</a>.

## अर्को पाठ

अब तपाईं यो पाठ्यक्रमको कोड चलाउन तयार हुनुहुन्छ। AI एजेन्टहरूको संसारबारे थप सिकाइको शुभकामना! 

[AI एजेन्टहरू र एजेन्ट प्रयोगका उदाहरणहरूको परिचय](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->