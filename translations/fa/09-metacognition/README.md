[![طراحی چندعاملی](../../../translated_images/fa/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(برای تماشای ویدئوی این درس، روی تصویر بالا کلیک کنید)_
# فراشناخت در عامل‌های هوش مصنوعی

## مقدمه

[دفترچه یادداشت پایتون](./code_samples/09-python-agent-framework.ipynb) در یک پروژه Foundry با استفاده از ورود به سیستم CLI شما اجرا می‌شود. [راه‌اندازی دوره](../00-course-setup/README.md#verify-your-setup) را دنبال کنید؛ کلید API که در نمونه‌ای جداگانه در ادامه نشان داده شده، برای دفترچه یادداشت لازم نیست.

به درس فراشناخت در عامل‌های هوش مصنوعی خوش آمدید! این فصل برای مبتدیانی طراحی شده است که کنجکاوند بدانند عامل‌های هوش مصنوعی چگونه می‌توانند درباره فرایندهای فکری خودشان فکر کنند. در پایان این درس، مفاهیم کلیدی را درک خواهید کرد و نمونه‌های کاربردی‌ای در اختیار خواهید داشت تا فراشناخت را در طراحی عامل هوش مصنوعی به کار ببرید.

## اهداف یادگیری

پس از گذراندن این درس، می‌توانید:

1. پیامدهای حلقه‌های استدلال را در تعریف عامل‌ها درک کنید.
2. از تکنیک‌های برنامه‌ریزی و ارزیابی برای کمک به عامل‌های خوداصلاح‌گر استفاده کنید.
3. عامل‌هایی بسازید که بتوانند کد را دست‌کاری کنند تا وظایف را انجام دهند.

## آشنایی با فراشناخت

فراشناخت به فرایندهای شناختی مرتبه‌بالا اشاره دارد که شامل فکر کردن درباره فرایندهای فکری خود فرد می‌شود. برای عامل‌های هوش مصنوعی، این به معنای توانایی ارزیابی و تنظیم اقدامات بر اساس خودآگاهی و تجربه‌های گذشته است. فراشناخت یا «فکر کردن درباره فکر کردن»، مفهومی مهم در توسعه سامانه‌های هوش مصنوعی عاملیت‌محور است. این مفهوم به آگاهی سامانه‌های هوش مصنوعی از فرایندهای درونی خود و توانایی پایش، تنظیم و سازگار کردن رفتارشان بر همان اساس مربوط می‌شود. درست همان‌طور که ما هنگام درک حال‌وهوای جمع یا بررسی یک مسئله چنین می‌کنیم. این خودآگاهی می‌تواند به سامانه‌های هوش مصنوعی کمک کند تصمیم‌های بهتری بگیرند، خطاها را شناسایی کنند و عملکرد خود را در گذر زمان بهبود دهند؛ و بار دیگر به آزمون تورینگ و بحث درباره اینکه آیا هوش مصنوعی قرار است کنترل را به دست بگیرد، پیوند می‌خورد.

در زمینه سامانه‌های هوش مصنوعی عاملیت‌محور، فراشناخت می‌تواند به رفع چندین چالش کمک کند، از جمله:
- شفافیت: اطمینان از اینکه سامانه‌های هوش مصنوعی می‌توانند استدلال‌ها و تصمیم‌های خود را توضیح دهند.
- استدلال: تقویت توانایی سامانه‌های هوش مصنوعی برای ترکیب اطلاعات و گرفتن تصمیم‌های سنجیده.
- سازگاری: فراهم کردن امکان سازگار شدن سامانه‌های هوش مصنوعی با محیط‌های جدید و شرایط متغیر.
- ادراک: بهبود دقت سامانه‌های هوش مصنوعی در تشخیص و تفسیر داده‌های محیط پیرامونشان.

### فراشناخت چیست؟

فراشناخت یا «فکر کردن درباره فکر کردن»، فرایندی شناختی مرتبه‌بالا است که شامل خودآگاهی و خودتنظیمی فرایندهای شناختی فرد می‌شود. در حوزه هوش مصنوعی، فراشناخت به عامل‌ها امکان می‌دهد راهبردها و اقدامات خود را ارزیابی و با شرایط سازگار کنند؛ در نتیجه توانایی‌های حل مسئله و تصمیم‌گیری آن‌ها بهبود می‌یابد. با درک فراشناخت می‌توانید عامل‌های هوش مصنوعی‌ای طراحی کنید که نه‌تنها هوشمندتر، بلکه سازگارتر و کارآمدتر نیز باشند. در فراشناخت واقعی، هوش مصنوعی را می‌بینید که صریحاً درباره استدلال خودش استدلال می‌کند.

نمونه: «پروازهای ارزان‌تر را در اولویت قرار دادم، چون… شاید پروازهای مستقیم را از دست بدهم، پس بگذار دوباره بررسی کنم.»
ثبت اینکه چرا یا چگونه مسیر مشخصی را انتخاب کرده است.
- توجه به اینکه چون بیش از حد به ترجیحات کاربر در دفعه قبل تکیه کرده، اشتباهاتی مرتکب شده است؛ بنابراین راهبرد تصمیم‌گیری‌اش را تغییر می‌دهد، نه اینکه فقط پیشنهاد نهایی را عوض کند.
- تشخیص الگوهایی مانند: «هر وقت می‌بینم کاربر می‌گوید «خیلی شلوغ است»، نباید فقط بعضی جاذبه‌ها را حذف کنم، بلکه باید به این هم فکر کنم که روش انتخاب «جاذبه‌های برتر» من ایراد دارد، اگر همیشه آن‌ها را بر اساس محبوبیت رتبه‌بندی کنم.»

### اهمیت فراشناخت در عامل‌های هوش مصنوعی

فراشناخت به دلایل متعددی نقشی اساسی در طراحی عامل‌های هوش مصنوعی دارد:

![اهمیت فراشناخت](../../../translated_images/fa/importance-of-metacognition.b381afe9aae352f7.webp)

- خوداندیشی: عامل‌ها می‌توانند عملکرد خود را ارزیابی کنند و زمینه‌های بهبود را شناسایی کنند.
- سازگاری‌پذیری: عامل‌ها می‌توانند راهبردهای خود را بر اساس تجربه‌های گذشته و محیط‌های متغیر تغییر دهند.
- اصلاح خطا: عامل‌ها می‌توانند خطاها را به‌طور خودکار تشخیص دهند و اصلاح کنند و به نتایج دقیق‌تری برسند.
- مدیریت منابع: عامل‌ها می‌توانند با برنامه‌ریزی و ارزیابی اقدامات خود، استفاده از منابعی مانند زمان و توان محاسباتی را بهینه کنند.

## مؤلفه‌های یک عامل هوش مصنوعی

پیش از پرداختن به فرایندهای فراشناختی، آشنایی با مؤلفه‌های پایه یک عامل هوش مصنوعی ضروری است. یک عامل هوش مصنوعی معمولاً از این موارد تشکیل می‌شود:

- شخصیت: شخصیت و ویژگی‌های عامل که نحوه تعامل آن با کاربران را تعیین می‌کنند.
- ابزارها: قابلیت‌ها و کارکردهایی که عامل می‌تواند انجام دهد.
- مهارت‌ها: دانش و تخصصی که عامل در اختیار دارد.

این مؤلفه‌ها در کنار هم یک «واحد تخصصی» ایجاد می‌کنند که می‌تواند وظایف مشخصی را انجام دهد.

**نمونه**:
یک عامل سفر را در نظر بگیرید؛ سرویسی که نه‌تنها تعطیلات شما را برنامه‌ریزی می‌کند، بلکه مسیر خود را بر اساس داده‌های بی‌درنگ و تجربه‌های سفر مشتریان در گذشته نیز تنظیم می‌کند.

### نمونه: فراشناخت در یک سرویس عامل سفر

تصور کنید در حال طراحی یک سرویس عامل سفر هستید که با هوش مصنوعی کار می‌کند. این عامل، «عامل سفر»، در برنامه‌ریزی تعطیلات به کاربران کمک می‌کند. برای گنجاندن فراشناخت، عامل سفر باید اقدامات خود را بر اساس خودآگاهی و تجربه‌های گذشته ارزیابی و تنظیم کند. در اینجا می‌بینیم که فراشناخت چه نقشی می‌تواند داشته باشد:

#### وظیفه کنونی

وظیفه کنونی، کمک به کاربر برای برنامه‌ریزی سفری به پاریس است.

#### مراحل انجام وظیفه

1. **جمع‌آوری ترجیحات کاربر**: از کاربر درباره تاریخ‌های سفر، بودجه، علایق (برای مثال، موزه‌ها، غذا، خرید) و هرگونه نیازمندی خاص سؤال کنید.
2. **بازیابی اطلاعات**: گزینه‌های پرواز، محل‌های اقامت، جاذبه‌ها و رستوران‌هایی را پیدا کنید که با ترجیحات کاربر مطابقت دارند.
3. **ارائه پیشنهادها**: برنامه سفری شخصی‌سازی‌شده شامل جزئیات پرواز، رزرو هتل و فعالیت‌های پیشنهادی تهیه کنید.
4. **تنظیم بر اساس بازخورد**: از کاربر درباره پیشنهادها بازخورد بگیرید و تغییرات لازم را اعمال کنید.

#### منابع موردنیاز

- دسترسی به پایگاه‌های داده رزرو پرواز و هتل.
- اطلاعات مربوط به جاذبه‌ها و رستوران‌های پاریس.
- داده‌های بازخورد کاربران از تعامل‌های پیشین.

#### تجربه و خوداندیشی

عامل سفر با استفاده از فراشناخت عملکرد خود را ارزیابی می‌کند و از تجربه‌های گذشته می‌آموزد. برای مثال:

1. **تحلیل بازخورد کاربر**: عامل سفر بازخورد کاربران را بررسی می‌کند تا مشخص کند کدام پیشنهادها مورد استقبال قرار گرفته‌اند و کدام‌یک نه. سپس پیشنهادهای آینده خود را بر همین اساس تنظیم می‌کند.
2. **سازگاری‌پذیری**: اگر کاربری قبلاً گفته باشد از مکان‌های شلوغ خوشش نمی‌آید، عامل سفر در آینده از پیشنهاد دادن مکان‌های گردشگری محبوب در ساعات اوج شلوغی خودداری می‌کند.
3. **اصلاح خطا**: اگر عامل سفر در رزروی قبلی اشتباهی کرده باشد، مثلاً هتلی را پیشنهاد داده باشد که ظرفیتش تکمیل بوده است، یاد می‌گیرد پیش از ارائه پیشنهاد، موجودی را با دقت بیشتری بررسی کند.

#### نمونه کاربردی برای توسعه‌دهندگان

در اینجا نمونه‌ای ساده‌شده از کد عامل سفر را می‌بینید که در آن فراشناخت به کار رفته است:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### چرا فراشناخت اهمیت دارد

- **خوداندیشی**: عامل‌ها می‌توانند عملکرد خود را تحلیل کنند و زمینه‌های بهبود را شناسایی کنند.
- **سازگاری‌پذیری**: عامل‌ها می‌توانند راهبردهای خود را بر اساس بازخورد و شرایط متغیر تغییر دهند.
- **اصلاح خطا**: عامل‌ها می‌توانند به‌طور خودکار خطاها را تشخیص دهند و اصلاح کنند.
- **مدیریت منابع**: عامل‌ها می‌توانند استفاده از منابعی مانند زمان و توان محاسباتی را بهینه کنند.

با گنجاندن فراشناخت، عامل سفر می‌تواند پیشنهادهای سفری شخصی‌سازی‌شده‌تر و دقیق‌تری ارائه کند و تجربه کلی کاربر را بهبود دهد.

---

## ۲. برنامه‌ریزی در عامل‌ها

برنامه‌ریزی یکی از اجزای اساسی رفتار عامل هوش مصنوعی است. این کار شامل مشخص کردن مراحل لازم برای رسیدن به یک هدف، با در نظر گرفتن وضعیت کنونی، منابع و موانع احتمالی می‌شود.

### عناصر برنامه‌ریزی

- **وظیفه کنونی**: وظیفه را به‌روشنی تعریف کنید.
- **مراحل انجام وظیفه**: وظیفه را به گام‌های قابل‌مدیریت تقسیم کنید.
- **منابع موردنیاز**: منابع لازم را شناسایی کنید.
- **تجربه**: برای آگاهی‌بخشی به برنامه‌ریزی از تجربه‌های گذشته استفاده کنید.

**نمونه**:
در ادامه مراحلی آمده است که عامل سفر برای کمک به کاربر در برنامه‌ریزی مؤثر سفرش باید انجام دهد:

### مراحل کار عامل سفر

1. **جمع‌آوری ترجیحات کاربر**
   - از کاربر درباره جزئیات تاریخ‌های سفر، بودجه، علایق و هرگونه نیازمندی خاص سؤال کنید.
   - نمونه‌ها: «چه زمانی قصد سفر دارید؟» «حدود بودجه شما چقدر است؟» «در تعطیلات از چه فعالیت‌هایی لذت می‌برید؟»

2. **بازیابی اطلاعات**
   - بر اساس ترجیحات کاربر، گزینه‌های سفر مرتبط را جست‌وجو کنید.
   - **پروازها**: پروازهای موجود را در محدوده بودجه و تاریخ‌های سفر دلخواه کاربر پیدا کنید.
   - **محل‌های اقامت**: هتل‌ها یا اقامتگاه‌های اجاره‌ای را پیدا کنید که از نظر مکان، قیمت و امکانات با ترجیحات کاربر مطابقت داشته باشند.
   - **جاذبه‌ها و رستوران‌ها**: جاذبه‌ها، فعالیت‌ها و گزینه‌های غذاخوری محبوبی را شناسایی کنید که با علایق کاربر هماهنگ باشند.

3. **ارائه پیشنهادها**
   - اطلاعات بازیابی‌شده را در قالب برنامه سفری شخصی‌سازی‌شده گردآوری کنید.
   - جزئیاتی مانند گزینه‌های پرواز، رزرو هتل و فعالیت‌های پیشنهادی را ارائه دهید و مطمئن شوید که پیشنهادها را با ترجیحات کاربر هماهنگ کرده‌اید.

4. **ارائه برنامه سفر به کاربر**
   - برنامه سفر پیشنهادی را برای بررسی در اختیار کاربر بگذارید.
   - نمونه: «این هم برنامه سفری پیشنهادی برای سفر شما به پاریس. شامل جزئیات پرواز، رزرو هتل و فهرستی از فعالیت‌ها و رستوران‌های پیشنهادی است. نظرتان را به من بگویید!»

5. **دریافت بازخورد**
   - از کاربر درباره برنامه سفر پیشنهادی بازخورد بگیرید.
   - نمونه‌ها: «گزینه‌های پرواز را می‌پسندید؟» «هتل متناسب با نیازهای شماست؟» «فعالیتی هست که بخواهید اضافه یا حذف کنید؟»

6. **تنظیم بر اساس بازخورد**
   - برنامه سفر را بر اساس بازخورد کاربر تغییر دهید.
   - تغییرات لازم را در پیشنهادهای پرواز، محل اقامت و فعالیت‌ها اعمال کنید تا با ترجیحات کاربر هماهنگ‌تر شوند.

7. **تأیید نهایی**
   - برنامه سفر به‌روزشده را برای تأیید نهایی به کاربر ارائه دهید.
   - نمونه: «بر اساس بازخوردتان تغییرات را اعمال کردم. این هم برنامه سفر به‌روزشده. همه‌چیز به نظرتان خوب است؟»

8. **رزرو و تأیید رزروها**
   - پس از تأیید برنامه سفر توسط کاربر، رزرو پروازها، محل‌های اقامت و هر فعالیتی را که از پیش برنامه‌ریزی شده است انجام دهید.
   - جزئیات تأیید را برای کاربر ارسال کنید.

9. **ارائه پشتیبانی مستمر**
   - پیش و در طول سفر، برای کمک به کاربر در صورت نیاز به هرگونه تغییر یا درخواست اضافی در دسترس بمانید.
   - نمونه: «اگر در طول سفر به کمک بیشتری نیاز داشتید، هر زمان خواستید با من تماس بگیرید!»

### نمونه تعامل

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## ۳. سامانه RAG اصلاحی

ابتدا با درک تفاوت بین ابزار RAG و بارگذاری پیش‌دستانه زمینه شروع کنیم.

![RAG در برابر بارگذاری زمینه](../../../translated_images/fa/rag-vs-context.9eae588520c00921.webp)

### تولید تقویت‌شده با بازیابی (RAG)

RAG یک سامانه بازیابی را با یک مدل مولد ترکیب می‌کند. هنگام طرح یک پرس‌وجو، سامانه بازیابی اسناد یا داده‌های مرتبط را از منبعی بیرونی دریافت می‌کند و از این اطلاعات بازیابی‌شده برای تقویت ورودی مدل مولد استفاده می‌شود. این کار به مدل کمک می‌کند پاسخ‌هایی دقیق‌تر و مرتبط‌تر با زمینه تولید کند.

در یک سامانه RAG، عامل اطلاعات مرتبط را از پایگاه دانش بازیابی می‌کند و از آن برای تولید پاسخ‌ها یا اقدام‌های مناسب بهره می‌گیرد.

### رویکرد RAG اصلاحی

رویکرد RAG اصلاحی بر استفاده از تکنیک‌های RAG برای اصلاح خطاها و بهبود دقت عامل‌های هوش مصنوعی تمرکز دارد. این رویکرد شامل موارد زیر است:

1. **تکنیک پرامپت‌دهی**: استفاده از پرامپت‌های مشخص برای راهنمایی عامل در بازیابی اطلاعات مرتبط.
2. **ابزار**: پیاده‌سازی الگوریتم‌ها و سازوکارهایی که عامل را قادر می‌سازند ارتباط اطلاعات بازیابی‌شده را ارزیابی و پاسخ‌های دقیقی تولید کند.
3. **ارزیابی**: ارزیابی مستمر عملکرد عامل و اعمال تغییرات برای بهبود دقت و کارایی آن.

#### نمونه: RAG اصلاحی در یک عامل جست‌وجو

عامل جست‌وجویی را در نظر بگیرید که برای پاسخ به پرس‌وجوهای کاربران، اطلاعات را از وب بازیابی می‌کند. رویکرد RAG اصلاحی می‌تواند شامل موارد زیر باشد:

1. **تکنیک پرامپت‌دهی**: تنظیم عبارت‌های جست‌وجو بر اساس ورودی کاربر.
2. **ابزار**: استفاده از پردازش زبان طبیعی و الگوریتم‌های یادگیری ماشین برای رتبه‌بندی و پالایش نتایج جست‌وجو.
3. **ارزیابی**: تحلیل بازخورد کاربران برای شناسایی و اصلاح نادرستی‌های اطلاعات بازیابی‌شده.

### RAG اصلاحی در عامل سفر

RAG اصلاحی (تولید تقویت‌شده با بازیابی) توانایی هوش مصنوعی در بازیابی و تولید اطلاعات را افزایش می‌دهد و هم‌زمان نادرستی‌ها را اصلاح می‌کند. بیایید ببینیم عامل سفر چگونه می‌تواند از رویکرد RAG اصلاحی برای ارائه پیشنهادهای سفری دقیق‌تر و مرتبط‌تر استفاده کند.

این رویکرد شامل موارد زیر است:

- **تکنیک پرامپت‌دهی:** استفاده از پرامپت‌های مشخص برای راهنمایی عامل در بازیابی اطلاعات مرتبط.
- **ابزار:** پیاده‌سازی الگوریتم‌ها و سازوکارهایی که عامل را قادر می‌سازند ارتباط اطلاعات بازیابی‌شده را ارزیابی و پاسخ‌های دقیقی تولید کند.
- **ارزیابی:** ارزیابی مستمر عملکرد عامل و اعمال تغییرات برای بهبود دقت و کارایی آن.

#### مراحل پیاده‌سازی RAG اصلاحی در عامل سفر

1. **تعامل اولیه با کاربر**
   - عامل سفر ترجیحات اولیه کاربر، مانند مقصد، تاریخ‌های سفر، بودجه و علایق را جمع‌آوری می‌کند.
   - نمونه:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **بازیابی اطلاعات**
   - عامل سفر اطلاعات مربوط به پروازها، محل‌های اقامت، جاذبه‌ها و رستوران‌ها را بر اساس ترجیحات کاربر بازیابی می‌کند.
   - نمونه:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **تولید پیشنهادهای اولیه**
   - عامل سفر از اطلاعات بازیابی‌شده برای تهیه برنامه سفری شخصی‌سازی‌شده استفاده می‌کند.
   - نمونه:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **جمع‌آوری بازخورد کاربر**
   - عامل سفر از کاربر درباره پیشنهادهای اولیه بازخورد می‌گیرد.
   - نمونه:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **فرایند RAG اصلاحی**
   - **تکنیک پرامپت‌دهی**: عامل سفر بر اساس بازخورد کاربر عبارت‌های جست‌وجوی تازه‌ای تنظیم می‌کند.
     - نمونه:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **ابزار**: عامل سفر از الگوریتم‌هایی برای رتبه‌بندی و پالایش نتایج جست‌وجوی جدید استفاده می‌کند و بر اساس بازخورد کاربر، میزان ارتباط را در اولویت قرار می‌دهد.
     - نمونه:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **ارزیابی**: عامل سفر با تحلیل بازخورد کاربر و اعمال تغییرات لازم، ارتباط و دقت پیشنهادهای خود را پیوسته ارزیابی می‌کند.
     - نمونه:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### نمونه کاربردی

در ادامه نمونه ساده‌شده‌ای از کد پایتون را می‌بینید که رویکرد RAG اصلاحی را در عامل سفر به کار می‌گیرد:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### بارگذاری پیش‌دستانهٔ زمینه

بارگذاری پیش‌دستانهٔ زمینه شامل بارگذاری زمینه یا اطلاعات پیش‌زمینهٔ مرتبط در مدل، پیش از پردازش یک پرس‌وجو است. یعنی مدل از همان ابتدا به این اطلاعات دسترسی دارد و این می‌تواند به آن کمک کند بدون نیاز به بازیابی داده‌های بیشتر در حین فرایند، پاسخ‌هایی آگاهانه‌تر تولید کند.

در ادامه، نمونهٔ ساده‌شده‌ای از چگونگی بارگذاری پیش‌دستانهٔ زمینه برای یک برنامهٔ آژانس مسافرتی در پایتون آمده است:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### توضیح

1. **مقداردهی اولیه (متد `__init__`)**: کلاس `TravelAgent` فرهنگ‌لغتی را از پیش بارگذاری می‌کند که شامل اطلاعاتی دربارهٔ مقصدهای پرطرفدار مانند پاریس، توکیو، نیویورک و سیدنی است. این فرهنگ‌لغت جزئیاتی مانند کشور، واحد پول، زبان و جاذبه‌های اصلی هر مقصد را در بر می‌گیرد.

2. **بازیابی اطلاعات (متد `get_destination_info`)**: هنگامی که کاربری دربارهٔ مقصد مشخصی پرس‌وجو می‌کند، متد `get_destination_info` اطلاعات مرتبط را از فرهنگ‌لغت زمینهٔ ازپیش‌بارگذاری‌شده دریافت می‌کند.

با پیش‌بارگذاری زمینه، برنامهٔ آژانس مسافرتی می‌تواند بدون نیاز به بازیابی این اطلاعات از منبعی خارجی در لحظه، به‌سرعت به پرس‌وجوهای کاربر پاسخ دهد. این کار برنامه را کارآمدتر و پاسخ‌گوتر می‌کند.

### آغاز برنامه‌ریزی با یک هدف، پیش از تکرار

آغاز برنامه‌ریزی با یک هدف یعنی شروع کار با در نظر داشتن یک هدف یا نتیجهٔ موردنظرِ روشن. با تعریف این هدف از همان ابتدا، مدل می‌تواند در سراسر فرایند تکرارشونده از آن به‌عنوان یک اصل راهنما استفاده کند. این کار کمک می‌کند هر تکرار به دستیابی به نتیجهٔ مطلوب نزدیک‌تر شود و فرایند کارآمدتر و متمرکزتر باشد.

در ادامه نمونه‌ای از چگونگی آغاز برنامه‌ریزی سفر با یک هدف، پیش از تکرار، برای یک آژانس مسافرتی در پایتون آمده است:

### سناریو

یک آژانس مسافرتی می‌خواهد برای مشتری خود تعطیلاتی سفارشی برنامه‌ریزی کند. هدف، ایجاد برنامهٔ سفری است که رضایت مشتری را بر اساس ترجیحات و بودجهٔ او به حداکثر برساند.

### مراحل

1. ترجیحات و بودجهٔ مشتری را مشخص کنید.
2. بر اساس این ترجیحات، برنامهٔ اولیه را آغاز کنید.
3. برای بهینه‌سازی رضایت مشتری، برنامه را با تکرار اصلاح کنید.

#### کد پایتون

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### توضیح کد

1. **مقداردهی اولیه (متد `__init__`)**: کلاس `TravelAgent` با فهرستی از مقصدهای احتمالی مقداردهی اولیه می‌شود که هرکدام ویژگی‌هایی مانند نام، هزینه و نوع فعالیت دارند.

2. **آغاز برنامه‌ریزی (متد `bootstrap_plan`)**: این متد بر اساس ترجیحات و بودجهٔ مشتری، یک برنامهٔ سفر اولیه ایجاد می‌کند. متد در فهرست مقصدها پیمایش می‌کند و مقصدهایی را که با ترجیحات مشتری مطابقت دارند و در محدودهٔ بودجه می‌گنجند، به برنامه اضافه می‌کند.

3. **تطبیق ترجیحات (متد `match_preferences`)**: این متد بررسی می‌کند که آیا مقصدی با ترجیحات مشتری مطابقت دارد یا خیر.

4. **تکرار برنامه (متد `iterate_plan`)**: این متد برنامهٔ اولیه را اصلاح می‌کند و می‌کوشد هر مقصد موجود در برنامه را با گزینه‌ای مناسب‌تر جایگزین کند؛ در این فرایند، ترجیحات و محدودیت‌های بودجهٔ مشتری را در نظر می‌گیرد.

5. **محاسبهٔ هزینه (متد `calculate_cost`)**: این متد هزینهٔ کل برنامهٔ فعلی را، از جمله هزینهٔ مقصد احتمالی جدید، محاسبه می‌کند.

#### نمونهٔ کاربرد

- **برنامهٔ اولیه**: آژانس مسافرتی بر اساس ترجیح مشتری برای بازدید از جاذبه‌ها و بودجهٔ ۲۰۰۰ دلاری او، برنامه‌ای اولیه تهیه می‌کند.
- **برنامهٔ اصلاح‌شده**: آژانس مسافرتی با تکرار، برنامه را بر اساس ترجیحات و بودجهٔ مشتری بهینه می‌کند.

آژانس مسافرتی با آغاز برنامه‌ریزی بر پایهٔ هدفی روشن (برای مثال، به حداکثر رساندن رضایت مشتری) و اصلاح برنامه از طریق تکرار، می‌تواند برنامهٔ سفری سفارشی و بهینه برای مشتری تهیه کند. این رویکرد تضمین می‌کند که برنامهٔ سفر از همان ابتدا با ترجیحات و بودجهٔ مشتری هم‌سو باشد و با هر تکرار بهبود پیدا کند.

### بهره‌گیری از LLM برای رتبه‌بندی مجدد و امتیازدهی

مدل‌های زبانی بزرگ (LLMها) را می‌توان برای رتبه‌بندی مجدد و امتیازدهی به کار برد؛ به این صورت که میزان ارتباط و کیفیت اسناد بازیابی‌شده یا پاسخ‌های تولیدشده ارزیابی می‌شود. در ادامه چگونگی کار آن آمده است:

**بازیابی:** مرحلهٔ اولیهٔ بازیابی، مجموعه‌ای از اسناد یا پاسخ‌های نامزد را بر اساس پرس‌وجو دریافت می‌کند.

**رتبه‌بندی مجدد:** LLM این گزینه‌های نامزد را ارزیابی می‌کند و بر اساس ارتباط و کیفیتشان دوباره رتبه‌بندی می‌کند. این مرحله تضمین می‌کند که مرتبط‌ترین و باکیفیت‌ترین اطلاعات در ابتدا ارائه شوند.

**امتیازدهی:** LLM به هر گزینهٔ نامزد امتیازی اختصاص می‌دهد که نشان‌دهندهٔ میزان ارتباط و کیفیت آن است. این کار به انتخاب بهترین پاسخ یا سند برای کاربر کمک می‌کند.

با بهره‌گیری از LLMها برای رتبه‌بندی مجدد و امتیازدهی، سیستم می‌تواند اطلاعات دقیق‌تر و مرتبط‌تری با زمینه ارائه دهد و تجربهٔ کلی کاربر را بهبود بخشد.

در ادامه نمونه‌ای از چگونگی استفادهٔ یک آژانس مسافرتی از مدل زبانی بزرگ (LLM) برای رتبه‌بندی مجدد و امتیازدهی به مقصدهای سفر بر اساس ترجیحات کاربر در پایتون آمده است:

#### سناریو - سفر بر اساس ترجیحات

یک آژانس مسافرتی می‌خواهد بر اساس ترجیحات مشتری، بهترین مقصدهای سفر را به او پیشنهاد دهد. LLM به رتبه‌بندی مجدد و امتیازدهی به مقصدها کمک می‌کند تا مرتبط‌ترین گزینه‌ها ارائه شوند.

#### مراحل:

1. ترجیحات کاربر را جمع‌آوری کنید.
2. فهرستی از مقصدهای احتمالی سفر را بازیابی کنید.
3. از LLM برای رتبه‌بندی مجدد و امتیازدهی به مقصدها بر اساس ترجیحات کاربر استفاده کنید.

در ادامه می‌بینید که چگونه می‌توانید نمونهٔ قبلی را برای استفاده از Azure OpenAI Services به‌روزرسانی کنید:

#### پیش‌نیازها

1. باید اشتراک Azure داشته باشید.
2. یک منبع Azure OpenAI ایجاد کنید و کلید API خود را دریافت کنید.

#### نمونه کد پایتون

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### توضیح کد - Preference Booker

1. **مقداردهی اولیه**: کلاس `TravelAgent` با فهرستی از مقصدهای احتمالی سفر مقداردهی اولیه می‌شود که هرکدام ویژگی‌هایی مانند نام و توضیحات دارند.

2. **دریافت پیشنهادها (متد `get_recommendations`)**: این متد بر اساس ترجیحات کاربر، یک پرامپت برای سرویس Azure OpenAI ایجاد می‌کند و برای دریافت مقصدهای رتبه‌بندی‌شدهٔ مجدد و امتیازدهی‌شده، درخواست HTTP POST را به API مربوط به Azure OpenAI ارسال می‌کند.

3. **تولید پرامپت (متد `generate_prompt`)**: این متد پرامپتی برای Azure OpenAI می‌سازد که شامل ترجیحات کاربر و فهرست مقصدهاست. پرامپت مدل را هدایت می‌کند تا مقصدها را بر اساس ترجیحات ارائه‌شده دوباره رتبه‌بندی و امتیازدهی کند.

4. **فراخوانی API**: از کتابخانهٔ `requests` برای ارسال درخواست HTTP POST به نقطهٔ پایانی API مربوط به Azure OpenAI استفاده می‌شود. پاسخ شامل مقصدهای رتبه‌بندی‌شدهٔ مجدد و امتیازدهی‌شده است.

5. **نمونهٔ کاربرد**: آژانس مسافرتی ترجیحات کاربر (برای مثال، علاقه به بازدید از جاذبه‌ها و فرهنگ‌های متنوع) را جمع‌آوری می‌کند و از سرویس Azure OpenAI برای دریافت پیشنهادهای مقصدهای سفر که رتبه‌بندی مجدد و امتیازدهی شده‌اند، استفاده می‌کند.

حتماً `your_azure_openai_api_key` را با کلید واقعی API مربوط به Azure OpenAI خود و `https://your-endpoint.com/...` را با نشانی اینترنتی واقعی نقطهٔ پایانی استقرار Azure OpenAI خود جایگزین کنید.

با بهره‌گیری از LLM برای رتبه‌بندی مجدد و امتیازدهی، آژانس مسافرتی می‌تواند پیشنهادهای سفر شخصی‌سازی‌شده‌تر و مرتبط‌تری به مشتریان ارائه دهد و تجربهٔ کلی آن‌ها را بهبود بخشد.

### RAG: تکنیک پرامپت‌نویسی در برابر ابزار

تولید افزوده با بازیابی (RAG) می‌تواند هم یک تکنیک پرامپت‌نویسی و هم ابزاری در توسعهٔ عامل‌های هوش مصنوعی باشد. شناخت تفاوت این دو به شما کمک می‌کند در پروژه‌هایتان بهره‌وری بیشتری از RAG داشته باشید.

#### RAG به‌عنوان تکنیک پرامپت‌نویسی

**چیست؟**

- RAG به‌عنوان یک تکنیک پرامپت‌نویسی، شامل تدوین پرس‌وجوها یا پرامپت‌های مشخص برای هدایت بازیابی اطلاعات مرتبط از پیکره‌ای بزرگ یا پایگاه داده است. سپس از این اطلاعات برای تولید پاسخ‌ها یا انجام اقدامات استفاده می‌شود.

**چگونه کار می‌کند:**

1. **تدوین پرامپت‌ها**: بر اساس وظیفهٔ موردنظر یا ورودی کاربر، پرامپت‌ها یا پرس‌وجوهایی با ساختار مناسب ایجاد کنید.
2. **بازیابی اطلاعات**: از پرامپت‌ها برای جست‌وجوی داده‌های مرتبط در پایگاه دانش یا مجموعه‌داده‌ای موجود استفاده کنید.
3. **تولید پاسخ**: اطلاعات بازیابی‌شده را با مدل‌های هوش مصنوعی مولد ترکیب کنید تا پاسخی جامع و منسجم تولید شود.

**نمونه در آژانس مسافرتی**:

- ورودی کاربر: «می‌خواهم از موزه‌های پاریس دیدن کنم.»
- پرامپت: «موزه‌های برتر پاریس را پیدا کن.»
- اطلاعات بازیابی‌شده: جزئیاتی دربارهٔ موزهٔ لوور، موزهٔ اورسی و غیره.
- پاسخ تولیدشده: «در ادامه چند موزهٔ برتر پاریس آمده است: موزهٔ لوور، موزهٔ اورسی و مرکز پمپیدو.»

#### RAG به‌عنوان ابزار

**چیست؟**

- RAG به‌عنوان ابزار، سیستمی یکپارچه است که فرایند بازیابی و تولید را خودکار می‌کند و به توسعه‌دهندگان امکان می‌دهد بدون تدوین دستی پرامپت برای هر پرس‌وجو، قابلیت‌های پیچیدهٔ هوش مصنوعی را آسان‌تر پیاده‌سازی کنند.

**چگونه کار می‌کند:**

1. **یکپارچه‌سازی**: RAG را در معماری عامل هوش مصنوعی جای دهید تا بتواند وظایف بازیابی و تولید را به‌طور خودکار انجام دهد.
2. **خودکارسازی**: این ابزار کل فرایند را، از دریافت ورودی کاربر تا تولید پاسخ نهایی، بدون نیاز به پرامپت‌های صریح برای هر مرحله مدیریت می‌کند.
3. **کارایی**: این ابزار با ساده‌سازی فرایند بازیابی و تولید، عملکرد عامل را بهبود می‌دهد و پاسخ‌گویی سریع‌تر و دقیق‌تر را ممکن می‌سازد.

**نمونه در آژانس مسافرتی**:

- ورودی کاربر: «می‌خواهم از موزه‌های پاریس دیدن کنم.»
- ابزار RAG: اطلاعات مربوط به موزه‌ها را به‌طور خودکار بازیابی و پاسخی تولید می‌کند.
- پاسخ تولیدشده: «در ادامه چند موزهٔ برتر پاریس آمده است: موزهٔ لوور، موزهٔ اورسی و مرکز پمپیدو.»

### مقایسه

| جنبه                  | تکنیک پرامپت‌نویسی                                        | ابزار                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **دستی در برابر خودکار**| تدوین دستی پرامپت‌ها برای هر پرس‌وجو.               | فرایند خودکار بازیابی و تولید.       |
| **کنترل**            | کنترل بیشتری بر فرایند بازیابی فراهم می‌کند.             | بازیابی و تولید را ساده و خودکار می‌کند.|
| **انعطاف‌پذیری**        | امکان استفاده از پرامپت‌های سفارشی متناسب با نیازهای خاص را فراهم می‌کند.      | برای پیاده‌سازی‌های بزرگ‌مقیاس کارآمدتر است.       |
| **پیچیدگی**         | به تدوین و اصلاح پرامپت‌ها نیاز دارد.                  | ادغام آن در معماری عامل هوش مصنوعی آسان‌تر است. |

### نمونه‌های کاربردی

**نمونهٔ تکنیک پرامپت‌نویسی:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**نمونهٔ ابزار:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### ارزیابی میزان ارتباط

ارزیابی میزان ارتباط، جنبه‌ای اساسی از عملکرد عامل هوش مصنوعی است. این کار تضمین می‌کند اطلاعاتی که عامل بازیابی و تولید می‌کند، برای کاربر مناسب، دقیق و مفید باشند. بیایید روش‌های ارزیابی میزان ارتباط در عامل‌های هوش مصنوعی را، همراه با نمونه‌ها و تکنیک‌های کاربردی، بررسی کنیم.

#### مفاهیم کلیدی در ارزیابی میزان ارتباط

1. **آگاهی از زمینه**:
   - عامل باید زمینهٔ پرس‌وجوی کاربر را درک کند تا اطلاعات مرتبط را بازیابی و تولید کند.
   - نمونه: اگر کاربری دربارهٔ «بهترین رستوران‌های پاریس» بپرسد، عامل باید ترجیحات کاربر، مانند نوع غذا و بودجه، را در نظر بگیرد.

2. **دقت**:
   - اطلاعاتی که عامل ارائه می‌دهد باید از نظر واقعیت درست و به‌روز باشد.
   - نمونه: پیشنهاد رستوران‌هایی که اکنون باز هستند و نقدهای خوبی دارند، به‌جای گزینه‌های منسوخ یا تعطیل‌شده.

3. **قصد کاربر**:
   - عامل باید قصد کاربر را از پشت پرس‌وجو استنباط کند تا مرتبط‌ترین اطلاعات را ارائه دهد.
   - نمونه: اگر کاربری دربارهٔ «هتل‌های مقرون‌به‌صرفه» بپرسد، عامل باید گزینه‌های ارزان‌قیمت را در اولویت قرار دهد.

4. **چرخهٔ بازخورد**:
   - جمع‌آوری و تحلیل مداوم بازخورد کاربران به عامل کمک می‌کند فرایند ارزیابی میزان ارتباط را بهبود دهد.
   - نمونه: به‌کارگیری امتیازها و بازخوردهای کاربران دربارهٔ پیشنهادهای قبلی برای بهبود پاسخ‌های آینده.

#### تکنیک‌های کاربردی برای ارزیابی میزان ارتباط

1. **امتیازدهی ارتباط**:
   - بر اساس میزان انطباق هر مورد بازیابی‌شده با پرس‌وجو و ترجیحات کاربر، به آن امتیاز ارتباط بدهید.
   - نمونه:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **پالایش و رتبه‌بندی**:
   - موارد نامرتبط را کنار بگذارید و موارد باقی‌مانده را بر اساس امتیاز ارتباطشان رتبه‌بندی کنید.
   - نمونه:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **پردازش زبان طبیعی (NLP)**:
   - برای درک پرس‌وجوی کاربر و بازیابی اطلاعات مرتبط، از تکنیک‌های NLP استفاده کنید.
   - نمونه:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **یکپارچه‌سازی بازخورد کاربر**:
   - بازخورد کاربران دربارهٔ پیشنهادهای ارائه‌شده را جمع‌آوری کنید و برای تنظیم ارزیابی‌های ارتباط در آینده از آن بهره بگیرید.
   - نمونه:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### نمونه: ارزیابی میزان ارتباط در آژانس مسافرتی

در ادامه نمونه‌ای کاربردی از چگونگی ارزیابی میزان ارتباط پیشنهادهای سفر توسط آژانس مسافرتی آمده است:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### جست‌وجو بر اساس قصد

جست‌وجو بر اساس قصد شامل درک و تفسیر هدف یا مقصود نهفته در پسِ پرس‌وجوی کاربر است تا مرتبط‌ترین و مفیدترین اطلاعات بازیابی و تولید شوند. این رویکرد فراتر از تطبیق صرف کلمات کلیدی می‌رود و بر درک نیازهای واقعی و زمینهٔ کاربر تمرکز می‌کند.

#### مفاهیم کلیدی در جست‌وجو بر اساس قصد

1. **درک قصد کاربر**:
   - قصد کاربر را می‌توان به سه نوع اصلی اطلاعاتی، ناوبری و تراکنشی دسته‌بندی کرد.
     - **قصد اطلاعاتی**: کاربر در پی کسب اطلاعات دربارهٔ موضوعی است (برای مثال، «بهترین موزه‌های پاریس کدام‌اند؟»).
     - **قصد ناوبری**: کاربر می‌خواهد به وب‌سایت یا صفحه‌ای خاص برود (برای مثال، «وب‌سایت رسمی موزهٔ لوور»).
     - **قصد تراکنشی**: کاربر قصد انجام تراکنشی مانند رزرو پرواز یا خرید را دارد (برای مثال، «رزرو پرواز به پاریس»).

2. **آگاهی از زمینه**:
   - تحلیل زمینهٔ پرس‌وجوی کاربر به شناسایی دقیق قصد او کمک می‌کند. این کار شامل در نظر گرفتن تعاملات قبلی، ترجیحات کاربر و جزئیات مشخص پرس‌وجوی فعلی است.

3. **پردازش زبان طبیعی (NLP)**:
   - برای درک و تفسیر پرس‌وجوهای زبانی طبیعیِ کاربران، از تکنیک‌های NLP استفاده می‌شود. این کار شامل وظایفی مانند تشخیص موجودیت، تحلیل احساسات و تجزیهٔ پرس‌وجو است.

4. **شخصی‌سازی**:
   - شخصی‌سازی نتایج جست‌وجو بر اساس سابقه، ترجیحات و بازخورد کاربر، میزان ارتباط اطلاعات بازیابی‌شده را افزایش می‌دهد.

#### نمونهٔ کاربردی: جست‌وجو بر اساس قصد در آژانس مسافرتی

آژانس مسافرتی را به‌عنوان نمونه در نظر بگیریم تا ببینیم جست‌وجو بر اساس قصد چگونه پیاده‌سازی می‌شود.

1. **گردآوری ترجیحات کاربر**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **درک قصد کاربر**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **آگاهی از زمینه**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **جست‌وجو و شخصی‌سازی نتایج**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **نمونه کاربرد**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## ۴. تولید کد به‌عنوان یک ابزار

عامل‌های تولیدکنندهٔ کد از مدل‌های هوش مصنوعی برای نوشتن و اجرای کد استفاده می‌کنند و با حل مسائل پیچیده و خودکارسازی وظایف، به انجام کارها می‌پردازند.

### عامل‌های تولیدکنندهٔ کد

عامل‌های تولیدکنندهٔ کد از مدل‌های هوش مصنوعی مولد برای نوشتن و اجرای کد استفاده می‌کنند. این عامل‌ها می‌توانند با تولید و اجرای کد به زبان‌های برنامه‌نویسی مختلف، مسائل پیچیده را حل کنند، وظایف را خودکارسازی کنند و بینش‌های ارزشمندی ارائه دهند.

#### کاربردهای عملی

1. **تولید خودکار کد**: تولید قطعه‌کد برای کارهای مشخص، مانند تحلیل داده، خزش وب یا یادگیری ماشین.
2. **SQL به‌عنوان RAG**: استفاده از پرس‌وجوهای SQL برای بازیابی و دست‌کاری داده‌ها از پایگاه‌های داده.
3. **حل مسئله**: ایجاد و اجرای کد برای حل مسائل مشخص، مانند بهینه‌سازی الگوریتم‌ها یا تحلیل داده‌ها.

#### نمونه: عامل تولیدکنندهٔ کد برای تحلیل داده

تصور کنید در حال طراحی یک عامل تولیدکنندهٔ کد هستید. این عامل ممکن است به این شکل کار کند:

1. **وظیفه**: تحلیل یک مجموعه‌داده برای شناسایی روندها و الگوها.
2. **مراحل**:
   - بارگذاری مجموعه‌داده در یک ابزار تحلیل داده.
   - تولید پرس‌وجوهای SQL برای فیلتر و تجمیع داده‌ها.
   - اجرای پرس‌وجوها و بازیابی نتایج.
   - استفاده از نتایج برای تولید مصورسازی‌ها و بینش‌ها.
3. **منابع موردنیاز**: دسترسی به مجموعه‌داده، ابزارهای تحلیل داده و قابلیت‌های SQL.
4. **تجربه**: استفاده از نتایج تحلیل‌های گذشته برای بهبود دقت و ارتباط تحلیل‌های آینده.

### نمونه: عامل تولیدکنندهٔ کد برای آژانس مسافرتی

در این نمونه، عاملی تولیدکنندهٔ کد به نام Travel Agent طراحی می‌کنیم تا با تولید و اجرای کد، به کاربران در برنامه‌ریزی سفرشان کمک کند. این عامل می‌تواند با استفاده از هوش مصنوعی مولد، وظایفی مانند دریافت گزینه‌های سفر، فیلترکردن نتایج و گردآوری برنامهٔ سفر را انجام دهد.

#### نمای کلی عامل تولیدکنندهٔ کد

1. **گردآوری ترجیحات کاربر**: ورودی‌های کاربر، مانند مقصد، تاریخ‌های سفر، بودجه و علایق را جمع‌آوری می‌کند.
2. **تولید کد برای دریافت داده‌ها**: قطعه‌کدهایی برای بازیابی داده‌های پروازها، هتل‌ها و جاذبه‌ها تولید می‌کند.
3. **اجرای کد تولیدشده**: کد تولیدشده را برای دریافت اطلاعات بلادرنگ اجرا می‌کند.
4. **تولید برنامهٔ سفر**: داده‌های دریافت‌شده را در قالب یک برنامهٔ سفر شخصی‌سازی‌شده گردآوری می‌کند.
5. **تنظیم بر اساس بازخورد**: بازخورد کاربر را دریافت می‌کند و در صورت لزوم کد را دوباره تولید می‌کند تا نتایج را بهبود دهد.

#### پیاده‌سازی گام‌به‌گام

1. **گردآوری ترجیحات کاربر**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **تولید کد برای دریافت داده‌ها**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **اجرای کد تولیدشده**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **تولید برنامهٔ سفر**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **تنظیم بر اساس بازخورد**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### بهره‌گیری از آگاهی محیطی و استدلال

استفاده از طرح‌وارهٔ جدول می‌تواند با بهره‌گیری از آگاهی محیطی و استدلال، فرایند تولید پرس‌وجو را به‌طور چشمگیری بهبود دهد.

در ادامه نمونه‌ای از چگونگی انجام این کار آمده است:

1. **درک طرح‌واره**: سیستم طرح‌وارهٔ جدول را درک می‌کند و از این اطلاعات برای زمینه‌مندکردن تولید پرس‌وجو استفاده می‌کند.
2. **تنظیم بر اساس بازخورد**: سیستم ترجیحات کاربر را بر اساس بازخورد تنظیم می‌کند و دربارهٔ فیلدهایی از طرح‌واره که باید به‌روزرسانی شوند استدلال می‌کند.
3. **تولید و اجرای پرس‌وجوها**: سیستم بر اساس ترجیحات جدید، پرس‌وجوهایی را برای دریافت داده‌های به‌روزشدهٔ پرواز و هتل تولید و اجرا می‌کند.

در ادامه نمونهٔ به‌روزشده‌ای از کد Python آمده است که این مفاهیم را در بر می‌گیرد:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### توضیح - رزرو بر اساس بازخورد

1. **آگاهی از طرح‌واره**: واژه‌نامهٔ `schema` مشخص می‌کند که ترجیحات چگونه باید بر اساس بازخورد تنظیم شوند. این واژه‌نامه شامل فیلدهایی مانند `favorites` و `avoid` به‌همراه تنظیمات متناظر آن‌هاست.
2. **تنظیم ترجیحات (روش `adjust_based_on_feedback`)**: این روش ترجیحات را بر اساس بازخورد کاربر و طرح‌واره تنظیم می‌کند.
3. **تنظیمات مبتنی بر محیط (روش `adjust_based_on_environment`)**: این روش تنظیمات را بر اساس طرح‌واره و بازخورد سفارشی می‌کند.
4. **تولید و اجرای پرس‌وجوها**: سیستم کدی برای دریافت داده‌های به‌روزشدهٔ پرواز و هتل بر اساس ترجیحات تنظیم‌شده تولید می‌کند و اجرای این پرس‌وجوها را شبیه‌سازی می‌کند.
5. **تولید برنامهٔ سفر**: سیستم بر اساس داده‌های جدید پرواز، هتل و جاذبه‌ها، برنامهٔ سفر به‌روزشده‌ای ایجاد می‌کند.

با آگاه‌کردن سیستم از محیط و واداشتن آن به استدلال بر اساس طرح‌واره، می‌توان پرس‌وجوهای دقیق‌تر و مرتبط‌تری تولید کرد که به توصیه‌های بهتر برای سفر و تجربه‌ای شخصی‌سازی‌شده‌تر برای کاربر می‌انجامد.

### استفاده از SQL به‌عنوان روشی برای تولید تقویت‌شده با بازیابی (RAG)

SQL (زبان پرس‌وجوی ساخت‌یافته) ابزاری قدرتمند برای تعامل با پایگاه‌های داده است. وقتی SQL به‌عنوان بخشی از رویکرد تولید تقویت‌شده با بازیابی (RAG) به کار می‌رود، می‌تواند داده‌های مرتبط را از پایگاه‌های داده بازیابی کند تا پاسخ‌ها یا کنش‌های عامل‌های هوش مصنوعی را آگاهانه‌تر تولید کند. بیایید بررسی کنیم که SQL چگونه می‌تواند در زمینهٔ Travel Agent به‌عنوان روشی برای RAG استفاده شود.

#### مفاهیم کلیدی

1. **تعامل با پایگاه داده**:
   - SQL برای پرس‌وجو از پایگاه‌های داده، بازیابی اطلاعات مرتبط و دست‌کاری داده‌ها به کار می‌رود.
   - نمونه: دریافت جزئیات پروازها، اطلاعات هتل‌ها و جاذبه‌ها از یک پایگاه دادهٔ سفر.

2. **یکپارچه‌سازی با RAG**:
   - پرس‌وجوهای SQL بر اساس ورودی و ترجیحات کاربر تولید می‌شوند.
   - سپس از داده‌های بازیابی‌شده برای تولید توصیه‌ها یا کنش‌های شخصی‌سازی‌شده استفاده می‌شود.

3. **تولید پویای پرس‌وجو**:
   - عامل هوش مصنوعی پرس‌وجوهای پویای SQL را بر اساس زمینه و نیازهای کاربر تولید می‌کند.
   - نمونه: سفارشی‌کردن پرس‌وجوهای SQL برای فیلترکردن نتایج بر اساس بودجه، تاریخ‌ها و علایق.

#### کاربردها

- **تولید خودکار کد**: تولید قطعه‌کد برای کارهای مشخص.
- **SQL به‌عنوان RAG**: استفاده از پرس‌وجوهای SQL برای دست‌کاری داده‌ها.
- **حل مسئله**: ایجاد و اجرای کد برای حل مسائل.

**نمونه**:
یک عامل تحلیل داده:

1. **وظیفه**: تحلیل یک مجموعه‌داده برای یافتن روندها.
2. **مراحل**:
   - بارگذاری مجموعه‌داده.
   - تولید پرس‌وجوهای SQL برای فیلترکردن داده‌ها.
   - اجرای پرس‌وجوها و بازیابی نتایج.
   - تولید مصورسازی‌ها و بینش‌ها.
3. **منابع**: دسترسی به مجموعه‌داده، قابلیت‌های SQL.
4. **تجربه**: استفاده از نتایج گذشته برای بهبود تحلیل‌های آینده.

#### نمونهٔ عملی: استفاده از SQL در Travel Agent

1. **گردآوری ترجیحات کاربر**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **تولید پرس‌وجوهای SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **اجرای پرس‌وجوهای SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **تولید توصیه‌ها**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### نمونه‌هایی از پرس‌وجوهای SQL

1. **پرس‌وجوی پرواز**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **پرس‌وجوی هتل**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **پرس‌وجوی جاذبه**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

با بهره‌گیری از SQL به‌عنوان بخشی از روش تولید تقویت‌شده با بازیابی (RAG)، عامل‌های هوش مصنوعی مانند Travel Agent می‌توانند به‌صورت پویا داده‌های مرتبط را بازیابی و به‌کار گیرند تا توصیه‌هایی دقیق و شخصی‌سازی‌شده ارائه دهند.

### نمونه‌ای از فراشناخت

برای نمایش پیاده‌سازی فراشناخت، بیایید عاملی ساده بسازیم که هنگام حل مسئله *فرایند تصمیم‌گیری خود را بازاندیشی می‌کند*. در این نمونه، سیستمی می‌سازیم که در آن عامل می‌کوشد انتخاب هتل را بهینه کند، اما سپس استدلال خود را ارزیابی می‌کند و هنگام بروز خطا یا انتخاب‌های غیربهینه، راهبردش را تغییر می‌دهد.

این کار را با نمونه‌ای ساده شبیه‌سازی می‌کنیم که در آن عامل هتل‌ها را بر اساس ترکیبی از قیمت و کیفیت انتخاب می‌کند، اما دربارهٔ تصمیم‌هایش «بازاندیشی» می‌کند و بر همان اساس تنظیمات لازم را انجام می‌دهد.

#### چگونگی نمایش فراشناخت در این نمونه:

1. **تصمیم اولیه**: عامل ارزان‌ترین هتل را انتخاب می‌کند، بی‌آنکه تأثیر کیفیت را درک کند.
2. **بازاندیشی و ارزیابی**: پس از انتخاب اولیه، عامل با استفاده از بازخورد کاربر بررسی می‌کند که آیا هتل انتخابی «نامناسب» است یا نه. اگر متوجه شود کیفیت هتل بیش از حد پایین بوده، دربارهٔ استدلال خود بازاندیشی می‌کند.
3. **تنظیم راهبرد**: عامل بر اساس بازاندیشی خود، راهبردش را از «ارزان‌ترین» به «بالاترین کیفیت» تغییر می‌دهد و بدین‌ترتیب فرایند تصمیم‌گیری خود را در تکرارهای آینده بهبود می‌بخشد.

در ادامه نمونه‌ای آمده است:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### توانایی‌های فراشناختی عامل‌ها

نکتهٔ کلیدی در اینجا توانایی عامل برای انجام این کارهاست:
- ارزیابی انتخاب‌های پیشین و فرایند تصمیم‌گیری خود.
- تنظیم راهبرد خود بر اساس آن بازاندیشی؛ یعنی به‌کارگیری فراشناخت.

این شکل ساده‌ای از فراشناخت است که در آن سیستم می‌تواند فرایند استدلال خود را بر اساس بازخورد درونی تنظیم کند.

### نتیجه‌گیری

فراشناخت ابزاری قدرتمند است که می‌تواند قابلیت‌های عامل‌های هوش مصنوعی را به‌طور چشمگیری ارتقا دهد. با گنجاندن فرایندهای فراشناختی، می‌توانید عامل‌هایی هوشمندتر، سازگارتر و کارآمدتر طراحی کنید. برای آشنایی بیشتر با دنیای شگفت‌انگیز فراشناخت در عامل‌های هوش مصنوعی، از منابع تکمیلی استفاده کنید.

### پرسش‌های بیشتری دربارهٔ الگوی طراحی فراشناخت دارید؟

به [دیسکورد Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگران در حال یادگیری آشنا شوید، در ساعات مشاوره شرکت کنید و پاسخ پرسش‌هایتان دربارهٔ عامل‌های هوش مصنوعی را دریافت کنید.

## درس قبلی

[الگوی طراحی چندعاملی](../08-multi-agent/README.md)

## درس بعدی

[عامل‌های هوش مصنوعی در محیط عملیاتی](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->