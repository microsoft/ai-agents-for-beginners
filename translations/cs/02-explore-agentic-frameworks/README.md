[![Průzkum frameworků pro AI agenty](../../../translated_images/cs/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Prozkoumejte frameworky pro AI agenty

Frameworky pro AI agenty jsou softwarové platformy navržené ke zjednodušení tvorby, nasazování a správy AI agentů. Poskytují vývojářům předpřipravené komponenty, abstrakce a nástroje, které usnadňují vývoj komplexních systémů AI.

Tyto frameworky pomáhají vývojářům soustředit se na jedinečné aspekty jejich aplikací tím, že poskytují standardizované postupy pro běžné problémy při vývoji AI agentů. Zlepšují škálovatelnost, dostupnost a efektivitu tvorby systémů AI.

## Úvod 

Tato lekce se věnuje následujícím tématům:

- Co jsou frameworky pro AI agenty a čeho díky nim mohou vývojáři dosáhnout?
- Jak je mohou týmy využít k rychlé tvorbě prototypů, iterativnímu vývoji a zlepšování schopností svých agentů?
- Jaké jsou rozdíly mezi frameworky a nástroji vytvořenými společností Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mohu přímo integrovat své stávající nástroje z ekosystému Azure, nebo potřebuji samostatná řešení?
- Co je Microsoft Foundry Agent Service a jak mi pomáhá?
- Které typy agentů Microsoft vyhovují vašim potřebám a jak Microsoft Copilot harness (verze Preview) mění běhové prostředí?

## Cíle výuky

Cílem této lekce je pomoci vám pochopit:

- Úlohu frameworků pro AI agenty při vývoji AI.
- Jak využívat frameworky pro AI agenty k tvorbě inteligentních agentů.
- Klíčové schopnosti, které frameworky pro AI agenty umožňují.
- Rozdíly mezi Microsoft Agent Framework a Microsoft Foundry Agent Service.
- Jak vybírat typy agentů Microsoft podle toho, kdo řídí orchestraci a běhové prostředí, a jak odlišit typ agenta od Microsoft Copilot harness (verze Preview).

## Co jsou frameworky pro AI agenty a co umožňují vývojářům dělat?

Tradiční frameworky pro AI vám mohou pomoci integrovat AI do aplikací a vylepšit je následujícími způsoby:

- **Personalizace**: AI dokáže analyzovat chování a preference uživatelů a poskytovat jim personalizovaná doporučení, obsah a zážitky.
Příklad: Streamovací služby jako Netflix využívají AI k doporučování filmů a pořadů na základě historie sledování, čímž zvyšují zapojení a spokojenost uživatelů.
- **Automatizace a efektivita**: AI dokáže automatizovat opakující se úkoly, zefektivňovat pracovní postupy a zvyšovat provozní efektivitu.
Příklad: Aplikace zákaznické podpory využívají chatboty s AI k vyřizování běžných dotazů, čímž zkracují dobu odezvy a uvolňují pracovníkům čas na složitější problémy.
- **Lepší uživatelská zkušenost**: AI může zlepšit celkovou uživatelskou zkušenost pomocí inteligentních funkcí, jako je rozpoznávání hlasu, zpracování přirozeného jazyka a prediktivní psaní.
Příklad: Virtuální asistenti jako Siri a Google Assistant využívají AI k porozumění hlasovým příkazům a reakci na ně, což uživatelům usnadňuje ovládání zařízení.

### To všechno zní skvěle, že? Proč tedy potřebujeme framework pro AI agenty?

Frameworky pro AI agenty představují něco víc než jen frameworky pro AI. Jsou navrženy tak, aby umožňovaly vytvářet inteligentní agenty, kteří mohou komunikovat s uživateli, jinými agenty a prostředím a dosahovat konkrétních cílů. Tito agenti se mohou chovat autonomně, rozhodovat se a přizpůsobovat měnícím se podmínkám. Podívejme se na některé klíčové schopnosti, které frameworky pro AI agenty umožňují:

- **Spolupráce a koordinace agentů**: Umožňují vytvářet více AI agentů, kteří mohou spolupracovat, komunikovat a koordinovat se při řešení složitých úkolů.
- **Automatizace a správa úkolů**: Poskytují mechanismy pro automatizaci vícekrokových pracovních postupů, delegování úkolů a jejich dynamickou správu mezi agenty.
- **Porozumění kontextu a přizpůsobení**: Vybavují agenty schopností porozumět kontextu, přizpůsobovat se měnícímu se prostředí a rozhodovat se na základě informací v reálném čase.

Stručně řečeno, agenti vám umožňují dosáhnout více, posunout automatizaci na další úroveň a vytvářet inteligentnější systémy, které se dokážou přizpůsobovat svému prostředí a učit se z něj.

## Jak rychle vytvářet prototypy, iterovat a zlepšovat schopnosti agenta?

Tato oblast se rychle vyvíjí, ale většina frameworků pro AI agenty má společné prvky, které mohou pomoci s rychlou tvorbou prototypů a iterativním vývojem: modulární komponenty, nástroje pro spolupráci a učení v reálném čase. Podívejme se na ně podrobněji:

- **Používejte modulární komponenty**: Sady SDK pro AI nabízejí předpřipravené komponenty, například konektory k AI a paměti, volání funkcí pomocí přirozeného jazyka nebo kódových pluginů, šablony promptů a další.
- **Využívejte nástroje pro spolupráci**: Navrhujte agenty s konkrétními rolemi a úkoly, aby mohli testovat a zdokonalovat pracovní postupy založené na spolupráci.
- **Učte se v reálném čase**: Implementujte smyčky zpětné vazby, v nichž se agenti učí z interakcí a dynamicky upravují své chování.

### Používejte modulární komponenty

Sady SDK, jako je Microsoft Agent Framework, nabízejí předpřipravené komponenty, například konektory k AI, definice nástrojů a správu agentů.

**Jak je mohou týmy využít**: Týmy mohou tyto komponenty rychle sestavit do funkčního prototypu, aniž by začínaly od nuly, což umožňuje rychlé experimentování a iterativní vývoj.

**Jak to funguje v praxi**: Můžete použít předpřipravený parser k získání informací ze vstupu uživatele, paměťový modul k ukládání a načítání dat a generátor promptů k interakci s uživateli, a to vše bez nutnosti vytvářet tyto komponenty od nuly.

**Příklad kódu**. Podívejme se na příklad, jak lze Microsoft Agent Framework použít s `FoundryChatClient` aby model reagoval na vstup uživatele pomocí volání nástrojů:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Tento příklad ukazuje, jak lze využít předpřipravený parser k získání klíčových informací ze vstupu uživatele, například místa odletu, cíle a data v požadavku na rezervaci letu. Tento modulární přístup vám umožňuje soustředit se na logiku vyšší úrovně.

### Využívejte nástroje pro spolupráci

Frameworky jako Microsoft Agent Framework usnadňují vytváření více agentů, kteří mohou spolupracovat.

**Jak je mohou týmy využít**: Týmy mohou navrhovat agenty s konkrétními rolemi a úkoly, což jim umožňuje testovat a zdokonalovat pracovní postupy založené na spolupráci a zvyšovat celkovou efektivitu systému.

**Jak to funguje v praxi**: Můžete vytvořit tým agentů, v němž každý agent zastává specializovanou funkci, například získávání dat, analýzu nebo rozhodování. Tito agenti mohou komunikovat a sdílet informace, aby dosáhli společného cíle, například odpověděli na dotaz uživatele nebo dokončili úkol.

**Příklad kódu (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Předchozí kód ukazuje, jak vytvořit úkol, při němž více agentů spolupracuje na analýze dat. Každý agent vykonává určitou funkci a úkol je proveden koordinací agentů za účelem dosažení požadovaného výsledku. Vytvářením vyhrazených agentů se specializovanými rolemi můžete zvýšit efektivitu a výkon při plnění úkolů.

### Učte se v reálném čase

Pokročilé frameworky poskytují schopnosti pro porozumění kontextu a přizpůsobení v reálném čase.

**Jak je mohou týmy využít**: Týmy mohou implementovat smyčky zpětné vazby, v nichž se agenti učí z interakcí a dynamicky upravují své chování, což vede k průběžnému zlepšování a zdokonalování jejich schopností.

**Jak to funguje v praxi**: Agenti mohou analyzovat zpětnou vazbu uživatelů, data z prostředí a výsledky úkolů, aby aktualizovali svou znalostní bázi, upravovali rozhodovací algoritmy a postupně zlepšovali svůj výkon. Tento iterativní proces učení umožňuje agentům přizpůsobovat se měnícím se podmínkám a preferencím uživatelů, a zvyšovat tak celkovou účinnost systému.

## Jaké jsou rozdíly mezi Microsoft Agent Framework a Microsoft Foundry Agent Service?

Tyto přístupy lze porovnávat mnoha způsoby, ale podívejme se na některé klíčové rozdíly v jejich návrhu, schopnostech a cílových scénářích použití:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework poskytuje sady SDK pro vytváření agentů a pracovních postupů s více agenty. `FoundryChatClient` připojuje vaši aplikaci k nasazenému modelu v projektu Foundry; nevytváří ani nepublikuje agenta spravovaného službou Foundry. Kód a nástroje běží ve volajícím procesu a Azure Identity poskytuje přístup bez použití klíčů.

**Případy použití**: Vytváření AI agentů připravených pro produkční provoz s využitím nástrojů, vícekrokových pracovních postupů a scénářů podnikové integrace.

Zde jsou některé důležité základní koncepty Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je klient modelu. Volání `provider.as_agent()` vytvoří ve vaší aplikaci agenta Agent Framework s nastaveným názvem, instrukcemi a nástroji. Agent dokáže:
  - **Zpracovávat zprávy uživatelů** a generovat odpovědi pomocí nasazeného modelu ve vašem projektu Foundry.
  - **Volat nástroje** automaticky na základě kontextu konverzace.
  - **Pokračovat v konverzaci** když vaše aplikace znovu použije stejné vlákno.

  Zde je ukázka kódu, která ukazuje, jak vytvořit agenta:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Nástroje**. Framework podporuje definování nástrojů jako funkcí Pythonu, které může agent automaticky volat. Nástroje se registrují při vytváření agenta:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Koordinace více agentů**. Můžete vytvořit více agentů s různými specializacemi a koordinovat jejich práci:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Integrace s Azure Identity**. Framework používá `AzureCliCredential` (nebo `DefaultAzureCredential`) k bezpečnému ověřování bez použití klíčů, takže není nutné přímo spravovat klíče API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (dříve Azure AI Agent Service) je spravovaná platforma pro vytváření, nasazování a škálování agentů. Podporuje promptové agenty, hlasové promptové agenty a hostované agenty s podporovanými modely a nástroji z Microsoft Foundry.

Foundry zajišťuje identitu, škálování a pozorovatelnost. Volba typu agenta určuje, zda Foundry spravuje orchestraci, nebo spouští váš vlastní kód agenta.

Hlavní poznámkový blok Pythonu spouští agenta ve vašem kernelu a odesílá požadavky do projektového Responses API. Chcete-li agenta místo toho spouštět ve Foundry, vytvořte spravovaného promptového agenta nebo nasaďte kód svého frameworku jako hostovaného agenta.

### Vytvoření spravovaného promptového agenta

Na rozdíl od `provider.as_agent()`, `project.agents.create_version()` ukládá verzovanou definici do vašeho projektu. Tento příklad používá konfiguraci z části [Nastavení kurzu](../00-course-setup/README.md). Položí asistentovi pro výběr z menu dvě otázky v jedné konverzaci a poté odstraní konverzaci i vytvořenou verzi.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Vytvoření promptového agenta s Microsoft Copilot harness (verze Preview)

Harness je volitelné běhové prostředí pro **nového promptového agenta**, nikoli další typ agenta. Z kořenového adresáře repozitáře spusťte [ukázku vytvoření a volání harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) po dokončení části [Nastavení kurzu](../00-course-setup/README.md). Ukázka používá koncový bod projektu a nasazený model uvedené v `.env`, vytvoří promptového agenta s jedinečným názvem, zavolá jej prostřednictvím klienta Responses s rozsahem agenta a poté odstraní konverzaci i agenta.

Ukázka požádá harness, aby ve svém izolovaném pracovním prostoru vytvořil a přečetl fiktivní itinerář. Vestavěné nástroje pracovního prostoru jsou ve výchozím nastavení zapnuté, ale dostupnost modelů a nástrojů závisí na oblasti projektu a zásadách služby. Projekt vyžaduje roli **Foundry User**, a model musí podporovat uvažování a volání nástrojů v oblasti, která podporuje harness. Funkce ve verzi Preview se mohou měnit a Microsoft nedoporučuje používat verzi Preview Foundry harness v produkčním prostředí. Harness vyžaduje explicitní konverzaci a koncový bod s rozsahem agenta; nenahrazujte jej koncovým bodem Responses na úrovni projektu ani `previous_response_id`.

### Nasazení hostovaného agenta

Hostovaný agent spouští váš kód frameworku ve Foundry. Na rozdíl od výše uvedeného příkladu promptového agenta tento postup sestavuje a nasazuje aplikační kód a vyžaduje roli **Foundry Project Manager** kompatibilní projekt/model a předpoklady pro hostovaného agenta, jako je Application Insights. Postupujte podle [rychlého průvodce hostovaným agentem](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jeho [ukázky Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) kde najdete aktuální kompletní postup vytvoření, nasazení, volání a úklidu.

Existující [hostitel LangGraph Responses z lekce 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ukazuje, jak může kód frameworku lokálně obsluhovat protokol Responses; sám o sobě však nepředstavuje nasazení ve Foundry. Vzory produkčního nasazení najdete v [lekci 16](../16-deploying-scalable-agents/README.md) .

### Základní koncepty

- **Verze agenta**: model, instrukce a nástroje uložené ve Foundry. Odkazování na agenta jménem umožňuje službě použít tuto definici v každém tahu.
- **Konverzace**: historie na straně služby sdílená oběma voláními. Opakované použití jejího ID umožňuje asistentovi pro výběr z menu pochopit, k čemu odkazuje výraz „to“.
- **Odpověď**: výsledek jednoho tahu, který může zahrnovat text a volání nástrojů. Pro textovou odpověď přečtěte `output_text` .

Podívejte se na [rychlého průvodce promptovým agentem Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) kde najdete životní cyklus služby a příklady v dalších jazycích.

**Případy použití**: Microsoft Foundry Agent Service je určen pro podnikové aplikace, které vyžadují bezpečné, škálovatelné a flexibilní nasazení AI agentů.

## Jaký je mezi těmito přístupy rozdíl?
 
Zdá se, že se tyto přístupy překrývají, ale existují mezi nimi klíčové rozdíly v návrhu, schopnostech a cílových scénářích použití:
 
- **Microsoft Agent Framework (MAF)**: Je sada SDK připravená pro produkční provoz, určená k vytváření AI agentů. Poskytuje přehledné API pro vytváření agentů s voláním nástrojů, správou konverzací a integrací s Azure Identity.
- **Microsoft Foundry Agent Service**: Je platforma a služba pro nasazování agentů v Microsoft Foundry. Nabízí vestavěné připojení ke službám jako Azure OpenAI, Azure AI Search a Bing Search i spouštění kódu.
 
Stále si nejste jisti, co zvolit?

### Případy použití
 
Zkusme vám pomoci tím, že projdeme některé běžné případy použití:
 
> Otázka: Vytvářím aplikace s AI agenty pro produkční provoz a chci rychle začít.
>

>Odpověď: Microsoft Agent Framework je skvělá volba. Poskytuje jednoduché API odpovídající zvyklostem Pythonu prostřednictvím `FoundryChatClient` které vám umožní definovat agenty s nástroji a instrukcemi v několika řádcích kódu.

>Otázka: Potřebuji nasazení na podnikové úrovni s integracemi Azure, jako je Search a spouštění kódu.
>
> A: Microsoft Foundry Agent Service je nejvhodnější volba. Jde o platformní službu, která nabízí integrované funkce pro více modelů, Azure AI Search, Bing Search a Azure Functions. Usnadňuje vytváření agentů na portálu Foundry a jejich nasazování ve velkém měřítku.
 
> Q: Pořád v tom mám zmatek, dej mi prostě jednu možnost
>
> A: Začněte vytvářet agenty pomocí Microsoft Agent Framework a pak použijte Microsoft Foundry Agent Service, až je budete potřebovat nasadit a škálovat v produkčním prostředí. Tento přístup vám umožní rychle iterovat logiku agenta a zároveň mít jasnou cestu k podnikovému nasazení.
 
Shrňme si hlavní rozdíly v tabulce:

| Framework | Zaměření | Základní koncepty | Případy použití |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Zjednodušená sada SDK pro agenty s voláním nástrojů | Agenti, nástroje, Azure Identity | Vytváření AI agentů, používání nástrojů, vícekrokové pracovní postupy |
| Microsoft Foundry Agent Service | Flexibilní modely, zabezpečení pro podniky, generování kódu, volání nástrojů | Modularita, spolupráce, orchestrace procesů | Zabezpečené, škálovatelné a flexibilní nasazení AI agentů |

## Typy agentů Microsoftu v kostce

Microsoft rozděluje agenty podle platformy, takže stejné slovo může označovat různé možnosti. Začněte jednou otázkou: **kdo zajišťuje orchestraci a běhové prostředí — Microsoft, nebo vy?** Orchestrace znamená rozhodování o tom, co se stane dál: zavolání modelu, použití nástroje nebo delegování práce. Běhové prostředí je prostředí, které tyto kroky provádí.

Tuto otázku nezaměňujte s typy agentů podle jejich chování z Lekce 01. Cestovní asistent založený na cílech může využívat několik různých platforem Microsoftu. V této části vybíráte způsob, jak ho vytvořit a spouštět, nikoli změnu jeho cíle. Nejprve se rozhodněte, jakou část vykonávání agenta potřebujete mít pod kontrolou, a pak porovnejte možnosti platforem.

### Microsoft 365 Copilot

Pokud vaši uživatelé pracují v Microsoft 365 Copilotu, můžete si vybrat mezi rozšířením vlastního modulu Copilotu a připojením agenta s vlastním modulem. Oba přístupy umožňují umístit agenta tam, kde lidé pracují; důležitý rozdíl spočívá v tom, kdo řídí jeho modely a orchestraci.

| Typ | Co to je | Kdo ho spouští | Vytvářejte pomocí |
| --- | --- | --- | --- |
| Deklarativní agent | Přidává vaše pokyny, znalosti a akce do orchestrátoru a modelů Copilotu. Přebírá požadavky Microsoftu 365 na zabezpečení, dodržování předpisů a zodpovědnou AI. | Microsoft spouští modul v Microsoft 365. Není potřeba další hosting agenta. | Agent Builder nebo Copilot Studio; Work IQ Dev Tools je aktuálně doporučovanou volbou pro podporované scénáře profesionálního programování. |
| Agent s vlastním modulem | Umožňuje vám vybrat modely, orchestraci, znalosti a dovednosti pro složité, autonomní scénáře nebo scénáře spolupráce agentů. | Vámi zvolený modul běží mimo integrovanou orchestraci Copilotu. Vlastní řešení vyžadují hosting mimo Microsoft 365; Copilot Studio nabízí spravovanou možnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nevybírejte pouze podle aplikace, ve které se agent zobrazuje. Prostředí v Teams nebo Outlooku automaticky neznamená, že jde o deklarativního agenta. Pokud pro toto prostředí potřebujete vlastní modely a orchestraci, zvažte raději agenta s vlastním modulem. U vlastního modulu také odpovídáte za to, že vaše řešení splňuje požadavky na zabezpečení, dodržování předpisů a zodpovědnou AI.

### Microsoft Foundry Agent Service

V Azure nabízí Foundry Agent Service podobnou volbu mezi konfigurací a kódem. Zvolte agenta s promptem, pokud vaše potřeby vystihují pokyny, model a nástroje. Zvolte hostovaného agenta, pokud vaše aplikace potřebuje dodat framework a orchestraci.

| Typ | Co to je | Kdo ho spouští | Zvolte ho, když |
| --- | --- | --- | --- |
| Agent s promptem | Verzovaná konfigurace modelu, pokynů a nástrojů, vyvolávaná prostřednictvím Responses API. | Foundry zajišťuje orchestraci a běhové prostředí. | Chcete nejrychlejší cestu bez nasazování kódu pro orchestraci. |
| Agent s promptem a Microsoft Copilot harness (preview) | Stejný typ agenta s promptem, s volitelným spravovaným běhovým prostředím harness. | Foundry spouští harness a jeho izolovaný pracovní prostor. | Potřebujete podporovanou vícekrokovou práci se soubory, nástroji nebo dovednostmi a přijímáte omezení verze preview. |
| Hlasový agent s promptem | Hlasový agent v reálném čase připojený prostřednictvím Voice Live. | Foundry zajišťuje orchestraci hlasu. | Potřebujete hlasovou interakci bez hostování orchestrace hlasu. |
| Hostovaný agent | Váš kód a framework, například Microsoft Agent Framework nebo LangGraph, spuštěný v kontejneru. | Vlastníte logiku agenta; Foundry poskytuje koncový bod, identitu, škálování a pozorovatelnost. | Potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů. Toto je cesta nasazení pro kód Agent Framework v kurzu. |

Volání Foundry nevyžaduje uloženého agenta. Pokud vaše aplikace při každém požadavku dodává model, pokyny a nástroje, volejte přímo Responses API. Tuto možnost nezaměňujte s uloženým agentem s promptem: definice agenta je součástí vaší aplikace, nikoli verzovaným prostředkem agenta ve Foundry.

> [!NOTE]
> Deklarativní pracovní postupy Foundry (preview) byly vyřazeny 1. prosince 2026. Místo nich použijte orchestraci založenou na kódu pomocí Microsoft Agent Framework. Toto vyřazení nemá vliv na orchestraci založenou na kódu u hostovaných agentů. Viz [pokyny k migraci pracovních postupů](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — běhové prostředí, nikoli nový typ agenta

Harness je modul kolem modelu, který spouští cyklus agenta. **Microsoft Copilot harness (preview)** rozhoduje za běhu o dalším kroku, volá nástroje, používá dovednosti, pracuje se soubory v izolovaném prostředí a deleguje úkoly podřízeným agentům. Microsoft spouští tento cyklus a izolované prostředí; vy dodáváte znalosti, dovednosti a nástroje.

**Ve Foundry (public preview)**, představeném 28. října 2026, je harness volitelným běhovým prostředím pro agenty s promptem. Váš prostředek zůstává agentem s promptem a stále ho vyvoláváte prostřednictvím Responses API. Výběrem tohoto běhového prostředí se z vašeho agenta nestane hostovaný agent.

Přidává integrované nástroje pro práci se souborovým systémem, shell, načítání webového obsahu a podřízené agenty, vedle podporovaných nástrojů MCP a opakovaně použitelných dovedností zabalených jako složky s `SKILL.md`. Každá konverzace získá samostatný izolovaný pracovní prostor. Propojte tuto myšlenku s [inženýrstvím kontextu v Lekci 12](../12-context-engineering/README.md): dovednosti agentovi poskytují opakovaně použitelné postupy a podpůrný kontext pro jeho práci.

**V Copilot Studio (preview)** je harness alternativou ke standardnímu harness. Agenta popisujete přirozeným jazykem, místo abyste vytvářeli explicitní témata konverzace. Dovednosti nahrazují nástroje promptu, háčky nahrazují témata a interpret kódu je integrovaný. Paměť (preview) doplňuje kontext z předchozích interakcí; základní koncepty paměti najdete v [Lekci 13](../13-agent-memory/README.md). Vytváření, testování, vyhodnocování a používání těchto agentů může v rámci účtování podle využití spotřebovávat Copilot Credits.

Než tuto možnost zvolíte, ověřte si omezení verze preview. Ve Foundry vyberte harness pouze při vytváření agenta; existujícího agenta přepnout nemůžete a použití vlastního modelu není podporováno. V Copilot Studio jej také vybíráte při vytváření, ale aktuální dokumentace podporuje vytvoření agenta s harness na základě agenta se standardním harness; přechod zpět není podporován. Nepředpokládejte, že obě platformy nabízejí stejné možnosti migrace. Microsoft nedoporučuje používat verzi preview harness ve Foundry pro produkční úlohy.

### Kterou možnost mám zvolit?

> Q: Můj agent je v Teams nebo Outlooku a chci, aby všechno zajišťoval Microsoft.
>
> A: Zvolte deklarativního agenta využívajícího modul Microsoft 365 Copilotu.

> Q: Chci co nejrychleji vytvořit řízeného agenta v Azure.
>
> A: Začněte agentem s promptem ve Foundry.

> Q: Můj agent s promptem potřebuje vícekrokovou práci se soubory, nástroji a dovednostmi a verze preview mi nevadí.
>
> A: Zvažte agenta s promptem a Microsoft Copilot harness (preview).

> Q: Potřebuji vlastní framework, stav, middleware nebo orchestraci více agentů.
>
> A: Zvolte hostovaného agenta ve Foundry.

> Q: Potřebuji vlastní modely a orchestraci, ale uživatelé se s agentem setkávají v Microsoft 365 Copilotu.
>
> A: Zvolte agenta s vlastním modulem.

Praktické pravidlo: **Chcete, aby Microsoft zajišťoval „mozek“? Zvolte deklarativního agenta nebo agenta s promptem. Potřebujete mít „mozek“ pod kontrolou? Zvolte vlastního nebo hostovaného agenta.** „Mozkem“ se zde myslí orchestrace, nikoli pouhý výběr modelu.

### Ověření znalostí

**1. Je Microsoft Copilot harness nový typ agenta?**

<details>
<summary>Odpověď</summary>

Ne. Jde o volbu běhového prostředí; agent s promptem ve Foundry zůstává agentem s promptem.
</details>

**2. Který typ agenta ve Foundry nasazuje kód Microsoft Agent Framework?**

<details>
<summary>Odpověď</summary>

Hostovaný agent.
</details>

**3. Který typ agenta Microsoft 365 používá vlastní orchestrátor Copilotu?**

<details>
<summary>Odpověď</summary>

Deklarativní agent.
</details>

## Můžu přímo integrovat své stávající nástroje z ekosystému Azure, nebo potřebuji samostatná řešení?

Odpověď zní ano: své stávající nástroje z ekosystému Azure můžete přímo integrovat zejména s Microsoft Foundry Agent Service, protože byla vytvořena tak, aby bezproblémově spolupracovala s dalšími službami Azure. Můžete například integrovat Bing, Azure AI Search a Azure Functions. K dispozici je také úzká integrace s Microsoft Foundry.

Microsoft Agent Framework se také integruje se službami Azure prostřednictvím `FoundryChatClient` a Azure identity, takže můžete volat služby Azure přímo z nástrojů svého agenta.

## Ukázkový kód

U poznámkového bloku Foundry proveďte [nastavení kurzu a kontroly přihlášení](../00-course-setup/README.md#verify-your-setup). Samostatný poznámkový blok Azure OpenAI volá model přímo; úspěšné spuštění v něm neověřuje přístup k vašemu projektu Foundry.

- Cvičení na portálu: [Vytvoření agenta v Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Vytvoření a vyvolání agenta s promptem ve Foundry a Copilot harness (preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Nasazení hostovaného agenta Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Máte další otázky ohledně frameworků AI agentů?

Připojte se k [Microsoft Foundry Discordu](https://discord.com/invite/ATgtXmAS5D), kde se můžete seznámit s dalšími studenty, zúčastnit se konzultačních hodin a získat odpovědi na otázky týkající se AI agentů.

## Odkazy

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Přehled Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porovnání deklarativních agentů a agentů s vlastním modulem v Microsoft 365 Copilotu</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Přehled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti s promptem v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Nasazení hostovaného agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Ukázka hostovaného agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Použití Microsoft Copilot harness s agenty s promptem (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Oznámení Microsoft Copilot harness ve Foundry (28. října 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness v Copilot Studio (preview)</a>

## Předchozí lekce

[Úvod do AI agentů a jejich případů použití](../01-intro-to-ai-agents/README.md)

## Další lekce

[Porozumění návrhovým vzorům agentů](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->