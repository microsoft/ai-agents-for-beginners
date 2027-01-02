[![Cum să proiectați agenți IA buni](../../../translated_images/ro/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Modelul de proiectare Utilizarea instrumentelor

Instrumentele sunt interesante deoarece permit agenților IA să aibă o gamă mai largă de capabilități. În loc ca agentul să aibă un set limitat de acțiuni pe care le poate efectua, adăugarea unui instrument îi permite acum să efectueze o gamă largă de acțiuni. În acest capitol, vom analiza Modelul de proiectare Utilizarea instrumentelor, care descrie modul în care agenții IA pot folosi anumite instrumente pentru a-și atinge obiectivele.

## Introducere

În această lecție, vom răspunde la următoarele întrebări:

- Ce este modelul de proiectare pentru utilizarea instrumentelor?
- În ce cazuri de utilizare poate fi aplicat?
- Care sunt elementele/componentele de bază necesare pentru implementarea modelului de proiectare?
- Care sunt considerațiile speciale pentru utilizarea modelului de proiectare Utilizarea instrumentelor la crearea unor agenți IA de încredere?

## Obiective de învățare

După finalizarea acestei lecții, veți putea:

- Defini Modelul de proiectare Utilizarea instrumentelor și scopul acestuia.
- Identifica cazurile de utilizare în care se aplică Modelul de proiectare Utilizarea instrumentelor.
- Înțelege elementele-cheie necesare pentru implementarea modelului de proiectare.
- Recunoaște aspectele de care trebuie să țineți cont pentru a asigura încrederea în agenții IA care folosesc acest model de proiectare.

## Ce este Modelul de proiectare Utilizarea instrumentelor?

Modelul **de proiectare Utilizarea instrumentelor** se concentrează pe oferirea către LLM-uri a capacității de a interacționa cu instrumente externe pentru a atinge obiective specifice. Instrumentele sunt cod care poate fi executat de un agent pentru a efectua acțiuni. Un instrument poate fi o funcție simplă, cum ar fi un calculator, sau un apel API către un serviciu terț, cum ar fi un serviciu de verificare a prețurilor acțiunilor sau de prognoză meteo. În contextul agenților IA, instrumentele sunt concepute pentru a fi executate de agenți ca răspuns la **apelurile de funcții generate de model**.

## În ce cazuri de utilizare poate fi aplicat?

Agenții IA pot folosi instrumente pentru a îndeplini sarcini complexe, a prelua informații sau a lua decizii. Modelul de proiectare pentru utilizarea instrumentelor este folosit adesea în scenarii care necesită interacțiuni dinamice cu sisteme externe, cum ar fi baze de date, servicii web sau interpretoare de cod. Această capacitate este utilă într-o serie de cazuri de utilizare, printre care:

- **Preluarea dinamică a informațiilor:** Agenții pot interoga API-uri sau baze de date externe pentru a prelua date actualizate (de exemplu, interogarea unei baze de date SQLite pentru analiza datelor, preluarea prețurilor acțiunilor sau a informațiilor meteo).
- **Executarea și interpretarea codului:** Agenții pot executa cod sau scripturi pentru a rezolva probleme matematice, a genera rapoarte sau a efectua simulări.
- **Automatizarea fluxurilor de lucru:** Automatizarea fluxurilor de lucru repetitive sau cu mai mulți pași prin integrarea unor instrumente precum planificatoare de sarcini, servicii de e-mail sau fluxuri de date.
- **Asistență pentru clienți:** Agenții pot interacționa cu sisteme CRM, platforme de gestionare a tichetelor sau baze de cunoștințe pentru a rezolva solicitările utilizatorilor.
- **Generarea și editarea conținutului:** Agenții pot folosi instrumente precum verificatoare gramaticale, rezumatoare de text sau evaluatoare de siguranță a conținutului pentru a ajuta la crearea conținutului.

## Care sunt elementele/componentele de bază necesare pentru implementarea modelului de proiectare pentru utilizarea instrumentelor?

Aceste componente de bază permit agentului IA să efectueze o gamă largă de sarcini. Să analizăm elementele-cheie necesare pentru implementarea Modelului de proiectare Utilizarea instrumentelor:

- **Scheme de/funcții/instrumente**: Definiții detaliate ale instrumentelor disponibile, inclusiv numele funcției, scopul, parametrii obligatorii și rezultatele așteptate. Aceste scheme îi permit LLM-ului să înțeleagă ce instrumente sunt disponibile și cum să formuleze solicitări valide.

- **Logica de executare a funcțiilor**: Stabilește cum și când sunt invocate instrumentele în funcție de intenția utilizatorului și de contextul conversației. Aceasta poate include module de planificare, mecanisme de rutare sau fluxuri condiționale care determină dinamic utilizarea instrumentelor.

- **Sistemul de gestionare a mesajelor**: Componente care gestionează fluxul conversațional dintre intrările utilizatorului, răspunsurile LLM-ului, apelurile către instrumente și rezultatele acestora.

- **Cadru de integrare a instrumentelor**: Infrastructura care conectează agentul la diverse instrumente, fie că sunt funcții simple, fie servicii externe complexe.

- **Gestionarea erorilor și validarea**: Mecanisme pentru gestionarea eșecurilor la executarea instrumentelor, validarea parametrilor și tratarea răspunsurilor neașteptate.

- **Gestionarea stării**: Urmărește contextul conversației, interacțiunile anterioare cu instrumentele și datele persistente pentru a asigura consecvența în interacțiunile cu mai multe schimburi.

În continuare, să analizăm/apelarea funcțiilor/instrumentelor în detaliu.
 
### Apelarea/funcțiilor/instrumentelor

Apelarea funcțiilor este principala modalitate prin care permitem modelelor lingvistice mari ((LLM-uri)) să interacționeze cu instrumentele. Veți vedea adesea termenii „funcție” și „instrument” folosiți interschimbabil, deoarece „funcțiile” (sunt blocuri de cod reutilizabile) care reprezintă „instrumentele” folosite de agenți pentru a îndeplini sarcini. Pentru ca codul unei funcții să fie invocat, un LLM trebuie să compare solicitarea utilizatorului cu descrierea funcției. Pentru aceasta, către LLM este trimisă o schemă care conține descrierile tuturor funcțiilor disponibile. Apoi, LLM-ul selectează funcția cea mai potrivită pentru sarcină și îi returnează numele și argumentele. Funcția selectată este invocată, răspunsul ei este trimis înapoi către LLM, care folosește informațiile pentru a răspunde solicitării utilizatorului.

Pentru ca dezvoltatorii să implementeze apelarea funcțiilor pentru agenți, sunt necesare:

1. Un model LLM care acceptă apelarea funcțiilor
2. O schemă care conține descrierile funcțiilor
3. Codul pentru fiecare funcție descrisă

Să folosim exemplul obținerii orei curente într-un oraș pentru a ilustra:

1. **Inițializați un LLM care acceptă apelarea funcțiilor:**

    Nu toate modelele acceptă apelarea funcțiilor, așa că este important să verificați dacă LLM-ul pe care îl folosiți o acceptă.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> acceptă apelarea funcțiilor. Putem începe prin inițializarea clientului OpenAI pentru Azure OpenAI **Responses API** (endpoint-ul stabil `/openai/v1/` — nu este necesar niciun `api_version` —). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Creați o schemă de funcție**:

    În continuare, vom defini o schemă JSON care conține numele funcției, o descriere a ceea ce face funcția, precum și numele și descrierile parametrilor acesteia.
    Apoi vom transmite această schemă clientului creat anterior, împreună cu solicitarea utilizatorului de a afla ora din San Francisco. Este important de reținut că rezultatul este un **apel de instrument** și nu **răspunsul final** la întrebare. După cum am menționat anterior, LLM-ul returnează numele funcției selectate pentru sarcină și argumentele care îi vor fi transmise.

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

    Acum, că LLM-ul a ales funcția care trebuie executată, trebuie implementat și executat codul care îndeplinește sarcina.
    Putem implementa în Python codul pentru a obține ora curentă. De asemenea, va trebui să scriem codul pentru a extrage numele și argumentele din response_message pentru a obține rezultatul final.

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

Apelarea funcțiilor este esențială pentru majoritatea, dacă nu chiar pentru toate proiectele de utilizare a instrumentelor de către agenți; totuși, implementarea ei de la zero poate fi uneori dificilă.
După cum am învățat în [Lecția 2](../../../02-explore-agentic-frameworks) cadrele agentice ne oferă componente de bază predefinite pentru implementarea utilizării instrumentelor.
 
## Exemple de utilizare a instrumentelor cu cadre agentice

Iată câteva exemple despre cum puteți implementa Modelul de proiectare Utilizarea instrumentelor folosind diferite cadre agentice:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> este un cadru IA cu sursă deschisă pentru construirea agenților IA. Simplifică procesul de utilizare a apelării funcțiilor, permițându-vă să definiți instrumente ca funcții Python cu decoratorul `@tool` . Cadrul gestionează comunicarea dus-întors dintre model și codul dvs. De asemenea, oferă acces la instrumente predefinite, precum File Search și Code Interpreter, prin `FoundryChatClient`.

Diagrama următoare ilustrează procesul de apelare a funcțiilor cu Microsoft Agent Framework:

![apelarea funcțiilor](../../../translated_images/ro/functioncalling-diagram.a84006fc287f6014.webp)

În Microsoft Agent Framework, instrumentele sunt definite ca funcții decorate. Putem transforma `get_current_time` funcția prezentată anterior într-un instrument folosind decoratorul `@tool` . Cadrul va serializa automat funcția și parametrii acesteia, creând schema care va fi trimisă LLM-ului.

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

Instrumentele nu trebuie să fie funcții din propriul cod. Un server care folosește Model Context Protocol ((MCP, prezentat în [Lecția 11](../11-agentic-protocols/README.md)) ) își publică instrumentele împreună cu schemele aferente, iar cadrul le poate încărca în același mod în care serializează o funcție decorată. `MCPStreamableHTTPTool` se conectează la un astfel de server prin HTTP, citește schemele instrumentelor și le pune la dispoziția modelului alături de orice instrumente locale.

Exemplul de mai jos folosește serverul de căutare web găzduit de <a href="https://keenable.ai" target="_blank">Keenable</a>. Este gratuit și nu necesită cont sau cheie API (solicitările sunt limitate în funcție de adresa IP), așa că singurele acreditări de care aveți nevoie sunt cele pentru modelul dvs. Ca în cazul oricărui instrument la distanță, interogările formulate de model sunt trimise către serverul respectiv.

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

Serverul publică două instrumente: `search_web_pages` și `fetch_page_content`. Când o întrebare necesită informații actuale, modelul apelează `search_web_pages`, primește titluri, adrese URL și fragmente de text și își formulează răspunsul pe baza acestora, urmând aceeași buclă ca în `get_current_time` exemplul de mai sus.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) este un serviciu gestionat, nu un al doilea cadru agentic. Contează unde rulează un instrument: Foundry execută instrumente găzduite, precum Code Interpreter, în timp ce aplicația dvs. trebuie să execute un apel de funcție personalizat și să-i returneze rezultatul. O conversație poate păstra istoricul între schimburi; API-ul clasic/run pentru thread nu este necesar.

Imaginați-vă un analist de vânzări la Contoso. O funcție locală ar putea prelua cifrele de vânzări autorizate. Apoi, un instrument găzduit ar putea analiza aceste cifre fără să ruleze cod generat de model pe stația de lucru a analistului.

![Agentic Service în acțiune](../../../translated_images/ro/agent-service-in-action.34fb465c9a84659e.webp)

Exemplul următor izolează etapa de analiză folosind cifre sintetice. Apelează direct Responses API al proiectului, fără a crea un agent persistent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) necesită un model și o regiune acceptate și poate implica un cost separat pentru container. Nu este **necesar** pentru notebookul lecției.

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

## Care sunt considerațiile speciale pentru utilizarea modelului de proiectare Utilizarea instrumentelor la crearea unor agenți IA de încredere?

O preocupare frecventă legată de SQL generat dinamic de LLM-uri este securitatea, în special riscul de injectare SQL sau de acțiuni rău intenționate, cum ar fi ștergerea ori modificarea bazei de date. Deși aceste preocupări sunt întemeiate, ele pot fi atenuate eficient prin configurarea corespunzătoare a permisiunilor de acces la baza de date. Pentru majoritatea bazelor de date, aceasta presupune configurarea bazei de date cu acces doar pentru citire. Pentru servicii de baze de date precum PostgreSQL sau Azure SQL, aplicației trebuie să i se atribuie rolul (SELECT) cu acces doar pentru citire.

Rularea aplicației într-un mediu securizat sporește și mai mult protecția. În scenariile de întreprindere, datele sunt de obicei extrase și transformate din sisteme operaționale într-o bază de date sau un depozit de date cu acces doar pentru citire și cu o schemă ușor de folosit. Astfel, datele rămân securizate și optimizate pentru performanță și accesibilitate, iar aplicația are acces restricționat, doar pentru citire.

## Exemple de cod

Finalizați configurarea notebookului [Foundry](../00-course-setup/README.md#verify-your-setup). Notebookul Python folosește funcții locale pentru instrumente; nu are nevoie de un server de instrumente la distanță sau de o cheie API pentru model.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Mai aveți întrebări despre modelele de proiectare pentru utilizarea instrumentelor?

Alăturați-vă pe [Discordul Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la orele de consultații și a primi răspunsuri la întrebările despre agenții IA.

## Resurse suplimentare

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Atelierul Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Atelierul Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Prezentare generală Microsoft Agent Framework</a>

## Testarea rapidă a acestui agent (Opțional)

După ce învățați să implementați agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), puteți testa rapid dacă agentul din această lecție `TravelToolAgent` (mai apelează instrumentele și răspunde?) folosind [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consultați [`tests/README.md`](../tests/README.md) pentru a afla cum să-l rulați.

## Lecția anterioară

[Înțelegerea modelelor de proiectare agentică](../03-agentic-design-patterns/README.md)

## Lecția următoare

[RAG agentic](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->