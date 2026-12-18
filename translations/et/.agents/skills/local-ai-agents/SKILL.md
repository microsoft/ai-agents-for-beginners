---
name: local-ai-agents
license: MIT
---
# Kohalike tehisintellekti agentide loomine Foundry Locali ja Qweniga

> Täiendav oskus [17. õppetund – kohalike tehisintellekti agentide loomine](../../../17-creating-local-ai-agents/README.md).
> Kasuta seda õppija aitamiseks agendi loomisel, mis arutleb, kutsub tööriistu ja otsib
> dokumentatsioonist täiesti oma masinas — pilvejäreldusteta. Põhjenda iga
> soovitust tunni sisu ja käivitatava märkmikuga.

## Käivitajad

Aktiveeri see oskus, kui õppija soovib:
- Käivitada agenti **täielikult seadmes** privaatsuse, kulude või võrguühenduseta kasutamise tõttu.
- Teenindada mudelit lokaalselt **Foundry Local** ja ühendada see OpenAI-ga ühilduva lõpp-punkti kaudu.
- Kasutada **Qweni funktsioonikutsete** mudelit usaldusväärsete kohalike tööriistakutsete tegemiseks.
- Lisada **kohalik RAG** (Chroma) või **kohalik MCP-server**.
- Kavandada **hübriidne** kohalik/pilve suunamise strateegia.

## Põhiline mõttemudel

SLM loobub laiusest privaatsuse, kulude ja võrguühenduseta töötamise kasuks. Edukas
strateegia: **lase SLM-il töövoogu juhtida ja tööriistadel raske töö ära teha.** Mudel
ei pea *tundma* koodibaasi — ta peab teadma, millal kutsuda
`read_file` ja `search_docs`. See sobib hästi SLM-i tugevustega (piiritletud otsused
nagu tööriista valimine) ning väldib selle nõrkust (laiad teadmised, pikad mitmeastmelised
arutluskäigud).

## Miks just need komponendid

- **Foundry Local** pakub **OpenAI-ga ühilduva HTTP-lõpp-punkti**, nii et pilveagendi kood töötab, kui muuta ainult `base_url` (ja kasutada kohalikku kohatäitja API-võtit). Samuti valib see automaatselt masinale sobivaima järgu (CPU/GPU/NPU) .
- **Qweni** mudelid on treenitud funktsioonikutseteks ja väljastavad järjekindlalt korrektselt vormistatud tööriistakutseid — just see muudab kohaliku *vestlus* mudeli kohalikuks *agendiks*.
- **Chroma** töötab protsessi sees ja salvestab vektorid kettale, nii et kogu RAG-konveier (vektoriseeri → salvesta → otsi → arutle) jääb lokaalseks.
- **MCP** on transpordikiht, mitte pilveteenus: MCP-server võib töötada lokaalselt, kasutades `stdio`.

## Seadistamise põhialused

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

~8 GB RAM on realistlik miinimum; GPU/või NPU aitab, kuid pole nõutav.

## Olulised mustrid, mida korrata

Suunake õppija märkmiku juurde
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Liivakastis töötavad tööriistad**: iga failitööriist lahendab asukohad ja lükkab tagasi kõik, mis jääb väljapoole üht projektijuurt — isegi kohalik tööriist töötab kasutaja õigustes.
- **Tööriistakutsete tsükkel**: registreeri tööriistad OpenAI tööriistade skeemi abil, käivita soovitud tööriistad lokaalselt, anna tulemused tagasi ja korda, kuni saad lõpliku vastuse.
- **Kohalik RAG**: lisa dokumendid Chroma kogusse; `search_docs` tagastab k kõige asjakohasemat lõiku.
- **Kohalik MCP**: ühendu kohaliku serveriga `stdio`; piira selle ulatus projekti kataloogiga ja valideeri selle väljundid.

## Hübriidne suunamine ((kohalik mudel ühe võimalusena))

| Olukord | Kus see töötab |
|-----------|---------------|
| Tundlikud andmed / võrguühenduseta | Kohalik SLM |
| Lihtne, piiritletud ülesanne | Kohalik SLM (odav, kiire) |
| Raske mitmeastmeline arutlus mittetundlike andmete puhul | Pilvemudel |
| Pilvetõrge | Kohalik SLM (sujuv varurežiimile lülitumine) |

See peegeldab 16. õppetunni mudelite suunamise ideed, kus üks
marsruutidest on tööjaam. Eelista lahendusi, mis lülituvad tõrke korral tagasi kohalikule, et agendi kvaliteet halveneks
selle asemel, et agent täielikult tõrguks.

## Assistendi kaitsepiirded

- Hoia iga faili/tööriista toiming liivakastiga piiratud projektikataloogis.
- Ära saada koodi ega andmeid pilve, kui õppija seatud eesmärk on privaatsus või/võrguühenduseta töötamine — hoia kogu töövoog lokaalne.
- Sea SLM-i kvaliteedi suhtes realistlikud ootused; toetu mudeli mällu talletatud teadmiste asemel tööriistadele ja RAG-ile.
- Pane tähele, et 17. õppetunnil **puudub** Foundry Responses endpoint, seega pilve suitsutesti toiming ei kehti — valideeri, käivitades märkmiku lokaalselt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->