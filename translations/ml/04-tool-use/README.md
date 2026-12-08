[![നല്ല AI ഏജന്റുകൾ എങ്ങനെ രൂപകൽപ്പന ചെയ്യാം](../../../translated_images/ml/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്കുചെയ്യുക)_

# ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ

AI ഏജന്റുകൾക്ക് കൂടുതൽ വിപുലമായ കഴിവുകൾ നൽകുന്നതിനാൽ ഉപകരണങ്ങൾ രസകരമാണ്. ഏജന്റിന് ചെയ്യാനാകുന്ന പ്രവർത്തനങ്ങളുടെ എണ്ണം പരിമിതമായിരിക്കുന്നതിനുപകരം, ഒരു ഉപകരണം ചേർക്കുന്നതിലൂടെ ഏജന്റിന് ഇപ്പോൾ വിപുലമായ പ്രവർത്തനങ്ങൾ ചെയ്യാനാകും. ഈ അധ്യായത്തിൽ, AI ഏജന്റുകൾക്ക് തങ്ങളുടെ ലക്ഷ്യങ്ങൾ കൈവരിക്കാൻ പ്രത്യേക ഉപകരണങ്ങൾ എങ്ങനെ ഉപയോഗിക്കാമെന്ന് വിവരിക്കുന്ന ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ നാം പരിശോധിക്കും.

## ആമുഖം

ഈ പാഠത്തിൽ, താഴെ പറയുന്ന ചോദ്യങ്ങൾക്ക് ഉത്തരം കണ്ടെത്തുകയാണ്:

- ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ എന്താണ്?
- ഇത് ഏതെല്ലാം ഉപയോഗ സാഹചര്യങ്ങളിൽ പ്രയോഗിക്കാം?
- ഡിസൈൻ പാറ്റേൺ നടപ്പാക്കാൻ ആവശ്യമായ ഘടകങ്ങൾ/നിർമാണ ബ്ലോക്കുകൾ ഏതൊക്കെയാണ്?
- വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ ഉപയോഗിക്കുമ്പോൾ എന്തെല്ലാം പ്രത്യേക പരിഗണനകൾ വേണം?

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേണും അതിന്റെ ഉദ്ദേശ്യവും നിർവചിക്കുക.
- ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ പ്രയോഗിക്കാവുന്ന ഉപയോഗ സാഹചര്യങ്ങൾ തിരിച്ചറിയുക.
- ഡിസൈൻ പാറ്റേൺ നടപ്പാക്കാൻ ആവശ്യമായ പ്രധാന ഘടകങ്ങൾ മനസ്സിലാക്കുക.
- ഈ ഡിസൈൻ പാറ്റേൺ ഉപയോഗിക്കുന്ന AI ഏജന്റുകളുടെ വിശ്വാസ്യത ഉറപ്പാക്കുന്നതിനുള്ള പരിഗണനകൾ തിരിച്ചറിയുക.

## ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ എന്താണ്?

ഈ **ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ** നിർദ്ദിഷ്ട ലക്ഷ്യങ്ങൾ കൈവരിക്കുന്നതിനായി LLM-കൾക്ക് ബാഹ്യ ഉപകരണങ്ങളുമായി ഇടപഴകാനുള്ള കഴിവ് നൽകുന്നതിലാണ് ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നത്. ഉപകരണങ്ങൾ എന്നത് പ്രവർത്തനങ്ങൾ നടത്താൻ ഏജന്റിന് നിർവഹിക്കാവുന്ന കോഡാണ്. ഒരു ഉപകരണം കാൽക്കുലേറ്റർ പോലുള്ള ലളിതമായ ഫംഗ്ഷനോ, ഓഹരി വില അന്വേഷിക്കൽ അല്ലെങ്കിൽ കാലാവസ്ഥാ പ്രവചനം പോലുള്ള മൂന്നാംകക്ഷി സേവനത്തിലേക്കുള്ള API കോൾ ആകാം. AI ഏജന്റുകളുടെ പശ്ചാത്തലത്തിൽ, ഏജന്റുകൾക്ക് ഇവയ്ക്ക് മറുപടിയായി ഉപകരണങ്ങൾ നിർവഹിക്കാനാകുന്ന വിധത്തിലാണ് രൂപകൽപ്പന ചെയ്തിരിക്കുന്നത്: **മോഡൽ സൃഷ്ടിച്ച ഫംഗ്ഷൻ കോളുകൾ**.

## ഇത് ഏതെല്ലാം ഉപയോഗ സാഹചര്യങ്ങളിൽ പ്രയോഗിക്കാം?

സങ്കീർണ്ണമായ ജോലികൾ പൂർത്തിയാക്കാനും വിവരങ്ങൾ വീണ്ടെടുക്കാനും തീരുമാനങ്ങളെടുക്കാനും AI ഏജന്റുകൾക്ക് ഉപകരണങ്ങൾ ഉപയോഗിക്കാം. ഡാറ്റാബേസുകൾ, വെബ് സേവനങ്ങൾ, കോഡ് ഇന്റർപ്രട്ടറുകൾ തുടങ്ങിയ ബാഹ്യ സിസ്റ്റങ്ങളുമായി ചലനാത്മകമായി ഇടപെടേണ്ട സാഹചര്യങ്ങളിൽ ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ പലപ്പോഴും ഉപയോഗിക്കുന്നു. താഴെപ്പറയുന്നവ ഉൾപ്പെടെ വിവിധ ഉപയോഗ സാഹചര്യങ്ങൾക്ക് ഈ കഴിവ് പ്രയോജനപ്പെടും:

- **ചലനാത്മക വിവരശേഖരണം:** പുതുക്കിയ ഡാറ്റ ലഭിക്കാൻ ഏജന്റുകൾക്ക് ബാഹ്യ API-കളിലോ ഡാറ്റാബേസുകളിലോ അന്വേഷണം നടത്താം (ഉദാ., ഡാറ്റാ വിശകലനത്തിനായി SQLite ഡാറ്റാബേസിൽ അന്വേഷണം നടത്തുക, ഓഹരി വിലകളോ കാലാവസ്ഥാ വിവരങ്ങളോ ശേഖരിക്കുക).
- **കോഡ് നിർവഹണവും വ്യാഖ്യാനവും:** ഗണിതപ്രശ്നങ്ങൾ പരിഹരിക്കാനും റിപ്പോർട്ടുകൾ സൃഷ്ടിക്കാനും സിമുലേഷനുകൾ നടത്താനും ഏജന്റുകൾക്ക് കോഡോ സ്ക്രിപ്റ്റുകളോ നിർവഹിക്കാം.
- **വർക്ക്ഫ്ലോ ഓട്ടോമേഷൻ:** ടാസ്‌ക് ഷെഡ്യൂളറുകൾ, ഇമെയിൽ സേവനങ്ങൾ, ഡാറ്റ പൈപ്പ്‌ലൈനുകൾ തുടങ്ങിയ ഉപകരണങ്ങൾ സംയോജിപ്പിച്ച് ആവർത്തിച്ചുള്ളതോ ഒന്നിലധികം ഘട്ടങ്ങളുള്ളതോ ആയ വർക്ക്ഫ്ലോകൾ ഓട്ടോമേറ്റ് ചെയ്യുക.
- **ഉപഭോക്തൃ പിന്തുണ:** ഉപയോക്താക്കളുടെ ചോദ്യങ്ങൾക്ക് പരിഹാരം നൽകാൻ ഏജന്റുകൾക്ക് CRM സിസ്റ്റങ്ങൾ, ടിക്കറ്റിംഗ് പ്ലാറ്റ്‌ഫോമുകൾ, അറിവുശേഖരങ്ങൾ എന്നിവയുമായി ഇടപെടാം.
- **ഉള്ളടക്കം സൃഷ്ടിക്കലും എഡിറ്റുചെയ്യലും:** ഉള്ളടക്കം സൃഷ്ടിക്കുന്ന ജോലികൾക്ക് സഹായമായി വ്യാകരണ പരിശോധനാ ഉപകരണങ്ങൾ, ടെക്സ്റ്റ് സംഗ്രഹകർ, ഉള്ളടക്ക സുരക്ഷാ മൂല്യനിർണയ ഉപകരണങ്ങൾ എന്നിവ ഏജന്റുകൾക്ക് ഉപയോഗിക്കാം.

## ഘടകങ്ങൾ/ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ നടപ്പാക്കാൻ ആവശ്യമായ നിർമാണ ബ്ലോക്കുകൾ ഏതൊക്കെയാണ്?

ഈ നിർമാണ ബ്ലോക്കുകൾ AI ഏജന്റിന് വിവിധ ജോലികൾ ചെയ്യാൻ സഹായിക്കുന്നു. ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ നടപ്പാക്കാൻ ആവശ്യമായ പ്രധാന ഘടകങ്ങൾ പരിശോധിക്കാം:

- **ഫംഗ്ഷൻ/ടൂൾ സ്കീമകൾ**: ലഭ്യമായ ഉപകരണങ്ങളുടെ വിശദമായ നിർവചനങ്ങൾ; ഇതിൽ ഫംഗ്ഷന്റെ പേര്, ഉദ്ദേശ്യം, ആവശ്യമായ പാരാമീറ്ററുകൾ, പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടുകൾ എന്നിവ ഉൾപ്പെടുന്നു. ലഭ്യമായ ഉപകരണങ്ങൾ എന്തൊക്കെയാണെന്നും സാധുവായ അഭ്യർത്ഥനകൾ എങ്ങനെ നിർമ്മിക്കാമെന്നും മനസ്സിലാക്കാൻ ഈ സ്കീമകൾ LLM-നെ സഹായിക്കുന്നു.

- **ഫംഗ്ഷൻ നിർവഹണ ലോജിക്**: ഉപയോക്താവിന്റെ ഉദ്ദേശ്യത്തിന്റെയും സംഭാഷണ സന്ദർഭത്തിന്റെയും അടിസ്ഥാനത്തിൽ ഉപകരണങ്ങൾ എങ്ങനെ, എപ്പോൾ വിളിക്കണമെന്ന് ഇത് നിയന്ത്രിക്കുന്നു. ഉപകരണങ്ങളുടെ ഉപയോഗം ചലനാത്മകമായി തീരുമാനിക്കുന്ന പ്ലാനർ മൊഡ്യൂളുകൾ, റൂട്ടിംഗ് സംവിധാനങ്ങൾ, അല്ലെങ്കിൽ നിബന്ധനാപരമായ പ്രവാഹങ്ങൾ എന്നിവ ഇതിൽ ഉൾപ്പെട്ടേക്കാം.

- **സന്ദേശ കൈകാര്യം ചെയ്യൽ സംവിധാനം**: ഉപയോക്തൃ ഇൻപുട്ടുകൾ, LLM മറുപടികൾ, ടൂൾ കോളുകൾ, ടൂൾ ഔട്ട്പുട്ടുകൾ എന്നിവ തമ്മിലുള്ള സംഭാഷണ പ്രവാഹം നിയന്ത്രിക്കുന്ന ഘടകങ്ങൾ.

- **ടൂൾ സംയോജന ചട്ടക്കൂട്**: ലളിതമായ ഫംഗ്ഷനുകളായാലും സങ്കീർണ്ണമായ ബാഹ്യ സേവനങ്ങളായാലും, ഏജന്റിനെ വിവിധ ഉപകരണങ്ങളുമായി ബന്ധിപ്പിക്കുന്ന അടിസ്ഥാനസൗകര്യം.

- **പിശക് കൈകാര്യം ചെയ്യലും സാധൂകരണവും**: ടൂൾ നിർവഹണത്തിലെ പരാജയങ്ങൾ കൈകാര്യം ചെയ്യാനും പാരാമീറ്ററുകൾ സാധൂകരിക്കാനും അപ്രതീക്ഷിത പ്രതികരണങ്ങൾ കൈകാര്യം ചെയ്യാനുമുള്ള സംവിധാനങ്ങൾ.

- **അവസ്ഥാ മാനേജ്മെന്റ്**: ഒന്നിലധികം ഘട്ടങ്ങളുള്ള ഇടപെടലുകളിലുടനീളം സ്ഥിരത ഉറപ്പാക്കാൻ സംഭാഷണ സന്ദർഭം, മുമ്പത്തെ ടൂൾ ഇടപെടലുകൾ, സ്ഥിരമായ ഡാറ്റ എന്നിവ പിന്തുടരുന്നു.

അടുത്തതായി, ഫംഗ്ഷൻ/ടൂൾ കോളിംഗ് കൂടുതൽ വിശദമായി പരിശോധിക്കാം.
 
### ഫംഗ്ഷൻ/ടൂൾ കോളിംഗ്

വലിയ ഭാഷാ മോഡലുകൾക്ക് (LLM-കൾക്ക്) ഉപകരണങ്ങളുമായി ഇടപഴകാൻ സഹായിക്കുന്ന പ്രധാന മാർഗമാണ് ഫംഗ്ഷൻ കോളിംഗ്. 'ഫംഗ്ഷൻ' എന്നും 'ടൂൾ' എന്നും പരസ്പരം മാറിമാറി ഉപയോഗിക്കുന്നത് നിങ്ങൾ പലപ്പോഴും കാണും; കാരണം 'ഫംഗ്ഷനുകൾ' (വീണ്ടും ഉപയോഗിക്കാവുന്ന കോഡ് ബ്ലോക്കുകൾ) ആണ് ജോലികൾ ചെയ്യാൻ ഏജന്റുകൾ ഉപയോഗിക്കുന്ന 'ഉപകരണങ്ങൾ'. ഒരു ഫംഗ്ഷന്റെ കോഡ് വിളിച്ചുനടത്താൻ, ഉപയോക്താവിന്റെ അഭ്യർത്ഥനയെ ഫംഗ്ഷന്റെ വിവരണവുമായി LLM താരതമ്യം ചെയ്യണം. അതിനായി, ലഭ്യമായ എല്ലാ ഫംഗ്ഷനുകളുടെയും വിവരണങ്ങൾ ഉൾക്കൊള്ളുന്ന ഒരു സ്കീമ LLM-ന് അയയ്ക്കുന്നു. തുടർന്ന് LLM ജോലിക്ക് ഏറ്റവും അനുയോജ്യമായ ഫംഗ്ഷൻ തിരഞ്ഞെടുത്ത് അതിന്റെ പേരും ആർഗ്യുമെന്റുകളും നൽകുന്നു. തിരഞ്ഞെടുത്ത ഫംഗ്ഷൻ വിളിച്ചുനടത്തുന്നു; അതിന്റെ പ്രതികരണം LLM-ന് തിരികെ അയയ്ക്കുന്നു. തുടർന്ന്, ആ വിവരങ്ങൾ ഉപയോഗിച്ച് LLM ഉപയോക്താവിന്റെ അഭ്യർത്ഥനയ്ക്ക് മറുപടി നൽകുന്നു.

ഏജന്റുകൾക്കായി ഫംഗ്ഷൻ കോളിംഗ് നടപ്പാക്കാൻ ഡെവലപ്പർമാർക്ക് ഇവ ആവശ്യമാണ്:

1. ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്ന ഒരു LLM മോഡൽ
2. ഫംഗ്ഷൻ വിവരണങ്ങൾ ഉൾക്കൊള്ളുന്ന ഒരു സ്കീമ
3. വിവരിച്ചിരിക്കുന്ന ഓരോ ഫംഗ്ഷന്റെയും കോഡ്

ഒരു നഗരത്തിലെ ഇപ്പോഴത്തെ സമയം കണ്ടെത്തുന്ന ഉദാഹരണം ഉപയോഗിച്ച് വിശദീകരിക്കാം:

1. **ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്ന ഒരു LLM ആരംഭിക്കുക:**

    എല്ലാ മോഡലുകളും ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്നില്ല; അതിനാൽ നിങ്ങൾ ഉപയോഗിക്കുന്ന LLM ഇത് പിന്തുണയ്ക്കുന്നുവെന്ന് ഉറപ്പാക്കേണ്ടത് പ്രധാനമാണ്.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ഫംഗ്ഷൻ കോളിംഗ് പിന്തുണയ്ക്കുന്നു. Azure OpenAI-യുമായി ബന്ധിപ്പിച്ച OpenAI ക്ലയന്റ് ആരംഭിച്ചുകൊണ്ട് നമുക്ക് തുടങ്ങാം **Responses API** (സ്ഥിരതയുള്ള `/openai/v1/` എൻഡ്‌പോയിന്റ് — ഇതിന് `api_version` ആവശ്യമില്ല). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ഒരു ഫംഗ്ഷൻ സ്കീമ സൃഷ്ടിക്കുക**:

    അടുത്തതായി, ഫംഗ്ഷന്റെ പേര്, അത് ചെയ്യുന്ന കാര്യത്തിന്റെ വിവരണം, ഫംഗ്ഷൻ പാരാമീറ്ററുകളുടെ പേരുകളും വിവരണങ്ങളും എന്നിവ ഉൾക്കൊള്ളുന്ന ഒരു JSON സ്കീമ നിർവചിക്കും.
    തുടർന്ന്, സാൻ ഫ്രാൻസിസ്കോയിലെ സമയം കണ്ടെത്താനുള്ള ഉപയോക്താവിന്റെ അഭ്യർത്ഥനയ്‌ക്കൊപ്പം, ഈ സ്കീമ മുമ്പ് സൃഷ്ടിച്ച ക്ലയന്റിന് നൽകും. ശ്രദ്ധിക്കേണ്ടത്, തിരികെ ലഭിക്കുന്നത് **ടൂൾ കോൾ** ആണ്; **അല്ല** ചോദ്യത്തിനുള്ള അന്തിമ ഉത്തരം. നേരത്തെ പറഞ്ഞതുപോലെ, ജോലിക്കായി തിരഞ്ഞെടുത്ത ഫംഗ്ഷന്റെ പേരും അതിന് നൽകേണ്ട ആർഗ്യുമെന്റുകളും LLM തിരികെ നൽകുന്നു.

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

    ഏത് ഫംഗ്ഷൻ പ്രവർത്തിപ്പിക്കണമെന്ന് LLM തിരഞ്ഞെടുത്തുകഴിഞ്ഞാൽ, ജോലി ചെയ്യുന്ന കോഡ് നടപ്പാക്കി നിർവഹിക്കേണ്ടതുണ്ട്.
    Python-ൽ നിലവിലെ സമയം കണ്ടെത്താനുള്ള കോഡ് നമുക്ക് നടപ്പാക്കാം. അന്തിമ ഫലം ലഭിക്കാൻ, ഇതിൽ നിന്ന് പേരും ആർഗ്യുമെന്റുകളും വേർതിരിച്ചെടുക്കുന്ന കോഡും എഴുതേണ്ടതുണ്ട് response_message അവസാന ഫലം ലഭിക്കാൻ.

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

ഏജന്റുകളുടെ ടൂൾ ഉപയോഗ ഡിസൈനുകളിൽ മിക്കതിന്റെയും, അല്ലെങ്കിൽ എല്ലാറ്റിന്റെയും, കേന്ദ്രമാണ് ഫംഗ്ഷൻ കോളിംഗ്. എന്നാൽ ഇത് ആദ്യം മുതൽ നടപ്പാക്കുന്നത് ചിലപ്പോൾ വെല്ലുവിളിയാകാം.
നാം പഠിച്ചതുപോലെ, [പാഠം 2](../../../02-explore-agentic-frameworks) ടൂൾ ഉപയോഗം നടപ്പാക്കാൻ മുൻകൂട്ടി തയ്യാറാക്കിയ നിർമാണ ബ്ലോക്കുകൾ ഏജന്റിക് ചട്ടക്കൂടുകൾ നൽകുന്നു.
 
## ഏജന്റിക് ചട്ടക്കൂടുകളിലെ ടൂൾ ഉപയോഗ ഉദാഹരണങ്ങൾ

വ്യത്യസ്ത ഏജന്റിക് ചട്ടക്കൂടുകൾ ഉപയോഗിച്ച് ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ എങ്ങനെ നടപ്പാക്കാമെന്നതിനുള്ള ചില ഉദാഹരണങ്ങൾ ഇതാ:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനുള്ള ഓപ്പൺ-സോഴ്‌സ് AI ചട്ടക്കൂടാണ്. Python ഫംഗ്ഷനുകളായി ഉപകരണങ്ങൾ നിർവചിക്കാൻ അനുവദിക്കുന്നതിലൂടെ ഫംഗ്ഷൻ കോളിംഗ് പ്രക്രിയ ഇത് ലളിതമാക്കുന്നു; ഇതിനായി `@tool` ഡെക്കറേറ്റർ ഉപയോഗിക്കുന്നു. മോഡലും നിങ്ങളുടെ കോഡും തമ്മിലുള്ള ആവർത്തിച്ചുള്ള ആശയവിനിമയം ചട്ടക്കൂട് കൈകാര്യം ചെയ്യുന്നു. കൂടാതെ, `FoundryChatClient`.

Microsoft Agent Framework ഉപയോഗിച്ചുള്ള ഫംഗ്ഷൻ കോളിംഗ് പ്രക്രിയ താഴെക്കാണുന്ന ഡയഗ്രം വ്യക്തമാക്കുന്നു:

![ഫംഗ്ഷൻ കോളിംഗ്](../../../translated_images/ml/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework-ൽ, ഡെക്കറേറ്റർ ചേർത്ത ഫംഗ്ഷനുകളായാണ് ഉപകരണങ്ങൾ നിർവചിക്കുന്നത്. മുമ്പ് കണ്ട `get_current_time` ഫംഗ്ഷനെ ഒരു ടൂളാക്കി മാറ്റാൻ `@tool` ഡെക്കറേറ്റർ ഉപയോഗിക്കാം. ചട്ടക്കൂട് ഫംഗ്ഷനും അതിന്റെ പാരാമീറ്ററുകളും സ്വയമേവ സീരിയലൈസ് ചെയ്ത്, LLM-ന് അയയ്ക്കാനുള്ള സ്കീമ സൃഷ്ടിക്കും.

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

#### MCP സെർവറിൽ നിന്നുള്ള ഉപകരണങ്ങൾ

നിങ്ങളുടെ സ്വന്തം കോഡിലെ ഫംഗ്ഷനുകളായിരിക്കണമെന്നില്ല ഉപകരണങ്ങൾ. Model Context Protocol സംസാരിക്കുന്ന ഒരു സെർവർ (MCP; ഇത് [പാഠം 11](../11-agentic-protocols/README.md)) ൽ പരിചയപ്പെടുത്തുന്നു `MCPStreamableHTTPTool` അവയുടെ സ്കീമകൾക്കൊപ്പം ഉപകരണങ്ങൾ പ്രസിദ്ധീകരിക്കുന്നു. ഡെക്കറേറ്റർ ചേർത്ത ഫംഗ്ഷൻ സീരിയലൈസ് ചെയ്യുന്നതുപോലെ തന്നെ ചട്ടക്കൂടിന് അവ ലോഡ് ചെയ്യാനാകും.

താഴെയുള്ള ഉദാഹരണം, ഇവിടെ ഹോസ്റ്റ് ചെയ്തിരിക്കുന്ന വെബ് തിരയൽ സെർവറുമായി ബന്ധിപ്പിക്കുന്നു: <a href="https://keenable.ai" target="_blank">Keenable</a>ആണത്. അക്കൗണ്ടോ API കീ-യോ ഇല്ലാതെ സൗജന്യമായി ഉപയോഗിക്കാം (ഓരോ IP-ക്കും അഭ്യർത്ഥനകളുടെ നിരക്ക് പരിമിതപ്പെടുത്തിയിരിക്കുന്നു); അതിനാൽ നിങ്ങളുടെ മോഡലിനുള്ള ക്രെഡൻഷ്യലുകൾ മാത്രമാണ് ആവശ്യം. ഏതൊരു റിമോട്ട് ടൂളിനെയും പോലെ, മോഡൽ തയ്യാറാക്കുന്ന അന്വേഷണങ്ങൾ ആ സെർവറിലേക്ക് അയയ്ക്കപ്പെടുന്നു.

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

സെർവർ രണ്ട് ഉപകരണങ്ങൾ പ്രസിദ്ധീകരിക്കുന്നു: `search_web_pages` ഉം `fetch_page_content`ഉം. ഒരു ചോദ്യത്തിന് പുതുക്കിയ വിവരങ്ങൾ ആവശ്യമുള്ളപ്പോൾ, മോഡൽ വിളിക്കുന്നത് `search_web_pages`ആണ്; തുടർന്ന് ശീർഷകങ്ങളും URL-കളും ടെക്സ്റ്റ് ഭാഗങ്ങളും ലഭിക്കുകയും, `get_current_time` മുകളിലെ ഉദാഹരണത്തിലെ അതേ പ്രക്രിയയിലൂടെ അവയെ അടിസ്ഥാനമാക്കി ഉത്തരം തയ്യാറാക്കുകയും ചെയ്യുന്നു.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ഒരു മാനേജ്ഡ് സേവനമാണ്; രണ്ടാമത്തെ ഏജന്റ് ചട്ടക്കൂടല്ല. ഒരു ടൂൾ എവിടെ പ്രവർത്തിക്കുന്നു എന്നത് പ്രധാനമാണ്: Code Interpreter പോലുള്ള ഹോസ്റ്റ് ചെയ്ത ഉപകരണങ്ങൾ Foundry നിർവഹിക്കുന്നു; അതേസമയം, ഒരു ഇഷ്‌ടാനുസൃത ഫംഗ്ഷൻ കോൾ നിർവഹിച്ച് അതിന്റെ ഫലം തിരികെ നൽകേണ്ടത് നിങ്ങളുടെ ആപ്ലിക്കേഷനാണ്. സംഭാഷണത്തിന് വിവിധ ഘട്ടങ്ങളിലുടനീളമുള്ള ചരിത്രം സൂക്ഷിക്കാനാകും; പരമ്പരാഗത thread/run API ആവശ്യമില്ല.

Contoso-യിലെ ഒരു സെയിൽസ് അനലിസ്റ്റിനെ സങ്കൽപ്പിക്കുക. പ്രാദേശിക ഫംഗ്ഷന് അംഗീകൃത വിൽപ്പന കണക്കുകൾ വീണ്ടെടുക്കാനാകും. തുടർന്ന്, അനലിസ്റ്റിന്റെ വർക്ക്‌സ്റ്റേഷനിൽ മോഡൽ സൃഷ്ടിച്ച കോഡ് പ്രവർത്തിപ്പിക്കാതെ, ഒരു ഹോസ്റ്റ് ചെയ്ത ടൂളിന് ആ കണക്കുകൾ വിശകലനം ചെയ്യാനാകും.

![പ്രവർത്തനത്തിലുള്ള ഏജന്റിക് സേവനം](../../../translated_images/ml/agent-service-in-action.34fb465c9a84659e.webp)

താഴെയുള്ള ഉദാഹരണം സിന്തറ്റിക് കണക്കുകൾ ഉപയോഗിച്ച് വിശകലന ഘട്ടം മാത്രം കാണിക്കുന്നു. സ്ഥിരമായ ഏജന്റ് സൃഷ്ടിക്കാതെ, പ്രോജക്റ്റിന്റെ Responses API-യെ നേരിട്ട് വിളിക്കുന്നു. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) പിന്തുണയ്ക്കുന്ന മോഡലും മേഖലയും ആവശ്യമാണ്; കൂടാതെ പ്രത്യേക കണ്ടെയ്‌നർ ചാർജും ഈടാക്കിയേക്കാം. ഇത് **ആവശ്യമില്ല** ഈ പാഠത്തിലെ നോട്ട്ബുക്കിന്.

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

## വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേൺ ഉപയോഗിക്കുമ്പോൾ എന്തെല്ലാം പ്രത്യേക പരിഗണനകൾ വേണം?

LLM-കൾ സൃഷ്ടിക്കുന്ന SQL-നെക്കുറിച്ചുള്ള ഒരു പൊതുവായ ആശങ്ക സുരക്ഷയാണ്; പ്രത്യേകിച്ച് SQL ഇൻജക്ഷൻ അല്ലെങ്കിൽ ഡാറ്റാബേസ് നീക്കംചെയ്യൽ, കൃത്രിമം കാണിക്കൽ തുടങ്ങിയ ക്ഷുദ്രപ്രവർത്തനങ്ങളുടെ അപകടസാധ്യത. ഈ ആശങ്കകൾ ന്യായമാണെങ്കിലും, ഡാറ്റാബേസ് ആക്‌സസ് അനുമതികൾ ശരിയായി ക്രമീകരിക്കുന്നതിലൂടെ ഫലപ്രദമായി കുറയ്ക്കാനാകും. മിക്ക ഡാറ്റാബേസുകളിലും ഇതിനായി ഡാറ്റാബേസ് റീഡ്-ഓൺലി ആയി ക്രമീകരിക്കണം. PostgreSQL അല്ലെങ്കിൽ Azure SQL പോലുള്ള ഡാറ്റാബേസ് സേവനങ്ങൾക്ക്, ആപ്പിന് റീഡ്-ഓൺലി (SELECT) റോൾ നൽകണം.

ആപ്പ് സുരക്ഷിതമായ പരിതസ്ഥിതിയിൽ പ്രവർത്തിപ്പിക്കുന്നത് സംരക്ഷണം കൂടുതൽ മെച്ചപ്പെടുത്തും. എന്റർപ്രൈസ് സാഹചര്യങ്ങളിൽ, പ്രവർത്തന സിസ്റ്റങ്ങളിൽ നിന്നുള്ള ഡാറ്റ സാധാരണയായി വേർതിരിച്ചെടുത്ത്, ഉപയോക്തൃസൗഹൃദമായ സ്കീമയുള്ള റീഡ്-ഓൺലി ഡാറ്റാബേസിലേക്കോ ഡാറ്റാ വെയർഹൗസിലേക്കോ മാറ്റുന്നു. ഇതിലൂടെ ഡാറ്റ സുരക്ഷിതവും പ്രകടനത്തിനും ലഭ്യതയ്ക്കും അനുയോജ്യവുമാണെന്ന് ഉറപ്പാക്കുന്നു; കൂടാതെ ആപ്പിന് നിയന്ത്രിതമായ റീഡ്-ഓൺലി ആക്‌സസ് മാത്രമേ ലഭിക്കൂ.

## മാതൃകാ കോഡുകൾ

പൂർത്തിയാക്കുക [Foundry നോട്ട്ബുക്ക് സജ്ജീകരണം](../00-course-setup/README.md#verify-your-setup). Python നോട്ട്ബുക്ക് പ്രാദേശിക ടൂൾ ഫംഗ്ഷനുകൾ ഉപയോഗിക്കുന്നു; ഇതിന് റിമോട്ട് ടൂൾ സെർവറോ മോഡൽ API കീ-യോ ആവശ്യമില്ല.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ടൂൾ ഉപയോഗ ഡിസൈൻ പാറ്റേണുകളെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

ചേരുക [Microsoft Foundry Discord-ിൽ](https://discord.com/invite/ATgtXmAS5D) മറ്റ് പഠിതാക്കളുമായി ബന്ധപ്പെടാനും, ഓഫീസ് അവേഴ്‌സിൽ പങ്കെടുക്കാനും, AI ഏജന്റുകളെക്കുറിച്ചുള്ള നിങ്ങളുടെ ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും.

## കൂടുതൽ വിഭവങ്ങൾ

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service വർക്ക്‌ഷോപ്പ്</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer മൾട്ടി-ഏജന്റ് വർക്ക്‌ഷോപ്പ്</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework അവലോകനം</a>

## ഈ ഏജന്റിനെ സ്മോക്ക്-ടെസ്റ്റ് ചെയ്യൽ (ഐച്ഛികം)

ഏജന്റുകളെ വിന്യസിക്കാൻ പഠിച്ച ശേഷം [പാഠം 16](../16-deploying-scalable-agents/README.md)ൽ, ഈ പാഠത്തിലെ ഏജന്റിന്റെ `TravelToolAgent` (അത് ഇപ്പോഴും ഉപകരണങ്ങൾ വിളിച്ച് ഉത്തരം നൽകുന്നുണ്ടോ?) ഉപയോഗിച്ച് സ്മോക്ക്-ടെസ്റ്റ് ചെയ്യാം [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)എന്നതിനെക്കുറിച്ച് കാണുക [`tests/README.md`](../tests/README.md) ഇത് എങ്ങനെ പ്രവർത്തിപ്പിക്കാമെന്ന്.

## മുമ്പത്തെ പാഠം

[ഏജന്റിക് ഡിസൈൻ പാറ്റേണുകൾ മനസ്സിലാക്കൽ](../03-agentic-design-patterns/README.md)

## അടുത്ത പാഠം

[ഏജന്റിക് RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->