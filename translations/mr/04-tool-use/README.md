[![चांगले AI एजंट कसे डिझाइन करावेत](../../../translated_images/mr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

# टूल वापर डिझाइन पॅटर्न

टूल्स विशेष आहेत, कारण ते AI एजंट्सना अधिक व्यापक क्षमता वापरण्याची संधी देतात. एजंट करू शकणाऱ्या क्रियांची संख्या मर्यादित असण्याऐवजी, टूल जोडल्यावर तो आता अनेक प्रकारच्या क्रिया करू शकतो. या प्रकरणात, आपण टूल वापर डिझाइन पॅटर्न पाहणार आहोत. हा पॅटर्न AI एजंट्सना त्यांची उद्दिष्टे साध्य करण्यासाठी विशिष्ट टूल्स कशी वापरता येतात हे स्पष्ट करतो.

## परिचय

या धड्यात, आम्ही पुढील प्रश्नांची उत्तरे शोधणार आहोत:

- टूल वापर डिझाइन पॅटर्न म्हणजे काय?
- तो कोणत्या वापराच्या प्रकरणांसाठी लागू करता येतो?
- कोणते घटक/डिझाइन पॅटर्नची अंमलबजावणी करण्यासाठी आवश्यक बिल्डिंग ब्लॉक्स आहेत?
- विश्वासार्ह AI एजंट तयार करण्यासाठी टूल वापर डिझाइन पॅटर्न वापरताना कोणत्या विशेष बाबी लक्षात घ्याव्यात?

## शिकण्याची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

- टूल वापर डिझाइन पॅटर्न आणि त्याचा उद्देश स्पष्ट करा.
- टूल वापर डिझाइन पॅटर्न लागू होणारी वापराची प्रकरणे ओळखा.
- डिझाइन पॅटर्नची अंमलबजावणी करण्यासाठी आवश्यक मुख्य घटक समजून घ्या.
- हा डिझाइन पॅटर्न वापरणाऱ्या AI एजंट्सची विश्वासार्हता सुनिश्चित करण्यासाठी आवश्यक बाबी ओळखा.

## टूल वापर डिझाइन पॅटर्न म्हणजे काय?

हा **टूल वापर डिझाइन पॅटर्न** विशिष्ट उद्दिष्टे साध्य करण्यासाठी LLMs ना बाह्य टूल्सशी संवाद साधण्याची क्षमता देण्यावर केंद्रित आहे. टूल्स म्हणजे एजंटकडून क्रिया करण्यासाठी चालवता येणारा कोड. टूल हे कॅल्क्युलेटरसारखे साधे फंक्शन असू शकते किंवा शेअरच्या किमती शोधणे अथवा हवामानाचा अंदाज घेणे यांसारख्या तृतीय-पक्ष सेवेचा API कॉल असू शकतो. AI एजंट्सच्या संदर्भात, एजंट्सकडून टूल्स चालवली जाण्यासाठी त्यांना **मॉडेलने तयार केलेले फंक्शन कॉल**.

## तो कोणत्या वापराच्या प्रकरणांसाठी लागू करता येतो?

AI एजंट्स जटिल कामे पूर्ण करण्यासाठी, माहिती मिळवण्यासाठी किंवा निर्णय घेण्यासाठी टूल्सचा उपयोग करू शकतात. डेटाबेस, वेब सेवा किंवा कोड इंटरप्रिटर यांसारख्या बाह्य प्रणालींशी गतिमान संवाद आवश्यक असलेल्या परिस्थितींमध्ये टूल वापर डिझाइन पॅटर्नचा सहसा उपयोग केला जातो. अनेक वेगवेगळ्या वापराच्या प्रकरणांसाठी ही क्षमता उपयुक्त आहे, त्यात पुढील गोष्टींचा समावेश होतो:

- **गतिमान माहिती मिळवणे:** अद्ययावत डेटा मिळवण्यासाठी एजंट्स बाह्य APIs किंवा डेटाबेसना क्वेरी करू शकतात (उदा., डेटा विश्लेषणासाठी SQLite डेटाबेसला क्वेरी करणे, शेअरच्या किमती किंवा हवामानविषयक माहिती मिळवणे).
- **कोडची अंमलबजावणी आणि अर्थ लावणे:** गणिती समस्या सोडवण्यासाठी, अहवाल तयार करण्यासाठी किंवा सिम्युलेशन करण्यासाठी एजंट्स कोड किंवा स्क्रिप्ट्स चालवू शकतात.
- **वर्कफ्लो ऑटोमेशन:** टास्क शेड्युलर्स, ईमेल सेवा किंवा डेटा पाइपलाइन्स यांसारखी टूल्स एकत्रित करून पुनरावृत्ती होणारे किंवा अनेक टप्प्यांचे वर्कफ्लो स्वयंचलित करणे.
- **ग्राहक सहाय्य:** वापरकर्त्यांच्या प्रश्नांचे निराकरण करण्यासाठी एजंट्स CRM प्रणाली, तिकीट प्लॅटफॉर्म किंवा ज्ञानकोशांशी संवाद साधू शकतात.
- **सामग्री तयार करणे आणि संपादन:** सामग्री तयार करण्याच्या कामांत मदत करण्यासाठी एजंट्स व्याकरण तपासक, मजकूर सारांशक किंवा सामग्री सुरक्षा मूल्यमापक यांसारख्या टूल्सचा उपयोग करू शकतात.

## कोणते घटक/टूल वापर डिझाइन पॅटर्नची अंमलबजावणी करण्यासाठी आवश्यक बिल्डिंग ब्लॉक्स आहेत?

हे बिल्डिंग ब्लॉक्स AI एजंटला विविध प्रकारची कामे करण्याची क्षमता देतात. टूल वापर डिझाइन पॅटर्नची अंमलबजावणी करण्यासाठी आवश्यक असलेले मुख्य घटक पाहूया:

- **फंक्शन/टूल स्कीमा**: उपलब्ध टूल्सची तपशीलवार व्याख्या, ज्यात फंक्शनचे नाव, उद्देश, आवश्यक पॅरामीटर्स आणि अपेक्षित आउटपुट यांचा समावेश असतो. या स्कीमांमुळे LLM ला कोणती टूल्स उपलब्ध आहेत आणि वैध विनंत्या कशा तयार करायच्या हे समजते.

- **फंक्शन अंमलबजावणी लॉजिक**: वापरकर्त्याचा हेतू आणि संभाषणाचा संदर्भ यांनुसार टूल्स कधी आणि कशा वापरायच्या हे नियंत्रित करते. यात प्लॅनर मॉड्यूल्स, रूटिंग यंत्रणा किंवा टूलचा वापर गतिमानपणे ठरवणारे सशर्त प्रवाह समाविष्ट असू शकतात.

- **संदेश हाताळणी प्रणाली**: वापरकर्त्याचे इनपुट, LLM ची उत्तरे, टूल कॉल्स आणि टूल आउटपुट यांमधील संभाषणाचा प्रवाह व्यवस्थापित करणारे घटक.

- **टूल एकत्रीकरण फ्रेमवर्क**: एजंटला विविध टूल्सशी जोडणारी पायाभूत रचना—ती साधी फंक्शन्स असोत किंवा जटिल बाह्य सेवा.

- **त्रुटी हाताळणी आणि प्रमाणीकरण**: टूल चालवताना येणाऱ्या अपयशांची हाताळणी, पॅरामीटर्सचे प्रमाणीकरण आणि अनपेक्षित प्रतिसादांचे व्यवस्थापन करण्याच्या यंत्रणा.

- **स्थिती व्यवस्थापन**: अनेक टर्नमधील संवादात सुसंगतता राखण्यासाठी संभाषणाचा संदर्भ, टूल्सशी झालेले मागील परस्परसंवाद आणि कायमस्वरूपी डेटा यांचा मागोवा ठेवते.

आता फंक्शन/टूल कॉलिंग अधिक तपशीलाने पाहूया.
 
### फंक्शन/टूल कॉलिंग

मोठ्या भाषा मॉडेल्सना सक्षम करण्याचा मुख्य मार्ग म्हणजे फंक्शन कॉलिंग (LLMs) टूल्सशी संवाद साधण्यासाठी. तुम्हाला ‘फंक्शन’ आणि ‘टूल’ हे शब्द अनेकदा एकमेकांच्या जागी वापरलेले दिसतील, कारण ‘फंक्शन्स’ म्हणजे (पुन्हा वापरता येणाऱ्या कोडचे ब्लॉक्स) हीच एजंट्स कामे करण्यासाठी वापरत असलेली ‘टूल्स’ आहेत. फंक्शनचा कोड चालवण्यासाठी, LLM ने वापरकर्त्याच्या विनंतीची फंक्शनच्या वर्णनाशी तुलना करणे आवश्यक असते. यासाठी, उपलब्ध सर्व फंक्शन्सची वर्णने असलेली स्कीमा LLM कडे पाठवली जाते. त्यानंतर LLM कामासाठी सर्वात योग्य फंक्शन निवडते आणि त्याचे नाव व आर्ग्युमेंट्स परत करते. निवडलेले फंक्शन चालवले जाते आणि त्याचा प्रतिसाद LLM कडे परत पाठवला जातो. LLM ही माहिती वापरकर्त्याच्या विनंतीला उत्तर देण्यासाठी वापरते.

एजंट्ससाठी फंक्शन कॉलिंगची अंमलबजावणी करण्यासाठी डेव्हलपर्सना पुढील गोष्टी आवश्यक असतील:

1. फंक्शन कॉलिंगला सपोर्ट करणारे LLM मॉडेल
2. फंक्शनची वर्णने असलेली स्कीमा
3. वर्णन केलेल्या प्रत्येक फंक्शनचा कोड

हे स्पष्ट करण्यासाठी, एका शहरातील सध्याची वेळ मिळवण्याचे उदाहरण पाहूया:

1. **फंक्शन कॉलिंगला सपोर्ट करणारे LLM सुरू करा:**

    सर्व मॉडेल्स फंक्शन कॉलिंगला सपोर्ट करत नाहीत, त्यामुळे तुम्ही वापरत असलेले LLM हे करत असल्याची खात्री करणे महत्त्वाचे आहे.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> फंक्शन कॉलिंगला सपोर्ट करते. Azure OpenAI शी जोडलेला OpenAI क्लायंट सुरू करून आपण सुरुवात करू शकतो **Responses API** (स्थिर `/openai/v1/` एंडपॉइंट — `api_version` आवश्यक). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **फंक्शन स्कीमा तयार करा**:

    पुढे, फंक्शनचे नाव, ते काय करते याचे वर्णन आणि फंक्शनच्या पॅरामीटर्सची नावे व वर्णने असलेली JSON स्कीमा आपण परिभाषित करू.
    त्यानंतर ही स्कीमा आपण आधी तयार केलेल्या क्लायंटला देऊ आणि त्यासोबत सॅन फ्रान्सिस्कोमधील वेळ शोधण्याची वापरकर्त्याची विनंती पाठवू. लक्षात घेण्याची महत्त्वाची गोष्ट म्हणजे, परत मिळणारा प्रतिसाद हा **टूल कॉल** असतो, **नाही** प्रश्नाचे अंतिम उत्तर. आधी सांगितल्याप्रमाणे, LLM कामासाठी निवडलेल्या फंक्शनचे नाव आणि त्याला दिले जाणारे आर्ग्युमेंट्स परत करते.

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
  
1. **काम पूर्ण करण्यासाठी आवश्यक फंक्शनचा कोड:**

    आता LLM ने कोणते फंक्शन चालवायचे ते निवडले आहे, त्यामुळे काम पूर्ण करणारा कोड लिहून चालवणे आवश्यक आहे.
    Python मध्ये सध्याची वेळ मिळवण्यासाठीचा कोड आपण लिहू शकतो. अंतिम निकाल मिळवण्यासाठी response_message मधून नाव आणि आर्ग्युमेंट्स काढण्याचा कोडही लिहावा लागेल response_message अंतिम निकाल मिळवण्यासाठी.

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

फंक्शन कॉलिंग हे बहुतेक, किंवा सर्वच, एजंट टूल वापर डिझाइनच्या केंद्रस्थानी असते. मात्र, ते सुरुवातीपासून अंमलात आणणे कधीकधी आव्हानात्मक ठरू शकते.
आपण [धडा 2](../../../02-explore-agentic-frameworks) मध्ये शिकलो त्याप्रमाणे, एजंटिक फ्रेमवर्क्स टूल वापराची अंमलबजावणी करण्यासाठी आधीच तयार असलेले बिल्डिंग ब्लॉक्स देतात.
 
## एजंटिक फ्रेमवर्क्समधील टूल वापराची उदाहरणे

वेगवेगळ्या एजंटिक फ्रेमवर्क्सचा वापर करून टूल वापर डिझाइन पॅटर्नची अंमलबजावणी कशी करता येते याची काही उदाहरणे येथे आहेत:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI एजंट तयार करण्यासाठीचे एक मुक्त-स्रोत AI फ्रेमवर्क आहे. Python फंक्शन्सना `@tool` डेकोरेटर `FoundryChatClient`.

वापरून टूल्स म्हणून परिभाषित करण्याची सुविधा देऊन ते फंक्शन कॉलिंगची प्रक्रिया सोपी करते. मॉडेल आणि तुमच्या कोडमधील मागे-पुढे होणारा संवाद हे फ्रेमवर्क हाताळते. तसेच, ते

![फंक्शन कॉलिंग](../../../translated_images/mr/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework मध्ये, डेकोरेटर लावलेल्या फंक्शन्सना टूल्स म्हणून परिभाषित केले जाते. आधी पाहिलेल्या `get_current_time` फंक्शनला `@tool` डेकोरेटर वापरून आपण टूलमध्ये रूपांतरित करू शकतो. हे फ्रेमवर्क फंक्शन आणि त्याचे पॅरामीटर्स आपोआप सीरियलाइझ करून LLM कडे पाठवण्यासाठी स्कीमा तयार करते.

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

#### MCP सर्व्हरवरील टूल्स

टूल्स तुमच्या स्वतःच्या कोडमधील फंक्शन्सच असल्या पाहिजेत असे नाही. Model Context Protocol शी संवाद साधणारा सर्व्हर (MCP, ज्याचा उल्लेख [धडा 11](../11-agentic-protocols/README.md)) मध्ये केला आहे, आपली टूल्स त्यांच्या स्कीमांसह प्रकाशित करतो आणि फ्रेमवर्क त्या डेकोरेटर लावलेल्या फंक्शनप्रमाणेच लोड करू शकते. `MCPStreamableHTTPTool` अशा सर्व्हरशी HTTP द्वारे जोडते, टूल स्कीमा वाचते आणि स्थानिक टूल्ससोबत त्या मॉडेलला उपलब्ध करून देते.

खालील उदाहरणात वेब सर्च सर्व्हर वापरला आहे, जो <a href="https://keenable.ai" target="_blank">Keenable</a>वर होस्ट केलेला आहे. खाते किंवा API कीशिवाय तो विनामूल्य वापरता येतो (प्रत्येक IP साठी विनंत्यांची संख्या मर्यादित आहे)त्यामुळे तुम्हाला लागणारी एकमेव क्रेडेन्शियल्स तुमच्या मॉडेलची आहेत. कोणत्याही रिमोट टूलप्रमाणे, मॉडेलने तयार केलेल्या क्वेरीज त्या सर्व्हरकडे पाठवल्या जातात.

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

सर्व्हर दोन टूल्स प्रकाशित करतो, `search_web_pages` आणि `fetch_page_content`. एखाद्या प्रश्नासाठी अद्ययावत माहिती आवश्यक असल्यास, मॉडेल `search_web_pages`कॉल करते, त्यातून शीर्षके, URLs आणि मजकुराचे स्निपेट्स मिळवते आणि त्यांवरून उत्तर लिहिते— `get_current_time` वरील उदाहरणाप्रमाणेच.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ही व्यवस्थापित सेवा आहे, दुसरे एजंट फ्रेमवर्क नाही. टूल कुठे चालते हे महत्त्वाचे आहे: Foundry Code Interpreter सारखी होस्ट केलेली टूल्स चालवते, तर तुमच्या अॅप्लिकेशनने कस्टम फंक्शन कॉल चालवून त्याचा निकाल परत करणे आवश्यक असते. संभाषणात अनेक टर्नमधील इतिहास साठवता येतो; क्लासिक thread/run API ची गरज नाही.

Contoso मधील विक्री विश्लेषकाचा विचार करा. स्थानिक फंक्शन अधिकृत विक्रीची आकडेवारी मिळवू शकते. त्यानंतर होस्ट केलेले टूल विश्लेषकाच्या वर्कस्टेशनवर मॉडेलने तयार केलेला कोड न चालवता त्या आकडेवारीचे विश्लेषण करू शकते.

![प्रत्यक्ष वापरातील एजंटिक सेवा](../../../translated_images/mr/agent-service-in-action.34fb465c9a84659e.webp)

खालील उदाहरणात सिंथेटिक आकडेवारी वापरून विश्लेषणाची पायरी वेगळी दाखवली आहे. कायमस्वरूपी एजंट तयार न करता ते थेट प्रोजेक्टच्या Responses API ला कॉल करते. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) साठी समर्थित मॉडेल आणि प्रदेश आवश्यक आहेत आणि कंटेनरसाठी स्वतंत्र शुल्क लागू होऊ शकते. धड्याच्या नोटबुकसाठी ते **आवश्यक** नाही.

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

## विश्वासार्ह AI एजंट तयार करण्यासाठी टूल वापर डिझाइन पॅटर्न वापरताना कोणत्या विशेष बाबी लक्षात घ्याव्यात?

LLMs कडून गतिमानपणे तयार होणाऱ्या SQL संदर्भातील एक सामान्य चिंता म्हणजे सुरक्षा—विशेषतः SQL इंजेक्शनचा किंवा डेटाबेसमधील डेटा हटवणे अथवा त्यात फेरफार करणे यांसारख्या दुर्भावनापूर्ण कृतींचा धोका. या चिंता रास्त असल्या तरी, डेटाबेसच्या प्रवेश परवानग्या योग्यरीत्या कॉन्फिगर करून त्यांचे प्रभावीपणे निवारण करता येते. बहुतांश डेटाबेससाठी याचा अर्थ डेटाबेस केवळ-वाचनीय म्हणून कॉन्फिगर करणे असा होतो. PostgreSQL किंवा Azure SQL सारख्या डेटाबेस सेवांसाठी, अॅपला केवळ-वाचनीय (SELECT) भूमिका द्यावी.

अॅप सुरक्षित वातावरणात चालवल्याने संरक्षण अधिक मजबूत होते. एंटरप्राइझ परिस्थितींमध्ये, कार्यकारी प्रणालींमधील डेटा सहसा काढून त्याचे रूपांतर वापरण्यास सोयीस्कर स्कीमा असलेल्या केवळ-वाचनीय डेटाबेसमध्ये किंवा डेटा वेअरहाऊसमध्ये केले जाते. यामुळे डेटा सुरक्षित राहतो, कार्यक्षमता आणि सुलभतेसाठी अनुकूलित होतो आणि अॅपचा प्रवेश मर्यादित व केवळ-वाचनीय राहतो.

## नमुना कोड

पूर्ण करा [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup). Python नोटबुकमध्ये स्थानिक टूल फंक्शन्स वापरली आहेत; त्यासाठी रिमोट टूल सर्व्हर किंवा मॉडेल API कीची गरज नाही.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## टूल वापर डिझाइन पॅटर्नबद्दल आणखी प्रश्न आहेत?

सामील व्हा [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन तासांमध्ये सहभागी होण्यासाठी आणि तुमच्या AI एजंट्सविषयीच्या प्रश्नांची उत्तरे मिळवण्यासाठी.

## अतिरिक्त संसाधने

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ची माहिती</a>

## या एजंटची स्मोक-टेस्टिंग (ऐच्छिक)

एजंट्स तैनात करायला शिकल्यानंतर [धडा 16](../16-deploying-scalable-agents/README.md), या धड्यातील `TravelToolAgent` (ते अजूनही आपली टूल्स कॉल करून उत्तर देते का?) ची स्मोक-टेस्ट करू शकता [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). ते कसे चालवायचे यासाठी पाहा [`tests/README.md`](../tests/README.md) .

## मागील धडा

[एजंटिक डिझाइन पॅटर्न समजून घेणे](../03-agentic-design-patterns/README.md)

## पुढील धडा

[एजंटिक RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->