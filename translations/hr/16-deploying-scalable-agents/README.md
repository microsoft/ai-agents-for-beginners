# Implementacija skalabilnih agenata uz Microsoft Foundry

![Implementacija skalabilnih agenata](../../../translated_images/hr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Dosad ste u tečaju izradili agente koji se pokreću na vašem prijenosnom računalu, unutar bilježnice, a njima upravlja `az login` i nekoliko varijabli okruženja. To je upravo pravi način za učenje. No nije pravi način za pokretanje agenta o kojem tisuće korisnika ovise u 3 sata ujutro.

Ova se lekcija bavi razlikom između „radi na mom računalu” i „radi pouzdano i uz prihvatljive troškove u produkciji”. Tu razliku premošćujemo pomoću **Microsoft Foundry** i **Microsoft Foundry Agent Service**, tako što izrađujemo stvarnog agenta za korisničku podršku koji ima alate, dohvat, memoriju, evaluaciju i nadzor.

## Uvod

U ovoj ćemo lekciji obraditi:

- Razliku između **agenta prototipa** i **implementiranog agenta**, te zašto se prijelaz uglavnom odnosi na sve što je *oko* modela.
- **Obrasce implementacije** za agente: smještene na klijentu, smještene na usluzi (hostani agenti), i orkestrirane tijekove rada.
- Životni ciklus **agenta** u Microsoft Foundryju — stvaranje, verzioniranje, implementacija, evaluacija, praćenje, povlačenje.
- **Strategije skaliranja**: usmjeravanje modela, predmemoriranje, konkurentnost i dizajn bez stanja.
- **Uočljivost** uz OpenTelemetry i praćenje u Foundryju.
- **Optimizacija troškova** odabirom modela, usmjeravanjem i pragovima evaluacije.
- **Razmatranja za poduzeća**: upravljanje, ljudsko odobrenje i sigurno pokretanje MCP poslužitelja u produkciji.

## Ciljevi učenja

Nakon što završite ovu lekciju, znat ćete kako:

- Odabrati odgovarajući obrazac implementacije za određeno radno opterećenje agenta.
- Implementirati agenta u Microsoft Foundry Agent Service kako bi bio verzioniran, upravljan i podložan nadzoru.
- Instrumentirati agenta za praćenje i povezati cjevovod evaluacije koji se pokreće prije svakog izdanja.
- Primijeniti usmjeravanje modela i predmemoriranje radi kontrole latencije i troškova pri velikom opsegu.
- Dodati korak ljudskog odobrenja za visokorizične radnje i sigurno integrirati MCP poslužitelj u produkciju.

## Preduvjeti

Ova lekcija pretpostavlja da ste završili prethodne lekcije i da ste upoznati sa sljedećim:

- Izrada agenata pomoću okvira [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. lekcija).
- [Korištenje alata](../04-tool-use/README.md) (4. lekcija) i [agentski RAG](../05-agentic-rag/README.md) (5. lekcija).
- [Memorija agenta](../13-agent-memory/README.md) (13. lekcija) i [Agentski protokoli / MCP](../11-agentic-protocols/README.md) (11. lekcija).
- [Uočljivost i evaluacija](../10-ai-agents-production/README.md) (10. lekcija) — ova se lekcija izravno nadovezuje na nju.

Trebat će vam i:

- Pretplata na **Azure** i **projekt u Microsoft Foundryju** s barem jednim implementiranim modelom za čavrljanje.
- Azure CLI **Azure CLI** prijavljen u direktorij projekta, s ulogom **Foundry User** u projektu. Slijedite [upute za postavljanje tečaja i provjeru prijave](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ i paketi iz repozitorija [`requirements.txt`](../../../requirements.txt).

Za cijelu bilježnicu dovoljan je jedan model te podaci pravila pohranjeni u memoriji. Da biste isprobali dvije razine usmjeravanja, postavite `AZURE_AI_SMALL_MODEL` i `AZURE_AI_LARGE_MODEL` na stvarne nazive implementacija u istom projektu, na primjer `gpt-6-luna` za manju razinu i `gpt-5-mini` za veću razinu. Provjerite [raspored povlačenja modela u Foundryju](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) prije odabira. Za neobaveznu uslugu Azure AI Search navedite i `AZURE_SEARCH_SERVICE_ENDPOINT` ključ za upite samo za čitanje u `AZURE_SEARCH_API_KEY`. Postojeći indeks (`contoso-policies`, ili `AZURE_SEARCH_INDEX_NAME`) mora sadržavati tekst pravila koji se može pretraživati i vraćati u polju `content` . Bilježnica šalje upite indeksu; ne stvara ga niti popunjava.

## Od prototipa do produkcije: što se zapravo mijenja

Prototip agenta i produkcijski agent dijele istu osnovnu petlju — zaključivanje, pozivanje alata, odgovaranje. Mijenja se sve što okružuje tu petlju. Model čini možda 20 % produkcijskog agenta; preostalih 80 % čini operativna struktura.

| Aspekt | Prototip | Produkcija |
| --- | --- | --- |
| **Hosting** | Pokreće se u vašoj bilježnici | Pokreće se kao hostana usluga, s verzioniranjem i postupnim uvođenjem |
| **Identitet** | Vaš `az login` token | Upravljani identitet s ograničenim RBAC-om |
| **Stanje** | U memoriji; gubi se pri ponovnom pokretanju | Pohranjuje se izvan procesa (pohrana niti, memorijska usluga) |
| **Kvar** | Vidite praćenje stoga | Ponovni pokušaji, pričuvne mogućnosti, red za neisporučene poruke, upozorenja |
| **Trošak** | „To je tek nekoliko centi” | Prati se po zahtjevu, usmjerava, predmemorira i ograničava proračunom |
| **Kvaliteta** | Procjenjujete rezultat od oka | Automatski se evaluira prije svakog izdanja |
| **Povjerenje** | Odobravate svaku radnju | Pravila + čovjek u petlji za rizične radnje |

Imajte ovu tablicu na umu. Svaki odjeljak u nastavku odgovara jednom od ovih redaka.

## Obrasci implementacije agenata

Postoje tri obrasca koja ćete koristiti, često u kombinaciji.

Prije odabira produkcijskog okruženja za izvođenje usporedite [vrste agenata u Microsoftu na prvi pogled u 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Odaberite prompt agenta u Foundryju kada su dovoljni model, upute i alati, a hostanog agenta kada su vam potrebni vlastiti okvir, stanje, međuoprema ili orkestracija više agenata. Prompt agent s okvirom Microsoft Copilot (pretpregled) dodaje upravljani rad s datotekama, alatima i vještinama u više koraka, ali Microsoft ne preporučuje ovaj pretpregled za produkcijska radna opterećenja. Okvir je mogućnost izvođenja za prompt agenta, a ne zasebna vrsta agenta.

### 1. Agenti smješteni na klijentu

Objekt agenta nalazi se unutar *vašeg* procesa aplikacije. Vaš kod izravno poziva davatelja modela; petlja zaključivanja pokreće se u vašoj usluzi. Tako su radile sve prethodne lekcije.

- **Koristite ga kada** vam je potrebna potpuna kontrola nad petljom, prilagođena međuoprema ili ugrađujete agenta u postojeću pozadinsku uslugu.
- **Kompromis**: sami ste odgovorni za skaliranje, stanje i otpornost.

### 2. Hostani agenti (Foundry Agent Service)

Zapakirajte vlastiti kod agenta i okvir u spremnik. Vaš je kod odgovoran za petlju zaključivanja i orkestraciju; Foundry pokreće spremnik i pruža krajnju točku, identitet, skaliranje i uočljivost. To se razlikuje od prompt agenta, kod kojeg Foundry upravlja i orkestracijom.

- **Koristite ga kada** vam trebaju vlastiti okvir, stanje, međuoprema ili orkestracija više agenata uz hosting kojim upravlja Foundry.
- **Kompromis**: i dalje održavate logiku agenta i ovisnosti, iako Foundry upravlja hostingom.

### 3. Tijekovi rada agenata

Više agenata (i alata) objedinjuje se u graf s izričitim tijekom upravljanja — sekvencijalnim koracima, grananjem, čvorovima za ljudsko odobrenje i trajnim kontrolnim točkama koje se mogu zaustaviti i nastaviti. To je mogućnost okvira Microsoft Agent Framework **Workflows** primijenjena na razini implementacije.

- **Koristite ga kada** jedan zadatak obuhvaća nekoliko specijaliziranih agenata ili zahtijeva korak odobrenja u sredini.
- **Kompromis**: više komponenti; potrebna je uočljivost na razini orkestracije.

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

## Životni ciklus agenta u Microsoft Foundryju

Implementacija agenta nije jednokratna `push`. To je petlja koja nalikuje ciklusu izdanja softvera jer upravo to i jest.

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

Ključna ideja, preuzeta iz [10. lekcije](../10-ai-agents-production/README.md): **izvanmrežna evaluacija predstavlja kontrolnu točku, a ne nešto naknadno dodano.** Nova se verzija agenta ne izdaje ako ne zadovolji vaše pragove evaluacije. Uočljivost na mreži zatim vraća stvarne kvarove u vaš skup izvanmrežnih testova. To je cijela petlja.

## Strategije skaliranja

Skaliranje agenta razlikuje se od skaliranja API-ja bez stanja jer svaki zahtjev može pokrenuti više skupih poziva modela i alata. Većinu opterećenja preuzimaju četiri tehnike.

**Obrada zahtjeva bez stanja.** Ne pohranjujte stanje pojedinačnih korisnika u memoriji procesa. Trajno pohranjujte niti razgovora u pohrani niti u Foundryju ili memorijskoj usluzi kako bi svaka instanca mogla obraditi bilo koji zahtjev. To omogućuje vodoravno skaliranje — dodavanje instanci bez vezanih sesija.

**Usmjeravanje modela.** Ne zahtijeva svaki zahtjev vaš najsposobniji (i najskuplji) model. Usmjeravajte jednostavne zahtjeve — klasifikaciju namjere, kratke činjenične odgovore — prema malom, brzom modelu, a veliki model čuvajte za zahtjeve koji doista traže zaključivanje. Foundryjev **Model Router** to može učiniti umjesto vas, a možete i sami implementirati jednostavan klasifikator. U praktičnoj vježbi izradit ćete vlastitu verziju.

**Predmemoriranje odgovora.** Mnogi su upiti za podršku gotovo isti („Kako mogu ponovno postaviti lozinku?”). Predmemorirajte odgovore na česta pitanja i poslužujte ih bez ikakvog pozivanja modela. Čak i skromna stopa pogodaka predmemorije znatno smanjuje troškove i latenciju.

**Konkurentnost i regulacija pritiska.** Davatelji modela imaju ograničenja brzine. Ograničite konkurentnost, koristite ponovne pokušaje s eksponencijalnim čekanjem i elegantno obradite neuspjehe (odgovor „radimo na tome” iz reda bolji je od pogreške 500).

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

Ne možete upravljati onime što ne možete vidjeti. Kao što je obrađeno u 10. lekciji, Microsoft Agent Framework izvorno emitira **OpenTelemetry** tragove — svaki poziv modela, poziv alata i korak orkestracije postaje raspon. U produkciji te raspone izvozite u Microsoft Foundry (ili neku drugu pozadinsku uslugu kompatibilnu s OTel-om) kako biste mogli:

- Pratiti pojedinačnu pritužbu korisnika od početka do kraja, kroz svaki poziv modela i alata.
- Pratiti p50/latenciju p95 i trošak po zahtjevu tijekom vremena.
- Upozoriti na skokove stope pogrešaka i anomalije troškova prije nego što ih primijete vaši korisnici (ili vaš financijski tim) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atributi kao što su `customer.tier` i `routed.model` pretvaraju zid tragova u pitanja na koja se može odgovoriti („Usmjeravaju li se poslovni korisnici prečesto na mali model?”).

## Optimizacija troškova

Troškovima produkcijskih agenata uglavnom upravlja broj tokena. Tri poluge, poredane prema utjecaju:

1. **Odaberite model odgovarajuće veličine.** Mali model koji zadovolji vaš prag evaluacije gotovo je uvijek jeftiniji od velikog koji ga također zadovolji. Evaluacijom *dokažite* da je mali model dovoljno dobar, umjesto da iz opreza uvijek odabirete najveći model.
2. **Usmjeravajte prema složenosti.** Kao što je navedeno, cijenu velikog modela plaćajte samo za zahtjeve koji traže zaključivanje velikog modela.
3. **Intenzivno koristite predmemoriranje.** Najjeftiniji je poziv modela onaj koji nikada ne uputite.

Pragovi evaluacije i kontrola troškova ista su disciplina promatrana iz dva kuta: evaluacija vam određuje *minimalnu razinu kvalitete*, a usmjeravanje i predmemoriranje drže vas što bliže toj *cijeni* toj razini.

## Razmatranja za implementaciju u poduzećima

**Upravljanje.** Hostani agenti nasljeđuju Foundryjev RBAC, sigurnost sadržaja i zapisivanje nadzora. Svakom agentu dodijelite upravljani identitet s najmanjim potrebnim ovlastima — pristup bazi znanja samo za čitanje, ograničen pristup API-ju za zahtjeve za podršku i ništa više.

**Čovjek u petlji.** Neke su radnje previše važne da bi se u potpunosti automatizirale — izdavanje povrata novca, brisanje računa, eskalacija pravnom timu. Microsoft Agent Framework podržava alate za koje je potrebno **odobrenje** : agent predlaže radnju, izvršavanje se zaustavlja, čovjek je odobrava ili odbija, a tijek rada se nastavlja. Taj ste osnovni mehanizam vidjeli u [6. lekciji](../06-building-trustworthy-agents/README.md); ovdje ga implementirate.

**MCP u produkciji.** [MCP](../11-agentic-protocols/README.md) omogućuje agentu korištenje vanjskih alata putem standardnog sučelja. U produkciji svaki MCP poslužitelj tretirajte kao nepouzdanu granicu: fiksirajte verziju poslužitelja, pokrenite ga s ograničenim identitetom, provjeravajte njegove izlaze i nikada mu ne izlažite tajne. MCP poslužitelj je ovisnost, a ovisnosti se ažuriraju, revidiraju i ograničavaju im se brzine.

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

Ta su tri dijagrama — razvoja, implementacije i izvođenja — isti agent u trima fazama svojeg životnog ciklusa. Praktična vježba koja slijedi vodi vas kroz njegovu izradu.

## Praktična vježba: agent za korisničku podršku spreman za produkciju

Otvorite [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i prođite kroz nju od početka do kraja. Sastavit ćete **agenta za korisničku podršku tvrtke Contoso** s ugrađenim svim elementima potrebnima za produkciju:

1. **Pozivanje alata** — dohvat statusa narudžbe i otvaranje zahtjeva za podršku.
2. **RAG** — odgovaranje na pitanja o pravilima iz baze znanja (Azure AI Search, uz zamjenski podatkovni izvor u memoriji kako bi se bilježnica mogla pokrenuti bez resursa Search).
3. **Memorija** — pamćenje korisnika tijekom razgovora.
4. **Usmjeravanje modela** — klasifikator složenosti usmjerava svaki zahtjev prema malom ili velikom modelu.
5. **Predmemoriranje odgovora** — ponovljeni upiti poslužuju se iz predmemorije.
6. **Ljudsko odobrenje** — svaki se povrat novca zaustavlja radi odluke, a povrati iznad zadanog praga šalju se osobi na odobrenje.
7. **Cjevovod evaluacije** — mali skup izvanmrežnih testova ocjenjuje agenta i služi kao kontrolna točka za izdanje.
8. **Uočljivost** — praćenje svakog zahtjeva pomoću OpenTelemetryja.

### Vodič

Bilježnica je organizirana tako da je svaki element produkcijskog okruženja zaseban odjeljak koji se može samostalno pokrenuti. Središnji je dio rukovatelj zahtjevima koji kombinira usmjeravanje i predmemoriranje:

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

Kontrolna točka evaluacije koja štiti izdanje izgleda ovako:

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

Pročitajte svaki redak — bilježnica namjerno zadržava osnovne mehanizme jednostavnima kako ništa ne bi bilo skriveno iza poziva okvira.

## Validacija implementiranog agenta dimnim testovima

Gornji evaluacijski prag pokreće *izvanmrežno* na objektu agenta. Nakon što se agent implementira kao hostani agent, potrebno je još jednom, još jeftinije provjeriti: **odgovara li implementirana krajnja točka doista?**

Uspješna implementacija samo dokazuje da je upravljačka ravnina prihvatila definiciju — ne dokazuje da agent odgovara. Nedostajuća ovisnost, pogrešno usmjeravanje modela ili istekla veza mogu ostaviti zelenu oznaku implementacije, a da se ništa ne vrati. **Dimni test** to otkriva u nekoliko sekundi pri svakoj implementaciji, bez troška cjelovite evaluacije.

Ovo spremište sadrži spreman cjevovod za dimno testiranje, izgrađen na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Actionu:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) sadrži upite i provjere za Contoso agenta za podršku (odgovore o pravilima utemeljene na izvorima, dohvat narudžbe, zadržavanje teme i kontinuitet razgovora kroz više poruka). Katalozi za agente iz drugih lekcija nalaze se uz njega — pogledajte [`tests/README.md`](../tests/README.md).
- **Tijek rada** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) prijavljuje se pomoću Azure OIDC-a i šalje POST zahtjev za svaki upit agentovoj krajnjoj točki Responses, prekidajući posao ako neka provjera ne prođe.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Pokrenite ga na kartici **Radnje** nakon implementacije agenta, navodeći krajnju točku projekta Foundry i naziv agenta. Federirani identitet poziva krajnju točku bez izmjene agenta: dodijelite mu ulogu **Foundry Agent Consumer** na agentu ili projektu ako želite testirati više agenata. Zamišljajte slojeve kao piramidu: dimni testovi provjeravaju (je li agent dostupan i odgovara li?) pokreću se pri svakoj implementaciji, izvanmrežna evaluacija provjerava (je li dovoljno dobar za isporuku?) pokreće se prije promicanja, a mrežna evaluacija provjerava (kako radi u stvarnim uvjetima?) pokreće se kontinuirano.

## Provjera znanja

Provjerite svoje razumijevanje prije nego prijeđete na zadatak.

**1. Koliki dio produkcijskog agenta otprilike čini „model”, a što čini ostatak?**

<details>
<summary>Odgovor</summary>

Model je manjinski dio sustava — često se navodi da čini oko 20 %. Ostatak je operativni kostur: hosting i upravljanje verzijama, identitet i RBAC, vanjski pohranjeno stanje, obrada pogrešaka, praćenje troškova, evaluacija i kontrole s uključenim čovjekom. Prelazak u produkciju uglavnom znači izgraditi sve što je *oko* petlje zaključivanja.
</details>

**2. Kada biste odabrali hostanog agenta umjesto agenta koji se hosta na klijentu?**

<details>
<summary>Odgovor</summary>

Odaberite hostanog agenta ako želite zadržati vlastiti okvir i petlju zaključivanja, a prepustiti Foundryju upravljanje hostingom spremnika, krajnjom točkom, skaliranjem, identitetom i promatranjem. I dalje održavate vlastiti kod i ovisnosti. Odaberite hosting na klijentu kada taj kod mora ostati u procesu vaše aplikacije; odaberite agenta s upitom kada želite Foundryju prepustiti i orkestraciju.
</details>

**3. Zašto agent koji se može skalirati mora biti bez stanja u memoriji vlastitog procesa?**

<details>
<summary>Odgovor</summary>

Tako svaka instanca može obraditi svaki zahtjev, što omogućuje horizontalno skaliranje bez ljepljivih sesija. Stanje razgovora po korisniku pohranjuje se izvan procesa, u spremištu niti razgovora ili usluzi memorije. Kad bi stanje bilo u memoriji procesa, izgubili biste ga pri ponovnom pokretanju i ne biste mogli slobodno raspodjeljivati opterećenje.
</details>

**4. Koji problem rješava usmjeravanje modela i kakve veze ima s evaluacijom?**

<details>
<summary>Odgovor</summary>

Usmjeravanje šalje jednostavne zahtjeve malom, jeftinom i brzom modelu, a veliki model čuva za zahtjevno zaključivanje, čime kontrolira i latenciju i trošak. Povezano je s evaluacijom zato što evaluacija *dokazuje* da je mali model dovoljno dobar za određenu skupinu zahtjeva — usmjeravanje bez evaluacije puko je nagađanje.
</details>

**5. Što je „evaluacijski prag” i gdje se nalazi u životnom ciklusu?**

<details>
<summary>Odgovor</summary>

Evaluacijski prag pokreće izvanmrežni skup testova nad novom verzijom agenta i blokira implementaciju ako stopa prolaznosti ne prijeđe zadani prag. Nalazi se između „verzioniranja” i „implementacije” u životnom ciklusu, pa kvaliteta postaje preduvjet za izdanje, umjesto nečega što provjeravate tek nakon isporuke.
</details>

**6. Zašto MCP poslužitelj u produkciji treba tretirati kao nepouzdanu granicu?**

<details>
<summary>Odgovor</summary>

Zato što je riječ o vanjskoj ovisnosti koju vaš agent poziva. Trebali biste fiksirati njezinu verziju, pokretati je s ograničenim identitetom, provjeravati njezine izlaze, ograničiti joj brzinu poziva i nikada joj ne izlagati tajne — jednako kao što postupate sa svakom ovisnošću treće strane. Njezini izlazi ulaze u zaključivanje agenta, pa je povjerenje bez provjere sigurnosni rizik.
</details>

**7. Koja pojedinačna promjena obično najviše utječe na trošak agenta u produkciji i zašto?**

<details>
<summary>Odgovor</summary>

Odabir modela odgovarajuće veličine — korištenje najmanjeg modela koji i dalje prolazi evaluacijski prag. Troškom dominiraju tokeni, a manji model koji zadovoljava kriterij kvalitete gotovo je uvijek jeftiniji od većeg. Predmemoriranje i usmjeravanje dodatno smanjuju troškove, ali odabir odgovarajućeg osnovnog modela ima najveći neposredni učinak.
</details>

**8. Kakvu ulogu imaju atributi raspona poput `customer.tier` i `routed.model` u promatranju?**

<details>
<summary>Odgovor</summary>

Oni sirove tragove pretvaraju u pitanja o poslovanju na koja se može odgovoriti. Bez atributa imate mnoštvo raspona; s njima možete pitati „usmjeravaju li se poslovni korisnici prečesto na mali model?” ili „koji model obrađuje naše najsporije zahtjeve?” Atributi omogućuju raščlanjivanje telemetrije prema dimenzijama važnima za vaše poslovanje.
</details>

## Zadatak

Uzmite agenta za korisničku podršku iz praktične vježbe i pripremite ga za konkretan scenarij: **agenta za podršku pri naplati pretplate za SaaS tvrtku.**

Vaš rad treba sadržavati:

1. **Zamijenite alate** alatima relevantnima za naplatu: `get_subscription_status`, `get_invoice`, i `issue_credit` (kredita više od $zahtijeva ljudsko odobrenje).
2. **Dodajte tri RAG dokumenta** koja obuhvaćaju pravila tvrtke o povratu novca, ciklus naplate i pravila otkazivanja.
3. **Proširite skup evaluacija** na najmanje osam slučajeva, uključujući najmanje dva koja *trebaju* pokrenuti tijek za ljudsko odobrenje, i potvrdite da vaš evaluacijski prag ispravno prolazi ili pada.
4. **Dodajte jedno izvješće o troškovima**: nakon što kroz agenta pokrenete deset miješanih upita; ispišite koliko ih je obrađeno malim modelom, koliko velikim modelom, a koliko ih je posluženo iz predmemorije.

Napišite kratak odlomak (u ćeliji Markdowna) u kojem objašnjavate koje ste pravilo usmjeravanja modela odabrali i kako biste ga provjerili na stvarnom prometu. Ne postoji jedan točan odgovor — procjenjuje se jeste li povezali produkcijske aspekte na smislen način.

## Sažetak

U ovoj ste lekciji pomoću Microsoft Foundryja preveli agenta iz prototipa u produkciju:

- Prelazak u produkciju uglavnom se svodi na **operativni kostur** oko modela — hosting, identitet, stanje, obradu pogrešaka, troškove, kvalitetu i povjerenje.
- Naučili ste tri **obrasca implementacije** — hosting na klijentu, hostane agente i tijekove rada agenata — i kada je svaki od njih prikladan.
- Prošli ste kroz **životni ciklus agenta**, u kojem izvanmrežna **evaluacija služi kao prag za izdanje** a mrežno promatranje vraća informacije o pogreškama u skup testova.
- Primijenili ste **strategije skaliranja** — dizajn bez stanja, usmjeravanje modela, predmemoriranje i ograničeni paralelizam — te ih povezali s **optimizacijom troškova**.
- Uveli ste **kontrole za poduzeća**: RBAC, odobravanje uz uključenog čovjeka i sigurnu integraciju MCP-a za produkciju.
- Izradili ste **agenta za korisničku podršku spremnog za produkciju** koji objedinjuje sve te aspekte u kodu koji se može pokrenuti.

Sljedeća lekcija kreće suprotnim putem: umjesto skaliranja agenata u oblak, premjestit ćete ih *na* jedno razvojno računalo i pokretati ih u potpunosti lokalno.

## Dodatni resursi

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacija za Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Pregled usluge Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router u Microsoft Foundryju</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Spremni za isporuku?

Upoznali ste operativni kostur produkcijskog agenta: obrasce implementacije, evaluacijske pragove, promatranje, kontrole troškova i zaštitne mjere za poduzeća. Lekcije 17 i 18 nastavljaju tečaj lokalnim agentima i sigurnošću agenata. Ako želite zaseban, cjelovit put do produkcije koji objedinjuje ove prakse na jednom agentu, pogledajte:

**[Izrada AI agenata od nule do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** osmišljen je tako da ga prolazite redom, uz jedan primjer: agenta za **uvođenje razvojnih programera**. Taj agent prolazi kroz cijeli životni ciklus:

- **Dizajn**, pa **izrada** pomoću Microsoft Agent Frameworka.
- **Evaluacija** u Microsoft Foundryju, prema istoj zamisli praga za izdanje koju ste primijenili u ovoj lekciji.
- **Implementacija** kao hostanog agenta i priprema za produkciju: upravljanje, memorija, skup alata putem MCP-a i A2A.

Tečaj povezuje produkcijske aspekte obrađene ovdje kroz cijeli životni ciklus jednog agenta.

## Prethodna lekcija

[Izrada agenata za upravljanje računalom (CUA)](../15-browser-use/README.md)

## Sljedeća lekcija

[Izrada lokalnih AI agenata](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->