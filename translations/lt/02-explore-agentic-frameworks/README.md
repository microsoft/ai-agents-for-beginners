[![AI agentų karkasų tyrinėjimas](../../../translated_images/lt/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# AI agentų karkasų tyrinėjimas

AI agentų karkasai – tai programinės įrangos platformos, skirtos supaprastinti AI agentų kūrimą, diegimą ir valdymą. Šiuose karkasuose kūrėjams pateikiami iš anksto sukurti komponentai, abstrakcijos ir įrankiai, kurie palengvina sudėtingų AI sistemų kūrimą.

Šie karkasai padeda kūrėjams susitelkti į unikalius savo programų aspektus, pateikdami standartizuotus dažniausiai pasitaikančių AI agentų kūrimo iššūkių sprendimo būdus. Jie padeda kurti AI sistemas, kurias lengviau plėsti ir pasiekti, be to, didina kūrimo efektyvumą.

## Įvadas 

Šioje pamokoje aptarsime:

- Kas yra AI agentų karkasai ir ką jie suteikia kūrėjams?
- Kaip komandos gali juos naudoti, kad greitai sukurtų prototipus, iteruotų ir tobulintų agentų galimybes?
- Kuo skiriasi Microsoft sukurti karkasai ir įrankiai (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ir <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Ar galiu tiesiogiai integruoti esamus Azure ekosistemos įrankius, ar man reikia atskirų sprendimų?
- Kas yra Microsoft Foundry Agent Service ir kuo jis man naudingas?
- Kokie Microsoft agentų tipai atitinka jūsų poreikius ir kaip Microsoft Copilot vykdymo aplinka (peržiūros) versija pakeičia vykdymo aplinką?

## Mokymosi tikslai

Šios pamokos tikslas – padėti jums suprasti:

- AI agentų karkasų vaidmenį kuriant AI sprendimus.
- Kaip pasitelkti AI agentų karkasus išmaniesiems agentams kurti.
- Pagrindines AI agentų karkasų suteikiamas galimybes.
- Kuo skiriasi Microsoft Agent Framework ir Microsoft Foundry Agent Service.
- Kaip pasirinkti Microsoft agentų tipus pagal tai, kas valdo orkestravimą ir vykdymo aplinką, ir kaip atskirti agento tipą nuo Microsoft Copilot vykdymo aplinkos (peržiūros).

## Kas yra AI agentų karkasai ir ką jie leidžia kūrėjams nuveikti?

Tradiciniai AI karkasai gali padėti integruoti AI į programas ir jas patobulinti šiais būdais:

- **Personalizavimas**: AI gali analizuoti naudotojų elgseną ir pomėgius, kad pateiktų suasmenintas rekomendacijas, turinį ir patirtis.
Pavyzdys: srautinio turinio paslaugos, tokios kaip Netflix, pagal peržiūrų istoriją siūlo filmus ir laidas, taip didindamos naudotojų įsitraukimą ir pasitenkinimą.
- **Automatizavimas ir efektyvumas**: AI gali automatizuoti pasikartojančias užduotis, supaprastinti darbo eigas ir padidinti veiklos efektyvumą.
Pavyzdys: klientų aptarnavimo programėlėse naudojami AI veikiantys pokalbių robotai, kurie atsako į dažnus klausimus, sutrumpina atsakymo laiką ir leidžia darbuotojams skirti dėmesį sudėtingesnėms problemoms.
- **Geresnė naudotojo patirtis**: AI gali pagerinti bendrą naudotojo patirtį, pasiūlydama išmaniųjų funkcijų, tokių kaip balso atpažinimas, natūralios kalbos apdorojimas ir nuspėjamasis teksto įvedimas.
Pavyzdys: virtualieji asistentai, tokie kaip Siri ir Google Assistant, naudoja AI balso komandoms suprasti ir į jas atsakyti, todėl naudotojams lengviau sąveikauti su savo įrenginiais.

### Skamba puikiai, tiesa? Tai kam mums reikia AI agentų karkaso?

AI agentų karkasai – tai daugiau nei vien AI karkasai. Jie skirti kurti išmaniuosius agentus, kurie gali sąveikauti su naudotojais, kitais agentais ir aplinka, kad pasiektų konkrečius tikslus. Šie agentai gali veikti autonomiškai, priimti sprendimus ir prisitaikyti prie kintančių sąlygų. Aptarkime kelias pagrindines AI agentų karkasų suteikiamas galimybes:

- **Agentų bendradarbiavimas ir koordinavimas**: Leidžia kurti kelis AI agentus, kurie gali kartu dirbti, bendrauti ir koordinuoti veiksmus, kad išspręstų sudėtingas užduotis.
- **Užduočių automatizavimas ir valdymas**: Suteikia galimybę automatizuoti kelių etapų darbo eigas, paskirstyti užduotis ir dinamiškai valdyti agentų užduotis.
- **Konteksto supratimas ir prisitaikymas**: Suteikia agentams galimybę suprasti kontekstą, prisitaikyti prie kintančios aplinkos ir priimti sprendimus pagal realiojo laiko informaciją.

Apibendrinant galima sakyti, kad agentai leidžia nuveikti daugiau, pakelti automatizavimą į naują lygį ir kurti išmanesnes sistemas, kurios gali prisitaikyti prie aplinkos ir iš jos mokytis.

## Kaip greitai kurti prototipus, iteruoti ir tobulinti agentų galimybes?

Ši sritis sparčiai keičiasi, tačiau daugumai AI agentų karkasų būdingi keli bendri dalykai, padedantys greitai kurti prototipus ir iteruoti: moduliniai komponentai, bendradarbiavimo įrankiai ir mokymasis realiuoju laiku. Aptarkime juos:

- **Naudokite modulinius komponentus**: AI SDK siūlo iš anksto sukurtus komponentus, pavyzdžiui, AI ir atminties jungtis, funkcijų iškvietimą natūralia kalba arba naudojant kodo papildinius, raginimų šablonus ir dar daugiau.
- **Pasitelkite bendradarbiavimo įrankius**: Kurkite konkrečius vaidmenis ir užduotis turinčius agentus, kad galėtumėte išbandyti ir tobulinti bendradarbiavimo darbo eigas.
- **Mokykite realiuoju laiku**: Įdiekite grįžtamojo ryšio ciklus, kuriuose agentai mokosi iš sąveikų ir dinamiškai koreguoja savo elgseną.

### Naudokite modulinius komponentus

Tokiuose SDK kaip Microsoft Agent Framework pateikiami iš anksto sukurti komponentai, pavyzdžiui, AI jungtys, įrankių aprašai ir agentų valdymo priemonės.

**Kaip komandos gali juos naudoti**: Komandos gali greitai surinkti šiuos komponentus ir sukurti veikiantį prototipą nuo pradžių nepradėdamos, todėl galima greitai eksperimentuoti ir iteruoti.

**Kaip tai veikia praktiškai**: Galite naudoti iš anksto sukurtą analizatorių informacijai iš naudotojo įvesties išgauti, atminties modulį duomenims saugoti ir gauti bei raginimų generatorių sąveikai su naudotojais – viso to nereikia kurti nuo pradžių.

**Pavyzdinis kodas**. Pažvelkime į pavyzdį, kaip galite naudoti Microsoft Agent Framework su `FoundryChatClient` kad modelis atsakytų į naudotojo įvestį ir iškviestų įrankius:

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

Šiame pavyzdyje matyti, kaip galite pasitelkti iš anksto sukurtą analizatorių pagrindinei informacijai iš naudotojo įvesties išgauti, pavyzdžiui, skrydžio užsakymo užklausos išvykimo vietai, paskirties vietai ir datai nustatyti. Taikant šį modulinį metodą galima susitelkti į aukšto lygio logiką.

### Pasitelkite bendradarbiavimo įrankius

Tokie karkasai kaip Microsoft Agent Framework palengvina kelių agentų, galinčių veikti kartu, kūrimą.

**Kaip komandos gali juos naudoti**: Komandos gali sukurti konkrečius vaidmenis ir užduotis turinčius agentus, kad galėtų išbandyti bei tobulinti bendradarbiavimo darbo eigas ir padidinti bendrą sistemos efektyvumą.

**Kaip tai veikia praktiškai**: Galite sukurti agentų komandą, kurioje kiekvienas agentas atliktų specializuotą funkciją, pavyzdžiui, gautų duomenis, juos analizuotų arba priimtų sprendimus. Agentai gali bendrauti ir dalytis informacija, kad pasiektų bendrą tikslą, pavyzdžiui, atsakytų į naudotojo užklausą arba atliktų užduotį.

**Pavyzdinis kodas (Microsoft Agent Framework)**:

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

Ankstesniame kode matyti, kaip galite sukurti užduotį, kurią vykdant keli agentai kartu analizuoja duomenis. Kiekvienas agentas atlieka konkrečią funkciją, o užduotis įvykdoma koordinuojant agentų veiksmus siekiant norimo rezultato. Sukūrę atskirus specializuotus vaidmenis atliekančius agentus, galite padidinti užduočių vykdymo efektyvumą ir našumą.

### Mokykite realiuoju laiku

Pažangūs karkasai suteikia galimybę realiuoju laiku suprasti kontekstą ir prie jo prisitaikyti.

**Kaip komandos gali juos naudoti**: Komandos gali įdiegti grįžtamojo ryšio ciklus, kuriuose agentai mokosi iš sąveikų ir dinamiškai koreguoja savo elgseną, todėl jų galimybės nuolat tobulėja ir tikslinamos.

**Kaip tai veikia praktiškai**: Agentai gali analizuoti naudotojų atsiliepimus, aplinkos duomenis ir užduočių rezultatus, kad atnaujintų žinių bazę, koreguotų sprendimų priėmimo algoritmus ir ilgainiui pagerintų našumą. Šis iteracinio mokymosi procesas leidžia agentams prisitaikyti prie kintančių sąlygų ir naudotojų pomėgių, taip padidinant bendrą sistemos veiksmingumą.

## Kuo skiriasi Microsoft Agent Framework ir Microsoft Foundry Agent Service?

Šiuos metodus galima palyginti įvairiais būdais, tačiau aptarkime kelis esminius jų projektavimo, galimybių ir numatytų naudojimo atvejų skirtumus:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pateikia SDK agentams ir kelių agentų darbo eigoms kurti. `FoundryChatClient` prijungia jūsų programą prie modelio diegimo Foundry projekte; ji nesukuria ir nepaskelbia Foundry valdomo agento. Kodas ir įrankiai veikia iškviečiančiame procese, o Azure tapatybė suteikia prieigą be raktų.

**Naudojimo atvejai**: Gamybai paruoštų AI agentų su įrankių naudojimu, kelių etapų darbo eigomis ir įmonių integravimo scenarijais kūrimas.

Toliau pateikiamos kelios svarbios pagrindinės Microsoft Agent Framework sąvokos:

- **Agentai**. `FoundryChatClient` yra modelio klientas. Iškvietus `provider.as_agent()` jūsų programoje sukuriamas Agent Framework agentas, sukonfigūruotas nurodant pavadinimą, instrukcijas ir įrankius. Agentas gali:
  - **Apdoroti naudotojų pranešimus** ir generuoti atsakymus naudodamas Foundry projekte įdiegtą modelį.
  - **Iškviesti įrankius** automatiškai, atsižvelgdamas į pokalbio kontekstą.
  - **Tęsti pokalbį** kai programa pakartotinai naudoja tą pačią giją.

  Toliau pateiktas kodo fragmentas parodo, kaip sukurti agentą:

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

- **Azure tapatybės integravimas**. Karkasas naudoja `AzureCliCredential` (arba `DefaultAzureCredential`) saugiam autentifikavimui be raktų, todėl nereikia tiesiogiai tvarkyti API raktų.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (anksčiau vadinta Azure AI Agent Service) yra valdoma platforma agentams kurti, diegti ir plėsti. Ji palaiko raginimų agentus, balsu valdomus raginimų agentus ir talpinamuosius agentus, taip pat Microsoft Foundry palaikomus modelius ir įrankius.

Foundry suteikia tapatybės valdymo, mastelio keitimo ir stebimumo galimybes. Pasirinktas agento tipas lemia, ar Foundry valdo orkestravimą, ar vykdo jūsų agento kodą.

Pagrindinėje Python bloknote agentas veikia jūsų branduolyje ir siunčia užklausas į projekto Responses API. Jei norite, kad agentas veiktų Foundry aplinkoje, sukurkite valdomą raginimų agentą arba įdiekite savo karkaso kodą kaip talpinamąjį agentą.

### Sukurkite valdomą raginimų agentą

Skirtingai nei `provider.as_agent()`, `project.agents.create_version()` ši parinktis išsaugo projekto versijuotą aprašą. Šiame pavyzdyje naudojama sąranka iš [Kurso sąranka](../00-course-setup/README.md). Pavyzdyje meniu asistentui pateikiami du klausimai tame pačiame pokalbyje, o tada pašalinamas sukurtas pokalbis ir versija.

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

### Sukurkite raginimų agentą su Microsoft Copilot vykdymo aplinka (peržiūros)

Vykdymo aplinka yra pasirenkama **naujo raginimų agento**, vykdymo aplinka, o ne kitas agento tipas. Paleiskite [vykdymo aplinkos sukūrimo ir iškvietimo pavyzdį](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) iš saugyklos šakninio katalogo, kai baigsite [Kurso sąranką](../00-course-setup/README.md). Jame naudojamas projekto galinis punktas ir modelio diegimas, esantys `.env`, sukuriamas unikaliu pavadinimu pavadintas raginimų agentas, jis iškviečiamas per agento srities Responses klientą, o tada pašalinami pokalbis ir agentas.

Pavyzdyje vykdymo aplinkos prašoma sukurti ir perskaityti išgalvotą kelionės planą jai skirtoje izoliuotoje darbo srityje. Integruoti darbo srities įrankiai įjungti pagal numatytuosius parametrus, tačiau modelių ir įrankių prieinamumas priklauso nuo projekto regiono ir paslaugos politikos. Projektui reikia **Foundry User**, vaidmens, o modelis turi palaikyti samprotavimą ir įrankių iškvietimą regione, kuriame palaikoma vykdymo aplinka. Peržiūros funkcijos gali keistis, o Microsoft nerekomenduoja Foundry vykdymo aplinkos peržiūros versijos naudoti gamyboje. Vykdymo aplinkai būtinas aiškiai nurodytas pokalbis ir agento srities galinis punktas; nepakeiskite jo projekto lygmens Responses galiniu punktu arba `previous_response_id`.

### Įdiekite talpinamąjį agentą

Talpinamasis agentas vykdo jūsų karkaso kodą Foundry aplinkoje. Skirtingai nuo pirmiau pateikto raginimų agento pavyzdžio, šis būdas supakuoja ir įdiegia programos kodą, be to, jam reikia **Foundry Project Manager** vaidmens, suderinamo projekto/modelio ir talpinamajam agentui būtinų sąlygų, tokių kaip Application Insights. Vadovaukitės [talpinamojo agento greitojo darbo pradžios vadovu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ir jo [Microsoft Agent Framework Responses pavyzdžiu](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) kad atliktumėte visą dabartinę kūrimo, diegimo, iškvietimo ir išvalymo eigą.

Esamas [14 pamokos LangGraph Responses mazgas](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) parodo, kaip karkaso kodas gali teikti Responses protokolą vietoje; vien šito nepakanka, kad jis būtų įdiegtas Foundry aplinkoje. Žr. [16 pamoką](../16-deploying-scalable-agents/README.md) apie gamybinio diegimo šablonus.

### Pagrindinės sąvokos

- **Agento versija**: modelis, instrukcijos ir įrankiai, saugomi Foundry. Nurodžius agentą pagal pavadinimą, paslauga kiekviename ėjime naudoja šį aprašą.
- **Pokalbis**: paslaugos pusėje saugoma istorija, bendra abiem iškvietimams. Pakartotinai naudojant jos ID, meniu asistentas gali suprasti, ką reiškia „jis“.
- **Atsakymas**: vieno ėjimo rezultatas, kuriame gali būti teksto ir įrankių iškvietimų. Norėdami gauti tekstinį atsakymą, nuskaitykite `output_text` tekstiniam atsakymui gauti.

Žr. [Microsoft Foundry raginimų agento greitojo darbo pradžios vadovą](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) apie paslaugos gyvavimo ciklą ir pavyzdžius kitomis kalbomis.

**Naudojimo atvejai**: Microsoft Foundry Agent Service skirta įmonių programoms, kurioms reikia saugaus, keičiamo mastelio ir lankstaus AI agentų diegimo.

## Kuo skiriasi šie metodai?
 
Atrodo, kad jie iš dalies sutampa, tačiau skiriasi jų projektavimas, galimybės ir numatyti naudojimo atvejai:
 
- **Microsoft Agent Framework (MAF)**: Tai gamybai paruoštas SDK, skirtas AI agentams kurti. Jame pateikiama supaprastinta API agentams kurti, palaikanti įrankių iškvietimą, pokalbių valdymą ir Azure tapatybės integravimą.
- **Microsoft Foundry Agent Service**: Tai Microsoft Foundry platforma ir agentų diegimo paslauga. Ji turi integruotas jungtis prie tokių paslaugų kaip Azure OpenAI, Azure AI Search, Bing Search ir kodo vykdymas.
 
Vis dar nežinote, kurį pasirinkti?

### Naudojimo atvejai
 
Pabandykime padėti aptardami kelis įprastus naudojimo atvejus:
 
> K.: Kuriu gamybai skirtas AI agentų programas ir noriu greitai pradėti
>

>A.: Microsoft Agent Framework yra puikus pasirinkimas. Jame pateikiama paprasta, Python kalbai pritaikyta API per `FoundryChatClient` kuri leidžia vos keliomis kodo eilutėmis apibrėžti agentus su įrankiais ir instrukcijomis.

>K.: Man reikia įmonėms skirto diegimo su Azure integracijomis, pavyzdžiui, Search ir kodo vykdymu
>
> A: Microsoft Foundry Agent Service yra tinkamiausias pasirinkimas. Tai platformos paslauga, kurioje integruotos kelių modelių, Azure AI Search, Bing Search ir Azure Functions galimybės. Ji leidžia lengvai kurti agentus Foundry portale ir diegti juos dideliu mastu.
 
> K: Vis dar nesuprantu, tiesiog pasiūlykite vieną variantą
>
> A: Pradėkite kurti agentus naudodami Microsoft Agent Framework, o kai reikės juos diegti ir plėsti gamybinėje aplinkoje, naudokite Microsoft Foundry Agent Service. Taip galėsite greitai tobulinti agento logiką ir kartu turėsite aiškų kelią įmonės lygmens diegimui.
 
Apibendrinkime pagrindinius skirtumus lentelėje:

| Sistema | Paskirtis | Pagrindinės sąvokos | Naudojimo atvejai |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Supaprastintas agentų SDK su įrankių iškvietimu | Agentai, įrankiai, Azure tapatybė | DI agentų kūrimas, įrankių naudojimas, kelių veiksmų darbo eigos |
| Microsoft Foundry Agent Service | Lankstūs modeliai, įmonės lygmens sauga, kodo generavimas, įrankių iškvietimas | Moduliškumas, bendradarbiavimas, procesų orkestravimas | Saugus, keičiamo masto ir lankstus DI agentų diegimas |

## Trumpai apie Microsoft agentų tipus

Microsoft agentus klasifikuoja pagal platformą, todėl tas pats žodis gali reikšti skirtingus pasirinkimus. Pradėkite nuo vieno klausimo: **kas valdo orkestravimą ir vykdymo aplinką – Microsoft ar jūs?** Orkestravimas reiškia sprendimą, kas vyks toliau: bus iškviestas modelis, panaudotas įrankis ar pavesta užduotis kitam agentui. Vykdymo aplinka – tai aplinka, kurioje atliekami šie veiksmai.

Šį klausimą atskirkite nuo elgsena pagrįstų agentų tipų, aptartų 01 pamokoje. Tikslo siekiantis kelionių asistentas gali naudoti kelias skirtingas Microsoft platformas. Čia renkatės, kaip jį kurti ir paleisti, o ne keičiate jo tikslą. Pirmiausia nuspręskite, kiek agento vykdymo valdymo norite prisiimti, tada palyginkite platformų parinktis.

### Microsoft 365 Copilot

Jei jūsų naudotojai dirba su Microsoft 365 Copilot, rinkitės, ar išplėsti paties Copilot variklį, ar prijungti agentą, turintį savo variklį. Abu būdai leidžia naudoti agentą ten, kur žmonės dirba; svarbiausias skirtumas – kas valdo jo modelius ir orkestravimą.

| Tipas | Kas tai | Kas jį valdo | Kūrimo priemonės |
| --- | --- | --- | --- |
| Deklaratyvusis agentas | Į Copilot orkestratorių ir modelius įtraukia jūsų instrukcijas, žinias ir veiksmus. Paveldi Microsoft 365 saugos, atitikties ir atsakingo DI reikalavimus. | Variklį Microsoft valdo Microsoft 365 aplinkoje. Papildomos agento prieglobos nereikia. | Agent Builder arba Copilot Studio; šiuo metu palaikomiems profesionalaus programavimo scenarijams rekomenduojama Work IQ Dev Tools. |
| Pasirinktinio variklio agentas | Leidžia pasirinkti modelius, orkestravimą, žinias ir įgūdžius sudėtingiems, autonominiams arba agentų tarpusavio sąveikos scenarijams. | Jūsų pasirinktas variklis veikia už Copilot integruoto orkestravimo ribų. Pasirinktiniams sprendimams reikalinga priegloba už Microsoft 365 ribų; Copilot Studio siūlo valdomą parinktį. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nesirinkite vien pagal programą, kurioje rodomas agentas. Teams ar Outlook aplinka savaime nereiškia, kad tai deklaratyvusis agentas. Jei už šios aplinkos norite naudoti savo modelius ir orkestravimą, apsvarstykite pasirinktinio variklio agentą. Naudodami pasirinktinį variklį taip pat turite užtikrinti, kad jūsų sprendimas atitiktų saugos, atitikties ir atsakingo DI reikalavimus.

### Microsoft Foundry Agent Service

Azure aplinkoje Foundry Agent Service siūlo panašų pasirinkimą tarp konfigūravimo ir kodo. Rinkitės raginimo agentą, kai jūsų poreikius nusako instrukcijos, modelis ir įrankiai. Rinkitės prieglobos agentą, kai jūsų programai reikia pateikti sistemą ir orkestravimą.

| Tipas | Kas tai | Kas jį valdo | Rinkitės, kai |
| --- | --- | --- | --- |
| Raginimo agentas | Versijuojama modelio, instrukcijų ir įrankių konfigūracija, iškviečiama per Responses API. | Foundry valdo orkestravimą ir vykdymo aplinką. | Norite greičiausio kelio ir nenorite diegti orkestravimo kodo. |
| Raginimo agentas su Microsoft Copilot vykdymo aplinka (peržiūra) | To paties tipo raginimo agentas su pasirinktine valdoma vykdymo aplinka. | Foundry valdo vykdymo aplinką ir izoliuotą darbo sritį. | Jums reikia palaikomo kelių veiksmų darbo su failais, įrankiais ar įgūdžiais ir tinka peržiūros versijos apribojimai. |
| Balsu valdomas raginimo agentas | Tikruoju laiku veikiantis balso agentas, prijungtas per Voice Live. | Foundry valdo balso orkestravimą. | Jums reikia sąveikos balsu ir nenorite priglobti balso orkestravimo. |
| Prieglobos agentas | Jūsų kodas ir sistema, pavyzdžiui, Microsoft Agent Framework arba LangGraph, veikiantys konteineryje. | Jūs valdote agento logiką; Foundry suteikia galinį punktą, tapatybę, keičiamą mastą ir stebimumą. | Jums reikia savo sistemos, būsenos, tarpinės programinės įrangos arba kelių agentų orkestravimo. Tai šio kurso Agent Framework kodo diegimo būdas. |

Norint iškviesti Foundry, nebūtina turėti įrašyto agento. Iškvieskite Responses API tiesiogiai, jei jūsų programa kiekvienoje užklausoje pateikia modelį, instrukcijas ir įrankius. Šios parinkties nepainiokite su įrašytu raginimo agentu: agento apibrėžtis saugoma jūsų programoje, o ne versijuojamame Foundry agento ištekliuje.

> [!NOTE]
> Foundry deklaratyviosios darbo eigos (peržiūra) bus nutrauktos 2026 m. gruodžio 1 d. Vietoj jų naudokite kodu pagrįstą orkestravimą su Microsoft Agent Framework. Šis nutraukimas neturi įtakos kodu pagrįstam orkestravimui prieglobos agentuose. Žr. [darbo eigų perkėlimo gaires](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot vykdymo aplinka – ne naujas agento tipas

Vykdymo aplinka – tai aplink modelį veikiantis variklis, vykdantis agento ciklą. Ši **Microsoft Copilot vykdymo aplinka (peržiūra)** vykdymo metu nusprendžia, koks bus kitas veiksmas, iškviečia įrankius, taiko įgūdžius, dirba su failais smėlio dėžėje ir deleguoja užduotis poagentams. Šį ciklą ir smėlio dėžę valdo Microsoft; jūs pateikiate žinias, įgūdžius ir įrankius.

**Foundry aplinkoje (viešai peržiūrai skirta versija)**, paskelbta 2026 m. spalio 28 d.; ši vykdymo aplinka yra pasirenkama raginimo agentų parinktis. Jūsų išteklius lieka raginimo agentu, o jį ir toliau iškviečiate per Responses API. Pasirinkus šią vykdymo aplinką, agentas netampa prieglobos agentu.

Pridedami integruoti failų sistemos, apvalkalo, žiniatinklio duomenų gavimo ir poagentų įrankiai, taip pat palaikomi MCP įrankiai ir pakartotinai naudojami įgūdžiai, supakuoti į aplankus su `SKILL.md`. Kiekvienam pokalbiui sukuriama atskira smėlio dėžės darbo sritis. Susiekite šią idėją su [12 pamokos konteksto inžinerija](../12-context-engineering/README.md): įgūdžiai suteikia agentui pakartotinai naudojamas procedūras ir jo darbui reikalingą papildomą kontekstą.

**Copilot Studio aplinkoje (peržiūra)**, ši vykdymo aplinka yra alternatyva standartinei vykdymo aplinkai. Aprašykite agentą natūralia kalba, užuot kūrę aiškias pokalbio temas. Įgūdžiai pakeičia raginimo įrankius, kabliai pakeičia temas, o kodo interpretatorius jau yra integruotas. Atmintis (peržiūra) prideda ankstesnių sąveikų kontekstą; apie pagrindines atminties sąvokas skaitykite [13 pamokoje](../13-agent-memory/README.md) . Už šių agentų kūrimą, testavimą, vertinimą ir naudojimą gali būti skaičiuojami Copilot kreditai pagal naudojimą.

Prieš rinkdamiesi patikrinkite peržiūros versijos apribojimus. Foundry aplinkoje vykdymo aplinką galite pasirinkti tik kurdami agentą; esamo agento perjungti negalima, o savo modelio naudoti nepalaikoma. Copilot Studio aplinkoje ją taip pat pasirenkate kurdami agentą, tačiau dabartinėje dokumentacijoje palaikomas perėjimas nuo agento su standartine vykdymo aplinka prie agento, naudojančio šią vykdymo aplinką; grįžimas atgal nepalaikomas. Nemanykite, kad perkėlimo parinktys abiejose platformose yra vienodos. Microsoft nerekomenduoja Foundry vykdymo aplinkos peržiūros versijos gamybinėms apkrovoms.

### Ką turėčiau pasirinkti?

> K: Mano agentas naudojamas Teams arba Outlook, ir noriu, kad viską valdytų Microsoft.
>
> A: Rinkitės deklaratyvųjį agentą, naudojantį Microsoft 365 Copilot variklį.

> K: Noriu Azure aplinkoje kuo greičiau sukurti valdomą agentą.
>
> A: Pradėkite nuo Foundry raginimo agento.

> K: Mano raginimo agentui reikia atlikti kelių veiksmų darbą su failais, įrankiais ir įgūdžiais, o peržiūros versija man tinka.
>
> A: Apsvarstykite raginimo agentą su Microsoft Copilot vykdymo aplinka (peržiūra).

> K: Man reikia savo sistemos, būsenos, tarpinės programinės įrangos arba kelių agentų orkestravimo.
>
> A: Rinkitės Foundry prieglobos agentą.

> K: Man reikia savo modelių ir orkestravimo, bet naudotojai sąveikauja su agentu per Microsoft 365 Copilot.
>
> A: Rinkitės pasirinktinio variklio agentą.

Nykščio taisyklė: **Norite, kad „smegenis“ valdytų Microsoft? Rinkitės deklaratyvųjį arba raginimo agentą. Norite patys valdyti „smegenis“? Rinkitės pasirinktinio variklio arba prieglobos agentą.** Čia „smegenys“ reiškia orkestravimą, o ne vien modelio pasirinkimą.

### Žinių patikrinimas

**1. Ar Microsoft Copilot vykdymo aplinka yra naujas agento tipas?**

<details>
<summary>Atsakymas</summary>

Ne. Tai vykdymo aplinkos pasirinkimas; Foundry raginimo agentas ir lieka raginimo agentu.
</details>

**2. Kurio tipo Foundry agentas diegia Microsoft Agent Framework kodą?**

<details>
<summary>Atsakymas</summary>

Prieglobos agentas.
</details>

**3. Kurio tipo Microsoft 365 agentas naudoja paties Copilot orkestratorių?**

<details>
<summary>Atsakymas</summary>

Deklaratyvusis agentas.
</details>

## Ar galiu tiesiogiai integruoti esamus Azure ekosistemos įrankius, ar man reikia atskirų sprendimų?

Taip, esamus Azure ekosistemos įrankius galite tiesiogiai integruoti, ypač su Microsoft Foundry Agent Service, nes jis sukurtas taip, kad sklandžiai veiktų su kitomis Azure paslaugomis. Pavyzdžiui, galite integruoti Bing, Azure AI Search ir Azure Functions. Taip pat užtikrinta glaudi integracija su Microsoft Foundry.

Microsoft Agent Framework taip pat integruojasi su Azure paslaugomis per `FoundryChatClient` ir Azure tapatybę, todėl iš agento įrankių galite tiesiogiai iškviesti Azure paslaugas.

## Pavyzdiniai kodai

Norėdami naudoti Foundry bloknotą, atlikite [kurso aplinkos parengimo ir prisijungimo patikras](../00-course-setup/README.md#verify-your-setup). Atskirame Azure OpenAI bloknote modelis iškviečiamas tiesiogiai; sėkmingas jo paleidimas nepatikrina, ar turite prieigą prie Foundry projekto.

- Pratimas portale: [Sukurkite agentą Microsoft Foundry aplinkoje](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Sukurkite ir iškvieskite Foundry raginimo agentą su Copilot vykdymo aplinka (peržiūra)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Įdiekite Agent Framework prieglobos agentą](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Turite daugiau klausimų apie DI agentų sistemas?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose bei gaukite atsakymus į klausimus apie DI agentus.

## Nuorodos

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot deklaratyviųjų ir pasirinktinio variklio agentų palyginimas</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service apžvalga</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Raginimo agentai Microsoft Foundry aplinkoje</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Prieglobos agento diegimas</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework prieglobos agento pavyzdys</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot vykdymo aplinkos naudojimas su raginimo agentais (peržiūra)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Pranešimas apie Microsoft Copilot vykdymo aplinką Foundry aplinkoje (2026 m. spalio 28 d.)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot vykdymo aplinka Copilot Studio aplinkoje (peržiūra)</a>

## Ankstesnė pamoka

[Įvadas į DI agentus ir agentų naudojimo atvejus](../01-intro-to-ai-agents/README.md)

## Kita pamoka

[Agentinės projektavimo šablonų supratimas](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->