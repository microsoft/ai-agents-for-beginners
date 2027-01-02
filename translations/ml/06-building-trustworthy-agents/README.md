[![വിശ്വസനീയമായ AI ഏജന്റുകൾ](../../../translated_images/ml/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്കുചെയ്യുക)_

# വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കൽ

## ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നവ:

- സുരക്ഷിതവും ഫലപ്രദവുമായ AI ഏജന്റുകൾ എങ്ങനെ നിർമ്മിക്കുകയും വിന്യസിക്കുകയും ചെയ്യാം
- AI ഏജന്റുകൾ വികസിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന സുരക്ഷാ കാര്യങ്ങൾ.
- AI ഏജന്റുകൾ വികസിപ്പിക്കുമ്പോൾ ഡാറ്റയുടെയും ഉപയോക്തൃ സ്വകാര്യതയുടെയും സംരക്ഷണം എങ്ങനെ ഉറപ്പാക്കാം.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- AI ഏജന്റുകൾ സൃഷ്ടിക്കുമ്പോൾ അപകടസാധ്യതകൾ തിരിച്ചറിയുകയും ലഘൂകരിക്കുകയും ചെയ്യുക.
- ഡാറ്റയും ആക്‌സസും ശരിയായി കൈകാര്യം ചെയ്യുന്നുവെന്ന് ഉറപ്പാക്കാൻ സുരക്ഷാ നടപടികൾ നടപ്പിലാക്കുക.
- ഡാറ്റാ സ്വകാര്യത സംരക്ഷിക്കുകയും മികച്ച ഉപയോക്തൃ അനുഭവം നൽകുകയും ചെയ്യുന്ന AI ഏജന്റുകൾ സൃഷ്ടിക്കുക.

## സുരക്ഷ

ആദ്യം, സുരക്ഷിതമായ ഏജന്റിക് ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നതിനെക്കുറിച്ച് നോക്കാം. AI ഏജന്റ് രൂപകൽപ്പന ചെയ്തതുപോലെ പ്രവർത്തിക്കുന്നുവെന്നതാണ് സുരക്ഷ എന്നതിന്റെ അർത്ഥം. ഏജന്റിക് ആപ്ലിക്കേഷനുകളുടെ നിർമ്മാതാക്കളെന്ന നിലയിൽ, സുരക്ഷ പരമാവധി ഉറപ്പാക്കാൻ നമുക്ക് നിരവധി രീതികളും ഉപകരണങ്ങളും ഉപയോഗിക്കാം:

### ഒരു സിസ്റ്റം മെസേജ് ചട്ടക്കൂട് നിർമ്മിക്കൽ

ലാർജ് ലാംഗ്വേജ് മോഡലുകൾ ഉപയോഗിച്ച് നിങ്ങൾ എപ്പോഴെങ്കിലും ഒരു AI ആപ്ലിക്കേഷൻ നിർമ്മിച്ചിട്ടുണ്ടെങ്കിൽ (LLMs), ശക്തമായ ഒരു സിസ്റ്റം പ്രോംപ്റ്റോ സിസ്റ്റം മെസേജോ രൂപകൽപ്പന ചെയ്യുന്നതിന്റെ പ്രാധാന്യം നിങ്ങൾക്കറിയാം. LLM ഉപയോക്താവുമായും ഡാറ്റയുമായും എങ്ങനെ ഇടപെടണമെന്നതിനുള്ള മെറ്റാ നിയമങ്ങളും നിർദ്ദേശങ്ങളും മാർഗ്ഗനിർദ്ദേശങ്ങളും ഈ പ്രോംപ്റ്റുകൾ സ്ഥാപിക്കുന്നു.

AI ഏജന്റുകൾക്ക് സിസ്റ്റം പ്രോംപ്റ്റ് കൂടുതൽ പ്രധാനമാണ്; കാരണം, അവയ്ക്കായി രൂപകൽപ്പന ചെയ്തിരിക്കുന്ന ജോലികൾ പൂർത്തിയാക്കാൻ അവയ്ക്ക് വളരെ വ്യക്തമായ നിർദ്ദേശങ്ങൾ ആവശ്യമാണ്.

വ്യാപിപ്പിക്കാനാകുന്ന സിസ്റ്റം പ്രോംപ്റ്റുകൾ സൃഷ്ടിക്കുന്നതിന്, നമ്മുടെ ആപ്ലിക്കേഷനിൽ ഒന്നോ അതിലധികമോ ഏജന്റുകൾ നിർമ്മിക്കാൻ ഒരു സിസ്റ്റം മെസേജ് ചട്ടക്കൂട് ഉപയോഗിക്കാം:

![ഒരു സിസ്റ്റം മെസേജ് ചട്ടക്കൂട് നിർമ്മിക്കൽ](../../../translated_images/ml/system-message-framework.3a97368c92d11d68.webp)

#### ഘട്ടം 1: ഒരു മെറ്റാ സിസ്റ്റം മെസേജ് സൃഷ്ടിക്കുക 

നാം സൃഷ്ടിക്കുന്ന ഏജന്റുകൾക്കായുള്ള സിസ്റ്റം പ്രോംപ്റ്റുകൾ നിർമ്മിക്കാൻ ഒരു LLM മെറ്റാ പ്രോംപ്റ്റ് ഉപയോഗിക്കും. ആവശ്യമെങ്കിൽ ഒന്നിലധികം ഏജന്റുകൾ കാര്യക്ഷമമായി സൃഷ്ടിക്കാൻ കഴിയുന്ന വിധം, ഇത് ഒരു ടെംപ്ലേറ്റായി രൂപകൽപ്പന ചെയ്യുന്നു.

LLM-ന് നൽകാവുന്ന ഒരു മെറ്റാ സിസ്റ്റം മെസേജിന്റെ ഉദാഹരണം ഇതാ:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ഘട്ടം 2: ഒരു അടിസ്ഥാന പ്രോംപ്റ്റ് സൃഷ്ടിക്കുക

അടുത്തതായി, AI ഏജന്റിനെ വിവരിക്കുന്ന ഒരു അടിസ്ഥാന പ്രോംപ്റ്റ് സൃഷ്ടിക്കുക. ഏജന്റിന്റെ പങ്ക്, അത് പൂർത്തിയാക്കേണ്ട ജോലികൾ, ഏജന്റിന്റെ മറ്റേതെങ്കിലും ഉത്തരവാദിത്തങ്ങൾ എന്നിവ ഉൾപ്പെടുത്തണം.

ഇതാ ഒരു ഉദാഹരണം:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ഘട്ടം 3: LLM-ന് അടിസ്ഥാന സിസ്റ്റം മെസേജ് നൽകുക

ഇപ്പോൾ, മെറ്റാ സിസ്റ്റം മെസേജ് സിസ്റ്റം മെസേജായും നമ്മുടെ അടിസ്ഥാന സിസ്റ്റം മെസേജായും നൽകി ഈ സിസ്റ്റം മെസേജ് മെച്ചപ്പെടുത്താം.

ഇതിലൂടെ നമ്മുടെ AI ഏജന്റുകൾക്ക് മാർഗ്ഗനിർദ്ദേശം നൽകാൻ കൂടുതൽ അനുയോജ്യമായ ഒരു സിസ്റ്റം മെസേജ് ലഭിക്കും:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### ഘട്ടം 4: ആവർത്തിച്ച് മെച്ചപ്പെടുത്തുക

ഒന്നിലധികം ഏജന്റുകൾക്കായി സിസ്റ്റം മെസേജുകൾ കൂടുതൽ എളുപ്പത്തിൽ സൃഷ്ടിക്കാനും കാലക്രമേണ അവ മെച്ചപ്പെടുത്താനും കഴിയുന്നതാണ് ഈ സിസ്റ്റം മെസേജ് ചട്ടക്കൂടിന്റെ പ്രയോജനം. നിങ്ങളുടെ മുഴുവൻ ഉപയോഗസാഹചര്യത്തിലും ആദ്യ ശ്രമത്തിൽത്തന്നെ പ്രവർത്തിക്കുന്ന ഒരു സിസ്റ്റം മെസേജ് ലഭിക്കുന്നത് അപൂർവമാണ്. അടിസ്ഥാന സിസ്റ്റം മെസേജിൽ ചെറിയ മാറ്റങ്ങളും മെച്ചപ്പെടുത്തലുകളും വരുത്തി അത് സിസ്റ്റത്തിലൂടെ വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നതിലൂടെ ഫലങ്ങൾ താരതമ്യം ചെയ്യാനും വിലയിരുത്താനും കഴിയും.

## ഭീഷണികൾ മനസ്സിലാക്കൽ

വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ, നിങ്ങളുടെ AI ഏജന്റിനുള്ള അപകടസാധ്യതകളും ഭീഷണികളും മനസ്സിലാക്കുകയും ലഘൂകരിക്കുകയും ചെയ്യേണ്ടത് പ്രധാനമാണ്. AI ഏജന്റുകൾ നേരിടുന്ന വിവിധ ഭീഷണികളിൽ ചിലതും അവയ്ക്കായി എങ്ങനെ മികച്ച രീതിയിൽ ആസൂത്രണം ചെയ്ത് തയ്യാറെടുക്കാമെന്നും നോക്കാം.

![ഭീഷണികൾ മനസ്സിലാക്കൽ](../../../translated_images/ml/understanding-threats.89edeada8a97fc0f.webp)

### ടാസ്കും നിർദ്ദേശങ്ങളും

**വിവരണം:** പ്രോംപ്റ്റുകൾ നൽകുകയോ ഇൻപുട്ടുകൾ കൈകാര്യം ചെയ്യുകയോ ചെയ്ത് AI ഏജന്റിന്റെ നിർദ്ദേശങ്ങളോ ലക്ഷ്യങ്ങളോ മാറ്റാൻ ആക്രമണകാരികൾ ശ്രമിക്കുന്നു.

**പ്രതിരോധം**: AI ഏജന്റ് പ്രോസസ്സ് ചെയ്യുന്നതിന് മുമ്പ് അപകടസാധ്യതയുള്ള പ്രോംപ്റ്റുകൾ കണ്ടെത്താൻ പരിശോധനകളും ഇൻപുട്ട് ഫിൽട്ടറുകളും നടപ്പിലാക്കുക. ഇത്തരം ആക്രമണങ്ങൾക്ക് സാധാരണയായി ഏജന്റുമായി ആവർത്തിച്ചുള്ള ഇടപെടൽ ആവശ്യമായതിനാൽ, സംഭാഷണത്തിലെ ടേണുകളുടെ എണ്ണം പരിമിതപ്പെടുത്തുന്നതും അവ തടയാനുള്ള മറ്റൊരു മാർഗമാണ്.

### നിർണായക സിസ്റ്റങ്ങളിലേക്കുള്ള ആക്‌സസ്

**വിവരണം**: സെൻസിറ്റീവ് ഡാറ്റ സൂക്ഷിക്കുന്ന സിസ്റ്റങ്ങളിലേക്കും സേവനങ്ങളിലേക്കും ഒരു AI ഏജന്റിന് ആക്‌സസ് ഉണ്ടെങ്കിൽ, ഏജന്റും ഈ സേവനങ്ങളും തമ്മിലുള്ള ആശയവിനിമയം ആക്രമണകാരികൾക്ക് തകർക്കാനാകും. ഇത് നേരിട്ടുള്ള ആക്രമണങ്ങളാകാം; അല്ലെങ്കിൽ ഏജന്റ് മുഖേന ഈ സിസ്റ്റങ്ങളെക്കുറിച്ചുള്ള വിവരങ്ങൾ നേടാനുള്ള പരോക്ഷ ശ്രമങ്ങളാകാം.

**പ്രതിരോധം**: ഇത്തരം ആക്രമണങ്ങൾ തടയാൻ, ആവശ്യമായപ്പോൾ മാത്രം AI ഏജന്റുകൾക്ക് സിസ്റ്റങ്ങളിലേക്കുള്ള ആക്‌സസ് നൽകണം. ഏജന്റും സിസ്റ്റവും തമ്മിലുള്ള ആശയവിനിമയവും സുരക്ഷിതമായിരിക്കണം. ആധികാരികത ഉറപ്പാക്കലും ആക്‌സസ് നിയന്ത്രണവും നടപ്പിലാക്കുന്നത് ഈ വിവരങ്ങൾ സംരക്ഷിക്കാനുള്ള മറ്റൊരു മാർഗമാണ്.

### വിഭവങ്ങളും സേവനങ്ങളും അമിതമായി ഉപയോഗിക്കൽ

**വിവരണം:** ജോലികൾ പൂർത്തിയാക്കാൻ AI ഏജന്റുകൾക്ക് വിവിധ ടൂളുകളും സേവനങ്ങളും ഉപയോഗിക്കാനാകും. AI ഏജന്റ് വഴി വലിയ തോതിൽ അഭ്യർത്ഥനകൾ അയച്ച് ഈ സേവനങ്ങളെ ആക്രമിക്കാൻ ആക്രമണകാരികൾക്ക് ഈ കഴിവ് ഉപയോഗിക്കാം; ഇത് സിസ്റ്റം തകരാറുകൾക്കോ ഉയർന്ന ചെലവുകൾക്കോ കാരണമാകാം.

**പ്രതിരോധം:** ഒരു AI ഏജന്റിന് ഒരു സേവനത്തിലേക്ക് അയയ്ക്കാവുന്ന അഭ്യർത്ഥനകളുടെ എണ്ണം പരിമിതപ്പെടുത്തുന്ന നയങ്ങൾ നടപ്പിലാക്കുക. സംഭാഷണ ടേണുകളുടെയും നിങ്ങളുടെ AI ഏജന്റിലേക്കുള്ള അഭ്യർത്ഥനകളുടെയും എണ്ണം പരിമിതപ്പെടുത്തുന്നതും ഇത്തരം ആക്രമണങ്ങൾ തടയാനുള്ള മറ്റൊരു മാർഗമാണ്.

### നോളജ് ബേസ് വിഷബാധ

**വിവരണം:** ഈ തരത്തിലുള്ള ആക്രമണം AI ഏജന്റിനെ നേരിട്ട് ലക്ഷ്യമിടാതെ, അത് ഉപയോഗിക്കുന്ന നോളജ് ബേസിനെയും മറ്റ് സേവനങ്ങളെയുമാണ് ലക്ഷ്യമിടുന്നത്. ഒരു ജോലി പൂർത്തിയാക്കാൻ AI ഏജന്റ് ഉപയോഗിക്കുന്ന ഡാറ്റയോ വിവരങ്ങളോ കേടുവരുത്തുന്നത് ഇതിൽ ഉൾപ്പെടാം; ഇത് ഉപയോക്താവിന് പക്ഷപാതപരമായതോ ഉദ്ദേശിക്കാത്തതോ ആയ മറുപടികൾ നൽകാൻ ഇടയാക്കും.

**പ്രതിരോധം:** AI ഏജന്റ് അതിന്റെ വർക്ക്ഫ്ലോകളിൽ ഉപയോഗിക്കുന്ന ഡാറ്റ പതിവായി പരിശോധിക്കുക. ഇത്തരം ആക്രമണം ഒഴിവാക്കാൻ, ഈ ഡാറ്റയിലേക്കുള്ള ആക്‌സസ് സുരക്ഷിതമാണെന്നും വിശ്വസനീയരായ വ്യക്തികൾക്ക് മാത്രമേ അത് മാറ്റാനാകൂ എന്നും ഉറപ്പാക്കുക.

### ശൃംഖലാപരമായ പിശകുകൾ

**വിവരണം:** ജോലികൾ പൂർത്തിയാക്കാൻ AI ഏജന്റുകൾ വിവിധ ടൂളുകളും സേവനങ്ങളും ഉപയോഗിക്കുന്നു. ആക്രമണകാരികൾ സൃഷ്ടിക്കുന്ന പിശകുകൾ AI ഏജന്റുമായി ബന്ധിപ്പിച്ചിരിക്കുന്ന മറ്റ് സിസ്റ്റങ്ങൾ തകരാറിലാക്കുകയും, ആക്രമണം കൂടുതൽ വ്യാപകവും പ്രശ്നപരിഹാരം കൂടുതൽ പ്രയാസകരവുമാക്കുകയും ചെയ്യാം.

**പ്രതിരോധം**: ഇത് ഒഴിവാക്കാനുള്ള ഒരു മാർഗം, നേരിട്ടുള്ള സിസ്റ്റം ആക്രമണങ്ങൾ തടയുന്നതിനായി AI ഏജന്റിനെ Docker കണ്ടെയ്‌നറിൽ ജോലികൾ ചെയ്യിക്കുന്നതുപോലെ പരിമിതമായ അന്തരീക്ഷത്തിൽ പ്രവർത്തിപ്പിക്കുകയാണ്. ചില സിസ്റ്റങ്ങൾ പിശകോടെ പ്രതികരിക്കുമ്പോൾ പകരം പ്രവർത്തിക്കുന്ന സംവിധാനങ്ങളും വീണ്ടും ശ്രമിക്കാനുള്ള ലോജിക്കും സൃഷ്ടിക്കുന്നത് വലിയ സിസ്റ്റം തകരാറുകൾ തടയാനുള്ള മറ്റൊരു മാർഗമാണ്.

## മനുഷ്യന്റെ ഇടപെടൽ

വിശ്വസനീയമായ AI ഏജന്റ് സിസ്റ്റങ്ങൾ നിർമ്മിക്കാനുള്ള മറ്റൊരു ഫലപ്രദമായ മാർഗം മനുഷ്യനെ പ്രക്രിയയിൽ ഉൾപ്പെടുത്തുന്നതാണ്. പ്രവർത്തനത്തിനിടെ ഉപയോക്താക്കൾക്ക് ഏജന്റുകൾക്ക് പ്രതികരണം നൽകാനാകുന്ന ഒരു പ്രവാഹം ഇതിലൂടെ സൃഷ്ടിക്കപ്പെടുന്നു. പ്രവർത്തിക്കുന്ന പ്രക്രിയയ്ക്ക് അംഗീകാരം നൽകുകയോ അത് അവസാനിപ്പിക്കുകയോ ചെയ്യുന്നതിലൂടെ, ഉപയോക്താക്കൾ ഒരു മൾട്ടി-ഏജന്റ് സിസ്റ്റത്തിലെ ഏജന്റുകളെപ്പോലെ പ്രവർത്തിക്കുന്നു.

![പ്രക്രിയയിൽ മനുഷ്യന്റെ ഇടപെടൽ](../../../translated_images/ml/human-in-the-loop.5f0068a678f62f4f.webp)

ഈ ആശയം എങ്ങനെ നടപ്പിലാക്കാമെന്ന് കാണിക്കുന്ന Microsoft Agent Framework ഉപയോഗിച്ചുള്ള ഒരു കോഡ് സ്നിപ്പറ്റ് ഇതാ:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## ഉപസംഹാരം

വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ സൂക്ഷ്മമായ രൂപകൽപ്പനയും ശക്തമായ സുരക്ഷാ നടപടികളും തുടർച്ചയായ ആവർത്തിച്ചുള്ള മെച്ചപ്പെടുത്തലും ആവശ്യമാണ്. ചിട്ടപ്പെടുത്തിയ മെറ്റാ പ്രോംപ്റ്റിംഗ് സംവിധാനങ്ങൾ നടപ്പിലാക്കുകയും സാധ്യതയുള്ള ഭീഷണികൾ മനസ്സിലാക്കുകയും ലഘൂകരണ തന്ത്രങ്ങൾ പ്രയോഗിക്കുകയും ചെയ്യുന്നതിലൂടെ, സുരക്ഷിതവും ഫലപ്രദവുമായ AI ഏജന്റുകൾ ഡെവലപ്പർമാർക്ക് സൃഷ്ടിക്കാനാകും. കൂടാതെ, മനുഷ്യനെ പ്രക്രിയയിൽ ഉൾപ്പെടുത്തുന്ന സമീപനം ഉൾക്കൊള്ളുന്നത് അപകടസാധ്യതകൾ കുറയ്ക്കുന്നതിനൊപ്പം AI ഏജന്റുകൾ ഉപയോക്താക്കളുടെ ആവശ്യങ്ങളുമായി പൊരുത്തപ്പെട്ടുനിൽക്കുന്നുവെന്ന് ഉറപ്പാക്കുന്നു. AI തുടർന്നും വികസിക്കുമ്പോൾ, AI-അധിഷ്ഠിത സിസ്റ്റങ്ങളിൽ വിശ്വാസവും വിശ്വാസ്യതയും വളർത്തുന്നതിന് സുരക്ഷ, സ്വകാര്യത, ധാർമ്മിക പരിഗണനകൾ എന്നിവയിൽ മുൻകൈയെടുത്തുള്ള സമീപനം നിലനിർത്തുന്നത് നിർണായകമായിരിക്കും.

## കോഡ് ഉദാഹരണങ്ങൾ

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): മെറ്റാ-പ്രോംപ്റ്റ് സിസ്റ്റം-മെസേജ് ചട്ടക്കൂടിന്റെ ഘട്ടംഘട്ടമായുള്ള പ്രദർശനം.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): വിശ്വസനീയമായ ഏജന്റുകൾക്കായുള്ള പ്രവർത്തനത്തിനു മുമ്പുള്ള അംഗീകാര ഘട്ടങ്ങൾ, റിസ്‌ക് തരംതിരിക്കൽ, ഓഡിറ്റ് ലോഗിംഗ്.

### വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

ചേരുക [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) മറ്റ് പഠിതാക്കളെ കാണാനും, ഓഫീസ് അവർസുകളിൽ പങ്കെടുക്കാനും, നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും.

## അധിക വിഭവങ്ങൾ

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry-യ്ക്കായുള്ള ഉത്തരവാദിത്തമുള്ള AI</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry-യിലെ മൂല്യനിർണയവും നിരീക്ഷണശേഷിയും</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">സുരക്ഷാ സിസ്റ്റം മെസേജുകൾ</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">റിസ്‌ക് വിലയിരുത്തൽ ടെംപ്ലേറ്റ്</a>

## മുമ്പത്തെ പാഠം

[Agentic RAG](../05-agentic-rag/README.md)

## അടുത്ത പാഠം

[ആസൂത്രണ രൂപകൽപ്പനാ മാതൃക](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->