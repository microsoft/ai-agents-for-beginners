[![अच्छे AI एजेंट कैसे डिज़ाइन करें](../../../translated_images/hi/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई तस्वीर पर क्लिक करें)_

# टूल उपयोग डिज़ाइन पैटर्न

टूल दिलचस्प हैं क्योंकि वे AI एजेंटों को अधिक व्यापक क्षमताएँ प्रदान करते हैं। एजेंट के कार्यों का सीमित सेट होने के बजाय, टूल जोड़ने से वह कई तरह के कार्य कर सकता है। इस अध्याय में हम टूल उपयोग डिज़ाइन पैटर्न देखेंगे, जो बताता है कि AI एजेंट अपने लक्ष्य हासिल करने के लिए विशिष्ट टूल का उपयोग कैसे कर सकते हैं।

## परिचय

इस पाठ में हम निम्नलिखित प्रश्नों के उत्तर जानेंगे:

- टूल उपयोग डिज़ाइन पैटर्न क्या है?
- इसे किन उपयोग मामलों में लागू किया जा सकता है?
- वे कौन से तत्व/बुनियादी घटक हैं जो इस डिज़ाइन पैटर्न को लागू करने के लिए आवश्यक हैं?
- विश्वसनीय AI एजेंट बनाने के लिए टूल उपयोग डिज़ाइन पैटर्न का उपयोग करते समय किन विशेष बातों का ध्यान रखना चाहिए?

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद आप यह कर सकेंगे:

- टूल उपयोग डिज़ाइन पैटर्न और उसके उद्देश्य को परिभाषित करना।
- उन उपयोग मामलों की पहचान करना जहाँ टूल उपयोग डिज़ाइन पैटर्न लागू होता है।
- डिज़ाइन पैटर्न को लागू करने के लिए आवश्यक प्रमुख तत्वों को समझना।
- इस डिज़ाइन पैटर्न का उपयोग करने वाले AI एजेंटों की विश्वसनीयता सुनिश्चित करने से जुड़ी बातों को पहचानना।

## टूल उपयोग डिज़ाइन पैटर्न क्या है?

यह **टूल उपयोग डिज़ाइन पैटर्न** विशिष्ट लक्ष्य हासिल करने के लिए LLM को बाहरी टूल से इंटरैक्ट करने की क्षमता देने पर केंद्रित है। टूल ऐसा कोड है जिसे एजेंट कार्य करने के लिए चला सकता है। टूल, कैलकुलेटर जैसा सरल फ़ंक्शन या शेयर की कीमत पता करने अथवा मौसम का पूर्वानुमान पाने जैसी किसी तृतीय-पक्ष सेवा की API कॉल हो सकता है। AI एजेंटों के संदर्भ में, टूल इस तरह डिज़ाइन किए जाते हैं कि एजेंट उन्हें इनके जवाब में चलाएँ: **मॉडल द्वारा जेनरेट की गई फ़ंक्शन कॉल**.

## इसे किन उपयोग मामलों में लागू किया जा सकता है?

AI एजेंट जटिल कार्य पूरे करने, जानकारी प्राप्त करने या निर्णय लेने के लिए टूल का उपयोग कर सकते हैं। टूल उपयोग डिज़ाइन पैटर्न अक्सर उन स्थितियों में इस्तेमाल होता है जहाँ डेटाबेस, वेब सेवाओं या कोड इंटरप्रेटर जैसी बाहरी प्रणालियों से गतिशील इंटरैक्शन की आवश्यकता होती है। यह क्षमता कई उपयोग मामलों में काम आती है, जिनमें शामिल हैं:

- **गतिशील जानकारी प्राप्त करना:** एजेंट अद्यतन डेटा प्राप्त करने के लिए बाहरी API या डेटाबेस से क्वेरी कर सकते हैं (जैसे, डेटा विश्लेषण के लिए SQLite डेटाबेस से क्वेरी करना, शेयर की कीमतें या मौसम की जानकारी प्राप्त करना).
- **कोड निष्पादन और व्याख्या:** एजेंट गणितीय समस्याएँ हल करने, रिपोर्ट बनाने या सिमुलेशन करने के लिए कोड या स्क्रिप्ट चला सकते हैं।
- **वर्कफ़्लो ऑटोमेशन:** टास्क शेड्यूलर, ईमेल सेवाओं या डेटा पाइपलाइन जैसे टूल एकीकृत करके बार-बार होने वाले या कई चरणों वाले वर्कफ़्लो को स्वचालित करना।
- **ग्राहक सहायता:** एजेंट उपयोगकर्ताओं के प्रश्न हल करने के लिए CRM सिस्टम, टिकटिंग प्लेटफ़ॉर्म या नॉलेज बेस से इंटरैक्ट कर सकते हैं।
- **कंटेंट बनाना और संपादित करना:** एजेंट कंटेंट बनाने में सहायता के लिए व्याकरण जाँचने, टेक्स्ट का सारांश बनाने या कंटेंट की सुरक्षा जाँचने वाले टूल का उपयोग कर सकते हैं।

## वे कौन से तत्व/बुनियादी घटक हैं जो टूल उपयोग डिज़ाइन पैटर्न को लागू करने के लिए आवश्यक हैं?

ये बुनियादी घटक AI एजेंट को कई तरह के कार्य करने में सक्षम बनाते हैं। आइए टूल उपयोग डिज़ाइन पैटर्न को लागू करने के लिए आवश्यक प्रमुख तत्व देखें:

- **फ़ंक्शन/टूल स्कीमा**: उपलब्ध टूल की विस्तृत परिभाषाएँ, जिनमें फ़ंक्शन का नाम, उद्देश्य, आवश्यक पैरामीटर और अपेक्षित आउटपुट शामिल हैं। ये स्कीमा LLM को समझने में मदद करते हैं कि कौन से टूल उपलब्ध हैं और वैध अनुरोध कैसे बनाए जाएँ।

- **फ़ंक्शन निष्पादन लॉजिक**: यह निर्धारित करता है कि उपयोगकर्ता के इरादे और बातचीत के संदर्भ के आधार पर टूल कैसे और कब चलाए जाएँ। इसमें प्लानर मॉड्यूल, रूटिंग तंत्र या सशर्त प्रवाह शामिल हो सकते हैं जो गतिशील रूप से टूल का उपयोग तय करते हैं।

- **संदेश प्रबंधन प्रणाली**: वे घटक जो उपयोगकर्ता इनपुट, LLM के जवाबों, टूल कॉल और टूल आउटपुट के बीच बातचीत का प्रवाह प्रबंधित करते हैं।

- **टूल एकीकरण फ़्रेमवर्क**: वह इंफ़्रास्ट्रक्चर जो एजेंट को विभिन्न टूल से जोड़ता है, चाहे वे सरल फ़ंक्शन हों या जटिल बाहरी सेवाएँ।

- **त्रुटि प्रबंधन और सत्यापन**: टूल निष्पादन में विफलताओं को संभालने, पैरामीटर सत्यापित करने और अप्रत्याशित जवाबों को प्रबंधित करने के तंत्र।

- **स्टेट प्रबंधन**: कई चरणों वाली बातचीत में एकरूपता सुनिश्चित करने के लिए बातचीत के संदर्भ, टूल के साथ पिछले इंटरैक्शन और स्थायी डेटा पर नज़र रखता है।

आगे, आइए फ़ंक्शन/टूल कॉलिंग को विस्तार से देखें।
 
### फ़ंक्शन/टूल कॉलिंग

फ़ंक्शन कॉलिंग वह मुख्य तरीका है जिससे हम बड़े भाषा मॉडलों (LLM) को टूल से इंटरैक्ट करने में सक्षम बनाते हैं। अक्सर 'फ़ंक्शन' और 'टूल' एक-दूसरे के स्थान पर इस्तेमाल होते हैं, क्योंकि 'फ़ंक्शन' (पुनः उपयोग योग्य कोड के खंड) ही वे 'टूल' हैं जिनसे एजेंट कार्य करते हैं। किसी फ़ंक्शन का कोड चलाने के लिए LLM को उपयोगकर्ता के अनुरोध की तुलना फ़ंक्शन के विवरण से करनी होती है। इसके लिए सभी उपलब्ध फ़ंक्शन के विवरण वाला स्कीमा LLM को भेजा जाता है। फिर LLM कार्य के लिए सबसे उपयुक्त फ़ंक्शन चुनता है और उसका नाम तथा आर्ग्युमेंट लौटाता है। चुना गया फ़ंक्शन चलाया जाता है और उसका जवाब LLM को वापस भेजा जाता है, जो उस जानकारी से उपयोगकर्ता के अनुरोध का जवाब देता है।

डेवलपर को एजेंटों के लिए फ़ंक्शन कॉलिंग लागू करने हेतु इन चीज़ों की आवश्यकता होगी:

1. फ़ंक्शन कॉलिंग का समर्थन करने वाला LLM मॉडल
2. फ़ंक्शन विवरण वाला स्कीमा
3. वर्णित प्रत्येक फ़ंक्शन का कोड

इसे समझाने के लिए किसी शहर का वर्तमान समय प्राप्त करने का उदाहरण लेते हैं:

1. **फ़ंक्शन कॉलिंग का समर्थन करने वाला LLM इनिशियलाइज़ करें:**

    सभी मॉडल फ़ंक्शन कॉलिंग का समर्थन नहीं करते, इसलिए यह जाँचना ज़रूरी है कि आपका LLM इसका समर्थन करता है।     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> फ़ंक्शन कॉलिंग का समर्थन करता है। हम Azure OpenAI की इस API के लिए OpenAI क्लाइंट इनिशियलाइज़ करके शुरुआत कर सकते हैं: **Responses API** (स्थिर `/openai/v1/` एंडपॉइंट — किसी `api_version` की आवश्यकता नहीं है). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **फ़ंक्शन स्कीमा बनाएँ**:

    इसके बाद हम एक JSON स्कीमा परिभाषित करेंगे जिसमें फ़ंक्शन का नाम, उसके काम का विवरण और उसके पैरामीटर के नाम तथा विवरण होंगे।
    फिर हम इस स्कीमा को पहले बनाए गए क्लाइंट को, San Francisco का समय पता करने के उपयोगकर्ता अनुरोध के साथ भेजेंगे। ध्यान देने वाली महत्वपूर्ण बात यह है कि जवाब में **टूल कॉल** लौटाई जाती है, **न कि** प्रश्न का अंतिम उत्तर। जैसा पहले बताया गया है, LLM कार्य के लिए चुने गए फ़ंक्शन का नाम और उसे दिए जाने वाले आर्ग्युमेंट लौटाता है।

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
  
1. **कार्य पूरा करने के लिए आवश्यक फ़ंक्शन कोड:**

    अब जबकि LLM ने चुन लिया है कि कौन सा फ़ंक्शन चलाना है, कार्य करने वाला कोड लागू और निष्पादित करना होगा।
    हम Python में वर्तमान समय प्राप्त करने का कोड लिख सकते हैं। हमें अंतिम परिणाम प्राप्त करने के लिए response_message से नाम और आर्ग्युमेंट निकालने का कोड भी लिखना होगा।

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

फ़ंक्शन कॉलिंग अधिकांश, यदि सभी नहीं, तो एजेंट टूल उपयोग डिज़ाइन का मूल है। हालाँकि, इसे शुरू से लागू करना कभी-कभी चुनौतीपूर्ण हो सकता है।
जैसा हमने सीखा था [पाठ 2](../../../02-explore-agentic-frameworks) में, एजेंटिक फ़्रेमवर्क टूल उपयोग लागू करने के लिए पहले से बने बुनियादी घटक प्रदान करते हैं।
 
## एजेंटिक फ़्रेमवर्क के साथ टूल उपयोग के उदाहरण

विभिन्न एजेंटिक फ़्रेमवर्क का उपयोग करके टूल उपयोग डिज़ाइन पैटर्न लागू करने के कुछ उदाहरण यहाँ दिए गए हैं:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI एजेंट बनाने के लिए एक ओपन-सोर्स AI फ़्रेमवर्क है। यह आपको टूल को Python फ़ंक्शन के रूप में इस डेकोरेटर के साथ परिभाषित करने देकर फ़ंक्शन कॉलिंग का उपयोग आसान बनाता है: `@tool` डेकोरेटर। फ़्रेमवर्क मॉडल और आपके कोड के बीच दोनों दिशाओं में संचार संभालता है। यह इसके माध्यम से File Search और Code Interpreter जैसे पहले से बने टूल का एक्सेस भी प्रदान करता है: `FoundryChatClient`.

नीचे दिया गया आरेख Microsoft Agent Framework के साथ फ़ंक्शन कॉलिंग की प्रक्रिया दिखाता है:

![फ़ंक्शन कॉलिंग](../../../translated_images/hi/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework में टूल डेकोरेटर लगे फ़ंक्शन के रूप में परिभाषित होते हैं। हम पहले देखे गए `get_current_time` फ़ंक्शन को इस डेकोरेटर का उपयोग करके टूल में बदल सकते हैं: `@tool` डेकोरेटर। फ़्रेमवर्क फ़ंक्शन और उसके पैरामीटर को अपने आप सीरियलाइज़ करके LLM को भेजने के लिए स्कीमा बनाता है।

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

#### MCP सर्वर से टूल

ज़रूरी नहीं कि टूल आपके अपने कोड में मौजूद फ़ंक्शन ही हों। Model Context Protocol का उपयोग करने वाला सर्वर (MCP, जिसकी चर्चा की गई है [पाठ 11](../11-agentic-protocols/README.md)) में, अपने टूल उनके स्कीमा के साथ प्रकाशित करता है और फ़्रेमवर्क उन्हें उसी तरह लोड कर सकता है जैसे वह डेकोरेटर लगे फ़ंक्शन को सीरियलाइज़ करता है। `MCPStreamableHTTPTool` ऐसे सर्वर से HTTP के माध्यम से जुड़ता है, टूल स्कीमा पढ़ता है और उन्हें स्थानीय टूल के साथ मॉडल को उपलब्ध कराता है।

नीचे दिया गया उदाहरण इस संस्था द्वारा होस्ट किए गए वेब सर्च सर्वर का उपयोग करता है: <a href="https://keenable.ai" target="_blank">Keenable</a>। इसे बिना खाते या API कुंजी के निःशुल्क इस्तेमाल किया जा सकता है (प्रति IP अनुरोधों की दर सीमित है), इसलिए आपको केवल अपने मॉडल के क्रेडेंशियल चाहिए। किसी भी रिमोट टूल की तरह, मॉडल द्वारा लिखी गई क्वेरी उस सर्वर को भेजी जाती हैं।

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

सर्वर दो टूल प्रकाशित करता है, `search_web_pages` और `fetch_page_content`। जब किसी प्रश्न के लिए वर्तमान जानकारी चाहिए होती है, तो मॉडल इसे कॉल करता है: `search_web_pages`, और जवाब में शीर्षक, URL और टेक्स्ट के अंश पाकर उनसे अपना उत्तर लिखता है। यह वही चक्र है जो ऊपर दिए गए `get_current_time` उदाहरण में है।
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) एक प्रबंधित सेवा है, दूसरा एजेंट फ़्रेमवर्क नहीं। टूल कहाँ चलता है, यह महत्वपूर्ण है: Foundry, Code Interpreter जैसे होस्ट किए गए टूल चलाता है, जबकि कस्टम फ़ंक्शन कॉल आपके एप्लिकेशन को चलाकर उसका परिणाम लौटाना होता है। बातचीत कई चरणों का इतिहास सहेज सकती है; क्लासिक thread/run API की आवश्यकता नहीं है।

मान लीजिए Contoso में एक बिक्री विश्लेषक है। स्थानीय फ़ंक्शन अधिकृत बिक्री आँकड़े प्राप्त कर सकता है। फिर होस्ट किया गया टूल विश्लेषक के वर्कस्टेशन पर मॉडल द्वारा जेनरेट किया गया कोड चलाए बिना उन आँकड़ों का विश्लेषण कर सकता है।

![एजेंटिक सेवा का कार्य](../../../translated_images/hi/agent-service-in-action.34fb465c9a84659e.webp)

निम्न उदाहरण काल्पनिक आँकड़ों का उपयोग करके केवल विश्लेषण चरण दिखाता है। यह स्थायी एजेंट बनाए बिना सीधे प्रोजेक्ट की Responses API को कॉल करता है। [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) के लिए समर्थित मॉडल और क्षेत्र आवश्यक हैं और इसके लिए अलग से कंटेनर शुल्क लग सकता है। यह **आवश्यक नहीं** है पाठ की नोटबुक के लिए।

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

## विश्वसनीय AI एजेंट बनाने के लिए टूल उपयोग डिज़ाइन पैटर्न का उपयोग करते समय किन विशेष बातों का ध्यान रखना चाहिए?

LLM द्वारा गतिशील रूप से जेनरेट किए गए SQL के संबंध में एक आम चिंता सुरक्षा है, विशेषकर SQL इंजेक्शन या डेटाबेस को हटाने अथवा उससे छेड़छाड़ करने जैसी दुर्भावनापूर्ण कार्रवाइयों का जोखिम। ये चिंताएँ उचित हैं, लेकिन डेटाबेस एक्सेस अनुमतियों को सही ढंग से कॉन्फ़िगर करके इन्हें प्रभावी रूप से कम किया जा सकता है। अधिकांश डेटाबेस के लिए इसका अर्थ डेटाबेस को केवल पढ़ने योग्य कॉन्फ़िगर करना है। PostgreSQL या Azure SQL जैसी डेटाबेस सेवाओं के लिए ऐप को केवल पढ़ने की अनुमति वाली (SELECT) भूमिका दी जानी चाहिए।

ऐप को सुरक्षित वातावरण में चलाने से सुरक्षा और बढ़ती है। एंटरप्राइज़ परिदृश्यों में डेटा आमतौर पर परिचालन प्रणालियों से निकालकर उपयोगकर्ता-अनुकूल स्कीमा वाले केवल पढ़ने योग्य डेटाबेस या डेटा वेयरहाउस में रूपांतरित किया जाता है। यह तरीका सुनिश्चित करता है कि डेटा सुरक्षित हो, प्रदर्शन और पहुँच के लिए अनुकूलित हो और ऐप को सीमित, केवल पढ़ने की पहुँच मिले।

## नमूना कोड

पूरा करें [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup)। Python नोटबुक स्थानीय टूल फ़ंक्शन का उपयोग करती है; इसे रिमोट टूल सर्वर या मॉडल API कुंजी की आवश्यकता नहीं है।

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## टूल उपयोग डिज़ाइन पैटर्न के बारे में और प्रश्न हैं?

जुड़ें [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) से, जहाँ आप अन्य शिक्षार्थियों से मिल सकते हैं, कार्यालय समय के सत्रों में भाग ले सकते हैं और AI एजेंटों से जुड़े अपने प्रश्नों के उत्तर पा सकते हैं।

## अतिरिक्त संसाधन

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework का अवलोकन</a>

## इस एजेंट का स्मोक टेस्ट (वैकल्पिक)

एजेंट डिप्लॉय करना सीखने के बाद [पाठ 16](../16-deploying-scalable-agents/README.md)में, आप इस पाठ के इस एजेंट का स्मोक टेस्ट कर सकते हैं: `TravelToolAgent` (क्या यह अब भी अपने टूल को कॉल करता है और जवाब देता है?) इसके साथ: [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)। देखें [`tests/README.md`](../tests/README.md) कि इसे कैसे चलाना है।

## पिछला पाठ

[एजेंटिक डिज़ाइन पैटर्न समझना](../03-agentic-design-patterns/README.md)

## अगला पाठ

[एजेंटिक RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->