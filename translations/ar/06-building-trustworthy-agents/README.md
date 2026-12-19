[![وكلاء ذكاء اصطناعي جديرون بالثقة](../../../translated_images/ar/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

# بناء وكلاء ذكاء اصطناعي جديرين بالثقة

## مقدمة

سيتناول هذا الدرس ما يلي:

- كيفية بناء وكلاء ذكاء اصطناعي آمنين وفعّالين ونشرهم
- اعتبارات الأمان المهمة عند تطوير وكلاء الذكاء الاصطناعي.
- كيفية الحفاظ على خصوصية البيانات والمستخدمين عند تطوير وكلاء الذكاء الاصطناعي.

## أهداف التعلّم

بعد إكمال هذا الدرس، ستتمكن من:

- تحديد المخاطر عند إنشاء وكلاء الذكاء الاصطناعي والتخفيف منها.
- تنفيذ تدابير أمنية لضمان إدارة البيانات وإمكانية الوصول إليها على النحو المناسب.
- إنشاء وكلاء ذكاء اصطناعي يحافظون على خصوصية البيانات ويوفرون تجربة مستخدم عالية الجودة.

## السلامة

لنلقِ أولاً نظرة على بناء تطبيقات آمنة قائمة على الوكلاء. تعني السلامة أن يعمل وكيل الذكاء الاصطناعي وفق التصميم المحدد له. وبصفتنا مطورين لتطبيقات قائمة على الوكلاء، لدينا أساليب وأدوات لتعزيز السلامة إلى أقصى حد:

### إنشاء إطار عمل لرسالة النظام

إذا سبق لك إنشاء تطبيق ذكاء اصطناعي باستخدام نماذج اللغة الكبيرة (LLMs)، فأنت تعرف أهمية تصميم مطالبة نظام أو رسالة نظام متينة. تحدد هذه المطالبات القواعد الوصفية والتعليمات والإرشادات التي تحكم كيفية تفاعل LLM مع المستخدم والبيانات.

تزداد أهمية مطالبة النظام في وكلاء الذكاء الاصطناعي، إذ يحتاجون إلى تعليمات محددة للغاية لإنجاز المهام التي صممناهم لتنفيذها.

لإنشاء مطالبات نظام قابلة للتوسع، يمكننا استخدام إطار عمل لرسالة النظام لبناء وكيل واحد أو عدة وكلاء في تطبيقنا:

![إنشاء إطار عمل لرسالة النظام](../../../translated_images/ar/system-message-framework.3a97368c92d11d68.webp)

#### الخطوة 1: إنشاء رسالة نظام وصفية 

ستستخدم LLM المطالبة الوصفية لإنشاء مطالبات النظام للوكلاء الذين ننشئهم. نصممها على هيئة قالب حتى نتمكن من إنشاء عدة وكلاء بكفاءة عند الحاجة.

فيما يلي مثال على رسالة نظام وصفية يمكننا تقديمها إلى LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### الخطوة 2: إنشاء مطالبة أساسية

تتمثل الخطوة التالية في إنشاء مطالبة أساسية تصف وكيل الذكاء الاصطناعي. ينبغي أن تتضمن دور الوكيل والمهام التي سينفذها وأي مسؤوليات أخرى تقع على عاتقه.

فيما يلي مثال:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### الخطوة 3: تقديم رسالة النظام الأساسية إلى LLM

يمكننا الآن تحسين رسالة النظام هذه من خلال تقديم رسالة النظام الوصفية بوصفها رسالة النظام، إلى جانب رسالة النظام الأساسية.

سينتج عن ذلك رسالة نظام مصممة بصورة أفضل لتوجيه وكلاء الذكاء الاصطناعي لدينا:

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

#### الخطوة 4: التكرار والتحسين

تكمن فائدة إطار عمل رسالة النظام هذا في تسهيل توسيع نطاق إنشاء رسائل النظام لوكلاء متعددين، إضافةً إلى تحسين رسائل النظام بمرور الوقت. ومن النادر أن تعمل رسالة النظام على النحو المطلوب من المحاولة الأولى لتلبية حالة الاستخدام كاملةً. إن إمكانية إجراء تعديلات وتحسينات صغيرة على رسالة النظام الأساسية ثم تمريرها عبر النظام تتيح لك مقارنة النتائج وتقييمها.

## فهم التهديدات

لبناء وكلاء ذكاء اصطناعي جديرين بالثقة، من المهم فهم المخاطر والتهديدات التي تواجه وكيلك والتخفيف منها. لنستعرض بعض التهديدات المختلفة التي تواجه وكلاء الذكاء الاصطناعي، وكيف يمكنك التخطيط لها والاستعداد لمواجهتها على نحو أفضل.

![فهم التهديدات](../../../translated_images/ar/understanding-threats.89edeada8a97fc0f.webp)

### المهمة والتعليمات

**الوصف:** يحاول المهاجمون تغيير تعليمات وكيل الذكاء الاصطناعي أو أهدافه من خلال التلقين أو التلاعب بالمدخلات.

**التخفيف**: نفّذ عمليات التحقق من الصحة ومرشحات الإدخال لاكتشاف المطالبات التي قد تكون خطرة قبل أن يعالجها وكيل الذكاء الاصطناعي. وبما أن هذه الهجمات تتطلب عادةً تفاعلاً متكرراً مع الوكيل، فإن الحد من عدد الأدوار في المحادثة يُعد طريقة أخرى لمنع هذه الأنواع من الهجمات.

### الوصول إلى الأنظمة الحيوية

**الوصف**: إذا كان لوكيل الذكاء الاصطناعي إمكانية الوصول إلى أنظمة وخدمات تخزن بيانات حساسة، فقد يتمكن المهاجمون من اختراق الاتصال بين الوكيل وهذه الخدمات. وقد تكون هذه هجمات مباشرة أو محاولات غير مباشرة للحصول على معلومات عن هذه الأنظمة عبر الوكيل.

**التخفيف**: ينبغي منح وكلاء الذكاء الاصطناعي إمكانية الوصول إلى الأنظمة عند الحاجة فقط لمنع هذه الأنواع من الهجمات. كما ينبغي تأمين الاتصال بين الوكيل والنظام. ويُعد تطبيق المصادقة والتحكم في الوصول طريقة أخرى لحماية هذه المعلومات.

### إغراق الموارد والخدمات

**الوصف:** يمكن لوكلاء الذكاء الاصطناعي الوصول إلى أدوات وخدمات مختلفة لإنجاز المهام. وقد يستغل المهاجمون هذه الإمكانية لمهاجمة تلك الخدمات بإرسال عدد كبير من الطلبات عبر وكيل الذكاء الاصطناعي، ما قد يؤدي إلى تعطل الأنظمة أو ارتفاع التكاليف.

**التخفيف:** طبّق سياسات تحد من عدد الطلبات التي يمكن لوكيل الذكاء الاصطناعي إرسالها إلى إحدى الخدمات. كما أن الحد من عدد أدوار المحادثة والطلبات الموجهة إلى وكيل الذكاء الاصطناعي طريقة أخرى لمنع هذه الأنواع من الهجمات.

### تسميم قاعدة المعرفة

**الوصف:** لا يستهدف هذا النوع من الهجمات وكيل الذكاء الاصطناعي مباشرةً، بل يستهدف قاعدة المعرفة والخدمات الأخرى التي سيستخدمها الوكيل. وقد يشمل ذلك إفساد البيانات أو المعلومات التي سيستخدمها وكيل الذكاء الاصطناعي لإنجاز مهمة ما، ما يؤدي إلى تقديم إجابات متحيزة أو غير مقصودة للمستخدم.

**التخفيف:** تحقق بانتظام من البيانات التي سيستخدمها وكيل الذكاء الاصطناعي في مهام سير العمل. واحرص على تأمين الوصول إلى هذه البيانات، وعلى ألا يغيّرها إلا أشخاص موثوق بهم، لتجنب هذا النوع من الهجمات.

### الأخطاء المتتالية

**الوصف:** يصل وكلاء الذكاء الاصطناعي إلى أدوات وخدمات متنوعة لإنجاز المهام. وقد تؤدي الأخطاء التي يتسبب بها المهاجمون إلى تعطل أنظمة أخرى متصلة بوكيل الذكاء الاصطناعي، ما يؤدي إلى اتساع نطاق الهجوم وصعوبة استكشاف الأخطاء وإصلاحها.

**التخفيف**: إحدى طرق تجنب ذلك هي تشغيل وكيل الذكاء الاصطناعي ضمن بيئة محدودة، مثل تنفيذ المهام في حاوية Docker، لمنع الهجمات المباشرة على النظام. كما أن إنشاء آليات احتياطية ومنطق لإعادة المحاولة عند استجابة أنظمة معينة بخطأ طريقة أخرى لمنع تعطل الأنظمة على نطاق أوسع.

## الإنسان ضمن الحلقة

من الطرق الفعالة الأخرى لبناء أنظمة وكلاء ذكاء اصطناعي جديرة بالثقة استخدام نهج الإنسان ضمن الحلقة. ينشئ هذا النهج مسار عمل يمكن للمستخدمين من خلاله تقديم ملاحظاتهم إلى الوكلاء أثناء التشغيل. ويؤدي المستخدمون دور الوكلاء فعلياً ضمن نظام متعدد الوكلاء، إذ يمكنهم الموافقة على العملية قيد التشغيل أو إنهاؤها.

![الإنسان ضمن الحلقة](../../../translated_images/ar/human-in-the-loop.5f0068a678f62f4f.webp)

فيما يلي مقتطف برمجي يستخدم Microsoft Agent Framework لتوضيح كيفية تطبيق هذا المفهوم:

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

## الخلاصة

يتطلب بناء وكلاء ذكاء اصطناعي جديرين بالثقة تصميماً مدروساً وتدابير أمنية متينة وتكراراً مستمراً. ومن خلال تطبيق أنظمة منظمة للتلقين الوصفي، وفهم التهديدات المحتملة، واتباع استراتيجيات التخفيف، يستطيع المطورون إنشاء وكلاء ذكاء اصطناعي آمنين وفعّالين. كما أن اتباع نهج الإنسان ضمن الحلقة يضمن توافق وكلاء الذكاء الاصطناعي مع احتياجات المستخدمين مع الحد من المخاطر. ومع استمرار تطور الذكاء الاصطناعي، سيكون تبني نهج استباقي تجاه الأمان والخصوصية والاعتبارات الأخلاقية أساسياً لتعزيز الثقة والموثوقية في الأنظمة المدعومة بالذكاء الاصطناعي.

## نماذج التعليمات البرمجية

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): شرح توضيحي خطوة بخطوة لإطار عمل رسالة النظام القائم على المطالبة الوصفية.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): بوابات الموافقة قبل التنفيذ، وتصنيف مستويات المخاطر، وتسجيل عمليات التدقيق لبناء وكلاء جديرين بالثقة.

### هل لديك مزيد من الأسئلة حول بناء وكلاء ذكاء اصطناعي جديرين بالثقة؟

انضم إلى [مجتمع Microsoft Foundry على Discord](https://discord.com/invite/ATgtXmAS5D) للتواصل مع متعلمين آخرين، وحضور الساعات المكتبية، والحصول على إجابات عن أسئلتك حول وكلاء الذكاء الاصطناعي.

## موارد إضافية

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">الذكاء الاصطناعي المسؤول في Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">التقييم وقابلية المراقبة في Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">رسائل النظام الخاصة بالسلامة</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">قالب تقييم المخاطر</a>

## الدرس السابق

[RAG الوكيلي](../05-agentic-rag/README.md)

## الدرس التالي

[نمط تصميم التخطيط](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->