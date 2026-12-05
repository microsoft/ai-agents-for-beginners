# استكشاف إطار عمل Microsoft Agent

![Agent Framework](../../../translated_images/ar/lesson-14-thumbnail.90df0065b9d234ee.webp)

### مقدمة

ستغطي هذه الدرس:

- فهم إطار عمل Microsoft Agent: الميزات الرئيسية والقيمة  
- استكشاف المفاهيم الأساسية لإطار عمل Microsoft Agent
- أنماط MAF المتقدمة: سير العمل، البرمجيات الوسيطة، والذاكرة

## أهداف التعلم

بعد إكمال هذا الدرس، ستعرف كيفية:

- بناء وكلاء ذكاء اصطناعي جاهزين للإنتاج باستخدام إطار عمل Microsoft Agent
- تطبيق الميزات الأساسية لإطار عمل Microsoft Agent على حالات استخدام الوكيل الخاصة بك
- استخدام الأنماط المتقدمة بما في ذلك سير العمل، البرمجيات الوسيطة، وقابلية المراقبة

## عينات الأكواد 

يمكن العثور على عينات الأكواد الخاصة بـ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) في هذا المستودع تحت ملفي `xx-python-agent-framework` و `xx-dotnet-agent-framework`.

## فهم إطار عمل Microsoft Agent

![Framework Intro](../../../translated_images/ar/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) هو الإطار الموحد المقدم من مايكروسوفت لبناء وكلاء الذكاء الاصطناعي. يوفر المرونة لمعالجة مجموعة واسعة من حالات الاستخدام الوكيلة التي تُشاهد في بيئات الإنتاج والبحث بما في ذلك:

- **تنسيق الوكلاء التسلسلي** في السيناريوهات التي تتطلب سير عمل خطوة بخطوة.
- **التنسيق المتزامن** في السيناريوهات التي يحتاج فيها الوكلاء إلى إكمال المهام في وقت واحد.
- **تنسيق دردشة المجموعة** في السيناريوهات التي يمكن فيها للوكلاء التعاون معًا في مهمة واحدة.
- **تنسيق التسليم** في السيناريوهات التي يسلم فيها الوكلاء المهمة إلى بعضهم البعض مع إكمال المهام الفرعية.
- **التنسيق المغناطيسي** في السيناريوهات التي ينشئ فيها وكيل المدير قائمة مهام ويعدلها ويتولى تنسيق الوكلاء الفرعيين لإكمال المهمة.

لتقديم وكلاء الذكاء الاصطناعي في البيئة الإنتاجية، يتضمن MAF أيضًا ميزات لـ:

- **قابلية المراقبة** من خلال استخدام OpenTelemetry حيث يتم تتبع كل إجراء لوكيل الذكاء الاصطناعي بما في ذلك استدعاء الأدوات، خطوات التنسيق، تدفقات التفكير، ومراقبة الأداء عبر لوحات معلومات Microsoft Foundry.
- **الأمان** عن طريق استضافة الوكلاء محليًا على Microsoft Foundry، والتي تشمل ضوابط أمان مثل الوصول المعتمد على الدور، معالجة البيانات الخاصة، والأمان المدمج للمحتوى.
- **التحمل** حيث يمكن إعادة تشغيل خيوط الوكيل وسير العمل واستئنافها والتعافي من الأخطاء، مما يتيح عمليات أطول.
- **التحكم** حيث تدعم سير العمل بقيادة الإنسان، حيث يتم تمييز المهام باعتبارها تتطلب موافقة بشرية.

يركز إطار عمل Microsoft Agent أيضًا على التوافقية من خلال:

- **غياب الاعتماد على السحابة** - يمكن تشغيل الوكلاء في الحاويات، محليًا وعلى سُحب مختلفة متعددة.
- **غياب الاعتماد على المزود** - يمكن إنشاء الوكلاء باستخدام SDK المفضل لديك بما في ذلك Azure OpenAI و OpenAI
- **دمج المعايير المفتوحة** - يمكن للوكلاء استخدام بروتوكولات مثل Agent-to-Agent (A2A) و Model Context Protocol (MCP) لاكتشاف واستخدام وكلاء وأدوات أخرى.
- **الإضافات والوصلات** - يمكن إجراء اتصالات بخدمات البيانات والذاكرة مثل Microsoft Fabric و SharePoint و Pinecone و Qdrant.

لننظر كيف يتم تطبيق هذه الميزات على بعض المفاهيم الأساسية لإطار عمل Microsoft Agent.

يمكنك تشغيل رمز إطار عمل Microsoft Agent الخاص بك محليًا، أو نشره على Microsoft Foundry كوكيل مستضاف، أو توصيله بوكيل طلب Foundry. استخدام وكيل طلب يعني أن Foundry تدير تنسيق ذلك الوكيل؛ نشر وكيل مستضاف يعني أن كودك يدير التنسيق بينما يدير Foundry الاستضافة. راجع [أنواع وكلاء Microsoft بإيجاز في الدرس 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) لفصل اختيار الإطار عن اختيارات وقت التشغيل والاستضافة.

## المفاهيم الأساسية لإطار عمل Microsoft Agent

### الوكلاء

![Agent Framework](../../../translated_images/ar/agent-components.410a06daf87b4fef.webp)

**إنشاء الوكلاء**

يتم إنشاء الوكيل من خلال تحديد خدمة الاستدلال (مزود LLM)،
مجموعة تعليمات يجب على وكيل الذكاء الاصطناعي اتباعها، وتعيين `name`.
قم بتثبيت تبعيات الدورة وتكوين مشروع Microsoft Foundry الخاص بك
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

لنقطة نهاية Azure OpenAI مستقلة، راجع [عينة الدرس 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
إذا كنت تستخدم أيضًا OpenAI، قم بتعيين `OPENAI_API_KEY` في بيئتك. `OpenAIChatClient`
يستخدم Responses API و `OpenAIChatCompletionClient` يستخدم Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

لنقطة نهاية Chat Completions المتوافقة مع OpenAI، حدد عنوان URL الأساسي والنموذج.
يتطلب هذا المثال [MiniMax](https://platform.minimaxi.com/) أيضًا `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

للوكلاء البعيدين باستخدام بروتوكول A2A، راجع [عينة الدرس 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**تشغيل الوكلاء**

استخدم `agent.run()` للحصول على رد كامل. لتلقي التحديثات فور وصولها،
قم بالتكرار على `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

يمكن لكل تشغيل للوكيل أن يحتوي أيضًا على خيارات لتخصيص المعلمات مثل `max_tokens` التي يستخدمها الوكيل، `tools` التي يمكن للوكيل الاتصال بها، وحتى `model` ذاته المستخدم للوكيل.

هذا مفيد في الحالات التي تتطلب نماذج أو أدوات محددة لإكمال مهمة المستخدم.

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

وأيضًا عند تشغيل الوكيل:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**جلسات الوكيل**

استخدم `agent.create_session()` ومرر نفس الجلسة لكل تشغيل للحفاظ
على حالة المحادثة عبر الأدوار. التشغيل بدون جلسة لا يشارك السياق
مع تشغيل لاحق.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

يمكنك بعد ذلك تسلسل الجلسة لتخزينها للاستخدام لاحقًا:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**البرمجيات الوسيطة للوكيل**

يتفاعل الوكلاء مع الأدوات و LLMs لإكمال مهام المستخدمين. في بعض السيناريوهات، نرغب في تنفيذ أو تتبع التفاعلات بينها. تسمح لنا البرمجيات الوسيطة للوكيل بذلك من خلال:

*البرمجيات الوسيطة الوظائفية*

تتيح هذه البرمجيات تنفيذ إجراء بين الوكيل والوظيفة/الأداة التي سيستدعيها. مثال على استخدام هذا هو تسجيل استدعاء الدالة.

في الكود أدناه، `next` يحدد ما إذا كان يجب استدعاء البرمجيات الوسيطة التالية أو الوظيفة الفعلية.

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

*البرمجيات الوسيطة للمحادثة*

تتيح هذه البرمجيات تنفيذ أو تسجيل إجراء بين الوكيل والطلبات بين LLM.

تحتوي على معلومات مهمة مثل `messages` التي تُرسل إلى خدمة الذكاء الاصطناعي.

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

كما تم تغطيته في درس `Agentic Memory`، الذاكرة عنصر مهم لتمكين الوكيل من العمل عبر سياقات مختلفة. يقدم MAF أنواعًا مختلفة من الذاكرة:

*التخزين في الذاكرة المؤقتة*

هذه الذاكرة المخزنة في الجلسات أثناء تشغيل التطبيق.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*الرسائل الدائمة*

تُستخدم هذه الذاكرة عند تخزين تاريخ المحادثة عبر جلسات مختلفة. تُعرف باستخدام `chat_message_store_factory`:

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

تضاف هذه الذاكرة إلى السياق قبل تشغيل الوكلاء. يمكن تخزين هذه الذكريات في خدمات خارجية مثل mem0:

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

**قابلية مراقبة الوكيل**

تعد قابلية المراقبة مهمة لبناء أنظمة وكيلة موثوقة وقابلة للصيانة. يدمج MAF مع OpenTelemetry لتوفير التتبع والقياسات لمراقبة أفضل.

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

يقدم MAF سير عمل هي خطوات معرفّة مسبقًا لإكمال مهمة وتشمل وكلاء الذكاء الاصطناعي كعناصر في تلك الخطوات.

يتكون سير العمل من مكونات مختلفة تسمح بتحكم أفضل في التدفق. تمكّن سير العمل أيضًا من **تنسيق متعدد الوكلاء** و **حفظ نقاط التفتيش** لحفظ حالات سير العمل.

المكونات الأساسية لسير العمل هي:

**المنفذون**

يستقبل المنفذون رسائل الإدخال، ينفذون المهام الموكلة إليهم، ثم ينتجون رسالة إخراج. هذا يحرك سير العمل نحو إكمال المهمة الأكبر. يمكن أن يكون المنفذ وكيل ذكاء اصطناعي أو منطق مخصص.

**الحواف**

تستخدم الحواف لتعريف تدفق الرسائل في سير العمل. يمكن أن تكون:

*حواف مباشرة* - اتصالات بسيطة فردية بين المنفذين:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*حواف شرطية* - تنشط بعد تحقيق شرط معين. على سبيل المثال، عندما تكون غرف الفنادق غير متاحة، يمكن للمنفذ اقتراح خيارات أخرى.

*حواف تبديل-حالة* - توجيه الرسائل إلى منفذين مختلفين بناءً على الشروط المعرفة. على سبيل المثال، إذا كان زبون السفر له أولوية في الوصول وسيتم التعامل مع مهامه من خلال سير عمل آخر.

*حواف التفرع الخارجي* - إرسال رسالة واحدة إلى أهداف متعددة.

*حواف التفرع الداخلي* - جمع رسائل متعددة من منفذين مختلفين وإرسالها إلى هدف واحد.

**الأحداث**

لتوفير مراقبة أفضل لسير العمل، يقدم MAF أحداثًا مدمجة للتنفيذ بما في ذلك:

- `WorkflowStartedEvent`  - يبدأ تنفيذ سير العمل
- `WorkflowOutputEvent` - سير العمل ينتج إخراجًا
- `WorkflowErrorEvent` - يواجه سير العمل خطأً
- `ExecutorInvokeEvent`  - يبدأ المنفذ المعالجة
- `ExecutorCompleteEvent`  - ينهي المنفذ المعالجة
- `RequestInfoEvent` - تم إصدار طلب

## أنماط MAF المتقدمة

تغطي الأقسام أعلاه المفاهيم الرئيسية لإطار عمل Microsoft Agent. كلما بنيت وكلاء أكثر تعقيدًا، إليك بعض الأنماط المتقدمة التي يجب مراعاتها:

- **تركيب البرمجيات الوسيطة**: ربط عدة معالجات للبرمجيات الوسيطة (تسجيل، مصادقة، تحديد معدل) باستخدام البرمجيات الوسيطة الوظائفية والمحادثة للتحكم الدقيق في سلوك الوكيل.
- **حفظ نقاط التفتيش في سير العمل**: استخدام أحداث سير العمل والتسلسل لحفظ واستئناف عمليات الوكيل طويلة المدى.
- **اختيار الأدوات الديناميكي**: دمج RAG فوق أوصاف الأدوات مع تسجيل الأدوات في MAF لتقديم الأدوات ذات الصلة فقط لكل استعلام.
- **تسليم متعدد الوكلاء**: استخدام حواف سير العمل والتوجيه الشرطي لتنظيم التسليم بين وكلاء متخصصين.

## استضافة وكلاء LangChain / LangGraph على Microsoft Foundry

إطار عمل Microsoft Agent هو **متوافق مع الأطر** — لست مقيدًا بالوكلاء المكتوبين باستخدام MAF فقط. إذا كان لديك وكيل بالفعل مبني باستخدام **LangChain** أو **LangGraph**، يمكنك تشغيله كـ **وكيل مستضاف على Microsoft Foundry** بحيث يدير Foundry وقت التشغيل، والجلسات، والتوسع، والهوية، ونقاط النهاية للبروتوكول، بينما تظل منطق وكيلك في LangGraph.

يتم ذلك باستخدام حزمة `langchain_azure_ai.agents.hosting`، التي تعرض رسم LangGraph مجمع عبر نفس البروتوكولات التي يستخدمها وكلاء Foundry المستضافون.

**1. تثبيت الحزمة الإضافية للاستضافة:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

تقوم الحزمة الإضافية `hosting` بتثبيت مكتبات بروتوكول Foundry: `azure-ai-agentserver-responses` (نقطة نهاية `/responses` المتوافقة مع OpenAI) و `azure-ai-agentserver-invocations` (نقطة نهاية `/invocations` العامة).

**2. اختر بروتوكول الاستضافة:**

| البروتوكول | فئة المضيف | نقطة النهاية | متى تستخدم |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | تريد دردشة متوافقة مع OpenAI، وبث، وتاريخ الردود، وربط المحادثة — الإعداد الافتراضي الموصى به للوكلاء المحادثين. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | تحتاج إلى شكل JSON مخصص، أو نقطة نهاية على شكل webhook، أو معالجة غير محادثية. |

لأن **Responses API هو الواجهة الأساسية لتطوير الوكلاء في Foundry**، ابدأ بـ`ResponsesHostServer` لمعظم الوكلاء.

**3. تكوين متغيرات البيئة** (`az login` أولاً حتى يتمكن `DefaultAzureCredential` من المصادقة):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

عندما يعمل الوكيل لاحقًا كوكيل مستضاف في Foundry، تقوم المنصة بحقن `FOUNDRY_PROJECT_ENDPOINT` تلقائيًا.

**4. عرض وكيل LangGraph عبر بروتوكول Responses:**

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

شغله محليًا باستخدام `python main.py`، ثم أرسل طلب Responses إلى `http://localhost:8088/responses`.

**السلوكيات الرئيسية:**

- **المحادثات**: يواصل العملاء المحادثة بتمرير `previous_response_id` أو معرّف `conversation`. إذا تم تجميع الرسم البياني الخاص بك باستخدام نقطة فحص LangGraph، يقوم Foundry بربط حالة المحادثة بنقطة التفتيش (استخدم نقطة تفتيش دائمة في الإنتاج؛ `MemorySaver` جيدة للاختبار المحلي).
- **الإنسان في الحلقة**: إذا كان الرسم البياني الخاص بك يستخدم LangGraph `interrupt()`، تظهر `ResponsesHostServer` مقاطعة معلقة كعنصر `function_call`/`mcp_approval_request` في Responses، ويستأنف العملاء باستخدام `function_call_output` / `mcp_approval_response` متطابقة.
- **النشر على Foundry**: استخدم Azure Developer CLI — `azd ext install azure.ai.agents`، `azd ai agent init -m <manifest>`، `azd ai agent run` (محلي، يتطلب Docker)، ثم `azd provision` و `azd deploy`. يتطلب نشر الوكيل المستضاف دور **مدير مشروع Foundry**.

نسخة تشغيلية من هذا المثال موجودة في [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). للحصول على الشرح الكامل (بروتوكول Invocations، مخططات الطلب المخصصة، واستكشاف الأخطاء)، راجع [استضافة وكلاء LangGraph كعملاء مستضافين في Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## عينات الأكواد 

يمكن العثور على عينات التعليمات البرمجية لإطار عمل Microsoft Agent في هذا المستودع تحت ملفات `xx-python-agent-framework` و `xx-dotnet-agent-framework`.

## هل لديك المزيد من الأسئلة حول إطار عمل Microsoft Agent؟

انضم إلى [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) للقاء متعلمين آخرين، وحضور ساعات العمل، والحصول على إجابات لأسئلتك حول وكلاء الذكاء الاصطناعي.
## الدرس السابق

[الذاكرة لوكلاء الذكاء الاصطناعي](../13-agent-memory/README.md)

## الدرس التالي

[بناء وكلاء استخدام الحاسوب (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->