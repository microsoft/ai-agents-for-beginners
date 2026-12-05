[![AI-agendi raamistikud uurimas](../../../translated_images/et/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klõpsa ülaloleval pildil, et vaadata selle õppetunni videot)_

# AI-agendi raamistikud

AI-agendi raamistikud on tarkvaraplatvormid, mis on loodud lihtsustama AI-agentide loomist, juurutamist ja haldamist. Need raamistikud pakuvad arendajatele eelnevalt koostatud komponente, abstraktsioone ja tööriistu, mis sujuvdavad keerukate AI-süsteemide arendamist.

Need raamistikud aitavad arendajatel keskenduda oma rakenduste ainulaadsetele aspektidele, pakkudes standardiseeritud lähenemisviise levinud probleemide lahendamiseks AI-agentide arenduses. Need parandavad AI-süsteemide skaleeritavust, kättesaadavust ja tõhusust.

## Sissejuhatus

See õppetund hõlmab:

- Mis on AI-agentide raamistikud ja mida need arendajatele võimaldavad saavutada?
- Kuidas meeskonnad saavad neid kasutada, et kiiresti prototüüpida, iteratsioonida ja täiustada oma agentide võimeid?
- Millised on erinevused Microsofti poolt loodud raamistikute ja tööriistade vahel (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ja <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kas ma saan otse integreerida oma olemasolevaid Azure ökosüsteemi tööriistu või on mul vaja iseseisvaid lahendusi?
- Mis on Microsoft Foundry Agent Service ja kuidas see mind aitab?
- Millised Microsofti agendi tüübid sobivad sinu vajadustega ja kuidas muudab Microsoft Copiloti kandur (eelvaade) runtime’i?

## Õpieesmärgid

Selle õppetunni eesmärk on aidata sul mõista:

- AI-agentide raamistikude rolli AI-arenduses.
- Kuidas kasutada AI-agentide raamistikuid intelligentsed agentide ehitamiseks.
- Peamisi võimeid, mida AI-agentide raamistikud võimaldavad.
- Erinevusi Microsoft Agent Frameworku ja Microsoft Foundry Agent Service’i vahel.
- Kuidas valida Microsofti agendi tüüpe, lähtudes orkestreerimise ja runtime’i omamisest, ning eristada agendi tüüpi Microsoft Copiloti kandurist (eelvaade).

## Mis on AI-agentide raamistikud ja mida need arendajatele võimaldavad teha?

Traditsioonilised AI raamistikud aitavad sul AI-d integreerida oma rakendustesse ja teha neid rakendusi paremini järgmistel viisidel:

- **Personaliseerimine**: AI suudab analüüsida kasutaja käitumist ja eelistusi, et pakkuda isikupärastatud soovitusi, sisu ja kogemusi.
Näide: Netflixi-laadsed voogedastusplatvormid kasutavad AI-d filmide ja saadete soovitamiseks vaatamiskäitumise põhjal, suurendades kasutajate kaasatust ja rahulolu.
- **Automaatika ja tõhusus**: AI võib automatiseerida korduvaid ülesandeid, sujuvamaks muuta töövooge ja parandada tegevuste tõhusust.
Näide: Klienditeenindusrakendused kasutavad AI-põhiseid vestlusroboteid korduvate päringute lahendamiseks, vähendades reaktsiooniaegu ja vabastades inimagente keerulisemate probleemide jaoks.
- **Paranenud kasutajakogemus**: AI parandab üldist kasutajakogemust, pakkudes nutikaid funktsioone nagu häältuvastus, loomuliku keele töötlemine ja ennustav tekst.
Näide: Virtuaalassistendid nagu Siri ja Google Assistant kasutavad AI-d häälkäskluste mõistmiseks ja neile reageerimiseks, muutes seadmetega suhtlemise lihtsamaks.

### Kõlab ju hästi, miks siis vajame AI-agentide raamistikku?

AI-agentide raamistikud tähendavad midagi enamat kui lihtsalt AI raamistikud. Need on loodud intelligentsed agentid loomiseks, kes suudavad suhelda kasutajate, teiste agentide ja keskkonnaga, et saavutada kindlaid eesmärke. Need agentid võivad käituda iseseisvalt, teha otsuseid ning kohaneda muutuvate tingimustega. Vaadakem AI-agentide raamistikute poolt võimaldatud põhivõimeid:

- **Agentide koostöö ja koordineerimine**: Võimaldavad luua mitmeid AI-agente, kes suudavad üheskoos töötada, suhelda ja koordineerida keerukate ülesannete lahendamist.
- **Ülesannete automatiseerimine ja haldamine**: Pakuvad mehhanisme mitmeastmeliste töövoogude automatiseerimiseks, ülesannete volitamiseks ja dünaamiliseks ülesannete haldamiseks agentide vahel.
- **Kontekstipõhine mõistmine ja kohanemine**: Varustavad agente võimega mõista konteksti, kohaneda muutuvate keskkondadega ja teha otsuseid reaalajas saadud info põhjal.

Kokkuvõtvalt võimaldavad agentid sul teha rohkem, viia automatiseerimise järgmisele tasemele ja luua targemaid süsteeme, mis suudavad keskkonnast õppida ja kohaneda.

## Kuidas kiiresti prototüüpida, iteratsioonida ja täiustada agendi võimeid?

See valdkond areneb kiiresti, kuid enamik AI-agentide raamistikke jagab mõningaid ühiseid omadusi, mis aitavad sul kiiresti prototüüpida ja iteratsioonida – nimelt moodulkomponendid, koostööriistad ja reaalajas õppimine. Vaatame neid lähemalt:

- **Kasuta moodulkomponente**: AI SDK-d pakuvad eelnevalt ehitatud komponente nagu AI- ja mäluühendused, funktsioonikõned loomulikus keeles või koodipluginates, promptide mallid ja enamgi.
- **Kasuta koostöövahendeid**: Disaini agentidele spetsiifilised rollid ja ülesanded, mis võimaldavad neil testida ja täiustada koostööl põhinevaid töövooge.
- **Õpi reaalajas**: Rakenda tagasisideahelad, kus agentid õpivad interaktsioonidest ja kohandavad oma käitumist dünaamiliselt.

### Kasuta moodulkomponente

Näiteks Microsoft Agent Framework pakub eelnevalt ehitatud komponente nagu AI-ühendused, tööriistade definitsioonid ja agentide haldus.

**Kuidas meeskonnad saavad neid kasutada**: Meeskonnad saavad kiiresti kokku panna need komponendid, luues funktsionaalse prototüübi ilma nullist alustamata, võimaldades kiiret katsetamist ja iteratsiooni.

**Kuidas see praksises toimib**: Sa võid kasutada eelnevalt ehitatud parserit, et välja võtta kasutaja sisendist infot, mälu moodulit andmete salvestamiseks ja taastamiseks ning promptide generaatorit kasutajatega suhtlemiseks, ilma et peaksid neid komponente nullist ehitama.

**Näite kood**. Vaatame näidet, kuidas kasutada Microsoft Agent Framework’i koos `FoundryChatClient`, et mudel reageeriks kasutaja sisendile tööriistakõnede abil:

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

Selles näites näed, kuidas kasutad eelnevalt ehitatud parserit, et välja võtta võtmeinfo kasutaja päringust, nagu lennu alguskoht, sihtkoht ja kuupäev. See moodulik lähenemine võimaldab sul keskenduda kõrgtasemel loogikale.

### Kasuta koostöövahendeid

Näiteks Microsoft Agent Framework hõlbustab mitme agendi loomist, kes suudavad üheskoos töötada.

**Kuidas meeskonnad saavad neid kasutada**: Meeskonnad saavad disainida agentidele spetsiifilised rollid ja ülesanded, võimaldades neil katsetada ja täiustada koostööl põhinevaid töövooge ning parandada kogu süsteemi efektiivsust.

**Kuidas see praksises toimib**: Sa võid luua agentide meeskonna, kus iga agent täidab spetsialiseeritud funktsiooni, nagu andmete hankimine, analüüs või otsuste tegemine. Need agentid suhtlevad omavahel ja jagavad infot, et saavutada ühine eesmärk, näiteks vastata kasutaja päringule või täita ülesannet.

**Näite kood (Microsoft Agent Framework)**:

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

Eelnevas koodis näed, kuidas luua ülesanne, mis hõlmab mitut agenti koostöös andmete analüüsimiseks. Iga agent täidab spetsiifilist funktsiooni ja ülesanne täidetakse agentide koordineerimise abil soovitud tulemuse saavutamiseks. Eraldi spetsialiseerunud agentide loomine parandab ülesande tõhusust ja tulemuslikkust.

### Õpi reaalajas

Täiustatud raamistikud pakuvad võimeid reaalajas konteksti mõistmiseks ja kohandumiseks.

**Kuidas meeskonnad saavad neid kasutada**: Meeskonnad võivad rakendada tagasisideahelaid, kus agentid õpivad interaktsioonidest ja kohandavad dünaamiliselt oma käitumist, viies pideva täiustamise ja võimekuste arenguni.

**Kuidas see praksises toimib**: Agentidel on võimalik analüüsida kasutajate tagasisidet, keskkonnaandmeid ja ülesannete tulemusi, uuendada oma teadmistebaasi, kohandada otsustusalgoritme ning parandada aja jooksul tulemuslikkust. See iteratiivne õppeprotsess võimaldab agentidel kohaneda muutuvate tingimustega ja kasutaja eelistustega, parandades kogu süsteemi efektiivsust.

## Millised on erinevused Microsoft Agent Frameworku ja Microsoft Foundry Agent Service’i vahel?

Neid lähenemisi saab võrrelda mitmel moel, aga vaadakem mõningaid peamisi erinevusi disaini, võimete ja sihtrakenduste osas:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pakub lihtsustatud SDK-d AI-agentide ehitamiseks kasutades `FoundryChatClient`. See võimaldab arendajatel luua agente, kes kasutavad Azure OpenAI mudeleid koos sisseehitatud tööriistakõnede, vestluse halduse ja äritaseme turvalisusega Azure identiteedi kaudu.

**Kasutusjuhtumid**: Tootmisvalmis AI-agentide ehitamine tööriistade kasutamise, mitmeastmeliste töövoogude ja äriintegratsiooni stsenaariumitega.

Siin on mõned Microsoft Agent Frameworku olulised põhikontseptsioonid:

- **Agendid**. Agent luuakse `FoundryChatClient` kaudu ja see konfigureeritakse nime, juhiste ning tööriistadega. Agent saab:
  - **Töödelda kasutajasõnumeid** ja genereerida vastuseid kasutades Azure OpenAI mudeleid.
  - **Kõneleda tööriistu** automaatselt vestluse konteksti põhjal.
  - **Hoidma vestluse olekut** mitme interaktsiooni jooksul.

  Siin on koodilõik, mis näitab, kuidas luua agent:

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

- **Tööriistad**. Raamistik toetab tööriistade defineerimist Python funktsioonidena, mida agent saab automaatselt kutsuda. Tööriistad registreeritakse agendi loomise ajal:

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

- **Mitme-agendi koordineerimine**. Saad luua mitmeid agente erinevate spetsialiseerumistega ning koordineerida nende tööd:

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

- **Azure identiteedi integratsioon**. Raamistik kasutab `AzureCliCredential` (või `DefaultAzureCredential`) turvaliseks, võtmeid mittevajavaks autentimiseks, mis kõrvaldab API võtmete haldamise vajaduse.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (varem Azure AI Agent Service) on hallatav platvorm agentide loomiseks, juurutamiseks ja skaleerimiseks. See toetab prompt-agentide, häälepõhiste prompt-agentide ja hostitud agentide kasutamist, kasutades Microsoft Foundry mudelit ja tööriistu.

Foundry pakub identiteeti, skaleeritavust ja jälgitavust. Sinu valitud agenditüüp määrab, kas Foundry haldab orkestreerimist või jooksutad oma agendi koodi.

See kursus kasutab Microsoft Agent Framework'i koos Foundry Agent Service V2-ga. Juuruta oma raamistikukood hostitud agendina, kui soovid Foundry juhitud hostimist.

Eelvaade sõltub võimekusest. Microsoft Copilot kandur (eelvaade) on valikuline runtime, mitte kogu teenuse staatus.

SDK koodinäited ja lõimede/ jooksude kontseptsioonid allpool illustreerivad vanemat Agent Service API-d, mitte kursuse V2 Responses API virna. Kasuta selle mudeli jaoks lingitud [praegust prompt-agent dokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents). Vanem näide loob agendi kasutajamääratlusega tööriistaga:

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

### Põhikontseptsioonid

Microsoft Foundry Agent Service’il on järgmised põhimõisted:

- **Agent**. Microsoft Foundry Agent Service integreerub Microsoft Foundryga. Microsoft Foundry raames toimib AI agent kui "tark" mikroteenus, mida saab kasutada küsimustele vastamiseks (RAG), toimingute sooritamiseks või töövoogude täielikuks automatiseerimiseks. See saavutatakse generatiivsete AI mudelite väe ning tööriistade kombinatsiooniga, mis võimaldavad ligipääsu ja suhtlust reaalse maailma andmeallikatega. Siin on agenti näide:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Selles näites luuakse agent mudeliga `gpt-5-mini`, nimega `my-agent` ja juhistega `You are helpful agent`. Agent varustatakse tööriistade ja ressurssidega koodi interpreteerimise ülesannete täitmiseks.

- **Lõim ja sõnumid**. Lõim on veel üks oluline mõiste. See esindab vestlust või interaktsiooni agendi ja kasutaja vahel. Lõimesid saab kasutada vestluse edenemise jälgimiseks, kontekstiinfo salvestamiseks ja interaktsiooni oleku haldamiseks. Siin on lõime näide:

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

    Eelnevas koodis luuakse lõim. Seejärel saadetakse lõimele sõnum. Kutsudes `create_and_process_run`, palutakse agendil lõime peal tööd teha. Lõpuks sõnumid päringus leitakse ja logitakse, et näha agendi vastust. Sõnumid näitavad kasutaja ja agendi vestluse edenemist. Samuti on oluline mõista, et sõnumid võivad olla erinevat tüüpi nagu tekst, pilt või fail, see tähendab, et agendi töö võib olla näiteks pildi või tekstivastuse genereerimine. Arendajana saad seda infot kasutada vastuse töötlemiseks või esitamiseks kasutajale.

- **Integreerub Microsoft Agent Frameworkuga**. Microsoft Foundry Agent Service töötab sujuvalt Microsoft Agent Frameworkuga, mis tähendab, et saad luua agente kasutades `FoundryChatClient` ja juurutada neid Agent Service’i kaudu tootmistingimustes.

**Kasutusjuhtumid**: Microsoft Foundry Agent Service on mõeldud äriarendustele, mis vajavad turvalist, skaleeritavat ja paindlikku AI agentide juurutust.

## Mis vahe on nende lähenemiste vahel?
 
Kuigi tundub, et kattub, on neil mõningaid olulisi erinevusi disaini, võimete ja sihtrakenduste osas:
 
- **Microsoft Agent Framework (MAF)**: On tootmisvalmis SDK AI-agentide ehitamiseks. Pakub lihtsat API-d agentide loomiseks tööriistakõnede, vestluse halduse ja Azure identiteedi integratsiooniga.
- **Microsoft Foundry Agent Service**: On platvorm ja juurutusteenus Microsoft Foundrys agentidele. Pakub sisseehitatud ühenduvust teenustega nagu Azure OpenAI, Azure AI Search, Bing Search ja koodi täitmine.
 
Kas ikkagi pole kindel, kumba valida?

### Kasutusjuhud
 
Vaatame, kas saame aidata mõne levinud juhtumi kaudu:
 
> K: Ma arendan tootmisvalmis AI agent-rakendusi ja tahan kiiresti alustada
>

>V: Microsoft Agent Framework on hea valik. See pakub lihtsat, Pythonilikku API-d `FoundryChatClient` kaudu, millega saad defineerida agendid tööriistade ja juhistega vaid mõne koodireaga.

>K: Vajan äritaseme juurutust Azure integratsioonidega nagu Search ja koodi täitmine
>
> V: Microsoft Foundry Agent Service on kõige sobivam. See on platvormiteenus, mis pakub sisseehitatud võimeid mitmete mudelite, Azure AI Searchi, Bing Searchi ja Azure Functionite jaoks. See teeb lihtsaks agentide loomise Foundry portaalis ja nende juurutamise suurel skaalal.
 
> K: Olen ikka veel segaduses, anna mulle üks variant
>
> V: Alusta Microsoft Agent Framework’ist agentide ehitamiseks ja kasuta seejärel Microsoft Foundry Agent Service’i nende juurutamiseks ja skaleerimiseks tootmises. See lähenemine võimaldab sul kiiresti iteratsioonida agentide loogikat, samal ajal kui on olemas selge tee äritaseme juurutuseks.
 
Võtame olulisemad erinevused kokku tabelis:

| Raamistik | Fookus | Põhimõisted | Kasutusjuhtumid |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Sujuv agentide SDK tööriistakõnedega | Agendid, tööriistad, Azure identiteet | AI agentide loomine, tööriistade kasutamine, mitmeastmelised töövood |
| Microsoft Foundry Agent Service | Paindlikud mudelid, ettevõtte turvalisus, koodi genereerimine, tööriistakõned | Modulaarsus, koostöö, protsesside orkestreerimine | Turvaline, skaleeritav ja paindlik AI agentide juurutamine |

## Microsofti agentide tüübid ülevaatlikult

Microsoft liigitab agente platvormi järgi, seega sama sõna võib kirjeldada erinevaid valikuid. Alusta ühest küsimusest: **kes omab orkestreerimist ja käitusaega – Microsoft või sina?** Orkestreerimine tähendab otsustamist, mis järgmiseks juhtub: kutsutakse mudelit, kasutatakse tööriista või delegeeritakse töö. Käitusaeg on keskkond, mis neid samme täidab.

Hoia see küsimus eraldi käitumusel põhinevatest agentide tüüpidest Õppetunnis 01. Eesmärgil põhinev reisikonsultant võib kasutada mitut erinevat Microsofti platvormi. Siin valid, kuidas seda ehitada ja käitada, mitte ei muuda selle eesmärki. Esiteks otsusta, kui palju agendi täitmisest sul peab olema kontroll, seejärel võrdle platvormivalikuid.

### Microsoft 365 Copilot

Kui su kasutajad töötavad Microsoft 365 Copilotiga, vali kas Copiloti enda mootori laiendamine või agent, millel on oma mootor. Mõlemad lähenemised võimaldavad agenti panna sinna, kus inimesed töötavad; oluline erinevus on, kes kontrollib selle mudeleid ja orkestreerimist.

| Tüüp | Mis see on | Kes seda käitab | Ehitada sellega |
| --- | --- | --- | --- |
| Deklaratiivne agent | Lisab oma juhised, teadmised ja tegevused Copiloti orkestreerijale ja mudelitele. Päritakse Microsoft 365 turvalisuse, vastavuse ja Vastutustundliku AI nõuded. | Microsoft haldab mootorit Microsoft 365 sees. Ei mingit lisagentide majutamist. | Agent Builder või Copilot Studio; Work IQ Dev Tools on praegu soovitatud toetatud professionaalse koodi stsenaariumide puhul. |
| Kohandatud mootoriga agent | Võimaldab valida mudeleid, orkestreerimist, teadmisi ja oskusi keerukate, autonoomsete või agentidevaheliste stsenaariumide jaoks. | Sinna valitud mootor töötab väljaspool Copiloti sisemist orkestreerimist. Kohandatud lahendused vajavad majutamist Microsoft 365-st väljaspool; Copilot Studio pakub hallatud võimalust. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ära vali ainult selle põhjal, kus rakenduses agent ilmub. Teamsi või Outlooki kogemus ei tähenda automaatselt deklaratiivset agenti. Kui vajad oma mudeleid ja orkestreerimist selle kogemuse taga, mõtle parem kohandatud mootoriga agendi peale. Kohandatud mootoriga oled ka vastutav, et sinu lahendus vastab turvalisuse, vastavuse ja Vastutustundliku AI nõuetele.

### Microsoft Foundry Agent Service

Azure's pakub Foundry Agent Service sarnast valikut konfiguratsiooni ja koodi vahel. Vali prompt-agent, kui juhised, mudel ja tööriistad kirjeldavad, mida vajad. Vali majutatud agent, kui sinu rakendus peab pakkuma raamistikku ja orkestreerimist.

| Tüüp | Mis see on | Kes seda käitab | Vali see, kui |
| --- | --- | --- | --- |
| Prompt-agent | Versioonitud konfiguratsioon mudelist, juhistest ja tööriistadest, mida kutsutakse Responses API kaudu. | Foundry haldab orkestreerimist ja käitusaega. | Tahad kiireimat teed ilma orkestreerimiskoodi juurutamata. |
| Häälepõhine prompt-agent | Reaalaegne häälagent Voice Live ühendusega. | Foundry haldab hääle orkestreerimist. | Vajad kõneinteraktsioone ilma hääle orkestreerimise majutamiseta. |
| Majutatud agent | Sinu kood ja raamistik, näiteks Microsoft Agent Framework või LangGraph, konteineris töötav. | Sa oled vastutav agendi loogika eest; Foundry pakub lõpp-punkti, identiteedi, skaleerimise ja jälgitavuse. | Vajad oma raamistikku, seisundit, vahetasandi või mitmeagentide orkestreerimist. See on kursuse Agent Frameworki koodi juurutamise rada. |

Foundry kutsmine ei nõua salvestatud agenti. Kutsu otse Responses API-d, kui sinu rakendus pakub mudelit, juhiseid ja tööriistu igal päringul. Hoia see valik eraldi salvestatud prompt-agendist: agendi definitsioon elab sinu rakenduses, mitte versioonitud Foundry agendi ressursis.

> [!NOTE]
> Foundry deklaratiivsed töövood (eelvaade) lõpetati 1. detsembril 2026. Kasuta hoopis koodipõhist orkestreerimist Microsoft Agent Frameworkiga. See lõpetamine ei mõjuta koodipõhist orkestreerimist majutatud agentides. Vaata [töövoo migratsiooni juhiseid](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — käitusaeg, mitte uus agendi tüüp

Harness on mootor mudeli ümber, mis käitab agendi tsüklit. **Microsoft Copilot harness (eelvaade)** otsustab järgneva sammu käituse ajal, kutsub tööriistu, rakendab oskusi, töötab failidega liivakastis ja delegeerib ülesandeid alamagentidele. Microsoft haldab seda tsüklit ja liivakasti; sina pakud teadmisi, oskusi ja tööriistu.

**Foundry's (avalik eelvaade)**, mis teatati 28. oktoobril 2026, on harness valikuline käitusaeg prompt-agentidele. Sinu ressurss jääb prompt-agentiks ja kutsutakse endiselt kaudu Responses API-d. Selle käituse valimine ei muuda sinu agenti majutatud agendiks.

Lisaks on sisseehitatud failisüsteemi, shelli, veebipisu ja alamagendi tööriistad, koos toetatud MCP tööriistade ja taaskasutatavate oskustega, pakitud kaustadena koos `SKILL.md`. Iga vestlus saab eraldi liivakastitud tööruumi. Seosta see mõte [konteksti inseneritööga Õppetunnis 12](../12-context-engineering/README.md): oskused annavad agendile taaskasutatavad protseduurid ja toetava konteksti tööks.

**Copilot Studios (eelvaade)** on harness alternatiiv tavapärasele harnessile. Kirjelda agenti loomulikus keeles selle asemel, et autorida selgeid vestlusteemasid. Oskused asendavad prompt-tööriistu, konksud teemad, ja koodi tõlgendaja on sisse ehitatud. Mälu (eelvaade) lisab konteksti varasematest suhtlustest; vaata [Õppetund 13](../13-agent-memory/README.md), et saada ülevaade mälu põhimõtetest. Nende agentide loomine, testimine, hindamine ja kasutamine võib tarbida Copilot krediite kasutusbaasilise arvelduse kaudu.

Kontrolli eelvaate piire enne valimist. Foundry's vali harness ainult agendi loomisel; olemasolevat agenti muuta ei saa ning toon oma mudel ei ole toetatud. Copilot Studios valid samuti loomisel, kuid praegune dokumentatsioon toetab harness-mootoriga agendi loomist tavalise harness-agentide hulgast; tagasi üleminek ei ole toetatud. Ära eelda, et mõlemal platvormil on identsed migratsioonivõimalused. Microsoft ei soovita Foundry harness eelvaadet tootmistöökoormustele.

### Kumba valida?

> K: Minu agent elab Teamsis või Outlookis ja ma tahan, et Microsoft soovitaks kõike.
>
> V: Vali deklaratiivne agent Microsoft 365 Copiloti mootori kasutamisega.

> K: Ma tahan Azure's kiiresti juhitud agenti.
>
> V: Alusta Foundry prompt-agentiga.

> K: Minu prompt-agent vajab mitmeastmelist faili, tööriista ja oskuste tööd ning eelvaade sobib.
>
> V: Mõtle prompt-agentile Microsoft Copilot harnessiga (eelvaade).

> K: Mul on vaja oma raamistikku, seisundit, vahetasandit või mitmeagentide orkestreerimist.
>
> V: Vali Foundry majutatud agent.

> K: Mul on vaja oma mudeleid ja orkestreerimist, aga kasutajad kohtuvad agentiga Microsoft 365 Copilotis.
>
> V: Vali kohandatud mootoriga agent.

Rusikareegel: **Tahad, et Microsoft juhiks aju? Deklaratiivne või prompt-agent. Vajad aju enda käsutusse? Kohandatud mootor või majutatud agent.** Siin tähendab "aju" orkestreerimist, mitte ainult mudeli valikut.

### Teadmiste kontroll

**1. Kas Microsoft Copilot harness on uus agendi tüüp?**

<details>
<summary>Vastus</summary>

Ei. See on käitusaegne valik; Foundry prompt-agent jääb prompt-agentiks.
</details>

**2. Milline Foundry agendi tüüp juurutab Microsoft Agent Frameworki koodi?**

<details>
<summary>Vastus</summary>

Majutatud agent.
</details>

**3. Milline Microsoft 365 agentide tüüp kasutab Copiloti enda orkestreerijat?**

<details>
<summary>Vastus</summary>

Deklaratiivne agent.
</details>

## Kas saan integreerida oma olemasolevaid Azure ökosüsteemi tööriistu otse, või on vaja iseseisvaid lahendusi?

Vastus on jah, saad integreerida oma olemasolevaid Azure ökosüsteemi tööriistu otse, eriti Microsoft Foundry Agent Service'iga, kuna see on ehitatud sujuvaks tööks teiste Azure teenustega. Näiteks võid integreerida Bingi, Azure AI Searchi ja Azure Functions'i. Samuti on sügav integreeritus Microsoft Foundryga.

Microsoft Agent Framework integreerub samuti Azure teenustega läbi `FoundryChatClient` ja Azure identiteedi, võimaldades sul kutsuda Azure teenuseid otse oma agendi tööriistadest.

## Näidiskoodid

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Veel küsimusi AI Agent Frameworkide kohta?

Liitu [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppuritega, osaleda kontoritundides ja saada vastuseid AI Agentide küsimustele.

## Viited

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Võrdle Microsoft 365 Copiloti deklaratiivseid ja kohandatud mootoriga agente</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agentid Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Kasuta Microsoft Copilot harnessi prompt-agentidega (eelvaade)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness Foundrys teadaanne (28. oktoober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness Copilot Studios (eelvaade)</a>

## Eelmine õppetund

[Sissejuhatus AI agentidesse ja agentide kasutusstsenaariumidesse](../01-intro-to-ai-agents/README.md)

## Järgmine õppetund

[Agentliku disaini mustrite mõistmine](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->