# Izrada lokalnih AI agenata pomoću Microsoft Foundry Local i Qwena

![Izrada lokalnih AI agenata](../../../translated_images/hr/lesson-17-thumbnail.f86434c595a408fc.webp)

Prethodna je lekcija agente skalirala *prema gore*, u oblak. Ova ih spušta *dolje*, na jedno računalo. Na kraju ćete imati funkcionalnog inženjerskog asistenta koji zaključuje, poziva alate, čita vaše datoteke i pretražuje vašu dokumentaciju — **bez ijednog poziva za zaključivanje u oblaku.**

Zašto biste to željeli? Tri razloga koja se stalno pojavljuju u stvarnom inženjerskom radu:

- **Privatnost.** Kod i dokumenti nikad ne napuštaju računalo. Nijedan upit, isječak ni podaci o klijentima ne prelaze mrežnu granicu.
- **Trošak.** Lokalno zaključivanje nema trošak po tokenu. Možete raditi iteracije cijeli dan uz trošak električne energije.
- **Rad izvan mreže.** U avionu, u sigurnom objektu ili tijekom prekida rada agent i dalje funkcionira.

Kvaka je u tome što se odričete vrhunskog modela u oblaku u korist **malog jezičnog modela (SLM)** koji radi na vašem CPU-u, GPU-u ili NPU-u. Ova je lekcija o izradi agenata koji su *dobri* unutar tog ograničenja, a ne o pretvaranju da ograničenje ne postoji.

## Uvod

Ova će lekcija obraditi:

- **Male jezične modele (SLM-ove)** — što su, u čemu su izvrsni, a u čemu nisu.
- **Microsoft Foundry Local** — okruženje za izvođenje koje preuzima modele i poslužuje ih na uređaju putem **API-ja kompatibilnog s OpenAI-jem**.
- **Modele Qwen za pozivanje funkcija** — SLM-ove koji pouzdano generiraju pozive alata, što omogućuje lokalne *agente* (a ne samo lokalni razgovor).
- **Lokalne alate, lokalni RAG i lokalni MCP** — omogućavanje rada agenta bez oblaka.
- **Hibridne obrasce** — kada sve zadržati lokalno, a kada posegnuti za oblakom.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Objasniti kompromise SLM-ova i odabrati prikladne slučajeve upotrebe lokalnih agenata.
- Lokalno posluživati model Qwen pomoću Foundry Local i povezati se s njim putem krajnje točke kompatibilne s OpenAI-jem.
- Izraditi agenta koji poziva alate i radi u potpunosti na vašoj radnoj stanici.
- Dodati lokalni RAG nad vlastitim dokumentima pomoću lokalne vektorske baze podataka (Chroma).
- Povezati agenta s lokalnim MCP poslužiteljem i promišljati o hibridnim lokalnim/oblačnim dizajnima.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili prethodne lekcije i da se snalazite u sljedećem:

- [Upotreba alata](../04-tool-use/README.md) (lekcija 4) i [agentski RAG](../05-agentic-rag/README.md) (lekcija 5).
- [Agentski protokoli / MCP](../11-agentic-protocols/README.md) (lekcija 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcija 14).

Trebat će vam i:

- Radna stanica za razvoj. **8 GB RAM-a realni je minimum**; 16 GB ili više pruža ugodno iskustvo. GPU ili NPU pomaže, ali nije nužan.
- Instaliran **Microsoft Foundry Local** (pogledajte odjeljak za postavljanje u nastavku).
- Python 3.12+ i paketi iz repozitorija [`requirements.txt`](../../../requirements.txt), kao i `foundry-local-sdk` (2.x), `openai` i `chromadb` za ovu lekciju.

## Mali jezični modeli: pravi alat za lokalni rad

Vrhunski model u oblaku ima stotine milijardi parametara i podatkovni centar iza sebe. SLM ima nekoliko milijardi parametara i mora stati u RAM vašeg prijenosnog računala. Ta razlika postavlja jasna očekivanja.

**SLM-ovi su dobri u:**

- Strukturiranim zadacima s jasno definiranim granicama — klasifikaciji, izdvajanju i sažimanju poznatog dokumenta.
- **Pozivanju alata** — odlučivanju koju funkciju pozvati i s kojim argumentima.
- Brzim, jeftinim i privatnim iteracijama na vašim vlastitim podacima.

**SLM-ovi su slabiji u:**

- Otvorenom zaključivanju s više koraka nad velikim kontekstom.
- Širokom općem znanju (vidjeli su manje i više zaboravljaju).

Stoga je pobjednička strategija za lokalne agente sljedeća: **neka SLM orkestrira, a neka alati odrade većinu posla.** Model ne mora *poznavati* vašu bazu koda — mora znati kada pozvati `read_file` i `search_docs`. To izravno iskorištava prednosti SLM-a.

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

**Microsoft Foundry Local** lagano je okruženje za izvođenje koje preuzima, upravlja i poslužuje modele u potpunosti na vašem računalu. Za nas je najvažnije to što izlaže **HTTP krajnju točku kompatibilnu s OpenAI-jem** — što znači da OpenAI SDK i OpenAI klijent Microsoft Agent Frameworka rade s njom uz promjenu samo `base_url`. Sve što ste naučili o izradi agenata izravno se prenosi; samo se krajnja točka premješta iz oblaka u `localhost`.

Foundry Local također automatski odabire najbolju izvedbu modela za vaš hardver — izvedbu za CPU, CUDA/GPU ili NPU — pa ne morate ručno optimizirati za svako računalo.

### Postavljanje

Instalirajte Foundry Local (u [dokumentaciji](https://learn.microsoft.com/azure/foundry-local/get-started) potražite upute za svoj OS), a zatim provjerite radi li:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kada se usluga pokrene, na raspolaganju vam je lokalna krajnja točka kompatibilna s OpenAI-jem (obično `http://localhost:PORT/v1`). Bilježnica koristi `foundry-local-sdk` za preuzimanje i učitavanje modela te za pokretanje same krajnje točke, a zatim čita URL iz SDK-a, tako da ne morate unaprijed zadati priključak.

## Pozivanje funkcija s Qwenom: zašto je važno

Agent je agent samo ako može pozivati alate. Mnogi SLM-ovi mogu razgovarati, ali generiraju nepouzdane, neispravno oblikovane pozive alata. Modeli **Qwen** trenirani su za pozivanje funkcija i dosljedno generiraju dobro oblikovane strukture poziva alata — upravo to lokalni model za razgovor pretvara u lokalnog *agenta*.

Tijek rada standardna je petlja pozivanja alata koju već poznajete, samo što se izvršava na uređaju:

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

Pretraživanje dokumentacije mjesto je gdje lokalni agenti dokazuju svoju vrijednost. Umjesto da se nadate kako je SLM zapamtio dokumentaciju vašeg okvira, ugrađujete tu dokumentaciju u **lokalnu vektorsku bazu podataka** i dopuštate agentu da po potrebi dohvaća relevantne odlomke.

Koristimo **Chromu**, ugrađenu vektorsku pohranu koja radi unutar procesa i ne zahtijeva upravljanje poslužiteljem. Cjevovod je u potpunosti lokalan: lokalni model za ugradnju → lokalni vektori → lokalno dohvaćanje → lokalni SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Riječ je o istom obrascu agentskog RAG-a iz lekcije 5 — jedina je promjena to što se svaka komponenta izvršava na vašem računalu.

## Lokalni MCP poslužitelji

[MCP](../11-agentic-protocols/README.md) je transportni mehanizam, a ne usluga u oblaku. MCP poslužitelj može se pokrenuti kao lokalni proces na `stdio` i izlagati alate vašem agentu putem standardnog protokola. Tako možete ponovno upotrijebiti sve veći ekosustav MCP poslužitelja — za pristup datotečnom sustavu, git operacije i upite prema bazama podataka — u potpunosti izvan mreže.

Sigurnosni je pristup drukčiji nego u oblaku, ali sigurnost nije nevažna: lokalni MCP poslužitelj i dalje radi s dopuštenjima vašeg korisnika, pa ograničite što može dohvatiti (direktorij projekta, a ne cijelu vašu osobnu mapu) i njegove izlaze smatrajte ulaznim podacima koje treba provjeriti.

## Hibridni obrasci rada u oblaku i lokalno

Lokalni pristup na prvom mjestu ne znači da se sve mora odvijati samo lokalno. Zreli sustavi usmjeravaju zahtjeve prema osjetljivosti i težini:

| Situacija | Gdje se izvršava |
| --- | --- |
| Osjetljiv kod/podaci ili rad izvan mreže | **Lokalni SLM** |
| Jednostavan zadatak s jasno definiranim granicama | **Lokalni SLM** (jeftin, brz) |
| Zahtjevno zaključivanje s više koraka nad neosjetljivim podacima | **Model u oblaku** |
| Sve, tijekom prekida rada | **Lokalni SLM** (graciozna degradacija) |

To odražava ideju **usmjeravanja modela** iz lekcije 16 — osim što je jedan od „modela” sada vaše vlastito računalo. Robustan dizajn prelazi na lokalni rad kada oblak nije dostupan, pa se kvaliteta agenta smanjuje umjesto da agent potpuno prestane raditi.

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

Otvorite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) i prođite kroz njega. Izradit ćete **lokalnog inženjerskog asistenta** koji radi u potpunosti na vašoj radnoj stanici i može:

1. **Pozivati alate** — pozivanjem funkcija s Qwenom putem Foundry Local.
2. **Izvoditi lokalne operacije s datotekama** — prikazati popis datoteka u direktoriju projekta i čitati ih.
3. **Analizirati kod** — izvijestiti o osnovnim mjernim podacima za izvornu datoteku.
4. **Pretraživati dokumentaciju** — lokalni RAG nad mapom s dokumentacijom pomoću Chrome.
5. **Koristiti MCP** — povezati se s lokalnim MCP poslužiteljem (uz uredno preskakanje ako nijedan nije konfiguriran).

Nigdje se ne koristi zaključivanje u oblaku.

### Objašnjenje postupka

Asistent se povezuje s Foundry Local putem krajnje točke kompatibilne s OpenAI-jem, pa kod agenta izgleda gotovo jednako kao u lekcijama o oblaku — mijenja se samo klijent:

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

Obratite pozornost na provjeru izoliranog okruženja — čak i lokalno, alat koji čita proizvoljne putanje predstavlja rizik. Bilježnica ograničava svaki alat na jedan korijenski direktorij projekta.

## Provjera znanja

Provjerite razumijevanje prije nego što prijeđete na zadatak.

**1. Navedite dva konkretna razloga za pokretanje agenta lokalno umjesto u oblaku.**

<details>
<summary>Odgovor</summary>

Bilo koja dva od sljedećih razloga: **privatnost** (kod i podaci nikad ne napuštaju računalo), **trošak** (nema troška zaključivanja po tokenu) i **mogućnost rada izvan mreže** (radi bez mreže — u avionu, sigurnom objektu ili tijekom prekida rada). Regulatorni zahtjevi ili zahtjevi usklađenosti koji zabranjuju slanje podataka izvan uređaja čest su razlog za važnost privatnosti.
</details>

**2. Kako je preporučljivo podijeliti posao između SLM-a i njegovih alata u lokalnom agentu i zašto?**

<details>
<summary>Odgovor</summary>

Neka SLM **orkestrira** (odlučuje koji alat pozvati i s kojim argumentima), a **alati neka odrade većinu posla** (čitaju datoteke, dohvaćaju dokumente, izračunavaju rezultate). SLM-ovi su dobri u odlukama s jasno definiranim granicama, poput odabira alata, ali su slabiji u širokom znanju i dugom zaključivanju s više koraka, pa oslanjanje na alate iskorištava njihove prednosti.
</details>

**3. Što omogućuje ponovnu upotrebu koda agenta za oblak s Foundry Local?**

<details>
<summary>Odgovor</summary>

Foundry Local izlaže **HTTP krajnju točku kompatibilnu s OpenAI-jem**. OpenAI SDK i OpenAI klijent Agent Frameworka rade s njom ako promijenite samo `base_url` (i upotrijebite lokalni rezervni API ključ). Sve ostalo u kodu agenta ostaje isto.
</details>

**4. Zašto konkretno koristimo Qwenov model za pozivanje funkcija, a ne bilo koji SLM?**

<details>
<summary>Odgovor</summary>

Zato što agent mora generirati pouzdane, dobro oblikovane **pozive alata**. Mnogi SLM-ovi mogu razgovarati, ali generiraju neispravne ili nedosljedne strukture poziva alata. Modeli Qwen trenirani su za pozivanje funkcija i dosljedno generiraju pozive alata, čime se lokalni model za razgovor pretvara u funkcionalnog lokalnog agenta.
</details>

**5. Koje se komponente u lokalnom RAG cjevovodu izvršavaju na računalu?**

<details>
<summary>Odgovor</summary>

Sve: model za ugradnju, vektorska baza podataka (Chroma, na disku), korak dohvaćanja i SLM. Dokumenti se ugrađuju lokalno, pohranjuju lokalno i dohvaćaju lokalno, a zaključivanje se provodi lokalnim modelom — nijedna komponenta ne dotiče oblak.
</details>

**6. Lokalni MCP poslužitelj radi na vašem računalu. Znači li to da je automatski siguran? Koju biste mjeru opreza ipak trebali poduzeti?**

<details>
<summary>Odgovor</summary>

Ne. Lokalni MCP poslužitelj radi s dopuštenjima vašeg korisnika, pa može pristupiti svemu čemu i vi možete. Ograničite ga na ono što mu je potrebno (primjerice, na jedan direktorij projekta umjesto na cijelu osobnu mapu) i njegove izlaze smatrajte ulaznim podacima koje treba provjeriti prije poduzimanja radnji.
</details>

**7. Opišite razumno pravilo hibridnog usmjeravanja koje uključuje lokalni model.**

<details>
<summary>Odgovor</summary>

Usmjerite osjetljive zahtjeve ili zahtjeve izvan mreže na lokalni SLM; jednostavne zadatke s jasno definiranim granicama usmjerite na lokalni SLM radi brzine i uštede; zahtjevno zaključivanje s više koraka nad neosjetljivim podacima usmjerite na model u oblaku; a ako oblak nije dostupan, prijeđite na lokalni SLM kako bi se kvaliteta agenta postupno smanjila umjesto da agent prestane raditi. Riječ je o usmjeravanju modela (lekcija 16), pri čemu je lokalno računalo jedan od modela.
</details>

**8. Kolika je realna minimalna količina RAM-a za pokretanje lokalnog agenta u ovoj lekciji i što dobivate s više RAM-a?**

<details>
<summary>Odgovor</summary>

Realni minimum iznosi oko **8 GB**; 16 GB ili više pruža ugodno iskustvo. Više RAM-a omogućuje pokretanje većih i sposobnijih modela te zadržavanje većeg konteksta u memoriji. GPU ili NPU ubrzava zaključivanje, ali nije nužan — Foundry Local odabire izvedbu za CPU ako akcelerator nije dostupan.
</details>

## Zadatak

Proširite lokalnog inženjerskog asistenta u **lokalnog pregledavatelja dokumentacije** za mali projekt po vlastitom izboru (ako želite, upotrijebite jednu od mapa s lekcijama iz ovog repozitorija).

Vaš zadatak treba:

1. **Indeksirati stvarnu mapu s dokumentacijom/kodom** u Chromi (najmanje pet datoteka).
2. **Dodajte alat `find_todos`** koji pregledava projekt u potrazi za komentarima `TODO`/`FIXME` i vraća ih zajedno s nazivom datoteke i brojem retka — uz istu provjeru sandboxa kao `read_file`.
3. **Postavite agentu tri pitanja** koja ga primoravaju na kombiniranje alata: jedno pitanje koje se oslanja isključivo na RAG, jedno koje zahtijeva čitanje određene datoteke i jedno koje zahtijeva pronalaženje TODO-ova.
4. **Izmjerite**: zabilježite vrijeme potrebno za svaki od triju odgovora u ćeliji Markdowna. Napišite je li latencija prihvatljiva za predviđeni tijek rada.

Zatim napišite kratak odlomak o tome **što biste za ovog preglednika premjestili u oblak, a što biste zadržali lokalno** i zašto. Procjenjuje se jesu li lokalne komponente ispravno povezane i je li vaše hibridno zaključivanje utemeljeno — a ne kvaliteta modela.

## Sažetak

U ovoj ste lekciji izradili agenta koji se u cijelosti izvodi na vašem računalu:

- **SLM-ovi** mijenjaju širinu primjene za privatnost, trošak i izvanmrežni rad — a posebno su dobri kad **orkestriraju alate** umjesto da sami pohranjuju svo znanje.
- **Foundry Local** pokreće modele na uređaju putem **krajnje točke kompatibilne s OpenAI-jem**, pa se vaš kod agenta u oblaku može prenijeti jednom izmjenom retka.
- **Qwenovi modeli za pozivanje funkcija** omogućuju pouzdano lokalno pozivanje alata — a time i lokalne *agente*.
- **Lokalni RAG** (Chroma) i **lokalni MCP** agentu daju mogućnosti bez napuštanja računala.
- **Hibridni obrasci** omogućuju usmjeravanje prema osjetljivosti i težini, uz lokalni sustav kao jednostavnu rezervnu opciju.

Time se zaokružuje ciklus implementacije: u Lekciji 16 proširili ste agente u Microsoft Foundry, a u ovoj ste ih lekciji sveli na jednu radnu stanicu. Sljedeća lekcija bavi se zaštitom implementiranih agenata.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentacija za Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacija za Qwenovo pozivanje funkcija</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorska baza podataka Chroma</a>

## Prethodna lekcija

[Implementacija skalabilnih agenata](../16-deploying-scalable-agents/README.md)

## Sljedeća lekcija

[Zaštita AI agenata](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->