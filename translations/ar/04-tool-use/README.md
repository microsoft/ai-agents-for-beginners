[![كيفية تصميم وكلاء ذكاء اصطناعي جيدين](../../../translated_images/ar/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

# نمط تصميم استخدام الأدوات

تتميّز الأدوات بأنها تتيح لوكلاء الذكاء الاصطناعي نطاقًا أوسع من القدرات. فبدلًا من اقتصار الوكيل على مجموعة محدودة من الإجراءات، تتيح له إضافة أداة تنفيذ نطاق واسع من الإجراءات. في هذا الفصل، سنتناول نمط تصميم استخدام الأدوات، الذي يصف كيفية استخدام وكلاء الذكاء الاصطناعي لأدوات محددة لتحقيق أهدافهم.

## مقدمة

في هذا الدرس، نسعى للإجابة عن الأسئلة التالية:

- ما نمط تصميم استخدام الأدوات؟
- ما حالات الاستخدام التي يمكن تطبيقه عليها؟
- ما العناصر/واللبنات الأساسية اللازمة لتنفيذ نمط التصميم؟
- ما الاعتبارات الخاصة باستخدام نمط تصميم استخدام الأدوات لبناء وكلاء ذكاء اصطناعي جديرين بالثقة؟

## أهداف التعلّم

بعد إكمال هذا الدرس، ستتمكن من:

- تعريف نمط تصميم استخدام الأدوات والغرض منه.
- تحديد حالات الاستخدام التي ينطبق عليها نمط تصميم استخدام الأدوات.
- فهم العناصر الأساسية اللازمة لتنفيذ نمط التصميم.
- التعرّف على الاعتبارات التي تضمن موثوقية وكلاء الذكاء الاصطناعي الذين يستخدمون نمط التصميم هذا.

## ما نمط تصميم استخدام الأدوات؟

يركّز **نمط تصميم استخدام الأدوات** على منح نماذج LLM القدرة على التفاعل مع الأدوات الخارجية لتحقيق أهداف محددة. الأدوات عبارة عن تعليمات برمجية يمكن للوكيل تنفيذها لإجراء عمليات. وقد تكون الأداة دالة بسيطة مثل الآلة الحاسبة، أو استدعاء API لخدمة تابعة لجهة خارجية، مثل البحث عن أسعار الأسهم أو توقعات الطقس. وفي سياق وكلاء الذكاء الاصطناعي، صُممت الأدوات ليُنفّذها الوكلاء استجابةً لـ **استدعاءات الدوال التي ينشئها النموذج**.

## ما حالات الاستخدام التي يمكن تطبيقه عليها؟

يمكن لوكلاء الذكاء الاصطناعي الاستفادة من الأدوات لإنجاز المهام المعقدة أو استرجاع المعلومات أو اتخاذ القرارات. وغالبًا ما يُستخدم نمط تصميم استخدام الأدوات في الحالات التي تتطلب تفاعلًا ديناميكيًا مع الأنظمة الخارجية، مثل قواعد البيانات أو خدمات الويب أو مفسرات التعليمات البرمجية. وتفيد هذه الإمكانية في عدد من حالات الاستخدام المختلفة، منها:

- **استرجاع المعلومات الديناميكي:** يمكن للوكلاء الاستعلام من واجهات API الخارجية أو قواعد البيانات للحصول على بيانات محدّثة (مثل الاستعلام من قاعدة بيانات SQLite لتحليل البيانات، أو جلب أسعار الأسهم أو معلومات الطقس).
- **تنفيذ التعليمات البرمجية وتفسيرها:** يمكن للوكلاء تنفيذ التعليمات البرمجية أو البرامج النصية لحل المسائل الرياضية، أو إنشاء التقارير، أو إجراء المحاكاة.
- **أتمتة سير العمل:** أتمتة مهام سير العمل المتكررة أو متعددة الخطوات من خلال دمج أدوات مثل مجدولات المهام أو خدمات البريد الإلكتروني أو مسارات البيانات.
- **دعم العملاء:** يمكن للوكلاء التفاعل مع أنظمة CRM أو منصات التذاكر أو قواعد المعرفة للإجابة عن استفسارات المستخدمين.
- **إنشاء المحتوى وتحريره:** يمكن للوكلاء الاستفادة من أدوات مثل مدققات القواعد النحوية أو ملخّصات النصوص أو مقوّمات سلامة المحتوى للمساعدة في مهام إنشاء المحتوى.

## ما العناصر/واللبنات الأساسية اللازمة لتنفيذ نمط تصميم استخدام الأدوات؟

تتيح هذه اللبنات الأساسية لوكيل الذكاء الاصطناعي تنفيذ نطاق واسع من المهام. لنتعرّف على العناصر الأساسية اللازمة لتنفيذ نمط تصميم استخدام الأدوات:

- **مخططات/الدوال والأدوات**: تعريفات مفصلة للأدوات المتاحة، تتضمن اسم الدالة والغرض منها والمعلمات المطلوبة والمخرجات المتوقعة. تتيح هذه المخططات لنموذج LLM فهم الأدوات المتاحة وكيفية إنشاء طلبات صالحة.

- **منطق تنفيذ الدوال**: يحدد كيفية استدعاء الأدوات وموعده بناءً على مقصد المستخدم وسياق المحادثة. وقد يشمل ذلك وحدات تخطيط أو آليات توجيه أو تدفقات شرطية تحدد استخدام الأدوات ديناميكيًا.

- **نظام معالجة الرسائل**: مكوّنات تدير تدفق المحادثة بين مدخلات المستخدم واستجابات نموذج LLM واستدعاءات الأدوات ومخرجاتها.

- **إطار عمل تكامل الأدوات**: البنية التحتية التي تربط الوكيل بمختلف الأدوات، سواء أكانت دوال بسيطة أم خدمات خارجية معقدة.

- **معالجة الأخطاء والتحقق**: آليات لمعالجة الإخفاقات أثناء تنفيذ الأدوات، والتحقق من المعلمات، والتعامل مع الاستجابات غير المتوقعة.

- **إدارة الحالة**: تتبّع سياق المحادثة والتفاعلات السابقة مع الأدوات والبيانات الدائمة لضمان الاتساق عبر التفاعلات متعددة الأدوار.

بعد ذلك، لنتناول استدعاء/الدوال والأدوات بمزيد من التفصيل.
 
### استدعاء/الدوال والأدوات

استدعاء الدوال هو الطريقة الأساسية التي نُمكّن بها نماذج اللغة الكبيرة (نماذج LLM) من التفاعل مع الأدوات. كثيرًا ما ستلاحظ استخدام «الدالة» و«الأداة» بالتبادل، لأن «الدوال» (وهي مقاطع برمجية قابلة لإعادة الاستخدام) هي «الأدوات» التي يستخدمها الوكلاء لإنجاز المهام. ولكي يُستدعى الرمز البرمجي لدالة، يجب أن يقارن نموذج LLM طلب المستخدم بوصف الدالة. ولتحقيق ذلك، يُرسل إلى نموذج LLM مخطط يتضمن أوصاف جميع الدوال المتاحة. ثم يختار النموذج الدالة الأنسب للمهمة ويعيد اسمها ومعاملاتها. بعد ذلك، تُستدعى الدالة المحددة وتُرسل استجابتها إلى نموذج LLM، الذي يستخدم المعلومات للرد على طلب المستخدم.

لتنفيذ استدعاء الدوال للوكلاء، يحتاج المطوّرون إلى ما يلي:

1. نموذج LLM يدعم استدعاء الدوال
2. مخطط يتضمن أوصاف الدوال
3. الرمز البرمجي لكل دالة موصوفة

لنوضّح ذلك بمثال الحصول على الوقت الحالي في مدينة ما:

1. **تهيئة نموذج LLM يدعم استدعاء الدوال:**

    لا تدعم جميع النماذج استدعاء الدوال، لذا من المهم التحقق من أن نموذج LLM الذي تستخدمه يدعمه.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> يدعم استدعاء الدوال. ويمكننا البدء بتهيئة عميل OpenAI باستخدام Azure OpenAI **Responses API** (المستقرّ `/openai/v1/` نقطة النهاية — لا يلزم `api_version` شيء إضافي). 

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
    ثم نمرّر هذا المخطط إلى العميل الذي أنشأناه سابقًا، إلى جانب طلب المستخدم لمعرفة الوقت في سان فرانسيسكو. من المهم ملاحظة أن ما يُعاد هو **استدعاء أداة** وليس **الإجابة** النهائية عن السؤال. وكما ذكرنا سابقًا، يعيد نموذج LLM اسم الدالة التي اختارها للمهمة والمعاملات التي ستمرّر إليها.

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
  
1. **الرمز البرمجي للدالة اللازمة لإنجاز المهمة:**

    بعد أن يختار نموذج LLM الدالة المطلوب تشغيلها، يجب تنفيذ الرمز البرمجي الذي ينجز المهمة.
    يمكننا تنفيذ الرمز البرمجي للحصول على الوقت الحالي باستخدام Python. وسنحتاج أيضًا إلى كتابة الرمز البرمجي لاستخراج الاسم والمعاملات من response_message للحصول على النتيجة النهائية.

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

يشكّل استدعاء الدوال جوهر معظم تصميمات استخدام الأدوات لدى الوكلاء، إن لم يكن جميعها، إلا أن تنفيذه من الصفر قد يكون صعبًا أحيانًا.
وكما تعلمنا في [الدرس 2](../../../02-explore-agentic-frameworks) توفّر لنا أطر عمل الوكلاء لبنات أساسية جاهزة لتنفيذ استخدام الأدوات.
 
## أمثلة على استخدام الأدوات مع أطر عمل الوكلاء

فيما يلي أمثلة على كيفية تنفيذ نمط تصميم استخدام الأدوات باستخدام أطر عمل مختلفة للوكلاء:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> هو إطار عمل مفتوح المصدر للذكاء الاصطناعي يُستخدم لبناء وكلاء الذكاء الاصطناعي. ويبسط عملية استخدام استدعاء الدوال، إذ يتيح لك تعريف الأدوات بوصفها دوال Python باستخدام `@tool` مُزيّن. ويتولى إطار العمل إدارة تبادل الرسائل بين النموذج والرمز البرمجي. كما يتيح الوصول إلى أدوات جاهزة مثل File Search وCode Interpreter من خلال `FoundryChatClient`.

يوضّح الرسم البياني التالي عملية استدعاء الدوال باستخدام Microsoft Agent Framework:

![استدعاء الدوال](../../../translated_images/ar/functioncalling-diagram.a84006fc287f6014.webp)

في Microsoft Agent Framework، تُعرّف الأدوات بوصفها دوال مزينة. ويمكننا تحويل `get_current_time` الدالة التي استعرضناها سابقًا إلى أداة باستخدام `@tool` المُزيّن. وسيقوم إطار العمل تلقائيًا بتسلسل الدالة ومعلماتها، وإنشاء المخطط لإرساله إلى نموذج LLM.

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

ليس من الضروري أن تكون الأدوات دوالًا في الرمز البرمجي الخاص بك. فالخادم الذي يدعم Model Context Protocol ((MCP)، الذي تناولناه في [الدرس 11](../11-agentic-protocols/README.md)) ينشر أدواته مع مخططاتها، ويمكن لإطار العمل تحميلها بالطريقة نفسها التي يَسلسِل بها دالة مزينة. `MCPStreamableHTTPTool` يتصل بخادم من هذا النوع عبر HTTP، ويقرأ مخططات الأدوات، ثم يتيحها للنموذج إلى جانب أي أدوات محلية.

يستخدم المثال أدناه خادم البحث على الويب المستضاف بواسطة <a href="https://keenable.ai" target="_blank">Keenable</a>. استخدامه مجاني ولا يتطلب حسابًا أو مفتاح API (لكن عدد الطلبات محدود لكل عنوان IP)، لذا فإن بيانات الاعتماد الوحيدة التي تحتاجها هي بيانات اعتماد النموذج. وكما هو الحال مع أي أداة بعيدة، تُرسل الاستعلامات التي ينشئها النموذج إلى ذلك الخادم.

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

ينشر الخادم أداتين، `search_web_pages` و `fetch_page_content`. عندما يتطلب السؤال معلومات حديثة، يستدعي النموذج `search_web_pages`ويحصل على عناوين URL ومقتطفات نصية، ثم يصوغ إجابته استنادًا إليها، في دورة العمل نفسها المتّبعة في `get_current_time` المثال أعلاه.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) هي خدمة مُدارة وليست إطار عمل آخر للوكلاء. ويتوقف الأمر على موضع تشغيل الأداة: إذ تنفّذ Foundry الأدوات المستضافة مثل Code Interpreter، بينما يتعين على تطبيقك تنفيذ استدعاء الدالة المخصّصة وإرجاع نتيجتها. ويمكن للمحادثة الاحتفاظ بسجل التفاعلات بين الأدوار؛ ولا حاجة إلى واجهة برمجة التطبيقات التقليدية/لتشغيل سلسلة المحادثة.

تخيّل محلل مبيعات في Contoso. يمكن لدالة محلية استرجاع أرقام المبيعات المصرّح بها. ثم تستطيع أداة مستضافة تحليل هذه الأرقام دون تشغيل تعليمات برمجية أنشأها النموذج على محطة عمل المحلل.

![الخدمة الوكيلة قيد الاستخدام](../../../translated_images/ar/agent-service-in-action.34fb465c9a84659e.webp)

يعزل المثال التالي خطوة التحليل باستخدام أرقام اصطناعية. ويستدعي Responses API الخاص بالمشروع مباشرةً، دون إنشاء وكيل دائم. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) يتطلب نموذجًا ومنطقة مدعومين، وقد يترتب عليه رسم منفصل للحاوية. وهو **غير** مطلوب لدفتر ملاحظات الدرس.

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

من المخاوف الشائعة بشأن استعلامات SQL التي ينشئها نموذج LLM ديناميكيًا المخاطر الأمنية، ولا سيما احتمال حقن SQL أو تنفيذ إجراءات ضارة، مثل حذف قاعدة البيانات أو العبث بها. ورغم وجاهة هذه المخاوف، يمكن الحد منها بفاعلية عبر ضبط أذونات الوصول إلى قاعدة البيانات على النحو المناسب. وفي معظم قواعد البيانات، يتضمن ذلك تهيئة قاعدة البيانات لتكون للقراءة فقط. أما في خدمات قواعد البيانات مثل PostgreSQL أو Azure SQL، فينبغي منح التطبيق دور (SELECT) للقراءة فقط.

كما يعزز تشغيل التطبيق في بيئة آمنة الحماية. وفي المؤسسات، تُستخرج البيانات عادةً من الأنظمة التشغيلية وتُحوّل إلى قاعدة بيانات أو مستودع بيانات للقراءة فقط، ذي مخطط سهل الاستخدام. ويضمن هذا النهج أمان البيانات وتحسينها من حيث الأداء وإمكانية الوصول، فضلًا عن تقييد وصول التطبيق ليكون للقراءة فقط.

## أمثلة على التعليمات البرمجية

أكمل إعداد [دفتر ملاحظات Foundry](../00-course-setup/README.md#verify-your-setup). يستخدم دفتر ملاحظات Python دوال أدوات محلية، ولا يحتاج إلى خادم أدوات بعيد أو مفتاح API للنموذج.

- Python: [إطار عمل الوكلاء](./code_samples/04-python-agent-framework.ipynb)
- .NET: [إطار عمل الوكلاء](./code_samples/04-dotnet-agent-framework.md)

## لديك أسئلة أخرى عن أنماط تصميم استخدام الأدوات؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتواصل مع متعلمين آخرين، وحضور ساعات الاستقبال، والحصول على إجابات عن أسئلتك المتعلقة بوكلاء الذكاء الاصطناعي.

## موارد إضافية

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">ورشة عمل خدمة Azure AI Agents</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">ورشة عمل الوكلاء المتعددين لكاتب المحتوى الإبداعي في Contoso</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">نظرة عامة على Microsoft Agent Framework</a>

## اختبار هذا الوكيل اختبارًا أوليًا (اختياري)

بعد أن تتعلم نشر الوكلاء في [الدرس 16](../16-deploying-scalable-agents/README.md)، يمكنك إجراء اختبار أولي لوكيل هذا الدرس للتحقق من `TravelToolAgent` (هل ما زال يستدعي أدواته ويجيب؟) باستخدام [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). راجع [`tests/README.md`](../tests/README.md) للتعرّف على كيفية تشغيله.

## الدرس السابق

[فهم أنماط تصميم الوكلاء](../03-agentic-design-patterns/README.md)

## الدرس التالي

[RAG للوكيل](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->