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
- Įdiegti saugumo priemones, kad duomenys ir prieiga būtų tinkamai valdomi.
- Kurti DI agentus, kurie užtikrina duomenų privatumą ir kokybišką naudotojo patirtį.

## Saugumas

Pirmiausia panagrinėkime, kaip kurti saugias agentines programas. Saugumas reiškia, kad DI agentas veikia taip, kaip numatyta. Kurdami agentines programas, galime taikyti metodus ir įrankius saugumui maksimaliai padidinti:

### Sisteminio pranešimo struktūros kūrimas

Jei kada nors kūrėte DI programą naudodami didžiuosius kalbos modelius (LLM), žinote, kaip svarbu sukurti patikimą sistemos raginimą arba sisteminį pranešimą. Šie raginimai nustato metataisykles, instrukcijas ir gaires, pagal kurias LLM sąveikaus su naudotoju ir duomenimis.

DI agentams sistemos raginimas dar svarbesnis, nes jiems reikės labai konkrečių instrukcijų, kad atliktų jiems numatytas užduotis.

Norėdami kurti keičiamo mastelio sistemos raginimus, galime naudoti sisteminių pranešimų struktūrą, skirtą vienam ar keliems programos agentams kurti:

![Sisteminio pranešimo struktūros kūrimas](../../../translated_images/lt/system-message-framework.3a97368c92d11d68.webp)

#### 1 žingsnis: sukurkite metalygio sistemos pranešimą 

Metaraginimą LLM naudos mūsų kuriamų agentų sistemos raginimams generuoti. Sukuriame jį kaip šabloną, kad prireikus galėtume veiksmingai sukurti kelis agentus.

Štai metalygio sisteminio pranešimo, kurį pateiktume LLM, pavyzdys:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2 žingsnis: sukurkite pagrindinį raginimą

Kitas žingsnis – sukurti pagrindinį raginimą, kuriame aprašomas DI agentas. Nurodykite agento vaidmenį, jo atliekamas užduotis ir visas kitas jo atsakomybes.

Štai pavyzdys:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3 žingsnis: pateikite LLM pagrindinį sistemos pranešimą

Dabar galime optimizuoti šį sistemos pranešimą, kaip sistemos pranešimą pateikdami metalygio sistemos pranešimą ir mūsų pagrindinį sistemos pranešimą.

Taip gausime sistemos pranešimą, kuris geriau padės valdyti mūsų DI agentus:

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

#### 4 žingsnis: kartokite ir tobulinkite

Šios sisteminių pranešimų struktūros pranašumas – galimybė lengviau kurti sisteminius pranešimus keliems agentams ir ilgainiui juos tobulinti. Retai pasitaiko, kad sistemos pranešimas iš pirmo karto tiktų visam jūsų naudojimo atvejui. Galimybė atlikti nedidelius pakeitimus ir patobulinimus keičiant pagrindinį sistemos pranešimą ir išbandant jį sistemoje leis palyginti ir įvertinti rezultatus.

## Grėsmių supratimas

Norint kurti patikimus DI agentus, svarbu suprasti ir mažinti jiems kylančią riziką bei grėsmes. Apžvelkime tik keletą skirtingų grėsmių DI agentams ir tai, kaip galite geriau joms pasiruošti.

![Grėsmių supratimas](../../../translated_images/lt/understanding-threats.89edeada8a97fc0f.webp)

### Užduotys ir instrukcijos

**Aprašymas:** Užpuolikai bando pakeisti DI agento instrukcijas arba tikslus naudodami raginimus ar manipuliuodami įvestimis.

**Rizikos mažinimas**: Prieš apdorodami raginimus, atlikite patikras ir filtruokite įvestis, kad aptiktumėte galimai pavojingus raginimus. Kadangi tokioms atakoms paprastai reikia dažnai sąveikauti su agentu, dar vienas būdas jų išvengti – apriboti pokalbio ėjimų skaičių.

### Prieiga prie svarbių sistemų

**Aprašymas**: Jei DI agentas turi prieigą prie sistemų ir paslaugų, kuriose saugomi slapti duomenys, užpuolikai gali pažeisti ryšį tarp agento ir šių paslaugų. Tai gali būti tiesioginės atakos arba netiesioginiai bandymai per agentą gauti informacijos apie šias sistemas.

**Rizikos mažinimas**: Kad būtų išvengta tokių atakų, DI agentams prieiga prie sistemų turėtų būti suteikiama tik tada, kai jos reikia. Taip pat turėtų būti užtikrintas saugus ryšys tarp agento ir sistemos. Šią informaciją apsaugoti padeda ir autentifikavimo bei prieigos kontrolės įdiegimas.

### Išteklių ir paslaugų perkrova

**Aprašymas:** DI agentai gali naudotis įvairiais įrankiais ir paslaugomis, kad atliktų užduotis. Užpuolikai gali išnaudoti šią galimybę ir atakuoti šias paslaugas, siųsdami daug užklausų per DI agentą, todėl sistemos gali sutrikti arba išaugti išlaidos.

**Rizikos mažinimas:** Įdiekite strategijas, ribojančias DI agento galimų siųsti užklausų paslaugai skaičių. Dar vienas būdas išvengti tokių atakų – apriboti pokalbio ėjimų skaičių ir užklausas, kurias gali pateikti jūsų DI agentas.

### Žinių bazės užteršimas

**Aprašymas:** Šio tipo ataka nukreipta ne tiesiai į DI agentą, o į žinių bazę ir kitas paslaugas, kuriomis naudosis DI agentas. Ji gali apimti duomenų ar informacijos, kurią DI agentas naudos užduočiai atlikti, sugadinimą, dėl kurio naudotojui gali būti pateikiami šališki arba nenumatyti atsakymai.

**Rizikos mažinimas:** Reguliariai tikrinkite duomenis, kuriuos DI agentas naudos savo darbo eigoje. Užtikrinkite, kad prieiga prie šių duomenų būtų saugi ir juos keisti galėtų tik patikimi asmenys, taip išvengsite tokio tipo atakų.

### Grandininės klaidos

**Aprašymas:** DI agentai naudoja įvairius įrankius ir paslaugas užduotims atlikti. Užpuolikų sukeltos klaidos gali sutrikdyti kitas sistemas, su kuriomis susietas DI agentas, todėl ataka gali išplisti plačiau ir ją bus sunkiau diagnozuoti.

**Rizikos mažinimas**: Vienas iš būdų to išvengti – leisti DI agentui veikti ribotoje aplinkoje, pavyzdžiui, atlikti užduotis Docker konteineryje, kad būtų užkirstas kelias tiesioginėms atakoms prieš sistemą. Dar vienas būdas išvengti didesnių sistemos sutrikimų – sukurti atsarginius veikimo mechanizmus ir pakartotinio bandymo logiką, kai tam tikros sistemos pateikia klaidą.

## Žmogaus įtraukimas į ciklą

Kitas veiksmingas būdas kurti patikimas DI agentų sistemas – įtraukti žmogų į ciklą. Taip sukuriama eiga, kurioje naudotojai gali vykdymo metu teikti agentams grįžtamąjį ryšį. Iš esmės naudotojai veikia kaip agentai kelių agentų sistemoje, patvirtindami vykdomą procesą arba jį nutraukdami.

![Žmogus cikle](../../../translated_images/lt/human-in-the-loop.5f0068a678f62f4f.webp)

Štai kodo fragmentas, kuriame naudojant Microsoft Agent Framework parodoma, kaip ši koncepcija įgyvendinama:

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

Norint kurti patikimus DI agentus, reikia kruopštaus projektavimo, patikimų saugumo priemonių ir nuolatinio tobulinimo. Įdiegę struktūruotas metaraginimų sistemas, supratę galimas grėsmes ir taikydami rizikos mažinimo strategijas, kūrėjai gali sukurti saugius ir veiksmingus DI agentus. Be to, žmogaus įtraukimas į ciklą padeda užtikrinti, kad DI agentai atitiktų naudotojų poreikius ir kartu sumažintų riziką. DI toliau tobulėjant, aktyvus požiūris į saugumą, privatumą ir etikos aspektus bus itin svarbus siekiant užtikrinti DI sistemų patikimumą ir kelti pasitikėjimą jomis.

## Kodo pavyzdžiai

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Nuoseklus metaraginimų sistemos pranešimų struktūros demonstravimas.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Veiksmų patvirtinimo užkardos, rizikos lygiai ir audito žurnalai patikimiems agentams.

### Turite daugiau klausimų apie patikimų DI agentų kūrimą?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) susitikite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandomis ir gaukite atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Atsakingasis DI platformoje Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vertinimas ir stebimumas platformoje Microsoft Foundry</a>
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