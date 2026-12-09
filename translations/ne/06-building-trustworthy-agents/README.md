[![विश्वसनीय एआई एजेन्टहरू](../../../translated_images/ne/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(यो पाठको भिडियो हेर्न माथिको छविमा क्लिक गर्नुहोस्)_

# विश्वसनीय एआई एजेन्टहरू निर्माण

## परिचय

यस पाठमा यी विषयहरू समेटिनेछन्:

- सुरक्षित र प्रभावकारी एआई एजेन्टहरू कसरी निर्माण र डिप्लोय गर्ने
- एआई एजेन्टहरू विकास गर्दा ध्यान दिनुपर्ने महत्त्वपूर्ण सुरक्षा पक्षहरू।
- एआई एजेन्टहरू विकास गर्दा डेटा र प्रयोगकर्ताको गोपनीयता कसरी कायम राख्ने।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईंले यी कुरा गर्न जान्नुहुनेछ:

- एआई एजेन्टहरू सिर्जना गर्दा जोखिमहरू पहिचान गर्ने र न्यूनीकरण गर्ने।
- डेटा र पहुँच उचित रूपमा व्यवस्थापन भएको सुनिश्चित गर्न सुरक्षा उपायहरू कार्यान्वयन गर्ने।
- डेटा गोपनीयता कायम राख्ने र गुणस्तरीय प्रयोगकर्ता अनुभव प्रदान गर्ने एआई एजेन्टहरू सिर्जना गर्ने।

## सुरक्षा

पहिले सुरक्षित एजेन्टिक अनुप्रयोगहरू निर्माण गर्ने बारे हेरौँ। सुरक्षाको अर्थ एआई एजेन्टले डिजाइनअनुसार काम गर्नु हो। एजेन्टिक अनुप्रयोगका निर्माताका रूपमा, सुरक्षालाई अधिकतम बनाउन हामीसँग विधि र उपकरणहरू छन्:

### प्रणाली सन्देश फ्रेमवर्क निर्माण

यदि तपाईंले Large Language Models (LLMs) प्रयोग गरेर एआई अनुप्रयोग निर्माण गर्नुभएको छ भने, बलियो प्रणाली प्रम्प्ट वा प्रणाली सन्देश डिजाइन गर्नुको महत्त्व तपाईंलाई थाहा छ। यी प्रम्प्टहरूले LLM ले प्रयोगकर्ता र डेटासँग कसरी अन्तरक्रिया गर्नेछ भन्ने मेटा नियम, निर्देशन र दिशानिर्देशहरू स्थापित गर्छन्।

एआई एजेन्टहरूका लागि प्रणाली प्रम्प्ट अझ महत्त्वपूर्ण हुन्छ, किनकि हामीले तिनका लागि डिजाइन गरेका कार्यहरू पूरा गर्न एआई एजेन्टहरूलाई अत्यन्त विशिष्ट निर्देशनहरू आवश्यक पर्छन्।

विस्तार गर्न मिल्ने प्रणाली प्रम्प्टहरू सिर्जना गर्न, हामी आफ्नो अनुप्रयोगमा एक वा बढी एजेन्टहरू निर्माण गर्न प्रणाली सन्देश फ्रेमवर्क प्रयोग गर्न सक्छौँ:

![प्रणाली सन्देश फ्रेमवर्क निर्माण](../../../translated_images/ne/system-message-framework.3a97368c92d11d68.webp)

#### चरण १: मेटा प्रणाली सन्देश सिर्जना गर्नुहोस् 

हामीले सिर्जना गर्ने एजेन्टहरूका लागि प्रणाली प्रम्प्टहरू बनाउन LLM ले मेटा प्रम्प्ट प्रयोग गर्नेछ। आवश्यक परेमा धेरै एजेन्टहरू कुशलतापूर्वक सिर्जना गर्न सकियोस् भनेर हामी यसलाई टेम्प्लेटका रूपमा डिजाइन गर्छौँ।

LLM लाई दिने मेटा प्रणाली सन्देशको एउटा उदाहरण यहाँ छ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### चरण २: आधारभूत प्रम्प्ट सिर्जना गर्नुहोस्

अर्को चरण एआई एजेन्टको वर्णन गर्ने आधारभूत प्रम्प्ट सिर्जना गर्नु हो। तपाईंले एजेन्टको भूमिका, एजेन्टले पूरा गर्ने कार्यहरू र एजेन्टका अन्य जिम्मेवारीहरू समावेश गर्नुपर्छ।

यहाँ एउटा उदाहरण छ:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### चरण ३: LLM लाई आधारभूत प्रणाली सन्देश दिनुहोस्

अब मेटा प्रणाली सन्देशलाई प्रणाली सन्देशका रूपमा र हाम्रो आधारभूत प्रणाली सन्देश प्रदान गरेर हामी यो प्रणाली सन्देशलाई अझ राम्रो बनाउन सक्छौँ।

यसले हाम्रा एआई एजेन्टहरूलाई मार्गदर्शन गर्न अझ राम्रोसँग डिजाइन गरिएको प्रणाली सन्देश तयार गर्नेछ:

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

#### चरण ४: दोहोर्‍याएर सुधार गर्नुहोस्

यो प्रणाली सन्देश फ्रेमवर्कको फाइदा भनेको धेरै एजेन्टहरूका लागि प्रणाली सन्देशहरू सजिलै विस्तार गरेर सिर्जना गर्न सक्नु र समयसँगै आफ्ना प्रणाली सन्देशहरू सुधार गर्न सक्नु हो। तपाईंको पूर्ण प्रयोग अवस्थाका लागि पहिलो प्रयासमै काम गर्ने प्रणाली सन्देश पाउनु विरलै हुन्छ। आधारभूत प्रणाली सन्देशमा साना परिवर्तन र सुधारहरू गरेर र त्यसलाई प्रणालीमार्फत चलाएर नतिजाहरू तुलना तथा मूल्याङ्कन गर्न सकिन्छ।

## जोखिमहरू बुझ्ने

विश्वसनीय एआई एजेन्टहरू निर्माण गर्न, आफ्नो एआई एजेन्टका जोखिम र खतराहरू बुझ्नु र तिनलाई न्यूनीकरण गर्नु महत्त्वपूर्ण छ। एआई एजेन्टहरूले सामना गर्ने केही विभिन्न खतरा र तिनका लागि अझ राम्रो योजना तथा तयारी कसरी गर्ने भन्ने हेरौँ।

![जोखिमहरू बुझ्ने](../../../translated_images/ne/understanding-threats.89edeada8a97fc0f.webp)

### कार्य र निर्देशन

**विवरण:** आक्रमणकारीहरूले प्रम्प्टमार्फत वा इनपुटमा हेरफेर गरेर एआई एजेन्टका निर्देशन वा लक्ष्यहरू परिवर्तन गर्ने प्रयास गर्छन्।

**न्यूनीकरण**: एआई एजेन्टले प्रशोधन गर्नुअघि सम्भावित रूपमा खतरनाक प्रम्प्टहरू पत्ता लगाउन प्रमाणीकरण जाँच र इनपुट फिल्टरहरू चलाउनुहोस्। यी आक्रमणहरूका लागि सामान्यतः एजेन्टसँग बारम्बार अन्तरक्रिया गर्नुपर्ने भएकाले, कुराकानीमा हुने चरणहरूको सङ्ख्या सीमित गर्नु पनि यस्ता आक्रमणहरू रोक्ने अर्को उपाय हो।

### महत्त्वपूर्ण प्रणालीहरूमा पहुँच

**विवरण**: यदि एआई एजेन्टसँग संवेदनशील डेटा भण्डारण गर्ने प्रणाली र सेवाहरूमा पहुँच छ भने, आक्रमणकारीहरूले एजेन्ट र यी सेवाहरूबीचको सञ्चारमा हस्तक्षेप गर्न सक्छन्। यी प्रत्यक्ष आक्रमण वा एजेन्टमार्फत यी प्रणालीहरूबारे जानकारी प्राप्त गर्ने अप्रत्यक्ष प्रयास हुन सक्छन्।

**न्यूनीकरण**: यस्ता आक्रमणहरू रोक्न एआई एजेन्टहरूलाई आवश्यकता परेको अवस्थामा मात्र प्रणालीहरूमा पहुँच दिनुपर्छ। एजेन्ट र प्रणालीबीचको सञ्चार पनि सुरक्षित हुनुपर्छ। प्रमाणीकरण र पहुँच नियन्त्रण कार्यान्वयन गर्नु यो जानकारी सुरक्षित राख्ने अर्को उपाय हो।

### स्रोत र सेवामा अत्यधिक भार

**विवरण:** एआई एजेन्टहरूले कार्यहरू पूरा गर्न विभिन्न उपकरण र सेवाहरूमा पहुँच गर्न सक्छन्। आक्रमणकारीहरूले एआई एजेन्टमार्फत ठूलो सङ्ख्यामा अनुरोध पठाएर यी सेवाहरूमा आक्रमण गर्न यो क्षमता प्रयोग गर्न सक्छन्, जसले प्रणालीमा खराबी वा उच्च लागत निम्त्याउन सक्छ।

**न्यूनीकरण:** एआई एजेन्टले कुनै सेवामा गर्न सक्ने अनुरोधको सङ्ख्या सीमित गर्ने नीतिहरू लागू गर्नुहोस्। कुराकानीका चरणहरू र आफ्नो एआई एजेन्टलाई पठाइने अनुरोधको सङ्ख्या सीमित गर्नु पनि यस्ता आक्रमणहरू रोक्ने अर्को उपाय हो।

### नलेज बेसमा विषाक्तता

**विवरण:** यस प्रकारको आक्रमणले एआई एजेन्टलाई सीधै लक्षित गर्दैन, बरु एआई एजेन्टले प्रयोग गर्ने नलेज बेस र अन्य सेवाहरूलाई लक्षित गर्छ। यसमा एआई एजेन्टले कार्य पूरा गर्न प्रयोग गर्ने डेटा वा जानकारी बिगार्ने काम समावेश हुन सक्छ, जसले प्रयोगकर्तालाई पक्षपाती वा अनपेक्षित जवाफ दिन सक्छ।

**न्यूनीकरण:** एआई एजेन्टले आफ्नो कार्यप्रवाहमा प्रयोग गर्ने डेटाको नियमित प्रमाणीकरण गर्नुहोस्। यस प्रकारको आक्रमणबाट बच्न यो डेटामा पहुँच सुरक्षित छ र यसलाई विश्वसनीय व्यक्तिहरूले मात्र परिवर्तन गर्छन् भन्ने सुनिश्चित गर्नुहोस्।

### क्रमिक रूपमा फैलिने त्रुटिहरू

**विवरण:** एआई एजेन्टहरूले कार्यहरू पूरा गर्न विभिन्न उपकरण र सेवाहरूमा पहुँच गर्छन्। आक्रमणकारीहरूका कारण भएका त्रुटिहरूले एआई एजेन्ट जडित अन्य प्रणालीहरूमा खराबी निम्त्याउन सक्छन्, जसले आक्रमणलाई थप व्यापक र समस्या समाधान गर्न कठिन बनाउँछ।

**न्यूनीकरण**: यसबाट बच्ने एउटा तरिका एआई एजेन्टलाई सीमित वातावरणमा चलाउनु हो, उदाहरणका लागि प्रत्यक्ष प्रणाली आक्रमण रोक्न Docker कन्टेनरमा कार्यहरू सञ्चालन गराउनु। केही प्रणालीले त्रुटि फर्काउँदा वैकल्पिक संयन्त्र र पुनःप्रयास गर्ने तर्क सिर्जना गर्नु पनि प्रणालीमा ठूलो खराबी रोक्ने अर्को उपाय हो।

## मानवको सहभागिता

विश्वसनीय एआई एजेन्ट प्रणालीहरू निर्माण गर्ने अर्को प्रभावकारी तरिका मानवलाई प्रक्रियामा सहभागी गराउनु हो। यसले यस्तो प्रवाह सिर्जना गर्छ जहाँ प्रयोगकर्ताहरूले प्रक्रिया चलिरहँदा एजेन्टहरूलाई प्रतिक्रिया दिन सक्छन्। प्रयोगकर्ताहरूले मूलतः बहु-एजेन्ट प्रणालीमा एजेन्टको भूमिका निर्वाह गर्छन् र चलिरहेको प्रक्रियालाई स्वीकृति दिन वा समाप्त गर्न सक्छन्।

![प्रक्रियामा मानवको सहभागिता](../../../translated_images/ne/human-in-the-loop.5f0068a678f62f4f.webp)

यो अवधारणा कसरी कार्यान्वयन गरिन्छ भनेर देखाउन Microsoft Agent Framework प्रयोग गरिएको कोडको एउटा अंश यहाँ छ:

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

## निष्कर्ष

विश्वसनीय एआई एजेन्टहरू निर्माण गर्न सावधानीपूर्वक डिजाइन, बलियो सुरक्षा उपाय र निरन्तर सुधार आवश्यक पर्छ। संरचित मेटा प्रम्प्टिङ प्रणालीहरू कार्यान्वयन गरेर, सम्भावित खतराहरू बुझेर र न्यूनीकरण रणनीतिहरू अपनाएर, विकासकर्ताहरूले सुरक्षित र प्रभावकारी दुवै किसिमका एआई एजेन्टहरू सिर्जना गर्न सक्छन्। साथै, प्रक्रियामा मानवलाई सहभागी गराउँदा जोखिमहरू न्यूनीकरण गर्दै एआई एजेन्टहरू प्रयोगकर्ताका आवश्यकतासँग मेल खाइरहन्छन् भन्ने सुनिश्चित हुन्छ। एआई निरन्तर विकसित हुँदै जाँदा, एआईमा आधारित प्रणालीहरूप्रति विश्वास र विश्वसनीयता बढाउन सुरक्षा, गोपनीयता र नैतिक पक्षहरूमा सक्रिय दृष्टिकोण कायम राख्नु महत्त्वपूर्ण हुनेछ।

## कोड नमुनाहरू

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): मेटा-प्रम्प्ट प्रणाली-सन्देश फ्रेमवर्कको चरण-दर-चरण प्रदर्शन।
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): विश्वसनीय एजेन्टहरूका लागि कार्यपूर्व स्वीकृति द्वार, जोखिम वर्गीकरण र अडिट लगिङ।

### विश्वसनीय एआई एजेन्टहरू निर्माण गर्नेबारे थप प्रश्नहरू छन्?

अन्य सिक्ने व्यक्तिहरूसँग भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र आफ्ना एआई एजेन्टसम्बन्धी प्रश्नहरूको जवाफ पाउन [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मा सामेल हुनुहोस्।

## थप स्रोतहरू

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry का लागि जिम्मेवार एआई</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry मा मूल्याङ्कन र अवलोकनयोग्यता</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">सुरक्षा प्रणाली सन्देशहरू</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">जोखिम मूल्याङ्कन टेम्प्लेट</a>

## अघिल्लो पाठ

[एजेन्टिक RAG](../05-agentic-rag/README.md)

## अर्को पाठ

[योजना डिजाइन ढाँचा](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->