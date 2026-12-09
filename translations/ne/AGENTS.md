# AGENTS.md

## परियोजना परिचय

यस रिपोजिटरीमा "AI Agents for Beginners" समावेश छ - AI एजेन्ट बनाउन आवश्यक सबै कुरा सिकाउने एक विस्तृत शैक्षिक पाठ्यक्रम। यस पाठ्यक्रममा १८ वटा पाठ छन् (००-१८ क्रमाङ्कित) जसमा आधारभूत सिद्धान्त, डिजाइन प्याटर्न, फ्रेमवर्क, उत्पादन डिप्लोयमेन्ट, स्थानीय/डिभाइसमा चल्ने एजेन्ट र AI एजेन्टको सुरक्षा समेटिएका छन्।

**प्रमुख प्रविधिहरू:**
- Python 3.12+
- अन्तरक्रियात्मक शिक्षाका लागि Jupyter Notebooks
- AI फ्रेमवर्क: Microsoft Agent Framework (MAF)
- क्लाउड प्लेटफर्म: Microsoft Foundry र Microsoft Foundry Agent Service

**संरचना:**
- पाठमा आधारित संरचना (00-18 डाइरेक्टरीहरू)
- प्रत्येक पाठमा README दस्तावेज, कोड नमुनाहरू (Jupyter notebooks), र चित्रहरू समावेश छन्
- स्वचालित अनुवाद प्रणालीमार्फत बहुभाषिक समर्थन
- विभिन्न पाठहरूमा Python notebooks, क्लाउड उदाहरणहरूका लागि मुख्यतः Microsoft Agent Framework प्रयोग गरिएको, प्रदायक-विशिष्ट र स्थानीय रनटाइमका अपवादहरू सहित

## सेटअप कमाण्डहरू

### पूर्वावश्यकताहरू
- Python 3.12 वा उच्च संस्करण
- Azure सदस्यता (Microsoft Foundry का लागि)
- Azure CLI इन्स्टल र प्रमाणीकरण गरिएको (`az login`)

### प्रारम्भिक सेटअप

1. **रिपोजिटरी क्लोन वा फोर्क गर्नुहोस्:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python भर्चुअल वातावरण सिर्जना र सक्रिय गर्नुहोस्:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **निर्भरताहरू इन्स्टल गर्नुहोस्:**
   ```bash
   pip install -r requirements.txt
   ```

4. **वातावरण चरहरू सेट गर्नुहोस्:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### आवश्यक वातावरण चरहरू

यसका लागि **Microsoft Foundry** (आवश्यक):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry परियोजनाको एन्डपोइन्ट
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - मोडेल डिप्लोयमेन्टको नाम (उदाहरणका लागि, gpt-5-mini)

यसका लागि **पाठ १६ मा वैकल्पिक खोज एकीकरण**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) सेवाको एन्डपोइन्ट
- `AZURE_SEARCH_API_KEY` - अवस्थित इन्डेक्सको क्वेरी की। पाठ ०५ को Python notebook ले इन-मेमोरी डेटा प्रयोग गर्छ।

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
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework प्रयोग गर्दै (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework प्रयोग गर्दै (.NET)

### Microsoft Agent Framework सँग काम गर्ने

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure सदस्यता आवश्यक पर्छ
- प्रयोग गर्छ `FoundryChatClient` परियोजनाको Responses API का लागि; `as_agent()` पोर्टल स्रोत नभई प्रक्रियाभित्र चल्ने एजेन्ट सिर्जना गर्छ।
- अन्तर्निहित अवलोकन क्षमतासहित उत्पादनका लागि तयार
- फाइल प्याटर्न: `*-python-agent-framework.ipynb`

## परीक्षण निर्देशनहरू

यो स्वचालित परीक्षण भएको उत्पादन कोडको सट्टा उदाहरण कोड भएको शैक्षिक रिपोजिटरी हो। आफ्नो सेटअप र परिवर्तनहरू प्रमाणित गर्न:

### म्यानुअल परीक्षण

1. **Python वातावरण परीक्षण गर्नुहोस्:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook कार्यान्वयन परीक्षण गर्नुहोस्:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **वातावरण चरहरू प्रमाणित गर्नुहोस्:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### अलग-अलग notebooks चलाउने

Jupyter मा notebooks खोलेर सेलहरू क्रमैसँग चलाउनुहोस्। प्रत्येक notebook स्वतन्त्र छ र यसमा निम्न समावेश छन्:
- आयात कथनहरू
- कन्फिगरेसन लोडिङ
- उदाहरण एजेन्ट कार्यान्वयनहरू
- markdown सेलहरूमा अपेक्षित आउटपुटहरू

### डिप्लोय गरिएका एजेन्टहरूको स्मोक परीक्षण

एजेन्टलाई Microsoft Foundry होस्टेड एजेन्टका रूपमा डिप्लोय गरिएका पाठहरूका लागि (01, 04, 05, 16), रिपोजिटरीमा स्मोक-परीक्षण क्याटलगहरू यसअन्तर्गत राखिएका छन् `tests/` जुन यसद्वारा चलाइन्छन् `.github/workflows/smoke-test.yml` कार्यप्रवाहमार्फत, यस [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) एक्सन प्रयोग गरी। यी डिप्लोयमेन्टपछिको हल्का जाँच हुन् (के एजेन्ट पहुँचयोग्य छ र आधारभूत प्रम्प्ट अपेक्षाहरू पालना गर्छ?), जसले पाठ १० र १६ को मूल्याङ्कन पाइपलाइनलाई पूरक बनाउँछ। हेर्नुहोस् [tests/README.md](./tests/README.md) क्याटलग, पाठ र एजेन्टबीचको म्यापिङका लागि। पाठ १७ Foundry Local सँग स्थानीय रूपमा चल्छ र यसको होस्टेड एन्डपोइन्ट छैन, त्यसैले यसको notebook सीधै चलाएर प्रमाणित गरिन्छ।

## कोड शैली

### Python सम्बन्धी परम्पराहरू

- **Python संस्करण**: 3.12+
- **कोड शैली**: मानक Python PEP 8 परम्पराहरू पालना गर्नुहोस्
- **Notebooks**: अवधारणाहरू बुझाउन स्पष्ट markdown सेलहरू प्रयोग गर्नुहोस्
- **इम्पोर्टहरू**: मानक लाइब्रेरी, तेस्रो पक्ष र स्थानीय इम्पोर्टहरू छुट्टाछुट्टै समूहमा राख्नुहोस्

### Jupyter Notebook सम्बन्धी परम्पराहरू

- कोड सेलहरूभन्दा अघि वर्णनात्मक markdown सेलहरू राख्नुहोस्
- सन्दर्भका लागि notebooks मा आउटपुट उदाहरणहरू थप्नुहोस्
- पाठका अवधारणासँग मेल खाने स्पष्ट चर नामहरू प्रयोग गर्नुहोस्
- notebook को कार्यान्वयन क्रम रैखिक राख्नुहोस् (सेल १ → २ → ३...)

### फाइल व्यवस्थापन

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## बिल्ड र डिप्लोयमेन्ट

### दस्तावेज निर्माण

यस रिपोजिटरीले दस्तावेजका लागि Markdown प्रयोग गर्छ:
- प्रत्येक पाठको फोल्डरमा README.md फाइलहरू
- रिपोजिटरीको मूलमा मुख्य README.md
- GitHub Actions मार्फत स्वचालित अनुवाद प्रणाली

### CI/CD पाइपलाइन

यसमा अवस्थित `.github/workflows/`:

1. **co-op-translator.yml** - ५० भन्दा बढी भाषामा स्वचालित अनुवाद
2. **welcome-issue.yml** - नयाँ issue सिर्जनाकर्ताहरूलाई स्वागत गर्छ
3. **welcome-pr.yml** - नयाँ pull request योगदानकर्ताहरूलाई स्वागत गर्छ

### डिप्लोयमेन्ट

यो शैक्षिक रिपोजिटरी हो - कुनै डिप्लोयमेन्ट प्रक्रिया छैन। प्रयोगकर्ताहरूले:
1. रिपोजिटरी फोर्क वा क्लोन गर्छन्
2. notebooks स्थानीय रूपमा वा GitHub Codespaces मा चलाउँछन्
3. उदाहरणहरू परिमार्जन र प्रयोग गरेर सिक्छन्

## Pull Request दिशानिर्देशहरू

### पेस गर्नुअघि

1. **आफ्ना परिवर्तनहरू परीक्षण गर्नुहोस्:**
   - प्रभावित notebooks पूर्ण रूपमा चलाउनुहोस्
   - सबै सेलहरू त्रुटिबिना चल्छन् भनी प्रमाणित गर्नुहोस्
   - आउटपुटहरू उपयुक्त छन् भनी जाँच गर्नुहोस्

2. **दस्तावेज अद्यावधिक:**
   - नयाँ अवधारणाहरू थप्दा README.md अद्यावधिक गर्नुहोस्
   - जटिल कोडका लागि notebooks मा टिप्पणीहरू थप्नुहोस्
   - markdown सेलहरूले उद्देश्य बुझाउँछन् भनी सुनिश्चित गर्नुहोस्

3. **फाइल परिवर्तनहरू:**
   - कमिट नगर्नुहोस् `.env` फाइलहरू (प्रयोग गर्नुहोस् `.env.example`)
   - कमिट नगर्नुहोस् `venv/` वा `__pycache__/` डाइरेक्टरीहरू
   - अवधारणाहरू देखाउँदा notebook का आउटपुटहरू राख्नुहोस्
   - अस्थायी फाइलहरू र ब्याकअप notebooks हटाउनुहोस् (`*-backup.ipynb`)

### PR शीर्षक ढाँचा

वर्णनात्मक शीर्षकहरू प्रयोग गर्नुहोस्:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### आवश्यक जाँचहरू

- Notebooks त्रुटिबिना चल्नुपर्छ
- README फाइलहरू स्पष्ट र सही हुनुपर्छ
- रिपोजिटरीमा अवस्थित कोड प्याटर्नहरू पालना गर्नुहोस्
- अन्य पाठहरूसँग एकरूपता कायम राख्नुहोस्

## थप टिप्पणीहरू

### सामान्य समस्याहरू

1. **Python संस्करण नमिल्नु:**
   - Python 3.12+ प्रयोग भएको सुनिश्चित गर्नुहोस्
   - केही प्याकेजहरू पुराना संस्करणहरूसँग काम नगर्न सक्छन्
   - प्रयोग गर्नुहोस् `python3 -m venv` Python संस्करण स्पष्ट रूपमा निर्दिष्ट गर्न

2. **वातावरण चरहरू:**
   - सधैं सिर्जना गर्नुहोस् `.env` यसबाट `.env.example`
   - कमिट नगर्नुहोस् `.env` फाइल (यो यसमा छ `.gitignore`)
   - यसबाट साइन इन गर्नुहोस् `az login` कीविहीन Entra ID प्रमाणीकरणका लागि

3. **प्याकेज द्वन्द्वहरू:**
   - नयाँ भर्चुअल वातावरण प्रयोग गर्नुहोस्
   - यसबाट इन्स्टल गर्नुहोस् `requirements.txt` अलग-अलग प्याकेजहरूको सट्टा
   - केही notebooks लाई तिनका markdown सेलहरूमा उल्लेख गरिएका थप प्याकेजहरू आवश्यक पर्न सक्छन्

4. **Azure सेवाहरू:**
   - Azure AI सेवाहरूलाई सक्रिय सदस्यता आवश्यक पर्छ
   - केही सुविधाहरू क्षेत्र-विशिष्ट छन्
   - तपाईंको Azure OpenAI मोडेल डिप्लोयमेन्टले Responses API समर्थन गर्छ भनी सुनिश्चित गर्नुहोस्

### सिकाइ मार्ग

पाठहरूमा अघि बढ्ने सिफारिस गरिएको क्रम:
1. **00-course-setup** - वातावरण सेटअपका लागि यहाँबाट सुरु गर्नुहोस्
2. **01-intro-to-ai-agents** - AI एजेन्टका आधारभूत कुरा बुझ्नुहोस्
3. **02-explore-agentic-frameworks** - विभिन्न फ्रेमवर्कबारे सिक्नुहोस्
4. **03-agentic-design-patterns** - मुख्य डिजाइन प्याटर्नहरू
5. क्रमाङ्कित पाठहरू क्रमैसँग जारी राख्नुहोस्

### फ्रेमवर्क छनोट

आफ्ना लक्ष्यअनुसार फ्रेमवर्क र रनटाइम छान्नुहोस्:
- **धेरैजसो क्लाउड Python उदाहरणहरू**: Microsoft Agent Framework (MAF) यससँग `FoundryChatClient`; `as_agent()` ले प्रक्रियाभित्र चल्ने एजेन्ट सिर्जना गर्छ।
- **अपवादहरू**: केही नमुनाहरूले Azure OpenAI लाई सीधै कल गर्छन्, र पाठ १७ ले Foundry Local प्रयोग गर्छ। पूर्वावश्यकताहरूका लागि पाठको README जाँच गर्नुहोस्।
- **सर्भर-साइड प्रम्प्ट एजेन्टहरू** लाई स्पष्ट एजेन्ट-संस्करण सिर्जना कल आवश्यक पर्छ। फ्रेमवर्क कोड होस्ट गर्नु छुट्टै डिप्लोयमेन्ट चरण हो; पाठ ०२ र १६ हेर्नुहोस्।

### मद्दत प्राप्त गर्ने

- यसमा सहभागी हुनुहोस्: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- विशेष मार्गदर्शनका लागि पाठका README फाइलहरू हेर्नुहोस्
- मुख्य [README.md](./README.md) मा पाठ्यक्रमको परिचय हेर्नुहोस्
- हेर्नुहोस् [Course Setup](./00-course-setup/README.md) विस्तृत सेटअप निर्देशनहरूका लागि

### योगदान

यो खुला शैक्षिक परियोजना हो। योगदानलाई स्वागत छ:
- कोड उदाहरणहरू सुधार गर्नुहोस्
- टाइपका गल्ती वा त्रुटिहरू सच्याउनुहोस्
- स्पष्ट पार्ने टिप्पणीहरू थप्नुहोस्
- नयाँ पाठका विषयहरू सुझाव दिनुहोस्
- थप भाषाहरूमा अनुवाद गर्नुहोस्

हेर्नुहोस् [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) हालका आवश्यकताहरूका लागि।

## परियोजना-विशिष्ट सन्दर्भ

### बहुभाषिक समर्थन

यस रिपोजिटरीले स्वचालित अनुवाद प्रणाली प्रयोग गर्छ:
- ५० भन्दा बढी भाषाहरू समर्थित
- अनुवादहरू यी `/translations/<lang-code>/` डाइरेक्टरीहरूमा छन्
- GitHub Actions कार्यप्रवाहले अनुवाद अद्यावधिकहरू व्यवस्थापन गर्छ
- स्रोत फाइलहरू रिपोजिटरीको मूलमा अङ्ग्रेजीमा छन्

### पाठ संरचना

प्रत्येक पाठले एकरूप ढाँचा पछ्याउँछ:
1. लिङ्कसहितको भिडियो थम्बनेल
2. लिखित पाठ सामग्री (README.md)
3. धेरै फ्रेमवर्कमा कोड नमुनाहरू
4. सिकाइ उद्देश्यहरू र पूर्वावश्यकताहरू
5. थप सिकाइ स्रोतहरूको लिङ्क

### कोड नमुना नामकरण

ढाँचा: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - पाठ १, MAF Python
- `14-sequential.ipynb` - पाठ १४, MAF उन्नत प्याटर्नहरू
- `16-python-agent-framework.ipynb` - पाठ १६, उत्पादन ग्राहक-सहायता एजेन्ट
- `17-local-agent-foundry-local.ipynb` - पाठ १७, Foundry Local + Qwen सहितको स्थानीय एजेन्ट

### विशेष डाइरेक्टरीहरू

- `translated_images/` - अनुवादका लागि स्थानीयकृत चित्रहरू
- `images/` - अङ्ग्रेजी सामग्रीका लागि मूल चित्रहरू
- `.devcontainer/` - VS Code विकास कन्टेनर कन्फिगरेसन
- `.github/` - GitHub Actions कार्यप्रवाह र टेम्प्लेटहरू

### निर्भरताहरू

यसका प्रमुख प्याकेजहरू `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework र पाठ्यक्रम एकीकरणहरू
- `azure-ai-projects` - Microsoft Foundry परियोजनाहरू र एजेन्ट संस्करणहरू
- `azure-identity` - Azure प्रमाणीकरण (AzureCliCredential)
- `azure-search-documents` - Azure AI Search एकीकरण
- `mcp[cli]` - Model Context Protocol समर्थन

वैकल्पिक रिमोट A2A क्लाइन्टहरूले प्रयोग गर्छन् `agent-framework-a2a` र `a2a-sdk`, जसका संस्करणहरू छुट्टै यसमा निश्चित गरिएका छन् `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->