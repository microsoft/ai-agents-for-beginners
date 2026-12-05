---
name: local-ai-agents
license: MIT
---
# Vytváranie lokálnych AI agentov s Foundry Local a Qwen

> Sprievodná zručnosť pre [Lekcia 17 – Vytváranie lokálnych AI agentov](../../../17-creating-local-ai-agents/README.md).
> Použite ju na pomoc študentovi zostrojiť agenta, ktorý uvažuje, volá nástroje a hľadá
> dokumentáciu výhradne na svojom vlastnom počítači — žiadne cloudové inferencie. Zakladajte každé
> odporúčanie na obsahu lekcie a spustiteľnom notebooku.

## Spúšťače

Aktivujte túto zručnosť, keď chce študent:
- Spustiť agenta **úplne na zariadení** z dôvodu ochrany súkromia, nákladov alebo offline použitia.
- Poskytnúť model lokálne pomocou **Foundry Local** a pripojiť sa cez OpenAI-kompatibilný endpoint.
- Použiť **Qwen model vyvolávajúci funkcie** na spoľahlivé lokálne volanie nástrojov.
- Pridať **lokálny RAG** (Chroma) alebo **lokálny MCP server**.
- Navrhnúť **hybridnú** lokálnu/cloud trasovaciu stratégiu.

## Základný mentálny model

SLM vymieňa šírku za ochranu súkromia, náklady a offline prevádzku. Víťazná
stratégia: **nechajte SLM orchestrovať a nechajte nástroje robiť ťažkú prácu.** Model
nemusí *poznať* základný kód — potrebuje vedieť, kedy volať
`read_file` a `search_docs`. To hrá do silných stránok SLM (obmedzené rozhodnutia
ako výber nástrojov) a mimo jeho slabín (široké znalosti, dlhé viacstupňové
uvažovanie).

## Prečo práve tieto prvky

- **Foundry Local** sprístupňuje **OpenAI-kompatibilný HTTP endpoint**, takže kód cloudového agenta sa prenáša len zmenou `base_url` (a použitím lokálneho API kľúča). Tiež automaticky vyberá najlepšiu zostavu (CPU/GPU/NPU) pre zariadenie.
- **Qwen** modely sú trénované na volanie funkcií a konzistentne generujú dobre formátované volania nástrojov — toto premieňa lokálny *chat* model na lokálneho *agenta*.
- **Chroma** beží v procese a ukladá vektory na disk, takže celý RAG proces (vloženie → uloženie → vyhľadanie → uvažovanie) zostáva lokálny.
- **MCP** je transport, nie cloudová služba: MCP server môže bežať lokálne cez `stdio`.

## Nevyhnutné nastavenie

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

~8 GB RAM je realistické minimum; GPU/NPU pomáha, ale nie je povinné.

## Kľúčové vzory na zopakovanie

Ukážte študentovi notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Izolované nástroje**: každý súborový nástroj rieši cesty a odmieta čokoľvek mimo jedného koreňového projektu — aj lokálne nástroj beží s oprávneniami používateľa.
- **Slučka volania nástrojov**: zaregistrujte nástroje pomocou OpenAI schémy nástrojov, lokálne spúšťajte vyžadované nástroje, vráťte výsledky, opakujte až do konečnej odpovede.
- **Lokálny RAG**: vložte dokumenty do kolekcie Chroma; `search_docs` vracia top-k časti.
- **Lokálny MCP**: pripojte sa ku lokálnemu serveru cez `stdio`; obmedzte ho na adresár projektu a overte jeho výstupy.

## Hybridná routovanie (lokálne ako jeden z modelov)

| Situácia | Kde beží |
|-----------|---------------|
| Citlivé dáta / offline | Lokálny SLM |
| Jednoduchá, obmedzená úloha | Lokálny SLM (lacný, rýchly) |
| Zložité viacstupňové uvažovanie na necitlivých dátach | Cloudový model |
| Výpadok cloudu | Lokálny SLM (plynulá degradácia) |

To zrkadlí nápad smerovania modelov z Lekcie 16, pričom pracovná stanica je jednou
z trás. Preferujte návrhy, ktoré sa vracajú na lokálne, aby agent degradoval v
kvalite namiesto úplného zlyhania.

## Bezpečnostné opatrenia pre asistenta

- Každá operácia so súborom/nástrojom musí byť obmedzená na izolovaný adresár projektu.
- Nesielať kód alebo dáta do cloudu, ak je cieľom študenta súkromie/offline použitie — celý proces nech je lokálny.
- Nastavte realistické očakávania pre kvalitu SLM; spoliehajte sa na nástroje a RAG namiesto modelom zapamätaných vedomostí.
- Upozorňujeme, že Lekcia 17 **nemá** Foundry Responses endpoint, takže akcia cloud testu neplatí — validujte spustením notebooku lokálne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->