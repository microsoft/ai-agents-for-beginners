[![قابلِ اعتماد AI ایجنٹس](../../../translated_images/ur/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

# قابلِ اعتماد AI ایجنٹس بنانا

## تعارف

اس سبق میں یہ موضوعات شامل ہوں گے:

- محفوظ اور مؤثر AI ایجنٹس بنانا اور تعینات کرنا
- AI ایجنٹس تیار کرتے وقت سکیورٹی کے اہم پہلو
- AI ایجنٹس تیار کرتے وقت ڈیٹا اور صارف کی رازداری برقرار رکھنا

## سیکھنے کے اہداف

یہ سبق مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- AI ایجنٹس بناتے وقت خطرات کی نشاندہی کرنا اور انہیں کم کرنا۔
- یہ یقینی بنانے کے لیے سکیورٹی اقدامات نافذ کرنا کہ ڈیٹا اور رسائی کا مناسب انتظام ہو۔
- ایسے AI ایجنٹس بنانا جو ڈیٹا کی رازداری برقرار رکھیں اور صارف کو معیاری تجربہ فراہم کریں۔

## حفاظت

آئیے پہلے محفوظ ایجنٹ پر مبنی ایپلیکیشنز بنانے پر نظر ڈالتے ہیں۔ حفاظت کا مطلب ہے کہ AI ایجنٹ توقع کے مطابق کام کرے۔ ایجنٹ پر مبنی ایپلیکیشنز بنانے والوں کے طور پر، حفاظت کو زیادہ سے زیادہ کرنے کے لیے ہمارے پاس طریقے اور ٹولز موجود ہیں:

### سسٹم پیغام کا فریم ورک بنانا

اگر آپ نے کبھی بڑے زبان کے ماڈلز (LLMs)، استعمال کرکے AI ایپلیکیشن بنائی ہے، تو آپ جانتے ہوں گے کہ ایک مضبوط سسٹم پرامپٹ یا سسٹم پیغام تیار کرنا کتنا اہم ہے۔ یہ پرامپٹس ان بنیادی قواعد، ہدایات اور رہنما اصولوں کا تعین کرتے ہیں جن کے مطابق LLM صارف اور ڈیٹا کے ساتھ تعامل کرے گا۔

AI ایجنٹس کے لیے سسٹم پرامپٹ اور بھی زیادہ اہم ہے، کیونکہ AI ایجنٹس کو ہمارے بنائے ہوئے کام مکمل کرنے کے لیے نہایت مخصوص ہدایات درکار ہوتی ہیں۔

قابلِ توسیع سسٹم پرامپٹس بنانے کے لیے، ہم اپنی ایپلیکیشن میں ایک یا زیادہ ایجنٹس تیار کرنے کے لیے سسٹم پیغام کا فریم ورک استعمال کر سکتے ہیں:

![سسٹم پیغام کا فریم ورک بنانا](../../../translated_images/ur/system-message-framework.3a97368c92d11d68.webp)

#### مرحلہ 1: میٹا سسٹم پیغام بنائیں 

میٹا پرامپٹ ایک LLM کے ذریعے ان ایجنٹس کے سسٹم پرامپٹس تیار کرنے کے لیے استعمال ہوگا جنہیں ہم بنائیں گے۔ ہم اسے ایک سانچے کے طور پر تیار کرتے ہیں تاکہ ضرورت پڑنے پر متعدد ایجنٹس مؤثر طریقے سے بنا سکیں۔

یہ میٹا سسٹم پیغام کی ایک مثال ہے جو ہم LLM کو دیں گے:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### مرحلہ 2: بنیادی پرامپٹ بنائیں

اگلا مرحلہ AI ایجنٹ کی وضاحت کے لیے ایک بنیادی پرامپٹ بنانا ہے۔ اس میں ایجنٹ کا کردار، وہ کام جو ایجنٹ مکمل کرے گا، اور ایجنٹ کی دیگر ذمہ داریاں شامل ہونی چاہئیں۔

یہ ایک مثال ہے:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### مرحلہ 3: LLM کو بنیادی سسٹم پیغام دیں

اب ہم میٹا سسٹم پیغام کو سسٹم پیغام کے طور پر اور اپنے بنیادی سسٹم پیغام کو فراہم کرکے اس سسٹم پیغام کو بہتر بنا سکتے ہیں۔

اس سے ایسا سسٹم پیغام تیار ہوگا جو ہمارے AI ایجنٹس کی رہنمائی کے لیے بہتر انداز میں بنایا گیا ہو:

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

#### مرحلہ 4: بار بار جانچیں اور بہتر بنائیں

اس سسٹم پیغام کے فریم ورک کا فائدہ یہ ہے کہ متعدد ایجنٹس کے لیے سسٹم پیغامات بنانا آسانی سے بڑھایا جا سکتا ہے، اور وقت کے ساتھ اپنے سسٹم پیغامات کو بہتر بھی بنایا جا سکتا ہے۔ شاذونادر ہی ایسا ہوتا ہے کہ کوئی سسٹم پیغام آپ کے پورے استعمال کے معاملے کے لیے پہلی ہی کوشش میں درست کام کرے۔ بنیادی سسٹم پیغام میں چھوٹی تبدیلیاں اور بہتریاں کرکے اور اسے سسٹم کے ذریعے چلا کر نتائج کا موازنہ اور جائزہ لیا جا سکتا ہے۔

## خطرات کو سمجھنا

قابلِ اعتماد AI ایجنٹس بنانے کے لیے، اپنے AI ایجنٹ کو لاحق خطرات کو سمجھنا اور کم کرنا اہم ہے۔ آئیے AI ایجنٹس کو درپیش صرف چند مختلف خطرات اور ان کے لیے بہتر منصوبہ بندی اور تیاری کے طریقوں پر نظر ڈالتے ہیں۔

![خطرات کو سمجھنا](../../../translated_images/ur/understanding-threats.89edeada8a97fc0f.webp)

### کام اور ہدایات

**تفصیل:** حملہ آور پرامپٹنگ یا اِن پٹس میں ردوبدل کے ذریعے AI ایجنٹ کی ہدایات یا اہداف تبدیل کرنے کی کوشش کرتے ہیں۔

**تدارک**: AI ایجنٹ کے ذریعے کارروائی سے پہلے ممکنہ طور پر خطرناک پرامپٹس کا پتا لگانے کے لیے توثیقی جانچ اور اِن پٹ فلٹرز استعمال کریں۔ چونکہ ان حملوں کے لیے عموماً ایجنٹ کے ساتھ بار بار تعامل درکار ہوتا ہے، اس لیے گفتگو میں تبادلوں کی تعداد محدود کرنا بھی اس قسم کے حملوں کو روکنے کا ایک طریقہ ہے۔

### اہم نظاموں تک رسائی

**تفصیل**: اگر کسی AI ایجنٹ کو ایسے نظاموں اور سروسز تک رسائی حاصل ہو جو حساس ڈیٹا محفوظ کرتے ہیں، تو حملہ آور ایجنٹ اور ان سروسز کے درمیان رابطے کو خطرے میں ڈال سکتے ہیں۔ یہ براہِ راست حملے یا ایجنٹ کے ذریعے ان نظاموں کے بارے میں معلومات حاصل کرنے کی بالواسطہ کوششیں ہو سکتی ہیں۔

**تدارک**: اس قسم کے حملوں کو روکنے کے لیے AI ایجنٹس کو صرف ضرورت کے مطابق نظاموں تک رسائی حاصل ہونی چاہیے۔ ایجنٹ اور نظام کے درمیان رابطہ بھی محفوظ ہونا چاہیے۔ توثیق اور رسائی کا کنٹرول نافذ کرنا اس معلومات کے تحفظ کا ایک اور طریقہ ہے۔

### وسائل اور سروسز پر ضرورت سے زیادہ بوجھ

**تفصیل:** AI ایجنٹس کام مکمل کرنے کے لیے مختلف ٹولز اور سروسز تک رسائی حاصل کر سکتے ہیں۔ حملہ آور AI ایجنٹ کے ذریعے بہت زیادہ درخواستیں بھیج کر ان سروسز پر حملہ کرنے کے لیے اس صلاحیت کا استعمال کر سکتے ہیں، جس کے نتیجے میں نظام ناکام ہو سکتے ہیں یا اخراجات بہت بڑھ سکتے ہیں۔

**تدارک:** ایسی پالیسیاں نافذ کریں جو AI ایجنٹ کی کسی سروس کو بھیجی جانے والی درخواستوں کی تعداد محدود کریں۔ گفتگو کے تبادلوں اور AI ایجنٹ کو بھیجی جانے والی درخواستوں کی تعداد محدود کرنا بھی اس قسم کے حملوں کو روکنے کا ایک طریقہ ہے۔

### نالج بیس کو آلودہ کرنا

**تفصیل:** اس قسم کا حملہ AI ایجنٹ کو براہِ راست نشانہ بنانے کے بجائے نالج بیس اور ان دیگر سروسز کو نشانہ بناتا ہے جنہیں AI ایجنٹ استعمال کرے گا۔ اس میں وہ ڈیٹا یا معلومات خراب کرنا شامل ہو سکتا ہے جسے AI ایجنٹ کوئی کام مکمل کرنے کے لیے استعمال کرے گا، جس سے صارف کو متعصب یا غیر ارادی جوابات مل سکتے ہیں۔

**تدارک:** اپنے ورک فلو میں AI ایجنٹ کے استعمال کردہ ڈیٹا کی باقاعدگی سے توثیق کریں۔ اس بات کو یقینی بنائیں کہ اس ڈیٹا تک رسائی محفوظ ہو اور اسے صرف قابلِ اعتماد افراد ہی تبدیل کریں، تاکہ اس قسم کے حملے سے بچا جا سکے۔

### یکے بعد دیگرے پھیلنے والی خرابیاں

**تفصیل:** AI ایجنٹس کام مکمل کرنے کے لیے مختلف ٹولز اور سروسز تک رسائی حاصل کرتے ہیں۔ حملہ آوروں کی وجہ سے ہونے والی خرابیاں ان دوسرے نظاموں کو ناکام کر سکتی ہیں جن سے AI ایجنٹ منسلک ہے، جس سے حملہ زیادہ وسیع اور اس کی خرابیوں کا سراغ لگانا زیادہ مشکل ہو جاتا ہے۔

**تدارک**: اس سے بچنے کا ایک طریقہ یہ ہے کہ AI ایجنٹ کو محدود ماحول میں چلایا جائے، مثلاً کام Docker کنٹینر میں انجام دیے جائیں، تاکہ نظام پر براہِ راست حملوں کو روکا جا سکے۔ بعض نظاموں کی جانب سے خرابی کا جواب ملنے پر متبادل طریقۂ کار اور دوبارہ کوشش کی منطق بنانا بھی نظام کی بڑی ناکامیوں کو روکنے کا ایک طریقہ ہے۔

## انسان کی شمولیت

قابلِ اعتماد AI ایجنٹ نظام بنانے کا ایک اور مؤثر طریقہ انسانی شمولیت ہے۔ اس سے ایسا عمل تشکیل پاتا ہے جس میں صارفین دورانِ عمل ایجنٹس کو رائے دے سکتے ہیں۔ صارفین بنیادی طور پر کثیر ایجنٹ نظام میں ایجنٹوں کا کردار ادا کرتے ہیں اور جاری عمل کی منظوری دے سکتے ہیں یا اسے ختم کر سکتے ہیں۔

![عمل میں انسان کی شمولیت](../../../translated_images/ur/human-in-the-loop.5f0068a678f62f4f.webp)

اس تصور کے نفاذ کو دکھانے کے لیے Microsoft Agent Framework کا استعمال کرتے ہوئے کوڈ کا ایک نمونہ یہ ہے:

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

## نتیجہ

قابلِ اعتماد AI ایجنٹس بنانے کے لیے محتاط ڈیزائن، مضبوط سکیورٹی اقدامات اور مسلسل بہتری ضروری ہے۔ منظم میٹا پرامپٹنگ نظام نافذ کرکے، ممکنہ خطرات کو سمجھ کر اور تدارک کی حکمتِ عملیاں اپنाकर، ڈویلپرز ایسے AI ایجنٹس بنا سکتے ہیں جو محفوظ بھی ہوں اور مؤثر بھی۔ اس کے علاوہ، انسان کی شمولیت کا طریقہ اپنانے سے یہ یقینی بنایا جا سکتا ہے کہ AI ایجنٹس خطرات کم کرتے ہوئے صارفین کی ضروریات سے ہم آہنگ رہیں۔ AI کے ارتقا کے ساتھ، AI پر مبنی نظاموں پر اعتماد اور بھروسا قائم کرنے کے لیے سکیورٹی، رازداری اور اخلاقی پہلوؤں کے بارے میں پیشگی اقدامات جاری رکھنا کلیدی اہمیت رکھے گا۔

## کوڈ کے نمونے

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): میٹا پرامپٹ اور سسٹم پیغام کے فریم ورک کا مرحلہ وار مظاہرہ۔
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): قابلِ اعتماد ایجنٹس کے لیے کارروائی سے پہلے منظوری کے مراحل، خطرے کی درجہ بندی اور آڈٹ لاگنگ۔

### قابلِ اعتماد AI ایجنٹس بنانے کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) تاکہ دوسرے سیکھنے والوں سے ملیں، دفتری اوقات میں شرکت کریں اور اپنے AI ایجنٹس سے متعلق سوالات کے جوابات حاصل کریں۔

## اضافی وسائل

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry کے لیے ذمہ دار AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry میں جانچ اور مشاہدہ پذیری</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">حفاظتی سسٹم پیغامات</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">خطرے کی جانچ کا سانچہ</a>

## پچھلا سبق

[ایجنٹ پر مبنی RAG](../05-agentic-rag/README.md)

## اگلا سبق

[منصوبہ بندی کا ڈیزائن پیٹرن](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->