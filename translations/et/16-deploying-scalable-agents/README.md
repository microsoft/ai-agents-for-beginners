# Skaleeritavate agentide juurutamine Microsoft Foundrys

![Skaleeritavate agentide juurutamine](../../../translated_images/et/lesson-16-thumbnail.d78cace536bc5d50.webp)

Selle kursuse senises osas olete loonud agente, mis töötavad teie sülearvutis, märkmikus ja mida juhivad `az login` ja käputäis keskkonnamuutujaid. Nii ongi õige õppida. Kuid nii ei tohiks käitada agenti, kellest sõltuvad tuhanded kliendid kell kolm öösel.

See õppetund käsitleb lõhet „minu arvutis see töötab“ ja „tootmiskeskkonnas töötab see töökindlalt ja taskukohaselt“ vahel. Sulgeme selle lõhe, kasutades **Microsoft Foundryt** ja **Microsoft Foundry Agent Service'it**, ning ehitame selleks päris klienditoeagendi, millel on tööriistad, otsing, mälu, hindamine ja seire.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Erinevus **prototüübagendi** ja **juurutatud agendi**, vahel ning miks üleminek puudutab peamiselt kõike, mis on *ümber* mudeli.
- **Agentide juurutusmustrid** — kliendi poolel majutatud, teenuse poolel majutatud (majutatud agendid)ja töövooga juhitud agendid.
- Agendi **elutsükkel** Microsoft Foundrys — loomine, versioonimine, juurutamine, hindamine, jälgimine ja kasutuselt kõrvaldamine.
- **Skaleerimisstrateegiad**: mudelite suunamine, vahemällu salvestamine, samaaegsus ja olekuta disain.
- **Vaadeldavus** OpenTelemetry ja Foundry jälituse abil.
- **Kulude optimeerimine** mudeli valiku, suunamise ja hindamisväravate kaudu.
- **Ettevõttekeskkonna kaalutlused**: juhtimine, inimese heakskiit ja MCP-serverite turvaline käitamine tootmiskeskkonnas.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Valida konkreetse agenditöökoormuse jaoks sobiva juurutusmustrit.
- Juurutada agent Microsoft Foundry Agent Service'i nii, et sellel oleksid versioonid, juhtimine ja vaadeldavus.
- Lisada agendile jälituse mõõteriistad ja ühendada hindamistorustik, mis käivitub enne iga väljalaset.
- Rakendada mudelite suunamist ja vahemällu salvestamist, et hoida latentsus ja kulud skaleerimisel kontrolli all.
- Lisada suure riskiga toimingutele inimese heakskiiduvärav ja integreerida MCP-server tootmiskeskkonnas turvalisel viisil.

## Eeldused

See õppetund eeldab, et olete varasemad õppetunnid läbinud ja tunnete end kindlalt järgmiste teemadega:

- Agentide loomine [Microsoft Agent Frameworkiga](../14-microsoft-agent-framework/README.md) (14. õppetund).
- [Tööriistade kasutamine](../04-tool-use/README.md) (4. õppetund) ja [Agentic RAG](../05-agentic-rag/README.md) (5. õppetund).
- [Agendi mälu](../13-agent-memory/README.md) (13. õppetund) ja [Agentiprotokollid / MCP](../11-agentic-protocols/README.md) (11. õppetund).
- [Vaadeldavus ja hindamine](../10-ai-agents-production/README.md) (10. õppetund) — see õppetund tugineb otseselt sellele.

Vaja läheb ka järgmist:

- Ühte **Azure'i tellimust** ja ühte **Microsoft Foundry projekti** milles on juurutatud vähemalt üks vestlusmudel.
- Azure CLI-d **Azure CLI** sisselogituna projekti kataloogi ja **Foundry Useri** rolliga projektis. Järgige [kursuse seadistamise ja sisselogimise kontrolltoiminguid](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ja hoidlas olevaid pakette [`requirements.txt`](../../../requirements.txt).

Kogu märkmiku jaoks piisab ühest juurutusest ja mälus hoitavatest poliitikaandmetest. Kahe suunamistaseme proovimiseks määrake `AZURE_AI_SMALL_MODEL` ja `AZURE_AI_LARGE_MODEL` sama projekti tegelike juurutusnimedega, näiteks `gpt-6-luna` väiksema taseme jaoks ja `gpt-5-mini` suurema taseme jaoks. Kontrollige enne valimist [Foundry mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Valikulise Azure AI Searchi kasutamiseks sisestage mõlemad: `AZURE_SEARCH_SERVICE_ENDPOINT` ja kirjutuskaitstud päringuvõti asukohas `AZURE_SEARCH_API_KEY`. Olemasolev indeks (`contoso-policies`või `AZURE_SEARCH_INDEX_NAME`) peab sisaldama otsitavat poliitikateksti ja tagastama selle päringuga hangitavas `content` väljas. Märkmik teeb indeksist päringuid; see ei loo ega täida seda.

## Prototüübist tootmiskeskkonda: mis tegelikult muutub

Prototüübagendil ja tootmisagendil on sama põhitsükkel — arutle, kutsu tööriistu, vasta. Muutub kõik, mis seda tsüklit ümbritseb. Mudel moodustab tootmisagendist võib-olla 20%; ülejäänud 80% on töökorralduslik karkass.

| Aspekt | Prototüüp | Tootmiskeskkond |
| --- | --- | --- |
| **Majutus** | Töötab teie märkmikus | Töötab majutatud teenusena, versioonitud ja järk-järgult kasutusele võetuna |
| **Identiteet** | Teie `az login` token | Hallatav identiteet piiratud ulatusega RBAC-iga |
| **Olek** | Mälus, taaskäivitamisel kaob | Välisesse asukohta viidud (vestluste salvestus, mäluteenus) |
| **Tõrge** | Näete virnajälge | Uuesti proovimised, varuvariandid, nurjunud sõnumite järjekord, hoiatused |
| **Kulu** | „See maksab vaid mõne sendi“ | Jälgitakse iga päringu kaupa, suunatakse, salvestatakse vahemällu ja eelarvestatakse |
| **Kvaliteet** | Vaatate tulemuse ise üle | Hinnatakse automaatselt enne iga väljalaset |
| **Usaldus** | Kinnitate iga toimingu ise | Poliitika ja inimese osalus riskantsete toimingute puhul |

Pidage seda tabelit meeles. Iga allolev jaotis vastab ühele selle reale.

## Agentide juurutusmustrid

Kasutate kolme mustrit, sageli kombineeritult.

Enne tootmiskeskkonna käituskeskkonna valimist võrrelge [Microsofti agenditüüpe 02. õppetunni ülevaates](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Valige Foundry prompt-agent, kui piisab mudelist, juhistest ja tööriistadest, või majutatud agent, kui vajate oma raamistikku, olekut, vahevara või mitme agendi orkestreerimist. Microsoft Copiloti käituskeskkonnaga prompt-agent (eelversioon) lisab hallatavad mitmeetapilised faili-, tööriista- ja oskustepõhised toimingud, kuid Microsoft ei soovita seda eelversiooni tootmiskoormuste jaoks. Käituskeskkond on prompt-agendi valik, mitte eraldi agenditüüp.

### 1. Kliendi poolel majutatud agendid

Agendiobjekt paikneb *teie* rakenduse protsessis. Teie kood kutsub mudelipakkujat otse; arutlusahel käivitub teie teenuses. Nii on toiminud kõik eelmised õppetunnid.

- **Kasutage seda, kui** vajate ahela täielikku juhtimist, kohandatud vahevara või põimite agendi olemasolevasse taustateenusesse.
- **Kompromiss**: vastutate ise skaleerimise, oleku ja tõrketaluvuse eest.

### 2. Majutatud agendid (Foundry Agent Service)

Pakkige oma agendikood ja raamistik konteinerisse. Teie kood juhib arutlusahelat ja orkestreerimist; Foundry käitab konteinerit ning pakub lõpp-punkti, identiteeti, skaleerimist ja vaadeldavust. See erineb prompt-agendist, mille puhul juhib Foundry ka orkestreerimist.

- **Kasutage seda, kui** vajate oma raamistikku, olekut, vahevara või mitme agendi orkestreerimist koos Foundry hallatava majutusega.
- **Kompromiss**: hooldate endiselt ise agendi loogikat ja sõltuvusi, kuigi Foundry haldab majutust.

### 3. Agendi töövood

Mitu agenti (ja tööriistad) ühendatakse selgesõnalise juhtvooga graafiks — järjestikused etapid, hargnemised, inimese heakskiidu sõlmed ning püsivad kontrollpunktid, millelt saab peatada ja jätkata. See on Microsoft Agent Frameworki **Workflowsi** võimekus, mida rakendatakse juurutuse ulatuses.

- **Kasutage seda, kui** üks ülesanne hõlmab mitut spetsialiseeritud agenti või nõuab vahepeal heakskiiduetappi.
- **Kompromiss**: rohkem liikuvaid osi; vajab orkestreerimistaseme vaadeldavust.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Agendi elutsükkel Microsoft Foundrys

Agendi juurutamine ei ole ühekordne `push`. See on tsükkel ja näeb välja nagu tarkvara väljalasketsükkel, sest just see see ongi.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Põhiidee, mis pärineb [10. õppetunnist](../10-ai-agents-production/README.md): **võrguühenduseta hindamine on kontrollvärav, mitte järelmõte.** Agendi uus versioon võetakse kasutusele ainult siis, kui see läbib teie hindamislävendid. Veebipõhine vaadeldavus suunab seejärel pärismaailma tõrked tagasi võrguühenduseta testikomplekti. Selline ongi kogu tsükkel.

## Skaleerimisstrateegiad

Agendi skaleerimine erineb olekuta veebiliidese skaleerimisest, sest iga päring võib käivitada mitu kulukat mudeli- ja tööriistakutset. Suurema osa koormusest kannavad neli tehnikat.

**Olekuta päringute töötlemine.** Ärge hoidke protsessi mälus kasutajapõhist olekut. Salvestage vestluslõimed Foundry lõimede salvestusruumi või mäluteenusesse, et iga eksemplar saaks käsitleda iga päringut. Nii saate horisontaalselt skaleerida — lisada eksemplare ilma seansipõhise suunamiseta.

**Mudelite suunamine.** Mitte iga päring ei vaja teie kõige võimekamat (ja kallimat) mudelit. Suunake lihtsad päringud — kavatsuse klassifitseerimine, lühikesed faktivastused — väikesele ja kiirele mudelile ning jätke suur mudel tõeliseks arutluseks. Foundry **Model Router** saab seda teie eest teha, või võite ise luua lihtsa klassifikaatori. Laboris ehitate isetegemise versiooni.

**Vastuste vahemällu salvestamine.** Paljud tugipäringud on peaaegu identsed („kuidas saan parooli lähtestada?“). Salvestage levinud küsimuste vastused vahemällu ja esitage need mudelit üldse kasutamata. Isegi tagasihoidlik tabamismäär vähendab märgatavalt kulusid ja latentsust.

**Samaaegsus ja koormuse piiramine.** Mudelipakkujatel on kiiruspiirangud. Piirake samaaegsust, proovige päringuid eksponentsiaalse viivitusega uuesti ning käsitlege tõrkeid viisakalt (järjekorda pandud vastus „tegeleme sellega“ on parem kui 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Tootmiskeskkonna vaadeldavus

Te ei saa hallata seda, mida te ei näe. Nagu 10. õppetunnis käsitleti, väljastab Microsoft Agent Framework natiivselt **OpenTelemetry** jälitusi — iga mudelikutse, tööriista käivitus ja orkestreerimisetapp muutub lõiguks. Tootmiskeskkonnas ekspordite need lõigud Microsoft Foundrysse (või mis tahes OTel-ühilduvasse taustsüsteemi) et saaksite:

- Jälgida üht kliendikaebust algusest lõpuni kõigi mudeli- ja tööriistakutsete kaudu.
- Jälgida p50- ja/p95-latentsust ning päringupõhist kulu aja jooksul.
- Saada hoiatusi veamäära hüpete ja ebatavaliste kulude kohta enne, kui teie kasutajad (või finantsmeeskond) neid märkavad.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atribuudid, näiteks `customer.tier` ja `routed.model` muudavad jälitusandmete hulga küsimusteks, millele saab vastata („kas ettevõttekliendid suunatakse liiga sageli väikesele mudelile?“).

## Kulude optimeerimine

Tootmisagentide kuludes domineerivad tokenid. Kolm mõjutusvahendit, olulisuse järjekorras:

1. **Valige mudelile sobiv suurus.** Väike mudel, mis läbib hindamisvärava, on peaaegu alati odavam kui suur mudel, mis samuti selle läbib. Kasutage hindamist, et *tõestada* väikese mudeli piisavust, selle asemel et ettevaatusest vaikimisi suurim mudel valida.
2. **Suunake keerukuse järgi.** Nagu eespool — makske suure mudeli hinda ainult nende päringute eest, mis vajavad suure mudeli arutlusvõimet.
3. **Salvestage vastuseid aktiivselt vahemällu.** Kõige odavam mudelikutse on see, mida te ei tee.

Hindamisväravad ja kulude kontrollimine on sama põhimõte kahest vaatenurgast: hindamine määrab *kvaliteedi alampiiri*, ning suunamine ja vahemällu salvestamine hoiavad teid sellele alampiirile võimalikult lähedal, *kulude* osas.

## Ettevõttekeskkonnas juurutamise kaalutlused

**Juhtimine.** Majutatud agendid pärivad Foundry RBAC-i, sisuturvalisuse ja auditilogimise. Andke igale agendile hallatav identiteet, millel on vähim vajalik õigus — teadmusbaasile ainult lugemisõigus, piletisüsteemi API-le piiratud juurdepääs ja mitte midagi enamat.

**Inimese osalus.** Mõned toimingud on liiga olulised, et neid täielikult automatiseerida — tagasimakse tegemine, konto kustutamine või juhtumi edastamine õigusmeeskonnale. Microsoft Agent Framework toetab **heakskiitu nõudvaid** tööriistu: agent teeb toimingu ettepaneku, käivitamine peatub, inimene kiidab selle heaks või lükkab tagasi ning töövoog jätkub. Nägite seda põhielementi [6. õppetunnis](../06-building-trustworthy-agents/README.md); siin juurutate selle.

**MCP tootmiskeskkonnas.** [MCP](../11-agentic-protocols/README.md) võimaldab agendil kasutada väliseid tööriistu standardse liidese kaudu. Tootmiskeskkonnas käsitlege iga MCP-serverit ebausaldusväärse piirina: fikseerige serveri versioon, käitage seda piiratud õigustega identiteediga, kontrollige selle väljundeid ja ärge kunagi avaldage sellele saladusi. MCP-server on sõltuvus ning sõltuvusi tuleb paigata, auditeerida ja kiiruspiiranguga kaitsta.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Need kolm diagrammi — arendus, juurutus, käitusaeg — kujutavad sama agenti selle elutsükli kolmes etapis. Järgnev labor juhendab teid selle ehitamisel.

## Praktiline labor: tootmisvalmis klienditoeagent

Avage [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ja töötage see algusest lõpuni läbi. Panete kokku **Contoso klienditoeagendi** ning ühendate sellega kõik tootmiskeskkonna vajadused:

1. **Tööriistade kutsumine** — tellimuse oleku otsimine ja tugipiletite avamine.
2. **RAG** — poliitikaküsimustele vastamine teadmusbaasist (Azure AI Search, koos mälus oleva varuvariandiga, et märkmik töötaks ilma Searchi ressursita).
3. **Mälu** — kliendi meelespidamine vestluse käigus.
4. **Mudelite suunamine** — keerukuse klassifikaator suunab iga päringu väikesele või suurele mudelile.
5. **Vastuste vahemällu salvestamine** — korduvatele küsimustele vastatakse vahemälust.
6. **Inimese heakskiit** — iga tagasimakse peatatakse otsuse ootamiseks ning üle lävendi olevad tagasimaksed saadetakse inimesele kinnitamiseks.
7. **Hindamistorustik** — väike võrguühenduseta testikomplekt hindab agenti ja toimib väljalaske kontrollväravana.
8. **Vaadeldavus** — OpenTelemetry jälitus iga päringu ümber.

### Läbikäik

Märkmik on korraldatud nii, et iga tootmiskeskkonna vajadust käsitlev jaotis on iseseisev ja käivitatav. Selle tuumaks on suunamist ja vahemällu salvestamist ühendav päringukäsitleja:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Väljalaset kaitsev hindamisvärav näeb välja nii:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Lugege läbi iga rida — märkmik hoiab põhielemendid teadlikult lihtsatena, nii et miski ei peitu raamistiku kutse taha.

## Juurutatud agendi valideerimine suitsutestidega

Ülaltoodud hindamisvärav käivitab *võrguühenduseta* teie agendiobjekti suhtes. Kui agent on juurutatud Hosted Agentina, vajate veel üht, veelgi odavamat kontrolli: **kas juurutatud lõpp-punkt tegelikult vastab?**

Edukas juurutamine tõestab ainult seda, et juhtimistasand võttis definitsiooni vastu — see ei tõesta, et agent vastab. Puuduv sõltuvus, vigane mudeli marsruutimine või aegunud ühendus võib jätta juurutuse roheliseks, kuigi see ei tagasta midagi. Üks **suitsutest** tuvastab selle mõne sekundiga iga juurutuse korral, ilma täieliku hindamise kuluta.

Selles hoidlas on kasutusvalmis suitsutestide töövoog, mis põhineb [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actionil:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisaldab viipasid ja väiteid Contoso klienditoe agendi jaoks (poliitika kohta põhjendatud vastused, tellimuse otsing, teemakohasus ja mitme vooruga vestluslõime järjepidevus). Teiste õppetundide agentide kataloogid asuvad samas kohas — vaadake faili [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logib sisse Azure OIDC abil ja saadab iga viiba POST-päringuga agendi Responses-lõpp-punkti; töö ebaõnnestub, kui mõni väide ei pea paika.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Käivitage see **Actions** vahekaardilt pärast agendi juurutamist, määrates Foundry projekti lõpp-punkti ja agendi nime. Liitidentiteet kutsub lõpp-punkti agenti muutmata: andke sellele **Foundry Agent Consumer** agendi või projekti tasemel, kui soovite testida mitut agenti. Mõelge kihtidest kui püramiidist: suitsutestid kontrollivad, kas agent on (kättesaadav ja vastab?) käivitatakse iga juurutuse korral, võrguühenduseta hindamine kontrollib, kas tulemus on (piisavalt hea väljalaskmiseks?) käivitatakse enne juurutamist ning võrgupõhine hindamine küsib: (kuidas see päriselus toimib?) seda tehakse pidevalt.

## Teadmiste kontroll

Enne ülesande juurde asumist kontrolli oma arusaamist.

**1. Kui suure osa tootmiskõlblikust agendist moodustab ligikaudu „mudel” ja millest koosneb ülejäänu?**

<details>
<summary>Vastus</summary>

Mudel moodustab süsteemist väikese osa — sageli hinnatakse selle suuruseks umbes 20%. Ülejäänu on töökorralduslik karkass: majutus ja versioonihaldus, identiteet ja RBAC, välisesse salvestusse viidud olek, tõrgete käsitlemine, kulude jälgimine, hindamine ja inimese kaasamise kontrollid. Tootmiskeskkonda viimine tähendab peamiselt kõige selle ülesehitamist, mis jääb *väljapoole* arutlusahelat.
</details>

**2. Millal eelistada Hosted Agenti kliendi majutatavale agendile?**

<details>
<summary>Vastus</summary>

Vali Hosted Agent, kui soovid säilitada oma raamistiku ja arutlusahela, jättes Foundry hallata konteinerimajutuse, lõpp-punkti, skaleerimise, identiteedi ja vaadeldavuse. Oma koodi ja sõltuvuste eest vastutad endiselt sina. Vali kliendi majutatav agent, kui kood peab jääma sinu rakenduse protsessi; vali viibaagent, kui soovid, et Foundry haldaks ka orkestreerimist.
</details>

**3. Miks peab skaleeritav agent olema oma protsessimälus olekuvaba?**

<details>
<summary>Vastus</summary>

Nii saab iga eksemplar käsitleda mis tahes päringut, mis võimaldab horisontaalset skaleerimist kleepuvate seanssideta. Kasutajapõhine vestluse olek salvestatakse väliselt lõimede hoidlasse või mäluteenusesse. Kui olek oleks protsessimälus, kaoks see taaskäivitamisel ja koormust ei saaks vabalt jaotada.
</details>

**4. Millise probleemi lahendab mudeli marsruutimine ja kuidas see hindamisega seostub?**

<details>
<summary>Vastus</summary>

Marsruutimine suunab lihtsad päringud väikesele, odavale ja kiirele mudelile ning jätab suure mudeli päriselt arutlemist nõudvate päringute jaoks, ohjates nii viivitust kui ka kulusid. See seostub hindamisega, sest hindamine *tõestab* et väike mudel sobib teatud tüüpi päringute jaoks — hindamiseta marsruutimine on oletamine.
</details>

**5. Mis on „hindamisvärav” ja kus see elutsüklis paikneb?**

<details>
<summary>Vastus</summary>

Hindamisvärav käivitab uue agendiversiooni suhtes võrguühenduseta testikomplekti ja blokeerib juurutamise, kui läbimismäär ei ületa lävendit. Elutsüklis paikneb see „versiooni” ja „juurutamise” vahel, muutes kvaliteedi väljalaske eeltingimuseks, mitte millekski, mida kontrollitakse pärast väljalaset.
</details>

**6. Miks tuleb MCP-serverit tootmiskeskkonnas käsitleda ebausaldusväärse piirina?**

<details>
<summary>Vastus</summary>

Sest see on väline sõltuvus, mida sinu agent kasutab. Selle versioon tuleb fikseerida, seda tuleb käitada piiratud õigustega identiteediga, selle väljundeid tuleb valideerida ja päringuid piirata ning sellele ei tohi kunagi saladusi avaldada — nii nagu iga kolmanda osapoole sõltuvuse puhul. Selle väljundid jõuavad sinu agendi arutlusse, mistõttu valideerimata usaldamine kujutab endast turvariski.
</details>

**7. Milline üks muudatus mõjutab tavaliselt tootmisagendi kulusid kõige rohkem ja miks?**

<details>
<summary>Vastus</summary>

Mudeli sobiva suuruse valimine — kasuta väikseimat mudelit, mis läbib siiski sinu hindamisvärava. Kulusid määravad peamiselt tokenid ning kvaliteedilävendile vastav väiksem mudel on peaaegu alati suuremast odavam. Vahemällu salvestamine ja marsruutimine vähendavad kulusid veelgi, kuid sobiva baasmudeli valikul on kõige suurem esmane mõju.
</details>

**8. Millist rolli täidavad span'i atribuudid, nagu `customer.tier` ja `routed.model` vaadeldavuses?**

<details>
<summary>Vastus</summary>

Need muudavad algsed jäljed äriküsimusteks, millele saab vastata. Ilma atribuutideta on sul ees jälgede sein; nende abil saad küsida näiteks „kas ettevõttekliendid suunatakse liiga sageli väikesele mudelile?” või „milline mudel töötleb meie kõige aeglasemaid päringuid?”. Atribuudid võimaldavad telemeetriat jaotada sinu tegevuse jaoks oluliste mõõtmete alusel.
</details>

## Ülesanne

Võta laboritöö klienditoe agent ja muuda see konkreetseks kasutusjuhuks sobivaks: **SaaS-ettevõtte tellimuste arvelduse klienditoe agent.**

Sinu töö peab sisaldama järgmist:

1. **Asenda tööriistad** arvelduse jaoks asjakohastega: `get_subscription_status`, `get_invoice`, ja `issue_credit` (krediidid üle $50 vajavad inimese kinnitust).
2. **Lisa kolm RAG-dokumenti** mis käsitlevad ettevõtte tagasimaksepoliitikat, arveldustsüklit ja tühistamispoliitikat.
3. **Laienda hindamiskomplekti** vähemalt kaheksale juhtumile; nende seas peab olema vähemalt kaks juhtumit, mis *peaksid* käivitama inimese kinnituse nõudmise tee, ning kinnita, et sinu hindamisvärav lubab õigesti läbi või blokeerib.
4. **Lisa üks kuluaruanne**: pärast seda, kui oled käivitanud agendi kaudu kümme eri tüüpi päringut; väljasta, mitu päringut suunati väikesele mudelile, mitu suurele mudelile ning mitu lahendati vahemälust.

Kirjuta lühike lõik (Markdowni lahtrisse) ja selgita, millise mudeli marsruutimise reegli valisid ning kuidas seda päris liiklusega valideeriksid. Ainsat õiget vastust pole — hinnatakse seda, kas tootmiskeskkonna kaalutlused on omavahel sidusalt seotud.

## Kokkuvõte

Selles õppetunnis viisid agendi prototüübist tootmiskeskkonda Microsoft Foundry abil:

- Tootmiskeskkonda viimine tähendab peamiselt **töökorraldusliku karkassi** ülesehitamist mudeli ümber — majutus, identiteet, olek, tõrgete käsitlemine, kulud, kvaliteet ja usaldus.
- Õppisid tundma kolme **juurutusmustrit** — kliendi majutatavad agendid, Hosted Agents ja Agent Workflows — ning seda, millal igaüks neist sobib.
- Läbisid **agendi elutsükli**, kus võrguühenduseta **hindamine toimib väljalaskeväravana** ning võrgupõhine vaadeldavus toob tõrked tagasi testikomplekti.
- Rakendasid **skaleerimisstrateegiaid** — olekuvaba disain, mudeli marsruutimine, vahemällu salvestamine ja piiratud samaaegsus — ning sidusid need **kulude optimeerimisega**.
- Lülitasid sisse **ettevõtte taseme kontrollid**: RBAC-i, inimese kaasamisega kinnitamise ja MCP turvalise tootmiskeskkonda integreerimise.
- Ehitasid **tootmiskõlbliku klienditoe agendi** mis seob kõik need kaalutlused käivitatavaks koodiks.

Järgmine õppetund viib sind vastupidises suunas: agentide pilves skaleerimise asemel tood need *tagasi* ühe arendaja arvutisse ja käivitad need täielikult kohalikus keskkonnas.

## Lisamaterjalid

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'i ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Valmis väljalaskeks?

Oled tutvunud tootmisagendi töökorraldusliku karkassiga: juurutusmustrid, hindamisväravad, vaadeldavus, kulukontrollid ja ettevõtte taseme kaitsemeetmed. Selle kursuse 17. ja 18. õppetund käsitlevad kohalikke agente ja agentide turvalisust. Kui soovid läbida eraldi tervikliku tootmiskeskkonda viimise teekonna, mis ühendab need praktikad ühe agendi puhul, tutvu järgmisega:

**[Tehisintellekti agentide loomine nullist tootmiskeskkonnani](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on mõeldud läbimiseks järjekorras, kasutades üht näidet: **arendajate sisseelamisagent**. See juhatab agendi läbi kogu elutsükli:

- **Kavanda**, ja seejärel **ehita** Microsoft Agent Frameworkiga.
- **Hinda** Microsoft Foundrys, kasutades sama väljalaskevärava põhimõtet, mida rakendasid selles õppetunnis.
- **Juuruta** hostitud agendina ja valmista see tootmiskeskkonnaks ette: haldus, mälu, MCP-põhine tööriistakomplekt ja A2A.

Kursus seob siin käsitletud tootmiskeskkonna kaalutlused ühe agendi kogu elutsükli kaudu tervikuks.

## Eelmine õppetund

[Arvuti kasutamise agentide loomine (CUA)](../15-browser-use/README.md)

## Järgmine õppetund

[Kohalike tehisintellekti agentide loomine](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->