[![Raziščite ogrodja AI agentov](../../../translated_images/sl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite na zgornjo sliko za ogled videa te lekcije)_

# Raziščite ogrodja AI agentov

Ogrodja AI agentov so programske platforme, zasnovane za poenostavitev ustvarjanja, nameščanja in upravljanja AI agentov. Ta ogrodja razvijalcem ponujajo že izdelane komponente, abstrakcije in orodja, ki poenostavljajo razvoj kompleksnih AI sistemov.

Ta ogrodja pomagajo razvijalcem, da se osredotočijo na edinstvene vidike svojih aplikacij, saj zagotavljajo standardizirane pristope za pogoste izzive pri razvoju AI agentov. Izboljšujejo razširljivost, dostopnost in učinkovitost pri gradnji AI sistemov.

## Uvod

Ta lekcija bo zajemala:

- Kaj so ogrodja AI agentov in kaj razvijalcem omogočajo doseči?
- Kako lahko ekipe uporabljajo ta ogrodja za hitro prototipiranje, iteracijo in izboljšanje zmogljivosti agentov?
- Kakšne so razlike med ogrodji in orodji, ki jih je ustvaril Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> in <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Ali lahko neposredno integriram svoje obstoječe Azure ekosistemske pripomočke ali potrebujem samostojne rešitve?
- Kaj je Microsoft Foundry Agent Service in kako mi pomaga?
- Kateri Microsoft agenti ustrezajo vašim potrebam in kako Microsoft Copilot harness (predogled) spreminja izvajanje?

## Cilji učenja

Cilji te lekcije so vam pomagati razumeti:

- Vlogo ogrodij AI agentov pri razvoju AI.
- Kako uporabiti ogrodja AI agentov za gradnjo inteligentnih agentov.
- Ključne zmogljivosti, ki jih omogočajo ogrodja AI agentov.
- Razlike med Microsoft Agent Framework in Microsoft Foundry Agent Service.
- Kako izbrati Microsoft agentne tipe glede na lastništvo orkestracije in izvajanja ter razlikovati agentni tip od Microsoft Copilot harness (predogled).

## Kaj so ogrodja AI agentov in kaj razvijalcem omogočajo?

Tradicionalna AI ogrodja vam lahko pomagajo integrirati AI v vaše aplikacije in jih izboljšati na naslednje načine:

- **Personalizacija**: AI lahko analizira vedenje uporabnika in preference, da zagotovi personalizirana priporočila, vsebine in izkušnje.
Primer: Streaming storitve kot je Netflix uporabljajo AI za predlaganje filmov in oddaj na podlagi zgodovine ogleda, kar poveča angažiranost in zadovoljstvo uporabnika.
- **Avtomatizacija in učinkovitost**: AI lahko avtomatizira ponavljajoče naloge, poenostavi delovne tokove in izboljša operativno učinkovitost.
Primer: Aplikacije za podporo strankam uporabljajo AI-podprte klepetalne bote za obravnavo pogostih vprašanj, s čimer zmanjšujejo čas odziva in sproščajo človeške agente za bolj zahtevne primere.
- **Izboljšana uporabniška izkušnja**: AI lahko izboljša celotno uporabniško izkušnjo z inteligentnimi funkcijami, kot so prepoznavanje glasu, obdelava naravnega jezika in napovedno tipkanje.
Primer: Virtualni asistenti, kot sta Siri in Google Assistant, uporabljajo AI za razumevanje in odzivanje na glasovna ukaza, kar olajša interakcijo uporabnikov z napravami.

### To zveni odlično, zakaj potem potrebujemo AI Agent Framework?

Ogrodja AI agentov predstavljajo nekaj več od samo AI ogrodij. Namenjena so omogočanju ustvarjanja inteligentnih agentov, ki lahko komunicirajo z uporabniki, drugimi agenti in okoljem za doseganje specifičnih ciljev. Ti agenti lahko kažejo avtonomno vedenje, sprejemajo odločitve in se prilagajajo spreminjajočim se pogojem. Oglejmo si ključne zmogljivosti, ki jih omogočajo ogrodja AI agentov:

- **Sodelovanje in koordinacija agentov**: Omogoča ustvarjanje več AI agentov, ki lahko sodelujejo, komunicirajo in se usklajujejo za reševanje kompleksnih nalog.
- **Avtomatizacija in upravljanje nalog**: Zagotavlja mehanizme za avtomatizacijo večstopenjskih delovnih tokov, delegiranje nalog in dinamično upravljanje nalog med agenti.
- **Kontekstualno razumevanje in prilagoditev**: Opremlja agente z zmožnostjo razumevanja konteksta, prilagajanja spreminjajočim se okoljem in sprejemanja odločitev na podlagi informacij v realnem času.

Povzemimo, agenti vam omogočajo več, da avtomatizacijo dvignete na višjo raven, da ustvarite inteligentnejše sisteme, ki se lahko prilagajajo in učijo iz svojega okolja.

## Kako hitro prototipirati, iterirati in izboljšati zmogljivosti agenta?

To je hitro spreminjajoče se področje, vendar obstajajo nekatere skupne stvari med večino ogrodij AI agentov, ki vam lahko pomagajo hitro prototipirati in iterirati, in sicer modularne komponente, sodelovalna orodja in učenje v realnem času. Poglejmo jih podrobneje:

- **Uporabite modularne komponente**: AI SDK-ji ponujajo že izdelane komponente, kot so AI in spominski priključki, klic funkcij z uporabo naravnega jezika ali vtičnikov za kodo, predloge pozivov in drugo.
- **Izkoristite sodelovalna orodja**: Oblikujte agente z določenimi vlogami in nalogami, kar omogoča testiranje in izboljšanje sodelovalnih delovnih tokov.
- **Učenje v realnem času**: Uvedite povratne zanke, kjer se agenti učijo iz interakcij in dinamično prilagajajo svoje vedenje.

### Uporabite modularne komponente

SDK-ji, kot je Microsoft Agent Framework, ponujajo že izdelane komponente, kot so AI priključki, definicije orodij in upravljanje agentov.

**Kako lahko ekipe to uporabijo**: Ekipe lahko hitro sestavijo te komponente za izdelavo funkcionalnega prototipa brez začetka iz nič, kar omogoča hitro eksperimentiranje in iteracijo.

**Kako to deluje v praksi**: Lahko uporabite že izdelan parser za izvleček informacij iz uporabniškega vnosa, pomnilniški modul za shranjevanje in pridobivanje podatkov ter generator pozivov za interakcijo z uporabniki, vse brez gradnje teh komponent iz nič.

**Primer kode**. Poglejmo primer, kako lahko uporabite Microsoft Agent Framework z `FoundryChatClient`, da model odgovori na uporabniški vnos z uporabo klica orodij:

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

Iz tega primera lahko vidite, kako lahko uporabite že izdelan parser za izvleček ključnih informacij iz uporabniškega vnosa, kot so izhodišče, destinacija in datum zahteve po rezervaciji leta. Ta modularni pristop vam omogoča, da se osredotočite na logiko na višji ravni.

### Izkoristite sodelovalna orodja

Ogrodja, kot je Microsoft Agent Framework, omogočajo ustvarjanje več agentov, ki lahko sodelujejo.

**Kako ekipe to uporabijo**: Ekipe lahko zasnujejo agente z določenimi vlogami in nalogami, kar jim omogoča testiranje in izboljševanje sodelovalnih delovnih tokov ter povečanje splošne učinkovitosti sistema.

**Kako to deluje v praksi**: Lahko ustvarite ekipo agentov, kjer ima vsak agent specializirano funkcijo, kot je pridobivanje podatkov, analiza ali sprejemanje odločitev. Ti agenti lahko komunicirajo in delijo informacije za dosego skupnega cilja, kot je odgovor na uporabniško vprašanje ali dokončanje naloge.

**Primer kode (Microsoft Agent Framework)**:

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

V prejšnji kodi lahko vidite, kako ustvariti nalogo, ki vključuje več agentov, ki sodelujejo pri analiziranju podatkov. Vsak agent opravlja določeno funkcijo, naloga pa se izvede z usklajevanjem agentov za doseganje želenega rezultata. Z ustvarjanjem namensko dodeljenih agentov s specializiranimi vlogami lahko izboljšate učinkovitost in delovanje naloge.

### Učenje v realnem času

Napredna ogrodja nudijo zmogljivosti za razumevanje konteksta in prilagajanje v realnem času.

**Kako ekipe to uporabijo**: Ekipe lahko uvedejo povratne zanke, kjer se agenti učijo iz interakcij in dinamično prilagajajo svoje vedenje, kar vodi v stalno izboljšavo in izpopolnjevanje zmogljivosti.

**Kako to deluje v praksi**: Agenti lahko analizirajo uporabniške povratne informacije, podatke iz okolja in rezultate nalog, da posodobijo svojo bazo znanja, prilagodijo algoritme za odločanje in skozi čas izboljšajo delovanje. Ta iterativni učni proces omogoča agentom prilagoditev spreminjajočim se pogojem in uporabniškim željam, kar izboljša učinkovitost celotnega sistema.

## Kakšne so razlike med Microsoft Agent Framework in Microsoft Foundry Agent Service?

Obstaja veliko načinov za primerjavo teh pristopov, poglejmo pa nekaj ključnih razlik glede na zasnovo, zmogljivosti in ciljne primere uporabe:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework zagotavlja poenostavljen SDK za gradnjo AI agentov z uporabo `FoundryChatClient`. Omogoča razvijalcem ustvarjanje agentov, ki uporabljajo Azure OpenAI modele z vgrajenim klicem orodij, upravljanjem pogovorov in varnostjo na ravni podjetja prek Azure identitete.

**Primeri uporabe**: Gradnja produkcijsko pripravljenih AI agentov z uporabo orodij, večstopenjskimi delovnimi tokovi in scenariji integracije v podjetju.

Tukaj so nekateri pomembni osnovni koncepti Microsoft Agent Framework:

- **Agenti**. Agent se ustvari preko `FoundryChatClient` in konfigurira z imenom, navodili in orodji. Agent lahko:
  - **Obdeluje uporabniška sporočila** in generira odgovore z uporabo Azure OpenAI modelov.
  - **Samodejno kliče orodja** glede na kontekst pogovora.
  - **Vzdržuje stanje pogovora** skozi več interakcij.

  Tukaj je primerek kode, ki prikazuje, kako ustvariti agenta:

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

- **Orodja**. Ogrodje podpira definiranje orodij kot Python funkcij, ki jih agent lahko samodejno kliče. Orodja se registrirajo ob ustvarjanju agenta:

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

- **Koordinacija več agentov**. Lahko ustvarite več agentov z različnimi specializacijami in sodelujete pri njihovem delu:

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

- **Integracija z Azure identiteto**. Ogrodje uporablja `AzureCliCredential` (ali `DefaultAzureCredential`) za varno, brezključnično overjanje, kar odpravlja potrebo po upravljanju API ključev neposredno.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (prej Azure AI Agent Service) je upravljana platforma za ustvarjanje, nameščanje in skaliranje agentov. Podpira pozivne agente, glasovno podprte pozivne agente in gostovane agente, s podprtimi modeli in orodji iz Microsoft Foundry.

Foundry zagotavlja identiteto, skaliranje in opazovanje. Vaša izbira vrste agenta določa, ali Foundry upravlja orkestracijo ali pa izvajate svojo kodo agenta.

Ta tečaj uporablja Microsoft Agent Framework s Foundry Agent Service V2. Vašo kodo ogrodja namestite kot gostovanega agenta, ko želite gostovanje, upravljano s strani Foundry.

Status predogleda je odvisen od zmogljivosti. Microsoft Copilot harness (predogled) je izbirno okolje za izvajanje, ne pa status celotne storitve.

Odlomki SDK in koncepti niti/izvajanja spodaj prikazujejo starejši Agent Service API, ne pa V2 Responses API sloja tečaja. Za ta model uporabite povezano [trenutno dokumentacijo o prompt-agentu](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents). Starejši primer ustvarja agenta z uporabniško definiranimi orodji:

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

Microsoft Foundry Agent Service ima naslednje osnovne koncepte:

- **Agent**. Microsoft Foundry Agent Service se integrira z Microsoft Foundry. V Microsoft Foundry deluje AI agent kot "pametna" mikro storitev, ki lahko odgovarja na vprašanja (RAG), izvaja dejanja ali popolnoma avtomatizira delovne tokove. Doseže to z združitvijo moči generativnih AI modelov z orodji, ki mu omogočajo dostop do in interakcijo z resničnimi podatkovnimi viri. Tukaj je primer agenta:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    V tem primeru je agent ustvarjen z modelom `gpt-5-mini`, imenom `my-agent` in navodili `You are helpful agent`. Agent je opremljen z orodji in viri za izvajanje nalog interpretacije kode.

- **Nit in sporočila**. Nit je še en pomemben koncept. Predstavlja pogovor ali interakcijo med agentom in uporabnikom. Niti se lahko uporabljajo za sledenje napredka pogovora, shranjevanje informacij o kontekstu in upravljanje stanja interakcije. Tukaj je primer niti:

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

    V prejšnji kodi je ustvarjena nit. Nato je poslano sporočilo niti. Z klicem `create_and_process_run` je agentu naročeno, naj opravi delo na niti. Na koncu so sporočila pridobljena in zabeležena, da se vidi odgovor agenta. Sporočila nakazujejo napredek pogovora med uporabnikom in agentom. Pomembno je tudi razumeti, da so sporočila lahko različnih vrst, kot so besedilo, slika ali datoteka, kar pomeni, da je agentovo delo povzročilo na primer slikovni ali besedilni odgovor. Kot razvijalec lahko te informacije nato uporabite za nadaljnjo obdelavo odgovora ali njegovo predstavitev uporabniku.

- **Integrira se z Microsoft Agent Framework**. Microsoft Foundry Agent Service nemoteno deluje z Microsoft Agent Framework, kar pomeni, da lahko gradite agente z uporabo `FoundryChatClient` in jih nameščate preko Agent Service za produkcijske scenarije.

**Primeri uporabe**: Microsoft Foundry Agent Service je zasnovan za podjetniške aplikacije, ki potrebujejo varno, razširljivo in prilagodljivo nameščanje AI agentov.

## Kakšna je razlika med tema pristopoma?
 
Morda se zdi, da obstaja prekrivanje, a so ključne razlike v zasnovi, zmogljivostih in ciljni uporabi:
 
- **Microsoft Agent Framework (MAF)**: Je produkcijsko pripravljen SDK za gradnjo AI agentov. Zagotavlja poenostavljen API za ustvarjanje agentov z klicem orodij, upravljanjem pogovorov in integracijo Azure identitete.
- **Microsoft Foundry Agent Service**: Je platformna in namestitvena storitev v Microsoft Foundry za agente. Nudi vgrajeno povezljivost do storitev, kot so Azure OpenAI, Azure AI Search, Bing Search in izvajanje kode.
 
Še vedno niste prepričani, katerega izbrati?

### Primeri uporabe
 
Poglejmo, če vam lahko pomagamo, tako da pregledamo nekatere pogoste primere uporabe:
 
> V: Gradim produkcijske AI agentne aplikacije in želim hitro začeti
>

>O: Microsoft Agent Framework je odlična izbira. Ponudi preprost, Python podoben API prek `FoundryChatClient`, ki vam omogoča definiranje agentov z orodji in navodili v le nekaj vrsticah kode.

>V: Potrebujem podjetniško nameščanje z Azure integracijami, kot so Search in izvajanje kode
>
> O: Microsoft Foundry Agent Service je najbolj primeren. Je platformna storitev, ki zagotavlja vgrajene zmogljivosti za več modelov, Azure AI Search, Bing Search in Azure Functions. Omogoča enostavno izdelavo agentov v Foundry portalu in njihovo skaliranje.
 
> V: Še vedno sem zmeden, samo dajte mi eno možnost
>
> O: Začnite z Microsoft Agent Framework za gradnjo agentov, nato pa uporabite Microsoft Foundry Agent Service, ko je potrebno nameščanje in skaliranje v produkciji. Ta pristop vam omogoča hitro iteracijo vaše logike agenta hkrati pa jasen način za nameščanje v podjetju.
 
Povzemimo ključne razlike v tabeli:

| Ogrodje | Osredotočenost | Osnovni koncepti | Primeri uporabe |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Poenostavljen agent SDK z možnostjo klicanja orodij | Agent, Orodja, Azure Identity | Gradnja AI agentov, uporaba orodij, večstopenjski delovni tokovi |
| Microsoft Foundry Agent Service | Prilagodljivi modeli, varnost za podjetja, Generiranje kode, Klicanje orodij | Modularnost, Sodelovanje, Orkestracija procesov | Varen, razširljiv in prilagodljiv zagon AI agentov |

## Pregled Microsoftovih vrst agentov

Microsoft uvršča agente glede na platformo, zato ista beseda lahko pomeni različne izbire. Začnite z enim vprašanjem: **kdo nadzoruje orkestracijo in čas izvajanja — Microsoft ali vi?** Orkestracija pomeni odločanje, kaj se zgodi naslednje: klic modela, uporaba orodja ali delegiranje dela. Čas izvajanja je okolje, ki izvaja te korake.

To vprašanje ločite od vrst agentov, ki temeljijo na vedenju, kot je razloženo v lekciji 01. Ciljno usmerjeni potovalni asistent lahko uporablja več različnih Microsoftovih platform. Tu izbirate, kako ga boste zgradili in zagnali, ne spreminjate njegovega cilja. Najprej se odločite, koliko izvajanja agenta želite imeti pod nadzorom, nato primerjajte platformne možnosti.

### Microsoft 365 Copilot

Če vaši uporabniki delajo v Microsoft 365 Copilot, izbirajte med razširitvijo lastnega motorja Copilota in povezavo agenta z lastnim motorjem. Obe pristopi lahko agenta postavita tam, kjer ljudje delajo; pomembna razlika je, kdo nadzoruje njegove modele in orkestracijo.

| Vrsta | Kaj je | Kdo ga poganja | Zgradite z |
| --- | --- | --- | --- |
| Deklarativni agent | Dodaja vaša navodila, znanje in akcije v Copilotov orkestrator in modele. Deduje varnost Microsoft 365, skladnost in zahteve Responsible AI. | Microsoft poganja motor v Microsoft 365. Ni potrebnega dodatnega gostovanja agenta. | Agent Builder ali Copilot Studio; Work IQ Dev Tools je trenutno priporočilo za podprte pro-kodne scenarije. |
| Agent s prilagojenim motorjem | Omogoča izbor modelov, orkestracije, znanja in veščin za kompleksne, avtonomne ali agent-agenta scenarije. | Izbran motor teče zunaj vgrajene Copilotove orkestracije. Prilagojene rešitve zahtevajo gostovanje izven Microsoft 365; Copilot Studio nudi upravljano možnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne izbirajte samo glede na aplikacijo, kjer se agent pojavi. Izkušnja v Teams ali Outlook ne pomeni avtomatsko deklarativnega agenta. Če potrebujete svoje modele in orkestracijo za to izkušnjo, raje razmislite o agentu s prilagojenim motorjem. Z lastnim motorjem ste tudi odgovorni za zagotovitev, da vaša rešitev izpolnjuje varnostne, skladnostne in Responsible AI zahteve.

### Microsoft Foundry Agent Service

V Azure Foundry Agent Service ponuja podobno izbiro med konfiguracijo in kodo. Izberite prompt agenta, ko navodila, model in orodja opredeljujejo vaše potrebe. Izberite gostovanega agenta, ko vaša aplikacija zagotavlja ogrodje in orkestracijo.

| Vrsta | Kaj je | Kdo ga poganja | Izberite, ko |
| --- | --- | --- | --- |
| Prompt agent | Verzijska konfiguracija modela, navodil in orodij, klicana prek Responses API. | Foundry upravlja orkestracijo in čas izvajanja. | Želite najhitrejšo pot brez nameščanja kode za orkestracijo. |
| Govorni prompt agent | Agent v realnem času, povezan preko Voice Live. | Foundry upravlja glasovno orkestracijo. | Potrebujete govorjene interakcije brez gostovanja glasovne orkestracije. |
| Gostovani agent | Vaša koda in ogrodje, kot so Microsoft Agent Framework ali LangGraph, ki teče v kontejnerju. | Vi ste lastnik logike agenta; Foundry zagotavlja končno točko, identiteto, skaliranje in opazovanje. | Potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali več-agentno orkestracijo. To je pot nameščanja kode Agent Framework v tečaju. |

Klic Foundry ni odvisen od shranjenega agenta. Kličite Responses API neposredno, če vaša aplikacija zagotavlja model, navodila in orodja pri vsakem zahtevku. To možnost ločite od shranjenega prompt agenta: definicija agenta živi v vaši aplikaciji, ne v verzijskem Foundry agent viru.

> [!NOTE]
> Deklarativni delovni tokovi Foundry (predogled) so prenehali 1. decembra 2026. Uporabite orkestracijo na osnovi kode z Microsoft Agent Framework namesto tega. Ta upokojitev ne vpliva na orkestracijo na osnovi kode v gostovanih agentih. Glejte [navodila za migracijo delovnih tokov](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — čas izvajanja, ne nova vrsta agenta

Harness je motor okoli modela, ki izvaja zanko agenta. **Microsoft Copilot harness (predogled)** odloča naslednji korak med izvajanjem, kliče orodja, uporablja veščine, dela z datotekami v peskovniku in delegira naloge podagentom. Microsoft izvaja to zanko in peskovnik; vi zagotavljate znanje, veščine in orodja.

**V Foundryju (javni predogled)**, predstavljenem 28. oktobra 2026, je harness izbirno čas izvajanja za prompt agente. Vaš vir ostane prompt agent, še vedno ga kličete prek Responses API. Izbira tega čas izvajanja ne spremeni vašega agenta v gostovanega agenta.

Dodaja vgrajena orodja za datotečni sistem, ukazno vrstico, spletni dostop in podagente, poleg podprtih MCP orodij in ponovno uporabnih veščin, pakiranih kot mape z `SKILL.md`. Vsak pogovor dobi ločeno peskovniško delovno okolje. Povežite to idejo s [kontekstnim inženiringom v Lekciji 12](../12-context-engineering/README.md): veščine dajejo agentu ponovno uporabne postopke in podporni kontekst za njegovo delo.

**V Copilot Studiu (predogled)** je harness alternativa standardnemu harnessu. Agent opišite v naravnem jeziku namesto, da ustvarjate eksplicitne teme pogovora. Veščine nadomestijo prompt orodja, kljuke nadomestijo teme, in interpretator kode je vgrajen. Pomnilnik (predogled) dodaja kontekst prejšnjih interakcij; preglejte [Lekcijo 13](../13-agent-memory/README.md) za osnovne koncepte pomnilnika. Gradnja, testiranje, vrednotenje in uporaba teh agentov lahko porabita kredite Copilot prek obračunavanja glede na uporabo.

Pred izbiro preverite meje predogleda. V Foundryju izberite harness samo ob ustvarjanju agenta; ne morete zamenjati obstoječega agenta in funkcija prinesi-svoj-model ni podprta. V Copilot Studiu tudi izbirate med ustvarjanjem, vendar trenutna dokumentacija podpira ustvarjanje agenta z močjo harness iz agenta s standardnim harnessom; povratni prenos ni podprt. Ne domnevajte, da obe platformi imata identične migracijske možnosti. Microsoft ne priporoča predogleda Foundry harness za produkcijsko uporabo.

### Katero naj izberem?

> V: Moj agent je v Teams ali Outlook, in želim, da Microsoft poganja vse.
>
> O: Izberite deklarativnega agenta z motorjem Microsoft 365 Copilot.

> V: Želim najhitrejšega nadzorovanega agenta v Azure.
>
> O: Začnite s Foundry prompt agentom.

> V: Moj prompt agent potrebuje večstopenjsko delo z datotekami, orodji in veščinami, in predogled je v redu.
>
> O: Razmislite o prompt agentu z Microsoft Copilot harness (predogled).

> V: Potrebujem svoje ogrodje, stanje, vmesno programsko opremo ali več-agentno orkestracijo.
>
> O: Izberite Foundry gostovanega agenta.

> V: Potrebujem svoje modele in orkestracijo, a uporabniki srečajo agenta v Microsoft 365 Copilot.
>
> O: Izberite agenta s prilagojenim motorjem.

Priporočilo: **Želite, da Microsoft pelje “možgane”? Deklarativni ali prompt agent. Potrebujete nadzor nad “možgani”? Agent s prilagojenim motorjem ali gostovani agent.** Tukaj “možgani” pomenijo orkestracijo, ne samo izbiro modela.

### Preverjanje znanja

**1. Ali je Microsoft Copilot harness nova vrsta agenta?**

<details>
<summary>Odgovor</summary>

Ne. To je izbira časa izvajanja; Foundry prompt agent ostane prompt agent.
</details>

**2. Katera vrsta Foundry agenta namešča Microsoft Agent Framework kodo?**

<details>
<summary>Odgovor</summary>

Gostovani agent.
</details>

**3. Katera vrsta Microsoft 365 agenta uporablja Copilotov lastni orkestrator?**

<details>
<summary>Odgovor</summary>

Deklarativni agent.
</details>

## Ali lahko neposredno integriram svoja obstoječa Azure orodja, ali potrebujem samostojne rešitve?

Odgovor je da, lahko neposredno integrirate svoja obstoječa Azure orodja posebej z Microsoft Foundry Agent Service, saj je zasnovan za nemoteno delovanje z drugimi Azure storitvami. Na primer, lahko integrirate Bing, Azure AI Search in Azure Functions. Prav tako je globoka integracija z Microsoft Foundry.

Microsoft Agent Framework se prav tako integrira z Azure storitvami prek `FoundryChatClient` in Azure Identity, kar omogoča klice Azure storitev neposredno iz orodij agenta.

## Primeri kode

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Imate več vprašanj o AI Agent Frameworkih?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), da spoznate druge učence, se udeležite ur uradnega posvetovanja in dobite odgovore na vprašanja o AI agentih.

## Viri

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Primerjava deklarativnih in agentov s prilagojenim motorjem v Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pregled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agenti v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Uporaba Microsoft Copilot harness s prompt agenti (predogled)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Napoved Microsoft Copilot harness v Foundryju (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness v Copilot Studio (predogled)</a>

## Prejšnja lekcija

[Uvod v AI agente in primere uporabe agentov](../01-intro-to-ai-agents/README.md)

## Naslednja lekcija

[Razumevanje agentnih oblikovalskih vzorcev](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->