# استكشاف Microsoft Agent Framework

![إطار عمل الوكلاء](../../../translated_images/ar/lesson-14-thumbnail.90df0065b9d234ee.webp)

### المقدمة

سيتناول هذا الدرس:

- فهم Microsoft Agent Framework: الميزات والقيمة الأساسية  
- استكشاف المفاهيم الأساسية لـ Microsoft Agent Framework
- أنماط MAF المتقدمة: سير العمل والبرامج الوسيطة والذاكرة

## أهداف التعلم

بعد إكمال هذا الدرس، ستعرف كيفية:

- إنشاء وكلاء ذكاء اصطناعي جاهزين للإنتاج باستخدام Microsoft Agent Framework
- تطبيق الميزات الأساسية لـ Microsoft Agent Framework على حالات استخدام الوكلاء لديك
- استخدام الأنماط المتقدمة، بما فيها سير العمل والبرامج الوسيطة وقابلية الملاحظة

## نماذج التعليمات البرمجية 

يمكن العثور على نماذج التعليمات البرمجية لـ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) في هذا المستودع ضمن الملفين `xx-python-agent-framework` و`xx-dotnet-agent-framework`.

## فهم Microsoft Agent Framework

![مقدمة إلى إطار العمل](../../../translated_images/ar/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) هو إطار عمل Microsoft الموحد لإنشاء وكلاء الذكاء الاصطناعي. ويوفر المرونة اللازمة للتعامل مع مجموعة متنوعة من حالات استخدام الوكلاء في بيئات الإنتاج والبحث، بما في ذلك:

- **تنسيق الوكلاء بالتتابع** في الحالات التي تتطلب سير عمل خطوة بخطوة.
- **التنسيق المتزامن** في الحالات التي يتعين فيها على الوكلاء إكمال المهام في الوقت نفسه.
- **تنسيق الدردشة الجماعية** في الحالات التي يمكن للوكلاء فيها التعاون معًا على مهمة واحدة.
- **تنسيق تسليم المهام** في الحالات التي يسلّم فيها الوكلاء المهمة بعضهم إلى بعض عند إكمال المهام الفرعية.
- **التنسيق المغناطيسي** في الحالات التي ينشئ فيها وكيل مدير قائمة مهام ويعدّلها، ويتولى تنسيق الوكلاء الفرعيين لإكمال المهمة.

لتقديم وكلاء الذكاء الاصطناعي في بيئة الإنتاج، يتضمن MAF أيضًا ميزات من أجل:

- **قابلية الملاحظة** باستخدام OpenTelemetry، حيث تتم مراقبة كل إجراء ينفّذه وكيل الذكاء الاصطناعي، بما في ذلك استدعاء الأدوات وخطوات التنسيق وتدفقات الاستدلال ومراقبة الأداء عبر لوحات معلومات Microsoft Foundry.
- **الأمان** من خلال استضافة الوكلاء بشكل أصيل على Microsoft Foundry، التي تتضمن عناصر تحكم أمنية مثل الوصول المستند إلى الأدوار والتعامل مع البيانات الخاصة وسلامة المحتوى المضمنة.
- **الاستمرارية** إذ يمكن إيقاف سلاسل الوكلاء وسير العمل مؤقتًا واستئنافها واستعادتها من الأخطاء، ما يتيح تشغيل العمليات لفترات أطول.
- **التحكم** إذ يتم دعم سير العمل الذي يتضمن تدخل الإنسان، حيث تُحدد المهام التي تتطلب موافقة بشرية.

يركز Microsoft Agent Framework أيضًا على قابلية التشغيل البيني من خلال:

- **الاستقلال عن السحابة** - يمكن تشغيل الوكلاء في الحاويات وفي البيئات المحلية وعبر سُحب مختلفة متعددة.
- **الاستقلال عن موفّر الخدمة** - يمكن إنشاء الوكلاء باستخدام مجموعة تطوير البرامج التي تفضلها، بما في ذلك Azure OpenAI وOpenAI.
- **التكامل مع المعايير المفتوحة** - يمكن للوكلاء استخدام بروتوكولات مثل Agent-to-Agent(A2A) وModel Context Protocol (MCP) لاكتشاف الوكلاء والأدوات الأخرى واستخدامها.
- **المكونات الإضافية والموصلات** - يمكن إنشاء اتصالات بمصادر البيانات وخدمات الذاكرة مثل Microsoft Fabric وSharePoint وPinecone وQdrant.

لنلقِ نظرة على كيفية تطبيق هذه الميزات على بعض المفاهيم الأساسية لـ Microsoft Agent Framework.

شغّل التعليمات البرمجية لـ Microsoft Agent Framework محليًا، أو انشرها على Microsoft Foundry بوصفها وكيلاً مستضافًا، أو صِلها بوكيل مطالبات في Foundry. يعني استخدام وكيل المطالبات أن Foundry يتولى تنسيق ذلك الوكيل؛ أما نشر وكيل مستضاف فيعني أن تعليماتك البرمجية تتولى التنسيق بينما يدير Foundry الاستضافة. راجع [أنواع وكلاء Microsoft بإيجاز في الدرس 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) للتمييز بين اختيار إطار العمل وخيارات بيئة التشغيل والاستضافة.

## المفاهيم الأساسية لـ Microsoft Agent Framework

### الوكلاء

![إطار عمل الوكلاء](../../../translated_images/ar/agent-components.410a06daf87b4fef.webp)

**إنشاء الوكلاء**

يتم إنشاء الوكيل بتحديد خدمة الاستدلال (موفّر نموذج اللغة الكبير)، ومجموعة من
التعليمات التي يجب أن يتبعها وكيل الذكاء الاصطناعي، و`name` معيّن.
ثبّت تبعيات الدورة وأعِد تكوين مشروع Microsoft Foundry
باستخدام [دليل إعداد الدورة](../00-course-setup/README.md) قبل تشغيل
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

للاطلاع على نقطة نهاية مستقلة لـ Azure OpenAI، راجع [نموذج Azure OpenAI للدرس 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
إذا كنت تستخدم OpenAI أيضًا، فعيّن `OPENAI_API_KEY` في بيئتك. يستخدم `OpenAIChatClient`
واجهة Responses API، بينما يستخدم `OpenAIChatCompletionClient` واجهة Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

بالنسبة إلى نقطة نهاية Chat Completions المتوافقة مع OpenAI، حدّد عنوان URL الأساسي والنموذج.
يتطلب مثال [MiniMax](https://platform.minimaxi.com/) هذا أيضًا `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

للاطلاع على الوكلاء البعيدين الذين يستخدمون بروتوكول A2A، راجع [نموذج A2A للدرس 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**تشغيل الوكلاء**

استخدم `agent.run()` للحصول على استجابة كاملة. لاستلام التحديثات فور ورودها،
كرّر العملية على `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

يمكن أن تتضمن كل عملية تشغيل للوكيل أيضًا خيارات لتخصيص معلمات مثل `max_tokens` التي يستخدمها الوكيل، و`tools` التي يستطيع الوكيل استدعاءها، وحتى `model` نفسه الذي يستخدمه الوكيل.

يفيد هذا في الحالات التي تتطلب نماذج أو أدوات محددة لإكمال مهمة المستخدم.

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

استخدم `agent.create_session()` ومرّر الجلسة نفسها إلى كل عملية تشغيل للاحتفاظ
بحالة المحادثة بين الأدوار. لا تشارك عملية التشغيل التي لا تستخدم جلسة أي سياق
مع عملية تشغيل لاحقة.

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

**البرامج الوسيطة للوكلاء**

يتفاعل الوكلاء مع الأدوات ونماذج اللغة الكبيرة لإكمال مهام المستخدم. في بعض الحالات، نريد تنفيذ إجراءات أو تتبعها أثناء هذه التفاعلات. تتيح لنا البرامج الوسيطة للوكلاء فعل ذلك من خلال:

*البرامج الوسيطة للوظائف*

تتيح لنا هذه البرامج الوسيطة تنفيذ إجراء بين الوكيل والوظيفة/الأداة التي سيستدعيها. ومن أمثلة استخدامها تسجيل استدعاء الوظيفة.

في التعليمات البرمجية أدناه، تحدد `next` ما إذا كان ينبغي استدعاء البرنامج الوسيط التالي أم الوظيفة الفعلية.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*البرامج الوسيطة للدردشة*

تتيح لنا هذه البرامج الوسيطة تنفيذ إجراء أو تسجيله بين الوكيل والطلبات المتبادلة مع نموذج اللغة الكبير.

وتتضمن معلومات مهمة مثل `messages` التي تُرسل إلى خدمة الذكاء الاصطناعي.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**ذاكرة الوكيل**

كما تناولنا في درس `Agentic Memory`، تُعد الذاكرة عنصرًا مهمًا لتمكين الوكيل من العمل عبر سياقات مختلفة. يوفّر MAF عدة أنواع مختلفة من الذاكرة:

*التخزين في الذاكرة*

هذه هي الذاكرة المخزنة في الجلسات أثناء تشغيل التطبيق.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*الرسائل الدائمة*

تُستخدم هذه الذاكرة عند تخزين سجل المحادثة عبر جلسات مختلفة. ويتم تعريفها باستخدام `chat_message_store_factory`:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*الذاكرة الديناميكية*

تُضاف هذه الذاكرة إلى السياق قبل تشغيل الوكلاء. ويمكن تخزين هذه الذكريات في خدمات خارجية مثل mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**قابلية ملاحظة الوكلاء**

تُعد قابلية الملاحظة مهمة لإنشاء أنظمة وكلاء موثوقة وسهلة الصيانة. يتكامل MAF مع OpenTelemetry لتوفير التتبّع والقياسات اللازمة لتحسين قابلية الملاحظة.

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

يوفّر MAF سير عمل يتضمن خطوات محددة مسبقًا لإكمال مهمة، ويشمل وكلاء الذكاء الاصطناعي بوصفهم مكونات ضمن تلك الخطوات.

يتألف سير العمل من مكونات مختلفة تتيح تحكمًا أفضل في تدفق التنفيذ. كما يتيح سير العمل **تنسيق الوكلاء المتعددين** و**إنشاء نقاط التحقق** لحفظ حالات سير العمل.

المكونات الأساسية لسير العمل هي:

**المنفِّذات**

تستقبل المنفِّذات رسائل الإدخال، وتنفّذ المهام المسندة إليها، ثم تنتج رسالة إخراج. وهذا يدفع سير العمل إلى الأمام نحو إكمال المهمة الأكبر. وقد تكون المنفِّذات وكلاء ذكاء اصطناعي أو منطقًا مخصصًا.

**الحواف**

تُستخدم الحواف لتحديد تدفق الرسائل في سير العمل. ويمكن أن تكون:

*الحواف المباشرة* - اتصالات بسيطة واحد إلى واحد بين المنفِّذات:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*الحواف الشرطية* - تُفعّل عند تحقق شرط معين. على سبيل المثال، عندما لا تتوفر غرف في الفنادق، يمكن لمنفِّذة اقتراح خيارات أخرى.

*حواف التبديل حسب الحالة* - توجّه الرسائل إلى منفِّذات مختلفة استنادًا إلى شروط محددة. على سبيل المثال، إذا كان لدى عميل السفر إمكانية الوصول ذات الأولوية، فستُعالج مهامه عبر سير عمل آخر.

*حواف التوزيع* - ترسل رسالة واحدة إلى عدة وجهات.

*حواف التجميع* - تجمع عدة رسائل من منفِّذات مختلفة وترسلها إلى وجهة واحدة.

**الأحداث**

لتحسين قابلية ملاحظة سير العمل، يوفّر MAF أحداثًا مضمنة للتنفيذ، تشمل:

- `WorkflowStartedEvent`  - يبدأ تنفيذ سير العمل
- `WorkflowOutputEvent` - ينتج سير العمل مخرجات
- `WorkflowErrorEvent` - يواجه سير العمل خطأً
- `ExecutorInvokeEvent`  - تبدأ المنفِّذة المعالجة
- `ExecutorCompleteEvent`  -  تنتهي المنفِّذة من المعالجة
- `RequestInfoEvent` - يصدر طلب

## أنماط MAF المتقدمة

تتناول الأقسام أعلاه المفاهيم الأساسية لـ Microsoft Agent Framework. عند إنشاء وكلاء أكثر تعقيدًا، إليك بعض الأنماط المتقدمة التي يجدر وضعها في الاعتبار:

- **تركيب البرامج الوسيطة**: اربط معالجات برامج وسيطة متعددة (التسجيل والمصادقة وتحديد معدل الطلبات) باستخدام البرامج الوسيطة للوظائف والدردشة للتحكم الدقيق في سلوك الوكيل.
- **إنشاء نقاط تحقق لسير العمل**: استخدم أحداث سير العمل والتسلسل لحفظ عمليات الوكلاء طويلة الأمد واستئنافها.
- **الاختيار الديناميكي للأدوات**: اجمع بين RAG على أوصاف الأدوات وتسجيل الأدوات في MAF لعرض الأدوات ذات الصلة فقط لكل استعلام.
- **تسليم المهام بين عدة وكلاء**: استخدم حواف سير العمل والتوجيه الشرطي لتنسيق تسليم المهام بين الوكلاء المتخصصين.

## استضافة وكلاء LangChain / LangGraph على Microsoft Foundry

يتوافق Microsoft Agent Framework مع **أطر العمل المختلفة** — فأنت لست مقيدًا بالوكلاء المكتوبين باستخدام MAF. إذا كان لديك وكيل أنشأته بالفعل باستخدام **LangChain** أو **LangGraph**، فيمكنك تشغيله بوصفه **وكيلاً مستضافًا على Microsoft Foundry**، بحيث يدير Foundry بيئة التشغيل والجلسات والتوسّع والهوية ونقاط نهاية البروتوكولات نيابةً عنك، بينما يظل منطق الوكيل في LangGraph.

يتم ذلك باستخدام الحزمة `langchain_azure_ai.agents.hosting`، التي تتيح الوصول إلى رسم LangGraph مُجمّع عبر البروتوكولات نفسها التي تستخدمها الوكلاء المستضافة على Foundry.

**1. تثبيت الإضافة الخاصة بالاستضافة:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

تثبّت الإضافة `hosting` مكتبات بروتوكولات Foundry: ‏`azure-ai-agentserver-responses` (نقطة النهاية `/responses` المتوافقة مع OpenAI) و`azure-ai-agentserver-invocations` (نقطة النهاية العامة `/invocations`).

**2. اختيار بروتوكول للاستضافة:**

| البروتوكول | فئة المضيف | نقطة النهاية | استخدمه عندما |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | تريد دردشة متوافقة مع OpenAI، وبثًا مباشرًا، وسجلًا للاستجابات، وربطًا للمحادثات — وهو الخيار الافتراضي الموصى به للوكلاء الحواريين. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | تحتاج إلى بنية JSON مخصصة، أو نقطة نهاية بأسلوب خطاف الويب، أو معالجة غير حوارية. |

نظرًا إلى أن **Responses API هي واجهة API الأساسية لتطوير الوكلاء في Foundry**، ابدأ باستخدام `ResponsesHostServer` مع معظم الوكلاء.

**3. تكوين متغيرات البيئة** (‏`az login` أولاً حتى يتمكن `DefaultAzureCredential` من المصادقة):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

عند تشغيل الوكيل لاحقًا بوصفه وكيلاً مستضافًا في Foundry، تحقن المنصة `FOUNDRY_PROJECT_ENDPOINT` تلقائيًا.

**4. إتاحة وكيل LangGraph عبر بروتوكول Responses:**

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

- **المحادثات**: يواصل العملاء المحادثة بتمرير `previous_response_id` أو معرّف `conversation`. إذا جُمّع الرسم البياني باستخدام نقطة تحقق LangGraph، يربط Foundry حالة المحادثة بنقطة التحقق (استخدم نقطة تحقق دائمة في الإنتاج؛ ويكفي `MemorySaver` للاختبار المحلي).
- **تدخل الإنسان**: إذا كان الرسم البياني يستخدم `interrupt()` في LangGraph، فإن `ResponsesHostServer` يعرض المقاطعة المعلّقة كعنصر `function_call` / `mcp_approval_request`، ويستأنف العملاء التنفيذ باستخدام `function_call_output` / `mcp_approval_response` مطابق.
- **النشر على Foundry**: لا يُعد مثال `ResponsesHostServer` المحلي هذا، بمفرده، قالبًا للنشر على Foundry. لإجراء نشر فعلي، اتبع [دليل البدء السريع الحالي للوكلاء المستضافين](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)، واختر مسار LangChain/LangGraph، واستخدم [نموذج الوكيل المستضاف على Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) الذي تتم صيانته. يتطلب النشر دور **مدير مشروع Foundry** ومتطلبات مسبقة إضافية للمشروع؛ راجع القالب قبل توفير الموارد.

يوجد إصدار محلي قابل للتشغيل من هذا المثال في [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). للاطلاع على الدليل الكامل لاستضافة LangGraph، بما في ذلك بروتوكول Invocations ومخططات الطلبات المخصصة واستكشاف الأخطاء وإصلاحها، راجع [استضافة وكلاء LangGraph كعملاء مستضافين في Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## نماذج التعليمات البرمجية 

يمكن العثور على نماذج التعليمات البرمجية لـ Microsoft Agent Framework في هذا المستودع ضمن ملفات `xx-python-agent-framework` و`xx-dotnet-agent-framework`.

## هل لديك المزيد من الأسئلة حول Microsoft Agent Framework؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتعرّف على متعلمين آخرين، وحضور الساعات المكتبية، والحصول على إجابات عن أسئلتك حول وكلاء الذكاء الاصطناعي.
## الدرس السابق

[الذاكرة لوكلاء الذكاء الاصطناعي](../13-agent-memory/README.md)

## الدرس التالي

[إنشاء وكلاء استخدام الكمبيوتر (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->