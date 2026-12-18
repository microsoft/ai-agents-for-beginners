# Uvajanje razširljivih agentov z Microsoft Foundry

![Uvajanje razširljivih agentov](../../../translated_images/sl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do te točke v tečaju ste ustvarili agente, ki se izvajajo na vašem prenosniku, v zvezku, poganjajo pa jih `az login` in peščica spremenljivk okolja. To je natanko pravi način za učenje. Ni pa pravi način za izvajanje agenta, od katerega je ob treh zjutraj odvisnih na tisoče strank.

V tej lekciji bomo obravnavali razliko med »pri meni deluje« in »v produkciji deluje zanesljivo in cenovno ugodno«. To razliko bomo odpravili z uporabo **Microsoft Foundry** in **Microsoft Foundry Agent Service**, ter izdelali pravega agenta za podporo strankam z orodji, iskanjem informacij, pomnilnikom, vrednotenjem in spremljanjem.

## Uvod

V tej lekciji bomo obravnavali:

- Razliko med **prototipnim agentom** in **uvedenim agentom**, ter zakaj je prehod večinoma povezan z vsem, kar je *okoli* modela.
- **Vzorce uvajanja** agentov: izvajanje pri odjemalcu, izvajanje kot storitev (gostovani agenti), in orkestracija poteka dela.
- Življenjski cikel **agenta** v Microsoft Foundry — ustvarjanje, različice, uvajanje, vrednotenje, opazovanje, umik.
- **Strategije za razširjanje**: usmerjanje modelov, predpomnjenje, sočasnost in zasnova brez stanja.
- **Opazljivost** z OpenTelemetry in sledenjem v Foundry.
- **Optimizacija stroškov** z izbiro modelov, usmerjanjem in merili za vrednotenje.
- **Premisleki za podjetja**: upravljanje, človeška odobritev in varno izvajanje strežnikov MCP v produkciji.

## Učni cilji

Po zaključku te lekcije boste znali:

- Izbrati ustrezen vzorec uvajanja za dano delovno obremenitev agenta.
- Uvesti agenta v Microsoft Foundry Agent Service, da bo imel različice, upravljanje in opazljivost.
- Dodati agentu instrumentacijo za sledenje ter vzpostaviti cevovod vrednotenja, ki se zažene pred vsako izdajo.
- Uporabiti usmerjanje modelov in predpomnjenje za nadzor zakasnitve in stroškov pri veliki obremenitvi.
- Dodati človeško odobritev za dejanja z velikim tveganjem in varno vključiti strežnik MCP v produkcijsko okolje.

## Predpogoji

Ta lekcija predpostavlja, da ste zaključili prejšnje lekcije in da vam je znano:

- Ustvarjanje agentov z [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcija 14).
- [Uporaba orodij](../04-tool-use/README.md) (lekcija 4) in [agentski RAG](../05-agentic-rag/README.md) (lekcija 5).
- [Pomnilnik agenta](../13-agent-memory/README.md) (lekcija 13) in [agentski protokoli / MCP](../11-agentic-protocols/README.md) (lekcija 11).
- [Opazljivost in vrednotenje](../10-ai-agents-production/README.md) (lekcija 10) — ta lekcija neposredno nadgrajuje to znanje.

Potrebovali boste tudi:

- Naročnino na **Azure** in projekt **Microsoft Foundry** z vsaj enim uvedenim klepetalnim modelom.
- Vmesnik ukazne vrstice **Azure CLI** prijavljen v imenik projekta, z vlogo **Foundry User** za projekt. Upoštevajte navodila za [nastavitev tečaja in preverjanje prijave](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ in pakete iz repozitorija [`requirements.txt`](../../../requirements.txt).

Za celoten zvezek zadostujeta ena uvedba in podatki pravilnika v pomnilniku. Če želite preizkusiti dve ravni usmerjanja, nastavite `AZURE_AI_SMALL_MODEL` in `AZURE_AI_LARGE_MODEL` na imeni dejanskih uvedb v istem projektu, na primer `gpt-6-luna` za manjšo raven in `gpt-5-mini` za večjo raven. Pred izbiro preverite [urnik umika modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Za izbirno storitev Azure AI Search navedite oboje: `AZURE_SEARCH_SERVICE_ENDPOINT` in ključ za poizvedbe samo za branje v `AZURE_SEARCH_API_KEY`. Obstoječi indeks (`contoso-policies`ali `AZURE_SEARCH_INDEX_NAME`) mora vsebovati iskano besedilo pravilnikov in ga vrniti v polju `content` . Zvezek poizveduje po indeksu; ne ustvari ga in ne napolni z vsebino.

## Od prototipa do produkcije: kaj se dejansko spremeni

Prototipni in produkcijski agent imata isto osrednjo zanko — sklepanje, klicanje orodij, odgovarjanje. Spremeni se vse, kar obdaja to zanko. Model predstavlja morda 20 % produkcijskega agenta; preostalih 80 % je operativno ogrodje.

| Vidik | Prototip | Produkcija |
| --- | --- | --- |
| **Gostovanje** | Deluje v vašem zvezku | Deluje kot gostovana storitev z različicami in postopnim uvajanjem |
| **Identiteta** | Vaš `az login` žeton | Upravljana identiteta z omejenim RBAC |
| **Stanje** | V pomnilniku; ob ponovnem zagonu se izgubi | Shranjeno zunaj procesa (shramba niti, storitev pomnilnika) |
| **Napaka** | Vidite sled sklada | Ponovni poskusi, nadomestne možnosti, čakalna vrsta za neuspešna sporočila, opozorila |
| **Stroški** | »Saj stane le nekaj centov« | Spremljani za vsako zahtevo, usmerjani, predpomnjeni in omejeni s proračunom |
| **Kakovost** | Rezultat pregledate sami | Samodejno ovrednotena pred vsako izdajo |
| **Zaupanje** | Odobrite vsako dejanje | Pravilnik + človek v zanki za tvegana dejanja |

Zapomnite si to tabelo. Vsak spodnji razdelek ustreza eni od teh vrstic.

## Vzorci uvajanja agentov

Uporabljali boste tri vzorce, pogosto v kombinaciji.

Preden izberete produkcijsko izvajalno okolje, primerjajte [vrste Microsoftovih agentov na kratko v lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Izberite pozivnega agenta Foundry, če zadostujejo model, navodila in orodja, ali gostovanega agenta, če potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov. Pozivni agent z izvajalnim ogrodjem Microsoft Copilot (predogled) doda upravljano večstopenjsko delo z datotekami, orodji in veščinami, vendar Microsoft tega predogleda ne priporoča za produkcijske obremenitve. Izvajalno ogrodje je izbira izvajalnega okolja za pozivnega agenta, ne pa ločena vrsta agenta.

### 1. Agenti, ki gostujejo pri odjemalcu

Objekt agenta je del *vašega* procesa aplikacije. Vaša koda neposredno kliče ponudnika modela; zanka sklepanja se izvaja v vaši storitvi. Tako so delovale vse prejšnje lekcije.

- **Uporabite ga, kadar** potrebujete popoln nadzor nad zanko, lastno vmesno programsko opremo ali vdelujete agenta v obstoječe zaledje.
- **Slabost**: sami skrbite za razširjanje, stanje in odpornost.

### 2. Gostovani agenti (Foundry Agent Service)

Zapakirajte lastno kodo agenta in ogrodje v vsebnik. Vaša koda upravlja zanko sklepanja in orkestracijo; Foundry izvaja vsebnik ter zagotavlja končno točko, identiteto, razširjanje in opazljivost. To se razlikuje od pozivnega agenta, pri katerem Foundry upravlja tudi orkestracijo.

- **Uporabite ga, kadar** potrebujete lastno ogrodje, stanje, vmesno programsko opremo ali orkestracijo več agentov z gostovanjem, ki ga upravlja Foundry.
- **Slabost**: še vedno vzdržujete logiko agenta in odvisnosti, čeprav gostovanje upravlja Foundry.

### 3. Poteki dela agentov

Več agentov (in orodja) je povezanih v graf z izrecnim potekom nadzora — zaporednimi koraki, razvejanjem, vozlišči za človeško odobritev in trajnimi kontrolnimi točkami, na katerih se izvajanje lahko ustavi in nadaljuje. To je zmožnost **Workflows** ogrodja Microsoft Agent Framework, uporabljena pri uvajanju v velikem obsegu.

- **Uporabite ga, kadar** ena naloga vključuje več specializiranih agentov ali zahteva vmesni korak odobritve.
- **Slabost**: več sestavnih delov; potrebna je opazljivost na ravni orkestracije.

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

Uvedba agenta ni enkraten `push`. Gre za cikel, ki je zelo podoben ciklu izdaje programske opreme, saj točno to tudi je.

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

Ključna zamisel, prenesena iz [lekcije 10](../10-ai-agents-production/README.md): **je, da je vrednotenje brez povezave kontrolna točka, ne pa naknadna misel.** Nova različica agenta ne gre v izdajo, dokler ne doseže vaših pragov vrednotenja. Spletna opazljivost nato prenese napake iz resničnega sveta nazaj v nabor preskusov brez povezave. To je celoten cikel.

## Strategije za razširjanje

Razširjanje agenta se razlikuje od razširjanja brezstanjske spletne API-storitve, saj lahko vsaka zahteva sproži več dragih klicev modela in orodij. Večino bremena prevzamejo štiri tehnike.

**Obravnava zahtev brez stanja.** V pomnilniku procesa ne hranite stanja posameznih uporabnikov. Pogovorne niti shranjujte v shrambi niti Foundry ali storitvi pomnilnika, da lahko kateri koli primerek obravnava katero koli zahtevo. Tako lahko sistem vodoravno razširjate — dodajate primerke brez lepljivih sej.

**Usmerjanje modelov.** Vsaka zahteva ne potrebuje vašega najzmogljivejšega (in najdražjega) modela. Preproste zahteve — razvrščanje namena, kratki stvarni odgovori — usmerite k majhnemu in hitremu modelu, večji model pa prihranite za zahtevno sklepanje. Foundryjev **Model Router** lahko to opravi namesto vas, lahko pa sami uvedete preprost klasifikator. Različico »naredi sam« boste izdelali v praktični vaji.

**Predpomnjenje odgovorov.** Številna vprašanja za podporo so skoraj enaka (»Kako ponastavim geslo?«). Odgovore na pogosta vprašanja shranite v predpomnilnik in jih ponudite brez klica modela. Tudi skromna stopnja zadetkov v predpomnilniku občutno zniža stroške in zakasnitev.

**Sočasnost in povratni pritisk.** Ponudniki modelov omejujejo število zahtev. Omejite sočasnost, uporabite ponovne poskuse z eksponentnim podaljševanjem čakalnega časa in se ob napakah odzovite ustrezno (čakalni odgovor »že rešujemo« je boljši od napake 500).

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

Ne morete upravljati s tem, česar ne vidite. Kot smo obravnavali v lekciji 10, Microsoft Agent Framework izvorno ustvarja sledi **OpenTelemetry** — vsak klic modela, priklic orodja in korak orkestracije postane razpon. V produkciji te razpone izvozite v Microsoft Foundry (ali drugo zaledje, združljivo z OTel) , da lahko:

- Sledite posamezni pritožbi stranke od začetka do konca prek vseh klicev modelov in orodij.
- Spremljate zakasnitev p50/in p95 ter stroške na zahtevo skozi čas.
- Opozorite na nenadne poraste deleža napak in nepravilnosti v stroških, preden jih opazijo uporabniki (ali vaša finančna ekipa) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atributi, kot sta `customer.tier` in `routed.model` spremenijo množico sledi v vprašanja, na katera je mogoče odgovoriti (»Ali se zahteve poslovnih strank prepogosto usmerjajo k majhnemu modelu?«).

## Optimizacija stroškov

Pri produkcijskih agentih večino stroškov predstavljajo žetoni. Trije vzvodi po vrstnem redu vpliva:

1. **Izberite model ustrezne velikosti.** Majhen model, ki prestane vaše merilo vrednotenja, je skoraj vedno cenejši od velikega modela, ki ga prav tako prestane. Z vrednotenjem *dokažite* da je majhen model dovolj dober, namesto da bi zaradi previdnosti privzeto izbrali največjega.
2. **Usmerjajte glede na zahtevnost.** Kot zgoraj — ceno velikega modela plačujte samo za zahteve, ki potrebujejo sklepanje velikega modela.
3. **Obsežno predpomnite.** Najcenejši klic modela je tisti, ki ga sploh ne izvedete.

Merila vrednotenja in nadzor stroškov sta ista disciplina z dveh zornih kotov: vrednotenje določa *najnižjo sprejemljivo raven kakovosti*, usmerjanje in predpomnjenje pa poskrbita, da se čim bolj približate stroškom te *ravni* .

## Premisleki za uvajanje v podjetjih

**Upravljanje.** Gostovani agenti podedujejo Foundryjev RBAC, varnost vsebine in beleženje za revizije. Vsakemu agentu dodelite upravljano identiteto z najmanjšimi potrebnimi pravicami — dostop samo za branje do zbirke znanja, omejen dostop do API-ja za upravljanje zahtevkov, nič več.

**Človek v zanki.** Nekatera dejanja so preveč pomembna, da bi jih v celoti avtomatizirali — izdaja vračila denarja, izbris računa, posredovanje pravni ekipi. Microsoft Agent Framework podpira orodja, **za katera je potrebna odobritev** : agent predlaga dejanje, izvajanje se ustavi, človek ga odobri ali zavrne, nato pa se potek dela nadaljuje. Osnovni gradnik ste spoznali v [lekciji 6](../06-building-trustworthy-agents/README.md); tukaj ga uvedete.

**MCP v produkciji.** [MCP](../11-agentic-protocols/README.md) agentu omogoča uporabo zunanjih orodij prek standardnega vmesnika. V produkciji obravnavajte vsak strežnik MCP kot nezaupanja vredno mejo: določite različico strežnika, ga izvajajte z omejeno identiteto, preverjajte njegove izhode in mu nikoli ne razkrijte skrivnosti. Strežnik MCP je odvisnost, odvisnosti pa je treba posodabljati z varnostnimi popravki, revidirati in omejevati njihovo hitrost.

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

Ti trije diagrami — razvoj, uvajanje in izvajanje — prikazujejo istega agenta v treh življenjskih obdobjih. V nadaljevanju vas praktična vaja vodi skozi njegovo izdelavo.

## Praktična vaja: agent za podporo strankam, pripravljen za produkcijo

Odprite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) in jo predelajte od začetka do konca. Sestavili boste **agenta za podporo strankam Contoso** z vključenimi vsemi produkcijskimi vidiki:

1. **Klicanje orodij** — preverjanje stanja naročila in odpiranje zahtevkov za podporo.
2. **RAG** — odgovarjanje na vprašanja o pravilnikih na podlagi zbirke znanja (Azure AI Search, z nadomestno možnostjo v pomnilniku, da zvezek deluje tudi brez vira Search).
3. **Pomnilnik** — pomnjenje stranke med posameznimi deli pogovora.
4. **Usmerjanje modelov** — klasifikator zahtevnosti vsako zahtevo usmeri k manjšemu ali večjemu modelu.
5. **Predpomnjenje odgovorov** — ponavljajoča se vprašanja se odgovorijo iz predpomnilnika.
6. **Človeška odobritev** — vsako vračilo denarja počaka na odločitev, vračila nad določenim pragom pa mora odobriti človek.
7. **Cevovod vrednotenja** — majhen nabor preskusov brez povezave oceni agenta in služi kot merilo za izdajo.
8. **Opazljivost** — sledenje OpenTelemetry okoli vsake zahteve.

### Voden ogled

Zvezek je urejen tako, da je vsak produkcijski vidik v samostojnem razdelku, ki ga je mogoče zagnati. Njegovo jedro je obravnavalnik zahtev, ki združuje usmerjanje in predpomnjenje:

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

Merilo vrednotenja, ki varuje izdajo, je videti takole:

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

Preberite vsako vrstico — gradniki v zvezku so namenoma preprosti, da nič ne ostane skrito za klicem ogrodja.

## Preverjanje uvedenega agenta z dimnimi testi

Zgornji prehod za vrednotenje zažene *brez povezave* za objekt vašega agenta. Ko je agent uveden kot gostovani agent, potrebujete še eno, še cenejše preverjanje: **ali se uvedena končna točka dejansko odziva?**

Uspešna uvedba dokazuje le, da je nadzorna ravnina sprejela definicijo — ne dokazuje pa, da se agent odziva. Zaradi manjkajoče odvisnosti, napačnega usmerjanja modela ali potekle povezave lahko uvedba kaže zeleno stanje, agent pa ne vrne ničesar. A **dimni test** to preveri v nekaj sekundah ob vsaki uvedbi, brez stroškov celotnega vrednotenja.

To skladišče vključuje pripravljen cevovod za dimne teste, ki temelji na orodju [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) vsebuje pozive in trditve za preverjanje agenta za podporo Contoso (odgovori o pravilnikih, utemeljeni z viri, iskanje naročil, ohranjanje teme in neprekinjenost večizmeničnega pogovora). Katalogi za agente v drugih lekcijah so na voljo poleg njega — glejte [`tests/README.md`](../tests/README.md).
- **Potek dela** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se prijavi z Azure OIDC in pošlje poziv agenta na končno točko Responses z zahtevo POST; opravilo ne uspe, če katera koli trditev ni izpolnjena.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Zaženite ga na zavihku **Dejanja** ko je vaš agent uveden, ter navedite končno točko projekta Foundry in ime agenta. Zvezna identiteta pokliče končno točko, ne da bi spreminjala agenta: dodelite ji vlogo **Foundry Agent Consumer** za agenta ali projekt, če želite preskusiti več agentov. Plasti si predstavljajte kot piramido: dimni testi preverjajo, ali je agent (dosegljiv in se odziva?) zaženejo se ob vsaki uvedbi, vrednotenje brez povezave preveri, ali je agent (dovolj dober za izdajo?) zažene se pred promocijo, sprotno vrednotenje pa preveri (kako se obnese v resničnem okolju?) in se izvaja neprekinjeno.

## Preverjanje znanja

Preden se lotite naloge, preverite svoje razumevanje.

**1. Kolikšen delež produkcijskega agenta približno predstavlja »model« in kaj sestavlja preostanek?**

<details>
<summary>Odgovor</summary>

Model je manjšinski del sistema — pogosto se navaja, da predstavlja približno 20 %. Preostanek je operativno ogrodje: gostovanje in različice, identiteta in RBAC, zunanje shranjeno stanje, obravnava napak, sledenje stroškom, vrednotenje in nadzor s človekom v zanki. Prehod v produkcijo večinoma pomeni zgraditi vse, kar je *okoli* zanke sklepanja.
</details>

**2. Kdaj bi izbrali gostovani agent namesto agenta, ki gostuje pri odjemalcu?**

<details>
<summary>Odgovor</summary>

Gostovani agent je prava izbira, kadar želite ohraniti svoje ogrodje in zanko sklepanja, medtem ko Foundry upravlja gostovanje vsebnika, končno točko, skaliranje, identiteto in opazljivost. Svojo kodo in odvisnosti še vedno vzdržujete sami. Agenta, ki gostuje pri odjemalcu, izberite, kadar mora ta koda ostati v procesu vaše aplikacije; agenta s pozivom pa, kadar želite, da Foundry upravlja tudi orkestracijo.
</details>

**3. Zakaj mora biti skalabilen agent v lastnem pomnilniku procesa brez stanja?**

<details>
<summary>Odgovor</summary>

Tako lahko katera koli instanca obdela katero koli zahtevo, kar omogoča vodoravno skaliranje brez lepljivih sej. Stanje pogovora posameznega uporabnika se shrani zunaj procesa, v shrambi niti ali storitvi za pomnilnik. Če bi bilo stanje v pomnilniku procesa, bi ga ob ponovnem zagonu izgubili in obremenitve ne bi mogli prosto porazdeliti.
</details>

**4. Katero težavo rešuje usmerjanje modelov in kako je povezano z vrednotenjem?**

<details>
<summary>Odgovor</summary>

Usmerjanje pošilja preproste zahteve majhnemu, poceni in hitremu modelu, večji model pa prihrani za zahtevno sklepanje, s čimer nadzoruje zakasnitev in stroške. Povezano je z vrednotenjem, ker vrednotenje *dokazuje* da je manjši model dovolj dober za določeno vrsto zahtev — usmerjanje brez vrednotenja je ugibanje.
</details>

**5. Kaj je »prehod za vrednotenje« in kje je umeščen v življenjski cikel?**

<details>
<summary>Odgovor</summary>

Prehod za vrednotenje izvede nabor preskusov brez povezave za novo različico agenta in blokira uvedbo, če stopnja uspešnosti ne preseže praga. V življenjskem ciklu je umeščen med »različico« in »uvedbo«, tako da je kakovost pogoj za izdajo, ne pa nekaj, kar preverite šele po njej.
</details>

**6. Zakaj je treba strežnik MCP v produkciji obravnavati kot nezaupanja vredno mejo?**

<details>
<summary>Odgovor</summary>

Ker gre za zunanjo odvisnost, ki jo kliče vaš agent. Njeno različico morate zakleniti, zagnati jo z omejeno identiteto, preverjati njene izhode, omejiti število zahtev in ji nikoli ne razkriti skrivnosti — enako skrbno, kot ravnate s katero koli odvisnostjo tretje osebe. Njeni izhodi vplivajo na sklepanje agenta, zato zaupanje brez preverjanja pomeni varnostno tveganje.
</details>

**7. Katera posamezna sprememba običajno najbolj vpliva na stroške produkcijskega agenta in zakaj?**

<details>
<summary>Odgovor</summary>

Ustrezna izbira velikosti modela — uporabite najmanjši model, ki še vedno prestane vaš prehod za vrednotenje. Stroške večinoma določajo žetoni, manjši model, ki dosega zahtevano kakovost, pa je skoraj vedno cenejši od večjega. Predpomnjenje in usmerjanje stroške še dodatno zmanjšata, vendar ima izbira pravega osnovnega modela največji neposredni učinek.
</details>

**8. Kakšno vlogo imajo atributi razponov, kot sta `customer.tier` in `routed.model` pri opazljivosti?**

<details>
<summary>Odgovor</summary>

Surove sledi spremenijo v vprašanja o poslovanju, na katera je mogoče odgovoriti. Brez atributov imate pred seboj steno razponov; z njimi lahko vprašate: »Ali preveč pogosto usmerjamo poslovne uporabnike k manjšemu modelu?« ali »Kateri model obravnava naše najpočasnejše zahteve?« Atributi vam omogočajo razčlenitev telemetrije glede na razsežnosti, ki so pomembne za vaše delovanje.
</details>

## Naloga

Vzemite agenta za podporo strankam iz praktične vaje in ga prilagodite posebnemu scenariju: **agent za podporo pri naročniškem obračunavanju za podjetje SaaS.**

Vaša oddaja mora:

1. **Zamenjajte orodja** z orodji, primernimi za obračunavanje: `get_subscription_status`, `get_invoice`, in `issue_credit` (dobropisi nad $50 zahtevajo odobritev človeka).
2. **Dodajte tri dokumente RAG** o pravilniku podjetja za vračila, obračunskem ciklu in pravilniku o odpovedi.
3. **Razširite nabor za vrednotenje** na vsaj osem primerov, vključno z vsaj dvema, ki bi morala *morala* sprožiti pot odobritve človeka, in potrdite, da vaš prehod za vrednotenje pravilno odloči o uspehu ali neuspehu.
4. **Dodajte eno poročilo o stroških**: po tem, ko skozi agenta pošljete deset raznolikih poizvedb; izpišite, koliko jih je obdelal manjši model, koliko večji model in koliko jih je bilo postreženih iz predpomnilnika.

Napišite kratek odstavek (v celici Markdown) in pojasnite, katero pravilo za usmerjanje modelov ste izbrali ter kako bi ga preverili z resničnim prometom. Pravilnega odgovora ni — ocenili bomo, ali so pomisleki glede produkcije medsebojno smiselno povezani.

## Povzetek

V tej lekciji ste z Microsoft Foundry agent iz prototipa prenesli v produkcijo:

- Prehod v produkcijo večinoma pomeni vzpostaviti **operativno ogrodje** okoli modela — gostovanje, identiteto, stanje, obravnavo napak, stroške, kakovost in zaupanje.
- Spoznali ste tri **vzorce uvajanja** — gostovanje pri odjemalcu, gostovane agente in poteke dela agentov — ter primere, za katere je primeren vsak od njih.
- Sprehodili ste se skozi **življenjski cikel agenta**, in spoznali, kako vrednotenje brez povezave **deluje kot prehod za izdajo** ter kako sprotna opazljivost vrača informacije o napakah v nabor preskusov.
- Uporabili ste **strategije skaliranja** — zasnovo brez stanja, usmerjanje modelov, predpomnjenje in omejeno sočasno izvajanje — ter jih povezali z **optimizacijo stroškov**.
- Vključili ste **podjetniške varnostne mehanizme**: RBAC, odobritev s človekom v zanki in varno integracijo MCP za produkcijo.
- Zgradili ste **za produkcijo pripravljenega agenta za podporo strankam** ki vse te vidike povezuje v delujoči kodi.

V naslednji lekciji boste ubrali nasprotno pot: namesto da bi agente širili v oblak, jih boste prenesli *nazaj* na en sam razvijalski računalnik in jih poganjali v celoti lokalno.

## Dodatni viri

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pregled storitve Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Usmerjevalnik modelov v Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Ste pripravljeni na izdajo?

Spoznali ste operativno ogrodje produkcijskega agenta: vzorce uvajanja, prehode za vrednotenje, opazljivost, nadzor stroškov in varnostne mehanizme za podjetja. Lekciji 17 in 18 nadaljujeta tečaj z lokalnimi agenti in varnostjo agentov. Če želite ločeno, celovito pot do produkcije, ki te prakse povezuje pri enem agentu, si oglejte:

**[Ustvarjanje agentov UI od začetka do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je zasnovano tako, da mu sledite po vrsti na enem primeru: agentu za **uvajanje razvijalcev**. Agenta vodi skozi celoten življenjski cikel:

- **Načrtujte**, in nato **zgradite** z ogrodjem Microsoft Agent Framework.
- **Vrednotite** v Microsoft Foundry po istem načelu prehoda za izdajo, ki ste ga uporabili v tej lekciji.
- **Uvedite** ga kot gostovani agent in pripravite za produkcijo: upravljanje, pomnilnik, nabor orodij prek MCP in A2A.

Tečaj povezuje vidike produkcije, obravnavane tukaj, skozi celoten življenjski cikel enega agenta.

## Prejšnja lekcija

[Ustvarjanje agentov za upravljanje računalnika (CUA)](../15-browser-use/README.md)

## Naslednja lekcija

[Ustvarjanje lokalnih agentov UI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->