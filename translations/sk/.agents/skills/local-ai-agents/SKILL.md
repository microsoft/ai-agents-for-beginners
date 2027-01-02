---
name: local-ai-agents
license: MIT
description: 'Vytvárajte lokálne AI agentov, ktorí bežia výlučne na pracovnej stanici
  vývojára pomocou nástroja Microsoft Foundry Local a modelov Qwen s volaním funkcií.
  Zahŕňa malé jazykové modely (SLM), lokálny koncový bod kompatibilný s OpenAI, lokálne
  nástroje spúšťané v izolovanom prostredí, lokálne RAG s Chroma, lokálne servery
  MCP, hybridné smerovanie medzi cloudom a lokálnym prostredím a kompromisy v oblasti
  ochrany súkromia, nákladov a práce offline. Vychádza z lekcie 17 kurzu AI Agents
  for Beginners. POUŽITE PRE: spúšťanie agenta lokálne, offline agenta, agenta na
  zariadení, Foundry Local, volanie funkcií pomocou Qwen, lokálne volanie nástrojov,
  lokálne RAG, vektorovú databázu Chroma, lokálny server MCP, agenta chrániaceho súkromie,
  hybridného lokálneho a cloudového agenta, agenta využívajúceho malý jazykový model,
  technického asistenta na mojom počítači. NEPOUŽÍVAJTE PRE: nasadzovanie agentov
  do cloudu vo veľkom (použite deploying-scalable-agents / lekciu 16), vytváranie
  konceptu vášho prvého agenta (lekcia 01), agentov hostovaných v cloude Foundry ani
  zriaďovanie GPU klastra či serverovej inferencie.'
---
# Vytváranie lokálnych agentov AI pomocou Foundry Local a Qwen

> Doplnková zručnosť pre [Lekcia 17 – Vytváranie lokálnych agentov AI](../../../17-creating-local-ai-agents/README.md).
> Použite ju na pomoc študentovi pri vytváraní agenta, ktorý uvažuje, volá nástroje a vyhľadáva
> v dokumentácii úplne na vlastnom počítači — bez cloudovej inferencie. Každé
> odporúčanie podložte obsahom lekcie a spustiteľným zápisníkom.

## Spúšťače

Aktivujte túto zručnosť, keď študent chce:
- Spúšťať agenta **úplne lokálne na zariadení** z dôvodov ochrany súkromia, nákladov alebo práce offline.
- Lokálne poskytovať model pomocou **Foundry Local** a pripojiť sa cez koncový bod kompatibilný s OpenAI.
- Používať model **Qwen s volaním funkcií** na spoľahlivé lokálne volania nástrojov.
- Pridať **lokálny RAG** (Chroma) alebo **lokálny server MCP**.
- Navrhnúť stratégiu **hybridného** lokálneho/a cloudového smerovania.

## Základný mentálny model

Malý jazykový model (SLM) vymieňa šírku záberu za súkromie, nižšie náklady a možnosť práce offline. Víťazná
stratégia: **nechať SLM riadiť proces a náročnú prácu prenechať nástrojom.** Model
nemusí *poznať* kódovú základňu — musí vedieť, kedy zavolať
`read_file` a `search_docs`. To zodpovedá silným stránkam SLM (ohraničené rozhodnutia
ako výber nástrojov) a vyhýba sa jeho slabine (rozsiahle znalosti, dlhé viacstupňové
uvažovanie).

## Prečo práve tieto súčasti

- **Foundry Local** poskytuje **koncový bod HTTP kompatibilný s OpenAI**, takže cloudový kód agenta možno preniesť zmenou iba `base_url` (a použitím lokálneho zástupného API kľúča). Automaticky tiež vyberie najvhodnejšiu zostavu (CPU/GPU/NPU) pre daný počítač.
- **Qwen** modely sú trénované na volanie funkcií a konzistentne vytvárajú správne formátované volania nástrojov — práve to mení lokálny *chatovací* model na lokálneho *agenta*.
- **Chroma** beží v rámci procesu a ukladá vektory na disk, takže celý kanál RAG (vložiť → uložiť → načítať → uvažovať) zostáva lokálny.
- **MCP** je prenosový protokol, nie cloudová služba: server MCP môže bežať lokálne cez `stdio`.

## Základné požiadavky na nastavenie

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

~8 GB RAM je realistické minimum; GPU/alebo NPU pomáha, ale nie je nevyhnutné.

## Kľúčové vzory na zopakovanie

Nasmerujte študenta na zápisník
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Nástroje v izolovanom prostredí**: každý súborový nástroj vyhodnocuje cesty a odmieta všetko mimo jediného koreňového adresára projektu — aj lokálny nástroj beží s oprávneniami používateľa.
- **Cyklus volania nástrojov**: zaregistrujte nástroje pomocou schémy nástrojov OpenAI, vykonávajte požadované nástroje lokálne, odovzdávajte výsledky späť a opakujte, kým nevznikne konečná odpoveď.
- **Lokálny RAG**: vložte alebo aktualizujte dokumenty v kolekcii Chroma; `search_docs` vracia najlepších k úryvkov.
- **Lokálny MCP**: pripojte sa k lokálnemu serveru cez `stdio`; obmedzte ho na adresár projektu a overujte jeho výstupy.

## Hybridné smerovanie (lokálny ako jeden z modelov)

| Situácia | Kde sa spúšťa |
|-----------|---------------|
| Citlivé údaje / offline | Lokálny SLM |
| Jednoduchá, ohraničená úloha | Lokálny SLM (lacný, rýchly) |
| Náročné viacstupňové uvažovanie s necitlivými údajmi | Cloudový model |
| Výpadok cloudu | Lokálny SLM (zachovanie funkčnosti pri zníženej kvalite) |

Toto zodpovedá myšlienke smerovania modelov z Lekcie 16, pričom pracovná stanica je jednou
z možností smerovania. Uprednostňujte návrhy, ktoré pri zlyhaní prechádzajú na lokálne riešenie, aby sa kvalita agenta
znížila namiesto toho, aby úplne prestal fungovať.

## Ochranné pravidlá pre asistenta

- Každú operáciu so súborom/nástroja obmedzte na izolovaný adresár projektu.
- Neposielajte kód ani údaje do cloudu, ak je deklarovaným cieľom študenta ochrana súkromia/a práca offline — celý kanál ponechajte lokálny.
- Nastavte realistické očakávania týkajúce sa kvality SLM; namiesto zapamätaných znalostí modelu sa opierajte o nástroje a RAG.
- Upozorňujeme, že Lekcia 17 nemá **koncový bod** Foundry Responses, preto sa akcia cloudového smoke testu neuplatňuje — overte to spustením zápisníka lokálne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->