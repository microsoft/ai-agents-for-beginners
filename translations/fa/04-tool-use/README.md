[![چگونه عامل‌های هوش مصنوعی خوبی طراحی کنیم](../../../translated_images/fa/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(برای تماشای ویدئوی این درس، روی تصویر بالا کلیک کنید)_

# الگوی طراحی استفاده از ابزار

ابزارها جالب‌اند، زیرا به عامل‌های هوش مصنوعی امکان می‌دهند طیف گسترده‌تری از قابلیت‌ها را داشته باشند. به‌جای اینکه عامل مجموعه‌ای محدود از کنش‌هایی را داشته باشد که می‌تواند انجام دهد، با افزودن یک ابزار، اکنون می‌تواند طیف گسترده‌ای از کنش‌ها را انجام دهد. در این فصل، الگوی طراحی استفاده از ابزار را بررسی می‌کنیم که توضیح می‌دهد عامل‌های هوش مصنوعی چگونه می‌توانند برای دستیابی به اهداف خود از ابزارهای خاص استفاده کنند.

## مقدمه

در این درس می‌خواهیم به پرسش‌های زیر پاسخ دهیم:

- الگوی طراحی استفاده از ابزار چیست؟
- این الگو را در چه مواردی می‌توان به کار برد؟
- چه عناصری/بلوک‌های سازنده برای پیاده‌سازی الگوی طراحی لازم‌اند؟
- برای استفاده از الگوی طراحی استفاده از ابزار جهت ساخت عامل‌های هوش مصنوعی قابل‌اعتماد، چه ملاحظات ویژه‌ای وجود دارد؟

## اهداف یادگیری

پس از تکمیل این درس، می‌توانید:

- الگوی طراحی استفاده از ابزار و هدف آن را تعریف کنید.
- موارد کاربرد الگوی طراحی استفاده از ابزار را شناسایی کنید.
- عناصر اصلی لازم برای پیاده‌سازی الگوی طراحی را درک کنید.
- ملاحظات لازم برای اطمینان از قابل‌اعتماد بودن عامل‌های هوش مصنوعیِ به‌کارگیرندهٔ این الگو را بشناسید.

## الگوی طراحی استفاده از ابزار چیست؟

الگوی **طراحی استفاده از ابزار** بر توانمندسازی LLMها برای تعامل با ابزارهای بیرونی به‌منظور دستیابی به اهداف مشخص تمرکز دارد. ابزارها کدی هستند که عامل می‌تواند برای انجام کنش‌ها اجرا کند. ابزار می‌تواند تابعی ساده مانند ماشین‌حساب یا فراخوانی API یک سرویس شخص ثالث، مانند جست‌وجوی قیمت سهام یا پیش‌بینی آب‌وهوا، باشد. در بستر عامل‌های هوش مصنوعی، ابزارها طوری طراحی شده‌اند که عامل‌ها در پاسخ به **فراخوانی‌های تابعِ تولیدشده توسط مدل**.

## این الگو را در چه مواردی می‌توان به کار برد؟

عامل‌های هوش مصنوعی می‌توانند از ابزارها برای انجام کارهای پیچیده، بازیابی اطلاعات یا تصمیم‌گیری استفاده کنند. الگوی طراحی استفاده از ابزار اغلب در موقعیت‌هایی به کار می‌رود که به تعامل پویا با سامانه‌های بیرونی، مانند پایگاه‌های داده، سرویس‌های وب یا مفسرهای کد نیاز دارند. این قابلیت برای کاربردهای گوناگونی مفید است، از جمله:

- **بازیابی پویای اطلاعات:** عامل‌ها می‌توانند برای دریافت داده‌های به‌روز، از APIها یا پایگاه‌های دادهٔ بیرونی پرس‌وجو کنند (برای مثال، پرس‌وجو از پایگاه دادهٔ SQLite برای تحلیل داده، دریافت قیمت سهام یا اطلاعات آب‌وهوا).
- **اجرای کد و تفسیر آن:** عامل‌ها می‌توانند برای حل مسائل ریاضی، تولید گزارش یا اجرای شبیه‌سازی، کد یا اسکریپت اجرا کنند.
- **خودکارسازی گردش‌کار:** خودکارسازی گردش‌کارهای تکراری یا چندمرحله‌ای با یکپارچه‌سازی ابزارهایی مانند زمان‌بندهای کار، سرویس‌های ایمیل یا خطوط لولهٔ داده.
- **پشتیبانی مشتری:** عامل‌ها می‌توانند برای رسیدگی به پرسش‌های کاربران با سامانه‌های CRM، پلتفرم‌های ثبت و پیگیری درخواست‌ها یا پایگاه‌های دانش تعامل کنند.
- **تولید و ویرایش محتوا:** عامل‌ها می‌توانند برای کمک به کارهای تولید محتوا، از ابزارهایی مانند بررسی‌کننده‌های دستور زبان، خلاصه‌سازهای متن یا ارزیاب‌های ایمنی محتوا استفاده کنند.

## چه عناصری/بلوک‌های سازنده برای پیاده‌سازی الگوی طراحی استفاده از ابزار لازم‌اند؟

این بلوک‌های سازنده به عامل هوش مصنوعی امکان می‌دهند طیف گسترده‌ای از کارها را انجام دهد. بیایید عناصر اصلی لازم برای پیاده‌سازی الگوی طراحی استفاده از ابزار را بررسی کنیم:

- **تعریف‌های/شِمای ابزارها**: تعریف‌های دقیق ابزارهای موجود، شامل نام تابع، هدف، پارامترهای ضروری و خروجی‌های مورد انتظار. این شِماها به LLM امکان می‌دهند بفهمد چه ابزارهایی در دسترس‌اند و چگونه درخواست‌های معتبر بسازد.

- **منطق اجرای تابع**: تعیین می‌کند ابزارها بر اساس نیت کاربر و بافت مکالمه چگونه و چه زمانی فراخوانی شوند. این منطق می‌تواند شامل ماژول‌های برنامه‌ریز، سازوکارهای مسیریابی یا جریان‌های شرطی باشد که نحوهٔ استفاده از ابزار را به‌صورت پویا تعیین می‌کنند.

- **سامانهٔ مدیریت پیام**: اجزایی که جریان مکالمه میان ورودی‌های کاربر، پاسخ‌های LLM، فراخوانی ابزارها و خروجی‌های ابزار را مدیریت می‌کنند.

- **چارچوب یکپارچه‌سازی ابزار**: زیرساختی که عامل را به ابزارهای گوناگون، چه توابع ساده و چه سرویس‌های پیچیدهٔ بیرونی، متصل می‌کند.

- **مدیریت خطا و اعتبارسنجی**: سازوکارهایی برای رسیدگی به شکست در اجرای ابزار، اعتبارسنجی پارامترها و مدیریت پاسخ‌های غیرمنتظره.

- **مدیریت وضعیت**: بافت مکالمه، تعامل‌های پیشین با ابزارها و داده‌های پایدار را پیگیری می‌کند تا در تعامل‌های چندمرحله‌ای سازگاری حفظ شود.

در ادامه، بیایید جزئیات/فراخوانی تابع و ابزار را بررسی کنیم.
 
### فراخوانی تابع/و ابزار

فراخوانی تابع روش اصلی ما برای توانمندسازی مدل‌های زبانی بزرگ (LLMها) جهت تعامل با ابزارهاست. اغلب می‌بینید که «تابع» و «ابزار» به‌جای یکدیگر به کار می‌روند، زیرا «توابع» (بلوک‌های کدِ قابل‌بازتوجه) «ابزارهایی» هستند که عامل‌ها برای انجام کارها از آن‌ها استفاده می‌کنند. برای اجرای کد یک تابع، LLM باید درخواست کاربر را با توضیحات تابع مقایسه کند. برای این کار، شِمایی شامل توضیحات همهٔ توابع موجود به LLM فرستاده می‌شود. سپس LLM مناسب‌ترین تابع را برای کار انتخاب می‌کند و نام و آرگومان‌های آن را برمی‌گرداند. تابع انتخاب‌شده فراخوانی می‌شود و پاسخ آن به LLM بازگردانده می‌شود؛ LLM نیز از این اطلاعات برای پاسخ به درخواست کاربر استفاده می‌کند.

برای پیاده‌سازی فراخوانی تابع در عامل‌ها، توسعه‌دهندگان به موارد زیر نیاز دارند:

1. یک مدل LLM که از فراخوانی تابع پشتیبانی کند
2. یک شِما شامل توضیحات توابع
3. کد هر یک از توابع توضیح‌داده‌شده

برای روشن شدن موضوع، مثالی از به‌دست‌آوردن زمان فعلی در یک شهر را بررسی کنیم:

1. **راه‌اندازی یک LLM که از فراخوانی تابع پشتیبانی می‌کند:**

    همهٔ مدل‌ها از فراخوانی تابع پشتیبانی نمی‌کنند؛ بنابراین مهم است بررسی کنید LLM مورد استفاده‌تان از آن پشتیبانی می‌کند یا نه.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> از فراخوانی تابع پشتیبانی می‌کند. می‌توانیم با راه‌اندازی کلاینت OpenAI برای Azure OpenAI **Responses API** (پایدار `/openai/v1/` نقطهٔ پایانی — بدون نیاز به `api_version` هست). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ساخت شِمای تابع**:

    در مرحلهٔ بعد، یک شِمای JSON تعریف می‌کنیم که شامل نام تابع، توضیح کاری که تابع انجام می‌دهد و نام‌ها و توضیحات پارامترهای تابع است.
    سپس این شِما را همراه با درخواست کاربر برای یافتن زمان در سان‌فرانسیسکو به کلاینتی می‌دهیم که پیش‌تر ساخته‌ایم. نکتهٔ مهم این است که چیزی که برگردانده می‌شود، **فراخوانی ابزار** است، **نه** پاسخ نهایی پرسش. همان‌طور که پیش‌تر اشاره شد، LLM نام تابعی را که برای کار انتخاب کرده و آرگومان‌هایی را که به آن داده می‌شوند برمی‌گرداند.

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
  
1. **کد تابع لازم برای انجام کار:**

    اکنون که LLM انتخاب کرده کدام تابع باید اجرا شود، باید کدی را که کار را انجام می‌دهد پیاده‌سازی و اجرا کنیم.
    می‌توانیم کد به‌دست‌آوردن زمان فعلی را با Python پیاده‌سازی کنیم. همچنین باید کدی بنویسیم تا نام و آرگومان‌ها را از response_message برای به‌دست‌آوردن نتیجهٔ نهایی.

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

فراخوانی تابع در قلب بیشتر، اگر نگوییم همهٔ، طرح‌های استفاده از ابزار در عامل‌ها قرار دارد؛ بااین‌حال، پیاده‌سازی آن از ابتدا گاهی می‌تواند دشوار باشد.
همان‌طور که در [درس ۲](../../../02-explore-agentic-frameworks) آموختیم، چارچوب‌های عامل‌محور بلوک‌های سازندهٔ ازپیش‌آماده‌ای برای پیاده‌سازی استفاده از ابزار در اختیارمان می‌گذارند.
 
## نمونه‌هایی از استفاده از ابزار با چارچوب‌های عامل‌محور

در اینجا چند نمونه از پیاده‌سازی الگوی طراحی استفاده از ابزار با چارچوب‌های عامل‌محور مختلف آمده است:

### چارچوب عامل Microsoft

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">چارچوب عامل Microsoft</a> چارچوبی متن‌باز برای ساخت عامل‌های هوش مصنوعی است. این چارچوب با امکان تعریف ابزارها به‌صورت توابع Python با استفاده از `@tool` ، فرایند فراخوانی تابع را ساده می‌کند. چارچوب، ارتباط رفت‌وبرگشتی میان مدل و کد شما را مدیریت می‌کند. همچنین از طریق `FoundryChatClient`.

نمودار زیر فرایند فراخوانی تابع با چارچوب عامل Microsoft را نشان می‌دهد:

![فراخوانی تابع](../../../translated_images/fa/functioncalling-diagram.a84006fc287f6014.webp)

در چارچوب عامل Microsoft، ابزارها به‌صورت توابع تزئین‌شده تعریف می‌شوند. می‌توانیم `get_current_time` تابعی را که پیش‌تر دیدیم با استفاده از `@tool` به ابزار تبدیل کنیم. چارچوب به‌طور خودکار تابع و پارامترهای آن را سریال‌سازی می‌کند و شِمایی می‌سازد تا به LLM فرستاده شود.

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

#### ابزارهای یک سرور MCP

ابزارها لزوماً نباید تابع‌هایی در کد خودتان باشند. سروری که با پروتکل Model Context ((MCP، که در [درس ۱۱](../11-agentic-protocols/README.md)) بررسی شده) کار می‌کند، ابزارهای خود را همراه با شِماهایشان منتشر می‌کند و چارچوب می‌تواند آن‌ها را همان‌طور که یک تابع تزئین‌شده را سریال‌سازی می‌کند، بارگیری کند. `MCPStreamableHTTPTool` از طریق HTTP به چنین سروری متصل می‌شود، شِماهای ابزار را می‌خواند و آن‌ها را در کنار ابزارهای محلی به مدل ارائه می‌کند.

مثال زیر از سرور جست‌وجوی وبی استفاده می‌کند که توسط <a href="https://keenable.ai" target="_blank">Keenable</a>میزبانی می‌شود. استفاده از آن بدون حساب کاربری یا کلید API رایگان است (درخواست‌ها بر اساس IP محدود می‌شوند)؛ بنابراین تنها اطلاعات اعتباری موردنیاز، اطلاعات مربوط به مدل شماست. مانند هر ابزار راه دور دیگری، پرس‌وجوهایی که مدل می‌نویسد به آن سرور فرستاده می‌شوند.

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

این سرور دو ابزار منتشر می‌کند، `search_web_pages` و `fetch_page_content`. هنگامی که پرسشی به اطلاعات روز نیاز دارد، مدل فراخوانی می‌کند `search_web_pages`، عنوان‌ها، URLها و گزیده‌های متنی را دریافت می‌کند و بر اساس آن‌ها پاسخ خود را می‌نویسد؛ همان چرخه‌ای که در `get_current_time` مثال بالا دیدیم.
  
### سرویس عامل Microsoft Foundry

[سرویس عامل Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) یک سرویس مدیریت‌شده است، نه چارچوب عامل دومی. محل اجرای ابزار اهمیت دارد: Foundry ابزارهای میزبانی‌شده مانند Code Interpreter را اجرا می‌کند، درحالی‌که برنامهٔ شما باید فراخوانی تابع سفارشی را اجرا کند و نتیجهٔ آن را بازگرداند. مکالمه می‌تواند تاریخچه را در طول نوبت‌ها ذخیره کند؛ API کلاسیکِ thread/run لازم نیست.

یک تحلیل‌گر فروش در Contoso را تصور کنید. یک تابع محلی می‌تواند ارقام فروشِ مجاز را بازیابی کند. سپس یک ابزار میزبانی‌شده می‌تواند آن ارقام را تحلیل کند، بدون آنکه کد تولیدشده توسط مدل روی رایانهٔ کاری تحلیل‌گر اجرا شود.

![سرویس عامل در عمل](../../../translated_images/fa/agent-service-in-action.34fb465c9a84659e.webp)

مثال زیر مرحلهٔ تحلیل را با استفاده از ارقام ساختگی جداگانه نشان می‌دهد. این مثال مستقیماً Responses API پروژه را فراخوانی می‌کند و عامل پایداری نمی‌سازد. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) به مدل و منطقهٔ پشتیبانی‌شده نیاز دارد و ممکن است هزینهٔ جداگانهٔ کانتینر داشته باشد. این ابزار **لازم** نیست تا دفترچهٔ یادداشت درس را اجرا کنید.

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

## برای استفاده از الگوی طراحی استفاده از ابزار جهت ساخت عامل‌های هوش مصنوعی قابل‌اعتماد، چه ملاحظات ویژه‌ای وجود دارد؟

یکی از نگرانی‌های رایج دربارهٔ SQLای که LLMها به‌صورت پویا تولید می‌کنند، امنیت است؛ به‌ویژه خطر تزریق SQL یا کنش‌های مخربی مانند حذف یا دست‌کاری پایگاه داده. هرچند این نگرانی‌ها بجا هستند، می‌توان با پیکربندی درست مجوزهای دسترسی به پایگاه داده، آن‌ها را به‌طور مؤثری کاهش داد. برای بیشتر پایگاه‌های داده، این کار مستلزم پیکربندی پایگاه داده به‌صورت فقط‌خواندنی است. در سرویس‌های پایگاه داده‌ای مانند PostgreSQL یا Azure SQL، باید به برنامه یک نقش فقط‌خواندنی (SELECT) اختصاص داده شود.

اجرای برنامه در محیطی امن، محافظت را بیشتر می‌کند. در سناریوهای سازمانی، داده‌ها معمولاً از سامانه‌های عملیاتی استخراج و تبدیل می‌شوند و در پایگاه داده یا انبار داده‌ای فقط‌خواندنی با شِمای کاربرپسند قرار می‌گیرند. این رویکرد تضمین می‌کند که داده‌ها امن و برای عملکرد و دسترس‌پذیری بهینه باشند و برنامه دسترسی محدود و فقط‌خواندنی داشته باشد.

## نمونه‌کدها

راه‌اندازی دفترچهٔ یادداشت [Foundry](../00-course-setup/README.md#verify-your-setup)را کامل کنید. دفترچهٔ یادداشت Python از توابع ابزار محلی استفاده می‌کند و به سرور ابزار راه دور یا کلید API مدل نیاز ندارد.

- Python: [چارچوب عامل](./code_samples/04-python-agent-framework.ipynb)
- .NET: [چارچوب عامل](./code_samples/04-dotnet-agent-framework.md)

## دربارهٔ الگوهای طراحی استفاده از ابزار پرسش بیشتری دارید؟

به [Discord مربوط به Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگر یادگیرندگان آشنا شوید، در ساعات پرسش‌وپاسخ شرکت کنید و پاسخ پرسش‌های خود را دربارهٔ عامل‌های هوش مصنوعی دریافت کنید.

## منابع بیشتر

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">کارگاه سرویس عامل‌های Azure AI</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">کارگاه چندعاملی نویسندهٔ خلاق Contoso</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">مروری بر چارچوب عامل Microsoft</a>

## آزمون سریع این عامل (اختیاری)

پس از آموختن نحوهٔ استقرار عامل‌ها در [درس ۱۶](../16-deploying-scalable-agents/README.md)، می‌توانید این درس را با یک آزمون سریع بررسی کنید: آیا هنوز ابزارهایش را فراخوانی می‌کند و پاسخ می‌دهد؟ این کار را با `TravelToolAgent` (آیا هنوز ابزارهایش را فراخوانی می‌کند و پاسخ می‌دهد؟) انجام دهید [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)؛ برای آگاهی از نحوهٔ اجرای آن، ببینید [`tests/README.md`](../tests/README.md) راهنمای اجرای آن.

## درس قبلی

[درک الگوهای طراحی عامل‌محور](../03-agentic-design-patterns/README.md)

## درس بعدی

[RAG عامل‌محور](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->