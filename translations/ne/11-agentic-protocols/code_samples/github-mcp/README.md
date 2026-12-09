# Github MCP सर्भरको उदाहरण

## विवरण

यो Microsoft Reactor मार्फत आयोजना गरिएको AI Agents Hackathon का लागि बनाइएको डेमो थियो।

यी उपकरणहरू प्रयोगकर्ताको Github रिपोजिटरीका आधारमा ह्याकाथन परियोजनाहरू सिफारिस गर्न प्रयोग गरिन्छ।
यो यसरी गरिन्छ:

1. **Github Agent** - रिपोजिटरीहरू र तिनबारेको जानकारी प्राप्त गर्न Github MCP Server प्रयोग गर्छ।
2. **Hackathon Agent** - Github Agent बाट डेटा लिन्छ र प्रयोगकर्ताका परियोजना, प्रयोग गरिएका भाषाहरू र AI Agents hackathon का परियोजना ट्र्याकका आधारमा सिर्जनात्मक ह्याकाथन परियोजनाका विचारहरू प्रस्तुत गर्छ।
3. **Events Agent** - ह्याकाथन एजेन्टहरूको सुझावका आधारमा, events agent ले AI Agent Hackathon शृङ्खलाका सान्दर्भिक कार्यक्रमहरू सिफारिस गर्छ।
## कोड चलाउने 

### निर्भरताहरू स्थापना गर्नुहोस्

यो वैकल्पिक Chainlit UI ले Chainlit को अन्तर्निर्मित MCP एकीकरण प्रयोग गर्छ। Chainlit
2.12.0 लाई हाल `mcp<2` आवश्यक पर्छ, जबकि कोर्सका अन्य MCP नमुनाहरूले
MCP SDK 2.3.0 प्रयोग गर्छन्। यो डेमोलाई आफ्नै भर्चुअल वातावरणमा राख्नुहोस्:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### वातावरणीय चरहरू

यो डेमोले Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server र Azure AI Search प्रयोग गर्छ।

यी उपकरणहरू प्रयोग गर्न आवश्यक वातावरणीय चरहरू सेट गरिएको सुनिश्चित गर्नुहोस्:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit सर्भर चलाउने

MCP सर्भरमा जडान हुन, यो डेमोले च्याट इन्टरफेसका रूपमा Chainlit प्रयोग गर्छ। 

सर्भर चलाउन, आफ्नो टर्मिनलमा निम्न आदेश प्रयोग गर्नुहोस्:

```bash
chainlit run app.py -w
```

यसले `localhost:8000` मा तपाईंको Chainlit सर्भर सुरु गर्नुका साथै `event-descriptions.md` सामग्रीले तपाईंको Azure AI Search Index भर्नेछ। 

## MCP सर्भरमा जडान गर्ने

Github MCP Server मा जडान हुन, "Type your message here.." च्याट बाकसको तल रहेको "plug" आइकन चयन गर्नुहोस्:

![MCP जडान](../../../../../translated_images/ne/mcp-chainlit-1.7ed66d648e3cfb28.webp)

त्यसपछि "Connect an MCP" मा क्लिक गरेर Github MCP Server मा जडान गर्ने आदेश थप्न सक्नुहुन्छ:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" लाई आफ्नो वास्तविक Personal Access Token ले बदल्नुहोस्। 

जडान गरेपछि, जडान भएको पुष्टि गर्न plug आइकनको छेउमा (1) देखिनुपर्छ। यदि देखिएन भने, `chainlit run app.py -w` प्रयोग गरेर chainlit सर्भर पुनः सुरु गर्ने प्रयास गर्नुहोस्।

## डेमो प्रयोग गर्ने 

ह्याकाथन परियोजनाहरू सिफारिस गर्ने एजेन्ट कार्यप्रवाह सुरु गर्न, यस्तो सन्देश टाइप गर्न सक्नुहुन्छ: 

"Github प्रयोगकर्ता koreyspace का लागि ह्याकाथन परियोजनाहरू सिफारिस गर्नुहोस्"

Router Agent ले तपाईंको अनुरोध विश्लेषण गरी तपाईंको प्रश्न सम्हाल्न कुन एजेन्टहरूको संयोजन (GitHub, Hackathon र Events) सबैभन्दा उपयुक्त छ भनेर निर्धारण गर्नेछ। GitHub रिपोजिटरी विश्लेषण, परियोजना विचार निर्माण र सान्दर्भिक प्रविधि कार्यक्रमहरूका आधारमा व्यापक सिफारिसहरू प्रदान गर्न एजेन्टहरू सँगै काम गर्छन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->