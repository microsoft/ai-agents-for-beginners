# ایجاد یک عامل در Microsoft Foundry

در این تمرین، در یک پروژهٔ Microsoft Foundry یک عاملِ مبتنی بر پرامپت ایجاد می‌کنید و آن را با اطلاعات پرواز خیالی آزمایش می‌کنید. Foundry نسخه‌ای از مدل، دستورالعمل‌ها و ابزارها را ذخیره می‌کند و سپس هنگام فراخوانی عامل، چرخهٔ عاملِ مبتنی بر پرامپت را اجرا می‌کند. این تمرین به شرکت هواپیمایی واقعی متصل نمی‌شود و پروازی رزرو نمی‌کند.

## پیش‌نیازها

- اشتراک Azure و یک پروژهٔ Microsoft Foundry با یک مدل چت مستقرشده.
- نقش **Foundry User** در پروژه. برای ورود به سیستم و تأیید دسترسی، از [راه‌اندازی دوره](../00-course-setup/README.md) پیروی کنید.
- یک استقرار مدل که در منطقهٔ پروژهٔ شما دردسترس باشد. فراخوانی مدل ممکن است هزینه داشته باشد.

## ایجاد یک عاملِ مبتنی بر پرامپت

1. باز کنید [Microsoft Foundry](https://ai.azure.com) و پروژهٔ خود را انتخاب کنید.
2. در صفحهٔ اصلی پروژه، در بخش **ساخت عامل**, گزینهٔ **ایجاد عامل**.
3. یک نام منحصربه‌فرد برای عامل وارد کنید، مانند `flight-assistant-demo`.
4. یک مدل مستقرشده انتخاب کنید.
5. دستورالعمل‌هایی مانند این اضافه کنید:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. گزینهٔ **ایجاد** را انتخاب کنید تا محوطهٔ آزمایش عامل باز شود. در صورت درخواست، تعریف عامل را بازبینی و ذخیره کنید.

## آزمایش یک گفت‌وگوی چندنوبتی

1. بپرسید: `What time does Northstar 204 depart?`
2. سؤال تکمیلی بپرسید: `Which cities does it connect?`
3. تأیید کنید که عامل بر اساس دستورالعمل‌های خیالی پاسخ می‌دهد و سؤال تکمیلی را در همان گفت‌وگو درک می‌کند.

عامل به داده‌های پرواز بلادرنگ دسترسی ندارد. پاسخ‌های آن نشان می‌دهند که عاملِ مبتنی بر پرامپت و متکی بر دستورالعمل چگونه رفتار می‌کند؛ این پاسخ‌ها اطلاعات سفر نیستند.

## پیش‌نمایش Microsoft Copilot harness را امتحان کنید

Microsoft Copilot harness یک محیط اجرای اختیاری برای **عامل جدیدِ مبتنی بر پرامپت**, است، نه نوعی عاملِ جداگانه. برای امتحان‌کردن آن در پورتال، عاملِ مبتنی بر پرامپت دیگری ایجاد کنید و هنگام ایجاد، گزینهٔ **استفاده از Microsoft Copilot harness** را انتخاب کنید. در پیش‌نمایش فعلی نمی‌توانید عامل موجود را به این محیط اجرا تغییر دهید.

پروژه باید در منطقه‌ای پشتیبانی‌شده باشد و مدلی داشته باشد که از استدلال و فراخوانی ابزار پشتیبانی کند. این پیش‌نمایش به‌طور پیش‌فرض ابزارهای فضای کاری ایزوله را فعال می‌کند و تابع خط‌مشی سرویس و سازمان است. با داده‌های خیالی آزمایش کنید، محدودیت‌های پیش‌نمایش را در [راهنمای Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)بررسی کنید و از این پیش‌نمایش برای بارهای کاری عملیاتی استفاده نکنید.

برای مسیر SDK، به نمونهٔ قابل‌اجرا‌ی [عاملِ مبتنی بر پرامپت با harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)مراجعه کنید. این نمونه عاملی با نامی منحصربه‌فرد ایجاد می‌کند، آن را از طریق یک نقطهٔ پایانی Responses در محدودهٔ عامل فراخوانی می‌کند و گفت‌وگو و عامل را حذف می‌کند.

## وقتی به کد خودتان نیاز دارید، عامل میزبانی‌شده را انتخاب کنید

عامل میزبانی‌شده مسیر استقرار متفاوتی دارد: شما کد برنامه و چارچوب را ارائه می‌کنید و Foundry سرویس حاصل را اجرا می‌کند. استقرار به مجوزهای اضافی پروژه و راه‌اندازی سرویس نیاز دارد؛ تعریف یک عاملِ مبتنی بر پرامپت یا یک `ResponsesHostServer` به‌تنهایی کد را مستقر نمی‌کند.

از [راهنمای شروع سریع عامل میزبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) و [نمونهٔ Responses از Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)فعلی پیروی کنید. این راهنما مجوزهای پروژه، پیش‌نیازهای مدل و ردیابی، استقرار، فراخوانی و پاک‌سازی را توضیح می‌دهد. برای آشنایی با تفاوت عامل‌های چارچوب محلی و عامل‌های مستقرشده، به [درس ۱۶](../16-deploying-scalable-agents/README.md).

## مراجعه کنید.

اگر دیگر به عامل آزمایشی‌ای که ایجاد کرده‌اید نیاز ندارید، فقط همان را حذف کنید. اگر پروژهٔ مشترک و استقرار مدل را درس‌ها یا یادگیرندگان دیگر استفاده می‌کنند، آن‌ها را نگه دارید. نمونهٔ SDK harness نسخه و گفت‌وگویی را که ایجاد کرده است به‌طور خودکار حذف می‌کند.

## مطالعهٔ بیشتر

- [ایجاد یک عاملِ مبتنی بر پرامپت](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [عامل‌های مبتنی بر پرامپت در Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [استفاده از Microsoft Copilot harness با عامل‌های مبتنی بر پرامپت (پیش‌نمایش)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [استقرار یک عامل میزبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [کنترل دسترسی مبتنی بر نقش در Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->