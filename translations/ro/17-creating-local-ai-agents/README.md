# Crearea agenților IA locali folosind Microsoft Foundry Local și Qwen

![Crearea agenților IA locali](../../../translated_images/ro/lesson-17-thumbnail.f86434c595a408fc.webp)

Lecția anterioară a dus agenții *în sus* în cloud. Aceasta îi aduce *în jos* pe o singură mașină. La final, vei avea un asistent de inginerie funcțional, care raționează, apelează instrumente, îți citește fișierele și caută în documentația ta — **fără niciun apel de inferență în cloud.**

De ce ți-ai dori asta? Iată trei motive care apar constant în activitatea reală de inginerie:

- **Confidențialitate.** Codul și documentele nu părăsesc niciodată mașina. Niciun prompt, fragment de cod sau date despre clienți nu trec granița rețelei.
- **Cost.** Inferența locală nu are costuri per token. Poți itera toată ziua, plătind doar energia electrică.
- **Offline.** În avion, într-o unitate securizată sau în timpul unei întreruperi, agentul funcționează în continuare.

Dezavantajul este că înlocuiești un model cloud de ultimă generație cu un **model lingvistic de dimensiuni reduse (SLM)** care rulează pe CPU, GPU sau NPU. Această lecție este despre crearea unor agenți care sunt *buni* în aceste condiții, în loc să pretindă că ele nu există.

## Introducere

În această lecție vei afla despre:

- **Modele lingvistice de dimensiuni reduse (SLM-uri)** — ce sunt, la ce excelează și la ce nu.
- **Microsoft Foundry Local** — un mediu de execuție care descarcă și servește modele pe dispozitiv printr-un **API compatibil cu OpenAI**.
- **Modele Qwen cu apelare de funcții** — SLM-uri care generează în mod fiabil apeluri de instrumente, ceea ce face posibil ca agenții locali *agenți* (nu doar chat local) să devină realitate.
- **Instrumente locale, RAG local și MCP local** — oferindu-i agentului capabilități fără cloud.
- **Modele hibride** — când să păstrezi totul local și când să apelezi la cloud.

## Obiective de învățare

După finalizarea acestei lecții, vei ști cum să:

- Explici compromisurile implicate de SLM-uri și să alegi cazuri de utilizare potrivite pentru agenți locali.
- Servești local un model Qwen cu Foundry Local și să te conectezi la el prin endpointul compatibil cu OpenAI.
- Construiești un agent cu apelare de instrumente, care rulează integral pe stația ta de lucru.
- Adaugi RAG local peste propriile documente folosind o bază de date vectorială locală (Chroma).
- Conectezi agentul la un server MCP local și să raționezi despre arhitecturi hibride locale//cloud.

## Cerințe preliminare

Această lecție presupune că ai parcurs lecțiile anterioare și că te simți confortabil cu:

- [Utilizarea instrumentelor](../04-tool-use/README.md) (Lecția 4) și [RAG agentic](../05-agentic-rag/README.md) (Lecția 5).
- [Protocoale agentice / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).

De asemenea, vei avea nevoie de:

- O stație de lucru pentru dezvoltare. **8 GB de RAM reprezintă un minim realist**; 16 GB sau mai mult oferă o experiență confortabilă. Un GPU sau NPU ajută, dar nu este obligatoriu.
- **Microsoft Foundry Local** instalat (consultă secțiunea de configurare de mai jos).
- Python 3.12+ și pachetele din depozit [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`și `chromadb` pentru această lecție.

## Modele lingvistice de dimensiuni reduse: instrumentul potrivit pentru activitatea locală

Un model cloud de ultimă generație are sute de miliarde de parametri și un centru de date în spate. Un SLM are câteva miliarde de parametri și trebuie să încapă în memoria RAM a laptopului tău. Această diferență stabilește așteptări clare.

**SLM-urile sunt bune la:**

- Sarcini structurate și bine delimitate — clasificare, extragere, rezumarea unui document cunoscut.
- **Apelarea instrumentelor** — deciderea funcției care trebuie apelată și a argumentelor care trebuie folosite.
- Iterare rapidă, ieftină și privată pe propriile date.

**SLM-urile sunt mai slabe la:**

- Raționament deschis, cu mai mulți pași, pe un context amplu.
- Cunoștințe generale despre lume (au văzut mai puține informații și uită mai multe).

Prin urmare, strategia câștigătoare pentru agenții locali este: **lasă SLM-ul să orchestreze, iar instrumentele să facă munca grea.** Modelul nu trebuie să *cunoască* baza ta de cod — trebuie să știe când să apeleze `read_file` și `search_docs`. Acest lucru valorifică direct punctele forte ale unui SLM.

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

**Microsoft Foundry Local** este un mediu de execuție ușor, care descarcă, gestionează și servește modele integral pe mașina ta. Cea mai importantă caracteristică pentru noi este că expune un **endpoint HTTP compatibil cu OpenAI** — ceea ce înseamnă că SDK-ul OpenAI și clientul OpenAI din Microsoft Agent Framework funcționează cu acesta dacă schimbi doar `base_url`. Tot ce ai învățat despre crearea agenților se aplică în continuare; se schimbă doar endpointul, din cloud în `localhost`.

În plus, Foundry Local selectează automat cea mai bună versiune a unui model pentru hardware-ul tău — o versiune CPU, CUDA/GPU sau NPU — astfel încât nu trebuie să optimizezi manual pentru fiecare mașină.

### Configurare

Instalează Foundry Local (consultă [documentația](https://learn.microsoft.com/azure/foundry-local/get-started) pentru sistemul tău de operare), apoi verifică dacă funcționează:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

După ce serviciul rulează, ai un endpoint local compatibil cu OpenAI (de obicei `http://localhost:PORT/v1`). Notebookul folosește `foundry-local-sdk` pentru a descărca și încărca modelul și pentru a porni endpointul, apoi citește URL-ul din SDK, astfel încât nu trebuie să fixezi portul în cod.

## Apelarea de funcții cu Qwen: de ce contează

Un agent este agent doar dacă poate apela instrumente. Multe SLM-uri pot purta conversații, dar generează apeluri de instrumente nesigure sau malformate. **Modelele** Qwen sunt antrenate pentru apelarea de funcții și emit în mod constant structuri bine formate pentru apelurile de instrumente — exact ceea ce transformă un model de chat local într-un *agent*.

Fluxul este bucla standard de apelare a instrumentelor pe care o cunoști deja, doar că rulează pe dispozitiv:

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

Căutarea în documentație este locul în care agenții locali își dovedesc utilitatea. În loc să speri că SLM-ul a memorat documentația cadrului tău de lucru, încorporezi acea documentație într-o **bază de date vectorială locală** și lași agentul să recupereze fragmentele relevante la nevoie.

Folosim **Chroma**, un depozit vectorial încorporat, care rulează în același proces și nu necesită gestionarea unui server. Întregul proces este local: model local de încorporare → vectori locali → regăsire locală → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Acesta este același tipar de RAG agentic din Lecția 5 — singura diferență este că fiecare componentă rulează pe mașina ta.

## Servere MCP locale

[MCP](../11-agentic-protocols/README.md) este un protocol de transport, nu un serviciu cloud. Un server MCP poate rula ca proces local pe `stdio`, expunând instrumente agentului tău prin protocolul standard. Astfel poți reutiliza ecosistemul în creștere de servere MCP — acces la sistemul de fișiere, operațiuni git, interogări de baze de date — integral offline.

Modelul de securitate este diferit de cel din cloud, dar nu lipsește: un server MCP local rulează tot cu permisiunile utilizatorului tău, așa că limitează ce poate accesa (un director de proiect, nu întregul director personal) și tratează rezultatele sale ca intrări care trebuie validate.

## Modele hibride cloud și locale

Local în primul rând nu înseamnă exclusiv local. Sistemele mature direcționează sarcinile în funcție de sensibilitate și dificultate:

| Situație | Unde rulează |
| --- | --- |
| Cod sensibil / date sau fără conexiune | **SLM local** |
| Sarcină simplă și bine delimitată | **SLM local** (ieftin, rapid) |
| Raționament dificil, cu mai mulți pași, pe date nesensibile | **Model cloud** |
| Totul, în timpul unei întreruperi | **SLM local** (degradare controlată) |

Acest lucru reflectă ideea de **direcționare a modelelor** din Lecția 16 — cu excepția faptului că unul dintre „modele” este acum chiar mașina ta. O arhitectură robustă revine la utilizarea locală atunci când cloudul nu este disponibil, astfel încât agentul pierde din calitate, în loc să eșueze complet.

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

## Laborator practic: un asistent local pentru inginerie

Deschide [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) și parcurge exercițiul. Vei crea un **asistent local pentru inginerie** care rulează integral pe stația ta de lucru și poate:

1. **Apela instrumente** — prin apelarea de funcții Qwen cu Foundry Local.
2. **Efectua operațiuni locale asupra fișierelor** — să listeze și să citească fișiere dintr-un director de proiect.
3. **Analiza codul** — să raporteze statistici de bază despre un fișier sursă.
4. **Căuta în documentație** — RAG local peste un director cu documente, folosind Chroma.
5. **Folosi MCP** — să se conecteze la un server MCP local (cu omiterea elegantă a pasului dacă nu este configurat niciunul).

Nu se folosește inferența în cloud în niciun moment.

### Ghid pas cu pas

Asistentul se conectează la Foundry Local prin endpointul compatibil cu OpenAI, astfel încât codul agentului arată aproape identic cu cel din lecțiile despre cloud — se schimbă doar clientul:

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

Instrumentele sunt funcții Python obișnuite, limitate la un director de proiect:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Observă verificarea sandboxului — chiar și local, un instrument care citește căi arbitrare reprezintă un risc. Notebookul limitează toate instrumentele la un singur director rădăcină de proiect.

## Verificarea cunoștințelor

Verifică-ți înțelegerea înainte de a trece la temă.

**1. Oferă două motive concrete pentru a rula un agent local în loc să-l rulezi în cloud.**

<details>
<summary>Răspuns</summary>

Oricare două dintre: **confidențialitate** (codul și datele nu părăsesc niciodată mașina), **cost** (fără costuri de inferență per token)și **funcționare offline** (funcționează fără rețea — în avion, într-o unitate securizată sau în timpul unei întreruperi). Constrângerile de/conformitate cu reglementările care interzic trimiterea datelor în afara dispozitivului sunt un motiv frecvent pentru a prioritiza confidențialitatea.
</details>

**2. Care este împărțirea recomandată a responsabilităților între un SLM și instrumentele sale într-un agent local și de ce?**

<details>
<summary>Răspuns</summary>

Lasă SLM-ul să **coordoneze** (decidă ce instrument să apeleze și cu ce argumente) și lasă **instrumentele să facă munca grea** (citească fișiere, să recupereze documente și să calculeze rezultate). SLM-urile sunt bune la decizii bine delimitate, precum selectarea instrumentelor, dar sunt mai slabe la cunoștințe generale și raționament complex, cu mai mulți pași, așa că folosirea instrumentelor le valorifică punctele forte.
</details>

**3. Ce face posibilă reutilizarea codului agenților cloud cu Foundry Local?**

<details>
<summary>Răspuns</summary>

Foundry Local expune un endpoint **HTTP compatibil cu OpenAI**. SDK-ul OpenAI și clientul OpenAI din Agent Framework funcționează cu acesta schimbând doar `base_url` (și folosind o cheie API locală fictivă). În rest, codul agentului rămâne neschimbat.
</details>

**4. De ce folosim în mod specific un model Qwen cu apelare de funcții, în locul oricărui SLM?**

<details>
<summary>Răspuns</summary>

Pentru că un agent trebuie să genereze **apeluri de instrumente**. fiabile și bine formate. Multe SLM-uri pot purta conversații, dar emit structuri pentru apelurile de instrumente malformate sau inconsecvente. Modelele Qwen sunt antrenate pentru apelarea de funcții și generează apeluri de instrumente consecvente, ceea ce transformă un model de chat local într-un agent local funcțional.
</details>

**5. În fluxul RAG local, care componente rulează pe mașină?**

<details>
<summary>Răspuns</summary>

Toate: modelul de încorporare, baza de date vectorială (Chroma, pe disc), etapa de regăsire și SLM-ul. Documentele sunt încorporate local, stocate local, recuperate local și analizate de un model local — nicio componentă nu accesează cloudul.
</details>

**6. Un server MCP local rulează pe mașina ta. Înseamnă asta că este automat sigur? Ce măsură de precauție ar trebui totuși să iei?**

<details>
<summary>Răspuns</summary>

Nu. Un server MCP local rulează cu permisiunile utilizatorului tău, așa că poate accesa orice poți accesa și tu. Limitează-l la ceea ce îi este necesar (de exemplu, la un singur director de proiect, nu la întregul director personal) și tratează rezultatele sale ca intrări care trebuie validate înainte de a acționa pe baza lor.
</details>

**7. Descrie o regulă de direcționare hibridă rezonabilă, care include un model local.**

<details>
<summary>Răspuns</summary>

Direcționează solicitările sensibile sau offline către SLM-ul local; direcționează sarcinile simple și bine delimitate către SLM-ul local, pentru viteză și costuri reduse; direcționează raționamentul dificil, cu mai mulți pași, pe date nesensibile către un model cloud; iar dacă cloudul nu este disponibil, revino la SLM-ul local, astfel încât agentul să-și reducă treptat performanța, în loc să eșueze. Aceasta este direcționarea modelelor (Lecția 16) cu mașina locală drept unul dintre modele.
</details>

**8. Care este o valoare minimă realistă a memoriei RAM pentru rularea agentului local din această lecție și ce avantaj oferă mai multă memorie RAM?**

<details>
<summary>Răspuns</summary>

Aproximativ **8 GB** reprezintă un minim realist; 16 GB sau mai mult oferă o experiență confortabilă. Mai multă memorie RAM îți permite să rulezi modele mai mari și mai capabile și să păstrezi mai mult context în memorie. Un GPU sau NPU accelerează inferența, dar nu este obligatoriu — Foundry Local selectează o versiune CPU când nu este disponibil niciun accelerator.
</details>

## Temă

Transformă asistentul local pentru inginerie într-un **recenzor local al documentației** pentru un proiect mic, la alegerea ta (poți folosi unul dintre directoarele lecțiilor din acest depozit).

Tema ta trebuie să:

1. **Indexeze un director real cu/cod și documentație** în Chroma (cu cel puțin cinci fișiere).
2. **Adaugă un `find_todos` instrument** care scanează proiectul după `TODO`/`FIXME` comentarii și le returnează împreună cu fișierul și numărul liniei — păstrând aceeași verificare a sandboxului ca `read_file`.
3. **Pune-i agentului trei întrebări** care îl obligă să combine instrumente: o întrebare bazată exclusiv pe RAG, una care necesită citirea unui anumit fișier și una care necesită găsirea elementelor TODO.
4. **Măsoară**: timpul fiecăruia dintre cele trei răspunsuri și notează-l într-o celulă Markdown. Comentează dacă latența este acceptabilă pentru fluxul de lucru pe care îl ai în vedere.

Apoi scrie un scurt paragraf despre **ce ai muta în cloud și ce ai păstra local** pentru acest evaluator și de ce. Evaluarea se bazează pe conectarea corectă a componentelor locale și pe soliditatea raționamentului hibrid — nu pe calitatea modelului.

## Rezumat

În această lecție ai creat un agent care rulează în întregime pe propriul tău calculator:

- **SLM-urile** sacrifică amploarea în favoarea confidențialității, a costurilor reduse și a funcționării offline — și excelează atunci când **orchestrează instrumente** în loc să dețină ele însele toate cunoștințele.
- **Foundry Local** furnizează modele direct pe dispozitiv, printr-un **punct final compatibil cu OpenAI**, astfel încât codul agentului tău din cloud poate fi transferat printr-o singură modificare de linie.
- **Modelele Qwen cu apelare de funcții** permit apelarea fiabilă a instrumentelor local — și, prin urmare, fac posibili *agenții locali* .
- **RAG-ul local** (Chroma) și **MCP-ul local** îi oferă agentului capabilități fără ca acesta să părăsească dispozitivul.
- **Modelele hibride** îți permit să direcționezi în funcție de sensibilitate și dificultate, folosind rularea locală ca variantă de rezervă flexibilă.

Astfel se încheie parcursul de implementare: Lecția 16 a extins agenții folosind Microsoft Foundry, iar această lecție i-a redus la un singur calculator. Lecția următoare se concentrează pe securizarea agenților implementați.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentația Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentația Qwen privind apelarea funcțiilor</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Baza de date vectorială Chroma</a>

## Lecția anterioară

[Implementarea agenților scalabili](../16-deploying-scalable-agents/README.md)

## Lecția următoare

[Securizarea agenților AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->