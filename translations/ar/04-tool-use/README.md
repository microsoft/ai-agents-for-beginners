[![كيفية تصميم وكلاء ذكاء اصطناعي جيدين](../../../translated_images/ar/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

# نمط تصميم استخدام الأدوات

تكتسب الأدوات أهميتها لأنها تتيح لوكلاء الذكاء الاصطناعي نطاقًا أوسع من الإمكانات. فبدلًا من اقتصار الوكيل على مجموعة محدودة من الإجراءات التي يمكنه تنفيذها، تتيح له إضافة أداة تنفيذ مجموعة واسعة من الإجراءات. سنتناول في هذا الفصل نمط تصميم استخدام الأدوات، الذي يوضّح كيف يمكن لوكلاء الذكاء الاصطناعي استخدام أدوات محددة لتحقيق أهدافهم.

## مقدمة

في هذا الدرس، نسعى للإجابة عن الأسئلة التالية:

- ما نمط تصميم استخدام الأدوات؟
- ما حالات الاستخدام التي يمكن تطبيقه عليها؟
- ما العناصر/والمكوّنات الأساسية اللازمة لتنفيذ نمط التصميم؟
- ما الاعتبارات الخاصة باستخدام نمط تصميم استخدام الأدوات لبناء وكلاء ذكاء اصطناعي جديرين بالثقة؟

## أهداف التعلّم

بعد إكمال هذا الدرس، ستتمكن من:

- تعريف نمط تصميم استخدام الأدوات وبيان الغرض منه.
- تحديد حالات الاستخدام التي ينطبق عليها نمط تصميم استخدام الأدوات.
- فهم العناصر الأساسية اللازمة لتنفيذ نمط التصميم.
- التعرّف على الاعتبارات اللازمة لضمان موثوقية وكلاء الذكاء الاصطناعي الذين يستخدمون نمط التصميم هذا.

## ما نمط تصميم استخدام الأدوات؟

يركّز **نمط تصميم استخدام الأدوات** على منح نماذج اللغة الكبيرة (LLMs) القدرة على التفاعل مع الأدوات الخارجية لتحقيق أهداف محددة. والأدوات عبارة عن شيفرات يمكن لوكيل تنفيذها لاتخاذ إجراءات. وقد تكون الأداة دالة بسيطة، مثل آلة حاسبة، أو استدعاء API لخدمة خارجية، مثل خدمة البحث عن أسعار الأسهم أو توقّعات الطقس. وفي سياق وكلاء الذكاء الاصطناعي، صُممت الأدوات ليُنفّذها الوكلاء استجابةً لـ **استدعاءات الدوال التي ينشئها النموذج**.

## ما حالات الاستخدام التي يمكن تطبيقه عليها؟

يمكن لوكلاء الذكاء الاصطناعي الاستعانة بالأدوات لإنجاز مهام معقدة أو استرجاع معلومات أو اتخاذ قرارات. ويُستخدم نمط تصميم استخدام الأدوات غالبًا في الحالات التي تتطلب تفاعلًا ديناميكيًا مع أنظمة خارجية، مثل قواعد البيانات أو خدمات الويب أو مفسّرات الشيفرات. وتفيد هذه الإمكانية في عدد من حالات الاستخدام المختلفة، ومنها:

- **استرجاع المعلومات الديناميكي:** يمكن للوكلاء الاستعلام من واجهات API أو قواعد البيانات الخارجية لجلب بيانات محدّثة (مثل الاستعلام من قاعدة بيانات SQLite لتحليل البيانات، أو جلب أسعار الأسهم أو معلومات الطقس).
- **تنفيذ الشيفرات وتفسيرها:** يمكن للوكلاء تنفيذ الشيفرات أو البرامج النصية لحل المسائل الرياضية أو إنشاء التقارير أو إجراء عمليات المحاكاة.
- **أتمتة سير العمل:** أتمتة عمليات سير العمل المتكررة أو متعددة الخطوات من خلال دمج أدوات مثل مجدولات المهام أو خدمات البريد الإلكتروني أو خطوط أنابيب البيانات.
- **دعم العملاء:** يمكن للوكلاء التفاعل مع أنظمة CRM أو منصات التذاكر أو قواعد المعرفة للإجابة عن استفسارات المستخدمين.
- **إنشاء المحتوى وتحريره:** يمكن للوكلاء الاستعانة بأدوات مثل مدققات القواعد النحوية أو ملخّصات النصوص أو أدوات تقييم سلامة المحتوى للمساعدة في مهام إنشاء المحتوى.

## ما العناصر/والمكوّنات الأساسية اللازمة لتنفيذ نمط تصميم استخدام الأدوات؟

تتيح هذه المكوّنات الأساسية لوكيل الذكاء الاصطناعي تنفيذ مجموعة واسعة من المهام. لنتعرّف على العناصر الأساسية اللازمة لتنفيذ نمط تصميم استخدام الأدوات:

- **مخططات/الدوال/الأدوات**: تعريفات مفصّلة للأدوات المتاحة، تشمل اسم الدالة والغرض منها والمعلمات المطلوبة والمخرجات المتوقعة. وتُمكّن هذه المخططات نموذج اللغة الكبير من فهم الأدوات المتاحة وكيفية إنشاء طلبات صالحة.

- **منطق تنفيذ الدوال**: يتحكّم في كيفية استدعاء الأدوات وموعده استنادًا إلى مقصود المستخدم وسياق المحادثة. وقد يشمل ذلك وحدات التخطيط أو آليات التوجيه أو تدفقات شرطية تحدد استخدام الأدوات ديناميكيًا.

- **نظام معالجة الرسائل**: مكوّنات تدير تدفق المحادثة بين مدخلات المستخدم وردود نموذج اللغة الكبير واستدعاءات الأدوات ومخرجاتها.

- **إطار عمل تكامل الأدوات**: البنية التحتية التي تربط الوكيل بأدوات متنوعة، سواء أكانت دوال بسيطة أم خدمات خارجية معقدة.

- **معالجة الأخطاء والتحقق**: آليات لمعالجة حالات فشل تنفيذ الأدوات، والتحقق من المعلمات، والتعامل مع الاستجابات غير المتوقعة.

- **إدارة الحالة**: تتبّع سياق المحادثة والتفاعلات السابقة مع الأدوات والبيانات المستمرة لضمان الاتساق عبر التفاعلات متعددة الأدوار.

بعد ذلك، لنتناول/استدعاء الدوال/الأدوات بمزيد من التفصيل.
 
### استدعاء/الدوال/الأدوات

يُعد استدعاء الدوال الطريقة الأساسية لتمكين نماذج اللغة الكبيرة (نماذج اللغة الكبيرة) من التفاعل مع الأدوات. وغالبًا ما ترى مصطلحي «الدالة» و«الأداة» مستخدمَين بالتبادل، لأن «الدوال» (كتل شيفرات قابلة لإعادة الاستخدام) هي «الأدوات» التي يستخدمها الوكلاء لإنجاز المهام. ولاستدعاء شيفرة دالة، يجب على نموذج اللغة الكبير مقارنة طلب المستخدم بوصف الدالة. وللقيام بذلك، يُرسل إلى النموذج مخطط يتضمن أوصاف جميع الدوال المتاحة. ثم يختار النموذج الدالة الأنسب للمهمة ويعيد اسمها ومعاملاتها. وبعدها تُستدعى الدالة، وتُرسل استجابتها إلى نموذج اللغة الكبير، الذي يستخدم المعلومات للإجابة عن طلب المستخدم.

لتنفيذ استدعاء الدوال للوكلاء، سيحتاج المطورون إلى ما يلي:

1. نموذج لغة كبير يدعم استدعاء الدوال
2. مخطط يتضمن أوصاف الدوال
3. الشيفرة البرمجية لكل دالة موصوفة

لنستخدم مثال الحصول على الوقت الحالي في مدينة لتوضيح ذلك:

1. **تهيئة نموذج لغة كبير يدعم استدعاء الدوال:**

    لا تدعم جميع النماذج استدعاء الدوال، لذا من المهم التحقق من أن نموذج اللغة الكبير الذي تستخدمه يدعم هذه الإمكانية.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> يدعم استدعاء الدوال. يمكننا البدء بتهيئة عميل OpenAI للاتصال بـ Azure OpenAI **Responses API** (المستقر، أي `/openai/v1/` نقطة النهاية — دون الحاجة إلى `api_version` ذلك). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **إنشاء مخطط دالة**:

    بعد ذلك، سنعرّف مخطط JSON يتضمن اسم الدالة ووصفًا لما تفعله وأسماء معلماتها وأوصافها.
    ثم سنمرّر هذا المخطط إلى العميل الذي أنشأناه سابقًا، إلى جانب طلب المستخدم لمعرفة الوقت في سان فرانسيسكو. ومن المهم ملاحظة أن ما يُعاد هو **استدعاء أداة** وليس **الإجابة النهائية** عن السؤال. وكما ذكرنا سابقًا، يعيد نموذج اللغة الكبير اسم الدالة التي اختارها للمهمة والمعاملات التي ستُمرّر إليها.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **شيفرة الدالة اللازمة لإنجاز المهمة:**

    بعد أن يختار نموذج اللغة الكبير الدالة المطلوب تشغيلها، يجب تنفيذ الشيفرة التي تنجز المهمة.
    يمكننا تنفيذ شيفرة للحصول على الوقت الحالي باستخدام Python. وسنحتاج أيضًا إلى كتابة شيفرة لاستخراج الاسم والمعاملات من response_message للحصول على النتيجة النهائية.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

يُعد استدعاء الدوال جوهر تصميم استخدام الأدوات في معظم الوكلاء، إن لم يكن جميعهم، لكن تنفيذه من الصفر قد يكون صعبًا أحيانًا.
وكما تعلّمنا في [الدرس 2](../../../02-explore-agentic-frameworks) توفّر لنا أطر عمل الوكلاء مكوّنات أساسية جاهزة لتنفيذ استخدام الأدوات.
 
## أمثلة على استخدام الأدوات مع أطر عمل الوكلاء

فيما يلي أمثلة على تنفيذ نمط تصميم استخدام الأدوات باستخدام أطر عمل مختلفة للوكلاء:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> هو إطار عمل مفتوح المصدر للذكاء الاصطناعي يُستخدم لبناء وكلاء الذكاء الاصطناعي. ويبسط عملية استدعاء الدوال، إذ يتيح لك تعريف الأدوات على هيئة دوال Python باستخدام `@tool` المُزيِّن. ويتولى إطار العمل إدارة التواصل المتبادل بين النموذج والشيفرة. كما يتيح الوصول إلى أدوات جاهزة مثل File Search وCode Interpreter من خلال `FoundryChatClient`.

يوضح الرسم البياني التالي عملية استدعاء الدوال باستخدام Microsoft Agent Framework:

![استدعاء الدوال](../../../translated_images/ar/functioncalling-diagram.a84006fc287f6014.webp)

في Microsoft Agent Framework، تُعرّف الأدوات على هيئة دوال مزينة. ويمكننا تحويل `get_current_time` الدالة التي استخدمناها سابقًا إلى أداة باستخدام `@tool` المُزيِّن. وسيحوّل إطار العمل الدالة ومعاملاتها تلقائيًا إلى تسلسل، وينشئ المخطط لإرساله إلى نموذج اللغة الكبير.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### أدوات من خادم MCP

ليس من الضروري أن تكون الأدوات دوالًا في شيفرتك الخاصة. فالخادم الذي يتواصل باستخدام بروتوكول سياق النموذج ((MCP)، الذي تناولناه في [الدرس 11](../11-agentic-protocols/README.md)) ينشر أدواته مع مخططاتها، ويمكن لإطار العمل تحميلها بالطريقة نفسها التي يحوّل بها الدالة المزينة إلى تسلسل. `MCPStreamableHTTPTool` يتصل بهذا النوع من الخوادم عبر HTTP، ويقرأ مخططات الأدوات، ويعرضها على النموذج إلى جانب أي أدوات محلية.

يستخدم المثال أدناه خادم البحث على الويب الذي تستضيفه <a href="https://keenable.ai" target="_blank">Keenable</a>. استخدامه مجاني ولا يتطلب حسابًا أو مفتاح API (وتُحدّد معدلات الطلبات حسب عنوان IP)، لذا فإن بيانات الاعتماد الوحيدة التي تحتاج إليها تخص نموذجك. وكما هو الحال مع أي أداة بعيدة، تُرسل الاستعلامات التي ينشئها النموذج إلى ذلك الخادم.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

ينشر الخادم أداتين، `search_web_pages` و `fetch_page_content`. وعندما يتطلب سؤالٌ معلومات حديثة، يستدعي النموذج `search_web_pages`، ويحصل على عناوين وروابط ومقتطفات نصية، ثم يصوغ إجابته اعتمادًا عليها، في الدورة نفسها الواردة في `get_current_time` المثال أعلاه.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) خدمة مُدارة وليست إطار عمل ثانٍ للوكلاء. ويؤثر مكان تشغيل الأداة في طريقة عملها: إذ ينفذ Foundry الأدوات المستضافة، مثل Code Interpreter، بينما يجب على تطبيقك تنفيذ استدعاء الدالة المخصصة وإعادة نتيجته. ويمكن للمحادثة تخزين السجل عبر الأدوار؛ ولا حاجة إلى واجهة/run الكلاسيكية الخاصة بواجهة API لسلاسل المحادثات.

تخيّل محلل مبيعات في Contoso. يمكن لدالة محلية استرجاع أرقام المبيعات المصرّح بها. وبعد ذلك، يمكن لأداة مستضافة تحليل تلك الأرقام دون تشغيل شيفرة أنشأها النموذج على محطة عمل المحلل.

![خدمة الوكلاء أثناء العمل](../../../translated_images/ar/agent-service-in-action.34fb465c9a84659e.webp)

يعزل المثال التالي خطوة التحليل باستخدام أرقام اصطناعية. ويستدعي Responses API للمشروع مباشرةً دون إنشاء وكيل دائم. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) يتطلب نموذجًا ومنطقة مدعومَين، وقد تترتب عليه رسوم إضافية للحاوية. وهو **غير** مطلوب لدفتر ملاحظات الدرس.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## ما الاعتبارات الخاصة باستخدام نمط تصميم استخدام الأدوات لبناء وكلاء ذكاء اصطناعي جديرين بالثقة؟

من المخاوف الشائعة بشأن استعلامات SQL التي ينشئها نموذج اللغة الكبير ديناميكيًا مخاوف الأمان، ولا سيما خطر حقن SQL أو تنفيذ إجراءات ضارة، مثل حذف قاعدة البيانات أو العبث بها. ورغم وجاهة هذه المخاوف، يمكن الحد منها بفعالية عبر ضبط أذونات الوصول إلى قاعدة البيانات على النحو الصحيح. ويتضمن ذلك، بالنسبة إلى معظم قواعد البيانات، ضبط قاعدة البيانات لتكون للقراءة فقط. أما خدمات قواعد البيانات مثل PostgreSQL أو Azure SQL، فينبغي منح التطبيق دور (SELECT) للقراءة فقط.

كما أن تشغيل التطبيق في بيئة آمنة يعزز الحماية. وفي سيناريوهات المؤسسات، تُستخرج البيانات عادةً من الأنظمة التشغيلية وتُحوّل إلى قاعدة بيانات للقراءة فقط أو مستودع بيانات ذي مخطط سهل الاستخدام. ويضمن هذا النهج أمان البيانات وتحسينها من حيث الأداء وإمكانية الوصول، كما يضمن أن وصول التطبيق محدود ومخصص للقراءة فقط.

## نماذج الشيفرة

أكمل [إعداد دفتر ملاحظات Foundry](../00-course-setup/README.md#verify-your-setup). يستخدم دفتر ملاحظات Python دوال أدوات محلية، ولا يحتاج إلى خادم أدوات بعيد أو مفتاح API للنموذج.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## هل لديك المزيد من الأسئلة حول أنماط تصميم استخدام الأدوات؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتواصل مع متعلمين آخرين، وحضور ساعات الاستشارة، والحصول على إجابات لأسئلتك عن وكلاء الذكاء الاصطناعي.

## مصادر إضافية

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">ورشة عمل Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">ورشة عمل Contoso Creative Writer متعددة الوكلاء</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">نظرة عامة على Microsoft Agent Framework</a>

## اختبار هذا الوكيل سريعًا (اختياري)

بعد أن تتعلم كيفية نشر الوكلاء في [الدرس 16](../16-deploying-scalable-agents/README.md)، يمكنك إجراء اختبار سريع لـ `TravelToolAgent` (هل ما زال يستدعي أدواته ويجيب؟) باستخدام [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). راجع [`tests/README.md`](../tests/README.md) للتعرّف على كيفية تشغيله.

## الدرس السابق

[فهم أنماط التصميم الوكيلة](../03-agentic-design-patterns/README.md)

## الدرس التالي

[RAG الوكيل](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->