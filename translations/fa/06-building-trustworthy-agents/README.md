[![عامل‌های هوش مصنوعی قابل‌اعتماد](../../../translated_images/fa/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(برای تماشای ویدئوی این درس، روی تصویر بالا کلیک کنید)_

# ساخت عامل‌های هوش مصنوعی قابل‌اعتماد

## مقدمه

این درس به موضوعات زیر می‌پردازد:

- نحوه ساخت و استقرار عامل‌های هوش مصنوعی ایمن و مؤثر
- ملاحظات امنیتی مهم هنگام توسعه عامل‌های هوش مصنوعی.
- نحوه حفظ حریم خصوصی داده‌ها و کاربران هنگام توسعه عامل‌های هوش مصنوعی.

## اهداف یادگیری

پس از تکمیل این درس، می‌دانید چگونه:

- هنگام ساخت عامل‌های هوش مصنوعی، خطرها را شناسایی و کاهش دهید.
- اقدام‌های امنیتی را برای اطمینان از مدیریت صحیح داده‌ها و دسترسی‌ها اجرا کنید.
- عامل‌های هوش مصنوعی‌ای بسازید که حریم خصوصی داده‌ها را حفظ می‌کنند و تجربه کاربری باکیفیتی ارائه می‌دهند.

## ایمنی

ابتدا به ساخت برنامه‌های عامل‌محور ایمن می‌پردازیم. ایمنی یعنی عامل هوش مصنوعی مطابق طراحی عمل کند. ما به‌عنوان سازندگان برنامه‌های عامل‌محور، روش‌ها و ابزارهایی برای به حداکثر رساندن ایمنی در اختیار داریم:

### ساخت چارچوب پیام سیستمی

اگر تاکنون با استفاده از مدل‌های زبانی بزرگ (LLMها) یک برنامه هوش مصنوعی ساخته باشید، اهمیت طراحی یک اعلان سیستمی یا پیام سیستمی قدرتمند را می‌دانید. این اعلان‌ها، فراراهکارها، دستورالعمل‌ها و راهنماهایی را برای نحوه تعامل LLM با کاربر و داده‌ها تعیین می‌کنند.

برای عامل‌های هوش مصنوعی، اعلان سیستمی اهمیت بیشتری دارد، زیرا این عامل‌ها برای تکمیل وظایفی که برایشان طراحی کرده‌ایم به دستورالعمل‌هایی بسیار مشخص نیاز دارند.

برای ساخت اعلان‌های سیستمی مقیاس‌پذیر، می‌توانیم از چارچوب پیام سیستمی برای ساخت یک یا چند عامل در برنامه‌مان استفاده کنیم:

![ساخت چارچوب پیام سیستمی](../../../translated_images/fa/system-message-framework.3a97368c92d11d68.webp)

#### مرحله ۱: ایجاد یک پیام سیستمی فرا

اعلان فرا را یک LLM برای تولید اعلان‌های سیستمی عامل‌هایی که می‌سازیم به کار می‌گیرد. آن را به‌شکل یک الگو طراحی می‌کنیم تا در صورت نیاز بتوانیم چندین عامل را به‌سرعت ایجاد کنیم.

در ادامه نمونه‌ای از یک پیام سیستمی فرا آمده است که به LLM می‌دهیم:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### مرحله ۲: ایجاد یک اعلان پایه

گام بعدی، ایجاد یک اعلان پایه برای توصیف عامل هوش مصنوعی است. باید نقش عامل، وظایفی که انجام می‌دهد و هر مسئولیت دیگری را که بر عهده دارد، ذکر کنید.

در ادامه یک نمونه آمده است:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### مرحله ۳: ارائه پیام سیستمی پایه به LLM

اکنون می‌توانیم با ارائه پیام سیستمی فرا به‌عنوان پیام سیستمی و نیز پیام سیستمی پایه‌مان، این پیام سیستمی را بهینه کنیم.

این کار پیامی سیستمی تولید می‌کند که برای هدایت عامل‌های هوش مصنوعی ما مناسب‌تر طراحی شده است:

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

#### مرحله ۴: تکرار و بهبود

مزیت این چارچوب پیام سیستمی این است که می‌توان پیام‌های سیستمی را برای چندین عامل آسان‌تر و در مقیاس بزرگ‌تر ایجاد کرد و همچنین پیام‌های سیستمی‌تان را در گذر زمان بهبود بخشید. به‌ندرت پیش می‌آید که یک پیام سیستمی از همان بار اول برای تمام موارد استفاده شما مناسب باشد. امکان اعمال تغییرات و بهبودهای جزئی در پیام سیستمی پایه و اجرای آن از طریق سیستم، به شما اجازه می‌دهد نتایج را مقایسه و ارزیابی کنید.

## درک تهدیدها

برای ساخت عامل‌های هوش مصنوعی قابل‌اعتماد، درک و کاهش خطرها و تهدیدهای پیش روی عامل هوش مصنوعی شما اهمیت دارد. بیایید فقط برخی از تهدیدهای مختلف علیه عامل‌های هوش مصنوعی و چگونگی برنامه‌ریزی و آمادگی بهتر برای مقابله با آن‌ها را بررسی کنیم.

![درک تهدیدها](../../../translated_images/fa/understanding-threats.89edeada8a97fc0f.webp)

### وظیفه و دستورالعمل

**توضیحات:** مهاجمان تلاش می‌کنند از طریق اعلان‌دهی یا دست‌کاری ورودی‌ها، دستورالعمل‌ها یا اهداف عامل هوش مصنوعی را تغییر دهند.

**راهکار کاهش خطر**: بررسی‌های اعتبارسنجی و فیلترهای ورودی را اجرا کنید تا پیش از پردازش اعلان‌ها توسط عامل هوش مصنوعی، اعلان‌های بالقوه خطرناک شناسایی شوند. از آنجا که این حمله‌ها معمولاً به تعامل مکرر با عامل نیاز دارند، محدود کردن تعداد نوبت‌های گفتگو راه دیگری برای جلوگیری از این نوع حمله‌هاست.

### دسترسی به سامانه‌های حیاتی

**توضیحات**: اگر عامل هوش مصنوعی به سامانه‌ها و سرویس‌هایی که داده‌های حساس را ذخیره می‌کنند دسترسی داشته باشد، مهاجمان می‌توانند ارتباط میان عامل و این سرویس‌ها را به خطر بیندازند. این موارد می‌توانند حمله‌های مستقیم یا تلاش‌های غیرمستقیم برای کسب اطلاعات درباره این سامانه‌ها از طریق عامل باشند.

**راهکار کاهش خطر**: برای جلوگیری از این نوع حمله‌ها، عامل‌های هوش مصنوعی باید فقط در صورت نیاز به سامانه‌ها دسترسی داشته باشند. ارتباط میان عامل و سامانه نیز باید امن باشد. پیاده‌سازی احراز هویت و کنترل دسترسی راه دیگری برای محافظت از این اطلاعات است.

### بارگذاری بیش از حد منابع و سرویس‌ها

**توضیحات:** عامل‌های هوش مصنوعی برای تکمیل وظایف به ابزارها و سرویس‌های مختلف دسترسی دارند. مهاجمان می‌توانند با ارسال تعداد زیادی درخواست از طریق عامل هوش مصنوعی، از این قابلیت برای حمله به این سرویس‌ها استفاده کنند که ممکن است به خرابی سامانه یا هزینه‌های بالا منجر شود.

**راهکار کاهش خطر:** سیاست‌هایی را برای محدود کردن تعداد درخواست‌هایی که عامل هوش مصنوعی می‌تواند به یک سرویس ارسال کند، پیاده‌سازی کنید. محدود کردن تعداد نوبت‌های گفتگو و درخواست‌ها به عامل هوش مصنوعی‌تان راه دیگری برای جلوگیری از این نوع حمله‌هاست.

### مسموم‌سازی پایگاه دانش

**توضیحات:** این نوع حمله مستقیماً عامل هوش مصنوعی را هدف قرار نمی‌دهد، بلکه پایگاه دانش و سایر سرویس‌هایی را هدف می‌گیرد که عامل هوش مصنوعی از آن‌ها استفاده خواهد کرد. این حمله می‌تواند شامل خراب کردن داده‌ها یا اطلاعاتی باشد که عامل هوش مصنوعی برای تکمیل یک وظیفه به کار می‌گیرد و در نتیجه، پاسخ‌هایی جانبدارانه یا ناخواسته به کاربر ارائه شود.

**راهکار کاهش خطر:** داده‌هایی را که عامل هوش مصنوعی در گردش‌کارهای خود به کار می‌گیرد، مرتباً بررسی کنید. اطمینان حاصل کنید که دسترسی به این داده‌ها امن است و فقط افراد مورداعتماد آن‌ها را تغییر می‌دهند تا از این نوع حمله جلوگیری شود.

### خطاهای زنجیره‌ای

**توضیحات:** عامل‌های هوش مصنوعی برای تکمیل وظایف به ابزارها و سرویس‌های گوناگونی دسترسی دارند. خطاهایی که مهاجمان ایجاد می‌کنند می‌توانند به خرابی سایر سامانه‌هایی منجر شوند که عامل هوش مصنوعی به آن‌ها متصل است؛ در نتیجه، دامنه حمله گسترده‌تر و عیب‌یابی آن دشوارتر می‌شود.

**راهکار کاهش خطر**: یکی از روش‌های پیشگیری، محدود کردن محیط عملیاتی عامل هوش مصنوعی است؛ برای نمونه، می‌توان آن را در یک محفظه Docker به انجام وظایف گماشت تا از حمله مستقیم به سامانه جلوگیری شود. ایجاد سازوکارهای جایگزین و منطق تلاش مجدد هنگام پاسخ خطای برخی سامانه‌ها، روش دیگری برای پیشگیری از خرابی‌های گسترده‌تر سامانه است.

## انسان در حلقه

استفاده از انسان در حلقه راه مؤثر دیگری برای ساخت سامانه‌های عامل هوش مصنوعی قابل‌اعتماد است. این کار جریانی ایجاد می‌کند که در آن کاربران می‌توانند هنگام اجرا به عامل‌ها بازخورد بدهند. کاربران عملاً در یک سامانه چندعاملی نقش عامل را ایفا می‌کنند و با تأیید یا خاتمه دادن به فرایند در حال اجرا، در آن مشارکت دارند.

![انسان در حلقه](../../../translated_images/fa/human-in-the-loop.5f0068a678f62f4f.webp)

در ادامه قطعه کدی با استفاده از چارچوب عامل مایکروسافت آمده است که نحوه پیاده‌سازی این مفهوم را نشان می‌دهد:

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

## جمع‌بندی

ساخت عامل‌های هوش مصنوعی قابل‌اعتماد به طراحی دقیق، اقدام‌های امنیتی قدرتمند و تکرار و بهبود پیوسته نیاز دارد. با پیاده‌سازی سامانه‌های ساختاریافته برای اعلان‌دهی فرا، درک تهدیدهای بالقوه و به‌کارگیری راهکارهای کاهش خطر، توسعه‌دهندگان می‌توانند عامل‌های هوش مصنوعی ایمن و مؤثری بسازند. افزون بر این، گنجاندن رویکرد انسان در حلقه تضمین می‌کند که عامل‌های هوش مصنوعی با نیازهای کاربران همسو بمانند و در عین حال خطرها به حداقل برسند. با ادامه تکامل هوش مصنوعی، حفظ رویکردی پیش‌دستانه نسبت به امنیت، حریم خصوصی و ملاحظات اخلاقی، برای تقویت اعتماد و اطمینان‌پذیری در سامانه‌های مبتنی بر هوش مصنوعی ضروری خواهد بود.

## نمونه‌های کد

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): نمایش گام‌به‌گام چارچوب پیام سیستمی مبتنی بر اعلان فرا.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): دروازه‌های تأیید پیش از اقدام، سطح‌بندی خطر و ثبت گزارش حسابرسی برای عامل‌های قابل‌اعتماد.

### پرسش‌های بیشتری درباره ساخت عامل‌های هوش مصنوعی قابل‌اعتماد دارید؟

به [Discord مایکروسافت فاندری](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگر یادگیرندگان آشنا شوید، در ساعات پاسخ‌گویی شرکت کنید و پاسخ پرسش‌هایتان درباره عامل‌های هوش مصنوعی را دریافت کنید.

## منابع بیشتر

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">هوش مصنوعی مسئولانه برای Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">ارزیابی و مشاهده‌پذیری در Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">پیام‌های سیستمی ایمنی</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">الگوی ارزیابی خطر</a>

## درس قبلی

[RAG عامل‌محور](../05-agentic-rag/README.md)

## درس بعدی

[الگوی طراحی برنامه‌ریزی](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->