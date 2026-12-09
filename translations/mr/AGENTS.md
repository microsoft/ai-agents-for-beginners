# AGENTS.md

## प्रकल्पाचा आढावा

या रेपॉझिटरीमध्ये "AI Agents for Beginners" हा AI एजंट तयार करण्यासाठी आवश्यक सर्व बाबी शिकवणारा सर्वसमावेशक शैक्षणिक अभ्यासक्रम आहे. या अभ्यासक्रमात 18 धडे आहेत (क्रमांक 00-18) ज्यात मूलभूत तत्त्वे, डिझाइन पॅटर्न, फ्रेमवर्क, प्रोडक्शन डिप्लॉयमेंट, स्थानिक/डिव्हाइसवरील एजंट आणि AI एजंटची सुरक्षा यांचा समावेश आहे.

**प्रमुख तंत्रज्ञान:**
- Python 3.12+
- परस्परसंवादी शिक्षणासाठी Jupyter Notebooks
- AI फ्रेमवर्क: Microsoft Agent Framework (MAF)
- क्लाउड प्लॅटफॉर्म: Microsoft Foundry आणि Microsoft Foundry Agent Service

**आर्किटेक्चर:**
- धड्यांवर आधारित रचना (00-18 डिरेक्टरी)
- प्रत्येक धड्यात: README दस्तऐवजीकरण, कोड नमुने (Jupyter notebooks), आणि प्रतिमा आहेत
- स्वयंचलित भाषांतर प्रणालीद्वारे बहुभाषिक समर्थन
- धड्यांमध्ये Python नोटबुक आहेत; क्लाउड उदाहरणांसाठी प्रामुख्याने Microsoft Agent Framework वापरले जाते, तर काही अपवाद प्रदाता-विशिष्ट आणि स्थानिक रनटाइमचे आहेत

## सेटअप कमांड्स

### पूर्वअटी
- Python 3.12 किंवा त्यापुढील आवृत्ती
- Azure सबस्क्रिप्शन (Microsoft Foundry साठी)
- Azure CLI स्थापित आणि प्रमाणीकृत असणे (`az login`)

### प्रारंभिक सेटअप

1. **रेपॉझिटरी क्लोन किंवा फोर्क करा:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python व्हर्च्युअल एन्व्हायर्नमेंट तयार करून सक्रिय करा:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **अवलंबित्वे स्थापित करा:**
   ```bash
   pip install -r requirements.txt
   ```

4. **एन्व्हायर्नमेंट व्हेरिएबल्स सेट करा:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### आवश्यक एन्व्हायर्नमेंट व्हेरिएबल्स

यासाठी: **Microsoft Foundry** (आवश्यक):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry प्रकल्पाचा एंडपॉइंट
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - मॉडेल डिप्लॉयमेंटचे नाव (उदा., gpt-5-mini)

यासाठी: **धडा 16 मधील पर्यायी सर्च इंटिग्रेशन**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) सेवेचा एंडपॉइंट
- `AZURE_SEARCH_API_KEY` - विद्यमान इंडेक्ससाठी क्वेरी की. धडा 05 मधील Python नोटबुक इन-मेमरी डेटा वापरते.

प्रमाणीकरण: चालवा `az login` नोटबुक चालवण्यापूर्वी (वापरते `AzureCliCredential`).

## डेव्हलपमेंट वर्कफ्लो

### Jupyter नोटबुक चालवणे

प्रत्येक धड्यात वेगवेगळ्या फ्रेमवर्कसाठी अनेक Jupyter नोटबुक आहेत:

1. **Jupyter सुरू करा:**
   ```bash
   jupyter notebook
   ```

2. **धड्याच्या डिरेक्टरीमध्ये जा** (उदा., `01-intro-to-ai-agents/code_samples/`)

3. **नोटबुक उघडा आणि चालवा:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework वापरून (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework वापरून (.NET)

### Microsoft Agent Framework सोबत काम करणे

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure सबस्क्रिप्शन आवश्यक आहे
- वापरते `FoundryChatClient` प्रकल्पाच्या Responses API साठी; `as_agent()` पोर्टल संसाधनाऐवजी इन-प्रोसेस एजंट तयार करते.
- अंगभूत ऑब्झर्व्हेबिलिटीसह प्रोडक्शनसाठी तयार
- फाइल पॅटर्न: `*-python-agent-framework.ipynb`

## चाचणी सूचना

ही स्वयंचलित चाचण्या असलेल्या प्रोडक्शन कोडऐवजी उदाहरण कोड असलेली शैक्षणिक रेपॉझिटरी आहे. तुमचा सेटअप आणि बदल तपासण्यासाठी:

### मॅन्युअल चाचणी

1. **Python एन्व्हायर्नमेंटची चाचणी करा:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **नोटबुक एक्झिक्युशनची चाचणी करा:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **एन्व्हायर्नमेंट व्हेरिएबल्स तपासा:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### वैयक्तिक नोटबुक चालवणे

Jupyter मध्ये नोटबुक उघडा आणि सेल क्रमाने चालवा. प्रत्येक नोटबुक स्वतंत्र आहे आणि त्यात पुढील गोष्टी आहेत:
- इम्पोर्ट स्टेटमेंट्स
- कॉन्फिगरेशन लोडिंग
- एजंट अंमलबजावणीची उदाहरणे
- मार्कडाउन सेलमधील अपेक्षित आउटपुट

### डिप्लॉय केलेल्या एजंटची स्मोक चाचणी

ज्या धड्यांमध्ये एजंट Microsoft Foundry होस्टेड एजंट म्हणून डिप्लॉय केला आहे (01, 04, 05, 16), त्यांच्यासाठी रेपॉझिटरीमध्ये स्मोक-टेस्ट कॅटलॉग पुढील ठिकाणी आहेत: `tests/` हे पुढील वर्कफ्लोद्वारे चालवले जातात: `.github/workflows/smoke-test.yml` यातील पुढील अॅक्शनद्वारे: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) डिप्लॉयमेंटनंतरच्या या प्राथमिक पडताळण्या आहेत (एजंटपर्यंत पोहोचता येते का आणि तो मूलभूत प्रॉम्प्ट अपेक्षा पूर्ण करतो का?), ज्या धडे 10 आणि 16 मधील मूल्यमापन पाइपलाइनला पूरक आहेत. पाहा [tests/README.md](./tests/README.md) कॅटलॉग ते धडा ते एजंट मॅपिंगसाठी. धडा 17 Foundry Local सह स्थानिकरीत्या चालतो आणि त्याला होस्टेड एंडपॉइंट नाही, त्यामुळे त्याचे नोटबुक थेट चालवून पडताळणी केली जाते.

## कोड शैली

### Python संकेत

- **Python आवृत्ती**: 3.12+
- **कोड शैली**: मानक Python PEP 8 संकेतांचे पालन करा
- **नोटबुक**: संकल्पना स्पष्ट करण्यासाठी स्पष्ट मार्कडाउन सेल वापरा
- **इम्पोर्ट्स**: स्टँडर्ड लायब्ररी, थर्ड-पार्टी आणि लोकल इम्पोर्ट्स असे गट करा

### Jupyter नोटबुक संकेत

- कोड सेलच्या आधी वर्णनात्मक मार्कडाउन सेल समाविष्ट करा
- संदर्भासाठी नोटबुकमध्ये आउटपुटची उदाहरणे जोडा
- धड्यातील संकल्पनांशी जुळणारी स्पष्ट व्हेरिएबल नावे वापरा
- नोटबुक एक्झिक्युशनचा क्रम सलग ठेवा (सेल 1 → 2 → 3...)

### फाइल संघटन

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## बिल्ड आणि डिप्लॉयमेंट

### दस्तऐवजीकरण तयार करणे

ही रेपॉझिटरी दस्तऐवजीकरणासाठी Markdown वापरते:
- प्रत्येक धड्याच्या फोल्डरमध्ये README.md फाइल्स
- रेपॉझिटरीच्या रूटमध्ये मुख्य README.md
- GitHub Actions द्वारे स्वयंचलित भाषांतर प्रणाली

### CI/CD पाइपलाइन

येथे स्थित: `.github/workflows/`:

1. **co-op-translator.yml** - 50 पेक्षा जास्त भाषांमध्ये स्वयंचलित भाषांतर
2. **welcome-issue.yml** - नवीन इश्यू तयार करणाऱ्यांचे स्वागत करते
3. **welcome-pr.yml** - नवीन पुल रिक्वेस्ट योगदानकर्त्यांचे स्वागत करते

### डिप्लॉयमेंट

ही शैक्षणिक रेपॉझिटरी आहे - डिप्लॉयमेंट प्रक्रिया नाही. वापरकर्ते:
1. रेपॉझिटरी फोर्क किंवा क्लोन करा
2. नोटबुक स्थानिकरीत्या किंवा GitHub Codespaces मध्ये चालवा
3. उदाहरणांमध्ये बदल करून आणि प्रयोग करून शिका

## पुल रिक्वेस्ट मार्गदर्शक तत्त्वे

### सबमिट करण्यापूर्वी

1. **तुमच्या बदलांची चाचणी करा:**
   - प्रभावित नोटबुक पूर्णपणे चालवा
   - सर्व सेल त्रुटींशिवाय चालतात याची खात्री करा
   - आउटपुट योग्य आहेत का ते तपासा

2. **दस्तऐवजीकरण अद्यतने:**
   - नवीन संकल्पना जोडत असल्यास README.md अद्यतनित करा
   - गुंतागुंतीच्या कोडसाठी नोटबुकमध्ये टिप्पण्या जोडा
   - मार्कडाउन सेलमध्ये उद्देश स्पष्ट केला आहे याची खात्री करा

3. **फाइलमधील बदल:**
   - कमिट करणे टाळा: `.env` फाइल्स (वापरा `.env.example`)
   - कमिट करू नका: `venv/` किंवा `__pycache__/` डिरेक्टरी
   - संकल्पना दाखवत असल्यास नोटबुक आउटपुट कायम ठेवा
   - तात्पुरत्या फाइल्स आणि बॅकअप नोटबुक काढून टाका (`*-backup.ipynb`)

### PR शीर्षक स्वरूप

वर्णनात्मक शीर्षके वापरा:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### आवश्यक तपासण्या

- नोटबुक त्रुटींशिवाय चालली पाहिजेत
- README फाइल्स स्पष्ट आणि अचूक असाव्यात
- रेपॉझिटरीतील विद्यमान कोड पॅटर्नचे पालन करा
- इतर धड्यांशी सुसंगतता राखा

## अतिरिक्त नोंदी

### सामान्य अडचणी

1. **Python आवृत्ती जुळत नाही:**
   - Python 3.12+ वापरले जात असल्याची खात्री करा
   - काही पॅकेजेस जुन्या आवृत्त्यांसह काम करणार नाहीत
   - वापरा `python3 -m venv` Python आवृत्ती स्पष्टपणे निर्दिष्ट करण्यासाठी

2. **एन्व्हायर्नमेंट व्हेरिएबल्स:**
   - नेहमी तयार करा: `.env` यापासून: `.env.example`
   - कमिट करू नका: `.env` फाइल (ती येथे आहे: `.gitignore`)
   - याद्वारे साइन इन करा: `az login` कीलेस Entra ID प्रमाणीकरणासाठी

3. **पॅकेजमधील संघर्ष:**
   - नवीन व्हर्च्युअल एन्व्हायर्नमेंट वापरा
   - येथून स्थापित करा: `requirements.txt` वैयक्तिक पॅकेजेसऐवजी
   - काही नोटबुकसाठी त्यांच्या मार्कडाउन सेलमध्ये नमूद केलेली अतिरिक्त पॅकेजेस आवश्यक असू शकतात

4. **Azure सेवा:**
   - Azure AI सेवांसाठी सक्रिय सबस्क्रिप्शन आवश्यक आहे
   - काही वैशिष्ट्ये प्रदेश-विशिष्ट आहेत
   - तुमचे Azure OpenAI मॉडेल डिप्लॉयमेंट Responses API ला समर्थन देते याची खात्री करा

### शिक्षणाचा मार्ग

धडे शिकण्याचा शिफारस केलेला क्रम:
1. **00-course-setup** - एन्व्हायर्नमेंट सेटअपसाठी येथून सुरुवात करा
2. **01-intro-to-ai-agents** - AI एजंटची मूलभूत तत्त्वे समजून घ्या
3. **02-explore-agentic-frameworks** - विविध फ्रेमवर्कबद्दल शिका
4. **03-agentic-design-patterns** - प्रमुख डिझाइन पॅटर्न
5. क्रमांकित धडे क्रमाने पुढे शिका

### फ्रेमवर्कची निवड

तुमच्या उद्दिष्टांनुसार फ्रेमवर्क आणि रनटाइम निवडा:
- **बहुतेक क्लाउड Python उदाहरणे**: Microsoft Agent Framework (MAF) यासह: `FoundryChatClient`; `as_agent()` इन-प्रोसेस एजंट तयार करते.
- **अपवाद**: काही नमुने थेट Azure OpenAI कॉल करतात आणि धडा 17 Foundry Local वापरतो. त्याच्या पूर्वअटींसाठी धड्याचे README तपासा.
- **सर्व्हर-साइड प्रॉम्प्ट एजंट** यांसाठी एजंट आवृत्ती तयार करण्याचा स्पष्ट कॉल आवश्यक असतो. फ्रेमवर्क कोड होस्ट करणे ही स्वतंत्र डिप्लॉयमेंट पायरी आहे; धडे 02 आणि 16 पाहा.

### मदत मिळवणे

- सामील व्हा: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- विशिष्ट मार्गदर्शनासाठी धड्यांच्या README फाइल्स पाहा
- मुख्य फाइल तपासा: [README.md](./README.md) अभ्यासक्रमाच्या आढाव्यासाठी
- संदर्भ पाहा: [Course Setup](./00-course-setup/README.md) तपशीलवार सेटअप सूचनांसाठी

### योगदान

हा खुला शैक्षणिक प्रकल्प आहे. योगदानाचे स्वागत आहे:
- कोड उदाहरणे सुधारा
- टंकदोष किंवा त्रुटी दुरुस्त करा
- स्पष्टीकरणात्मक टिप्पण्या जोडा
- नवीन धड्यांचे विषय सुचवा
- अधिक भाषांमध्ये भाषांतर करा

पाहा [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) सध्याच्या गरजांसाठी.

## प्रकल्प-विशिष्ट संदर्भ

### बहुभाषिक समर्थन

ही रेपॉझिटरी स्वयंचलित भाषांतर प्रणाली वापरते:
- 50 पेक्षा जास्त भाषांना समर्थन
- भाषांतरे पुढील ठिकाणी आहेत: `/translations/<lang-code>/` डिरेक्टरी
- GitHub Actions वर्कफ्लो भाषांतर अद्यतने हाताळतो
- स्रोत फाइल्स रेपॉझिटरीच्या रूटमध्ये इंग्रजीत आहेत

### धड्याची रचना

प्रत्येक धडा एकसमान रचनेचे पालन करतो:
1. लिंकसह व्हिडिओ थंबनेल
2. लिखित धडा सामग्री (README.md)
3. अनेक फ्रेमवर्कमधील कोड नमुने
4. शिक्षणाची उद्दिष्टे आणि पूर्वअटी
5. अतिरिक्त शैक्षणिक संसाधनांच्या लिंक

### कोड नमुन्यांचे नामकरण

स्वरूप: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - धडा 1, MAF Python
- `14-sequential.ipynb` - धडा 14, MAF प्रगत पॅटर्न
- `16-python-agent-framework.ipynb` - धडा 16, प्रोडक्शन ग्राहक-सहाय्य एजंट
- `17-local-agent-foundry-local.ipynb` - धडा 17, Foundry Local + Qwen सह स्थानिक एजंट

### विशेष डिरेक्टरी

- `translated_images/` - भाषांतरांसाठी स्थानिकीकरण केलेल्या प्रतिमा
- `images/` - इंग्रजी सामग्रीसाठी मूळ प्रतिमा
- `.devcontainer/` - VS Code डेव्हलपमेंट कंटेनर कॉन्फिगरेशन
- `.github/` - GitHub Actions वर्कफ्लो आणि टेम्पलेट्स

### अवलंबित्वे

येथील प्रमुख पॅकेजेस: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework आणि अभ्यासक्रम इंटिग्रेशन्स
- `azure-ai-projects` - Microsoft Foundry प्रकल्प आणि एजंट आवृत्त्या
- `azure-identity` - Azure प्रमाणीकरण (AzureCliCredential)
- `azure-search-documents` - Azure AI Search इंटिग्रेशन
- `mcp[cli]` - Model Context Protocol समर्थन

पर्यायी रिमोट A2A क्लायंट वापरतात `agent-framework-a2a` आणि `a2a-sdk`, ज्यांच्या आवृत्त्या स्वतंत्रपणे येथे निश्चित केल्या आहेत: `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->