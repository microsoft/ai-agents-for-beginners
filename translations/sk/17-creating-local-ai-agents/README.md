# Vytváranie lokálnych agentov AI pomocou Microsoft Foundry Local a Qwen

![Vytváranie lokálnych agentov AI](../../../translated_images/sk/lesson-17-thumbnail.f86434c595a408fc.webp)

V predchádzajúcej lekcii sme agentov rozšírili *smerom nahor* do cloudu. Táto lekcia ich presúva *nadol* na jeden počítač. Na jej konci budete mať funkčného technického asistenta, ktorý uvažuje, volá nástroje, číta vaše súbory a vyhľadáva v dokumentácii — **bez jediného inferenčného volania do cloudu.**

Prečo by ste to chceli? V skutočnej technickej práci sa neustále stretávame s tromi dôvodmi:

- **Súkromie.** Kód a dokumenty nikdy neopustia počítač. Žiadny prompt, úryvok ani údaje zákazníkov neprekročia hranice siete.
- **Náklady.** Lokálna inferencia nemá poplatok za tokeny. Môžete celý deň iterovať za cenu elektriny.
- **Offline režim.** V lietadle, v zabezpečenom zariadení alebo počas výpadku agent stále funguje.

Háčik je v tom, že vymieňate špičkový cloudový model za **malý jazykový model (SLM)** spustený na vašom CPU, GPU alebo NPU. Táto lekcia je o vytváraní agentov, ktorí sú v rámci tohto obmedzenia *dobrí*, namiesto predstierania, že toto obmedzenie neexistuje.

## Úvod

Táto lekcia sa bude venovať:

- **Malé jazykové modely (SLM)** — čo sú, v čom vynikajú a v čom nie.
- **Microsoft Foundry Local** — prostrediu, ktoré sťahuje a poskytuje modely priamo v zariadení prostredníctvom **API kompatibilného s OpenAI**.
- **Modelom Qwen s volaním funkcií** — SLM, ktoré spoľahlivo vytvárajú volania nástrojov, vďaka čomu sú možné lokálne *agenty* (nielen lokálny chat).
- **Lokálnym nástrojom, lokálnemu RAG a lokálnemu MCP** — ako agentovi poskytnúť schopnosti bez cloudu.
- **Hybridným vzorom** — kedy ponechať úlohy lokálne a kedy využiť cloud.

## Ciele výučby

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť kompromisy pri používaní SLM a vybrať vhodné prípady použitia lokálnych agentov.
- Lokálne poskytovať model Qwen pomocou Foundry Local a pripájať sa k nemu cez koncový bod kompatibilný s OpenAI.
- Vytvoriť agenta, ktorý volá nástroje a beží výlučne na vašej pracovnej stanici.
- Pridať lokálny RAG nad vlastnými dokumentmi pomocou lokálnej vektorovej databázy (Chroma).
- Pripojiť agenta k lokálnemu serveru MCP a uvažovať o hybridných lokálnych/cloudových návrhoch.

## Predpoklady

Táto lekcia predpokladá, že ste absolvovali predchádzajúce lekcie a ovládate:

- [Používanie nástrojov](../04-tool-use/README.md) (lekcia 4) a [Agentický RAG](../05-agentic-rag/README.md) (lekcia 5).
- [Agentické protokoly / MCP](../11-agentic-protocols/README.md) (lekcia 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcia 14).

Budete tiež potrebovať:

- Vývojársku pracovnú stanicu. **Realistickým minimom je 8 GB RAM**; 16 GB a viac poskytuje pohodlnú rezervu. GPU alebo NPU pomôže, ale nie je nevyhnutné.
- Nainštalovaný **Microsoft Foundry Local** (pozrite si nižšie uvedenú časť o nastavení).
- Python 3.12+ a balíky z repozitára [`requirements.txt`](../../../requirements.txt), ako aj `foundry-local-sdk` (2.x), `openai` a `chromadb` pre túto lekciu.

## Malé jazykové modely: správny nástroj na lokálnu prácu

Špičkový cloudový model má stovky miliárd parametrov a za sebou dátové centrum. SLM má niekoľko miliárd parametrov a musí sa zmestiť do pamäte RAM vášho notebooku. Tento rozdiel určuje jasné očakávania.

**SLM sú dobré v:**

- Štruktúrovaných, ohraničených úlohách — klasifikácii, extrakcii a sumarizácii známeho dokumentu.
- **Volaní nástrojov** — rozhodovaní, ktorú funkciu zavolať a s akými argumentmi.
- Rýchlom, lacnom a súkromnom iterovaní s vlastnými údajmi.

**SLM sú slabšie v:**

- Otvorenom, viacstupňovom uvažovaní nad rozsiahlym kontextom.
- Širokých všeobecných znalostiach (videli toho menej a viac zabúdajú).

Víťazná stratégia pre lokálnych agentov je preto takáto: **nechajte SLM koordinovať a náročnú prácu prenechajte nástrojom.** Model nemusí *poznať* vašu kódovú základňu — potrebuje vedieť, kedy zavolať `read_file` a `search_docs`. To priamo využíva silné stránky SLM.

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

**Microsoft Foundry Local** je odľahčené prostredie, ktoré sťahuje, spravuje a poskytuje modely výlučne na vašom počítači. Jeho najdôležitejšou vlastnosťou pre nás je, že sprístupňuje **HTTP koncový bod kompatibilný s OpenAI** — čo znamená, že OpenAI SDK a klient OpenAI v Microsoft Agent Framework fungujú s ním po jedinej zmene v `base_url`. Všetko, čo ste sa naučili o vytváraní agentov, sa dá použiť priamo; mení sa iba koncový bod, ktorý sa presúva z cloudu na `localhost`.

Foundry Local tiež automaticky vyberie najvhodnejšiu zostavu modelu pre váš hardvér — zostavu pre CPU, CUDA/GPU alebo NPU — takže nemusíte každú zostavu ručne optimalizovať pre konkrétny počítač.

### Nastavenie

Nainštalujte Foundry Local (pokyny pre váš operačný systém nájdete v [dokumentácii](https://learn.microsoft.com/azure/foundry-local/get-started)) a potom overte, že funguje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Po spustení služby máte lokálny koncový bod kompatibilný s OpenAI (zvyčajne `http://localhost:PORT/v1`). Notebook používa `foundry-local-sdk` na stiahnutie a načítanie modelu a spustenie samotného koncového bodu, potom načíta URL z SDK, takže port nemusíte pevne zakódovať.

## Volanie funkcií v Qwen: prečo je dôležité

Agent je agentom len vtedy, ak dokáže volať nástroje. Mnohé SLM dokážu viesť chat, ale vytvárajú nespoľahlivé, nesprávne formátované volania nástrojov. Modely **Qwen** sú trénované na volanie funkcií a konzistentne vytvárajú správne štruktúrované volania nástrojov — práve vďaka tomu sa z lokálneho chatovacieho modelu stáva lokálny *agent*.

Postup je rovnaká štandardná slučka volania nástrojov, ktorú už poznáte, len prebieha priamo v zariadení:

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

## Lokálny RAG

Vyhľadávanie v dokumentácii je oblasť, v ktorej sa lokálni agenti osvedčia. Namiesto toho, aby ste dúfali, že si SLM zapamätal dokumentáciu vášho rámca, vložíte túto dokumentáciu do **lokálnej vektorovej databázy** a agentovi umožníte podľa potreby načítať relevantné úryvky.

Používame **Chroma**, vložené úložisko vektorov, ktoré beží priamo v procese a nevyžaduje správu servera. Celý proces prebieha lokálne: lokálny model na vkladanie → lokálne vektory → lokálne vyhľadávanie → lokálne SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ide o rovnaký vzor agentického RAG ako v lekcii 5 — jedinou zmenou je, že každý komponent beží na vašom počítači.

## Lokálne servery MCP

[MCP](../11-agentic-protocols/README.md) je transport, nie cloudová služba. Server MCP môže bežať ako lokálny proces na `stdio` a sprístupňovať nástroje vášmu agentovi prostredníctvom štandardného protokolu. Vďaka tomu môžete celý offline znovu použiť rastúci ekosystém serverov MCP — prístup k súborovému systému, operácie Git, databázové dotazy.

Bezpečnostný profil sa od cloudu líši, ale bezpečnosť nechýba: lokálny server MCP stále beží s oprávneniami vášho používateľa, preto obmedzte, k čomu má prístup (na adresár projektu, nie na celý váš domovský priečinok), a jeho výstupy považujte za vstupy, ktoré treba overiť.

## Hybridné cloudové a lokálne vzory

Prístup „najprv lokálne“ neznamená „iba lokálne“. Vyspelé systémy smerujú požiadavky podľa citlivosti a náročnosti:

| Situácia | Kde sa vykonáva |
| --- | --- |
| Citlivý kód / údaje alebo práca offline | **Lokálne SLM** |
| Jednoduchá, ohraničená úloha | **Lokálne SLM** (lacné, rýchle) |
| Náročné viacstupňové uvažovanie nad necitlivými údajmi | **Cloudový model** |
| Všetko počas výpadku | **Lokálne SLM** (plynulé zníženie kvality) |

Tento prístup odráža myšlienku **smerovania modelov** z lekcie 16 — s tým rozdielom, že jedným z „modelov“ je teraz váš vlastný počítač. Odolný návrh pri nedostupnosti cloudu prepne na lokálny režim, takže kvalita agenta sa zníži namiesto toho, aby agent úplne prestal fungovať.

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

## Praktické cvičenie: lokálny technický asistent

Otvorte [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) a postupujte podľa neho. Vytvoríte **lokálneho technického asistenta**, ktorý beží výlučne na vašej pracovnej stanici a dokáže:

1. **Volať nástroje** — prostredníctvom volania funkcií v Qwen cez Foundry Local.
2. **Vykonávať lokálne operácie so súbormi** — vypisovať a čítať súbory v adresári projektu.
3. **Analyzovať kód** — vytvárať základné metriky zdrojového súboru.
4. **Vyhľadávať v dokumentácii** — lokálny RAG nad priečinkom s dokumentáciou pomocou Chroma.
5. **Používať MCP** — pripájať sa k lokálnemu serveru MCP (s možnosťou bezpečného preskočenia, ak nie je nakonfigurovaný žiadny server).

Inferencia v cloude sa nepoužíva v žiadnom kroku.

### Priebeh

Asistent sa pripája k Foundry Local cez koncový bod kompatibilný s OpenAI, takže kód agenta vyzerá takmer rovnako ako v cloudových lekciách — mení sa iba klient:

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

Nástroje sú obyčajné funkcie Pythonu s prístupom obmedzeným na adresár projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Všimnite si kontrolu izolovaného prostredia — aj lokálne predstavuje nástroj, ktorý číta ľubovoľné cesty, riziko. Notebook obmedzuje každý nástroj na jeden koreňový adresár projektu.

## Overenie znalostí

Pred pokračovaním k zadaniu si overte, či látke rozumiete.

**1. Uveďte dva konkrétne dôvody, prečo spustiť agenta lokálne namiesto v cloude.**

<details>
<summary>Odpoveď</summary>

Ktorékoľvek dva z týchto dôvodov: **súkromie** (kód a údaje nikdy neopustia počítač), **náklady** (žiadny poplatok za inferenciu podľa počtu tokenov) a **možnosť práce offline** (funguje bez siete — v lietadle, v zabezpečenom zariadení alebo počas výpadku). Častým dôvodom súkromia sú regulačné požiadavky a požiadavky na súlad s predpismi, ktoré zakazujú odosielať údaje mimo zariadenia.
</details>

**2. Aké je odporúčané rozdelenie práce medzi SLM a jeho nástroje v lokálnom agentovi a prečo?**

<details>
<summary>Odpoveď</summary>

Nechajte SLM **koordinovať** (rozhodovať, ktorý nástroj zavolať a s akými argumentmi) a **náročnú prácu prenechajte nástrojom** (čítanie súborov, vyhľadávanie dokumentov, výpočty výsledkov). SLM sú dobré v ohraničených rozhodnutiach, ako je výber nástroja, ale slabšie v širokých znalostiach a dlhom viacstupňovom uvažovaní, preto ich využívanie týmto spôsobom zodpovedá ich silným stránkam.
</details>

**3. Vďaka čomu možno znovu použiť kód cloudového agenta s Foundry Local?**

<details>
<summary>Odpoveď</summary>

Foundry Local sprístupňuje **HTTP koncový bod kompatibilný s OpenAI**. OpenAI SDK a klient OpenAI v Agent Framework s ním fungujú po zmene iba hodnoty `base_url` (a použití lokálneho zástupného kľúča API). Všetko ostatné v kóde agenta zostáva rovnaké.
</details>

**4. Prečo používame konkrétne model Qwen s volaním funkcií namiesto ľubovoľného SLM?**

<details>
<summary>Odpoveď</summary>

Pretože agent musí vytvárať spoľahlivé, správne štruktúrované **volania nástrojov**. Mnohé SLM dokážu viesť chat, ale vytvárajú nesprávne formátované alebo nekonzistentné štruktúry volaní nástrojov. Modely Qwen sú trénované na volanie funkcií a vytvárajú konzistentné volania nástrojov, vďaka čomu sa z lokálneho chatovacieho modelu stáva funkčný lokálny agent.
</details>

**5. Ktoré komponenty lokálneho procesu RAG bežia na počítači?**

<details>
<summary>Odpoveď</summary>

Všetky: model na vkladanie, vektorová databáza (Chroma na disku), krok vyhľadávania a SLM. Dokumenty sa vkladajú, ukladajú a vyhľadávajú lokálne a uvažuje nad nimi lokálny model — žiadny komponent nekomunikuje s cloudom.
</details>

**6. Lokálny server MCP beží na vašom počítači. Znamená to, že je automaticky bezpečný? Aké opatrenie by ste aj tak mali prijať?**

<details>
<summary>Odpoveď</summary>

Nie. Lokálny server MCP beží s oprávneniami vášho používateľa, takže má prístup ku všetkému, ku čomu máte prístup vy. Obmedzte jeho prístup na to, čo potrebuje (napríklad na jeden adresár projektu namiesto celého domovského priečinka) a pred použitím jeho výstupov ich považujte za vstupy, ktoré treba overiť.
</details>

**7. Opíšte rozumné pravidlo hybridného smerovania, ktoré zahŕňa lokálny model.**

<details>
<summary>Odpoveď</summary>

Citlivé požiadavky alebo požiadavky offline smerujte do lokálneho SLM; jednoduché ohraničené úlohy smerujte do lokálneho SLM kvôli rýchlosti a nákladom; náročné viacstupňové uvažovanie nad necitlivými údajmi smerujte do cloudového modelu; a ak cloud nie je dostupný, prepnite na lokálne SLM, aby sa kvalita agenta plynulo znížila namiesto toho, aby agent prestal fungovať. Ide o smerovanie modelov (lekcia 16), kde je jedným z modelov lokálny počítač.
</details>

**8. Aká je realistická minimálna veľkosť RAM na spustenie lokálneho agenta z tejto lekcie a čo vám poskytne väčšia RAM?**

<details>
<summary>Odpoveď</summary>

Realistickým minimom je približne **8 GB**; 16 GB a viac poskytuje pohodlnú rezervu. Väčšia RAM umožňuje spúšťať väčšie a schopnejšie modely a udržiavať v pamäti viac kontextu. GPU alebo NPU zrýchľuje inferenciu, ale nie je nevyhnutné — ak nie je dostupný žiadny akcelerátor, Foundry Local vyberie zostavu pre CPU.
</details>

## Zadanie

Rozšírte lokálneho technického asistenta na **lokálneho kontrolóra dokumentácie** pre malý projekt podľa vlastného výberu (ak chcete, použite priečinok s niektorou lekciou z tohto repozitára).

Vaše riešenie by malo:

1. **Indexovať skutočný priečinok s dokumentáciou/kódom** do Chroma (aspoň päť súborov).
2. **Pridajte nástroj `find_todos`**, ktorý prehľadá projekt a nájde komentáre `TODO`/`FIXME` a vráti ich aj s názvom súboru a číslom riadka — pri zachovaní rovnakej kontroly sandboxu ako pri `read_file`.
3. **Položte agentovi tri otázky**, ktoré ho prinútia kombinovať nástroje: jednu čisto RAG otázku, jednu, ktorá vyžaduje prečítanie konkrétneho súboru, a jednu, ktorá vyžaduje nájdenie úloh TODO.
4. **Zmerajte to**: zmerajte čas každej z troch odpovedí a zaznamenajte ho do bunky Markdownu. Vyjadrite sa, či je latencia prijateľná pre váš zamýšľaný pracovný postup.

Potom napíšte krátky odsek o tom, **čo by ste presunuli do cloudu a čo by ste ponechali lokálne** pre tohto kontrolóra a prečo. Hodnotí sa, či sú lokálne komponenty správne prepojené a či je vaše hybridné uvažovanie správne — nie kvalita modelu.

## Zhrnutie

V tejto lekcii ste vytvorili agenta, ktorý funguje výlučne na vašom počítači:

- **SLM** uprednostňujú súkromie, nízke náklady a fungovanie offline pred šírkou záberu — a vynikajú, keď **koordinujú nástroje**, namiesto toho, aby samy obsahovali všetky znalosti.
- **Foundry Local** obsluhuje modely priamo v zariadení prostredníctvom **koncového bodu kompatibilného s OpenAI**, takže váš kód cloudového agenta možno preniesť jedinou zmenou riadka.
- **Modely Qwen s volaním funkcií** umožňujú spoľahlivé lokálne volanie nástrojov — a tým aj vytváranie lokálnych *agentov*.
- **Lokálne RAG** (Chroma) a **lokálne MCP** poskytujú agentovi možnosti bez toho, aby opustil počítač.
- **Hybridné vzory** umožňujú smerovať požiadavky podľa citlivosti a náročnosti, pričom lokálne riešenie slúži ako spoľahlivá záloha.

Týmto sa završuje cesta nasadzovania: v lekcii 16 ste škálovali agentov smerom nahor do Microsoft Foundry a v tejto lekcii ste ich zmenšili na jeden pracovný počítač. Nasledujúca lekcia sa zameriava na zabezpečenie nasadených agentov.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentácia k Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentácia k Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentácia k volaniu funkcií v Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorová databáza Chroma</a>

## Predchádzajúca lekcia

[Nasadzovanie škálovateľných agentov](../16-deploying-scalable-agents/README.md)

## Nasledujúca lekcia

[Zabezpečenie agentov AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->