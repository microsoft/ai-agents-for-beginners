# Vietinių DI agentų kūrimas naudojant Microsoft Foundry Local ir Qwen

![Vietinių DI agentų kūrimas](../../../translated_images/lt/lesson-17-thumbnail.f86434c595a408fc.webp)

Ankstesnėje pamokoje agentai buvo *iškelti* į debesį. Šioje pamokoje jie bus *nuleisti* į vieną kompiuterį. Pamokos pabaigoje turėsite veikiantį inžinerinį asistentą, kuris mąsto, iškviečia įrankius, skaito jūsų failus ir ieško dokumentacijoje — **nepadarydamas nė vieno užklausos į debesis.**

Kodėl norėtumėte to? Yra trys pagrindinės priežastys, dažnai pasitaikančios tikrame inžineriniame darbe:

- **Privatumas.** Kodo ir dokumentų niekada neišleidžiama iš kompiuterio. Jokių užklausų, jokių fragmentų, jokių klientų duomenų, kurie būtų perduodami per tinklo ribą.
- **Kaina.** Vietinis spėjimas neturi mokesčio už žodžius. Galite dirbti visą dieną už elektros kainą.
- **Veikimas neprisijungus.** Lėktuve, saugioje patalpoje ar prasto interneto atveju agentas vis tiek veikia.

Tačiau jūs mainote pažangų debesų modelį į **mažą kalbos modelį (SLM)**, kuris veikia jūsų CPU, GPU ar NPU. Ši pamoka skirta kurti agentus, kurie veikia *gerai* tokioje aplinkoje, o ne meluoti, kad tokios ribos nėra.

## Įvadas

Šioje pamokoje aptarsime:

- **Maži kalbos modeliai (SLM)** — kas jie, kur jie veikia gerai, o kur — ne.
- **Microsoft Foundry Local** — paleidimo sistema, kuri parsisiunčia ir teikia modelius įrenginyje per **OpenAI suderinamą API**.
- **Qwen funkcijas iškviečiančius modelius** — SLM modeliai, kurie patikimai generuoja įrankių iškvietimus, leidžiančius lokalams būti *agentais* (ne tik pokalbių modeliais).
- **Vietiniai įrankiai, vietinis RAG ir vietinis MCP** — suteikiantys agentui galimybes be debesies.
- **Hibridiniai modeliai** — kada laikyti vietoje, o kada kreiptis į debesį.

## Mokymosi tikslai

Baigę šią pamoką mokėsite:

- Paaiškinti SLM kompromisus ir pasirinkti tinkamus vietinių agentų taikymus.
- Vietoje aptarnauti Qwen modelį su Foundry Local ir prisijungti prie jo per OpenAI suderinamą galinį tašką.
- Sukurti įrankių iškvietimų agentą, veikiančią visiškai ant jūsų darbo stoties.
- Pridėti vietinį RAG prie savo dokumentų naudodami vietinę vektorinių duomenų bazę (Chroma).
- Prisijungti agentą prie vietinio MCP serverio ir apsvarstyti hibridines vietinių/debesų architektūras.

## Priešpriešos

Ši pamoka prielaida, kad esate įvaldę ankstesnes pamokas ir jau:

- Žinote [Įrankių naudojimą](../04-tool-use/README.md) (Pamoka 4) ir [Agentinį RAG](../05-agentic-rag/README.md) (Pamoka 5).
- Žinote [Agentinius protokolus / MCP](../11-agentic-protocols/README.md) (Pamoka 11).
- Suprantate [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pamoka 14).

Taip pat reikės:

- Vystymo darbo stoties. **8 GB RAM yra realus minimumas**; 16 GB+ yra komfortiška. GPU arba NPU padeda, bet nėra būtinas.
- Įdiegti **Microsoft Foundry Local** (žr. žemiau diegimo skyrių).
- Python 3.12+ ir paketus iš repozitorijos [`requirements.txt`](../../../requirements.txt), be to `foundry-local-sdk` (2.x), `openai` ir `chromadb` šiai pamokai.

## Maži kalbos modeliai: tinkamas įrankis vietiniam darbui

Pažangiame debesų modelyje yra keli šimtai milijardų parametrų ir duomenų centras už jo. Mažas kalbos modelis turi kelis milijardus parametrų ir turi tilpti jūsų nešiojamo kompiuterio atmintyje. Šis skirtumas nustato aiškius lūkesčius.

**SLM gerai veikia:**

- Struktūrizuotas, apibrėžtas užduotis — klasifikacija, informacijos išgavimas, žinomo dokumento santrauka.
- **Įrankių iškvietimą** — sprendimą, kurią funkciją iškviesti ir su kokiais argumentais.
- Greitą, pigią ir privati iteraciją su savo duomenimis.

**SLM silpniau veikia:**

- Atvirą, daugiapakopį pagrindimą didelėje konteksto erdvėje.
- Pločios žinios apie pasaulį (jie matė mažiau ir labiau pamiršta).

Todėl laiminti vietinių agentų strategija yra: **leiskite SLM koordinuoti, o įrankiams atlikti sunkų darbą.** Modeliui nereikia *žinoti* jūsų kodo bazės — jis turi žinoti, kada iškviesti `read_file` ir `search_docs`. Tai tiesiogiai atitinka SLM stiprybes.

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

**Microsoft Foundry Local** yra lengvas paleidimo variklis, kuris parsisiunčia, valdo ir aptarnauja modelius visiškai jūsų kompiuteryje. Svarbiausia ypatybė mums yra ta, kad jis atveria **OpenAI suderinamą HTTP galinį tašką** — tai reiškia, kad OpenAI SDK ir Microsoft Agent Framework OpenAI klientas veikia prieš jį, tereikia pakeisti `base_url`. Viskas, ką išmokote apie agentų kūrimą, perkeliama tiesiai; tik galinis taškas persikelia iš debesies į `localhost`.

Foundry Local taip pat automatiškai parenka geriausią modelio versiją jūsų aparatūrai — CPU, CUDA/GPU arba NPU versiją — todėl nereikia rankiniu būdu optimizuoti kiekvienam kompiuteriui.

### Diegimas

Įdiekite Foundry Local (žr. [dokumentaciją](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) savo OS), tada patikrinkite veikimą:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Paleidus paslaugą, turite vietinį, OpenAI suderinamą galinį tašką (dažniausiai `http://localhost:PORT/v1`). Užrašų knyga naudoja `foundry-local-sdk` modelio parsisiuntimui, užkrovimui ir galinio taško paleidimui, tada paima URL iš SDK, tad nereikia hardkoduoti porto.

## Qwen funkcijų iškvietimas: kodėl tai svarbu

Agentas yra agentas tik tada, kai gali iškviesti įrankius. Daugelis SLM gali kalbėtis, bet generuoja nepatikimus, netaisyklingus įrankių iškvietimus. **Qwen** modeliai mokyti funkcijų iškvietimo ir nuosekliai generuoja taisyklingas įrankių iškvietimų struktūras — tai būtent tas dalykas, kuris paverčia vietinį pokalbių modelį į vietinį *agentą*.

Procesas yra mums jau pažįstamas įrankio iškvietimo ciklas, tiesiog vykstantis įrenginyje:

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

## Vietinis RAG

Dokumentacijos paieška yra pagrindinė vietinių agentų nauda. Vietoj to, kad tikėtumėtės, jog SLM įsiminė jūsų sistemos dokumentaciją, jūs įkeliatės dokumentus į **vietinę vektorinę duomenų bazę** ir leidžiate agentui nutraukti atitinkamus fragmentus pagal užklausą.

Naudojame **Chroma** — įtaisytą vektorinę saugyklą, veikiančią proceso viduje be atskiro serverio. Viso proceso grandinė yra visiškai vietinė: vietinis įkėlimo modelis → vietiniai vektoriai → vietinė paieška → vietinis SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Tai tas pats Agentinis RAG šablonas iš 5-os pamokos — vienintelis skirtumas yra tas, kad visi komponentai veikia jūsų kompiuteryje.

## Vietiniai MCP serveriai

[MCP](../11-agentic-protocols/README.md) yra transporto protokolas, o ne debesų paslauga. MCP serveris gali veikti kaip vietinis procesas `stdio`, suteikdamas įrankius agentui per standartinį protokolą. Tai leidžia naudoti vis didėjantį MCP serverių ekosistemą — failų sistemos prieiga, git operacijos, duomenų užklausos — visiškai neprisijungus.

Apsaugos lygis skiriasi nuo debesies, bet nėra niekam nereikalingas: vietinis MCP serveris veikia su jūsų vartotojo teisėmis, todėl ribokite, ką jis gali pasiekti (pvz., vieną projektą, ne visą namų katalogą) ir traktuokite jo rezultatus kaip įėjimus, kuriuos verta patikrinti.

## Hibridiniai debesų ir vietinių modelių projektai

„Vietinis pirmiausia“ nereiškia vien vietinis. Pažengusios sistemos nukreipia užklausas pagal jautrumą ir sudėtingumą:

| Situacija | Kur vykdoma |
| --- | --- |
| Jautrus kodas / duomenys arba neprisijungus | **Vietinis SLM** |
| Paprasta, apibrėžta užduotis | **Vietinis SLM** (pigu, greita) |
| Sudėtingas daugiapakopis pagrindimas jautriems duomenims | **Debesies modelis** |
| Viskas, kai nutrūksta internetas | **Vietinis SLM** (sklandus degradavimas) |

Tai atspindi **modelių nukreipimo** idėją iš 16-os pamokos — tik vienas iš „modelių“ dabar yra jūsų kompiuteris. Tvirta architektūra atsiremia į vietinį modelį, kai debesys nepasiekiami, todėl agentas blogina kokybę, o ne visiškai žlunga.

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

## Praktinė dalis: vietinis inžinerinis asistentas

Atverkite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ir jį atlikite. Sukursite **vietinį inžinerinį asistentą**, kuris veiks visiškai jūsų darbo vietoje ir sugebės:

1. **Iškviesti įrankius** — per Qwen funkcijų iškvietimą per Foundry Local.
2. **Atlikti vietines failų operacijas** — išvardyti ir skaityti failus projekto kataloge.
3. **Analizuoti kodą** — pateikti pagrindines metrikas apie šaltinio failą.
4. **Ieškoti dokumentacijoje** — vietinis RAG per dokumentų aplanką naudojant Chroma.
5. **Naudoti MCP** — prisijungti prie vietinio MCP serverio (su sklandžiu praleidimu, jei serveris nekonfigūruotas).

Niekada nenaudojamas jokios debesis užklausos.

### Apžvalga

Asistentas jungiasi prie Foundry Local per OpenAI suderinamą galinį tašką, todėl agento kodas atrodo beveik identiškas debesų pamokoms — keičiasi tik klientas:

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

Įrankiai yra įprasti Python funkcijos, ribojamos projekto katalogo:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Atkreipkite dėmesį į apsaugos patikrinimą — net ir vietoje įrankis, kuris gali skaityti bet kokius kelius, yra rizika. Užrašų knyga riboja kiekvieną įrankį vienam projektui.

## Žinių patikrinimas

Patikrinkite savo supratimą prieš pradėdami užduotį.

**1. Išvardinkite dvi konkrečias priežastis, kodėl agentas turėtų veikti vietoje, o ne debesyje.**

<details>
<summary>Atsakymas</summary>

Bet kurios dvi: **privatumas** (kodas ir duomenys niekada neišeina iš kompiuterio), **kaina** (nėra mokesčio už žodžius), **veikimas neprisijungus** (veikia be tinklo — lėktuve, saugioje vietoje arba nutrūkus internetui). Teisiniai/atitikčių apribojimai, draudžiantys išsiųsti duomenis iš įrenginio, dažnai lemia privatumo priežastį.
</details>

**2. Kaip siūloma pasidalinti darbą tarp SLM ir jo įrankių vietiniame agente ir kodėl?**

<details>
<summary>Atsakymas</summary>

Leiskite SLM **koordinuoti** (nuspręsti, kurį įrankį iškviesti ir su kokiais argumentais), o leiskite **įrankiams atlikti sunkų darbą** (skaityti failus, ieškoti dokumentų, skaičiuoti rezultatus). SLM yra stiprūs ribotų sprendimų priėmime, kaip įrankių parinkimas, bet silpnesni plačios informacijos apdorojime ir daugiapakopėje logikoje, todėl pasikliovimas įrankiais sustiprina jų privalumus.
</details>

**3. Kas leidžia naudoti debesų agentų kodą su Foundry Local?**

<details>
<summary>Atsakymas</summary>

Foundry Local atveria **OpenAI suderinamą HTTP galinį tašką**. OpenAI SDK ir Agent Framework OpenAI klientas veikia prieš jį pakeitus tik `base_url` (naudojant vietinį API raktą). Viskas kitas agente lieka tas pats.
</details>

**4. Kodėl konkrečiai naudojame Qwen funkcijų iškvietimo modelį, o ne bet kurį SLM?**

<details>
<summary>Atsakymas</summary>

Nes agentas turi generuoti patikimus, taisyklingus **įrankių iškvietimus**. Daugelis SLM gali bendrauti, bet jų įrankių iškvietimai būna klaidingi ar nesutampantys. Qwen modeliai mokyti funkcijų iškvietimo ir visuomet generuoja nuoseklius įrankių iškvietimus, todėl vietinis pokalbių modelis tampa veikianti vietinė agentūra.
</details>

**5. Vietiniame RAG procese kokie komponentai veikia kompiuteryje?**

<details>
<summary>Atsakymas</summary>

Visi: įkėlimo modelis, vektorinė duomenų bazė (Chroma, diske), paieškos žingsnis ir SLM. Dokumentai įkeliami vietoje, saugomi vietoje, randami vietoje ir analizuojami vietinio modelio — joks komponentas nedalyvauja debesyje.
</details>

**6. Vietinis MCP serveris veikia jūsų kompiuteryje. Ar tai automatiškai reiškia, kad jis yra saugus? Kokias atsargumo priemones turėtumėte taikyti?**

<details>
<summary>Atsakymas</summary>

Ne. Vietinis MCP serveris veikia su jūsų vartotojo teisėmis, todėl gali pasiekti viską, ką galite ir jūs. Ribokite jį prie to, ką jam reikia (pvz., vieną projekto katalogą, o ne visą namų katalogą) ir traktuokite jo rezultatą kaip įėjimus, kuriuos verta patikrinti prieš veikiant.
</details>

**7. Apibūdinkite protingą hibridinį nukreipimo taisyklę, kuri apima vietinį modelį.**

<details>
<summary>Atsakymas</summary>

Nukreipkite jautrias ar neprisijungimo užklausas į vietinį SLM; paprastas, ribotas užduotis — į vietinį SLM dėl greičio ir kainos; sudėtingą daugiapakopį pagrindimą su nejautriais duomenimis — į debesų modelį; ir grįžkite prie vietinio SLM, jei debesys nepasiekiami, kad agentas gražiai blogėtų, o ne visiškai žlugtų. Tai yra modelių nukreipimas (16 pamoka), kur vietinis kompiuteris yra vienas iš modelių.
</details>

**8. Koks yra realus minimalus RAM dydis vietiniam agentui paleisti šioje pamokoje, ir ką jums duoda daugiau RAM?**

<details>
<summary>Atsakymas</summary>

Apie **8 GB** yra realus minimumas; 16 GB+ yra patogu. Daugiau RAM leidžia paleisti didesnius, galingesnius modelius ir išlaikyti didesnį kontekstą atmintyje. GPU arba NPU paspartina spėjimą, bet nėra būtini — Foundry Local renkasi CPU versiją, jei nėra akseleratoriaus.
</details>

## Užduotis

Išplėskite vietinį inžinerinį asistentą į **vietinį dokumentacijos peržiūrėtoją** mažam jūsų pasirinktame projekte (galite naudoti kuris nors pamokų katalogas iš šio repozitorija).

Jūsų pateikimas turi:

1. **Indeksuoti tikrą dokumentų/kodo aplanką** į Chromą (bent penki failai).
2. **Pridėkite `find_todos` įrankį**, kuris skenuoja projektą ieškodamas `TODO`/`FIXME` komentarų ir grąžina juos su failo ir eilutės numeriu — išlaikant tą patį terpės patikrinimą kaip ir `read_file`.
3. **Užduokite agentui tris klausimus**, kurie priverstų jį derinti įrankius: vieną gryną RAG klausimą, vieną, kuriam reikia perskaityti konkretų failą, ir vieną, kuriam reikia rasti TODO.
4. **Išmatuokite**: įrašykite kiekvieno iš trijų atsakymų laiką ir užfiksuokite jį markdown ląstelėje. Komentuokite, ar delsos laikas yra priimtinas jūsų numatytam darbo srautui.

Tada parašykite trumpą pastraipą apie tai, **ką perkeltumėte į debesį ir ką paliktumėte vietinėje aplinkoje** šiam peržiūrėtojui ir kodėl. Jūs vertinami pagal tai, ar vietiniai komponentai yra tinkamai sujungti ir ar jūsų hibridinė samprotavimų logika yra pagrįsta — o ne pagal modelio kokybę.

## Santrauka

Šio pamokos metu jūs sukūrėte agentą, kuris visiškai veikia jūsų pačių mašinoje:

- **SLM** keičia apimtį į privatumą, kainą ir darbą be interneto — ir ryškiai pasirodo tada, kai jie **organizuoja įrankius** vietoje to, kad visuomet turėtų visą informaciją.
- **Foundry Local** aptarnauja modelius įrenginyje per **OpenAI suderinamą galinį tašką**, todėl jūsų debesies agento kodą galima perkelti pakeitus vieną eilutę.
- **Qwen funkcijų kvietimo modeliai** leidžia patikimai kviesti vietinius įrankius — o tuo pačiu ir vietinius *agentus*.
- **Vietinis RAG** (Chroma) ir **vietinis MCP** suteikia agentui galimybių neišeinant iš mašinos.
- **Hibridiniai modeliai** leidžia nukreipti pagal jautrumą ir sudėtingumą, naudojant vietinį kaip elegantišką atsarginį variantą.

Tai užbaigia diegimo etapą: 16-oje pamokoje agentai buvo išplėsti į Microsoft Foundry platformą, o šioje pamokoje jie buvo sumažinti iki vienos darbo stoties. Kita pamoka skirta saugiam diegtiems agentams palaikyti.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentacija</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen funkcijų kvietimo dokumentacija</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Modelio konteksto protokolas (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorinė duomenų bazė</a>

## Ankstesnė pamoka

[Mastelio keitimas diegiant agentus](../16-deploying-scalable-agents/README.md)

## Kita pamoka

[Dirbtinių intelektų agentų saugumas](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->