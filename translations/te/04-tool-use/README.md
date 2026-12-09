[![మంచి AI ఏజెంట్లను ఎలా రూపొందించాలి](../../../translated_images/te/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ఈ పాఠం యొక్క వీడియోను చూడటానికి పై చిత్రంపై క్లిక్ చేయండి)_

# సాధన వినియోగ రూపకల్పన నమూనా

సాధనాలు ఆసక్తికరమైనవి, ఎందుకంటే అవి AI ఏజెంట్లకు విస్తృతమైన సామర్థ్యాలను అందిస్తాయి. ఏజెంట్ చేయగలిగే చర్యల సంఖ్య పరిమితంగా ఉండటానికి బదులుగా, ఒక సాధనాన్ని జోడించడం ద్వారా ఏజెంట్ ఇప్పుడు అనేక రకాల చర్యలను చేయగలదు. ఈ అధ్యాయంలో, AI ఏజెంట్లు తమ లక్ష్యాలను సాధించడానికి నిర్దిష్ట సాధనాలను ఎలా ఉపయోగించవచ్చో వివరించే సాధన వినియోగ రూపకల్పన నమూనాను పరిశీలిస్తాము.

## పరిచయం

ఈ పాఠంలో, మేము ఈ క్రింది ప్రశ్నలకు సమాధానాలు తెలుసుకోవాలనుకుంటున్నాము:

- సాధన వినియోగ రూపకల్పన నమూనా అంటే ఏమిటి?
- దీన్ని ఏ సందర్భాల్లో ఉపయోగించవచ్చు?
- ఈ రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన అంశాలు/నిర్మాణ భాగాలు ఏమిటి?
- నమ్మదగిన AI ఏజెంట్లను రూపొందించడానికి సాధన వినియోగ రూపకల్పన నమూనాను ఉపయోగించేటప్పుడు పరిగణించవలసిన ప్రత్యేక అంశాలు ఏమిటి?

## అభ్యాస లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయగలరు:

- సాధన వినియోగ రూపకల్పన నమూనాను, దాని ఉద్దేశాన్ని నిర్వచించగలరు.
- సాధన వినియోగ రూపకల్పన నమూనా వర్తించే సందర్భాలను గుర్తించగలరు.
- ఈ రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన ముఖ్య అంశాలను అర్థం చేసుకోగలరు.
- ఈ రూపకల్పన నమూనాను ఉపయోగించే AI ఏజెంట్ల విశ్వసనీయతను నిర్ధారించడానికి పరిగణించవలసిన అంశాలను గుర్తించగలరు.

## సాధన వినియోగ రూపకల్పన నమూనా అంటే ఏమిటి?

**సాధన వినియోగ రూపకల్పన నమూనా** నిర్దిష్ట లక్ష్యాలను సాధించడానికి బాహ్య సాధనాలతో పరస్పర చర్య చేసే సామర్థ్యాన్ని LLMలకు అందించడంపై దృష్టి పెడుతుంది. సాధనాలు అంటే చర్యలను నిర్వహించడానికి ఏజెంట్ అమలు చేయగల కోడ్. సాధనం అనేది కాలిక్యులేటర్ వంటి సరళమైన ఫంక్షన్ కావచ్చు లేదా షేర్ ధరల కోసం శోధించడం లేదా వాతావరణ సూచన పొందడం వంటి మూడవ పక్ష సేవకు చేసే API కాల్ కావచ్చు. AI ఏజెంట్ల సందర్భంలో, **మోడల్ రూపొందించిన ఫంక్షన్ కాల్స్**కు ప్రతిస్పందనగా ఏజెంట్లు అమలు చేసేలా సాధనాలు రూపొందించబడతాయి.

## దీన్ని ఏ సందర్భాల్లో ఉపయోగించవచ్చు?

సంక్లిష్టమైన పనులను పూర్తి చేయడానికి, సమాచారాన్ని తిరిగి పొందడానికి లేదా నిర్ణయాలు తీసుకోవడానికి AI ఏజెంట్లు సాధనాలను ఉపయోగించుకోవచ్చు. డేటాబేస్‌లు, వెబ్ సేవలు లేదా కోడ్ ఇంటర్‌ప్రెటర్‌ల వంటి బాహ్య వ్యవస్థలతో డైనమిక్ పరస్పర చర్య అవసరమయ్యే సందర్భాల్లో సాధన వినియోగ రూపకల్పన నమూనా తరచుగా ఉపయోగించబడుతుంది. ఈ సామర్థ్యం అనేక విభిన్న సందర్భాల్లో ఉపయోగపడుతుంది, వాటిలో:

- **డైనమిక్ సమాచార సేకరణ:** తాజా డేటాను పొందడానికి ఏజెంట్లు బాహ్య APIలు లేదా డేటాబేస్‌లను ప్రశ్నించవచ్చు (ఉదా., డేటా విశ్లేషణ కోసం SQLite డేటాబేస్‌ను ప్రశ్నించడం, షేర్ ధరలు లేదా వాతావరణ సమాచారాన్ని పొందడం).
- **కోడ్ అమలు మరియు వ్యాఖ్యానం:** గణిత సమస్యలను పరిష్కరించడానికి, నివేదికలను రూపొందించడానికి లేదా అనుకరణలను నిర్వహించడానికి ఏజెంట్లు కోడ్ లేదా స్క్రిప్ట్‌లను అమలు చేయవచ్చు.
- **పని ప్రవాహ ఆటోమేషన్:** పని షెడ్యూలర్లు, ఇమెయిల్ సేవలు లేదా డేటా పైప్‌లైన్‌ల వంటి సాధనాలను సమగ్రపరచడం ద్వారా పునరావృతమయ్యే లేదా బహుళ-దశల పని ప్రవాహాలను ఆటోమేట్ చేయడం.
- **కస్టమర్ మద్దతు:** వినియోగదారుల ప్రశ్నలకు సమాధానమివ్వడానికి ఏజెంట్లు CRM వ్యవస్థలు, టికెటింగ్ ప్లాట్‌ఫారమ్‌లు లేదా నాలెడ్జ్ బేస్‌లతో పరస్పర చర్య చేయవచ్చు.
- **కంటెంట్ సృష్టి మరియు సవరణ:** కంటెంట్ సృష్టి పనులకు సహాయపడటానికి ఏజెంట్లు వ్యాకరణ తనిఖీలు, వచన సంక్షిప్తీకరణలు లేదా కంటెంట్ భద్రతా మూల్యాంకన సాధనాలను ఉపయోగించుకోవచ్చు.

## సాధన వినియోగ రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన అంశాలు/నిర్మాణ భాగాలు ఏమిటి?

ఈ నిర్మాణ భాగాలు AI ఏజెంట్‌కు అనేక రకాల పనులను నిర్వహించడానికి వీలు కల్పిస్తాయి. సాధన వినియోగ రూపకల్పన నమూనాను అమలు చేయడానికి అవసరమైన ముఖ్య అంశాలను పరిశీలిద్దాం:

- **ఫంక్షన్/సాధన స్కీమాలు**: ఫంక్షన్ పేరు, ఉద్దేశం, అవసరమైన పారామీటర్‌లు, ఆశించిన అవుట్‌పుట్‌లతో సహా అందుబాటులో ఉన్న సాధనాల వివరణాత్మక నిర్వచనాలు. ఏ సాధనాలు అందుబాటులో ఉన్నాయో, చెల్లుబాటు అయ్యే అభ్యర్థనలను ఎలా రూపొందించాలో LLM అర్థం చేసుకోవడానికి ఈ స్కీమాలు తోడ్పడతాయి.

- **ఫంక్షన్ అమలు తర్కం**: వినియోగదారు ఉద్దేశం మరియు సంభాషణ సందర్భం ఆధారంగా సాధనాలను ఎలా, ఎప్పుడు ఉపయోగించాలో నియంత్రిస్తుంది. ఇందులో ప్లానర్ మాడ్యూల్‌లు, రూటింగ్ విధానాలు లేదా సాధనాల వినియోగాన్ని డైనమిక్‌గా నిర్ణయించే షరతులతో కూడిన ప్రవాహాలు ఉండవచ్చు.

- **సందేశ నిర్వహణ వ్యవస్థ**: వినియోగదారు ఇన్‌పుట్‌లు, LLM ప్రతిస్పందనలు, సాధన కాల్స్ మరియు సాధన అవుట్‌పుట్‌ల మధ్య సంభాషణ ప్రవాహాన్ని నిర్వహించే భాగాలు.

- **సాధన సమగ్రపరచే ఫ్రేమ్‌వర్క్**: సాధారణ ఫంక్షన్‌లైనా లేదా సంక్లిష్టమైన బాహ్య సేవలైనా, ఏజెంట్‌ను వివిధ సాధనాలకు అనుసంధానించే మౌలిక సదుపాయాలు.

- **లోపాల నిర్వహణ మరియు ధ్రువీకరణ**: సాధన అమలులో వైఫల్యాలను నిర్వహించడానికి, పారామీటర్‌లను ధ్రువీకరించడానికి, ఊహించని ప్రతిస్పందనలను నిర్వహించడానికి ఉపయోగించే విధానాలు.

- **స్థితి నిర్వహణ**: బహుళ-దశల పరస్పర చర్యలలో స్థిరత్వాన్ని నిర్ధారించడానికి సంభాషణ సందర్భం, మునుపటి సాధన పరస్పర చర్యలు, శాశ్వత డేటాను ట్రాక్ చేస్తుంది.

తర్వాత, ఫంక్షన్/సాధన కాలింగ్‌ను మరింత వివరంగా పరిశీలిద్దాం.
 
### ఫంక్షన్/సాధన కాలింగ్

సాధనాలతో పెద్ద భాషా మోడళ్లను (LLMలు) పరస్పర చర్య చేయించే ప్రధాన మార్గం ఫంక్షన్ కాలింగ్. 'ఫంక్షన్' మరియు 'సాధనం' అనే పదాలను పరస్పరం మార్చి ఉపయోగించడం మీరు తరచుగా చూస్తారు, ఎందుకంటే పనులను నిర్వహించడానికి ఏజెంట్లు ఉపయోగించే 'సాధనాలే' 'ఫంక్షన్‌లు' (తిరిగి ఉపయోగించగల కోడ్ భాగాలు). ఫంక్షన్ కోడ్‌ను అమలు చేయడానికి, LLM వినియోగదారు అభ్యర్థనను ఫంక్షన్ వివరణతో పోల్చాలి. దీన్ని చేయడానికి, అందుబాటులో ఉన్న అన్ని ఫంక్షన్‌ల వివరణలతో కూడిన స్కీమాను LLMకు పంపుతారు. ఆ తర్వాత LLM పనికి అత్యంత తగిన ఫంక్షన్‌ను ఎంచుకుని, దాని పేరు మరియు ఆర్గ్యుమెంట్‌లను అందిస్తుంది. ఎంచుకున్న ఫంక్షన్ అమలు చేయబడుతుంది; దాని ప్రతిస్పందనను తిరిగి LLMకు పంపుతారు, అది ఆ సమాచారాన్ని ఉపయోగించి వినియోగదారు అభ్యర్థనకు సమాధానమిస్తుంది.

ఏజెంట్ల కోసం ఫంక్షన్ కాలింగ్‌ను అమలు చేయడానికి డెవలపర్‌లకు ఇవి అవసరం:

1. ఫంక్షన్ కాలింగ్‌కు మద్దతు ఇచ్చే LLM మోడల్
2. ఫంక్షన్ వివరణలతో కూడిన స్కీమా
3. వివరించిన ప్రతి ఫంక్షన్‌కు సంబంధించిన కోడ్

ఒక నగరంలోని ప్రస్తుత సమయాన్ని పొందే ఉదాహరణతో వివరిద్దాం:

1. **ఫంక్షన్ కాలింగ్‌కు మద్దతు ఇచ్చే LLMను ప్రారంభించండి:**

    అన్ని మోడల్‌లూ ఫంక్షన్ కాలింగ్‌కు మద్దతు ఇవ్వవు, కాబట్టి మీరు ఉపయోగిస్తున్న LLM దీనికి మద్దతు ఇస్తుందో లేదో తనిఖీ చేయడం ముఖ్యం.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ఫంక్షన్ కాలింగ్‌కు మద్దతు ఇస్తుంది. Azure OpenAI **Responses API** (స్థిరమైన `/openai/v1/` ఎండ్‌పాయింట్ — `api_version` అవసరం లేదు)ను ఉపయోగించి OpenAI క్లయింట్‌ను ప్రారంభించడం ద్వారా మనం మొదలుపెట్టవచ్చు. 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ఫంక్షన్ స్కీమాను సృష్టించండి**:

    తర్వాత, ఫంక్షన్ పేరు, ఫంక్షన్ చేసే పని వివరణ, ఫంక్షన్ పారామీటర్‌ల పేర్లు మరియు వివరణలతో కూడిన JSON స్కీమాను నిర్వచిస్తాము.
    ఆ తర్వాత, ఈ స్కీమాను గతంలో సృష్టించిన క్లయింట్‌కు పంపుతాము; శాన్ ఫ్రాన్సిస్కోలో సమయాన్ని తెలుసుకోవాలనే వినియోగదారు అభ్యర్థనను కూడా దానితో పాటు పంపుతాము. గమనించాల్సిన ముఖ్యమైన విషయం ఏమిటంటే, తిరిగి వచ్చేది **సాధన కాల్**, ప్రశ్నకు తుది సమాధానం **కాదు**. ముందే చెప్పినట్లుగా, పని కోసం ఎంచుకున్న ఫంక్షన్ పేరు, దానికి పంపించాల్సిన ఆర్గ్యుమెంట్‌లను LLM అందిస్తుంది.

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

    ఏ ఫంక్షన్‌ను అమలు చేయాలో LLM ఎంచుకున్న తర్వాత, పనిని నిర్వహించే కోడ్‌ను అమలు చేయాలి.
    పైథాన్‌లో ప్రస్తుత సమయాన్ని పొందేందుకు కోడ్‌ను అమలు చేయవచ్చు. తుది ఫలితాన్ని పొందడానికి response_message నుంచి పేరు మరియు ఆర్గ్యుమెంట్‌లను తీసే కోడ్‌ను కూడా రాయాలి.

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

ఏజెంట్ సాధన వినియోగ రూపకల్పనలో, అన్నింటికీ కాకపోయినా చాలా సందర్భాల్లో, ఫంక్షన్ కాలింగ్ ప్రధానమైనది; అయితే దీన్ని మొదటి నుంచి అమలు చేయడం కొన్నిసార్లు సవాలుగా ఉంటుంది.
[పాఠం 2](../../../02-explore-agentic-frameworks)లో మనం తెలుసుకున్నట్లుగా, సాధన వినియోగాన్ని అమలు చేయడానికి ఏజెంటిక్ ఫ్రేమ్‌వర్క్‌లు ముందే నిర్మించిన నిర్మాణ భాగాలను అందిస్తాయి.
 
## ఏజెంటిక్ ఫ్రేమ్‌వర్క్‌లతో సాధన వినియోగ ఉదాహరణలు

విభిన్న ఏజెంటిక్ ఫ్రేమ్‌వర్క్‌లను ఉపయోగించి సాధన వినియోగ రూపకల్పన నమూనాను ఎలా అమలు చేయవచ్చో చూపే కొన్ని ఉదాహరణలు ఇవి:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> అనేది AI ఏజెంట్లను నిర్మించడానికి ఉపయోగించే ఓపెన్-సోర్స్ AI ఫ్రేమ్‌వర్క్. `@tool` డెకరేటర్‌తో పైథాన్ ఫంక్షన్‌లుగా సాధనాలను నిర్వచించడానికి అనుమతించడం ద్వారా ఇది ఫంక్షన్ కాలింగ్ ప్రక్రియను సరళీకరిస్తుంది. మోడల్ మరియు మీ కోడ్ మధ్య జరిగే పరస్పర సంభాషణను ఈ ఫ్రేమ్‌వర్క్ నిర్వహిస్తుంది. `FoundryChatClient` ద్వారా ఫైల్ సెర్చ్ మరియు కోడ్ ఇంటర్‌ప్రెటర్ వంటి ముందే నిర్మించిన సాధనాలకు కూడా ఇది యాక్సెస్‌ను అందిస్తుంది.

Microsoft Agent Frameworkతో ఫంక్షన్ కాలింగ్ ప్రక్రియను ఈ క్రింది రేఖాచిత్రం వివరిస్తుంది:

![ఫంక్షన్ కాలింగ్](../../../translated_images/te/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkలో, డెకరేటర్‌తో అలంకరించిన ఫంక్షన్‌లుగా సాధనాలను నిర్వచిస్తారు. మునుపు చూసిన `get_current_time` ఫంక్షన్‌ను `@tool` డెకరేటర్‌ని ఉపయోగించి సాధనంగా మార్చవచ్చు. ఫ్రేమ్‌వర్క్ ఫంక్షన్‌ను, దాని పారామీటర్‌లను స్వయంచాలకంగా సీరియలైజ్ చేసి, LLMకు పంపాల్సిన స్కీమాను రూపొందిస్తుంది.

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

#### MCP సర్వర్ నుంచి సాధనాలు

సాధనాలు తప్పనిసరిగా మీ స్వంత కోడ్‌లోని ఫంక్షన్‌లే అయి ఉండాల్సిన అవసరం లేదు. మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్ (MCP, [పాఠం 11](../11-agentic-protocols/README.md)లో వివరించబడింది)ను ఉపయోగించే సర్వర్ తన సాధనాలను వాటి స్కీమాలతో సహా అందిస్తుంది; అలంకరించిన ఫంక్షన్‌ను సీరియలైజ్ చేసిన విధంగానే ఫ్రేమ్‌వర్క్ వాటిని లోడ్ చేయగలదు. `MCPStreamableHTTPTool` HTTP ద్వారా అలాంటి సర్వర్‌కు కనెక్ట్ అయి, సాధన స్కీమాలను చదివి, స్థానిక సాధనాలతో పాటు వాటిని మోడల్‌కు అందిస్తుంది.

దిగువ ఉదాహరణలో <a href="https://keenable.ai" target="_blank">Keenable</a> హోస్ట్ చేసిన వెబ్ శోధన సర్వర్ ఉపయోగించబడింది. ఖాతా లేదా API కీ లేకుండానే దీన్ని ఉచితంగా ఉపయోగించవచ్చు (ప్రతి IP నుంచి వచ్చే అభ్యర్థనల సంఖ్య పరిమితం చేయబడుతుంది); కాబట్టి మీ మోడల్‌కు సంబంధించిన ఆధారాలు మాత్రమే మీకు అవసరం. ఇతర రిమోట్ సాధనాల మాదిరిగానే, మోడల్ రూపొందించే ప్రశ్నలు ఆ సర్వర్‌కు పంపబడతాయి.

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

సర్వర్ `search_web_pages` మరియు `fetch_page_content` అనే రెండు సాధనాలను అందిస్తుంది. ప్రస్తుత సమాచారం అవసరమైనప్పుడు, మోడల్ `search_web_pages`ను పిలిచి, శీర్షికలు, URLలు మరియు వచన భాగాలను పొందుతుంది; ఆపై పై ఉదాహరణలోని `get_current_time` మాదిరిగానే, వాటిని ఆధారంగా చేసుకుని సమాధానాన్ని రాస్తుంది.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) అనేది నిర్వహిత సేవ, రెండవ ఏజెంట్ ఫ్రేమ్‌వర్క్ కాదు. సాధనం ఎక్కడ అమలవుతుందనేది ముఖ్యం: కోడ్ ఇంటర్‌ప్రెటర్ వంటి హోస్ట్ చేసిన సాధనాలను Foundry అమలు చేస్తుంది; అయితే కస్టమ్ ఫంక్షన్ కాల్‌ను మీ అప్లికేషన్ అమలు చేసి, దాని ఫలితాన్ని తిరిగి పంపాలి. సంభాషణలోని చరిత్రను అనేక దశల పాటు నిల్వ చేయవచ్చు; క్లాసిక్ థ్రెడ్/రన్ API అవసరం లేదు.

Contosoలోని ఒక సేల్స్ అనలిస్ట్‌ను ఊహించండి. స్థానిక ఫంక్షన్ ద్వారా అధీకృత అమ్మకాల గణాంకాలను తిరిగి పొందవచ్చు. ఆ తర్వాత, అనలిస్ట్ వర్క్‌స్టేషన్‌లో మోడల్ రూపొందించిన కోడ్‌ను అమలు చేయకుండానే, హోస్ట్ చేసిన సాధనం ఆ గణాంకాలను విశ్లేషించగలదు.

![చర్యలో ఏజెంటిక్ సేవ](../../../translated_images/te/agent-service-in-action.34fb465c9a84659e.webp)

దిగువ ఉదాహరణలో కృత్రిమ గణాంకాలను ఉపయోగించి విశ్లేషణ దశను మాత్రమే చూపించారు. శాశ్వత ఏజెంట్‌ను సృష్టించకుండా, ప్రాజెక్ట్ యొక్క Responses APIని నేరుగా పిలుస్తుంది. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter)కు మద్దతు ఉన్న మోడల్, ప్రాంతం అవసరం; దీనికి ప్రత్యేక కంటైనర్ ఛార్జీ విధించబడవచ్చు. ఈ పాఠం నోట్‌బుక్‌కు ఇది **అవసరం లేదు**.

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

## నమ్మదగిన AI ఏజెంట్లను రూపొందించడానికి సాధన వినియోగ రూపకల్పన నమూనాను ఉపయోగించేటప్పుడు పరిగణించవలసిన ప్రత్యేక అంశాలు ఏమిటి?

LLMలు డైనమిక్‌గా రూపొందించే SQL విషయంలో ఒక సాధారణ ఆందోళన భద్రత, ముఖ్యంగా SQL ఇంజెక్షన్ లేదా డేటాబేస్‌ను తొలగించడం లేదా దానిలో మార్పులు చేయడం వంటి హానికరమైన చర్యల ప్రమాదం. ఈ ఆందోళనలు సమంజసమైనవే అయినప్పటికీ, డేటాబేస్ యాక్సెస్ అనుమతులను సరిగ్గా కాన్ఫిగర్ చేయడం ద్వారా వాటిని సమర్థవంతంగా తగ్గించవచ్చు. చాలా డేటాబేస్‌ల కోసం, డేటాబేస్‌ను చదవడానికి మాత్రమే పరిమితం చేయడం ఇందులో భాగం. PostgreSQL లేదా Azure SQL వంటి డేటాబేస్ సేవల కోసం, యాప్‌కు చదవడానికి మాత్రమే అనుమతించే (SELECT) పాత్రను కేటాయించాలి.

యాప్‌ను సురక్షిత వాతావరణంలో అమలు చేయడం వల్ల రక్షణ మరింత మెరుగవుతుంది. ఎంటర్‌ప్రైజ్ సందర్భాల్లో, కార్యాచరణ వ్యవస్థల నుంచి డేటాను సాధారణంగా తీసి, వినియోగదారులకు అనుకూలమైన స్కీమా ఉన్న చదవడానికి మాత్రమే అనుమతించే డేటాబేస్ లేదా డేటా వేర్‌హౌస్‌లోకి మారుస్తారు. ఈ విధానం డేటా సురక్షితంగా, పనితీరు మరియు అందుబాటుకు అనుకూలంగా ఉండేలా చూస్తుంది; అలాగే యాప్‌కు పరిమితమైన, చదవడానికి మాత్రమే అనుమతి లభించేలా నిర్ధారిస్తుంది.

## నమూనా కోడ్‌లు

[Foundry నోట్‌బుక్ సెటప్](../00-course-setup/README.md#verify-your-setup)ను పూర్తి చేయండి. పైథాన్ నోట్‌బుక్ స్థానిక సాధన ఫంక్షన్‌లను ఉపయోగిస్తుంది; దీనికి రిమోట్ సాధన సర్వర్ లేదా మోడల్ API కీ అవసరం లేదు.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## సాధన వినియోగ రూపకల్పన నమూనాల గురించి ఇంకా ప్రశ్నలున్నాయా?

ఇతర అభ్యాసకులను కలవడానికి, కార్యాలయ వేళలకు హాజరు కావడానికి, మీ AI ఏజెంట్లకు సంబంధించిన ప్రశ్నలకు సమాధానాలు పొందడానికి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)లో చేరండి.

## అదనపు వనరులు

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service వర్క్‌షాప్</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer మల్టీ-ఏజెంట్ వర్క్‌షాప్</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework పరిచయం</a>

## ఈ ఏజెంట్‌ను స్మోక్-టెస్ట్ చేయడం (ఐచ్ఛికం)

[పాఠం 16](../16-deploying-scalable-agents/README.md)లో ఏజెంట్లను డిప్లాయ్ చేయడం నేర్చుకున్న తర్వాత, ఈ పాఠంలోని `TravelToolAgent`ను (ఇది ఇంకా సాధనాలను పిలిచి సమాధానమిస్తుందా?) [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)తో స్మోక్-టెస్ట్ చేయవచ్చు. దీన్ని ఎలా అమలు చేయాలో [`tests/README.md`](../tests/README.md) చూడండి.

## మునుపటి పాఠం

[ఏజెంటిక్ రూపకల్పన నమూనాలను అర్థం చేసుకోవడం](../03-agentic-design-patterns/README.md)

## తదుపరి పాఠం

[ఏజెంటిక్ RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->