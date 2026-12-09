[![تصميم متعدد الوكلاء](../../../translated_images/ar/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_
# ما وراء المعرفة لدى وكلاء الذكاء الاصطناعي

## مقدمة

هذا [دفتر ملاحظات Python](./code_samples/09-python-agent-framework.ipynb) يعمل ضمن مشروع Foundry باستخدام تسجيل الدخول عبر CLI. اتبع [إعداد الدورة](../00-course-setup/README.md#verify-your-setup)؛ ولا يلزم استخدام مفتاح API المعروض في مثال منفصل أدناه لتشغيل دفتر الملاحظات.

مرحبًا بكم في درس ما وراء المعرفة لدى وكلاء الذكاء الاصطناعي! صُمم هذا الفصل للمبتدئين المهتمين بكيفية تفكير وكلاء الذكاء الاصطناعي في عمليات تفكيرهم. بنهاية هذا الدرس، ستفهم المفاهيم الأساسية وستتمكن من تطبيق ما وراء المعرفة في تصميم وكلاء الذكاء الاصطناعي باستخدام أمثلة عملية.

## أهداف التعلم

بعد إكمال هذا الدرس، ستتمكن من:

1. فهم آثار حلقات الاستدلال في تعريفات الوكلاء.
2. استخدام تقنيات التخطيط والتقييم لمساعدة الوكلاء على تصحيح أخطائهم بأنفسهم.
3. إنشاء وكلائك القادرين على معالجة التعليمات البرمجية لإنجاز المهام.

## مقدمة إلى ما وراء المعرفة

تشير ما وراء المعرفة إلى العمليات المعرفية العليا التي تتضمن التفكير في طريقة تفكير المرء. وبالنسبة إلى وكلاء الذكاء الاصطناعي، يعني ذلك القدرة على تقييم أفعالهم وتعديلها بناءً على الوعي الذاتي والخبرات السابقة. تُعد ما وراء المعرفة، أو «التفكير في التفكير»، مفهومًا مهمًا في تطوير أنظمة الذكاء الاصطناعي القائمة على الوكلاء. وهي تتضمن وعي أنظمة الذكاء الاصطناعي بعملياتها الداخلية وقدرتها على مراقبة سلوكها وتنظيمه وتكييفه وفقًا لذلك. يشبه هذا ما نفعله عندما نستشف الأجواء أو نتأمل مشكلة. ويمكن لهذا الوعي الذاتي أن يساعد أنظمة الذكاء الاصطناعي على اتخاذ قرارات أفضل، واكتشاف الأخطاء، وتحسين أدائها بمرور الوقت، رابطًا ذلك مجددًا باختبار تورينغ والنقاش حول احتمال سيطرة الذكاء الاصطناعي.

في سياق أنظمة الذكاء الاصطناعي القائمة على الوكلاء، يمكن لما وراء المعرفة أن يساعد في معالجة عدة تحديات، منها:
- الشفافية: ضمان قدرة أنظمة الذكاء الاصطناعي على شرح استدلالها وقراراتها.
- الاستدلال: تعزيز قدرة أنظمة الذكاء الاصطناعي على تركيب المعلومات واتخاذ قرارات سليمة.
- التكيف: تمكين أنظمة الذكاء الاصطناعي من التكيف مع البيئات الجديدة والظروف المتغيرة.
- الإدراك: تحسين دقة أنظمة الذكاء الاصطناعي في التعرف على البيانات الواردة من بيئتها وتفسيرها.

### ما المقصود بما وراء المعرفة؟

ما وراء المعرفة، أو «التفكير في التفكير»، عملية معرفية عليا تتضمن الوعي الذاتي والتنظيم الذاتي للعمليات المعرفية للفرد. وفي مجال الذكاء الاصطناعي، تمكّن ما وراء المعرفة الوكلاء من تقييم استراتيجياتهم وأفعالهم وتكييفها، مما يحسن قدراتهم على حل المشكلات واتخاذ القرارات. ومن خلال فهم ما وراء المعرفة، يمكنك تصميم وكلاء ذكاء اصطناعي أكثر ذكاءً وقدرةً على التكيف وكفاءةً. وفي التطبيق الحقيقي لما وراء المعرفة، سترى الذكاء الاصطناعي يستدل صراحةً بشأن استدلاله الخاص.

مثال: «أعطيت الأولوية للرحلات الأرخص لأن… ربما فاتتني الرحلات المباشرة، لذا دعني أتحقق مجددًا».
تتبّع كيفية اختياره مسارًا معينًا أو سبب اختياره له.
- ملاحظة أنه ارتكب أخطاء لأنه اعتمد أكثر من اللازم على تفضيلات المستخدم من المرة السابقة، ولذلك يغيّر استراتيجية اتخاذ القرار، لا التوصية النهائية فحسب.
- تشخيص أنماط مثل: «كلما رأيت المستخدم يذكر أن المكان مزدحم جدًا، ينبغي ألا أكتفي بحذف بعض المعالم، بل عليّ أيضًا أن أدرك أن منهجي في اختيار أبرز المعالم معيب إذا كنت أرتبها دائمًا حسب الشعبية».

### أهمية ما وراء المعرفة لدى وكلاء الذكاء الاصطناعي

تؤدي ما وراء المعرفة دورًا محوريًا في تصميم وكلاء الذكاء الاصطناعي لعدة أسباب:

![أهمية ما وراء المعرفة](../../../translated_images/ar/importance-of-metacognition.b381afe9aae352f7.webp)

- التأمل الذاتي: يستطيع الوكلاء تقييم أدائهم وتحديد الجوانب التي تحتاج إلى تحسين.
- القدرة على التكيف: يستطيع الوكلاء تعديل استراتيجياتهم استنادًا إلى الخبرات السابقة والبيئات المتغيرة.
- تصحيح الأخطاء: يستطيع الوكلاء اكتشاف الأخطاء وتصحيحها تلقائيًا، مما يؤدي إلى نتائج أدق.
- إدارة الموارد: يستطيع الوكلاء تحسين استخدام الموارد، مثل الوقت والقدرة الحاسوبية، من خلال التخطيط لأفعالهم وتقييمها.

## مكونات وكيل الذكاء الاصطناعي

قبل الخوض في عمليات ما وراء المعرفة، من الضروري فهم المكونات الأساسية لوكيل الذكاء الاصطناعي. يتكون وكيل الذكاء الاصطناعي عادةً من:

- الشخصية: شخصية الوكيل وسماته التي تحدد كيفية تفاعله مع المستخدمين.
- الأدوات: قدرات الوكيل ووظائفه التي يمكنه تنفيذها.
- المهارات: المعارف والخبرات التي يمتلكها الوكيل.

تعمل هذه المكونات معًا لتكوين «وحدة خبرة» قادرة على تنفيذ مهام محددة.

**مثال**:
تأمل وكيل سفر، أي خدمة وكلاء لا تكتفي بالتخطيط لعطلتك، بل تعدّل مسارها أيضًا استنادًا إلى البيانات الآنية وتجارب رحلات العملاء السابقة.

### مثال: ما وراء المعرفة في خدمة وكيل سفر

تخيل أنك تصمم خدمة وكيل سفر مدعومة بالذكاء الاصطناعي. يساعد هذا الوكيل، «وكيل السفر»، المستخدمين على التخطيط لعطلاتهم. ولتضمين ما وراء المعرفة، يحتاج وكيل السفر إلى تقييم أفعاله وتعديلها استنادًا إلى الوعي الذاتي والخبرات السابقة. إليك كيف يمكن لما وراء المعرفة أن تؤدي دورًا:

#### المهمة الحالية

المهمة الحالية هي مساعدة مستخدم على التخطيط لرحلة إلى باريس.

#### خطوات إنجاز المهمة

1. **جمع تفضيلات المستخدم**: اسأل المستخدم عن مواعيد سفره وميزانيته واهتماماته (مثل المتاحف والمأكولات والتسوق)وأي متطلبات محددة.
2. **استرجاع المعلومات**: ابحث عن خيارات الرحلات الجوية وأماكن الإقامة والمعالم والمطاعم التي تناسب تفضيلات المستخدم.
3. **إنشاء التوصيات**: قدّم برنامج رحلة مخصصًا يتضمن تفاصيل الرحلات الجوية وحجوزات الفنادق والأنشطة المقترحة.
4. **التعديل بناءً على الملاحظات**: اطلب من المستخدم إبداء رأيه في التوصيات وأجرِ التعديلات اللازمة.

#### الموارد المطلوبة

- إمكانية الوصول إلى قواعد بيانات حجز الرحلات الجوية والفنادق.
- معلومات عن معالم باريس ومطاعمها.
- بيانات ملاحظات المستخدم من التفاعلات السابقة.

#### الخبرة والتأمل الذاتي

يستخدم وكيل السفر ما وراء المعرفة لتقييم أدائه والتعلم من الخبرات السابقة. على سبيل المثال:

1. **تحليل ملاحظات المستخدم**: يراجع وكيل السفر ملاحظات المستخدم لمعرفة التوصيات التي لاقت استحسانًا وتلك التي لم تلقه، ثم يعدّل اقتراحاته المستقبلية وفقًا لذلك.
2. **القدرة على التكيف**: إذا سبق أن ذكر المستخدم أنه لا يحب الأماكن المزدحمة، فسيتجنب وكيل السفر مستقبلًا اقتراح المواقع السياحية الشهيرة خلال ساعات الذروة.
3. **تصحيح الأخطاء**: إذا ارتكب وكيل السفر خطأً في حجز سابق، مثل اقتراح فندق ممتلئ، فسيتعلم التحقق من التوافر بدقة أكبر قبل تقديم التوصيات.

#### مثال عملي للمطورين

إليك مثالًا مبسطًا لما قد تبدو عليه شيفرة وكيل السفر عند تضمين ما وراء المعرفة:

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

#### أهمية ما وراء المعرفة

- **التأمل الذاتي**: يستطيع الوكلاء تحليل أدائهم وتحديد الجوانب التي تحتاج إلى تحسين.
- **القدرة على التكيف**: يستطيع الوكلاء تعديل استراتيجياتهم استنادًا إلى الملاحظات والظروف المتغيرة.
- **تصحيح الأخطاء**: يستطيع الوكلاء اكتشاف الأخطاء وتصحيحها تلقائيًا.
- **إدارة الموارد**: يستطيع الوكلاء تحسين استخدام الموارد، مثل الوقت والقدرة الحاسوبية.

من خلال تضمين ما وراء المعرفة، يستطيع وكيل السفر تقديم توصيات سفر أكثر تخصيصًا ودقة، مما يعزز تجربة المستخدم الإجمالية.

---

## ٢. التخطيط لدى الوكلاء

التخطيط مكوّن أساسي من سلوك وكلاء الذكاء الاصطناعي. ويتضمن تحديد الخطوات اللازمة لتحقيق هدف، مع مراعاة الحالة الراهنة والموارد والعقبات المحتملة.

### عناصر التخطيط

- **المهمة الحالية**: حدّد المهمة بوضوح.
- **خطوات إنجاز المهمة**: قسّم المهمة إلى خطوات يمكن إدارتها.
- **الموارد المطلوبة**: حدّد الموارد اللازمة.
- **الخبرة**: استفد من الخبرات السابقة لتوجيه التخطيط.

**مثال**:
فيما يلي الخطوات التي ينبغي لوكيل السفر اتخاذها لمساعدة المستخدم على التخطيط لرحلته بفاعلية:

### خطوات وكيل السفر

1. **جمع تفضيلات المستخدم**
   - اطلب من المستخدم تفاصيل عن مواعيد سفره وميزانيته واهتماماته وأي متطلبات محددة.
   - أمثلة: «متى تخطط للسفر؟» «ما نطاق ميزانيتك؟» «ما الأنشطة التي تستمتع بها في العطلة؟»

2. **استرجاع المعلومات**
   - ابحث عن خيارات السفر المناسبة بناءً على تفضيلات المستخدم.
   - **الرحلات الجوية**: ابحث عن رحلات جوية متاحة ضمن ميزانية المستخدم وفي مواعيد السفر التي يفضلها.
   - **أماكن الإقامة**: ابحث عن فنادق أو عقارات للإيجار تلائم تفضيلات المستخدم من حيث الموقع والسعر ووسائل الراحة.
   - **المعالم والمطاعم**: حدّد المعالم والأنشطة وخيارات تناول الطعام الشائعة التي تتوافق مع اهتمامات المستخدم.

3. **إنشاء التوصيات**
   - اجمع المعلومات المسترجعة في برنامج رحلة مخصص.
   - قدّم تفاصيل مثل خيارات الرحلات الجوية وحجوزات الفنادق والأنشطة المقترحة، مع الحرص على تكييف التوصيات لتناسب تفضيلات المستخدم.

4. **عرض برنامج الرحلة على المستخدم**
   - اعرض برنامج الرحلة المقترح على المستخدم لمراجعته.
   - مثال: «إليك برنامج رحلة مقترحًا لرحلتك إلى باريس. يتضمن تفاصيل الرحلات الجوية وحجوزات الفنادق وقائمة بالأنشطة والمطاعم المقترحة. أخبرني برأيك!"

5. **جمع الملاحظات**
   - اطلب من المستخدم إبداء رأيه في برنامج الرحلة المقترح.
   - أمثلة: «هل تعجبك خيارات الرحلات الجوية؟» «هل يناسبك الفندق؟» «هل هناك أنشطة ترغب في إضافتها أو حذفها؟»

6. **التعديل بناءً على الملاحظات**
   - عدّل برنامج الرحلة استنادًا إلى ملاحظات المستخدم.
   - أجرِ التغييرات اللازمة على توصيات الرحلات الجوية وأماكن الإقامة والأنشطة لتناسب تفضيلات المستخدم بشكل أفضل.

7. **التأكيد النهائي**
   - اعرض برنامج الرحلة المحدّث على المستخدم للحصول على تأكيده النهائي.
   - مثال: «أجريت التعديلات بناءً على ملاحظاتك. إليك برنامج الرحلة المحدّث. هل يبدو كل شيء مناسبًا لك؟»

8. **حجز الحجوزات وتأكيدها**
   - بعد موافقة المستخدم على برنامج الرحلة، ابدأ بحجز الرحلات الجوية وأماكن الإقامة وأي أنشطة مخطط لها مسبقًا.
   - أرسل تفاصيل التأكيد إلى المستخدم.

9. **تقديم الدعم المستمر**
   - ابقَ متاحًا لمساعدة المستخدم في أي تغييرات أو طلبات إضافية قبل الرحلة وأثناءها.
   - مثال: «إذا احتجت إلى أي مساعدة إضافية أثناء رحلتك، فلا تتردد في التواصل معي في أي وقت!"

### تفاعل نموذجي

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

## ٣. نظام RAG التصحيحي

لنبدأ أولًا بفهم الفرق بين أداة RAG والتحميل الاستباقي للسياق

![RAG مقابل تحميل السياق](../../../translated_images/ar/rag-vs-context.9eae588520c00921.webp)

### التوليد المعزز بالاسترجاع (RAG)

يجمع RAG بين نظام للاسترجاع ونموذج توليدي. عند إرسال استعلام، يسترجع نظام الاسترجاع مستندات أو بيانات ذات صلة من مصدر خارجي، وتُستخدم المعلومات المسترجعة لتعزيز مدخلات النموذج التوليدي. ويساعد ذلك النموذج على إنشاء إجابات أدق وأكثر صلة بالسياق.

في نظام RAG، يسترجع الوكيل معلومات ذات صلة من قاعدة معرفية ويستخدمها لإنشاء إجابات أو إجراءات مناسبة.

### نهج RAG التصحيحي

يركز نهج RAG التصحيحي على استخدام تقنيات RAG لتصحيح الأخطاء وتحسين دقة وكلاء الذكاء الاصطناعي. ويتضمن ذلك:

1. **تقنية صياغة المطالبات**: استخدام مطالبات محددة لتوجيه الوكيل إلى استرجاع المعلومات ذات الصلة.
2. **الأداة**: تطبيق خوارزميات وآليات تمكّن الوكيل من تقييم مدى صلة المعلومات المسترجعة وإنشاء إجابات دقيقة.
3. **التقييم**: تقييم أداء الوكيل باستمرار وإجراء التعديلات لتحسين دقته وكفاءته.

#### مثال: RAG التصحيحي لدى وكيل بحث

تأمل وكيل بحث يسترجع معلومات من الويب للإجابة عن استفسارات المستخدمين. قد يتضمن نهج RAG التصحيحي ما يلي:

1. **تقنية صياغة المطالبات**: صياغة استعلامات البحث بناءً على مدخلات المستخدم.
2. **الأداة**: استخدام خوارزميات معالجة اللغة الطبيعية والتعلم الآلي لترتيب نتائج البحث وتصفيتها.
3. **التقييم**: تحليل ملاحظات المستخدم لتحديد مواطن عدم الدقة في المعلومات المسترجعة وتصحيحها.

### RAG التصحيحي لدى وكيل السفر

RAG التصحيحي (التوليد المعزز بالاسترجاع) يعزز قدرة الذكاء الاصطناعي على استرجاع المعلومات وإنشائها مع تصحيح أي معلومات غير دقيقة. لنرَ كيف يمكن لوكيل السفر استخدام نهج RAG التصحيحي لتقديم توصيات سفر أدق وأكثر صلة.

ويتضمن ذلك:

- **تقنية صياغة المطالبات:** استخدام مطالبات محددة لتوجيه الوكيل إلى استرجاع المعلومات ذات الصلة.
- **الأداة:** تطبيق خوارزميات وآليات تمكّن الوكيل من تقييم مدى صلة المعلومات المسترجعة وإنشاء إجابات دقيقة.
- **التقييم:** تقييم أداء الوكيل باستمرار وإجراء التعديلات لتحسين دقته وكفاءته.

#### خطوات تطبيق RAG التصحيحي لدى وكيل السفر

1. **التفاعل الأولي مع المستخدم**
   - يجمع وكيل السفر التفضيلات الأولية للمستخدم، مثل الوجهة ومواعيد السفر والميزانية والاهتمامات.
   - مثال:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **استرجاع المعلومات**
   - يسترجع وكيل السفر معلومات عن الرحلات الجوية وأماكن الإقامة والمعالم والمطاعم بناءً على تفضيلات المستخدم.
   - مثال:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **إنشاء التوصيات الأولية**
   - يستخدم وكيل السفر المعلومات المسترجعة لإنشاء برنامج رحلة مخصص.
   - مثال:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **جمع ملاحظات المستخدم**
   - يطلب وكيل السفر من المستخدم إبداء رأيه في التوصيات الأولية.
   - مثال:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **عملية RAG التصحيحية**
   - **تقنية صياغة المطالبات**: يصوغ وكيل السفر استعلامات بحث جديدة استنادًا إلى ملاحظات المستخدم.
     - مثال:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **الأداة**: يستخدم وكيل السفر خوارزميات لترتيب نتائج البحث الجديدة وتصفيتها، مع التركيز على مدى صلتها استنادًا إلى ملاحظات المستخدم.
     - مثال:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **التقييم**: يقيّم وكيل السفر باستمرار مدى صلة توصياته ودقتها، من خلال تحليل ملاحظات المستخدم وإجراء التعديلات اللازمة.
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

#### مثال عملي

إليك مثالًا مبسطًا لشيفرة Python تتضمن نهج RAG التصحيحي لدى وكيل السفر:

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

### تحميل السياق مسبقًا

يتضمن تحميل السياق مسبقًا تحميل سياق أو معلومات أساسية ذات صلة إلى النموذج قبل معالجة استعلام. وهذا يعني أن النموذج يستطيع الوصول إلى هذه المعلومات منذ البداية، ما قد يساعده على إنشاء إجابات أكثر استنارة دون الحاجة إلى استرجاع بيانات إضافية أثناء العملية.

إليك مثالًا مبسطًا لما قد يبدو عليه تحميل السياق مسبقًا لتطبيق وكيل سفر بلغة Python:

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

#### الشرح

1. **التهيئة (الطريقة `__init__`)**: تحمّل الفئة `TravelAgent` مسبقًا قاموسًا يتضمن معلومات عن وجهات شهيرة مثل باريس وطوكيو ونيويورك وسيدني. يتضمن هذا القاموس تفاصيل مثل البلد والعملة واللغة وأهم المعالم السياحية لكل وجهة.

2. **استرجاع المعلومات (الطريقة `get_destination_info`)**: عندما يستفسر مستخدم عن وجهة محددة، تجلب الطريقة `get_destination_info` المعلومات ذات الصلة من قاموس السياق المحمّل مسبقًا.

بتحميل السياق مسبقًا، يستطيع تطبيق وكيل السفر الرد بسرعة على استفسارات المستخدمين دون الحاجة إلى استرجاع هذه المعلومات من مصدر خارجي في الوقت الفعلي. وهذا يجعل التطبيق أكثر كفاءة واستجابة.

### بدء الخطة بهدف قبل تكرار العملية

يتضمن بدء خطة بهدف الانطلاق من هدف واضح أو نتيجة مستهدفة محددة. ومن خلال تعريف هذا الهدف مسبقًا، يستطيع النموذج استخدامه مبدأً توجيهيًا طوال العملية التكرارية. وهذا يساعد على ضمان أن تقرّب كل دورة الخطة من تحقيق النتيجة المرجوة، ما يجعل العملية أكثر كفاءة وتركيزًا.

إليك مثالًا على كيفية بدء خطة سفر بهدف قبل تكرار العملية لوكيل سفر بلغة Python:

### السيناريو

يريد وكيل سفر وضع خطة إجازة مخصصة لأحد العملاء. والهدف هو إنشاء برنامج رحلة يزيد من رضا العميل إلى أقصى حد بناءً على تفضيلاته وميزانيته.

### الخطوات

1. حدّد تفضيلات العميل وميزانيته.
2. ابدأ الخطة الأولية بناءً على هذه التفضيلات.
3. كرّر العملية لتنقيح الخطة وتحسينها بما يحقق رضا العميل.

#### شيفرة Python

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

#### شرح الشيفرة

1. **التهيئة (الطريقة `__init__`)**: تتم تهيئة الفئة `TravelAgent` بقائمة من الوجهات المحتملة، لكل منها سمات مثل الاسم والتكلفة ونوع النشاط.

2. **بدء الخطة (الطريقة `bootstrap_plan`)**: تنشئ هذه الطريقة خطة سفر أولية بناءً على تفضيلات العميل وميزانيته. وتتكرر عبر قائمة الوجهات، وتضيفها إلى الخطة إذا كانت تتوافق مع تفضيلات العميل وتقع ضمن الميزانية.

3. **مطابقة التفضيلات (الطريقة `match_preferences`)**: تتحقق هذه الطريقة مما إذا كانت الوجهة تتوافق مع تفضيلات العميل.

4. **تكرار الخطة (الطريقة `iterate_plan`)**: تنقّح هذه الطريقة الخطة الأولية بمحاولة استبدال كل وجهة في الخطة بوجهة أنسب، مع مراعاة تفضيلات العميل وقيود الميزانية.

5. **حساب التكلفة (الطريقة `calculate_cost`)**: تحسب هذه الطريقة التكلفة الإجمالية للخطة الحالية، بما في ذلك وجهة جديدة محتملة.

#### مثال على الاستخدام

- **الخطة الأولية**: ينشئ وكيل السفر خطة أولية بناءً على تفضيلات العميل لمشاهدة المعالم السياحية وميزانية قدرها 2000 دولار.
- **الخطة المنقّحة**: يكرّر وكيل السفر الخطة ويحسّنها بما يتوافق مع تفضيلات العميل وميزانيته.

ببدء الخطة بهدف واضح (مثل زيادة رضا العميل إلى أقصى حد) وتكرار العملية لتنقيحها، يستطيع وكيل السفر إنشاء برنامج رحلة مخصص ومحسّن للعميل. ويضمن هذا النهج توافق خطة السفر مع تفضيلات العميل وميزانيته منذ البداية وتحسّنها مع كل دورة.

### الاستفادة من نماذج اللغة الكبيرة لإعادة الترتيب والتقييم

يمكن استخدام نماذج اللغة الكبيرة (LLMs) لإعادة الترتيب والتقييم، وذلك بتقدير مدى صلة المستندات المسترجعة أو الإجابات المُنشأة وجودتها. إليك كيفية عمل ذلك:

**الاسترجاع:** تجلب خطوة الاسترجاع الأولية مجموعة من المستندات أو الإجابات المرشحة بناءً على الاستعلام.

**إعادة الترتيب:** يقيّم نموذج اللغة الكبير هذه العناصر المرشحة ويعيد ترتيبها بناءً على مدى صلتها وجودتها. وتضمن هذه الخطوة عرض المعلومات الأكثر صلةً والأعلى جودة أولًا.

**التقييم:** يعيّن نموذج اللغة الكبير درجات لكل عنصر مرشح، تعكس مدى صلته وجودته. ويساعد ذلك في اختيار أفضل إجابة أو مستند للمستخدم.

من خلال الاستفادة من نماذج اللغة الكبيرة لإعادة الترتيب والتقييم، يستطيع النظام تقديم معلومات أدق وأكثر صلة بالسياق، ما يحسّن تجربة المستخدم الإجمالية.

إليك مثالًا على كيفية استخدام وكيل سفر لنموذج لغة كبير (LLM) لإعادة ترتيب وجهات السفر وتقييمها بناءً على تفضيلات المستخدم، باستخدام Python:

#### السيناريو - السفر بناءً على التفضيلات

يريد وكيل سفر التوصية بأفضل وجهات السفر لعميل بناءً على تفضيلاته. وسيساعد نموذج اللغة الكبير في إعادة ترتيب الوجهات وتقييمها لضمان عرض الخيارات الأكثر صلة.

#### الخطوات:

1. اجمع تفضيلات المستخدم.
2. استرجع قائمة بوجهات السفر المحتملة.
3. استخدم نموذج اللغة الكبير لإعادة ترتيب الوجهات وتقييمها بناءً على تفضيلات المستخدم.

إليك كيفية تحديث المثال السابق لاستخدام خدمات Azure OpenAI:

#### المتطلبات

1. يجب أن يكون لديك اشتراك في Azure.
2. أنشئ مورد Azure OpenAI واحصل على مفتاح API الخاص بك.

#### مثال على شيفرة Python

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

#### شرح الشيفرة - اختيار التفضيلات

1. **التهيئة**: تتم تهيئة الفئة `TravelAgent` بقائمة من وجهات السفر المحتملة، لكل منها سمات مثل الاسم والوصف.

2. **الحصول على التوصيات (الطريقة `get_recommendations`)**: تنشئ هذه الطريقة مطالبة لخدمة Azure OpenAI بناءً على تفضيلات المستخدم، وترسل طلب HTTP POST إلى واجهة Azure OpenAI البرمجية للحصول على وجهات أُعيد ترتيبها وتقييمها.

3. **إنشاء المطالبة (الطريقة `generate_prompt`)**: تنشئ هذه الطريقة مطالبة لـ Azure OpenAI، تتضمن تفضيلات المستخدم وقائمة الوجهات. وتوجّه المطالبة النموذج لإعادة ترتيب الوجهات وتقييمها بناءً على التفضيلات المقدمة.

4. **استدعاء واجهة API**: تُستخدم مكتبة `requests` لإرسال طلب HTTP POST إلى نقطة نهاية واجهة Azure OpenAI البرمجية. وتتضمن الاستجابة الوجهات التي أُعيد ترتيبها وتقييمها.

5. **مثال على الاستخدام**: يجمع وكيل السفر تفضيلات المستخدم (مثل الاهتمام بمشاهدة المعالم السياحية والتنوع الثقافي)، ويستخدم خدمة Azure OpenAI للحصول على توصيات لوجهات السفر أُعيد ترتيبها وتقييمها.

تأكد من استبدال `your_azure_openai_api_key` بمفتاح Azure OpenAI API الفعلي الخاص بك، واستبدال `https://your-endpoint.com/...` بعنوان URL الفعلي لنقطة نهاية نشر Azure OpenAI.

بالاستفادة من نموذج اللغة الكبير لإعادة الترتيب والتقييم، يستطيع وكيل السفر تقديم توصيات سفر أكثر تخصيصًا وملاءمة للعملاء، ما يعزز تجربتهم الإجمالية.

### RAG: أسلوب صياغة المطالبات أم أداة

يمكن أن يكون التوليد المعزّز بالاسترجاع (RAG) أسلوبًا لصياغة المطالبات وأداةً في تطوير وكلاء الذكاء الاصطناعي. ويساعدك فهم الفرق بينهما على الاستفادة من RAG بفعالية أكبر في مشاريعك.

#### RAG بوصفه أسلوبًا لصياغة المطالبات

**ما هو؟**

- بوصفه أسلوبًا لصياغة المطالبات، يتضمن RAG صياغة استعلامات أو مطالبات محددة لتوجيه استرجاع المعلومات ذات الصلة من مجموعة كبيرة من البيانات أو قاعدة بيانات. ثم تُستخدم هذه المعلومات لإنشاء إجابات أو تنفيذ إجراءات.

**كيف يعمل:**

1. **صياغة المطالبات**: أنشئ مطالبات أو استعلامات منظّمة جيدًا استنادًا إلى المهمة المطروحة أو مدخلات المستخدم.
2. **استرجاع المعلومات**: استخدم المطالبات للبحث عن بيانات ذات صلة في قاعدة معرفة أو مجموعة بيانات موجودة مسبقًا.
3. **إنشاء الإجابة**: ادمج المعلومات المسترجعة مع نماذج الذكاء الاصطناعي التوليدي لإنتاج إجابة شاملة ومترابطة.

**مثال في وكيل السفر**:

- مدخلات المستخدم: "أريد زيارة المتاحف في باريس."
- المطالبة: "اعثر على أفضل المتاحف في باريس."
- المعلومات المسترجعة: تفاصيل عن متحف اللوفر ومتحف أورسيه وغيرهما.
- الإجابة المُنشأة: "إليك بعض أفضل المتاحف في باريس: متحف اللوفر ومتحف أورسيه ومركز بومبيدو."

#### RAG بوصفه أداة

**ما هو؟**

- بوصفه أداة، يُعد RAG نظامًا متكاملًا يؤتمت عملية الاسترجاع والتوليد، ما يسهّل على المطورين تنفيذ وظائف ذكاء اصطناعي معقدة دون صياغة مطالبات يدويًا لكل استعلام.

**كيف يعمل:**

1. **التكامل**: أدرج RAG في بنية وكيل الذكاء الاصطناعي، ما يتيح له التعامل تلقائيًا مع مهام الاسترجاع والتوليد.
2. **الأتمتة**: تدير الأداة العملية بأكملها، بدءًا من تلقي مدخلات المستخدم ووصولًا إلى إنشاء الإجابة النهائية، دون الحاجة إلى مطالبات صريحة لكل خطوة.
3. **الكفاءة**: تحسّن أداء الوكيل من خلال تبسيط عملية الاسترجاع والتوليد، ما يتيح تقديم إجابات أسرع وأكثر دقة.

**مثال في وكيل السفر**:

- مدخلات المستخدم: "أريد زيارة المتاحف في باريس."
- أداة RAG: تسترجع معلومات عن المتاحف تلقائيًا وتنشئ إجابة.
- الإجابة المُنشأة: "إليك بعض أفضل المتاحف في باريس: متحف اللوفر ومتحف أورسيه ومركز بومبيدو."

### المقارنة

| الجانب                 | أسلوب صياغة المطالبات                                        | الأداة                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **يدوي مقابل تلقائي**| صياغة المطالبات يدويًا لكل استعلام.               | عملية مؤتمتة للاسترجاع والتوليد.       |
| **التحكم**            | يوفر تحكمًا أكبر في عملية الاسترجاع.             | يبسّط عملية الاسترجاع والتوليد ويؤتمتها.|
| **المرونة**        | يتيح صياغة مطالبات مخصصة بناءً على احتياجات محددة.      | أكثر كفاءة في عمليات التنفيذ واسعة النطاق.       |
| **التعقيد**         | يتطلب صياغة المطالبات وضبطها.                  | أسهل في الدمج ضمن بنية وكيل ذكاء اصطناعي. |

### أمثلة عملية

**مثال على أسلوب صياغة المطالبات:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**مثال على الأداة:**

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

### تقييم مدى الصلة

يُعد تقييم مدى الصلة جانبًا بالغ الأهمية في أداء وكلاء الذكاء الاصطناعي. فهو يضمن أن تكون المعلومات التي يسترجعها الوكيل وينشئها مناسبة ودقيقة ومفيدة للمستخدم. لنستكشف كيفية تقييم مدى الصلة لدى وكلاء الذكاء الاصطناعي، بما في ذلك الأمثلة العملية والتقنيات.

#### المفاهيم الأساسية لتقييم مدى الصلة

1. **الوعي بالسياق**:
   - يجب أن يفهم الوكيل سياق استعلام المستخدم ليسترجع معلومات ذات صلة وينشئها.
   - مثال: إذا طلب مستخدم "أفضل المطاعم في باريس"، فينبغي للوكيل مراعاة تفضيلات المستخدم، مثل نوع المطبخ والميزانية.

2. **الدقة**:
   - ينبغي أن تكون المعلومات التي يقدمها الوكيل صحيحة من الناحية الواقعية ومحدّثة.
   - مثال: التوصية بمطاعم مفتوحة حاليًا وتحظى بتقييمات جيدة بدلًا من خيارات قديمة أو مغلقة.

3. **نية المستخدم**:
   - ينبغي للوكيل استنتاج النية الكامنة وراء استعلام المستخدم لتقديم المعلومات الأكثر صلة.
   - مثال: إذا طلب مستخدم "فنادق بأسعار مناسبة"، فينبغي للوكيل إعطاء الأولوية للخيارات ذات الأسعار المعقولة.

4. **حلقة التغذية الراجعة**:
   - يساعد جمع ملاحظات المستخدمين وتحليلها باستمرار الوكيل على تنقيح عملية تقييم مدى الصلة.
   - مثال: دمج تقييمات المستخدمين وملاحظاتهم بشأن التوصيات السابقة لتحسين الإجابات المستقبلية.

#### تقنيات عملية لتقييم مدى الصلة

1. **تقييم مدى الصلة**:
   - عيّن درجة صلة لكل عنصر مسترجع بناءً على مدى تطابقه مع استعلام المستخدم وتفضيلاته.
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

2. **التصفية والترتيب**:
   - استبعد العناصر غير ذات الصلة، ورتّب العناصر المتبقية بناءً على درجات صلتها.
   - مثال:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **معالجة اللغة الطبيعية (NLP)**:
   - استخدم تقنيات معالجة اللغة الطبيعية لفهم استعلام المستخدم واسترجاع المعلومات ذات الصلة.
   - مثال:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **دمج ملاحظات المستخدمين**:
   - اجمع ملاحظات المستخدمين حول التوصيات المقدمة واستخدمها لضبط تقييمات مدى الصلة المستقبلية.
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

#### مثال: تقييم مدى الصلة في وكيل السفر

إليك مثالًا عمليًا على كيفية تقييم وكيل السفر مدى صلة توصيات السفر:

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

### البحث القائم على النية

يتضمن البحث القائم على النية فهم الغرض أو الهدف الكامن وراء استعلام المستخدم وتفسيره، بهدف استرجاع المعلومات الأكثر صلة وفائدة وإنشائها. ويتجاوز هذا النهج مجرد مطابقة الكلمات المفتاحية، ويركز على استيعاب احتياجات المستخدم الفعلية وسياقه.

#### المفاهيم الأساسية في البحث القائم على النية

1. **فهم نية المستخدم**:
   - يمكن تصنيف نية المستخدم إلى ثلاثة أنواع رئيسية: معلوماتية، وتصفحية، ومعاملاتية.
     - **النية المعلوماتية**: يسعى المستخدم إلى الحصول على معلومات حول موضوع ما (مثل: "ما أفضل المتاحف في باريس؟").
     - **النية التصفحية**: يريد المستخدم الانتقال إلى موقع إلكتروني أو صفحة محددة (مثل: "الموقع الرسمي لمتحف اللوفر").
     - **النية المعاملاتية**: يهدف المستخدم إلى إجراء معاملة، مثل حجز رحلة طيران أو إجراء عملية شراء (مثل: "احجز رحلة طيران إلى باريس").

2. **الوعي بالسياق**:
   - يساعد تحليل سياق استعلام المستخدم على تحديد نيته بدقة. ويشمل ذلك مراعاة التفاعلات السابقة وتفضيلات المستخدم والتفاصيل المحددة للاستعلام الحالي.

3. **معالجة اللغة الطبيعية (NLP)**:
   - تُستخدم تقنيات معالجة اللغة الطبيعية لفهم الاستعلامات المكتوبة باللغة الطبيعية التي يقدمها المستخدمون وتفسيرها. ويشمل ذلك مهامًا مثل التعرّف على الكيانات وتحليل المشاعر وتحليل الاستعلامات.

4. **التخصيص**:
   - يعزز تخصيص نتائج البحث بناءً على سجل المستخدم وتفضيلاته وملاحظاته مدى صلة المعلومات المسترجعة.

#### مثال عملي: البحث القائم على النية في وكيل السفر

لنأخذ وكيل السفر مثالًا لنرى كيفية تطبيق البحث القائم على النية.

1. **جمع تفضيلات المستخدم**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **فهم نية المستخدم**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **الوعي بالسياق**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **البحث وتخصيص النتائج**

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

5. **مثال على الاستخدام**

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

## 4. توليد التعليمات البرمجية كأداة

تستخدم الوكلاء المولِّدة للتعليمات البرمجية نماذج الذكاء الاصطناعي لكتابة التعليمات البرمجية وتنفيذها، وحل المشكلات المعقدة وأتمتة المهام.

### الوكلاء المولِّدة للتعليمات البرمجية

تستخدم الوكلاء المولِّدة للتعليمات البرمجية نماذج الذكاء الاصطناعي التوليدي لكتابة التعليمات البرمجية وتنفيذها. يمكن لهذه الوكلاء حل المشكلات المعقدة وأتمتة المهام وتقديم رؤى قيّمة من خلال توليد التعليمات البرمجية وتشغيلها بلغات برمجة متنوعة.

#### التطبيقات العملية

1. **توليد التعليمات البرمجية آليًا**: توليد مقاطع تعليمات برمجية لمهام محددة، مثل تحليل البيانات أو استخراج البيانات من الويب أو التعلم الآلي.
2. **SQL بوصفه RAG**: استخدام استعلامات SQL لاسترداد البيانات من قواعد البيانات ومعالجتها.
3. **حل المشكلات**: إنشاء التعليمات البرمجية وتنفيذها لحل مشكلات محددة، مثل تحسين الخوارزميات أو تحليل البيانات.

#### مثال: وكيل مولِّد للتعليمات البرمجية لتحليل البيانات

تخيّل أنك تصمم وكيلًا مولِّدًا للتعليمات البرمجية. إليك طريقة عمله المحتملة:

1. **المهمة**: تحليل مجموعة بيانات لتحديد الاتجاهات والأنماط.
2. **الخطوات**:
   - تحميل مجموعة البيانات إلى أداة لتحليل البيانات.
   - توليد استعلامات SQL لتصفية البيانات وتجميعها.
   - تنفيذ الاستعلامات واسترداد النتائج.
   - استخدام النتائج لتوليد تصورات مرئية ورؤى.
3. **الموارد المطلوبة**: الوصول إلى مجموعة البيانات وأدوات تحليل البيانات وإمكانات SQL.
4. **الخبرة**: استخدام نتائج التحليلات السابقة لتحسين دقة التحليلات المستقبلية ومدى ملاءمتها.

### مثال: وكيل مولِّد للتعليمات البرمجية لوكيل سفر

في هذا المثال، سنصمم وكيلًا مولِّدًا للتعليمات البرمجية، وهو وكيل السفر، لمساعدة المستخدمين على التخطيط لرحلاتهم من خلال توليد التعليمات البرمجية وتنفيذها. يمكن لهذا الوكيل التعامل مع مهام مثل جلب خيارات السفر، وتصفية النتائج، وإعداد برنامج رحلة باستخدام الذكاء الاصطناعي التوليدي.

#### نظرة عامة على الوكيل المولِّد للتعليمات البرمجية

1. **جمع تفضيلات المستخدم**: يجمع مدخلات المستخدم، مثل الوجهة وتواريخ السفر والميزانية والاهتمامات.
2. **توليد التعليمات البرمجية لجلب البيانات**: يولّد مقاطع تعليمات برمجية لاسترداد بيانات الرحلات الجوية والفنادق والمعالم السياحية.
3. **تنفيذ التعليمات البرمجية المولَّدة**: يشغّل التعليمات البرمجية المولَّدة لجلب معلومات آنية.
4. **إعداد برنامج الرحلة**: يجمع البيانات التي جرى جلبها في خطة سفر مخصصة.
5. **التعديل استنادًا إلى الملاحظات**: يتلقى ملاحظات المستخدم ويعيد توليد التعليمات البرمجية عند الضرورة لتحسين النتائج.

#### التنفيذ خطوة بخطوة

1. **جمع تفضيلات المستخدم**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **توليد التعليمات البرمجية لجلب البيانات**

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

3. **تنفيذ التعليمات البرمجية المولَّدة**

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

4. **إعداد برنامج الرحلة**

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

5. **التعديل استنادًا إلى الملاحظات**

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

### الاستفادة من الوعي بالبيئة والاستدلال

يمكن أن يؤدي الاستناد إلى مخطط الجدول إلى تحسين عملية توليد الاستعلامات بالفعل، من خلال الاستفادة من الوعي بالبيئة والاستدلال.

إليك مثالًا على كيفية القيام بذلك:

1. **فهم المخطط**: سيفهم النظام مخطط الجدول ويستخدم هذه المعلومات لتأسيس عملية توليد الاستعلامات.
2. **التعديل استنادًا إلى الملاحظات**: سيعدّل النظام تفضيلات المستخدم استنادًا إلى الملاحظات، ويستدل على الحقول التي ينبغي تحديثها في المخطط.
3. **توليد الاستعلامات وتنفيذها**: سيولّد النظام الاستعلامات وينفذها لجلب بيانات الرحلات الجوية والفنادق المحدَّثة وفقًا للتفضيلات الجديدة.

إليك مثالًا محدَّثًا على تعليمات Python البرمجية يدمج هذه المفاهيم:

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

#### شرح - الحجز استنادًا إلى الملاحظات

1. **الوعي بالمخطط**: يحدد القاموس `schema` كيفية تعديل التفضيلات استنادًا إلى الملاحظات. ويتضمن حقولًا مثل `favorites` و`avoid`، مع التعديلات المقابلة لها.
2. **تعديل التفضيلات (الطريقة `adjust_based_on_feedback`)**: تعدّل هذه الطريقة التفضيلات استنادًا إلى ملاحظات المستخدم والمخطط.
3. **التعديلات القائمة على البيئة (الطريقة `adjust_based_on_environment`)**: تخصص هذه الطريقة التعديلات وفقًا للمخطط والملاحظات.
4. **توليد الاستعلامات وتنفيذها**: يولّد النظام تعليمات برمجية لجلب بيانات الرحلات الجوية والفنادق المحدَّثة استنادًا إلى التفضيلات المعدَّلة، ويحاكي تنفيذ هذه الاستعلامات.
5. **إعداد برنامج الرحلة**: ينشئ النظام برنامج رحلة محدَّثًا استنادًا إلى بيانات الرحلات الجوية والفنادق والمعالم السياحية الجديدة.

من خلال جعل النظام واعيًا بالبيئة ومستدلًا استنادًا إلى المخطط، يمكنه توليد استعلامات أكثر دقة وملاءمة، مما يؤدي إلى توصيات سفر أفضل وتجربة مستخدم أكثر تخصيصًا.

### استخدام SQL بوصفه أسلوبًا للتوليد المعزَّز بالاسترجاع (RAG)

تُعد SQL (لغة الاستعلامات البنيوية) أداة قوية للتفاعل مع قواعد البيانات. وعند استخدامها كجزء من نهج التوليد المعزَّز بالاسترجاع (RAG)، يمكن لـ SQL استرداد البيانات ذات الصلة من قواعد البيانات للاستدلال بها في توليد الاستجابات أو الإجراءات لدى وكلاء الذكاء الاصطناعي. لنستكشف كيفية استخدام SQL بوصفها أسلوبًا لـ RAG في سياق وكيل السفر.

#### المفاهيم الرئيسية

1. **التفاعل مع قاعدة البيانات**:
   - تُستخدم SQL للاستعلام عن قواعد البيانات واسترداد المعلومات ذات الصلة ومعالجة البيانات.
   - مثال: جلب تفاصيل الرحلات الجوية ومعلومات الفنادق والمعالم السياحية من قاعدة بيانات للسفر.

2. **التكامل مع RAG**:
   - تُولَّد استعلامات SQL استنادًا إلى مدخلات المستخدم وتفضيلاته.
   - ثم تُستخدم البيانات المستردة لتوليد توصيات أو إجراءات مخصصة.

3. **التوليد الديناميكي للاستعلامات**:
   - يولّد وكيل الذكاء الاصطناعي استعلامات SQL ديناميكية استنادًا إلى السياق واحتياجات المستخدم.
   - مثال: تخصيص استعلامات SQL لتصفية النتائج استنادًا إلى الميزانية والتواريخ والاهتمامات.

#### التطبيقات

- **توليد التعليمات البرمجية آليًا**: توليد مقاطع تعليمات برمجية لمهام محددة.
- **SQL بوصفه RAG**: استخدام استعلامات SQL لمعالجة البيانات.
- **حل المشكلات**: إنشاء التعليمات البرمجية وتنفيذها لحل المشكلات.

**مثال**:
وكيل لتحليل البيانات:

1. **المهمة**: تحليل مجموعة بيانات للعثور على الاتجاهات.
2. **الخطوات**:
   - تحميل مجموعة البيانات.
   - توليد استعلامات SQL لتصفية البيانات.
   - تنفيذ الاستعلامات واسترداد النتائج.
   - توليد تصورات مرئية ورؤى.
3. **الموارد**: الوصول إلى مجموعة البيانات، وإمكانات SQL.
4. **الخبرة**: استخدام النتائج السابقة لتحسين التحليلات المستقبلية.

#### مثال عملي: استخدام SQL في وكيل السفر

1. **جمع تفضيلات المستخدم**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **توليد استعلامات SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **تنفيذ استعلامات SQL**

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

4. **توليد التوصيات**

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

#### أمثلة على استعلامات SQL

1. **استعلام الرحلات الجوية**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **استعلام الفنادق**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **استعلام المعالم السياحية**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

من خلال الاستفادة من SQL كجزء من أسلوب التوليد المعزَّز بالاسترجاع (RAG)، يمكن لوكلاء الذكاء الاصطناعي مثل وكيل السفر استرداد البيانات ذات الصلة واستخدامها ديناميكيًا لتقديم توصيات دقيقة ومخصصة.

### مثال على ما وراء المعرفة

لتوضيح تطبيق لما وراء المعرفة، لننشئ وكيلًا بسيطًا *يتأمل في عملية اتخاذه للقرارات* أثناء حل مشكلة. في هذا المثال، سنبني نظامًا يحاول فيه وكيل تحسين اختيار فندق، ثم يقيّم استدلاله الخاص ويعدّل استراتيجيته عندما يرتكب أخطاءً أو يتخذ خيارات دون المستوى الأمثل.

سنحاكي ذلك باستخدام مثال أساسي يختار فيه الوكيل الفنادق استنادًا إلى مزيج من السعر والجودة، لكنه «يتأمل» في قراراته ويعدّلها وفقًا لذلك.

#### كيف يوضح هذا ما وراء المعرفة:

1. **القرار الأولي**: سيختار الوكيل أرخص فندق دون فهم تأثير الجودة.
2. **التأمل والتقييم**: بعد الاختيار الأولي، سيتحقق الوكيل مما إذا كان الفندق خيارًا «سيئًا» باستخدام ملاحظات المستخدم. وإذا وجد أن جودة الفندق كانت منخفضة جدًا، فسيتأمل في استدلاله.
3. **تعديل الاستراتيجية**: يعدّل الوكيل استراتيجيته استنادًا إلى تأمله، وينتقل من «الأرخص» إلى «الأعلى جودة»، مما يحسّن عملية اتخاذ قراراته في التكرارات المستقبلية.

إليك مثالًا:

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

#### قدرات الوكلاء على ما وراء المعرفة

تكمن النقطة الأساسية هنا في قدرة الوكيل على:
- تقييم خياراته السابقة وعملية اتخاذ قراراته.
- تعديل استراتيجيته استنادًا إلى ذلك التأمل، أي ممارسة ما وراء المعرفة.

هذا شكل بسيط من أشكال ما وراء المعرفة، حيث يكون النظام قادرًا على تعديل عملية استدلاله استنادًا إلى الملاحظات الداخلية.

### الخلاصة

ما وراء المعرفة أداة قوية يمكنها تعزيز قدرات وكلاء الذكاء الاصطناعي بشكل كبير. ومن خلال دمج عمليات ما وراء المعرفة، يمكنك تصميم وكلاء أكثر ذكاءً وقدرةً على التكيف وكفاءةً. استخدم الموارد الإضافية لاستكشاف عالم ما وراء المعرفة الرائع لدى وكلاء الذكاء الاصطناعي بمزيد من التفصيل.

### هل لديك المزيد من الأسئلة حول نمط تصميم ما وراء المعرفة؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتواصل مع متعلمين آخرين، وحضور ساعات الاستشارة، والحصول على إجابات عن أسئلتك حول وكلاء الذكاء الاصطناعي.

## الدرس السابق

[نمط تصميم الوكلاء متعددي الوكلاء](../08-multi-agent/README.md)

## الدرس التالي

[وكلاء الذكاء الاصطناعي في بيئة الإنتاج](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->