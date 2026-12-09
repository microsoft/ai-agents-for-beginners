# DI agentai pradedantiesiems – mokymosi vadovas

Naudokitės šiuo vadovu kaip praktiniu kurso palydovu. Jis
nepakeičia pamokų. Jis padės nuspręsti, nuo ko pradėti, į ką
atkreipti dėmesį kiekvienoje pamokoje ir kaip susieti idėjas į mažą veikiančio agento
demonstraciją.

Jei čia lankotės pirmą kartą, pradėkite paprastai:

1. Perskaitykite [Kurso parengimas](./00-course-setup/README.md).
2. Išklausykite 01–06 pamokas iš eilės.
3. Mokydamiesi turėkite omenyje vieną nedidelės demonstracijos idėją.
4. Po kiekvienos pamokos paklauskite: „Ką dabar gali mano agentas, ko anksčiau jis
   negalėjo?“

## Paprasta demonstracijos idėja, kurią verta turėti omenyje

Geras būdas mokytis apie agentus – sekti vieną demonstracijos idėją per visą kursą.

Demonstracijos pavyzdys: **kurso pagalbininkas agentas**.

Naudotojas klausia:

> „Noriu sužinoti, kaip agentai naudoja įrankius. Raskite tinkamas pamokas, apibendrinkite, ką
> turėčiau perskaityti pirmiausia, ir pasiūlykite trumpą praktinę užduotį.“

Įprastas pokalbių robotas gali atsakyti remdamasis tuo, ką jau žino. Agentas gali daugiau:

1. **Skaityti arba ieškoti kurso failuose** ir rasti tinkamas pamokas.
2. **Naudoti įrankius** pamokų nuorodoms, pavyzdžiams ar papildomai medžiagai gauti.
3. **Planuoti** trumpą mokymosi kelią, o ne pateikti vieną ilgą atsakymą.
4. **Naudoti kontekstą** iš dabartinio pokalbio, kad nenukryptų nuo besimokančiojo
   tikslo.
5. **Įsiminti naudingas nuostatas** jei programa palaiko atmintį.
6. **Rodyti sekas, citatas ar žurnalus** kad naudotojas suprastų, kas įvyko.
7. **Taikyti apsaugos priemones** prieš atliekant rizikingus veiksmus arba naudojant jautrius duomenis.

Studijuodami kiekvieną pamoką grįžkite prie šios demonstracijos ir paklauskite: kokią naują galimybę
suteiktų ši pamoka?

## Ko siekiate kurdami

Baigę kursą turėtumėte gebėti paaiškinti ir kurti agentų sistemas,
kuriose jungiamos šios dalys:

| Dalis | Paprastas paaiškinimas | Demonstracijoje |
|------|------------------------|-------------|
| Modelis | Mąstymo variklis, interpretuojantis naudotojo užklausą | Supranta, kad besimokantysis nori pamokų apie įrankių naudojimą |
| Įrankiai | Funkcijos, API, failai, naršyklės ar paslaugos, kuriomis agentas gali naudotis | Ieško saugykloje arba gauna pamokų turinį |
| Žinios | Dokumentai arba duomenys, kuriais pagrindžiamas atsakymas | Kurso README failai ir pamokų medžiaga |
| Kontekstas | Informacija, įtraukiama į kitą modelio iškvietimą | Naudotojo tikslas ir įrankių rezultatai |
| Atmintis | Informacija, išsaugota vėlesniam naudojimui | Besimokantysis teikia pirmenybę praktiniams Python pavyzdžiams |
| Planavimas | Didesnio tikslo suskaidymas į mažesnius žingsnius | Rasti pamokas, jas apibendrinti, pasiūlyti praktinę užduotį |
| Orkestravimas | Darbo paskirstymas tarp įrankių, žingsnių ar agentų | Planavimo agentas iškviečia paieškos įrankį, tada – apibendrinimo įrankį |
| Patikimumas | Sauga, saugumas, vertinimas ir stebimumas | Registruoja įrankių iškvietimus ir prieš svarbius veiksmus paprašo patvirtinimo |

## Modeliai, teikėjai ir prisijungimas

Daugumoje debesijos Python pavyzdžių naudojama **Microsoft Agent Framework (MAF)** kartu su
`FoundryChatClient` ir modelio diegimu **Microsoft Foundry** projekte.
Agento kodas ir įrankiai veikia jūsų programoje arba užrašinės branduolyje; iškvietus
`as_agent()` neišsaugomas Foundry agentas. Keliose pamokose Azure
OpenAI iškviečiamas tiesiogiai per Responses API, o 17 pamoka vykdoma vietoje su
Foundry Local. Vadovaukitės kiekvienos pamokos būtinosiomis sąlygomis ir [Kurso parengimo](./00-course-setup/README.md).

Norėdami naudoti Foundry, prisijunkite naudodami `az login` toje pačioje aplinkoje kaip ir Jupyter
branduolys. Palaikoma asmeninė Microsoft paskyra su Azure prenumerata;
nereikia darbo ar mokymo įstaigos paskyros arba naujo nuomotojo. Foundry projektas
turi būti pasirinktame nuomotojuje ir prenumeratoje, o prisijungusiam naudotojui reikia
projekto **Foundry User** vaidmens (anksčiau vadinto **Azure AI User**) arba lygiaverčių duomenų plokštumos
teisių. Kurso parengimo medžiagoje paaiškinama, kaip pasirinkti nuomotoją, pasirinktinai
`AZURE_TENANT_ID`priskirti vaidmenį ir patikrinti sąranką.

Kurso pagrindinių SDK priklausomybių versijos nurodytos faile [`requirements.txt`](../../requirements.txt).
Kai kurioms pamokoms taikomos atskiros būtinosios sąlygos. Pavyzdžiui, 11 pamokos darbo eigos
pavyzdys demonstruoja bendradarbiavimą viename procese ir nereikalauja A2A SDK; įdiekite
atskirai nurodytas [pasirinktines A2A priklausomybes](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
tik tada, kai jungiatės prie nuotolinio A2A agento.

Pasirinkite teikėją pagal pamoką ir savo aplinką:

- **Microsoft Foundry** — pagrindinis debesijos kelias agentų sistemos užrašinėms.
- **Azure OpenAI** — naudojamas tiesiogiai konkrečiuose pavyzdžiuose; jo galinio punkto ir diegimo
  parametrai atskiri nuo Foundry projekto parametrų.
- **Foundry Local** — vykdo modelius įrenginyje per su OpenAI suderinamą API,
  be debesijos projekto. Žr. [Kurso parengimas](./00-course-setup/README.md).
- **MiniMax** — pasirinktinis su OpenAI suderinamas teikėjas, naudojamas kai kuriuose pavyzdžiuose.

Kurso pavyzdžiuose nebenaudojama GitHub Models, kuri 2026 m. liepą nutraukė veiklą ir
nepalaiko Responses API. Senesniuose leidimo pranešimuose vis dar gali būti minima
migracija.

Norėdami palyginti **Foundry raginimų agentus**, **priglobtus agentus**, ir pasirinktinę
**Microsoft Copilot harness** vykdymo aplinką, pradėkite nuo [02 pamokos agentų tipų
apžvalgos](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness yra raginimų agento vykdymo aplinkos pasirinkimas, o ne atskiras agento tipas;
ji tebėra peržiūros stadijoje ir nerekomenduojama gamybinėms apkrovoms.

## Pasirinkite mokymosi kelią

Galite išklausyti visą kursą iš eilės arba pereiti prie kelio, atsižvelgdami į tai, ką norite
sukurti.

| Jei norite... | Pradėkite nuo | Tada mokykitės |
|-----------------------|------------|------------|
| Suprasti, kas yra agentai | 01, 02, 03 | 04, 05, 06 |
| Sukurti įrankius naudojantį agentą | 04 | 05, 07, 14 |
| Sukurti RAG pagrįstą agentą | 05 | 04, 06, 12 |
| Kurti kelių žingsnių darbo eigas | 07 | 08, 09, 14 |
| Suprasti kelių agentų sistemas | 08 | 07, 09, 11 |
| Paruošti agentus gamybinei aplinkai | 06, 10 | 12, 13, 16, 18 |
| Diegti ir keisti agentų mastą Foundry aplinkoje | 10, 16 | 06, 13, 18 |
| Kurti vietinius / pirmiausia neprisijungus veikiančius agentus | 17 | 04, 05, 11 |
| Susipažinti su protokolais ir naršyklės automatizavimu | 11, 15 | 10, 18 |

Patarimas: jei apie agentus mokotės pirmą kartą, nepraleiskite 01–06 pamokų. Jose išmoksite
sąvokas, kurių reikės likusioje kurso dalyje.

## Pamokų vadovas

| Pamoka | Ko išmoksite | Ką išbandyti po pamokos |
|--------|----------------|---------------------------|
| [01 – Įvadas į DI agentus](./01-intro-to-ai-agents/README.md) | Kuo agentas skiriasi nuo paprasto pokalbių roboto. | Paaiškinkite savo demonstracijos idėją kaip agentą, o ne vien pokalbių programėlę. |
| [02 – Agentų sistemos karkasai](./02-explore-agentic-frameworks/README.md) | Kaip karkasai padeda dirbti su modeliais, įrankiais, būsena ir darbo eigomis bei kuo skiriasi Microsoft agentų tipai. | Pasirinkite, ar jūsų demonstracijai reikia viename procese veikiančio agento, išsaugoto raginimų agento, peržiūros stadijos harness vykdymo aplinkos ar priglobto agento. |
| [03 – Agentų kūrimo šablonai](./03-agentic-design-patterns/README.md) | Dažniausi agentų elgsenos kūrimo šablonai. | Prieš rašydami kodą nubraižykite naudotojo kelią. |
| [04 – Įrankių naudojimas](./04-tool-use/README.md) | Kaip agentai iškviečia įrankius duomenims gauti arba veiksmams atlikti. | Apibrėžkite vieną įrankį, kurio reikėtų jūsų demonstracijos agentui. |
| [05 – Agentinis RAG](./05-agentic-rag/README.md) | Kaip paieška padeda pagrįsti agento atsakymus dokumentais ar duomenimis. | Nuspręskite, kokios žinių bazės turėtų ieškoti jūsų demonstracija. |
| [06 – Patikimi agentai](./06-building-trustworthy-agents/README.md) | Kaip pridėti apsaugos priemonių, priežiūrą ir užtikrinti saugesnę elgseną. | Nustatykite vieną taisyklę, kada agentas pirmiausia turėtų paklausti naudotojo. |
| [07 – Planavimo kūrimas](./07-planning-design/README.md) | Kaip agentai suskaido didesnius tikslus į mažesnius žingsnius. | Parašykite trijų žingsnių savo demonstracijos užklausos planą. |
| [08 – Kelių agentų kūrimas](./08-multi-agent/README.md) | Kaip nuoseklios priklausomybės ir lygiagretus užduočių paskirstymas/bei rezultatų surinkimo darbo eigos koordinuoja specializuotus agentus. | Nuspręskite, ar agentai gali dirbti nepriklausomai, ar vienas turi gauti kito rezultatą. |
| [09 – Metakognicija](./09-metacognition/README.md) | Kaip agentai gali peržiūrėti ir patobulinti savo išvestį. | Prieš agentui atsakant, pridėkite galutinę savitikrą. |
| [10 – DI agentai gamybinėje aplinkoje](./10-ai-agents-production/README.md) | Kas pasikeičia agentui iš demonstracijos pereinant į gamybinę aplinką. | Išvardykite, ką stebėtumėte: kokybę, kainą, delsą, klaidas. |
| [11 – Agentų protokolai](./11-agentic-protocols/README.md) | Kaip MCP, A2A ir NLWeb sujungia agentus su įrankiais, duomenimis ir kitais agentais. MCP pavyzdžiuose naudojamas dabartinis 2.x Python SDK; užrašinės darbo eiga vykdoma viename procese, o nuotolinės A2A priklausomybės yra pasirenkamos. | Nustatykite, kur standartinis protokolas galėtų supaprastinti integraciją, ir atskirkite vietinį bendradarbiavimą nuo nuotolinio A2A ryšio. |
| [12 – Konteksto inžinerija](./12-context-engineering/README.md) | Kaip pasirinkti, sutrumpinti, izoliuoti ir tvarkyti kontekstą. | Nuspręskite, kas turėtų būti raginime, o ko reikėtų neįtraukti. |
| [13 – Agentų atmintis](./13-agent-memory/README.md) | Kaip agentai gali išsaugoti naudingą informaciją tarp sąveikų. | Pasirinkite vieną saugią nuostatą, kurią galėtų įsiminti jūsų demonstracija. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Karkaso elementai agentams ir darbo eigoms kurti, taip pat LangChain agentų ir/LangGraph agentų priglobimas Microsoft Foundry aplinkoje. | Susiekite demonstracijos žingsnius su karkaso sąvokomis. |
| [15 – Kompiuteriu besinaudojantys agentai](./15-browser-use/README.md) | Kaip agentai gali sąveikauti su naršykle ar naudotojo sąsajomis, įskaitant realaus pasaulio pavyzdžius, tokius kaip Microsoft Project Opal. | Pasirinkite vieną naršyklės užduotį, kuriai vis tiek reikėtų naudotojo patvirtinimo. |
| [16 – Keičiamo masto agentų diegimas](./16-deploying-scalable-agents/README.md) | Kaip iš prototipo sukurti keičiamo masto ir stebimą gamybinį agentą Microsoft Foundry aplinkoje (priglobti agentai, modelių maršrutizavimas, spartinimas podėlyje, vertinimo patikros, baziniai testai). | Išvardykite gamybinės aplinkos aspektus, kurių dar reikia jūsų demonstracijai: priegloba, maršrutizavimas, kaina, vertinimas. |
| [17 – Vietinių DI agentų kūrimas](./17-creating-local-ai-agents/README.md) | Kaip kurti vietinius agentus, kurie veikia tik jūsų kompiuteryje, naudodami Foundry Local ir Qwen (vietiniai įrankiai, vietinis RAG, vietinis MCP). | Nuspręskite, kurios demonstracijos dalys turėtų likti privačios ir veikti vietoje. |
| [18 – DI agentų apsauga](./18-securing-ai-agents/README.md) | Kaip užtikrinti, kad agentų veiksmai būtų lengviau audituojami ir kad būtų galima aptikti klastojimą. | Nuspręskite, kurie jūsų demonstracijos veiksmai turėtų būti registruojami arba patvirtinami kvitais. |

## Įdiegtų agentų tikrinimas baziniais testais

Kai įdiegiate agentą (16 pamoka), **bazinis testas** yra pigiausias pradinis būdas
patikrinti, ar dieginys iš tikrųjų atsako. Šioje saugykloje pateikti paruošti vykdyti
katalogai, esantys aplanke [tests/](./tests/README.md) pamokose diegiamiems agentams
01, 04, 05 ir 16; jie susieti su
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
veiksmu. Paleiskite juos skirtuke **Actions** įdiegę pamokos agentą.
Baziniai testai yra pirmasis patikros etapas – vertinimas neprisijungus ir prisijungus (10 ir 16 pamokose)
paaiškinama, kaip nustatyti, *koks geras* yra agentas.

## Pagrindinės sąvokos pradedantiesiems

### Įrankiai

Įrankis – tai priemonė, kurią agentas gali iškviesti užduotims atlikti ne modelyje. Geras įrankis
turi aiškų pavadinimą, konkrečią paskirtį, tipizuotus įvesties duomenis, nuspėjamą išvestį ir saugų
klaidų tvarkymo būdą.

Kurso pagalbininko demonstracijoje įrankis galėtų būti toks:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ir žinios

RAG padeda agentui atsakyti remiantis šaltinio medžiaga, o ne spėlioti. Šiame
kurse šaltinio medžiaga galėtų būti pamokų README failai, kodo pavyzdžiai arba išoriniai
ištekliai, į kuriuos pateiktos nuorodos pamokose.

Naudokite RAG, kai atsakymas turi būti pagrįstas dokumentais, duomenimis ar dabartiniais
projekto failais.

### Planavimas

Planavimas naudingas, kai užklausa apima daugiau nei vieną žingsnį. Planai turėtų būti trumpi ir
pakankamai aiškūs, kad juos galėtų peržiūrėti kūrėjas arba naudotojas.

Demonstracijos planas galėtų būti toks:

1. Rasti su įrankių naudojimu susijusias pamokas.
2. Apibendrinti aktualiausias pamokas.
3. Pasiūlyti vieną praktinę užduotį.

### Kontekstas

Kontekstas – tai, ką modelis mato šiuo metu. Jei konteksto per mažai, agentas gali
nepastebėti svarbių detalių. Jei konteksto per daug, agentas gali veikti lėčiau, kainuoti brangiau
arba būti lengviau suklaidintas.

Gera konteksto inžinerija reiškia tinkamos informacijos parinkimą kitam modelio
iškvietimui.

### Atmintis

Atmintis – tai vėlesniam naudojimui išsaugota informacija. Neišsaugokite visko. Saugokite informaciją
tik tada, kai ji naudinga, saugi ir lengvai atnaujinama arba ištrinama.

Pavyzdžiui, gali būti naudinga įsiminti, kad „besimokantysis teikia pirmenybę Python pavyzdžiams“.
Jautrių asmens duomenų paprastai nereikėtų įsiminti.

### Vertinimas ir stebimumas

Vertinant klausiama: ar agentas pasielgė teisingai?

Stebint klausiama: ar galime matyti, kaip tai įvyko?

Gamybiniams agentams sekite modelio iškvietimus, įrankių iškvietimus, gautą kontekstą,
delsą, išlaidas, nesėkmes ir naudotojų atsiliepimus.

### Pasitikėjimas ir saugumas

Patikimiems agentams reikia daugiau nei naudingo raginimo. Naudokite mažiausių privilegijų principą atitinkančius įrankius,
žmogaus patvirtinimą didelį poveikį turintiems veiksmams, prireikus redaguokite duomenis ir saugokite žurnalus arba
veiksmų įrašus, kuriuos būtina audituoti.

## 15 minučių peržiūros rutina

Po kiekvienos pamokos atlikite šiuos veiksmus:

1. **Apibendrinkite pamoką vienu sakiniu.**
2. **Įvardykite naują agento gebėjimą.** Pavyzdžiui: įrankių naudojimas, informacijos gavimas,
   planavimas, atmintis, stebimumas arba saugumas.
3. **Įtraukite jį į kurso pagalbininko demonstraciją.** Kas dabar pasikeičia demonstracijoje?
4. **Nustatykite riziką.** Kas galėtų nutikti netinkamai naudojant šį gebėjimą?
5. **Sugalvokite vieną testinį klausimą.** Kaip patikrintumėte, ar agentas elgiasi tinkamai?

## Greitas savęs patikrinimas

Prieš tęsdami pabandykite atsakyti į šiuos klausimus:

1. Ką agentas gali padaryti pats, ko negali įprastas pokalbių robotas?
2. Kokio įrankio jūsų agentui reikėtų pirmiausia ir kodėl?
3. Koks žinių šaltinis turėtų pagrįsti agento atsakymą?
4. Koks kontekstas turėtų būti įtrauktas į kitą modelio iškvietimą?
5. Ką agentas turėtų įsiminti ir ko neturėtų saugoti?
6. Kada agentas turėtų prašyti žmogaus patvirtinimo?
7. Kokie žurnalai, sekimo duomenys ar veiksmų įrašai vėliau padėtų derinti agentą arba atlikti jo auditą?

## Siūlomas baigiamasis projektas

Kurso pabaigoje sukurkite nedidelį agentą, kuris padėtų besimokančiajam naršyti šiame
saugyklos turinyje.

Minimali versija:

- Priimti naudotojo nurodytą temą.
- Rasti aktualiausias pamokas.
- Apibendrinti, ką skaityti pirmiausia.
- Pasiūlyti vieną praktinę užduotį.
- Parodyti, kurie pamokų failai ar nuorodos buvo panaudoti.

Išplėstinė versija:

- Įsiminti besimokančiojo pageidaujamą programavimo kalbą.
- Prieš atsakant sudaryti paprastą planą.
- Prieš pateikiant galutinį atsakymą atlikti savęs patikrinimą.
- Registruoti įrankių iškvietimus ir gautus šaltinius.
- Prieš atliekant užduotis naršyklėje ar automatizuojant naudotojo sąsają, paprašyti patvirtinimo.

Taip viename projekte galėsite praktiškai išbandyti įrankius, RAG, planavimą,
kontekstą, atmintį, stebimumą ir pasitikėjimą – nedideliu, bet realistišku būdu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->