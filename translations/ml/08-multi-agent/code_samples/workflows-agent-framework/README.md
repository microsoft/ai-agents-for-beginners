# Microsoft Agent Framework Workflow ഉപയോഗിച്ച് മൾട്ടി-ഏജന്റ് ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ

Microsoft Agent Framework ഉപയോഗിച്ച് മൾട്ടി-ഏജന്റ് ആപ്ലിക്കേഷനുകൾ മനസ്സിലാക്കാനും നിർമ്മിക്കാനും ഈ ട്യൂട്ടോറിയൽ നിങ്ങളെ വഴിനടത്തും. മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങളുടെ പ്രധാന ആശയങ്ങൾ നാം പരിശോധിക്കുകയും, ഫ്രെയിംവർക്കിന്റെ Workflow ഘടകത്തിന്റെ ആർക്കിടെക്ചറിലേക്ക് കടന്നുചെല്ലുകയും, വ്യത്യസ്ത വർക്ക്ഫ്ലോ പാറ്റേണുകൾക്കായുള്ള Python, .NET പ്രായോഗിക ഉദാഹരണങ്ങൾ കാണുകയും ചെയ്യും.

### സോപാധിക വർക്ക്ഫ്ലോയ്ക്കുള്ള Microsoft Foundry മുൻവ്യവസ്ഥകൾ

Lesson 8-ലെ സോപാധിക വർക്ക്ഫ്ലോയ്ക്ക് Responses API, ഘടനാപരമായ ഔട്ട്‌പുട്ട്, സാമ്പിളിൽ അന്തർനിർമ്മിതമായ ടൂളുകൾ എന്നിവയെ പിന്തുണയ്ക്കുന്ന ഡിപ്ലോയ്‌മെന്റുള്ള ഒരു Foundry പ്രോജക്റ്റ് ആവശ്യമാണ്. പ്രോജക്റ്റുമായി ബന്ധിപ്പിച്ച പണമടച്ചുള്ള **Bing Search ഉപയോഗിച്ചുള്ള ഗ്രൗണ്ടിംഗ്** റിസോഴ്‌സും ഇതിന് ആവശ്യമാണ്. സൈൻ ഇൻ ചെയ്ത ഐഡന്റിറ്റിക്ക് പ്രോജക്റ്റിൽ **Foundry User** റോളും Bing കണക്ഷൻ ഉപയോഗിക്കാനുള്ള അനുമതിയും ഉണ്ടായിരിക്കണം. **Foundry Project Manager** റോളുള്ള ഒരു പ്രോജക്റ്റ് അഡ്മിനിസ്ട്രേറ്ററോട് കണക്ഷൻ സൃഷ്ടിക്കാനോ മാറ്റാനോ ആവശ്യപ്പെടുക. Azure സൈൻ-ഇൻ, കണക്ഷൻ സജ്ജീകരണം എന്നിവയ്ക്കായി [Course Setup](../../../00-course-setup/README.md) പിന്തുടരുക.

## 1\. മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങൾ മനസ്സിലാക്കൽ

ഒരു AI Agent എന്നത് ഒരു സാധാരണ Large Language Model (LLM)-ന്റെ കഴിവുകൾക്കപ്പുറം പ്രവർത്തിക്കുന്ന ഒരു സിസ്റ്റമാണ്. അതിന് പരിസരം തിരിച്ചറിയാനും തീരുമാനങ്ങളെടുക്കാനും നിർദ്ദിഷ്ട ലക്ഷ്യങ്ങൾ കൈവരിക്കാൻ പ്രവർത്തിക്കാനും കഴിയും. ഒരു മൾട്ടി-ഏജന്റ് സിസ്റ്റത്തിൽ, ഒരു ഏജന്റിന് ഒറ്റയ്ക്ക് കൈകാര്യം ചെയ്യാൻ പ്രയാസമുള്ളതോ അസാധ്യമോ ആയ പ്രശ്നങ്ങൾ പരിഹരിക്കാൻ സഹകരിക്കുന്ന ഒന്നിലധികം ഏജന്റുകൾ ഉൾപ്പെടുന്നു.

### സാധാരണ ആപ്ലിക്കേഷൻ സാഹചര്യങ്ങൾ

  * **സങ്കീർണ്ണമായ പ്രശ്നപരിഹാരം**: ഒരു വലിയ ജോലി (ഉദാ., കമ്പനിയിലാകെയുള്ള ഒരു പരിപാടി ആസൂത്രണം ചെയ്യൽ) പ്രത്യേക ഏജന്റുകൾ കൈകാര്യം ചെയ്യുന്ന ചെറിയ ഉപജോലികളായി (ഉദാ., ബജറ്റ് ഏജന്റ്, ലോജിസ്റ്റിക്സ് ഏജന്റ്, മാർക്കറ്റിംഗ് ഏജന്റ്) വിഭജിക്കൽ.
  * **വിർച്വൽ അസിസ്റ്റന്റുകൾ**: ഷെഡ്യൂളിംഗ്, ഗവേഷണം, ബുക്കിംഗ് തുടങ്ങിയ ജോലികൾ മറ്റ് പ്രത്യേക ഏജന്റുകൾക്ക് ഏൽപ്പിക്കുന്ന ഒരു പ്രധാന അസിസ്റ്റന്റ് ഏജന്റ്.
  * **സ്വയമേവയുള്ള ഉള്ളടക്ക സൃഷ്ടി**: ഒരു ഏജന്റ് ഉള്ളടക്കത്തിന്റെ കരട് തയ്യാറാക്കുകയും, മറ്റൊന്ന് കൃത്യതയും ശൈലിയും പരിശോധിക്കുകയും, മൂന്നാമത്തേത് പ്രസിദ്ധീകരിക്കുകയും ചെയ്യുന്ന വർക്ക്ഫ്ലോ.

### മൾട്ടി-ഏജന്റ് പാറ്റേണുകൾ

മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങളെ അവ തമ്മിൽ ഇടപെടുന്ന രീതി നിർണ്ണയിക്കുന്ന പല പാറ്റേണുകളിലായി ക്രമീകരിക്കാം:

  * **ക്രമാനുസൃതം**: അസംബ്ലി ലൈനിലെന്നപോലെ ഏജന്റുകൾ മുൻകൂട്ടി നിർവചിച്ച ക്രമത്തിൽ പ്രവർത്തിക്കുന്നു. ഒരു ഏജന്റിന്റെ ഔട്ട്‌പുട്ട് അടുത്ത ഏജന്റിന്റെ ഇൻപുട്ടാകുന്നു.
  * **സമാന്തരം**: ഒരു ജോലിയുടെ വ്യത്യസ്ത ഭാഗങ്ങളിൽ ഏജന്റുകൾ ഒരേസമയം പ്രവർത്തിക്കുകയും, അവസാനം അവയുടെ ഫലങ്ങൾ സംയോജിപ്പിക്കുകയും ചെയ്യുന്നു.
  * **സോപാധികം**: ഒരു ഏജന്റിന്റെ ഔട്ട്‌പുട്ടിനെ അടിസ്ഥാനമാക്കി വർക്ക്ഫ്ലോ വ്യത്യസ്ത പാതകളിലൂടെ നീങ്ങുന്നു; ഇത് if-then-else പ്രസ്താവനയ്ക്ക് സമാനമാണ്.

## 2\. Microsoft Agent Framework Workflow ആർക്കിടെക്ചർ

ഒന്നിലധികം ഏജന്റുകൾ തമ്മിലുള്ള സങ്കീർണ്ണമായ ഇടപെടലുകൾ നിയന്ത്രിക്കാൻ രൂപകൽപ്പന ചെയ്തിട്ടുള്ള ഒരു നൂതന ഓർക്കസ്ട്രേഷൻ എഞ്ചിനാണ് Agent Framework-ന്റെ വർക്ക്ഫ്ലോ സിസ്റ്റം. [Pregel-ശൈലിയിലുള്ള നിർവഹണ മാതൃക](https://kowshik.github.io/JPregel/pregel_paper.pdf) ഉപയോഗിക്കുന്ന ഗ്രാഫ്-അധിഷ്ഠിത ആർക്കിടെക്ചറിലാണ് ഇത് നിർമ്മിച്ചിരിക്കുന്നത്; ഇതിൽ "supersteps" എന്ന സമന്വയിപ്പിച്ച ഘട്ടങ്ങളിലാണ് പ്രോസസ്സിംഗ് നടക്കുന്നത്.

### പ്രധാന ഘടകങ്ങൾ

ആർക്കിടെക്ചറിൽ മൂന്ന് പ്രധാന ഭാഗങ്ങളുണ്ട്:

1.  **എക്സിക്യൂട്ടറുകൾ**: ഇവയാണ് അടിസ്ഥാന പ്രോസസ്സിംഗ് യൂണിറ്റുകൾ. നമ്മുടെ ഉദാഹരണങ്ങളിൽ, `Agent` എന്നത് ഒരു തരം എക്സിക്യൂട്ടറാണ്. ഓരോ എക്സിക്യൂട്ടറിനും ഒന്നിലധികം മെസേജ് ഹാൻഡ്‌ലറുകൾ ഉണ്ടായിരിക്കാം; ലഭിക്കുന്ന സന്ദേശത്തിന്റെ തരത്തെ അടിസ്ഥാനമാക്കി അവ സ്വയമേവ പ്രവർത്തനക്ഷമമാകും.
2.  **എഡ്ജുകൾ**: എക്സിക്യൂട്ടറുകൾക്കിടയിൽ സന്ദേശങ്ങൾ കടന്നുപോകുന്ന പാത ഇവ നിർവചിക്കുന്നു. എഡ്ജുകൾക്ക് നിബന്ധനകൾ ഉണ്ടായിരിക്കാം; ഇത് വർക്ക്ഫ്ലോ ഗ്രാഫിലൂടെ വിവരങ്ങൾ ചലനാത്മകമായി റൂട്ട് ചെയ്യാൻ അനുവദിക്കുന്നു.
3.  **വർക്ക്ഫ്ലോ**: എക്സിക്യൂട്ടറുകൾ, എഡ്ജുകൾ, നിർവഹണത്തിന്റെ മൊത്തത്തിലുള്ള ഒഴുക്ക് എന്നിവ നിയന്ത്രിച്ച് മുഴുവൻ പ്രക്രിയയും ഓർക്കസ്ട്രേറ്റ് ചെയ്യുന്നത് ഈ ഘടകമാണ്. സന്ദേശങ്ങൾ ശരിയായ ക്രമത്തിൽ പ്രോസസ്സ് ചെയ്യപ്പെടുന്നുവെന്ന് ഇത് ഉറപ്പാക്കുകയും നിരീക്ഷണത്തിനായി ഇവന്റുകൾ സ്ട്രീം ചെയ്യുകയും ചെയ്യുന്നു.

*വർക്ക്ഫ്ലോ സിസ്റ്റത്തിന്റെ പ്രധാന ഘടകങ്ങൾ കാണിക്കുന്ന ഒരു ഡയഗ്രം.*

ഈ ഘടന, ക്രമാനുസൃത ശൃംഖലകൾ, സമാന്തര പ്രോസസ്സിംഗിനുള്ള ഫാൻ-ഔട്ട്/ഫാൻ-ഇൻ, സോപാധികമായ ഒഴുക്കുകൾക്കുള്ള സ്വിച്ച്-കേസ് ലോജിക് തുടങ്ങിയ അടിസ്ഥാന പാറ്റേണുകൾ ഉപയോഗിച്ച് ശക്തവും വ്യാപിപ്പിക്കാവുന്നതുമായ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കാൻ സഹായിക്കുന്നു.

## 3\. പ്രായോഗിക ഉദാഹരണങ്ങളും കോഡ് വിശകലനവും

ഇനി, ഫ്രെയിംവർക്ക് ഉപയോഗിച്ച് വ്യത്യസ്ത വർക്ക്ഫ്ലോ പാറ്റേണുകൾ എങ്ങനെ നടപ്പിലാക്കാമെന്ന് നോക്കാം. ഓരോ ഉദാഹരണത്തിനും Python, .NET കോഡുകൾ പരിശോധിക്കും.

### ഉദാഹരണം 1: അടിസ്ഥാന ക്രമാനുസൃത വർക്ക്ഫ്ലോ

ഇതാണ് ഏറ്റവും ലളിതമായ പാറ്റേൺ; ഇതിൽ ഒരു ഏജന്റിന്റെ ഔട്ട്‌പുട്ട് മറ്റൊന്നിലേക്ക് നേരിട്ട് കൈമാറുന്നു. യാത്രാ ശുപാർശ നൽകുന്ന ഹോട്ടലിലെ `FrontDesk` ഏജന്റും, തുടർന്ന് അത് പരിശോധിക്കുന്ന `Concierge` ഏജന്റും ഉൾപ്പെടുന്നതാണ് നമ്മുടെ സാഹചര്യം.

*അടിസ്ഥാന FrontDesk -\> Concierge വർക്ക്ഫ്ലോയുടെ ഡയഗ്രം.*

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

പാരീസിൽ എന്താണ് സന്ദർശിക്കേണ്ടതെന്ന് ഒരു യാത്രികൻ ശുപാർശ ചോദിക്കുന്നു.

1.  ചുരുക്കമായി മറുപടി നൽകാൻ രൂപകൽപ്പന ചെയ്ത `FrontDesk` ഏജന്റ്, ലൂവ്ര് മ്യൂസിയം സന്ദർശിക്കാൻ നിർദ്ദേശിക്കുന്നു.
2.  ആധികാരിക അനുഭവങ്ങൾക്ക് മുൻഗണന നൽകുന്ന `Concierge` ഏജന്റിന് ഈ നിർദ്ദേശം ലഭിക്കുന്നു. അത് ശുപാർശ പരിശോധിക്കുകയും, കൂടുതൽ പ്രാദേശികവും വിനോദസഞ്ചാരികൾ കുറഞ്ഞ് എത്തുന്നതുമായ ഒരു ബദൽ നിർദ്ദേശിച്ച് അഭിപ്രായം നൽകുകയും ചെയ്യുന്നു.

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

Python ഉദാഹരണത്തിൽ, ഓരോന്നിനും പ്രത്യേക നിർദ്ദേശങ്ങൾ നൽകി, ആദ്യം രണ്ട് ഏജന്റുകളെയും നിർവചിച്ച് സൃഷ്ടിക്കുന്നു.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

തുടർന്ന്, ഗ്രാഫ് നിർമ്മിക്കാൻ `WorkflowBuilder` ഉപയോഗിക്കുന്നു. `front_desk_agent` ആരംഭസ്ഥാനമായി സജ്ജീകരിക്കുകയും, അതിന്റെ ഔട്ട്‌പുട്ടിനെ `reviewer_agent`-മായി ബന്ധിപ്പിക്കാൻ ഒരു എഡ്ജ് സൃഷ്ടിക്കുകയും ചെയ്യുന്നു.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

അവസാനം, പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉപയോഗിച്ച് വർക്ക്ഫ്ലോ പ്രവർത്തിപ്പിക്കുന്നു.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET നടപ്പാക്കലും ഏറെക്കുറെ സമാനമായ യുക്തിയാണ് പിന്തുടരുന്നത്. ആദ്യം, ഏജന്റുകളുടെ പേരുകൾക്കും നിർദ്ദേശങ്ങൾക്കുമായി സ്ഥിരാങ്കങ്ങൾ നിർവചിക്കുന്നു.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ഏജന്റുകൾ Microsoft Foundry പ്രോജക്റ്റിൽ നിന്നുള്ള മോഡൽ-പിന്തുണയുള്ള Responses ക്ലയന്റ് പങ്കിടുന്നു. ഫ്രണ്ട് ഡെസ്കിന്റെ ശുപാർശ റിവ്യൂവറിലേക്ക് റൂട്ട് ചെയ്യുന്നത് `WorkflowBuilder` ആണ്.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

തുടർന്ന് ഉപയോക്താവിന്റെ സന്ദേശം ഉപയോഗിച്ച് വർക്ക്ഫ്ലോ പ്രവർത്തിപ്പിക്കുകയും ഫലങ്ങൾ തിരികെ സ്ട്രീം ചെയ്യുകയും ചെയ്യുന്നു.

### ഉദാഹരണം 2: ഒന്നിലധികം ഘട്ടങ്ങളുള്ള ക്രമാനുസൃത വർക്ക്ഫ്ലോ

കൂടുതൽ ഏജന്റുകളെ ഉൾപ്പെടുത്തിക്കൊണ്ട് ഈ പാറ്റേൺ അടിസ്ഥാന ക്രമം വിപുലീകരിക്കുന്നു. ഒന്നിലധികം ഘട്ടങ്ങളിലുള്ള പരിഷ്കരണമോ രൂപാന്തരണമോ ആവശ്യമായ പ്രക്രിയകൾക്ക് ഇത് അനുയോജ്യമാണ്.

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

ഒരു ഉപയോക്താവ് സ്വീകരണമുറിയുടെ ചിത്രം നൽകി ഫർണിച്ചറുകൾക്കുള്ള വിലക്കണക്ക് ചോദിക്കുന്നു.

1.  **Sales-Agent**: ചിത്രത്തിലുള്ള ഫർണിച്ചർ ഇനങ്ങൾ തിരിച്ചറിഞ്ഞ് ഒരു പട്ടിക തയ്യാറാക്കുന്നു.
2.  **Price-Agent**: ഇനങ്ങളുടെ പട്ടിക സ്വീകരിച്ച്, കുറഞ്ഞ ബജറ്റ്, മധ്യനിര, പ്രീമിയം ഓപ്ഷനുകൾ ഉൾപ്പെടുന്ന വിശദമായ വിലവിഭജനം നൽകുന്നു.
3.  **Quote-Agent**: വിലനിർണ്ണയം നടത്തിയ പട്ടിക സ്വീകരിച്ച്, Markdown-ൽ ഔപചാരികമായ വിലക്കണക്ക് രേഖയാക്കി രൂപപ്പെടുത്തുന്നു.

*Sales -\> Price -\> Quote വർക്ക്ഫ്ലോയുടെ ഡയഗ്രം.*

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

മൂന്ന് ഏജന്റുകളെ നിർവചിച്ചിരിക്കുന്നു; ഓരോന്നിനും പ്രത്യേക ചുമതലയുണ്ട്. ശൃംഖല സൃഷ്ടിക്കാൻ `add_edge` ഉപയോഗിച്ചാണ് വർക്ക്ഫ്ലോ നിർമ്മിക്കുന്നത്: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ഇൻപുട്ട്, ടെക്സ്റ്റും ചിത്രത്തിന്റെ URI-യും ഉൾക്കൊള്ളുന്ന ഒരു `ChatMessage` ആണ്. അന്തിമ വിലക്കണക്ക് സൃഷ്ടിക്കുന്നതുവരെ ഓരോ ഏജന്റിന്റെയും ഔട്ട്‌പുട്ട് ക്രമത്തിൽ അടുത്തതിലേക്ക് കൈമാറുന്നത് ഫ്രെയിംവർക്ക് കൈകാര്യം ചെയ്യുന്നു.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET ഉദാഹരണം Python പതിപ്പിന് സമാനമാണ്. മൂന്ന് ഏജന്റുകൾ (`salesAgent`, `priceAgent`, `quoteAgent`) സൃഷ്ടിക്കുന്നു. `WorkflowBuilder` അവയെ ക്രമാനുസൃതമായി ബന്ധിപ്പിക്കുന്നു.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

ചിത്രത്തിലെ ഡാറ്റയും (ബൈറ്റുകളായി) ടെക്സ്റ്റ് പ്രോംപ്റ്റും ഉൾപ്പെടുത്തി ഉപയോക്താവിന്റെ സന്ദേശം നിർമ്മിക്കുന്നു. `InProcessExecution.RunStreamingAsync` രീതി വർക്ക്ഫ്ലോ ആരംഭിക്കുകയും സ്ട്രീമിൽ നിന്ന് അന്തിമ ഔട്ട്‌പുട്ട് ശേഖരിക്കുകയും ചെയ്യുന്നു.

### ഉദാഹരണം 3: സമാന്തര വർക്ക്ഫ്ലോ

സമയം ലാഭിക്കാൻ ജോലികൾ ഒരേസമയം ചെയ്യാൻ കഴിയുമ്പോൾ ഈ പാറ്റേൺ ഉപയോഗിക്കുന്നു. ഒന്നിലധികം ഏജന്റുകളിലേക്കുള്ള "ഫാൻ-ഔട്ടും", ഫലങ്ങൾ സംയോജിപ്പിക്കാനുള്ള "ഫാൻ-ഇനും" ഇതിൽ ഉൾപ്പെടുന്നു.

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

സിയാറ്റിലേക്കുള്ള ഒരു യാത്ര ആസൂത്രണം ചെയ്യാൻ ഉപയോക്താവ് ആവശ്യപ്പെടുന്നു.

1.  **ഡിസ്‌പാച്ചർ (ഫാൻ-ഔട്ട്)**: ഉപയോക്താവിന്റെ അഭ്യർത്ഥന ഒരേസമയം രണ്ട് ഏജന്റുകൾക്ക് അയയ്ക്കുന്നു.
2.  **Researcher-Agent**: ഡിസംബറിൽ സിയാറ്റിലേക്കുള്ള യാത്രയ്ക്കായി ആകർഷണങ്ങൾ, കാലാവസ്ഥ, പ്രധാന പരിഗണനകൾ എന്നിവയെക്കുറിച്ച് ഗവേഷണം നടത്തുന്നു.
3.  **Plan-Agent**: സ്വതന്ത്രമായി ഓരോ ദിവസത്തെയും വിശദമായ യാത്രാപരിപാടി തയ്യാറാക്കുന്നു.
4.  **അഗ്രിഗേറ്റർ (ഫാൻ-ഇൻ)**: ഗവേഷകന്റെയും ആസൂത്രകന്റെയും ഔട്ട്‌പുട്ടുകൾ ശേഖരിച്ച് അന്തിമ ഫലമായി ഒന്നിച്ച് അവതരിപ്പിക്കുന്നു.

*സമാന്തര Researcher, Planner വർക്ക്ഫ്ലോയുടെ ഡയഗ്രം.*

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

രണ്ട് ഏജന്റുകൾക്കും ഒരേ അഭ്യർത്ഥന അയയ്ക്കാൻ നോട്ട്ബുക്ക് ഒരു `InputDispatcher` എക്സിക്യൂട്ടർ ഉപയോഗിക്കുന്നു. തുടർന്ന് `WorkflowBuilder` ആ സന്ദേശം ഒന്നിലധികം ശാഖകളിലേക്ക് അയയ്ക്കുകയും രണ്ട് ഏജന്റുകളെയും ഔട്ട്‌പുട്ട് എക്സിക്യൂട്ടറുകളായി നിയോഗിക്കുകയും ചെയ്യുന്നു:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

രണ്ട് ഏജന്റുകൾക്കും യഥാർത്ഥ അഭ്യർത്ഥന സ്വതന്ത്രമായി ലഭിക്കുന്നു. ആ അഭ്യർത്ഥനയിൽ നിന്ന് പ്ലാനർ ഒരു യാത്രാപരിപാടി തയ്യാറാക്കുന്നു; ഈ ഗ്രാഫിൽ ഗവേഷകന്റെ മറുപടി അതിന് ഉപയോഗിക്കാനാവില്ല. ഓരോ ഉത്തരവും അതിന്റെ `event.executor_id` ഉപയോഗിച്ച് തിരിച്ചറിയാൻ വർക്ക്ഫ്ലോയുടെ ഔട്ട്‌പുട്ട് ഇവന്റുകൾ സ്ട്രീം ചെയ്യുക; പൂർത്തിയാകുന്ന ക്രമം മാറാം, അതിനാൽ മറുപടികളുടെ സ്ഥാനത്തെ അടിസ്ഥാനമാക്കി അർത്ഥം നിശ്ചയിക്കരുത്.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

പ്ലാനർ ഗവേഷകന്റെ കണ്ടെത്തലുകൾ ഉപയോഗിക്കണമെങ്കിൽ, ഫാൻ-ഔട്ടിന് പകരം ക്രമാനുസൃത എഡ്ജ് ഉപയോഗിക്കുക:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ക്രമാനുസൃത ഗ്രാഫ്, പ്ലാനർ പ്രവർത്തിക്കുന്നതിന് മുമ്പ് ഗവേഷകന്റെ ഔട്ട്‌പുട്ട് പ്ലാനറിലേക്ക് കൈമാറുന്നു. ഈ പാറ്റേണിനായി [ക്രമാനുസൃത വർക്ക്ഫ്ലോ ഉദാഹരണം](#case-2-multi-step-sequential-workflow) കാണുക.

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET-ൽ, ഈ പാറ്റേൺ നിർവചിക്കാൻ കൂടുതൽ വ്യക്തമായ രീതിയാവശ്യമാണ്. ഫാൻ-ഔട്ട്, ഫാൻ-ഇൻ യുക്തി കൈകാര്യം ചെയ്യാൻ ഇഷ്ടാനുസൃത എക്സിക്യൂട്ടറുകളായ (`ConcurrentStartExecutor`, `ConcurrentAggregationExecutor`) സൃഷ്ടിക്കുന്നു.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

തുടർന്ന് `WorkflowBuilder` ഈ ഇഷ്ടാനുസൃത എക്സിക്യൂട്ടറുകളും ഏജന്റുകളും ഉപയോഗിച്ച് ഗ്രാഫ് നിർമ്മിക്കാൻ `AddFanOutEdge`, `AddFanInBarrierEdge` എന്നിവ ഉപയോഗിക്കുന്നു.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ഉദാഹരണം 4: സോപാധിക വർക്ക്ഫ്ലോ

ഇടക്കാല ഫലങ്ങളെ അടിസ്ഥാനമാക്കി സിസ്റ്റത്തിന് വ്യത്യസ്ത പാതകൾ തിരഞ്ഞെടുക്കാൻ അനുവദിക്കുന്ന ശാഖിതമായ യുക്തിയാണ് സോപാധിക വർക്ക്ഫ്ലോകളിൽ ഉൾപ്പെടുന്നത്.

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

ഒരു സാങ്കേതിക ട്യൂട്ടോറിയൽ സൃഷ്ടിക്കുകയും പ്രസിദ്ധീകരിക്കുകയും ചെയ്യുന്നത് ഈ വർക്ക്ഫ്ലോ സ്വയമേവ നിർവഹിക്കുന്നു.

1.  **Evangelist-Agent**: നൽകിയിരിക്കുന്ന ഒരു രൂപരേഖയും URL-കളും അടിസ്ഥാനമാക്കി ട്യൂട്ടോറിയലിന്റെ കരട് തയ്യാറാക്കുന്നു.
2.  **ContentReviewer-Agent**: കരട് പരിശോധിക്കുന്നു. വാക്കുകളുടെ എണ്ണം 200-ൽ കൂടുതലാണോ എന്ന് ഇത് പരിശോധിക്കുന്നു.
3.  **സോപാധിക ശാഖ**:
      * **അംഗീകരിച്ചാൽ (`Yes`)**: വർക്ക്ഫ്ലോ `Publisher-Agent`-ലേക്ക് മുന്നേറുന്നു.
      * **നിരസിച്ചാൽ (`No`)**: വർക്ക്ഫ്ലോ നിർത്തുകയും നിരസിക്കാനുള്ള കാരണം ഔട്ട്‌പുട്ടായി നൽകുകയും ചെയ്യുന്നു.
4.  **Publisher-Agent**: കരട് അംഗീകരിച്ചാൽ, ഈ ഏജന്റ് ഉള്ളടക്കം ഒരു Markdown ഫയലിൽ സംരക്ഷിക്കുന്നു.

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

സോപാധിക യുക്തി നടപ്പിലാക്കാൻ ഈ ഉദാഹരണം `select_targets` എന്ന ഇഷ്ടാനുസൃത ഫംഗ്ഷൻ ഉപയോഗിക്കുന്നു. ഈ ഫംഗ്ഷൻ `add_multi_selection_edge_group`-ലേക്ക് കൈമാറുകയും റിവ്യൂവറുടെ ഔട്ട്‌പുട്ടിലെ `review_result` ഫീൽഡിനെ അടിസ്ഥാനമാക്കി വർക്ക്ഫ്ലോയെ നയിക്കുകയും ചെയ്യുന്നു.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

ഏജന്റുകളിൽ നിന്നുള്ള JSON ഔട്ട്‌പുട്ട് പാഴ്സ് ചെയ്ത്, തിരഞ്ഞെടുക്കൽ ഫംഗ്ഷന് പരിശോധിക്കാവുന്ന ശക്തമായ ടൈപ്പ് നിർവചിച്ച ഒബ്ജക്റ്റുകളാക്കി മാറ്റാൻ `to_reviewer_result` പോലുള്ള ഇഷ്ടാനുസൃത എക്സിക്യൂട്ടറുകൾ ഉപയോഗിക്കുന്നു.

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET-ൽ, കരട് തയ്യാറാക്കുന്ന ഏജന്റ് പ്രോജക്റ്റിന്റെ Bing Search ഉപയോഗിച്ചുള്ള ഗ്രൗണ്ടിംഗ് കണക്ഷൻ ഉപയോഗിക്കുന്നു. റിവ്യൂവറുടെ ഘടനാപരമായ പ്രതികരണം ഒരു `ReviewResult` ആയി മാറുന്നു; ടൈപ്പ് നിർവചിച്ച എഡ്ജ് നിബന്ധനകൾ Code Interpreter പ്രസാധകനെയോ തിരുത്തൽ അറിയിപ്പിനെയോ തിരഞ്ഞെടുക്കുന്നു.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

`Yes` മാത്രമാണ് `publishExecutor`-ലേക്ക് എത്തുന്നത്; `No` കാരണം സഹിതം കരട് തിരുത്തലിനായി തിരികെ അയയ്ക്കുന്നു. റിവ്യൂ എക്സിക്യൂട്ടർ മറ്റേതൊരു മൂല്യവും നിരസിക്കുന്നു.

## ഉപസംഹാരം

സങ്കീർണ്ണമായ മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങൾ ഓർക്കസ്ട്രേറ്റ് ചെയ്യുന്നതിനുള്ള ശക്തവും വഴക്കമുള്ളതുമായ അടിത്തറയാണ് Microsoft Agent Framework Workflow നൽകുന്നത്. ഗ്രാഫ്-അധിഷ്ഠിത ആർക്കിടെക്ചറും പ്രധാന ഘടകങ്ങളും പ്രയോജനപ്പെടുത്തി, ഡെവലപ്പർമാർക്ക് Python, .NET എന്നിവയിൽ സങ്കീർണ്ണമായ വർക്ക്ഫ്ലോകൾ രൂപകൽപ്പന ചെയ്ത് നടപ്പിലാക്കാൻ കഴിയും. നിങ്ങളുടെ ആപ്ലിക്കേഷന് ലളിതമായ ക്രമാനുസൃത പ്രോസസ്സിംഗോ, സമാന്തര നിർവഹണമോ, ചലനാത്മക സോപാധിക യുക്തിയോ ആവശ്യമാണെങ്കിലും, ശക്തവും വ്യാപിപ്പിക്കാവുന്നതും ടൈപ്പ്-സുരക്ഷിതവുമായ AI-പിന്തുണയുള്ള പരിഹാരങ്ങൾ നിർമ്മിക്കാൻ ആവശ്യമായ ടൂളുകൾ ഫ്രെയിംവർക്ക് നൽകുന്നു.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->