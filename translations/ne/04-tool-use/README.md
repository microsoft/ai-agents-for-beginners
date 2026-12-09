[![राम्रो AI एजेन्टहरू कसरी डिजाइन गर्ने](../../../translated_images/ne/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(यो पाठको भिडियो हेर्न माथिको तस्बिरमा क्लिक गर्नुहोस्)_

# उपकरण प्रयोग डिजाइन ढाँचा

उपकरणहरू रोचक छन्, किनकि तिनले AI एजेन्टहरूलाई अझ व्यापक क्षमता प्रदान गर्छन्। एजेन्टले गर्न सक्ने सीमित कार्यहरूको सट्टा, उपकरण थपेपछि एजेन्टले विभिन्न प्रकारका कार्य गर्न सक्छ। यस अध्यायमा हामी उपकरण प्रयोग डिजाइन ढाँचाबारे हेर्नेछौँ, जसले AI एजेन्टहरूले आफ्ना लक्ष्य हासिल गर्न विशिष्ट उपकरण कसरी प्रयोग गर्न सक्छन् भन्ने वर्णन गर्छ।

## परिचय

यस पाठमा हामी निम्न प्रश्नहरूको जवाफ खोज्नेछौँ:

- उपकरण प्रयोग डिजाइन ढाँचा के हो?
- यसलाई कुन-कुन प्रयोगका लागि लागू गर्न सकिन्छ?
- डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक/तत्त्वहरू र आधारभूत संरचनाहरू के-के हुन्?
- विश्वसनीय AI एजेन्टहरू निर्माण गर्न उपकरण प्रयोग डिजाइन ढाँचा प्रयोग गर्दा कुन विशेष कुराहरूमा ध्यान दिनुपर्छ?

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईंले:

- उपकरण प्रयोग डिजाइन ढाँचा र यसको उद्देश्य परिभाषित गर्न सक्नुहुनेछ।
- उपकरण प्रयोग डिजाइन ढाँचा लागू गर्न सकिने प्रयोगहरू पहिचान गर्न सक्नुहुनेछ।
- डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक मुख्य तत्त्वहरू बुझ्न सक्नुहुनेछ।
- यो डिजाइन ढाँचा प्रयोग गर्ने AI एजेन्टहरूको विश्वसनीयता सुनिश्चित गर्ने विचारहरू पहिचान गर्न सक्नुहुनेछ।

## उपकरण प्रयोग डिजाइन ढाँचा के हो?

यो **उपकरण प्रयोग डिजाइन ढाँचा** ले LLM लाई निश्चित लक्ष्य हासिल गर्न बाह्य उपकरणहरूसँग अन्तरक्रिया गर्ने क्षमता प्रदान गर्छ। उपकरण भनेको एजेन्टले कार्य गर्न चलाउन सक्ने कोड हो। उपकरण क्याल्कुलेटरजस्तो सामान्य प्रकार्य हुन सक्छ, वा सेयर मूल्य खोज्ने अथवा मौसमको पूर्वानुमान दिने तेस्रो-पक्ष सेवाको API कल हुन सक्छ। AI एजेन्टको सन्दर्भमा, उपकरणहरू एजेन्टले प्रतिक्रिया स्वरूप चलाउने गरी डिजाइन गरिएका हुन्छन् **मोडेलद्वारा उत्पन्न प्रकार्य कलहरू**.

## यसलाई कुन-कुन प्रयोगका लागि लागू गर्न सकिन्छ?

AI एजेन्टहरूले जटिल कार्य पूरा गर्न, जानकारी प्राप्त गर्न वा निर्णय गर्न उपकरणहरूको उपयोग गर्न सक्छन्। डेटाबेस, वेब सेवाहरू वा कोड इन्टरप्रिटरजस्ता बाह्य प्रणालीहरूसँग गतिशील अन्तरक्रिया गर्नुपर्ने अवस्थामा उपकरण प्रयोग डिजाइन ढाँचा प्रायः प्रयोग गरिन्छ। यो क्षमता विभिन्न प्रयोगहरूमा उपयोगी हुन्छ, जस्तै:

- **गतिशील जानकारी प्राप्ति:** एजेन्टहरूले अद्यावधिक डेटा प्राप्त गर्न बाह्य API वा डेटाबेसमा क्वेरी गर्न सक्छन् (उदाहरणका लागि, डेटा विश्लेषणका लागि SQLite डेटाबेसमा क्वेरी गर्ने, सेयर मूल्य वा मौसमसम्बन्धी जानकारी प्राप्त गर्ने).
- **कोड कार्यान्वयन र व्याख्या:** एजेन्टहरूले गणितीय समस्या समाधान गर्न, प्रतिवेदन बनाउन वा सिमुलेसन चलाउन कोड वा स्क्रिप्ट कार्यान्वयन गर्न सक्छन्।
- **कार्यप्रवाह स्वचालन:** कार्यतालिका बनाउने उपकरण, इमेल सेवा वा डेटा पाइपलाइनजस्ता उपकरण एकीकृत गरेर दोहोरिने वा बहु-चरणीय कार्यप्रवाह स्वचालित बनाउने।
- **ग्राहक सहायता:** एजेन्टहरूले प्रयोगकर्ताका प्रश्नहरू समाधान गर्न CRM प्रणाली, टिकटिङ प्लेटफर्म वा ज्ञान आधारसँग अन्तरक्रिया गर्न सक्छन्।
- **सामग्री सिर्जना र सम्पादन:** एजेन्टहरूले सामग्री सिर्जना गर्न मद्दतका लागि व्याकरण जाँच्ने, पाठको सारांश बनाउने वा सामग्री सुरक्षाको मूल्याङ्कन गर्ने उपकरण उपयोग गर्न सक्छन्।

## तत्त्वहरू/उपकरण प्रयोग डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक आधारभूत संरचनाहरू के-के हुन्?

यी आधारभूत संरचनाहरूले AI एजेन्टलाई विभिन्न प्रकारका कार्य गर्न सक्षम बनाउँछन्। उपकरण प्रयोग डिजाइन ढाँचा कार्यान्वयन गर्न आवश्यक मुख्य तत्त्वहरू हेरौँ:

- **प्रकार्य/उपकरणका स्किमाहरू**: उपलब्ध उपकरणहरूका विस्तृत परिभाषाहरू, जसमा प्रकार्यको नाम, उद्देश्य, आवश्यक प्यारामिटरहरू र अपेक्षित आउटपुट समावेश हुन्छन्। यी स्किमाले LLM लाई उपलब्ध उपकरणहरू र मान्य अनुरोध कसरी तयार गर्ने भन्ने बुझ्न मद्दत गर्छन्।

- **प्रकार्य कार्यान्वयन तर्क**: प्रयोगकर्ताको आशय र कुराकानीको सन्दर्भका आधारमा उपकरण कहिले र कसरी आह्वान गर्ने भन्ने निर्धारण गर्छ। यसमा योजनाकार मोड्युल, राउटिङ संयन्त्र वा उपकरणको प्रयोग गतिशील रूपमा निर्धारण गर्ने ससर्त प्रवाह समावेश हुन सक्छन्।

- **सन्देश व्यवस्थापन प्रणाली**: प्रयोगकर्ताका इनपुट, LLM का जवाफ, उपकरण कल र उपकरणका आउटपुटबीचको कुराकानी प्रवाह व्यवस्थापन गर्ने अवयवहरू।

- **उपकरण एकीकरण संरचना**: एजेन्टलाई विभिन्न उपकरणसँग जोड्ने पूर्वाधार, चाहे ती सामान्य प्रकार्य हुन् वा जटिल बाह्य सेवाहरू।

- **त्रुटि व्यवस्थापन र प्रमाणीकरण**: उपकरण कार्यान्वयनका विफलता व्यवस्थापन गर्ने, प्यारामिटर प्रमाणीकरण गर्ने र अप्रत्याशित जवाफ सम्हाल्ने संयन्त्रहरू।

- **अवस्था व्यवस्थापन**: बहु-चरणीय अन्तरक्रियामा एकरूपता सुनिश्चित गर्न कुराकानीको सन्दर्भ, अघिल्ला उपकरण अन्तरक्रिया र स्थायी डेटा अभिलेख राख्छ।

अब प्रकार्य/उपकरण कल गर्ने प्रक्रियालाई थप विस्तारमा हेरौँ।
 
### प्रकार्य/उपकरण कल

ठूला भाषा मोडेलहरूलाई सक्षम बनाउने मुख्य तरिका प्रकार्य कलिङ हो (LLM हरू) उपकरणहरूसँग अन्तरक्रिया गर्न। तपाईंले प्रायः ‘प्रकार्य’ र ‘उपकरण’ शब्दहरू एकअर्काको सट्टामा प्रयोग भएको देख्नुहुनेछ, किनकि ‘प्रकार्यहरू’ (पुनः प्रयोग गर्न मिल्ने कोडका खण्डहरू) एजेन्टहरूले काम सम्पन्न गर्न प्रयोग गर्ने ‘उपकरण’ हुन्। प्रकार्यको कोड चलाउन, LLM ले प्रयोगकर्ताको अनुरोधलाई प्रकार्यको विवरणसँग तुलना गर्नुपर्छ। यसका लागि उपलब्ध सबै प्रकार्यका विवरण समेटिएको स्किमा LLM लाई पठाइन्छ। त्यसपछि LLM ले कार्यका लागि सबैभन्दा उपयुक्त प्रकार्य चयन गर्छ र त्यसको नाम तथा आर्गुमेन्ट फर्काउँछ। चयन गरिएको प्रकार्य चलाइन्छ, त्यसको जवाफ LLM लाई फिर्ता पठाइन्छ, र LLM ले त्यो जानकारी प्रयोग गरेर प्रयोगकर्ताको अनुरोधको जवाफ दिन्छ।

एजेन्टका लागि प्रकार्य कलिङ कार्यान्वयन गर्न विकासकर्ताहरूलाई यी कुरा आवश्यक पर्छन्:

1. प्रकार्य कलिङलाई समर्थन गर्ने LLM मोडेल
2. प्रकार्यका विवरण समेटिएको स्किमा
3. वर्णन गरिएका प्रत्येक प्रकार्यको कोड

यसलाई देखाउन सहरको हालको समय प्राप्त गर्ने उदाहरण लिऔँ:

1. **प्रकार्य कलिङलाई समर्थन गर्ने LLM सुरु गर्नुहोस्:**

    सबै मोडेलले प्रकार्य कलिङलाई समर्थन गर्दैनन्, त्यसैले तपाईंले प्रयोग गरिरहेको LLM ले यसलाई समर्थन गर्छ कि गर्दैन जाँच्नु महत्त्वपूर्ण छ।     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ले प्रकार्य कलिङलाई समर्थन गर्छ। हामी Azure OpenAI सँग OpenAI क्लाइन्ट सुरु गरेर **Responses API** (स्थिर `/openai/v1/` एन्डपोइन्ट— `api_version` आवश्यक छैन). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **प्रकार्य स्किमा सिर्जना गर्नुहोस्**:

    त्यसपछि हामी प्रकार्यको नाम, प्रकार्यले के गर्छ भन्ने विवरण, र प्रकार्यका प्यारामिटरका नाम तथा विवरण समेटिएको JSON स्किमा परिभाषित गर्नेछौँ।
    त्यसपछि हामी यो स्किमा पहिले सिर्जना गरिएको क्लाइन्टलाई पठाउनेछौँ, साथै सान फ्रान्सिस्कोको समय पत्ता लगाउन प्रयोगकर्ताको अनुरोध पनि पठाउनेछौँ। ध्यान दिनुपर्ने कुरा के हो भने, फर्काइने वस्तु **उपकरण कल** हो, **होइन** प्रश्नको अन्तिम जवाफ। अघि उल्लेख गरिएझैँ, LLM ले कार्यका लागि चयन गरेको प्रकार्यको नाम र त्यसमा पठाइने आर्गुमेन्ट फर्काउँछ।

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
  
1. **कार्य पूरा गर्न आवश्यक प्रकार्यको कोड:**

    अब LLM ले चलाउनुपर्ने प्रकार्य चयन गरिसकेपछि, कार्य पूरा गर्ने कोड कार्यान्वयन गरी चलाउनुपर्छ।
    हामी Python मा हालको समय प्राप्त गर्ने कोड कार्यान्वयन गर्न सक्छौँ। अन्तिम नतिजा प्राप्त गर्न response_message बाट नाम र आर्गुमेन्ट निकाल्ने कोड पनि लेख्नुपर्ने हुन्छ।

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

प्रकार्य कलिङ लगभग सबै एजेन्टका उपकरण प्रयोग डिजाइनको मूलमा हुन्छ, तर यसलाई सुरुदेखि आफैँ कार्यान्वयन गर्नु कहिलेकाहीँ चुनौतीपूर्ण हुन सक्छ।
हामीले [पाठ २](../../../02-explore-agentic-frameworks) मा सिकेझैँ, एजेन्टिक फ्रेमवर्कहरूले उपकरण प्रयोग कार्यान्वयन गर्न पहिल्यै तयार आधारभूत संरचनाहरू प्रदान गर्छन्।
 
## एजेन्टिक फ्रेमवर्कहरूमार्फत उपकरण प्रयोगका उदाहरणहरू

विभिन्न एजेन्टिक फ्रेमवर्क प्रयोग गरेर उपकरण प्रयोग डिजाइन ढाँचा कसरी कार्यान्वयन गर्न सकिन्छ भन्ने केही उदाहरण यहाँ छन्:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI एजेन्टहरू निर्माण गर्नका लागि खुला-स्रोत AI फ्रेमवर्क हो। यसले उपकरणलाई Python प्रकार्यका रूपमा परिभाषित गर्न दिन्छ र `@tool` डेकोरेटर प्रयोग गरेर प्रकार्य कलिङलाई सजिलो बनाउँछ। मोडेल र तपाईंको कोडबीचको दोहोरो सञ्चार फ्रेमवर्कले सम्हाल्छ। यसले File Search र Code Interpreter जस्ता पहिल्यै तयार उपकरणहरूमा पनि पहुँच दिन्छ `FoundryChatClient`.

निम्न चित्रले Microsoft Agent Framework मार्फत प्रकार्य कलिङको प्रक्रिया देखाउँछ:

![प्रकार्य कलिङ](../../../translated_images/ne/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework मा उपकरणहरू डेकोरेटर लगाइएका प्रकार्यका रूपमा परिभाषित गरिन्छन्। हामी पहिलेको `get_current_time` प्रकार्यलाई `@tool` डेकोरेटर प्रयोग गरेर उपकरणमा रूपान्तरण गर्न सक्छौँ। फ्रेमवर्कले प्रकार्य र यसका प्यारामिटरहरूलाई स्वचालित रूपमा सिरियलाइज गरेर LLM लाई पठाउने स्किमा तयार पार्छ।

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

उपकरणहरू तपाईंको आफ्नै कोडमा भएका प्रकार्य नै हुनुपर्छ भन्ने छैन। Model Context Protocol बोल्ने सर्भरले (MCP, जसबारे [पाठ ११](../11-agentic-protocols/README.md)) मा चर्चा गरिएको छ, आफ्ना उपकरणहरू तिनका स्किमासहित उपलब्ध गराउँछ, र फ्रेमवर्कले तिनलाई डेकोरेटर लगाइएको प्रकार्यलाई सिरियलाइज गरेझैँ लोड गर्न सक्छ। `MCPStreamableHTTPTool` यस्तो सर्भरमा HTTP मार्फत जडान हुन्छ, उपकरणका स्किमा पढ्छ र स्थानीय उपकरणहरूसँगै ती मोडेललाई उपलब्ध गराउँछ।

तलको उदाहरणमा होस्ट गरिएको वेब खोज सर्भर प्रयोग गरिएको छ: <a href="https://keenable.ai" target="_blank">Keenable</a>। यो खाता वा API कुञ्जीबिना निःशुल्क प्रयोग गर्न सकिन्छ (अनुरोधहरूको दर IP अनुसार सीमित हुन्छ)त्यसैले तपाईंलाई आवश्यक पर्ने प्रमाणपत्रहरू तपाईंको मोडेलका लागि चाहिने मात्र हुन्। कुनै पनि रिमोट उपकरणमा जस्तै, मोडेलले तयार पारेका क्वेरीहरू त्यस सर्भरमा पठाइन्छन्।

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

सर्भरले दुईवटा उपकरण उपलब्ध गराउँछ, `search_web_pages` र `fetch_page_content`। प्रश्नको जवाफका लागि हालको जानकारी आवश्यक हुँदा, मोडेलले `search_web_pages`लाई कल गर्छ, शीर्षक, URL र पाठका अंशहरू प्राप्त गर्छ, अनि तिनैबाट जवाफ लेख्छ—यो माथिको `get_current_time` उदाहरणमा जस्तै प्रक्रिया हो।
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) व्यवस्थित सेवा हो, अर्को एजेन्ट फ्रेमवर्क होइन। उपकरण कहाँ चल्छ भन्ने कुरा महत्त्वपूर्ण हुन्छ: Foundry ले Code Interpreter जस्ता होस्ट गरिएका उपकरण चलाउँछ, तर तपाईंको अनुप्रयोगले आफ्नै प्रकार्य कल चलाएर नतिजा फिर्ता दिनुपर्छ। कुराकानीले विभिन्न चरणमा इतिहास भण्डारण गर्न सक्छ; परम्परागत थ्रेड/run API आवश्यक पर्दैन।

Contoso मा कार्यरत बिक्री विश्लेषकको कल्पना गर्नुहोस्। स्थानीय प्रकार्यले अधिकृत बिक्रीका आँकडा प्राप्त गर्न सक्छ। त्यसपछि होस्ट गरिएको उपकरणले विश्लेषकको वर्कस्टेसनमा मोडेलद्वारा उत्पन्न कोड नचलाइकन ती आँकडाको विश्लेषण गर्न सक्छ।

![कार्यमा एजेन्टिक सेवा](../../../translated_images/ne/agent-service-in-action.34fb465c9a84659e.webp)

निम्न उदाहरणले कृत्रिम आँकडा प्रयोग गरेर विश्लेषण चरणलाई अलग देखाउँछ। यसले स्थायी एजेन्ट नबनाई परियोजनाको Responses API लाई सिधै कल गर्छ। [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) लाई समर्थित मोडेल र क्षेत्र चाहिन्छ, र यसमा छुट्टै कन्टेनर शुल्क लाग्न सक्छ। यो **आवश्यक** छैन, पाठको नोटबुकका लागि।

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

## विश्वसनीय AI एजेन्टहरू निर्माण गर्न उपकरण प्रयोग डिजाइन ढाँचा प्रयोग गर्दा कुन विशेष कुराहरूमा ध्यान दिनुपर्छ?

LLM ले गतिशील रूपमा बनाएको SQL सम्बन्धी सामान्य चिन्ता सुरक्षा हो, विशेषगरी SQL injection वा डेटाबेस हटाउने वा छेडछाड गर्ने जस्ता दुर्भावनापूर्ण कार्यको जोखिम। यी चिन्ताहरू जायज भए पनि, डेटाबेस पहुँच अनुमति उचित रूपमा सेट गरेर प्रभावकारी रूपमा कम गर्न सकिन्छ। धेरैजसो डेटाबेसका लागि डेटाबेसलाई पढ्न-मात्र बनाउनु यसको एउटा उपाय हो। PostgreSQL वा Azure SQL जस्ता डेटाबेस सेवाहरूमा एपलाई पढ्न-मात्र (SELECT) भूमिका दिनुपर्छ।

एपलाई सुरक्षित वातावरणमा चलाउँदा सुरक्षा अझ बलियो हुन्छ। उद्यमस्तरका परिदृश्यहरूमा, सामान्यतया सञ्चालन प्रणालीबाट डेटा निकालेर रूपान्तरण गरी प्रयोगमैत्री स्किमा भएको पढ्न-मात्र डेटाबेस वा डेटा वेयरहाउसमा राखिन्छ। यसले डेटा सुरक्षित, कार्यसम्पादन र पहुँचका लागि अनुकूलित भएको, र एपको पहुँच सीमित तथा पढ्न-मात्र भएको सुनिश्चित गर्छ।

## नमुना कोडहरू

पूरा गर्नुहोस् [Foundry नोटबुकको सेटअप](../00-course-setup/README.md#verify-your-setup)। Python नोटबुकले स्थानीय उपकरण प्रकार्यहरू प्रयोग गर्छ; यसलाई रिमोट उपकरण सर्भर वा मोडेल API कुञ्जी आवश्यक पर्दैन।

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## उपकरण प्रयोग डिजाइन ढाँचाहरूबारे थप प्रश्न छन्?

सामेल हुनुहोस् [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य सिक्नेहरूसँग भेट्न, कार्यालय समयमा सहभागी हुन र आफ्ना AI एजेन्टसम्बन्धी प्रश्नहरूको जवाफ पाउन।

## थप स्रोतहरू

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework को परिचय</a>

## यो एजेन्टको स्मोक परीक्षण (ऐच्छिक)

तपाईंले एजेन्टहरू डिप्लोय गर्न सिकेपछि [पाठ १६](../16-deploying-scalable-agents/README.md)यस पाठको एजेन्टको स्मोक परीक्षण गर्न सक्नुहुन्छ `TravelToolAgent` (के यसले अझै पनि आफ्ना उपकरण कल गरेर जवाफ दिन्छ?) सहित [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)। [`tests/README.md`](../tests/README.md) यसलाई कसरी चलाउने भन्ने जानकारीका लागि हेर्नुहोस्।

## अघिल्लो पाठ

[एजेन्टिक डिजाइन ढाँचाहरू बुझ्दै](../03-agentic-design-patterns/README.md)

## अर्को पाठ

[एजेन्टिक RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->