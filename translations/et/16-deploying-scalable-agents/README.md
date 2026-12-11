# Skaleeritavate agentide juurutamine Microsoft Foundry abil

![Skaleeritavate agentide juurutamine](../../../translated_images/et/lesson-16-thumbnail.d78cace536bc5d50.webp)

Seni oled kursusel loonud agente, mis töötavad sinu sülearvutis, märkmikus ja mille käivitamiseks kasutatakse `az login` ja mõnda keskkonnamuutujat. Nii ongi õige õppida. Kuid nii ei ole õige käitada agenti, kellest sõltuvad tuhanded kliendid kell kolm öösel.

Selles õppetunnis käsitleme lõhet „minu masinas töötab“ ja „tootmiskeskkonnas töötab töökindlalt ja taskukohaselt“ vahel. Selle lõhe ületamiseks kasutame **Microsoft Foundry** ja **Microsoft Foundry Agent Service’i**, ning ehitame selleks päris klienditoeagendi, millel on tööriistad, otsingupõhine teabeotsing, mälu, hindamine ja seire.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- erinevus **prototüüp-agendi** ja **juurutatud agendi**, vahel ning miks seisneb üleminek peamiselt kõiges selles, mis on *mudeli* ümber.
- **Agentide juurutusmustrid** kliendi hostitud ja teenuse hostitud agendid (hostitud agendid)ning töövoo kaudu orkestreeritud agendid.
- Agendi **elutsükkel** Microsoft Foundry keskkonnas — loomine, versioonimine, juurutamine, hindamine, jälgimine ja kasutuselt kõrvaldamine.
- **Skaleerimisstrateegiad**: mudelite suunamine, vahemällu salvestamine, samaaegsus ja olekuta disain.
- **Vaadeldavus** OpenTelemetry ja Foundry jälituse abil.
- **Kulude optimeerimine** mudelivaliku, suunamise ja hindamisväravate abil.
- **Ettevõttekaalutlused**: juhtimine, inimeste heakskiit ja MCP-serverite turvaline käitamine tootmiskeskkonnas.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- valida konkreetse agendi töökoormuse jaoks sobiva juurutusmustrit.
- juurutada agendi Microsoft Foundry Agent Service’i nii, et sellel oleksid versioonihaldus, juhtimine ja vaadeldavus.
- lisada agendile jälituse ning seadistada hindamisprotsessi, mis käivitub enne iga väljalaset.
- kasutada mudelite suunamist ja vahemällu salvestamist, et hoida latentsus ja kulud suures mahus kontrolli all.
- lisada suure riskiga toimingute jaoks inimliku heakskiidu etapi ja lõimida MCP-server tootmiskeskkonna jaoks turvalisel viisil.

## Eeltingimused

See õppetund eeldab, et oled varasemad õppetunnid läbinud ja tunned end kindlalt järgmistes teemades:

- agentide loomine [Microsoft Agent Frameworki abil](../14-microsoft-agent-framework/README.md) (14. õppetund).
- [Tööriistade kasutamine](../04-tool-use/README.md) (4. õppetund) ja [agentne RAG](../05-agentic-rag/README.md) (5. õppetund).
- [Agendi mälu](../13-agent-memory/README.md) (13. õppetund) ja [agendiprotokollid / MCP](../11-agentic-protocols/README.md) (11. õppetund).
- [Vaadeldavus ja hindamine](../10-ai-agents-production/README.md) (10. õppetund) — see õppetund tugineb otseselt neile teemadele.

Vaja läheb ka järgmist:

- üks **Azure’i tellimus** ja üks **Microsoft Foundry projekt** milles on juurutatud vähemalt üks vestlusmudel.
- Azure’i **CLI** peab olema sisse logitud projekti kataloogi ning projektile peab olema määratud roll **Foundry User** Järgi [kursuse seadistus- ja sisselogimiskontrolle](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ja hoidlas olevad paketid [`requirements.txt`](../../../requirements.txt).

Kogu märkmiku jaoks piisab ühest juurutusest ja mälus hoitavatest poliitikaandmetest. Kahe suunamistaseme proovimiseks määra `AZURE_AI_SMALL_MODEL` ja `AZURE_AI_LARGE_MODEL` samas projektis tegelike juurutuste nimed. Azure AI Searchi valikuliseks kasutamiseks lisa mõlemad `AZURE_SEARCH_SERVICE_ENDPOINT` ning kirjutuskaitstud päringuvõti faili `AZURE_SEARCH_API_KEY`. Olemasolev indeks (`contoso-policies`või `AZURE_SEARCH_INDEX_NAME`) peab sisaldama otsitavat poliitikateksti ning tagastama selle päritavas `content` väljas. Märkmik teeb indeksist päringuid, kuid ei loo ega täida seda.

## Prototüübist tootmiskeskkonnani: mis tegelikult muutub

Prototüüp-agent ja tootmisagent kasutavad sama põhitsüklit — arutlevad, kutsuvad tööriistu ja vastavad. Muutub kõik, mis seda tsüklit ümbritseb. Tootmisagendi puhul moodustab mudel ehk 20% tervikust; ülejäänud 80% on töös hoidmise taristu.

| Valdkond | Prototüüp | Tootmiskeskkond |
| --- | --- | --- |
| **Hostimine** | Töötab sinu märkmikus | Töötab hostitud teenusena, versioonituna ja järk-järgult kasutusele võetuna |
| **Identiteet** | Sinu `az login` token | Hallatav identiteet piiratud ulatusega RBAC-iga |
| **Olek** | Mälus, taaskäivitamisel kaob | Välisesse teenusesse salvestatud (vestluslõimede hoidla, mäluteenus) |
| **Tõrked** | Näed virnajälitust | Korduskatsed, varuvariandid, surnud kirjade järjekord, hoiatused |
| **Kulu** | „See maksab vaid mõne sendi“ | Jälgitakse päringupõhiselt, suunatakse, salvestatakse vahemällu ja piiratakse eelarvega |
| **Kvaliteet** | Vaatad väljundi ise üle | Hinnatakse automaatselt enne iga väljalaset |
| **Usaldus** | Kiidad iga toimingu heaks | Poliitika + inimene protsessis riskantsete toimingute jaoks |

Pea seda tabelit meeles. Iga järgnev jaotis vastab ühele neist ridadest.

## Agentide juurutusmustrid

Kasutad kolme mustrit, sageli ka kombinatsioonis.

Enne tootmiskäituskeskkonna valimist võrdle [Microsofti agenditüüpe lühidalt 2. õppetunnis](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Vali Foundry prompt-agent, kui piisab mudelist, juhistest ja tööriistadest, või hostitud agent, kui vajad oma raamistikku, olekut, vahekihti või mitme agendi orkestreerimist. Microsoft Copiloti käituskeskkonnaga prompt-agent (eelvaates) lisab hallatud mitmeetapilised faili-, tööriista- ja oskustegevused, kuid Microsoft ei soovita seda eelvaadet tootmiskoormuste jaoks. Käituskeskkond on prompt-agendi valik, mitte eraldi agenditüüp.

### 1. Kliendi hostitud agendid

Agendiobjekt asub sinu *rakenduse* protsessis. Sinu kood kutsub otse mudelipakkujat; arutlusahel töötab sinu teenuses. Nii toimisid kõik varasemad õppetunnid.

- **Kasuta seda siis, kui** vajad tsükli üle täielikku kontrolli, kohandatud vahekihti või manustad agendi olemasolevasse taustateenusesse.
- **Kompromiss**: pead skaleerimise, oleku ja töökindluse ise korraldama.

### 2. Hostitud agendid (Foundry Agent Service)

Paki oma agendikood ja raamistik konteinerisse. Sinu kood juhib arutlusahelat ja orkestreerimist; Foundry käitab konteinerit ning pakub lõpp-punkti, identiteeti, skaleerimist ja vaadeldavust. See erineb prompt-agendist, mille orkestreerimise eest vastutab samuti Foundry.

- **Kasuta seda siis, kui** vajad oma raamistikku, olekut, vahekihti või mitme agendi orkestreerimist Foundry hallatava hostimisega.
- **Kompromiss**: pead endiselt haldama agendi loogikat ja sõltuvusi, kuigi Foundry haldab hostimist.

### 3. Agendi töövood

Mitu agenti (ja tööriista) koondatakse selgesõnalise juhtvooga graafiks — järjestikused etapid, hargnemine, inimliku heakskiidu sõlmed ja püsivad kontrollpunktid, kus saab töö peatada ja seda hiljem jätkata. See on Microsoft Agent Frameworki **Workflowsi** võimekus, mida rakendatakse juurutuse mastaabis.

- **Kasuta seda siis, kui** üks ülesanne hõlmab mitut eri valdkondadele spetsialiseerunud agenti või nõuab vahepeal heakskiiduetappi.
- **Kompromiss**: rohkem liikuvaid osi; vajab orkestreerimistasandi vaadeldavust.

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

## Agendi elutsükkel Microsoft Foundry keskkonnas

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

Põhiidee, mis pärineb [10. õppetunnist](../10-ai-agents-production/README.md): **on see, et võrguühenduseta hindamine on värav, mitte tagantjärele mõeldud lisand.** Agendi uut versiooni ei avaldata enne, kui see läbib sinu hindamislävendid. Veebipõhine vaadeldavus suunab seejärel tegelikud tõrked tagasi võrguühenduseta testikomplekti. See ongi kogu tsükkel.

## Skaleerimisstrateegiad

Agendi skaleerimine erineb olekuta veebirakenduse programmeerimisliidese skaleerimisest, sest iga päring võib käivitada mitu kulukat mudeli- ja tööriistakutset. Neli tehnikat teevad suurema osa tööst ära.

**Olekuta päringute käsitlemine.** Ära hoia protsessi mälus kasutajapõhist olekut. Salvesta vestluslõimed Foundry lõimede hoidlasse või mäluteenusesse, et iga eksemplar saaks käsitleda mis tahes päringut. See võimaldab horisontaalselt skaleerida — lisada eksemplare ilma kleepuvate seanssideta.

**Mudelite suunamine.** Iga päring ei vaja sinu kõige võimekamat (ja kõige kallimat) mudelit. Suuna lihtsad päringud — kavatsuse klassifitseerimine, lühikesed faktipõhised vastused — väikesele ja kiirele mudelile ning jäta suur mudel tõeliseks arutluseks. Foundry **Model Router** saab seda sinu eest teha või võid ise rakendada lihtsa klassifikaatori. Laboris ehitad ise tehtud versiooni.

**Vastuste vahemällu salvestamine.** Paljud klienditoe päringud on peaaegu identsed („Kuidas parooli lähtestada?“). Salvesta vastused levinud küsimustele vahemällu ja esita need ilma mudelit üldse kasutamata. Isegi mõõdukas vahemälutabamuste määr vähendab märgatavalt kulusid ja latentsust.

**Samaaegsus ja koormuse tagasisurve.** Mudelipakkujatel on päringumäärade piirangud. Piira samaaegsete päringute arvu, kasuta korduskatseid koos eksponentsiaalse viivitusega ja taandu tõrke korral sujuvalt (järjekorras olev vastus „tegeleme sellega“ on parem kui viga 500).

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

## Vaadeldavus tootmiskeskkonnas

Sa ei saa hallata seda, mida sa ei näe. Nagu 10. õppetunnis käsitleti, väljastab Microsoft Agent Framework loomupäraselt **OpenTelemetry** jälgi — iga mudelikutse, tööriistakutse ja orkestreerimisetapp muutub ulatuseks. Tootmiskeskkonnas ekspordid need ulatused Microsoft Foundrysse (või mis tahes OTel-ühilduvasse taustsüsteemi) et saaksid teha järgmist:

- Jälgida üht kliendikaebust algusest lõpuni kõigi mudeli- ja tööriistakutsete lõikes.
- Jälgida p50- ja/p95-latentsust ning päringupõhist kulu aja jooksul.
- Saada märguanne veamäära hüpete ja kulude anomaaliate kohta enne, kui sinu kasutajad (või finantsmeeskond) neid märkavad.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribuudid, näiteks `customer.tier` ja `routed.model` muudavad jälgede tulva küsimustele vastatavaks („Kas ettevõttekliente suunatakse liiga sageli väikesele mudelile?“).

## Kulude optimeerimine

Tootmisagentide kuludes domineerivad tokenid. Kolm võimalust, mõju järjekorras:

1. **Vali mudelile sobiv suurus.** Väike mudel, mis läbib sinu hindamisvärava, on peaaegu alati odavam kui suur mudel, mis samuti selle läbib. Kasuta hindamist, et *tõestada* väikese mudeli piisavust, selle asemel et ettevaatusest vaikimisi kõige suurem mudel valida.
2. **Suuna keerukuse järgi.** Nagu eespool mainitud — maksa suure mudeli hinda ainult päringute eest, mis vajavad suure mudeli arutlusvõimet.
3. **Kasuta vahemällu salvestamist ulatuslikult.** Kõige odavam mudelikutse on see, mida sa ei tee.

Hindamisväravad ja kulude kontroll on sama valdkonna kaks vaatenurka: hindamine määrab *kvaliteedi alampiiri*, suunamine ja vahemällu salvestamine aitavad hoida sinu *kulud* sellele alampiirile võimalikult lähedal.

## Ettevõttekeskkonna juurutamise kaalutlused

**Juhtimine.** Hostitud agendid pärivad Foundry RBAC-i, sisuturvalisuse ja auditilogimise. Anna igale agendile hallatav identiteet ja ainult vajalikud õigused — teadmistebaasile kirjutuskaitstud ligipääs, piletisüsteemi API-le piiratud ligipääs, mitte midagi enamat.

**Inimene protsessis.** Mõned toimingud on liiga olulised, et neid täielikult automatiseerida — tagasimakse väljastamine, konto kustutamine või juhtumi õigusosakonnale edastamine. Microsoft Agent Framework toetab **heakskiitu nõudvaid** tööriistu: agent teeb toiminguettepaneku, täitmine peatub, inimene kiidab toimingu heaks või lükkab selle tagasi ning töövoog jätkub. Tutvusid selle põhivõttega [6. õppetunnis](../06-building-trustworthy-agents/README.md); siin juurutad selle.

**MCP tootmiskeskkonnas.** [MCP](../11-agentic-protocols/README.md) võimaldab agendil kasutada väliseid tööriistu standardse liidese kaudu. Tootmiskeskkonnas käsitle iga MCP-serverit usaldamata piirina: fikseeri serveri versioon, käivita see piiratud õigustega identiteediga, valideeri selle väljundid ja ära kunagi avalda sellele saladusi. MCP-server on sõltuvus ning sõltuvusi tuleb paigata, auditeerida ja päringumääradega piirata.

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

Need kolm diagrammi — arendus, juurutamine ja käitusaeg — kujutavad sama agenti tema elutsükli kolmes etapis. Järgnev labor juhendab sind selle loomisel.

## Praktiline labor: tootmiskeskkonnaks valmis klienditoeagent

Ava [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ja tööta see algusest lõpuni läbi. Paned kokku **Contoso klienditoeagendi** ning lisad sellele kõik tootmiskeskkonna jaoks olulised osad:

1. **Tööriistakutsed** — tellimuse oleku kontrollimine ja tugipiletite avamine.
2. **RAG** — poliitikaküsimustele vastamine teadmistebaasi põhjal (Azure AI Search, mälusisese varulahendusega, et märkmik töötaks ka Searchi ressursita).
3. **Mälu** — kliendi meelespidamine vestluse eri voorude jooksul.
4. **Mudelite suunamine** — keerukusklassifikaator suunab iga päringu väikesele või suurele mudelile.
5. **Vastuste vahemällu salvestamine** — korduvatele küsimustele vastatakse vahemälust.
6. **Inimlik heakskiit** — teatud piirmäära ületavad tagasimaksed peatatakse inimese heakskiidu ootamiseks.
7. **Hindamisprotsess** — väike võrguühenduseta testikomplekt hindab agenti ja toimib väljalaskeväravana.
8. **Vaadeldavus** — iga päringu ümber kasutatakse OpenTelemetry jälitust.

### Läbivaade

Märkmik on korraldatud nii, et iga tootmiskeskkonna aspekt on eraldiseisev ja käivitatav jaotis. Selle keskmes on suunamist ja vahemällu salvestamist ühendav päringutöötleja:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Väljalaset valvav hindamisvärav näeb välja nii:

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

Loe iga rida — märkmik hoiab põhivõtted teadlikult lihtsana, et miski ei peituks raamistikukutse taha.

## Juurutatud agendi valideerimine suitsutestidega

Eespool kirjeldatud hindamisvärav töötab *võrguühenduseta* sinu agendiobjekti vastu. Kui agent on hostitud agendina juurutatud, vajad veel üht, veelgi odavamat kontrolli: **kas juurutatud lõpp-punkt tegelikult vastab?**

Edukas juurutus tõestab üksnes seda, et juhtimistasand võttis definitsiooni vastu — see ei tõesta, et agent vastab. Puuduv sõltuvus, vale mudeli suunamine või aegunud ühendus võib jätta juurutuse roheliseks, kuid vastuseid ei tule. A **suitsutest** avastab selle mõne sekundiga iga juurutuse korral, ilma täieliku hindamise kuluta.

Selles hoidlas on kohe kasutamiseks valmis suitsutestimise konveier, mis põhineb [AI suitsutestimise](https://github.com/marketplace/actions/ai-smoke-test) GitHubi toimingul:

- **Kataloog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisaldab Contoso tugiagendi jaoks viipasid ja väiteid, mida kontrollida (poliitikapõhised vastused, tellimuse otsing, teemasse jäämine ja mitme vooruga vestluse järjepidevus). Teiste õppetundide agentide kataloogid asuvad samuti siin — vaata [`tests/README.md`](../tests/README.md).
- **Töövoog** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logib sisse Azure OIDCi abil ja saadab iga viiba POST-päringuga agendi Responses-lõpp-punkti; töö ebaõnnestub, kui mõni kontrollitav väide ei pea paika.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Käivita see **Toimingute** vahekaardilt, kui agent on juurutatud, sisestades Foundry projekti lõpp-punkti ja agendi nime. Föderatiivne identiteet kutsub lõpp-punkti ilma agenti muutmata: määra sellele **Foundry Agent Consumeri** roll agendile või projektile, et testida mitut agenti. Kihte võib kujutada püramiidina: suitsutestid (kas teenus on kättesaadav ja vastab?) käivitatakse iga juurutuse korral, võrguühenduseta hindamine kontrollib, kas see on (väljalaskmiseks piisavalt hea,) käivitatakse enne järgmisse etappi edutamist ja võrguhindamine vastab küsimusele (kuidas see päriselus toimib?) ning käivitatakse pidevalt.

## Teadmiste kontroll

Enne ülesande juurde asumist kontrolli oma arusaamist.

**1. Kui suure osa tootmiskeskkonna agendist moodustab ligikaudu „mudel” ja millest koosneb ülejäänu?**

<details>
<summary>Vastus</summary>

Mudel moodustab süsteemist väiksema osa — sageli öeldakse, et umbes 20%. Ülejäänu on operatiivne karkass: majutus ja versioonihaldus, identiteet ja RBAC, välisesse keskkonda paigutatud olek, tõrgete käsitlemine, kulude jälgimine, hindamine ning inimese kaasamise juhtelemendid. Tootmiskeskkonda viimine tähendab peamiselt kõige selle ehitamist, mis jääb *väljapoole* arutlusahelat.
</details>

**2. Millal valida enda hallatava agendi asemel Hosted Agent?**

<details>
<summary>Vastus</summary>

Vali Hosted Agent, kui soovid kasutada enda raamistikku ja arutlusahelat, lastes Foundryl hallata konteinerite majutust, lõpp-punkti, skaleerimist, identiteeti ja jälgitavust. Oma koodi ja sõltuvusi haldad endiselt ise. Vali enda hallatav agent, kui kood peab jääma sinu rakenduse protsessi; vali viibaagent, kui soovid, et Foundry haldaks ka orkestreerimist.
</details>

**3. Miks peab skaleeritav agent olema oma protsessimälus olekuvaba?**

<details>
<summary>Vastus</summary>

Nii saab iga eksemplar käsitleda iga päringut, mis võimaldab horisontaalset skaleerimist ilma seansse kindlale eksemplarile kleepimata. Kasutajapõhine vestluse olek paigutatakse välisesse lõimede salvestuskohta või mäluteenusesse. Kui olek asuks protsessimälus, kaotaksid selle taaskäivitamisel ega saaks koormust vabalt jaotada.
</details>

**4. Millise probleemi lahendab mudeli suunamine ja kuidas on see seotud hindamisega?**

<details>
<summary>Vastus</summary>

Suunamine saadab lihtsad päringud väikesele, odavale ja kiirele mudelile ning jätab suure mudeli tegelikku arutlust nõudvate ülesannete jaoks, aidates ohjata nii viivitust kui ka kulu. See on hindamisega seotud, sest hindamine *tõestab,* et väike mudel sobib teatud tüüpi päringute jaoks — hindamiseta suunamine on oletamine.
</details>

**5. Mis on „hindamisvärav” ja kus see elutsüklis paikneb?**

<details>
<summary>Vastus</summary>

Hindamisvärav käivitab uue agendiversiooni vastu võrguühenduseta testkomplekti ning takistab juurutamist, kui läbimise määr ei ületa lävendit. See paikneb elutsüklis „versiooni” ja „juurutamise” vahel, seades kvaliteedi väljalaske eeltingimuseks, mitte millekski, mida kontrollitakse alles pärast väljalaskmist.
</details>

**6. Miks tuleks MCP-serverit tootmiskeskkonnas käsitleda usaldamatu piirina?**

<details>
<summary>Vastus</summary>

Sest see on väline sõltuvus, mida sinu agent kasutab. Peaksid selle versiooni fikseerima, käivitama piiratud õigustega identiteediga, väljundeid valideerima, päringute sagedust piirama ega tohi kunagi sellele saladusi avaldada — järgi sama ranget korda nagu mis tahes kolmanda osapoole sõltuvuse puhul. Selle väljundid jõuavad agendi arutlusse, seega on valideerimata usaldus turvarisk.
</details>

**7. Millisel üksikul muudatusel on tavaliselt suurim mõju tootmiskeskkonna agendi kuludele ja miks?**

<details>
<summary>Vastus</summary>

Vali mudelile sobiv suurus — kasuta väikseimat mudelit, mis läbib sinu hindamisvärava. Kulu määrab peamiselt tokenite hulk ning kvaliteedinõude täitev väiksem mudel on peaaegu alati odavam kui suurem mudel. Vahemällu salvestamine ja suunamine vähendavad kulu veelgi, kuid õige baasmudeli valikul on kõige suurem esmane mõju.
</details>

**8. Millist rolli mängivad jälgitavuses spanni atribuudid, näiteks `customer.tier` ja `routed.model` ??**

<details>
<summary>Vastus</summary>

Need muudavad toorjäljed ärilistele küsimustele vastatavaks. Ilma atribuutideta näed vaid spanne täis seina; nende abil saad küsida näiteks „kas ettevõttekliente suunatakse liiga sageli väikesele mudelile?” või „milline mudel käsitleb meie kõige aeglasemaid päringuid?”. Atribuudid võimaldavad telemeetriat sinu töö jaoks oluliste mõõtmete järgi segmenteerida.
</details>

## Ülesanne

Võta laboritöö klienditoe agent ja muuda see konkreetseks kasutusjuhuks töökindlaks: **SaaS-ettevõtte tellimuste arveldamise tugiagent.**

Sinu esitus peab sisaldama järgmist:

1. **Asenda tööriistad** arveldamisega seotud tööriistadega: `get_subscription_status`, `get_invoice`, ja `issue_credit` (üle 50 suurused krediidid $vajavad inimese kinnitust).
2. **Lisa kolm RAG-dokumenti,** mis käsitlevad ettevõtte tagasimaksepoliitikat, arveldustsüklit ja tühistamispoliitikat.
3. **Laienda hindamiskomplekti** vähemalt kaheksale juhule, sealhulgas vähemalt kahele juhule, mis *peaksid* käivitama inimese kinnituse voo, ning kontrolli, et sinu hindamisvärav läbib või nurjub õigesti.
4. **Lisa üks kuluaruanne,**: mis prindib pärast agendi kaudu kümne eri päringu käivitamist, mitu päringut suunati väikesele mudelile, mitu suurele ja mitu teenindati vahemälust.

Kirjuta lühike lõik (Markdowni lahtrisse,) selgitades, millise mudeli suunamise reegli valisid ja kuidas seda päris liikluse abil valideeriksid. Üht ainuõiget vastust pole — hinnatakse seda, kas oled tootmiskeskkonna aspektid sidusalt kokku ühendanud.

## Kokkuvõte

Selles õppetunnis viisid agendi prototüübist tootmiskeskkonda Microsoft Foundry abil:

- Tootmiskeskkonda jõudmisel on peamine **operatiivne karkass** mudeli ümber — majutus, identiteet, olek, tõrgete käsitlemine, kulu, kvaliteet ja usaldus.
- Õppisid tundma kolme **juurutusmustrit** — kliendi hallatavad agendid, Hosted Agents ja Agent Workflows — ning seda, millal igaüks neist sobib.
- Käisid läbi agendi **elutsükli,**, kus võrguühenduseta **hindamine toimib väljalaskeväravana** ja võrgupõhine jälgitavus suunab tõrked tagasi testkomplekti.
- Rakendasid **skaleerimisstrateegiaid** — olekuvaba disain, mudeli suunamine, vahemällu salvestamine ja piiratud samaaegsus — ning sidusid need **kulude optimeerimisega.**.
- Lisasid **ettevõttekeskkonna juhtelemendid:**: RBAC-i, inimese kinnituse voo ja tootmiskeskkonna jaoks turvalise MCP-integratsiooni.
- Ehitasid **tootmiskeskkonna jaoks valmis klienditoe agendi,** mis seob kõik need aspektid käivitatavaks koodiks.

Järgmises õppetunnis liigud vastupidises suunas: agentide pilves skaleerimise asemel tood need *alla* ühe arendaja arvutisse ja käivitad need täielikult kohapeal.

## Lisamaterjalid

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry agenditeenuse ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Testi GitHubi toiming</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Valmis väljalaskmiseks?

Oled tutvunud tootmiskeskkonna agendi operatiivse karkassiga: juurutusmustrid, hindamisväravad, jälgitavus, kulude ohjamine ja ettevõttetaseme kaitsemeetmed. Õppetunnid 17 ja 18 jätkavad kursust kohalike agentide ja agentide turvalisuse teemal. Kui soovid läbida eraldi tervikliku teekonna, mis rakendab neid tavasid ühe agendi juures, tutvu järgmise materjaliga:

**[Tehisintellekti agentide loomine nullist tootmiskeskkonnani](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** on üles ehitatud järjest läbimiseks, kasutades üht näidet: **arendajate sisseelamise agent**. See viib agendi läbi kogu elutsükli:

- **kavanda**, ja seejärel **ehita** Microsoft Agent Frameworki abil.
- **Hinda** Microsoft Foundrys, rakendades sama väljalaskevärava ideed, mida selles õppetunnis kasutasid.
- **Juuruta** majutatud agendina ja valmista see ette tootmiskeskkonnaks: haldus, mälu, MCP-põhine tööriistakast ja A2A.

Kursus seob siin käsitletud tootmiskeskkonna aspektid ühe agendi täieliku elutsükli kaudu.

## Eelmine õppetund

[Arvuti kasutamise agentide loomine (CUA)](../15-browser-use/README.md)

## Järgmine õppetund

[Kohalike tehisintellekti agentide loomine](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->