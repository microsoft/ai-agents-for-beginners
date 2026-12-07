[![Explorarea Cadrelor pentru Agenți AI](../../../translated_images/ro/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Faceți clic pe imaginea de mai sus pentru a vizualiza videoclipul acestei lecții)_

# Explorarea Cadrelor pentru Agenți AI

Cadrele pentru agenți AI sunt platforme software concepute pentru a simplifica crearea, implementarea și gestionarea agenților AI. Aceste cadre oferă dezvoltatorilor componente pre-construite, abstracții și instrumente care eficientizează dezvoltarea sistemelor AI complexe.

Aceste cadre ajută dezvoltatorii să se concentreze pe aspectele unice ale aplicațiilor lor oferind abordări standardizate pentru provocările comune în dezvoltarea agenților AI. Ele îmbunătățesc scalabilitatea, accesibilitatea și eficiența în construirea sistemelor AI.

## Introducere

Această lecție va acoperi:

- Ce sunt cadrele pentru agenți AI și ce pot realiza dezvoltatorii cu ele?
- Cum pot echipele să le folosească pentru a prototipa rapid, itera și îmbunătăți capacitățile agentului lor?
- Care sunt diferențele dintre cadrele și instrumentele create de Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> și <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Pot integra direct instrumentele mele existente din ecosistemul Azure sau am nevoie de soluții independente?
- Ce este Microsoft Foundry Agent Service și cum mă ajută acesta?
- Ce tipuri de agenți Microsoft se potrivesc nevoilor tale și cum schimbă Microsoft Copilot harness (previzualizare) rularea?

## Obiectivele învățării

Obiectivele acestei lecții sunt să te ajute să înțelegi:

- Rolul cadrelor pentru agenți AI în dezvoltarea AI.
- Cum să valorifici cadrele pentru agenți AI pentru a construi agenți inteligenți.
- Capacitățile cheie oferite de cadrele pentru agenți AI.
- Diferențele dintre Microsoft Agent Framework și Microsoft Foundry Agent Service.
- Cum să alegi tipurile de agenți Microsoft în funcție de cine deține orchestrarea și rularea, și să distingi un tip de agent de Microsoft Copilot harness (previzualizare).

## Ce sunt cadrele pentru agenți AI și ce le permit dezvoltatorilor să facă?

Cadrele AI tradiționale te pot ajuta să integrezi AI în aplicațiile tale și să faci aceste aplicații mai bune în următoarele moduri:

- **Personalizare**: AI poate analiza comportamentul și preferințele utilizatorilor pentru a furniza recomandări, conținut și experiențe personalizate.
Exemplu: Serviciile de streaming precum Netflix folosesc AI pentru a sugera filme și emisiuni bazate pe istoricul vizionărilor, sporind angajamentul și satisfacția utilizatorilor.
- **Automatizare și Eficiență**: AI poate automatiza sarcini repetitive, eficientiza fluxurile de lucru și îmbunătăți eficiența operațională.
Exemplu: Aplicațiile de servicii pentru clienți folosesc chatboți cu AI pentru a gestiona întrebări comune, reducând timpii de răspuns și eliberând agenții umani pentru probleme mai complexe.
- **Experiență Utilizator Îmbunătățită**: AI poate îmbunătăți experiența utilizatorilor oferind funcționalități inteligente precum recunoașterea vocală, procesarea limbajului natural și text predictiv.
Exemplu: Asistenții virtuali precum Siri și Google Assistant folosesc AI pentru a înțelege și răspunde comenzilor vocale, facilitând interacțiunea utilizatorilor cu dispozitivele lor.

### Toate acestea sună grozav, așa că de ce avem nevoie de cadrul pentru agenți AI?

Cadrele pentru agenți AI reprezintă ceva mai mult decât cadrele AI obișnuite. Ele sunt concepute să permită crearea de agenți inteligenți care pot interacționa cu utilizatorii, alți agenți și mediul înconjurător pentru a atinge obiective specifice. Acești agenți pot manifesta comportament autonom, lua decizii și se pot adapta la condiții în schimbare. Să analizăm câteva capacități cheie oferite de cadrele pentru agenți AI:

- **Colaborare și Coordonare între Agenți**: Permite crearea a mai mulți agenți AI care pot lucra împreună, comunica și coordona pentru a rezolva sarcini complexe.
- **Automatizarea și Gestionarea Sarcinilor**: Oferă mecanisme pentru automatizarea fluxurilor de lucru în mai mulți pași, delegarea sarcinilor și gestionarea dinamică a sarcinilor între agenți.
- **Înțelegere Contextuală și Adaptare**: Înmânează agenților abilitatea de a înțelege contextul, a se adapta la medii în schimbare și a lua decizii bazate pe informații în timp real.

Deci, pe scurt, agenții îți permit să faci mai mult, să duci automatizarea la un nivel superior, să creezi sisteme mai inteligente care se pot adapta și învăța din mediul lor.

## Cum să prototipezi rapid, să iterezi și să îmbunătățești capacitățile agentului?

Acesta este un domeniu în continuă evoluție, dar există câteva elemente comune în majoritatea cadrelor pentru agenți AI care te pot ajuta să prototipezi și să iterezi rapid, și anume componente modulare, instrumente colaborative și învățare în timp real. Să le analizăm pe acestea:

- **Folosește Componente Modulare**: SDK-urile AI oferă componente pre-construite precum conectoare AI și de memorie, apeluri de funcții folosind limbaj natural sau plugin-uri de cod, șabloane de prompt și altele.
- **Valorifică Instrumentele Colaborative**: Proiectează agenți cu roluri și sarcini specifice, permițând testarea și rafinarea fluxurilor de lucru colaborative.
- **Învățare în Timp Real**: Implementează bucle de feedback în care agenții învață din interacțiuni și își ajustează comportamentul dinamic.

### Folosește Componente Modulare

SDK-uri precum Microsoft Agent Framework oferă componente pre-construite cum ar fi conectoare AI, definiții de instrumente și gestionarea agenților.

**Cum pot folosi echipele acestea**: Echipele pot asambla rapid aceste componente pentru a crea un prototip funcțional fără a începe de la zero, permițând experimente rapide și iterare.

**Cum funcționează în practică**: Poți folosi un parser pre-construit pentru a extrage informații din inputul utilizatorului, un modul de memorie pentru a stoca și recupera date, și un generator de prompturi pentru a interacționa cu utilizatorii, toate fără a construi aceste componente de la zero.

**Exemplu de cod**. Să vedem un exemplu de cum poți folosi Microsoft Agent Framework cu `FoundryChatClient` pentru a face modelul să răspundă la inputul utilizatorului cu apeluri către instrumente:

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

Ce poți observa din acest exemplu este cum poți valorifica un parser pre-construit pentru a extrage informații cheie din inputul utilizatorului, cum ar fi originea, destinația și data unei cereri de rezervare a unui zbor. Această abordare modulară îți permite să te concentrezi pe logica de nivel înalt.

### Valorifică Instrumentele Colaborative

Cadre precum Microsoft Agent Framework facilitează crearea mai multor agenți care pot lucra împreună.

**Cum pot folosi echipele acestea**: Echipele pot proiecta agenți cu roluri și sarcini specifice, permițând testarea și rafinarea fluxurilor de lucru colaborative și îmbunătățirea eficienței sistemului în ansamblu.

**Cum funcționează în practică**: Poți crea o echipă de agenți unde fiecare agent are o funcție specializată, cum ar fi preluarea datelor, analiza sau luarea deciziilor. Acești agenți pot comunica și partaja informații pentru a atinge un scop comun, cum ar fi răspunsul la o interogare a utilizatorului sau finalizarea unei sarcini.

**Exemplu de cod (Microsoft Agent Framework)**:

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

Ce poți vedea în codul anterior este cum poți crea o sarcină care implică mai mulți agenți care lucrează împreună pentru a analiza date. Fiecare agent execută o funcție specifică, iar sarcina este realizată prin coordonarea agenților pentru a atinge rezultatul dorit. Prin crearea de agenți dedicați cu roluri specializate, poți îmbunătăți eficiența și performanța sarcinii.

### Învățare în Timp Real

Cadrele avansate oferă capabilități pentru înțelegerea contextului și adaptarea în timp real.

**Cum pot folosi echipele acestea**: Echipele pot implementa bucle de feedback în care agenții învață din interacțiuni și își ajustează comportamentul dinamic, ducând la îmbunătățiri continue și rafinarea capacităților.

**Cum funcționează în practică**: Agenții pot analiza feedback-ul utilizatorilor, datele de mediu și rezultatele sarcinilor pentru a-și actualiza baza de cunoștințe, ajusta algoritmii de luare a deciziilor și îmbunătăți performanța în timp. Acest proces iterativ de învățare permite agenților să se adapteze la condiții în schimbare și preferințele utilizatorilor, sporind eficiența generală a sistemului.

## Care sunt diferențele dintre Microsoft Agent Framework și Microsoft Foundry Agent Service?

Există multe moduri de a compara aceste abordări, dar să vedem câteva diferențe cheie privind designul, capabilitățile și cazurile țintă de utilizare:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework oferă un SDK simplificat pentru construirea agenților AI folosind `FoundryChatClient`. Permite dezvoltatorilor să creeze agenți care valorifică modelele Azure OpenAI cu apeluri către instrumente integrate, gestionarea conversațiilor și securitate la nivel enterprise prin identitatea Azure.

**Cazuri de utilizare**: Construirea de agenți AI pregătiți pentru producție cu utilizarea de instrumente, fluxuri de lucru în mai mulți pași și scenarii de integrare enterprise.

Iată câteva concepte de bază importante ale Microsoft Agent Framework:

- **Agenți**. Un agent este creat prin `FoundryChatClient` și configurat cu un nume, instrucțiuni și instrumente. Agentul poate:
  - **Procesa mesaje de la utilizator** și genera răspunsuri folosind modelele Azure OpenAI.
  - **Apela instrumente** automat bazat pe contextul conversației.
  - **Menține starea conversației** pe parcursul mai multor interacțiuni.

  Iată un fragment de cod care arată cum se creează un agent:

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

- **Instrumente**. Cadrul suportă definirea instrumentelor ca funcții Python pe care agentul le poate invoca automat. Instrumentele sunt înregistrate la crearea agentului:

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

- **Coordonare Multi-Agent**. Poți crea mai mulți agenți cu specializări diferite și să coordonezi munca lor:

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

- **Integrarea Identității Azure**. Cadrul folosește `AzureCliCredential` (sau `DefaultAzureCredential`) pentru autentificare securizată, fără necesitatea gestionării directe a cheilor API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (fost Azure AI Agent Service) este o platformă gestionată pentru construirea, implementarea și scalarea agenților. Suportă agenți tip prompt, agenți prompt cu voce și agenți găzduiți, cu modele și instrumente suportate de Microsoft Foundry.

Foundry oferă identitate, scalare și observabilitate. Alegerea tipului de agent determină dacă Foundry gestionează orchestrarea sau rulează codul agentului tău.

Acest curs utilizează Microsoft Agent Framework împreună cu Foundry Agent Service V2. Implementează codul cadrul tău ca agent găzduit atunci când dorești găzduire gestionată de Foundry.

Statusul previzualizării depinde de capacitate. Microsoft Copilot harness (previzualizare) este un runtime opțional, nu statusul întregului serviciu.

Fragmentele SDK și conceptele de fir/run de mai jos ilustrează API-ul vechi Agent Service, nu stiva API-ului V2 Responses a cursului. Folosește documentația [prompt-agent actuală](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) pentru acel model. Exemplul mai vechi creează un agent cu un instrument definit de utilizator:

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

### Concepte de bază

Microsoft Foundry Agent Service are următoarele concepte de bază:

- **Agent**. Microsoft Foundry Agent Service se integrează cu Microsoft Foundry. În cadrul Microsoft Foundry, un agent AI acționează ca un microserviciu "inteligent" care poate fi folosit pentru a răspunde la întrebări (RAG), a efectua acțiuni sau a automatiza complet fluxuri de lucru. Acest lucru se realizează prin combinarea puterii modelelor generative AI cu instrumente care îi permit să acceseze și să interacționeze cu sursele de date din lumea reală. Iată un exemplu de agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    În acest exemplu, un agent este creat cu modelul `gpt-5-mini`, un nume `my-agent` și instrucțiuni `You are helpful agent`. Agentul este echipat cu instrumente și resurse pentru a efectua sarcini de interpretare a codului.

- **Fir și mesaje**. Firul este un alt concept important. Reprezintă o conversație sau interacțiune între un agent și un utilizator. Firele pot fi folosite pentru a urmări progresul unei conversații, a stoca informații de context și a gestiona starea interacțiunii. Iată un exemplu de fir:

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

    În codul anterior, un fir este creat. Ulterior, un mesaj este trimis în fir. Prin apelarea `create_and_process_run`, agentului i se cere să realizeze o lucrare pe fir. În final, mesajele sunt preluate și înregistrate pentru a vedea răspunsul agentului. Mesajele indică progresul conversației dintre utilizator și agent. De asemenea, este important să înțelegi că mesajele pot fi de tipuri diferite precum text, imagine sau fișier, ceea ce înseamnă că munca agentului a rezultat într-o imagine sau un răspuns text, de exemplu. Ca dezvoltator, poți folosi aceste informații pentru a procesa mai departe răspunsul sau a-l prezenta utilizatorului.

- **Se integrează cu Microsoft Agent Framework**. Microsoft Foundry Agent Service funcționează perfect cu Microsoft Agent Framework, ceea ce înseamnă că poți construi agenți folosind `FoundryChatClient` și să-i implementezi prin Agent Service pentru scenarii de producție.

**Cazuri de utilizare**: Microsoft Foundry Agent Service este conceput pentru aplicații enterprise care necesită implementare sigură, scalabilă și flexibilă a agenților AI.

## Care este diferența dintre aceste abordări?
 
Se pare că există suprapuneri, dar există diferențe cheie în design, capabilități și cazurile țintă de utilizare:
 
- **Microsoft Agent Framework (MAF)**: Este un SDK pregătit pentru producție pentru construirea agenților AI. Oferă un API simplificat pentru crearea agenților cu apeluri la instrumente, gestionarea conversațiilor și integrarea identității Azure.
- **Microsoft Foundry Agent Service**: Este o platformă și serviciu de implementare în Microsoft Foundry pentru agenți. Oferă conectivitate integrată la servicii precum Azure OpenAI, Azure AI Search, Bing Search și execuția de cod.
 
Încă nu ești sigur ce să alegi?

### Cazuri de utilizare
 
Să vedem dacă te putem ajuta parcurgând câteva cazuri comune de utilizare:
 
> Î: Construiesc aplicații AI pentru producție și vreau să încep rapid
>

> R: Microsoft Agent Framework este o alegere excelentă. Oferă un API simplu, Pythonic, prin `FoundryChatClient`, care îți permite să definești agenți cu instrumente și instrucțiuni în doar câteva linii de cod.

> Î: Am nevoie de implementare la nivel enterprise cu integrări Azure precum Search și execuția codului
>
> R: Microsoft Foundry Agent Service este cea mai potrivită alegere. Este un serviciu platformă care oferă capabilități integrate pentru mai multe modele, Azure AI Search, Bing Search și Azure Functions. Facilitează construirea agenților în Foundry Portal și implementarea lor la scară largă.
 
> Î: Sunt încă confuz, dă-mi o singură opțiune
>
> R: Începe cu Microsoft Agent Framework pentru a-ți construi agenții, apoi folosește Microsoft Foundry Agent Service când trebuie să îi implementezi și să-i scalezi în producție. Această abordare îți permite să iterezi rapid pe logica agentului având în același timp un drum clar către implementarea enterprise.
 
Să rezumăm diferențele cheie într-un tabel:

| Cadru | Focalizare | Concepte de bază | Cazuri de utilizare |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK pentru agenți simplificat cu apelarea uneltelor | Agenți, Unelte, Azure Identity | Construirea agenților AI, utilizarea uneltelor, fluxuri de lucru în mai mulți pași |
| Microsoft Foundry Agent Service | Modele flexibile, securitate enterprise, Generare de cod, Apelare unelte | Modularitate, Colaborare, Orchestrare proces | Implementare sigură, scalabilă și flexibilă a agenților AI |

## Tipuri de agenți Microsoft pe scurt

Microsoft clasifică agenții după platformă, astfel că același cuvânt poate descrie opțiuni diferite. Începe cu o întrebare: **cine deține orchestrarea și timpul de execuție — Microsoft sau tu?** Orchestrarea înseamnă a decide ce se întâmplă în continuare: să se apeleze un model, să se utilizeze o unealtă sau să se delege munca. Timpul de execuție este mediul care realizează acei pași.

Păstrează această întrebare separată de tipurile de agenți bazate pe comportament din Lecția 01. Un asistent de călătorie bazat pe obiective ar putea folosi mai multe platforme Microsoft diferite. Aici, alegi cum să-l construiești și să-l rulezi, nu schimbi obiectivul său. Decide mai întâi câtă parte din execuția agentului trebuie să deții, apoi compară opțiunile de platformă.

### Microsoft 365 Copilot

Dacă utilizatorii tăi lucrează în Microsoft 365 Copilot, alege între extinderea propriului motor al Copilot și conectarea unui agent cu motorul său propriu. Ambele abordări pot plasa un agent acolo unde lucrează oamenii; diferența importantă este cine controlează modelele și orchestrarea acestuia.

| Tip | Ce este | Cine îl rulează | Construiește cu |
| --- | --- | --- | --- |
| Agent declarativ | Adaugă instrucțiunile, cunoștințele și acțiunile tale la orchestratorul și modelele Copilot. Moștenește cerințele Microsoft 365 privind securitatea, conformitatea și AI Responsabil. | Microsoft rulează motorul în Microsoft 365. Nu este necesară găzduirea unui agent suplimentar. | Agent Builder sau Copilot Studio; Work IQ Dev Tools este recomandarea curentă pentru scenarii suportate pro-code. |
| Agent cu motor personalizat | Îți permite să alegi modelele, orchestrarea, cunoștințele și abilitățile pentru scenarii complexe, autonome sau agent-la-agent. | Motorul ales de tine rulează în afara orchestrării încorporate a Copilot. Soluțiile personalizate necesită găzduire în afara Microsoft 365; Copilot Studio oferă o opțiune gestionată. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nu alege doar după aplicația în care apare agentul. O experiență în Teams sau Outlook nu înseamnă automat un agent declarativ. Dacă ai nevoie de propriile modele și orchestrare în spatele acelei experiențe, ia în considerare un agent cu motor personalizat. Cu un motor personalizat, ești, de asemenea, responsabil să te asiguri că soluția ta respectă cerințele de securitate, conformitate și AI Responsabil.

### Microsoft Foundry Agent Service

În Azure, Foundry Agent Service oferă o alegere similară între configurare și cod. Alege un agent prompt când instrucțiunile, modelul și uneltele descriu ce ai nevoie. Alege un agent găzduit când aplicația ta trebuie să furnizeze cadrul și orchestrarea.

| Tip | Ce este | Cine îl rulează | Când îl alegi |
| --- | --- | --- | --- |
| Agent prompt | O configurație versionată a modelului, instrucțiunilor și uneltelor, invocată prin API-ul Responses. | Foundry rulează orchestrarea și timpul de execuție. | Vrei cea mai rapidă cale fără a implementa cod de orchestrare. |
| Agent prompt vocal | Un agent vocal în timp real conectat prin Voice Live. | Foundry gestionează orchestrarea vocală. | Ai nevoie de interacțiuni vorbite fără a găzdui orchestrarea vocală. |
| Agent găzduit | Codul și cadrul tău, cum ar fi Microsoft Agent Framework sau LangGraph, rulând într-un container. | Tu deții logica agentului; Foundry furnizează endpoint-ul, identitatea, scalabilitatea și observabilitatea. | Ai nevoie de propriul cadru, stare, middleware sau orchestrare multi-agent. Aceasta este calea de implementare pentru codul Agent Framework din curs. |

Apelarea Foundry nu necesită un agent salvat. Apelează API-ul Responses direct dacă aplicația ta furnizează modelul, instrucțiunile și uneltele la fiecare cerere. Păstrează această opțiune distinctă de un agent prompt salvat: definiția agentului trăiește în aplicația ta, nu într-o resursă agent Foundry versionată.

> [!NOTE]
> Fluxurile declarative Foundry (previzualizare) au fost retrase pe 1 decembrie 2026. Folosește orchestrarea bazată pe cod cu Microsoft Agent Framework în schimb. Această retragere nu afectează orchestrarea bazată pe cod în agenții găzduiți. Vezi [ghidul de migrare a fluxurilor](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — un runtime, nu un nou tip de agent

Un harness este motorul din jurul modelului care rulează bucla agentului. **Microsoft Copilot harness (previzualizare)** decide pasul următor la runtime, apelează unelte, aplică abilități, lucrează cu fișiere într-un sandbox și delegă sarcini subagenților. Microsoft rulează acea buclă și sandbox-ul; tu furnizezi cunoștințele, abilitățile și uneltele.

**În Foundry (previzualizare publică)**, anunțată pe 28 octombrie 2026, harness-ul este un runtime opțional pentru agenții prompt. Resursa ta rămâne un agent prompt și îl invoci în continuare prin API-ul Responses. Selectarea acestui runtime nu transformă agentul tău într-un agent găzduit.

Adaugă unelte integrate de sistem de fișiere, shell, web-fetch și subagenți, alături de uneltele MCP suportate și abilitățile reutilizabile ambalate ca foldere cu `SKILL.md`. Fiecare conversație primește un spațiu de lucru sandbox separat. Leagă această idee de [ingineria contextului în Lecția 12](../12-context-engineering/README.md): abilitățile oferă agentului proceduri reutilizabile și context de susținere pentru munca sa.

**În Copilot Studio (previzualizare)**, harness-ul este o alternativă la harness-ul standard. Descrie agentul în limbaj natural în loc să scrii topicuri explicite de conversație. Abilitățile înlocuiesc uneltele prompt, hook-urile înlocuiesc topicurile, iar interpretul de cod este integrat. Memoria (previzualizare) adaugă context din interacțiuni anterioare; revizuiește [Lecția 13](../13-agent-memory/README.md) pentru conceptele de bază ale memoriei. Construirea, testarea, evaluarea și utilizarea acestor agenți poate consuma Credite Copilot prin facturare bazată pe utilizare.

Verifică limitele previzualizării înainte de a-l alege. În Foundry, selectează harness-ul doar la crearea agentului; nu poți schimba un agent existent, iar "adu-ți propriul model" nu este suportat. În Copilot Studio, alegi de asemenea la creare, dar documentația curentă suportă crearea unui agent cu harness dintr-un agent cu harness standard; transferul înapoi nu este suportat. Nu presupune că cele două platforme au opțiuni identice de migrare. Microsoft nu recomandă previzualizarea Foundry harness pentru sarcini de producție.

### Pe care ar trebui să-l aleg?

> Î: Agentul meu locuiește în Teams sau Outlook și vreau ca Microsoft să ruleze totul.
>
> R: Alege un agent declarativ folosind motorul Microsoft 365 Copilot.

> Î: Vreau agentul guvernat cel mai rapid în Azure.
>
> R: Începe cu un agent prompt Foundry.

> Î: Agentul meu prompt necesită lucru în mai mulți pași cu fișiere, unelte și abilități, iar previzualizarea este în regulă.
>
> R: Ia în considerare un agent prompt cu Microsoft Copilot harness (previzualizare).

> Î: Am nevoie de propriul cadru, stare, middleware sau orchestrare multi-agent.
>
> R: Alege un agent găzduit Foundry.

> Î: Am nevoie de propriile mele modele și orchestrare, dar utilizatorii întâlnesc agentul în Microsoft 365 Copilot.
>
> R: Alege un agent cu motor personalizat.

Regula de bază: **Vrei ca Microsoft să ruleze „creierul”? Agent declarativ sau prompt. Trebuie să deții „creierul”? Motor personalizat sau agent găzduit.** Aici, „creier” înseamnă orchestrare, nu doar selecția modelului.

### Verificare cunoștințe

**1. Este Microsoft Copilot harness un nou tip de agent?**

<details>
<summary>Răspuns</summary>

Nu. Este o alegere de runtime; un agent prompt Foundry rămâne un agent prompt.
</details>

**2. Care tip de agent Foundry implementează cod Microsoft Agent Framework?**

<details>
<summary>Răspuns</summary>

Un agent găzduit.
</details>

**3. Care tip de agent Microsoft 365 folosește propriul orchestrator al Copilot?**

<details>
<summary>Răspuns</summary>

Un agent declarativ.
</details>

## Pot integra uneltele mele existente din ecosistemul Azure direct, sau am nevoie de soluții separate?

Răspunsul este da, poți integra uneltele tale existente din ecosistemul Azure direct cu Microsoft Foundry Agent Service în special, deoarece a fost construit pentru a funcționa perfect cu alte servicii Azure. Ai putea, de exemplu, să integrezi Bing, Azure AI Search și Azure Functions. Există, de asemenea, o integrare profundă cu Microsoft Foundry.

Microsoft Agent Framework se integrează, de asemenea, cu serviciile Azure prin `FoundryChatClient` și identitatea Azure, permițând apelarea directă a serviciilor Azure din uneltele agentului tău.

## Coduri Exemplu

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Ai Mai Multe Întrebări despre AI Agent Frameworks?

Alătură-te [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la ore de consultanță și a primi răspunsuri la întrebările tale despre agenții AI.

## Referințe

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prezentare generală Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Compară agenții declarativi și cu motor personalizat din Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Prezentare generală Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenți prompt în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Folosește Microsoft Copilot harness cu agenți prompt (previzualizare)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anunț Microsoft Copilot harness în Foundry (28 octombrie 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness în Copilot Studio (previzualizare)</a>

## Lecția Anterioară

[Introducere în Agenții AI și Cazuri de Utilizare a Agenților](../01-intro-to-ai-agents/README.md)

## Lecția Următoare

[Înțelegerea Pattern-urilor de Design Agentic](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->