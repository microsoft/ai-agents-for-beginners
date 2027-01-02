[![நம்பகமான AI முகவர்கள்](../../../translated_images/ta/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(இந்தப் பாடத்தின் காணொளியைக் காண மேலுள்ள படத்தைக் கிளிக் செய்யவும்)_

# நம்பகமான AI முகவர்களை உருவாக்குதல்

## அறிமுகம்

இந்தப் பாடத்தில் இடம்பெறுபவை:

- பாதுகாப்பான மற்றும் பயனுள்ள AI முகவர்களை உருவாக்கி பயன்படுத்துதல்
- AI முகவர்களை உருவாக்கும்போது கவனிக்க வேண்டிய முக்கியமான பாதுகாப்பு அம்சங்கள்.
- AI முகவர்களை உருவாக்கும்போது தரவு மற்றும் பயனர் தனியுரிமையைப் பராமரித்தல்.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தை முடித்த பிறகு, உங்களால் பின்வருவனவற்றைச் செய்ய முடியும்:

- AI முகவர்களை உருவாக்கும்போது ஏற்படும் அபாயங்களைக் கண்டறிந்து குறைத்தல்.
- தரவு மற்றும் அணுகல் முறையாக நிர்வகிக்கப்படுவதை உறுதிசெய்யப் பாதுகாப்பு நடவடிக்கைகளைச் செயல்படுத்துதல்.
- தரவு தனியுரிமையைப் பராமரித்து, தரமான பயனர் அனுபவத்தை வழங்கும் AI முகவர்களை உருவாக்குதல்.

## பாதுகாப்பு

பாதுகாப்பான முகவர் சார்ந்த பயன்பாடுகளை உருவாக்குவது பற்றி முதலில் பார்ப்போம். பாதுகாப்பு என்பது AI முகவர் திட்டமிட்டபடி செயல்படுவதைக் குறிக்கிறது. முகவர் சார்ந்த பயன்பாடுகளை உருவாக்குபவர்களாகிய நாம், பாதுகாப்பை அதிகப்படுத்தப் பல முறைகளையும் கருவிகளையும் பயன்படுத்தலாம்:

### கணினி செய்தி கட்டமைப்பை உருவாக்குதல்

நீங்கள் எப்போதாவது பெரிய மொழி மாதிரிகளைப் பயன்படுத்தி AI பயன்பாட்டை உருவாக்கியிருந்தால் (LLMs), வலுவான கணினி அறிவுறுத்தலை அல்லது கணினி செய்தியை வடிவமைப்பதன் முக்கியத்துவம் உங்களுக்குத் தெரியும். LLM பயனருடனும் தரவுடனும் எவ்வாறு தொடர்புகொள்ள வேண்டும் என்பதற்கான மேல்நிலை விதிகள், அறிவுறுத்தல்கள், வழிகாட்டுதல்கள் ஆகியவற்றை இந்த அறிவுறுத்தல்கள் நிறுவுகின்றன.

AI முகவர்களுக்கு, கணினி அறிவுறுத்தல் இன்னும் முக்கியமானது; ஏனெனில், நாம் அவற்றுக்காக வடிவமைத்துள்ள பணிகளை முடிக்க AI முகவர்களுக்கு மிகவும் குறிப்பான அறிவுறுத்தல்கள் தேவைப்படும்.

அளவிடக்கூடிய கணினி அறிவுறுத்தல்களை உருவாக்க, எங்கள் பயன்பாட்டில் ஒன்று அல்லது அதற்கு மேற்பட்ட முகவர்களை உருவாக்கக் கணினி செய்தி கட்டமைப்பைப் பயன்படுத்தலாம்:

![கணினி செய்தி கட்டமைப்பை உருவாக்குதல்](../../../translated_images/ta/system-message-framework.3a97368c92d11d68.webp)

#### படி 1: மெட்டா கணினி செய்தியை உருவாக்குதல் 

நாம் உருவாக்கும் முகவர்களுக்கான கணினி அறிவுறுத்தல்களை உருவாக்க LLM பயன்படுத்தும் வகையில் மெட்டா அறிவுறுத்தல் பயன்படும். தேவைப்பட்டால் பல முகவர்களைத் திறமையாக உருவாக்க, இதை ஒரு வார்ப்புருவாக வடிவமைக்கிறோம்.

LLM-க்கு வழங்கக்கூடிய மெட்டா கணினி செய்திக்கான எடுத்துக்காட்டு இதோ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### படி 2: அடிப்படை அறிவுறுத்தலை உருவாக்குதல்

அடுத்த படியாக AI முகவரை விவரிக்கும் அடிப்படை அறிவுறுத்தலை உருவாக்க வேண்டும். முகவரின் பங்கு, அது செய்ய வேண்டிய பணிகள், அதன் பிற பொறுப்புகள் ஆகியவற்றை இதில் சேர்க்க வேண்டும்.

இதோ ஓர் எடுத்துக்காட்டு:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### படி 3: LLM-க்கு அடிப்படை கணினி செய்தியை வழங்குதல்

இப்போது, மெட்டா கணினி செய்தியை கணினி செய்தியாகவும், நமது அடிப்படை கணினி செய்தியையும் வழங்கி இதை மேம்படுத்தலாம்.

இதனால், எங்கள் AI முகவர்களுக்கு வழிகாட்டுவதற்காகச் சிறப்பாக வடிவமைக்கப்பட்ட கணினி செய்தி உருவாகும்:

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

#### படி 4: மீளாய்வு செய்து மேம்படுத்துதல்

இந்தக் கணினி செய்தி கட்டமைப்பின் பயன், பல முகவர்களுக்கான கணினி செய்திகளை எளிதாகப் பெருமளவில் உருவாக்குவதோடு, காலப்போக்கில் அவற்றை மேம்படுத்தவும் உதவுவதாகும். உங்கள் முழுப் பயன்பாட்டுத் தேவைக்கும் முதல் முயற்சியிலேயே சரியாகச் செயல்படும் கணினி செய்தி கிடைப்பது அரிது. அடிப்படை கணினி செய்தியில் சிறிய மாற்றங்களையும் மேம்பாடுகளையும் செய்து, அதை அமைப்பின் மூலம் இயக்குவதன் மூலம் முடிவுகளை ஒப்பிட்டு மதிப்பிடலாம்.

## அச்சுறுத்தல்களைப் புரிந்துகொள்ளுதல்

நம்பகமான AI முகவர்களை உருவாக்க, உங்கள் AI முகவருக்கான அபாயங்களையும் அச்சுறுத்தல்களையும் புரிந்துகொண்டு குறைப்பது முக்கியம். AI முகவர்களுக்கு ஏற்படக்கூடிய பல்வேறு அச்சுறுத்தல்களில் சிலவற்றையும், அவற்றுக்குச் சிறப்பாகத் திட்டமிட்டு தயாராகும் வழிகளையும் பார்ப்போம்.

![அச்சுறுத்தல்களைப் புரிந்துகொள்ளுதல்](../../../translated_images/ta/understanding-threats.89edeada8a97fc0f.webp)

### பணி மற்றும் அறிவுறுத்தல்

**விளக்கம்:** அறிவுறுத்தல்களை மாற்றவோ, AI முகவரின் இலக்குகளை மாற்றவோ, அறிவுறுத்தல்கள் அல்லது உள்ளீடுகளைக் கையாள்வதன் மூலம் தாக்குதலாளர்கள் முயற்சிக்கின்றனர்.

**தடுப்பு**: AI முகவர் அவற்றைச் செயலாக்குவதற்கு முன்பு, ஆபத்தானதாக இருக்கக்கூடிய அறிவுறுத்தல்களைக் கண்டறிய சரிபார்ப்புகளையும் உள்ளீட்டு வடிகட்டிகளையும் செயல்படுத்தவும். இந்தத் தாக்குதல்களுக்கு பொதுவாக முகவருடன் அடிக்கடி தொடர்புகொள்ள வேண்டியிருப்பதால், உரையாடலின் சுற்றுகளின் எண்ணிக்கையைக் கட்டுப்படுத்துவதும் இத்தகைய தாக்குதல்களைத் தடுக்க உதவும்.

### முக்கியமான அமைப்புகளுக்கான அணுகல்

**விளக்கம்**: முக்கியமான தரவைச் சேமிக்கும் அமைப்புகள் மற்றும் சேவைகளை AI முகவர் அணுக முடிந்தால், முகவருக்கும் இந்தச் சேவைகளுக்கும் இடையிலான தொடர்பைத் தாக்குதலாளர்கள் சமரசம் செய்யலாம். இவை நேரடித் தாக்குதல்களாகவோ, முகவர் மூலம் இந்த அமைப்புகளைப் பற்றிய தகவல்களைப் பெறுவதற்கான மறைமுக முயற்சிகளாகவோ இருக்கலாம்.

**தடுப்பு**: இத்தகைய தாக்குதல்களைத் தடுக்க, தேவையான அமைப்புகளை மட்டுமே AI முகவர்கள் அணுக அனுமதிக்க வேண்டும். முகவருக்கும் அமைப்புக்கும் இடையிலான தொடர்பும் பாதுகாப்பாக இருக்க வேண்டும். அங்கீகாரம் மற்றும் அணுகல் கட்டுப்பாட்டைச் செயல்படுத்துவதும் இந்தத் தகவலைப் பாதுகாக்கும் மற்றொரு வழியாகும்.

### வளங்கள் மற்றும் சேவைகளை அதிகச் சுமைக்கு உள்ளாக்குதல்

**விளக்கம்:** பணிகளை முடிக்க AI முகவர்கள் பல்வேறு கருவிகளையும் சேவைகளையும் அணுக முடியும். AI முகவர் வழியாகப் பெருமளவிலான கோரிக்கைகளை அனுப்பி, இந்தச் சேவைகளைத் தாக்குவதற்கு தாக்குதலாளர்கள் இந்தத் திறனைப் பயன்படுத்தலாம்; இதனால் அமைப்புகள் செயலிழக்கலாம் அல்லது அதிகச் செலவுகள் ஏற்படலாம்.

**தடுப்பு:** ஒரு சேவைக்கு AI முகவர் அனுப்பக்கூடிய கோரிக்கைகளின் எண்ணிக்கையைக் கட்டுப்படுத்தும் கொள்கைகளைச் செயல்படுத்தவும். உரையாடல் சுற்றுகள் மற்றும் உங்கள் AI முகவருக்கான கோரிக்கைகளின் எண்ணிக்கையைக் கட்டுப்படுத்துவதும் இத்தகைய தாக்குதல்களைத் தடுக்க உதவும்.

### அறிவுத் தளத்தை மாசுபடுத்துதல்

**விளக்கம்:** இந்த வகையான தாக்குதல் AI முகவரை நேரடியாக இலக்காகக் கொள்ளாமல், அறிவுத் தளத்தையும் AI முகவர் பயன்படுத்தும் பிற சேவைகளையும் இலக்காகக் கொள்கிறது. பணி முடிக்க AI முகவர் பயன்படுத்தும் தரவு அல்லது தகவலைச் சிதைப்பதும் இதில் அடங்கலாம்; இதனால் பயனருக்குச் சார்பான அல்லது எதிர்பாராத பதில்கள் கிடைக்கக்கூடும்.

**தடுப்பு:** AI முகவர் தனது பணிச்சூழல்களில் பயன்படுத்தும் தரவைத் தவறாமல் சரிபார்க்கவும். இந்த வகையான தாக்குதலைத் தவிர்க்க, தரவுக்கான அணுகல் பாதுகாப்பாக இருப்பதையும் நம்பகமான நபர்கள் மட்டுமே அதை மாற்றுவதையும் உறுதிசெய்யவும்.

### தொடர்ச்சியான பிழைகள்

**விளக்கம்:** பணிகளை முடிக்க AI முகவர்கள் பல்வேறு கருவிகளையும் சேவைகளையும் அணுகுகின்றனர். தாக்குதலாளர்களால் ஏற்படுத்தப்படும் பிழைகள், AI முகவர் இணைக்கப்பட்டுள்ள பிற அமைப்புகள் செயலிழக்க வழிவகுத்து, தாக்குதல் மேலும் பரவலாகவும் சிக்கலைக் கண்டறிந்து சரிசெய்வது கடினமாகவும் மாறலாம்.

**தடுப்பு**: இதைத் தவிர்ப்பதற்கான ஒரு வழி, நேரடி அமைப்புத் தாக்குதல்களைத் தடுக்க, Docker கொள்கலனில் பணிகளைச் செய்வது போன்ற வரையறுக்கப்பட்ட சூழலில் AI முகவரை இயக்குவதாகும். சில அமைப்புகள் பிழையுடன் பதிலளிக்கும்போது மாற்று வழிமுறைகளையும் மீண்டும் முயற்சிக்கும் செயல்முறையையும் உருவாக்குவது, பெரிய அளவிலான அமைப்பு செயலிழப்புகளைத் தடுக்கும் மற்றொரு வழியாகும்.

## மனிதர் பங்கேற்கும் செயல்முறை

நம்பகமான AI முகவர் அமைப்புகளை உருவாக்குவதற்கான மற்றொரு பயனுள்ள வழி, செயல்முறையில் மனிதரைப் பங்கேற்கச் செய்வதாகும். இதன் மூலம், இயக்கத்தின்போது பயனர்கள் முகவர்களுக்குப் பின்னூட்டம் வழங்கக்கூடிய ஒரு செயல்முறை உருவாகிறது. இயங்கும் செயல்முறைக்கு ஒப்புதல் அளிப்பதன் மூலமோ அதை நிறுத்துவதன் மூலமோ, பல முகவர் அமைப்பில் பயனர்களும் முகவர்களாகச் செயல்படுகின்றனர்.

![செயல்முறையில் மனிதர் பங்கேற்பு](../../../translated_images/ta/human-in-the-loop.5f0068a678f62f4f.webp)

இந்தக் கருத்தை எவ்வாறு செயல்படுத்துவது என்பதைக் காட்ட, Microsoft Agent Framework-ஐப் பயன்படுத்திய குறியீட்டுத் துணுக்கு இதோ:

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

நம்பகமான AI முகவர்களை உருவாக்கக் கவனமான வடிவமைப்பு, வலுவான பாதுகாப்பு நடவடிக்கைகள், தொடர்ச்சியான மேம்பாடு ஆகியவை தேவை. கட்டமைக்கப்பட்ட மெட்டா அறிவுறுத்தல் அமைப்புகளைச் செயல்படுத்தி, சாத்தியமான அச்சுறுத்தல்களைப் புரிந்துகொண்டு, அவற்றைக் குறைக்கும் உத்திகளைப் பயன்படுத்துவதன் மூலம், பாதுகாப்பானதும் பயனுள்ளதுமான AI முகவர்களை உருவாக்க முடியும். மேலும், செயல்முறையில் மனிதரைப் பங்கேற்கச் செய்வது, அபாயங்களைக் குறைத்தபடியே AI முகவர்கள் பயனர் தேவைகளுடன் ஒத்திசைந்திருப்பதை உறுதிசெய்கிறது. AI தொடர்ந்து வளர்ந்து வரும் நிலையில், AI சார்ந்த அமைப்புகளில் நம்பிக்கையையும் நம்பகத்தன்மையையும் வளர்க்க, பாதுகாப்பு, தனியுரிமை, நெறிமுறைக் கருத்துகள் ஆகியவற்றில் முனைப்பான அணுகுமுறையைப் பேணுவது முக்கியமாகும்.

## குறியீட்டு எடுத்துக்காட்டுகள்

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): மெட்டா அறிவுறுத்தல் கணினி செய்தி கட்டமைப்பின் படிப்படியான விளக்கம்.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): நம்பகமான முகவர்களுக்கான செயலுக்கு முந்தைய ஒப்புதல் வாயில்கள், அபாய வகைப்படுத்தல் மற்றும் தணிக்கைப் பதிவு.

### நம்பகமான AI முகவர்களை உருவாக்குவது குறித்து மேலும் கேள்விகள் உள்ளனவா?

இணைந்து கொள்ளுங்கள் [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) மற்ற கற்றலாளர்களைச் சந்திக்கவும், அலுவலக நேரங்களில் பங்கேற்கவும், உங்கள் AI முகவர் தொடர்பான கேள்விகளுக்குப் பதில் பெறவும்.

## கூடுதல் வளங்கள்

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry-க்கான பொறுப்பான AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry-இல் மதிப்பீடும் கண்காணிப்புத் திறனும்</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">பாதுகாப்பு கணினி செய்திகள்</a>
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