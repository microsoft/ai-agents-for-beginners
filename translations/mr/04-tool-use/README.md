[![चांगले AI एजंट कसे डिझाइन करावे](../../../translated_images/mr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

# टूल वापर डिझाइन पॅटर्न

टूल्स मनोरंजक आहेत, कारण त्यांमुळे AI एजंट्सना अधिक व्यापक क्षमता मिळतात. एजंट करू शकत असलेल्या कृतींचा संच मर्यादित असण्याऐवजी, टूल जोडल्यावर एजंट आता विविध प्रकारच्या कृती करू शकतो. या प्रकरणात, आपण टूल वापर डिझाइन पॅटर्न पाहू, जो AI एजंट्सना त्यांची उद्दिष्टे साध्य करण्यासाठी विशिष्ट टूल्स कशी वापरता येतात हे स्पष्ट करतो.

## परिचय

या धड्यात आपण पुढील प्रश्नांची उत्तरे शोधणार आहोत:

- टूल वापर डिझाइन पॅटर्न म्हणजे काय?
- तो कोणत्या उपयोग-प्रकरणांसाठी वापरता येतो?
- कोणते घटक/डिझाइन पॅटर्न लागू करण्यासाठी आवश्यक असलेले बांधकाम घटक आहेत?
- विश्वासार्ह AI एजंट तयार करण्यासाठी टूल वापर डिझाइन पॅटर्न वापरताना कोणत्या विशेष बाबींचा विचार करावा?

## अभ्यासाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

- टूल वापर डिझाइन पॅटर्न आणि त्याचा उद्देश स्पष्ट करणे.
- टूल वापर डिझाइन पॅटर्न लागू होणारी उपयोग-प्रकरणे ओळखणे.
- डिझाइन पॅटर्न लागू करण्यासाठी आवश्यक असलेले महत्त्वाचे घटक समजून घेणे.
- या डिझाइन पॅटर्नचा वापर करणाऱ्या AI एजंट्सची विश्वासार्हता सुनिश्चित करण्यासाठीच्या बाबी ओळखणे.

## टूल वापर डिझाइन पॅटर्न म्हणजे काय?

हा **टूल वापर डिझाइन पॅटर्न** विशिष्ट उद्दिष्टे साध्य करण्यासाठी LLMs ना बाह्य टूल्सशी संवाद साधण्याची क्षमता देण्यावर लक्ष केंद्रित करतो. टूल्स म्हणजे एजंटकडून कृती करण्यासाठी चालवता येणारा कोड. टूल हे कॅल्क्युलेटरसारखे साधे फंक्शन किंवा शेअरच्या किमती शोधणे अथवा हवामानाचा अंदाज मिळवणे यांसारख्या तृतीय-पक्ष सेवेसाठीचा API कॉल असू शकतो. AI एजंट्सच्या संदर्भात, एजंट्सकडून टूल्स चालवली जातात त्या **मॉडेलने तयार केलेल्या फंक्शन कॉल्सना**.

## तो कोणत्या उपयोग-प्रकरणांसाठी वापरता येतो?

AI एजंट्स जटिल कामे पूर्ण करण्यासाठी, माहिती मिळवण्यासाठी किंवा निर्णय घेण्यासाठी टूल्सचा उपयोग करू शकतात. डेटाबेस, वेब सेवा किंवा कोड इंटरप्रिटर यांसारख्या बाह्य प्रणालींशी गतिमान संवाद आवश्यक असलेल्या परिस्थितींमध्ये टूल वापर डिझाइन पॅटर्नचा वापर केला जातो. पुढील अनेक उपयोग-प्रकरणांसाठी ही क्षमता उपयुक्त आहे:

- **गतिमान माहिती मिळवणे:** नवीनतम डेटा मिळवण्यासाठी एजंट्स बाह्य APIs किंवा डेटाबेसची चौकशी करू शकतात (उदा., डेटा विश्लेषणासाठी SQLite डेटाबेसची चौकशी करणे, शेअरच्या किमती किंवा हवामानाची माहिती मिळवणे).
- **कोड अंमलबजावणी आणि अर्थ लावणे:** गणिती समस्या सोडवण्यासाठी, अहवाल तयार करण्यासाठी किंवा सिम्युलेशन करण्यासाठी एजंट्स कोड किंवा स्क्रिप्ट चालवू शकतात.
- **कार्यप्रवाह स्वयंचलन:** टास्क शेड्युलर, ईमेल सेवा किंवा डेटा पाइपलाइन यांसारखी टूल्स एकत्रित करून पुनरावृत्ती होणारे किंवा अनेक टप्प्यांचे कार्यप्रवाह स्वयंचलित करणे.
- **ग्राहक समर्थन:** वापरकर्त्यांच्या प्रश्नांचे निराकरण करण्यासाठी एजंट्स CRM प्रणाली, तिकीट व्यवस्थापन प्लॅटफॉर्म किंवा ज्ञानाधारांशी संवाद साधू शकतात.
- **मजकूर निर्मिती आणि संपादन:** मजकूर निर्मितीच्या कामांमध्ये मदत करण्यासाठी एजंट्स व्याकरण तपासक, मजकूर सारांशक किंवा मजकूर सुरक्षा मूल्यमापक यांसारखी टूल्स वापरू शकतात.

## कोणते घटक/टूल वापर डिझाइन पॅटर्न लागू करण्यासाठी आवश्यक असलेले बांधकाम घटक आहेत?

या बांधकाम घटकांमुळे AI एजंटला विविध प्रकारची कामे करता येतात. टूल वापर डिझाइन पॅटर्न लागू करण्यासाठी आवश्यक असलेले महत्त्वाचे घटक पाहूया:

- **फंक्शन/टूल स्कीमा**: उपलब्ध टूल्सच्या तपशीलवार व्याख्या, ज्यात फंक्शनचे नाव, उद्देश, आवश्यक पॅरामीटर्स आणि अपेक्षित आउटपुट यांचा समावेश असतो. या स्कीमांमुळे LLM ला कोणती टूल्स उपलब्ध आहेत आणि वैध विनंत्या कशा तयार करायच्या हे समजते.

- **फंक्शन अंमलबजावणी लॉजिक**: वापरकर्त्याचा हेतू आणि संभाषणाचा संदर्भ यांनुसार टूल्स कशा आणि केव्हा वापरायच्या हे नियंत्रित करते. यात प्लॅनर मॉड्यूल्स, राउटिंग यंत्रणा किंवा टूलचा वापर गतिमानपणे ठरवणारे सशर्त प्रवाह समाविष्ट असू शकतात.

- **संदेश हाताळणी प्रणाली**: वापरकर्त्याचे इनपुट, LLM चे प्रतिसाद, टूल कॉल्स आणि टूल आउटपुट यांमधील संभाषणाचा प्रवाह व्यवस्थापित करणारे घटक.

- **टूल एकत्रीकरण फ्रेमवर्क**: एजंटला विविध टूल्सशी जोडणारी पायाभूत सुविधा; ही टूल्स साधी फंक्शन्स किंवा जटिल बाह्य सेवा असू शकतात.

- **त्रुटी हाताळणी आणि प्रमाणीकरण**: टूलच्या अंमलबजावणीतील अपयश हाताळणे, पॅरामीटर्सचे प्रमाणीकरण करणे आणि अनपेक्षित प्रतिसाद व्यवस्थापित करणे यासाठीच्या यंत्रणा.

- **स्थिती व्यवस्थापन**: अनेक टप्प्यांतील संवादांमध्ये सुसंगतता राखण्यासाठी संभाषणाचा संदर्भ, टूलशी झालेले मागील संवाद आणि कायमस्वरूपी डेटा यांचा मागोवा ठेवते.

पुढे, फंक्शन/टूल कॉलिंगबद्दल अधिक सविस्तर पाहूया.
 
### फंक्शन/टूल कॉलिंग

मोठ्या भाषा मॉडेल्सना सक्षम करण्यासाठी फंक्शन कॉलिंग हा प्राथमिक मार्ग आहे (LLMs) टूल्सशी संवाद साधण्यासाठी. 'फंक्शन' आणि 'टूल' हे शब्द अनेकदा समानार्थी वापरलेले दिसतील, कारण 'फंक्शन्स' (पुन्हा वापरता येणाऱ्या कोडचे ब्लॉक्स) ही एजंट्स कामे करण्यासाठी वापरत असलेली 'टूल्स' आहेत. फंक्शनचा कोड चालवण्यासाठी, LLM ने वापरकर्त्याच्या विनंतीची फंक्शनच्या वर्णनाशी तुलना करणे आवश्यक आहे. यासाठी, उपलब्ध सर्व फंक्शन्सची वर्णने असलेली स्कीमा LLM कडे पाठवली जाते. त्यानंतर LLM त्या कामासाठी सर्वात योग्य फंक्शन निवडते आणि त्याचे नाव व आर्ग्युमेंट्स परत करते. निवडलेले फंक्शन चालवले जाते आणि त्याचा प्रतिसाद LLM कडे परत पाठवला जातो. LLM ही माहिती वापरकर्त्याच्या विनंतीला उत्तर देण्यासाठी वापरते.

एजंट्ससाठी फंक्शन कॉलिंग लागू करण्यासाठी विकासकांना पुढील गोष्टी आवश्यक असतील:

1. फंक्शन कॉलिंगला समर्थन देणारे LLM मॉडेल
2. फंक्शनची वर्णने असलेली स्कीमा
3. वर्णन केलेल्या प्रत्येक फंक्शनचा कोड

उदाहरण स्पष्ट करण्यासाठी, एका शहरातील सध्याची वेळ मिळवण्याचे उदाहरण पाहूया:

1. **फंक्शन कॉलिंगला समर्थन देणारे LLM सुरू करा:**

    सर्व मॉडेल्स फंक्शन कॉलिंगला समर्थन देत नाहीत, त्यामुळे तुम्ही वापरत असलेले LLM ते समर्थित करते याची खात्री करणे महत्त्वाचे आहे.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> फंक्शन कॉलिंगला समर्थन देते. Azure OpenAI विरुद्ध OpenAI क्लायंट सुरू करून आपण सुरुवात करू शकतो **Responses API** (स्थिर `/openai/v1/` एंडपॉइंट — अतिरिक्त `api_version` आवश्यक नाही). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **फंक्शन स्कीमा तयार करा**:

    यानंतर फंक्शनचे नाव, ते काय करते याचे वर्णन आणि फंक्शनच्या पॅरामीटर्सची नावे व वर्णने असलेली JSON स्कीमा परिभाषित करू.
    त्यानंतर ही स्कीमा घेऊन, सॅन फ्रान्सिस्कोमधील वेळ शोधण्याच्या वापरकर्त्याच्या विनंतीसह, आधी तयार केलेल्या क्लायंटकडे पाठवू. लक्षात घेण्याची महत्त्वाची बाब म्हणजे **टूल कॉल** परत मिळतो, **नाही** प्रश्नाचे अंतिम उत्तर. आधी सांगितल्याप्रमाणे, LLM कामासाठी निवडलेल्या फंक्शनचे नाव आणि त्याला दिले जाणारे आर्ग्युमेंट्स परत करते.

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
  
1. **काम पूर्ण करण्यासाठी आवश्यक असलेला फंक्शन कोड:**

    आता LLM ने कोणते फंक्शन चालवायचे ते निवडले आहे, त्यामुळे काम करणारा कोड लागू करून चालवणे आवश्यक आहे.
    Python मध्ये सध्याची वेळ मिळवण्यासाठी आपण कोड लागू करू शकतो. अंतिम परिणाम मिळवण्यासाठी response_message मधून नाव आणि आर्ग्युमेंट्स काढण्याचा कोडही लिहावा लागेल.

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

फंक्शन कॉलिंग हे जवळजवळ सर्व एजंट टूल वापर डिझाइनचा केंद्रबिंदू आहे; मात्र ते सुरुवातीपासून लागू करणे कधीकधी आव्हानात्मक असू शकते.
आपण [धडा 2](../../../02-explore-agentic-frameworks) मध्ये शिकलो त्याप्रमाणे, एजंटिक फ्रेमवर्क्स टूल वापर लागू करण्यासाठी आधीपासून तयार असलेले बांधकाम घटक पुरवतात.
 
## एजंटिक फ्रेमवर्क्ससह टूल वापराची उदाहरणे

विविध एजंटिक फ्रेमवर्क्स वापरून टूल वापर डिझाइन पॅटर्न कसा लागू करता येतो याची काही उदाहरणे येथे आहेत:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI एजंट तयार करण्यासाठीचे मुक्त-स्रोत AI फ्रेमवर्क आहे. हे तुम्हाला Python फंक्शन्सना टूल्स म्हणून परिभाषित करू देते आणि त्याद्वारे फंक्शन कॉलिंगची प्रक्रिया सोपी करते; यासाठी `@tool` डेकोरेटरचा वापर केला जातो. मॉडेल आणि तुमचा कोड यांच्यातील संदेशांची ये-जा हे फ्रेमवर्क हाताळते. तसेच, यामधून File Search आणि Code Interpreter यांसारखी आधीपासून तयार असलेली टूल्सही उपलब्ध होतात `FoundryChatClient`.

Microsoft Agent Framework वापरून फंक्शन कॉलिंगची प्रक्रिया पुढील आकृतीत दाखवली आहे:

![फंक्शन कॉलिंग](../../../translated_images/mr/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework मध्ये, डेकोरेटर लावलेल्या फंक्शन्सना टूल्स म्हणून परिभाषित केले जाते. आपण आधी पाहिलेल्या `get_current_time` फंक्शनला टूलमध्ये रूपांतरित करण्यासाठी `@tool` डेकोरेटर वापरू शकतो. हे फ्रेमवर्क फंक्शन आणि त्याचे पॅरामीटर्स आपोआप सिरियलाइज करून LLM कडे पाठवण्यासाठी स्कीमा तयार करते.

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

टूल्स तुमच्या स्वतःच्या कोडमधील फंक्शन्सच असायला हवेत असे नाही. Model Context Protocol (MCP, ज्याची माहिती [धडा 11](../11-agentic-protocols/README.md)) मध्ये दिली आहे, तो बोलणारा सर्व्हर आपल्या स्कीमांसह त्याची टूल्स प्रकाशित करतो; आणि हे फ्रेमवर्क डेकोरेटर लावलेले फंक्शन सिरियलाइज करण्याप्रमाणेच त्या लोड करू शकते. `MCPStreamableHTTPTool` अशा सर्व्हरशी HTTP द्वारे जोडले जाते, टूल स्कीमा वाचते आणि स्थानिक टूल्ससोबत त्या मॉडेलला उपलब्ध करून देते.

खालील उदाहरणात होस्ट केलेला वेब शोध सर्व्हर वापरला आहे <a href="https://keenable.ai" target="_blank">Keenable</a>. खाते किंवा API कीशिवाय तो विनामूल्य वापरता येतो (प्रति IP विनंत्यांवर मर्यादा आहेत), त्यामुळे तुम्हाला लागणारी एकमेव क्रेडेन्शियल्स तुमच्या मॉडेलसाठीची आहेत. कोणत्याही रिमोट टूलप्रमाणे, मॉडेलने तयार केलेल्या क्वेरीज त्या सर्व्हरकडे पाठवल्या जातात.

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

सर्व्हर दोन टूल्स प्रकाशित करतो, `search_web_pages` आणि `fetch_page_content`. एखाद्या प्रश्नासाठी वर्तमान माहितीची गरज असताना, मॉडेल कॉल करते `search_web_pages`, त्यातून शीर्षके, URLs आणि मजकुराचे तुकडे मिळवते आणि त्यावरून उत्तर लिहिते—हीच वरच्या `get_current_time` उदाहरणातील प्रक्रिया.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ही व्यवस्थापित सेवा आहे; दुसरे एजंट फ्रेमवर्क नाही. टूल कुठे चालते हे महत्त्वाचे असते: Foundry Code Interpreter सारखी होस्ट केलेली टूल्स चालवते, तर कस्टम फंक्शन कॉल चालवून त्याचा परिणाम परत देण्याची जबाबदारी तुमच्या अॅप्लिकेशनची असते. संभाषणाचा इतिहास अनेक टप्प्यांमध्ये साठवता येतो; पारंपरिक थ्रेड/run API ची गरज नाही.

Contoso मधील विक्री विश्लेषकाची कल्पना करा. स्थानिक फंक्शन अधिकृत विक्रीची आकडेवारी मिळवू शकते. त्यानंतर होस्ट केलेले टूल ही आकडेवारी विश्लेषित करू शकते, तेही विश्लेषकाच्या वर्कस्टेशनवर मॉडेलने तयार केलेला कोड न चालवता.

![Agentic Service प्रत्यक्ष वापरात](../../../translated_images/mr/agent-service-in-action.34fb465c9a84659e.webp)

पुढील उदाहरणात कृत्रिम आकडेवारी वापरून विश्लेषणाची पायरी स्वतंत्रपणे दाखवली आहे. कायमस्वरूपी एजंट तयार न करता, ते थेट प्रोजेक्टचा Responses API कॉल करते. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) सुसंगत मॉडेल आणि प्रदेश आवश्यक आहे आणि कंटेनरसाठी वेगळे शुल्क लागू होऊ शकते. धड्याच्या नोटबुकसाठी ते **आवश्यक** नाही.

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

## विश्वासार्ह AI एजंट तयार करण्यासाठी टूल वापर डिझाइन पॅटर्न वापरताना कोणत्या विशेष बाबींचा विचार करावा?

LLMs द्वारे गतिमानपणे तयार केलेल्या SQL बाबतची एक सामान्य चिंता म्हणजे सुरक्षा; विशेषतः SQL इंजेक्शनचा किंवा डेटाबेस हटवणे अथवा त्यात फेरफार करणे यांसारख्या दुर्भावनापूर्ण कृतींचा धोका. या चिंता रास्त असल्या, तरी डेटाबेस प्रवेश परवानग्या योग्य प्रकारे कॉन्फिगर करून त्यांचा प्रभावीपणे बचाव करता येतो. बहुतांश डेटाबेससाठी यामध्ये डेटाबेस केवळ-वाचनीय म्हणून कॉन्फिगर करणे समाविष्ट असते. PostgreSQL किंवा Azure SQL सारख्या डेटाबेस सेवांसाठी, अॅपला केवळ-वाचनीय (SELECT) भूमिका द्यावी.

अॅप सुरक्षित वातावरणात चालवल्याने संरक्षण अधिक मजबूत होते. एंटरप्राइझच्या परिस्थितींमध्ये, ऑपरेशनल प्रणालींमधून डेटा काढून त्याचे रूपांतर करून, वापरकर्त्यासाठी सोयीस्कर स्कीमा असलेल्या केवळ-वाचनीय डेटाबेसमध्ये किंवा डेटा वेअरहाउसमध्ये ठेवला जातो. या पद्धतीमुळे डेटा सुरक्षित राहतो, कार्यक्षमता आणि सुलभ प्रवेशासाठी अनुकूलित होतो, तसेच अॅपचा प्रवेश मर्यादित आणि केवळ-वाचनीय राहतो.

## नमुना कोड

पूर्ण करा [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup). Python नोटबुकमध्ये स्थानिक टूल फंक्शन्स वापरली आहेत; त्यासाठी रिमोट टूल सर्व्हर किंवा मॉडेल API कीची गरज नाही.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## टूल वापर डिझाइन पॅटर्नबद्दल आणखी प्रश्न आहेत?

सामील व्हा [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळांमध्ये सहभागी होण्यासाठी आणि तुमच्या AI एजंट्सविषयीच्या प्रश्नांची उत्तरे मिळवण्यासाठी.

## अतिरिक्त संसाधने

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service कार्यशाळा</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent कार्यशाळा</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework चा आढावा</a>

## या एजंटची स्मोक-टेस्ट (पर्यायी)

एजंट्स तैनात करायला शिकल्यानंतर [धडा 16](../16-deploying-scalable-agents/README.md), तुम्ही या धड्यातील एजंटची स्मोक-टेस्ट करू शकता: `TravelToolAgent` (तो अजूनही त्याची टूल्स कॉल करून उत्तर देतो का?) यासह [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). तो कसा चालवायचा यासाठी पाहा [`tests/README.md`](../tests/README.md) .

## मागील धडा

[एजंटिक डिझाइन पॅटर्न समजून घेणे](../03-agentic-design-patterns/README.md)

## पुढील धडा

[एजंटिक RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->