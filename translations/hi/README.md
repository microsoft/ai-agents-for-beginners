# शुरुआती लोगों के लिए AI एजेंट — एक पाठ्यक्रम

![शुरुआती लोगों के लिए AI एजेंट](../../translated_images/hi/repo-thumbnailv3.917487e234b90100.webp)

## AI एजेंट बनाना शुरू करने के लिए ज़रूरी हर चीज़ सिखाने वाला पाठ्यक्रम

[![GitHub लाइसेंस](https://img.shields.io/github/license/microsoft/ai-agents-for-beginners.svg)](https://github.com/microsoft/ai-agents-for-beginners/blob/master/LICENSE?WT.mc_id=academic-105485-koreyst)
[![GitHub योगदानकर्ता](https://img.shields.io/github/contributors/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/graphs/contributors/?WT.mc_id=academic-105485-koreyst)
[![GitHub समस्याएँ](https://img.shields.io/github/issues/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/issues/?WT.mc_id=academic-105485-koreyst)
[![GitHub पुल अनुरोध](https://img.shields.io/github/issues-pr/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/pulls/?WT.mc_id=academic-105485-koreyst)
[![पुल अनुरोधों का स्वागत है](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=academic-105485-koreyst)

### 🌐 बहु-भाषा समर्थन

#### अनुवादों का रखरखाव [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फ़िनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [यूनानी](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालोग (फ़िलिपीनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद है??**
>
> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/ai-agents-for-beginners.git
> cd ai-agents-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/ai-agents-for-beginners.git
> cd ai-agents-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> इससे आपको पाठ्यक्रम पूरा करने के लिए ज़रूरी सब कुछ बहुत तेज़ डाउनलोड के साथ मिल जाएगा।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**अन्य भाषाओं के विकल्पों के लिए देखें [Co-op Translator द्वारा समर्थित भाषाएँ](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).**

[![GitHub पर देखने वाले](https://img.shields.io/github/watchers/microsoft/ai-agents-for-beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/ai-agents-for-beginners/watchers/?WT.mc_id=academic-105485-koreyst)
[![GitHub फ़ोर्क](https://img.shields.io/github/forks/microsoft/ai-agents-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/ai-agents-for-beginners/network/?WT.mc_id=academic-105485-koreyst)
[![GitHub स्टार](https://img.shields.io/github/stars/microsoft/ai-agents-for-beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/ai-agents-for-beginners/stargazers/?WT.mc_id=academic-105485-koreyst)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/ATgtXmAS5D)](https://discord.com/invite/ATgtXmAS5D)


## 🌱 शुरुआत करें

इस पाठ्यक्रम में AI एजेंट बनाने की बुनियादी बातें सिखाने वाले पाठ हैं। हर पाठ में एक अलग विषय शामिल है, इसलिए अपनी पसंद के पाठ से शुरू करें!

इस पाठ्यक्रम में कई भाषाओं का समर्थन है। हमारी [उपलब्ध भाषाएँ यहाँ देखें](#-multi-language-support). 

अगर आप सुझाया गया सीखने का क्रम और हर पाठ के बाद समीक्षा के लिए प्रश्न चाहते हैं, तो देखें [अध्ययन मार्गदर्शिका](./STUDY_GUIDE.md).

अगर आप पहली बार जनरेटिव AI मॉडल के साथ निर्माण कर रहे हैं, तो हमारा यह पाठ्यक्रम देखें [शुरुआती लोगों के लिए जनरेटिव AI](https://aka.ms/genai-beginners) पाठ्यक्रम, जिसमें GenAI के साथ निर्माण पर 21 पाठ शामिल हैं।

यह करना न भूलें [स्टार दें (🌟) इस रिपॉज़िटरी को](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) और [इस रिपॉज़िटरी को फ़ोर्क करें](https://github.com/microsoft/ai-agents-for-beginners/fork) ताकि कोड चला सकें।

### अन्य शिक्षार्थियों से मिलें और अपने सवालों के जवाब पाएँ

अगर आप अटक जाएँ या AI एजेंट बनाने के बारे में कोई सवाल हो, तो हमारे समर्पित Discord चैनल से जुड़ें [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord).

### आपको क्या चाहिए 

इस पाठ्यक्रम के हर पाठ में कोड उदाहरण शामिल हैं, जो इस code_samples फ़ोल्डर में मिलेंगे। आप [इस रिपॉज़िटरी को फ़ोर्क करके](https://github.com/microsoft/ai-agents-for-beginners/fork) अपनी प्रति बना सकते हैं।  

मुख्य Python नोटबुक आपके Jupyter कर्नेल में Microsoft Agent Framework एजेंट चलाते हैं और Microsoft Foundry प्रोजेक्ट पर Responses API को कॉल करते हैं। नोटबुक चलाने से एजेंट तैनात नहीं होता। बाद के पाठों में प्रबंधित प्रॉम्प्ट एजेंट और अपने कोड को होस्ट किए गए एजेंट के रूप में तैनात करना शामिल है।

- [Microsoft Foundry](https://aka.ms/ai-agents-beginners/ai-foundry) — क्लाउड उदाहरणों के लिए Azure सदस्यता आवश्यक है। व्यक्तिगत Microsoft खाते का उपयोग किया जा सकता है; कार्यस्थल या स्कूल का खाता और नया टेनेंट आवश्यक नहीं है। देखें [पाठ्यक्रम सेटअप](./00-course-setup/README.md) साइन इन करने और प्रोजेक्ट तक पहुँचने के लिए।

इस पाठ्यक्रम में Microsoft के निम्नलिखित AI एजेंट फ़्रेमवर्क और सेवाओं का उपयोग किया गया है:

- [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/agent-framework/overview/)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

कुछ कोड उदाहरण वैकल्पिक OpenAI-संगत प्रदाताओं का भी समर्थन करते हैं, जैसे [MiniMax](https://platform.minimaxi.com/), जो बड़े कॉन्टेक्स्ट वाले मॉडल प्रदान करता है (204K टोकन तक)। देखें [पाठ्यक्रम सेटअप](./00-course-setup/README.md) कॉन्फ़िगरेशन के विवरण के लिए।

इस पाठ्यक्रम के कोड को चलाने के बारे में अधिक जानकारी के लिए यहाँ जाएँ [पाठ्यक्रम सेटअप](./00-course-setup/README.md).

## 🙏 मदद करना चाहते हैं?

क्या आपके पास सुझाव हैं या वर्तनी अथवा कोड में कोई त्रुटि मिली है? [समस्या दर्ज करें](https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst) या [पुल अनुरोध बनाएँ](https://github.com/microsoft/ai-agents-for-beginners/pulls?WT.mc_id=academic-105485-koreyst)



## 📂 हर पाठ में शामिल है

- README में लिखित पाठ और, जहाँ उपलब्ध हो, वीडियो
- Python/या .NET कोड उदाहरण; ज़्यादातर क्लाउड Python उदाहरण Microsoft Foundry के साथ Microsoft Agent Framework का उपयोग करते हैं
- सीखना जारी रखने के लिए अतिरिक्त संसाधनों के लिंक


## 🗃️ पाठ

| **पाठ**                                   | **पाठ और कोड**                                    | **वीडियो**                                                  | **अतिरिक्त अध्ययन**                                                                     |
|----------------------------------------------|----------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------|
| AI एजेंट और एजेंट के उपयोग के उदाहरणों का परिचय       | [लिंक](./01-intro-to-ai-agents/README.md)          | [वीडियो](https://youtu.be/3zgm60bXmQk?si=z8QygFvYQv-9WtO1)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजेंट फ़्रेमवर्क की पड़ताल              | [लिंक](./02-explore-agentic-frameworks/README.md)  | [वीडियो](https://youtu.be/ODwF-EZo_O8?si=Vawth4hzVaHv-u0H)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजेंट डिज़ाइन पैटर्न को समझना     | [लिंक](./03-agentic-design-patterns/README.md)     | [वीडियो](https://youtu.be/m9lM8qqoOEA?si=BIzHwzstTPL8o9GF)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| टूल उपयोग डिज़ाइन पैटर्न                      | [लिंक](./04-tool-use/README.md)                    | [वीडियो](https://youtu.be/vieRiPRx-gI?si=2z6O2Xu2cu_Jz46N)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजेंटिक RAG                                  | [लिंक](./05-agentic-rag/README.md)                 | [वीडियो](https://youtu.be/WcjAARvdL7I?si=gKPWsQpKiIlDH9A3)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| विश्वसनीय AI एजेंट बनाना               | [लिंक](./06-building-trustworthy-agents/README.md) | [वीडियो](https://youtu.be/iZKkMEGBCUQ?si=jZjpiMnGFOE9L8OK ) | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| योजना डिज़ाइन पैटर्न                      | [लिंक](./07-planning-design/README.md)             | [वीडियो](https://youtu.be/kPfJ2BrBCMY?si=6SC_iv_E5-mzucnC)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| बहु-एजेंट डिज़ाइन पैटर्न                   | [लिंक](./08-multi-agent/README.md)                 | [वीडियो](https://youtu.be/V6HpE9hZEx0?si=rMgDhEu7wXo2uo6g)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| मेटाकॉग्निशन डिज़ाइन पैटर्न                 | [लिंक](./09-metacognition/README.md)               | [वीडियो](https://youtu.be/His9R6gw6Ec?si=8gck6vvdSNCt6OcF)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| उत्पादन परिवेश में AI एजेंट                      | [लिंक](./10-ai-agents-production/README.md)        | [वीडियो](https://youtu.be/l4TP6IyJxmQ?si=31dnhexRo6yLRJDl)  | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजेंटिक प्रोटोकॉल का उपयोग (MCP, A2A और NLWeb) | [लिंक](./11-agentic-protocols/README.md)           | [वीडियो](https://youtu.be/X-Dh9R3Opn8)                                 | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजेंटों के लिए कॉन्टेक्स्ट इंजीनियरिंग            | [लिंक](./12-context-engineering/README.md)         | [वीडियो](https://youtu.be/F5zqRV7gEag)                                 | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजेंटिक मेमोरी का प्रबंधन                      | [लिंक](./13-agent-memory/README.md)     |      [वीडियो](https://youtu.be/QrYbHesIxpw?si=vZkVwKrQ4ieCcIPx)                                                      |                                                                                        |
| Microsoft Agent Framework की पड़ताल                         | [लिंक](./14-microsoft-agent-framework/README.md)                            |                                                            |                                                                                        |
| कंप्यूटर का उपयोग करने वाले एजेंट बनाना (CUA)           | [लिंक](./15-browser-use/README.md)     |                                                            | [लिंक](https://docs.browser-use.com/examples/templates/playwright-integration)         |
| स्केलेबल एजेंट तैनात करना                    | [लिंक](./16-deploying-scalable-agents/README.md) |                                                    | [लिंक](https://learn.microsoft.com/azure/foundry/agents/overview)                      |
| स्थानीय AI एजेंट बनाना                     | [लिंक](./17-creating-local-ai-agents/README.md)  |                                                    | [लिंक](https://learn.microsoft.com/azure/foundry-local/get-started)                   |
| AI एजेंटों को सुरक्षित करना                           | [लिंक](./18-securing-ai-agents/README.md)  |                                                            | [लिंक](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |

## 🎒 अन्य पाठ्यक्रम

हमारी टीम अन्य पाठ्यक्रम भी तैयार करती है! यहाँ देखें:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![शुरुआती लोगों के लिए LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![शुरुआती लोगों के लिए LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![शुरुआती लोगों के लिए LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेंट
[![शुरुआती लोगों के लिए AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI एजेंट](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव AI श्रृंखला
[![शुरुआती लोगों के लिए जनरेटिव AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य शिक्षण
[![शुरुआती लोगों के लिए ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए डेटा साइंस](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![शुरुआती लोगों के लिए वेब डेवलपमेंट](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए XR डेवलपमेंट](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot श्रृंखला
[![AI के साथ जोड़ी में प्रोग्रामिंग के लिए Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C के लिए Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot एडवेंचर](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 🌟 समुदाय का आभार

धन्यवाद [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) Agentic RAG को प्रदर्शित करने वाले महत्वपूर्ण कोड नमूनों में योगदान देने के लिए। 

## योगदान देना

यह परियोजना योगदानों और सुझावों का स्वागत करती है। अधिकांश योगदानों के लिए आपको एक
योगदानकर्ता लाइसेंस समझौते (CLA) पर सहमति देनी होती है, जिसमें यह घोषित किया जाता है कि आपको अपने योगदान के अधिकार हमें देने का हक़ है और आप वास्तव में वे अधिकार हमें देते हैं
कि हम आपके योगदान का उपयोग कर सकें। विवरण के लिए यहाँ जाएँ <https://cla.opensource.microsoft.com>.

जब आप पुल अनुरोध सबमिट करेंगे, तो एक CLA बॉट स्वचालित रूप से यह तय करेगा कि आपको
CLA देना आवश्यक है या नहीं और PR को उचित रूप से चिह्नित करेगा (उदाहरण के लिए, स्थिति जाँच या टिप्पणी)। बस निर्देशों का पालन करें
जो बॉट देगा। हमारे CLA का उपयोग करने वाले सभी रिपॉज़िटरी में आपको यह केवल एक बार करना होगा।

इस परियोजना ने [Microsoft ओपन सोर्स आचार संहिता](https://opensource.microsoft.com/codeofconduct/).
को अपनाया है। अधिक जानकारी के लिए देखें [आचार संहिता संबंधी अक्सर पूछे जाने वाले प्रश्न](https://opensource.microsoft.com/codeofconduct/faq/) या
संपर्क करें [opencode@microsoft.com](mailto:opencode@microsoft.com) किसी भी अतिरिक्त प्रश्न या टिप्पणी के लिए।

## ट्रेडमार्क

इस परियोजना में परियोजनाओं, उत्पादों या सेवाओं के ट्रेडमार्क या लोगो शामिल हो सकते हैं। Microsoft के ट्रेडमार्क
या लोगो का अधिकृत उपयोग इनके अधीन है और इसका पालन करना आवश्यक है
[Microsoft के ट्रेडमार्क और ब्रांड दिशानिर्देशों](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
इस परियोजना के संशोधित संस्करणों में Microsoft के ट्रेडमार्क या लोगो का उपयोग भ्रम पैदा नहीं करना चाहिए या Microsoft के प्रायोजन का संकेत नहीं देना चाहिए।
तृतीय-पक्ष के ट्रेडमार्क या लोगो का कोई भी उपयोग उन तृतीय पक्षों की नीतियों के अधीन है।

## सहायता प्राप्त करें


अगर आप अटक जाएँ या AI ऐप बनाने के बारे में आपके कोई प्रश्न हों, तो यहाँ जुड़ें:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Azure_AI_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

अगर आपके पास उत्पाद से जुड़ी प्रतिक्रिया है या ऐप बनाते समय कोई त्रुटि आती है, तो यहाँ जाएँ:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Azure_AI_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->