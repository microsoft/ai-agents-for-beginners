# Skaalautuvate agentide juurutamine Microsoft Foundry abil

![Skaalautuvate agentide juurutamine](../../../translated_images/et/lesson-16-thumbnail.d78cace536bc5d50.webp)

Seni selles kursuses olete ehitanud agente, kes töötavad teie sülearvutis, märkmelehel, mida juhib `az login` ja hulk keskkonnamuutujaid. See on täpselt õige viis õppimiseks. See ei ole aga õige viis agenti käivitamiseks, kellele tuhanded kliendid kell 3 öösel toetuvad.

See õppetund käsitleb lõhet "see töötab mu masinas" ja "see töötab usaldusväärselt ja taskukohaselt tootmiskeskkonnas" vahel. Me sulgeme selle lõhe, kasutades **Microsoft Foundryt** ja **Microsoft Foundry Agent Service'i**, ehitades tõelise klienditoe agendi, millel on tööriistad, otsing, mälu, hindamine ja jälgimine.

## Sissejuhatus

See õppetund hõlmab:

- Erinevust **prototüüpiagendi** ja **juurutatud agendi** vahel ning miks see üleminek puudutab peamiselt kõike *mudeli ümber*.
- Agentide **juurutusmustreid**: kliendi hostitud, teenuse hostitud (Hostitud Agendid) ja töövoo-orkestreeritud.
- Agentide **elutsüklit** Microsoft Foundry platvormil — loomine, versioonimine, juurutamine, hindamine, jälgimine, pensionile minek.
- **Skaalastrateegiaid**: mudeli suunamine, vahemälu kasutamine, samal ajal töötamine ja olekuteta disain.
- **Jälgitavust** OpenTelemetry ja Foundry jälgimisega.
- **Kulu optimeerimist** mudeli valiku, suunamise ja hindamislukkude kaudu.
- **Ettevõtte kaalutlusi**: haldus, inimkinnitus ja MCP serverite ohutu käitamine tootmises.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- Valida õige juurutusmustri antud agentide töökoormusele.
- Juurutada agent Microsoft Foundry Agent Service'i nii, et see oleks versioonitud, hallatud ja jälgitav.
- Instrumenteerida agenti jälgimiseks ja ühendada hindamisvoog, mis töötab enne iga väljaannet.
- Rakendada mudeli suunamist ja vahemälu, et hoida latentsus ja kulud skaalal kontrolli all.
- Lisada inimese kinnituse lukk kõrge riskiga toimingutele ning integreerida MCP server tootmisel ohutult.

## Eeltingimused

Eeldatakse, et olete varasemad õppetunnid läbinud ja tunnete end mugavalt järgmistes valdkondades:

- Agentide ehitamine kasutades [Microsoft Agent Frameworki](../14-microsoft-agent-framework/README.md) (Õppetund 14).
- [Tööriistade kasutamine](../04-tool-use/README.md) (Õppetund 4) ja [Agentic RAG](../05-agentic-rag/README.md) (Õppetund 5).
- [Agendi mälu](../13-agent-memory/README.md) (Õppetund 13) ja [Agentic protseduurid / MCP](../11-agentic-protocols/README.md) (Õppetund 11).
- [Jälgitavus ja hindamine](../10-ai-agents-production/README.md) (Õppetund 10) — selle õppetunni otsene alus.

Samuti on vaja:

- **Azure'i tellimust** ja **Microsoft Foundry projekti**, millel on vähemalt üks juurutatud vestlusmudel.
- **Azure CLI** on autentitud (`az login`).
- Python 3.12+ ja pakettide hoidla [`requirements.txt`](../../../requirements.txt).

## Prototüübist tootmisse: mis tegelikult muutub

Prototüübiagendi ja tootmisagendi põhitsükkel on sama – põhjendus, vahendite kutsumine, vastamine. Muutub kõik, mis on selle tsükli ümber pakitud. Mudel moodustab võib-olla 20% tootmisagendist; ülejäänud 80% on operatiivne skelet.

| Mure | Prototüüp | Tootmine |
| --- | --- | --- |
| **Majutamine** | Jookseb sinu märkmikus | Jookseb majutatud teenusena, versioonitud ja välja lastud |
| **Identiteet** | Sinu `az login` token | Haldusega identiteet piiratud RBAC-iga |
| **Seisund** | Mälu baasil, taaskäivitamisel kaob | Väljastpoolt hallatav (lõimede hoidla, mälu teenus) |
| **Rike** | Näed veajälge | Taastused, tagasivarud, surnud kirja teekond, hoiatused |
| **Maksumus** | "See on paar senti" | Jälgitakse päringu kaupa, marsruuditakse, vahemällu salvestatakse, eelarvestatakse |
| **Kvaliteet** | Hindad silma järgi väljundit | Hinnatakse automaatselt enne iga väljaannet |
| **Usaldus** | Kinnitad iga tegevuse | Poliitika + inimkontroll riskantsel tegevusel |

Hoia seda tabelit meeles. Iga jaotis allpool vastab ühele nendele ridadele.

## Agendi juurutamise mustrid

On kolm mustrit, mida kasutad sageli koos.

Enne tootmisrunti valimist võrdle [Microsoft agentide tüüpe ülevaatena õppetunnis 02](../02-explore-agentic-frameworks/README.md#microsofti-agentide-tüübid-ülevaatlikult). Vali Foundry prompt agent, kui mudel, juhised ja tööriistad on piisavad, või majutatud agent, kui vajad oma raamistiku, seisundi, vahemälu või mitme agendi orkestreerimist. Prompt agent koos Microsoft Copiloti rihmaga (eelvaade) lisab hallatud mitmeastmelise faili-, tööriista- ja oskusetöö, kuid Microsoft ei soovita seda eelvaadet tootmiskoormuste jaoks. Rihm on prompt agendi jooksuaeg, mitte eraldi agendi tüüp.

### 1. Kliendi majutatud agendid

Agendi objekt elab *sinu* rakenduse protsessis. Sinu kood kutsub mudelipakkujat otse; põhjendusmootor jookseb sinu teenuses. Seda on tehtud kõigis eelnevates õppetundides.

- **Kasuta siis**, kui vajad täielikku kontrolli tsükli üle, kohandatud vahemälu või manustad agenti olemasoleva tagatarkvara sisse.
- **Kompromiss**: ise haldad skaleerimist, seisundit ja vastupidavust.

### 2. Majutatud agendid (Foundry Agent Service)

Paki oma agendi kood ja raamistiku konteinerisse. Sinu kood omab põhjendusmootorit ja orkestreerimist; Foundry jooksutab konteinerit ja pakub lõpp-punkti, identiteeti, skaleerimist ja jälgitavust. See erineb prompt agendist, kus Foundry omab ka orkestreerimist.

- **Kasuta siis**, kui vajad oma raamistiku, seisundi, vahemälu või mitme agendi orkestreerimist Foundry hallatava majutusega.
- **Kompromiss**: sa hoiad endiselt oma agendi loogikat ja sõltuvusi, kuigi Foundry haldab majutust.

### 3. Agendi töövood

Mitmed agendid (ja tööriistad) kombineeritakse graafikuks selge kontrollvooga — järjestikused sammud, harud, inimkinnituse sõlmed ja vastupidavad kontrollpunktid, mis võivad peatada ja jätkata. See on Microsoft Agent Frameworki **Workflows** funktsioon rakendatuna juurutamise skaalal.

- **Kasuta siis**, kui üks ülesanne hõlmab mitut spetsialiseerunud agenti või vajab kinnitussammu vahepeal.
- **Kompromiss**: rohkem liikuvaid osi; vajab orkestreerimise taseme jälgitavust.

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

Agendi juurutamine pole üks kordne `push`. See on tsükkel ja näeb välja väga nagu tarkvara väljaandetsükkel, sest see ongi.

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

Peamine idee, võetud üle [õppetunnist 10](../10-ai-agents-production/README.md): **võrguühenduseta hindamine on värav, mitte tagamõte.** Uut agendi versiooni ei laeta välja, kui see ei ületa sinu hindamispiire. Võrguühenduslik jälgitavus toob siis reaalse maailma vigadest tagasiside võrguühenduseta testi komplekti. See on kogu tsükkel.

## Skaleerimise strateegiad

Agendi skaleerimine erineb olekuta veebirakenduse skaleerimisest, sest iga päring võib kutsuda esile mitu kalli mudeli ja tööriista kutset. Neli tehnikat kannavad suurema osa koormusest.

**Olekuta päringute käsitlemine.** Ära säilita kasutajapõhist seisundit oma protsessi mälus. Salvesta vestluslõngad Foundry lõimede hoidlasse või mäluteenusesse nii, et iga instants saab päringu töödelda. See võimaldab laiendada horisontaalselt — lisa instantsse, ilma seostatud sessioonideta.

**Mudeli marsruutimine.** Mitte iga päring ei vaja kõige võimekamat (ja kallimat) mudelit. Suuna lihtsad päringud — kavatsuse klassifikatsioon, lühikesed faktipõhised vastused — väikese ja kiire mudeli juurde ning beebi suur mudel rangeks põhjuseks. Foundry **Model Router** võib seda sinu eest teha või võid ise kergekaalulise klassifikaatori teha. Laboris ehitad iseversiooni.

**Vastuse vahemällu salvestamine.** Paljud tugipäringud on peaaegu koopiad ("kuidas ma oma parooli lähtestan?"). Vahemällu talleta tavalised vastused ja paku neid mudelit üldse puudutamata. Isegi mõõdukas vahemälu tabamuse määr vähendab oluliselt kulutusi ja latentsust.

**Kaasajooksmine ja tagasurvestus.** Mudelipakkujatel on määratud limiidid. Seo oma kaasajooksmine, kasuta korduskatseid eksponentsiaalse tagasipainutusega ja ebaõnnestumisel käitu graatsiliselt (järjekorda pandud "me töötame selle kallal" vastus on parem kui 500 viga).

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

## Tootmises jälgitavus

Sa ei saa juhtida seda, mida sa ei näe. Nagu õppetunnis 10 käsitleti, Microsoft Agent Framework genereerib **OpenTelemetry** jälgi loomulikult — iga mudeli kutse, tööriista käivitamine ja orkestreerimisetapp on jälgimise intervallid. Tootmises ekspordid need intervallid Microsoft Foundry (või mõnda teise OTel-kompatiblehoidesse) nii saad:

- Jälgida konkreetse kliendikaebuse teekonda läbi iga mudeli ja tööriista kutse.
- Vaadata p50/p95 latentsust ja kulusid päringu kohta aja jooksul.
- Teavitada vigade sageduse tõusust ja kulude anomaaliatest enne kasutajaid (või sinu finantstiimi).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribuudid nagu `customer.tier` ja `routed.model` muudavad jäljed kasulikeks küsimusteks ("kas ärikliendid saadetakse liiga tihti väikse mudeli juurde?").

## Kulu optimeerimine

Kulutused tootmisagentidel on domineeritud tokenitest. Kolm kangi, mõju järjekorras:

1. **Õige mudeli suurus.** Väike mudel, mis läbiminek sinu hindamisvärava, on peaaegu alati odavam kui suur mudel, mis ka läbi läheb. Kasuta hindamist, et *tõestada*, et väike mudel on piisavalt hea, selle asemel et hoolikuse mõttes vaikimisi suurim mudel valida.
2. **Marsruutimine keerukuse järgi.** Nagu eespool - maksa suurmudeli hindu ainult päringute eest, mis vajavad suurt mudelit.
3. **Vahemälu agressiivne kasutamine.** Kõige odavam mudelikutse on see, mida sa üldse ei tee.

Hindamisväravad ja kulu kontroll on sama distsipliin kahe vaatenurga alt: hindamine ütleb *kvaliteedi aluse*, marsruutimine ja vahemälu hoiavad sind võimalikult lähedal selle aluse *kulule*.

## Ettevõtte juurutamise kaalutlused

**Juhtimine.** Majutatud Agendid pärivad Foundry RBAC, sisu ohutuse ja auditi logimise. Anna igale agendile hallatud identiteet minimaalse õigusega — lugemisõigus teadmistebaasile, piiritletud juurdepääs pileti API-le, mitte midagi enamat.

**Inimene tsüklis.** Mõned toimingud on liiga olulised, et neid täielikult automatiseerida — tagasimakse tegemine, konto kustutamine, juriidilisse meeskonda suunamine. Microsoft Agent Framework toetab **kinnitust vajavate** tööriistade kasutamist: agent pakub välja tegevuse, täitmine peatub, inimene kinnitab või lükkab tagasi ja töövoog jätkub. Sa nägid primitiivi [õppetunnis 6](../06-building-trustworthy-agents/README.md); siin sa selle juurutad.

**MCP tootmises.** [MCP](../11-agentic-protocols/README.md) laseb sinu agendil kasutada väliseid tööriistu standardse liidese kaudu. Tootmises käsitle iga MCP serverit kui usaldamatut piiri: fikseeri serveri versioon, käivita piiratud identiteediga, valideeri väljundid ja ära kunagi ava salajasi andmeid. MCP server on sõltuvus ja sõltuvusi patchitakse, auditeeritakse ja määratakse neile kiiruspiirangud.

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

Need kolm diagrammi — arendus, juurutus, jooksuaeg — on sama agent kolme elutsükli staadiumis. Järgmine labor juhendab sind selle ehitamisel.

## Praktiline labor: tootmiseks valmis klienditoe agent

Ava [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ja tööta see lõpuni läbi. Koos ehitate **Contoso klienditoe agendi**, kus on ühendatud kõik tootmise mured:

1. **Tööriista kutsumine** — tellimuse oleku otsimine ja tugipiletite avamine.
2. **RAG** — vastused poliitikaküsimustele teadmistebaasist (Azure AI Search, koos mälus toimiva varuklahviga, et märkmik töötaks ilma Search ressursita).
3. **Mälu** — mäletab klienti vestluse käigus.
4. **Mudeli marsruutimine** — keerukuse klassifikaator suunab iga päringu väikese või suure mudeli juurde.
5. **Vastuse vahemällu salvestamine** — korduvad küsimused teenindatakse vahemälust.
6. **Inimese kinnitus** — üle kindla piiri läinud tagasimaksed ootavad inimese kinnitust.
7. **Hindamisvoog** — väike võrguühenduseta testi komplekt hindab agenti ja toimib väljaandegraadina.
8. **Jälgitavus** — OpenTelemetry jälgimine iga päringu ümber.

### Läbivaatus

Märkmik on organiseeritud nii, et iga tootmismure on iseseisev, täidetav jaotis. Selle südamik on marsruutimis- ja vahemälukäsitleja:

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

Väljalaske kontrollvärav näeb välja selline:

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

Loe iga rida — märkmik hoiab primitiivsed väikese ja lihtsana, et mitte midagi pole raamistikukulu taga peidetud.

## Juurutatud agendi valideerimine suitsutestidega

Ülaltoodud hindamisvärav jookseb *võrguühenduseta* sinu agendi objekti vastu. Kui agent on majutatud agendina juurutatud, vajad veel odavamat kontrolli: **kas juurutatud lõpp-punkt vastab tegelikult?**

Edukas juurutamine tõestab vaid, et juhtimisliides aktsepteeris definitsiooni — see ei tõesta, et agent vastab. Puuduv sõltuvus, halb mudeli marsruutimine või aegunud ühendus võib jätta roheks juurutuse, mis ei tagasta midagi. **Suitsutest** tabab selle sekunditega, iga juurutuse ajal, ilma kogu hindamisvoo kuluta.

See hoidla tarnib kasutamiseks valmis suitsutesti voo, mis põhineb [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action'il:

- **Kataloog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisaldab üleskutsed ja väited Contoso tugiteenuse agendi jaoks (põhine poliitika vastused, tellimuste otsing, teemas püsimine ja mitme-käigu jutu jätkamine). Teiste õppetundide agentide kataloogid asuvad kõrval — vaata [`tests/README.md`](../tests/README.md).
- **Töövoog** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logib sisse Azure OIDC-ga ja saadab igale üleskutsule POST-päringu agendi vastuste lõpp-punkti, lõpetades töö igal juhul, kui mõni väide ebaõnnestub.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Käivita see **Tegevused** vahekaardilt kui su agent on juurutatud, andes sisendiks oma Foundry projekti lõpp-punkti ja agendi nime. Föderaalne identiteet vajab Foundry projekti ulatuses rolli **Azure AI User**. Mõtle kihtidele kui püramiidile: suitsutestid (kas kättesaadav ja reageerib?) käivituvad igal juurutamisel, võrguühenduseta hindamine (kas piisavalt hea väljaandmiseks?) käivitub enne edendamist ning võrguhindamine (kuidas metsa ääres läheb?) jookseb pidevalt.

## Teadmiste kontroll

Testi oma arusaamist enne ülesande juurde liikumist.

**1. Kui palju eeldatavalt moodustab tootmisagendist "mudel" ja mis on ülejäänud osa?**

<details>
<summary>Vastus</summary>

Mudel on süsteemi vähemus — sageli mainitakse umbes 20%. Ülejäänud osa on operatiivne raamistik: majutamine ja versioonihaldus, identiteet ja RBAC, välisesitatud olek, vigade käsitlemine, kulude jälgimine, hindamine ja inimkäe kontrollid. Tootmisse liikumine on peamiselt kõigi nende elementide ehitamine *põhjendi* tsükli ümber.
</details>

**2. Millal valiksite Hostitud Agendi kliendi süsteemis töötava asemel?**

<details>
<summary>Vastus</summary>

Valige hostitud agent, kui soovite hoida oma raamistiku ja põhjendi tsükli enda kontrolli all, samal ajal kui Foundry haldab konteinerite majutust, lõpp-punkti, skalatamist, identiteeti ja jälgitavust. Te säilitate ikka oma koodi ja sõltuvused. Valige kliendis hostitud agent, kui see kood peab jääma teie rakenduse protsessi; valige üleskkutselt agent, kui soovite, et Foundry haldaks ka orkestreerimist.
</details>

**3. Miks peab skaleeritav agent olema oma protsessi mälu poolest olekuta?**

<details>
<summary>Vastus</summary>

Nii saab ükskõik milline eksemplar käsitleda suvalist päringut, mis võimaldab horisontaalset skaleerimist ilma kohmakate sessioonideta. Kasutajatevestluse olek on välisesitatud jutuloo poodi või mäluteenusesse. Kui olek elaks protsessi mälus, kaotaksite selle taaskäivitamisel ja ei saaks koormust vabalt jaotada.
</details>

**4. Millist probleemi lahendab mudeli marsruutimine ja kuidas see hindamisega seotud on?**

<details>
<summary>Vastus</summary>

Marsruutimine saadab lihtsad päringud väikesele, odavale ja kiirendavale mudelile ning jätab suure mudeli tõeliseks põhjenduseks, kontrollides nii latentsust kui ka kulusid. See on seotud hindamisega, sest hindamine tõendab, et väike mudel on teatud tüüpi päringute jaoks piisavalt hea — marsruutimine ilma hindamiseta on oletamine.
</details>

**5. Mis on "hindamisvärav" ja kus see elutsüklis asub?**

<details>
<summary>Vastus</summary>

Hindamisvärav jooksutab võrguühenduseta testkomplekti uue agendi versiooni vastu ning takistab juurutamist, kui edasipääsu määr jääb alla künnise. See asub elutsükli etappide "versioon" ja "juurutamine" vahel, muutes kvaliteedi avaldamise eeltingimuseks, mitte millekski, mida kontrollida pärast väljaandmist.
</details>

**6. Miks tuleks tootmises MCP serverit käsitleda usaldusväärsena piiriks?**

<details>
<summary>Vastus</summary>

Sest tegemist on väliskomponendiga, keda teie agent kutsub. Tuleb fikseerida selle versioon, käivitada selle rolli ulatuses, valideerida selle väljundid, piirata selle sagedust ja mitte kunagi avaldada neile saladusi — täpselt samamoodi nagu ükskõik millise kolmanda osapoole komponendi puhul. Selle väljundid jõuavad agendi põhjendusse, nii et valideerimata usaldus on turvarisk.
</details>

**7. Milline üksik muutus avaldab tavaliselt suurimat mõju tootmisagendi kulule ja miks?**

<details>
<summary>Vastus</summary>

Õige mudeli valimine — kasutada kõige väiksemat mudelit, mis läbib teie hindamisvärava. Kulud on domineeritud tokenite arvu poolt ning väiksem mudel, mis täidab kvaliteedinõudeid, on peaaegu alati odavam kui suurem. Vahemällu salvestamine ja marsruutimine vähendavad kulusid veelgi, kuid sobiva baas-mudeli valik avaldab kõige suuremat esmast mõju.
</details>

**8. Milline roll on kiht-atribuutidel nagu `customer.tier` ja `routed.model` jälgitavuses?**

<details>
<summary>Vastus</summary>

Nad muudavad toor-jäljed vastatavateks äriküsimusteks. Ilma atribuutideta on teil sein kihtidest; nendega saate küsida "kas ettevõtte kliendid marsruutuvad liiga tihti väikese mudeli poole?" või "milline mudel tegeleb meie aeglimate päringutega?" Atribuudid võimaldavad telemeetriaid lõigata mööda mõõtmeid, mis on teie tegevusele olulised.
</details>

## Ülesanne

Võtke laboris olnud klienditoe agent ja tugevdage seda konkreetse stsenaariumi jaoks: **SaaS ettevõtte tellimuspõhine arveldustugiagent.**

Teie esitus peaks sisaldama:

1. **Asendage tööriistad** arveldustega seotud vahenditega: `get_subscription_status`, `get_invoice` ja `issue_credit` (üle $50 krediiti vajab inimkinnitust).
2. **Lisage kolm RAG-dokumenti** ettevõtte tagasimakse poliitika, arveldustsükli ja tühistamise poliitika kohta.
3. **Laiendage hindamiskomplekti** vähemalt kaheksale juhule, sealhulgas vähemalt kahele, mis *peaks* käivitama inimkinnituse tee, ning kinnitage, et teie hindamisvärav läbiks või ei läbi õigesti.
4. **Lisage üks kulude aruanne**: pärast kümne segatud päringu saatmist agenti printige, mitu neist läks väikesele mudelile, mitu suurele mudelile ja mitu teenindati vahemälust.

Kirjutage lühike lõik (markdown lahtris), mis selgitab, millise mudeli-marsruutimise reegli valisite ja kuidas seda reaalse liiklusega valideeriksite. Õige vastus ei ole ainus — teie hinnatakse selle põhjal, kas tootmisküsimused on sidusalt kokku ühendatud.

## Kokkuvõte

Selles õppetükis viisite agendi prototüübist tootmisse Microsoft Foundry abil:

- Tootmisse jõudmine on peamiselt seotud mudeli ümber oleva **operatiivse raamistiku**ga — majutamise, identiteedi, oleku, vigade käsitlemise, kulude, kvaliteedi ja usaldusega.
- Õppisite kolme **juurutamismustrit** — kliendi hostitud, hostitud agentide ja agentide töövood — ja millal igaüks sobib.
- Läbisite **agendi elutsükli**, kus võrguühenduseta **hindamine toimib väljaandmise väravana** ja võrguhindamine suunab vead tagasi testikomplekti.
- Rakendasite **skaleerimisstrateegiaid** — olekuta disain, mudeli marsruutimine, vahemällu salvestamine ja piiratud samaaegsus — ning sidusite need **kuluoptimeerimisega**.
- Sidusite sisse **ettevõtte kontrollid**: RBAC, inimkäe kinnitused ja tootmises ohutu MCP integratsiooni.
- Ehitasite **tootmisvalmis klienditoe agendi**, mis ühendab kõiki neid küsimusi käivitatavas koodis.

Järgmine õppetund teeb vastupidise reisi: selle asemel, et skaleerida agente pilves, toote need *alla* ühele arendaja masinale ning käivitate neid täielikult lokaalselt.

## Täiendavad ressursid

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Mudeli marsruutija Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI suitsutesti GitHub tegevus</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Mudeli konteksti protokoll (MCP)</a>

## Eelmine õppetund

[Arvutikasutusagentide loomine (CUA)](../15-browser-use/README.md)

## Järgmine õppetund

[Lokaalsete AI-agentide loomine](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->