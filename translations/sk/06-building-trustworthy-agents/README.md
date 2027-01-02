[![Dôveryhodní agenti AI](../../../translated_images/sk/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

# Budovanie dôveryhodných agentov AI

## Úvod

V tejto lekcii sa dozviete:

- Ako vytvárať a nasadzovať bezpečných a efektívnych agentov AI
- Dôležité bezpečnostné aspekty pri vývoji agentov AI.
- Ako pri vývoji agentov AI chrániť údaje a súkromie používateľov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Identifikovať a zmierňovať riziká pri vytváraní agentov AI.
- Zavádzať bezpečnostné opatrenia, ktoré zabezpečia správnu správu údajov a prístupov.
- Vytvárať agentov AI, ktorí chránia súkromie údajov a poskytujú kvalitný používateľský zážitok.

## Bezpečnosť

Najprv sa pozrime na vytváranie bezpečných agentových aplikácií. Bezpečnosť znamená, že agent AI funguje podľa návrhu. Ako tvorcovia agentových aplikácií máme k dispozícii metódy a nástroje na maximalizáciu bezpečnosti:

### Vytvorenie rámca systémových správ

Ak ste už niekedy vytvárali aplikáciu AI pomocou veľkých jazykových modelov (LLM), viete, aké dôležité je navrhnúť robustný systémový prompt alebo systémovú správu. Tieto prompty stanovujú metapravidlá, pokyny a usmernenia, podľa ktorých bude LLM komunikovať s používateľom a pracovať s údajmi.

Pri agentoch AI je systémový prompt ešte dôležitejší, pretože agenti AI budú potrebovať veľmi konkrétne pokyny na vykonávanie úloh, ktoré sme pre nich navrhli.

Ak chceme vytvárať škálovateľné systémové prompty, môžeme na tvorbu jedného alebo viacerých agentov v našej aplikácii použiť rámec systémových správ:

![Vytvorenie rámca systémových správ](../../../translated_images/sk/system-message-framework.3a97368c92d11d68.webp)

#### Krok 1: Vytvorenie metasystémovej správy 

Metaprompt použije LLM na vytvorenie systémových promptov pre agentov, ktorých vytvoríme. Navrhneme ho ako šablónu, aby sme v prípade potreby mohli efektívne vytvárať viacerých agentov.

Tu je príklad metasystémovej správy, ktorú by sme zadali LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Krok 2: Vytvorenie základného promptu

Ďalším krokom je vytvorenie základného promptu, ktorý opíše agenta AI. Mali by ste uviesť jeho rolu, úlohy, ktoré bude vykonávať, a všetky ďalšie povinnosti.

Tu je príklad:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Krok 3: Zadanie základnej systémovej správy LLM

Teraz môžeme túto systémovú správu optimalizovať tak, že ako systémovú správu zadáme metasystémovú správu a k nej pridáme našu základnú systémovú správu.

Výsledkom bude systémová správa, ktorá lepšie usmerňuje našich agentov AI:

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

#### Krok 4: Opakovanie a vylepšovanie

Výhodou tohto rámca systémových správ je, že uľahčuje škálovateľnú tvorbu systémových správ pre viacerých agentov a zároveň umožňuje postupne ich vylepšovať. Je zriedkavé, aby systémová správa fungovala pre celý váš prípad použitia hneď na prvýkrát. Možnosť vykonávať malé úpravy a vylepšenia základnej systémovej správy a znova ju spracovať v systéme vám umožní porovnávať a vyhodnocovať výsledky.

## Pochopenie hrozieb

Ak chceme vytvárať dôveryhodných agentov AI, je dôležité porozumieť rizikám a hrozbám, ktorým čelí váš agent AI, a zmierňovať ich. Pozrime sa len na niektoré z rôznych hrozieb pre agentov AI a na to, ako sa na ne lepšie pripraviť.

![Pochopenie hrozieb](../../../translated_images/sk/understanding-threats.89edeada8a97fc0f.webp)

### Úloha a pokyny

**Opis:** Útočníci sa pokúšajú zmeniť pokyny alebo ciele agenta AI prostredníctvom promptov alebo manipuláciou so vstupmi.

**Zmiernenie rizika**: Pred spracovaním vykonajte kontroly a filtrujte vstupy, aby ste zachytili potenciálne nebezpečné prompty. Keďže tieto útoky zvyčajne vyžadujú častú interakciu s agentom, ďalším spôsobom, ako im predchádzať, je obmedziť počet ťahov v konverzácii.

### Prístup ku kritickým systémom

**Opis**: Ak má agent AI prístup k systémom a službám, ktoré ukladajú citlivé údaje, útočníci môžu narušiť komunikáciu medzi agentom a týmito službami. Môže ísť o priame útoky alebo nepriame pokusy získať prostredníctvom agenta informácie o týchto systémoch.

**Zmiernenie rizika**: Agenti AI by mali mať prístup k systémom iba v nevyhnutnom rozsahu, aby sa takýmto útokom predišlo. Komunikácia medzi agentom a systémom by mala byť tiež zabezpečená. Ďalším spôsobom ochrany týchto informácií je zavedenie overovania a riadenia prístupu.

### Preťaženie zdrojov a služieb

**Opis:** Agenti AI môžu na vykonávanie úloh pristupovať k rôznym nástrojom a službám. Útočníci môžu túto schopnosť zneužiť a posielať prostredníctvom agenta AI veľké množstvo požiadaviek na tieto služby, čo môže viesť k zlyhaniu systémov alebo vysokým nákladom.

**Zmiernenie rizika:** Zaveďte zásady obmedzujúce počet požiadaviek, ktoré môže agent AI odoslať službe. Ďalším spôsobom, ako predchádzať takýmto útokom, je obmedziť počet ťahov konverzácie a požiadaviek odosielaných agentovi AI.

### Otrávenie znalostnej bázy

**Opis:** Tento typ útoku nie je zameraný priamo na agenta AI, ale na znalostnú bázu a ďalšie služby, ktoré agent AI využíva. Môže ísť o poškodenie údajov alebo informácií, ktoré agent AI používa na vykonanie úlohy, čo vedie k zaujatým alebo nechceným odpovediam používateľovi.

**Zmiernenie rizika:** Pravidelne overujte údaje, ktoré agent AI používa vo svojich pracovných postupoch. Zabezpečte, aby bol prístup k týmto údajom chránený a aby ich mohli meniť iba dôveryhodné osoby. Tak predídete tomuto typu útoku.

### Kaskádové chyby

**Opis:** Agenti AI používajú na vykonávanie úloh rôzne nástroje a služby. Chyby spôsobené útočníkmi môžu viesť k zlyhaniu ďalších systémov, ku ktorým je agent AI pripojený, čím sa útok môže rozšíriť a jeho riešenie môže byť náročnejšie.

**Zmiernenie rizika**: Jedným zo spôsobov, ako tomu predísť, je prevádzkovať agenta AI v obmedzenom prostredí, napríklad vykonávať úlohy v kontajneri Docker, a zabrániť tak priamym útokom na systém. Rozsiahlejším zlyhaniam systému možno predchádzať aj vytvorením záložných mechanizmov a logiky opakovania pokusov pre prípady, keď niektoré systémy vrátia chybu.

## Človek v procese

Ďalším účinným spôsobom, ako vytvárať dôveryhodné systémy agentov AI, je zapojiť do procesu človeka. Vznikne tak postup, v ktorom môžu používatelia počas behu poskytovať agentom spätnú väzbu. Používatelia v podstate zastávajú úlohu agentov v systéme s viacerými agentmi a môžu schváliť alebo ukončiť prebiehajúci proces.

![Človek v procese](../../../translated_images/sk/human-in-the-loop.5f0068a678f62f4f.webp)

Tu je ukážka kódu, ktorá pomocou Microsoft Agent Framework znázorňuje implementáciu tohto konceptu:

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

## Záver

Budovanie dôveryhodných agentov AI si vyžaduje dôkladný návrh, robustné bezpečnostné opatrenia a neustále vylepšovanie. Zavedením štruktúrovaných systémov metapromptov, pochopením potenciálnych hrozieb a uplatňovaním stratégií na ich zmierňovanie môžu vývojári vytvárať bezpečných a efektívnych agentov AI. Zapojenie človeka do procesu navyše pomáha zabezpečiť, aby agenti AI zodpovedali potrebám používateľov a zároveň minimalizovali riziká. S ďalším vývojom AI bude na budovanie dôvery a spoľahlivosti systémov využívajúcich AI kľúčový proaktívny prístup k bezpečnosti, súkromiu a etickým otázkam.

## Ukážky kódu

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Podrobná ukážka rámca systémových správ s metapromptom.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Schvaľovanie pred vykonaním akcií, kategorizácia podľa úrovne rizika a zaznamenávanie auditov pre dôveryhodných agentov.

### Máte ďalšie otázky o budovaní dôveryhodných agentov AI?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na svoje otázky o agentoch AI.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Zodpovedná AI pre Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vyhodnocovanie a pozorovateľnosť v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Systémové správy pre bezpečnosť</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Šablóna hodnotenia rizík</a>

## Predchádzajúca lekcia

[Agentic RAG](../05-agentic-rag/README.md)

## Nasledujúca lekcia

[Návrhový vzor plánovania](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->