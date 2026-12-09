[![قابلِ اعتماد AI ایجنٹس](../../../translated_images/ur/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر کی تصویر پر کلک کریں)_

# قابلِ اعتماد AI ایجنٹس بنانا

## تعارف

اس سبق میں ان موضوعات کا احاطہ کیا جائے گا:

- محفوظ اور مؤثر AI ایجنٹس بنانے اور تعینات کرنے کا طریقہ
- AI ایجنٹس تیار کرتے وقت سیکیورٹی کے اہم پہلو۔
- AI ایجنٹس تیار کرتے وقت ڈیٹا اور صارفین کی رازداری برقرار رکھنے کا طریقہ۔

## سیکھنے کے مقاصد

یہ سبق مکمل کرنے کے بعد، آپ یہ جان سکیں گے کہ:

- AI ایجنٹس بناتے وقت خطرات کی شناخت اور ان میں کمی کیسے کی جائے۔
- ڈیٹا اور رسائی کے مناسب انتظام کو یقینی بنانے کے لیے سیکیورٹی کے اقدامات کیسے نافذ کیے جائیں۔
- ایسے AI ایجنٹس کیسے بنائے جائیں جو ڈیٹا کی رازداری برقرار رکھیں اور صارف کو معیاری تجربہ فراہم کریں۔

## حفاظت

آئیے پہلے محفوظ ایجنٹک ایپلیکیشنز بنانے پر نظر ڈالتے ہیں۔ حفاظت کا مطلب ہے کہ AI ایجنٹ اپنی طے شدہ ہدایات کے مطابق کام کرے۔ ایجنٹک ایپلیکیشنز بنانے والوں کے طور پر، ہمارے پاس حفاظت کو زیادہ سے زیادہ کرنے کے لیے طریقے اور ٹولز موجود ہیں:

### سسٹم میسج فریم ورک بنانا

اگر آپ نے کبھی Large Language Models (LLMs) استعمال کرتے ہوئے کوئی AI ایپلیکیشن بنائی ہے، تو آپ ایک مضبوط سسٹم پرامپٹ یا سسٹم میسج ڈیزائن کرنے کی اہمیت جانتے ہیں۔ یہ پرامپٹس ان بنیادی اصولوں، ہدایات اور رہنما خطوط کا تعین کرتے ہیں جن کے مطابق LLM صارف اور ڈیٹا کے ساتھ تعامل کرے گا۔

AI ایجنٹس کے لیے سسٹم پرامپٹ اور بھی زیادہ اہم ہے، کیونکہ AI ایجنٹس کو ہمارے طے کردہ کام مکمل کرنے کے لیے نہایت مخصوص ہدایات درکار ہوتی ہیں۔

قابلِ توسیع سسٹم پرامپٹس بنانے کے لیے، ہم اپنی ایپلیکیشن میں ایک یا زیادہ ایجنٹس بنانے کی خاطر سسٹم میسج فریم ورک استعمال کر سکتے ہیں:

![سسٹم میسج فریم ورک بنانا](../../../translated_images/ur/system-message-framework.3a97368c92d11d68.webp)

#### مرحلہ 1: میٹا سسٹم میسج بنائیں 

میٹا پرامپٹ کو LLM کے ذریعے اُن ایجنٹس کے سسٹم پرامپٹس تیار کرنے کے لیے استعمال کیا جائے گا جنہیں ہم بنائیں گے۔ ہم اسے ایک ٹیمپلیٹ کے طور پر ڈیزائن کرتے ہیں تاکہ ضرورت پڑنے پر متعدد ایجنٹس مؤثر طریقے سے بنا سکیں۔

یہاں میٹا سسٹم میسج کی ایک مثال ہے جو ہم LLM کو دیں گے:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### مرحلہ 2: ایک بنیادی پرامپٹ بنائیں

اگلا مرحلہ AI ایجنٹ کی وضاحت کے لیے ایک بنیادی پرامپٹ بنانا ہے۔ اس میں ایجنٹ کا کردار، وہ کام جو ایجنٹ مکمل کرے گا، اور ایجنٹ کی دیگر ذمہ داریاں شامل ہونی چاہئیں۔

یہاں ایک مثال ہے:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### مرحلہ 3: LLM کو بنیادی سسٹم میسج فراہم کریں

اب ہم میٹا سسٹم میسج کو سسٹم میسج کے طور پر اور اپنا بنیادی سسٹم میسج فراہم کرکے اس سسٹم میسج کو بہتر بنا سکتے ہیں۔

اس سے ایک ایسا سسٹم میسج تیار ہوگا جو ہمارے AI ایجنٹس کی رہنمائی کے لیے بہتر طور پر ڈیزائن کیا گیا ہو:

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

#### مرحلہ 4: بار بار عمل دہرائیں اور بہتری لائیں

اس سسٹم میسج فریم ورک کا فائدہ یہ ہے کہ اس کی مدد سے متعدد ایجنٹس کے لیے سسٹم میسجز بنانا آسانی سے بڑے پیمانے پر ممکن ہوتا ہے، اور وقت کے ساتھ اپنے سسٹم میسجز کو بہتر بھی بنایا جا سکتا ہے۔ ایسا شاذونادر ہی ہوتا ہے کہ کوئی سسٹم میسج آپ کے مکمل استعمال کے معاملے کے لیے پہلی ہی کوشش میں کارآمد ثابت ہو۔ بنیادی سسٹم میسج میں معمولی تبدیلیاں کرکے اور اسے سسٹم کے ذریعے چلانے سے، آپ نتائج کا موازنہ اور جائزہ لے سکتے ہیں۔

## خطرات کو سمجھنا

قابلِ اعتماد AI ایجنٹس بنانے کے لیے، اپنے AI ایجنٹ کو درپیش خطرات اور خدشات کو سمجھنا اور کم کرنا ضروری ہے۔ آئیے AI ایجنٹس کو لاحق چند مختلف خطرات اور ان کے لیے بہتر منصوبہ بندی اور تیاری کے طریقے دیکھتے ہیں۔

![خطرات کو سمجھنا](../../../translated_images/ur/understanding-threats.89edeada8a97fc0f.webp)

### کام اور ہدایات

**وضاحت:** حملہ آور پرامپٹنگ یا اِن پٹس میں ردوبدل کے ذریعے AI ایجنٹ کی ہدایات یا اہداف تبدیل کرنے کی کوشش کرتے ہیں۔

**تدارک**: AI ایجنٹ کے ذریعے پرامپٹس پر عمل درآمد سے پہلے ممکنہ طور پر خطرناک پرامپٹس کا پتا لگانے کے لیے توثیقی جانچ اور اِن پٹ فلٹرز استعمال کریں۔ چونکہ ان حملوں کے لیے عموماً ایجنٹ کے ساتھ بار بار تعامل درکار ہوتا ہے، اس لیے گفتگو کے راؤنڈز کی تعداد محدود کرنا بھی اس قسم کے حملوں کو روکنے کا ایک طریقہ ہے۔

### اہم سسٹمز تک رسائی

**وضاحت**: اگر کسی AI ایجنٹ کو حساس ڈیٹا محفوظ کرنے والے سسٹمز اور سروسز تک رسائی حاصل ہو، تو حملہ آور ایجنٹ اور ان سروسز کے درمیان مواصلت میں نقب لگا سکتے ہیں۔ یہ براہِ راست حملے ہو سکتے ہیں یا ایجنٹ کے ذریعے ان سسٹمز کے بارے میں معلومات حاصل کرنے کی بالواسطہ کوششیں۔

**تدارک**: اس قسم کے حملوں کو روکنے کے لیے AI ایجنٹس کو صرف ضرورت کے مطابق سسٹمز تک رسائی حاصل ہونی چاہیے۔ ایجنٹ اور سسٹم کے درمیان مواصلت بھی محفوظ ہونی چاہیے۔ توثیق اور رسائی کے کنٹرول نافذ کرنا اس معلومات کی حفاظت کا ایک اور طریقہ ہے۔

### وسائل اور سروسز پر ضرورت سے زیادہ بوجھ

**وضاحت:** AI ایجنٹس کام مکمل کرنے کے لیے مختلف ٹولز اور سروسز تک رسائی حاصل کر سکتے ہیں۔ حملہ آور AI ایجنٹ کے ذریعے بڑی تعداد میں درخواستیں بھیج کر ان سروسز پر حملہ کرنے کی اس صلاحیت کا استعمال کر سکتے ہیں، جس کے نتیجے میں سسٹم ناکام ہو سکتے ہیں یا اخراجات بڑھ سکتے ہیں۔

**تدارک:** ایسی پالیسیاں نافذ کریں جو کسی سروس کو AI ایجنٹ کی جانب سے بھیجی جانے والی درخواستوں کی تعداد محدود کریں۔ گفتگو کے راؤنڈز اور اپنے AI ایجنٹ کو بھیجی جانے والی درخواستوں کی تعداد محدود کرنا بھی اس قسم کے حملوں کو روکنے کا ایک طریقہ ہے۔

### نالج بیس میں زہریلا مواد شامل کرنا

**وضاحت:** اس قسم کا حملہ براہِ راست AI ایجنٹ کو نشانہ نہیں بناتا، بلکہ نالج بیس اور دیگر سروسز کو نشانہ بناتا ہے جنہیں AI ایجنٹ استعمال کرے گا۔ اس میں اس ڈیٹا یا معلومات کو خراب کرنا شامل ہو سکتا ہے جسے AI ایجنٹ کوئی کام مکمل کرنے کے لیے استعمال کرے گا، جس سے صارف کو جانبدارانہ یا غیر ارادی جوابات مل سکتے ہیں۔

**تدارک:** ان ورک فلو میں استعمال ہونے والے ڈیٹا کی باقاعدگی سے توثیق کریں جنہیں AI ایجنٹ استعمال کرے گا۔ اس قسم کے حملے سے بچنے کے لیے یقینی بنائیں کہ اس ڈیٹا تک رسائی محفوظ ہو اور اسے صرف قابلِ اعتماد افراد ہی تبدیل کریں۔

### ایک کے بعد ایک ہونے والی خرابیاں

**وضاحت:** AI ایجنٹس کام مکمل کرنے کے لیے مختلف ٹولز اور سروسز تک رسائی حاصل کرتے ہیں۔ حملہ آوروں کی وجہ سے ہونے والی خرابیاں دوسرے ایسے سسٹمز کو ناکام کر سکتی ہیں جن سے AI ایجنٹ منسلک ہے، جس سے حملہ زیادہ وسیع ہو جاتا ہے اور اس کی خرابیوں کا سراغ لگانا مشکل ہو جاتا ہے۔

**تدارک**: اس سے بچنے کا ایک طریقہ یہ ہے کہ AI ایجنٹ کو محدود ماحول میں کام کرنے دیا جائے، مثلاً کام Docker کنٹینر میں انجام دینا، تاکہ براہِ راست سسٹم پر حملوں سے بچا جا سکے۔ جب کچھ سسٹمز خرابی کا جواب دیں تو متبادل طریقہ کار اور دوبارہ کوشش کرنے کی منطق بنانا، سسٹم کی بڑی ناکامیوں کو روکنے کا ایک اور طریقہ ہے۔

## انسان کی شمولیت

قابلِ اعتماد AI ایجنٹ سسٹمز بنانے کا ایک اور مؤثر طریقہ انسانی شمولیت کا استعمال ہے۔ اس سے ایسا طریقۂ کار بنتا ہے جس میں صارفین عمل کے دوران ایجنٹس کو تاثرات دے سکتے ہیں۔ صارفین منظوری دے کر یا چلتے ہوئے عمل کو ختم کرکے، دراصل کثیر ایجنٹ سسٹم میں ایجنٹس کا کردار ادا کرتے ہیں۔

![انسان کی شمولیت](../../../translated_images/ur/human-in-the-loop.5f0068a678f62f4f.webp)

یہاں Microsoft Agent Framework استعمال کرنے والا ایک کوڈ اسنیپٹ ہے جو دکھاتا ہے کہ اس تصور کو کیسے نافذ کیا جاتا ہے:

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

قابلِ اعتماد AI ایجنٹس بنانے کے لیے محتاط ڈیزائن، مضبوط سیکیورٹی اقدامات اور مسلسل بہتری ضروری ہے۔ منظم میٹا پرامپٹنگ سسٹمز نافذ کرکے، ممکنہ خطرات کو سمجھ کر اور تدارک کی حکمتِ عملیاں اپنا کر، ڈویلپرز ایسے AI ایجنٹس بنا سکتے ہیں جو محفوظ بھی ہوں اور مؤثر بھی۔ مزید برآں، انسان کی شمولیت پر مبنی طریقۂ کار اپنانے سے یہ یقینی ہوتا ہے کہ خطرات کم سے کم رکھتے ہوئے AI ایجنٹس صارفین کی ضروریات کے مطابق رہیں۔ جیسے جیسے AI ترقی کرتا رہے گا، سیکیورٹی، رازداری اور اخلاقی پہلوؤں کے حوالے سے پیشگی اقدامات برقرار رکھنا، AI پر مبنی سسٹمز میں اعتماد اور بھروسا پیدا کرنے کے لیے کلیدی حیثیت رکھے گا۔

## کوڈ کی مثالیں

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): میٹا پرامپٹ سسٹم میسج فریم ورک کا مرحلہ وار مظاہرہ۔
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): قابلِ اعتماد ایجنٹس کے لیے عمل سے پہلے منظوری کے مراحل، خطرے کی درجہ بندی اور آڈٹ لاگنگ۔

### قابلِ اعتماد AI ایجنٹس بنانے کے بارے میں مزید سوالات ہیں؟

دوسرے سیکھنے والوں سے ملنے، دفتری اوقات میں شرکت کرنے اور اپنے AI ایجنٹس سے متعلق سوالات کے جوابات حاصل کرنے کے لیے [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) میں شامل ہوں۔

## اضافی وسائل

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry کے لیے ذمہ دار AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry میں جائزہ اور مشاہدہ پذیری</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">حفاظتی سسٹم میسجز</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">خطرے کی تشخیص کا ٹیمپلیٹ</a>

## پچھلا سبق

[ایجنٹک RAG](../05-agentic-rag/README.md)

## اگلا سبق

[منصوبہ بندی کا ڈیزائن پیٹرن](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->