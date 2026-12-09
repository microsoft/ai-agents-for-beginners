[![Cum să proiectezi agenți AI buni](../../../translated_images/ro/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Fă clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Tiparul de proiectare pentru utilizarea instrumentelor

Instrumentele sunt interesante deoarece le oferă agenților AI o gamă mai largă de capabilități. În loc să aibă un set limitat de acțiuni pe care le poate efectua, agentul poate realiza o gamă largă de acțiuni prin adăugarea unui instrument. În acest capitol, vom analiza tiparul de proiectare pentru utilizarea instrumentelor, care descrie modul în care agenții AI pot folosi instrumente specifice pentru a-și atinge obiectivele.

## Introducere

În această lecție, ne propunem să răspundem la următoarele întrebări:

- Ce este tiparul de proiectare pentru utilizarea instrumentelor?
- În ce cazuri de utilizare poate fi aplicat?
- Care sunt elementele/componentele necesare pentru implementarea tiparului de proiectare?
- Care sunt aspectele speciale de luat în considerare atunci când folosim tiparul de proiectare pentru utilizarea instrumentelor pentru a construi agenți AI de încredere?

## Obiective de învățare

După finalizarea acestei lecții, vei putea să:

- Definești tiparul de proiectare pentru utilizarea instrumentelor și scopul acestuia.
- Identifici cazurile de utilizare în care se aplică tiparul de proiectare pentru utilizarea instrumentelor.
- Înțelegi elementele esențiale necesare pentru implementarea tiparului de proiectare.
- Recunoști aspectele care contribuie la asigurarea fiabilității agenților AI care folosesc acest tipar de proiectare.

## Ce este tiparul de proiectare pentru utilizarea instrumentelor?

Tiparul numit **tiparul de proiectare pentru utilizarea instrumentelor** se concentrează pe oferirea posibilității ca modelele LLM să interacționeze cu instrumente externe pentru a atinge obiective specifice. Instrumentele sunt secvențe de cod pe care un agent le poate executa pentru a efectua acțiuni. Un instrument poate fi o funcție simplă, precum un calculator, sau un apel API către un serviciu terț, precum cel de căutare a prețurilor acțiunilor sau de prognoză meteo. În contextul agenților AI, instrumentele sunt concepute pentru a fi executate de agenți ca răspuns la **apeluri de funcții generate de model**.

## În ce cazuri de utilizare poate fi aplicat?

Agenții AI pot folosi instrumente pentru a finaliza sarcini complexe, a prelua informații sau a lua decizii. Tiparul de proiectare pentru utilizarea instrumentelor este folosit frecvent în scenarii care necesită interacțiune dinamică cu sisteme externe, precum baze de date, servicii web sau interpretoare de cod. Această capacitate este utilă în numeroase cazuri de utilizare, printre care:

- **Preluarea dinamică a informațiilor:** Agenții pot interoga API-uri externe sau baze de date pentru a prelua date actualizate (de exemplu, interogarea unei baze de date SQLite pentru analiza datelor, preluarea prețurilor acțiunilor sau a informațiilor meteo).
- **Executarea și interpretarea codului:** Agenții pot executa cod sau scripturi pentru a rezolva probleme matematice, a genera rapoarte sau a efectua simulări.
- **Automatizarea fluxurilor de lucru:** Automatizarea fluxurilor de lucru repetitive sau cu mai multe etape prin integrarea unor instrumente precum planificatoare de sarcini, servicii de e-mail sau fluxuri de date.
- **Asistență pentru clienți:** Agenții pot interacționa cu sisteme CRM, platforme de gestionare a tichetelor sau baze de cunoștințe pentru a soluționa solicitările utilizatorilor.
- **Generarea și editarea conținutului:** Agenții pot folosi instrumente precum verificatoare gramaticale, instrumente de rezumare a textului sau evaluatoare ale siguranței conținutului pentru a ajuta la crearea de conținut.

## Care sunt elementele/componentele necesare pentru implementarea tiparului de proiectare pentru utilizarea instrumentelor?

Aceste componente îi permit agentului AI să efectueze o gamă largă de sarcini. Să analizăm elementele esențiale necesare pentru implementarea tiparului de proiectare pentru utilizarea instrumentelor:

- **Scheme de funcții/instrumente**: Definiții detaliate ale instrumentelor disponibile, inclusiv numele și scopul funcției, parametrii necesari și rezultatele așteptate. Aceste scheme îi permit modelului LLM să înțeleagă ce instrumente sunt disponibile și cum să construiască cereri valide.

- **Logica de executare a funcțiilor**: Guvernează modul și momentul invocării instrumentelor în funcție de intenția utilizatorului și de contextul conversației. Aceasta poate include module de planificare, mecanisme de rutare sau fluxuri condiționale care determină dinamic utilizarea instrumentelor.

- **Sistem de gestionare a mesajelor**: Componente care gestionează fluxul conversației între intrările utilizatorului, răspunsurile modelului LLM, apelurile instrumentelor și rezultatele acestora.

- **Cadru de integrare a instrumentelor**: Infrastructură care conectează agentul la diverse instrumente, fie că sunt funcții simple sau servicii externe complexe.

- **Gestionarea erorilor și validarea**: Mecanisme pentru gestionarea erorilor de executare a instrumentelor, validarea parametrilor și tratarea răspunsurilor neașteptate.

- **Gestionarea stării**: Urmărește contextul conversației, interacțiunile anterioare cu instrumentele și datele persistente pentru a asigura consecvența interacțiunilor cu mai multe schimburi de mesaje.

În continuare, să analizăm mai detaliat apelarea funcțiilor/instrumentelor.
 
### Apelarea funcțiilor/instrumentelor

Apelarea funcțiilor este principala modalitate prin care le permitem modelelor lingvistice mari (LLM) să interacționeze cu instrumente. Vei vedea adesea că termenii „funcție” și „instrument” sunt folosiți interschimbabil, deoarece „funcțiile” (blocuri de cod reutilizabil) sunt „instrumentele” pe care agenții le folosesc pentru a îndeplini sarcini. Pentru a invoca codul unei funcții, un model LLM trebuie să compare cererea utilizatorului cu descrierea funcției. În acest scop, modelului LLM i se trimite o schemă care conține descrierile tuturor funcțiilor disponibile. Modelul LLM selectează apoi funcția cea mai potrivită pentru sarcină și returnează numele și argumentele acesteia. Funcția selectată este invocată, iar răspunsul ei este trimis înapoi modelului LLM, care folosește informațiile pentru a răspunde cererii utilizatorului.

Pentru a implementa apelarea funcțiilor pentru agenți, dezvoltatorii au nevoie de:

1. Un model LLM care acceptă apelarea funcțiilor
2. O schemă care conține descrierile funcțiilor
3. Codul pentru fiecare funcție descrisă

Să folosim exemplul obținerii orei curente dintr-un oraș pentru a ilustra acest lucru:

1. **Inițializează un model LLM care acceptă apelarea funcțiilor:**

    Nu toate modelele acceptă apelarea funcțiilor, așadar este important să verifici dacă modelul LLM pe care îl folosești acceptă această funcționalitate.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> acceptă apelarea funcțiilor. Putem începe prin inițializarea clientului OpenAI pentru Azure OpenAI **Responses API** (endpointul stabil `/openai/v1/` — nu este necesar `api_version` pentru a-l folosi). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Creează o schemă de funcție**:

    În continuare, vom defini o schemă JSON care conține numele funcției, o descriere a ceea ce face aceasta, precum și numele și descrierile parametrilor funcției.
    Vom prelua apoi această schemă și o vom transmite clientului creat anterior, împreună cu cererea utilizatorului de a afla ora din San Francisco. Este important de observat că se returnează un **apel de instrument** și **nu** răspunsul final la întrebare. Așa cum am menționat anterior, modelul LLM returnează numele funcției selectate pentru sarcină și argumentele care îi vor fi transmise.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Codul funcției necesar pentru îndeplinirea sarcinii:**

    Acum că modelul LLM a ales funcția care trebuie rulată, codul care îndeplinește sarcina trebuie implementat și executat.
    Putem implementa în Python codul pentru obținerea orei curente. De asemenea, va trebui să scriem codul pentru a extrage numele și argumentele din response_message pentru a obține rezultatul final.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Apelarea funcțiilor se află în centrul majorității, dacă nu al tuturor proiectelor de utilizare a instrumentelor de către agenți, însă implementarea sa de la zero poate fi uneori dificilă.
Așa cum am învățat în [Lecția 2](../../../02-explore-agentic-frameworks) cadrele pentru agenți ne oferă componente predefinite pentru implementarea utilizării instrumentelor.
 
## Exemple de utilizare a instrumentelor cu cadre pentru agenți

Iată câteva exemple despre cum poți implementa tiparul de proiectare pentru utilizarea instrumentelor folosind diferite cadre pentru agenți:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> este un cadru AI open-source pentru construirea agenților AI. Simplifică procesul de apelare a funcțiilor, permițându-ți să definești instrumentele ca funcții Python cu ajutorul decoratorului `@tool` . Cadrul gestionează comunicarea în ambele sensuri dintre model și codul tău. De asemenea, oferă acces la instrumente predefinite precum File Search și Code Interpreter prin `FoundryChatClient`.

Diagrama următoare ilustrează procesul de apelare a funcțiilor cu Microsoft Agent Framework:

![apelarea funcțiilor](../../../translated_images/ro/functioncalling-diagram.a84006fc287f6014.webp)

În Microsoft Agent Framework, instrumentele sunt definite ca funcții decorate. Putem transforma funcția `get_current_time` pe care am văzut-o anterior într-un instrument folosind decoratorul `@tool` . Cadrul va serializa automat funcția și parametrii acesteia, creând schema care va fi trimisă modelului LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Instrumente de pe un server MCP

Instrumentele nu trebuie să fie neapărat funcții din propriul cod. Un server care utilizează Model Context Protocol (MCP, prezentat în [Lecția 11](../11-agentic-protocols/README.md)) își publică instrumentele împreună cu schemele lor, iar cadrul le poate încărca în același mod în care serializează o funcție decorată. `MCPStreamableHTTPTool` se conectează la un astfel de server prin HTTP, citește schemele instrumentelor și le oferă modelului alături de orice instrumente locale.

Exemplul de mai jos folosește serverul de căutare web găzduit de <a href="https://keenable.ai" target="_blank">Keenable</a>. Acesta poate fi folosit gratuit, fără cont sau cheie API (numărul de cereri este limitat pentru fiecare adresă IP), așadar singurele date de autentificare necesare sunt cele pentru modelul tău. Ca în cazul oricărui instrument la distanță, interogările scrise de model sunt trimise către acel server.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Serverul publică două instrumente, `search_web_pages` și `fetch_page_content`. Când o întrebare necesită informații actualizate, modelul apelează `search_web_pages`, primește titluri, URL-uri și fragmente de text și își formulează răspunsul pe baza acestora, urmând același ciclu ca în exemplul `get_current_time` de mai sus.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) este un serviciu gestionat, nu un al doilea cadru pentru agenți. Locul în care rulează un instrument contează: Foundry execută instrumente găzduite precum Code Interpreter, în timp ce aplicația ta trebuie să execute apelul unei funcții personalizate și să returneze rezultatul. O conversație poate păstra istoricul între schimburile de mesaje; API-ul clasic thread/run nu este necesar.

Imaginează-ți un analist de vânzări la Contoso. O funcție locală ar putea prelua cifrele de vânzări autorizate. Un instrument găzduit ar putea apoi să analizeze acele cifre fără a rula cod generat de model pe stația de lucru a analistului.

![Serviciul pentru agenți în acțiune](../../../translated_images/ro/agent-service-in-action.34fb465c9a84659e.webp)

Exemplul următor izolează etapa de analiză folosind cifre sintetice. Acesta apelează direct Responses API al proiectului, fără a crea un agent persistent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) necesită un model și o regiune acceptate și poate genera o taxă separată pentru container. Acesta **nu** este necesar pentru notebookul lecției.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Care sunt aspectele speciale de luat în considerare atunci când folosim tiparul de proiectare pentru utilizarea instrumentelor pentru a construi agenți AI de încredere?

O preocupare frecventă legată de instrucțiunile SQL generate dinamic de modelele LLM este securitatea, în special riscul de injecție SQL sau de acțiuni rău intenționate, precum ștergerea ori modificarea neautorizată a bazei de date. Deși aceste preocupări sunt justificate, ele pot fi atenuate eficient prin configurarea corespunzătoare a permisiunilor de acces la baza de date. Pentru majoritatea bazelor de date, aceasta presupune configurarea accesului doar pentru citire. Pentru servicii de baze de date precum PostgreSQL sau Azure SQL, aplicației ar trebui să i se atribuie un rol numai pentru citire (SELECT) .

Rularea aplicației într-un mediu securizat îmbunătățește și mai mult protecția. În scenariile de întreprindere, datele sunt de obicei extrase și transformate din sistemele operaționale într-o bază de date numai pentru citire sau într-un depozit de date cu o schemă ușor de utilizat. Această abordare asigură securitatea datelor, optimizarea lor pentru performanță și accesibilitate, precum și accesul restricționat, numai pentru citire, al aplicației.

## Exemple de cod

Finalizează [configurarea notebookului Foundry](../00-course-setup/README.md#verify-your-setup). Notebookul Python folosește funcții locale ca instrumente; nu are nevoie de un server de instrumente la distanță sau de o cheie API pentru model.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Mai ai întrebări despre tiparele de proiectare pentru utilizarea instrumentelor?

Alătură-te comunității [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a cunoaște alți cursanți, a participa la sesiuni de întrebări și răspunsuri și a primi răspunsuri la întrebările tale despre agenții AI.

## Resurse suplimentare

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Atelier Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Atelier Contoso Creative Writer pentru sisteme multi-agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prezentare generală Microsoft Agent Framework</a>

## Testarea preliminară a acestui agent (Opțional)

După ce înveți să implementezi agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), poți testa preliminar agentul acestei lecții, `TravelToolAgent` (își mai apelează instrumentele și oferă răspunsuri?) cu [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consultă [`tests/README.md`](../tests/README.md) pentru a afla cum să îl rulezi.

## Lecția anterioară

[Înțelegerea tiparelor de proiectare pentru agenți](../03-agentic-design-patterns/README.md)

## Lecția următoare

[RAG agentic](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->