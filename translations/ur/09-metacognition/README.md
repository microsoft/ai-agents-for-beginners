[![ملٹی ایجنٹ ڈیزائن](../../../translated_images/ur/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_
# AI ایجنٹس میں مابعد ادراک

## تعارف

یہ [Python نوٹ بک](./code_samples/09-python-agent-framework.ipynb) آپ کے CLI سائن اِن کے ساتھ Foundry پروجیکٹ میں چلتی ہے۔ [کورس کی ترتیب](../00-course-setup/README.md#verify-your-setup)؛ نیچے ایک الگ مثال میں دکھائی گئی API key نوٹ بک کے لیے درکار نہیں ہے۔

AI ایجنٹس میں مابعد ادراک کے سبق میں خوش آمدید! یہ باب اُن مبتدیوں کے لیے تیار کیا گیا ہے جو جاننا چاہتے ہیں کہ AI ایجنٹس اپنے سوچنے کے عمل کے بارے میں کیسے سوچ سکتے ہیں۔ اس سبق کے اختتام تک آپ اہم تصورات سمجھ چکے ہوں گے اور AI ایجنٹس کے ڈیزائن میں مابعد ادراک استعمال کرنے کے لیے عملی مثالوں سے لیس ہوں گے۔

## سیکھنے کے اہداف

اس سبق کو مکمل کرنے کے بعد آپ یہ کر سکیں گے:

1. ایجنٹ کی تعریفوں میں استدلالی چکروں کے مضمرات سمجھنا۔
2. خود اصلاح کرنے والے ایجنٹس کی مدد کے لیے منصوبہ بندی اور جائزے کی تکنیکیں استعمال کرنا۔
3. اپنے ایسے ایجنٹس بنانا جو کام انجام دینے کے لیے کوڈ میں ردوبدل کر سکیں۔

## مابعد ادراک کا تعارف

مابعد ادراک سے مراد اعلیٰ درجے کے ادراکی عمل ہیں جن میں اپنی سوچ کے بارے میں سوچنا شامل ہوتا ہے۔ AI ایجنٹس کے لیے اس کا مطلب ہے کہ وہ خود آگاہی اور ماضی کے تجربات کی بنیاد پر اپنے اعمال کا جائزہ لے سکیں اور انہیں تبدیل کر سکیں۔ مابعد ادراک، یا «سوچ کے بارے میں سوچنا»، ایجنٹی AI نظاموں کی تیاری کا ایک اہم تصور ہے۔ اس میں AI نظاموں کا اپنے اندرونی عمل سے آگاہ ہونا اور اس کے مطابق اپنے رویے کی نگرانی، ضابطہ بندی اور موافقت کرنا شامل ہے۔ بالکل اسی طرح جیسے ہم ماحول کو بھانپتے ہیں یا کسی مسئلے پر غور کرتے ہیں۔ یہ خود آگاہی AI نظاموں کو بہتر فیصلے کرنے، غلطیوں کی نشاندہی کرنے اور وقت کے ساتھ اپنی کارکردگی بہتر بنانے میں مدد دے سکتی ہے—اور یوں ایک بار پھر ٹیورنگ ٹیسٹ اور اس بحث سے تعلق جوڑتی ہے کہ آیا AI انسانوں پر غالب آ جائے گا۔

ایجنٹی AI نظاموں کے تناظر میں، مابعد ادراک کئی چیلنجز سے نمٹنے میں مدد دے سکتا ہے، مثلاً:
- شفافیت: اس بات کو یقینی بنانا کہ AI نظام اپنے استدلال اور فیصلوں کی وضاحت کر سکیں۔
- استدلال: معلومات کو یکجا کرنے اور معقول فیصلے کرنے کی AI نظاموں کی صلاحیت کو بہتر بنانا۔
- موافقت: AI نظاموں کو نئے ماحول اور بدلتے حالات کے مطابق ڈھلنے دینا۔
- ادراک: اپنے ماحول سے حاصل کردہ ڈیٹا کو پہچاننے اور اس کی تشریح کرنے میں AI نظاموں کی درستگی بہتر بنانا۔

### مابعد ادراک کیا ہے؟

مابعد ادراک، یا «سوچ کے بارے میں سوچنا»، ایک اعلیٰ درجے کا ادراکی عمل ہے جس میں اپنے ادراکی عمل سے آگاہی اور اس کی خود ضابطہ بندی شامل ہے۔ AI کے میدان میں مابعد ادراک ایجنٹس کو اپنی حکمت عملیوں اور اعمال کا جائزہ لینے اور انہیں ڈھالنے کے قابل بناتا ہے، جس سے مسائل حل کرنے اور فیصلے کرنے کی صلاحیت بہتر ہوتی ہے۔ مابعد ادراک کو سمجھ کر آپ ایسے AI ایجنٹس ڈیزائن کر سکتے ہیں جو نہ صرف زیادہ ذہین ہوں بلکہ زیادہ موافق اور مؤثر بھی ہوں۔ حقیقی مابعد ادراک میں آپ دیکھیں گے کہ AI واضح طور پر اپنے استدلال کے بارے میں استدلال کر رہا ہے۔

مثال: «میں نے سستی پروازوں کو ترجیح دی کیونکہ… شاید میں براہِ راست پروازوں سے محروم رہ گیا ہوں، اس لیے دوبارہ جانچتا ہوں۔»
اس بات کا ریکارڈ رکھنا کہ اس نے کوئی مخصوص راستہ کیسے یا کیوں چنا۔
- یہ نوٹ کرنا کہ گزشتہ بار صارف کی ترجیحات پر حد سے زیادہ بھروسا کرنے کی وجہ سے اس سے غلطیاں ہوئیں، اس لیے وہ صرف آخری تجویز ہی نہیں بلکہ فیصلہ سازی کی حکمت عملی بھی تبدیل کرتا ہے۔
- ایسے رجحانات کی تشخیص کرنا، مثلاً: «جب بھی صارف کہے کہ ‘بہت زیادہ بھیڑ ہے’، تو مجھے صرف چند مقامات فہرست سے نہیں ہٹانے چاہییں بلکہ یہ بھی سوچنا چاہیے کہ اگر میں ہمیشہ مقبولیت کی بنیاد پر ‘نمایاں مقامات’ کی درجہ بندی کرتا ہوں تو میرا انتخاب کا طریقہ ہی ناقص ہے۔»

### AI ایجنٹس میں مابعد ادراک کی اہمیت

مابعد ادراک کئی وجوہات کی بنا پر AI ایجنٹس کے ڈیزائن میں اہم کردار ادا کرتا ہے:

![مابعد ادراک کی اہمیت](../../../translated_images/ur/importance-of-metacognition.b381afe9aae352f7.webp)

- خود احتسابی: ایجنٹس اپنی کارکردگی کا جائزہ لے سکتے ہیں اور بہتری کے پہلو شناخت کر سکتے ہیں۔
- موافقت: ایجنٹس ماضی کے تجربات اور بدلتے ماحول کی بنیاد پر اپنی حکمت عملیاں تبدیل کر سکتے ہیں۔
- غلطیوں کی اصلاح: ایجنٹس خودمختاری سے غلطیوں کا پتا لگا کر انہیں درست کر سکتے ہیں، جس سے نتائج زیادہ درست ہوتے ہیں۔
- وسائل کا انتظام: ایجنٹس اپنے اعمال کی منصوبہ بندی اور جانچ کے ذریعے وقت اور کمپیوٹنگ طاقت جیسے وسائل کا بہتر استعمال کر سکتے ہیں۔

## AI ایجنٹ کے اجزا

مابعد ادراکی عمل پر غور کرنے سے پہلے، AI ایجنٹ کے بنیادی اجزا سمجھنا ضروری ہے۔ عام طور پر AI ایجنٹ میں یہ اجزا شامل ہوتے ہیں:

- شخصیت: ایجنٹ کی شخصیت اور خصوصیات، جو طے کرتی ہیں کہ وہ صارفین کے ساتھ کیسے تعامل کرتا ہے۔
- ٹولز: ایجنٹ کی وہ صلاحیتیں اور افعال جنہیں وہ انجام دے سکتا ہے۔
- مہارتیں: ایجنٹ کا علم اور مہارت۔

یہ اجزا مل کر ایک «ماہرانہ اکائی» بناتے ہیں جو مخصوص کام انجام دے سکتی ہے۔

**مثال**:
ایک ٹریول ایجنٹ پر غور کریں—ایسی ایجنٹ سروس جو نہ صرف آپ کی چھٹیوں کی منصوبہ بندی کرتی ہے بلکہ حقیقی وقت کے ڈیٹا اور صارفین کے گزشتہ سفری تجربات کی بنیاد پر اپنا راستہ بھی بدلتی ہے۔

### مثال: ٹریول ایجنٹ سروس میں مابعد ادراک

تصور کریں کہ آپ AI سے چلنے والی ٹریول ایجنٹ سروس ڈیزائن کر رہے ہیں۔ یہ ایجنٹ، «ٹریول ایجنٹ»، صارفین کو ان کی تعطیلات کی منصوبہ بندی میں مدد دیتا ہے۔ مابعد ادراک شامل کرنے کے لیے ٹریول ایجنٹ کو خود آگاہی اور ماضی کے تجربات کی بنیاد پر اپنے اعمال کا جائزہ لے کر انہیں ڈھالنا ہوگا۔ مابعد ادراک کا کردار یہ ہو سکتا ہے:

#### موجودہ کام

موجودہ کام صارف کو پیرس کے سفر کی منصوبہ بندی میں مدد دینا ہے۔

#### کام مکمل کرنے کے مراحل

1. **صارف کی ترجیحات معلوم کریں**: صارف سے سفر کی تاریخوں، بجٹ اور دلچسپیوں کے بارے میں پوچھیں (مثلاً، عجائب گھر، کھانے پینے کی جگہیں، خریداری)، اور کسی مخصوص ضرورت کے بارے میں بھی پوچھیں۔
2. **معلومات حاصل کریں**: پروازوں، رہائش، سیاحتی مقامات اور ریستورانوں کے ایسے اختیارات تلاش کریں جو صارف کی ترجیحات سے مطابقت رکھتے ہوں۔
3. **تجاویز تیار کریں**: پرواز کی تفصیلات، ہوٹل کی بکنگ اور تجویز کردہ سرگرمیوں کے ساتھ ذاتی نوعیت کا سفری پروگرام فراہم کریں۔
4. **رائے کی بنیاد پر تبدیلی کریں**: صارف سے تجاویز کے بارے میں رائے طلب کریں اور ضروری تبدیلیاں کریں۔

#### درکار وسائل

- پرواز اور ہوٹل کی بکنگ کے ڈیٹا بیس تک رسائی۔
- پیرس کے سیاحتی مقامات اور ریستورانوں کے بارے میں معلومات۔
- گزشتہ تعاملات سے حاصل کردہ صارف کی رائے کا ڈیٹا۔

#### تجربہ اور خود احتسابی

ٹریول ایجنٹ اپنی کارکردگی کا جائزہ لینے اور ماضی کے تجربات سے سیکھنے کے لیے مابعد ادراک استعمال کرتا ہے۔ مثال کے طور پر:

1. **صارف کی رائے کا تجزیہ**: ٹریول ایجنٹ صارف کی رائے دیکھتا ہے تاکہ معلوم کر سکے کہ کون سی تجاویز پسند کی گئیں اور کون سی نہیں۔ اس کے مطابق وہ آئندہ کی تجاویز میں تبدیلی کرتا ہے۔
2. **موافقت**: اگر کسی صارف نے پہلے بھیڑ والی جگہوں سے ناپسندیدگی ظاہر کی ہو تو ٹریول ایجنٹ آئندہ مصروف اوقات میں مشہور سیاحتی مقامات تجویز کرنے سے گریز کرے گا۔
3. **غلطیوں کی اصلاح**: اگر ٹریول ایجنٹ سے ماضی کی کسی بکنگ میں غلطی ہوئی ہو، مثلاً اس نے ایسا ہوٹل تجویز کیا ہو جس میں جگہ دستیاب نہ تھی، تو وہ تجاویز دینے سے پہلے دستیابی کی زیادہ سختی سے جانچ کرنا سیکھے گا۔

#### عملی ڈویلپر مثال

مابعد ادراک شامل کرنے پر ٹریول ایجنٹ کا کوڈ کیسا دکھائی دے سکتا ہے، اس کی ایک سادہ مثال یہ ہے:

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

#### مابعد ادراک کیوں اہم ہے

- **خود احتسابی**: ایجنٹس اپنی کارکردگی کا تجزیہ کر سکتے ہیں اور بہتری کے پہلو شناخت کر سکتے ہیں۔
- **موافقت**: ایجنٹس رائے اور بدلتے حالات کی بنیاد پر حکمت عملیاں تبدیل کر سکتے ہیں۔
- **غلطیوں کی اصلاح**: ایجنٹس خودمختاری سے غلطیوں کا پتا لگا کر انہیں درست کر سکتے ہیں۔
- **وسائل کا انتظام**: ایجنٹس وقت اور کمپیوٹنگ طاقت جیسے وسائل کے استعمال کو بہتر بنا سکتے ہیں۔

مابعد ادراک شامل کرکے، ٹریول ایجنٹ زیادہ ذاتی نوعیت کی اور درست سفری تجاویز فراہم کر سکتا ہے، جس سے صارف کا مجموعی تجربہ بہتر ہوتا ہے۔

---

## 2۔ ایجنٹس میں منصوبہ بندی

منصوبہ بندی AI ایجنٹ کے رویے کا ایک اہم جزو ہے۔ اس میں مقصد حاصل کرنے کے لیے درکار مراحل کا خاکہ بنانا شامل ہے، جس میں موجودہ حالت، وسائل اور ممکنہ رکاوٹوں کو مدنظر رکھا جاتا ہے۔

### منصوبہ بندی کے عناصر

- **موجودہ کام**: کام کی واضح تعریف کریں۔
- **کام مکمل کرنے کے مراحل**: کام کو قابلِ انتظام مراحل میں تقسیم کریں۔
- **درکار وسائل**: ضروری وسائل کی شناخت کریں۔
- **تجربہ**: منصوبہ بندی میں رہنمائی کے لیے ماضی کے تجربات استعمال کریں۔

**مثال**:
صارف کو اپنے سفر کی مؤثر منصوبہ بندی میں مدد دینے کے لیے ٹریول ایجنٹ کو یہ مراحل اٹھانے چاہییں:

### ٹریول ایجنٹ کے مراحل

1. **صارف کی ترجیحات معلوم کریں**
   - صارف سے سفر کی تاریخوں، بجٹ، دلچسپیوں اور کسی مخصوص ضرورت کے بارے میں تفصیلات پوچھیں۔
   - مثالیں: «آپ کب سفر کرنے کا ارادہ رکھتے ہیں؟» «آپ کا بجٹ کتنا ہے؟» «چھٹیوں میں آپ کون سی سرگرمیاں پسند کرتے ہیں؟»

2. **معلومات حاصل کریں**
   - صارف کی ترجیحات کی بنیاد پر موزوں سفری اختیارات تلاش کریں۔
   - **پروازیں**: صارف کے بجٹ اور پسندیدہ سفری تاریخوں کے مطابق دستیاب پروازیں تلاش کریں۔
   - **رہائش**: ایسے ہوٹل یا کرائے کی رہائش تلاش کریں جو مقام، قیمت اور سہولتوں کے حوالے سے صارف کی ترجیحات سے مطابقت رکھتے ہوں۔
   - **سیاحتی مقامات اور ریستوران**: مشہور سیاحتی مقامات، سرگرمیوں اور کھانے پینے کے ایسے اختیارات کی شناخت کریں جو صارف کی دلچسپیوں سے مطابقت رکھتے ہوں۔

3. **تجاویز تیار کریں**
   - حاصل کردہ معلومات کو یکجا کرکے ذاتی نوعیت کا سفری پروگرام بنائیں۔
   - پروازوں کے اختیارات، ہوٹل کی بکنگ اور تجویز کردہ سرگرمیوں جیسی تفصیلات فراہم کریں اور تجاویز کو صارف کی ترجیحات کے مطابق بنائیں۔

4. **صارف کو سفری پروگرام پیش کریں**
   - مجوزہ سفری پروگرام صارف کے جائزے کے لیے اس کے ساتھ شیئر کریں۔
   - مثال: «پیرس کے آپ کے سفر کے لیے یہ مجوزہ سفری پروگرام ہے۔ اس میں پرواز کی تفصیلات، ہوٹل کی بکنگ اور تجویز کردہ سرگرمیوں اور ریستورانوں کی فہرست شامل ہے۔ اپنی رائے سے مجھے آگاہ کریں!"

5. **رائے حاصل کریں**
   - صارف سے مجوزہ سفری پروگرام کے بارے میں رائے طلب کریں۔
   - مثالیں: «کیا آپ کو پروازوں کے یہ اختیارات پسند ہیں؟» «کیا ہوٹل آپ کی ضروریات کے مطابق ہے؟» «کیا کوئی ایسی سرگرمی ہے جسے آپ شامل یا خارج کرنا چاہیں گے؟»

6. **رائے کی بنیاد پر تبدیلی کریں**
   - صارف کی رائے کی بنیاد پر سفری پروگرام میں ترمیم کریں۔
   - پرواز، رہائش اور سرگرمیوں کی تجاویز میں ضروری تبدیلیاں کرکے انہیں صارف کی ترجیحات سے زیادہ ہم آہنگ بنائیں۔

7. **حتمی تصدیق**
   - تازہ ترین سفری پروگرام حتمی تصدیق کے لیے صارف کو پیش کریں۔
   - مثال: «میں نے آپ کی رائے کے مطابق تبدیلیاں کر دی ہیں۔ یہ تازہ ترین سفری پروگرام ہے۔ کیا سب کچھ آپ کو ٹھیک لگ رہا ہے؟»

8. **بکنگ کریں اور ریزرویشن کی تصدیق کریں**
   - صارف کی جانب سے سفری پروگرام منظور ہونے کے بعد پروازوں، رہائش اور پہلے سے طے شدہ سرگرمیوں کی بکنگ کریں۔
   - تصدیق کی تفصیلات صارف کو بھیجیں۔

9. **مسلسل معاونت فراہم کریں**
   - سفر سے پہلے اور سفر کے دوران کسی بھی تبدیلی یا اضافی درخواست میں صارف کی مدد کے لیے دستیاب رہیں۔
   - مثال: «اگر آپ کو سفر کے دوران مزید کسی مدد کی ضرورت ہو تو کسی بھی وقت بلا جھجھک مجھ سے رابطہ کریں!"

### مثالی مکالمہ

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

## 3۔ اصلاحی RAG نظام

سب سے پہلے RAG ٹول اور پیشگی سیاق و سباق لوڈ کرنے کے فرق کو سمجھتے ہیں

![RAG بمقابلہ سیاق و سباق کی لوڈنگ](../../../translated_images/ur/rag-vs-context.9eae588520c00921.webp)

### بازیافت سے تقویت یافتہ تخلیق (RAG)

RAG بازیافت کے نظام کو تخلیقی ماڈل کے ساتھ ملاتا ہے۔ جب کوئی سوال کیا جاتا ہے تو بازیافت کا نظام کسی بیرونی ذریعے سے متعلقہ دستاویزات یا ڈیٹا حاصل کرتا ہے، اور اس معلومات کو تخلیقی ماڈل کے اِن پٹ کو تقویت دینے کے لیے استعمال کیا جاتا ہے۔ اس سے ماڈل کو زیادہ درست اور سیاق و سباق سے متعلق جواب تیار کرنے میں مدد ملتی ہے۔

RAG نظام میں ایجنٹ علمی ذخیرے سے متعلقہ معلومات حاصل کرتا ہے اور مناسب جوابات یا اقدامات تیار کرنے کے لیے انہیں استعمال کرتا ہے۔

### اصلاحی RAG کا طریقۂ کار

اصلاحی RAG کا طریقۂ کار غلطیوں کی اصلاح اور AI ایجنٹس کی درستگی بہتر بنانے کے لیے RAG تکنیکیں استعمال کرنے پر مرکوز ہے۔ اس میں شامل ہیں:

1. **پرامپٹ دینے کی تکنیک**: ایجنٹ کو متعلقہ معلومات بازیافت کرنے کی رہنمائی کے لیے مخصوص پرامپٹس استعمال کرنا۔
2. **ٹول**: ایسے الگورتھم اور طریقۂ کار نافذ کرنا جو ایجنٹ کو بازیافت شدہ معلومات کی مطابقت جانچنے اور درست جوابات تیار کرنے کے قابل بنائیں۔
3. **جانچ**: ایجنٹ کی کارکردگی کا مسلسل جائزہ لینا اور اس کی درستگی اور مؤثریت بہتر بنانے کے لیے تبدیلیاں کرنا۔

#### مثال: سرچ ایجنٹ میں اصلاحی RAG

ایک ایسے سرچ ایجنٹ پر غور کریں جو صارف کے سوالات کے جواب دینے کے لیے ویب سے معلومات حاصل کرتا ہے۔ اصلاحی RAG کے طریقۂ کار میں یہ چیزیں شامل ہو سکتی ہیں:

1. **پرامپٹ دینے کی تکنیک**: صارف کے اِن پٹ کی بنیاد پر تلاش کے سوالات تشکیل دینا۔
2. **ٹول**: تلاش کے نتائج کی درجہ بندی اور چھانٹی کے لیے قدرتی زبان کی پراسیسنگ اور مشین لرننگ کے الگورتھم استعمال کرنا۔
3. **جانچ**: حاصل کردہ معلومات میں غلطیوں کی شناخت اور اصلاح کے لیے صارف کی رائے کا تجزیہ کرنا۔

### ٹریول ایجنٹ میں اصلاحی RAG

اصلاحی RAG (بازیافت سے تقویت یافتہ تخلیق) غلطیوں کی اصلاح کرتے ہوئے AI کی معلومات بازیافت کرنے اور تخلیق کرنے کی صلاحیت بہتر بناتا ہے۔ آئیے دیکھتے ہیں کہ زیادہ درست اور متعلقہ سفری تجاویز دینے کے لیے ٹریول ایجنٹ اصلاحی RAG کا طریقۂ کار کیسے استعمال کر سکتا ہے۔

اس میں شامل ہیں:

- **پرامپٹ دینے کی تکنیک:** ایجنٹ کو متعلقہ معلومات بازیافت کرنے کی رہنمائی کے لیے مخصوص پرامپٹس استعمال کرنا۔
- **ٹول:** ایسے الگورتھم اور طریقۂ کار نافذ کرنا جو ایجنٹ کو بازیافت شدہ معلومات کی مطابقت جانچنے اور درست جوابات تیار کرنے کے قابل بنائیں۔
- **جانچ:** ایجنٹ کی کارکردگی کا مسلسل جائزہ لینا اور اس کی درستگی اور مؤثریت بہتر بنانے کے لیے تبدیلیاں کرنا۔

#### ٹریول ایجنٹ میں اصلاحی RAG نافذ کرنے کے مراحل

1. **صارف سے ابتدائی گفتگو**
   - ٹریول ایجنٹ صارف سے منزل، سفر کی تاریخوں، بجٹ اور دلچسپیوں جیسی ابتدائی ترجیحات معلوم کرتا ہے۔
   - مثال:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **معلومات کی بازیافت**
   - ٹریول ایجنٹ صارف کی ترجیحات کی بنیاد پر پروازوں، رہائش، سیاحتی مقامات اور ریستورانوں کے بارے میں معلومات حاصل کرتا ہے۔
   - مثال:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **ابتدائی تجاویز تیار کرنا**
   - ٹریول ایجنٹ حاصل کردہ معلومات استعمال کرکے ذاتی نوعیت کا سفری پروگرام تیار کرتا ہے۔
   - مثال:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **صارف کی رائے جمع کرنا**
   - ٹریول ایجنٹ صارف سے ابتدائی تجاویز کے بارے میں رائے طلب کرتا ہے۔
   - مثال:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **اصلاحی RAG کا عمل**
   - **پرامپٹ دینے کی تکنیک**: ٹریول ایجنٹ صارف کی رائے کی بنیاد پر تلاش کے نئے سوالات تشکیل دیتا ہے۔
     - مثال:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **ٹول**: ٹریول ایجنٹ تلاش کے نئے نتائج کی درجہ بندی اور چھانٹی کرنے کے لیے الگورتھم استعمال کرتا ہے اور صارف کی رائے کے مطابق ان کی مطابقت کو ترجیح دیتا ہے۔
     - مثال:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **جانچ**: ٹریول ایجنٹ صارف کی رائے کا تجزیہ کرکے اور ضروری تبدیلیاں کرکے اپنی تجاویز کی مطابقت اور درستگی کا مسلسل جائزہ لیتا ہے۔
     - مثال:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### عملی مثال

ٹریول ایجنٹ میں اصلاحی RAG کا طریقۂ کار شامل کرنے والی Python کوڈ کی ایک سادہ مثال یہ ہے:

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

### پیشگی سیاق و سباق لوڈ کرنا

پیشگی سیاق و سباق لوڈ کرنے میں کسی استفسار پر کارروائی سے پہلے ماڈل میں متعلقہ سیاق و سباق یا پس منظر کی معلومات لوڈ کرنا شامل ہے۔ اس کا مطلب ہے کہ ماڈل کو شروع ہی سے اس معلومات تک رسائی حاصل ہوتی ہے، جس سے اسے کارروائی کے دوران اضافی ڈیٹا حاصل کیے بغیر زیادہ باخبر جوابات دینے میں مدد مل سکتی ہے۔

یہاں Python میں ٹریول ایجنٹ ایپلیکیشن کے لیے پیشگی سیاق و سباق لوڈ کرنے کی ایک سادہ مثال دی گئی ہے:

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

#### وضاحت

1. **ابتدائیہ (`__init__` طریقہ)**: یہ `TravelAgent` کلاس پہلے سے لوڈ کردہ ایک لغت رکھتی ہے جس میں پیرس، ٹوکیو، نیویارک اور سڈنی جیسی مقبول منزلوں کے بارے میں معلومات شامل ہیں۔ اس لغت میں ہر منزل کے ملک، کرنسی، زبان اور اہم سیاحتی مقامات جیسی تفصیلات شامل ہیں۔

2. **معلومات حاصل کرنا (`get_destination_info` طریقہ)**: جب کوئی صارف کسی مخصوص منزل کے بارے میں پوچھتا ہے تو `get_destination_info` طریقہ پہلے سے لوڈ کردہ سیاق و سباق کی لغت سے متعلقہ معلومات حاصل کرتا ہے۔

سیاق و سباق پہلے سے لوڈ کرکے، ٹریول ایجنٹ ایپلیکیشن یہ معلومات حقیقی وقت میں کسی بیرونی ذریعے سے حاصل کیے بغیر صارف کے استفسارات کا فوری جواب دے سکتی ہے۔ اس سے ایپلیکیشن زیادہ مؤثر اور جواب دہ بنتی ہے۔

### دہرائی شروع کرنے سے پہلے ہدف کے ذریعے منصوبے کی ابتدائی تشکیل

کسی ہدف کے ساتھ منصوبے کی ابتدائی تشکیل کا مطلب ہے کہ ابتدا ہی میں ایک واضح مقصد یا مطلوبہ نتیجہ ذہن میں رکھا جائے۔ اس ہدف کی پہلے سے وضاحت کرکے، ماڈل اسے دہرائے جانے والے عمل کے دوران رہنما اصول کے طور پر استعمال کر سکتا ہے۔ اس سے یہ یقینی بنانے میں مدد ملتی ہے کہ ہر تکرار مطلوبہ نتیجے کے حصول کے قریب لے جائے، اور عمل زیادہ مؤثر اور مرکوز ہو۔

یہاں Python میں ٹریول ایجنٹ کے لیے دہرائی شروع کرنے سے پہلے ہدف کے ساتھ سفری منصوبے کی ابتدائی تشکیل کی ایک مثال دی گئی ہے:

### منظرنامہ

ایک ٹریول ایجنٹ کسی کلائنٹ کے لیے حسبِ خواہش چھٹیوں کا منصوبہ بنانا چاہتا ہے۔ مقصد ایسا سفری پروگرام بنانا ہے جو کلائنٹ کی ترجیحات اور بجٹ کی بنیاد پر اس کے اطمینان کو زیادہ سے زیادہ کرے۔

### اقدامات

1. کلائنٹ کی ترجیحات اور بجٹ متعین کریں۔
2. ان ترجیحات کی بنیاد پر ابتدائی منصوبہ تشکیل دیں۔
3. کلائنٹ کے اطمینان کو بہتر بنانے کے لیے منصوبے کو دہرائی کے ذریعے مزید بہتر کریں۔

#### Python کوڈ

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

#### کوڈ کی وضاحت

1. **ابتدائیہ (`__init__` طریقہ)**: یہ `TravelAgent` کلاس ممکنہ منزلوں کی ایک فہرست کے ساتھ شروع کی جاتی ہے، جن میں نام، لاگت اور سرگرمی کی قسم جیسی خصوصیات ہوتی ہیں۔

2. **منصوبے کی ابتدائی تشکیل (`bootstrap_plan` طریقہ)**: یہ طریقہ کلائنٹ کی ترجیحات اور بجٹ کی بنیاد پر ابتدائی سفری منصوبہ بناتا ہے۔ یہ منزلوں کی فہرست میں سے گزرتا ہے اور انہیں منصوبے میں شامل کرتا ہے، بشرطیکہ وہ کلائنٹ کی ترجیحات سے مطابقت رکھتی ہوں اور بجٹ کے اندر ہوں۔

3. **ترجیحات سے مطابقت (`match_preferences` طریقہ)**: یہ طریقہ جانچتا ہے کہ آیا کوئی منزل کلائنٹ کی ترجیحات سے مطابقت رکھتی ہے۔

4. **منصوبے کو دہرائی سے بہتر بنانا (`iterate_plan` طریقہ)**: یہ طریقہ منصوبے میں شامل ہر منزل کو ترجیحات اور بجٹ کی پابندیوں کو مدِنظر رکھتے ہوئے کسی بہتر متبادل سے بدلنے کی کوشش کرکے ابتدائی منصوبے کو بہتر بناتا ہے۔

5. **لاگت کا حساب (`calculate_cost` طریقہ)**: یہ طریقہ موجودہ منصوبے کی کل لاگت کا حساب لگاتا ہے، جس میں ممکنہ نئی منزل بھی شامل ہے۔

#### استعمال کی مثال

- **ابتدائی منصوبہ**: ٹریول ایجنٹ سیاحتی مقامات دیکھنے کی کلائنٹ کی ترجیح اور $2000.
- **بہتر بنایا گیا منصوبہ**: ٹریول ایجنٹ کلائنٹ کی ترجیحات اور بجٹ کو بہتر طور پر پورا کرنے کے لیے منصوبے پر دہرائی کرتا ہے۔

واضح ہدف کے ساتھ منصوبے کی ابتدائی تشکیل سے (مثلاً، کلائنٹ کے اطمینان کو زیادہ سے زیادہ کرنا) اور منصوبے کو بہتر بنانے کے لیے اس پر دہرائی کرنے سے، ٹریول ایجنٹ کلائنٹ کے لیے حسبِ خواہش اور بہتر سفری پروگرام بنا سکتا ہے۔ اس طریقۂ کار سے یہ یقینی بنتا ہے کہ سفری منصوبہ ابتدا ہی سے کلائنٹ کی ترجیحات اور بجٹ کے مطابق ہو اور ہر تکرار کے ساتھ مزید بہتر ہوتا جائے۔

### دوبارہ درجہ بندی اور اسکور دینے کے لیے LLM سے فائدہ اٹھانا

بڑے لسانی ماڈلز (LLMs) حاصل کردہ دستاویزات یا تیار کردہ جوابات کی مطابقت اور معیار جانچ کر ان کی دوبارہ درجہ بندی اور اسکور دینے کے لیے استعمال کیے جا سکتے ہیں۔ یہ عمل یوں کام کرتا ہے:

**معلومات کی بازیافت:** معلومات کی بازیافت کا ابتدائی مرحلہ استفسار کی بنیاد پر امیدوار دستاویزات یا جوابات کا ایک مجموعہ حاصل کرتا ہے۔

**دوبارہ درجہ بندی:** LLM ان امیدواروں کا جائزہ لیتا ہے اور ان کی مطابقت اور معیار کی بنیاد پر دوبارہ درجہ بندی کرتا ہے۔ اس مرحلے سے یہ یقینی بنتا ہے کہ سب سے زیادہ متعلقہ اور اعلیٰ معیار کی معلومات پہلے پیش کی جائیں۔

**اسکور دینا:** LLM ہر امیدوار کو اسکور دیتا ہے، جو اس کی مطابقت اور معیار کی عکاسی کرتا ہے۔ اس سے صارف کے لیے بہترین جواب یا دستاویز منتخب کرنے میں مدد ملتی ہے۔

دوبارہ درجہ بندی اور اسکور دینے کے لیے LLMs سے فائدہ اٹھا کر، نظام زیادہ درست اور سیاق و سباق سے مطابقت رکھنے والی معلومات فراہم کر سکتا ہے، جس سے صارف کا مجموعی تجربہ بہتر ہوتا ہے۔

یہاں ایک مثال ہے کہ ٹریول ایجنٹ کس طرح بڑے لسانی ماڈل (LLM) کو Python میں صارف کی ترجیحات کی بنیاد پر سفری منزلوں کی دوبارہ درجہ بندی اور اسکور دینے کے لیے استعمال کر سکتا ہے:

#### منظرنامہ — ترجیحات کی بنیاد پر سفر

ایک ٹریول ایجنٹ صارف کی ترجیحات کی بنیاد پر اس کے لیے بہترین سفری منزلوں کی سفارش کرنا چاہتا ہے۔ LLM منزلوں کی دوبارہ درجہ بندی اور انہیں اسکور دینے میں مدد کرے گا تاکہ سب سے زیادہ متعلقہ انتخاب پیش کیے جائیں۔

#### اقدامات:

1. صارف کی ترجیحات جمع کریں۔
2. ممکنہ سفری منزلوں کی فہرست حاصل کریں۔
3. صارف کی ترجیحات کی بنیاد پر منزلوں کی دوبارہ درجہ بندی اور انہیں اسکور دینے کے لیے LLM استعمال کریں۔

Azure OpenAI Services استعمال کرنے کے لیے پچھلی مثال کو یوں اپ ڈیٹ کیا جا سکتا ہے:

#### تقاضے

1. آپ کے پاس Azure سبسکرپشن ہونا ضروری ہے۔
2. Azure OpenAI ریسورس بنائیں اور اپنی API key حاصل کریں۔

#### Python کوڈ کی مثال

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

#### کوڈ کی وضاحت — Preference Booker

1. **ابتدائیہ**: یہ `TravelAgent` کلاس ممکنہ سفری منزلوں کی فہرست کے ساتھ شروع کی جاتی ہے، جن میں نام اور تفصیل جیسی خصوصیات ہوتی ہیں۔

2. **سفارشات حاصل کرنا (`get_recommendations` طریقہ)**: یہ طریقہ صارف کی ترجیحات کی بنیاد پر Azure OpenAI سروس کے لیے ایک پرامپٹ تیار کرتا ہے اور دوبارہ درجہ بند اور اسکور شدہ منزلیں حاصل کرنے کے لیے Azure OpenAI API کو HTTP POST درخواست بھیجتا ہے۔

3. **پرامپٹ تیار کرنا (`generate_prompt` طریقہ)**: یہ طریقہ Azure OpenAI کے لیے ایک پرامپٹ تیار کرتا ہے، جس میں صارف کی ترجیحات اور منزلوں کی فہرست شامل ہوتی ہے۔ یہ پرامپٹ ماڈل کو فراہم کردہ ترجیحات کی بنیاد پر منزلوں کی دوبارہ درجہ بندی اور انہیں اسکور دینے کی ہدایت کرتا ہے۔

4. **API کال**: یہ `requests` لائبریری Azure OpenAI API کے اینڈ پوائنٹ کو HTTP POST درخواست بھیجنے کے لیے استعمال ہوتی ہے۔ جواب میں دوبارہ درجہ بند اور اسکور شدہ منزلیں شامل ہوتی ہیں۔

5. **استعمال کی مثال**: ٹریول ایجنٹ صارف کی ترجیحات جمع کرتا ہے (مثلاً، سیاحتی مقامات دیکھنے اور متنوع ثقافت میں دلچسپی) اور سفری منزلوں کے لیے دوبارہ درجہ بند اور اسکور شدہ سفارشات حاصل کرنے کے لیے Azure OpenAI سروس استعمال کرتا ہے۔

یاد رکھیں کہ `your_azure_openai_api_key` کی جگہ اپنی اصل Azure OpenAI API key اور `https://your-endpoint.com/...` کی جگہ اپنی Azure OpenAI تعیناتی کا اصل اینڈ پوائنٹ URL درج کریں۔

دوبارہ درجہ بندی اور اسکور دینے کے لیے LLM سے فائدہ اٹھا کر، ٹریول ایجنٹ کلائنٹس کو ان کی ضرورت کے مطابق زیادہ ذاتی نوعیت کی اور متعلقہ سفری سفارشات دے سکتا ہے، جس سے ان کا مجموعی تجربہ بہتر ہوتا ہے۔

### RAG: پرامپٹنگ کی تکنیک یا ٹول

بازیافت سے تقویت یافتہ تخلیق (RAG) AI ایجنٹس کی تیاری میں پرامپٹنگ کی تکنیک اور ٹول، دونوں کے طور پر استعمال ہو سکتا ہے۔ ان دونوں کے فرق کو سمجھنے سے آپ اپنے منصوبوں میں RAG سے زیادہ مؤثر طور پر فائدہ اٹھا سکتے ہیں۔

#### پرامپٹنگ کی تکنیک کے طور پر RAG

**یہ کیا ہے?**

- پرامپٹنگ کی تکنیک کے طور پر، RAG میں بڑے ذخیرۂ معلومات یا ڈیٹابیس سے متعلقہ معلومات حاصل کرنے کے لیے مخصوص استفسارات یا پرامپٹس تشکیل دینا شامل ہے۔ اس معلومات کو پھر جوابات یا اقدامات تیار کرنے کے لیے استعمال کیا جاتا ہے۔

**یہ کیسے کام کرتا ہے:**

1. **پرامپٹس تشکیل دیں**: زیرِ بحث کام یا صارف کے ان پٹ کی بنیاد پر منظم پرامپٹس یا استفسارات بنائیں۔
2. **معلومات حاصل کریں**: پہلے سے موجود علمی ذخیرے یا ڈیٹاسیٹ سے متعلقہ ڈیٹا تلاش کرنے کے لیے پرامپٹس استعمال کریں۔
3. **جواب تیار کریں**: جامع اور مربوط جواب دینے کے لیے حاصل کردہ معلومات کو تخلیقی AI ماڈلز کے ساتھ یکجا کریں۔

**ٹریول ایجنٹ میں مثال**:

- صارف کا ان پٹ: "میں پیرس کے عجائب گھر دیکھنا چاہتا ہوں۔"
- پرامپٹ: "پیرس کے بہترین عجائب گھر تلاش کریں۔"
- حاصل کردہ معلومات: لوور میوزیم، Musée d'Orsay وغیرہ کی تفصیلات۔
- تیار کردہ جواب: "پیرس کے چند بہترین عجائب گھر یہ ہیں: لوور میوزیم، Musée d'Orsay اور Centre Pompidou۔"

#### ایک ٹول کے طور پر RAG

**یہ کیا ہے?**

- ایک ٹول کے طور پر، RAG ایک مربوط نظام ہے جو معلومات کی بازیافت اور تخلیق کے عمل کو خودکار بناتا ہے۔ اس سے ڈویلپرز کے لیے ہر استفسار کے لیے دستی طور پر پرامپٹس تیار کیے بغیر پیچیدہ AI خصوصیات نافذ کرنا آسان ہو جاتا ہے۔

**یہ کیسے کام کرتا ہے:**

1. **انضمام**: RAG کو AI ایجنٹ کے نظامی ڈھانچے میں شامل کریں، تاکہ وہ معلومات کی بازیافت اور تخلیق کے کام خودکار طور پر سنبھال سکے۔
2. **خودکاری**: یہ ٹول صارف کا ان پٹ وصول کرنے سے لے کر آخری جواب تیار کرنے تک پورا عمل سنبھالتا ہے، اور اس کے لیے ہر مرحلے پر واضح پرامپٹس درکار نہیں ہوتے۔
3. **موثریت**: معلومات کی بازیافت اور تخلیق کے عمل کو آسان بنا کر ایجنٹ کی کارکردگی بہتر بناتا ہے، جس سے زیادہ تیز اور درست جوابات ممکن ہوتے ہیں۔

**ٹریول ایجنٹ میں مثال**:

- صارف کا ان پٹ: "میں پیرس کے عجائب گھر دیکھنا چاہتا ہوں۔"
- RAG ٹول: عجائب گھروں کے بارے میں معلومات خودکار طور پر حاصل کرتا ہے اور جواب تیار کرتا ہے۔
- تیار کردہ جواب: "پیرس کے چند بہترین عجائب گھر یہ ہیں: لوور میوزیم، Musée d'Orsay اور Centre Pompidou۔"

### موازنہ

| پہلو                 | پرامپٹنگ کی تکنیک                                        | ٹول                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **دستی بمقابلہ خودکار**| ہر استفسار کے لیے پرامپٹس دستی طور پر تیار کرنا۔               | معلومات کی بازیافت اور تخلیق کا خودکار عمل۔       |
| **اختیار**            | معلومات کی بازیافت کے عمل پر زیادہ اختیار فراہم کرتا ہے۔             | معلومات کی بازیافت اور تخلیق کو آسان اور خودکار بناتا ہے۔|
| **لچک**        | مخصوص ضروریات کے مطابق حسبِ ضرورت پرامپٹس بنانے کی اجازت دیتا ہے۔      | بڑے پیمانے پر نفاذ کے لیے زیادہ مؤثر ہے۔       |
| **پیچیدگی**         | پرامپٹس تیار کرنے اور ان میں ردوبدل کرنے کی ضرورت ہوتی ہے۔                  | AI ایجنٹ کے نظامی ڈھانچے میں ضم کرنا آسان ہے۔ |

### عملی مثالیں

**پرامپٹنگ کی تکنیک کی مثال:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**ٹول کی مثال:**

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

### مطابقت کا جائزہ

مطابقت کا جائزہ لینا AI ایجنٹ کی کارکردگی کا ایک اہم پہلو ہے۔ اس سے یہ یقینی بنتا ہے کہ ایجنٹ کی حاصل کردہ اور تیار کردہ معلومات صارف کے لیے موزوں، درست اور مفید ہوں۔ آئیے عملی مثالوں اور تکنیکوں سمیت دیکھتے ہیں کہ AI ایجنٹس میں مطابقت کا جائزہ کیسے لیا جائے۔

#### مطابقت کے جائزے کے اہم تصورات

1. **سیاق و سباق سے آگاہی**:
   - متعلقہ معلومات حاصل کرنے اور تیار کرنے کے لیے ایجنٹ کو صارف کے استفسار کا سیاق و سباق سمجھنا چاہیے۔
   - مثال: اگر کوئی صارف "پیرس کے بہترین ریستوران" پوچھے تو ایجنٹ کو صارف کی ترجیحات، جیسے کھانے کی قسم اور بجٹ، مدِنظر رکھنی چاہییں۔

2. **درستگی**:
   - ایجنٹ کی فراہم کردہ معلومات حقائق کے لحاظ سے درست اور تازہ ترین ہونی چاہییں۔
   - مثال: پرانی یا بند جگہوں کے بجائے اچھے جائزوں والے ایسے ریستوران تجویز کرنا جو اس وقت کھلے ہوں۔

3. **صارف کا ارادہ**:
   - سب سے زیادہ متعلقہ معلومات فراہم کرنے کے لیے ایجنٹ کو استفسار کے پیچھے صارف کا ارادہ سمجھنا چاہیے۔
   - مثال: اگر کوئی صارف "کم بجٹ کے ہوٹل" پوچھے تو ایجنٹ کو کم قیمت والے انتخاب ترجیح دینی چاہییں۔

4. **تاثرات کا چکر**:
   - صارفین کے تاثرات مسلسل جمع اور تجزیہ کرنے سے ایجنٹ کو مطابقت کے جائزے کا عمل بہتر بنانے میں مدد ملتی ہے۔
   - مثال: مستقبل کے جوابات بہتر بنانے کے لیے پچھلی سفارشات پر صارفین کی درجہ بندیاں اور تاثرات شامل کرنا۔

#### مطابقت جانچنے کی عملی تکنیکیں

1. **مطابقت کا اسکور**:
   - ہر حاصل کردہ شے کو اس بنیاد پر مطابقت کا اسکور دیں کہ وہ صارف کے استفسار اور ترجیحات سے کس حد تک میل کھاتی ہے۔
   - مثال:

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

2. **چھانٹی اور درجہ بندی**:
   - غیر متعلقہ اشیا کو نکال دیں اور باقی اشیا کو ان کے مطابقت کے اسکور کی بنیاد پر ترتیب دیں۔
   - مثال:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **قدرتی زبان کی پراسیسنگ (NLP)**:
   - صارف کے استفسار کو سمجھنے اور متعلقہ معلومات حاصل کرنے کے لیے NLP کی تکنیکیں استعمال کریں۔
   - مثال:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **صارف کے تاثرات کا انضمام**:
   - فراہم کردہ سفارشات کے بارے میں صارفین کے تاثرات جمع کریں اور انہیں آئندہ مطابقت کے جائزوں میں تبدیلی کے لیے استعمال کریں۔
   - مثال:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### مثال: ٹریول ایجنٹ میں مطابقت کا جائزہ

یہاں ایک عملی مثال ہے کہ ٹریول ایجنٹ سفری سفارشات کی مطابقت کا جائزہ کیسے لے سکتا ہے:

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

### ارادے کی بنیاد پر تلاش

ارادے کی بنیاد پر تلاش میں صارف کے استفسار کے پیچھے بنیادی مقصد یا ہدف کو سمجھنا اور اس کی تشریح کرنا شامل ہے، تاکہ سب سے زیادہ متعلقہ اور مفید معلومات حاصل اور تیار کی جا سکیں۔ یہ طریقۂ کار محض کلیدی الفاظ ملانے سے آگے بڑھتا ہے اور صارف کی حقیقی ضروریات اور سیاق و سباق کو سمجھنے پر توجہ دیتا ہے۔

#### ارادے کی بنیاد پر تلاش کے اہم تصورات

1. **صارف کے ارادے کو سمجھنا**:
   - صارف کے ارادے کو تین بنیادی اقسام میں تقسیم کیا جا سکتا ہے: معلوماتی، رہنمائی کے لیے اور لین دین سے متعلق۔
     - **معلوماتی ارادہ**: صارف کسی موضوع کے بارے میں معلومات چاہتا ہے (مثلاً، "پیرس کے بہترین عجائب گھر کون سے ہیں؟").
     - **رہنمائی کے لیے ارادہ**: صارف کسی مخصوص ویب سائٹ یا صفحے پر جانا چاہتا ہے (مثلاً، "لوور میوزیم کی سرکاری ویب سائٹ").
     - **لین دین سے متعلق ارادہ**: صارف کوئی لین دین کرنا چاہتا ہے، جیسے پرواز بک کرنا یا خریداری کرنا (مثلاً، "پیرس کے لیے پرواز بک کریں").

2. **سیاق و سباق سے آگاہی**:
   - صارف کے استفسار کے سیاق و سباق کا تجزیہ کرنے سے اس کے ارادے کی درست شناخت میں مدد ملتی ہے۔ اس میں پچھلی گفتگو، صارف کی ترجیحات اور موجودہ استفسار کی مخصوص تفصیلات کو مدِنظر رکھنا شامل ہے۔

3. **قدرتی زبان کی پراسیسنگ (NLP)**:
   - صارفین کے دیے ہوئے قدرتی زبان کے استفسارات کو سمجھنے اور ان کی تشریح کے لیے NLP کی تکنیکیں استعمال کی جاتی ہیں۔ ان میں ہستیوں کی شناخت، جذبات کا تجزیہ اور استفسار کی تجزیہ کاری جیسے کام شامل ہیں۔

4. **ذاتی نوعیت**:
   - صارف کی تاریخ، ترجیحات اور تاثرات کی بنیاد پر تلاش کے نتائج کو ذاتی نوعیت دینا، حاصل کردہ معلومات کی مطابقت بڑھاتا ہے۔

#### عملی مثال: ٹریول ایجنٹ میں ارادے کی بنیاد پر تلاش

آئیے ٹریول ایجنٹ کی مثال سے دیکھتے ہیں کہ ارادے کی بنیاد پر تلاش کیسے نافذ کی جا سکتی ہے۔

1. **صارف کی ترجیحات جمع کرنا**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **صارف کے ارادے کو سمجھنا**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **سیاق و سباق سے آگاہی**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **نتائج تلاش کرنا اور ذاتی نوعیت دینا**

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

5. **استعمال کی مثال**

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

## 4. ایک ٹول کے طور پر کوڈ تیار کرنا

کوڈ تیار کرنے والے ایجنٹس AI ماڈلز کی مدد سے کوڈ لکھتے اور چلاتے ہیں، جس سے پیچیدہ مسائل حل اور کام خودکار ہوتے ہیں۔

### کوڈ تیار کرنے والے ایجنٹس

کوڈ تیار کرنے والے ایجنٹس جنریٹو AI ماڈلز کی مدد سے کوڈ لکھتے اور چلاتے ہیں۔ یہ ایجنٹس پیچیدہ مسائل حل کر سکتے ہیں، کام خودکار بنا سکتے ہیں اور مختلف پروگرامنگ زبانوں میں کوڈ تیار کرکے اور چلا کر قیمتی بصیرت فراہم کر سکتے ہیں۔

#### عملی اطلاقات

1. **خودکار کوڈ سازی**: مخصوص کاموں، جیسے ڈیٹا کا تجزیہ، ویب اسکریپنگ یا مشین لرننگ کے لیے کوڈ کے ٹکڑے تیار کریں۔
2. **RAG کے طور پر SQL**: ڈیٹابیس سے ڈیٹا حاصل کرنے اور اس میں ردوبدل کرنے کے لیے SQL سوالات استعمال کریں۔
3. **مسئلے کا حل**: مخصوص مسائل، جیسے الگورتھم کو بہتر بنانا یا ڈیٹا کا تجزیہ کرنا، حل کرنے کے لیے کوڈ بنائیں اور چلائیں۔

#### مثال: ڈیٹا کے تجزیے کے لیے کوڈ تیار کرنے والا ایجنٹ

تصور کریں کہ آپ کوڈ تیار کرنے والا ایک ایجنٹ ڈیزائن کر رہے ہیں۔ یہ اس طرح کام کر سکتا ہے:

1. **کام**: رجحانات اور نمونوں کی شناخت کے لیے ڈیٹاسیٹ کا تجزیہ کریں۔
2. **مراحل**:
   - ڈیٹاسیٹ کو ڈیٹا کے تجزیے کے ٹول میں لوڈ کریں۔
   - ڈیٹا کو فلٹر اور مجموعی شکل دینے کے لیے SQL سوالات تیار کریں۔
   - سوالات چلائیں اور نتائج حاصل کریں۔
   - نتائج کو بصری شکل دینے اور بصیرت پیدا کرنے کے لیے استعمال کریں۔
3. **درکار وسائل**: ڈیٹاسیٹ، ڈیٹا کے تجزیے کے ٹولز اور SQL کی صلاحیتوں تک رسائی۔
4. **تجربہ**: مستقبل کے تجزیوں کی درستگی اور مطابقت بہتر بنانے کے لیے ماضی کے تجزیاتی نتائج استعمال کریں۔

### مثال: ٹریول ایجنٹ کے لیے کوڈ تیار کرنے والا ایجنٹ

اس مثال میں، ہم ٹریول ایجنٹ نامی کوڈ تیار کرنے والا ایک ایجنٹ ڈیزائن کریں گے، جو کوڈ بنا کر اور چلا کر صارفین کو اپنے سفر کی منصوبہ بندی میں مدد دے گا۔ یہ ایجنٹ جنریٹو AI کے ذریعے سفر کے اختیارات حاصل کرنے، نتائج کو فلٹر کرنے اور سفری پروگرام مرتب کرنے جیسے کام انجام دے سکتا ہے۔

#### کوڈ تیار کرنے والے ایجنٹ کا جائزہ

1. **صارف کی ترجیحات جمع کرنا**: صارف کی دی ہوئی معلومات جمع کرتا ہے، جیسے منزل، سفر کی تاریخیں، بجٹ اور دلچسپیاں۔
2. **ڈیٹا حاصل کرنے کے لیے کوڈ تیار کرنا**: پروازوں، ہوٹلوں اور سیاحتی مقامات کے بارے میں ڈیٹا حاصل کرنے کے لیے کوڈ کے ٹکڑے تیار کرتا ہے۔
3. **تیار کردہ کوڈ چلانا**: حقیقی وقت کی معلومات حاصل کرنے کے لیے تیار کردہ کوڈ چلاتا ہے۔
4. **سفری پروگرام بنانا**: حاصل کردہ ڈیٹا کو ایک ذاتی نوعیت کے سفری منصوبے میں مرتب کرتا ہے۔
5. **رائے کی بنیاد پر تبدیلی کرنا**: صارف کی رائے وصول کرتا ہے اور نتائج کو بہتر بنانے کے لیے ضرورت پڑنے پر کوڈ دوبارہ تیار کرتا ہے۔

#### مرحلہ وار نفاذ

1. **صارف کی ترجیحات جمع کرنا**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **ڈیٹا حاصل کرنے کے لیے کوڈ تیار کرنا**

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

3. **تیار کردہ کوڈ چلانا**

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

4. **سفری پروگرام بنانا**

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

5. **رائے کی بنیاد پر تبدیلی کرنا**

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

### ماحول سے آگاہی اور استدلال سے فائدہ اٹھانا

ٹیبل کے اسکیما کی بنیاد پر ماحول سے آگاہی اور استدلال سے فائدہ اٹھا کر سوالات کی تیاری کے عمل کو واقعی بہتر بنایا جا سکتا ہے۔

اس کی ایک مثال یہ ہے:

1. **اسکیما کو سمجھنا**: سسٹم ٹیبل کے اسکیما کو سمجھے گا اور سوالات تیار کرتے وقت اس معلومات کو بنیاد بنائے گا۔
2. **رائے کی بنیاد پر تبدیلی کرنا**: سسٹم رائے کے مطابق صارف کی ترجیحات میں تبدیلی کرے گا اور استدلال کرے گا کہ اسکیما کے کن فیلڈز کو اپ ڈیٹ کرنا چاہیے۔
3. **سوالات تیار کرنا اور چلانا**: سسٹم نئی ترجیحات کی بنیاد پر پروازوں اور ہوٹلوں کا تازہ ترین ڈیٹا حاصل کرنے کے لیے سوالات تیار کرے گا اور چلائے گا۔

یہ ایک تازہ ترین Python کوڈ کی مثال ہے جس میں یہ تصورات شامل ہیں:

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

#### وضاحت — رائے کی بنیاد پر بکنگ

1. **اسکیما سے آگاہی**: یہ `schema` ڈکشنری طے کرتی ہے کہ رائے کی بنیاد پر ترجیحات میں تبدیلی کیسے کی جائے۔ اس میں ایسے فیلڈز شامل ہیں جیسے `favorites` اور `avoid`، جن کے لیے متعلقہ تبدیلیاں مقرر ہیں۔
2. **ترجیحات میں تبدیلی (`adjust_based_on_feedback` طریقہ)**: یہ طریقہ صارف کی رائے اور اسکیما کی بنیاد پر ترجیحات میں تبدیلی کرتا ہے۔
3. **ماحول کی بنیاد پر تبدیلیاں (`adjust_based_on_environment` طریقہ)**: یہ طریقہ اسکیما اور رائے کی بنیاد پر تبدیلیوں کو حسبِ ضرورت ڈھالتا ہے۔
4. **سوالات تیار کرنا اور چلانا**: سسٹم ترمیم شدہ ترجیحات کی بنیاد پر پروازوں اور ہوٹلوں کا تازہ ترین ڈیٹا حاصل کرنے کے لیے کوڈ تیار کرتا ہے اور ان سوالات کو چلانے کی نقل کرتا ہے۔
5. **سفری پروگرام بنانا**: سسٹم پروازوں، ہوٹلوں اور سیاحتی مقامات کے نئے ڈیٹا کی بنیاد پر تازہ ترین سفری پروگرام بناتا ہے۔

سسٹم کو ماحول سے آگاہ بنا کر اور اسکیما کی بنیاد پر استدلال کروانے سے یہ زیادہ درست اور متعلقہ سوالات تیار کر سکتا ہے، جس کے نتیجے میں سفر کی بہتر تجاویز اور صارف کا زیادہ ذاتی نوعیت کا تجربہ ملتا ہے۔

### بازیافت سے تقویت یافتہ تخلیق کے لیے SQL کا استعمال (RAG) تکنیک

SQL (اسٹرکچرڈ کوئری لینگویج) ڈیٹابیس کے ساتھ تعامل کے لیے ایک طاقتور ٹول ہے۔ جب اسے بازیافت سے تقویت یافتہ تخلیق کے حصے کے طور پر استعمال کیا جائے تو (RAG) کے طریقۂ کار میں، SQL ڈیٹابیس سے متعلقہ ڈیٹا حاصل کر سکتا ہے تاکہ AI ایجنٹس کو جوابات یا اقدامات تیار کرنے میں معلومات فراہم ہو۔ آئیے دیکھتے ہیں کہ ٹریول ایجنٹ کے تناظر میں SQL کو RAG تکنیک کے طور پر کیسے استعمال کیا جا سکتا ہے۔

#### اہم تصورات

1. **ڈیٹابیس کے ساتھ تعامل**:
   - ڈیٹابیس سے سوالات کرنے، متعلقہ معلومات حاصل کرنے اور ڈیٹا میں ردوبدل کرنے کے لیے SQL استعمال ہوتا ہے۔
   - مثال: سفری ڈیٹابیس سے پروازوں کی تفصیلات، ہوٹلوں کی معلومات اور سیاحتی مقامات حاصل کرنا۔

2. **RAG کے ساتھ انضمام**:
   - صارف کی فراہم کردہ معلومات اور ترجیحات کی بنیاد پر SQL سوالات تیار کیے جاتے ہیں۔
   - حاصل کردہ ڈیٹا کو پھر ذاتی نوعیت کی تجاویز یا اقدامات تیار کرنے کے لیے استعمال کیا جاتا ہے۔

3. **متحرک سوالات کی تیاری**:
   - AI ایجنٹ سیاق و سباق اور صارف کی ضروریات کی بنیاد پر متحرک SQL سوالات تیار کرتا ہے۔
   - مثال: بجٹ، تاریخوں اور دلچسپیوں کی بنیاد پر نتائج فلٹر کرنے کے لیے SQL سوالات کو حسبِ ضرورت ڈھالنا۔

#### اطلاقات

- **خودکار کوڈ سازی**: مخصوص کاموں کے لیے کوڈ کے ٹکڑے تیار کریں۔
- **RAG کے طور پر SQL**: ڈیٹا میں ردوبدل کے لیے SQL سوالات استعمال کریں۔
- **مسئلے کا حل**: مسائل حل کرنے کے لیے کوڈ بنائیں اور چلائیں۔

**مثال**:
ڈیٹا کے تجزیے کا ایک ایجنٹ:

1. **کام**: رجحانات تلاش کرنے کے لیے ڈیٹاسیٹ کا تجزیہ کریں۔
2. **مراحل**:
   - ڈیٹاسیٹ لوڈ کریں۔
   - ڈیٹا فلٹر کرنے کے لیے SQL سوالات تیار کریں۔
   - سوالات چلائیں اور نتائج حاصل کریں۔
   - بصری خاکے اور بصیرتیں تیار کریں۔
3. **وسائل**: ڈیٹاسیٹ تک رسائی، SQL کی صلاحیتیں۔
4. **تجربہ**: مستقبل کے تجزیوں کو بہتر بنانے کے لیے ماضی کے نتائج استعمال کریں۔

#### عملی مثال: ٹریول ایجنٹ میں SQL کا استعمال

1. **صارف کی ترجیحات جمع کرنا**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL سوالات تیار کرنا**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL سوالات چلانا**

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

4. **تجاویز تیار کرنا**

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

#### SQL سوالات کی مثالیں

1. **پرواز سے متعلق سوال**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **ہوٹل سے متعلق سوال**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **سیاحتی مقام سے متعلق سوال**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

بازیافت سے تقویت یافتہ تخلیق کے حصے کے طور پر SQL سے فائدہ اٹھا کر (RAG) تکنیک، ٹریول ایجنٹ جیسے AI ایجنٹس درست اور ذاتی نوعیت کی تجاویز دینے کے لیے متعلقہ ڈیٹا متحرک طور پر حاصل اور استعمال کر سکتے ہیں۔

### فوق ادراک کی مثال

فوق ادراک کے نفاذ کو دکھانے کے لیے، آئیے ایک سادہ ایجنٹ بناتے ہیں جو *اپنے فیصلہ سازی کے عمل پر غور کرتا ہے* اور کسی مسئلے کو حل کرتا ہے۔ اس مثال میں، ہم ایسا سسٹم بنائیں گے جس میں ایجنٹ ہوٹل کے انتخاب کو بہتر بنانے کی کوشش کرتا ہے، مگر پھر اپنی سوچ کا جائزہ لیتا ہے اور غلطی یا غیر موزوں انتخاب کی صورت میں اپنی حکمتِ عملی بدل لیتا ہے۔

ہم اس کی نقل ایک سادہ مثال کے ذریعے کریں گے، جس میں ایجنٹ قیمت اور معیار کے امتزاج کی بنیاد پر ہوٹل منتخب کرتا ہے، لیکن اپنے فیصلوں پر "غور" کرکے اسی کے مطابق تبدیلی بھی کرتا ہے۔

#### یہ فوق ادراک کو کیسے واضح کرتا ہے:

1. **ابتدائی فیصلہ**: ایجنٹ معیار کے اثر کو سمجھے بغیر سب سے سستا ہوٹل منتخب کرے گا۔
2. **غور و فکر اور جائزہ**: ابتدائی انتخاب کے بعد، ایجنٹ صارف کی رائے کی مدد سے جانچے گا کہ آیا ہوٹل ایک "برا" انتخاب ہے۔ اگر اسے معلوم ہو کہ ہوٹل کا معیار بہت کم تھا، تو وہ اپنے استدلال پر غور کرے گا۔
3. **حکمتِ عملی میں تبدیلی**: ایجنٹ غور و فکر کی بنیاد پر اپنی حکمتِ عملی بدلتا ہے اور "cheapest" سے "highest_quality" میں تبدیل ہو جاتا ہے، جس سے آئندہ مراحل میں اس کا فیصلہ سازی کا عمل بہتر ہوتا ہے۔

یہ ایک مثال ہے:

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

#### ایجنٹس کی فوق ادراکی صلاحیتیں

یہاں اہم بات ایجنٹ کی یہ صلاحیت ہے کہ وہ:
- اپنے پچھلے انتخاب اور فیصلہ سازی کے عمل کا جائزہ لے۔
- اس غور و فکر کی بنیاد پر اپنی حکمتِ عملی بدلے، یعنی فوق ادراک کو عملی طور پر بروئے کار لائے۔

یہ فوق ادراک کی ایک سادہ شکل ہے، جس میں سسٹم اندرونی رائے کی بنیاد پر اپنے استدلال کے عمل کو بدل سکتا ہے۔

### نتیجہ

فوق ادراک ایک طاقتور ٹول ہے جو AI ایجنٹس کی صلاحیتوں میں نمایاں اضافہ کر سکتا ہے۔ فوق ادراکی عمل شامل کرکے آپ زیادہ ذہین، موافق اور مؤثر ایجنٹس ڈیزائن کر سکتے ہیں۔ AI ایجنٹس میں فوق ادراک کی دلچسپ دنیا کو مزید جاننے کے لیے اضافی وسائل استعمال کریں۔

### فوق ادراک کے ڈیزائن پیٹرن کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) تاکہ دوسرے سیکھنے والوں سے ملاقات کریں، دفتری اوقات میں شرکت کریں اور اپنے AI ایجنٹس سے متعلق سوالات کے جواب حاصل کریں۔

## پچھلا سبق

[ملٹی ایجنٹ ڈیزائن پیٹرن](../08-multi-agent/README.md)

## اگلا سبق

[پروڈکشن میں AI ایجنٹس](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->