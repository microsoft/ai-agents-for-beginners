---
name: local-ai-agents
license: MIT
---
# Vietinių AI agentų kūrimas naudojant Foundry Local ir Qwen

> Papildomas įgūdis [17 pamokai – Vietinių AI agentų kūrimas](../../../17-creating-local-ai-agents/README.md).
> Naudokite jį, kad padėtumėte mokiniui sukurti agentą, kuris mąsto, kviečia įrankius ir ieško
> dokumentacijos visiškai savo mašinoje — be debesijos spėjimo. Kiekvieną
> rekomendaciją pagrįskite pamokos turiniu ir vykdomu užrašu.

## Trigeriai

Aktyvinkite šį įgūdį, kai mokinys nori:
- Vykdyti agentą **visiškai įrenginyje**, siekiant privatumo, kaštų ar neprisijungimo priežasčių.
- Tiekti modelį lokaliai su **Foundry Local** ir prisijungti per su OpenAI suderinamą pabaigos tašką.
- Naudoti **Qwen funkcijų kvietimo** modelį patikimam vietinių įrankių kvietimui.
- Pridėti **vietinį RAG** (Chroma) arba **vietinį MCP serverį**.
- Sukurti **hibridinę** vietinę/debesijos maršrutizacijos strategiją.

## Pagrindinis mentalinis modelis

SLM keičia aprėptį į naudą privatumo, kainos ir neprisijungimo veikimui. Laiminti
strategija: **leisti SLM orkestruoti ir leisti įrankiams atlikti sunkų darbą.** The
modelis *neturi žinoti* kodo bazės — jam reikia žinoti, kada iškviesti
`read_file` ir `search_docs`. Tai atitinka SLM stiprybę (ribotus sprendimus
, tokius kaip įrankių pasirinkimas) ir pašalina jo silpnybę (platus žinių spektras, ilgos daugiapakopės
išvados).

## Kodėl būtent šios dalys

- **Foundry Local** atveria **OpenAI suderinamą HTTP galinį tašką**, taigi debesų agento kodas tereikalauja pakeisti `base_url` (ir naudoti vietinį vietos užimtumo API raktą). Taip pat automatiškai pasirenka geriausią mašinos versiją (CPU/GPU/NPU).
- **Qwen** modeliai yra treniruojami funkcijų iškvietimui ir nuosekliai generuoja gerai suformuotus įrankių kvietimus — būtent tai virtina vietinį *chat* modelį į vietinį *agentą*.
- **Chroma** veikia proceso viduje ir saugo vektorius diske, todėl visas RAG procesas (įterpimas → saugojimas → paieška → išvados) lieka vietinis.
- **MCP** yra transportas, o ne debesų paslauga: MCP serverį galima paleisti vietoje per `stdio`.

## Būtinos nustatymo sąlygos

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

Apie 8 GB RAM yra realus minimumas; GPU/NPU padeda, bet nėra būtinas.

## Pagrindinės modelio atkuriamos schemos

Nurodykite mokiniui užduočių knygutę
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Saugūs įrankiai**: kiekvienas failo įrankis tikrina kelius ir nepriima nieko, kas nėra viename projekto šakniniame kataloge — net vietoje įrankis veikia su naudotojo leidimais.
- **Įrankių kvietimo ciklas**: registruokite įrankius pagal OpenAI įrankių schemą, vykdykite užklausimus vietoje, grąžinkite rezultatus, kartokite, kol gaunama galutinė atsakymas.
- **Vietinis RAG**: įrašykite dokumentus į Chroma kolekciją; `search_docs` grąžina top-k dalių.
- **Vietinis MCP**: prisijunkite prie vietinio serverio per `stdio`; apribokite prieigos sritį projekto katalogui ir patikrinkite jo išvestis.

## Hibridinis maršrutavimas (vietinis kaip viena iš modelių)

| Situacija | Kur vykdoma |
|-----------|---------------|
| Jautrūs duomenys / neprisijungus | Vietinis SLM |
| Paprasta, ribota užduotis | Vietinis SLM (pigus, greitas) |
| Sudėtingas daugiapakopis mąstymas su ne jautriais duomenimis | Debesų modelis |
| Debesų gedimas | Vietinis SLM (sklandus prastėjimas) |

Tai atspindi 16-os pamokos modelių maršrutavimo idėją, kur darbo stotis yra viena
iš maršrutų. Pasirinkite kūrimo sprendimus, kurie nukreipia atgal į vietinį
modelį, kad agentas blogėtų kokybės atžvilgiu, bet nesugestų visiškai.

## Pagalbinės priemonės asistentui

- Laikykite kiekvieną failų/įrankių operaciją apribotą į saugų projekto katalogą.
- Nesisiųskite kodo ar duomenų į debesį, jei mokinio deklaruotas tikslas yra privatumas/neprisijungimas — išlaikykite visą procesą vietinį.
- Nustatykite realistiškus lūkesčius dėl SLM kokybės; pasikliaukite įrankiais ir RAG, o ne modelio atmintimi.
- Atminkite, kad 17-oje pamokoje nėra **Foundry Responses** galinio taško, taigi debesų bandomasis veiksmas netaikomas — patikrinkite paleidę užduočių knygutę vietoje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->