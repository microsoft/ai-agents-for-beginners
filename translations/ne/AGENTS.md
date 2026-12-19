# AGENTS.md

## परियोजनाको परिचय

यस रिपोजिटरीमा “AI Agents for Beginners” समावेश छ—AI एजेन्टहरू निर्माण गर्न आवश्यक सबै कुरा सिकाउने विस्तृत शैक्षिक पाठ्यक्रम। यस पाठ्यक्रममा १८ वटा पाठ छन् (००–१८ नम्बरका) जसमा आधारभूत कुराहरू, डिजाइनका ढाँचा, फ्रेमवर्कहरू, उत्पादनमा परिनियोजन, स्थानीय/उपकरणमै चल्ने एजेन्टहरू र AI एजेन्टहरूको सुरक्षा समेटिएका छन्।

**मुख्य प्रविधिहरू:**
- Python 3.12+
- अन्तरक्रियात्मक सिकाइका लागि Jupyter Notebooks
- AI फ्रेमवर्कहरू: Microsoft Agent Framework (MAF)
- क्लाउड प्लेटफर्म: Microsoft Foundry र Microsoft Foundry Agent Service

**आर्किटेक्चर:**
- पाठमा आधारित संरचना (००–१८ डाइरेक्टरीहरू)
- प्रत्येक पाठमा यी समावेश छन्: README दस्तावेजीकरण, कोड नमुनाहरू (Jupyter notebooks)र तस्बिरहरू
- स्वचालित अनुवाद प्रणालीमार्फत बहुभाषिक समर्थन
- पाठहरूमा Python notebooks छन्; क्लाउडका उदाहरणहरूमा मुख्यतः Microsoft Agent Framework प्रयोग गरिएको छ, साथै प्रदायक-विशिष्ट र स्थानीय रनटाइमका अपवादहरू पनि छन्

## सेटअप आदेशहरू

### पूर्वापेक्षाहरू
- Python 3.12 वा सोभन्दा माथि
- Azure सदस्यता (Microsoft Foundry का लागि)
- Azure CLI स्थापना गरी प्रमाणीकरण गरिएको (`az login`)

### प्रारम्भिक सेटअप

1. **रिपोजिटरी क्लोन वा फोर्क गर्नुहोस्:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python भर्चुअल वातावरण बनाउनुहोस् र सक्रिय गर्नुहोस्:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **डिपेन्डेन्सीहरू स्थापना गर्नुहोस्:**
   ```bash
   pip install -r requirements.txt
   ```

4. **वातावरणीय चरहरू सेटअप गर्नुहोस्:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### आवश्यक वातावरणीय चरहरू

का लागि **Microsoft Foundry** (आवश्यक):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundry परियोजनाको endpoint
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` मोडेल डिप्लोयमेन्टको नाम (उदाहरणका लागि, gpt-5-mini)

का लागि **पाठ १६ मा वैकल्पिक खोज एकीकरण**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) सेवाको endpoint
- `AZURE_SEARCH_API_KEY` अवस्थित इन्डेक्सका लागि क्वेरी कुञ्जी। पाठ ०५ को Python notebook ले मेमोरीभित्रको डेटा प्रयोग गर्छ।

प्रमाणीकरण: चलाउनुहोस् `az login` notebooks चलाउनुअघि (प्रयोग गर्छ `AzureCliCredential`).

## विकास कार्यप्रवाह

### Jupyter Notebooks चलाउने

प्रत्येक पाठमा विभिन्न फ्रेमवर्कका लागि धेरै Jupyter notebooks छन्:

1. **Jupyter सुरु गर्नुहोस्:**
   ```bash
   jupyter notebook
   ```

2. **पाठको डाइरेक्टरीमा जानुहोस्** (उदाहरणका लागि, `01-intro-to-ai-agents/code_samples/`)

3. **notebooks खोल्नुहोस् र चलाउनुहोस्:**
   - `*-python-agent-framework.ipynb` Microsoft Agent Framework प्रयोग गरेर (Python)
   - `*-dotnet-agent-framework.ipynb` Microsoft Agent Framework प्रयोग गरेर (.NET)

### Microsoft Agent Framework सँग काम गर्ने

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure सदस्यता आवश्यक छ
- प्रयोग गर्छ `FoundryChatClient` परियोजनाको Responses API का लागि; `as_agent()` इन-प्रोसेस एजेन्ट बनाउँछ, पोर्टल स्रोत होइन।
- अन्तर्निर्मित अवलोकन क्षमतासहित उत्पादनका लागि तयार
- फाइल ढाँचा: `*-python-agent-framework.ipynb`

## परीक्षणका निर्देशनहरू

यो उत्पादन कोड र स्वचालित परीक्षणहरू भएको रिपोजिटरी होइन, बरु उदाहरण कोड भएको शैक्षिक रिपोजिटरी हो। आफ्नो सेटअप र परिवर्तनहरू जाँच्न:

### म्यानुअल परीक्षण

1. **Python वातावरण परीक्षण गर्नुहोस्:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook चल्ने परीक्षण गर्नुहोस्:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **वातावरणीय चरहरू जाँच गर्नुहोस्:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### छुट्टाछुट्टै Notebooks चलाउने

Jupyter मा notebooks खोलेर क्रमशः कोषहरू चलाउनुहोस्। प्रत्येक notebook आफैँमा पूर्ण हुन्छ र यसमा यी समावेश हुन्छन्:
- इम्पोर्ट कथनहरू
- कन्फिगरेसन लोड गर्ने
- एजेन्ट कार्यान्वयनका उदाहरणहरू
- मार्कडाउन कोषहरूमा अपेक्षित आउटपुटहरू

### डिप्लोय गरिएका एजेन्टहरूको स्मोक परीक्षण

Microsoft Foundry मा होस्ट गरिएको एजेन्टका रूपमा एजेन्ट डिप्लोय गरिने पाठहरूमा (01, 04, 05, 16), रिपोमा स्मोक परीक्षणका क्याटलगहरू समावेश छन्, जुन `tests/` मार्फत चलाइन्छन् `.github/workflows/smoke-test.yml` कार्यप्रवाहले [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) कार्य प्रयोग गर्छ। यी डिप्लोयमेन्टपछिको हल्का जाँच हुन् (के एजेन्टमा पहुँच गर्न सकिन्छ र यसले आधारभूत प्रम्प्ट अपेक्षाहरू पालना गर्छ?), र पाठ १० र १६ को मूल्याङ्कन पाइपलाइनलाई पूरक बनाउँछन्। हेर्नुहोस् [परीक्षणहरूको/README.md](./tests/README.md) क्याटलग, पाठ र एजेन्टबीचको सम्बन्धका लागि। पाठ १७ Foundry Local प्रयोग गरेर स्थानीय रूपमा चल्छ र यसमा होस्ट गरिएको endpoint हुँदैन, त्यसैले यसको notebook सिधै चलाएर प्रमाणीकरण गरिन्छ।

## कोड शैली

### Python का परम्पराहरू

- **Python संस्करण**: 3.12+
- **कोड शैली**: मानक Python PEP 8 परम्पराहरू पालना गर्नुहोस्
- **Notebooks**: अवधारणाहरू बुझाउन स्पष्ट मार्कडाउन कोषहरू प्रयोग गर्नुहोस्
- **इम्पोर्टहरू**: मानक लाइब्रेरी, तेस्रो-पक्ष र स्थानीय इम्पोर्टहरू समूहबद्ध गर्नुहोस्

### Jupyter Notebook का परम्पराहरू

- कोड कोषहरूअघि वर्णनात्मक मार्कडाउन कोषहरू राख्नुहोस्
- सन्दर्भका लागि notebooks मा आउटपुटका उदाहरणहरू थप्नुहोस्
- पाठका अवधारणासँग मेल खाने स्पष्ट चर नामहरू प्रयोग गर्नुहोस्
- notebook को कार्यान्वयन क्रम रेखीय राख्नुहोस् (कोष १ → २ → ३...)

### फाइल सङ्गठन

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## निर्माण र परिनियोजन

### दस्तावेजीकरण निर्माण

यो रिपोजिटरीले दस्तावेजीकरणका लागि Markdown प्रयोग गर्छ:
- प्रत्येक पाठको फोल्डरमा README.md फाइलहरू
- रिपोजिटरीको मूल डाइरेक्टरीमा मुख्य README.md
- GitHub Actions मार्फत स्वचालित अनुवाद प्रणाली

### CI/CD पाइपलाइन

यहाँ अवस्थित `.github/workflows/`:

1. **co-op-translator.yml** - ५० भन्दा बढी भाषामा स्वचालित अनुवाद
2. **welcome-issue.yml** - नयाँ issue सिर्जना गर्नेहरूलाई स्वागत गर्छ
3. **welcome-pr.yml** - नयाँ pull request योगदानकर्ताहरूलाई स्वागत गर्छ

### परिनियोजन

यो शैक्षिक रिपोजिटरी हो—यसमा परिनियोजन प्रक्रिया छैन। प्रयोगकर्ताहरूले:
1. रिपोजिटरी फोर्क वा क्लोन गर्न सक्छन्
2. स्थानीय रूपमा वा GitHub Codespaces मा notebooks चलाउन सक्छन्
3. उदाहरणहरू परिमार्जन र प्रयोग गरेर सिक्न सक्छन्

## Pull Request का निर्देशिकाहरू

### पेस गर्नुअघि

1. **आफ्ना परिवर्तनहरू परीक्षण गर्नुहोस्:**
   - प्रभावित notebooks पूरै चलाउनुहोस्
   - सबै कोषहरू त्रुटिबिना चल्ने कुरा सुनिश्चित गर्नुहोस्
   - आउटपुटहरू उपयुक्त छन् कि छैनन् जाँच्नुहोस्

2. **दस्तावेजीकरण अद्यावधिकहरू:**
   - नयाँ अवधारणा थप्दा README.md अद्यावधिक गर्नुहोस्
   - जटिल कोडका लागि notebooks मा टिप्पणीहरू थप्नुहोस्
   - मार्कडाउन कोषहरूले उद्देश्य स्पष्ट पार्ने कुरा सुनिश्चित गर्नुहोस्

3. **फाइल परिवर्तनहरू:**
   - कमिट गर्नबाट जोगिनुहोस् `.env` फाइलहरू (प्रयोग गर्नुहोस् `.env.example`)
   - कमिट नगर्नुहोस् `venv/` वा `__pycache__/` डाइरेक्टरीहरू
   - अवधारणाहरू देखाउने notebook आउटपुटहरू राख्नुहोस्
   - अस्थायी फाइलहरू र ब्याकअप notebooks हटाउनुहोस् (`*-backup.ipynb`)

### PR शीर्षकको ढाँचा

वर्णनात्मक शीर्षकहरू प्रयोग गर्नुहोस्:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### आवश्यक जाँचहरू

- Notebooks त्रुटिबिना चल्नुपर्छ
- README फाइलहरू स्पष्ट र सही हुनुपर्छ
- रिपोजिटरीमा रहेका विद्यमान कोड ढाँचाहरू पालना गर्नुहोस्
- अन्य पाठहरूसँग एकरूपता कायम राख्नुहोस्

## थप टिप्पणीहरू

### सामान्य समस्याहरू

1. **Python संस्करण नमिल्नु:**
   - Python 3.12+ प्रयोग गरिएको सुनिश्चित गर्नुहोस्
   - केही प्याकेजहरू पुराना संस्करणमा काम नगर्न सक्छन्
   - प्रयोग गर्नुहोस् `python3 -m venv` Python संस्करण स्पष्ट रूपमा तोक्न

2. **वातावरणीय चरहरू:**
   - सधैँ सिर्जना गर्नुहोस् `.env` बाट `.env.example`
   - कमिट नगर्नुहोस् `.env` फाइल (यो यहाँ छ `.gitignore`)
   - यसबाट साइन इन गर्नुहोस् `az login` कुञ्जीविहीन Entra ID प्रमाणीकरणका लागि

3. **प्याकेज द्वन्द्वहरू:**
   - नयाँ भर्चुअल वातावरण प्रयोग गर्नुहोस्
   - यहाँबाट स्थापना गर्नुहोस् `requirements.txt` छुट्टाछुट्टै प्याकेजहरूभन्दा
   - केही notebooks लाई तिनका मार्कडाउन कोषहरूमा उल्लेख गरिएका थप प्याकेजहरू आवश्यक पर्न सक्छन्

4. **Azure सेवाहरू:**
   - Azure AI सेवाहरूका लागि सक्रिय सदस्यता आवश्यक हुन्छ
   - केही सुविधाहरू क्षेत्रअनुसार उपलब्ध हुन्छन्
   - तपाईंको Azure OpenAI मोडेल डिप्लोयमेन्टले Responses API समर्थन गर्छ भन्ने सुनिश्चित गर्नुहोस्

### सिकाइ मार्ग

पाठहरूका लागि सिफारिस गरिएको क्रम:
1. **00-course-setup** - वातावरण सेटअप गर्न यहाँबाट सुरु गर्नुहोस्
2. **01-intro-to-ai-agents** - AI एजेन्टका आधारभूत कुरा बुझ्नुहोस्
3. **02-explore-agentic-frameworks** - विभिन्न फ्रेमवर्कबारे सिक्नुहोस्
4. **03-agentic-design-patterns** - मुख्य डिजाइन ढाँचाहरू
5. क्रमाङ्कित पाठहरू क्रमशः अघि बढाउँदै पूरा गर्नुहोस्

### फ्रेमवर्क छनोट

आफ्ना लक्ष्यका आधारमा फ्रेमवर्क र रनटाइम छान्नुहोस्:
- **अधिकांश क्लाउड Python उदाहरणहरू**: Microsoft Agent Framework (MAF) सँग `FoundryChatClient`; `as_agent()` इन-प्रोसेस एजेन्ट बनाउँछ।
- **अपवादहरू**: केही नमुनाहरूले Azure OpenAI लाई सिधै कल गर्छन्, र पाठ १७ ले Foundry Local प्रयोग गर्छ। आवश्यकताका लागि सम्बन्धित पाठको README हेर्नुहोस्।
- **सर्भर-साइड प्रम्प्ट एजेन्टहरू** एजेन्ट संस्करण सिर्जना गर्न स्पष्ट कल आवश्यक पर्छ। फ्रेमवर्क कोड होस्ट गर्नु छुट्टै परिनियोजन चरण हो; पाठ ०२ र १६ हेर्नुहोस्।

### सहायता प्राप्त गर्ने

- सामेल हुनुहोस् [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- विशिष्ट मार्गदर्शनका लागि पाठका README फाइलहरू हेर्नुहोस्
- मुख्य [README.md](./README.md) पाठ्यक्रमको परिचयका लागि हेर्नुहोस्
- हेर्नुहोस् [पाठ्यक्रम सेटअप](./00-course-setup/README.md) विस्तृत सेटअप निर्देशनहरूका लागि

### योगदान गर्ने

यो खुला शैक्षिक परियोजना हो। योगदानको स्वागत छ:
- कोडका उदाहरणहरू सुधार गर्नुहोस्
- टाइपो वा त्रुटिहरू सच्याउनुहोस्
- स्पष्ट पार्ने टिप्पणीहरू थप्नुहोस्
- नयाँ पाठका विषयहरू सुझाउनुहोस्
- थप भाषाहरूमा अनुवाद गर्नुहोस्

हेर्नुहोस् [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) हालका आवश्यकताहरूका लागि।

## परियोजनासम्बन्धी विशेष जानकारी

### बहुभाषिक समर्थन

यो रिपोजिटरीले स्वचालित अनुवाद प्रणाली प्रयोग गर्छ:
- ५० भन्दा बढी भाषाहरू समर्थित
- अनुवादहरू `/translations/<lang-code>/` डाइरेक्टरीहरूमा
- GitHub Actions कार्यप्रवाहले अनुवाद अद्यावधिकहरू सम्हाल्छ
- स्रोत फाइलहरू रिपोजिटरीको मूल डाइरेक्टरीमा अंग्रेजीमा छन्

### पाठको संरचना

प्रत्येक पाठले एकरूप ढाँचा पालना गर्छ:
1. लिङ्कसहितको भिडियो थम्बनेल
2. लिखित पाठ सामग्री (README.md)
3. धेरै फ्रेमवर्कमा कोड नमुनाहरू
4. सिकाइका उद्देश्य र पूर्वापेक्षाहरू
5. लिङ्क गरिएका थप सिकाइ स्रोतहरू

### कोड नमुनाको नामकरण

ढाँचा: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - पाठ १, MAF Python
- `14-sequential.ipynb` - पाठ १४, MAF का उन्नत ढाँचाहरू
- `16-python-agent-framework.ipynb` - पाठ १६, उत्पादनस्तरको ग्राहक सहायता एजेन्ट
- `17-local-agent-foundry-local.ipynb` - पाठ १७, Foundry Local + Qwen प्रयोग गर्ने स्थानीय एजेन्ट

### विशेष डाइरेक्टरीहरू

- `translated_images/` - अनुवादहरूका लागि स्थानीयकरण गरिएका तस्बिरहरू
- `images/` - अंग्रेजी सामग्रीका मूल तस्बिरहरू
- `.devcontainer/` - VS Code विकास कन्टेनरको कन्फिगरेसन
- `.github/` - GitHub Actions कार्यप्रवाह र टेम्प्लेटहरू

### डिपेन्डेन्सीहरू

यहाँका मुख्य प्याकेजहरू `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework र पाठ्यक्रमका एकीकरणहरू
- `azure-ai-projects` - Microsoft Foundry परियोजना र एजेन्ट संस्करणहरू
- `azure-identity` - Azure प्रमाणीकरण (AzureCliCredential)
- `azure-search-documents` - Azure AI Search एकीकरण
- `mcp[cli]` - Model Context Protocol समर्थन

वैकल्पिक रिमोट A2A क्लाइन्टहरूले प्रयोग गर्छन् `agent-framework-a2a` र `a2a-sdk`अलग-अलग पिन गरिएका छन्, यहाँ `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->