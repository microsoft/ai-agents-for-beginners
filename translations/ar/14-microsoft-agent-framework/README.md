# استكشاف Microsoft Agent Framework

![Agent Framework](../../../translated_images/ar/lesson-14-thumbnail.90df0065b9d234ee.webp)

### مقدمة

سيتناول هذا الدرس ما يلي:

- التعرّف إلى Microsoft Agent Framework: الميزات والقيمة الرئيسية  
- استكشاف المفاهيم الرئيسية في Microsoft Agent Framework
- أنماط MAF المتقدمة: سير العمل والبرمجيات الوسيطة والذاكرة

## أهداف التعلّم

بعد إكمال هذا الدرس، ستتمكن من:

- إنشاء وكلاء ذكاء اصطناعي جاهزين للإنتاج باستخدام Microsoft Agent Framework
- تطبيق الميزات الأساسية في Microsoft Agent Framework على حالات الاستخدام الوكيلة لديك
- استخدام الأنماط المتقدمة، بما فيها سير العمل والبرمجيات الوسيطة وقابلية الملاحظة

## نماذج التعليمات البرمجية 

يمكن العثور على نماذج التعليمات البرمجية الخاصة بـ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) في هذا المستودع ضمن ملفات `xx-python-agent-framework` و `xx-dotnet-agent-framework` .

## التعرّف إلى Microsoft Agent Framework

![مقدمة إلى Agent Framework](../../../translated_images/ar/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) هو إطار العمل الموحّد من Microsoft لإنشاء وكلاء الذكاء الاصطناعي. ويوفر مرونة تتيح تلبية مجموعة واسعة من حالات الاستخدام الوكيلة في بيئات الإنتاج والأبحاث، بما في ذلك:

- **تنسيق الوكلاء بالتتابع** في السيناريوهات التي تتطلب سير عمل خطوة بخطوة.
- **التنسيق المتزامن** في السيناريوهات التي يتعين فيها على الوكلاء إنجاز المهام في الوقت نفسه.
- **تنسيق المحادثة الجماعية** في السيناريوهات التي يمكن فيها للوكلاء التعاون معًا في مهمة واحدة.
- **تنسيق تسليم المهام** في السيناريوهات التي يسلّم فيها الوكلاء المهمة بعضهم إلى بعض عند إكمال المهام الفرعية.
- **التنسيق المغناطيسي** في السيناريوهات التي ينشئ فيها وكيل مدير قائمة مهام ويعدّلها، ويتولى تنسيق الوكلاء الفرعيين لإنجاز المهمة.

لدعم تشغيل وكلاء الذكاء الاصطناعي في بيئة الإنتاج، يتضمن MAF أيضًا ميزات من أجل:

- **قابلية الملاحظة** من خلال استخدام OpenTelemetry، حيث تُتتبّع كل إجراءات وكيل الذكاء الاصطناعي، بما فيها استدعاء الأدوات وخطوات التنسيق وتدفقات الاستدلال ومراقبة الأداء عبر لوحات معلومات Microsoft Foundry.
- **الأمان** من خلال استضافة الوكلاء مباشرةً على Microsoft Foundry، الذي يتضمن عناصر تحكم أمنية مثل الوصول المستند إلى الأدوار، والتعامل مع البيانات الخاصة، والحماية المضمّنة للمحتوى.
- **الاستمرارية** إذ يمكن إيقاف سلاسل الوكلاء وسير العمل مؤقتًا، ثم استئنافها والتعافي من الأخطاء، ما يتيح تنفيذ عمليات أطول.
- **التحكم** إذ يُدعم سير العمل الذي يشمل تدخل الإنسان، حيث تُعلَّم المهام التي تتطلب موافقة بشرية.

يركّز Microsoft Agent Framework أيضًا على قابلية التشغيل البيني من خلال:

- **عدم الارتباط بسحابة معينة** - يمكن تشغيل الوكلاء في الحاويات وفي الموقع، وعبر سحابات متعددة ومختلفة.
- **عدم الارتباط بمزوّد معين** - يمكن إنشاء الوكلاء باستخدام حزمة SDK التي تفضلها، بما فيها Azure OpenAI وOpenAI
- **دمج المعايير المفتوحة** - يمكن للوكلاء استخدام بروتوكولات مثل Agent-to-Agent(A2A) وModel Context Protocol (MCP) لاكتشاف الوكلاء والأدوات الأخرى واستخدامها.
- **المكونات الإضافية والموصلات** - يمكن إنشاء اتصالات بمصادر البيانات وخدمات الذاكرة مثل Microsoft Fabric وSharePoint وPinecone وQdrant.

لنتعرّف إلى كيفية تطبيق هذه الميزات على بعض المفاهيم الأساسية في Microsoft Agent Framework.

شغّل تعليمات Microsoft Agent Framework البرمجية محليًا، أو انشرها في Microsoft Foundry بوصفها وكيلاً مستضافًا، أو صِلها بوكيل المطالبات في Foundry. عند استخدام وكيل المطالبات، يتولى Foundry تنسيق ذلك الوكيل؛ أما عند نشر وكيل مستضاف، فتتولى تعليماتك البرمجية التنسيق بينما يدير Foundry الاستضافة. راجع [نظرة سريعة على أنواع وكلاء Microsoft في الدرس 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) للفصل بين اختيارك لإطار العمل وخيارات بيئة التشغيل والاستضافة.

## المفاهيم الرئيسية في Microsoft Agent Framework

### الوكلاء

![Agent Framework](../../../translated_images/ar/agent-components.410a06daf87b4fef.webp)

**إنشاء الوكلاء**

يتم إنشاء الوكيل عبر تحديد خدمة الاستدلال (موفّر نموذج اللغة الكبيرة)، و
مجموعة من التعليمات التي ينبغي لوكيل الذكاء الاصطناعي اتباعها، وأداة معيّنة `name`.
ثبّت تبعيات الدورة التدريبية واضبط مشروع Microsoft Foundry
باستخدام [دليل إعداد الدورة التدريبية](../00-course-setup/README.md) قبل تشغيل
هذه الأمثلة.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

للاطلاع على نقطة نهاية مستقلة لـ Azure OpenAI، راجع [نموذج Azure OpenAI في الدرس 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

يتضمن Agent Framework أيضًا عميلين من OpenAI. والاختلاف بينهما هو واجهة
البرمجة التي يستدعيها كل منهما:

• **`OpenAIChatClient`**: يستخدم Responses API، وهي الواجهة الأحدث التي تستخدمها هذه الدورة التدريبية للوكلاء والأدوات.

• **`OpenAIChatCompletionClient`**: يستخدم Chat Completions API، وهي الواجهة الأقدم التي تعتمد أسلوب «أرسل الرسائل وتلقَّ رسالة»، ولا تزال تستخدمها تطبيقات كثيرة قائمة.

في هذه الدورة التدريبية، يتصل كلا العميلين بنشر نموذج في Microsoft Foundry. مرّر إليهما
و `azure_endpoint` و `credential`، باستخدام قيم `AZURE_OPENAI_ENDPOINT` و
`AZURE_OPENAI_DEPLOYMENT` الواردة في [دليل إعداد الدورة التدريبية](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

إذا لم تكن متأكدًا من الخيار المناسب، فاختر `OpenAIChatClient`. إن قيمة `model` هي
اسم نشر Foundry، لذا فهي تتبع
[جدول إيقاف نماذج Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
بدلًا من جدول OpenAI.

لنقطة نهاية Chat Completions متوافقة مع OpenAI، حدّد عنوان URL الأساسي والنموذج.
يتطلب مثال [MiniMax](https://platform.minimaxi.com/) هذا أيضًا `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

للوكلاء البعيدين الذين يستخدمون بروتوكول A2A، راجع [نموذج A2A في الدرس 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**تشغيل الوكلاء**

استخدم `agent.run()` للحصول على استجابة كاملة. ولتلقي التحديثات فور وصولها،
كرّر على `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

يمكن أيضًا ضبط خيارات كل تشغيل للوكيل لتخصيص معلمات مثل `max_tokens` الذي يستخدمه الوكيل، و `tools` الأدوات التي يمكن للوكيل استدعاؤها، وحتى `model` نفسه المستخدم للوكيل.

يفيد ذلك عندما تكون هناك حاجة إلى نماذج أو أدوات محددة لإنجاز مهمة المستخدم.

**الأدوات**

يمكن تعريف الأدوات عند تعريف الوكيل:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

وكذلك عند تشغيل الوكيل:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**جلسات الوكلاء**

استخدم `agent.create_session()` ومرّر الجلسة نفسها إلى كل تشغيل للاحتفاظ
بحالة المحادثة بين الأدوار. أما التشغيل من دون جلسة فلا يشارك السياق
مع تشغيل لاحق.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

يمكنك بعد ذلك إجراء تسلسل للجلسة لتخزينها واستخدامها لاحقًا:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**البرمجيات الوسيطة للوكلاء**

يتفاعل الوكلاء مع الأدوات ونماذج اللغة الكبيرة لإنجاز مهام المستخدم. وفي بعض السيناريوهات، نريد تنفيذ إجراءات بين هذه التفاعلات أو تتبّعها. تتيح لنا البرمجيات الوسيطة للوكلاء القيام بذلك من خلال:

*البرمجيات الوسيطة للوظائف*

تتيح لنا هذه البرمجية الوسيطة تنفيذ إجراء بين الوكيل ووظيفة/الأداة التي سيستدعيها. ومن الأمثلة على استخدامها تسجيل استدعاء الوظيفة.

في التعليمة البرمجية أدناه، `next` يحدّد ما إذا كان ينبغي استدعاء البرمجية الوسيطة التالية أم الوظيفة الفعلية.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*البرمجيات الوسيطة للمحادثة*

تتيح لنا هذه البرمجية الوسيطة تنفيذ إجراء أو تسجيله بين الوكيل والطلبات المرسلة إلى نموذج اللغة الكبيرة.

يتضمن ذلك معلومات مهمة مثل `messages` التي تُرسل إلى خدمة الذكاء الاصطناعي.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**ذاكرة الوكيل**

في [درس ذاكرة الوكيل](../13-agent-memory/README.md)تعرّفت إلى أهمية الذاكرة:
فهي تتيح للوكيل تذكّر ما أخبرته به، حتى لا تضطر إلى تكرار كلامك.
يوفر Microsoft Agent Framework ثلاث لبنات أساسية للذاكرة، وتعتمد كل منها
على ما يسبقها. لا تحتاج إلى استخدام اللبنات الثلاث كلها دفعة واحدة. ابدأ بالجلسات، ثم
أضف اللبنات الأخرى عندما يحتاج إليها وكيلك.

*الذاكرة قصيرة الأمد باستخدام الجلسات*

تحتفظ **الجلسة** بسجل محادثة واحدة. ويمكنك اعتبارها دفتر ملاحظات يحتفظ به الوكيل
أثناء حديثك معه. وقد تعرّفت إلى الجلسات في قسم جلسات الوكلاء أعلاه:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

لا حاجة إلى إعداد أي شيء إضافي. يحتفظ Agent Framework بالرسائل في الجلسة
بالنيابة عنك، باستخدام **موفّر السجل** (وهو مكوّن يحمّل الرسائل ويحفظها،)
ويُسمى `InMemoryHistoryProvider`. ولا يدوم دفتر الملاحظات هذا إلا ما دام برنامجك قيد التشغيل.

*حفظ محادثة لاستخدامها لاحقًا*

لمتابعة محادثة بعد إعادة تشغيل تطبيقك، احفظ الجلسة ثم حمّلها من جديد.
`to_dict()` يحوّل الجلسة، بما فيها سجلها، إلى بيانات عادية يمكنك تخزينها بصيغة JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

يمكن للوكيل الإجابة بـ«لشبونة» لأن الجلسة المستعادة لا تزال تحتفظ
بالرسائل السابقة. وعادةً ما يحفظ التطبيق الفعلي جلسةً لكل مستخدم في قاعدة بيانات بدلًا
من ملف محلي.

*الذاكرة طويلة الأمد باستخدام موفّرات السياق*

قد يحتاج الوكيل أحيانًا إلى تذكّر معلومة عبر *محادثات* مختلفة، مثل
المقعد المفضل لدى المسافر. ويتولى **موفّر السياق** ذلك. وهو فئة صغيرة تضم
خطّافين يستدعيهما Agent Framework في كل تشغيل:

• **`before_run`**: يُشغَّل قبل استدعاء النموذج. استخدمه لإضافة ما ينبغي للوكيل تذكّره، مثل «يفضّل هذا المسافر مقعدًا بجوار النافذة».

• **`after_run`**: يُشغَّل بعد ردّ النموذج. استخدمه لاكتشاف المعلومات الجديدة الجديرة بالحفظ.

إليك موفّرًا بسيطًا يتذكر نوعًا واحدًا من التفضيلات:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

لاستخدامه، مرّر الموفّر إلى `as_agent()` مع `client` نفسه الذي أنشأته في
بداية هذا الدرس:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

تبدأ الجولة الثانية بجلسة جديدة، لذا لا يمكنها الاطلاع على المحادثة الأولى. لكن
الوكيل لا يزال يقترح مقعدًا بجوار النافذة، لأن `before_run` أضاف التفضيل المحفوظ
إلى تعليماته. وتواصل الجلسات عملها كالمعتاد أيضًا: يضيف Agent Framework
موفّر السجل المضمّن تلقائيًا ما لم توفّر موفّرك الخاص.

يحتفظ هذا المثال بالتفضيلات في الذاكرة لجميع المستخدمين، وهذا مناسب لأغراض التعلّم.
أما في التطبيق الفعلي، فستحفظها لكل مستخدم في قاعدة بيانات. وتتكامل خدمات الذاكرة الجاهزة
بالطريقة نفسها. فعلى سبيل المثال، توفر الحزمة الاختيارية `agent-framework-mem0` حزمة (إصدارًا تجريبيًا أوليًا
وقت كتابة هذا النص) يوفر `Mem0ContextProvider`، والذي يخزّن الذكريات في
[Mem0](../13-agent-memory/README.md#mem0).

**قابلية ملاحظة الوكيل**

تُعد قابلية الملاحظة مهمة لبناء أنظمة وكيلة موثوقة وسهلة الصيانة. ويتكامل MAF مع OpenTelemetry لتوفير التتبّع ومقاييس القياس من أجل تحسين قابلية الملاحظة.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### سير العمل

يوفر MAF مسارات عمل محددة مسبقًا لإنجاز مهمة، وتتضمن وكلاء ذكاء اصطناعي بوصفهم مكونات ضمن خطواتها.

يتألف سير العمل من مكونات مختلفة تتيح تحكمًا أفضل في تدفق التنفيذ. كما يتيح سير العمل **تنسيق وكلاء متعددين** و **إنشاء نقاط التحقق** لحفظ حالات سير العمل.

المكونات الأساسية لسير العمل هي:

**المنفّذات**

تتلقى المنفّذات رسائل الإدخال، وتنفذ المهام الموكلة إليها، ثم تنتج رسالة إخراج. وهذا يدفع سير العمل إلى الأمام نحو إكمال المهمة الأكبر. ويمكن أن تكون المنفّذات وكلاء ذكاء اصطناعي أو منطقًا مخصصًا.

**الحواف**

تُستخدم الحواف لتحديد تدفق الرسائل في سير العمل. وقد تكون:

*الحواف المباشرة* - اتصالات بسيطة واحد إلى واحد بين المنفّذات:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*الحواف الشرطية* - تُفعّل عند تحقق شرط معين. فعلى سبيل المثال، عندما لا تتوفر غرف في الفنادق، يمكن لمنفّذ اقتراح خيارات أخرى.

*حواف التبديل حسب الحالة* - توجّه الرسائل إلى منفّذات مختلفة بناءً على شروط محددة. فعلى سبيل المثال، إذا كان لدى عميل السفر صلاحية أولوية، فستُعالج مهامه عبر سير عمل آخر.

*حواف التوزيع* - ترسل رسالة واحدة إلى أهداف متعددة.

*حواف التجميع* - تجمع رسائل متعددة من منفّذات مختلفة وترسلها إلى هدف واحد.

**الأحداث**

تحقّق من `event.type` كل `WorkflowEvent` لمعرفة ما حدث:

- `started` - يبدأ تنفيذ سير العمل
- `output` - ينتج سير العمل مخرجات في `event.data`
- `failed` - ينتهي سير العمل بخطأ
- `executor_invoked` - يبدأ منفّذ المعالجة
- `executor_completed` - ينتهي منفّذ من المعالجة
- `request_info` - يطلب منفّذ إدخالًا. استخدم `event.request_id` لإرسال الإجابة.

## أنماط MAF المتقدمة

تغطي الأقسام أعلاه المفاهيم الرئيسية في Microsoft Agent Framework. وعند إنشاء وكلاء أكثر تعقيدًا، إليك بعض الأنماط المتقدمة التي ينبغي مراعاتها:

- **تركيب البرمجيات الوسيطة**: اربط عدة معالجات للبرمجيات الوسيطة (مثل التسجيل والمصادقة وتحديد معدّل الطلبات) باستخدام البرمجيات الوسيطة للوظائف والمحادثة للتحكم الدقيق في سلوك الوكيل.
- **إنشاء نقاط تحقق لسير العمل**: استخدم أحداث سير العمل والتسلسل لحفظ عمليات الوكلاء طويلة الأمد واستئنافها.
- **الاختيار الديناميكي للأدوات**: اجمع بين الاسترجاع المعزّز بالتوليد (RAG) على أوصاف الأدوات وتسجيل الأدوات في MAF لعرض الأدوات ذات الصلة فقط لكل استعلام.
- **تسليم المهام بين الوكلاء**: استخدم حواف سير العمل والتوجيه الشرطي لتنسيق تسليم المهام بين الوكلاء المتخصصين.

## استضافة وكلاء LangChain / وLangGraph على Microsoft Foundry

إن Microsoft Agent Framework **قابل للتشغيل التفاعلي مع الأطر** — فأنت لست مقيدًا بالوكلاء المكتوبين باستخدام MAF. إذا كان لديك وكيل مبني بالفعل باستخدام **LangChain** أو **LangGraph**، فيمكنك تشغيله بوصفه **وكيلًا مستضافًا في Microsoft Foundry**، بحيث يدير Foundry بيئة التشغيل والجلسات والتوسّع والهوية ونقاط نهاية البروتوكول نيابةً عنك، بينما يظل منطق وكيلك في LangGraph.

يتم ذلك باستخدام الحزمة `langchain_azure_ai.agents.hosting`، التي تعرض مخطط LangGraph مُجمّعًا عبر البروتوكولات نفسها التي تستخدمها الوكلاء المستضافة في Foundry.

**1. ثبّت إضافة الاستضافة:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

تثبّت الإضافة `hosting` مكتبات بروتوكول Foundry: `azure-ai-agentserver-responses` (نقطة نهاية `/responses` المتوافقة مع OpenAI) و`azure-ai-agentserver-invocations` (نقطة نهاية `/invocations` العامة).

**2. اختر بروتوكول الاستضافة:**

| البروتوكول | فئة الاستضافة | نقطة النهاية | يُستخدم عندما |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | تريد دردشة متوافقة مع OpenAI، وبثًا، وسجلًا للردود، وربطًا للمحادثات — وهو الخيار الافتراضي الموصى به للوكلاء الحوارية. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | تحتاج إلى بنية JSON مخصصة، أو نقطة نهاية بأسلوب خطاف الويب، أو معالجة غير حوارية. |

نظرًا إلى أن **واجهة Responses API هي الواجهة الأساسية للتطوير بأسلوب الوكلاء في Foundry**، فابدأ باستخدام `ResponsesHostServer` مع معظم الوكلاء.

**3. أعدّ متغيرات البيئة** (‏`az login` أولًا لكي يتمكن `DefaultAzureCredential` من المصادقة):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

عندما يعمل الوكيل لاحقًا بوصفه وكيلًا مستضافًا في Foundry، تحقن المنصة `FOUNDRY_PROJECT_ENDPOINT` تلقائيًا.

**4. أتح إتاحة وكيل LangGraph عبر بروتوكول Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

شغّله محليًا باستخدام `python main.py`، ثم أرسل طلب Responses إلى `http://localhost:8088/responses`.

**السلوكيات الأساسية:**

- **المحادثات**: تواصل العملاء محادثةً بتمرير `previous_response_id` أو معرّف `conversation`. إذا جُمّع مخططك باستخدام نقطة حفظ تحقق LangGraph، فإن Foundry يربط حالة المحادثة بنقطة التحقق (استخدم نقطة حفظ تحقق دائمة في بيئة الإنتاج؛ ويُعد `MemorySaver` مناسبًا للاختبار المحلي).
- **وجود الإنسان في الحلقة**: إذا كان مخططك يستخدم `interrupt()` من LangGraph، فإن `ResponsesHostServer` يعرض المقاطعة المعلّقة على هيئة عنصر `function_call` / `mcp_approval_request` من Responses، ويستأنف العملاء العمل باستخدام `function_call_output` / `mcp_approval_response` مطابق.
- **النشر إلى Foundry**: هذا المثال المحلي باستخدام `ResponsesHostServer` ليس، بمفرده، قالبًا لنشر Foundry. لإجراء نشر فعلي، اتبع [دليل البدء السريع الحالي للوكلاء المستضافة](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)، واختر مسار LangChain/LangGraph، واستخدم [نموذج الوكيل المستضاف في Foundry المُصان](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). يتطلب النشر دور **مدير مشروع Foundry** ومتطلبات مسبقة إضافية للمشروع؛ راجع القالب قبل توفير الموارد.

توجد نسخة محلية قابلة للتشغيل من هذا المثال في [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). للاطلاع على الشرح الكامل لاستضافة LangGraph، بما في ذلك بروتوكول Invocations ومخططات الطلبات المخصصة واستكشاف الأخطاء وإصلاحها، راجع [استضافة وكلاء LangGraph بوصفهم وكلاء مستضافة في Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## نماذج التعليمات البرمجية 

يمكن العثور على نماذج التعليمات البرمجية الخاصة بـ Microsoft Agent Framework في هذا المستودع ضمن الملفات `xx-python-agent-framework` و`xx-dotnet-agent-framework`.

## هل لديك المزيد من الأسئلة حول Microsoft Agent Framework؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتعرّف على متعلمين آخرين، وحضور ساعات الاستقبال، والحصول على إجابات لأسئلتك حول وكلاء الذكاء الاصطناعي.
## الدرس السابق

[الذاكرة لوكلاء الذكاء الاصطناعي](../13-agent-memory/README.md)

## الدرس التالي

[إنشاء وكلاء استخدام الكمبيوتر (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->