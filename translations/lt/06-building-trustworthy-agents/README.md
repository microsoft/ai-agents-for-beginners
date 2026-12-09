[![Patikimi DI agentai](../../../translated_images/lt/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Patikimų DI agentų kūrimas

## Įvadas

Šioje pamokoje aptarsime:

- Kaip kurti ir diegti saugius bei veiksmingus DI agentus
- Svarbius saugumo aspektus kuriant DI agentus.
- Kaip užtikrinti duomenų ir naudotojų privatumą kuriant DI agentus.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Nustatyti ir mažinti riziką kuriant DI agentus.
- Įgyvendinti saugumo priemones, užtikrinančias tinkamą duomenų ir prieigos valdymą.
- Kurti DI agentus, kurie užtikrina duomenų privatumą ir kokybišką naudotojo patirtį.

## Saugumas

Pirmiausia panagrinėkime, kaip kurti saugias agentines programas. Saugumas reiškia, kad DI agentas veikia taip, kaip numatyta. Kurdami agentines programas, galime pasitelkti metodus ir įrankius saugumui maksimaliai padidinti:

### Sistemos pranešimų sistemos kūrimas

Jei kada nors kūrėte DI programą naudodami didelius kalbos modelius (LLM), žinote, kaip svarbu sukurti patikimą sistemos raginimą arba sistemos pranešimą. Šie raginimai nustato meta taisykles, instrukcijas ir gaires, pagal kurias LLM sąveikauja su naudotoju ir duomenimis.

DI agentams sistemos raginimas dar svarbesnis, nes jiems reikės labai konkrečių instrukcijų, kad galėtų atlikti jiems numatytas užduotis.

Norėdami kurti keičiamo masto sistemos raginimus, savo programoje vienam ar keliems agentams galime naudoti sistemos pranešimų kūrimo sistemą:

![Sistemos pranešimų sistemos kūrimas](../../../translated_images/lt/system-message-framework.3a97368c92d11d68.webp)

#### 1 veiksmas: sukurkite meta sistemos pranešimą 

Meta raginimą LLM naudos mūsų kuriamų agentų sistemos raginimams sugeneruoti. Jį kuriame kaip šabloną, kad prireikus galėtume efektyviai sukurti kelis agentus.

Štai meta sistemos pranešimo, kurį pateiktume LLM, pavyzdys:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2 veiksmas: sukurkite pagrindinį raginimą

Kitas žingsnis – sukurti pagrindinį raginimą DI agentui apibūdinti. Turėtumėte nurodyti agento vaidmenį, užduotis, kurias jis atliks, ir kitas jo atsakomybes.

Štai pavyzdys:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3 veiksmas: pateikite LLM pagrindinį sistemos pranešimą

Dabar galime optimizuoti šį sistemos pranešimą pateikdami meta sistemos pranešimą kaip sistemos pranešimą ir pridėdami savo pagrindinį sistemos pranešimą.

Taip gausime sistemos pranešimą, geriau pritaikytą mūsų DI agentams valdyti:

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

#### 4 veiksmas: kartokite ir tobulinkite

Ši sistemos pranešimų kūrimo sistema leidžia lengviau kurti sistemos pranešimus keliems agentams ir laikui bėgant juos tobulinti. Retai pasitaiko, kad sistemos pranešimas iš pirmo karto tiktų visam jūsų naudojimo atvejui. Galimybė atlikti nedidelius pakeitimus ir patobulinimus redaguojant pagrindinį sistemos pranešimą ir paleidžiant jį per sistemą leis palyginti ir įvertinti rezultatus.

## Grėsmių supratimas

Norint kurti patikimus DI agentus, svarbu suprasti ir mažinti riziką bei grėsmes, kylančias jūsų DI agentui. Aptarkime tik kai kurias iš įvairių DI agentams kylančių grėsmių ir kaip galite geriau joms pasiruošti.

![Grėsmių supratimas](../../../translated_images/lt/understanding-threats.89edeada8a97fc0f.webp)

### Užduotys ir instrukcijos

**Aprašymas:** užpuolikai bando pakeisti DI agento instrukcijas arba tikslus, pateikdami raginimus ar manipuliuodami įvestimis.

**Rizikos mažinimas**: atlikite patikros veiksmus ir filtruokite įvestis, kad aptiktumėte potencialiai pavojingus raginimus prieš juos apdorojant DI agentui. Kadangi šiems išpuoliams paprastai reikia dažnai sąveikauti su agentu, dar vienas būdas jų išvengti – apriboti pokalbio ėjimų skaičių.

### Prieiga prie svarbių sistemų

**Aprašymas**: jei DI agentas turi prieigą prie sistemų ir paslaugų, kuriose saugomi slapti duomenys, užpuolikai gali pažeisti ryšį tarp agento ir šių paslaugų. Tai gali būti tiesioginiai išpuoliai arba netiesioginiai bandymai per agentą gauti informacijos apie šias sistemas.

**Rizikos mažinimas**: siekiant išvengti tokių išpuolių, DI agentams prieiga prie sistemų turėtų būti suteikiama tik tada, kai jos reikia. Ryšys tarp agento ir sistemos taip pat turėtų būti saugus. Dar vienas būdas apsaugoti šią informaciją – įdiegti autentifikavimą ir prieigos kontrolę.

### Išteklių ir paslaugų perkrova

**Aprašymas:** DI agentai gali naudotis įvairiais įrankiais ir paslaugomis užduotims atlikti. Užpuolikai gali pasinaudoti šia galimybe ir atakuoti šias paslaugas, siųsdami per DI agentą daug užklausų, dėl kurių gali sutrikti sistemos veikimas arba išaugti išlaidos.

**Rizikos mažinimas:** nustatykite strategijas, ribojančias užklausų, kurias DI agentas gali siųsti paslaugai, skaičių. Dar vienas būdas išvengti tokių išpuolių – apriboti pokalbio ėjimų ir užklausų jūsų DI agentui skaičių.

### Žinių bazės užnuodijimas

**Aprašymas:** šio tipo išpuolis nukreiptas ne tiesiogiai į DI agentą, o į žinių bazę ir kitas paslaugas, kuriomis naudosis DI agentas. Tai gali reikšti duomenų ar informacijos, kuriuos DI agentas naudos užduočiai atlikti, sugadinimą, dėl kurio naudotojui gali būti pateikti šališki arba nenumatyti atsakymai.

**Rizikos mažinimas:** reguliariai tikrinkite duomenis, kuriuos DI agentas naudos savo darbo eigose. Užtikrinkite, kad prieiga prie šių duomenų būtų apsaugota ir juos keistų tik patikimi asmenys, kad būtų išvengta tokio tipo išpuolių.

### Kaskadinės klaidos

**Aprašymas:** DI agentai užduotims atlikti naudoja įvairius įrankius ir paslaugas. Užpuolikų sukeltos klaidos gali sutrikdyti kitų sistemų, prie kurių prijungtas DI agentas, veikimą, todėl išpuolis gali išplisti plačiau ir jį gali būti sunkiau pašalinti.

**Rizikos mažinimas**: vienas iš būdų to išvengti – vykdyti DI agentą ribotoje aplinkoje, pavyzdžiui, atlikti užduotis „Docker“ konteineryje, kad būtų išvengta tiesioginių sistemos išpuolių. Atsarginių mechanizmų ir pakartotinio bandymo logikos kūrimas tais atvejais, kai tam tikros sistemos pateikia klaidą, yra dar vienas būdas išvengti didesnių sistemos sutrikimų.

## Žmogaus įtraukimas į procesą

Kitas veiksmingas būdas kurti patikimas DI agentų sistemas – įtraukti žmogų į procesą. Taip sukuriama eiga, kurioje naudotojai gali pateikti agentams atsiliepimus jiems veikiant. Naudotojai iš esmės veikia kaip agentai kelių agentų sistemoje: jie gali patvirtinti vykdomą procesą arba jį nutraukti.

![Žmogaus įtraukimas į procesą](../../../translated_images/lt/human-in-the-loop.5f0068a678f62f4f.webp)

Štai kodo fragmentas, kuriame naudojama „Microsoft Agent Framework“ ir parodoma, kaip įgyvendinama ši koncepcija:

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

## Išvada

Patikimiems DI agentams kurti reikia kruopštaus projektavimo, patikimų saugumo priemonių ir nuolatinio tobulinimo. Įgyvendindami struktūruotas meta raginimų sistemas, suprasdami galimas grėsmes ir taikydami rizikos mažinimo strategijas, kūrėjai gali kurti saugius ir veiksmingus DI agentus. Be to, įtraukus žmogų į procesą užtikrinama, kad DI agentai atitiktų naudotojų poreikius ir kartu būtų kuo labiau sumažinta rizika. DI toliau tobulėjant, aktyvus dėmesys saugumui, privatumui ir etiniams aspektams bus itin svarbus siekiant stiprinti DI pagrįstų sistemų patikimumą.

## Kodo pavyzdžiai

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Meta raginimų ir sistemos pranešimų sistemos nuoseklus demonstravimas.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Veiksmų patvirtinimo užkardos, rizikos kategorijos ir patikimų agentų audito žurnalai.

### Turite daugiau klausimų apie patikimų DI agentų kūrimą?

Prisijunkite prie [„Microsoft Foundry“ „Discord“](https://discord.com/invite/ATgtXmAS5D), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose ir gaukite atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Atsakingas DI „Microsoft Foundry“</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vertinimas ir stebimumas „Microsoft Foundry“</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Saugumo sistemos pranešimai</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Rizikos vertinimo šablonas</a>

## Ankstesnė pamoka

[Agentinis RAG](../05-agentic-rag/README.md)

## Kita pamoka

[Planavimo projektavimo šablonas](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->