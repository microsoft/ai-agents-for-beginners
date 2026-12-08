[![DI agentų karkasų apžvalga](../../../translated_images/lt/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Susipažinkite su DI agentų karkasais

DI agentų karkasai – tai programinės įrangos platformos, skirtos supaprastinti DI agentų kūrimą, diegimą ir valdymą. Šie karkasai suteikia kūrėjams paruoštus komponentus, abstrakcijas ir įrankius, kurie palengvina sudėtingų DI sistemų kūrimą.

Šie karkasai padeda kūrėjams sutelkti dėmesį į išskirtinius savo programų aspektus, nes pateikia standartizuotus įprastų DI agentų kūrimo problemų sprendimo būdus. Jie didina DI sistemų kūrimo mastelio keitimo galimybes, prieinamumą ir efektyvumą.

## Įvadas 

Šioje pamokoje aptarsime:

- Kas yra DI agentų karkasai ir ką jie leidžia pasiekti kūrėjams?
- Kaip komandos gali juos naudoti, kad greitai kurtų prototipus, juos tobulintų ir gerintų savo agentų gebėjimus?
- Kuo skiriasi Microsoft sukurti karkasai ir įrankiai (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ir <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Ar galiu tiesiogiai integruoti savo turimus Azure ekosistemos įrankius, ar man reikia atskirų sprendimų?
- Kas yra Microsoft Foundry Agent Service ir kuo ši paslauga man naudinga?
- Kurie Microsoft agentų tipai atitinka jūsų poreikius ir kaip Microsoft Copilot vykdymo aplinka (peržiūros versija) keičia agentų vykdymą?

## Mokymosi tikslai

Ši pamoka padės jums suprasti:

- DI agentų karkasų vaidmenį kuriant DI sprendimus.
- Kaip pasitelkti DI agentų karkasus išmaniesiems agentams kurti.
- Pagrindines DI agentų karkasų suteikiamas galimybes.
- Microsoft Agent Framework ir Microsoft Foundry Agent Service skirtumus.
- Kaip pasirinkti Microsoft agentų tipus pagal tai, kas valdo orkestravimą ir vykdymo aplinką, ir atskirti agento tipą nuo Microsoft Copilot vykdymo aplinkos (peržiūros versija).

## Kas yra DI agentų karkasai ir ką jie leidžia daryti kūrėjams?

Tradiciniai DI karkasai gali padėti integruoti DI į programas ir jas patobulinti šiais būdais:

- **Personalizavimas**: DI gali analizuoti naudotojų elgseną ir pageidavimus, kad pateiktų asmeniniams poreikiams pritaikytas rekomendacijas, turinį ir patirtis.
Pavyzdys: tokios srautinio perdavimo paslaugos kaip Netflix naudoja DI filmams ir laidoms rekomenduoti pagal žiūrėjimo istoriją, taip didindamos naudotojų įsitraukimą ir pasitenkinimą.
- **Automatizavimas ir efektyvumas**: DI gali automatizuoti pasikartojančias užduotis, supaprastinti darbo eigas ir padidinti veiklos efektyvumą.
Pavyzdys: klientų aptarnavimo programos naudoja DI pagrįstus pokalbių robotus įprastoms užklausoms tvarkyti, taip sutrumpindamos atsakymo laiką ir leisdamos darbuotojams spręsti sudėtingesnes problemas.
- **Geresnė naudotojo patirtis**: DI gali pagerinti bendrą naudotojo patirtį, suteikdamas tokias išmaniąsias funkcijas kaip balso atpažinimas, natūraliosios kalbos apdorojimas ir teksto prognozavimas.
Pavyzdys: virtualieji asistentai, tokie kaip Siri ir Google Assistant, naudoja DI balso komandoms suprasti ir į jas reaguoti, todėl naudotojams lengviau bendrauti su savo įrenginiais.

### Visa tai skamba puikiai, tad kam mums reikalingas DI agentų karkasas?

DI agentų karkasai yra daugiau nei įprasti DI karkasai. Jie skirti kurti išmaniesiems agentams, kurie gali sąveikauti su naudotojais, kitais agentais ir aplinka, siekdami konkrečių tikslų. Šie agentai gali veikti savarankiškai, priimti sprendimus ir prisitaikyti prie besikeičiančių sąlygų. Panagrinėkime keletą pagrindinių DI agentų karkasų suteikiamų galimybių:

- **Agentų bendradarbiavimas ir koordinavimas**: Leidžia sukurti kelis DI agentus, kurie gali dirbti kartu, bendrauti ir koordinuoti veiksmus spręsdami sudėtingas užduotis.
- **Užduočių automatizavimas ir valdymas**: Suteikia daugiapakopių darbo eigų automatizavimo, užduočių delegavimo ir dinaminio užduočių valdymo tarp agentų mechanizmus.
- **Konteksto supratimas ir prisitaikymas**: Suteikia agentams galimybę suprasti kontekstą, prisitaikyti prie kintančios aplinkos ir priimti sprendimus remiantis tikralaike informacija.

Apibendrinant, agentai leidžia nuveikti daugiau, pakelti automatizavimą į kitą lygį ir kurti išmanesnes sistemas, kurios gali prisitaikyti ir mokytis iš aplinkos.

## Kaip greitai kurti prototipus, juos tobulinti ir gerinti agento gebėjimus?

Ši sritis sparčiai keičiasi, tačiau daugumai DI agentų karkasų būdingi tam tikri elementai, padedantys greitai kurti ir tobulinti prototipus: moduliniai komponentai, bendradarbiavimo įrankiai ir tikralaikis mokymasis. Panagrinėkime juos:

- **Naudokite modulinius komponentus**: DI SDK siūlo paruoštus komponentus, pavyzdžiui, DI ir atminties jungtis, funkcijų iškvietimą naudojant natūraliąją kalbą arba kodo papildinius, užklausų šablonus ir kt.
- **Pasitelkite bendradarbiavimo įrankius**: Kurkite agentus, turinčius konkrečius vaidmenis ir užduotis, kad jie galėtų išbandyti ir tobulinti bendradarbiavimo darbo eigas.
- **Mokykitės tikruoju laiku**: Įdiekite grįžtamojo ryšio ciklus, kuriuose agentai mokosi iš sąveikų ir dinamiškai koreguoja savo elgseną.

### Naudokite modulinius komponentus

Tokie SDK kaip Microsoft Agent Framework siūlo paruoštus komponentus, pavyzdžiui, DI jungtis, įrankių apibrėžtis ir agentų valdymo priemones.

**Kaip komandos gali juos naudoti**: Komandos gali greitai sujungti šiuos komponentus ir sukurti veikiantį prototipą nepradėdamos nuo nulio, todėl gali sparčiai eksperimentuoti ir tobulinti sprendimą.

**Kaip tai veikia praktiškai**: Galite naudoti paruoštą analizatorių informacijai iš naudotojo įvesties išgauti, atminties modulį duomenims saugoti ir gauti bei užklausų generatorių sąveikai su naudotojais – nekurdami šių komponentų nuo nulio.

**Kodo pavyzdys**. Pažiūrėkime į pavyzdį, kaip galima naudoti Microsoft Agent Framework kartu su `FoundryChatClient` kad modelis atsakytų į naudotojo įvestį iškviesdamas įrankius:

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

Šiame pavyzdyje matyti, kaip galima panaudoti paruoštą analizatorių svarbiausiai informacijai iš naudotojo įvesties išgauti, pavyzdžiui, skrydžio rezervavimo užklausos išvykimo ir paskirties vietoms bei datai nustatyti. Šis modulinis metodas leidžia sutelkti dėmesį į aukšto lygmens logiką.

### Pasitelkite bendradarbiavimo įrankius

Tokie karkasai kaip Microsoft Agent Framework palengvina kelių kartu dirbančių agentų kūrimą.

**Kaip komandos gali juos naudoti**: Komandos gali kurti agentus, turinčius konkrečius vaidmenis ir užduotis, kad galėtų išbandyti ir tobulinti bendradarbiavimo darbo eigas bei padidinti bendrą sistemos efektyvumą.

**Kaip tai veikia praktiškai**: Galite sukurti agentų komandą, kurioje kiekvienas agentas atlieka specializuotą funkciją, pavyzdžiui, gauna duomenis, juos analizuoja arba priima sprendimus. Šie agentai gali bendrauti ir dalytis informacija siekdami bendro tikslo, pavyzdžiui, atsakyti į naudotojo užklausą ar atlikti užduotį.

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

Ankstesniame kode matyti, kaip sukurti užduotį, kurią atlikdami keli agentai kartu analizuoja duomenis. Kiekvienas agentas atlieka konkrečią funkciją, o jų veikla koordinuojama siekiant norimo rezultato. Kurdami specializuotus vaidmenis atliekančius agentus, galite padidinti užduočių atlikimo efektyvumą ir našumą.

### Mokykitės tikruoju laiku

Pažangūs karkasai suteikia galimybių suprasti kontekstą ir prisitaikyti tikruoju laiku.

**Kaip komandos gali juos naudoti**: Komandos gali įdiegti grįžtamojo ryšio ciklus, kuriuose agentai mokosi iš sąveikų ir dinamiškai koreguoja savo elgseną, taip nuolat gerindami ir tobulindami savo gebėjimus.

**Kaip tai veikia praktiškai**: Agentai gali analizuoti naudotojų atsiliepimus, aplinkos duomenis ir užduočių rezultatus, kad atnaujintų savo žinių bazę, koreguotų sprendimų priėmimo algoritmus ir ilgainiui pagerintų našumą. Šis pasikartojantis mokymosi procesas leidžia agentams prisitaikyti prie besikeičiančių sąlygų ir naudotojų pageidavimų, didinant bendrą sistemos veiksmingumą.

## Kuo skiriasi Microsoft Agent Framework ir Microsoft Foundry Agent Service?

Šiuos sprendimus galima palyginti įvairiais būdais, tačiau apžvelkime pagrindinius jų sandaros, galimybių ir numatytų naudojimo atvejų skirtumus:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework teikia SDK agentams ir kelių agentų darbo eigoms kurti. `FoundryChatClient` prijungia jūsų programą prie modelio dieginio Foundry projekte; jis nesukuria ir nepaskelbia Foundry valdomo agento. Kodas ir įrankiai vykdomi iškviečiančiame procese, o Azure tapatybė suteikia prieigą be raktų.

**Naudojimo atvejai**: Gamybinei aplinkai paruoštų DI agentų, naudojančių įrankius, daugiapakopes darbo eigas ir įmonių integravimo scenarijus, kūrimas.

Štai kelios svarbios pagrindinės Microsoft Agent Framework sąvokos:

- **Agentai**. `FoundryChatClient` yra modelio klientas. Iškvietus `provider.as_agent()` jūsų programoje sukuriamas Agent Framework agentas su nurodytu pavadinimu, instrukcijomis ir įrankiais. Agentas gali:
  - **Apdoroti naudotojo pranešimus** ir generuoti atsakymus naudodamas modelio dieginį jūsų Foundry projekte.
  - **Iškviesti įrankius** automatiškai, atsižvelgdamas į pokalbio kontekstą.
  - **Tęsti pokalbį** kai jūsų programa pakartotinai naudoja tą pačią giją.

  Štai kodo fragmentas, rodantis, kaip sukurti agentą:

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

- **Įrankiai**. Karkasas leidžia apibrėžti įrankius kaip Python funkcijas, kurias agentas gali iškviesti automatiškai. Įrankiai užregistruojami kuriant agentą:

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

- **Kelių agentų koordinavimas**. Galite sukurti kelis skirtingų specializacijų agentus ir koordinuoti jų darbą:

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

- **Azure tapatybės integracija**. Karkasas naudoja `AzureCliCredential` (arba `DefaultAzureCredential`) saugiam autentifikavimui be raktų, todėl nereikia tiesiogiai valdyti API raktų.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (anksčiau vadinta Azure AI Agent Service) yra valdoma platforma agentams kurti, diegti ir jų masteliui keisti. Ji palaiko užklausų agentus, balsu valdomus užklausų agentus ir išteklių aplinkoje vykdomus agentus, naudojančius Microsoft Foundry palaikomus modelius ir įrankius.

Foundry užtikrina tapatybės valdymą, mastelio keitimą ir stebimumą. Pasirinktas agento tipas lemia, ar Foundry valdo orkestravimą, ar vykdo jūsų agento kodą.

Pagrindinė Python užrašinė vykdo agentą jūsų branduolyje ir siunčia užklausas projekto Responses API. Norėdami vykdyti agentą Foundry aplinkoje, sukurkite valdomą užklausų agentą arba įdiekite savo karkaso kodą kaip išteklių aplinkoje vykdomą agentą.

### Sukurkite valdomą užklausų agentą

Skirtingai nei `provider.as_agent()`, `project.agents.create_version()` išsaugo versijomis valdomą apibrėžtį jūsų projekte. Šiame pavyzdyje naudojama konfigūracija iš [Kurso parengimo](../00-course-setup/README.md). Jame meniu asistentui tame pačiame pokalbyje užduodami du klausimai, o tada pašalinamas pokalbis ir sukurta versija.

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

### Sukurkite užklausų agentą su Microsoft Copilot vykdymo aplinka (peržiūros versija)

Ši vykdymo aplinka yra pasirenkama aplinka, skirta **naujam užklausų agentui**, o ne kitas agento tipas. Paleiskite [vykdymo aplinkos kūrimo ir iškvietimo pavyzdį](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) iš saugyklos šakninio katalogo, atlikę [kurso parengimo veiksmus](../00-course-setup/README.md). Jame naudojamas projekto galinis punktas ir modelio dieginys iš `.env`, sukuriamas unikaliai pavadintas užklausų agentas, jis iškviečiamas per agentui skirtą Responses klientą, o tada ištrinami pokalbis ir agentas.

Pavyzdyje vykdymo aplinkos prašoma sukurti ir perskaityti išgalvotą kelionės maršrutą jos izoliuotoje darbo srityje. Integruoti darbo srities įrankiai įjungti pagal numatytuosius nustatymus, tačiau modelių ir įrankių prieinamumas priklauso nuo projekto regiono ir paslaugos politikos. Projektui reikia **Foundry User**, vaidmens, o modelis turi palaikyti samprotavimą ir įrankių iškvietimą regione, kuriame palaikoma ši vykdymo aplinka. Peržiūros versijos funkcijos gali keistis, o Microsoft nerekomenduoja Foundry vykdymo aplinkos peržiūros versijos naudoti gamyboje. Vykdymo aplinkai reikalingas aiškiai nurodytas pokalbis ir agentui skirtas galinis punktas; nepakeiskite jo projekto lygmens Responses galiniu punktu arba `previous_response_id`.

### Įdiekite išteklių aplinkoje vykdomą agentą

Išteklių aplinkoje vykdomas agentas vykdo jūsų karkaso kodą Foundry aplinkoje. Skirtingai nuo pirmiau pateikto užklausų agento pavyzdžio, šiuo būdu programos kodas supakuojamas ir įdiegiamas; jam reikia **Foundry Project Manager** vaidmens, suderinamo projekto/modelio ir išteklių aplinkoje vykdomo agento būtinųjų priemonių, pavyzdžiui, Application Insights. Vadovaukitės [išteklių aplinkoje vykdomo agento trumposios pradžios vadovu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ir jame pateiktu [Microsoft Agent Framework Responses pavyzdžiu](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) kuriame aprašyta aktuali viso proceso kūrimo, diegimo, iškvietimo ir išteklių pašalinimo eiga.

Esamas [14 pamokos LangGraph Responses serveris](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) parodo, kaip karkaso kodas gali vietoje aptarnauti Responses protokolą; pats savaime tai nėra Foundry dieginys. Gamybinio diegimo šablonų ieškokite [16 pamokoje](../16-deploying-scalable-agents/README.md) kurioje jie aprašomi.

### Pagrindinės sąvokos

- **Agento versija**: Foundry saugomi modelis, instrukcijos ir įrankiai. Nurodžius agentą pagal pavadinimą, paslauga gali naudoti šią apibrėžtį kiekviename pokalbio žingsnyje.
- **Pokalbis**: paslaugos pusėje saugoma istorija, bendra abiem iškvietimams. Pakartotinai naudojant jos ID, meniu asistentas gali suprasti, ką reiškia įvardis „tai“.
- **Atsakymas**: vieno pokalbio žingsnio rezultatas, kuriame gali būti teksto ir įrankių iškvietimų. Perskaitykite `output_text` kad gautumėte tekstinį atsakymą.

Žr. [Microsoft Foundry užklausų agento trumposios pradžios vadovą](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) kuriame aprašomas paslaugos gyvavimo ciklas ir pateikiami pavyzdžiai kitomis kalbomis.

**Naudojimo atvejai**: Microsoft Foundry Agent Service skirta įmonių programoms, kurioms reikia saugaus, lengvai išplečiamo ir lankstaus DI agentų diegimo.

## Kuo skiriasi šie sprendimai?
 
Gali atrodyti, kad jų funkcijos iš dalies sutampa, tačiau yra keletas esminių jų sandaros, galimybių ir numatytų naudojimo atvejų skirtumų:
 
- **Microsoft Agent Framework (MAF)**: Tai gamybinei aplinkai paruoštas SDK, skirtas DI agentams kurti. Jis suteikia supaprastintą API agentams, kurie iškviečia įrankius, valdo pokalbius ir integruojami su Azure tapatybe, kurti.
- **Microsoft Foundry Agent Service**: Tai Microsoft Foundry platforma ir diegimo paslauga agentams. Ji siūlo integruotas jungtis su tokiomis paslaugomis kaip Azure OpenAI, Azure AI Search, Bing Search ir kodo vykdymo paslauga.
 
Vis dar nežinote, kurį pasirinkti?

### Naudojimo atvejai
 
Pabandykime jums padėti aptardami keletą įprastų naudojimo atvejų:
 
> K: Kuriu gamybinei aplinkai skirtas DI agentų programas ir noriu greitai pradėti
>

>A: Microsoft Agent Framework yra puikus pasirinkimas. Jis suteikia paprastą, Python būdingą API per `FoundryChatClient` kuri leidžia vos keliomis kodo eilutėmis apibrėžti agentus su įrankiais ir instrukcijomis.

>K: Man reikia įmonės lygmens diegimo su Azure integracijomis, tokiomis kaip paieška ir kodo vykdymas
>
> A: Microsoft Foundry Agent Service yra tinkamiausias pasirinkimas. Tai platformos paslauga, teikianti integruotas kelių modelių, Azure AI Search, Bing Search ir Azure Functions galimybes. Ji leidžia lengvai kurti agentus Foundry portale ir diegti juos dideliu mastu.
 
> K: Vis dar nesuprantu, tiesiog pasiūlykite vieną variantą
>
> A: Pradėkite kurti agentus naudodami Microsoft Agent Framework, o kai reikės juos įdiegti ir plėsti gamybinėje aplinkoje, pasitelkite Microsoft Foundry Agent Service. Taip galėsite greitai tobulinti agento logiką ir kartu turėsite aiškų kelią įmonės masto diegimui.
 
Apibendrinkime pagrindinius skirtumus lentelėje:

| Platforma | Paskirtis | Pagrindinės sąvokos | Naudojimo atvejai |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Supaprastintas agentų SDK su įrankių iškvietimu | Agentai, įrankiai, Azure Identity | DI agentų kūrimas, įrankių naudojimas, kelių etapų darbo sekos |
| Microsoft Foundry Agent Service | Lankstūs modeliai, įmonės lygio sauga, kodo generavimas, įrankių iškvietimas | Moduliškumas, bendradarbiavimas, procesų orkestravimas | Saugus, plečiamas ir lankstus DI agentų diegimas |

## Microsoft agentų tipai iš pirmo žvilgsnio

Microsoft klasifikuoja agentus pagal platformą, todėl tas pats žodis gali apibūdinti skirtingus pasirinkimus. Pradėkite nuo vieno klausimo: **kas valdo orkestravimą ir vykdymo aplinką — Microsoft ar jūs?** Orkestravimas reiškia sprendimą, kas vyksta toliau: iškviesti modelį, naudoti įrankį ar deleguoti darbą. Vykdymo aplinka atlieka šiuos veiksmus.

Atskirai vertinkite šį klausimą ir 01 pamokoje aptartus, pagal elgseną apibrėžiamus agentų tipus. Tikslu pagrįstas kelionių asistentas gali naudoti kelias skirtingas Microsoft platformas. Čia renkatės, kaip jį kurti ir paleisti, o ne keičiate jo tikslą. Pirmiausia nuspręskite, kiek agento vykdymo norite valdyti patys, tada palyginkite platformų parinktis.

### Microsoft 365 Copilot

Jei naudotojai dirba su Microsoft 365 Copilot, rinkitės, ar išplėsti paties Copilot variklį, ar prijungti agentą su atskiru varikliu. Abiem būdais agentą galima pateikti ten, kur žmonės dirba; svarbiausia, kas valdo jo modelius ir orkestravimą.

| Tipas | Kas tai | Kas jį paleidžia | Kurti naudojant |
| --- | --- | --- | --- |
| Deklaratyvusis agentas | Papildo Copilot orkestratorių ir modelius jūsų instrukcijomis, žiniomis ir veiksmais. Paveldi Microsoft 365 saugos, atitikties ir atsakingo DI reikalavimus. | Microsoft paleidžia variklį Microsoft 365 aplinkoje. Papildomo agento prieglobos nereikia. | Agent Builder arba Copilot Studio; Work IQ Dev Tools šiuo metu rekomenduojama palaikomiems profesionalaus kodo scenarijams. |
| Pasirinktinio variklio agentas | Leidžia pasirinkti modelius, orkestravimą, žinias ir įgūdžius sudėtingiems, autonominiams arba agentų tarpusavio scenarijams. | Jūsų pasirinktas variklis veikia atskirai nuo Copilot integruoto orkestravimo. Pasirinktiniams sprendimams reikia prieglobos už Microsoft 365 ribų; Copilot Studio suteikia valdomą parinktį. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nesirinkite vien pagal programą, kurioje rodomas agentas. Teams ar Outlook aplinka savaime nereiškia, kad tai deklaratyvusis agentas. Jei šiai aplinkai reikia savo modelių ir orkestravimo, apsvarstykite pasirinktinio variklio agentą. Naudodami pasirinktinį variklį taip pat esate atsakingi už tai, kad jūsų sprendimas atitiktų saugos, atitikties ir atsakingo DI reikalavimus.

### Microsoft Foundry Agent Service

Azure aplinkoje Foundry Agent Service siūlo panašų pasirinkimą tarp konfigūravimo ir kodo. Rinkitės raginimo agentą, jei jūsų poreikius apibūdina instrukcijos, modelis ir įrankiai. Rinkitės talpinamą agentą, jei jūsų programa turi pateikti sistemą ir orkestravimą.

| Tipas | Kas tai | Kas jį paleidžia | Rinkitės, kai |
| --- | --- | --- | --- |
| Raginimo agentas | Versijuota modelio, instrukcijų ir įrankių konfigūracija, iškviečiama per Responses API. | Foundry valdo orkestravimą ir vykdymo aplinką. | Norite greičiausio kelio nediegdami orkestravimo kodo. |
| Raginimo agentas su Microsoft Copilot valdikliu (peržiūros versija) | To paties tipo raginimo agentas su pasirenkama valdoma valdiklio vykdymo aplinka. | Foundry paleidžia valdiklį ir jo izoliuotą darbo sritį. | Reikia palaikomų kelių etapų darbo su failais, įrankiais ar įgūdžiais ir sutinkate su peržiūros versijos apribojimais. |
| Balsu valdomas raginimo agentas | Realaus laiko balso agentas, prijungtas per Voice Live. | Foundry valdo balso orkestravimą. | Reikia žodinių sąveikų nepriglobiant balso orkestravimo. |
| Talpinamas agentas | Jūsų kodas ir sistema, pavyzdžiui, Microsoft Agent Framework arba LangGraph, veikiantys konteineryje. | Jūs valdote agento logiką; Foundry teikia galinį punktą, tapatybę, mastelio keitimą ir stebimumą. | Reikia savo sistemos, būsenos, tarpinės programinės įrangos arba kelių agentų orkestravimo. Tai yra kurso Agent Framework kodo diegimo būdas. |

Norint iškviesti Foundry, nebūtina turėti įrašyto agento. Iškvieskite Responses API tiesiogiai, jei jūsų programa kiekvienoje užklausoje pateikia modelį, instrukcijas ir įrankius. Šią parinktį atskirkite nuo įrašyto raginimo agento: agento apibrėžtis saugoma jūsų programoje, o ne versijuotame Foundry agento ištekliuje.

> [!NOTE]
> Foundry deklaratyviosios darbo sekos (peržiūros versija) nutrauktos 2026 m. gruodžio 1 d. Vietoj jų naudokite kodo pagrindu veikiantį orkestravimą su Microsoft Agent Framework. Šis nutraukimas neturi įtakos kodo pagrindu veikiančiam orkestravimui talpinamuose agentuose. Žr. [darbo sekų perkėlimo gaires](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot valdiklis — vykdymo aplinka, o ne naujas agento tipas

Valdiklis yra aplink modelį veikiantis variklis, kuris vykdo agento ciklą. **Microsoft Copilot valdiklis (peržiūros versija)** vykdymo metu nusprendžia, koks bus kitas žingsnis, iškviečia įrankius, taiko įgūdžius, dirba su failais smėlio dėžėje ir deleguoja užduotis poagentams. Microsoft valdo šį ciklą ir smėlio dėžę; jūs pateikiate žinias, įgūdžius ir įrankius.

**Foundry (viešosios peržiūros versijoje)** valdiklis, apie kurį paskelbta 2026 m. spalio 28 d., yra pasirenkama raginimo agentų vykdymo aplinka. Jūsų išteklius lieka raginimo agentu, o jūs ir toliau jį iškviečiate per Responses API. Pasirinkus šią vykdymo aplinką agentas netampa talpinamu agentu.

Ji prideda integruotus failų sistemos, apvalkalo, žiniatinklio turinio gavimo ir poagentų įrankius, taip pat palaikomus MCP įrankius ir pakartotinai naudojamus įgūdžius, supakuotus kaip aplankai su `SKILL.md`. Kiekvienam pokalbiui suteikiama atskira smėlio dėžės darbo sritis. Susiekite šią idėją su [konteksto inžinerija 12 pamokoje](../12-context-engineering/README.md): įgūdžiai suteikia agentui pakartotinai naudojamas procedūras ir darbui reikalingą papildomą kontekstą.

**Copilot Studio (peržiūros versijoje)** valdiklis yra standartinio valdiklio alternatyva. Apibūdinkite agentą natūralia kalba, užuot kūrę aiškias pokalbio temas. Įgūdžiai pakeičia raginimo įrankius, kabliukai — temas, o kodų interpretatorius yra integruotas. Atmintis (peržiūros versija) prideda ankstesnių sąveikų kontekstą; pagrindines atminties sąvokas rasite [13 pamokoje](../13-agent-memory/README.md). Kuriant, testuojant, vertinant ir naudojant šiuos agentus gali būti naudojami Copilot kreditai, taikant pagal naudojimą apskaičiuojamą mokestį.

Prieš rinkdamiesi patikrinkite peržiūros versijos apribojimus. Foundry valdiklį galima pasirinkti tik kuriant agentą; esamo agento perjungti negalima, o savo modelio naudojimas nepalaikomas. Copilot Studio taip pat pasirenkamas kuriant, tačiau dabartinėje dokumentacijoje numatyta galimybė iš standartinio valdiklio agento sukurti valdikliu pagrįstą agentą; perkelti atgal nepalaikoma. Nemanykite, kad perkėlimo galimybės abiejose platformose yra vienodos. Microsoft nerekomenduoja naudoti Foundry valdiklio peržiūros versijos gamybinėms apkrovoms.

### Kurį pasirinkti?

> K: Mano agentas veikia Teams arba Outlook, ir noriu, kad Microsoft valdytų viską.
>
> A: Rinkitės deklaratyvųjį agentą, naudojantį Microsoft 365 Copilot variklį.

> K: Noriu greičiausio valdomo agento Azure aplinkoje.
>
> A: Pradėkite nuo Foundry raginimo agento.

> K: Mano raginimo agentui reikia kelių etapų darbo su failais, įrankiais ir įgūdžiais, o peržiūros versija tinka.
>
> A: Apsvarstykite raginimo agentą su Microsoft Copilot valdikliu (peržiūros versija).

> K: Man reikia savo sistemos, būsenos, tarpinės programinės įrangos arba kelių agentų orkestravimo.
>
> A: Rinkitės Foundry talpinamą agentą.

> K: Man reikia savo modelių ir orkestravimo, bet naudotojai agentą pasiekia per Microsoft 365 Copilot.
>
> A: Rinkitės pasirinktinio variklio agentą.

Nykščio taisyklė: **Norite, kad Microsoft valdytų smegenis? Rinkitės deklaratyvųjį arba raginimo agentą. Reikia valdyti smegenis patiems? Rinkitės pasirinktinio variklio arba talpinamą agentą.** Čia „smegenys“ reiškia orkestravimą, o ne vien modelio pasirinkimą.

### Žinių patikrinimas

**1. Ar Microsoft Copilot valdiklis yra naujas agento tipas?**

<details>
<summary>Atsakymas</summary>

Ne. Tai vykdymo aplinkos pasirinkimas; Foundry raginimo agentas ir lieka raginimo agentu.
</details>

**2. Kuris Foundry agento tipas diegia Microsoft Agent Framework kodą?**

<details>
<summary>Atsakymas</summary>

Talpinamas agentas.
</details>

**3. Kuris Microsoft 365 agento tipas naudoja paties Copilot orkestratorių?**

<details>
<summary>Atsakymas</summary>

Deklaratyvusis agentas.
</details>

## Ar galiu tiesiogiai integruoti esamus Azure ekosistemos įrankius, ar reikia atskirų sprendimų?

Atsakymas – taip, esamus Azure ekosistemos įrankius galite tiesiogiai integruoti, ypač su Microsoft Foundry Agent Service, nes ši paslauga sukurta taip, kad sklandžiai veiktų su kitomis Azure paslaugomis. Pavyzdžiui, galite integruoti Bing, Azure AI Search ir Azure Functions. Taip pat užtikrinama glaudi integracija su Microsoft Foundry.

Microsoft Agent Framework taip pat integruojama su Azure paslaugomis per `FoundryChatClient` ir Azure tapatybę, todėl Azure paslaugas galite iškviesti tiesiai iš agento įrankių.

## Pavyzdinis kodas

Prieš naudodami Foundry užrašinę, atlikite [kurso sąrankos ir prisijungimo patikras](../00-course-setup/README.md#verify-your-setup). Atskira Azure OpenAI užrašinė tiesiogiai iškviečia modelį; sėkmingas jos paleidimas nepatikrina prieigos prie Foundry projekto.

- Portalo užduotis: [Sukurti agentą Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Sukurti ir iškviesti Foundry raginimo agentą su Copilot valdikliu (peržiūros versija)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Įdiegti talpinamą Agent Framework agentą](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Turite daugiau klausimų apie DI agentų sistemas?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose ir gaukite atsakymus į klausimus apie DI agentus.

## Nuorodos

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot deklaratyviųjų ir pasirinktinio variklio agentų palyginimas</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Raginimo agentai Microsoft Foundry aplinkoje</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Įdiegti talpinamą agentą</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework talpinamo agento pavyzdys</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot valdiklio naudojimas su raginimo agentais (peržiūros versija)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot valdiklio Foundry aplinkoje anonsas (2026 m. spalio 28 d.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot valdiklis Copilot Studio aplinkoje (peržiūros versija)</a>

## Ankstesnė pamoka

[Įvadas į DI agentus ir agentų naudojimo atvejus](../01-intro-to-ai-agents/README.md)

## Kita pamoka

[Agentinių projektavimo šablonų supratimas](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->