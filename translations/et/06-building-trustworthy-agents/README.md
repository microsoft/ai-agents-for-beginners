[![Usaldusväärsed tehisintellekti agendid](../../../translated_images/et/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot)_

# Usaldusväärsete tehisintellekti agentide loomine

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

- Kuidas luua ja juurutada ohutuid ning tõhusaid tehisintellekti agente
- Olulised turvalisusega seotud kaalutlused tehisintellekti agentide arendamisel.
- Kuidas tagada tehisintellekti agentide arendamisel andmete ja kasutajate privaatsus.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Tehisintellekti agentide loomisel riske tuvastada ja maandada.
- Rakendada turvameetmeid, et tagada andmete ja juurdepääsu nõuetekohane haldamine.
- Luua tehisintellekti agente, mis kaitsevad andmete privaatsust ja pakuvad kvaliteetset kasutuskogemust.

## Ohutus

Vaatame kõigepealt, kuidas luua ohutuid agendipõhiseid rakendusi. Ohutus tähendab, et tehisintellekti agent toimib nii, nagu kavandatud. Agendipõhiste rakenduste loojatena saame ohutuse maksimeerimiseks kasutada mitmesuguseid meetodeid ja tööriistu:

### Süsteemisõnumi raamistiku loomine

Kui olete kunagi loonud tehisintellekti rakenduse, kasutades suuri keelemudeleid (LLM-e), siis teate, kui oluline on kujundada töökindel süsteemiviip või süsteemisõnum. Need viibad määratlevad metareeglid, juhised ja põhimõtted, mille järgi LLM kasutaja ja andmetega suhtleb.

Tehisintellekti agentide puhul on süsteemiviip veelgi olulisem, sest agentidele tuleb anda väga konkreetsed juhised nende jaoks kavandatud ülesannete täitmiseks.

Skaleeritavate süsteemiviipade loomiseks saame oma rakenduses ühe või mitme agendi jaoks kasutada süsteemisõnumi raamistikku:

![Süsteemisõnumi raamistiku loomine](../../../translated_images/et/system-message-framework.3a97368c92d11d68.webp)

#### 1. samm: metasüsteemisõnumi loomine 

Metaviipa kasutab LLM agentidele loodavate süsteemiviipade genereerimiseks. Kujundame selle mallina, et saaksime vajaduse korral hõlpsalt luua mitu agenti.

Siin on näide metasüsteemisõnumist, mille annaksime LLM-ile:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. samm: lihtsa viiba loomine

Järgmisena tuleb luua lihtne viip, mis kirjeldab tehisintellekti agenti. Lisage agendi roll, ülesanded, mida agent täidab, ja muud kohustused.

Siin on näide:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. samm: lihtsa süsteemisõnumi andmine LLM-ile

Nüüd saame seda süsteemisõnumit täiustada, määrates metasüsteemisõnumi süsteemisõnumiks ning lisades oma lihtsa süsteemisõnumi.

Nii saame süsteemisõnumi, mis juhendab meie tehisintellekti agente paremini:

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

#### 4. samm: kordamine ja täiustamine

Selle süsteemisõnumi raamistiku eelis on see, et nii on lihtsam luua süsteemisõnumeid mitmele agendile ning neid aja jooksul täiustada. Harva juhtub, et süsteemisõnum töötab esimesel korral kõigi teie kasutusjuhtude puhul. Võimalus teha väikseid muudatusi ja täiustusi, muutes lihtsat süsteemisõnumit ja lastes selle süsteemist läbi, võimaldab teil tulemusi võrrelda ja hinnata.

## Ohtude mõistmine

Usaldusväärsete tehisintellekti agentide loomiseks on oluline mõista ja maandada nendega seotud riske ja ohte. Vaatleme vaid mõnda tehisintellekti agente ähvardavat ohtu ning seda, kuidas nende jaoks paremini plaane teha ja valmistuda.

![Ohtude mõistmine](../../../translated_images/et/understanding-threats.89edeada8a97fc0f.webp)

### Ülesanded ja juhised

**Kirjeldus:** Ründajad püüavad viipade või sisendite manipuleerimise kaudu muuta tehisintellekti agendi juhiseid või eesmärke.

**Maandamine**: Kasutage valideerimiskontrolle ja sisendfiltreid, et tuvastada potentsiaalselt ohtlikud viibad enne, kui tehisintellekti agent neid töötleb. Kuna sellised ründed nõuavad tavaliselt agendiga sagedast suhtlust, aitab nende ärahoidmisele kaasa ka vestlusvoorude arvu piiramine.

### Juurdepääs kriitilistele süsteemidele

**Kirjeldus**: Kui tehisintellekti agendil on juurdepääs tundlikke andmeid talletavatele süsteemidele ja teenustele, saavad ründajad ohustada agendi ja nende teenuste vahelist sidet. Ründed võivad olla otsesed või kaudsed katsed hankida agendi kaudu teavet nende süsteemide kohta.

**Maandamine**: Seda tüüpi rünnete vältimiseks peaks tehisintellekti agent pääsema süsteemidele ligi ainult vajaduse korral. Samuti peab agendi ja süsteemi vaheline side olema turvaline. Teabe kaitsmiseks saab rakendada ka autentimist ja juurdepääsu kontrolli.

### Ressursside ja teenuste ülekoormamine

**Kirjeldus:** Tehisintellekti agendid saavad ülesannete täitmiseks kasutada mitmesuguseid tööriistu ja teenuseid. Ründajad võivad neid teenuseid ära kasutada, saates tehisintellekti agendi kaudu hulgaliselt päringuid, mis võib põhjustada süsteemitõrkeid või suuri kulusid.

**Maandamine:** Rakendage eeskirju, mis piiravad tehisintellekti agendi teenusele tehtavate päringute arvu. Seda tüüpi rünnete ärahoidmiseks saab piirata ka vestlusvoorude ja tehisintellekti agendile esitatavate päringute arvu.

### Teadmistebaasi mürgitamine

**Kirjeldus:** Seda tüüpi rünne ei sihi otseselt tehisintellekti agenti, vaid selle teadmistebaasi ja muid teenuseid, mida agent kasutab. Rünne võib hõlmata andmete või teabe rikkumist, mida tehisintellekti agent ülesande täitmiseks kasutab, ning põhjustada kasutajale kallutatud või soovimatuid vastuseid.

**Maandamine:** Kontrollige regulaarselt andmeid, mida tehisintellekti agent oma töövoogudes kasutab. Veenduge, et juurdepääs neile andmetele oleks turvaline ja et neid saaks muuta ainult usaldusväärne isik, et seda tüüpi rünnet vältida.

### Ahelvead

**Kirjeldus:** Tehisintellekti agendid kasutavad ülesannete täitmiseks mitmesuguseid tööriistu ja teenuseid. Ründajate põhjustatud vead võivad tõrkeid tekitada ka teistes süsteemides, millega tehisintellekti agent on ühendatud, mistõttu rünne võib levida laiemalt ja selle põhjust on raskem välja selgitada.

**Maandamine**: Üks võimalus selle vältimiseks on piirata tehisintellekti agendi töökeskkonda, näiteks lasta tal ülesandeid täita Dockeri konteineris, et vältida otseseid ründeid süsteemidele. Suuremate süsteemitõrgete vältimiseks võib luua ka varumehhanismid ja korduskatsete loogika olukordadeks, kus teatud süsteemid annavad veateate.

## Inimese kaasamine töövoogu

Veel üks tõhus viis usaldusväärsete tehisintellekti agendisüsteemide loomiseks on inimese kaasamine töövoogu. Nii saavad kasutajad agentidele töö käigus tagasisidet anda. Kasutajad tegutsevad sisuliselt mitmeagendilises süsteemis agentidena, andes käimasolevale protsessile heakskiidu või selle peatades.

![Inimese kaasamine töövoogu](../../../translated_images/et/human-in-the-loop.5f0068a678f62f4f.webp)

Siin on koodinäide, mis näitab, kuidas seda põhimõtet Microsoft Agent Frameworki abil rakendada:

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

## Kokkuvõte

Usaldusväärsete tehisintellekti agentide loomine nõuab hoolikat kavandamist, tugevaid turvameetmeid ja pidevat täiustamist. Struktureeritud metaviipade süsteemide rakendamise, võimalike ohtude mõistmise ja maandamisstrateegiate kasutamise abil saavad arendajad luua tehisintellekti agente, mis on nii ohutud kui ka tõhusad. Lisaks aitab inimese kaasamine töövoogu tagada, et tehisintellekti agendid vastavad kasutajate vajadustele ja riskid on minimeeritud. Tehisintellekti arenedes on turvalisusele, privaatsusele ja eetilistele kaalutlustele ennetavalt tähelepanu pööramine tehisintellektil põhinevate süsteemide usaldusväärsuse ja töökindluse tagamisel võtmetähtsusega.

## Koodinäited

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Metaviiba ja süsteemisõnumi raamistiku samm-sammuline tutvustus.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Tegevuseelsed heakskiiduväravad, riskitasemed ja auditilogimine usaldusväärsete agentide jaoks.

### Kas teil on usaldusväärsete tehisintellekti agentide loomise kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agente puudutavatele küsimustele.

## Lisaressursid

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry vastutustundlik tehisintellekt</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Hindamine ja jälgitavus Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Ohutuse süsteemisõnumid</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Riskihindamise mall</a>

## Eelmine õppetund

[Agendipõhine RAG](../05-agentic-rag/README.md)

## Järgmine õppetund

[Planeerimise kujundusmuster](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->