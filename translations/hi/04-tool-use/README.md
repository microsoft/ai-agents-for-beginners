[![अच्छे AI एजेंट कैसे डिज़ाइन करें](../../../translated_images/hi/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

# टूल उपयोग डिज़ाइन पैटर्न

टूल दिलचस्प हैं, क्योंकि वे AI एजेंटों को क्षमताओं की एक व्यापक श्रृंखला प्रदान करते हैं। एजेंट के पास सीमित कार्रवाइयों के बजाय, टूल जोड़ने से वह अब कई तरह की कार्रवाइयाँ कर सकता है। इस अध्याय में, हम टूल उपयोग डिज़ाइन पैटर्न देखेंगे, जो बताता है कि AI एजेंट अपने लक्ष्य हासिल करने के लिए विशिष्ट टूल का उपयोग कैसे कर सकते हैं।

## परिचय

इस पाठ में, हम निम्नलिखित प्रश्नों के उत्तर जानेंगे:

- टूल उपयोग डिज़ाइन पैटर्न क्या है?
- इसे किन उपयोग-मामलों में लागू किया जा सकता है?
- डिज़ाइन पैटर्न को लागू करने के लिए/किन तत्वों और निर्माण खंडों की आवश्यकता होती है?
- भरोसेमंद AI एजेंट बनाने के लिए टूल उपयोग डिज़ाइन पैटर्न का इस्तेमाल करते समय किन विशेष बातों पर ध्यान देना चाहिए?

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप यह कर सकेंगे:

- टूल उपयोग डिज़ाइन पैटर्न और उसके उद्देश्य को परिभाषित करना।
- ऐसे उपयोग-मामलों की पहचान करना जिनमें टूल उपयोग डिज़ाइन पैटर्न लागू होता है।
- डिज़ाइन पैटर्न को लागू करने के लिए आवश्यक प्रमुख तत्वों को समझना।
- इस डिज़ाइन पैटर्न का उपयोग करने वाले AI एजेंटों की भरोसेमंदता सुनिश्चित करने से जुड़ी बातों को पहचानना।

## टूल उपयोग डिज़ाइन पैटर्न क्या है?

यह **टूल उपयोग डिज़ाइन पैटर्न** विशिष्ट लक्ष्य हासिल करने के लिए LLMs को बाहरी टूल के साथ इंटरैक्ट करने की क्षमता देने पर केंद्रित है। टूल ऐसा कोड होते हैं जिन्हें एजेंट कार्रवाइयाँ करने के लिए निष्पादित कर सकता है। टूल कोई सरल फ़ंक्शन हो सकता है, जैसे कैलकुलेटर, या किसी तृतीय-पक्ष सेवा को की गई API कॉल, जैसे शेयर की कीमत देखना या मौसम का पूर्वानुमान। AI एजेंटों के संदर्भ में, टूल को एजेंटों द्वारा इनके जवाब में निष्पादित किए जाने के लिए डिज़ाइन किया जाता है **मॉडल द्वारा जनरेट किए गए फ़ंक्शन कॉल**.

## इसे किन उपयोग-मामलों में लागू किया जा सकता है?

AI एजेंट जटिल कार्यों को पूरा करने, जानकारी प्राप्त करने या निर्णय लेने के लिए टूल का लाभ उठा सकते हैं। टूल उपयोग डिज़ाइन पैटर्न का इस्तेमाल अक्सर उन स्थितियों में किया जाता है जिनमें बाहरी सिस्टम, जैसे डेटाबेस, वेब सेवाएँ या कोड इंटरप्रेटर के साथ गतिशील इंटरैक्शन की आवश्यकता होती है। यह क्षमता कई अलग-अलग उपयोग-मामलों में उपयोगी है, जिनमें शामिल हैं:

- **गतिशील जानकारी प्राप्त करना:** एजेंट अप-टू-डेट डेटा प्राप्त करने के लिए बाहरी API या डेटाबेस से क्वेरी कर सकते हैं (उदाहरण के लिए, डेटा विश्लेषण के लिए SQLite डेटाबेस से क्वेरी करना, शेयर की कीमतें या मौसम की जानकारी प्राप्त करना).
- **कोड निष्पादन और व्याख्या:** एजेंट गणितीय समस्याएँ हल करने, रिपोर्ट बनाने या सिमुलेशन चलाने के लिए कोड या स्क्रिप्ट निष्पादित कर सकते हैं।
- **वर्कफ़्लो ऑटोमेशन:** कार्य शेड्यूलर, ईमेल सेवाओं या डेटा पाइपलाइन जैसे टूल को एकीकृत करके दोहराए जाने वाले या कई चरणों वाले वर्कफ़्लो को स्वचालित करना।
- **ग्राहक सहायता:** एजेंट उपयोगकर्ताओं के प्रश्नों का समाधान करने के लिए CRM सिस्टम, टिकटिंग प्लेटफ़ॉर्म या नॉलेज बेस के साथ इंटरैक्ट कर सकते हैं।
- **कंटेंट बनाना और संपादित करना:** एजेंट कंटेंट बनाने के कार्यों में सहायता के लिए व्याकरण जाँचने वाले टूल, टेक्स्ट सारांशक या कंटेंट सुरक्षा मूल्यांकनकर्ताओं जैसे टूल का लाभ उठा सकते हैं।

## टूल उपयोग डिज़ाइन पैटर्न को लागू करने के लिए किन/तत्वों और निर्माण खंडों की आवश्यकता होती है?

ये निर्माण खंड AI एजेंट को कई तरह के कार्य करने में सक्षम बनाते हैं। आइए, टूल उपयोग डिज़ाइन पैटर्न को लागू करने के लिए आवश्यक प्रमुख तत्वों पर नज़र डालें:

- **फ़ंक्शन/टूल स्कीमा**: उपलब्ध टूल की विस्तृत परिभाषाएँ, जिनमें फ़ंक्शन का नाम, उद्देश्य, आवश्यक पैरामीटर और अपेक्षित आउटपुट शामिल हैं। ये स्कीमा LLM को यह समझने में सक्षम बनाते हैं कि कौन-से टूल उपलब्ध हैं और मान्य अनुरोध कैसे बनाए जाएँ।

- **फ़ंक्शन निष्पादन लॉजिक**: यह उपयोगकर्ता के इरादे और बातचीत के संदर्भ के आधार पर तय करता है कि टूल कैसे और कब लागू किए जाएँ। इसमें प्लानर मॉड्यूल, रूटिंग तंत्र या सशर्त प्रवाह शामिल हो सकते हैं, जो गतिशील रूप से टूल का उपयोग तय करते हैं।

- **संदेश प्रबंधन प्रणाली**: वे घटक जो उपयोगकर्ता के इनपुट, LLM के जवाबों, टूल कॉल और टूल आउटपुट के बीच बातचीत के प्रवाह का प्रबंधन करते हैं।

- **टूल एकीकरण फ़्रेमवर्क**: वह आधारभूत संरचना जो एजेंट को अलग-अलग टूल से जोड़ती है, चाहे वे सरल फ़ंक्शन हों या जटिल बाहरी सेवाएँ।

- **त्रुटि प्रबंधन और सत्यापन**: टूल निष्पादन में विफलताओं को संभालने, पैरामीटर मान्य करने और अप्रत्याशित जवाबों का प्रबंधन करने के तंत्र।

- **स्थिति प्रबंधन**: कई चरणों वाली बातचीत में एकरूपता सुनिश्चित करने के लिए बातचीत के संदर्भ, टूल के साथ पिछले इंटरैक्शन और स्थायी डेटा को ट्रैक करता है।

आगे, आइए फ़ंक्शन/टूल कॉलिंग को विस्तार से देखें।
 
### फ़ंक्शन/टूल कॉलिंग

फ़ंक्शन कॉलिंग वह मुख्य तरीका है जिससे हम बड़े भाषा मॉडल (LLMs) को टूल के साथ इंटरैक्ट करने में सक्षम बनाते हैं। अक्सर आप 'फ़ंक्शन' और 'टूल' शब्दों का एक-दूसरे के स्थान पर इस्तेमाल होते देखेंगे, क्योंकि 'फ़ंक्शन' (दोबारा इस्तेमाल किए जा सकने वाले कोड के ब्लॉक) वे 'टूल' हैं जिनका उपयोग एजेंट कार्य करने के लिए करते हैं। किसी फ़ंक्शन का कोड लागू करने के लिए, LLM को उपयोगकर्ता के अनुरोध की तुलना फ़ंक्शन के विवरण से करनी होती है। ऐसा करने के लिए, सभी उपलब्ध फ़ंक्शन के विवरण वाला एक स्कीमा LLM को भेजा जाता है। फिर LLM कार्य के लिए सबसे उपयुक्त फ़ंक्शन चुनता है और उसका नाम तथा आर्ग्युमेंट लौटाता है। चुना गया फ़ंक्शन लागू किया जाता है, उसका जवाब LLM को वापस भेजा जाता है, जो इस जानकारी का उपयोग करके उपयोगकर्ता के अनुरोध का जवाब देता है।

एजेंटों के लिए फ़ंक्शन कॉलिंग लागू करने हेतु डेवलपर को इन चीज़ों की आवश्यकता होगी:

1. ऐसा LLM मॉडल जो फ़ंक्शन कॉलिंग का समर्थन करता हो
2. फ़ंक्शन विवरण वाला एक स्कीमा
3. वर्णित प्रत्येक फ़ंक्शन का कोड

इसे समझाने के लिए, आइए किसी शहर में मौजूदा समय पता करने का उदाहरण लेते हैं:

1. **ऐसा LLM शुरू करें जो फ़ंक्शन कॉलिंग का समर्थन करता हो:**

    सभी मॉडल फ़ंक्शन कॉलिंग का समर्थन नहीं करते, इसलिए यह जाँचना ज़रूरी है कि आप जिस LLM का उपयोग कर रहे हैं, वह इसका समर्थन करता है या नहीं।     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> फ़ंक्शन कॉलिंग का समर्थन करता है। हम Azure OpenAI के लिए OpenAI क्लाइंट शुरू करके शुरुआत कर सकते हैं **Responses API** (स्थिर `/openai/v1/` एंडपॉइंट—किसी `api_version` की आवश्यकता नहीं). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **फ़ंक्शन स्कीमा बनाएँ**:

    इसके बाद, हम एक JSON स्कीमा परिभाषित करेंगे जिसमें फ़ंक्शन का नाम, वह क्या करता है इसका विवरण, और फ़ंक्शन पैरामीटर के नाम और विवरण होंगे।
    फिर हम यह स्कीमा पहले बनाए गए क्लाइंट को देंगे, साथ ही सैन फ़्रांसिस्को में समय पता करने का उपयोगकर्ता का अनुरोध भी देंगे। ध्यान देने वाली बात यह है कि लौटाया जाता है एक **टूल कॉल** और **नहीं** प्रश्न का अंतिम उत्तर। जैसा कि पहले बताया गया है, LLM उस फ़ंक्शन का नाम लौटाता है जिसे उसने कार्य के लिए चुना है, और वे आर्ग्युमेंट भी लौटाता है जो उसमें दिए जाएँगे।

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

    अब जब LLM ने चुन लिया है कि कौन-सा फ़ंक्शन चलाना है, तो कार्य पूरा करने वाला कोड लागू करके निष्पादित करना होगा।
    हम Python में मौजूदा समय पता करने के लिए कोड लागू कर सकते हैं। हमें इससे नाम और आर्ग्युमेंट निकालने के लिए भी कोड लिखना होगा response_message अंतिम परिणाम पाने के लिए।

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

फ़ंक्शन कॉलिंग लगभग सभी एजेंट टूल उपयोग डिज़ाइनों के केंद्र में है, लेकिन इसे शुरू से लागू करना कभी-कभी चुनौतीपूर्ण हो सकता है।
जैसा कि हमने [पाठ 2](../../../02-explore-agentic-frameworks) में सीखा, एजेंटिक फ़्रेमवर्क हमें टूल उपयोग लागू करने के लिए पहले से बने निर्माण खंड देते हैं।
 
## एजेंटिक फ़्रेमवर्क के साथ टूल उपयोग के उदाहरण

यहाँ अलग-अलग एजेंटिक फ़्रेमवर्क का उपयोग करके टूल उपयोग डिज़ाइन पैटर्न लागू करने के कुछ उदाहरण दिए गए हैं:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI एजेंट बनाने के लिए एक ओपन-सोर्स AI फ़्रेमवर्क है। यह आपको टूल को Python फ़ंक्शन के रूप में परिभाषित करने की सुविधा देकर फ़ंक्शन कॉलिंग को आसान बनाता है, जिन पर `@tool` डेकोरेटर लागू होता है। यह फ़्रेमवर्क मॉडल और आपके कोड के बीच आगे-पीछे होने वाले संचार को संभालता है। यह के माध्यम से File Search और Code Interpreter जैसे पहले से बने टूल तक पहुँच भी प्रदान करता है `FoundryChatClient`.

निम्नलिखित आरेख Microsoft Agent Framework के साथ फ़ंक्शन कॉलिंग की प्रक्रिया दर्शाता है:

![फ़ंक्शन कॉलिंग](../../../translated_images/hi/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework में, टूल को डेकोरेटर वाले फ़ंक्शन के रूप में परिभाषित किया जाता है। हम पहले देखे गए `get_current_time` फ़ंक्शन को टूल में बदलने के लिए `@tool` डेकोरेटर का उपयोग कर सकते हैं। यह फ़्रेमवर्क फ़ंक्शन और उसके पैरामीटर को अपने-आप सीरियलाइज़ करेगा और LLM को भेजने के लिए स्कीमा बनाएगा।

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

#### MCP सर्वर के टूल

टूल आपके अपने कोड के फ़ंक्शन ही हों, यह ज़रूरी नहीं है। Model Context Protocol (MCP, जिसका उल्लेख [पाठ 11](../11-agentic-protocols/README.md)) में किया गया है, बोलने वाला सर्वर अपने टूल उनके स्कीमा के साथ प्रकाशित करता है, और फ़्रेमवर्क उन्हें उसी तरह लोड कर सकता है जैसे वह डेकोरेटर वाले फ़ंक्शन को सीरियलाइज़ करता है। `MCPStreamableHTTPTool` ऐसे सर्वर से HTTP के ज़रिए जुड़ता है, टूल स्कीमा पढ़ता है और उन्हें किसी भी स्थानीय टूल के साथ मॉडल के सामने प्रस्तुत करता है।

नीचे दिया गया उदाहरण उस वेब सर्च सर्वर का उपयोग करता है जिसे होस्ट किया गया है <a href="https://keenable.ai" target="_blank">Keenable</a>। इसे बिना खाते या API key के मुफ़्त में इस्तेमाल किया जा सकता है (अनुरोधों की दर IP के आधार पर सीमित है)इसलिए आपको केवल अपने मॉडल के क्रेडेंशियल चाहिए। किसी भी रिमोट टूल की तरह, मॉडल द्वारा लिखी गई क्वेरी उस सर्वर को भेजी जाती हैं।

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

सर्वर दो टूल प्रकाशित करता है, `search_web_pages` और `fetch_page_content`। जब किसी प्रश्न के लिए मौजूदा जानकारी की ज़रूरत होती है, तो मॉडल कॉल करता है `search_web_pages`, शीर्षक, URL और टेक्स्ट के अंश प्राप्त करता है, और उनसे अपना जवाब लिखता है—यह वही चक्र है जो `get_current_time` ऊपर दिए गए उदाहरण में है।
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) एक प्रबंधित सेवा है, दूसरा एजेंट फ़्रेमवर्क नहीं। टूल कहाँ चलता है, यह मायने रखता है: Foundry, Code Interpreter जैसे होस्ट किए गए टूल चलाता है, जबकि आपके ऐप्लिकेशन को कस्टम फ़ंक्शन कॉल चलाकर उसका परिणाम लौटाना होता है। बातचीत कई चरणों के दौरान इतिहास संग्रहीत कर सकती है; क्लासिक थ्रेड/रन API की आवश्यकता नहीं है।

Contoso के एक बिक्री विश्लेषक की कल्पना करें। एक स्थानीय फ़ंक्शन बिक्री के अधिकृत आँकड़े प्राप्त कर सकता है। फिर एक होस्ट किया गया टूल उन आँकड़ों का विश्लेषण कर सकता है, बिना विश्लेषक के वर्कस्टेशन पर मॉडल द्वारा जनरेट किया गया कोड चलाए।

![कार्रवाई में एजेंटिक सेवा](../../../translated_images/hi/agent-service-in-action.34fb465c9a84659e.webp)

निम्नलिखित उदाहरण कृत्रिम आँकड़ों का उपयोग करके विश्लेषण के चरण को अलग से दिखाता है। यह स्थायी एजेंट बनाए बिना, सीधे प्रोजेक्ट के Responses API को कॉल करता है। [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) के लिए समर्थित मॉडल और क्षेत्र की आवश्यकता होती है, और इससे कंटेनर का अलग शुल्क लग सकता है। यह **आवश्यक** नहीं है पाठ की नोटबुक के लिए।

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

## भरोसेमंद AI एजेंट बनाने के लिए टूल उपयोग डिज़ाइन पैटर्न का इस्तेमाल करते समय किन विशेष बातों पर ध्यान देना चाहिए?

LLM द्वारा गतिशील रूप से जनरेट किए गए SQL को लेकर एक आम चिंता सुरक्षा है, विशेष रूप से SQL इंजेक्शन या डेटाबेस को हटाने अथवा उसमें छेड़छाड़ करने जैसी दुर्भावनापूर्ण कार्रवाइयों का जोखिम। ये चिंताएँ जायज़ हैं, लेकिन डेटाबेस की पहुँच अनुमतियाँ ठीक से कॉन्फ़िगर करके इन्हें प्रभावी ढंग से कम किया जा सकता है। अधिकांश डेटाबेस के लिए इसका अर्थ है डेटाबेस को केवल-पढ़ने के लिए कॉन्फ़िगर करना। PostgreSQL या Azure SQL जैसी डेटाबेस सेवाओं के लिए, ऐप को केवल-पढ़ने वाली (SELECT) भूमिका दी जानी चाहिए।

ऐप को सुरक्षित परिवेश में चलाने से सुरक्षा और बेहतर होती है। एंटरप्राइज़ स्थितियों में, आम तौर पर परिचालन प्रणालियों से डेटा निकालकर उसे रूपांतरित करके केवल-पढ़ने वाले डेटाबेस या डेटा वेयरहाउस में रखा जाता है, जहाँ स्कीमा का उपयोग आसान होता है। इससे यह सुनिश्चित होता है कि डेटा सुरक्षित है, प्रदर्शन और पहुँच के लिए अनुकूलित है, और ऐप की पहुँच सीमित तथा केवल-पढ़ने के लिए है।

## नमूना कोड

पूरा करें [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup)। Python नोटबुक स्थानीय टूल फ़ंक्शन का उपयोग करती है; इसे रिमोट टूल सर्वर या मॉडल API key की आवश्यकता नहीं है।

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## टूल उपयोग डिज़ाइन पैटर्न के बारे में और सवाल हैं?

जुड़ें [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य शिक्षार्थियों से मिलने, कार्यालय समय में भाग लेने और AI एजेंटों से जुड़े अपने सवालों के जवाब पाने के लिए।

## अतिरिक्त संसाधन

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service वर्कशॉप</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent वर्कशॉप</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework का परिचय</a>

## इस एजेंट का स्मोक टेस्ट (वैकल्पिक)

एजेंट डिप्लॉय करना सीखने के बाद [पाठ 16](../16-deploying-scalable-agents/README.md)में, आप इस पाठ के `TravelToolAgent` (क्या यह अब भी अपने टूल कॉल करके जवाब देता है?) का स्मोक टेस्ट कर सकते हैं [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)। देखें [`tests/README.md`](../tests/README.md) इसे चलाने का तरीका जानने के लिए।

## पिछला पाठ

[एजेंटिक डिज़ाइन पैटर्न को समझना](../03-agentic-design-patterns/README.md)

## अगला पाठ

[एजेंटिक RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->