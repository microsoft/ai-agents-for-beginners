[![విశ్వసనీయ AI ఏజెంట్లు](../../../translated_images/te/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ఈ పాఠం యొక్క వీడియోను చూడటానికి పై చిత్రంపై క్లిక్ చేయండి)_

# విశ్వసనీయ AI ఏజెంట్లను నిర్మించడం

## పరిచయం

ఈ పాఠంలో చర్చించేవి:

- సురక్షితమైన, సమర్థవంతమైన AI ఏజెంట్లను ఎలా నిర్మించాలి, అమలు చేయాలి
- AI ఏజెంట్లను అభివృద్ధి చేసేటప్పుడు ముఖ్యమైన భద్రతా అంశాలు.
- AI ఏజెంట్లను అభివృద్ధి చేసేటప్పుడు డేటా, వినియోగదారు గోప్యతను ఎలా కాపాడాలి.

## అభ్యాస లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయడం తెలుసుకుంటారు:

- AI ఏజెంట్లను రూపొందించేటప్పుడు ప్రమాదాలను గుర్తించి, తగ్గించడం.
- డేటా, యాక్సెస్ సక్రమంగా నిర్వహించబడేలా భద్రతా చర్యలను అమలు చేయడం.
- డేటా గోప్యతను కాపాడుతూ, నాణ్యమైన వినియోగదారు అనుభవాన్ని అందించే AI ఏజెంట్లను సృష్టించడం.

## భద్రత

సురక్షితమైన ఏజెంటిక్ అప్లికేషన్‌లను నిర్మించడం గురించి మొదట చూద్దాం. AI ఏజెంట్ రూపొందించిన విధంగా పనిచేయడమే భద్రత. ఏజెంటిక్ అప్లికేషన్‌లను నిర్మించేవారిగా, భద్రతను గరిష్ఠం చేయడానికి మనకు పద్ధతులు, సాధనాలు ఉన్నాయి:

### సిస్టమ్ సందేశ ఫ్రేమ్‌వర్క్‌ను నిర్మించడం

మీరు ఎప్పుడైనా పెద్ద భాషా నమూనాలను (LLMలు) ఉపయోగించి AI అప్లికేషన్‌ను నిర్మించినట్లయితే, పటిష్ఠమైన సిస్టమ్ ప్రాంప్ట్ లేదా సిస్టమ్ సందేశాన్ని రూపొందించడం ఎంత ముఖ్యమో మీకు తెలుసు. LLM వినియోగదారుతో, డేటాతో ఎలా పరస్పర చర్య చేస్తుందో తెలిపే మెటా నియమాలు, సూచనలు, మార్గదర్శకాలను ఈ ప్రాంప్ట్‌లు నిర్దేశిస్తాయి.

AI ఏజెంట్లకు, సిస్టమ్ ప్రాంప్ట్ మరింత ముఖ్యమైనది; ఎందుకంటే మనం రూపొందించిన పనులను పూర్తి చేయడానికి AI ఏజెంట్లకు అత్యంత నిర్దిష్టమైన సూచనలు అవసరం.

విస్తరించగల సిస్టమ్ ప్రాంప్ట్‌లను రూపొందించడానికి, మన అప్లికేషన్‌లో ఒకటి లేదా అంతకంటే ఎక్కువ ఏజెంట్లను నిర్మించడానికి సిస్టమ్ సందేశ ఫ్రేమ్‌వర్క్‌ను ఉపయోగించవచ్చు:

![సిస్టమ్ సందేశ ఫ్రేమ్‌వర్క్‌ను నిర్మించడం](../../../translated_images/te/system-message-framework.3a97368c92d11d68.webp)

#### దశ 1: మెటా సిస్టమ్ సందేశాన్ని సృష్టించండి 

మనం సృష్టించే ఏజెంట్ల కోసం సిస్టమ్ ప్రాంప్ట్‌లను రూపొందించడానికి LLM ఈ మెటా ప్రాంప్ట్‌ను ఉపయోగిస్తుంది. అవసరమైతే అనేక ఏజెంట్లను సమర్థవంతంగా సృష్టించగలిగేలా, దీన్ని ఒక టెంప్లేట్‌గా రూపొందిస్తాము.

LLMకు మనం ఇచ్చే మెటా సిస్టమ్ సందేశానికి ఉదాహరణ ఇక్కడ ఉంది:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### దశ 2: ప్రాథమిక ప్రాంప్ట్‌ను సృష్టించండి

AI ఏజెంట్‌ను వివరించే ప్రాథమిక ప్రాంప్ట్‌ను సృష్టించడం తదుపరి దశ. ఏజెంట్ పాత్ర, అది పూర్తి చేసే పనులు, అలాగే దాని ఇతర బాధ్యతలను మీరు చేర్చాలి.

ఒక ఉదాహరణ ఇక్కడ ఉంది:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### దశ 3: LLMకు ప్రాథమిక సిస్టమ్ సందేశాన్ని అందించండి

ఇప్పుడు మెటా సిస్టమ్ సందేశాన్ని సిస్టమ్ సందేశంగా, అలాగే మన ప్రాథమిక సిస్టమ్ సందేశాన్ని అందించడం ద్వారా ఈ సిస్టమ్ సందేశాన్ని మెరుగుపరచవచ్చు.

ఇది మన AI ఏజెంట్లకు మార్గనిర్దేశం చేసేందుకు మరింత మెరుగ్గా రూపొందించిన సిస్టమ్ సందేశాన్ని రూపొందిస్తుంది:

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

#### దశ 4: పునరావృతం చేసి మెరుగుపరచండి

ఈ సిస్టమ్ సందేశ ఫ్రేమ్‌వర్క్ వల్ల అనేక ఏజెంట్ల కోసం సిస్టమ్ సందేశాలను మరింత సులభంగా విస్తరించి సృష్టించవచ్చు, అలాగే కాలక్రమేణా మీ సిస్టమ్ సందేశాలను మెరుగుపరచవచ్చు. మీ పూర్తి అవసరానికి మొదటిసారే సరిపోయే సిస్టమ్ సందేశం లభించడం చాలా అరుదు. ప్రాథమిక సిస్టమ్ సందేశంలో చిన్న మార్పులు, మెరుగుదలలు చేసి, దాన్ని సిస్టమ్‌లో నడపడం ద్వారా ఫలితాలను పోల్చి, అంచనా వేయవచ్చు.

## ముప్పులను అర్థం చేసుకోవడం

విశ్వసనీయ AI ఏజెంట్లను నిర్మించడానికి, మీ AI ఏజెంట్‌కు ఉన్న ప్రమాదాలు, ముప్పులను అర్థం చేసుకుని తగ్గించడం ముఖ్యం. AI ఏజెంట్లకు ఎదురయ్యే వివిధ ముప్పుల్లో కొన్నింటిని, వాటి కోసం మీరు ఎలా మెరుగ్గా ప్రణాళిక వేసి సిద్ధపడవచ్చో చూద్దాం.

![ముప్పులను అర్థం చేసుకోవడం](../../../translated_images/te/understanding-threats.89edeada8a97fc0f.webp)

### పని, సూచన

**వివరణ:** దాడి చేసేవారు ప్రాంప్ట్‌ల ద్వారా లేదా ఇన్‌పుట్‌లను తారుమారు చేయడం ద్వారా AI ఏజెంట్ సూచనలను లేదా లక్ష్యాలను మార్చడానికి ప్రయత్నిస్తారు.

**తగ్గించే చర్య**: AI ఏజెంట్ వాటిని ప్రాసెస్ చేయడానికి ముందే ప్రమాదకరమైన ప్రాంప్ట్‌లను గుర్తించేందుకు ధ్రువీకరణ తనిఖీలు, ఇన్‌పుట్ ఫిల్టర్‌లను అమలు చేయండి. ఈ దాడులకు సాధారణంగా ఏజెంట్‌తో తరచుగా పరస్పర చర్య అవసరమవుతుంది కాబట్టి, సంభాషణలోని టర్న్‌ల సంఖ్యను పరిమితం చేయడం కూడా ఈ తరహా దాడులను నిరోధించే మార్గం.

### కీలక వ్యవస్థలకు యాక్సెస్

**వివరణ**: AI ఏజెంట్‌కు సున్నితమైన డేటాను నిల్వ చేసే వ్యవస్థలు, సేవలకు యాక్సెస్ ఉంటే, ఏజెంట్‌కు, ఈ సేవలకు మధ్య జరిగే కమ్యూనికేషన్‌ను దాడి చేసేవారు భంగపరచవచ్చు. ఇవి నేరుగా చేసే దాడులు కావచ్చు లేదా ఏజెంట్ ద్వారా ఈ వ్యవస్థల గురించి సమాచారాన్ని పొందేందుకు చేసే పరోక్ష ప్రయత్నాలు కావచ్చు.

**తగ్గించే చర్య**: ఈ తరహా దాడులను నిరోధించడానికి, అవసరమైనప్పుడు మాత్రమే AI ఏజెంట్లకు వ్యవస్థల యాక్సెస్ ఉండాలి. ఏజెంట్‌కు, వ్యవస్థకు మధ్య కమ్యూనికేషన్ కూడా సురక్షితంగా ఉండాలి. ప్రామాణీకరణ, యాక్సెస్ నియంత్రణను అమలు చేయడం ఈ సమాచారాన్ని రక్షించే మరో మార్గం.

### వనరులు, సేవలపై అధిక భారం

**వివరణ:** పనులను పూర్తి చేయడానికి AI ఏజెంట్లు వివిధ సాధనాలు, సేవలను యాక్సెస్ చేయగలవు. AI ఏజెంట్ ద్వారా అధిక సంఖ్యలో అభ్యర్థనలు పంపి, వ్యవస్థ వైఫల్యాలకు లేదా అధిక ఖర్చులకు దారితీసేలా ఈ సేవలపై దాడి చేయడానికి దాడి చేసేవారు ఈ సామర్థ్యాన్ని ఉపయోగించవచ్చు.

**తగ్గించే చర్య:** AI ఏజెంట్ ఒక సేవకు చేయగల అభ్యర్థనల సంఖ్యను పరిమితం చేసే విధానాలను అమలు చేయండి. సంభాషణ టర్న్‌ల సంఖ్యను, మీ AI ఏజెంట్‌కు చేసే అభ్యర్థనలను పరిమితం చేయడం కూడా ఈ తరహా దాడులను నిరోధించే మరో మార్గం.

### నాలెడ్జ్ బేస్‌కు విషప్రయోగం

**వివరణ:** ఈ తరహా దాడి AI ఏజెంట్‌ను నేరుగా లక్ష్యంగా చేసుకోదు; బదులుగా నాలెడ్జ్ బేస్‌ను, AI ఏజెంట్ ఉపయోగించే ఇతర సేవలను లక్ష్యంగా చేసుకుంటుంది. AI ఏజెంట్ ఒక పనిని పూర్తి చేయడానికి ఉపయోగించే డేటా లేదా సమాచారాన్ని పాడు చేయడం ఇందులో భాగం కావచ్చు. దీనివల్ల వినియోగదారుకు పక్షపాతంతో కూడిన లేదా అనుకోని ప్రతిస్పందనలు రావచ్చు.

**తగ్గించే చర్య:** AI ఏజెంట్ తన వర్క్‌ఫ్లోలలో ఉపయోగించే డేటాను క్రమం తప్పకుండా ధ్రువీకరించండి. ఈ తరహా దాడిని నివారించడానికి, ఈ డేటాకు యాక్సెస్ సురక్షితంగా ఉండేలా, విశ్వసనీయ వ్యక్తులు మాత్రమే దాన్ని మార్చేలా చూసుకోండి.

### వరుస లోపాలు

**వివరణ:** పనులను పూర్తి చేయడానికి AI ఏజెంట్లు వివిధ సాధనాలు, సేవలను యాక్సెస్ చేస్తాయి. దాడి చేసేవారి వల్ల ఏర్పడే లోపాలు, AI ఏజెంట్ అనుసంధానమైన ఇతర వ్యవస్థలు విఫలమయ్యేలా చేసి, దాడిని మరింత విస్తృతం చేయవచ్చు, పరిష్కరించడం కష్టతరం చేయవచ్చు.

**తగ్గించే చర్య**: దీన్ని నివారించడానికి ఒక మార్గం, AI ఏజెంట్‌ను పరిమిత వాతావరణంలో పనిచేయించడం; ఉదాహరణకు, నేరుగా సిస్టమ్‌పై దాడులు జరగకుండా Docker కంటైనర్‌లో పనులు చేయించడం. కొన్ని వ్యవస్థలు లోపంతో స్పందించినప్పుడు ప్రత్యామ్నాయ విధానాలు, మళ్లీ ప్రయత్నించే లాజిక్‌ను రూపొందించడం పెద్ద వ్యవస్థల వైఫల్యాలను నివారించే మరో మార్గం.

## మానవ ప్రమేయం

విశ్వసనీయ AI ఏజెంట్ వ్యవస్థలను నిర్మించడానికి మరొక సమర్థవంతమైన మార్గం, మానవ ప్రమేయాన్ని ఉపయోగించడం. ఇది రన్ అవుతున్నప్పుడు వినియోగదారులు ఏజెంట్లకు అభిప్రాయాన్ని అందించగలిగే ఒక ప్రవాహాన్ని సృష్టిస్తుంది. అనేక ఏజెంట్ల వ్యవస్థలో వినియోగదారులు వాస్తవానికి ఏజెంట్లుగా వ్యవహరిస్తారు; నడుస్తున్న ప్రక్రియకు ఆమోదం తెలపడం లేదా దాన్ని ముగించడం ద్వారా తమ అభిప్రాయాన్ని తెలియజేస్తారు.

![మానవ ప్రమేయం](../../../translated_images/te/human-in-the-loop.5f0068a678f62f4f.webp)

ఈ భావనను ఎలా అమలు చేస్తారో చూపించడానికి Microsoft Agent Framework ఉపయోగించిన కోడ్ భాగం ఇక్కడ ఉంది:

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

## ముగింపు

విశ్వసనీయ AI ఏజెంట్లను నిర్మించడానికి జాగ్రత్తగా రూపొందించడం, పటిష్ఠమైన భద్రతా చర్యలు, నిరంతర పునరావృత మెరుగుదల అవసరం. క్రమబద్ధమైన మెటా ప్రాంప్టింగ్ వ్యవస్థలను అమలు చేయడం, సంభావ్య ముప్పులను అర్థం చేసుకోవడం, వాటిని తగ్గించే వ్యూహాలను అనుసరించడం ద్వారా, డెవలపర్లు సురక్షితమైన, సమర్థవంతమైన AI ఏజెంట్లను సృష్టించగలరు. అదనంగా, మానవ ప్రమేయ విధానాన్ని చేర్చడం వల్ల ప్రమాదాలను తగ్గిస్తూనే AI ఏజెంట్లు వినియోగదారుల అవసరాలకు అనుగుణంగా ఉంటాయి. AI అభివృద్ధి చెందుతున్న కొద్దీ, భద్రత, గోప్యత, నైతిక అంశాలపై ముందస్తు దృక్పథాన్ని కొనసాగించడం, AI ఆధారిత వ్యవస్థలపై విశ్వాసం, విశ్వసనీయతను పెంపొందించడంలో కీలకమవుతుంది.

## కోడ్ నమూనాలు

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): మెటా-ప్రాంప్ట్ సిస్టమ్-సందేశ ఫ్రేమ్‌వర్క్‌కు దశలవారీ ప్రదర్శన.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): విశ్వసనీయ ఏజెంట్ల కోసం చర్యకు ముందు ఆమోద గేట్లు, ప్రమాద స్థాయీకరణ, ఆడిట్ లాగింగ్.

### విశ్వసనీయ AI ఏజెంట్ల నిర్మాణం గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

ఇతర అభ్యాసకులను కలవడానికి, ఆఫీస్ అవర్స్‌లో పాల్గొనడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)లో చేరండి.

## అదనపు వనరులు

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry కోసం బాధ్యతాయుత AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundryలో మూల్యాంకనం, పరిశీలన సామర్థ్యం</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">భద్రతా సిస్టమ్ సందేశాలు</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">ప్రమాద అంచనా టెంప్లేట్</a>

## మునుపటి పాఠం

[ఏజెంటిక్ RAG](../05-agentic-rag/README.md)

## తదుపరి పాఠం

[ప్రణాళిక రూపకల్పన నమూనా](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->