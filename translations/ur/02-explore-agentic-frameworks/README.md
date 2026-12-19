[![AI ایجنٹ فریم ورکس کا جائزہ](../../../translated_images/ur/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

# AI ایجنٹ فریم ورکس کا جائزہ

AI ایجنٹ فریم ورکس ایسے سافٹ ویئر پلیٹ فارم ہیں جو AI ایجنٹس کی تخلیق، تعیناتی اور انتظام کو آسان بنانے کے لیے بنائے گئے ہیں۔ یہ فریم ورکس ڈویلپرز کو پہلے سے تیار کردہ اجزا، تجریدی تہیں اور ٹولز فراہم کرتے ہیں، جو پیچیدہ AI نظاموں کی تیاری کو آسان بناتے ہیں۔

یہ فریم ورکس AI ایجنٹ کی تیاری میں عام چیلنجز سے نمٹنے کے لیے معیاری طریقے فراہم کرکے ڈویلپرز کو اپنی ایپلی کیشنز کے منفرد پہلوؤں پر توجہ دینے میں مدد کرتے ہیں۔ یہ AI نظام بنانے میں توسیع پذیری، رسائی اور کارکردگی کو بہتر بناتے ہیں۔

## تعارف 

اس سبق میں یہ موضوعات شامل ہوں گے:

- AI ایجنٹ فریم ورکس کیا ہیں، اور ان کی مدد سے ڈویلپرز کیا کر سکتے ہیں؟
- ٹیمیں اپنے ایجنٹ کی صلاحیتوں کا تیزی سے نمونہ بنانے، تکرار کے ساتھ بہتر بنانے اور ارتقا دینے کے لیے انہیں کیسے استعمال کر سکتی ہیں؟
- Microsoft کے بنائے ہوئے فریم ورکس اور ٹولز میں کیا فرق ہے، یعنی (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> اور <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- کیا میں اپنے موجودہ Azure ایکو سسٹم کے ٹولز کو براہِ راست مربوط کر سکتا ہوں، یا مجھے الگ حل درکار ہوں گے؟
- Microsoft Foundry Agent Service کیا ہے، اور یہ میری مدد کیسے کر رہی ہے؟
- Microsoft کے کون سے ایجنٹ کی اقسام آپ کی ضروریات کے لیے موزوں ہیں، اور Microsoft Copilot harness کا (پریویو) رن ٹائم کو کیسے تبدیل کرتا ہے؟

## سیکھنے کے مقاصد

اس سبق کے مقاصد یہ سمجھنے میں آپ کی مدد کرنا ہیں:

- AI کی تیاری میں AI ایجنٹ فریم ورکس کا کردار۔
- ذہین ایجنٹس بنانے کے لیے AI ایجنٹ فریم ورکس سے فائدہ اٹھانے کا طریقہ۔
- AI ایجنٹ فریم ورکس کے ذریعے ممکن ہونے والی اہم صلاحیتیں۔
- Microsoft Agent Framework اور Microsoft Foundry Agent Service کے درمیان فرق۔
- یہ جانتے ہوئے Microsoft ایجنٹ کی اقسام کا انتخاب کیسے کریں کہ آرکیسٹریشن اور رن ٹائم کا مالک کون ہے، اور ایجنٹ کی قسم کو Microsoft Copilot harness کے (پریویو).

## AI ایجنٹ فریم ورکس کیا ہیں، اور ان کے ذریعے ڈویلپرز کیا کر سکتے ہیں؟

روایتی AI فریم ورکس آپ کی ایپس میں AI شامل کرنے اور انہیں درج ذیل طریقوں سے بہتر بنانے میں مدد دے سکتے ہیں:

- **ذاتی نوعیت**: AI صارف کے رویّے اور ترجیحات کا تجزیہ کرکے ذاتی نوعیت کی تجاویز، مواد اور تجربات فراہم کر سکتا ہے۔
مثال: Netflix جیسی اسٹریمنگ سروسز دیکھنے کی تاریخ کی بنیاد پر فلمیں اور پروگرام تجویز کرنے کے لیے AI استعمال کرتی ہیں، جس سے صارفین کی دلچسپی اور اطمینان میں اضافہ ہوتا ہے۔
- **خودکاری اور کارکردگی**: AI بار بار کیے جانے والے کام خودکار بنا سکتا ہے، ورک فلو کو ہموار کر سکتا ہے اور عملیاتی کارکردگی بہتر بنا سکتا ہے۔
مثال: کسٹمر سروس ایپس عام سوالات کے جواب دینے کے لیے AI سے چلنے والے چیٹ بوٹس استعمال کرتی ہیں، جس سے جواب دینے کا وقت کم ہوتا ہے اور انسانی ایجنٹس زیادہ پیچیدہ مسائل پر توجہ دے سکتے ہیں۔
- **بہتر صارف تجربہ**: AI آواز کی شناخت، قدرتی زبان کی پروسیسنگ اور پیش گوئی پر مبنی متن جیسی ذہین خصوصیات فراہم کرکے مجموعی صارف تجربے کو بہتر بنا سکتا ہے۔
مثال: Siri اور Google Assistant جیسے ورچوئل معاون صوتی احکامات کو سمجھنے اور ان کا جواب دینے کے لیے AI استعمال کرتے ہیں، جس سے صارفین کے لیے اپنے آلات سے تعامل کرنا آسان ہو جاتا ہے۔

### یہ سب بہت اچھا لگتا ہے، ہے نا؟ پھر ہمیں AI ایجنٹ فریم ورک کی ضرورت کیوں ہے؟

AI ایجنٹ فریم ورکس محض AI فریم ورکس سے بڑھ کر ہیں۔ انہیں ایسے ذہین ایجنٹس بنانے کے لیے تیار کیا گیا ہے جو مخصوص مقاصد حاصل کرنے کے لیے صارفین، دوسرے ایجنٹس اور ماحول سے تعامل کر سکیں۔ یہ ایجنٹس خودمختار رویّہ دکھا سکتے ہیں، فیصلے کر سکتے ہیں اور بدلتے حالات کے مطابق خود کو ڈھال سکتے ہیں۔ آئیے AI ایجنٹ فریم ورکس کے ذریعے ممکن ہونے والی چند اہم صلاحیتیں دیکھتے ہیں:

- **ایجنٹس کے درمیان اشتراک اور رابطہ کاری**: متعدد AI ایجنٹس بنانے کے قابل بنائیں جو پیچیدہ کام حل کرنے کے لیے مل کر کام، رابطہ اور باہمی ہم آہنگی کر سکیں۔
- **کاموں کی خودکاری اور انتظام**: متعدد مراحل والے ورک فلو خودکار بنانے، کام ایجنٹس کے سپرد کرنے اور ان کے درمیان کاموں کا متحرک انتظام کرنے کے طریقے فراہم کریں۔
- **سیاق و سباق کی تفہیم اور موافقت**: ایجنٹس کو سیاق و سباق سمجھنے، بدلتے ماحول کے مطابق ڈھلنے اور حقیقی وقت کی معلومات کی بنیاد پر فیصلے کرنے کی صلاحیت دیں۔

خلاصہ یہ کہ ایجنٹس آپ کو مزید کام کرنے، خودکاری کو اگلی سطح تک لے جانے اور ایسے زیادہ ذہین نظام بنانے کی سہولت دیتے ہیں جو اپنے ماحول سے سیکھ اور اس کے مطابق ڈھل سکتے ہیں۔

## ایجنٹ کی صلاحیتوں کا تیزی سے نمونہ کیسے بنائیں، تکرار کے ساتھ بہتر کیسے کریں اور انہیں کیسے بڑھائیں؟

یہ تیزی سے بدلتا ہوا شعبہ ہے، لیکن زیادہ تر AI ایجنٹ فریم ورکس میں چند چیزیں مشترک ہیں جو آپ کو تیزی سے نمونہ بنانے اور تکرار کے ساتھ بہتری لانے میں مدد دے سکتی ہیں، یعنی ماڈیولر اجزا، اشتراکی ٹولز اور حقیقی وقت میں سیکھنا۔ آئیے ان پر نظر ڈالتے ہیں:

- **ماڈیولر اجزا استعمال کریں**: AI SDKs پہلے سے تیار کردہ اجزا فراہم کرتے ہیں، مثلاً AI اور میموری کنیکٹرز، قدرتی زبان یا کوڈ پلگ اِنز کے ذریعے فنکشن کالنگ، پرامپٹ ٹیمپلیٹس اور دیگر چیزیں۔
- **اشتراکی ٹولز سے فائدہ اٹھائیں**: ایجنٹس کو مخصوص کردار اور کام دے کر ڈیزائن کریں، تاکہ وہ اشتراکی ورک فلو کی جانچ اور بہتری کر سکیں۔
- **حقیقی وقت میں سیکھیں**: ایسے فیڈبیک لوپس نافذ کریں جن میں ایجنٹس تعاملات سے سیکھیں اور متحرک طور پر اپنا رویّہ تبدیل کریں۔

### ماڈیولر اجزا استعمال کریں

Microsoft Agent Framework جیسے SDKs پہلے سے تیار کردہ اجزا فراہم کرتے ہیں، مثلاً AI کنیکٹرز، ٹول کی تعریفیں اور ایجنٹ مینجمنٹ۔

**ٹیمیں انہیں کیسے استعمال کر سکتی ہیں**: ٹیمیں ابتدا سے شروع کیے بغیر ایک فعال پروٹوٹائپ بنانے کے لیے ان اجزا کو تیزی سے جوڑ سکتی ہیں، جس سے تیزی سے تجربہ کرنے اور تکرار کے ساتھ بہتری لانے کا موقع ملتا ہے۔

**عملی طور پر یہ کیسے کام کرتا ہے**: آپ صارف کے ان پٹ سے معلومات نکالنے کے لیے پہلے سے تیار کردہ پارسر، ڈیٹا محفوظ کرنے اور واپس حاصل کرنے کے لیے میموری ماڈیول، اور صارفین سے تعامل کرنے کے لیے پرامپٹ جنریٹر استعمال کر سکتے ہیں، اور یہ سب اجزا ابتدا سے بنائے بغیر ممکن ہے۔

**مثالی کوڈ**. آئیے دیکھتے ہیں کہ Microsoft Agent Framework کو `FoundryChatClient` کے ساتھ کیسے استعمال کیا جا سکتا ہے تاکہ ماڈل ٹول کالنگ کے ذریعے صارف کے ان پٹ کا جواب دے:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

اس مثال سے آپ دیکھ سکتے ہیں کہ صارف کے ان پٹ سے اہم معلومات، مثلاً پرواز کی بکنگ کی درخواست میں روانگی کی جگہ، منزل اور تاریخ، نکالنے کے لیے پہلے سے تیار کردہ پارسر سے کیسے فائدہ اٹھایا جا سکتا ہے۔ یہ ماڈیولر طریقہ آپ کو اعلیٰ سطح کی منطق پر توجہ دینے کی سہولت دیتا ہے۔

### اشتراکی ٹولز سے فائدہ اٹھائیں

Microsoft Agent Framework جیسے فریم ورکس متعدد ایجنٹس بنانے میں سہولت دیتے ہیں جو مل کر کام کر سکتے ہیں۔

**ٹیمیں انہیں کیسے استعمال کر سکتی ہیں**: ٹیمیں ایجنٹس کو مخصوص کردار اور کام دے کر ڈیزائن کر سکتی ہیں، تاکہ وہ اشتراکی ورک فلو کی جانچ اور بہتری کریں اور نظام کی مجموعی کارکردگی بڑھائیں۔

**عملی طور پر یہ کیسے کام کرتا ہے**: آپ ایجنٹس کی ایک ٹیم بنا سکتے ہیں جس میں ہر ایجنٹ کا خصوصی کام ہو، مثلاً ڈیٹا حاصل کرنا، تجزیہ کرنا یا فیصلے کرنا۔ یہ ایجنٹس کسی مشترکہ مقصد، مثلاً صارف کے سوال کا جواب دینے یا کوئی کام مکمل کرنے، کے لیے رابطہ اور معلومات کا تبادلہ کر سکتے ہیں۔

**مثالی کوڈ (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

پچھلے کوڈ میں آپ دیکھ سکتے ہیں کہ متعدد ایجنٹس کے باہمی تعاون سے ڈیٹا کا تجزیہ کرنے والا کام کیسے بنایا جا سکتا ہے۔ ہر ایجنٹ ایک مخصوص کام انجام دیتا ہے، اور مطلوبہ نتیجہ حاصل کرنے کے لیے ایجنٹس کے مابین رابطہ کاری کے ذریعے کام مکمل ہوتا ہے۔ مخصوص کرداروں والے ایجنٹس بنا کر آپ کام کی کارکردگی اور انجام دہی بہتر بنا سکتے ہیں۔

### حقیقی وقت میں سیکھیں

جدید فریم ورکس حقیقی وقت میں سیاق و سباق سمجھنے اور اس کے مطابق ڈھلنے کی صلاحیتیں فراہم کرتے ہیں۔

**ٹیمیں انہیں کیسے استعمال کر سکتی ہیں**: ٹیمیں ایسے فیڈبیک لوپس نافذ کر سکتی ہیں جن میں ایجنٹس تعاملات سے سیکھیں اور متحرک طور پر اپنا رویّہ تبدیل کریں، جس کے نتیجے میں صلاحیتیں مسلسل بہتر اور نکھرتی رہتی ہیں۔

**عملی طور پر یہ کیسے کام کرتا ہے**: ایجنٹس صارفین کے فیڈبیک، ماحولیاتی ڈیٹا اور کام کے نتائج کا تجزیہ کرکے اپنے نالج بیس کو اپ ڈیٹ کر سکتے ہیں، فیصلہ سازی کے الگورتھمز میں تبدیلی کر سکتے ہیں اور وقت کے ساتھ کارکردگی بہتر بنا سکتے ہیں۔ سیکھنے کا یہ تکراری عمل ایجنٹس کو بدلتے حالات اور صارفین کی ترجیحات کے مطابق ڈھلنے کے قابل بناتا ہے، جس سے نظام کی مجموعی مؤثریت بڑھتی ہے۔

## Microsoft Agent Framework اور Microsoft Foundry Agent Service کے درمیان کیا فرق ہے؟

ان طریقوں کا موازنہ کرنے کے کئی انداز ہیں، لیکن آئیے ان کے ڈیزائن، صلاحیتوں اور ہدفی استعمال کے معاملات کے حوالے سے چند اہم فرق دیکھتے ہیں:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ایجنٹس اور متعدد ایجنٹس کے ورک فلو بنانے کے لیے SDKs فراہم کرتا ہے۔ `FoundryChatClient` آپ کی ایپلی کیشن کو Foundry پروجیکٹ میں ماڈل کی تعیناتی سے منسلک کرتا ہے؛ یہ Foundry کے زیرِ انتظام ایجنٹ تخلیق یا شائع نہیں کرتا۔ کوڈ اور ٹولز کال کرنے والے عمل میں چلتے ہیں، اور Azure شناختی نظام بغیر کلید کے رسائی فراہم کرتا ہے۔

**استعمال کے معاملات**: ٹولز کے استعمال، متعدد مراحل والے ورک فلو اور انٹرپرائز انضمام کے منظرناموں سمیت، پروڈکشن کے لیے تیار AI ایجنٹس بنانا۔

Microsoft Agent Framework کے چند اہم بنیادی تصورات یہ ہیں:

- **ایجنٹس**. `FoundryChatClient` ماڈل کلائنٹ ہے۔ اسے کال کرنے سے `provider.as_agent()` آپ کی ایپلی کیشن میں ایک Agent Framework ایجنٹ بنتا ہے، جو نام، ہدایات اور ٹولز کے ساتھ ترتیب دیا جاتا ہے۔ ایجنٹ یہ کام کر سکتا ہے:
  - **صارف کے پیغامات پر کارروائی** اور آپ کے Foundry پروجیکٹ میں ماڈل کی تعیناتی استعمال کرکے جوابات تیار کرنا۔
  - **ٹولز کو کال کرنا** گفتگو کے سیاق و سباق کی بنیاد پر خودکار طور پر۔
  - **گفتگو جاری رکھنا** جب آپ کی ایپلی کیشن اسی تھریڈ کو دوبارہ استعمال کرے۔

  یہاں ایجنٹ بنانے کا طریقہ دکھانے والا کوڈ کا ایک ٹکڑا ہے:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **ٹولز**. یہ فریم ورک ٹولز کو Python فنکشنز کے طور پر متعین کرنے کی حمایت کرتا ہے جنہیں ایجنٹ خودکار طور پر چلا سکتا ہے۔ ایجنٹ بناتے وقت ٹولز رجسٹر کیے جاتے ہیں:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **متعدد ایجنٹس کے درمیان رابطہ کاری**. آپ مختلف تخصصات کے حامل متعدد ایجنٹس بنا کر ان کے کام میں رابطہ کاری کر سکتے ہیں:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure شناختی نظام کا انضمام**. فریم ورک محفوظ، بغیر کلید کی توثیق کے لیے `AzureCliCredential` (یا `DefaultAzureCredential`) استعمال کرتا ہے، جس سے API کلیدوں کا براہِ راست انتظام کرنے کی ضرورت ختم ہو جاتی ہے۔

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (جسے پہلے Azure AI Agent Service کہا جاتا تھا،) ایجنٹس بنانے، تعینات کرنے اور ان کی توسیع کرنے کا ایک زیرِ انتظام پلیٹ فارم ہے۔ یہ Microsoft Foundry کے معاون ماڈلز اور ٹولز کے ساتھ پرامپٹ ایجنٹس، آواز پر مبنی پرامپٹ ایجنٹس اور ہوسٹ کردہ ایجنٹس کی حمایت کرتا ہے۔

Foundry شناخت، توسیع پذیری اور مشاہدہ پذیری فراہم کرتا ہے۔ آپ کی منتخب کردہ ایجنٹ کی قسم طے کرتی ہے کہ آرکیسٹریشن Foundry کے زیرِ انتظام ہو گی یا آپ کا اپنا ایجنٹ کوڈ چلایا جائے گا۔

مرکزی Python نوٹ بک ایجنٹ کو آپ کے کرنل میں چلاتی ہے اور پروجیکٹ کی Responses API کو درخواستیں بھیجتی ہے۔ ایجنٹ کو Foundry میں چلانے کے لیے، زیرِ انتظام پرامپٹ ایجنٹ بنائیں یا اپنے فریم ورک کوڈ کو ہوسٹ کردہ ایجنٹ کے طور پر تعینات کریں۔

### زیرِ انتظام پرامپٹ ایجنٹ بنائیں

اس کے برعکس، `provider.as_agent()`, `project.agents.create_version()` آپ کے پروجیکٹ میں ورژن کے ساتھ تعریف محفوظ کرتا ہے۔ یہ مثال [کورس سیٹ اپ](../00-course-setup/README.md)کی ترتیب استعمال کرتی ہے۔ یہ مینو معاون سے ایک ہی گفتگو میں دو سوالات پوچھتی ہے، پھر بنائی گئی گفتگو اور ورژن کو حذف کر دیتی ہے۔

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot harness کے ساتھ پرامپٹ ایجنٹ بنائیں (پریویو)

harness ایک اختیاری رن ٹائم ہے جو **نئے پرامپٹ ایجنٹ**, کے لیے دستیاب ہے؛ یہ ایجنٹ کی کوئی دوسری قسم نہیں۔ [harness بنانے اور چلانے کی مثال](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) کورس سیٹ اپ [مکمل کرنے کے بعد ریپوزٹری کی جڑ سے چلائیں۔ یہ پروجیکٹ اینڈ پوائنٹ اور ماڈل کی تعیناتی](../00-course-setup/README.md)کورس سیٹ اپ `.env`میں استعمال کرتی ہے، منفرد نام والا پرامپٹ ایجنٹ بناتی ہے، اسے ایجنٹ کے دائرۂ کار والے Responses کلائنٹ کے ذریعے چلاتی ہے، پھر گفتگو اور ایجنٹ حذف کر دیتی ہے۔

یہ مثال harness سے اپنے الگ تھلگ ورک اسپیس میں ایک فرضی سفرنامہ بنانے اور پڑھنے کو کہتی ہے۔ بلٹ اِن ورک اسپیس ٹولز پہلے سے فعال ہوتے ہیں، لیکن ماڈل اور ٹولز کی دستیابی پروجیکٹ کے علاقے اور سروس پالیسی پر منحصر ہے۔ پروجیکٹ کے لیے یہ درکار ہے: **Foundry User**, اور ماڈل کو ایسے علاقے میں reasoning اور tool calling کی حمایت کرنی چاہیے جہاں harness دستیاب ہو۔ پریویو خصوصیات تبدیل ہو سکتی ہیں، اور Microsoft پروڈکشن کے لیے Foundry harness پریویو کی سفارش نہیں کرتا۔ harness کے لیے واضح گفتگو اور ایجنٹ کے دائرۂ کار والا اینڈ پوائنٹ درکار ہے؛ اس کی جگہ پروجیکٹ کی سطح کا Responses اینڈ پوائنٹ یا `previous_response_id`.

### ہوسٹ کردہ ایجنٹ تعینات کریں

ہوسٹ کردہ ایجنٹ آپ کا فریم ورک کوڈ Foundry میں چلاتا ہے۔ اوپر دی گئی پرامپٹ ایجنٹ کی مثال کے برعکس، اس طریقے میں ایپلی کیشن کوڈ کو پیکج کرکے تعینات کیا جاتا ہے اور اس کے لیے یہ درکار ہے: **Foundry Project Manager** کا کردار، مطابقت رکھنے والا پروجیکٹ/ماڈل، اور ہوسٹ کردہ ایجنٹ کی پیشگی ضروریات، مثلاً Application Insights۔ [ہوسٹ کردہ ایجنٹ کی فوری شروعات](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) اور اس کے [Microsoft Agent Framework Responses کی مثال](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) پر عمل کریں تاکہ تخلیق، تعیناتی، استعمال اور صفائی کا تازہ ترین مکمل ورک فلو دیکھ سکیں۔

موجودہ [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) یہ دکھاتا ہے کہ فریم ورک کوڈ Responses پروٹوکول کو مقامی طور پر کیسے فراہم کر سکتا ہے؛ یہ بذاتِ خود Foundry میں تعیناتی نہیں ہے۔ ملاحظہ کریں: [Lesson 16](../16-deploying-scalable-agents/README.md) پروڈکشن میں تعیناتی کے طریقوں کے لیے۔

### بنیادی تصورات

- **ایجنٹ ورژن**: Foundry میں محفوظ ماڈل، ہدایات اور ٹولز۔ ایجنٹ کا نام استعمال کرنے سے سروس ہر باری پر یہی تعریف استعمال کر سکتی ہے۔
- **گفتگو**: سروس کی جانب سے محفوظ تاریخ، جو دونوں کالز میں مشترک ہوتی ہے۔ اس کی ID دوبارہ استعمال کرنے سے مینو معاون سمجھ سکتا ہے کہ “یہ” کس چیز کی طرف اشارہ کرتا ہے۔
- **جواب**: ایک باری کا نتیجہ، جس میں متن اور ٹول کالز شامل ہو سکتی ہیں۔ متنی جواب کے لیے `output_text` پڑھیں۔

دیکھیے [Microsoft Foundry پرامپٹ ایجنٹ کی فوری شروعات](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) سروس کے لائف سائیکل اور دوسری زبانوں کی مثالوں کے لیے۔

**استعمال کے معاملات**: Microsoft Foundry Agent Service انٹرپرائز ایپلی کیشنز کے لیے بنایا گیا ہے جنہیں محفوظ، توسیع پذیر اور لچک دار AI ایجنٹ تعیناتی درکار ہو۔

## ان طریقوں میں کیا فرق ہے؟
 
بظاہر ان میں کچھ مماثلت ضرور ہے، لیکن ان کے ڈیزائن، صلاحیتوں اور ہدفی استعمال کے معاملات کے حوالے سے چند اہم فرق ہیں:
 
- **Microsoft Agent Framework (MAF)**: AI ایجنٹس بنانے کے لیے پروڈکشن کے لیے تیار SDK ہے۔ یہ ٹول کالنگ، گفتگو کے انتظام اور Azure شناختی نظام کے انضمام کے ساتھ ایجنٹس بنانے کے لیے آسان اور ہموار API فراہم کرتا ہے۔
- **Microsoft Foundry Agent Service**: Microsoft Foundry میں ایجنٹس کے لیے ایک پلیٹ فارم اور تعیناتی سروس ہے۔ یہ Azure OpenAI، Azure AI Search، Bing Search اور کوڈ ایگزیکیوشن جیسی سروسز سے بلٹ اِن کنیکٹیویٹی فراہم کرتا ہے۔
 
اب بھی انتخاب کے بارے میں یقین نہیں؟

### استعمال کے معاملات
 
آئیے استعمال کے چند عام معاملات دیکھتے ہیں، شاید اس سے آپ کو فیصلہ کرنے میں مدد ملے:
 
> س: میں پروڈکشن کے لیے AI ایجنٹ ایپلی کیشنز بنا رہا ہوں اور جلد آغاز کرنا چاہتا ہوں
>

>ج: Microsoft Agent Framework ایک بہترین انتخاب ہے۔ یہ `FoundryChatClient` کے ذریعے ایک سادہ، Python طرز کا API فراہم کرتا ہے، جس سے آپ کوڈ کی چند ہی سطروں میں ٹولز اور ہدایات والے ایجنٹس متعین کر سکتے ہیں۔

>س: مجھے Search اور کوڈ ایگزیکیوشن جیسی Azure انضمامی سہولتوں کے ساتھ انٹرپرائز درجے کی تعیناتی درکار ہے
>
> ج: Microsoft Foundry Agent Service بہترین انتخاب ہے۔ یہ ایک پلیٹ فارم سروس ہے جو متعدد ماڈلز، Azure AI Search، Bing Search اور Azure Functions کی بلٹ اِن صلاحیتیں فراہم کرتی ہے۔ یہ Foundry Portal میں اپنے ایجنٹس بنانا اور انہیں بڑے پیمانے پر تعینات کرنا آسان بناتی ہے۔
 
> س: میں اب بھی الجھن میں ہوں، بس مجھے ایک انتخاب بتا دیں
>
> ج: اپنے ایجنٹس بنانے کے لیے Microsoft Agent Framework سے آغاز کریں، پھر جب انہیں پروڈکشن میں تعینات اور بڑے پیمانے پر چلانے کی ضرورت ہو تو Microsoft Foundry Agent Service استعمال کریں۔ اس طریقے سے آپ اپنے ایجنٹ کی منطق پر تیزی سے کام کر سکتے ہیں اور ساتھ ہی انٹرپرائز سطح پر تعیناتی کا واضح راستہ بھی رکھتے ہیں۔
 
آئیے اہم فرقوں کا خلاصہ ایک جدول میں کرتے ہیں:

| فریم ورک | توجہ | بنیادی تصورات | استعمال کے مواقع |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ٹول کالنگ کے ساتھ آسان ایجنٹ SDK | ایجنٹس، ٹولز، Azure Identity | AI ایجنٹس بنانا، ٹولز کا استعمال، کئی مراحل پر مشتمل ورک فلو |
| Microsoft Foundry Agent Service | لچکدار ماڈلز، انٹرپرائز سکیورٹی، کوڈ جنریشن، ٹول کالنگ | ماڈیولر ڈیزائن، تعاون، عمل کی آرکیسٹریشن | محفوظ، قابلِ توسیع اور لچکدار AI ایجنٹ کی تعیناتی |

## Microsoft کے ایجنٹوں کی اقسام ایک نظر میں

Microsoft ایجنٹس کی درجہ بندی پلیٹ فارم کے لحاظ سے کرتا ہے، اس لیے ایک ہی لفظ مختلف انتخابوں کے لیے استعمال ہو سکتا ہے۔ اس سوال سے آغاز کریں: **آرکیسٹریشن اور رن ٹائم کا اختیار کس کے پاس ہے—Microsoft کے یا آپ کے?** آرکیسٹریشن کا مطلب ہے یہ طے کرنا کہ آگے کیا ہوگا: ماڈل کو کال کرنا، ٹول استعمال کرنا، یا کام سونپنا۔ رن ٹائم وہ ماحول ہے جو ان مراحل کو انجام دیتا ہے۔

اس سوال کو سبق 01 میں بیان کردہ رویے کی بنیاد پر ایجنٹوں کی اقسام سے الگ رکھیں۔ مقصد پر مبنی سفری معاون Microsoft کے کئی مختلف پلیٹ فارمز استعمال کر سکتا ہے۔ یہاں آپ یہ منتخب کر رہے ہیں کہ اسے کیسے بنانا اور چلانا ہے، نہ کہ اس کا مقصد بدل رہے ہیں۔ پہلے طے کریں کہ ایجنٹ کے نفاذ کا کتنا حصہ آپ اپنے اختیار میں رکھنا چاہتے ہیں، پھر پلیٹ فارم کے انتخابوں کا موازنہ کریں۔

### Microsoft 365 Copilot

اگر آپ کے صارفین Microsoft 365 Copilot میں کام کرتے ہیں، تو Copilot کے اپنے انجن کو بڑھانے اور اپنے انجن والے ایجنٹ کو جوڑنے میں سے انتخاب کریں۔ دونوں طریقے ایجنٹ کو وہاں مہیا کر سکتے ہیں جہاں لوگ کام کرتے ہیں؛ اہم فرق یہ ہے کہ اس کے ماڈلز اور آرکیسٹریشن کو کون کنٹرول کرتا ہے۔

| قسم | یہ کیا ہے | اسے کون چلاتا ہے | اس کے ساتھ بنائیں |
| --- | --- | --- | --- |
| اعلانیہ ایجنٹ | Copilot کے آرکیسٹریٹر اور ماڈلز میں آپ کی ہدایات، علم اور کارروائیاں شامل کرتا ہے۔ Microsoft 365 کی سکیورٹی، تعمیل اور ذمہ دارانہ AI کی شرائط سے مستفید ہوتا ہے۔ | Microsoft، Microsoft 365 میں انجن چلاتا ہے۔ ایجنٹ کی میزبانی کے لیے اضافی انتظام درکار نہیں۔ | Agent Builder یا Copilot Studio؛ معاون پرو کوڈ منظرناموں کے لیے Work IQ Dev Tools موجودہ تجویز ہے۔ |
| کسٹم انجن ایجنٹ | پیچیدہ، خودمختار یا ایجنٹ سے ایجنٹ کے منظرناموں کے لیے آپ کو ماڈلز، آرکیسٹریشن، علم اور مہارتیں منتخب کرنے دیتا ہے۔ | آپ کا منتخب کردہ انجن Copilot کی بلٹ اِن آرکیسٹریشن سے باہر چلتا ہے۔ کسٹم حلوں کی میزبانی Microsoft 365 سے باہر کرنا ضروری ہے؛ Copilot Studio ایک منظم متبادل فراہم کرتا ہے۔ | Copilot Studio، Microsoft 365 Agents SDK/Toolkit، Microsoft Agent Framework۔ |

صرف اس ایپ کی بنیاد پر انتخاب نہ کریں جہاں ایجنٹ نظر آتا ہے۔ Teams یا Outlook کا تجربہ ہونے کا مطلب خودبخود یہ نہیں کہ ایجنٹ اعلانیہ ہے۔ اگر اس تجربے کے پیچھے آپ کو اپنے ماڈلز اور آرکیسٹریشن درکار ہیں تو اس کے بجائے کسٹم انجن ایجنٹ پر غور کریں۔ کسٹم انجن کے ساتھ یہ یقینی بنانے کی ذمہ داری بھی آپ کی ہے کہ آپ کا حل سکیورٹی، تعمیل اور ذمہ دارانہ AI کی شرائط پوری کرتا ہے۔

### Microsoft Foundry Agent Service

Azure میں، Foundry Agent Service ترتیب اور کوڈ کے درمیان اسی طرح کا انتخاب پیش کرتا ہے۔ اگر آپ کی ضرورت کو ہدایات، ایک ماڈل اور ٹولز پورا کرتے ہیں تو پرامپٹ ایجنٹ منتخب کریں۔ اگر آپ کی ایپلیکیشن کو فریم ورک اور آرکیسٹریشن فراہم کرنے کی ضرورت ہے تو ہوسٹڈ ایجنٹ منتخب کریں۔

| قسم | یہ کیا ہے | اسے کون چلاتا ہے | اس وقت منتخب کریں جب |
| --- | --- | --- | --- |
| پرامپٹ ایجنٹ | ماڈل، ہدایات اور ٹولز کی ورژن شدہ ترتیب، جسے Responses API کے ذریعے چلایا جاتا ہے۔ | Foundry آرکیسٹریشن اور رن ٹائم چلاتا ہے۔ | آپ آرکیسٹریشن کوڈ تعینات کیے بغیر تیز ترین راستہ چاہتے ہیں۔ |
| Microsoft Copilot harness والا پرامپٹ ایجنٹ (پیش نظارہ) | وہی پرامپٹ ایجنٹ کی قسم، جس میں اختیاری طور پر منظم harness رن ٹائم شامل ہے۔ | Foundry، harness اور اس کے الگ تھلگ ورک اسپیس کو چلاتا ہے۔ | آپ کو فائلوں، ٹولز یا مہارتوں پر مشتمل معاون کئی مرحلوں کے کام کی ضرورت ہے اور پیش نظارہ کی حدود قابلِ قبول ہیں۔ |
| آواز پر مبنی پرامپٹ ایجنٹ | Voice Live کے ذریعے منسلک حقیقی وقت کا صوتی ایجنٹ۔ | Foundry صوتی آرکیسٹریشن کا انتظام کرتا ہے۔ | آپ کو صوتی آرکیسٹریشن کی میزبانی کیے بغیر بول چال پر مبنی تعاملات درکار ہیں۔ |
| ہوسٹڈ ایجنٹ | آپ کا کوڈ اور فریم ورک، مثلاً Microsoft Agent Framework یا LangGraph، کنٹینر میں چلتا ہے۔ | ایجنٹ کی منطق آپ کے اختیار میں ہے؛ Foundry اینڈ پوائنٹ، شناخت، توسیع پذیری اور مشاہدہ پذیری فراہم کرتا ہے۔ | آپ کو اپنے فریم ورک، حالت، مڈل ویئر یا متعدد ایجنٹس کی آرکیسٹریشن کی ضرورت ہے۔ کورس کے Agent Framework کوڈ کے لیے یہی تعیناتی کا راستہ ہے۔ |

Foundry کو کال کرنے کے لیے محفوظ شدہ ایجنٹ درکار نہیں۔ اگر آپ کی ایپلیکیشن ہر درخواست کے ساتھ ماڈل، ہدایات اور ٹولز فراہم کرتی ہے تو Responses API کو براہِ راست کال کریں۔ اس اختیار کو محفوظ شدہ پرامپٹ ایجنٹ سے الگ رکھیں: ایجنٹ کی تعریف آپ کی ایپلیکیشن میں ہوتی ہے، نہ کہ ورژن شدہ Foundry ایجنٹ ریسورس میں۔

> [!NOTE]
> Foundry کے اعلانیہ ورک فلو (پیش نظارہ) 1 دسمبر 2026 کو ریٹائر ہو گیا۔ اس کے بجائے Microsoft Agent Framework کے ساتھ کوڈ پر مبنی آرکیسٹریشن استعمال کریں۔ اس ریٹائرمنٹ کا اطلاق ہوسٹڈ ایجنٹس میں کوڈ پر مبنی آرکیسٹریشن پر نہیں ہوتا۔ ملاحظہ کریں [ورک فلو کی منتقلی سے متعلق رہنمائی](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — ایک رن ٹائم، ایجنٹ کی نئی قسم نہیں

harness ماڈل کے گرد موجود وہ انجن ہے جو ایجنٹ کا لوپ چلاتا ہے۔ **Microsoft Copilot harness (پیش نظارہ)** رن ٹائم پر اگلا مرحلہ طے کرتا ہے، ٹولز کو کال کرتا ہے، مہارتیں لاگو کرتا ہے، سینڈ باکس میں فائلوں کے ساتھ کام کرتا ہے، اور کام ذیلی ایجنٹس کے سپرد کرتا ہے۔ Microsoft یہ لوپ اور سینڈ باکس چلاتا ہے؛ آپ علم، مہارتیں اور ٹولز فراہم کرتے ہیں۔

**Foundry میں (عوامی پیش نظارہ)**, 28 اکتوبر 2026 کو اعلان کیا گیا، یہ harness پرامپٹ ایجنٹس کے لیے اختیاری رن ٹائم ہے۔ آپ کا ریسورس پرامپٹ ایجنٹ ہی رہتا ہے، اور آپ اسے اب بھی Responses API کے ذریعے چلاتے ہیں۔ اس رن ٹائم کا انتخاب آپ کے ایجنٹ کو ہوسٹڈ ایجنٹ میں تبدیل نہیں کرتا۔

یہ بلٹ اِن فائل سسٹم، شیل، ویب فیچ اور ذیلی ایجنٹ ٹولز شامل کرتا ہے، ساتھ ہی معاون MCP ٹولز اور دوبارہ استعمال کے قابل مہارتیں بھی، جو فولڈرز کی صورت میں پیک کی جاتی ہیں، جن میں `SKILL.md`شامل ہے۔ ہر گفتگو کو الگ سینڈ باکس والا ورک اسپیس ملتا ہے۔ اس تصور کو [سبق 12 میں سیاق کی انجینئرنگ سے جوڑیں](../12-context-engineering/README.md): مہارتیں ایجنٹ کو اس کے کام کے لیے دوبارہ استعمال کے قابل طریقۂ کار اور معاون سیاق فراہم کرتی ہیں۔

**Copilot Studio میں (پیش نظارہ)**, یہ معیاری harness کا متبادل ہے۔ گفتگو کے واضح موضوعات لکھنے کے بجائے ایجنٹ کو عام زبان میں بیان کریں۔ مہارتیں پرامپٹ ٹولز کی جگہ لیتی ہیں، ہُکس موضوعات کی جگہ لیتے ہیں، اور کوڈ انٹرپریٹر بلٹ اِن ہے۔ میموری (پیش نظارہ) پچھلے تعاملات سے سیاق شامل کرتی ہے؛ میموری کے بنیادی تصورات کے لیے [سبق 13](../13-agent-memory/README.md) دیکھیں۔ ان ایجنٹس کی تعمیر، جانچ، جائزہ اور استعمال پر مبنی بلنگ کے تحت Copilot Credits خرچ ہو سکتے ہیں۔

اسے منتخب کرنے سے پہلے پیش نظارہ کی حدود دیکھ لیں۔ Foundry میں ایجنٹ بناتے وقت ہی harness منتخب کریں؛ آپ موجودہ ایجنٹ کو تبدیل نہیں کر سکتے، اور اپنا ماڈل لانا معاون نہیں ہے۔ Copilot Studio میں بھی انتخاب تخلیق کے وقت ہوتا ہے، لیکن موجودہ دستاویزات کے مطابق معیاری harness والے ایجنٹ سے harness سے چلنے والا ایجنٹ بنایا جا سکتا ہے؛ واپسی معاون نہیں ہے۔ یہ نہ سمجھیں کہ دونوں پلیٹ فارمز میں منتقلی کے یکساں اختیارات ہیں۔ Microsoft پروڈکشن کے کاموں کے لیے Foundry harness کے پیش نظارہ کی تجویز نہیں دیتا۔

### مجھے کون سا انتخاب کرنا چاہیے؟

> س: میرا ایجنٹ Teams یا Outlook میں ہے، اور میں چاہتا ہوں کہ Microsoft سب کچھ چلائے۔
>
> ج: Microsoft 365 Copilot کے انجن کے ساتھ اعلانیہ ایجنٹ منتخب کریں۔

> س: مجھے Azure میں جلد از جلد ایسا ایجنٹ چاہیے جس پر نظم و ضبط لاگو ہو۔
>
> ج: Foundry پرامپٹ ایجنٹ سے آغاز کریں۔

> س: میرے پرامپٹ ایجنٹ کو فائلوں، ٹولز اور مہارتوں پر مشتمل کئی مرحلوں کے کام کی ضرورت ہے، اور پیش نظارہ قابلِ قبول ہے۔
>
> ج: Microsoft Copilot harness والے پرامپٹ ایجنٹ پر غور کریں (پیش نظارہ).

> س: مجھے اپنا فریم ورک، حالت، مڈل ویئر یا متعدد ایجنٹس کی آرکیسٹریشن درکار ہے۔
>
> ج: Foundry ہوسٹڈ ایجنٹ منتخب کریں۔

> س: مجھے اپنے ماڈلز اور آرکیسٹریشن درکار ہیں، لیکن صارفین ایجنٹ سے Microsoft 365 Copilot میں تعامل کرتے ہیں۔
>
> ج: کسٹم انجن ایجنٹ منتخب کریں۔

عمومی اصول: **دماغ Microsoft کے حوالے کرنا ہے؟ اعلانیہ یا پرامپٹ ایجنٹ۔ دماغ اپنے اختیار میں رکھنا ہے؟ کسٹم انجن یا ہوسٹڈ ایجنٹ.** یہاں، "دماغ" سے مراد آرکیسٹریشن ہے، صرف ماڈل کا انتخاب نہیں۔

### علم کی جانچ

**1۔ کیا Microsoft Copilot harness ایجنٹ کی نئی قسم ہے?**

<details>
<summary>جواب</summary>

نہیں۔ یہ رن ٹائم کا انتخاب ہے؛ Foundry پرامپٹ ایجنٹ، پرامپٹ ایجنٹ ہی رہتا ہے۔
</details>

**2۔ کون سی Foundry ایجنٹ قسم Microsoft Agent Framework کوڈ تعینات کرتی ہے?**

<details>
<summary>جواب</summary>

ہوسٹڈ ایجنٹ۔
</details>

**3۔ Microsoft 365 کی کون سی ایجنٹ قسم Copilot کا اپنا آرکیسٹریٹر استعمال کرتی ہے?**

<details>
<summary>جواب</summary>

اعلانیہ ایجنٹ۔
</details>

## کیا میں اپنے موجودہ Azure ایکو سسٹم کے ٹولز براہِ راست ضم کر سکتا ہوں، یا مجھے الگ حل درکار ہوں گے؟

جواب ہاں ہے، آپ اپنے موجودہ Azure ایکو سسٹم کے ٹولز براہِ راست ضم کر سکتے ہیں، خاص طور پر Microsoft Foundry Agent Service کے ساتھ، کیونکہ اسے دیگر Azure سروسز کے ساتھ بلا رکاوٹ کام کرنے کے لیے بنایا گیا ہے۔ مثال کے طور پر آپ Bing، Azure AI Search اور Azure Functions کو ضم کر سکتے ہیں۔ Microsoft Foundry کے ساتھ بھی گہرا انضمام موجود ہے۔

Microsoft Agent Framework، Azure سروسز کے ساتھ بھی انضمام کرتا ہے، بذریعہ `FoundryChatClient` اور Azure identity، جس سے آپ اپنے ایجنٹ کے ٹولز کے ذریعے براہِ راست Azure سروسز کو کال کر سکتے ہیں۔

## نمونہ کوڈ

Foundry نوٹ بک کے لیے، مکمل کریں [کورس کی سیٹ اپ اور سائن اِن کی جانچ](../00-course-setup/README.md#verify-your-setup). علیحدہ Azure OpenAI نوٹ بک براہِ راست ایک ماڈل کو کال کرتی ہے؛ وہاں کامیاب رن سے آپ کے Foundry پروجیکٹ تک رسائی کی جانچ نہیں ہوتی۔

- پورٹل کی مشق: [Microsoft Foundry میں ایجنٹ بنائیں](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness کے ساتھ Foundry پرامپٹ ایجنٹ بنائیں اور چلائیں (پیش نظارہ)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [ہوسٹڈ Agent Framework ایجنٹ تعینات کریں](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI ایجنٹ فریم ورکس کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) تاکہ دوسرے سیکھنے والوں سے ملیں، دفتری اوقات کی نشستوں میں شرکت کریں اور AI ایجنٹس سے متعلق اپنے سوالات کے جواب پائیں۔

## حوالہ جات

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework کا جائزہ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot کے اعلانیہ اور کسٹم انجن ایجنٹس کا موازنہ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service کا جائزہ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry میں پرامپٹ ایجنٹس</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">ہوسٹڈ ایجنٹ تعینات کریں</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework ہوسٹڈ ایجنٹ کا نمونہ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">پرامپٹ ایجنٹس کے ساتھ Microsoft Copilot harness استعمال کریں (پیش نظارہ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry میں Microsoft Copilot harness کا اعلان (28 اکتوبر 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio میں Microsoft Copilot harness (پیش نظارہ)</a>

## پچھلا سبق

[AI ایجنٹس اور ایجنٹ کے استعمال کے مواقع کا تعارف](../01-intro-to-ai-agents/README.md)

## اگلا سبق

[ایجنٹک ڈیزائن کے نمونوں کو سمجھنا](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->