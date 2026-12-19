[![Důvěryhodní agenti AI](../../../translated_images/cs/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

# Budování důvěryhodných agentů AI

## Úvod

V této lekci se zaměříme na:

- Jak vytvářet a nasazovat bezpečné a efektivní agenty AI
- Důležitá bezpečnostní hlediska při vývoji agentů AI.
- Jak při vývoji agentů AI chránit data a soukromí uživatelů.

## Cíle výuky

Po absolvování této lekce budete vědět, jak:

- Identifikovat a zmírňovat rizika při vytváření agentů AI.
- Zavádět bezpečnostní opatření, která zajistí správu dat a přístupů.
- Vytvářet agenty AI, kteří chrání soukromí dat a poskytují kvalitní uživatelské prostředí.

## Bezpečnost

Nejprve se podívejme na vytváření bezpečných agentových aplikací. Bezpečnost znamená, že agent AI funguje podle návrhu. Jako tvůrci agentových aplikací máme k dispozici metody a nástroje, které nám umožňují maximalizovat bezpečnost:

### Vytvoření rámce systémových zpráv

Pokud jste někdy vytvářeli aplikaci AI pomocí velkých jazykových modelů (LLM), víte, jak důležité je navrhnout robustní systémový prompt neboli systémovou zprávu. Tyto prompty stanovují metapravidla, pokyny a zásady, jimiž se LLM řídí při interakci s uživatelem a daty.

U agentů AI je systémový prompt ještě důležitější, protože agenti AI potřebují velmi konkrétní pokyny k dokončení úloh, které jsme pro ně navrhli.

Chceme-li vytvářet škálovatelné systémové prompty, můžeme při vytváření jednoho či více agentů v naší aplikaci použít rámec systémových zpráv:

![Vytvoření rámce systémových zpráv](../../../translated_images/cs/system-message-framework.3a97368c92d11d68.webp)

#### Krok 1: Vytvořte metasystémovou zprávu 

Metaprompt použije LLM k vytvoření systémových promptů pro agenty, které vytváříme. Navrhneme jej jako šablonu, abychom v případě potřeby mohli efektivně vytvářet více agentů.

Zde je příklad metasystémové zprávy, kterou bychom předali LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Krok 2: Vytvořte základní prompt

Dalším krokem je vytvoření základního promptu, který popisuje agenta AI. Měli byste uvést roli agenta, úlohy, které bude plnit, a také jeho případné další povinnosti.

Zde je příklad:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Krok 3: Předejte LLM základní systémovou zprávu

Nyní můžeme tuto systémovou zprávu optimalizovat tak, že jako systémovou zprávu poskytneme metasystémovou zprávu a přidáme naši základní systémovou zprávu.

Výsledkem bude systémová zpráva lépe navržená pro vedení našich agentů AI:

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

#### Krok 4: Opakujte a vylepšujte

Tento rámec systémových zpráv nám umožňuje snadněji škálovat tvorbu systémových zpráv pro více agentů a postupně je vylepšovat. Jen zřídka se stane, že systémová zpráva bude napoprvé fungovat pro celý váš případ použití. Možnost provádět drobné úpravy a vylepšení změnou základní systémové zprávy a jejím opětovným zpracováním systémem vám umožní porovnávat a vyhodnocovat výsledky.

## Porozumění hrozbám

Chcete-li vytvářet důvěryhodné agenty AI, je důležité porozumět rizikům a hrozbám, které na vašeho agenta AI číhají, a zmírňovat je. Podívejme se jen na některé z různých hrozeb pro agenty AI a na to, jak se na ně lépe připravit.

![Porozumění hrozbám](../../../translated_images/cs/understanding-threats.89edeada8a97fc0f.webp)

### Úlohy a pokyny

**Popis:** Útočníci se pokoušejí změnit pokyny nebo cíle agenta AI prostřednictvím promptů nebo manipulací se vstupy.

**Zmírnění rizik**: Provádějte ověřovací kontroly a filtrujte vstupy, abyste před zpracováním agentem AI odhalili potenciálně nebezpečné prompty. Protože tyto útoky obvykle vyžadují častou interakci s agentem, lze jim předcházet také omezením počtu kol konverzace.

### Přístup ke kritickým systémům

**Popis**: Pokud má agent AI přístup k systémům a službám, které uchovávají citlivá data, mohou útočníci narušit komunikaci mezi agentem a těmito službami. Může jít o přímé útoky nebo nepřímé pokusy získat prostřednictvím agenta informace o těchto systémech.

**Zmírnění rizik**: Agenti AI by měli mít přístup k systémům pouze tehdy, když je to nezbytné, aby se těmto typům útoků předešlo. Komunikace mezi agentem a systémem by měla být také zabezpečená. Dalším způsobem ochrany těchto informací je zavedení ověřování a řízení přístupu.

### Přetížení prostředků a služeb

**Popis:** Agenti AI mohou k plnění úloh přistupovat k různým nástrojům a službám. Útočníci mohou této schopnosti využít k útoku na tyto služby tím, že prostřednictvím agenta AI odešlou velké množství požadavků, což může vést k selhání systému nebo vysokým nákladům.

**Zmírnění rizik:** Zaveďte zásady omezující počet požadavků, které může agent AI odeslat službě. Dalším způsobem, jak těmto typům útoků předcházet, je omezit počet kol konverzace a požadavků odesílaných vašemu agentovi AI.

### Otrávení znalostní báze

**Popis:** Tento typ útoku necílí přímo na agenta AI, ale na znalostní bázi a další služby, které agent AI využívá. Může jít o poškození dat nebo informací, které agent AI používá k plnění úlohy, což vede k neobjektivním nebo nezamýšleným odpovědím uživateli.

**Zmírnění rizik:** Pravidelně ověřujte data, která agent AI používá ve svých pracovních postupech. Zajistěte zabezpečený přístup k těmto datům a umožněte jejich změny pouze důvěryhodným osobám, abyste tomuto typu útoku předešli.

### Kaskádové chyby

**Popis:** Agenti AI přistupují k různým nástrojům a službám, aby mohli plnit úlohy. Chyby způsobené útočníky mohou vést k selhání dalších systémů, ke kterým je agent AI připojen, takže se útok může rozšířit a bude obtížnější odhalit jeho příčinu.

**Zmírnění rizik**: Jedním ze způsobů, jak tomu zabránit, je provozovat agenta AI v omezeném prostředí, například v kontejneru Docker, aby se předešlo přímým útokům na systém. Rozsáhlejším výpadkům systémů lze předcházet také vytvořením záložních mechanismů a logiky opakování při chybě, kterou vrátí některý systém.

## Člověk v procesu

Dalším účinným způsobem budování důvěryhodných systémů agentů AI je zapojení člověka do procesu. Vzniká tak tok práce, v němž mohou uživatelé během běhu poskytovat agentům zpětnou vazbu. Uživatelé v podstatě fungují jako agenti v systému s více agenty a mohou schválit nebo ukončit právě probíhající proces.

![Člověk v procesu](../../../translated_images/cs/human-in-the-loop.5f0068a678f62f4f.webp)

Zde je ukázka kódu využívající Microsoft Agent Framework, která ukazuje, jak tento koncept implementovat:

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

## Závěr

Budování důvěryhodných agentů AI vyžaduje pečlivý návrh, robustní bezpečnostní opatření a průběžné opakování a vylepšování. Zavedením strukturovaných systémů metapromptů, porozuměním potenciálním hrozbám a uplatňováním strategií pro zmírnění rizik mohou vývojáři vytvářet agenty AI, kteří jsou bezpeční i efektivní. Zapojení člověka do procesu navíc zajišťuje, že agenti AI zůstávají v souladu s potřebami uživatelů a současně minimalizují rizika. S dalším vývojem AI bude pro budování důvěry a spolehlivosti systémů využívajících AI zásadní proaktivní přístup k bezpečnosti, soukromí a etickým hlediskům.

## Ukázky kódu

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Postupná ukázka rámce metapromptu a systémové zprávy.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Brány schválení před akcí, kategorizace úrovní rizika a protokolování auditů pro důvěryhodné agenty.

### Máte další otázky ohledně budování důvěryhodných agentů AI?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a seznamte se s dalšími studenty, navštivte konzultační hodiny a získejte odpovědi na své otázky o agentech AI.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Zodpovědná AI pro Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vyhodnocování a pozorovatelnost v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Bezpečnostní systémové zprávy</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Šablona hodnocení rizik</a>

## Předchozí lekce

[Agentic RAG](../05-agentic-rag/README.md)

## Další lekce

[Návrhový vzor plánování](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->