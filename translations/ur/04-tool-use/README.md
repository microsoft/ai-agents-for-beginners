[![اچھے AI ایجنٹس کیسے ڈیزائن کریں](../../../translated_images/ur/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

# ٹول استعمال کرنے کا ڈیزائن پیٹرن

ٹولز دلچسپ ہیں کیونکہ یہ AI ایجنٹس کو زیادہ وسیع صلاحیتیں فراہم کرتے ہیں۔ ایجنٹ کے پاس انجام دیے جا سکنے والے محدود افعال کے بجائے، ٹول شامل کرنے سے وہ اب مختلف اقسام کے کام انجام دے سکتا ہے۔ اس باب میں ہم ٹول استعمال کرنے کے ڈیزائن پیٹرن کا جائزہ لیں گے، جو بتاتا ہے کہ AI ایجنٹس اپنے مقاصد حاصل کرنے کے لیے مخصوص ٹولز کیسے استعمال کر سکتے ہیں۔

## تعارف

اس سبق میں ہم درج ذیل سوالات کے جواب تلاش کریں گے:

- ٹول استعمال کرنے کا ڈیزائن پیٹرن کیا ہے؟
- اس کا اطلاق کن استعمال کے معاملات پر کیا جا سکتا ہے؟
- کون سے اجزا/ڈیزائن پیٹرن نافذ کرنے کے لیے درکار بنیادی تعمیراتی بلاکس ہیں؟
- قابلِ اعتماد AI ایجنٹس بنانے کے لیے ٹول استعمال کرنے کا ڈیزائن پیٹرن اپناتے ہوئے کن خصوصی باتوں کا خیال رکھنا چاہیے؟

## سیکھنے کے مقاصد

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- ٹول استعمال کرنے کے ڈیزائن پیٹرن اور اس کے مقصد کی وضاحت کریں۔
- ایسے استعمال کے معاملات کی شناخت کریں جن پر ٹول استعمال کرنے کا ڈیزائن پیٹرن لاگو ہوتا ہے۔
- ڈیزائن پیٹرن نافذ کرنے کے لیے درکار اہم اجزا کو سمجھیں۔
- اس ڈیزائن پیٹرن کو استعمال کرنے والے AI ایجنٹس کی قابلِ اعتماد ہونے کو یقینی بنانے کے تقاضوں کو پہچانیں۔

## ٹول استعمال کرنے کا ڈیزائن پیٹرن کیا ہے؟

یہ **ٹول استعمال کرنے کا ڈیزائن پیٹرن** مخصوص مقاصد حاصل کرنے کے لیے LLMs کو بیرونی ٹولز کے ساتھ تعامل کرنے کی صلاحیت دینے پر توجہ دیتا ہے۔ ٹولز وہ کوڈ ہوتے ہیں جنہیں ایجنٹ کارروائیاں انجام دینے کے لیے چلا سکتا ہے۔ کوئی ٹول کیلکولیٹر جیسے سادہ فنکشن سے لے کر اسٹاک کی قیمت معلوم کرنے یا موسم کی پیش گوئی کرنے جیسی تھرڈ پارٹی سروس کی API کال تک ہو سکتا ہے۔ AI ایجنٹس کے تناظر میں، ٹولز کو ایجنٹس کی جانب سے ان کے جواب میں چلانے کے لیے بنایا جاتا ہے جو **ماڈل کے تیار کردہ فنکشن کالز**.

## اس کا اطلاق کن استعمال کے معاملات پر کیا جا سکتا ہے؟

AI ایجنٹس پیچیدہ کام مکمل کرنے، معلومات حاصل کرنے یا فیصلے کرنے کے لیے ٹولز سے فائدہ اٹھا سکتے ہیں۔ ٹول استعمال کرنے کا ڈیزائن پیٹرن اکثر ایسے حالات میں استعمال کیا جاتا ہے جن میں بیرونی نظاموں، مثلاً ڈیٹابیس، ویب سروسز یا کوڈ انٹرپریٹرز کے ساتھ متحرک تعامل درکار ہو۔ یہ صلاحیت کئی مختلف استعمال کے معاملات میں مفید ہے، جن میں شامل ہیں:

- **متحرک معلومات کا حصول:** ایجنٹس تازہ ترین ڈیٹا حاصل کرنے کے لیے بیرونی APIs یا ڈیٹابیس سے استفسار کر سکتے ہیں (مثلاً، ڈیٹا کے تجزیے کے لیے SQLite ڈیٹابیس سے استفسار کرنا، اسٹاک کی قیمتیں یا موسم کی معلومات حاصل کرنا).
- **کوڈ پر عمل درآمد اور تشریح:** ایجنٹس ریاضی کے مسائل حل کرنے، رپورٹیں بنانے یا سیمولیشنز انجام دینے کے لیے کوڈ یا اسکرپٹس چلا سکتے ہیں۔
- **ورک فلو کی خودکاری:** ٹاسک شیڈیولرز، ای میل سروسز یا ڈیٹا پائپ لائنز جیسے ٹولز کو یکجا کرکے بار بار دہرائے جانے والے یا کئی مراحل پر مشتمل ورک فلوز کو خودکار بنانا۔
- **کسٹمر سپورٹ:** ایجنٹس صارفین کے سوالات حل کرنے کے لیے CRM سسٹمز، ٹکٹنگ پلیٹ فارمز یا نالج بیسز کے ساتھ تعامل کر سکتے ہیں۔
- **مواد بنانا اور اس میں ترمیم کرنا:** ایجنٹس مواد تخلیق کرنے کے کاموں میں مدد کے لیے گرامر چیکرز، متن کا خلاصہ بنانے والے ٹولز یا مواد کی حفاظت جانچنے والے ٹولز استعمال کر سکتے ہیں۔

## کون سے اجزا/ٹول استعمال کرنے کا ڈیزائن پیٹرن نافذ کرنے کے لیے درکار بنیادی تعمیراتی بلاکس ہیں؟

یہ تعمیراتی بلاکس AI ایجنٹ کو وسیع اقسام کے کام انجام دینے کے قابل بناتے ہیں۔ آئیے ٹول استعمال کرنے کا ڈیزائن پیٹرن نافذ کرنے کے لیے درکار اہم اجزا دیکھتے ہیں:

- **فنکشن/ٹول کے اسکیما**: دستیاب ٹولز کی مفصل تعریفیں، جن میں فنکشن کا نام، مقصد، درکار پیرامیٹرز اور متوقع آؤٹ پٹس شامل ہیں۔ یہ اسکیما LLM کو دستیاب ٹولز اور درست درخواستیں تیار کرنے کا طریقہ سمجھنے میں مدد دیتے ہیں۔

- **فنکشن پر عمل درآمد کی منطق**: صارف کی منشا اور گفتگو کے سیاق و سباق کی بنیاد پر یہ طے کرتی ہے کہ ٹولز کو کیسے اور کب طلب کیا جائے۔ اس میں پلانر ماڈیولز، روٹنگ کے طریقۂ کار یا مشروط فلو شامل ہو سکتے ہیں جو متحرک طور پر ٹول کے استعمال کا تعین کرتے ہیں۔

- **پیغام سنبھالنے کا نظام**: ایسے اجزا جو صارف کے ان پٹس، LLM کے جوابات، ٹول کالز اور ٹول آؤٹ پٹس کے درمیان گفتگو کے بہاؤ کو سنبھالتے ہیں۔

- **ٹول انٹیگریشن فریم ورک**: وہ بنیادی ڈھانچا جو ایجنٹ کو مختلف ٹولز سے جوڑتا ہے، خواہ وہ سادہ فنکشنز ہوں یا پیچیدہ بیرونی سروسز۔

- **غلطیوں سے نمٹنا اور توثیق**: ٹول پر عمل درآمد کی ناکامیوں سے نمٹنے، پیرامیٹرز کی توثیق کرنے اور غیر متوقع جوابات کو سنبھالنے کے طریقۂ کار۔

- **حالت کا انتظام**: کئی مراحل پر مشتمل تعاملات میں مطابقت برقرار رکھنے کے لیے گفتگو کے سیاق و سباق، ٹولز کے ساتھ سابقہ تعاملات اور مستقل ڈیٹا کا ریکارڈ رکھتا ہے۔

اگلا، آئیے فنکشن/ٹول کالنگ کو مزید تفصیل سے دیکھتے ہیں۔
 
### فنکشن/ٹول کالنگ

فنکشن کالنگ وہ بنیادی طریقہ ہے جس سے ہم بڑے زبان کے ماڈلز کو (LLMs) ٹولز کے ساتھ تعامل کرنے کے قابل بناتے ہیں۔ آپ اکثر 'Function' اور 'Tool' کو ایک دوسرے کے متبادل کے طور پر استعمال ہوتا دیکھیں گے، کیونکہ 'functions' (دوبارہ استعمال کیے جا سکنے والے کوڈ کے بلاکس) وہ 'ٹولز' ہیں جنہیں ایجنٹس کام انجام دینے کے لیے استعمال کرتے ہیں۔ کسی فنکشن کا کوڈ چلانے کے لیے، LLM کو صارف کی درخواست کا موازنہ فنکشن کی وضاحت سے کرنا ہوتا ہے۔ اس مقصد کے لیے تمام دستیاب فنکشنز کی وضاحتوں پر مشتمل اسکیما LLM کو بھیجا جاتا ہے۔ اس کے بعد LLM کام کے لیے موزوں ترین فنکشن منتخب کرتا ہے اور اس کا نام اور آرگیومنٹس واپس کرتا ہے۔ منتخب فنکشن چلایا جاتا ہے، اس کا جواب واپس LLM کو بھیجا جاتا ہے، جو اس معلومات کو صارف کی درخواست کا جواب دینے کے لیے استعمال کرتا ہے۔

ایجنٹس کے لیے فنکشن کالنگ نافذ کرنے کے واسطے ڈویلپرز کو یہ درکار ہوگا:

1. ایک ایسا LLM ماڈل جو فنکشن کالنگ کو سپورٹ کرتا ہو
2. فنکشن کی وضاحتوں پر مشتمل اسکیما
3. بیان کردہ ہر فنکشن کا کوڈ

اس کی وضاحت کے لیے کہ کسی شہر میں موجودہ وقت کیسے حاصل کیا جائے، آئیے یہ مثال دیکھتے ہیں:

1. **ایسا LLM شروع کریں جو فنکشن کالنگ کو سپورٹ کرتا ہو:**

    تمام ماڈلز فنکشن کالنگ کو سپورٹ نہیں کرتے، اس لیے یہ جانچنا ضروری ہے کہ آپ جو LLM استعمال کر رہے ہیں وہ اسے سپورٹ کرتا ہے۔     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> فنکشن کالنگ کو سپورٹ کرتا ہے۔ ہم Azure OpenAI کے خلاف OpenAI کلائنٹ شروع کر کے ابتدا کر سکتے ہیں **Responses API** (مستحکم `/openai/v1/` اینڈپوائنٹ — کسی `api_version` کی ضرورت نہیں). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **فنکشن اسکیما بنائیں**:

    اگلا، ہم ایک JSON اسکیما متعین کریں گے جس میں فنکشن کا نام، فنکشن کے کام کی وضاحت، اور فنکشن کے پیرامیٹرز کے نام اور وضاحتیں شامل ہوں گی۔
    اس کے بعد ہم یہ اسکیما پہلے بنائے گئے کلائنٹ کو دیں گے، ساتھ ہی صارف کی سان فرانسسکو میں وقت معلوم کرنے کی درخواست بھی دیں گے۔ یہ بات اہم ہے کہ **ٹول کال** واپس کیا جاتا ہے، **نہ کہ** سوال کا حتمی جواب۔ جیسا کہ پہلے بتایا گیا، LLM اس فنکشن کا نام واپس کرتا ہے جسے اس نے کام کے لیے منتخب کیا ہے، اور وہ آرگیومنٹس بھی جو اسے دیے جائیں گے۔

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
    ہم Python میں موجودہ وقت معلوم کرنے کا کوڈ نافذ کر سکتے ہیں۔ ہمیں response_message سے نام اور آرگیومنٹس نکالنے کے لیے بھی کوڈ لکھنا ہوگا تاکہ حتمی نتیجہ حاصل کیا جا سکے۔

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

فنکشن کالنگ بیشتر، اگر تمام نہیں تو، ایجنٹس کے ٹول استعمال کرنے کے ڈیزائن کی بنیاد ہے، تاہم اسے شروع سے نافذ کرنا کبھی کبھی مشکل ہو سکتا ہے۔
جیسا کہ ہم نے سیکھا [سبق 2](../../../02-explore-agentic-frameworks) ایجنٹک فریم ورکس ٹولز کے استعمال کو نافذ کرنے کے لیے پہلے سے بنے تعمیراتی بلاکس فراہم کرتے ہیں۔
 
## ایجنٹک فریم ورکس کے ساتھ ٹول استعمال کرنے کی مثالیں

یہاں مختلف ایجنٹک فریم ورکس استعمال کرتے ہوئے ٹول استعمال کرنے کا ڈیزائن پیٹرن نافذ کرنے کی چند مثالیں ہیں:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI ایجنٹس بنانے کے لیے ایک اوپن سورس AI فریم ورک ہے۔ یہ آپ کو ٹولز کو Python فنکشنز کے طور پر متعین کرنے کی سہولت دے کر فنکشن کالنگ کے عمل کو آسان بناتا ہے، جن پر `@tool` ڈیکوریٹر لگا ہوتا ہے۔ یہ فریم ورک ماڈل اور آپ کے کوڈ کے درمیان آگے پیچھے ہونے والی گفتگو سنبھالتا ہے۔ یہ File Search اور Code Interpreter جیسے پہلے سے بنے ٹولز تک رسائی بھی فراہم کرتا ہے، بذریعہ `FoundryChatClient`.

مندرجہ ذیل خاکہ Microsoft Agent Framework کے ساتھ فنکشن کالنگ کا عمل دکھاتا ہے:

![فنکشن کالنگ](../../../translated_images/ur/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework میں، ٹولز کو ڈیکوریٹر والے فنکشنز کے طور پر متعین کیا جاتا ہے۔ ہم پہلے دیکھے گئے `get_current_time` فنکشن کو ایک ٹول میں تبدیل کر سکتے ہیں، اس پر `@tool` ڈیکوریٹر استعمال کرکے۔ فریم ورک فنکشن اور اس کے پیرامیٹرز کو خودکار طور پر سیریلائز کرتا ہے، اور LLM کو بھیجنے کے لیے اسکیما بناتا ہے۔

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

ضروری نہیں کہ ٹولز آپ کے اپنے کوڈ میں موجود فنکشنز ہی ہوں۔ Model Context Protocol (MCP، جس کا ذکر [سبق 11](../11-agentic-protocols/README.md)) میں کیا گیا ہے، اس سے مطابقت رکھنے والا سرور اپنے ٹولز ان کے اسکیما کے ساتھ شائع کرتا ہے، اور فریم ورک انہیں اسی طرح لوڈ کر سکتا ہے جیسے وہ ڈیکوریٹر والے فنکشن کو سیریلائز کرتا ہے۔ `MCPStreamableHTTPTool` ایسے سرور سے HTTP کے ذریعے جڑتا ہے، ٹول کے اسکیما پڑھتا ہے، اور انہیں مقامی ٹولز کے ساتھ ماڈل کے سامنے پیش کرتا ہے۔

ذیل کی مثال ویب سرچ سرور استعمال کرتی ہے جس کی میزبانی <a href="https://keenable.ai" target="_blank">Keenable</a>کرتا ہے۔ اسے بغیر اکاؤنٹ یا API key کے مفت استعمال کیا جا سکتا ہے (درخواستوں کی فی IP شرح محدود ہے)، اس لیے آپ کو صرف اپنے ماڈل کی اسناد درکار ہیں۔ کسی بھی ریموٹ ٹول کی طرح، ماڈل کی لکھی ہوئی تلاشیں اس سرور کو بھیجی جاتی ہیں۔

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

سرور دو ٹولز شائع کرتا ہے، `search_web_pages` اور `fetch_page_content`۔ جب کسی سوال کے لیے تازہ ترین معلومات درکار ہوں، تو ماڈل `search_web_pages`کو کال کرتا ہے، عنوانات، URLs اور متن کے اقتباسات حاصل کرتا ہے، اور انہی کی بنیاد پر اپنا جواب لکھتا ہے؛ یہ وہی عمل ہے جو اوپر دی گئی `get_current_time` مثال میں ہے۔
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ایک منظم سروس ہے، دوسرا ایجنٹ فریم ورک نہیں۔ ٹول کہاں چلتا ہے، یہ اہم ہے: Foundry میزبانی شدہ ٹولز، مثلاً Code Interpreter، چلاتا ہے، جبکہ آپ کی ایپلیکیشن کو حسبِ ضرورت فنکشن کال خود چلانی اور اس کا نتیجہ واپس کرنا ہوتا ہے۔ گفتگو کی تاریخ کو کئی مراحل تک محفوظ رکھا جا سکتا ہے؛ روایتی thread/run API درکار نہیں ہے۔

Contoso کے ایک سیلز تجزیہ کار کا تصور کریں۔ ایک مقامی فنکشن مجاز سیلز اعداد و شمار حاصل کر سکتا ہے۔ اس کے بعد ایک میزبانی شدہ ٹول ان اعداد و شمار کا تجزیہ کر سکتا ہے، اور تجزیہ کار کے ورک اسٹیشن پر ماڈل کا تیار کردہ کوڈ چلانے کی ضرورت نہیں ہوگی۔

![عملی طور پر Agentic Service](../../../translated_images/ur/agent-service-in-action.34fb465c9a84659e.webp)

مندرجہ ذیل مثال مصنوعی اعداد و شمار استعمال کرتے ہوئے تجزیے کے مرحلے کو الگ دکھاتی ہے۔ یہ مستقل ایجنٹ بنائے بغیر براہِ راست پراجیکٹ کی Responses API کو کال کرتی ہے۔ [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) کے لیے ایک معاون ماڈل اور ریجن درکار ہے اور اس پر کنٹینر کا الگ چارج لگ سکتا ہے۔ یہ **لازمی** نہیں ہے کہ سبق کی نوٹ بک میں موجود ہو۔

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

## قابلِ اعتماد AI ایجنٹس بنانے کے لیے ٹول استعمال کرنے کا ڈیزائن پیٹرن اپناتے ہوئے کن خصوصی باتوں کا خیال رکھنا چاہیے؟

LLMs کے ذریعے متحرک طور پر تیار کردہ SQL کے بارے میں ایک عام تشویش سکیورٹی ہے، خاص طور پر SQL انجیکشن یا نقصان دہ کارروائیوں کا خطرہ، مثلاً ڈیٹابیس کو حذف کرنا یا اس میں چھیڑ چھاڑ کرنا۔ یہ خدشات بجا ہیں، تاہم ڈیٹابیس تک رسائی کی اجازتیں درست طور پر ترتیب دے کر انہیں مؤثر انداز میں کم کیا جا سکتا ہے۔ زیادہ تر ڈیٹابیسز کے لیے اس کا مطلب ڈیٹابیس کو صرف پڑھنے کے لیے ترتیب دینا ہے۔ PostgreSQL یا Azure SQL جیسی ڈیٹابیس سروسز کے لیے، ایپ کو صرف پڑھنے والا (SELECT) رول

دینا چاہیے۔ ایپ کو محفوظ ماحول میں چلانے سے تحفظ مزید بہتر ہوتا ہے۔ انٹرپرائز کے حالات میں، عموماً آپریشنل سسٹمز سے ڈیٹا نکال کر اسے ایسی صرف مطالعے کے قابل ڈیٹابیس یا ڈیٹا ویئرہاؤس میں تبدیل کیا جاتا ہے جس کا اسکیما استعمال میں آسان ہو۔ یہ طریقہ یقینی بناتا ہے کہ ڈیٹا محفوظ ہو، کارکردگی اور رسائی کے لیے بہتر بنایا گیا ہو، اور ایپ کو محدود، صرف مطالعے کی رسائی حاصل ہو۔

## نمونہ کوڈ

مکمل کریں [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup)۔ Python نوٹ بک مقامی ٹول فنکشنز استعمال کرتی ہے؛ اسے ریموٹ ٹول سرور یا ماڈل API key کی ضرورت نہیں ہے۔

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ٹول استعمال کرنے کے ڈیزائن پیٹرنز کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) پر تاکہ دوسرے سیکھنے والوں سے مل سکیں، دفتری اوقات میں شرکت کر سکیں اور اپنے AI ایجنٹس سے متعلق سوالات کے جوابات حاصل کر سکیں۔

## مزید وسائل

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework کا جائزہ</a>

## اس ایجنٹ کی فوری جانچ (اختیاری)

ایجنٹس کی تعیناتی سیکھنے کے بعد [سبق 16](../16-deploying-scalable-agents/README.md)، آپ اس سبق کے ایجنٹ کی فوری جانچ کر سکتے ہیں: کیا یہ اب بھی اپنے ٹولز کو کال کرتا اور جواب دیتا ہے؟ `TravelToolAgent` (کیا یہ اب بھی اپنے ٹولز کو کال کرتا اور جواب دیتا ہے؟) اس کے ساتھ [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)۔ دیکھیں [`tests/README.md`](../tests/README.md) اسے چلانے کا طریقہ جاننے کے لیے۔

## پچھلا سبق

[ایجنٹک ڈیزائن پیٹرنز کو سمجھنا](../03-agentic-design-patterns/README.md)

## اگلا سبق

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->