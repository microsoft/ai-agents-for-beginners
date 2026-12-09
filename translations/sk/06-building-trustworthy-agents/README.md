[![Dôveryhodní agenti AI](../../../translated_images/sk/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknutím na obrázok vyššie si pozriete video z tejto lekcie)_

# Vytváranie dôveryhodných agentov AI

## Úvod

V tejto lekcii sa budeme venovať:

- Ako vytvárať a nasadzovať bezpečných a efektívnych agentov AI
- Dôležitým bezpečnostným aspektom pri vývoji agentov AI.
- Ako pri vývoji agentov AI zachovať súkromie údajov a používateľov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Identifikovať a zmierňovať riziká pri vytváraní agentov AI.
- Zavádzať bezpečnostné opatrenia na zabezpečenie správnej správy údajov a prístupu.
- Vytvárať agentov AI, ktorí zachovávajú súkromie údajov a poskytujú kvalitnú používateľskú skúsenosť.

## Bezpečnosť

Najprv sa pozrime na vytváranie bezpečných agentických aplikácií. Bezpečnosť znamená, že agent AI funguje podľa návrhu. Ako tvorcovia agentických aplikácií máme k dispozícii metódy a nástroje na maximalizáciu bezpečnosti:

### Vytvorenie rámca systémových správ

Ak ste už niekedy vytvárali aplikáciu AI pomocou veľkých jazykových modelov (LLM), viete, aké dôležité je navrhnúť robustnú systémovú výzvu alebo systémovú správu. Tieto výzvy stanovujú meta-pravidlá, pokyny a usmernenia, podľa ktorých bude LLM komunikovať s používateľom a údajmi.

V prípade agentov AI je systémová výzva ešte dôležitejšia, pretože agenti AI budú potrebovať veľmi konkrétne pokyny na plnenie úloh, ktoré sme pre nich navrhli.

Ak chceme vytvárať škálovateľné systémové výzvy, môžeme pri vytváraní jedného alebo viacerých agentov v našej aplikácii použiť rámec systémových správ:

![Vytvorenie rámca systémových správ](../../../translated_images/sk/system-message-framework.3a97368c92d11d68.webp)

#### Krok 1: Vytvorenie meta-systémovej správy 

Meta-výzvu použije LLM na generovanie systémových výziev pre agentov, ktorých vytvoríme. Navrhneme ju ako šablónu, aby sme v prípade potreby mohli efektívne vytvoriť viacerých agentov.

Tu je príklad meta-systémovej správy, ktorú by sme zadali LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Krok 2: Vytvorenie základnej výzvy

Ďalším krokom je vytvorenie základnej výzvy, ktorá opíše agenta AI. Mali by ste uviesť rolu agenta, úlohy, ktoré bude plniť, a všetky jeho ďalšie zodpovednosti.

Tu je príklad:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Krok 3: Poskytnutie základnej systémovej správy LLM

Teraz môžeme túto systémovú správu optimalizovať tak, že ako systémovú správu poskytneme meta-systémovú správu spolu s našou základnou systémovou správou.

Výsledkom bude systémová správa, ktorá bude lepšie navrhnutá na usmerňovanie našich agentov AI:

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

Výhodou tohto rámca systémových správ je, že uľahčuje škálovanie tvorby systémových správ pre viacerých agentov a zároveň umožňuje ich postupné vylepšovanie. Systémová správa, ktorá funguje na prvýkrát pre celý váš prípad použitia, sa vyskytuje len zriedka. Možnosť vykonávať drobné úpravy a vylepšenia zmenou základnej systémovej správy a jej opätovným spustením cez systém vám umožní porovnávať a vyhodnocovať výsledky.

## Pochopenie hrozieb

Na vytváranie dôveryhodných agentov AI je dôležité rozumieť rizikám a hrozbám, ktorým čelí váš agent AI, a zmierňovať ich. Pozrime sa len na niektoré z rôznych hrozieb pre agentov AI a na to, ako sa na ne môžete lepšie pripraviť.

![Pochopenie hrozieb](../../../translated_images/sk/understanding-threats.89edeada8a97fc0f.webp)

### Úlohy a pokyny

**Opis:** Útočníci sa pokúšajú zmeniť pokyny alebo ciele agenta AI pomocou výziev alebo manipuláciou so vstupmi.

**Zmiernenie rizika**: Vykonávajte validačné kontroly a používajte vstupné filtre na odhaľovanie potenciálne nebezpečných výziev skôr, než ich agent AI spracuje. Keďže tieto útoky zvyčajne vyžadujú častú interakciu s agentom, ďalším spôsobom, ako im predísť, je obmedziť počet ťahov v konverzácii.

### Prístup ku kritickým systémom

**Opis**: Ak má agent AI prístup k systémom a službám, v ktorých sa ukladajú citlivé údaje, útočníci môžu narušiť komunikáciu medzi agentom a týmito službami. Môže ísť o priame útoky alebo nepriame pokusy získať prostredníctvom agenta informácie o týchto systémoch.

**Zmiernenie rizika**: Agenti AI by mali mať prístup k systémom iba v nevyhnutných prípadoch, aby sa predišlo týmto typom útokov. Zabezpečená by mala byť aj komunikácia medzi agentom a systémom. Ďalším spôsobom ochrany týchto informácií je zavedenie overovania totožnosti a riadenia prístupu.

### Preťaženie zdrojov a služieb

**Opis:** Agenti AI môžu na plnenie úloh pristupovať k rôznym nástrojom a službám. Útočníci môžu túto schopnosť zneužiť na útoky na tieto služby tým, že prostredníctvom agenta AI odošlú veľké množstvo požiadaviek, čo môže viesť k zlyhaniu systému alebo vysokým nákladom.

**Zmiernenie rizika:** Zaveďte zásady na obmedzenie počtu požiadaviek, ktoré môže agent AI odoslať službe. Obmedzenie počtu ťahov v konverzácii a požiadaviek odoslaných vášmu agentovi AI je ďalším spôsobom, ako predchádzať týmto typom útokov.

### Otrávenie znalostnej bázy

**Opis:** Tento typ útoku nie je zameraný priamo na agenta AI, ale na znalostnú bázu a ďalšie služby, ktoré bude agent AI používať. Môže ísť o poškodenie údajov alebo informácií, ktoré agent AI použije na splnenie úlohy, čo vedie k zaujatým alebo neúmyselným odpovediam používateľovi.

**Zmiernenie rizika:** Pravidelne overujte údaje, ktoré bude agent AI používať vo svojich pracovných postupoch. Zabezpečte, aby bol prístup k týmto údajom chránený a aby ich mohli meniť iba dôveryhodné osoby, čím predídete tomuto typu útoku.

### Reťazenie chýb

**Opis:** Agenti AI pristupujú k rôznym nástrojom a službám na plnenie úloh. Chyby spôsobené útočníkmi môžu viesť k zlyhaniu ďalších systémov, ku ktorým je agent AI pripojený, čím sa útok môže rozšíriť a bude ťažšie ho riešiť.

**Zmiernenie rizika**: Jedným zo spôsobov, ako tomu predísť, je prevádzkovať agenta AI v obmedzenom prostredí, napríklad vykonávať úlohy v kontajneri Docker, aby sa zabránilo priamym útokom na systém. Ďalším spôsobom, ako predchádzať rozsiahlejším zlyhaniam systému, je vytvoriť záložné mechanizmy a logiku opakovania, keď niektoré systémy vrátia chybu.

## Človek v slučke

Ďalším účinným spôsobom, ako vytvárať dôveryhodné systémy agentov AI, je zapojenie človeka do procesu. Vzniká tak postup, v ktorom môžu používatelia počas vykonávania poskytovať agentom spätnú väzbu. Používatelia v podstate vystupujú ako agenti v systéme s viacerými agentmi, keď schvaľujú alebo ukončujú prebiehajúci proces.

![Človek v slučke](../../../translated_images/sk/human-in-the-loop.5f0068a678f62f4f.webp)

Tu je ukážka kódu, ktorá pomocou Microsoft Agent Framework ukazuje, ako sa tento koncept implementuje:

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

Vytváranie dôveryhodných agentov AI si vyžaduje starostlivý návrh, robustné bezpečnostné opatrenia a neustále vylepšovanie. Zavedením štruktúrovaných systémov meta-výziev, pochopením potenciálnych hrozieb a uplatňovaním stratégií na zmiernenie rizík môžu vývojári vytvárať bezpečných a efektívnych agentov AI. Prístup, ktorý zapája človeka do procesu, navyše zabezpečuje, že agenti AI zostávajú v súlade s potrebami používateľov a zároveň minimalizuje riziká. S ďalším vývojom AI bude pre budovanie dôvery a spoľahlivosti systémov využívajúcich AI kľúčový proaktívny prístup k bezpečnosti, súkromiu a etickým aspektom.

## Ukážky kódu

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Podrobná ukážka rámca systémových správ s meta-výzvou.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Brány schvaľovania pred akciou, klasifikácia rizík a auditné protokolovanie pre dôveryhodných agentov.

### Máte ďalšie otázky o vytváraní dôveryhodných agentov AI?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o agentoch AI.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Zodpovedná AI pre Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Hodnotenie a pozorovateľnosť v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Bezpečnostné systémové správy</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Šablóna hodnotenia rizík</a>

## Predchádzajúca lekcia

[Agentický RAG](../05-agentic-rag/README.md)

## Nasledujúca lekcia

[Návrhový vzor plánovania](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->