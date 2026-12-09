# कोर्स सेटअप

## परिचय

या धड्यात या कोर्समधील कोड नमुने कसे चालवायचे ते शिकू.

## इतर शिकणाऱ्यांशी संपर्क साधा आणि मदत मिळवा

तुमचे रेपो क्लोन करण्यापूर्वी, येथे सामील व्हा [AI Agents For Beginners Discord चॅनेल](https://aka.ms/ai-agents/discord) सेटअपसाठी मदत मिळवण्यासाठी, कोर्सबद्दल प्रश्न विचारण्यासाठी किंवा इतर शिकणाऱ्यांशी संपर्क साधण्यासाठी.

## हे रेपो क्लोन किंवा फोर्क करा

सुरुवात करण्यासाठी, कृपया GitHub Repository क्लोन किंवा फोर्क करा. यामुळे कोर्स साहित्याची तुमची स्वतःची प्रत तयार होईल, ज्यात तुम्ही कोड चालवू, तपासू आणि बदल करू शकता!

यासाठी दुव्यावर क्लिक करा <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">रेपो फोर्क करा</a>

आता खालील दुव्यावर या कोर्सची तुमची स्वतःची फोर्क केलेली प्रत असावी:

![फोर्क केलेले रेपो](../../../translated_images/mr/forked-repo.33f27ca1901baa6a.webp)

### शॅलो क्लोन (कार्यशाळेसाठी शिफारस केलेले / Codespaces)

  >संपूर्ण रेपो मोठे असू शकते (~3 GB) संपूर्ण इतिहास आणि सर्व फाइल्स डाउनलोड केल्यास. तुम्ही फक्त कार्यशाळेला उपस्थित राहत असाल किंवा तुम्हाला काही मोजके धड्यांचे फोल्डरच हवे असतील, तर शॅलो क्लोन (किंवा स्पार्स क्लोन) खूपच कमी डेटा डाउनलोड करतो.

#### झटपट शॅलो क्लोन — किमान इतिहास, सर्व फाइल्स

खालील कमांडमधील `<your-username>` तुमच्या फोर्कच्या URL ने बदला (किंवा तुम्हाला आवडत असल्यास अपस्ट्रीम URL ने).

फक्त नवीनतम कमिट इतिहास क्लोन करण्यासाठी (लहान डाउनलोड):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

विशिष्ट शाखा क्लोन करण्यासाठी:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### आंशिक (स्पार्स) क्लोन — किमान ब्लॉब्स आणि फक्त निवडलेली फोल्डर्स

यामध्ये आंशिक क्लोन आणि स्पार्स-चेकआउट वापरले आहे (यासाठी Git 2.25+ आवश्यक आहे; आंशिक क्लोनला समर्थन देणारे आधुनिक Git वापरण्याची शिफारस आहे):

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

क्लोन केल्यानंतर आणि फाइल्स तपासल्यानंतर, तुम्हाला फक्त फाइल्सच हव्या असतील आणि जागा मोकळी करायची असेल (Git इतिहास नसलेली प्रत), रेपोचा मेटाडेटा हटवा (💀हे पूर्ववत करता येणार नाही — Git ची सर्व कार्यक्षमता गमवाल):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces वापरणे (स्थानिक पातळीवर मोठे डाउनलोड टाळण्यासाठी शिफारस केलेले)

- या रेपोसाठी नवीन Codespace तयार करा, यासाठी वापरा [GitHub UI](https://github.com/codespaces).  

- नव्याने तयार केलेल्या codespace च्या टर्मिनलमध्ये, वरील शॅलो/स्पार्स क्लोन कमांडपैकी एक चालवून तुम्हाला हवी असलेली धड्यांची फोल्डर्स Codespace वर्कस्पेसमध्ये आणा.
- ऐच्छिक: Codespaces मध्ये क्लोन केल्यानंतर, अतिरिक्त जागा मोकळी करण्यासाठी .git हटवा (हटवण्याच्या कमांड्स वर पहा).
- टीप: रेपो थेट Codespaces मध्ये उघडायचे असल्यास (अतिरिक्त क्लोन न करता), Codespaces devcontainer वातावरण तयार करेल आणि तरीही तुम्हाला आवश्यकतेपेक्षा अधिक संसाधने उपलब्ध करून देऊ शकते.

#### सूचना

- संपादन करायचे असल्यास, क्लोन URL नेहमी तुमच्या फोर्कच्या URL ने बदला/कमिट करा.
- नंतर तुम्हाला अधिक इतिहास किंवा फाइल्स हव्या असल्यास, त्या आणू शकता किंवा अतिरिक्त फोल्डर्स समाविष्ट करण्यासाठी sparse-checkout बदलू शकता.

## कोड चालवणे

या कोर्समध्ये Jupyter Notebooks ची मालिका आहे. AI Agents तयार करण्याचा प्रत्यक्ष अनुभव घेण्यासाठी तुम्ही ती चालवू शकता.

Foundry नोटबुक्समध्ये वापरले जाते **Microsoft Agent Framework (MAF)**. `FoundryChatClient` याला विनंत्या पाठवते **तुमच्या Foundry प्रोजेक्टवरील Responses API**. एजंट आणि त्याची Python साधने कर्नलमध्ये चालतात; याला कॉल केल्याने `as_agent()` होस्ट केलेला एजंट प्रकाशित होत नाही.

खालील सूचना लागू होतात `*-python-agent-framework.ipynb` नोटबुक्सना. स्वतंत्र Azure OpenAI आणि स्थानिक-मॉडेल नोटबुक्ससह इतर Python नमुन्यांसाठी त्यांच्या स्वतःच्या पूर्वतयारी आहेत.

## आवश्यकता

- Python 3.12+
  - **टीप**: तुमच्याकडे Python3.12 इन्स्टॉल नसेल, तर ते इन्स्टॉल करा. requirements.txt फाइलमधून योग्य आवृत्त्या इन्स्टॉल होतील याची खात्री करण्यासाठी python3.12 वापरून तुमचे venv तयार करा.
  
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

- .NET 10+: .NET वापरणारे नमुना कोड चालवण्यासाठी, हे इन्स्टॉल केले आहे याची खात्री करा [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) किंवा त्यानंतरची आवृत्ती. मग, तुमच्या इन्स्टॉल केलेल्या .NET SDK ची आवृत्ती तपासा:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — प्रमाणीकरणासाठी आवश्यक. येथून इन्स्टॉल करा [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure सदस्यता** — Microsoft Foundry आणि Microsoft Foundry Agent Service वापरण्यासाठी.
- **Microsoft Foundry प्रोजेक्ट** — डिप्लॉय केलेले मॉडेल असलेला प्रोजेक्ट (उदा., `gpt-5-mini`). पहा [पायरी 1](#step-1-create-a-microsoft-foundry-project) खाली.

आम्ही समाविष्ट केली आहे `requirements.txt` या रेपोच्या मूळ फोल्डरमधील फाइल, ज्यात कोड नमुने चालवण्यासाठी आवश्यक असलेली सर्व Python पॅकेजेस आहेत.

रेपोच्या मूळ फोल्डरमधील टर्मिनलमध्ये खालील कमांड चालवून ती इन्स्टॉल करू शकता:

```bash
pip install -r requirements.txt
```

संघर्ष आणि समस्या टाळण्यासाठी Python व्हर्च्युअल वातावरण तयार करण्याची आम्ही शिफारस करतो.

## VSCode सेटअप

VSCode मध्ये तुम्ही Python ची योग्य आवृत्ती वापरत आहात याची खात्री करा.

![प्रतिमा](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry आणि Microsoft Foundry Agent Service सेट करा

### पायरी 1: Microsoft Foundry प्रोजेक्ट तयार करा

नोटबुक्स चालवण्यासाठी तुम्हाला डिप्लॉय केलेले मॉडेल असलेला Microsoft Foundry **प्रोजेक्ट** आवश्यक आहे. तुम्हाला आधीपासून एखाद्या प्रोजेक्टचा प्रवेश असल्यास, पायरी 2 वर जा. अन्यथा, सध्याच्या Microsoft Foundry अनुभवात प्रोजेक्ट तयार करा; हबची आवश्यकता नाही.

1. येथे जा [ai.azure.com](https://ai.azure.com) आणि तुमच्या Azure खात्याने साइन इन करा.
2. निवडा **प्रोजेक्ट तयार करा** आणि प्रोजेक्ट तयार करण्यासाठी दिलेल्या सूचनांचे अनुसरण करा.
3. प्रोजेक्टमध्ये, येथे जा **तयार करा** → **मॉडेल्स**, समर्थित मॉडेल निवडा आणि ते डिप्लॉय करा.

### पायरी 2: तुमच्या प्रोजेक्टचा एंडपॉइंट आणि मॉडेल डिप्लॉयमेंटचे नाव मिळवा

Microsoft Foundry पोर्टलमधील तुमच्या प्रोजेक्टमधून:

- **प्रोजेक्ट एंडपॉइंट** — येथे जा **आढावा** पृष्ठावरून एंडपॉइंट URL कॉपी करा.

![प्रोजेक्ट कनेक्शन स्ट्रिंग](../../../translated_images/mr/project-endpoint.8cf04c9975bbfbf1.webp)

- **मॉडेल डिप्लॉयमेंटचे नाव** — येथे जा **तयार करा** → **मॉडेल्स**, तुमचे डिप्लॉय केलेले मॉडेल निवडा आणि त्याच्या डिप्लॉयमेंटचे नाव नोंदवा.

### पायरी 3: Azure मध्ये साइन इन करा `az login`

टर्मिनलमध्ये `az login` चालवा **Jupyter कर्नल चालवणाऱ्या मशीनवर किंवा Codespace मध्ये**. पायरी 1 मधील प्रोजेक्ट असलेली सदस्यता निवडा.

#### वैयक्तिक Microsoft खाती

वैयक्तिक Microsoft खाते (उदाहरणार्थ `@hotmail.com` किंवा `@outlook.com`) Azure मोफत किंवा पे-ॲज-यू-गो सदस्यतेसह हे नोटबुक्स वापरू शकते. तुम्हाला **नाही** कामाचे किंवा शाळेचे खाते किंवा नवीन टेनंट आवश्यक. तुमची सदस्यता आधीपासून Microsoft Entra टेनंटशी जोडलेली असते; त्याला अनेकदा **Default Directory**. म्हणतात. तरीही उपलब्ध मॉडेल डिप्लॉयमेंट आणि कोटा आवश्यक आहेत; मॉडेल कॉलसाठी शुल्क लागू शकते.

Azure पोर्टलमध्ये, तुमची सदस्यता असलेल्या डिरेक्टरीवर स्विच करा आणि ही प्रत कॉपी करा **Microsoft Entra ID → आढावा → टेनंट ID**. CLI मध्ये आधीपासून योग्य सदस्यता निवडलेली असल्यास, `az account show --query tenantId -o tsv` तोच ID देते. खालील प्लेसहोल्डर्स बदला (कोन कंसांसह):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **का `az login`?** ही नोटबुक्स वापरतात `AzureCliCredential` म्हणून त्या तुमच्या एडिटरमध्ये कॅश केलेल्या दुसऱ्या खात्याऐवजी तुम्ही निवडलेली CLI ओळख वापरतात. मॉडेल API की आवश्यक नाही. साधारणपणे तुम्ही **नाही** पाठवत `--scope`: SDK सेवेसाठी टोकनची विनंती करते. Foundry ऑडियन्ससाठी पुन्हा साइन इन करण्यास CLI ने स्पष्टपणे सांगितल्यास, वापरा `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. `https://` प्रिफिक्स कायम ठेवा.

#### शिकणाऱ्याला प्रोजेक्टचा प्रवेश द्या

विद्यमान डिप्लॉयमेंटवर ही नोटबुक्स चालवण्यासाठी, वापरा **Foundry User** (पूर्वीचे नाव **Azure AI User**) मध्ये **Foundry प्रोजेक्ट**, किंवा त्याच्या पालक संसाधनाकडून मिळालेल्या समतुल्य डेटा-प्लेन परवानग्या. ही भूमिका प्रोजेक्ट इन्फरन्स आणि एजंट तयार करण्यास अनुमती देते. Azure संसाधन पाहण्याची किंवा व्यवस्थापित करण्याची परवानगी असल्याने डेटा-प्लेनचा प्रवेश आपोआप मिळत नाही. पायरी 1 मधील प्रोजेक्ट तयार करणे आणि मॉडेल डिप्लॉय करणे ही स्वतंत्र प्रशासकीय कामे आहेत.

प्रोजेक्टच्या **प्रवेश नियंत्रणात (IAM)**, भूमिका जोडण्यापूर्वी शिकणाऱ्याचा प्रवेश तपासा. आवश्यक असल्यास, त्या व्याप्तीवर भूमिका नियुक्त करण्याची परवानगी असलेल्या व्यक्तीला विचारा (उदाहरणार्थ, **Owner** असलेल्या व्यक्तीला) खालील कमांड चालवण्यासाठी. शिकणाऱ्याचा **प्रोजेक्टच्या टेनंटमधील user object ID**, वापरा; त्यांचा ईमेल, टेनंट ID किंवा सदस्यता ID वापरू नका. साइन इन केल्यानंतर शिकणारा तो मिळवू शकतो `az ad signed-in-user show --query id -o tsv`. प्रोजेक्टचा पूर्ण Azure **resource ID** (ने समाप्त होणारा `/accounts/<account>/projects/<project>`) त्याच्या पोर्टल प्रॉपर्टीजमधून कॉपी करा; तो **नाही** HTTPS एंडपॉइंट.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ही स्थिर भूमिका ID येथे शिफारस केली आहे [Microsoft Learn: Foundry साठी भूमिका-आधारित प्रवेश नियंत्रण](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). नवीन भूमिका लागू होण्यासाठी काही मिनिटे थांबा.

### पायरी 4: तुमची `.env` फाइल तयार करा

उदाहरण फाइलची प्रत बनवा:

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
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry पोर्टल → तुमचा प्रोजेक्ट → **आढावा** पृष्ठ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry पोर्टल → **तयार करा** → **मॉडेल्स** → तुमच्या डिप्लॉय केलेल्या मॉडेलचे डिप्लॉयमेंट नाव |
| `AZURE_TENANT_ID` (ऐच्छिक) | टोकन विनंत्या प्रोजेक्टच्या डिरेक्टरीला जोडण्यासाठी पायरी 3 मधील टेनंट ID सेट करा. सक्रिय CLI डिरेक्टरी वापरण्यासाठी हे सेट न करता सोडा. |

बहुतेक धड्यांसाठी एवढेच पुरेसे आहे! नोटबुक्स तुमच्या `az login` सेशनद्वारे आपोआप प्रमाणीकरण करतील.

### पायरी 5: Python अवलंबित्वे इन्स्टॉल करा

```bash
pip install -r requirements.txt
```

हे आधी तयार केलेल्या व्हर्च्युअल वातावरणात चालवा, त्यानंतर त्या वातावरणाला नोटबुकचा Jupyter कर्नल म्हणून निवडा.

### तुमचा सेटअप तपासा

- [ ] कर्नलच्या वातावरणात `az account show` चालवा. तपासा `tenantId` आणि सदस्यता `id` Azure पोर्टलमधील Foundry प्रोजेक्टसाठी दाखवलेल्या डिरेक्टरी आणि सदस्यतेशी जुळतात.
- [ ] चालवा `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. टाइमस्टॅम्प दिसल्यास Entra ने Foundry टोकन दिले आहे; ही क्वेरी टोकन स्वतः प्रिंट करणे टाळते. यामुळे प्रोजेक्ट परवानग्या **नाही** तपासल्या जात.
- [ ] त्या सदस्यतेचा Foundry संसाधन आणि प्रोजेक्ट उघडा. त्यांची तुलना करा **आढावा → प्रोजेक्ट एंडपॉइंट** याच्याशी `AZURE_AI_PROJECT_ENDPOINT` तुमच्या `.env`मध्ये, खात्याच्या होस्टनेमसह आणि `/api/projects/<project-name>`. त्याच प्रोजेक्टमधील डिप्लॉयमेंटचे नाव तपासा. फक्त URL वरून सदस्यता किंवा टेनंट ओळखता येत नाही.
- [ ] नंतर `az login`, `az account set` किंवा `.env` संपादन केल्यानंतर, Jupyter कर्नल पुन्हा सुरू करा आणि नोटबुक पहिल्या सेलपासून चालवा. प्रीफ्लाइट तपासण्या कॉन्फिगरेशन आणि टोकन मिळवणे तपासतात; पहिली एजंट रन सेवा प्रवेश तपासते. मदत मागताना टोकन किंवा खातेविषयक असंपादित माहिती शेअर करू नका.

## ऐच्छिक सेटअप: Foundry IQ (Azure AI Search; धडे 5 आणि 16)

धडे 5 आणि 16 मध्ये डीफॉल्टनुसार **इन-मेमरी नॉलेज बेस** वापरला जातो. धडा 5 कधीही Search सेवेशी संपर्क साधत नाही. धडा 16 फक्त **दोन्ही** `AZURE_SEARCH_SERVICE_ENDPOINT` आणि `AZURE_SEARCH_API_KEY` सेट केले असल्यास विद्यमान इंडेक्स वापरतो. तो फक्त इंडेक्सची क्वेरी करतो, म्हणून **क्वेरी की**, वापरा; ॲडमिन की नको. पहा [धडा 16 ची पूर्वतयारी](../16-deploying-scalable-agents/README.md#prerequisites) इंडेक्समधील फील्ड्ससाठी.

खालील RBAC पायऱ्या स्वतंत्र इंडेक्स-निर्मिती मार्गदर्शक आणि तुमच्या स्वतःच्या कोडसाठी आहेत. धड्यांच्या नोटबुक्ससाठी त्या वगळा; त्यांच्यामुळे धडा 16 मध्ये की-विरहित Search सुरू होत नाही.

1. **भूमिका-आधारित प्रवेश सक्षम करा** तुमच्या Search सेवेसाठी:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **आवश्यक भूमिका स्वतःला द्या** (तयार करण्यासाठी/इंडेक्स लोड करण्यासाठी आणि क्वेरी करण्यासाठी):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **एंडपॉइंट जोडा** तुमच्या `.env` फाइलमध्ये:

| चल | कुठे मिळेल |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure पोर्टल → तुमचे **Azure AI Search** संसाधन → **आढावा** → URL |
| `AZURE_SEARCH_API_KEY` | ऐच्छिक धडा 16 एकत्रीकरणासाठी: Azure पोर्टल → तुमची Search सेवा → **सेटिंग्ज** → **कीज** → **क्वेरी कीज व्यवस्थापित करा** |

> **की-विरहित का?** ॲडमिन कीज तुमच्या Search सेवेला पूर्ण लेखन प्रवेश देतात आणि त्या `.env` फाइल्समधून लीक होऊ शकतात. RBAC वापरल्यास, त्याऐवजी तुमची `az login` ओळख वापरली जाते — कोर्सच्या नोटबुक्समध्ये वापरल्या जाणाऱ्या त्याच की-विरहित Entra ID पद्धतीने (द्वारे `AzureCliCredential` / `DefaultAzureCredential`). पहा [भूमिका वापरून Azure AI Search शी कनेक्ट करा](https://learn.microsoft.com/azure/search/search-security-rbac).

पहा [Azure AI Search सेटअप मार्गदर्शक](./AzureSearch.md) Python आणि .NET मधील संपूर्ण इंडेक्स-निर्मिती नमुन्यांसाठी.

## थेट Azure OpenAI ला कॉल करणाऱ्या नोटबुक्ससाठी अतिरिक्त सेटअप

Lesson 2 मधील **Azure OpenAI** प्रकार आणि Lesson 6 मधील system-message notebook Foundry project मधून न जाता थेट कॉल करतात. हे चल फक्त त्यांचा वापर करणाऱ्या नमुन्यांसाठी सेट करा; त्यांची गरज `*-python-agent-framework.ipynb`.

| चल | कुठे मिळेल |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure पोर्टल → तुमचा **Azure OpenAI** संसाधन → **Keys and Endpoint** → Endpoint (उदा. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | तुमच्या डिप्लॉय केलेल्या मॉडेलचे नाव (उदा. `gpt-5-mini`) जे Responses API ला समर्थन देते |
| `AZURE_OPENAI_API_KEY` | पर्यायी — तुम्ही `az login` / Entra ID |

> Responses API स्थिर `/openai/v1/` एंडपॉइंट वापरते, त्यामुळे `api-version` ची गरज नाही. साइन इन करण्यासाठी `az login` वापरा, म्हणजे keyless Entra ID प्रमाणीकरण वापरता येईल.

## पर्यायी प्रदाता: MiniMax (OpenAI-सुसंगत)

[MiniMax](https://platform.minimaxi.com/) मोठ्या संदर्भ-आकाराची मॉडेल्स पुरवते (204K टोकन्सपर्यंत) OpenAI-सुसंगत API द्वारे. Microsoft Agent Framework चे `OpenAIChatClient` कोणत्याही OpenAI-सुसंगत एंडपॉइंटसोबत काम करते, त्यामुळे वापरणाऱ्या धड्यांसाठी MiniMax हा थेट पर्याय म्हणून वापरता येतो `OpenAIChatClient`.

ही चल तुमच्या `.env` फाइलमध्ये जोडा:

| चल | कुठे मिळेल |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | वापरा `https://api.minimax.io/v1` (डीफॉल्ट मूल्य) |
| `MINIMAX_MODEL_ID` | वापरण्यासाठी मॉडेलचे नाव (उदा., `MiniMax-M3`) |

**उदाहरणार्थ मॉडेल्स**: `MiniMax-M3` (शिफारस केलेले), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (जलद प्रतिसाद). मॉडेलची नावे आणि उपलब्धता कालांतराने बदलू शकतात; तसेच विशिष्ट मॉडेलचा प्रवेश तुमच्या खात्यावर अवलंबून असू शकतो.

वापरणारे कोड नमुने `OpenAIChatClient` (उदा., Lesson 14 मधील हॉटेल बुकिंग कार्यप्रवाह) तुमची MiniMax संरचना आपोआप ओळखतील आणि वापरतील, जेव्हा `MINIMAX_API_KEY` सेट केलेले असेल.

## पर्यायी प्रदाता: Novita AI (OpenAI-सुसंगत)

[Novita AI](https://novita.ai/llm-api) ओपन-सोर्स आणि अत्याधुनिक LLM साठी OpenAI-सुसंगत API पुरवते (DeepSeek, Llama, Qwen आणि इतर). Microsoft Agent Framework चे `OpenAIChatClient` कोणत्याही OpenAI-सुसंगत एंडपॉइंटसोबत काम करते, त्यामुळे Azure OpenAI किंवा OpenAI च्या थेट पर्यायाप्रमाणे Novita AI वापरता येते.

ही चल तुमच्या `.env` फाइलमध्ये जोडा:

| चल | कुठे मिळेल |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | वापरा `https://api.novita.ai/openai/v1` (डीफॉल्ट मूल्य) |
| `NOVITA_MODEL_ID` | वापरण्यासाठी मॉडेलचे नाव (उदा., `moonshotai/kimi-k3`) |

**उदाहरणार्थ मॉडेल्स**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI इतर अनेक ओपन-सोर्स मॉडेल परिवारही उपलब्ध करून देते (Llama, Qwen, GLM आणि इतर) — सध्याच्या उपलब्ध मॉडेल्सची आणि त्यांच्या मॉडेल ID ची यादी पाहण्यासाठी [Novita AI model library](https://novita.ai/llm-api) पहा.

सध्याचे नमुने `NOVITA_*` चल आपोआप वापरत नाहीत. Novita AI वापरण्यासाठी, नमुना चालवताना `OpenAIChatClient` तयार करताना ही मूल्ये स्पष्टपणे द्या.

## पर्यायी प्रदाता: Foundry Local (डिव्हाइसवर मॉडेल्स चालवा)

[Foundry Local](https://foundrylocal.ai) हे भाषा मॉडेल डाउनलोड, व्यवस्थापित आणि उपलब्ध करून देणारे हलके रनटाइम आहे **पूर्णपणे तुमच्या स्वतःच्या मशीनवर** OpenAI-सुसंगत API द्वारे — क्लाउडची गरज नाही.

Microsoft Agent Framework चे `OpenAIChatClient` कोणत्याही OpenAI-सुसंगत एंडपॉइंटसोबत काम करते, त्यामुळे Azure OpenAI च्या जागी Foundry Local हा स्थानिक पर्याय म्हणून वापरता येतो.

**१. Foundry Local स्थापित करा**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**२. मॉडेल डाउनलोड करून चालवा** (यामुळे स्थानिक सेवा देखील सुरू होते):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**३. Python SDK स्थापित करा** मॉडेल लोड करण्यासाठी आणि स्थानिक एंडपॉइंट सुरू करण्यासाठी वापरले जाते:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**४. Microsoft Agent Framework ला तुमच्या स्थानिक मॉडेलकडे निर्देशित करा:**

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

> **टीप:** Foundry Local OpenAI-सुसंगत **Chat Completions** एंडपॉइंट उपलब्ध करून देते. स्थानिक विकास आणि ऑफलाइन वापरासाठी ते वापरा. संपूर्ण **Responses API** वैशिष्ट्यसंचासाठी (स्थिती राखणारी संभाषणे इत्यादी), Azure OpenAI किंवा Microsoft Foundry project वापरा.

## Lesson 8 साठी अतिरिक्त सेटअप (Bing Grounding कार्यप्रवाह)

Lesson 8 मधील सशर्त कार्यप्रवाह नमुना **Grounding with Bing Search**. वापरतो. यासाठी तुमच्या Foundry project शी जोडलेले स्वतंत्र, सशुल्क Bing संसाधन आणि त्या टूलला समर्थन देणारे मॉडेल डिप्लॉयमेंट आवश्यक आहे. प्रोजेक्ट प्रशासकाला संसाधन उपलब्ध करून जोडण्यास सांगा; रोजच्या notebook वापरकर्त्यांना फक्त विद्यमान project कनेक्शन वापरण्याची परवानगी आवश्यक आहे. सध्याच्या सेटअपच्या पायऱ्यांसाठी पहा [Bing Search टूल्ससह grounding agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) .

तुम्ही नमुना चालवणार असाल, तर हे चल `.env` मध्ये सेट करा:

| चल | कुठे मिळेल |
|----------|-----------------|
| `BING_CONNECTION_ID` | तुमच्या Foundry project मध्ये **Connections**, उघडा, Bing Search कनेक्शन निवडा आणि त्याचा पूर्ण project connection ID कॉपी करा. मार्गदर्शकासाठी पहा [Bing Search सेटअप मार्गदर्शक](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## समस्यानिवारण

### “tenant विरुद्ध प्रमाणीकरण अयशस्वी” किंवा AADSTS त्रुटी

प्रोजेक्टची directory तपासा, नंतर `az login --tenant "<tenant-id>"` चालवून त्याची subscription पुन्हा निवडा. तुम्ही `AZURE_TENANT_ID`सेट केले असल्यास, ते जुळले पाहिजे. कोणतीही परस्परसंवादी MFA किंवा संमतीची विनंती पूर्ण करा. त्रुटी कायम राहिल्यास, निदानासाठी विशिष्ट AADSTS कोड वापरा; नवीन directory तयार केल्याने विद्यमान प्रोजेक्टचा प्रवेश मिळत नाही.

### 401 किंवा 403 PermissionDenied

A **401** सामान्यतः याचा अर्थ सेवा टोकन स्वीकारत नाही: साइन-इन, tenant, project endpoint आणि token audience तपासा [तुमचा सेटअप पडताळा](#verify-your-setup). **403** टोकन यशस्वीरीत्या मिळाल्यानंतर आल्यास, साधारणतः साइन-इन केलेल्या principal कडे त्या प्रोजेक्टवर **Foundry User** भूमिका नाही. पुन्हा प्रयत्न करण्यापूर्वी लागू असलेली नियुक्ती, scope आणि बदल लागू होण्यासाठी लागणारा वेळ तपासा. Azure OpenAI मॉडेलला थेट कॉल यशस्वी झाला, म्हणजे Foundry Agent Service चा प्रवेश आहे असे सिद्ध होत नाही.

### टर्मिनल चालते, पण notebook चालत नाही

VS Code मध्ये **Select Kernel** वापरून तुम्ही `requirements.txt`स्थापित केलेले Python environment निवडा. खात्री नसल्यास notebook मधील `import sys; print(sys.executable)` तपासा. स्थानिक टर्मिनल, remote kernel आणि Codespace यांची CLI सत्रे वेगवेगळी असू शकतात. Kernel जिथे चालतो तिथे साइन इन करा, जुन्या shell चलांमुळे `.env`वर मात होत नाही ना ते तपासा, kernel पुन्हा सुरू करा आणि पहिल्या cell पासून पुन्हा चालवा. VS Code Azure खाते `az account show`पेक्षा वेगळे असू शकते; या notebook मध्ये जाणीवपूर्वक नंतरचे खाते वापरले आहे.

वेगळ्या नमुन्यात `DefaultAzureCredential`, [ची credential chain वापरली असल्यास,](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI च्या आधी environment मध्ये कॉन्फिगर केलेला service principal, managed identity किंवा कॅश केलेली VS Code identity निवडू शकते. प्रोजेक्टची भूमिका कोणत्या identity कडे आहे ते तपासा. स्थानिक CLI-आधारित सरावासाठी, अनपेक्षित identity ला परवानग्या देण्याऐवजी `AzureCliCredential` वापरा.

### Windows वर साइन-इन विंडो अयशस्वी होते किंवा दूरस्थपणे उघडत नाही

Windows Web Account Manager (WAM) त्रुटी आल्यास, browser द्वारे साइन-इन करून पाहा: `az config set core.enable_broker_on_windows=false`चालवा, नंतर `az login --tenant "<tenant-id>"`. WAM पुन्हा सुरू करण्यासाठी पर्याय `true` वर सेट करा. Codespaces, SSH किंवा browser नसलेल्या अन्य environment मध्ये `az login --tenant "<tenant-id>" --use-device-code` **remote terminal मध्ये** चालवा आणि दिलेल्या सूचनांचे पालन करा. पहा [परस्परसंवादी Azure CLI साइन-इन](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS वरील SSL प्रमाणपत्र पडताळणी त्रुटी

तुम्ही macOS वापरत असाल आणि अशा प्रकारची त्रुटी आली:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

ही macOS वरील Python ची ज्ञात समस्या आहे; प्रणालीची SSL प्रमाणपत्रे आपोआप विश्वासार्ह म्हणून मानली जात नाहीत. पुढील उपाय क्रमाने करून पाहा:

**पर्याय १: Python ची Install Certificates स्क्रिप्ट चालवा (शिफारस केलेले)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**पर्याय २: स्थापित करा आणि वापरा `truststore`**

```bash
pip install truststore
```

त्यानंतर नेटवर्क कॉल करण्यापूर्वी notebook किंवा script च्या सुरुवातीला पुढील मजकूर जोडा:

```python
import truststore
truststore.inject_into_ssl()
```

## कुठे अडकलात?

हा सेटअप चालवताना काही अडचण आल्यास, आमच्या <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> मध्ये सामील व्हा किंवा <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">समस्या नोंदवा</a>.

## पुढील धडा

आता तुम्ही या अभ्यासक्रमाचा कोड चालवण्यास तयार आहात. AI Agents च्या जगाबद्दल अधिक शिकण्याचा आनंद घ्या! 

[AI Agents आणि Agent वापराच्या उदाहरणांची ओळख](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->