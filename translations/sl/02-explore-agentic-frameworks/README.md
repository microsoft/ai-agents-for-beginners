[![Raziskovanje ogrodij za agente umetne inteligence](../../../translated_images/sl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Raziščite ogrodja za agente umetne inteligence

Ogrodja za agente umetne inteligence so programske platforme, zasnovane za poenostavitev ustvarjanja, uvajanja in upravljanja agentov umetne inteligence. Razvijalcem ponujajo vnaprej pripravljene komponente, abstrakcije in orodja, ki poenostavijo razvoj kompleksnih sistemov umetne inteligence.

Ta ogrodja razvijalcem omogočajo, da se osredotočijo na posebnosti svojih aplikacij, saj ponujajo standardizirane pristope k pogostim izzivom pri razvoju agentov umetne inteligence. Povečujejo razširljivost, dostopnost in učinkovitost pri izdelavi sistemov umetne inteligence.

## Uvod 

V tej lekciji bomo obravnavali:

- Kaj so ogrodja za agente umetne inteligence in kaj omogočajo razvijalcem?
- Kako lahko ekipe z njimi hitro izdelajo prototipe, ponavljajo razvojne cikle in izboljšajo zmogljivosti svojih agentov?
- Kakšne so razlike med ogrodji in orodji, ki jih je ustvaril Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> in <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Ali lahko obstoječa orodja iz svojega ekosistema Azure neposredno vključim ali potrebujem samostojne rešitve?
- Kaj je Microsoft Foundry Agent Service in kako mi lahko pomaga?
- Katere vrste Microsoftovih agentov ustrezajo vašim potrebam in kako Microsoft Copilot harness (predogledna različica) spremeni izvajalno okolje?

## Učni cilji

Cilji te lekcije so vam pomagati razumeti:

- Vlogo ogrodij za agente umetne inteligence pri razvoju umetne inteligence.
- Kako izkoristiti ogrodja za agente umetne inteligence za izdelavo inteligentnih agentov.
- Ključne zmogljivosti, ki jih omogočajo ogrodja za agente umetne inteligence.
- Razlike med Microsoft Agent Framework in Microsoft Foundry Agent Service.
- Kako izbrati vrsto Microsoftovega agenta glede na to, kdo upravlja orkestracijo in izvajalno okolje, ter kako razlikovati vrsto agenta od Microsoft Copilot harness (predogledna različica).

## Kaj so ogrodja za agente umetne inteligence in kaj omogočajo razvijalcem?

Tradicionalna ogrodja za umetno inteligenco vam lahko pomagajo vključiti umetno inteligenco v aplikacije in jih izboljšati na naslednje načine:

- **Prilagajanje**: Umetna inteligenca lahko analizira vedenje in preference uporabnikov ter tako ponuja prilagojena priporočila, vsebino in izkušnje.
Primer: Storitve za pretakanje, kot je Netflix, uporabljajo umetno inteligenco za predlaganje filmov in oddaj na podlagi zgodovine ogledov, s čimer povečujejo dejavnost in zadovoljstvo uporabnikov.
- **Avtomatizacija in učinkovitost**: Umetna inteligenca lahko avtomatizira ponavljajoča se opravila, poenostavi poteke dela in izboljša operativno učinkovitost.
Primer: Aplikacije za podporo strankam uporabljajo klepetalne robote z umetno inteligenco za obravnavo pogostih vprašanj, s čimer skrajšajo odzivne čase in človeškim agentom omogočijo, da se posvetijo kompleksnejšim težavam.
- **Izboljšana uporabniška izkušnja**: Umetna inteligenca lahko izboljša celotno uporabniško izkušnjo z inteligentnimi funkcijami, kot so prepoznavanje govora, obdelava naravnega jezika in predvidevanje besedila.
Primer: Navidezna pomočnika, kot sta Siri in Google Assistant, uporabljata umetno inteligenco za razumevanje glasovnih ukazov in odgovarjanje nanje, zato uporabniki lažje upravljajo svoje naprave.

### Vse to se sliši odlično, kajne? Zakaj torej potrebujemo ogrodje za agente umetne inteligence?

Ogrodja za agente umetne inteligence ponujajo več kot zgolj ogrodja za umetno inteligenco. Zasnovana so tako, da omogočajo ustvarjanje inteligentnih agentov, ki lahko komunicirajo z uporabniki, drugimi agenti in okoljem, da dosežejo določene cilje. Ti agenti se lahko vedejo avtonomno, sprejemajo odločitve in se prilagajajo spreminjajočim se razmeram. Oglejmo si nekaj ključnih zmogljivosti, ki jih omogočajo ogrodja za agente umetne inteligence:

- **Sodelovanje in usklajevanje agentov**: Omogočajo ustvarjanje več agentov umetne inteligence, ki lahko sodelujejo, komunicirajo in se usklajujejo pri reševanju kompleksnih nalog.
- **Avtomatizacija in upravljanje opravil**: Zagotavljajo mehanizme za avtomatizacijo večstopenjskih potekov dela, delegiranje opravil in dinamično upravljanje opravil med agenti.
- **Kontekstualno razumevanje in prilagajanje**: Agentom omogočajo razumevanje konteksta, prilagajanje spreminjajočim se okoljem in sprejemanje odločitev na podlagi informacij v realnem času.

Če povzamemo: agenti vam omogočajo več, dvignejo avtomatizacijo na višjo raven in pomagajo ustvarjati inteligentnejše sisteme, ki se lahko prilagajajo okolju in se iz njega učijo.

## Kako hitro izdelati prototip, ponavljati razvojne cikle in izboljšati zmogljivosti agenta?

Področje se hitro razvija, vendar je večina ogrodij za agente umetne inteligence skupnih nekaj značilnosti, ki vam lahko pomagajo hitro izdelati prototipe in jih izboljševati, in sicer modularne komponente, orodja za sodelovanje in učenje v realnem času. Poglejmo si jih podrobneje:

- **Uporabljajte modularne komponente**: Kompleti za razvoj umetne inteligence ponujajo vnaprej pripravljene komponente, kot so povezovalniki za umetno inteligenco in pomnilnik, klicanje funkcij z naravnim jezikom ali kodnimi vtičniki, predloge pozivov in drugo.
- **Izkoristite orodja za sodelovanje**: Načrtujte agente z določenimi vlogami in nalogami, da lahko ekipe preizkušajo in izpopolnjujejo poteke dela za sodelovanje.
- **Učite se v realnem času**: Uvedite povratne zanke, v katerih se agenti učijo iz interakcij in dinamično prilagajajo svoje vedenje.

### Uporabljajte modularne komponente

Kompleti SDK, kot je Microsoft Agent Framework, ponujajo vnaprej pripravljene komponente, kot so povezovalniki za umetno inteligenco, definicije orodij in upravljanje agentov.

**Kako jih lahko uporabljajo ekipe**: Ekipe lahko hitro sestavijo te komponente in ustvarijo delujoč prototip, ne da bi začele od začetka, kar omogoča hitro preizkušanje in ponavljanje razvojnih ciklov.

**Kako deluje v praksi**: Uporabite lahko vnaprej pripravljen razčlenjevalnik za pridobivanje informacij iz uporabniškega vnosa, pomnilniški modul za shranjevanje in pridobivanje podatkov ter generator pozivov za interakcijo z uporabniki, ne da bi morali te komponente izdelati od začetka.

**Primer kode**. Oglejmo si primer uporabe Microsoft Agent Framework z `FoundryChatClient` da se bo model na uporabniški vnos odzval s klicanjem orodij:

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

Ta primer prikazuje, kako lahko uporabite vnaprej pripravljen razčlenjevalnik za pridobivanje ključnih informacij iz uporabniškega vnosa, kot so kraj odhoda, cilj in datum pri zahtevi za rezervacijo leta. Ta modularni pristop vam omogoča, da se osredotočite na logiko na višji ravni.

### Izkoristite orodja za sodelovanje

Ogrodja, kot je Microsoft Agent Framework, omogočajo ustvarjanje več agentov, ki lahko sodelujejo.

**Kako jih lahko uporabljajo ekipe**: Ekipe lahko načrtujejo agente z določenimi vlogami in nalogami, kar jim omogoča preizkušanje in izpopolnjevanje potekov dela za sodelovanje ter izboljšanje splošne učinkovitosti sistema.

**Kako deluje v praksi**: Ustvarite lahko ekipo agentov, v kateri ima vsak agent specializirano funkcijo, kot so pridobivanje podatkov, analiza ali odločanje. Ti agenti lahko komunicirajo in si izmenjujejo informacije, da dosežejo skupni cilj, na primer odgovorijo na uporabnikovo vprašanje ali opravijo nalogo.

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

Prejšnja koda prikazuje, kako lahko ustvarite nalogo, pri kateri več agentov sodeluje pri analizi podatkov. Vsak agent opravlja določeno funkcijo, naloga pa se izvede z usklajevanjem agentov, da dosežejo želeni rezultat. Z ustvarjanjem namenskih agentov s specializiranimi vlogami lahko izboljšate učinkovitost in zmogljivost izvajanja nalog.

### Učite se v realnem času

Napredna ogrodja omogočajo razumevanje konteksta in prilagajanje v realnem času.

**Kako jih lahko uporabljajo ekipe**: Ekipe lahko uvedejo povratne zanke, v katerih se agenti učijo iz interakcij in dinamično prilagajajo svoje vedenje, kar omogoča nenehno izboljševanje in izpopolnjevanje zmogljivosti.

**Kako deluje v praksi**: Agenti lahko analizirajo povratne informacije uporabnikov, podatke o okolju in rezultate nalog ter tako posodabljajo svojo bazo znanja, prilagajajo algoritme odločanja in sčasoma izboljšujejo zmogljivost. Ta iterativni učni proces agentom omogoča prilagajanje spreminjajočim se razmeram in preferencam uporabnikov ter povečuje splošno učinkovitost sistema.

## Kakšne so razlike med Microsoft Agent Framework in Microsoft Foundry Agent Service?

Ta pristopa lahko primerjamo na več načinov, a poglejmo si nekaj ključnih razlik v njuni zasnovi, zmogljivostih in ciljnih primerih uporabe:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ponuja komplete SDK za izdelavo agentov in potekov dela z več agenti. `FoundryChatClient` poveže vašo aplikacijo z uvedbo modela v projektu Foundry; ne ustvari ali objavi agenta, ki ga upravlja Foundry. Koda in orodja se izvajajo v procesu, ki kliče storitev, identiteta Azure pa omogoča dostop brez ključev.

**Primeri uporabe**: Izdelava agentov umetne inteligence, pripravljenih za produkcijo, z uporabo orodij, večstopenjskimi poteki dela in scenariji integracije v podjetju.

Nekaj pomembnih temeljnih konceptov okolja Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je odjemalec modela. Klic `provider.as_agent()` ustvari agenta okolja Agent Framework v vaši aplikaciji, konfiguriranega z imenom, navodili in orodji. Agent lahko:
  - **obdeluje uporabniška sporočila** in ustvarja odgovore z uporabo uvedbe modela v vašem projektu Foundry.
  - **kliče orodja** samodejno glede na kontekst pogovora.
  - **nadaljuje pogovor** ko vaša aplikacija znova uporabi isto nit.

  Tukaj je delček kode, ki prikazuje ustvarjanje agenta:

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

- **Orodja**. Ogrodje podpira definiranje orodij kot funkcij Python, ki jih agent lahko samodejno pokliče. Orodja se registrirajo ob ustvarjanju agenta:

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

- **Usklajevanje več agentov**. Ustvarite lahko več agentov z različnimi specializacijami in usklajujete njihovo delo:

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

- **Integracija z identiteto Azure**. Ogrodje uporablja `AzureCliCredential` (ali `DefaultAzureCredential`) za varno preverjanje pristnosti brez ključev, zato vam ni treba neposredno upravljati ključev API-ja.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (prej Azure AI Agent Service) je upravljana platforma za izdelavo, uvajanje in prilagajanje agentov. Podpira agente pozivov, glasovne agente pozivov in gostovane agente ter ponuja podprte modele in orodja iz okolja Microsoft Foundry.

Foundry zagotavlja upravljanje identitete, prilagajanje obsega in opazljivost. Izbira vrste agenta določa, ali Foundry upravlja orkestracijo ali pa izvaja vašo kodo agenta.

Glavni Pythonov zvezek izvaja agenta v vašem jedru in pošilja zahteve v Responses API projekta. Če želite agenta namesto tega izvajati v Foundry, ustvarite upravljanega agenta pozivov ali pa svojo kodo ogrodja uvedite kot gostovanega agenta.

### Ustvarite upravljanega agenta pozivov

Za razliko od `provider.as_agent()`, `project.agents.create_version()` v vašem projektu shrani različico definicije. Ta primer uporablja konfiguracijo iz razdelka [Nastavitev tečaja](../00-course-setup/README.md). V istem pogovoru zastavi pomočniku za izbiro jedi dve vprašanji, nato pa izbriše pogovor in ustvarjeno različico.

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

### Ustvarite agenta pozivov z okoljem Microsoft Copilot harness (predogledna različica)

Harness je izbirno izvajalno okolje za **novega agenta pozivov**, in ne druga vrsta agenta. Po dokončani [uporabite vzorec za ustvarjanje in priklic harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) iz korenske mape repozitorija po dokončani [Nastavitev tečaja](../00-course-setup/README.md). Uporabi končno točko projekta in uvedbo modela v `.env`, ustvari agenta pozivov z enoličnim imenom, ga prikliče prek odjemalca Responses, vezanega na agenta, nato pa izbriše pogovor in agenta.

Vzorec od harness zahteva, da v svojem izoliranem delovnem prostoru ustvari in prebere izmišljeni načrt potovanja. Vgrajena orodja delovnega prostora so privzeto omogočena, vendar je razpoložljivost modelov in orodij odvisna od regije projekta in pravilnikov storitve. Projekt potrebuje vlogo **Uporabnik Foundry**, model pa mora podpirati sklepanje in klicanje orodij v regiji, ki podpira harness. Funkcije v predogledni različici se lahko spremenijo, Microsoft pa ne priporoča uporabe predogledne različice Foundry harness v produkciji. Harness zahteva izrecno določen pogovor in končno točko, vezano na agenta; ne nadomestite ju s končno točko Responses na ravni projekta ali z `previous_response_id`.

### Uvedite gostovanega agenta

Gostovani agent izvaja vašo kodo ogrodja v okolju Foundry. Za razliko od zgornjega primera z agentom pozivov ta možnost zapakira in uvede kodo aplikacije ter zahteva vlogo **Upravitelj projekta Foundry** združljiv projektni/model in predpogoje za gostovane agente, kot je Application Insights. Upoštevajte navodila v [vodniku za hiter začetek uporabe gostovanih agentov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) in njegovem [vzorcu Responses za Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) za aktualen celovit potek dela za ustvarjanje, uvajanje, priklic in čiščenje.

Obstoječi [gostitelj LangGraph Responses v lekciji 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) prikazuje, kako lahko koda ogrodja lokalno podpira protokol Responses; sam po sebi pa ne pomeni uvedbe v Foundry. Glejte [lekcijo 16](../16-deploying-scalable-agents/README.md) za vzorce uvajanja v produkcijo.

### Temeljni koncepti

- **Različica agenta**: model, navodila in orodja, shranjeni v Foundry. Če se na agenta sklicujete po imenu, lahko storitev pri vsakem koraku uporabi to definicijo.
- **Pogovor**: zgodovina na strani storitve, ki si jo delita oba klica. Če znova uporabite njen ID, bo pomočnik za izbiro jedi razumel, na kaj se nanaša »to«.
- **Odgovor**: rezultat enega koraka, ki lahko vključuje besedilo in klice orodij. Preberite `output_text` za besedilni odgovor.

Glejte [vodnik za hiter začetek uporabe agenta pozivov Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) za življenjski cikel storitve in primere v drugih jezikih.

**Primeri uporabe**: Microsoft Foundry Agent Service je zasnovan za poslovne aplikacije, ki zahtevajo varno, prilagodljivo in razširljivo uvajanje agentov umetne inteligence.

## Kakšna je razlika med tema pristopoma?
 
Res je, da se pristopa delno prekrivata, vendar se razlikujeta po zasnovi, zmogljivostih in ciljnih primerih uporabe:
 
- **Microsoft Agent Framework (MAF)**: Je komplet SDK, pripravljen za produkcijo, za izdelavo agentov umetne inteligence. Ponuja poenostavljen API za ustvarjanje agentov s klicanjem orodij, upravljanjem pogovorov in integracijo z identiteto Azure.
- **Microsoft Foundry Agent Service**: Je platforma in storitev za uvajanje agentov v okolju Microsoft Foundry. Ponuja vgrajeno povezljivost s storitvami, kot so Azure OpenAI, Azure AI Search, Bing Search in izvajanje kode.
 
Še vedno niste prepričani, katerega izbrati?

### Primeri uporabe
 
Poskusimo vam pomagati z nekaj pogostimi primeri uporabe:
 
> V: Izdelujem produkcijske aplikacije z agenti umetne inteligence in želim hitro začeti.
>

>O: Microsoft Agent Framework je odlična izbira. Ponuja preprost API v slogu Python, prek `FoundryChatClient` ki vam omogoča, da z le nekaj vrsticami kode določite agente z orodji in navodili.

>V: Potrebujem uvajanje na ravni podjetja z integracijami Azure, kot sta Search in izvajanje kode.
>
> O: Microsoft Foundry Agent Service je najprimernejša izbira. To je storitev platforme, ki ponuja vgrajene zmogljivosti za več modelov, Azure AI Search, Bing Search in Azure Functions. Omogoča preprosto gradnjo agentov v portalu Foundry in njihovo uvajanje v velikem obsegu.
 
> V: Še vedno sem zmeden, povejte mi samo eno možnost
>
> O: Začnite z Microsoft Agent Framework za gradnjo agentov, nato pa uporabite Microsoft Foundry Agent Service, ko jih boste morali uvesti v produkcijo in razširiti. Ta pristop vam omogoča hitro izboljševanje logike agenta, hkrati pa zagotavlja jasno pot do uvedbe v podjetju.
 
Povzemimo ključne razlike v tabeli:

| Ogrodje | Osredotočenost | Ključni koncepti | Primeri uporabe |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Poenostavljen komplet SDK za agente s klicanjem orodij | Agenti, orodja, Azure Identity | Gradnja agentov AI, uporaba orodij, večstopenjski poteki dela |
| Microsoft Foundry Agent Service | Prilagodljivi modeli, varnost za podjetja, ustvarjanje kode, klicanje orodij | Modularnost, sodelovanje, orkestracija procesov | Varna, razširljiva in prilagodljiva uvedba agentov AI |

## Vrste Microsoftovih agentov na prvi pogled

Microsoft razvršča agente glede na platformo, zato lahko ista beseda opisuje različne možnosti. Začnite z enim vprašanjem: **kdo upravlja orkestracijo in izvajalno okolje — Microsoft ali vi?** Orkestracija pomeni odločanje o tem, kaj se zgodi naslednje: klic modela, uporaba orodja ali delegiranje dela. Izvajalno okolje je okolje, ki izvede te korake.

To vprašanje ločite od vrst agentov, ki temeljijo na vedenju, v Lekciji 01. Potovalni pomočnik, ki temelji na ciljih, bi lahko uporabljal več različnih Microsoftovih platform. Tukaj izbirate, kako ga boste zgradili in izvajali, ne pa spreminjate njegovega cilja. Najprej se odločite, kolikšen del izvajanja agenta želite upravljati sami, nato pa primerjajte možnosti platform.

### Microsoft 365 Copilot

Če vaši uporabniki uporabljajo Microsoft 365 Copilot, izberite med razširitvijo lastnega mehanizma Copilota in povezavo agenta z lastnim mehanizmom. Oba pristopa omogočata, da je agent na voljo tam, kjer ljudje delajo; ključna razlika je v tem, kdo upravlja njegove modele in orkestracijo.

| Vrsta | Kaj je to | Kdo ga izvaja | Ustvarite z |
| --- | --- | --- | --- |
| Deklarativni agent | Copilotovemu orkestratorju in modelom doda vaša navodila, znanje in dejanja. Podeduje Microsoft 365 varnostne zahteve, zahteve glede skladnosti in zahtev odgovorne uporabe umetne inteligence. | Microsoft izvaja mehanizem v okolju Microsoft 365. Dodatno gostovanje agenta ni potrebno. | Agent Builder ali Copilot Studio; Work IQ Dev Tools je trenutno priporočena možnost za podprte scenarije profesionalnega kodiranja. |
| Agent z lastnim mehanizmom | Omogoča vam izbiro modelov, orkestracije, znanja in veščin za zapletene, avtonomne scenarije ali scenarije sodelovanja med agenti. | Izbrani mehanizem se izvaja zunaj vgrajene Copilotove orkestracije. Za rešitve po meri je potrebno gostovanje zunaj okolja Microsoft 365; Copilot Studio ponuja upravljano možnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne izbirajte samo na podlagi aplikacije, v kateri se agent prikaže. Uporabniška izkušnja v aplikaciji Teams ali Outlook še ne pomeni samodejno, da gre za deklarativni agent. Če za to uporabniško izkušnjo potrebujete lastne modele in orkestracijo, raje razmislite o agentu z lastnim mehanizmom. Pri agentu z lastnim mehanizmom ste odgovorni tudi za to, da vaša rešitev izpolnjuje varnostne zahteve, zahteve glede skladnosti in zahtev odgovorne uporabe umetne inteligence.

### Microsoft Foundry Agent Service

V okolju Azure Foundry Agent Service ponuja podobno izbiro med konfiguracijo in kodo. Izberite agenta s pozivom, če vaše potrebe opredeljujejo navodila, model in orodja. Izberite gostovanega agenta, če mora vaša aplikacija zagotoviti ogrodje in orkestracijo.

| Vrsta | Kaj je to | Kdo ga izvaja | Izberite ga, kadar |
| --- | --- | --- | --- |
| Agent s pozivom | Različicena konfiguracija modela, navodil in orodij, ki se prikliče prek Responses API. | Foundry upravlja orkestracijo in izvajalno okolje. | Želite najhitrejšo pot brez uvajanja kode za orkestracijo. |
| Agent s pozivom z ogrodjem Microsoft Copilot (predogled) | Enaka vrsta agenta s pozivom, z izbirnim upravljanim izvajalnim okoljem ogrodja. | Foundry izvaja ogrodje in njegovo izolirano delovno okolje. | Potrebujete podprto večstopenjsko delo z datotekami, orodji ali veščinami in sprejemate omejitve predogleda. |
| Glasovni agent s pozivom | Glasovni agent v realnem času, povezan prek Voice Live. | Foundry upravlja glasovno orkestracijo. | Potrebujete govorne interakcije brez gostovanja glasovne orkestracije. |
| Gostovani agent | Vaša koda in ogrodje, na primer Microsoft Agent Framework ali LangGraph, ki se izvajata v vsebniku. | Vi upravljate logiko agenta; Foundry zagotavlja končno točko, identiteto, prilagajanje obsega in opazljivost. | Potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov. To je pot uvajanja za kodo Agent Framework v tem tečaju. |

Za klicanje Foundryja ni treba imeti shranjenega agenta. Responses API kličite neposredno, če vaša aplikacija ob vsaki zahtevi zagotovi model, navodila in orodja. To možnost ločite od shranjenega agenta s pozivom: definicija agenta je v vaši aplikaciji in ne v viru agenta Foundry z različicami.

> [!NOTE]
> Deklarativni poteki dela Foundry (predogled) so bili umaknjeni 1. decembra 2026. Namesto tega uporabite orkestracijo na podlagi kode z Microsoft Agent Framework. Ta umik ne vpliva na orkestracijo na podlagi kode v gostovanih agentih. Oglejte si [navodila za selitev poteka dela](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Ogrodje Microsoft Copilot — izvajalno okolje, ne nova vrsta agenta

Ogrodje je mehanizem okoli modela, ki izvaja zanko agenta. **Ogrodje Microsoft Copilot (predogled)** med izvajanjem določa naslednji korak, kliče orodja, uporablja veščine, obdeluje datoteke v peskovniku in delegira naloge podagentom. Microsoft upravlja to zanko in peskovnik; vi zagotovite znanje, veščine in orodja.

**V Foundryju (javni predogled)**, ki je bil napovedan 28. oktobra 2026, je ogrodje izbirno izvajalno okolje za agente s pozivom. Vaš vir ostane agent s pozivom, še vedno pa ga prikličete prek Responses API. Izbira tega izvajalnega okolja vašega agenta ne spremeni v gostovanega agenta.

Dodaja vgrajena orodja za datotečni sistem, lupino, pridobivanje spletnih vsebin in podagente ter podprta orodja MCP in znova uporabne veščine, zapakirane kot mape z `SKILL.md`. Vsak pogovor dobi ločeno delovno okolje v peskovniku. To povežite z [inženiringom konteksta v Lekciji 12](../12-context-engineering/README.md): veščine agentu zagotavljajo znova uporabne postopke in podporni kontekst za njegovo delo.

**V Copilot Studio (predogled)** je ogrodje alternativa standardnemu ogrodju. Agenta opišite v naravnem jeziku, namesto da bi izrecno ustvarjali teme pogovorov. Veščine nadomestijo orodja pozivov, kavlji nadomestijo teme, tolmač kode pa je vgrajen. Pomnilnik (predogled) doda kontekst iz prejšnjih interakcij; za osnovne koncepte pomnilnika si oglejte [Lekcijo 13](../13-agent-memory/README.md). Gradnja, preskušanje, vrednotenje in uporaba teh agentov lahko porabljajo Copilot Credits v okviru obračunavanja na podlagi uporabe.

Pred izbiro preverite omejitve predogleda. V Foundryju ogrodje izberete samo ob ustvarjanju agenta; obstoječega agenta ne morete preklopiti, uporaba lastnega modela pa ni podprta. V Copilot Studio prav tako izberete ob ustvarjanju, vendar trenutna dokumentacija podpira ustvarjanje agenta z ogrodjem iz agenta s standardnim ogrodjem; prehod nazaj ni podprt. Ne predpostavljajte, da imata obe platformi enake možnosti selitve. Microsoft ne priporoča uporabe predogleda ogrodja Foundry za produkcijske obremenitve.

### Katerega naj izberem?

> V: Moj agent je v aplikaciji Teams ali Outlook, Microsoft pa naj upravlja vse.
>
> O: Izberite deklarativnega agenta, ki uporablja mehanizem Microsoft 365 Copilot.

> V: Želim najhitreje vzpostaviti upravljanega agenta v okolju Azure.
>
> O: Začnite z agentom Foundry s pozivom.

> V: Moj agent s pozivom potrebuje večstopenjsko delo z datotekami, orodji in veščinami, predogled pa je v redu.
>
> O: Razmislite o agentu s pozivom in ogrodjem Microsoft Copilot (predogled).

> V: Potrebujem lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov.
>
> O: Izberite gostovanega agenta Foundry.

> V: Potrebujem lastne modele in orkestracijo, uporabniki pa do agenta dostopajo v okolju Microsoft 365 Copilot.
>
> O: Izberite agenta z lastnim mehanizmom.

Praktično pravilo: **Želite, da Microsoft upravlja možgane? Izberite deklarativnega agenta ali agenta s pozivom. Morate možgane upravljati sami? Izberite agenta z lastnim mehanizmom ali gostovanega agenta.** Tukaj »možgani« pomenijo orkestracijo, ne le izbire modela.

### Preverjanje znanja

**1. Ali je ogrodje Microsoft Copilot nova vrsta agenta?**

<details>
<summary>Odgovor</summary>

Ne. Gre za izbiro izvajalnega okolja; agent Foundry s pozivom ostane agent s pozivom.
</details>

**2. Katera vrsta agenta Foundry uvaja kodo Microsoft Agent Framework?**

<details>
<summary>Odgovor</summary>

Gostovani agent.
</details>

**3. Katera vrsta agenta Microsoft 365 uporablja Copilotov lastni orkestrator?**

<details>
<summary>Odgovor</summary>

Deklarativni agent.
</details>

## Ali lahko neposredno integriram obstoječa orodja iz ekosistema Azure ali potrebujem samostojne rešitve?

Odgovor je pritrdilen, obstoječa orodja iz ekosistema Azure lahko neposredno integrirate zlasti z Microsoft Foundry Agent Service, saj je bila storitev zasnovana za nemoteno sodelovanje z drugimi storitvami Azure. Integrirate lahko na primer Bing, Azure AI Search in Azure Functions. Na voljo je tudi tesna integracija z Microsoft Foundry.

Microsoft Agent Framework se z Azure storitvami povezuje tudi prek `FoundryChatClient` in identitete Azure, zato lahko storitve Azure kličete neposredno iz orodij svojega agenta.

## Primeri kode

Za zvezek Foundry dokončajte [nastavitev tečaja in preverjanja prijave](../00-course-setup/README.md#verify-your-setup). Ločeni zvezek Azure OpenAI neposredno pokliče model; uspešen zagon tega zvezka ne preveri dostopa do vašega projekta Foundry.

- Vaja na portalu: [Ustvarite agenta v Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Ustvarite in prikličite agenta Foundry s pozivom in ogrodjem Copilot (predogled)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Uvedite gostovanega agenta Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Imate še vprašanja o ogrodjih agentov AI?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer boste spoznali druge udeležence, se udeležili ur za vprašanja in odgovore ter dobili odgovore na vprašanja o agentih AI.

## Viri

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Primerjava deklarativnih agentov Microsoft 365 Copilot in agentov z lastnim mehanizmom</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pregled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti s pozivi v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Uvedba gostovanega agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Primer gostovanega agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Uporaba ogrodja Microsoft Copilot z agenti s pozivi (predogled)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Napoved ogrodja Microsoft Copilot v Foundryju (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Ogrodje Microsoft Copilot v Copilot Studio (predogled)</a>

## Prejšnja lekcija

[Uvod v agente AI in primere uporabe agentov](../01-intro-to-ai-agents/README.md)

## Naslednja lekcija

[Razumevanje vzorcev agentnega načrtovanja](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->