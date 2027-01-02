# कोर्स सेटअप

## परिचय

इस पाठ में बताया जाएगा कि इस कोर्स के कोड नमूनों को कैसे चलाया जाए।

## अन्य शिक्षार्थियों से जुड़ें और सहायता पाएँ

अपना repo क्लोन करना शुरू करने से पहले, जुड़ें [AI Agents For Beginners Discord चैनल से](https://aka.ms/ai-agents/discord) सेटअप में सहायता पाने, कोर्स के बारे में कोई भी सवाल पूछने या अन्य शिक्षार्थियों से जुड़ने के लिए।

## इस repo को क्लोन या फ़ोर्क करें

शुरू करने के लिए, कृपया GitHub Repository को क्लोन या फ़ोर्क करें। इससे कोर्स सामग्री का आपका अपना संस्करण बनेगा, जिसे आप चला, जाँच और संशोधित कर सकते हैं!

यह लिंक पर क्लिक करके किया जा सकता है <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">repo फ़ोर्क करें</a>

अब आपके पास इस कोर्स का अपना फ़ोर्क किया हुआ संस्करण इस लिंक पर होना चाहिए:

![फ़ोर्क किया हुआ repo](../../../translated_images/hi/forked-repo.33f27ca1901baa6a.webp)

### शैलो क्लोन (वर्कशॉप के लिए अनुशंसित / Codespaces)

  >पूरा रिपॉज़िटरी आकार में बड़ा हो सकता है (~3 GB) जब आप पूरा इतिहास और सभी फ़ाइलें डाउनलोड करते हैं। यदि आप केवल वर्कशॉप में भाग ले रहे हैं या आपको केवल कुछ पाठ फ़ोल्डर चाहिए, तो शैलो क्लोन (या स्पार्स क्लोन) से बहुत कम डाउनलोड होता है।

#### तेज़ शैलो क्लोन — न्यूनतम इतिहास, सभी फ़ाइलें

नीचे दिए गए कमांड में `<your-username>` को अपने फ़ोर्क के URL से बदलें (या, यदि आप चाहें, तो अपस्ट्रीम URL से).

केवल नवीनतम कमिट इतिहास क्लोन करने के लिए (छोटा डाउनलोड):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

किसी विशिष्ट ब्रांच को क्लोन करने के लिए:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### आंशिक (स्पार्स) क्लोन — न्यूनतम ब्लॉब और केवल चुने हुए फ़ोल्डर

इसमें आंशिक क्लोन और स्पार्स-चेकआउट का उपयोग होता है (इसके लिए Git 2.25+ आवश्यक है; आंशिक क्लोन समर्थन वाला आधुनिक Git अनुशंसित है):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

रिपो फ़ोल्डर में जाएँ:

```bash
cd ai-agents-for-beginners
```

फिर बताएँ कि आपको कौन-से फ़ोल्डर चाहिए (नीचे दिए गए उदाहरण में दो फ़ोल्डर दिखाए गए हैं):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

क्लोन करने और फ़ाइलों की पुष्टि करने के बाद, यदि आपको केवल फ़ाइलें चाहिए और जगह खाली करनी है (कोई git इतिहास नहीं)तो कृपया रिपॉज़िटरी मेटाडेटा हटा दें (💀इसे पूर्ववत नहीं किया जा सकता — आप Git की सभी सुविधाएँ खो देंगे):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces का उपयोग करना (स्थानीय रूप से बड़ी फ़ाइलें डाउनलोड करने से बचने के लिए अनुशंसित)

- इस रिपो के लिए नया Codespace बनाएँ, इसके लिए जाएँ [GitHub UI](https://github.com/codespaces).  

- नए बनाए गए Codespace के टर्मिनल में, ऊपर दिए गए शैलो में से कोई एक चलाएँ/Codespace वर्कस्पेस में केवल वे पाठ फ़ोल्डर लाने के लिए जिनकी आपको ज़रूरत है।
- वैकल्पिक: Codespaces के अंदर क्लोन करने के बाद, अतिरिक्त जगह खाली करने के लिए .git हटाएँ (हटाने के कमांड ऊपर देखें).
- ध्यान दें: यदि आप रिपो को सीधे Codespaces में खोलना पसंद करते हैं (अतिरिक्त क्लोन के बिना)तो ध्यान रखें कि Codespaces devcontainer परिवेश बनाएगा और फिर भी आपकी ज़रूरत से अधिक संसाधन उपलब्ध करा सकता है।

#### सुझाव

- यदि आप संपादन करना चाहते हैं, तो क्लोन URL को हमेशा अपने फ़ोर्क के URL से बदलें/और कमिट करें।
- यदि बाद में आपको अधिक इतिहास या फ़ाइलों की ज़रूरत हो, तो आप उन्हें फ़ेच कर सकते हैं या अतिरिक्त फ़ोल्डर शामिल करने के लिए sparse-checkout समायोजित कर सकते हैं।

## कोड चलाना

इस कोर्स में Jupyter Notebooks की एक श्रृंखला है, जिन्हें चलाकर आप AI Agents बनाने का व्यावहारिक अनुभव प्राप्त कर सकते हैं।

Foundry नोटबुक में **Microsoft Agent Framework (MAF)**. `FoundryChatClient` आपके Foundry प्रोजेक्ट के **Responses API को अनुरोध भेजता है**. एजेंट और उसके Python टूल कर्नल में चलते हैं; कॉल करने से `as_agent()` होस्ट किया गया एजेंट प्रकाशित नहीं होता।

नीचे दिए गए निर्देश लागू होते हैं `*-python-agent-framework.ipynb` नोटबुक पर। अलग Azure OpenAI और स्थानीय-मॉडल नोटबुक समेत Python के अन्य नमूनों की अपनी पूर्वापेक्षाएँ हैं।

## आवश्यकताएँ

- Python 3.12+
  - **ध्यान दें**: यदि आपके पास Python3.12 इंस्टॉल नहीं है, तो इसे इंस्टॉल करना सुनिश्चित करें। फिर अपना venv बनाने के लिए python3.12 का उपयोग करें, ताकि requirements.txt फ़ाइल से सही संस्करण इंस्टॉल हों।
  
    >उदाहरण

    Python venv डायरेक्टरी बनाएँ:

    ```bash
    python -m venv venv
    ```

    इसके बाद, venv परिवेश सक्रिय करें:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET का उपयोग करने वाले कोड नमूनों के लिए, इसे इंस्टॉल करना सुनिश्चित करें [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) या इससे नया संस्करण। फिर, इंस्टॉल किए गए .NET SDK संस्करण की जाँच करें:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — प्रमाणीकरण के लिए आवश्यक। यहाँ से इंस्टॉल करें [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure सदस्यता** — Microsoft Foundry और Microsoft Foundry Agent Service तक पहुँच के लिए।
- **Microsoft Foundry प्रोजेक्ट** — डिप्लॉय किए गए मॉडल वाला प्रोजेक्ट (जैसे, `gpt-5-mini`)। देखें [चरण 1](#step-1-create-a-microsoft-foundry-project) नीचे।

हमने इस रिपॉज़िटरी के रूट में एक `requirements.txt` फ़ाइल शामिल की है, जिसमें कोड नमूने चलाने के लिए आवश्यक सभी Python पैकेज हैं।

आप रिपॉज़िटरी के रूट पर टर्मिनल में निम्न कमांड चलाकर उन्हें इंस्टॉल कर सकते हैं:

```bash
pip install -r requirements.txt
```

हम टकराव और समस्याओं से बचने के लिए Python वर्चुअल परिवेश बनाने की अनुशंसा करते हैं।

## VSCode सेटअप करें

सुनिश्चित करें कि आप VSCode में Python का सही संस्करण इस्तेमाल कर रहे हैं।

![छवि](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry और Microsoft Foundry Agent Service सेट अप करें

### चरण 1: Microsoft Foundry प्रोजेक्ट बनाएँ

नोटबुक चलाने के लिए आपको डिप्लॉय किए गए मॉडल वाला Microsoft Foundry **प्रोजेक्ट** चाहिए। यदि आपके पास पहले से किसी एक तक पहुँच है, तो चरण 2 पर जाएँ। अन्यथा, मौजूदा Microsoft Foundry अनुभव में प्रोजेक्ट बनाएँ; हब की आवश्यकता नहीं है।

1. यहाँ जाएँ [ai.azure.com](https://ai.azure.com) और अपने Azure खाते से साइन इन करें।
2. चुनें **प्रोजेक्ट बनाएँ** और अपना प्रोजेक्ट बनाने के लिए दिए गए निर्देशों का पालन करें।
3. प्रोजेक्ट में जाएँ **बनाएँ** → **मॉडल**, फिर समर्थित मॉडल चुनकर उसे डिप्लॉय करें।

### चरण 2: अपने प्रोजेक्ट का एंडपॉइंट और मॉडल डिप्लॉयमेंट नाम प्राप्त करें

Microsoft Foundry पोर्टल में अपने प्रोजेक्ट से:

- **प्रोजेक्ट एंडपॉइंट** — यहाँ जाएँ **अवलोकन** पृष्ठ पर और एंडपॉइंट URL कॉपी करें।

![प्रोजेक्ट कनेक्शन स्ट्रिंग](../../../translated_images/hi/project-endpoint.8cf04c9975bbfbf1.webp)

- **मॉडल डिप्लॉयमेंट नाम** — यहाँ जाएँ **बनाएँ** → **मॉडल**, फिर अपना डिप्लॉय किया गया मॉडल चुनें और उसका डिप्लॉयमेंट नाम नोट करें।

### चरण 3: Azure में साइन इन करें `az login`

चलाएँ `az login` टर्मिनल में **उस मशीन या Codespace पर जहाँ आपका Jupyter कर्नल चलता है**. चरण 1 में बनाए गए प्रोजेक्ट वाली सदस्यता चुनें।

#### व्यक्तिगत Microsoft खाते

एक व्यक्तिगत Microsoft खाता (जैसे `@hotmail.com` या `@outlook.com`) Azure की निःशुल्क या पे-एज़-यू-गो सदस्यता के साथ इन नोटबुक का उपयोग कर सकता है। आपको **नहीं** किसी कार्यस्थल या स्कूल के खाते अथवा नए टेनेंट की ज़रूरत है। आपकी सदस्यता पहले से ही Microsoft Entra टेनेंट से जुड़ी होती है, जिसे अक्सर **डिफ़ॉल्ट डायरेक्टरी**. कहा जाता है। आपको फिर भी उपलब्ध मॉडल डिप्लॉयमेंट और कोटा चाहिए; मॉडल कॉल पर शुल्क लग सकता है।

Azure पोर्टल में, अपनी सदस्यता वाली डायरेक्टरी पर स्विच करें और कॉपी करें **Microsoft Entra ID → अवलोकन → टेनेंट ID**. यदि CLI में पहले से सही सदस्यता चुनी हुई है, तो `az account show --query tenantId -o tsv` वही ID देता है। नीचे दिए गए प्लेसहोल्डर बदलें (कोणीय कोष्ठकों सहित):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **क्यों `az login`?** ये नोटबुक उपयोग करती हैं `AzureCliCredential` इसलिए वे आपके चुने हुए CLI पहचान का उपयोग करती हैं, न कि आपके एडिटर में कैश किए गए किसी दूसरे खाते का। मॉडल API कुंजी आवश्यक नहीं है। सामान्यतः आप **नहीं** भेजते `--scope`हैं: SDK सेवा के लिए टोकन माँगता है। यदि CLI स्पष्ट रूप से आपसे Foundry ऑडियंस के लिए दोबारा साइन इन करने को कहे, तो उपयोग करें `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`। `https://` उपसर्ग बनाए रखें।

#### शिक्षार्थी को प्रोजेक्ट तक पहुँच दें

मौजूदा डिप्लॉयमेंट के लिए इन नोटबुक को चलाने हेतु, उपयोग करें **Foundry User** (जिसे पहले कहा जाता था **Azure AI User**) भूमिका **Foundry प्रोजेक्ट पर**, या उसकी मूल संसाधन से मिली समान डेटा-प्लेन अनुमतियाँ। यह भूमिका प्रोजेक्ट पर अनुमान लगाने और एजेंट बनाने का समर्थन करती है। Azure संसाधन को देखने या प्रबंधित करने की अनुमति से अपने-आप डेटा-प्लेन तक पहुँच नहीं मिलती। चरण 1 में प्रोजेक्ट बनाना और मॉडल डिप्लॉय करना अलग प्रशासनिक कार्य हैं।

प्रोजेक्ट के **पहुँच नियंत्रण (IAM में)**, भूमिका जोड़ने से पहले शिक्षार्थी की पहुँच जाँचें। ज़रूरत पड़ने पर, उस दायरे में भूमिकाएँ निर्धारित करने की अनुमति वाले किसी व्यक्ति से पूछें (उदाहरण के लिए, **Owner** से) निम्न कमांड चलाने के लिए। शिक्षार्थी का **प्रोजेक्ट के टेनेंट में उपयोगकर्ता ऑब्जेक्ट ID**, इस्तेमाल करें, उनका ईमेल, टेनेंट ID या सदस्यता ID नहीं। साइन इन करने के बाद शिक्षार्थी इसे प्राप्त कर सकता है `az ad signed-in-user show --query id -o tsv`। प्रोजेक्ट की पूरी Azure **संसाधन ID** (जो इस पर समाप्त होती है, उसे कॉपी करें `/accounts/<account>/projects/<project>`) पोर्टल के गुणों से; यह **नहीं** HTTPS एंडपॉइंट है।

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

यह स्थिर भूमिका ID है, जिसकी अनुशंसा यहाँ की गई है [Microsoft Learn: Foundry के लिए भूमिका-आधारित पहुँच नियंत्रण](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)। नया असाइनमेंट लागू होने में कुछ मिनट लग सकते हैं।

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

| वेरिएबल | कहाँ मिलेगा |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry पोर्टल → आपका प्रोजेक्ट → **अवलोकन** पृष्ठ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry पोर्टल → **बनाएँ** → **मॉडल** → आपके डिप्लॉय किए गए मॉडल का डिप्लॉयमेंट नाम |
| `AZURE_TENANT_ID` (वैकल्पिक) | टोकन अनुरोधों को प्रोजेक्ट की डायरेक्टरी पर सीमित करने के लिए इसे चरण 3 के टेनेंट ID पर सेट करें। सक्रिय CLI डायरेक्टरी का उपयोग करने के लिए इसे सेट न करें। |

अधिकांश पाठों के लिए इतना ही काफ़ी है! नोटबुक आपके `az login` सेशन के ज़रिए अपने-आप प्रमाणीकरण करेंगी।

### चरण 5: Python निर्भरताएँ इंस्टॉल करें

```bash
pip install -r requirements.txt
```

इसे पहले बनाए गए वर्चुअल परिवेश में चलाएँ, फिर उस परिवेश को नोटबुक के Jupyter कर्नल के रूप में चुनें।

### अपने सेटअप की पुष्टि करें

- [ ] चलाएँ `az account show` कर्नल के परिवेश में। जाँचें `tenantId` और सदस्यता `id` कि वे Azure पोर्टल में Foundry प्रोजेक्ट के लिए दिखाई गई डायरेक्टरी और सदस्यता से मेल खाते हैं।
- [ ] चलाएँ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`। टाइमस्टैम्प का मतलब है कि Entra ने Foundry टोकन जारी किया; यह क्वेरी टोकन को प्रिंट करने से बचती है। यह **नहीं** प्रोजेक्ट अनुमतियों की जाँच करता।
- [ ] उस सदस्यता का Foundry संसाधन और प्रोजेक्ट खोलें। उसके **अवलोकन → प्रोजेक्ट एंडपॉइंट** की तुलना करें `AZURE_AI_PROJECT_ENDPOINT` अपने `.env`में, जिसमें खाते का होस्टनेम और `/api/projects/<project-name>`भी शामिल हों। उसी प्रोजेक्ट में डिप्लॉयमेंट नाम जाँचें। केवल URL से सदस्यता या टेनेंट की पहचान नहीं होती।
- [ ] इसके बाद `az login`, `az account set` या `.env` में बदलाव करने के बाद, Jupyter कर्नल रीस्टार्ट करें, फिर नोटबुक को पहले सेल से चलाएँ। प्रीफ़्लाइट जाँच कॉन्फ़िगरेशन और टोकन प्राप्ति की पुष्टि करती है; पहला एजेंट रन सेवा तक पहुँच जाँचता है। सहायता माँगते समय टोकन या बिना छँटा हुआ खाता आउटपुट साझा न करें।

## वैकल्पिक सेटअप: Foundry IQ (Azure AI Search; पाठ 5 और 16)

पाठ 5 और 16 में डिफ़ॉल्ट रूप से **मेमोरी में मौजूद नॉलेज बेस** का उपयोग होता है। पाठ 5 किसी Search सेवा से संपर्क नहीं करता। पाठ 16 मौजूदा इंडेक्स का उपयोग तभी करता है, जब **दोनों** `AZURE_SEARCH_SERVICE_ENDPOINT` और `AZURE_SEARCH_API_KEY` सेट हों। यह केवल इंडेक्स से क्वेरी करता है, इसलिए **क्वेरी कुंजी**, का उपयोग करें, एडमिन कुंजी का नहीं। देखें [पाठ 16 की पूर्वापेक्षाएँ](../16-deploying-scalable-agents/README.md#prerequisites) इंडेक्स फ़ील्ड के लिए।

नीचे दिए गए RBAC चरण अलग इंडेक्स-बनाने की गाइड और आपके अपने कोड पर लागू होते हैं। पाठ की नोटबुक के लिए इन्हें छोड़ दें; इनसे पाठ 16 में कुंजी-विहीन Search सक्षम नहीं होता।

1. **भूमिका-आधारित पहुँच सक्षम करें** अपनी Search सेवा पर:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **अपने लिए आवश्यक भूमिकाएँ असाइन करें** (बनाएँ/इंडेक्स लोड करने और क्वेरी करने के लिए):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **एंडपॉइंट जोड़ें** अपनी `.env` फ़ाइल में:

| वेरिएबल | कहाँ मिलेगा |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure पोर्टल → आपका **Azure AI Search** संसाधन → **अवलोकन** → URL |
| `AZURE_SEARCH_API_KEY` | वैकल्पिक पाठ 16 इंटीग्रेशन के लिए: Azure पोर्टल → आपकी Search सेवा → **सेटिंग्स** → **कुंजियाँ** → **क्वेरी कुंजियाँ प्रबंधित करें** |

> **कुंजी-विहीन क्यों?** एडमिन कुंजियाँ आपकी Search सेवा को लिखने की पूरी पहुँच देती हैं और इनके ज़रिए लीक हो सकती हैं `.env` फ़ाइलें। RBAC के साथ, इसके बजाय आपकी `az login` पहचान का उपयोग होता है — यही कुंजी-विहीन Entra ID पैटर्न कोर्स की नोटबुक इस्तेमाल करती हैं (के ज़रिए `AzureCliCredential` / `DefaultAzureCredential`)। देखें [भूमिकाओं का उपयोग करके Azure AI Search से कनेक्ट करें](https://learn.microsoft.com/azure/search/search-security-rbac).

देखें [Azure AI Search सेटअप गाइड](./AzureSearch.md) Python और .NET में इंडेक्स बनाने के पूरे नमूनों के लिए।

## उन नोटबुक के लिए अतिरिक्त सेटअप जो सीधे Azure OpenAI को कॉल करती हैं

Lesson 2 में Azure OpenAI वाला संस्करण और Lesson 6 की system-message नोटबुक सीधे कॉल करते हैं **Azure OpenAI** Foundry प्रोजेक्ट के ज़रिए जाने के बजाय। नीचे दिए गए वेरिएबल केवल उन नमूनों के लिए सेट करें जो उनका उपयोग करते हैं; इनके लिए वे आवश्यक नहीं हैं `*-python-agent-framework.ipynb`.

| वेरिएबल | इसे कहाँ पाएँ |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure पोर्टल → आपका **Azure OpenAI** संसाधन → **Keys and Endpoint** → Endpoint (उदाहरण के लिए, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | आपके डिप्लॉय किए गए मॉडल का नाम (उदाहरण के लिए, `gpt-5-mini`) जो Responses API को सपोर्ट करता हो |
| `AZURE_OPENAI_API_KEY` | वैकल्पिक — केवल तभी, जब आप इसके बजाय key-आधारित प्रमाणीकरण का उपयोग करते हों `az login` / Entra ID |

> Responses API स्थिर `/openai/v1/` एंडपॉइंट का उपयोग करता है, इसलिए किसी `api-version` की आवश्यकता नहीं है। साइन इन करें `az login` ताकि keyless Entra ID प्रमाणीकरण का उपयोग किया जा सके।

## वैकल्पिक प्रदाता: MiniMax (OpenAI-संगत)

[MiniMax](https://platform.minimaxi.com/) बड़े संदर्भ वाले मॉडल उपलब्ध कराता है (अधिकतम 204K टोकन तक) OpenAI-संगत API के माध्यम से। चूँकि Microsoft Agent Framework का `OpenAIChatClient` किसी भी OpenAI-संगत एंडपॉइंट के साथ काम करता है, इसलिए आप उन पाठों के लिए MiniMax को सीधे विकल्प के रूप में इस्तेमाल कर सकते हैं जिनमें `OpenAIChatClient`.

इन वेरिएबल को अपनी `.env` फ़ाइल में जोड़ें:

| वेरिएबल | इसे कहाँ पाएँ |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | उपयोग करें `https://api.minimax.io/v1` (डिफ़ॉल्ट मान) |
| `MINIMAX_MODEL_ID` | उपयोग किए जाने वाले मॉडल का नाम (उदाहरण के लिए, `MiniMax-M3`) |

**उदाहरण मॉडल**: `MiniMax-M3` (अनुशंसित), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (तेज़ प्रतिक्रियाएँ). समय के साथ मॉडल के नाम और उपलब्धता बदल सकते हैं, और किसी दिए गए मॉडल तक पहुँच आपके खाते पर निर्भर हो सकती है।

वे कोड नमूने जो उपयोग करते हैं `OpenAIChatClient` (उदाहरण के लिए, Lesson 14 का होटल बुकिंग वर्कफ़्लो) आपके MiniMax कॉन्फ़िगरेशन का अपने-आप पता लगाएँगे और उसका उपयोग करेंगे, जब `MINIMAX_API_KEY` सेट हो।

## वैकल्पिक प्रदाता: Novita AI (OpenAI-संगत)

[Novita AI](https://novita.ai/llm-api) ओपन-सोर्स और अत्याधुनिक LLM के लिए OpenAI-संगत API उपलब्ध कराता है (DeepSeek, Llama, Qwen और अन्य). चूँकि Microsoft Agent Framework का `OpenAIChatClient` किसी भी OpenAI-संगत एंडपॉइंट के साथ काम करता है, इसलिए आप Azure OpenAI या OpenAI के सीधे विकल्प के रूप में Novita AI का उपयोग कर सकते हैं।

इन वेरिएबल को अपनी `.env` फ़ाइल में जोड़ें:

| वेरिएबल | इसे कहाँ पाएँ |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | उपयोग करें `https://api.novita.ai/openai/v1` (डिफ़ॉल्ट मान) |
| `NOVITA_MODEL_ID` | उपयोग किए जाने वाले मॉडल का नाम (उदाहरण के लिए, `moonshotai/kimi-k3`) |

**उदाहरण मॉडल**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI कई अन्य ओपन-सोर्स मॉडल परिवार भी होस्ट करता है (Llama, Qwen, GLM और अन्य) — वर्तमान में उपलब्ध मॉडल और उनकी मॉडल ID की सूची के लिए देखें [Novita AI मॉडल लाइब्रेरी](https://novita.ai/llm-api) ।

मौजूदा नमूने अपने-आप `NOVITA_*` वेरिएबल का उपयोग नहीं करते। Novita AI का उपयोग करने के लिए, नमूने में `OpenAIChatClient` बनाते समय ये मान स्पष्ट रूप से पास करें।

## वैकल्पिक प्रदाता: Foundry Local (डिवाइस पर मॉडल चलाएँ)

[Foundry Local](https://foundrylocal.ai) एक हल्का रनटाइम है जो भाषा मॉडल डाउनलोड, प्रबंधित और सर्व करता है **पूरी तरह आपकी अपनी मशीन पर** OpenAI-संगत API के माध्यम से — क्लाउड की कोई आवश्यकता नहीं।

चूँकि Microsoft Agent Framework का `OpenAIChatClient` किसी भी OpenAI-संगत एंडपॉइंट के साथ काम करता है, इसलिए Foundry Local, Azure OpenAI का सीधे इस्तेमाल किया जा सकने वाला स्थानीय विकल्प है।

**1. Foundry Local इंस्टॉल करें**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. मॉडल डाउनलोड करें और चलाएँ** (इससे स्थानीय सेवा भी शुरू हो जाती है):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK इंस्टॉल करें** जिसका उपयोग मॉडल लोड करने और स्थानीय एंडपॉइंट शुरू करने के लिए होता है:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework को अपने स्थानीय मॉडल पर निर्देशित करें:**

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

> **ध्यान दें:** Foundry Local एक OpenAI-संगत **Chat Completions** एंडपॉइंट उपलब्ध कराता है। इसका उपयोग स्थानीय विकास और ऑफ़लाइन स्थितियों के लिए करें। पूरे **Responses API** फ़ीचर सेट के लिए (स्टेटफुल बातचीत आदि)Azure OpenAI या Microsoft Foundry प्रोजेक्ट का उपयोग करें।

## Lesson 8 के लिए अतिरिक्त सेटअप (Bing Grounding वर्कफ़्लो)

Lesson 8 में दिया गया सशर्त वर्कफ़्लो नमूना उपयोग करता है **Bing Search के साथ Grounding**. इसके लिए आपके Foundry प्रोजेक्ट से जुड़ा एक अलग, भुगतान वाला Bing संसाधन और साथ ही इस टूल को सपोर्ट करने वाला मॉडल डिप्लॉयमेंट आवश्यक है। किसी प्रोजेक्ट एडमिनिस्ट्रेटर से संसाधन उपलब्ध कराने और जोड़ने के लिए कहें; रोज़मर्रा के नोटबुक उपयोगकर्ताओं को केवल मौजूदा प्रोजेक्ट कनेक्शन का उपयोग करने की अनुमति चाहिए। देखें [Bing Search टूल के साथ grounding agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) — सेटअप के मौजूदा चरणों के लिए।

यदि आप नमूना चलाने की योजना बना रहे हैं, तो यह वेरिएबल सेट करें `.env` में:

| वेरिएबल | इसे कहाँ पाएँ |
|----------|-----------------|
| `BING_CONNECTION_ID` | अपने Foundry प्रोजेक्ट में खोलें **Connections**, Bing Search कनेक्शन चुनें और उसकी पूरी प्रोजेक्ट कनेक्शन ID कॉपी करें। देखें [Bing Search सेटअप गाइड](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## समस्या निवारण

### “Authentication failed against tenant” या AADSTS त्रुटियाँ

प्रोजेक्ट की डायरेक्टरी जाँचें, फिर चलाएँ `az login --tenant "<tenant-id>"` और उसकी सदस्यता फिर से चुनें। यदि आपने `AZURE_TENANT_ID`सेट किया है, तो उसका मेल खाना ज़रूरी है। किसी भी इंटरैक्टिव MFA या सहमति अनुरोध को पूरा करें। त्रुटि बनी रहने पर, उसका पता लगाने के लिए विशिष्ट AADSTS कोड का उपयोग करें; नई डायरेक्टरी बनाने से मौजूदा प्रोजेक्ट तक पहुँच नहीं मिलती।

### 401 या 403 PermissionDenied

एक **401** का आम तौर पर अर्थ है कि सेवा ने टोकन स्वीकार नहीं किया: [अपना सेटअप सत्यापित करें](#verify-your-setup)में साइन-इन, टेनेंट, प्रोजेक्ट एंडपॉइंट और टोकन ऑडियंस जाँचें। सफलतापूर्वक टोकन प्राप्त होने के बाद **403** आने का आम तौर पर अर्थ है कि साइन-इन किए गए प्रिंसिपल के पास उस प्रोजेक्ट पर **Foundry User** भूमिका नहीं है। दोबारा कोशिश करने से पहले प्रभावी असाइनमेंट, स्कोप और लागू होने में लगने वाला समय जाँचें। Azure OpenAI मॉडल को सीधे सफलतापूर्वक कॉल कर पाना, Foundry Agent Service तक पहुँच होने का प्रमाण नहीं है।

### टर्मिनल काम करता है, लेकिन नोटबुक नहीं

VS Code में, इस्तेमाल करें **Select Kernel** उस Python एनवायरनमेंट को चुनने के लिए जहाँ आपने इंस्टॉल किया है `requirements.txt`. यदि निश्चित न हों, तो नोटबुक में जाँचें `import sys; print(sys.executable)` । स्थानीय टर्मिनल, रिमोट कर्नेल और Codespace के CLI सत्र अलग-अलग हो सकते हैं। जहाँ कर्नेल चलता है, वहीं साइन इन करें; पुराने शेल वेरिएबल जाँचें जो `.env`को ओवरराइड कर सकते हैं; कर्नेल रीस्टार्ट करें और पहली सेल से फिर चलाएँ। VS Code में Azure खाता `az account show`से अलग हो सकता है; ये नोटबुक जानबूझकर बाद वाले का उपयोग करती हैं।

यदि कोई दूसरा नमूना उपयोग करता है `DefaultAzureCredential`, [तो उसकी क्रेडेंशियल चेन](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI से पहले, एनवायरनमेंट में कॉन्फ़िगर किए गए सर्विस प्रिंसिपल, मैनेज्ड आइडेंटिटी या कैश की गई VS Code आइडेंटिटी को चुन सकती है। जाँचें कि किस आइडेंटिटी के पास प्रोजेक्ट की भूमिका है। स्थानीय CLI-आधारित अभ्यास के लिए, उपयोग करें `AzureCliCredential` — किसी अनचाही आइडेंटिटी को अनुमतियाँ देने के बजाय।

### Windows पर साइन-इन विंडो विफल होती है या रिमोट पर नहीं खुल पाती

Windows Web Account Manager (WAM) की त्रुटि आने पर, ब्राउज़र से साइन इन करने की कोशिश करें: चलाएँ `az config set core.enable_broker_on_windows=false`और फिर `az login --tenant "<tenant-id>"`। WAM बहाल करने के लिए विकल्प को वापस सेट करें `true` । Codespaces, SSH या ऐसे किसी अन्य एनवायरनमेंट के लिए जहाँ ब्राउज़र उपलब्ध न हो, रिमोट टर्मिनल में चलाएँ `az login --tenant "<tenant-id>" --use-device-code` **और उसके निर्देशों का पालन करें। देखें** रिमोट टर्मिनल में [Azure CLI से इंटरैक्टिव साइन-इन](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS पर SSL प्रमाणपत्र सत्यापन त्रुटियाँ

यदि आप macOS पर हैं और आपको इस तरह की त्रुटि मिलती है:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

यह macOS पर Python की एक ज्ञात समस्या है, जिसमें सिस्टम SSL प्रमाणपत्रों को अपने-आप विश्वसनीय नहीं माना जाता। नीचे दिए गए समाधान क्रम से आज़माएँ:

**विकल्प 1: Python की Install Certificates स्क्रिप्ट चलाएँ (अनुशंसित)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**विकल्प 2: इंस्टॉल करें और उपयोग करें `truststore`**

```bash
pip install truststore
```

फिर कोई भी नेटवर्क कॉल करने से पहले, अपनी नोटबुक या स्क्रिप्ट की शुरुआत में यह जोड़ें:

```python
import truststore
truststore.inject_into_ssl()
```

## कहीं अटक गए?

यदि इस सेटअप को चलाने में कोई समस्या आती है, तो हमारे <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> पर आएँ या <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">समस्या दर्ज करें</a>.

## अगला पाठ

अब आप इस कोर्स का कोड चलाने के लिए तैयार हैं। AI Agents की दुनिया के बारे में और सीखने का आनंद लें! 

[AI Agents और Agent उपयोग के उदाहरणों का परिचय](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->