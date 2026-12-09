[![Důvěryhodní agenti AI](../../../translated_images/cs/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Budování důvěryhodných agentů AI

## Úvod

Tato lekce se bude věnovat:

- Jak vytvářet a nasazovat bezpečné a efektivní agenty AI
- Důležitým bezpečnostním aspektům při vývoji agentů AI.
- Způsobům, jak při vývoji agentů AI chránit data a soukromí uživatelů.

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Identifikovat a zmírňovat rizika při vytváření agentů AI.
- Zavést bezpečnostní opatření, která zajistí správnou správu dat a přístupu.
- Vytvářet agenty AI, kteří chrání soukromí dat a poskytují kvalitní uživatelskou zkušenost.

## Bezpečnost

Nejprve se podívejme na vytváření bezpečných agentických aplikací. Bezpečnost znamená, že agent AI funguje podle návrhu. Jako tvůrci agentických aplikací máme k dispozici metody a nástroje, které maximalizují bezpečnost:

### Vytvoření rámce systémové zprávy

Pokud jste někdy vytvořili aplikaci AI využívající velké jazykové modely (LLM), víte, jak důležité je navrhnout robustní systémový prompt neboli systémovou zprávu. Tyto prompty stanovují metapravidla, pokyny a zásady, které určují, jak bude LLM komunikovat s uživatelem a daty.

U agentů AI je systémový prompt ještě důležitější, protože agenti AI potřebují velmi konkrétní pokyny k plnění úloh, které jsme pro ně navrhli.

Abychom mohli vytvářet škálovatelné systémové prompty, můžeme k tvorbě jednoho nebo více agentů v naší aplikaci použít rámec systémové zprávy:

![Vytvoření rámce systémové zprávy](../../../translated_images/cs/system-message-framework.3a97368c92d11d68.webp)

#### Krok 1: Vytvořte metasystémovou zprávu 

Metaprompt použije LLM k vygenerování systémových promptů pro agenty, které vytvoříme. Navrhneme ho jako šablonu, abychom v případě potřeby mohli efektivně vytvářet více agentů.

Zde je příklad metasystémové zprávy, kterou bychom zadali LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Krok 2: Vytvořte základní prompt

Dalším krokem je vytvořit základní prompt, který popisuje agenta AI. Měli byste uvést roli agenta, úlohy, které bude plnit, a všechny jeho další povinnosti.

Zde je příklad:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Krok 3: Předložte LLM základní systémovou zprávu

Nyní můžeme tuto systémovou zprávu optimalizovat tak, že jako systémovou zprávu zadáme metasystémovou zprávu a naši základní systémovou zprávu.

Tím získáme systémovou zprávu, která lépe vede naše agenty AI:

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

Výhodou tohoto rámce systémové zprávy je, že usnadňuje škálovatelné vytváření systémových zpráv pro více agentů a také jejich průběžné vylepšování. Systémová zpráva, která funguje hned napoprvé pro celý váš případ použití, je vzácností. Možnost provádět drobné úpravy a vylepšení změnou základní systémové zprávy a jejím opětovným zpracováním v systému vám umožní porovnávat a vyhodnocovat výsledky.

## Porozumění hrozbám

Chcete-li vytvářet důvěryhodné agenty AI, je důležité porozumět rizikům a hrozbám, kterým váš agent AI čelí, a zmírňovat je. Podívejme se jen na některé z různých hrozeb pro agenty AI a na to, jak se na ně můžete lépe připravit.

![Porozumění hrozbám](../../../translated_images/cs/understanding-threats.89edeada8a97fc0f.webp)

### Úlohy a pokyny

**Popis:** Útočníci se pokoušejí změnit pokyny nebo cíle agenta AI pomocí promptů nebo manipulací se vstupy.

**Zmírnění**: Provádějte kontroly validace a používejte filtry vstupů, které odhalí potenciálně nebezpečné prompty ještě před jejich zpracováním agentem AI. Protože tyto útoky obvykle vyžadují častou interakci s agentem, dalším způsobem, jak jim předcházet, je omezit počet tahů v konverzaci.

### Přístup ke kritickým systémům

**Popis**: Pokud má agent AI přístup k systémům a službám, které ukládají citlivá data, mohou útočníci narušit komunikaci mezi agentem a těmito službami. Může jít o přímé útoky nebo nepřímé pokusy získat informace o těchto systémech prostřednictvím agenta.

**Zmírnění**: Agenti AI by měli mít přístup k systémům pouze v nezbytném rozsahu, aby se těmto typům útoků předešlo. Komunikace mezi agentem a systémem by měla být také zabezpečená. Dalším způsobem ochrany těchto informací je zavedení ověřování a řízení přístupu.

### Přetížení prostředků a služeb

**Popis:** Agenti AI mohou k plnění úloh využívat různé nástroje a služby. Útočníci mohou této schopnosti využít k napadení těchto služeb tím, že prostřednictvím agenta AI odešlou velké množství požadavků, což může vést k selhání systému nebo vysokým nákladům.

**Zmírnění:** Zaveďte zásady, které omezí počet požadavků, jež může agent AI odeslat službě. Dalším způsobem, jak těmto typům útoků předcházet, je omezit počet tahů konverzace a požadavků na vašeho agenta AI.

### Otrávení znalostní báze

**Popis:** Tento typ útoku necílí přímo na agenta AI, ale na znalostní bázi a další služby, které agent AI používá. Může jít o poškození dat nebo informací, které agent AI používá k plnění úlohy, což vede ke zkresleným nebo nezamýšleným odpovědím uživateli.

**Zmírnění:** Pravidelně ověřujte data, která agent AI používá ve svých pracovních postupech. Zajistěte, aby byl přístup k těmto datům zabezpečený a aby je měnily pouze důvěryhodné osoby, čímž tomuto typu útoku předejdete.

### Kaskádové chyby

**Popis:** Agenti AI přistupují k různým nástrojům a službám, aby mohli plnit úlohy. Chyby způsobené útočníky mohou vést k selhání dalších systémů, ke kterým je agent AI připojen, a způsobit tak rozšíření útoku a ztížit řešení problémů.

**Zmírnění**: Jedním ze způsobů, jak tomu předejít, je provozovat agenta AI v omezeném prostředí, například provádět úlohy v kontejneru Docker, aby se zabránilo přímým útokům na systém. Dalším způsobem, jak předcházet rozsáhlejším výpadkům systému, je vytvořit záložní mechanismy a logiku opakování pro případy, kdy některé systémy vrátí chybu.

## Člověk ve smyčce

Dalším účinným způsobem, jak vytvářet důvěryhodné systémy agentů AI, je využití člověka ve smyčce. Vzniká tak postup, v němž mohou uživatelé během běhu poskytovat agentům zpětnou vazbu. Uživatelé v podstatě vystupují jako agenti v systému více agentů a schvalují nebo ukončují probíhající proces.

![Člověk ve smyčce](../../../translated_images/cs/human-in-the-loop.5f0068a678f62f4f.webp)

Zde je ukázka kódu využívající Microsoft Agent Framework, která ukazuje, jak je tento koncept implementován:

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

Budování důvěryhodných agentů AI vyžaduje pečlivý návrh, robustní bezpečnostní opatření a průběžné iterace. Zavedením strukturovaných systémů metapromptů, porozuměním potenciálním hrozbám a uplatněním strategií pro jejich zmírnění mohou vývojáři vytvářet agenty AI, kteří jsou bezpeční i efektivní. Přístup zahrnující člověka ve smyčce navíc zajišťuje, že agenti AI zůstávají v souladu s potřebami uživatelů a zároveň minimalizují rizika. S dalším vývojem AI bude pro budování důvěry a spolehlivosti systémů založených na AI klíčové zaujmout proaktivní přístup k bezpečnosti, soukromí a etickým otázkám.

## Ukázky kódu

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Podrobná ukázka rámce systému metaspromptu a systémové zprávy.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Schvalování před akcemi, kategorizace podle úrovně rizika a protokolování auditů pro důvěryhodné agenty.

### Máte další otázky ohledně budování důvěryhodných agentů AI?

Připojte se k [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kde se můžete setkat s dalšími studenty, zúčastnit se konzultačních hodin a získat odpovědi na své otázky ohledně agentů AI.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Odpovědná AI pro Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Hodnocení a observabilita v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Bezpečnostní systémové zprávy</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Šablona hodnocení rizik</a>

## Předchozí lekce

[Agentický RAG](../05-agentic-rag/README.md)

## Další lekce

[Návrhový vzor plánování](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->