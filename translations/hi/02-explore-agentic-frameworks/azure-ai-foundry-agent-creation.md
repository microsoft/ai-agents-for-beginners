# Microsoft Foundry में एक एजेंट बनाएँ

इस अभ्यास में, आप Microsoft Foundry प्रोजेक्ट में एक प्रॉम्प्ट एजेंट बनाते हैं और काल्पनिक उड़ान जानकारी के साथ उसका परीक्षण करते हैं। Foundry मॉडल, निर्देशों और टूल का एक संस्करण संग्रहीत करता है, फिर आपके द्वारा एजेंट को आमंत्रित करने पर प्रॉम्प्ट-एजेंट लूप चलाता है। यह अभ्यास किसी वास्तविक एयरलाइन से कनेक्ट नहीं होता और न ही उड़ानें बुक करता है।

## आवश्यकताएँ

- एक Azure सदस्यता और परिनियोजित चैट मॉडल वाला Microsoft Foundry प्रोजेक्ट।
- प्रोजेक्ट पर **Foundry User** भूमिका। साइन इन करने और पहुँच की पुष्टि करने के लिए [Course Setup](../00-course-setup/README.md) का पालन करें।
- आपके प्रोजेक्ट के क्षेत्र में मॉडल परिनियोजन उपलब्ध होना चाहिए। मॉडल कॉल पर शुल्क लग सकता है।

## प्रॉम्प्ट एजेंट बनाएँ

1. खोलें [Microsoft Foundry](https://ai.azure.com) और अपना प्रोजेक्ट चुनें।
2. प्रोजेक्ट के होम पेज पर, **एजेंट बनाएँ**, के अंतर्गत **एजेंट बनाएँ**.
3. एक विशिष्ट एजेंट नाम दर्ज करें, जैसे `flight-assistant-demo`.
4. परिनियोजित मॉडल चुनें।
5. इस तरह के निर्देश जोड़ें:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. चुनें **बनाएँ** एजेंट प्लेग्राउंड खोलने के लिए। संकेत मिलने पर एजेंट की परिभाषा की समीक्षा करें और उसे सहेजें।

## कई चरणों वाली बातचीत का परीक्षण करें

1. पूछें: `What time does Northstar 204 depart?`
2. आगे का प्रश्न पूछें: `Which cities does it connect?`
3. पुष्टि करें कि एजेंट काल्पनिक निर्देशों के आधार पर उत्तर देता है और उसी बातचीत में आगे पूछे गए प्रश्न को समझता है।

एजेंट के पास उड़ानों की वास्तविक समय की जानकारी नहीं है। इसके उत्तर यह दिखाते हैं कि निर्देशों पर आधारित प्रॉम्प्ट एजेंट कैसे काम करता है; ये यात्रा संबंधी जानकारी नहीं हैं।

## Microsoft Copilot harness का पूर्वावलोकन आज़माएँ

Microsoft Copilot harness, **नए प्रॉम्प्ट एजेंट**, के लिए एक वैकल्पिक रनटाइम है, अलग प्रकार का एजेंट नहीं। पोर्टल में इसे आज़माने के लिए, एक और प्रॉम्प्ट एजेंट बनाएँ और निर्माण के दौरान **Microsoft Copilot harness का उपयोग करें** चुनें। मौजूदा पूर्वावलोकन में आप किसी मौजूदा एजेंट को इस रनटाइम पर स्विच नहीं कर सकते।

प्रोजेक्ट किसी समर्थित क्षेत्र में होना चाहिए और उसमें ऐसा मॉडल होना चाहिए जो तर्क-विचार और टूल कॉलिंग का समर्थन करता हो। पूर्वावलोकन में डिफ़ॉल्ट रूप से पृथक वर्कस्पेस टूल सक्षम होते हैं, जो सेवा और संगठन की नीतियों के अधीन हैं। काल्पनिक डेटा के साथ परीक्षण करें, [Copilot harness मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)में पूर्वावलोकन की सीमाएँ देखें, और उत्पादन कार्यभार के लिए इस पूर्वावलोकन का उपयोग न करें।

SDK पथ के लिए, चलाए जा सकने वाले [प्रॉम्प्ट-एजेंट harness नमूने](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)को देखें। यह एक विशिष्ट नाम वाला एजेंट बनाता है, एजेंट-स्कोप वाले Responses endpoint के माध्यम से उसे आमंत्रित करता है, और बातचीत तथा एजेंट को हटा देता है।

## जब आपको अपना कोड चाहिए, तब होस्टेड एजेंट चुनें

होस्टेड एजेंट परिनियोजन का एक अलग तरीका है: आप एप्लिकेशन कोड और फ़्रेमवर्क देते हैं, और Foundry उससे बनी सेवा चलाता है। परिनियोजन के लिए अतिरिक्त प्रोजेक्ट अनुमतियों और सेवा सेटअप की आवश्यकता होती है; प्रॉम्प्ट-एजेंट की परिभाषा या कोई स्थानीय `ResponsesHostServer` अकेले कोड को परिनियोजित नहीं करता।

मौजूदा [होस्टेड-एजेंट क्विकस्टार्ट](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) और उसका [Microsoft Agent Framework Responses नमूना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)देखें। इसमें प्रोजेक्ट अनुमतियाँ, मॉडल और ट्रेसिंग की पूर्वापेक्षाएँ, परिनियोजन, आमंत्रण और सफ़ाई का दस्तावेज़ीकरण है। स्थानीय फ़्रेमवर्क एजेंटों और परिनियोजित एजेंटों के बीच अंतर के लिए, देखें [पाठ 16](../16-deploying-scalable-agents/README.md).

## सफ़ाई

यदि अब आपको डेमो एजेंट की आवश्यकता नहीं है, तो केवल उसी को हटाएँ जिसे आपने बनाया था। साझा प्रोजेक्ट और मॉडल परिनियोजन को बनाए रखें, यदि अन्य पाठों या शिक्षार्थियों द्वारा उनका उपयोग किया जाता है। SDK harness नमूना अपने द्वारा बनाए गए संस्करण और बातचीत को अपने-आप हटा देता है।

## आगे पढ़ें

- [प्रॉम्प्ट एजेंट बनाएँ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry में प्रॉम्प्ट एजेंट](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [प्रॉम्प्ट एजेंटों के साथ Microsoft Copilot harness का उपयोग करें (पूर्वावलोकन)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [होस्टेड एजेंट परिनियोजित करें](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry भूमिका-आधारित पहुँच नियंत्रण](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->