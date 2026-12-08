[![Tehisintellekti agentide raamistike uurimine](../../../translated_images/et/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

# Tutvuge tehisintellekti agentide raamistikega

Tehisintellekti agentide raamistikud on tarkvaraplatvormid, mis on loodud tehisintellekti agentide loomise, juurutamise ja haldamise lihtsustamiseks. Need raamistikud pakuvad arendajatele valmiskomponente, abstraktsioone ja tööriistu, mis muudavad keerukate tehisintellektisüsteemide arendamise sujuvamaks.

Need raamistikud aitavad arendajatel keskenduda oma rakenduste ainulaadsetele aspektidele, pakkudes tehisintellekti agentide arendamise levinud probleemidele standardiseeritud lahendusi. Need parandavad tehisintellektisüsteemide loomise skaleeritavust, ligipääsetavust ja tõhusust.

## Sissejuhatus 

Selles õppetunnis käsitleme järgmist:

- Mis on tehisintellekti agentide raamistikud ja mida need võimaldavad arendajatel teha?
- Kuidas saavad meeskonnad neid kasutada oma agendi võimaluste kiireks prototüüpimiseks, korduvaks täiustamiseks ja arendamiseks?
- Mille poolest erinevad Microsofti loodud raamistikud ja tööriistad (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ja <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Kas ma saan oma olemasolevaid Azure’i ökosüsteemi tööriistu otse integreerida või vajan eraldiseisvaid lahendusi?
- Mis on Microsoft Foundry Agent Service ja kuidas see mind aitab?
- Millised Microsofti agenditüübid vastavad teie vajadustele ja kuidas muudab Microsoft Copiloti käituskiht (eelversioon) käituskeskkonda?

## Õpieesmärgid

Selle õppetunni eesmärk on aidata teil mõista järgmist:

- Tehisintellekti agentide raamistike roll tehisintellekti arendamisel.
- Kuidas kasutada tehisintellekti agentide raamistikke intelligentsete agentide loomiseks.
- Tehisintellekti agentide raamistike võimaldatavad põhivõimalused.
- Microsoft Agent Frameworki ja Microsoft Foundry Agent Service’i erinevused.
- Kuidas valida Microsofti agenditüüpe orkestreerimise ja käituskeskkonna haldaja järgi ning eristada agenditüüpi Microsoft Copiloti käituskihist (eelversioon).

## Mis on tehisintellekti agentide raamistikud ja mida need võimaldavad arendajatel teha?

Traditsioonilised tehisintellekti raamistikud aitavad teil integreerida tehisintellekti oma rakendustesse ja muuta need järgmistel viisidel paremaks:

- **Isikupärastamine**: tehisintellekt saab analüüsida kasutajate käitumist ja eelistusi, et pakkuda isikupärastatud soovitusi, sisu ja kasutuskogemusi.
Näide: voogedastusteenused, näiteks Netflix, kasutavad tehisintellekti filmide ja saadete soovitamiseks vaatamisajaloo põhjal, suurendades kasutajate kaasatust ja rahulolu.
- **Automatiseerimine ja tõhusus**: tehisintellekt saab automatiseerida korduvaid ülesandeid, muuta töövooge sujuvamaks ja parandada tegevuse tõhusust.
Näide: klienditeeninduse rakendused kasutavad levinud päringutele vastamiseks tehisintellektil põhinevaid vestlusroboteid, mis lühendavad vastamisaega ja vabastavad inimagendid keerukamate probleemide lahendamiseks.
- **Parem kasutuskogemus**: tehisintellekt saab parandada üldist kasutuskogemust, pakkudes intelligentseid funktsioone, nagu hääletuvastus, loomuliku keele töötlemine ja ennustav tekst.
Näide: virtuaalassistendid, nagu Siri ja Google Assistant, kasutavad tehisintellekti häälkäskluste mõistmiseks ja neile vastamiseks, muutes kasutajate jaoks seadmetega suhtlemise lihtsamaks.

### Kõik see kõlab ju suurepäraselt, aga miks me siis tehisintellekti agentide raamistikku vajame?

Tehisintellekti agentide raamistikud pakuvad enamat kui lihtsalt tehisintellekti raamistikud. Need on loodud intelligentsete agentide loomiseks, kes suudavad konkreetsete eesmärkide saavutamiseks suhelda kasutajate, teiste agentide ja keskkonnaga. Need agendid võivad tegutseda autonoomselt, teha otsuseid ja kohaneda muutuvate tingimustega. Vaatame mõningaid tehisintellekti agentide raamistike võimaldatavaid põhivõimalusi:

- **Agentide koostöö ja koordineerimine**: võimaldab luua mitu tehisintellekti agenti, kes saavad keerukate ülesannete lahendamiseks koos töötada, suhelda ja oma tegevust koordineerida.
- **Ülesannete automatiseerimine ja haldamine**: pakub vahendeid mitmeetapiliste töövoogude automatiseerimiseks, ülesannete delegeerimiseks ning agentide ülesannete dünaamiliseks haldamiseks.
- **Konteksti mõistmine ja kohanemine**: võimaldab agentidel mõista konteksti, kohaneda muutuvate keskkondadega ja teha otsuseid reaalajas saadud teabe põhjal.

Kokkuvõttes võimaldavad agendid teil teha rohkem, viia automatiseerimine järgmisele tasemele ning luua intelligentsemaid süsteeme, mis suudavad oma keskkonnaga kohaneda ja sellest õppida.

## Kuidas agendi võimalusi kiiresti prototüüpida, täiustada ja arendada?

See valdkond areneb kiiresti, kuid enamikul tehisintellekti agentide raamistikest on mõned ühised omadused, mis aitavad kiiresti prototüüpe luua ja neid täiustada: moodulkomponendid, koostöövahendid ja reaalajas õppimine. Vaatame neid lähemalt:

- **Kasutage modulaarseid komponente**: tehisintellekti SDK-d pakuvad valmiskomponente, näiteks tehisintellekti ja mäluühendusi, loomuliku keele või koodipluginate abil funktsioonide kutsumist, viibamalle ja muud.
- **Kasutage koostöövahendeid**: kujundage kindlate rollide ja ülesannetega agente, et saaksite koostööpõhiseid töövooge katsetada ja täiustada.
- **Õppige reaalajas**: rakendage tagasisideahelaid, kus agendid õpivad suhtlusest ja kohandavad oma käitumist dünaamiliselt.

### Kasutage modulaarseid komponente

SDK-d, näiteks Microsoft Agent Framework, pakuvad valmiskomponente, nagu tehisintellekti ühendused, tööriistade määratlused ja agentide haldus.

**Kuidas meeskonnad neid kasutada saavad**: meeskonnad saavad need komponendid kiiresti kokku panna ja luua toimiva prototüübi nullist alustamata, mis võimaldab kiiresti katsetada ja iteratiivselt täiustada.

**Kuidas see praktikas toimib**: saate kasutada valmiskomponentide loomise asemel valmisparserit, et eraldada kasutaja sisendist teavet, mälumoodulit andmete salvestamiseks ja hankimiseks ning viipade generaatorit kasutajatega suhtlemiseks.

**Näidiskood**. Vaatame näidet, kuidas kasutada Microsoft Agent Frameworki koos `FoundryChatClient`-iga, et mudel vastaks kasutaja sisendile tööriistade kutsumise abil:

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

Sellest näitest näete, kuidas kasutada valmisparserit, et eraldada kasutaja sisendist põhiteavet, näiteks lennubroneeringu päringu lähtekoht, sihtkoht ja kuupäev. See modulaarne lähenemine võimaldab teil keskenduda kõrgetasemelisele loogikale.

### Kasutage koostöövahendeid

Sellised raamistikud nagu Microsoft Agent Framework hõlbustavad mitme koos töötava agendi loomist.

**Kuidas meeskonnad neid kasutada saavad**: meeskonnad saavad luua kindlate rollide ja ülesannetega agente, et katsetada ja täiustada koostööpõhiseid töövooge ning parandada süsteemi üldist tõhusust.

**Kuidas see praktikas toimib**: saate luua agentide meeskonna, kus igal agendil on kindel ülesanne, näiteks andmete hankimine, analüüsimine või otsuste tegemine. Need agendid saavad ühise eesmärgi saavutamiseks suhelda ja teavet jagada, näiteks kasutaja päringule vastata või ülesande täita.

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

Eelmisest koodist näete, kuidas luua ülesanne, mille käigus mitu agenti teevad andmete analüüsimiseks koostööd. Iga agent täidab kindlat ülesannet ja soovitud tulemuse saavutamiseks koordineeritakse agentide tööd. Spetsialiseerunud rollidega agentide loomine aitab parandada ülesannete täitmise tõhusust ja tulemuslikkust.

### Õppige reaalajas

Täiustatud raamistikud võimaldavad mõista konteksti ja sellega reaalajas kohaneda.

**Kuidas meeskonnad neid kasutada saavad**: meeskonnad saavad rakendada tagasisideahelaid, kus agendid õpivad suhtlusest ja kohandavad oma käitumist dünaamiliselt, mis võimaldab pidevalt oma võimeid täiustada ja arendada.

**Kuidas see praktikas toimib**: agendid saavad analüüsida kasutajate tagasisidet, keskkonnaandmeid ja ülesannete tulemusi, et uuendada oma teadmistebaasi, kohandada otsustusalgoritme ja aja jooksul tulemuslikkust parandada. Selline iteratiivne õppimisprotsess võimaldab agentidel kohaneda muutuvate tingimuste ja kasutajate eelistustega, parandades süsteemi üldist tõhusust.

## Mille poolest erinevad Microsoft Agent Framework ja Microsoft Foundry Agent Service?

Nende lähenemisviiside võrdlemiseks on palju võimalusi, kuid vaatame mõningaid peamisi erinevusi nende ülesehituse, võimaluste ja kasutusjuhtude osas:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework pakub SDK-sid agentide ja mitme agendiga töövoogude loomiseks. `FoundryChatClient` ühendab teie rakenduse Foundry projekti mudelijuurutusega; see ei loo ega avalda Foundry hallatavat agenti. Kood ja tööriistad töötavad kutsuvas protsessis ning Azure’i identiteet võimaldab juurdepääsu võtmeta.

**Kasutusjuhud**: tootmiskasutuseks valmis tehisintellekti agentide loomine, kus kasutatakse tööriistu, mitmeetapilisi töövooge ja ettevõtteintegratsioone.

Siin on mõned Microsoft Agent Frameworki olulised põhikontseptsioonid:

- **Agendid**. `FoundryChatClient` on mudeliklient. `provider.as_agent()` kutsumine loob teie rakenduses Agent Frameworki agendi, millele on määratud nimi, juhised ja tööriistad. Agent saab teha järgmist:
  - **Töödelda kasutaja sõnumeid** ja koostada vastuseid, kasutades teie Foundry projekti mudelijuurutust.
  - **Kutsuda tööriistu** automaatselt vestluse konteksti põhjal.
  - **Jätkata vestlust**, kui teie rakendus kasutab uuesti sama lõime.

  Siin on koodinäide, mis näitab, kuidas agenti luua:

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

- **Tööriistad**. Raamistik toetab tööriistade määratlemist Pythoni funktsioonidena, mida agent saab automaatselt käivitada. Tööriistad registreeritakse agendi loomisel:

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

- **Mitme agendi koordineerimine**. Saate luua erineva spetsialiseerumisega agente ja nende tööd koordineerida:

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

- **Azure’i identiteedi integreerimine**. Raamistik kasutab turvaliseks võtmeta autentimiseks `AzureCliCredential` (või `DefaultAzureCredential`), nii et API-võtmeid pole vaja otse hallata.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (endine Azure AI Agent Service) on hallatav platvorm agentide loomiseks, juurutamiseks ja skaleerimiseks. See toetab viibaagente, häälepõhiseid viibaagente ja majutatud agente ning Microsoft Foundry toetatud mudeleid ja tööriistu.

Foundry pakub identiteedihaldust, skaleerimist ja jälgitavust. Agenditüübi valik määrab, kas Foundry haldab orkestreerimist või käitab teie enda agendikoodi.

Peamine Pythoni märkmik käitab agenti teie tuumas ja saadab päringuid projekti Responses API-le. Agendi käitamiseks Foundrys looge hallatav viibaagent või juurutage oma raamistiku kood majutatud agendina.

### Hallatava viibaagendi loomine

Erinevalt `provider.as_agent()`-ist salvestab `project.agents.create_version()` teie projekti versioonitud määratluse. Selles näites kasutatakse jaotise [Kursuse seadistamine](../00-course-setup/README.md) konfiguratsiooni. Näide esitab menüüassistendile samas vestluses kaks küsimust ning seejärel kustutab vestluse ja loodud versiooni.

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

### Viibaagendi loomine Microsoft Copiloti käituskihiga (eelversioon)

Käituskiht on valikuline käituskeskkond **uue viibaagendi** jaoks, mitte eraldi agenditüüp. Käivitage [käituskihi loomise ja kutsumise näidis](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) hoidla juurkaustast pärast jaotise [Kursuse seadistamine](../00-course-setup/README.md) läbimist. See kasutab projekti lõpp-punkti ja mudelijuurutust asukohas `.env`, loob kordumatu nimega viibaagendi, kutsub seda agendipõhise Responses-kliendi kaudu ning kustutab seejärel vestluse ja agendi.

Näites palutakse käituskihil luua ja lugeda fiktiivset reisikava eraldatud tööruumis. Sisseehitatud tööruumi tööriistad on vaikimisi lubatud, kuid mudelite ja tööriistade saadavus sõltub projekti regioonist ja teenusepoliitikast. Projekt vajab rolli **Foundry User** ning mudel peab toetama arutlusvõimet ja tööriistade kutsumist regioonis, kus käituskiht on toetatud. Eelversiooni funktsioonid võivad muutuda ja Microsoft ei soovita Foundry käituskihi eelversiooni tootmiskasutuseks. Käituskiht nõuab selgesõnalist vestlust ja agendipõhist lõpp-punkti; ärge asendage seda projekti taseme Responses-lõpp-punkti ega `previous_response_id`-ga.

### Majutatud agendi juurutamine

Majutatud agent käitab teie raamistiku koodi Foundrys. Erinevalt ülaltoodud viibaagendi näitest pakendab ja juurutab see lahendus rakenduse koodi ning eeldab rolli **Foundry Project Manager**, ühilduvat projekti ja mudelit ning majutatud agendi eeltingimusi, näiteks Application Insightsi. Järgige ajakohase algusest lõpuni loomise, juurutamise, kutsumise ja puhastamise töövoo jaoks [majutatud agendi kiirjuhendit](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja selle [Microsoft Agent Frameworki Responses-näidist](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic).

Olemasolev [Lesson 14 LangGraph Responsesi host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) näitab, kuidas raamistikukood saab Responses-protokolli kohalikult teenindada; see ei ole iseenesest Foundry juurutus. Tootmiskeskkonna juurutusmustrite kohta vt [Lesson 16](../16-deploying-scalable-agents/README.md).

### Põhikontseptsioonid

- **Agendi versioon**: Foundrys salvestatud mudel, juhised ja tööriistad. Agendile nime järgi viitamine võimaldab teenusel kasutada seda määratlust igal käigul.
- **Vestlus**: teenuse poolel salvestatud ajalugu, mida mõlemad kutsed jagavad. Selle ID korduskasutamine võimaldab menüüassistendil mõista, millele „see” viitab.
- **Vastus**: ühe käigu tulemus, mis võib sisaldada teksti ja tööriistade kutseid. Tekstilise vastuse saamiseks lugege `output_text`.

Teenuse elutsükli ja muudes keeltes näidete kohta vaadake [Microsoft Foundry viibaagendi kiirjuhendit](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent).

**Kasutusjuhud**: Microsoft Foundry Agent Service on loodud ettevõtterakenduste jaoks, mis vajavad turvalist, skaleeritavat ja paindlikku tehisintellekti agentide juurutamist.

## Mis vahe on neil lähenemisviisidel?
 
Kuigi need võivad tunduda kattuvat, on nende ülesehituses, võimalustes ja kasutusjuhtudes olulisi erinevusi:
 
- **Microsoft Agent Framework (MAF)**: tootmiskasutuseks valmis SDK tehisintellekti agentide loomiseks. See pakub lihtsustatud API-t agentide loomiseks, millel on tööriistade kutsumise, vestluste haldamise ja Azure’i identiteedi integreerimise võimalused.
- **Microsoft Foundry Agent Service**: Microsoft Foundry platvorm ja juurutusteenus agentide jaoks. See pakub sisseehitatud ühenduvust selliste teenustega nagu Azure OpenAI, Azure AI Search, Bing Search ja koodi käitamine.
 
Ikka pole kindel, kumba valida?

### Kasutusjuhud
 
Vaatame mõningaid levinud kasutusjuhtusid, et saaksime teid aidata:
 
> K: Arendan tootmiskasutuseks mõeldud tehisintellekti agendirakendusi ja soovin kiiresti alustada
>

>V: Microsoft Agent Framework on suurepärane valik. See pakub `FoundryChatClient` kaudu lihtsat, Pythonile omast API-t, mis võimaldab teil vaid mõne koodireaga määratleda tööriistade ja juhistega agente.

>K: Vajan ettevõttetasemel juurutust Azure’i integratsioonidega, näiteks Searchi ja koodi käitamisega

> V: Microsoft Foundry Agent Service sobib kõige paremini. See on platvormiteenus, mis pakub mitme mudeli, Azure AI Searchi, Bing Searchi ja Azure Functionsi sisseehitatud võimalusi. See muudab agentide loomise Foundry portaalis ja nende mastaapimise lihtsaks.
 
> K: Olen endiselt segaduses, anna mulle lihtsalt üks võimalus
>
> V: Alusta agentide loomisest Microsoft Agent Frameworkiga ja kasuta seejärel Microsoft Foundry Agent Service'i, kui pead need tootmiskeskkonnas juurutama ja mastaapima. Selline lähenemine võimaldab sul agendi loogikat kiiresti täiustada, säilitades samal ajal selge tee ettevõttekeskkonda juurutamiseks.
 
Võtame peamised erinevused tabelis kokku:

| Raamistik | Fookus | Põhimõisted | Kasutusjuhtumid |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Tööriistakutseid toetav lihtsustatud agendi SDK | Agendid, tööriistad, Azure Identity | Tehisintellekti agentide loomine, tööriistade kasutamine, mitmeetapilised töövood |
| Microsoft Foundry Agent Service | Paindlikud mudelid, ettevõttetasemel turve, koodi genereerimine, tööriistakutsed | Modulaarsus, koostöö, protsesside orkestreerimine | Turvaline, mastaabitav ja paindlik tehisintellekti agentide juurutamine |

## Microsofti agenditüübid lühidalt

Microsoft liigitab agendid platvormi järgi, mistõttu võib sama sõna tähistada erinevaid valikuid. Alusta ühest küsimusest: **kellele kuuluvad orkestreerimine ja käituskeskkond — Microsoftile või sulle?** Orkestreerimine tähendab otsustamist, mis juhtub järgmisena: kas kutsutakse mudel, kasutatakse tööriista või delegeeritakse töö. Käituskeskkond on keskkond, mis need toimingud ellu viib.

Käsitle seda küsimust lahus 01. õppetunnis käsitletud käitumispõhistest agenditüüpidest. Eesmärgipõhine reisiassistent võib kasutada mitut erinevat Microsofti platvormi. Siin valid, kuidas agenti luua ja käitada, mitte ei muuda selle eesmärki. Kõigepealt otsusta, kui palju agendi käitamisest pead enda hallata võtma, ja seejärel võrdle platvormivalikuid.

### Microsoft 365 Copilot

Kui su kasutajad töötavad Microsoft 365 Copilotis, vali Copiloti enda mootori laiendamise ja oma mootoriga agendi ühendamise vahel. Mõlemad lähenemisviisid võimaldavad tuua agendi sinna, kus inimesed töötavad; oluline erinevus on see, kes juhib selle mudeleid ja orkestreerimist.

| Tüüp | Mis see on | Kes seda käitab | Loo järgmiste vahenditega |
| --- | --- | --- | --- |
| Deklaratiivne agent | Lisab sinu juhised, teadmised ja toimingud Copiloti orkestreerijale ja mudelitele. Pärib Microsoft 365 turbe-, vastavus- ja vastutustundliku tehisintellekti nõuded. | Microsoft käitab mootorit Microsoft 365 keskkonnas. Eraldi agendi majutust pole vaja. | Agent Builder või Copilot Studio; toetatud pro-koodi stsenaariumide puhul on praegu soovitatav Work IQ Dev Tools. |
| Kohandatud mootoriga agent | Võimaldab valida mudeleid, orkestreerimist, teadmisi ja oskusi keerukateks, autonoomseteks või agentidevahelisteks stsenaariumideks. | Sinu valitud mootor töötab väljaspool Copiloti sisseehitatud orkestreerimist. Kohandatud lahendusi tuleb majutada väljaspool Microsoft 365 keskkonda; Copilot Studio pakub hallatud võimalust. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ära vali ainult selle põhjal, millises rakenduses agent kuvatakse. Teamsi või Outlooki kasutuskogemus ei tähenda automaatselt, et tegu on deklaratiivse agendiga. Kui vajad selle kasutuskogemuse taustal enda mudeleid ja orkestreerimist, kaalu selle asemel kohandatud mootoriga agenti. Kohandatud mootori puhul vastutad ka selle eest, et sinu lahendus vastaks turbe-, vastavus- ja vastutustundliku tehisintellekti nõuetele.

### Microsoft Foundry Agent Service

Azure'is pakub Foundry Agent Service sarnast valikut seadistamise ja koodi kirjutamise vahel. Vali viibaagent, kui vajadust kirjeldavad juhised, mudel ja tööriistad. Vali majutatud agent, kui sinu rakendus peab tagama raamistiku ja orkestreerimise.

| Tüüp | Mis see on | Kes seda käitab | Vali see, kui |
| --- | --- | --- | --- |
| Viibaagent | Mudeli, juhiste ja tööriistade versioonihaldusega konfiguratsioon, mida käivitatakse Responses API kaudu. | Foundry käitab orkestreerimist ja käituskeskkonda. | Soovid kiireimat lahendust ega taha orkestreerimiskoodi juurutada. |
| Microsoft Copiloti käitusraamistikuga viibaagent (eelversioon) | Sama viibaagendi tüüp valikulise hallatava käitusraamistikuga. | Foundry käitab käitusraamistikku ja selle eraldatud tööruumi. | Vajad toetatud mitmeetapilist tööd failide, tööriistade või oskustega ning aktsepteerid eelversiooni piiranguid. |
| Häälepõhine viibaagent | Reaalajas häälagent, mis on ühendatud Voice Live'i kaudu. | Foundry haldab hääle orkestreerimist. | Vajad kõnel põhinevat suhtlust ega taha hääle orkestreerimist ise majutada. |
| Majutatud agent | Sinu kood ja raamistik, näiteks Microsoft Agent Framework või LangGraph, mis töötab konteineris. | Sulle kuulub agendi loogika; Foundry pakub lõpp-punkti, identiteedi, mastaapimise ja jälgitavuse. | Vajad oma raamistikku, olekut, vahevara või mitme agendi orkestreerimist. See on kursuse Agent Frameworki koodi juurutustee. |

Foundry kasutamiseks ei pea sul olema salvestatud agenti. Kutsu otse Responses API-t, kui sinu rakendus edastab mudeli, juhised ja tööriistad iga päringuga. Erista seda valikut salvestatud viibaagendist: agendi määratlus asub sinu rakenduses, mitte versioonihaldusega Foundry agendiressursis.

> [!NOTE]
> Foundry deklaratiivsed töövood (eelversioon) lõpetati 1. detsembril 2026. Kasuta selle asemel koodipõhist orkestreerimist Microsoft Agent Frameworkiga. See lõpetamine ei mõjuta koodipõhist orkestreerimist majutatud agentides. Vt [töövoogude migratsioonijuhiseid](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copiloti käitusraamistik — käituskeskkond, mitte uus agenditüüp

Käitusraamistik on mudelit ümbritsev mootor, mis käitab agendi tsüklit. **Microsoft Copiloti käitusraamistik (eelversioon)** otsustab käitamise ajal, mis on järgmine samm, kutsub tööriistu, rakendab oskusi, töötab liivakastis failidega ja delegeerib ülesandeid alaagentidele. Microsoft käitab seda tsüklit ja liivakasti; sina annad teadmised, oskused ja tööriistad.

**Foundrys (avalik eelversioon)**, millest teatati 28. oktoobril 2026, on käitusraamistik viibaagentide valikuline käituskeskkond. Sinu ressurss jääb viibaagendiks ja käivitad selle endiselt Responses API kaudu. Selle käituskeskkonna valimine ei muuda sinu agenti majutatud agendiks.

See lisab sisseehitatud failisüsteemi-, shelli-, veebiandmete toomise ja alaagendi tööriistad ning toetatud MCP-tööriistad ja korduvkasutatavad oskused, mis on pakendatud kaustadena koos `SKILL.md`. Iga vestlus saab eraldi liivakastiga tööruumi. Seosta see [konteksti kujundamisega 12. õppetunnis](../12-context-engineering/README.md): oskused annavad agendile töö tegemiseks korduvkasutatavad protseduurid ja toetava konteksti.

**Copilot Studios (eelversioon)** on käitusraamistik standardse käitusraamistiku alternatiiv. Kirjelda agenti loomulikus keeles, mitte ära koosta selgesõnalisi vestlusteemasid. Oskused asendavad viiba tööriistu, hook'id asendavad teemasid ja kooditõlgendaja on sisseehitatud. Mälu (eelversioon) lisab eelmiste vestluste konteksti; tutvu [13. õppetunniga](../13-agent-memory/README.md), et saada teavet mälu aluseks olevate mõistete kohta. Nende agentide loomine, testimine, hindamine ja kasutamine võib kasutuspõhise arvelduse kaudu tarbida Copilot Creditsi.

Enne valimist kontrolli eelversiooni piiranguid. Foundrys vali käitusraamistik ainult agendi loomisel; olemasoleva agendi käitusraamistikku muuta ei saa ja oma mudeli kasutamist ei toetata. Copilot Studios valid selle samuti loomisel, kuid praegused dokumendid toetavad käitusraamistikul põhineva agendi loomist standardse käitusraamistikuga agendist; tagasiteisendust ei toetata. Ära eelda, et mõlema platvormi migratsioonivõimalused on samad. Microsoft ei soovita Foundry käitusraamistiku eelversiooni tootmiskoormuste jaoks.

### Millise peaksin valima?

> K: Minu agent töötab Teamsis või Outlookis ja tahan, et Microsoft käitaks kõike.
>
> V: Vali Microsoft 365 Copiloti mootorit kasutav deklaratiivne agent.

> K: Tahan Azure'is võimalikult kiiresti kasutusele võtta hallatud agendi.
>
> V: Alusta Foundry viibaagendiga.

> K: Minu viibaagent peab tegema mitmeetapilist tööd failide, tööriistade ja oskustega ning eelversioon sobib.
>
> V: Kaalu Microsoft Copiloti käitusraamistikuga viibaagenti (eelversioon).

> K: Mul on vaja oma raamistikku, olekut, vahevara või mitme agendi orkestreerimist.
>
> V: Vali Foundry majutatud agent.

> K: Mul on vaja oma mudeleid ja orkestreerimist, kuid kasutajad suhtlevad agendiga Microsoft 365 Copilotis.
>
> V: Vali kohandatud mootoriga agent.

Rusikareegel: **Tahad, et Microsoft juhiks aju? Deklaratiivne või viibaagent. Pead aju ise haldama? Kohandatud mootoriga või majutatud agent.** Siin tähendab „aju” orkestreerimist, mitte ainult mudeli valimist.

### Teadmiste kontroll

**1. Kas Microsoft Copiloti käitusraamistik on uus agenditüüp?**

<details>
<summary>Vastus</summary>

Ei. See on käituskeskkonna valik; Foundry viibaagent jääb viibaagendiks.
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

## Kas saan oma olemasolevad Azure'i ökosüsteemi tööriistad otse integreerida või vajan eraldiseisvaid lahendusi?

Vastus on jah: olemasolevaid Azure'i ökosüsteemi tööriistu saab otse integreerida, eriti Microsoft Foundry Agent Service'iga, mis on loodud teiste Azure'i teenustega sujuvalt töötama. Näiteks saab integreerida Bingi, Azure AI Searchi ja Azure Functionsi. Samuti on see tihedalt integreeritud Microsoft Foundryga.

Microsoft Agent Framework integreerub Azure'i teenustega samuti `FoundryChatClient` ja Azure'i identiteedi kaudu, võimaldades Azure'i teenuseid otse agendi tööriistadest kutsuda.

## Näidiskood

Foundry märkmiku puhul tee läbi [kursuse seadistus- ja sisselogimiskontrollid](../00-course-setup/README.md#verify-your-setup). Eraldi Azure OpenAI märkmik kutsub mudelit otse; selle edukas käivitamine ei kontrolli sinu Foundry projektile juurdepääsu.

- Portaali harjutus: [Loo agent Microsoft Foundrys](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Loo ja käivita Foundry viibaagent Copiloti käitusraamistikuga (eelversioon)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Juuruta majutatud Agent Frameworki agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Kas sul on AI agendiraamistike kohta veel küsimusi?

Liitu [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide küsimustele.

## Viited

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworki ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copiloti deklaratiivsete ja kohandatud mootoriga agentide võrdlus</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'i ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Viibaagendid Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Majutatud agendi juurutamine</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Frameworki majutatud agendi näidis</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copiloti käitusraamistiku kasutamine viibaagentidega (eelversioon)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copiloti käitusraamistiku teadaanne Foundrys (28. oktoober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copiloti käitusraamistik Copilot Studios (eelversioon)</a>

## Eelmine õppetund

[Tehisintellekti agentide ja nende kasutusjuhtumite tutvustus](../01-intro-to-ai-agents/README.md)

## Järgmine õppetund

[Agentse disaini mustrite mõistmine](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->