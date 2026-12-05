[![Istraživanje okvira za AI agente](../../../translated_images/hr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite na gornju sliku za pregled video lekcije)_

# Istražite okvire za AI agente

Okviri za AI agente su softverske platforme osmišljene da olakšaju izradu, implementaciju i upravljanje AI agentima. Ti okviri pružaju programerima unaprijed izgrađene komponente, apstrakcije i alate koji pojednostavljuju razvoj složenih AI sustava.

Ti okviri pomažu programerima da se usredotoče na jedinstvene aspekte svojih aplikacija pružajući standardizirane pristupe uobičajenim izazovima u razvoju AI agenata. Poboljšavaju skalabilnost, pristupačnost i učinkovitost u izgradnji AI sustava.

## Uvod

Ova lekcija će obuhvatiti:

- Što su okviri za AI agente i što omogućuju programerima da postignu?
- Kako timovi mogu koristiti ove okvire za brzo prototipiranje, iteraciju i poboljšanje sposobnosti svojih agenata?
- Koje su razlike između okvira i alata koje je kreirao Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> i <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mogu li integrirati postojeće alate iz svoje Azure okoline izravno ili trebam zasebna rješenja?
- Što je Microsoft Foundry Agent Service i kako mi to pomaže?
- Koje vrste Microsoft agenata odgovaraju vašim potrebama i kako Microsoft Copilot harness (preview) mijenja runtime?

## Ciljevi učenja

Ciljevi ove lekcije su vam pomoći razumjeti:

- Ulogu okvira za AI agente u razvoju AI.
- Kako iskoristiti okvire za AI agente za izgradnju inteligentnih agenata.
- Ključne sposobnosti koje omogućuju okviri za AI agente.
- Razlike između Microsoft Agent Frameworka i Microsoft Foundry Agent Service.
- Kako odabrati vrste Microsoft agenata na temelju tko upravlja orkestracijom i runtimeom, te razlikovati agent tip od Microsoft Copilot harnessa (preview).

## Što su okviri za AI agente i što omogućuju programerima?

Tradicionalni AI okviri mogu vam pomoći integrirati AI u vaše aplikacije i učiniti ih boljima na sljedeće načine:

- **Personalizacija**: AI može analizirati ponašanje korisnika i preference za pružanje personaliziranih preporuka, sadržaja i iskustava.
Primjer: Streaming usluge poput Netflixa koriste AI za sugeriranje filmova i emisija na temelju povijesti gledanja, čime se povećava angažman i zadovoljstvo korisnika.
- **Automatizacija i učinkovitost**: AI može automatizirati repetitivne zadatke, pojednostaviti radne procese i poboljšati operativnu učinkovitost.
Primjer: Aplikacije za korisničku službu koriste AI chatbote za obradu uobičajenih upita, smanjujući vrijeme odgovora i oslobađajući ljudske agente za složenija pitanja.
- **Poboljšano korisničko iskustvo**: AI može unaprijediti cjelokupno korisničko iskustvo pružajući inteligentne značajke poput prepoznavanja glasa, obrade prirodnog jezika i prediktivnog teksta.
Primjer: Virtualni asistenti poput Siri i Google Assistanta koriste AI za razumijevanje i odgovaranje na glasovne naredbe, olakšavajući korisnicima interakciju s uređajima.

### Sve to zvuči odlično, zar ne? Zašto onda trebamo okvir za AI agente?

Okviri za AI agente predstavljaju nešto više od običnih AI okvira. Dizajnirani su za omogućavanje stvaranja inteligentnih agenata koji mogu komunicirati s korisnicima, drugim agentima i okolinom kako bi postigli specifične ciljeve. Ti agenti mogu pokazivati autonomno ponašanje, donositi odluke i prilagođavati se promjenjivim uvjetima. Pogledajmo neke ključne sposobnosti koje omogućuju okviri za AI agente:

- **Suradnja i koordinacija agenata**: Omogućuju stvaranje više AI agenata koji mogu zajedno raditi, komunicirati i koordinirati se za rješavanje složenih zadataka.
- **Automatizacija i upravljanje zadacima**: Pružaju mehanizme za automatizaciju višestepenih radnih tokova, delegiranje zadataka i dinamičko upravljanje zadacima među agentima.
- **Kontekstualno razumijevanje i prilagodba**: Opremiti agente sposobnošću razumijevanja konteksta, prilagodbe na promjenjive uvjete i donošenja odluka temeljenih na informacijama u stvarnom vremenu.

Ukratko, agenti vam omogućuju više, podižu automatizaciju na višu razinu, stvaraju inteligentnije sustave koji se mogu prilagođavati i učiti iz svoje okoline.

## Kako brzo prototipirati, iterirati i poboljšavati sposobnosti agenta?

Ovo je brzo mijenjajuće područje, ali postoje neke stvari koje su zajedničke većini AI okvira za agente koje vam mogu pomoći brzo prototipirati i iterirati, konkretnije modularni dijelovi, alati za suradnju i učenje u stvarnom vremenu. Pogledajmo ih:

- **Koristite modularne komponente**: AI SDK-ovi nude unaprijed izgrađene komponente poput AI i memorijskih konektora, poziva funkcija putem prirodnog jezika ili dodataka za kod, predložaka upita i drugo.
- **Iskoristite alate za suradnju**: Dizajnirajte agente s određenim ulogama i zadacima, omogućujući im testiranje i usavršavanje suradničkih radnih procesa.
- **Učite u stvarnom vremenu**: Implementirajte povratne petlje gdje agenti uče iz interakcija i dinamički prilagođavaju svoje ponašanje.

### Koristite modularne komponente

SDK-ovi poput Microsoft Agent Frameworka nude unaprijed izgrađene komponente poput AI konektora, definicija alata i upravljanje agentima.

**Kako timovi mogu koristiti ovo**: Timovi mogu brzo sastaviti te komponente za izradu funkcionalnog prototipa bez početka od nule, što omogućava brzo eksperimentiranje i iteraciju.

**Kako to funkcionira u praksi**: Možete koristiti unaprijed izrađen parser za izvlačenje informacija iz korisničkog unosa, memorijsku modul za pohranu i dohvat podataka i generator prompta za interakciju s korisnicima, sve bez potrebe za izgradnjom tih komponenti od početka.

**Primjer koda**. Pogledajmo primjer kako koristiti Microsoft Agent Framework s `FoundryChatClient` da model odgovori na korisnički unos pozivajući alat:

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

Iz ovog primjera možete vidjeti kako iskoristiti unaprijed izrađen parser za izvlačenje ključnih informacija iz korisničkog unosa, poput polazišta, odredišta i datuma zahtjeva za rezervaciju leta. Ovaj modularni pristup omogućava vam fokus na visokorazinski logiku.

### Iskoristite alate za suradnju

Okviri poput Microsoft Agent Frameworka olakšavaju stvaranje više agenata koji mogu surađivati.

**Kako timovi mogu koristiti ovo**: Timovi mogu dizajnirati agente s određenim ulogama i zadacima, omogućujući im testirati i usavršavati suradničke radne procese i poboljšati ukupnu učinkovitost sustava.

**Kako to funkcionira u praksi**: Možete stvoriti tim agenata gdje svaki agent ima specijaliziranu funkciju, poput dohvaćanja podataka, analize ili donošenja odluka. Ti agenti mogu komunicirati i dijeliti informacije za postizanje zajedničkog cilja, poput odgovaranja na korisnički upit ili izvršavanja zadatka.

**Primjer koda (Microsoft Agent Framework)**:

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

U prethodnom kodu vidite kako možete stvoriti zadatak koji uključuje više agenata koji zajedno analiziraju podatke. Svaki agent izvršava specifičnu funkciju, a zadatak se provodi koordinacijom agenata za postizanje željenog rezultata. Stvaranjem posvećenih agenata s specijaliziranim ulogama možete poboljšati učinkovitost i izvedbu zadatka.

### Učite u stvarnom vremenu

Napredni okviri pružaju mogućnosti za razumijevanje konteksta i prilagodbu u stvarnom vremenu.

**Kako timovi mogu koristiti ovo**: Timovi mogu implementirati povratne petlje gdje agenti uče iz interakcija i dinamički prilagođavaju svoje ponašanje, što dovodi do kontinuiranog poboljšanja i usavršavanja sposobnosti.

**Kako to funkcionira u praksi**: Agenti mogu analizirati povratne informacije korisnika, podatke o okolišu i rezultate zadataka za ažuriranje svoje baze znanja, prilagodbu algoritama donošenja odluka i poboljšanje performansi tijekom vremena. Ovaj iterativni proces učenja omogućava agentima prilagodbu promjenjivim uvjetima i korisničkim preferencijama, povećavajući ukupnu učinkovitost sustava.

## Koje su razlike između Microsoft Agent Frameworka i Microsoft Foundry Agent Service?

Postoji mnogo načina za usporedbu ovih pristupa, ali pogledajmo ključne razlike u pogledu dizajna, sposobnosti i ciljnih slučajeva upotrebe:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pruža pojednostavljeni SDK za izgradnju AI agenata koristeći `FoundryChatClient`. Omogućuje programerima stvaranje agenata koji koriste Azure OpenAI modele s ugrađenim pozivima alata, upravljanjem razgovorima i sigurnošću razine poduzeća putem Azure identiteta.

**Slučajevi upotrebe**: Izgradnja AI agenata spremnih za proizvodnju s upotrebom alata, višestepenim radnim tokovima i scenarijima integracije poduzeća.

Evo nekoliko važnih osnovnih koncepata Microsoft Agent Frameworka:

- **Agenti**. Agent se kreira putem `FoundryChatClient` i konfigurira s imenom, uputama i alatima. Agent može:
  - **Obrađivati korisničke poruke** i generirati odgovore koristeći Azure OpenAI modele.
  - **Automatski pozivati alate** na temelju konteksta razgovora.
  - **Održavati stanje razgovora** kroz više interakcija.

  Evo isječak koda koji pokazuje kako stvoriti agenta:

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Alati**. Okvir podržava definiranje alata kao Python funkcija koje agent može automatski pozivati. Alati se registriraju pri stvaranju agenta:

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

- **Koordinacija više agenata**. Možete kreirati više agenata sa različitim specijalizacijama i koordinirati njihov rad:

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

- **Integracija Azure identiteta**. Okvir koristi `AzureCliCredential` (ili `DefaultAzureCredential`) za sigurnu, bezključnu autentifikaciju, eliminirajući potrebu upravljanja API ključevima izravno.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (prije Azure AI Agent Service) je upravljana platforma za izgradnju, implementaciju i skaliranje agenata. Podržava prompt agente, glasovne prompt agente i hostane agente, s podrškom za modele i alate iz Microsoft Foundry.

Foundry pruža identitet, skaliranje i vidljivost. Izbor vrste agenta određuje hoće li Foundry upravljati orkestracijom ili ćete pokretati vlastiti kod agenta.

Ovaj tečaj koristi Microsoft Agent Framework s Foundry Agent Service V2. Implementirajte svoj kod okvira kao hostanog agenta kada želite hosting kojim upravlja Foundry.

Status pregleda ovisi o sposobnosti. Microsoft Copilot harness (preview) je opcionalni runtime, a ne status cijele usluge.

Isječci iz SDK-a i koncepti thread/run ispod ilustriraju stariji Agent Service API, a ne V2 Responses API sloj tečaja. Koristite povezanu [trenutnu dokumentaciju za prompt-agente](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) za taj model. Stariji primjer stvara agenta s alatima koje definira korisnik:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Osnovni koncepti

Microsoft Foundry Agent Service ima sljedeće osnovne koncepte:

- **Agent**. Microsoft Foundry Agent Service integrira se s Microsoft Foundry. Unutar Microsoft Foundry, AI agent djeluje kao "pametan" mikroservis koji se može koristiti za odgovore na pitanja (RAG), izvršavanje radnji ili potpunu automatizaciju radnih tokova. To postiže kombiniranjem moći generativnih AI modela s alatima koji mu omogućuju pristup i interakciju sa stvarnim izvorima podataka. Evo primjera agenta:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    U ovom primjeru, agent je kreiran s modelom `gpt-5-mini`, imenom `my-agent` i uputama `You are helpful agent`. Agent je opremljen alatima i resursima za izvršavanje zadataka tumačenja koda.

- **Thread i poruke**. Thread je još jedan važan koncept. Predstavlja razgovor ili interakciju između agenta i korisnika. Threadovi se koriste za praćenje napretka razgovora, pohranu kontekstualnih informacija i upravljanje stanjem interakcije. Evo primjera threada:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    U prethodnom kodu stvara se thread. Zatim se šalje poruka u thread. Pozivanjem `create_and_process_run` agentu se traži da izvrši rad na threadu. Na kraju, poruke se dohvaćaju i bilježe kako bi se vidio odgovor agenta. Poruke ukazuju na napredak razgovora između korisnika i agenta. Također je važno razumjeti da poruke mogu biti različitih tipova poput teksta, slike ili datoteke, što znači da je rad agenta rezultirao na primjer slikom ili tekstualnim odgovorom. Kao programer tada možete koristiti ove informacije za daljnju obradu odgovora ili njegovo prikazivanje korisniku.

- **Integrira se s Microsoft Agent Frameworkom**. Microsoft Foundry Agent Service radi besprijekorno s Microsoft Agent Frameworkom, što znači da možete graditi agente koristeći `FoundryChatClient` i implementirati ih preko Agent Service za produkcijske scenarije.

**Slučajevi upotrebe**: Microsoft Foundry Agent Service dizajniran je za enterprise aplikacije koje zahtijevaju sigurnu, skalabilnu i fleksibilnu implementaciju AI agenata.

## Koja je razlika između ovih pristupa?

Zvuči kao da postoji preklapanje, ali postoje važne razlike u dizajnu, sposobnostima i ciljanim slučajevima upotrebe:

- **Microsoft Agent Framework (MAF)**: Je SDK spreman za proizvodnju za izgradnju AI agenata. Pruža pojednostavljeni API za stvaranje agenata s pozivom alata, upravljanjem razgovorima i integracijom Azure identiteta.
- **Microsoft Foundry Agent Service**: Je platforma i usluga za implementaciju u Microsoft Foundry za agente. Nudi ugrađenu povezivost sa servisima poput Azure OpenAI, Azure AI Search, Bing Search i izvršavanjem koda.

Još niste sigurni koji odabrati?

### Slučajevi upotrebe

Pogledajmo možemo li vam pomoći kroz neke uobičajene slučajeve upotrebe:

> P: Izrađujem proizvodne AI agenta aplikacije i želim brzo započeti
>

>O: Microsoft Agent Framework je izvrstan izbor. Pruža jednostavan, Pythonic API putem `FoundryChatClient` koji vam omogućava definiranje agenata s alatima i uputama u samo nekoliko redaka koda.

>P: Trebam enterprise implementaciju s Azure integracijama poput Search i izvršavanjem koda
>
> O: Microsoft Foundry Agent Service je najbolji izbor. To je platforma koja pruža ugrađene mogućnosti za više modela, Azure AI Search, Bing Search i Azure Functions. Olakšava vam izradu agenata u Foundry portalu i njihovu implementaciju u velikom opsegu.

> P: Još sam zbunjen, dajte mi samo jednu opciju
>
> O: Počnite s Microsoft Agent Frameworkom za izradu svojih agenata, a zatim koristite Microsoft Foundry Agent Service kada trebate implementirati i skalirati ih u produkciji. Ovaj pristup omogućava brzu iteraciju na logici agenata uz jasan put prema implementaciji u poduzeću.

Sažmimo ključne razlike u tablici:

| Okvir | Fokus | Osnovni koncepti | Slučajevi upotrebe |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Pojednostavljeni SDK za agente s pozivanjem alata | Agenti, Alati, Azure identitet | Izgradnja AI agenata, korištenje alata, višestupanjski radni tokovi |
| Microsoft Foundry Agent Service | Fleksibilni modeli, sigurnost za poduzeća, generiranje koda, pozivanje alata | Modularnost, Suradnja, Orkestracija procesa | Sigurno, skalabilno i fleksibilno implementiranje AI agenata |

## Microsoft tipovi agenata na prvi pogled

Microsoft klasificira agente prema platformi, tako da ista riječ može opisivati različite opcije. Počnite jednim pitanjem: **tko kontrolira orkestraciju i runtime — Microsoft ili vi?** Orkestracija znači odlučivanje što slijedi: pozvati model, koristiti alat ili delegirati posao. Runtime je okruženje koje izvršava te korake.

Ostavite to pitanje odvojeno od tipova agenata temeljenih na ponašanju iz Lekcije 01. Putni asistent temeljen na cilju može koristiti nekoliko različitih Microsoft platformi. Ovdje birate kako ga izgraditi i pokrenuti, ne mijenjate njegov cilj. Najprije odlučite koliko treba preuzeti izvršenje agenta, zatim usporedite opcije platforme.

### Microsoft 365 Copilot

Ako vaši korisnici rade u Microsoft 365 Copilotu, birajte između proširenja Copilotovog vlastitog motora i povezivanja agenta s vlastitim motorom. Oba pristupa mogu postaviti agenta tamo gdje ljudi rade; važna razlika je tko upravlja njegovim modelima i orkestracijom.

| Tip | Što je | Tko ga pokreće | Izgrađeno s |
| --- | --- | --- | --- |
| Deklarativni agent | Dodaje vaše upute, znanje i radnje orkestratoru i modelima Copilota. Nasljeđuje sigurnost, usklađenost i zahtjeve Responsible AI iz Microsoft 365. | Microsoft pokreće motor u Microsoft 365. Nema dodatnog hostinga agenta. | Agent Builder ili Copilot Studio; Work IQ Dev Tools su trenutačno preporuka za podržane pro-code scenarije. |
| Agent s prilagođenim motorom | Omogućava vam izbor modela, orkestracije, znanja i vještina za složene, autonomne ili agent-agent scenarije. | Vaš odabrani motor radi izvan Copilotove ugrađene orkestracije. Prilagođena rješenja zahtijevaju hosting izvan Microsoft 365; Copilot Studio nudi upravljanu opciju. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nemojte birati samo prema aplikaciji u kojoj agent pojavljuje se. Iskustvo u Teams ili Outlook ne znači automatski deklarativnog agenta. Ako vam trebaju vlastiti modeli i orkestracija iza tog iskustva, razmotrite umjesto toga agenta s prilagođenim motorom. S prilagođenim motorom ste također odgovorni za osiguranje da vaše rješenje zadovoljava sigurnosne, usklađenosne i Responsible AI zahtjeve.

### Microsoft Foundry Agent Service

U Azureu, Foundry Agent Service nudi sličan izbor između konfiguracije i koda. Odaberite prompt agenta kad upute, model i alati opisuju što trebate. Odaberite hostiranog agenta kad vaša aplikacija treba isporučiti okvir i orkestraciju.

| Tip | Što je | Tko ga pokreće | Odaberite kad |
| --- | --- | --- | --- |
| Prompt agent | Verzija konfiguracije modela, uputa i alata, pozvana preko Responses API-ja. | Foundry upravlja orkestracijom i runtimeom. | Želite najbrži put bez implementacije koda orkestracije. |
| Voice-based prompt agent | Agent za glasovno upravljanje u stvarnom vremenu povezan preko Voice Live. | Foundry upravlja glasovnom orkestracijom. | Trebate govorne interakcije bez hostinga glasovne orkestracije. |
| Hostirani agent | Vaš kod i okvir, npr. Microsoft Agent Framework ili LangGraph, koji rade u kontejneru. | Vi posjedujete logiku agenta; Foundry osigurava endpoint, identitet, skaliranje i promatranje. | Trebate vlastiti okvir, stanje, middleware ili višestruku orkestraciju agenata. Ovo je put implementacije za kod Agent Framework tečaja. |

Pozivanje Foundryja ne zahtijeva spremljenog agenta. Pozovite Responses API izravno ako vaša aplikacija na svakom zahtjevu isporučuje model, upute i alate. Ovu opciju razlikujte od spremljenog prompt agenta: definicija agenta živi u vašoj aplikaciji, a ne u verzioniranom Foundry agent resursu.

> [!NOTE]
> Foundry deklarativni radni tokovi (pregled) ukinuti su 1. prosinca 2026. Koristite orkestraciju temeljenu na kodu s Microsoft Agent Frameworkom umjesto toga. Ovo ukidanje ne utječe na orkestraciju temeljenu na kodu u hostiranim agentima. Pogledajte [upute za migraciju radnog toka](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime, a ne novi tip agenta

Harness je motor oko modela koji pokreće agentsku petlju. **Microsoft Copilot harness (pregled)** odlučuje koji je sljedeći korak u runtimeu, poziva alate, primjenjuje vještine, radi s datotekama u sandboxu i delegira zadatke podagentima. Microsoft pokreće tu petlju i sandbox; vi isporučujete znanje, vještine i alate.

**U Foundryju (javni pregled)**, najavljenom 28. listopada 2026., harness je opcijski runtime za prompt agente. Vaš resurs ostaje prompt agent i dalje ga pozivate preko Responses API-ja. Odabir ovog runtimea ne pretvara vašeg agenta u hostiranog agenta.

Dodaje ugrađene alate za datotečni sustav, shell, web-fetch i podagente, uz podržane MCP alate i višekratne vještine zapakirane kao mape s `SKILL.md`. Svaki razgovor dobiva zaseban sandboxirani radni prostor. Povežite ovu ideju s [inženjerstvom konteksta u Lekciji 12](../12-context-engineering/README.md): vještine agentu daju višekratne procedure i podršku kontekstu za rad.

**U Copilot Studiju (pregled)**, harness je alternativa standardnom harnessu. Opisujete agenta u prirodnom jeziku umjesto da izrađujete eksplicitne teme razgovora. Vještine zamjenjuju prompt alate, hooks zamjenjuju teme, a ugrađen je interpretator koda. Memory (pregled) dodaje kontekst iz prethodnih interakcija; pogledajte [Lekciju 13](../13-agent-memory/README.md) za temeljne koncepte memorije. Izgradnja, testiranje, evaluacija i korištenje ovih agenata može trošiti Copilot kredite putem naplate prema upotrebi.

Prije odabira provjerite granice pregleda. U Foundryju odaberite harness samo pri stvaranju agenta; ne možete promijeniti postojeći agent, a opcija donosite-svoj-model nije podržana. U Copilot Studiju također birate prilikom stvaranja, ali trenutna dokumentacija podržava stvaranje harness-pokretanog agenta iz standardnog harness agenta; povratak nije podržan. Nemojte pretpostaviti da dvije platforme imaju identične opcije migracije. Microsoft ne preporučuje Foundry harness pregled za produkcijske radne opterećenja.

### Koji da odaberem?

> P: Moj agent živi u Teamsu ili Outlooku, i želim da Microsoft pokreće sve.
>
> O: Odaberite deklarativnog agenta koristeći motor Microsoft 365 Copilota.

> P: Želim najbržeg upravljanog agenta u Azureu.
>
> O: Počnite s Foundry prompt agentom.

> P: Moj prompt agent treba višestupanjski rad s datotekama, alatima i vještinama, i pregled je OK.
>
> O: Razmotrite prompt agenta s Microsoft Copilot harnessom (pregled).

> P: Trebam vlastiti okvir, stanje, middleware ili višestruku orkestraciju agenata.
>
> O: Odaberite Foundry hostiranog agenta.

> P: Trebam vlastite modele i orkestraciju, ali korisnici susreću agenta u Microsoft 365 Copilotu.
>
> O: Odaberite agenta s prilagođenim motorom.

Pravilo: **Želite da Microsoft pokreće mozak? Deklarativni ili prompt agent. Trebate imati mozak? Agent s prilagođenim motorom ili hostirani agent.** Tu "mozak" znači orkestraciju, ne samo izbor modela.

### Provjera znanja

**1. Je li Microsoft Copilot harness novi tip agenta?**

<details>
<summary>Odgovor</summary>

Ne. To je izbor runtimea; Foundry prompt agent ostaje prompt agent.
</details>

**2. Koji Foundry tip agenta implementira Microsoft Agent Framework kod?**

<details>
<summary>Odgovor</summary>

Hostirani agent.
</details>

**3. Koji Microsoft 365 tip agenta koristi Copilotov vlastiti orkestrator?**

<details>
<summary>Odgovor</summary>

Deklarativni agent.
</details>

## Mogu li izravno integrirati svoje postojeće Azure ekosustavne alate ili trebam samostalna rješenja?

Odgovor je da, možete izravno integrirati svoje postojeće Azure ekosustavne alate, posebno s Microsoft Foundry Agent Service, jer je izgrađen za besprijekoran rad s drugim Azure uslugama. Na primjer, možete integrirati Bing, Azure AI Search i Azure Functions. Postoji i duboka integracija s Microsoft Foundryjem.

Microsoft Agent Framework također se integrira s Azure uslugama putem `FoundryChatClient` i Azure identiteta, omogućujući vam direktno pozivanje Azure usluga iz vaših alatnih skupova agenta.

## Primjeri koda

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Imate li dodatna pitanja o AI agent framework-ovima?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge učenike, sudjelovali na radnim satima i dobili odgovore na vaša pitanja o AI agentima.

## Reference

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled Microsoft Agent Frameworka</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Usporedba deklarativnih i agenata s prilagođenim motorom u Microsoft 365 Copilotu</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pregled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agenti u Microsoft Foundryju</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Korištenje Microsoft Copilot harnessa s prompt agentima (pregled)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Najava Microsoft Copilot harnessa u Foundryju (28. listopada 2026.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness u Copilot Studiju (pregled)</a>

## Prethodna lekcija

[Uvod u AI agente i primjere upotrebe agenata](../01-intro-to-ai-agents/README.md)

## Sljedeća lekcija

[Razumijevanje agentnih dizajnerskih obrazaca](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->