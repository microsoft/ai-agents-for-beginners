# AGENTS.md

## परियोजना का परिचय

इस रिपॉजिटरी में "AI Agents for Beginners" है - AI एजेंट बनाने के लिए आवश्यक सभी बातें सिखाने वाला एक व्यापक शैक्षिक पाठ्यक्रम। इस पाठ्यक्रम में 18 पाठ हैं (क्रमांक 00-18) जिनमें मूल सिद्धांत, डिज़ाइन पैटर्न, फ्रेमवर्क, प्रोडक्शन डिप्लॉयमेंट, लोकल/ऑन-डिवाइस एजेंट और AI एजेंटों की सुरक्षा शामिल हैं।

**प्रमुख तकनीकें:**
- Python 3.12+
- इंटरैक्टिव शिक्षण के लिए Jupyter Notebooks
- AI फ्रेमवर्क: Microsoft Agent Framework (MAF)
- क्लाउड प्लेटफ़ॉर्म: Microsoft Foundry और Microsoft Foundry Agent Service

**आर्किटेक्चर:**
- पाठ-आधारित संरचना (00-18 डायरेक्टरी)
- प्रत्येक पाठ में शामिल हैं: README दस्तावेज़, कोड सैंपल (Jupyter notebooks), और इमेज
- स्वचालित अनुवाद प्रणाली के ज़रिए बहुभाषी सहायता
- पाठों में Python notebooks हैं, जिनमें क्लाउड उदाहरणों के लिए मुख्यतः Microsoft Agent Framework का उपयोग होता है; प्रदाता-विशिष्ट और लोकल रनटाइम वाले अपवाद भी हैं

## सेटअप कमांड

### पूर्वापेक्षाएँ
- Python 3.12 या उच्चतर
- Azure सब्सक्रिप्शन (Microsoft Foundry के लिए)
- Azure CLI इंस्टॉल और प्रमाणित हो (`az login`)

### प्रारंभिक सेटअप

1. **रिपॉजिटरी को क्लोन या फ़ोर्क करें:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python वर्चुअल एनवायरनमेंट बनाएँ और सक्रिय करें:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **डिपेंडेंसी इंस्टॉल करें:**
   ```bash
   pip install -r requirements.txt
   ```

4. **एनवायरनमेंट वेरिएबल सेट करें:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### आवश्यक एनवायरनमेंट वेरिएबल

इसके लिए: **Microsoft Foundry** (आवश्यक):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry प्रोजेक्ट एंडपॉइंट
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - मॉडल डिप्लॉयमेंट का नाम (उदाहरण के लिए, gpt-5-mini)

इसके लिए: **पाठ 16 में वैकल्पिक सर्च इंटीग्रेशन**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) सेवा का एंडपॉइंट
- `AZURE_SEARCH_API_KEY` - मौजूदा इंडेक्स के लिए क्वेरी कुंजी। पाठ 05 का Python notebook इन-मेमोरी डेटा का उपयोग करता है।

प्रमाणीकरण: चलाएँ `az login` notebook चलाने से पहले (इसका उपयोग करता है: `AzureCliCredential`).

## विकास कार्यप्रवाह

### Jupyter Notebooks चलाना

प्रत्येक पाठ में अलग-अलग फ्रेमवर्क के लिए कई Jupyter notebooks हैं:

1. **Jupyter शुरू करें:**
   ```bash
   jupyter notebook
   ```

2. **किसी पाठ की डायरेक्टरी पर जाएँ** (उदाहरण के लिए, `01-intro-to-ai-agents/code_samples/`)

3. **notebooks खोलें और चलाएँ:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework का उपयोग (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework का उपयोग (.NET)

### Microsoft Agent Framework के साथ काम करना

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure सब्सक्रिप्शन आवश्यक है
- उपयोग करता है `FoundryChatClient` प्रोजेक्ट के Responses API के लिए; `as_agent()` एक इन-प्रोसेस एजेंट बनाता है, पोर्टल रिसोर्स नहीं।
- बिल्ट-इन ऑब्ज़र्वेबिलिटी के साथ प्रोडक्शन के लिए तैयार
- फ़ाइल पैटर्न: `*-python-agent-framework.ipynb`

## परीक्षण निर्देश

यह एक शैक्षिक रिपॉजिटरी है जिसमें स्वचालित परीक्षणों वाले प्रोडक्शन कोड के बजाय उदाहरण कोड है। अपने सेटअप और बदलावों को सत्यापित करने के लिए:

### मैनुअल परीक्षण

1. **Python एनवायरनमेंट का परीक्षण करें:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook के निष्पादन का परीक्षण करें:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **एनवायरनमेंट वेरिएबल सत्यापित करें:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### अलग-अलग notebooks चलाना

Jupyter में notebooks खोलें और सेल क्रम से चलाएँ। प्रत्येक notebook स्वतंत्र है और इसमें शामिल हैं:
- इम्पोर्ट स्टेटमेंट
- कॉन्फ़िगरेशन लोड करना
- उदाहरण एजेंट इम्प्लीमेंटेशन
- मार्कडाउन सेल में अपेक्षित आउटपुट

### डिप्लॉय किए गए एजेंटों का स्मोक परीक्षण

उन पाठों के लिए जिनमें किसी एजेंट को Microsoft Foundry होस्टेड एजेंट के रूप में डिप्लॉय किया गया है (01, 04, 05, 16), रिपॉजिटरी में स्मोक-टेस्ट कैटलॉग इस स्थान पर दिए गए हैं: `tests/` जिन्हें इस वर्कफ़्लो द्वारा चलाया जाता है: `.github/workflows/smoke-test.yml` इस एक्शन के ज़रिए: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ये डिप्लॉयमेंट के बाद की हल्की जाँच हैं (क्या एजेंट तक पहुँचा जा सकता है और क्या वह प्रॉम्प्ट की बुनियादी अपेक्षाओं का पालन कर रहा है?), जो पाठ 10 और 16 की मूल्यांकन पाइपलाइन को पूरक बनाती हैं। देखें [tests/README.md](./tests/README.md) कैटलॉग से पाठ और एजेंट की मैपिंग के लिए। पाठ 17 Foundry Local के साथ लोकल रूप से चलता है और उसका कोई होस्टेड एंडपॉइंट नहीं है, इसलिए उसका सत्यापन सीधे उसका notebook चलाकर किया जाता है।

## कोड शैली

### Python के नियम

- **Python संस्करण**: 3.12+
- **कोड शैली**: मानक Python PEP 8 नियमों का पालन करें
- **Notebooks**: अवधारणाओं को समझाने के लिए स्पष्ट मार्कडाउन सेल का उपयोग करें
- **इम्पोर्ट**: मानक लाइब्रेरी, थर्ड-पार्टी और लोकल इम्पोर्ट के अनुसार समूह बनाएँ

### Jupyter Notebook के नियम

- कोड सेल से पहले वर्णनात्मक मार्कडाउन सेल शामिल करें
- संदर्भ के लिए notebooks में आउटपुट उदाहरण जोड़ें
- पाठ की अवधारणाओं से मेल खाने वाले स्पष्ट वेरिएबल नामों का उपयोग करें
- notebook के निष्पादन का क्रम रैखिक रखें (सेल 1 → 2 → 3...)

### फ़ाइल संगठन

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## बिल्ड और डिप्लॉयमेंट

### दस्तावेज़ बनाना

यह रिपॉजिटरी दस्तावेज़ों के लिए Markdown का उपयोग करती है:
- प्रत्येक पाठ फ़ोल्डर में README.md फ़ाइलें
- रिपॉजिटरी रूट में मुख्य README.md
- GitHub Actions के ज़रिए स्वचालित अनुवाद प्रणाली

### CI/CD पाइपलाइन

इस स्थान पर स्थित: `.github/workflows/`:

1. **co-op-translator.yml** - 50 से अधिक भाषाओं में स्वचालित अनुवाद
2. **welcome-issue.yml** - नए इश्यू बनाने वालों का स्वागत करता है
3. **welcome-pr.yml** - नए पुल रिक्वेस्ट योगदानकर्ताओं का स्वागत करता है

### डिप्लॉयमेंट

यह एक शैक्षिक रिपॉजिटरी है - कोई डिप्लॉयमेंट प्रक्रिया नहीं है। उपयोगकर्ता:
1. रिपॉजिटरी को फ़ोर्क या क्लोन करें
2. notebooks को लोकल रूप से या GitHub Codespaces में चलाएँ
3. उदाहरणों में बदलाव करके और प्रयोग करके सीखें

## पुल रिक्वेस्ट दिशानिर्देश

### सबमिट करने से पहले

1. **अपने बदलावों का परीक्षण करें:**
   - प्रभावित notebooks को पूरा चलाएँ
   - सत्यापित करें कि सभी सेल बिना त्रुटि के चलते हैं
   - जाँचें कि आउटपुट उपयुक्त हैं

2. **दस्तावेज़ अपडेट:**
   - नई अवधारणाएँ जोड़ने पर README.md अपडेट करें
   - जटिल कोड के लिए notebooks में टिप्पणियाँ जोड़ें
   - सुनिश्चित करें कि मार्कडाउन सेल उद्देश्य समझाते हैं

3. **फ़ाइल बदलाव:**
   - इन्हें कमिट करने से बचें: `.env` फ़ाइलें (उपयोग करें `.env.example`)
   - इन्हें कमिट न करें: `venv/` या `__pycache__/` डायरेक्टरी
   - जब notebook के आउटपुट अवधारणाएँ प्रदर्शित करते हों, तो उन्हें बनाए रखें
   - अस्थायी फ़ाइलें और बैकअप notebooks हटाएँ (`*-backup.ipynb`)

### PR शीर्षक का प्रारूप

वर्णनात्मक शीर्षकों का उपयोग करें:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### आवश्यक जाँच

- notebooks बिना त्रुटि के चलने चाहिए
- README फ़ाइलें स्पष्ट और सटीक होनी चाहिए
- रिपॉजिटरी में मौजूदा कोड पैटर्न का पालन करें
- अन्य पाठों के साथ एकरूपता बनाए रखें

## अतिरिक्त नोट्स

### आम समस्याएँ

1. **Python संस्करण का मेल न खाना:**
   - सुनिश्चित करें कि Python 3.12+ का उपयोग हो
   - कुछ पैकेज पुराने संस्करणों के साथ काम नहीं कर सकते
   - उपयोग करें `python3 -m venv` Python संस्करण स्पष्ट रूप से निर्दिष्ट करने के लिए

2. **एनवायरनमेंट वेरिएबल:**
   - हमेशा बनाएँ `.env` इससे: `.env.example`
   - कमिट न करें `.env` फ़ाइल (यह इसमें है: `.gitignore`)
   - इससे साइन इन करें: `az login` कुंजी-रहित Entra ID प्रमाणीकरण के लिए

3. **पैकेज टकराव:**
   - नए वर्चुअल एनवायरनमेंट का उपयोग करें
   - इससे इंस्टॉल करें: `requirements.txt` अलग-अलग पैकेजों के बजाय
   - कुछ notebooks के लिए उनके मार्कडाउन सेल में बताए गए अतिरिक्त पैकेज आवश्यक हो सकते हैं

4. **Azure सेवाएँ:**
   - Azure AI सेवाओं के लिए सक्रिय सब्सक्रिप्शन आवश्यक है
   - कुछ सुविधाएँ क्षेत्र-विशिष्ट हैं
   - सुनिश्चित करें कि आपका Azure OpenAI मॉडल डिप्लॉयमेंट Responses API का समर्थन करता है

### सीखने का मार्ग

पाठों के लिए अनुशंसित क्रम:
1. **00-course-setup** - एनवायरनमेंट सेटअप के लिए यहाँ से शुरू करें
2. **01-intro-to-ai-agents** - AI एजेंट की मूल बातें समझें
3. **02-explore-agentic-frameworks** - अलग-अलग फ्रेमवर्क के बारे में जानें
4. **03-agentic-design-patterns** - मुख्य डिज़ाइन पैटर्न
5. क्रमांकित पाठों को क्रम से जारी रखें

### फ्रेमवर्क का चयन

अपने लक्ष्यों के आधार पर फ्रेमवर्क और रनटाइम चुनें:
- **अधिकांश क्लाउड Python उदाहरण**: Microsoft Agent Framework (MAF) इसके साथ: `FoundryChatClient`; `as_agent()` एक इन-प्रोसेस एजेंट बनाता है।
- **अपवाद**: कुछ सैंपल सीधे Azure OpenAI को कॉल करते हैं और पाठ 17 Foundry Local का उपयोग करता है। पूर्वापेक्षाओं के लिए पाठ का README देखें।
- **सर्वर-साइड प्रॉम्प्ट एजेंटों** के लिए स्पष्ट एजेंट-संस्करण निर्माण कॉल आवश्यक है। फ्रेमवर्क कोड होस्ट करना डिप्लॉयमेंट का एक अलग चरण है; पाठ 02 और 16 देखें।

### सहायता प्राप्त करना

- इससे जुड़ें: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- विशिष्ट मार्गदर्शन के लिए पाठों की README फ़ाइलें देखें
- पाठ्यक्रम के परिचय के लिए मुख्य [README.md](./README.md) देखें
- विस्तृत सेटअप निर्देशों के लिए [Course Setup](./00-course-setup/README.md) देखें

### योगदान

यह एक खुली शैक्षिक परियोजना है। योगदान का स्वागत है:
- कोड उदाहरण बेहतर बनाएँ
- टाइपिंग की गलतियाँ या त्रुटियाँ ठीक करें
- स्पष्टीकरण वाली टिप्पणियाँ जोड़ें
- नए पाठ विषय सुझाएँ
- अतिरिक्त भाषाओं में अनुवाद करें

वर्तमान आवश्यकताओं के लिए [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) देखें।

## परियोजना-विशिष्ट संदर्भ

### बहुभाषी सहायता

यह रिपॉजिटरी एक स्वचालित अनुवाद प्रणाली का उपयोग करती है:
- 50 से अधिक भाषाओं का समर्थन
- अनुवाद इन डायरेक्टरी में हैं: `/translations/<lang-code>/` डायरेक्टरी
- GitHub Actions वर्कफ़्लो अनुवाद अपडेट संभालता है
- स्रोत फ़ाइलें रिपॉजिटरी रूट में अंग्रेज़ी में हैं

### पाठ की संरचना

प्रत्येक पाठ एक समान पैटर्न का पालन करता है:
1. लिंक सहित वीडियो थंबनेल
2. लिखित पाठ सामग्री (README.md)
3. कई फ्रेमवर्क में कोड सैंपल
4. सीखने के उद्देश्य और पूर्वापेक्षाएँ
5. अतिरिक्त शिक्षण संसाधनों के लिंक

### कोड सैंपल का नामकरण

प्रारूप: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - पाठ 1, MAF Python
- `14-sequential.ipynb` - पाठ 14, MAF के उन्नत पैटर्न
- `16-python-agent-framework.ipynb` - पाठ 16, प्रोडक्शन ग्राहक-सहायता एजेंट
- `17-local-agent-foundry-local.ipynb` - पाठ 17, Foundry Local + Qwen के साथ लोकल एजेंट

### विशेष डायरेक्टरी

- `translated_images/` - अनुवादों के लिए स्थानीयकृत इमेज
- `images/` - अंग्रेज़ी सामग्री के लिए मूल इमेज
- `.devcontainer/` - VS Code विकास कंटेनर कॉन्फ़िगरेशन
- `.github/` - GitHub Actions वर्कफ़्लो और टेम्पलेट

### डिपेंडेंसी

इससे प्रमुख पैकेज: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework और पाठ्यक्रम इंटीग्रेशन
- `azure-ai-projects` - Microsoft Foundry प्रोजेक्ट और एजेंट संस्करण
- `azure-identity` - Azure प्रमाणीकरण (AzureCliCredential)
- `azure-search-documents` - Azure AI Search इंटीग्रेशन
- `mcp[cli]` - Model Context Protocol समर्थन

वैकल्पिक रिमोट A2A क्लाइंट उपयोग करते हैं `agent-framework-a2a` और `a2a-sdk`, जिन्हें अलग से इसमें पिन किया गया है: `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->