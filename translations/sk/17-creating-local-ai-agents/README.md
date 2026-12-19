# Vytváranie lokálnych AI agentov pomocou Microsoft Foundry Local a Qwen

![Vytváranie lokálnych AI agentov](../../../translated_images/sk/lesson-17-thumbnail.f86434c595a408fc.webp)

V predchádzajúcej lekcii sme agentov škálovali *nahor* do cloudu. V tejto lekcii ich presunieme *nadol* na jeden počítač. Na konci budete mať funkčného asistenta pre vývojárov, ktorý uvažuje, používa nástroje, číta vaše súbory a prehľadáva dokumentáciu — **bez jediného inferenčného volania do cloudu.**

Prečo by ste to chceli? V skutočnej vývojárskej práci sa neustále opakujú tri dôvody:

- **Súkromie.** Kód ani dokumenty neopustia počítač. Žiadny prompt, úryvok ani údaje o zákazníkoch neprekročia hranicu siete.
- **Náklady.** Za lokálnu inferenciu sa neplatí za tokeny. Môžete celý deň iterovať za cenu elektriny.
- **Práca offline.** V lietadle, v zabezpečenom zariadení alebo počas výpadku agent stále funguje.

Háčik je v tom, že namiesto špičkového cloudového modelu používate **malý jazykový model (SLM)** bežiaci na vašom CPU, GPU alebo NPU. Táto lekcia sa venuje vytváraniu agentov, ktorí sú *dobrí* aj pri tomto obmedzení, namiesto predstierania, že neexistuje.

## Úvod

V tejto lekcii sa budeme venovať:

- **malým jazykovým modelom (SLM)** — čo sú, v čom vynikajú a v čom nie.
- **Microsoft Foundry Local** — prostrediu, ktoré sťahuje a spúšťa modely priamo v zariadení prostredníctvom **rozhrania API kompatibilného s OpenAI**.
- **modelom Qwen na volanie funkcií** — SLM, ktoré spoľahlivo generujú volania nástrojov, vďaka čomu sú lokálni *agenti* (viac než len lokálny chat) možní.
- **lokálnym nástrojom, lokálnemu RAG a lokálnemu MCP** — vďaka ktorým agent získava schopnosti bez cloudu.
- **hybridným vzorcom** — kedy ponechať všetko lokálne a kedy využiť cloud.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť kompromisy pri používaní SLM a vybrať vhodné prípady použitia lokálnych agentov.
- Spustiť model Qwen lokálne pomocou Foundry Local a pripojiť sa k nemu cez koncový bod kompatibilný s OpenAI.
- Vytvoriť agenta využívajúceho nástroje, ktorý beží celý na vašej pracovnej stanici.
- Pridať lokálny RAG nad vlastnými dokumentmi pomocou lokálnej vektorovej databázy (Chroma).
- Pripojiť agenta k lokálnemu serveru MCP a uvažovať o hybridných návrhoch kombinujúcich lokálne a/cloudové riešenia.

## Predpoklady

Táto lekcia predpokladá, že ste absolvovali predchádzajúce lekcie a ovládate:

- [Používanie nástrojov](../04-tool-use/README.md) (Lekcia 4) a [agentický RAG](../05-agentic-rag/README.md) (Lekcia 5).
- [agentické protokoly / MCP](../11-agentic-protocols/README.md) (Lekcia 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcia 14).

Budete tiež potrebovať:

- Vývojársku pracovnú stanicu. **Realistickým minimom je 8 GB RAM**; Pohodlnejších je 16 GB alebo viac. GPU alebo NPU pomôže, ale nie je nevyhnutné.
- **Microsoft Foundry Local** nainštalované (pozrite si nižšie časť o nastavení).
- Python 3.12+ a balíky z repozitára [`requirements.txt`](../../../requirements.txt), ako aj `foundry-local-sdk` (2.x), `openai`a `chromadb` pre túto lekciu.

## Malé jazykové modely: správny nástroj na lokálnu prácu

Špičkový cloudový model má stovky miliárd parametrov a za sebou dátové centrum. SLM má niekoľko miliárd parametrov a musí sa zmestiť do pamäte RAM vášho notebooku. Tento rozdiel určuje, čo možno realisticky očakávať.

**SLM sú dobré na:**

- štruktúrované úlohy s jasnými hranicami — klasifikáciu, extrakciu a sumarizáciu známeho dokumentu.
- **Volanie nástrojov** — rozhodovanie o tom, ktorú funkciu zavolať a s akými argumentmi.
- Rýchle, lacné a súkromné iterovanie s vlastnými údajmi.

**SLM sú slabšie v:**

- otvorenom uvažovaní s viacerými krokmi nad rozsiahlym kontextom.
- Širokých znalostiach o svete (videli toho menej a viac zabúdajú).

Víťazná stratégia pre lokálnych agentov je teda: **nechať SLM koordinovať prácu a ťažkú prácu prenechať nástrojom.** Model nemusí *poznať* vašu kódovú základňu — musí vedieť, kedy zavolať `read_file` a `search_docs`. To priamo zodpovedá silným stránkam SLM.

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

**Microsoft Foundry Local** je ľahké prostredie, ktoré sťahuje, spravuje a spúšťa modely výhradne vo vašom počítači. Jeho najdôležitejšou vlastnosťou je pre nás to, že poskytuje **koncový bod HTTP kompatibilný s OpenAI** — to znamená, že súprava SDK OpenAI aj klient OpenAI v Microsoft Agent Framework fungujú s ním po zmene iba `base_url`. Všetko, čo ste sa naučili o vytváraní agentov, môžete použiť priamo; mení sa len koncový bod, z cloudu na `localhost`.

Foundry Local tiež automaticky vyberie najvhodnejšiu zostavu modelu pre váš hardvér — zostavu pre CPU, zostavu CUDA/pre GPU alebo zostavu pre NPU — takže nemusíte ručne optimalizovať pre každý počítač.

### Nastavenie

Nainštalujte Foundry Local (pozrite si [dokumentáciu](https://learn.microsoft.com/azure/foundry-local/get-started) pre svoj operačný systém), potom overte, že funguje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Po spustení služby máte k dispozícii lokálny koncový bod kompatibilný s OpenAI (zvyčajne `http://localhost:PORT/v1`). Notebook používa `foundry-local-sdk` na stiahnutie a načítanie modelu a spustenie samotného koncového bodu; následne načíta adresu URL zo súpravy SDK, takže port nemusíte pevne zadávať.

## Volanie funkcií v Qwen: prečo je dôležité

Agent je agentom len vtedy, ak dokáže volať nástroje. Mnohé SLM dokážu viesť konverzáciu, ale generujú nespoľahlivé alebo chybne naformátované volania nástrojov. **Modely Qwen** sú trénované na volanie funkcií a konzistentne vytvárajú správne naformátované štruktúry volaní nástrojov — práve vďaka tomu sa z lokálneho chatovacieho modelu stáva lokálny *agent*.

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

Vyhľadávanie v dokumentácii je oblasť, v ktorej sa lokálne agenty najviac osvedčia. Namiesto nádeje, že si SLM zapamätal dokumentáciu vášho frameworku, vložíte túto dokumentáciu do **lokálnej vektorovej databázy** a agent si podľa potreby vyhľadá relevantné časti.

Používame **Chroma**, vložené vektorové úložisko, ktoré beží v rámci procesu a nevyžaduje správu servera. Celý proces prebieha lokálne: lokálny model vkladania → lokálne vektory → lokálne vyhľadávanie → lokálny SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ide o rovnaký vzor agentického RAG z lekcie 5 — mení sa len to, že každý komponent beží vo vašom počítači.

## Lokálne servery MCP

[MCP](../11-agentic-protocols/README.md) je prenosový protokol, nie cloudová služba. Server MCP môže bežať ako lokálny proces na `stdio`, pričom sprístupňuje nástroje vášmu agentovi prostredníctvom štandardného protokolu. Takto môžete úplne offline využívať čoraz širší ekosystém serverov MCP — prístup k súborovému systému, operácie s gitom či databázové dotazy.

Bezpečnostná situácia sa líši od cloudu, ale riziká nezmizli: lokálny server MCP stále beží s oprávneniami vášho používateľa, preto obmedzte, k čomu má prístup (napríklad na adresár projektu, nie na celý váš domovský priečinok) a s jeho výstupmi zaobchádzajte ako so vstupmi, ktoré treba overiť.

## Hybridné vzory pre cloud a lokálne prostredie

Lokálny prístup na prvom mieste neznamená iba lokálne. Vyspelé systémy smerujú úlohy podľa citlivosti a náročnosti:

| Situácia | Kde sa vykonáva |
| --- | --- |
| Citlivý kód / údaje alebo práca offline | **Lokálny SLM** |
| Jednoduchá úloha s jasnými hranicami | **Lokálny SLM** (lacný a rýchly) |
| Náročné uvažovanie s viacerými krokmi nad necitlivými údajmi | **Cloudový model** |
| Všetko počas výpadku | **Lokálny SLM** (plynulé zníženie úrovne služby) |

To zodpovedá myšlienke **smerovania modelov** z lekcie 16 — s tým rozdielom, že jeden z „modelov“ je teraz váš vlastný počítač. Odolný návrh pri nedostupnosti cloudu prejde na lokálne riešenie, takže kvalita agenta sa zníži namiesto toho, aby úplne prestal fungovať.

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

## Praktické cvičenie: lokálny asistent pre vývojárov

Otvorte [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) a prejdite si ho. Vytvoríte **lokálneho asistenta pre vývojárov** ktorý beží celý na vašej pracovnej stanici a dokáže:

1. **Volať nástroje** — pomocou volania funkcií v Qwen cez Foundry Local.
2. **Vykonávať lokálne operácie so súbormi** — vypisovať a čítať súbory v adresári projektu.
3. **Analyzovať kód** — uvádzať základné metriky zdrojového súboru.
4. **Vyhľadávať v dokumentácii** — lokálny RAG nad priečinkom s dokumentáciou pomocou Chroma.
5. **Používať MCP** — pripájať sa k lokálnemu serveru MCP (s elegantným preskočením, ak nie je nakonfigurovaný žiadny server).

V žiadnom okamihu sa nepoužíva inferencia v cloude.

### Postup

Asistent sa pripája k Foundry Local cez koncový bod kompatibilný s OpenAI, takže kód agenta vyzerá takmer rovnako ako v lekciách o cloude — mení sa len klient:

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

Nástrojmi sú bežné funkcie Pythonu s prístupom obmedzeným na adresár projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Všimnite si kontrolu izolovaného prostredia — aj lokálne predstavuje nástroj, ktorý číta ľubovoľné cesty, riziko. Notebook obmedzuje každý nástroj na jeden koreňový adresár projektu.

## Kontrola vedomostí

Pred prechodom k zadaniu si overte, či ste učivo pochopili.

**1. Uveďte dva konkrétne dôvody, prečo spustiť agenta lokálne namiesto v cloude.**

<details>
<summary>Odpoveď</summary>

Ktorékoľvek dva z týchto dôvodov: **súkromie** (kód a údaje nikdy neopustia počítač), **náklady** (žiadne poplatky za inferenciu podľa počtu tokenov)a **možnosť pracovať offline** (funguje bez siete — v lietadle, v zabezpečenom zariadení alebo počas výpadku). Regulačné/požiadavky na súlad, ktoré zakazujú odosielanie údajov mimo zariadenia, sú častým dôvodom súvisiacim so súkromím.
</details>

**2. Aké je odporúčané rozdelenie práce medzi SLM a jeho nástroje v lokálnom agentovi a prečo?**

<details>
<summary>Odpoveď</summary>

Nechajte SLM **koordinovať** (rozhodovať, ktorý nástroj zavolať a s akými argumentmi) a nechajte **nástroje robiť ťažkú prácu** (čítať súbory, vyhľadávať dokumentáciu a počítať výsledky). SLM dobre zvládajú rozhodnutia s jasnými hranicami, napríklad výber nástroja, ale slabšie si počínajú pri rozsiahlych znalostiach a uvažovaní s mnohými krokmi, preto využívanie nástrojov zodpovedá ich silným stránkam.
</details>

**3. Vďaka čomu možno opätovne použiť kód cloudového agenta s Foundry Local?**

<details>
<summary>Odpoveď</summary>

Foundry Local poskytuje koncový bod HTTP **kompatibilný s OpenAI**. . Súprava SDK OpenAI aj klient OpenAI v Agent Framework fungujú po zmene iba `base_url` (a použití lokálneho zástupného kľúča API). Všetko ostatné v kóde agenta zostáva rovnaké.
</details>

**4. Prečo používame konkrétne model Qwen na volanie funkcií, a nie ľubovoľný SLM?**

<details>
<summary>Odpoveď</summary>

Pretože agent musí spoľahlivo vytvárať správne naformátované **volania nástrojov**. . Mnohé SLM dokážu viesť konverzáciu, ale vytvárajú chybné alebo nekonzistentné štruktúry volaní nástrojov. Modely Qwen sú trénované na volanie funkcií a vytvárajú konzistentné volania nástrojov, vďaka čomu sa z lokálneho chatovacieho modelu stáva funkčný lokálny agent.
</details>

**5. Ktoré komponenty lokálneho procesu RAG bežia v danom počítači?**

<details>
<summary>Odpoveď</summary>

Všetky: model vkladania, vektorová databáza (Chroma na disku), krok vyhľadávania aj SLM. Dokumenty sa lokálne vkladajú, ukladajú a vyhľadávajú a následne ich spracúva lokálny model — žiadny komponent neprichádza do kontaktu s cloudom.
</details>

**6. Lokálny server MCP beží vo vašom počítači. Znamená to, že je automaticky bezpečný? Aké opatrenie by ste aj tak mali prijať?**

<details>
<summary>Odpoveď</summary>

Nie. Lokálny server MCP beží s oprávneniami vášho používateľa, takže môže pristupovať ku všetkému, ku čomu môžete pristupovať aj vy. Obmedzte jeho prístup na to, čo potrebuje (napríklad na jeden adresár projektu namiesto celého vášho domovského priečinka) a s jeho výstupmi zaobchádzajte ako so vstupmi, ktoré treba pred vykonaním akcie overiť.
</details>

**7. Opíšte rozumné pravidlo hybridného smerovania, ktoré zahŕňa lokálny model.**

<details>
<summary>Odpoveď</summary>

Citlivé požiadavky alebo požiadavky pri práci offline smerujte na lokálny SLM; jednoduché úlohy s jasnými hranicami smerujte na lokálny SLM kvôli rýchlosti a nízkym nákladom; náročné uvažovanie s viacerými krokmi nad necitlivými údajmi smerujte na cloudový model; a ak cloud nie je dostupný, prepnite na lokálny SLM, aby sa kvalita agenta plynulo znížila namiesto toho, aby prestal fungovať. Ide o smerovanie modelov (z lekcie 16) s lokálnym počítačom ako jedným z modelov.
</details>

**8. Aké je realistické minimálne množstvo RAM potrebné na spustenie lokálneho agenta z tejto lekcie a čo vám prinesie viac RAM?**

<details>
<summary>Odpoveď</summary>

Približne **8 GB** je realistické minimum; pohodlnejších je 16 GB alebo viac. Viac RAM umožňuje spúšťať väčšie a schopnejšie modely a uchovávať v pamäti viac kontextu. GPU alebo NPU zrýchľuje inferenciu, ale nie je nevyhnutné — ak nie je k dispozícii akcelerátor, Foundry Local vyberie zostavu pre CPU.
</details>

## Zadanie

Rozšírte lokálneho asistenta pre vývojárov na **lokálneho recenzenta dokumentácie** pre malý projekt podľa vlastného výberu (ak chcete, použite niektorý z priečinkov lekcií v tomto repozitári).

Vaše riešenie má:

1. **Indexovať skutočný priečinok s dokumentáciou//kódom** do Chroma (aspoň päť súborov).
2. **Pridajte nástroj `find_todos` nástroj** ktorý prehľadá projekt a vyhľadá `TODO`/`FIXME` komentáre a vráti ich spolu s názvom súboru a číslom riadka — pri zachovaní rovnakej kontroly sandboxu ako `read_file`.
3. **Položte agentovi tri otázky** ktoré ho prinútia kombinovať nástroje: jednu čisto RAG otázku, jednu, ktorá si vyžaduje prečítať konkrétny súbor, a jednu, ktorá vyžaduje nájsť úlohy TODO.
4. **Zmerajte to**: Zmerajte čas každej z troch odpovedí a zaznamenajte ho do bunky Markdown. Vyjadrite sa, či je latencia prijateľná pre zamýšľaný pracovný postup.

Potom napíšte krátky odsek o tom, **čo by ste presunuli do cloudu a čo by ste ponechali lokálne** pre tohto recenzenta a prečo. Hodnotí sa, či sú lokálne komponenty správne prepojené a či je vaše hybridné uvažovanie rozumné — nie kvalita modelu.

## Zhrnutie

V tejto lekcii ste vytvorili agenta, ktorý beží výlučne na vašom vlastnom počítači:

- **SLM** obetujú šírku záberu v prospech súkromia, nižších nákladov a offline prevádzky — a vynikajú, keď **koordinujú nástroje** namiesto toho, aby sami obsahovali všetky potrebné znalosti.
- **Foundry Local** poskytuje modely priamo v zariadení prostredníctvom **koncového bodu kompatibilného s OpenAI**, takže váš kód cloudového agenta môžete preniesť jedinou zmenou na jednom riadku.
- **Modely Qwen s volaním funkcií** umožňujú spoľahlivé lokálne volanie nástrojov — a tým aj lokálnych *agentov* —.
- **Lokálne RAG** (Chroma) a **lokálne MCP** poskytujú agentovi funkcie bez toho, aby opustili počítač.
- **Hybridné vzory** umožňujú smerovať požiadavky podľa citlivosti a náročnosti, pričom lokálne spracovanie slúži ako plynulá záložná možnosť.

Týmto sa uzatvára cesta nasadzovania: V lekcii 16 ste rozšírili agentov pomocou Microsoft Foundry a v tejto lekcii ste ich zmenšili na jeden pracovný počítač. Ďalšia lekcia sa zameria na zabezpečenie nasadených agentov.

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