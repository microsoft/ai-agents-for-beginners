[![Istraživanje okvira za AI agente](../../../translated_images/hr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

# Istražite okvire za AI agente

Okviri za AI agente softverske su platforme osmišljene kako bi pojednostavnile izradu, implementaciju i upravljanje AI agentima. Ti okviri razvojnim inženjerima pružaju unaprijed izrađene komponente, apstrakcije i alate koji pojednostavnjuju razvoj složenih AI sustava.

Ti okviri razvojnim inženjerima pomažu da se usredotoče na jedinstvene aspekte svojih aplikacija tako što pružaju standardizirane pristupe uobičajenim izazovima u razvoju AI agenata. Povećavaju skalabilnost, pristupačnost i učinkovitost izrade AI sustava.

## Uvod 

U ovoj ćete lekciji naučiti:

- Što su okviri za AI agente i što omogućuju razvojnim inženjerima?
- Kako timovi mogu upotrijebiti te okvire za brzu izradu prototipa, iteraciju i poboljšanje mogućnosti svojih agenata?
- Koje su razlike između okvira i alata koje je izradio Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> i <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mogu li izravno integrirati postojeće alate iz svojeg ekosustava Azure ili mi trebaju samostalna rješenja?
- Što je Microsoft Foundry Agent Service i kako mi pomaže?
- Koje vrste Microsoftovih agenata odgovaraju vašim potrebama i kako Microsoft Copilot harness (pretpregled) mijenja vrijeme izvođenja?

## Ciljevi učenja

Ciljevi su ove lekcije pomoći vam da razumijete:

- ulogu okvira za AI agente u razvoju AI-ja.
- kako iskoristiti okvire za AI agente za izradu inteligentnih agenata.
- ključne mogućnosti koje omogućuju okviri za AI agente.
- razlike između Microsoft Agent Framework i Microsoft Foundry Agent Service.
- kako odabrati vrste Microsoftovih agenata ovisno o tome tko upravlja orkestracijom i vremenom izvođenja te kako razlikovati vrstu agenta od okruženja Microsoft Copilot (pretpregled).

## Što su okviri za AI agente i što omogućuju razvojnim inženjerima?

Tradicionalni okviri za AI mogu vam pomoći integrirati AI u aplikacije i poboljšati ih na sljedeće načine:

- **Personalizacija**: AI može analizirati ponašanje i preferencije korisnika kako bi pružio personalizirane preporuke, sadržaj i iskustva.
Primjer: Usluge strujanja sadržaja kao što je Netflix koriste AI za predlaganje filmova i serija na temelju povijesti gledanja, čime povećavaju angažman i zadovoljstvo korisnika.
- **Automatizacija i učinkovitost**: AI može automatizirati ponavljajuće zadatke, pojednostavniti tijekove rada i poboljšati operativnu učinkovitost.
Primjer: Aplikacije za korisničku podršku koriste chatbotove s umjetnom inteligencijom za rješavanje uobičajenih upita, čime skraćuju vrijeme odgovora i oslobađaju ljudske agente za složenije probleme.
- **Poboljšano korisničko iskustvo**: AI može poboljšati cjelokupno korisničko iskustvo pružanjem inteligentnih značajki kao što su prepoznavanje glasa, obrada prirodnog jezika i prediktivni unos teksta.
Primjer: Virtualni pomoćnici kao što su Siri i Google Assistant koriste AI za razumijevanje glasovnih naredbi i odgovaranje na njih, što korisnicima olakšava interakciju s uređajima.

### Sve to zvuči sjajno, zar ne? Zašto su nam onda potrebni okviri za AI agente?

Okviri za AI agente nude više od samih okvira za AI. Osmišljeni su kako bi omogućili izradu inteligentnih agenata koji mogu komunicirati s korisnicima, drugim agentima i okruženjem radi postizanja određenih ciljeva. Ti agenti mogu se ponašati autonomno, donositi odluke i prilagođavati se promjenjivim uvjetima. Pogledajmo neke ključne mogućnosti koje omogućuju okviri za AI agente:

- **Suradnja i koordinacija agenata**: Omogućuju izradu više AI agenata koji mogu zajedno raditi, komunicirati i koordinirati se radi rješavanja složenih zadataka.
- **Automatizacija i upravljanje zadacima**: Pružaju mehanizme za automatizaciju višekoračnih tijekova rada, delegiranje zadataka i dinamičko upravljanje zadacima među agentima.
- **Kontekstualno razumijevanje i prilagodba**: Omogućuju agentima razumijevanje konteksta, prilagodbu promjenjivim okruženjima i donošenje odluka na temelju informacija u stvarnom vremenu.

Ukratko, agenti vam omogućuju više mogućnosti: podižu automatizaciju na višu razinu i omogućuju izradu inteligentnijih sustava koji se mogu prilagođavati svojem okruženju i učiti iz njega.

## Kako brzo izraditi prototip, iterirati i poboljšati mogućnosti agenta?

Ovo se područje brzo mijenja, ali većina okvira za AI agente dijeli neke značajke koje vam mogu pomoći da brzo izradite prototip i iterirate, a to su modularne komponente, alati za suradnju i učenje u stvarnom vremenu. Pogledajmo ih pobliže:

- **Upotrebljavajte modularne komponente**: AI SDK-ovi nude unaprijed izrađene komponente kao što su poveznici za AI i memoriju, pozivanje funkcija prirodnim jezikom ili dodacima koda, predlošci upita i drugo.
- **Iskoristite alate za suradnju**: Oblikujte agente s određenim ulogama i zadacima kako bi mogli testirati i doraditi tijekove rada za suradnju.
- **Učite u stvarnom vremenu**: Implementirajte povratne sprege putem kojih agenti uče iz interakcija i dinamički prilagođavaju svoje ponašanje.

### Upotrebljavajte modularne komponente

SDK-ovi kao što je Microsoft Agent Framework nude unaprijed izrađene komponente kao što su poveznici za AI, definicije alata i upravljanje agentima.

**Kako ih timovi mogu upotrebljavati**: Timovi mogu brzo sastaviti te komponente i izraditi funkcionalni prototip bez počinjanja od nule, što omogućuje brzo eksperimentiranje i iteraciju.

**Kako to funkcionira u praksi**: Možete upotrijebiti unaprijed izrađeni parser za izdvajanje informacija iz korisničkog unosa, memorijski modul za pohranu i dohvaćanje podataka te generator upita za interakciju s korisnicima, a da te komponente ne morate izrađivati od nule.

**Primjer koda**. Pogledajmo primjer upotrebe okvira Microsoft Agent Framework s `FoundryChatClient` kako bi model odgovarao na korisnički unos pozivanjem alata:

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

Iz ovog primjera možete vidjeti kako iskoristiti unaprijed izrađeni parser za izdvajanje ključnih informacija iz korisničkog unosa, primjerice polazišta, odredišta i datuma u zahtjevu za rezervaciju leta. Ovaj modularni pristup omogućuje vam da se usredotočite na logiku visoke razine.

### Iskoristite alate za suradnju

Okviri kao što je Microsoft Agent Framework olakšavaju izradu više agenata koji mogu raditi zajedno.

**Kako ih timovi mogu upotrebljavati**: Timovi mogu oblikovati agente s određenim ulogama i zadacima kako bi mogli testirati i doraditi tijekove rada za suradnju te poboljšati ukupnu učinkovitost sustava.

**Kako to funkcionira u praksi**: Možete izraditi tim agenata u kojem svaki agent ima specijaliziranu funkciju, primjerice dohvaćanje podataka, analizu ili donošenje odluka. Ti agenti mogu komunicirati i razmjenjivati informacije radi postizanja zajedničkog cilja, kao što je odgovaranje na korisnički upit ili dovršavanje zadatka.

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

U prethodnom kodu možete vidjeti kako izraditi zadatak koji uključuje više agenata koji zajedno analiziraju podatke. Svaki agent izvršava određenu funkciju, a zadatak se izvršava koordinacijom agenata radi postizanja željenog rezultata. Izradom namjenskih agenata sa specijaliziranim ulogama možete poboljšati učinkovitost i izvedbu zadataka.

### Učite u stvarnom vremenu

Napredni okviri pružaju mogućnosti za razumijevanje konteksta i prilagodbu u stvarnom vremenu.

**Kako ih timovi mogu upotrebljavati**: Timovi mogu implementirati povratne sprege putem kojih agenti uče iz interakcija i dinamički prilagođavaju svoje ponašanje, čime se omogućuje stalno poboljšavanje i usavršavanje mogućnosti.

**Kako to funkcionira u praksi**: Agenti mogu analizirati povratne informacije korisnika, podatke o okruženju i rezultate zadataka kako bi ažurirali bazu znanja, prilagodili algoritme za donošenje odluka i s vremenom poboljšali izvedbu. Taj iterativni proces učenja omogućuje agentima da se prilagode promjenjivim uvjetima i preferencijama korisnika te tako povećaju ukupnu učinkovitost sustava.

## Koje su razlike između Microsoft Agent Framework i Microsoft Foundry Agent Service?

Postoji mnogo načina za usporedbu ovih pristupa, no pogledajmo neke ključne razlike u njihovu dizajnu, mogućnostima i namjeni:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pruža SDK-ove za izradu agenata i tijekova rada s više agenata. `FoundryChatClient` povezuje vašu aplikaciju s implementacijom modela u projektu Foundry; ne stvara niti objavljuje agenta kojim upravlja Foundry. Kod i alati izvode se u procesu koji ih poziva, a identitet Azure omogućuje pristup bez ključa.

**Slučajevi upotrebe**: Izrada AI agenata spremnih za produkciju s upotrebom alata, višekoračnim tijekovima rada i scenarijima integracije u poduzeću.

U nastavku su navedeni neki važni temeljni koncepti okvira Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je klijent modela. Pozivom na `provider.as_agent()` u aplikaciji se stvara agent okvira Agent Framework konfiguriran nazivom, uputama i alatima. Agent može:
  - **Obrađivati korisničke poruke** i generirati odgovore pomoću implementacije modela u vašem projektu Foundry.
  - **Pozivati alate** automatski, ovisno o kontekstu razgovora.
  - **Nastavljati razgovor** kada vaša aplikacija ponovno upotrijebi istu nit razgovora.

  Evo isječka koda koji prikazuje kako izraditi agenta:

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

- **Alati**. Okvir podržava definiranje alata kao Python funkcija koje agent može automatski pozivati. Alati se registriraju prilikom izrade agenta:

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

- **Koordinacija više agenata**. Možete izraditi više agenata s različitim specijalizacijama i koordinirati njihov rad:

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

- **Integracija s identitetom Azure**. Okvir upotrebljava `AzureCliCredential` (ili `DefaultAzureCredential`) za sigurnu autentifikaciju bez ključa, čime se uklanja potreba za izravnim upravljanjem ključevima API-ja.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (prije Azure AI Agent Service) upravljana je platforma za izradu, implementaciju i skaliranje agenata. Podržava prompt agente, prompt agente koji se temelje na glasu i hostane agente, uz podržane modele i alate iz Microsoft Foundryja.

Foundry pruža identitet, skaliranje i mogućnost praćenja. Odabir vrste agenta određuje upravlja li Foundry orkestracijom ili pokreće vaš kod agenta.

Glavna Pythonova bilježnica pokreće agenta u vašoj jezgri i šalje zahtjeve Responses API-ju projekta. Da biste umjesto toga pokrenuli agenta u Foundryju, izradite upravljani prompt agent ili implementirajte kod svojeg okvira kao hostanog agenta.

### Izradite upravljani prompt agent

Za razliku od `provider.as_agent()`, `project.agents.create_version()` pohranjuje verzioniranu definiciju u vaš projekt. Ovaj primjer upotrebljava konfiguraciju iz [Postavljanje tečaja](../00-course-setup/README.md). Postavlja dva pitanja asistentu za jelovnik u istom razgovoru, a zatim uklanja razgovor i izrađenu verziju.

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

### Izradite prompt agenta uz Microsoft Copilot harness (pretpregled)

harness je neobavezno okruženje za izvođenje za **novi prompt agent**, a ne zasebna vrsta agenta. Pokrenite [primjer izrade i pozivanja harnessa](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) iz korijenske mape repozitorija nakon dovršetka koraka [Postavljanje tečaja](../00-course-setup/README.md). Upotrebljava krajnju točku projekta i implementaciju modela u `.env`, stvara prompt agenta s jedinstvenim nazivom, poziva ga putem klijenta Responses namijenjenog agentu, a zatim briše razgovor i agenta.

Primjer traži od harnessa da stvori i pročita izmišljeni plan putovanja u svojem izoliranom radnom prostoru. Ugrađeni alati radnog prostora omogućeni su prema zadanim postavkama, no dostupnost modela i alata ovisi o regiji projekta i pravilima usluge. Projektu je potrebna uloga **Foundry User**, a model mora podržavati zaključivanje i pozivanje alata u regiji koja podržava harness. Značajke pretpregleda mogu se promijeniti, a Microsoft ne preporučuje upotrebu pretpregleda Foundry harnessa u produkciji. Harness zahtijeva izričito naveden razgovor i krajnju točku namijenjenu agentu; nemojte je zamijeniti krajnjom točkom Responses na razini projekta ili `previous_response_id`.

### Implementirajte hostanog agenta

Hostani agent pokreće kod vašeg okvira u Foundryju. Za razliku od prethodnog primjera prompt agenta, ovaj pristup uključuje pakiranje i implementaciju koda aplikacije te zahtijeva ulogu **Foundry Project Manager** kompatibilan projektni/model i preduvjete za hostanog agenta kao što je Application Insights. Slijedite upute u vodiču za brzi početak za [hostanog agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i njegov [primjer Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) za cjelovit tijek rada izrade, implementacije, pozivanja i čišćenja.

Postojeći [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) pokazuje kako kod okvira može lokalno posluživati protokol Responses; sam po sebi ne predstavlja implementaciju u Foundryju. Pogledajte [Lesson 16](../16-deploying-scalable-agents/README.md) za obrasce implementacije u produkciji.

### Temeljni koncepti

- **Verzija agenta**: model, upute i alati pohranjeni u Foundryju. Referenciranje agenta prema nazivu omogućuje usluzi da pri svakom potezu upotrijebi tu definiciju.
- **Razgovor**: povijest na strani usluge koju dijele oba poziva. Ponovna upotreba njegova ID-ja omogućuje asistentu za jelovnik da razumije na što se odnosi riječ „to”.
- **Odgovor**: rezultat jednog poteza, koji može sadržavati tekst i pozive alata. Pročitajte `output_text` za tekstualni odgovor.

Pogledajte [vodič za brzi početak prompt agenta za Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) za životni ciklus usluge i primjere na drugim jezicima.

**Slučajevi upotrebe**: Microsoft Foundry Agent Service namijenjen je poslovnim aplikacijama koje zahtijevaju sigurnu, skalabilnu i fleksibilnu implementaciju AI agenata.

## Koja je razlika između ovih pristupa?
 
Možda se čini da se preklapaju, ali postoje ključne razlike u njihovu dizajnu, mogućnostima i namjeni:
 
- **Microsoft Agent Framework (MAF)**: Razvojni je SDK spreman za produkciju za izradu AI agenata. Pruža pojednostavljen API za izradu agenata s pozivanjem alata, upravljanjem razgovorima i integracijom s identitetom Azure.
- **Microsoft Foundry Agent Service**: platforma je i usluga implementacije agenata u Microsoft Foundryju. Nudi ugrađenu povezivost s uslugama kao što su Azure OpenAI, Azure AI Search, Bing Search i izvršavanje koda.
 
Još niste sigurni koji odabrati?

### Slučajevi upotrebe
 
Pogledajmo možemo li vam pomoći tako što ćemo proći kroz neke uobičajene slučajeve upotrebe:
 
> P: Izrađujem produkcijske AI agentske aplikacije i želim brzo započeti
>

>O: Microsoft Agent Framework odličan je izbor. Pruža jednostavan API prilagođen Pythonu putem `FoundryChatClient` koji vam omogućuje da u samo nekoliko redaka koda definirate agente s alatima i uputama.

>P: Trebam implementaciju poslovne razine s integracijama s Azureom kao što su Search i izvršavanje koda
>
> O: Microsoft Foundry Agent Service najbolje odgovara. To je usluga platforme koja pruža ugrađene mogućnosti za više modela, Azure AI Search, Bing Search i Azure Functions. Olakšava izradu agenata na portalu Foundry Portal i njihovu implementaciju u velikom opsegu.
 
> P: Još sam zbunjen, samo mi daj jednu mogućnost
>
> O: Započnite s Microsoft Agent Frameworkom za izradu agenata, a zatim upotrijebite Microsoft Foundry Agent Service kada ih budete trebali implementirati i skalirati u produkciji. Taj vam pristup omogućuje brzu prilagodbu logike agenta, uz jasan put do implementacije u poduzeću.
 
Sažmimo ključne razlike u tablici:

| Okvir | Fokus | Ključni koncepti | Slučajevi upotrebe |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Pojednostavljeni SDK za agente s pozivanjem alata | Agenti, alati, Azure Identity | Izrada agenata umjetne inteligencije, upotreba alata, tijekovi rada u više koraka |
| Microsoft Foundry Agent Service | Fleksibilni modeli, sigurnost za poduzeća, generiranje koda, pozivanje alata | Modularnost, suradnja, orkestracija procesa | Sigurna, skalabilna i fleksibilna implementacija agenata umjetne inteligencije |

## Pregled vrsta agenata u Microsoftu

Microsoft razvrstava agente prema platformi, pa ista riječ može označavati različite mogućnosti. Započnite jednim pitanjem: **tko upravlja orkestracijom i okruženjem izvođenja — Microsoft ili vi?** Orkestracija znači odlučivanje o sljedećem koraku: pozvati model, upotrijebiti alat ili delegirati zadatak. Okruženje izvođenja jest okruženje koje izvršava te korake.

To pitanje nemojte miješati s vrstama agenata koje se temelje na ponašanju, a koje su obrađene u lekciji 01. Putni pomoćnik usmjeren na cilj može upotrebljavati nekoliko različitih Microsoftovih platformi. Ovdje odlučujete kako ćete ga izraditi i pokrenuti, a ne mijenjate njegov cilj. Najprije odlučite u kojoj mjeri trebate upravljati izvršavanjem agenta, a zatim usporedite mogućnosti platforme.

### Microsoft 365 Copilot

Ako vaši korisnici rade u okruženju Microsoft 365 Copilot, odaberite hoćete li proširiti vlastiti mehanizam Copilota ili povezati agenta s vlastitim mehanizmom. Oba pristupa mogu agenta smjestiti ondje gdje ljudi rade; ključna je razlika u tome tko upravlja njegovim modelima i orkestracijom.

| Vrsta | Što je to | Tko ga pokreće | Izradite pomoću |
| --- | --- | --- | --- |
| Deklarativni agent | Copilotovu orkestratoru i modelima dodaje vaše upute, znanje i akcije. Nasljeđuje sigurnosne zahtjeve, zahtjeve za usklađenost i zahtjeve za odgovornu umjetnu inteligenciju sustava Microsoft 365. | Microsoft pokreće mehanizam u sustavu Microsoft 365. Nije potrebno zasebno okruženje za hosting agenta. | Agent Builder ili Copilot Studio; Work IQ Dev Tools trenutačna je preporuka za podržane profesionalne scenarije kodiranja. |
| Agent s prilagođenim mehanizmom | Omogućuje odabir modela, orkestracije, znanja i vještina za složene, autonomne scenarije ili scenarije s više agenata. | Odabrani mehanizam pokreće se izvan ugrađene Copilotove orkestracije. Prilagođena rješenja zahtijevaju hosting izvan sustava Microsoft 365; Copilot Studio nudi upravljanu mogućnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nemojte odabirati samo prema aplikaciji u kojoj se agent prikazuje. Iskustvo u aplikaciji Teams ili Outlook ne znači automatski da je riječ o deklarativnom agentu. Ako iza tog iskustva trebate vlastite modele i orkestraciju, razmotrite agenta s prilagođenim mehanizmom. Kod prilagođenog mehanizma odgovorni ste i za to da vaše rješenje ispunjava sigurnosne zahtjeve, zahtjeve za usklađenost i zahtjeve za odgovornu umjetnu inteligenciju.

### Microsoft Foundry Agent Service

U Azureu Foundry Agent Service nudi sličan izbor između konfiguracije i koda. Odaberite agenta temeljenog na upitu kada su vam potrebni upute, model i alati. Odaberite hostiranog agenta kada vaša aplikacija treba osigurati okvir i orkestraciju.

| Vrsta | Što je to | Tko ga pokreće | Odaberite ga kada |
| --- | --- | --- | --- |
| Agent temeljen na upitu | Verzionirana konfiguracija modela, uputa i alata, koja se poziva putem Responses API-ja. | Foundry upravlja orkestracijom i okruženjem izvođenja. | Želite najbrži put bez implementacije koda za orkestraciju. |
| Agent temeljen na upitu s okruženjem Microsoft Copilot (pretpregled) | Ista vrsta agenta temeljenog na upitu, uz neobavezno upravljano okruženje izvođenja. | Foundry pokreće okruženje i njegov izolirani radni prostor. | Potreban vam je podržan rad u više koraka s datotekama, alatima ili vještinama i prihvaćate ograničenja pretpregleda. |
| Glasovni agent temeljen na upitu | Glasovni agent u stvarnom vremenu povezan putem Voice Livea. | Foundry upravlja glasovnom orkestracijom. | Potrebne su vam glasovne interakcije bez hostiranja glasovne orkestracije. |
| Hostirani agent | Vaš kod i okvir, kao što su Microsoft Agent Framework ili LangGraph, koji se izvode u spremniku. | Vi upravljate logikom agenta; Foundry osigurava krajnju točku, identitet, skaliranje i mogućnost praćenja. | Potreban vam je vlastiti okvir, stanje, međuprogramska oprema ili orkestracija više agenata. To je put implementacije za kod Agent Frameworka u ovom tečaju. |

Pozivanje usluge Foundry ne zahtijeva spremljenog agenta. Pozovite Responses API izravno ako vaša aplikacija pri svakom zahtjevu osigurava model, upute i alate. Tu mogućnost razlikujte od spremljenog agenta temeljenog na upitu: definicija agenta nalazi se u vašoj aplikaciji, a ne u verzioniranom resursu agenta u Foundryju.

> [!NOTE]
> Deklarativni tijekovi rada u Foundryju (pretpregled) povučen je iz upotrebe 1. prosinca 2026. Umjesto toga upotrijebite orkestraciju temeljenu na kodu s Microsoft Agent Frameworkom. To povlačenje iz upotrebe ne utječe na orkestraciju temeljenu na kodu u hostiranim agentima. Pogledajte [upute za migraciju tijekova rada](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Okruženje Microsoft Copilot — okruženje izvođenja, a ne nova vrsta agenta

Okruženje je mehanizam oko modela koji pokreće petlju agenta. Okruženje **Microsoft Copilot (pretpregled)** odlučuje o sljedećem koraku tijekom izvođenja, poziva alate, primjenjuje vještine, radi s datotekama u izoliranom okruženju i delegira zadatke podagentima. Microsoft pokreće tu petlju i izolirano okruženje; vi osiguravate znanje, vještine i alate.

**U Foundryju (javnom pretpregledu)**, najavljenom 28. listopada 2026., okruženje je neobavezno okruženje izvođenja za agente temeljene na upitu. Vaš resurs ostaje agent temeljen na upitu i dalje ga pozivate putem Responses API-ja. Odabirom tog okruženja izvođenja vaš agent ne postaje hostirani agent.

Dodaje ugrađene alate za datotečni sustav, ljusku, dohvaćanje s weba i podagente, uz podržane alate MCP-a i višekratno upotrebljive vještine zapakirane kao mape s `SKILL.md`. Svaki razgovor dobiva zaseban radni prostor u izoliranom okruženju. Povežite ovu ideju s pojmom [inženjerstva konteksta u lekciji 12](../12-context-engineering/README.md): vještine agentu daju višekratno upotrebljive postupke i popratni kontekst za njegov rad.

**U Copilot Studio (pretpregledu)**, okruženje je alternativa standardnom okruženju. Opišite agenta prirodnim jezikom umjesto da izrađujete izričite teme razgovora. Vještine zamjenjuju alate za upite, hookovi zamjenjuju teme, a interpreter koda ugrađen je. Memorija (pretpregled) dodaje kontekst iz prethodnih interakcija; pogledajte [lekciju 13](../13-agent-memory/README.md) za objašnjenje temeljnih koncepata memorije. Izrada, testiranje, evaluacija i upotreba tih agenata mogu trošiti Copilot Credits prema naplati na temelju upotrebe.

Prije odabira provjerite ograničenja pretpregleda. U Foundryju odaberite okruženje samo prilikom izrade agenta; ne možete promijeniti okruženje postojećeg agenta, a upotreba vlastitog modela nije podržana. U Copilot Studiju također ga odabirete prilikom izrade, ali trenutačna dokumentacija podržava izradu agenta s okruženjem iz agenta sa standardnim okruženjem; povratni prijenos nije podržan. Nemojte pretpostavljati da obje platforme nude iste mogućnosti migracije. Microsoft ne preporučuje upotrebu pretpregledne verzije okruženja Foundry za produkcijska opterećenja.

### Što odabrati?

> P: Moj je agent u aplikaciji Teams ili Outlook, a želim da Microsoft pokreće sve.
>
> O: Odaberite deklarativnog agenta koji upotrebljava mehanizam sustava Microsoft 365 Copilot.

> P: Želim najbrže upravljanog agenta u Azureu.
>
> O: Započnite s agentom temeljenim na upitu u Foundryju.

> P: Moj agent temeljen na upitu treba obavljati rad s datotekama, alatima i vještinama u više koraka, a pretpregled mi odgovara.
>
> O: Razmotrite agenta temeljenog na upitu s okruženjem Microsoft Copilot (pretpregled).

> P: Potreban mi je vlastiti okvir, stanje, međuprogramska oprema ili orkestracija više agenata.
>
> O: Odaberite hostiranog agenta u Foundryju.

> P: Potrebni su mi vlastiti modeli i orkestracija, ali korisnici se susreću s agentom u sustavu Microsoft 365 Copilot.
>
> O: Odaberite agenta s prilagođenim mehanizmom.

Praktično pravilo: **Želite da Microsoft upravlja „mozgom”? Odaberite deklarativnog agenta ili agenta temeljenog na upitu. Trebate li vi upravljati „mozgom”? Odaberite agenta s prilagođenim mehanizmom ili hostiranog agenta.** Ovdje se „mozak” odnosi na orkestraciju, a ne samo na odabir modela.

### Provjera znanja

**1. Je li okruženje Microsoft Copilot nova vrsta agenta?**

<details>
<summary>Odgovor</summary>

Ne. To je izbor okruženja izvođenja; agent temeljen na upitu u Foundryju ostaje agent temeljen na upitu.
</details>

**2. Koja vrsta agenta u Foundryju implementira kod Microsoft Agent Frameworka?**

<details>
<summary>Odgovor</summary>

Hostirani agent.
</details>

**3. Koja vrsta agenta sustava Microsoft 365 upotrebljava vlastiti Copilotov orkestrator?**

<details>
<summary>Odgovor</summary>

Deklarativni agent.
</details>

## Mogu li izravno integrirati alate iz postojećeg ekosustava Azure ili su mi potrebna samostalna rješenja?

Odgovor je da: postojeće alate iz ekosustava Azure možete izravno integrirati, osobito s uslugom Microsoft Foundry Agent Service jer je osmišljena za besprijekoran rad s drugim uslugama Azurea. Primjerice, možete integrirati Bing, Azure AI Search i Azure Functions. Postoji i duboka integracija s uslugom Microsoft Foundry.

Microsoft Agent Framework integrira se i s uslugama Azurea putem `FoundryChatClient` i Azure identityja, što vam omogućuje izravno pozivanje usluga Azurea iz alata vašeg agenta.

## Primjeri koda

Za bilježnicu Foundry dovršite [postavljanje tečaja i provjere prijave](../00-course-setup/README.md#verify-your-setup). Zasebna bilježnica Azure OpenAI izravno poziva model; uspješno pokretanje te bilježnice ne provjerava pristup vašem projektu u Foundryju.

- Vježba na portalu: [Izradite agenta u usluzi Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Izradite i pozovite agenta temeljenog na upitu u Foundryju s okruženjem Copilot (pretpregled)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementirajte hostiranog agenta Agent Frameworka](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Imate još pitanja o okvirima za agente umjetne inteligencije?

Pridružite se poslužitelju [Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o agentima umjetne inteligencije.

## Reference

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled sustava Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Usporedba deklarativnih agenata i agenata s prilagođenim mehanizmom u sustavu Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pregled usluge Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti temeljeni na upitu u usluzi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementacija hostiranog agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Primjer hostiranog agenta za Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Upotreba okruženja Microsoft Copilot s agentima temeljenima na upitu (pretpregled)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Najava okruženja Microsoft Copilot u Foundryju (28. listopada 2026.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Okruženje Microsoft Copilot u Copilot Studiju (pretpregled)</a>

## Prethodna lekcija

[Uvod u agente umjetne inteligencije i slučajeve njihove upotrebe](../01-intro-to-ai-agents/README.md)

## Sljedeća lekcija

[Razumijevanje obrazaca dizajna agenata](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->