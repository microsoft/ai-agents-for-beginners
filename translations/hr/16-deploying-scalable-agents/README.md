# Implementacija skalabilnih agenata uz Microsoft Foundry

![Implementacija skalabilnih agenata](../../../translated_images/hr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Dosad ste u ovom tečaju izradili agente koji se izvode na vašem prijenosnom računalu, unutar bilježnice, a njima upravlja `az login` i nekoliko varijabli okruženja. To je upravo pravi način za učenje. No nije pravi način za pokretanje agenta o kojem tisuće korisnika ovise u 3 ujutro.

Ova je lekcija posvećena razlici između „radi na mom računalu” i „radi pouzdano i povoljno u produkciji”. Tu razliku premošćujemo pomoću **Microsoft Foundry** i **Microsoft Foundry Agent Service**, i to tako što izrađujemo pravog agenta za korisničku podršku s alatima, dohvatom podataka, memorijom, evaluacijom i nadzorom.

## Uvod

U ovoj ćete lekciji naučiti:

- Razliku između **agenta prototipa** i **implementiranog agenta**, te zašto se prijelaz uglavnom odnosi na sve što je *oko* modela.
- **Obrasce implementacije** agenata: u klijentu, u usluzi (hostane agente), i orkestraciju tijeka rada.
- Životni ciklus **agenta** u okruženju Microsoft Foundry — izrada, verzioniranje, implementacija, evaluacija, nadzor i povlačenje.
- **Strategije skaliranja**: usmjeravanje modela, predmemoriranje, konkurentnost i dizajn bez stanja.
- **Uočljivost** uz OpenTelemetry i praćenje u Foundryju.
- **Optimizacija troškova** odabirom modela, usmjeravanjem i evaluacijskim pragovima.
- **Razmatranja za poduzeća**: upravljanje, ljudsko odobrenje i sigurno pokretanje MCP poslužitelja u produkciji.

## Ciljevi učenja

Po završetku ove lekcije znat ćete kako:

- Odabrati odgovarajući obrazac implementacije za određeno opterećenje agenta.
- Implementirati agenta u Microsoft Foundry Agent Service tako da bude verzioniran, pod upravljanjem i pod nadzorom.
- Instrumentirati agenta za praćenje i postaviti evaluacijski cjevovod koji se pokreće prije svakog izdanja.
- Primijeniti usmjeravanje modela i predmemoriranje kako bi se latencija i troškovi držali pod kontrolom pri velikom opterećenju.
- Dodati ljudski prag odobrenja za visokorizične radnje i na siguran način integrirati MCP poslužitelj u produkciju.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili prethodne lekcije i da se snalazite u sljedećem:

- Izrada agenata pomoću [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcija 14).
- [Upotreba alata](../04-tool-use/README.md) (Lekcija 4) i [Agentic RAG](../05-agentic-rag/README.md) (Lekcija 5).
- [Memorija agenata](../13-agent-memory/README.md) (Lekcija 13) i [Agentski protokoli / MCP](../11-agentic-protocols/README.md) (Lekcija 11).
- [Uočljivost i evaluacija](../10-ai-agents-production/README.md) (Lekcija 10) — ova se lekcija izravno nadovezuje na nju.

Trebat će vam i:

- Pretplata na **Azure** i projekt **Microsoft Foundry** s najmanje jednim implementiranim modelom za razgovor.
- Azure CLI **Azure CLI** prijavljen u direktorij projekta, s ulogom **Foundry User** u projektu. Slijedite upute za [postavljanje tečaja i provjere prijave](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ i paketi iz repozitorija [`requirements.txt`](../../../requirements.txt).

Za cijelu bilježnicu dovoljni su jedna implementacija i podaci pravilnika u memoriji. Da biste isprobali dvije razine usmjeravanja, postavite `AZURE_AI_SMALL_MODEL` i `AZURE_AI_LARGE_MODEL` na stvarne nazive implementacija u istom projektu. Za neobaveznu upotrebu Azure AI Searcha navedite oboje: `AZURE_SEARCH_SERVICE_ENDPOINT` i ključ upita samo za čitanje u `AZURE_SEARCH_API_KEY`. Postojeći indeks (`contoso-policies`, ili `AZURE_SEARCH_INDEX_NAME`) mora sadržavati tekst pravilnika koji se može pretraživati te ga vratiti u polju `content` . Bilježnica šalje upite indeksu; ne stvara ga niti popunjava.

## Od prototipa do produkcije: što se zapravo mijenja

Prototip agenta i produkcijski agent dijele istu osnovnu petlju — zaključivanje, pozivanje alata, odgovor. Mijenja se sve što tu petlju okružuje. Model čini možda 20 % produkcijskog agenta; preostalih 80 % čini operativni kostur.

| Aspekt | Prototip | Produkcija |
| --- | --- | --- |
| **Hosting** | Izvodi se u vašoj bilježnici | Izvodi se kao hostana usluga, s verzijama i postupnim uvođenjem |
| **Identitet** | Vaš `az login` token | Upravljani identitet s ograničenim RBAC ovlastima |
| **Stanje** | U memoriji, gubi se pri ponovnom pokretanju | Pohranjeno izvan procesa (pohrana dretvi, usluga memorije) |
| **Pogreška** | Vidite ispis stoga poziva | Ponovni pokušaji, rezervne mogućnosti, red neuspjelih poruka, upozorenja |
| **Trošak** | „To je tek nekoliko centi” | Prati se po zahtjevu, usmjerava, predmemorira i ograničava proračunom |
| **Kvaliteta** | Procjenjujete izlaz od oka | Automatski se evaluira prije svakog izdanja |
| **Povjerenje** | Odobravate svaku radnju | Pravilnik + ljudska provjera za rizične radnje |

Imajte ovu tablicu na umu. Svaki odjeljak u nastavku odgovara jednom od ovih redaka.

## Obrasci implementacije agenata

Postoje tri obrasca koja ćete koristiti, često u kombinaciji.

Prije odabira produkcijskog okruženja za izvođenje usporedite [vrste agenata u Microsoftu na prvi pogled u 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Odaberite prompt-agenta u Foundryju kada su dovoljni model, upute i alati, a hostanog agenta kada su vam potrebni vlastiti okvir, stanje, međuprogramska oprema ili orkestracija više agenata. Prompt-agent s okvirom Microsoft Copilot (pretpregled) omogućuje upravljani rad s datotekama, alatima i vještinama u više koraka, no Microsoft ne preporučuje ovaj pretpregled za produkcijska opterećenja. Okvir je izbor okruženja za izvođenje prompt-agenta, a ne zasebna vrsta agenta.

### 1. Agenti smješteni u klijentu

Objekt agenta nalazi se unutar procesa *vaše* aplikacije. Vaš kod izravno poziva pružatelja modela; petlja zaključivanja izvodi se u vašoj usluzi. Tako su funkcionirale sve prethodne lekcije.

- **Koristite ga kada** vam je potrebna potpuna kontrola nad petljom, prilagođena međuprogramska oprema ili ugrađujete agenta u postojeću pozadinsku uslugu.
- **Nedostatak**: sami upravljate skaliranjem, stanjem i otpornosti na pogreške.

### 2. Hostani agenti (Foundry Agent Service)

Zapakirajte vlastiti kod agenta i okvir u spremnik. Vaš kod upravlja petljom zaključivanja i orkestracijom; Foundry pokreće spremnik i pruža krajnju točku, identitet, skaliranje i uočljivost. To se razlikuje od prompt-agenta, kod kojeg Foundry upravlja i orkestracijom.

- **Koristite ga kada** su vam potrebni vlastiti okvir, stanje, međuprogramska oprema ili orkestracija više agenata uz hosting kojim upravlja Foundry.
- **Nedostatak**: i dalje održavate logiku agenta i ovisnosti, iako Foundry upravlja hostingom.

### 3. Tijekovi rada agenata

Više agenata (i alata) sastavlja se u graf s eksplicitnim tijekom upravljanja — uzastopnim koracima, grananjem, čvorovima za ljudsko odobrenje i trajnim kontrolnim točkama koje mogu pauzirati i nastaviti izvođenje. To je mogućnost Microsoft Agent Frameworka pod nazivom **Workflows** primijenjena na implementaciju u velikom opsegu.

- **Koristite ga kada** se jedan zadatak proteže kroz nekoliko specijaliziranih agenata ili zahtijeva korak odobrenja usred postupka.
- **Nedostatak**: više komponenti; potrebna je uočljivost na razini orkestracije.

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

## Životni ciklus agenta u okruženju Microsoft Foundry

Implementacija agenta nije jednokratan `push`. To je ciklus koji nalikuje ciklusu izdanja softvera jer upravo to i jest.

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

Ključna ideja, preuzeta iz [10. lekcije](../10-ai-agents-production/README.md): **izvanmrežna evaluacija služi kao uvjet za prolaz, a ne kao naknadna misao.** Nova verzija agenta ne objavljuje se dok ne zadovolji vaše evaluacijske pragove. Uočljivost na mreži zatim vraća stvarne pogreške iz uporabe u vaš skup izvanmrežnih testova. To je cijeli ciklus.

## Strategije skaliranja

Skaliranje agenta razlikuje se od skaliranja bezstanjskog web API-ja jer svaki zahtjev može pokrenuti više skupih poziva modela i alata. Većinu opterećenja mogu podnijeti četiri tehnike.

**Obrada zahtjeva bez stanja.** U memoriji procesa ne pohranjujte stanje pojedinačnog korisnika. Pohranite dretve razgovora u pohranu dretvi u Foundryju ili uslugu memorije kako bi svaki primjerak mogao obraditi bilo koji zahtjev. Tako omogućujete horizontalno skaliranje — dodajte primjerke bez vezanih sesija.

**Usmjeravanje modela.** Nije svakom zahtjevu potreban vaš najsposobniji (i najskuplji) model. Jednostavne zahtjeve — klasifikaciju namjere, kratke činjenične odgovore — usmjerite na mali, brzi model, a veliki model sačuvajte za zahtjeve koji doista traže zaključivanje. Foundryjev **Model Router** može obaviti taj posao umjesto vas, a možete i sami implementirati jednostavan klasifikator. U laboratorijskoj vježbi izradit ćete vlastitu verziju.

**Predmemoriranje odgovora.** Mnogi upiti korisničke podrške gotovo su jednaki („kako mogu ponovno postaviti lozinku?”). Predmemorirajte odgovore na česta pitanja i poslužite ih bez ikakvog pozivanja modela. Čak i umjerena stopa pogodaka u predmemoriji znatno smanjuje trošak i latenciju.

**Konkurentnost i upravljanje povratnim pritiskom.** Pružatelji modela nameću ograničenja broja zahtjeva. Ograničite konkurentnost, koristite ponovne pokušaje s eksponencijalnim odmakom i pristojno obradite neuspjehe (odgovor „radimo na tome” u redu čekanja bolji je od pogreške 500).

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

## Uočljivost u produkciji

Ne možete upravljati onime što ne možete vidjeti. Kao što je obrađeno u 10. lekciji, Microsoft Agent Framework izvorno emitira **OpenTelemetry** tragove — svaki poziv modela, pozivanje alata i korak orkestracije postaje raspon. U produkciji te raspone izvozite u Microsoft Foundry (ili bilo koju pozadinsku uslugu kompatibilnu s OTelom) kako biste mogli:

- Pratiti pojedinačnu pritužbu korisnika od početka do kraja, kroz svaki poziv modela i alata.
- Pratiti latenciju p50/latenciju p95 i trošak po zahtjevu tijekom vremena.
- Upozoriti na nagli porast stope pogrešaka i neuobičajene troškove prije nego što to primijete (vaši korisnici) ili vaš financijski tim.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributi kao što su `customer.tier` i `routed.model` pretvaraju zid tragova u pitanja na koja se može odgovoriti („usmjeravaju li se poslovni korisnici prečesto na mali model?”).

## Optimizacija troškova

Troškovima produkcijskih agenata uglavnom upravljaju tokeni. Tri poluge, redom prema učinku:

1. **Odaberite model odgovarajuće veličine.** Mali model koji prolazi vaš evaluacijski prag gotovo je uvijek jeftiniji od velikog koji također prolazi. Evaluacijom *dokažite* da je mali model dovoljno dobar umjesto da iz opreza uvijek odabirete najveći model.
2. **Usmjeravajte prema složenosti.** Kao što je prethodno navedeno — cijenu velikog modela plaćajte samo za zahtjeve kojima je potrebno zaključivanje velikog modela.
3. **Intenzivno predmemorirajte.** Najjeftiniji je poziv modela onaj koji uopće ne uputite.

Evaluacijski pragovi i kontrola troškova ista su disciplina promatrana iz dva kuta: evaluacija vam govori koji je *minimalni prag kvalitete*, a usmjeravanje i predmemoriranje pomažu da se što više približite tom pragu uz što niži *trošak* .

## Razmatranja za implementaciju u poduzećima

**Upravljanje.** Hostani agenti nasljeđuju Foundryjev RBAC, sigurnost sadržaja i zapisivanje revizijskih tragova. Svakom agentu dodijelite upravljani identitet s najmanjim potrebnim ovlastima — pristup bazi znanja samo za čitanje, ograničen pristup API-ju za upravljanje zahtjevima i ništa više.

**Ljudska provjera.** Neke su radnje previše važne da bi se u potpunosti automatizirale — izdavanje povrata novca, brisanje računa, prosljeđivanje pravnom timu. Microsoft Agent Framework podržava alate koji **zahtijevaju odobrenje** : agent predlaže radnju, izvršavanje se zaustavlja, čovjek je odobrava ili odbija, a tijek rada se nastavlja. Osnovni ste mehanizam vidjeli u [6. lekciji](../06-building-trustworthy-agents/README.md); ovdje ga implementirate.

**MCP u produkciji.** [MCP](../11-agentic-protocols/README.md) omogućuje agentu da koristi vanjske alate putem standardnog sučelja. U produkciji svaki MCP poslužitelj smatrajte nepouzdanom granicom: fiksirajte verziju poslužitelja, pokrećite ga s ograničenim identitetom, provjeravajte njegove izlaze i nikad mu ne izlažite tajne. MCP poslužitelj je ovisnost, a ovisnosti se ažuriraju zakrpama, revidiraju i ograničavaju im se zahtjevi.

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

Ta tri dijagrama — razvoj, implementacija i izvođenje — prikazuju istog agenta u trima životnim fazama. Laboratorijska vježba koja slijedi vodi vas kroz njegovu izradu.

## Praktična vježba: agent za korisničku podršku spreman za produkciju

Otvorite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i prođite kroz sve korake. Sastavit ćete **agenta Contoso za korisničku podršku** s uključenim rješenjima za sve produkcijske aspekte:

1. **Pozivanje alata** — dohvat statusa narudžbe i otvaranje zahtjeva za podršku.
2. **RAG** — odgovaranje na pitanja o pravilnicima iz baze znanja (Azure AI Search, uz zamjensko rješenje u memoriji kako bi se bilježnica mogla pokrenuti bez resursa Search).
3. **Memorija** — pamćenje korisnika tijekom više poruka u razgovoru.
4. **Usmjeravanje modela** — klasifikator složenosti usmjerava svaki zahtjev na mali ili veliki model.
5. **Predmemoriranje odgovora** — ponovljeni upiti poslužuju se iz predmemorije.
6. **Ljudsko odobrenje** — povrati novca iznad određenog praga pauziraju se do ljudskog odobrenja.
7. **Evaluacijski cjevovod** — mali skup izvanmrežnih testova ocjenjuje agenta i služi kao uvjet za izdanje.
8. **Uočljivost** — praćenje OpenTelemetryjem oko svakog zahtjeva.

### Vodič kroz postupak

Bilježnica je organizirana tako da je svako produkcijsko pitanje obuhvaćeno zasebnim, samostalnim odjeljkom koji se može pokrenuti. Srž čini rukovatelj zahtjevima s usmjeravanjem i predmemoriranjem:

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

Evaluacijski prag koji štiti izdanje izgleda ovako:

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

Pročitajte svaki redak — u bilježnici su osnovni mehanizmi namjerno jednostavni kako se ništa ne bi skrivalo iza poziva okvira.

## Provjera implementiranog agenta testovima ispravnosti

Gornji evaluacijski prag provodi se *izvanmrežno* nad objektom agenta. Nakon što agenta implementirate kao hostanog agenta, potreban vam je još jedan, još jeftiniji test: **odgovara li implementirana krajnja točka doista??**

Uspješno postavljanje samo dokazuje da je upravljačka ravnina prihvatila definiciju — ne dokazuje da agent odgovara. Nedostajuća ovisnost, pogrešno usmjeravanje modela ili istekla veza mogu ostaviti zeleno postavljanje koje ne vraća ništa. **brzi test** to otkriva u nekoliko sekundi, pri svakom postavljanju, bez troška cjelovite evaluacije.

Ovo spremište sadrži spreman cjevovod za brze testove izgrađen na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actionu:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sadrži upite i tvrdnje za agenta za podršku Contoso (utemeljene odgovore o pravilima, dohvat narudžbe, zadržavanje teme i kontinuitet razgovora u više poruka). Katalozi za agente iz drugih lekcija nalaze se uz njega — pogledajte [`tests/README.md`](../tests/README.md).
- **Tijek rada** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prijavljuje se pomoću Azure OIDC-a i šalje POST zahtjev za svaki upit na krajnju točku Responses agenta, pri čemu neuspjeh bilo koje tvrdnje uzrokuje neuspjeh zadatka.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Pokrenite ga na kartici **Akcije** nakon što implementirate agenta, uz navođenje krajnje točke projekta Foundry i naziva agenta. Udruženi identitet poziva krajnju točku bez izmjene agenta: dodijelite mu ulogu **Foundry Agent Consumer** za agenta ili za projekt ako želite testirati više agenata. Zamislite slojeve kao piramidu: brzi testovi provjeravaju (je li agent dostupan i odgovara li?) izvode se pri svakom postavljanju, izvanmrežna evaluacija provjerava (je li dovoljno dobar za isporuku?) izvodi se prije promaknuća, a mrežna evaluacija prati (kako se ponaša u stvarnim uvjetima?) izvodi se neprekidno.

## Provjera znanja

Provjerite svoje razumijevanje prije prelaska na zadatak.

**1. Otprilike koliki dio produkcijskog agenta čini „model”, a što čini ostatak?**

<details>
<summary>Odgovor</summary>

Model je manjinski dio sustava — često se navodi da čini oko 20 %. Ostatak je operativni kostur: hosting i upravljanje verzijama, identitet i RBAC, vanjski pohranjeno stanje, obrada pogrešaka, praćenje troškova, evaluacija i kontrole s uključenim čovjekom. Prelazak u produkciju uglavnom se svodi na izgradnju svega što okružuje *petlju* zaključivanja.
</details>

**2. Kada biste odabrali Hosted Agent umjesto agenta koji hostira klijent?**

<details>
<summary>Odgovor</summary>

Odaberite Hosted Agent kada želite zadržati vlastiti okvir i petlju zaključivanja, a prepustiti Foundryju upravljanje hostingom spremnika, krajnjom točkom, skaliranjem, identitetom i observabilnošću. I dalje održavate vlastiti kod i ovisnosti. Odaberite hosting na strani klijenta kada taj kod treba ostati u procesu vaše aplikacije; odaberite agenta s upitima kada želite da Foundry upravlja i orkestracijom.
</details>

**3. Zašto agent koji se može skalirati mora biti bez stanja u vlastitoj memoriji procesa?**

<details>
<summary>Odgovor</summary>

Kako bi svaka instanca mogla obraditi bilo koji zahtjev, što omogućuje horizontalno skaliranje bez ljepljivih sesija. Stanje razgovora po korisniku pohranjuje se izvan procesa, u spremištu niti razgovora ili usluzi memorije. Kada bi stanje bilo u memoriji procesa, izgubili biste ga pri ponovnom pokretanju i ne biste mogli slobodno raspodjeljivati opterećenje.
</details>

**4. Koji problem rješava usmjeravanje modela i kako je povezano s evaluacijom?**

<details>
<summary>Odgovor</summary>

Usmjeravanje šalje jednostavne zahtjeve malom, jeftinom i brzom modelu, a veliki model čuva za zahtjeve koji doista zahtijevaju zaključivanje, čime se kontroliraju i latencija i troškovi. Povezano je s evaluacijom zato što evaluacija *dokazuje* da je mali model dovoljno dobar za određenu skupinu zahtjeva — usmjeravanje bez evaluacije svodi se na nagađanje.
</details>

**5. Što je „evaluacijski prag” i gdje se nalazi u životnom ciklusu?**

<details>
<summary>Odgovor</summary>

Evaluacijski prag pokreće izvanmrežni skup testova na novoj verziji agenta i blokira implementaciju ako stopa prolaznosti ne prijeđe zadani prag. Nalazi se između „verzije” i „implementacije” u životnom ciklusu, pa kvaliteta postaje preduvjet za izdanje, umjesto nečega što provjeravate nakon isporuke.
</details>

**6. Zašto MCP poslužitelj u produkciji treba tretirati kao nepouzdanu granicu?**

<details>
<summary>Odgovor</summary>

Zato što je riječ o vanjskoj ovisnosti koju vaš agent poziva. Trebali biste fiksirati njezinu verziju, pokretati je s ograničenim identitetom, provjeravati njezine izlaze, ograničiti broj zahtjeva i nikad joj ne izlagati tajne — primjenjujući istu disciplinu kao i na svaku ovisnost treće strane. Njezini izlazi ulaze u zaključivanje vašeg agenta, pa je povjerenje bez provjere sigurnosni rizik.
</details>

**7. Koja pojedinačna promjena obično najviše utječe na troškove agenta u produkciji i zašto?**

<details>
<summary>Odgovor</summary>

Odabir modela odgovarajuće veličine — upotreba najmanjeg modela koji i dalje prolazi vaš evaluacijski prag. Troškovima uglavnom upravlja broj tokena, a manji model koji zadovoljava kriterij kvalitete gotovo je uvijek jeftiniji od većeg. Predmemoriranje i usmjeravanje dodatno smanjuju troškove, ali odabir odgovarajućeg osnovnog modela ima najveći neposredni učinak.
</details>

**8. Kakvu ulogu imaju atributi raspona, kao što su `customer.tier` i `routed.model` u observabilnosti?**

<details>
<summary>Odgovor</summary>

Oni pretvaraju sirove tragove u pitanja o poslovanju na koja je moguće odgovoriti. Bez atributa imate zid raspona; uz njih možete pitati „usmjeravaju li se poslovni korisnici prečesto na mali model?” ili „koji model obrađuje naše najsporije zahtjeve?” Atributi omogućuju razvrstavanje telemetrije prema dimenzijama važnima za vaš rad.
</details>

## Zadatak

Prilagodite agenta za korisničku podršku iz praktične vježbe određenom scenariju: **agent za podršku pri naplati pretplate za SaaS tvrtku.**

Vaš rad treba obuhvaćati:

1. **Zamijenite alate** alatima relevantnima za naplatu: `get_subscription_status`, `get_invoice`, i `issue_credit` (krediti iznad $50 zahtijevaju ljudsko odobrenje).
2. **Dodajte tri RAG dokumenta** koji obuhvaćaju pravila tvrtke o povratu novca, ciklus naplate i pravila otkazivanja.
3. **Proširite skup evaluacije** na najmanje osam slučajeva, uključujući najmanje dva koja *trebaju* pokrenuti postupak ljudskog odobrenja, pa potvrdite da vaš evaluacijski prag ispravno prolazi ili pada.
4. **Dodajte jedno izvješće o troškovima**: nakon što kroz agenta pokrenete deset raznolikih upita; ispišite koliko ih je poslano malom modelu, koliko velikom, a koliko ih je posluženo iz predmemorije.

Napišite kratak odlomak (u ćeliji Markdowna) u kojem objašnjavate koje ste pravilo usmjeravanja modela odabrali i kako biste ga provjerili na stvarnom prometu. Ne postoji samo jedan točan odgovor — procjenjuje se jeste li na smislen način povezali produkcijske aspekte.

## Sažetak

U ovoj ste lekciji uz Microsoft Foundry prešli od prototipa do produkcijskog agenta:

- Prijelaz u produkciju uglavnom se svodi na izgradnju **operativnog kostura** oko modela — hostinga, identiteta, stanja, obrade pogrešaka, troškova, kvalitete i povjerenja.
- Naučili ste tri **obrasca implementacije** — hosting na strani klijenta, Hosted Agents i Agent Workflows — te kada je koji prikladan.
- Prošli ste **životni ciklus agenta**, u kojem izvanmrežna **evaluacija služi kao prag za izdanje** a mrežna observabilnost vraća podatke o pogreškama u skup testova.
- Primijenili ste **strategije skaliranja** — dizajn bez stanja, usmjeravanje modela, predmemoriranje i ograničeni paralelizam — te ih povezali s **optimizacijom troškova**.
- Uveli ste **kontrole za poduzeća**: RBAC, odobrenje s uključenim čovjekom i integraciju MCP-a sigurnu za produkciju.
- Izradili ste **agenta za korisničku podršku spremnog za produkciju** koji povezuje sve te aspekte u kodu koji se može pokrenuti.

Sljedeća lekcija vodi vas u suprotnom smjeru: umjesto skaliranja agenata u oblaku, vratit ćete ih *natrag* na jedno razvojno računalo i pokretati ih u potpunosti lokalno.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pregled usluge Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router u Microsoft Foundryju</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Spremni za isporuku?

Upoznali ste operativni kostur produkcijskog agenta: obrasce implementacije, evaluacijske pragove, observabilnost, kontrole troškova i zaštitne mjere za poduzeća. Lekcije 17 i 18 nastavljaju tečaj lokalnim agentima i sigurnošću agenata. Ako želite zaseban, cjelovit put do produkcije koji objedinjuje ove prakse na jednom agentu, pogledajte:

**[Izrada agenata umjetne inteligencije: od nule do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** osmišljen je tako da ga prolazite redom, uz jedan primjer: agenta za **uvođenje razvojnih inženjera**. Taj agent prolazi kroz cijeli životni ciklus:

- **Dizajnirajte**, pa zatim **izradite** ga uz Microsoft Agent Framework.
- **Evaluirajte ga** u Microsoft Foundryju primjenjujući istu zamisao evaluacije kao praga za izdanje koju ste koristili u ovoj lekciji.
- **Implementirajte ga** kao hostani agent i pripremite za produkciju: upravljanje, memoriju, skup alata putem MCP-a i A2A.

Tečaj povezuje produkcijske aspekte obrađene ovdje kroz cijeli životni ciklus jednog agenta.

## Prethodna lekcija

[Izrada agenata za upravljanje računalom (CUA)](../15-browser-use/README.md)

## Sljedeća lekcija

[Izrada lokalnih agenata umjetne inteligencije](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->