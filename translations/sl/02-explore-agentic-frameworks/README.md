[![Raziskovanje ogrodij za agente UI](../../../translated_images/sl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Raziščite ogrodja za agente UI

Ogrodja za agente UI so programske platforme, zasnovane za poenostavitev ustvarjanja, uvajanja in upravljanja agentov UI. Razvijalcem zagotavljajo vnaprej pripravljene komponente, abstrakcije in orodja, ki poenostavijo razvoj kompleksnih sistemov UI.

Ta ogrodja razvijalcem pomagajo, da se osredotočijo na edinstvene vidike svojih aplikacij, saj ponujajo standardizirane pristope k pogostim izzivom pri razvoju agentov UI. Izboljšujejo razširljivost, dostopnost in učinkovitost pri izdelavi sistemov UI.

## Uvod 

V tej lekciji bomo obravnavali:

- Kaj so ogrodja za agente UI in kaj z njimi lahko dosežejo razvijalci?
- Kako jih lahko ekipe uporabijo za hitro izdelavo prototipov, iteriranje in izboljšanje zmogljivosti svojih agentov?
- Kakšne so razlike med ogrodji in orodji, ki jih je ustvaril Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> in <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Ali lahko obstoječa orodja v svojem ekosistemu Azure neposredno integriram ali potrebujem samostojne rešitve?
- Kaj je Microsoft Foundry Agent Service in kako mi pomaga?
- Katere vrste agentov Microsoft ustrezajo vašim potrebam in kako izvajalno okolje Microsoft Copilot (predogledne različice) spremeni izvajalno okolje?

## Učni cilji

Cilji te lekcije so, da boste razumeli:

- vlogo ogrodij za agente UI pri razvoju UI;
- kako izkoristiti ogrodja za agente UI za izdelavo inteligentnih agentov;
- ključne zmogljivosti, ki jih omogočajo ogrodja za agente UI;
- razlike med Microsoft Agent Framework in Microsoft Foundry Agent Service;
- kako izbrati vrste agentov Microsoft glede na to, kdo upravlja orkestracijo in izvajalno okolje, ter kako razlikovati med vrsto agenta in izvajalnim okoljem Microsoft Copilot (predogledne različice).

## Kaj so ogrodja za agente UI in kaj z njimi lahko dosežejo razvijalci?

Tradicionalna ogrodja UI vam lahko pomagajo integrirati UI v aplikacije in jih izboljšati na naslednje načine:

- **Prilagajanje**: UI lahko analizira vedenje in preference uporabnikov ter tako zagotovi prilagojena priporočila, vsebino in izkušnje.
Primer: Storitve pretočnega predvajanja, kot je Netflix, z UI predlagajo filme in oddaje na podlagi zgodovine ogledov ter tako povečajo zavzetost in zadovoljstvo uporabnikov.
- **Avtomatizacija in učinkovitost**: UI lahko avtomatizira ponavljajoča se opravila, poenostavi poteke dela in izboljša operativno učinkovitost.
Primer: Aplikacije za storitve za stranke uporabljajo klepetalne robote z UI za obravnavo pogostih vprašanj, kar skrajša odzivne čase in človeškim agentom omogoča, da se posvetijo zahtevnejšim zadevam.
- **Izboljšana uporabniška izkušnja**: UI lahko izboljša celotno uporabniško izkušnjo z inteligentnimi funkcijami, kot so prepoznavanje glasu, obdelava naravnega jezika in predvidevanje besedila.
Primer: Navidezna pomočnika, kot sta Siri in Google Assistant, uporabljata UI za razumevanje glasovnih ukazov in odzivanje nanje, zato uporabniki lažje upravljajo svoje naprave.

### Vse to se sliši odlično, kajne? Zakaj torej potrebujemo ogrodje za agente UI?

Ogrodja za agente UI ponujajo več kot zgolj ogrodja UI. Zasnovana so tako, da omogočajo ustvarjanje inteligentnih agentov, ki lahko komunicirajo z uporabniki, drugimi agenti in okoljem ter dosegajo določene cilje. Ti agenti se lahko vedejo avtonomno, sprejemajo odločitve in se prilagajajo spreminjajočim se razmeram. Oglejmo si nekaj ključnih zmogljivosti, ki jih omogočajo ogrodja za agente UI:

- **Sodelovanje in usklajevanje agentov**: Omogočajo ustvarjanje več agentov UI, ki lahko sodelujejo, komunicirajo in se usklajujejo pri reševanju kompleksnih nalog.
- **Avtomatizacija in upravljanje opravil**: Zagotavljajo mehanizme za avtomatizacijo večstopenjskih potekov dela, delegiranje opravil in dinamično upravljanje opravil med agenti.
- **Razumevanje konteksta in prilagajanje**: Agentom omogočajo razumevanje konteksta, prilagajanje spreminjajočim se okoljem in sprejemanje odločitev na podlagi sprotnih informacij.

Če povzamemo: agenti vam omogočajo več, avtomatizacijo dvignejo na višjo raven ter pomagajo ustvarjati inteligentnejše sisteme, ki se lahko prilagajajo okolju in se iz njega učijo.

## Kako hitro izdelati prototip, iterirati in izboljšati zmogljivosti agenta?

Področje se hitro razvija, vendar je za večino ogrodij za agente UI značilnih nekaj skupnih elementov, ki vam lahko pomagajo hitro izdelati prototip in iterirati, in sicer modularne komponente, orodja za sodelovanje in sprotno učenje. Oglejmo si jih:

- **Uporabljajte modularne komponente**: Kompleti za razvoj programske opreme UI ponujajo vnaprej pripravljene komponente, kot so povezovalniki UI in pomnilnika, klicanje funkcij z naravnim jezikom ali vtičniki kode, predloge pozivov in drugo.
- **Izkoristite orodja za sodelovanje**: Oblikujte agente s posebnimi vlogami in opravili, da lahko preizkušajo in izpopolnjujejo sodelovalne poteke dela.
- **Učite se sproti**: Uvedite povratne zanke, v katerih se agenti učijo iz interakcij in dinamično prilagajajo svoje vedenje.

### Uporabljajte modularne komponente

Kompleti SDK, kot je Microsoft Agent Framework, ponujajo vnaprej pripravljene komponente, na primer povezovalnike UI, definicije orodij in upravljanje agentov.

**Kako jih lahko uporabljajo ekipe**: Ekipe lahko hitro združijo te komponente in ustvarijo delujoč prototip, ne da bi začele od začetka, kar omogoča hitro eksperimentiranje in iteriranje.

**Kako to deluje v praksi**: Uporabite lahko vnaprej pripravljen razčlenjevalnik za pridobivanje informacij iz uporabniškega vnosa, pomnilniški modul za shranjevanje in pridobivanje podatkov ter generator pozivov za interakcijo z uporabniki, ne da bi morali te komponente izdelati sami.

**Primer kode**. Oglejmo si primer, kako lahko uporabite Microsoft Agent Framework z `FoundryChatClient` da se model na uporabniški vnos odzove s klicanjem orodij:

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

Ta primer prikazuje, kako lahko z vnaprej pripravljenim razčlenjevalnikom iz uporabniškega vnosa pridobite ključne informacije, na primer kraj odhoda, cilj in datum pri zahtevi za rezervacijo leta. Ta modularni pristop vam omogoča, da se osredotočite na logiko na višji ravni.

### Izkoristite orodja za sodelovanje

Ogrodja, kot je Microsoft Agent Framework, olajšajo ustvarjanje več agentov, ki lahko sodelujejo.

**Kako jih lahko uporabljajo ekipe**: Ekipe lahko agente zasnujejo s posebnimi vlogami in opravili, tako da lahko preizkušajo in izpopolnjujejo sodelovalne poteke dela ter izboljšajo splošno učinkovitost sistema.

**Kako to deluje v praksi**: Ustvarite lahko skupino agentov, v kateri ima vsak agent specializirano funkcijo, na primer pridobivanje podatkov, analizo ali sprejemanje odločitev. Ti agenti lahko komunicirajo in si izmenjujejo informacije za dosego skupnega cilja, na primer odgovora na uporabnikovo vprašanje ali izvedbe opravila.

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

Prejšnja koda prikazuje, kako ustvariti opravilo, pri katerem več agentov sodeluje pri analizi podatkov. Vsak agent opravlja določeno funkcijo, opravilo pa se izvede z usklajevanjem agentov za dosego želenega rezultata. Z ustvarjanjem namenskih agentov s specializiranimi vlogami lahko izboljšate učinkovitost in zmogljivost izvajanja opravil.

### Učite se sproti

Napredna ogrodja omogočajo sprotno razumevanje konteksta in prilagajanje.

**Kako jih lahko uporabljajo ekipe**: Ekipe lahko uvedejo povratne zanke, v katerih se agenti učijo iz interakcij in dinamično prilagajajo svoje vedenje, kar omogoča nenehno izboljševanje in izpopolnjevanje zmogljivosti.

**Kako to deluje v praksi**: Agenti lahko analizirajo povratne informacije uporabnikov, podatke o okolju in rezultate opravil, da posodobijo svojo zbirko znanja, prilagodijo algoritme za sprejemanje odločitev in sčasoma izboljšajo učinkovitost. Ta iterativni učni proces agentom omogoča, da se prilagajajo spreminjajočim se razmeram in preferencam uporabnikov ter tako izboljšujejo splošno učinkovitost sistema.

## Kakšne so razlike med Microsoft Agent Framework in Microsoft Foundry Agent Service?

Te pristope lahko primerjamo na več načinov, mi pa si oglejmo nekaj ključnih razlik v njihovi zasnovi, zmogljivostih in ciljnih primerih uporabe:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ponuja komplete SDK za izdelavo agentov in potekov dela z več agenti. `FoundryChatClient` poveže vašo aplikacijo z uvajanjem modela v projektu Foundry; ne ustvari ali objavi agenta, ki bi ga upravljal Foundry. Koda in orodja se izvajajo v procesu, ki kliče, identiteta Azure pa omogoča dostop brez ključev.

**Primeri uporabe**: Izdelava produkcijsko pripravljenih agentov UI z uporabo orodij, večstopenjskimi poteki dela in scenariji za integracijo v podjetje.

Tukaj je nekaj pomembnih osnovnih pojmov v Microsoft Agent Framework:

- **Agenti**. `FoundryChatClient` je odjemalec modela. Klic `provider.as_agent()` v vaši aplikaciji ustvari agenta Agent Framework, ki je konfiguriran z imenom, navodili in orodji. Agent lahko:
  - **obdeluje uporabniška sporočila** in ustvarja odgovore z uporabo uvajanja modela v vašem projektu Foundry;
  - **samodejno kliče orodja** glede na kontekst pogovora;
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

- **Orodja**. Ogrodje podpira definiranje orodij kot funkcij Python, ki jih agent lahko samodejno prikliče. Orodja se registrirajo ob ustvarjanju agenta:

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

- **Integracija z identiteto Azure**. Ogrodje za varno preverjanje pristnosti brez ključev uporablja `AzureCliCredential` (ali `DefaultAzureCredential`) zato vam ni treba neposredno upravljati ključev API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (prej Azure AI Agent Service) je upravljana platforma za izdelavo, uvajanje in prilagajanje agentov. Podpira pozivne agente, pozivne agente z glasovnim vmesnikom in gostovane agente ter modele in orodja, ki jih podpira Microsoft Foundry.

Foundry zagotavlja identiteto, prilagajanje obsega in opazljivost. Izbira vrste agenta določa, ali Foundry upravlja orkestracijo ali pa se izvaja vaša lastna koda agenta.

Glavni zvezek Python zažene agenta v vašem jedru in pošilja zahteve API-ju Responses projekta. Če želite agenta namesto tega zagnati v Foundryju, ustvarite upravljanega pozivnega agenta ali uvedite kodo ogrodja kot gostovanega agenta.

### Ustvarite upravljanega pozivnega agenta

Za razliko od `provider.as_agent()`, `project.agents.create_version()` shrani različicno določeno definicijo v vaš projekt. Ta primer uporablja konfiguracijo iz [Nastavitev tečaja](../00-course-setup/README.md). Pomočniku za jedilnik zastavi dve vprašanji v istem pogovoru, nato pa izbriše pogovor in ustvarjeno različico.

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

### Ustvarite pozivnega agenta z izvajalnim okoljem Microsoft Copilot (predogledna različica)

To izvajalno okolje je neobvezno za **novega pozivnega agenta**, in ne predstavlja druge vrste agenta. Zaženite [vzorec za ustvarjanje in priklic izvajalnega okolja](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) iz korenske mape skladišča, ko dokončate [Nastavitev tečaja](../00-course-setup/README.md). Uporablja končno točko projekta in uvajanje modela v `.env`, ustvari edinstveno poimenovanega pozivnega agenta, ga prikliče prek odjemalca Responses, omejenega na agenta, nato pa izbriše pogovor in agenta.

Vzorec od izvajalnega okolja zahteva, naj ustvari in prebere izmišljeni načrt potovanja v svojem izoliranem delovnem prostoru. Vgrajena orodja delovnega prostora so privzeto omogočena, vendar je razpoložljivost modelov in orodij odvisna od regije projekta in pravilnika storitve. Projekt potrebuje vlogo **Uporabnik Foundry**, model pa mora podpirati sklepanje in klicanje orodij v regiji, ki podpira izvajalno okolje. Funkcije v predogledni različici se lahko spremenijo, Microsoft pa ne priporoča uporabe predogledne različice izvajalnega okolja Foundry v produkciji. Izvajalno okolje zahteva izrecno določen pogovor in končno točko, omejeno na agenta; ne nadomestite je s končno točko Responses na ravni projekta ali `previous_response_id`.

### Uvedite gostovanega agenta

Gostovani agent izvaja vašo kodo ogrodja v Foundryju. Za razliko od zgornjega primera pozivnega agenta ta možnost zapakira in uvede kodo aplikacije ter zahteva vlogo **Upravitelj projekta Foundry** združljiv projektni/model in predpogoje za gostovane agente, kot je Application Insights. Upoštevajte navodila v [vodniku za hitri začetek uporabe gostovanih agentov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) in njegovem [vzorcu Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) za posodobljen celovit potek ustvarjanja, uvajanja, priklica in čiščenja.

Obstoječi [gostitelj LangGraph Responses iz lekcije 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) prikazuje, kako lahko koda ogrodja lokalno podpira protokol Responses; sam po sebi pa ne pomeni uvajanja v Foundry. Glejte [lekcijo 16](../16-deploying-scalable-agents/README.md) za vzorce uvajanja v produkcijo.

### Osnovni pojmi

- **Različica agenta**: model, navodila in orodja, shranjeni v Foundryju. Če se sklicujete na agenta z njegovim imenom, lahko storitev pri vsakem koraku uporabi to definicijo.
- **Pogovor**: zgodovina na strani storitve, ki si jo delita oba klica. Če znova uporabite njen ID, bo pomočnik za jedilnik razumel, na kaj se nanaša »to«.
- **Odgovor**: rezultat enega koraka, ki lahko vključuje besedilo in klice orodij. Za besedilni odgovor preberite `output_text` za besedilni odgovor.

Glejte [vodnik za hitri začetek uporabe pozivnih agentov Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) za življenjski cikel storitve in primere v drugih jezikih.

**Primeri uporabe**: Microsoft Foundry Agent Service je zasnovan za poslovne aplikacije, ki zahtevajo varno, razširljivo in prilagodljivo uvajanje agentov UI.

## Kakšna je razlika med tema pristopoma?
 
Morda se zdi, da se prekrivata, vendar se razlikujeta v zasnovi, zmogljivostih in ciljnih primerih uporabe:
 
- **Microsoft Agent Framework (MAF)**: je produkcijsko pripravljen komplet SDK za izdelavo agentov UI. Ponuja poenostavljen API za ustvarjanje agentov s klicanjem orodij, upravljanjem pogovorov in integracijo z identiteto Azure.
- **Microsoft Foundry Agent Service**: je platforma in storitev za uvajanje agentov v Microsoft Foundry. Ponuja vgrajeno povezljivost s storitvami, kot so Azure OpenAI, Azure AI Search, Bing Search in izvajanje kode.
 
Še vedno niste prepričani, katero možnost izbrati?

### Primeri uporabe
 
Oglejmo si nekaj pogostih primerov uporabe in preverimo, ali vam lahko pomagamo:
 
> V: Izdelujem produkcijske aplikacije z agenti UI in želim hitro začeti.
>

>O: Microsoft Agent Framework je odlična izbira. Ponuja preprost, za Python značilen API prek `FoundryChatClient` ki vam omogoča, da v le nekaj vrsticah kode definirate agente z orodji in navodili.

>V: Potrebujem uvajanje na ravni podjetja z integracijami Azure, kot sta Search in izvajanje kode.
>
> O: Microsoft Foundry Agent Service je najprimernejša izbira. Gre za platformno storitev z vgrajenimi zmogljivostmi za več modelov, Azure AI Search, Bing Search in Azure Functions. Omogoča preprosto gradnjo agentov v portalu Foundry Portal in njihovo uvajanje v velikem obsegu.
 
> V: Še vedno sem zmeden, povejte mi samo eno možnost
>
> O: Začnite z Microsoft Agent Framework za gradnjo agentov, nato pa uporabite Microsoft Foundry Agent Service, ko jih boste morali uvesti in prilagoditi obsegu za produkcijsko okolje. Tako lahko hitro ponavljate in izboljšujete logiko agenta, hkrati pa imate jasno pot do uvedbe v podjetju.
 
Povzemimo ključne razlike v tabeli:

| Ogrodje | Poudarek | Osrednji koncepti | Primeri uporabe |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Poenostavljen SDK za agente s klicanjem orodij | Agenti, orodja, Azure Identity | Gradnja agentov z UI, uporaba orodij, večstopenjski poteki dela |
| Microsoft Foundry Agent Service | Prilagodljivi modeli, varnost za podjetja, ustvarjanje kode, klicanje orodij | Modularnost, sodelovanje, orkestracija procesov | Varna, prilagodljiva in prožna uvedba agentov z UI |

## Pregled vrst agentov Microsoft

Microsoft agente razvršča glede na platformo, zato lahko ista beseda opisuje različne izbire. Začnite z enim vprašanjem: **kdo upravlja orkestracijo in izvajalno okolje – Microsoft ali vi?** Orkestracija pomeni odločanje o naslednjem koraku: klic modela, uporaba orodja ali delegiranje dela. Izvajalno okolje je okolje, ki izvaja te korake.

To vprašanje ločite od vrst agentov, opredeljenih glede na njihovo vedenje, v lekciji 01. Potovalni pomočnik, usmerjen k cilju, lahko uporablja več različnih Microsoftovih platform. Tukaj izbirate, kako ga boste zgradili in zagnali, ne pa spreminjate njegovega cilja. Najprej se odločite, koliko izvajanja agenta želite upravljati sami, nato pa primerjajte možnosti platforme.

### Microsoft 365 Copilot

Če vaši uporabniki delajo v Microsoft 365 Copilot, izbirajte med razširitvijo lastnega mehanizma Copilota in povezovanjem agenta z lastnim mehanizmom. Z obema pristopoma je lahko agent na voljo tam, kjer ljudje delajo; ključna razlika je v tem, kdo upravlja njegove modele in orkestracijo.

| Vrsta | Kaj je to | Kdo ga izvaja | Orodja za gradnjo |
| --- | --- | --- | --- |
| Deklarativni agent | Copilotovemu orkestratorju in modelom doda vaša navodila, znanje in dejanja. Podeduje zahteve Microsoft 365 glede varnosti, skladnosti in odgovorne UI. | Mehanizem v Microsoft 365 izvaja Microsoft. Dodatno gostovanje agenta ni potrebno. | Agent Builder ali Copilot Studio; za podprte scenarije profesionalnega programiranja je trenutno priporočeno Work IQ Dev Tools. |
| Agent z lastnim mehanizmom | Omogoča izbiro modelov, orkestracije, znanja in veščin za zapletene, avtonomne scenarije ali scenarije agent-agent. | Izbrani mehanizem deluje zunaj vgrajene orkestracije Copilota. Rešitve po meri je treba gostiti zunaj okolja Microsoft 365; Copilot Studio ponuja upravljano možnost. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne izbirajte samo glede na aplikacijo, v kateri se prikaže agent. Izkušnja v Teams ali Outlook ne pomeni samodejno, da gre za deklarativnega agenta. Če za to izkušnjo potrebujete lastne modele in orkestracijo, razmislite o agentu z lastnim mehanizmom. Pri agentu z lastnim mehanizmom ste odgovorni tudi za to, da vaša rešitev izpolnjuje zahteve glede varnosti, skladnosti in odgovorne UI.

### Microsoft Foundry Agent Service

V Azure ponuja Foundry Agent Service podobno izbiro med konfiguracijo in kodo. Izberite agenta s pozivom, če vaše potrebe opredeljujejo navodila, model in orodja. Izberite gostujočega agenta, če mora vaša aplikacija zagotoviti ogrodje in orkestracijo.

| Vrsta | Kaj je to | Kdo ga izvaja | Izberite ga, kadar |
| --- | --- | --- | --- |
| Agent s pozivom | Različica konfiguracije modela, navodil in orodij, ki se prikliče prek Responses API. | Foundry izvaja orkestracijo in izvajalno okolje. | Želite najhitrejšo pot brez uvajanja kode za orkestracijo. |
| Agent s pozivom z izvajalnim okoljem Microsoft Copilot (predogled) | Ista vrsta agenta s pozivom, vendar z izbirnim upravljanim izvajalnim okoljem. | Foundry izvaja izvajalno okolje in njegov izolirani delovni prostor. | Potrebujete podprto večstopenjsko delo z datotekami, orodji ali veščinami in sprejemate omejitve predogleda. |
| Glasovni agent s pozivom | Glasovni agent v realnem času, povezan prek Voice Live. | Foundry upravlja glasovno orkestracijo. | Potrebujete glasovne interakcije, ne da bi gostili glasovno orkestracijo. |
| Gostujoči agent | Vaša koda in ogrodje, na primer Microsoft Agent Framework ali LangGraph, ki se izvajata v vsebniku. | Vi upravljate logiko agenta; Foundry zagotavlja končno točko, identiteto, prilagajanje obsegu in opazljivost. | Potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov. To je pot uvajanja za kodo Agent Framework v tem tečaju. |

Za klicanje Foundryja ne potrebujete shranjenega agenta. Če vaša aplikacija ob vsaki zahtevi posreduje model, navodila in orodja, neposredno pokličite Responses API. To možnost ločite od shranjenega agenta s pozivom: definicija agenta je v vaši aplikaciji, ne v različici vira agenta Foundry.

> [!NOTE]
> Deklarativni poteki dela Foundry (predogled) so bili opuščeni 1. decembra 2026. Namesto tega uporabite orkestracijo na podlagi kode z Microsoft Agent Framework. Ta opustitev ne vpliva na orkestracijo na podlagi kode v gostujočih agentih. Oglejte si [navodila za selitev potekov dela](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Izvajalno okolje Microsoft Copilot – izvajalno okolje, ne nova vrsta agenta

Izvajalno okolje je mehanizem okoli modela, ki izvaja zanko agenta. Izvajalno okolje **Microsoft Copilot (predogled)** med izvajanjem določa naslednji korak, kliče orodja, uporablja veščine, obdeluje datoteke v peskovniku in delegira opravila podagentom. Microsoft upravlja to zanko in peskovnik; vi zagotovite znanje, veščine in orodja.

**V Foundryju (javni predogled)**, je bil objavljen 28. oktobra 2026; izvajalno okolje je izbirno za agente s pozivom. Vaš vir ostane agent s pozivom, prikličete pa ga še vedno prek Responses API. Izbira tega izvajalnega okolja vašega agenta ne spremeni v gostujočega agenta.

Doda vgrajena orodja za datotečni sistem, lupino, pridobivanje vsebine iz spleta in podagente, skupaj s podprtimi orodji MCP ter ponovno uporabnimi veščinami, zapakiranimi v mape z `SKILL.md`. Vsak pogovor dobi ločen delovni prostor v peskovniku. To povežite z [inženiringom konteksta v lekciji 12](../12-context-engineering/README.md): veščine agentu zagotovijo ponovno uporabne postopke in podporni kontekst za njegovo delo.

**V Copilot Studio (predogled)**, je izvajalno okolje alternativa standardnemu izvajalnemu okolju. Agenta opišite v naravnem jeziku, namesto da ustvarjate izrecne teme pogovora. Veščine nadomestijo orodja pozivov, kavlji nadomestijo teme, tolmač kode pa je vgrajen. Pomnilnik (predogled) doda kontekst iz prejšnjih interakcij; za osnovne koncepte pomnilnika si oglejte [lekcijo 13](../13-agent-memory/README.md) . Gradnja, preizkušanje, vrednotenje in uporaba teh agentov lahko porabljajo Copilot Credits prek obračunavanja glede na uporabo.

Pred izbiro preverite omejitve predogleda. V Foundryju izvajalno okolje izberete samo ob ustvarjanju agenta; obstoječega agenta ne morete preklopiti, uporaba lastnega modela pa ni podprta. Tudi v Copilot Studio ga izberete ob ustvarjanju, vendar trenutna dokumentacija podpira ustvarjanje agenta z izvajalnim okoljem iz agenta s standardnim izvajalnim okoljem; prehod nazaj ni podprt. Ne predpostavljajte, da imata platformi enake možnosti selitve. Microsoft ne priporoča uporabe predogleda izvajalnega okolja Foundry za produkcijske obremenitve.

### Kaj naj izberem?

> V: Moj agent je v Teams ali Outlook, vse pa želim prepustiti Microsoftu.
>
> O: Izberite deklarativnega agenta, ki uporablja mehanizem Microsoft 365 Copilot.

> V: Želim najhitreje vzpostaviti upravljanega agenta v Azure.
>
> O: Začnite z agentom s pozivom v Foundryju.

> V: Moj agent s pozivom potrebuje večstopenjsko delo z datotekami, orodji in veščinami, predogled pa mi ustreza.
>
> O: Razmislite o agentu s pozivom in izvajalnim okoljem Microsoft Copilot (predogled).

> V: Potrebujem lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov.
>
> O: Izberite gostujočega agenta Foundry.

> V: Potrebujem lastne modele in orkestracijo, vendar se uporabniki z agentom srečujejo v Microsoft 365 Copilot.
>
> O: Izberite agenta z lastnim mehanizmom.

Pravilo palca: **Želite, da Microsoft upravlja možgane agenta? Deklarativni agent ali agent s pozivom. Želite možgane upravljati sami? Agent z lastnim mehanizmom ali gostujoči agent.** Tu se »možgani« nanašajo na orkestracijo, ne zgolj na izbiro modela.

### Preverjanje znanja

**1. Ali je izvajalno okolje Microsoft Copilot nova vrsta agenta?**

<details>
<summary>Odgovor</summary>

Ne. Gre za izbiro izvajalnega okolja; agent s pozivom v Foundryju ostane agent s pozivom.
</details>

**2. Katera vrsta agenta Foundry uvaja kodo Microsoft Agent Framework?**

<details>
<summary>Odgovor</summary>

Gostujoči agent.
</details>

**3. Katera vrsta agenta Microsoft 365 uporablja lastni orkestrator Copilota?**

<details>
<summary>Odgovor</summary>

Deklarativni agent.
</details>

## Ali lahko orodja iz svojega obstoječega ekosistema Azure neposredno integriram ali potrebujem samostojne rešitve?

Odgovor je pritrdilen: orodja iz obstoječega ekosistema Azure lahko neposredno integrirate, zlasti z Microsoft Foundry Agent Service, saj je zasnovan za brezhibno delovanje z drugimi storitvami Azure. Integrirate lahko na primer Bing, Azure AI Search in Azure Functions. Na voljo je tudi tesna integracija z Microsoft Foundry.

Microsoft Agent Framework se z Azureovimi storitvami integrira tudi prek `FoundryChatClient` in Azure identity, kar vam omogoča neposredno klicanje Azureovih storitev iz orodij vašega agenta.

## Vzorčna koda

Za zvezek Foundry dokončajte [nastavitev tečaja in preverjanja prijave](../00-course-setup/README.md#verify-your-setup). Ločeni zvezek Azure OpenAI neposredno pokliče model; uspešen zagon tega zvezka ne preveri dostopa do vašega projekta Foundry.

- Vaja v portalu: [Ustvarjanje agenta v Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Ustvarjanje in priklic agenta s pozivom Foundry z izvajalnim okoljem Copilot (predogled)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Uvedba gostujočega agenta Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Imate še vprašanja o ogrodjih za agente z UI?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kjer lahko spoznate druge udeležence, se udeležite ur za vprašanja in odgovore ter dobite odgovore na vprašanja o agentih z UI.

## Viri

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Primerjava deklarativnih agentov in agentov z lastnim mehanizmom v Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pregled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenti s pozivom v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Uvedba gostujočega agenta</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Vzorec gostujočega agenta Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Uporaba izvajalnega okolja Microsoft Copilot z agenti s pozivom (predogled)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Objava izvajalnega okolja Microsoft Copilot v Foundryju (28. oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Izvajalno okolje Microsoft Copilot v Copilot Studio (predogled)</a>

## Prejšnja lekcija

[Uvod v agente z UI in primere njihove uporabe](../01-intro-to-ai-agents/README.md)

## Naslednja lekcija

[Razumevanje vzorcev agentne zasnove](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->