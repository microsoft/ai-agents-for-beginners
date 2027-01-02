# Microsoft Foundry-இல் ஓர் ஏஜெண்டை உருவாக்கவும்

இந்தப் பயிற்சியில், Microsoft Foundry திட்டத்தில் ஒரு prompt ஏஜெண்டை உருவாக்கி, கற்பனையான விமானத் தகவல்களைக் கொண்டு அதைச் சோதிப்பீர்கள். Foundry மாதிரியின் ஒரு பதிப்பு, வழிமுறைகள் மற்றும் கருவிகளைச் சேமித்து, நீங்கள் அதை அழைக்கும்போது prompt-ஏஜென்ட் செயல்சுழற்சியை இயக்குகிறது. இந்தப் பயிற்சி உண்மையான விமான நிறுவனத்துடன் இணைவதில்லை அல்லது விமானங்களை முன்பதிவு செய்வதில்லை.

## முன்நிபந்தனைகள்

- Azure சந்தாவும், chat மாதிரி deploy செய்யப்பட்ட Microsoft Foundry திட்டமும்.
- திட்டத்தின் **Foundry User** பங்கு. உள்நுழைந்து அணுகலைச் சரிபார்க்க, பின்வருவதைப் பின்பற்றவும் [பாடநெறி அமைவு](../00-course-setup/README.md) மூலம்.
- உங்கள் திட்டத்தின் பிராந்தியத்தில் கிடைக்கும் மாதிரி deployment. மாதிரியை அழைப்பதற்குக் கட்டணம் விதிக்கப்படலாம்.

## ஒரு prompt ஏஜெண்டை உருவாக்கவும்

1. திறக்கவும் [Microsoft Foundry](https://ai.azure.com) என்பதைத் தேர்ந்தெடுத்து உங்கள் திட்டத்தைத் தேர்வுசெய்யவும்.
2. திட்ட முகப்புப் பக்கத்தில், **ஒரு ஏஜெண்டை உருவாக்கு**, என்பதன் கீழ், **ஏஜெண்டை உருவாக்கு**.
3. தனித்துவமான ஏஜெண்ட் பெயரை உள்ளிடவும்; எடுத்துக்காட்டாக, `flight-assistant-demo`.
4. deploy செய்யப்பட்ட மாதிரியைத் தேர்ந்தெடுக்கவும்.
5. பின்வருவன போன்ற வழிமுறைகளைச் சேர்க்கவும்:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. தேர்ந்தெடுக்கவும் **உருவாக்கு** என்பதைத் தேர்ந்தெடுத்து ஏஜெண்ட் விளையாட்டரங்கத்தைத் திறக்கவும். கேட்கப்பட்டால், ஏஜெண்ட் வரையறையை மதிப்பாய்வு செய்து சேமிக்கவும்.

## பல திருப்ப உரையாடலைச் சோதிக்கவும்

1. கேளுங்கள்: `What time does Northstar 204 depart?`
2. தொடர்க் கேள்வி கேளுங்கள்: `Which cities does it connect?`
3. கற்பனையான வழிமுறைகளின் அடிப்படையில் ஏஜெண்ட் பதிலளிப்பதையும், அதே உரையாடலில் தொடர்க் கேள்வியைப் புரிந்துகொள்வதையும் உறுதிப்படுத்தவும்.

ஏஜெண்டிடம் நிகழ்நேர விமானத் தரவு இல்லை. வழிமுறைகளை அடிப்படையாகக் கொண்ட prompt ஏஜெண்ட் எவ்வாறு செயல்படுகிறது என்பதை அதன் பதில்கள் காட்டுகின்றன; அவை பயணத் தகவல்கள் அல்ல.

## Microsoft Copilot harness முன்னோட்டத்தை முயற்சிக்கவும்

Microsoft Copilot harness என்பது, ஒரு **புதிய prompt ஏஜெண்டுக்கான**, விருப்பத்தேர்வு இயக்கநேரம்; இது தனியான ஏஜெண்ட் வகை அல்ல. போர்ட்டலில் இதை முயற்சிக்க, மற்றொரு prompt ஏஜெண்டை உருவாக்கி, **Microsoft Copilot harness-ஐப் பயன்படுத்து** என்பதை உருவாக்கும்போது தேர்ந்தெடுக்கவும். தற்போதைய முன்னோட்டத்தில், ஏற்கெனவே உள்ள ஏஜெண்டை இந்த இயக்கநேரத்திற்கு மாற்ற முடியாது.

திட்டம் ஆதரிக்கப்படும் பிராந்தியத்தில் இருக்க வேண்டும்; மேலும் reasoning மற்றும் tool calling-ஐ ஆதரிக்கும் மாதிரியையும் கொண்டிருக்க வேண்டும். சேவை மற்றும் நிறுவனக் கொள்கைகளுக்கு உட்பட்டு, முன்னோட்டத்தில் தனிமைப்படுத்தப்பட்ட பணியிடக் கருவிகள் இயல்பாகவே இயக்கப்படும். கற்பனையான தரவைக் கொண்டு சோதிக்கவும், முன்னோட்ட வரம்புகளைப் பார்க்கவும் [Copilot harness வழிகாட்டி](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness); மேலும், உற்பத்திப் பணிச்சுமைகளுக்கு இந்த முன்னோட்டத்தைப் பயன்படுத்த வேண்டாம்.

SDK வழிமுறைக்கு, இயக்கக்கூடிய [prompt-agent harness எடுத்துக்காட்டு](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)பார்க்கவும். இது தனித்துவமான பெயருள்ள ஏஜெண்டை உருவாக்கி, agent-ஐச் சார்ந்த Responses endpoint மூலம் அதை அழைத்து, உரையாடலையும் ஏஜெண்டையும் நீக்குகிறது.

## உங்கள் சொந்தக் குறியீடு தேவைப்படும்போது hosted agent-ஐத் தேர்ந்தெடுக்கவும்

hosted agent என்பது வேறுபட்ட deployment வழிமுறை: நீங்கள் பயன்பாட்டுக் குறியீட்டையும் framework-ஐயும் வழங்குகிறீர்கள்; பின்னர் Foundry அதன் மூலம் உருவாகும் சேவையை இயக்குகிறது. Deployment-க்கு கூடுதல் திட்ட அனுமதிகளும் சேவை அமைப்பும் தேவை; prompt-ஏஜென்ட் வரையறையோ உள்ளூர் `ResponsesHostServer` மட்டும் குறியீட்டை deploy செய்யாது.

தற்போதைய [hosted-agent விரைவு தொடக்க வழிகாட்டியைப்](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) பின்பற்றவும்; அதன் [Microsoft Agent Framework Responses எடுத்துக்காட்டையும்](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)பார்க்கவும். இது திட்ட அனுமதிகள், மாதிரி மற்றும் tracing முன்நிபந்தனைகள், deployment, அழைப்பு மற்றும் சுத்தம் செய்தல் ஆகியவற்றை ஆவணப்படுத்துகிறது. உள்ளூர் framework ஏஜெண்டுகளுக்கும் deploy செய்யப்பட்ட ஏஜெண்டுகளுக்கும் இடையிலான வேறுபாட்டைப் பார்க்க, [பாடம் 16](../16-deploying-scalable-agents/README.md).

## சுத்தம் செய்தல்

இனி தேவையில்லை என்றால், நீங்கள் உருவாக்கிய demo ஏஜெண்டை மட்டும் நீக்கவும். பிற பாடங்கள் அல்லது கற்பவர்கள் பயன்படுத்தினால், பகிரப்பட்ட திட்டத்தையும் மாதிரி deployment-ஐயும் வைத்திருக்கவும். SDK harness எடுத்துக்காட்டு, தான் உருவாக்கிய பதிப்பையும் உரையாடலையும் தானாகவே நீக்குகிறது.

## மேலும் படிக்க

- [ஒரு prompt ஏஜெண்டை உருவாக்கவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry-இல் prompt ஏஜெண்டுகள்](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [prompt ஏஜெண்டுகளுடன் Microsoft Copilot harness-ஐப் பயன்படுத்துதல் (முன்னோட்டம்)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [hosted agent-ஐ deploy செய்யவும்](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry பங்கு அடிப்படையிலான அணுகல் கட்டுப்பாடு](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->