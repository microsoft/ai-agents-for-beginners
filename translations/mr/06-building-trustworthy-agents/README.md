[![विश्वासार्ह AI एजंट्स](../../../translated_images/mr/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

# विश्वासार्ह AI एजंट्स तयार करणे

## परिचय

या धड्यात पुढील गोष्टींचा समावेश असेल:

- सुरक्षित आणि प्रभावी AI एजंट्स कसे तयार आणि तैनात करायचे
- AI एजंट्स विकसित करताना महत्त्वाच्या सुरक्षा बाबी.
- AI एजंट्स विकसित करताना डेटा आणि वापरकर्त्यांची गोपनीयता कशी राखायची.

## शिकण्याची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्हाला पुढील गोष्टी कशा करायच्या हे समजेल:

- AI एजंट्स तयार करताना जोखीम ओळखणे आणि कमी करणे.
- डेटा आणि प्रवेश योग्य प्रकारे व्यवस्थापित केले जातील याची खात्री करण्यासाठी सुरक्षा उपाय लागू करणे.
- डेटा गोपनीयता राखणारे आणि दर्जेदार वापरकर्ता अनुभव देणारे AI एजंट्स तयार करणे.

## सुरक्षितता

प्रथम सुरक्षित एजंटिक अनुप्रयोग तयार करण्याकडे पाहू. सुरक्षितता म्हणजे AI एजंटची कामगिरी त्याच्या रचनेनुसार असणे. एजंटिक अनुप्रयोग तयार करणारे म्हणून, सुरक्षितता कमाल करण्यासाठी आपल्याकडे पद्धती आणि साधने आहेत:

### सिस्टम संदेशाची चौकट तयार करणे

तुम्ही कधी Large Language Models (LLMs) वापरून AI अनुप्रयोग तयार केला असेल, तर सशक्त सिस्टम प्रॉम्प्ट किंवा सिस्टम संदेश तयार करण्याचे महत्त्व तुम्हाला माहीत असेल. हे प्रॉम्प्ट LLM वापरकर्त्याशी आणि डेटाशी कसा संवाद साधेल यासाठी मेटा नियम, सूचना आणि मार्गदर्शक तत्त्वे निश्चित करतात.

AI एजंट्ससाठी सिस्टम प्रॉम्प्ट आणखी महत्त्वाचा असतो, कारण आम्ही त्यांच्यासाठी तयार केलेली कामे पूर्ण करण्यासाठी AI एजंट्सना अत्यंत विशिष्ट सूचना आवश्यक असतात.

मोठ्या प्रमाणावर वापरता येतील असे सिस्टम प्रॉम्प्ट तयार करण्यासाठी, आपल्या अनुप्रयोगात एक किंवा अधिक एजंट्स तयार करण्यासाठी आपण सिस्टम संदेशाची चौकट वापरू शकतो:

![सिस्टम संदेशाची चौकट तयार करणे](../../../translated_images/mr/system-message-framework.3a97368c92d11d68.webp)

#### पायरी 1: मेटा सिस्टम संदेश तयार करा 

आपण तयार केलेल्या एजंट्ससाठी सिस्टम प्रॉम्प्ट निर्माण करण्यासाठी LLM मेटा प्रॉम्प्टचा वापर करेल. गरज पडल्यास आपण कार्यक्षमतेने अनेक एजंट्स तयार करू शकू, यासाठी आपण तो टेम्पलेट म्हणून तयार करतो.

LLM ला आपण देऊ अशा मेटा सिस्टम संदेशाचे उदाहरण येथे दिले आहे:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### पायरी 2: मूलभूत प्रॉम्प्ट तयार करा

पुढील पायरी म्हणजे AI एजंटचे वर्णन करणारा मूलभूत प्रॉम्प्ट तयार करणे. त्यात एजंटची भूमिका, एजंट पूर्ण करेल अशी कामे आणि एजंटच्या इतर जबाबदाऱ्यांचा समावेश असावा.

उदाहरण येथे दिले आहे:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### पायरी 3: LLM ला मूलभूत सिस्टम संदेश द्या

आता मेटा सिस्टम संदेश सिस्टम संदेश म्हणून आणि आपला मूलभूत सिस्टम संदेश देऊन आपण हा सिस्टम संदेश अधिक उपयुक्त बनवू शकतो.

यामुळे आपल्या AI एजंट्सना मार्गदर्शन करण्यासाठी अधिक चांगल्या प्रकारे तयार केलेला सिस्टम संदेश मिळेल:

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

#### पायरी 4: पुनरावृत्ती करा आणि सुधारणा करा

या सिस्टम संदेशाच्या चौकटीचा फायदा असा की अनेक एजंट्ससाठी सिस्टम संदेश तयार करणे अधिक सहजपणे विस्तारता येते आणि कालांतराने तुमचे सिस्टम संदेश सुधारणेही शक्य होते. तुमच्या संपूर्ण वापराच्या परिस्थितीसाठी पहिल्याच प्रयत्नात योग्य ठरणारा सिस्टम संदेश मिळणे दुर्मीळ आहे. मूलभूत सिस्टम संदेशात छोटे बदल आणि सुधारणा करून आणि तो सिस्टममधून चालवून परिणामांची तुलना व मूल्यमापन केल्याने तुम्हाला मदत होईल.

## धोक्यांची समज

विश्वासार्ह AI एजंट्स तयार करण्यासाठी, तुमच्या AI एजंटला असलेले धोके आणि जोखीम समजून घेणे व त्या कमी करणे महत्त्वाचे आहे. AI एजंट्सना असलेल्या विविध धोक्यांपैकी काही आणि त्यांच्यासाठी अधिक चांगले नियोजन व तयारी कशी करता येईल ते पाहू.

![धोक्यांची समज](../../../translated_images/mr/understanding-threats.89edeada8a97fc0f.webp)

### कार्य आणि सूचना

**वर्णन:** हल्लेखोर प्रॉम्प्टद्वारे किंवा इनपुटमध्ये फेरफार करून AI एजंटच्या सूचना किंवा उद्दिष्टे बदलण्याचा प्रयत्न करतात.

**प्रतिबंध**: AI एजंटकडून प्रक्रिया होण्यापूर्वी संभाव्य धोकादायक प्रॉम्प्ट ओळखण्यासाठी पडताळणी तपासण्या आणि इनपुट फिल्टर वापरा. या हल्ल्यांसाठी सामान्यतः एजंटशी वारंवार संवाद साधावा लागतो; त्यामुळे संभाषणातील फेऱ्यांची संख्या मर्यादित करणे हा अशा प्रकारचे हल्ले रोखण्याचा आणखी एक मार्ग आहे.

### महत्त्वाच्या सिस्टम्सचा प्रवेश

**वर्णन**: एखाद्या AI एजंटला संवेदनशील डेटा साठवणाऱ्या सिस्टम्स आणि सेवांचा प्रवेश असल्यास, हल्लेखोर एजंट आणि या सेवांमधील संवादात बाधा आणू शकतात. हे थेट हल्ले असू शकतात किंवा एजंटद्वारे या सिस्टम्सविषयी माहिती मिळवण्याचे अप्रत्यक्ष प्रयत्न असू शकतात.

**प्रतिबंध**: अशा प्रकारचे हल्ले रोखण्यासाठी AI एजंट्सना केवळ आवश्यक असलेल्या सिस्टम्सचाच प्रवेश द्यावा. एजंट आणि सिस्टममधील संवादही सुरक्षित असावा. प्रमाणीकरण आणि प्रवेश नियंत्रण लागू करणे हा या माहितीचे संरक्षण करण्याचा आणखी एक मार्ग आहे.

### संसाधने आणि सेवांवर अतिभार

**वर्णन:** AI एजंट्स कार्ये पूर्ण करण्यासाठी विविध साधने आणि सेवांचा प्रवेश मिळवू शकतात. हल्लेखोर AI एजंटमार्फत मोठ्या प्रमाणात विनंत्या पाठवून या सेवांवर हल्ला करण्याची ही क्षमता वापरू शकतात, ज्यामुळे सिस्टममध्ये बिघाड होऊ शकतो किंवा मोठा खर्च येऊ शकतो.

**प्रतिबंध:** AI एजंट एखाद्या सेवेला करू शकणाऱ्या विनंत्यांची संख्या मर्यादित करण्यासाठी धोरणे लागू करा. संभाषणातील फेऱ्यांची आणि तुमच्या AI एजंटला पाठवल्या जाणाऱ्या विनंत्यांची संख्या मर्यादित करणे हा अशा प्रकारचे हल्ले रोखण्याचा आणखी एक मार्ग आहे.

### नॉलेज बेसमध्ये विषारी बदल

**वर्णन:** या प्रकारचा हल्ला थेट AI एजंटला लक्ष्य करत नाही, तर AI एजंट वापरणार असलेल्या नॉलेज बेस आणि इतर सेवांना लक्ष्य करतो. यात AI एजंट कार्य पूर्ण करण्यासाठी वापरत असलेल्या डेटामध्ये किंवा माहितीमध्ये फेरफार केला जाऊ शकतो, ज्यामुळे वापरकर्त्याला पक्षपाती किंवा अनपेक्षित प्रतिसाद मिळू शकतात.

**प्रतिबंध:** AI एजंट त्याच्या वर्कफ्लोमध्ये वापरत असलेल्या डेटाची नियमित पडताळणी करा. अशा प्रकारचा हल्ला टाळण्यासाठी या डेटाचा प्रवेश सुरक्षित असल्याची आणि त्यात केवळ विश्वासार्ह व्यक्तीच बदल करत असल्याची खात्री करा.

### एकामागोमाग होणाऱ्या त्रुटी

**वर्णन:** AI एजंट्स कार्ये पूर्ण करण्यासाठी विविध साधने आणि सेवांचा प्रवेश घेतात. हल्लेखोरांमुळे उद्भवलेल्या त्रुटी AI एजंटशी जोडलेल्या इतर सिस्टम्समध्ये बिघाड घडवू शकतात, ज्यामुळे हल्ला अधिक व्यापक होतो आणि त्यातील त्रुटी शोधणे कठीण होते.

**प्रतिबंध**: हे टाळण्याचा एक मार्ग म्हणजे AI एजंटला मर्यादित वातावरणात कार्यरत ठेवणे; उदाहरणार्थ, थेट सिस्टम हल्ले रोखण्यासाठी Docker कंटेनरमध्ये कार्ये करणे. काही सिस्टम्स त्रुटीसह प्रतिसाद देतात तेव्हा पर्यायी यंत्रणा आणि पुन्हा प्रयत्न करण्याची कार्यपद्धती तयार करणे हा मोठे सिस्टम बिघाड रोखण्याचा आणखी एक मार्ग आहे.

## प्रक्रियेत मानवी सहभाग

विश्वासार्ह AI एजंट सिस्टम्स तयार करण्याचा आणखी एक प्रभावी मार्ग म्हणजे प्रक्रियेत मानवी सहभाग ठेवणे. यामुळे असा प्रवाह तयार होतो, ज्यात वापरकर्ते प्रक्रिया सुरू असताना एजंट्सना अभिप्राय देऊ शकतात. बहु-एजंट सिस्टममध्ये वापरकर्ते मूलतः एजंट म्हणून काम करतात आणि सुरू असलेल्या प्रक्रियेला मंजुरी देतात किंवा ती थांबवतात.

![प्रक्रियेत मानवी सहभाग](../../../translated_images/mr/human-in-the-loop.5f0068a678f62f4f.webp)

ही संकल्पना कशी अंमलात आणली आहे हे दाखवणारा Microsoft Agent Framework वापरून लिहिलेला कोडचा भाग येथे दिला आहे:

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

विश्वासार्ह AI एजंट्स तयार करण्यासाठी काळजीपूर्वक रचना, सशक्त सुरक्षा उपाय आणि सातत्याने सुधारणा करणे आवश्यक आहे. संरचित मेटा प्रॉम्प्टिंग सिस्टम्स लागू करून, संभाव्य धोके समजून घेऊन आणि जोखीम कमी करण्याच्या रणनीती वापरून, विकासक सुरक्षित आणि प्रभावी असे AI एजंट्स तयार करू शकतात. तसेच, प्रक्रियेत मानवी सहभागाचा दृष्टिकोन समाविष्ट केल्याने जोखीम कमी करताना AI एजंट्स वापरकर्त्यांच्या गरजांशी सुसंगत राहतात याची खात्री होते. AI विकसित होत असताना, AI-आधारित सिस्टम्सवरील विश्वास आणि विश्वासार्हता वाढवण्यासाठी सुरक्षा, गोपनीयता आणि नैतिक बाबींबाबत सक्रिय भूमिका राखणे महत्त्वाचे ठरेल.

## कोड नमुने

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): मेटा-प्रॉम्प्ट सिस्टम-संदेश चौकटीचे टप्प्याटप्प्याने प्रात्यक्षिक.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): विश्वासार्ह एजंट्ससाठी कृतीपूर्व मंजुरीचे टप्पे, जोखीम स्तरांचे वर्गीकरण आणि ऑडिट लॉगिंग.

### विश्वासार्ह AI एजंट्स तयार करण्याबद्दल आणखी प्रश्न आहेत?

इतर शिकणाऱ्यांशी भेटण्यासाठी, कार्यालयीन वेळांच्या सत्रांना उपस्थित राहण्यासाठी आणि AI एजंट्सविषयीच्या तुमच्या प्रश्नांची उत्तरे मिळवण्यासाठी [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मध्ये सामील व्हा.

## अतिरिक्त संसाधने

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry साठी जबाबदार AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry मधील मूल्यमापन आणि निरीक्षणक्षमता</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">सुरक्षा सिस्टम संदेश</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">जोखीम मूल्यांकन टेम्पलेट</a>

## मागील धडा

[Agentic RAG](../05-agentic-rag/README.md)

## पुढील धडा

[नियोजन डिझाइन पॅटर्न](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->