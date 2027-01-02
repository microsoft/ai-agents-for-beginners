[![राम्रो AI एजेन्टहरू कसरी डिजाइन गर्ने](../../../translated_images/ne/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(यो पाठको भिडियो हेर्न माथिको छविमा क्लिक गर्नुहोस्)_

# उपकरण प्रयोग डिजाइन ढाँचा

उपकरणहरू रोचक छन्, किनकि तिनले AI एजेन्टहरूलाई अझ फराकिलो क्षमता प्रदान गर्छन्। एजेन्टले गर्न सक्ने कार्यहरूको सीमित सूची हुनुको सट्टा, उपकरण थपेपछि एजेन्टले अब विभिन्न प्रकारका कार्यहरू गर्न सक्छ। यस अध्यायमा, हामी उपकरण प्रयोग डिजाइन ढाँचाबारे हेर्नेछौँ, जसले AI एजेन्टहरूले आफ्ना लक्ष्यहरू हासिल गर्न विशेष उपकरणहरू कसरी प्रयोग गर्न सक्छन् भन्ने वर्णन गर्छ।

## परिचय

यस पाठमा, हामी निम्न प्रश्नहरूको जवाफ खोज्दैछौँ:

- उपकरण प्रयोग डिजाइन ढाँचा के हो?
- यसलाई कुन-कुन प्रयोगका अवस्थाहरूमा लागू गर्न सकिन्छ?
- डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक तत्वहरू/आधारभूत निर्माण खण्डहरू के हुन्?
- विश्वासयोग्य AI एजेन्टहरू निर्माण गर्न उपकरण प्रयोग डिजाइन ढाँचा प्रयोग गर्दा ध्यान दिनुपर्ने विशेष कुराहरू के हुन्?

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईं सक्षम हुनुहुनेछ:

- उपकरण प्रयोग डिजाइन ढाँचा र यसको उद्देश्य परिभाषित गर्न।
- उपकरण प्रयोग डिजाइन ढाँचा लागू हुने प्रयोगका अवस्थाहरू पहिचान गर्न।
- डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक मुख्य तत्वहरू बुझ्न।
- यो डिजाइन ढाँचा प्रयोग गर्ने AI एजेन्टहरूको विश्वसनीयता सुनिश्चित गर्नुपर्ने कुराहरू पहिचान गर्न।

## उपकरण प्रयोग डिजाइन ढाँचा के हो?

यो **उपकरण प्रयोग डिजाइन ढाँचा** विशिष्ट लक्ष्यहरू हासिल गर्न LLM लाई बाह्य उपकरणहरूसँग अन्तरक्रिया गर्ने क्षमता प्रदान गर्नमा केन्द्रित छ। उपकरण भनेका एजेन्टले कार्यहरू गर्न चलाउन सक्ने कोड हुन्। उपकरण क्याल्कुलेटरजस्तो सरल प्रकार्य वा शेयर मूल्य खोज्ने अथवा मौसम पूर्वानुमान गर्ने तेस्रो-पक्ष सेवाको API कल हुन सक्छ। AI एजेन्टको सन्दर्भमा, एजेन्टहरूले उपकरणहरू चलाउने गरी डिजाइन गरिएको हुन्छ, र ती उपकरणहरू एजेन्टले प्राप्त गर्ने **मोडेलद्वारा उत्पन्न प्रकार्य कलहरू**.

## यसलाई कुन-कुन प्रयोगका अवस्थाहरूमा लागू गर्न सकिन्छ?

AI एजेन्टहरूले जटिल कार्यहरू पूरा गर्न, जानकारी पुनःप्राप्त गर्न वा निर्णय लिन उपकरणहरू उपयोग गर्न सक्छन्। उपकरण प्रयोग डिजाइन ढाँचा प्रायः डेटाबेस, वेब सेवाहरू वा कोड इन्टरप्रिटरजस्ता बाह्य प्रणालीहरूसँग गतिशील अन्तरक्रिया आवश्यक पर्ने अवस्थामा प्रयोग गरिन्छ। यो क्षमता निम्नलगायत विभिन्न प्रयोगका अवस्थाहरूमा उपयोगी हुन्छ:

- **गतिशील रूपमा जानकारी पुनःप्राप्ति:** एजेन्टहरूले अद्यावधिक डेटा ल्याउन बाह्य API वा डेटाबेसमा प्रश्न गर्न सक्छन् (जस्तै, डेटा विश्लेषणका लागि SQLite डेटाबेसमा प्रश्न गर्ने, शेयर मूल्य वा मौसमसम्बन्धी जानकारी ल्याउने).
- **कोड कार्यान्वयन र व्याख्या:** एजेन्टहरूले गणितीय समस्या समाधान गर्न, प्रतिवेदन तयार गर्न वा सिमुलेसन चलाउन कोड वा स्क्रिप्ट कार्यान्वयन गर्न सक्छन्।
- **कार्यप्रवाह स्वचालन:** कार्यतालिका बनाउने उपकरण, इमेल सेवा वा डेटा पाइपलाइनजस्ता उपकरणहरू एकीकृत गरेर दोहोरिने वा बहुचरणीय कार्यप्रवाहहरू स्वचालित बनाउने।
- **ग्राहक सहायता:** एजेन्टहरूले प्रयोगकर्ताका प्रश्नहरूको समाधान गर्न CRM प्रणाली, टिकटिङ प्लेटफर्म वा ज्ञान आधारहरूसँग अन्तरक्रिया गर्न सक्छन्।
- **सामग्री सिर्जना र सम्पादन:** एजेन्टहरूले सामग्री सिर्जनाका काममा सहयोग गर्न व्याकरण जाँचक, पाठ सारांशकर्ता वा सामग्री सुरक्षा मूल्याङ्कनकर्ताजस्ता उपकरणहरू उपयोग गर्न सक्छन्।

## उपकरण प्रयोग डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक तत्वहरू/आधारभूत निर्माण खण्डहरू के हुन्?

यी आधारभूत निर्माण खण्डहरूले AI एजेन्टलाई विभिन्न प्रकारका कार्यहरू गर्न सक्षम बनाउँछन्। उपकरण प्रयोग डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक मुख्य तत्वहरू हेरौँ:

- **प्रकार्य/उपकरण स्किमा**: उपलब्ध उपकरणहरूको विस्तृत परिभाषा, जसमा प्रकार्यको नाम, उद्देश्य, आवश्यक प्यारामिटर र अपेक्षित नतिजा समावेश हुन्छन्। यी स्किमाले LLM लाई कुन उपकरणहरू उपलब्ध छन् र मान्य अनुरोधहरू कसरी तयार गर्ने भन्ने बुझ्न सक्षम बनाउँछन्।

- **प्रकार्य कार्यान्वयन तर्क**: प्रयोगकर्ताको अभिप्राय र कुराकानीको सन्दर्भका आधारमा उपकरणहरू कसरी र कहिले आह्वान गरिन्छन् भन्ने निर्धारण गर्छ। यसमा योजनाकार मोड्युल, राउटिङ संयन्त्र वा उपकरणको प्रयोगलाई गतिशील रूपमा निर्धारण गर्ने ससर्त प्रवाह समावेश हुन सक्छ।

- **सन्देश व्यवस्थापन प्रणाली**: प्रयोगकर्ताका इनपुट, LLM का प्रतिक्रियाहरू, उपकरण कलहरू र उपकरणका आउटपुटहरूबीचको संवाद प्रवाह व्यवस्थापन गर्ने घटकहरू।

- **उपकरण एकीकरण ढाँचा**: सरल प्रकार्य होऊन् वा जटिल बाह्य सेवा, एजेन्टलाई विभिन्न उपकरणहरूसँग जोड्ने पूर्वाधार।

- **त्रुटि व्यवस्थापन र प्रमाणीकरण**: उपकरण कार्यान्वयनमा हुने विफलता सम्हाल्ने, प्यारामिटरहरू प्रमाणित गर्ने र अप्रत्याशित प्रतिक्रियाहरू व्यवस्थापन गर्ने संयन्त्रहरू।

- **अवस्था व्यवस्थापन**: धेरै चरणसम्म चल्ने अन्तरक्रियाहरूमा एकरूपता सुनिश्चित गर्न कुराकानीको सन्दर्भ, अघिल्ला उपकरण अन्तरक्रिया र स्थायी डेटा अभिलेख राख्छ।

अब प्रकार्य/उपकरण कलिङलाई अझ विस्तृत रूपमा हेरौँ।
 
### प्रकार्य/उपकरण कलिङ

फङ्सन कलिङ भनेको Large Language Models लाई सक्षम बनाउने प्रमुख तरिका हो (LLM हरू) उपकरणहरूसँग अन्तरक्रिया गर्न। तपाईंले प्रायः 'Function' र 'Tool' शब्दहरूलाई एकअर्काको सट्टामा प्रयोग भएको देख्नुहुनेछ, किनकि 'functions' (पुनःप्रयोग गर्न मिल्ने कोडका खण्डहरू) भनेका एजेन्टहरूले काम पूरा गर्न प्रयोग गर्ने 'उपकरण' हुन्। कुनै प्रकार्यको कोड चलाउन, LLM ले प्रयोगकर्ताको अनुरोधलाई प्रकार्यको विवरणसँग तुलना गर्नुपर्छ। यसका लागि, उपलब्ध सबै प्रकार्यहरूको विवरण समेटिएको स्किमा LLM लाई पठाइन्छ। त्यसपछि LLM ले कामका लागि सबैभन्दा उपयुक्त प्रकार्य छानेर त्यसको नाम र आर्गुमेन्टहरू फर्काउँछ। छानिएको प्रकार्य चलाइन्छ, त्यसको प्रतिक्रिया LLM लाई फिर्ता पठाइन्छ, र LLM ले उक्त जानकारी प्रयोगकर्ताको अनुरोधको जवाफ दिन प्रयोग गर्छ।

एजेन्टहरूका लागि फङ्सन कलिङ कार्यान्वयन गर्न विकासकर्तालाई यी कुराहरू चाहिन्छ:

1. फङ्सन कलिङ समर्थन गर्ने LLM मोडेल
2. प्रकार्यका विवरणहरू समेटिएको स्किमा
3. वर्णन गरिएका प्रत्येक प्रकार्यको कोड

यसलाई स्पष्ट पार्न सहरको हालको समय पत्ता लगाउने उदाहरण प्रयोग गरौँ:

1. **फङ्सन कलिङ समर्थन गर्ने LLM सुरु गर्नुहोस्:**

    सबै मोडेलले फङ्सन कलिङ समर्थन गर्दैनन्, त्यसैले तपाईंले प्रयोग गरिरहेको LLM ले यो समर्थन गर्छ कि गर्दैन भनी जाँच्नु महत्त्वपूर्ण छ।     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ले फङ्सन कलिङ समर्थन गर्छ। हामी Azure OpenAI सँग OpenAI क्लाइन्ट सुरु गरेर **Responses API** (स्थिर `/openai/v1/` एन्डपोइन्ट — कुनै `api_version` आवश्यक छैन). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **फङ्सन स्किमा सिर्जना गर्नुहोस्**:

    अब हामी प्रकार्यको नाम, त्यसले के गर्छ भन्ने विवरण, र प्रकार्यका प्यारामिटरहरूको नाम तथा विवरण समेटिएको JSON स्किमा परिभाषित गर्नेछौँ।
    त्यसपछि हामी यो स्किमा लिएर, सान फ्रान्सिस्कोको समय पत्ता लगाउने प्रयोगकर्ताको अनुरोधसँगै, पहिले सिर्जना गरिएको क्लाइन्टलाई दिनेछौँ। ध्यान दिनुपर्ने कुरा के हो भने **उपकरण कल** नतिजाका रूपमा फर्काइन्छ, **होइन** प्रश्नको अन्तिम जवाफ। माथि उल्लेख गरिएझैँ, LLM ले कामका लागि छानेको प्रकार्यको नाम र त्यसलाई दिइने आर्गुमेन्टहरू फर्काउँछ।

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
  
1. **काम पूरा गर्न आवश्यक प्रकार्यको कोड:**

    अब LLM ले कुन प्रकार्य चलाउनुपर्छ भन्ने छनोट गरिसकेपछि, काम पूरा गर्ने कोड कार्यान्वयन गर्नुपर्छ।
    हालको समय पत्ता लगाउन हामी Python मा कोड कार्यान्वयन गर्न सक्छौँ। अन्तिम नतिजा प्राप्त गर्न response_message बाट नाम र आर्गुमेन्टहरू निकाल्ने कोड पनि लेख्नुपर्नेछ।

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

फङ्सन कलिङ प्रायः सबै एजेन्ट उपकरण प्रयोग डिजाइनको मूलमा हुन्छ, तर यसलाई सुरुदेखि आफैँ कार्यान्वयन गर्नु कहिलेकाहीँ चुनौतीपूर्ण हुन सक्छ।
हामीले सिकेजस्तै, [पाठ २](../../../02-explore-agentic-frameworks) एजेन्टिक फ्रेमवर्कहरूले उपकरण प्रयोग कार्यान्वयन गर्न पूर्वनिर्मित आधारभूत निर्माण खण्डहरू उपलब्ध गराउँछन्।
 
## एजेन्टिक फ्रेमवर्कहरूसँग उपकरण प्रयोगका उदाहरणहरू

विभिन्न एजेन्टिक फ्रेमवर्क प्रयोग गरेर उपकरण प्रयोग डिजाइन ढाँचा कसरी कार्यान्वयन गर्न सकिन्छ भन्ने केही उदाहरण यहाँ छन्:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI एजेन्टहरू निर्माण गर्ने खुला-स्रोत AI फ्रेमवर्क हो। यसले Python प्रकार्यहरूलाई उपकरणका रूपमा परिभाषित गर्न दिई फङ्सन कलिङ प्रक्रिया सरल बनाउँछ, जसका लागि `@tool` डेकोरेटर प्रयोग हुन्छ। फ्रेमवर्कले मोडेल र तपाईंको कोडबीचको दोहोरो सञ्चार सम्हाल्छ। यसले `FoundryChatClient`.

मार्फत File Search र Code Interpreter जस्ता पूर्वनिर्मित उपकरणहरूमा पहुँच पनि दिन्छ। Microsoft Agent Framework मार्फत फङ्सन कलिङ गर्ने प्रक्रिया तलको चित्रमा देखाइएको छ:

![फङ्सन कलिङ](../../../translated_images/ne/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework मा, उपकरणहरू डेकोरेटर लगाइएका प्रकार्यका रूपमा परिभाषित गरिन्छन्। हामी पहिले देखेको `get_current_time` प्रकार्यलाई `@tool` डेकोरेटर प्रयोग गरेर उपकरणमा रूपान्तरण गर्न सक्छौँ। फ्रेमवर्कले प्रकार्य र त्यसका प्यारामिटरहरूलाई स्वचालित रूपमा सिरियलाइज गरी LLM मा पठाउने स्किमा बनाउँछ।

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

#### MCP सर्भरका उपकरणहरू

उपकरणहरू तपाईंको आफ्नै कोडका प्रकार्य नै हुनुपर्छ भन्ने छैन। Model Context Protocol बोल्ने सर्भरले (MCP, जसबारे [पाठ ११](../11-agentic-protocols/README.md)) मा चर्चा गरिएको छ, आफ्ना स्किमासहित उपकरणहरू प्रकाशित गर्छ, र फ्रेमवर्कले डेकोरेटर लगाइएको प्रकार्यलाई सिरियलाइज गरेझैँ तिनलाई लोड गर्न सक्छ। `MCPStreamableHTTPTool` यस्तो सर्भरसँग HTTP मार्फत जडान हुन्छ, उपकरणका स्किमा पढ्छ र कुनै पनि स्थानीय उपकरणसँगै ती मोडेललाई उपलब्ध गराउँछ।

तलको उदाहरणमा होस्ट गरिएको वेब खोज सर्भर प्रयोग गरिएको छ, जुन <a href="https://keenable.ai" target="_blank">Keenable</a>ले होस्ट गरेको हो। खाता वा API key बिना नै यो निःशुल्क प्रयोग गर्न सकिन्छ (प्रति IP अनुरोधहरूको दर सीमित गरिएको छ)त्यसैले तपाईंलाई चाहिने प्रमाणपत्र भनेका तपाईंको मोडेलका प्रमाणपत्र मात्र हुन्। अन्य कुनै पनि रिमोट उपकरणझैँ, मोडेलले तयार पारेका प्रश्नहरू उक्त सर्भरमा पठाइन्छन्।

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

सर्भरले दुईवटा उपकरण प्रकाशित गर्छ, `search_web_pages` र `fetch_page_content`। कुनै प्रश्नका लागि हालको जानकारी आवश्यक हुँदा, मोडेलले `search_web_pages`लाई कल गर्छ, शीर्षक, URL र पाठका अंशहरू प्राप्त गर्छ, अनि तिनकै आधारमा जवाफ तयार गर्छ—यो `get_current_time` माथिको उदाहरणकै जस्तो चक्र हो।
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) व्यवस्थित सेवा हो, अर्को एजेन्ट फ्रेमवर्क होइन। उपकरण कहाँ चल्छ भन्ने कुरा महत्त्वपूर्ण हुन्छ: Foundry ले Code Interpreter जस्ता होस्ट गरिएका उपकरण चलाउँछ, जबकि तपाईंको अनुप्रयोगले आफूले बनाएको फङ्सन कल चलाएर त्यसको नतिजा फर्काउनुपर्छ। संवादले विभिन्न चरणका इतिहास भण्डारण गर्न सक्छ; परम्परागत thread/run API आवश्यक पर्दैन।

Contoso का एक बिक्री विश्लेषकको कल्पना गर्नुहोस्। स्थानीय प्रकार्यले अनुमति प्राप्त बिक्रीका तथ्याङ्क ल्याउन सक्छ। त्यसपछि होस्ट गरिएको उपकरणले विश्लेषकको कार्यस्थलको कम्प्युटरमा मोडेलले उत्पन्न गरेको कोड नचलाइकन ती तथ्याङ्क विश्लेषण गर्न सक्छ।

![कार्यान्वयनमा एजेन्टिक सेवा](../../../translated_images/ne/agent-service-in-action.34fb465c9a84659e.webp)

तलको उदाहरणले कृत्रिम तथ्याङ्क प्रयोग गरेर विश्लेषण चरणलाई छुट्टै देखाउँछ। यसले स्थायी एजेन्ट सिर्जना नगरी परियोजनाको Responses API लाई सीधै कल गर्छ। [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) का लागि समर्थित मोडेल र क्षेत्र आवश्यक पर्छ, र कन्टेनरको छुट्टै शुल्क लाग्न सक्छ। यो **आवश्यक** यस पाठको नोटबुकका लागि छैन।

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

## विश्वासयोग्य AI एजेन्टहरू निर्माण गर्न उपकरण प्रयोग डिजाइन ढाँचा प्रयोग गर्दा ध्यान दिनुपर्ने विशेष कुराहरू के हुन्?

LLM ले गतिशील रूपमा तयार गरेको SQL सम्बन्धमा सुरक्षा एउटा सामान्य चिन्ता हो, विशेषगरी SQL injection वा डेटाबेस हटाउने वा छेडछाड गर्ने जस्ता दुर्भावनापूर्ण कार्यको जोखिम। यी चिन्ताहरू जायज भए पनि डेटाबेस पहुँच अनुमति ठीकसँग कन्फिगर गरेर तिनलाई प्रभावकारी रूपमा न्यूनीकरण गर्न सकिन्छ। धेरैजसो डेटाबेसका लागि यसको अर्थ डेटाबेसलाई read-only रूपमा कन्फिगर गर्नु हो। PostgreSQL वा Azure SQL जस्ता डेटाबेस सेवाहरूका लागि, एपलाई read-only (SELECT) भूमिका दिनुपर्छ।

एपलाई सुरक्षित वातावरणमा चलाउँदा सुरक्षा अझ बढ्छ। उद्यमस्तरका अवस्थामा, प्रयोगमै रहेका प्रणालीहरूबाट डेटा निकालेर रूपान्तरण गरी प्रायः प्रयोगमैत्री स्किमासहितको read-only डेटाबेस वा डेटा वेयरहाउसमा राखिन्छ। यसले डेटा सुरक्षित र कार्यक्षमता तथा पहुँचका लागि अनुकूलित भएको सुनिश्चित गर्छ, साथै एपको पहुँच सीमित र read-only हुन्छ।

## नमुना कोडहरू

पूरा गर्नुहोस् [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup)। Python नोटबुकले स्थानीय उपकरण प्रकार्यहरू प्रयोग गर्छ; यसलाई रिमोट उपकरण सर्भर वा मोडेल API key आवश्यक पर्दैन।

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## उपकरण प्रयोग डिजाइन ढाँचाहरूबारे थप प्रश्न छन्?

सामेल हुनुहोस् [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य सिक्नेहरूसँग भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र आफ्ना AI एजेन्टसम्बन्धी प्रश्नहरूको जवाफ पाउन।

## थप स्रोतहरू

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework को परिचय</a>

## यो एजेन्टको आधारभूत परीक्षण (ऐच्छिक)

एजेन्टहरू परिनियोजन गर्न सिकेपछि [पाठ १६](../16-deploying-scalable-agents/README.md)तपाईं यस पाठको `TravelToolAgent` (के यसले अझै आफ्ना उपकरणहरू कल गरेर जवाफ दिन्छ?) लाई [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)। यसलाई कसरी चलाउने भन्ने जानकारीका लागि हेर्नुहोस् [`tests/README.md`](../tests/README.md) ।

## अघिल्लो पाठ

[एजेन्टिक डिजाइन ढाँचाहरू बुझ्दै](../03-agentic-design-patterns/README.md)

## अर्को पाठ

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->