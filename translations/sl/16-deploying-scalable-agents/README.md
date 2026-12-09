# Uvajanje razširljivih agentov z Microsoft Foundry

![Uvajanje razširljivih agentov](../../../translated_images/sl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do te točke v tečaju ste zgradili agente, ki se izvajajo na vašem prenosniku, v zvezku, poganja pa jih `az login` in peščica spremenljivk okolja. To je natanko pravi način za učenje. Ni pa pravi način za izvajanje agenta, od katerega je ob treh zjutraj odvisnih na tisoče strank.

Ta lekcija govori o razliki med »deluje na mojem računalniku« in »v produkciji deluje zanesljivo in po dostopni ceni«. To razliko bomo odpravili z **Microsoft Foundry** in **Microsoft Foundry Agent Service**, in sicer tako, da bomo zgradili pravega agenta za podporo strankam, ki uporablja orodja, pridobivanje podatkov, pomnilnik, vrednotenje in spremljanje.

## Uvod

V tej lekciji bomo obravnavali:

- Razliko med **prototipnim agentom** in **uvedenim agentom** ter razlog, zakaj je prehod večinoma povezan z vsem, kar je *okoli* modela.
- **Vzorce uvajanja** agentov: gostovanje pri odjemalcu, gostovanje v storitvi (gostovani agenti) in orkestracija delovnih tokov.
- **Življenjski cikel agenta** v Microsoft Foundry — ustvarjanje, različice, uvajanje, vrednotenje, opazovanje in upokojitev.
- **Strategije razširjanja**: usmerjanje modelov, predpomnjenje, sočasnost in brezstanje.
- **Opazljivost** z OpenTelemetry in sledenjem v Foundry.
- **Optimizacija stroškov** z izbiro modelov, usmerjanjem in vrati za vrednotenje.
- **Premisleki za podjetja**: upravljanje, človeška odobritev in varno izvajanje strežnikov MCP v produkciji.

## Učni cilji

Po zaključku te lekcije boste znali:

- Izbrati pravi vzorec uvajanja za določeno delovno obremenitev agenta.
- Uvesti agenta v Microsoft Foundry Agent Service, tako da bo imel različice, upravljanje in opazljivost.
- Instrumentirati agenta za sledenje in vzpostaviti cevovod vrednotenja, ki se zažene pred vsako izdajo.
- Uporabiti usmerjanje modelov in predpomnjenje za nadzor zakasnitev in stroškov pri velikem obsegu.
- Dodati vrata za človeško odobritev za dejanja z visokim tveganjem in varno vključiti strežnik MCP v produkcijo.

## Pogoji

Ta lekcija predpostavlja, da ste opravili prejšnje lekcije in da vam je znano:

- Gradnja agentov z [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcija 14).
- [Uporaba orodij](../04-tool-use/README.md) (lekcija 4) in [agentski RAG](../05-agentic-rag/README.md) (lekcija 5).
- [Pomnilnik agentov](../13-agent-memory/README.md) (lekcija 13) in [agentski protokoli / MCP](../11-agentic-protocols/README.md) (lekcija 11).
- [Opazljivost in vrednotenje](../10-ai-agents-production/README.md) (lekcija 10) — ta lekcija neposredno nadgrajuje to znanje.

Potrebovali boste tudi:

- **Naročnino Azure** in **projekt Microsoft Foundry** z vsaj enim uvedenim pogovornim modelom.
- **Azure CLI**, prijavljen v imenik projekta, z vlogo **Foundry User** v projektu. Upoštevajte [navodila za nastavitev tečaja in preverjanje prijave](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ in pakete v repozitoriju [`requirements.txt`](../../../requirements.txt).

Za celoten zvezek zadostujeta ena uvedba in podatki pravilnika v pomnilniku. Če želite preizkusiti dve ravni usmerjanja, nastavite `AZURE_AI_SMALL_MODEL` in `AZURE_AI_LARGE_MODEL` na dejanska imena uvedb v istem projektu. Za izbirno storitev Azure AI Search navedite tako `AZURE_SEARCH_SERVICE_ENDPOINT` kot tudi ključ samo za branje poizvedb v `AZURE_SEARCH_API_KEY`. Obstoječi indeks (`contoso-policies` ali `AZURE_SEARCH_INDEX_NAME`) mora vsebovati besedilo pravilnika, po katerem je mogoče iskati, in ga vrniti v polju `content`, ki je na voljo za pridobivanje. Zvezek poizveduje po indeksu; ne ustvari ga in vanj ne vnaša podatkov.

## Od prototipa do produkcije: kaj se dejansko spremeni

Prototipni agent in produkcijski agent imata isto osnovno zanko — sklepanje, klicanje orodij, odgovarjanje. Spremeni se vse, kar to zanko obdaja. Model je morda 20 % produkcijskega agenta; drugih 80 % predstavlja operativni ogrodni sistem.

| Vidik | Prototip | Produkcija |
| --- | --- | --- |
| **Gostovanje** | Izvaja se v vašem zvezku | Izvaja se kot gostovana storitev z različicami in postopnim uvajanjem |
| **Identiteta** | Vaš žeton `az login` | Upravljana identiteta z omejenimi pravicami RBAC |
| **Stanje** | V pomnilniku, izgubi se ob ponovnem zagonu | Zunanje shranjeno (shramba niti, storitev pomnilnika) |
| **Napaka** | Vidite sled sklada | Ponovni poskusi, nadomestne možnosti, čakalna vrsta za neuspešna sporočila, opozorila |
| **Stroški** | »Stane nekaj centov« | Sledenje za vsako zahtevo, usmerjanje, predpomnjenje, proračunske omejitve |
| **Kakovost** | Izhod preverite na oko | Samodejno vrednotenje pred vsako izdajo |
| **Zaupanje** | Odobrite vsako dejanje | Pravilnik + človek v zanki za tvegana dejanja |

Upoštevajte to tabelo. Vsak spodnji razdelek se navezuje na eno od teh vrstic.

## Vzorci uvajanja agentov

Uporabljali boste tri vzorce, pogosto v kombinaciji.

Preden izberete izvajalno okolje za produkcijo, primerjajte [vrste agentov Microsoft na kratko v lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Izberite pozivnega agenta Foundry, če zadostujejo model, navodila in orodja, ali gostovanega agenta, če potrebujete lasten ogrodni sistem, stanje, vmesno programsko opremo ali orkestracijo več agentov. Pozivni agent s programom Microsoft Copilot (predogled) omogoča upravljano večstopenjsko delo z datotekami, orodji in veščinami, vendar Microsoft tega predogleda ne priporoča za produkcijske delovne obremenitve. Program je izbira izvajalnega okolja za pozivnega agenta, ne ločena vrsta agenta.

### 1. Agenti, gostovani pri odjemalcu

Objekt agenta je znotraj procesa *vaše* aplikacije. Vaša koda neposredno kliče ponudnika modela; zanka sklepanja se izvaja v vaši storitvi. Tako so delovale vse prejšnje lekcije.

- **Uporabite ga, kadar** potrebujete popoln nadzor nad zanko, lastno vmesno programsko opremo ali agenta vdelujete v obstoječo zaledno storitev.
- **Kompromis**: sami skrbite za razširjanje, stanje in odpornost.

### 2. Gostovani agenti (Foundry Agent Service)

Svojo kodo agenta in ogrodni sistem zapakirajte v vsebnik. Vaša koda skrbi za zanko sklepanja in orkestracijo; Foundry izvaja vsebnik ter zagotavlja končno točko, identiteto, razširjanje in opazljivost. To se razlikuje od pozivnega agenta, pri katerem Foundry skrbi tudi za orkestracijo.

- **Uporabite ga, kadar** potrebujete lasten ogrodni sistem, stanje, vmesno programsko opremo ali orkestracijo več agentov z gostovanjem, ki ga upravlja Foundry.
- **Kompromis**: še vedno vzdržujete logiko in odvisnosti agenta, čeprav Foundry upravlja gostovanje.

### 3. Delovni tokovi agentov

Več agentov (in orodij) se združi v graf z izrecnim krmilnim tokom — zaporednimi koraki, razvejanjem, vozlišči za človeško odobritev ter trajnimi kontrolnimi točkami, kjer se lahko izvajanje ustavi in nadaljuje. To je zmožnost **Workflows** v Microsoft Agent Framework, uporabljena pri uvajanju v velikem obsegu.

- **Uporabite ga, kadar** posamezna naloga obsega več specializiranih agentov ali zahteva vmesni korak odobritve.
- **Kompromis**: več gibljivih delov; potrebna je opazljivost na ravni orkestracije.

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

Uvajanje agenta ni enkratni `push`. Gre za zanko, ki je zelo podobna ciklu izdaje programske opreme, ker to tudi je.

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

Ključna zamisel, povzeta po [lekciji 10](../10-ai-agents-production/README.md): **vrednotenje brez povezave je vrata, ne naknadna misel.** Nova različica agenta ni izdana, če ne doseže vaših pragov vrednotenja. Spletna opazljivost nato vrne napake iz resničnega sveta v vaš nabor testov brez povezave. To je celotna zanka.

## Strategije razširjanja

Razširjanje agenta se razlikuje od razširjanja spletnega API-ja brez stanja, saj lahko vsaka zahteva sproži več dragih klicev modela in orodij. Večino obremenitve obvladujejo štiri tehnike.

**Obravnava zahtev brez stanja.** V pomnilniku procesa ne hranite stanja posameznih uporabnikov. Pogovorne niti shranjujte v shrambi niti Foundry ali storitvi pomnilnika, da lahko kateri koli primerek obdela katero koli zahtevo. Tako omogočite vodoravno razširjanje — dodajanje primerkov brez sej, vezanih na določen primerek.

**Usmerjanje modelov.** Vsaka zahteva ne potrebuje vašega najzmogljivejšega (in najdražjega) modela. Preproste zahteve — razvrščanje namenov, kratki stvarni odgovori — usmerite k majhnemu in hitremu modelu, velik model pa prihranite za primere, ki resnično zahtevajo sklepanje. Foundryjev **Model Router** lahko to opravi namesto vas, lahko pa sami uvedete lahek klasifikator. Različico po meri boste izdelali v praktični vaji.

**Predpomnjenje odgovorov.** Številna vprašanja za podporo so skoraj enaka (»kako ponastavim geslo?«). Odgovore na pogosta vprašanja shranite v predpomnilnik in jih posredujte brez klica modela. Že zmerna stopnja zadetkov v predpomnilniku občutno zmanjša stroške in zakasnitev.

**Sočasnost in povratni pritisk.** Ponudniki modelov imajo omejitve hitrosti. Omejite sočasnost, uporabite ponovne poskuse z eksponentnim zamikom in poskrbite za nadzorovano obravnavo napak (odgovor »že rešujemo« v čakalni vrsti je boljši od napake 500).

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

Ne morete upravljati nečesa, česar ne vidite. Kot smo obravnavali v lekciji 10, Microsoft Agent Framework izvorno ustvarja sledi **OpenTelemetry** — vsak klic modela, priklic orodja in korak orkestracije postane razpon. V produkciji te razpone izvozite v Microsoft Foundry (ali katero koli zaledno storitev, združljivo z OTel), da lahko:

- Sledite posamezni pritožbi stranke od začetka do konca prek vsakega klica modela in orodja.
- Sčasoma spremljate zakasnitev p50/p95 in stroške na zahtevo.
- Nastavite opozorila za nenadne poraste števila napak in odstopanja stroškov, še preden jih opazijo uporabniki (ali vaša finančna ekipa).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributi, kot sta `customer.tier` in `routed.model`, spremenijo množico sledi v vprašanja, na katera lahko odgovorite (»ali se poslovne stranke prepogosto usmerjajo k majhnemu modelu?«).

## Optimizacija stroškov

Stroške produkcijskih agentov večinoma predstavljajo žetoni. Trije vzvodi po vrstnem redu vpliva:

1. **Izberite primerno velik model.** Majhen model, ki prestane vaša vrata za vrednotenje, je skoraj vedno cenejši od velikega, ki jih prav tako prestane. Z vrednotenjem *dokažite*, da je majhen model dovolj dober, namesto da iz previdnosti privzeto izberete največjega.
2. **Usmerjajte glede na zahtevnost.** Kot zgoraj — ceno velikega modela plačujte samo za zahteve, ki zahtevajo sklepanje z velikim modelom.
3. **Intenzivno uporabljajte predpomnjenje.** Najcenejši klic modela je tisti, ki ga sploh ne izvedete.

Vrata za vrednotenje in nadzor stroškov sta ista disciplina, gledana z dveh vidikov: vrednotenje vam pove *najnižjo sprejemljivo kakovost*, usmerjanje in predpomnjenje pa poskrbita, da so vaši *stroški* čim bližje tej spodnji meji.

## Premisleki pri uvajanju v podjetjih

**Upravljanje.** Gostovani agenti podedujejo Foundryjev RBAC, varnost vsebine in beleženje revizij. Vsakemu agentu dodelite upravljano identiteto z najmanjšimi potrebnimi pravicami — dostopom samo za branje do zbirke znanja, omejenim dostopom do API-ja za zahtevke in ničemer več.

**Človek v zanki.** Nekatera dejanja so preveč pomembna, da bi jih povsem avtomatizirali — izdaja vračila denarja, brisanje računa, predaja pravni ekipi. Microsoft Agent Framework podpira orodja, ki **zahtevajo odobritev**: agent predlaga dejanje, izvajanje se zaustavi, človek ga odobri ali zavrne, nato pa se delovni tok nadaljuje. Osnovni gradnik ste spoznali v [lekciji 6](../06-building-trustworthy-agents/README.md); tukaj ga uvedete.

**MCP v produkciji.** [MCP](../11-agentic-protocols/README.md) agentu omogoča uporabo zunanjih orodij prek standardnega vmesnika. V produkciji vsak strežnik MCP obravnavajte kot nezaupanja vredno mejo: določite točno različico strežnika, zaženite ga z omejeno identiteto, preverite njegove izhode in mu nikoli ne razkrivajte skrivnosti. Strežnik MCP je odvisnost, odvisnosti pa je treba posodabljati z varnostnimi popravki, revidirati in omejevati njihovo hitrost.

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

Ti trije diagrami — razvoj, uvajanje in izvajanje — prikazujejo istega agenta v treh življenjskih obdobjih. V nadaljevanju boste v praktični vaji korak za korakom zgradili takega agenta.

## Praktična vaja: produkcijsko pripravljen agent za podporo strankam

Odprite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) in ga predelajte od začetka do konca. Sestavili boste **agenta za podporo strankam podjetja Contoso**, v katerega bodo vključeni vsi vidiki produkcijskega delovanja:

1. **Klicanje orodij** — preverjanje stanja naročila in odpiranje zahtevkov za podporo.
2. **RAG** — odgovarjanje na vprašanja o pravilnikih iz zbirke znanja (Azure AI Search z nadomestno možnostjo v pomnilniku, da se zvezek lahko izvaja brez vira Search).
3. **Pomnilnik** — pomnjenje stranke med posameznimi koraki pogovora.
4. **Usmerjanje modelov** — klasifikator zahtevnosti usmeri vsako zahtevo k majhnemu ali velikemu modelu.
5. **Predpomnjenje odgovorov** — ponavljajoča se vprašanja se odgovorijo iz predpomnilnika.
6. **Človeška odobritev** — vračila nad določenim pragom počakajo na človeško odobritev.
7. **Cevovod vrednotenja** — majhen nabor testov brez povezave oceni agenta in deluje kot vrata za izdajo.
8. **Opazljivost** — sledenje OpenTelemetry za vsako zahtevo.

### Vodič po korakih

Zvezek je organiziran tako, da je vsak vidik produkcijskega delovanja samostojen razdelek, ki ga je mogoče zagnati. Njegovo jedro je obravnavalnik zahtev, ki združuje usmerjanje in predpomnjenje:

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

Preberite vsako vrstico — osnovni gradniki so v zvezku namenoma majhni, tako da nič ni skrito za klicem ogrodnega sistema.

## Preverjanje uvedenega agenta s testi osnovnega delovanja

Zgornja vrata za vrednotenje se izvajajo *brez povezave* z objektom agenta. Ko je agent uveden kot gostovani agent, potrebujete še eno, še cenejše preverjanje: **ali uvedena končna točka dejansko odgovarja?**

»Uspešna« uvedba dokazuje le, da je nadzorna ravnina sprejela definicijo — ne dokazuje pa, da se agent odziva. Manjkajoča odvisnost, napačno usmerjanje modela ali potekla povezava lahko povzročijo, da uvedba kaže zeleno, vendar ne vrne ničesar. **Preizkus delovanja** to odkrije v nekaj sekundah ob vsaki uvedbi, brez stroškov celovitega vrednotenja.

To skladišče ponuja pripravljen cevovod za preizkus delovanja, zgrajen na dejanju GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) vsebuje pozive in trditve za podpornega agenta Contoso (utemeljeni odgovori na podlagi pravilnikov, iskanje naročila, ohranjanje teme in kontinuiteta večobratnih pogovorov). Katalogi za agente drugih lekcij so shranjeni skupaj z njim — glejte [`tests/README.md`](../tests/README.md).
- **Potek dela** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se prijavi z Azure OIDC in pošlje vsak poziv z zahtevo POST na končno točko Responses agenta; opravilo se prekine ob vsaki neizpolnjeni trditvi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Zaženite ga na zavihku **Actions**, ko je vaš agent uveden, in navedite končno točko projekta Foundry ter ime agenta. Zvezna identiteta pokliče končno točko, ne da bi spreminjala agenta: dodelite ji vlogo **Foundry Agent Consumer** za agenta ali za projekt, če želite preizkusiti več agentov. Plasti si predstavljajte kot piramido: preizkusi delovanja (ali je dosegljiv in se odziva?) se izvajajo ob vsaki uvedbi, vrednotenje brez povezave (ali je dovolj dober za izdajo?) pred promocijo, spletno vrednotenje (kako se obnese v praksi?) pa neprekinjeno.

## Preverjanje znanja

Preden nadaljujete k nalogi, preverite svoje razumevanje.

**1. Kolikšen delež produkcijskega agenta predstavlja »model« in kaj sestavlja preostanek?**

<details>
<summary>Odgovor</summary>

Model je manjšinski del sistema — pogosto se navaja, da predstavlja približno 20 %. Preostanek je operativno ogrodje: gostovanje in različice, identiteta in RBAC, zunanje shranjeno stanje, obravnavanje napak, spremljanje stroškov, vrednotenje in nadzor s človekom v zanki. Prehod v produkcijo večinoma pomeni izgradnjo vsega, kar je *okoli* zanke sklepanja.
</details>

**2. Kdaj bi izbrali gostujočega agenta namesto agenta, ki gostuje pri odjemalcu?**

<details>
<summary>Odgovor</summary>

Gostujočega agenta izberite, kadar želite obdržati lastno ogrodje in zanko sklepanja, Foundry pa naj upravlja gostovanje vsebnika, končno točko, prilagajanje obsega, identiteto in opazljivost. Svojo kodo in odvisnosti še vedno vzdržujete sami. Agenta, ki gostuje pri odjemalcu, izberite, kadar mora ta koda ostati v procesu vaše aplikacije; agenta s pozivom pa, kadar želite, da Foundry upravlja tudi orkestracijo.
</details>

**3. Zakaj mora biti razširljiv agent v svojem pomnilniku procesa brez stanja?**

<details>
<summary>Odgovor</summary>

Tako lahko kateri koli primerek obdela katero koli zahtevo, kar omogoča vodoravno prilagajanje obsega brez lepljivih sej. Stanje pogovora posameznega uporabnika se shranjuje zunaj procesa, v shrambi niti ali storitvi za upravljanje pomnilnika. Če bi bilo stanje v pomnilniku procesa, bi ga ob ponovnem zagonu izgubili, obremenitve pa ne bi mogli prosto porazdeljevati.
</details>

**4. Katero težavo rešuje usmerjanje modelov in kako je povezano z vrednotenjem?**

<details>
<summary>Odgovor</summary>

Usmerjanje pošilja preproste zahteve majhnemu, poceni in hitremu modelu, večji model pa prihrani za primere, ki resnično zahtevajo sklepanje, s čimer nadzoruje zakasnitev in stroške. Z vrednotenjem je povezano zato, ker vrednotenje *dokaže*, da je manjši model dovolj dober za določeno skupino zahtev — usmerjanje brez vrednotenja je ugibanje.
</details>

**5. Kaj je »vrata za vrednotenje« in kje v življenjskem ciklu se nahajajo?**

<details>
<summary>Odgovor</summary>

Vrata za vrednotenje izvede nabor testov brez povezave z novo različico agenta in blokira uvedbo, če delež uspešno opravljenih testov ne preseže praga. V življenjskem ciklu so med »različico« in »uvedbo«, s čimer kakovost postane pogoj za izdajo, namesto nečesa, kar preverite šele po izdaji.
</details>

**6. Zakaj je treba strežnik MCP v produkciji obravnavati kot nezaupanja vredno mejo?**

<details>
<summary>Odgovor</summary>

Ker gre za zunanjo odvisnost, ki jo kliče vaš agent. Njegovo različico zaklenite, izvajajte ga z omejeno identiteto, preverjajte njegove izhode, omejite število zahtev in mu nikoli ne razkrivajte skrivnosti — enako skrbno, kot ravnate s katero koli odvisnostjo tretje osebe. Njegovi izhodi vplivajo na sklepanje vašega agenta, zato je zaupanje brez preverjanja varnostno tveganje.
</details>

**7. Katera posamezna sprememba običajno najbolj vpliva na stroške produkcijskega agenta in zakaj?**

<details>
<summary>Odgovor</summary>

Izbira ustrezne velikosti modela — uporaba najmanjšega modela, ki še vedno prestane vaša vrata za vrednotenje. Stroške določajo predvsem žetoni, manjši model, ki dosega zahtevano kakovost, pa je skoraj vedno cenejši od večjega. Predpomnjenje in usmerjanje stroške še dodatno zmanjšata, vendar ima izbira ustreznega osnovnega modela največji neposredni učinek.
</details>

**8. Kakšno vlogo imajo atributi razponov, kot sta `customer.tier` in `routed.model`, pri opazljivosti?**

<details>
<summary>Odgovor</summary>

Surove sledi spremenijo v vprašanja o poslovanju, na katera je mogoče odgovoriti. Brez atributov imate pred seboj steno razponov; z njimi lahko vprašate: »Ali se poslovne stranke prepogosto usmerjajo k manjšemu modelu?« ali »Kateri model obdeluje naše najpočasnejše zahteve?« Atributi omogočajo razčlenjevanje telemetrije po dimenzijah, ki so pomembne za vaše delovanje.
</details>

## Naloga

Podpornega agenta za stranke iz laboratorijske vaje prilagodite za določen scenarij: **agent za podporo pri naročninah in obračunavanju za podjetje SaaS.**

Vaša oddaja mora:

1. **Zamenjati orodja** z orodji, povezanimi z obračunavanjem: `get_subscription_status`, `get_invoice` in `issue_credit` (dobropisi nad 50 $ zahtevajo človeško odobritev).
2. **Dodati tri dokumente RAG** o pravilniku podjetja glede vračil, obračunskem ciklu in pravilniku o preklicu.
3. **Razširiti nabor za vrednotenje** na vsaj osem primerov, vključno z vsaj dvema, ki bi morala sprožiti pot človeške odobritve, in potrditi, da vaša vrata za vrednotenje pravilno določijo uspeh ali neuspeh.
4. **Dodati eno poročilo o stroških**: po tem, ko skozi agenta izvedete deset mešanih poizvedb, izpišite, koliko jih je bilo poslanih manjšemu modelu, koliko večjemu modelu in koliko jih je bilo postreženih iz predpomnilnika.

Napišite kratek odstavek (v celici Markdown), v katerem pojasnite, katero pravilo za usmerjanje modelov ste izbrali in kako bi ga preverili z resničnim prometom. En sam pravilen odgovor ne obstaja — ocenjevali bomo, ali ste produkcijske vidike povezali v smiselno celoto.

## Povzetek

V tej lekciji ste z Microsoft Foundry agent premaknili iz prototipa v produkcijo:

- Prehod v produkcijo večinoma pomeni vzpostavitev **operativnega ogrodja** okoli modela — gostovanja, identitete, stanja, obravnavanja napak, stroškov, kakovosti in zaupanja.
- Spoznali ste tri **vzorce uvedbe** — gostovanje pri odjemalcu, gostujoče agente in poteke dela agentov — ter kdaj je kateri primeren.
- Spremljali ste **življenjski cikel agenta**, v katerem je vrednotenje brez povezave **vrata za izdajo**, spletna opazljivost pa vrača opažene napake v nabor testov.
- Uporabili ste **strategije prilagajanja obsega** — zasnovo brez stanja, usmerjanje modelov, predpomnjenje in omejeno sočasno izvajanje — ter jih povezali z **optimizacijo stroškov**.
- Vzpostavili ste **podjetniške nadzorne mehanizme**: RBAC, odobritev s človekom v zanki in varno integracijo MCP za produkcijo.
- Zgradili ste **produkcijsko pripravljenega podpornega agenta za stranke**, ki vse te vidike povezuje v izvedljivo kodo.

Naslednja lekcija ubere nasprotno pot: namesto da agente razširite v oblaku, jih boste prenesli *na* en sam računalnik razvijalca in jih izvajali povsem lokalno.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pregled storitve Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Usmerjevalnik modelov v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Dejanje GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protokol konteksta modela (MCP)</a>

## Prejšnja lekcija

[Izdelava agentov za uporabo računalnika (CUA)](../15-browser-use/README.md)

## Naslednja lekcija

[Ustvarjanje lokalnih agentov umetne inteligence](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->