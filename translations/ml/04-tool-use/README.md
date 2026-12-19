[![നല്ല AI ഏജന്റുകളെ എങ്ങനെ രൂപകൽപ്പന ചെയ്യാം](../../../translated_images/ml/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്ക് ചെയ്യുക)_

# ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക

AI ഏജന്റുകൾക്ക് വിപുലമായ കഴിവുകൾ നൽകുന്നതിനാൽ ടൂളുകൾ പ്രയോജനകരമാണ്. ഏജന്റിന് ചെയ്യാനാകുന്ന പ്രവർത്തനങ്ങൾ പരിമിതമായിരിക്കുന്നതിന് പകരം, ഒരു ടൂൾ ചേർക്കുമ്പോൾ അതിന് ഇപ്പോൾ വൈവിധ്യമാർന്ന പ്രവർത്തനങ്ങൾ ചെയ്യാൻ കഴിയും. ഈ അധ്യായത്തിൽ, ലക്ഷ്യങ്ങൾ നേടാൻ AI ഏജന്റുകൾക്ക് നിർദ്ദിഷ്ട ടൂളുകൾ എങ്ങനെ ഉപയോഗിക്കാമെന്ന് വിവരിക്കുന്ന ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃകയെക്കുറിച്ച് നാം പരിശോധിക്കും.

## ആമുഖം

ഈ പാഠത്തിൽ, താഴെപ്പറയുന്ന ചോദ്യങ്ങൾക്ക് ഉത്തരം കണ്ടെത്തുകയാണ്:

- ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക എന്താണ്?
- ഇത് ഏതെല്ലാം ഉപയോഗസാഹചര്യങ്ങളിൽ പ്രയോഗിക്കാം?
- ഏതൊക്കെയാണ് ഘടകങ്ങൾ/രൂപകൽപ്പനാ മാതൃക നടപ്പിലാക്കാൻ ആവശ്യമായ അടിസ്ഥാന ഘടകങ്ങൾ?
- വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രത്യേക കാര്യങ്ങൾ എന്തൊക്കെയാണ്?

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃകയും അതിന്റെ ലക്ഷ്യവും നിർവചിക്കുക.
- ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക പ്രയോഗിക്കാവുന്ന ഉപയോഗസാഹചര്യങ്ങൾ തിരിച്ചറിയുക.
- രൂപകൽപ്പനാ മാതൃക നടപ്പിലാക്കാൻ ആവശ്യമായ പ്രധാന ഘടകങ്ങൾ മനസ്സിലാക്കുക.
- ഈ രൂപകൽപ്പനാ മാതൃക ഉപയോഗിക്കുന്ന AI ഏജന്റുകളുടെ വിശ്വാസ്യത ഉറപ്പാക്കാനുള്ള കാര്യങ്ങൾ തിരിച്ചറിയുക.

## ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക എന്താണ്?

ഇത് **ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക** നിർദ്ദിഷ്ട ലക്ഷ്യങ്ങൾ നേടാൻ ബാഹ്യ ടൂളുകളുമായി ഇടപഴകാനുള്ള കഴിവ് LLM-കൾക്ക് നൽകുന്നതിലാണ് ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നത്. പ്രവർത്തനങ്ങൾ നിർവഹിക്കാൻ ഏജന്റിന് പ്രവർത്തിപ്പിക്കാനാകുന്ന കോഡാണ് ടൂളുകൾ. കാൽക്കുലേറ്റർ പോലുള്ള ലളിതമായ ഫംഗ്ഷനോ ഓഹരി വില തിരയൽ, കാലാവസ്ഥാ പ്രവചനം പോലുള്ള മൂന്നാം കക്ഷി സേവനത്തിലേക്കുള്ള API കോൾ ആയോ ഒരു ടൂൾ പ്രവർത്തിക്കാം. AI ഏജന്റുകളുടെ സാഹചര്യത്തിൽ, ഏജന്റുകൾക്ക് ലഭിക്കുന്ന **മോഡൽ സൃഷ്ടിച്ച ഫംഗ്ഷൻ കോളുകൾക്ക്**.

## ഇത് ഏതെല്ലാം ഉപയോഗസാഹചര്യങ്ങളിൽ പ്രയോഗിക്കാം?

സങ്കീർണ്ണമായ ജോലികൾ പൂർത്തിയാക്കാനും വിവരങ്ങൾ വീണ്ടെടുക്കാനും തീരുമാനങ്ങളെടുക്കാനും AI ഏജന്റുകൾക്ക് ടൂളുകൾ പ്രയോജനപ്പെടുത്താം. ഡാറ്റാബേസുകൾ, വെബ് സേവനങ്ങൾ, കോഡ് ഇന്റർപ്രറ്ററുകൾ എന്നിവ പോലുള്ള ബാഹ്യ സിസ്റ്റങ്ങളുമായി ചലനാത്മകമായി ഇടപഴകേണ്ട സാഹചര്യങ്ങളിൽ ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക സാധാരണയായി ഉപയോഗിക്കുന്നു. ഇനിപ്പറയുന്നവ ഉൾപ്പെടെ നിരവധി ഉപയോഗസാഹചര്യങ്ങളിൽ ഈ കഴിവ് പ്രയോജനകരമാണ്:

- **ചലനാത്മക വിവരശേഖരണം:** ഏറ്റവും പുതിയ ഡാറ്റ ലഭിക്കാൻ ഏജന്റുകൾക്ക് ബാഹ്യ API-കളിലോ ഡാറ്റാബേസുകളിലോ തിരയാനാകും (ഉദാ., ഡാറ്റാ വിശകലനത്തിനായി SQLite ഡാറ്റാബേസിൽ തിരയുക, ഓഹരി വിലകളോ കാലാവസ്ഥാ വിവരങ്ങളോ നേടുക).
- **കോഡ് നിർവഹണവും വ്യാഖ്യാനവും:** ഗണിതപ്രശ്നങ്ങൾ പരിഹരിക്കാനും റിപ്പോർട്ടുകൾ സൃഷ്ടിക്കാനും സിമുലേഷനുകൾ നടത്താനും ഏജന്റുകൾക്ക് കോഡോ സ്ക്രിപ്റ്റുകളോ പ്രവർത്തിപ്പിക്കാനാകും.
- **വർക്ക്ഫ്ലോ ഓട്ടോമേഷൻ:** ടാസ്‌ക് ഷെഡ്യൂളറുകൾ, ഇമെയിൽ സേവനങ്ങൾ, ഡാറ്റ പൈപ്പ്‌ലൈനുകൾ തുടങ്ങിയ ടൂളുകൾ സംയോജിപ്പിച്ച് ആവർത്തിക്കുന്നതോ ഒന്നിലധികം ഘട്ടങ്ങളുള്ളതോ ആയ വർക്ക്ഫ്ലോകൾ ഓട്ടോമേറ്റ് ചെയ്യുക.
- **ഉപഭോക്തൃ പിന്തുണ:** ഉപയോക്തൃ ചോദ്യങ്ങൾക്ക് പരിഹാരം കാണാൻ ഏജന്റുകൾക്ക് CRM സിസ്റ്റങ്ങൾ, ടിക്കറ്റിംഗ് പ്ലാറ്റ്‌ഫോമുകൾ, നോളജ് ബേസുകൾ എന്നിവയുമായി ഇടപഴകാനാകും.
- **ഉള്ളടക്ക സൃഷ്ടിയും എഡിറ്റിംഗും:** ഉള്ളടക്കം സൃഷ്ടിക്കുന്ന ജോലികൾക്ക് സഹായമായി വ്യാകരണ പരിശോധനാ ഉപകരണങ്ങൾ, ടെക്സ്റ്റ് സംഗ്രഹകർ, ഉള്ളടക്ക സുരക്ഷാ വിലയിരുത്തൽ ഉപകരണങ്ങൾ എന്നിവ പോലുള്ള ടൂളുകൾ ഏജന്റുകൾക്ക് പ്രയോജനപ്പെടുത്താം.

## ഘടകങ്ങൾ ഏതൊക്കെയാണ്/ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക നടപ്പിലാക്കാൻ ആവശ്യമായ അടിസ്ഥാന ഘടകങ്ങൾ?

AI ഏജന്റിന് വൈവിധ്യമാർന്ന ജോലികൾ ചെയ്യാൻ ഈ അടിസ്ഥാന ഘടകങ്ങൾ സഹായിക്കുന്നു. ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക നടപ്പിലാക്കാൻ ആവശ്യമായ പ്രധാന ഘടകങ്ങൾ നോക്കാം:

- **ഫംഗ്ഷൻ/ടൂൾ സ്കീമകൾ**: ലഭ്യമായ ടൂളുകളുടെ വിശദമായ നിർവചനങ്ങൾ; ഇതിൽ ഫംഗ്ഷൻ പേര്, ഉദ്ദേശ്യം, ആവശ്യമായ പാരാമീറ്ററുകൾ, പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടുകൾ എന്നിവ ഉൾപ്പെടുന്നു. ഏതെല്ലാം ടൂളുകൾ ലഭ്യമാണെന്നും സാധുവായ അഭ്യർത്ഥനകൾ എങ്ങനെ നിർമ്മിക്കണമെന്നും മനസ്സിലാക്കാൻ ഈ സ്കീമകൾ LLM-നെ സഹായിക്കുന്നു.

- **ഫംഗ്ഷൻ നിർവഹണ ലോജിക്**: ഉപയോക്താവിന്റെ ഉദ്ദേശ്യവും സംഭാഷണ സന്ദർഭവും അടിസ്ഥാനമാക്കി ടൂളുകൾ എങ്ങനെ, എപ്പോൾ വിളിക്കണമെന്ന് ഇത് നിയന്ത്രിക്കുന്നു. ടൂൾ ഉപയോഗം ചലനാത്മകമായി നിർണയിക്കുന്ന പ്ലാനർ മൊഡ്യൂളുകൾ, റൂട്ടിംഗ് സംവിധാനങ്ങൾ, വ്യവസ്ഥാപരമായ ഫ്ലോകൾ എന്നിവ ഇതിൽ ഉൾപ്പെടാം.

- **സന്ദേശ കൈകാര്യം ചെയ്യൽ സംവിധാനം**: ഉപയോക്തൃ ഇൻപുട്ടുകൾ, LLM പ്രതികരണങ്ങൾ, ടൂൾ കോളുകൾ, ടൂൾ ഔട്ട്പുട്ടുകൾ എന്നിവ തമ്മിലുള്ള സംഭാഷണ പ്രവാഹം കൈകാര്യം ചെയ്യുന്ന ഘടകങ്ങൾ.

- **ടൂൾ സംയോജന ചട്ടക്കൂട്**: ലളിതമായ ഫംഗ്ഷനുകളായാലും സങ്കീർണ്ണമായ ബാഹ്യ സേവനങ്ങളായാലും, ഏജന്റിനെ വിവിധ ടൂളുകളുമായി ബന്ധിപ്പിക്കുന്ന അടിസ്ഥാനസൗകര്യം.

- **പിശക് കൈകാര്യം ചെയ്യലും സാധൂകരണവും**: ടൂൾ നിർവഹണത്തിലെ പരാജയങ്ങൾ കൈകാര്യം ചെയ്യാനും പാരാമീറ്ററുകൾ സാധൂകരിക്കാനും അപ്രതീക്ഷിത പ്രതികരണങ്ങൾ കൈകാര്യം ചെയ്യാനുമുള്ള സംവിധാനങ്ങൾ.

- **സ്റ്റേറ്റ് മാനേജ്മെന്റ്**: നിരവധി ഘട്ടങ്ങളിലായുള്ള ഇടപെടലുകളിൽ സ്ഥിരത ഉറപ്പാക്കാൻ സംഭാഷണ സന്ദർഭം, മുൻ ടൂൾ ഇടപെടലുകൾ, സ്ഥിരമായി നിലനിൽക്കുന്ന ഡാറ്റ എന്നിവ പിന്തുടരുന്നു.

അടുത്തതായി, ഫംഗ്ഷൻ/ടൂൾ കോളിംഗ് കൂടുതൽ വിശദമായി നോക്കാം.
 
### ഫംഗ്ഷൻ/ടൂൾ കോളിംഗ്

വലിയ ഭാഷാ മോഡലുകളെ പ്രാപ്തമാക്കാനുള്ള പ്രാഥമിക മാർഗമാണ് ഫംഗ്ഷൻ കോളിംഗ് (LLM-കൾ) ടൂളുകളുമായി ഇടപഴകാൻ. 'ഫംഗ്ഷൻ', 'ടൂൾ' എന്നീ പദങ്ങൾ പരസ്പരം മാറിമാറി ഉപയോഗിക്കുന്നത് നിങ്ങൾ പലപ്പോഴും കാണും; കാരണം 'ഫംഗ്ഷനുകൾ' (വീണ്ടും ഉപയോഗിക്കാവുന്ന കോഡ് ബ്ലോക്കുകളാണ്) ജോലികൾ നിർവഹിക്കാൻ ഏജന്റുകൾ ഉപയോഗിക്കുന്ന 'ടൂളുകൾ'. ഒരു ഫംഗ്ഷന്റെ കോഡ് വിളിച്ചുപ്രവർത്തിപ്പിക്കാൻ, ഉപയോക്താവിന്റെ അഭ്യർത്ഥന ഫംഗ്ഷന്റെ വിവരണവുമായി LLM താരതമ്യം ചെയ്യണം. ഇതിനായി, ലഭ്യമായ എല്ലാ ഫംഗ്ഷനുകളുടെയും വിവരണങ്ങൾ ഉൾക്കൊള്ളുന്ന ഒരു സ്കീമ LLM-ന് അയയ്ക്കുന്നു. തുടർന്ന് LLM ജോലിക്ക് ഏറ്റവും അനുയോജ്യമായ ഫംഗ്ഷൻ തിരഞ്ഞെടുത്ത് അതിന്റെ പേരും ആർഗ്യുമെന്റുകളും നൽകുന്നു. തിരഞ്ഞെടുത്ത ഫംഗ്ഷൻ വിളിച്ചുപ്രവർത്തിപ്പിക്കുന്നു; അതിന്റെ പ്രതികരണം LLM-ലേക്ക് തിരികെ അയയ്ക്കുന്നു, തുടർന്ന് അത് വിവരങ്ങൾ ഉപയോഗിച്ച് ഉപയോക്താവിന്റെ അഭ്യർത്ഥനയ്ക്ക് മറുപടി നൽകുന്നു.

ഏജന്റുകൾക്കായി ഫംഗ്ഷൻ കോളിംഗ് നടപ്പിലാക്കാൻ ഡെവലപ്പർമാർക്ക് വേണ്ടത്:

1. ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്ന ഒരു LLM മോഡൽ
2. ഫംഗ്ഷൻ വിവരണങ്ങൾ ഉൾക്കൊള്ളുന്ന ഒരു സ്കീമ
3. വിവരിച്ചിരിക്കുന്ന ഓരോ ഫംഗ്ഷനുമുള്ള കോഡ്

ഒരു നഗരത്തിലെ നിലവിലെ സമയം കണ്ടെത്തുന്ന ഉദാഹരണം ഉപയോഗിച്ച് ഇത് വ്യക്തമാക്കാം:

1. **ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്ന ഒരു LLM ആരംഭിക്കുക:**

    എല്ലാ മോഡലുകളും ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്നില്ല; അതിനാൽ നിങ്ങൾ ഉപയോഗിക്കുന്ന LLM അതിനെ പിന്തുണയ്ക്കുന്നുണ്ടെന്ന് പരിശോധിക്കേണ്ടത് പ്രധാനമാണ്.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്നു. Azure OpenAI-യുമായി ബന്ധിപ്പിച്ച OpenAI ക്ലയന്റ് ആരംഭിച്ചുകൊണ്ട് നമുക്ക് തുടങ്ങാം **Responses API** (സ്ഥിരതയുള്ള `/openai/v1/` എൻഡ്‌പോയിന്റ് — `api_version` ആവശ്യമില്ല). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ഒരു ഫംഗ്ഷൻ സ്കീമ സൃഷ്ടിക്കുക**:

    അടുത്തതായി, ഫംഗ്ഷൻ പേര്, അതിന്റെ പ്രവർത്തനത്തെക്കുറിച്ചുള്ള വിവരണം, ഫംഗ്ഷൻ പാരാമീറ്ററുകളുടെ പേരുകളും വിവരണങ്ങളും എന്നിവ ഉൾക്കൊള്ളുന്ന ഒരു JSON സ്കീമ നിർവചിക്കാം.
    തുടർന്ന്, ഈ സ്കീമ മുമ്പ് സൃഷ്ടിച്ച ക്ലയന്റിലേക്ക്, സാൻ ഫ്രാൻസിസ്കോയിലെ സമയം കണ്ടെത്താനുള്ള ഉപയോക്തൃ അഭ്യർത്ഥനയോടൊപ്പം കൈമാറും. ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യം, തിരികെ ലഭിക്കുന്നത് ഒരു **ടൂൾ കോൾ** ആണെന്നതാണ്; **അല്ല** ചോദ്യത്തിനുള്ള അന്തിമ ഉത്തരമല്ല. നേരത്തെ സൂചിപ്പിച്ചതുപോലെ, ജോലിക്കായി തിരഞ്ഞെടുത്ത ഫംഗ്ഷന്റെ പേരും അതിലേക്ക് കൈമാറേണ്ട ആർഗ്യുമെന്റുകളും LLM തിരികെ നൽകുന്നു.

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
  
1. **ജോലി നിർവഹിക്കാൻ ആവശ്യമായ ഫംഗ്ഷൻ കോഡ്:**

    ഏത് ഫംഗ്ഷനാണ് പ്രവർത്തിപ്പിക്കേണ്ടതെന്ന് LLM തിരഞ്ഞെടുത്തുകഴിഞ്ഞാൽ, ജോലി നിർവഹിക്കുന്ന കോഡ് നടപ്പിലാക്കി പ്രവർത്തിപ്പിക്കണം.
    Python-ൽ നിലവിലെ സമയം കണ്ടെത്താനുള്ള കോഡ് നമുക്ക് നടപ്പിലാക്കാം. ഇതിൽ നിന്ന് പേരും ആർഗ്യുമെന്റുകളും വേർതിരിച്ചെടുക്കാനുള്ള കോഡും എഴുതണം response_message അന്തിമ ഫലം ലഭിക്കാൻ.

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

ഫംഗ്ഷൻ കോളിംഗ്, ഏജന്റുകളുടെ മിക്കവാറും എല്ലാ ടൂൾ ഉപയോഗ രൂപകൽപ്പനകളുടെയും കേന്ദ്രമാണ്. എന്നാൽ ഇത് ആദ്യം മുതൽ നടപ്പിലാക്കുന്നത് ചിലപ്പോൾ വെല്ലുവിളിയാകാം.
നാം പഠിച്ചതുപോലെ, [പാഠം 2](../../../02-explore-agentic-frameworks) ടൂൾ ഉപയോഗം നടപ്പിലാക്കാൻ മുൻകൂട്ടി തയ്യാറാക്കിയ അടിസ്ഥാന ഘടകങ്ങൾ ഏജന്റിക് ചട്ടക്കൂടുകൾ നൽകുന്നു.
 
## ഏജന്റിക് ചട്ടക്കൂടുകളിലെ ടൂൾ ഉപയോഗ ഉദാഹരണങ്ങൾ

വ്യത്യസ്ത ഏജന്റിക് ചട്ടക്കൂടുകൾ ഉപയോഗിച്ച് ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക എങ്ങനെ നടപ്പിലാക്കാമെന്നതിന്റെ ചില ഉദാഹരണങ്ങൾ ഇതാ:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനുള്ള ഒരു ഓപ്പൺ സോഴ്‌സ് AI ചട്ടക്കൂടാണ്. ടൂളുകൾ Python ഫംഗ്ഷനുകളായി നിർവചിക്കാൻ അനുവദിക്കുന്നതിലൂടെ ഫംഗ്ഷൻ കോളിംഗ് പ്രക്രിയ ഇത് ലളിതമാക്കുന്നു; അവയിൽ `@tool` ഡെക്കറേറ്റർ ഉപയോഗിക്കുന്നു. മോഡലും നിങ്ങളുടെ കോഡും തമ്മിലുള്ള ആശയവിനിമയം മുന്നോട്ടും പിന്നോട്ടും നടത്തുന്നത് ഈ ചട്ടക്കൂടാണ്. ഇതിലൂടെ File Search, Code Interpreter പോലുള്ള മുൻകൂട്ടി തയ്യാറാക്കിയ ടൂളുകളും ലഭ്യമാകും `FoundryChatClient`.

Microsoft Agent Framework ഉപയോഗിച്ചുള്ള ഫംഗ്ഷൻ കോളിംഗ് പ്രക്രിയ താഴെയുള്ള ചിത്രം വ്യക്തമാക്കുന്നു:

![ഫംഗ്ഷൻ കോളിംഗ്](../../../translated_images/ml/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework-ൽ, ഡെക്കറേറ്റർ ചേർത്ത ഫംഗ്ഷനുകളായാണ് ടൂളുകൾ നിർവചിക്കുന്നത്. മുമ്പ് കണ്ട `get_current_time` ഫംഗ്ഷനെ ഒരു ടൂളാക്കി മാറ്റാൻ `@tool` ഡെക്കറേറ്റർ ഉപയോഗിക്കാം. ചട്ടക്കൂട് ഫംഗ്ഷനും അതിന്റെ പാരാമീറ്ററുകളും സ്വയം സീരിയലൈസ് ചെയ്ത് LLM-ലേക്ക് അയയ്ക്കാനുള്ള സ്കീമ സൃഷ്ടിക്കും.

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

#### MCP സെർവറിൽ നിന്നുള്ള ടൂളുകൾ

ടൂളുകൾ നിങ്ങളുടെ സ്വന്തം കോഡിലെ ഫംഗ്ഷനുകളായിരിക്കണമെന്നില്ല. Model Context Protocol (MCP; ഇത് വിശദീകരിക്കുന്നത് [പാഠം 11](../11-agentic-protocols/README.md)) ൽ `MCPStreamableHTTPTool` പരിചയപ്പെടുത്തിയ ഒരു സെർവർ, ടൂളുകളും അവയുടെ സ്കീമകളും പ്രസിദ്ധീകരിക്കുന്നു. ഡെക്കറേറ്റർ ചേർത്ത ഫംഗ്ഷൻ സീരിയലൈസ് ചെയ്യുന്നതുപോലെ ചട്ടക്കൂടിന് അവ ലോഡ് ചെയ്യാനാകും.

താഴെയുള്ള ഉദാഹരണം ഹോസ്റ്റ് ചെയ്തിരിക്കുന്ന വെബ് തിരയൽ സെർവർ ഉപയോഗിക്കുന്നു: <a href="https://keenable.ai" target="_blank">Keenable</a>. അക്കൗണ്ടോ API കീയോ ഇല്ലാതെ ഇത് സൗജന്യമായി ഉപയോഗിക്കാം (ഓരോ IP-ക്കും അഭ്യർത്ഥനകളുടെ എണ്ണം പരിമിതപ്പെടുത്തിയിട്ടുണ്ട്), അതിനാൽ നിങ്ങളുടെ മോഡലിനുള്ള ക്രെഡൻഷ്യലുകൾ മാത്രമാണ് നിങ്ങൾക്ക് ആവശ്യം. മറ്റേതൊരു റിമോട്ട് ടൂളിലെയും പോലെ, മോഡൽ തയ്യാറാക്കുന്ന അന്വേഷണങ്ങൾ ആ സെർവറിലേക്ക് അയയ്ക്കപ്പെടുന്നു.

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

സെർവർ രണ്ട് ടൂളുകൾ പ്രസിദ്ധീകരിക്കുന്നു: `search_web_pages` കൂടാതെ `fetch_page_content`. നിലവിലെ വിവരങ്ങൾ ആവശ്യമായ ഒരു ചോദ്യമുണ്ടാകുമ്പോൾ, മോഡൽ വിളിക്കുന്നത് `search_web_pages`ആണ്; അതിൽ നിന്ന് ശീർഷകങ്ങളും URL-കളും ടെക്സ്റ്റ് ഭാഗങ്ങളും ലഭിക്കുന്നു. തുടർന്ന്, `get_current_time` മുകളിലെ ഉദാഹരണത്തിലെന്നപോലെ, അവ ഉപയോഗിച്ച് മോഡൽ ഉത്തരം തയ്യാറാക്കുന്നു.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) രണ്ടാമത്തെ ഏജന്റ് ചട്ടക്കൂടല്ല, മാനേജ് ചെയ്യുന്ന ഒരു സേവനമാണ്. ടൂൾ എവിടെയാണ് പ്രവർത്തിക്കുന്നത് എന്നത് പ്രധാനമാണ്: Code Interpreter പോലുള്ള ഹോസ്റ്റ് ചെയ്ത ടൂളുകൾ Foundry പ്രവർത്തിപ്പിക്കുന്നു; എന്നാൽ കസ്റ്റം ഫംഗ്ഷൻ കോൾ നിങ്ങളുടെ ആപ്ലിക്കേഷൻ പ്രവർത്തിപ്പിച്ച് അതിന്റെ ഫലം തിരികെ നൽകണം. സംഭാഷണത്തിന് വിവിധ ഘട്ടങ്ങളിലായി ചരിത്രം സൂക്ഷിക്കാനാകും; പരമ്പരാഗത thread/run API ആവശ്യമില്ല.

Contoso-യിലെ ഒരു സെയിൽസ് അനലിസ്റ്റിനെ സങ്കൽപ്പിക്കുക. ഒരു പ്രാദേശിക ഫംഗ്ഷന് അംഗീകൃത വിൽപ്പന കണക്കുകൾ വീണ്ടെടുക്കാനാകും. തുടർന്ന്, അനലിസ്റ്റിന്റെ വർക്ക്‌സ്റ്റേഷനിൽ മോഡൽ സൃഷ്ടിച്ച കോഡ് പ്രവർത്തിപ്പിക്കാതെ, ഒരു ഹോസ്റ്റ് ചെയ്ത ടൂളിന് ആ കണക്കുകൾ വിശകലനം ചെയ്യാനാകും.

![പ്രവർത്തനത്തിലുള്ള Agentic Service](../../../translated_images/ml/agent-service-in-action.34fb465c9a84659e.webp)

താഴെയുള്ള ഉദാഹരണം സിന്തറ്റിക് കണക്കുകൾ ഉപയോഗിച്ച് വിശകലന ഘട്ടം മാത്രം വേർതിരിച്ചു കാണിക്കുന്നു. സ്ഥിരമായ ഒരു ഏജന്റ് സൃഷ്ടിക്കാതെ, പ്രോജക്റ്റിന്റെ Responses API-യെ നേരിട്ട് വിളിക്കുന്നു. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) പിന്തുണയ്ക്കുന്ന മോഡലും പ്രദേശവും ആവശ്യമാണ്; കൂടാതെ കണ്ടെയ്‌നറിനായി പ്രത്യേക നിരക്ക് ഈടാക്കിയേക്കാം. ഇത് **ആവശ്യമില്ല** ഈ പാഠത്തിന്റെ നോട്ട്ബുക്കിന്.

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

## വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃക ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രത്യേക കാര്യങ്ങൾ എന്തൊക്കെയാണ്?

LLM-കൾ ചലനാത്മകമായി സൃഷ്ടിക്കുന്ന SQL-നെക്കുറിച്ചുള്ള ഒരു സാധാരണ ആശങ്ക സുരക്ഷയാണ്; പ്രത്യേകിച്ച് SQL ഇൻജക്ഷൻ അല്ലെങ്കിൽ ഡാറ്റാബേസ് ഇല്ലാതാക്കുകയോ അതിൽ കൃത്രിമം കാണിക്കുകയോ പോലുള്ള ദോഷകരമായ പ്രവർത്തനങ്ങളുടെ അപകടസാധ്യത. ഈ ആശങ്കകൾ ന്യായമാണെങ്കിലും, ഡാറ്റാബേസ് ആക്സസ് അനുമതികൾ ശരിയായി ക്രമീകരിക്കുന്നതിലൂടെ ഇവ ഫലപ്രദമായി കുറയ്ക്കാനാകും. മിക്ക ഡാറ്റാബേസുകളിലും, ഡാറ്റാബേസ് റീഡ്-ഒൺലി ആയി ക്രമീകരിക്കുന്നതാണ് ഇതിനർത്ഥം. PostgreSQL, Azure SQL പോലുള്ള ഡാറ്റാബേസ് സേവനങ്ങൾക്ക്, ആപ്പിന് റീഡ്-ഒൺലി (SELECT) റോൾ നൽകണം.

ആപ്പ് സുരക്ഷിതമായ അന്തരീക്ഷത്തിൽ പ്രവർത്തിപ്പിക്കുന്നത് സംരക്ഷണം കൂടുതൽ മെച്ചപ്പെടുത്തുന്നു. എന്റർപ്രൈസ് സാഹചര്യങ്ങളിൽ, പ്രവർത്തന സംവിധാനങ്ങളിൽ നിന്ന് ഡാറ്റ സാധാരണയായി എടുക്കുകയും രൂപാന്തരപ്പെടുത്തുകയും ചെയ്ത്, ഉപയോക്തൃ സൗഹൃദ സ്കീമയുള്ള റീഡ്-ഒൺലി ഡാറ്റാബേസിലോ ഡാറ്റാ വെയർഹൗസിലോ സൂക്ഷിക്കുന്നു. ഇത് ഡാറ്റ സുരക്ഷിതവും പ്രകടനത്തിനും ലഭ്യതയ്ക്കും അനുയോജ്യവുമാണെന്ന് ഉറപ്പാക്കുന്നു; കൂടാതെ ആപ്പിന് നിയന്ത്രിതമായ റീഡ്-ഒൺലി ആക്സസ് മാത്രമേ നൽകൂ.

## സാമ്പിൾ കോഡുകൾ

പൂർത്തിയാക്കുക [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup). Python നോട്ട്ബുക്ക് പ്രാദേശിക ടൂൾ ഫംഗ്ഷനുകളാണ് ഉപയോഗിക്കുന്നത്; ഇതിന് റിമോട്ട് ടൂൾ സെർവറോ മോഡൽ API കീയോ ആവശ്യമില്ല.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ടൂൾ ഉപയോഗ രൂപകൽപ്പനാ മാതൃകകളെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

ചേരുക [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടാനും, ഓഫീസ് അവേഴ്സിൽ പങ്കെടുക്കാനും, നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും.

## കൂടുതൽ വിഭവങ്ങൾ

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework അവലോകനം</a>

## ഈ ഏജന്റിനെ സ്മോക്ക്-ടെസ്റ്റ് ചെയ്യൽ (ഐച്ഛികം)

ഏജന്റുകൾ വിന്യസിക്കാൻ നിങ്ങൾ പഠിച്ച ശേഷം [പാഠം 16](../16-deploying-scalable-agents/README.md), ഈ പാഠത്തിലെ `TravelToolAgent` (ഇപ്പോഴും ടൂളുകൾ വിളിച്ച് ഉത്തരം നൽകുന്നുണ്ടോ?) എന്നത് [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)ഉപയോഗിച്ച് സ്മോക്ക്-ടെസ്റ്റ് ചെയ്യാം. ഇത് പ്രവർത്തിപ്പിക്കുന്ന രീതി അറിയാൻ കാണുക [`tests/README.md`](../tests/README.md) .

## മുൻ പാഠം

[ഏജന്റിക് രൂപകൽപ്പനാ മാതൃകകൾ മനസ്സിലാക്കൽ](../03-agentic-design-patterns/README.md)

## അടുത്ത പാഠം

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->