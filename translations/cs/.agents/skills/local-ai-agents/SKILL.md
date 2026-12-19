---
name: local-ai-agents
license: MIT
description: 'Vytvářejte lokální AI agenty, kteří běží výhradně na pracovní stanici
  vývojáře pomocí Microsoft Foundry Local a modelů Qwen s voláním funkcí. Zahrnuje
  malé jazykové modely (SLM), lokální koncový bod kompatibilní s OpenAI, lokální nástroje
  v sandboxu, lokální RAG s Chroma, lokální servery MCP, hybridní směrování do cloudu
  a z něj a kompromisy mezi ochranou soukromí, náklady a možností práce offline. Vychází
  z lekce 17 kurzu AI Agents for Beginners. POUŽIJTE PRO: spuštění agenta lokálně,
  offline agenta, agenta na zařízení, Foundry Local, volání funkcí v Qwen, lokální
  volání nástrojů, lokální RAG, vektorovou databázi Chroma, lokální server MCP, agenta
  chránící soukromí, hybridního lokálního a cloudového agenta, agenta s malým jazykovým
  modelem, technického asistenta na mém počítači. NEPOUŽÍVEJTE PRO: nasazování agentů
  do cloudu ve velkém měřítku (použijte deploying-scalable-agents / Lekce 16), tvorbu
  konceptu svého prvního agenta (Lekce 01), agenty hostované ve Foundry (cloudu),
  zajišťování GPU clusterů / inferencí na straně serveru.'
---
# Vytváření lokálních agentů AI pomocí Foundry Local a Qwen

> Doprovodná dovednost k [Lekci 17 – Vytváření lokálních agentů AI](../../../17-creating-local-ai-agents/README.md).
> Použijte ji, když chcete studentovi pomoci vytvořit agenta, který uvažuje, volá nástroje a prohledává
> dokumentaci výhradně na vlastním počítači — bez inference v cloudu. Každé
> doporučení opřete o obsah lekce a spustitelný notebook.

## Spouštěče

Tuto dovednost aktivujte, když student chce:
- Spustit agenta **zcela lokálně na zařízení** kvůli ochraně soukromí, nákladům nebo možnosti práce offline.
- Zpřístupnit model místně pomocí **Foundry Local** a připojit se přes koncový bod kompatibilní s OpenAI.
- Použít **model Qwen s voláním funkcí** k zajištění spolehlivého volání místních nástrojů.
- Přidat **místní RAG** (Chroma) nebo **místní server MCP**.
- Navrhnout **hybridní** místní a/cloudovou strategii směrování.

## Základní mentální model

Malý jazykový model (SLM) vyměňuje šíři schopností za soukromí, nižší náklady a možnost práce offline. Vítězná
strategie: **nechte SLM řídit orchestraci a těžkou práci přenechte nástrojům.** Model
nemusí *vědět* o kódové základně — musí vědět, kdy zavolat
`read_file` a `search_docs`. To odpovídá silné stránce SLM (ohraničená rozhodnutí
jako výběr nástrojů) a vyhýbá se jeho slabině (široké znalosti, dlouhé vícekrokové
uvažování).

## Proč právě tyto součásti

- **Foundry Local** zpřístupňuje **koncový bod HTTP kompatibilní s OpenAI**, takže lze použít stejný kód cloudového agenta, stačí změnit pouze `base_url` (a použít místní zástupný klíč API). Navíc automaticky vybere nejvhodnější variantu sestavení (CPU/GPU/NPU) pro daný počítač.
- **Modely** Qwen jsou trénovány pro volání funkcí a důsledně generují správně formátovaná volání nástrojů — díky tomu se z místního modelu *pro chat* stane místní *agent*.
- **Chroma** běží v procesu aplikace a ukládá vektory na disk, takže celý postup RAG (vložení → uložení → načtení → uvažování) zůstává místní.
- **MCP** je přenosový protokol, nikoli cloudová služba: server MCP může místně běžet přes `stdio`.

## Základy nastavení

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM je realistické minimum; GPU/nebo NPU pomůže, ale není nutné.

## Klíčové vzorce k zopakování

Nasměrujte studenta k notebooku
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Nástroje v izolovaném prostředí**: každý souborový nástroj ověřuje cesty a odmítá vše, co vede mimo jediný kořenový adresář projektu — i místní nástroj má oprávnění uživatele.
- **Smyčka volání nástrojů**: zaregistrujte nástroje pomocí schématu nástrojů OpenAI, místně spusťte požadované nástroje, předejte výsledky zpět a opakujte, dokud nedostanete konečnou odpověď.
- **Místní RAG**: vložte dokumenty do kolekce Chroma; `search_docs` vrátí nejrelevantnější úryvky v počtu k.
- **Místní MCP**: připojte se k místnímu serveru přes `stdio`; omezte jeho přístup na adresář projektu a ověřujte jeho výstupy.

## Hybridní směrování (místní jako jeden z modelů)

| Situace | Kde běží |
|-----------|---------------|
| Citlivá data / offline | Místní SLM |
| Jednoduchá, ohraničená úloha | Místní SLM (levný, rychlý) |
| Složité vícekrokové uvažování nad necitlivými daty | Cloudový model |
| Výpadek cloudu | Místní SLM (plynulé zhoršení kvality) |

To odpovídá myšlence směrování mezi modely z Lekce 16, přičemž pracovní stanice je jednou
z možností. Upřednostňujte návrhy, které přejdou na místní řešení, aby agent fungoval s nižší
kvalitou, místo aby zcela selhal.

## Ochranná opatření pro asistenta

- Veškeré operace/souborových nástrojů omezte na izolovaný adresář projektu.
- Když je deklarovaným cílem studenta ochrana soukromí, neposílejte kód ani data do cloudu; pokud chce pracovat/offline, ponechte celý postup místní.
- Nastavte realistická očekávání ohledně kvality SLM; místo naučených znalostí modelu se opírejte o nástroje a RAG.
- Upozorněte, že Lekce 17 nemá **žádný** koncový bod Foundry Responses, takže akce cloudového smoke testu se nepoužije — ověřte funkčnost spuštěním notebooku místně.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->