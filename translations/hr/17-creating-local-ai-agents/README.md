# Kreiranje lokalnih AI agenata pomoću Microsoft Foundry Local i Qwen

![Kreiranje lokalnih AI agenata](../../../translated_images/hr/lesson-17-thumbnail.f86434c595a408fc.webp)

Prethodna lekcija je skalirala agente *prema gore* u oblak. Ova ih spušta *dolje* na jedan stroj. Na kraju ćete imati funkcionalnog inženjerskog asistenta koji rezonira, poziva alate, čita vaše datoteke i pretražuje vašu dokumentaciju — **bez ijednog poziva za izvođenje u oblaku.**

Zašto biste to željeli? Tri razloga koja se stalno pojavljuju u stvarnom inženjerskom radu:

- **Privatnost.** Kod i dokumenti nikada ne izlaze s računala. Nijedan prompt, isječak ili podaci kupaca ne prelaze mrežnu granicu.
- **Trošak.** Lokalno izvođenje nema trošak po tokenu. Možete iterirati cijeli dan za cijenu električne energije.
- **Offline.** Na avionu, u sigurnom objektu ili tijekom ispada, agent i dalje funkcionira.

Caka je u tome što mijenjate vrhunski oblačni model za **Mali jezični model (SLM)** koji se izvodi na vašem CPU-u, GPU-u ili NPU-u. Ova lekcija je o izgradnji agenata koji su *dobri* unutar tog ograničenja, a ne o pretvaranju da ograničenja nema.

## Uvod

Ova će lekcija pokriti:

- **Mali jezični modeli (SLM)** — što su oni, gdje briljiraju, a gdje ne.
- **Microsoft Foundry Local** — runtime koji preuzima i servisira modele na uređaju putem **OpenAI kompatibilnog API-ja**.
- **Qwen modeli za pozivanje funkcija** — SLM-ovi koji pouzdano proizvode pozive alata, što čini moguće lokalne *agente* (ne samo lokalni chat).
- **Lokalni alati, lokalni RAG i lokalni MCP** — daju agentu sposobnost bez oblaka.
- **Hibridni obrasci** — kada zadržati stvari lokalno, a kada posegnuti za oblakom.

## Ciljevi učenja

Nakon završetka ove lekcije, znat ćete kako:

- Objasniti kompromise SLM-ova i odabrati odgovarajuće lokalne scenarije za agenta.
- Poslužiti Qwen model lokalno pomoću Foundry Local i povezati se na njega putem OpenAI kompatibilne točke pristupa.
- Izgraditi agenta za pozivanje alata koji se u potpunosti izvodi na vašem radnom računalu.
- Dodati lokalni RAG preko vlastitih dokumenata pomoću lokalne vektorske baze podataka (Chroma).
- Povezati agenta s lokalnim MCP poslužiteljem i razmišljati o hibridnim lokalnim/oblačnim dizajnima.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili prethodne lekcije i da ste upoznati s:

- [Korištenje alata](../04-tool-use/README.md) (Lekcija 4) i [Agentic RAG](../05-agentic-rag/README.md) (Lekcija 5).
- [Agentic protokoli / MCP](../11-agentic-protocols/README.md) (Lekcija 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcija 14).

Također će vam trebati:

- Radna stanica za programere. **8 GB RAM-a je realan minimum**; 16 GB+ je ugodno. GPU ili NPU pomažu, ali nisu obavezni.
- Instaliran **Microsoft Foundry Local** (pogledajte odjeljak za postavljanje u nastavku).
- Python 3.12+ i paketi iz repozitorija [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` i `chromadb` za ovu lekciju.

## Mali jezični modeli: pravi alat za lokalni rad

Vrhunski oblačni model ima stotine milijardi parametara i podatkovni centar iza sebe. SLM ima nekoliko milijardi parametara i mora stati u RAM vašeg laptopa. Ta razlika postavlja jasna očekivanja.

**SLM-ovi su dobri u:**

- Struktuiranim, ograničenim zadacima — klasifikacija, ekstrakcija, sažimanje poznatog dokumenta.
- **Pozivanje alata** — donošenje odluke koju funkciju pozvati i s kojim argumentima.
- Brzoj, jeftinoj i privatnoj iteraciji nad vašim podacima.

**SLM-ovi su slabiji u:**

- Otvorenom, višeskakajućem rezoniranju preko velikog konteksta.
- Općem znanju o svijetu (vidjeli su manje i više zaboravljaju).

Pobjednička strategija za lokalne agente je dakle: **neka SLM orkestrira, a neka alati odrađuju težak posao.** Model ne treba *znati* vaš kod — treba znati kada pozvati `read_file` i `search_docs`. To se izravno uklapa u prednosti SLM-a.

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

**Microsoft Foundry Local** je lagani runtime koji preuzima, upravlja i servisira modele potpuno na vašem računalu. Njegova najvažnija značajka za nas jest da izlaže **OpenAI-kompatibilnu HTTP točku pristupa** — što znači da OpenAI SDK i Microsoft Agent Framework-ov OpenAI klijent rade preko nje samo promjenom `base_url`. Sve što ste naučili o stvaranju agenata prenosi se izravno; jedino što se premješta jest točka pristupa s oblaka na `localhost`.

Foundry Local također automatski odabire najbolju verziju modela za vaš hardver — CPU, CUDA/GPU ili NPU build — tako da ne morate ručno optimizirati po stroju.

### Postavljanje

Instalirajte Foundry Local (pogledajte [dokumentaciju](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) za vaš OS), zatim potvrdite da radi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Kada servis pokrene, imate lokalnu OpenAI-kompatibilnu točku pristupa (obično `http://localhost:PORT/v1`). Bilježnica koristi `foundry-local-sdk` za preuzimanje i učitavanje modela te za pokretanje same točke pristupa, zatim čita URL iz SDK-a, tako da ne morate ručno kodirati port.

## Qwen pozivanje funkcija: zašto je važno

Agent je agent samo ako može pozivati alate. Mnogi SLM-ovi mogu chatati, ali proizvode nepouzdane, neispravne pozive alata. **Qwen** modeli su trenirani za pozivanje funkcija i dosljedno emitiraj dobro oblikovane strukture poziva alata — i to je ono što lokalni chat model pretvara u lokalnog *agenta*.

Tijek je standardni loop za pozivanje alata koji već poznajete, samo što se izvodi na uređaju:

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

Pretraživanje dokumentacije je mjesto gdje lokalni agenti ispunjavaju svoju svrhu. Umjesto da se nadate da je SLM zapamtio dokumentaciju vašeg frameworka, ugrađujete te dokumente u **lokalnu vektorsku bazu podataka** i dopuštate agentu da dohvaća relevantne dijelove po potrebi.

Koristimo **Chromu**, ugrađenu vektorsku pohranu koja radi u procesu bez potrebe za poslužiteljem. Cijeli je pipeline lokalni: lokalni model ugradnje → lokalni vektori → lokalno dohvaćanje → lokalni SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ovo je isti obrazac Agentic RAG iz Lekcije 5 — jedina promjena je da se svaki dio izvodi na vašem računalu.

## Lokalni MCP poslužitelji

[MCP](../11-agentic-protocols/README.md) je transport, a ne oblačni servis. MCP poslužitelj može raditi kao lokalni proces na `stdio`, izlažući alate vašem agentu putem standardnog protokola. To vam omogućuje da ponovno koristite rastući ekosustav MCP poslužitelja — pristup datotečnom sustavu, git operacije, baze podataka — potpuno offline.

Sigurnosni stav je drugačiji nego u oblaku, ali nije odsutan: lokalni MCP poslužitelj i dalje radi s korisničkim dozvolama, stoga ograničite što može dirati (direktorij projekta, a ne cijelu vašu početnu mapu) i tretirajte njegove izlaze kao ulaze za provjeru.

## Hibridni obrasci oblak-i-lokalno

Lokalno prvo ne znači isključivo lokalno. Zrela sustava usmjeravaju po osjetljivosti i težini:

| Situacija | Gdje se izvodi |
| --- | --- |
| Osjetljiv kod / podaci ili offline | **Lokalni SLM** |
| Jednostavan, ograničen zadatak | **Lokalni SLM** (jeftino, brzo) |
| Teško višestruko rezoniranje na neosjetljivim podacima | **Oblačni model** |
| Sve tijekom ispada | **Lokalni SLM** (pristojan pad) |

To odražava ideju **usmjeravanja modela** iz Lekcije 16 — samo što je sada jedan od "modela" vaše vlastito računalo. Robusni dizajn se vraća na lokalno kad oblak nije dostupan, tako da agent degradira u kvaliteti umjesto da potpuno zakaže.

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

Otvorite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) i radite na njoj. Izgradit ćete **lokalnog inženjerskog asistenta** koji radi u potpunosti na vašem radnom računalu i može:

1. **Pozivati alate** — putem Qwen poziva funkcija preko Foundry Local.
2. **Izvoditi lokalne datotečne operacije** — listati i čitati datoteke u direktoriju projekta.
3. **Analizirati kod** — izvještavati osnovne metrike o izvornim datotekama.
4. **Pretraživati dokumentaciju** — lokalni RAG preko mape dokumentacije s Chromom.
5. **Koristiti MCP** — povezati se s lokalnim MCP poslužiteljem (s gracioznim preskakanjem ako nijedan nije konfiguriran).

Tijekom cijelog procesa ne koristi se nijedan oblačni poziv za izvođenje.

### Pregled koraka

Asistent se povezuje s Foundry Local preko OpenAI-kompatibilne točke pristupa, pa kôd agenta izgleda gotovo identično kao u lekcijama za oblak — samo se mijenja klijent:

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

Obratite pažnju na provjeru sandboxa — čak i lokalno, alat koji čita proizvoljne putanje je rizik. Bilježnica drži svaki alat ograničen na korijenski direktorij projekta.

## Provjera znanja

Testirajte svoje razumijevanje prije prelaska na zadatak.

**1. Navedi dva konkretna razloga za pokretanje agenta lokalno, a ne u oblaku.**

<details>
<summary>Odgovor</summary>

Bilo koja dva od: **privatnost** (kod i podaci nikada ne napuštaju stroj), **trošak** (nema naplate po tokenu) i **mogućnost rada offline** (radi bez mreže — u avionu, u sigurnom objektu ili tijekom ispada). Regulativna/pristupačna ograničenja koja zabranjuju slanje podataka van uređaja čest su razlog za privatnost.
</details>

**2. Koja je preporučena podjela posla između SLM-a i njegovih alata u lokalnom agentu i zašto?**

<details>
<summary>Odgovor</summary>

Neka SLM **orkestrira** (odlučuje koji alat pozvati i s kojim argumentima), a **alati neka odrade težak posao** (čitanje datoteka, dohvat dokumenata, izračun rezultata). SLM-ovi su snažni u ograničenim odlukama poput odabira alata, ali slabiji u širokom znanju i dugom višeskakajućem rezoniranju, stoga oslanjanje na alate koristi njihovim prednostima.
</details>

**3. Što omogućuje ponovno korištenje koda oblačnog agenta s Foundry Local?**

<details>
<summary>Odgovor</summary>

Foundry Local izlaže **OpenAI-kompatibilnu HTTP točku pristupa**. OpenAI SDK i Agent Framework-ov OpenAI klijent rade preko nje samo promjenom `base_url` (i korištenjem lokalnog placeholder API ključa). Sve ostalo u kodu agenta ostaje isto.
</details>

**4. Zašto posebno koristimo Qwen model za pozivanje funkcija, a ne bilo koji SLM?**

<details>
<summary>Odgovor</summary>

Zato što agent mora proizvoditi pouzdane, pravilno oblikovane **pozive alata**. Mnogi SLM-ovi mogu chatati, ali emitiraju neispravne ili nedosljedne strukture poziva alata. Qwen modeli su trenirani za pozivanje funkcija i proizvode konzistentne pozive alata, što lokalni chat model pretvara u funkcionalnog lokalnog agenta.
</details>

**5. Koji se dijelovi u lokalnom RAG pipelineu izvode na stroju?**

<details>
<summary>Odgovor</summary>

Svi: model ugradnje, vektorska baza podataka (Chroma, na disku), korak dohvaćanja i SLM. Dokumenti se ugrađuju lokalno, pohranjuju lokalno, dohvaćaju lokalno i nad njima rezonira lokalni model — nijedan dio ne dira oblak.
</details>

**6. Lokalni MCP poslužitelj radi na vašem računalu. Znači li to automatski da je siguran? Koju mjeru opreza trebate i dalje poduzeti?**

<details>
<summary>Odgovor</summary>

Ne. Lokalni MCP poslužitelj radi s korisničkim dozvolama, pa može pristupiti svemu što i vi možete. Ograničite ga na ono što treba (na primjer, jedan direktorij projekta, a ne cijelu početnu mapu) i tretirajte njegove izlaze kao ulaze koje treba validirati prije korištenja.
</details>

**7. Opišite razuman hibridni pravilo usmjeravanja koje uključuje lokalni model.**

<details>
<summary>Odgovor</summary>

Usmjerite osjetljive ili offline zahtjeve lokalnom SLM-u; jednostavne i ograničene zadatke usmjerite lokalnom SLM-u radi brzine i troškova; teško višestruko rezoniranje na neosjetljivim podacima usmjerite oblačnom modelu; a vraćajte se na lokalni SLM ako oblak nije dostupan tako da agent degradira kvalitetu umjesto da zakaže. To je usmjeravanje modela (Lekcija 16) s lokalnim računalom kao jednim od modela.
</details>

**8. Koji je realan minimalni broj GB RAM-a za pokretanje lokalnog agenta u ovoj lekciji i što više RAM-a donosi?**

<details>
<summary>Odgovor</summary>

Oko **8 GB** je realan minimum; 16 GB+ je ugodno. Više RAM-a omogućuje pokretanje većih, sposobnijih modela i držanje više konteksta u memoriji. GPU ili NPU ubrzavaju izvođenje, ali nisu potrebni — Foundry Local odabire CPU verziju ako nema dostupnih akceleratora.
</details>

## Zadatak

Proširite lokalnog inženjerskog asistenta u **lokalnog recenzenta dokumentacije** za mali projekt po vlastitom izboru (po potrebi koristite neku od lekcijskih mapa ovog repozitorija).

Vaša prijava treba:

1. **Indeksirati stvarnu mapu dokumentacije/koda** u Chromu (najmanje pet datoteka).
2. **Dodajte `find_todos` alat** koji skenira projekt za komentare `TODO`/`FIXME` i vraća ih s datotekom i brojem linije — uz isti sandbox provjeru kao `read_file`.
3. **Postavite agentu tri pitanja** koja ga prisiljavaju na kombiniranje alata: jedno čisto RAG pitanje, jedno koje zahtijeva čitanje određene datoteke i jedno koje traži TODO-e.
4. **Izmjerite to**: mjerenje trajanja svakog od tri odgovora i zabilježite ih u markdown ćeliji. Komentirajte je li latencija prihvatljiva za vaš predviđeni radni tijek.

Zatim napišite kratak odlomak o **što biste premjestili u oblak, a što biste zadržali lokalno** za ovog recenzenta i zašto. Procjenjuje se jesu li lokalne komponente ispravno povezane i je li vaše hibridno rezoniranje ispravno — ne kvaliteta modela.

## Sažetak

U ovoj ste lekciji izgradili agenta koji radi u potpunosti na vašem vlastitom računalu:

- **SLM-ovi** žrtvuju širinu za privatnost, cijenu i rad bez interneta — i sjajni su kada **orkestriraju alate** umjesto da sami nose sva znanja.
- **Foundry Local** pokreće modele na uređaju iza **OpenAI-kompatibilnog endpointa**, pa vaš kod cloud agenta prelazi s jednom promjenom linije.
- **Qwen modeli s funkcijskim pozivima** omogućuju pouzdano lokalno pozivanje alata — a time i lokalnih *agenta*.
- **Lokalni RAG** (Chroma) i **lokalni MCP** daju agentu sposobnosti bez napuštanja računala.
- **Hibridni obrasci** omogućuju usmjeravanje prema osjetljivosti i složenosti, s lokalnim kao gracioznim rezervnim rješenjem.

Ovim je dovršen put implementacije: Lekcija 16 skalirala je agente u Microsoft Foundry, a ova ih je lekcija skalirala na jedno radno mjesto. Sljedeća se lekcija bavi sigurnošću implementiranih agenata.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentacija</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentation za Qwen pozivanje funkcija</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorska baza podataka</a>

## Prethodna lekcija

[Deploying Scalable Agents](../16-deploying-scalable-agents/README.md)

## Sljedeća lekcija

[Securing AI Agents](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->