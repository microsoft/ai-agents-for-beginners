# Crearea de agenți AI locali folosind Microsoft Foundry Local și Qwen

![Crearea de agenți AI locali](../../../translated_images/ro/lesson-17-thumbnail.f86434c595a408fc.webp)

Lecția anterioară a dus agenții *în sus*, în cloud. Aceasta îi aduce *în jos*, pe o singură mașină. Până la final, vei avea un asistent de inginerie funcțional, care raționează, apelează instrumente, îți citește fișierele și caută în documentația ta — **fără niciun apel de inferență în cloud.**

De ce ai vrea asta? Trei motive care apar constant în munca reală de inginerie:

- **Confidențialitate.** Codul și documentele nu părăsesc niciodată mașina. Niciun prompt, fragment de cod sau date despre clienți nu traversează limita rețelei.
- **Cost.** Inferența locală nu are un cost per token. Poți itera toată ziua pentru prețul energiei electrice.
- **Offline.** Într-un avion, într-o unitate securizată sau în timpul unei întreruperi, agentul funcționează în continuare.

Compromisul este că înlocuiești un model cloud de ultimă generație cu un **model lingvistic mic (SLM)** care rulează pe CPU, GPU sau NPU. Această lecție se referă la construirea unor agenți care sunt *buni* în aceste condiții, nu la pretinderea că aceste condiții nu există.

## Introducere

Această lecție va aborda:

- **Modele lingvistice mici (SLM-uri)** — ce sunt, unde excelează și unde nu.
- **Microsoft Foundry Local** — un mediu de execuție care descarcă și servește modele pe dispozitiv printr-un **API compatibil cu OpenAI**.
- **Modele Qwen cu apelare de funcții** — SLM-uri care generează în mod fiabil apeluri de instrumente, ceea ce face posibili *agenții* locali (nu doar conversațiile locale).
- **Instrumente locale, RAG local și MCP local** — oferirea de capabilități agentului fără cloud.
- **Modele hibride** — când să păstrezi lucrurile local și când să apelezi la cloud.

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să:

- Explici compromisurile SLM-urilor și să alegi cazuri de utilizare adecvate pentru agenții locali.
- Servești local un model Qwen cu Foundry Local și să te conectezi la acesta prin endpointul compatibil cu OpenAI.
- Construiești un agent cu apelare de instrumente care rulează în întregime pe stația ta de lucru.
- Adaugi RAG local peste propriile documente folosind o bază de date vectorială locală (Chroma).
- Conectezi agentul la un server MCP local și să raționezi despre arhitecturi hibride locale/cloud.

## Cerințe preliminare

Această lecție presupune că ai parcurs lecțiile anterioare și că te simți confortabil cu:

- [Utilizarea instrumentelor](../04-tool-use/README.md) (Lecția 4) și [RAG agentic](../05-agentic-rag/README.md) (Lecția 5).
- [Protocoale agentice / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).

De asemenea, vei avea nevoie de:

- O stație de lucru pentru dezvoltare. **8 GB de RAM reprezintă un minim realist**; 16 GB+ oferă confort. Un GPU sau NPU ajută, dar nu este necesar.
- **Microsoft Foundry Local** instalat (vezi secțiunea de configurare de mai jos).
- Python 3.12+ și pachetele din depozitul [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` și `chromadb` pentru această lecție.

## Modele lingvistice mici: instrumentul potrivit pentru lucrul local

Un model cloud de ultimă generație are sute de miliarde de parametri și un centru de date în spate. Un SLM are câteva miliarde de parametri și trebuie să încapă în memoria RAM a laptopului tău. Această diferență stabilește așteptări clare.

**SLM-urile sunt bune la:**

- Sarcini structurate și bine delimitate — clasificare, extragere, rezumarea unui document cunoscut.
- **Apelarea instrumentelor** — alegerea funcției de apelat și a argumentelor de transmis.
- Iterare rapidă, ieftină și privată pe propriile date.

**SLM-urile sunt mai slabe la:**

- Raționament deschis, cu mai mulți pași, pe un context amplu.
- Cunoștințe generale vaste (au văzut mai puține lucruri și uită mai multe).

Prin urmare, strategia câștigătoare pentru agenții locali este: **lasă SLM-ul să orchestreze, iar instrumentele să facă munca grea.** Modelul nu trebuie să *cunoască* baza ta de cod — trebuie să știe când să apeleze `read_file` și `search_docs`. Asta valorifică direct punctele forte ale unui SLM.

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

**Microsoft Foundry Local** este un mediu de execuție ușor, care descarcă, gestionează și servește modele în întregime pe mașina ta. Cea mai importantă caracteristică pentru noi este că expune un **endpoint HTTP compatibil cu OpenAI** — ceea ce înseamnă că SDK-ul OpenAI și clientul OpenAI din Microsoft Agent Framework funcționează cu acesta doar prin schimbarea lui `base_url`. Tot ce ai învățat despre construirea agenților se transferă direct; se schimbă doar endpointul, din cloud în `localhost`.

Foundry Local alege automat și cea mai potrivită versiune a unui model pentru hardware-ul tău — o versiune pentru CPU, una pentru CUDA/GPU sau una pentru NPU — astfel încât să nu fie nevoie să optimizezi manual fiecare mașină.

### Configurare

Instalează Foundry Local (consultă [documentația](https://learn.microsoft.com/azure/foundry-local/get-started) pentru sistemul tău de operare), apoi confirmă că funcționează:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

După ce serviciul rulează, ai un endpoint local compatibil cu OpenAI (de regulă `http://localhost:PORT/v1`). Notebookul folosește `foundry-local-sdk` pentru a descărca și încărca modelul și pentru a porni endpointul, apoi citește URL-ul din SDK, astfel încât să nu fie nevoie să fixezi portul în cod.

## Apelarea funcțiilor în Qwen: de ce contează

Un agent este agent doar dacă poate apela instrumente. Multe SLM-uri pot purta conversații, dar generează apeluri de instrumente nesigure sau incorect formatate. Modelele **Qwen** sunt antrenate pentru apelarea funcțiilor și emit în mod consecvent structuri de apelare a instrumentelor bine formate — exact ceea ce transformă un model de conversație local într-un *agent* local.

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

Căutarea în documentație este locul în care agenții locali își dovedesc utilitatea. În loc să speri că SLM-ul a memorat documentația cadrului tău de lucru, încorporezi documentele într-o **bază de date vectorială locală** și lași agentul să recupereze fragmentele relevante la cerere.

Folosim **Chroma**, un depozit vectorial încorporat care rulează în proces, fără a necesita gestionarea unui server. Întregul flux este local: model de încorporare local → vectori locali → recuperare locală → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Acesta este același model RAG agentic din Lecția 5 — singura schimbare este că fiecare componentă rulează pe mașina ta.

## Servere MCP locale

[MCP](../11-agentic-protocols/README.md) este un mecanism de transport, nu un serviciu cloud. Un server MCP poate rula ca proces local pe `stdio`, expunând instrumente agentului tău prin protocolul standard. Astfel poți reutiliza ecosistemul în continuă creștere de servere MCP — acces la sistemul de fișiere, operații Git, interogări de baze de date — în întregime offline.

Măsurile de securitate sunt diferite față de cloud, dar nu lipsesc: un server MCP local rulează în continuare cu permisiunile utilizatorului tău, așadar limitează ceea ce poate accesa (un director de proiect, nu întregul dosar personal) și tratează rezultatele sale ca intrări care trebuie validate.

## Modele hibride cloud și locale

Local-first nu înseamnă doar local. Sistemele mature direcționează cererile în funcție de sensibilitate și dificultate:

| Situație | Unde rulează |
| --- | --- |
| Cod/date sensibile sau lucru offline | **SLM local** |
| Sarcină simplă și bine delimitată | **SLM local** (ieftin, rapid) |
| Raționament dificil, cu mai mulți pași, pe date nesensibile | **Model cloud** |
| Orice, în timpul unei întreruperi | **SLM local** (degradare controlată) |

Aceasta reflectă ideea de **rutare a modelelor** din Lecția 16 — cu excepția faptului că unul dintre „modele” este acum chiar mașina ta. O arhitectură robustă revine la modelul local când cloudul nu este disponibil, astfel încât calitatea agentului să scadă, în loc ca acesta să eșueze complet.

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

## Laborator practic: un asistent local de inginerie

Deschide [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) și parcurge-l. Vei construi un **asistent local de inginerie** care rulează în întregime pe stația ta de lucru și poate:

1. **Apela instrumente** — folosind apelarea funcțiilor Qwen prin Foundry Local.
2. **Efectua operații locale asupra fișierelor** — lista și citi fișiere dintr-un director de proiect.
3. **Analiza codul** — raporta indicatori de bază pentru un fișier sursă.
4. **Căuta în documentație** — RAG local peste un dosar cu documente, folosind Chroma.
5. **Folosi MCP** — se conecta la un server MCP local (cu omiterea controlată a acestui pas dacă nu este configurat niciun server).

Inferența în cloud nu este folosită în niciun moment.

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

Observă verificarea sandboxului — chiar și local, un instrument care citește căi arbitrare reprezintă un risc. Notebookul limitează fiecare instrument la o singură rădăcină de proiect.

## Verificarea cunoștințelor

Testează-ți cunoștințele înainte de a trece la temă.

**1. Oferă două motive concrete pentru a rula un agent local, în loc să îl rulezi în cloud.**

<details>
<summary>Răspuns</summary>

Oricare două dintre: **confidențialitate** (codul și datele nu părăsesc niciodată mașina), **cost** (fără factură de inferență per token) și **capacitate offline** (funcționează fără rețea — într-un avion, într-o unitate securizată sau în timpul unei întreruperi). Restricțiile de reglementare/conformitate care interzic trimiterea datelor în afara dispozitivului sunt un motiv frecvent pentru preocuparea legată de confidențialitate.
</details>

**2. Care este împărțirea recomandată a sarcinilor între un SLM și instrumentele sale într-un agent local și de ce?**

<details>
<summary>Răspuns</summary>

Lasă SLM-ul să **orches treze** (să decidă ce instrument să apeleze și cu ce argumente), iar **instrumentele să facă munca grea** (să citească fișiere, să recupereze documente și să calculeze rezultate). SLM-urile sunt bune la decizii bine delimitate, precum selectarea instrumentelor, dar sunt mai slabe la cunoștințe generale și la raționament îndelungat, cu mai mulți pași, așa că folosirea instrumentelor le valorifică punctele forte.
</details>

**3. Ce permite reutilizarea codului pentru agenți cloud cu Foundry Local?**

<details>
<summary>Răspuns</summary>

Foundry Local expune un **endpoint HTTP compatibil cu OpenAI**. SDK-ul OpenAI și clientul OpenAI din Agent Framework funcționează cu acesta prin schimbarea doar a lui `base_url` (și folosirea unei chei API locale fictive). Tot restul codului agentului rămâne la fel.
</details>

**4. De ce folosim în mod specific un model Qwen cu apelare de funcții, în locul oricărui SLM?**

<details>
<summary>Răspuns</summary>

Pentru că un agent trebuie să genereze **apeluri de instrumente** fiabile și bine formatate. Multe SLM-uri pot purta conversații, dar emit structuri de apelare a instrumentelor incorect formatate sau inconsecvente. Modelele Qwen sunt antrenate pentru apelarea funcțiilor și generează apeluri de instrumente consecvente, ceea ce transformă un model de conversație local într-un agent local funcțional.
</details>

**5. În fluxul RAG local, ce componente rulează pe mașină?**

<details>
<summary>Răspuns</summary>

Toate: modelul de încorporare, baza de date vectorială (Chroma, pe disc), etapa de recuperare și SLM-ul. Documentele sunt încorporate local, stocate local, recuperate local și analizate de un model local — nicio componentă nu interacționează cu cloudul.
</details>

**6. Un server MCP local rulează pe mașina ta. Asta îl face automat sigur? Ce măsură de precauție ar trebui să iei în continuare?**

<details>
<summary>Răspuns</summary>

Nu. Un server MCP local rulează cu permisiunile utilizatorului tău, deci poate accesa orice poți accesa și tu. Limitează-l la ceea ce îi trebuie (de exemplu, un singur director de proiect, nu întregul dosar personal) și tratează rezultatele sale ca intrări care trebuie validate înainte de a acționa pe baza lor.
</details>

**7. Descrie o regulă de rutare hibridă rezonabilă care include un model local.**

<details>
<summary>Răspuns</summary>

Direcționează cererile sensibile sau offline către SLM-ul local; direcționează sarcinile simple și bine delimitate către SLM-ul local, pentru viteză și cost redus; direcționează raționamentul dificil, cu mai mulți pași, pe date nesensibile către un model cloud; și revino la SLM-ul local dacă cloudul nu este disponibil, astfel încât agentul să se degradeze controlat în loc să eșueze. Aceasta este rutarea modelelor (Lecția 16), cu mașina locală drept unul dintre modele.
</details>

**8. Care este o valoare minimă realistă a memoriei RAM pentru rularea agentului local din această lecție și ce îți oferă mai multă RAM?**

<details>
<summary>Răspuns</summary>

Aproximativ **8 GB** reprezintă un minim realist; 16 GB+ oferă confort. Mai multă RAM îți permite să rulezi modele mai mari și mai capabile și să păstrezi mai mult context în memorie. Un GPU sau NPU accelerează inferența, dar nu este necesar — Foundry Local selectează o versiune pentru CPU atunci când nu este disponibil niciun accelerator.
</details>

## Temă

Extinde asistentul local de inginerie într-un **recenzor local de documentație** pentru un proiect mic, la alegerea ta (poți folosi unul dintre dosarele cu lecții din acest depozit).

Proiectul tău trebuie să:

1. **Indexeze un dosar real cu documentație/cod** în Chroma (cel puțin cinci fișiere).
2. **Adaugă un instrument `find_todos`** care scanează proiectul după comentarii `TODO`/`FIXME` și le returnează împreună cu fișierul și numărul liniei — păstrând aceeași verificare a sandboxului ca `read_file`.
3. **Adresează-i agentului trei întrebări** care îl obligă să combine instrumente: una care folosește exclusiv RAG, una care necesită citirea unui anumit fișier și una care necesită găsirea elementelor TODO.
4. **Măsoară**: cronometrează fiecare dintre cele trei răspunsuri și notează timpii într-o celulă Markdown. Comentează dacă latența este acceptabilă pentru fluxul de lucru avut în vedere.

Apoi scrie un paragraf scurt despre **ce ai muta în cloud și ce ai păstra local** pentru acest agent de revizuire și de ce. Evaluarea se bazează pe corectitudinea conectării componentelor locale și pe soliditatea raționamentului hibrid — nu pe calitatea modelului.

## Rezumat

În această lecție ai construit un agent care rulează în întregime pe propriul tău dispozitiv:

- **SLM-urile** sacrifică acoperirea în favoarea confidențialității, costului și funcționării offline — și excelează atunci când **orchesrează instrumente**, în loc să dețină ele însele toate cunoștințele.
- **Foundry Local** oferă modele direct pe dispozitiv printr-un **endpoint compatibil cu OpenAI**, astfel încât codul agentului tău din cloud se transferă printr-o modificare de un singur rând.
- **Modelele Qwen cu apelare de funcții** fac posibilă apelarea fiabilă a instrumentelor local — și, prin urmare, crearea de *agenți* locali.
- **RAG local** (Chroma) și **MCP local** îi oferă agentului capabilități fără ca datele să părăsească dispozitivul.
- **Modelele hibride** îți permit să direcționezi în funcție de sensibilitate și dificultate, păstrând localul ca soluție de rezervă eficientă.

Astfel se încheie parcursul implementării: Lecția 16 a extins agenții la Microsoft Foundry, iar această lecție i-a restrâns la o singură stație de lucru. Lecția următoare se concentrează pe securizarea agenților implementați.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentația Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentația pentru apelarea funcțiilor Qwen</a>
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