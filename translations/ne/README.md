# शुरुआतीहरूका लागि AI एजेन्टहरू - एउटा पाठ्यक्रम

![शुरुआतीहरूका लागि AI एजेन्टहरू](../../translated_images/ne/repo-thumbnailv3.917487e234b90100.webp)

## AI एजेन्टहरू बनाउन सुरु गर्न आवश्यक सबै कुरा सिकाउने पाठ्यक्रम

[![GitHub लाइसेन्स](https://img.shields.io/github/license/microsoft/ai-agents-for-beginners.svg)](https://github.com/microsoft/ai-agents-for-beginners/blob/master/LICENSE?WT.mc_id=academic-105485-koreyst)
[![GitHub योगदानकर्ताहरू](https://img.shields.io/github/contributors/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/graphs/contributors/?WT.mc_id=academic-105485-koreyst)
[![GitHub समस्याहरू](https://img.shields.io/github/issues/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/issues/?WT.mc_id=academic-105485-koreyst)
[![GitHub पुल अनुरोधहरू](https://img.shields.io/github/issues-pr/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/pulls/?WT.mc_id=academic-105485-koreyst)
[![पुल अनुरोधहरू स्वागत छन्](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=academic-105485-koreyst)

### 🌐 बहुभाषिक समर्थन

#### अनुवादहरू यसमार्फत राखिएका छन् [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मेली (म्यानमार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [इस्टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रेन्च](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रु](../he/README.md) | [हिन्दी](../hi/README.md) | [हङ्गेरियाली](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालियन](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलाय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियन पिड्जिन](../pcm/README.md) | [नर्वेजियाली](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्चुगिज (ब्राजिल)](../pt-BR/README.md) | [पोर्चुगिज (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरुमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रुसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनी](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्किस](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न चाहनुहुन्छ??**
>
> यो रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू समावेश छन्, जसले डाउनलोडको आकार निकै बढाउँछ। अनुवादहरूबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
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
> यसले तपाईंलाई निकै छिटो डाउनलोडसहित पाठ्यक्रम पूरा गर्न आवश्यक सबै कुरा दिन्छ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**थप भाषाका विकल्पहरूका लागि हेर्नुहोस् [Co-op Translator द्वारा समर्थित भाषाहरू](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).**

[![GitHub हेर्नेहरू](https://img.shields.io/github/watchers/microsoft/ai-agents-for-beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/ai-agents-for-beginners/watchers/?WT.mc_id=academic-105485-koreyst)
[![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/ai-agents-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/ai-agents-for-beginners/network/?WT.mc_id=academic-105485-koreyst)
[![GitHub ताराङ्कनहरू](https://img.shields.io/github/stars/microsoft/ai-agents-for-beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/ai-agents-for-beginners/stargazers/?WT.mc_id=academic-105485-koreyst)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/ATgtXmAS5D)](https://discord.com/invite/ATgtXmAS5D)


## 🌱 सुरु गर्दै

यस पाठ्यक्रममा AI एजेन्टहरू निर्माण गर्ने आधारभूत कुरासम्बन्धी पाठहरू छन्। प्रत्येक पाठले छुट्टै विषय समेट्छ, त्यसैले आफूलाई मन पर्ने ठाउँबाट सुरु गर्नुहोस्!

यस पाठ्यक्रममा बहुभाषिक समर्थन छ। यहाँ उपलब्ध भाषाहरू हेर्नुहोस् [यहाँ उपलब्ध भाषाहरू](#-multi-language-support). 

सुझाव गरिएको सिकाइ मार्ग र प्रत्येक पाठपछि समीक्षा गर्नका लागि प्रश्नहरू चाहनुहुन्छ भने हेर्नुहोस् [अध्ययन मार्गदर्शिका](./STUDY_GUIDE.md).

Generative AI मोडेलहरूबाट निर्माण गर्ने तपाईंको पहिलो पटक हो भने, हाम्रो यो पाठ्यक्रम हेर्नुहोस् [शुरुआतीहरूका लागि Generative AI](https://aka.ms/genai-beginners) पाठ्यक्रममा GenAI प्रयोग गरेर निर्माण गर्नेसम्बन्धी २१ वटा पाठ छन्।

यो पनि गर्न नबिर्सनुहोस् [ताराङ्कन गर्नुहोस् (🌟) यो रिपो](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) र [यो रिपो फोर्क गर्नुहोस्](https://github.com/microsoft/ai-agents-for-beginners/fork) कोड चलाउनका लागि।

### अन्य सिक्नेहरूसँग भेट्नुहोस्, आफ्ना प्रश्नहरूको उत्तर पाउनुहोस्

अड्किनुभयो वा AI एजेन्टहरू निर्माण गर्नेबारे कुनै प्रश्न छन् भने, यहाँ रहेको हाम्रो विशेष Discord च्यानलमा सामेल हुनुहोस् [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord).

### तपाईंलाई के चाहिन्छ 

यस पाठ्यक्रमका प्रत्येक पाठमा कोडका उदाहरणहरू छन्, जुन यो फोल्डरमा भेटिन्छन् code_samples तपाईं [यो रिपो फोर्क गर्न](https://github.com/microsoft/ai-agents-for-beginners/fork) आफ्नै प्रतिलिपि बनाउन सक्नुहुन्छ।  

मुख्य Python नोटबुकहरूले तपाईंको Jupyter कर्नेलमा Microsoft Agent Framework एजेन्टहरू चलाउँछन् र Microsoft Foundry परियोजनामा Responses API कल गर्छन्। नोटबुक चलाउँदा एजेन्ट डिप्लोय हुँदैन। पछिल्ला पाठहरूमा व्यवस्थित प्रॉम्प्ट एजेन्टहरू र आफ्नै कोडलाई होस्ट गरिएको एजेन्टका रूपमा डिप्लोय गर्ने विषय समेटिन्छ।

- [Microsoft Foundry](https://aka.ms/ai-agents-beginners/ai-foundry) — क्लाउडका उदाहरणहरूका लागि Azure सदस्यता आवश्यक हुन्छ। व्यक्तिगत Microsoft खाता प्रयोग गर्न सकिन्छ; काम वा विद्यालयको खाता र नयाँ टेनेन्ट आवश्यक पर्दैन। हेर्नुहोस् [पाठ्यक्रम सेटअप](./00-course-setup/README.md) साइन इन र परियोजनामा पहुँचका लागि।

यस पाठ्यक्रममा Microsoft का निम्न AI एजेन्ट फ्रेमवर्क र सेवाहरू प्रयोग गरिन्छन्:

- [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/agent-framework/overview/)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

केही कोड नमुनाहरूले निम्नजस्ता वैकल्पिक OpenAI-सँग मिल्ने सेवा प्रदायकहरूलाई पनि समर्थन गर्छन् [MiniMax](https://platform.minimaxi.com/), जसले लामो सन्दर्भ भएका मोडेलहरू उपलब्ध गराउँछ (२०४K टोकनसम्म). कन्फिगरेसनका विवरणहरूका लागि हेर्नुहोस् [पाठ्यक्रम सेटअप](./00-course-setup/README.md) .

यस पाठ्यक्रमका लागि कोड चलाउनेबारे थप जानकारीका लागि यहाँ जानुहोस् [पाठ्यक्रम सेटअप](./00-course-setup/README.md).

## 🙏 सहयोग गर्न चाहनुहुन्छ?

तपाईंसँग सुझावहरू छन् वा हिज्जे अथवा कोडमा त्रुटि भेट्टाउनुभयो? [समस्या दर्ता गर्नुहोस्](https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst) वा [पुल अनुरोध सिर्जना गर्नुहोस्](https://github.com/microsoft/ai-agents-for-beginners/pulls?WT.mc_id=academic-105485-koreyst)



## 📂 प्रत्येक पाठमा समावेश छन्

- README मा लिखित पाठ, उपलब्ध भएमा भिडियोसहित
- Python र/वा .NET कोड नमुनाहरू; क्लाउडमा चल्ने अधिकांश Python उदाहरणहरूले Microsoft Foundry सँग Microsoft Agent Framework प्रयोग गर्छन्
- आफ्नो सिकाइलाई निरन्तरता दिनका लागि थप स्रोतका लिङ्कहरू


## 🗃️ पाठहरू

| **पाठ**                                   | **पाठ र कोड**                                    | **भिडियो**                                                  | **थप सिकाइ**                                                                     |
|----------------------------------------------|----------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------|
| AI एजेन्टहरूको परिचय र एजेन्ट प्रयोगका अवस्थाहरू       | [लिङ्क](./01-intro-to-ai-agents/README.md)          | [भिडियो](https://youtu.be/3zgm60bXmQk?si=z8QygFvYQv-9WtO1)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजेन्ट फ्रेमवर्कहरूको अन्वेषण              | [लिङ्क](./02-explore-agentic-frameworks/README.md)  | [भिडियो](https://youtu.be/ODwF-EZo_O8?si=Vawth4hzVaHv-u0H)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजेन्ट डिजाइन ढाँचाहरू बुझ्ने     | [लिङ्क](./03-agentic-design-patterns/README.md)     | [भिडियो](https://youtu.be/m9lM8qqoOEA?si=BIzHwzstTPL8o9GF)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| उपकरण प्रयोग डिजाइन ढाँचा                      | [लिङ्क](./04-tool-use/README.md)                    | [भिडियो](https://youtu.be/vieRiPRx-gI?si=2z6O2Xu2cu_Jz46N)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजेन्टिक RAG                                  | [लिङ्क](./05-agentic-rag/README.md)                 | [भिडियो](https://youtu.be/WcjAARvdL7I?si=gKPWsQpKiIlDH9A3)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| विश्वसनीय AI एजेन्टहरू निर्माण गर्ने               | [लिङ्क](./06-building-trustworthy-agents/README.md) | [भिडियो](https://youtu.be/iZKkMEGBCUQ?si=jZjpiMnGFOE9L8OK ) | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| योजना डिजाइन ढाँचा                      | [लिङ्क](./07-planning-design/README.md)             | [भिडियो](https://youtu.be/kPfJ2BrBCMY?si=6SC_iv_E5-mzucnC)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| बहु-एजेन्ट डिजाइन ढाँचा                   | [लिङ्क](./08-multi-agent/README.md)                 | [भिडियो](https://youtu.be/V6HpE9hZEx0?si=rMgDhEu7wXo2uo6g)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| मेटाकग्निसन डिजाइन ढाँचा                 | [लिङ्क](./09-metacognition/README.md)               | [भिडियो](https://youtu.be/His9R6gw6Ec?si=8gck6vvdSNCt6OcF)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| उत्पादनमा AI एजेन्टहरू                      | [लिङ्क](./10-ai-agents-production/README.md)        | [भिडियो](https://youtu.be/l4TP6IyJxmQ?si=31dnhexRo6yLRJDl)  | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजेन्टिक प्रोटोकलहरू प्रयोग गर्ने (MCP, A2A र NLWeb) | [लिङ्क](./11-agentic-protocols/README.md)           | [भिडियो](https://youtu.be/X-Dh9R3Opn8)                                 | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजेन्टहरूका लागि सन्दर्भ इन्जिनियरिङ            | [लिङ्क](./12-context-engineering/README.md)         | [भिडियो](https://youtu.be/F5zqRV7gEag)                                 | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजेन्टिक मेमोरी व्यवस्थापन गर्ने                      | [लिङ्क](./13-agent-memory/README.md)     |      [भिडियो](https://youtu.be/QrYbHesIxpw?si=vZkVwKrQ4ieCcIPx)                                                      |                                                                                        |
| Microsoft Agent Framework को अन्वेषण                         | [लिङ्क](./14-microsoft-agent-framework/README.md)                            |                                                            |                                                                                        |
| कम्प्युटर प्रयोग गर्ने एजेन्टहरू निर्माण गर्ने (CUA)           | [लिङ्क](./15-browser-use/README.md)     |                                                            | [लिङ्क](https://docs.browser-use.com/examples/templates/playwright-integration)         |
| विस्तारयोग्य एजेन्टहरू डिप्लोय गर्ने                    | [लिङ्क](./16-deploying-scalable-agents/README.md) |                                                    | [लिङ्क](https://learn.microsoft.com/azure/foundry/agents/overview)                      |
| स्थानीय AI एजेन्टहरू सिर्जना गर्ने                     | [लिङ्क](./17-creating-local-ai-agents/README.md)  |                                                    | [लिङ्क](https://learn.microsoft.com/azure/foundry-local/get-started)                   |
| AI एजेन्टहरू सुरक्षित गर्ने                           | [लिङ्क](./18-securing-ai-agents/README.md)  |                                                            | [लिङ्क](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |

## 🎒 अन्य पाठ्यक्रमहरू

हाम्रो टोलीले अन्य पाठ्यक्रमहरू पनि तयार गर्छ! हेर्नुहोस्:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![शुरुआतीहरूका लागि LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![शुरुआतीहरूका लागि LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![शुरुआतीहरूका लागि LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेन्टहरू
[![शुरुआतीहरूका लागि AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि एज AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि AI एजेन्टहरू](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिभ AI शृङ्खला
[![शुरुआतीहरूका लागि जनरेटिभ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिभ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिभ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिभ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### आधारभूत सिकाइ
[![शुरुआतीहरूका लागि ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि डेटा विज्ञान](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![शुरुआतीहरूका लागि वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआतीहरूका लागि XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot शृङ्खला
[![AI-सहयोगी प्रोग्रामिङका लागि Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C का लागि Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot साहसिक यात्रा](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 🌟 समुदायप्रतिको आभार

धन्यवाद [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) Agentic RAG प्रदर्शन गर्ने महत्त्वपूर्ण कोड नमुनाहरू योगदान गर्नुभएकोमा। 

## योगदान गर्नुहोस्

यस परियोजनाले योगदान र सुझावहरूलाई स्वागत गर्छ। धेरैजसो योगदानका लागि तपाईंले
योगदानकर्ता इजाजतपत्र सम्झौता (CLA) मा सहमति जनाउनुपर्छ, जसमा तपाईंलाई आफ्नो योगदान प्रयोग गर्ने अधिकार छ र तपाईंले वास्तवमै हामीलाई
तपाईंको योगदान प्रयोग गर्ने अधिकार प्रदान गर्नुहुन्छ भनी घोषणा गरिन्छ। विस्तृत जानकारीका लागि यहाँ जानुहोस् <https://cla.opensource.microsoft.com>.

तपाईंले पुल अनुरोध पेश गर्दा, CLA बटले तपाईंले
CLA उपलब्ध गराउनुपर्ने हो कि होइन भन्ने स्वतः निर्धारण गर्नेछ र PR लाई उपयुक्त रूपमा चिन्हित गर्नेछ (जस्तै, स्थिति जाँच वा टिप्पणी)। बटले दिएको निर्देशनहरू पालना गर्नुहोस्
। हाम्रो CLA प्रयोग गर्ने सबै रिपोजिटरीहरूमा तपाईंले यो प्रक्रिया एकपटक मात्र पूरा गर्नुपर्नेछ।

यस परियोजनाले [Microsoft को खुला स्रोत आचारसंहिता](https://opensource.microsoft.com/codeofconduct/).
अपनाएको छ। थप जानकारीका लागि हेर्नुहोस् [आचारसंहितासम्बन्धी बारम्बार सोधिने प्रश्नहरू](https://opensource.microsoft.com/codeofconduct/faq/) वा
सम्पर्क गर्नुहोस् [opencode@microsoft.com](mailto:opencode@microsoft.com) थप प्रश्न वा टिप्पणी भएमा।

## ट्रेडमार्कहरू

यस परियोजनामा परियोजना, उत्पादन वा सेवाहरूका ट्रेडमार्क वा लोगोहरू हुन सक्छन्। Microsoft का अधिकृत
ट्रेडमार्क वा लोगोहरूको प्रयोग Microsoft का नियम र
[ट्रेडमार्क तथा ब्रान्डसम्बन्धी निर्देशिकाहरू](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
अनुसार हुनुपर्छ। यस परियोजनाका परिमार्जित संस्करणहरूमा Microsoft का ट्रेडमार्क वा लोगोहरू प्रयोग गर्दा भ्रम उत्पन्न हुनु वा Microsoft ले प्रायोजन गरेको भन्ने संकेत हुनु हुँदैन।
तेस्रो पक्षका ट्रेडमार्क वा लोगोहरूको कुनै पनि प्रयोग ती तेस्रो पक्षका नीतिहरूको अधीनमा हुन्छ।

## सहायता प्राप्त गर्नुहोस्


AI एपहरू निर्माण गर्दा अलमलमा पर्नुभयो वा कुनै प्रश्न छ भने, यहाँ सामेल हुनुहोस्:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Azure_AI_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

उत्पादनबारे प्रतिक्रिया दिन वा निर्माणका क्रममा देखिएका त्रुटिहरू जानकारी गराउन यहाँ जानुहोस्:

[![Microsoft Foundry विकासकर्ता फोरम](https://img.shields.io/badge/GitHub-Azure_AI_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->