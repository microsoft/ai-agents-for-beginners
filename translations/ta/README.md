# தொடக்கநிலையாளர்களுக்கான AI முகவர்கள் - ஒரு பாடநெறி

![தொடக்கநிலையாளர்களுக்கான AI முகவர்கள்](../../translated_images/ta/repo-thumbnailv3.917487e234b90100.webp)

## AI முகவர்களை உருவாக்கத் தொடங்க நீங்கள் தெரிந்துகொள்ள வேண்டிய அனைத்தையும் கற்பிக்கும் பாடநெறி

[![GitHub உரிமம்](https://img.shields.io/github/license/microsoft/ai-agents-for-beginners.svg)](https://github.com/microsoft/ai-agents-for-beginners/blob/master/LICENSE?WT.mc_id=academic-105485-koreyst)
[![GitHub பங்களிப்பாளர்கள்](https://img.shields.io/github/contributors/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/graphs/contributors/?WT.mc_id=academic-105485-koreyst)
[![GitHub சிக்கல்கள்](https://img.shields.io/github/issues/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/issues/?WT.mc_id=academic-105485-koreyst)
[![GitHub இழுப்பு கோரிக்கைகள்](https://img.shields.io/github/issues-pr/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/pulls/?WT.mc_id=academic-105485-koreyst)
[![இழுப்பு கோரிக்கைகள் வரவேற்கப்படுகின்றன](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=academic-105485-koreyst)

### 🌐 பல மொழி ஆதரவு

#### மொழிபெயர்ப்புகளைப் பராமரிப்பது [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[அரபு](../ar/README.md) | [வங்காளம்](../bn/README.md) | [பல்கேரியன்](../bg/README.md) | [பர்மியம் (மியான்மர்)](../my/README.md) | [சீனம் (எளிமைப்படுத்தப்பட்டது)](../zh-CN/README.md) | [சீனம் (பாரம்பரிய சீனம், ஹாங்காங்)](../zh-HK/README.md) | [சீனம் (பாரம்பரிய சீனம், மக்காவ்)](../zh-MO/README.md) | [சீனம் (பாரம்பரிய சீனம், தைவான்)](../zh-TW/README.md) | [குரோஷியன்](../hr/README.md) | [செக்](../cs/README.md) | [டேனிஷ்](../da/README.md) | [டச்சு](../nl/README.md) | [எஸ்டோனியன்](../et/README.md) | [ஃபின்னிஷ்](../fi/README.md) | [பிரெஞ்சு](../fr/README.md) | [ஜெர்மன்](../de/README.md) | [கிரேக்கம்](../el/README.md) | [ஹீப்ரு](../he/README.md) | [இந்தி](../hi/README.md) | [ஹங்கேரியன்](../hu/README.md) | [இந்தோனேஷியன்](../id/README.md) | [இத்தாலியன்](../it/README.md) | [ஜப்பானியம்](../ja/README.md) | [கன்னடம்](../kn/README.md) | [கெமர்](../km/README.md) | [கொரியன்](../ko/README.md) | [லிதுவேனியன்](../lt/README.md) | [மலாய்](../ms/README.md) | [மலையாளம்](../ml/README.md) | [மராத்தி](../mr/README.md) | [நேபாளி](../ne/README.md) | [நைஜீரியன் பிட்ஜின்](../pcm/README.md) | [நார்வேஜியன்](../no/README.md) | [பாரசீகம் (ஃபார்சி)](../fa/README.md) | [போலிஷ்](../pl/README.md) | [போர்த்துகீசியம் (பிரேசில்)](../pt-BR/README.md) | [போர்த்துகீசியம் (போர்ச்சுகல்)](../pt-PT/README.md) | [பஞ்சாபி (குர்முகி)](../pa/README.md) | [ருமேனியன்](../ro/README.md) | [ரஷ்யன்](../ru/README.md) | [செர்பியன் (சிரிலிக்)](../sr/README.md) | [ஸ்லோவாக்](../sk/README.md) | [ஸ்லோவேனியன்](../sl/README.md) | [ஸ்பானிஷ்](../es/README.md) | [சுவாஹிலி](../sw/README.md) | [ஸ்வீடிஷ்](../sv/README.md) | [டகாலாக் (ஃபிலிப்பினோ)](../tl/README.md) | [தமிழ்](./README.md) | [தெலுங்கு](../te/README.md) | [தாய்](../th/README.md) | [துருக்கியம்](../tr/README.md) | [உக்ரைனியன்](../uk/README.md) | [உருது](../ur/README.md) | [வியட்நாமியம்](../vi/README.md)

> **உள்ளூரில் க்ளோன் செய்ய விரும்புகிறீர்களா??**
>
> இந்தக் களஞ்சியத்தில் 50-க்கும் மேற்பட்ட மொழிபெயர்ப்புகள் உள்ளதால் பதிவிறக்க அளவு கணிசமாக அதிகரிக்கிறது. மொழிபெயர்ப்புகள் இல்லாமல் க்ளோன் செய்ய, sparse checkout-ஐப் பயன்படுத்தவும்:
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
> இதன் மூலம், மிக வேகமாகப் பதிவிறக்கம் செய்து பாடநெறியை முடிக்கத் தேவையான அனைத்தும் கிடைக்கும்.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**கூடுதல் மொழித் தேர்வுகளுக்கு, பார்க்கவும் [Co-op Translator ஆதரிக்கும் மொழிகள்](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).**

[![GitHub பார்வையாளர்கள்](https://img.shields.io/github/watchers/microsoft/ai-agents-for-beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/ai-agents-for-beginners/watchers/?WT.mc_id=academic-105485-koreyst)
[![GitHub ஃபோர்க்குகள்](https://img.shields.io/github/forks/microsoft/ai-agents-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/ai-agents-for-beginners/network/?WT.mc_id=academic-105485-koreyst)
[![GitHub நட்சத்திரங்கள்](https://img.shields.io/github/stars/microsoft/ai-agents-for-beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/ai-agents-for-beginners/stargazers/?WT.mc_id=academic-105485-koreyst)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/ATgtXmAS5D)](https://discord.com/invite/ATgtXmAS5D)


## 🌱 தொடங்குதல்

இந்தப் பாடநெறியில் AI முகவர்களை உருவாக்குவதற்கான அடிப்படைகளைக் கற்பிக்கும் பாடங்கள் உள்ளன. ஒவ்வொரு பாடமும் தனித்தலைப்பைக் கையாள்கிறது; எனவே விருப்பமான இடத்திலிருந்து தொடங்கலாம்!

இந்தப் பாடநெறி பல மொழிகளை ஆதரிக்கிறது. எங்கள் [கிடைக்கும் மொழிகளை இங்கே பார்க்கவும்](#-multi-language-support). 

பரிந்துரைக்கப்பட்ட கற்றல் பாதையும் ஒவ்வொரு பாடத்திற்குமான மறுபார்வைக் கேள்விகளும் வேண்டுமெனில், பார்க்கவும் [படிப்பு வழிகாட்டி](./STUDY_GUIDE.md).

ஜெனரேட்டிவ் AI மாடல்களுடன் உருவாக்குவது இதுவே முதல் முறை என்றால், எங்கள் [தொடக்கநிலையாளர்களுக்கான ஜெனரேட்டிவ் AI](https://aka.ms/genai-beginners) பாடநெறியைப் பாருங்கள்; இதில் GenAI மூலம் உருவாக்குவது குறித்து 21 பாடங்கள் உள்ளன.

மறக்காமல் [நட்சத்திரமிடுங்கள் (🌟) இந்தக் களஞ்சியத்திற்கு](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) மற்றும் [இந்தக் களஞ்சியத்தை ஃபோர்க் செய்யுங்கள்](https://github.com/microsoft/ai-agents-for-beginners/fork) குறியீட்டை இயக்க.

### பிற கற்றவர்களைச் சந்தித்து, உங்கள் கேள்விகளுக்குப் பதில் பெறுங்கள்

சிக்கிக்கொண்டாலோ அல்லது AI முகவர்களை உருவாக்குவது குறித்து ஏதேனும் கேள்விகள் இருந்தாலோ, இதில் உள்ள எங்களுக்கென அமைக்கப்பட்ட Discord சேனலில் சேருங்கள்: [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord).

### உங்களுக்குத் தேவையானவை 

இந்தப் பாடநெறியின் ஒவ்வொரு பாடத்திலும் குறியீட்டு எடுத்துக்காட்டுகள் உள்ளன; அவற்றை code_samples கோப்புறையில் காணலாம். நீங்கள் [இந்தக் களஞ்சியத்தை ஃபோர்க் செய்து](https://github.com/microsoft/ai-agents-for-beginners/fork) உங்களுக்கான நகலை உருவாக்கலாம்.  

முக்கிய Python நோட்புக்குகள், உங்கள் Jupyter கர்னலில் Microsoft Agent Framework முகவர்களை இயக்கி, Microsoft Foundry திட்டத்தில் Responses API-ஐ அழைக்கின்றன. நோட்புக்கை இயக்குவது முகவரைப் பயன்படுத்துவதில்லை. பின்னர் வரும் பாடங்கள், நிர்வகிக்கப்படும் prompt முகவர்களையும் உங்கள் சொந்தக் குறியீட்டை ஹோஸ்ட் செய்யப்பட்ட முகவராகப் பயன்படுத்துவதையும் கற்பிக்கின்றன.

- [Microsoft Foundry](https://aka.ms/ai-agents-beginners/ai-foundry) — மேக எடுத்துக்காட்டுகளுக்கு Azure சந்தா தேவை. தனிப்பட்ட Microsoft கணக்கைப் பயன்படுத்தலாம்; பணி அல்லது பள்ளிக் கணக்கும் புதிய tenant-உம் தேவையில்லை. பார்க்கவும் [பாடநெறி அமைப்பு](./00-course-setup/README.md) உள்நுழைவு மற்றும் திட்ட அணுகல் குறித்து.

இந்தப் பாடநெறி Microsoft வழங்கும் பின்வரும் AI Agent கட்டமைப்புகளையும் சேவைகளையும் பயன்படுத்துகிறது:

- [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/agent-framework/overview/)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

சில குறியீட்டு எடுத்துக்காட்டுகள், இதுபோன்ற மாற்று OpenAI-இணக்கமான வழங்குநர்களையும் ஆதரிக்கின்றன: [MiniMax](https://platform.minimaxi.com/), இது பெரிய சூழல் அளவுள்ள மாடல்களை வழங்குகிறது (204K டோக்கன்கள் வரை). பார்க்கவும் [பாடநெறி அமைப்பு](./00-course-setup/README.md) கட்டமைப்பு விவரங்களுக்கு.

இந்தப் பாடநெறிக்கான குறியீட்டை இயக்குவது குறித்து மேலும் அறிய, செல்லவும் [பாடநெறி அமைப்பு](./00-course-setup/README.md).

## 🙏 உதவ விரும்புகிறீர்களா?

உங்களிடம் பரிந்துரைகள் உள்ளனவா அல்லது எழுத்துப் பிழைகள் அல்லது குறியீட்டுப் பிழைகளைக் கண்டீர்களா? [ஒரு சிக்கலைப் பதிவு செய்யுங்கள்](https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst) அல்லது [ஒரு இழுப்பு கோரிக்கையை உருவாக்குங்கள்](https://github.com/microsoft/ai-agents-for-beginners/pulls?WT.mc_id=academic-105485-koreyst)



## 📂 ஒவ்வொரு பாடத்திலும் இருப்பவை

- README-இல் எழுதப்பட்ட பாடம்; கிடைக்கும்போது காணொளியும்
- Python மற்றும்/அல்லது .NET குறியீட்டு எடுத்துக்காட்டுகள்; பெரும்பாலான மேக Python எடுத்துக்காட்டுகள் Microsoft Foundry உடன் Microsoft Agent Framework-ஐப் பயன்படுத்துகின்றன
- உங்கள் கற்றலைத் தொடர்வதற்கான கூடுதல் ஆதாரங்களுக்கான இணைப்புகள்


## 🗃️ பாடங்கள்

| **பாடம்**                                   | **உரை மற்றும் குறியீடு**                                    | **காணொளி**                                                  | **கூடுதல் கற்றல்**                                                                     |
|----------------------------------------------|----------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------|
| AI முகவர்கள் மற்றும் முகவர் பயன்பாட்டு நிகழ்வுகள் அறிமுகம்       | [இணைப்பு](./01-intro-to-ai-agents/README.md)          | [காணொளி](https://youtu.be/3zgm60bXmQk?si=z8QygFvYQv-9WtO1)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI முகவர் கட்டமைப்புகளை ஆராய்தல்              | [இணைப்பு](./02-explore-agentic-frameworks/README.md)  | [காணொளி](https://youtu.be/ODwF-EZo_O8?si=Vawth4hzVaHv-u0H)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI முகவர் வடிவமைப்பு முறைகளைப் புரிந்துகொள்ளுதல்     | [இணைப்பு](./03-agentic-design-patterns/README.md)     | [காணொளி](https://youtu.be/m9lM8qqoOEA?si=BIzHwzstTPL8o9GF)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| கருவிப் பயன்பாட்டு வடிவமைப்பு முறை                      | [இணைப்பு](./04-tool-use/README.md)                    | [காணொளி](https://youtu.be/vieRiPRx-gI?si=2z6O2Xu2cu_Jz46N)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| முகவர் சார்ந்த RAG                                  | [இணைப்பு](./05-agentic-rag/README.md)                 | [காணொளி](https://youtu.be/WcjAARvdL7I?si=gKPWsQpKiIlDH9A3)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| நம்பகமான AI முகவர்களை உருவாக்குதல்               | [இணைப்பு](./06-building-trustworthy-agents/README.md) | [காணொளி](https://youtu.be/iZKkMEGBCUQ?si=jZjpiMnGFOE9L8OK ) | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| திட்டமிடல் வடிவமைப்பு முறை                      | [இணைப்பு](./07-planning-design/README.md)             | [காணொளி](https://youtu.be/kPfJ2BrBCMY?si=6SC_iv_E5-mzucnC)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| பல-முகவர் வடிவமைப்பு முறை                   | [இணைப்பு](./08-multi-agent/README.md)                 | [காணொளி](https://youtu.be/V6HpE9hZEx0?si=rMgDhEu7wXo2uo6g)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| சுயசிந்தனை வடிவமைப்பு முறை                 | [இணைப்பு](./09-metacognition/README.md)               | [காணொளி](https://youtu.be/His9R6gw6Ec?si=8gck6vvdSNCt6OcF)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| உற்பத்திச் சூழலில் AI முகவர்கள்                      | [இணைப்பு](./10-ai-agents-production/README.md)        | [காணொளி](https://youtu.be/l4TP6IyJxmQ?si=31dnhexRo6yLRJDl)  | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| முகவர் நெறிமுறைகளைப் பயன்படுத்துதல் (MCP, A2A மற்றும் NLWeb) | [இணைப்பு](./11-agentic-protocols/README.md)           | [காணொளி](https://youtu.be/X-Dh9R3Opn8)                                 | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI முகவர்களுக்கான சூழல் பொறியியல்            | [இணைப்பு](./12-context-engineering/README.md)         | [காணொளி](https://youtu.be/F5zqRV7gEag)                                 | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| முகவர் நினைவகத்தை நிர்வகித்தல்                      | [இணைப்பு](./13-agent-memory/README.md)     |      [காணொளி](https://youtu.be/QrYbHesIxpw?si=vZkVwKrQ4ieCcIPx)                                                      |                                                                                        |
| Microsoft Agent Framework-ஐ ஆராய்தல்                         | [இணைப்பு](./14-microsoft-agent-framework/README.md)                            |                                                            |                                                                                        |
| கணினியைப் பயன்படுத்தும் முகவர்களை உருவாக்குதல் (CUA)           | [இணைப்பு](./15-browser-use/README.md)     |                                                            | [இணைப்பு](https://docs.browser-use.com/examples/templates/playwright-integration)         |
| அளவிடக்கூடிய முகவர்களைப் பயன்படுத்துதல்                    | [இணைப்பு](./16-deploying-scalable-agents/README.md) |                                                    | [இணைப்பு](https://learn.microsoft.com/azure/foundry/agents/overview)                      |
| உள்ளூரில் AI முகவர்களை உருவாக்குதல்                     | [இணைப்பு](./17-creating-local-ai-agents/README.md)  |                                                    | [இணைப்பு](https://learn.microsoft.com/azure/foundry-local/get-started)                   |
| AI முகவர்களைப் பாதுகாத்தல்                           | [இணைப்பு](./18-securing-ai-agents/README.md)  |                                                            | [இணைப்பு](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |

## 🎒 பிற பாடநெறிகள்

எங்கள் குழு பிற பாடநெறிகளையும் உருவாக்குகிறது! பாருங்கள்:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![தொடக்கநிலையாளர்களுக்கான LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![தொடக்கநிலையாளர்களுக்கான LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![தொடக்கநிலையாளர்களுக்கான LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / முகவர்கள்
[![தொடக்கநிலையாளர்களுக்கான AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான எட்ஜ் AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான AI முகவர்கள்](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### உருவாக்கும் AI தொடர்
[![தொடக்கநிலையாளர்களுக்கான உருவாக்கும் AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![உருவாக்கும் AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![உருவாக்கும் AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![உருவாக்கும் AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### அடிப்படை கற்றல்
[![தொடக்கநிலையாளர்களுக்கான இயந்திரக் கற்றல்](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான தரவு அறிவியல்](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான இணையப் பாதுகாப்பு](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![தொடக்கநிலையாளர்களுக்கான வலை மேம்பாடு](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![தொடக்கநிலையாளர்களுக்கான XR மேம்பாடு](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot தொடர்
[![AI இணை நிரலாக்கத்திற்கான Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C-க்கான Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot சாகசம்](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 🌟 சமூகத்திற்கு நன்றி

நன்றி [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) Agentic RAG-ஐ விளக்கும் முக்கியமான குறியீட்டு மாதிரிகளைப் பங்களித்ததற்கு. 

## பங்களித்தல்

இந்தத் திட்டம் பங்களிப்புகளையும் பரிந்துரைகளையும் வரவேற்கிறது. பெரும்பாலான பங்களிப்புகளுக்கு, நீங்கள் பின்வரும் ஒப்பந்தத்தில் கையொப்பமிட வேண்டும்:
பங்களிப்பாளர் உரிம ஒப்பந்தம் (CLA) உங்கள் பங்களிப்பைப் பயன்படுத்துவதற்கான உரிமையை எங்களுக்கு வழங்க உங்களுக்கு உரிமை உண்டு என்றும், அதை உண்மையில் வழங்குகிறீர்கள் என்றும் அறிவிக்கும்
உங்கள் பங்களிப்பைப் பயன்படுத்துவதற்கான உரிமைகள். விவரங்களுக்கு, இங்கே செல்லவும் <https://cla.opensource.microsoft.com>.

நீங்கள் ஒரு புல் கோரிக்கையைச் சமர்ப்பிக்கும்போது, நீங்கள் வழங்க வேண்டியதா என்பதை CLA போட் தானாகவே தீர்மானிக்கும்
ஒரு CLA-ஐ, மேலும் PR-ஐ பொருத்தமான முறையில் அலங்கரிக்கும் (எ.கா., நிலைச் சரிபார்ப்பு, கருத்து). போட் வழங்கும் வழிமுறைகளைப் பின்பற்றினால் போதும்.
எங்கள் CLA-ஐப் பயன்படுத்தும் எல்லா களஞ்சியங்களிலும் இதை ஒருமுறை மட்டுமே செய்ய வேண்டும்.

இந்தத் திட்டம் பின்வருவதை ஏற்றுக்கொண்டுள்ளது: [Microsoft திறந்த மூல நடத்தை விதிமுறை](https://opensource.microsoft.com/codeofconduct/).
மேலும் தகவலுக்கு, பார்க்கவும் [நடத்தை விதிமுறை குறித்த அடிக்கடி கேட்கப்படும் கேள்விகள்](https://opensource.microsoft.com/codeofconduct/faq/) அல்லது
தொடர்புகொள்ளவும் [opencode@microsoft.com](mailto:opencode@microsoft.com) கூடுதல் கேள்விகள் அல்லது கருத்துகள் ஏதேனும் இருந்தால்.

## வர்த்தகக் குறியீடுகள்

இந்தத் திட்டத்தில் திட்டங்கள், தயாரிப்புகள் அல்லது சேவைகளுக்கான வர்த்தகக் குறியீடுகள் அல்லது லோகோக்கள் இருக்கலாம். Microsoft-இன் அங்கீகரிக்கப்பட்ட
வர்த்தகக் குறியீடுகள் அல்லது லோகோக்களின் பயன்பாடு, பின்வருவனவற்றுக்கு உட்பட்டது; அவற்றைப் பின்பற்றவும் வேண்டும்:
[Microsoft-இன் வர்த்தகக் குறியீடு மற்றும் பிராண்ட் வழிகாட்டுதல்கள்](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
இந்தத் திட்டத்தின் மாற்றியமைக்கப்பட்ட பதிப்புகளில் Microsoft வர்த்தகக் குறியீடுகள் அல்லது லோகோக்களைப் பயன்படுத்துவது குழப்பத்தை ஏற்படுத்தவோ, Microsoft ஆதரவளிப்பதாகக் குறிப்பிடவோ கூடாது.
மூன்றாம் தரப்பினரின் வர்த்தகக் குறியீடுகள் அல்லது லோகோக்களைப் பயன்படுத்துவது, அந்தந்த மூன்றாம் தரப்பினரின் கொள்கைகளுக்கு உட்பட்டது.

## உதவி பெறுதல்


AI செயலிகளை உருவாக்கும்போது சிக்கிக்கொண்டாலோ, ஏதேனும் கேள்விகள் இருந்தாலோ, இதில் இணையுங்கள்:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Azure_AI_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

தயாரிப்பு குறித்த கருத்துகள் அல்லது உருவாக்கும்போது நேரும் பிழைகள் குறித்து தெரிவிக்க, இங்கு செல்லுங்கள்:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Azure_AI_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->