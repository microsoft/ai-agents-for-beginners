---
name: local-ai-agents
license: MIT
---
# Kohalike AI-agentide loomine Foundry Locali ja Qweniga

> Kaaslane oskus [Õppetund 17 – Kohalike AI-agentide loomine](../../../17-creating-local-ai-agents/README.md).
> Kasuta seda, et aidata õppijal luua agent, mis arutleb, kutsub tööriistu ja otsib
> dokumentatsiooni täiesti oma masina peal — ilma pilvepõhise järelduseta. Too iga
> soovitus õppetunni sisu ja jooksutatava märkmiku põhjal.

## Käivitajad

Käivita see oskus, kui õppija soovib:
- Käivitada agent **täiesti seadmes** privaatsuse, hinna või võrguühenduseta töö tõttu.
- Teenindada mudelit lokaalselt **Foundry Locali** abil ja ühendada OpenAI-i ühilduva lõpp-punktiga.
- Kasutada **Qweni funktsioonikõne** mudelit usaldusväärsete kohalike tööriistakõnede tegemiseks.
- Lisada **kohalik RAG** (Chroma) või **kohalik MCP server**.
- Kujundada **hübriidne** lokaalne/pilv marsruutimise strateegia.

## Põhimõtteline mõttemudel

SLM vahetab laiaulatuslikkuse privaatsuse, hinna ja võrguühenduseta töö vastu. Võitja  
strateegia: **lase SLM-il orkestreerida ja tööriistadel raske töö teha.**  
Mudelil ei pea olema *teadmisi* koodibaasist — tal peab olema teadmine, millal kutsuda  
`read_file` ja `search_docs`. See mängib SLM-i tugevusele (piiratud otsused  
nagu tööriista valik) ja hoiab eemal tema nõrkadest kohtadest (laiad teadmised, pikaajalised mitme hüppe  
järeldused).  

## Miks just need komponendid  

- **Foundry Local** pakub **OpenAI-ga ühilduvat HTTP lõpp-punkti**, nii et pilveagentide kood viibib ainult `base_url` muutmisega (ja kohalikku kohatäitjat API võtmega kasutades). Samuti valib automaatselt masina jaoks parima versiooni (CPU/GPU/NPU).  
- **Qwen** mudelid on treenitud funktsionaalseks kutsumiseks ja annavad järjepidevalt korrektsed tööriistakutsed — see muudab kohaliku *vestlus* mudeli kohalikuks *agendiks*.  
- **Chroma** töötab protsessis ja salvestab vektorid kettale, nii et kogu RAG torujuhe (mähis → salvestus → päring → põhjendus) jääb kohalikuks.  
- **MCP** on transpordimehhanism, mitte pilveteenus: MCP server saab töötada lokaalselt üle `stdio`.  

## Seadistamise põhiasjad  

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
  
Ligikaudu 8 GB RAM on realistlik miinimum; GPU/NPU aitab, kuid ei ole kohustuslik.  

## Olulised mustrid reprodutseerimiseks  

Suuna õppija märkmikule  
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):  

- **Liivakastitud tööriistad**: iga failitööriist lahendab teekonnad ja keelab kõik väljaspool üht projekti juurkausta — ka lokaalselt töötab tööriist kasutaja õigustes.  
- **Tööriistakutsete silmus**: registreeri tööriistad OpenAI tööriistade skeemi järgi, käivita vajaminevad tööriistad kohapeal, sisesta tulemused tagasi, korda kuni lõpliku vastuseni.  
- **Kohalik RAG**: lisa dokumendid Chroma kollektsiooni; `search_docs` tagastab top-k tükid.  
- **Kohalik MCP**: ühendu kohaliku serveriga üle `stdio`; piira see projekti kausta ja valideeri väljundeid.  

## Hübriid marsruutimine (kohalik kui üks mudelitest)  

| Situatsioon | Kus töötab |  
|-----------|---------------|  
| Tundlikud andmed / võrguühenduseta | Kohalik SLM |  
| Lihtne, piiratud ülesanne | Kohalik SLM (odav, kiire) |  
| Raske mitme hüppe järeldamine mitte-tundlikel andmetel | Pilvemudel |  
| Pilve katkestus | Kohalik SLM (sujuv degradatsioon) |  

See peegeldab mudeli marsruutimise ideed õppetunnist 16, kus tööjaam on üks  
marsruutidest. Eelista disaine, mis langevad tagasi kohalikule, nii et agent halveneb kvaliteedis  
mitte täielikult ei ebaõnnestu.  

## Abimehe kaitsepiirded  

- Hoia iga faili/tööriista toiming piiratud liivakastitud projekti kaustale.  
- Ära saada koodi ega andmeid pilve, kui õppija eesmärgiks on privaatsus/võrguühenduseta — hoia kogu torujuhe lokaalne.  
- Sea realistlikud ootused SLM kvaliteedile; toetu rohkem tööriistadele ja RAG-ile kui mudeli meeldejäetud teadmistele.  
- Pane tähele, et õppetunnil 17 puudub **Foundry Responses** lõpp-punkt, nii et pilve suitsutestimise tegevus ei kehti — valideeri, käivitades märkmiku kohapeal.  

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->