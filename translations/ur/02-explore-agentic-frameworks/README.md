[![AI ایجنٹ فریم ورکس کا جائزہ](../../../translated_images/ur/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

# AI ایجنٹ فریم ورکس کا جائزہ

AI ایجنٹ فریم ورکس ایسے سافٹ ویئر پلیٹ فارمز ہیں جو AI ایجنٹس کی تخلیق، تعیناتی اور انتظام کو آسان بنانے کے لیے بنائے گئے ہیں۔ یہ فریم ورکس پہلے سے تیار کردہ اجزا، تجریدی پرتیں اور ٹولز فراہم کرتے ہیں، جو پیچیدہ AI نظاموں کی تیاری کو آسان بناتے ہیں۔

یہ فریم ورکس AI ایجنٹ کی تیاری کے عام مسائل کے لیے معیاری طریقے فراہم کرکے ڈویلپرز کو اپنی ایپلی کیشنز کے منفرد پہلوؤں پر توجہ دینے میں مدد دیتے ہیں۔ یہ AI نظام بنانے میں توسیع پذیری، رسائی اور کارکردگی بہتر بناتے ہیں۔

## تعارف 

اس سبق میں یہ موضوعات شامل ہوں گے:

- AI ایجنٹ فریم ورکس کیا ہیں اور یہ ڈویلپرز کو کیا کرنے کے قابل بناتے ہیں؟
- ٹیمیں اپنے ایجنٹ کی صلاحیتوں کا تیزی سے نمونہ بنانے، بار بار بہتر بنانے اور انہیں نکھارنے کے لیے ان کا استعمال کیسے کر سکتی ہیں؟
- Microsoft کے بنائے ہوئے فریم ورکس اور ٹولز میں کیا فرق ہے، مثلاً (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> اور <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- کیا میں اپنے موجودہ Azure ایکو سسٹم کے ٹولز براہِ راست ضم کر سکتا ہوں، یا مجھے الگ حل درکار ہوں گے؟
- Microsoft Foundry Agent Service کیا ہے اور یہ میری کس طرح مدد کر رہی ہے؟
- Microsoft کے کون سے ایجنٹ کی اقسام آپ کی ضرورت کے مطابق ہیں، اور Microsoft Copilot harness کا (پیش نظارہ) رن ٹائم کو کیسے بدلتا ہے؟

## سیکھنے کے مقاصد

اس سبق کے مقاصد آپ کو یہ سمجھنے میں مدد دینا ہیں:

- AI کی تیاری میں AI ایجنٹ فریم ورکس کا کردار۔
- ذہین ایجنٹس بنانے کے لیے AI ایجنٹ فریم ورکس سے فائدہ اٹھانے کا طریقہ۔
- AI ایجنٹ فریم ورکس کے ذریعے ممکن ہونے والی اہم صلاحیتیں۔
- Microsoft Agent Framework اور Microsoft Foundry Agent Service کے درمیان فرق۔
- یہ فیصلہ کرنا کہ آرکیسٹریشن اور رن ٹائم کا مالک کون ہے، اس بنیاد پر Microsoft ایجنٹ کی اقسام کا انتخاب کیسے کریں، اور ایجنٹ کی قسم اور Microsoft Copilot harness میں فرق کیسے کریں (پیش نظارہ).

## AI ایجنٹ فریم ورکس کیا ہیں اور یہ ڈویلپرز کو کیا کرنے کے قابل بناتے ہیں؟

روایتی AI فریم ورکس آپ کو اپنی ایپس میں AI ضم کرنے اور انہیں درج ذیل طریقوں سے بہتر بنانے میں مدد دے سکتے ہیں:

- **ذاتی نوعیت**: AI صارف کے رویّے اور ترجیحات کا تجزیہ کرکے ذاتی نوعیت کی تجاویز، مواد اور تجربات فراہم کر سکتا ہے۔
مثال: Netflix جیسی اسٹریمنگ سروسز دیکھنے کی تاریخ کی بنیاد پر فلمیں اور پروگرام تجویز کرنے کے لیے AI استعمال کرتی ہیں، جس سے صارفین کی دلچسپی اور اطمینان بڑھتا ہے۔
- **خودکاری اور کارکردگی**: AI دہرائے جانے والے کام خودکار بنا سکتا ہے، ورک فلو آسان کر سکتا ہے اور عملیاتی کارکردگی بہتر بنا سکتا ہے۔
مثال: کسٹمر سروس ایپس عام سوالات کے جواب دینے کے لیے AI سے چلنے والے چیٹ بوٹس استعمال کرتی ہیں، جس سے جواب دینے کا وقت کم ہوتا ہے اور انسانی ایجنٹس زیادہ پیچیدہ مسائل پر توجہ دے سکتے ہیں۔
- **بہتر صارف تجربہ**: AI آواز کی شناخت، قدرتی زبان کی پروسیسنگ اور پیش گوئی کرنے والے متن جیسی ذہین خصوصیات فراہم کرکے مجموعی صارف تجربہ بہتر بنا سکتا ہے۔
مثال: Siri اور Google Assistant جیسے ورچوئل اسسٹنٹس صوتی احکامات کو سمجھنے اور ان کا جواب دینے کے لیے AI استعمال کرتے ہیں، جس سے صارفین کے لیے اپنے آلات سے تعامل کرنا آسان ہو جاتا ہے۔

### یہ سب تو بہت اچھا لگتا ہے، ہے نا؟ پھر ہمیں AI ایجنٹ فریم ورک کی ضرورت کیوں ہے؟

AI ایجنٹ فریم ورکس محض AI فریم ورکس سے بڑھ کر ہیں۔ انہیں ایسے ذہین ایجنٹس بنانے کے لیے ڈیزائن کیا گیا ہے جو مخصوص اہداف حاصل کرنے کے لیے صارفین، دوسرے ایجنٹس اور اپنے ماحول سے تعامل کر سکیں۔ یہ ایجنٹس خودمختار رویّہ دکھا سکتے ہیں، فیصلے کر سکتے ہیں اور بدلتے ہوئے حالات کے مطابق خود کو ڈھال سکتے ہیں۔ آئیے AI ایجنٹ فریم ورکس کی ممکن کردہ چند اہم صلاحیتیں دیکھتے ہیں:

- **ایجنٹس کا باہمی تعاون اور ہم آہنگی**: ایسے متعدد AI ایجنٹس بنانے کے قابل بناتا ہے جو پیچیدہ کام حل کرنے کے لیے مل کر کام، رابطہ اور ہم آہنگی کر سکتے ہیں۔
- **کاموں کی خودکاری اور انتظام**: کئی مراحل پر مشتمل ورک فلو کی خودکاری، کاموں کی تفویض اور ایجنٹس کے درمیان کاموں کے متحرک انتظام کے طریقے فراہم کرتا ہے۔
- **سیاق و سباق کی سمجھ اور موافقت**: ایجنٹس کو سیاق و سباق سمجھنے، بدلتے ماحول کے مطابق ڈھلنے اور تازہ ترین معلومات کی بنیاد پر فیصلے کرنے کی صلاحیت دیتا ہے۔

مختصراً، ایجنٹس آپ کو زیادہ کام کرنے، خودکاری کو اگلے درجے تک لے جانے اور ایسے زیادہ ذہین نظام بنانے دیتے ہیں جو اپنے ماحول سے سیکھ اور اس کے مطابق ڈھل سکتے ہیں۔

## ایجنٹ کی صلاحیتوں کا تیزی سے نمونہ کیسے بنائیں، بار بار کیسے بہتر کریں اور انہیں کیسے نکھاریں؟

یہ شعبہ تیزی سے بدل رہا ہے، لیکن زیادہ تر AI ایجنٹ فریم ورکس میں کچھ باتیں مشترک ہیں جو آپ کو تیزی سے نمونہ بنانے اور اسے بہتر کرنے میں مدد دے سکتی ہیں؛ مثلاً ماڈیولر اجزا، باہمی تعاون کے ٹولز اور حقیقی وقت میں سیکھنا۔ آئیے ان پر نظر ڈالتے ہیں:

- **ماڈیولر اجزا استعمال کریں**: AI SDKs پہلے سے تیار کردہ اجزا پیش کرتے ہیں، جیسے AI اور میموری کنیکٹرز، قدرتی زبان یا کوڈ پلگ اِنز کے ذریعے فنکشن کالنگ، پرامپٹ ٹیمپلیٹس اور مزید۔
- **باہمی تعاون کے ٹولز سے فائدہ اٹھائیں**: ایجنٹس کو مخصوص کردار اور کام دے کر ڈیزائن کریں تاکہ وہ باہمی تعاون کے ورک فلو کی جانچ اور بہتری کر سکیں۔
- **حقیقی وقت میں سیکھیں**: ایسے فیڈبیک لوپس نافذ کریں جن میں ایجنٹس تعاملات سے سیکھیں اور اپنے رویّے کو متحرک طور پر تبدیل کریں۔

### ماڈیولر اجزا استعمال کریں

Microsoft Agent Framework جیسے SDKs پہلے سے تیار کردہ اجزا فراہم کرتے ہیں، مثلاً AI کنیکٹرز، ٹول کی تعریفیں اور ایجنٹ مینجمنٹ۔

**ٹیمیں انہیں کیسے استعمال کر سکتی ہیں**: ٹیمیں ابتدا سے سب کچھ بنائے بغیر ان اجزا کو تیزی سے جوڑ کر ایک کارآمد پروٹوٹائپ بنا سکتی ہیں، جس سے تیز تجربہ کاری اور بار بار بہتری ممکن ہوتی ہے۔

**عملی طور پر یہ کیسے کام کرتا ہے**: آپ صارف کے ان پٹ سے معلومات اخذ کرنے کے لیے پہلے سے تیار کردہ پارسر، ڈیٹا محفوظ کرنے اور بازیافت کرنے کے لیے میموری ماڈیول، اور صارفین سے تعامل کے لیے پرامپٹ جنریٹر استعمال کر سکتے ہیں، اور ان اجزا کو ابتدا سے بنانے کی ضرورت نہیں پڑتی۔

**مثالی کوڈ**. آئیے دیکھتے ہیں کہ Microsoft Agent Framework کو استعمال کرکے آپ ماڈل سے ٹول کالنگ کے ذریعے صارف کے ان پٹ کا جواب کیسے حاصل کر سکتے ہیں: `FoundryChatClient` کے ساتھ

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

اس مثال سے آپ دیکھ سکتے ہیں کہ صارف کے ان پٹ سے اہم معلومات، مثلاً پرواز کی بکنگ کی درخواست میں روانگی کا مقام، منزل اور تاریخ، اخذ کرنے کے لیے پہلے سے تیار کردہ پارسر سے کیسے فائدہ اٹھایا جا سکتا ہے۔ یہ ماڈیولر طریقہ آپ کو اعلیٰ سطح کی منطق پر توجہ دینے دیتا ہے۔

### باہمی تعاون کے ٹولز سے فائدہ اٹھائیں

Microsoft Agent Framework جیسے فریم ورکس متعدد ایسے ایجنٹس بنانے میں سہولت دیتے ہیں جو مل کر کام کر سکتے ہیں۔

**ٹیمیں انہیں کیسے استعمال کر سکتی ہیں**: ٹیمیں ایجنٹس کو مخصوص کردار اور کام دے کر باہمی تعاون کے ورک فلو کی جانچ اور بہتری کر سکتی ہیں، جس سے پورے نظام کی کارکردگی بہتر ہوتی ہے۔

**عملی طور پر یہ کیسے کام کرتا ہے**: آپ ایجنٹس کی ایک ٹیم بنا سکتے ہیں جس میں ہر ایجنٹ کا مخصوص کام ہو، مثلاً ڈیٹا بازیافت کرنا، تجزیہ کرنا یا فیصلے کرنا۔ یہ ایجنٹس مشترکہ مقصد، مثلاً صارف کے سوال کا جواب دینے یا کوئی کام مکمل کرنے، کے لیے رابطہ اور معلومات کا تبادلہ کر سکتے ہیں۔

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

پچھلے کوڈ میں آپ دیکھ سکتے ہیں کہ متعدد ایجنٹس مل کر ڈیٹا کا تجزیہ کرنے والا کام کیسے تخلیق کیا جا سکتا ہے۔ ہر ایجنٹ ایک مخصوص کام انجام دیتا ہے اور مطلوبہ نتیجہ حاصل کرنے کے لیے ایجنٹس کے درمیان ہم آہنگی سے کام چلایا جاتا ہے۔ مخصوص کرداروں والے وقف شدہ ایجنٹس بنا کر آپ کام کی کارکردگی اور مؤثریت بہتر کر سکتے ہیں۔

### حقیقی وقت میں سیکھیں

جدید فریم ورکس حقیقی وقت میں سیاق و سباق سمجھنے اور اس کے مطابق ڈھلنے کی صلاحیتیں فراہم کرتے ہیں۔

**ٹیمیں انہیں کیسے استعمال کر سکتی ہیں**: ٹیمیں ایسے فیڈبیک لوپس نافذ کر سکتی ہیں جن میں ایجنٹس تعاملات سے سیکھتے اور اپنے رویّے کو متحرک طور پر تبدیل کرتے ہیں، جس سے صلاحیتوں میں مسلسل بہتری اور نکھار آتا ہے۔

**عملی طور پر یہ کیسے کام کرتا ہے**: ایجنٹس صارفین کے فیڈبیک، ماحولیاتی ڈیٹا اور کام کے نتائج کا تجزیہ کرکے اپنا علمی ذخیرہ اپ ڈیٹ، فیصلہ سازی کے الگورتھم میں تبدیلی اور وقت کے ساتھ کارکردگی بہتر کر سکتے ہیں۔ سیکھنے کا یہ تکراری عمل ایجنٹس کو بدلتے حالات اور صارفین کی ترجیحات کے مطابق ڈھلنے دیتا ہے، جس سے نظام کی مجموعی مؤثریت بڑھتی ہے۔

## Microsoft Agent Framework اور Microsoft Foundry Agent Service میں کیا فرق ہے؟

ان طریقوں کا موازنہ کرنے کے کئی طریقے ہیں، لیکن آئیے ان کے ڈیزائن، صلاحیتوں اور مطلوبہ استعمال کے لحاظ سے چند اہم فرق دیکھتے ہیں:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ایجنٹس اور ملٹی ایجنٹ ورک فلو بنانے کے لیے SDKs فراہم کرتا ہے۔ `FoundryChatClient` یہ آپ کی ایپلی کیشن کو Foundry پروجیکٹ میں ماڈل کی تعیناتی سے جوڑتا ہے؛ یہ Foundry کے زیرِ انتظام ایجنٹ تخلیق یا شائع نہیں کرتا۔ کوڈ اور ٹولز کال کرنے والے پراسیس میں چلتے ہیں، اور Azure کی شناختی سہولت بغیر کلید رسائی فراہم کرتی ہے۔

**استعمال کے مواقع**: ٹولز کے استعمال، کئی مراحل پر مشتمل ورک فلو اور انٹرپرائز انضمام کے حالات کے ساتھ، پروڈکشن کے لیے تیار AI ایجنٹس بنانا۔

Microsoft Agent Framework کے چند اہم بنیادی تصورات یہ ہیں:

- **ایجنٹس**. `FoundryChatClient` ماڈل کلائنٹ ہے۔ اسے کال کرنے سے `provider.as_agent()` آپ کی ایپلی کیشن میں Agent Framework ایجنٹ بنتا ہے، جسے نام، ہدایات اور ٹولز کے ساتھ ترتیب دیا جاتا ہے۔ ایجنٹ یہ کام کر سکتا ہے:
  - **صارف کے پیغامات پراسیس کرنا** اور آپ کے Foundry پروجیکٹ میں ماڈل کی تعیناتی کے ذریعے جوابات تیار کرنا۔
  - **ٹولز کال کرنا** گفتگو کے سیاق و سباق کی بنیاد پر خودکار طور پر۔
  - **گفتگو جاری رکھنا** جب آپ کی ایپلی کیشن وہی تھریڈ دوبارہ استعمال کرے۔

  ایجنٹ بنانے کا طریقہ دکھانے والا کوڈ کا اقتباس یہ ہے:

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

- **ٹولز**. یہ فریم ورک Python فنکشنز کو ٹولز کے طور پر متعین کرنے کی سہولت دیتا ہے، جنہیں ایجنٹ خودکار طور پر چلا سکتا ہے۔ ایجنٹ بناتے وقت ٹولز رجسٹر کیے جاتے ہیں:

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

- **ملٹی ایجنٹ ہم آہنگی**. آپ مختلف تخصصات والے متعدد ایجنٹس بنا کر ان کے کام میں ہم آہنگی پیدا کر سکتے ہیں:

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

- **Azure شناختی انضمام**. یہ فریم ورک محفوظ، کلید کے بغیر توثیق کے لیے `AzureCliCredential` (یا `DefaultAzureCredential`) استعمال کرتا ہے، جس سے API کیز کا براہِ راست انتظام کرنے کی ضرورت نہیں رہتی۔

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (جسے پہلے Azure AI Agent Service کہا جاتا تھا،) ایجنٹس بنانے، تعینات کرنے اور بڑے پیمانے پر چلانے کے لیے ایک منظم پلیٹ فارم ہے۔ یہ prompt agents، آواز پر مبنی prompt agents اور hosted agents کو سپورٹ کرتا ہے، جن میں Microsoft Foundry کے معاون ماڈلز اور ٹولز استعمال کیے جا سکتے ہیں۔

Foundry شناخت، توسیع پذیری اور مشاہدہ پذیری فراہم کرتا ہے۔ ایجنٹ کی قسم کا انتخاب طے کرتا ہے کہ آرکیسٹریشن Foundry سنبھالے گا یا آپ کا اپنا ایجنٹ کوڈ چلائے گا۔

مرکزی Python نوٹ بک ایجنٹ کو آپ کے kernel میں چلاتی ہے اور پروجیکٹ کی Responses API کو درخواستیں بھیجتی ہے۔ اس کے بجائے ایجنٹ Foundry میں چلانے کے لیے، ایک منظم prompt agent بنائیں یا اپنے فریم ورک کوڈ کو hosted agent کے طور پر تعینات کریں۔

### ایک منظم prompt agent بنائیں

کے برعکس، `provider.as_agent()`, `project.agents.create_version()` یہ آپ کے پروجیکٹ میں ورژن شدہ تعریف محفوظ کرتا ہے۔ یہ مثال اس ترتیب کو استعمال کرتی ہے جو [کورس سیٹ اپ](../00-course-setup/README.md)میں دی گئی ہے۔ یہ مینو اسسٹنٹ سے ایک ہی گفتگو میں دو سوال پوچھتی ہے، پھر گفتگو اور بنائے گئے ورژن کو حذف کر دیتی ہے۔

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

### Microsoft Copilot harness کے ساتھ prompt agent بنائیں (پیش نظارہ)

harness ایک اختیاری رن ٹائم ہے، **نئے prompt agent**, کی کوئی دوسری ایجنٹ قسم نہیں۔ ریپوزٹری کی جڑ سے [harness بنانے اور چلانے کا نمونہ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) کورس سیٹ اپ مکمل کرنے کے بعد [کورس سیٹ اپ](../00-course-setup/README.md)چلائیں۔ یہ پروجیکٹ اینڈ پوائنٹ اور ماڈل کی تعیناتی کو `.env`میں استعمال کرتا ہے، منفرد نام والا prompt agent بناتا ہے، agent-scoped Responses کلائنٹ کے ذریعے اسے چلاتا ہے، پھر گفتگو اور ایجنٹ حذف کر دیتا ہے۔

نمونے میں harness سے کہا جاتا ہے کہ وہ اپنے الگ تھلگ ورک اسپیس میں ایک فرضی سفرنامہ بنائے اور پڑھے۔ پہلے سے موجود ورک اسپیس ٹولز بطورِ طے شدہ فعال ہوتے ہیں، لیکن ماڈل اور ٹولز کی دستیابی پروجیکٹ کے علاقے اور سروس پالیسی پر منحصر ہے۔ پروجیکٹ کو یہ درکار ہے: **Foundry User**, اور ماڈل کو ایسے علاقے میں reasoning اور tool calling کی معاونت کرنی چاہیے جہاں harness دستیاب ہو۔ پیش نظارہ خصوصیات تبدیل ہو سکتی ہیں، اور Microsoft پروڈکشن کے لیے Foundry harness preview کی سفارش نہیں کرتا۔ harness کے لیے واضح conversation اور agent-scoped endpoint درکار ہے؛ اسے پروجیکٹ سطح کے Responses endpoint یا `previous_response_id`.

### Hosted agent تعینات کریں

Hosted agent آپ کا فریم ورک کوڈ Foundry میں چلاتا ہے۔ اوپر دی گئی prompt-agent مثال کے برعکس، اس طریقے میں ایپلی کیشن کوڈ کو پیکج کرکے تعینات کیا جاتا ہے اور اس کے لیے **Foundry Project Manager** کا کردار، مطابقت رکھنے والا پروجیکٹ/ماڈل، اور hosted agent کی ضروریات، مثلاً Application Insights، درکار ہیں۔ تازہ ترین ابتدا سے آخر تک تخلیق، تعیناتی، اجرا اور صفائی کے طریقۂ کار کے لیے [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) اور اس کے [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) پر عمل کریں۔

موجودہ [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) یہ دکھاتا ہے کہ فریم ورک کوڈ مقامی طور پر Responses پروٹوکول کیسے فراہم کر سکتا ہے؛ یہ بذاتِ خود Foundry کی تعیناتی نہیں ہے۔ دیکھیں [Lesson 16](../16-deploying-scalable-agents/README.md) پروڈکشن میں تعیناتی کے طریقوں کے لیے۔

### بنیادی تصورات

- **ایجنٹ کا ورژن**: Foundry میں محفوظ ماڈل، ہدایات اور ٹولز۔ ایجنٹ کا نام بتانے سے سروس ہر باری پر یہی تعریف استعمال کرتی ہے۔
- **گفتگو**: سروس کی جانب محفوظ کردہ تاریخ، جسے دونوں کالز استعمال کرتی ہیں۔ اس کی ID دوبارہ استعمال کرنے سے مینو اسسٹنٹ سمجھ سکتا ہے کہ ”یہ“ کس چیز کی طرف اشارہ ہے۔
- **جواب**: ایک باری کا نتیجہ، جس میں متن اور ٹول کالز شامل ہو سکتی ہیں۔ متنی جواب کے لیے `output_text` پڑھیں۔

سروس کے لائف سائیکل اور دوسری زبانوں کی مثالوں کے لیے [Microsoft Foundry prompt-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) دیکھیں۔

**استعمال کے مواقع**: Microsoft Foundry Agent Service انٹرپرائز ایپلی کیشنز کے لیے بنایا گیا ہے، جنہیں محفوظ، توسیع پذیر اور لچک دار AI ایجنٹ کی تعیناتی درکار ہو۔

## ان طریقوں میں کیا فرق ہے؟
 
بظاہر ان میں کچھ مماثلت ہے، لیکن ان کے ڈیزائن، صلاحیتوں اور مطلوبہ استعمال کے لحاظ سے چند اہم فرق ہیں:
 
- **Microsoft Agent Framework (MAF)**: AI ایجنٹس بنانے کے لیے پروڈکشن کے لیے تیار SDK ہے۔ یہ ٹول کالنگ، گفتگو کے انتظام اور Azure کی شناختی سہولت کے انضمام والے ایجنٹس بنانے کے لیے ایک سادہ API فراہم کرتا ہے۔
- **Microsoft Foundry Agent Service**: Microsoft Foundry میں ایجنٹس کے لیے ایک پلیٹ فارم اور تعیناتی سروس ہے۔ یہ Azure OpenAI، Azure AI Search، Bing Search اور کوڈ ایگزیکیوشن جیسی سروسز سے پہلے سے موجود رابطہ فراہم کرتی ہے۔
 
اب بھی فیصلہ نہیں کر پا رہے کہ کون سا منتخب کریں؟

### استعمال کے مواقع
 
آئیے چند عام استعمال کے مواقع دیکھتے ہیں اور یہ فیصلہ کرنے میں آپ کی مدد کرتے ہیں:
 
> س: میں پروڈکشن AI ایجنٹ ایپلی کیشنز بنا رہا ہوں اور جلد آغاز کرنا چاہتا ہوں
>

>ج: Microsoft Agent Framework ایک بہترین انتخاب ہے۔ یہ `FoundryChatClient` کے ذریعے سادہ، Pythonic API فراہم کرتا ہے، جس سے آپ کوڈ کی چند سطروں میں ٹولز اور ہدایات والے ایجنٹس متعین کر سکتے ہیں۔

>س: مجھے Search اور کوڈ ایگزیکیوشن جیسے Azure انضمام کے ساتھ انٹرپرائز درجے کی تعیناتی درکار ہے
>
> A: Microsoft Foundry Agent Service سب سے موزوں ہے۔ یہ ایک پلیٹ فارم سروس ہے جو متعدد ماڈلز، Azure AI Search، Bing Search اور Azure Functions کے لیے پہلے سے موجود صلاحیتیں فراہم کرتی ہے۔ یہ Foundry Portal میں اپنے ایجنٹس بنانا اور انہیں بڑے پیمانے پر تعینات کرنا آسان بناتی ہے۔
 
> Q: میں اب بھی الجھن میں ہوں، بس مجھے ایک آپشن بتا دیں
>
> A: اپنے ایجنٹس بنانے کے لیے Microsoft Agent Framework سے شروع کریں، اور پھر جب آپ کو انہیں پروڈکشن میں تعینات کرنے اور بڑے پیمانے پر چلانے کی ضرورت ہو تو Microsoft Foundry Agent Service استعمال کریں۔ یہ طریقہ آپ کو اپنے ایجنٹ کی منطق پر تیزی سے کام کرنے کے ساتھ ساتھ انٹرپرائز میں تعیناتی کا واضح راستہ فراہم کرتا ہے۔
 
آئیے اہم فرقوں کا خلاصہ ایک جدول میں کرتے ہیں:

| فریم ورک | توجہ | بنیادی تصورات | استعمال کے مواقع |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ٹول کالنگ کے ساتھ سادہ ایجنٹ SDK | Agents، Tools، Azure Identity | AI ایجنٹس بنانا، ٹولز کا استعمال، متعدد مراحل پر مشتمل ورک فلو |
| Microsoft Foundry Agent Service | لچکدار ماڈلز، انٹرپرائز سیکیورٹی، کوڈ کی جنریشن، ٹول کالنگ | ماڈیولرٹی، اشتراکِ عمل، عمل کی آرکیسٹریشن | محفوظ، بڑے پیمانے پر قابلِ توسیع اور لچکدار AI ایجنٹ کی تعیناتی |

## Microsoft ایجنٹس کی اقسام ایک نظر میں

Microsoft ایجنٹس کی درجہ بندی پلیٹ فارم کے لحاظ سے کرتا ہے، اس لیے ایک ہی لفظ مختلف انتخابوں کے لیے استعمال ہو سکتا ہے۔ ایک سوال سے آغاز کریں: **آرکیسٹریشن اور رن ٹائم کا مالک کون ہے — Microsoft یا آپ؟** آرکیسٹریشن کا مطلب ہے یہ طے کرنا کہ آگے کیا ہوگا: ماڈل کو کال کرنا، کوئی ٹول استعمال کرنا، یا کام کسی اور کو سونپنا۔ رن ٹائم وہ ماحول ہے جو ان مراحل کو انجام دیتا ہے۔

اس سوال کو سبق 01 میں بیان کردہ رویے پر مبنی ایجنٹ اقسام سے الگ رکھیں۔ مقصد پر مبنی سفری معاون Microsoft کے کئی مختلف پلیٹ فارمز استعمال کر سکتا ہے۔ یہاں آپ یہ انتخاب کر رہے ہیں کہ اسے کیسے بنانا اور چلانا ہے، نہ کہ اس کا مقصد بدل رہے ہیں۔ پہلے طے کریں کہ ایجنٹ کے اجرا کا کتنا حصہ آپ کے کنٹرول میں ہونا چاہیے، پھر پلیٹ فارم کے آپشنز کا موازنہ کریں۔

### Microsoft 365 Copilot

اگر آپ کے صارفین Microsoft 365 Copilot میں کام کرتے ہیں، تو Copilot کے اپنے انجن کو وسعت دینے اور اپنے انجن والے ایجنٹ کو منسلک کرنے میں سے انتخاب کریں۔ دونوں طریقے ایجنٹ کو وہاں لا سکتے ہیں جہاں لوگ کام کرتے ہیں؛ اہم فرق یہ ہے کہ اس کے ماڈلز اور آرکیسٹریشن کو کون کنٹرول کرتا ہے۔

| قسم | یہ کیا ہے | اسے کون چلاتا ہے | کس کے ذریعے بنائیں |
| --- | --- | --- | --- |
| Declarative agent | Copilot کے آرکیسٹریٹر اور ماڈلز میں آپ کی ہدایات، معلومات اور کارروائیاں شامل کرتا ہے۔ Microsoft 365 کی سیکیورٹی، تعمیل اور ذمہ دار AI کے تقاضے وراثت میں لیتا ہے۔ | Microsoft، Microsoft 365 میں انجن چلاتا ہے۔ ایجنٹ کی اضافی ہوسٹنگ کی ضرورت نہیں۔ | Agent Builder یا Copilot Studio؛ معاونت یافتہ پرو کوڈ منظرناموں کے لیے موجودہ تجویز Work IQ Dev Tools ہے۔ |
| Custom engine agent | پیچیدہ، خودمختار، یا ایجنٹ سے ایجنٹ کے منظرناموں کے لیے آپ کو ماڈلز، آرکیسٹریشن، معلومات اور مہارتیں منتخب کرنے دیتا ہے۔ | آپ کا منتخب کردہ انجن Copilot کی بلٹ اِن آرکیسٹریشن سے باہر چلتا ہے۔ حسبِ ضرورت حل کے لیے Microsoft 365 سے باہر ہوسٹنگ درکار ہے؛ Copilot Studio ایک منظم آپشن فراہم کرتا ہے۔ | Copilot Studio، Microsoft 365 Agents SDK/Toolkit، Microsoft Agent Framework۔ |

انتخاب صرف اس ایپ کی بنیاد پر نہ کریں جہاں ایجنٹ ظاہر ہوتا ہے۔ Teams یا Outlook کا تجربہ خودبخود یہ معنی نہیں رکھتا کہ وہ declarative agent ہے۔ اگر اس تجربے کے پیچھے آپ کو اپنے ماڈلز اور آرکیسٹریشن درکار ہیں، تو اس کے بجائے custom engine agent پر غور کریں۔ Custom engine کے ساتھ یہ یقینی بنانا بھی آپ کی ذمہ داری ہے کہ آپ کا حل سیکیورٹی، تعمیل اور ذمہ دار AI کے تقاضے پورے کرے۔

### Microsoft Foundry Agent Service

Azure میں، Foundry Agent Service کنفیگریشن اور کوڈ کے درمیان اسی طرح کا انتخاب فراہم کرتا ہے۔ اگر آپ کی ضرورت ہدایات، ایک ماڈل اور ٹولز سے پوری ہوتی ہے تو prompt agent منتخب کریں۔ اگر آپ کی ایپلیکیشن کو فریم ورک اور آرکیسٹریشن فراہم کرنے کی ضرورت ہے تو hosted agent منتخب کریں۔

| قسم | یہ کیا ہے | اسے کون چلاتا ہے | اسے تب منتخب کریں جب |
| --- | --- | --- | --- |
| Prompt agent | ماڈل، ہدایات اور ٹولز کی ورژن شدہ کنفیگریشن، جسے Responses API کے ذریعے طلب کیا جاتا ہے۔ | Foundry آرکیسٹریشن اور رن ٹائم چلاتا ہے۔ | آپ آرکیسٹریشن کوڈ تعینات کیے بغیر تیز ترین راستہ چاہتے ہیں۔ |
| Microsoft Copilot harness کے ساتھ Prompt agent (preview) | یہی prompt-agent قسم، جس میں اختیاری منظم harness رن ٹائم شامل ہے۔ | Foundry، harness اور اس کے الگ تھلگ ورک اسپیس کو چلاتا ہے۔ | آپ کو معاونت یافتہ متعدد مراحل پر مشتمل فائل، ٹول یا اسکل کا کام درکار ہے اور preview کی حدود قابلِ قبول ہیں۔ |
| Voice-based prompt agent | ایک ریئل ٹائم وائس ایجنٹ جو Voice Live کے ذریعے منسلک ہوتا ہے۔ | Foundry وائس آرکیسٹریشن کا انتظام کرتا ہے۔ | آپ کو وائس آرکیسٹریشن کی ہوسٹنگ کے بغیر بول چال پر مبنی تعاملات درکار ہیں۔ |
| Hosted agent | آپ کا کوڈ اور فریم ورک، مثلاً Microsoft Agent Framework یا LangGraph، جو کنٹینر میں چلتا ہے۔ | ایجنٹ کی منطق آپ کے اختیار میں ہوتی ہے؛ Foundry اینڈ پوائنٹ، شناخت، اسکیلنگ اور مشاہدہ پذیری فراہم کرتا ہے۔ | آپ کو اپنا فریم ورک، اسٹیٹ، مڈل ویئر، یا متعدد ایجنٹس کی آرکیسٹریشن درکار ہے۔ یہ کورس کے Agent Framework کوڈ کے لیے تعیناتی کا راستہ ہے۔ |

Foundry کو کال کرنے کے لیے محفوظ کردہ ایجنٹ ہونا ضروری نہیں۔ اگر آپ کی ایپلیکیشن ہر درخواست کے ساتھ ماڈل، ہدایات اور ٹولز فراہم کرتی ہے تو Responses API کو براہِ راست کال کریں۔ اس آپشن کو محفوظ کردہ prompt agent سے الگ رکھیں: ایجنٹ کی تعریف آپ کی ایپلیکیشن میں ہوتی ہے، نہ کہ ورژن شدہ Foundry ایجنٹ ریسورس میں۔

> [!NOTE]
> Foundry declarative workflows (preview) یکم دسمبر 2026 کو ریٹائر ہو گئے۔ اس کے بجائے Microsoft Agent Framework کے ساتھ کوڈ پر مبنی آرکیسٹریشن استعمال کریں۔ اس ریٹائرمنٹ کا hosted agents میں کوڈ پر مبنی آرکیسٹریشن پر کوئی اثر نہیں پڑتا۔ [ورک فلو کی منتقلی کی رہنمائی](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) دیکھیں۔

### Microsoft Copilot harness — ایک رن ٹائم، ایجنٹ کی نئی قسم نہیں

Harness ماڈل کے گرد موجود وہ انجن ہے جو ایجنٹ کا عمل چلاتا ہے۔ **Microsoft Copilot harness (preview)** رن ٹائم پر اگلا قدم طے کرتا ہے، ٹولز کو کال کرتا ہے، اسکلز لاگو کرتا ہے، سینڈ باکس میں فائلوں کے ساتھ کام کرتا ہے، اور کام ذیلی ایجنٹس کو سونپتا ہے۔ Microsoft اس عمل اور سینڈ باکس کو چلاتا ہے؛ آپ معلومات، اسکلز اور ٹولز فراہم کرتے ہیں۔

**Foundry میں (عوامی preview)**، جس کا اعلان 28 اکتوبر 2026 کو کیا گیا، harness، prompt agents کے لیے ایک اختیاری رن ٹائم ہے۔ آپ کا ریسورس prompt agent ہی رہتا ہے، اور آپ اسے اب بھی Responses API کے ذریعے طلب کرتے ہیں۔ اس رن ٹائم کو منتخب کرنے سے آپ کا ایجنٹ hosted agent نہیں بن جاتا۔

یہ فائل سسٹم، شیل، ویب فیچ اور ذیلی ایجنٹ کے بلٹ اِن ٹولز کے ساتھ معاونت یافتہ MCP ٹولز اور دوبارہ قابلِ استعمال اسکلز شامل کرتا ہے، جو `SKILL.md` کے ساتھ فولڈرز کی صورت میں پیک کیے جاتے ہیں۔ ہر گفتگو کو الگ سینڈ باکس شدہ ورک اسپیس ملتا ہے۔ اس تصور کو [سبق 12 کی context engineering](../12-context-engineering/README.md) سے جوڑیں: اسکلز ایجنٹ کو اس کے کام کے لیے دوبارہ قابلِ استعمال طریقۂ کار اور معاون سیاق و سباق فراہم کرتی ہیں۔

**Copilot Studio میں (preview)**، harness معیاری harness کا متبادل ہے۔ گفتگو کے واضح موضوعات لکھنے کے بجائے ایجنٹ کو عام زبان میں بیان کریں۔ اسکلز، prompt tools کی جگہ لیتی ہیں؛ hooks، topics کی جگہ لیتے ہیں؛ اور code interpreter پہلے سے شامل ہے۔ Memory (preview) پچھلے تعاملات سے سیاق و سباق شامل کرتی ہے؛ بنیادی memory تصورات کے لیے [سبق 13](../13-agent-memory/README.md) دیکھیں۔ ان ایجنٹس کو بنانا، جانچنا، ان کا جائزہ لینا اور استعمال کرنا، استعمال پر مبنی بلنگ کے ذریعے Copilot Credits خرچ کر سکتا ہے۔

انتخاب کرنے سے پہلے preview کی حدود دیکھ لیں۔ Foundry میں ایجنٹ بناتے وقت ہی harness منتخب کریں؛ آپ موجودہ ایجنٹ کو تبدیل نہیں کر سکتے، اور اپنا ماڈل لانے کی معاونت نہیں ہے۔ Copilot Studio میں بھی آپ تخلیق کے وقت انتخاب کرتے ہیں، لیکن موجودہ دستاویزات معیاری harness والے ایجنٹ سے harness-powered ایجنٹ بنانے کی معاونت کرتی ہیں؛ واپس منتقلی کی معاونت نہیں ہے۔ یہ فرض نہ کریں کہ دونوں پلیٹ فارمز میں منتقلی کے آپشنز یکساں ہیں۔ Microsoft، Foundry harness preview کو پروڈکشن ورک لوڈز کے لیے تجویز نہیں کرتا۔

### مجھے کون سا منتخب کرنا چاہیے؟

> Q: میرا ایجنٹ Teams یا Outlook میں ہے، اور میں چاہتا ہوں کہ Microsoft سب کچھ چلائے۔
>
> A: Microsoft 365 Copilot کے انجن کے ساتھ declarative agent منتخب کریں۔

> Q: میں Azure میں سب سے تیز رفتار منظم ایجنٹ چاہتا ہوں۔
>
> A: Foundry prompt agent سے شروع کریں۔

> Q: میرے prompt agent کو فائل، ٹول اور اسکل کے متعدد مراحل پر مشتمل کام درکار ہیں، اور preview قابلِ قبول ہے۔
>
> A: Microsoft Copilot harness (preview) کے ساتھ prompt agent پر غور کریں۔

> Q: مجھے اپنا فریم ورک، اسٹیٹ، مڈل ویئر، یا متعدد ایجنٹس کی آرکیسٹریشن درکار ہے۔
>
> A: Foundry hosted agent منتخب کریں۔

> Q: مجھے اپنے ماڈلز اور آرکیسٹریشن درکار ہیں، لیکن صارفین ایجنٹ سے Microsoft 365 Copilot میں رابطہ کرتے ہیں۔
>
> A: Custom engine agent منتخب کریں۔

عمومی اصول: **کیا آپ چاہتے ہیں کہ Microsoft دماغ چلائے؟ Declarative یا prompt agent۔ کیا دماغ کا اختیار آپ کے پاس ہونا چاہیے؟ Custom engine یا hosted agent۔** یہاں "دماغ" سے مراد آرکیسٹریشن ہے، صرف ماڈل کا انتخاب نہیں۔

### اپنی معلومات جانچیں

**1. کیا Microsoft Copilot harness ایجنٹ کی نئی قسم ہے؟**

<details>
<summary>جواب</summary>

نہیں۔ یہ رن ٹائم کا انتخاب ہے؛ Foundry prompt agent، prompt agent ہی رہتا ہے۔
</details>

**2. کون سی Foundry ایجنٹ قسم، Microsoft Agent Framework کوڈ تعینات کرتی ہے؟**

<details>
<summary>جواب</summary>

Hosted agent۔
</details>

**3. Microsoft 365 ایجنٹ کی کون سی قسم Copilot کا اپنا آرکیسٹریٹر استعمال کرتی ہے؟**

<details>
<summary>جواب</summary>

Declarative agent۔
</details>

## کیا میں اپنے موجودہ Azure ecosystem ٹولز کو براہِ راست ضم کر سکتا ہوں، یا مجھے الگ حل درکار ہیں؟

جواب ہاں ہے، آپ اپنے موجودہ Azure ecosystem ٹولز کو براہِ راست، خاص طور پر Microsoft Foundry Agent Service کے ساتھ ضم کر سکتے ہیں، کیونکہ اسے Azure کی دیگر سروسز کے ساتھ بغیر کسی رکاوٹ کے کام کرنے کے لیے بنایا گیا ہے۔ مثال کے طور پر آپ Bing، Azure AI Search، اور Azure Functions کو ضم کر سکتے ہیں۔ Microsoft Foundry کے ساتھ گہرا انضمام بھی موجود ہے۔

Microsoft Agent Framework بھی `FoundryChatClient` اور Azure identity کے ذریعے Azure سروسز کے ساتھ ضم ہوتا ہے، جس سے آپ اپنے ایجنٹ ٹولز سے براہِ راست Azure سروسز کو کال کر سکتے ہیں۔

## نمونہ کوڈ

Foundry نوٹ بک کے لیے، [کورس سیٹ اپ اور سائن ان کی جانچیں](../00-course-setup/README.md#verify-your-setup) مکمل کریں۔ علیحدہ Azure OpenAI نوٹ بک براہِ راست ایک ماڈل کو کال کرتی ہے؛ وہاں کامیاب اجرا سے آپ کے Foundry پروجیکٹ تک رسائی کی جانچ نہیں ہوتی۔

- پورٹل کی مشق: [Microsoft Foundry میں ایک ایجنٹ بنائیں](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness (preview) کے ساتھ Foundry prompt agent بنائیں اور طلب کریں](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [ایک hosted Agent Framework ایجنٹ تعینات کریں](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks کے بارے میں مزید سوالات ہیں؟

دوسرے سیکھنے والوں سے ملنے، دفتری اوقات میں شرکت کرنے اور اپنے AI ایجنٹس سے متعلق سوالات کے جوابات پانے کے لیے [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) میں شامل ہوں۔

## حوالہ جات

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework کا جائزہ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot کے declarative اور custom engine ایجنٹس کا موازنہ کریں</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service کا جائزہ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry میں prompt agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">ایک hosted agent تعینات کریں</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent نمونہ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agents کے ساتھ Microsoft Copilot harness استعمال کریں (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry میں Microsoft Copilot harness کا اعلان (28 اکتوبر 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio میں Microsoft Copilot harness (preview)</a>

## پچھلا سبق

[AI ایجنٹس اور ایجنٹ کے استعمال کے مواقع کا تعارف](../01-intro-to-ai-agents/README.md)

## اگلا سبق

[Agentic ڈیزائن پیٹرنز کو سمجھنا](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->