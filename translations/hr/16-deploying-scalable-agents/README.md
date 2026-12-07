# Postavljanje skalabilnih agenata s Microsoft Foundry

![Postavljanje skalabilnih agenata](../../../translated_images/hr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do ovog trenutka na tečaju ste izgradili agente koji rade na vašem prijenosnom računalu, unutar bilježnice, pokretani s `az login` i nekoliko varijabli okruženja. To je upravo pravi način za učenje. Nije pravi način za pokretanje agenta od kojega tisuće korisnika ovise u 3 ujutro.

Ova lekcija govori o jazu između "radi na mom računalu" i "radi pouzdano i pristupačno u produkciji." Taj jaz zatvaramo koristeći **Microsoft Foundry** i **Microsoft Foundry Agent Service**, i to tako što gradimo pravog korisničkog podržavajućeg agenta koji ima alate, dohvaćanje podataka, memoriju, evaluaciju i nadzor.

## Uvod

Ova lekcija će pokriti:

- Razliku između **prototipnog agenta** i **postavljenog agenta**, i zašto je prijelaz uglavnom o svemu *oko* modela.
- **Obrasce postavljanja** za agente: klijent-ugrađeni, usluga-hostirani (Hosted Agents) i orkestrirani kroz tok rada.
- **Životni ciklus agenta** na Microsoft Foundry — kreiraj, verzioniraj, postavi, evaluiraj, promatraj, povuci iz upotrebe.
- **Strategije skaliranja**: usmjeravanje modela, predmemoriranje, konkurentnost i dizajn bez stanja.
- **Promatranje** uz OpenTelemetry i Foundry praćenje.
- **Optimizacija troškova** kroz izbor modela, usmjeravanje i evaluacijske kontrolne točke.
- **Razmatranja za poduzeća**: upravljanje, ljudsko odobrenje i sigurno pokretanje MCP servera u produkciji.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Odabrati pravi obrazac postavljanja za zadani radni opterećenje agenta.
- Postaviti agenta na Microsoft Foundry Agent Service tako da bude verzioniran, upravljan i promatran.
- Instrumentirati agenta za praćenje i povezati evaluacijsku cjevovod koji se pokreće prije svakog izdanja.
- Primijeniti usmjeravanje modela i predmemoriranje kako biste držali latenciju i troškove pod kontrolom u velikoj mjeri.
- Dodati ljudsku kontrolu za visoko rizične radnje i integrirati MCP server na siguran način u produkciji.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili ranije lekcije i da ste upoznati s:

- Izgradnjom agenata s [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcija 14).
- [Korištenje alata](../04-tool-use/README.md) (Lekcija 4) i [Agentic RAG](../05-agentic-rag/README.md) (Lekcija 5).
- [Memorijom agenata](../13-agent-memory/README.md) (Lekcija 13) i [Agentic protokolima / MCP](../11-agentic-protocols/README.md) (Lekcija 11).
- [Promatranjem i evaluacijom](../10-ai-agents-production/README.md) (Lekcija 10) — ova lekcija izravno nadograđuje na to.

Također će vam trebati:

- **Azure pretplata** i **Microsoft Foundry projekt** s barem jednim postavljenim chat modelom.
- **Azure CLI** autentificiran (`az login`).
- Python 3.12+ i pakete u repozitoriju [`requirements.txt`](../../../requirements.txt).

## Od prototipa do produkcije: što se zapravo mijenja

Prototipni agent i produkcijski agent dijele istu osnovnu petlju — razmišljaj, pozivaj alate, odgovori. Ono što se mijenja je sve što okružuje tu petlju. Model čini možda 20% produkcijskog agenta; ostalih 80% je operativni kostur.

| Briga | Prototip | Produkcija |
| --- | --- | --- |
| **Hostanje** | Radi u vašoj bilježnici | Radi kao uslužna usluga, verzionirana i objavljena |
| **Identitet** | Vaš `az login` token | Upravljani identitet s ograničenim RBAC-om |
| **Stanje** | U memoriji, gubi se pri ponovnom pokretanju | Eksternalizirano (spremište niti, servis memorije) |
| **Kvarovi** | Vidite traceback | Pokušaji ponovo, rezervne opcije, mrtva slova, upozorenja |
| **Trošak** | "To su nekoliko centi" | Praćeno po zahtjevu, usmjereno, predmemorirano, budžetirano |
| **Kvaliteta** | Vizualno procjenjujete izlaz | Evaluirano automatski prije svakog izdanja |
| **Povjerenje** | Odobravate svaku radnju | Pravila + čovjek u petlji za rizične radnje |

Zapamtite ovu tablicu. Svaki odjeljak ispod odgovara jednom od ovih redaka.

## Obrasci postavljanja agenata

Postoje tri obrasca koje ćete koristiti, često u kombinaciji.

Prije nego što odaberete produkcijsko vrijeme izvođenja, usporedite [Microsoft vrste agenata na brz pogled u Lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-tipovi-agenata-na-prvi-pogled). Odaberite Foundry prompt agenta kada su model, upute i alati dovoljni, ili hostiranog agenta kada vam treba vlastiti okvir, stanje, middleware ili orkestracija više agenata. Prompt agent s Microsoft Copilot harnessom (pregled) dodaje upravljane višestepene datoteke, alate i vještine, ali Microsoft ne preporučuje ovaj pregled za produkcijska radna opterećenja. Harness je izbor vremena izvođenja za prompt agenta, ne zasebna vrsta agenta.

### 1. Klijent-hostirani agenti

Objekt agenta živi unutar *vašeg* aplikacijskog procesa. Vaš kod poziva pružatelja modela izravno; petlja razmišljanja radi u vašoj usluzi. To je ono što je svaka prethodna lekcija radila.

- **Koristite ga kada** trebate potpunu kontrolu nad petljom, prilagođeni middleware ili ugrađujete agenta unutar postojećeg backend-a.
- **Kompenzacija**: sami upravljate skaliranjem, stanjem i otpornosti.

### 2. Hostirani agenti (Foundry Agent Service)

Zapakirajte vlastiti kod i okvir agenta u kontejner. Vaš kod upravlja petljom razmišljanja i orkestracijom; Foundry pokreće kontejner i pruža krajnju točku, identitet, skaliranje i promatranje. Ovo se razlikuje od prompt agenta, gdje Foundry također upravlja orkestracijom.

- **Koristite ga kada** trebate vlastiti okvir, stanje, middleware ili orkestraciju više agenata s Foundry-jem upravljanim hostanjem.
- **Kompenzacija**: i dalje održavate logiku svog agenta i ovisnosti, iako Foundry upravlja hostanjem.

### 3. Tokovi rada agenata

Više agenata (i alata) sastavljeni su u graf s eksplicitnim kontrolnim tokom — uzastopni koraci, razgranavanje, čvorovi ljudskog odobrenja i trajne kontrolne točke koje se mogu pauzirati i nastaviti. Ovo je mogućnost Microsoft Agent Framework **Workflows** primijenjena na razini postavljanja.

- **Koristite ga kada** jedna zadaća obuhvaća nekoliko specijaliziranih agenata ili zahtijeva korak odobrenja usred.
- **Kompenzacija**: više pokretnih dijelova; treba promatračko upravljanje razinom orkestracije.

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

## Životni ciklus agenta na Microsoft Foundry

Postavljanje agenta nije jednokratna `push`. To je petlja, i izgleda slično ciklusu izdanja softvera jer to i jest.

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

Ključna ideja, preuzeta iz [Lekcije 10](../10-ai-agents-production/README.md): **offline evaluacija je kontrolna točka, a ne naknadni dodatak.** Nova verzija agenta ne izdanja se ako ne prođe vaše pragove evaluacije. Online promatranje zatim vraća stvarne greške u vaš skup testova za offline evaluaciju. To je cijela petlja.

## Strategije skaliranja

Skaliranje agenta razlikuje se od skaliranja bezsttanjskog web API-ja, jer svaki zahtjev može pokrenuti više skupih poziva modelu i alatima. Četiri tehnike nose većinu opterećenja.

**Rukovanje zahtjevima bez stanja.** Ne držite nikakvo stanje po korisniku u memoriji procesa. Spremite konverzacijske niti u Foundry thread store ili memorijski servis kako bi bilo koja instanca mogla obraditi bilo koji zahtjev. Ovo vam omogućuje horizontalno skaliranje — dodajte instance, bez "ljepljivih" sesija.

**Usmjeravanje modela.** Nije svaki zahtjev potreban za vaš najsposobniji (i najskuplji) model. Usmjerite jednostavne zahtjeve — klasifikaciju namjere, kratke faktualne odgovore — prema malom, brzom modelu, a veliki model rezervirajte za stvarno rezoniranje. Foundry **Model Router** to može učiniti za vas, ili možete sami implementirati lagani klasifikator. Izgradit ćete verziju sami u laboratoriju.

**Predmemoriranje odgovora.** Mnogi upiti korisničke podrške su gotovo isti ("kako resetirati lozinku?"). Predmemorirajte odgovore na česta pitanja i poslužite ih bez poziva modelu uopće. Čak i skromna stopa pogodaka u predmemoriji značajno smanjuje troškove i latenciju.

**Konkurentnost i pritisak.** Pružatelji modela imaju ograničenja brzine. Ograničite konkurentnost, koristite pokušaje ponovo s eksponencijalnim povratom unatrag i padajte na milost na lijep način (čekajuća poruka "radimo na tome" je bolja od greške 500).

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

## Promatranje u produkciji

Ne možete upravljati onime što ne možete vidjeti. Kao što je objašnjeno u Lekciji 10, Microsoft Agent Framework emitira **OpenTelemetry** tragove nativno — svaki poziv modelu, poziv alatu i korak orkestracije postaje raspon. U produkciji te rasponе izvozite u Microsoft Foundry (ili bilo koji OTel-kompatibilni backend) da biste mogli:

- Pratiti jedan korisnički prigovor end-to-end kroz svaki poziv modelu i alatu.
- Pratiti latenciju p50/p95 i troškove po zahtjevu tijekom vremena.
- Upozoriti na skokove u stopi pogrešaka i anomalije u troškovima prije nego što vaši korisnici (ili financijski tim) to primijete.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributi poput `customer.tier` i `routed.model` pretvaraju zid tragova u pitanja na koja se može odgovoriti ("Jesu li enterprise korisnici premalo često usmjereni na mali model?").

## Optimizacija troškova

Troškovi u produkcijskim agentima dominiraju tokeni. Tri poluge, po redu utjecaja:

1. **Pravilno veličajte model.** Mali model koji prolazi vašu evaluacijsku kontrolu gotovo je uvijek jeftiniji od velikog modela koji također prolazi. Koristite evaluaciju da *dokažete* da je mali model dovoljan umjesto da iz opreza birate najveći model.
2. **Usmjeravajte prema složenosti.** Kao gore — plaćajte cijenu velikog modela samo za zahtjeve koje zahtijevaju rezoniranje velikim modelom.
3. **Predmemorirajte agresivno.** Najjeftiniji poziv modelu je onaj koji nikad ne napravite.

Evaluacijske kontrolne točke i kontrola troškova su ista disciplina promatrana iz dva kuta: evaluacija vam kaže *donju liniju kvalitete*, a usmjeravanje i predmemoriranje drže vas što bliže toj donjoj *cijeni*.

## Razmatranja za postavljanje u poduzećima

**Upravljanje.** Hostirani agenti nasljeđuju Foundryjev RBAC, sigurnost sadržaja i zapisnike revizije. Dajte svakom agentu upravljani identitet s najmanjim potrebnim privilegijama — pristup samo za čitanje bazi znanja, ograničen pristup API-ju za tikete, ništa više.

**Čovjek u petlji.** Neke radnje su previše važne da bi se automatizirale izravno — izdavanje povrata novca, brisanje računa, eskalacija pravnom timu. Microsoft Agent Framework podržava alate koji zahtijevaju **odobrenje**: agent predloži radnju, izvršenje se pauzira, čovjek odobri ili odbije, i tok rada se nastavlja. Vidjeli ste ovu primitivnu funkciju u [Lekciji 6](../06-building-trustworthy-agents/README.md); ovdje je postavljate.

**MCP u produkciji.** [MCP](../11-agentic-protocols/README.md) omogućuje vašem agentu konzumaciju vanjskih alata putem standardnog sučelja. U produkciji, tretirajte svaki MCP server kao nepouzdanu granicu: pinujte verziju servera, pokrećite ga s ograničenim identitetom, provjeravajte njegove izlaze i nikada mu ne izlažite tajne. MCP server je ovisnost, a ovisnosti se krpaju, revidiraju i ograničavaju izmjene.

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

Ta tri dijagrama — razvoj, postavljanje, vrijeme izvođenja — predstavljaju istog agenta u tri faze života. Laboratorij koji slijedi vodi vas kroz njegovu izgradnju.

## Praktični laboratorij: Agent korisničke podrške spreman za produkciju

Otvorite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i prođite kroz njega od početka do kraja. Sastavit ćete **Contoso agenta korisničke podrške** sa svim uloženim proizvodnim funkcijama:

1. **Pozivanje alata** — provjera statusa narudžbe i otvaranje tiketa za podršku.
2. **RAG** — odgovori na pitanja o politici iz baze znanja (Azure AI Search, s in-memory fallbackom tako da bilježnica radi bez Search resursa).
3. **Memorija** — pamćenje korisnika kroz dijaloge.
4. **Usmjeravanje modela** — klasifikator složenosti usmjerava svaki zahtjev na mali ili veliki model.
5. **Predmemoriranje odgovora** — ponovljena pitanja se poslužuju iz predmemorije.
6. **Ljudsko odobrenje** — povrati iznad određenog praga čekaju na ručno odobrenje.
7. **Evaluacijski cjevovod** — mali skup offline testova ocjenjuje agenta i služi kao kontrola za izdanje.
8. **Promatranje** — OpenTelemetry praćenje svakog zahtjeva.

### Pregled

Bilježnica je organizirana tako da je svaki proizvodni aspekt samostalan i izvršiv odjeljak. Srce je rukovatelj zahtjevima s usmjeravanjem i predmemoriranjem:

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

Kontrolna točka evaluacije koja čuva izdanje izgleda ovako:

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

Pročitajte svaki redak — bilježnica namjerno drži primitivne funkcije male tako da ništa nije skrivano iza poziva okvira.

## Validacija postavljenog agenta pomoću testova dimnjaka

Gornja evaluacijska kontrolna točka se pokreće *offline* protiv vašeg objekta agenta. Kad je agent postavljen kao Hosted Agent, treba vam još jedna, čak jeftinija provjera: **odgovara li postavljena krajnja točka uopće?**

Postavljanje "uspješno" samo dokazuje da je kontrolna ravnina prihvatila definiciju — ne dokazuje da agent odgovara. Nedostajuća ovisnost, pogrešno usmjeravanje modela ili istekla veza može ostaviti zeleno postavljanje koje ne vraća ništa. **Test dimnjaka** to uhvati u nekoliko sekundi, na svakom postavljanju, bez troška pune evaluacije.

Ovaj repozitorij dolazi s spremnom cjevovodom za test dimnjaka izgrađenim na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub akciji:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sadrži upite i tvrdnje za Contoso podršku agenta (odgovore utemeljene na pravilima, provjeru narudžbi, ostanak na temi i kontinuitet višetrurnih razgovora). Katalogi za agente drugih lekcija nalaze se uz njega — vidi [`tests/README.md`](../tests/README.md).
- **Radni tijek** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se prijavljuje putem Azure OIDC i šalje POST zahtjeve s upitima na Responses endpoint agenta, neuspjeh na bilo koju tvrdnju zaustavlja zadatak.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Pokreni to s kartice **Actions** nakon što je tvoj agent implementiran, unoseći tvoju Foundry projekt endpoint adresu i ime agenta. Federirana identifikacija treba ulogu **Azure AI User** u okviru Foundry projekta. Zamislite slojeve kao piramidu: provjere dima (dostupno i reagira?) se pokreću kod svake implementacije, offline evaluacija (dovoljno dobra za isporuku?) se vrši prije promocije, a online evaluacija (kako se ponaša u stvarnom okruženju?) se vrši kontinuirano.

## Provjera znanja

Testiraj svoje razumijevanje prije nego nastaviš na zadatak.

**1. Otprilike koliko proizvodnog agenta čini "model", a što je ostatak?**

<details>
<summary>Odgovor</summary>

Model je manjina sustava — često se navodi oko 20%. Ostatak je operativni skelet: hostanje i verzioniranje, identitet i RBAC, eksternalizirano stanje, upravljanje greškama, praćenje troškova, evaluacija i kontrole s uključenim čovjekom. Premještanje u produkciju uglavnom znači izgradnju svega *oko* petlje rezoniranja.
</details>

**2. Kada biste odabrali Hosted Agent umjesto klijentski hostiranog agenta?**

<details>
<summary>Odgovor</summary>

Odaberi hosted agenta kada želiš zadržati vlastiti framework i petlju rezoniranja dok Foundry upravlja hostanjem kontejnera, endpointom, skaliranjem, identitetom i promatranjem. Još uvijek održavaš svoj kod i zavisnosti. Odaberi klijentski hostiranog kada taj kod mora ostati u vlastitom procesnom okruženju; odaberi prompt agenta kada želiš da Foundry upravlja i orkestracijom.
</details>

**3. Zašto skalabilni agent mora biti bezstanje u vlastitoj memoriji procesa?**

<details>
<summary>Odgovor</summary>

Tako da bilo koja instanca može obraditi bilo koji zahtjev, što omogućava horizontalno skaliranje bez veza sesija. Stanje po korisniku se eksternalizira u pohranu konverzacije ili memorijsku uslugu. Ako bi stanje bilo u memoriji procesa, izgubio bi ga pri ponovnom pokretanju i ne bi mogao slobodno distribuirati opterećenje.
</details>

**4. Koji problem rješava usmjeravanje modela i kako se odnosi na evaluaciju?**

<details>
<summary>Odgovor</summary>

Usmjeravanje šalje jednostavne zahtjeve malom, jeftinom i brzom modelu i rezervira veliki model za stvarno rezoniranje, kontrolirajući i latenciju i trošak. Odnosi se na evaluaciju jer upravo evaluacija *dokazuje* da je mali model dovoljan za određenu vrstu zahtjeva — usmjeravanje bez evaluacije je nagađanje.
</details>

**5. Što je "evalucijsko stupalo" i gdje se nalazi u životnom ciklusu?**

<details>
<summary>Odgovor</summary>

Evalucijsko stupalo provodi offline testni skup na novoj verziji agenta i blokira implementaciju ako stopa prolaza ne prijeđe prag. Nalazi se između "verzije" i "implementacije" u životnom ciklusu, čineći kvalitetu preduvjetom za izdavanje, a ne nečim što provjeravaš nakon isporuke.
</details>

**6. Zašto MCP server u produkciji treba smatrati nepouzdanim granicom?**

<details>
<summary>Odgovor</summary>

Zato što je vanjska ovisnost u koju tvoj agent poziva. Trebaš fiksirati njegovu verziju, pokretati ga s ograničenim identitetom, validirati njegove izlaze, ograničiti brzinu poziva i nikada ne izlagati tajne njemu — ista disciplina kao i za svaku treću ovisnost. Njegovi izlazi ulaze u rezoniranje agenta, stoga neprovjereno povjerenje je sigurnosni rizik.
</details>

**7. Koja jedina promjena obično najviše utječe na trošak produkcijskog agenta i zašto?**

<details>
<summary>Odgovor</summary>

Pravilno dimenzioniranje modela — korištenje najmanjeg modela koji ipak prolazi tvoje evalucijsko stupalo. Trošak dominiraju tokeni, a manji model koji zadovoljava kvalitetu gotovo je uvijek jeftiniji od većeg. Keširanje i usmjeravanje dodatno smanjuju trošak, ali odabir pravog baznog modela ima najveći izravan učinak.
</details>

**8. Koju ulogu imaju atributi trajanja poput `customer.tier` i `routed.model` u promatranju?**

<details>
<summary>Odgovor</summary>

Oni pretvaraju sirove tragove u odgovarajuća poslovna pitanja. Bez atributa imaš zid trajanja; s njima možeš pitati "Jesu li korporativni korisnici prečesto usmjereni na mali model?" ili "Koji model obrađuje naše najsporije zahtjeve?" Atributi su način na koji segmentiraš telemetriju po dimenzijama koje su bitne za tvoju operaciju.
</details>

## Zadatak

Uzmi korisničkog agenta za podršku iz laboratorija i učvrsti ga za specifični scenarij: **agent za podršku naplati pretplate za SaaS tvrtku.**

Tvoj prijedlog treba:

1. **Zamijenite alate** onima relevantnima za fakturiranje: `get_subscription_status`, `get_invoice` i `issue_credit` (krediti iznad $50 zahtijevaju ljudsku potvrdu).
2. **Dodajte tri RAG dokumenta** koja pokrivaju politiku povrata tvrtke, ciklus fakturiranja i politiku otkazivanja.
3. **Proširite skup evaluacije** na najmanje osam slučajeva, uključujući barem dva koja *bi trebala* pokrenuti put ljudske potvrde, i potvrdite da vaša ocjena ispravno prolazi ili ne prolazi.
4. **Dodajte jedan izvještaj o troškovima**: nakon što pokrenete deset miješanih upita preko agenta, ispišite koliko ih je išlo na mali model, koliko na veliki model i koliko je posluženo iz predmemorije.

Napišite kratak odlomak (u markdown ćeliji) u kojem objašnjavate koje pravilo usmjeravanja modela ste odabrali i kako biste ga validirali s pravom prometom. Ne postoji jedan ispravan odgovor — ocjenjuje se jeste li povezali produkcijske zahtjeve na koherentan način.

## Sažetak

U ovoj lekciji premjestili ste agenta iz prototipa u produkciju koristeći Microsoft Foundry:

- Prijelaz u produkciju uglavnom se odnosi na **operativni kostur** oko modela — hosting, identitet, stanje, rukovanje pogreškama, troškovi, kvaliteta i povjerenje.
- Naučili ste tri **obrasca implementacije** — klijent-hosting, Hosted Agents i Agent Workflows — i kada se svaki primjenjuje.
- Prošli ste kroz **životni ciklus agenta**, gdje offline **evaluacija djeluje kao prolazni ispit za izdanje**, a online vidljivost vraća informacije o pogreškama u skup testova.
- Primijenili ste **strategije skaliranja** — bezdržavni dizajn, usmjeravanje modela, keširanje i ograničena konkurentnost — i povezali ih s **optimizacijom troškova**.
- Povezali ste **kontrole na razini poduzeća**: RBAC, odobrenje s ljudskim sudjelovanjem i sigurna integracija MCP-a za produkcijsko okruženje.
- Izgradili ste **agent za korisničku podršku spreman za produkciju** koji povezuje sve ove aspekte u izvršivi kod.

Sljedeća lekcija kreće u suprotnom smjeru: umjesto skaliranja agenata u oblak, spustit ćete ih *dolje* na jedno razvojno računalo i pokretati ih u potpunosti lokalno.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentacija Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Pregled Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router u Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Prethodna lekcija

[Izgradnja agenata za korištenje računala (CUA)](../15-browser-use/README.md)

## Sljedeća lekcija

[Kreiranje lokalnih AI agenata](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->