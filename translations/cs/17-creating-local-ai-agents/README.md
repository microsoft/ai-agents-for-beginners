# Vytváření lokálních AI agentů pomocí Microsoft Foundry Local a Qwen

![Vytváření lokálních AI agentů](../../../translated_images/cs/lesson-17-thumbnail.f86434c595a408fc.webp)

Předchozí lekce škálovala agenty *nahoru* do cloudu. Tato je přinese *dolů* na jeden stroj. Na konci budete mít funkčního inženýrského asistenta, který uvažuje, volá nástroje, čte vaše soubory a vyhledává v dokumentaci — **bez jediného cloudového inferenčního volání.**

Proč byste to chtěli? Tři důvody, které se v reálné inženýrské práci neustále objevují:

- **Soukromí.** Kód a dokumenty nikdy neopustí stroj. Žádný prompt, žádný úryvek, žádná zákaznická data nepřekročí síťovou hranici.
- **Cena.** Lokální inferenční zpracování nemá poplatek za token. Můžete iterovat celý den za cenu elektřiny.
- **Offline.** Na letadle, v zabezpečeném zařízení nebo během výpadku agent stále funguje.

Nevýhoda je v tom, že směňujete pokročilý cloudový model za **Malý jazykový model (SLM)** běžící na vašem CPU, GPU nebo NPU. Tato lekce je o vytváření agentů, kteří jsou *dobří* v rámci tohoto omezení, spíše než o předstírání, že omezení neexistuje.

## Úvod

Tato lekce pokryje:

- **Malé jazykové modely (SLM)** — co jsou, kde vynikají a kde ne.
- **Microsoft Foundry Local** — runtime, který stahuje a poskytuje modely přímo na zařízení přes **API kompatibilní s OpenAI**.
- **Qwen modely s voláním funkcí** — SLM, které spolehlivě generují volání nástrojů, což umožňuje lokální *agenty* (nejen lokální chat).
- **Lokální nástroje, lokální RAG a lokální MCP** — poskytující agentovi schopnosti bez cloudu.
- **Hybridní vzory** — kdy udržet věci lokální a kdy sáhnout do cloudu.

## Cíle učení

Po dokončení této lekce budete vědět, jak:

- Vysvětlit kompromisy SLM a vybrat vhodné případy použití lokálních agentů.
- Poskytnout Qwen model lokálně pomocí Foundry Local a připojit se k němu přes OpenAI-kompatibilní endpoint.
- Postavit agenta volajícího nástroje, který běží kompletně na vašem pracovním stanovišti.
- Přidat lokální RAG přes vaše vlastní dokumenty pomocí lokální vektorové databáze (Chroma).
- Připojit agenta k lokálnímu MCP serveru a uvažovat o hybridních návrzích lokal/cloud.

## Předpoklady

Tato lekce předpokládá, že jste dokončili předchozí lekce a jste obeznámeni s:

- [Používání nástrojů](../04-tool-use/README.md) (Lekce 4) a [Agentní RAG](../05-agentic-rag/README.md) (Lekce 5).
- [Agentní protokoly / MCP](../11-agentic-protocols/README.md) (Lekce 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekce 14).

Také budete potřebovat:

- Vývojářské pracovní stanoviště. **8 GB RAM je realistický minimum**; 16 GB a více je pohodlných. GPU nebo NPU pomáhá, ale není vyžadováno.
- Nainstalovaný **Microsoft Foundry Local** (viz sekce instalace níže).
- Python 3.12+ a balíčky v repozitáři [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (verze 2.x), `openai` a `chromadb` pro tuto lekci.

## Malé jazykové modely: Správný nástroj pro lokální práci

Pokročilý cloudový model má stovky miliard parametrů a stojí za ním datové centrum. SLM má pár miliard parametrů a musí se vejít do RAM vašeho notebooku. Tento rozdíl nastavuje jasná očekávání.

**SLM jsou dobré v:**

- Strukturovaných, omezených úlohách — klasifikace, extrakce, shrnutí známého dokumentu.
- **Volání nástrojů** — rozhodování, kterou funkci zavolat a s jakými argumenty.
- Rychlém, levném, soukromém iterování nad vlastními daty.

**SLM jsou slabší v:**

- Otevřeném, multi-hop uvažování přes velký kontext.
- Širokém světovém vědění (viděly méně a více zapomínají).

Výherní strategií pro lokální agenty je tedy: **nechte SLM orchestraci a nechte nástroje odvádět těžkou práci.** Model nemusí *znát* váš kód — musí vědět, kdy zavolat `read_file` a `search_docs`. To přesně odpovídá silným stránkám SLM.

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

**Microsoft Foundry Local** je lehký runtime, který stahuje, spravuje a poskytuje modely kompletně na vašem stroji. Jeho nejdůležitější funkcí pro nás je, že zajišťuje **OpenAI-kompatibilní HTTP endpoint** — což znamená, že OpenAI SDK a OpenAI klient Microsoft Agent Frameworku s ním pracují jen s výměnou `base_url`. Vše, co jste se naučili o tvorbě agentů, se přenáší přímo; jen endpoint se přesune z cloudu na `localhost`.

Foundry Local také automaticky volí nejlepší verzi modelu pro váš hardware — CPU build, CUDA/GPU build, nebo NPU build — takže nemusíte ručně optimalizovat pro každý stroj.

### Instalace

Nainstalujte Foundry Local (viz [dokumentace](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) pro váš OS), pak ověřte, že funguje:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Jakmile služba běží, máte lokální OpenAI-kompatibilní endpoint (obvykle `http://localhost:PORT/v1`). Notebook používá `foundry-local-sdk` ke stažení a načtení modelu a k samotnému spuštění endpointu, pak načítá URL z SDK, takže nemusíte hardcodovat port.

## Qwen volání funkcí: proč je to důležité

Agent je agentem, pouze pokud může volat nástroje. Mnoho SLM dokáže chatovat, ale produkují nespolehlivé, špatně formované volání nástrojů. **Qwen** modely jsou trénovány pro volání funkcí a konzistentně emitují správně formované volání nástrojů — což přesně promění lokální chat model v lokálního *agenta*.

Flow je standardní smyčka volání nástroje, kterou už znáte, jen běžící na zařízení:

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

Vyhledávání dokumentace je místo, kde se lokální agenti vyplatí. Místo čekání, že si SLM zapamatoval dokumentaci vašeho frameworku, vložíte tyto dokumenty do **lokální vektorové databáze** a necháte agenta, aby na požádání vyhledal relevantní části.

Používáme **Chroma**, vestavěné vektorové úložiště, které běží v procesu bez potřeby serveru. Pipeline je zcela lokální: lokální embedding model → lokální vektory → lokální vyhledávání → lokální SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Je to stejný Agentic RAG vzor z Lekce 5 — jediný rozdíl je, že každá součást běží na vašem stroji.

## Lokální MCP servery

[MCP](../11-agentic-protocols/README.md) je transport, ne cloudová služba. MCP server může běžet jako lokální proces na `stdio`, vystavující nástroje agentovi přes standardní protokol. To umožňuje znovu použít rostoucí ekosystém MCP serverů — přístup k souborovému systému, git operace, dotazy do databáze — zcela offline.

Bezpečnostní postoj je odlišný od cloudu, ale není nulový: lokální MCP server stále běží s oprávněními vašeho uživatele, takže omezte, k čemu má přístup (adresář projektu, ne celý domácí adresář) a jeho výstupy berte jako vstupy, které je třeba validovat.

## Hybridní vzory cloud-lokál

Lokální přístup neznamená pouze lokální. Zralé systémy směrují podle citlivosti a náročnosti:

| Situace | Kde běží |
| --- | --- |
| Citlivý kód / data, nebo offline | **Lokální SLM** |
| Jednoduchý, omezený úkol | **Lokální SLM** (levně, rychle) |
| Náročné multi-hop uvažování na necitlivých datech | **Cloudový model** |
| Vše během výpadku | **Lokální SLM** (přiměřený pokles výkonu) |

Toto odráží myšlenku **směrování modelů** z Lekce 16 — kromě toho, že jeden „model“ je teď váš vlastní stroj. Robustní design přepne na lokální model, když cloud není dostupný, takže agent kvalitu degradje spíše než zcela selže.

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

## Praktická laboratoř: Lokální inženýrský asistent

Otevřete [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) a projděte si ho. Postavíte **lokální inženýrský asistent**, který běží kompletně na vašem pracovním stanovišti a umí:

1. **Volat nástroje** — přes Qwen funkční volání skrze Foundry Local.
2. **Provádět lokální operace se soubory** — vypsat a číst soubory v adresáři projektu.
3. **Analyzovat kód** — hlásit základní metriky zdrojového souboru.
4. **Vyhledávat v dokumentaci** — lokální RAG přes složku dokumentace s Chromou.
5. **Používat MCP** — připojit se k lokálnímu MCP serveru (s plynulým přeskočením, pokud žádný není nastaven).

Nikdy se nepoužije cloudové inferenční volání.

### Průchod krok za krokem

Asistent se připojuje k Foundry Local přes OpenAI-kompatibilní endpoint, takže kód agenta vypadá téměř identicky jako v cloudových lekcích — mění se jen klient:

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

Nástroje jsou obyčejné Python funkce omezené na adresář projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Všimněte si kontroly sandboxu — i lokálně je nástroj, který čte libovolné cesty, riziko. Notebook drží každý nástroj omezený na jeden kořen projektu.

## Kontrola znalostí

Otestujte své porozumění před přechodem k zadání.

**1. Uveďte dva konkrétní důvody, proč spouštět agenta lokálně místo v cloudu.**

<details>
<summary>Odpověď</summary>

Jakékoliv dva z: **soukromí** (kód a data nikdy neopustí zařízení), **cena** (není poplatek za tokeny během inferování) a **offline schopnost** (funguje bez sítě — na letadle, ve zabezpečeném zařízení nebo během výpadku). Regulační a compliance omezení zakazující odesílání dat z zařízení jsou častým důvodem pro soukromí.
</details>

**2. Jaké je doporučené rozdělení práce mezi SLM a jeho nástroji v lokálním agentu a proč?**

<details>
<summary>Odpověď</summary>

Nechte SLM **orchestrace** (rozhodovat, který nástroj volat a s jakými argumenty) a nechte **nástroje odvádět těžkou práci** (čtení souborů, vyhledávání dokumentů, výpočty výsledků). SLM jsou silné v omezených rozhodnutích, jako je výběr nástroje, ale slabší ve světovém vědění a dlouhém multi-hop uvažování, takže spoléhání na nástroje hraje na jejich silné stránky.
</details>

**3. Co umožňuje znovu použít cloudový agentní kód s Foundry Local?**

<details>
<summary>Odpověď</summary>

Foundry Local zajišťuje **OpenAI-kompatibilní HTTP endpoint**. OpenAI SDK a Agent Frameworkův OpenAI klient s ním pracují změnou pouze `base_url` (a použitím lokálního placeholder API klíče). Vše ostatní v agentním kódu zůstává stejné.
</details>

**4. Proč používáme konkrétně Qwen model volající funkce spíše než libovolný SLM?**

<details>
<summary>Odpověď</summary>

Protože agent musí produkovat spolehlivá, správně formovaná **volání nástrojů**. Mnoho SLM umí chatovat, ale generují chybná nebo nekonzistentní volání nástrojů. Qwen modely jsou trénovány pro volání funkcí a produkují konzistentní volání nástrojů, což promění lokální chat model ve fungující lokálního agenta.
</details>

**5. Ve pipeline lokálního RAG, které komponenty běží na stroji?**

<details>
<summary>Odpověď</summary>

Všechny: embedding model, vektorová databáze (Chroma na disku), krok vyhledávání a SLM. Dokumenty jsou embedované lokálně, uloženy lokálně, vyhledávány lokálně a zpracovávány lokálním modelem — žádná součást se nedotýká cloudu.
</details>

**6. Lokální MCP server běží na vašem stroji. Znamená to, že je automaticky bezpečný? Jakou opatrnost byste měli dodržet?**

<details>
<summary>Odpověď</summary>

Ne. Lokální MCP server běží s oprávněními vašeho uživatele, takže může přistupovat k čemukoliv, k čemu máte vy přístup. Omezte ho na to, co potřebuje (například jen adresář jednoho projektu místo celého domovského adresáře) a výsledky považujte za vstupy, které je třeba validovat před dalším zpracováním.
</details>

**7. Popište rozumné hybridní pravidlo směrování, které zahrnuje lokální model.**

<details>
<summary>Odpověď</summary>

Směřujte citlivé nebo offline požadavky na lokální SLM; jednoduché omezené úkoly směrujte na lokální SLM kvůli rychlosti a nákladům; náročné multi-hop uvažování na necitlivých datech směrujte do cloudového modelu; a v případě nedostupnosti cloudu přepněte zpět na lokální SLM, aby agent degradoval plynule místo úplného selhání. To je směrování modelů (Lekce 16) s lokálním strojem jako jedním z modelů.
</details>

**8. Jaká je realistická minimální hodnota RAM pro spuštění lokálního agenta v této lekci a co vám více RAM přinese?**

<details>
<summary>Odpověď</summary>

Přibližně **8 GB** je realistické minimum; 16 GB a více je pohodlných. Více RAM vám umožní spouštět větší, schopnější modely a držet více kontextu v paměti. GPU nebo NPU urychluje inference, ale není vyžadován — Foundry Local vybere CPU build, pokud není dostupný žádný akcelerátor.
</details>

## Zadání

Rozšiřte lokálního inženýrského asistenta na **lokálního recenzenta dokumentace** pro malý projekt dle vlastního výběru (pokud chcete, použijte některou z lekčních složek v tomto repozitáři).

Vaše řešení by mělo:

1. **Indexovat skutečnou složku dokumentace/kódu** do Chromy (alespoň pět souborů).
2. **Přidejte nástroj `find_todos`**, který prohledá projekt pro komentáře `TODO`/`FIXME` a vrátí je spolu se souborem a číslem řádku — přičemž zachová stejnou kontrolu sandboxu jako `read_file`.
3. **Zeptejte se agenta na tři otázky**, které jej donutí kombinovat nástroje: jednu čistě RAG otázku, jednu, která vyžaduje přečtení konkrétního souboru, a jednu, která vyžaduje nalezení TODO.
4. **Změřte to**: změřte čas každé ze tří odpovědí a zaznamenejte je v markdown buňce. Komentujte, zda je latence přijatelná pro váš zamýšlený pracovní proces.

Poté napište krátký odstavec o tom, **co byste přesunuli do cloudu a co byste ponechali lokálně** pro tohoto recenzenta a proč. Budete hodnoceni podle toho, zda jsou lokální komponenty správně propojeny a zda je váš hybridní způsob uvažování správný — nikoli podle kvality modelu.

## Shrnutí

V této lekci jste vytvořili agenta, který běží zcela na vašem vlastním počítači:

- **SLMy** obětují rozsah pro soukromí, náklady a offline provoz — a vynikají, když **orchestruji nástroje** místo nesení veškerých znalostí samy.
- **Foundry Local** poskytuje modely přímo na zařízení za **OpenAI-kompatibilním koncovým bodem**, takže váš kód cloudového agenta lze přenést jedinou řádkovou změnou.
- **Qwen modely s voláním funkcí** umožňují spolehlivé volání nástrojů lokálně — a tudíž i lokální *agenty*.
- **Lokální RAG** (Chroma) a **lokální MCP** dávají agentovi schopnosti, aniž by opustil stroj.
- **Hybridní vzory** umožňují směrování podle citlivosti a náročnosti, přičemž lokální je elegantní záložní možnost.

Tím je dokončena implementační křivka: Lekce 16 rozšířila agenty do Microsoft Foundry, a tato lekce je zmenšila na jednu pracovní stanici. Další lekce se zaměří na zabezpečení nasazených agentů.

## Další zdroje

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Dokumentace Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentace Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentace k volání funkcí Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorová databáze</a>

## Předchozí lekce

[Nasazení škálovatelných agentů](../16-deploying-scalable-agents/README.md)

## Následující lekce

[Zabezpečení AI agentů](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->