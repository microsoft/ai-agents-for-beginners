[![چگونه عامل‌های هوش مصنوعی خوبی طراحی کنیم](../../../translated_images/fa/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(برای تماشای ویدیوی این درس، روی تصویر بالا کلیک کنید)_

# الگوی طراحی استفاده از ابزار

ابزارها جالب‌اند، زیرا به عامل‌های هوش مصنوعی امکان می‌دهند قابلیت‌های گسترده‌تری داشته باشند. به‌جای اینکه عامل فقط مجموعه‌ای محدود از کارها را بتواند انجام دهد، با افزودن یک ابزار می‌تواند طیف گسترده‌ای از کارها را انجام دهد. در این فصل، الگوی طراحی استفاده از ابزار را بررسی می‌کنیم؛ الگویی که توضیح می‌دهد عامل‌های هوش مصنوعی چگونه می‌توانند از ابزارهای مشخص برای رسیدن به هدف‌هایشان استفاده کنند.

## مقدمه

در این درس می‌خواهیم به پرسش‌های زیر پاسخ دهیم:

- الگوی طراحی استفاده از ابزار چیست؟
- این الگو را در چه مواردی می‌توان به کار برد؟
- چه عناصری/و اجزای سازنده‌ای برای پیاده‌سازی این الگوی طراحی لازم است؟
- برای ساخت عامل‌های هوش مصنوعی قابل‌اعتماد با الگوی طراحی استفاده از ابزار، چه نکات ویژه‌ای باید در نظر گرفت؟

## هدف‌های یادگیری

پس از پایان این درس، می‌توانید:

- الگوی طراحی استفاده از ابزار و هدف آن را تعریف کنید.
- مواردی را شناسایی کنید که الگوی طراحی استفاده از ابزار در آن‌ها کاربرد دارد.
- عناصر کلیدی لازم برای پیاده‌سازی این الگوی طراحی را درک کنید.
- ملاحظات لازم برای اطمینان از قابل‌اعتماد بودن عامل‌های هوش مصنوعی با استفاده از این الگوی طراحی را بشناسید.

## الگوی طراحی استفاده از ابزار چیست؟

الگوی طراحی **استفاده از ابزار** بر توانمندسازی LLMها برای تعامل با ابزارهای خارجی به‌منظور دستیابی به هدف‌های مشخص تمرکز دارد. ابزارها کدی هستند که یک عامل می‌تواند برای انجام کارها اجرا کند. ابزار می‌تواند تابعی ساده مانند ماشین‌حساب یا فراخوانی API یک سرویس شخص ثالث، مانند جست‌وجوی قیمت سهام یا پیش‌بینی آب‌وهوا، باشد. در زمینه عامل‌های هوش مصنوعی، ابزارها طوری طراحی شده‌اند که عامل‌ها در پاسخ به **فراخوانی‌های تابع تولیدشده توسط مدل**.

## این الگو را در چه مواردی می‌توان به کار برد؟

عامل‌های هوش مصنوعی می‌توانند از ابزارها برای انجام کارهای پیچیده، بازیابی اطلاعات یا تصمیم‌گیری استفاده کنند. الگوی طراحی استفاده از ابزار اغلب در موقعیت‌هایی به کار می‌رود که به تعامل پویا با سامانه‌های خارجی، مانند پایگاه‌های داده، سرویس‌های وب یا مفسرهای کد نیاز دارند. این قابلیت برای موارد کاربردی گوناگونی مفید است، از جمله:

- **بازیابی پویای اطلاعات:** عامل‌ها می‌توانند برای دریافت داده‌های به‌روز، از APIها یا پایگاه‌های داده خارجی پرس‌وجو کنند (برای مثال، پرس‌وجو از پایگاه داده SQLite برای تحلیل داده‌ها، دریافت قیمت سهام یا اطلاعات آب‌وهوا).
- **اجرا و تفسیر کد:** عامل‌ها می‌توانند برای حل مسائل ریاضی، تولید گزارش یا اجرای شبیه‌سازی، کد یا اسکریپت اجرا کنند.
- **خودکارسازی گردش کار:** خودکارسازی گردش‌کارهای تکراری یا چندمرحله‌ای با یکپارچه‌سازی ابزارهایی مانند زمان‌بندهای کار، سرویس‌های ایمیل یا خط لوله‌های داده.
- **پشتیبانی مشتری:** عامل‌ها می‌توانند برای رسیدگی به پرسش‌های کاربران با سامانه‌های CRM، پلتفرم‌های پیگیری درخواست یا پایگاه‌های دانش تعامل کنند.
- **تولید و ویرایش محتوا:** عامل‌ها می‌توانند برای کمک به کارهای تولید محتوا از ابزارهایی مانند دستور زبان‌سنج، خلاصه‌ساز متن یا ارزیاب ایمنی محتوا استفاده کنند.

## چه عناصری/و اجزای سازنده‌ای برای پیاده‌سازی الگوی طراحی استفاده از ابزار لازم است؟

این اجزای سازنده به عامل هوش مصنوعی امکان انجام طیف گسترده‌ای از کارها را می‌دهند. بیایید عناصر کلیدی لازم برای پیاده‌سازی الگوی طراحی استفاده از ابزار را بررسی کنیم:

- **تابع/طرحواره‌های ابزار**: تعریف‌های دقیق ابزارهای موجود، از جمله نام تابع، کاربرد، پارامترهای لازم و خروجی‌های مورد انتظار. این طرحواره‌ها به LLM کمک می‌کنند بفهمد چه ابزارهایی در دسترس‌اند و چگونه درخواست‌های معتبر بسازد.

- **منطق اجرای تابع**: تعیین می‌کند ابزارها بر اساس قصد کاربر و بافت گفتگو چگونه و چه زمانی فراخوانی شوند. این منطق ممکن است شامل ماژول‌های برنامه‌ریز، سازوکارهای مسیریابی یا جریان‌های شرطی باشد که استفاده از ابزار را به‌صورت پویا تعیین می‌کنند.

- **سامانه مدیریت پیام**: اجزایی که جریان گفتگو میان ورودی‌های کاربر، پاسخ‌های LLM، فراخوانی‌های ابزار و خروجی‌های ابزار را مدیریت می‌کنند.

- **چارچوب یکپارچه‌سازی ابزار**: زیرساختی که عامل را به ابزارهای گوناگون متصل می‌کند؛ خواه این ابزارها تابع‌های ساده باشند یا سرویس‌های خارجی پیچیده.

- **مدیریت خطا و اعتبارسنجی**: سازوکارهایی برای رسیدگی به خطاهای اجرای ابزار، اعتبارسنجی پارامترها و مدیریت پاسخ‌های غیرمنتظره.

- **مدیریت وضعیت**: بافت گفتگو، تعامل‌های پیشین با ابزارها و داده‌های ماندگار را پیگیری می‌کند تا در تعامل‌های چندنوبتی سازگاری حفظ شود.

در ادامه، بیایید با جزئیات بیشتری به/فراخوانی تابع و ابزار بپردازیم.
 
### فراخوانی تابع/و ابزار

فراخوانی تابع، روش اصلی برای توانمندسازی مدل‌های زبانی بزرگ (LLMها) جهت تعامل با ابزارهاست. اغلب می‌بینید که «تابع» و «ابزار» به‌جای یکدیگر به کار می‌روند، زیرا «توابع» (قطعه‌کدهای قابل استفاده مجدد) همان «ابزارهایی» هستند که عامل‌ها برای انجام کارها به کار می‌گیرند. برای آنکه کد یک تابع فراخوانی شود، LLM باید درخواست کاربر را با توضیحات تابع مقایسه کند. برای این کار، طرحواره‌ای شامل توضیحات همه توابع موجود به LLM فرستاده می‌شود. سپس LLM مناسب‌ترین تابع را برای کار انتخاب می‌کند و نام و آرگومان‌های آن را برمی‌گرداند. تابع انتخاب‌شده فراخوانی می‌شود و پاسخ آن به LLM فرستاده می‌شود تا از اطلاعات برای پاسخ به درخواست کاربر استفاده کند.

برای پیاده‌سازی فراخوانی تابع در عامل‌ها، توسعه‌دهندگان به موارد زیر نیاز دارند:

1. یک مدل LLM که از فراخوانی تابع پشتیبانی کند
2. طرحواره‌ای شامل توضیحات توابع
3. کد هر یک از توابع توصیف‌شده

برای توضیح این فرایند، از مثال دریافت زمان فعلی در یک شهر استفاده می‌کنیم:

1. **راه‌اندازی یک LLM که از فراخوانی تابع پشتیبانی می‌کند:**

    همه مدل‌ها از فراخوانی تابع پشتیبانی نمی‌کنند، بنابراین مهم است بررسی کنید LLM مورد استفاده‌تان از آن پشتیبانی کند.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> از فراخوانی تابع پشتیبانی می‌کند. می‌توانیم کار را با راه‌اندازی کلاینت OpenAI در برابر **Responses API** (پایدار `/openai/v1/` نقطه پایانی — بدون نیاز به `api_version` آغاز کنیم). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ایجاد طرحواره تابع**:

    در مرحله بعد، یک طرحواره JSON تعریف می‌کنیم که شامل نام تابع، توضیح کاری که تابع انجام می‌دهد و نام‌ها و توضیحات پارامترهای تابع است.
    سپس این طرحواره را همراه با درخواست کاربر برای یافتن زمان در سان‌فرانسیسکو به کلاینتی که پیش‌تر ساخته‌ایم می‌دهیم. نکته مهم این است که آنچه برگردانده می‌شود، **فراخوانی ابزار** است، **نه** پاسخ نهایی پرسش. همان‌طور که پیش‌تر گفته شد، LLM نام تابع انتخاب‌شده برای انجام کار و آرگومان‌هایی را که به آن داده می‌شوند برمی‌گرداند.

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
  
1. **کد تابع موردنیاز برای انجام کار:**

    اکنون که LLM تابعی را که باید اجرا شود انتخاب کرده است، باید کدی را پیاده‌سازی و اجرا کنیم که کار را انجام می‌دهد.
    می‌توانیم کد دریافت زمان فعلی را در Python پیاده‌سازی کنیم. همچنین باید کدی بنویسیم تا نام و آرگومان‌ها را از response_message استخراج کند و نتیجه نهایی را به دست آورد.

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

فراخوانی تابع هسته اصلی بیشتر، اگر نگوییم همه، طراحی‌های استفاده از ابزار در عامل‌هاست؛ بااین‌حال، پیاده‌سازی آن از ابتدا گاهی دشوار است.
همان‌طور که در [درس ۲](../../../02-explore-agentic-frameworks) آموختیم، چارچوب‌های عامل‌محور اجزای سازنده ازپیش‌آماده‌ای برای پیاده‌سازی استفاده از ابزار در اختیارمان می‌گذارند.
 
## نمونه‌هایی از استفاده از ابزار با چارچوب‌های عامل‌محور

در ادامه چند نمونه از پیاده‌سازی الگوی طراحی استفاده از ابزار با چارچوب‌های عامل‌محور مختلف آمده است:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> چارچوبی متن‌باز برای ساخت عامل‌های هوش مصنوعی است. این چارچوب با امکان تعریف ابزارها به‌صورت تابع‌های Python دارای تزئین‌گر، فرایند استفاده از فراخوانی تابع را ساده می‌کند. چارچوب، ارتباط رفت‌وبرگشتی میان مدل و کد شما را مدیریت می‌کند. همچنین از طریق `@tool` به ابزارهای ازپیش‌آماده‌ای مانند File Search و Code Interpreter دسترسی می‌دهد. `FoundryChatClient`.

نمودار زیر فرایند فراخوانی تابع با Microsoft Agent Framework را نشان می‌دهد:

![فراخوانی تابع](../../../translated_images/fa/functioncalling-diagram.a84006fc287f6014.webp)

در Microsoft Agent Framework، ابزارها به‌صورت تابع‌های دارای تزئین‌گر تعریف می‌شوند. می‌توانیم `get_current_time` تابعی را که پیش‌تر دیدیم، با استفاده از `@tool` به یک ابزار تبدیل کنیم. چارچوب به‌طور خودکار تابع و پارامترهای آن را سریال‌سازی می‌کند و طرحواره‌ای برای ارسال به LLM می‌سازد.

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

ابزارها لازم نیست تابع‌هایی در کد خودتان باشند. سروری که با پروتکل Model Context ((MCP؛ که در [درس ۱۱](../11-agentic-protocols/README.md)) بررسی شده) کار می‌کند، ابزارهایش را همراه با طرحواره‌های آن‌ها منتشر می‌کند و چارچوب می‌تواند آن‌ها را همان‌طور که یک تابع دارای تزئین‌گر را سریال‌سازی می‌کند، بارگیری کند. `MCPStreamableHTTPTool` از طریق HTTP به چنین سروری متصل می‌شود، طرحواره‌های ابزار را می‌خواند و آن‌ها را در کنار ابزارهای محلی در اختیار مدل قرار می‌دهد.

مثال زیر از سرور جست‌وجوی وبی استفاده می‌کند که میزبانی آن بر عهده <a href="https://keenable.ai" target="_blank">Keenable</a>است. استفاده از آن بدون حساب کاربری یا کلید API رایگان است (درخواست‌ها بر اساس IP محدودیت نرخ دارند)، بنابراین تنها اطلاعات اعتباری موردنیاز، اطلاعات مربوط به مدل شماست. مانند هر ابزار راه‌دور دیگری، پرس‌وجوهایی که مدل می‌نویسد به آن سرور فرستاده می‌شوند.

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

این سرور دو ابزار را منتشر می‌کند، `search_web_pages` و `fetch_page_content`. وقتی پرسشی به اطلاعات به‌روز نیاز دارد، مدل فراخوانی می‌کند `search_web_pages`، عنوان‌ها، نشانی‌های اینترنتی و گزیده‌های متنی را دریافت می‌کند و پاسخ خود را بر اساس آن‌ها می‌نویسد؛ این همان چرخه‌ای است که در `get_current_time` مثال بالا دیدیم.
  
### سرویس عامل Microsoft Foundry

[سرویس عامل Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) سرویسی مدیریت‌شده است، نه چارچوب عامل‌محور دیگری. محل اجرای ابزار اهمیت دارد: Foundry ابزارهای میزبانی‌شده‌ای مانند Code Interpreter را اجرا می‌کند؛ اما برنامه شما باید فراخوانی تابع سفارشی را اجرا کند و نتیجه‌اش را برگرداند. گفتگو می‌تواند سابقه را در نوبت‌های مختلف ذخیره کند؛ نیازی به API/اجرای رشته کلاسیک نیست.

تحلیل‌گر فروشی در Contoso را در نظر بگیرید. یک تابع محلی می‌تواند آمار فروش مجاز را بازیابی کند. سپس یک ابزار میزبانی‌شده می‌تواند آن آمار را تحلیل کند، بی‌آنکه کد تولیدشده توسط مدل روی ایستگاه کاری تحلیل‌گر اجرا شود.

![سرویس عامل در عمل](../../../translated_images/fa/agent-service-in-action.34fb465c9a84659e.webp)

مثال زیر مرحله تحلیل را با استفاده از ارقام ساختگی جداگانه نشان می‌دهد. این مثال مستقیماً Responses API پروژه را فراخوانی می‌کند و عامل ماندگاری ایجاد نمی‌کند. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) به مدل و منطقه پشتیبانی‌شده نیاز دارد و ممکن است هزینه جداگانه‌ای برای کانتینر داشته باشد. استفاده از آن **ضروری** نیست و در دفترچه این درس الزامی نیست.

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

## برای ساخت عامل‌های هوش مصنوعی قابل‌اعتماد با الگوی طراحی استفاده از ابزار، چه نکات ویژه‌ای باید در نظر گرفت؟

یکی از نگرانی‌های رایج درباره SQLای که LLMها به‌صورت پویا تولید می‌کنند، امنیت است؛ به‌ویژه خطر تزریق SQL یا اقدامات مخربی مانند حذف پایگاه داده یا دست‌کاری آن. این نگرانی‌ها معتبرند، اما با پیکربندی درست مجوزهای دسترسی به پایگاه داده می‌توان آن‌ها را به‌طور مؤثری کاهش داد. در بیشتر پایگاه‌های داده، این کار مستلزم تنظیم پایگاه داده به‌صورت فقط‌خواندنی است. برای سرویس‌های پایگاه داده‌ای مانند PostgreSQL یا Azure SQL، باید به برنامه نقشی فقط‌خواندنی از نوع (SELECT) اختصاص داده شود.

اجرای برنامه در محیطی امن، حفاظت را بیشتر می‌کند. در محیط‌های سازمانی، داده‌ها معمولاً از سامانه‌های عملیاتی استخراج و تبدیل می‌شوند و به پایگاه داده یا انبار داده‌ای فقط‌خواندنی با طرحواره‌ای کاربرپسند منتقل می‌شوند. این رویکرد تضمین می‌کند که داده‌ها امن و برای کارایی و دسترس‌پذیری بهینه باشند و برنامه دسترسی محدود و فقط‌خواندنی داشته باشد.

## کدهای نمونه

راه‌اندازی دفترچه یادداشت [Foundry](../00-course-setup/README.md#verify-your-setup)را کامل کنید. دفترچه یادداشت Python از تابع‌های ابزار محلی استفاده می‌کند و به سرور ابزار راه‌دور یا کلید API مدل نیاز ندارد.

- Python: [چارچوب عامل](./code_samples/04-python-agent-framework.ipynb)
- .NET: [چارچوب عامل](./code_samples/04-dotnet-agent-framework.md)

## سؤال بیشتری درباره الگوهای طراحی استفاده از ابزار دارید؟

به [Discord مایکروسافت Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با یادگیرندگان دیگر آشنا شوید، در ساعات پرسش‌وپاسخ شرکت کنید و پاسخ پرسش‌هایتان درباره عامل‌های هوش مصنوعی را دریافت کنید.

## منابع بیشتر

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">کارگاه سرویس عامل‌های Azure AI</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">کارگاه چندعاملی نویسنده خلاق Contoso</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">مروری بر Microsoft Agent Framework</a>

## آزمون دود عاملیت (اختیاری)

پس از آنکه در [درس ۱۶](../16-deploying-scalable-agents/README.md)یاد گرفتید عامل‌ها را مستقر کنید، می‌توانید این درس را با یک آزمون دود بررسی کنید: `TravelToolAgent` (آیا هنوز ابزارهایش را فراخوانی می‌کند و پاسخ می‌دهد؟) با [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)انجام دهید. برای آشنایی با نحوه اجرای آن، ببینید [`tests/README.md`](../tests/README.md) .

## درس پیشین

[آشنایی با الگوهای طراحی عامل‌محور](../03-agentic-design-patterns/README.md)

## درس بعدی

[RAG عامل‌محور](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->