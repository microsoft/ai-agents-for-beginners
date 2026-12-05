---
name: local-ai-agents
license: MIT
---
# Vytváření lokálních AI agentů pomocí Foundry Local a Qwen

> Doprovodná dovednost pro [Lekci 17 – Vytváření lokálních AI agentů](../../../17-creating-local-ai-agents/README.md).
> Použijte ji k tomu, aby si student mohl sám vytvořit agenta, který samostatně uvažuje, volá nástroje a hledá
> dokumentaci zcela na svém vlastním počítači — bez inferencí v cloudu. Každé
> doporučení je podloženo obsahem lekce a spustitelným notebookem.

## Spouštěče

Aktivujte tuto dovednost, když si student přeje:
- Spustit agenta **zcela lokálně** z důvodů ochrany soukromí, nákladů nebo offline režimu.
- Poskytnout model lokálně pomocí **Foundry Local** a připojit se přes OpenAI-kompatibilní endpoint.
- Použít model **Qwen s voláním funkcí** k spolehlivému lokálnímu volání nástrojů.
- Přidat **lokální RAG** (Chroma) nebo **lokální MCP server**.
- Navrhnout **hybridní** strategii směrování mezi lokálním a cloudem.

## Základní mentální model

SLM vyměňuje šíři za ochranu soukromí, náklady a offline provoz. Vítězná
strategie: **nechte SLM orchestr, a nástroje ať dělají těžkou práci.** Model
nemusí *znát* kódovou základnu — potřebuje vědět, kdy zavolat
`read_file` a `search_docs`. To hraje do silné stránky SLM (omezující rozhodování
jako výběr nástroje) a vyhýbá se jeho slabině (široké znalosti, dlouhé multi-hop
uvažování).

## Proč právě tyto komponenty

- **Foundry Local** nabízí **OpenAI-kompatibilní HTTP endpoint**, takže kód cloudového agenta přechází změnou pouze `base_url` (a použitím lokálního zástupného API klíče). Také automaticky vybírá nejlepší build (CPU/GPU/NPU) pro daný počítač.
- Modely **Qwen** jsou trénovány pro volání funkcí a konzistentně generují správně formátovaná volání nástrojů — to je to, co proměňuje lokální *chat* model na lokálního *agenta*.
- **Chroma** běží v procesu a ukládá vektory na disk, takže celý RAG pipeline (embed → uložit → vyhledat → uvažovat) zůstává lokální.
- **MCP** je transport, ne cloudová služba: MCP server může běžet lokálně přes `stdio`.

## Základní nastavení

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

Přibližně 8 GB RAM je realistické minimum; GPU/NPU je výhodou, není však nutností.

## Klíčové vzory k reprodukci

Ukažte studentovi notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandboxované nástroje**: každý nástroj pracující se soubory vyhodnocuje cesty a zamítá cokoli mimo jeden kořenový adresář projektu — i lokálně nástroj běží s oprávněními uživatele.
- **Cyklus volání nástrojů**: zaregistrujte nástroje podle OpenAI nástrojové schématu, lokálně spusťte požadované nástroje, předávejte výsledky zpět, opakujte dokud nedojdete k finální odpovědi.
- **Lokální RAG**: vložte dokumenty do kolekce Chroma; `search_docs` vrací top-k fragmentů.
- **Lokální MCP**: připojte se k lokálnímu serveru přes `stdio`; omezte ho na adresář projektu a validujte jeho výstupy.

## Hybridní směrování (lokální jako jeden z modelů)

| Situace | Kde běží |
|-----------|---------------|
| Citlivá data / offline | Lokální SLM |
| Jednoduchý, omezený úkol | Lokální SLM (levný, rychlý) |
| Složité multi-hop uvažování nad necitlivými daty | Cloudový model |
| Výpadek cloudu | Lokální SLM (pozvolná degradace) |

Toto kopíruje myšlenku směrování modelů z Lekce 16, přičemž pracovní stanice je jednou
z cest. Preferujte návrhy, které se přepnou na lokální, aby agent degradoval ve
kvalitě spíše než aby úplně selhal.

## Ochranná opatření pro asistenta

- Udržujte každou operaci se soubory/nástroji omezenou na sandboxovaný projektový adresář.
- Neodesílejte kód ani data do cloudu, pokud je uvedeným cílem studenta soukromí/offline — udržujte celý pipeline lokální.
- Nastavte realistická očekávání ohledně kvality SLM; spoléhajte se na nástroje a RAG spíše než na modelem uložené znalosti.
- Upozorněte, že Lekce 17 nemá **žádný** endpoint Foundry Responses, takže akce cloudového smoke-testu se neuplatní — validujte spuštěním notebooku lokálně.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->