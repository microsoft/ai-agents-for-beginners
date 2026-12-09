# Github MCP सर्व्हरचे उदाहरण

## वर्णन

हा Microsoft Reactor द्वारे आयोजित AI Agents Hackathon साठी तयार केलेला डेमो होता.

वापरकर्त्याच्या Github रिपॉझिटरीजच्या आधारे हॅकाथॉन प्रकल्पांची शिफारस करण्यासाठी या साधनांचा वापर केला जातो.
हे असे केले जाते:

1. **Github Agent** - रिपॉझिटरीज आणि त्यांच्याविषयीची माहिती मिळवण्यासाठी Github MCP Server वापरतो.
2. **Hackathon Agent** - Github Agent कडून डेटा घेतो आणि वापरकर्त्याच्या प्रकल्पांवर, वापरलेल्या भाषांवर आणि AI Agents हॅकाथॉनच्या प्रकल्प ट्रॅक्सवर आधारित सर्जनशील हॅकाथॉन प्रकल्प कल्पना सुचवतो.
3. **Events Agent** - हॅकाथॉन एजंटच्या सूचनेच्या आधारे, इव्हेंट्स एजंट AI Agent Hackathon मालिकेतील संबंधित इव्हेंट्सची शिफारस करतो.
## कोड चालवणे

### अवलंबित्वे स्थापित करा

हा पर्यायी Chainlit UI, Chainlit चे अंगभूत MCP एकत्रीकरण वापरतो. Chainlit
2.12.0 साठी सध्या `mcp<2` आवश्यक आहे, तर कोर्समधील इतर MCP नमुने
MCP SDK 2.3.0 वापरतात. हा डेमो त्याच्या स्वतःच्या व्हर्च्युअल एन्व्हायर्नमेंटमध्ये ठेवा:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### एन्व्हायर्नमेंट व्हेरिएबल्स

हा डेमो Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server आणि Azure AI Search वापरतो.

ही साधने वापरण्यासाठी योग्य एन्व्हायर्नमेंट व्हेरिएबल्स सेट केलेली असल्याची खात्री करा:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit सर्व्हर चालवणे

MCP सर्व्हरशी कनेक्ट होण्यासाठी, हा डेमो चॅट इंटरफेस म्हणून Chainlit वापरतो.

सर्व्हर चालवण्यासाठी, तुमच्या टर्मिनलमध्ये पुढील कमांड वापरा:

```bash
chainlit run app.py -w
```

यामुळे तुमचा Chainlit सर्व्हर `localhost:8000` वर सुरू होईल आणि तुमचा Azure AI Search Index `event-descriptions.md` सामग्रीने भरला जाईल.

## MCP सर्व्हरशी कनेक्ट करणे

Github MCP Server शी कनेक्ट होण्यासाठी, "Type your message here.." चॅट बॉक्सच्या खाली असलेले "plug" आयकॉन निवडा:

![MCP कनेक्ट](../../../../../translated_images/mr/mcp-chainlit-1.7ed66d648e3cfb28.webp)

तिथून, Github MCP Server शी कनेक्ट होण्यासाठी कमांड जोडण्यासाठी तुम्ही "Connect an MCP" वर क्लिक करू शकता:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" च्या जागी तुमचा खरा Personal Access Token भरा.

कनेक्ट केल्यानंतर, कनेक्शन यशस्वी झाल्याची पुष्टी करण्यासाठी प्लग आयकॉनच्या पुढे (1) दिसेल. तसे न दिसल्यास, `chainlit run app.py -w` वापरून chainlit सर्व्हर पुन्हा सुरू करून पाहा.

## डेमो वापरणे

हॅकाथॉन प्रकल्पांची शिफारस करणारा एजंट वर्कफ्लो सुरू करण्यासाठी, तुम्ही असा संदेश टाइप करू शकता:

"Github वापरकर्ता koreyspace साठी हॅकाथॉन प्रकल्पांची शिफारस करा"

Router Agent तुमच्या विनंतीचे विश्लेषण करून तुमची चौकशी हाताळण्यासाठी कोणते एजंट्सचे संयोजन (GitHub, Hackathon आणि Events) सर्वाधिक योग्य आहे ते ठरवेल. GitHub रिपॉझिटरी विश्लेषण, प्रकल्प कल्पना आणि संबंधित तंत्रज्ञान इव्हेंट्सवर आधारित सर्वसमावेशक शिफारसी देण्यासाठी एजंट्स एकत्र काम करतात.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->