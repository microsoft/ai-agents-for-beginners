[![నమ్మకమైన AI ఏజెంట్లు](../../../translated_images/te/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ఈ పాఠం వీడియోను చూడటానికి పై చిత్రంపై క్లిక్ చేయండి)_

# నమ్మకమైన AI ఏజెంట్లను నిర్మించడం

## పరిచయం

ఈ పాఠంలో చర్చించేవి:

- సురక్షితమైన, సమర్థవంతమైన AI ఏజెంట్లను ఎలా నిర్మించి అమలు చేయాలి
- AI ఏజెంట్లను అభివృద్ధి చేసేటప్పుడు పరిగణించాల్సిన ముఖ్యమైన భద్రతా అంశాలు.
- AI ఏజెంట్లను అభివృద్ధి చేసేటప్పుడు డేటా మరియు వినియోగదారుల గోప్యతను ఎలా కాపాడాలి.

## నేర్చుకునే లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు ఇవి చేయగలుగుతారు:

- AI ఏజెంట్లను రూపొందించేటప్పుడు ప్రమాదాలను గుర్తించి తగ్గించడం.
- డేటా మరియు యాక్సెస్‌ను సరిగ్గా నిర్వహించేలా భద్రతా చర్యలను అమలు చేయడం.
- డేటా గోప్యతను కాపాడుతూ, నాణ్యమైన వినియోగదారు అనుభవాన్ని అందించే AI ఏజెంట్లను సృష్టించడం.

## భద్రత

ముందుగా సురక్షితమైన ఏజెంటిక్ అప్లికేషన్‌లను నిర్మించడం గురించి చూద్దాం. భద్రత అంటే AI ఏజెంట్ రూపొందించిన విధంగా పనిచేయడం. ఏజెంటిక్ అప్లికేషన్‌లను నిర్మించేవారిగా, భద్రతను గరిష్ఠం చేయడానికి మనకు పద్ధతులు, సాధనాలు ఉన్నాయి:

### సిస్టమ్ మెసేజ్ ఫ్రేమ్‌వర్క్‌ను నిర్మించడం

మీరు ఎప్పుడైనా లార్జ్ లాంగ్వేజ్ మోడల్స్‌ను ఉపయోగించి AI అప్లికేషన్‌ను నిర్మించి ఉంటే (LLMలు), బలమైన సిస్టమ్ ప్రాంప్ట్ లేదా సిస్టమ్ మెసేజ్‌ను రూపొందించడం ఎంత ముఖ్యమో మీకు తెలుసు. LLM వినియోగదారు మరియు డేటాతో ఎలా పరస్పర చర్య చేయాలో ఈ ప్రాంప్ట్‌లు మెటా నియమాలు, సూచనలు, మార్గదర్శకాలను నిర్దేశిస్తాయి.

AI ఏజెంట్ల కోసం సిస్టమ్ ప్రాంప్ట్ మరింత ముఖ్యమైనది, ఎందుకంటే మనం రూపొందించిన పనులను పూర్తి చేయడానికి AI ఏజెంట్లకు అత్యంత నిర్దిష్టమైన సూచనలు అవసరం.

స్కేలబుల్ సిస్టమ్ ప్రాంప్ట్‌లను రూపొందించడానికి, మా అప్లికేషన్‌లో ఒకటి లేదా అంతకంటే ఎక్కువ ఏజెంట్లను నిర్మించే సిస్టమ్ మెసేజ్ ఫ్రేమ్‌వర్క్‌ను ఉపయోగించవచ్చు:

![సిస్టమ్ మెసేజ్ ఫ్రేమ్‌వర్క్‌ను నిర్మించడం](../../../translated_images/te/system-message-framework.3a97368c92d11d68.webp)

#### దశ 1: మెటా సిస్టమ్ మెసేజ్‌ను రూపొందించండి 

మనం సృష్టించే ఏజెంట్ల కోసం సిస్టమ్ ప్రాంప్ట్‌లను రూపొందించడానికి LLM ఈ మెటా ప్రాంప్ట్‌ను ఉపయోగిస్తుంది. అవసరమైతే బహుళ ఏజెంట్లను సమర్థవంతంగా సృష్టించగలిగేలా దీన్ని ఒక టెంప్లేట్‌గా రూపొందిస్తాము.

LLMకు ఇచ్చే మెటా సిస్టమ్ మెసేజ్‌కు ఒక ఉదాహరణ ఇక్కడ ఉంది:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### దశ 2: ప్రాథమిక ప్రాంప్ట్‌ను రూపొందించండి

తదుపరి దశ AI ఏజెంట్‌ను వివరించే ప్రాథమిక ప్రాంప్ట్‌ను రూపొందించడం. ఏజెంట్ పాత్ర, అది పూర్తి చేసే పనులు, అలాగే దానికి ఉన్న ఇతర బాధ్యతలను చేర్చాలి.

ఒక ఉదాహరణ ఇక్కడ ఉంది:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### దశ 3: LLMకు ప్రాథమిక సిస్టమ్ మెసేజ్‌ను అందించండి

ఇప్పుడు మెటా సిస్టమ్ మెసేజ్‌ను సిస్టమ్ మెసేజ్‌గా, మన ప్రాథమిక సిస్టమ్ మెసేజ్‌తో పాటు అందించి ఈ సిస్టమ్ మెసేజ్‌ను మెరుగుపరచవచ్చు.

ఇది మా AI ఏజెంట్లకు మార్గనిర్దేశం చేయడానికి మరింత సమర్థంగా రూపొందించిన సిస్టమ్ మెసేజ్‌ను తయారు చేస్తుంది:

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

ఈ సిస్టమ్ మెసేజ్ ఫ్రేమ్‌వర్క్ వల్ల కలిగే ప్రయోజనం ఏమిటంటే, బహుళ ఏజెంట్ల కోసం సిస్టమ్ మెసేజ్‌లను సులభంగా విస్తృత స్థాయిలో రూపొందించడంతో పాటు, కాలక్రమేణా వాటిని మెరుగుపరచవచ్చు. మీ పూర్తి వినియోగ సందర్భానికి మొదటి ప్రయత్నంలోనే పనిచేసే సిస్టమ్ మెసేజ్ లభించడం చాలా అరుదు. ప్రాథమిక సిస్టమ్ మెసేజ్‌లో చిన్న మార్పులు, మెరుగుదలలు చేసి, దాన్ని సిస్టమ్ ద్వారా అమలు చేయడం వల్ల ఫలితాలను పోల్చి అంచనా వేయవచ్చు.

## ముప్పులను అర్థం చేసుకోవడం

నమ్మకమైన AI ఏజెంట్లను నిర్మించడానికి, మీ AI ఏజెంట్‌కు ఉండే ప్రమాదాలు, ముప్పులను అర్థం చేసుకుని తగ్గించడం ముఖ్యం. AI ఏజెంట్లకు ఎదురయ్యే కొన్ని రకాల ముప్పులను, వాటి కోసం మీరు ఎలా మెరుగ్గా ప్రణాళిక వేసి సిద్ధం కావచ్చో చూద్దాం.

![ముప్పులను అర్థం చేసుకోవడం](../../../translated_images/te/understanding-threats.89edeada8a97fc0f.webp)

### పని మరియు సూచన

**వివరణ:** ప్రాంప్ట్‌ల ద్వారా లేదా ఇన్‌పుట్‌లను తారుమారు చేయడం ద్వారా AI ఏజెంట్ సూచనలు లేదా లక్ష్యాలను మార్చేందుకు దాడి చేసేవారు ప్రయత్నిస్తారు.

**నివారణ**: AI ఏజెంట్ వాటిని ప్రాసెస్ చేయకముందే ప్రమాదకరమైన ప్రాంప్ట్‌లను గుర్తించడానికి ధృవీకరణ తనిఖీలు, ఇన్‌పుట్ ఫిల్టర్‌లను అమలు చేయండి. ఈ దాడులకు సాధారణంగా ఏజెంట్‌తో తరచుగా పరస్పర చర్య అవసరమవుతుంది కాబట్టి, సంభాషణలోని టర్న్‌ల సంఖ్యను పరిమితం చేయడం కూడా ఇటువంటి దాడులను నివారించే మార్గం.

### కీలకమైన సిస్టమ్‌లకు యాక్సెస్

**వివరణ**: AI ఏజెంట్‌కు సున్నితమైన డేటాను నిల్వ చేసే సిస్టమ్‌లు, సేవలకు యాక్సెస్ ఉంటే, ఏజెంట్‌కు మరియు ఈ సేవలకు మధ్య జరిగే సమాచార మార్పిడిని దాడి చేసేవారు రాజీ చేయవచ్చు. ఇవి ప్రత్యక్ష దాడులు కావచ్చు లేదా ఏజెంట్ ద్వారా ఈ సిస్టమ్‌ల గురించి సమాచారాన్ని పొందేందుకు చేసే పరోక్ష ప్రయత్నాలు కావచ్చు.

**నివారణ**: ఇటువంటి దాడులను నివారించడానికి, AI ఏజెంట్లకు అవసరమైనప్పుడు మాత్రమే సిస్టమ్‌లకు యాక్సెస్ ఇవ్వాలి. ఏజెంట్‌కు మరియు సిస్టమ్‌కు మధ్య జరిగే సమాచార మార్పిడి కూడా సురక్షితంగా ఉండాలి. ప్రామాణీకరణ, యాక్సెస్ నియంత్రణను అమలు చేయడం ఈ సమాచారాన్ని రక్షించే మరో మార్గం.

### వనరులు మరియు సేవలపై అధిక భారం

**వివరణ:** పనులను పూర్తి చేయడానికి AI ఏజెంట్లు వివిధ సాధనాలు, సేవలను యాక్సెస్ చేయగలవు. AI ఏజెంట్ ద్వారా అధిక సంఖ్యలో అభ్యర్థనలు పంపి, ఈ సేవలపై దాడి చేసేందుకు దాడి చేసేవారు ఈ సామర్థ్యాన్ని ఉపయోగించవచ్చు. దీని వల్ల సిస్టమ్‌లు విఫలమవ్వవచ్చు లేదా అధిక ఖర్చులు రావచ్చు.

**నివారణ:** AI ఏజెంట్ ఒక సేవకు చేయగల అభ్యర్థనల సంఖ్యను పరిమితం చేసే విధానాలను అమలు చేయండి. సంభాషణ టర్న్‌ల సంఖ్యను, మీ AI ఏజెంట్‌కు పంపే అభ్యర్థనలను పరిమితం చేయడం కూడా ఇటువంటి దాడులను నివారించే మరో మార్గం.

### నాలెడ్జ్ బేస్‌ను విషపూరితం చేయడం

**వివరణ:** ఈ రకమైన దాడి AI ఏజెంట్‌ను నేరుగా లక్ష్యంగా చేసుకోదు; బదులుగా AI ఏజెంట్ ఉపయోగించే నాలెడ్జ్ బేస్, ఇతర సేవలను లక్ష్యంగా చేసుకుంటుంది. పని పూర్తి చేయడానికి AI ఏజెంట్ ఉపయోగించే డేటా లేదా సమాచారాన్ని పాడు చేయడం ఇందులో ఉండవచ్చు. దాని వల్ల వినియోగదారుకు పక్షపాతంతో కూడిన లేదా అనుద్దేశిత ప్రతిస్పందనలు అందవచ్చు.

**నివారణ:** AI ఏజెంట్ తన వర్క్‌ఫ్లోల్లో ఉపయోగించే డేటాను క్రమం తప్పకుండా ధృవీకరించండి. ఈ రకమైన దాడిని నివారించడానికి, ఈ డేటాకు యాక్సెస్ సురక్షితంగా ఉండేలా, విశ్వసనీయ వ్యక్తులు మాత్రమే దాన్ని మార్చేలా చూసుకోండి.

### దశలవారీగా వ్యాపించే లోపాలు

**వివరణ:** పనులను పూర్తి చేయడానికి AI ఏజెంట్లు వివిధ సాధనాలు, సేవలను యాక్సెస్ చేస్తాయి. దాడి చేసేవారి వల్ల కలిగే లోపాలు, AI ఏజెంట్ అనుసంధానమైన ఇతర సిస్టమ్‌ల వైఫల్యాలకు దారితీయవచ్చు. దీంతో దాడి మరింత విస్తృతమై, సమస్యను గుర్తించి పరిష్కరించడం కష్టమవుతుంది.

**నివారణ**: దీన్ని నివారించడానికి ఒక మార్గం AI ఏజెంట్‌ను పరిమిత వాతావరణంలో పనిచేయించడం. ఉదాహరణకు, ప్రత్యక్ష సిస్టమ్ దాడులను నివారించేందుకు పనులను Docker కంటైనర్‌లో అమలు చేయవచ్చు. కొన్ని సిస్టమ్‌లు లోపంతో స్పందించినప్పుడు ఫాల్‌బ్యాక్ విధానాలు, మళ్లీ ప్రయత్నించే లాజిక్‌ను రూపొందించడం కూడా పెద్ద స్థాయి సిస్టమ్ వైఫల్యాలను నివారించే మరో మార్గం.

## ప్రక్రియలో మనిషి భాగస్వామ్యం

నమ్మకమైన AI ఏజెంట్ సిస్టమ్‌లను నిర్మించడానికి మరో ప్రభావవంతమైన మార్గం ప్రక్రియలో మనిషిని భాగస్వామిగా చేర్చడం. ఇది రన్ సమయంలో వినియోగదారులు ఏజెంట్లకు అభిప్రాయాన్ని అందించగలిగే విధానాన్ని రూపొందిస్తుంది. నడుస్తున్న ప్రక్రియకు ఆమోదం తెలపడం లేదా దాన్ని నిలిపివేయడం ద్వారా, వినియోగదారులు బహుళ-ఏజెంట్ సిస్టమ్‌లోని ఏజెంట్లుగా వ్యవహరిస్తారు.

![ప్రక్రియలో మనిషి భాగస్వామ్యం](../../../translated_images/te/human-in-the-loop.5f0068a678f62f4f.webp)

ఈ భావనను ఎలా అమలు చేయాలో చూపించడానికి Microsoft Agent Framework‌ను ఉపయోగించిన కోడ్ స్నిపెట్ ఇక్కడ ఉంది:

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

నమ్మకమైన AI ఏజెంట్లను నిర్మించడానికి జాగ్రత్తతో కూడిన రూపకల్పన, పటిష్ఠమైన భద్రతా చర్యలు, నిరంతర పునరావృత మెరుగుదల అవసరం. క్రమబద్ధమైన మెటా ప్రాంప్టింగ్ సిస్టమ్‌లను అమలు చేయడం, సంభావ్య ముప్పులను అర్థం చేసుకోవడం, నివారణ వ్యూహాలను అనుసరించడం ద్వారా డెవలపర్‌లు సురక్షితమైన, సమర్థవంతమైన AI ఏజెంట్లను సృష్టించగలరు. అదనంగా, ప్రక్రియలో మనిషిని భాగస్వామిగా చేర్చే విధానాన్ని అనుసరించడం వల్ల, ప్రమాదాలను తగ్గిస్తూనే AI ఏజెంట్లు వినియోగదారుల అవసరాలకు అనుగుణంగా ఉంటాయి. AI అభివృద్ధి చెందుతూనే ఉన్నందున, AI ఆధారిత సిస్టమ్‌లపై నమ్మకం, విశ్వసనీయత పెంపొందించడానికి భద్రత, గోప్యత, నైతిక అంశాలపై ముందస్తు దృష్టిని కొనసాగించడం కీలకం.

## కోడ్ నమూనాలు

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): మెటా-ప్రాంప్ట్ సిస్టమ్ మెసేజ్ ఫ్రేమ్‌వర్క్‌కు దశలవారీ ప్రదర్శన.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): నమ్మకమైన ఏజెంట్ల కోసం చర్యకు ముందు ఆమోద గేట్లు, ప్రమాద స్థాయిల వర్గీకరణ, ఆడిట్ లాగింగ్.

### నమ్మకమైన AI ఏజెంట్లను నిర్మించడం గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

ఇతర అభ్యాసకులను కలవడానికి, కార్యాలయ వేళలకు హాజరుకావడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) లో చేరండి.

## అదనపు వనరులు

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry కోసం బాధ్యతాయుత AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundryలో మూల్యాంకనం, పరిశీలన సామర్థ్యం</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">భద్రతా సిస్టమ్ మెసేజ్‌లు</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">ప్రమాద అంచనా టెంప్లేట్</a>

## మునుపటి పాఠం

[ఏజెంటిక్ RAG](../05-agentic-rag/README.md)

## తదుపరి పాఠం

[ప్లానింగ్ డిజైన్ నమూనా](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->