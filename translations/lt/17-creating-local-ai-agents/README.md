# Vietinių DI agentų kūrimas naudojant „Microsoft Foundry Local“ ir „Qwen“

![Vietinių DI agentų kūrimas](../../../translated_images/lt/lesson-17-thumbnail.f86434c595a408fc.webp)

Ankstesnėje pamokoje agentus išplėtėme *į viršų* — į debesiją. Šioje perkeliame juos *žemyn* — į vieną įrenginį. Baigę turėsite veikiantį inžinerijos asistentą, kuris samprotauja, iškviečia įrankius, skaito jūsų failus ir ieško dokumentacijoje — **neišsiųsdamas nė vienos išvadų generavimo užklausos į debesiją.**

Kodėl to norėtumėte? Trys priežastys, nuolat pasitaikančios tikrame inžineriniame darbe:

- **Privatumas.** Kodas ir dokumentai niekada nepalieka įrenginio. Jokia užklausa, kodo fragmentas ar kliento duomenys neperžengia tinklo ribos.
- **Kaina.** Už vietinį išvadų generavimą nereikia mokėti už kiekvieną žetoną. Galite visą dieną kartoti veiksmus ir mokėti tik už elektrą.
- **Darbas neprisijungus.** Lėktuve, saugioje įstaigoje ar sutrikus paslaugos veikimui agentas vis tiek veikia.

Tačiau vietoj pažangaus debesijos modelio naudosite **mažąjį kalbos modelį (SLM)**, veikiantį jūsų procesoriuje, vaizdo plokštėje arba neuroniniame procesoriuje. Šioje pamokoje aptarsime, kaip kurti agentus, kurie, paisydami šio apribojimo, veikia *gerai*, o ne apsimeta, kad jo nėra.

## Įvadas

Šioje pamokoje aptarsime:

- **Mažuosius kalbos modelius (SLM)** — kas jie yra, kur jie puikiai tinka, o kur ne.
- **„Microsoft Foundry Local“** — vykdymo aplinką, kuri atsisiunčia ir įrenginyje pateikia modelius per **su „OpenAI“ suderinamą API**.
- **„Qwen“ modelius su funkcijų iškvietimo funkcija** — SLM, kurie patikimai generuoja įrankių iškvietimus, todėl galima kurti vietinius *agentus* (ne vien vietinius pokalbių robotus).
- **Vietinius įrankius, vietinę RAG ir vietinį MCP** — suteikiame agentui galimybių be debesijos.
- **Hibridinius šablonus** — kada viską vykdyti vietoje ir kada kreiptis į debesiją.

## Mokymosi tikslai

Baigę šią pamoką, mokėsite:

- Paaiškinti SLM kompromisus ir parinkti tinkamus vietinių agentų panaudojimo atvejus.
- Vietoje pateikti „Qwen“ modelį naudojant „Foundry Local“ ir prisijungti prie jo per su „OpenAI“ suderinamą galinį punktą.
- Sukurti įrankius iškviečiantį agentą, kuris veikia tik jūsų darbo stotyje.
- Pridėti vietinę RAG savo dokumentams, naudojant vietinę vektorių duomenų bazę („Chroma“).
- Prijungti agentą prie vietinio MCP serverio ir įvertinti hibridines vietines bei debesijos architektūras.

## Būtinosios sąlygos

Laikoma, kad esate baigę ankstesnes pamokas ir mokate naudotis:

- [Įrankių naudojimas](../04-tool-use/README.md) (4 pamoka) ir [Agentinė RAG](../05-agentic-rag/README.md) (5 pamoka).
- [Agentų protokolai / MCP](../11-agentic-protocols/README.md) (11 pamoka).
- [„Microsoft Agent Framework“](../14-microsoft-agent-framework/README.md) (14 pamoka).

Taip pat reikės:

- Kūrėjo darbo stoties. **Reali minimali riba yra 8 GB RAM**; turint 16 GB ar daugiau dirbti patogu. Vaizdo plokštė arba neuroninis procesorius padeda, bet nėra būtini.
- Įdiegtos **„Microsoft Foundry Local“** (žr. toliau pateiktą sąrankos skyrių).
- „Python 3.12“ ar naujesnės versijos ir saugyklos [`requirements.txt`](../../../requirements.txt) paketų, taip pat šiai pamokai skirtų `foundry-local-sdk` (2.x), `openai` ir `chromadb`.

## Mažieji kalbos modeliai: tinkamas įrankis vietiniam darbui

Pažangus debesijos modelis turi šimtus milijardų parametrų ir veikia duomenų centre. SLM turi kelis milijardus parametrų ir turi tilpti į jūsų nešiojamojo kompiuterio RAM. Dėl šio skirtumo reikia turėti aiškių lūkesčių.

**SLM puikiai tinka:**

- Struktūruotoms, aiškiai apibrėžtoms užduotims — klasifikavimui, ištraukimui, žinomo dokumento santraukos sudarymui.
- **Įrankių iškvietimui** — nuspręsti, kurią funkciją iškviesti ir kokius argumentus perduoti.
- Greitam, nebrangiam ir privačiam darbui su jūsų duomenimis.

**SLM prasčiau sekasi:**

- Atvirai apibrėžtoms, kelių žingsnių samprotavimo užduotims su dideliu kontekstu.
- Plačioms bendrosioms žinioms (jie yra matę mažiau ir daugiau pamiršta).

Todėl sėkmingiausias vietinių agentų kūrimo būdas yra toks: **tegu SLM koordinuoja darbą, o sunkius darbus atlieka įrankiai.** Modeliui nebūtina *žinoti* jūsų kodų bazės — jam reikia žinoti, kada iškviesti `read_file` ir `search_docs`. Tai tiesiogiai atitinka SLM stipriąsias puses.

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

## „Microsoft Foundry Local“

**„Microsoft Foundry Local“** yra lengva vykdymo aplinka, kuri atsisiunčia, tvarko ir pateikia modelius tik jūsų įrenginyje. Mums svarbiausia jos funkcija yra **su „OpenAI“ suderinamas HTTP galinis punktas** — tai reiškia, kad „OpenAI“ SDK ir „Microsoft Agent Framework“ „OpenAI“ klientas veikia su ja pakeitus tik `base_url`. Visa tai, ką išmokote apie agentų kūrimą, galima tiesiogiai pritaikyti; keičiasi tik galinis punktas — iš debesijos į `localhost`.

„Foundry Local“ taip pat automatiškai parenka jūsų aparatinei įrangai tinkamiausią modelio versiją — procesoriaus, „CUDA“ / vaizdo plokštės arba neuroninio procesoriaus versiją — todėl nereikia rankiniu būdu optimizuoti kiekvieno įrenginio.

### Sąranka

Įdiekite „Foundry Local“ (savo OS skirtą versiją rasite [dokumentacijoje](https://learn.microsoft.com/azure/foundry-local/get-started)), tada patikrinkite, ar ji veikia:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Paleidus paslaugą, turėsite vietinį su „OpenAI“ suderinamą galinį punktą (paprastai `http://localhost:PORT/v1`). Užrašinė naudoja `foundry-local-sdk` modeliui atsisiųsti ir įkelti bei pačiam galiniam punktui paleisti, o tada SDK nuskaito URL, todėl nereikia nurodyti prievado tiesiogiai.

## „Qwen“ funkcijų iškvietimas: kodėl tai svarbu

Agentas yra agentas tik tada, jei gali iškviesti įrankius. Daugelis SLM gali kalbėtis, bet nepatikimai generuoja netaisyklingus įrankių iškvietimus. **„Qwen“** modeliai mokomi iškviesti funkcijas ir nuosekliai pateikia taisyklingas įrankių iškvietimo struktūras — būtent tai vietinį pokalbių modelį paverčia vietiniu *agentu*.

Veiksmų eiga tokia pati, kaip jau žinote iš įrankių iškvietimo ciklo, tik šįkart viskas vyksta įrenginyje:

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

## Vietinė RAG

Dokumentacijos paieška yra ta sritis, kurioje vietiniai agentai labiausiai pasiteisina. Užuot tikėjęsi, kad SLM įsiminė jūsų sistemos dokumentaciją, įterpiame ją į **vietinę vektorių duomenų bazę** ir leidžiame agentui prireikus gauti aktualias ištraukas.

Naudojame **„Chroma“** — įterptąją vektorių saugyklą, kuri veikia tame pačiame procese ir kurios nereikia tvarkyti kaip serverio. Visas procesas vyksta vietoje: vietinis įterpinių modelis → vietiniai vektoriai → vietinė paieška → vietinis SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Tai tas pats agentinės RAG šablonas iš 5 pamokos — pasikeitė tik tai, kad visi komponentai veikia jūsų įrenginyje.

## Vietiniai MCP serveriai

[MCP](../11-agentic-protocols/README.md) yra perdavimo protokolas, o ne debesijos paslauga. MCP serveris gali veikti kaip vietinis procesas naudojant `stdio`, ir teikti įrankius agentui per standartinį protokolą. Taip galite visiškai neprisijungę naudotis augančia MCP serverių ekosistema — prieiga prie failų sistemos, „git“ operacijos, duomenų bazių užklausos.

Saugumo padėtis skiriasi nuo debesijos, tačiau saugumas vis tiek svarbus: vietinis MCP serveris veikia su jūsų naudotojo teisėmis, todėl apribokite, ką jis gali pasiekti (projekto katalogą, o ne visą namų aplanką), ir laikykite jo išvestis įvestimis, kurias reikia patikrinti.

## Hibridinio darbo debesijoje ir vietoje šablonai

Vietinio vykdymo prioritetas nereiškia, kad viskas turi vykti tik vietoje. Brandžios sistemos parenka vykdymo vietą pagal duomenų jautrumą ir užduoties sudėtingumą:

| Situacija | Kur vykdoma |
| --- | --- |
| Jautrus kodas / duomenys arba darbas neprisijungus | **Vietinis SLM** |
| Paprasta, aiškiai apibrėžta užduotis | **Vietinis SLM** (nebrangu, greita) |
| Sudėtingas kelių žingsnių samprotavimas su nejautriais duomenimis | **Debesijos modelis** |
| Viskas sutrikus paslaugos veikimui | **Vietinis SLM** (sklandus veikimo degradavimas) |

Tai atkartoja **modelių maršrutizavimo** idėją iš 16 pamokos — tik vienas iš „modelių“ dabar yra jūsų įrenginys. Patikimas dizainas, kai debesija nepasiekiama, persijungia į vietinį vykdymą, todėl agento kokybė suprastėja, užuot jam visiškai nustojus veikti.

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

## Praktinis laboratorinis darbas: vietinis inžinerijos asistentas

Atverkite [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ir atlikite užduotis. Sukursite **vietinį inžinerijos asistentą**, kuris veikia tik jūsų darbo stotyje ir gali:

1. **Iškviesti įrankius** — naudodamas „Qwen“ funkcijų iškvietimą per „Foundry Local“.
2. **Atlikti vietines failų operacijas** — išvardyti projekto katalogo failus ir juos skaityti.
3. **Analizuoti kodą** — pateikti pagrindinius šaltinio failo rodiklius.
4. **Ieškoti dokumentacijoje** — atlikti vietinę RAG paiešką dokumentų aplanke naudojant „Chroma“.
5. **Naudoti MCP** — prisijungti prie vietinio MCP serverio (jei jis nesukonfigūruotas, saugiai praleisti šį veiksmą).

Nė viename etape nenaudojamas išvadų generavimas debesijoje.

### Apžvalga

Asistentas prisijungia prie „Foundry Local“ per su „OpenAI“ suderinamą galinį punktą, todėl agento kodas beveik nesiskiria nuo pamokų apie debesiją — keičiasi tik klientas:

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

Įrankiai yra įprastos „Python“ funkcijos, apribotos projekto katalogu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Atkreipkite dėmesį į smėlio dėžės patikrą — net ir vietoje įrankis, galintis skaityti bet kokius kelius, kelia riziką. Užrašinėje kiekvieno įrankio prieiga apribota vienu projekto šakniniu katalogu.

## Žinių patikrinimas

Prieš pereidami prie užduoties patikrinkite, ar supratote medžiagą.

**1. Nurodykite dvi konkrečias priežastis, kodėl agentą verta vykdyti vietoje, o ne debesijoje.**

<details>
<summary>Atsakymas</summary>

Bet kurios dvi iš šių: **privatumas** (kodas ir duomenys niekada nepalieka įrenginio), **kaina** (nereikia mokėti už kiekvieną išvadų generavimo žetoną) ir **galimybė dirbti neprisijungus** (veikia be tinklo — lėktuve, saugioje įstaigoje ar sutrikus paslaugos veikimui). Dažna privatumo priežastis yra teisės aktų ar atitikties reikalavimai, draudžiantys siųsti duomenis už įrenginio ribų.
</details>

**2. Kaip vietiniame agente rekomenduojama paskirstyti darbą tarp SLM ir jo įrankių ir kodėl?**

<details>
<summary>Atsakymas</summary>

Tegul SLM **koordinuoja** darbą (nusprendžia, kurį įrankį iškviesti ir kokius argumentus perduoti), o **įrankiai atlieka sunkius darbus** (skaito failus, gauna dokumentus, apskaičiuoja rezultatus). SLM gerai atlieka aiškiai apibrėžtas užduotis, pavyzdžiui, parenka įrankius, bet prasčiau sekasi bendrųjų žinių ir ilgose kelių žingsnių samprotavimo užduotyse, todėl įrankių naudojimas leidžia išnaudoti jų stipriąsias puses.
</details>

**3. Kas leidžia pakartotinai naudoti debesijos agento kodą su „Foundry Local“?**

<details>
<summary>Atsakymas</summary>

„Foundry Local“ pateikia **su „OpenAI“ suderinamą HTTP galinį punktą**. „OpenAI“ SDK ir „Agent Framework“ „OpenAI“ klientas veikia su juo pakeitus tik `base_url` (ir naudojant vietinį fiktyvų API raktą). Visa kita agento kodo dalis lieka tokia pati.
</details>

**4. Kodėl naudojame būtent „Qwen“ modelį su funkcijų iškvietimo funkcija, o ne bet kurį SLM?**

<details>
<summary>Atsakymas</summary>

Nes agentas turi patikimai generuoti taisyklingus **įrankių iškvietimus**. Daugelis SLM gali kalbėtis, bet generuoja netaisyklingas arba nenuoseklias įrankių iškvietimo struktūras. „Qwen“ modeliai mokomi iškviesti funkcijas ir nuosekliai generuoja įrankių iškvietimus — būtent tai vietinį pokalbių modelį paverčia veikiančiu vietiniu agentu.
</details>

**5. Kurie komponentai vietinėje RAG grandinėje veikia įrenginyje?**

<details>
<summary>Atsakymas</summary>

Visi: įterpinių modelis, vektorių duomenų bazė („Chroma“, diske), paieškos veiksmas ir SLM. Dokumentai įterpiami vietoje, saugomi vietoje, gaunami vietoje, o vietinis modelis juos analizuoja — nė vienas komponentas nesiekia debesijos.
</details>

**6. Vietinis MCP serveris veikia jūsų įrenginyje. Ar tai reiškia, kad jis automatiškai saugus? Kokių atsargumo priemonių vis tiek turėtumėte imtis?**

<details>
<summary>Atsakymas</summary>

Ne. Vietinis MCP serveris veikia su jūsų naudotojo teisėmis, todėl gali pasiekti viską, ką galite pasiekti jūs. Apribokite jo prieigą iki to, ko jam reikia (pavyzdžiui, vieno projekto katalogo, o ne viso namų aplanko), ir prieš imdamiesi veiksmų patikrinkite jo išvestis.
</details>

**7. Aprašykite tinkamą hibridinio maršrutizavimo taisyklę, kurioje naudojamas vietinis modelis.**

<details>
<summary>Atsakymas</summary>

Jautrias užklausas arba užklausas, pateiktas neprisijungus, nukreipkite į vietinį SLM; paprastas, aiškiai apibrėžtas užduotis dėl spartos ir kainos taip pat nukreipkite į vietinį SLM; sudėtingas kelių žingsnių samprotavimo užduotis su nejautriais duomenimis nukreipkite į debesijos modelį; o jei debesija nepasiekiama, grįžkite prie vietinio SLM, kad agentas sklandžiai veiktų prasčiau, o ne nustotų veikti. Tai modelių maršrutizavimas (16 pamoka), kuriame vienas iš modelių yra vietinis įrenginys.
</details>

**8. Koks yra realus minimalus RAM kiekis, reikalingas šioje pamokoje aptariamam vietiniam agentui paleisti, ir ką suteikia didesnis RAM kiekis?**

<details>
<summary>Atsakymas</summary>

Reali minimali riba yra apie **8 GB**; turint 16 GB ar daugiau dirbti patogu. Didesnis RAM kiekis leidžia paleisti didesnius, pajėgesnius modelius ir atmintyje išlaikyti daugiau konteksto. Vaizdo plokštė arba neuroninis procesorius pagreitina išvadų generavimą, bet nėra būtini — jei nėra spartintuvo, „Foundry Local“ parenka procesoriaus versiją.
</details>

## Užduotis

Išplėskite vietinį inžinerijos asistentą ir paverskite jį **vietiniu dokumentacijos tikrintoju**, skirtu jūsų pasirinktam nedideliam projektui (jei norite, naudokite vieną iš šios saugyklos pamokų aplankų).

Jūsų darbe turi būti:

1. **Indeksuoti tikrą dokumentacijos / kodo aplanką** „Chroma“ duomenų bazėje (bent penkis failus).
2. **Pridėkite `find_todos` įrankį**, kuris ieško projekte `TODO`/`FIXME` komentarų ir pateikia juos su failo pavadinimu bei eilutės numeriu — išlaikydamas tą pačią smėlio dėžės patikrą kaip `read_file`.
3. **Užduokite agentui tris klausimus**, kurie priverstų jį derinti įrankius: vieną grynai RAG klausimą, vieną, kuriam reikia perskaityti konkretų failą, ir vieną, kuriam reikia rasti TODO.
4. **Įvertinkite**: išmatuokite kiekvieno iš trijų atsakymų trukmę ir užrašykite ją „markdown“ langelyje. Pakomentuokite, ar delsa priimtina jūsų numatytai darbo eigai.

Tada parašykite trumpą pastraipą apie tai, **ką šiam peržiūros įrankiui perkeltumėte į debesiją, o ką paliktumėte vietoje**, ir kodėl. Vertinama, ar vietiniai komponentai tinkamai sujungti ir ar jūsų hibridinis samprotavimas pagrįstas — ne modelio kokybė.

## Santrauka

Šioje pamokoje sukūrėte agentą, kuris veikia tik jūsų kompiuteryje:

- **SLM** atsisako plataus pritaikymo, kad užtikrintų privatumą, mažesnes išlaidas ir veikimą neprisijungus prie interneto — jie ypač naudingi, kai **koordinuoja įrankius**, o ne kaupia visas žinias savyje.
- **Foundry Local** teikia modelius įrenginyje per **su „OpenAI“ suderinamą galinį punktą**, todėl jūsų debesijos agento kodą galima perkelti pakeitus vieną eilutę.
- **Qwen modeliai su funkcijų iškvietimo palaikymu** leidžia patikimai iškviesti įrankius vietoje, taigi ir kurti vietinius *agentus*.
- **Vietinis RAG** (Chroma) ir **vietinis MCP** suteikia agentui galimybių, neišeinant iš kompiuterio.
- **Hibridiniai šablonai** leidžia nukreipti užklausas pagal jautrumą ir sudėtingumą, o vietinis variantas gali būti sklandžiai naudojamas kaip atsarginis.

Taip užbaigiamas diegimo ciklas: 16 pamokoje agentų mastelis buvo išplėstas naudojant „Microsoft Foundry“, o šioje pamokoje jie buvo sumažinti iki vienos darbo stoties. Kitoje pamokoje aptarsime, kaip užtikrinti įdiegtų agentų saugumą.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">„Microsoft Foundry Local“ dokumentacija</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">„Microsoft Foundry“ dokumentacija</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">„Microsoft Agent Framework“</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">„Qwen“ funkcijų iškvietimo dokumentacija</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Modelio konteksto protokolas (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">„Chroma“ vektorinė duomenų bazė</a>

## Ankstesnė pamoka

[Mastelio keičiamų agentų diegimas](../16-deploying-scalable-agents/README.md)

## Kita pamoka

[DI agentų saugumo užtikrinimas](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->