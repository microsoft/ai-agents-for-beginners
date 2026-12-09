# Implementacija skalabilnih agenata uz Microsoft Foundry

![Implementacija skalabilnih agenata](../../../translated_images/hr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do ove točke u tečaju izradili ste agente koji se pokreću na vašem prijenosnom računalu, unutar bilježnice, kojima upravlja `az login` i nekoliko varijabli okruženja. Upravo je to pravi način za učenje. No nije pravi način za pokretanje agenta o kojem tisuće korisnika ovise u 3 sata ujutro.

Ova lekcija govori o razlici između „radi na mom računalu” i „radi pouzdano i uz prihvatljive troškove u produkciji”. Tu razliku premošćujemo pomoću **Microsoft Foundry** i **Microsoft Foundry Agent Service**, gradeći pravog agenta za korisničku podršku koji ima alate, dohvaćanje, memoriju, evaluaciju i nadzor.

## Uvod

U ovoj ćemo lekciji obraditi:

- Razliku između **agenta prototipa** i **implementiranog agenta** te zašto se prijelaz uglavnom odnosi na sve ono *oko* modela.
- **Obrasce implementacije** agenata: one koje hostira klijent, one koje hostira usluga (Hosted Agents) i one kojima se upravlja tijekovima rada.
- **Životni ciklus agenta** u okruženju Microsoft Foundry — stvaranje, upravljanje verzijama, implementacija, evaluacija, praćenje i povlačenje.
- **Strategije skaliranja**: usmjeravanje modela, predmemoriranje, istodobnost i dizajn bez stanja.
- **Uočljivost** pomoću OpenTelemetryja i praćenja u Foundryju.
- **Optimizaciju troškova** odabirom i usmjeravanjem modela te evaluacijskim pragovima.
- **Razmatranja za poduzeća**: upravljanje, ljudsko odobrenje i sigurno pokretanje MCP poslužitelja u produkciji.

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Odabrati odgovarajući obrazac implementacije za određeno radno opterećenje agenta.
- Implementirati agenta u Microsoft Foundry Agent Service kako bi se njime upravljalo verzijama, upravljalo i kako bi se mogao nadzirati.
- Instrumentirati agenta za praćenje i povezati evaluacijski cjevovod koji se pokreće prije svakog izdanja.
- Primijeniti usmjeravanje modela i predmemoriranje kako bi se latencija i troškovi držali pod kontrolom pri velikom opsegu.
- Dodati ljudski korak odobrenja za radnje visokog rizika i integrirati MCP poslužitelj na siguran način za produkciju.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili prethodne lekcije i da se dobro snalazite u sljedećem:

- Izrada agenata pomoću [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. lekcija).
- [Korištenje alata](../04-tool-use/README.md) (4. lekcija) i [agentni RAG](../05-agentic-rag/README.md) (5. lekcija).
- [Memorija agenta](../13-agent-memory/README.md) (13. lekcija) i [agentni protokoli / MCP](../11-agentic-protocols/README.md) (11. lekcija).
- [Uočljivost i evaluacija](../10-ai-agents-production/README.md) (10. lekcija) — ova se lekcija izravno nadovezuje na nju.

Trebat će vam i:

- **Pretplata na Azure** i **projekt u Microsoft Foundryju** s najmanje jednim implementiranim modelom za razgovor.
- **Azure CLI** prijavljen u direktorij projekta, s dodijeljenom ulogom **Foundry User** u projektu. Slijedite [upute za postavljanje tečaja i provjere prijave](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ i paketi navedeni u repozitoriju [`requirements.txt`](../../../requirements.txt).

Za cijelu bilježnicu dovoljni su jedna implementacija i podaci pravila pohranjeni u memoriji. Da biste isprobali dvije razine usmjeravanja, postavite `AZURE_AI_SMALL_MODEL` i `AZURE_AI_LARGE_MODEL` na stvarne nazive implementacija u istom projektu. Za neobavezni Azure AI Search navedite i `AZURE_SEARCH_SERVICE_ENDPOINT` i ključ upita samo za čitanje u `AZURE_SEARCH_API_KEY`. Postojeći indeks (`contoso-policies` ili `AZURE_SEARCH_INDEX_NAME`) mora sadržavati tekst pravila koji je moguće pretraživati i vraćati ga u polju `content` koje je moguće dohvatiti. Bilježnica šalje upite indeksu; ne stvara ga niti popunjava.

## Od prototipa do produkcije: što se zapravo mijenja

Prototip agenta i agent za produkciju imaju istu osnovnu petlju — zaključivanje, pozivanje alata, odgovaranje. Mijenja se sve što tu petlju okružuje. Model čini možda 20 % agenta za produkciju; preostalih 80 % čini operativni kostur.

| Značajka | Prototip | Produkcija |
| --- | --- | --- |
| **Hosting** | Pokreće se u vašoj bilježnici | Pokreće se kao hostirana usluga, s upravljanjem verzijama i postupnim puštanjem |
| **Identitet** | Vaš token `az login` | Upravljani identitet s ograničenim RBAC ovlastima |
| **Stanje** | U memoriji, gubi se pri ponovnom pokretanju | Pohranjuje se izvan procesa (pohrana niti, usluga memorije) |
| **Pogreška** | Vidite ispis stoga | Ponovni pokušaji, rezervne mogućnosti, red za neisporučene poruke, upozorenja |
| **Trošak** | „Košta nekoliko centi” | Prati se po zahtjevu, usmjerava, predmemorira i ograničava proračunom |
| **Kvaliteta** | Sami pregledavate izlaz | Automatski se evaluira prije svakog izdanja |
| **Povjerenje** | Odobravate svaku radnju | Pravila + uključenost čovjeka za rizične radnje |

Imajte ovu tablicu na umu. Svaki odjeljak u nastavku odnosi se na jedan od ovih redaka.

## Obrasci implementacije agenata

Koristit ćete tri obrasca, često i u kombinaciji.

Prije odabira produkcijskog okruženja za izvođenje usporedite [vrste agenata u Microsoftu ukratko u 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Odaberite Foundry prompt agenta kada su dovoljni model, upute i alati, a hostiranog agenta kada su vam potrebni vlastiti okvir, stanje, međuoprema ili orkestracija više agenata. Prompt agent s Microsoft Copilot harnessom (pretpregled) dodaje upravljani rad s datotekama, alatima i vještinama u više koraka, ali Microsoft ne preporučuje ovaj pretpregled za produkcijska radna opterećenja. Harness je odabir okruženja za izvođenje prompt agenta, a ne zasebna vrsta agenta.

### 1. Agenti koje hostira klijent

Objekt agenta nalazi se unutar procesa *vaše* aplikacije. Vaš kod izravno poziva pružatelja modela; petlja zaključivanja pokreće se u vašoj usluzi. Tako su funkcionirale sve prethodne lekcije.

- **Koristite ga kada** vam je potrebna potpuna kontrola nad petljom, prilagođena međuoprema ili kada agenta ugrađujete u postojeću pozadinsku uslugu.
- **Kompromis**: sami ste odgovorni za skaliranje, stanje i otpornost.

### 2. Hostirani agenti (Foundry Agent Service)

Zapakirajte vlastiti kod agenta i okvir u spremnik. Vaš kod upravlja petljom zaključivanja i orkestracijom; Foundry pokreće spremnik i pruža krajnju točku, identitet, skaliranje i uočljivost. To se razlikuje od prompt agenta, čijom orkestracijom upravlja i Foundry.

- **Koristite ga kada** vam trebaju vlastiti okvir, stanje, međuoprema ili orkestracija više agenata uz hosting kojim upravlja Foundry.
- **Kompromis**: i dalje održavate logiku agenta i njegove ovisnosti, premda Foundry upravlja hostingom.

### 3. Tijekovi rada agenata

Više agenata (i alata) povezuje se u graf s izričitim tijekom upravljanja — uzastopnim koracima, grananjem, čvorovima za ljudsko odobrenje i trajnim kontrolnim točkama na kojima se izvođenje može zaustaviti i nastaviti. Riječ je o mogućnosti **Workflows** u Microsoft Agent Frameworku, primijenjenoj na opseg implementacije.

- **Koristite ga kada** jedan zadatak obuhvaća nekoliko specijaliziranih agenata ili zahtijeva korak odobrenja usred postupka.
- **Kompromis**: više pokretnih dijelova; potrebna je uočljivost na razini orkestracije.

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

Implementacija agenta nije jednokratni `push`. To je ciklus koji nalikuje ciklusu izdanja softvera jer je upravo to.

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

Ključna je ideja, preuzeta iz [10. lekcije](../10-ai-agents-production/README.md): **izvanmrežna evaluacija kontrolna je točka, a ne naknadna misao.** Nova se verzija agenta ne objavljuje ako ne zadovolji vaše evaluacijske pragove. Mrežna uočljivost zatim vraća pogreške iz stvarnog svijeta u vaš skup izvanmrežnih testova. To je cijeli ciklus.

## Strategije skaliranja

Skaliranje agenta razlikuje se od skaliranja API-ja bez stanja za web jer svaki zahtjev može pokrenuti više skupih poziva modela i alata. Četiri tehnike pokrivaju većinu potreba.

**Obrada zahtjeva bez stanja.** Ne pohranjujte stanje po korisniku u memoriju procesa. Pohranjujte niti razgovora u pohranu niti u Foundryju ili u uslugu memorije kako bi bilo koja instanca mogla obraditi bilo koji zahtjev. To omogućuje horizontalno skaliranje — dodavanje instanci bez vezanih sesija.

**Usmjeravanje modela.** Nije za svaki zahtjev potreban vaš najsposobniji (i najskuplji) model. Jednostavne zahtjeve — klasifikaciju namjere, kratke činjenične odgovore — usmjerite malom, brzom modelu, a veliki model rezervirajte za zahtjeve koji uistinu zahtijevaju zaključivanje. Foundryjev **Model Router** to može učiniti umjesto vas, a možete i sami implementirati jednostavan klasifikator. DIY verziju izradit ćete u praktičnom dijelu.

**Predmemoriranje odgovora.** Mnogi upiti podršci gotovo su jednaki („kako mogu ponovno postaviti lozinku?”). Predmemorirajte odgovore na česta pitanja i poslužite ih bez pozivanja modela. Čak i umjerena stopa pogodaka predmemorije znatno smanjuje troškove i latenciju.

**Istodobnost i povratni pritisak.** Pružatelji modela imaju ograničenja brzine zahtjeva. Ograničite istodobnost, upotrijebite ponovne pokušaje s eksponencijalnom odgodom i graciozno obradite neuspjeh (odgovor na čekanju „radimo na tome” bolji je od pogreške 500).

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

Ne možete upravljati onim što ne možete vidjeti. Kao što je opisano u 10. lekciji, Microsoft Agent Framework izvorno generira tragove **OpenTelemetryja** — svaki poziv modela, pozivanje alata i korak orkestracije postaje raspon. U produkciji te raspone izvozite u Microsoft Foundry (ili bilo koju pozadinsku uslugu kompatibilnu s OTelom) kako biste mogli:

- Pratiti pojedinačnu pritužbu korisnika od početka do kraja kroz svaki poziv modela i alata.
- Pratiti latenciju p50/p95 i trošak po zahtjevu tijekom vremena.
- Upozoriti na nagle poraste stope pogrešaka i anomalije troškova prije nego što ih primijete vaši korisnici (ili financijski tim).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributi kao što su `customer.tier` i `routed.model` pretvaraju mnoštvo tragova u pitanja na koja možete dobiti odgovor („usmjeravaju li se poslovni korisnici prečesto na mali model?”).

## Optimizacija troškova

Troškove agenata u produkciji ponajviše određuju tokeni. Tri načina uštede, prema utjecaju:

1. **Odaberite model odgovarajuće veličine.** Mali model koji zadovolji vaš evaluacijski prag gotovo je uvijek jeftiniji od velikog modela koji ga također zadovolji. Evaluacijom *dokažite* da je mali model dovoljno dobar umjesto da iz opreza uvijek odabirete najveći model.
2. **Usmjeravajte prema složenosti.** Kao što je već navedeno — cijenu velikog modela plaćajte samo za zahtjeve koji zahtijevaju zaključivanje velikog modela.
3. **Intenzivno koristite predmemoriranje.** Najjeftiniji je poziv modela onaj koji nikada ne uputite.

Evaluacijski pragovi i kontrola troškova ista su disciplina promatrana iz dva kuta: evaluacija vam daje *minimalnu razinu kvalitete*, a usmjeravanje i predmemoriranje održavaju troškove što bliže *trošku* te minimalne razine.

## Razmatranja za implementaciju u poduzeću

**Upravljanje.** Hostirani agenti nasljeđuju Foundryjev RBAC, sigurnost sadržaja i zapisivanje revizijskih događaja. Svakom agentu dodijelite upravljani identitet s najmanjim potrebnim ovlastima — pristup bazi znanja samo za čitanje, ograničen pristup API-ju za zahtjeve podršci i ništa više.

**Uključenost čovjeka.** Neke su radnje previše važne da bi se u potpunosti automatizirale — izdavanje povrata novca, brisanje računa, upućivanje pravnom timu. Microsoft Agent Framework podržava alate za koje je **potrebno odobrenje**: agent predlaže radnju, njezino se izvršavanje zaustavlja, čovjek je odobrava ili odbija, a tijek rada nastavlja se. Primitiv ste vidjeli u [6. lekciji](../06-building-trustworthy-agents/README.md); ovdje ćete ga implementirati.

**MCP u produkciji.** [MCP](../11-agentic-protocols/README.md) omogućuje agentu korištenje vanjskih alata putem standardnog sučelja. U produkciji svaki MCP poslužitelj tretirajte kao nepouzdanu granicu: fiksirajte verziju poslužitelja, pokrenite ga s ograničenim identitetom, provjerite njegove izlaze i nikada mu ne izlažite tajne. MCP poslužitelj ovisnost je, a ovisnosti se ažuriraju zakrpama, revidiraju i ograničavaju im se stope zahtjeva.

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

Ta tri dijagrama — razvoj, implementacija i izvođenje — prikazuju istog agenta u trima fazama njegova životnog ciklusa. U praktičnom dijelu koji slijedi vodit ćemo vas kroz njegovu izradu.

## Praktični dio: agent za korisničku podršku spreman za produkciju

Otvorite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i prođite kroz njega od početka do kraja. Sastavit ćete **agenta za korisničku podršku tvrtke Contoso** u koji su ugrađena sva produkcijska razmatranja:

1. **Pozivanje alata** — dohvat statusa narudžbe i otvaranje zahtjeva za podršku.
2. **RAG** — odgovaranje na pitanja o pravilima iz baze znanja (Azure AI Search, uz rezervnu mogućnost pohrane u memoriji kako bi se bilježnica mogla pokrenuti bez resursa Search).
3. **Memorija** — pamćenje korisnika tijekom više poruka u razgovoru.
4. **Usmjeravanje modela** — klasifikator složenosti usmjerava svaki zahtjev malom ili velikom modelu.
5. **Predmemoriranje odgovora** — ponovljeni odgovori poslužuju se iz predmemorije.
6. **Ljudsko odobrenje** — povrati novca iznad određenog praga čekaju ljudsko odobrenje.
7. **Evaluacijski cjevovod** — mali skup izvanmrežnih testova ocjenjuje agenta i služi kao uvjet za izdanje.
8. **Uočljivost** — praćenje putem OpenTelemetryja oko svakog zahtjeva.

### Vodič

Bilježnica je organizirana tako da je svako produkcijsko razmatranje obrađeno u zasebnom odjeljku koji se može pokrenuti. Njezina je srž rukovatelj zahtjevima koji kombinira usmjeravanje i predmemoriranje:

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

Pročitajte svaki redak — primitivni elementi u bilježnici namjerno su jednostavni kako se ništa ne bi skrivalo iza poziva okvira.

## Provjera implementiranog agenta testovima ispravnosti

Gornji evaluacijski prag provjerava vaš objekt agenta *izvanmrežno*. Nakon što se agent implementira kao hostirani agent, potrebna vam je još jedna, još jeftinija provjera: **odgovara li implementirana krajnja točka doista?**

Samo to što se implementacija izvrši „uspješno” dokazuje da je kontrolna ravnina prihvatila definiciju — ne i da agent odgovara. Nedostajuća ovisnost, pogrešno usmjeravanje modela ili istekla veza mogu ostaviti zelenu implementaciju koja ne vraća ništa. Brzi **test** to otkriva u nekoliko sekundi pri svakoj implementaciji, bez troška potpune evaluacije.

Ovo spremište sadrži gotov cjevovod za testiranje odziva, izgrađen na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actionu:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sadrži upite i provjere za Contoso agenta za podršku (utemeljene odgovore o pravilima, dohvaćanje narudžbe, zadržavanje teme i kontinuitet višestrukih poruka u razgovoru). Katalozi za agente iz drugih lekcija nalaze se uz njega — pogledajte [`tests/README.md`](../tests/README.md).
- **tijek rada** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prijavljuje se putem Azure OIDC-a i šalje POST zahtjev za svaki upit agentovoj krajnjoj točki Responses, pri čemu pada ako bilo koja provjera ne prođe.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Pokrenite ga na kartici **Actions** nakon što implementirate agenta, uz krajnju točku projekta Foundry i naziv agenta. Federirani identitet poziva krajnju točku bez izmjene agenta: dodijelite mu ulogu **Foundry Agent Consumer** na agentu ili na projektu ako želite testirati više agenata. Zamislite slojeve kao piramidu: testovi odziva provjeravaju (je li agent dostupan i odgovara li?) pokreću se pri svakoj implementaciji, izvanmrežna evaluacija provjerava (je li dovoljno dobar za isporuku?) pokreće se prije promocije, a mrežna evaluacija prati (kako se ponaša u stvarnim uvjetima?) pokreće se neprekidno.

## Provjera znanja

Provjerite svoje razumijevanje prije nego što prijeđete na zadatak.

**1. Koliki je otprilike udio modela u produkcijskom agentu, a što čini ostatak sustava?**

<details>
<summary>Odgovor</summary>

Model je manjinski dio sustava — često se navodi da čini oko 20 %. Ostatak čini operativni kostur: hosting i verzioniranje, identitet i RBAC, vanjsko pohranjivanje stanja, obrada pogrešaka, praćenje troškova, evaluacija i kontrole s uključenim čovjekom. Prelazak u produkciju uglavnom podrazumijeva izgradnju svega što se nalazi *oko* petlje zaključivanja.
</details>

**2. Kada biste odabrali hostiranog agenta umjesto agenta koji se hostira na klijentu?**

<details>
<summary>Odgovor</summary>

Hostiranog agenta odaberite kada želite zadržati vlastiti okvir i petlju zaključivanja, dok Foundry upravlja hostingom spremnika, krajnjom točkom, skaliranjem, identitetom i mogućnošću praćenja. I dalje održavate vlastiti kod i ovisnosti. Agenta koji se hostira na klijentu odaberite kada taj kod mora ostati u procesu vaše aplikacije, a agenta temeljenog na upitu odaberite kada želite da Foundry upravlja i orkestracijom.
</details>

**3. Zašto agent koji se može skalirati mora biti bez stanja u memoriji vlastitog procesa?**

<details>
<summary>Odgovor</summary>

Tako bilo koja instanca može obraditi bilo koji zahtjev, što omogućuje horizontalno skaliranje bez ljepljivih sesija. Stanje razgovora po korisniku pohranjuje se izvan procesa, u spremištu niti razgovora ili servisu za memoriju. Kad bi se stanje nalazilo u memoriji procesa, izgubili biste ga pri ponovnom pokretanju i ne biste mogli slobodno raspoređivati opterećenje.
</details>

**4. Koji problem rješava usmjeravanje modela i kakva je njegova veza s evaluacijom?**

<details>
<summary>Odgovor</summary>

Usmjeravanje šalje jednostavne zahtjeve malom, jeftinom i brzom modelu, a veliki model čuva za zahtjeve koji doista zahtijevaju zaključivanje, čime se upravlja i latencijom i troškovima. Povezano je s evaluacijom zato što evaluacija *dokazuje* da je mali model dovoljno dobar za određenu vrstu zahtjeva — usmjeravanje bez evaluacije samo je nagađanje.
</details>

**5. Što je „evaluacijski prag” i gdje se nalazi u životnom ciklusu?**

<details>
<summary>Odgovor</summary>

Evaluacijski prag pokreće skup izvanmrežnih testova na novoj verziji agenta i blokira implementaciju ako stopa prolaznosti ne dosegne zadani prag. Nalazi se između koraka „verzioniranje” i „implementacija” u životnom ciklusu, čime se kvaliteta postavlja kao preduvjet za izdanje umjesto da je provjeravate tek nakon isporuke.
</details>

**6. Zašto MCP poslužitelj u produkciji treba smatrati nepouzdanom granicom?**

<details>
<summary>Odgovor</summary>

Zato što je riječ o vanjskoj ovisnosti koju agent poziva. Trebali biste fiksirati njezinu verziju, pokretati je s ograničenim identitetom, provjeravati njezine izlazne podatke, ograničiti joj broj zahtjeva i nikada joj ne izlagati tajne — jednako kao što postupate sa svakom ovisnošću treće strane. Njezini izlazni podaci ulaze u agentovo zaključivanje, pa je povjerenje bez provjere sigurnosni rizik.
</details>

**7. Koja pojedinačna promjena obično najviše utječe na troškove produkcijskog agenta i zašto?**

<details>
<summary>Odgovor</summary>

Odabir modela odgovarajuće veličine — upotreba najmanjeg modela koji i dalje prolazi vaš evaluacijski prag. Troškovima uglavnom upravlja broj tokena, a manji model koji zadovoljava kriterije kvalitete gotovo je uvijek jeftiniji od većeg. Predmemoriranje i usmjeravanje dodatno smanjuju troškove, no odabir odgovarajućeg osnovnog modela ima najveći izravan učinak.
</details>

**8. Kakvu ulogu imaju atributi raspona kao što su `customer.tier` i `routed.model` u mogućnosti praćenja?**

<details>
<summary>Odgovor</summary>

Oni pretvaraju sirove tragove u poslovna pitanja na koja je moguće odgovoriti. Bez atributa imate mnoštvo raspona; s njima možete pitati „Usmjeravaju li se poslovni korisnici prečesto malom modelu?” ili „Koji model obrađuje naše najsporije zahtjeve?” Atributi omogućuju raščlambu telemetrijskih podataka prema dimenzijama važnima za vaš rad.
</details>

## Zadatak

Prilagodite agenta za korisničku podršku iz laboratorijske vježbe i pripremite ga za konkretan scenarij: **agenta za podršku pri naplati pretplate za SaaS tvrtku.**

Vaša predaja treba sadržavati sljedeće:

1. **Zamijenite alate** alatima relevantnima za naplatu: `get_subscription_status`, `get_invoice`, kao i `issue_credit` (iznosi kredita veći od $50 zahtijevaju odobrenje čovjeka).
2. **Dodajte tri RAG dokumenta** koji obuhvaćaju pravila tvrtke o povratu novca, ciklus naplate i pravila otkazivanja.
3. **Proširite skup za evaluaciju** na najmanje osam slučajeva, uključujući barem dva koja *trebaju* pokrenuti put odobrenja čovjeka, a zatim provjerite prolazi li vaš evaluacijski prag ili pada na odgovarajući način.
4. **Dodajte jedno izvješće o troškovima**: Nakon što pokrenete deset različitih upita putem agenta, ispišite koliko ih je obrađeno malim modelom, koliko velikim, a koliko iz predmemorije.

Napišite kratak odlomak (u ćeliji Markdowna) u kojem ćete objasniti koje ste pravilo za usmjeravanje modela odabrali i kako biste ga provjerili na stvarnom prometu. Ne postoji samo jedan točan odgovor — ocjenjuje se koliko ste koherentno povezali produkcijske zahtjeve.

## Sažetak

U ovoj ste lekciji uz Microsoft Foundry prebacili agenta iz prototipa u produkciju:

- Prelazak u produkciju uglavnom se odnosi na **operativni kostur** oko modela — hosting, identitet, stanje, obradu pogrešaka, troškove, kvalitetu i povjerenje.
- Naučili ste tri **obrasca implementacije** — hosting na klijentu, hostirane agente i tijekove rada agenata — te kada je svaki od njih prikladan.
- Prošli ste kroz **životni ciklus agenta**, u kojem izvanmrežna **evaluacija služi kao prag za izdanje** a mrežna mogućnost praćenja vraća informacije o pogreškama u skup za testiranje.
- Primijenili ste **strategije skaliranja** — dizajn bez stanja, usmjeravanje modela, predmemoriranje i ograničenu istodobnost — i povezali ih s **optimizacijom troškova**.
- Uveli ste **kontrole za poduzeća**: RBAC, odobravanje uz uključenog čovjeka i sigurnu integraciju MCP-a za produkciju.
- Izradili ste **agenta za korisničku podršku spremnog za produkciju** koji sve navedene zahtjeve povezuje u kodu koji se može pokrenuti.

U sljedećoj ćete lekciji krenuti suprotnim putem: umjesto skaliranja agenata u oblaku, prenijet ćete ih *natrag* na računalo jednog razvojnog inženjera i pokretati ih u potpunosti lokalno.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pregled usluge Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Usmjerivač modela u Microsoft Foundryju</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHubova akcija AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Prethodna lekcija

[Izrada agenata za upravljanje računalom (CUA)](../15-browser-use/README.md)

## Sljedeća lekcija

[Izrada lokalnih agenata za umjetnu inteligenciju](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->