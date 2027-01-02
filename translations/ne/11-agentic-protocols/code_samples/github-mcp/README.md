# Github MCP सर्भरको उदाहरण

## विवरण

यो Microsoft Reactor मार्फत आयोजना गरिएको AI Agents Hackathon का लागि तयार गरिएको डेमो हो।

यो उपकरण प्रयोगकर्ताको Github रिपोजिटरीका आधारमा ह्याकाथन परियोजनाहरू सिफारिस गर्न प्रयोग गरिन्छ।
यो यसरी गरिन्छ:

1. **Github Agent** - रिपोजिटरीहरू र तिनका जानकारी प्राप्त गर्न Github MCP Server प्रयोग गरेर।
2. **Hackathon Agent** - Github Agent बाट डेटा लिएर, प्रयोगकर्ताले प्रयोग गरेका प्रोग्रामिङ भाषाहरू र AI Agents hackathon का परियोजना ट्र्याकका आधारमा सिर्जनात्मक ह्याकाथन परियोजनाका विचारहरू निकाल्छ।
3. **Events Agent** - Hackathon Agent को सुझावका आधारमा, Events Agent ले AI Agent Hackathon शृङ्खलाका सान्दर्भिक कार्यक्रमहरू सिफारिस गर्छ।
## कोड चलाउने 

### निर्भरताहरू स्थापना गर्नुहोस्

यो वैकल्पिक Chainlit UI ले Chainlit को अन्तर्निर्मित MCP एकीकरण प्रयोग गर्छ। Chainlit
2.12.0 लाई हाल आवश्यक पर्छ `mcp<2`, जबकि पाठ्यक्रमका अन्य MCP नमुनाहरूले प्रयोग गर्छन्
MCP SDK 2.3.0। यो डेमो आफ्नै भर्चुअल वातावरणमा राख्नुहोस्:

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

## Chainlit Server चलाउने

MCP server सँग जडान गर्न, यो डेमोले च्याट इन्टरफेसका रूपमा Chainlit प्रयोग गर्छ। 

सर्भर चलाउन, टर्मिनलमा निम्न आदेश प्रयोग गर्नुहोस्:

```bash
chainlit run app.py -w
```

यसले तपाईंको Chainlit server लाई यहाँ चलाउनुपर्छ `localhost:8000` साथै तपाईंको Azure AI Search Index मा सामग्री भर्नुपर्छ `event-descriptions.md` सामग्री। 

## MCP Server सँग जडान गर्ने

Github MCP Server सँग जडान गर्न, "Type your message here.." च्याट बाकसको तल रहेको "plug" आइकन चयन गर्नुहोस्:

![MCP Connect](../../../../../translated_images/ne/mcp-chainlit-1.7ed66d648e3cfb28.webp)

त्यसपछि Github MCP Server सँग जडान गर्ने आदेश थप्न "Connect an MCP" मा क्लिक गर्न सक्नुहुन्छ:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

" लाई बदल्नुहोस्[YOUR PERSONAL ACCESS TOKEN]" ले र त्यहाँ आफ्नो वास्तविक Personal Access Token राख्नुहोस्। 

जडान भएपछि, तपाईंले (1) प्लग आइकनको छेउमा जडान भएको पुष्टि गर्ने चिन्ह देख्नुपर्छ। यदि देखिएन भने, यस आदेशसहित chainlit server पुनः सुरु गर्ने प्रयास गर्नुहोस् `chainlit run app.py -w`.

## डेमो प्रयोग गर्ने 

ह्याकाथन परियोजनाहरू सिफारिस गर्ने एजेन्ट कार्यप्रवाह सुरु गर्न, यस्तो सन्देश लेख्न सक्नुहुन्छ: 

"Github प्रयोगकर्ता koreyspace का लागि ह्याकाथन परियोजनाहरू सिफारिस गर्नुहोस्"

Router Agent ले तपाईंको अनुरोध विश्लेषण गरेर कुन एजेन्टहरूको संयोजन (GitHub, Hackathon र Events) तपाईंको प्रश्न सम्हाल्न सबैभन्दा उपयुक्त छ भनेर निर्धारण गर्छ। Github रिपोजिटरीको विश्लेषण, परियोजनाका विचार र सान्दर्भिक प्राविधिक कार्यक्रमका आधारमा व्यापक सिफारिसहरू दिन एजेन्टहरू मिलेर काम गर्छन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->