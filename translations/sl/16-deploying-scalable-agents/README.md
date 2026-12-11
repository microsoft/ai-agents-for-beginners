# Uvajanje razširljivih agentov z Microsoft Foundry

![Uvajanje razširljivih agentov](../../../translated_images/sl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do te točke v tečaju ste zgradili agente, ki se izvajajo na vašem prenosniku, v zvezku, poganja pa jih `az login` in peščica spremenljivk okolja. To je povsem pravi način učenja. Ni pa pravi način za izvajanje agenta, od katerega je ob treh zjutraj odvisnih na tisoče strank.

Ta lekcija obravnava vrzel med »pri meni deluje« in »v produkciji deluje zanesljivo in cenovno ugodno«. To vrzel bomo odpravili z uporabo **Microsoft Foundry** in **Microsoft Foundry Agent Service**, pri tem pa bomo zgradili pravega agenta za podporo strankam z orodji, iskanjem, pomnilnikom, vrednotenjem in spremljanjem.

## Uvod

V tej lekciji bomo obravnavali:

- Razliko med **prototipnim agentom** in **uvedenim agentom**, ter zakaj se prehod večinoma nanaša na vse, kar je *okoli* modela.
- **Vzorce uvajanja** agentov: gostovanje pri odjemalcu, gostovanje v storitvi (gostujoči agenti), orkestracija delovnih tokov.
- Življenjski cikel **agenta** v Microsoft Foundry — ustvarjanje, različice, uvajanje, vrednotenje, opazovanje, umik.
- **Strategije razširjanja**: usmerjanje modelov, predpomnjenje, sočasnost in zasnova brez stanja.
- **Opazljivost** z OpenTelemetry in sledenjem v Foundry.
- **Optimizacija stroškov** z izbiro modela, usmerjanjem in merili za vrednotenje.
- **Premisleki za podjetja**: upravljanje, odobritev človeka in varno izvajanje strežnikov MCP v produkciji.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Izbrati ustrezen vzorec uvajanja za določeno obremenitev agenta.
- Uvesti agenta v Microsoft Foundry Agent Service, tako da bo imel različice, bo upravljan in opazljiv.
- Dodati agentu instrumentacijo za sledenje in vzpostaviti cevovod vrednotenja, ki se izvede pred vsako izdajo.
- Uporabiti usmerjanje modelov in predpomnjenje za obvladovanje zakasnitve in stroškov pri veliki obremenitvi.
- Dodati vrata za človeško odobritev dejanj z velikim tveganjem in varno vključiti strežnik MCP v produkcijsko okolje.

## Predpogoji

Ta lekcija predpostavlja, da ste opravili prejšnje lekcije in da obvladate:

- Izdelavo agentov z [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. lekcija).
- [Uporabo orodij](../04-tool-use/README.md) (4. lekcija) in [agentni RAG](../05-agentic-rag/README.md) (5. lekcija).
- [Pomnilnik agentov](../13-agent-memory/README.md) (13. lekcija) in [agentne protokole / MCP](../11-agentic-protocols/README.md) (11. lekcija).
- [Opazljivost in vrednotenje](../10-ai-agents-production/README.md) (10. lekcija) — ta lekcija neposredno nadgrajuje to znanje.

Potrebovali boste tudi:

- Naročnino na **Azure** in projekt **Microsoft Foundry** z vsaj enim uvedenim klepetalnim modelom.
- Prijavljen v **Azure CLI** v imenik projekta, z vlogo **Foundry User** za projekt. Upoštevajte [navodila za nastavitev tečaja in preverjanje prijave](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ in pakete iz repozitorija [`requirements.txt`](../../../requirements.txt).

Za celoten zvezek zadostujeta ena uvedba in podatki pravilnika v pomnilniku. Če želite preizkusiti dve ravni usmerjanja, nastavite `AZURE_AI_SMALL_MODEL` in `AZURE_AI_LARGE_MODEL` na dejanski imeni uvedb v istem projektu. Če želite uporabiti izbirni Azure AI Search, navedite oba `AZURE_SEARCH_SERVICE_ENDPOINT` in ključ za poizvedbe samo za branje v `AZURE_SEARCH_API_KEY`. Obstoječi indeks (`contoso-policies`, ali `AZURE_SEARCH_INDEX_NAME`) mora vsebovati besedilo pravilnikov, po katerem je mogoče iskati, in ga vrniti v polju `content` . Zvezek poizveduje po indeksu; ne ustvari ga in vanj ne naloži podatkov.

## Od prototipa do produkcije: kaj se v resnici spremeni

Prototipni in produkcijski agent si delita isto osnovno zanko — sklepanje, klicanje orodij, odgovarjanje. Spremeni se vse, kar obdaja to zanko. Model predstavlja morda 20 % produkcijskega agenta; preostalih 80 % je operativno ogrodje.

| Vidik | Prototip | Produkcija |
| --- | --- | --- |
| **Gostovanje** | Deluje v vašem zvezku | Deluje kot gostovana storitev z različicami in postopnim uvajanjem |
| **Identiteta** | Vaš `az login` žeton | Upravljana identiteta z omejenim RBAC |
| **Stanje** | V pomnilniku, izgubljeno ob ponovnem zagonu | Zunanje shranjeno (shramba niti, storitev pomnilnika) |
| **Napaka** | Vidite sled izvajanja | Ponovni poskusi, nadomestne možnosti, čakalna vrsta za neuspešna sporočila, opozorila |
| **Stroški** | »Saj stane le nekaj centov« | Spremljani za vsako zahtevo, usmerjani, predpomnjeni, omejeni s proračunom |
| **Kakovost** | Rezultat preverite na oko | Samodejno ovrednotena pred vsako izdajo |
| **Zaupanje** | Odobrite vsako dejanje | Pravilnik + človek v zanki za tvegana dejanja |

Imejte to tabelo v mislih. Vsak spodnji razdelek ustreza eni od teh vrstic.

## Vzorci uvajanja agentov

Uporabljali boste tri vzorce, pogosto v kombinaciji.

Preden izberete produkcijsko izvajalno okolje, primerjajte [vrste Microsoftovih agentov na kratko v 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Izberite pozivnega agenta Foundry, kadar zadostujejo model, navodila in orodja, ali gostujočega agenta, kadar potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov. Pozivni agent z ogrodjem Microsoft Copilot (v predogledu) omogoča upravljano večstopenjsko delo z datotekami, orodji in veščinami, vendar Microsoft tega predogleda ne priporoča za produkcijske obremenitve. Ogrodje je izbira izvajalnega okolja za pozivnega agenta, ne ločena vrsta agenta.

### 1. Agenti, gostovani pri odjemalcu

Objekt agenta je znotraj *vašega* procesa aplikacije. Vaša koda neposredno kliče ponudnika modela; zanka sklepanja se izvaja v vaši storitvi. Tako so delovale vse prejšnje lekcije.

- **Uporabite ga, kadar** potrebujete popoln nadzor nad zanko, prilagojeno vmesno programsko opremo ali vdelujete agenta v obstoječe zaledje.
- **Kompromis**: sami skrbite za razširjanje, stanje in odpornost.

### 2. Gostujoči agenti (Foundry Agent Service)

Svojo kodo agenta in ogrodje zapakirajte v vsebnik. Vaša koda upravlja zanko sklepanja in orkestracijo; Foundry izvaja vsebnik ter zagotavlja končno točko, identiteto, razširjanje in opazljivost. To se razlikuje od pozivnega agenta, pri katerem Foundry upravlja tudi orkestracijo.

- **Uporabite ga, kadar** potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov z gostovanjem, ki ga upravlja Foundry.
- **Kompromis**: še vedno vzdržujete logiko agenta in odvisnosti, čeprav Foundry upravlja gostovanje.

### 3. Delovni tokovi agentov

Več agentov (in orodij) je sestavljenih v graf z izrecnim potekom nadzora — zaporednimi koraki, razvejanjem, vozlišči za človeško odobritev in trajnimi kontrolnimi točkami, ki lahko ustavijo in nadaljujejo izvajanje. To je zmožnost Microsoft Agent Framework **Workflows** uporabljena pri uvajanju v velikem obsegu.

- **Uporabite ga, kadar** posamezna naloga vključuje več specializiranih agentov ali zahteva korak odobritve na sredini.
- **Kompromis**: več sestavnih delov; potrebna je opazljivost na ravni orkestracije.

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

## Življenjski cikel agenta v Microsoft Foundry

Uvajanje agenta ni enkraten `push`. Gre za zanko, ki je zelo podobna ciklu izdaje programske opreme, saj točno to tudi je.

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

Ključna zamisel, povzeta po [10. lekciji](../10-ai-agents-production/README.md): **je, da je vrednotenje brez povezave vrata, ne pa nekaj, čemur se posvetimo šele naknadno.** Nova različica agenta ni izdana, dokler ne doseže vaših pragov vrednotenja. Sprotna opazljivost nato prenese napake iz resničnega sveta nazaj v nabor testov brez povezave. To je celotna zanka.

## Strategije razširjanja

Razširjanje agenta se razlikuje od razširjanja spletnega API-ja brez stanja, saj lahko vsaka zahteva sproži več dragih klicev modela in orodij. Večino obremenitve obvladajo štiri tehnike.

**Obravnava zahtev brez stanja.** V pomnilniku procesa ne hranite stanja posameznih uporabnikov. Pogovorne niti shranjujte v shrambi niti Foundry ali storitvi pomnilnika, da lahko katerikoli primerek obdela katerokoli zahtevo. Tako omogočite vodoravno razširjanje — dodate primerke, brez lepljivih sej.

**Usmerjanje modelov.** Vsaka zahteva ne potrebuje vašega najzmogljivejšega (in najdražjega) modela. Preproste zahteve — razvrščanje namena, kratki stvarni odgovori — usmerite k majhnemu, hitremu modelu, velik model pa prihranite za pravo sklepanje. Foundryjev **Model Router** lahko to opravi namesto vas, lahko pa sami izdelate preprost klasifikator. V praktični vaji boste izdelali različico po lastni meri.

**Predpomnjenje odgovorov.** Številna vprašanja za podporo so skoraj enaka (»Kako ponastavim geslo?«). Odgovore na pogosta vprašanja predpomnite in jih posredujte, ne da bi sploh poklicali model. Že zmerna stopnja zadetkov predpomnilnika občutno zmanjša stroške in zakasnitev.

**Sočasnost in uravnavanje zaledja.** Ponudniki modelov imajo omejitve hitrosti. Omejite sočasnost, uporabite ponovne poskuse z eksponentnim podaljševanjem čakanja in ob napakah poskrbite za eleganten odziv (vrstni odgovor »že urejamo« je boljši od napake 500).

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

## Opazljivost v produkciji

Ne morete upravljati s tem, česar ne vidite. Kot je bilo obravnavano v 10. lekciji, Microsoft Agent Framework izvorno ustvarja **OpenTelemetry** sledi — vsak klic modela, priklic orodja in korak orkestracije postane razpon. V produkciji te razpone izvozite v Microsoft Foundry (ali katerokoli zaledno storitev, združljivo z OTel) da lahko:

- Sledite posamezni pritožbi stranke od začetka do konca prek vseh klicev modelov in orodij.
- Spremljate zakasnitev p50/in p95 ter stroške na zahtevo skozi čas.
- Opozorite na skoke stopnje napak in nepravilnosti v stroških, še preden jih opazijo vaši uporabniki (ali vaša finančna ekipa) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributi, kot sta `customer.tier` in `routed.model` spremenijo množico sledi v podatke, na podlagi katerih lahko odgovorite na vprašanja (»Ali so poslovne stranke prepogosto usmerjene k majhnemu modelu?«).

## Optimizacija stroškov

V produkcijskih agentih stroške večinoma povzročajo žetoni. Trije vzvodi po vrstnem redu vpliva:

1. **Izberite model ustrezne velikosti.** Majhen model, ki prestane vaš prag vrednotenja, je skoraj vedno cenejši od velikega, ki ga prav tako prestane. Z vrednotenjem *dokažite* da je majhen model dovolj dober, namesto da bi iz previdnosti privzeli največji model.
2. **Usmerjajte glede na zahtevnost.** Kot zgoraj — cene velikih modelov plačujte samo za zahteve, ki potrebujejo sklepanje z velikim modelom.
3. **Veliko uporabljajte predpomnjenje.** Najcenejši klic modela je tisti, ki ga sploh ne opravite.

Merila za vrednotenje in nadzor stroškov so isti pristop, obravnavan z dveh zornih kotov: vrednotenje določi *spodnjo mejo kakovosti*, usmerjanje in predpomnjenje pa poskrbita, da so vaši *stroški* čim bliže tej spodnji meji.

## Premisleki pri uvajanju v podjetjih

**Upravljanje.** Gostujoči agenti podedujejo Foundryjev RBAC, varnost vsebine in beleženje revizijskih sledi. Vsakemu agentu dodelite upravljano identiteto z najmanjšimi potrebnimi dovoljenji — dostopom samo za branje do baze znanja, omejenim dostopom do API-ja za upravljanje zahtevkov in nič več.

**Človek v zanki.** Nekatera dejanja so preveč pomembna, da bi jih v celoti avtomatizirali — izplačilo vračila, izbris računa, posredovanje pravni ekipi. Microsoft Agent Framework podpira orodja, ki zahtevajo **odobritev** : agent predlaga dejanje, izvajanje se zaustavi, človek ga odobri ali zavrne, nato pa se potek dela nadaljuje. Osnovni mehanizem ste spoznali v [6. lekciji](../06-building-trustworthy-agents/README.md); tukaj ga uvedete.

**MCP v produkciji.** [MCP](../11-agentic-protocols/README.md) omogoča agentu uporabo zunanjih orodij prek standardnega vmesnika. V produkciji obravnavajte vsak strežnik MCP kot nezaupanja vredno mejo: zaklenite različico strežnika, izvajajte ga z omejeno identiteto, preverjajte njegove izhode in mu nikoli ne razkrivajte skrivnosti. Strežnik MCP je odvisnost, odvisnosti pa je treba posodabljati, revidirati in omejevati njihovo hitrost.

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

Ti trije diagrami — razvoj, uvajanje, izvajanje — prikazujejo istega agenta v treh življenjskih obdobjih. V nadaljevanju boste v praktični vaji korak za korakom izdelali tega agenta.

## Praktična vaja: produkcijsko pripravljen agent za podporo strankam

Odprite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) in jo izvedite od začetka do konca. Sestavili boste **agenta za podporo strankam Contoso** z vključenimi vsemi produkcijskimi vidiki:

1. **Klicanje orodij** — preverjanje stanja naročila in odpiranje zahtevkov za podporo.
2. **RAG** — odgovarjanje na vprašanja o pravilnikih iz baze znanja (Azure AI Search, z nadomestno možnostjo s podatki v pomnilniku, tako da se zvezek zažene tudi brez vira Search).
3. **Pomnilnik** — pomnjenje stranke med posameznimi deli pogovora.
4. **Usmerjanje modelov** — klasifikator zahtevnosti vsako zahtevo usmeri k majhnemu ali velikemu modelu.
5. **Predpomnjenje odgovorov** — ponavljajoča se vprašanja se obravnavajo iz predpomnilnika.
6. **Človeška odobritev** — vračila nad določenim pragom čakajo na odobritev človeka.
7. **Cevovod vrednotenja** — majhen nabor testov brez povezave oceni agenta in služi kot merilo za izdajo.
8. **Opazljivost** — sledenje z OpenTelemetry za vsako zahtevo.

### Voden ogled

Zvezek je urejen tako, da je vsak produkcijski vidik samostojen razdelek, ki ga je mogoče zagnati. Njegovo jedro je obravnavalnik zahtev, ki združuje usmerjanje in predpomnjenje:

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

Vrata za vrednotenje, ki varujejo izdajo, so videti takole:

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

Preberite vsako vrstico — v zvezku so osnovni mehanizmi namenoma preprosti, da se nič ne skriva za klicem ogrodja.

## Preverjanje uvedenega agenta s preskusi delovanja

Zgornja vrata za vrednotenje se izvajajo *brez povezave* z objektom vašega agenta. Ko je agent uveden kot gostujoči agent, potrebujete še en, še cenejši preizkus: **ali uvedena končna točka dejansko odgovarja?**

Uspešna »uvedba« dokazuje le, da je nadzorna ravnina sprejela definicijo — ne pa, da se agent odziva. Zaradi manjkajoče odvisnosti, napačnega usmerjanja modela ali potekle povezave je lahko uvedba označena zeleno, a ne vrne ničesar. A **preizkus delovanja** to odkrije v nekaj sekundah ob vsaki uvedbi, ne da bi bilo treba plačati za celovito vrednotenje.

To skladišče vsebuje pripravljen cevovod za preizkus delovanja, zgrajen na osnovi [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) vsebuje pozive in trditve za preverjanje agenta za podporo Contoso (utemeljene odgovore o pravilnikih, iskanje naročil, ohranjanje teme in neprekinjenost pogovora v več izmenjavah). Katalogi za agente drugih lekcij so shranjeni poleg njega — glejte [`tests/README.md`](../tests/README.md).
- **Potek dela** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se prijavi z Azure OIDC in pošlje vsak poziv z metodo POST na končno točko Responses agenta; opravilo ne uspe, če katera koli trditev za preverjanje ni izpolnjena.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Zaženite ga na zavihku **Actions** ko uvedete agenta, in navedite končno točko projekta Foundry ter ime agenta. Zvezna identiteta pokliče končno točko, ne da bi spreminjala agenta: dodelite ji vlogo **Foundry Agent Consumer** za agenta ali za projekt, če želite preizkusiti več agentov. Plasti si predstavljajte kot piramido: preizkusi delovanja preverjajo (ali je agent dosegljiv in se odziva?) se izvajajo ob vsaki uvedbi, vrednotenje brez povezave preverja (ali je dovolj dober za izdajo?) se izvede pred promocijo, vrednotenje v živo pa preverja (kako se obnese v dejanskem okolju?) in se izvaja neprekinjeno.

## Preverjanje znanja

Preden nadaljujete k nalogi, preverite svoje razumevanje.

**1. Kolikšen del produkcijskega agenta približno predstavlja »model« in kaj sestavlja preostanek?**

<details>
<summary>Odgovor</summary>

Model je le manjši del sistema — pogosto se navaja, da predstavlja približno 20 %. Preostanek je operativno ogrodje: gostovanje in upravljanje različic, identiteta in RBAC, zunanje shranjeno stanje, obravnava napak, spremljanje stroškov, vrednotenje ter nadzor človeka v zanki. Prehod v produkcijo je večinoma namenjen izgradnji vsega *okoli* zanke sklepanja.
</details>

**2. Kdaj bi izbrali gostujočega agenta namesto agenta, ki gostuje pri odjemalcu?**

<details>
<summary>Odgovor</summary>

Gostujočega agenta izberite, ko želite ohraniti svoje ogrodje in zanko sklepanja, medtem ko Foundry upravlja gostovanje vsebnika, končno točko, prilagajanje obsega, identiteto in opazljivost. Svojo kodo in odvisnosti še vedno vzdržujete sami. Agenta, ki gostuje pri odjemalcu, izberite, ko mora ta koda ostati v procesu vaše aplikacije; agenta s pozivom izberite, ko želite, da Foundry upravlja tudi orkestracijo.
</details>

**3. Zakaj mora biti agent, ki ga je mogoče prilagajati obsegu, v svojem pomnilniku procesa brez stanja?**

<details>
<summary>Odgovor</summary>

Tako lahko kateri koli primerek obravnava katero koli zahtevo, kar omogoča vodoravno prilagajanje obsega brez vezanih sej. Stanje pogovora posameznega uporabnika se shrani zunaj procesa, v shrambi niti ali storitvi pomnilnika. Če bi bilo stanje v pomnilniku procesa, bi ga ob ponovnem zagonu izgubili in bremena ne bi mogli poljubno porazdeljevati.
</details>

**4. Katero težavo rešuje usmerjanje modelov in kako je povezano z vrednotenjem?**

<details>
<summary>Odgovor</summary>

Usmerjanje pošilja preproste zahteve majhnemu, poceni in hitremu modelu, večji model pa prihrani za zahtevnejše sklepanje ter tako obvladuje zakasnitev in stroške. Povezano je z vrednotenjem, ker vrednotenje *dokazuje* da je majhen model dovolj dober za določeno skupino zahtev — usmerjanje brez vrednotenja je ugibanje.
</details>

**5. Kaj je »prehod vrednotenja« in kje v življenjskem ciklu se nahaja?**

<details>
<summary>Odgovor</summary>

Prehod vrednotenja izvede nabor preskusov brez povezave z novo različico agenta in blokira uvedbo, če stopnja uspešnosti ne doseže praga. V življenjskem ciklu je med »različico« in »uvedbo«, zaradi česar je kakovost pogoj za izdajo, namesto da bi jo preverjali šele po izdaji.
</details>

**6. Zakaj je treba strežnik MCP v produkciji obravnavati kot nezaupanja vredno mejo?**

<details>
<summary>Odgovor</summary>

Ker gre za zunanjo odvisnost, ki jo pokliče vaš agent. Pripnite njeno različico, zaženite jo z omejeno identiteto, preverjajte njene izhode, omejite število zahtev in ji nikoli ne razkrivajte skrivnosti — uporabite enako skrbnost kot pri kateri koli odvisnosti tretje osebe. Njeni izhodi vplivajo na sklepanje vašega agenta, zato je zaupanje brez preverjanja varnostno tveganje.
</details>

**7. Katera posamezna sprememba običajno najbolj vpliva na stroške produkcijskega agenta in zakaj?**

<details>
<summary>Odgovor</summary>

Izbira modela ustrezne velikosti — uporaba najmanjšega modela, ki še vedno prestane vaš prehod vrednotenja. Stroške določajo predvsem žetoni, manjši model, ki dosega zahtevano kakovost, pa je skoraj vedno cenejši od večjega. Predpomnjenje in usmerjanje nato stroške še dodatno zmanjšata, vendar ima izbira ustreznega osnovnega modela največji neposredni učinek.
</details>

**8. Kakšno vlogo imajo atributi razponov, kot sta `customer.tier` in `routed.model` pri opazljivosti?**

<details>
<summary>Odgovor</summary>

Surove sledi spremenijo v poslovna vprašanja, na katera je mogoče odgovoriti. Brez atributov imate pred sabo steno razponov; z njimi lahko vprašate: »Ali so stranke v podjetjih prepogosto usmerjene k majhnemu modelu?« ali »Kateri model obravnava naše najpočasnejše zahteve?« Z atributi lahko telemetrijo razčlenite po vidikih, ki so pomembni za vaše delovanje.
</details>

## Naloga

Vzemite agenta za podporo strankam iz laboratorijske vaje in ga prilagodite za konkreten scenarij: **agenta za podporo pri naročninah in obračunavanju za podjetje SaaS.**

Oddaja naj vsebuje:

1. **Zamenjajte orodja** z ustreznimi za obračunavanje: `get_subscription_status`, `get_invoice`, in `issue_credit` (dobropisi nad $50 $ zahtevajo odobritev človeka).
2. **Dodajte tri dokumente RAG** o pravilniku podjetja za vračila, obračunskem ciklu in pravilniku o preklicu.
3. **Razširite nabor vrednotenja** na vsaj osem primerov, vključno z vsaj dvema, ki bi morala *sprožiti* pot odobritve človeka, in potrdite, da prehod vrednotenja pravilno odobri ali zavrne rezultate.
4. **Dodajte eno poročilo o stroških**: Po izvedbi desetih raznolikih poizvedb prek agenta izpišite, koliko jih je bilo obdelanih z majhnim modelom, koliko z velikim in koliko jih je bilo postreženih iz predpomnilnika.

Napišite kratek odstavek (v celici Markdown) in pojasnite, katero pravilo za usmerjanje modelov ste izbrali ter kako bi ga preverili z dejanskim prometom. Ni enega samega pravilnega odgovora — ocenjevalo se bo, ali so produkcijski vidiki smiselno povezani.

## Povzetek

V tej lekciji ste agenta s pomočjo Microsoft Foundry premaknili od prototipa do produkcije:

- Prehod v produkcijo se večinoma vrti okoli **operativnega ogrodja** okoli modela — gostovanja, identitete, stanja, obravnave napak, stroškov, kakovosti in zaupanja.
- Spoznali ste tri **vzorce uvedbe** — gostovanje pri odjemalcu, gostujoče agente in poteke dela agentov — ter kdaj je kateri primeren.
- Spremljali ste **življenjski cikel agenta**, in videli, kako vrednotenje brez povezave **deluje kot prehod za izdajo** ter kako opazljivost v živo vrača napake v nabor preskusov.
- Uporabili ste **strategije prilagajanja obsega** — zasnovo brez stanja, usmerjanje modelov, predpomnjenje in omejeno sočasnost — ter jih povezali z **optimizacijo stroškov**.
- Vzpostavili ste **podjetniške kontrole**: RBAC, odobritev človeka v zanki in varno integracijo MCP za produkcijo.
- Zgradili ste **produkcijsko pripravljenega agenta za podporo strankam** ki vse te vidike povezuje v izvajljivi kodi.

V naslednji lekciji se odpravite v nasprotno smer: namesto da bi agente razširili v oblak, jih boste prenesli *lokalno* na en sam računalnik razvijalca in jih izvajali povsem lokalno.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pregled storitve Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Ste pripravljeni na izdajo?

Spoznali ste operativno ogrodje produkcijskega agenta: vzorce uvedbe, prehode vrednotenja, opazljivost, nadzor stroškov in zaščitne ukrepe za podjetja. Lekciji 17 in 18 nadaljujeta tečaj z lokalnimi agenti in varnostjo agentov. Če želite ločeno, celovito pot do produkcije, ki te prakse združuje na enem agentu, si oglejte:

**[Gradnja agentov UI od začetka do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je zasnovan tako, da mu sledite po vrsti in uporabljate en primer: agenta za **uvajanje razvijalcev**. Skozi celoten življenjski cikel tega agenta boste spoznali:

- **Načrtovanje**, in nato **izgradnjo** z ogrodjem Microsoft Agent Framework.
- **Vrednotenje** v Microsoft Foundry po enakem načelu prehoda za izdajo, kot ste ga uporabili v tej lekciji.
- **Uvedbo** kot gostujočega agenta in pripravo na produkcijo: upravljanje, pomnilnik, nabor orodij prek MCP in A2A.

Tečaj povezuje produkcijske vidike, obravnavane tukaj, skozi celoten življenjski cikel enega agenta.

## Prejšnja lekcija

[Gradnja agentov za upravljanje računalnika (CUA)](../15-browser-use/README.md)

## Naslednja lekcija

[Ustvarjanje lokalnih agentov UI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->