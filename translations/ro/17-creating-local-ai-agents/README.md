# Crearea Aganților AI Locali folosind Microsoft Foundry Local și Qwen

![Crearea Aganților AI Locali](../../../translated_images/ro/lesson-17-thumbnail.f86434c595a408fc.webp)

Lecția precedentă a scalat agenții *în sus* în cloud. Aceasta îi aduce *în jos* pe o singură mașină. La final vei avea un asistent ingineresc funcțional care raționează, apelează unelte, citește fișierele tale și caută în documentația ta — **fără niciun apel de inferență în cloud.**

De ce ai vrea asta? Trei motive care apar constant în munca ingineriei reale:

- **Confidențialitate.** Codul și documentele nu părăsesc niciodată mașina. Niciun prompt, niciun fragment, niciun dată a clientului nu trece granița rețelei.
- **Cost.** Inferența locală nu are facturare pe token. Poți itera toată ziua la prețul electricității.
- **Offline.** Pe avion, într-o locație securizată sau în timpul unei pene, agentul încă funcționează.

Problema este că faci un schimb între un model frontieră în cloud și un **Model Mic de Limbaj (SLM)** care rulează pe CPU-ul, GPU-ul sau NPU-ul tău. Această lecție se referă la construirea de agenți care sunt *buni* în această limitare, în loc să pretindem că limita nu există.

## Introducere

Această lecție va acoperi:

- **Modele Mici de Limbaj (SLM-uri)** — ce sunt, unde excelează și unde nu.
- **Microsoft Foundry Local** — un runtime care descarcă și servește modele pe dispozitiv printr-un **API compatibil OpenAI**.
- **Modele Qwen care apelează funcții** — SLM-uri care produc apeluri către unelte fiabil, ceea ce face posibili agenți locali (nu doar chat local).
- **Unelte locale, RAG local și MCP local** — oferind capabilități agentului fără cloud.
- **Modele hibride** — când să păstrezi local și când să apelezi la cloud.

## Obiective de învățare

După ce vei termina această lecție, vei ști să:

- Explici compromisurile SLM-urilor și să alegi cazurile de utilizare potrivite pentru agenți locali.
- Servești un model Qwen local cu Foundry Local și să te conectezi la el prin endpoint-ul compatibil OpenAI.
- Construiești un agent care apelează unelte și rulează complet pe stația ta de lucru.
- Adaugi RAG local peste propriile tale documente folosind o bază de date vectorială locală (Chroma).
- Conectezi agentul la un server MCP local și să raționezi despre designuri hibride local/cloud.

## Cerințe preliminare

Această lecție presupune că ai terminat lecțiile anterioare și ești comfortabil cu:

- [Utilizarea uneltelor](../04-tool-use/README.md) (Lecția 4) și [Agentic RAG](../05-agentic-rag/README.md) (Lecția 5).
- [Protocoale agentice / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).

De asemenea, vei avea nevoie de:

- O stație de dezvoltare. **8 GB RAM este un minim realist**; 16 GB+ este confortabil. Un GPU sau NPU ajută, dar nu este necesar.
- **Microsoft Foundry Local** instalat (vezi secțiunea de configurare mai jos).
- Python 3.12+ și pachetele din depozitul [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`, și `chromadb` pentru această lecție.

## Modele Mici de Limbaj: Unealta Potrivită pentru Munca Locală

Un model frontieră în cloud are sute de miliarde de parametri și un centru de date în spate. Un SLM are câteva miliarde de parametri și trebuie să încapă în RAM-ul laptopului tău. Această diferență stabilește așteptări clare.

**SLM-urile sunt bune la:**

- Sarcini structurate și limitate — clasificare, extragere, sumarizare a unui document cunoscut.
- **Apelarea uneltelor** — decizia care funcție să fie apelată și cu ce argumente.
- Iterații rapide, ieftine și private pe propriile tale date.

**SLM-urile sunt mai slabe la:**

- Raționamente deschise, multi-hop pe context mare.
- Cunoștințe largi despre lume (au văzut mai puțin și uită mai mult).

Strategia câștigătoare pentru agenți locali este deci: **lasă SLM-ul să orchestreze și lasă uneltele să facă treaba grea.** Modelul nu trebuie să *cunoască* codul tău — trebuie să știe când să apeleze `read_file` și `search_docs`. Asta se potrivește direct punctelor forte ale unui SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** este un runtime ușor care descarcă, gestionează și servește modele complet pe mașina ta. Caracteristica cea mai importantă pentru noi este că expune un **endpoint HTTP compatibil OpenAI** — ceea ce înseamnă că SDK-ul OpenAI și clientul OpenAI al Microsoft Agent Framework funcționează împotriva lui cu doar o modificare a `base_url`. Tot ceea ce ai învățat despre construirea agenților se transferă direct; doar endpoint-ul se mută din cloud în `localhost`.

Foundry Local selectează automat cea mai bună versiune a unui model pentru hardware-ul tău — o versiune CPU, CUDA/GPU sau NPU — deci nu trebuie să optimizezi manual pentru fiecare mașină.

### Configurare

Instalează Foundry Local (vezi [documentația](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) pentru sistemul tău de operare), apoi confirmă că merge:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Odată ce serviciul rulează, ai un endpoint local compatibil OpenAI (de obicei `http://localhost:PORT/v1`). Notebook-ul folosește `foundry-local-sdk` pentru a descărca și încărca modelul și pentru a porni endpoint-ul, apoi citește URL-ul din SDK, deci nu trebuie să hard-codezi portul.

## Apelarea Funcțiilor Qwen: De ce Contează

Un agent este agent doar dacă poate apela unelte. Multe SLM-uri pot conversa, dar produc apeluri către unelte nesigure și malformate. Modelele **Qwen** sunt antrenate pentru apelarea funcțiilor și emit structuri de apel bine formate consecvent — exact ceea ce transformă un model de chat local într-un *agent* local.

Fluxul este bucla standard de apelare unelte pe care o cunoști deja, doar că rulează local:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG local

Căutarea în documentație este locul unde agenții locali își justifică folosirea. În loc să speri că SLM-ul a memorat documentația framework-ului tău, încorporezi acele documente într-o **bază de date vectorială locală** și îi permiți agentului să recupereze fragmentele relevante la cerere.

Folosim **Chroma**, un magazin vectorial încorporat care rulează în proces fără niciun server de gestionat. Pipeline-ul este complet local: modelul de embedding local → vectorii locali → recuperarea locală → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este același model Agentic RAG din Lecția 5 — singura schimbare este că fiecare componentă rulează pe mașina ta.

## Servere MCP locale

[MCP](../11-agentic-protocols/README.md) este un transport, nu un serviciu cloud. Un server MCP poate rula ca un proces local pe `stdio`, expunând unelte agentului tău prin protocolul standard. Astfel poți reutiliza ecosistemul în creștere de servere MCP: accesul la sistemul de fișiere, operații git, interogări baze de date — toate complet offline.

Postura de securitate este diferită față de cloud, dar nu absentă: un server MCP local încă rulează cu permisiunile utilizatorului tău, deci limitează ce poate accesa (un director de proiect, nu tot folderul home) și tratează ieșirile lui ca intrări pe care să le validezi.

## Modele hibride Cloud și Local

Local-first nu înseamnă doar local. Sistemele mature direcționează pe baza sensibilității și dificultății:

| Situație | Unde rulează |
| --- | --- |
| Cod / date sensibile, sau offline | **SLM local** |
| Sarcină simplă și limitată | **SLM local** (ieftin, rapid) |
| Raționamente multi-hop complexe pe date nesensibile | **Model cloud** |
| Totul, în timpul unei pene | **SLM local** (degradare grațioasă) |

Aceasta reflectă ideea de **rutare a modelului** din Lecția 16 — cu excepția faptului că unul dintre "modele" este acum propria ta mașină. Un design robust cade pe local când cloud-ul nu este disponibil, deci agentul se degradează în calitate în loc să eșueze complet.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Laborator Practic: Un Asistent Ingineresc Local

Deschide [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) și parcurge-l. Vei construi un **asistent ingineresc local** care rulează complet pe stația ta de lucru și poate:

1. **Apela unelte** — prin apelarea funcțiilor Qwen folosind Foundry Local.
2. **Efectua operațiuni locale pe fișiere** — lista și citire fișiere dintr-un director de proiect.
3. **Analiza cod** — raportează metrici de bază despre un fișier sursă.
4. **Căuta documentație** — RAG local peste un dosar de documentație cu Chroma.
5. **Utiliza MCP** — conectare la un server MCP local (cu o săritură grațioasă dacă nu este configurat).

Nu este folosită nicio inferență în cloud în niciun moment.

### Parcurgere

Asistentul se conectează la Foundry Local prin endpoint-ul compatibil OpenAI, deci codul agentului arată aproape identic cu lecțiile cloud — doar clientul se schimbă:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Uneltele sunt funcții Python obișnuite limitate la un director de proiect:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Observă verificarea sandbox — chiar și local, o unealtă care citește căi arbitrare este o responsabilitate. Notebook-ul păstrează fiecare unealtă limitată la un singur director rădăcină de proiect.

## Test de Cunoștințe

Testează-ți înțelegerea înainte de a trece la temă.

**1. Dă două motive concrete să rulezi un agent local în loc de în cloud.**

<details>
<summary>Răspuns</summary>

Oricare două dintre: **confidențialitate** (codul și datele nu părăsesc mașina), **cost** (fără facturare pe token în inferență) și **capabilitate offline** (funcționează fără rețea — pe avion, într-o locație securizată sau în timpul unei pene). Constrângerile de reglementare/compliance care interzic trimiterea datelor off-device sunt un motiv frecvent pentru confidențialitate.
</details>

**2. Care este diviziunea de muncă recomandată între un SLM și uneltele lui într-un agent local și de ce?**

<details>
<summary>Răspuns</summary>

Lasă SLM-ul să **orchestraeze** (să decidă ce unealtă să apeleze și cu ce argumente) și lasă **uneltele să facă treaba grea** (citirea fișierelor, recuperarea docurilor, calculul rezultatelor). SLM-urile sunt puternice în decizii limitate precum selecția uneltei, dar mai slabe în cunoștințe largi și raționament multi-hop lung, deci să te bazezi pe unelte le joacă în punctele forte.
</details>

**3. Ce face posibilă reutilizarea codului de agenți cloud cu Foundry Local?**

<details>
<summary>Răspuns</summary>

Foundry Local expune un **endpoint HTTP compatibil OpenAI**. SDK-ul OpenAI și clientul OpenAI din Agent Framework îl folosesc schimbând doar `base_url` (și folosind o cheie API locală de tip placeholder). Tot restul codului agentului rămâne la fel.
</details>

**4. De ce folosim specific un model Qwen pentru apelarea funcțiilor, în loc de orice SLM?**

<details>
<summary>Răspuns</summary>

Pentru că un agent trebuie să producă apeluri **unelte** fiabile și bine formate. Multe SLM-uri pot conversa dar emit structuri de apel deformate sau inconsistente. Modelele Qwen sunt antrenate pentru apelare funcții și produc apeluri consistente de unelte, ceea ce transformă un model chat local într-un agent local funcțional.
</details>

**5. În pipeline-ul RAG local, care componente rulează pe mașină?**

<details>
<summary>Răspuns</summary>

Toate: modelul de embedding, baza de date vectorială (Chroma, pe disc), pasul de recuperare și SLM-ul. Documentele sunt încorporate local, stocate local, recuperate local și raționate de un model local — niciun component nu atinge cloud-ul.
</details>

**6. Un server MCP local rulează pe mașina ta. Îl face asta automat sigur? Ce precauție ar trebui să iei în continuare?**

<details>
<summary>Răspuns</summary>

Nu. Un server MCP local rulează cu permisiunile utilizatorului tău, deci poate accesa orice poți și tu. Limitează-l la ce are nevoie (de exemplu, un singur director de proiect în loc întregul folder home) și tratează ieșirile lui ca intrări pe care să le validezi înainte să acționezi pe baza lor.
</details>

**7. Descrie o regulă de rutare hibridă rezonabilă care să includă un model local.**

<details>
<summary>Răspuns</summary>

Direcționează cererile sensibile sau offline către SLM-ul local; sarcinile simple limitate către SLM local pentru viteză și cost; raționamente multi-hop dificile pe date nesensibile către un model cloud; iar în lipsa cloud-ului, revino la SLM local astfel încât agentul să se degradeze grațios în loc să eșueze. Aceasta este rutarea modelului (Lecția 16) cu propria mașină ca unul dintre modele.
</details>

**8. Care este o valoare realistă minimă de RAM pentru rularea agentului local din această lecție și ce îți aduce mai mult RAM?**

<details>
<summary>Răspuns</summary>

În jur de **8 GB** este un minim realist; 16 GB+ este confortabil. Mai mult RAM îți permite să rulezi modele mai mari, mai capabile și să păstrezi mai mult context în memorie. Un GPU sau NPU accelerează inferența, dar nu este necesar — Foundry Local selectează o versiune CPU când nu există accelerator disponibil.
</details>

## Temă

Extinde asistentul ingineresc local într-un **recenzor local de documentație** pentru un proiect mic ales de tine (folosește unul dintre folderele de lecții din acest repo dacă vrei).

Predarea ta ar trebui să:

1. **Indexeze un folder real docs/cod** în Chroma (cel puțin cinci fișiere).
2. **Adaugă un instrument `find_todos`** care scanează proiectul pentru comentarii `TODO`/`FIXME` și le returnează cu numele fișierului și numărul liniei — păstrând aceeași verificare sandbox ca `read_file`.
3. **Pune agentului trei întrebări** care îl forțează să combine instrumentele: o întrebare pur RAG, una care necesită citirea unui fișier specific și una care necesită găsirea TODO-urilor.
4. **Măsoară-l**: cronometrează fiecare dintre cele trei răspunsuri și notează-le într-o celulă markdown. Comentează dacă latența este acceptabilă pentru fluxul tău de lucru vizat.

Apoi scrie un paragraf scurt despre **ce ai muta în cloud și ce ai păstra local** pentru acest evaluator și de ce. Ești evaluat pe baza faptului dacă componentele locale sunt conectate corect și dacă raționamentul tău hibrid este solid — nu pe calitatea modelului.

## Rezumat

În această lecție ai construit un agent care rulează integral pe mașina ta:

- **SLM-urile** schimbă amplitudinea în favoarea confidențialității, costului și funcționării offline — și excelează când **orchestratează instrumente** în loc să dețină tot cunoștințele.
- **Foundry Local** deservește modele pe dispozitiv în spatele unui **endpoint compatibil OpenAI**, astfel încât codul agentului tău din cloud se transferă cu o schimbare de o singură linie.
- **Modelele Qwen pentru apelarea funcțiilor** fac posibil un apel local de instrumente fiabil — și prin urmare *agenții* locali.
- **RAG local** (Chroma) și **MCP local** oferă agentului capacitate fără a părăsi mașina.
- **Modelele hibride** îți permit să direcționezi după sensibilitate și dificultate, cu localul ca soluție de rezervă elegantă.

Aceasta încheie arcul de implementare: Lecția 16 a scalat agenții în Microsoft Foundry, iar această lecție i-a scalat înapoi pe o singură stație de lucru. Lecția următoare se concentrează pe menținerea siguranței agenților implementați.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Documentația Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentația pentru apelarea funcțiilor Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolul de Context al Modelului (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Baza de date vectorială Chroma</a>

## Lecția precedentă

[Implementarea agenților scalabili](../16-deploying-scalable-agents/README.md)

## Lecția următoare

[Asigurarea agenților AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->