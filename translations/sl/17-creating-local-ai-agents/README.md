# Ustvarjanje lokalnih agentov umetne inteligence z Microsoft Foundry Local in Qwen

![Ustvarjanje lokalnih agentov umetne inteligence](../../../translated_images/sl/lesson-17-thumbnail.f86434c595a408fc.webp)

V prejšnji lekciji smo agente razširili *navzgor* v oblak. Ta lekcija jih postavi *nazaj* na en sam računalnik. Ob koncu boste imeli delujočega inženirskega pomočnika, ki sklepa, kliče orodja, bere vaše datoteke in išče po vaši dokumentaciji — **brez enega samega klica za sklepanje v oblaku.**

Zakaj bi si tega želeli? Trije razlogi, ki se pri dejanskem inženirskem delu nenehno pojavljajo:

- **Zasebnost.** Koda in dokumenti nikoli ne zapustijo računalnika. Noben poziv, izsek ali podatek o strankah ne prečka omrežne meje.
- **Stroški.** Lokalno sklepanje nima stroškov na žeton. Ves dan lahko preizkušate za ceno elektrike.
- **Brez povezave.** Na letalu, v varovanem objektu ali med izpadom sistem še vedno deluje.

Slabost je, da vrhunski model v oblaku zamenjate z **majhnim jezikovnim modelom (SLM)**, ki deluje na vašem CPE-ju, GPE-ju ali NPE-ju. Ta lekcija govori o gradnji agentov, ki so *dobri* znotraj te omejitve, namesto da bi se pretvarjali, da omejitve ni.

## Uvod

Ta lekcija obravnava:

- **Majhne jezikovne modele (SLM)** — kaj so, kje se izkažejo in kje ne.
- **Microsoft Foundry Local** — izvajalno okolje, ki prenese in streže modele v napravi prek **API-ja, združljivega z OpenAI**.
- **Modele Qwen za klicanje funkcij** — SLM-je, ki zanesljivo ustvarjajo klice orodij; to omogoča lokalne *agente* (ne le lokalnega klepeta).
- **Lokalna orodja, lokalni RAG in lokalni MCP** — agentu omogočijo zmožnosti brez oblaka.
- **Hibridne vzorce** — kdaj naj stvari ostanejo lokalne in kdaj uporabiti oblak.

## Cilji učenja

Po končani lekciji boste znali:

- Pojasniti kompromise pri SLM-jih in izbrati primerne primere uporabe lokalnih agentov.
- Lokalno streči model Qwen s Foundry Local in se povezati z njim prek končne točke, združljive z OpenAI.
- Zgraditi agenta, ki kliče orodja in v celoti deluje na vaši delovni postaji.
- Dodati lokalni RAG nad lastnimi dokumenti z lokalno vektorsko zbirko podatkov (Chroma).
- Povezati agenta z lokalnim strežnikom MCP in razmisliti o hibridnih zasnovah z lokalnim okoljem in oblakom.

## Predpogoji

Ta lekcija predpostavlja, da ste opravili prejšnje lekcije in da vam je znano:

- [Uporaba orodij](../04-tool-use/README.md) (lekcija 4) in [Agentic RAG](../05-agentic-rag/README.md) (lekcija 5).
- [Agentski protokoli / MCP](../11-agentic-protocols/README.md) (lekcija 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcija 14).

Potrebovali boste tudi:

- Razvijalsko delovno postajo. **8 GB RAM-a je realistični minimum**; 16 GB ali več je udobno. GPE ali NPE sta koristna, vendar nista obvezna.
- Nameščen **Microsoft Foundry Local** (glejte spodnji razdelek za namestitev).
- Python 3.12+ in pakete iz repozitorija [`requirements.txt`](../../../requirements.txt) ter `foundry-local-sdk` (2.x), `openai` in `chromadb` za to lekcijo.

## Majhni jezikovni modeli: pravo orodje za lokalno delo

Vrhunski model v oblaku ima na stotine milijard parametrov in za seboj podatkovni center. SLM ima nekaj milijard parametrov in se mora prilegati v RAM vašega prenosnika. Ta razlika postavlja jasna pričakovanja.

**SLM-ji so dobri pri:**

- Strukturiranih, omejenih opravilih — razvrščanju, pridobivanju podatkov, povzemanju znanega dokumenta.
- **Klicanju orodij** — izbiri funkcije za klic in določanju njenih argumentov.
- Hitrem, poceni in zasebnem preizkušanju z lastnimi podatki.

**SLM-ji so šibkejši pri:**

- Odprtem sklepanju v več korakih na podlagi obsežnega konteksta.
- Splošnem znanju o svetu (poznajo manj in več pozabijo).

Zmagovalna strategija za lokalne agente je zato: **naj SLM usklajuje delo, orodja pa opravijo zahtevnejši del.** Modelu ni treba *poznati* vaše kodne zbirke — vedeti mora, kdaj poklicati `read_file` in `search_docs`. To neposredno izkorišča prednosti SLM-ja.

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

**Microsoft Foundry Local** je lahko izvajalno okolje, ki modele v celoti prenese, upravlja in streže na vašem računalniku. Za nas je najpomembnejša njegova funkcija to, da ponuja **končno točko HTTP, združljivo z OpenAI** — kar pomeni, da OpenAI SDK in odjemalec OpenAI v Microsoft Agent Framework delujeta z njim, če spremenimo le `base_url`. Vse, kar ste se naučili o gradnji agentov, se prenese neposredno; spremeni se le končna točka, ki se iz oblaka premakne na `localhost`.

Foundry Local tudi samodejno izbere najboljšo različico modela za vašo strojno opremo — različico za CPE, CUDA/GPE ali NPE — tako da vam ni treba ročno optimizirati za vsak računalnik.

### Namestitev

Namestite Foundry Local (za svoj operacijski sistem si oglejte [dokumentacijo](https://learn.microsoft.com/azure/foundry-local/get-started)) in nato preverite, ali deluje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Ko se storitev zažene, imate lokalno končno točko, združljivo z OpenAI (običajno `http://localhost:PORT/v1`). Beležnica uporablja `foundry-local-sdk` za prenos in nalaganje modela ter zagon same končne točke, nato pa prebere URL iz SDK-ja, zato vam vrat ni treba trdo kodirati.

## Klicanje funkcij v Qwen: zakaj je pomembno

Agent je agent le, če lahko kliče orodja. Številni SLM-ji se lahko pogovarjajo, vendar ustvarjajo nezanesljive ali nepravilno oblikovane klice orodij. Modeli **Qwen** so naučeni za klicanje funkcij in dosledno ustvarjajo pravilno oblikovane strukture klicev orodij — prav to lokalni klepetalni model spremeni v lokalnega *agenta*.

Potek je standardna zanka klicanja orodij, ki jo že poznate, le da se izvaja v napravi:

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

Iskanje po dokumentaciji je področje, kjer so lokalni agenti zares uporabni. Namesto da upate, da si je SLM zapomnil dokumentacijo vašega ogrodja, jo vdelate v **lokalno vektorsko zbirko podatkov** in agentu po potrebi omogočite pridobivanje ustreznih odsekov.

Uporabljamo **Chroma**, vdelano vektorsko shrambo, ki deluje znotraj procesa in ne potrebuje strežnika za upravljanje. Cevovod je v celoti lokalen: lokalni model za vdelave → lokalni vektorji → lokalno pridobivanje → lokalni SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

To je enak vzorec Agentic RAG kot v lekciji 5 — edina sprememba je, da se vse komponente izvajajo na vašem računalniku.

## Lokalni strežniki MCP

[MCP](../11-agentic-protocols/README.md) je transportni protokol, ne storitev v oblaku. Strežnik MCP lahko deluje kot lokalni proces na `stdio` in agentu prek standardnega protokola ponuja orodja. Tako lahko v celoti brez povezave znova uporabite rastoči ekosistem strežnikov MCP — dostop do datotečnega sistema, operacije Git, poizvedbe v zbirkah podatkov.

Varnostni vidik se razlikuje od oblačnega, a ni zanemarljiv: lokalni strežnik MCP še vedno deluje z dovoljenji vašega uporabnika, zato omejite, do česa lahko dostopa (do mape projekta, ne do celotne domače mape), njegove izhode pa obravnavajte kot vhode, ki jih je treba preveriti.

## Hibridni vzorci z oblakom in lokalnim okoljem

Pristop »najprej lokalno« ne pomeni »samo lokalno«. Zreli sistemi usmerjajo opravila glede na občutljivost in zahtevnost:

| Situacija | Kje se izvaja |
| --- | --- |
| Občutljiva koda / podatki ali delo brez povezave | **Lokalni SLM** |
| Preprosto, omejeno opravilo | **Lokalni SLM** (poceni, hiter) |
| Zahtevno sklepanje v več korakih nad neobčutljivimi podatki | **Model v oblaku** |
| Vse, med izpadom | **Lokalni SLM** (postopno zmanjšanje zmožnosti) |

To odraža zamisel **usmerjanja modelov** iz lekcije 16 — le da je eden od »modelov« zdaj vaš računalnik. Zanesljiva zasnova ob nedosegljivosti oblaka preklopi na lokalni model, zato se kakovost agenta poslabša, namesto da bi ta povsem odpovedal.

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

Odprite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) in jo predelajte. Zgradili boste **lokalnega inženirskega pomočnika**, ki v celoti deluje na vaši delovni postaji in zmore:

1. **Klicati orodja** — s klicanjem funkcij v Qwen prek Foundry Local.
2. **Izvajati lokalne operacije z datotekami** — izpisati seznam datotek v mapi projekta in jih brati.
3. **Analizirati kodo** — poročati o osnovnih metrikah za izvorno datoteko.
4. **Iskati po dokumentaciji** — lokalni RAG nad mapo dokumentacije s Chromo.
5. **Uporabljati MCP** — povezati se z lokalnim strežnikom MCP (in možnostjo varne preskočitve, če ni konfiguriran noben strežnik).

Sklepanje v oblaku se ne uporabi v nobenem trenutku.

### Pregled

Pomočnik se poveže s Foundry Local prek končne točke, združljive z OpenAI, zato je koda agenta skoraj enaka kot v lekcijah o oblaku — spremeni se le odjemalec:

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

Orodja so običajne funkcije Python, omejene na mapo projekta:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Upoštevajte preverjanje peskovnika — tudi lokalno je orodje, ki bere poljubne poti, varnostno tveganje. Beležnica vsa orodja omeji na en sam korenski imenik projekta.

## Preverjanje znanja

Preden nadaljujete k nalogi, preverite svoje razumevanje.

**1. Navedite dva konkretna razloga za lokalno izvajanje agenta namesto v oblaku.**

<details>
<summary>Odgovor</summary>

Katera koli dva od naslednjih razlogov: **zasebnost** (koda in podatki nikoli ne zapustijo računalnika), **stroški** (ni stroškov sklepanja na žeton) in **delovanje brez povezave** (deluje brez omrežja — na letalu, v varovanem objektu ali med izpadom). Pogost razlog za zasebnost so regulativne zahteve ali zahteve glede skladnosti, ki prepovedujejo pošiljanje podatkov iz naprave.
</details>

**2. Kakšna je priporočena delitev dela med SLM-jem in njegovimi orodji v lokalnem agentu in zakaj?**

<details>
<summary>Odgovor</summary>

Naj SLM **usklajuje delo** (odloča, katero orodje poklicati in s katerimi argumenti), **orodja pa opravijo zahtevnejši del** (berejo datoteke, pridobivajo dokumentacijo, izračunajo rezultate). SLM-ji so dobri pri omejenih odločitvah, kot je izbira orodja, šibkejši pa pri splošnem znanju in dolgem sklepanju v več korakih, zato uporaba orodij izkorišča njihove prednosti.
</details>

**3. Kaj omogoča ponovno uporabo kode za agente v oblaku s Foundry Local?**

<details>
<summary>Odgovor</summary>

Foundry Local ponuja **končno točko HTTP, združljivo z OpenAI**. OpenAI SDK in odjemalec OpenAI v Agent Framework delujeta z njo, če spremenite samo `base_url` (in uporabite lokalni nadomestni ključ API). Vse drugo v kodi agenta ostane enako.
</details>

**4. Zakaj uporabljamo prav model Qwen za klicanje funkcij in ne katerega koli SLM-ja?**

<details>
<summary>Odgovor</summary>

Ker mora agent ustvarjati zanesljive, pravilno oblikovane **klice orodij**. Številni SLM-ji se lahko pogovarjajo, vendar ustvarjajo nepravilno oblikovane ali nedosledne strukture klicev orodij. Modeli Qwen so naučeni za klicanje funkcij in dosledno ustvarjajo klice orodij, kar lokalni klepetalni model spremeni v delujočega lokalnega agenta.
</details>

**5. Katere komponente lokalnega cevovoda RAG se izvajajo na računalniku?**

<details>
<summary>Odgovor</summary>

Vse: model za vdelave, vektorska zbirka podatkov (Chroma na disku), korak pridobivanja in SLM. Dokumenti se lokalno vdelajo, lokalno shranijo in lokalno pridobijo, nato pa jih obravnava lokalni model — nobena komponenta ne uporablja oblaka.
</details>

**6. Lokalni strežnik MCP deluje na vašem računalniku. Ali je zaradi tega samodejno varen? Katere previdnostne ukrepe morate še vedno sprejeti?**

<details>
<summary>Odgovor</summary>

Ne. Lokalni strežnik MCP deluje z dovoljenji vašega uporabnika, zato lahko dostopa do vsega, do česar lahko dostopate vi. Omejite ga na potrebne vire (na primer na en sam imenik projekta namesto na celotno domačo mapo), njegove izhode pa pred ukrepanjem obravnavajte kot vhode, ki jih je treba preveriti.
</details>

**7. Opišite smiselno pravilo hibridnega usmerjanja, ki vključuje lokalni model.**

<details>
<summary>Odgovor</summary>

Občutljive zahteve ali zahteve brez povezave usmerite k lokalnemu SLM-ju; preprosta, omejena opravila zaradi hitrosti in stroškov usmerite k lokalnemu SLM-ju; zahtevno sklepanje v več korakih nad neobčutljivimi podatki usmerite k modelu v oblaku; če oblak ni na voljo, pa preklopite na lokalni SLM, da se zmožnosti agenta postopoma zmanjšajo, namesto da bi povsem odpovedal. To je usmerjanje modelov (lekcija 16), pri katerem je eden od modelov lokalni računalnik.
</details>

**8. Koliko RAM-a je realistični minimum za izvajanje lokalnega agenta iz te lekcije in kaj vam omogoči več RAM-a?**

<details>
<summary>Odgovor</summary>

Realistični minimum je približno **8 GB**; 16 GB ali več je udobno. Več RAM-a omogoča izvajanje večjih in zmogljivejših modelov ter shranjevanje več konteksta v pomnilniku. GPE ali NPE pospeši sklepanje, vendar ni obvezen — Foundry Local izbere različico za CPE, kadar pospeševalnik ni na voljo.
</details>

## Naloga

Razširite lokalnega inženirskega pomočnika v **lokalnega pregledovalnika dokumentacije** za manjši projekt po lastni izbiri (če želite, uporabite eno od map z lekcijami v tem repozitoriju).

Vaša oddaja mora:

1. **Indeksirati pravo mapo z dokumentacijo ali kodo** v Chromo (vsaj pet datotek).
2. **Dodajte orodje `find_todos`**, ki pregleda projekt za komentarje `TODO`/`FIXME` in jih vrne skupaj z datoteko in številko vrstice — pri tem ohrani isto preverjanje peskovnika kot `read_file`.
3. **Zastavite agentu tri vprašanja**, ki ga prisilijo k združevanju orodij: eno čisto vprašanje RAG, eno, pri katerem mora prebrati določeno datoteko, in eno, pri katerem mora poiskati TODO-je.
4. **Izmerite**: izmerite čas vsakega od treh odgovorov in ga zabeležite v celico markdown. Komentirajte, ali je zakasnitev sprejemljiva za vaš predvideni potek dela.

Nato napišite kratek odstavek o tem, **kaj bi za tega pregledovalnika prenesli v oblak in kaj bi ohranili lokalno** ter zakaj. Ocenjujemo, ali so lokalne komponente pravilno povezane in ali je vaše hibridno sklepanje utemeljeno — ne pa kakovosti modela.

## Povzetek

V tej lekciji ste izdelali agenta, ki deluje v celoti na vašem računalniku:

- **SLM-ji** zamenjajo širino znanja za zasebnost, nizke stroške in delovanje brez povezave — izkažejo pa se, ko **usklajujejo orodja**, namesto da bi vse znanje nosili v sebi.
- **Foundry Local** poganja modele v napravi prek **končne točke, združljive z OpenAI**, zato lahko svojo kodo agenta v oblaku prenesete z enovrstično spremembo.
- **Modeli Qwen za klicanje funkcij** omogočajo zanesljivo lokalno klicanje orodij — in s tem tudi lokalne *agente*.
- **Lokalni RAG** (Chroma) in **lokalni MCP** agentu zagotavljata zmogljivosti, ne da bi zapustil računalnik.
- **Hibridni vzorci** omogočajo usmerjanje glede na občutljivost in zahtevnost, pri čemer lokalna možnost zagotavlja nemoten nadomestni način.

S tem zaključujemo pot uvajanja: v 16. lekciji smo agente razširili v Microsoft Foundry, v tej lekciji pa smo jih skrčili na eno samo delovno postajo. Naslednja lekcija obravnava zagotavljanje varnosti uvedenih agentov.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentacija za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacija za klicanje funkcij v Qwenu</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protokol Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorska podatkovna zbirka Chroma</a>

## Prejšnja lekcija

[Uvajanje razširljivih agentov](../16-deploying-scalable-agents/README.md)

## Naslednja lekcija

[Zaščita agentov umetne inteligence](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->