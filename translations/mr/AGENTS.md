# AGENTS.md

## प्रकल्पाचा आढावा

या repository मध्ये "AI Agents for Beginners" हा AI Agents तयार करण्यासाठी आवश्यक असलेल्या सर्व गोष्टी शिकवणारा सर्वसमावेशक शैक्षणिक अभ्यासक्रम आहे. या अभ्यासक्रमात 18 धडे आहेत (00-18 क्रमांकित) मूलतत्त्वे, डिझाइन पॅटर्न, फ्रेमवर्क, उत्पादन तैनाती, स्थानिक/डिव्हाइसवरील एजंट आणि AI एजंटची सुरक्षा यांचा समावेश आहे.

**प्रमुख तंत्रज्ञान:**
- Python 3.12+
- परस्परसंवादी शिक्षणासाठी Jupyter Notebooks
- AI फ्रेमवर्क: Microsoft Agent Framework (MAF)
- क्लाउड प्लॅटफॉर्म: Microsoft Foundry आणि Microsoft Foundry Agent Service

**आर्किटेक्चर:**
- धड्यांवर आधारित रचना (00-18 directories)
- प्रत्येक धड्यात README दस्तऐवजीकरण, code samples (Jupyter notebooks)आणि प्रतिमा असतात
- स्वयंचलित भाषांतर प्रणालीद्वारे बहुभाषिक समर्थन
- धड्यांमध्ये Python notebooks आहेत. क्लाउड उदाहरणांसाठी प्रामुख्याने Microsoft Agent Framework वापरले आहे; काही अपवादांमध्ये provider-विशिष्ट आणि स्थानिक runtime वापरले आहेत

## सेटअप कमांड्स

### पूर्वतयारी
- Python 3.12 किंवा त्याहून अधिक
- Azure subscription (Microsoft Foundry साठी)
- Azure CLI स्थापित केलेले आणि त्यात प्रमाणीकरण केलेले (`az login`)

### प्रारंभिक सेटअप

1. **repository क्लोन करा किंवा fork करा:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python virtual environment तयार करा आणि सक्रिय करा:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **dependencies स्थापित करा:**
   ```bash
   pip install -r requirements.txt
   ```

4. **environment variables सेट करा:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### आवश्यक Environment Variables

यासाठी **Microsoft Foundry** (आवश्यक):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry project endpoint
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - मॉडेल deployment चे नाव (उदा., gpt-5-mini)

यासाठी **धडा 16 मधील ऐच्छिक शोध एकत्रीकरण**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) service endpoint
- `AZURE_SEARCH_API_KEY` - विद्यमान index साठी query key. धडा 05 मधील Python notebook मध्ये memory मधील डेटा वापरला आहे.

प्रमाणीकरण: चालवा `az login` notebooks चालवण्यापूर्वी (वापरते `AzureCliCredential`).

## विकास कार्यप्रवाह

### Jupyter Notebooks चालवणे

प्रत्येक धड्यात विविध फ्रेमवर्कसाठी अनेक Jupyter notebooks आहेत:

1. **Jupyter सुरू करा:**
   ```bash
   jupyter notebook
   ```

2. **धड्याच्या directory मध्ये जा** (उदा., `01-intro-to-ai-agents/code_samples/`)

3. **notebooks उघडा आणि चालवा:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework वापरून (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework वापरून (.NET)

### Microsoft Agent Framework वापरणे

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure subscription आवश्यक
- प्रकल्पासाठी Responses API वापरते; `FoundryChatClient` वापरते `as_agent()` पोर्टलमधील resource ऐवजी in-process agent तयार करते.
- अंगभूत observability सह उत्पादनासाठी सज्ज
- फाइल पॅटर्न: `*-python-agent-framework.ipynb`

## चाचणीच्या सूचना

स्वयंचलित चाचण्या असलेल्या उत्पादन कोडऐवजी हा उदाहरण कोड असलेला शैक्षणिक repository आहे. तुमचा सेटअप आणि बदल तपासण्यासाठी:

### मॅन्युअल चाचणी

1. **Python environment तपासा:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook चालवून तपासा:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **environment variables पडताळा:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### स्वतंत्र Notebooks चालवणे

Jupyter मध्ये notebooks उघडा आणि cells क्रमाने चालवा. प्रत्येक notebook स्वतंत्र आहे आणि त्यात पुढील गोष्टी आहेत:
- Import statements
- कॉन्फिगरेशन लोड करणे
- एजंटच्या अंमलबजावणीची उदाहरणे
- markdown cells मधील अपेक्षित outputs

### तैनात केलेल्या एजंटची Smoke Test चाचणी

ज्या धड्यांमध्ये एजंट Microsoft Foundry वर होस्ट केलेला agent म्हणून तैनात केला आहे (01, 04, 05, 16)त्यांच्यासाठी repository मध्ये येथे smoke-test catalog दिले आहेत `tests/` ते चालवले जातात `.github/workflows/smoke-test.yml` workflow द्वारे [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action. ही तैनातीनंतरची एक हलकी तपासणी आहे (एजंटपर्यंत पोहोचता येते का आणि तो मूलभूत prompt अपेक्षांचे पालन करतो का?)आणि धडे 10 व 16 मधील evaluation pipeline ला पूरक ठरते. पहा [tests/README.md](./tests/README.md) catalog, धडा आणि agent यांच्यातील मॅपिंगसाठी. धडा 17 Foundry Local सह स्थानिक पातळीवर चालतो आणि त्याला होस्ट केलेला endpoint नाही; त्यामुळे त्याची पडताळणी notebook थेट चालवून केली जाते.

## कोड शैली

### Python परंपरा

- **Python आवृत्ती**: 3.12+
- **कोड शैली**: मानक Python PEP 8 परंपरांचे पालन करा
- **Notebooks**: संकल्पना समजावण्यासाठी स्पष्ट markdown cells वापरा
- **Imports**: standard library, third-party आणि स्थानिक imports यांचे गट करा

### Jupyter Notebook परंपरा

- code cells च्या आधी वर्णनात्मक markdown cells समाविष्ट करा
- संदर्भासाठी notebooks मध्ये output ची उदाहरणे जोडा
- धड्यातील संकल्पनांशी जुळणारी स्पष्ट variable नावे वापरा
- notebook चालवण्याचा क्रम सलग ठेवा (cell 1 → 2 → 3...)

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

## बिल्ड आणि तैनाती

### दस्तऐवजीकरण तयार करणे

हा repository दस्तऐवजीकरणासाठी Markdown वापरतो:
- प्रत्येक धड्याच्या folder मधील README.md फाइल्स
- repository च्या root वरील मुख्य README.md
- GitHub Actions द्वारे स्वयंचलित भाषांतर प्रणाली

### CI/CD पाइपलाइन

येथे स्थित `.github/workflows/`:

1. **co-op-translator.yml** - 50+ भाषांमध्ये स्वयंचलित भाषांतर
2. **welcome-issue.yml** - नवीन issue तयार करणाऱ्यांचे स्वागत करते
3. **welcome-pr.yml** - नवीन pull request योगदानकर्त्यांचे स्वागत करते

### तैनाती

हा शैक्षणिक repository आहे—तैनातीची प्रक्रिया नाही. वापरकर्ते:
1. repository fork किंवा clone करा
2. notebooks स्थानिक पातळीवर किंवा GitHub Codespaces मध्ये चालवा
3. उदाहरणांमध्ये बदल करून आणि प्रयोग करून शिका

## Pull Request मार्गदर्शक तत्त्वे

### सबमिट करण्यापूर्वी

1. **तुमचे बदल तपासा:**
   - बदलांचा परिणाम झालेल्या notebooks पूर्णपणे चालवा
   - सर्व cells त्रुटींशिवाय चालतात याची खात्री करा
   - outputs योग्य आहेत का ते तपासा

2. **दस्तऐवजीकरणातील अद्यतने:**
   - नवीन संकल्पना जोडल्यास README.md अद्ययावत करा
   - गुंतागुंतीच्या कोडसाठी notebooks मध्ये टिप्पण्या जोडा
   - markdown cells मध्ये उद्देश स्पष्ट केला आहे याची खात्री करा

3. **फाइलमधील बदल:**
   - commit करणे टाळा `.env` फाइल्स (वापरा `.env.example`)
   - commit करू नका `venv/` किंवा `__pycache__/` directories
   - संकल्पना दाखवण्यासाठी उपयुक्त असलेले notebook outputs ठेवा
   - तात्पुरत्या फाइल्स आणि backup notebooks काढून टाका (`*-backup.ipynb`)

### PR शीर्षकाचे स्वरूप

वर्णनात्मक शीर्षके वापरा:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### आवश्यक तपासण्या

- notebooks त्रुटींशिवाय चालली पाहिजेत
- README फाइल्स स्पष्ट आणि अचूक असाव्यात
- repository मधील विद्यमान code patterns चे पालन करा
- इतर धड्यांशी सुसंगतता राखा

## अतिरिक्त नोंदी

### सामान्य अडचणी

1. **Python आवृत्तीतील विसंगती:**
   - Python 3.12+ वापरले जात असल्याची खात्री करा
   - काही packages जुन्या आवृत्त्यांमध्ये कदाचित कार्य करणार नाहीत
   - Python आवृत्ती स्पष्टपणे निर्दिष्ट करण्यासाठी वापरा `python3 -m venv` environment variables

2. **environment variables:**
   - नेहमी तयार करा `.env` पासून `.env.example`
   - commit करू नका `.env` फाइल (ती येथे आहे `.gitignore`)
   - याद्वारे साइन इन करा `az login` keyless Entra ID प्रमाणीकरणासाठी

3. **Package मधील संघर्ष:**
   - नवीन virtual environment वापरा
   - यातून स्थापित करा `requirements.txt` स्वतंत्र packages ऐवजी
   - काही notebooks साठी त्यांच्या markdown cells मध्ये नमूद केलेले अतिरिक्त packages आवश्यक असू शकतात

4. **Azure सेवा:**
   - Azure AI सेवांसाठी सक्रिय subscription आवश्यक आहे
   - काही वैशिष्ट्ये विशिष्ट region पुरती मर्यादित आहेत
   - तुमचे Azure OpenAI मॉडेल deployment Responses API ला समर्थन देते याची खात्री करा

### शिकण्याचा मार्ग

धड्यांचा शिफारस केलेला क्रम:
1. **00-course-setup** - environment सेटअपसाठी येथून सुरुवात करा
2. **01-intro-to-ai-agents** - AI agent ची मूलतत्त्वे समजून घ्या
3. **02-explore-agentic-frameworks** - विविध फ्रेमवर्कबद्दल जाणून घ्या
4. **03-agentic-design-patterns** - मुख्य डिझाइन पॅटर्न
5. क्रमांकित धडे क्रमाने पुढे चालू ठेवा

### फ्रेमवर्कची निवड

तुमच्या उद्दिष्टांनुसार फ्रेमवर्क आणि runtime निवडा:
- **बहुतेक क्लाउड Python उदाहरणे**: Microsoft Agent Framework (MAF) यासह `FoundryChatClient`; `as_agent()` in-process agent तयार करते.
- **अपवाद**: काही नमुन्यांमध्ये Azure OpenAI थेट वापरले आहे आणि धडा 17 मध्ये Foundry Local वापरले आहे. पूर्वतयारीसाठी संबंधित धड्याचे README पहा.
- **सर्व्हर-साइड prompt agents** यांच्यासाठी agent आवृत्ती तयार करण्याची स्पष्ट call आवश्यक असते. फ्रेमवर्क कोड होस्ट करणे ही वेगळी तैनातीची पायरी आहे; धडे 02 आणि 16 पहा.

### मदत मिळवा

- सामील व्हा [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- विशिष्ट मार्गदर्शनासाठी धड्यांच्या README फाइल्स पहा
- मुख्य [README.md](./README.md) अभ्यासक्रमाच्या आढाव्यासाठी
- पहा [Course Setup](./00-course-setup/README.md) तपशीलवार सेटअप सूचनांसाठी

### योगदान

हा खुला शैक्षणिक प्रकल्प आहे. योगदानांचे स्वागत आहे:
- कोडची उदाहरणे सुधारा
- टंकदोष किंवा चुका दुरुस्त करा
- स्पष्टीकरण देणाऱ्या टिप्पण्या जोडा
- धड्यांच्या नवीन विषयांची सूचना द्या
- अधिक भाषांमध्ये भाषांतर करा

पहा [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) सध्याच्या गरजांसाठी.

## प्रकल्प-विशिष्ट संदर्भ

### बहुभाषिक समर्थन

हा repository स्वयंचलित भाषांतर प्रणाली वापरतो:
- 50+ भाषांना समर्थन
- भाषांतरांसाठी `/translations/<lang-code>/` directories
- GitHub Actions workflow भाषांतरांची अद्यतने हाताळते
- मूळ फाइल्स repository च्या root मध्ये इंग्रजीत आहेत

### धड्याची रचना

प्रत्येक धड्याची रचना एकसारखी असते:
1. लिंकसह व्हिडिओ थंबनेल
2. लेखी धड्याची सामग्री (README.md)
3. विविध फ्रेमवर्कमधील code samples
4. शिकण्याची उद्दिष्टे आणि पूर्वतयारी
5. लिंकद्वारे दिलेली अतिरिक्त शिक्षण संसाधने

### Code Sample चे नामकरण

स्वरूप: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - धडा 1, MAF Python
- `14-sequential.ipynb` - धडा 14, MAF मधील प्रगत पॅटर्न
- `16-python-agent-framework.ipynb` - धडा 16, उत्पादनासाठी ग्राहक-समर्थन एजंट
- `17-local-agent-foundry-local.ipynb` - धडा 17, Foundry Local + Qwen सह स्थानिक एजंट

### विशेष Directories

- `translated_images/` - भाषांतरांसाठी स्थानिकीकृत प्रतिमा
- `images/` - इंग्रजी मजकुरासाठी मूळ प्रतिमा
- `.devcontainer/` - VS Code विकास container कॉन्फिगरेशन
- `.github/` - GitHub Actions workflows आणि templates

### Dependencies

यातील महत्त्वाची packages `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework आणि अभ्यासक्रमातील एकत्रीकरणे
- `azure-ai-projects` - Microsoft Foundry projects आणि agent आवृत्त्या
- `azure-identity` - Azure प्रमाणीकरण (AzureCliCredential)
- `azure-search-documents` - Azure AI Search एकत्रीकरण
- `mcp[cli]` - Model Context Protocol समर्थन

ऐच्छिक दूरस्थ A2A clients वापरतात `agent-framework-a2a` आणि `a2a-sdk`वेगळे pin केलेले, `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->