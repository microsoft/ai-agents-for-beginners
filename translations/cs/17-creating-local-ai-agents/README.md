# Vytváření místních agentů AI pomocí Microsoft Foundry Local a Qwen

![Vytváření místních agentů AI](../../../translated_images/cs/lesson-17-thumbnail.f86434c595a408fc.webp)

Předchozí lekce škálovala agenty *nahoru* do cloudu. Tato je přenáší *dolů* na jediný počítač. Na konci budete mít funkčního asistenta pro vývoj, který uvažuje, volá nástroje, čte vaše soubory a prohledává dokumentaci — **bez jediného inferenčního volání do cloudu.**

Proč byste to chtěli? V reálné vývojářské práci se neustále objevují tři důvody:

- **Soukromí.** Kód a dokumenty nikdy neopustí počítač. Žádný prompt, úryvek kódu ani zákaznická data nepřekročí hranici sítě.
- **Náklady.** Místní inference se neúčtuje za token. Celý den můžete iterovat za cenu elektřiny.
- **Práce offline.** V letadle, v zabezpečeném zařízení nebo během výpadku agent stále funguje.

Háček je v tom, že vyměníte špičkový cloudový model za **malý jazykový model (SLM)** běžící na vašem CPU, GPU nebo NPU. Tato lekce se zabývá vytvářením agentů, kteří jsou *dobří* i v rámci tohoto omezení, místo aby předstírali, že žádné neexistuje.

## Úvod

V této lekci se proberou tato témata:

- **Malé jazykové modely (SLM)** — co jsou zač, v čem vynikají a kde naopak zaostávají.
- **Microsoft Foundry Local** — běhové prostředí, které stahuje a obsluhuje modely přímo v zařízení prostřednictvím **API kompatibilního s OpenAI**.
- **Modely Qwen pro volání funkcí** — SLM, které spolehlivě vytvářejí volání nástrojů, což umožňuje, aby místní *agenti* (nebyli jen místním chatem) .
- **Místní nástroje, místní RAG a místní MCP** — agent tak získá schopnosti i bez cloudu.
- **Hybridní vzory** — kdy ponechat vše místní a kdy využít cloud.

## Cíle výuky

Po absolvování této lekce budete vědět, jak:

- Vysvětlit kompromisy spojené se SLM a vybrat vhodné případy použití místních agentů.
- Spustit model Qwen místně pomocí Foundry Local a připojit se k němu prostřednictvím koncového bodu kompatibilního s OpenAI.
- Vytvořit agenta, který volá nástroje a běží celý na vaší pracovní stanici.
- Přidat místní RAG nad vlastními dokumenty pomocí místní vektorové databáze (Chroma).
- Připojit agenta k místnímu serveru MCP a uvažovat o hybridních návrzích místní/a cloudové části.

## Předpoklady

Tato lekce předpokládá, že jste absolvovali předchozí lekce a dobře se orientujete v následujících tématech:

- [Používání nástrojů](../04-tool-use/README.md) (Lekce 4) a [Agentic RAG](../05-agentic-rag/README.md) (Lekce 5).
- [Agentní protokoly / MCP](../11-agentic-protocols/README.md) (Lekce 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekce 14).

Budete také potřebovat:

- Vývojářskou pracovní stanici. **Realistickým minimem je 8 GB RAM**; Pohodlnější je 16 GB a více. GPU nebo NPU pomůže, ale není nezbytné.
- **Microsoft Foundry Local** nainstalovaný (viz část o nastavení níže).
- Python 3.12+ a balíčky z úložiště [`requirements.txt`](../../../requirements.txt), a také `foundry-local-sdk` (2.x), `openai`, a `chromadb` pro tuto lekci.

## Malé jazykové modely: správný nástroj pro místní práci

Špičkový cloudový model má stovky miliard parametrů a za sebou datové centrum. SLM má několik miliard parametrů a musí se vejít do paměti RAM vašeho notebooku. Tento rozdíl jasně vymezuje očekávání.

**SLM se hodí na:**

- Strukturované, jasně ohraničené úlohy — klasifikaci, extrakci a shrnutí známého dokumentu.
- **Volání nástrojů** — rozhodování o tom, kterou funkci zavolat a s jakými argumenty.
- Rychlé, levné a soukromé iterování nad vlastními daty.

**SLM jsou slabší v:**

- Otevřeném, vícekrokovém uvažování nad rozsáhlým kontextem.
- Širokých znalostech o světě (viděly toho méně a více zapomínají).

Vítěznou strategií pro místní agenty je proto: **nechat SLM řídit práci a svěřit náročnou práci nástrojům.** Model nemusí *znát* vaši kódovou základnu — potřebuje vědět, kdy zavolat `read_file` a `search_docs`. To přesně odpovídá silným stránkám SLM.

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

**Microsoft Foundry Local** je odlehčené běhové prostředí, které stahuje, spravuje a obsluhuje modely výhradně ve vašem počítači. Pro nás je jeho nejdůležitější vlastností to, že poskytuje **koncový bod HTTP kompatibilní s OpenAI** — což znamená, že OpenAI SDK a OpenAI klient Microsoft Agent Framework fungují stejně, stačí změnit `base_url`. Vše, co jste se naučili o vytváření agentů, lze přímo použít; mění se pouze koncový bod z cloudového na `localhost`.

Foundry Local také automaticky vybere nejlepší sestavení modelu pro váš hardware — sestavení pro CPU, CUDA/pro GPU nebo pro NPU — takže nemusíte každou konfiguraci ručně optimalizovat pro konkrétní počítač.

### Nastavení

Nainstalujte Foundry Local (viz [dokumentaci](https://learn.microsoft.com/azure/foundry-local/get-started) pro váš operační systém)a potom ověřte, že vše funguje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Jakmile služba běží, máte místní koncový bod kompatibilní s OpenAI (obvykle `http://localhost:PORT/v1`). Notebook používá `foundry-local-sdk` ke stažení a načtení modelu a ke spuštění samotného koncového bodu. Potom načte adresu URL ze sady SDK, takže port nemusíte zadávat natvrdo.

## Volání funkcí v Qwen: proč na něm záleží

Agent je agentem, jen pokud dokáže volat nástroje. Mnoho SLM umí chatovat, ale vytváří nespolehlivá a chybně formátovaná volání nástrojů. **Modely Qwen** jsou trénovány pro volání funkcí a konzistentně vytvářejí správně formátované struktury volání nástrojů — právě to mění místní chatovací model v místního *agenta*.

Postup je stejná standardní smyčka volání nástrojů, kterou už znáte, jen běží přímo v zařízení:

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

## Místní RAG

Právě při vyhledávání v dokumentaci se místní agenti osvědčují. Místo spoléhání na to, že si SLM zapamatoval dokumentaci vašeho frameworku, vložíte dokumentaci do **místní vektorové databáze** a necháte agenta podle potřeby vyhledávat relevantní části.

Používáme **Chroma**, vložené vektorové úložiště, které běží přímo v procesu a nevyžaduje správu serveru. Celý proces probíhá místně: místní model pro vkládání → místní vektory → místní vyhledávání → místní SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Jde o stejný vzor Agentic RAG jako v lekci 5 — změnilo se pouze to, že všechny komponenty běží ve vašem počítači.

## Místní servery MCP

[MCP](../11-agentic-protocols/README.md) je přenosový protokol, nikoli cloudová služba. Server MCP může běžet jako místní proces na `stdio`, kde zpřístupňuje nástroje agentovi prostřednictvím standardního protokolu. Díky tomu můžete celý offline znovu využívat stále se rozrůstající ekosystém serverů MCP — přístup k souborovému systému, operace s gitem, dotazy do databází.

Bezpečnostní situace je jiná než v cloudu, ale bezpečnostní rizika nezmizela: místní server MCP stále běží s oprávněními vašeho uživatele, proto omezte, k čemu má přístup (například na adresář projektu, nikoli na celou domovskou složku) a s jeho výstupy zacházejte jako se vstupy, které je třeba ověřit.

## Hybridní vzory využívající cloud i místní prostředí

Přístup „nejdřív místně“ neznamená „pouze místně“. Vyspělé systémy směrují požadavky podle citlivosti a náročnosti:

| Situace | Kde se zpracovává |
| --- | --- |
| Citlivý kód / data nebo práce offline | **Místní SLM** |
| Jednoduchá, jasně ohraničená úloha | **Místní SLM** (levné, rychlé) |
| Náročné vícekrokové uvažování nad necitlivými daty | **Cloudový model** |
| Všechno během výpadku | **Místní SLM** (plynulé omezení funkcí) |

To odpovídá myšlence **směrování modelů** z lekce 16 — s tím rozdílem, že jedním z „modelů“ je nyní váš vlastní počítač. Robustní návrh při nedostupnosti cloudu přejde na místní řešení, takže se kvalita agenta sníží, místo aby úplně přestal fungovat.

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

## Praktické cvičení: místní vývojářský asistent

Otevřete [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) a projděte si ho. Vytvoříte **místního vývojářského asistenta** který běží celý na vaší pracovní stanici a umí:

1. **Volat nástroje** — prostřednictvím volání funkcí v Qwen přes Foundry Local.
2. **Provádět místní operace se soubory** — vypisovat a číst soubory v adresáři projektu.
3. **Analyzovat kód** — vykazovat základní metriky zdrojového souboru.
4. **Prohledávat dokumentaci** — místní RAG nad složkou s dokumentací pomocí Chroma.
5. **Používat MCP** — připojit se k místnímu serveru MCP (s možností přeskočení, pokud není žádný nakonfigurován).

V žádném okamžiku se nepoužívá cloudová inference.

### Postup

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

Nástroje jsou běžné funkce Pythonu omezené na adresář projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Všimněte si kontroly sandboxu — i místně představuje nástroj, který čte libovolné cesty, bezpečnostní riziko. Notebook omezuje každý nástroj na jediný kořenový adresář projektu.

## Ověření znalostí

Než přejdete k zadání, ověřte si, čemu jste porozuměli.

**1. Uveďte dva konkrétní důvody, proč spouštět agenta místně místo v cloudu.**

<details>
<summary>Odpověď</summary>

Libovolné dva z následujících: **soukromí** (kód a data nikdy neopustí počítač), **náklady** (žádné poplatky za inferenci podle počtu tokenů), a **možnost pracovat offline** (funguje bez sítě — v letadle, v zabezpečeném zařízení nebo během výpadku). Požadavky na regulační/soulad, které zakazují odesílání dat mimo zařízení, jsou častým důvodem souvisejícím se soukromím.
</details>

**2. Jaké je doporučené rozdělení práce mezi SLM a jeho nástroje v místním agentovi a proč?**

<details>
<summary>Odpověď</summary>

Nechat SLM **řídit práci** (rozhodovat, který nástroj zavolat a s jakými argumenty) a nechat **nástroje odvést náročnou práci** (číst soubory, vyhledávat dokumenty a počítat výsledky). SLM dobře zvládají ohraničená rozhodnutí, jako je výběr nástroje, ale hůře si poradí se širokými znalostmi a dlouhým vícekrokovým uvažováním. Využití nástrojů proto odpovídá jejich silným stránkám.
</details>

**3. Co umožňuje znovu použít kód cloudového agenta s Foundry Local?**

<details>
<summary>Odpověď</summary>

Foundry Local poskytuje **koncový bod HTTP kompatibilní s OpenAI**. . OpenAI SDK a OpenAI klient Agent Frameworku s ním fungují, když změníte pouze `base_url` (a použijete místní zástupný klíč API). Vše ostatní v kódu agenta zůstává stejné.
</details>

**4. Proč používáme konkrétně model Qwen pro volání funkcí místo libovolného SLM?**

<details>
<summary>Odpověď</summary>

Protože agent musí spolehlivě vytvářet správně formátovaná **volání nástrojů**. . Mnoho SLM umí chatovat, ale vytváří chybně formátované nebo nekonzistentní struktury volání nástrojů. Modely Qwen jsou trénovány pro volání funkcí a vytvářejí konzistentní volání nástrojů, což mění místní chatovací model ve funkčního místního agenta.
</details>

**5. Které komponenty místního procesu RAG běží v počítači?**

<details>
<summary>Odpověď</summary>

Všechny: model pro vkládání, vektorová databáze (Chroma na disku), krok vyhledávání i SLM. Dokumenty se vkládají, ukládají a vyhledávají místně a uvažuje nad nimi místní model — žádná komponenta se nedotkne cloudu.
</details>

**6. Místní server MCP běží ve vašem počítači. Znamená to, že je automaticky bezpečný? Jaké opatření byste přesto měli přijmout?**

<details>
<summary>Odpověď</summary>

Ne. Místní server MCP běží s oprávněními vašeho uživatele, takže může přistupovat ke všemu, k čemu můžete přistupovat vy. Omezte jeho přístup na to, co potřebuje (například na jediný adresář projektu místo celé domovské složky) a před použitím zacházejte s jeho výstupy jako se vstupy, které je třeba ověřit.
</details>

**7. Popište rozumné pravidlo hybridního směrování, které zahrnuje místní model.**

<details>
<summary>Odpověď</summary>

Citlivé požadavky nebo požadavky zpracovávané offline směrujte do místního SLM; jednoduché ohraničené úlohy do místního SLM kvůli rychlosti a nízkým nákladům; náročné vícekrokové uvažování nad necitlivými daty do cloudového modelu; a při nedostupnosti cloudu přejděte na místní SLM, aby se kvalita agenta plynule snížila, místo aby přestal fungovat. Jde o směrování modelů podle (lekce 16) s tím, že jedním z modelů je místní počítač.
</details>

**8. Jaká je realistická minimální velikost RAM pro spuštění místního agenta v této lekci a co vám přinese více RAM?**

<details>
<summary>Odpověď</summary>

Přibližně **8 GB** je realistické minimum; pohodlnější je 16 GB a více. Větší RAM umožňuje spouštět větší a schopnější modely a uchovávat v paměti více kontextu. GPU nebo NPU zrychluje inferenci, ale není nezbytné — pokud není k dispozici žádný akcelerátor, Foundry Local vybere sestavení pro CPU.
</details>

## Zadání

Rozšiřte místního vývojářského asistenta na **místního recenzenta dokumentace** pro malý projekt podle vlastního výběru (můžete použít některou složku s lekcí z tohoto úložiště).

Vaše řešení by mělo:

1. **Zaindexovat skutečnou složku s/dokumentací a kódem** do Chroma (alespoň pět souborů).
2. **Přidejte `find_todos` nástroj** který v projektu vyhledává `TODO`/`FIXME` komentáře a vrací je spolu s názvem souboru a číslem řádku — při zachování stejné kontroly sandboxu jako `read_file`.
3. **Položte agentovi tři otázky** které ho donutí kombinovat nástroje: jednu čistě RAG otázku, jednu vyžadující přečtení konkrétního souboru a jednu vyžadující vyhledání TODO.
4. **Změřte to**: změřte dobu každé ze tří odpovědí a zaznamenejte ji do buňky Markdown. Uveďte, zda je latence přijatelná pro váš zamýšlený pracovní postup.

Poté napište krátký odstavec o tom, **co byste přesunuli do cloudu a co byste ponechali lokálně** u tohoto recenzenta a proč. Hodnotí se, zda jsou místní komponenty správně propojené a zda je vaše hybridní uvažování správné — nikoli kvalita modelu.

## Shrnutí

V této lekci jste vytvořili agenta, který běží výhradně na vašem vlastním počítači:

- **Malé jazykové modely** obětují šíři záběru ve prospěch soukromí, nižších nákladů a provozu offline — a vynikají, když **orchestrují nástroje** místo toho, aby samy obsahovaly všechny znalosti.
- **Foundry Local** zpřístupňuje modely přímo v zařízení prostřednictvím **koncového bodu kompatibilního s OpenAI**, takže váš kód cloudového agenta lze přenést jedinou změnou řádku.
- **Modely Qwen podporující volání funkcí** umožňují spolehlivé místní volání nástrojů — a tedy i místní *agenty* — uskutečnit.
- **Místní RAG** (Chroma) a **místní MCP** poskytují agentovi schopnosti, aniž by opustily počítač.
- **Hybridní přístupy** umožňují směrovat požadavky podle citlivosti a obtížnosti, přičemž místní řešení slouží jako spolehlivá záloha.

Tímto se uzavírá cesta nasazení: v lekci 16 jste agenty rozšířili do Microsoft Foundry a v této lekci jste je zmenšili na jedinou pracovní stanici. Následující lekce se zaměří na zabezpečení nasazených agentů.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentace k Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentace k Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentace k volání funkcí v Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektorová databáze Chroma</a>

## Předchozí lekce

[Nasazení škálovatelných agentů](../16-deploying-scalable-agents/README.md)

## Následující lekce

[Zabezpečení agentů AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->