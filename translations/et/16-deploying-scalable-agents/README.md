# Skaleeritavate agentide juurutamine Microsoft Foundrys

![Skaleeritavate agentide juurutamine](../../../translated_images/et/lesson-16-thumbnail.d78cace536bc5d50.webp)

Seni oled kursuse jooksul loonud agente, mis töötavad sinu sülearvutis, märkmikus, käivitatuna `az login` abil ja käputäie keskkonnamuutujatega. See on õppimiseks täpselt õige viis. See ei ole õige viis sellise agendi käitamiseks, kellest sõltuvad tuhanded kliendid kell kolm öösel.

See õppetund käsitleb lõhet „minu masinas töötab” ja „tootmiskeskkonnas töötab usaldusväärselt ja taskukohaselt” vahel. Sulgeme selle lõhe **Microsoft Foundry** ja **Microsoft Foundry Agent Service’i** abil ning teeme seda, ehitades päris klienditoeagendi, millel on tööriistad, otsing, mälu, hindamine ja seire.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- **Prototüüp-agendi** ja **juurutatud agendi** erinevus ning see, miks üleminek puudutab peamiselt kõike, mis asub mudeli *ümber*.
- Agentide **juurutusmustrid**: kliendi hostitud, teenuse hostitud (hostitud agendid) ja töövooga orkestreeritud.
- **Agendi elutsükkel** Microsoft Foundrys — loomine, versioonimine, juurutamine, hindamine, jälgimine, kasutuselt kõrvaldamine.
- **Skaleerimisstrateegiad**: mudeli suunamine, vahemällu salvestamine, samaaegsus ja olekuta disain.
- **Jälgitavus** OpenTelemetry ja Foundry jälituse abil.
- **Kulude optimeerimine** mudeli valiku, suunamise ja hindamisväravate kaudu.
- **Ettevõttekaalutlused**: haldus, inimeste heakskiit ja MCP-serverite turvaline käitamine tootmiskeskkonnas.

## Õpieesmärgid

Pärast selle õppetunni läbimist tead, kuidas:

- Valida antud agendikoormuse jaoks sobiv juurutusmuster.
- Juurutada agent Microsoft Foundry Agent Service’i, nii et see oleks versioonitud, hallatud ja jälgitav.
- Lisada agendile jälituse instrumentatsioon ja seadistada hindamistorustik, mis käivitatakse enne iga väljalaset.
- Rakendada mudeli suunamist ja vahemällu salvestamist, et hoida latentsus ja kulud suure koormuse korral kontrolli all.
- Lisada suure riskiga toimingutele inimese heakskiidu värav ja integreerida MCP-server tootmiskeskkonnas turvalisel viisil.

## Eeltingimused

Eeldame, et oled läbinud varasemad õppetunnid ja tunned end kindlalt järgmistes teemades:

- Agentide loomine [Microsoft Agent Frameworki](../14-microsoft-agent-framework/README.md) abil (õppetund 14).
- [Tööriistade kasutamine](../04-tool-use/README.md) (õppetund 4) ja [agentne RAG](../05-agentic-rag/README.md) (õppetund 5).
- [Agendi mälu](../13-agent-memory/README.md) (õppetund 13) ja [agentprotokollid / MCP](../11-agentic-protocols/README.md) (õppetund 11).
- [Jälgitavus ja hindamine](../10-ai-agents-production/README.md) (õppetund 10) — see õppetund põhineb otseselt sellel.

Vaja läheb ka järgmist:

- **Azure’i tellimust** ja **Microsoft Foundry projekti**, milles on juurutatud vähemalt üks vestlusmudel.
- Projekti kataloogi sisse logitud **Azure CLI-d** ning projektis **Foundry Useri** rolli. Järgi [kursuse seadistamise ja sisselogimise kontrollimise juhiseid](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ja hoidla [`requirements.txt`](../../../requirements.txt) paketid.

Kogu märkmiku jaoks piisab ühest juurutusest ja mälus olevatest poliitikaandmetest. Kahe suunamistaseme proovimiseks määra `AZURE_AI_SMALL_MODEL` ja `AZURE_AI_LARGE_MODEL` väärtuseks samas projektis olevate juurutuste tegelikud nimed. Azure AI Searchi valikuliseks kasutamiseks anna nii `AZURE_SEARCH_SERVICE_ENDPOINT` kui ka kirjutuskaitstud päringuvõti muutujas `AZURE_SEARCH_API_KEY`. Olemasolev register (`contoso-policies` või `AZURE_SEARCH_INDEX_NAME`) peab sisaldama otsitavat poliitikateksti ja tagastama selle kättesaadavas väljas `content`. Märkmik teeb registrist päringuid; see ei loo ega täida registrit.

## Prototüübist tootmiskeskkonda: mis tegelikult muutub

Prototüüp-agendi ja tootmisagendi põhitsükkel on sama — arutle, kutsu tööriistu, vasta. Muutub kõik, mis seda tsüklit ümbritseb. Mudel moodustab tootmisagendist ehk 20%; ülejäänud 80% on töökorralduslik karkass.

| Murekoht | Prototüüp | Tootmine |
| --- | --- | --- |
| **Majutus** | Töötab sinu märkmikus | Töötab hostitud teenusena, versioonituna ja etapiviisiliselt kasutusele võetuna |
| **Identiteet** | Sinu `az login` luba | Hallatav identiteet piiratud ulatusega RBAC-iga |
| **Olek** | Mälus, taaskäivitamisel kaob | Salvestatud välisesse teenusesse (lõimede salvestus, mäluteenus) |
| **Tõrge** | Näed tagasijälge | Uuesti proovimised, varuvariandid, nurjunud sõnumite järjekord, teavitused |
| **Kulu** | „See maksab mõne sendi” | Jälgitakse päringupõhiselt, suunatakse, salvestatakse vahemällu, eelarvestatakse |
| **Kvaliteet** | Hindad väljundit silma järgi | Hinnatakse automaatselt enne iga väljalaset |
| **Usaldus** | Kinnitad iga toimingu | Riskantsete toimingute puhul reeglid + inimene otsustusahelas |

Pea seda tabelit meeles. Iga allpool olev jaotis haakub ühe selle reaga.

## Agendi juurutusmustrid

Kasutad kolme mustrit, sageli koos.

Enne tootmiskäituskeskkonna valimist võrdle [Microsofti agenditüüpe õppetunnis 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Vali Foundry prompt-agent, kui piisab mudelist, juhistest ja tööriistadest, või hostitud agent, kui vajad enda raamistikku, olekut, vahevara või mitme agendi orkestreerimist. Microsoft Copiloti käituskeskkonnaga prompt-agent (eelvaade) lisab hallatud mitmeetapilise failide, tööriistade ja oskuste kasutamise, kuid Microsoft ei soovita seda eelvaadet tootmiskoormuste jaoks. Käituskeskkond on prompt-agendi valik, mitte eraldi agenditüüp.

### 1. Kliendi hostitud agendid

Agendiobjekt asub *sinu* rakenduse protsessis. Sinu kood kutsub mudelipakkujat otse; arutlustsükkel töötab sinu teenuses. Nii on toiminud kõik eelmised õppetunnid.

- **Kasuta seda, kui** vajad täielikku kontrolli tsükli üle, kohandatud vahevara või soovid manustada agendi olemasolevasse taustateenusesse.
- **Kompromiss**: vastutad ise skaleerimise, oleku ja tõrketaluvuse eest.

### 2. Hostitud agendid (Foundry Agent Service)

Paki oma agendi kood ja raamistik konteinerisse. Sinu kood juhib arutlustsüklit ja orkestreerimist; Foundry käitab konteinerit ning pakub lõpp-punkti, identiteeti, skaleerimist ja jälgitavust. See erineb prompt-agendist, mille puhul Foundry juhib ka orkestreerimist.

- **Kasuta seda, kui** vajad enda raamistikku, olekut, vahevara või mitme agendi orkestreerimist Foundry hallatava majutusega.
- **Kompromiss**: hooldad endiselt agendi loogikat ja sõltuvusi, kuigi Foundry haldab majutust.

### 3. Agendi töövood

Mitu agenti (ja tööriista) ühendatakse selgesõnalise juhtvooga graafiks — järjestikused etapid, hargnemised, inimese heakskiidu sõlmed ja püsivad kontrollpunktid, mille saab peatada ja seejärel jätkata. See on Microsoft Agent Frameworki **Workflowsi** võimaluse rakendamine juurutuse skaalal.

- **Kasuta seda, kui** üks ülesanne hõlmab mitut eriotstarbelist agenti või nõuab keskel heakskiiduetappi.
- **Kompromiss**: rohkem liikuvaid osi; vajab orkestreerimistasandi jälgitavust.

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

Agendi juurutamine ei ole ühekordne `push`. See on tsükkel, mis sarnaneb väga tarkvara väljalasketsükliga, sest just see see ongi.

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

Õppetunnist [10](../10-ai-agents-production/README.md) üle võetud põhiidee: **võrguühenduseta hindamine on värav, mitte tagantjärele mõte.** Agendi uut versiooni ei avaldata enne, kui see ületab sinu hindamislävendid. Võrguseire tagasisidestab seejärel päriselus ilmnevad tõrked sinu võrguühenduseta testandmestikku. Selles tsükkel seisnebki.

## Skaleerimisstrateegiad

Agendi skaleerimine erineb olekuta veebi-API skaleerimisest, sest iga päring võib käivitada mitu kulukat mudeli- ja tööriistakutset. Suurema osa koormusest aitavad kanda neli võtet.

**Olekuta päringute käsitlemine.** Ära hoia oma protsessi mälus kasutajapõhist olekut. Salvesta vestluslõimed Foundry lõimede salvestusse või mäluteenusesse, nii et iga eksemplar saaks käsitleda ükskõik millist päringut. See võimaldab horisontaalselt skaleerida — lisa eksemplare, kleepseansse pole vaja.

**Mudeli suunamine.** Iga päring ei vaja kõige võimekamat (ja kõige kallimat) mudelit. Suuna lihtsad päringud — kavatsuse klassifitseerimine, lühikesed faktilised vastused — väikesele ja kiirele mudelile ning jäta suur mudel päriselt arutlemist nõudvate päringute jaoks. Foundry **Model Router** saab seda sinu eest teha või saad ise rakendada lihtsa klassifikaatori. Laboritöös lood ise tehtud versiooni.

**Vastuste vahemällu salvestamine.** Paljud tugipäringud on peaaegu identsed („kuidas parooli lähtestada?”). Salvesta vastused levinud küsimustele vahemällu ja paku neid ilma mudelit üldse kasutamata. Isegi mõõdukas vahemälutabamuste määr vähendab märgatavalt kulu ja latentsust.

**Samaaegsus ja tagasisurve.** Mudelipakkujatel on päringumäärade piirangud. Piira samaaegsete päringute arvu, kasuta eksponentsiaalse viivitusega korduskatseid ja käsitle tõrkeid sujuvalt (järjekorda lisatud vastus „tegeleme sellega” on parem kui 500).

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

## Jälgitavus tootmiskeskkonnas

Sa ei saa hallata seda, mida sa ei näe. Nagu õppetunnis 10 käsitleti, väljastab Microsoft Agent Framework loomupäraselt **OpenTelemetry** jälgi — iga mudelikutse, tööriista käivitamine ja orkestreerimise etapp muutub spaaniks. Tootmiskeskkonnas ekspordid need spaanid Microsoft Foundrysse (või mis tahes OTeliga ühilduvasse taustsüsteemi), et saaksid:

- Jälitada ühe kliendi kaebust algusest lõpuni läbi kõigi mudeli- ja tööriistakutsete.
- Jälgida p50/p95 latentsust ja päringupõhist kulu aja jooksul.
- Saada teavitusi veamäära hüpete ja kulude anomaaliate kohta enne, kui kasutajad (või sinu finantsmeeskond) neid märkavad.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribuudid nagu `customer.tier` ja `routed.model` muudavad jälgede hulga küsimusteks, millele saab vastata („kas ettevõttekliente suunatakse liiga sageli väikesele mudelile?”).

## Kulude optimeerimine

Tootmisagentide kuludes on määravad tokenid. Kolm hooba mõju järjekorras:

1. **Vali sobiva suurusega mudel.** Hindamisvärava läbiv väike mudel on peaaegu alati odavam kui suur mudel, mis samuti värava läbib. Kasuta hindamist, et *tõestada*, et väike mudel on piisavalt hea, selle asemel et ettevaatusest vaikimisi valida kõige suurem mudel.
2. **Suunamine keerukuse järgi.** Nagu eespool — maksa suure mudeli hinda ainult päringute eest, mis vajavad suure mudeli arutlusvõimet.
3. **Kasuta vahemälu aktiivselt.** Odavaim mudelikutse on see, mida sa kunagi ei tee.

Hindamisväravad ja kulude juhtimine on sama põhimõte kahest vaatenurgast: hindamine määrab *kvaliteedi alampiiri*, suunamine ja vahemällu salvestamine aitavad hoida kulud sellele alampiirile võimalikult lähedal.

## Ettevõttekeskkonna juurutamise kaalutlused

**Haldus.** Hostitud agendid pärivad Foundry RBAC-i, sisuturbe ja auditeerimislogimise. Anna igale agendile hallatav identiteet, millel on vaid vajalikud vähimad õigused — teadmistebaasile kirjutuskaitstud juurdepääs, piiratud juurdepääs piletisüsteemi API-le, mitte midagi enamat.

**Inimene otsustusahelas.** Mõned toimingud on liiga olulised, et neid täielikult automatiseerida — raha tagastamine, konto kustutamine, juhtumi edastamine õigusosakonnale. Microsoft Agent Framework toetab **heakskiitu nõudvaid** tööriistu: agent teeb toiminguettepaneku, täitmine peatub, inimene kinnitab või lükkab selle tagasi ning töövoog jätkub. Nägid selle algset lahendust [õppetunnis 6](../06-building-trustworthy-agents/README.md); siin juurutad selle.

**MCP tootmiskeskkonnas.** [MCP](../11-agentic-protocols/README.md) võimaldab agendil kasutada väliseid tööriistu standardse liidese kaudu. Tootmiskeskkonnas käsitle iga MCP-serverit usaldamatu piirina: kinnita serveri versioon, käita seda piiratud õigustega identiteedi all, valideeri selle väljundid ja ära kunagi avalda sellele saladusi. MCP-server on sõltuvus ning sõltuvusi tuleb parandada, auditeerida ja piirata päringumääradega.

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

Need kolm diagrammi — arendus, juurutamine ja käitusaeg — kujutavad sama agenti tema eluea kolmes etapis. Järgnev laboritöö juhendab sind selle loomisel.

## Praktiline laboritöö: tootmiseks valmis klienditoeagent

Ava [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ja tööta see algusest lõpuni läbi. Koostad **Contoso klienditoeagendi**, millesse on sisse ehitatud kõik tootmiskeskkonna jaoks vajalikud lahendused:

1. **Tööriistade kutsumine** — tellimuse oleku vaatamine ja tugipiletite avamine.
2. **RAG** — poliitikaküsimustele vastamine teadmistebaasi põhjal (Azure AI Search, mälus oleva varuvariandiga, et märkmik töötaks ka Searchi ressursita).
3. **Mälu** — kliendi meelespidamine vestluse käigus.
4. **Mudeli suunamine** — keerukuse klassifikaator suunab iga päringu väikesele või suurele mudelile.
5. **Vastuste vahemällu salvestamine** — korduvatele küsimustele vastatakse vahemälust.
6. **Inimese heakskiit** — üle lävendi suurused tagasimaksed peatatakse, kuni inimene need heaks kiidab.
7. **Hindamistorustik** — väike võrguühenduseta testandmestik hindab agenti ja toimib väljalaskeväravana.
8. **Jälgitavus** — OpenTelemetry jälitus iga päringu ümber.

### Läbivaatus

Märkmik on korraldatud nii, et iga tootmisega seotud teema on iseseisev ja käivitatav jaotis. Selle keskmes on suunamist ja vahemällu salvestamist ühendav päringukäsitleja:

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

Väljalaset kaitsva hindamisvärava kood näeb välja selline:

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

Loe iga rida — märkmik hoiab põhikomponendid teadlikult väikesed, et miski ei jääks raamistikukutse taha peidetuks.

## Juurutatud agendi valideerimine suitsutestidega

Ülaltoodud hindamisvärav käivitub sinu agendiobjekti suhtes *võrguühenduseta*. Kui agent on juurutatud hostitud agendina, vajad veel üht, veelgi odavamat kontrolli: **kas juurutatud lõpp-punkt tegelikult vastab?**

„Edukas” juurutamine tõestab vaid seda, et juhtimistasand võttis definitsiooni vastu — see ei tõesta, et agent vastab. Puuduv sõltuvus, vigane mudelisuunamine või aegunud ühendus võib jätta juurutuse roheliseks, kuigi agent ei tagasta midagi. **Suitsutest** avastab selle iga juurutuse korral mõne sekundiga, ilma täieliku hindamise kuluta.

See hoidla sisaldab kasutusvalmis suitsutesti torujuhet, mis põhineb [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHubi tegevusel:

- **Kataloog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sisaldab Contoso tugiagendi viipasid ja kontrolltingimusi (allikatega põhjendatud vastused poliitikaküsimustele, tellimuse otsimine, teemas püsimine ja mitmevoorulise vestluse järjepidevus). Teiste õppetundide agentide kataloogid asuvad selle kõrval — vt [`tests/README.md`](../tests/README.md).
- **Töövoog** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) logib sisse Azure OIDC abil ja saadab iga viiba POST-päringuna agendi Responses-lõpp-punkti; mis tahes kontrolltingimuse nurjumisel märgitakse töö nurjunuks.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Kui agent on juurutatud, käivita see vahekaardil **Actions** ning sisesta oma Foundry projekti lõpp-punkt ja agendi nimi. Federatiivne identiteet pöördub lõpp-punkti poole agenti muutmata: anna sellele roll **Foundry Agent Consumer** agendi tasandil või mitme agendi testimiseks projekti tasandil. Kujutle tasandeid püramiidina: suitsutestid (kas agent on kättesaadav ja vastab?) käivitatakse igal juurutamisel, võrguühenduseta hindamine (kas kvaliteet on väljalaskmiseks piisav?) toimub enne edasiviimist ja võrguühendusega hindamine (kuidas agent päriskasutuses toimib?) toimub pidevalt.

## Teadmiste kontroll

Enne ülesande juurde asumist kontrolli oma teadmisi.

**1. Kui suure osa tootmiskeskkonna agendist moodustab ligikaudu „mudel” ja millest koosneb ülejäänu?**

<details>
<summary>Vastus</summary>

Mudel moodustab süsteemist väiksema osa — sageli nimetatakse suurusjärguks 20%. Ülejäänu on toimimist toetav taristu: majutus ja versioonihaldus, identiteet ja RBAC, väliselt talletatav olek, tõrgete käsitlemine, kulude jälgimine, hindamine ja inimese osalusega kontrollid. Tootmiskeskkonda viimine tähendab peamiselt kõige vajaliku loomist *arutlustsükli ümber* tervikliku süsteemina.
</details>

**2. Millal valida Hosted Agent kliendi majutatava agendi asemel?**

<details>
<summary>Vastus</summary>

Vali majutatud agent, kui soovid säilitada oma raamistiku ja arutlustsükli, kuid lasta Foundryl hallata konteineri majutust, lõpp-punkti, skaleerimist, identiteeti ja jälgitavust. Oma koodi ja sõltuvusi haldad endiselt ise. Vali kliendi majutatav agent, kui see kood peab jääma sinu enda rakenduse protsessi; vali viibaagent, kui soovid, et Foundry haldaks ka orkestreerimist.
</details>

**3. Miks peab skaleeritav agent olema oma protsessi mälus olekuvaba?**

<details>
<summary>Vastus</summary>

Nii saab iga eksemplar teenindada mis tahes päringut, mis võimaldab horisontaalset skaleerimist ilma püsiseanssideta. Kasutajapõhine vestluse olek talletatakse väliselt vestluslõimede hoidlas või mäluteenuses. Kui olek asuks protsessi mälus, kaoks see taaskäivitamisel ja koormust ei saaks vabalt jaotada.
</details>

**4. Millise probleemi lahendab mudelisuunamine ja kuidas on see seotud hindamisega?**

<details>
<summary>Vastus</summary>

Suunamine saadab lihtsad päringud väikesele, odavale ja kiirele mudelile ning jätab suure mudeli tegelikku arutlemist nõudvate ülesannete jaoks, hoides nii latentsust kui ka kulusid kontrolli all. See on seotud hindamisega, sest just hindamine *tõestab* väikese mudeli piisavat kvaliteeti teatud tüüpi päringute jaoks — suunamine ilma hindamiseta on oletamine.
</details>

**5. Mis on „hindamisvärav” ja kus see elutsüklis paikneb?**

<details>
<summary>Vastus</summary>

Hindamisvärav käitab uue agendiversiooni vastu võrguühenduseta testikomplekti ja blokeerib juurutamise, kui läbitud testide osakaal ei ületa seatud lävendit. See paikneb elutsüklis versiooni ja juurutamise vahel, muutes kvaliteedi väljalaske eeltingimuseks, mitte millekski, mida kontrollitakse pärast väljalaset.
</details>

**6. Miks tuleks MCP-serverit käsitleda tootmiskeskkonnas ebausaldusväärse piirina?**

<details>
<summary>Vastus</summary>

Sest see on väline sõltuvus, mille poole agent pöördub. Peaksid selle versiooni fikseerima, käitama seda piiratud õigustega identiteedi all, valideerima selle väljundid, piirama päringusagedust ega tohi sellele kunagi saladusi avaldada — samad põhimõtted kehtivad iga kolmanda osapoole sõltuvuse puhul. Selle väljundid jõuavad agendi arutlusse, seega on nende kontrollimata usaldamine turvarisk.
</details>

**7. Milline üksik muudatus mõjutab tavaliselt tootmiskeskkonna agendi kulusid kõige rohkem ja miks?**

<details>
<summary>Vastus</summary>

Sobiva suurusega mudeli valimine — väikseima mudeli kasutamine, mis siiski läbib hindamisvärava. Kulud sõltuvad peamiselt tokenitest ning kvaliteedinõuetele vastav väiksem mudel on peaaegu alati odavam kui suurem. Vahemällu salvestamine ja suunamine vähendavad kulusid veelgi, kuid õige baasmudeli valikul on kõige suurem vahetu mõju.
</details>

**8. Millist rolli mängivad jälgitavuses span-atribuutide, näiteks `customer.tier` ja `routed.model` väärtused?**

<details>
<summary>Vastus</summary>

Need muudavad toorjäljed vastatavateks äriküsimusteks. Ilma atribuutideta on sul vaid span'ide meri; nendega saad küsida näiteks „kas äriklientide päringuid suunatakse liiga sageli väikesele mudelile?” või „milline mudel töötleb meie kõige aeglasemaid päringuid?”. Atribuudid võimaldavad telemeetriat liigendada sinu tegevuse jaoks oluliste tunnuste järgi.
</details>

## Ülesanne

Võta praktikumis loodud klienditoeagent ja tugevda seda konkreetse kasutusjuhtumi jaoks: **SaaS-ettevõtte tellimuste arvelduse tugiagent.**

Sinu esitatud töö peab sisaldama järgmist:

1. **Asenda tööriistad** arveldusega seotud tööriistadega: `get_subscription_status`, `get_invoice`, ja `issue_credit` (üle $50 suurused kreeditsummad nõuavad inimese heakskiitu).
2. **Lisa kolm RAG-dokumenti** mis käsitlevad ettevõtte tagasimaksepoliitikat, arveldustsüklit ja tühistamispoliitikat.
3. **Laienda hindamiskomplekti** vähemalt kaheksa juhtumini, sealhulgas vähemalt kaks sellist, mis *peaksid* käivitama inimese heakskiidu töövoo, ning kinnita, et hindamisvärav annab õigesti läbimise või nurjumise tulemuse.
4. **Lisa üks kuluaruanne**: pärast kümne eri tüüpi päringu saatmist agendile väljasta, kui mitu suunati väikesele mudelile, kui mitu suurele mudelile ja kui mitmele vastati vahemälust.

Kirjuta lühike lõik (Markdowni lahtris) selgitades, millise mudelisuunamise reegli valisid ja kuidas seda tegeliku liiklusega valideeriksid. Ühest õiget vastust ei ole — hinnatakse seda, kas tootmiskeskkonna aspektid on omavahel sidusalt ühendatud.

## Kokkuvõte

Selles õppetunnis viisid agendi Microsoft Foundry abil prototüübist tootmiskeskkonda:

- Tootmiskeskkonda üleminek puudutab peamiselt mudelit ümbritsevat **toimimist toetavat taristut** — majutust, identiteeti, olekut, tõrgete käsitlemist, kulusid, kvaliteeti ja usaldust.
- Õppisid tundma kolme **juurutusmustrit** — kliendi majutatavad agendid, Hosted Agents ja Agent Workflows — ning seda, millal igaüks sobib.
- Läbisid **agendi elutsükli**, kus võrguühenduseta **hindamine toimib väljalaskeväravana** ja võrguühendusega jälgitavus suunab tõrked tagasi testikomplekti.
- Rakendasid **skaleerimisstrateegiaid** — olekuvaba ülesehitust, mudelisuunamist, vahemällu salvestamist ja piiratud rööpsust — ning sidusid need teemaga **kulude optimeerimine**.
- Lõimisid **ettevõtte tasandi kontrollid**: RBAC, inimese heakskiidu ja tootmiskeskkonnas ohutu MCP-integratsiooni.
- Lõid **tootmiskõlbliku klienditoeagendi** mis ühendab kõik need aspektid käivitatavas koodis.

Järgmises õppetunnis võtad ette vastupidise teekonna: selle asemel et agente pilves skaleerida, tood need *alla* ühe arendaja arvutisse ja käitad neid täielikult kohalikult.

## Lisaressursid

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry dokumentatsioon</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'i ülevaade</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router Microsoft Foundrys</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHubi tegevus</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Eelmine õppetund

[Arvutikasutusagentide loomine (CUA)](../15-browser-use/README.md)

## Järgmine õppetund

[Kohalike tehisintellektiagentide loomine](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->