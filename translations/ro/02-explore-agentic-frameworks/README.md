[![Explorarea cadrelor pentru agenți AI](../../../translated_images/ro/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Explorați cadrele pentru agenți AI

Cadrele pentru agenți AI sunt platforme software concepute pentru a simplifica crearea, implementarea și gestionarea agenților AI. Aceste cadre le oferă dezvoltatorilor componente predefinite, abstracții și instrumente care eficientizează dezvoltarea sistemelor AI complexe.

Aceste cadre îi ajută pe dezvoltatori să se concentreze asupra aspectelor unice ale aplicațiilor lor, oferind abordări standardizate pentru provocările comune din dezvoltarea agenților AI. Ele îmbunătățesc scalabilitatea, accesibilitatea și eficiența construirii sistemelor AI.

## Introducere 

Această lecție va aborda:

- Ce sunt cadrele pentru agenți AI și ce le permit dezvoltatorilor să realizeze?
- Cum le pot folosi echipele pentru a prototipa, a itera și a îmbunătăți rapid capabilitățile agenților?
- Care sunt diferențele dintre cadrele și instrumentele create de Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> și <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Pot integra direct instrumentele existente din ecosistemul Azure sau am nevoie de soluții independente?
- Ce este Microsoft Foundry Agent Service și cum mă ajută?
- Ce tipuri de agenți Microsoft se potrivesc nevoilor dvs. și cum modifică runtime-ul Microsoft Copilot harness (versiune preliminară)?

## Obiective de învățare

Obiectivele acestei lecții sunt să vă ajute să înțelegeți:

- Rolul cadrelor pentru agenți AI în dezvoltarea AI.
- Cum să folosiți cadrele pentru agenți AI pentru a construi agenți inteligenți.
- Capabilitățile-cheie activate de cadrele pentru agenți AI.
- Diferențele dintre Microsoft Agent Framework și Microsoft Foundry Agent Service.
- Cum să alegeți tipurile de agenți Microsoft în funcție de cine deține orchestrarea și runtime-ul și cum să distingeți un tip de agent de Microsoft Copilot harness (versiune preliminară).

## Ce sunt cadrele pentru agenți AI și ce le permit dezvoltatorilor să facă?

Cadrele AI tradiționale vă pot ajuta să integrați AI în aplicațiile dvs. și să le îmbunătățiți în următoarele moduri:

- **Personalizare**: AI poate analiza comportamentul și preferințele utilizatorilor pentru a oferi recomandări, conținut și experiențe personalizate.
Exemplu: Serviciile de streaming precum Netflix folosesc AI pentru a sugera filme și seriale pe baza istoricului de vizionare, sporind implicarea și satisfacția utilizatorilor.
- **Automatizare și eficiență**: AI poate automatiza sarcinile repetitive, eficientiza fluxurile de lucru și îmbunătăți eficiența operațională.
Exemplu: Aplicațiile de servicii pentru clienți folosesc chatboturi bazate pe AI pentru a gestiona solicitările obișnuite, reducând timpii de răspuns și lăsând agenților umani mai mult timp pentru probleme mai complexe.
- **Experiență îmbunătățită pentru utilizatori**: AI poate îmbunătăți experiența generală a utilizatorilor oferind funcții inteligente, precum recunoașterea vocală, procesarea limbajului natural și textul predictiv.
Exemplu: Asistenții virtuali precum Siri și Google Assistant folosesc AI pentru a înțelege comenzile vocale și a le răspunde, facilitând interacțiunea utilizatorilor cu dispozitivele lor.

### Sună grozav, nu-i așa? Atunci de ce avem nevoie de cadrul pentru agenți AI?

Cadrele pentru agenți AI înseamnă mai mult decât cadrele AI obișnuite. Ele sunt concepute pentru a permite crearea de agenți inteligenți care pot interacționa cu utilizatorii, cu alți agenți și cu mediul înconjurător pentru a atinge obiective specifice. Acești agenți pot manifesta un comportament autonom, pot lua decizii și se pot adapta la condiții în schimbare. Să analizăm câteva dintre capabilitățile-cheie activate de cadrele pentru agenți AI:

- **Colaborarea și coordonarea agenților**: Permit crearea mai multor agenți AI care pot lucra împreună, comunica și se coordona pentru a rezolva sarcini complexe.
- **Automatizarea și gestionarea sarcinilor**: Oferă mecanisme pentru automatizarea fluxurilor de lucru cu mai mulți pași, delegarea sarcinilor și gestionarea dinamică a sarcinilor între agenți.
- **Înțelegerea contextului și adaptarea**: Le oferă agenților capacitatea de a înțelege contextul, de a se adapta la medii în schimbare și de a lua decizii pe baza informațiilor în timp real.

Pe scurt, agenții vă permit să faceți mai multe, să duceți automatizarea la nivelul următor și să creați sisteme mai inteligente, care se pot adapta și învăța din mediul lor.

## Cum să prototipați, să iterați și să îmbunătățiți rapid capabilitățile agentului?

Domeniul evoluează rapid, dar există câteva elemente comune majorității cadrelor pentru agenți AI care vă pot ajuta să prototipați și să iterați rapid, și anume componentele modulare, instrumentele de colaborare și învățarea în timp real. Să le analizăm:

- **Folosiți componente modulare**: SDK-urile AI oferă componente predefinite, precum conectori AI și de memorie, apelarea funcțiilor prin limbaj natural sau pluginuri de cod, șabloane de prompturi și altele.
- **Folosiți instrumente de colaborare**: Proiectați agenți cu roluri și sarcini specifice, permițându-le să testeze și să rafineze fluxuri de lucru colaborative.
- **Învățare în timp real**: Implementați bucle de feedback în care agenții învață din interacțiuni și își ajustează dinamic comportamentul.

### Folosiți componente modulare

SDK-urile precum Microsoft Agent Framework oferă componente predefinite, cum ar fi conectori AI, definiții de instrumente și gestionarea agenților.

**Cum le pot folosi echipele**: Echipele pot asambla rapid aceste componente pentru a crea un prototip funcțional fără a începe de la zero, ceea ce permite experimentarea și iterarea rapidă.

**Cum funcționează în practică**: Puteți folosi un analizator predefinit pentru a extrage informații din datele introduse de utilizator, un modul de memorie pentru a stoca și a prelua date și un generator de prompturi pentru a interacționa cu utilizatorii, fără a fi nevoie să construiți aceste componente de la zero.

**Cod exemplu**. Să vedem un exemplu despre cum puteți folosi Microsoft Agent Framework cu `FoundryChatClient` pentru ca modelul să răspundă la datele introduse de utilizator prin apelarea instrumentelor:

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

Acest exemplu arată cum puteți folosi un analizator predefinit pentru a extrage informații esențiale din datele introduse de utilizator, precum originea, destinația și data unei solicitări de rezervare a unui zbor. Această abordare modulară vă permite să vă concentrați asupra logicii de nivel înalt.

### Folosiți instrumente de colaborare

Cadre precum Microsoft Agent Framework facilitează crearea mai multor agenți care pot lucra împreună.

**Cum le pot folosi echipele**: Echipele pot proiecta agenți cu roluri și sarcini specifice, permițându-le să testeze și să rafineze fluxuri de lucru colaborative și să îmbunătățească eficiența generală a sistemului.

**Cum funcționează în practică**: Puteți crea o echipă de agenți în care fiecare agent are o funcție specializată, precum regăsirea datelor, analiza sau luarea deciziilor. Acești agenți pot comunica și partaja informații pentru a atinge un obiectiv comun, cum ar fi răspunsul la o întrebare a utilizatorului sau finalizarea unei sarcini.

**Cod exemplu (Microsoft Agent Framework)**:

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

Codul anterior arată cum puteți crea o sarcină care implică mai mulți agenți care lucrează împreună pentru a analiza date. Fiecare agent îndeplinește o funcție specifică, iar sarcina este executată prin coordonarea agenților pentru a obține rezultatul dorit. Prin crearea unor agenți dedicați cu roluri specializate, puteți îmbunătăți eficiența și performanța sarcinilor.

### Învățare în timp real

Cadrele avansate oferă capabilități de înțelegere și adaptare a contextului în timp real.

**Cum le pot folosi echipele**: Echipele pot implementa bucle de feedback în care agenții învață din interacțiuni și își ajustează dinamic comportamentul, ceea ce duce la îmbunătățirea și rafinarea continuă a capabilităților.

**Cum funcționează în practică**: Agenții pot analiza feedbackul utilizatorilor, datele despre mediu și rezultatele sarcinilor pentru a-și actualiza baza de cunoștințe, a-și ajusta algoritmii de luare a deciziilor și a-și îmbunătăți performanța în timp. Acest proces iterativ de învățare le permite agenților să se adapteze la condițiile în schimbare și la preferințele utilizatorilor, sporind eficiența generală a sistemului.

## Care sunt diferențele dintre Microsoft Agent Framework și Microsoft Foundry Agent Service?

Există multe moduri de a compara aceste abordări, dar să analizăm câteva diferențe-cheie legate de design, capabilități și cazurile de utilizare vizate:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework oferă SDK-uri pentru construirea agenților și a fluxurilor de lucru multi-agent. `FoundryChatClient` conectează aplicația dvs. la o implementare de model dintr-un proiect Foundry; nu creează și nu publică un agent gestionat de Foundry. Codul și instrumentele rulează în procesul apelant, iar identitatea Azure oferă acces fără cheie.

**Cazuri de utilizare**: Construirea unor agenți AI pregătiți pentru producție, cu utilizarea instrumentelor, fluxuri de lucru cu mai mulți pași și scenarii de integrare la nivel de întreprindere.

Iată câteva concepte de bază importante din Microsoft Agent Framework:

- **Agenți**. `FoundryChatClient` este clientul modelului. Apelarea `provider.as_agent()` creează în aplicația dvs. un agent Agent Framework configurat cu un nume, instrucțiuni și instrumente. Agentul poate:
  - **Procesa mesajele utilizatorilor** și genera răspunsuri folosind o implementare de model din proiectul dvs. Foundry.
  - **Apela instrumente** automat, în funcție de contextul conversației.
  - **Continua o conversație** atunci când aplicația dvs. reutilizează același fir de conversație.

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Instrumente**. Cadrul permite definirea instrumentelor ca funcții Python pe care agentul le poate invoca automat. Instrumentele sunt înregistrate la crearea agentului:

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

- **Coordonare multi-agent**. Puteți crea mai mulți agenți cu specializări diferite și le puteți coordona activitatea:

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

- **Integrarea identității Azure**. Cadrul folosește `AzureCliCredential` (sau `DefaultAzureCredential`) pentru autentificare securizată, fără cheie, eliminând nevoia de a gestiona direct cheile API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (fost Azure AI Agent Service) este o platformă gestionată pentru construirea, implementarea și scalarea agenților. Acceptă agenți prompt, agenți prompt cu voce și agenți găzduiți, cu modele și instrumente acceptate de Microsoft Foundry.

Foundry oferă identitate, scalare și observabilitate. Tipul de agent ales determină dacă Foundry gestionează orchestrarea sau dacă rulează propriul cod de agent.

Notebookul Python principal rulează agentul în nucleul său și trimite solicitări către Responses API al proiectului. Pentru a rula agentul în Foundry, creați un agent prompt gestionat sau implementați codul cadrului dvs. ca agent găzduit.

### Creați un agent prompt gestionat

Spre deosebire de `provider.as_agent()`, `project.agents.create_version()` salvează o definiție cu versiuni în proiectul dvs. Acest exemplu folosește configurația din [Configurarea cursului](../00-course-setup/README.md). Adresează două întrebări unui asistent de meniu în cadrul aceleiași conversații, apoi șterge conversația și versiunea creată.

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

### Creați un agent prompt cu Microsoft Copilot harness (versiune preliminară)

Harness-ul este un runtime opțional pentru un **agent prompt nou**, nu un alt tip de agent. Rulați [exemplul de creare și invocare a harness-ului](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) din rădăcina depozitului după ce finalizați [Configurarea cursului](../00-course-setup/README.md). Acesta folosește endpointul proiectului și implementarea modelului din `.env`, creează un agent prompt cu un nume unic, îl invocă printr-un client Responses cu domeniul de aplicare al agentului, apoi șterge conversația și agentul.

Exemplul îi cere harness-ului să creeze și să citească un itinerar fictiv în spațiul său de lucru izolat. Instrumentele integrate pentru spațiul de lucru sunt activate în mod implicit, dar disponibilitatea modelelor și a instrumentelor depinde de regiunea proiectului și de politica serviciului. Proiectul are nevoie de rolul **Foundry User**, iar modelul trebuie să accepte raționamentul și apelarea instrumentelor într-o regiune care acceptă harness-ul. Funcțiile preliminare se pot schimba, iar Microsoft nu recomandă folosirea versiunii preliminare Foundry harness în producție. Harness-ul necesită o conversație explicită și endpointul cu domeniul de aplicare al agentului; nu îl înlocuiți cu endpointul Responses la nivel de proiect sau cu `previous_response_id`.

### Implementați un agent găzduit

Un agent găzduit rulează codul cadrului dvs. în Foundry. Spre deosebire de exemplul de agent prompt de mai sus, această cale împachetează și implementează codul aplicației și necesită rolul **Foundry Project Manager**, un proiect/model compatibil și condiții preliminare pentru agenții găzduiți, precum Application Insights. Urmați [ghidul rapid pentru agenți găzduiți](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) și [exemplul Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) aferent pentru un flux de lucru actual, cap-coadă, de creare, implementare, invocare și curățare.

Elementul existent [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) demonstrează cum poate codul unui cadru să furnizeze local protocolul Responses; acesta nu reprezintă, în sine, o implementare în Foundry. Consultați [Lesson 16](../16-deploying-scalable-agents/README.md) pentru modele de implementare în producție.

### Concepte de bază

- **Versiunea agentului**: modelul, instrucțiunile și instrumentele stocate în Foundry. Referirea la agent după nume permite serviciului să folosească acea definiție la fiecare tură.
- **Conversație**: istoricul de partea serviciului, partajat de ambele apeluri. Reutilizarea ID-ului acesteia îi permite asistentului de meniu să înțeleagă la ce se referă „el”.
- **Răspuns**: rezultatul unei ture, care poate include text și apeluri de instrumente. Citiți `output_text` pentru un răspuns text.

Consultați [ghidul rapid Microsoft Foundry pentru agenți prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) pentru ciclul de viață al serviciului și exemple în alte limbaje.

**Cazuri de utilizare**: Microsoft Foundry Agent Service este conceput pentru aplicații de întreprindere care necesită implementarea securizată, scalabilă și flexibilă a agenților AI.

## Care este diferența dintre aceste abordări?
 
Se pare că există suprapuneri, dar există câteva diferențe-cheie legate de design, capabilități și cazurile de utilizare vizate:
 
- **Microsoft Agent Framework (MAF)**: Este un SDK pregătit pentru producție, destinat construirii agenților AI. Oferă un API simplificat pentru crearea agenților cu apelare de instrumente, gestionarea conversațiilor și integrarea identității Azure.
- **Microsoft Foundry Agent Service**: Este o platformă și un serviciu de implementare a agenților în Microsoft Foundry. Oferă conectivitate integrată la servicii precum Azure OpenAI, Azure AI Search, Bing Search și executarea codului.
 
Încă nu sunteți sigur ce să alegeți?

### Cazuri de utilizare
 
Să vedem dacă vă putem ajuta analizând câteva cazuri de utilizare obișnuite:
 
> Î: Construiesc aplicații de agenți AI pentru producție și vreau să încep rapid
>

>R: Microsoft Agent Framework este o alegere excelentă. Oferă un API simplu, în stil Python, prin `FoundryChatClient`, care vă permite să definiți agenți cu instrumente și instrucțiuni folosind doar câteva linii de cod.

>Î: Am nevoie de o implementare de nivel enterprise, cu integrări Azure precum Search și executarea codului
>
> R: Microsoft Foundry Agent Service este cea mai potrivită opțiune. Este un serviciu de platformă care oferă capabilități încorporate pentru mai multe modele, Azure AI Search, Bing Search și Azure Functions. Facilitează crearea agenților în Foundry Portal și implementarea lor la scară largă.
 
> Î: Sunt încă confuz, dă-mi doar o opțiune
>
> R: Începe cu Microsoft Agent Framework pentru a-ți crea agenții, apoi folosește Microsoft Foundry Agent Service când ai nevoie să-i implementezi și să-i scalezi în producție. Această abordare îți permite să iterezi rapid asupra logicii agentului, având în același timp o cale clară către implementarea la nivel de întreprindere.
 
Să rezumăm principalele diferențe într-un tabel:

| Cadru | Scop | Concepte de bază | Cazuri de utilizare |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK simplificat pentru agenți, cu apelarea instrumentelor | Agenți, instrumente, Azure Identity | Crearea agenților AI, utilizarea instrumentelor, fluxuri de lucru cu mai mulți pași |
| Microsoft Foundry Agent Service | Modele flexibile, securitate pentru întreprinderi, generare de cod, apelarea instrumentelor | Modularitate, colaborare, orchestrarea proceselor | Implementarea sigură, scalabilă și flexibilă a agenților AI |

## Tipurile de agenți Microsoft dintr-o privire

Microsoft clasifică agenții în funcție de platformă, așa că același termen poate descrie opțiuni diferite. Începe cu o întrebare: **cine deține orchestrarea și mediul de execuție — Microsoft sau tu?** Orchestrarea înseamnă să decizi ce se întâmplă în continuare: să apelezi un model, să folosești un instrument sau să delegi o sarcină. Mediul de execuție este mediul care efectuează acești pași.

Nu confunda această întrebare cu tipurile de agenți bazate pe comportament din Lecția 01. Un asistent de călătorie bazat pe obiective ar putea folosi mai multe platforme Microsoft diferite. Aici alegi cum să-l creezi și să-l rulezi, nu îi schimbi obiectivul. Mai întâi decide cât de mult din execuția agentului trebuie să deții, apoi compară opțiunile de platformă.

### Microsoft 365 Copilot

Dacă utilizatorii tăi lucrează în Microsoft 365 Copilot, alege între extinderea propriului motor al Copilot și conectarea unui agent cu propriul motor. Ambele abordări pot pune un agent acolo unde lucrează oamenii; diferența importantă este cine îi controlează modelele și orchestrarea.

| Tip | Ce este | Cine îl rulează | Cu ce îl creezi |
| --- | --- | --- | --- |
| Agent declarativ | Adaugă instrucțiunile, cunoștințele și acțiunile tale la orchestratorul și modelele Copilot. Moștenește cerințele Microsoft 365 privind securitatea, conformitatea și IA responsabilă. | Microsoft rulează motorul în Microsoft 365. Nu este necesară găzduirea suplimentară a agentului. | Agent Builder sau Copilot Studio; Work IQ Dev Tools este recomandarea actuală pentru scenariile de programare profesională acceptate. |
| Agent cu motor personalizat | Îți permite să alegi modele, orchestrare, cunoștințe și competențe pentru scenarii complexe, autonome sau între agenți. | Motorul ales de tine rulează în afara orchestrării încorporate în Copilot. Soluțiile personalizate necesită găzduire în afara Microsoft 365; Copilot Studio oferă o opțiune gestionată. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nu alege doar în funcție de aplicația în care apare agentul. O experiență în Teams sau Outlook nu înseamnă automat că este un agent declarativ. Dacă ai nevoie de propriile modele și de propria orchestrare în spatele acelei experiențe, ia în considerare un agent cu motor personalizat. Cu un motor personalizat, ești responsabil și să te asiguri că soluția ta îndeplinește cerințele de securitate, conformitate și IA responsabilă.

### Microsoft Foundry Agent Service

În Azure, Foundry Agent Service oferă o alegere similară între configurare și cod. Alege un agent bazat pe prompt atunci când instrucțiunile, un model și instrumentele descriu ceea ce ai nevoie. Alege un agent găzduit atunci când aplicația ta trebuie să furnizeze cadrul și orchestrarea.

| Tip | Ce este | Cine îl rulează | Alege-l când |
| --- | --- | --- | --- |
| Agent bazat pe prompt | O configurație versionată a modelului, instrucțiunilor și instrumentelor, apelată prin Responses API. | Foundry rulează orchestrarea și mediul de execuție. | Vrei cea mai rapidă cale, fără să implementezi codul de orchestrare. |
| Agent bazat pe prompt cu Microsoft Copilot harness (previzualizare) | Același tip de agent bazat pe prompt, cu un mediu de execuție gestionat opțional pentru harness. | Foundry rulează harness-ul și spațiul de lucru izolat al acestuia. | Ai nevoie de sarcini acceptate cu mai mulți pași, care implică fișiere, instrumente sau competențe, și accepți limitările previzualizării. |
| Agent bazat pe prompt cu voce | Un agent vocal în timp real conectat prin Voice Live. | Foundry gestionează orchestrarea vocală. | Ai nevoie de interacțiuni vocale fără să găzduiești orchestrarea vocală. |
| Agent găzduit | Codul și cadrul tău, cum ar fi Microsoft Agent Framework sau LangGraph, care rulează într-un container. | Tu deții logica agentului; Foundry furnizează punctul final, identitatea, scalarea și observabilitatea. | Ai nevoie de propriul cadru, de propria stare, de propriul middleware sau de orchestrare cu mai mulți agenți. Aceasta este calea de implementare pentru codul Agent Framework din curs. |

Apelarea Foundry nu necesită un agent salvat. Apelează direct Responses API dacă aplicația ta furnizează modelul, instrucțiunile și instrumentele la fiecare solicitare. Păstrează această opțiune distinctă de un agent salvat bazat pe prompt: definiția agentului se află în aplicația ta, nu într-o resursă de agent Foundry versionată.

> [!NOTE]
> Fluxurile de lucru declarative Foundry (previzualizare) au fost retrase la 1 decembrie 2026. Folosește în schimb orchestrarea bazată pe cod cu Microsoft Agent Framework. Această retragere nu afectează orchestrarea bazată pe cod în agenții găzduiți. Consultă [îndrumările pentru migrarea fluxurilor de lucru](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — un mediu de execuție, nu un tip nou de agent

Un harness este motorul din jurul modelului care rulează bucla agentului. **Microsoft Copilot harness (previzualizare)** decide pasul următor în timpul execuției, apelează instrumente, aplică competențe, lucrează cu fișiere într-un mediu izolat și deleagă sarcini subagenților. Microsoft rulează bucla și mediul izolat; tu furnizezi cunoștințele, competențele și instrumentele.

**În Foundry (previzualizare publică)**, anunțat la 28 octombrie 2026, harness-ul este un mediu de execuție opțional pentru agenții bazați pe prompt. Resursa ta rămâne un agent bazat pe prompt și continui să o apelezi prin Responses API. Selectarea acestui mediu de execuție nu transformă agentul într-un agent găzduit.

Adaugă instrumente încorporate pentru sistemul de fișiere, shell, preluarea conținutului web și subagenți, alături de instrumente MCP acceptate și competențe reutilizabile împachetate ca dosare cu `SKILL.md`. Fiecare conversație primește un spațiu de lucru izolat separat. Leagă această idee de [ingineria contextului din Lecția 12](../12-context-engineering/README.md): competențele oferă agentului proceduri reutilizabile și contextul de sprijin necesar pentru activitatea sa.

**În Copilot Studio (previzualizare)**, harness-ul este o alternativă la harness-ul standard. Descrie agentul în limbaj natural în loc să redactezi explicit subiectele conversației. Competențele înlocuiesc instrumentele pentru prompturi, hook-urile înlocuiesc subiectele, iar interpretorul de cod este încorporat. Memoria (previzualizare) adaugă context din interacțiunile anterioare; consultă [Lecția 13](../13-agent-memory/README.md) pentru conceptele de bază despre memorie. Crearea, testarea, evaluarea și utilizarea acestor agenți pot consuma Copilot Credits prin facturarea în funcție de utilizare.

Verifică limitările previzualizării înainte de a o alege. În Foundry, selectează harness-ul numai când creezi agentul; nu poți schimba un agent existent, iar utilizarea propriului model nu este acceptată. În Copilot Studio, alegi tot la crearea agentului, dar documentația actuală acceptă crearea unui agent bazat pe harness pornind de la un agent cu harness standard; transferul înapoi nu este acceptat. Nu presupune că cele două platforme au opțiuni de migrare identice. Microsoft nu recomandă harness-ul Foundry în previzualizare pentru sarcinile de producție.

### Pe care ar trebui să-l aleg?

> Î: Agentul meu se află în Teams sau Outlook și vreau ca Microsoft să ruleze totul.
>
> R: Alege un agent declarativ care folosește motorul Microsoft 365 Copilot.

> Î: Vreau cel mai rapid agent guvernat din Azure.
>
> R: Începe cu un agent Foundry bazat pe prompt.

> Î: Agentul meu bazat pe prompt are nevoie de sarcini cu mai mulți pași care implică fișiere, instrumente și competențe, iar previzualizarea este acceptabilă.
>
> R: Ia în considerare un agent bazat pe prompt cu Microsoft Copilot harness (previzualizare).

> Î: Am nevoie de propriul cadru, de propria stare, de propriul middleware sau de orchestrare cu mai mulți agenți.
>
> R: Alege un agent găzduit Foundry.

> Î: Am nevoie de propriile modele și de propria orchestrare, dar utilizatorii interacționează cu agentul în Microsoft 365 Copilot.
>
> R: Alege un agent cu motor personalizat.

Regulă generală: **Vrei ca Microsoft să ruleze creierul? Agent declarativ sau bazat pe prompt. Trebuie să deții tu creierul? Motor personalizat sau agent găzduit.** Aici, „creier” înseamnă orchestrare, nu doar selectarea modelului.

### Verificarea cunoștințelor

**1. Este Microsoft Copilot harness un tip nou de agent?**

<details>
<summary>Răspuns</summary>

Nu. Este o alegere de mediu de execuție; un agent Foundry bazat pe prompt rămâne un agent bazat pe prompt.
</details>

**2. Ce tip de agent Foundry implementează cod Microsoft Agent Framework?**

<details>
<summary>Răspuns</summary>

Un agent găzduit.
</details>

**3. Ce tip de agent Microsoft 365 folosește propriul orchestrator al Copilot?**

<details>
<summary>Răspuns</summary>

Un agent declarativ.
</details>

## Pot integra direct instrumentele existente din ecosistemul Azure sau am nevoie de soluții independente?

Răspunsul este da: poți integra direct instrumentele existente din ecosistemul Azure, în special cu Microsoft Foundry Agent Service, deoarece a fost creat pentru a funcționa fără probleme cu alte servicii Azure. De exemplu, ai putea integra Bing, Azure AI Search și Azure Functions. Există, de asemenea, o integrare profundă cu Microsoft Foundry.

Microsoft Agent Framework se integrează, de asemenea, cu serviciile Azure prin `FoundryChatClient` și Azure identity, permițându-ți să apelezi direct serviciile Azure din instrumentele agentului tău.

## Exemple de cod

Pentru notebook-ul Foundry, finalizează [configurarea cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup). Notebook-ul separat Azure OpenAI apelează direct un model; o rulare reușită acolo nu verifică accesul la proiectul tău Foundry.

- Exercițiu în portal: [Creează un agent în Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Creează și apelează un agent Foundry bazat pe prompt cu Copilot harness (previzualizare)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementează un agent Agent Framework găzduit](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Ai mai multe întrebări despre cadrele pentru agenți AI?

Alătură-te comunității [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările tale despre agenții AI.

## Referințe

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prezentare generală Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Compară agenții declarativi și cei cu motor personalizat din Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Prezentare generală Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenți bazați pe prompt în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementează un agent găzduit</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemplu de agent găzduit Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Folosește Microsoft Copilot harness cu agenți bazați pe prompt (previzualizare)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anunțul Microsoft Copilot harness în Foundry (28 octombrie 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness în Copilot Studio (previzualizare)</a>

## Lecția anterioară

[Introducere în agenții AI și cazuri de utilizare a agenților](../01-intro-to-ai-agents/README.md)

## Lecția următoare

[Înțelegerea tiparelor de proiectare agentică](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->