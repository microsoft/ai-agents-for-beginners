# Razporejanje razširljivih agentov z Microsoft Foundry

![Razporejanje razširljivih agentov](../../../translated_images/sl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do te točke v tečaju ste zgradili agente, ki tečejo na vašem prenosniku, znotraj zapiska, vodeni s strani `az login` in nekaj okoljskih spremenljivk. To je natanko pravi način za učenje. Ni pa pravi način za poganjanje agenta, na katerega za svojo podporo ob 3. uri zjutraj računa tisoče strank.

Ta lekcija govori o vrzeli med "deluje na mojem stroju" in "deluje zanesljivo in cenovno ugodno v produkciji." To vrzel zapolnimo z uporabo **Microsoft Foundry** in **Microsoft Foundry Agent Service**, in to storimo z gradnjo pravega agenta za podporo strankam, ki ima orodja, pridobivanje podatkov, pomnilnik, ocenjevanje in nadzor.

## Uvod

Ta lekcija bo zajemala:

- Razliko med **prototipnim agentom** in **razporejenim agentom** ter zakaj prehod večinoma zajema vse, kar je *okoli* modela.
- **Vzorce razporejanja** agentov: gostovanje na odjemalcu, gostovanje na storitvi (Hosted Agents) in orkestracijo potekov dela.
- **Življenjski cikel agenta** na Microsoft Foundry — ustvarjanje, verzioniranje, razporejanje, ocenjevanje, opazovanje, umik.
- **Strategije skaliranja**: usmerjanje modela, predpomnjenje, vzporednost in zasnova brez stanja.
- **Opazljivost** z OpenTelemetry in sledjenjem Foundry.
- **Optimizacija stroškov** z izbiro modela, usmerjanjem in evalvacijskimi vrati.
- **Podjetniške razmisleke**: upravljanje, človekova odobritev in varno zagon MCP strežnikov v produkciji.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Izbrati pravi vzorec razporejanja za dano obremenitev agenta.
- Razporediti agenta v Microsoft Foundry Agent Service, da bo verzioniran, upravljan in opazen.
- Instrumentirati agenta za sledenje in povezati evalvacijsko cevovod, ki teče pred vsako izdajo.
- Uporabiti usmerjanje modela in predpomnjenje za ohranjanje zakasnitve in stroškov pod nadzorom ob velikem obsegu.
- Dodati človekovo odobritveno vrsto za visokorizične akcije in integrirati MCP strežnik na produkcijsko varen način.

## Predpogoji

Ta lekcija predpostavlja, da ste končali prejšnje lekcije in ste vešči:

- Gradnje agentov s [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcija 14).
- [Uporabe orodij](../04-tool-use/README.md) (Lekcija 4) in [Agentic RAG](../05-agentic-rag/README.md) (Lekcija 5).
- [Pomnilnika agenta](../13-agent-memory/README.md) (Lekcija 13) in [Agentni protokoli / MCP](../11-agentic-protocols/README.md) (Lekcija 11).
- [Opazljivosti in evalvacije](../10-ai-agents-production/README.md) (Lekcija 10) — ta lekcija neposredno nadgrajuje na to.

Prav tako boste potrebovali:

- **Azure naročnino** in **Microsoft Foundry projekt** z vsaj enim razporejenim klepetalnim modelom.
- **Azure CLI** prijavljen (`az login`).
- Python 3.12+ in paketi v repozitoriju [`requirements.txt`](../../../requirements.txt).

## Od prototipa do produkcije: Kaj se dejansko spremeni

Prototipni agent in proizvodni agent si delita isti osnovni zanki — razmišljanje, klic orodij, odzivanje. Spremeni se vse, kar je ovito okoli te zanke. Model je morda 20 % proizvodnega agenta; preostalih 80 % je operativni okvir.

| Skrb | Prototip | Produkcija |
| --- | --- | --- |
| **Gostovanje** | Teče v tvoji zvezku | Teče kot gostovana storitev, verzionirana in uvajana |
| **Identiteta** | Tvoj `az login` žeton | Upravljana identiteta z obsegom RBAC |
| **Stanje** | V pomnilniku, izgubljeno ob ponovnem zagonu | Izvenpomenski (shranjevanje nitk, pomnilniška storitev) |
| **Napaka** | Vidiš sled napake | Ponovitve, rezervni načini, mrtvi zapis, opozorila |
| **Stroški** | "Je nekaj centov" | Sledeno na zahtevo, usmerjeno, predpomnjeno, proračunasto |
| **Kakovost** | Ocenjuješ z očmi | Samodejno ocenjena pred vsakim izidom |
| **Zaupanje** | Odobravaš vsak ukrep | Politika + človek v zanki za tvegane ukrepe |

Zapomni si to tabelo. Vsak spodnji odsek se nanaša na eno od teh vrstic.

## Vzorce uporabe agentov za uvajanje

Obstajajo trije vzorci, ki jih boš pogosto uporabil v kombinaciji.

Pred izbiro produkcijskega načina delovanja primerjaj [microsoftove tipe agentov na hitro v Lekciji 02](../02-explore-agentic-frameworks/README.md#pregled-microsoftovih-vrst-agentov). Izberi Foundry prompt agenta, ko zadostujejo model, navodila in orodja, ali gostovanega agenta, ko potrebuješ svojo lastno ogrodje, stanje, vmesnik ali orkestracijo več agentov. Prompt agent z Microsoftovim Copilot okvirom (predogled) dodaja upravljano večstopenjsko delo z datotekami, orodji in spretnostmi, a Microsoft tega predogleda ne priporoča za produkcijske obremenitve. Okvir je izbira načina izvajanja za prompt agenta, ne poseben tip agenta.

### 1. Agent gostovan na odjemalcu

Agent objekt živi znotraj *tvojega* aplikacijskega procesa. Tvoja koda neposredno kliče ponudnika modela; zanka razmišljanja teče v tvoji storitvi. To počnejo vse prejšnje lekcije.

- **Uporabi, ko** potrebuješ popoln nadzor nad zanko, prilagojene vmesnike ali pa vgrajuješ agenta v obstoječi zaledni sistem.
- **Kompenzacija**: sam upravljaš skaliranje, stanje in odpornost.

### 2. Gostovani agenti (Foundry Agent Service)

Vzpostavi svojo kodo agenta in ogrodje v zabojniku (container). Tvoja koda upravlja zanko razmišljanja in orkestracijo; Foundry poganja zabojnik in zagotavlja končno točko, identiteto, skaliranje in opazovanje. To je drugače kot pri prompt agentu, kjer Foundry upravlja tudi orkestracijo.

- **Uporabi, ko** potrebuješ svoje ogrodje, stanje, vmesnike ali orkestracijo več agentov z gostovanjem, ki ga upravlja Foundry.
- **Kompenzacija**: še vedno vzdržuješ logiko agenta in odvisnosti, čeprav Foundry upravlja gostovanje.

### 3. Delovni tokovi agentov

Več agentov (in orodij) je sestavljenih v graf z eksplicitnim tokom nadzora — zaporedni koraki, vejitev, človeška odobritev in trajne kontrolne točke, ki lahko pauzirajo in nadaljujejo. To je zmogljivost Microsoft Agent Framework **Workflows** uporabljena v obsegu uvajanja.

- **Uporabi, ko** eno opravilo zavzema več specializiranih agentov ali zahteva vmesen korak odobritve.
- **Kompenzacija**: več gibajočih se delov; zahteva opazovanje na ravni orkestracije.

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

## Življenjski cikel agenta na Microsoft Foundry

Uvajanje agenta ni enkraten `push`. Je zanka, ki je zelo podobna ciklu izdaje programske opreme, saj je to pravzaprav to.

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

Ključna ideja, prinesena iz [Lekcije 10](../10-ai-agents-production/README.md): **offline ocenjevanje je prehod, ne naključna misel.** Nova različica agenta ni izdana, če ne preseže tvojih ocenjevalnih pragov. Sledenje v živo nato vrne nepravilnosti iz resničnega sveta nazaj v offline testni nabor. To je celotna zanka.

## Strategije skaliranja

Skaliranje agenta je drugačno kot skaliranje stateless spletnega API-ja, saj lahko vsak zahtevek sproži več dragih klicev modelov in orodij. Štiri tehnike nosijo večino bremena.

**Obdelava zahtevkov brez stanja.** Ne shranjuj stanja po uporabniku v pomnilnik procesa. Ohrani niti pogovora v Foundry skladišču niti ali pomnilniški storitvi, da lahko katerakoli instanca obravnava katerokoli zahtevo. To omogoča horizontalno skaliranje — dodaj instanče, brez lepljivih sej.

**Usmerjanje modela.** Ne vsaka zahteva potrebuje najzmogljivejši (in najdražji) model. Preproste zahteve — klasifikacija namena, kratki dejanski odgovori — usmeri na majhen, hiter model in rezerviraj velik model za pravo razmišljanje. Foundryjev **Model Router** to lahko stori zate, ali pa lahko samodejno implementiraš lahek razvrščevalec. To DIY različico boš naredil v laboratoriju.

**Predpomnjenje odgovorov.** Veliko podpornih poizvedb so skoraj podvojene ("kako ponastavim geslo?"). Predpomni odgovore na pogosta vprašanja in jih ponudi brez klica modela. Tudi zmeren delež zadetkov v predpomnilniku znatno zniža stroške in zakasnitev.

**Sočasnost in povratni tlak.** Ponudniki modelov imajo omejitve hitrosti. Omeji sočasnost, uporabi ponovitve z eksponentnim povratnim zamikom in pokvarjave gladko (vrsta "delamo na tem" premaga 500 napako).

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

## Opazovanje v produkciji

Ne moreš upravljati, česar ne vidiš. Kot je bilo razloženo v Lekciji 10, Microsoft Agent Framework nativno oddaja **OpenTelemetry** sledi — vsak modelni klic, orodje in orkestracijski korak postane razpon (span). V produkciji te razpone izvažaš v Microsoft Foundry (ali katerokoli OTel združljivo zaledje), da lahko:

- Slediš enemu uporabniškemu pritožbenemu primeru od začetka do konca preko vseh modelnih in orodnih klicev.
- Spremljaš latenco p50/p95 in stroške na zahtevo skozi čas.
- Opozoriš na skoke stopnje napak in stroške pred tvojimi uporabniki (ali finančno ekipo).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributi kot sta `customer.tier` in `routed.model` so tisto, kar spremeni zidak sledi v vprašanja, ki najdejo odgovore ("ali se korporativni uporabniki prepogosto preusmerjajo na majhen model?").

## Optimizacija stroškov

Stroški v proizvodnih agentih so pretežno od žetonov. Tri ročice, po vplivu:

1. **Primerno velik model.** Majhen model, ki prestane tvoj ocenjevalni prehod, je skoraj vedno cenejši od velikega, ki ga prav tako prestane. Uporabi ocenjevanje, da *dokažeš*, da je majhen model dovolj dober, namesto da iz varnosti uporabiš največji model.
2. **Usmerjanje po kompleksnosti.** Kot zgoraj — plačaj cene velikega modela samo za zahtevke, ki potrebujejo razmišljanje z velikim modelom.
3. **Agresivno predpomnjenje.** Najcenejši klic modela je tisti, ki ga ne opraviš.

Ocenjevalni prehodi in nadzor stroškov so ista disciplina z dveh zornih kotov: ocenjevanje pove *kakovostno dno*, usmerjanje in predpomnjenje pa te držita čim bližje *stroškom* tega dna.

## Premisleki za uvajanje v podjetjih

**Upravljanje.** Gostovani agenti dedujejo RBAC, varnost vsebin in revizijsko beleženje Foundry-ja. Daj vsakemu agentu upravljano identiteto z najnižjimi pravicami, ki jih potrebuje — samo za branje baze znanja, z obsegom dostopa do API-ja za kartice, nič več.

**Človek v zanki.** Nekateri ukrepi so preveč pomembni, da bi jih avtomatizirali povsem — vračilo denarja, brisanje računa, eskalacija pravni ekipi. Microsoft Agent Framework podpira orodja z **zahtevo za odobritev**: agent predlaga ukrep, izvedba se premakne v pavzo, človek odobri ali zavrne, nato se delovni tok nadaljuje. To osnovno funkcionalnost si videl v [Lekciji 6](../06-building-trustworthy-agents/README.md); tukaj jo uvajaš.

**MCP v produkciji.** [MCP](../11-agentic-protocols/README.md) omogoča tvojemu agentu uporabo zunanjih orodij preko standardnega vmesnika. V produkciji obravnavaj vsak MCP strežnik kot nezaupljivo mejo: pripni različico strežnika, poganjaj ga z obsegano identiteto, preverjaj njegove izhode in mu nikoli ne razkrij skrivnosti. MCP strežnik je odvisnost in odvisnosti se zapolnijo, pregledajo in omejijo hitrost.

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

Ti trije diagrami — razvoj, uvajanje, zagon — so isti agent v treh življenjskih fazah. Laboratorij, ki sledi, te vodi skozi gradnjo.

## Praktični laboratorij: agent za podporo strankam pripravljen za produkcijo

Odpri [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) in ga prepletej od začetka do konca. Sestavil boš **support agenta Contoso**, ki vključuje vsako produkcijsko skrb:

1. **Klic orodij** — preveri stanje naročila in odpri podporne kartice.
2. **RAG** — odgovori na vprašanja o politiki iz baze znanja (Azure AI Search, s priključkom v pomnilnik, da zvezek teče brez Search vira).
3. **Pomnilnik** — spominja si stranko skozi potek pogovora.
4. **Usmerjanje modela** — razvrščevalec kompleksnosti usmerja vsak zahtevek na majhen ali velik model.
5. **Predpomnjenje odgovorov** — ponovljena vprašanja se strežejo iz predpomnilnika.
6. **Človeška odobritev** — vračila nad pragom zahtevajo človeško potrditev.
7. **Ocena delovanja** — majhen offline testni nabor ocenjuje agenta in deluje kot sprostitev.
8. **Opazovanje** — OpenTelemetry sledenje okoli vseh zahtev.

### Vodnik

Zvezek je organiziran tako, da je vsaka produkcijska skrb samostojni, zaganjljivi odsek. Srce je upravljalec zahtevkov z usmerjanjem in predpomnjenjem:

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

Prehod ocenjevanja, ki varuje izdajo, izgleda takole:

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

Preberi vsako vrstico — zvezek drži primitive namerno majhne, da nič ni skrito za klicem ogrodja.

## Preverjanje uvitega agenta z osnovnimi testi

Prehod ocenjevanja zgoraj teče *offline* proti tvojemu objektu agenta. Ko je agent nameščen kot gostovani agent, potrebuješ še en, še cenejši test: **ali končna točka dejansko odgovarja?**

Uvajanje "uspešno" samo dokazuje, da je upravljalna raven sprejela definicijo — ne dokazuje, da agent odgovarja. Manjkajoča odvisnost, napačno usmerjanje modela ali potekla povezava lahko pustijo zeleno namestitev, ki ne vrne ničesar. **Smoke test** to ujame v nekaj sekundah, pri vsakem uvajanju, brez stroškov popolne ocene.

Ta repozitorij vključuje že pripravljeno cevovod za smoke-test zgrajen na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub akciji:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) vsebuje pozive in trditve za podpornega agenta Contoso (zakoreninjeni odgovori politike, iskanje naročil, ostajanje na temo in večkrožni nadaljevalni pogovor). Katalogi agentov za druge lekcije živijo skupaj z njim — glej [`tests/README.md`](../tests/README.md).
- **Potek dela** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se prijavi z Azure OIDC in pošlje vsak poziv na agentovo končno točko Odgovori, pri katerem koli neuspehu trditve pa zabeleži neuspeh dela.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Zaženi ga iz zavihka **Dejanja**, ko je tvoj agent nameščen, pri čemer posreduj konec točke projekta Foundry in ime agenta. Zvezna identiteta potrebuje vlogo **Azure AI User** v obsegu projekta Foundry. Plasti lahko zamišljamo kot piramido: dimni testi (dosegljiv in odziven?) se izvajajo ob vsaki namestitvi, offline evalvacija (dovolj dobra za izdajo?) pred promocijo in online evalvacija (kako deluje v resničnem okolju?) teče neprekinjeno.

## Preverjanje znanja

Preizkusi svoje razumevanje, preden se premakneš k nalogi.

**1. Približno koliko produkcijskega agenta je „model“ in kaj je preostali del?**

<details>
<summary>Odgovor</summary>

Model predstavlja manjšino sistema — pogosto navedeno okoli 20 %. Preostali del je operativna struktura: gostovanje in verzioniranje, identiteta in RBAC, eksternalizirano stanje, obvladovanje napak, spremljanje stroškov, evalvacija in nadzor z vključevanjem človeka. Prehod v produkcijo pomeni predvsem gradnjo vsega *okrog* zanke sklepanja.
</details>

**2. Kdaj bi izbral gostovanega agenta namiesto klientskega agenta?**

<details>
<summary>Odgovor</summary>

Izberi gostovanega agenta, ko želiš obdržati lastni okvir in zanko sklepanja, medtem ko Foundry upravlja gostovanje kontejnerjev, končno točko, skaliranje, identiteto in opazovanje. Še vedno vzdržuješ svojo kodo in odvisnosti. Izberi klientskega agenta, ko mora ta koda ostati v tvojem lastnem aplikacijskem procesu; izberi agenta za pozive, ko želiš, da Foundry upravlja tudi orkestracijo.
</details>

**3. Zakaj mora biti skalabilen agent brezstaten v lastnem procesu pomnilnika?**

<details>
<summary>Odgovor</summary>

Tako lahko katera koli instanca obravnava katerokoli zahtevo, kar omogoča horizontalno skaliranje brez piškotkovih sej. Stanje pogovora za posameznega uporabnika je eksternalizirano v skladišču niti ali pomnilniški storitvi. Če bi stanje živelo v procesnem pomnilniku, bi ga ob ponovnem zagonu izgubili in ne bi mogli prosto porazdeliti obremenitve.
</details>

**4. Kakšen problem rešuje usmerjanje modela in kako je povezano z evalvacijo?**

<details>
<summary>Odgovor</summary>

Usmerjanje pošilja preproste zahteve na majhen, poceni in hiter model ter rezervira velik model za resnično sklepanje, s čimer nadzoruje tako latenco kot stroške. Povezano je z evalvacijo, ker evalvacija dokazuje, da je majhen model dovolj dober za določeno vrsto zahtev — usmerjanje brez evalvacije je uganjanje.
</details>

**5. Kaj je "evalvacijski prag" in kje se nahaja v življenjskem ciklu?**

<details>
<summary>Odgovor</summary>

Evalvacijski prag izvaja offline testni niz na novi različici agenta in blokira namestitev, razen če stopnja uspeha preseže prag. Nahaja se med "verzijo" in "namestitvijo" v življenjskem ciklu ter narekuje kakovost kot predpogoj za izdajo namesto nekaj, kar preveriš po objavi.
</details>

**6. Zakaj naj se MCP strežnik v produkciji obravnava kot nezanašljiv mejnik?**

<details>
<summary>Odgovor</summary>

Ker je zunanja odvisnost, na katero kliče tvoj agent. Njegovo različico moraš določiti, ga pognati z omejeno identiteto, preverjati njegove izhode, omejevati hitrost klicev in nikoli ne razkrivati skrivnosti — enaka disciplina kot pri vsaki zunanji odvisnosti. Njegovi izhodi vplivajo na sklepanja tvojega agenta, zato je nepravilno zaupljivost varnostno tveganje.
</details>

**7. Katera sprememba običajno najbolj vpliva na stroške produkcijskega agenta in zakaj?**

<details>
<summary>Odgovor</summary>

Prava velikost modela — uporaba najmanjšega modela, ki še vedno prestane tvoj evalvacijski prag. Stroške najbolj določajo tokeni, in manjši model, ki dosega kakovost, je skoraj vedno cenejši od večjega. Predpomnjenje in usmerjanje nato dodatno znižata stroške, a izbira pravega osnovnega modela ima največji neposredni učinek.
</details>

**8. Kakšno vlogo imajo atributi obsega, kot sta `customer.tier` in `routed.model`, pri opazovanju?**

<details>
<summary>Odgovor</summary>

Pretvorijo surove sledi v vprašanja, na katera lahko odgovorimo glede poslovanja. Brez atributov imaš steno obsegov; z njimi lahko vprašaš "ali podjetniški kupci preveč pogosto potujejo v majhen model?" ali "kateri model obravnava naše najpočasnejše zahtevke?" Atributi so način, kako rezati telemetrijo glede na dimenzije, ki so ključne za tvojo operacijo.
</details>

## Naloga

Vzemi agenta za podporo strankam iz laboratorija in ga utrdi za specifičen scenarij: **agent za podporo obračunavanja naročnin za podjetje SaaS.**

Tvoja oddaja naj:

1. **Zamenjajte orodja** z računovodskimi relevantnimi: `get_subscription_status`, `get_invoice` in `issue_credit` (krediti nad 50 $ zahtevajo človeško odobritev).
2. **Dodajte tri RAG dokumente**, ki pokrivajo politiko vračila denarja podjetja, obračunski cikel in politiko preklica.
3. **Razširite evalvacijski nabor** na najmanj osem primerov, vključno z vsaj dvema, ki *morata* sprožiti potrditev s strani človeka, in potrdite, da vaš evalvacijski mejnik pravilno uspe ali ne uspe.
4. **Dodajte en stroškovni poročilo**: po izvedbi desetih mešanih poizvedb skozi agenta, izpišite, koliko jih je šlo na majhen model, koliko na velik model in koliko je bilo služenih iz predpomnilnika.

Napišite kratek odstavek (v markdown celici), ki pojasnjuje, katero pravilo usmerjanja modela ste izbrali in kako bi ga preverili z realnim prometom. Ni enega samega pravilnega odgovora — ocenjuje se, ali so proizvodni vidiki povezani smiselno.

## Povzetek

V tej lekciji ste premaknili agenta iz prototipa v produkcijo z Microsoft Foundry:

- Preskok v produkcijo je večinoma o **operativnem ogrodju** okoli modela — gostovanje, identiteta, stanje, upravljanje z napakami, stroški, kakovost in zaupanje.
- Naučili ste se treh **vzorcev uvajanja** — gostovanje pri odjemalcu, gostujoči agenti in poteki dela agentov — in kdaj kateri ustreza.
- Sprehodili ste se skozi **življenjski cikel agenta**, kjer offline **evalvacija deluje kot sprostitev** in online opazovanje vrača napake nazaj v testni nabor.
- Uporabili ste **strategije skaliranja** — brezstaten dizajn, usmerjanje modela, predpomnjenje in omejena sočasnost — in jih povezali z **optimizacijo stroškov**.
- Vključili ste **podjetniške kontrole**: RBAC, človeško odobritev v zanki in varno integracijo MCP v produkcijsko okolje.
- Zgradili ste **proizvodno pripravljenega agenta za podporo strankam**, ki povezuje vse te vidike v izvajanljivo kodo.

Naslednja lekcija pelje nasprotno pot: namesto skaliranja agentov v oblak jih boste *prenesli* na eno razvijalsko napravo in jih pognali povsem lokalno.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentacija Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Pregled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Prejšnja lekcija

[Gradnja agentov za uporabo računalnika (CUA)](../15-browser-use/README.md)

## Naslednja lekcija

[Ustvarjanje lokalnih AI agentov](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->