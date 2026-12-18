[![Tutvumine tehisintellekti agentide raamistikega](../../../translated_images/et/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

# Tutvumine tehisintellekti agentide raamistikega

Tehisintellekti agentide raamistikud on tarkvaraplatvormid, mille eesmärk on lihtsustada tehisintellekti agentide loomist, juurutamist ja haldamist. Need raamistikud pakuvad arendajatele valmis komponente, abstraktsioone ja tööriistu, mis muudavad keerukate tehisintellektisüsteemide arendamise sujuvamaks.

Need raamistikud aitavad arendajatel keskenduda rakenduste ainulaadsetele aspektidele, pakkudes tehisintellekti agentide arendamisel levinud probleemide lahendamiseks standardseid meetodeid. Need suurendavad tehisintellektisüsteemide loomise skaleeritavust, ligipääsetavust ja tõhusust.

## Sissejuhatus 

Selles õppetunnis käsitleme järgmist:

- Mis on tehisintellekti agentide raamistikud ja mida need võimaldavad arendajatel saavutada?
- Kuidas saavad meeskonnad nende abil kiiresti prototüüpe luua, iteratsioone teha ja agentide võimekust täiustada?
- Mille poolest erinevad Microsofti loodud raamistikud ja tööriistad (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ja <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kas saan olemasolevad Azure’i ökosüsteemi tööriistad otse integreerida või vajan eraldiseisvaid lahendusi?
- Mis on Microsoft Foundry Agent Service ja kuidas see mind aitab?
- Millised Microsofti agenditüübid vastavad teie vajadustele ning kuidas muudab Microsoft Copiloti raamistik (eelversioon) käituskeskkonda?

## Õpieesmärgid

Selle õppetunni eesmärk on aidata teil mõista järgmist:

- Tehisintellekti agentide raamistike roll tehisintellekti arendamisel.
- Kuidas kasutada tehisintellekti agentide raamistikke intelligentsete agentide loomiseks.
- Tehisintellekti agentide raamistike võimaldatavad põhivõimalused.
- Microsoft Agent Frameworki ja Microsoft Foundry Agent Service’i erinevused.
- Kuidas valida Microsofti agenditüüpe selle järgi, kes haldab orkestreerimist ja käituskeskkonda, ning kuidas eristada agenditüüpi Microsoft Copiloti raamistikust (eelversioon).

## Mis on tehisintellekti agentide raamistikud ja mida need võimaldavad arendajatel teha?

Traditsioonilised tehisintellekti raamistikud aitavad teil tehisintellekti rakendustesse integreerida ja neid järgmistel viisidel paremaks muuta:

- **Isikupärastamine**: Tehisintellekt saab analüüsida kasutajate käitumist ja eelistusi, et pakkuda isikupärastatud soovitusi, sisu ja kasutuskogemusi.
Näide: voogedastusteenused, nagu Netflix, kasutavad tehisintellekti filmide ja saadete soovitamiseks vaatamisajaloo põhjal, suurendades kasutajate kaasatust ja rahulolu.
- **Automatiseerimine ja tõhusus**: Tehisintellekt saab automatiseerida korduvaid ülesandeid, sujuvamaks muuta töövooge ja parandada tegevuse tõhusust.
Näide: klienditeeninduse rakendused kasutavad tehisintellektil põhinevaid juturoboteid levinud küsimustele vastamiseks, vähendades ooteaegu ja jättes keerukamate probleemide lahendamiseks rohkem aega inimtöötajatele.
- **Parem kasutuskogemus**: Tehisintellekt saab parandada üldist kasutuskogemust, pakkudes intelligentseid funktsioone, nagu hääletuvastus, loomuliku keele töötlemine ja ennustav tekstisisestus.
Näide: virtuaalassistendid, nagu Siri ja Google Assistant, kasutavad tehisintellekti häälkäskluste mõistmiseks ja neile vastamiseks, muutes seadmetega suhtlemise kasutajatele lihtsamaks.

### Kõik see kõlab ju hästi, aga miks meil tehisintellekti agentide raamistikku vaja on?

Tehisintellekti agentide raamistikud pakuvad enamat kui pelgalt tehisintellekti raamistikud. Nende eesmärk on võimaldada luua intelligentseid agente, mis saavad konkreetsete eesmärkide saavutamiseks suhelda kasutajate, teiste agentide ja keskkonnaga. Need agendid võivad tegutseda autonoomselt, teha otsuseid ja kohaneda muutuvate tingimustega. Vaatame mõningaid tehisintellekti agentide raamistike võimaldatavaid põhivõimalusi:

- **Agentide koostöö ja koordineerimine**: Võimaldavad luua mitu tehisintellekti agenti, kes saavad keerukate ülesannete lahendamiseks koostööd teha, suhelda ja oma tegevust koordineerida.
- **Ülesannete automatiseerimine ja haldamine**: Pakuvad mehhanisme mitmeetapiliste töövoogude automatiseerimiseks, ülesannete agentidele delegeerimiseks ja dünaamiliseks haldamiseks.
- **Konteksti mõistmine ja kohanemine**: Võimaldavad agentidel konteksti mõista, muutuvate keskkondadega kohaneda ja reaalajas teabe põhjal otsuseid teha.

Kokkuvõttes võimaldavad agendid teil rohkem ära teha, viia automatiseerimise uuele tasemele ning luua intelligentsemaid süsteeme, mis suudavad oma keskkonnast õppida ja sellega kohaneda.

## Kuidas kiiresti prototüüpe luua, iteratsioone teha ja agentide võimekust täiustada?

See valdkond areneb kiiresti, kuid enamikul tehisintellekti agentide raamistikest on ühiseid omadusi, mis aitavad teil kiiresti prototüüpe luua ja iteratsioone teha: moodulkomponendid, koostöövahendid ja reaalajas õppimine. Vaatame neid lähemalt:

- **Kasutage moodulkomponente**: Tehisintellekti SDK-d pakuvad valmis komponente, näiteks tehisintellekti- ja mälukonnektoreid, loomuliku keele või koodipluginate abil tehtavaid funktsioonikutseid, viibamalle ja muud.
- **Kasutage koostöövahendeid**: Kujundage kindlate rollide ja ülesannetega agendid, et nad saaksid koostööpõhiseid töövooge katsetada ja täiustada.
- **Õppige reaalajas**: Rakendage tagasisideahelaid, milles agendid õpivad suhtlusest ja kohandavad dünaamiliselt oma käitumist.

### Kasutage moodulkomponente

Sellised SDK-d nagu Microsoft Agent Framework pakuvad valmis komponente, näiteks tehisintellekti konnektoreid, tööriistade määratlusi ja agentide haldamist.

**Kuidas meeskonnad neid kasutada saavad**: Meeskonnad saavad need komponendid kiiresti kokku panna ja luua toimiva prototüübi nullist alustamata, mis võimaldab kiiresti katsetada ja iteratsioone teha.

**Kuidas see praktikas toimib**: Saate kasutada valmis parserit kasutaja sisendist teabe eraldamiseks, mälumoodulit andmete talletamiseks ja hankimiseks ning viibageneraatorit kasutajatega suhtlemiseks, ilma et peaksite neid komponente ise nullist looma.

**Näidiskood**. Vaatame näidet selle kohta, kuidas kasutada Microsoft Agent Frameworki koos `FoundryChatClient` et mudel vastaks tööriistakutseid kasutades kasutaja sisendile:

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

Sellest näitest näete, kuidas saate valmis parseri abil eraldada kasutaja sisendist olulist teavet, näiteks lennubroneeringu päringu lähtepunkti, sihtkoha ja kuupäeva. See modulaarne lähenemisviis võimaldab teil keskenduda üldise taseme loogikale.

### Kasutage koostöövahendeid

Sellised raamistikud nagu Microsoft Agent Framework hõlbustavad mitme koostööd tegeva agendi loomist.

**Kuidas meeskonnad neid kasutada saavad**: Meeskonnad saavad kujundada kindlate rollide ja ülesannetega agente, et nad saaksid koostööpõhiseid töövooge katsetada ja täiustada ning süsteemi üldist tõhusust parandada.

**Kuidas see praktikas toimib**: Saate luua agentide meeskonna, kus igal agendil on spetsiaalne ülesanne, näiteks andmete hankimine, analüüsimine või otsuste tegemine. Need agendid saavad suhelda ja teavet jagada, et saavutada ühine eesmärk, näiteks vastata kasutaja päringule või täita ülesanne.

**Näidiskood (Microsoft Agent Framework)**:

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

Eelnevast koodist näete, kuidas luua ülesanne, milles mitu agenti töötavad andmete analüüsimiseks koos. Iga agent täidab kindlat funktsiooni ja ülesanne viiakse täide agentide tegevuse koordineerimise abil, et saavutada soovitud tulemus. Spetsiaalsete rollidega agentide loomine võib parandada ülesannete täitmise tõhusust ja tulemuslikkust.

### Õppige reaalajas

Täiustatud raamistikud võimaldavad konteksti reaalajas mõista ja sellega kohaneda.

**Kuidas meeskonnad neid kasutada saavad**: Meeskonnad saavad rakendada tagasisideahelaid, milles agendid õpivad suhtlusest ja kohandavad dünaamiliselt oma käitumist, täiustades ja arendades pidevalt oma võimekust.

**Kuidas see praktikas toimib**: Agendid saavad analüüsida kasutajate tagasisidet, keskkonnaandmeid ja ülesannete tulemusi, et uuendada oma teadmistebaasi, kohandada otsustusalgoritme ja aja jooksul tulemuslikkust parandada. See iteratiivne õppeprotsess võimaldab agentidel kohaneda muutuvate tingimuste ja kasutajate eelistustega, parandades süsteemi üldist tõhusust.

## Mille poolest erinevad Microsoft Agent Framework ja Microsoft Foundry Agent Service?

Nende lähenemisviiside võrdlemiseks on palju võimalusi, kuid vaatame mõningaid olulisi erinevusi nende ülesehituse, võimaluste ja sihtkasutusjuhtude põhjal:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pakub SDK-sid agentide ja mitme agendiga töövoogude loomiseks. `FoundryChatClient` ühendab teie rakenduse Foundry projekti mudelijuurutusega; see ei loo ega avalda Foundry hallatavat agenti. Kood ja tööriistad töötavad kutsuvas protsessis ning Azure’i identiteet võimaldab võtmeta juurdepääsu.

**Kasutusjuhud**: Tootmiskõlblike tehisintellekti agentide loomine, mis kasutavad tööriistu, mitmeetapilisi töövooge ja ettevõtteintegratsiooni võimalusi.

Siin on mõned Microsoft Agent Frameworki olulised põhikontseptsioonid:

- **Agendid**. `FoundryChatClient` on mudeliklient. Kutse `provider.as_agent()` loob teie rakenduses Agent Frameworki agendi, millele on määratud nimi, juhised ja tööriistad. Agent saab teha järgmist:
  - **Töödelda kasutajate sõnumeid** ja koostada vastuseid, kasutades Foundry projekti mudelijuurutust.
  - **Kutsuda tööriistu** automaatselt vestluse konteksti põhjal.
  - **Jätkata vestlust** kui teie rakendus kasutab uuesti sama lõime.

  Siin on koodinäide agendi loomisest:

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

- **Tööriistad**. Raamistik toetab tööriistade määratlemist Pythoni funktsioonidena, mida agent saab automaatselt kutsuda. Tööriistad registreeritakse agendi loomisel:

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

- **Mitme agendi koordineerimine**. Saate luua eri valdkondadele spetsialiseerunud agente ja nende tööd koordineerida:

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

- **Azure’i identiteedi integreerimine**. Raamistik kasutab turvaliseks võtmeta autentimiseks `AzureCliCredential` (või `DefaultAzureCredential`) ega nõua API-võtmete otsest haldamist.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (varasema nimega Azure AI Agent Service) on hallatav platvorm agentide loomiseks, juurutamiseks ja skaleerimiseks. See toetab viibaagente, häälepõhiseid viibaagente ja hostitud agente ning Microsoft Foundry toetatud mudeleid ja tööriistu.

Foundry pakub identiteedihaldust, skaleerimist ja jälgitavust. Agenditüübi valik määrab, kas Foundry haldab orkestreerimist või käitab teie enda agendikoodi.

Peamine Pythoni märkmik käitab agenti teie tuumas ja saadab päringuid projekti Responses API-le. Agendi käitamiseks Foundrys looge hallatav viibaagent või juurutage oma raamistiku kood hostitud agendina.

### Hallatava viibaagendi loomine

Erinevalt `provider.as_agent()`, `project.agents.create_version()` salvestab see teie projekti versioonitud määratluse. Selles näites kasutatakse seadistust, mis pärineb jaotisest [Kursuse seadistamine](../00-course-setup/README.md). See esitab menüüassistendile samas vestluses kaks küsimust ning seejärel kustutab loodud vestluse ja versiooni.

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

### Viibaagendi loomine Microsoft Copiloti raamistikuga (eelversioon)

Raamistik on valikuline käituskeskkond **uue viibaagendi**, jaoks, mitte eraldi agenditüüp. Käivitage [raamistiku loomise ja käivitamise näide](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) hoidla juurkaustast pärast [Kursuse seadistamise](../00-course-setup/README.md)lõpetamist. See kasutab projekti lõpp-punkti ja mudelijuurutust asukohas `.env`, loob kordumatu nimega viibaagendi, käivitab selle agendipõhise Responses-kliendi kaudu ning kustutab seejärel vestluse ja agendi.

Näites palutakse raamistikul luua ja lugeda väljamõeldud reisikava oma eraldatud tööruumis. Sisseehitatud tööruumi tööriistad on vaikimisi lubatud, kuid mudelite ja tööriistade kättesaadavus sõltub projekti regioonist ja teenusepoliitikast. Projekt vajab rolli **Foundry kasutaja**, ning mudel peab toetama arutlemist ja tööriistakutseid piirkonnas, kus raamistikku toetatakse. Eelversiooni funktsioonid võivad muutuda ning Microsoft ei soovita Foundry raamistiku eelversiooni tootmiskeskkonnas kasutada. Raamistik nõuab selgesõnalist vestlust ja agendipõhist lõpp-punkti; ärge asendage seda projekti taseme Responses-lõpp-punktiga ega `previous_response_id`.

### Hostitud agendi juurutamine

Hostitud agent käitab teie raamistiku koodi Foundrys. Erinevalt eespool toodud viibaagendi näitest pakitakse selle lahenduse puhul rakenduse kood juurutamiseks kokku ning vaja on rolli **Foundry Project Manager** ja projektis ühilduvat/mudelit ning hostitud agendi eeltingimusi, nagu Application Insights. Järgige juhiseid [hostitud agendi kiiralustamiseks](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja selle [Microsoft Agent Frameworki Responses-näidet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) et saada ajakohane terviklik töövoog agendi loomiseks, juurutamiseks, käivitamiseks ja puhastamiseks.

Olemasolev [14. õppetunni LangGraphi Responsesi host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) näitab, kuidas raamistiku kood saab Responses-protokolli lokaalselt teenindada; sellest üksi ei piisa Foundry juurutuseks. Vt [16. õppetund](../16-deploying-scalable-agents/README.md) tootmiskeskkonna juurutusmustrite kohta.

### Põhikontseptsioonid

- **Agendi versioon**: Foundrys talletatud mudel, juhised ja tööriistad. Agendile nime järgi viitamine võimaldab teenusel kasutada seda määratlust igal voorul.
- **Vestlus**: teenusepoolne ajalugu, mida mõlemad kutsed jagavad. Selle ID taaskasutamine aitab menüüassistendil mõista, millele „see” viitab.
- **Vastus**: ühe vooru tulemus, mis võib sisaldada teksti ja tööriistakutseid. Tekstilise vastuse saamiseks lugege `output_text` välja.

Vaadake [Microsoft Foundry viibaagendi kiiralustamisjuhendit](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) teenuse elutsükli ja teiste keelte näidete kohta.

**Kasutusjuhud**: Microsoft Foundry Agent Service on mõeldud ettevõtterakendustele, mis vajavad turvalist, skaleeritavat ja paindlikku tehisintellekti agentide juurutamist.

## Mille poolest need lähenemisviisid erinevad?
 
Need võivad küll kattuda, kuid nende ülesehituses, võimalustes ja sihtkasutusjuhtudes on olulisi erinevusi:
 
- **Microsoft Agent Framework (MAF)**: on tootmiskõlblik SDK tehisintellekti agentide loomiseks. See pakub lihtsustatud API-t agentide loomiseks, mis toetavad tööriistakutseid, vestluste haldamist ja Azure’i identiteedi integreerimist.
- **Microsoft Foundry Agent Service**: on Microsoft Foundry platvorm ja juurutusteenus agentidele. See pakub sisseehitatud ühenduvust selliste teenustega nagu Azure OpenAI, Azure AI Search, Bing Search ja koodi käivitamine.
 
Kas te pole ikka veel kindel, kumma valida?

### Kasutusjuhud
 
Vaatame, kas saame teid aidata mõningate levinud kasutusjuhtude näidete abil:
 
> K: Arendan tootmiskeskkonna tehisintellekti agendirakendusi ja tahan kiiresti alustada
>

>V: Microsoft Agent Framework on suurepärane valik. See pakub lihtsat, Pythonile omast API-t, mille kaudu `FoundryChatClient` saate vaid mõne koodireaga määratleda tööriistade ja juhistega agente.

>K: Vajan ettevõttetasemel juurutust Azure’i integratsioonidega, nagu Search ja koodi käivitamine
>
> V: Microsoft Foundry Agent Service sobib kõige paremini. See on platvormiteenus, mis pakub mitme mudeli, Azure AI Searchi, Bing Searchi ja Azure Functionsi sisseehitatud võimalusi. Selle abil on lihtne luua agente Foundry portaalis ja juurutada neid suures mahus.
 
> K: Olen ikka segaduses, anna lihtsalt üks valik
>
> V: Alusta agentide loomiseks Microsoft Agent Frameworkiga ja kasuta seejärel Microsoft Foundry Agent Service'it, kui pead need tootmiskeskkonda juurutama ja skaleerima. Nii saad agendi loogikat kiiresti täiustada ning samal ajal on sul selge tee ettevõttekeskkonda juurutamiseks.
 
Võtame peamised erinevused tabelis kokku:

| Raamistik | Fookus | Põhimõisted | Kasutusjuhtumid |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Tõhus agentide SDK tööriistade kutsumise toega | Agendid, tööriistad, Azure Identity | Tehisintellekti agentide loomine, tööriistade kasutamine, mitmeetapilised töövood |
| Microsoft Foundry Agent Service | Paindlikud mudelid, ettevõtte turvalisus, koodi genereerimine, tööriistade kutsumine | Modulaarsus, koostöö, protsesside orkestreerimine | Turvaline, skaleeritav ja paindlik tehisintellekti agentide juurutamine |

## Microsofti agenditüübid lühidalt

Microsoft liigitab agente platvormi järgi, seega võib sama sõna kirjeldada erinevaid valikuid. Alusta ühe küsimusega: **kes juhib orkestreerimist ja käituskeskkonda — Microsoft või sina?** Orkestreerimine tähendab järgmise tegevuse otsustamist: mudeli kutsumine, tööriista kasutamine või töö delegeerimine. Käituskeskkond on keskkond, kus need sammud täidetakse.

Hoia see küsimus lahus 1. õppetunni käitumispõhistest agenditüüpidest. Eesmärgipõhine reisiassistent võib kasutada mitut eri Microsofti platvormi. Siin valid, kuidas agenti luua ja käitada, mitte ei muuda selle eesmärki. Otsusta esmalt, kui palju agendi käivitamisest soovid ise juhtida, ja seejärel võrdle platvormivalikuid.

### Microsoft 365 Copilot

Kui kasutajad töötavad Microsoft 365 Copilotis, vali Copiloti enda mootori laiendamise ja oma mootoriga agendi ühendamise vahel. Mõlema lähenemisega saab agendi paigutada sinna, kus inimesed töötavad; oluline erinevus on selles, kes juhib selle mudeleid ja orkestreerimist.

| Tüüp | Mis see on | Kes seda käitab | Loo järgmisega |
| --- | --- | --- | --- |
| Deklaratiivne agent | Lisab Copiloti orkestreerijale ja mudelitele sinu juhised, teadmised ja toimingud. Pärib Microsoft 365 turbe-, vastavus- ja vastutustundliku tehisintellekti nõuded. | Microsoft käitab mootorit Microsoft 365-s. Agendi jaoks pole vaja eraldi majutust. | Agent Builder või Copilot Studio; toetatud professionaalse koodiga lahenduste puhul on praegune soovitus Work IQ Dev Tools. |
| Kohandatud mootoriga agent | Võimaldab valida keerukate, autonoomsete või agentidevaheliste stsenaariumide jaoks mudelid, orkestreerimise, teadmised ja oskused. | Sinu valitud mootor töötab väljaspool Copiloti sisseehitatud orkestreerimist. Kohandatud lahendusi tuleb majutada väljaspool Microsoft 365-t; Copilot Studio pakub hallatud võimalust. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ära vali ainult selle järgi, millises rakenduses agent kuvatakse. Teamsi või Outlooki kasutuskogemus ei tähenda automaatselt, et tegu on deklaratiivse agendiga. Kui vajad selle kasutuskogemuse taga oma mudeleid ja orkestreerimist, kaalu selle asemel kohandatud mootoriga agenti. Kohandatud mootori puhul vastutad ka selle eest, et sinu lahendus vastaks turbe-, vastavus- ja vastutustundliku tehisintellekti nõuetele.

### Microsoft Foundry Agent Service

Azure'is pakub Foundry Agent Service sarnast valikut seadistamise ja koodi vahel. Vali prompt-agent, kui vajadused kirjeldavad juhiseid, mudel ja tööriistad. Vali majutatud agent, kui rakendus peab ise raamistikku ja orkestreerimist pakkuma.

| Tüüp | Mis see on | Kes seda käitab | Vali see, kui |
| --- | --- | --- | --- |
| Prompt-agent | Mudeli, juhiste ja tööriistade versioonitud konfiguratsioon, mida kutsutakse Responses API kaudu. | Foundry käitab orkestreerimist ja käituskeskkonda. | Soovid kiireimat lahendust ilma orkestreerimiskoodi juurutamata. |
| Microsoft Copilot harnessiga prompt-agent (eelvaade) | Sama prompt-agendi tüüp valikulise hallatud harness-käituskeskkonnaga. | Foundry käitab harness'i ja selle eraldatud tööruumi. | Vajad toetatud mitmeetapilist tööd failide, tööriistade või oskustega ning nõustud eelvaate piirangutega. |
| Häälepõhine prompt-agent | Reaalajas hääleagent, mis on ühendatud Voice Live'i kaudu. | Foundry haldab hääleorkestreerimist. | Vajad kõnelist suhtlust ilma hääleorkestreerimist majutamata. |
| Majutatud agent | Sinu kood ja raamistik, näiteks Microsoft Agent Framework või LangGraph, mis töötab konteineris. | Sina vastutad agendi loogika eest; Foundry pakub lõpp-punkti, identiteedi, skaleerimise ja jälgitavuse. | Vajad oma raamistikku, olekut, vahevara või mitme agendi orkestreerimist. See on juurutusviis kursuse Agent Frameworki koodi jaoks. |

Foundry kasutamine ei nõua salvestatud agenti. Kutsu Responses API-t otse, kui rakendus edastab igas päringus mudeli, juhised ja tööriistad. Erista seda salvestatud prompt-agendist: agendi määratlus asub sinu rakenduses, mitte versioonitud Foundry agendiressursis.

> [!NOTE]
> Foundry deklaratiivsed töövood (eelvaade) lõpetati 1. detsembril 2026. Kasuta selle asemel koodipõhist orkestreerimist Microsoft Agent Frameworkiga. See lõpetamine ei mõjuta koodipõhist orkestreerimist majutatud agentides. Vaata [töövoogude migreerimise juhiseid](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — käituskeskkond, mitte uus agenditüüp

Harness on mudelit ümbritsev mootor, mis käitab agendi tsüklit. **Microsoft Copilot harness (eelvaade)** otsustab käitusajal järgmise sammu, kutsub tööriistu, rakendab oskusi, töötab failidega liivakastis ja delegeerib ülesandeid alamagentidele. Microsoft käitab seda tsüklit ja liivakasti; sina pakud teadmised, oskused ja tööriistad.

**Foundrys (avalikus eelvaates)**, 28. oktoobril 2026 välja kuulutatud harness on prompt-agentide jaoks valikuline käituskeskkond. Sinu ressurss jääb prompt-agendiks ja kutsud seda endiselt Responses API kaudu. Selle käituskeskkonna valimine ei muuda sinu agenti majutatud agendiks.

See lisab sisseehitatud failisüsteemi-, shell-, veebiandmete toomise ja alamagentide tööriistad, samuti toetatud MCP-tööriistad ja korduskasutatavad oskused, mis on pakendatud kaustadena koos `SKILL.md`. [konteksti kujundamisega 12. õppetunnis](../12-context-engineering/README.md): oskused annavad agendile korduskasutatavad toimingujuhised ja tööks vajalikku lisakonteksti.

**Copilot Studios (eelvaates)**, on harness standardse harness'i alternatiiv. Vestluse teemade selgesõnalise loomise asemel kirjelda agenti loomulikus keeles. Oskused asendavad prompt-tööriistu, hook'id asendavad teemasid ja kooditõlgendaja on sisseehitatud. Mälu (eelvaatefunktsioon) lisab konteksti varasematest suhtlustest; tutvu [13. õppetunniga](../13-agent-memory/README.md) aluseks olevate mälukontseptsioonide kohta. Nende agentide loomine, testimine, hindamine ja kasutamine võib kasutuspõhise arvelduse kaudu kulutada Copilot Creditsi.

Enne valimist kontrolli eelvaate piiranguid. Foundrys vali harness ainult agendi loomisel; olemasolevat agenti ei saa ümber lülitada ja oma mudeli kasutamine pole toetatud. Copilot Studios valid samuti loomisel, kuid praeguse dokumentatsiooni järgi saab standardse harness'iga agendi muuta harness'i kasutavaks agendiks; vastupidine üleminek pole toetatud. Ära eelda, et mõlema platvormi migreerimisvõimalused on samad. Microsoft ei soovita Foundry harness'i eelvaadet tootmiskoormuste jaoks.

### Kumma peaksin valima?

> K: Minu agent asub Teamsis või Outlookis ja ma tahan, et Microsoft käitaks kõike.
>
> V: Vali Microsoft 365 Copiloti mootorit kasutav deklaratiivne agent.

> K: Tahan Azure'is võimalikult kiiresti luua hallatud agendi.
>
> V: Alusta Foundry prompt-agendist.

> K: Minu prompt-agent vajab mitmeetapilist tööd failide, tööriistade ja oskustega ning eelvaade sobib.
>
> V: Kaalu Microsoft Copilot harnessiga prompt-agent (eelvaadet).

> K: Vajan oma raamistikku, olekut, vahevara või mitme agendi orkestreerimist.
>
> V: Vali Foundry majutatud agent.

> K: Vajan oma mudeleid ja orkestreerimist, kuid kasutajad suhtlevad agendiga Microsoft 365 Copilotis.
>
> V: Vali kohandatud mootoriga agent.

Rusikareegel: **Kas soovid, et Microsoft juhiks aju? Deklaratiivne või prompt-agent. Kas pead ise aju juhtima? Kohandatud mootoriga või majutatud agent.** Siin tähendab „aju” orkestreerimist, mitte ainult mudeli valimist.

### Teadmiste kontroll

**1. Kas Microsoft Copilot harness on uus agenditüüp?**

<details>
<summary>Vastus</summary>

Ei. See on käituskeskkonna valik; Foundry prompt-agent jääb prompt-agendiks.
</details>

**2. Milline Foundry agenditüüp juurutab Microsoft Agent Frameworki koodi?**

<details>
<summary>Vastus</summary>

Majutatud agent.
</details>

**3. Milline Microsoft 365 agenditüüp kasutab Copiloti enda orkestreerijat?**

<details>
<summary>Vastus</summary>

Deklaratiivne agent.
</details>

## Kas saan olemasolevad Azure'i ökosüsteemi tööriistad otse integreerida või vajan eraldiseisvaid lahendusi?

Vastus on jah: saad olemasolevad Azure'i ökosüsteemi tööriistad otse integreerida, eriti Microsoft Foundry Agent Service'iga, kuna see on loodud teiste Azure'i teenustega sujuvalt töötama. Näiteks saad integreerida Bing Searchi, Azure AI Searchi ja Azure Functionsi. Samuti on olemas põhjalik integratsioon Microsoft Foundryga.

Microsoft Agent Framework integreerub Azure'i teenustega ka järgmise kaudu: `FoundryChatClient` ja Azure'i identiteet, mis võimaldab Azure'i teenuseid otse agendi tööriistadest kutsuda.

## Näidiskoodid

Foundry märkmiku jaoks lõpeta [kursuse seadistamine ja sisselogimise kontrollid](../00-course-setup/README.md#verify-your-setup). Eraldi Azure OpenAI märkmik kutsub mudelit otse; selle edukas käivitamine ei kontrolli sinu juurdepääsu Foundry projektile.

- Portaaliharjutus: [Loo agent Microsoft Foundrys](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Loo ja kutsu Copilot harnessiga Foundry prompt-agent (eelvaade)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Juuruta majutatud Agent Frameworki agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Kas sul on tehisintellekti agendiraamistike kohta veel küsimusi?

Liitu [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsiooniaegadel ja saada vastused oma tehisintellekti agentide küsimustele.

## Viited

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworki ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copiloti deklaratiivsete ja kohandatud mootoriga agentide võrdlus</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'i ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agendid Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Majutatud agendi juurutamine</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Frameworki majutatud agendi näidis</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot harness'i kasutamine prompt-agentidega (eelvaade)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness'i teadaanne Foundrys (28. oktoober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness Copilot Studios (eelvaade)</a>

## Eelmine õppetund

[Sissejuhatus tehisintellekti agentidesse ja agentide kasutusjuhtumitesse](../01-intro-to-ai-agents/README.md)

## Järgmine õppetund

[Agentsete disainimustrite mõistmine](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->