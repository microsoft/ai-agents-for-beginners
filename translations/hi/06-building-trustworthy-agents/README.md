[![विश्वसनीय AI एजेंट](../../../translated_images/hi/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

# विश्वसनीय AI एजेंट बनाना

## परिचय

इस पाठ में शामिल होंगे:

- सुरक्षित और प्रभावी AI एजेंट कैसे बनाएँ और उन्हें डिप्लॉय कैसे करें
- AI एजेंट विकसित करते समय सुरक्षा से जुड़े महत्वपूर्ण विचार।
- AI एजेंट विकसित करते समय डेटा और उपयोगकर्ता की गोपनीयता कैसे बनाए रखें।

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप जानेंगे कि कैसे:

- AI एजेंट बनाते समय जोखिमों की पहचान करें और उन्हें कम करें।
- डेटा और पहुँच का उचित प्रबंधन सुनिश्चित करने के लिए सुरक्षा उपाय लागू करें।
- ऐसे AI एजेंट बनाएँ जो डेटा की गोपनीयता बनाए रखें और उपयोगकर्ता को बेहतर अनुभव दें।

## सुरक्षा

आइए, सबसे पहले सुरक्षित एजेंटिक एप्लिकेशन बनाने पर नज़र डालें। सुरक्षा का अर्थ है कि AI एजेंट उसी तरह काम करे जैसा उसे डिज़ाइन किया गया है। एजेंटिक एप्लिकेशन बनाने वाले के रूप में, सुरक्षा को अधिकतम करने के लिए हमारे पास तरीके और टूल हैं:

### सिस्टम संदेश फ़्रेमवर्क बनाना

यदि आपने कभी लार्ज लैंग्वेज मॉडल का उपयोग करके AI एप्लिकेशन बनाया है (LLMs), तो आप एक सशक्त सिस्टम प्रॉम्प्ट या सिस्टम संदेश डिज़ाइन करने का महत्व जानते होंगे। ये प्रॉम्प्ट उन मेटा नियमों, निर्देशों और दिशानिर्देशों को निर्धारित करते हैं जिनके अनुसार LLM उपयोगकर्ता और डेटा के साथ इंटरैक्ट करेगा।

AI एजेंट के लिए सिस्टम प्रॉम्प्ट और भी महत्वपूर्ण होता है, क्योंकि हमारे द्वारा डिज़ाइन किए गए कार्यों को पूरा करने के लिए AI एजेंट को बहुत विशिष्ट निर्देशों की आवश्यकता होती है।

स्केलेबल सिस्टम प्रॉम्प्ट बनाने के लिए, हम अपने एप्लिकेशन में एक या अधिक एजेंट बनाने हेतु सिस्टम संदेश फ़्रेमवर्क का उपयोग कर सकते हैं:

![सिस्टम संदेश फ़्रेमवर्क बनाना](../../../translated_images/hi/system-message-framework.3a97368c92d11d68.webp)

#### चरण 1: मेटा सिस्टम संदेश बनाएँ 

मेटा प्रॉम्प्ट का उपयोग LLM से हमारे द्वारा बनाए जाने वाले एजेंटों के लिए सिस्टम प्रॉम्प्ट जनरेट करवाने हेतु किया जाएगा। हम इसे टेम्पलेट के रूप में डिज़ाइन करते हैं, ताकि ज़रूरत पड़ने पर कई एजेंट कुशलतापूर्वक बना सकें।

यहाँ मेटा सिस्टम संदेश का एक उदाहरण है, जो हम LLM को देंगे:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### चरण 2: एक मूल प्रॉम्प्ट बनाएँ

अगला चरण AI एजेंट का वर्णन करने के लिए एक मूल प्रॉम्प्ट बनाना है। इसमें एजेंट की भूमिका, उसके द्वारा पूरे किए जाने वाले कार्य और उसकी अन्य ज़िम्मेदारियाँ शामिल होनी चाहिए।

यहाँ एक उदाहरण है:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### चरण 3: LLM को मूल सिस्टम संदेश दें

अब हम मेटा सिस्टम संदेश को सिस्टम संदेश के रूप में और अपने मूल सिस्टम संदेश को देकर इस सिस्टम संदेश को बेहतर बना सकते हैं।

इससे ऐसा सिस्टम संदेश तैयार होगा जिसे हमारे AI एजेंटों का मार्गदर्शन करने के लिए बेहतर ढंग से डिज़ाइन किया गया है:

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

#### चरण 4: दोहराएँ और सुधारें

इस सिस्टम संदेश फ़्रेमवर्क का लाभ यह है कि इससे कई एजेंटों के लिए सिस्टम संदेश बनाना आसान हो जाता है और आप समय के साथ अपने सिस्टम संदेशों को बेहतर बना सकते हैं। ऐसा कम ही होता है कि कोई सिस्टम संदेश आपके पूरे उपयोग-मामले के लिए पहली बार में ही काम करे। मूल सिस्टम संदेश में छोटे-छोटे बदलाव और सुधार करके तथा उसे सिस्टम में चलाकर परिणामों की तुलना और मूल्यांकन किया जा सकता है।

## खतरों को समझना

विश्वसनीय AI एजेंट बनाने के लिए, अपने AI एजेंट के जोखिमों और खतरों को समझना और कम करना महत्वपूर्ण है। आइए, AI एजेंटों के कुछ अलग-अलग खतरों पर नज़र डालें और देखें कि आप उनके लिए बेहतर योजना और तैयारी कैसे कर सकते हैं।

![खतरों को समझना](../../../translated_images/hi/understanding-threats.89edeada8a97fc0f.webp)

### कार्य और निर्देश

**विवरण:** हमलावर प्रॉम्प्टिंग या इनपुट में हेरफेर करके AI एजेंट के निर्देशों या लक्ष्यों को बदलने की कोशिश करते हैं।

**जोखिम कम करने के उपाय**: AI एजेंट द्वारा संसाधित किए जाने से पहले संभावित रूप से खतरनाक प्रॉम्प्ट का पता लगाने के लिए सत्यापन जाँच और इनपुट फ़िल्टर लागू करें। चूँकि इन हमलों के लिए आमतौर पर एजेंट के साथ बार-बार संवाद करना पड़ता है, इसलिए बातचीत में टर्न की संख्या सीमित करना भी इस प्रकार के हमलों को रोकने का एक तरीका है।

### महत्वपूर्ण सिस्टम तक पहुँच

**विवरण**: यदि किसी AI एजेंट को संवेदनशील डेटा संग्रहित करने वाले सिस्टम और सेवाओं तक पहुँच है, तो हमलावर एजेंट और इन सेवाओं के बीच संचार को बाधित कर सकते हैं। ये सीधे हमले हो सकते हैं या एजेंट के माध्यम से इन सिस्टमों के बारे में जानकारी हासिल करने के अप्रत्यक्ष प्रयास।

**जोखिम कम करने के उपाय**: इस प्रकार के हमलों को रोकने के लिए AI एजेंटों को केवल आवश्यकता के आधार पर सिस्टम तक पहुँच मिलनी चाहिए। एजेंट और सिस्टम के बीच संचार भी सुरक्षित होना चाहिए। प्रमाणीकरण और पहुँच नियंत्रण लागू करना इस जानकारी की सुरक्षा का एक और तरीका है।

### संसाधनों और सेवाओं पर अत्यधिक भार

**विवरण:** AI एजेंट कार्य पूरे करने के लिए विभिन्न टूल और सेवाओं तक पहुँच सकते हैं। हमलावर AI एजेंट के माध्यम से बहुत बड़ी संख्या में अनुरोध भेजकर इन सेवाओं पर हमला कर सकते हैं, जिससे सिस्टम विफल हो सकते हैं या लागत बहुत बढ़ सकती है।

**जोखिम कम करने के उपाय:** AI एजेंट द्वारा किसी सेवा को किए जा सकने वाले अनुरोधों की संख्या सीमित करने के लिए नीतियाँ लागू करें। बातचीत के टर्न और आपके AI एजेंट को किए जाने वाले अनुरोधों की संख्या सीमित करना भी इस प्रकार के हमलों को रोकने का एक तरीका है।

### नॉलेज बेस को दूषित करना

**विवरण:** इस प्रकार का हमला सीधे AI एजेंट को निशाना नहीं बनाता, बल्कि नॉलेज बेस और उन अन्य सेवाओं को निशाना बनाता है जिनका उपयोग AI एजेंट करेगा। इसमें उस डेटा या जानकारी को दूषित करना शामिल हो सकता है जिसका उपयोग AI एजेंट किसी कार्य को पूरा करने के लिए करेगा। इससे उपयोगकर्ता को पक्षपाती या अनपेक्षित जवाब मिल सकते हैं।

**जोखिम कम करने के उपाय:** अपने वर्कफ़्लो में AI एजेंट द्वारा उपयोग किए जाने वाले डेटा का नियमित रूप से सत्यापन करें। सुनिश्चित करें कि इस डेटा तक पहुँच सुरक्षित हो और इसे केवल विश्वसनीय लोग ही बदलें, ताकि इस प्रकार के हमले से बचा जा सके।

### क्रमिक रूप से फैलने वाली त्रुटियाँ

**विवरण:** AI एजेंट कार्य पूरे करने के लिए विभिन्न टूल और सेवाओं तक पहुँचते हैं। हमलावरों के कारण होने वाली त्रुटियाँ उन अन्य सिस्टमों को विफल कर सकती हैं जिनसे AI एजेंट जुड़ा है। इससे हमला अधिक व्यापक हो सकता है और समस्या का निवारण करना कठिन हो सकता है।

**जोखिम कम करने के उपाय**: इससे बचने का एक तरीका AI एजेंट को सीमित परिवेश में चलाना है, जैसे Docker कंटेनर में कार्य करवाना, ताकि सिस्टम पर सीधे हमले रोके जा सकें। जब कुछ सिस्टम त्रुटि के साथ जवाब दें, तो वैकल्पिक व्यवस्थाएँ और पुनः प्रयास करने का लॉजिक बनाना भी बड़ी सिस्टम विफलताओं को रोकने का एक तरीका है।

## मानव को प्रक्रिया में शामिल करना

विश्वसनीय AI एजेंट सिस्टम बनाने का एक और प्रभावी तरीका प्रक्रिया में मानव को शामिल करना है। इससे ऐसा प्रवाह बनता है जिसमें उपयोगकर्ता रन के दौरान एजेंटों को प्रतिक्रिया दे सकते हैं। उपयोगकर्ता मूलतः बहु-एजेंट सिस्टम में एजेंटों की तरह काम करते हैं और चल रही प्रक्रिया को मंज़ूरी देकर या समाप्त करके योगदान देते हैं।

![प्रक्रिया में मानव की भागीदारी](../../../translated_images/hi/human-in-the-loop.5f0068a678f62f4f.webp)

इस अवधारणा को लागू करने का तरीका दिखाने के लिए Microsoft Agent Framework का उपयोग करके बनाया गया कोड स्निपेट यहाँ है:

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

विश्वसनीय AI एजेंट बनाने के लिए सावधानीपूर्वक डिज़ाइन, सशक्त सुरक्षा उपायों और लगातार सुधार की आवश्यकता होती है। सुव्यवस्थित मेटा-प्रॉम्प्टिंग सिस्टम लागू करके, संभावित खतरों को समझकर और जोखिम कम करने की रणनीतियाँ अपनाकर, डेवलपर ऐसे AI एजेंट बना सकते हैं जो सुरक्षित और प्रभावी हों। इसके अतिरिक्त, प्रक्रिया में मानव को शामिल करने से यह सुनिश्चित होता है कि जोखिम कम करते हुए AI एजेंट उपयोगकर्ताओं की ज़रूरतों के अनुरूप बने रहें। AI के निरंतर विकास के साथ, AI-संचालित सिस्टमों में विश्वास और विश्वसनीयता बढ़ाने के लिए सुरक्षा, गोपनीयता और नैतिक विचारों पर सक्रिय रूप से ध्यान देना महत्वपूर्ण होगा।

## कोड के उदाहरण

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): मेटा-प्रॉम्प्ट सिस्टम-संदेश फ़्रेमवर्क का चरण-दर-चरण प्रदर्शन।
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): विश्वसनीय एजेंटों के लिए कार्रवाई-पूर्व मंज़ूरी चरण, जोखिम-स्तरीकरण और ऑडिट लॉगिंग।

### विश्वसनीय AI एजेंट बनाने के बारे में और सवाल हैं?

शामिल हों [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य शिक्षार्थियों से मिलने, कार्यालय समय में भाग लेने और अपने AI एजेंटों से जुड़े सवालों के जवाब पाने के लिए।

## अतिरिक्त संसाधन

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry के लिए ज़िम्मेदार AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry में मूल्यांकन और अवलोकनीयता</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">सुरक्षा सिस्टम संदेश</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">जोखिम आकलन टेम्पलेट</a>

## पिछला पाठ

[एजेंटिक RAG](../05-agentic-rag/README.md)

## अगला पाठ

[योजना डिज़ाइन पैटर्न](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->