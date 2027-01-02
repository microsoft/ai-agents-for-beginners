# कोर्सची तयारी

## परिचय

या धड्यात कोर्समधील कोड नमुने कसे चालवायचे ते पाहू.

## इतर विद्यार्थ्यांशी संपर्क साधा आणि मदत मिळवा

तुमची रेपो क्लोन करायला सुरुवात करण्यापूर्वी, येथे सहभागी व्हा: [AI Agents For Beginners Discord चॅनेल](https://aka.ms/ai-agents/discord) सेटअपसाठी मदत मिळवण्यासाठी, कोर्सविषयी प्रश्न विचारण्यासाठी किंवा इतर विद्यार्थ्यांशी संपर्क साधण्यासाठी.

## ही रेपो क्लोन किंवा फोर्क करा

सुरुवात करण्यासाठी, GitHub रेपो क्लोन किंवा फोर्क करा. यामुळे कोर्स सामग्रीची तुमची स्वतःची प्रत तयार होईल, ज्यामध्ये तुम्ही कोड चालवू, तपासू आणि बदल करू शकता.!

यासाठी ही लिंक क्लिक करा: <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">रेपो फोर्क करा</a>

आता खालील लिंकवर या कोर्सची तुमची स्वतःची फोर्क केलेली प्रत उपलब्ध असावी:

![फोर्क केलेली रेपो](../../../translated_images/mr/forked-repo.33f27ca1901baa6a.webp)

### उथळ क्लोन (कार्यशाळेसाठी शिफारस केलेले / Codespaces)

  >संपूर्ण रेपो मोठी असू शकते (~3 GB) संपूर्ण इतिहास आणि सर्व फाइल्स डाउनलोड केल्यास. तुम्ही फक्त कार्यशाळेला उपस्थित असाल किंवा तुम्हाला धड्यांचे काही फोल्डरच हवे असतील, तर उथळ क्लोन (किंवा विरळ क्लोन) यामुळे खूपच कमी डेटा डाउनलोड होतो.

#### जलद उथळ क्लोन — किमान इतिहास, सर्व फाइल्स

खालील कमांडमधील `<your-username>` तुमच्या फोर्कच्या URL ने बदला (किंवा तुम्हाला पसंत असल्यास अपस्ट्रीम URL ने).

फक्त नवीनतम कमिट इतिहास क्लोन करण्यासाठी (कमी डाउनलोड):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

एखादी विशिष्ट शाखा क्लोन करण्यासाठी:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### आंशिक (विरळ) क्लोन — किमान ब्लॉब्स आणि फक्त निवडलेली फोल्डर्स

यात आंशिक क्लोन आणि sparse-checkout वापरले आहे (यासाठी Git 2.25+ आवश्यक आहे; आंशिक क्लोनला समर्थन देणारी आधुनिक Git आवृत्ती वापरण्याची शिफारस आहे):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

रेपो फोल्डरमध्ये जा:

```bash
cd ai-agents-for-beginners
```

त्यानंतर तुम्हाला हवी असलेली फोल्डर्स नमूद करा (खालील उदाहरणात दोन फोल्डर्स दाखवल्या आहेत):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

क्लोन केल्यानंतर आणि फाइल्सची पडताळणी केल्यानंतर, तुम्हाला फक्त फाइल्स हव्या असतील आणि जागा मोकळी करायची असेल (Git इतिहासाशिवाय), कृपया रेपोचा मेटाडेटा हटवा (💀परत न करता येणारी कृती — तुम्ही Git ची सर्व कार्यक्षमता गमावाल):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces वापरणे (स्थानिक पातळीवर मोठे डाउनलोड टाळण्यासाठी शिफारस केलेले)

- या रेपोसाठी नवीन Codespace तयार करा: [GitHub UI](https://github.com/codespaces).  

- नवीन तयार केलेल्या Codespace च्या टर्मिनलमध्ये, खालीलपैकी एखादी उथळ/किंवा विरळ क्लोन कमांड चालवून तुम्हाला हवी असलेली धड्यांची फोल्डर्स Codespace वर्कस्पेसमध्ये आणा.
- ऐच्छिक: Codespaces मध्ये क्लोन केल्यानंतर, अतिरिक्त जागा मोकळी करण्यासाठी .git काढून टाका (काढण्याच्या कमांड्स वर पहा).
- टीप: तुम्हाला रेपो अतिरिक्त क्लोन न करता थेट Codespaces मध्ये उघडायची असल्यास (अतिरिक्त क्लोन न करता), लक्षात ठेवा की Codespaces devcontainer वातावरण तयार करेल आणि तरीही गरजेपेक्षा जास्त संसाधने उपलब्ध करून देऊ शकते.

#### सूचना

- तुम्हाला संपादन करायचे असल्यास, क्लोन URL नेहमी तुमच्या फोर्कच्या URL ने बदला/कमिट करा.
- नंतर अधिक इतिहास किंवा फाइल्सची गरज पडल्यास, तुम्ही त्या आणू शकता किंवा अतिरिक्त फोल्डर्स समाविष्ट करण्यासाठी sparse-checkout समायोजित करू शकता.

## कोड चालवणे

या कोर्समध्ये Jupyter Notebooks ची मालिका आहे. AI Agents तयार करण्याचा प्रत्यक्ष अनुभव घेण्यासाठी तुम्ही त्या चालवू शकता.

Foundry नोटबुक्समध्ये **Microsoft Agent Framework (MAF)**. `FoundryChatClient` येथे विनंत्या पाठवते: **तुमच्या Foundry प्रोजेक्टवरील Responses API**. एजंट आणि त्याची Python साधने कर्नलमध्ये चालतात; कॉल केल्याने `as_agent()` होस्ट केलेला एजंट प्रकाशित होत नाही.

खालील सूचना यांना लागू होतात: `*-python-agent-framework.ipynb` नोटबुक्स. स्वतंत्र Azure OpenAI आणि स्थानिक-मॉडेल नोटबुक्ससह इतर Python नमुन्यांसाठी स्वतंत्र पूर्वतयारी आवश्यक आहे.

## आवश्यकता

- Python 3.12+
  - **टीप**: तुमच्याकडे Python3.12 इन्स्टॉल नसेल, तर ते इन्स्टॉल करा. त्यानंतर requirements.txt फाइलमधून योग्य आवृत्त्या इन्स्टॉल होतील याची खात्री करण्यासाठी python3.12 वापरून venv तयार करा.
  
    >उदाहरण

    Python venv डिरेक्टरी तयार करा:

    ```bash
    python -m venv venv
    ```

    त्यानंतर यासाठी venv वातावरण सक्रिय करा:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET वापरणारे नमुना कोड चालवण्यासाठी, हे इन्स्टॉल केल्याची खात्री करा: [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) किंवा त्यानंतरची आवृत्ती. मग, इन्स्टॉल केलेली .NET SDK आवृत्ती तपासा:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — प्रमाणीकरणासाठी आवश्यक. येथून इन्स्टॉल करा: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure सदस्यता** — Microsoft Foundry आणि Microsoft Foundry Agent Service मध्ये प्रवेशासाठी.
- **Microsoft Foundry प्रोजेक्ट** — तैनात केलेले मॉडेल असलेला प्रोजेक्ट (उदा., `gpt-5-mini`). पहा [पहिला टप्पा](#step-1-create-a-microsoft-foundry-project) खाली.

आम्ही या रेपोच्या मूळ फोल्डरमध्ये एक `requirements.txt` फाइल समाविष्ट केली आहे. त्यात कोड नमुने चालवण्यासाठी आवश्यक असलेली सर्व Python पॅकेजेस आहेत.

रेपोच्या मूळ फोल्डरमध्ये टर्मिनल उघडून खालील कमांड चालवून ती इन्स्टॉल करू शकता:

```bash
pip install -r requirements.txt
```

संघर्ष आणि समस्या टाळण्यासाठी Python आभासी वातावरण तयार करण्याची आम्ही शिफारस करतो.

## VSCode सेटअप करा

VSCode मध्ये Python ची योग्य आवृत्ती वापरत असल्याची खात्री करा.

![प्रतिमा](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry आणि Microsoft Foundry Agent Service सेटअप करा

### पहिला टप्पा: Microsoft Foundry प्रोजेक्ट तयार करा

नोटबुक्स चालवण्यासाठी तुम्हाला तैनात केलेल्या मॉडेलसह Microsoft Foundry **प्रोजेक्ट** आवश्यक आहे. तुम्हाला आधीपासून एखाद्या प्रोजेक्टचा प्रवेश असल्यास, दुसऱ्या टप्प्यावर जा. अन्यथा, सध्याच्या Microsoft Foundry अनुभवात प्रोजेक्ट तयार करा; हबची आवश्यकता नाही.

1. येथे जा: [ai.azure.com](https://ai.azure.com) आणि तुमच्या Azure खात्याने साइन इन करा.
2. निवडा **प्रोजेक्ट तयार करा** आणि प्रोजेक्ट तयार करण्यासाठी दिलेल्या सूचनांचे पालन करा.
3. प्रोजेक्टमध्ये येथे जा: **तयार करा** → **मॉडेल्स**, समर्थित मॉडेल निवडा आणि ते तैनात करा.

### दुसरा टप्पा: तुमचा प्रोजेक्ट एंडपॉइंट आणि मॉडेल तैनातीचे नाव मिळवा

Microsoft Foundry पोर्टलमधील तुमच्या प्रोजेक्टवरून:

- **प्रोजेक्ट एंडपॉइंट** — येथे जा: **आढावा** पान आणि एंडपॉइंट URL कॉपी करा.

![प्रोजेक्ट कनेक्शन स्ट्रिंग](../../../translated_images/mr/project-endpoint.8cf04c9975bbfbf1.webp)

- **मॉडेल तैनातीचे नाव** — येथे जा: **तयार करा** → **मॉडेल्स**, तुमचे तैनात केलेले मॉडेल निवडा आणि त्याचे तैनातीचे नाव नोंदवा.

### तिसरा टप्पा: Azure मध्ये साइन इन करा `az login`

टर्मिनलमध्ये चालवा `az login` टर्मिनलमध्ये **तुमच्या Jupyter कर्नलला चालवणाऱ्या मशीनवर किंवा Codespace मध्ये**. पहिल्या टप्प्यातील प्रोजेक्ट असलेली सदस्यता निवडा.

#### वैयक्तिक Microsoft खाती

वैयक्तिक Microsoft खाते (उदाहरणार्थ `@hotmail.com` किंवा `@outlook.com`) Azure मोफत किंवा वापरानुसार पैसे द्यायच्या सदस्यतेसह ही नोटबुक्स वापरता येतात. तुम्हाला **गरज** नोकरीचे किंवा शाळेचे खाते, अथवा नवीन टेनंट तयार करण्याची नाही. तुमची सदस्यता आधीपासून Microsoft Entra टेनंटशी जोडलेली असते; त्याला अनेकदा **Default Directory**. म्हणतात. तरीही उपलब्ध मॉडेल तैनाती आणि कोटा आवश्यक आहेत; मॉडेल कॉलसाठी शुल्क लागू शकते.

Azure पोर्टलमध्ये, तुमची सदस्यता असलेल्या डिरेक्टरीवर स्विच करा आणि हे कॉपी करा: **Microsoft Entra ID → Overview → Tenant ID**. CLI मध्ये योग्य सदस्यता आधीच निवडलेली असल्यास, `az account show --query tenantId -o tsv` याचप्रमाणे ID देते. खालील प्लेसहोल्डर्स बदला (कोन कंसांसह):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **का `az login`?** या नोटबुक्स `AzureCliCredential` वापरतात, त्यामुळे त्या तुमच्या एडिटरमध्ये कॅश केलेल्या दुसऱ्या खात्याऐवजी तुम्ही निवडलेली CLI ओळख वापरतात. मॉडेल API की आवश्यक नाही. सामान्यतः तुम्ही **गरज** नसते `--scope`: SDK सेवेसाठी टोकनची विनंती करते. Foundry ऑडियन्ससाठी CLI ने स्पष्टपणे पुन्हा साइन इन करण्यास सांगितल्यास, हे वापरा: `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. `https://` हा उपसर्ग कायम ठेवा.

#### शिकणाऱ्याला प्रोजेक्टचा प्रवेश द्या

विद्यमान तैनातीवर या नोटबुक्स चालवण्यासाठी, ही भूमिका वापरा: **Foundry User** (पूर्वीचे नाव **Azure AI User**) यावर **Foundry प्रोजेक्ट**, किंवा मूळ संसाधनाकडून मिळालेल्या समतुल्य डेटा-प्लेन परवानग्या. ही भूमिका प्रोजेक्टमधील अनुमान आणि एजंट तयार करण्यास समर्थन देते. Azure संसाधन पाहण्याची किंवा व्यवस्थापित करण्याची परवानगी मिळाल्याने डेटा-प्लेनचा प्रवेश आपोआप मिळत नाही. पहिल्या टप्प्यात प्रोजेक्ट तयार करणे आणि मॉडेल तैनात करणे ही स्वतंत्र प्रशासकीय कामे आहेत.

प्रोजेक्टच्या **प्रवेश नियंत्रणात (IAM)**, भूमिका जोडण्यापूर्वी शिकणाऱ्याचा प्रवेश तपासा. गरज असल्यास, त्या व्याप्तीवर भूमिका नेमण्याची परवानगी असलेल्या व्यक्तीला विचारा (उदाहरणार्थ, तेथे **Owner** भूमिका असलेल्या व्यक्तीला) खालील कमांड चालवण्यासाठी. शिकणाऱ्याचा **प्रोजेक्टच्या टेनंटमधील user object ID**, वापरा; ईमेल, टेनंट ID किंवा सदस्यता ID वापरू नका. साइन इन केल्यानंतर शिकणारा तो मिळवू शकतो: `az ad signed-in-user show --query id -o tsv`. प्रोजेक्टचा पूर्ण Azure **resource ID** (ने समाप्त होणारा `/accounts/<account>/projects/<project>`) त्याच्या पोर्टल गुणधर्मांमधून कॉपी करा; तो **नाही** HTTPS एंडपॉइंट.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ही स्थिर भूमिका ID येथे शिफारस केली आहे: [Microsoft Learn: Foundry साठी भूमिका-आधारित प्रवेश नियंत्रण](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). नवीन भूमिका लागू होण्यासाठी काही मिनिटे थांबा.

### चौथा टप्पा: तुमची `.env` फाइल तयार करा

उदाहरण फाइल कॉपी करा:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

उघडा `.env` आणि ही दोन मूल्ये भरा:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| चल | कुठे मिळेल |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry पोर्टल → तुमचा प्रोजेक्ट → **आढावा** पान |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry पोर्टल → **तयार करा** → **मॉडेल्स** → तुमच्या तैनात केलेल्या मॉडेलचे तैनातीचे नाव |
| `AZURE_TENANT_ID` (ऐच्छिक) | टोकन विनंत्या प्रोजेक्टच्या डिरेक्टरीकडे वळवण्यासाठी तिसऱ्या टप्प्यातील टेनंट ID द्या. सक्रिय CLI डिरेक्टरी वापरण्यासाठी रिक्त ठेवा. |

बहुतेक धड्यांसाठी एवढेच पुरेसे आहे! नोटबुक्स तुमच्या `az login` सत्राद्वारे आपोआप प्रमाणीकरण करतील.

### पाचवा टप्पा: Python अवलंबित्वे इन्स्टॉल करा

```bash
pip install -r requirements.txt
```

आधी तयार केलेल्या आभासी वातावरणात हे चालवा; त्यानंतर ते वातावरण नोटबुकचा Jupyter कर्नल म्हणून निवडा.

### तुमचा सेटअप पडताळा

- [ ] कर्नलच्या वातावरणात चालवा. `az account show` तपासा `tenantId` आणि सदस्यता `id` Azure पोर्टलमधील Foundry प्रोजेक्टसाठी दाखवलेल्या डिरेक्टरी आणि सदस्यतेशी जुळतात का.
- [ ] चालवा `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. टाइमस्टॅम्प दिसल्यास Entra ने Foundry टोकन जारी केले आहे; ही क्वेरी टोकन स्वतः प्रिंट होऊ देत नाही. यामुळे प्रोजेक्टच्या परवानग्यांची **चाचणी** होत नाही.
- [ ] त्या सदस्यतेचे Foundry संसाधन आणि प्रोजेक्ट उघडा. त्याची तुलना करा: **Overview → Project endpoint** याच्याशी `AZURE_AI_PROJECT_ENDPOINT` तुमच्या `.env`मध्ये, खाते होस्टनाव आणि `/api/projects/<project-name>`यांसह. त्याच प्रोजेक्टमधील तैनातीचे नाव तपासा. फक्त URL वरून सदस्यता किंवा टेनंट ओळखता येत नाही.
- [ ] नंतर `az login`, `az account set` किंवा `.env` संपादन केल्यानंतर, Jupyter कर्नल पुन्हा सुरू करा आणि नोटबुक पहिल्या सेलपासून चालवा. पूर्वतपासणीमध्ये कॉन्फिगरेशन आणि टोकन मिळवण्याची चाचणी होते; पहिली एजंट रन सेवा प्रवेश तपासते. मदत मागताना टोकन किंवा खातेविषयक असंपादित माहिती शेअर करू नका.

## ऐच्छिक सेटअप: Foundry IQ (Azure AI Search; धडे 5 आणि 16)

धडे 5 आणि 16 मध्ये डीफॉल्टनुसार **मेमरीमधील ज्ञानाधार** वापरला जातो. धडा 5 Search सेवेशी कधीही संपर्क साधत नाही. धडा 16 मध्ये विद्यमान इंडेक्सचा वापर फक्त तेव्हाच होतो जेव्हा **दोन्ही** `AZURE_SEARCH_SERVICE_ENDPOINT` आणि `AZURE_SEARCH_API_KEY` सेट केलेले असतात. तो फक्त इंडेक्सची क्वेरी करतो, त्यामुळे **क्वेरी की**, वापरा, अॅडमिन की नाही. पहा: [धडा 16 साठीच्या पूर्वतयारी](../16-deploying-scalable-agents/README.md#prerequisites) इंडेक्स फील्ड्ससाठी.

खालील RBAC पायऱ्या स्वतंत्र इंडेक्स-निर्मिती मार्गदर्शक आणि तुमच्या स्वतःच्या कोडसाठी आहेत. धड्यांच्या नोटबुक्ससाठी त्या वगळा; त्यांमुळे धडा 16 मध्ये कीविरहित Search सुरू होत नाही.

1. **भूमिका-आधारित प्रवेश सुरू करा** तुमच्या Search सेवेसाठी:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **आवश्यक भूमिका स्वतःला द्या** (तयार करा/इंडेक्स लोड आणि क्वेरी करा):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **एंडपॉइंट जोडा** तुमच्या `.env` फाइलमध्ये:

| चल | कुठे मिळेल |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure पोर्टल → तुमचे **Azure AI Search** संसाधन → **आढावा** → URL |
| `AZURE_SEARCH_API_KEY` | ऐच्छिक धडा 16 एकत्रीकरणासाठी: Azure पोर्टल → तुमची Search सेवा → **सेटिंग्ज** → **कीज** → **क्वेरी की व्यवस्थापित करा** |

> **कीविरहित का?** अॅडमिन कीजमुळे तुमच्या Search सेवेला पूर्ण लेखन प्रवेश मिळतो आणि त्या यामार्फत उघड होऊ शकतात: `.env` फाइल्स. RBAC वापरल्यास, त्याऐवजी तुमची `az login` ओळख वापरली जाते — कोर्सच्या नोटबुक्समध्ये वापरल्या जाणाऱ्या कीविरहित Entra ID पद्धतीप्रमाणे (यामार्फत `AzureCliCredential` / `DefaultAzureCredential`). पहा: [भूमिका वापरून Azure AI Search शी कनेक्ट करा](https://learn.microsoft.com/azure/search/search-security-rbac).

संपूर्ण इंडेक्स-निर्मिती नमुन्यांसाठी [Azure AI Search सेटअप मार्गदर्शक](./AzureSearch.md) Python आणि .NET मध्ये पहा.

## Azure OpenAI ला थेट कॉल करणाऱ्या नोटबुक्ससाठी अतिरिक्त सेटअप

Lesson 2 मधील Azure OpenAI प्रकार आणि Lesson 6 मधील system-message notebook थेट **Azure OpenAI** ला कॉल करतात; Foundry project मधून जात नाहीत. ते वापरणाऱ्या नमुन्यांसाठीच खालील व्हेरिएबल्स सेट करा; त्यांची गरज `*-python-agent-framework.ipynb`.

| व्हेरिएबल | ते कुठे मिळेल |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure पोर्टल → तुमचे **Azure OpenAI** संसाधन → **Keys and Endpoint** → Endpoint (उदा. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | तुमच्या डिप्लॉय केलेल्या मॉडेलचे नाव (उदा. `gpt-5-mini`) जे Responses API ला सपोर्ट करते |
| `AZURE_OPENAI_API_KEY` | पर्यायी — तुम्ही `az login` / Entra ID |

> Responses API स्थिर `/openai/v1/` एंडपॉइंट वापरते, त्यामुळे `api-version` ची आवश्यकता नाही. साइन इन करण्यासाठी `az login` वापरा आणि keyless Entra ID प्रमाणीकरणाचा लाभ घ्या.

## पर्यायी प्रदाता: MiniMax (OpenAI-सुसंगत)

[MiniMax](https://platform.minimaxi.com/) मोठ्या संदर्भ-क्षमता असलेली मॉडेल्स पुरवते (204K टोकन्सपर्यंत) OpenAI-सुसंगत API द्वारे. Microsoft Agent Framework चे `OpenAIChatClient` कोणत्याही OpenAI-सुसंगत एंडपॉइंटसोबत काम करते, त्यामुळे वापरणाऱ्या धड्यांसाठी तुम्ही MiniMax हा थेट पर्याय म्हणून वापरू शकता `OpenAIChatClient`.

हे व्हेरिएबल्स तुमच्या `.env` फाइलमध्ये जोडा:

| व्हेरिएबल | ते कुठे मिळेल |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | वापरा `https://api.minimax.io/v1` (डीफॉल्ट मूल्य) |
| `MINIMAX_MODEL_ID` | वापरायचे मॉडेल नाव (उदा., `MiniMax-M3`) |

**उदाहरणार्थ मॉडेल्स**: `MiniMax-M3` (शिफारस केलेले), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (जलद प्रतिसाद). मॉडेलची नावे आणि उपलब्धता कालांतराने बदलू शकतात; तसेच एखाद्या मॉडेलचा प्रवेश तुमच्या खात्यावर अवलंबून असू शकतो.

वापरणारे कोड नमुने `OpenAIChatClient` (उदा., Lesson 14 मधील हॉटेल बुकिंग वर्कफ्लो) तुमचे MiniMax कॉन्फिगरेशन आपोआप ओळखतील आणि वापरतील, जेव्हा `MINIMAX_API_KEY` सेट केलेले असेल.

## पर्यायी प्रदाता: Novita AI (OpenAI-सुसंगत)

[Novita AI](https://novita.ai/llm-api) ओपन-सोर्स आणि अत्याधुनिक LLM साठी OpenAI-सुसंगत API पुरवते (DeepSeek, Llama, Qwen आणि इतर). Microsoft Agent Framework चे `OpenAIChatClient` कोणत्याही OpenAI-सुसंगत एंडपॉइंटसोबत काम करते, त्यामुळे Azure OpenAI किंवा OpenAI ऐवजी तुम्ही Novita AI थेट पर्याय म्हणून वापरू शकता.

हे व्हेरिएबल्स तुमच्या `.env` फाइलमध्ये जोडा:

| व्हेरिएबल | ते कुठे मिळेल |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI डॅशबोर्ड](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | वापरा `https://api.novita.ai/openai/v1` (डीफॉल्ट मूल्य) |
| `NOVITA_MODEL_ID` | वापरायचे मॉडेल नाव (उदा., `moonshotai/kimi-k3`) |

**उदाहरणार्थ मॉडेल्स**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI अनेक इतर ओपन-सोर्स मॉडेल फॅमिली देखील होस्ट करते (Llama, Qwen, GLM आणि इतर) — सध्याच्या उपलब्ध मॉडेल्सची यादी आणि त्यांचे मॉडेल ID पाहण्यासाठी [Novita AI मॉडेल लायब्ररी](https://novita.ai/llm-api) पहा.

सध्याचे नमुने `NOVITA_*` व्हेरिएबल्सचा आपोआप वापर करत नाहीत. Novita AI वापरण्यासाठी, तुम्ही चालवत असलेल्या नमुन्यात `OpenAIChatClient` तयार करताना ही मूल्ये स्पष्टपणे द्या.

## पर्यायी प्रदाता: Foundry Local (डिव्हाइसवर मॉडेल्स चालवा)

[Foundry Local](https://foundrylocal.ai) हे एक हलके रनटाइम आहे, जे भाषा मॉडेल्स डाउनलोड करते, त्यांचे व्यवस्थापन करते आणि त्यांना सेवा देते **पूर्णपणे तुमच्या स्वतःच्या मशीनवर** OpenAI-सुसंगत API द्वारे — क्लाउडची गरज नाही.

Microsoft Agent Framework चे `OpenAIChatClient` कोणत्याही OpenAI-सुसंगत एंडपॉइंटसोबत काम होत असल्यामुळे, Foundry Local हा Azure OpenAI चा थेट स्थानिक पर्याय आहे.

**1. Foundry Local इंस्टॉल करा**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. मॉडेल डाउनलोड करून चालवा** (यामुळे स्थानिक सेवा देखील सुरू होते):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK इंस्टॉल करा** मॉडेल लोड करण्यासाठी आणि स्थानिक एंडपॉइंट सुरू करण्यासाठी वापरले जाते:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework ला तुमच्या स्थानिक मॉडेलकडे निर्देशित करा:**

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

> **टीप:** Foundry Local OpenAI-सुसंगत **Chat Completions** एंडपॉइंट उपलब्ध करून देते. स्थानिक विकास आणि ऑफलाइन परिस्थितींसाठी याचा वापर करा. संपूर्ण **Responses API** वैशिष्ट्यसंचासाठी (स्टेटफुल संभाषणे इत्यादी), Azure OpenAI किंवा Microsoft Foundry project वापरा.

## Lesson 8 साठी अतिरिक्त सेटअप (Bing Grounding वर्कफ्लो)

Lesson 8 मधील सशर्त वर्कफ्लो नमुना **Bing Search सह Grounding**. वापरतो. यासाठी तुमच्या Foundry project शी जोडलेले स्वतंत्र, सशुल्क Bing संसाधन आणि या टूलला सपोर्ट करणारे मॉडेल डिप्लॉयमेंट आवश्यक आहे. संसाधन उपलब्ध करून जोडण्यासाठी project प्रशासकाला सांगा; दैनंदिन notebook वापरकर्त्यांना फक्त विद्यमान project कनेक्शन वापरण्याची परवानगी आवश्यक आहे. सेटअपच्या सध्याच्या पायऱ्यांसाठी पहा [Bing Search टूल्ससह grounding एजंट](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) .

तुम्ही नमुना चालवणार असाल तर हे व्हेरिएबल `.env` मध्ये सेट करा:

| व्हेरिएबल | ते कुठे मिळेल |
|----------|-----------------|
| `BING_CONNECTION_ID` | तुमच्या Foundry project मध्ये, **Connections**, उघडा, Bing Search कनेक्शन निवडा आणि त्याचा पूर्ण project connection ID कॉपी करा. पहा [Bing Search सेटअप मार्गदर्शक](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## समस्या निवारण

### “टेनंटविरुद्ध प्रमाणीकरण अयशस्वी” किंवा AADSTS त्रुटी

प्रोजेक्टची डिरेक्टरी तपासा, त्यानंतर चालवा `az login --tenant "<tenant-id>"` आणि त्याचे सबस्क्रिप्शन पुन्हा निवडा. तुम्ही `AZURE_TENANT_ID`सेट केले असल्यास, ते जुळले पाहिजे. MFA किंवा संमतीसाठी येणाऱ्या संवादातील पायऱ्या पूर्ण करा. त्रुटी कायम राहिल्यास, निदानासाठी विशिष्ट AADSTS कोड वापरा; नवीन डिरेक्टरी तयार केल्याने विद्यमान प्रोजेक्टचा प्रवेश मिळत नाही.

### 401 किंवा 403 PermissionDenied

एक **401** याचा सहसा अर्थ सेवा टोकन स्वीकारत नाही: साइन-इन, टेनंट, प्रोजेक्ट एंडपॉइंट आणि टोकन ऑडियन्स तपासा [तुमचा सेटअप पडताळा](#verify-your-setup). यशस्वी टोकन मिळवल्यानंतर **403** आल्यास, साइन-इन केलेल्या प्रिन्सिपलला त्या प्रोजेक्टवर **Foundry User** भूमिका नसल्याचे सहसा सूचित होते. पुन्हा प्रयत्न करण्यापूर्वी प्रभावी असाइनमेंट, स्कोप आणि प्रसारित होण्यास लागणारा वेळ तपासा. Azure OpenAI मॉडेलला थेट यशस्वी कॉल केल्याने Foundry Agent Service चा प्रवेश सिद्ध होत नाही.

### टर्मिनल चालते, पण notebook चालत नाही

VS Code मध्ये **कर्नल निवडा** हा पर्याय वापरून तुम्ही `requirements.txt`इंस्टॉल केलेले Python वातावरण निवडा. खात्री नसेल तर notebook मधील `import sys; print(sys.executable)` तपासा. स्थानिक टर्मिनल, रिमोट कर्नल आणि Codespace यांमध्ये स्वतंत्र CLI सत्रे असू शकतात. कर्नल जिथे चालतो तिथे साइन इन करा; जुने shell व्हेरिएबल्स `.env`ओव्हरराइड करत नाहीत याची खात्री करा; कर्नल रीस्टार्ट करून पहिल्या सेलपासून पुन्हा चालवा. VS Code मधील Azure खाते `az account show`पेक्षा वेगळे असू शकते; या notebook मध्ये मुद्दाम नंतरचे खाते वापरले आहे.

वेगळा नमुना `DefaultAzureCredential`, [त्याची क्रेडेन्शियल साखळी](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) वापरत असल्यास, CLI च्या आधी पर्यावरणात कॉन्फिगर केलेला service principal, managed identity किंवा कॅश केलेली VS Code ओळख निवडली जाऊ शकते. कोणत्या ओळखीला प्रोजेक्टची भूमिका आहे ते तपासा. स्थानिक CLI-आधारित सरावासाठी `AzureCliCredential` अनपेक्षित ओळखीला परवानग्या देण्याऐवजी हा पर्याय वापरा.

### Windows वर साइन-इन विंडो अयशस्वी होते किंवा रिमोट वातावरणात उघडत नाही

Windows Web Account Manager (WAM) त्रुटीसाठी, ब्राउझरद्वारे साइन-इन करून पाहा: चालवा `az config set core.enable_broker_on_windows=false`, त्यानंतर `az login --tenant "<tenant-id>"`. WAM पूर्ववत करण्यासाठी पर्याय पुन्हा `true` वर सेट करा. Codespaces, SSH किंवा ब्राउझर नसलेल्या इतर वातावरणांसाठी, चालवा `az login --tenant "<tenant-id>" --use-device-code` **रिमोट टर्मिनलमध्ये** आणि सूचनांचे पालन करा. पहा [परस्परसंवादी Azure CLI साइन-इन](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS वर SSL प्रमाणपत्र पडताळणी त्रुटी

तुम्ही macOS वापरत असाल आणि अशी त्रुटी आली:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

ही macOS वरील Python ची ज्ञात समस्या आहे; प्रणालीची SSL प्रमाणपत्रे आपोआप विश्वासार्ह मानली जात नाहीत. खालील उपाय क्रमाने करून पाहा:

**पर्याय 1: Python ची Install Certificates स्क्रिप्ट चालवा (शिफारस केलेले)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**पर्याय 2: इंस्टॉल करा आणि वापरा `truststore`**

```bash
pip install truststore
```

त्यानंतर कोणतेही नेटवर्क कॉल करण्यापूर्वी तुमच्या notebook किंवा स्क्रिप्टच्या सुरुवातीला हे जोडा:

```python
import truststore
truststore.inject_into_ssl()
```

## कुठे अडकलात?

हा सेटअप चालवताना काही अडचण आल्यास, आमच्या <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> वर या किंवा <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">समस्या नोंदवा</a>.

## पुढील धडा

आता तुम्ही या कोर्सचा कोड चालवण्यासाठी तयार आहात. AI Agents च्या जगाबद्दल अधिक शिकण्याचा आनंद घ्या! 

[AI Agents आणि एजंट वापराच्या उदाहरणांचा परिचय](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->