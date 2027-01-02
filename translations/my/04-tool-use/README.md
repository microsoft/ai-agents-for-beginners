[![ကောင်းမွန်သော AI Agent များကို ဒီဇိုင်းဆွဲနည်း](../../../translated_images/my/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ဤသင်ခန်းစာ၏ ဗီဒီယိုကို ကြည့်ရန် အပေါ်ရှိပုံကို နှိပ်ပါ)_

# Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံ

Tool များသည် AI Agent များ၏ စွမ်းဆောင်နိုင်မှုအမျိုးမျိုးကို ပိုမိုကျယ်ပြန့်စွာ လုပ်ဆောင်နိုင်စေသောကြောင့် စိတ်ဝင်စားဖွယ်ကောင်းသည်။ Agent တစ်ခုက လုပ်ဆောင်နိုင်သည့် အကန့်အသတ်ရှိသော လုပ်ဆောင်ချက်အစုတစ်ခုသာ ရှိမည့်အစား Tool တစ်ခု ထည့်သွင်းလိုက်ခြင်းဖြင့် Agent သည် လုပ်ဆောင်ချက်အမျိုးမျိုးကို လုပ်ဆောင်နိုင်လာသည်။ ဤအခန်းတွင် AI Agent များက ၎င်းတို့၏ ရည်မှန်းချက်များကို အောင်မြင်စေရန် သီးခြား Tool များကို မည်သို့အသုံးပြုနိုင်ကြောင်း ဖော်ပြသည့် Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို လေ့လာပါမည်။

## နိဒါန်း

ဤသင်ခန်းစာတွင် အောက်ပါမေးခွန်းများကို ဖြေဆိုရန် ရည်ရွယ်ထားပါသည်။

- Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံဆိုသည်မှာ အဘယ်နည်း။
- ၎င်းကို မည်သည့်အသုံးပြုမှုအခြေအနေများတွင် အသုံးချနိုင်သနည်း။
- ဒီဇိုင်းပုံစံကို အကောင်အထည်ဖော်ရန် လိုအပ်သော/အစိတ်အပိုင်းများမှာ အဘယ်နည်း။
- ယုံကြည်စိတ်ချရသော AI Agent များကို တည်ဆောက်ရာတွင် Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို အသုံးပြုသည့်အခါ အထူးစဉ်းစားရမည့်အချက်များမှာ အဘယ်နည်း။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤသင်ခန်းစာကို ပြီးဆုံးသည့်အခါ သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်။

- Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံနှင့် ၎င်း၏ ရည်ရွယ်ချက်ကို အဓိပ္ပာယ်ဖွင့်ဆိုနိုင်ခြင်း။
- Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို အသုံးချနိုင်သည့် အခြေအနေများကို ခွဲခြားသတ်မှတ်နိုင်ခြင်း။
- ဒီဇိုင်းပုံစံကို အကောင်အထည်ဖော်ရန် လိုအပ်သော အဓိကအစိတ်အပိုင်းများကို နားလည်ခြင်း။
- ဤဒီဇိုင်းပုံစံကို အသုံးပြုသည့် AI Agent များ ယုံကြည်စိတ်ချရစေရန် ထည့်သွင်းစဉ်းစားရမည့်အချက်များကို သိရှိခြင်း။

## Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံဆိုသည်မှာ အဘယ်နည်း။

ဤ **Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံ** သည် LLM များအား သီးခြားရည်မှန်းချက်များ အောင်မြင်စေရန် ပြင်ပ Tool များနှင့် အပြန်အလှန်လုပ်ဆောင်နိုင်စေခြင်းကို အဓိကထားသည်။ Tool များသည် လုပ်ဆောင်ချက်များကို လုပ်ဆောင်ရန် Agent က လည်ပတ်နိုင်သည့် ကုဒ်များဖြစ်သည်။ Tool တစ်ခုသည် ဂဏန်းတွက်စက်ကဲ့သို့ ရိုးရှင်းသော function တစ်ခု ဖြစ်နိုင်သလို စတော့ဈေးနှုန်းရှာဖွေခြင်း သို့မဟုတ် မိုးလေဝသခန့်မှန်းချက်ကဲ့သို့ ပြင်ပဝန်ဆောင်မှုတစ်ခု၏ API ခေါ်ဆိုမှုလည်း ဖြစ်နိုင်သည်။ AI Agent များ၏ အခြေအနေတွင် Tool များကို Agent များက တုံ့ပြန်လုပ်ဆောင်နိုင်ရန် ဒီဇိုင်းပြုလုပ်ထားသည် **မော်ဒယ်မှ ထုတ်ပေးသော function ခေါ်ဆိုမှုများ**.

## မည်သည့်အသုံးပြုမှုအခြေအနေများတွင် အသုံးချနိုင်သနည်း။

AI Agent များသည် ရှုပ်ထွေးသော လုပ်ငန်းတာဝန်များကို ပြီးမြောက်စေရန်၊ အချက်အလက်များ ရယူရန် သို့မဟုတ် ဆုံးဖြတ်ချက်များ ချမှတ်ရန် Tool များကို အသုံးပြုနိုင်သည်။ Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို ဒေတာဘေ့စ်များ၊ ဝဘ်ဝန်ဆောင်မှုများ သို့မဟုတ် ကုဒ်အဓိပ္ပာယ်ဖွင့်ဆိုသည့်စနစ်များကဲ့သို့ ပြင်ပစနစ်များနှင့် အပြန်အလှန် အပြောင်းအလဲလုပ်ဆောင်ရန် လိုအပ်သော အခြေအနေများတွင် မကြာခဏ အသုံးပြုသည်။ ဤစွမ်းရည်သည် အောက်ပါတို့အပါအဝင် မတူညီသော အသုံးပြုမှုအခြေအနေများစွာအတွက် အသုံးဝင်သည်။

- **ပြောင်းလဲနေသော အချက်အလက်များ ရယူခြင်း:** နောက်ဆုံးရ ဒေတာများ ရယူရန် Agent များသည် ပြင်ပ API များ သို့မဟုတ် ဒေတာဘေ့စ်များကို မေးမြန်းနိုင်သည် (ဥပမာ၊ ဒေတာခွဲခြမ်းစိတ်ဖြာရန် SQLite ဒေတာဘေ့စ်ကို မေးမြန်းခြင်း၊ စတော့ဈေးနှုန်းများ သို့မဟုတ် မိုးလေဝသအချက်အလက်များ ရယူခြင်း).
- **ကုဒ်ကို လည်ပတ်ခြင်းနှင့် အဓိပ္ပာယ်ဖွင့်ဆိုခြင်း:** သင်္ချာပြဿနာများ ဖြေရှင်းရန်၊ အစီရင်ခံစာများ ဖန်တီးရန် သို့မဟုတ် သရုပ်တူစမ်းသပ်မှုများ လုပ်ဆောင်ရန် Agent များသည် ကုဒ် သို့မဟုတ် script များကို လည်ပတ်နိုင်သည်။
- **လုပ်ငန်းစဉ် အလိုအလျောက်လုပ်ဆောင်ခြင်း:** လုပ်ငန်းတာဝန်စီစဉ်သည့်စနစ်များ၊ အီးမေးလ်ဝန်ဆောင်မှုများ သို့မဟုတ် ဒေတာပို့ဆောင်ရေးလုပ်ငန်းစဉ်များကဲ့သို့ Tool များကို ပေါင်းစပ်၍ ထပ်ခါတလဲလဲလုပ်ရသော သို့မဟုတ် အဆင့်များစွာပါသော လုပ်ငန်းစဉ်များကို အလိုအလျောက် လုပ်ဆောင်ခြင်း။
- **ဖောက်သည် ပံ့ပိုးကူညီမှု:** အသုံးပြုသူများ၏ မေးမြန်းချက်များကို ဖြေရှင်းရန် Agent များသည် CRM စနစ်များ၊ လက်မှတ်စီမံခန့်ခွဲသည့် ပလက်ဖောင်းများ သို့မဟုတ် အသိပညာအခြေခံများနှင့် အပြန်အလှန်လုပ်ဆောင်နိုင်သည်။
- **အကြောင်းအရာ ဖန်တီးခြင်းနှင့် တည်းဖြတ်ခြင်း:** အကြောင်းအရာဖန်တီးသည့် လုပ်ငန်းတာဝန်များကို ကူညီရန် Agent များသည် သဒ္ဒါစစ်ဆေးသည့်ကိရိယာများ၊ စာသားအကျဉ်းချုပ်ကိရိယာများ သို့မဟုတ် အကြောင်းအရာဘေးကင်းမှု အကဲဖြတ်ကိရိယာများကဲ့သို့ Tool များကို အသုံးပြုနိုင်သည်။

## Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို အကောင်အထည်ဖော်ရန် လိုအပ်သော/အစိတ်အပိုင်းများမှာ အဘယ်နည်း။

ဤအစိတ်အပိုင်းများသည် AI Agent ကို လုပ်ငန်းတာဝန်အမျိုးမျိုး လုပ်ဆောင်နိုင်စေသည်။ Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို အကောင်အထည်ဖော်ရန် လိုအပ်သော အဓိကအစိတ်အပိုင်းများကို လေ့လာကြည့်ကြပါစို့။

- **Function/Tool Schema များ**: ရရှိနိုင်သော Tool များ၏ အသေးစိတ်သတ်မှတ်ချက်များဖြစ်ပြီး ၎င်းတို့တွင် function အမည်၊ ရည်ရွယ်ချက်၊ လိုအပ်သော ပါရာမီတာများနှင့် မျှော်မှန်းထားသော အထွက်ရလဒ်များ ပါဝင်သည်။ ဤ Schema များက မည်သည့် Tool များ ရှိသည်၊ မှန်ကန်သော တောင်းဆိုမှုများကို မည်သို့ဖွဲ့စည်းရမည်ကို LLM က နားလည်စေသည်။

- **Function လည်ပတ်မှု ယုတ္တိ**: အသုံးပြုသူ၏ ရည်ရွယ်ချက်နှင့် စကားဝိုင်းအခြေအနေအပေါ် မူတည်၍ Tool များကို မည်သို့နှင့် မည်သည့်အချိန်တွင် ခေါ်သုံးမည်ကို စီမံသည်။ ယင်းတွင် Tool အသုံးပြုမှုကို အခြေအနေအလိုက် ဆုံးဖြတ်ပေးသည့် စီမံကိန်းချမှတ်သည့် မော်ဂျူးများ၊ လမ်းကြောင်းသတ်မှတ်သည့် ယန္တရားများ သို့မဟုတ် အခြေအနေအလိုက် လုပ်ဆောင်သည့် စီးဆင်းမှုများ ပါဝင်နိုင်သည်။

- **မက်ဆေ့ချ် ကိုင်တွယ်မှုစနစ်**: အသုံးပြုသူ၏ ထည့်သွင်းချက်များ၊ LLM တုံ့ပြန်ချက်များ၊ Tool ခေါ်ဆိုမှုများနှင့် Tool အထွက်ရလဒ်များကြား စကားဝိုင်းစီးဆင်းမှုကို စီမံသည့် အစိတ်အပိုင်းများ။

- **Tool ပေါင်းစည်းမှု မူဘောင်**: ရိုးရှင်းသော function များဖြစ်စေ၊ ရှုပ်ထွေးသော ပြင်ပဝန်ဆောင်မှုများဖြစ်စေ Agent ကို Tool အမျိုးမျိုးနှင့် ချိတ်ဆက်ပေးသည့် အခြေခံအဆောက်အအုံ။

- **အမှားကိုင်တွယ်ခြင်းနှင့် အတည်ပြုစစ်ဆေးခြင်း**: Tool လည်ပတ်မှုတွင် ဖြစ်ပေါ်သော ပျက်ကွက်မှုများကို ကိုင်တွယ်ခြင်း၊ ပါရာမီတာများကို အတည်ပြုစစ်ဆေးခြင်းနှင့် မမျှော်လင့်ထားသော တုံ့ပြန်ချက်များကို စီမံခြင်းအတွက် ယန္တရားများ။

- **အခြေအနေ စီမံခန့်ခွဲမှု**: အလှည့်များစွာပါသော အပြန်အလှန်လုပ်ဆောင်မှုများတစ်လျှောက် တစ်သမတ်တည်းဖြစ်စေရန် စကားဝိုင်းအခြေအနေ၊ ယခင် Tool အပြန်အလှန်လုပ်ဆောင်မှုများနှင့် တည်မြဲသော ဒေတာများကို မှတ်တမ်းတင်ထားသည်။

ထို့နောက် Function/Tool ခေါ်ဆိုမှုကို အသေးစိတ် လေ့လာကြပါစို့။
 
### Function/Tool ခေါ်ဆိုမှု

Function ခေါ်ဆိုမှုသည် ကြီးမားသော ဘာသာစကားမော်ဒယ်များကို (LLM များ) Tool များနှင့် အပြန်အလှန်လုပ်ဆောင်နိုင်စေရန် အသုံးပြုသော အဓိကနည်းလမ်းဖြစ်သည်။ 'Function' နှင့် 'Tool' ကို အပြန်အလှန် အစားထိုးသုံးစွဲသည်ကို မကြာခဏ တွေ့ရမည်၊ အကြောင်းမှာ 'function' များသည် (ပြန်လည်အသုံးပြုနိုင်သော ကုဒ်အပိုင်းများ) ဖြစ်ပြီး Agent များက လုပ်ငန်းတာဝန်များ ဆောင်ရွက်ရန် အသုံးပြုသည့် 'Tool' များဖြစ်သောကြောင့် ဖြစ်သည်။ function ၏ ကုဒ်ကို လည်ပတ်စေရန် LLM သည် အသုံးပြုသူ၏ တောင်းဆိုချက်ကို function ၏ ဖော်ပြချက်နှင့် နှိုင်းယှဉ်ရမည်။ ထိုသို့လုပ်ဆောင်ရန် ရရှိနိုင်သော function အားလုံး၏ ဖော်ပြချက်များပါဝင်သည့် Schema တစ်ခုကို LLM ထံ ပေးပို့သည်။ ထို့နောက် LLM သည် လုပ်ငန်းတာဝန်အတွက် အသင့်တော်ဆုံး function ကို ရွေးချယ်ပြီး ၎င်း၏အမည်နှင့် အကြောင်းပြချက်များကို ပြန်ပေးသည်။ ရွေးချယ်ထားသော function ကို လည်ပတ်စေပြီး ၎င်း၏ တုံ့ပြန်ချက်ကို LLM ထံ ပြန်ပို့သည်။ LLM သည် ထိုအချက်အလက်ကို အသုံးပြု၍ အသုံးပြုသူ၏ တောင်းဆိုချက်ကို ဖြေကြားသည်။

Agent များအတွက် function ခေါ်ဆိုမှုကို အကောင်အထည်ဖော်ရန် ဆော့ဖ်ဝဲရေးသားသူများအနေဖြင့် အောက်ပါတို့ လိုအပ်ပါမည်။

1. function ခေါ်ဆိုမှုကို ပံ့ပိုးသည့် LLM မော်ဒယ်တစ်ခု
2. function ဖော်ပြချက်များပါဝင်သည့် Schema တစ်ခု
3. ဖော်ပြထားသော function တစ်ခုစီအတွက် ကုဒ်

ရှင်းလင်းဖော်ပြရန် မြို့တစ်မြို့ရှိ လက်ရှိအချိန်ကို ရယူသည့် ဥပမာကို အသုံးပြုကြပါစို့။

1. **function ခေါ်ဆိုမှုကို ပံ့ပိုးသည့် LLM ကို စတင်ပြင်ဆင်ခြင်း:**

    မော်ဒယ်အားလုံးသည် function ခေါ်ဆိုမှုကို ပံ့ပိုးသည်မဟုတ်သောကြောင့် သင်အသုံးပြုနေသော LLM က ၎င်းကို ပံ့ပိုးကြောင်း စစ်ဆေးရန် အရေးကြီးသည်။     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> သည် function ခေါ်ဆိုမှုကို ပံ့ပိုးသည်။ Azure OpenAI နှင့် ချိတ်ဆက်ထားသော OpenAI client ကို စတင်ပြင်ဆင်ခြင်းဖြင့် စတင်နိုင်သည် **Responses API** (တည်ငြိမ်သော `/openai/v1/` endpoint ဖြစ်ပြီး — မလိုအပ်ပါ `api_version` လိုအပ်သောအရာ). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Function Schema တစ်ခု ဖန်တီးခြင်း**:

    ထို့နောက် function အမည်၊ ၎င်းလုပ်ဆောင်သည့်အရာ၏ ဖော်ပြချက်နှင့် function ပါရာမီတာများ၏ အမည်နှင့် ဖော်ပြချက်များ ပါဝင်သော JSON Schema တစ်ခုကို သတ်မှတ်ပါမည်။
    ထို့နောက် ဤ Schema ကို ယခင်က ဖန်တီးထားသော client ထံ ပေးပို့ပြီး San Francisco ရှိ အချိန်ကို ရှာဖွေရန် အသုံးပြုသူ၏ တောင်းဆိုချက်ကိုလည်း ထည့်ပေးပါမည်။ သတိပြုရန် အရေးကြီးသည်မှာ **Tool ခေါ်ဆိုမှု** ကို ပြန်ပေးခြင်းဖြစ်ပြီး **မဟုတ်** မေးခွန်းအတွက် နောက်ဆုံးအဖြေကို ဖြစ်သည်။ အထက်တွင် ဖော်ပြခဲ့သည့်အတိုင်း LLM သည် လုပ်ငန်းတာဝန်အတွက် ရွေးချယ်ထားသော function ၏ အမည်နှင့် ၎င်းထံပေးပို့မည့် အကြောင်းပြချက်များကို ပြန်ပေးသည်။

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
  
1. **လုပ်ငန်းတာဝန်ကို ဆောင်ရွက်ရန် လိုအပ်သော function ကုဒ်:**

    ယခု LLM က မည်သည့် function ကို လည်ပတ်ရမည်ဟု ရွေးချယ်ပြီးဖြစ်သောကြောင့် လုပ်ငန်းတာဝန်ကို ဆောင်ရွက်သည့် ကုဒ်ကို အကောင်အထည်ဖော်ပြီး လည်ပတ်ရန် လိုအပ်သည်။
    Python ဖြင့် လက်ရှိအချိန်ကို ရယူသည့် ကုဒ်ကို အကောင်အထည်ဖော်နိုင်သည်။ နောက်ဆုံးရလဒ်ကို ရယူရန် response_message မှ အမည်နှင့် အကြောင်းပြချက်များကို ထုတ်ယူသည့် ကုဒ်ကိုလည်း ရေးသားရန် လိုအပ်ပါမည်။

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

Function ခေါ်ဆိုမှုသည် Agent များ၏ Tool အသုံးပြုမှုဒီဇိုင်းအများစု၊ မဟုတ်လျှင် အားလုံး၏ အဓိကအစိတ်အပိုင်းဖြစ်သော်လည်း အစမှစ၍ အကောင်အထည်ဖော်ခြင်းသည် တစ်ခါတစ်ရံ စိန်ခေါ်မှုဖြစ်နိုင်သည်။
ကျွန်ုပ်တို့ [သင်ခန်းစာ ၂](../../../02-explore-agentic-frameworks) တွင် လေ့လာခဲ့သည့်အတိုင်း agentic မူဘောင်များက Tool အသုံးပြုမှုကို အကောင်အထည်ဖော်ရန် ကြိုတင်တည်ဆောက်ထားသော အစိတ်အပိုင်းများကို ပံ့ပိုးပေးသည်။
 
## Agentic မူဘောင်များဖြင့် Tool အသုံးပြုသည့် ဥပမာများ

မတူညီသော agentic မူဘောင်များကို အသုံးပြု၍ Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို အကောင်အထည်ဖော်နိုင်သည့် ဥပမာအချို့ကို ဖော်ပြထားပါသည်။

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> သည် AI Agent များ တည်ဆောက်ရန်အတွက် open-source AI မူဘောင်တစ်ခုဖြစ်သည်။ Tool များကို Python function များအဖြစ် သတ်မှတ်နိုင်စေခြင်းဖြင့် function ခေါ်ဆိုမှုကို အသုံးပြုသည့် လုပ်ငန်းစဉ်ကို ရိုးရှင်းစေသည် `@tool` decorator။ မော်ဒယ်နှင့် သင့်ကုဒ်ကြား အပြန်အလှန် ဆက်သွယ်မှုကို မူဘောင်က ကိုင်တွယ်ပေးသည်။ ထို့အပြင် File Search နှင့် Code Interpreter ကဲ့သို့ ကြိုတင်တည်ဆောက်ထားသော Tool များကိုလည်း အသုံးပြုနိုင်သည် `FoundryChatClient`.

အောက်ပါပုံသည် Microsoft Agent Framework ဖြင့် function ခေါ်ဆိုမှုလုပ်ငန်းစဉ်ကို သရုပ်ဖော်ထားသည်။

![function ခေါ်ဆိုမှု](../../../translated_images/my/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework တွင် Tool များကို decorator ထည့်ထားသော function များအဖြစ် သတ်မှတ်သည်။ အစောပိုင်းတွင် တွေ့ခဲ့သော `get_current_time` function ကို `@tool` decorator ကို အသုံးပြု၍ Tool တစ်ခုအဖြစ် ပြောင်းလဲနိုင်သည်။ မူဘောင်သည် function နှင့် ၎င်း၏ ပါရာမီတာများကို အလိုအလျောက် serialize လုပ်ကာ LLM ထံ ပေးပို့ရန် Schema ကို ဖန်တီးပေးမည်။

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

#### MCP ဆာဗာမှ Tool များ

Tool များသည် သင့်ကိုယ်ပိုင်ကုဒ်အတွင်းရှိ function များသာ ဖြစ်ရန် မလိုအပ်ပါ။ Model Context Protocol ကို အသုံးပြုသော ဆာဗာတစ်ခု (MCP၊ [သင်ခန်းစာ ၁၁](../11-agentic-protocols/README.md)) တွင် ဖော်ပြခဲ့သည့်အတိုင်း ၎င်း၏ Tool များကို သက်ဆိုင်ရာ Schema များနှင့်အတူ ထုတ်ပြန်ပေးပြီး မူဘောင်ကလည်း decorator ထည့်ထားသော function တစ်ခုကို serialize လုပ်သကဲ့သို့ ၎င်းတို့ကို ဖတ်ယူနိုင်သည်။ `MCPStreamableHTTPTool` ထိုသို့သော ဆာဗာတစ်ခုနှင့် HTTP ဖြင့် ချိတ်ဆက်ကာ Tool Schema များကို ဖတ်ရှုပြီး ဒေသတွင်း Tool များနှင့်အတူ မော်ဒယ်ထံ တင်ပြပေးသည်။

အောက်ပါဥပမာတွင် လက်ခံဝန်ဆောင်မှုပေးထားသော ဝဘ်ရှာဖွေရေးဆာဗာကို အသုံးပြုထားသည် <a href="https://keenable.ai" target="_blank">Keenable</a>။ အကောင့် သို့မဟုတ် API key မလိုဘဲ အခမဲ့ အသုံးပြုနိုင်သည် (တောင်းဆိုမှုများကို IP တစ်ခုချင်းအလိုက် ကန့်သတ်ထားသည်)၊ ထို့ကြောင့် သင်လိုအပ်သော အထောက်အထားများမှာ မော်ဒယ်အတွက် အသုံးပြုသည့် အထောက်အထားများသာ ဖြစ်သည်။ အဝေးမှ အသုံးပြုသည့် Tool များကဲ့သို့ပင် မော်ဒယ်ရေးသားသော မေးမြန်းချက်များကို ထိုဆာဗာထံ ပေးပို့သည်။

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

ဆာဗာသည် Tool နှစ်ခုကို ထုတ်ပြန်ပေးသည်၊ `search_web_pages` နှင့် `fetch_page_content`။ လက်ရှိအချက်အလက် လိုအပ်သည့် မေးခွန်းတစ်ခုအတွက် မော်ဒယ်က ခေါ်ဆိုသည် `search_web_pages`၊ ထို့နောက် ခေါင်းစဉ်များ၊ URL များနှင့် စာသားကောက်နုတ်ချက်များကို လက်ခံရရှိကာ ယင်းတို့ကို အခြေခံ၍ အဖြေကို ရေးသားသည်။ ဤသည်မှာ `get_current_time` အထက်ပါ ဥပမာနှင့် တူညီသော လုပ်ဆောင်မှုစက်ဝန်းဖြစ်သည်။
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) သည် စီမံခန့်ခွဲပေးထားသော ဝန်ဆောင်မှုဖြစ်ပြီး ဒုတိယ agent မူဘောင်တစ်ခု မဟုတ်ပါ။ Tool တစ်ခု ဘယ်နေရာတွင် လည်ပတ်သည်ဆိုသည်မှာ အရေးကြီးသည်။ Foundry သည် Code Interpreter ကဲ့သို့ လက်ခံဝန်ဆောင်မှုပေးထားသော Tool များကို လည်ပတ်စေပြီး သင့်အက်ပ်ကမူ စိတ်ကြိုက် function ခေါ်ဆိုမှုကို လည်ပတ်ကာ ၎င်း၏ရလဒ်ကို ပြန်ပေးရမည်။ စကားဝိုင်းတစ်ခုသည် အလှည့်များတစ်လျှောက် မှတ်တမ်းကို သိမ်းဆည်းထားနိုင်သော်လည်း ရိုးရာ thread/run API ကို မလိုအပ်ပါ။

Contoso ရှိ အရောင်းပိုင်း လေ့လာဆန်းစစ်သူတစ်ဦးကို စိတ်ကူးကြည့်ပါ။ ဒေသတွင်း function တစ်ခုက ခွင့်ပြုချက်ရှိသော အရောင်းကိန်းဂဏန်းများကို ရယူပေးနိုင်သည်။ ထို့နောက် လက်ခံဝန်ဆောင်မှုပေးထားသော Tool တစ်ခုက ထိုကိန်းဂဏန်းများကို လေ့လာဆန်းစစ်နိုင်ပြီး မော်ဒယ်မှ ထုတ်ပေးသော ကုဒ်ကို လေ့လာဆန်းစစ်သူ၏ အလုပ်ကွန်ပျူတာပေါ်တွင် လည်ပတ်ရန် မလိုအပ်ပါ။

![Agentic Service လက်တွေ့အသုံးပြုပုံ](../../../translated_images/my/agent-service-in-action.34fb465c9a84659e.webp)

အောက်ပါဥပမာတွင် ဖန်တီးထားသော ကိန်းဂဏန်းများကို အသုံးပြု၍ ဆန်းစစ်သည့်အဆင့်ကို သီးခြားပြထားသည်။ တည်မြဲသော Agent တစ်ခု မဖန်တီးဘဲ ပရောဂျက်၏ Responses API ကို တိုက်ရိုက်ခေါ်ဆိုထားသည်။ [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) သည် ပံ့ပိုးထားသော မော်ဒယ်နှင့် ဒေသတစ်ခုကို လိုအပ်ပြီး သီးခြား container ကုန်ကျစရိတ် ကျသင့်နိုင်သည်။ ၎င်းသည် **မ** ဤသင်ခန်းစာ၏ notebook အတွက် မဖြစ်မနေလိုအပ်ပါ။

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

## ယုံကြည်စိတ်ချရသော AI Agent များ တည်ဆောက်ရန် Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံကို အသုံးပြုသည့်အခါ အထူးစဉ်းစားရမည့်အချက်များမှာ အဘယ်နည်း။

LLM များက အလိုအလျောက် ထုတ်ပေးသော SQL နှင့် ပတ်သက်၍ အများတွေ့ရသော စိုးရိမ်မှုမှာ လုံခြုံရေးဖြစ်သည်။ အထူးသဖြင့် SQL injection ဖြစ်နိုင်ခြင်း သို့မဟုတ် ဒေတာဘေ့စ်ကို ဖျက်ခြင်း၊ ပြင်ဆင်ခြင်းကဲ့သို့ အန္တရာယ်ရှိသော လုပ်ဆောင်ချက်များ လုပ်ဆောင်နိုင်ခြင်းတို့ ဖြစ်သည်။ ဤစိုးရိမ်မှုများမှာ မှန်ကန်သော်လည်း ဒေတာဘေ့စ် အသုံးပြုခွင့်ခွင့်ပြုချက်များကို သင့်လျော်စွာ သတ်မှတ်ခြင်းဖြင့် ထိရောက်စွာ လျှော့ချနိုင်သည်။ ဒေတာဘေ့စ်အများစုအတွက် ၎င်းတွင် ဒေတာဘေ့စ်ကို ဖတ်ရန်သာခွင့်ပြုသည့် ပုံစံအဖြစ် ပြင်ဆင်ခြင်း ပါဝင်သည်။ PostgreSQL သို့မဟုတ် Azure SQL ကဲ့သို့သော ဒေတာဘေ့စ်ဝန်ဆောင်မှုများအတွက် အက်ပ်ကို ဖတ်ရန်သာခွင့်ပြုသည့် (SELECT) role တစ်ခု သတ်မှတ်ပေးသင့်သည်။

အက်ပ်ကို လုံခြုံသော ပတ်ဝန်းကျင်တွင် လည်ပတ်စေခြင်းက အကာအကွယ်ကို ပိုမိုကောင်းမွန်စေသည်။ လုပ်ငန်းသုံးအခြေအနေများတွင် လုပ်ငန်းလည်ပတ်မှုစနစ်များမှ ဒေတာများကို ထုတ်ယူပြီး အသုံးပြုရလွယ်ကူသော Schema ပါရှိသည့် ဖတ်ရန်သာခွင့်ပြုသော ဒေတာဘေ့စ် သို့မဟုတ် ဒေတာသိုလှောင်ရုံထဲသို့ ပြောင်းလဲထည့်သွင်းလေ့ရှိသည်။ ဤနည်းလမ်းသည် ဒေတာများကို လုံခြုံစေပြီး စွမ်းဆောင်ရည်နှင့် အသုံးပြုနိုင်မှုအတွက် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ပေးကာ အက်ပ်တွင် ကန့်သတ်ထားသော ဖတ်ရန်သာ ဝင်ရောက်ခွင့်ရှိစေသည်။

## နမူနာကုဒ်များ

ပြီးပြည့်စုံအောင် လုပ်ဆောင်ပါ [Foundry notebook စတင်ပြင်ဆင်မှု](../00-course-setup/README.md#verify-your-setup)။ Python notebook တွင် ဒေသတွင်း Tool function များကို အသုံးပြုထားပြီး အဝေးရှိ Tool ဆာဗာ သို့မဟုတ် မော်ဒယ် API key မလိုအပ်ပါ။

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Tool အသုံးပြုမှု ဒီဇိုင်းပုံစံများနှင့် ပတ်သက်၍ မေးစရာများ ရှိပါသလား။

ဝင်ရောက်ပါ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန်၊ သတ်မှတ်ထားသော အချိန်များတွင် ဆွေးနွေးပွဲများ တက်ရောက်ရန်နှင့် သင်၏ AI Agent မေးခွန်းများအတွက် အဖြေများ ရယူရန်။

## နောက်ထပ် အရင်းအမြစ်များ

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework အကျဉ်းချုပ်</a>

## ဤ Agent ကို Smoke-Test ပြုလုပ်ခြင်း (ရွေးချယ်နိုင်သည်)

Agent များကို အသုံးချရန် တပ်ဆင်နည်းကို [သင်ခန်းစာ ၁၆](../16-deploying-scalable-agents/README.md)တွင် သင်ယူပြီးနောက် ဤသင်ခန်းစာ၏ `TravelToolAgent` (၎င်းသည် Tool များကို ခေါ်သုံးပြီး အဖြေပေးနေဆဲလား။) ကို [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)ဖြင့် smoke-test ပြုလုပ်နိုင်သည်။ [`tests/README.md`](../tests/README.md) မည်သို့ လည်ပတ်ရမည်ကို ကြည့်ပါ။

## ယခင်သင်ခန်းစာ

[Agentic ဒီဇိုင်းပုံစံများကို နားလည်ခြင်း](../03-agentic-design-patterns/README.md)

## နောက်သင်ခန်းစာ

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->