[![Daugiagentė architektūra](../../../translated_images/lt/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Daugiagentės architektūros šablonai

Kai tik pradėsite dirbti su projektu, kuriame naudojami keli agentai, turėsite apsvarstyti daugiagentės architektūros šabloną. Tačiau ne visada iš karto aišku, kada pereiti prie kelių agentų ir kokie yra jų pranašumai.

## Įvadas

[Daugiagentėje užrašų knygelėje](./code_samples/08-python-agent-framework.ipynb) visiems agentams naudojamas vienas Foundry diegimas. Atlikite [kurso sąranką](../00-course-setup/README.md#verify-your-setup); šiai užrašų knygelei Bing ryšys nereikalingas.

Šioje pamokoje siekiame atsakyti į šiuos klausimus:

- Kokiais atvejais tinka naudoti kelis agentus?
- Kokie yra kelių agentų naudojimo pranašumai, palyginti su vienu agentu, atliekančiu kelias užduotis?
- Kokie yra daugiagentės architektūros šablono įgyvendinimo pagrindiniai elementai?
- Kaip stebėti, kaip keli agentai sąveikauja tarpusavyje?

## Mokymosi tikslai

Baigę šią pamoką, turėtumėte gebėti:

- Nustatyti atvejus, kai tinka naudoti kelis agentus
- Atpažinti kelių agentų naudojimo pranašumus, palyginti su vienu agentu.
- Suprasti daugiagentės architektūros šablono įgyvendinimo pagrindinius elementus.

Koks platesnis kontekstas?

*Keli agentai – tai architektūros šablonas, leidžiantis keliems agentams kartu siekti bendro tikslo*.

Šis šablonas plačiai naudojamas įvairiose srityse, įskaitant robotiką, autonomines sistemas ir paskirstytąjį skaičiavimą.

## Atvejai, kai tinka naudoti kelis agentus

Taigi, kokiais atvejais verta naudoti kelis agentus? Atsakymas – yra daug atvejų, kai naudinga pasitelkti kelis agentus, ypač šiais atvejais:

- **Didelės apimties darbo krūviai**: didelės apimties darbo krūvius galima suskaidyti į mažesnes užduotis ir priskirti skirtingiems agentams, taip sudarant sąlygas lygiagrečiai jas apdoroti ir greičiau užbaigti. Pavyzdžiui, tai tinka didelės apimties duomenų apdorojimo užduočiai.
- **Sudėtingos užduotys**: kaip ir didelės apimties darbo krūvius, sudėtingas užduotis galima suskaidyti į mažesnes užduotis ir priskirti skirtingiems agentams, kurių kiekvienas specializuojasi tam tikroje užduoties srityje. Geras pavyzdys – autonominės transporto priemonės, kuriose skirtingi agentai valdo navigaciją, kliūčių aptikimą ir ryšį su kitomis transporto priemonėmis.
- **Įvairiapusė patirtis**: skirtingi agentai gali turėti įvairių sričių patirties, todėl gali veiksmingiau nei vienas agentas tvarkyti skirtingus užduoties aspektus. Pavyzdžiui, sveikatos priežiūros srityje agentai gali valdyti diagnostiką, gydymo planus ir pacientų stebėjimą.

## Kelių agentų naudojimo pranašumai, palyginti su vienu agentu

Vieno agento sistema gali puikiai tikti paprastoms užduotims, tačiau sudėtingesnėms užduotims kelių agentų naudojimas gali suteikti keletą pranašumų:

- **Specializacija**: kiekvieną agentą galima specializuoti konkrečiai užduočiai. Jei vienas agentas nėra specializuotas, jis gali atlikti viską, bet susidūręs su sudėtinga užduotimi gali sutrikti ir nežinoti, ką daryti. Pavyzdžiui, jis gali imtis užduoties, kuriai nėra tinkamiausias.
- **Mastelio keitimas**: paprasčiau keisti sistemos mastelį pridedant daugiau agentų, o ne perkraunant vieną agentą.
- **Atsparumas gedimams**: sugedus vienam agentui, kiti gali toliau veikti, taip užtikrindami sistemos patikimumą.

Pateikime pavyzdį: užsakykime naudotojui kelionę. Vieno agento sistema turėtų pasirūpinti visais kelionės užsakymo aspektais – nuo skrydžių paieškos iki viešbučių ir nuomojamų automobilių užsakymo. Kad tai atliktų vienas agentas, jam reikėtų turėti įrankius visoms šioms užduotims vykdyti. Dėl to sistema galėtų tapti sudėtinga ir monolitine, ją būtų sunku prižiūrėti ir keisti jos mastelį. Kita vertus, daugiagentėje sistemoje galėtų veikti atskiri agentai, specializuojantys skrydžių paieškoje, viešbučių užsakyme ir nuomojamų automobilių užsakyme. Taip sistema taptų modulinė, ją būtų lengviau prižiūrėti ir keisti jos mastelį.

Palyginkime tai su kelionių agentūra, veikiančia kaip šeimos verslas, ir kelionių agentūra, veikiančia kaip franšizė. Šeimos versle vienas agentas rūpintųsi visais kelionės užsakymo aspektais, o franšizėje skirtingi agentai tvarkytų skirtingus kelionės užsakymo aspektus.

## Daugiagentės architektūros šablono įgyvendinimo pagrindiniai elementai

Prieš įgyvendindami daugiagentės architektūros šabloną, turite suprasti pagrindinius jį sudarančius elementus.

Konkretizuokime tai ir vėl panagrinėkime naudotojui skirtos kelionės užsakymo pavyzdį. Šiuo atveju pagrindiniai elementai būtų šie:

- **Agentų tarpusavio ryšys**: skrydžių paieškos, viešbučių užsakymo ir nuomojamų automobilių agentai turi bendrauti ir dalytis informacija apie naudotojo pageidavimus bei apribojimus. Turite nuspręsti, kokius protokolus ir metodus naudoti šiam ryšiui. Konkrečiai, skrydžių paieškos agentas turi susisiekti su viešbučių užsakymo agentu, kad viešbutis būtų užsakytas tomis pačiomis datomis kaip ir skrydis. Tai reiškia, kad agentai turi dalytis informacija apie naudotojo kelionės datas, todėl turite nuspręsti, *kurie agentai dalijasi informacija ir kaip jie ja dalijasi*.
- **Koordinavimo mechanizmai**: agentai turi koordinuoti savo veiksmus, kad būtų atsižvelgta į naudotojo pageidavimus ir apribojimus. Pavyzdžiui, naudotojas gali pageidauti viešbučio netoli oro uosto, o nuomojamus automobilius gali būti galima pasiimti tik oro uoste. Todėl viešbučių užsakymo agentas turi koordinuoti veiksmus su nuomojamų automobilių užsakymo agentu, kad būtų atsižvelgta į naudotojo pageidavimus ir apribojimus. Tai reiškia, kad turite nuspręsti, *kaip agentai koordinuos savo veiksmus*.
- **Agentų architektūra**: agentų vidinė struktūra turi leisti priimti sprendimus ir mokytis iš sąveikos su naudotoju. Tai reiškia, kad skrydžių paieškos agento vidinė struktūra turi leisti priimti sprendimus, kokius skrydžius rekomenduoti naudotojui. Todėl turite nuspręsti, *kaip agentai priims sprendimus ir mokysis iš sąveikos su naudotoju*. Pavyzdžiui, agentas gali mokytis ir tobulėti naudodamas mašininio mokymosi modelį, kuris rekomenduoja skrydžius pagal ankstesnius naudotojo pageidavimus.
- **Daugiagentės sąveikos stebėjimas**: turite stebėti, kaip keli agentai sąveikauja tarpusavyje. Tam reikia turėti įrankių ir metodų agentų veiklai bei sąveikai sekti. Tai gali būti registravimo ir stebėjimo įrankiai, vizualizavimo įrankiai bei našumo metrikos.
- **Daugiagentės architektūros šablonai**: daugiagentėms sistemoms įgyvendinti galima naudoti įvairius šablonus, pavyzdžiui, centralizuotą, decentralizuotą ir hibridinę architektūrą. Turite pasirinkti šabloną, kuris geriausiai tinka jūsų naudojimo atvejui.
- **Žmogaus dalyvavimas procese**: daugeliu atvejų procese dalyvaus žmogus, todėl agentams reikia nurodyti, kada prašyti žmogaus įsikišimo. Pavyzdžiui, naudotojas gali paprašyti konkretaus viešbučio ar skrydžio, kurio agentai nerekomendavo, arba prieš užsakant skrydį ar viešbutį paprašyti patvirtinimo.

## Daugiagentės sąveikos stebėjimas

Svarbu stebėti, kaip keli agentai sąveikauja tarpusavyje. Šis stebėjimas būtinas norint šalinti triktis, optimizuoti sistemą ir užtikrinti bendrą jos veiksmingumą. Tam reikia turėti įrankių ir metodų agentų veiklai bei sąveikai sekti. Tai gali būti registravimo ir stebėjimo įrankiai, vizualizavimo įrankiai bei našumo metrikos.

Pavyzdžiui, užsakant naudotojui kelionę galima turėti valdymo skydą, kuriame rodoma kiekvieno agento būsena, naudotojo pageidavimai ir apribojimai bei agentų tarpusavio sąveika. Šiame skydelyje galėtų būti rodomos naudotojo kelionės datos, skrydžių agento rekomenduojami skrydžiai, viešbučių agento rekomenduojami viešbučiai ir automobilių nuomos agento rekomenduojami nuomojami automobiliai. Taip galėtumėte aiškiai matyti, kaip agentai sąveikauja tarpusavyje ir ar atsižvelgiama į naudotojo pageidavimus bei apribojimus.

Išsamiau panagrinėkime kiekvieną iš šių aspektų.

- **Registravimo ir stebėjimo įrankiai**: reikėtų registruoti kiekvieną agento atliekamą veiksmą. Žurnalo įraše galėtų būti saugoma informacija apie veiksmą atlikusį agentą, atliktą veiksmą, jo atlikimo laiką ir rezultatą. Šią informaciją galima panaudoti trikčių šalinimui, optimizavimui ir kitiems tikslams.

- **Vizualizavimo įrankiai**: jie gali padėti intuityviau matyti agentų tarpusavio sąveiką. Pavyzdžiui, galima naudoti diagramą, kurioje pavaizduotas informacijos srautas tarp agentų. Ji galėtų padėti nustatyti sistemos kliūtis, neefektyvumą ir kitas problemas.

- **Našumo metrikos**: jos gali padėti stebėti daugiagentės sistemos veiksmingumą. Pavyzdžiui, galima stebėti, kiek laiko užtrunka atlikti užduotį, kiek užduočių atliekama per tam tikrą laiką ir kiek tikslios agentų rekomendacijos. Ši informacija gali padėti nustatyti tobulintinas sritis ir optimizuoti sistemą.

## Daugiagentės architektūros šablonai

Panagrinėkime konkrečius šablonus, kuriuos galime naudoti daugiagentėms programoms kurti. Štai keletas įdomių šablonų, kuriuos verta apsvarstyti:

### Grupinis pokalbis

Šis šablonas tinka kuriant grupinio pokalbio programą, kurioje keli agentai gali bendrauti tarpusavyje. Įprasti jo naudojimo atvejai – komandinis bendradarbiavimas, klientų aptarnavimas ir socialiniai tinklai.

Taikant šį šabloną, kiekvienas agentas atstovauja grupinio pokalbio naudotojui, o pranešimai tarp agentų siunčiami naudojant pranešimų protokolą. Agentai gali siųsti pranešimus į grupinį pokalbį, gauti iš jo pranešimus ir atsakyti į kitų agentų pranešimus.

Šį šabloną galima įgyvendinti taikant centralizuotą architektūrą, kurioje visi pranešimai nukreipiami per centrinį serverį, arba decentralizuotą architektūrą, kurioje pranešimais keičiamasi tiesiogiai.

![Grupinis pokalbis](../../../translated_images/lt/multi-agent-group-chat.ec10f4cde556babd.webp)

### Perdavimas

Šis šablonas tinka kuriant programą, kurioje keli agentai gali perduoti užduotis vieni kitiems.

Įprasti šio šablono naudojimo atvejai – klientų aptarnavimas, užduočių valdymas ir darbo eigos automatizavimas.

Taikant šį šabloną, kiekvienas agentas atstovauja užduočiai arba darbo eigos žingsniui, o agentai gali perduoti užduotis kitiems agentams pagal iš anksto nustatytas taisykles.

![Perdavimas](../../../translated_images/lt/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Bendradarbiavimo filtravimas

Šis šablonas tinka kuriant programą, kurioje keli agentai gali bendradarbiauti ir teikti naudotojams rekomendacijas.

Keli agentai turėtų bendradarbiauti todėl, kad kiekvienas jų gali turėti skirtingų sričių patirties ir skirtingai prisidėti prie rekomendacijų teikimo.

Pateikime pavyzdį: naudotojas nori rekomendacijos, kokias akcijas geriausia pirkti vertybinių popierių rinkoje.

- **Pramonės ekspertas**:. Vienas agentas galėtų būti konkrečios pramonės šakos ekspertas.
- **Techninė analizė**: kitas agentas galėtų būti techninės analizės ekspertas.
- **Fundamentali analizė**: dar vienas agentas galėtų būti fundamentaliosios analizės ekspertas. Bendradarbiaudami šie agentai galėtų pateikti naudotojui išsamesnę rekomendaciją.

![Rekomendacija](../../../translated_images/lt/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarijus: pinigų grąžinimo procesas

Įsivaizduokime situaciją, kai klientas bando susigrąžinti pinigus už produktą. Šiame procese gali dalyvauti nemažai agentų, tačiau suskirstykime juos į šiam procesui skirtus agentus ir bendruosius agentus, kuriuos galima naudoti kituose procesuose.

**Pinigų grąžinimo procesui skirti agentai**:

Toliau pateikiami keli agentai, galintys dalyvauti pinigų grąžinimo procese:

- **Kliento agentas**: šis agentas atstovauja klientui ir yra atsakingas už pinigų grąžinimo proceso inicijavimą.
- **Pardavėjo agentas**: šis agentas atstovauja pardavėjui ir yra atsakingas už pinigų grąžinimo tvarkymą.
- **Mokėjimo agentas**: šis agentas atstovauja mokėjimo procesui ir yra atsakingas už klientui sumokėtų pinigų grąžinimą.
- **Problemų sprendimo agentas**: šis agentas atstovauja problemų sprendimo procesui ir yra atsakingas už pinigų grąžinimo proceso metu iškilusių problemų sprendimą.
- **Atitikties agentas**: šis agentas atstovauja atitikties procesui ir yra atsakingas už tai, kad pinigų grąžinimo procesas atitiktų teisės aktus ir politikos nuostatas.

**Bendrieji agentai**:

Šiuos agentus galima naudoti kitose jūsų verslo srityse.

- **Siuntimo agentas**: šis agentas atstovauja siuntimo procesui ir yra atsakingas už produkto išsiuntimą atgal pardavėjui. Šį agentą galima naudoti ir pinigų grąžinimo procese, ir bendrajam produkto siuntimui, pavyzdžiui, jį įsigijus.
- **Atsiliepimų agentas**: šis agentas atstovauja atsiliepimų rinkimo procesui ir yra atsakingas už kliento atsiliepimų rinkimą. Atsiliepimus galima rinkti bet kuriuo metu, ne tik pinigų grąžinimo proceso metu.
- **Eskalavimo agentas**: šis agentas atstovauja eskalavimo procesui ir yra atsakingas už problemų perdavimą aukštesnio lygio palaikymo tarnybai. Tokio tipo agentą galima naudoti bet kuriame procese, kai reikia eskaluoti problemą.
- **Pranešimų agentas**: šis agentas atstovauja pranešimų siuntimo procesui ir yra atsakingas už pranešimų siuntimą klientui įvairiais pinigų grąžinimo proceso etapais.
- **Analitikos agentas**: šis agentas atstovauja analitikos procesui ir yra atsakingas už su pinigų grąžinimo procesu susijusių duomenų analizę.
- **Audito agentas**: šis agentas atstovauja audito procesui ir yra atsakingas už pinigų grąžinimo proceso auditą, siekiant užtikrinti, kad jis būtų vykdomas tinkamai.
- **Ataskaitų agentas**: šis agentas atstovauja ataskaitų rengimo procesui ir yra atsakingas už pinigų grąžinimo proceso ataskaitų rengimą.
- **Žinių agentas**: šis agentas atstovauja žinių valdymo procesui ir yra atsakingas už su pinigų grąžinimo procesu susijusios informacijos žinių bazės priežiūrą. Šis agentas gali turėti žinių tiek apie pinigų grąžinimą, tiek apie kitas jūsų verslo sritis.
- **Saugumo agentas**: šis agentas atstovauja saugumo procesui ir yra atsakingas už pinigų grąžinimo proceso saugumo užtikrinimą.
- **Kokybės agentas**: šis agentas atstovauja kokybės procesui ir yra atsakingas už pinigų grąžinimo proceso kokybės užtikrinimą.

Anksčiau išvardyta nemažai agentų – tiek konkrečiam pinigų grąžinimo procesui skirtų, tiek bendrųjų, kuriuos galima naudoti kitose jūsų verslo srityse. Tikimės, kad tai padės suprasti, kaip nuspręsti, kuriuos agentus naudoti daugiagentėje sistemoje.

## Užduotis

Sukurkite kelių agentų sistemą klientų aptarnavimo procesui. Nustatykite šiame procese dalyvaujančius agentus, jų vaidmenis ir atsakomybes bei tai, kaip jie sąveikauja tarpusavyje. Apsvarstykite ir agentus, skirtus konkrečiai klientų aptarnavimo procesui, ir bendruosius agentus, kuriuos galima naudoti kitose jūsų verslo srityse.

> Prieš skaitydami toliau pateiktą sprendimą, gerai pagalvokite – jums gali prireikti daugiau agentų, nei manote.

> PATARIMAS: Apgalvokite skirtingus klientų aptarnavimo proceso etapus ir taip pat apsvarstykite agentus, kurių reikia bet kuriai sistemai.

## Sprendimas

[Sprendimas](./solution/solution.md)

## Žinių patikrinimas

### 1 klausimas

Kuris scenarijus geriausiai tinka kelių agentų sistemai?

- [ ] A1: Pagalbos robotas atsako į dažniausiai užduodamus klausimus naudodamas vieną žinių bazę ir nedidelį įrankių rinkinį.
- [ ] A2: Grąžinimo procesui reikia atskirų sukčiavimo prevencijos, mokėjimų ir atitikties vaidmenų, kurių kiekvienas turi savo įrankius, o jų rezultatus reikia koordinuoti.
- [ ] A3: Tas pats paprastas klasifikavimo prašymas pateikiamas tūkstančius kartų per valandą.

### 2 klausimas

Kada paprastai geriau rinktis vieną agentą?

- [ ] A1: Užduotį galima atlikti naudojant vieną instrukcijų ir įrankių rinkinį, neperduodant jos specialistams.
- [ ] A2: Agentas turi prieigą prie daugiau nei vieno įrankio.
- [ ] A3: Darbo eigai reikalingi atskiri vaidmenys su skirtingais leidimais ir nepriklausomais audito įrašais.

[Sprendimų testas](./solution/solution-quiz.md)

## Santrauka

Šioje pamokoje aptarėme kelių agentų projektavimo šabloną: scenarijus, kuriuose tinka naudoti kelis agentus, kelių agentų pranašumus, palyginti su vienu agentu, pagrindinius kelių agentų projektavimo šablono įgyvendinimo elementus ir tai, kaip stebėti kelių agentų tarpusavio sąveiką.

### Turite daugiau klausimų apie kelių agentų projektavimo šabloną?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kad susipažintumėte su kitais besimokančiaisiais, dalyvautumėte konsultacijų valandomis ir gautumėte atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework dokumentacija</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentinio projektavimo šablonai</a>


## Ankstesnė pamoka

[Planavimo projektavimas](../07-planning-design/README.md)

## Kita pamoka

[Metakognicija DI agentuose](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->