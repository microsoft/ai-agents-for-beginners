# Microsoft Agent Framework Workflow ഉപയോഗിച്ച് മൾട്ടി-ഏജന്റ് ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ

Microsoft Agent Framework ഉപയോഗിച്ച് മൾട്ടി-ഏജന്റ് ആപ്ലിക്കേഷനുകൾ മനസ്സിലാക്കാനും നിർമ്മിക്കാനും ഈ ട്യൂട്ടോറിയൽ നിങ്ങളെ വഴിനടത്തും. മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങളുടെ അടിസ്ഥാന ആശയങ്ങൾ പരിശോധിക്കുകയും ഫ്രെയിംവർക്കിന്റെ Workflow ഘടകത്തിന്റെ ആർക്കിടെക്ചറിലേക്ക് ആഴത്തിൽ കടക്കുകയും വിവിധ വർക്ക്ഫ്ലോ മാതൃകകൾക്കായുള്ള Python, .NET പ്രായോഗിക ഉദാഹരണങ്ങൾ പരിചയപ്പെടുകയും ചെയ്യും.

### കണ്ടീഷണൽ വർക്ക്ഫ്ലോയ്ക്കുള്ള Microsoft Foundry മുൻവ്യവസ്ഥകൾ

Lesson 8-ലെ കണ്ടീഷണൽ വർക്ക്ഫ്ലോയ്ക്ക് Responses API, ഘടനാപരമായ ഔട്ട്‌പുട്ട്, സാമ്പിളിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന ഉപകരണങ്ങൾ എന്നിവ പിന്തുണയ്ക്കുന്ന വിന്യാസമുള്ള ഒരു Foundry പ്രോജക്റ്റ് ആവശ്യമാണ്. കൂടാതെ പണമടച്ചുള്ള **Grounding with Bing Search** റിസോഴ്‌സ് പ്രോജക്റ്റുമായി ബന്ധിപ്പിച്ചിരിക്കണം. സൈൻ ഇൻ ചെയ്ത ഐഡന്റിറ്റിക്ക് പ്രോജക്റ്റിൽ **Foundry User** അനുമതിയും Bing കണക്ഷൻ ഉപയോഗിക്കാനുള്ള അനുമതിയും ഉണ്ടായിരിക്കണം. കണക്ഷൻ സൃഷ്ടിക്കാനോ മാറ്റാനോ **Foundry Project Manager** അനുമതിയുള്ള ഒരു പ്രോജക്റ്റ് അഡ്മിനിസ്ട്രേറ്ററോട് ആവശ്യപ്പെടുക. Azure സൈൻ-ഇൻ ചെയ്യുന്നതിനും കണക്ഷൻ സജ്ജീകരിക്കുന്നതിനും [കോഴ്‌സ് സജ്ജീകരണം](../../../00-course-setup/README.md) നോക്കുക.

## 1\. മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങൾ മനസ്സിലാക്കൽ

ഒരു AI Agent എന്നത് ഒരു സാധാരണ Large Language Model-ന്റെ കഴിവുകൾക്കപ്പുറം പ്രവർത്തിക്കുന്ന ഒരു സിസ്റ്റമാണ് (LLM). അതിന് പരിസരം ഗ്രഹിക്കാനും തീരുമാനങ്ങളെടുക്കാനും നിർദ്ദിഷ്ട ലക്ഷ്യങ്ങൾ കൈവരിക്കുന്നതിനായി നടപടികൾ സ്വീകരിക്കാനും കഴിയും. ഒറ്റ ഏജന്റിന് മാത്രം കൈകാര്യം ചെയ്യാൻ ബുദ്ധിമുട്ടുള്ളതോ അസാധ്യമായതോ ആയ ഒരു പ്രശ്നം പരിഹരിക്കാൻ നിരവധി ഏജന്റുകൾ സഹകരിക്കുന്നതാണ് മൾട്ടി-ഏജന്റ് സിസ്റ്റം.

### പൊതുവായ ആപ്ലിക്കേഷൻ സാഹചര്യങ്ങൾ

  * **സങ്കീർണ്ണമായ പ്രശ്നപരിഹാരം**: വലിയൊരു ചുമതലയെ ചെറിയ ഉപചുമതലകളായി വിഭജിക്കുന്നു (ഉദാ., കമ്പനി മുഴുവനുമുള്ള ഒരു പരിപാടി ആസൂത്രണം ചെയ്യൽ) വിദഗ്ധ ഏജന്റുകൾ കൈകാര്യം ചെയ്യുന്ന ചെറിയ ഉപചുമതലകളായി (ഉദാ., ബജറ്റ് ഏജന്റ്, ലോജിസ്റ്റിക്സ് ഏജന്റ്, മാർക്കറ്റിംഗ് ഏജന്റ്).
  * **വെർച്വൽ അസിസ്റ്റന്റുകൾ**: ഷെഡ്യൂൾ ചെയ്യൽ, ഗവേഷണം, ബുക്കിംഗ് തുടങ്ങിയ ചുമതലകൾ മറ്റ് പ്രത്യേക ഏജന്റുകൾക്ക് ഏൽപ്പിക്കുന്ന ഒരു മുഖ്യ അസിസ്റ്റന്റ് ഏജന്റ്.
  * **സ്വയമേവയുള്ള ഉള്ളടക്ക സൃഷ്ടി**: ഒരു ഏജന്റ് ഉള്ളടക്കത്തിന്റെ കരട് തയ്യാറാക്കുകയും മറ്റൊന്ന് കൃത്യതയും ശൈലിയും പരിശോധിക്കുകയും മൂന്നാമത്തേത് പ്രസിദ്ധീകരിക്കുകയും ചെയ്യുന്ന വർക്ക്ഫ്ലോ.

### മൾട്ടി-ഏജന്റ് മാതൃകകൾ

മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങളെ അവ പരസ്പരം എങ്ങനെ ഇടപെടണമെന്ന് നിർണ്ണയിക്കുന്ന പല മാതൃകകളിലായി ക്രമീകരിക്കാം:

  * **ക്രമാനുസൃതം**: അസംബ്ലി ലൈനിലെന്നപോലെ, മുൻകൂട്ടി നിശ്ചയിച്ച ക്രമത്തിൽ ഏജന്റുകൾ പ്രവർത്തിക്കുന്നു. ഒരു ഏജന്റിന്റെ ഔട്ട്‌പുട്ട് അടുത്ത ഏജന്റിന്റെ ഇൻപുട്ടാകുന്നു.
  * **സമാന്തരം**: ഒരു ചുമതലയുടെ വ്യത്യസ്ത ഭാഗങ്ങളിൽ ഏജന്റുകൾ ഒരേസമയം പ്രവർത്തിക്കുകയും അവസാനം അവയുടെ ഫലങ്ങൾ ഒന്നിച്ചുചേർക്കുകയും ചെയ്യുന്നു.
  * **കണ്ടീഷണൽ**: ഒരു ഏജന്റിന്റെ ഔട്ട്‌പുട്ടിനെ ആശ്രയിച്ച് വർക്ക്ഫ്ലോ വ്യത്യസ്ത വഴികളിലൂടെ മുന്നേറുന്നു; if-then-else പ്രസ്താവനയ്ക്ക് സമാനമായി.

## 2\. Microsoft Agent Framework Workflow ആർക്കിടെക്ചർ

Agent Framework-ന്റെ വർക്ക്ഫ്ലോ സിസ്റ്റം, ഒന്നിലധികം ഏജന്റുകൾ തമ്മിലുള്ള സങ്കീർണ്ണമായ ഇടപെടലുകൾ കൈകാര്യം ചെയ്യാൻ രൂപകൽപ്പന ചെയ്ത നൂതന ഓർക്കസ്‌ട്രേഷൻ എൻജിനാണ്. ഇത് [Pregel-ശൈലിയിലുള്ള നിർവഹണ മാതൃക](https://kowshik.github.io/JPregel/pregel_paper.pdf)ഉപയോഗിക്കുന്ന ഗ്രാഫ്-അധിഷ്ഠിത ആർക്കിടെക്ചറിലാണ് നിർമ്മിച്ചിരിക്കുന്നത്. ഇതിൽ "superstep" എന്ന് വിളിക്കുന്ന സമന്വയിപ്പിച്ച ഘട്ടങ്ങളിലാണ് പ്രോസസ്സിംഗ് നടക്കുന്നത്.

### പ്രധാന ഘടകങ്ങൾ

ഈ ആർക്കിടെക്ചറിൽ മൂന്ന് പ്രധാന ഭാഗങ്ങളുണ്ട്:

1.  **എക്സിക്യൂട്ടറുകൾ**: ഇവയാണ് അടിസ്ഥാന പ്രോസസ്സിംഗ് യൂണിറ്റുകൾ. ഞങ്ങളുടെ ഉദാഹരണങ്ങളിൽ, ഒരു `Agent` എന്നത് ഒരു തരം എക്സിക്യൂട്ടറാണ്. ഓരോ എക്സിക്യൂട്ടറിനും ലഭിക്കുന്ന സന്ദേശത്തിന്റെ തരം അനുസരിച്ച് സ്വയമേവ പ്രവർത്തിക്കുന്ന ഒന്നിലധികം സന്ദേശ ഹാൻഡ്ലറുകൾ ഉണ്ടായിരിക്കാം.
2.  **എഡ്ജുകൾ**: എക്സിക്യൂട്ടറുകൾക്കിടയിൽ സന്ദേശങ്ങൾ സഞ്ചരിക്കുന്ന പാത ഇവ നിർവചിക്കുന്നു. എഡ്ജുകൾക്ക് വ്യവസ്ഥകൾ നൽകാനാകും; അതിലൂടെ വർക്ക്ഫ്ലോ ഗ്രാഫിലൂടെ വിവരങ്ങൾ ചലനാത്മകമായി വഴിതിരിച്ചുവിടാം.
3.  **വർക്ക്ഫ്ലോ**: എക്സിക്യൂട്ടറുകൾ, എഡ്ജുകൾ, നിർവഹണത്തിന്റെ മൊത്തത്തിലുള്ള ഒഴുക്ക് എന്നിവ കൈകാര്യം ചെയ്ത് മുഴുവൻ പ്രക്രിയയും ഈ ഘടകം ഓർക്കസ്‌ട്രേറ്റ് ചെയ്യുന്നു. സന്ദേശങ്ങൾ ശരിയായ ക്രമത്തിൽ പ്രോസസ്സ് ചെയ്യപ്പെടുന്നുവെന്ന് ഇത് ഉറപ്പാക്കുകയും നിരീക്ഷണത്തിനായി ഇവന്റുകൾ സ്ട്രീം ചെയ്യുകയും ചെയ്യുന്നു.

*വർക്ക്ഫ്ലോ സിസ്റ്റത്തിന്റെ പ്രധാന ഘടകങ്ങൾ കാണിക്കുന്ന ഒരു ചിത്രം.*

ക്രമാനുസൃത ശൃംഖലകൾ, ഫാൻ-ഔട്ട്/സമാന്തര പ്രോസസ്സിങ്ങിനുള്ള ഫാൻ-ഇൻ, കണ്ടീഷണൽ ഫ്ലോകൾക്കുള്ള switch-case ലോജിക് തുടങ്ങിയ അടിസ്ഥാന മാതൃകകൾ ഉപയോഗിച്ച് കരുത്തുറ്റതും വിപുലീകരിക്കാവുന്നതുമായ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കാൻ ഈ ഘടന സഹായിക്കുന്നു.

## 3\. പ്രായോഗിക ഉദാഹരണങ്ങളും കോഡ് വിശകലനവും

ഇനി, ഫ്രെയിംവർക്ക് ഉപയോഗിച്ച് വ്യത്യസ്ത വർക്ക്ഫ്ലോ മാതൃകകൾ എങ്ങനെ നടപ്പാക്കാമെന്ന് നോക്കാം. ഓരോ ഉദാഹരണത്തിനും Python, .NET കോഡ് പരിശോധിക്കും.

### സന്ദർഭം 1: അടിസ്ഥാന ക്രമാനുസൃത വർക്ക്ഫ്ലോ

ഒരു ഏജന്റിന്റെ ഔട്ട്‌പുട്ട് മറ്റൊന്നിലേക്ക് നേരിട്ട് കൈമാറുന്ന ഏറ്റവും ലളിതമായ മാതൃകയാണിത്. ഞങ്ങളുടെ സാഹചര്യത്തിൽ ഒരു ഹോട്ടൽ `FrontDesk` ഏജന്റ് യാത്രാ ശുപാർശ നൽകുകയും തുടർന്ന് അത് `Concierge` ഏജന്റ് അവലോകനം ചെയ്യുകയും ചെയ്യുന്നു.

*അടിസ്ഥാന FrontDesk -\> Concierge വർക്ക്ഫ്ലോയുടെ ചിത്രം.*

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

പാരീസിൽ ഒരു ശുപാർശ നൽകാൻ ഒരു യാത്രക്കാരൻ ആവശ്യപ്പെടുന്നു.

1.  ചുരുക്കമായി മറുപടി നൽകാൻ രൂപകൽപ്പന ചെയ്ത `FrontDesk` ഏജന്റ്, Louvre Museum സന്ദർശിക്കാൻ നിർദ്ദേശിക്കുന്നു.
2.  ആധികാരിക അനുഭവങ്ങൾക്ക് മുൻഗണന നൽകുന്ന `Concierge` ഏജന്റിന് ഈ നിർദ്ദേശം ലഭിക്കുന്നു. അത് ശുപാർശ അവലോകനം ചെയ്ത് കൂടുതൽ പ്രാദേശികവും വിനോദസഞ്ചാരികൾക്കായി മാത്രം ഒരുക്കാത്തതുമായ മറ്റൊരു ഓപ്ഷൻ നിർദ്ദേശിക്കുന്നു.

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

Python ഉദാഹരണത്തിൽ, ഓരോന്നിനും പ്രത്യേക നിർദ്ദേശങ്ങൾ നൽകി ആദ്യം രണ്ട് ഏജന്റുകളെ നിർവചിച്ച് സൃഷ്ടിക്കുന്നു.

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

അടുത്തതായി, `WorkflowBuilder` ഗ്രാഫ് നിർമ്മിക്കാൻ ഉപയോഗിക്കുന്നു. തുടർന്ന് `front_desk_agent` വർക്ക്ഫ്ലോ ആരംഭിച്ച് അതിന്റെ പ്രതികരണം `reviewer_agent`ലേക്ക് കൈമാറുന്നു. അവലോകകന്റെ പ്രതികരണമാണ് വർക്ക്ഫ്ലോ ഔട്ട്‌പുട്ട്.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

അവസാനമായി, പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉപയോഗിച്ച് വർക്ക്ഫ്ലോ നിർവഹിക്കുന്നു.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET നടപ്പാക്കലും വളരെ സമാനമായ ലോജിക്കാണ് പിന്തുടരുന്നത്. ആദ്യം, ഏജന്റുകളുടെ പേരുകൾക്കും നിർദ്ദേശങ്ങൾക്കുമായി സ്ഥിരാങ്കങ്ങൾ നിർവചിക്കുന്നു.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ഏജന്റുകൾ Microsoft Foundry പ്രോജക്റ്റിൽ നിന്നുള്ള, മോഡൽ പിന്തുണയുള്ള Responses ക്ലയന്റ് പങ്കിടുന്നു. `WorkflowBuilder` ഫ്രണ്ട് ഡെസ്കിന്റെ ശുപാർശ അവലോകകനിലേക്ക് കൈമാറുന്നു.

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

തുടർന്ന് ഉപയോക്താവിന്റെ സന്ദേശം ഉപയോഗിച്ച് വർക്ക്ഫ്ലോ പ്രവർത്തിപ്പിക്കുകയും ഫലങ്ങൾ സ്ട്രീം ചെയ്ത് തിരികെ നൽകുകയും ചെയ്യുന്നു.

### സന്ദർഭം 2: മൾട്ടി-സ്റ്റെപ്പ് ക്രമാനുസൃത വർക്ക്ഫ്ലോ

കൂടുതൽ ഏജന്റുകളെ ഉൾപ്പെടുത്തി അടിസ്ഥാന ക്രമത്തെ വികസിപ്പിക്കുന്നതാണ് ഈ മാതൃക. ഒന്നിലധികം ഘട്ടങ്ങളിലായി മെച്ചപ്പെടുത്തലോ പരിവർത്തനമോ ആവശ്യമായ പ്രക്രിയകൾക്ക് ഇത് അനുയോജ്യമാണ്.

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

ഒരു ലിവിംഗ് റൂമിന്റെ വിവരണത്തെയോ ചിത്രത്തെയോ അടിസ്ഥാനമാക്കി ഒരു ഉപയോക്താവ് ഫർണിച്ചറിന്റെ വിലക്കണക്ക് ആവശ്യപ്പെടുന്നു.

1.  **Sales-Agent**: ഫർണിച്ചർ ഇനങ്ങൾ തിരിച്ചറിഞ്ഞ് ഒരു പട്ടിക തയ്യാറാക്കുന്നു.
2.  **Price-Agent**: ഇനങ്ങളുടെ പട്ടികയെടുത്ത് ബജറ്റ്, മിഡ്-റേഞ്ച്, പ്രീമിയം ഓപ്ഷനുകൾ ഉൾപ്പെടുന്ന വിശദമായ വിലവിഭജനം നൽകുന്നു.
3.  **Quote-Agent**: വിലയിട്ട പട്ടിക സ്വീകരിച്ച് Markdown-ൽ ഔപചാരികമായ വിലക്കണക്ക് രേഖയായി ക്രമീകരിക്കുന്നു.

*Sales -\> Price -\> Quote വർക്ക്ഫ്ലോയുടെ ചിത്രം.*

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

പ്രത്യേക ചുമതലകളുള്ള മൂന്ന് ഏജന്റുകളെ നിർവചിക്കുന്നു. ഒരു ശൃംഖല സൃഷ്ടിക്കാൻ വർക്ക്ഫ്ലോ `add_edge` ഉപയോഗിച്ച് നിർമ്മിക്കുന്നു: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

ഇൻപുട്ട് മുറിയുടെ ടെക്സ്റ്റ് വിവരണമാണ്. ഓരോ ഏജന്റും അതിന്റെ പ്രതികരണം അടുത്ത ഏജന്റിന് കൈമാറുന്നു. Quote ഏജന്റിന്റെ പ്രതികരണമാണ് വർക്ക്ഫ്ലോ ഔട്ട്‌പുട്ട്.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET ഉദാഹരണം Python പതിപ്പിന് സമാനമാണ്. മൂന്ന് ഏജന്റുകളെ (`salesAgent`, `priceAgent`, `quoteAgent`) സൃഷ്ടിക്കുന്നു. അവയെ ക്രമാനുസൃതമായി ബന്ധിപ്പിക്കുന്നത് `WorkflowBuilder` ആണ്.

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

ഉപയോക്താവിന്റെ സന്ദേശം ചിത്ര ഡാറ്റയും (ബൈറ്റുകളായും) ടെക്സ്റ്റ് പ്രോംപ്റ്റും ചേർത്ത് നിർമ്മിക്കുന്നു. വർക്ക്ഫ്ലോ ആരംഭിക്കുന്നത് `InProcessExecution.RunStreamingAsync` മെതഡാണ്; സ്ട്രീമിൽ നിന്നാണ് അന്തിമ ഔട്ട്‌പുട്ട് ശേഖരിക്കുന്നത്.

### സന്ദർഭം 3: സമകാലിക വർക്ക്ഫ്ലോ

സമയം ലാഭിക്കാൻ ചുമതലകൾ ഒരേസമയം നിർവഹിക്കാവുന്ന സാഹചര്യങ്ങളിലാണ് ഈ മാതൃക ഉപയോഗിക്കുന്നത്. ഒന്നിലധികം ഏജന്റുകളിലേക്ക് "ഫാൻ-ഔട്ട്" ചെയ്ത് ഫലങ്ങൾ ഒന്നിച്ചുചേർക്കാൻ "ഫാൻ-ഇൻ" ചെയ്യുന്നതാണ് ഇതിൽ ഉൾപ്പെടുന്നത്.

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

സിയാറ്റിലേക്കുള്ള ഒരു യാത്ര ആസൂത്രണം ചെയ്യാൻ ഉപയോക്താവ് ആവശ്യപ്പെടുന്നു.

1.  **ഡിസ്‌പാച്ചർ (ഫാൻ-ഔട്ട്)**: ഉപയോക്താവിന്റെ അഭ്യർത്ഥന ഒരേസമയം രണ്ട് ഏജന്റുകൾക്ക് അയയ്ക്കുന്നു.
2.  **Researcher-Agent**: ഡിസംബറിൽ സിയാറ്റിലിലേക്കുള്ള യാത്രയ്ക്കായി ആകർഷണങ്ങൾ, കാലാവസ്ഥ, പ്രധാന പരിഗണനകൾ എന്നിവയെക്കുറിച്ച് ഗവേഷണം നടത്തുന്നു.
3.  **Plan-Agent**: ദിവസംപ്രതി വിശദമായ യാത്രാപരിപാടി സ്വതന്ത്രമായി തയ്യാറാക്കുന്നു.
4.  **അഗ്രിഗേറ്റർ (ഫാൻ-ഇൻ)**: ഗവേഷകനിൽ നിന്നും ആസൂത്രകനിൽ നിന്നുമുള്ള ഔട്ട്‌പുട്ടുകൾ ശേഖരിച്ച് അന്തിമ ഫലമായി ഒരുമിച്ച് അവതരിപ്പിക്കുന്നു.

*സമകാലിക Researcher, Planner വർക്ക്ഫ്ലോയുടെ ചിത്രം.*

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

നോട്ട്ബുക്ക് ഒരു `InputDispatcher` എക്സിക്യൂട്ടർ ഉപയോഗിച്ച് ഒരേ അഭ്യർത്ഥന രണ്ട് ഏജന്റുകൾക്കും അയയ്ക്കുന്നു. `WorkflowBuilder` തുടർന്ന് ആ സന്ദേശം ഫാൻ-ഔട്ട് ചെയ്ത് രണ്ട് ഏജന്റുകളെയും ഔട്ട്‌പുട്ട് എക്സിക്യൂട്ടറുകളായി നിശ്ചയിക്കുന്നു:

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

രണ്ട് ഏജന്റുകൾക്കും യഥാർത്ഥ അഭ്യർത്ഥന സ്വതന്ത്രമായി ലഭിക്കുന്നു. പ്ലാനർ ആ അഭ്യർത്ഥനയിൽ നിന്ന് യാത്രാപരിപാടി തയ്യാറാക്കുന്നു; ഈ ഗ്രാഫിൽ ഗവേഷകന്റെ പ്രതികരണം ഉപയോഗിക്കാൻ അതിന് കഴിയില്ല. ഓരോ ഉത്തരത്തിനും അതിന്റെ `event.executor_id`അടയാളം നൽകാൻ വർക്ക്ഫ്ലോയുടെ ഔട്ട്‌പുട്ട് ഇവന്റുകൾ സ്ട്രീം ചെയ്യുക; പൂർത്തിയാകുന്ന ക്രമം മാറാം, അതിനാൽ പ്രതികരണത്തിന്റെ സ്ഥാനത്തെ അടിസ്ഥാനമാക്കി അർത്ഥം നിശ്ചയിക്കരുത്.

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

ക്രമാനുസൃത ഗ്രാഫ്, പ്ലാനർ പ്രവർത്തിക്കുന്നതിന് മുമ്പ് ഗവേഷകന്റെ ഔട്ട്‌പുട്ട് പ്ലാനറിന് കൈമാറുന്നു. ഈ മാതൃകയ്ക്കായി [ക്രമാനുസൃത വർക്ക്ഫ്ലോ ഉദാഹരണം](#case-2-multi-step-sequential-workflow) കാണുക.

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET-ൽ ഈ മാതൃകയ്ക്ക് കൂടുതൽ വ്യക്തമായ നിർവചനം ആവശ്യമാണ്. ഫാൻ-ഔട്ട്, ഫാൻ-ഇൻ ലോജിക് കൈകാര്യം ചെയ്യാൻ ഇഷ്ടാനുസൃത എക്സിക്യൂട്ടറുകളായ (`ConcurrentStartExecutor` കൂടാതെ `ConcurrentAggregationExecutor`) സൃഷ്ടിക്കുന്നു.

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

തുടർന്ന് `WorkflowBuilder` ഉം `AddFanOutEdge` ഉം ഉപയോഗിച്ച് `AddFanInBarrierEdge` ഈ ഇഷ്ടാനുസൃത എക്സിക്യൂട്ടറുകളും ഏജന്റുകളും ഉൾപ്പെടുന്ന ഗ്രാഫ് നിർമ്മിക്കുന്നു.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### സന്ദർഭം 4: കണ്ടീഷണൽ വർക്ക്ഫ്ലോ

ഇടക്കാല ഫലങ്ങളെ ആശ്രയിച്ച് സിസ്റ്റത്തിന് വ്യത്യസ്ത വഴികൾ സ്വീകരിക്കാനാകുന്ന ബ്രാഞ്ചിംഗ് ലോജിക് കണ്ടീഷണൽ വർക്ക്ഫ്ലോകൾ അവതരിപ്പിക്കുന്നു.

#### സാഹചര്യത്തിന്റെ പശ്ചാത്തലം

സാങ്കേതിക ട്യൂട്ടോറിയൽ സൃഷ്ടിക്കുകയും പ്രസിദ്ധീകരിക്കുകയും ചെയ്യുന്നത് ഈ വർക്ക്ഫ്ലോ ഓട്ടോമേറ്റ് ചെയ്യുന്നു.

1.  **Evangelist-Agent**: നൽകിയ ഔട്ട്‌ലൈൻ, URL എന്നിവയുടെ അടിസ്ഥാനത്തിൽ ട്യൂട്ടോറിയലിന്റെ കരട് എഴുതുന്നു.
2.  **ContentReviewer-Agent**: കരട് അവലോകനം ചെയ്യുന്നു. വാക്കുകളുടെ എണ്ണം 200-ൽ കൂടുതലാണോ എന്ന് പരിശോധിക്കുന്നു.
3.  **കണ്ടീഷണൽ ബ്രാഞ്ച്**:
      * **അംഗീകരിച്ചാൽ (`Yes`)**: വർക്ക്ഫ്ലോ `Publisher-Agent`.
      * **നിരസിച്ചാൽ (`No`)**: വർക്ക്ഫ്ലോ നിർത്തി നിരസിച്ചതിന്റെ കാരണം ഔട്ട്‌പുട്ടായി നൽകുന്നു.
4.  **Publisher-Agent**: കരട് അംഗീകരിച്ചാൽ, ഈ ഏജന്റ് ഉള്ളടക്കം ഒരു Markdown ഫയലിൽ സേവ് ചെയ്യുന്നു.

#### Python നടപ്പാക്കലിന്റെ വിശകലനം

ഈ ഉദാഹരണം കണ്ടീഷണൽ ലോജിക് നടപ്പാക്കാൻ ഒരു ഇഷ്ടാനുസൃത ഫംഗ്ഷനായ `select_targets`ഉപയോഗിക്കുന്നു. ഈ ഫംഗ്ഷൻ `add_multi_selection_edge_group` ലേക്ക് കൈമാറുകയും `review_result` അവലോകകന്റെ ഔട്ട്‌പുട്ടിലെ ഫീൽഡിനെ അടിസ്ഥാനമാക്കി വർക്ക്ഫ്ലോയെ വഴിനടത്തുകയും ചെയ്യുന്നു.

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

പോലുള്ള ഇഷ്ടാനുസൃത എക്സിക്യൂട്ടറുകൾ `to_reviewer_result` ഏജന്റുകളുടെ JSON ഔട്ട്‌പുട്ട് പാഴ്സ് ചെയ്ത്, തിരഞ്ഞെടുപ്പ് ഫംഗ്ഷന് പരിശോധിക്കാവുന്ന ശക്തമായി ടൈപ്പ് ചെയ്ത ഒബ്ജക്റ്റുകളാക്കി മാറ്റാൻ ഉപയോഗിക്കുന്നു.

#### .NET (C\#) നടപ്പാക്കലിന്റെ വിശകലനം

.NET-ൽ ഡ്രാഫ്റ്റർ പ്രോജക്റ്റിലെ Grounding with Bing Search കണക്ഷൻ ഉപയോഗിക്കുന്നു. അവലോകകന്റെ ഘടനാപരമായ പ്രതികരണം ഒരു `ReviewResult`ആയി മാറുന്നു; ടൈപ്പ് ചെയ്ത എഡ്ജ് വ്യവസ്ഥകൾ Code Interpreter പബ്ലിഷറെയോ പുനരവലോകന അറിയിപ്പിനെയോ തിരഞ്ഞെടുക്കുന്നു.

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

മാത്രം `Yes` എത്തിച്ചേരുന്നു `publishExecutor`; `No` പുനരവലോകനത്തിനായി കാരണവും കരടും തിരികെ അയയ്ക്കുന്നു. മറ്റേതെങ്കിലും മൂല്യം അവലോകന എക്സിക്യൂട്ടർ നിരസിക്കുന്നു.

## ഉപസംഹാരം

സങ്കീർണ്ണമായ മൾട്ടി-ഏജന്റ് സിസ്റ്റങ്ങൾ ഓർക്കസ്‌ട്രേറ്റ് ചെയ്യുന്നതിനുള്ള കരുത്തുറ്റതും വഴക്കമുള്ളതുമായ അടിത്തറ Microsoft Agent Framework Workflow നൽകുന്നു. ഗ്രാഫ്-അധിഷ്ഠിത ആർക്കിടെക്ചറും പ്രധാന ഘടകങ്ങളും ഉപയോഗിച്ച് Python, .NET എന്നിവയിൽ നൂതന വർക്ക്ഫ്ലോകൾ ഡെവലപ്പർമാർക്ക് രൂപകൽപ്പന ചെയ്ത് നടപ്പാക്കാം. നിങ്ങളുടെ ആപ്ലിക്കേഷന് ലളിതമായ ക്രമാനുസൃത പ്രോസസ്സിങ്ങോ സമാന്തര നിർവഹണമോ ചലനാത്മകമായ കണ്ടീഷണൽ ലോജിക്കോ ആവശ്യമാണെങ്കിലും, കരുത്തുറ്റതും വിപുലീകരിക്കാവുന്നതും ടൈപ്പ്-സുരക്ഷിതവുമായ AI-പിന്തുണയുള്ള പരിഹാരങ്ങൾ നിർമ്മിക്കാനുള്ള ഉപകരണങ്ങൾ ഈ ഫ്രെയിംവർക്ക് നൽകുന്നു.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->