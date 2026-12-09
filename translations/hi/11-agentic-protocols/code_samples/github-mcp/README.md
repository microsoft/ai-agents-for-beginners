# Github MCP सर्वर उदाहरण

## विवरण

यह Microsoft Reactor के माध्यम से आयोजित AI Agents Hackathon के लिए बनाया गया एक डेमो था।

इन टूल का उपयोग उपयोगकर्ता के Github रिपॉज़िटरी के आधार पर हैकाथॉन परियोजनाओं की अनुशंसा करने के लिए किया जाता है।
यह इस प्रकार किया जाता है:

1. **Github एजेंट** - रिपॉज़िटरी और उनके बारे में जानकारी प्राप्त करने के लिए Github MCP Server का उपयोग करता है।
2. **हैकाथॉन एजेंट** - Github एजेंट से डेटा लेता है और उपयोगकर्ता की परियोजनाओं, उपयोग की गई भाषाओं और AI Agents हैकाथॉन के परियोजना ट्रैक्स के आधार पर रचनात्मक हैकाथॉन परियोजना विचार प्रस्तुत करता है।
3. **इवेंट एजेंट** - हैकाथॉन एजेंट के सुझावों के आधार पर, इवेंट एजेंट AI Agent Hackathon श्रृंखला के प्रासंगिक इवेंट की अनुशंसा करता है।
## कोड चलाना 

### निर्भरताएँ इंस्टॉल करना

यह वैकल्पिक Chainlit UI, Chainlit के अंतर्निहित MCP एकीकरण का उपयोग करता है। Chainlit
2.12.0 के लिए वर्तमान में `mcp<2` आवश्यक है, जबकि पाठ्यक्रम के अन्य MCP नमूने
MCP SDK 2.3.0 का उपयोग करते हैं। इस डेमो को इसके अपने वर्चुअल वातावरण में रखें:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### पर्यावरण चर

यह डेमो Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server और Azure AI Search का उपयोग करता है।

इन टूल का उपयोग करने के लिए उचित पर्यावरण चर सेट करना सुनिश्चित करें:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit सर्वर चलाना

MCP सर्वर से कनेक्ट करने के लिए, यह डेमो चैट इंटरफ़ेस के रूप में Chainlit का उपयोग करता है। 

सर्वर चलाने के लिए, अपने टर्मिनल में निम्नलिखित कमांड का उपयोग करें:

```bash
chainlit run app.py -w
```

इससे आपका Chainlit सर्वर `localhost:8000` पर शुरू होना चाहिए और साथ ही आपके Azure AI Search इंडेक्स में `event-descriptions.md` सामग्री भरनी चाहिए। 

## MCP सर्वर से कनेक्ट करना

Github MCP Server से कनेक्ट करने के लिए, "Type your message here.." चैट बॉक्स के नीचे दिए गए "प्लग" आइकन को चुनें:

![MCP Connect](../../../../../translated_images/hi/mcp-chainlit-1.7ed66d648e3cfb28.webp)

वहाँ से, Github MCP Server से कनेक्ट करने का कमांड जोड़ने के लिए "Connect an MCP" पर क्लिक करें:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" को अपने वास्तविक Personal Access Token से बदलें। 

कनेक्ट करने के बाद, कनेक्शन की पुष्टि के लिए आपको प्लग आइकन के पास (1) दिखना चाहिए। यदि ऐसा न हो, तो `chainlit run app.py -w` के साथ Chainlit सर्वर को रीस्टार्ट करने का प्रयास करें।

## डेमो का उपयोग करना 

हैकाथॉन परियोजनाओं की अनुशंसा करने वाला एजेंट वर्कफ़्लो शुरू करने के लिए, आप इस तरह का संदेश लिख सकते हैं: 

"Github उपयोगकर्ता koreyspace के लिए हैकाथॉन परियोजनाओं की अनुशंसा करें"

Router Agent आपके अनुरोध का विश्लेषण करेगा और तय करेगा कि आपके प्रश्न को संभालने के लिए एजेंटों (GitHub, Hackathon और Events) का कौन-सा संयोजन सबसे उपयुक्त है। GitHub रिपॉज़िटरी विश्लेषण, परियोजना विचार निर्माण और प्रासंगिक तकनीकी इवेंट के आधार पर व्यापक अनुशंसाएँ देने के लिए एजेंट मिलकर काम करते हैं।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->