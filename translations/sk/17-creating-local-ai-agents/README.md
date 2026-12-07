# Vytváranie lokálnych AI agentov pomocou Microsoft Foundry Local a Qwen

![Vytváranie lokálnych AI agentov](../../../translated_images/sk/lesson-17-thumbnail.f86434c595a408fc.webp)

Predchádzajúca lekcia škálovala agentov *hore* do cloudu. Táto ich posúva *dole* na jeden stroj. Na konci budete mať fungujúceho inžinierskeho asistenta, ktorý uvažuje, volá nástroje, číta vaše súbory a vyhľadáva vo vašej dokumentácii — **bez jediného volania inferencie do cloudu.**

Prečo by ste to chceli? Tri dôvody, ktoré sa často objavujú v reálnej inžinierskej práci:

- **Súkromie.** Kód a dokumenty nikdy neopustia stroj. Žiadny prompt, žiadny úryvok, žiadne zákaznícke dáta neprechádzajú sieťovou hranicou.
- **Náklady.** Lokálna inferencia nemá žiadne vyúčtovanie za token. Môžete iterovať celý deň za cenu elektriny.
- **Offline.** V lietadle, v zabezpečenom zariadení alebo počas výpadku agent stále pracuje.

Háčik je v tom, že vymieňate špičkový cloudový model za **Malý jazykový model (SLM)** bežiaci na vašom CPU, GPU alebo NPU. Táto lekcia je o budovaní agentov, ktorí sú *dobrí* v rámci tohto obmedzenia, namiesto predstierania, že obmedzenie neexistuje.

## Úvod

Táto lekcia pokryje:

- **Malé jazykové modely (SLM)** — čo sú zač, kde vynikajú a kde nie.
- **Microsoft Foundry Local** — runtime, ktorý sťahuje a obsluhuje modely priamo na zariadení cez **OpenAI-kompatibilné API**.
- **Qwen modely s volaním funkcií** — SLM, ktoré spoľahlivo generujú volania nástrojov, čo umožňuje lokálnych *agentov* (nielen lokálny chat).
- **Lokálne nástroje, lokálny RAG a lokálny MCP** — dávajú agentovi schopnosť bez cloudu.
- **Hybridné vzory** — kedy udržať veci lokálne a kedy sa obrátiť na cloud.

## Ciele učenia

Po dokončení tejto lekcie budete vedieť:

- Vysvetliť kompromisy SLM a vybrať vhodné prípady použitia lokálnych agentov.
- Lokálne obsluhovať Qwen model pomocou Foundry Local a pripojiť sa k nemu cez OpenAI-kompatibilný endpoint.
- Postaviť agenta volajúceho nástroje, ktorý beží kompletne na vašom pracovnom stroji.
- Pridať lokálny RAG na vaše vlastné dokumenty pomocou lokálnej vektorovej databázy (Chroma).
- Pripojiť agenta k lokálnemu MCP serveru a uvažovať o hybridných lokálnych/cloudových dizajnoch.

## Predpoklady

Táto lekcia predpokladá, že ste dokončili predchádzajúce lekcie a ste oboznámení s:

- [Používanie nástrojov](../04-tool-use/README.md) (Lekcia 4) a [Agentický RAG](../05-agentic-rag/README.md) (Lekcia 5).
- [Agentické protokoly / MCP](../11-agentic-protocols/README.md) (Lekcia 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcia 14).

Tiež budete potrebovať:

- Vývojársky pracovný stroj. **8 GB RAM je reálny minimum**; 16 GB+ je pohodlných. GPU alebo NPU pomáha, ale nie je nevyhnutný.
- Nainštalovaný **Microsoft Foundry Local** (pozri sekciu nastavenia nižšie).
- Python 3.12+ a balíky v repozitári [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` a `chromadb` pre túto lekciu.

## Malé jazykové modely: Správny nástroj pre lokálnu prácu

Najnovší cloudový model má stovky miliárd parametrov a za ním stojí dátové centrum. SLM má niekoľko miliárd parametrov a musí sa zmestiť do RAM vášho notebooku. Tento rozdiel nastavuje jasné očakávania.

**SLM sú dobré na:**

- Štruktúrované, obmedzené úlohy — klasifikáciu, extrakciu, zhrnutie známeho dokumentu.
- **Volanie nástrojov** — rozhodovanie, ktorú funkciu zavolať a s akými argumentmi.
- Rýchlu, lacnú a súkromnú iteráciu na vlastných dátach.

**SLM sú slabšie v:**

- Otvorenom, viacstupňovom uvažovaní cez veľký kontext.
- Širokých vedomostiach o svete (videli menej a viac zabúdajú).

Víťazná stratégia pre lokálnych agentov je teda: **nechajte SLM riadiť a nechajte nástroje odovzdávať ťažkú prácu.** Model nemusí *poznať* váš zdrojový kód — musí vedieť, kedy zavolať `read_file` a `search_docs`. To priamo hrá do silných stránok SLM.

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

**Microsoft Foundry Local** je ľahký runtime, ktorý sťahuje, spravuje a obsluhuje modely kompletne na vašom stroji. Jeho najdôležitejšou vlastnosťou pre nás je, že vystavuje **OpenAI-kompatibilný HTTP endpoint** — čo znamená, že OpenAI SDK a OpenAI klient Microsoft Agent Frameworku s ním fungujú len so zmenou `base_url`. Všetko, čo ste sa naučili o budovaní agentov, sa priamo prenáša; jediná zmena je, že endpoint presuniete z cloudu na `localhost`.

Foundry Local tiež automaticky vyberá najlepšiu verziu modelu pre váš hardvér — CPU build, CUDA/GPU build alebo NPU build — takže nemusíte ručne optimalizovať pre každý stroj.

### Nastavenie

Nainštalujte Foundry Local (pozrite si [dokumentáciu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) pre váš OS), potom potvrďte, že funguje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Keď je služba spustená, máte lokálny OpenAI-kompatibilný endpoint (typicky `http://localhost:PORT/v1`). Notebook používa `foundry-local-sdk` na stiahnutie a nahratie modelu a na spustenie endpointu, potom načítava URL zo SDK, takže nemusíte tvrdo kódovať port.

## Volanie funkcií Qwen: Prečo je to dôležité

Agent je agent len vtedy, ak dokáže volať nástroje. Mnoho SLM dokáže chatovať, ale produkujú nespoľahlivé, deformované volania nástrojov. **Qwen** modely sú trénované na volanie funkcií a konzistentne produkujú dobre formované štruktúry volaní nástrojov — čo presne premieta lokálny chat model na lokálneho *agenta*.

Priebeh je štandardná slučka volania nástroja, ktorú už poznáte, len beží na zariadení:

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

Vyhľadávanie v dokumentácii je miesto, kde si lokálni agenti získavajú opodstatnenie. Namiesto dúfania, že si SLM zapamätal dokumentáciu vášho frameworku, vložíte tieto dokumenty do **lokálnej vektorovej databázy** a necháte agenta, aby si na požiadanie vyhľadal relevantné úseky.

Používame **Chroma**, embedded vektorový obchod, ktorý beží v procese bez servera. Celý pipeline je úplne lokálny: lokálny embedding model → lokálne vektory → lokálne vyhľadávanie → lokálny SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Toto je rovnaký agentický RAG vzor z Lekcie 5 — jedinou zmenou je, že každý komponent beží na vašom stroji.

## Lokálne MCP servery

[MCP](../11-agentic-protocols/README.md) je transport, nie cloudová služba. MCP server môže bežať ako lokálny proces na `stdio`, vystavujúc nástroje vašemu agentovi cez štandardný protokol. To vám umožňuje znovu použiť rastúci ekosystém MCP serverov — prístup k súborom, operácie git, dotazy do databázy — úplne offline.

Bezpečnostná pozícia je iná ako v cloude, ale nie absentná: lokálny MCP server beží s oprávneniami vášho používateľa, takže obmedzte, čo môže zasiahnuť (adresár projektu, nie celý váš domovský adresár) a výsledky považujte za vstupy, ktoré treba overiť.

## Hybridné cloudovo-lokálne vzory

Lokálny-prvý neznamená len lokálny. Zrelé systémy smerujú podľa citlivosti a náročnosti:

| Situácia | Kde beží |
| --- | --- |
| Citlivý kód / dáta, alebo offline | **Lokálny SLM** |
| Jednoduchá, obmedzená úloha | **Lokálny SLM** (lacné, rýchle) |
| Náročné viacstupňové uvažovanie na necitlivých dátach | **Cloudový model** |
| Všetko počas výpadku | **Lokálny SLM** (plynulé degradovanie) |

Toto je zrkadlenie myšlienky **smerovania modelov** z Lekcie 16 — vyzerá to tak, že jedným z "modelov" je teraz váš vlastný stroj. Robustný dizajn sa pri nedostupnosti cloudu vráti k lokálnemu, takže agent klesá na kvalite namiesto úplného zlyhania.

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

## Praktická laboratórium: Lokálny inžiniersky asistent

Otvorte [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) a prejdite si ho. Postavíte **lokálneho inžinierskeho asistenta**, ktorý beží kompletne na vašom pracovnom stroji a dokáže:

1. **Volajte nástroje** — cez Qwen volanie funkcií cez Foundry Local.
2. **Vykonávať lokálne operácie so súbormi** — vypísať a čítať súbory v adresári projektu.
3. **Analyzovať kód** — hlásiť základné metriky zdrojového súboru.
4. **Vyhľadávať v dokumentácii** — lokálny RAG nad priečinkom s dokumentáciou pomocou Chromy.
5. **Použiť MCP** — pripojiť sa k lokálnemu MCP serveru (s plynulým preskočením, ak nie je nakonfigurovaný).

Počas celého použitia sa nepoužíva žiadna cloudová inferencia.

### Prehľad krokov

Asistent sa pripája k Foundry Local cez OpenAI-kompatibilný endpoint, takže kód agenta vyzerá takmer rovnako ako v cloudových lekciách — mení sa len klient:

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

Nástroje sú obyčajné Python funkcie obmedzené na adresár projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Pozrite si kontrolu sandboxu — aj lokálne je nástroj, ktorý číta ľubovoľné cesty, zodpovednosťou. Notebook udržiava každý nástroj obmedzený na koreň jedného projektu.

## Kontrola vedomostí

Otestujte svoje pochopenie pred prechodom na zadanie.

**1. Uveďte dva konkrétne dôvody, prečo spustiť agenta lokálne namiesto v cloude.**

<details>
<summary>Odpoveď</summary>

Ľubovoľné dva z: **súkromie** (kód a dáta nikdy neopustia stroj), **náklady** (žiadne vyúčtovanie za tokeny inferencie), a **offline schopnosť** (funguje bez siete — v lietadle, v zabezpečenom zariadení alebo počas výpadku). Regulačné a súladové obmedzenia, ktoré zakazujú odosielanie dát mimo zariadenia, sú bežným dôvodom preferencie súkromia.
</details>

**2. Aké je odporúčané rozdelenie práce medzi SLM a jeho nástrojmi v lokálnom agentovi a prečo?**

<details>
<summary>Odpoveď</summary>

Nechajte SLM **orkestrovať** (rozhodnúť, ktorý nástroj volať a s akými argumentmi) a nechajte **nástroje robiť ťažkú prácu** (čítať súbory, vyhľadávať dokumenty, počítať výsledky). SLM sú silné na ohraničené rozhodnutia ako výber nástrojov, ale slabšie na široké vedomosti a dlhé viacstupňové uvažovanie, preto využitie nástrojov je ich silnou stránkou.
</details>

**3. Čo umožňuje znovupoužitie cloudového agenta s Foundry Local?**

<details>
<summary>Odpoveď</summary>

Foundry Local vystavuje **OpenAI-kompatibilný HTTP endpoint**. OpenAI SDK a klient Agent Frameworku OpenAI s ním pracujú len zmenou `base_url` (a použitím lokálneho náhradného API kľúča). Všetko ostatné ohľadom kódu agenta zostáva rovnaké.
</details>

**4. Prečo priamo používame Qwen model s volaním funkcií, a nie hocijaký SLM?**

<details>
<summary>Odpoveď</summary>

Pretože agent musí produkovať spoľahlivé, dobre formované **volania nástrojov**. Mnoho SLM dokáže chatovať, ale vydávajú nesprávne alebo nekonzistentné štruktúry volaní nástrojov. Qwen modely sú trénované na volanie funkcií a generujú konzistentné volania nástrojov, čo premieňa lokálny chat model na funkčného lokálneho agenta.
</details>

**5. Ktoré komponenty v lokálnom RAG pipeline bežia na stroji?**

<details>
<summary>Odpoveď</summary>

Všetky: embedding model, vektorová databáza (Chroma, na disku), krok vyhľadávania a SLM. Dokumenty sú vložené lokálne, uložené lokálne, vyhľadávané lokálne a spracovávané lokálnym modelom — žiaden komponent sa nedotýka cloudu.
</details>

**6. Lokálny MCP server beží na vašom stroji. Znamená to automaticky, že je bezpečný? Aké opatrenie by ste mali stále prijať?**

<details>
<summary>Odpoveď</summary>

Nie. Lokálny MCP server beží s oprávneniami vášho používateľa, takže má prístup ku všetkému, ku čomu máte vy. Obmedzte ho na to, čo potrebuje (napríklad adresár konkrétneho projektu, nie celý domovský adresár) a jeho výstupy považujte za vstupy, ktoré treba pred použitím overiť.
</details>

**7. Opíšte rozumné pravidlo hybridného smerovania, ktoré obsahuje lokálny model.**

<details>
<summary>Odpoveď</summary>

Smerujte citlivé alebo offline požiadavky na lokálny SLM; jednoduché obmedzené úlohy smerujte pre rýchlosť a náklady na lokálny SLM; ťažké viacstupňové uvažovanie na necitlivých dátach smerujte na cloudový model; a pri nedostupnosti cloudu sa vráťte k lokálnemu SLM, aby agent degrádoval plynulo namiesto zlyhania. Toto je modelové smerovanie (Lekcia 16) s tým, že lokálny stroj je jedným z modelov.
</details>

**8. Aká je realistická minimálna hodnota RAM pre spustenie lokálneho agenta v tejto lekcii a čo vám viac RAM prináša?**

<details>
<summary>Odpoveď</summary>

Okolo **8 GB** je realistický minimum; 16 GB+ je pohodlných. Viac RAM vám umožňuje spustiť väčšie, schopnejšie modely a udržať viac kontextu v pamäti. GPU alebo NPU urýchľuje inferenciu, ale nie je nevyhnutná — Foundry Local vyberá CPU build, keď nemá k dispozícii akcelerátor.
</details>

## Zadanie

Rozšírte lokálneho inžinierskeho asistenta na **lokálneho recenzenta dokumentácie** pre malý projekt podľa vášho výberu (ak chcete, použite niektorý z lekčných priečinkov tohto repozitára).

Vaša odovzdaná práca by mala:

1. **Indexovať skutočný priečinok dokumentácie/kódu** do Chromy (aspoň päť súborov).
2. **Pridajte nástroj `find_todos`**, ktorý prehľadá projekt na komentáre `TODO`/`FIXME` a vráti ich spolu so súborom a číslom riadku — s rovnakou kontrolou sandboxu ako `read_file`.
3. **Položte agentovi tri otázky**, ktoré ho donútia kombinovať nástroje: jednu čistú RAG otázku, jednu, ktorá vyžaduje čítanie konkrétneho súboru, a jednu, ktorá vyžaduje nájsť TODO.
4. **Zmerajte to**: načasujte každú z troch odpovedí a zaznamenajte ich v markdown bunke. Komentujte, či je latencia prijateľná pre váš zamýšľaný pracovný tok.

Potom napíšte krátky odstavec o **tom, čo by ste presunuli do cloudu a čo by ste nechali lokálne** pre tohto recenzenta, a prečo. Hodnotené je, či sú lokálne komponenty správne prepojené a či je vaša hybridná logika správna — nie kvalita modelu.

## Zhrnutie

V tejto lekcii ste vytvorili agenta, ktorý beží úplne na vašom vlastnom zariadení:

- **SLM** vymieňajú šírku záberu za súkromie, náklady a offline prevádzku — a vynikajú, keď **orkestrujú nástroje** namiesto toho, aby niesli všetky znalosti samé.
- **Foundry Local** poskytuje modely priamo na zariadení za **OpenAI-kompatibilným endpointom**, takže váš cloud agent kód sa prenesie jednoradkovou zmenou.
- **Qwen modely s volaním funkcií** umožňujú spoľahlivé lokálne volanie nástrojov — a teda lokálnych *agentov*.
- **Lokálny RAG** (Chroma) a **lokálny MCP** dávajú agentovi schopnosť bez opustenia zariadenia.
- **Hybridné vzory** umožňujú smerovanie podľa citlivosti a obtiažnosti, s lokálnym ako elegantným záložným riešením.

Tým sa uzatvára nasadzovací cyklus: Lekcia 16 škálovala agentov do Microsoft Foundry a táto lekcia ich škáluje zmenšením na jedno pracovisko. Nasledujúca lekcia sa venuje zabezpečeniu nasadených agentov.

## Dodatočné zdroje

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Dokumentácia Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentácia Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentácia volania funkcií Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorová databáza Chroma</a>

## Predchádzajúca lekcia

[Nasadzovanie škálovateľných agentov](../16-deploying-scalable-agents/README.md)

## Nasledujúca lekcia

[Zabezpečenie AI agentov](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->