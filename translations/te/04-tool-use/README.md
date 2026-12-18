[![మంచి AI ఏజెంట్లను ఎలా రూపొందించాలి](../../../translated_images/te/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ఈ పాఠం యొక్క వీడియోను చూడటానికి పై చిత్రంపై క్లిక్ చేయండి)_

# సాధన వినియోగ రూపకల్పన నమూనా

AI ఏజెంట్లకు విస్తృతమైన సామర్థ్యాలను అందిస్తాయి కాబట్టి సాధనాలు ఆసక్తికరంగా ఉంటాయి. ఏజెంట్ చేయగల చర్యల సంఖ్య పరిమితంగా ఉండటానికి బదులుగా, ఒక సాధనాన్ని జోడించడం ద్వారా ఇప్పుడు అది విస్తృత శ్రేణి చర్యలను చేయగలదు. ఈ అధ్యాయంలో, AI ఏజెంట్లు తమ లక్ష్యాలను సాధించడానికి నిర్దిష్ట సాధనాలను ఎలా ఉపయోగించవచ్చో వివరించే సాధన వినియోగ రూపకల్పన నమూనాను పరిశీలిస్తాము.

## పరిచయం

ఈ పాఠంలో, కింది ప్రశ్నలకు సమాధానాలు తెలుసుకోవాలనుకుంటున్నాము:

- సాధన వినియోగ రూపకల్పన నమూనా అంటే ఏమిటి?
- దీన్ని ఏ ఉపయోగ సందర్భాలకు వర్తింపజేయవచ్చు?
- రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన/అంశాలు ఏమిటి?
- విశ్వసనీయ AI ఏజెంట్లను నిర్మించడానికి సాధన వినియోగ రూపకల్పన నమూనాను ఉపయోగించేటప్పుడు ప్రత్యేకంగా పరిగణించాల్సిన అంశాలు ఏమిటి?

## అభ్యసన లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు చేయగలిగేవి:

- సాధన వినియోగ రూపకల్పన నమూనాను, దాని ఉద్దేశాన్ని నిర్వచించడం.
- సాధన వినియోగ రూపకల్పన నమూనా వర్తించే ఉపయోగ సందర్భాలను గుర్తించడం.
- రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన కీలక అంశాలను అర్థం చేసుకోవడం.
- ఈ రూపకల్పన నమూనాను ఉపయోగించే AI ఏజెంట్ల విశ్వసనీయతను నిర్ధారించడానికి పరిగణించాల్సిన అంశాలను గుర్తించడం.

## సాధన వినియోగ రూపకల్పన నమూనా అంటే ఏమిటి?

ఈ **సాధన వినియోగ రూపకల్పన నమూనా** నిర్దిష్ట లక్ష్యాలను సాధించడానికి LLMలు బాహ్య సాధనాలతో పరస్పర చర్య చేయగల సామర్థ్యాన్ని అందించడంపై దృష్టి పెడుతుంది. సాధనాలు అనేవి చర్యలను నిర్వహించడానికి ఏజెంట్ అమలు చేయగల కోడ్. సాధనం కాలిక్యులేటర్ వంటి సరళమైన ఫంక్షన్ కావచ్చు లేదా స్టాక్ ధరలను తెలుసుకోవడం, వాతావరణ సూచన పొందడం వంటి మూడవ పక్ష సేవకు చేసే API కాల్ కావచ్చు. AI ఏజెంట్ల సందర్భంలో, సాధనాలు ఏజెంట్ల ద్వారా అమలు చేయబడేలా రూపొందించబడ్డాయి; వాటిని అమలు చేయడానికి ప్రతిస్పందనగా **మోడల్ రూపొందించిన ఫంక్షన్ కాల్స్**.

## దీన్ని ఏ ఉపయోగ సందర్భాలకు వర్తింపజేయవచ్చు?

సంక్లిష్టమైన పనులను పూర్తి చేయడానికి, సమాచారాన్ని తిరిగి పొందడానికి లేదా నిర్ణయాలు తీసుకోవడానికి AI ఏజెంట్లు సాధనాలను ఉపయోగించుకోవచ్చు. డేటాబేస్‌లు, వెబ్ సేవలు లేదా కోడ్ ఇంటర్‌ప్రెటర్‌లు వంటి బాహ్య వ్యవస్థలతో డైనమిక్‌గా పరస్పర చర్య చేయాల్సిన సందర్భాల్లో సాధన వినియోగ రూపకల్పన నమూనా తరచుగా ఉపయోగించబడుతుంది. ఈ సామర్థ్యం పలు రకాల ఉపయోగ సందర్భాల్లో ప్రయోజనకరంగా ఉంటుంది, వాటిలో:

- **డైనమిక్ సమాచార సేకరణ:** తాజా డేటాను పొందడానికి ఏజెంట్లు బాహ్య APIలు లేదా డేటాబేస్‌లను ప్రశ్నించవచ్చు (ఉదా., డేటా విశ్లేషణ కోసం SQLite డేటాబేస్‌ను ప్రశ్నించడం, స్టాక్ ధరలు లేదా వాతావరణ సమాచారాన్ని పొందడం).
- **కోడ్ అమలు మరియు వ్యాఖ్యానం:** గణిత సమస్యలను పరిష్కరించడానికి, నివేదికలను రూపొందించడానికి లేదా అనుకరణలను నిర్వహించడానికి ఏజెంట్లు కోడ్ లేదా స్క్రిప్ట్‌లను అమలు చేయగలరు.
- **వర్క్‌ఫ్లో ఆటోమేషన్:** టాస్క్ షెడ్యూలర్‌లు, ఇమెయిల్ సేవలు లేదా డేటా పైప్‌లైన్‌ల వంటి సాధనాలను సమగ్రపరచడం ద్వారా పునరావృతమయ్యే లేదా బహుళ-దశల వర్క్‌ఫ్లోలను ఆటోమేట్ చేయడం.
- **కస్టమర్ మద్దతు:** వినియోగదారుల ప్రశ్నలను పరిష్కరించడానికి ఏజెంట్లు CRM వ్యవస్థలు, టికెటింగ్ ప్లాట్‌ఫారమ్‌లు లేదా నాలెడ్జ్ బేస్‌లతో పరస్పర చర్య చేయగలరు.
- **కంటెంట్ సృష్టి మరియు సవరణ:** కంటెంట్ సృష్టి పనుల్లో సహాయపడటానికి ఏజెంట్లు వ్యాకరణ తనిఖీ సాధనాలు, టెక్స్ట్ సంక్షిప్తీకరణ సాధనాలు లేదా కంటెంట్ భద్రత మూల్యాంకన సాధనాలను ఉపయోగించుకోవచ్చు.

## సాధన వినియోగ రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన అంశాలు/అంటే ఏమిటి?

ఈ నిర్మాణాత్మక అంశాలు AI ఏజెంట్‌కు విస్తృత శ్రేణి పనులను నిర్వహించడానికి వీలు కల్పిస్తాయి. సాధన వినియోగ రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన కీలక అంశాలను పరిశీలిద్దాం:

- **ఫంక్షన్/సాధన స్కీమాలు**: అందుబాటులో ఉన్న సాధనాల వివరణాత్మక నిర్వచనాలు; వీటిలో ఫంక్షన్ పేరు, ఉద్దేశం, అవసరమైన పారామితులు, ఆశించిన అవుట్‌పుట్‌లు ఉంటాయి. ఏ సాధనాలు అందుబాటులో ఉన్నాయో, చెల్లుబాటు అయ్యే అభ్యర్థనలను ఎలా రూపొందించాలో LLM అర్థం చేసుకోవడానికి ఈ స్కీమాలు సహాయపడతాయి.

- **ఫంక్షన్ అమలు తర్కం**: వినియోగదారు ఉద్దేశం, సంభాషణ సందర్భం ఆధారంగా సాధనాలను ఎలా, ఎప్పుడు పిలవాలో ఇది నియంత్రిస్తుంది. ఇందులో ప్లానర్ మాడ్యూల్‌లు, రూటింగ్ విధానాలు లేదా సాధన వినియోగాన్ని డైనమిక్‌గా నిర్ణయించే షరతులతో కూడిన ఫ్లోలు ఉండవచ్చు.

- **సందేశ నిర్వహణ వ్యవస్థ**: వినియోగదారు ఇన్‌పుట్‌లు, LLM ప్రతిస్పందనలు, సాధన కాల్స్, సాధన అవుట్‌పుట్‌ల మధ్య సంభాషణ ప్రవాహాన్ని నిర్వహించే భాగాలు.

- **సాధన సమగ్రత ఫ్రేమ్‌వర్క్**: సాధారణ ఫంక్షన్‌లైనా, సంక్లిష్టమైన బాహ్య సేవలైనా, ఏజెంట్‌ను వివిధ సాధనాలతో అనుసంధానించే మౌలిక సదుపాయాలు.

- **లోపాల నిర్వహణ మరియు ధృవీకరణ**: సాధన అమలులో వైఫల్యాలను నిర్వహించడానికి, పారామితులను ధృవీకరించడానికి, ఊహించని ప్రతిస్పందనలను నిర్వహించడానికి ఉపయోగించే విధానాలు.

- **స్థితి నిర్వహణ**: బహుళ-దశల పరస్పర చర్యలలో స్థిరత్వాన్ని నిర్ధారించడానికి సంభాషణ సందర్భం, మునుపటి సాధన పరస్పర చర్యలు, నిల్వ చేసిన డేటాను ట్రాక్ చేస్తుంది.

తర్వాత, ఫంక్షన్/సాధన కాలింగ్‌ను మరింత వివరంగా పరిశీలిద్దాం.
 
### ఫంక్షన్/సాధన కాలింగ్

పెద్ద భాషా నమూనాలు (LLMలు) సాధనాలతో పరస్పర చర్య చేయడానికి ప్రధానంగా ఫంక్షన్ కాలింగ్‌ను ఉపయోగిస్తాము. ‘ఫంక్షన్’, ‘సాధనం’ అనే పదాలు పరస్పరం మార్పిడి చేసుకుంటూ వాడటం మీరు తరచుగా చూస్తారు, ఎందుకంటే ‘ఫంక్షన్‌లు’ (తిరిగి ఉపయోగించగల కోడ్ బ్లాక్‌లు) ఏజెంట్లు పనులను నిర్వహించడానికి ఉపయోగించే ‘సాధనాలు’. ఫంక్షన్ కోడ్‌ను అమలు చేయాలంటే, LLM వినియోగదారు అభ్యర్థనను ఫంక్షన్ వివరణతో సరిపోల్చాలి. దీని కోసం, అందుబాటులో ఉన్న అన్ని ఫంక్షన్‌ల వివరణలతో కూడిన స్కీమాను LLMకు పంపుతారు. ఆపై LLM పనికి అత్యంత అనువైన ఫంక్షన్‌ను ఎంచుకుని, దాని పేరు మరియు ఆర్గ్యుమెంట్‌లను తిరిగి ఇస్తుంది. ఎంచుకున్న ఫంక్షన్ అమలు చేయబడుతుంది; దాని ప్రతిస్పందనను తిరిగి LLMకు పంపుతారు, అది ఆ సమాచారాన్ని ఉపయోగించి వినియోగదారు అభ్యర్థనకు సమాధానమిస్తుంది.

ఏజెంట్ల కోసం ఫంక్షన్ కాలింగ్‌ను అమలు చేయడానికి డెవలపర్‌లకు ఇవి అవసరం:

1. ఫంక్షన్ కాలింగ్‌కు మద్దతిచ్చే LLM మోడల్
2. ఫంక్షన్ వివరణలతో కూడిన స్కీమా
3. వివరించిన ప్రతి ఫంక్షన్‌కు సంబంధించిన కోడ్

దీన్ని వివరించడానికి ఒక నగరంలో ప్రస్తుత సమయాన్ని పొందే ఉదాహరణను ఉపయోగిద్దాం:

1. **ఫంక్షన్ కాలింగ్‌కు మద్దతిచ్చే LLMను ప్రారంభించండి:**

    అన్ని మోడళ్లూ ఫంక్షన్ కాలింగ్‌కు మద్దతివ్వవు; కాబట్టి మీరు ఉపయోగిస్తున్న LLM దీనికి మద్దతిస్తుందో లేదో తనిఖీ చేయడం ముఖ్యం.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ఫంక్షన్ కాలింగ్‌కు మద్దతిస్తుంది. Azure OpenAIకు అనుసంధానించిన OpenAI క్లయింట్‌ను ప్రారంభించడం ద్వారా మనం మొదలుపెట్టవచ్చు **Responses API** (స్థిరమైన `/openai/v1/` ఎండ్‌పాయింట్ — `api_version` అవసరం లేదు). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ఫంక్షన్ స్కీమాను సృష్టించండి**:

    తర్వాత, ఫంక్షన్ పేరు, అది చేసే పనికి సంబంధించిన వివరణ, ఫంక్షన్ పారామితుల పేర్లు మరియు వివరణలతో కూడిన JSON స్కీమాను నిర్వచిస్తాము.
    ఆపై ఈ స్కీమాను తీసుకుని, శాన్ ఫ్రాన్సిస్కోలో సమయాన్ని కనుగొనాలనే వినియోగదారు అభ్యర్థనతో పాటు, గతంలో సృష్టించిన క్లయింట్‌కు పంపుతాము. గమనించాల్సిన ముఖ్య విషయం ఏమిటంటే, తిరిగి వచ్చేది ఒక **సాధన కాల్** ; **కానీ** ప్రశ్నకు తుది సమాధానం కాదు. ముందుగా చెప్పినట్లుగా, LLM ఆ పని కోసం ఎంచుకున్న ఫంక్షన్ పేరును, దానికి పంపాల్సిన ఆర్గ్యుమెంట్‌లను తిరిగి ఇస్తుంది.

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
  
1. **పనిని నిర్వహించడానికి అవసరమైన ఫంక్షన్ కోడ్:**

    ఇప్పుడు ఏ ఫంక్షన్‌ను అమలు చేయాలో LLM ఎంచుకున్నందున, పనిని నిర్వహించే కోడ్‌ను అమలు చేయాలి.
    Pythonలో ప్రస్తుత సమయాన్ని పొందే కోడ్‌ను అమలు చేయవచ్చు. తుది ఫలితాన్ని పొందడానికి response_message నుండి పేరును, ఆర్గ్యుమెంట్‌లను వెలికితీసే కోడ్‌ను కూడా రాయాలి.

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

చాలా వరకు, లేదా అన్ని ఏజెంట్ సాధన వినియోగ రూపకల్పనలకూ ఫంక్షన్ కాలింగ్ కేంద్రబిందువుగా ఉంటుంది; అయితే దీన్ని మొదటి నుంచి అమలు చేయడం కొన్నిసార్లు సవాలుగా ఉండవచ్చు.
మనం నేర్చుకున్నట్లుగా, [పాఠం 2](../../../02-explore-agentic-frameworks) సాధన వినియోగాన్ని అమలు చేయడానికి ఏజెంటిక్ ఫ్రేమ్‌వర్క్‌లు ముందే నిర్మించిన నిర్మాణాత్మక అంశాలను అందిస్తాయి.
 
## ఏజెంటిక్ ఫ్రేమ్‌వర్క్‌లతో సాధన వినియోగ ఉదాహరణలు

విభిన్న ఏజెంటిక్ ఫ్రేమ్‌వర్క్‌లను ఉపయోగించి సాధన వినియోగ రూపకల్పన నమూనాను ఎలా అమలు చేయవచ్చో తెలిపే కొన్ని ఉదాహరణలు ఇవి:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI ఏజెంట్లను నిర్మించడానికి ఉపయోగించే ఓపెన్-సోర్స్ AI ఫ్రేమ్‌వర్క్. సాధనాలను Python ఫంక్షన్‌లుగా నిర్వచించడానికి వీలు కల్పించడం ద్వారా ఫంక్షన్ కాలింగ్ వినియోగ ప్రక్రియను ఇది సులభతరం చేస్తుంది; వీటికి `@tool` డెకరేటర్‌ను ఉపయోగిస్తారు. మోడల్ మరియు మీ కోడ్ మధ్య జరిగే ముందుకు-వెనుక సంభాషణను ఫ్రేమ్‌వర్క్ నిర్వహిస్తుంది. అలాగే, File Search, Code Interpreter వంటి ముందే నిర్మించిన సాధనాలకు కూడా ఇది ప్రాప్యతను అందిస్తుంది `FoundryChatClient`.

Microsoft Agent Frameworkతో ఫంక్షన్ కాలింగ్ జరిగే ప్రక్రియను కింది రేఖాచిత్రం చూపిస్తుంది:

![ఫంక్షన్ కాలింగ్](../../../translated_images/te/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkలో, సాధనాలు డెకరేటర్‌తో అలంకరించిన ఫంక్షన్‌లుగా నిర్వచించబడతాయి. ఇంతకుముందు చూసిన `get_current_time` ఫంక్షన్‌ను `@tool` డెకరేటర్‌ను ఉపయోగించి సాధనంగా మార్చవచ్చు. ఫ్రేమ్‌వర్క్ ఫంక్షన్‌ను, దాని పారామితులను స్వయంచాలకంగా సీరియలైజ్ చేసి, LLMకు పంపాల్సిన స్కీమాను రూపొందిస్తుంది.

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

#### MCP సర్వర్‌లోని సాధనాలు

సాధనాలు తప్పనిసరిగా మీ స్వంత కోడ్‌లోని ఫంక్షన్‌లే కానవసరం లేదు. Model Context Protocol (MCP (దీని గురించి [పాఠం 11](../11-agentic-protocols/README.md)) లో చర్చించాం)ను ఉపయోగించే సర్వర్ తన సాధనాలను వాటి స్కీమాలతో సహా అందిస్తుంది; అలంకరించిన ఫంక్షన్‌ను సీరియలైజ్ చేసినట్లే ఫ్రేమ్‌వర్క్ వాటిని లోడ్ చేసుకోగలదు. `MCPStreamableHTTPTool` ఇలాంటి సర్వర్‌కు HTTP ద్వారా కనెక్ట్ అవుతుంది, సాధన స్కీమాలను చదువుతుంది, ఆపై స్థానిక సాధనాలతో పాటు వాటిని మోడల్‌కు అందిస్తుంది.

దిగువ ఉదాహరణలో, హోస్ట్ చేసిన వెబ్ శోధన సర్వర్‌ను ఉపయోగిస్తారు <a href="https://keenable.ai" target="_blank">Keenable</a>ది. ఖాతా లేదా API కీ లేకుండానే దీన్ని ఉచితంగా ఉపయోగించవచ్చు (అభ్యర్థనలపై ప్రతి IPకి పరిమితి ఉంటుంది)కాబట్టి మీ మోడల్‌కు సంబంధించిన ఆధారాలు మాత్రమే మీకు అవసరం. ఏదైనా రిమోట్ సాధనం మాదిరిగానే, మోడల్ రూపొందించే ప్రశ్నలు ఆ సర్వర్‌కు పంపబడతాయి.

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

సర్వర్ రెండు సాధనాలను అందిస్తుంది, `search_web_pages` మరియు `fetch_page_content`. ప్రశ్నకు తాజా సమాచారం అవసరమైనప్పుడు, మోడల్ `search_web_pages`ను పిలిచి, శీర్షికలు, URLలు, టెక్స్ట్ సారాంశాలను పొందుతుంది; ఆపై వాటి ఆధారంగా సమాధానాన్ని రాస్తుంది. ఇది `get_current_time` పైన ఉన్న ఉదాహరణలోని అదే చక్రం.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) రెండవ ఏజెంట్ ఫ్రేమ్‌వర్క్ కాదు, ఇది నిర్వహిత సేవ. సాధనం ఎక్కడ నడుస్తుందనేది ముఖ్యం: Code Interpreter వంటి హోస్ట్ చేసిన సాధనాలను Foundry అమలు చేస్తుంది; అయితే కస్టమ్ ఫంక్షన్ కాల్‌ను మీ అప్లికేషన్ అమలు చేసి, దాని ఫలితాన్ని తిరిగి ఇవ్వాలి. సంభాషణలో వివిధ దశల చరిత్రను నిల్వ చేయవచ్చు; క్లాసిక్ థ్రెడ్/రన్ API అవసరం లేదు.

Contosoలోని ఒక సేల్స్ విశ్లేషకుడిని ఊహించండి. స్థానిక ఫంక్షన్ అధీకృత విక్రయ గణాంకాలను పొందగలదు. ఆ గణాంకాలను విశ్లేషించడానికి హోస్ట్ చేసిన సాధనాన్ని ఉపయోగించవచ్చు; అందుకోసం విశ్లేషకుడి వర్క్‌స్టేషన్‌లో మోడల్ రూపొందించిన కోడ్‌ను అమలు చేయాల్సిన అవసరం లేదు.

![ఏజెంటిక్ సేవ కార్యాచరణలో](../../../translated_images/te/agent-service-in-action.34fb465c9a84659e.webp)

కింది ఉదాహరణ సింథటిక్ గణాంకాలను ఉపయోగించి విశ్లేషణ దశను మాత్రమే చూపిస్తుంది. ఇది నిరంతర ఏజెంట్‌ను సృష్టించకుండా, ప్రాజెక్ట్ యొక్క Responses APIని నేరుగా పిలుస్తుంది. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) కు మద్దతు ఉన్న మోడల్, ప్రాంతం అవసరం; దీనికి ప్రత్యేక కంటైనర్ ఛార్జీ కూడా పడవచ్చు. ఇది **అవసరం** పాఠం నోట్‌బుక్‌కు లేదు.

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

## విశ్వసనీయ AI ఏజెంట్లను నిర్మించడానికి సాధన వినియోగ రూపకల్పన నమూనాను ఉపయోగించేటప్పుడు ప్రత్యేకంగా పరిగణించాల్సిన అంశాలు ఏమిటి?

LLMలు డైనమిక్‌గా రూపొందించే SQL విషయంలో భద్రత, ముఖ్యంగా SQL ఇంజెక్షన్ లేదా డేటాబేస్‌ను తొలగించడం, మార్పులు చేయడం వంటి హానికర చర్యల ప్రమాదం సాధారణ ఆందోళన. ఈ ఆందోళనలు సముచితమైనవే అయినప్పటికీ, డేటాబేస్ యాక్సెస్ అనుమతులను సరిగ్గా కాన్ఫిగర్ చేయడం ద్వారా వాటిని సమర్థవంతంగా తగ్గించవచ్చు. చాలా డేటాబేస్‌లకు, డేటాబేస్‌ను చదవడానికి మాత్రమే అనుమతించేలా కాన్ఫిగర్ చేయడం దీనిలో భాగం. PostgreSQL లేదా Azure SQL వంటి డేటాబేస్ సేవల కోసం, యాప్‌కు చదవడానికి మాత్రమే అనుమతించే (SELECT) పాత్రను కేటాయించాలి.

యాప్‌ను సురక్షిత వాతావరణంలో అమలు చేయడం వల్ల రక్షణ మరింత మెరుగుపడుతుంది. ఎంటర్‌ప్రైజ్ సందర్భాల్లో, కార్యాచరణ వ్యవస్థల నుంచి డేటాను సాధారణంగా తీసి, వినియోగదారుకు సులభంగా అర్థమయ్యే స్కీమా కలిగిన చదవడానికి మాత్రమే అనుమతించే డేటాబేస్ లేదా డేటా వేర్‌హౌస్‌లోకి మారుస్తారు. ఈ విధానం డేటా సురక్షితంగా, పనితీరు మరియు ప్రాప్యత కోసం అనుకూలీకరించబడి ఉండేలా, అలాగే యాప్‌కు పరిమితమైన, చదవడానికి మాత్రమే అనుమతి ఉండేలా నిర్ధారిస్తుంది.

## నమూనా కోడ్‌లు

పూర్తి చేయండి [Foundry నోట్‌బుక్ సెటప్](../00-course-setup/README.md#verify-your-setup). Python నోట్‌బుక్ స్థానిక సాధన ఫంక్షన్‌లను ఉపయోగిస్తుంది; దీనికి రిమోట్ సాధన సర్వర్ లేదా మోడల్ API కీ అవసరం లేదు.

- Python: [ఏజెంట్ ఫ్రేమ్‌వర్క్](./code_samples/04-python-agent-framework.ipynb)
- .NET: [ఏజెంట్ ఫ్రేమ్‌వర్క్](./code_samples/04-dotnet-agent-framework.md)

## సాధన వినియోగ రూపకల్పన నమూనాల గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

చేరండి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ఇతర అభ్యాసకులను కలవడానికి, ఆఫీస్ అవర్స్‌లో పాల్గొనడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి.

## అదనపు వనరులు

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service వర్క్‌షాప్</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer బహుళ-ఏజెంట్ వర్క్‌షాప్</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework అవలోకనం</a>

## ఈ ఏజెంట్‌ను స్మోక్-టెస్ట్ చేయడం (ఐచ్ఛికం)

ఏజెంట్లను డిప్లాయ్ చేయడం నేర్చుకున్న తర్వాత [పాఠం 16](../16-deploying-scalable-agents/README.md), ఈ పాఠంలోని ఏజెంట్‌ను స్మోక్-టెస్ట్ చేయవచ్చు: `TravelToolAgent` (ఇది ఇప్పటికీ తన సాధనాలను పిలిచి సమాధానం ఇస్తుందా?) దీనితో [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)చూడండి [`tests/README.md`](../tests/README.md) దీన్ని ఎలా అమలు చేయాలో.

## మునుపటి పాఠం

[ఏజెంటిక్ రూపకల్పన నమూనాలను అర్థం చేసుకోవడం](../03-agentic-design-patterns/README.md)

## తదుపరి పాఠం

[ఏజెంటిక్ RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->