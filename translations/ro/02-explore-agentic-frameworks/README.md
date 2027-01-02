[![Explorarea cadrelor pentru agenți AI](../../../translated_images/ro/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Explorarea cadrelor pentru agenți AI

Cadrele pentru agenți AI sunt platforme software concepute pentru a simplifica crearea, implementarea și gestionarea agenților AI. Aceste cadre le oferă dezvoltatorilor componente, abstracții și instrumente predefinite, care simplifică dezvoltarea sistemelor AI complexe.

Aceste cadre îi ajută pe dezvoltatori să se concentreze asupra aspectelor unice ale aplicațiilor lor, oferind abordări standardizate pentru provocările obișnuite din dezvoltarea agenților AI. Ele sporesc scalabilitatea, accesibilitatea și eficiența dezvoltării sistemelor AI.

## Introducere 

În această lecție vom aborda:

- Ce sunt cadrele pentru agenți AI și ce le permit acestea dezvoltatorilor să realizeze?
- Cum le pot folosi echipele pentru a prototipa, a itera și a îmbunătăți rapid capabilitățile agenților?
- Care sunt diferențele dintre cadrele și instrumentele create de Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> și <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Pot integra direct instrumentele existente din ecosistemul Azure sau am nevoie de soluții independente?
- Ce este Microsoft Foundry Agent Service și cum mă ajută?
- Ce tipuri de agenți Microsoft corespund nevoilor dvs. și cum schimbă versiunea (de previzualizare) a Microsoft Copilot harness mediul de execuție?

## Obiectivele învățării

Obiectivele acestei lecții sunt să vă ajute să înțelegeți:

- Rolul cadrelor pentru agenți AI în dezvoltarea AI.
- Cum să folosiți cadrele pentru agenți AI pentru a construi agenți inteligenți.
- Capabilitățile-cheie oferite de cadrele pentru agenți AI.
- Diferențele dintre Microsoft Agent Framework și Microsoft Foundry Agent Service.
- Cum să alegeți tipurile de agenți Microsoft în funcție de cine gestionează orchestrarea și mediul de execuție și cum să deosebiți un tip de agent de versiunea (de previzualizare).

## Ce sunt cadrele pentru agenți AI și ce le permit acestea dezvoltatorilor să facă?

Cadrele AI tradiționale vă pot ajuta să integrați AI în aplicațiile dvs. și să le îmbunătățiți în următoarele moduri:

- **Personalizare**: AI poate analiza comportamentul și preferințele utilizatorilor pentru a oferi recomandări, conținut și experiențe personalizate.
Exemplu: Serviciile de streaming precum Netflix folosesc AI pentru a sugera filme și seriale pe baza istoricului de vizionare, sporind implicarea și satisfacția utilizatorilor.
- **Automatizare și eficiență**: AI poate automatiza sarcinile repetitive, eficientiza fluxurile de lucru și îmbunătăți eficiența operațională.
Exemplu: Aplicațiile de servicii pentru clienți folosesc chatboturi bazate pe AI pentru a răspunde solicitărilor obișnuite, reducând timpii de răspuns și lăsând agenților umani mai mult timp pentru problemele complexe.
- **Experiență îmbunătățită pentru utilizatori**: AI poate îmbunătăți experiența generală a utilizatorilor oferind funcții inteligente precum recunoașterea vocală, procesarea limbajului natural și textul predictiv.
Exemplu: Asistenții virtuali precum Siri și Google Assistant folosesc AI pentru a înțelege comenzile vocale și a răspunde la acestea, facilitând interacțiunea utilizatorilor cu dispozitivele lor.

### Toate acestea sună grozav, nu-i așa? Atunci de ce avem nevoie de cadrul pentru agenți AI?

Cadrele pentru agenți AI oferă mai mult decât cadrele AI obișnuite. Ele sunt concepute pentru a permite crearea de agenți inteligenți care pot interacționa cu utilizatorii, cu alți agenți și cu mediul înconjurător pentru a atinge obiective specifice. Acești agenți pot manifesta un comportament autonom, pot lua decizii și se pot adapta la condiții în schimbare. Să vedem câteva dintre capabilitățile-cheie oferite de cadrele pentru agenți AI:

- **Colaborarea și coordonarea agenților**: Permit crearea mai multor agenți AI care pot colabora, comunica și se pot coordona pentru a rezolva sarcini complexe.
- **Automatizarea și gestionarea sarcinilor**: Oferă mecanisme pentru automatizarea fluxurilor de lucru cu mai mulți pași, delegarea sarcinilor și gestionarea dinamică a sarcinilor între agenți.
- **Înțelegerea contextului și adaptarea**: Le oferă agenților capacitatea de a înțelege contextul, de a se adapta la medii în schimbare și de a lua decizii pe baza informațiilor în timp real.

Pe scurt, agenții vă permit să faceți mai multe, să duceți automatizarea la nivelul următor și să creați sisteme mai inteligente, capabile să se adapteze și să învețe din mediul lor.

## Cum să prototipați, să iterați și să îmbunătățiți rapid capabilitățile agenților?

Domeniul evoluează rapid, dar majoritatea cadrelor pentru agenți AI au câteva elemente comune care vă pot ajuta să prototipați și să iterați rapid: componente modulare, instrumente de colaborare și învățare în timp real. Să le analizăm:

- **Folosiți componente modulare**: SDK-urile AI oferă componente predefinite precum conectori AI și de memorie, apelarea funcțiilor prin limbaj natural sau pluginuri de cod, șabloane de prompt și altele.
- **Folosiți instrumente de colaborare**: Proiectați agenți cu roluri și sarcini specifice, astfel încât să puteți testa și perfecționa fluxurile de lucru colaborative.
- **Învățați în timp real**: Implementați bucle de feedback prin care agenții învață din interacțiuni și își ajustează dinamic comportamentul.

### Folosiți componente modulare

SDK-uri precum Microsoft Agent Framework oferă componente predefinite precum conectori AI, definiții de instrumente și gestionarea agenților.

**Cum le pot folosi echipele**: Echipele pot asambla rapid aceste componente pentru a crea un prototip funcțional fără să pornească de la zero, ceea ce permite experimentarea și iterația rapide.

**Cum funcționează în practică**: Puteți folosi un analizor predefinit pentru a extrage informații din datele introduse de utilizator, un modul de memorie pentru a stoca și a regăsi date și un generator de prompturi pentru a interacționa cu utilizatorii, fără să fie nevoie să construiți aceste componente de la zero.

**Exemplu de cod**. Să vedem un exemplu despre cum puteți folosi Microsoft Agent Framework cu `FoundryChatClient` pentru ca modelul să răspundă la datele introduse de utilizator apelând instrumente:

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

Acest exemplu arată cum puteți folosi un analizor predefinit pentru a extrage informații-cheie din datele introduse de utilizator, precum punctul de plecare, destinația și data unei solicitări de rezervare a unui zbor. Această abordare modulară vă permite să vă concentrați asupra logicii de nivel înalt.

### Folosiți instrumente de colaborare

Cadre precum Microsoft Agent Framework facilitează crearea mai multor agenți care pot colabora.

**Cum le pot folosi echipele**: Echipele pot proiecta agenți cu roluri și sarcini specifice, astfel încât să poată testa și perfecționa fluxurile de lucru colaborative și să îmbunătățească eficiența generală a sistemului.

**Cum funcționează în practică**: Puteți crea o echipă de agenți în care fiecare agent are o funcție specializată, precum regăsirea datelor, analiza sau luarea deciziilor. Agenții pot comunica și pot partaja informații pentru a atinge un obiectiv comun, cum ar fi răspunsul la o întrebare a utilizatorului sau finalizarea unei sarcini.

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

Codul de mai sus arată cum puteți crea o sarcină în care mai mulți agenți colaborează pentru a analiza date. Fiecare agent îndeplinește o funcție specifică, iar sarcina este executată prin coordonarea agenților pentru a obține rezultatul dorit. Creând agenți dedicați cu roluri specializate, puteți îmbunătăți eficiența și performanța sarcinilor.

### Învățați în timp real

Cadrele avansate oferă capabilități de înțelegere și adaptare la context în timp real.

**Cum le pot folosi echipele**: Echipele pot implementa bucle de feedback prin care agenții învață din interacțiuni și își ajustează dinamic comportamentul, îmbunătățindu-și și perfecționându-și continuu capabilitățile.

**Cum funcționează în practică**: Agenții pot analiza feedbackul utilizatorilor, datele din mediul înconjurător și rezultatele sarcinilor pentru a-și actualiza baza de cunoștințe, a-și ajusta algoritmii de luare a deciziilor și a-și îmbunătăți performanța în timp. Acest proces iterativ de învățare le permite agenților să se adapteze la condițiile în schimbare și la preferințele utilizatorilor, sporind eficiența generală a sistemului.

## Care sunt diferențele dintre Microsoft Agent Framework și Microsoft Foundry Agent Service?

Există multe moduri de a compara aceste abordări, dar să vedem câteva diferențe-cheie de proiectare, capabilități și cazuri de utilizare vizate:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework oferă SDK-uri pentru construirea agenților și a fluxurilor de lucru cu mai mulți agenți. `FoundryChatClient` conectează aplicația la o implementare de model dintr-un proiect Foundry; nu creează și nu publică un agent gestionat de Foundry. Codul și instrumentele rulează în procesul apelant, iar identitatea Azure oferă acces fără chei.

**Cazuri de utilizare**: Construirea de agenți AI pregătiți pentru producție, cu utilizarea instrumentelor, fluxuri de lucru cu mai mulți pași și scenarii de integrare la nivel de întreprindere.

Iată câteva concepte de bază importante din Microsoft Agent Framework:

- **Agenți**. `FoundryChatClient` este clientul modelului. Apelarea `provider.as_agent()` creează în aplicația dvs. un agent Agent Framework, configurat cu un nume, instrucțiuni și instrumente. Agentul poate:
  - **Procesa mesajele utilizatorilor** și genera răspunsuri folosind o implementare de model din proiectul Foundry.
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

- **Instrumente**. Cadrul permite definirea instrumentelor ca funcții Python pe care agentul le poate apela automat. Instrumentele sunt înregistrate la crearea agentului:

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

- **Coordonarea mai multor agenți**. Puteți crea mai mulți agenți cu specializări diferite și le puteți coordona activitatea:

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

- **Integrarea cu Azure Identity**. Cadrul folosește `AzureCliCredential` (sau `DefaultAzureCredential`) pentru autentificare securizată, fără chei, eliminând necesitatea de a gestiona direct cheile API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (denumit anterior Azure AI Agent Service) este o platformă gestionată pentru construirea, implementarea și scalarea agenților. Acceptă agenți prompt, agenți prompt cu funcții vocale și agenți găzduiți, împreună cu modelele și instrumentele acceptate de Microsoft Foundry.

Foundry oferă identitate, scalare și observabilitate. Tipul de agent ales determină dacă Foundry gestionează orchestrarea sau dacă rulează propriul cod de agent.

Notebookul Python principal rulează agentul în nucleul dvs. și trimite solicitări către Responses API al proiectului. Pentru a rula agentul în Foundry, creați un agent prompt gestionat sau implementați codul cadrului dvs. ca agent găzduit.

### Creați un agent prompt gestionat

Spre deosebire de `provider.as_agent()`, `project.agents.create_version()` salvează o definiție cu versiuni în proiectul dvs. Acest exemplu folosește configurația din [Configurarea cursului](../00-course-setup/README.md). Acesta îi adresează unui asistent de meniu două întrebări în cadrul aceleiași conversații, apoi șterge conversația și versiunea creată.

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

### Creați un agent prompt cu Microsoft Copilot harness (previzualizare)

Harness-ul este un mediu de execuție opțional pentru un **agent prompt nou**, nu un alt tip de agent. Rulați exemplul de [creare și apelare a harness-ului](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) din rădăcina depozitului după ce finalizați [Configurarea cursului](../00-course-setup/README.md). Acesta folosește punctul final al proiectului și implementarea modelului din `.env`, creează un agent prompt cu un nume unic, îl apelează printr-un client Responses asociat agentului, apoi șterge conversația și agentul.

Exemplul îi cere harness-ului să creeze și să citească un itinerar fictiv în spațiul său de lucru izolat. Instrumentele de spațiu de lucru încorporate sunt activate implicit, însă disponibilitatea modelelor și a instrumentelor depinde de regiunea proiectului și de politica serviciului. Proiectul are nevoie de rolul **Foundry User**, iar modelul trebuie să accepte raționamentul și apelarea instrumentelor într-o regiune care acceptă harness-ul. Funcțiile de previzualizare se pot modifica, iar Microsoft nu recomandă versiunea de previzualizare Foundry harness pentru producție. Harness-ul necesită o conversație explicită și punctul final asociat agentului; nu îl înlocuiți cu punctul final Responses la nivel de proiect sau cu `previous_response_id`.

### Implementați un agent găzduit

Un agent găzduit își rulează codul cadrului în Foundry. Spre deosebire de exemplul de mai sus cu agent prompt, această cale împachetează și implementează codul aplicației și necesită rolul **Foundry Project Manager** , un proiect cu un model/compatibil și cerințe preliminare pentru agenții găzduiți, precum Application Insights. Urmați [ghidul de pornire rapidă pentru agenți găzduiți](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) și [exemplul Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) pentru un flux de lucru actual, cap-coadă, de creare, implementare, apelare și curățare.

Exemplul existent [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) demonstrează cum poate codul unui cadru să furnizeze local protocolul Responses; singur, acesta nu reprezintă o implementare în Foundry. Consultați [Lesson 16](../16-deploying-scalable-agents/README.md) pentru modele de implementare în producție.

### Concepte de bază

- **Versiunea agentului**: modelul, instrucțiunile și instrumentele stocate în Foundry. Dacă faceți referire la agent după nume, serviciul folosește această definiție la fiecare tură.
- **Conversație**: istoricul de pe partea serviciului, partajat de ambele apeluri. Reutilizarea ID-ului său îi permite asistentului de meniu să înțeleagă la ce se referă „acesta”.
- **Răspuns**: rezultatul unui singur tur, care poate include text și apeluri de instrumente. Citiți `output_text` pentru un răspuns text.

Consultați [ghidul de pornire rapidă pentru agenți prompt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) pentru ciclul de viață al serviciului și exemple în alte limbaje.

**Cazuri de utilizare**: Microsoft Foundry Agent Service este conceput pentru aplicații de întreprindere care necesită implementarea securizată, scalabilă și flexibilă a agenților AI.

## Care este diferența dintre aceste abordări?
 
Este adevărat că există suprapuneri, dar și câteva diferențe-cheie de proiectare, capabilități și cazuri de utilizare vizate:
 
- **Microsoft Agent Framework (MAF)**: Este un SDK pregătit pentru producție pentru construirea agenților AI. Oferă un API simplificat pentru crearea agenților cu apelare de instrumente, gestionarea conversațiilor și integrare cu Azure Identity.
- **Microsoft Foundry Agent Service**: Este o platformă și un serviciu de implementare a agenților în Microsoft Foundry. Oferă conectivitate încorporată la servicii precum Azure OpenAI, Azure AI Search, Bing Search și executarea codului.
 
Încă nu sunteți sigur ce să alegeți?

### Cazuri de utilizare
 
Să vedem dacă vă putem ajuta trecând în revistă câteva cazuri de utilizare obișnuite:
 
> Î: Construiesc aplicații cu agenți AI pentru producție și vreau să încep rapid
>

>R: Microsoft Agent Framework este o alegere excelentă. Oferă un API simplu, în stil Python, prin `FoundryChatClient` care vă permite să definiți agenți cu instrumente și instrucțiuni folosind doar câteva rânduri de cod.

>Î: Am nevoie de implementare la nivel de întreprindere, cu integrări Azure precum Search și executarea codului
>
> R: Microsoft Foundry Agent Service este cea mai potrivită alegere. Este un serviciu de platformă care oferă capabilități integrate pentru mai multe modele, Azure AI Search, Bing Search și Azure Functions. Facilitează crearea agenților în Foundry Portal și implementarea lor la scară largă.
 
> Î: Sunt încă confuz, spune-mi doar o opțiune
>
> R: Începe cu Microsoft Agent Framework pentru a-ți crea agenții, apoi folosește Microsoft Foundry Agent Service când ai nevoie să-i implementezi și să-i scalezi în producție. Această abordare îți permite să iterezi rapid asupra logicii agentului, având totodată o cale clară către implementarea la nivel de întreprindere.
 
Să rezumăm principalele diferențe într-un tabel:

| Cadru de lucru | Accent | Concepte de bază | Cazuri de utilizare |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK simplificat pentru agenți, cu apelarea instrumentelor | Agenți, instrumente, Azure Identity | Crearea agenților AI, utilizarea instrumentelor, fluxuri de lucru cu mai mulți pași |
| Microsoft Foundry Agent Service | Modele flexibile, securitate pentru întreprinderi, generare de cod, apelarea instrumentelor | Modularitate, colaborare, orchestrarea proceselor | Implementarea securizată, scalabilă și flexibilă a agenților AI |

## Tipurile de agenți Microsoft, dintr-o privire

Microsoft clasifică agenții în funcție de platformă, așa că același termen poate descrie opțiuni diferite. Începe cu o întrebare: **cine deține orchestrarea și mediul de execuție — Microsoft sau tu?** Orchestrarea înseamnă să decizi ce se întâmplă în continuare: apelarea unui model, utilizarea unui instrument sau delegarea unei sarcini. Mediul de execuție este mediul care execută acești pași.

Separă această întrebare de tipurile de agenți bazate pe comportament din Lecția 01. Un asistent de călătorie bazat pe obiective poate folosi mai multe platforme Microsoft diferite. Aici alegi cum să-l creezi și să-l rulezi, nu îi schimbi obiectivul. Mai întâi decide cât de mult din execuția agentului trebuie să deții, apoi compară opțiunile de platformă.

### Microsoft 365 Copilot

Dacă utilizatorii tăi lucrează în Microsoft 365 Copilot, alege între extinderea propriului motor Copilot și conectarea unui agent cu propriul motor. Ambele abordări pot plasa agentul în mediul de lucru al oamenilor; diferența importantă este cine îi controlează modelele și orchestrarea.

| Tip | Ce este | Cine îl rulează | Cu ce îl creezi |
| --- | --- | --- | --- |
| Agent declarativ | Adaugă instrucțiunile, cunoștințele și acțiunile tale la orchestratorul și modelele Copilot. Respectă cerințele Microsoft 365 privind securitatea, conformitatea și IA responsabilă. | Microsoft rulează motorul în Microsoft 365. Nu este necesară găzduirea suplimentară a agentului. | Agent Builder sau Copilot Studio; Work IQ Dev Tools este recomandarea actuală pentru scenariile acceptate de dezvoltare profesională. |
| Agent cu motor personalizat | Îți permite să alegi modele, orchestrare, cunoștințe și competențe pentru scenarii complexe, autonome sau între agenți. | Motorul ales de tine rulează în afara orchestrării integrate în Copilot. Soluțiile personalizate necesită găzduire în afara Microsoft 365; Copilot Studio oferă o opțiune gestionată. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Nu alege doar în funcție de aplicația în care apare agentul. O experiență în Teams sau Outlook nu înseamnă automat că este vorba despre un agent declarativ. Dacă ai nevoie de propriile modele și de propria orchestrare pentru acea experiență, ia în considerare un agent cu motor personalizat. Cu un motor personalizat, ești și responsabil să te asiguri că soluția respectă cerințele de securitate, conformitate și IA responsabilă.

### Microsoft Foundry Agent Service

În Azure, Foundry Agent Service oferă o alegere similară între configurare și cod. Alege un agent de tip prompt când instrucțiunile, un model și instrumentele descriu ceea ce ai nevoie. Alege un agent găzduit când aplicația ta trebuie să furnizeze cadrul de lucru și orchestrarea.

| Tip | Ce este | Cine îl rulează | Alege-l când |
| --- | --- | --- | --- |
| Agent de tip prompt | O configurație cu versiuni a modelului, instrucțiunilor și instrumentelor, invocată prin Responses API. | Foundry gestionează orchestrarea și mediul de execuție. | Vrei cea mai rapidă cale, fără să implementezi codul de orchestrare. |
| Agent de tip prompt cu Microsoft Copilot harness (versiune preliminară) | Același tip de agent de tip prompt, cu un mediu de execuție opțional pentru harness gestionat. | Foundry gestionează harness-ul și spațiul său de lucru izolat. | Ai nevoie de activități acceptate cu mai mulți pași, care implică fișiere, instrumente sau competențe, și accepți limitările versiunii preliminare. |
| Agent de tip prompt bazat pe voce | Un agent vocal în timp real, conectat prin Voice Live. | Foundry gestionează orchestrarea vocală. | Ai nevoie de interacțiuni vocale fără să găzduiești orchestrarea vocală. |
| Agent găzduit | Codul și cadrul tău de lucru, cum ar fi Microsoft Agent Framework sau LangGraph, rulate într-un container. | Tu deții logica agentului; Foundry furnizează punctul final, identitatea, scalarea și observabilitatea. | Ai nevoie de propriul cadru de lucru, propria stare, propriul middleware sau propria orchestrare cu mai mulți agenți. Aceasta este calea de implementare pentru codul Agent Framework din curs. |

Apelarea Foundry nu necesită un agent salvat. Apelează direct Responses API dacă aplicația ta furnizează modelul, instrucțiunile și instrumentele la fiecare solicitare. Distinge această opțiune de un agent de tip prompt salvat: definiția agentului se află în aplicația ta, nu într-o resursă de agent Foundry cu versiuni.

> [!NOTE]
> Fluxuri de lucru declarative Foundry (versiune preliminară) retragere la 1 decembrie 2026. Folosește în schimb orchestrarea bazată pe cod cu Microsoft Agent Framework. Această retragere nu afectează orchestrarea bazată pe cod din agenții găzduiți. Consultă [îndrumările pentru migrarea fluxurilor de lucru](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — un mediu de execuție, nu un tip nou de agent

Un harness este motorul din jurul modelului care rulează bucla agentului. Microsoft Copilot harness **Microsoft Copilot harness (versiune preliminară)** decide pasul următor în timpul execuției, apelează instrumente, aplică competențe, lucrează cu fișiere într-un mediu izolat și delegă sarcini subagenților. Microsoft rulează bucla și mediul izolat; tu furnizezi cunoștințele, competențele și instrumentele.

**În Foundry (versiune publică preliminară)**, anunțat la 28 octombrie 2026, harness-ul este un mediu de execuție opțional pentru agenții de tip prompt. Resursa ta rămâne un agent de tip prompt și îl invoci în continuare prin Responses API. Selectarea acestui mediu de execuție nu transformă agentul într-un agent găzduit.

Adaugă instrumente integrate pentru sistemul de fișiere, shell, preluarea de conținut web și subagenți, alături de instrumente MCP acceptate și competențe reutilizabile împachetate în dosare cu `SKILL.md`. Fiecare conversație primește un spațiu de lucru izolat separat. Leagă această idee de [ingineria contextului din Lecția 12](../12-context-engineering/README.md): competențele îi oferă agentului proceduri reutilizabile și contextul necesar pentru activitatea sa.

**În Copilot Studio (versiune preliminară)**, harness-ul este o alternativă la harness-ul standard. Descrie agentul în limbaj natural în loc să creezi subiecte explicite pentru conversație. Competențele înlocuiesc instrumentele promptului, hook-urile înlocuiesc subiectele, iar interpretorul de cod este integrat. Memoria (versiune preliminară) adaugă context din interacțiunile anterioare; consultă [Lecția 13](../13-agent-memory/README.md) pentru conceptele de bază privind memoria. Crearea, testarea, evaluarea și utilizarea acestor agenți pot consuma Copilot Credits prin facturarea bazată pe utilizare.

Verifică limitările versiunii preliminare înainte de a o alege. În Foundry, selectează harness-ul doar când creezi agentul; nu poți schimba un agent existent, iar utilizarea propriului model nu este acceptată. În Copilot Studio, alegerea se face tot la creare, dar documentația actuală permite crearea unui agent bazat pe harness pornind de la un agent cu harness standard; revenirea nu este acceptată. Nu presupune că cele două platforme oferă aceleași opțiuni de migrare. Microsoft nu recomandă versiunea preliminară Foundry a harness-ului pentru sarcini de producție.

### Pe care ar trebui să-l aleg?

> Î: Agentul meu este în Teams sau Outlook și vreau ca Microsoft să gestioneze totul.
>
> R: Alege un agent declarativ care folosește motorul Microsoft 365 Copilot.

> Î: Vreau cel mai rapid agent guvernat în Azure.
>
> R: Începe cu un agent de tip prompt Foundry.

> Î: Agentul meu de tip prompt are nevoie de activități cu mai mulți pași, care implică fișiere, instrumente și competențe, iar versiunea preliminară este acceptabilă.
>
> R: Ia în considerare un agent de tip prompt cu Microsoft Copilot harness (versiune preliminară).

> Î: Am nevoie de propriul cadru de lucru, propria stare, propriul middleware sau propria orchestrare cu mai mulți agenți.
>
> R: Alege un agent găzduit Foundry.

> Î: Am nevoie de propriile modele și de propria orchestrare, dar utilizatorii interacționează cu agentul în Microsoft 365 Copilot.
>
> R: Alege un agent cu motor personalizat.

Regulă generală: **Vrei ca Microsoft să gestioneze creierul? Agent declarativ sau de tip prompt. Trebuie să deții controlul asupra creierului? Agent cu motor personalizat sau agent găzduit.** Aici, „creier” înseamnă orchestrare, nu doar selectarea modelului.

### Verificarea cunoștințelor

**1. Este Microsoft Copilot harness un tip nou de agent?**

<details>
<summary>Răspuns</summary>

Nu. Este o alegere de mediu de execuție; un agent de tip prompt Foundry rămâne un agent de tip prompt.
</details>

**2. Ce tip de agent Foundry implementează cod Microsoft Agent Framework?**

<details>
<summary>Răspuns</summary>

Un agent găzduit.
</details>

**3. Ce tip de agent Microsoft 365 folosește propriul orchestrator Copilot?**

<details>
<summary>Răspuns</summary>

Un agent declarativ.
</details>

## Pot integra direct instrumentele existente din ecosistemul Azure sau am nevoie de soluții independente?

Răspunsul este da: poți integra direct instrumentele existente din ecosistemul Azure, mai ales cu Microsoft Foundry Agent Service, deoarece a fost creat să funcționeze fără probleme cu alte servicii Azure. De exemplu, ai putea integra Bing, Azure AI Search și Azure Functions. Există, de asemenea, o integrare aprofundată cu Microsoft Foundry.

Microsoft Agent Framework se integrează și cu serviciile Azure prin `FoundryChatClient` și Azure Identity, permițându-ți să apelezi direct serviciile Azure din instrumentele agentului.

## Exemple de cod

Pentru notebook-ul Foundry, finalizează [configurarea cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup). Notebook-ul separat Azure OpenAI apelează direct un model; o rulare reușită acolo nu verifică accesul la proiectul tău Foundry.

- Exercițiu în portal: [Creează un agent în Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Creează și invocă un agent de tip prompt Foundry cu Copilot harness (versiune preliminară)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementează un agent Agent Framework găzduit](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Mai ai întrebări despre cadrele de lucru pentru agenți AI?

Alătură-te [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni cu experți și a primi răspunsuri la întrebările tale despre agenții AI.

## Referințe

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prezentare generală Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Compară agenții declarativi Microsoft 365 Copilot cu agenții cu motor personalizat</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Prezentare generală Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agenți de tip prompt în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementează un agent găzduit</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemplu de agent găzduit Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Folosește Microsoft Copilot harness cu agenții de tip prompt (versiune preliminară)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anunțul Microsoft Copilot harness în Foundry (28 octombrie 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness în Copilot Studio (versiune preliminară)</a>

## Lecția anterioară

[Introducere în agenții AI și cazurile de utilizare a agenților](../01-intro-to-ai-agents/README.md)

## Lecția următoare

[Înțelegerea tiparelor de proiectare agentică](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->