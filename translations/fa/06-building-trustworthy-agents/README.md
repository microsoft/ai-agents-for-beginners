[![عامل‌های هوش مصنوعی قابل‌اعتماد](../../../translated_images/fa/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(برای تماشای ویدیوی این درس، روی تصویر بالا کلیک کنید)_

# ساخت عامل‌های هوش مصنوعی قابل‌اعتماد

## مقدمه

در این درس به این موضوعات می‌پردازیم:

- چگونگی ساخت و استقرار عامل‌های هوش مصنوعی ایمن و اثربخش
- ملاحظات امنیتی مهم هنگام توسعه عامل‌های هوش مصنوعی
- چگونگی حفظ حریم خصوصی داده‌ها و کاربران هنگام توسعه عامل‌های هوش مصنوعی

## اهداف یادگیری

پس از گذراندن این درس، می‌توانید:

- ریسک‌ها را هنگام ساخت عامل‌های هوش مصنوعی شناسایی و کاهش دهید.
- اقدامات امنیتی را برای اطمینان از مدیریت درست داده‌ها و دسترسی‌ها پیاده‌سازی کنید.
- عامل‌های هوش مصنوعی‌ای بسازید که حریم خصوصی داده‌ها را حفظ کنند و تجربه کاربری باکیفیتی ارائه دهند.

## ایمنی

ابتدا نگاهی به ساخت برنامه‌های عامل‌محور ایمن بیندازیم. ایمنی یعنی عامل هوش مصنوعی مطابق طراحی‌شده عمل کند. ما به‌عنوان سازندگان برنامه‌های عامل‌محور، روش‌ها و ابزارهایی برای به حداکثر رساندن ایمنی در اختیار داریم:

### ساخت چارچوب پیام سیستمی

اگر تاکنون با استفاده از مدل‌های زبانی بزرگ (LLMها)یک برنامه هوش مصنوعی ساخته باشید، اهمیت طراحی یک اعلان سیستمی یا پیام سیستمی قدرتمند را می‌دانید. این اعلان‌ها، فرادستورها، دستورالعمل‌ها و راهنماهایی را تعیین می‌کنند که نحوه تعامل LLM با کاربر و داده‌ها را مشخص می‌کنند.

برای عامل‌های هوش مصنوعی، اعلان سیستمی اهمیت بیشتری دارد؛ زیرا عامل‌ها برای انجام وظایفی که برایشان طراحی کرده‌ایم به دستورالعمل‌های بسیار مشخصی نیاز دارند.

برای ساخت اعلان‌های سیستمی مقیاس‌پذیر، می‌توانیم از چارچوب پیام سیستمی برای ساخت یک یا چند عامل در برنامه‌مان استفاده کنیم:

![ساخت چارچوب پیام سیستمی](../../../translated_images/fa/system-message-framework.3a97368c92d11d68.webp)

#### مرحله ۱: ساخت یک پیام سیستمی فرادستی 

از اعلان فرادستی برای تولید اعلان‌های سیستمی عامل‌هایی که می‌سازیم، توسط یک LLM استفاده می‌شود. آن را به‌صورت یک الگو طراحی می‌کنیم تا در صورت نیاز بتوانیم چندین عامل را به‌سرعت ایجاد کنیم.

نمونه‌ای از پیام سیستمی فرادستی که به LLM می‌دهیم:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### مرحله ۲: ساخت یک اعلان پایه

گام بعدی ساخت یک اعلان پایه برای توصیف عامل هوش مصنوعی است. باید نقش عامل، وظایفی را که انجام می‌دهد و هر مسئولیت دیگری را در آن بگنجانید.

نمونه‌ای از آن:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### مرحله ۳: ارائه پیام سیستمی پایه به LLM

اکنون می‌توانیم این پیام سیستمی را با ارائه پیام سیستمی فرادستی به‌عنوان پیام سیستمی و نیز پیام سیستمی پایه‌مان بهینه کنیم.

با این کار، پیام سیستمی‌ای تولید می‌شود که برای هدایت عامل‌های هوش مصنوعی ما طراحی بهتری دارد:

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

#### مرحله ۴: بازبینی و بهبود

ارزش این چارچوب پیام سیستمی در این است که ساخت پیام‌های سیستمی برای چندین عامل را آسان‌تر می‌کند و امکان بهبود پیام‌ها را در گذر زمان فراهم می‌آورد. به‌ندرت پیش می‌آید که پیام سیستمی از همان بار اول برای تمام موارد استفاده شما مناسب باشد. امکان ایجاد تغییرات و بهبودهای کوچک با اصلاح پیام سیستمی پایه و اجرای دوباره آن در سامانه، به شما اجازه می‌دهد نتایج را مقایسه و ارزیابی کنید.

## درک تهدیدها

برای ساخت عامل‌های هوش مصنوعی قابل‌اعتماد، شناخت و کاهش ریسک‌ها و تهدیدهای پیش روی عامل هوش مصنوعی شما اهمیت دارد. بیایید فقط برخی از تهدیدهای گوناگون عامل‌های هوش مصنوعی و راه‌های بهتر برنامه‌ریزی و آماده‌شدن برای مقابله با آن‌ها را بررسی کنیم.

![درک تهدیدها](../../../translated_images/fa/understanding-threats.89edeada8a97fc0f.webp)

### وظیفه و دستورالعمل

**شرح:** مهاجمان تلاش می‌کنند از طریق اعلان‌دهی یا دست‌کاری ورودی‌ها، دستورالعمل‌ها یا اهداف عامل هوش مصنوعی را تغییر دهند.

**راهکار کاهش خطر**: برای شناسایی اعلان‌های بالقوه خطرناک پیش از پردازش آن‌ها توسط عامل هوش مصنوعی، بررسی‌های اعتبارسنجی و فیلترهای ورودی اجرا کنید. ازآنجاکه این حمله‌ها معمولاً به تعامل مکرر با عامل نیاز دارند، محدودکردن تعداد نوبت‌های مکالمه راه دیگری برای پیشگیری از این نوع حمله‌هاست.

### دسترسی به سامانه‌های حیاتی

**شرح**: اگر عامل هوش مصنوعی به سامانه‌ها و سرویس‌هایی دسترسی داشته باشد که داده‌های حساس را ذخیره می‌کنند، مهاجمان می‌توانند ارتباط میان عامل و این سرویس‌ها را به خطر بیندازند. این حمله‌ها می‌توانند مستقیم باشند یا تلاشی غیرمستقیم برای کسب اطلاعات درباره این سامانه‌ها از طریق عامل.

**راهکار کاهش خطر**: برای پیشگیری از این نوع حمله‌ها، عامل‌های هوش مصنوعی باید فقط در صورت نیاز به سامانه‌ها دسترسی داشته باشند. ارتباط میان عامل و سامانه نیز باید امن باشد. پیاده‌سازی احراز هویت و کنترل دسترسی راه دیگری برای محافظت از این اطلاعات است.

### بارگذاری بیش‌ازحد منابع و سرویس‌ها

**شرح:** عامل‌های هوش مصنوعی برای انجام وظایف می‌توانند به ابزارها و سرویس‌های مختلف دسترسی داشته باشند. مهاجمان می‌توانند با ارسال تعداد زیادی درخواست از طریق عامل هوش مصنوعی، از این قابلیت برای حمله به این سرویس‌ها استفاده کنند؛ این کار ممکن است به ازکارافتادن سامانه‌ها یا هزینه‌های بالا منجر شود.

**راهکار کاهش خطر:** سیاست‌هایی را برای محدودکردن تعداد درخواست‌هایی که عامل هوش مصنوعی می‌تواند به یک سرویس ارسال کند، پیاده‌سازی کنید. محدودکردن تعداد نوبت‌های مکالمه و درخواست‌ها به عامل هوش مصنوعی نیز راه دیگری برای پیشگیری از این نوع حمله‌هاست.

### مسموم‌سازی پایگاه دانش

**شرح:** این نوع حمله مستقیماً عامل هوش مصنوعی را هدف نمی‌گیرد، بلکه پایگاه دانش و دیگر سرویس‌هایی را هدف قرار می‌دهد که عامل هوش مصنوعی از آن‌ها استفاده خواهد کرد. این حمله می‌تواند شامل خراب‌کردن داده‌ها یا اطلاعاتی باشد که عامل برای انجام وظیفه به کار می‌گیرد و در نتیجه، پاسخ‌هایی سوگیرانه یا ناخواسته به کاربر ارائه شود.

**راهکار کاهش خطر:** داده‌هایی را که عامل هوش مصنوعی در گردش‌کارهای خود استفاده می‌کند، به‌طور منظم بررسی و اعتبارسنجی کنید. مطمئن شوید دسترسی به این داده‌ها امن است و فقط افراد مورداعتماد می‌توانند آن‌ها را تغییر دهند تا از این نوع حمله پیشگیری شود.

### خطاهای زنجیره‌ای

**شرح:** عامل‌های هوش مصنوعی برای انجام وظایف به ابزارها و سرویس‌های مختلف دسترسی دارند. خطاهایی که مهاجمان ایجاد می‌کنند می‌توانند موجب ازکارافتادن سامانه‌های دیگری شوند که عامل هوش مصنوعی به آن‌ها متصل است؛ در نتیجه، دامنه حمله گسترش می‌یابد و عیب‌یابی آن دشوارتر می‌شود.

**راهکار کاهش خطر**: یکی از روش‌های پیشگیری، اجرای عامل هوش مصنوعی در محیطی محدود، مانند انجام وظایف در یک کانتینر Docker، برای جلوگیری از حمله مستقیم به سامانه است. ایجاد سازوکارهای جایگزین و منطق تلاش مجدد هنگام پاسخ خطا از سوی برخی سامانه‌ها، راه دیگری برای جلوگیری از خرابی گسترده‌تر سامانه است.

## نظارت انسان در حلقه

استفاده از نظارت انسان در حلقه، راهکار مؤثر دیگری برای ساخت سامانه‌های عامل هوش مصنوعی قابل‌اعتماد است. این روش جریانی ایجاد می‌کند که در آن کاربران می‌توانند در طول اجرا به عامل‌ها بازخورد دهند. در واقع، کاربران در یک سامانه چندعاملی نقش عامل را ایفا می‌کنند و با تأیید یا خاتمه‌دادن به فرایند در حال اجرا، در آن مشارکت دارند.

![نظارت انسان در حلقه](../../../translated_images/fa/human-in-the-loop.5f0068a678f62f4f.webp)

در اینجا قطعه‌کدی با استفاده از Microsoft Agent Framework آمده است که نحوه پیاده‌سازی این مفهوم را نشان می‌دهد:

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

ساخت عامل‌های هوش مصنوعی قابل‌اعتماد به طراحی دقیق، اقدامات امنیتی قدرتمند و بهبود مستمر نیاز دارد. با پیاده‌سازی سامانه‌های ساختاریافته اعلان‌دهی فرادستی، شناخت تهدیدهای بالقوه و به‌کارگیری راهبردهای کاهش خطر، توسعه‌دهندگان می‌توانند عامل‌های هوش مصنوعی ایمن و اثربخش بسازند. همچنین، گنجاندن رویکرد نظارت انسان در حلقه تضمین می‌کند که عامل‌های هوش مصنوعی ضمن به حداقل رساندن ریسک‌ها، همسو با نیازهای کاربران باقی بمانند. با ادامه تحول هوش مصنوعی، حفظ رویکردی پیش‌دستانه در قبال امنیت، حریم خصوصی و ملاحظات اخلاقی، برای تقویت اعتماد و اطمینان‌پذیری در سامانه‌های مبتنی بر هوش مصنوعی ضروری خواهد بود.

## نمونه‌های کد

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): نمایش گام‌به‌گام چارچوب پیام سیستمی مبتنی بر اعلان فرادستی.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): دروازه‌های تأیید پیش از اقدام، سطح‌بندی ریسک و ثبت گزارش حسابرسی برای عامل‌های قابل‌اعتماد.

### پرسش‌های بیشتری درباره ساخت عامل‌های هوش مصنوعی قابل‌اعتماد دارید؟

به [Discord مایکروسافت فاندری](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگر فراگیران دیدار کنید، در ساعات پرسش‌وپاسخ شرکت کنید و پاسخ پرسش‌هایتان درباره عامل‌های هوش مصنوعی را دریافت کنید.

## منابع بیشتر

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">هوش مصنوعی مسئولانه برای Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">ارزیابی و مشاهده‌پذیری در Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">پیام‌های سیستمی ایمنی</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">الگوی ارزیابی ریسک</a>

## درس قبلی

[RAG عامل‌محور](../05-agentic-rag/README.md)

## درس بعدی

[الگوی طراحی برنامه‌ریزی](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->