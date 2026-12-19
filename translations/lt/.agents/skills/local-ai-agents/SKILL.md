---
name: local-ai-agents
license: MIT
description: 'Kurkite vietiniu principu veikiančius DI agentus, kurie veikia tik kūrėjo
  darbo stotyje su „Microsoft Foundry Local“ ir „Qwen“ modeliais, palaikančiais funkcijų
  iškvietimą. Aprašomi maži kalbos modeliai (SLM), su „OpenAI“ suderinamas vietinis
  galinis punktas, smėliadėžėje veikiantys vietiniai įrankiai, vietinis RAG su „Chroma“,
  vietiniai MCP serveriai, hibridinis maršrutizavimas į debesiją ir vietoje, taip
  pat privatumo, kainos ir veikimo neprisijungus kompromisai. Remiamasi 17-ąja „AI
  Agents for Beginners“ pamoka. NAUDOKITE, KAI REIKIA: paleisti agentą vietoje, agento,
  veikiančio neprisijungus, įrenginyje veikiančio agento, „Foundry Local“, „Qwen“
  funkcijų iškvietimo, vietinio įrankių iškvietimo, vietinio RAG, „Chroma“ vektorinės
  duomenų bazės, vietinio MCP serverio, privatumą užtikrinančio agento, hibridinio
  vietinio ir debesijos agento, mažo kalbos modelio agento, inžinerijos asistento
  mano kompiuteryje. NENAUDOKITE, KAI REIKIA: diegti agentus debesijoje dideliu mastu
  (naudokite deploying-scalable-agents / 16-ąją pamoką), susipažinti su pagrindine
  agento kūrimo koncepcija (01 pamoka), „Foundry“ (debesijoje) talpinamų agentų, GPU
  klasterio / serverio pusės išvadų vykdymo infrastruktūros paruošimo.'
---
# Vietinių DI agentų kūrimas naudojant „Foundry Local“ ir „Qwen“

> Pagalbinis įgūdis, skirtas [17 pamoka – vietinių DI agentų kūrimas](../../../17-creating-local-ai-agents/README.md).
> Naudokite jį, kad padėtumėte besimokančiajam sukurti agentą, kuris samprotauja, iškviečia įrankius ir ieško
> dokumentacijoje vien savo kompiuteryje — be debesijos išvadų. Kiekvieną
> rekomendaciją pagrįskite pamokos turiniu ir vykdomu bloknotu.

## Aktyvinimo sąlygos

Aktyvuokite šį įgūdį, kai besimokantysis nori:
- Vykdyti agentą **visiškai įrenginyje** dėl privatumo, išlaidų ar galimybės dirbti neprisijungus.
- Pateikti modelį vietoje naudojant **Foundry Local** ir prisijungti per su „OpenAI“ suderinamą galinį punktą.
- Naudoti **„Qwen“ modelį, palaikantį funkcijų iškvietimą,** patikimiems vietiniams įrankių iškvietimams valdyti.
- Pridėti **vietinį RAG** („Chroma“) arba **vietinį MCP serverį**.
- Sukurti **hibridinę** vietinio ir/debesijos maršrutizavimo strategiją.

## Pagrindinis principas

Mažasis kalbos modelis (SLM) dėl privatumo, kainos ir galimybės veikti neprisijungus nusileidžia platesnėmis galimybėmis. Geriausia
strategija: **leiskite SLM koordinuoti darbą, o sunkų darbą patikėkite įrankiams.** Modeliui
nereikia *išmanyti* kodo bazės — jam reikia žinoti, kada iškviesti
`read_file` ir `search_docs`. Taip išnaudojamos SLM stiprybės: ribotos apimties sprendimai (ribotos apimties
pavyzdžiui, įrankio pasirinkimas,) ir išvengiama jo silpnybių: (plačių žinių, ilgo kelių žingsnių
samprotavimo.).

## Kodėl pasirinktos būtent šios dalys

- **Foundry Local** teikia **su „OpenAI“ suderinamą HTTP galinį punktą,**, todėl debesijos agento kodą galima perkelti pakeitus tik `base_url` (ir panaudojus vietinį fiktyvų API raktą). Be to, ji automatiškai parenka geriausią įrenginio (CPU/GPU/NPU) .
- **„Qwen“** modeliai išmokyti iškviesti funkcijas ir nuosekliai pateikia tinkamai suformuotus įrankių iškvietimus — būtent tai vietinį *pokalbių* modelį paverčia vietiniu *agentu*.
- **„Chroma“** veikia tame pačiame procese ir saugo vektorius diske, todėl visas RAG procesas (įterpti → išsaugoti → gauti → samprotauti) lieka vietinis.
- **MCP** yra duomenų perdavimo protokolas, o ne debesijos paslauga: MCP serveris gali veikti vietoje per `stdio`.

## Pagrindiniai sąrankos reikalavimai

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

~8 GB RAM yra realistiškas minimumas; GPU arba/NPU padeda, bet nėra būtinas.

## Svarbiausi šablonai, kuriuos reikia atkurti

Nukreipkite besimokantįjį į bloknotą
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Izoliuoti įrankiai**: kiekvienas failų įrankis nustato kelią ir atmeta visus kelius, esančius už vieno projekto šakninio katalogo ribų — net ir vietoje įrankis veikia su naudotojo teisėmis.
- **Įrankių iškvietimo ciklas**: užregistruokite įrankius pagal „OpenAI“ įrankių schemą, vykdykite prašomus įrankius vietoje, grąžinkite rezultatus ir kartokite, kol bus pateiktas galutinis atsakymas.
- **Vietinis RAG**: įkelkite dokumentus į „Chroma“ kolekciją; `search_docs` grąžina k geriausiai atitinkančių fragmentų.
- **Vietinis MCP**: prisijunkite prie vietinio serverio per `stdio`; apribokite prieigą vieno projekto katalogu ir patikrinkite jo rezultatus.

## Hibridinis maršrutizavimas (vietinis modelis yra vienas iš modelių)

| Situacija | Kur vykdoma |
|-----------|---------------|
| Jautrūs duomenys / neprisijungus | Vietinis SLM |
| Paprasta, ribotos apimties užduotis | Vietinis SLM (nebrangu, greita) |
| Sudėtingas kelių žingsnių samprotavimas su nejautriais duomenimis | Debesijos modelis |
| Debesijos paslaugos sutrikimas | Vietinis SLM (sklandus veikimo pablogėjimas) |

Tai atspindi 16 pamokoje aptartą modelių maršrutizavimo idėją, kai darbo stotis yra vienas
iš maršrutų. Rinkitės sprendimus, kurie, sutrikus veikimui, pereina prie vietinio modelio, kad agento
kokybė suprastėtų, o ne jis visai nustotų veikti.

## Asistento apsaugos priemonės

- Kiekvieną failų/įrankio veiksmą apribokite izoliuotu projekto katalogu.
- Nesiųskite kodo ar duomenų į debesiją, jei besimokančiojo nurodytas tikslas yra privatumas ar darbas/neprisijungus — visas procesas turi vykti vietoje.
- Nustatykite realistiškus lūkesčius dėl SLM kokybės; remkitės įrankiais ir RAG, o ne modelio įsimintomis žiniomis.
- Atkreipkite dėmesį, kad 17 pamokoje nėra **jokio** „Foundry Responses“ galinio punkto, todėl debesijos patikros veiksmas netaikomas — patikrinkite vykdydami bloknotą vietoje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->