# Microsoft Foundry मध्ये एजंट तयार करा

या सरावात, तुम्ही Microsoft Foundry प्रकल्पात प्रॉम्प्ट एजंट तयार करता आणि काल्पनिक विमान-प्रवासाच्या माहितीसह त्याची चाचणी घेता. Foundry मॉडेलची एक आवृत्ती, सूचना आणि साधने साठवते, आणि तुम्ही एजंट चालवल्यावर प्रॉम्प्ट-एजंट लूप चालवते. हा सराव कोणत्याही वास्तविक विमानकंपनीशी जोडला जात नाही किंवा विमानप्रवासाचे बुकिंग करत नाही.

## पूर्वतयारी

- Azure सदस्यता आणि चॅट मॉडेल तैनात केलेला Microsoft Foundry प्रकल्प.
- प्रकल्पातील **Foundry User** भूमिका. साइन इन करण्यासाठी आणि प्रवेशाची पडताळणी करण्यासाठी [कोर्स सेटअप](../00-course-setup/README.md) चे अनुसरण करा.
- तुमच्या प्रकल्पाच्या प्रदेशात उपलब्ध असलेली मॉडेल तैनाती. मॉडेल कॉलसाठी शुल्क लागू शकते.

## प्रॉम्प्ट एजंट तयार करा

1. उघडा [Microsoft Foundry](https://ai.azure.com) आणि तुमचा प्रकल्प निवडा.
2. प्रकल्पाच्या मुख्यपृष्ठावर, **एजंट तयार करा**, या विभागात **एजंट तयार करा**.
3. यासारखे वेगळे एजंट नाव प्रविष्ट करा: `flight-assistant-demo`.
4. तैनात केलेले मॉडेल निवडा.
5. यासारख्या सूचना जोडा:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. निवडा **तयार करा** एजंट प्लेग्राउंड उघडण्यासाठी. सूचित केल्यास एजंटची व्याख्या तपासा आणि जतन करा.

## अनेक टप्प्यांतील संभाषणाची चाचणी घ्या

1. विचारा: `What time does Northstar 204 depart?`
2. पुढील प्रश्न विचारा: `Which cities does it connect?`
3. एजंट काल्पनिक सूचनांमधून उत्तर देतो आणि त्याच संभाषणातील पुढील प्रश्न समजतो याची खात्री करा.

एजंटकडे विमानांच्या उड्डाणांची रिअल-टाइम माहिती नाही. त्याची उत्तरे सूचनांवर आधारित प्रॉम्प्ट एजंट कसा वागतो हे दाखवतात; ती प्रवासविषयक माहिती नाहीत.

## Microsoft Copilot harness पूर्वावलोकन वापरून पाहा

Microsoft Copilot harness हा यासाठीचा पर्यायी रनटाइम आहे: **नवीन प्रॉम्प्ट एजंट**, तो वेगळ्या प्रकारचा एजंट नाही. पोर्टलमध्ये वापरून पाहण्यासाठी, आणखी एक प्रॉम्प्ट एजंट तयार करा आणि तयार करताना निवडा: **Microsoft Copilot harness वापरा** या पूर्वावलोकनात, आधीपासून अस्तित्वात असलेल्या एजंटला या रनटाइमवर स्विच करता येत नाही.

प्रकल्प समर्थित प्रदेशात असणे आणि त्यात तर्कक्षमता व साधन-कॉलिंगला समर्थन देणारे मॉडेल असणे आवश्यक आहे. सेवा आणि संस्थेच्या धोरणाच्या अधीन राहून, हे पूर्वावलोकन डीफॉल्टनुसार पृथक कार्यक्षेत्र साधने सक्षम करते. काल्पनिक डेटासह चाचणी करा, मधील पूर्वावलोकन मर्यादा तपासा: [Copilot harness मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)आणि उत्पादन कामांसाठी हे पूर्वावलोकन वापरू नका.

SDK पद्धतीसाठी, चालवता येणारा नमुना पहा: [प्रॉम्प्ट-एजंट harness नमुना](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)तो अद्वितीय नावाचा एजंट तयार करतो, एजंट-विशिष्ट Responses एंडपॉइंटद्वारे त्याला चालवतो आणि संभाषण तसेच एजंट काढून टाकतो.

## तुमचा स्वतःचा कोड आवश्यक असल्यास होस्ट केलेला एजंट निवडा

होस्ट केलेला एजंट हा वेगळा तैनाती मार्ग आहे: तुम्ही अनुप्रयोगाचा कोड आणि फ्रेमवर्क पुरवता, आणि Foundry त्यातून तयार होणारी सेवा चालवते. तैनातीसाठी अतिरिक्त प्रकल्प परवानग्या आणि सेवा सेटअप आवश्यक आहेत; प्रॉम्प्ट-एजंटची व्याख्या किंवा स्थानिक `ResponsesHostServer` हे एकट्याने कोड तैनात करत नाही.

सध्याच्या [होस्ट केलेल्या एजंटसाठीची द्रुत प्रारंभ मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) आणि तिच्यातील [Microsoft Agent Framework Responses नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)यांचे अनुसरण करा. यात प्रकल्प परवानग्या, मॉडेल आणि ट्रेसिंगसाठीच्या पूर्वतयारी, तैनाती, आवाहन आणि साफसफाई यांचे दस्तऐवजीकरण आहे. स्थानिक फ्रेमवर्क एजंट आणि तैनात केलेल्या एजंटमधील फरकासाठी, धडा १६ पहा: [धडा १६](../16-deploying-scalable-agents/README.md).

## साफसफाई

यापुढे गरज नसल्यास, तुम्ही तयार केलेला डेमो एजंटच हटवा. इतर धडे किंवा शिकणारे वापरत असल्यास सामायिक प्रकल्प आणि मॉडेल तैनाती कायम ठेवा. SDK harness नमुना त्याने तयार केलेली आवृत्ती आणि संभाषण आपोआप काढून टाकतो.

## पुढील वाचन

- [प्रॉम्प्ट एजंट तयार करा](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry मधील प्रॉम्प्ट एजंट](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [प्रॉम्प्ट एजंटसह Microsoft Copilot harness वापरा (पूर्वावलोकन)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [होस्ट केलेला एजंट तैनात करा](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry भूमिका-आधारित प्रवेश नियंत्रण](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->