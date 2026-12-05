# Ustvarjanje lokalnih AI agentov z Microsoft Foundry Local in Qwen

![Ustvarjanje lokalnih AI agentov](../../../translated_images/sl/lesson-17-thumbnail.f86434c595a408fc.webp)

Prejšnja lekcija je agente razširila *v oblak*. Ta jih prinese *dol* na en računalnik. Ob koncu boste imeli delujočega inženirskega asistenta, ki razmišlja, kliče orodja, bere vaše datoteke in išče v vaši dokumentaciji — **brez niti enega klica oblakov za sklepanje.**

Zakaj bi to želeli? Tri razlogi, ki se ves čas pojavljajo v resničnem inženirskem delu:

- **Zasebnost.** Koda in dokumenti nikoli ne zapustijo računalnika. Noben poziv, izrezek ali podatki strank ne prečkajo omrežnih meja.
- **Cena.** Lokalno sklepanje nima stroškov na znak. Lahko iterirate ves dan za ceno elektrike.
- **Brez povezave.** Na letalu, v varnem objektu ali med izpadom agent še vedno deluje.

Ujeti ste v zameno premiernega modela v oblaku za **Majhen jezikovni model (SLM)**, ki teče na vašem CPU, GPU ali NPU. Ta lekcija govori o gradnji agentov, ki so *dobri* v tem omejevanju, namesto da bi zanikali obstoj te omejitve.

## Uvod

Ta lekcija bo zajemala:

- **Majhni jezikovni modeli (SLM)** — kaj so, kje izstopajo in kje ne.
- **Microsoft Foundry Local** — runtime, ki prenese in poganja modele na napravi prek **OpenAI združljivega API-ja**.
- **Qwen modeli s klicem funkcij** — SLM-ji, ki zanesljivo proizvajajo klice orodij, kar omogoča lokalne *agente* (ne samo lokalni klepet).
- **Lokalna orodja, lokalni RAG in lokalni MCP** — da se agentu zagotovi zmogljivost brez oblaka.
- **Hibridni vzorci** — kdaj nekaj obdržati lokalno in kdaj poseči po oblaku.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Pojasniti kompromise SLM in izbrati ustrezne primere uporabe lokalnih agentov.
- Lokalno postreči Qwen model s Foundry Local in se povezati z njim prek OpenAI združljivega končnega točke.
- Zgraditi orodno-kličočega agenta, ki teče povsem na vaši delovni postaji.
- Dodati lokalni RAG prek lastnih dokumentov z uporabo lokalne vektorske baze podatkov (Chroma).
- Povezati agenta z lokalnim MCP strežnikom in razmišljati o hibridnih lokalnih/oblaku zasnovah.

## Predpogoji

Ta lekcija predvideva, da ste dokončali prej lekcije in ste vešči:

- [Uporaba orodij](../04-tool-use/README.md) (lekcija 4) in [Agentni RAG](../05-agentic-rag/README.md) (lekcija 5).
- [Agentni protokoli / MCP](../11-agentic-protocols/README.md) (lekcija 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcija 14).

Prav tako potrebujete:

- Razvojno delovno postajo. **8 GB RAM je realistični minimum**; 16 GB+ je udobno. GPU ali NPU pomaga, ni pa obvezno.
- **Microsoft Foundry Local** nameščen (glejte oddelek za namestitev spodaj).
- Python 3.12+ in paketi v repozitoriju [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` in `chromadb` za to lekcijo.

## Majhni jezikovni modeli: pravo orodje za lokalno delo

Premierni model v oblaku ima stotine milijard parametrov in za sabo podatkovno središče. SLM ima nekaj milijard parametrov in mora stati v RAM prenosnika. Ta razlika postavi jasna pričakovanja.

**SLM-ji so dobri pri:**

- Strukturiranih, omejenih opravilih — klasifikacija, ekstrakcija, povzemanje znanega dokumenta.
- **Klicu orodij** — odločanju, katero funkcijo poklicati in s katerimi argumenti.
- Hitrih, poceni in zasebnih iteracij na lastnih podatkih.

**SLM-ji so šibkejši pri:**

- Odprtih, večstopenjskih njenih sklepih čez velik kontekst.
- Širokem svetovnem znanju (videli so manj in pozabljajo več).

Zmagovalna strategija za lokalne agente je torej: **naj SLM orkestrira, orodja pa naj opravijo težko delo.** Model ne potrebuje *poznati* vaše kode — potrebuje vedeti, kdaj poklicati `read_file` in `search_docs`. To pa je točno moč SLM.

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

**Microsoft Foundry Local** je lahek runtime, ki prenese, upravlja in postreže modele povsem na vaši napravi. Najpomembnejša lastnost za nas je, da nudi **OpenAI združljivo HTTP končno točko** — to pomeni, da OpenAI SDK in Microsoft Agent Framework OpenAI klient delujeta z le spremembo `base_url`. Vse, kar ste se naučili o gradnji agentov, se prenese neposredno; samo končna točka se premakne iz oblaka na `localhost`.

Foundry Local tudi samodejno izbira najboljšo različico modela za vašo strojno opremo — CPU različico, CUDA/GPU različico ali NPU različico — tako vam ni treba ročno optimizirati za vsako napravo posebej.

### Namestitev

Namestite Foundry Local (glejte [dokumentacijo](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) za vaš OS) in potrdite, da deluje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Ko je storitev aktivna, imate lokalno, OpenAI združljivo končno točko (tipično `http://localhost:PORT/v1`). Zvezek uporablja `foundry-local-sdk` za prenos in nalaganje modela ter zagon končne točke, nato pa prebere URL iz SDK; tako vam ni treba trdo kodirati vrat.

## Qwen klic funkcij: zakaj je pomembno

Agent je agent le, če lahko kliče orodja. Veliko SLM lahko klepeta, vendar proizvedejo nezanesljive, napačno oblikovane klice orodij. **Qwen** modeli so usposobljeni za klic funkcij in skladno proizvajajo dobro oblikovane klice orodij — kar je prav tisto, kar spremeni lokalni klepet v lokalnega *agenta*.

Potek je standardni klic-orodja zanka, ki jo že poznate, le da teče na napravi:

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

Iskanje v dokumentaciji je tisto, kjer lokalni agenti zaslužijo svojo vrednost. Namesto da upate, da si je SLM zapomnil dokumentacijo vašega ogrodja, teh dokumentov vdelate v **lokalno vektorsko bazo podatkov** in dovolíte agentu, da po potrebi pridobi relevantne dele.

Uporabljamo **Chroma**, vdelano vektorsko trgovino, ki teče v procesu brez strežnika za upravljanje. Celoten potek je lokalni: lokalni model za vdelavo → lokalni vektorji → lokalno pridobivanje → lokalni SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

To je isti Agentni RAG vzorec iz lekcije 5 — edina sprememba je, da sestavni deli tečejo na vašem računalniku.

## Lokalni MCP strežniki

[MCP](../11-agentic-protocols/README.md) je transport, ne oblačna storitev. MCP strežnik lahko teče kot lokalni proces na `stdio`, agentu pa preko standardnega protokola izpostavi orodja. To vam omogoča ponovno uporabo rastočega ekosistema MCP strežnikov — dostop do datotečnega sistema, operacije git, poizvedbe baz podatkov — povsem brez povezave.

Varnostni položaj je drugačen kot v oblaku, a ne odsoten: lokalni MCP strežnik še vedno teče z dovoljenji vašega uporabnika, zato omejite, česa se lahko dotakne (imenik projekta, ne vaš celoten domači imenik) in obravnavajte njegove izhode kot vhodne podatke, ki jih preverite.

## Hibridni vzorci oblaka in lokalnega

Lokalno najprej ne pomeni samo lokalno. Zreli sistemi preusmerjajo glede na občutljivost in težavnost:

| Situacija | Kje teče |
| --- | --- |
| Občutljiva koda / podatki ali brez povezave | **Lokalni SLM** |
| Enostavno, omejeno opravilo | **Lokalni SLM** (poceni, hitro) |
| Težko večstopenjsko sklepanje na neobčutljivih podatkih | **Model v oblaku** |
| Vse med izpadom | **Lokalni SLM** (spoštovano degradiranje) |

To odseva idejo **usmerjanja modelov** iz lekcije 16 — le da je eden "modelov" zdaj vaš lasten računalnik. Robustna zasnova se poslužuje lokalne variante, kadar oblak ni dostopen, tako da agent raje degradeira kakovost kot da popolnoma odpove.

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

## Praktična vaja: lokalni inženirski asistent

Odprite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) in delajte po njej. Zgradili boste **lokalnega inženirskega asistenta**, ki teče v celoti na vaši delovni postaji in lahko:

1. **Kliče orodja** — prek Qwen klica funkcij preko Foundry Local.
2. **Izvaja lokalna datotečna opravila** — izpisuje in bere datoteke v imeniku projekta.
3. **Analizira kodo** — poroča osnovne metrike na izvorni datoteki.
4. **Išče v dokumentaciji** — lokalni RAG preko mape z dokumentacijo s Chromo.
5. **Uporablja MCP** — poveže se z lokalnim MCP strežnikom (z udobnim preskokom, če noben ni konfiguriran).

Nobenega oblačnega sklepanja ne uporabljamo.

### Razlaga

Asistent se poveže s Foundry Local preko OpenAI združljive končne točke, zato je koda agenta skoraj enaka kot v oblačnih lekcijah — spremeni se samo klient:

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

Orodja so običajne Python funkcije omejene na imenik projekta:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Opazite preverjanje zaščitnega okolja — tudi lokalno je orodje, ki bere poljubne poti, tveganje. Zvezek omeji vsako orodje na enega korenskega imenika projekta.

## Preverjanje znanja

Preizkusite svoje razumevanje pred nadaljevanjem k nalogi.

**1. Navedite dva konkretna razloga za poganjanje agenta lokalno namesto v oblaku.**

<details>
<summary>Odgovor</summary>

Izberite katera koli dva: **zasebnost** (koda in podatki nikoli ne zapustijo naprave), **strošek** (ni računa za sklepanja na znak) in **lokalni način** (deluje brez omrežja — na letalu, v varnem objektu ali med izpadom). Regulativne/ustanoviteljske omejitve, ki prepovedujejo pošiljanje podatkov iz naprave, so pogost vzrok za zasebnost.
</details>

**2. Kakšna je priporočena delitev dela med SLM in orodji v lokalnem agentu in zakaj?**

<details>
<summary>Odgovor</summary>

Naj SLM **orkestrira** (odloča, katero orodje poklicati in s kakšnimi argumenti), naj pa **orodja opravijo težak del** (branje datotek, pridobivanje dokumentov, izračun rezultatov). SLM so močni v omejenih odločitvah, kot je izbira orodja, a šibkejši v širokem znanju in dolgih večstopenjskih sklepih, zato zanašanje na orodja izkorišča njihove prednosti.
</details>

**3. Kaj omogoča ponovno uporabo kode agenta iz oblaka s Foundry Local?**

<details>
<summary>Odgovor</summary>

Foundry Local nudi **OpenAI združljivo HTTP končno točko**. OpenAI SDK in Agent Framework-ov OpenAI klient delujeta z njo z le spremembo `base_url` (uporabijo pa lokalni nadomestni API ključ). Vse ostalo glede kode agenta ostane enako.
</details>

**4. Zakaj specifično uporabljamo Qwen model za klic funkcij, in ne kar kateregakoli SLM?**

<details>
<summary>Odgovor</summary>

Ker mora agent proizvajati zanesljive, dobro oblikovane **klice orodij**. Veliko SLM lahko klepeta, vendar izdajo napačne ali nekonsistentne klice orodij. Qwen modeli so usposobljeni za klice funkcij in proizvajajo stalne klice orodij, zaradi česar se lokalni klepet spremeni v delujočega lokalnega agenta.
</details>

**5. Kateri sestavni deli v lokalnem RAG poteku tečejo na napravi?**

<details>
<summary>Odgovor</summary>

Vsi: model za vdelavo, vektorska baza podatkov (Chroma, na disku), korak pridobivanja in SLM. Dokumenti se vdelajo lokalno, shranijo lokalno, pridobivajo lokalno in po njih sklepa lokalni model — noben sestavni del ne dosega oblaka.
</details>

**6. Lokalni MCP strežnik teče na vašem računalniku. Ali je to samodejno varno? Kakšno previdnost morate vseeno upoštevati?**

<details>
<summary>Odgovor</summary>

Ne. Lokalni MCP strežnik teče z dovoljenji vašega uporabnika, torej lahko dostopa do vsega, do česar lahko dostopate vi. Omejite njegovo domensko področje na tisto, kar potrebuje (npr. en imenik projekta, ne cele domače mape) in njegove izhode obravnavajte kot vhodne podatke, ki jih preverite pred uporabo.
</details>

**7. Opisujte smiselno pravilo hibridnega usmerjanja, ki vključuje lokalni model.**

<details>
<summary>Odgovor</summary>

Pošiljajte občutljive ali brez povezave zahteve lokalnemu SLM; enostavna in omejena opravila pošiljajte lokalnemu SLM zaradi hitrosti in cene; težka večstopenjska sklepanja na neobčutljivih podatkih pa oblaku; če oblak ni dostopen, se vrnite na lokalni SLM, da agent degradira milostno namesto da odpove. To je usmerjanje modelov (lekcija 16), pri čemer je lokalni računalnik eden od modelov.
</details>

**8. Kakšna je realistična minimalna količina RAM za poganjanje lokalnega agenta v tej lekciji, in kaj dobite z več RAM-a?**

<details>
<summary>Odgovor</summary>

Približno **8 GB** je realistični minimum; 16 GB+ je udobno. Več RAM-a omogoča poganjanje večjih, zmogljivejših modelov in hranjenje več konteksta v pomnilniku. GPU ali NPU pospešita sklepanje, vendar niso obvezni — Foundry Local izbere CPU različico, če ni pospeševalca.
</details>

## Naloga

Razširite lokalnega inženirskega asistenta v **lokalnega recenzenta dokumentacije** za manjši projekt po lastni izbiri (po želji uporabite katero od učnih map tega repozitorija).

Vaša oddaja naj:

1. **Indeksira resnično mapo z dokumentacijo/kodo** v Chromo (vsaj pet datotek).
2. **Dodajte orodje `find_todos`**, ki preišče projekt za komentarje `TODO`/`FIXME` in jih vrne skupaj z datoteko in številko vrstice — ob upoštevanju iste preveritve peskovnika kot `read_file`.
3. **Postavite agentu tri vprašanja**, ki ga prisilijo, da združi orodja: eno čisto RAG vprašanje, eno, ki zahteva branje določene datoteke, in eno, ki zahteva iskanje TODO oznak.
4. **Izmerite**: zabeležite čas vsakega od treh odgovorov v markdown celico. Ocenite, ali je zakasnitev sprejemljiva za vaš namen dela.

Nato napišite kratek odstavek o tem, **kaj bi premaknili v oblak in kaj bi obdržali lokalno** za tega recenzenta, in zakaj. Ocenjuje se, ali so lokalni sestavni deli pravilno povezani in ali je vaše hibridno razmišljanje pravilno — ne pa kakovost modela.

## Povzetek

V tej lekciji ste zgradili agenta, ki deluje popolnoma na vašem računalniku:

- **SLM-ji** menjajo širino za zasebnost, stroške in delo brez povezave — ter izstopajo, ko **orkestrirajo orodja** namesto, da bi imeli vse znanje sami.
- **Foundry Local** streže modele na napravi za **končno točko združljivo z OpenAI**, tako da se vaša koda agenta iz oblaka prenese z eno vrstično spremembo.
- **Qwen model za klic funkcij** omogoča zanesljivo lokalno klicanje orodij — in s tem lokalne *agente*.
- **Lokalni RAG** (Chroma) in **lokalni MCP** omogočata agentu zmogljivost brez zapuščanja naprave.
- **Hibridni vzorci** vam omogočajo usmerjanje po občutljivosti in zahtevnosti, z lokalnim kot elegantnim nadomestkom.

To zaključuje razširitev namestitve: Lekcija 16 je razširila agente v Microsoft Foundry, ta lekcija pa jih je zmanjšala na eno delovno postajo. Naslednja lekcija se posveča varnosti nameščenih agentov.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentacija</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacija za klic funkcij Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorska baza podatkov</a>

## Prejšnja lekcija

[Namestitev razširljivih agentov](../16-deploying-scalable-agents/README.md)

## Naslednja lekcija

[Zavarovanje AI agentov](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->