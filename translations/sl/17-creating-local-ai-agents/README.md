# Ustvarjanje lokalnih agentov UI z Microsoft Foundry Local in Qwen

![Ustvarjanje lokalnih agentov UI](../../../translated_images/sl/lesson-17-thumbnail.f86434c595a408fc.webp)

V prejšnji lekciji smo agente razširili *navzgor* v oblak. V tej jih vrnemo *navzdol* na en sam računalnik. Ob koncu boste imeli delujočega inženirskega pomočnika, ki sklepa, kliče orodja, bere vaše datoteke in išče po vaši dokumentaciji — **ne da bi enkrat samkrat izvedel sklepanje v oblaku.**

Zakaj bi si tega želeli? V resničnem inženirskem delu se nenehno pojavljajo trije razlogi:

- **Zasebnost.** Koda in dokumenti nikoli ne zapustijo računalnika. Noben poziv, izsek ali podatek o strankah ne prestopi omrežne meje.
- **Stroški.** Za lokalno sklepanje se ne plačuje glede na število žetonov. Ves dan lahko iterirate za ceno elektrike.
- **Brez povezave.** V letalu, varovanem objektu ali med izpadom agent še vedno deluje.

Slabost je, da najsodobnejši model v oblaku zamenjate za **majhen jezikovni model (SLM)** ki deluje na vašem CPE-ju, GPE-ju ali NPE-ju. Ta lekcija govori o gradnji agentov, ki so *dobri* znotraj teh omejitev, namesto da bi se pretvarjali, da jih ni.

## Uvod

V tej lekciji bomo obravnavali:

- **Majhne jezikovne modele (SLM-e)** — kaj so, kje se izkažejo in kje ne.
- **Microsoft Foundry Local** — izvajalno okolje, ki prenese modele in jih izvaja v napravi prek **API-ja, združljivega z OpenAI**.
- **Modele Qwen za klicanje funkcij** — SLM-e, ki zanesljivo ustvarjajo klice orodij, kar omogoča, da so lokalni *agenti* (več kot le lokalni klepet) mogoči.
- **Lokalna orodja, lokalni RAG in lokalni MCP** — agentu omogočijo zmožnosti brez uporabe oblaka.
- **Hibridni vzorci** — kdaj vse ohraniti lokalno in kdaj uporabiti oblak.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Razložiti kompromise pri uporabi SLM-ov in izbrati ustrezne primere uporabe lokalnih agentov.
- Lokalno izvajati model Qwen s Foundry Local in se povezati z njim prek končne točke, združljive z OpenAI.
- Zgraditi agenta za klicanje orodij, ki v celoti deluje na vaši delovni postaji.
- Dodati lokalni RAG nad lastnimi dokumenti z uporabo lokalne vektorske podatkovne zbirke (Chroma).
- Povezati agenta z lokalnim strežnikom MCP in razmisliti o hibridnih zasnovah lokalnega/in oblačnega okolja.

## Predpogoji

Ta lekcija predpostavlja, da ste opravili prejšnje lekcije in da obvladate:

- [Uporaba orodij](../04-tool-use/README.md) (Lekcija 4) in [Agentski RAG](../05-agentic-rag/README.md) (Lekcija 5).
- [Agentski protokoli / MCP](../11-agentic-protocols/README.md) (Lekcija 11).
- Microsoft [Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcija 14).

Potrebovali boste tudi:

- Razvijalsko delovno postajo. **8 GB RAM-a je realističen minimum**; 16 GB ali več zagotavlja udobno delo. GPE ali NPE pomaga, vendar ni obvezen.
- **Microsoft Foundry Local** nameščen (glejte spodnji razdelek o namestitvi).
- Python 3.12+ in pakete iz repozitorija [`requirements.txt`](../../../requirements.txt), ter `foundry-local-sdk` (2.x), `openai`, in `chromadb` za to lekcijo.

## Majhni jezikovni modeli: pravo orodje za lokalno delo

Najsodobnejši model v oblaku ima na stotine milijard parametrov in za seboj podatkovni center. SLM ima nekaj milijard parametrov in se mora prilegati v RAM vašega prenosnika. Ta razlika postavlja jasna pričakovanja.

**SLM-i so dobri pri:**

- strukturiranih, omejenih opravilih — razvrščanju, pridobivanju podatkov in povzemanju znanega dokumenta.
- **Klicanju orodij** — odločanju, katero funkcijo poklicati in s katerimi argumenti.
- Hitrem, poceni in zasebnem iteriranju z lastnimi podatki.

**SLM-i so šibkejši pri:**

- odprtem večstopenjskem sklepanju v obsežnem kontekstu.
- Obsežnem splošnem znanju (videli so manj in več pozabijo).

Zato je zmagovalna strategija za lokalne agente naslednja: **SLM naj usmerja delo, orodja pa naj opravijo zahtevnejši del.** Modelu ni treba *poznati* vaše kodne zbirke — vedeti mora, kdaj poklicati `read_file` in `search_docs`. To neposredno izkorišča prednosti SLM-a.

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

**Microsoft Foundry Local** je lahko izvajalno okolje, ki prenese, upravlja in izvaja modele v celoti na vašem računalniku. Za nas je najpomembnejša njegova funkcija ta, da izpostavi **končno točko HTTP, združljivo z OpenAI** — kar pomeni, da lahko komplet OpenAI SDK in odjemalec OpenAI v Microsoft Agent Framework delujeta z njim že po spremembi `base_url`. Vse, kar ste se naučili o gradnji agentov, se neposredno prenese; spremeni se samo končna točka, ki se namesto v oblak usmeri `localhost`.

Foundry Local tudi samodejno izbere najboljšo različico modela za vašo strojno opremo — različico za CPE, CUDA/za GPE ali različico za NPE — zato vam ni treba ročno optimizirati za vsak računalnik.

### Namestitev

Namestite Foundry Local (glejte [dokumentacijo](https://learn.microsoft.com/azure/foundry-local/get-started) za svoj operacijski sistem), nato preverite, ali deluje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Ko se storitev zažene, imate lokalno končno točko, združljivo z OpenAI (običajno `http://localhost:PORT/v1`). Beležnica uporablja `foundry-local-sdk` za prenos in nalaganje modela ter zagon same končne točke, nato pa iz SDK-ja prebere URL, zato vam vrat ni treba trdo kodirati.

## Klicanje funkcij v Qwen: zakaj je pomembno

Agent je agent le, če lahko kliče orodja. Številni SLM-i znajo klepetati, vendar ustvarjajo nezanesljive, nepravilno oblikovane klice orodij. **Modeli** Qwen so naučeni za klicanje funkcij in dosledno ustvarjajo pravilno oblikovane strukture klicev orodij — prav to lokalni klepetalni model spremeni v lokalnega *agenta*.

Potek je običajna zanka za klicanje orodij, ki jo že poznate, le da se izvaja v napravi:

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

## Lokalni RAG

Iskanje po dokumentaciji je področje, kjer lokalni agenti pokažejo svojo vrednost. Namesto da upate, da si je SLM zapomnil dokumentacijo vašega ogrodja, jo vdelate v **lokalno vektorsko podatkovno zbirko** in agentu omogočite, da po potrebi pridobi ustrezne odseke.

Uporabljamo **Chromo**, vgrajeno vektorsko shrambo, ki deluje znotraj procesa in zanjo ni treba upravljati strežnika. Celoten cevovod je lokalen: lokalni model za vdelave → lokalni vektorji → lokalno pridobivanje → lokalni SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

To je enak vzorec agentskega RAG-a kot v lekciji 5 — spremeni se le to, da se vsaka komponenta izvaja na vašem računalniku.

## Lokalni strežniki MCP

[MCP](../11-agentic-protocols/README.md) je prenosni protokol, ne storitev v oblaku. Strežnik MCP se lahko izvaja kot lokalni proces na `stdio`, agentu pa prek standardnega protokola izpostavlja orodja. Tako lahko povsem brez povezave znova uporabite vse večji ekosistem strežnikov MCP — dostop do datotečnega sistema, operacije Git, poizvedbe v podatkovnih zbirkah.

Varnostni vidik je drugačen kot pri oblaku, vendar ni nepomemben: lokalni strežnik MCP se še vedno izvaja z dovoljenji vašega uporabnika, zato omejite, do česa lahko dostopa (na imenik projekta, ne na celotno domačo mapo) in njegove izhode obravnavajte kot vhodne podatke, ki jih je treba preveriti.

## Hibridni vzorci oblaka in lokalnega okolja

Lokalni pristop na prvem mestu ne pomeni, da je vse samo lokalno. Zreli sistemi usmerjajo zahteve glede na občutljivost in zahtevnost:

| Primer | Kje se izvaja |
| --- | --- |
| Občutljiva koda / podatki ali delo brez povezave | **Lokalni SLM** |
| Preprosto, omejeno opravilo | **Lokalni SLM** (poceni, hitro) |
| Zahtevno večstopenjsko sklepanje nad neobčutljivimi podatki | **Model v oblaku** |
| Vse med izpadom | **Lokalni SLM** (postopno poslabšanje delovanja) |

To odraža zamisel o **usmerjanju modelov** iz lekcije 16 — le da je eden od »modelov« zdaj vaš računalnik. Zanesljiva zasnova ob nedosegljivem oblaku preklopi na lokalno izvajanje, zato se kakovost delovanja agenta poslabša, namesto da bi ta povsem odpovedal.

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

## Praktična vaja: lokalni inženirski pomočnik

Odprite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) in predelajte gradivo. Zgradili boste **lokalnega inženirskega pomočnika** ki v celoti deluje na vaši delovni postaji in lahko:

1. **Kliče orodja** — prek klicanja funkcij v Qwen z uporabo Foundry Local.
2. **Izvaja lokalne operacije z datotekami** — izpisuje in bere datoteke v imeniku projekta.
3. **Analizira kodo** — poroča o osnovnih metrikah izvorne datoteke.
4. **Išče po dokumentaciji** — lokalni RAG nad mapo z dokumentacijo s Chromo.
5. **Uporablja MCP** — poveže se z lokalnim strežnikom MCP (ob elegantnem preskoku, če ni konfiguriran noben strežnik).

Sklepanje v oblaku se nikjer ne uporablja.

### Vodič po korakih

Pomočnik se poveže s Foundry Local prek končne točke, združljive z OpenAI, zato je koda agenta skoraj enaka kot v lekcijah o oblaku — spremeni se samo odjemalec:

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

Orodja so običajne funkcije Python, omejene na imenik projekta:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Bodite pozorni na preverjanje peskovnika — tudi lokalno je orodje, ki bere poljubne poti, varnostno tveganje. Beležnica vsa orodja omeji na en sam korenski imenik projekta.

## Preverjanje znanja

Preden nadaljujete z nalogo, preverite svoje razumevanje.

**1. Navedite dva konkretna razloga, zakaj bi agenta izvajali lokalno namesto v oblaku.**

<details>
<summary>Odgovor</summary>

Katera koli dva od naslednjih razlogov: **zasebnost** (koda in podatki nikoli ne zapustijo računalnika), **stroški** (ni stroškov sklepanja na žeton), in **delovanje brez povezave** (deluje brez omrežja — v letalu, varovanem objektu ali med izpadom). Regulativne/zahteve glede skladnosti, ki prepovedujejo pošiljanje podatkov iz naprave, so pogost razlog za skrb glede zasebnosti.
</details>

**2. Kakšna je priporočena delitev dela med SLM-om in njegovimi orodji v lokalnem agentu in zakaj?**

<details>
<summary>Odgovor</summary>

SLM naj **usmerja delo** (odloča, katero orodje poklicati in s katerimi argumenti) orodja pa naj **opravijo zahtevnejši del** (berejo datoteke, pridobivajo dokumente, izračunavajo rezultate). SLM-i so dobri pri omejenih odločitvah, kot je izbira orodja, šibkejši pa pri obsežnem znanju in dolgem večstopenjskem sklepanju, zato uporaba orodij izkorišča njihove prednosti.
</details>

**3. Kaj omogoča ponovno uporabo kode agenta za oblak s Foundry Local?**

<details>
<summary>Odgovor</summary>

Foundry Local izpostavi **končno točko HTTP, združljivo z OpenAI**. Komplet OpenAI SDK in odjemalec OpenAI v Agent Framework lahko delujeta z njo, če spremenite samo `base_url` (in uporabite lokalni nadomestni ključ API). Vse drugo v kodi agenta ostane enako.
</details>

**4. Zakaj uporabljamo prav model Qwen za klicanje funkcij, namesto katerega koli SLM-a?**

<details>
<summary>Odgovor</summary>

Ker mora agent zanesljivo ustvarjati pravilno oblikovane **klice orodij**. Številni SLM-i znajo klepetati, vendar ustvarjajo nepravilno oblikovane ali nedosledne strukture klicev orodij. Modeli Qwen so naučeni za klicanje funkcij in dosledno ustvarjajo klice orodij, kar lokalni klepetalni model spremeni v delujočega lokalnega agenta.
</details>

**5. Katere komponente v lokalnem cevovodu RAG se izvajajo na računalniku?**

<details>
<summary>Odgovor</summary>

Vse: model za vdelave, vektorska podatkovna zbirka (Chroma na disku), korak pridobivanja in SLM. Dokumenti se lokalno vdelajo, shranijo, pridobijo, nato pa jih obdela lokalni model — nobena komponenta ne uporablja oblaka.
</details>

**6. Lokalni strežnik MCP se izvaja na vašem računalniku. Ali je zaradi tega samodejno varen? Katere previdnostne ukrepe morate še vedno sprejeti?**

<details>
<summary>Odgovor</summary>

Ne. Lokalni strežnik MCP se izvaja z dovoljenji vašega uporabnika, zato lahko dostopa do vsega, do česar lahko dostopate vi. Omejite ga na to, kar potrebuje (na primer na en sam imenik projekta, ne pa na celotno domačo mapo) njegove izhode pa pred ukrepanjem obravnavajte kot vhodne podatke, ki jih je treba preveriti.
</details>

**7. Opišite smiselno pravilo hibridnega usmerjanja, ki vključuje lokalni model.**

<details>
<summary>Odgovor</summary>

Občutljive zahteve ali zahteve brez povezave usmerite k lokalnemu SLM-u; preprosta omejena opravila usmerite k lokalnemu SLM-u zaradi hitrosti in stroškov; zahtevno večstopenjsko sklepanje nad neobčutljivimi podatki usmerite k modelu v oblaku; če oblak ni na voljo, pa preklopite na lokalni SLM, da se delovanje agenta postopno poslabša, namesto da bi ta odpovedal. To je usmerjanje modelov iz (lekcije 16) pri čemer je lokalni računalnik eden od modelov.
</details>

**8. Koliko RAM-a je realno najmanj potrebno za izvajanje lokalnega agenta iz te lekcije in kaj vam omogoči več RAM-a?**

<details>
<summary>Odgovor</summary>

Približno **8 GB** je realističen minimum; 16 GB ali več zagotavlja udobno delo. Več RAM-a omogoča izvajanje večjih, zmogljivejših modelov in ohranjanje več konteksta v pomnilniku. GPE ali NPE pospeši sklepanje, ni pa obvezen — če pospeševalnik ni na voljo, Foundry Local izbere različico za CPE.
</details>

## Naloga

Razširite lokalnega inženirskega pomočnika v **lokalnega pregledovalnika dokumentacije** za manjši projekt po lastni izbiri (po želji uporabite eno od map z lekcijami v tem repozitoriju).

Vaša oddaja mora:

1. **indeksirati resnično mapo z dokumentacijo/in kodo** v Chromo (z najmanj petimi datotekami).
2. **Dodajte `find_todos` orodje** ki v projektu poišče `TODO`/`FIXME` komentarje in jih vrne skupaj z imenom datoteke ter številko vrstice — pri tem pa ohrani enako preverjanje peskovnika kot `read_file`.
3. **Zastavite agentu tri vprašanja** ki od njega zahtevajo združevanje orodij: eno vprašanje, na katero je mogoče odgovoriti samo z RAG, eno, pri katerem mora prebrati določeno datoteko, in eno, pri katerem mora poiskati TODO-je.
4. **Izmerite**: izmerite čas vsakega od treh odgovorov in ga zapišite v celico Markdown. Ocenite, ali je zakasnitev sprejemljiva za vaš predvideni potek dela.

Nato napišite kratek odstavek o tem, **kaj bi prenesli v oblak in kaj bi ohranili lokalno** za tega pregledovalca in zakaj. Ocenjuje se, ali so lokalne komponente pravilno povezane in ali je vaše hibridno sklepanje smiselno — ne pa kakovost modela.

## Povzetek

V tej lekciji ste ustvarili agenta, ki deluje v celoti na vašem računalniku:

- **Majhni jezikovni modeli** v zameno za zasebnost, nizke stroške in delovanje brez povezave ponujajo manjšo širino znanja — najbolje pa se obnesejo, ko **usklajujejo orodja** namesto da bi sami hranili vse znanje.
- **Foundry Local** zagotavlja modele v napravi prek **združljive končne točke OpenAI**, zato lahko kodo svojega agenta v oblaku prenesete z eno samo spremembo vrstice.
- **Modeli Qwen za klicanje funkcij** omogočajo zanesljivo lokalno klicanje orodij — in s tem tudi lokalne *agente* —.
- **Lokalni RAG** (Chroma) in **lokalni MCP** agentu omogočata uporabo dodatnih zmogljivosti, ne da bi zapustil napravo.
- **Hibridni vzorci** omogočajo usmerjanje glede na občutljivost in zahtevnost, pri čemer je lokalna možnost zanesljiva rezervna rešitev.

S tem zaključujete pot od uvajanja do skaliranja: v 16. lekciji ste agente razširili z uporabo Microsoft Foundry, v tej lekciji pa ste jih pomanjšali na en sam računalnik. Naslednja lekcija obravnava varovanje uvedenih agentov.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentacija za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacija za klicanje funkcij v Qwenu</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorska podatkovna zbirka Chroma</a>

## Prejšnja lekcija

[Uvajanje razširljivih agentov](../16-deploying-scalable-agents/README.md)

## Naslednja lekcija

[Varovanje agentov umetne inteligence](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->