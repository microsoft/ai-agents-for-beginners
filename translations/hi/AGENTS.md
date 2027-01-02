# AGENTS.md

## प्रोजेक्ट का अवलोकन

इस रिपॉज़िटरी में "AI Agents for Beginners" शामिल है—AI एजेंट बनाने के लिए आवश्यक हर चीज़ सिखाने वाला एक व्यापक शैक्षिक पाठ्यक्रम। इस पाठ्यक्रम में 18 पाठ हैं (जिनकी संख्या 00-18 है) और इनमें मूलभूत बातें, डिज़ाइन पैटर्न, फ्रेमवर्क, उत्पादन परिनियोजन, स्थानीय/ऑन-डिवाइस एजेंट और AI एजेंटों की सुरक्षा शामिल हैं।

**मुख्य प्रौद्योगिकियाँ:**
- Python 3.12+
- व्यावहारिक सीखने के लिए Jupyter Notebooks
- AI फ्रेमवर्क: Microsoft Agent Framework (MAF)
- क्लाउड प्लेटफ़ॉर्म: Microsoft Foundry और Microsoft Foundry Agent Service

**आर्किटेक्चर:**
- पाठ-आधारित संरचना (00-18 निर्देशिकाएँ)
- हर पाठ में शामिल हैं: README दस्तावेज़, कोड के नमूने (Jupyter नोटबुक)और चित्र
- स्वचालित अनुवाद प्रणाली के ज़रिए बहु-भाषा समर्थन
- पाठों में Python नोटबुक; क्लाउड उदाहरणों के लिए मुख्यतः Microsoft Agent Framework का उपयोग होता है, जबकि कुछ अपवादों में प्रदाता-विशिष्ट और स्थानीय रनटाइम शामिल हैं

## सेटअप कमांड

### पूर्वापेक्षाएँ
- Python 3.12 या उससे नया संस्करण
- Azure सदस्यता (Microsoft Foundry के लिए)
- Azure CLI स्थापित हो और उसमें प्रमाणित किया गया हो (`az login`)

### प्रारंभिक सेटअप

1. **रिपॉज़िटरी को क्लोन करें या उसका फ़ोर्क बनाएँ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python का वर्चुअल एनवायरनमेंट बनाएँ और सक्रिय करें:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **निर्भरताएँ स्थापित करें:**
   ```bash
   pip install -r requirements.txt
   ```

4. **एनवायरनमेंट वेरिएबल सेट अप करें:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### आवश्यक एनवायरनमेंट वेरिएबल

के लिए **Microsoft Foundry** (आवश्यक):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry प्रोजेक्ट एंडपॉइंट
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - मॉडल डिप्लॉयमेंट का नाम (उदा., gpt-5-mini)

के लिए **पाठ 16 में वैकल्पिक खोज एकीकरण**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) सेवा एंडपॉइंट
- `AZURE_SEARCH_API_KEY` - मौजूदा इंडेक्स के लिए क्वेरी कुंजी। पाठ 05 की Python नोटबुक इन-मेमरी डेटा का उपयोग करती है।

प्रमाणीकरण: चलाएँ `az login` नोटबुक चलाने से पहले (इसका उपयोग करता है `AzureCliCredential`).

## विकास कार्यप्रवाह

### Jupyter Notebooks चलाना

हर पाठ में अलग-अलग फ्रेमवर्क के लिए कई Jupyter नोटबुक शामिल हैं:

1. **Jupyter शुरू करें:**
   ```bash
   jupyter notebook
   ```

2. **किसी पाठ की निर्देशिका पर जाएँ** (उदा., `01-intro-to-ai-agents/code_samples/`)

3. **नोटबुक खोलें और चलाएँ:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework का उपयोग करते हुए (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework का उपयोग करते हुए (.NET)

### Microsoft Agent Framework के साथ काम करना

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure सदस्यता आवश्यक है
- इसका उपयोग करता है `FoundryChatClient` प्रोजेक्ट Responses API के लिए; `as_agent()` यह इन-प्रोसेस एजेंट बनाता है, पोर्टल संसाधन नहीं।
- अंतर्निहित ऑब्ज़र्वेबिलिटी के साथ उत्पादन के लिए तैयार
- फ़ाइल पैटर्न: `*-python-agent-framework.ipynb`

## परीक्षण निर्देश

यह एक शैक्षिक रिपॉज़िटरी है, जिसमें स्वचालित परीक्षणों वाले उत्पादन कोड के बजाय उदाहरण कोड हैं। अपने सेटअप और बदलावों की पुष्टि करने के लिए:

### मैन्युअल परीक्षण

1. **Python एनवायरनमेंट का परीक्षण करें:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **नोटबुक चलाकर परीक्षण करें:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **एनवायरनमेंट वेरिएबल की पुष्टि करें:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### अलग-अलग नोटबुक चलाना

Jupyter में नोटबुक खोलें और सेल क्रम से चलाएँ। हर नोटबुक अपने आप में पूरी है और इसमें शामिल हैं:
- इम्पोर्ट स्टेटमेंट
- कॉन्फ़िगरेशन लोड करना
- एजेंट कार्यान्वयन के उदाहरण
- Markdown सेल में अपेक्षित आउटपुट

### डिप्लॉय किए गए एजेंटों का स्मोक परीक्षण

जिन पाठों में एजेंट को Microsoft Foundry होस्टेड एजेंट के रूप में डिप्लॉय किया जाता है (01, 04, 05, 16)उनके लिए रिपॉज़िटरी में स्मोक-टेस्ट कैटलॉग उपलब्ध हैं `tests/` जिन्हें चलाता है `.github/workflows/smoke-test.yml` वर्कफ़्लो, इस [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ऐक्शन के ज़रिए। ये डिप्लॉयमेंट के बाद की हल्की-फुल्की जाँच हैं (क्या एजेंट तक पहुँचा जा सकता है और क्या वह प्रॉम्प्ट की बुनियादी अपेक्षाओं का पालन करता है?)और पाठ 10 तथा 16 की मूल्यांकन पाइपलाइन के पूरक हैं। देखें [tests/README.md](./tests/README.md) कैटलॉग-पाठ-एजेंट मैपिंग के लिए। पाठ 17 Foundry Local के साथ स्थानीय रूप से चलता है और इसमें होस्टेड एंडपॉइंट नहीं है, इसलिए इसकी पुष्टि सीधे नोटबुक चलाकर की जाती है।

## कोड शैली

### Python के परिपाटियाँ

- **Python संस्करण**: 3.12+
- **कोड शैली**: Python की मानक PEP 8 परिपाटियों का पालन करें
- **नोटबुक**: अवधारणाएँ समझाने के लिए स्पष्ट Markdown सेल का उपयोग करें
- **इम्पोर्ट**: इम्पोर्ट को मानक लाइब्रेरी, तृतीय-पक्ष और स्थानीय इम्पोर्ट के अनुसार समूहित करें

### Jupyter Notebook की परिपाटियाँ

- कोड सेल से पहले वर्णनात्मक Markdown सेल शामिल करें
- संदर्भ के लिए नोटबुक में आउटपुट के उदाहरण जोड़ें
- पाठ की अवधारणाओं से मेल खाने वाले स्पष्ट वेरिएबल नामों का उपयोग करें
- नोटबुक चलाने का क्रम सीधा रखें (सेल 1 → 2 → 3...)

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

## बिल्ड और परिनियोजन

### दस्तावेज़ बनाना

यह रिपॉज़िटरी दस्तावेज़ों के लिए Markdown का उपयोग करती है:
- हर पाठ फ़ोल्डर में README.md फ़ाइलें
- रिपॉज़िटरी के मूल फ़ोल्डर में मुख्य README.md
- GitHub Actions के ज़रिए स्वचालित अनुवाद प्रणाली

### CI/CD पाइपलाइन

यहाँ स्थित `.github/workflows/`:

1. **co-op-translator.yml** - 50+ भाषाओं में स्वचालित अनुवाद
2. **welcome-issue.yml** - नए issue बनाने वालों का स्वागत करता है
3. **welcome-pr.yml** - नए pull request योगदानकर्ताओं का स्वागत करता है

### परिनियोजन

यह एक शैक्षिक रिपॉज़िटरी है—इसकी कोई परिनियोजन प्रक्रिया नहीं है। उपयोगकर्ता:
1. रिपॉज़िटरी का फ़ोर्क बनाएँ या उसे क्लोन करें
2. नोटबुक स्थानीय रूप से या GitHub Codespaces में चलाएँ
3. उदाहरणों में बदलाव और प्रयोग करके सीखें

## Pull Request के दिशानिर्देश

### सबमिट करने से पहले

1. **अपने बदलावों का परीक्षण करें:**
   - प्रभावित नोटबुक पूरी तरह चलाएँ
   - पुष्टि करें कि सभी सेल बिना त्रुटि के चलते हैं
   - जाँचें कि आउटपुट उपयुक्त हैं

2. **दस्तावेज़ों में अपडेट:**
   - नई अवधारणाएँ जोड़ने पर README.md अपडेट करें
   - जटिल कोड के लिए नोटबुक में टिप्पणियाँ जोड़ें
   - सुनिश्चित करें कि Markdown सेल उद्देश्य समझाते हैं

3. **फ़ाइलों में बदलाव:**
   - कमिट करने से बचें `.env` फ़ाइलें (उपयोग करें `.env.example`)
   - कमिट न करें `venv/` या `__pycache__/` निर्देशिकाएँ
   - अवधारणाएँ दिखाने वाले नोटबुक आउटपुट बनाए रखें
   - अस्थायी फ़ाइलें और बैकअप नोटबुक हटाएँ (`*-backup.ipynb`)

### PR शीर्षक का प्रारूप

वर्णनात्मक शीर्षक इस्तेमाल करें:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### आवश्यक जाँचें

- नोटबुक बिना त्रुटियों के चलनी चाहिए
- README फ़ाइलें स्पष्ट और सटीक होनी चाहिए
- रिपॉज़िटरी में मौजूद कोड पैटर्न का पालन करें
- अन्य पाठों के साथ एकरूपता बनाए रखें

## अतिरिक्त टिप्पणियाँ

### आम समस्याएँ

1. **Python संस्करण का मेल न खाना:**
   - सुनिश्चित करें कि Python 3.12+ का उपयोग हो
   - कुछ पैकेज पुराने संस्करणों के साथ काम नहीं कर सकते
   - उपयोग करें `python3 -m venv` ताकि Python संस्करण स्पष्ट रूप से निर्दिष्ट हो

2. **एनवायरनमेंट वेरिएबल:**
   - हमेशा बनाएँ `.env` से `.env.example`
   - कमिट न करें `.env` फ़ाइल (यह यहाँ है `.gitignore`)
   - इसके साथ साइन इन करें `az login` बिना कुंजी वाले Entra ID प्रमाणीकरण के लिए

3. **पैकेजों के टकराव:**
   - नया वर्चुअल एनवायरनमेंट इस्तेमाल करें
   - यहाँ से स्थापित करें `requirements.txt` अलग-अलग पैकेजों के बजाय
   - कुछ नोटबुक के लिए उनके Markdown सेल में बताए गए अतिरिक्त पैकेजों की आवश्यकता हो सकती है

4. **Azure सेवाएँ:**
   - Azure AI सेवाओं के लिए सक्रिय सदस्यता आवश्यक है
   - कुछ सुविधाएँ क्षेत्र-विशिष्ट हैं
   - सुनिश्चित करें कि आपका Azure OpenAI मॉडल डिप्लॉयमेंट Responses API का समर्थन करता है

### सीखने का क्रम

पाठों के लिए सुझाया गया क्रम:
1. **00-course-setup** - एनवायरनमेंट सेटअप के लिए यहाँ से शुरू करें
2. **01-intro-to-ai-agents** - AI एजेंट की मूलभूत बातें समझें
3. **02-explore-agentic-frameworks** - अलग-अलग फ्रेमवर्क के बारे में जानें
4. **03-agentic-design-patterns** - मुख्य डिज़ाइन पैटर्न
5. संख्या वाले पाठ क्रम से जारी रखें

### फ्रेमवर्क चुनना

अपने लक्ष्यों के आधार पर फ्रेमवर्क और रनटाइम चुनें:
- **अधिकांश क्लाउड Python उदाहरण**: Microsoft Agent Framework (MAF) के साथ `FoundryChatClient`; `as_agent()` इन-प्रोसेस एजेंट बनाता है।
- **अपवाद**: कुछ नमूने सीधे Azure OpenAI को कॉल करते हैं और पाठ 17 Foundry Local का उपयोग करता है। आवश्यकताओं के लिए पाठ का README देखें।
- **सर्वर-साइड प्रॉम्प्ट एजेंट** के लिए एजेंट-संस्करण बनाने हेतु स्पष्ट कॉल आवश्यक है। फ्रेमवर्क कोड को होस्ट करना एक अलग परिनियोजन चरण है; पाठ 02 और 16 देखें।

### सहायता प्राप्त करें

- इससे जुड़ें [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- विशिष्ट मार्गदर्शन के लिए पाठ की README फ़ाइलें देखें
- मुख्य [README.md](./README.md) में पाठ्यक्रम का अवलोकन देखें
- देखें [Course Setup](./00-course-setup/README.md) विस्तृत सेटअप निर्देशों के लिए

### योगदान

यह एक खुली शैक्षिक परियोजना है। योगदानों का स्वागत है:
- कोड के उदाहरण बेहतर बनाएँ
- टाइपो या त्रुटियाँ सुधारें
- स्पष्टीकरण देने वाली टिप्पणियाँ जोड़ें
- पाठ के नए विषय सुझाएँ
- अन्य भाषाओं में अनुवाद करें

देखें [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) मौजूदा ज़रूरतों के लिए।

## प्रोजेक्ट-विशिष्ट संदर्भ

### बहु-भाषा समर्थन

यह रिपॉज़िटरी स्वचालित अनुवाद प्रणाली का उपयोग करती है:
- 50+ भाषाओं का समर्थन
- अनुवाद यहाँ हैं `/translations/<lang-code>/` निर्देशिकाएँ
- GitHub Actions वर्कफ़्लो अनुवादों के अपडेट संभालता है
- स्रोत फ़ाइलें रिपॉज़िटरी के मूल फ़ोल्डर में अंग्रेज़ी में हैं

### पाठ की संरचना

हर पाठ एक सुसंगत प्रारूप का पालन करता है:
1. लिंक सहित वीडियो थंबनेल
2. लिखित पाठ सामग्री (README.md)
3. कई फ्रेमवर्क में कोड के नमूने
4. सीखने के उद्देश्य और पूर्वापेक्षाएँ
5. अतिरिक्त सीखने के संसाधनों के लिंक

### कोड नमूनों के नामकरण

प्रारूप: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - पाठ 1, MAF Python
- `14-sequential.ipynb` - पाठ 14, MAF के उन्नत पैटर्न
- `16-python-agent-framework.ipynb` - पाठ 16, उत्पादन ग्राहक-सहायता एजेंट
- `17-local-agent-foundry-local.ipynb` - पाठ 17, Foundry Local + Qwen वाला स्थानीय एजेंट

### विशेष निर्देशिकाएँ

- `translated_images/` - अनुवादों के लिए स्थानीयकृत चित्र
- `images/` - अंग्रेज़ी सामग्री के मूल चित्र
- `.devcontainer/` - VS Code विकास कंटेनर कॉन्फ़िगरेशन
- `.github/` - GitHub Actions वर्कफ़्लो और टेम्पलेट

### निर्भरताएँ

मुख्य पैकेज यहाँ से `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework और पाठ्यक्रम एकीकरण
- `azure-ai-projects` - Microsoft Foundry प्रोजेक्ट और एजेंट संस्करण
- `azure-identity` - Azure प्रमाणीकरण (AzureCliCredential)
- `azure-search-documents` - Azure AI Search एकीकरण
- `mcp[cli]` - Model Context Protocol समर्थन

वैकल्पिक रिमोट A2A क्लाइंट उपयोग करते हैं `agent-framework-a2a` और `a2a-sdk`जिन्हें अलग से पिन किया गया है `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->