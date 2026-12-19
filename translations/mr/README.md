# नवशिक्यांसाठी AI एजंट्स - एक अभ्यासक्रम

![नवशिक्यांसाठी AI एजंट्स](../../translated_images/mr/repo-thumbnailv3.917487e234b90100.webp)

## AI एजंट्स तयार करण्यास सुरुवात करण्यासाठी आवश्यक असलेली प्रत्येक गोष्ट शिकवणारा अभ्यासक्रम

[![GitHub परवाना](https://img.shields.io/github/license/microsoft/ai-agents-for-beginners.svg)](https://github.com/microsoft/ai-agents-for-beginners/blob/master/LICENSE?WT.mc_id=academic-105485-koreyst)
[![GitHub योगदानकर्ते](https://img.shields.io/github/contributors/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/graphs/contributors/?WT.mc_id=academic-105485-koreyst)
[![GitHub समस्या](https://img.shields.io/github/issues/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/issues/?WT.mc_id=academic-105485-koreyst)
[![GitHub पुल रिक्वेस्ट्स](https://img.shields.io/github/issues-pr/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/pulls/?WT.mc_id=academic-105485-koreyst)
[![पुल रिक्वेस्ट्सचे स्वागत आहे](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=academic-105485-koreyst)

### 🌐 बहुभाषिक समर्थन

#### अनुवादांचे व्यवस्थापन [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियन](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चिनी (सरलीकृत)](../zh-CN/README.md) | [चिनी (पारंपरिक, हाँगकाँग)](../zh-HK/README.md) | [चिनी (पारंपरिक, मकाओ)](../zh-MO/README.md) | [चिनी (पारंपरिक, तैवान)](../zh-TW/README.md) | [क्रोएशियन](../hr/README.md) | [झेक](../cs/README.md) | [डॅनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियन](../et/README.md) | [फिनिश](../fi/README.md) | [फ्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](../hi/README.md) | [हंगेरियन](../hu/README.md) | [इंडोनेशियन](../id/README.md) | [इटालियन](../it/README.md) | [जपानी](../ja/README.md) | [कन्नड](../kn/README.md) | [ख्मेर](../km/README.md) | [कोरियन](../ko/README.md) | [लिथुआनियन](../lt/README.md) | [मलय](../ms/README.md) | [मल्याळम](../ml/README.md) | [मराठी](./README.md) | [नेपाळी](../ne/README.md) | [नायजेरियन पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [पर्शियन (फारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पोर्तुगीज (ब्राझील)](../pt-BR/README.md) | [पोर्तुगीज (पोर्तुगाल)](../pt-PT/README.md) | [पंजाबी (गुरुमुखी)](../pa/README.md) | [रोमानियन](../ro/README.md) | [रशियन](../ru/README.md) | [सर्बियन (सिरिलिक)](../sr/README.md) | [स्लोव्हाक](../sk/README.md) | [स्लोव्हेनियन](../sl/README.md) | [स्पॅनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिळ](../ta/README.md) | [तेलुगू](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [युक्रेनियन](../uk/README.md) | [उर्दू](../ur/README.md) | [व्हिएतनामी](../vi/README.md)

> **स्थानिक पातळीवर क्लोन करणे पसंत आहे?**
>
> या रिपॉझिटरीमध्ये ५० हून अधिक भाषांतील अनुवाद आहेत, त्यामुळे डाउनलोडचा आकार लक्षणीयरीत्या वाढतो. अनुवादांशिवाय क्लोन करण्यासाठी sparse checkout वापरा:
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
> यामुळे डाउनलोड अधिक वेगाने करून अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक असलेली सर्व सामग्री मिळेल.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**अधिक भाषांचे पर्याय पाहण्यासाठी, येथे पहा [Co-op Translator द्वारे समर्थित भाषा](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).**

[![GitHub पाहणारे](https://img.shields.io/github/watchers/microsoft/ai-agents-for-beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/ai-agents-for-beginners/watchers/?WT.mc_id=academic-105485-koreyst)
[![GitHub फोर्क्स](https://img.shields.io/github/forks/microsoft/ai-agents-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/ai-agents-for-beginners/network/?WT.mc_id=academic-105485-koreyst)
[![GitHub स्टार्स](https://img.shields.io/github/stars/microsoft/ai-agents-for-beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/ai-agents-for-beginners/stargazers/?WT.mc_id=academic-105485-koreyst)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/ATgtXmAS5D)](https://discord.com/invite/ATgtXmAS5D)


## 🌱 सुरुवात करा

या अभ्यासक्रमात AI एजंट्स तयार करण्याच्या मूलभूत बाबींवरील धडे आहेत. प्रत्येक धड्यात स्वतंत्र विषय शिकवला आहे, त्यामुळे तुम्हाला आवडेल तिथून सुरुवात करा!

या अभ्यासक्रमासाठी बहुभाषिक समर्थन उपलब्ध आहे. आमच्या [उपलब्ध भाषा येथे पहा](#-multi-language-support). 

तुम्हाला सुचवलेला अध्ययनक्रम आणि प्रत्येक धड्यानंतरचे पुनरावलोकन प्रश्न हवे असल्यास, पहा [अभ्यास मार्गदर्शिका](./STUDY_GUIDE.md).

जनरेटिव्ह AI मॉडेल्स वापरून तयार करण्याची ही तुमची पहिलीच वेळ असल्यास, आमचा [नवशिक्यांसाठी जनरेटिव्ह AI](https://aka.ms/genai-beginners) अभ्यासक्रम पाहा. त्यात GenAI वापरून तयार करण्यावरील २१ धडे आहेत.

हे विसरू नका की [स्टार द्या (🌟) या रिपॉझिटरीला](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) आणि [या रिपॉझिटरीचा फोर्क करा](https://github.com/microsoft/ai-agents-for-beginners/fork) कोड चालवण्यासाठी.

### इतर विद्यार्थ्यांना भेटा आणि तुमच्या प्रश्नांची उत्तरे मिळवा

तुम्हाला अडचण आल्यास किंवा AI एजंट्स तयार करण्याबद्दल काही प्रश्न असल्यास, आमच्या खास Discord चॅनेलमध्ये सामील व्हा [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord).

### तुम्हाला काय लागेल 

या अभ्यासक्रमातील प्रत्येक धड्यात कोडची उदाहरणे आहेत. ती येथे मिळतील code_samples फोल्डर. तुम्ही [या रिपॉझिटरीचा फोर्क करू शकता](https://github.com/microsoft/ai-agents-for-beginners/fork) आणि स्वतःची प्रत तयार करू शकता.  

मुख्य Python नोटबुक्स तुमच्या Jupyter कर्नलमध्ये Microsoft Agent Framework एजंट्स चालवतात आणि Microsoft Foundry प्रोजेक्टवरील Responses API ला कॉल करतात. नोटबुक चालवल्याने एजंट तैनात होत नाही. पुढील धड्यांमध्ये व्यवस्थापित प्रॉम्प्ट एजंट्स आणि तुमचा कोड होस्टेड एजंट म्हणून तैनात करणे समाविष्ट आहे.

- [Microsoft Foundry](https://aka.ms/ai-agents-beginners/ai-foundry) — क्लाउड उदाहरणांसाठी Azure सदस्यता आवश्यक आहे. वैयक्तिक Microsoft खाते वापरता येते; कामाचे किंवा शाळेचे खाते आणि नवीन टेनंट आवश्यक नाही. पहा [अभ्यासक्रम सेटअप](./00-course-setup/README.md) साइन-इन आणि प्रोजेक्टमध्ये प्रवेश मिळवण्यासाठी.

या अभ्यासक्रमात Microsoft चे खालील AI एजंट फ्रेमवर्क आणि सेवा वापरल्या आहेत:

- [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/agent-framework/overview/)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

काही कोड नमुने पर्यायी OpenAI-सुसंगत प्रदात्यांनाही समर्थन देतात, उदाहरणार्थ [MiniMax](https://platform.minimaxi.com/), जे मोठ्या संदर्भ-क्षमतेची मॉडेल्स देते (२०४K टोकन्सपर्यंत). तपशीलवार कॉन्फिगरेशनसाठी [अभ्यासक्रम सेटअप](./00-course-setup/README.md) पहा.

या अभ्यासक्रमाचा कोड कसा चालवायचा याबद्दल अधिक माहितीसाठी, येथे जा [अभ्यासक्रम सेटअप](./00-course-setup/README.md).

## 🙏 मदत करायची आहे?

तुमच्याकडे काही सूचना आहेत का किंवा तुम्हाला शुद्धलेखनाच्या अथवा कोडमधील चुका आढळल्या आहेत का? [समस्या नोंदवा](https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst) किंवा [पुल रिक्वेस्ट तयार करा](https://github.com/microsoft/ai-agents-for-beginners/pulls?WT.mc_id=academic-105485-koreyst)



## 📂 प्रत्येक धड्यात समाविष्ट आहे

- README मधील लेखी धडा; उपलब्ध असल्यास व्हिडिओसह
- Python आणि/किंवा .NET कोड नमुने; बहुतेक क्लाउड Python उदाहरणांमध्ये Microsoft Foundry सह Microsoft Agent Framework वापरले आहे
- अधिक शिकण्यासाठी अतिरिक्त संसाधनांच्या लिंक


## 🗃️ धडे

| **धडा**                                   | **मजकूर आणि कोड**                                    | **व्हिडिओ**                                                  | **अधिक शिक्षण**                                                                     |
|----------------------------------------------|----------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------|
| AI एजंट्सची ओळख आणि एजंट वापराची उदाहरणे       | [दुवा](./01-intro-to-ai-agents/README.md)          | [व्हिडिओ](https://youtu.be/3zgm60bXmQk?si=z8QygFvYQv-9WtO1)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजंटिक फ्रेमवर्क्सचा आढावा              | [दुवा](./02-explore-agentic-frameworks/README.md)  | [व्हिडिओ](https://youtu.be/ODwF-EZo_O8?si=Vawth4hzVaHv-u0H)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजंटिक डिझाइन पॅटर्न्स समजून घेणे     | [दुवा](./03-agentic-design-patterns/README.md)     | [व्हिडिओ](https://youtu.be/m9lM8qqoOEA?si=BIzHwzstTPL8o9GF)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| टूल वापर डिझाइन पॅटर्न                      | [दुवा](./04-tool-use/README.md)                    | [व्हिडिओ](https://youtu.be/vieRiPRx-gI?si=2z6O2Xu2cu_Jz46N)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजंटिक RAG                                  | [दुवा](./05-agentic-rag/README.md)                 | [व्हिडिओ](https://youtu.be/WcjAARvdL7I?si=gKPWsQpKiIlDH9A3)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| विश्वासार्ह AI एजंट्स तयार करणे               | [दुवा](./06-building-trustworthy-agents/README.md) | [व्हिडिओ](https://youtu.be/iZKkMEGBCUQ?si=jZjpiMnGFOE9L8OK ) | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| नियोजन डिझाइन पॅटर्न                      | [दुवा](./07-planning-design/README.md)             | [व्हिडिओ](https://youtu.be/kPfJ2BrBCMY?si=6SC_iv_E5-mzucnC)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| बहु-एजंट डिझाइन पॅटर्न                   | [दुवा](./08-multi-agent/README.md)                 | [व्हिडिओ](https://youtu.be/V6HpE9hZEx0?si=rMgDhEu7wXo2uo6g)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| मेटाकॉग्निशन डिझाइन पॅटर्न                 | [दुवा](./09-metacognition/README.md)               | [व्हिडिओ](https://youtu.be/His9R6gw6Ec?si=8gck6vvdSNCt6OcF)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| उत्पादनातील AI एजंट्स                      | [दुवा](./10-ai-agents-production/README.md)        | [व्हिडिओ](https://youtu.be/l4TP6IyJxmQ?si=31dnhexRo6yLRJDl)  | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजंटिक प्रोटोकॉल्स वापरणे (MCP, A2A आणि NLWeb) | [दुवा](./11-agentic-protocols/README.md)           | [व्हिडिओ](https://youtu.be/X-Dh9R3Opn8)                                 | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI एजंट्ससाठी संदर्भ अभियांत्रिकी            | [दुवा](./12-context-engineering/README.md)         | [व्हिडिओ](https://youtu.be/F5zqRV7gEag)                                 | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| एजंटिक मेमरीचे व्यवस्थापन                      | [दुवा](./13-agent-memory/README.md)     |      [व्हिडिओ](https://youtu.be/QrYbHesIxpw?si=vZkVwKrQ4ieCcIPx)                                                      |                                                                                        |
| Microsoft Agent Framework चा आढावा                         | [दुवा](./14-microsoft-agent-framework/README.md)                            |                                                            |                                                                                        |
| संगणक वापरणारे एजंट्स तयार करणे (CUA)           | [दुवा](./15-browser-use/README.md)     |                                                            | [दुवा](https://docs.browser-use.com/examples/templates/playwright-integration)         |
| विस्तारक्षम एजंट्स तैनात करणे                    | [दुवा](./16-deploying-scalable-agents/README.md) |                                                    | [दुवा](https://learn.microsoft.com/azure/foundry/agents/overview)                      |
| स्थानिक AI एजंट्स तयार करणे                     | [दुवा](./17-creating-local-ai-agents/README.md)  |                                                    | [दुवा](https://learn.microsoft.com/azure/foundry-local/get-started)                   |
| AI एजंट्स सुरक्षित करणे                           | [दुवा](./18-securing-ai-agents/README.md)  |                                                            | [दुवा](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |

## 🎒 इतर अभ्यासक्रम

आमचा संघ इतर अभ्यासक्रमही तयार करतो! हे पाहा:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![नवशिक्यांसाठी LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![नवशिक्यांसाठी LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![नवशिक्यांसाठी LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजंट्स
[![नवशिक्यांसाठी AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी एज AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी AI एजंट्स](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव्ह AI मालिका
[![नवशिक्यांसाठी जनरेटिव्ह AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मूलभूत शिक्षण
[![नवशिक्यांसाठी ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी डेटा सायन्स](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी सायबरसुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![नवशिक्यांसाठी वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot मालिका
[![AI सह-जोडी प्रोग्रामिंगसाठी Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C साठी Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot साहस](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 🌟 समुदायाचे आभार

आभार [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) Agentic RAG दर्शवणारे महत्त्वाचे कोड नमुने योगदान दिल्याबद्दल. 

## योगदान

या प्रकल्पात योगदान आणि सूचना स्वागतार्ह आहेत. बहुतांश योगदानांसाठी तुम्हाला
योगदानकर्ता परवाना कराराशी ((CLA)) सहमत व्हावे लागते; यात तुम्हाला योगदान देण्याचा अधिकार आहे आणि तुम्ही आम्हाला प्रत्यक्षात ते अधिकार देता, असे घोषित केले जाते.
तुमचे योगदान वापरण्याचे. तपशीलांसाठी येथे भेट द्या <https://cla.opensource.microsoft.com>.

तुम्ही पुल रिक्वेस्ट सबमिट करता तेव्हा, CLA बॉटला तुम्हाला
CLA द्यावा लागेल का हे आपोआप ठरवता येईल आणि PR योग्य प्रकारे चिन्हांकित करता येईल (उदा., स्थिती तपासणी, टिप्पणी). फक्त सूचनांचे पालन करा
बॉटने दिलेल्या. आमचा CLA वापरणाऱ्या सर्व रिपॉझिटरींमध्ये तुम्हाला हे फक्त एकदाच करावे लागेल.

या प्रकल्पाने [Microsoft मुक्त स्रोत आचारसंहिता](https://opensource.microsoft.com/codeofconduct/).
स्वीकारली आहे. अधिक माहितीसाठी पाहा [आचारसंहितेविषयी वारंवार विचारले जाणारे प्रश्न](https://opensource.microsoft.com/codeofconduct/faq/) किंवा
संपर्क साधा [opencode@microsoft.com](mailto:opencode@microsoft.com) अतिरिक्त प्रश्न किंवा टिप्पण्यांसह.

## व्यापारचिन्हे

या प्रकल्पात प्रकल्प, उत्पादने किंवा सेवांची व्यापारचिन्हे किंवा लोगो असू शकतात. Microsoft च्या व्यापारचिन्हांचा किंवा लोगोचा अधिकृत वापर
नियमांच्या अधीन आहे आणि त्यांचे पालन करणे आवश्यक आहे
[Microsoft ची व्यापारचिन्हे आणि ब्रँड मार्गदर्शक तत्त्वे](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
या प्रकल्पाच्या सुधारित आवृत्त्यांमध्ये Microsoft ची व्यापारचिन्हे किंवा लोगो वापरल्याने गोंधळ निर्माण होता कामा नये किंवा Microsoft चे प्रायोजकत्व असल्याचा आभास निर्माण होता कामा नये.
तृतीय पक्षांची व्यापारचिन्हे किंवा लोगो यांचा कोणताही वापर त्या तृतीय पक्षांच्या धोरणांच्या अधीन असतो.

## मदत मिळवा


तुम्ही अडकलात किंवा AI अॅप्स तयार करण्याबद्दल काही प्रश्न असल्यास, येथे सहभागी व्हा:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Azure_AI_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

उत्पादनाबद्दल अभिप्राय द्यायचा असल्यास किंवा तयार करताना त्रुटी आढळल्यास, येथे भेट द्या:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Azure_AI_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->