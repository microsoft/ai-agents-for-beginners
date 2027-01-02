# Vietinių DI agentų kūrimas naudojant Microsoft Foundry Local ir Qwen

![Vietinių DI agentų kūrimas](../../../translated_images/lt/lesson-17-thumbnail.f86434c595a408fc.webp)

Ankstesnėje pamokoje agentus išplėtėme *į* debesį. Šioje pamokoje juos perkeliame *žemyn* į vieną įrenginį. Baigę turėsite veikiantį inžinerinį asistentą, kuris samprotauja, iškviečia įrankius, skaito jūsų failus ir ieško dokumentacijoje — **neatlikdamas nė vienos išvados debesyje.**

Kodėl to norėtumėte? Štai trys priežastys, dažnai pasitaikančios realiame inžineriniame darbe:

- **Privatumas.** Kodas ir dokumentai niekada nepalieka įrenginio. Jokie raginimai, kodo fragmentai ar klientų duomenys neperžengia tinklo ribų.
- **Kaina.** Už vietinį išvadų generavimą nereikia mokėti pagal žetonų skaičių. Galite dirbti visą dieną mokėdami tik už elektrą.
- **Darbas neprisijungus.** Lėktuve, saugioje įstaigoje ar sutrikus paslaugoms agentas vis tiek veikia.

Tačiau už tai tenka iškeisti debesijos pažangiausią modelį į **mažąjį kalbos modelį (SLM)** veikiantį jūsų CPU, GPU arba NPU. Šioje pamokoje mokysimės kurti agentus, kurie *gerai veikia* nepaisant šio apribojimo, o ne apsimesti, kad jo nėra.

## Įvadas

Šioje pamokoje aptarsime:

- **Mažuosius kalbos modelius (SLM)** — kas tai, kur jie geriausiai tinka ir kur ne.
- **Microsoft Foundry Local** — vykdymo aplinką, kuri atsisiunčia ir vietoje įrenginyje aptarnauja modelius per **su OpenAI suderinamą API**.
- **Qwen modelius su funkcijų iškvietimo palaikymu** — SLM, kurie patikimai generuoja įrankių iškvietimus, ir tai leidžia kurti vietinius *agentus* (o ne vien vietinius pokalbių robotus) .
- **Vietinius įrankius, vietinį RAG ir vietinį MCP** — kad agentas galėtų veikti be debesijos.
- **Hibridinius šablonus** — kada viską laikyti vietoje, o kada naudotis debesija.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Paaiškinti SLM privalumus ir trūkumus bei pasirinkti tinkamus vietinių agentų naudojimo atvejus.
- Vietoje pateikti Qwen modelį naudojant Foundry Local ir prie jo prisijungti per su OpenAI suderinamą galinį tašką.
- Sukurti įrankius iškviečiantį agentą, kuris veikia tik jūsų darbo stotyje.
- Pridėti vietinį RAG pagal savo dokumentus, naudojant vietinę vektorių duomenų bazę (Chroma).
- Prijungti agentą prie vietinio MCP serverio ir aptarti hibridinius vietinius/debesijos sprendimus.

## Būtinos žinios

Daroma prielaida, kad jau baigėte ankstesnes pamokas ir gerai išmanote:

- [Įrankių naudojimą](../04-tool-use/README.md) (4 pamoka) ir [Agentinį RAG](../05-agentic-rag/README.md) (5 pamoka).
- [Agentinius protokolus / MCP](../11-agentic-protocols/README.md) (11 pamoka).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14 pamoka).

Taip pat reikės:

- Kūrėjo darbo stoties. **Realistiškas minimumas yra 8 GB RAM**; 16 GB ar daugiau užtikrina patogų darbą. GPU arba NPU padeda, bet nėra būtinas.
- **Microsoft Foundry Local** įdiegto (žr. toliau pateiktą sąrankos skyrių).
- Python 3.12+ ir saugykloje nurodytų paketų [`requirements.txt`](../../../requirements.txt), taip pat `foundry-local-sdk` (2.x), `openai`ir `chromadb` šiai pamokai.

## Mažieji kalbos modeliai: tinkamas pasirinkimas vietinėms užduotims

Pažangiausias debesijos modelis turi šimtus milijardų parametrų ir veikia duomenų centre. SLM turi kelis milijardus parametrų ir turi tilpti į jūsų nešiojamojo kompiuterio RAM. Šis skirtumas lemia aiškius lūkesčius.

**SLM tinka:**

- Struktūruotoms, aiškiai apibrėžtoms užduotims — klasifikavimui, išgavimui, žinomo dokumento apibendrinimui.
- **Įrankių iškvietimui** — sprendimui, kurią funkciją iškviesti ir kokius argumentus jai perduoti.
- Greitam, nebrangiam ir privačiam darbui su savo duomenimis.

**SLM prasčiau tinka:**

- Atviram, kelių etapų samprotavimui didelės apimties kontekste.
- Plačioms pasaulio žinioms (jie matė mažiau ir daugiau pamiršta).

Todėl vietinių agentų kūrimo strategija yra tokia: **leiskite SLM koordinuoti darbą, o sudėtingą darbą patikėkite įrankiams.** Modeliui nereikia *išmanyti* jūsų kodų bazės — jam reikia žinoti, kada iškviesti `read_file` ir `search_docs`. Tai tiesiogiai išnaudoja SLM stipriąsias puses.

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

**Microsoft Foundry Local** yra lengva vykdymo aplinka, kuri atsisiunčia, tvarko ir pateikia modelius tik jūsų įrenginyje. Mums svarbiausia jos savybė yra ta, kad ji pateikia **su OpenAI suderinamą HTTP galinį tašką** — tai reiškia, kad OpenAI SDK ir Microsoft Agent Framework OpenAI klientas veikia su ja pakeitus tik `base_url`. Viskas, ko išmokote kurdami agentus, pritaikoma tiesiogiai; pasikeičia tik galinis taškas — vietoj debesijos jis nukreipiamas į `localhost`.

Be to, Foundry Local automatiškai parenka jūsų aparatinei įrangai tinkamiausią modelio versiją — CPU, CUDA/GPU arba NPU — todėl nereikia kiekvieno įrenginio optimizuoti rankiniu būdu.

### Sąranka

Įdiekite Foundry Local (žr. [dokumentaciją](https://learn.microsoft.com/azure/foundry-local/get-started) savo operacinei sistemai), tada patikrinkite, ar viskas veikia:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Paleidus paslaugą, turėsite vietinį, su OpenAI suderinamą galinį tašką (paprastai `http://localhost:PORT/v1`). Užrašinėje naudojama `foundry-local-sdk` modeliui atsisiųsti ir įkelti bei pačiam galiniam taškui paleisti, o tada iš SDK nuskaitomas URL, todėl prievado nereikia įrašyti į kodą.

## Qwen funkcijų iškvietimas: kodėl tai svarbu

Agentas yra agentas tik tada, jei gali iškviesti įrankius. Daugelis SLM gali kalbėtis, bet nepatikimai generuoja netaisyklingus įrankių iškvietimus. **Qwen** modeliai mokomi iškviesti funkcijas ir nuosekliai generuoja taisyklingas įrankių iškvietimų struktūras — būtent tai vietinį pokalbių modelį paverčia vietiniu *agentu*.

Darbo eiga yra įprastas įrankių iškvietimo ciklas, kurį jau žinote, tik viskas vyksta įrenginyje:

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

Dokumentacijos paieška — sritis, kurioje vietiniai agentai ypač praverčia. Užuot tikėjęsi, kad SLM įsiminė jūsų karkaso dokumentaciją, įterpkite ją į **vietinę vektorių duomenų bazę** ir leiskite agentui prireikus gauti aktualias ištraukas.

Naudojame **Chroma**, — įterptinę vektorių saugyklą, kuri veikia tame pačiame procese ir kurios nereikia administruoti serveryje. Visas procesas vyksta vietoje: vietinis įterpinių modelis → vietiniai vektoriai → vietinė paieška → vietinis SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Tai tas pats agentinio RAG šablonas iš 5 pamokos — pasikeitė tik tai, kad visi komponentai veikia jūsų įrenginyje.

## Vietiniai MCP serveriai

[MCP](../11-agentic-protocols/README.md) yra transporto protokolas, o ne debesijos paslauga. MCP serveris gali veikti kaip vietinis procesas `stdio`, pateikdamas įrankius jūsų agentui per standartinį protokolą. Taip galite visiškai neprisijungę naudotis vis gausėjančia MCP serverių ekosistema — prieiga prie failų sistemos, git operacijos, duomenų bazių užklausos.

Saugumo principai skiriasi nuo taikomų debesijoje, tačiau jų vis tiek reikia: vietinis MCP serveris veikia su jūsų naudotojo teisėmis, todėl apribokite, ką jis gali pasiekti (— pavyzdžiui, projekto katalogą, o ne visą namų aplanką) ir tikrinkite jo rezultatus prieš juos naudodami.

## Hibridiniai debesijos ir vietiniai šablonai

Vietinis prioritetas nereiškia, kad viskas turi vykti tik vietoje. Brandžios sistemos parenka vykdymo vietą pagal duomenų jautrumą ir užduoties sudėtingumą:

| Situacija | Kur vykdoma |
| --- | --- |
| Jautrus kodas / duomenys arba darbas neprisijungus | **Vietinis SLM** |
| Paprasta, aiškiai apibrėžta užduotis | **Vietinis SLM** (nebrangu, greita) |
| Sudėtingas kelių etapų samprotavimas su nejautriais duomenimis | **Debesijos modelis** |
| Viskas sutrikimo metu | **Vietinis SLM** (tolygus funkcionalumo sumažėjimas) |

Tai atspindi **modelių parinkimo** principą iš 16 pamokos — tik dabar vienas iš „modelių“ yra jūsų pačių įrenginys. Patikima sistema persijungia prie vietinio modelio, kai debesija nepasiekiama, todėl agento kokybė suprastėja, o ne jis visiškai nustoja veikti.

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

## Praktinis darbas: vietinis inžinerinis asistentas

Atverkite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ir atlikite užduotis. Sukursite **vietinį inžinerinį asistentą** kuris veikia tik jūsų darbo stotyje ir gali:

1. **Iškviesti įrankius** — naudodamas Qwen funkcijų iškvietimą per Foundry Local.
2. **Atlikti vietines failų operacijas** — išvardyti ir skaityti projekto katalogo failus.
3. **Analizuoti kodą** — pateikti pagrindinę šaltinio failo metriką.
4. **Ieškoti dokumentacijoje** — atlikti vietinį RAG su Chroma dokumentų aplanke.
5. **Naudoti MCP** — prisijungti prie vietinio MCP serverio (ir sklandžiai praleisti šį veiksmą, jei serveris nesukonfigūruotas).

Jokia išvada debesyje nebus generuojama.

### Peržiūra

Asistentas prisijungia prie Foundry Local per su OpenAI suderinamą galinį tašką, todėl agento kodas beveik nesiskiria nuo naudoto debesijos pamokose — keičiasi tik klientas:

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

Įrankiai yra įprastos Python funkcijos, apribotos projekto katalogu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Atkreipkite dėmesį į smėlio dėžės patikrą — net ir vietoje bet koks įrankis, skaitantis bet kokius kelius, kelia riziką. Užrašinėje kiekvienas įrankis apribotas vienu projekto šakniniu katalogu.

## Žinių patikrinimas

Prieš pereidami prie užduoties, patikrinkite, ar supratote medžiagą.

**1. Nurodykite dvi konkrečias priežastis, kodėl agentą verta vykdyti vietoje, o ne debesijoje.**

<details>
<summary>Atsakymas</summary>

Tinka bet kurios dvi priežastys: **privatumas** (kodas ir duomenys niekada nepalieka įrenginio), **kaina** (nereikia mokėti už išvadų generavimą pagal žetonų skaičių), ir **galimybė dirbti neprisijungus** (veikia be tinklo — lėktuve, saugioje įstaigoje ar sutrikus paslaugoms). Reikalavimų/laikymasis, kai draudžiama siųsti duomenis už įrenginio ribų, dažnai yra svarbi privatumo priežastis.
</details>

**2. Kaip rekomenduojama paskirstyti darbą tarp SLM ir jo įrankių vietiniame agente ir kodėl?**

<details>
<summary>Atsakymas</summary>

Leiskite SLM **koordinuoti darbą** (nuspręsti, kurį įrankį iškviesti ir kokius argumentus jam perduoti) o **sudėtingą darbą patikėkite įrankiams** (skaityti failus, gauti dokumentus, apskaičiuoti rezultatus). SLM gerai atlieka aiškiai apibrėžtas užduotis, pavyzdžiui, parenka įrankius, bet prasčiau tvarkosi su plačiomis žiniomis ir ilgu kelių etapų samprotavimu, todėl naudojant įrankius išnaudojamos stipriosios modelio pusės.
</details>

**3. Kas leidžia pakartotinai naudoti debesijos agentų kodą su Foundry Local?**

<details>
<summary>Atsakymas</summary>

Foundry Local pateikia **su OpenAI suderinamą HTTP galinį tašką**. . OpenAI SDK ir Agent Framework OpenAI klientas veikia su juo pakeitus tik `base_url` (ir nurodžius vietinį fiktyvų API raktą). Visa kita agento kode lieka taip pat.
</details>

**4. Kodėl naudojame būtent Qwen modelį su funkcijų iškvietimo palaikymu, o ne bet kurį SLM?**

<details>
<summary>Atsakymas</summary>

Nes agentas turi patikimai generuoti taisyklingus **įrankių iškvietimus**. . Daugelis SLM gali kalbėtis, bet generuoja netaisyklingas arba nenuoseklias įrankių iškvietimų struktūras. Qwen modeliai mokomi iškviesti funkcijas ir nuosekliai generuoja įrankių iškvietimus — tai vietinį pokalbių modelį paverčia veikiančiu vietiniu agentu.
</details>

**5. Kurie vietinio RAG proceso komponentai veikia įrenginyje?**

<details>
<summary>Atsakymas</summary>

Visi: įterpinių modelis, vektorių duomenų bazė (Chroma diske), paieškos etapas ir SLM. Dokumentai įterpiniais paverčiami vietoje, saugomi vietoje, gaunami vietoje, o juos apdoroja vietinis modelis — nė vienas komponentas nesinaudoja debesija.
</details>

**6. Vietinis MCP serveris veikia jūsų įrenginyje. Ar dėl to jis automatiškai saugus? Kokių atsargumo priemonių vis tiek reikėtų imtis?**

<details>
<summary>Atsakymas</summary>

Ne. Vietinis MCP serveris veikia su jūsų naudotojo teisėmis, todėl gali pasiekti viską, ką galite pasiekti jūs. Apribokite jo prieigą tik tuo, ko jam reikia (pavyzdžiui, vienu projekto katalogu, o ne visu namų aplanku) ir prieš imdamiesi veiksmų patikrinkite jo rezultatus.
</details>

**7. Apibūdinkite tinkamą hibridinio maršrutizavimo taisyklę, į kurią įtrauktas vietinis modelis.**

<details>
<summary>Atsakymas</summary>

Jautrias užklausas arba užklausas, kai nėra interneto, nukreipkite vietiniam SLM; paprastas ir aiškiai apibrėžtas užduotis taip pat nukreipkite vietiniam SLM, kad jos būtų atliekamos greitai ir nebrangiai; sudėtingą kelių etapų samprotavimą su nejautriais duomenimis patikėkite debesijos modeliui; o jei debesija nepasiekiama, grįžkite prie vietinio SLM, kad agento kokybė suprastėtų, bet jis nenustotų veikti. Tai modelių parinkimas (16 pamoka) — vietinis įrenginys naudojamas kaip vienas iš modelių.
</details>

**8. Kiek RAM realistiškai reikia norint paleisti šios pamokos vietinį agentą ir ką suteikia didesnis RAM kiekis?**

<details>
<summary>Atsakymas</summary>

Apie **8 GB** yra realistiškas minimumas; 16 GB ar daugiau užtikrina patogų darbą. Didesnis RAM kiekis leidžia paleisti didesnius ir pajėgesnius modelius bei išlaikyti atmintyje daugiau konteksto. GPU arba NPU paspartina išvadų generavimą, bet nėra būtinas — jei spartintuvo nėra, Foundry Local parenka CPU versiją.
</details>

## Užduotis

Išplėskite vietinį inžinerinį asistentą ir paverskite jį **vietiniu dokumentacijos peržiūros įrankiu** nedideliam jūsų pasirinktam projektui (jei norite, pasirinkite vieną iš šios saugyklos pamokų aplankų).

Jūsų darbe turi būti:

1. **Indeksuotas tikras dokumentacijos/kodo aplankas** į Chroma (bent penki failai).
2. **Pridėkite `find_todos` įrankį** kuris projekte ieško `TODO`/`FIXME` komentarų ir pateikia juos kartu su failo pavadinimu ir eilutės numeriu, taikydamas tą pačią smėlio dėžės patikrą kaip `read_file`.
3. **Užduokite agentui tris klausimus** kurie priverstų jį derinti įrankius: vieną grynai RAG klausimą, vieną, į kurį atsakant reikia perskaityti konkretų failą, ir vieną, kuriam reikia rasti TODO įrašus.
4. **Išmatuokite**: kiekvieno iš trijų atsakymų trukmę ir užrašykite ją Markdown langelyje. Pakomentuokite, ar delsa priimtina jūsų numatytai darbo eigai.

Tada parašykite trumpą pastraipą apie **ką perkeltumėte į debesiją, o ką paliktumėte vietoje** šiam vertintojui ir kodėl. Būsite vertinami pagal tai, ar vietiniai komponentai tinkamai sujungti ir ar jūsų hibridinis samprotavimas pagrįstas, o ne pagal modelio kokybę.

## Santrauka

Šioje pamokoje sukūrėte agentą, kuris veikia tik jūsų kompiuteryje:

- **Mažieji kalbos modeliai** suteikia mažesnę aprėptį mainais į privatumą, mažesnes sąnaudas ir galimybę veikti neprisijungus, o ypač gerai pasirodo, kai jie **orkestruoja įrankius** užuot patys turėję visas žinias.
- **Foundry Local** teikia modelius įrenginyje per **su OpenAI suderinamą galinį punktą**, todėl jūsų debesijos agento kodą galima perkelti pakeitus vos vieną eilutę.
- **Qwen modeliai su funkcijų iškvietimo palaikymu** leidžia patikimai iškviesti įrankius vietoje, todėl tampa įmanomi ir vietiniai *agentai* .
- **Vietinis RAG** (Chroma) ir **vietinis MCP** suteikia agentui galimybių, neišeinant iš įrenginio.
- **Hibridiniai šablonai** leidžia parinkti vykdymo aplinką pagal jautrumą ir sudėtingumą, o vietinę aplinką naudoti kaip sklandų atsarginį variantą.

Taip užbaigiama diegimo tema: 16-oje pamokoje agentai buvo išplėsti naudojant Microsoft Foundry, o šioje pamokoje jie perkelti į vieną darbo stotį. Kitoje pamokoje nagrinėsime įdiegtų agentų saugumo užtikrinimą.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentacija</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen funkcijų iškvietimo dokumentacija</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektorinė duomenų bazė</a>

## Ankstesnė pamoka

[Keičiamo mastelio agentų diegimas](../16-deploying-scalable-agents/README.md)

## Kita pamoka

[DI agentų apsauga](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->