[![ভালো AI এজেন্ট কীভাবে ডিজাইন করবেন](../../../translated_images/bn/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(এই পাঠের ভিডিও দেখতে ওপরের ছবিতে ক্লিক করুন)_

# টুল ব্যবহার ডিজাইন প্যাটার্ন

টুল আকর্ষণীয়, কারণ এগুলো AI এজেন্টকে আরও বিস্তৃত সক্ষমতা দেয়। এজেন্টটি যে সীমিতসংখ্যক কাজ করতে পারে, তার পরিবর্তে একটি টুল যোগ করলে এজেন্টটি এখন বিস্তৃত পরিসরের কাজ করতে পারে। এই অধ্যায়ে আমরা টুল ব্যবহার ডিজাইন প্যাটার্ন দেখব, যা বর্ণনা করে কীভাবে AI এজেন্টরা নির্দিষ্ট লক্ষ্য অর্জনের জন্য নির্দিষ্ট টুল ব্যবহার করতে পারে।

## ভূমিকা

এই পাঠে আমরা নিচের প্রশ্নগুলোর উত্তর খুঁজব:

- টুল ব্যবহার ডিজাইন প্যাটার্ন কী?
- এটি কোন কোন ক্ষেত্রে প্রয়োগ করা যায়?
- ডিজাইন প্যাটার্নটি বাস্তবায়নের জন্য/কী কী উপাদান বা ভিত্তি-নির্মাণ ব্লক প্রয়োজন?
- বিশ্বস্ত AI এজেন্ট তৈরি করতে টুল ব্যবহার ডিজাইন প্যাটার্ন প্রয়োগের ক্ষেত্রে কী কী বিশেষ বিষয় বিবেচনা করতে হবে?

## শিক্ষণ-লক্ষ্য

এই পাঠ শেষ করার পর আপনি পারবেন:

- টুল ব্যবহার ডিজাইন প্যাটার্ন এবং এর উদ্দেশ্য ব্যাখ্যা করতে।
- টুল ব্যবহার ডিজাইন প্যাটার্ন প্রযোজ্য এমন ব্যবহারের ক্ষেত্র শনাক্ত করতে।
- ডিজাইন প্যাটার্নটি বাস্তবায়নের জন্য প্রয়োজনীয় মূল উপাদানগুলো বুঝতে।
- এই ডিজাইন প্যাটার্ন ব্যবহারকারী AI এজেন্টের বিশ্বস্ততা নিশ্চিত করার বিবেচ্য বিষয়গুলো চিনতে।

## টুল ব্যবহার ডিজাইন প্যাটার্ন কী?

এই **টুল ব্যবহার ডিজাইন প্যাটার্ন** নির্দিষ্ট লক্ষ্য অর্জনের জন্য LLM-কে বাহ্যিক টুলের সঙ্গে যোগাযোগ করার সক্ষমতা দেওয়ার ওপর গুরুত্ব দেয়। টুল হলো এমন কোড, যা কোনো কাজ সম্পাদনের জন্য এজেন্ট চালাতে পারে। টুল সাধারণ কোনো ফাংশন হতে পারে, যেমন ক্যালকুলেটর; আবার তৃতীয় পক্ষের কোনো পরিষেবায় API কলও হতে পারে, যেমন শেয়ারের দাম খোঁজা বা আবহাওয়ার পূর্বাভাস জানা। AI এজেন্টের প্রেক্ষাপটে, এজেন্টের প্রতিক্রিয়ায় টুলগুলো চালানোর জন্য তৈরি করা হয় **মডেল-উৎপন্ন ফাংশন কল**.

## এটি কোন কোন ক্ষেত্রে প্রয়োগ করা যায়?

AI এজেন্ট জটিল কাজ সম্পন্ন করতে, তথ্য সংগ্রহ করতে বা সিদ্ধান্ত নিতে টুল কাজে লাগাতে পারে। ডেটাবেস, ওয়েব পরিষেবা বা কোড ইন্টারপ্রেটারের মতো বাহ্যিক সিস্টেমের সঙ্গে গতিশীল যোগাযোগের প্রয়োজন হয়—এমন পরিস্থিতিতে প্রায়ই টুল ব্যবহার ডিজাইন প্যাটার্নটি কাজে লাগে। বিভিন্ন ব্যবহারের ক্ষেত্রে এই সক্ষমতা উপকারী, যেমন:

- **গতিশীল তথ্য সংগ্রহ:** এজেন্ট হালনাগাদ তথ্য সংগ্রহ করতে বাহ্যিক API বা ডেটাবেসে অনুসন্ধান করতে পারে (যেমন, ডেটা বিশ্লেষণের জন্য SQLite ডেটাবেসে অনুসন্ধান করা, শেয়ারের দাম বা আবহাওয়ার তথ্য সংগ্রহ করা).
- **কোড নির্বাহ ও ব্যাখ্যা:** এজেন্ট গাণিতিক সমস্যা সমাধান, প্রতিবেদন তৈরি বা সিমুলেশন চালানোর জন্য কোড বা স্ক্রিপ্ট নির্বাহ করতে পারে।
- **কর্মপ্রবাহ স্বয়ংক্রিয়করণ:** কাজের সময়সূচি নির্ধারক, ইমেল পরিষেবা বা ডেটা পাইপলাইনের মতো টুল একীভূত করে পুনরাবৃত্তিমূলক বা বহু-ধাপের কর্মপ্রবাহ স্বয়ংক্রিয় করা।
- **গ্রাহক সহায়তা:** ব্যবহারকারীর প্রশ্নের সমাধান করতে এজেন্ট CRM সিস্টেম, টিকিটিং প্ল্যাটফর্ম বা জ্ঞানভান্ডারের সঙ্গে যোগাযোগ করতে পারে।
- **বিষয়বস্তু তৈরি ও সম্পাদনা:** বিষয়বস্তু তৈরির কাজে সহায়তা করতে এজেন্ট ব্যাকরণ পরীক্ষক, পাঠ্য সংক্ষেপক বা বিষয়বস্তু নিরাপত্তা মূল্যায়কের মতো টুল কাজে লাগাতে পারে।

## টুল ব্যবহার ডিজাইন প্যাটার্ন বাস্তবায়নের জন্য কী কী উপাদান/বা ভিত্তি-নির্মাণ ব্লক প্রয়োজন?

এই ভিত্তি-নির্মাণ ব্লকগুলো AI এজেন্টকে বিস্তৃত পরিসরের কাজ করতে সক্ষম করে। টুল ব্যবহার ডিজাইন প্যাটার্ন বাস্তবায়নের জন্য প্রয়োজনীয় মূল উপাদানগুলো দেখে নেওয়া যাক:

- **ফাংশন/টুল স্কিমা**: উপলভ্য টুলগুলোর বিস্তারিত সংজ্ঞা, যার মধ্যে রয়েছে ফাংশনের নাম, উদ্দেশ্য, প্রয়োজনীয় প্যারামিটার এবং প্রত্যাশিত আউটপুট। এই স্কিমাগুলো LLM-কে বুঝতে সাহায্য করে কোন টুলগুলো উপলভ্য এবং কীভাবে বৈধ অনুরোধ তৈরি করতে হয়।

- **ফাংশন নির্বাহের যুক্তি**: ব্যবহারকারীর উদ্দেশ্য ও কথোপকথনের প্রেক্ষাপটের ভিত্তিতে টুল কখন এবং কীভাবে আহ্বান করা হবে, তা নিয়ন্ত্রণ করে। এর মধ্যে পরিকল্পনাকারী মডিউল, রাউটিং ব্যবস্থা বা শর্তসাপেক্ষ প্রবাহ থাকতে পারে, যা গতিশীলভাবে টুল ব্যবহারের সিদ্ধান্ত নেয়।

- **বার্তা পরিচালনা ব্যবস্থা**: ব্যবহারকারীর ইনপুট, LLM-এর প্রতিক্রিয়া, টুল কল এবং টুলের আউটপুটের মধ্যকার কথোপকথনের প্রবাহ পরিচালনা করে এমন উপাদান।

- **টুল একীভূতকরণ কাঠামো**: এজেন্টকে বিভিন্ন টুলের সঙ্গে সংযুক্ত করার অবকাঠামো—সেগুলো সাধারণ ফাংশন হোক বা জটিল বাহ্যিক পরিষেবা।

- **ত্রুটি পরিচালনা ও যাচাইকরণ**: টুল নির্বাহে ব্যর্থতা সামলানো, প্যারামিটার যাচাই করা এবং অপ্রত্যাশিত প্রতিক্রিয়া পরিচালনার ব্যবস্থা।

- **অবস্থা ব্যবস্থাপনা**: একাধিক ধাপের কথোপকথনে ধারাবাহিকতা নিশ্চিত করতে কথোপকথনের প্রেক্ষাপট, আগের টুলের সঙ্গে মিথস্ক্রিয়া এবং স্থায়ী ডেটা সংরক্ষণ করে।

এরপর, ফাংশন/টুল কলিং আরও বিস্তারিতভাবে দেখা যাক।
 
### ফাংশন/টুল কলিং

লার্জ ল্যাঙ্গুয়েজ মডেলকে সক্ষম করার প্রধান উপায় হলো ফাংশন কলিং (LLM) টুলের সঙ্গে যোগাযোগ করতে। 'ফাংশন' এবং 'টুল' শব্দ দুটি প্রায়ই একই অর্থে ব্যবহৃত হতে দেখবেন, কারণ 'ফাংশন' হলো (পুনর্ব্যবহারযোগ্য কোডের ব্লক) যেগুলো এজেন্ট কাজ সম্পাদন করতে 'টুল' হিসেবে ব্যবহার করে। কোনো ফাংশনের কোড চালানোর জন্য, একটি LLM-কে ব্যবহারকারীর অনুরোধের সঙ্গে ফাংশনের বিবরণ মিলিয়ে দেখতে হয়। এ জন্য উপলভ্য সব ফাংশনের বিবরণসহ একটি স্কিমা LLM-কে পাঠানো হয়। এরপর LLM কাজটির জন্য সবচেয়ে উপযুক্ত ফাংশনটি বেছে নিয়ে তার নাম ও আর্গুমেন্ট ফেরত দেয়। নির্বাচিত ফাংশনটি চালানো হয়, এর প্রতিক্রিয়া LLM-কে ফেরত পাঠানো হয়, এবং LLM সেই তথ্য ব্যবহার করে ব্যবহারকারীর অনুরোধের উত্তর দেয়।

এজেন্টের জন্য ফাংশন কলিং বাস্তবায়ন করতে ডেভেলপারদের যা যা লাগবে:

1. ফাংশন কলিং সমর্থনকারী একটি LLM মডেল
2. ফাংশনের বিবরণসহ একটি স্কিমা
3. বর্ণিত প্রতিটি ফাংশনের কোড

উদাহরণ হিসেবে কোনো শহরের বর্তমান সময় জানার বিষয়টি দেখা যাক:

1. **ফাংশন কলিং সমর্থনকারী একটি LLM শুরু করুন:**

    সব মডেল ফাংশন কলিং সমর্থন করে না, তাই আপনি যে LLM ব্যবহার করছেন সেটি এটি সমর্থন করে কি না, তা যাচাই করা গুরুত্বপূর্ণ।     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ফাংশন কলিং সমর্থন করে। Azure OpenAI-এর সঙ্গে OpenAI ক্লায়েন্ট শুরু করে আমরা কাজটি শুরু করতে পারি **Responses API** (স্থিতিশীল `/openai/v1/` এন্ডপয়েন্ট—কোনো `api_version` প্রয়োজন নেই). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **একটি ফাংশন স্কিমা তৈরি করুন**:

    এরপর আমরা একটি JSON স্কিমা নির্ধারণ করব, যাতে ফাংশনের নাম, ফাংশনটি কী করে তার বিবরণ এবং ফাংশনের প্যারামিটারগুলোর নাম ও বিবরণ থাকবে।
    তারপর এই স্কিমাটি আগে তৈরি করা ক্লায়েন্টে দেব, সঙ্গে থাকবে সান ফ্রান্সিসকোর সময় জানার ব্যবহারকারীর অনুরোধ। এখানে লক্ষণীয় বিষয় হলো, যা ফেরত আসে তা হলো একটি **টুল কল** এবং **নয়** প্রশ্নটির চূড়ান্ত উত্তর। আগেই বলা হয়েছে, LLM কাজটির জন্য বেছে নেওয়া ফাংশনের নাম এবং তাতে পাঠানো হবে এমন আর্গুমেন্ট ফেরত দেয়।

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
  
1. **কাজটি সম্পাদনের জন্য প্রয়োজনীয় ফাংশন কোড:**

    এখন LLM কোন ফাংশন চালাতে হবে তা বেছে নিয়েছে; কাজটি সম্পাদনকারী কোড বাস্তবায়ন ও চালাতে হবে।
    Python-এ বর্তমান সময় জানার কোড আমরা বাস্তবায়ন করতে পারি। চূড়ান্ত ফলাফল পেতে response_message থেকে নাম ও আর্গুমেন্ট বের করার কোডও লিখতে হবে।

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

এজেন্টের টুল ব্যবহারের অধিকাংশ, এমনকি সব ডিজাইনেই ফাংশন কলিং মূল ভিত্তি; তবে শুরু থেকে এটি বাস্তবায়ন করা কখনো কখনো কঠিন হতে পারে।
যেমনটি আমরা শিখেছি [পাঠ ২](../../../02-explore-agentic-frameworks) এজেন্টিক ফ্রেমওয়ার্কগুলো টুল ব্যবহার বাস্তবায়নের জন্য আগে থেকে তৈরি ভিত্তি-নির্মাণ ব্লক দেয়।
 
## এজেন্টিক ফ্রেমওয়ার্কে টুল ব্যবহারের উদাহরণ

বিভিন্ন এজেন্টিক ফ্রেমওয়ার্ক ব্যবহার করে কীভাবে টুল ব্যবহার ডিজাইন প্যাটার্ন বাস্তবায়ন করা যায়, তার কয়েকটি উদাহরণ এখানে দেওয়া হলো:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI এজেন্ট তৈরির জন্য একটি ওপেন-সোর্স AI ফ্রেমওয়ার্ক। এটি Python ফাংশনকে টুল হিসেবে সংজ্ঞায়িত করার সুযোগ দিয়ে ফাংশন কলিংয়ের প্রক্রিয়াকে সহজ করে। ফ্রেমওয়ার্কটি মডেল ও আপনার কোডের মধ্যে বারবার আদান-প্রদানের কাজ সামলায়। এর মাধ্যমে File Search এবং Code Interpreter-এর মতো আগে থেকে তৈরি টুলও ব্যবহার করা যায় `@tool` ডেকোরেটর দিয়ে। `FoundryChatClient`.

নিচের চিত্রে Microsoft Agent Framework ব্যবহার করে ফাংশন কলিংয়ের প্রক্রিয়া দেখানো হয়েছে:

![ফাংশন কলিং](../../../translated_images/bn/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework-এ টুলগুলো ডেকোরেটরযুক্ত ফাংশন হিসেবে সংজ্ঞায়িত করা হয়। আগে দেখা `get_current_time` ফাংশনটিকে আমরা `@tool` ডেকোরেটর ব্যবহার করে টুলে রূপান্তর করতে পারি। ফ্রেমওয়ার্কটি স্বয়ংক্রিয়ভাবে ফাংশন ও এর প্যারামিটারগুলো সিরিয়ালাইজ করে, এবং LLM-কে পাঠানোর জন্য স্কিমা তৈরি করে।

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

টুল আপনার নিজের কোডের ফাংশনই হতে হবে এমন নয়। Model Context Protocol (MCP, যা আলোচিত হয়েছে [পাঠ ১১](../11-agentic-protocols/README.md)) সমর্থনকারী একটি সার্ভার তার স্কিমাসহ টুলগুলো প্রকাশ করে; ফ্রেমওয়ার্কটি সেগুলো ডেকোরেটরযুক্ত ফাংশন সিরিয়ালাইজ করার মতো করেই লোড করতে পারে। `MCPStreamableHTTPTool` এমন একটি সার্ভারের সঙ্গে HTTP-র মাধ্যমে সংযোগ করে, টুলের স্কিমা পড়ে এবং স্থানীয় টুলগুলোর পাশাপাশি মডেলকে সেগুলো দেয়।

নিচের উদাহরণে ওয়েব সার্চ সার্ভারটি ব্যবহার করা হয়েছে, যা হোস্ট করেছে <a href="https://keenable.ai" target="_blank">Keenable</a>. কোনো অ্যাকাউন্ট বা API কী ছাড়াই এটি বিনামূল্যে ব্যবহার করা যায় (অনুরোধের হার IP-ভিত্তিক সীমাবদ্ধ)তাই আপনার কেবল মডেলের জন্য প্রয়োজনীয় শংসাপত্রগুলোই লাগবে। যেকোনো দূরবর্তী টুলের মতো, মডেল যে অনুসন্ধানগুলো তৈরি করে, সেগুলো ওই সার্ভারে পাঠানো হয়।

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

সার্ভারটি দুটি টুল প্রকাশ করে, `search_web_pages` এবং `fetch_page_content`. কোনো প্রশ্নের জন্য হালনাগাদ তথ্য প্রয়োজন হলে, মডেল কল করে `search_web_pages`, শিরোনাম, URL এবং পাঠ্যের স্নিপেট পায়, তারপর সেগুলো থেকে উত্তর তৈরি করে—ঠিক আগের `get_current_time` উদাহরণের মতো একই চক্রে।
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) একটি পরিচালিত পরিষেবা, আলাদা কোনো দ্বিতীয় এজেন্ট ফ্রেমওয়ার্ক নয়। টুল কোথায় চলে তা গুরুত্বপূর্ণ: Foundry Code Interpreter-এর মতো হোস্ট করা টুল চালায়, আর কাস্টম ফাংশন কল চালিয়ে তার ফল ফেরত দেওয়ার দায়িত্ব আপনার অ্যাপ্লিকেশনের। কথোপকথনে একাধিক ধাপের ইতিহাস সংরক্ষণ করা যায়; প্রচলিত thread/run API-র প্রয়োজন নেই।

Contoso-র একজন বিক্রয় বিশ্লেষকের কথা ভাবুন। একটি স্থানীয় ফাংশন অনুমোদিত বিক্রয় পরিসংখ্যান সংগ্রহ করতে পারে। এরপর একটি হোস্ট করা টুল বিশ্লেষকের ওয়ার্কস্টেশনে মডেল-উৎপন্ন কোড না চালিয়েই সেগুলো বিশ্লেষণ করতে পারে।

![কার্যক্ষেত্রে এজেন্টিক পরিষেবা](../../../translated_images/bn/agent-service-in-action.34fb465c9a84659e.webp)

নিচের উদাহরণে কৃত্রিম পরিসংখ্যান ব্যবহার করে বিশ্লেষণের ধাপটি আলাদা করে দেখানো হয়েছে। স্থায়ী এজেন্ট তৈরি না করে এটি সরাসরি প্রকল্পের Responses API-তে কল করে। [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) সমর্থিত মডেল ও অঞ্চলের প্রয়োজন হয় এবং এতে আলাদা কন্টেইনার চার্জ লাগতে পারে। এটি **বাধ্যতামূলক** নয় এই পাঠের নোটবুকের জন্য।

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

## বিশ্বস্ত AI এজেন্ট তৈরি করতে টুল ব্যবহার ডিজাইন প্যাটার্ন প্রয়োগের ক্ষেত্রে কী কী বিশেষ বিষয় বিবেচনা করতে হবে?

LLM-নির্মিত গতিশীল SQL নিয়ে একটি সাধারণ উদ্বেগ হলো নিরাপত্তা, বিশেষ করে SQL ইনজেকশন বা ডেটাবেস মুছে ফেলা কিংবা পরিবর্তন করার মতো ক্ষতিকর কাজের ঝুঁকি। এই উদ্বেগগুলো যথার্থ হলেও, ডেটাবেস অ্যাক্সেসের অনুমতি সঠিকভাবে কনফিগার করে এগুলো কার্যকরভাবে প্রশমিত করা যায়। অধিকাংশ ডেটাবেসের ক্ষেত্রে এর অর্থ হলো ডেটাবেসকে শুধু-পঠনযোগ্য হিসেবে কনফিগার করা। PostgreSQL বা Azure SQL-এর মতো ডেটাবেস পরিষেবায় অ্যাপটিকে শুধু-পঠনযোগ্য (SELECT) রোল দিতে হবে।

অ্যাপটি নিরাপদ পরিবেশে চালালে সুরক্ষা আরও বাড়ে। এন্টারপ্রাইজ পরিস্থিতিতে সাধারণত কার্যকরী সিস্টেম থেকে ডেটা বের করে রূপান্তর করে শুধু-পঠনযোগ্য ডেটাবেস বা ব্যবহারবান্ধব স্কিমাসহ ডেটা ওয়্যারহাউসে রাখা হয়। এই পদ্ধতিতে ডেটা নিরাপদ থাকে, কার্যকারিতা ও সহজে ব্যবহারের জন্য অপ্টিমাইজ করা হয়, এবং অ্যাপটির অ্যাক্সেস সীমিত ও শুধু-পঠনযোগ্য থাকে।

## নমুনা কোড

সম্পূর্ণ করুন [Foundry নোটবুক সেটআপ](../00-course-setup/README.md#verify-your-setup). Python নোটবুকে স্থানীয় টুল ফাংশন ব্যবহার করা হয়েছে; এর জন্য দূরবর্তী টুল সার্ভার বা মডেল API কী প্রয়োজন নেই।

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## টুল ব্যবহার ডিজাইন প্যাটার্ন সম্পর্কে আরও প্রশ্ন আছে?

যোগ দিন [Microsoft Foundry Discord-এ](https://discord.com/invite/ATgtXmAS5D) অন্যান্য শিক্ষার্থীদের সঙ্গে দেখা করতে, অফিস আওয়ারসে অংশ নিতে এবং AI এজেন্ট-সংক্রান্ত প্রশ্নের উত্তর পেতে।

## অতিরিক্ত রিসোর্স

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework-এর পরিচিতি</a>

## এই এজেন্টের স্মোক টেস্ট (ঐচ্ছিক)

এজেন্ট ডেপ্লয় করা শিখে নেওয়ার পর [পাঠ ১৬](../16-deploying-scalable-agents/README.md), আপনি এই পাঠের `TravelToolAgent` (এটি কি এখনও তার টুলগুলো কল করে এবং উত্তর দেয়?) দিয়ে স্মোক টেস্ট করতে পারেন [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). দেখুন [`tests/README.md`](../tests/README.md) কীভাবে এটি চালাতে হয়।

## আগের পাঠ

[এজেন্টিক ডিজাইন প্যাটার্ন বোঝা](../03-agentic-design-patterns/README.md)

## পরের পাঠ

[এজেন্টিক RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->