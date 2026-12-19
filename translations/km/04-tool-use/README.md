[![របៀបរចនា AI Agents ឱ្យបានល្អ](../../../translated_images/km/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ចុចរូបភាពខាងលើ ដើម្បីមើលវីដេអូនៃមេរៀននេះ)_

# លំនាំរចនាការប្រើឧបករណ៍

ឧបករណ៍គួរឱ្យចាប់អារម្មណ៍ ព្រោះវាអនុញ្ញាតឱ្យ AI agents មានសមត្ថភាពកាន់តែទូលំទូលាយ។ ជំនួសឱ្យ agent មានសកម្មភាពកំណត់តិចតួចដែលអាចធ្វើបាន ការបន្ថែមឧបករណ៍អាចឱ្យ agent អនុវត្តសកម្មភាពបានច្រើនប្រភេទ។ ក្នុងជំពូកនេះ យើងនឹងពិនិត្យមើលលំនាំរចនាការប្រើឧបករណ៍ ដែលពណ៌នាអំពីរបៀបដែល AI agents អាចប្រើឧបករណ៍ជាក់លាក់ ដើម្បីសម្រេចគោលដៅរបស់ពួកគេ។

## សេចក្តីណែនាំ

ក្នុងមេរៀននេះ យើងចង់ឆ្លើយសំណួរដូចខាងក្រោម៖

- តើលំនាំរចនាការប្រើឧបករណ៍ជាអ្វី?
- តើអាចអនុវត្តវាក្នុងករណីប្រើប្រាស់អ្វីខ្លះ?
- តើធាតុផ្សំ/និងប្លុកសំណង់អ្វីខ្លះដែលត្រូវការដើម្បីអនុវត្តលំនាំរចនានេះ?
- តើមានការពិចារណាពិសេសអ្វីខ្លះសម្រាប់ការប្រើលំនាំរចនាការប្រើឧបករណ៍ ដើម្បីបង្កើត AI agents ដែលគួរឱ្យទុកចិត្ត?

## គោលដៅនៃការសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងអាច៖

- កំណត់និយមន័យលំនាំរចនាការប្រើឧបករណ៍ និងគោលបំណងរបស់វា។
- កំណត់ករណីប្រើប្រាស់ដែលអាចអនុវត្តលំនាំរចនាការប្រើឧបករណ៍បាន។
- យល់ដឹងអំពីធាតុសំខាន់ៗដែលចាំបាច់សម្រាប់អនុវត្តលំនាំរចនានេះ។
- ស្គាល់ការពិចារណាដើម្បីធានាភាពគួរឱ្យទុកចិត្តនៃ AI agents ដែលប្រើលំនាំរចនានេះ។

## តើលំនាំរចនាការប្រើឧបករណ៍ជាអ្វី?

លំនាំ **រចនាការប្រើឧបករណ៍** ផ្តោតលើការផ្តល់ឱ្យ LLMs នូវសមត្ថភាពធ្វើអន្តរកម្មជាមួយឧបករណ៍ខាងក្រៅ ដើម្បីសម្រេចគោលដៅជាក់លាក់។ ឧបករណ៍គឺជាកូដដែល agent អាចប្រតិបត្តិ ដើម្បីអនុវត្តសកម្មភាព។ ឧបករណ៍អាចជាមុខងារសាមញ្ញ ដូចជា​ម៉ាស៊ីនគិតលេខ ឬការហៅ API ទៅសេវាកម្មភាគីទីបី ដូចជាការស្វែងរកតម្លៃភាគហ៊ុន ឬការព្យាករណ៍អាកាសធាតុ។ ក្នុងបរិបទ AI agents ឧបករណ៍ត្រូវបានរចនាឡើងឱ្យ agents ប្រតិបត្តិ ដើម្បីឆ្លើយតបនឹង **ការហៅមុខងារដែលបង្កើតដោយម៉ូដែល**.

## តើអាចអនុវត្តវាក្នុងករណីប្រើប្រាស់អ្វីខ្លះ?

AI Agents អាចប្រើឧបករណ៍ដើម្បីបំពេញកិច្ចការស្មុគស្មាញ ទាញយកព័ត៌មាន ឬធ្វើការសម្រេចចិត្ត។ លំនាំរចនាការប្រើឧបករណ៍ត្រូវបានប្រើជាញឹកញាប់ក្នុងស្ថានភាពដែលតម្រូវឱ្យធ្វើអន្តរកម្មបែបថាមវន្តជាមួយប្រព័ន្ធខាងក្រៅ ដូចជា​មូលដ្ឋានទិន្នន័យ សេវាកម្មគេហទំព័រ ឬកម្មវិធីបកស្រាយកូដ។ សមត្ថភាពនេះមានប្រយោជន៍សម្រាប់ករណីប្រើប្រាស់ផ្សេងៗជាច្រើន រួមមាន៖

- **ការទាញយកព័ត៌មានបែបថាមវន្ត:** Agents អាចសាកសួរ APIs ឬមូលដ្ឋានទិន្នន័យខាងក្រៅ ដើម្បីទាញយកទិន្នន័យថ្មីៗ (ឧ. សាកសួរមូលដ្ឋានទិន្នន័យ SQLite សម្រាប់ការវិភាគទិន្នន័យ ទាញយកតម្លៃភាគហ៊ុន ឬព័ត៌មានអាកាសធាតុ).
- **ការប្រតិបត្តិ និងបកស្រាយកូដ:** Agents អាចប្រតិបត្តិកូដ ឬស្គ្រីប ដើម្បីដោះស្រាយបញ្ហាគណិតវិទ្យា បង្កើតរបាយការណ៍ ឬធ្វើការក្លែងធ្វើ។
- **ស្វ័យប្រវត្តិកម្មលំហូរការងារ:** ធ្វើស្វ័យប្រវត្តិកម្មលំហូរការងារដដែលៗ ឬមានច្រើនជំហាន ដោយរួមបញ្ចូលឧបករណ៍ដូចជា​កម្មវិធីកំណត់ពេលកិច្ចការ សេវាកម្មអ៊ីមែល ឬបំពង់ទិន្នន័យ។
- **ការគាំទ្រអតិថិជន:** Agents អាចធ្វើអន្តរកម្មជាមួយប្រព័ន្ធ CRM វេទិកាគ្រប់គ្រងសំណើជំនួយ ឬមូលដ្ឋានចំណេះដឹង ដើម្បីដោះស្រាយសំណួររបស់អ្នកប្រើ។
- **ការបង្កើត និងកែសម្រួលមាតិកា:** Agents អាចប្រើឧបករណ៍ដូចជា​កម្មវិធីពិនិត្យវេយ្យាករណ៍ កម្មវិធីសង្ខេបអត្ថបទ ឬកម្មវិធីវាយតម្លៃសុវត្ថិភាពមាតិកា ដើម្បីជួយដល់ការបង្កើតមាតិកា។

## តើធាតុផ្សំ/និងប្លុកសំណង់អ្វីខ្លះដែលត្រូវការដើម្បីអនុវត្តលំនាំរចនាការប្រើឧបករណ៍?

ប្លុកសំណង់ទាំងនេះអនុញ្ញាតឱ្យ AI agent អនុវត្តកិច្ចការជាច្រើនប្រភេទ។ សូមពិនិត្យមើលធាតុសំខាន់ៗដែលត្រូវការដើម្បីអនុវត្តលំនាំរចនាការប្រើឧបករណ៍៖

- **Function/Tool Schemas**: និយមន័យលម្អិតនៃឧបករណ៍ដែលមាន រួមមានឈ្មោះមុខងារ គោលបំណង ប៉ារ៉ាម៉ែត្រដែលត្រូវការ និងលទ្ធផលដែលរំពឹងទុក។ ស្គីម៉ាទាំងនេះជួយឱ្យ LLM យល់ថាមានឧបករណ៍អ្វីខ្លះ និងរបៀបបង្កើតសំណើដែលត្រឹមត្រូវ។

- **តក្កវិជ្ជាប្រតិបត្តិមុខងារ**: កំណត់របៀប និងពេលវេលាហៅឧបករណ៍ ដោយផ្អែកលើបំណងរបស់អ្នកប្រើ និងបរិបទនៃការសន្ទនា។ វាអាចរួមមានម៉ូឌុលរៀបចំផែនការ យន្តការបញ្ជូន ឬលំហូរតាមលក្ខខណ្ឌ ដែលកំណត់ការប្រើឧបករណ៍បែបថាមវន្ត។

- **ប្រព័ន្ធគ្រប់គ្រងសារ**: សមាសភាគដែលគ្រប់គ្រងលំហូរការសន្ទនារវាងការបញ្ចូលរបស់អ្នកប្រើ ការឆ្លើយតបរបស់ LLM ការហៅឧបករណ៍ និងលទ្ធផលពីឧបករណ៍។

- **ក្របខណ្ឌរួមបញ្ចូលឧបករណ៍**: ហេដ្ឋារចនាសម្ព័ន្ធដែលភ្ជាប់ agent ទៅនឹងឧបករណ៍ផ្សេងៗ មិនថាជាមុខងារសាមញ្ញ ឬសេវាកម្មខាងក្រៅស្មុគស្មាញនោះទេ។

- **ការគ្រប់គ្រងកំហុស និងការផ្ទៀងផ្ទាត់**: យន្តការសម្រាប់ដោះស្រាយការបរាជ័យក្នុងការប្រតិបត្តិឧបករណ៍ ផ្ទៀងផ្ទាត់ប៉ារ៉ាម៉ែត្រ និងគ្រប់គ្រងការឆ្លើយតបដែលមិនបានរំពឹងទុក។

- **ការគ្រប់គ្រងស្ថានភាព**: តាមដានបរិបទនៃការសន្ទនា អន្តរកម្មឧបករណ៍ពីមុន និងទិន្នន័យដែលរក្សាទុកជាអចិន្ត្រៃយ៍ ដើម្បីធានាភាពស៊ីសង្វាក់គ្នាក្នុងអន្តរកម្មដែលមានច្រើនវេន។

បន្ទាប់មក សូមពិនិត្យមើលការហៅ/Function/Tool ឱ្យបានលម្អិត។
 
### ការហៅ/Function/Tool

ការហៅមុខងារគឺជាវិធីសំខាន់បំផុតដែលយើងប្រើដើម្បីឱ្យ Large Language Models (LLMs) ធ្វើអន្តរកម្មជាមួយឧបករណ៍។ ជារឿយៗ អ្នកនឹងឃើញពាក្យ 'Function' និង 'Tool' ត្រូវបានប្រើជំនួសគ្នា ព្រោះ 'functions' (ប្លុកកូដដែលអាចប្រើឡើងវិញបាន) គឺជា 'ឧបករណ៍' ដែល agents ប្រើដើម្បីបំពេញកិច្ចការ។ ដើម្បីហៅកូដរបស់មុខងារឱ្យដំណើរការ LLM ត្រូវប្រៀបធៀបសំណើរបស់អ្នកប្រើនឹងសេចក្តីពិពណ៌នារបស់មុខងារ។ ដើម្បីធ្វើដូច្នេះ គេផ្ញើស្គីម៉ាដែលមានសេចក្តីពិពណ៌នានៃមុខងារទាំងអស់ដែលមានទៅ LLM។ បន្ទាប់មក LLM ជ្រើសរើសមុខងារដែលសមស្របបំផុតសម្រាប់កិច្ចការ ហើយបញ្ជូនឈ្មោះនិងអាគុយម៉ង់របស់វាត្រឡប់មកវិញ។ មុខងារដែលបានជ្រើសរើសត្រូវបានហៅ ហើយការឆ្លើយតបរបស់វាត្រូវបានផ្ញើត្រឡប់ទៅ LLM ដែលប្រើព័ត៌មាននោះដើម្បីឆ្លើយតបនឹងសំណើរបស់អ្នកប្រើ។

ដើម្បីអនុវត្តការហៅមុខងារសម្រាប់ agents អ្នកអភិវឌ្ឍន៍ត្រូវមាន៖

1. ម៉ូដែល LLM ដែលគាំទ្រការហៅមុខងារ
2. ស្គីម៉ាដែលមានសេចក្តីពិពណ៌នាអំពីមុខងារ
3. កូដសម្រាប់មុខងារនីមួយៗដែលបានពិពណ៌នា

សូមប្រើឧទាហរណ៍នៃការទទួលបានម៉ោងបច្ចុប្បន្នក្នុងទីក្រុងមួយ ដើម្បីបង្ហាញ៖

1. **ចាប់ផ្ដើម LLM ដែលគាំទ្រការហៅមុខងារ:**

    មិនមែនគ្រប់ម៉ូដែលទាំងអស់គាំទ្រការហៅមុខងារទេ ដូច្នេះសំខាន់ណាស់ដែលត្រូវពិនិត្យថា LLM ដែលអ្នកកំពុងប្រើគាំទ្រមុខងារនេះឬអត់។     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> គាំទ្រការហៅមុខងារ។ យើងអាចចាប់ផ្ដើមដោយកំណត់រចនាសម្ព័ន្ធ OpenAI client ដើម្បីភ្ជាប់ទៅ Azure OpenAI **Responses API** (ដែលមានស្ថិរភាព `/openai/v1/` endpoint — ដោយមិនត្រូវការ `api_version` ទេ). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **បង្កើតស្គីម៉ា Function**:

    បន្ទាប់មក យើងនឹងកំណត់ JSON schema ដែលមានឈ្មោះមុខងារ សេចក្តីពិពណ៌នាអំពីអ្វីដែលមុខងារធ្វើ និងឈ្មោះនិងសេចក្តីពិពណ៌នារបស់ប៉ារ៉ាម៉ែត្រមុខងារ។
    បន្ទាប់មក យើងនឹងយកស្គីម៉ានេះ ហើយផ្ញើវាទៅ client ដែលបានបង្កើតពីមុន រួមជាមួយសំណើរបស់អ្នកប្រើដើម្បីស្វែងរកម៉ោងនៅ San Francisco។ ចំណុចសំខាន់ដែលត្រូវកត់សម្គាល់គឺ **ការហៅឧបករណ៍** ជាអ្វីដែលត្រូវបានបញ្ជូនត្រឡប់មកវិញ **មិនមែន** ជាចម្លើយចុងក្រោយចំពោះសំណួរនោះទេ។ ដូចដែលបានរៀបរាប់ពីមុន LLM បញ្ជូនឈ្មោះមុខងារដែលបានជ្រើសរើសសម្រាប់កិច្ចការ និងអាគុយម៉ង់ដែលនឹងត្រូវបញ្ជូនទៅមុខងារនោះត្រឡប់មកវិញ។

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
  
1. **កូដមុខងារដែលត្រូវការដើម្បីបំពេញកិច្ចការ:**

    ឥឡូវនេះ LLM បានជ្រើសរើសមុខងារដែលត្រូវដំណើរការហើយ គឺត្រូវអនុវត្តនិងប្រតិបត្តិកូដដែលបំពេញកិច្ចការនោះ។
    យើងអាចអនុវត្តកូដដើម្បីទទួលបានម៉ោងបច្ចុប្បន្នដោយប្រើ Python។ យើងក៏ត្រូវសរសេរកូដដើម្បីដកស្រង់ឈ្មោះនិងអាគុយម៉ង់ពី response_message ដើម្បីទទួលបានលទ្ធផលចុងក្រោយ។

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

ការហៅមុខងារគឺជាស្នូលនៃការរចនាការប្រើឧបករណ៍របស់ agent ភាគច្រើន បើមិនមែនទាំងអស់ទេ។ ទោះជាយ៉ាងណា ការអនុវត្តវាដោយខ្លួនឯងអាចជាបញ្ហាប្រឈមនៅពេលខ្លះ។
ដូចដែលយើងបានរៀនក្នុង [មេរៀនទី 2](../../../02-explore-agentic-frameworks) ក្របខណ្ឌសម្រាប់ agent ផ្តល់ឱ្យយើងនូវប្លុកសំណង់ដែលបានបង្កើតរួច ដើម្បីអនុវត្តការប្រើឧបករណ៍។
 
## ឧទាហរណ៍ការប្រើឧបករណ៍ជាមួយក្របខណ្ឌសម្រាប់ Agent

នេះជាឧទាហរណ៍មួយចំនួនអំពីរបៀបអនុវត្តលំនាំរចនាការប្រើឧបករណ៍ ដោយប្រើក្របខណ្ឌផ្សេងៗសម្រាប់ agent៖

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> ជា​ក្របខណ្ឌ AI ប្រភពបើកចំហសម្រាប់បង្កើត AI agents។ វាធ្វើឱ្យដំណើរការប្រើការហៅមុខងារកាន់តែសាមញ្ញ ដោយអនុញ្ញាតឱ្យអ្នកកំណត់ឧបករណ៍ជា Python functions ដោយប្រើ `@tool` decorator។ ក្របខណ្ឌនេះគ្រប់គ្រងការប្រាស្រ័យទាក់ទងទៅមករវាងម៉ូដែលនិងកូដរបស់អ្នក។ វាក៏ផ្តល់សិទ្ធិប្រើឧបករណ៍ដែលបានបង្កើតរួច ដូចជា File Search និង Code Interpreter តាមរយៈ `FoundryChatClient`.

ដ្យាក្រាមខាងក្រោមបង្ហាញដំណើរការហៅមុខងារជាមួយ Microsoft Agent Framework៖

![ការហៅមុខងារ](../../../translated_images/km/functioncalling-diagram.a84006fc287f6014.webp)

ក្នុង Microsoft Agent Framework ឧបករណ៍ត្រូវបានកំណត់ជាមុខងារដែលមាន decorator។ យើងអាចបម្លែង `get_current_time` មុខងារដែលយើងបានឃើញពីមុនទៅជាឧបករណ៍ ដោយប្រើ `@tool` decorator។ ក្របខណ្ឌនឹង serialize មុខងារនិងប៉ារ៉ាម៉ែត្ររបស់វាដោយស្វ័យប្រវត្តិ ហើយបង្កើតស្គីម៉ាសម្រាប់ផ្ញើទៅ LLM។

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

#### ឧបករណ៍ពីម៉ាស៊ីនមេ MCP

ឧបករណ៍មិនចាំបាច់ជាមុខងារនៅក្នុងកូដផ្ទាល់ខ្លួនរបស់អ្នកទេ។ ម៉ាស៊ីនមេដែលប្រើ Model Context Protocol (MCP ដែលបានសិក្សាក្នុង [មេរៀនទី 11](../11-agentic-protocols/README.md)) អាចផ្សព្វផ្សាយឧបករណ៍របស់វាជាមួយស្គីម៉ារបស់ឧបករណ៍ទាំងនោះ ហើយក្របខណ្ឌអាចផ្ទុកវាបានតាមរបៀបដូចគ្នានឹងការធ្វើ serialize មុខងារដែលមាន decorator។ `MCPStreamableHTTPTool` ភ្ជាប់ទៅម៉ាស៊ីនមេបែបនេះតាម HTTP អានស្គីម៉ាឧបករណ៍ ហើយផ្តល់ជូនម៉ូដែលនូវឧបករណ៍ទាំងនោះ រួមជាមួយឧបករណ៍ក្នុងស្រុក។

ឧទាហរណ៍ខាងក្រោមប្រើម៉ាស៊ីនមេស្វែងរកគេហទំព័រដែលបង្ហោះដោយ <a href="https://keenable.ai" target="_blank">Keenable</a>. វាឥតគិតថ្លៃសម្រាប់ប្រើ ដោយមិនចាំបាច់មានគណនីឬ API key (សំណើត្រូវបានកំណត់អត្រាតាម IP)ដូច្នេះព័ត៌មានសម្ងាត់តែមួយគត់ដែលអ្នកត្រូវការគឺព័ត៌មានសម្រាប់ម៉ូដែលរបស់អ្នក។ ដូចឧបករណ៍ពីចម្ងាយផ្សេងទៀតដែរ សំណួរដែលម៉ូដែលសរសេរនឹងត្រូវបានផ្ញើទៅម៉ាស៊ីនមេនោះ។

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

ម៉ាស៊ីនមេផ្សព្វផ្សាយឧបករណ៍ពីរ គឺ `search_web_pages` និង `fetch_page_content`។ នៅពេលសំណួរត្រូវការព័ត៌មានថ្មីៗ ម៉ូដែលហៅ `search_web_pages`ទទួលបានចំណងជើង URL និងសេចក្តីដកស្រង់អត្ថបទ ហើយសរសេរចម្លើយដោយផ្អែកលើព័ត៌មានទាំងនោះ។ វាជាវដ្តដូចគ្នានឹងក្នុង `get_current_time` ឧទាហរណ៍ខាងលើ។
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ជា​សេវាកម្មដែលមានការគ្រប់គ្រង មិនមែនជាក្របខណ្ឌ agent ទីពីរទេ។ ទីតាំងដែលឧបករណ៍ដំណើរការមានសារៈសំខាន់៖ Foundry ប្រតិបត្តិឧបករណ៍ដែលបង្ហោះ ដូចជា Code Interpreter ចំណែកឯកម្មវិធីរបស់អ្នកត្រូវប្រតិបត្តិការហៅមុខងារផ្ទាល់ខ្លួន ហើយបញ្ជូនលទ្ធផលរបស់វាត្រឡប់មកវិញ។ ការសន្ទនាអាចរក្សាប្រវត្តិឆ្លងកាត់វេនជាច្រើនបាន។ ចំណែក API/run របស់ thread បែបចាស់គឺមិនចាំបាច់ប្រើទេ។

សូមស្រមៃពីអ្នកវិភាគការលក់ម្នាក់នៅ Contoso។ មុខងារក្នុងស្រុកអាចទាញយកតួលេខលក់ដែលបានផ្តល់សិទ្ធិ។ បន្ទាប់មក ឧបករណ៍ដែលបង្ហោះអាចវិភាគតួលេខទាំងនោះ ដោយមិនចាំបាច់ដំណើរការកូដដែលម៉ូដែលបង្កើតនៅលើ workstation របស់អ្នកវិភាគទេ។

![សេវាកម្ម Agent ក្នុងសកម្មភាព](../../../translated_images/km/agent-service-in-action.34fb465c9a84659e.webp)

ឧទាហរណ៍ខាងក្រោមបំបែកជំហានវិភាគដាច់ដោយឡែក ដោយប្រើតួលេខសំយោគ។ វាហៅ Responses API របស់គម្រោងដោយផ្ទាល់ ដោយមិនបង្កើត agent ដែលមានស្ថានភាពជាប់លាប់ទេ។ [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) ត្រូវការម៉ូដែលនិងតំបន់ដែលគាំទ្រ ហើយអាចមានការគិតថ្លៃ container ដាច់ដោយឡែក។ វា **មិន** ចាំបាច់សម្រាប់ notebook នៃមេរៀននេះទេ។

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

## តើមានការពិចារណាពិសេសអ្វីខ្លះសម្រាប់ការប្រើលំនាំរចនាការប្រើឧបករណ៍ ដើម្បីបង្កើត AI agents ដែលគួរឱ្យទុកចិត្ត?

កង្វល់ទូទៅមួយចំពោះ SQL ដែល LLM បង្កើតដោយថាមវន្ត គឺសុវត្ថិភាព ជាពិសេសហានិភ័យនៃ SQL injection ឬសកម្មភាពព្យាបាទ ដូចជាការលុបឬកែប្រែមូលដ្ឋានទិន្នន័យ។ ទោះបីកង្វល់ទាំងនេះមានមូលដ្ឋានក៏ដោយ ក៏អាចកាត់បន្ថយវាបានយ៉ាងមានប្រសិទ្ធភាព ដោយកំណត់រចនាសម្ព័ន្ធសិទ្ធិចូលប្រើមូលដ្ឋានទិន្នន័យឱ្យបានត្រឹមត្រូវ។ សម្រាប់មូលដ្ឋានទិន្នន័យភាគច្រើន នេះរួមមានការកំណត់មូលដ្ឋានទិន្នន័យជាទម្រង់សម្រាប់អានតែប៉ុណ្ណោះ។ សម្រាប់សេវាកម្មមូលដ្ឋានទិន្នន័យដូចជា PostgreSQL ឬ Azure SQL គួរផ្តល់តួនាទី (SELECT) សម្រាប់អានតែប៉ុណ្ណោះដល់កម្មវិធី។

ការដំណើរការកម្មវិធីក្នុងបរិស្ថានដែលមានសុវត្ថិភាព ក៏ជួយបង្កើនការការពារផងដែរ។ ក្នុងស្ថានភាពសហគ្រាស ទិន្នន័យជាធម្មតាត្រូវបានស្រង់ចេញនិងបម្លែងពីប្រព័ន្ធប្រតិបត្តិការ ទៅជាមូលដ្ឋានទិន្នន័យឬឃ្លាំងទិន្នន័យសម្រាប់អានតែប៉ុណ្ណោះ ដែលមានស្គីម៉ាងាយស្រួលប្រើ។ វិធីសាស្ត្រនេះធានាថាទិន្នន័យមានសុវត្ថិភាព ត្រូវបានបង្កើនប្រសិទ្ធភាពសម្រាប់ដំណើរការនិងភាពងាយស្រួលចូលប្រើ ហើយកម្មវិធីមានសិទ្ធិចូលប្រើដែលបានកំណត់ និងអាចអានបានតែប៉ុណ្ណោះ។

## កូដគំរូ

បំពេញការរៀបចំ [Foundry notebook](../00-course-setup/README.md#verify-your-setup)។ Python notebook ប្រើមុខងារឧបករណ៍ក្នុងស្រុក ដូច្នេះមិនត្រូវការម៉ាស៊ីនមេឧបករណ៍ពីចម្ងាយ ឬ model API key ទេ។

- Python៖ [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET៖ [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## មានសំណួរបន្ថែមអំពីលំនាំរចនាការប្រើឧបករណ៍មែនទេ?

ចូលរួម [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបអ្នកសិក្សាផ្សេងៗ ចូលរួមម៉ោងពិគ្រោះ និងទទួលចម្លើយចំពោះសំណួររបស់អ្នកអំពី AI Agents។

## ធនធានបន្ថែម

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">សិក្ខាសាលា Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">សិក្ខាសាលា Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">ទិដ្ឋភាពទូទៅនៃ Microsoft Agent Framework</a>

## សាកល្បង Agent នេះ (ជាជម្រើស)

បន្ទាប់ពីអ្នករៀនពីការដាក់ពង្រាយ agents ក្នុង [មេរៀនទី 16](../16-deploying-scalable-agents/README.md)ហើយ អ្នកអាចធ្វើ smoke test លើ `TravelToolAgent` (តើវានៅតែហៅឧបករណ៍របស់វា និងឆ្លើយតបឬទេ?) ជាមួយ [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)។ សូមមើល [`tests/README.md`](../tests/README.md) ដើម្បីដឹងពីរបៀបដំណើរការវា។

## មេរៀនមុន

[ការយល់ដឹងអំពីលំនាំរចនា Agentic](../03-agentic-design-patterns/README.md)

## មេរៀនបន្ទាប់

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->