[![நம்பகமான AI முகவர்கள்](../../../translated_images/ta/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(இந்தப் பாடத்தின் காணொளியைக் காண மேலே உள்ள படத்தைக் கிளிக் செய்யவும்)_

# நம்பகமான AI முகவர்களை உருவாக்குதல்

## அறிமுகம்

இந்தப் பாடத்தில் பின்வருவன இடம்பெறும்:

- பாதுகாப்பான மற்றும் பயனுள்ள AI முகவர்களை உருவாக்கி பயன்படுத்துவது எப்படி
- AI முகவர்களை உருவாக்கும்போது கவனிக்க வேண்டிய முக்கியமான பாதுகாப்புக் கருத்துகள்.
- AI முகவர்களை உருவாக்கும்போது தரவு மற்றும் பயனர் தனியுரிமையைப் பராமரிப்பது எப்படி.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தை முடித்த பிறகு, பின்வருவனவற்றைச் செய்ய உங்களுக்குத் தெரிந்திருக்கும்:

- AI முகவர்களை உருவாக்கும்போது ஏற்படும் அபாயங்களைக் கண்டறிந்து குறைத்தல்.
- தரவு மற்றும் அணுகல் முறையாக நிர்வகிக்கப்படுவதை உறுதிசெய்யும் பாதுகாப்பு நடவடிக்கைகளைச் செயல்படுத்துதல்.
- தரவுத் தனியுரிமையைப் பராமரித்து, தரமான பயனர் அனுபவத்தை வழங்கும் AI முகவர்களை உருவாக்குதல்.

## பாதுகாப்பு

பாதுகாப்பான முகவர் அடிப்படையிலான பயன்பாடுகளை உருவாக்குவது குறித்து முதலில் பார்ப்போம். AI முகவர் திட்டமிட்டபடி செயல்படுவதே பாதுகாப்பு என்பதன் பொருள். முகவர் அடிப்படையிலான பயன்பாடுகளை உருவாக்குபவர்களாக, பாதுகாப்பை அதிகரிக்க எங்களிடம் முறைகளும் கருவிகளும் உள்ளன:

### சிஸ்டம் செய்திக் கட்டமைப்பை உருவாக்குதல்

பெரிய மொழி மாதிரிகளை (LLMகள்) பயன்படுத்தி AI பயன்பாட்டை நீங்கள் எப்போதாவது உருவாக்கியிருந்தால், வலுவான சிஸ்டம் ப்ராம்ப்ட் அல்லது சிஸ்டம் செய்தியை வடிவமைப்பதன் முக்கியத்துவம் உங்களுக்குத் தெரியும். LLM பயனர் மற்றும் தரவுடன் எவ்வாறு தொடர்புகொள்ள வேண்டும் என்பதற்கான மெட்டா விதிகள், வழிமுறைகள் மற்றும் வழிகாட்டுதல்களை இந்தப் ப்ராம்ப்ட்கள் நிறுவுகின்றன.

AI முகவர்களுக்கு, சிஸ்டம் ப்ராம்ப்ட் இன்னும் முக்கியமானது; ஏனெனில், நாங்கள் அவர்களுக்காக வடிவமைத்துள்ள பணிகளை நிறைவேற்ற AI முகவர்களுக்கு மிகவும் குறிப்பான வழிமுறைகள் தேவைப்படும்.

அளவிடக்கூடிய சிஸ்டம் ப்ராம்ப்ட்களை உருவாக்க, எங்கள் பயன்பாட்டில் ஒன்று அல்லது பல முகவர்களை உருவாக்க சிஸ்டம் செய்திக் கட்டமைப்பைப் பயன்படுத்தலாம்:

![சிஸ்டம் செய்திக் கட்டமைப்பை உருவாக்குதல்](../../../translated_images/ta/system-message-framework.3a97368c92d11d68.webp)

#### படி 1: மெட்டா சிஸ்டம் செய்தியை உருவாக்குதல் 

நாங்கள் உருவாக்கும் முகவர்களுக்கான சிஸ்டம் ப்ராம்ப்ட்களை உருவாக்க LLM ஒரு மெட்டா ப்ராம்ப்ட்டைப் பயன்படுத்தும். தேவைப்பட்டால் பல முகவர்களைத் திறமையாக உருவாக்கும் வகையில், அதை ஒரு வார்ப்புருவாக வடிவமைக்கிறோம்.

LLM-க்கு வழங்கக்கூடிய மெட்டா சிஸ்டம் செய்தியின் எடுத்துக்காட்டு இதோ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### படி 2: அடிப்படை ப்ராம்ப்ட்டை உருவாக்குதல்

அடுத்த படியாக, AI முகவரை விவரிக்கும் அடிப்படை ப்ராம்ப்ட்டை உருவாக்க வேண்டும். முகவரின் பங்கு, அது நிறைவேற்றும் பணிகள் மற்றும் முகவருக்கான பிற பொறுப்புகள் ஆகியவற்றைச் சேர்க்க வேண்டும்.

இதோ ஓர் எடுத்துக்காட்டு:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### படி 3: LLM-க்கு அடிப்படை சிஸ்டம் செய்தியை வழங்குதல்

இப்போது மெட்டா சிஸ்டம் செய்தியை சிஸ்டம் செய்தியாகவும், எங்கள் அடிப்படை சிஸ்டம் செய்தியையும் வழங்குவதன் மூலம் இந்த சிஸ்டம் செய்தியை மேம்படுத்தலாம்.

இது எங்கள் AI முகவர்களுக்கு வழிகாட்டுவதற்காகச் சிறப்பாக வடிவமைக்கப்பட்ட சிஸ்டம் செய்தியை உருவாக்கும்:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### படி 4: மீண்டும் மீண்டும் மேம்படுத்துதல்

இந்த சிஸ்டம் செய்திக் கட்டமைப்பின் பயன், பல முகவர்களுக்கான சிஸ்டம் செய்திகளை எளிதாக அளவிடக்கூடிய வகையில் உருவாக்குவதோடு, காலப்போக்கில் உங்கள் சிஸ்டம் செய்திகளையும் மேம்படுத்த முடிவதாகும். உங்கள் முழுமையான பயன்பாட்டுத் தேவைக்காக, முதல் முறையிலேயே சரியாகச் செயல்படும் சிஸ்டம் செய்தியைப் பெறுவது அரிது. அடிப்படை சிஸ்டம் செய்தியில் சிறிய மாற்றங்களையும் மேம்பாடுகளையும் செய்து, அதை சிஸ்டம் மூலம் இயக்குவதன் மூலம் முடிவுகளை ஒப்பிட்டு மதிப்பிடலாம்.

## அச்சுறுத்தல்களைப் புரிந்துகொள்ளுதல்

நம்பகமான AI முகவர்களை உருவாக்க, உங்கள் AI முகவருக்கான அபாயங்களையும் அச்சுறுத்தல்களையும் புரிந்துகொண்டு குறைப்பது முக்கியம். AI முகவர்களுக்கு ஏற்படக்கூடிய பல்வேறு அச்சுறுத்தல்களில் சிலவற்றையும், அவற்றுக்காக நீங்கள் எவ்வாறு சிறப்பாகத் திட்டமிட்டுத் தயாராகலாம் என்பதையும் பார்ப்போம்.

![அச்சுறுத்தல்களைப் புரிந்துகொள்ளுதல்](../../../translated_images/ta/understanding-threats.89edeada8a97fc0f.webp)

### பணி மற்றும் வழிமுறைகள்

**விளக்கம்:** தாக்குபவர்கள் ப்ராம்ப்ட்களை வழங்குவதன் மூலமோ உள்ளீடுகளைக் கையாளுவதன் மூலமோ AI முகவரின் வழிமுறைகள் அல்லது இலக்குகளை மாற்ற முயற்சிக்கின்றனர்.

**தணிப்பு**: AI முகவர் அவற்றைச் செயலாக்குவதற்கு முன், ஆபத்தான ப்ராம்ப்ட்களைக் கண்டறிய சரிபார்ப்புச் சோதனைகளையும் உள்ளீட்டு வடிப்பான்களையும் இயக்கவும். இந்தத் தாக்குதல்களுக்கு பொதுவாக முகவருடன் அடிக்கடி தொடர்புகொள்வது தேவைப்படுவதால், உரையாடலில் இடம்பெறும் சுற்றுகளின் எண்ணிக்கையைக் கட்டுப்படுத்துவதும் இத்தகைய தாக்குதல்களைத் தடுப்பதற்கான மற்றொரு வழியாகும்.

### முக்கியமான சிஸ்டங்களுக்கான அணுகல்

**விளக்கம்**: முக்கியமான தரவைச் சேமிக்கும் சிஸ்டங்கள் மற்றும் சேவைகளுக்கான அணுகல் AI முகவருக்கு இருந்தால், தாக்குபவர்கள் முகவருக்கும் இந்தச் சேவைகளுக்கும் இடையிலான தொடர்பைச் சீர்குலைக்கலாம். இவை நேரடித் தாக்குதல்களாகவோ அல்லது முகவர் வழியாக இந்தச் சிஸ்டங்களைப் பற்றிய தகவல்களைப் பெறுவதற்கான மறைமுக முயற்சிகளாகவோ இருக்கலாம்.

**தணிப்பு**: இத்தகைய தாக்குதல்களைத் தடுக்க, AI முகவர்களுக்கு அவசியமான சிஸ்டங்களை மட்டுமே அணுகும் உரிமை வழங்கப்பட வேண்டும். முகவருக்கும் சிஸ்டத்துக்கும் இடையிலான தொடர்பும் பாதுகாப்பாக இருக்க வேண்டும். அங்கீகாரம் மற்றும் அணுகல் கட்டுப்பாட்டைச் செயல்படுத்துவது இந்தத் தகவலைப் பாதுகாப்பதற்கான மற்றொரு வழியாகும்.

### வளங்கள் மற்றும் சேவைகளின் மீது அதிகச் சுமை

**விளக்கம்:** பணிகளை நிறைவேற்ற AI முகவர்கள் பல்வேறு கருவிகளையும் சேவைகளையும் அணுகலாம். AI முகவர் வழியாக அதிக எண்ணிக்கையிலான கோரிக்கைகளை அனுப்பி இந்தச் சேவைகளைத் தாக்க, தாக்குபவர்கள் இந்தத் திறனைப் பயன்படுத்தலாம்; இதனால் சிஸ்டம் தோல்வியடையலாம் அல்லது அதிகச் செலவுகள் ஏற்படலாம்.

**தணிப்பு:** ஒரு சேவைக்கு AI முகவர் அனுப்பக்கூடிய கோரிக்கைகளின் எண்ணிக்கையைக் கட்டுப்படுத்தும் கொள்கைகளைச் செயல்படுத்தவும். உரையாடல் சுற்றுகளின் எண்ணிக்கையையும் உங்கள் AI முகவருக்கான கோரிக்கைகளையும் கட்டுப்படுத்துவது இத்தகைய தாக்குதல்களைத் தடுப்பதற்கான மற்றொரு வழியாகும்.

### அறிவுத் தளத்தை நச்சுப்படுத்துதல்

**விளக்கம்:** இந்த வகைத் தாக்குதல் AI முகவரை நேரடியாகக் குறிவைப்பதில்லை; மாறாக, அறிவுத் தளத்தையும் AI முகவர் பயன்படுத்தும் பிற சேவைகளையும் குறிவைக்கிறது. ஒரு பணியை நிறைவேற்ற AI முகவர் பயன்படுத்தும் தரவு அல்லது தகவலைச் சிதைப்பது இதில் அடங்கலாம்; இதனால் பயனருக்கு ஒருதலைப்பட்சமான அல்லது எதிர்பாராத பதில்கள் கிடைக்கலாம்.

**தணிப்பு:** AI முகவர் அதன் பணிப்பாய்வுகளில் பயன்படுத்தும் தரவைத் தொடர்ந்து சரிபார்க்கவும். இத்தகைய தாக்குதலைத் தவிர்க்க, இந்தத் தரவுக்கான அணுகல் பாதுகாப்பானது என்பதையும் நம்பகமான நபர்களால் மட்டுமே அது மாற்றப்படுகிறது என்பதையும் உறுதிசெய்யவும்.

### தொடர்ச்சியான பிழைகள்

**விளக்கம்:** பணிகளை நிறைவேற்ற AI முகவர்கள் பல்வேறு கருவிகளையும் சேவைகளையும் அணுகுகின்றனர். தாக்குபவர்களால் ஏற்படுத்தப்படும் பிழைகள், AI முகவர் இணைக்கப்பட்டுள்ள பிற சிஸ்டங்கள் தோல்வியடையச் செய்து, தாக்குதல் பரவலாகவும் சரிசெய்வதற்கு கடினமாகவும் மாற வழிவகுக்கும்.

**தணிப்பு**: இதைத் தவிர்ப்பதற்கான ஒரு வழி, Docker கண்டெய்னரில் பணிகளைச் செய்வது போன்ற வரையறுக்கப்பட்ட சூழலில் AI முகவரைச் செயல்பட வைப்பதாகும்; இதனால் நேரடி சிஸ்டம் தாக்குதல்களைத் தடுக்கலாம். சில சிஸ்டங்கள் பிழையுடன் பதிலளிக்கும்போது மாற்று வழிமுறைகளையும் மீண்டும் முயற்சிக்கும் தர்க்கத்தையும் உருவாக்குவது, பெரிய அளவிலான சிஸ்டம் தோல்விகளைத் தடுப்பதற்கான மற்றொரு வழியாகும்.

## மனிதர் ஈடுபடும் செயல்முறை

நம்பகமான AI முகவர் சிஸ்டங்களை உருவாக்குவதற்கான மற்றொரு பயனுள்ள வழி, மனிதர் ஈடுபடும் செயல்முறையைப் பயன்படுத்துவதாகும். செயல்பாட்டின்போது பயனர்கள் முகவர்களுக்குப் பின்னூட்டம் வழங்கும் ஒரு பணிப்பாய்வை இது உருவாக்குகிறது. செயல்பாட்டில் உள்ள செயல்முறைக்கு ஒப்புதல் அளிப்பதன் மூலமோ அதை நிறுத்துவதன் மூலமோ, பல-முகவர் சிஸ்டத்தில் பயனர்கள் முகவர்களாகவே செயல்படுகின்றனர்.

![செயல்முறையில் மனிதர்](../../../translated_images/ta/human-in-the-loop.5f0068a678f62f4f.webp)

இந்தக் கருத்து எவ்வாறு செயல்படுத்தப்படுகிறது என்பதைக் காட்ட, Microsoft Agent Framework-ஐப் பயன்படுத்தும் குறியீட்டுத் துணுக்கு இதோ:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## முடிவுரை

நம்பகமான AI முகவர்களை உருவாக்குவதற்கு கவனமான வடிவமைப்பு, வலுவான பாதுகாப்பு நடவடிக்கைகள் மற்றும் தொடர்ச்சியான மேம்பாடு தேவை. கட்டமைக்கப்பட்ட மெட்டா ப்ராம்ப்டிங் சிஸ்டங்களைச் செயல்படுத்தி, சாத்தியமான அச்சுறுத்தல்களைப் புரிந்துகொண்டு, தணிப்பு உத்திகளைப் பயன்படுத்துவதன் மூலம், பாதுகாப்பானதும் பயனுள்ளதுமான AI முகவர்களை உருவாக்கலாம். கூடுதலாக, மனிதர் ஈடுபடும் அணுகுமுறையைச் சேர்ப்பது, அபாயங்களைக் குறைத்துக்கொண்டே AI முகவர்கள் பயனர் தேவைகளுக்கு ஏற்ப செயல்படுவதை உறுதிசெய்கிறது. AI தொடர்ந்து வளர்ச்சியடைவதால், பாதுகாப்பு, தனியுரிமை மற்றும் நெறிமுறைக் கருத்துகள் ஆகியவற்றில் முன்கூட்டிய கவனத்தைப் பராமரிப்பது, AI-ஆல் இயக்கப்படும் சிஸ்டங்களில் நம்பிக்கையையும் நம்பகத்தன்மையையும் வளர்ப்பதற்கு முக்கியமாக இருக்கும்.

## குறியீட்டு எடுத்துக்காட்டுகள்

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): மெட்டா-ப்ராம்ப்ட் சிஸ்டம்-செய்திக் கட்டமைப்பின் படிப்படியான விளக்கம்.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): நம்பகமான முகவர்களுக்கான செயலுக்கு முந்தைய ஒப்புதல் வாயில்கள், அபாய நிலை வகைப்படுத்தல் மற்றும் தணிக்கைப் பதிவு.

### நம்பகமான AI முகவர்களை உருவாக்குவது குறித்து மேலும் கேள்விகள் உள்ளனவா?

மற்ற கற்றலாளர்களைச் சந்திக்கவும், அலுவலக நேர அமர்வுகளில் பங்கேற்கவும், உங்கள் AI முகவர் தொடர்பான கேள்விகளுக்குப் பதில் பெறவும் [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-இல் இணையுங்கள்.

## கூடுதல் வளங்கள்

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry-க்கான பொறுப்பான AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry-இல் மதிப்பீடும் கண்காணிப்புத் திறனும்</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">பாதுகாப்பு சிஸ்டம் செய்திகள்</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">அபாய மதிப்பீட்டு வார்ப்புரு</a>

## முந்தைய பாடம்

[Agentic RAG](../05-agentic-rag/README.md)

## அடுத்த பாடம்

[திட்டமிடல் வடிவமைப்பு முறை](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->