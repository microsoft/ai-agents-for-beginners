# कोर्स सेटअप

## परिचय

इस पाठ में हम देखेंगे कि इस कोर्स के कोड नमूने कैसे चलाएँ।

## अन्य शिक्षार्थियों से जुड़ें और सहायता पाएँ

अपना repo क्लोन करना शुरू करने से पहले, जुड़ें [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) सेटअप में सहायता पाने, कोर्स के बारे में सवाल पूछने या अन्य शिक्षार्थियों से जुड़ने के लिए।

## इस repo को क्लोन या फ़ोर्क करें

शुरू करने के लिए, GitHub Repository को क्लोन या फ़ोर्क करें। इससे कोर्स सामग्री का आपका अपना संस्करण बनेगा, जिसमें आप कोड चला, जाँच और संशोधित कर सकते हैं!

यहाँ दिए गए लिंक पर क्लिक करके <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo को फ़ोर्क करें</a>

अब इस लिंक पर आपके पास कोर्स का अपना फ़ोर्क किया हुआ संस्करण होना चाहिए:

![फ़ोर्क किया हुआ repo](../../../translated_images/hi/forked-repo.33f27ca1901baa6a.webp)

### शैलो क्लोन (वर्कशॉप के लिए सुझाया गया / Codespaces)

  >पूरी रिपॉज़िटरी का आकार बड़ा हो सकता है (~3 GB) जब आप पूरा इतिहास और सभी फ़ाइलें डाउनलोड करते हैं। अगर आप सिर्फ़ वर्कशॉप में शामिल हो रहे हैं या आपको पाठ के कुछ ही फ़ोल्डर चाहिए, तो शैलो क्लोन (या स्पार्स क्लोन) बहुत कम डेटा डाउनलोड करता है।

#### तेज़ शैलो क्लोन — न्यूनतम इतिहास, सभी फ़ाइलें

बदलें `<your-username>` नीचे दिए गए कमांड में अपने फ़ोर्क के URL से (या चाहें तो upstream URL से).

सिर्फ़ नवीनतम कमिट इतिहास क्लोन करने के लिए (छोटा डाउनलोड):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

किसी खास ब्रांच को क्लोन करने के लिए:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### आंशिक (स्पार्स) क्लोन — न्यूनतम blobs और सिर्फ़ चुने हुए फ़ोल्डर

इसमें partial clone और sparse-checkout का उपयोग होता है (इसके लिए Git 2.25+ चाहिए; partial clone समर्थन वाला आधुनिक Git इस्तेमाल करने की सलाह दी जाती है):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

repo फ़ोल्डर में जाएँ:

```bash
cd ai-agents-for-beginners
```

फिर निर्दिष्ट करें कि आपको कौन-से फ़ोल्डर चाहिए (नीचे दिए गए उदाहरण में दो फ़ोल्डर दिखाए गए हैं):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

क्लोन करने और फ़ाइलों की पुष्टि करने के बाद, अगर आपको सिर्फ़ फ़ाइलें चाहिए और जगह खाली करनी है (कोई git इतिहास नहीं)तो repo का मेटाडेटा हटाएँ (💀इसे वापस नहीं किया जा सकता — Git की सारी कार्यक्षमता खो जाएगी):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces का उपयोग (स्थानीय रूप से बड़ी फ़ाइलें डाउनलोड करने से बचने के लिए सुझाया गया)

- इस repo के लिए नया Codespace बनाएँ, इसके ज़रिए [GitHub UI](https://github.com/codespaces).  

- नए बनाए गए Codespace के टर्मिनल में, ऊपर दिए गए शैलो या/स्पार्स क्लोन कमांड में से एक चलाएँ, ताकि सिर्फ़ ज़रूरी पाठ फ़ोल्डर Codespace वर्कस्पेस में आ जाएँ।
- वैकल्पिक: Codespaces के अंदर क्लोन करने के बाद, अतिरिक्त जगह खाली करने के लिए .git हटाएँ (हटाने के कमांड ऊपर देखें).
- ध्यान दें: अगर आप repo को सीधे Codespaces में खोलना चाहते हैं (अतिरिक्त क्लोन बनाए बिना)तो ध्यान रखें कि Codespaces devcontainer परिवेश तैयार करेगा और फिर भी आपकी ज़रूरत से ज़्यादा संसाधन उपलब्ध करा सकता है।

#### सुझाव

- अगर आप बदलाव करना और/कमिट करना चाहते हैं, तो क्लोन URL की जगह हमेशा अपने फ़ोर्क का URL इस्तेमाल करें।
- अगर बाद में आपको और इतिहास या फ़ाइलें चाहिए, तो उन्हें फ़ेच कर सकते हैं या अतिरिक्त फ़ोल्डर शामिल करने के लिए sparse-checkout में बदलाव कर सकते हैं।

## कोड चलाना

इस कोर्स में Jupyter Notebooks की एक शृंखला है, जिन्हें चलाकर आप AI Agents बनाने का व्यावहारिक अनुभव पा सकते हैं।

Foundry नोटबुक **Microsoft Agent Framework (MAF)**. `FoundryChatClient` को अनुरोध भेजते हैं **आपके Foundry प्रोजेक्ट के Responses API**. एजेंट और उसके Python टूल्स कर्नेल में चलते हैं; इसे कॉल करने से `as_agent()` होस्ट किया गया एजेंट प्रकाशित नहीं होता।

नीचे दिए गए निर्देश `*-python-agent-framework.ipynb` नोटबुक पर लागू होते हैं। अन्य Python नमूनों, जिनमें अलग Azure OpenAI और स्थानीय मॉडल वाली नोटबुक शामिल हैं, की अपनी पूर्वापेक्षाएँ हैं।

## आवश्यकताएँ

- Python 3.12+
  - **ध्यान दें**: अगर आपके कंप्यूटर पर Python3.12 इंस्टॉल नहीं है, तो इसे इंस्टॉल करना सुनिश्चित करें। फिर अपना venv बनाने के लिए python3.12 का उपयोग करें, ताकि requirements.txt फ़ाइल से सही संस्करण इंस्टॉल हों।
  
    >उदाहरण

    Python venv डायरेक्टरी बनाएँ:

    ```bash
    python -m venv venv
    ```

    फिर venv परिवेश को सक्रिय करें:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET का उपयोग करने वाले नमूना कोड के लिए, सुनिश्चित करें कि आपने [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) या उसका नया संस्करण इंस्टॉल किया है। फिर अपने इंस्टॉल किए हुए .NET SDK संस्करण की जाँच करें:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — प्रमाणीकरण के लिए आवश्यक। यहाँ से इंस्टॉल करें [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure सदस्यता** — Microsoft Foundry और Microsoft Foundry Agent Service तक पहुँच के लिए।
- **Microsoft Foundry प्रोजेक्ट** — डिप्लॉय किए गए मॉडल वाला प्रोजेक्ट (उदाहरण के लिए, `gpt-5-mini`)। देखें [चरण 1](#step-1-create-a-microsoft-foundry-project) नीचे।

हमने इस repo की रूट डायरेक्टरी में एक `requirements.txt` फ़ाइल शामिल की है, जिसमें कोड नमूने चलाने के लिए ज़रूरी सभी Python पैकेज हैं।

आप repo की रूट डायरेक्टरी में टर्मिनल से यह कमांड चलाकर उन्हें इंस्टॉल कर सकते हैं:

```bash
pip install -r requirements.txt
```

टकराव और समस्याओं से बचने के लिए, हम Python वर्चुअल एनवायरनमेंट बनाने की सलाह देते हैं।

## VSCode सेटअप करें

सुनिश्चित करें कि VSCode में Python का सही संस्करण इस्तेमाल हो रहा है।

![छवि](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry और Microsoft Foundry Agent Service सेट अप करें

### चरण 1: Microsoft Foundry प्रोजेक्ट बनाएँ

नोटबुक चलाने के लिए आपको डिप्लॉय किए गए मॉडल वाला Microsoft Foundry **प्रोजेक्ट** चाहिए। अगर आपके पास पहले से किसी प्रोजेक्ट की पहुँच है, तो चरण 2 पर जाएँ। अन्यथा, Microsoft Foundry के मौजूदा अनुभव में प्रोजेक्ट बनाएँ; hub की आवश्यकता नहीं है।

1. यहाँ जाएँ [ai.azure.com](https://ai.azure.com) और अपने Azure खाते से साइन इन करें।
2. चुनें **प्रोजेक्ट बनाएँ** और अपना प्रोजेक्ट बनाने के लिए दिए गए निर्देशों का पालन करें।
3. प्रोजेक्ट में जाएँ **Build** → **Models**, किसी समर्थित मॉडल को चुनें और डिप्लॉय करें।

### चरण 2: अपने प्रोजेक्ट का Endpoint और मॉडल डिप्लॉयमेंट का नाम प्राप्त करें

Microsoft Foundry पोर्टल में अपने प्रोजेक्ट से:

- **प्रोजेक्ट Endpoint** — यहाँ जाएँ **Overview** पेज पर और endpoint URL कॉपी करें।

![प्रोजेक्ट कनेक्शन स्ट्रिंग](../../../translated_images/hi/project-endpoint.8cf04c9975bbfbf1.webp)

- **मॉडल डिप्लॉयमेंट का नाम** — यहाँ जाएँ **Build** → **Models**, अपना डिप्लॉय किया हुआ मॉडल चुनें और उसका डिप्लॉयमेंट नाम नोट करें।

### चरण 3: Azure में साइन इन करें `az login`

टर्मिनल में `az login` चलाएँ **उस मशीन पर या Codespace में जहाँ आपका Jupyter कर्नेल चलता है**. चरण 1 वाले प्रोजेक्ट की सदस्यता चुनें।

#### व्यक्तिगत Microsoft खाते

व्यक्तिगत Microsoft खाता (जैसे `@hotmail.com` या `@outlook.com`) Azure की मुफ़्त या भुगतान के आधार पर उपयोग वाली सदस्यता के साथ इन नोटबुक का उपयोग कर सकता है। आपको **नहीं** काम या स्कूल के खाते या नए tenant की ज़रूरत नहीं है। आपकी सदस्यता पहले से ही Microsoft Entra tenant से जुड़ी है, जिसे अक्सर **Default Directory**. कहा जाता है। आपको फिर भी उपलब्ध मॉडल डिप्लॉयमेंट और कोटा चाहिए; मॉडल कॉल पर शुल्क लग सकता है।

Azure पोर्टल में, उस डायरेक्टरी पर स्विच करें जिसमें आपकी सदस्यता है और यह कॉपी करें **Microsoft Entra ID → Overview → Tenant ID**. अगर CLI में पहले से सही सदस्यता चुनी हुई है, तो `az account show --query tenantId -o tsv` वही ID देता है। नीचे दिए गए placeholders बदलें (कोणीय कोष्ठकों सहित):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **क्यों `az login`?** ये नोटबुक `AzureCliCredential` का उपयोग करती हैं, इसलिए ये आपके चुने हुए CLI पहचान का उपयोग करती हैं, न कि आपके editor में कैश किए गए किसी दूसरे खाते का। मॉडल API key की ज़रूरत नहीं है। आम तौर पर आपको **नहीं** देना होता है `--scope`: SDK सेवा के लिए token का अनुरोध करता है। अगर CLI आपसे Foundry audience के लिए दोबारा साइन इन करने को कहे, तो इसका इस्तेमाल करें `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`। `https://` prefix को बनाए रखें।

#### शिक्षार्थी को प्रोजेक्ट तक पहुँच दें

किसी मौजूदा डिप्लॉयमेंट के साथ इन नोटबुक को चलाने के लिए, यह भूमिका इस्तेमाल करें **Foundry User** (जिसे पहले **Azure AI User**) कहा जाता था, **Foundry प्रोजेक्ट पर**, या उसके पैरेंट संसाधन से मिली समान data-plane अनुमतियाँ। यह भूमिका प्रोजेक्ट पर inference करने और एजेंट बनाने की सुविधा देती है। Azure संसाधन को देखने या प्रबंधित करने की अनुमति से अपने आप data-plane की पहुँच नहीं मिलती। चरण 1 में प्रोजेक्ट बनाना और मॉडल डिप्लॉय करना अलग प्रशासनिक कार्य हैं।

प्रोजेक्ट के **एक्सेस नियंत्रण (IAM)**, में, भूमिका जोड़ने से पहले शिक्षार्थी की पहुँच जाँचें। ज़रूरत पड़ने पर, उस scope पर भूमिका देने की अनुमति रखने वाले व्यक्ति से कहें (उदाहरण के लिए, **Owner** से) कि वह यह कमांड चलाए। शिक्षार्थी का **प्रोजेक्ट के tenant में मौजूद user object ID**, इस्तेमाल करें, ईमेल, tenant ID या सदस्यता ID नहीं। साइन इन करने के बाद शिक्षार्थी इसे प्राप्त कर सकता है `az ad signed-in-user show --query id -o tsv`। प्रोजेक्ट की पूरी Azure **resource ID** (कॉपी करें, जिसका अंत `/accounts/<account>/projects/<project>`) पर होता है; यह **नहीं** HTTPS endpoint है।

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

यह स्थिर role ID है, जिसकी सिफ़ारिश यहाँ की गई है [Microsoft Learn: Foundry के लिए भूमिका-आधारित अभिगम नियंत्रण](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)। नई भूमिका लागू होने में कुछ मिनट लग सकते हैं।

### चरण 4: अपनी `.env` फ़ाइल बनाएँ

उदाहरण फ़ाइल कॉपी करें:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

खोलें `.env` और इन दो मानों को भरें:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| वेरिएबल | यह कहाँ मिलेगा |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry पोर्टल → आपका प्रोजेक्ट → **Overview** पेज |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry पोर्टल → **Build** → **Models** → आपके डिप्लॉय किए गए मॉडल का डिप्लॉयमेंट नाम |
| `AZURE_TENANT_ID` (वैकल्पिक) | token अनुरोधों को प्रोजेक्ट की डायरेक्टरी तक सीमित करने के लिए, इसे चरण 3 के tenant ID पर सेट करें। सक्रिय CLI डायरेक्टरी इस्तेमाल करने के लिए इसे सेट न करें। |

ज़्यादातर पाठों के लिए इतना काफ़ी है! नोटबुक आपके `az login` सेशन के ज़रिए अपने आप प्रमाणीकरण करेंगी।

### चरण 5: Python Dependencies इंस्टॉल करें

```bash
pip install -r requirements.txt
```

इसे पहले बनाए गए वर्चुअल एनवायरनमेंट में चलाएँ, फिर उस एनवायरनमेंट को नोटबुक के Jupyter कर्नेल के रूप में चुनें।

### अपने सेटअप की पुष्टि करें

- [ ] चलाएँ `az account show` कर्नेल के एनवायरनमेंट में। जाँचें कि `tenantId` और सदस्यता `id` Azure पोर्टल में Foundry प्रोजेक्ट के लिए दिखाई गई डायरेक्टरी और सदस्यता से मेल खाते हैं।
- [ ] चलाएँ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`। टाइमस्टैम्प का मतलब है कि Entra ने Foundry token जारी किया है; इस क्वेरी से token प्रिंट नहीं होता। यह **नहीं** प्रोजेक्ट की अनुमतियों की जाँच करता।
- [ ] उस सदस्यता का Foundry संसाधन और प्रोजेक्ट खोलें। उसके **Overview → Project endpoint** की तुलना `AZURE_AI_PROJECT_ENDPOINT` से करें, जो आपके `.env`में है; इसमें खाते का hostname और `/api/projects/<project-name>`भी शामिल करें। उसी प्रोजेक्ट में डिप्लॉयमेंट का नाम जाँचें। सिर्फ़ URL से सदस्यता या tenant की पहचान नहीं होती।
- [ ] इसके बाद `az login`, `az account set` या किसी `.env` बदलाव के बाद, Jupyter कर्नेल को रीस्टार्ट करें और फिर नोटबुक को पहले सेल से चलाएँ। शुरुआती जाँच configuration और token प्राप्ति की पुष्टि करती है; एजेंट को पहली बार चलाने से सेवा तक पहुँच जाँची जाती है। सहायता माँगते समय token या खाते का ऐसा आउटपुट साझा न करें जिसमें से संवेदनशील जानकारी हटाई न गई हो।

## वैकल्पिक सेटअप: Foundry IQ (Azure AI Search; पाठ 5 और 16)

पाठ 5 और 16 में डिफ़ॉल्ट रूप से **इन-मेमरी नॉलेज बेस** का उपयोग होता है। पाठ 5 किसी Search सेवा से संपर्क नहीं करता। पाठ 16 किसी मौजूदा इंडेक्स का उपयोग तभी करता है जब **दोनों** `AZURE_SEARCH_SERVICE_ENDPOINT` और `AZURE_SEARCH_API_KEY` सेट हों। यह सिर्फ़ इंडेक्स से क्वेरी करता है, इसलिए **क्वेरी key**, का उपयोग करें, admin key का नहीं। देखें [पाठ 16 की पूर्वापेक्षाएँ](../16-deploying-scalable-agents/README.md#prerequisites) इंडेक्स फ़ील्ड के लिए।

नीचे दिए गए RBAC चरण अलग इंडेक्स-निर्माण गाइड और आपके अपने कोड पर लागू होते हैं। पाठ की नोटबुक के लिए इन्हें छोड़ दें; इनसे पाठ 16 में keyless Search चालू नहीं होता।

1. **भूमिका-आधारित पहुँच सक्षम करें** अपनी Search सेवा पर:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **अपने लिए ज़रूरी भूमिकाएँ असाइन करें** (बनाने/इंडेक्स लोड करने और क्वेरी करने के लिए):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **endpoint जोड़ें** अपनी `.env` फ़ाइल में:

| वेरिएबल | यह कहाँ मिलेगा |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure पोर्टल → आपका **Azure AI Search** संसाधन → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | वैकल्पिक पाठ 16 इंटिग्रेशन के लिए: Azure पोर्टल → आपकी Search सेवा → **Settings** → **Keys** → **Manage query keys** |

> **keyless क्यों?** Admin keys आपकी Search सेवा को पूरी तरह लिखने की अनुमति देती हैं और इनके लीक होने का ख़तरा `.env` फ़ाइलों से रहता है। RBAC के साथ, आपकी `az login` पहचान का उपयोग होता है — वही keyless Entra ID तरीका, जिसका उपयोग कोर्स की नोटबुक करती हैं (के ज़रिए `AzureCliCredential` / `DefaultAzureCredential`)। देखें [भूमिकाओं का उपयोग करके Azure AI Search से कनेक्ट करें](https://learn.microsoft.com/azure/search/search-security-rbac).

देखें [Azure AI Search सेटअप गाइड](./AzureSearch.md) Python और .NET में पूरे इंडेक्स-निर्माण नमूनों के लिए।

## उन नोटबुक के लिए अतिरिक्त सेटअप जो सीधे Azure OpenAI को कॉल करती हैं

पाठ 2 में Azure OpenAI का संस्करण और पाठ 6 की system-message नोटबुक **Azure OpenAI** को Foundry प्रोजेक्ट के माध्यम से जाने के बजाय सीधे कॉल करते हैं। नीचे दिए गए वेरिएबल केवल उनका उपयोग करने वाले नमूनों के लिए सेट करें; इनकी आवश्यकता नहीं है `*-python-agent-framework.ipynb`.

| वेरिएबल | इसे कहाँ खोजें |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure पोर्टल → आपका **Azure OpenAI** संसाधन → **Keys and Endpoint** → Endpoint (उदाहरण के लिए `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | आपके डिप्लॉय किए गए मॉडल का नाम (उदाहरण के लिए `gpt-5-mini`) जो Responses API का समर्थन करता हो |
| `AZURE_OPENAI_API_KEY` | वैकल्पिक — केवल तभी जब आप इसके बजाय key-based ऑथेंटिकेशन का उपयोग करें `az login` / Entra ID |

> Responses API स्थिर `/openai/v1/` एंडपॉइंट का उपयोग करता है, इसलिए किसी `api-version` की आवश्यकता नहीं है। इससे साइन इन करें `az login` ताकि keyless Entra ID ऑथेंटिकेशन का उपयोग किया जा सके।

## वैकल्पिक प्रदाता: MiniMax (OpenAI-संगत)

[MiniMax](https://platform.minimaxi.com/) बड़े संदर्भ वाले मॉडल प्रदान करता है (204K टोकन तक) एक OpenAI-संगत API के माध्यम से। चूँकि Microsoft Agent Framework का `OpenAIChatClient` किसी भी OpenAI-संगत एंडपॉइंट के साथ काम करता है, इसलिए आप उन पाठों में MiniMax को सीधे विकल्प के रूप में उपयोग कर सकते हैं जो इसका उपयोग करते हैं `OpenAIChatClient`.

इन वेरिएबल को अपनी `.env` फ़ाइल में जोड़ें:

| वेरिएबल | इसे कहाँ खोजें |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | उपयोग करें `https://api.minimax.io/v1` (डिफ़ॉल्ट मान) |
| `MINIMAX_MODEL_ID` | उपयोग किए जाने वाले मॉडल का नाम (उदाहरण के लिए, `MiniMax-M3`) |

**उदाहरण मॉडल**: `MiniMax-M3` (अनुशंसित), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (तेज़ जवाब)। मॉडल के नाम और उपलब्धता समय के साथ बदल सकते हैं, और किसी मॉडल की उपलब्धता आपके खाते पर निर्भर हो सकती है।

वे कोड नमूने जो इसका उपयोग करते हैं `OpenAIChatClient` (उदाहरण के लिए, पाठ 14 का होटल बुकिंग वर्कफ़्लो) आपके MiniMax कॉन्फ़िगरेशन को अपने आप पहचानकर उसका उपयोग करेंगे जब `MINIMAX_API_KEY` सेट हो।

## वैकल्पिक प्रदाता: Novita AI (OpenAI-संगत)

[Novita AI](https://novita.ai/llm-api) ओपन-सोर्स और अत्याधुनिक LLM के लिए OpenAI-संगत API प्रदान करता है (DeepSeek, Llama, Qwen और अन्य)। चूँकि Microsoft Agent Framework का `OpenAIChatClient` किसी भी OpenAI-संगत एंडपॉइंट के साथ काम करता है, इसलिए आप Novita AI को Azure OpenAI या OpenAI के सीधे विकल्प के रूप में उपयोग कर सकते हैं।

इन वेरिएबल को अपनी `.env` फ़ाइल में जोड़ें:

| वेरिएबल | इसे कहाँ खोजें |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | उपयोग करें `https://api.novita.ai/openai/v1` (डिफ़ॉल्ट मान) |
| `NOVITA_MODEL_ID` | उपयोग किए जाने वाले मॉडल का नाम (उदाहरण के लिए, `moonshotai/kimi-k3`) |

**उदाहरण मॉडल**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`। Novita AI कई अन्य ओपन-सोर्स मॉडल परिवार भी होस्ट करता है (Llama, Qwen, GLM और अन्य) — उपलब्ध मॉडलों और उनके मॉडल ID की मौजूदा सूची के लिए देखें [Novita AI मॉडल लाइब्रेरी](https://novita.ai/llm-api) ।

मौजूदा नमूने अपने आप इनका उपयोग नहीं करते `NOVITA_*` वेरिएबल का। Novita AI का उपयोग करने के लिए, ये मान स्पष्ट रूप से दें जब आप बना रहे हों `OpenAIChatClient` उस नमूने में जिसे आप चला रहे हैं।

## वैकल्पिक प्रदाता: Foundry Local (डिवाइस पर मॉडल चलाएँ)

[Foundry Local](https://foundrylocal.ai) एक हल्का रनटाइम है जो भाषा मॉडल डाउनलोड, प्रबंधित और सर्व करता है **पूरी तरह आपकी अपनी मशीन पर** एक OpenAI-संगत API के माध्यम से — क्लाउड की आवश्यकता नहीं है।

चूँकि Microsoft Agent Framework का `OpenAIChatClient` किसी भी OpenAI-संगत एंडपॉइंट के साथ काम करता है, इसलिए Foundry Local, Azure OpenAI का सीधा स्थानीय विकल्प है।

**1. Foundry Local इंस्टॉल करें**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. एक मॉडल डाउनलोड करें और चलाएँ** (इससे स्थानीय सेवा भी शुरू हो जाती है):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK इंस्टॉल करें** जिसका उपयोग मॉडल लोड करने और स्थानीय एंडपॉइंट शुरू करने के लिए होता है:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework को अपने स्थानीय मॉडल की ओर निर्देशित करें:**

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

> **नोट:** Foundry Local एक OpenAI-संगत **Chat Completions** एंडपॉइंट उपलब्ध कराता है। स्थानीय विकास और ऑफ़लाइन उपयोग के लिए इसका उपयोग करें। पूर्ण **Responses API** सुविधाओं के लिए (स्टेटफुल बातचीत आदि), Azure OpenAI या Microsoft Foundry प्रोजेक्ट का उपयोग करें।

## पाठ 8 के लिए अतिरिक्त सेटअप (Bing Grounding वर्कफ़्लो)

पाठ 8 में सशर्त वर्कफ़्लो का नमूना उपयोग करता है **Grounding with Bing Search**. इसके लिए आपके Foundry प्रोजेक्ट से जुड़ा एक अलग, सशुल्क Bing संसाधन और टूल का समर्थन करने वाला मॉडल डिप्लॉयमेंट आवश्यक है। प्रोजेक्ट व्यवस्थापक से संसाधन प्रावधान और कनेक्ट करने के लिए कहें; नियमित नोटबुक उपयोगकर्ताओं को केवल मौजूदा प्रोजेक्ट कनेक्शन का उपयोग करने की अनुमति चाहिए। देखें [Bing Search टूल के साथ एजेंटों की ग्राउंडिंग](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) मौजूदा सेटअप चरणों के लिए।

इस वेरिएबल को इसमें सेट करें `.env` यदि आप नमूना चलाने की योजना बना रहे हैं:

| वेरिएबल | इसे कहाँ खोजें |
|----------|-----------------|
| `BING_CONNECTION_ID` | अपने Foundry प्रोजेक्ट में खोलें **Connections**, Bing Search कनेक्शन चुनें और उसका पूरा प्रोजेक्ट कनेक्शन ID कॉपी करें। देखें [Bing Search सेटअप गाइड](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## समस्या निवारण

### “Authentication failed against tenant” या AADSTS त्रुटियाँ

प्रोजेक्ट की डायरेक्टरी जाँचें, फिर चलाएँ `az login --tenant "<tenant-id>"` और उसका सब्सक्रिप्शन फिर से चुनें। यदि आपने सेट किया है `AZURE_TENANT_ID`, तो उसका मिलान होना चाहिए। किसी भी इंटरैक्टिव MFA या सहमति प्रॉम्प्ट को पूरा करें। यदि त्रुटि बनी रहती है, तो निदान के लिए विशिष्ट AADSTS कोड का उपयोग करें; नई डायरेक्टरी बनाने से मौजूदा प्रोजेक्ट तक पहुँच नहीं मिलती।

### 401 या 403 PermissionDenied

एक **401** का आमतौर पर मतलब है कि सेवा ने टोकन स्वीकार नहीं किया: साइन-इन, टेनेंट, प्रोजेक्ट एंडपॉइंट और टोकन ऑडियंस की जाँच करें [अपना सेटअप सत्यापित करें](#verify-your-setup)में। एक **403** सफलतापूर्वक टोकन प्राप्त होने के बाद आमतौर पर इसका मतलब है कि साइन-इन किए गए प्रिंसिपल के पास **Foundry User** की उस प्रोजेक्ट पर भूमिका नहीं है। पुनः प्रयास करने से पहले प्रभावी असाइनमेंट, स्कोप और प्रसार समय जाँचें। सफल सीधा Azure OpenAI मॉडल कॉल Foundry Agent Service तक पहुँच का प्रमाण नहीं है।

### टर्मिनल काम करता है लेकिन नोटबुक नहीं

VS Code में उपयोग करें **Select Kernel** उस Python वातावरण को चुनने के लिए जहाँ आपने इंस्टॉल किया था `requirements.txt`। यदि निश्चित नहीं हैं, तो जाँचें `import sys; print(sys.executable)` नोटबुक में। स्थानीय टर्मिनल, रिमोट कर्नेल और Codespace में अलग-अलग CLI सत्र हो सकते हैं। जहाँ कर्नेल चलता है वहाँ साइन इन करें, पुराने शेल वेरिएबल की जाँच करें जो इसे ओवरराइड करते हों `.env`, कर्नेल रीस्टार्ट करें और पहले सेल से दोबारा चलाएँ। VS Code Azure खाता इससे अलग हो सकता है `az account show`; ये नोटबुक जानबूझकर बाद वाले का उपयोग करती हैं।

यदि कोई दूसरा नमूना इसका उपयोग करता है `DefaultAzureCredential`, [उसकी क्रेडेंशियल चेन](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI से पहले वातावरण में कॉन्फ़िगर किया गया सेवा प्रिंसिपल, प्रबंधित पहचान या कैश की गई VS Code पहचान चुन सकती है। जाँचें कि किस पहचान के पास प्रोजेक्ट भूमिका है। स्थानीय CLI-आधारित अभ्यास के लिए उपयोग करें `AzureCliCredential` किसी अनपेक्षित पहचान को अनुमतियाँ देने के बजाय।

### Windows पर साइन-इन विंडो विफल होती है या रिमोट रूप से नहीं खुलती

Windows Web Account Manager (WAM) त्रुटि के लिए, ब्राउज़र साइन-इन आज़माएँ: चलाएँ `az config set core.enable_broker_on_windows=false`, फिर `az login --tenant "<tenant-id>"`। WAM बहाल करने के लिए विकल्प को वापस सेट करें `true` पर। Codespaces, SSH या बिना ब्राउज़र वाले किसी अन्य वातावरण के लिए चलाएँ `az login --tenant "<tenant-id>" --use-device-code` **रिमोट टर्मिनल में** और उसके निर्देशों का पालन करें। देखें [इंटरैक्टिव Azure CLI साइन-इन](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS पर SSL प्रमाणपत्र सत्यापन त्रुटियाँ

यदि आप macOS पर हैं और इस तरह की त्रुटि आती है:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

यह macOS पर Python की एक ज्ञात समस्या है जिसमें सिस्टम SSL प्रमाणपत्रों पर अपने आप भरोसा नहीं किया जाता। नीचे दिए गए समाधान क्रम से आज़माएँ:

**विकल्प 1: Python की Install Certificates स्क्रिप्ट चलाएँ (अनुशंसित)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**विकल्प 2: इंस्टॉल करें और उपयोग करें `truststore`**

```bash
pip install truststore
```

फिर कोई भी नेटवर्क कॉल करने से पहले अपनी नोटबुक या स्क्रिप्ट के शीर्ष पर निम्नलिखित जोड़ें:

```python
import truststore
truststore.inject_into_ssl()
```

## कहीं अटक गए हैं?

यदि यह सेटअप चलाने में कोई समस्या आती है, तो हमारे <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> से जुड़ें या <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">एक इश्यू बनाएँ</a>.

## अगला पाठ

अब आप इस पाठ्यक्रम का कोड चलाने के लिए तैयार हैं। AI एजेंटों की दुनिया के बारे में और सीखने का आनंद लें! 

[AI एजेंटों और उनके उपयोग के मामलों का परिचय](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->