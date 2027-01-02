# മാറ്റങ്ങളുടെ രേഖ

ഇതിലെ ശ്രദ്ധേയമായ എല്ലാ മാറ്റങ്ങളും **AI Agents for Beginners** കോഴ്‌സിന്റെ മാറ്റങ്ങൾ ഈ ഫയലിൽ രേഖപ്പെടുത്തിയിരിക്കുന്നു.

## [Released] — 2026-12-07

### പുതിയത്

- **വ്യക്തിഗത അക്കൗണ്ട് ഉപയോഗിച്ചുള്ള Azure സൈൻ-ഇൻ മാർഗനിർദേശം** ഇതിൽ [കോഴ്‌സ് സജ്ജീകരണം](./00-course-setup/README.md)ഉൾപ്പെടുത്തി; ഇതിൽ ടെനന്റ് തിരഞ്ഞെടുക്കൽ, ഐച്ഛിക ടെനന്റ് പിൻ ചെയ്യൽ, Foundry പ്രോജക്റ്റ് ആക്‌സസ്, സജ്ജീകരണ പരിശോധന, ഓതന്റിക്കേഷൻ പ്രശ്‌നപരിഹാരം എന്നിവ ഉൾപ്പെടുന്നു.
- **പ്രവർത്തിപ്പിക്കാവുന്ന Foundry പ്രോംപ്റ്റ്-ഏജന്റ്, Copilot ഹാർനെസ് ഉദാഹരണങ്ങൾ** Lesson 02-ൽ ചേർത്തു; പ്രോംപ്റ്റ്, ഹോസ്റ്റ് ചെയ്‌ത, മറ്റ് Microsoft ഏജന്റ് തരങ്ങൾ താരതമ്യം ചെയ്യുന്ന മാർഗനിർദേശവും ഇതോടൊപ്പമുണ്ട്.
- **ഐച്ഛിക വിദൂര A2A ഡിപെൻഡൻസികൾ** ഇതിൽ [Lesson 11](./11-agentic-protocols/README.md)ചേർത്തു; ഇൻ-പ്രോസസ് സഹകരണം കാണിക്കുന്ന വർക്ക്ഫ്ലോ നോട്ട്ബുക്ക് ആയതിനാൽ, അവ ഡിഫോൾട്ട് കോഴ്‌സ് ഇൻസ്റ്റലേഷനിൽ നിന്ന് വേർതിരിച്ചിരിക്കുന്നു.
- **Lesson 08-ലെ ഒരേസമയം നടക്കുന്ന യാത്രാ ഉദാഹരണം തിരുത്തി** പ്ലാനർ സ്വതന്ത്രമായി പ്രവർത്തിക്കുന്നുവെന്നും, സ്ട്രീം ചെയ്യുന്ന ഓരോ ഉത്തരത്തിലും അതിന്റെ executor ID രേഖപ്പെടുത്തുന്നുവെന്നും ഉറപ്പാക്കി. ഗൈഡ് നോട്ട്ബുക്കിലെ fan-out ഗ്രാഫുമായി പൊരുത്തപ്പെടുത്തി, ക്രമാനുസൃത ഡിപെൻഡൻസി എപ്പോൾ ഉപയോഗിക്കണമെന്ന് വിശദീകരിച്ചു.

### മാറ്റങ്ങൾ

- **പ്രധാന README-യിലെ കോഴ്‌സ് അവലോകനവും പഠന മാർഗനിർദേശവും പുതുക്കി** കൂടാതെ [പഠന മാർഗ്ഗദർശി](./STUDY_GUIDE.md)Foundry, നേരിട്ടുള്ള Azure OpenAI, ലോക്കൽ പ്രൊവൈഡർ പാതകൾ വ്യക്തമാക്കുകയും പാഠഭാഗങ്ങളുടെ മുൻവ്യവസ്ഥകളിലേക്കുള്ള ലിങ്കുകൾ ചേർക്കുകയും ചെയ്തു.
- **Foundry-അധിഷ്ഠിത Python Agent Framework നോട്ട്ബുക്കുകൾക്കായുള്ള ഓതന്റിക്കേഷൻ ഏകീകരിച്ചു** ഐച്ഛിക ടെനന്റ് ലക്ഷ്യനിർണ്ണയവും പ്രവർത്തനക്ഷമമായ പ്രീഫ്ലൈറ്റ് പരിശോധനകളും സഹിതം Azure CLI ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുന്ന രീതിയിലേക്ക്. സജീവ Azure ക്രമീകരണങ്ങളോ ക്രെഡൻഷ്യലുകളോ ഉൾപ്പെടുത്തിയിട്ടില്ല.
- **ഡിഫോൾട്ട് SDK ഡിപെൻഡൻസി പിൻകൾ പുതുക്കി** കൂടാതെ ഐച്ഛിക A2A അഡാപ്റ്ററും SDK-യും പ്രത്യേകം രേഖപ്പെടുത്തി `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 MCP സെർവർ MCP SDK 2.x-ലേക്ക് മാറ്റി `MCPServer` API**, അതിന്റെ നേരിട്ടുള്ള ക്ലയന്റും പുതുക്കി `streamable_http_client`; Chainlit ഡെമോയുടെ MCP 1.x ഡിപെൻഡൻസി സെറ്റ് വേർതിരിച്ചു. കാലഹരണപ്പെട്ട സെർവർ ആരംഭിക്കുന്ന sampling അല്ലെങ്കിൽ logging അറിയിപ്പുകൾ ഇല്ലാതെ, പ്രോട്ടോക്കോൾ ഉദാഹരണം പുരോഗതിയും elicitation-ഉം കാണിക്കുന്നു.
- **സ്മോക്ക്-ടെസ്റ്റ് ഓതറൈസേഷൻ മാർഗനിർദേശം തിരുത്തി** ഡെവലപ്പറുടെ Foundry User റോളിന് പകരം workload identity-ക്കായി Foundry Agent Consumer ഉപയോഗിക്കാൻ നിർദേശിച്ചു.

### പരിശോധനയും പരിമിതികളും

- നിലവിലെ റൂട്ട്, വേർതിരിച്ച Chainlit ഡിപെൻഡൻസി സെറ്റുകൾ വിജയകരമായി പരിഹരിച്ചു `pip install --dry-run`; പ്രസിദ്ധീകരിച്ച പാക്കേജ് ഇൻഡക്സുകൾ Agent Framework, Azure, MCP എന്നിവയുടെ പിൻ ചെയ്ത പതിപ്പുകൾ നിലവിലുള്ളതാണെന്ന് സ്ഥിരീകരിച്ചു.
- ആറ് MCP ഇവന്റ്-സ്റ്റോർ പരിശോധനകൾ വിജയിച്ചു. MCP SDK 2.3.0-ലെ loopback ഇന്റഗ്രേഷൻ റൺ ടൂളുകൾ പട്ടികപ്പെടുത്തി, elicitation സ്വീകരിച്ചു, മൂന്ന് സെർവർ ടൂളുകളും പ്രവർത്തിപ്പിച്ചു, പുരോഗതി callback-കൾ സ്വീകരിച്ചു; Agent Framework Core 1.26.0-ൽ ലോക്കൽ ടെസ്റ്റ് ഏജന്റുകൾ ഉപയോഗിച്ചും ഒരേസമയം നടക്കുന്ന യാത്രാ ഗ്രാഫ് വിജയിച്ചു.
- മുമ്പത്തെ ലൈവ് പരിശോധനയിൽ പത്ത് പ്രധാന Python Agent Framework നോട്ട്ബുക്കുകളും Lesson 02-ലെ പ്രോംപ്റ്റ്-ഏജന്റ്, ഹാർനെസ് ഉദാഹരണങ്ങളും ഉൾപ്പെട്ടിരുന്നു; കൂടാതെ അഞ്ച് കേന്ദ്രീകൃത ഓതന്റിക്കേഷൻ പരിശോധനകൾ വിജയിച്ചു. നിലവിലെ ഡിപെൻഡൻസി പുതുക്കലിന് മുമ്പായിരുന്നു ആ പരിശോധന; നിലവിലെ പിൻ ചെയ്ത പതിപ്പുകളിൽ എല്ലാ നോട്ട്ബുക്കുകളും വിജയിക്കുമെന്ന് അത് തെളിയിക്കുന്നില്ല.
- ഐച്ഛിക A2A പാക്കേജ് ജോഡി ഡിപെൻഡൻസി പരിശോധനകളും ലോക്കൽ ക്ലയന്റ് സൃഷ്ടിക്കലും വിജയിച്ചു. വിദൂര A2A പരസ്പരപ്രവർത്തനക്ഷമത പരിശോധിച്ചിട്ടില്ല.
- വ്യക്തിഗത അക്കൗണ്ട് സൈൻ-ഇൻ, ഹോസ്റ്റ് ചെയ്‌ത Foundry പ്രവർത്തനം, Azure-അധിഷ്ഠിത നോട്ട്ബുക്ക് റൺകൾ, Lesson 08-ലെ Bing കണക്ഷൻ വർക്ക്ഫ്ലോ, ഹോസ്റ്റ് ചെയ്‌ത ഏജന്റ് വിന്യാസം എന്നിവ ലൈവായി പരിശോധിച്ചിട്ടില്ല; Lesson 08-ലെ വർക്ക്ഫ്ലോ ലോക്കൽ ടെസ്റ്റ് ഏജന്റുകൾ ഉപയോഗിച്ച് പരീക്ഷിച്ചു.
- സജീവ പ്രോജക്റ്റ് ക്രമീകരണങ്ങളോ ക്രെഡൻഷ്യലുകളോ ചേർത്തിട്ടില്ല; വിവർത്തന ഫയലുകൾ മാറ്റിയിട്ടില്ല.

## [Released] — 2026-12-02

### പുതിയത്

- **Microsoft ഏജന്റ് തരങ്ങളുടെ അവലോകനം** ഇതിൽ [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot-ന്റെ declarative/custom engine ഏജന്റുകളും Microsoft Foundry-യുടെ prompt, voice-based prompt, hosted ഏജന്റുകളും താരതമ്യം ചെയ്യുന്ന പട്ടികകൾ; Microsoft Copilot ഹാർനെസ് (പ്രിവ്യൂ) റൺടൈം മാർഗനിർദേശം; തിരഞ്ഞെടുക്കൽ ഗൈഡും അറിവ് പരിശോധിക്കുന്ന മൂന്ന് ചോദ്യങ്ങളും.
- **പരസ്പര ലിങ്കുകൾ** ഇവയിൽ നിന്ന് [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)എന്നിവയിലേക്കും [Lesson 16](./16-deploying-scalable-agents/README.md)എന്നതിലേക്കും; കൂടാതെ Lesson 12, 13 എന്നിവയിലെ context engineering, memory എന്നിവയിലേക്കുള്ള ലിങ്കുകളും.

### മാറ്റങ്ങൾ

- **Lesson 02-ലെ സേവന മാർഗനിർദേശം** ഇപ്പോൾ Microsoft Foundry Agent Service ഉപയോഗിക്കുന്നു (മുമ്പ് Azure AI Agent Service എന്നറിയപ്പെട്ടിരുന്നത്); പൊതുപ്രിവ്യൂവിനെക്കുറിച്ചുള്ള സമഗ്ര പ്രസ്താവന നീക്കുകയും, കോഴ്‌സിലെ V2 സ്റ്റാക്കിനെ പഴയ thread/run SDK ഉദാഹരണങ്ങളിൽ നിന്ന് വേർതിരിക്കുകയും നിലവിലെ ഡോക്യുമെന്റേഷനിലേക്കുള്ള ലിങ്കുകൾ ചേർക്കുകയും ചെയ്തു.
- **Lesson 16-ലെ ഹോസ്റ്റിംഗ് മാർഗനിർദേശം** ഹോസ്റ്റ് ചെയ്‌ത ഏജന്റിൽ ഓർക്കസ്‌ട്രേഷൻ സ്വന്തമായി കൈകാര്യം ചെയ്യുന്നതും, പ്രോംപ്റ്റ് ഏജന്റിൽ Foundry നിയന്ത്രിക്കുന്ന ഓർക്കസ്‌ട്രേഷനും തമ്മിലുള്ള വ്യത്യാസം ഇപ്പോൾ വ്യക്തമാക്കുന്നു. Microsoft Copilot ഹാർനെസ് പ്രിവ്യൂ ഉൽപ്പാദന ജോലിഭാരങ്ങൾക്ക് ശുപാർശ ചെയ്യുന്നില്ല.
- **നിലവിലെ ഉറവിടങ്ങളെ അടിസ്ഥാനമാക്കിയുള്ള തിരുത്തലുകളിൽ** പിന്തുണയ്ക്കുന്ന Microsoft 365 declarative-agent സാഹചര്യങ്ങൾക്ക് ശുപാർശ ചെയ്യുന്ന pro-code മാർഗമായി Work IQ Dev Tools ഉൾപ്പെടുത്തിയതും, standard-harness ഏജന്റിൽ നിന്ന് ഹാർനെസ്-പ്രവർത്തിത ഏജന്റ് സൃഷ്ടിക്കാനുള്ള Copilot Studio-യുടെ സൗകര്യവും ഉൾപ്പെടുന്നു.

### കുറിപ്പുകളും അറിയാവുന്ന പരിമിതികളും

- Foundry declarative വർക്ക്ഫ്ലോകൾ (പ്രിവ്യൂ) പിന്തുണ അവസാനിപ്പിച്ചത് **2026 ഡിസംബർ 1-ന്**; ; അവലോകനം Microsoft Agent Framework-ലെ കോഡ്-അധിഷ്ഠിത ഓർക്കസ്‌ട്രേഷനിലേക്കും മൈഗ്രേഷൻ മാർഗനിർദേശത്തിലേക്കും വിരൽചൂണ്ടുന്നു.
- ഉറവിടങ്ങൾ പരിശോധിച്ചത് **2026 ഡിസംബർ 2-ന്**. കോഡ് മാതൃകകൾ, നോട്ട്ബുക്കുകൾ, ഡിപെൻഡൻസികൾ, CI എന്നിവയിൽ മാറ്റമില്ല. വിവർത്തനങ്ങളും വിവർത്തനം ചെയ്ത ചിത്രങ്ങളും ലയിപ്പിച്ചതിന് ശേഷം Co-op Translator-ന് വിട്ടിരിക്കുന്നു.

## [Released] — 2026-07-14

പുതുതായി ഒഴിവാക്കപ്പെട്ട രണ്ട് മോഡലുകളിൽ നിന്ന് കോഴ്‌സിനെ മാറ്റി, ശേഷിക്കുന്ന നോട്ട്ബുക്കുകൾ സ്ഥിരതയുള്ള Microsoft Agent Framework API-യിലേക്ക് മാറ്റി, ലൈവ് Microsoft Foundry വിന്യാസത്തിനെതിരെ Python നോട്ട്ബുക്കുകൾ സാധൂകരിച്ചുമാണ് ഈ റിലീസ്.

### മാറ്റങ്ങൾ

- **ഒഴിവാക്കപ്പെട്ട മോഡലുകളിൽ നിന്ന് മാറ്റി (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** ഇരുവരും `gpt-4.1` കൂടാതെ `gpt-4.1-mini` ഇപ്പോൾ ഒഴിവാക്കപ്പെട്ടവയാണ് (പ്രസിദ്ധീകരിച്ച പിന്തുണ അവസാനിക്കുന്ന തീയതി **2026 ഒക്ടോബർ 14**)ആണ്. കോഴ്‌സിലെ എല്ലാ പരാമർശങ്ങളും മാറ്റി (ഡോക്യുമെന്റുകളിലും, `.env.example`Python/.NET നോട്ട്ബുക്കുകളിലും ഉദാഹരണങ്ങളിലും) ഒഴിവാക്കാത്ത `gpt-5-mini`ആക്കി. Lesson 16-ലെ മോഡൽ-റൂട്ടിംഗ് ഉദാഹരണം ചെറുതും/വലുതുമായ വ്യത്യാസം നിലനിർത്തുന്നു; ഉപയോഗിക്കുന്നത് `gpt-5-nano` (ചെറുതും) കൂടാതെ `gpt-5-mini` (വലുതും)ആണ്. ഉൾപ്പെടുത്തിയ മൂന്നാംകക്ഷി ഫയലുകൾ ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))എന്നിവയും, പഴയ GitHub Models വാചകവും `azure-openai-to-responses` skill-ന്റെ ശേഷി കുറിപ്പുകളും ഉദ്ദേശ്യപൂർവം മാറ്റമില്ലാതെ വിട്ടു.
- **Lesson 14 handoff നോട്ട്ബുക്ക് സ്ഥിരതയുള്ള API-യിലേക്ക് മാറ്റി.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ഇപ്പോൾ ഇത് ഉപയോഗിക്കുന്നു `agent_framework.orchestrations.HandoffBuilder` ഉപയോഗിച്ച് `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`അധിഷ്ഠിത സ്ട്രീമിംഗ്; കൂടാതെ `FoundryChatClient` (നീക്കംചെയ്ത pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` ചിഹ്നങ്ങൾക്ക് പകരം).
- **Lesson 14 human-in-the-loop നോട്ട്ബുക്ക് സ്ഥിരതയുള്ള API-യിലേക്ക് മാറ്റി.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ഇപ്പോൾ താൽക്കാലികമായി നിർത്തുന്നത് `ctx.request_info(...)` + `@response_handler` (നീക്കംചെയ്ത `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)ന് പകരം; ഇതുപയോഗിച്ച് നിർമ്മിക്കുന്നു `WorkflowBuilder(start_executor=..., output_executors=[...])`; ഘടനാപരമായ ഔട്ട്‌പുട്ട് കൈകാര്യം ചെയ്യുന്നത് `default_options={"response_format": ...}`വഴി; നോട്ട്ബുക്ക് മേൽനോട്ടമില്ലാതെ പ്രവർത്തിക്കാൻ scripted ഉത്തരം ഉപയോഗിക്കുന്നു (തടഞ്ഞുനിൽക്കുന്ന `input()`).
- **പരിസ്ഥിതി ക്രമീകരണം** ([.env.example](../../.env.example)): മോഡൽ വിന്യാസ നാമങ്ങൾ മാറ്റി `gpt-5-mini`; ചേർത്തത് `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 റൂട്ടിംഗും) മുമ്പ് ഇല്ലാതിരുന്ന `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use-ഉം).
- **ഡിപെൻഡൻസികൾ** ([requirements.txt](../../requirements.txt)): പിൻ ചെയ്തത് `agent-framework`, `agent-framework-foundry`കൂടാതെ `agent-framework-openai` ആക്കി `~=1.10.0` പരസ്പരം പൊരുത്തപ്പെടുന്നതും സാധൂകരിച്ചതുമായ ഒരു സെറ്റിനായി (1.11.0-ൽ ഈ പാഠങ്ങൾ ഉപയോഗിക്കുന്ന ഇന്റർഫേസുകളിൽ പരീക്ഷണാത്മകമായ പിന്നോട്ടുപൊരുത്തമില്ലാത്ത മാറ്റങ്ങൾ ഉൾപ്പെടുന്നു).

### കുറിപ്പുകളും അറിയാവുന്ന പരിമിതികളും

- **ലൈവ് Microsoft Foundry ഉപയോഗിച്ച് സാധൂകരിച്ചു.** Python നോട്ട്ബുക്കുകൾ ഹെഡ്‌ലെസായി പ്രവർത്തിപ്പിച്ചത് `nbconvert` ഉപയോഗിച്ച് Microsoft Foundry പ്രോജക്റ്റിനെതിരെ `gpt-5-mini` (കൂടാതെ `gpt-5-nano` Lesson 16 റൂട്ടിംഗിനായി)ആയിരുന്നു. നിങ്ങളുടെ സ്വന്തം പ്രോജക്റ്റിൽ ഇതിന് തുല്യമായ ഒഴിവാക്കാത്ത മോഡലുകൾ വിന്യസിക്കുക; നോട്ട്ബുക്കുകൾ വിന്യാസനാമം വായിക്കുന്നത് `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **ചില പാഠങ്ങൾക്ക് ഇപ്പോഴും അധിക വിഭവങ്ങൾ ആവശ്യമാണ്.** Lesson 05-ന് Azure AI Search ആവശ്യമാണ്; Lesson 08-ലെ Bing grounding വർക്ക്ഫ്ലോയ്ക്ക് (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing കണക്ഷനും Microsoft Foundry Agent Service-ലെ ഹോസ്റ്റ് ചെയ്‌ത ടൂളുകളും ആവശ്യമാണ്; Lesson 13-ന് (Cognee) കൂടാതെ Lesson 17-ന് (Foundry Local) സ്വന്തമായ റൺടൈമുകൾ ആവശ്യമാണ്.

## [Released] — 2026-07-13

വിന്യാസ യാത്ര പൂർത്തിയാക്കുന്ന രണ്ട് പുതിയ പാഠങ്ങളാണ് ഈ റിലീസിൽ ചേർത്തിരിക്കുന്നത് — ഏജന്റുകളെ Microsoft Foundry-യിലേക്ക് വിപുലീകരിക്കുന്നതും ഒരൊറ്റ വർക്ക്‌സ്റ്റേഷനിലേക്ക് ചുരുക്കുന്നതും. ഇതോടൊപ്പം സ്മോക്ക്-ടെസ്റ്റ് പൈപ്പ്‌ലൈൻ, പുതുക്കിയ കോഴ്‌സ് നാവിഗേഷൻ, പഠിതാക്കൾക്കായുള്ള പുതിയ കഴിവുകൾ, പുതുക്കിയ ബ്രാൻഡിംഗും ഉൾപ്പെടുന്നു.

### പുതിയത്

- **Lesson 16 — Microsoft Foundry ഉപയോഗിച്ച് സ്കെയിൽ ചെയ്യാവുന്ന ഏജന്റുകൾ വിന്യസിക്കൽ.** പുതിയ പാഠം [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) പ്രവർത്തിപ്പിക്കാവുന്ന നോട്ട്ബുക്കും [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ഉൽപ്പാദനയോഗ്യമായ ഉപഭോക്തൃപിന്തുണാ ഏജന്റ് നിർമ്മിക്കുന്നു (ടൂളുകൾ, RAG, മെമ്മറി, മോഡൽ റൂട്ടിംഗ്, പ്രതികരണ കാഷിംഗ്, മനുഷ്യന്റെ അംഗീകാരം, മൂല്യനിർണയ ഗേറ്റ്, OpenTelemetry ട്രേസിംഗ് എന്നിവയോടെ)വികസന/വിന്യാസ/റൺടൈം Mermaid ഡയഗ്രാമുകൾ, അറിവ് പരിശോധിക്കുന്ന ചോദ്യങ്ങൾ, അസൈൻമെന്റ്, ചലഞ്ച് എന്നിവയോടെ.
- **Lesson 17 — Foundry Local, Qwen എന്നിവ ഉപയോഗിച്ച് ലോക്കൽ AI ഏജന്റുകൾ സൃഷ്ടിക്കൽ.** പുതിയ പാഠം [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) നോട്ട്ബുക്കും [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) പൂർണമായും ഉപകരണത്തിൽ തന്നെ പ്രവർത്തിക്കുന്ന എൻജിനീയറിങ് അസിസ്റ്റന്റ് നിർമ്മിക്കുന്നു (Foundry Local വഴിയുള്ള Qwen ഫംഗ്ഷൻ കോളിംഗ്, സാൻഡ്‌ബോക്‌സ് ചെയ്ത ഫയൽ ടൂളുകൾ, Chroma ഉപയോഗിച്ചുള്ള ലോക്കൽ RAG, ഐച്ഛിക ലോക്കൽ MCP എന്നിവയോടെ)ലോക്കലിൽ മാത്രം പ്രവർത്തിക്കുന്ന / local-RAG / ടൂൾ-കോളിംഗ് ഡയഗ്രാമുകൾ, അറിവ് പരിശോധിക്കുന്ന ചോദ്യങ്ങൾ, അസൈൻമെന്റ്, ചലഞ്ച് എന്നിവയോടെ.
- **സ്മോക്ക്-ടെസ്റ്റ് പൈപ്പ്‌ലൈൻ.** പുതിയത് [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) വർക്ക്ഫ്ലോ [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) കൂടാതെ ഓരോ പാഠത്തിനുമുള്ള കാറ്റലോഗുകളും [tests/](./tests/README.md) Lesson 01, 04, 05, 16 എന്നിവയിലെ വിന്യസിക്കാവുന്ന ഏജന്റുകൾക്കായി ചേർത്തു; ഓരോ കാറ്റലോഗിനെയും അതത് പാഠത്തോടും ഹോസ്റ്റ് ചെയ്‌ത ഏജന്റിന്റെ പേരോടും ബന്ധിപ്പിക്കുന്ന ഇൻഡക്സ് README-യും ഉൾപ്പെടുത്തി. Lesson 16-ൽ "വിന്യസിച്ച ഏജന്റിനെ സ്മോക്ക് ടെസ്റ്റുകൾ ഉപയോഗിച്ച് സാധൂകരിക്കൽ" എന്ന വിഭാഗം ചേർത്തു; Lesson 01/04/05-ലും ഐച്ഛിക സ്മോക്ക്-ടെസ്റ്റ് സൂചന ചേർത്തു.
- **പഠിതാക്കൾക്കായുള്ള കഴിവുകൾ.** ഇതിൽ പുതിയ Agent Skills ചേർത്തു `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (Lesson 16, 17 മാർഗനിർദേശങ്ങൾ പാക്കേജ് ചെയ്യുന്നതിനായി)കൂടാതെ [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (ലൈവ് Microsoft Foundry-ക്കെതിരെ നോട്ട്ബുക്ക് മാതൃകകൾ സാധൂകരിക്കുന്നതിനായി / Azure OpenAI സജ്ജീകരണം).
- **നോട്ട്ബുക്ക് സാധൂകരണ റണ്ണർ.** പുതിയത് [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) എല്ലാ Python നോട്ട്ബുക്കുകളും ഹെഡ്‌ലെസായി പ്രവർത്തിപ്പിക്കുന്നത് `nbconvert` ഉപയോഗിച്ച്, PASS/FAIL മാട്രിക്സ് പ്രിന്റ് ചെയ്യുന്നു (കൂടാതെ `results.json`). ഇത് റിപ്പോസിറ്ററി റൂട്ടും Python-ഉം സ്വയം കണ്ടെത്തുകയും, കോഴ്‌സിന്റെ ഭാഗമല്ലാത്ത നോട്ട്ബുക്കുകൾ ഒഴിവാക്കുകയും ചെയ്യുന്നു (`.venv`, `site-packages`, `translations`, skill ടെംപ്ലേറ്റ് ആസ്തികൾ) കൂടാതെ `.NET` ഡിഫോൾട്ടായി നോട്ട്ബുക്കുകൾ ഒഴിവാക്കുകയും, പിന്തുണയ്ക്കുകയും ചെയ്യുന്നു `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`കൂടാതെ `-Python`.
- **കോഴ്‌സ് നാവിഗേഷൻ.** മുമ്പത്തെ/Lesson 11–15-ലേക്കുള്ള അടുത്ത പാഠ ലിങ്കുകൾ ചേർത്തു (മുമ്പ് ഇല്ലാതിരുന്നവ) അതിനാൽ 00 → 18 വരെയുള്ള മുഴുവൻ കോഴ്‌സും രണ്ട് ദിശകളിലേക്കും ബന്ധിപ്പിച്ചിരിക്കുന്നു.
- **പുതിയ ലഘുചിത്രങ്ങൾ.** Lesson 16, 17 എന്നിവയ്ക്കുള്ള പാഠ ലഘുചിത്രങ്ങളും പുതുക്കിയ റിപ്പോസിറ്ററി സോഷ്യൽ ചിത്രവും [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ഇപ്പോൾ പുതിയ രണ്ട് പാഠങ്ങളും പരസ്യപ്പെടുത്തുന്നു; കൂടാതെ `aka.ms/ai-agents-beginners` URL).
- **ഡിപെൻഡൻസികൾ** ([requirements.txt](../../requirements.txt)): ചേർത്തത് `foundry-local-sdk` കൂടാതെ `chromadb` Lesson 17-നായി.

### മാറ്റങ്ങൾ

- **പ്രധാന [README.md](./README.md)** പാഠപ്പട്ടിക: Lesson 16, 17 എന്നിവ ഇപ്പോൾ അവയുടെ ഉള്ളടക്കത്തിലേക്കാണ് ലിങ്ക് ചെയ്യുന്നത് (മുമ്പ് "ഉടൻ വരുന്നു" എന്നായിരുന്നു); റിപ്പോസിറ്ററി ചിത്രം പുതുക്കി `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: പാഠം തിരിച്ചുള്ള ഗൈഡിലും പഠന പാതകളിലും Lesson 16, 17 ചേർത്തു; കൂടാതെ "വിന്യസിച്ച ഏജന്റുകളെ സ്മോക്ക് ടെസ്റ്റുകൾ ഉപയോഗിച്ച് സാധൂകരിക്കൽ" എന്ന വിഭാഗവും ചേർത്തു.
- **[AGENTS.md](./AGENTS.md)**: പാഠങ്ങളുടെ എണ്ണം പുതുക്കി/വിവരണം (00–18), സ്മോക്ക്-ടെസ്റ്റിംഗ് സാധൂകരണ വിഭാഗം ചേർത്തു; Lesson 16/17 മാതൃകാ നാമകരണ ഉദാഹരണങ്ങളും ചേർത്തു.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "മുമ്പത്തെ പാഠം" ഇപ്പോൾ Lesson 17-ലേക്കാണ് വിരൽചൂണ്ടുന്നത് (മുമ്പ് Lesson 15 ആയിരുന്നു); ഇതോടെ കണ്ണി പൂർണമാകുന്നു.
- **ഒഴിവാക്കിയിട്ടില്ലാത്ത മോഡലുകളിലെ സ്റ്റാൻഡേർഡ് മോഡൽ റഫറൻസുകൾ.** എല്ലാ `gpt-4o` / `gpt-4o-mini` കോഴ്‌സിലുടനീളമുള്ള റഫറൻസുകളും മാറ്റി (ഡോക്യുമെന്റുകൾ, `.env.example`, Python/.NET നോട്ട്ബുക്കുകളും സാമ്പിളുകളും) ഉപയോഗിച്ച് `gpt-4.1-mini` — `gpt-4o` (എല്ലാ പതിപ്പുകളും) 2026-ൽ വിരമിക്കുകയാണ്. പാഠം 16-ലെ മോഡൽ-റൂട്ടിംഗ് ഉദാഹരണം ചെറിയ/വലിയ താരതമ്യത്തിനായി ഉപയോഗിക്കുന്നു `gpt-4.1-mini` (ചെറിയ) യും `gpt-4.1` (വലിയ)യും. Python നോട്ട്ബുക്കുകൾ ഇപ്പോൾ മോഡൽ നാമം കോഡിൽ സ്ഥിരമായി ചേർക്കുന്നതിനുപകരം പരിസ്ഥിതി വേരിയബിളുകളിൽ നിന്ന് മോഡൽ തിരഞ്ഞെടുക്കുന്നു (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ।

### കുറിപ്പുകളും അറിയപ്പെടുന്ന പരിമിതികളും

- **ഓതറൈസേഷൻ സ്മോക്ക് ടെസ്റ്റ്.** Azure OIDC രഹസ്യങ്ങൾ ക്രമീകരിക്കുക (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) കൂടാതെ വർക്ക്‌ലോഡ് ഐഡന്റിറ്റിക്ക് നൽകുക **Foundry Agent Consumer** ഓരോ ലക്ഷ്യ ഏജന്റിലും, അല്ലെങ്കിൽ ഒന്നിലധികം ഏജന്റുകളെ പരീക്ഷിക്കുമ്പോൾ പ്രോജക്റ്റ് തലത്തിൽ. വർക്ക്ഫ്ലോ ഐഡന്റിറ്റിക്ക് ഡെവലപ്പറുടെ **Foundry User** റോൾ ആവശ്യമില്ല. കാണുക [ടെസ്റ്റുകളുടെ/README.md](./tests/README.md).
- **പാഠം 17 ലോക്കൽ മാത്രം.** ഇതിന് Foundry Responses എൻഡ്‌പോയിന്റ് ഇല്ലാത്തതിനാൽ സ്മോക്ക്-ടെസ്റ്റ് ആക്ഷൻ ബാധകമല്ല; നിങ്ങളുടെ വർക്ക്‌സ്റ്റേഷനിൽ നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിച്ച് ഇത് സാധൂകരിക്കുക.

## [Released] — 2026-07-06

ഈ പതിപ്പ് കോഴ്‌സിനെ **Azure OpenAI Responses API**, എന്നതിലേക്ക് മാറ്റുകയും ഉൽപ്പന്ന നാമകരണം **Microsoft Foundry** ആയും **Microsoft Agent Framework (MAF)**, ആയും സ്റ്റാൻഡേർഡ് ചെയ്യുകയും GitHub Models വിരമിപ്പിക്കുകയും SDK പതിപ്പുകൾ പുതുക്കുകയും ലോക്കൽ മോഡലുകളെയും Foundry-യിൽ മറ്റ് ഫ്രെയിംവർക്കുകൾ ഹോസ്റ്റ് ചെയ്യുന്നതിനെയും കുറിച്ചുള്ള പുതിയ ഉള്ളടക്കം ചേർക്കുകയും ചെയ്യുന്നു.

### ചേർത്തത്

- **മൈഗ്രേഷൻ സ്കിൽ** — ഇൻസ്റ്റാൾ ചെയ്തു [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (ഇതിൽ നിന്ന് [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) എന്നതിന് കീഴിൽ `.agents/skills/`, അതിന്റെ റഫറൻസുകളും സ്കാനർ സ്ക്രിപ്റ്റും ഉൾപ്പെടെ.
- **Foundry Local (ഉപകരണത്തിൽ മോഡലുകൾ പ്രവർത്തിപ്പിക്കുക)** — “Alternative Provider: Foundry Local” എന്ന പുതിയ വിഭാഗം [00-course-setup/README.md](./00-course-setup/README.md) ഇൻസ്റ്റാളേഷൻ ഉൾക്കൊള്ളുന്നു (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`എന്നിവയും ക്രമീകരിക്കുന്നതും `FoundryLocalManager` Microsoft Agent Framework-ലേക്ക് ഇതിലൂടെ `OpenAIChatClient`.
- **LangChain ഹോസ്റ്റുചെയ്യൽ / Microsoft Foundry-യിലെ LangGraph ഏജന്റുകൾ** — പുതിയ വിഭാഗം [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) കൂടാതെ പ്രവർത്തിപ്പിക്കാവുന്ന ഒരു സാമ്പിൾ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ഉപയോഗിച്ച് `langchain-azure-ai[hosting]` യും `ResponsesHostServer` (ഉം `/responses` പ്രോട്ടോക്കോളും)അടിസ്ഥാനമാക്കി [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — “Real-World Example: Microsoft Project Opal” എന്ന പുതിയ വിഭാഗം [15-browser-use/README.md](./15-browser-use/README.md) Opal-നെ എന്റർപ്രൈസ് കമ്പ്യൂട്ടർ-ഉപയോഗ ഏജന്റായി അവതരിപ്പിക്കുകയും കോഴ്‌സിലെ ആശയങ്ങളുമായി ബന്ധിപ്പിക്കുകയും ചെയ്യുന്നു (മനുഷ്യന്റെ ഇടപെടൽ, വിശ്വാസം/സുരക്ഷ, പ്ലാനിങ്, Skills).
- **പാഠം 02-ലെ രണ്ടാമത്തെ Python സാമ്പിൾ** — ചേർത്തു [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“മാറ്റിയത്” കാണുക — പഴയ Semantic Kernel നോട്ട്ബുക്കിൽ നിന്ന് മൈഗ്രേറ്റ് ചെയ്തത്) പാഠത്തിന്റെ README-യിൽ അതിലേക്കുള്ള ലിങ്കും ചേർത്തു.
- **മോഡലുകളും പ്രൊവൈഡറുകളും** വിഭാഗം ചേർത്തു [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### മാറ്റിയത്

- **Chat Completions → Responses API (Python).** മോഡലിനെ നേരിട്ട് വിളിച്ചിരുന്ന സാമ്പിളുകൾ Chat Completions-ൽ നിന്ന് Responses API-യിലേക്ക് മൈഗ്രേറ്റ് ചെയ്തു (`client.responses.create(input=..., store=False)`, `resp.output_text`), ഉപയോഗിച്ച് `OpenAI` സ്ഥിരതയുള്ള Azure OpenAI എൻഡ്‌പോയിന്റിനെതിരായ ക്ലയന്റ് `/openai/v1/` എൻഡ്‌പോയിന്റ് (ഇല്ല `api_version`). ബാധിച്ച സാമ്പിളുകളിൽ ഇവ ഉൾപ്പെടുന്നു:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — സമ്പൂർണ്ണ function-calling മാർഗ്ഗനിർദ്ദേശം (ടൂൾ സ്കീമയെ Responses ഫോർമാറ്റിലേക്ക് പരത്തുകയും ടൂൾ ഫലങ്ങൾ ഇങ്ങനെ തിരികെ നൽകുകയും ചെയ്തു `function_call_output`, `max_output_tokens`, മുതലായവ.).
- **GitHub Models → Azure OpenAI.** GitHub Models ഒഴിവാക്കപ്പെടുകയാണ് (വിരമിക്കുന്നത് **2026 ജൂലൈയിൽ**) കൂടാതെ Responses API പിന്തുണയ്ക്കുന്നില്ല. GitHub Models ഉപയോഗിച്ചിരുന്ന എല്ലാ കോഡ് പാതകളും Azure OpenAI-ലേക്ക് മാറ്റി / Python, .NET സാമ്പിളുകളിലുടനീളം Microsoft Foundry:
  - Python: പാഠം 08-ലെ വർക്ക്ഫ്ലോ നോട്ട്ബുക്കുകൾ (`01`–`03`), പാഠം 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + അനുബന്ധ `.md` ഡോക്യുമെന്റുകൾ, പാഠം 08-ലെ dotNET വർക്ക്ഫ്ലോ നോട്ട്ബുക്കുകൾ/`.md` (`01`–`03`) ഇപ്പോൾ ഉപയോഗിക്കുന്നു `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ഉപയോഗിച്ച് `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** മുമ്പുണ്ടായിരുന്ന `02-semantic-kernel.ipynb` Azure OpenAI-യിലെ Microsoft Agent Framework ഉപയോഗിക്കുന്ന രീതിയിൽ വീണ്ടും എഴുതുകയും (Responses API) എന്ന് പുനർനാമകരണം ചെയ്യുകയും ചെയ്തു `02-python-agent-framework-azure-openai.ipynb`.
- **സ്റ്റാൻഡേർഡ് ആക്കിയത് `FoundryChatClient` + `as_agent`.** റഫറൻസ് ചെയ്തിരുന്ന README, നോട്ട്ബുക്ക് കോഡ് `AzureAIProjectAgentProvider` പാഠം 01-ലും ഫ്രെയിംവർക്കിന്റെ സ്വന്തം സാമ്പിളുകളിലും ഉപയോഗിച്ചിട്ടുള്ള കാനോനിക്കൽ മാതൃകയിലേക്ക് സ്റ്റാൻഡേർഡ് ചെയ്തു: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ഉപയോഗിച്ച് `provider.as_agent(...)`. പാഠം 02–14-ലെ README-കളിലും നോട്ട്ബുക്കുകളിലും പുതുക്കി (ഉദാ., പാഠം 13-ലെ മെമ്മറി, പാഠം 14-ലെ എല്ലാ നോട്ട്ബുക്കുകളും, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ഉൽപ്പന്ന നാമകരണം.** ഇംഗ്ലീഷ് ഉള്ളടക്കത്തിലുടനീളം പുനർനാമകരണം ചെയ്തു:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (മാറ്റമില്ലാത്തവ: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference”, പരിസ്ഥിതി വേരിയബിൾ നാമങ്ങൾ.)
- **ഡിപൻഡൻസികൾ** ([requirements.txt](../../requirements.txt)):
  - പിൻ ചെയ്തു `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - പിൻ ചെയ്തു `openai>=1.108.1` (Responses API-യ്ക്കുള്ള ഏറ്റവും കുറഞ്ഞ പതിപ്പ്).
  - നീക്കം ചെയ്തു `azure-ai-inference` (മൈഗ്രേറ്റ് ചെയ്ത GitHub Models സാമ്പിളുകളിൽ മാത്രമാണ് ഇത് ഉപയോഗിച്ചിരുന്നത്).
- **പരിസ്ഥിതി ക്രമീകരണം** ([.env.example](../../.env.example)): GitHub Models വേരിയബിളുകൾ നീക്കം ചെയ്തു (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`), ചേർത്തു `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, കൂടാതെ ഓപ്ഷണൽ `AZURE_OPENAI_API_KEY`; Microsoft Foundry-യിലേക്കുള്ള നാമകരണം പുതുക്കി.
- **ഡോക്യുമെന്റേഷൻ** — പുതുക്കി [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), കൂടാതെ [STUDY_GUIDE.md](./STUDY_GUIDE.md) മുകളിൽ പറഞ്ഞവയ്ക്കായി (സജ്ജീകരണ പരിസ്ഥിതി വേരിയബിളുകൾ, പരിശോധനാ സ്നിപ്പെറ്റ്, പ്രൊവൈഡർ മാർഗ്ഗനിർദ്ദേശം, നാമകരണം).

### നീക്കം ചെയ്തത്

- സജ്ജീകരണ ഡോക്യുമെന്റുകളിൽ നിന്നുള്ള GitHub Models ഓൺബോർഡിങ് ഘട്ടങ്ങളും പരിസ്ഥിതി വേരിയബിളുകളും (Azure OpenAI ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിച്ചു / Microsoft Foundry).

### സുരക്ഷ / സ്വകാര്യത (പൊതുവായി പങ്കിടുന്നതുമായി ബന്ധപ്പെട്ട ശുചീകരണം)

- യഥാർത്ഥ **Azure സബ്സ്ക്രിപ്ഷൻ ഐഡി**, റിസോഴ്‌സ് ഗ്രൂപ്പ് / റിസോഴ്‌സ് നാമങ്ങളും Bing കണക്ഷൻ ഐഡിയും ചോർന്ന ജുപിറ്റർ നോട്ട്ബുക്ക് എക്സിക്യൂഷൻ ഔട്ട്പുട്ടുകൾ മായ്ച്ചു; കൂടാതെ ഡെവലപ്പറുടെ **ലോക്കൽ ഫയൽ പാതകളും ഉപയോക്തൃനാമങ്ങളും**, ഇവയിൽ നിന്ന്:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ട്രാക്ക് ചെയ്യുന്ന ഇംഗ്ലീഷ് ഉള്ളടക്കത്തിൽ API കീകളോ ടോക്കണുകളോ സബ്സ്ക്രിപ്ഷൻ ഐഡികളോ വ്യക്തിഗത പാതകളോ അവശേഷിക്കുന്നില്ലെന്ന് പരിശോധിച്ചു (അവശേഷിക്കുന്ന `GITHUB_TOKEN` റഫറൻസുകൾ വർക്ക്ഫ്ലോകളിലെ GitHub Actions ടോക്കണും പാഠം 11-ലെ സജ്ജീകരണത്തിലുള്ള GitHub MCP server PAT-ഉം മാത്രമാണ് — ഇവ രണ്ടും സാധുവായതും GitHub Models-ുമായി ബന്ധമില്ലാത്തതുമാണ്).

### കുറിപ്പുകളും അറിയപ്പെടുന്ന പരിമിതികളും

- **പ്രവർത്തിപ്പിച്ചിട്ടില്ല/കംപൈൽ ചെയ്തിട്ടില്ല.** ഇവ API-യുടെ/നാമകരണ കൃത്യതയ്ക്കായി പുതുക്കിയ വിദ്യാഭ്യാസ സാമ്പിളുകളാണ്; സജീവമായ Azure റിസോഴ്‌സുകളിൽ ഇവ പ്രവർത്തിപ്പിച്ചിട്ടില്ല, ഈ പരിസ്ഥിതിയിൽ .NET സാമ്പിളുകളും കംപൈൽ ചെയ്തിട്ടില്ല. നിങ്ങളുടെ സ്വന്തം Microsoft Foundry-യിലെ / Azure OpenAI ഡിപ്ലോയ്‌മെന്റിനെതിരെ സാധൂകരിക്കുക.
- **മോഡൽ ഡിപ്ലോയ്‌മെന്റ് Responses API-യെ പിന്തുണയ്ക്കണം.** ഇതുപോലുള്ള ഒരു ഡിപ്ലോയ്‌മെന്റ് ഉപയോഗിക്കുക `gpt-4.1-mini`, `gpt-4.1`, അല്ലെങ്കിൽ `gpt-5.x` മോഡൽ. പഴയ മോഡലുകൾ Responses-ന്റെ അടിസ്ഥാന പ്രവർത്തനങ്ങളെ പിന്തുണയ്ക്കുമെങ്കിലും എല്ലാ സവിശേഷതകളും പിന്തുണയ്ക്കണമെന്നില്ല.
- **ഏജന്റ് ഫ്രെയിംവർക്ക് പതിപ്പ്.** സാമ്പിളുകൾ ഏറ്റവും പുതിയ MAF-നെ ലക്ഷ്യമിടുന്നു (`>=1.10.0`). കാനോനിക്കൽ ഏജന്റ് സൃഷ്ടിക്കൽ കോൾ `client.as_agent(...)`ആണ്; ഫ്രെയിംവർക്കിന്റെ പ്രസിദ്ധീകരിച്ച ഡോക്യുമെന്റേഷനും ഇൻസ്റ്റാൾ ചെയ്ത ബിൽഡും ഉപയോഗിച്ച് API-കൾ സാധൂകരിച്ചു. മറ്റൊരു പതിപ്പ് പിൻ ചെയ്യുന്നുവെങ്കിൽ, മെത്തേഡ് ലഭ്യമാണെന്ന് ഉറപ്പാക്കുക (`as_agent` എന്നതിനെതിരെ `create_agent`).
- **പാഠം 08-ലെ വർക്ക്ഫ്ലോ നോട്ട്ബുക്ക് 04** ഉദ്ദേശപൂർവം നിലനിർത്തുന്നു `AzureAIAgentClient` (ഇതിൽ നിന്ന് `agent-framework-azure-ai`) കാരണം ഇത് Microsoft Foundry Agent Service-ൽ ഹോസ്റ്റ് ചെയ്ത ടൂളുകൾ ഉപയോഗിക്കുന്നു (Bing grounding, code interpreter); ഇത് ഇതിനകം Responses അടിസ്ഥാനമാക്കിയുള്ളതാണ്.
- **..NET-ന്റെ ഡിഫോൾട്ട് ഡിപ്ലോയ്‌മെന്റ്.** പാഠം 08-ലെ രണ്ട് dotNET വർക്ക്ഫ്ലോ സാമ്പിളുകൾ മുമ്പ് ഒരു നിർദ്ദിഷ്ട മോഡൽ കോഡിൽ സ്ഥിരമായി ചേർത്തിരുന്നു; ഇപ്പോൾ അവ ഡിഫോൾട്ടായി ഉപയോഗിക്കുന്നത് `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). ഒരു സാമ്പിൾ മൾട്ടിമോഡൽ/വിഷൻ ഇൻപുട്ടിനെ ആശ്രയിക്കുന്നുവെങ്കിൽ, സജ്ജമാക്കുക `AZURE_OPENAI_DEPLOYMENT` അനുയോജ്യമായ ഒരു മോഡലിലേക്ക്.
- **Foundry Local** OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന **Chat Completions** എൻഡ്‌പോയിന്റ് നൽകുന്നു; ലോക്കൽ വികസനത്തിനായി ഉദ്ദേശിച്ചതാണ്. സമ്പൂർണ്ണ Responses API സവിശേഷതകൾക്കായി ഉപയോഗിക്കുക / Microsoft Foundry-യിലെ Azure OpenAI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->