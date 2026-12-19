# DI agentai pradedantiesiems – mokymosi vadovas

Naudokite šį vadovą kaip praktinę pagalbinę priemonę kurso metu. Jis
nėra skirtas pakeisti pamokas. Jis padės nuspręsti, nuo ko pradėti, į ką
atkreipti dėmesį kiekvienoje pamokoje ir kaip susieti idėjas į nedidelę veikiančio agento
demonstraciją.

Jei čia lankotės pirmą kartą, pradėkite paprastai:

1. Perskaitykite [Kurso paruošimas](./00-course-setup/README.md).
2. Nuosekliai išklausykite 01–06 pamokas.
3. Mokydamiesi turėkite omenyje vieną nedidelę demonstracijos idėją.
4. Po kiekvienos pamokos paklauskite: „Ką mano agentas dabar gali padaryti, ko anksčiau negalėjo
   padaryti?“

## Paprasta demonstracija, kurią verta turėti omenyje

Geras būdas mokytis apie agentus – viso kurso metu nagrinėti vieną demonstracijos idėją.

Demonstracijos pavyzdys: **kurso pagalbininkas agentas**.

Naudotojas klausia:

> „Noriu sužinoti, kaip agentai naudoja įrankius. Raskite tinkamas pamokas, apibendrinkite, ką
> turėčiau perskaityti pirmiausia, ir pateikite trumpą praktinę užduotį.“

Įprastas pokalbių robotas gali atsakyti remdamasis tuo, ką jau žino. Agentas gali daugiau:

1. **Skaityti kurso failus arba jų ieškoti** ir rasti tinkamas pamokas.
2. **Naudoti įrankius** pamokų nuorodoms, pavyzdžiams ar pagalbinei medžiagai gauti.
3. **Planuoti** trumpą mokymosi kelią, o ne pateikti vieną ilgą atsakymą.
4. **Naudoti kontekstą** iš dabartinio pokalbio, kad dėmesys būtų sutelktas į besimokančiojo
   tikslą.
5. **Prisiminti naudingas nuostatas** jei programa palaiko atmintį.
6. **Rodyti veiksmų sekas, citatas ar žurnalus** kad naudotojas suprastų, kas įvyko.
7. **Taikyti apsaugos priemones** prieš atliekant rizikingus veiksmus arba naudojant jautrius duomenis.

Nagrinėdami kiekvieną pamoką, grįžkite prie šios demonstracijos ir paklauskite: kokią naują galimybę
suteiktų ši pamoka?

## Ko siekiate sukurti

Baigę kursą turėtumėte gebėti paaiškinti ir kurti agentų sistemas,
kurios jungia šias dalis:

| Dalis | Reikšmė paprastais žodžiais | Demonstracijoje |
|------|------------------------|-------------|
| Modelis | Samprotavimo variklis, interpretuojantis naudotojo užklausą | Supranta, kad besimokantysis nori pamokų apie įrankių naudojimą |
| Įrankiai | Funkcijos, API, failai, naršyklės ar paslaugos, kurias agentas gali naudoti | Ieško saugykloje arba gauna pamokų turinį |
| Žinios | Dokumentai arba duomenys, kuriais pagrindžiamas atsakymas | Kurso README failai ir pamokų medžiaga |
| Kontekstas | Informacija, įtraukiama į kitą modelio iškvietimą | Naudotojo tikslas ir įrankių rezultatai |
| Atmintis | Informacija, išsaugota vėlesniam naudojimui | Besimokantysis teikia pirmenybę praktiniams Python pavyzdžiams |
| Planavimas | Didesnio tikslo suskaidymas į mažesnius veiksmus | Rasti pamokas, jas apibendrinti, pasiūlyti praktinę užduotį |
| Orkestravimas | Darbo nukreipimas per įrankius, veiksmus arba agentus | Planuotojas iškviečia paieškos įrankį, o tada – apibendrinimo įrankį |
| Patikimumas | Sauga, saugumas, vertinimas ir stebimumas | Registruoja įrankių iškvietimus ir prieš svarbius veiksmus klausia leidimo |

## Modeliai, teikėjai ir prisijungimas

Daugumoje debesijos Python pavyzdžių naudojami **Microsoft Agent Framework (MAF)** kartu
`FoundryChatClient` su modelio diegimu **Microsoft Foundry** projekte.
Agento kodas ir įrankiai veikia jūsų programoje arba užrašinės branduolyje; iškvietus
`as_agent()` neišsaugomas Foundry agentas. Keliose pamokose Azure OpenAI iškviečiamas tiesiogiai per Responses API, o 17 pamokoje naudojama vietinė
Foundry Local. Vadovaukitės kiekvienos pamokos išankstiniais reikalavimais ir
„Kurso paruošimo“ instrukcijomis [Kurso paruošimas](./00-course-setup/README.md).

Norėdami naudoti Foundry, prisijunkite naudodami `az login` toje pačioje aplinkoje kaip ir Jupyter
branduolys. Palaikoma asmeninė Microsoft paskyra su Azure prenumerata;
jums nereikia darbo ar mokymo įstaigos paskyros arba naujos nuomotojo aplinkos. Foundry projektas
turi būti pasirinktoje nuomotojo aplinkoje ir prenumeratoje, o prisijungęs naudotojas turi turėti
projekto **Foundry User** vaidmenį (anksčiau vadintą **Azure AI User**) arba lygiavertes duomenų plokštumos
teises. „Kurso paruošimo“ instrukcijose paaiškinama, kaip pasirinkti nuomotojo aplinką, prireikus
`AZURE_TENANT_ID`priskirti vaidmenį ir patikrinti paruošimą.

Kurto pagrindinių SDK priklausomybių versijos nurodytos [`requirements.txt`](../../requirements.txt).
Kai kurioms pamokoms taikomi atskiri išankstiniai reikalavimai. Pavyzdžiui, 11 pamokos darbo eigos
pavyzdyje demonstruojamas bendradarbiavimas viename procese, todėl A2A SDK nereikia; įdiekite
atskirai nurodytas [pasirenkamas A2A priklausomybes](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
tik tada, kai jungiatės prie nuotolinio A2A agento.

Teikėją pasirinkite pagal pamoką ir savo aplinką:

- **Microsoft Foundry** — pagrindinis debesijos kelias, naudojamas agentų karkaso užrašinėse.
- **Azure OpenAI** — kai kuriuose pavyzdžiuose naudojamas tiesiogiai; jo galinio punkto ir diegimo
  parametrai skiriasi nuo Foundry projekto parametrų.
- **Foundry Local** — modeliai veikia įrenginyje per su OpenAI suderinamą API,
  be debesijos projekto. Žr. [Kurso paruošimas](./00-course-setup/README.md).
- **MiniMax** — pasirenkamas su OpenAI suderinamas teikėjas, skirtas pasirinktiems pavyzdžiams.

Kurso pavyzdžiuose GitHub Models nebenaudojamas: jo veikimas nutrauktas 2026 m. liepą ir
jis nepalaiko Responses API. Ankstesnėse laidos pastabose vis dar gali būti minima
migracija.

Norėdami palyginti **Foundry raginimų agentus**, **priglobtus agentus**, ir pasirenkamą
**Microsoft Copilot sąsajos** vykdymo aplinką, pradėkite nuo [2 pamokos agentų tipų
apžvalgos](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Sąsaja yra raginimų agento vykdymo aplinkos pasirinkimas, o ne atskiras agento tipas;
ji vis dar yra peržiūros versija ir nerekomenduojama gamybinėms sistemoms.

## Pasirinkite mokymosi kelią

Galite nuosekliai pereiti visą kursą arba pasirinkti kelią pagal tai, ką norite
sukurti.

| Jei jūsų tikslas – ... | Pradėkite nuo | Tada nagrinėkite |
|-----------------------|------------|------------|
| Suprasti, kas yra agentai | 01, 02, 03 | 04, 05, 06 |
| Sukurti įrankius naudojantį agentą | 04 | 05, 07, 14 |
| Sukurti RAG pagrįstą agentą | 05 | 04, 06, 12 |
| Kurti kelių veiksmų darbo eigas | 07 | 08, 09, 14 |
| Suprasti kelių agentų sistemas | 08 | 07, 09, 11 |
| Paruošti agentus gamybiniam naudojimui | 06, 10 | 12, 13, 16, 18 |
| Diegti ir plėsti agentus Foundry aplinkoje | 10, 16 | 06, 13, 18 |
| Sukurti vietinius / agentus, pirmiausia veikiančius neprisijungus | 17 | 04, 05, 11 |
| Nagrinėti protokolus ir naršyklės automatizavimą | 11, 15 | 10, 18 |

Patarimas: jei agentai jums naujiena, nepraleiskite 01–06 pamokų. Jose išmoksite
sąvokas, kurių prireiks likusioje kurso dalyje.

## Pamokų apžvalga

| Pamoka | Ko išmoksite | Ką išbandyti po pamokos |
|--------|----------------|---------------------------|
| [01 – Įvadas į DI agentus](./01-intro-to-ai-agents/README.md) | Kuo agentas skiriasi nuo paprasto pokalbių roboto. | Paaiškinkite savo demonstracijos idėją kaip agentą, o ne vien pokalbių programą. |
| [02 – Agentinės sistemos karkasai](./02-explore-agentic-frameworks/README.md) | Kaip karkasai padeda dirbti su modeliais, įrankiais, būsena ir darbo eigomis bei kuo skiriasi Microsoft agentų tipai. | Nuspręskite, ar demonstracijai reikia viename procese veikiančio agento, išsaugoto raginimų agento, peržiūros versijos sąsajos vykdymo aplinkos ar priglobto agento. |
| [03 – Agentų projektavimo šablonai](./03-agentic-design-patterns/README.md) | Įprasti agentų elgsenos projektavimo šablonai. | Prieš rašydami kodą, nubraižykite naudotojo veiksmų seką. |
| [04 – Įrankių naudojimas](./04-tool-use/README.md) | Kaip agentai iškviečia įrankius duomenims gauti arba veiksmams atlikti. | Apibrėžkite vieną įrankį, kurio reikėtų jūsų demonstracijos agentui. |
| [05 – Agentinė RAG](./05-agentic-rag/README.md) | Kaip paieška pagrindžia agentų atsakymus dokumentais ar duomenimis. | Nuspręskite, kokiame žinių šaltinyje turėtų ieškoti jūsų demonstracija. |
| [06 – Patikimi agentai](./06-building-trustworthy-agents/README.md) | Kaip pridėti apsaugos priemones, priežiūrą ir užtikrinti saugesnę elgseną. | Nustatykite vieną taisyklę, kada agentas pirmiausia turėtų paklausti naudotojo. |
| [07 – Planavimo projektavimas](./07-planning-design/README.md) | Kaip agentai didesnius tikslus suskaido į mažesnius veiksmus. | Parašykite trijų veiksmų planą savo demonstracijos užklausai. |
| [08 – Kelių agentų projektavimas](./08-multi-agent/README.md) | Kaip nuoseklios priklausomybės ir lygiagretus darbų išskaidymas/bei rezultatų surinkimo darbo eigos koordinuoja specializuotus agentus. | Nuspręskite, ar agentai gali dirbti savarankiškai, ar vienas turi gauti kito rezultatą. |
| [09 – Metakognicija](./09-metacognition/README.md) | Kaip agentai gali peržiūrėti ir tobulinti savo rezultatus. | Prieš agentui atsakant, pridėkite galutinę savikontrolę. |
| [10 – DI agentai gamybinėje aplinkoje](./10-ai-agents-production/README.md) | Kas keičiasi agentui pereinant nuo demonstracijos prie gamybinio naudojimo. | Išvardykite, ką stebėtumėte: kokybę, kainą, delsą ir klaidas. |
| [11 – Agentiniai protokolai](./11-agentic-protocols/README.md) | Kaip MCP, A2A ir NLWeb sujungia agentus su įrankiais, duomenimis ir kitais agentais. MCP pavyzdžiuose naudojamas dabartinis 2.x Python SDK; užrašinės darbo eiga vykdoma viename procese, o nuotolinio A2A priklausomybės yra pasirenkamos. | Nustatykite, kur standartinis protokolas galėtų supaprastinti integraciją, ir atskirkite vietinį bendradarbiavimą nuo nuotolinio A2A ryšio. |
| [12 – Konteksto inžinerija](./12-context-engineering/README.md) | Kaip pasirinkti, sutrumpinti, atskirti ir tvarkyti kontekstą. | Nuspręskite, kas turėtų būti raginime, o kas – ne. |
| [13 – Agentų atmintis](./13-agent-memory/README.md) | Kaip agentai gali išsaugoti naudingą informaciją tarp sąveikų. | Pasirinkite vieną saugią nuostatą, kurią jūsų demonstracija galėtų įsiminti. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Konkretūs karkaso agentų ir darbo eigų kūrimo blokai, taip pat LangChain/ir LangGraph agentų priegloba Microsoft Foundry aplinkoje. | Susiekite demonstracijos veiksmus su karkaso sąvokomis. |
| [15 – Kompiuteriu sąveikaujantys agentai](./15-browser-use/README.md) | Kaip agentai gali sąveikauti su naršyklės ar naudotojo sąsajos aplinkomis, įskaitant realaus pasaulio pavyzdžius, tokius kaip Microsoft Project Opal. | Pasirinkite vieną naršyklės užduotį, kuriai vis tiek reikėtų naudotojo patvirtinimo. |
| [16 – Keičiamo mastelio agentų diegimas](./16-deploying-scalable-agents/README.md) | Kaip iš prototipo sukurti keičiamo mastelio ir stebimą gamybinį agentą Microsoft Foundry aplinkoje (priglobti agentai, modelių maršrutizavimas, spartinimas, vertinimo patikros, dūmų testai). | Išvardykite, kokių gamybinės aplinkos dalykų dar reikia jūsų demonstracijai: prieglobos, maršrutizavimo, sąnaudų kontrolės, vertinimo. |
| [17 – Vietinių DI agentų kūrimas](./17-creating-local-ai-agents/README.md) | Kaip kurti vietinius agentus, kurie visiškai veikia jūsų kompiuteryje, naudodami Foundry Local ir Qwen (vietiniai įrankiai, vietinė RAG, vietinis MCP). | Nuspręskite, kurios demonstracijos dalys turėtų likti privačios ir veikti vietoje. |
| [18 – DI agentų apsauga](./18-securing-ai-agents/README.md) | Kaip užtikrinti, kad agentų veiksmus būtų lengviau audituoti ir kad jų nebūtų galima nepastebimai pakeisti. | Nuspręskite, kokius demonstracijos veiksmus reikėtų registruoti arba patvirtinti kvitu. |

## Įdiegtų agentų tikrinimas dūmų testais

Kai įdiegiate agentą (16 pamokoje), **dūmų testas** yra pigiausias pirmasis
patikrinimas, ar diegimas iš tiesų pateikia atsakymą. Šioje saugykloje pateikiami paruošti naudoti
katalogai, esantys [tests/](./tests/README.md) ir skirti diegiamiems agentams iš
01, 04, 05 ir 16 pamokų; jie susieti su
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
veiksmu. Paleiskite juos po to, kai įdiegsite pamokos agentą, kortelėje **Actions** .
Dūmų testai yra pirmasis patikros etapas – vertinimo neprisijungus ir prisijungus (aprašoma 10 ir 16 pamokose; jos)
padės nustatyti, *kaip gerai* veikia agentas.

## Pagrindinės sąvokos paprastais žodžiais

### Įrankiai

Įrankis – tai, ką agentas gali iškviesti darbui už modelio ribų atlikti. Geras įrankis
turi aiškų pavadinimą, siaurą paskirtį, tipizuotus įvesties duomenis, nuspėjamą išvestį ir saugų būdą
reaguoti į klaidas.

Kurso pagalbininko demonstracijoje įrankis galėtų būti toks:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ir žinios

RAG padeda agentui atsakyti remiantis šaltinio medžiaga, o ne spėlioti. Šiame
kurse šaltinio medžiaga galėtų būti pamokų README failai, kodo pavyzdžiai ar išoriniai
ištekliai, į kuriuos pateiktos nuorodos pamokose.

Naudokite RAG, kai atsakymas turi būti pagrįstas dokumentais, duomenimis ar dabartiniais
projekto failais.

### Planavimas

Planavimas naudingas, kai užklausa apima daugiau nei vieną veiksmą. Planai turi būti trumpi ir
pakankamai aiškūs, kad kūrėjas ar naudotojas galėtų juos peržiūrėti.

Demonstracijos planas galėtų būti toks:

1. Raskite pamokas apie įrankių naudojimą.
2. Apibendrinkite aktualiausias pamokas.
3. Pasiūlykite vieną praktinę užduotį.

### Kontekstas

Kontekstas – tai, ką modelis mato šiuo metu. Jei konteksto per mažai, agentas gali
nepastebėti svarbių detalių. Jei jo per daug, agentas gali veikti lėčiau, kainuoti brangiau
arba būti lengviau suklaidinamas.

Gera konteksto inžinerija reiškia tinkamos informacijos parinkimą kitam modelio
iškvietimui.

### Atmintis

Atmintis – tai vėlesniam laikui išsaugota informacija. Neišsaugokite visko. Išsaugokite informaciją
tik tada, kai ji naudinga, saugi ir ją lengva atnaujinti arba ištrinti.

Pavyzdžiui, gali būti naudinga įsiminti, kad „besimokantysis teikia pirmenybę Python pavyzdžiams“.
Jautrių asmens duomenų paprastai nereikėtų įsiminti.

### Vertinimas ir stebimumas

Vertinant klausiama: ar agentas pasielgė tinkamai?

Stebimumas atsako į klausimą: ar galime matyti, kaip tai įvyko?

Gamybinėje aplinkoje veikiantiems agentams sekite modelio iškvietimus, įrankių iškvietimus, gautą kontekstą,
delsą, išlaidas, klaidas ir naudotojų atsiliepimus.

### Pasitikėjimas ir saugumas

Patikimiems agentams reikia daugiau nei gero raginimo. Naudokite mažiausių teisių principu veikiančius įrankius,
reikalaukite žmogaus patvirtinimo didelės įtakos veiksmams, prireikus pašalinkite iš duomenų asmens informaciją, taip pat saugokite žurnalus ar
veiksmų įrašus, kuriuos būtina audituoti.

## 15 minučių peržiūros rutina

Po kiekvienos pamokos atlikite šiuos veiksmus:

1. **Apibendrinkite pamoką vienu sakiniu.**
2. **Įvardykite naują agento gebėjimą.** Pavyzdžiui: įrankių naudojimas, informacijos paieška,
   planavimas, atmintis, stebimumas arba saugumas.
3. **Įtraukite jį į kurso pagalbininko demonstraciją.** Kas dabar pasikeičia demonstracijoje?
4. **Nustatykite riziką.** Kas galėtų nutikti, jei šiuo gebėjimu būtų piktnaudžiaujama?
5. **Sugalvokite vieną testo klausimą.** Kaip patikrintumėte, ar agentas elgiasi tinkamai?

## Greitas savęs įsivertinimas

Prieš tęsdami pabandykite atsakyti į šiuos klausimus:

1. Ką agentas gali padaryti pats, ko negali įprastas pokalbių robotas?
2. Kokio įrankio agentui pirmiausia reikėtų ir kodėl?
3. Koks žinių šaltinis turėtų pagrįsti agento atsakymą?
4. Koks kontekstas turėtų būti įtrauktas į kitą modelio iškvietimą?
5. Ką agentas turėtų įsiminti ir ko neturėtų saugoti?
6. Kada agentas turėtų prašyti žmogaus patvirtinimo?
7. Kokie žurnalai, pėdsakai ar veiksmų įrašai vėliau padėtų derinti agentą arba atlikti jo auditą?

## Siūlomas baigiamasis pratimas

Kurso pabaigoje sukurkite nedidelį agentą, padedantį besimokančiajam naršyti po šią
saugyklą.

Minimali versija:

- Priimkite naudotojo nurodytą temą.
- Raskite aktualiausias pamokas.
- Apibendrinkite, ką skaityti pirmiausia.
- Pasiūlykite vieną praktinę užduotį.
- Parodykite, kurių pamokų failais ar nuorodomis naudotasi.

Pažangesnė versija:

- Įsiminkite besimokančiojo pageidaujamą programavimo kalbą.
- Prieš atsakydami sudarykite paprastą planą.
- Prieš pateikdami galutinį atsakymą įtraukite savitikros žingsnį.
- Registruokite įrankių iškvietimus ir gautus šaltinius.
- Prieš pradėdami naršyklės ar naudotojo sąsajos automatizavimo užduotis, paprašykite patvirtinimo.

Taip turėsite nedidelį, bet realistišką būdą viename projekte praktiškai išbandyti įrankius, RAG, planavimą,
kontekstą, atmintį, stebimumą ir pasitikėjimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->