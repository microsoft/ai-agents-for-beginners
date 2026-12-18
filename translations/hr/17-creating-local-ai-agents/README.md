# Izrada lokalnih AI agenata pomoću Microsoft Foundry Local i Qwen

![Izrada lokalnih AI agenata](../../../translated_images/hr/lesson-17-thumbnail.f86434c595a408fc.webp)

Prethodna je lekcija skalirala agente *prema gore* u oblak. Ova ih spušta *dolje* na jedno računalo. Do kraja ćete imati funkcionalnog inženjerskog asistenta koji zaključuje, poziva alate, čita vaše datoteke i pretražuje vašu dokumentaciju — **bez ijednog poziva za zaključivanje u oblaku.**

Zašto biste to željeli? Tri razloga koja se stalno pojavljuju u stvarnom inženjerskom radu:

- **Privatnost.** Kod i dokumenti nikad ne napuštaju računalo. Nijedan upit, isječak ni podatak o klijentu ne prelazi mrežnu granicu.
- **Trošak.** Lokalno zaključivanje nema naknadu po tokenu. Možete cijeli dan ponavljati postupak za cijenu električne energije.
- **Rad izvan mreže.** U avionu, u zaštićenom objektu ili tijekom prekida rada, agent i dalje radi.

Kvaka je u tome što model iz oblaka na samom vrhu zamjenjujete **malim jezičnim modelom (SLM)** koji radi na vašem CPU-u, GPU-u ili NPU-u. Ova se lekcija bavi izradom agenata koji su *dobri* unutar tih ograničenja, umjesto da se prave kao da ona ne postoje.

## Uvod

Ova će lekcija obuhvatiti:

- **male jezične modele (SLM-ove)** — što su, u čemu su izvrsni, a u čemu nisu.
- **Microsoft Foundry Local** — okruženje za izvođenje koje preuzima i poslužuje modele na uređaju putem **API-ja kompatibilnog s OpenAI-jem**.
- **Qwen modele za pozivanje funkcija** — SLM-ove koji pouzdano generiraju pozive alata, što omogućuje da lokalni *agenti* (ne budu samo lokalni razgovor) .
- **Lokalni alati, lokalni RAG i lokalni MCP** — agentu daju mogućnosti bez oblaka.
- **Hibridni obrasci** — kada sve zadržati lokalno, a kada posegnuti za oblakom.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Objasniti kompromise pri korištenju SLM-ova i odabrati prikladne slučajeve upotrebe lokalnih agenata.
- Lokalno posluživati model Qwen pomoću alata Foundry Local i povezati se s njim putem krajnje točke kompatibilne s OpenAI-jem.
- Izraditi agenta koji poziva alate i u cijelosti radi na vašoj radnoj stanici.
- Dodati lokalni RAG nad vlastitim dokumentima pomoću lokalne vektorske baze podataka (Chroma).
- Povezati agenta s lokalnim MCP poslužiteljem i razmotriti hibridne lokalne/i oblačne arhitekture.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili prethodne lekcije i da se dobro snalazite u sljedećem:

- [Korištenje alata](../04-tool-use/README.md) (Lekcija 4) i [Agentski RAG](../05-agentic-rag/README.md) (Lekcija 5).
- [Agentski protokoli / MCP](../11-agentic-protocols/README.md) (Lekcija 11).
- Microsoftov [Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcija 14).

Trebat će vam i:

- Razvojna radna stanica. **8 GB RAM-a realan je minimum**; 16 GB ili više pruža dovoljno prostora. GPU ili NPU pomaže, ali nije obavezan.
- **Microsoft Foundry Local** instaliran (pogledajte odjeljak za postavljanje u nastavku).
- Python 3.12+ i paketi iz repozitorija [`requirements.txt`](../../../requirements.txt), kao i `foundry-local-sdk` (2.x), `openai`, te `chromadb` za ovu lekciju.

## Mali jezični modeli: pravi alat za lokalni rad

Model iz oblaka na samom vrhu ima stotine milijardi parametara i iza sebe podatkovni centar. SLM ima nekoliko milijardi parametara i mora stati u RAM vašeg prijenosnog računala. Ta razlika postavlja jasna očekivanja.

**SLM-ovi su dobri u:**

- strukturiranim, ograničenim zadacima — klasifikaciji, izdvajanju i sažimanju poznatog dokumenta.
- **Pozivanje alata** — odabiru funkcije koju treba pozvati i argumenata koje treba proslijediti.
- Brzom, jeftinom i privatnom radu s vlastitim podacima.

**SLM-ovi su slabiji u:**

- otvorenom zaključivanju s više koraka u velikom kontekstu.
- Opće znanje (vidjeli su manje i više zaboravljaju).

Stoga je najbolja strategija za lokalne agente: **prepustiti SLM-u koordinaciju, a zahtjevan posao alatima.** Model ne mora *poznavati* vašu bazu koda — mora znati kada pozvati `read_file` i `search_docs`. To izravno iskorištava prednosti SLM-a.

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

**Microsoft Foundry Local** lagano je okruženje za izvođenje koje preuzima, upravlja modelima i poslužuje ih u cijelosti na vašem računalu. Njegova nam je najvažnija značajka to što nudi **HTTP krajnju točku kompatibilnu s OpenAI-jem** — što znači da OpenAI SDK i OpenAI klijent u sklopu Microsoft Agent Frameworka rade s njom uz promjenu samo `base_url`. Sve što ste naučili o izradi agenata može se izravno primijeniti; mijenja se samo krajnja točka, iz oblaka u `localhost`.

Foundry Local automatski odabire i najbolju izvedbu modela za vaš hardver — CPU izvedbu, CUDA/GPU izvedbu ili NPU izvedbu — tako da ne morate ručno optimizirati za svako računalo.

### Postavljanje

Instalirajte Foundry Local (pogledajte [dokumentaciju](https://learn.microsoft.com/azure/foundry-local/get-started) za svoj OS), a zatim provjerite radi li:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kada se usluga pokrene, dobivate lokalnu krajnju točku kompatibilnu s OpenAI-jem (obično `http://localhost:PORT/v1`). Bilježnica koristi `foundry-local-sdk` za preuzimanje i učitavanje modela te pokretanje same krajnje točke, a zatim čita URL iz SDK-a, tako da ne morate ručno upisivati priključak.

## Pozivanje funkcija u Qwenu: zašto je važno

Agent je agent samo ako može pozivati alate. Mnogi SLM-ovi mogu razgovarati, ali nepouzdano generiraju neispravne pozive alata. **Qwen** modeli su trenirani za pozivanje funkcija i dosljedno generiraju dobro oblikovane strukture poziva alata — upravo to lokalni model za razgovor pretvara u lokalnog *agenta*.

Tijek je standardna petlja pozivanja alata koju već poznajete, samo što se izvodi na uređaju:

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

Pretraživanje dokumentacije područje je u kojem lokalni agenti pokazuju svoju vrijednost. Umjesto da se nadate da je SLM zapamtio dokumentaciju vašeg okvira, ugrađujete tu dokumentaciju u **lokalnu vektorsku bazu podataka** i dopuštate agentu da prema potrebi dohvaća relevantne odlomke.

Koristimo **Chroma**, ugrađenu vektorsku pohranu koja radi unutar procesa i ne zahtijeva upravljanje poslužiteljem. Cijeli je postupak lokalni: lokalni model za ugrađivanje → lokalni vektori → lokalno dohvaćanje → lokalni SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ovo je isti obrazac agentskog RAG-a iz 5. lekcije — jedina je promjena to što se svaka komponenta izvodi na vašem računalu.

## Lokalni MCP poslužitelji

[MCP](../11-agentic-protocols/README.md) je prijenosni protokol, a ne usluga u oblaku. MCP poslužitelj može se izvoditi kao lokalni proces na `stdio`, izlažući alate vašem agentu putem standardnog protokola. Tako možete u cijelosti izvan mreže ponovno koristiti sve veći ekosustav MCP poslužitelja — pristup datotečnom sustavu, git operacije, upite prema bazama podataka.

Sigurnosni je pristup drukčiji nego u oblaku, ali sigurnost nije zajamčena: lokalni MCP poslužitelj i dalje radi s dopuštenjima vašeg korisnika, zato ograničite što može dohvaćati (na direktorij projekta, a ne cijelu vašu početnu mapu) i tretirajte njegove izlaze kao ulazne podatke koje treba provjeriti.

## Hibridni obrasci oblaka i lokalnog rada

Lokalni pristup na prvom mjestu ne znači isključivo lokalni rad. Zreli sustavi usmjeravaju zahtjeve prema osjetljivosti i složenosti:

| Situacija | Gdje se izvodi |
| --- | --- |
| Osjetljivi kod / podaci ili rad izvan mreže | **Lokalni SLM** |
| Jednostavan, ograničen zadatak | **Lokalni SLM** (jeftino, brzo) |
| Zahtjevno zaključivanje s više koraka nad neosjetljivim podacima | **Model u oblaku** |
| Sve tijekom prekida rada | **Lokalni SLM** (postupno smanjenje kvalitete) |

Ovo odražava ideju **usmjeravanja modela** iz 16. lekcije — osim što je jedan od „modela” sada vaše vlastito računalo. Robusna arhitektura prelazi na lokalni rad kada oblak nije dostupan, pa kvaliteta agenta opada umjesto da on potpuno prestane raditi.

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

## Praktična vježba: lokalni inženjerski asistent

Otvorite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) i prođite kroz vježbu. Izradit ćete **lokalnog inženjerskog asistenta** koji radi u cijelosti na vašoj radnoj stanici i može:

1. **Pozivati alate** — putem Qwenova pozivanja funkcija uz Foundry Local.
2. **Izvoditi lokalne operacije s datotekama** — popisivati i čitati datoteke u direktoriju projekta.
3. **Analizirati kod** — izvještavati o osnovnim metrikama izvorne datoteke.
4. **Pretraživati dokumentaciju** — lokalni RAG nad mapom dokumentacije uz Chroma.
5. **Koristiti MCP** — povezati se s lokalnim MCP poslužiteljem (uz mogućnost preskakanja ako nijedan nije konfiguriran).

Ni u jednom se trenutku ne koristi zaključivanje u oblaku.

### Vodič kroz postupak

Asistent se povezuje s Foundry Localom putem krajnje točke kompatibilne s OpenAI-jem, pa kod agenta izgleda gotovo jednako kao u lekcijama o oblaku — mijenja se samo klijent:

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

Alati su obične Python funkcije ograničene na direktorij projekta:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Primijetite provjeru u sandboxu — čak i lokalno, alat koji čita proizvoljne putanje predstavlja rizik. Bilježnica ograničava svaki alat na jedan korijenski direktorij projekta.

## Provjera znanja

Provjerite svoje razumijevanje prije nego što prijeđete na zadatak.

**1. Navedite dva konkretna razloga za lokalno pokretanje agenta umjesto u oblaku.**

<details>
<summary>Odgovor</summary>

Bilo koja dva od sljedećih razloga: **privatnost** (kod i podaci nikad ne napuštaju računalo), **trošak** (nema naknade za zaključivanje po tokenu), i **rad izvan mreže** (radi bez mrežne veze — u avionu, u zaštićenom objektu ili tijekom prekida rada). Regulatorna/ograničenja usklađenosti koja zabranjuju slanje podataka izvan uređaja čest su razlog povezan s privatnošću.
</details>

**2. Koja je preporučena podjela rada između SLM-a i njegovih alata u lokalnom agentu i zašto?**

<details>
<summary>Odgovor</summary>

Neka SLM **koordinira** (odlučuje koji alat pozvati i s kojim argumentima) a neka **alati obavljaju zahtjevan posao** (čitaju datoteke, dohvaćaju dokumente, izračunavaju rezultate). SLM-ovi su dobri u ograničenim odlukama poput odabira alata, ali slabiji u širokom znanju i dugom zaključivanju s više koraka, pa oslanjanje na alate iskorištava njihove prednosti.
</details>

**3. Što omogućuje ponovnu upotrebu koda agenata iz oblaka uz Foundry Local?**

<details>
<summary>Odgovor</summary>

Foundry Local nudi **HTTP krajnju točku kompatibilnu s OpenAI-jem**. . OpenAI SDK i OpenAI klijent u sklopu Agent Frameworka rade s njom promjenom samo `base_url` (i upotrebom lokalnog API ključa rezerviranog mjesta). Sve ostalo u kodu agenta ostaje isto.
</details>

**4. Zašto posebno koristimo Qwen model za pozivanje funkcija, a ne bilo koji SLM?**

<details>
<summary>Odgovor</summary>

Zato što agent mora pouzdano generirati dobro oblikovane **pozive alata**. . Mnogi SLM-ovi mogu razgovarati, ali generiraju neispravne ili nedosljedne strukture poziva alata. Qwen modeli trenirani su za pozivanje funkcija i dosljedno generiraju pozive alata, što lokalni model za razgovor pretvara u funkcionalnog lokalnog agenta.
</details>

**5. Koje se komponente u lokalnom RAG postupku izvode na računalu?**

<details>
<summary>Odgovor</summary>

Sve: model za ugrađivanje, vektorska baza podataka (Chroma, na disku), korak dohvaćanja i SLM. Dokumenti se ugrađuju lokalno, pohranjuju lokalno i lokalno dohvaćaju, a lokalni model nad njima zaključuje — nijedna komponenta ne pristupa oblaku.
</details>

**6. Lokalni MCP poslužitelj izvodi se na vašem računalu. Znači li to da je automatski siguran? Koju mjeru opreza ipak trebate poduzeti?**

<details>
<summary>Odgovor</summary>

Ne. Lokalni MCP poslužitelj radi s dopuštenjima vašeg korisnika, pa može pristupiti svemu čemu možete pristupiti i vi. Ograničite ga na ono što mu je potrebno (na primjer, na jedan direktorij projekta, a ne na cijelu vašu početnu mapu) i tretirajte njegove izlaze kao ulazne podatke koje treba provjeriti prije djelovanja.
</details>

**7. Opišite smisleno pravilo hibridnog usmjeravanja koje uključuje lokalni model.**

<details>
<summary>Odgovor</summary>

Osjetljive zahtjeve ili zahtjeve koji se obrađuju izvan mreže usmjerite lokalnom SLM-u; jednostavne, ograničene zadatke usmjerite lokalnom SLM-u radi brzine i nižeg troška; zahtjevno zaključivanje s više koraka nad neosjetljivim podacima usmjerite modelu u oblaku; a ako oblak nije dostupan, prijeđite na lokalni SLM kako bi se kvaliteta agenta postupno smanjila umjesto da on potpuno prestane raditi. To je usmjeravanje modela iz (16. lekcije) pri čemu je lokalno računalo jedan od modela.
</details>

**8. Koliko je RAM-a realno najmanje potrebno za pokretanje lokalnog agenta u ovoj lekciji i što dobivate s više RAM-a?**

<details>
<summary>Odgovor</summary>

Otprilike **8 GB** realan je minimum; 16 GB ili više pruža dovoljno prostora. Više RAM-a omogućuje pokretanje većih i sposobnijih modela te čuvanje većeg konteksta u memoriji. GPU ili NPU ubrzava zaključivanje, ali nije obavezan — Foundry Local odabire CPU izvedbu kada akcelerator nije dostupan.
</details>

## Zadatak

Proširite lokalnog inženjerskog asistenta u **lokalnog recenzenta dokumentacije** za manji projekt po vlastitom izboru (ako želite, upotrijebite jednu od mapa s lekcijama u ovom repozitoriju).

Vaša predaja treba sadržavati:

1. **Indeksirajte stvarnu mapu s/dokumentacijom i kodom** u Chroma (najmanje pet datoteka).
2. **Dodajte `find_todos` alat** koji pretražuje projekt i pronalazi `TODO`/`FIXME` komentare te ih vraća s nazivom datoteke i brojem retka — uz istu provjeru sandboxa kao `read_file`.
3. **Postavite agentu tri pitanja** koja ga prisiljavaju da kombinira alate: jedno čisto RAG pitanje, jedno koje zahtijeva čitanje određene datoteke i jedno koje zahtijeva pronalaženje TODO stavki.
4. **Izmjerite ga**: izmjerite vrijeme svakog od triju odgovora i zabilježite ga u ćeliji Markdowna. Komentirajte je li latencija prihvatljiva za predviđeni tijek rada.

Zatim napišite kratak odlomak o tome **što biste premjestili u oblak, a što biste zadržali lokalno** za ovog recenzenta i zašto. Procjenjuje se jeste li ispravno povezali lokalne komponente i je li vaše hibridno zaključivanje utemeljeno — a ne kvaliteta modela.

## Sažetak

U ovoj ste lekciji izradili agenta koji se u cijelosti izvršava na vašem računalu:

- **Mali jezični modeli** žrtvuju širinu u korist privatnosti, nižih troškova i rada izvan mreže — a posebno su dobri kada **orkestriraju alate** umjesto da sami nose svo znanje.
- **Foundry Local** poslužuje modele na uređaju putem **krajnje točke kompatibilne s OpenAI-jem**, pa se vaš kod agenta u oblaku može prenijeti uz promjenu jednog retka.
- **Qwenovi modeli za pozivanje funkcija** omogućuju pouzdano lokalno pozivanje alata — a time i lokalne *agente* — čine mogućima.
- **Lokalni RAG** (Chroma) i **lokalni MCP** daju agentu mogućnosti, a da pritom ništa ne napušta računalo.
- **Hibridni obrasci** omogućuju usmjeravanje prema osjetljivosti i težini, uz lokalni sustav kao pouzdanu zamjensku opciju.

Time se zaokružuje putanja implementacije: u 16. lekciji proširili ste agente na Microsoft Foundry, a u ovoj ste ih lekciji sveli na jedno radno računalo. Sljedeća lekcija bavi se zaštitom implementiranih agenata.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentacija za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacija za Qwenovo pozivanje funkcija</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorska baza podataka</a>

## Prethodna lekcija

[Implementacija skalabilnih agenata](../16-deploying-scalable-agents/README.md)

## Sljedeća lekcija

[Zaštita AI agenata](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->