[![Tiriame DI agentų sistemas](../../../translated_images/lt/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Spustelėkite aukščiau esančią nuotrauką, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Tirti DI agentų sistemas

DI agentų sistemos yra programinės įrangos platformos, sukurtos palengvinti DI agentų kūrimą, diegimą ir valdymą. Šios sistemos suteikia kūrėjams iš anksto paruoštas dalis, abstrakcijas ir įrankius, kurie palengvina sudėtingų DI sistemų kūrimą.

Šios sistemos padeda kūrėjams susikoncentruoti į unikalius jų programų aspektus, pateikdamos standartizuotus sprendimus bendriems iššūkiams DI agentų kūrime. Jos pagerina DI sistemų mastelį, prieinamumą ir efektyvumą.

## Įvadas

Šioje pamokoje aptarsime:

- Kas yra DI Agentų sistemos ir ką jos leidžia kūrėjams pasiekti?
- Kaip komandos gali naudoti šias sistemas greitai prototipuoti, tobulinti ir pagerinti agentų galimybes?
- Kuo skiriasi Microsoft sukurti įrankiai ir sistemos (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ir <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Ar galiu tiesiogiai integruoti savo esamus Azure ekosistemos įrankius, ar reikia nepriklausomų sprendimų?
- Kas yra Microsoft Foundry Agent Service ir kaip tai man padeda?
- Kokie Microsoft agentų tipai atitinka jūsų poreikius, ir kaip Microsoft Copilot harness (peržiūra) keičia vykdymo laiką?

## Mokymosi tikslai

Šios pamokos tikslas yra padėti jums suprasti:

- DI Agentų sistemų vaidmenį DI kūrime.
- Kaip naudoti DI Agentų sistemas įžvalgiems agentams kurti.
- Pagrindines galimybes, kurias suteikia DI Agentų sistemos.
- Skirtumus tarp Microsoft Agent Framework ir Microsoft Foundry Agent Service.
- Kaip pasirinkti Microsoft agentų tipus pagal valdymo ir vykdymo atsakomybę bei atskirti agento tipą nuo Microsoft Copilot harness (peržiūra).

## Kas yra DI Agentų sistemos ir ką jos leidžia kūrėjams daryti?

Tradicinės DI sistemos gali padėti integruoti DI į jūsų programas ir patobulinti jas šiais būdais:

- **Personalizacija**: DI gali analizuoti vartotojo elgseną ir pageidavimus, kad suteiktų suasmenintas rekomendacijas, turinį ir patirtis.
Pavyzdys: Tokios srautinio perdavimo paslaugos kaip Netflix naudoja DI, kad pasiūlytų filmus ir laidas pagal peržiūros istoriją, didindamos vartotojo įsitraukimą ir pasitenkinimą.
- **Automatizavimas ir efektyvumas**: DI gali automatizuoti pasikartojančias užduotis, supaprastinti darbo procesus ir pagerinti veiklos efektyvumą.
Pavyzdys: Klientų aptarnavimo programos naudoja DI varomus pokalbių robotus, kurie atsako į dažniausiai užduodamus klausimus, mažindami atsakymo laiką ir atlaisvindami žmogiškuosius agentus sudėtingesniems klausimams.
- **Pagerinta vartotojo patirtis**: DI gali pagerinti bendrą vartotojo patirtį, suteikdamas išmanias funkcijas, tokias kaip balso atpažinimas, natūralios kalbos apdorojimas ir teksto spėjimas.
Pavyzdys: Virtualūs asistentai kaip Siri ir Google Assistant naudoja DI, kad suprastų ir atsakytų į balso komandas, palengvindami vartotojų sąveiką su įrenginiais.

### Viskas skamba puikiai, tad kodėl mums reikalinga DI Agentų sistema?

DI Agentų sistemos yra daugiau nei paprastos DI sistemos. Jos skirtos kūrybai išmaniems agentams, kurie gali bendrauti su vartotojais, kitais agentais ir aplinka, siekdami konkrečių tikslų. Šie agentai gali rodyti autonominį elgesį, priimti sprendimus ir prisitaikyti prie besikeičiančių sąlygų. Pažiūrėkime keletą pagrindinių galimybių, kurias suteikia DI Agentų sistemos:

- **Agentų bendradarbiavimas ir koordinavimas**: Leidžia kurti kelis DI agentus, kurie gali dirbti kartu, komunikuoti ir koordinuotis sprendžiant sudėtingas užduotis.
- **Užduočių automatizavimas ir valdymas**: Pateikia mechanizmus daugiasluoksnių darbo eigų automatizavimui, užduočių delegavimui ir dinamiškam užduočių valdymui tarp agentų.
- **Konteksto supratimas ir prisitaikymas**: Suteikia agentams gebėjimą suprasti kontekstą, prisitaikyti prie besikeičiančios aplinkos ir priimti sprendimus remiantis realaus laiko informacija.

Apibendrinant, agentai leidžia jums nuveikti daugiau, perkelti automatizavimą į aukštesnį lygį ir kurti išmanesnes sistemas, kurios gali prisitaikyti ir mokytis iš savo aplinkos.

## Kaip greitai prototipuoti, tobulinti ir gerinti agentų galimybes?

Ši sritis sparčiai vystosi, tačiau daugelyje DI Agentų sistemų yra bendrų savybių, kurios padeda greitai prototipuoti ir tobulinti, pavyzdžiui, modulinės dalys, bendradarbiavimo įrankiai ir mokymasis realiu laiku. Pažiūrėkime į jas:

- **Naudokite modulinės dalis**: DI SDK siūlo iš anksto paruoštas dalis, tokias kaip DI ir Atminties jungtys, funkcijų kvietimai naudojant natūralią kalbą arba kodo papildinius, šablonų pagalbiniai fragmentai ir daugiau.
- **Naudokite bendradarbiavimo įrankius**: Suplanuokite agentus su konkrečiomis rolėmis ir užduotimis, leisdami jiems testuoti ir tobulinti bendradarbiavimo darbo eigas.
- **Mokykitės realiu laiku**: Įgyvendinkite atsiliepimų ciklus, kuriuose agentai mokosi iš sąveikų ir dinamiškai keičia savo elgesį.

### Naudokite modulinės dalis

SDK, kaip Microsoft Agent Framework, pateikia iš anksto paruoštas dalis, pavyzdžiui, DI jungtis, įrankių apibrėžimus ir agentų valdymą.

**Kaip komandos gali tai naudoti**: Komandos gali greitai surinkti šias dalis ir sukurti funkcionalų prototipą, nereikalaudamos kurti nuo nulio, kas leidžia greitai eksperimentuoti ir iteruoti.

**Kaip tai veikia praktiškai**: Galite naudoti iš anksto paruoštą analizatorių, kuris išgauna informaciją iš vartotojo įvesties, atminties modulį duomenims saugoti ir gauti, bei pagalbinį fragmentų generatorių sąveikai su vartotojais, visa tai be būtinybės kurti šias dalis nuo nulio.

**Kodo pavyzdys**. Pažiūrėkime pavyzdį, kaip panaudoti Microsoft Agent Framework su `FoundryChatClient`, kad modelis atsakytų į vartotojo įvestį iškviesdamas įrankius:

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

Iš šio pavyzdžio matote, kaip galite panaudoti iš anksto paruoštą analizatorių, išgaunant pagrindinę informaciją iš vartotojo įvesties, pavyzdžiui, skrydžio užsakymo kilmę, paskirties vietą ir datą. Šis modulinis požiūris leidžia jums susitelkti į aukšto lygio logiką.

### Naudokite bendradarbiavimo įrankius

Tokios sistemos kaip Microsoft Agent Framework palengvina kelių agentų kūrimą, kurie gali dirbti kartu.

**Kaip komandos gali tai naudoti**: Komandos gali suprojektuoti agentus su specifinėmis rolėmis ir užduotimis, leidžiančiomis testuoti ir tobulinti bendradarbiavimo darbo eigas bei gerinti bendrą sistemos efektyvumą.

**Kaip tai veikia praktiškai**: Galite sukurti agentų komandą, kur kiekvienas agentas turi specialią funkciją, pavyzdžiui, duomenų rinkimą, analizę ar sprendimų priėmimą. Šie agentai gali bendrauti ir keistis informacija, siekdami bendro tikslo, pavyzdžiui, atsakyti į vartotojo užklausą ar įvykdyti užduotį.

**Kodo pavyzdys (Microsoft Agent Framework)**:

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

Ankstesniame kode matote, kaip galima sukurti užduotį, kurioje keli agentai dirba kartu analizuodami duomenis. Kiekvienas agentas atlieka specifinę funkciją, o užduotis vykdoma koordinuojant agentų darbą, siekiant pageidaujamo rezultato. Sukurdami specializuotus agentus, galite pagerinti užduoties efektyvumą ir našumą.

### Mokymasis realiu laiku

Pažangios sistemos suteikia galimybes realiu laiku suprasti kontekstą ir prisitaikyti.

**Kaip komandos gali tai naudoti**: Komandos gali įgyvendinti atsiliepimų ciklus, kuriuose agentai mokosi iš sąveikų ir dinamiškai koreguoja savo elgesį, leidžiant nuolat tobulėti ir gerinti galimybes.

**Kaip tai veikia praktiškai**: Agentai gali analizuoti vartotojo atsiliepimus, aplinkos duomenis ir užduočių rezultatus, atnaujinti savo žinių bazę, koreguoti sprendimų algoritmus ir laikui bėgant gerinti veikimą. Šis iteracinis mokymosi procesas leidžia agentams prisitaikyti prie besikeičiančių sąlygų ir vartotojų pageidavimų, didinant sistemos efektyvumą.

## Kuo skiriasi Microsoft Agent Framework ir Microsoft Foundry Agent Service?

Yra daug būdų palyginti šiuos požiūrius, bet pažvelkime į keletą pagrindinių skirtumų, susijusių su jų dizainu, galimybėmis ir tikslinėmis naudojimo sritimis:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework suteikia patogią SDK, leidžiančią kurti DI agentus naudojant `FoundryChatClient`. Ji leidžia kūrėjams kurti agentus, kurie naudoja Azure OpenAI modelius su integruotu įrankių kvietimu, pokalbių valdymu ir verslo lygio saugumu per Azure tapatybę.

**Naudojimo atvejai**: Gamyboje paruoštų DI agentų kūrimas, naudojant įrankius, daugiasluoksnes darbo eigas ir įmonių integracijos scenarijus.

Čia yra keletas svarbių Microsoft Agent Framework pagrindinių sąvokų:

- **Agentai**. Agentas kuriamas per `FoundryChatClient` ir konfigūruojamas su vardu, instrukcijomis bei įrankiais. Agentas gali:
  - **Tvarkyti vartotojo žinutes** ir generuoti atsakymus naudojant Azure OpenAI modelius.
  - **Automatiškai kviesti įrankius** pagal pokalbio kontekstą.
  - **Palaikyti pokalbio būseną** per kelias sąveikas.

  Štai kodo fragmentas, kaip sukurti agentą:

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

- **Įrankiai**. Sistema palaiko įrankių apibrėžimą kaip Python funkcijas, kurias agentas gali automatiškai iškviesti. Įrankiai registruojami kuriant agentą:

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

- **Daugiagentinis koordinavimas**. Galite sukurti kelis agentus su skirtingomis specializacijomis ir koordinuoti jų darbą:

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

- **Azure tapatybės integracija**. Sistema naudoja `AzureCliCredential` (arba `DefaultAzureCredential`) saugiam, be raktų vykdymui, pašalindama būtinybę tiesiogiai valdyti API raktus.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (anksčiau Azure AI Agent Service) yra valdomos platformos sprendimas agentų kūrimui, diegimui ir mastelio didinimui. Ji palaiko šabloninius agentus, balso valdomus šabloninius agentus ir hostintus agentus, naudodama Microsoft Foundry palaikomus modelius ir įrankius.

Foundry suteikia tapatybę, mastelio didinimą ir stebėjimą. Pasirinktas agentų tipas nulemia, ar Foundry valdo orkestraciją, ar vykdo jūsų agentų kodą.

Ši kursų medžiaga naudoja Microsoft Agent Framework su Foundry Agent Service V2. Diegkite savo sistemos kodą kaip hostintą agentą, jei norite Foundry valdomo prieglobsčio.

Peržiūros statusas priklauso nuo galimybių. Microsoft Copilot harness (peržiūra) yra pasirinktinė vykdymo aplinka, ne visos paslaugos statusas.

SDK fragmentai ir gijų/vykdymo sampratos žemiau iliustruoja senesnį Agent Service API, o ne kurso V2 Atsakymų API rinkinį. Naudokite susietą [dabartinę prompt-agent dokumentaciją](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) šiam modeliui. Ankstesnis pavyzdys sukuria agentą su vartotojo apibrėžtu įrankiu:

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

### Pagrindinės sąvokos

Microsoft Foundry Agent Service turi šias pagrindines sąvokas:

- **Agentas**. Microsoft Foundry Agent Service integruojasi su Microsoft Foundry. Microsoft Foundry DI agentas veikia kaip „išmanusis“ mikroservisas, kuris gali atsakyti į klausimus (RAG), atlikti veiksmus arba visiškai automatizuoti darbo eigas. Tai pasiekiama derinant generatyvių DI modelių galią su įrankiais, leidžiančiais prieiti ir sąveikauti su realaus pasaulio duomenų šaltiniais. Štai pavyzdys agento:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Šiame pavyzdyje agentas sukurtas su modeliu `gpt-5-mini`, vardu `my-agent` ir instrukcijomis `You are helpful agent`. Agentas aprūpintas įrankiais ir resursais, leidžiančiais atlikti kodo interpretavimo užduotis.

- **Gija ir žinutės**. Gija yra dar viena svarbi sąvoka. Ji reprezentuoja pokalbį ar sąveiką tarp agento ir vartotojo. Gijos gali būti naudojamos stebėti pokalbio eigą, saugoti konteksto informaciją ir tvarkyti sąveikos būseną. Štai gijos pavyzdys:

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

    Ankstesniame kode sukurta gija. Po to žinutė išsiunčiama į giją. Iškvietus `create_and_process_run`, agentas yra paprašomas vykdyti darbą gijoje. Galiausiai žinutės yra atsiimamos ir užrašomos, matant agento atsakymą. Žinutės rodo pokalbio tarp vartotojo ir agento progresą. Taip pat svarbu suprasti, kad žinutės gali būti įvairių tipų, pavyzdžiui, tekstas, vaizdas ar failas, tai reiškia, kad agento darbas galėjo išvesti, pavyzdžiui, vaizdą ar teksto atsakymą. Kaip kūrėjas galite naudoti šią informaciją atsako tolesniam apdorojimui arba pateikimui vartotojui.

- **Integruojasi su Microsoft Agent Framework**. Microsoft Foundry Agent Service sklandžiai veikia kartu su Microsoft Agent Framework, tai reiškia, kad galite kurti agentus naudodami `FoundryChatClient` ir diegti juos per Agent Service gamybos scenarijams.

**Naudojimo atvejai**: Microsoft Foundry Agent Service sukurta įmonių programoms, kurioms reikalingas saugus, mastelis ir lankstus DI agentų diegimas.

## Kuo skiriasi šie požiūriai?
 
Panašu, kad yra tam tikrų sutapimų, bet yra keletas pagrindinių skirtumų pagal dizainą, galimybes ir tikslines naudojimo sritis:
 
- **Microsoft Agent Framework (MAF)**: Tai gamybos lygiui skirtas SDK DI agentams kurti. Jis suteikia paprastą API agentams su įrankių kvietimu, pokalbių valdymu ir Azure tapatybės integracija.
- **Microsoft Foundry Agent Service**: Tai platformos ir diegimo paslauga Microsoft Foundry agentams. Ji siūlo integruotą prieigą prie paslaugų kaip Azure OpenAI, Azure AI Search, Bing Search ir kodo vykdymas.
 
Dar nesate tikri, ką pasirinkti?

### Naudojimo atvejai
 
Pažiūrėkime, ar galime jums padėti, peržvelgdami dažniausius naudojimo atvejus:
 
> K: Aš kuriu gamybos DI agentų programas ir noriu greitai pradėti
>

>A: Microsoft Agent Framework yra puikus pasirinkimas. Ji suteikia paprastą, Python stiliaus API per `FoundryChatClient`, leidžiančią apibrėžti agentus su įrankiais ir instrukcijomis vos keliais kodo eilutėmis.

>K: Man reikia įmonių lygio diegimo su Azure integracija kaip Search ir kodo vykdymas
>
> A: Microsoft Foundry Agent Service yra geriausias pasirinkimas. Tai platformos paslauga, suteikianti integracijas su keliomis modelių sistemomis, Azure AI Search, Bing Search ir Azure Functions. Ji palengvina agentų kūrimą Foundry portale ir jų diegimą mastu.
 
> K: Aš vis dar sutrikęs, duokite man vieną variantą
>
> A: Pradėkite nuo Microsoft Agent Framework kurdami agentus, o tada naudokite Microsoft Foundry Agent Service nes diegimui ir mastelimui gamyboje. Šis požiūris leidžia greitai iteruoti agentų logiką, turint aiškų kelią į įmonių diegimą.
 
Apibendrinkime pagrindinius skirtumus lentelėje:

| Sistema | Fokusas | Pagrindinės sąvokos | Naudojimo atvejai |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Supaprastinta agentų SDK su įrankių kvietimu | Agentai, Įrankiai, Azure tapatybė | Dirbtinio intelekto agentų kūrimas, įrankių naudojimas, kelių žingsnių darbų srautai |
| Microsoft Foundry Agent Service | Lankstūs modeliai, įmonių saugumas, Kodo generavimas, Įrankių kvietimas | Moduliarumas, Bendradarbiavimas, Procesų orkestracija | Saugus, mastomas ir lanksčiai diegiamas DI agentų sprendimas |

## Microsoft agentų tipai apžvalgoje

Microsoft klasifikuoja agentus pagal platformą, tad tas pats žodis gali apibūdinti skirtingus pasirinkimus. Pradėkite nuo klausimo: **kas valdo orkestraciją ir vykdymo aplinką – Microsoft ar jūs?** Orkestracija reiškia sprendimą, kas bus toliau: iškviesti modelį, naudoti įrankį arba paskirti darbą. Vykdymo aplinka yra aplinka, kurioje atliekami šie veiksmai.

Laikykite šį klausimą atskirai nuo elgsenos pagrindu klasifikuojamų agentų tipų 1 pateiktyje. Tikslų pagrindu veikiantis kelionių asistentas gali naudoti kelias skirtingas Microsoft platformas. Čia jūs renkate, kaip jį kurti ir vykdyti, o ne pakeisti jo tikslą. Pirmiausia apsispręskite, kiek agento vykdymo proceso norite valdyti, tada palyginkite platformų parinktis.

### Microsoft 365 Copilot

Jei jūsų vartotojai dirba Microsoft 365 Copilot aplinkoje, galite rinktis tarp Copilot variklio išplėtimo ir agento prijungimo su nuosavu varikliu. Abi priemonės leidžia agentą įdiegti ten, kur žmonės dirba; svarbiausias skirtumas – kas valdo jo modelius ir orkestraciją.

| Tipas | Kas tai yra | Kas vykdo | Kuriama su |
| --- | --- | --- | --- |
| Deklaratyvus agentas | Prideda jūsų nurodymus, žinias ir veiksmus prie Copilot orkestratoriaus ir modelių. Paveldi Microsoft 365 saugumą, atitiktį ir Atsakingo DI reikalavimus. | Microsoft vykdo variklį Microsoft 365. Nereikia papildomo agento talpinimo. | Agent Builder arba Copilot Studio; Work IQ Dev Tools šiuo metu rekomenduojama profesionaliam kodavimui. |
| Agento su nestandartiniu varikliu agentas | Leidžia pasirinkti modelius, orkestraciją, žinias ir įgūdžius sudėtingoms, autonominėms ar agentų tarpusavio scenarijoms. | Jūsų pasirinktas variklis veikia už Copilot įterptos orkestracijos ribų. Nestandartiniai sprendimai reikalauja talpinimo už Microsoft 365; Copilot Studio suteikia valdomą galimybę. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Neapsispręskite tik pagal programėlę, kurioje agentas pasirodo. Teams ar Outlook aplinka nebūtinai reiškia deklaratyvų agentą. Jei reikia savo modelių ir orkestracijos už šios patirties, apsvarstykite agentą su nestandartiniu varikliu. Toks variklis reiškia ir atsakomybę už saugumo, atitikties bei Atsakingo DI reikalavimų įgyvendinimą.

### Microsoft Foundry Agent Service

Azure aplinkoje, Foundry Agent Service siūlo panašią galimybę rinktis tarp konfigūracijos ir kodo. Rinkitės komandų agentą, kai instrukcijos, modelis ir įrankiai apibūdina jūsų poreikius. Pasirinkite talpinamą agentą, kai jūsų programai reikia užtikrinti sistemą ir orkestraciją.

| Tipas | Kas tai yra | Kas vykdo | Rinkitės, kai |
| --- | --- | --- | --- |
| Komandų agentas | Versijų valdomas modelio, instrukcijų ir įrankių konfigūravimas, kviečiamas per Responses API. | Foundry vykdo orkestraciją ir vykdymą. | Norite greičiausio kelio be orkestracijos kodo diegimo. |
| Balso pagrindu veikiantis komandų agentas | Realaus laiko balso agentas, prisijungęs per Voice Live. | Foundry valdo balso orkestraciją. | Reikia balso sąveikų be balso orkestracijos talpinimo. |
| Talpinamas agentas | Jūsų kodas ir sistema, pvz., Microsoft Agent Framework arba LangGraph, veikiantys konteineryje. | Jūs valdote agento logiką; Foundry teikia galinį tašką, tapatybę, mastelį ir stebėjimą. | Reikia savo sistemos, būsenos, tarpinės programinės įrangos ar kelių agentų orkestracijos. Tai mokymo kursui tinkamas Agento Framework diegimo kelias. |

Kvietimas Foundry nereikalauja išsaugoto agente. Kvieskite Responses API tiesiogiai, jei jūsų programa kiekvienai užklausai pateikia modelį, instrukcijas ir įrankius. Ši galimybė skiriasi nuo išsaugoto komandų agente: agente aprašymas gyvena jūsų programoje, ne kaip versijų valdomas Foundry agentas.

> [!NOTE]
> Foundry deklaratyvūs darbų srautai (peržiūra) nutraukti 2026 m. gruodžio 1 d. Vietoje jų naudokite kodo pagrindu orkestraciją su Microsoft Agent Framework. Šis nutraukimas neturi įtakos kodo pagrindu orkestracijai talpinamuose agentuose. Žr. [darbų srautų migracijos gaires](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot karkasas – vykdymo aplinka, ne naujas agento tipas

Karkasas yra variklis aplink modelį, kuris valdo agento veiksmų ciklą. **Microsoft Copilot karkasas (peržiūra)** priima sprendimus vykdymo metu, kviečia įrankius, taiko įgūdžius, dirba su failais smėlio dėžėje ir paskiria užduotis subagentams. Microsoft vykdo tą ciklą ir smėlio dėžę; jūs suteikiate žinias, įgūdžius ir įrankius.

**Foundry (vieša peržiūra)**, paskelbta 2026 m. spalio 28 d., karkasas yra pasirinktinė vykdymo aplinka komandų agentams. Jūsų išteklius lieka komandų agentu, ir jūs jį kviečiate per Responses API. Šio vykdymo pasirinkimas nekeičią jūsų agento į talpinamą agentą.

Tai prideda integruotus failų sistemos, apvalkalo, interneto užklausų ir subagentų įrankius, kartu su palaikomais MCP įrankiais ir pakartotinai naudojamais įgūdžiais, pateiktais kaip aplankai su `SKILL.md`. Kiekvienam pokalbiui skiriama atskira smėlio dėžės darbo erdvė. Susiekite šią idėją su [konteksto inžinerija 12 pamokoje](../12-context-engineering/README.md): įgūdžiai suteikia agentui pakartotinai naudojamus procedūrinius veiksmus ir palaikantį kontekstą jo darbui.

**Copilot Studio (peržiūra)** karkasas yra alternatyva standartiniam karkasui. Apibūdinkite agentą natūralia kalba, vietoje aiškaus pokalbių temų kūrimo. Įgūdžiai pakeičia komandų įrankius, kabliai – temas, o kodo interpretatorius įtrauktas. Atmintis (peržiūra) prideda kontekstą iš ankstesnių sąveikų; peržiūrėkite [13 pamoką](../13-agent-memory/README.md) dėl pagrindinių atminties koncepcijų. Agentų kūrimas, testavimas, vertinimas ir naudojimas gali vartoti Copilot kreditus per naudojimu pagrįstą atsiskaitymą.

Prieš rinkdamiesi, patikrinkite peržiūros apribojimus. Foundry karkasą galima pasirinkti tik kuriant agentą; esamo agento keisti negalima, ir nėra palaikymo modelių nuo jūsų pačių. Copilot Studio taip pat renkatės kūrimo metu, bet dabartinė dokumentacija palaiko karkasuoto agento kūrimą iš standartinio agento; grįžimas nepalaikomas. Nemanykite, kad abi platformos turi identiškas migracijos galimybes. Microsoft nerekomenduoja Foundry karkaso peržiūros gamybinei aplinkai.

### Ką turėčiau rinktis?

> K: Mano agentas veikia Teams arba Outlook ir noriu, kad Microsoft valdyti viską.
>
> A: Rinkitės deklaratyvų agentą su Microsoft 365 Copilot varikliu.

> K: Noriu greičiausio valdingo agento Azure.
>
> A: Pradėkite nuo Foundry komandų agento.

> K: Mano komandų agentui reikia kelių žingsnių failų, įrankių ir įgūdžių darbo, ir peržiūra tinka.
>
> A: Apsvarstykite komandų agentą su Microsoft Copilot karkasu (peržiūra).

> K: Man reikia savo sistemos, būsenos, tarpinės programinės įrangos arba kelių agentų orkestracijos.
>
> A: Rinkitės Foundry talpinamą agentą.

> K: Man reikia savo modelių ir orkestracijos, bet vartotojai pažįsta agentą Microsoft 365 Copilot.
>
> A: Rinkitės agentą su nestandartiniu varikliu.

Taisyklė: **Norite, kad Microsoft valdytų smegenis? Deklaratyvus arba komandų agentas. Reikia savo smegenų? Agentas su nestandartiniu varikliu arba talpinamas agentas.** Čia „smegenys“ reiškia orkestraciją, ne tik modelio pasirinkimą.

### Žinių patikrinimas

**1. Ar Microsoft Copilot karkasas yra naujas agento tipas?**

<details>
<summary>Atsakymas</summary>

Ne. Tai vykdymo aplinkos pasirinkimas; Foundry komandų agentas lieka komandų agentu.
</details>

**2. Koks Foundry agento tipas diegia Microsoft Agent Framework kodą?**

<details>
<summary>Atsakymas</summary>

Talpinamas agentas.
</details>

**3. Kuris Microsoft 365 agento tipas naudoja Copilot savo orkestratorių?**

<details>
<summary>Atsakymas</summary>

Deklaratyvus agentas.
</details>

## Ar galiu tiesiogiai integruoti savo esamus Azure ekosistemos įrankius, ar reikia atskirų sprendimų?

Atsakymas – taip, galite tiesiogiai integruoti savo esamus Azure ekosistemos įrankius ypač su Microsoft Foundry Agent Service, kuris sukurtas sklandžiai veikti su kitomis Azure paslaugomis. Galite, pavyzdžiui, integruoti Bing, Azure AI Search ir Azure Functions. Taip pat yra gilus integravimas su Microsoft Foundry.

Microsoft Agent Framework taip pat integruojasi su Azure paslaugomis per `FoundryChatClient` ir Azure tapatybę, leidžiant tiesiogiai iš agentų įrankių kvieti Azure paslaugas.

## Pavyzdiniai kodai

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Turite daugiau klausimų apie DI agentų sistemas?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kad susitiktumėte su kitais mokiniais, dalyvautumėte konsultacijose ir gautumėte atsakymus į DI agentų klausimus.

## Nuorodos

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot deklaratyvių ir nestandartinių variklių agentų palyginimas</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Komandų agentai Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot karkaso naudojimas su komandų agentais (peržiūra)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot karkaso pristatymas Foundry (2026 m. spalio 28 d.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot karkasas Copilot Studio (peržiūra)</a>

## Ankstesnė pamoka

[Įvadas į DI agentus ir jų panaudojimo atvejus](../01-intro-to-ai-agents/README.md)

## Kita pamoka

[Agentų dizaino šablonų supratimas](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->