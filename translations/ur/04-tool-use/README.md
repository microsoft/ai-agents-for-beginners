[![اچھے AI ایجنٹس کیسے ڈیزائن کریں](../../../translated_images/ur/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر کی تصویر پر کلک کریں)_

# ٹول کے استعمال کا ڈیزائن پیٹرن

ٹولز دلچسپ ہیں کیونکہ یہ AI ایجنٹس کو زیادہ وسیع صلاحیتیں فراہم کرتے ہیں۔ ایجنٹ کے لیے دستیاب محدود کارروائیوں کے بجائے، ٹول شامل کرنے سے ایجنٹ اب طرح طرح کے کام کر سکتا ہے۔ اس باب میں ہم ٹول کے استعمال کا ڈیزائن پیٹرن دیکھیں گے، جو بتاتا ہے کہ AI ایجنٹس اپنے مقاصد حاصل کرنے کے لیے مخصوص ٹولز کیسے استعمال کر سکتے ہیں۔

## تعارف

اس سبق میں ہم درج ذیل سوالات کے جواب تلاش کریں گے:

- ٹول کے استعمال کا ڈیزائن پیٹرن کیا ہے؟
- اسے کن استعمال کے حالات میں لاگو کیا جا سکتا ہے؟
- کون سے عناصر/اس ڈیزائن پیٹرن کو نافذ کرنے کے لیے درکار بنیادی اجزا ہیں؟
- قابلِ اعتماد AI ایجنٹس بنانے کے لیے ٹول کے استعمال کا ڈیزائن پیٹرن اپناتے وقت کن خاص باتوں کا خیال رکھنا چاہیے؟

## سیکھنے کے اہداف

یہ سبق مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- ٹول کے استعمال کے ڈیزائن پیٹرن اور اس کے مقصد کی وضاحت کریں۔
- ایسے استعمال کے حالات کی نشاندہی کریں جہاں ٹول کے استعمال کا ڈیزائن پیٹرن موزوں ہو۔
- ڈیزائن پیٹرن کو نافذ کرنے کے لیے درکار اہم عناصر سمجھیں۔
- اس ڈیزائن پیٹرن کو استعمال کرنے والے AI ایجنٹس کی قابلِ اعتماد ہونے کو یقینی بنانے کے نکات پہچانیں۔

## ٹول کے استعمال کا ڈیزائن پیٹرن کیا ہے؟

یہ **ٹول کے استعمال کا ڈیزائن پیٹرن** مخصوص مقاصد حاصل کرنے کے لیے LLMs کو بیرونی ٹولز کے ساتھ تعامل کرنے کی صلاحیت فراہم کرنے پر مرکوز ہے۔ ٹولز ایسا کوڈ ہوتے ہیں جنہیں ایجنٹ کارروائیاں انجام دینے کے لیے چلا سکتا ہے۔ ٹول ایک سادہ فنکشن، مثلاً کیلکولیٹر، یا کسی تیسرے فریق کی سروس کو API کال، مثلاً اسٹاک کی قیمت معلوم کرنے یا موسم کی پیش گوئی کرنے کی سروس، ہو سکتا ہے۔ AI ایجنٹس کے تناظر میں، ٹولز کو ایجنٹس کے ذریعے **ماڈل کے تیار کردہ فنکشن کالز**.

## اسے کن استعمال کے حالات میں لاگو کیا جا سکتا ہے؟

AI ایجنٹس پیچیدہ کام مکمل کرنے، معلومات حاصل کرنے یا فیصلے کرنے کے لیے ٹولز استعمال کر سکتے ہیں۔ ٹول کے استعمال کا ڈیزائن پیٹرن اکثر ایسے حالات میں اپنایا جاتا ہے جن میں بیرونی نظاموں، مثلاً ڈیٹابیسز، ویب سروسز یا کوڈ انٹرپریٹرز کے ساتھ متحرک تعامل درکار ہو۔ یہ صلاحیت کئی مختلف استعمال کے حالات میں کارآمد ہے، مثلاً:

- **متحرک معلومات کا حصول:** ایجنٹس تازہ ترین ڈیٹا حاصل کرنے کے لیے بیرونی APIs یا ڈیٹابیسز سے معلومات پوچھ سکتے ہیں (مثلاً، ڈیٹا کے تجزیے کے لیے SQLite ڈیٹابیس سے معلومات حاصل کرنا، اسٹاک کی قیمتیں یا موسم کی معلومات لینا).
- **کوڈ پر عمل درآمد اور تشریح:** ایجنٹس ریاضی کے مسائل حل کرنے، رپورٹس بنانے یا سیمولیشنز انجام دینے کے لیے کوڈ یا اسکرپٹس چلا سکتے ہیں۔
- **ورک فلو کی خودکاری:** ٹاسک شیڈیولرز، ای میل سروسز یا ڈیٹا پائپ لائنز جیسے ٹولز کو مربوط کرکے بار بار کیے جانے والے یا کئی مراحل پر مشتمل ورک فلو خودکار بنانا۔
- **کسٹمر سپورٹ:** ایجنٹس صارفین کے سوالات حل کرنے کے لیے CRM نظاموں، ٹکٹنگ پلیٹ فارمز یا معلوماتی ذخائر سے تعامل کر سکتے ہیں۔
- **مواد کی تخلیق اور تدوین:** ایجنٹس مواد کی تخلیق میں مدد دینے کے لیے گرامر چیکرز، متن کے خلاصہ ساز یا مواد کی حفاظت جانچنے والے ٹولز استعمال کر سکتے ہیں۔

## کون سے عناصر/ٹول کے استعمال کا ڈیزائن پیٹرن نافذ کرنے کے لیے درکار بنیادی اجزا ہیں؟

یہ بنیادی اجزا AI ایجنٹ کو مختلف نوعیت کے کام انجام دینے کے قابل بناتے ہیں۔ آئیے ٹول کے استعمال کا ڈیزائن پیٹرن نافذ کرنے کے لیے درکار اہم عناصر دیکھتے ہیں:

- **فنکشن/اسکیماز**: دستیاب ٹولز کی مفصل تعریفیں، جن میں فنکشن کا نام، مقصد، لازمی پیرامیٹرز اور متوقع نتائج شامل ہیں۔ یہ اسکیماز LLM کو یہ سمجھنے میں مدد دیتے ہیں کہ کون سے ٹولز دستیاب ہیں اور درست درخواستیں کیسے بنائی جائیں۔

- **فنکشن پر عمل درآمد کا منطق**: یہ طے کرتا ہے کہ صارف کے ارادے اور گفتگو کے سیاق و سباق کے مطابق ٹولز کیسے اور کب چلائے جائیں۔ اس میں پلانر ماڈیولز، روٹنگ کے طریقے یا مشروط عمل کے سلسلے شامل ہو سکتے ہیں، جو ضرورت کے مطابق ٹول کے استعمال کا تعین کرتے ہیں۔

- **پیغامات سنبھالنے کا نظام**: وہ اجزا جو صارف کے ان پٹس، LLM کے جوابات، ٹول کالز اور ٹول کے نتائج کے درمیان گفتگو کے بہاؤ کو منظم کرتے ہیں۔

- **ٹول انٹیگریشن فریم ورک**: وہ بنیادی ڈھانچہ جو ایجنٹ کو مختلف ٹولز سے جوڑتا ہے، چاہے وہ سادہ فنکشنز ہوں یا پیچیدہ بیرونی سروسز۔

- **خرابیوں کا نظم اور توثیق**: ٹول پر عمل درآمد میں ناکامیوں سے نمٹنے، پیرامیٹرز کی توثیق کرنے اور غیر متوقع جوابات کا انتظام کرنے کے طریقے۔

- **اسٹیٹ مینجمنٹ**: متعدد مراحل پر مشتمل تعاملات میں تسلسل یقینی بنانے کے لیے گفتگو کا سیاق و سباق، ٹول کے ساتھ سابقہ تعاملات اور مستقل ڈیٹا محفوظ رکھتا ہے۔

اگلا، آئیے فنکشن/ٹول کالنگ کو مزید تفصیل سے دیکھتے ہیں۔
 
### فنکشن/ٹول کالنگ

فنکشن کالنگ وہ بنیادی طریقہ ہے جس سے ہم بڑے زبان کے ماڈلز (LLMs) کو ٹولز کے ساتھ تعامل کرنے کے قابل بناتے ہیں۔ آپ اکثر 'فنکشن' اور 'ٹول' کے الفاظ ایک دوسرے کے متبادل کے طور پر استعمال ہوتے دیکھیں گے، کیونکہ 'فنکشنز' (دوبارہ استعمال کے قابل کوڈ کے بلاکس) وہ 'ٹولز' ہیں جنہیں ایجنٹس کام انجام دینے کے لیے استعمال کرتے ہیں۔ کسی فنکشن کا کوڈ چلانے کے لیے، LLM کو صارف کی درخواست کا موازنہ فنکشن کی وضاحت سے کرنا ہوتا ہے۔ اس کے لیے تمام دستیاب فنکشنز کی وضاحتوں پر مشتمل ایک اسکیما LLM کو بھیجا جاتا ہے۔ پھر LLM کام کے لیے موزوں ترین فنکشن منتخب کرکے اس کا نام اور آرگیومنٹس واپس کرتا ہے۔ منتخب فنکشن چلایا جاتا ہے، اس کا جواب LLM کو واپس بھیجا جاتا ہے، اور LLM اس معلومات کو صارف کی درخواست کا جواب دینے کے لیے استعمال کرتا ہے۔

ایجنٹس کے لیے فنکشن کالنگ نافذ کرنے کے واسطے، ڈویلپرز کو یہ چیزیں درکار ہوں گی:

1. فنکشن کالنگ کی معاونت کرنے والا ایک LLM ماڈل
2. فنکشن کی وضاحتوں پر مشتمل ایک اسکیما
3. بیان کردہ ہر فنکشن کا کوڈ

آئیے کسی شہر میں موجودہ وقت معلوم کرنے کی مثال سے وضاحت کرتے ہیں:

1. **فنکشن کالنگ کی معاونت کرنے والا LLM شروع کریں:**

    تمام ماڈلز فنکشن کالنگ کی معاونت نہیں کرتے، اس لیے یہ جانچنا ضروری ہے کہ آپ جو LLM استعمال کر رہے ہیں وہ اس کی معاونت کرتا ہے۔     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> فنکشن کالنگ کی معاونت کرتا ہے۔ ہم Azure OpenAI کے خلاف OpenAI کلائنٹ شروع کر سکتے ہیں **Responses API** (مستحکم `/openai/v1/` اینڈپوائنٹ — کسی `api_version` کی ضرورت نہیں). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **فنکشن اسکیما بنائیں**:

    اگلا، ہم ایک JSON اسکیما متعین کریں گے جس میں فنکشن کا نام، اس کے کام کی وضاحت، اور فنکشن کے پیرامیٹرز کے نام اور وضاحتیں شامل ہوں گی۔
    اس کے بعد ہم یہ اسکیما پہلے بنائے گئے کلائنٹ کو دیں گے، ساتھ ہی سان فرانسسکو میں وقت معلوم کرنے کے لیے صارف کی درخواست بھی۔ یہ بات اہم ہے کہ واپس کیا جاتا ہے **ٹول کال** ، **نہ کہ** سوال کا حتمی جواب۔ جیسا کہ پہلے بتایا گیا، LLM اس فنکشن کا نام واپس کرتا ہے جسے اس نے کام کے لیے منتخب کیا ہے، اور وہ آرگیومنٹس بھی جو اسے دیے جائیں گے۔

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
  
1. **کام انجام دینے کے لیے درکار فنکشن کا کوڈ:**

    اب جبکہ LLM نے منتخب کر لیا ہے کہ کون سا فنکشن چلانا ہے، تو کام انجام دینے والا کوڈ نافذ کرکے چلانا ہوگا۔
    ہم Python میں موجودہ وقت معلوم کرنے کا کوڈ نافذ کر سکتے ہیں۔ ہمیں response_message سے نام اور آرگیومنٹس نکالنے کا کوڈ بھی لکھنا ہوگا تاکہ حتمی نتیجہ حاصل کیا جا سکے۔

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

فنکشن کالنگ ایجنٹس کے ٹول استعمال کے زیادہ تر، اگر سبھی نہیں، ڈیزائنز کا بنیادی حصہ ہے، تاہم اسے ابتدا سے نافذ کرنا بعض اوقات مشکل ہو سکتا ہے۔
جیسا کہ ہم نے [سبق 2](../../../02-explore-agentic-frameworks) میں سیکھا، ایجنٹک فریم ورکس ٹولز کے استعمال کو نافذ کرنے کے لیے پہلے سے تیار بنیادی اجزا فراہم کرتے ہیں۔
 
## ایجنٹک فریم ورکس کے ساتھ ٹول کے استعمال کی مثالیں

یہاں مختلف ایجنٹک فریم ورکس کے ذریعے ٹول کے استعمال کا ڈیزائن پیٹرن نافذ کرنے کی چند مثالیں ہیں:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI ایجنٹس بنانے کے لیے ایک اوپن سورس AI فریم ورک ہے۔ یہ آپ کو Python فنکشنز کے طور پر ٹولز متعین کرنے کی سہولت دے کر فنکشن کالنگ کے عمل کو آسان بناتا ہے، جن پر `@tool` ڈیکوریٹر ہوتا ہے۔ یہ فریم ورک ماڈل اور آپ کے کوڈ کے درمیان پیغامات کے تبادلے کو سنبھالتا ہے۔ یہ File Search اور Code Interpreter جیسے پہلے سے تیار ٹولز تک بھی رسائی فراہم کرتا ہے `FoundryChatClient`.

مندرجہ ذیل خاکہ Microsoft Agent Framework کے ساتھ فنکشن کالنگ کے عمل کو دکھاتا ہے:

![فنکشن کالنگ](../../../translated_images/ur/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework میں ٹولز کو ڈیکوریٹر والے فنکشنز کے طور پر متعین کیا جاتا ہے۔ ہم پہلے دیکھے گئے `get_current_time` فنکشن کو `@tool` ڈیکوریٹر استعمال کرکے ٹول میں تبدیل کر سکتے ہیں۔ فریم ورک خودکار طور پر فنکشن اور اس کے پیرامیٹرز کو سیریلائز کرکے LLM کو بھیجنے کے لیے اسکیما بنائے گا۔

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

#### MCP سرور کے ٹولز

ضروری نہیں کہ ٹولز آپ کے اپنے کوڈ میں موجود فنکشنز ہوں۔ Model Context Protocol (MCP، جس کا ذکر [سبق 11](../11-agentic-protocols/README.md)) میں کیا گیا ہے، استعمال کرنے والا سرور اپنے ٹولز ان کے اسکیماز سمیت فراہم کرتا ہے، اور فریم ورک انہیں اسی طرح لوڈ کر سکتا ہے جس طرح وہ ڈیکوریٹر والے فنکشن کو سیریلائز کرتا ہے۔ `MCPStreamableHTTPTool` ایسے سرور سے HTTP کے ذریعے جڑتا ہے، ٹول اسکیماز پڑھتا ہے، اور مقامی ٹولز کے ساتھ انہیں ماڈل کے سامنے پیش کرتا ہے۔

نیچے دی گئی مثال ویب سرچ سرور استعمال کرتی ہے جس کی میزبانی <a href="https://keenable.ai" target="_blank">Keenable</a>کرتا ہے۔ اسے اکاؤنٹ یا API key کے بغیر مفت استعمال کیا جا سکتا ہے (درخواستوں کی تعداد پر IP کے لحاظ سے حد مقرر ہے)، اس لیے صرف آپ کے ماڈل کی اسناد درکار ہیں۔ کسی بھی ریموٹ ٹول کی طرح، ماڈل کی لکھی ہوئی کوئریز اس سرور کو بھیجی جاتی ہیں۔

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

سرور دو ٹولز فراہم کرتا ہے، `search_web_pages` اور `fetch_page_content`۔ جب کسی سوال کے لیے تازہ ترین معلومات درکار ہوں، تو ماڈل `search_web_pages`کو کال کرتا ہے، عنوانات، URLs اور متن کے اقتباسات حاصل کرتا ہے، اور انہی کی بنیاد پر جواب لکھتا ہے؛ بالکل اسی طریقے سے جیسے اوپر دی گئی `get_current_time` مثال میں۔
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ایک منظم سروس ہے، دوسرا ایجنٹ فریم ورک نہیں۔ یہ اہم ہے کہ ٹول کہاں چلتا ہے: Foundry میزبانی شدہ ٹولز، مثلاً Code Interpreter، چلاتا ہے، جبکہ کسٹم فنکشن کال کو چلانا اور اس کا نتیجہ واپس کرنا آپ کی ایپلیکیشن کی ذمہ داری ہے۔ گفتگو میں مختلف مراحل کے دوران سابقہ ریکارڈ محفوظ کیا جا سکتا ہے؛ روایتی تھریڈ/رن API کی ضرورت نہیں ہے۔

Contoso کے ایک سیلز تجزیہ کار کا تصور کریں۔ ایک مقامی فنکشن مجاز سیلز کے اعداد و شمار حاصل کر سکتا ہے۔ اس کے بعد میزبانی شدہ ٹول ان اعداد و شمار کا تجزیہ کر سکتا ہے، اور یہ کام تجزیہ کار کے ورک اسٹیشن پر ماڈل کے تیار کردہ کوڈ کو چلائے بغیر ہوگا۔

![عملی استعمال میں ایجنٹک سروس](../../../translated_images/ur/agent-service-in-action.34fb465c9a84659e.webp)

مندرجہ ذیل مثال مصنوعی اعداد و شمار استعمال کرکے تجزیے کے مرحلے کو الگ سے دکھاتی ہے۔ یہ مستقل ایجنٹ بنائے بغیر، براہِ راست پروجیکٹ کی Responses API کو کال کرتی ہے۔ [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) کے لیے معاونت یافتہ ماڈل اور ریجن درکار ہیں، اور اس پر کنٹینر کا الگ چارج لگ سکتا ہے۔ یہ **لازمی** نہیں ہے سبق کی نوٹ بک کے لیے۔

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

## قابلِ اعتماد AI ایجنٹس بنانے کے لیے ٹول کے استعمال کا ڈیزائن پیٹرن اپناتے وقت کن خاص باتوں کا خیال رکھنا چاہیے؟

LLMs کے ذریعے متحرک طور پر تیار کردہ SQL کے بارے میں ایک عام تشویش سیکیورٹی ہے، بالخصوص SQL injection یا نقصان دہ کارروائیوں کا خطرہ، مثلاً ڈیٹابیس کو حذف کرنا یا اس میں ردوبدل کرنا۔ یہ خدشات درست ہیں، لیکن ڈیٹابیس تک رسائی کی اجازتیں درست طور پر ترتیب دے کر ان کا مؤثر سدباب کیا جا سکتا ہے۔ زیادہ تر ڈیٹابیسز کے لیے اس کا مطلب ڈیٹابیس کو صرف پڑھنے کے لیے ترتیب دینا ہے۔ PostgreSQL یا Azure SQL جیسی ڈیٹابیس سروسز کے لیے ایپ کو صرف پڑھنے کی اجازت والا (SELECT) رول دینا چاہیے۔

ایپ کو محفوظ ماحول میں چلانے سے تحفظ مزید بہتر ہوتا ہے۔ انٹرپرائز کے حالات میں، عموماً آپریشنل نظاموں سے ڈیٹا نکال کر اسے تبدیل کیا جاتا ہے اور صارف دوست اسکیما والے صرف پڑھنے کے ڈیٹابیس یا ڈیٹا ویئرہاؤس میں رکھا جاتا ہے۔ اس طریقے سے ڈیٹا محفوظ رہتا ہے، کارکردگی اور رسائی کے لیے بہتر بنایا جاتا ہے، اور ایپ کو محدود، صرف پڑھنے کی رسائی ملتی ہے۔

## نمونہ کوڈ

مکمل کریں [Foundry نوٹ بک کی سیٹ اپ](../00-course-setup/README.md#verify-your-setup)۔ Python نوٹ بک مقامی ٹول فنکشنز استعمال کرتی ہے؛ اسے ریموٹ ٹول سرور یا ماڈل API key کی ضرورت نہیں ہے۔

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ٹول کے استعمال کے ڈیزائن پیٹرنز کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) تاکہ دوسرے سیکھنے والوں سے ملیں، دفتری اوقات کے سیشنز میں شرکت کریں اور اپنے AI ایجنٹس سے متعلق سوالات کے جواب پائیں۔

## مزید وسائل

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service ورکشاپ</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer ملٹی ایجنٹ ورکشاپ</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework کا جائزہ</a>

## اس ایجنٹ کی فوری جانچ (اختیاری)

ایجنٹس کی تعیناتی سیکھنے کے بعد [سبق 16](../16-deploying-scalable-agents/README.md)، آپ اس سبق کے ایجنٹ کی فوری جانچ کر سکتے ہیں کہ `TravelToolAgent` (کیا یہ اب بھی اپنے ٹولز کال کرکے جواب دیتا ہے؟) کے ساتھ [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)۔ اسے چلانے کا طریقہ جاننے کے لیے دیکھیں [`tests/README.md`](../tests/README.md) ۔

## پچھلا سبق

[ایجنٹک ڈیزائن پیٹرنز کو سمجھنا](../03-agentic-design-patterns/README.md)

## اگلا سبق

[ایجنٹک RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->