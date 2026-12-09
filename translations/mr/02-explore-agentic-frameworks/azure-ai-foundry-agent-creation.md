# Microsoft Foundry मध्ये एजंट तयार करा

या सरावात, तुम्ही Microsoft Foundry प्रोजेक्टमध्ये प्रॉम्प्ट एजंट तयार करता आणि काल्पनिक फ्लाइट माहितीसह त्याची चाचणी करता. Foundry मॉडेलची आवृत्ती, सूचना आणि साधने संग्रहित करते, त्यानंतर तुम्ही त्याला विनंती करता तेव्हा प्रॉम्प्ट-एजंट लूप चालवते. हा सराव वास्तविक विमान कंपनीशी जोडला जात नाही किंवा फ्लाइट बुक करत नाही.

## पूर्वतयारी

- Azure सदस्यता आणि डिप्लॉय केलेले चॅट मॉडेल असलेला Microsoft Foundry प्रोजेक्ट.
- प्रोजेक्टवरील **Foundry User** भूमिका. साइन इन करण्यासाठी आणि प्रवेशाची पडताळणी करण्यासाठी [Course Setup](../00-course-setup/README.md) चे अनुसरण करा.
- तुमच्या प्रोजेक्टच्या प्रदेशात उपलब्ध असलेले मॉडेल डिप्लॉयमेंट. मॉडेल कॉलसाठी शुल्क आकारले जाऊ शकते.

## प्रॉम्प्ट एजंट तयार करा

1. [Microsoft Foundry](https://ai.azure.com) उघडा आणि तुमचा प्रोजेक्ट निवडा.
2. प्रोजेक्टच्या मुख्यपृष्ठावर, **Build an agent** अंतर्गत, **Create an agent** निवडा.
3. `flight-assistant-demo` सारखे एक अद्वितीय एजंट नाव प्रविष्ट करा.
4. डिप्लॉय केलेले मॉडेल निवडा.
5. यासारख्या सूचना जोडा:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. एजंट प्लेग्राउंड उघडण्यासाठी **Create** निवडा. विचारल्यास एजंटची व्याख्या तपासा आणि जतन करा.

## अनेक टप्प्यांच्या संभाषणाची चाचणी करा

1. विचारा: `What time does Northstar 204 depart?`
2. पुढचा प्रश्न विचारा: `Which cities does it connect?`
3. एजंट काल्पनिक सूचनांवरून उत्तर देतो आणि त्याच संभाषणातील पुढचा प्रश्न समजतो याची खात्री करा.

एजंटकडे रिअल-टाइम फ्लाइट डेटा नाही. त्याची उत्तरे सूचना-आधारित प्रॉम्प्ट एजंट कसा वागतो हे दाखवतात; ती प्रवासविषयक माहिती नाहीत.

## Microsoft Copilot harness पूर्वावलोकन वापरून पाहा

Microsoft Copilot harness हा **नवीन प्रॉम्प्ट एजंटसाठी** एक ऐच्छिक रनटाइम आहे, वेगळा एजंट प्रकार नाही. पोर्टलमध्ये तो वापरून पाहण्यासाठी, दुसरा प्रॉम्प्ट एजंट तयार करा आणि तयार करताना **Use the Microsoft Copilot harness** निवडा. सध्याच्या पूर्वावलोकनात तुम्ही विद्यमान एजंटला या रनटाइमवर स्विच करू शकत नाही.

प्रोजेक्ट समर्थित प्रदेशात असणे आणि त्यात रीझनिंग व टूल कॉलिंगला समर्थन देणारे मॉडेल असणे आवश्यक आहे. सेवा आणि संस्थेच्या धोरणांच्या अधीन राहून, पूर्वावलोकनामध्ये विलग वर्कस्पेस साधने डीफॉल्टनुसार सक्षम असतात. काल्पनिक डेटासह चाचणी करा, [Copilot harness guide](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) मधील पूर्वावलोकनाच्या मर्यादा तपासा आणि उत्पादन कार्यभारांसाठी हे पूर्वावलोकन वापरू नका.

SDK पद्धतीसाठी, चालवता येणारा [prompt-agent harness sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) पहा. तो अद्वितीय नावाचा एजंट तयार करतो, एजंट-व्याप्त Responses एंडपॉइंटद्वारे त्याला विनंती करतो आणि संभाषण व एजंट काढून टाकतो.

## तुम्हाला स्वतःचा कोड हवा असल्यास होस्ट केलेला एजंट निवडा

होस्ट केलेला एजंट हा वेगळा डिप्लॉयमेंट मार्ग आहे: तुम्ही ॲप्लिकेशन कोड आणि फ्रेमवर्क पुरवता आणि Foundry त्यातून तयार झालेली सेवा चालवते. डिप्लॉयमेंटसाठी अतिरिक्त प्रोजेक्ट परवानग्या आणि सेवा सेटअप आवश्यक आहेत; केवळ प्रॉम्प्ट-एजंट व्याख्या किंवा स्थानिक `ResponsesHostServer` कोड डिप्लॉय करत नाही.

सध्याच्या [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) आणि त्यातील [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) चे अनुसरण करा. त्यामध्ये प्रोजेक्ट परवानग्या, मॉडेल आणि ट्रेसिंगच्या पूर्वतयारी, डिप्लॉयमेंट, विनंती आणि क्लीनअप यांचे दस्तऐवजीकरण आहे. स्थानिक फ्रेमवर्क एजंट आणि डिप्लॉय केलेले एजंट यांमधील फरकासाठी [Lesson 16](../16-deploying-scalable-agents/README.md) पहा.

## क्लीनअप

डेमो एजंटची यापुढे गरज नसल्यास, तुम्ही तयार केलेला तोच हटवा. इतर धडे किंवा शिकणारे वापरत असल्यास, सामायिक प्रोजेक्ट आणि मॉडेल डिप्लॉयमेंट ठेवून द्या. SDK harness नमुना त्याने तयार केलेली आवृत्ती आणि संभाषण आपोआप काढून टाकतो.

## पुढील वाचन

- [प्रॉम्प्ट एजंट तयार करा](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry मधील प्रॉम्प्ट एजंट](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [प्रॉम्प्ट एजंटसह Microsoft Copilot harness वापरा (पूर्वावलोकन)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [होस्ट केलेला एजंट डिप्लॉय करा](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry भूमिका-आधारित प्रवेश नियंत्रण](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->