[![Prozkoumání frameworků pro agenty AI](../../../translated_images/cs/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Prozkoumejte frameworky pro agenty AI

Frameworky pro agenty AI jsou softwarové platformy navržené tak, aby zjednodušily vytváření, nasazování a správu agentů AI. Vývojářům poskytují předpřipravené komponenty, abstrakce a nástroje, které usnadňují vývoj komplexních systémů AI.

Tyto frameworky pomáhají vývojářům zaměřit se na jedinečné aspekty jejich aplikací, protože nabízejí standardizované přístupy k běžným problémům při vývoji agentů AI. Zvyšují škálovatelnost, dostupnost a efektivitu při vytváření systémů AI.

## Úvod 

V této lekci se budeme věnovat těmto tématům:

- Co jsou frameworky pro agenty AI a čeho díky nim mohou vývojáři dosáhnout?
- Jak mohou týmy pomocí těchto frameworků rychle vytvářet prototypy, iterovat a zlepšovat schopnosti svých agentů?
- Jaké jsou rozdíly mezi frameworky a nástroji vytvořenými společností Microsoft, (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> a <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mohu své stávající nástroje z ekosystému Azure integrovat přímo, nebo potřebuji samostatná řešení?
- Co je Microsoft Foundry Agent Service a jak mi pomáhá?
- Které typy agentů od Microsoftu vyhovují vašim potřebám a jak prostředí Microsoft Copilot (ve verzi Preview) mění běhové prostředí?

## Cíle výuky

Cílem této lekce je pomoci vám porozumět těmto tématům:

- Úloha frameworků pro agenty AI při vývoji AI.
- Jak využít frameworky pro agenty AI k vytváření inteligentních agentů.
- Klíčové možnosti, které frameworky pro agenty AI poskytují.
- Rozdíly mezi Microsoft Agent Framework a Microsoft Foundry Agent Service.
- Jak vybírat typy agentů od Microsoftu podle toho, kdo zajišťuje orchestraci a běhové prostředí, a jak odlišit typ agenta od prostředí Microsoft Copilot (ve verzi Preview).

## Co jsou frameworky pro agenty AI a co díky nim mohou vývojáři dělat?

Tradiční frameworky AI vám mohou pomoci integrovat AI do aplikací a vylepšit je následujícími způsoby:

- **Personalizace**: AI dokáže analyzovat chování a preference uživatelů a nabízet personalizovaná doporučení, obsah a prostředí.
Příklad: Streamovací služby, jako je Netflix, využívají AI k doporučování filmů a pořadů na základě historie sledování, čímž zvyšují zapojení a spokojenost uživatelů.
- **Automatizace a efektivita**: AI dokáže automatizovat opakující se úkoly, zefektivnit pracovní postupy a zvýšit provozní efektivitu.
Příklad: Aplikace zákaznických služeb používají chatboty poháněné AI k vyřizování běžných dotazů, čímž zkracují dobu odezvy a uvolňují lidské pracovníky pro složitější úkoly.
- **Vylepšená uživatelská zkušenost**: AI může zlepšit celkovou uživatelskou zkušenost tím, že nabízí inteligentní funkce, jako je rozpoznávání hlasu, zpracování přirozeného jazyka a prediktivní zadávání textu.
Příklad: Virtuální asistenti, jako jsou Siri a Google Assistant, využívají AI k porozumění hlasovým příkazům a reakcím na ně, takže uživatelé mohou se svými zařízeními snadněji pracovat.

### To všechno zní skvěle, že? Proč tedy potřebujeme framework pro agenty AI?

Frameworky pro agenty AI představují něco víc než jen frameworky AI. Jsou navržené tak, aby umožňovaly vytváření inteligentních agentů, kteří mohou komunikovat s uživateli, dalšími agenty i prostředím a dosahovat konkrétních cílů. Tito agenti se mohou chovat autonomně, rozhodovat se a přizpůsobovat měnícím se podmínkám. Podívejme se na některé klíčové možnosti, které frameworky pro agenty AI poskytují:

- **Spolupráce a koordinace agentů**: Umožňují vytvářet více agentů AI, kteří mohou spolupracovat, komunikovat a koordinovat se při řešení složitých úloh.
- **Automatizace a správa úloh**: Poskytují mechanismy pro automatizaci vícekrokových pracovních postupů, delegování úloh a dynamickou správu úloh mezi agenty.
- **Kontextové porozumění a přizpůsobení**: Umožňují agentům porozumět kontextu, přizpůsobovat se měnícímu se prostředí a rozhodovat se na základě informací v reálném čase.

Stručně řečeno, agenti vám umožňují dělat víc, posunout automatizaci na vyšší úroveň a vytvářet inteligentnější systémy, které se dokážou přizpůsobovat svému prostředí a učit se z něj.

## Jak rychle vytvářet prototypy, iterovat a zlepšovat schopnosti agentů?

Tato oblast se rychle vyvíjí, ale většina frameworků pro agenty AI má společné prvky, které vám pomohou rychle vytvářet prototypy a iterovat: modulární komponenty, nástroje pro spolupráci a učení v reálném čase. Pojďme se na ně podívat:

- **Používejte modulární komponenty**: Sady SDK pro AI nabízejí předpřipravené komponenty, například konektory pro AI a paměť, volání funkcí pomocí přirozeného jazyka nebo zásuvných modulů s kódem, šablony výzev a další.
- **Využívejte nástroje pro spolupráci**: Navrhujte agenty se specifickými rolemi a úkoly, aby mohli testovat a zdokonalovat pracovní postupy založené na spolupráci.
- **Učte se v reálném čase**: Zaveďte zpětnou vazbu, díky níž se agenti učí z interakcí a dynamicky upravují své chování.

### Používejte modulární komponenty

Sady SDK, jako je Microsoft Agent Framework, nabízejí předpřipravené komponenty, například konektory pro AI, definice nástrojů a správu agentů.

**Jak je mohou týmy využívat**: Týmy mohou tyto komponenty rychle sestavit a vytvořit funkční prototyp, aniž by začínaly od nuly, což umožňuje rychlé experimentování a iterace.

**Jak to funguje v praxi**: Můžete použít předpřipravený parser k získání informací ze vstupu uživatele, paměťový modul k ukládání a načítání dat a generátor výzev ke komunikaci s uživateli, a to vše bez nutnosti vytvářet tyto komponenty od začátku.

**Ukázkový kód**. Podívejme se na příklad, jak pomocí Microsoft Agent Framework a `FoundryChatClient` docílit toho, aby model reagoval na vstup uživatele a volal nástroje:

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

Na tomto příkladu je vidět, jak můžete využít předpřipravený parser k získání klíčových informací ze vstupu uživatele, například místa odletu, cílové destinace a data v žádosti o rezervaci letu. Tento modulární přístup vám umožňuje soustředit se na logiku na vysoké úrovni.

### Využívejte nástroje pro spolupráci

Frameworky, jako je Microsoft Agent Framework, usnadňují vytváření více agentů, kteří mohou spolupracovat.

**Jak je mohou týmy využívat**: Týmy mohou navrhovat agenty se specifickými rolemi a úkoly, aby mohly testovat a zdokonalovat pracovní postupy založené na spolupráci a zvyšovat celkovou efektivitu systému.

**Jak to funguje v praxi**: Můžete vytvořit tým agentů, v němž má každý agent specializovanou funkci, například načítání dat, analýzu nebo rozhodování. Tito agenti mohou komunikovat a sdílet informace, aby dosáhli společného cíle, například odpověděli na dotaz uživatele nebo dokončili úkol.

**Ukázkový kód (Microsoft Agent Framework)**:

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

V předchozím kódu vidíte, jak vytvořit úlohu, při níž více agentů společně analyzuje data. Každý agent plní konkrétní funkci a úloha se provádí koordinací agentů s cílem dosáhnout požadovaného výsledku. Vytvářením specializovaných agentů s konkrétními rolemi můžete zvýšit efektivitu a výkon úloh.

### Učte se v reálném čase

Pokročilé frameworky nabízejí možnosti porozumění kontextu a přizpůsobení v reálném čase.

**Jak je mohou týmy využívat**: Týmy mohou zavést zpětnou vazbu, díky níž se agenti učí z interakcí a dynamicky upravují své chování, což vede k průběžnému zlepšování a zdokonalování jejich schopností.

**Jak to funguje v praxi**: Agenti mohou analyzovat zpětnou vazbu od uživatelů, data o prostředí a výsledky úloh, aktualizovat svou znalostní bázi, upravovat algoritmy rozhodování a postupem času zlepšovat svůj výkon. Tento iterativní proces učení umožňuje agentům přizpůsobovat se měnícím se podmínkám a preferencím uživatelů, čímž zvyšuje celkovou efektivitu systému.

## Jaké jsou rozdíly mezi Microsoft Agent Framework a Microsoft Foundry Agent Service?

Tyto přístupy lze porovnat mnoha způsoby. Podívejme se na některé klíčové rozdíly v jejich návrhu, možnostech a zamýšlených případech použití:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework poskytuje sady SDK pro vytváření agentů a pracovních postupů s více agenty. `FoundryChatClient` propojuje vaši aplikaci s nasazením modelu v projektu Foundry; nevytváří ani nepublikuje agenta spravovaného službou Foundry. Kód a nástroje se spouštějí v procesu, který volání provádí, a identita Azure umožňuje přístup bez klíčů.

**Případy použití**: Vytváření produkčně připravených agentů AI s využitím nástrojů, vícekrokovými pracovními postupy a scénáři podnikové integrace.

Zde jsou některé důležité základní koncepty Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je klient modelu. Volání `provider.as_agent()` vytvoří ve vaší aplikaci agenta Agent Framework nakonfigurovaného s názvem, pokyny a nástroji. Agent může:
  - **Zpracovávat zprávy uživatelů** a generovat odpovědi pomocí nasazení modelu v projektu Foundry.
  - **Volat nástroje** automaticky na základě kontextu konverzace.
  - **Pokračovat v konverzaci** pokud vaše aplikace znovu použije stejné vlákno.

  Následující ukázka kódu znázorňuje vytvoření agenta:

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

- **Integrace s identitou Azure**. Framework používá `AzureCliCredential` (nebo `DefaultAzureCredential`) k zabezpečenému ověřování bez klíčů, takže není nutné přímo spravovat klíče API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (dříve Azure AI Agent Service) je spravovaná platforma pro vytváření, nasazování a škálování agentů. Podporuje prompt agenty, hlasové prompt agenty a hostované agenty s podporovanými modely a nástroji z Microsoft Foundry.

Foundry zajišťuje identitu, škálování a pozorovatelnost. Výběr typu agenta určuje, zda Foundry spravuje orchestraci, nebo zda spouští váš vlastní kód agenta.

Hlavní notebook Python spouští agenta ve vašem jádře a odesílá požadavky do rozhraní Responses API projektu. Pokud chcete agenta místo toho spouštět ve Foundry, vytvořte spravovaného prompt agenta nebo nasaďte kód svého frameworku jako hostovaného agenta.

### Vytvoření spravovaného prompt agenta

Na rozdíl od `provider.as_agent()`, `project.agents.create_version()` ukládá verzovanou definici do vašeho projektu. Tento příklad používá konfiguraci z [Nastavení kurzu](../00-course-setup/README.md). V jedné konverzaci položí asistentovi pro výběr jídel dvě otázky a poté odstraní konverzaci i vytvořenou verzi.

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

### Vytvoření prompt agenta s prostředím Microsoft Copilot (ve verzi Preview)

Toto prostředí je volitelným běhovým prostředím pro **nového prompt agenta**, nejde o další typ agenta. Spusťte ukázku [vytvoření a vyvolání prostředí](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) z kořenového adresáře úložiště po dokončení [Nastavení kurzu](../00-course-setup/README.md). Používá koncový bod projektu a nasazení modelu v `.env`, vytvoří prompt agenta s jedinečným názvem, vyvolá ho prostřednictvím klienta Responses určeného pro agenta a poté odstraní konverzaci i agenta.

Ukázka požádá prostředí, aby ve svém izolovaném pracovním prostoru vytvořilo fiktivní itinerář a přečetlo ho. Vestavěné nástroje pracovního prostoru jsou ve výchozím nastavení povolené, ale dostupnost modelů a nástrojů závisí na oblasti projektu a zásadách služby. Projekt vyžaduje roli **Foundry User**, a model musí podporovat uvažování a volání nástrojů v oblasti, kde je prostředí podporováno. Funkce ve verzi Preview se mohou měnit a Microsoft nedoporučuje používat preview prostředí Foundry v produkčním prostředí. Prostředí vyžaduje explicitní konverzaci a koncový bod určený pro agenta; nenahrazujte jej koncovým bodem Responses na úrovni projektu ani `previous_response_id`.

### Nasazení hostovaného agenta

Hostovaný agent spouští váš kód frameworku ve Foundry. Na rozdíl od výše uvedeného příkladu s prompt agentem tato možnost zabaluje a nasazuje kód aplikace a vyžaduje roli **Foundry Project Manager** kompatibilní projektový/model a předpoklady pro hostované agenty, například Application Insights. Postupujte podle [rychlého startu pro hostované agenty](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jeho [ukázky Responses v Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) pro aktuální kompletní postup vytvoření, nasazení, vyvolání a vyčištění.

Stávající ukázka [LangGraph Responses host v lekci 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ukazuje, jak může kód frameworku lokálně obsluhovat protokol Responses; sama o sobě ale nepředstavuje nasazení ve Foundry. Viz [lekci 16](../16-deploying-scalable-agents/README.md) s postupy pro produkční nasazení.

### Základní koncepty

- **Verze agenta**: model, pokyny a nástroje uložené ve Foundry. Pokud na agenta odkazujete podle názvu, služba při každém tahu použije tuto definici.
- **Konverzace**: historie na straně služby sdílená oběma voláními. Opětovné použití jejího ID umožňuje asistentovi pro výběr jídel porozumět tomu, na co odkazuje zájmeno „to“.
- **Odpověď**: výsledek jednoho tahu, který může obsahovat text a volání nástrojů. Pro textovou odpověď si přečtěte `output_text` .

Viz [rychlý start pro prompt agenty v Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) s informacemi o životním cyklu služby a příklady v dalších jazycích.

**Případy použití**: Microsoft Foundry Agent Service je navržený pro podnikové aplikace, které vyžadují zabezpečené, škálovatelné a flexibilní nasazování agentů AI.

## Jaký je mezi těmito přístupy rozdíl?
 
Zdá se, že se překrývají, ale v jejich návrhu, možnostech a zamýšlených případech použití jsou některé klíčové rozdíly:
 
- **Microsoft Agent Framework (MAF)**: je sada SDK připravená pro produkční použití k vytváření agentů AI. Nabízí zjednodušené rozhraní API pro vytváření agentů s voláním nástrojů, správou konverzací a integrací s identitou Azure.
- **Microsoft Foundry Agent Service**: je platforma a služba pro nasazování agentů v Microsoft Foundry. Nabízí integrované připojení ke službám, jako jsou Azure OpenAI, Azure AI Search, Bing Search a spouštění kódu.
 
Stále si nejste jistí, kterou možnost zvolit?

### Případy použití
 
Podívejme se, zda vám můžeme pomoci probráním několika běžných případů použití:
 
> Otázka: Vytvářím produkční aplikace s agenty AI a chci rychle začít.
>

>Odpověď: Microsoft Agent Framework je skvělá volba. Nabízí jednoduché rozhraní API ve stylu Pythonu prostřednictvím `FoundryChatClient` kterého můžete pomocí několika řádků kódu definovat agenty s nástroji a pokyny.

>Otázka: Potřebuji nasazení podnikové úrovně s integracemi Azure, jako jsou Search a spouštění kódu.
>
> A: Microsoft Foundry Agent Service je nejvhodnější volba. Jde o platformní službu, která nabízí integrované funkce pro více modelů, Azure AI Search, Bing Search a Azure Functions. Usnadňuje vytváření agentů na portálu Foundry a jejich nasazování ve velkém měřítku.
 
> Otázka: Pořád v tom mám zmatek, dejte mi prostě jednu možnost
>
> Odpověď: Začněte vytvářet agenty pomocí Microsoft Agent Framework a až je budete potřebovat nasadit a provozovat v produkčním prostředí ve velkém měřítku, použijte Microsoft Foundry Agent Service. Tento přístup vám umožní rychle vylepšovat logiku agentů a zároveň nabízí jasnou cestu k nasazení v podnikovém prostředí.
 
Shrňme si klíčové rozdíly v tabulce:

| Framework | Zaměření | Základní koncepty | Případy použití |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Zjednodušená sada SDK pro agenty s voláním nástrojů | Agenti, nástroje, Azure Identity | Vytváření AI agentů, používání nástrojů, vícekrokové pracovní postupy |
| Microsoft Foundry Agent Service | Flexibilní modely, zabezpečení pro podniky, generování kódu, volání nástrojů | Modularita, spolupráce, orchestrace procesů | Zabezpečené, škálovatelné a flexibilní nasazování AI agentů |

## Typy agentů Microsoftu v kostce

Microsoft třídí agenty podle platformy, takže stejné slovo může označovat různé možnosti. Začněte jednou otázkou: **kdo řídí orchestraci a běhové prostředí — Microsoft, nebo vy?** Orchestrace znamená rozhodování o tom, co se stane dál: zavolá se model, použije nástroj nebo se deleguje práce. Běhové prostředí je prostředí, které tyto kroky provádí.

Tuto otázku oddělte od typů agentů založených na chování z lekce 01. Cestovní asistent zaměřený na cíle může využívat několik různých platforem Microsoftu. Tady vybíráte, jak ho vytvářet a provozovat, nikoli neměníte jeho cíl. Nejprve se rozhodněte, jak velkou část provádění agenta potřebujete řídit, a pak porovnejte možnosti platforem.

### Microsoft 365 Copilot

Pokud vaši uživatelé pracují v Microsoft 365 Copilot, vybírejte mezi rozšířením vlastního modulu Copilotu a připojením agenta s vlastním modulem. Oba přístupy umožní používat agenta tam, kde lidé pracují; důležitý rozdíl spočívá v tom, kdo řídí jeho modely a orchestraci.

| Typ | Co to je | Kdo ho provozuje | Vytváření pomocí |
| --- | --- | --- | --- |
| Deklarativní agent | Přidává vaše pokyny, znalosti a akce do orchestrace a modelů Copilotu. Přebírá požadavky Microsoft 365 na zabezpečení, dodržování předpisů a zodpovědnou AI. | Modul v Microsoft 365 provozuje Microsoft. Není třeba agenta hostovat zvlášť. | Agent Builder nebo Copilot Studio; pro podporované scénáře profesionálního programování se v současnosti doporučuje Work IQ Dev Tools. |
| Agent s vlastním modulem | Umožňuje vybrat modely, orchestraci, znalosti a dovednosti pro složité, autonomní scénáře nebo scénáře spolupráce agentů. | Zvolený modul běží mimo integrovanou orchestraci Copilotu. Vlastní řešení je nutné hostovat mimo Microsoft 365; Copilot Studio nabízí spravovanou možnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nevybírejte pouze podle aplikace, ve které se agent zobrazuje. Prostředí v Teams nebo Outlooku automaticky neznamená, že jde o deklarativního agenta. Pokud za tímto prostředím potřebujete vlastní modely a orchestraci, zvažte raději agenta s vlastním modulem. U vlastního modulu také odpovídáte za to, že vaše řešení splňuje požadavky na zabezpečení, dodržování předpisů a zodpovědnou AI.

### Microsoft Foundry Agent Service

V Azure nabízí Foundry Agent Service podobnou volbu mezi konfigurací a kódem. Pokud vám vyhovují pokyny, model a nástroje, zvolte agenta s pokyny. Pokud vaše aplikace potřebuje dodat framework a orchestraci, zvolte hostovaného agenta.

| Typ | Co to je | Kdo ho provozuje | Zvolte ho, když |
| --- | --- | --- | --- |
| Agent s pokyny | Verzovaná konfigurace modelu, pokynů a nástrojů, která se vyvolává prostřednictvím Responses API. | Foundry zajišťuje orchestraci a běhové prostředí. | Chcete nejrychlejší cestu bez nasazování kódu pro orchestraci. |
| Agent s pokyny a Microsoft Copilot harness (verze Preview) | Stejný typ agenta s pokyny, ale s volitelným spravovaným běhovým prostředím harness. | Foundry zajišťuje běh harness a jeho izolovaného pracovního prostoru. | Potřebujete podporovanou vícekrokovou práci se soubory, nástroji nebo dovednostmi a přijímáte omezení verze Preview. |
| Hlasový agent s pokyny | Hlasový agent v reálném čase připojený prostřednictvím Voice Live. | Foundry spravuje hlasovou orchestraci. | Potřebujete hlasovou interakci, aniž byste hostovali hlasovou orchestraci. |
| Hostovaný agent | Váš kód a framework, například Microsoft Agent Framework nebo LangGraph, spuštěný v kontejneru. | Řídíte logiku agenta; Foundry zajišťuje koncový bod, identitu, škálování a monitorovatelnost. | Potřebujete vlastní framework, stav, middleware nebo orchestraci více agentů. Tato cesta slouží k nasazení kódu Agent Framework v tomto kurzu. |

Volání Foundry nevyžaduje uloženého agenta. Pokud vaše aplikace při každém požadavku dodává model, pokyny a nástroje, volejte přímo Responses API. Tuto možnost nezaměňujte s uloženým agentem s pokyny: definice agenta je v aplikaci, nikoli ve verzovaném prostředku agenta Foundry.

> [!NOTE]
> Deklarativní pracovní postupy Foundry (verze Preview) budou vyřazeny 1. prosince 2026. Místo nich použijte orchestraci založenou na kódu s Microsoft Agent Framework. Toto vyřazení se netýká orchestrace založené na kódu u hostovaných agentů. Viz pokyny k [migraci pracovních postupů](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — běhové prostředí, nikoli nový typ agenta

Harness je modul kolem modelu, který řídí smyčku agenta. Microsoft Copilot harness **Microsoft Copilot harness (ve verzi Preview)** za běhu rozhoduje o dalším kroku, volá nástroje, uplatňuje dovednosti, pracuje se soubory v izolovaném prostředí a deleguje úlohy na podřízené agenty. Tuto smyčku i izolované prostředí provozuje Microsoft; vy dodáváte znalosti, dovednosti a nástroje.

**Ve Foundry (veřejnou verzi Preview)**, oznámili 28. října 2026 a harness je volitelným běhovým prostředím pro agenty s pokyny. Váš prostředek zůstává agentem s pokyny a stále ho vyvoláváte prostřednictvím Responses API. Výběrem tohoto běhového prostředí se z agenta nestane hostovaný agent.

Přidává integrované nástroje pro práci se souborovým systémem, shellem, načítání webového obsahu a podřízenými agenty, spolu s podporovanými nástroji MCP a opakovaně použitelnými dovednostmi zabalenými jako složky s `SKILL.md`. Každá konverzace dostane samostatný izolovaný pracovní prostor. Propojte tuto myšlenku s tématem [inženýrství kontextu v lekci 12](../12-context-engineering/README.md): dovednosti agentovi poskytují opakovaně použitelné postupy a související kontext pro práci.

**V Copilot Studio (ve verzi Preview)**, je harness alternativou ke standardnímu harness. Agenta popisujete přirozeným jazykem, místo abyste vytvářeli explicitní témata konverzace. Dovednosti nahrazují nástroje pokynů, hooky nahrazují témata a interpret kódu je integrovaný. Paměť (ve verzi Preview) doplňuje kontext z předchozích interakcí; základní koncepty paměti najdete v [lekci 13](../13-agent-memory/README.md) . Vytváření, testování, vyhodnocování a používání těchto agentů může podle účtování založeného na využití spotřebovávat kredity Copilot.

Před výběrem ověřte omezení verze Preview. Ve Foundry vyberte harness pouze při vytváření agenta; existujícího agenta nelze přepnout a použití vlastního modelu není podporováno. V Copilot Studio se také vybírá při vytváření, současná dokumentace však podporuje vytvoření agenta s harness z agenta se standardním harness; přechod zpět podporován není. Nepředpokládejte, že obě platformy nabízejí stejné možnosti migrace. Microsoft nedoporučuje harness ve verzi Preview ve Foundry pro produkční úlohy.

### Co bych měl zvolit?

> Otázka: Můj agent je v Teams nebo Outlooku a chci, aby všechno provozoval Microsoft.
>
> Odpověď: Zvolte deklarativního agenta využívajícího modul Microsoft 365 Copilot.

> Otázka: Chci v Azure co nejrychleji vytvořit spravovaného agenta.
>
> Odpověď: Začněte s agentem s pokyny ve Foundry.

> Otázka: Můj agent s pokyny potřebuje vícekrokovou práci se soubory, nástroji a dovednostmi a nevadí mi verze Preview.
>
> Odpověď: Zvažte agenta s pokyny a Microsoft Copilot harness (ve verzi Preview).

> Otázka: Potřebuji vlastní framework, stav, middleware nebo orchestraci více agentů.
>
> Odpověď: Zvolte hostovaného agenta ve Foundry.

> Otázka: Potřebuji vlastní modely a orchestraci, ale uživatelé se s agentem setkávají v Microsoft 365 Copilot.
>
> Odpověď: Zvolte agenta s vlastním modulem.

Orientační pravidlo: **Chcete, aby „mozek“ provozoval Microsoft? Deklarativní agent nebo agent s pokyny. Potřebujete řídit „mozek“ sami? Agent s vlastním modulem nebo hostovaný agent.** „Mozkem“ se zde myslí orchestrace, nikoli pouze výběr modelu.

### Ověření znalostí

**1. Je Microsoft Copilot harness nový typ agenta?**

<details>
<summary>Odpověď</summary>

Ne. Jde o volbu běhového prostředí; agent s pokyny ve Foundry zůstává agentem s pokyny.
</details>

**2. Který typ agenta ve Foundry nasazuje kód Microsoft Agent Framework?**

<details>
<summary>Odpověď</summary>

Hostovaný agent.
</details>

**3. Který typ agenta Microsoft 365 používá vlastní orchestraci Copilotu?**

<details>
<summary>Odpověď</summary>

Deklarativní agent.
</details>

## Mohu přímo integrovat své stávající nástroje z ekosystému Azure, nebo potřebuji samostatná řešení?

Odpověď zní ano: své stávající nástroje z ekosystému Azure můžete integrovat přímo, zejména s Microsoft Foundry Agent Service, který byl navržen tak, aby bezproblémově spolupracoval s ostatními službami Azure. Můžete například integrovat Bing, Azure AI Search a Azure Functions. K dispozici je také hluboká integrace s Microsoft Foundry.

Microsoft Agent Framework se integruje se službami Azure také prostřednictvím `FoundryChatClient` a Azure identity, takže můžete služby Azure volat přímo z nástrojů agenta.

## Ukázkové kódy

U notebooku Foundry dokončete [nastavení kurzu a kontroly přihlášení](../00-course-setup/README.md#verify-your-setup). Samostatný notebook Azure OpenAI volá model přímo; úspěšné spuštění tohoto notebooku neověřuje přístup k vašemu projektu Foundry.

- Cvičení na portálu: [Vytvoření agenta v Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Vytvoření a vyvolání agenta s pokyny ve Foundry pomocí Copilot harness (verze Preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Nasazení agenta Agent Framework jako hostovaného agenta](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Máte další otázky k frameworkům pro AI agenty?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky o AI agentech.

## Reference

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Přehled Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Porovnání deklarativních agentů Microsoft 365 Copilot a agentů s vlastním modulem</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Přehled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti s pokyny v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Nasazení hostovaného agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Ukázka hostovaného agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Použití Microsoft Copilot harness s agenty s pokyny (verze Preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Oznámení Microsoft Copilot harness ve Foundry (28. října 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness v Copilot Studio (verze Preview)</a>

## Předchozí lekce

[Úvod do AI agentů a případů jejich použití](../01-intro-to-ai-agents/README.md)

## Další lekce

[Principy návrhových vzorů pro agentní systémy](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->