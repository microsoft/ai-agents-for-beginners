# Microsoft Foundry میں ایک ایجنٹ بنائیں

اس مشق میں، آپ Microsoft Foundry پروجیکٹ میں ایک پرامپٹ ایجنٹ بنائیں گے اور فرضی پرواز کی معلومات کے ساتھ اس کی جانچ کریں گے۔ Foundry ماڈل، ہدایات اور ٹولز کا ایک ورژن محفوظ کرتا ہے، پھر آپ کے اسے چلانے پر پرامپٹ ایجنٹ کا عمل چلاتا ہے۔ یہ مشق کسی حقیقی ایئرلائن سے منسلک نہیں ہوتی اور نہ ہی پروازیں بُک کرتی ہے۔

## ضروری شرائط

- Azure سبسکرپشن اور تعینات شدہ چیٹ ماڈل والا Microsoft Foundry پروجیکٹ۔
- پروجیکٹ پر **Foundry User** کا کردار۔ رہنمائی کے لیے [کورس سیٹ اپ](../00-course-setup/README.md) پر عمل کریں تاکہ سائن ان کر کے رسائی کی تصدیق کر سکیں۔
- آپ کے پروجیکٹ کے علاقے میں ماڈل کی تعیناتی دستیاب ہو۔ ماڈل کالز پر معاوضہ عائد ہو سکتا ہے۔

## پرامپٹ ایجنٹ بنائیں

1. کھولیں [Microsoft Foundry](https://ai.azure.com) اور اپنا پروجیکٹ منتخب کریں۔
2. پروجیکٹ کے ہوم صفحے پر، **ایجنٹ بنائیں**, منتخب کریں **ایجنٹ بنائیں**.
3. ایجنٹ کا منفرد نام درج کریں، مثلاً `flight-assistant-demo`.
4. تعینات شدہ ماڈل منتخب کریں۔
5. مثلاً یہ ہدایات شامل کریں:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. منتخب کریں **بنائیں** تاکہ ایجنٹ پلے گراؤنڈ کھل جائے۔ اگر کہا جائے تو ایجنٹ کی تعریف کا جائزہ لے کر اسے محفوظ کریں۔

## متعدد مراحل پر مشتمل گفتگو آزمائیں

1. پوچھیں: `What time does Northstar 204 depart?`
2. مزید پوچھیں: `Which cities does it connect?`
3. تصدیق کریں کہ ایجنٹ فرضی ہدایات کی بنیاد پر جواب دیتا ہے اور اسی گفتگو میں اگلے سوال کو سمجھتا ہے۔

ایجنٹ کے پاس پروازوں کا حقیقی وقت کا ڈیٹا نہیں ہے۔ اس کے جوابات یہ دکھاتے ہیں کہ ہدایات پر مبنی پرامپٹ ایجنٹ کیسے کام کرتا ہے؛ یہ سفر سے متعلق معلومات نہیں ہیں۔

## Microsoft Copilot harness کا پیش نظارہ آزمائیں

Microsoft Copilot harness ایک اختیاری رن ٹائم ہے، جو ایک **نئے پرامپٹ ایجنٹ**, کے لیے ہے، ایجنٹ کی کوئی الگ قسم نہیں۔ پورٹل میں اسے آزمانے کے لیے ایک اور پرامپٹ ایجنٹ بنائیں اور تخلیق کے دوران **Microsoft Copilot harness استعمال کریں** منتخب کریں۔ موجودہ پیش نظارہ میں آپ کسی موجودہ ایجنٹ کو اس رن ٹائم پر منتقل نہیں کر سکتے۔

پروجیکٹ کسی معاون علاقے میں ہونا چاہیے اور اس میں ایسا ماڈل ہونا چاہیے جو استدلال اور ٹول کالنگ کو سپورٹ کرتا ہو۔ پیش نظارہ بطورِ طے شدہ الگ تھلگ ورک اسپیس ٹولز فعال کرتا ہے، جو سروس اور تنظیم کی پالیسی کے تابع ہیں۔ فرضی ڈیٹا کے ساتھ آزمائیں، پیش نظارہ کی حدود [Copilot harness گائیڈ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)میں دیکھیں، اور اس پیش نظارہ کو پروڈکشن ورک لوڈز کے لیے استعمال نہ کریں۔

SDK کے طریقے کے لیے، قابلِ عمل [پرامپٹ ایجنٹ ہارنس کا نمونہ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)دیکھیں۔ یہ منفرد نام والا ایجنٹ بناتا ہے، ایجنٹ کے دائرہ کار والے Responses اینڈ پوائنٹ کے ذریعے اسے چلاتا ہے، اور گفتگو اور ایجنٹ کو حذف کرتا ہے۔

## اپنا کوڈ درکار ہو تو ہوسٹڈ ایجنٹ منتخب کریں

ہوسٹڈ ایجنٹ تعیناتی کا ایک مختلف طریقہ ہے: آپ ایپلیکیشن کا کوڈ اور فریم ورک فراہم کرتے ہیں، اور Foundry اس سے بننے والی سروس چلاتا ہے۔ تعیناتی کے لیے اضافی پروجیکٹ اجازتوں اور سروس کی ترتیب درکار ہوتی ہے؛ پرامپٹ ایجنٹ کی تعریف یا مقامی `ResponsesHostServer` تنہا کوڈ کو تعینات نہیں کرتا۔

موجودہ [ہوسٹڈ ایجنٹ کی فوری شروعات](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) اور اس کے [Microsoft Agent Framework Responses کا نمونہ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)پر عمل کریں۔ اس میں پروجیکٹ کی اجازتیں، ماڈل اور ٹریسنگ کی شرائط، تعیناتی، چلانے اور صفائی کے مراحل درج ہیں۔ مقامی فریم ورک ایجنٹس اور تعینات شدہ ایجنٹس کے فرق کے لیے، [سبق 16](../16-deploying-scalable-agents/README.md).

## دیکھیں۔

اگر اب اس کی ضرورت نہ ہو تو صرف اپنے بنائے ہوئے ڈیمو ایجنٹ کو حذف کریں۔ مشترکہ پروجیکٹ اور ماڈل کی تعیناتی کو برقرار رکھیں، اگر دوسرے اسباق یا سیکھنے والے انہیں استعمال کر رہے ہوں۔ SDK harness کا نمونہ اپنے بنائے ہوئے ورژن اور گفتگو کو خودکار طور پر حذف کرتا ہے۔

## مزید مطالعہ

- [پرامپٹ ایجنٹ بنائیں](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry میں پرامپٹ ایجنٹس](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [پرامپٹ ایجنٹس کے ساتھ Microsoft Copilot harness استعمال کریں (پیش نظارہ)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [ہوسٹڈ ایجنٹ تعینات کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry میں کردار پر مبنی رسائی کا کنٹرول](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->