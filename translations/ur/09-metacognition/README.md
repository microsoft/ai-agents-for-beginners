[![کثیر ایجنٹ ڈیزائن](../../../translated_images/ur/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_
# AI ایجنٹس میں میٹا کاگنیشن

## تعارف

[Python نوٹ بک](./code_samples/09-python-agent-framework.ipynb) آپ کے CLI سائن اِن کا استعمال کرتے ہوئے ایک Foundry پروجیکٹ میں چلتی ہے۔ [کورس سیٹ اپ](../00-course-setup/README.md#verify-your-setup) پر عمل کریں؛ نیچے ایک الگ مثال میں دکھائی گئی API key نوٹ بک کے لیے درکار نہیں ہے۔

AI ایجنٹس میں میٹا کاگنیشن کے سبق میں خوش آمدید! یہ باب اُن نئے سیکھنے والوں کے لیے تیار کیا گیا ہے جو یہ جاننے کے متجسس ہیں کہ AI ایجنٹس اپنے سوچنے کے عمل کے بارے میں کیسے سوچ سکتے ہیں۔ اس سبق کے اختتام تک، آپ اہم تصورات سمجھ چکے ہوں گے اور AI ایجنٹ کے ڈیزائن میں میٹا کاگنیشن لاگو کرنے کے لیے عملی مثالوں سے لیس ہوں گے۔

## سیکھنے کے مقاصد

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

1. ایجنٹ کی تعریفوں میں استدلال کے حلقوں کے مضمرات کو سمجھنا۔
2. خود اصلاح کرنے والے ایجنٹس کی مدد کے لیے منصوبہ بندی اور جانچ کی تکنیکیں استعمال کرنا۔
3. ایسے اپنے ایجنٹس بنانا جو کام مکمل کرنے کے لیے کوڈ میں ردوبدل کر سکیں۔

## میٹا کاگنیشن کا تعارف

میٹا کاگنیشن سے مراد اعلیٰ درجے کے ادراکی عمل ہیں جن میں اپنی سوچ کے بارے میں سوچنا شامل ہوتا ہے۔ AI ایجنٹس کے لیے اس کا مطلب ہے کہ وہ خود آگاہی اور ماضی کے تجربات کی بنیاد پر اپنے اقدامات کا جائزہ لینے اور انہیں تبدیل کرنے کے قابل ہوں۔ میٹا کاگنیشن، یا "سوچ کے بارے میں سوچنا"، ایجنٹک AI نظاموں کی تیاری میں ایک اہم تصور ہے۔ اس میں AI نظاموں کا اپنے اندرونی عمل سے آگاہ ہونا اور اس کے مطابق اپنے رویے کی نگرانی، تنظیم اور موافقت کرنا شامل ہے۔ بالکل ویسے ہی جیسے ہم ماحول کا جائزہ لیتے یا کسی مسئلے پر غور کرتے وقت کرتے ہیں۔ یہ خود آگاہی AI نظاموں کو بہتر فیصلے کرنے، غلطیوں کی نشاندہی کرنے اور وقت کے ساتھ اپنی کارکردگی بہتر بنانے میں مدد دے سکتی ہے—اور یوں ایک بار پھر ٹورنگ ٹیسٹ اور اس بحث سے جڑتی ہے کہ آیا AI قابو سے باہر ہو جائے گا۔

ایجنٹک AI نظاموں کے تناظر میں، میٹا کاگنیشن کئی چیلنجز سے نمٹنے میں مدد دے سکتی ہے، مثلاً:
- شفافیت: یہ یقینی بنانا کہ AI نظام اپنے استدلال اور فیصلوں کی وضاحت کر سکیں۔
- استدلال: معلومات کو یکجا کرنے اور درست فیصلے کرنے کی AI نظاموں کی صلاحیت کو بہتر بنانا۔
- موافقت: AI نظاموں کو نئے ماحول اور بدلتے حالات کے مطابق ڈھلنے کی اجازت دینا۔
- ادراک: اپنے ماحول سے ڈیٹا پہچاننے اور اس کی تشریح کرنے میں AI نظاموں کی درستگی بہتر بنانا۔

### میٹا کاگنیشن کیا ہے؟

میٹا کاگنیشن، یا "سوچ کے بارے میں سوچنا"، اعلیٰ درجے کا ایک ادراکی عمل ہے جس میں اپنے ادراکی عمل سے خود آگاہی اور خود ضابطگی شامل ہوتی ہے۔ AI کے میدان میں، میٹا کاگنیشن ایجنٹس کو اپنی حکمتِ عملیوں اور اقدامات کا جائزہ لینے اور انہیں ڈھالنے کے قابل بناتی ہے، جس سے مسئلہ حل کرنے اور فیصلہ سازی کی صلاحیتیں بہتر ہوتی ہیں۔ میٹا کاگنیشن کو سمجھ کر، آپ ایسے AI ایجنٹس ڈیزائن کر سکتے ہیں جو نہ صرف زیادہ ذہین ہوں بلکہ زیادہ موافق اور مؤثر بھی ہوں۔ حقیقی میٹا کاگنیشن میں، آپ AI کو اپنے استدلال کے بارے میں واضح طور پر استدلال کرتے ہوئے دیکھیں گے۔

مثال: “میں نے سستی پروازوں کو ترجیح دی کیونکہ… شاید میں براہِ راست پروازوں سے محروم رہ رہا ہوں، اس لیے مجھے دوبارہ جانچنے دیں۔”
یہ ریکارڈ رکھنا کہ اس نے کوئی خاص راستہ کیسے یا کیوں منتخب کیا۔
- یہ نوٹ کرنا کہ اس نے پچھلی بار صارف کی ترجیحات پر حد سے زیادہ انحصار کرنے کی وجہ سے غلطیاں کیں، اس لیے وہ صرف آخری تجویز نہیں بلکہ اپنی فیصلہ سازی کی حکمتِ عملی میں بھی تبدیلی کرتا ہے۔
- ایسے رجحانات کی تشخیص کرنا، مثلاً، “جب بھی میں صارف کو ‘بہت بھیڑ’ کا ذکر کرتے دیکھوں، تو مجھے صرف کچھ سیاحتی مقامات نکالنے ہی نہیں چاہییں بلکہ اس بات پر بھی غور کرنا چاہیے کہ ‘سب سے اہم مقامات’ منتخب کرنے کا میرا طریقہ ناقص ہے، اگر میں ہمیشہ مقبولیت کی بنیاد پر درجہ بندی کرتا ہوں۔”

### AI ایجنٹس میں میٹا کاگنیشن کی اہمیت

کئی وجوہات کی بنا پر AI ایجنٹ کے ڈیزائن میں میٹا کاگنیشن اہم کردار ادا کرتی ہے:

![میٹا کاگنیشن کی اہمیت](../../../translated_images/ur/importance-of-metacognition.b381afe9aae352f7.webp)

- خود احتسابی: ایجنٹس اپنی کارکردگی کا جائزہ لے سکتے ہیں اور بہتری کے شعبوں کی نشاندہی کر سکتے ہیں۔
- موافقت پذیری: ایجنٹس ماضی کے تجربات اور بدلتے ماحول کی بنیاد پر اپنی حکمتِ عملیوں میں ترمیم کر سکتے ہیں۔
- غلطی کی اصلاح: ایجنٹس خودکار طور پر غلطیوں کا پتا لگا کر انہیں درست کر سکتے ہیں، جس سے نتائج زیادہ درست ہوتے ہیں۔
- وسائل کا انتظام: ایجنٹس اپنے اقدامات کی منصوبہ بندی اور جانچ کے ذریعے وقت اور کمپیوٹنگ پاور جیسے وسائل کے استعمال کو بہتر بنا سکتے ہیں۔

## AI ایجنٹ کے اجزا

میٹا کاگنیٹو عمل پر غور کرنے سے پہلے، AI ایجنٹ کے بنیادی اجزا سمجھنا ضروری ہے۔ AI ایجنٹ عموماً ان اجزا پر مشتمل ہوتا ہے:

- شخصیت: ایجنٹ کی شخصیت اور خصوصیات، جو یہ طے کرتی ہیں کہ وہ صارفین کے ساتھ کیسے تعامل کرتا ہے۔
- ٹولز: وہ صلاحیتیں اور افعال جو ایجنٹ انجام دے سکتا ہے۔
- مہارتیں: ایجنٹ کا علم اور مہارت۔

یہ اجزا مل کر ایک "مہارت کا یونٹ" بناتے ہیں جو مخصوص کام انجام دے سکتا ہے۔

**مثال**:
ایک ٹریول ایجنٹ پر غور کریں، ایسی ایجنٹ سروس جو نہ صرف آپ کی چھٹیوں کی منصوبہ بندی کرتی ہے بلکہ حقیقی وقت کے ڈیٹا اور صارفین کے گزشتہ سفری تجربات کی بنیاد پر اپنا راستہ بھی بدلتی ہے۔

### مثال: ٹریول ایجنٹ سروس میں میٹا کاگنیشن

تصور کریں کہ آپ AI سے چلنے والی ٹریول ایجنٹ سروس ڈیزائن کر رہے ہیں۔ یہ ایجنٹ، "ٹریول ایجنٹ،" صارفین کو ان کی چھٹیوں کی منصوبہ بندی میں مدد دیتا ہے۔ میٹا کاگنیشن شامل کرنے کے لیے، ٹریول ایجنٹ کو خود آگاہی اور ماضی کے تجربات کی بنیاد پر اپنے اقدامات کا جائزہ لینے اور انہیں تبدیل کرنے کی ضرورت ہے۔ میٹا کاگنیشن اس میں یہ کردار ادا کر سکتی ہے:

#### موجودہ کام

موجودہ کام صارف کو پیرس کے سفر کی منصوبہ بندی میں مدد دینا ہے۔

#### کام مکمل کرنے کے مراحل

1. **صارف کی ترجیحات معلوم کریں**: صارف سے اس کے سفر کی تاریخوں، بجٹ، دلچسپیوں (مثلاً عجائب گھر، کھانے پینے، خریداری) اور کسی خاص ضرورت کے بارے میں پوچھیں۔
2. **معلومات حاصل کریں**: پروازوں، رہائش، سیاحتی مقامات اور ایسے ریستورانوں کے اختیارات تلاش کریں جو صارف کی ترجیحات سے مطابقت رکھتے ہوں۔
3. **تجاویز تیار کریں**: پرواز کی تفصیلات، ہوٹل کی بکنگ اور تجویز کردہ سرگرمیوں پر مشتمل ذاتی نوعیت کا سفری پروگرام فراہم کریں۔
4. **رائے کی بنیاد پر تبدیلی کریں**: صارف سے تجاویز کے بارے میں رائے لیں اور ضروری تبدیلیاں کریں۔

#### درکار وسائل

- پرواز اور ہوٹل کی بکنگ کے ڈیٹابیس تک رسائی۔
- پیرس کے سیاحتی مقامات اور ریستورانوں کے بارے میں معلومات۔
- گزشتہ تعاملات سے حاصل کردہ صارف کی رائے کا ڈیٹا۔

#### تجربہ اور خود احتسابی

ٹریول ایجنٹ اپنی کارکردگی کا جائزہ لینے اور ماضی کے تجربات سے سیکھنے کے لیے میٹا کاگنیشن استعمال کرتا ہے۔ مثال کے طور پر:

1. **صارف کی رائے کا تجزیہ**: ٹریول ایجنٹ صارف کی رائے کا جائزہ لے کر طے کرتا ہے کہ کون سی تجاویز پسند کی گئیں اور کون سی نہیں۔ وہ اسی کے مطابق اپنی آئندہ تجاویز میں تبدیلی کرتا ہے۔
2. **موافقت پذیری**: اگر کسی صارف نے پہلے بھیڑ والی جگہوں کو ناپسند کرنے کا ذکر کیا ہو، تو ٹریول ایجنٹ آئندہ مصروف اوقات میں مشہور سیاحتی مقامات تجویز کرنے سے گریز کرے گا۔
3. **غلطی کی اصلاح**: اگر ٹریول ایجنٹ نے پچھلی بکنگ میں کوئی غلطی کی ہو، مثلاً ایسا ہوٹل تجویز کیا ہو جس میں جگہ دستیاب نہ ہو، تو وہ تجاویز دینے سے پہلے دستیابی زیادہ باریک بینی سے جانچنا سیکھتا ہے۔

#### ڈویلپر کے لیے عملی مثال

میٹا کاگنیشن شامل کرتے وقت ٹریول ایجنٹ کا کوڈ کیسا دکھائی دے سکتا ہے، اس کی ایک سادہ مثال یہ ہے:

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

#### میٹا کاگنیشن کیوں اہم ہے

- **خود احتسابی**: ایجنٹس اپنی کارکردگی کا تجزیہ کر سکتے ہیں اور بہتری کے شعبوں کی نشاندہی کر سکتے ہیں۔
- **موافقت پذیری**: ایجنٹس رائے اور بدلتے حالات کی بنیاد پر اپنی حکمتِ عملیوں میں ترمیم کر سکتے ہیں۔
- **غلطی کی اصلاح**: ایجنٹس خودکار طور پر غلطیوں کا پتا لگا کر انہیں درست کر سکتے ہیں۔
- **وسائل کا انتظام**: ایجنٹس وقت اور کمپیوٹنگ پاور جیسے وسائل کے استعمال کو بہتر بنا سکتے ہیں۔

میٹا کاگنیشن شامل کرنے سے ٹریول ایجنٹ زیادہ ذاتی نوعیت کی اور درست سفری تجاویز دے سکتا ہے، جس سے صارف کا مجموعی تجربہ بہتر ہوتا ہے۔

---

## 2. ایجنٹس میں منصوبہ بندی

منصوبہ بندی AI ایجنٹ کے رویے کا ایک اہم جزو ہے۔ اس میں ہدف حاصل کرنے کے لیے درکار مراحل کی خاکہ بندی کرنا اور موجودہ حالت، وسائل اور ممکنہ رکاوٹوں کو مدنظر رکھنا شامل ہے۔

### منصوبہ بندی کے عناصر

- **موجودہ کام**: کام کی واضح تعریف کریں۔
- **کام مکمل کرنے کے مراحل**: کام کو قابلِ انتظام مراحل میں تقسیم کریں۔
- **درکار وسائل**: ضروری وسائل کی نشاندہی کریں۔
- **تجربہ**: منصوبہ بندی میں رہنمائی کے لیے ماضی کے تجربات سے فائدہ اٹھائیں۔

**مثال**:
صارف کو اس کے سفر کی مؤثر منصوبہ بندی میں مدد دینے کے لیے ٹریول ایجنٹ کو یہ مراحل طے کرنے ہوں گے:

### ٹریول ایجنٹ کے مراحل

1. **صارف کی ترجیحات معلوم کریں**
   - صارف سے اس کے سفر کی تاریخوں، بجٹ، دلچسپیوں اور کسی خاص ضرورت کے بارے میں تفصیلات پوچھیں۔
   - مثالیں: "آپ سفر پر کب جانے کا ارادہ رکھتے ہیں؟" "آپ کے بجٹ کی حد کیا ہے؟" "چھٹیوں میں آپ کو کون سی سرگرمیاں پسند ہیں؟"

2. **معلومات حاصل کریں**
   - صارف کی ترجیحات کی بنیاد پر متعلقہ سفری اختیارات تلاش کریں۔
   - **پروازیں**: صارف کے بجٹ اور پسندیدہ تاریخوں کے اندر دستیاب پروازیں تلاش کریں۔
   - **رہائش**: ایسے ہوٹل یا کرائے کی جائیدادیں تلاش کریں جو مقام، قیمت اور سہولیات کے بارے میں صارف کی ترجیحات سے مطابقت رکھتی ہوں۔
   - **سیاحتی مقامات اور ریستوران**: مشہور سیاحتی مقامات، سرگرمیوں اور کھانے پینے کے ایسے اختیارات کی نشاندہی کریں جو صارف کی دلچسپیوں سے مطابقت رکھتے ہوں۔

3. **تجاویز تیار کریں**
   - حاصل کردہ معلومات کو یکجا کر کے ذاتی نوعیت کا سفری پروگرام بنائیں۔
   - پرواز کے اختیارات، ہوٹل کی بکنگ اور تجویز کردہ سرگرمیوں جیسی تفصیلات فراہم کریں اور یقینی بنائیں کہ تجاویز صارف کی ترجیحات کے مطابق ہوں۔

4. **صارف کو سفری پروگرام دکھائیں**
   - صارف کو مجوزہ سفری پروگرام کا جائزہ لینے کے لیے پیش کریں۔
   - مثال: "پیرس کے آپ کے سفر کے لیے یہ مجوزہ سفری پروگرام ہے۔ اس میں پرواز کی تفصیلات، ہوٹل کی بکنگ اور تجویز کردہ سرگرمیوں اور ریستورانوں کی فہرست شامل ہے۔ اپنی رائے ضرور بتائیں!"

5. **رائے حاصل کریں**
   - مجوزہ سفری پروگرام کے بارے میں صارف سے رائے پوچھیں۔
   - مثالیں: "کیا آپ کو پرواز کے اختیارات پسند ہیں؟" "کیا ہوٹل آپ کی ضروریات کے مطابق ہے؟" "کیا کوئی ایسی سرگرمی ہے جسے آپ شامل یا خارج کرنا چاہیں گے؟"

6. **رائے کی بنیاد پر تبدیلی کریں**
   - صارف کی رائے کی بنیاد پر سفری پروگرام میں ترمیم کریں۔
   - پرواز، رہائش اور سرگرمیوں سے متعلق تجاویز میں ضروری تبدیلیاں کریں تاکہ وہ صارف کی ترجیحات سے زیادہ مطابقت رکھیں۔

7. **حتمی تصدیق**
   - تازہ کردہ سفری پروگرام حتمی تصدیق کے لیے صارف کو پیش کریں۔
   - مثال: "میں نے آپ کی رائے کی بنیاد پر تبدیلیاں کر دی ہیں۔ یہ تازہ کردہ سفری پروگرام ہے۔ کیا سب کچھ آپ کو ٹھیک لگ رہا ہے؟"

8. **بکنگ کریں اور ریزرویشن کی تصدیق کریں**
   - صارف کی جانب سے سفری پروگرام کی منظوری کے بعد، پروازوں، رہائش اور پہلے سے طے شدہ سرگرمیوں کی بکنگ کریں۔
   - صارف کو تصدیق کی تفصیلات بھیجیں۔

9. **مسلسل معاونت فراہم کریں**
   - سفر سے پہلے اور دوران، کسی بھی تبدیلی یا اضافی درخواست میں صارف کی مدد کے لیے دستیاب رہیں۔
   - مثال: "اگر سفر کے دوران آپ کو مزید کسی مدد کی ضرورت ہو تو بلا جھجھک کسی بھی وقت مجھ سے رابطہ کریں!"

### تعامل کی مثال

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

## 3. اصلاحی RAG نظام

پہلے آئیے RAG ٹول اور پیشگی سیاق و سباق لوڈ کرنے کے فرق کو سمجھتے ہیں۔

![RAG اور سیاق و سباق کی لوڈنگ کا موازنہ](../../../translated_images/ur/rag-vs-context.9eae588520c00921.webp)

### بازیافت سے تقویت یافتہ تخلیق (RAG)

RAG ایک بازیافت نظام کو تخلیقی ماڈل کے ساتھ جوڑتا ہے۔ جب کوئی سوال کیا جاتا ہے، تو بازیافت نظام کسی بیرونی ذریعے سے متعلقہ دستاویزات یا ڈیٹا حاصل کرتا ہے، اور یہ حاصل کردہ معلومات تخلیقی ماڈل کے اِن پٹ کو تقویت دینے کے لیے استعمال ہوتی ہے۔ اس سے ماڈل زیادہ درست اور سیاق و سباق سے متعلق جوابات تیار کر سکتا ہے۔

RAG نظام میں، ایجنٹ علمی ذخیرے سے متعلقہ معلومات حاصل کرتا ہے اور مناسب جوابات یا اقدامات تیار کرنے کے لیے انہیں استعمال کرتا ہے۔

### اصلاحی RAG طریقۂ کار

اصلاحی RAG طریقۂ کار غلطیوں کی اصلاح اور AI ایجنٹس کی درستگی بہتر بنانے کے لیے RAG تکنیکوں کے استعمال پر توجہ دیتا ہے۔ اس میں شامل ہیں:

1. **پرومپٹنگ تکنیک**: ایجنٹ کو متعلقہ معلومات حاصل کرنے کی رہنمائی کے لیے مخصوص پرومپٹس استعمال کرنا۔
2. **ٹول**: ایسے الگورتھم اور طریقۂ کار نافذ کرنا جو ایجنٹ کو حاصل کردہ معلومات کی مطابقت جانچنے اور درست جوابات تیار کرنے کے قابل بنائیں۔
3. **جانچ**: ایجنٹ کی کارکردگی کا مسلسل جائزہ لینا اور اس کی درستگی اور موثریت بہتر بنانے کے لیے تبدیلیاں کرنا۔

#### مثال: سرچ ایجنٹ میں اصلاحی RAG

ایسے سرچ ایجنٹ پر غور کریں جو صارف کے سوالات کے جواب دینے کے لیے ویب سے معلومات حاصل کرتا ہے۔ اصلاحی RAG طریقۂ کار میں یہ شامل ہو سکتا ہے:

1. **پرومپٹنگ تکنیک**: صارف کے اِن پٹ کی بنیاد پر سرچ کے سوالات تیار کرنا۔
2. **ٹول**: سرچ کے نتائج کی درجہ بندی اور چھانٹی کے لیے قدرتی زبان کی پروسیسنگ اور مشین لرننگ کے الگورتھم استعمال کرنا۔
3. **جانچ**: حاصل کردہ معلومات میں غلطیوں کی نشاندہی اور اصلاح کے لیے صارف کی رائے کا تجزیہ کرنا۔

### ٹریول ایجنٹ میں اصلاحی RAG

اصلاحی RAG (بازیافت سے تقویت یافتہ تخلیق) AI کی معلومات حاصل کرنے اور تیار کرنے کی صلاحیت کو بہتر بناتا ہے اور ساتھ ہی کسی بھی غلطی کی اصلاح بھی کرتا ہے۔ آئیے دیکھتے ہیں کہ زیادہ درست اور متعلقہ سفری تجاویز دینے کے لیے ٹریول ایجنٹ اصلاحی RAG طریقۂ کار کیسے استعمال کر سکتا ہے۔

اس میں شامل ہیں:

- **پرومپٹنگ تکنیک:** ایجنٹ کو متعلقہ معلومات حاصل کرنے کی رہنمائی کے لیے مخصوص پرومپٹس استعمال کرنا۔
- **ٹول:** ایسے الگورتھم اور طریقۂ کار نافذ کرنا جو ایجنٹ کو حاصل کردہ معلومات کی مطابقت جانچنے اور درست جوابات تیار کرنے کے قابل بنائیں۔
- **جانچ:** ایجنٹ کی کارکردگی کا مسلسل جائزہ لینا اور اس کی درستگی اور موثریت بہتر بنانے کے لیے تبدیلیاں کرنا۔

#### ٹریول ایجنٹ میں اصلاحی RAG نافذ کرنے کے مراحل

1. **صارف کے ساتھ ابتدائی تعامل**
   - ٹریول ایجنٹ صارف سے ابتدائی ترجیحات معلوم کرتا ہے، مثلاً منزل، سفر کی تاریخیں، بجٹ اور دلچسپیاں۔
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
   - ٹریول ایجنٹ حاصل کردہ معلومات کو استعمال کرتے ہوئے ذاتی نوعیت کا سفری پروگرام تیار کرتا ہے۔
   - مثال:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **صارف کی رائے حاصل کرنا**
   - ٹریول ایجنٹ صارف سے ابتدائی تجاویز کے بارے میں رائے پوچھتا ہے۔
   - مثال:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **اصلاحی RAG کا عمل**
   - **پرومپٹنگ تکنیک**: ٹریول ایجنٹ صارف کی رائے کی بنیاد پر نئی سرچ کی درخواستیں تیار کرتا ہے۔
     - مثال:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **ٹول**: ٹریول ایجنٹ نئے سرچ نتائج کی درجہ بندی اور چھانٹی کے لیے الگورتھم استعمال کرتا ہے اور صارف کی رائے کی بنیاد پر ان کی مطابقت کو ترجیح دیتا ہے۔
     - مثال:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **جانچ**: ٹریول ایجنٹ صارف کی رائے کا تجزیہ کر کے اور ضروری تبدیلیاں کرتے ہوئے اپنی تجاویز کی مطابقت اور درستگی کا مسلسل جائزہ لیتا ہے۔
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

ٹریول ایجنٹ میں اصلاحی RAG طریقۂ کار شامل کرنے والی Python کی ایک سادہ کوڈ مثال یہ ہے:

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

پیشگی سیاق و سباق لوڈ کرنے میں کسی سوال پر کارروائی کرنے سے پہلے ماڈل میں متعلقہ سیاق و سباق یا پس منظر کی معلومات لوڈ کرنا شامل ہے۔ اس کا مطلب ہے کہ ماڈل کو ابتدا ہی سے اس معلومات تک رسائی حاصل ہوتی ہے، جس سے اسے عمل کے دوران اضافی ڈیٹا حاصل کیے بغیر زیادہ باخبر جوابات تیار کرنے میں مدد مل سکتی ہے۔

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

1. **ابتدائی ترتیب (`__init__` طریقہ)**: `TravelAgent` کلاس ایک ایسی لغت پہلے سے لوڈ کرتی ہے جس میں پیرس، ٹوکیو، نیویارک اور سڈنی جیسی مقبول منزلوں کے بارے میں معلومات ہوتی ہیں۔ اس لغت میں ہر منزل کے لیے ملک، کرنسی، زبان اور اہم سیاحتی مقامات جیسی تفصیلات شامل ہوتی ہیں۔

2. **معلومات حاصل کرنا (`get_destination_info` طریقہ)**: جب کوئی صارف کسی مخصوص منزل کے بارے میں سوال کرتا ہے، تو `get_destination_info` طریقہ پہلے سے لوڈ کردہ سیاق و سباق کی لغت سے متعلقہ معلومات حاصل کرتا ہے۔

سیاق و سباق پہلے سے لوڈ کرنے سے، ٹریول ایجنٹ ایپلیکیشن صارف کے سوالات کا تیزی سے جواب دے سکتی ہے اور اسے حقیقی وقت میں کسی بیرونی ذریعے سے یہ معلومات حاصل کرنے کی ضرورت نہیں پڑتی۔ اس سے ایپلیکیشن زیادہ مؤثر اور جواب دہ ہو جاتی ہے۔

### تکرار سے پہلے ایک مقصد کے ساتھ منصوبے کی بنیاد رکھنا

کسی مقصد کے ساتھ منصوبے کی بنیاد رکھنے کا مطلب ہے کہ ذہن میں ایک واضح ہدف یا مطلوبہ نتیجہ رکھ کر آغاز کیا جائے۔ اس مقصد کی پہلے سے وضاحت کرنے سے، ماڈل اسے تکراری عمل کے دوران رہنما اصول کے طور پر استعمال کر سکتا ہے۔ اس سے یہ یقینی بنانے میں مدد ملتی ہے کہ ہر تکرار مطلوبہ نتیجے کے حصول کی جانب پیش رفت کرے، اور یوں عمل زیادہ مؤثر اور مرکوز ہو جاتا ہے۔

یہاں Python میں ٹریول ایجنٹ کے لیے تکرار سے پہلے ایک مقصد کے ساتھ سفری منصوبے کی بنیاد رکھنے کی مثال دی گئی ہے:

### منظرنامہ

ایک ٹریول ایجنٹ ایک کلائنٹ کے لیے حسبِ ضرورت چھٹیوں کا منصوبہ بنانا چاہتا ہے۔ مقصد ایک ایسا سفری پروگرام بنانا ہے جو کلائنٹ کی ترجیحات اور بجٹ کی بنیاد پر اس کی اطمینان کی سطح کو زیادہ سے زیادہ کرے۔

### مراحل

1. کلائنٹ کی ترجیحات اور بجٹ متعین کریں۔
2. ان ترجیحات کی بنیاد پر ابتدائی منصوبے کی بنیاد رکھیں۔
3. منصوبے کو بہتر بنانے کے لیے تکرار کریں، اور کلائنٹ کے اطمینان کو زیادہ سے زیادہ کرنے کی کوشش کریں۔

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

1. **ابتدائی ترتیب (`__init__` طریقہ)**: `TravelAgent` کلاس کو ممکنہ منزلوں کی فہرست کے ساتھ شروع کیا جاتا ہے، جن میں سے ہر ایک کی خصوصیات میں نام، لاگت اور سرگرمی کی قسم شامل ہوتی ہے۔

2. **منصوبے کی بنیاد رکھنا (`bootstrap_plan` طریقہ)**: یہ طریقہ کلائنٹ کی ترجیحات اور بجٹ کی بنیاد پر ایک ابتدائی سفری منصوبہ بناتا ہے۔ یہ منزلوں کی فہرست میں سے گزرتا ہے اور اگر وہ کلائنٹ کی ترجیحات سے میل کھاتی ہوں اور بجٹ کے اندر آتی ہوں تو انہیں منصوبے میں شامل کر لیتا ہے۔

3. **ترجیحات سے مطابقت (`match_preferences` طریقہ)**: یہ طریقہ جانچتا ہے کہ آیا کوئی منزل کلائنٹ کی ترجیحات سے مطابقت رکھتی ہے۔

4. **منصوبے میں تکرار (`iterate_plan` طریقہ)**: یہ طریقہ کلائنٹ کی ترجیحات اور بجٹ کی پابندیوں کو مدنظر رکھتے ہوئے، منصوبے کی ہر منزل کو کسی بہتر متبادل سے بدلنے کی کوشش کے ذریعے ابتدائی منصوبے کو بہتر بناتا ہے۔

5. **لاگت کا حساب (`calculate_cost` طریقہ)**: یہ طریقہ ممکنہ نئی منزل سمیت موجودہ منصوبے کی کل لاگت کا حساب لگاتا ہے۔

#### استعمال کی مثال

- **ابتدائی منصوبہ**: ٹریول ایجنٹ سیر و سیاحت میں کلائنٹ کی دلچسپی اور $2000 کے بجٹ کی بنیاد پر ایک ابتدائی منصوبہ بناتا ہے۔
- **بہتر بنایا گیا منصوبہ**: ٹریول ایجنٹ کلائنٹ کی ترجیحات اور بجٹ کے مطابق منصوبے کو بہتر بنانے کے لیے اس میں تکرار کرتا ہے۔

واضح مقصد (مثلاً کلائنٹ کے اطمینان کو زیادہ سے زیادہ کرنا) رکھ کر منصوبے کی بنیاد قائم کرنے اور اسے بہتر بنانے کے لیے تکرار کرنے سے، ٹریول ایجنٹ کلائنٹ کے لیے حسبِ ضرورت اور بہتر بنایا گیا سفری پروگرام بنا سکتا ہے۔ یہ طریقہ یقینی بناتا ہے کہ سفری منصوبہ ابتدا ہی سے کلائنٹ کی ترجیحات اور بجٹ سے مطابقت رکھے اور ہر تکرار کے ساتھ بہتر ہوتا جائے۔

### دوبارہ درجہ بندی اور اسکورنگ کے لیے LLM سے فائدہ اٹھانا

بڑے زبان کے ماڈلز (LLMs) کو بازیافت شدہ دستاویزات یا تیار کردہ جوابات کی مطابقت اور معیار کا جائزہ لے کر انہیں دوبارہ درجہ بندی کرنے اور اسکور دینے کے لیے استعمال کیا جا سکتا ہے۔ یہ عمل یوں کام کرتا ہے:

**بازیافت:** بازیافت کے ابتدائی مرحلے میں سوال کی بنیاد پر امیدوار دستاویزات یا جوابات کا ایک مجموعہ حاصل کیا جاتا ہے۔

**دوبارہ درجہ بندی:** LLM ان امیدواروں کا جائزہ لیتا ہے اور ان کی مطابقت اور معیار کی بنیاد پر انہیں دوبارہ درجہ بند کرتا ہے۔ یہ مرحلہ یقینی بناتا ہے کہ سب سے زیادہ متعلقہ اور اعلیٰ معیار کی معلومات پہلے پیش کی جائیں۔

**اسکورنگ:** LLM ہر امیدوار کو اس کی مطابقت اور معیار کے مطابق اسکور دیتا ہے۔ اس سے صارف کے لیے بہترین جواب یا دستاویز منتخب کرنے میں مدد ملتی ہے۔

دوبارہ درجہ بندی اور اسکورنگ کے لیے LLMs سے فائدہ اٹھا کر، نظام زیادہ درست اور سیاق و سباق سے مطابقت رکھنے والی معلومات فراہم کر سکتا ہے، جس سے صارف کا مجموعی تجربہ بہتر ہوتا ہے۔

یہاں Python میں ایک ٹریول ایجنٹ کی جانب سے صارف کی ترجیحات کی بنیاد پر سفری منزلوں کی دوبارہ درجہ بندی اور اسکورنگ کے لیے بڑے زبان کے ماڈل (LLM) کے استعمال کی مثال دی گئی ہے:

#### منظرنامہ - ترجیحات کی بنیاد پر سفر

ایک ٹریول ایجنٹ صارف کی ترجیحات کی بنیاد پر اسے بہترین سفری منزلیں تجویز کرنا چاہتا ہے۔ LLM منزلوں کی دوبارہ درجہ بندی اور اسکورنگ میں مدد دے گا تاکہ سب سے زیادہ متعلقہ اختیارات پیش کیے جائیں۔

#### مراحل:

1. صارف کی ترجیحات جمع کریں۔
2. ممکنہ سفری منزلوں کی فہرست حاصل کریں۔
3. صارف کی ترجیحات کی بنیاد پر منزلوں کی دوبارہ درجہ بندی اور اسکورنگ کے لیے LLM استعمال کریں۔

Azure OpenAI Services استعمال کرنے کے لیے پچھلی مثال کو یوں اپ ڈیٹ کیا جا سکتا ہے:

#### تقاضے

1. آپ کے پاس Azure سبسکرپشن ہونا ضروری ہے۔
2. Azure OpenAI ریسورس بنائیں اور اپنی API کلید حاصل کریں۔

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

#### کوڈ کی وضاحت - ترجیحات کا انتخاب کنندہ

1. **ابتدائی ترتیب**: `TravelAgent` کلاس کو ممکنہ سفری منزلوں کی فہرست کے ساتھ شروع کیا جاتا ہے، جن میں سے ہر ایک کی خصوصیات میں نام اور تفصیل شامل ہوتی ہے۔

2. **سفارشات حاصل کرنا (`get_recommendations` طریقہ)**: یہ طریقہ صارف کی ترجیحات کی بنیاد پر Azure OpenAI سروس کے لیے ایک پرامپٹ تیار کرتا ہے اور منزلوں کی دوبارہ درجہ بندی اور اسکورنگ حاصل کرنے کے لیے Azure OpenAI API کو HTTP POST درخواست بھیجتا ہے۔

3. **پرامپٹ تیار کرنا (`generate_prompt` طریقہ)**: یہ طریقہ Azure OpenAI کے لیے ایک پرامپٹ بناتا ہے، جس میں صارف کی ترجیحات اور منزلوں کی فہرست شامل ہوتی ہے۔ یہ پرامپٹ ماڈل کی رہنمائی کرتا ہے کہ فراہم کردہ ترجیحات کی بنیاد پر منزلوں کی دوبارہ درجہ بندی اور اسکورنگ کرے۔

4. **API کال**: `requests` لائبریری Azure OpenAI API اینڈپوائنٹ کو HTTP POST درخواست بھیجنے کے لیے استعمال ہوتی ہے۔ جواب میں دوبارہ درجہ بند اور اسکور کی گئی منزلیں شامل ہوتی ہیں۔

5. **استعمال کی مثال**: ٹریول ایجنٹ صارف کی ترجیحات (مثلاً سیر و سیاحت اور متنوع ثقافت میں دلچسپی) جمع کرتا ہے اور سفری منزلوں کے لیے دوبارہ درجہ بند اور اسکور کی گئی سفارشات حاصل کرنے کے لیے Azure OpenAI سروس استعمال کرتا ہے۔

یقینی بنائیں کہ `your_azure_openai_api_key` کی جگہ اپنی اصل Azure OpenAI API کلید اور `https://your-endpoint.com/...` کی جگہ اپنی Azure OpenAI ڈیپلائمنٹ کا اصل اینڈپوائنٹ URL درج کریں۔

دوبارہ درجہ بندی اور اسکورنگ کے لیے LLM سے فائدہ اٹھا کر، ٹریول ایجنٹ کلائنٹس کو زیادہ ذاتی نوعیت کی اور متعلقہ سفری سفارشات فراہم کر سکتا ہے، جس سے ان کا مجموعی تجربہ بہتر ہوتا ہے۔

### RAG: پرامپٹنگ کی تکنیک بمقابلہ ٹول

بازیافت سے تقویت یافتہ جنریشن (RAG)، AI ایجنٹس کی تیاری میں پرامپٹنگ کی تکنیک بھی ہو سکتی ہے اور ایک ٹول بھی۔ ان دونوں کے فرق کو سمجھنے سے آپ اپنے منصوبوں میں RAG کو زیادہ مؤثر طریقے سے استعمال کر سکتے ہیں۔

#### پرامپٹنگ کی تکنیک کے طور پر RAG

**یہ کیا ہے؟**

- پرامپٹنگ کی تکنیک کے طور پر، RAG میں کسی بڑے معلوماتی ذخیرے یا ڈیٹابیس سے متعلقہ معلومات کی بازیافت کی رہنمائی کے لیے مخصوص سوالات یا پرامپٹس بنانا شامل ہے۔ اس معلومات کو پھر جوابات یا اقدامات تیار کرنے کے لیے استعمال کیا جاتا ہے۔

**یہ کیسے کام کرتا ہے:**

1. **پرامپٹس بنائیں**: زیرِ غور کام یا صارف کے ان پٹ کی بنیاد پر اچھی طرح ترتیب دیے گئے پرامپٹس یا سوالات بنائیں۔
2. **معلومات بازیافت کریں**: پہلے سے موجود علمی ذخیرے یا ڈیٹاسیٹ سے متعلقہ ڈیٹا تلاش کرنے کے لیے پرامپٹس استعمال کریں۔
3. **جواب تیار کریں**: بازیافت شدہ معلومات کو تخلیقی AI ماڈلز کے ساتھ یکجا کر کے جامع اور مربوط جواب تیار کریں۔

**ٹریول ایجنٹ کی مثال**:

- صارف کا ان پٹ: "میں پیرس کے عجائب گھر دیکھنا چاہتا ہوں۔"
- پرامپٹ: "پیرس کے بہترین عجائب گھر تلاش کریں۔"
- بازیافت شدہ معلومات: لوور میوزیم، میوزے دورسے وغیرہ کے بارے میں تفصیلات۔
- تیار کردہ جواب: "پیرس کے چند بہترین عجائب گھر یہ ہیں: لوور میوزیم، میوزے دورسے، اور سینٹر پومپیڈو۔"

#### ایک ٹول کے طور پر RAG

**یہ کیا ہے؟**

- ایک ٹول کے طور پر، RAG ایک مربوط نظام ہے جو بازیافت اور جنریشن کے عمل کو خودکار بناتا ہے، جس سے ڈویلپرز کے لیے ہر سوال کے لیے دستی طور پر پرامپٹس تیار کیے بغیر پیچیدہ AI خصوصیات نافذ کرنا آسان ہو جاتا ہے۔

**یہ کیسے کام کرتا ہے:**

1. **انضمام**: RAG کو AI ایجنٹ کے آرکیٹیکچر میں شامل کریں، تاکہ وہ بازیافت اور جنریشن کے کام خودکار طور پر سنبھال سکے۔
2. **خودکاری**: یہ ٹول صارف کا ان پٹ وصول کرنے سے لے کر حتمی جواب تیار کرنے تک پورے عمل کو سنبھالتا ہے، اور ہر مرحلے کے لیے الگ پرامپٹس کی ضرورت نہیں ہوتی۔
3. **افادیت**: بازیافت اور جنریشن کے عمل کو ہموار بنا کر ایجنٹ کی کارکردگی بہتر کرتا ہے، جس سے زیادہ تیز اور درست جوابات ممکن ہوتے ہیں۔

**ٹریول ایجنٹ کی مثال**:

- صارف کا ان پٹ: "میں پیرس کے عجائب گھر دیکھنا چاہتا ہوں۔"
- RAG ٹول: عجائب گھروں کے بارے میں معلومات خودکار طور پر بازیافت کرتا ہے اور جواب تیار کرتا ہے۔
- تیار کردہ جواب: "پیرس کے چند بہترین عجائب گھر یہ ہیں: لوور میوزیم، میوزے دورسے، اور سینٹر پومپیڈو۔"

### موازنہ

| پہلو                    | پرامپٹنگ کی تکنیک                                           | ٹول                                                   |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **دستی بمقابلہ خودکار**| ہر سوال کے لیے پرامپٹس کی دستی تشکیل۔                        | بازیافت اور جنریشن کا خودکار عمل۔                      |
| **کنٹرول**             | بازیافت کے عمل پر زیادہ کنٹرول فراہم کرتی ہے۔                 | بازیافت اور جنریشن کو ہموار اور خودکار بناتا ہے۔        |
| **لچک**                 | مخصوص ضروریات کی بنیاد پر حسبِ ضرورت پرامپٹس بنانے کی اجازت دیتی ہے۔ | بڑے پیمانے پر نفاذ کے لیے زیادہ مؤثر۔                 |
| **پیچیدگی**            | پرامپٹس تیار کرنے اور ان میں تبدیلیاں کرنے کی ضرورت ہوتی ہے۔   | AI ایجنٹ کے آرکیٹیکچر میں ضم کرنا آسان ہے۔              |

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

مطابقت کا جائزہ لینا AI ایجنٹ کی کارکردگی کا ایک اہم پہلو ہے۔ یہ یقینی بناتا ہے کہ ایجنٹ کی بازیافت کردہ اور تیار کردہ معلومات صارف کے لیے مناسب، درست اور مفید ہوں۔ آئیے، عملی مثالوں اور تکنیکوں سمیت، AI ایجنٹس میں مطابقت کا جائزہ لینے کے طریقے دیکھتے ہیں۔

#### مطابقت کے جائزے کے بنیادی تصورات

1. **سیاق و سباق سے آگاہی**:
   - متعلقہ معلومات بازیافت کرنے اور تیار کرنے کے لیے ایجنٹ کو صارف کے سوال کا سیاق و سباق سمجھنا ضروری ہے۔
   - مثال: اگر صارف "پیرس کے بہترین ریستوراں" پوچھے تو ایجنٹ کو صارف کی ترجیحات، مثلاً کھانے کی قسم اور بجٹ، مدنظر رکھنی چاہئیں۔

2. **درستگی**:
   - ایجنٹ کی فراہم کردہ معلومات حقیقت کے لحاظ سے درست اور تازہ ترین ہونی چاہئیں۔
   - مثال: پرانی یا بند ہو چکی جگہوں کے بجائے اس وقت کھلے ہوئے اور اچھے جائزوں والے ریستوراں تجویز کرنا۔

3. **صارف کا ارادہ**:
   - سب سے زیادہ متعلقہ معلومات فراہم کرنے کے لیے ایجنٹ کو سوال کے پیچھے صارف کے ارادے کا اندازہ لگانا چاہیے۔
   - مثال: اگر صارف "کم بجٹ والے ہوٹل" پوچھے تو ایجنٹ کو سستے اختیارات کو ترجیح دینی چاہیے۔

4. **آراء کا دور**:
   - صارف کی آراء مسلسل جمع کرنے اور ان کا تجزیہ کرنے سے ایجنٹ کو مطابقت جانچنے کا اپنا عمل بہتر بنانے میں مدد ملتی ہے۔
   - مثال: مستقبل کے جوابات بہتر بنانے کے لیے سابقہ سفارشات پر صارف کی درجہ بندی اور آراء شامل کرنا۔

#### مطابقت کے جائزے کی عملی تکنیکیں

1. **مطابقت کی اسکورنگ**:
   - ہر بازیافت شدہ آئٹم کو اس بنیاد پر مطابقت کا اسکور دیں کہ وہ صارف کے سوال اور ترجیحات سے کس حد تک میل کھاتا ہے۔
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

2. **فلٹر کرنا اور درجہ بندی کرنا**:
   - غیر متعلقہ آئٹمز کو چھانٹ کر نکالیں اور باقی آئٹمز کو ان کے مطابقت کے اسکور کی بنیاد پر درجہ بند کریں۔
   - مثال:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **قدرتی زبان کی پروسیسنگ (NLP)**:
   - صارف کا سوال سمجھنے اور متعلقہ معلومات بازیافت کرنے کے لیے NLP تکنیکیں استعمال کریں۔
   - مثال:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **صارف کی آراء کا انضمام**:
   - فراہم کردہ سفارشات پر صارف کی آراء جمع کریں اور مستقبل میں مطابقت کے جائزوں کو بہتر بنانے کے لیے ان کا استعمال کریں۔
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

یہاں ایک عملی مثال دی گئی ہے کہ ٹریول ایجنٹ سفری سفارشات کی مطابقت کا جائزہ کیسے لے سکتا ہے:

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

### ارادے کے ساتھ تلاش

ارادے کے ساتھ تلاش کرنے میں صارف کے سوال کے پیچھے موجود بنیادی مقصد یا ہدف کو سمجھنا اور اس کی تشریح کرنا شامل ہے، تاکہ سب سے زیادہ متعلقہ اور مفید معلومات بازیافت اور تیار کی جا سکیں۔ یہ طریقہ محض کلیدی الفاظ کی مطابقت سے آگے بڑھتا ہے اور صارف کی حقیقی ضروریات اور سیاق و سباق کو سمجھنے پر توجہ دیتا ہے۔

#### ارادے کے ساتھ تلاش کے بنیادی تصورات

1. **صارف کے ارادے کو سمجھنا**:
   - صارف کے ارادے کو تین بنیادی اقسام میں تقسیم کیا جا سکتا ہے: معلوماتی، نیویگیشنل، اور لین دین سے متعلق۔
     - **معلوماتی ارادہ**: صارف کسی موضوع کے بارے میں معلومات چاہتا ہے (مثلاً، "پیرس کے بہترین عجائب گھر کون سے ہیں؟")۔
     - **نیویگیشنل ارادہ**: صارف کسی مخصوص ویب سائٹ یا صفحے پر جانا چاہتا ہے (مثلاً، "لوور میوزیم کی سرکاری ویب سائٹ")۔
     - **لین دین سے متعلق ارادہ**: صارف کوئی لین دین کرنا چاہتا ہے، جیسے پرواز بک کرنا یا خریداری کرنا (مثلاً، "پیرس کے لیے پرواز بک کریں")۔

2. **سیاق و سباق سے آگاہی**:
   - صارف کے سوال کے سیاق و سباق کا تجزیہ کرنے سے اس کے ارادے کی درست شناخت میں مدد ملتی ہے۔ اس میں سابقہ بات چیت، صارف کی ترجیحات، اور موجودہ سوال کی مخصوص تفصیلات کو مدنظر رکھنا شامل ہے۔

3. **قدرتی زبان کی پروسیسنگ (NLP)**:
   - صارفین کے فراہم کردہ قدرتی زبان کے سوالات کو سمجھنے اور ان کی تشریح کرنے کے لیے NLP تکنیکیں استعمال کی جاتی ہیں۔ اس میں ہستیوں کی شناخت، جذبات کا تجزیہ، اور سوال کی تجزیہ کاری جیسے کام شامل ہیں۔

4. **ذاتی نوعیت**:
   - صارف کی سابقہ سرگرمی، ترجیحات اور آراء کی بنیاد پر تلاش کے نتائج کو ذاتی نوعیت دینے سے بازیافت شدہ معلومات کی مطابقت بڑھ جاتی ہے۔

#### عملی مثال: ٹریول ایجنٹ میں ارادے کے ساتھ تلاش

آئیے ٹریول ایجنٹ کی مثال لیتے ہیں تاکہ دیکھیں کہ ارادے کے ساتھ تلاش کو کیسے نافذ کیا جا سکتا ہے۔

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

4. **نتائج تلاش کرنا اور ذاتی نوعیت کے مطابق بنانا**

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

کوڈ تیار کرنے والے ایجنٹس پیچیدہ مسائل حل کرنے اور کام خودکار بنانے کے لیے کوڈ لکھنے اور چلانے میں AI ماڈلز کا استعمال کرتے ہیں۔

### کوڈ تیار کرنے والے ایجنٹس

کوڈ تیار کرنے والے ایجنٹس کوڈ لکھنے اور چلانے کے لیے تخلیقی AI ماڈلز کا استعمال کرتے ہیں۔ یہ ایجنٹس مختلف پروگرامنگ زبانوں میں کوڈ تیار کرکے اور چلا کر پیچیدہ مسائل حل کر سکتے ہیں، کام خودکار بنا سکتے ہیں اور قیمتی بصیرتیں فراہم کر سکتے ہیں۔

#### عملی اطلاقات

1. **خودکار کوڈ کی تیاری**: مخصوص کاموں، جیسے ڈیٹا کا تجزیہ، ویب سکریپنگ یا مشین لرننگ کے لیے کوڈ کے ٹکڑے تیار کریں۔
2. **RAG کے طور پر SQL**: ڈیٹا بیس سے ڈیٹا بازیافت کرنے اور اس میں ردوبدل کرنے کے لیے SQL کوئریز استعمال کریں۔
3. **مسائل کا حل**: مخصوص مسائل، جیسے الگورتھمز کو بہتر بنانا یا ڈیٹا کا تجزیہ کرنا، حل کرنے کے لیے کوڈ بنائیں اور چلائیں۔

#### مثال: ڈیٹا کے تجزیے کے لیے کوڈ تیار کرنے والا ایجنٹ

تصور کریں کہ آپ کوڈ تیار کرنے والا ایک ایجنٹ ڈیزائن کر رہے ہیں۔ یہ اس طرح کام کر سکتا ہے:

1. **کام**: رجحانات اور پیٹرنز کی شناخت کے لیے ڈیٹا سیٹ کا تجزیہ کریں۔
2. **اقدامات**:
   - ڈیٹا سیٹ کو ڈیٹا کے تجزیے کے ٹول میں لوڈ کریں۔
   - ڈیٹا کو فلٹر اور مجموعی شکل دینے کے لیے SQL کوئریز تیار کریں۔
   - کوئریز چلائیں اور نتائج بازیافت کریں۔
   - بصری نمائندگی اور بصیرتیں تیار کرنے کے لیے نتائج استعمال کریں۔
3. **درکار وسائل**: ڈیٹا سیٹ، ڈیٹا کے تجزیے کے ٹولز اور SQL صلاحیتوں تک رسائی۔
4. **تجربہ**: مستقبل کے تجزیوں کی درستگی اور مطابقت بہتر بنانے کے لیے ماضی کے تجزیوں کے نتائج استعمال کریں۔

### مثال: ٹریول ایجنٹ کے لیے کوڈ تیار کرنے والا ایجنٹ

اس مثال میں، ہم Travel Agent نامی کوڈ تیار کرنے والا ایک ایجنٹ ڈیزائن کریں گے، جو کوڈ تیار کرکے اور چلا کر صارفین کو اپنے سفر کی منصوبہ بندی میں مدد دے گا۔ یہ ایجنٹ تخلیقی AI استعمال کرتے ہوئے سفر کے اختیارات حاصل کرنے، نتائج فلٹر کرنے اور سفر کا پروگرام مرتب کرنے جیسے کام انجام دے سکتا ہے۔

#### کوڈ تیار کرنے والے ایجنٹ کا جائزہ

1. **صارف کی ترجیحات جمع کرنا**: صارف کی فراہم کردہ معلومات جمع کرتا ہے، جیسے منزل، سفر کی تاریخیں، بجٹ اور دلچسپیاں۔
2. **ڈیٹا حاصل کرنے کے لیے کوڈ تیار کرنا**: پروازوں، ہوٹلوں اور سیاحتی مقامات کے بارے میں ڈیٹا بازیافت کرنے کے لیے کوڈ کے ٹکڑے تیار کرتا ہے۔
3. **تیار کردہ کوڈ چلانا**: تازہ ترین معلومات حاصل کرنے کے لیے تیار کردہ کوڈ چلاتا ہے۔
4. **سفر کا پروگرام تیار کرنا**: حاصل کردہ ڈیٹا کو ذاتی نوعیت کے سفری منصوبے میں مرتب کرتا ہے۔
5. **آراء کی بنیاد پر ترمیم کرنا**: صارف کی رائے وصول کرتا ہے اور نتائج کو بہتر بنانے کے لیے ضرورت پڑنے پر کوڈ دوبارہ تیار کرتا ہے۔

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

4. **سفر کا پروگرام تیار کرنا**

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

5. **آراء کی بنیاد پر ترمیم کرنا**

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

جدول کی اسکیما کی بنیاد پر استدلال اور ماحول سے آگاہی سے فائدہ اٹھا کر کوئری تیار کرنے کے عمل کو واقعی بہتر بنایا جا سکتا ہے۔

یہاں اس کی ایک مثال ہے:

1. **اسکیما کو سمجھنا**: نظام جدول کی اسکیما کو سمجھے گا اور کوئری تیار کرنے کے عمل کی بنیاد کے طور پر یہ معلومات استعمال کرے گا۔
2. **آراء کی بنیاد پر ترمیم کرنا**: نظام آراء کی بنیاد پر صارف کی ترجیحات میں ترمیم کرے گا اور استدلال کرے گا کہ اسکیما کے کن خانوں کو اپ ڈیٹ کرنا ضروری ہے۔
3. **کوئریز تیار کرنا اور چلانا**: نظام نئی ترجیحات کی بنیاد پر پروازوں اور ہوٹلوں کا اپ ڈیٹ شدہ ڈیٹا حاصل کرنے کے لیے کوئریز تیار کرے گا اور چلائے گا۔

ذیل میں Python کوڈ کی ایک اپ ڈیٹ شدہ مثال ہے جس میں یہ تصورات شامل ہیں:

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

#### وضاحت - آراء کی بنیاد پر بکنگ

1. **اسکیما سے آگاہی**: `schema` ڈکشنری یہ بتاتی ہے کہ آراء کی بنیاد پر ترجیحات میں کیسے ترمیم کی جانی چاہیے۔ اس میں `favorites` اور `avoid` جیسے خانے، اور ان کے مطابق کی جانے والی ترامیم شامل ہیں۔
2. **ترجیحات میں ترمیم کرنا (`adjust_based_on_feedback` طریقہ)**: یہ طریقہ صارف کی آراء اور اسکیما کی بنیاد پر ترجیحات میں ترمیم کرتا ہے۔
3. **ماحول کی بنیاد پر ترامیم (`adjust_based_on_environment` طریقہ)**: یہ طریقہ اسکیما اور آراء کی بنیاد پر ترامیم کو حسب ضرورت بناتا ہے۔
4. **کوئریز تیار کرنا اور چلانا**: نظام ترمیم شدہ ترجیحات کی بنیاد پر پروازوں اور ہوٹلوں کا اپ ڈیٹ شدہ ڈیٹا حاصل کرنے کے لیے کوڈ تیار کرتا ہے اور ان کوئریز کے چلنے کی نقل کرتا ہے۔
5. **سفر کا پروگرام تیار کرنا**: نظام پروازوں، ہوٹلوں اور سیاحتی مقامات کے نئے ڈیٹا کی بنیاد پر اپ ڈیٹ شدہ سفری پروگرام تیار کرتا ہے۔

نظام کو ماحول سے آگاہ بنا کر اور اسکیما کی بنیاد پر استدلال کرکے، یہ زیادہ درست اور متعلقہ کوئریز تیار کر سکتا ہے، جس سے سفر کی بہتر تجاویز اور صارف کے لیے زیادہ ذاتی نوعیت کا تجربہ ممکن ہوتا ہے۔

### بازیافت سے تقویت یافتہ تخلیق (RAG) کی تکنیک کے طور پر SQL کا استعمال

SQL (Structured Query Language) ڈیٹا بیس کے ساتھ تعامل کرنے کا ایک طاقتور ٹول ہے۔ بازیافت سے تقویت یافتہ تخلیق (RAG) کے طریقۂ کار کے حصے کے طور پر استعمال ہونے پر، SQL ڈیٹا بیس سے متعلقہ ڈیٹا بازیافت کرکے AI ایجنٹس میں جوابات یا اقدامات کی تیاری اور رہنمائی کر سکتا ہے۔ آئیے دیکھتے ہیں کہ Travel Agent کے تناظر میں SQL کو RAG کی تکنیک کے طور پر کیسے استعمال کیا جا سکتا ہے۔

#### اہم تصورات

1. **ڈیٹا بیس کے ساتھ تعامل**:
   - SQL کا استعمال ڈیٹا بیس سے کوئریز کرنے، متعلقہ معلومات بازیافت کرنے اور ڈیٹا میں ردوبدل کرنے کے لیے کیا جاتا ہے۔
   - مثال: سفری ڈیٹا بیس سے پروازوں کی تفصیلات، ہوٹلوں کی معلومات اور سیاحتی مقامات حاصل کرنا۔

2. **RAG کے ساتھ انضمام**:
   - SQL کوئریز صارف کی فراہم کردہ معلومات اور ترجیحات کی بنیاد پر تیار کی جاتی ہیں۔
   - پھر بازیافت کردہ ڈیٹا ذاتی نوعیت کی تجاویز یا اقدامات تیار کرنے کے لیے استعمال ہوتا ہے۔

3. **متحرک کوئری کی تیاری**:
   - AI ایجنٹ سیاق و سباق اور صارف کی ضروریات کی بنیاد پر متحرک SQL کوئریز تیار کرتا ہے۔
   - مثال: بجٹ، تاریخوں اور دلچسپیوں کی بنیاد پر نتائج فلٹر کرنے کے لیے SQL کوئریز کو حسب ضرورت بنانا۔

#### اطلاقات

- **خودکار کوڈ کی تیاری**: مخصوص کاموں کے لیے کوڈ کے ٹکڑے تیار کریں۔
- **RAG کے طور پر SQL**: ڈیٹا میں ردوبدل کے لیے SQL کوئریز استعمال کریں۔
- **مسائل کا حل**: مسائل حل کرنے کے لیے کوڈ بنائیں اور چلائیں۔

**مثال**:
ڈیٹا کے تجزیے کا ایک ایجنٹ:

1. **کام**: رجحانات تلاش کرنے کے لیے ڈیٹا سیٹ کا تجزیہ کریں۔
2. **اقدامات**:
   - ڈیٹا سیٹ لوڈ کریں۔
   - ڈیٹا فلٹر کرنے کے لیے SQL کوئریز تیار کریں۔
   - کوئریز چلائیں اور نتائج بازیافت کریں۔
   - بصری نمائندگی اور بصیرتیں تیار کریں۔
3. **وسائل**: ڈیٹا سیٹ تک رسائی، SQL صلاحیتیں۔
4. **تجربہ**: مستقبل کے تجزیوں کو بہتر بنانے کے لیے ماضی کے نتائج استعمال کریں۔

#### عملی مثال: Travel Agent میں SQL کا استعمال

1. **صارف کی ترجیحات جمع کرنا**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL کوئریز تیار کرنا**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL کوئریز چلانا**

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

#### SQL کوئریز کی مثالیں

1. **پرواز کی کوئری**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **ہوٹل کی کوئری**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **سیاحتی مقام کی کوئری**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

بازیافت سے تقویت یافتہ تخلیق (RAG) کی تکنیک کے حصے کے طور پر SQL سے فائدہ اٹھا کر، Travel Agent جیسے AI ایجنٹس درست اور ذاتی نوعیت کی تجاویز فراہم کرنے کے لیے متعلقہ ڈیٹا متحرک طور پر بازیافت اور استعمال کر سکتے ہیں۔

### مافوق الادراک کی مثال

تو مافوق الادراک کے نفاذ کو دکھانے کے لیے، آئیے ایک سادہ ایجنٹ بناتے ہیں جو کسی مسئلے کو حل کرتے ہوئے *اپنے فیصلہ سازی کے عمل پر غور کرتا ہے*۔ اس مثال میں، ہم ایک ایسا نظام بنائیں گے جہاں ایک ایجنٹ ہوٹل کے انتخاب کو بہتر بنانے کی کوشش کرتا ہے، لیکن پھر اپنے استدلال کا جائزہ لیتا ہے اور غلطی یا غیر موزوں انتخاب کرنے پر اپنی حکمت عملی میں ترمیم کرتا ہے۔

ہم اسے ایک بنیادی مثال کے ذریعے نقل کریں گے جہاں ایجنٹ قیمت اور معیار کے امتزاج کی بنیاد پر ہوٹل منتخب کرتا ہے، لیکن اپنے فیصلوں پر "غور" کرکے اسی کے مطابق ترمیم بھی کرتا ہے۔

#### یہ مافوق الادراک کی وضاحت کیسے کرتا ہے:

1. **ابتدائی فیصلہ**: ایجنٹ معیار پر پڑنے والے اثر کو سمجھے بغیر سب سے سستا ہوٹل منتخب کرے گا۔
2. **غور و فکر اور جائزہ**: ابتدائی انتخاب کے بعد، ایجنٹ صارف کی رائے کی مدد سے جانچے گا کہ آیا ہوٹل ایک "برا" انتخاب ہے۔ اگر اسے معلوم ہو کہ ہوٹل کا معیار بہت کم تھا، تو وہ اپنے استدلال پر غور کرے گا۔
3. **حکمت عملی میں ترمیم**: ایجنٹ غور و فکر کی بنیاد پر اپنی حکمت عملی میں ترمیم کرتا ہے اور "سب سے سستا" سے "highest_quality" پر منتقل ہو جاتا ہے، جس سے آئندہ مراحل میں اس کا فیصلہ سازی کا عمل بہتر ہوتا ہے۔

اس کی ایک مثال یہ ہے:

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

#### ایجنٹس کی مافوق الادراکی صلاحیتیں

یہاں اہم بات ایجنٹ کی یہ صلاحیت ہے کہ وہ:
- اپنے پچھلے انتخاب اور فیصلہ سازی کے عمل کا جائزہ لے۔
- اس غور و فکر کی بنیاد پر اپنی حکمت عملی میں ترمیم کرے، یعنی مافوق الادراک کو عملی جامہ پہنائے۔

یہ مافوق الادراک کی ایک سادہ شکل ہے جس میں نظام اندرونی آراء کی بنیاد پر اپنے استدلال کے عمل میں ترمیم کرنے کی صلاحیت رکھتا ہے۔

### نتیجہ

مافوق الادراک ایک طاقتور ٹول ہے جو AI ایجنٹس کی صلاحیتوں میں نمایاں اضافہ کر سکتا ہے۔ مافوق الادراکی عمل شامل کرکے، آپ زیادہ ذہین، موافق اور مؤثر ایجنٹس ڈیزائن کر سکتے ہیں۔ AI ایجنٹس میں مافوق الادراک کی دلچسپ دنیا کو مزید دریافت کرنے کے لیے اضافی وسائل استعمال کریں۔

### مافوق الادراک کے ڈیزائن پیٹرن کے بارے میں مزید سوالات ہیں؟

دوسرے سیکھنے والوں سے ملنے، دفتری اوقات میں شرکت کرنے اور AI ایجنٹس سے متعلق اپنے سوالات کے جوابات حاصل کرنے کے لیے [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) میں شامل ہوں۔

## پچھلا سبق

[ملٹی ایجنٹ ڈیزائن پیٹرن](../08-multi-agent/README.md)

## اگلا سبق

[پروڈکشن میں AI ایجنٹس](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->