# Vytváření lokálních AI agentů pomocí Microsoft Foundry Local a Qwen

![Vytváření lokálních AI agentů](../../../translated_images/cs/lesson-17-thumbnail.f86434c595a408fc.webp)

V předchozí lekci jsme agenty škálovali *nahoru* do cloudu. Tato lekce je přesouvá *dolů* na jediný počítač. Na jejím konci budete mít funkčního technického asistenta, který uvažuje, volá nástroje, čte vaše soubory a vyhledává v dokumentaci — **bez jediného inferenčního volání do cloudu.**

Proč byste to chtěli? V reálné technické praxi se neustále objevují tři důvody:

- **Ochrana soukromí.** Kód ani dokumenty nikdy neopustí počítač. Žádný prompt, žádný úryvek ani zákaznická data nepřekročí hranice sítě.
- **Náklady.** Lokální inference nemá žádné poplatky za tokeny. Můžete celý den iterovat za cenu elektřiny.
- **Práce offline.** V letadle, v zabezpečeném zařízení nebo během výpadku agent stále funguje.

Háček je v tom, že model z cloudové špičky nahrazujete **malým jazykovým modelem (SLM)**, který běží na vašem CPU, GPU nebo NPU. Tato lekce se věnuje vytváření agentů, kteří jsou v rámci tohoto omezení *dobří*, místo abychom předstírali, že toto omezení neexistuje.

## Úvod

Tato lekce se bude věnovat:

- **Malé jazykové modely (SLM)** — co jsou, v čem vynikají a v čem ne.
- **Microsoft Foundry Local** — prostředí, které stahuje a poskytuje modely přímo v zařízení prostřednictvím **API kompatibilního s OpenAI**.
- **Modely Qwen pro volání funkcí** — SLM, které spolehlivě vytvářejí volání nástrojů, díky čemuž jsou možní lokální *agenti* (nejen lokální chat).
- **Lokální nástroje, lokální RAG a lokální MCP** — vybavení agenta schopnostmi bez cloudu.
- **Hybridní vzory** — kdy ponechat vše lokálně a kdy využít cloud.

## Cíle učení

Po dokončení této lekce budete vědět, jak:

- Vysvětlit kompromisy spojené s SLM a vybrat vhodné případy použití lokálních agentů.
- Poskytovat model Qwen lokálně pomocí Foundry Local a připojit se k němu prostřednictvím koncového bodu kompatibilního s OpenAI.
- Vytvořit agenta využívajícího volání nástrojů, který běží výhradně na vaší pracovní stanici.
- Přidat lokální RAG nad vlastními dokumenty pomocí lokální vektorové databáze (Chroma).
- Připojit agenta k lokálnímu serveru MCP a uvažovat o hybridních návrzích využívajících lokální prostředí i cloud.

## Předpoklady

Tato lekce předpokládá, že jste dokončili předchozí lekce a umíte pracovat s:

- [Použití nástrojů](../04-tool-use/README.md) (lekce 4) a [Agentic RAG](../05-agentic-rag/README.md) (lekce 5).
- [Agentické protokoly / MCP](../11-agentic-protocols/README.md) (lekce 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekce 14).

Budete také potřebovat:

- Vývojářskou pracovní stanici. **Realistické minimum je 8 GB RAM**; 16 GB a více poskytuje pohodlnou rezervu. GPU nebo NPU pomůže, ale není nutné.
- Nainstalovaný **Microsoft Foundry Local** (viz níže uvedená část věnovaná nastavení).
- Python 3.12+ a balíčky z úložiště [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` a `chromadb` pro tuto lekci.

## Malé jazykové modely: správný nástroj pro lokální práci

Špičkový cloudový model má stovky miliard parametrů a za sebou datové centrum. SLM má několik miliard parametrů a musí se vejít do paměti RAM vašeho notebooku. Tento rozdíl jasně vymezuje, co lze očekávat.

**SLM jsou dobré v:**

- Strukturovaných, ohraničených úlohách — klasifikaci, extrakci, shrnování známého dokumentu.
- **Volání nástrojů** — rozhodování, kterou funkci zavolat a s jakými argumenty.
- Rychlém, levném a soukromém experimentování s vlastními daty.

**SLM jsou slabší v:**

- Otevřeném uvažování s více kroky napříč rozsáhlým kontextem.
- Širokých znalostech o světě (viděly toho méně a více zapomínají).

Vítězná strategie pro lokální agenty je tedy následující: **nechte SLM řídit činnost a těžkou práci přenechte nástrojům.** Model nemusí vaši kódovou základnu *znát* — potřebuje vědět, kdy zavolat `read_file` a `search_docs`. To přímo odpovídá silným stránkám SLM.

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

**Microsoft Foundry Local** je nenáročné běhové prostředí, které stahuje, spravuje a poskytuje modely výhradně na vašem počítači. Jeho nejdůležitější funkcí je pro nás to, že zpřístupňuje **koncový bod HTTP kompatibilní s OpenAI** — což znamená, že sada OpenAI SDK a OpenAI klient Microsoft Agent Framework s ním fungují po jediné změně hodnoty `base_url`. Vše, co jste se naučili o vytváření agentů, lze přímo využít; přesouvá se pouze koncový bod z cloudu na `localhost`.

Foundry Local také automaticky vybere nejlepší sestavení modelu pro váš hardware — sestavení pro CPU, CUDA/GPU nebo NPU — takže nemusíte každé zařízení ručně optimalizovat.

### Nastavení

Nainstalujte Foundry Local (pro svůj operační systém použijte [dokumentaci](https://learn.microsoft.com/azure/foundry-local/get-started)) a pak ověřte, že funguje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Jakmile služba běží, máte lokální koncový bod kompatibilní s OpenAI (obvykle `http://localhost:PORT/v1`). Notebook používá `foundry-local-sdk` ke stažení a načtení modelu i ke spuštění samotného koncového bodu a následně načte adresu URL z SDK, takže nemusíte port zadávat napevno.

## Volání funkcí v Qwen: proč na tom záleží

Agent je agentem jen tehdy, pokud dokáže volat nástroje. Mnoho SLM umí chatovat, ale vytváří nespolehlivá a chybně formátovaná volání nástrojů. Modely **Qwen** jsou trénovány pro volání funkcí a soustavně vytvářejí správně formátované struktury volání nástrojů — právě díky tomu se z lokálního chatovacího modelu stává lokální *agent*.

Průběh je stejný jako u standardní smyčky volání nástrojů, kterou už znáte, jen vše běží v zařízení:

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

## Lokální RAG

Vyhledávání v dokumentaci je oblast, ve které se lokální agenti skutečně osvědčí. Místo abyste doufali, že si SLM zapamatoval dokumentaci vašeho frameworku, vložíte ji do **lokální vektorové databáze** a necháte agenta podle potřeby načítat relevantní úryvky.

Používáme **Chroma**, vestavěné vektorové úložiště, které běží v rámci procesu a nevyžaduje správu serveru. Celý řetězec je lokální: lokální model pro tvorbu vektorových reprezentací → lokální vektory → lokální načítání → lokální SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Jde o stejný vzor Agentic RAG jako v lekci 5 — jediný rozdíl je v tom, že každá součást běží na vašem počítači.

## Lokální servery MCP

[MCP](../11-agentic-protocols/README.md) je přenosový protokol, nikoli cloudová služba. Server MCP může běžet jako lokální proces na `stdio` a zpřístupňovat nástroje vašemu agentovi prostřednictvím standardního protokolu. Můžete tak znovu použít stále se rozrůstající ekosystém serverů MCP — přístup k souborovému systému, operace s Gitem, databázové dotazy — zcela offline.

Bezpečnostní situace se liší od cloudu, ale bezpečnost stále hraje roli: lokální server MCP stále běží s oprávněními vašeho uživatele, proto omezte rozsah toho, k čemu může přistupovat (na adresář projektu, nikoli na celou domovskou složku) a jeho výstupy považujte za vstupy, které je třeba ověřit.

## Hybridní vzory využívající cloud i lokální prostředí

Upřednostňovat lokální prostředí neznamená používat výhradně lokální prostředí. Vyspělé systémy směrují požadavky podle citlivosti a náročnosti:

| Situace | Kde se spouští |
| --- | --- |
| Citlivý kód / data nebo práce offline | **Lokální SLM** |
| Jednoduchá, ohraničená úloha | **Lokální SLM** (levný, rychlý) |
| Náročné uvažování s více kroky nad necitlivými daty | **Cloudový model** |
| Cokoli během výpadku | **Lokální SLM** (plynulé snížení úrovně služby) |

Jde o obdobu konceptu **směrování modelů** z lekce 16 — s tím rozdílem, že jedním z „modelů“ je nyní váš vlastní počítač. Robustní návrh se při nedostupnosti cloudu přepne na lokální prostředí, takže se kvalita agenta sníží, místo aby agent přestal fungovat.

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

## Praktické cvičení: Lokální technický asistent

Otevřete [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) a postupujte podle něj. Vytvoříte **lokálního technického asistenta**, který běží výhradně na vaší pracovní stanici a dokáže:

1. **Volat nástroje** — prostřednictvím volání funkcí v Qwen přes Foundry Local.
2. **Provádět lokální operace se soubory** — vypisovat a číst soubory v adresáři projektu.
3. **Analyzovat kód** — sestavovat základní metriky zdrojového souboru.
4. **Vyhledávat v dokumentaci** — lokální RAG nad složkou s dokumentací pomocí Chroma.
5. **Používat MCP** — připojit se k lokálnímu serveru MCP (s možností bezpečného přeskočení, pokud žádný není nakonfigurován).

V žádném okamžiku se nepoužívá cloudová inference.

### Návod

Asistent se připojuje k Foundry Local prostřednictvím koncového bodu kompatibilního s OpenAI, takže kód agenta vypadá téměř stejně jako v cloudových lekcích — mění se pouze klient:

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

Nástroje jsou běžné funkce Pythonu s přístupem omezeným na adresář projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Všimněte si kontroly izolovaného prostředí — i lokálně představuje nástroj, který čte libovolné cesty, bezpečnostní riziko. Notebook omezuje každý nástroj na jediný kořenový adresář projektu.

## Ověření znalostí

Než přejdete k zadání, ověřte si své znalosti.

**1. Uveďte dva konkrétní důvody, proč spouštět agenta lokálně místo v cloudu.**

<details>
<summary>Odpověď</summary>

Libovolné dva z následujících důvodů: **ochrana soukromí** (kód ani data nikdy neopustí počítač), **náklady** (žádné poplatky za inferenci podle počtu tokenů) a **možnost práce offline** (funguje bez sítě — v letadle, v zabezpečeném zařízení nebo během výpadku). Častým důvodem souvisejícím s ochranou soukromí jsou regulační požadavky nebo požadavky na dodržování předpisů, které zakazují odesílání dat mimo zařízení.
</details>

**2. Jaké je doporučené rozdělení práce mezi SLM a jeho nástroje v lokálním agentovi a proč?**

<details>
<summary>Odpověď</summary>

Nechte SLM **řídit činnost** (rozhodovat, který nástroj zavolat a s jakými argumenty) a **těžkou práci přenechte nástrojům** (čtení souborů, načítání dokumentace, výpočty výsledků). SLM jsou dobré v ohraničených rozhodnutích, jako je výběr nástroje, ale slabší v rozsáhlých znalostech a dlouhém uvažování s více kroky, takže využívání nástrojů odpovídá jejich silným stránkám.
</details>

**3. Co umožňuje znovu použít kód cloudového agenta s Foundry Local?**

<details>
<summary>Odpověď</summary>

Foundry Local zpřístupňuje **koncový bod HTTP kompatibilní s OpenAI**. Sada OpenAI SDK a OpenAI klient Agent Framework s ním fungují po změně hodnoty `base_url` (a použití lokálního zástupného klíče API). Vše ostatní v kódu agenta zůstává stejné.
</details>

**4. Proč používáme konkrétně model Qwen pro volání funkcí, a ne libovolný SLM?**

<details>
<summary>Odpověď</summary>

Protože agent musí vytvářet spolehlivá a správně formátovaná **volání nástrojů**. Mnoho SLM umí chatovat, ale vytváří chybně formátované nebo nekonzistentní struktury volání nástrojů. Modely Qwen jsou trénovány pro volání funkcí a vytvářejí konzistentní volání nástrojů, díky čemuž se z lokálního chatovacího modelu stává funkční lokální agent.
</details>

**5. Které součásti lokálního řetězce RAG běží na počítači?**

<details>
<summary>Odpověď</summary>

Všechny: model pro tvorbu vektorových reprezentací, vektorová databáze (Chroma na disku), krok načítání i SLM. Dokumenty se lokálně převádějí na vektorové reprezentace, lokálně ukládají, lokálně načítají a pracuje s nimi lokální model — žádná součást se nedotýká cloudu.
</details>

**6. Lokální server MCP běží na vašem počítači. Znamená to, že je automaticky bezpečný? Jaké opatření byste přesto měli přijmout?**

<details>
<summary>Odpověď</summary>

Ne. Lokální server MCP běží s oprávněními vašeho uživatele, takže může přistupovat ke všemu, k čemu můžete přistupovat vy. Omezte jeho rozsah na to, co potřebuje (například na jediný adresář projektu místo celé domovské složky) a jeho výstupy považujte za vstupy, které je třeba před použitím ověřit.
</details>

**7. Popište rozumné pravidlo hybridního směrování, které zahrnuje lokální model.**

<details>
<summary>Odpověď</summary>

Citlivé požadavky nebo požadavky offline směrujte na lokální SLM; jednoduché ohraničené úlohy směrujte na lokální SLM kvůli rychlosti a nákladům; náročné uvažování s více kroky nad necitlivými daty směrujte na cloudový model; a pokud cloud není dostupný, přepněte na lokální SLM, aby se kvalita agenta plynule snížila místo toho, aby agent přestal fungovat. Jde o směrování modelů (lekce 16), kde je jedním z modelů lokální počítač.
</details>

**8. Jaká je realistická minimální kapacita RAM pro spuštění lokálního agenta v této lekci a co vám přinese více RAM?**

<details>
<summary>Odpověď</summary>

Realistickým minimem je přibližně **8 GB**; 16 GB a více poskytuje pohodlnou rezervu. Více RAM umožňuje spouštět větší a schopnější modely a uchovávat v paměti více kontextu. GPU nebo NPU urychluje inferenci, ale není nutné — pokud není k dispozici žádný akcelerátor, Foundry Local vybere sestavení pro CPU.
</details>

## Zadání

Rozšiřte lokálního technického asistenta na **lokálního kontrolora dokumentace** pro malý projekt podle vlastního výběru (můžete použít některou ze složek s lekcemi v tomto úložišti).

Vaše odevzdaná práce by měla:

1. **Indexovat skutečnou složku s dokumentací/kódem** do Chroma (alespoň pět souborů).
2. **Přidejte nástroj `find_todos`**, který prohledá projekt a vyhledá komentáře `TODO`/`FIXME` a vrátí je spolu s názvem souboru a číslem řádku — se stejnou kontrolou sandboxu jako `read_file`.
3. **Položte agentovi tři otázky**, které ho přimějí kombinovat nástroje: jednu čistě RAG otázku, jednu, která vyžaduje přečtení konkrétního souboru, a jednu, která vyžaduje vyhledání TODO.
4. **Proveďte měření**: změřte čas každé ze tří odpovědí a zaznamenejte ho do buňky Markdownu. Uveďte, zda je latence přijatelná pro váš zamýšlený pracovní postup.

Poté napište krátký odstavec o tom, **co byste u tohoto kontrolora přesunuli do cloudu a co byste ponechali lokálně** a proč. Hodnotí se, zda jsou lokální komponenty správně propojené a zda je vaše hybridní uvažování opodstatněné — nikoli kvalita modelu.

## Shrnutí

V této lekci jste vytvořili agenta, který běží výhradně na vašem vlastním počítači:

- **SLM** vyměňují šíři záběru za soukromí, nízké náklady a provoz offline — a vynikají, když **orchestrují nástroje**, místo aby v sobě nesly veškeré znalosti.
- **Foundry Local** poskytuje modely přímo v zařízení prostřednictvím **koncového bodu kompatibilního s OpenAI**, takže váš kód cloudového agenta lze přenést jedinou změnou řádku.
- **Modely Qwen s voláním funkcí** umožňují spolehlivé lokální volání nástrojů — a tím i lokální *agenty*.
- **Lokální RAG** (Chroma) a **lokální MCP** poskytují agentovi potřebné funkce, aniž by opustil počítač.
- **Hybridní vzory** umožňují směrovat požadavky podle citlivosti a obtížnosti a zároveň používat lokální řešení jako elegantní záložní variantu.

Tím se završuje cesta nasazení: v lekci 16 jste agenty škálovali do Microsoft Foundry a v této lekci jste je zmenšili na jedinou pracovní stanici. Příští lekce se zaměří na zabezpečení nasazených agentů.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentace k Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentace k Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentace k volání funkcí v Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorová databáze Chroma</a>

## Předchozí lekce

[Nasazení škálovatelných agentů](../16-deploying-scalable-agents/README.md)

## Další lekce

[Zabezpečení AI agentů](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->