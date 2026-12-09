[![ভালো AI এজেন্ট কীভাবে ডিজাইন করবেন](../../../translated_images/bn/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

# টুল ব্যবহারের ডিজাইন প্যাটার্ন

টুল গুরুত্বপূর্ণ, কারণ এগুলো AI এজেন্টকে আরও বিস্তৃত সক্ষমতা দেয়। এজেন্টের কাজ করার ক্ষমতা সীমিত না রেখে, টুল যোগ করে তাকে বিভিন্ন ধরনের কাজ করতে সক্ষম করা যায়। এই অধ্যায়ে আমরা টুল ব্যবহারের ডিজাইন প্যাটার্ন দেখব, যা ব্যাখ্যা করে কীভাবে AI এজেন্ট নির্দিষ্ট টুল ব্যবহার করে তাদের লক্ষ্য অর্জন করতে পারে।

## ভূমিকা

এই পাঠে আমরা নিচের প্রশ্নগুলোর উত্তর খুঁজব:

- টুল ব্যবহারের ডিজাইন প্যাটার্ন কী?
- এটি কোন কোন ক্ষেত্রে প্রয়োগ করা যায়?
- ডিজাইন প্যাটার্নটি বাস্তবায়নের জন্য প্রয়োজনীয় উপাদানগুলো/মৌলিক অংশগুলো কী কী?
- বিশ্বস্ত AI এজেন্ট তৈরি করতে টুল ব্যবহারের ডিজাইন প্যাটার্ন ব্যবহার করার সময় কোন বিশেষ বিষয়গুলো বিবেচনা করতে হবে?

## শিক্ষার লক্ষ্য

এই পাঠ শেষ করার পর আপনি যা করতে পারবেন:

- টুল ব্যবহারের ডিজাইন প্যাটার্ন ও এর উদ্দেশ্য সংজ্ঞায়িত করা।
- কোন কোন ক্ষেত্রে টুল ব্যবহারের ডিজাইন প্যাটার্ন প্রযোজ্য তা শনাক্ত করা।
- ডিজাইন প্যাটার্নটি বাস্তবায়নের জন্য প্রয়োজনীয় মূল উপাদানগুলো বোঝা।
- এই ডিজাইন প্যাটার্ন ব্যবহারকারী AI এজেন্টের বিশ্বস্ততা নিশ্চিত করার বিবেচ্য বিষয়গুলো চিহ্নিত করা।

## টুল ব্যবহারের ডিজাইন প্যাটার্ন কী?

এই **টুল ব্যবহারের ডিজাইন প্যাটার্ন** নির্দিষ্ট লক্ষ্য অর্জনের জন্য LLM-কে বাহ্যিক টুলের সঙ্গে যোগাযোগের ক্ষমতা দেওয়ার ওপর গুরুত্ব দেয়। টুল হলো এমন কোড, যা এজেন্ট কাজ সম্পাদনের জন্য চালাতে পারে। টুল একটি ক্যালকুলেটরের মতো সাধারণ ফাংশন হতে পারে, অথবা শেয়ারের মূল্য অনুসন্ধান বা আবহাওয়ার পূর্বাভাসের মতো তৃতীয় পক্ষের পরিষেবায় API কল হতে পারে। AI এজেন্টের ক্ষেত্রে, এজেন্টরা টুল চালায় এর প্রতিক্রিয়ায়: **মডেলের তৈরি ফাংশন কল**.

## এটি কোন কোন ক্ষেত্রে প্রয়োগ করা যায়?

AI এজেন্ট জটিল কাজ সম্পন্ন করতে, তথ্য সংগ্রহ করতে বা সিদ্ধান্ত নিতে টুল ব্যবহার করতে পারে। ডেটাবেস, ওয়েব পরিষেবা বা কোড ইন্টারপ্রেটারের মতো বাহ্যিক সিস্টেমের সঙ্গে গতিশীল যোগাযোগ প্রয়োজন এমন পরিস্থিতিতে টুল ব্যবহারের ডিজাইন প্যাটার্ন প্রায়ই ব্যবহৃত হয়। এই সক্ষমতা বিভিন্ন ক্ষেত্রে কার্যকর, যেমন:

- **গতিশীল তথ্য সংগ্রহ:** এজেন্ট হালনাগাদ ডেটা সংগ্রহ করতে বাহ্যিক API বা ডেটাবেসে কোয়েরি করতে পারে (যেমন, ডেটা বিশ্লেষণের জন্য SQLite ডেটাবেসে কোয়েরি করা, শেয়ারের মূল্য বা আবহাওয়ার তথ্য সংগ্রহ করা).
- **কোড চালানো ও ব্যাখ্যা করা:** এজেন্ট গাণিতিক সমস্যা সমাধান, প্রতিবেদন তৈরি বা সিমুলেশন চালানোর জন্য কোড বা স্ক্রিপ্ট চালাতে পারে।
- **ওয়ার্কফ্লো স্বয়ংক্রিয়করণ:** টাস্ক শিডিউলার, ইমেইল পরিষেবা বা ডেটা পাইপলাইনের মতো টুল সমন্বয় করে পুনরাবৃত্তিমূলক বা একাধিক ধাপের ওয়ার্কফ্লো স্বয়ংক্রিয় করা।
- **গ্রাহক সহায়তা:** ব্যবহারকারীর প্রশ্নের সমাধান করতে এজেন্ট CRM সিস্টেম, টিকিটিং প্ল্যাটফর্ম বা নলেজ বেসের সঙ্গে যোগাযোগ করতে পারে।
- **কনটেন্ট তৈরি ও সম্পাদনা:** কনটেন্ট তৈরিতে সহায়তার জন্য এজেন্ট ব্যাকরণ পরীক্ষক, পাঠ্য সংক্ষিপ্তকারী বা কনটেন্ট নিরাপত্তা মূল্যায়কের মতো টুল ব্যবহার করতে পারে।

## উপাদানগুলো/টুল ব্যবহারের ডিজাইন প্যাটার্ন বাস্তবায়নের জন্য প্রয়োজনীয় মৌলিক অংশগুলো কী কী?

এই মৌলিক অংশগুলো AI এজেন্টকে নানা ধরনের কাজ করতে সক্ষম করে। টুল ব্যবহারের ডিজাইন প্যাটার্ন বাস্তবায়নের জন্য প্রয়োজনীয় মূল উপাদানগুলো দেখা যাক:

- **ফাংশন/টুল স্কিমা**: ফাংশনের নাম, উদ্দেশ্য, প্রয়োজনীয় প্যারামিটার ও প্রত্যাশিত আউটপুটসহ উপলব্ধ টুলগুলোর বিস্তারিত সংজ্ঞা। এই স্কিমাগুলো LLM-কে উপলব্ধ টুল এবং বৈধ অনুরোধ তৈরির উপায় বুঝতে সাহায্য করে।

- **ফাংশন চালানোর লজিক**: ব্যবহারকারীর উদ্দেশ্য ও কথোপকথনের প্রেক্ষাপটের ভিত্তিতে কীভাবে এবং কখন টুল চালানো হবে তা নিয়ন্ত্রণ করে। এতে প্ল্যানার মডিউল, রাউটিং ব্যবস্থা বা শর্তভিত্তিক প্রবাহ থাকতে পারে, যা গতিশীলভাবে টুলের ব্যবহার নির্ধারণ করে।

- **বার্তা ব্যবস্থাপনা সিস্টেম**: ব্যবহারকারীর ইনপুট, LLM-এর উত্তর, টুল কল এবং টুলের আউটপুটের মধ্যকার কথোপকথনের প্রবাহ পরিচালনাকারী উপাদান।

- **টুল সমন্বয় ফ্রেমওয়ার্ক**: এজেন্টকে সাধারণ ফাংশন বা জটিল বাহ্যিক পরিষেবাসহ বিভিন্ন টুলের সঙ্গে সংযুক্ত করে এমন অবকাঠামো।

- **ত্রুটি ব্যবস্থাপনা ও যাচাই**: টুল চালানোর ব্যর্থতা সামলানো, প্যারামিটার যাচাই করা এবং অপ্রত্যাশিত প্রতিক্রিয়া পরিচালনার ব্যবস্থা।

- **স্টেট ব্যবস্থাপনা**: একাধিক পর্বের কথোপকথনে সামঞ্জস্য বজায় রাখতে কথোপকথনের প্রেক্ষাপট, পূর্ববর্তী টুল ব্যবহার এবং স্থায়ী ডেটা অনুসরণ করে।

এবার ফাংশন/টুল কলিং আরও বিস্তারিতভাবে দেখা যাক।
 
### ফাংশন/টুল কলিং

ফাংশন কলিং হলো লার্জ ল্যাঙ্গুয়েজ মডেলকে (LLM) টুলের সঙ্গে যোগাযোগ করতে সক্ষম করার প্রধান উপায়। আপনি প্রায়ই ‘ফাংশন’ ও ‘টুল’ শব্দ দুটি পরস্পরের বিকল্প হিসেবে ব্যবহৃত হতে দেখবেন, কারণ ‘ফাংশন’ (পুনর্ব্যবহারযোগ্য কোডের অংশ) হলো সেই ‘টুল’, যা এজেন্ট কাজ সম্পাদনে ব্যবহার করে। কোনো ফাংশনের কোড চালানোর জন্য LLM-কে ব্যবহারকারীর অনুরোধের সঙ্গে ফাংশনের বর্ণনা তুলনা করতে হয়। এ জন্য উপলব্ধ সব ফাংশনের বর্ণনাসহ একটি স্কিমা LLM-এ পাঠানো হয়। এরপর LLM কাজের জন্য সবচেয়ে উপযুক্ত ফাংশন বেছে নিয়ে তার নাম ও আর্গুমেন্ট ফিরিয়ে দেয়। নির্বাচিত ফাংশনটি চালানো হয় এবং তার প্রতিক্রিয়া LLM-এ ফেরত পাঠানো হয়; LLM সেই তথ্য ব্যবহার করে ব্যবহারকারীর অনুরোধের উত্তর দেয়।

ডেভেলপারদের এজেন্টের জন্য ফাংশন কলিং বাস্তবায়ন করতে যা প্রয়োজন:

1. ফাংশন কলিং সমর্থন করে এমন একটি LLM মডেল
2. ফাংশনের বর্ণনাসহ একটি স্কিমা
3. বর্ণিত প্রতিটি ফাংশনের কোড

বিষয়টি বোঝাতে কোনো শহরের বর্তমান সময় জানার উদাহরণ ব্যবহার করা যাক:

1. **ফাংশন কলিং সমর্থন করে এমন একটি LLM ইনিশিয়ালাইজ করুন:**

    সব মডেল ফাংশন কলিং সমর্থন করে না, তাই আপনি যে LLM ব্যবহার করছেন সেটি সমর্থন করে কি না যাচাই করা গুরুত্বপূর্ণ।     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ফাংশন কলিং সমর্থন করে। আমরা Azure OpenAI-এর জন্য OpenAI ক্লায়েন্ট ইনিশিয়ালাইজ করে শুরু করতে পারি, ব্যবহার করে **Responses API** (স্থিতিশীল `/openai/v1/` এন্ডপয়েন্ট — কোনো `api_version` প্রয়োজন নেই). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **একটি ফাংশন স্কিমা তৈরি করুন**:

    এরপর আমরা একটি JSON স্কিমা নির্ধারণ করব, যাতে ফাংশনের নাম, ফাংশনটি কী করে তার বর্ণনা এবং ফাংশনের প্যারামিটারগুলোর নাম ও বর্ণনা থাকবে।
    তারপর San Francisco-এর সময় জানার জন্য ব্যবহারকারীর অনুরোধের সঙ্গে এই স্কিমা আগের তৈরি ক্লায়েন্টে পাঠাব। গুরুত্বপূর্ণ বিষয় হলো, ফেরত আসে একটি **টুল কল** এটি **নয়** প্রশ্নের চূড়ান্ত উত্তর। আগেই বলা হয়েছে, LLM কাজের জন্য নির্বাচিত ফাংশনের নাম এবং তাতে পাঠানোর আর্গুমেন্টগুলো ফিরিয়ে দেয়।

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
  
1. **কাজ সম্পাদনের জন্য প্রয়োজনীয় ফাংশনের কোড:**

    এখন LLM কোন ফাংশন চালাতে হবে তা বেছে নিয়েছে; কাজ সম্পাদনের কোডটি বাস্তবায়ন করে চালাতে হবে।
    আমরা Python-এ বর্তমান সময় পাওয়ার কোড লিখতে পারি। চূড়ান্ত ফলাফল পেতে আমাদের ফাংশনের নাম ও আর্গুমেন্ট বের করার কোডও লিখতে হবে, উৎস হবে response_message ।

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

সব না হলেও বেশিরভাগ এজেন্টের টুল ব্যবহারের ডিজাইনের কেন্দ্রে রয়েছে ফাংশন কলিং; তবে শুরু থেকে এটি বাস্তবায়ন করা কখনো কখনো কঠিন হতে পারে।
আমরা যেমন শিখেছি [পাঠ ২-এ](../../../02-explore-agentic-frameworks) এজেন্টিক ফ্রেমওয়ার্ক টুল ব্যবহার বাস্তবায়নের জন্য পূর্বনির্মিত মৌলিক উপাদান সরবরাহ করে।
 
## এজেন্টিক ফ্রেমওয়ার্কে টুল ব্যবহারের উদাহরণ

বিভিন্ন এজেন্টিক ফ্রেমওয়ার্ক ব্যবহার করে টুল ব্যবহারের ডিজাইন প্যাটার্ন বাস্তবায়নের কয়েকটি উদাহরণ এখানে দেওয়া হলো:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> হলো AI এজেন্ট তৈরির জন্য একটি ওপেন-সোর্স AI ফ্রেমওয়ার্ক। এটি Python ফাংশন হিসেবে টুল নির্ধারণ করতে দিয়ে ফাংশন কলিং ব্যবহার সহজ করে, এর সাহায্যে `@tool` ডেকোরেটর। ফ্রেমওয়ার্ক মডেল ও আপনার কোডের মধ্যে দ্বিমুখী যোগাযোগ পরিচালনা করে। এটি File Search ও Code Interpreter-এর মতো পূর্বনির্মিত টুলেও প্রবেশাধিকার দেয়, এর মাধ্যমে `FoundryChatClient`.

নিচের চিত্রে Microsoft Agent Framework দিয়ে ফাংশন কলিংয়ের প্রক্রিয়া দেখানো হয়েছে:

![ফাংশন কলিং](../../../translated_images/bn/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework-এ টুলকে ডেকোরেটরযুক্ত ফাংশন হিসেবে নির্ধারণ করা হয়। আমরা আগের দেখা `get_current_time` ফাংশনটিকে টুলে রূপান্তর করতে পারি, ব্যবহার করে `@tool` ডেকোরেটর। ফ্রেমওয়ার্ক স্বয়ংক্রিয়ভাবে ফাংশন ও তার প্যারামিটার সিরিয়ালাইজ করে LLM-এ পাঠানোর জন্য স্কিমা তৈরি করবে।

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

#### MCP সার্ভারের টুল

টুলগুলো আপনার নিজের কোডের ফাংশনই হতে হবে এমন নয়। Model Context Protocol সমর্থনকারী একটি সার্ভার (MCP, যা আলোচনা করা হয়েছে [পাঠ ১১-এ](../11-agentic-protocols/README.md)) তার টুলগুলো তাদের স্কিমাসহ প্রকাশ করে, এবং ফ্রেমওয়ার্ক ডেকোরেটরযুক্ত ফাংশন সিরিয়ালাইজ করার মতোই সেগুলো লোড করতে পারে। `MCPStreamableHTTPTool` HTTP-এর মাধ্যমে এমন একটি সার্ভারের সঙ্গে সংযোগ করে, টুল স্কিমাগুলো পড়ে এবং স্থানীয় টুলগুলোর পাশাপাশি সেগুলো মডেলকে দেয়।

নিচের উদাহরণে এই প্রতিষ্ঠানের হোস্ট করা ওয়েব সার্চ সার্ভার ব্যবহার করা হয়েছে: <a href="https://keenable.ai" target="_blank">Keenable</a>। এটি অ্যাকাউন্ট বা API key ছাড়াই বিনামূল্যে ব্যবহার করা যায় (প্রতি IP-তে অনুরোধের হার সীমিত), তাই আপনার শুধু মডেলের ক্রেডেনশিয়াল প্রয়োজন। যেকোনো রিমোট টুলের মতোই মডেলের লেখা কোয়েরিগুলো ওই সার্ভারে পাঠানো হয়।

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

সার্ভার দুটি টুল প্রকাশ করে, `search_web_pages` এবং `fetch_page_content`। কোনো প্রশ্নে বর্তমান তথ্যের প্রয়োজন হলে মডেল কল করে `search_web_pages`, শিরোনাম, URL ও পাঠ্যের অংশ পায় এবং সেগুলো থেকে উত্তর লেখে; এটি একই চক্র যা দেখা গেছে `get_current_time` উপরের উদাহরণে।
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) একটি পরিচালিত পরিষেবা, দ্বিতীয় কোনো এজেন্ট ফ্রেমওয়ার্ক নয়। টুল কোথায় চলে তা গুরুত্বপূর্ণ: Foundry Code Interpreter-এর মতো হোস্ট করা টুল চালায়, অন্যদিকে আপনার অ্যাপ্লিকেশনকে কাস্টম ফাংশন কল চালিয়ে তার ফলাফল ফেরত দিতে হয়। একটি কথোপকথন বিভিন্ন পর্বের ইতিহাস সংরক্ষণ করতে পারে; প্রচলিত thread/run API প্রয়োজন হয় না।

Contoso-র একজন বিক্রয় বিশ্লেষকের কথা ভাবুন। একটি স্থানীয় ফাংশন অনুমোদিত বিক্রয় পরিসংখ্যান সংগ্রহ করতে পারে। এরপর একটি হোস্ট করা টুল বিশ্লেষকের ওয়ার্কস্টেশনে মডেলের তৈরি কোড না চালিয়েই সেই পরিসংখ্যান বিশ্লেষণ করতে পারে।

![এজেন্টিক পরিষেবার কার্যক্রম](../../../translated_images/bn/agent-service-in-action.34fb465c9a84659e.webp)

নিচের উদাহরণে কৃত্রিম পরিসংখ্যান ব্যবহার করে বিশ্লেষণের ধাপটি আলাদাভাবে দেখানো হয়েছে। এটি স্থায়ী এজেন্ট তৈরি না করে সরাসরি প্রকল্পের Responses API কল করে। [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) ব্যবহারের জন্য সমর্থিত মডেল ও অঞ্চল প্রয়োজন এবং আলাদা কনটেইনার খরচ হতে পারে। এটি **নয়** পাঠের নোটবুকের জন্য প্রয়োজনীয়।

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

## বিশ্বস্ত AI এজেন্ট তৈরি করতে টুল ব্যবহারের ডিজাইন প্যাটার্ন ব্যবহার করার সময় কোন বিশেষ বিষয়গুলো বিবেচনা করতে হবে?

LLM দিয়ে গতিশীলভাবে তৈরি SQL-এর একটি সাধারণ উদ্বেগ হলো নিরাপত্তা, বিশেষ করে SQL injection বা ডেটাবেস মুছে ফেলা কিংবা তাতে অননুমোদিত পরিবর্তনের মতো ক্ষতিকর কাজের ঝুঁকি। এসব উদ্বেগ যথার্থ হলেও ডেটাবেসে প্রবেশের অনুমতি সঠিকভাবে কনফিগার করে কার্যকরভাবে ঝুঁকি কমানো যায়। বেশিরভাগ ডেটাবেসের ক্ষেত্রে এর অর্থ ডেটাবেসকে শুধু পড়ার উপযোগী করা। PostgreSQL বা Azure SQL-এর মতো ডেটাবেস পরিষেবায় অ্যাপকে শুধু পড়ার অনুমতিসম্পন্ন (SELECT) ভূমিকা দেওয়া উচিত।

নিরাপদ পরিবেশে অ্যাপ চালালে সুরক্ষা আরও বাড়ে। এন্টারপ্রাইজ পরিস্থিতিতে সাধারণত অপারেশনাল সিস্টেম থেকে ডেটা সংগ্রহ ও রূপান্তর করে ব্যবহারবান্ধব স্কিমাসহ শুধু পড়ার উপযোগী ডেটাবেস বা ডেটা ওয়্যারহাউসে রাখা হয়। এই পদ্ধতি নিশ্চিত করে যে ডেটা নিরাপদ, কর্মক্ষমতা ও প্রবেশযোগ্যতার জন্য অপ্টিমাইজ করা এবং অ্যাপের প্রবেশাধিকার সীমিত ও শুধু পড়ার উপযোগী।

## নমুনা কোড

সম্পন্ন করুন [Foundry নোটবুক সেটআপ](../00-course-setup/README.md#verify-your-setup)। Python নোটবুক স্থানীয় টুল ফাংশন ব্যবহার করে; এর জন্য রিমোট টুল সার্ভার বা মডেলের API key প্রয়োজন নেই।

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## টুল ব্যবহারের ডিজাইন প্যাটার্ন নিয়ে আরও প্রশ্ন আছে?

যোগ দিন [Microsoft Foundry Discord-এ](https://discord.com/invite/ATgtXmAS5D) অন্য শিক্ষার্থীদের সঙ্গে দেখা করতে, অফিস আওয়ারে অংশ নিতে এবং AI এজেন্ট সম্পর্কিত প্রশ্নের উত্তর পেতে।

## অতিরিক্ত রিসোর্স

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service কর্মশালা</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer মাল্টি-এজেন্ট কর্মশালা</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework-এর সংক্ষিপ্ত পরিচিতি</a>

## এই এজেন্টের স্মোক টেস্ট (ঐচ্ছিক)

এজেন্ট ডিপ্লয় করতে শেখার পর [পাঠ ১৬-এ](../16-deploying-scalable-agents/README.md), আপনি এই পাঠের স্মোক টেস্ট করতে পারেন `TravelToolAgent` (এটি কি এখনো তার টুলগুলো কল করে উত্তর দেয়?) ব্যবহার করে [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)। দেখুন [`tests/README.md`](../tests/README.md) কীভাবে এটি চালাতে হয় জানতে।

## পূর্ববর্তী পাঠ

[এজেন্টিক ডিজাইন প্যাটার্ন বোঝা](../03-agentic-design-patterns/README.md)

## পরবর্তী পাঠ

[এজেন্টিক RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->