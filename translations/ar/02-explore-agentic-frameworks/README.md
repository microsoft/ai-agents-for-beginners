[![استكشاف أطر عمل وكلاء الذكاء الاصطناعي](../../../translated_images/ar/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

# استكشاف أطر عمل وكلاء الذكاء الاصطناعي

أطر عمل وكلاء الذكاء الاصطناعي هي منصات برمجية صُممت لتبسيط إنشاء وكلاء الذكاء الاصطناعي ونشرهم وإدارتهم. توفر هذه الأطر للمطورين مكونات وأدوات وتجريدات جاهزة تُسهّل تطوير أنظمة الذكاء الاصطناعي المعقدة.

تساعد هذه الأطر المطورين على التركيز على الجوانب الفريدة لتطبيقاتهم، من خلال توفير أساليب موحدة للتعامل مع التحديات الشائعة في تطوير وكلاء الذكاء الاصطناعي. كما تعزز قابلية التوسع وإمكانية الوصول والكفاءة في بناء أنظمة الذكاء الاصطناعي.

## مقدمة 

سيتناول هذا الدرس ما يلي:

- ما أطر عمل وكلاء الذكاء الاصطناعي، وما الذي تتيح للمطورين تحقيقه؟
- كيف يمكن للفرق استخدامها لإنشاء نماذج أولية بسرعة، وتكرارها، وتحسين إمكانات وكلائها؟
- ما أوجه الاختلاف بين الأطر والأدوات التي أنشأتها Microsoft، مثل (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">خدمة Microsoft Foundry Agent Service</a> و <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">إطار عمل Microsoft Agent Framework</a>)?
- هل يمكنني دمج أدوات منظومة Azure الحالية مباشرةً، أم أحتاج إلى حلول مستقلة؟
- ما Microsoft Foundry Agent Service، وكيف تساعدني؟
- ما أنواع وكلاء Microsoft التي تلائم احتياجاتك، وكيف تؤثر بيئة تشغيل Microsoft Copilot (المعاينة) في بيئة التشغيل؟

## أهداف التعلم

يهدف هذا الدرس إلى مساعدتك على فهم ما يلي:

- دور أطر عمل وكلاء الذكاء الاصطناعي في تطوير الذكاء الاصطناعي.
- كيفية الاستفادة من أطر عمل وكلاء الذكاء الاصطناعي لبناء وكلاء أذكياء.
- الإمكانات الأساسية التي تتيحها أطر عمل وكلاء الذكاء الاصطناعي.
- الاختلافات بين Microsoft Agent Framework وMicrosoft Foundry Agent Service.
- كيفية اختيار أنواع وكلاء Microsoft استنادًا إلى الجهة المسؤولة عن التنسيق وبيئة التشغيل، والتمييز بين نوع الوكيل وبيئة تشغيل Microsoft Copilot (المعاينة).

## ما أطر عمل وكلاء الذكاء الاصطناعي، وما الذي تتيحه للمطورين؟

يمكن لأطر عمل الذكاء الاصطناعي التقليدية مساعدتك على دمج الذكاء الاصطناعي في تطبيقاتك وتحسينها بالطرق التالية:

- **التخصيص**: يمكن للذكاء الاصطناعي تحليل سلوك المستخدم وتفضيلاته لتقديم توصيات ومحتوى وتجارب مخصصة.
مثال: تستخدم خدمات البث مثل Netflix الذكاء الاصطناعي لاقتراح الأفلام والعروض استنادًا إلى سجل المشاهدة، مما يعزز تفاعل المستخدم ورضاه.
- **الأتمتة والكفاءة**: يمكن للذكاء الاصطناعي أتمتة المهام المتكررة وتبسيط سير العمل وتحسين الكفاءة التشغيلية.
مثال: تستخدم تطبيقات خدمة العملاء روبوتات دردشة مدعومة بالذكاء الاصطناعي للتعامل مع الاستفسارات الشائعة، مما يقلل أوقات الاستجابة ويتيح للموظفين التركيز على المشكلات الأكثر تعقيدًا.
- **تحسين تجربة المستخدم**: يمكن للذكاء الاصطناعي تحسين تجربة المستخدم عمومًا من خلال توفير ميزات ذكية، مثل التعرف على الصوت ومعالجة اللغة الطبيعية والنص التنبؤي.
مثال: يستخدم المساعدان الافتراضيان Siri وGoogle Assistant الذكاء الاصطناعي لفهم الأوامر الصوتية والاستجابة لها، مما يسهل على المستخدمين التفاعل مع أجهزتهم.

### يبدو كل ذلك رائعًا، أليس كذلك؟ فلماذا نحتاج إلى أطر عمل وكلاء الذكاء الاصطناعي؟

تقدم أطر عمل وكلاء الذكاء الاصطناعي ما هو أكثر من مجرد أطر عمل للذكاء الاصطناعي. فقد صُممت لتمكين إنشاء وكلاء أذكياء يتفاعلون مع المستخدمين والوكلاء الآخرين والبيئة لتحقيق أهداف محددة. ويمكن لهؤلاء الوكلاء إظهار سلوك مستقل واتخاذ القرارات والتكيف مع الظروف المتغيرة. لنلقِ نظرة على بعض الإمكانات الأساسية التي تتيحها أطر عمل وكلاء الذكاء الاصطناعي:

- **تعاون الوكلاء وتنسيقهم**: تمكّن من إنشاء عدة وكلاء ذكاء اصطناعي يمكنهم العمل معًا والتواصل والتنسيق لحل المهام المعقدة.
- **أتمتة المهام وإدارتها**: توفر آليات لأتمتة سير العمل متعدد الخطوات وتفويض المهام وإدارة المهام ديناميكيًا بين الوكلاء.
- **الفهم السياقي والتكيف**: تُكسب الوكلاء القدرة على فهم السياق والتكيف مع البيئات المتغيرة واتخاذ القرارات استنادًا إلى معلومات آنية.

باختصار، تتيح لك الوكلاء إنجاز المزيد والارتقاء بالأتمتة إلى مستوى أعلى، وإنشاء أنظمة أكثر ذكاءً تستطيع التكيف والتعلم من بيئتها.

## كيف يمكنك إنشاء نموذج أولي لإمكانات الوكيل بسرعة، وتكراره وتحسينه؟

هذا مجال سريع التطور، لكن ثمة عناصر مشتركة بين معظم أطر عمل وكلاء الذكاء الاصطناعي تساعدك على إنشاء النماذج الأولية وتكرارها بسرعة، وهي المكونات المعيارية وأدوات التعاون والتعلم الآني. لنتناولها بالتفصيل:

- **استخدام مكونات معيارية**: توفر حزم تطوير البرامج للذكاء الاصطناعي مكونات جاهزة، مثل موصلات الذكاء الاصطناعي والذاكرة، واستدعاء الدوال باستخدام اللغة الطبيعية أو المكونات الإضافية البرمجية، وقوالب المطالبات، وغير ذلك.
- **الاستفادة من أدوات التعاون**: صمّم وكلاء بأدوار ومهام محددة، بما يتيح لهم اختبار سير العمل التعاوني وتحسينه.
- **التعلم آنياً**: نفّذ حلقات تغذية راجعة يتعلم فيها الوكلاء من التفاعلات ويعدّلون سلوكهم ديناميكيًا.

### استخدام مكونات معيارية

توفر حزم تطوير البرامج، مثل Microsoft Agent Framework، مكونات جاهزة، مثل موصلات الذكاء الاصطناعي وتعريفات الأدوات وإدارة الوكلاء.

**كيف يمكن للفرق استخدامها**: يمكن للفرق تجميع هذه المكونات بسرعة لإنشاء نموذج أولي عملي من دون البدء من الصفر، مما يتيح التجربة والتكرار بسرعة.

**آلية العمل عمليًا**: يمكنك استخدام محلل جاهز لاستخراج المعلومات من مدخلات المستخدم، ووحدة ذاكرة لتخزين البيانات واسترجاعها، ومُنشئ مطالبات للتفاعل مع المستخدمين، وكل ذلك دون الحاجة إلى إنشاء هذه المكونات من الصفر.

**مثال على التعليمات البرمجية**. لنلقِ نظرة على مثال يوضح كيفية استخدام Microsoft Agent Framework مع `FoundryChatClient` لجعل النموذج يستجيب لمدخلات المستخدم باستخدام استدعاء الأدوات:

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

يوضح هذا المثال كيف يمكنك الاستفادة من محلل جاهز لاستخراج المعلومات الأساسية من مدخلات المستخدم، مثل نقطة الانطلاق والوجهة وتاريخ طلب حجز رحلة جوية. يتيح لك هذا النهج المعياري التركيز على المنطق العام.

### الاستفادة من أدوات التعاون

تسهّل أطر العمل، مثل Microsoft Agent Framework، إنشاء عدة وكلاء يمكنهم العمل معًا.

**كيف يمكن للفرق استخدامها**: يمكن للفرق تصميم وكلاء بأدوار ومهام محددة، مما يتيح لهم اختبار سير العمل التعاوني وتحسينه ورفع كفاءة النظام ككل.

**آلية العمل عمليًا**: يمكنك إنشاء فريق من الوكلاء، لكل منهم وظيفة متخصصة، مثل استرداد البيانات أو تحليلها أو اتخاذ القرارات. ويمكن لهؤلاء الوكلاء التواصل ومشاركة المعلومات لتحقيق هدف مشترك، مثل الإجابة عن استفسار مستخدم أو إتمام مهمة.

**مثال على التعليمات البرمجية (Microsoft Agent Framework)**:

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

يوضح لك المثال السابق كيفية إنشاء مهمة تتضمن عمل عدة وكلاء معًا لتحليل البيانات. يؤدي كل وكيل وظيفة محددة، وتُنفَّذ المهمة من خلال تنسيق عمل الوكلاء لتحقيق النتيجة المرجوة. ومن خلال إنشاء وكلاء مخصصين ذوي أدوار متخصصة، يمكنك تحسين كفاءة المهام وأدائها.

### التعلم آنياً

توفر الأطر المتقدمة إمكانات لفهم السياق والتكيف معه في الوقت الفعلي.

**كيف يمكن للفرق استخدامها**: يمكن للفرق تنفيذ حلقات تغذية راجعة يتعلم فيها الوكلاء من التفاعلات ويعدّلون سلوكهم ديناميكيًا، مما يؤدي إلى التحسين المستمر لقدراتهم وصقلها.

**آلية العمل عمليًا**: يمكن للوكلاء تحليل ملاحظات المستخدمين والبيانات البيئية ونتائج المهام لتحديث قاعدة معارفهم وتعديل خوارزميات اتخاذ القرار وتحسين الأداء بمرور الوقت. تتيح عملية التعلم التكرارية هذه للوكلاء التكيف مع الظروف المتغيرة وتفضيلات المستخدمين، مما يعزز فعالية النظام ككل.

## ما أوجه الاختلاف بين Microsoft Agent Framework وMicrosoft Foundry Agent Service؟

توجد طرق عديدة لمقارنة هذين النهجين، لكن لنلقِ نظرة على بعض الاختلافات الأساسية من حيث التصميم والإمكانات وحالات الاستخدام المستهدفة:

## Microsoft Agent Framework (MAF)

يوفر Microsoft Agent Framework حزم تطوير برامج لإنشاء الوكلاء وسير العمل متعدد الوكلاء. `FoundryChatClient` يربط تطبيقك بعملية نشر نموذج في مشروع Foundry؛ ولا ينشئ وكيلًا تديره Foundry ولا ينشره. تعمل التعليمات البرمجية والأدوات ضمن العملية المستدعية، وتوفر هوية Azure وصولًا من دون مفاتيح.

**حالات الاستخدام**: إنشاء وكلاء ذكاء اصطناعي جاهزين للإنتاج، مع استخدام الأدوات وسير العمل متعدد الخطوات وسيناريوهات تكامل المؤسسات.

إليك بعض المفاهيم الأساسية المهمة في Microsoft Agent Framework:

- **الوكلاء**. `FoundryChatClient` هو عميل النموذج. ويؤدي استدعاء `provider.as_agent()` إلى إنشاء وكيل من Agent Framework داخل تطبيقك، مُهيأً باسم وتعليمات وأدوات. ويمكن للوكيل:
  - **معالجة رسائل المستخدمين** وإنشاء استجابات باستخدام عملية نشر نموذج في مشروع Foundry.
  - **استدعاء الأدوات** تلقائيًا استنادًا إلى سياق المحادثة.
  - **متابعة محادثة** عندما يعيد تطبيقك استخدام سلسلة المحادثة نفسها.

  إليك مقتطفًا من التعليمات البرمجية يوضح كيفية إنشاء وكيل:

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

- **الأدوات**. يدعم إطار العمل تعريف الأدوات على هيئة دوال Python يمكن للوكيل استدعاؤها تلقائيًا. وتُسجَّل الأدوات عند إنشاء الوكيل:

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

- **تنسيق عمل عدة وكلاء**. يمكنك إنشاء عدة وكلاء ذوي تخصصات مختلفة وتنسيق عملهم:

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

- **تكامل هوية Azure**. يستخدم إطار العمل `AzureCliCredential` (أو `DefaultAzureCredential`) للمصادقة الآمنة دون مفاتيح، مما يلغي الحاجة إلى إدارة مفاتيح API مباشرةً.

## Microsoft Foundry Agent Service

إن Microsoft Foundry Agent Service (المعروفة سابقًا باسم Azure AI Agent Service،) هي منصة مُدارة لإنشاء الوكلاء ونشرهم وتوسيع نطاقهم. وهي تدعم وكلاء المطالبات ووكلاء المطالبات الصوتية والوكلاء المستضافين، مع النماذج والأدوات المدعومة من Microsoft Foundry.

توفر Foundry الهوية والتوسع وقابلية المراقبة. ويحدد اختيارك لنوع الوكيل ما إذا كانت Foundry ستدير التنسيق أم ستشغّل التعليمات البرمجية الخاصة بوكيلك.

يشغّل دفتر ملاحظات Python الرئيسي الوكيل في نواة التنفيذ الخاصة بك ويرسل الطلبات إلى Responses API للمشروع. لتشغيل الوكيل في Foundry بدلًا من ذلك، أنشئ وكيل مطالبات مُدارًا أو انشر تعليمات إطار العمل البرمجية كوكيل مستضاف.

### إنشاء وكيل مطالبات مُدار

بخلاف `provider.as_agent()`, `project.agents.create_version()` يحفظ تعريفًا ذا إصدارات في مشروعك. يستخدم هذا المثال التكوين الوارد في [إعداد الدورة التدريبية](../00-course-setup/README.md). ويطرح سؤالين على مساعد قائمة طعام ضمن المحادثة نفسها، ثم يحذف المحادثة والإصدار الذي أنشأه.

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

### إنشاء وكيل مطالبات باستخدام بيئة تشغيل Microsoft Copilot (المعاينة)

بيئة التشغيل هذه خيارية لوكيل مطالبات **جديد**, وليست نوعًا آخر من الوكلاء. شغّل [نموذج إنشاء بيئة التشغيل واستدعائها](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) من جذر المستودع بعد إكمال [إعداد الدورة التدريبية](../00-course-setup/README.md). يستخدم نقطة نهاية المشروع وعملية نشر النموذج في `.env`، وينشئ وكيل مطالبات باسم فريد، ويستدعيه عبر عميل Responses محدد النطاق للوكيل، ثم يحذف المحادثة والوكيل.

يطلب المثال من بيئة التشغيل إنشاء مسار رحلة خيالي وقراءته في مساحة عمل معزولة. وتكون أدوات مساحة العمل المضمنة مفعّلة افتراضيًا، لكن توفر النماذج والأدوات يعتمد على منطقة المشروع وسياسة الخدمة. يحتاج المشروع إلى دور **مستخدم Foundry**, ويجب أن يدعم النموذج الاستدلال واستدعاء الأدوات في منطقة تدعم بيئة التشغيل. قد تتغير ميزات المعاينة، ولا توصي Microsoft باستخدام معاينة بيئة تشغيل Foundry في الإنتاج. وتتطلب بيئة التشغيل محادثة صريحة ونقطة نهاية محددة النطاق للوكيل؛ فلا تستبدلها بنقطة نهاية Responses على مستوى المشروع أو `previous_response_id`.

### نشر وكيل مستضاف

يشغّل الوكيل المستضاف تعليمات إطار العمل البرمجية في Foundry. وعلى خلاف مثال وكيل المطالبات أعلاه، يتطلب هذا المسار تجميع تعليمات التطبيق البرمجية ونشرها، كما يحتاج إلى دور **مدير مشروع Foundry** ومشروع متوافق مع/نموذج، ومتطلبات مسبقة للوكلاء المستضافين، مثل Application Insights. اتبع [دليل البدء السريع للوكلاء المستضافين](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) و [نموذج Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) للاطلاع على سير عمل متكامل ومحدّث للإنشاء والنشر والاستدعاء والتنظيف.

يوضح [مضيف LangGraph Responses في الدرس 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) الحالي كيف يمكن لتعليمات إطار العمل البرمجية تقديم بروتوكول Responses محليًا؛ لكنه لا يشكل بحد ذاته عملية نشر في Foundry. راجع [الدرس 16](../16-deploying-scalable-agents/README.md) للتعرف على أنماط النشر الإنتاجي.

### المفاهيم الأساسية

- **إصدار الوكيل**: النموذج والتعليمات والأدوات المخزنة في Foundry. ويتيح الرجوع إلى الوكيل باسمه للخدمة استخدام هذا التعريف في كل دور من أدوار المحادثة.
- **المحادثة**: السجل الموجود على جانب الخدمة والمشترك بين الاستدعاءين. ويتيح إعادة استخدام معرّفها لمساعد القائمة معرفة المقصود بعبارة «إنه».
- **الاستجابة**: نتيجة دور واحد، وقد تتضمن نصًا واستدعاءات أدوات. اقرأ `output_text` للحصول على إجابة نصية.

راجع [دليل البدء السريع لوكلاء المطالبات في Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) للتعرف على دورة حياة الخدمة والأمثلة بلغات أخرى.

**حالات الاستخدام**: صُممت Microsoft Foundry Agent Service لتطبيقات المؤسسات التي تتطلب نشر وكلاء ذكاء اصطناعي آمنًا وقابلًا للتوسع ومرنًا.

## ما الفرق بين هذين النهجين؟
 
قد يبدو أن بينهما تداخلًا، لكن توجد بعض الاختلافات الأساسية من حيث التصميم والإمكانات وحالات الاستخدام المستهدفة:
 
- **Microsoft Agent Framework (MAF)**: هي حزمة تطوير برامج جاهزة للإنتاج لبناء وكلاء الذكاء الاصطناعي. وتوفر واجهة برمجة مبسطة لإنشاء وكلاء يدعمون استدعاء الأدوات وإدارة المحادثات والتكامل مع هوية Azure.
- **Microsoft Foundry Agent Service**: هي منصة وخدمة نشر للوكلاء ضمن Microsoft Foundry. وتوفر اتصالًا مدمجًا بخدمات مثل Azure OpenAI وAzure AI Search وBing Search وتنفيذ التعليمات البرمجية.
 
ما زلت غير متأكد مما ينبغي اختياره؟

### حالات الاستخدام
 
لنرَ إن كان بإمكاننا مساعدتك من خلال استعراض بعض حالات الاستخدام الشائعة:
 
> س: أبني تطبيقات وكلاء ذكاء اصطناعي للإنتاج وأريد البدء بسرعة
>

>ج: يُعد Microsoft Agent Framework خيارًا ممتازًا. فهو يوفر واجهة برمجة بسيطة بأسلوب Python عبر `FoundryChatClient` تتيح لك تعريف الوكلاء بالأدوات والتعليمات باستخدام بضعة أسطر فقط من التعليمات البرمجية.

>س: أحتاج إلى نشر بمستوى المؤسسات مع تكاملات Azure، مثل Search وتنفيذ التعليمات البرمجية
>
> ج: يُعد Microsoft Foundry Agent Service الخيار الأنسب. فهو خدمة منصة توفر إمكانات مدمجة لنماذج متعددة وAzure AI Search وBing Search وAzure Functions. ويُسهّل إنشاء وكلائك في Foundry Portal ونشرهم على نطاق واسع.
 
> س: ما زلت محتارًا، أعطني خيارًا واحدًا فقط
>
> ج: ابدأ باستخدام Microsoft Agent Framework لإنشاء وكلائك، ثم استخدم Microsoft Foundry Agent Service عندما تحتاج إلى نشرهم وتوسيع نطاقهم في بيئة الإنتاج. يتيح لك هذا النهج تكرار العمل بسرعة على منطق الوكيل، مع توفير مسار واضح لنشره على مستوى المؤسسة.
 
لنلخّص الاختلافات الرئيسية في جدول:

| إطار العمل | التركيز | المفاهيم الأساسية | حالات الاستخدام |
| --- | --- | --- | --- |
| Microsoft Agent Framework | حزمة SDK مبسطة للوكلاء مع استدعاء الأدوات | الوكلاء، والأدوات، وAzure Identity | إنشاء وكلاء الذكاء الاصطناعي، واستخدام الأدوات، وسير العمل متعدد الخطوات |
| Microsoft Foundry Agent Service | نماذج مرنة، وأمان للمؤسسات، وإنشاء التعليمات البرمجية، واستدعاء الأدوات | النمطية، والتعاون، وتنسيق العمليات | نشر آمن وقابل للتوسع ومرن لوكلاء الذكاء الاصطناعي |

## لمحة عن أنواع وكلاء Microsoft

تصنّف Microsoft الوكلاء بحسب المنصة، لذا قد تصف الكلمة نفسها خيارات مختلفة. ابدأ بسؤال واحد: **من المسؤول عن التنسيق وبيئة التشغيل — Microsoft أم أنت?** يعني التنسيق تحديد ما سيحدث لاحقًا: استدعاء نموذج، أو استخدام أداة، أو تفويض العمل. وبيئة التشغيل هي البيئة التي تنفّذ هذه الخطوات.

أبقِ هذا السؤال منفصلًا عن أنواع الوكلاء القائمة على السلوك في الدرس 01. فقد يستخدم مساعد سفر موجّه بالأهداف عدة منصات مختلفة من Microsoft. هنا، أنت تختار طريقة إنشاء الوكيل وتشغيله، لا تغيّر هدفه. قرّر أولًا مقدار تنفيذ الوكيل الذي تريد أن تتولى مسؤوليته، ثم قارن خيارات المنصة.

### Microsoft 365 Copilot

إذا كان المستخدمون يعملون في Microsoft 365 Copilot، فاختر بين توسيع المحرك الخاص بـ Copilot وربط وكيل بمحركه الخاص. يتيح كلا النهجين وضع الوكيل في المكان الذي يعمل فيه الأشخاص؛ والاختلاف المهم هو من يتحكم في نماذجه وتنسيقه.

| النوع | ماهيته | من يشغّله | أدوات الإنشاء |
| --- | --- | --- | --- |
| وكيل تعريفي | يضيف تعليماتك ومعرفتك وإجراءاتك إلى منسّق Copilot ونماذجه. ويرث متطلبات Microsoft 365 المتعلقة بالأمان والامتثال والذكاء الاصطناعي المسؤول. | تُشغّل Microsoft المحرك في Microsoft 365. ولا حاجة إلى استضافة إضافية للوكيل. | Agent Builder أو Copilot Studio؛ وتُعد Work IQ Dev Tools التوصية الحالية لسيناريوهات البرمجة الاحترافية المدعومة. |
| وكيل بمحرك مخصص | يتيح لك اختيار النماذج والتنسيق والمعرفة والمهارات لسيناريوهات معقدة أو مستقلة أو بين الوكلاء. | يعمل المحرك الذي تختاره خارج التنسيق المدمج في Copilot. وتتطلب الحلول المخصصة استضافة خارج Microsoft 365؛ أما Copilot Studio فيوفر خيارًا مُدارًا. | Copilot Studio، Microsoft 365 Agents SDK/Toolkit، Microsoft Agent Framework. |

لا تختر استنادًا إلى التطبيق الذي يظهر فيه الوكيل فقط. فظهور تجربة في Teams أو Outlook لا يعني تلقائيًا أنها وكيل تعريفي. إذا كنت تحتاج إلى نماذجك وتنسيقك الخاصين وراء هذه التجربة، ففكّر في وكيل بمحرك مخصص بدلًا من ذلك. ومع المحرك المخصص، تقع عليك أيضًا مسؤولية ضمان استيفاء الحل لمتطلبات الأمان والامتثال والذكاء الاصطناعي المسؤول.

### Microsoft Foundry Agent Service

في Azure، يوفّر Foundry Agent Service خيارًا مشابهًا بين التكوين والتعليمات البرمجية. اختر وكيلًا موجّهًا عندما تلبي التعليمات والنموذج والأدوات احتياجاتك. واختر وكيلًا مستضافًا عندما يحتاج تطبيقك إلى توفير إطار العمل والتنسيق.

| النوع | ماهيته | من يشغّله | اختره عندما |
| --- | --- | --- | --- |
| وكيل موجّه | تكوين ذو إصدارات للنموذج والتعليمات والأدوات، يُستدعى عبر Responses API. | يتولى Foundry التنسيق وبيئة التشغيل. | تريد أسرع مسار دون نشر تعليمات برمجية للتنسيق. |
| وكيل موجّه مع Microsoft Copilot harness (معاينة) | النوع نفسه من الوكلاء الموجّهين، مع بيئة تشغيل اختيارية مُدارة لـ harness. | يتولى Foundry تشغيل harness ومساحة العمل المعزولة الخاصة به. | تحتاج إلى تنفيذ مدعوم متعدد الخطوات للملفات أو الأدوات أو المهارات، وتقبل قيود المعاينة. |
| وكيل موجّه صوتي | وكيل صوتي فوري متصل عبر Voice Live. | يدير Foundry تنسيق الصوت. | تحتاج إلى تفاعلات صوتية دون استضافة تنسيق الصوت. |
| وكيل مستضاف | تعليماتك البرمجية وإطار العمل الذي تستخدمه، مثل Microsoft Agent Framework أو LangGraph، تعمل داخل حاوية. | أنت تملك منطق الوكيل؛ ويوفر Foundry نقطة النهاية والهوية والتوسّع وإمكانية المراقبة. | تحتاج إلى إطار العمل أو الحالة أو البرمجيات الوسيطة أو تنسيق الوكلاء المتعددين الخاص بك. وهذا هو مسار النشر لتعليمات Agent Framework البرمجية في الدورة. |

لا يتطلب استدعاء Foundry وجود وكيل محفوظ. استدعِ Responses API مباشرةً إذا كان تطبيقك يوفّر النموذج والتعليمات والأدوات في كل طلب. ميّز هذا الخيار عن الوكيل الموجّه المحفوظ: إذ يوجد تعريف الوكيل في تطبيقك بدلًا من مورد وكيل ذي إصدارات في Foundry.

> [!NOTE]
> سير العمل التعريفي في Foundry (معاينة) أُحيل إلى التقاعد في 1 ديسمبر 2026. استخدم التنسيق القائم على التعليمات البرمجية مع Microsoft Agent Framework بدلًا منه. ولا يؤثر هذا التقاعد في التنسيق القائم على التعليمات البرمجية في الوكلاء المستضافين. راجع [إرشادات ترحيل سير العمل](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — بيئة تشغيل وليست نوعًا جديدًا من الوكلاء

إن harness هو المحرك المحيط بالنموذج الذي يشغّل حلقة الوكيل. يحدّد **Microsoft Copilot harness (معاينة)** الخطوة التالية في وقت التشغيل، ويستدعي الأدوات، ويطبّق المهارات، ويتعامل مع الملفات في بيئة معزولة، ويفوّض المهام إلى وكلاء فرعيين. تشغّل Microsoft هذه الحلقة والبيئة المعزولة؛ وأنت توفّر المعرفة والمهارات والأدوات.

**في Foundry (المعاينة العامة)**, التي أُعلن عنها في 28 أكتوبر 2026، يُعد harness بيئة تشغيل اختيارية للوكلاء الموجّهين. يظل المورد وكيلًا موجّهًا، وتستمر في استدعائه عبر Responses API. ولا يؤدي اختيار بيئة التشغيل هذه إلى تحويل وكيلك إلى وكيل مستضاف.

يضيف أدوات مدمجة لنظام الملفات والصدفة وجلب الويب والوكلاء الفرعيين، إلى جانب أدوات MCP المدعومة والمهارات القابلة لإعادة الاستخدام والمجمّعة كمجلدات مع `SKILL.md`. تحصل كل محادثة على مساحة عمل منفصلة ومعزولة. اربط هذه الفكرة بـ [هندسة السياق في الدرس 12](../12-context-engineering/README.md): تمنح المهارات الوكيل إجراءات قابلة لإعادة الاستخدام وسياقًا داعمًا لإنجاز عمله.

**في Copilot Studio (معاينة)**, يُعد harness بديلًا عن harness القياسي. صِف الوكيل بلغة طبيعية بدلًا من تأليف مواضيع محادثة صريحة. وتحل المهارات محل أدوات المطالبات، وتحل الخطافات محل المواضيع، كما يكون مفسّر التعليمات البرمجية مدمجًا. الذاكرة (معاينة) تضيف سياقًا من التفاعلات السابقة؛ راجع [الدرس 13](../13-agent-memory/README.md) للاطلاع على مفاهيم الذاكرة الأساسية. قد يستهلك إنشاء هذه الوكلاء واختبارها وتقييمها واستخدامها أرصدة Copilot عبر الفوترة القائمة على الاستخدام.

تحقّق من قيود المعاينة قبل اختيارها. في Foundry، اختر harness عند إنشاء الوكيل فقط؛ فلا يمكنك تبديله لوكيل موجود، كما أن استخدام نموذجك الخاص غير مدعوم. وفي Copilot Studio، تختاره أيضًا عند الإنشاء، لكن الوثائق الحالية تدعم إنشاء وكيل يعمل بـ harness انطلاقًا من وكيل يستخدم harness القياسي؛ ولا يُدعم الرجوع. لا تفترض تطابق خيارات الترحيل في المنصتين. ولا توصي Microsoft باستخدام معاينة Foundry harness لأحمال العمل الإنتاجية.

### أيّهما ينبغي أن أختار؟

> س: يعيش وكيلي في Teams أو Outlook، وأريد من Microsoft تشغيل كل شيء.
>
> ج: اختر وكيلًا تعريفيًا يستخدم محرك Microsoft 365 Copilot.

> س: أريد أسرع وكيل خاضع للحوكمة في Azure.
>
> ج: ابدأ بوكيل موجّه من Foundry.

> س: يحتاج وكيلي الموجّه إلى تنفيذ متعدد الخطوات للملفات والأدوات والمهارات، ولا بأس لديّ باستخدام المعاينة.
>
> ج: فكّر في وكيل موجّه مع Microsoft Copilot harness (معاينة).

> س: أحتاج إلى إطار العمل أو الحالة أو البرمجيات الوسيطة أو تنسيق الوكلاء المتعددين الخاص بي.
>
> ج: اختر وكيلًا مستضافًا من Foundry.

> س: أحتاج إلى نماذجي وتنسيقي الخاصين، لكن المستخدمين يتعاملون مع الوكيل في Microsoft 365 Copilot.
>
> ج: اختر وكيلًا بمحرك مخصص.

قاعدة عامة: **هل تريد من Microsoft تشغيل العقل؟ اختر وكيلًا تعريفيًا أو موجّهًا. هل تحتاج إلى امتلاك العقل؟ اختر وكيلًا بمحرك مخصص أو وكيلًا مستضافًا.** المقصود بـ«العقل» هنا هو التنسيق، وليس اختيار النموذج فحسب.

### اختبر معلوماتك

**1. هل Microsoft Copilot harness نوع جديد من الوكلاء?**

<details>
<summary>الإجابة</summary>

لا. إنه خيار لبيئة التشغيل؛ ويظل وكيل Foundry الموجّه وكيلًا موجّهًا.
</details>

**2. أي نوع من وكلاء Foundry ينشر تعليمات Microsoft Agent Framework البرمجية?**

<details>
<summary>الإجابة</summary>

وكيل مستضاف.
</details>

**3. أي نوع من وكلاء Microsoft 365 يستخدم منسّق Copilot نفسه?**

<details>
<summary>الإجابة</summary>

وكيل تعريفي.
</details>

## هل يمكنني دمج أدوات منظومة Azure الحالية لديّ مباشرةً، أم أحتاج إلى حلول مستقلة؟

الإجابة هي نعم، يمكنك دمج أدوات منظومة Azure الحالية لديك مباشرةً، ولا سيما مع Microsoft Foundry Agent Service، إذ صُممت للعمل بسلاسة مع خدمات Azure الأخرى. يمكنك، على سبيل المثال، دمج Bing وAzure AI Search وAzure Functions. كما يتوفر تكامل عميق مع Microsoft Foundry.

يتكامل Microsoft Agent Framework أيضًا مع خدمات Azure عبر `FoundryChatClient` وهوية Azure، مما يتيح لك استدعاء خدمات Azure مباشرةً من أدوات وكيلك.

## نماذج التعليمات البرمجية

بالنسبة إلى دفتر ملاحظات Foundry، أكمل [إعداد الدورة التدريبية وفحوصات تسجيل الدخول](../00-course-setup/README.md#verify-your-setup). يستدعي دفتر ملاحظات Azure OpenAI المنفصل نموذجًا مباشرةً؛ ولا يتحقق التشغيل الناجح فيه من إمكانية الوصول إلى مشروع Foundry لديك.

- تمرين البوابة: [إنشاء وكيل في Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [إنشاء وكيل Foundry موجّه واستدعاؤه باستخدام Copilot harness (معاينة)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [نشر وكيل Agent Framework مستضاف](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## هل لديك مزيد من الأسئلة حول أُطر عمل وكلاء الذكاء الاصطناعي؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتواصل مع متعلمين آخرين، وحضور ساعات الاستشارة، والحصول على إجابات عن أسئلتك حول وكلاء الذكاء الاصطناعي.

## مراجع

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">نظرة عامة على Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">مقارنة الوكلاء التعريفيين ووكلاء المحرك المخصص في Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">نظرة عامة على Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">الوكلاء الموجّهون في Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">نشر وكيل مستضاف</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">نموذج وكيل مستضاف من Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">استخدام Microsoft Copilot harness مع الوكلاء الموجّهين (معاينة)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">إعلان Microsoft Copilot harness في Foundry (28 أكتوبر 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness في Copilot Studio (معاينة)</a>

## الدرس السابق

[مقدمة إلى وكلاء الذكاء الاصطناعي وحالات استخدامهم](../01-intro-to-ai-agents/README.md)

## الدرس التالي

[فهم أنماط التصميم الوكيلي](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->