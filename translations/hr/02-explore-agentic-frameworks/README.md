[![Istraživanje okvira za AI agente](../../../translated_images/hr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite gornju sliku za prikaz videozapisa ove lekcije)_

# Istražite okvire za AI agente

Okviri za AI agente softverske su platforme osmišljene za pojednostavljenje stvaranja, implementacije i upravljanja AI agentima. Ti okviri razvojnim inženjerima pružaju unaprijed izrađene komponente, apstrakcije i alate koji pojednostavljuju razvoj složenih AI sustava.

Ti okviri pomažu razvojnim inženjerima da se usredotoče na jedinstvene aspekte svojih aplikacija tako što pružaju standardizirane pristupe uobičajenim izazovima u razvoju AI agenata. Povećavaju skalabilnost, pristupačnost i učinkovitost u izgradnji AI sustava.

## Uvod 

U ovoj će se lekciji obraditi:

- Što su okviri za AI agente i što razvojnim inženjerima omogućuju?
- Kako ih timovi mogu upotrijebiti za brzu izradu prototipa, iteriranje i poboljšavanje mogućnosti svojih agenata?
- Koje su razlike između okvira i alata koje je izradio Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> i <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mogu li izravno integrirati postojeće alate iz ekosustava Azure ili su mi potrebna samostalna rješenja?
- Što je Microsoft Foundry Agent Service i kako mi pomaže?
- Koje vrste agenata tvrtke Microsoft odgovaraju vašim potrebama i kako Microsoft Copilot harness (pretpregled) mijenja okruženje izvođenja?

## Ciljevi učenja

Ciljevi ove lekcije su pomoći vam da razumijete:

- Ulogu okvira za AI agente u razvoju AI-ja.
- Kako iskoristiti okvire za AI agente za izradu inteligentnih agenata.
- Ključne mogućnosti koje omogućuju okviri za AI agente.
- Razlike između Microsoft Agent Framework i Microsoft Foundry Agent Service.
- Kako odabrati vrste agenata tvrtke Microsoft na temelju toga tko upravlja orkestracijom i okruženjem izvođenja te kako razlikovati vrstu agenta od Microsoft Copilot harness (pretpregled).

## Što su okviri za AI agente i što razvojnim inženjerima omogućuju?

Tradicionalni okviri za AI mogu vam pomoći integrirati AI u aplikacije i poboljšati ih na sljedeće načine:

- **Personalizacija**: AI može analizirati ponašanje i preferencije korisnika kako bi pružio personalizirane preporuke, sadržaj i iskustva.
Primjer: Streaming servisi kao što je Netflix koriste AI za predlaganje filmova i serija na temelju povijesti gledanja, čime povećavaju angažman i zadovoljstvo korisnika.
- **Automatizacija i učinkovitost**: AI može automatizirati zadatke koji se ponavljaju, pojednostaviti tijekove rada i poboljšati operativnu učinkovitost.
Primjer: Aplikacije za korisničku podršku koriste chatbotove pogonjene AI-jem za obradu uobičajenih upita, čime skraćuju vrijeme odgovora i oslobađaju ljudske agente za složenije probleme.
- **Poboljšano korisničko iskustvo**: AI može poboljšati cjelokupno korisničko iskustvo pružanjem inteligentnih značajki kao što su prepoznavanje govora, obrada prirodnog jezika i prediktivni tekst.
Primjer: Virtualni asistenti kao što su Siri i Google Assistant koriste AI za razumijevanje glasovnih naredbi i odgovaranje na njih, što korisnicima olakšava interakciju s uređajima.

### Zvuči sjajno, zar ne? Zašto nam je onda potreban okvir za AI agente?

Okviri za AI agente više su od samih okvira za AI. Osmišljeni su kako bi omogućili stvaranje inteligentnih agenata koji mogu komunicirati s korisnicima, drugim agentima i okruženjem radi postizanja određenih ciljeva. Ti agenti mogu se ponašati autonomno, donositi odluke i prilagođavati se promjenjivim uvjetima. Pogledajmo neke ključne mogućnosti koje omogućuju okviri za AI agente:

- **Suradnja i koordinacija agenata**: Omogućuju stvaranje više AI agenata koji mogu surađivati, komunicirati i usklađivati aktivnosti radi rješavanja složenih zadataka.
- **Automatizacija i upravljanje zadacima**: Pružaju mehanizme za automatizaciju višekoračnih tijekova rada, delegiranje zadataka i dinamično upravljanje zadacima među agentima.
- **Razumijevanje konteksta i prilagodba**: Omogućuju agentima da razumiju kontekst, prilagode se promjenjivim okruženjima i donose odluke na temelju informacija u stvarnom vremenu.

Ukratko, agenti vam omogućuju više, podižu automatizaciju na višu razinu i omogućuju stvaranje inteligentnijih sustava koji se mogu prilagođavati svojem okruženju i učiti iz njega.

## Kako brzo izraditi prototip, iterirati i poboljšati mogućnosti agenta?

Ovo se područje brzo razvija, ali većina okvira za AI agente dijeli neke značajke koje vam mogu pomoći da brzo izradite prototip i iterirate, a to su modularne komponente, alati za suradnju i učenje u stvarnom vremenu. Pogledajmo ih:

- **Koristite modularne komponente**: AI SDK-ovi nude unaprijed izrađene komponente kao što su povezivači za AI i memoriju, pozivanje funkcija pomoću prirodnog jezika ili dodataka za kod, predlošci upita i drugo.
- **Iskoristite alate za suradnju**: Osmislite agente s određenim ulogama i zadacima kako biste im omogućili testiranje i poboljšavanje zajedničkih tijekova rada.
- **Učite u stvarnom vremenu**: Implementirajte povratne petlje u kojima agenti uče iz interakcija i dinamički prilagođavaju svoje ponašanje.

### Koristite modularne komponente

SDK-ovi kao što je Microsoft Agent Framework nude unaprijed izrađene komponente poput AI povezivača, definicija alata i upravljanja agentima.

**Kako ih timovi mogu iskoristiti**: Timovi mogu brzo sastaviti te komponente i izraditi funkcionalni prototip bez počinjanja od nule, što omogućuje brzo eksperimentiranje i iteriranje.

**Kako to funkcionira u praksi**: Možete upotrijebiti unaprijed izrađeni raščlanjivač za izdvajanje informacija iz korisničkog unosa, modul memorije za pohranu i dohvaćanje podataka te generator upita za interakciju s korisnicima, a da te komponente ne morate izrađivati od nule.

**Primjer koda**. Pogledajmo primjer korištenja Microsoft Agent Framework s `FoundryChatClient` kako bi model odgovorio na korisnički unos pozivanjem alata:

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

Ovaj primjer pokazuje kako možete iskoristiti unaprijed izrađeni raščlanjivač za izdvajanje ključnih informacija iz korisničkog unosa, kao što su polazište, odredište i datum zahtjeva za rezervaciju leta. Ovaj modularni pristup omogućuje vam da se usredotočite na logiku više razine.

### Iskoristite alate za suradnju

Okviri kao što je Microsoft Agent Framework olakšavaju stvaranje više agenata koji mogu surađivati.

**Kako ih timovi mogu iskoristiti**: Timovi mogu osmisliti agente s određenim ulogama i zadacima kako bi mogli testirati i poboljšavati zajedničke tijekove rada te unaprijediti ukupnu učinkovitost sustava.

**Kako to funkcionira u praksi**: Možete stvoriti tim agenata u kojem svaki agent ima specijaliziranu funkciju, kao što su dohvaćanje podataka, analiza ili donošenje odluka. Ti agenti mogu komunicirati i razmjenjivati informacije radi postizanja zajedničkog cilja, kao što je odgovaranje na korisnički upit ili dovršavanje zadatka.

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

Prethodni kod pokazuje kako možete stvoriti zadatak koji uključuje suradnju više agenata na analizi podataka. Svaki agent obavlja određenu funkciju, a zadatak se izvršava koordinacijom agenata radi postizanja željenog rezultata. Stvaranjem namjenskih agenata sa specijaliziranim ulogama možete poboljšati učinkovitost i performanse zadataka.

### Učite u stvarnom vremenu

Napredni okviri pružaju mogućnosti za razumijevanje konteksta i prilagodbu u stvarnom vremenu.

**Kako ih timovi mogu iskoristiti**: Timovi mogu implementirati povratne petlje u kojima agenti uče iz interakcija i dinamički prilagođavaju svoje ponašanje, što omogućuje stalno poboljšavanje i unapređivanje mogućnosti.

**Kako to funkcionira u praksi**: Agenti mogu analizirati povratne informacije korisnika, podatke iz okruženja i ishode zadataka kako bi ažurirali svoju bazu znanja, prilagodili algoritme za donošenje odluka i s vremenom poboljšali performanse. Taj iterativni proces učenja omogućuje agentima da se prilagođavaju promjenjivim uvjetima i preferencijama korisnika, čime se povećava ukupna učinkovitost sustava.

## Koje su razlike između Microsoft Agent Framework i Microsoft Foundry Agent Service?

Ove pristupe možemo usporediti na mnogo načina, no pogledajmo neke ključne razlike u pogledu njihova dizajna, mogućnosti i namjene:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pruža SDK-ove za izradu agenata i tijekova rada s više agenata. `FoundryChatClient` povezuje vašu aplikaciju s implementacijom modela u projektu Foundry; ne stvara ni objavljuje agenta kojim upravlja Foundry. Kod i alati izvode se u procesu koji poziva aplikaciju, a identitet Azure omogućuje pristup bez ključeva.

**Slučajevi upotrebe**: Izrada AI agenata spremnih za produkciju s korištenjem alata, višekoračnim tijekovima rada i scenarijima integracije u poduzeću.

U nastavku su navedeni neki važni temeljni koncepti Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je klijent modela. Pozivom `provider.as_agent()` u aplikaciji se stvara agent platforme Agent Framework konfiguriran nazivom, uputama i alatima. Agent može:
  - **Obrađivati korisničke poruke** i generirati odgovore pomoću implementacije modela u vašem projektu Foundry.
  - **Automatski pozivati alate** na temelju konteksta razgovora.
  - **Nastaviti razgovor** kada vaša aplikacija ponovno upotrijebi istu nit.

  U nastavku je isječak koda koji prikazuje kako stvoriti agenta:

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

- **Alati**. Okvir podržava definiranje alata kao funkcija Python koje agent može automatski pozivati. Alati se registriraju prilikom stvaranja agenta:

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

- **Koordinacija više agenata**. Možete stvoriti više agenata s različitim specijalizacijama i koordinirati njihov rad:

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

- **Integracija s identitetom Azure**. Okvir koristi `AzureCliCredential` (ili `DefaultAzureCredential`) za sigurnu autentifikaciju bez ključeva, čime se uklanja potreba za izravnim upravljanjem API ključevima.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (ranije Azure AI Agent Service) upravljana je platforma za izradu, implementaciju i skaliranje agenata. Podržava agente s upitima, agente s upitima koji se temelje na glasu i hostane agente, s podržanim modelima i alatima iz Microsoft Foundry.

Foundry pruža upravljanje identitetom, skaliranje i mogućnost praćenja. Odabir vrste agenta određuje upravlja li Foundry orkestracijom ili pokreće vaš vlastiti kod agenta.

Glavna Python bilježnica pokreće agenta u vašem kernelu i šalje zahtjeve Responses API-ju projekta. Da biste umjesto toga pokrenuli agenta u Foundryju, stvorite upravljanog agenta s upitima ili implementirajte kod okvira kao hostanog agenta.

### Stvorite upravljanog agenta s upitima

Za razliku od `provider.as_agent()`, `project.agents.create_version()` sprema verzioniranu definiciju u vaš projekt. Ovaj primjer koristi konfiguraciju iz [Postavljanje tečaja](../00-course-setup/README.md). Postavlja dva pitanja asistentu za jelovnik u istom razgovoru, a zatim uklanja razgovor i verziju koju je stvorio.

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

### Stvorite agenta s upitima pomoću Microsoft Copilot harness (pretpregled)

Harness je neobavezno okruženje izvođenja za **novog agenta s upitima**, a ne još jedna vrsta agenta. Pokrenite [primjer stvaranja i pozivanja harnessa](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) iz korijenske mape spremišta nakon dovršetka zadatka [Postavljanje tečaja](../00-course-setup/README.md). Upotrebljava krajnju točku projekta i implementaciju modela u `.env`, stvara jedinstveno imenovanog agenta s upitima, poziva ga putem klijenta Responses vezanog uz agenta, a zatim briše razgovor i agenta.

U primjeru se od harnessa traži da stvori i pročita fiktivni plan puta u njegovu izoliranom radnom prostoru. Ugrađeni alati radnog prostora omogućeni su prema zadanim postavkama, no dostupnost modela i alata ovisi o regiji projekta i pravilima servisa. Projektu je potrebna uloga **Foundry User**, a model mora podržavati zaključivanje i pozivanje alata u regiji koja podržava harness. Značajke pretpregleda mogu se promijeniti, a Microsoft ne preporučuje pretpregled Foundry harness za produkciju. Harness zahtijeva izričito navedeni razgovor i krajnju točku vezanu uz agenta; nemojte ga zamijeniti krajnjom točkom Responses na razini projekta ni s `previous_response_id`.

### Implementirajte hostanog agenta

Hostani agent pokreće vaš kod okvira u Foundryju. Za razliku od gornjeg primjera agenta s upitima, ovaj pristup pakira i implementira kod aplikacije te zahtijeva ulogu **Foundry Project Manager**, kompatibilan projekt/model i preduvjete za hostane agente, kao što je Application Insights. Slijedite [vodič za brzi početak rada s hostanim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i njegov [primjer Responses za Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) za aktualni cjeloviti tijek rada stvaranja, implementacije, pozivanja i čišćenja.

Postojeći [host LangGraph Responses iz lekcije 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) pokazuje kako kod okvira može lokalno posluživati protokol Responses; sam po sebi ne predstavlja implementaciju u Foundryju. Pogledajte [lekciju 16](../16-deploying-scalable-agents/README.md) za obrasce implementacije u produkciji.

### Temeljni koncepti

- **Verzija agenta**: model, upute i alati pohranjeni u Foundryju. Navođenje agenta prema nazivu omogućuje servisu da upotrijebi tu definiciju u svakom potezu razgovora.
- **Razgovor**: povijest na strani servisa koju dijele oba poziva. Ponovna upotreba njegova ID-a omogućuje asistentu za jelovnik da razumije na što se „to” odnosi.
- **Odgovor**: rezultat jednog poteza, koji može uključivati tekst i pozive alata. Pročitajte `output_text` za tekstualni odgovor.

Pogledajte [vodič za brzi početak rada s agentom s upitima u Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) za životni ciklus servisa i primjere na drugim jezicima.

**Slučajevi upotrebe**: Microsoft Foundry Agent Service osmišljen je za poslovne aplikacije koje zahtijevaju sigurnu, skalabilnu i fleksibilnu implementaciju AI agenata.

## Koja je razlika između ovih pristupa?
 
Čini se da se preklapaju, ali postoje neke ključne razlike u pogledu njihova dizajna, mogućnosti i namjene:
 
- **Microsoft Agent Framework (MAF)**: SDK spreman za produkciju za izradu AI agenata. Pruža pojednostavljeni API za stvaranje agenata s mogućnošću pozivanja alata, upravljanjem razgovorima i integracijom s identitetom Azure.
- **Microsoft Foundry Agent Service**: Platforma i servis za implementaciju agenata u Microsoft Foundry. Nudi ugrađenu povezivost sa servisima kao što su Azure OpenAI, Azure AI Search, Bing Search i izvršavanje koda.
 
Još uvijek niste sigurni koji odabrati?

### Slučajevi upotrebe
 
Pogledajmo možemo li vam pomoći prolaskom kroz neke uobičajene slučajeve upotrebe:
 
> P: Izrađujem produkcijske AI aplikacije s agentima i želim brzo početi
>

>O: Microsoft Agent Framework odličan je izbor. Pruža jednostavan API prilagođen Pythonu putem `FoundryChatClient` koji vam omogućuje definiranje agenata s alatima i uputama u samo nekoliko redaka koda.

>P: Potrebna mi je implementacija na razini poduzeća s integracijama Azure kao što su Search i izvršavanje koda

> O: Microsoft Foundry Agent Service najbolje odgovara. To je platformna usluga koja pruža ugrađene mogućnosti za više modela, Azure AI Search, Bing Search i Azure Functions. Olakšava izradu agenata na portalu Foundry i njihovu implementaciju u velikom opsegu.
 
> P: Još sam zbunjen, samo mi daj jednu mogućnost
>
> O: Započnite s Microsoft Agent Frameworkom za izradu agenata, a zatim upotrijebite Microsoft Foundry Agent Service kada ih budete trebali implementirati i skalirati u produkciji. Taj vam pristup omogućuje brzu iteraciju logike agenta uz jasan put do implementacije u poduzeću.
 
Sažmimo ključne razlike u tablici:

| Okvir | Fokus | Temeljni koncepti | Slučajevi upotrebe |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Pojednostavljeni SDK za agente s pozivanjem alata | Agenti, alati, Azure Identity | Izrada AI agenata, upotreba alata, tijekovi rada s više koraka |
| Microsoft Foundry Agent Service | Fleksibilni modeli, sigurnost za poduzeća, generiranje koda, pozivanje alata | Modularnost, suradnja, orkestracija procesa | Sigurna, skalabilna i fleksibilna implementacija AI agenata |

## Vrste Microsoftovih agenata ukratko

Microsoft klasificira agente prema platformi pa ista riječ može opisivati različite mogućnosti. Započnite jednim pitanjem: **tko upravlja orkestracijom i okruženjem za izvršavanje — Microsoft ili vi?** Orkestracija znači odlučivanje o tome što slijedi: pozvati model, upotrijebiti alat ili delegirati posao. Okruženje za izvršavanje jest okruženje koje provodi te korake.

To pitanje razmatrajte odvojeno od vrsta agenata utemeljenih na ponašanju iz Lekcije 01. Putni pomoćnik usmjeren na cilj mogao bi upotrebljavati nekoliko različitih Microsoftovih platformi. Ovdje birate kako ga izraditi i pokrenuti, a ne mijenjate njegov cilj. Najprije odlučite kolikim dijelom izvršavanja agenta trebate upravljati, a zatim usporedite mogućnosti platformi.

### Microsoft 365 Copilot

Ako vaši korisnici rade u okruženju Microsoft 365 Copilot, odaberite želite li proširiti vlastiti mehanizam Copilota ili povezati agenta koji ima vlastiti mehanizam. Oba pristupa mogu agenta smjestiti ondje gdje ljudi rade; važna je razlika u tome tko upravlja njegovim modelima i orkestracijom.

| Vrsta | Što je to | Tko njime upravlja | Izradite pomoću |
| --- | --- | --- | --- |
| Deklarativni agent | Dodaje vaše upute, znanje i akcije orkestratoru i modelima Copilota. Nasljeđuje Microsoft 365 sigurnosne zahtjeve, zahtjeve za usklađenost i odgovornu umjetnu inteligenciju. | Microsoft upravlja mehanizmom u okruženju Microsoft 365. Nije potrebno dodatno hosting-okruženje za agenta. | Agent Builder ili Copilot Studio; Work IQ Dev Tools trenutačna je preporuka za podržane scenarije profesionalnog programiranja. |
| Agent s prilagođenim mehanizmom | Omogućuje vam odabir modela, orkestracije, znanja i vještina za složene, autonomne scenarije ili scenarije interakcije agenata. | Vaš odabrani mehanizam pokreće se izvan ugrađene Copilotove orkestracije. Za prilagođena rješenja potrebno je hosting-okruženje izvan okruženja Microsoft 365; Copilot Studio nudi upravljanu mogućnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nemojte odabirati samo prema aplikaciji u kojoj se agent pojavljuje. Iskustvo u aplikaciji Teams ili Outlook ne znači automatski da je riječ o deklarativnom agentu. Ako iza tog iskustva trebate vlastite modele i orkestraciju, umjesto toga razmotrite agenta s prilagođenim mehanizmom. S prilagođenim mehanizmom odgovorni ste i za osiguravanje da vaše rješenje ispunjava sigurnosne zahtjeve, zahtjeve za usklađenost i odgovornu umjetnu inteligenciju.

### Microsoft Foundry Agent Service

U okruženju Azure, Foundry Agent Service nudi sličan izbor između konfiguracije i koda. Odaberite agenta upita kada su vam potrebni samo upute, model i alati. Odaberite hostiranog agenta kada vaša aplikacija treba osigurati okvir i orkestraciju.

| Vrsta | Što je to | Tko njime upravlja | Odaberite ga kada |
| --- | --- | --- | --- |
| Agent upita | Konfiguracija modela, uputa i alata s kontrolom verzija, koja se poziva putem Responses API-ja. | Foundry upravlja orkestracijom i okruženjem za izvršavanje. | Želite najbrži put bez implementacije koda za orkestraciju. |
| Agent upita s mehanizmom Microsoft Copilot (pretpregled) | Ista vrsta agenta upita, s neobaveznim upravljanim okruženjem za izvršavanje mehanizma. | Foundry upravlja mehanizmom i njegovim izoliranim radnim prostorom. | Potreban vam je podržan rad s datotekama, alatima ili vještinama u više koraka i prihvaćate ograničenja pretpregleda. |
| Agent upita temeljen na glasu | Glasovni agent u stvarnom vremenu povezan putem usluge Voice Live. | Foundry upravlja glasovnom orkestracijom. | Potrebne su vam glasovne interakcije bez hostiranja glasovne orkestracije. |
| Hostirani agent | Vaš kod i okvir, primjerice Microsoft Agent Framework ili LangGraph, koji se izvode u spremniku. | Vi upravljate logikom agenta; Foundry osigurava krajnju točku, identitet, skaliranje i vidljivost. | Potreban vam je vlastiti okvir, stanje, međuoprema ili orkestracija više agenata. Ovo je put implementacije za kod Agent Frameworka u ovom tečaju. |

Za pozivanje Foundryja nije potreban spremljeni agent. Pozovite Responses API izravno ako vaša aplikacija pri svakom zahtjevu šalje model, upute i alate. Tu mogućnost nemojte poistovjećivati sa spremljenim agentom upita: definicija agenta nalazi se u vašoj aplikaciji, a ne u resursu agenta Foundryja s kontrolom verzija.

> [!NOTE]
> Deklarativni tijekovi rada Foundryja (pretpregled) povučeni su 1. prosinca 2026. Umjesto toga upotrijebite orkestraciju temeljenu na kodu s Microsoft Agent Frameworkom. Ovo povlačenje ne utječe na orkestraciju temeljenu na kodu u hostiranim agentima. Pogledajte [smjernice za migraciju tijekova rada](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Mehanizam Microsoft Copilot — okruženje za izvršavanje, a ne nova vrsta agenta

Mehanizam je sustav oko modela koji pokreće petlju agenta. **Mehanizam Microsoft Copilot (pretpregled)** odlučuje o sljedećem koraku tijekom izvršavanja, poziva alate, primjenjuje vještine, radi s datotekama u izoliranom okruženju i delegira zadatke podređenim agentima. Microsoft pokreće tu petlju i izolirano okruženje; vi osiguravate znanje, vještine i alate.

**U Foundryju (javni pretpregled)**, najavljenom 28. listopada 2026., mehanizam je neobavezno okruženje za izvršavanje agenata upita. Vaš resurs ostaje agent upita i dalje ga pozivate putem Responses API-ja. Odabirom tog okruženja za izvršavanje vaš se agent ne pretvara u hostiranog agenta.

Dodaje ugrađene alate za datotečni sustav, ljusku, dohvaćanje s weba i podagente, uz podržane alate MCP i višekratno upotrebljive vještine zapakirane kao mape s `SKILL.md`. Svaki razgovor dobiva zaseban radni prostor u izoliranom okruženju. Povežite ovu ideju s [inženjeringom konteksta u Lekciji 12](../12-context-engineering/README.md): vještine agentu daju višekratno upotrebljive postupke i popratni kontekst za njegov rad.

**U okruženju Copilot Studio (pretpregled)** mehanizam je alternativa standardnom mehanizmu. Agenta opisujete prirodnim jezikom umjesto da izrađujete izričite teme razgovora. Vještine zamjenjuju alate upita, kuke zamjenjuju teme, a tumač koda ugrađen je. Memorija (pretpregled) dodaje kontekst iz prethodnih interakcija; pregledajte [Lekciju 13](../13-agent-memory/README.md) za osnovne koncepte memorije. Izrada, testiranje, vrednovanje i upotreba tih agenata mogu trošiti Copilot Credits putem naplate prema potrošnji.

Prije odabira provjerite ograničenja pretpregleda. U Foundryju odaberite mehanizam samo prilikom izrade agenta; ne možete promijeniti postojeći agent, a korištenje vlastitog modela nije podržano. U Copilot Studiju također ga birate prilikom izrade, no trenutačna dokumentacija podržava stvaranje agenta koji upotrebljava mehanizam iz agenta sa standardnim mehanizmom; povratni prijenos nije podržan. Nemojte pretpostavljati da obje platforme imaju jednake mogućnosti migracije. Microsoft ne preporučuje upotrebu pretpregleda mehanizma Foundryja za produkcijska radna opterećenja.

### Što odabrati?

> P: Moj se agent nalazi u aplikaciji Teams ili Outlook, a želim da Microsoft upravlja svime.
>
> O: Odaberite deklarativni agent koji upotrebljava mehanizam Microsoft 365 Copilot.

> P: Želim najbržeg upravljanog agenta u okruženju Azure.
>
> O: Započnite s agentom upita Foundryja.

> P: Moj agent upita treba raditi s datotekama, alatima i vještinama u više koraka, a pretpregled mi odgovara.
>
> O: Razmotrite agenta upita s mehanizmom Microsoft Copilot (pretpregled).

> P: Potreban mi je vlastiti okvir, stanje, međuoprema ili orkestracija više agenata.
>
> O: Odaberite hostiranog agenta Foundryja.

> P: Potrebni su mi vlastiti modeli i orkestracija, ali korisnici pristupaju agentu u okruženju Microsoft 365 Copilot.
>
> O: Odaberite agenta s prilagođenim mehanizmom.

Pravilo koje vrijedi u većini slučajeva: **Želite da Microsoft upravlja „mozgom”? Deklarativni agent ili agent upita. Trebate sami upravljati „mozgom”? Agent s prilagođenim mehanizmom ili hostirani agent.** Ovdje se „mozak” odnosi na orkestraciju, a ne samo na odabir modela.

### Provjera znanja

**1. Je li mehanizam Microsoft Copilot nova vrsta agenta?**

<details>
<summary>Odgovor</summary>

Ne. To je izbor okruženja za izvršavanje; agent upita Foundryja ostaje agent upita.
</details>

**2. Koja vrsta agenta Foundryja implementira kod Microsoft Agent Frameworka?**

<details>
<summary>Odgovor</summary>

Hostirani agent.
</details>

**3. Koja vrsta agenta za Microsoft 365 upotrebljava vlastiti orkestrator Copilota?**

<details>
<summary>Odgovor</summary>

Deklarativni agent.
</details>

## Mogu li izravno integrirati postojeće alate iz ekosustava Azure ili su mi potrebna samostalna rješenja?

Odgovor je da, postojeće alate iz ekosustava Azure možete izravno integrirati, osobito s Microsoft Foundry Agent Serviceom, jer je osmišljen za besprijekoran rad s drugim uslugama Azure. Mogli biste, primjerice, integrirati Bing, Azure AI Search i Azure Functions. Postoji i duboka integracija s Microsoft Foundryjem.

Microsoft Agent Framework također se integrira s uslugama Azure putem `FoundryChatClient` i identiteta Azure, što vam omogućuje izravno pozivanje usluga Azure iz alata agenta.

## Primjeri koda

Za bilježnicu Foundryja dovršite [postavljanje tečaja i provjere prijave](../00-course-setup/README.md#verify-your-setup). Zasebna bilježnica za Azure OpenAI izravno poziva model; uspješno pokretanje te bilježnice ne provjerava pristup vašem projektu Foundryja.

- Vježba na portalu: [Stvaranje agenta u okruženju Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Stvaranje i pozivanje agenta upita Foundryja s mehanizmom Copilot (pretpregled)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementacija hostiranog agenta Agent Frameworka](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Imate još pitanja o okvirima za AI agente?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima otvorenih vrata i dobili odgovore na pitanja o AI agentima.

## Reference

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled okvira Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Usporedba deklarativnih agenata i agenata s prilagođenim mehanizmom za Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pregled usluge Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti upita u okruženju Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementacija hostiranog agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Primjer hostiranog agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Upotreba mehanizma Microsoft Copilot s agentima upita (pretpregled)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Najava mehanizma Microsoft Copilot u Foundryju (28. listopada 2026.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Mehanizam Microsoft Copilot u okruženju Copilot Studio (pretpregled)</a>

## Prethodna lekcija

[Uvod u AI agente i slučajeve upotrebe agenata](../01-intro-to-ai-agents/README.md)

## Sljedeća lekcija

[Razumijevanje obrazaca dizajna agentskih sustava](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->