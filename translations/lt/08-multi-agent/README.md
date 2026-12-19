[![Kelių agentų projektavimas](../../../translated_images/lt/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Kelių agentų projektavimo šablonai

Kai tik pradėsite dirbti su projektu, kuriame naudojami keli agentai, turėsite apsvarstyti kelių agentų projektavimo šabloną. Tačiau gali būti ne iš karto aišku, kada pereiti prie kelių agentų ir kokie yra jų pranašumai.

## Įvadas

Ši [kelių agentų užrašinė](./code_samples/08-python-agent-framework.ipynb) visiems agentams naudoja vieną „Foundry“ diegimą. Atlikite [kurso sąranką](../00-course-setup/README.md#verify-your-setup); šiai užrašinei „Bing“ ryšio nereikia.

Šioje pamokoje atsakysime į šiuos klausimus:

- Kokiais atvejais galima naudoti kelis agentus?
- Kokie kelių agentų naudojimo pranašumai, palyginti su vienu agentu, atliekančiu kelias užduotis?
- Kokie yra pagrindiniai kelių agentų projektavimo šablono įgyvendinimo elementai?
- Kaip galime matyti, kaip sąveikauja keli agentai?

## Mokymosi tikslai

Baigę šią pamoką turėtumėte gebėti:

- Nustatyti atvejus, kai galima naudoti kelis agentus
- Atpažinti kelių agentų naudojimo pranašumus, palyginti su vienu agentu.
- Suprasti pagrindinius kelių agentų projektavimo šablono įgyvendinimo elementus.

Koks bendras vaizdas?

*Kelių agentų naudojimas – tai projektavimo šablonas, leidžiantis keliems agentams bendradarbiauti siekiant bendro tikslo*.

Šis šablonas plačiai naudojamas įvairiose srityse, įskaitant robotiką, autonomines sistemas ir paskirstytąjį skaičiavimą.

## Kada galima naudoti kelis agentus

Kokiais atvejais verta naudoti kelis agentus? Jų yra daug, o ypač naudinga tai daryti šiais atvejais:

- **Didelės apimties darbo krūviai**: Didelės apimties darbo krūvius galima suskaidyti į mažesnes užduotis ir paskirstyti skirtingiems agentams, kad jos būtų apdorojamos lygiagrečiai ir atliekamos greičiau. Pavyzdžiui, taip galima apdoroti didelį duomenų kiekį.
- **Sudėtingos užduotys**: Kaip ir didelės apimties darbo krūvius, sudėtingas užduotis galima suskaidyti į mažesnes ir paskirstyti skirtingiems agentams, kurių kiekvienas specializuojasi tam tikroje užduoties srityje. Puikus pavyzdys – autonominės transporto priemonės, kuriose skirtingi agentai rūpinasi navigacija, kliūčių aptikimu ir ryšiu su kitomis transporto priemonėmis.
- **Įvairios kompetencijos**: Skirtingi agentai gali turėti įvairių kompetencijų, todėl užduoties aspektus gali atlikti veiksmingiau nei vienas agentas. Geras pavyzdys – sveikatos priežiūra, kur agentai gali rūpintis diagnostika, gydymo planais ir pacientų stebėjimu.

## Kelių agentų pranašumai, palyginti su vienu agentu

Vieno agento sistema gali puikiai tikti paprastoms užduotims, tačiau sudėtingesnėms užduotims keli agentai gali suteikti keletą pranašumų:

- **Specializacija**: Kiekvienas agentas gali specializuotis atlikti tam tikrą užduotį. Jei vienas agentas nėra specializuotas, jis gali atlikti viską, tačiau susidūręs su sudėtinga užduotimi gali sutrikti ir nežinoti, ką daryti. Pavyzdžiui, jis gali imtis užduoties, kuriai nėra tinkamiausias.
- **Mastelio keitimas**: Lengviau didinti sistemos mastą pridedant daugiau agentų, nei perkraunant vieną agentą.
- **Atsparumas gedimams**: Sugedus vienam agentui, kiti gali veikti toliau, taip užtikrindami sistemos patikimumą.

Paimkime pavyzdį: užsakykime naudotojui kelionę. Vieno agento sistema turėtų pasirūpinti visais kelionės užsakymo aspektais – nuo skrydžių paieškos iki viešbučių ir automobilių nuomos užsakymo. Kad tai atliktų, vienam agentui reikėtų turėti įrankių visoms šioms užduotims. Taip galėtų susidaryti sudėtinga, monolitinė sistema, kurią sunku prižiūrėti ir plėsti. O kelių agentų sistemoje galėtų veikti atskiri agentai, kurių kiekvienas specializuotųsi ieškoti skrydžių, užsakyti viešbučius arba nuomojamus automobilius. Tokia sistema būtų modulinė, lengviau prižiūrima ir plečiama.

Palyginkime tai su kelionių agentūra, veikiančia kaip šeimos verslas, ir franšizės principu veikiančia agentūra. Šeimos versle vienas agentas rūpintųsi visais kelionės užsakymo aspektais, o franšizėje skirtingi agentai pasirūpintų skirtingais kelionės užsakymo aspektais.

## Pagrindiniai kelių agentų projektavimo šablono įgyvendinimo elementai

Prieš įgyvendindami kelių agentų projektavimo šabloną, turite suprasti pagrindinius jį sudarančius elementus.

Pažvelkime į kelionės užsakymo naudotojui pavyzdį ir aptarkime konkrečiau. Šiuo atveju pagrindiniai elementai būtų šie:

- **Agentų ryšys**: Skrydžių paieškos, viešbučių užsakymo ir automobilių nuomos agentai turi bendrauti ir dalytis informacija apie naudotojo pageidavimus bei apribojimus. Turite nuspręsti, kokius protokolus ir metodus naudoti šiam ryšiui. Konkrečiai tai reiškia, kad skrydžių paieškos agentas turi susisiekti su viešbučių užsakymo agentu ir užtikrinti, kad viešbutis būtų užsakytas tomis pačiomis datomis kaip skrydis. Taigi agentai turi dalytis informacija apie naudotojo kelionės datas, todėl turite nuspręsti, *kurie agentai dalysis informacija ir kaip tai darys*.
- **Koordinavimo mechanizmai**: Agentai turi koordinuoti savo veiksmus, kad būtų atsižvelgta į naudotojo pageidavimus ir apribojimus. Naudotojas gali pageidauti viešbučio netoli oro uosto, o apribojimas gali būti tai, kad nuomojamus automobilius galima atsiimti tik oro uoste. Todėl viešbučių užsakymo agentas turi koordinuoti veiksmus su automobilių nuomos agentu, kad būtų atsižvelgta į naudotojo pageidavimus ir apribojimus. Tai reiškia, kad turite nuspręsti, *kaip agentai koordinuos savo veiksmus*.
- **Agentų architektūra**: Agentai turi turėti vidinę struktūrą, leidžiančią priimti sprendimus ir mokytis iš sąveikos su naudotoju. Tai reiškia, kad skrydžių paieškos agentas turi turėti vidinę struktūrą, leidžiančią nuspręsti, kuriuos skrydžius rekomenduoti naudotojui. Taigi turite nuspręsti, *kaip agentai priims sprendimus ir mokysis iš sąveikos su naudotoju*. Pavyzdžiui, skrydžių paieškos agentas galėtų naudoti mašininio mokymosi modelį ir rekomenduoti naudotojui skrydžius, atsižvelgdamas į ankstesnius jo pageidavimus. Taip agentas galėtų mokytis ir tobulėti.
- **Kelių agentų sąveikos matomumas**: Turite matyti, kaip sąveikauja keli agentai. Tam reikalingi įrankiai ir metodai agentų veiklai bei sąveikai sekti. Tai gali būti registravimo ir stebėjimo įrankiai, vizualizavimo įrankiai ir našumo metrikos.
- **Kelių agentų šablonai**: Kelių agentų sistemoms įgyvendinti naudojami įvairūs šablonai, pavyzdžiui, centralizuotos, decentralizuotos ir hibridinės architektūros. Turite pasirinkti jūsų atvejui tinkamiausią šabloną.
- **Žmogaus įsitraukimas**: Dažniausiai procese dalyvauja žmogus, todėl agentams reikia nurodyti, kada prašyti žmogaus įsikišimo. Pavyzdžiui, naudotojas gali paprašyti konkretaus viešbučio ar skrydžio, kurio agentai nerekomendavo, arba paprašyti patvirtinimo prieš užsakant skrydį ar viešbutį.

## Kelių agentų sąveikos matomumas

Svarbu matyti, kaip sąveikauja keli agentai. Šis matomumas būtinas derinant sistemą, optimizuojant jos veikimą ir užtikrinant bendrą veiksmingumą. Tam reikalingi įrankiai ir metodai agentų veiklai bei sąveikai sekti. Tai gali būti registravimo ir stebėjimo įrankiai, vizualizavimo įrankiai ir našumo metrikos.

Pavyzdžiui, užsakant naudotojui kelionę, galima turėti ataskaitų sritį, kurioje rodoma kiekvieno agento būsena, naudotojo pageidavimai bei apribojimai ir agentų sąveika. Joje galėtų būti rodomos naudotojo kelionės datos, skrydžių agento rekomenduoti skrydžiai, viešbučių agento rekomenduoti viešbučiai ir automobilių nuomos agento rekomenduojami automobiliai. Taip būtų aiškiai matyti, kaip agentai sąveikauja ir ar atsižvelgiama į naudotojo pageidavimus bei apribojimus.

Išsamiau aptarkime kiekvieną iš šių aspektų.

- **Registravimo ir stebėjimo įrankiai**: Reikėtų registruoti kiekvieną agento atliekamą veiksmą. Žurnalo įraše galėtų būti saugoma informacija apie veiksmą atlikusį agentą, patį veiksmą, jo atlikimo laiką ir rezultatą. Šią informaciją galima naudoti derinant sistemą, optimizuojant jos veikimą ir ne tik.

- **Vizualizavimo įrankiai**: Vizualizavimo įrankiai gali padėti intuityviau matyti agentų sąveiką. Pavyzdžiui, galima naudoti grafiką, rodantį informacijos srautą tarp agentų. Tai gali padėti aptikti sistemos kliūtis, neefektyvumą ir kitas problemas.

- **Našumo metrikos**: Našumo metrikos gali padėti stebėti kelių agentų sistemos veiksmingumą. Pavyzdžiui, galima stebėti užduoties atlikimo laiką, per laiko vienetą atliktų užduočių skaičių ir agentų rekomendacijų tikslumą. Ši informacija gali padėti nustatyti tobulintinas sritis ir optimizuoti sistemą.

## Kelių agentų šablonai

Panagrinėkime konkrečius šablonus, kuriuos galime naudoti kurdami kelių agentų programas. Verta apsvarstyti šiuos įdomius šablonus:

### Grupinis pokalbis

Šis šablonas naudingas kuriant grupinio pokalbio programą, kurioje keli agentai gali bendrauti tarpusavyje. Tipiniai šio šablono naudojimo atvejai – komandinis bendradarbiavimas, klientų aptarnavimas ir socialiniai tinklai.

Šiame šablone kiekvienas agentas atstovauja grupinio pokalbio naudotojui, o pranešimais agentai keičiasi naudodami pranešimų protokolą. Agentai gali siųsti pranešimus į grupinį pokalbį, gauti iš jo pranešimus ir atsakyti į kitų agentų pranešimus.

Šį šabloną galima įgyvendinti naudojant centralizuotą architektūrą, kurioje visi pranešimai perduodami per centrinį serverį, arba decentralizuotą architektūrą, kurioje pranešimais keičiamasi tiesiogiai.

![Grupinis pokalbis](../../../translated_images/lt/multi-agent-group-chat.ec10f4cde556babd.webp)

### Užduoties perdavimas

Šis šablonas naudingas kuriant programą, kurioje keli agentai gali perduoti vieni kitiems užduotis.

Tipiniai šio šablono naudojimo atvejai – klientų aptarnavimas, užduočių valdymas ir darbo eigos automatizavimas.

Šiame šablone kiekvienas agentas atitinka užduotį arba darbo eigos etapą, o agentai gali perduoti užduotis kitiems agentams pagal iš anksto nustatytas taisykles.

![Perdavimas](../../../translated_images/lt/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Bendradarbiavimu grindžiamas filtravimas

Šis šablonas naudingas kuriant programą, kurioje keli agentai gali bendradarbiauti ir teikti naudotojams rekomendacijas.

Keli agentai turėtų bendradarbiauti todėl, kad kiekvienas gali turėti skirtingų kompetencijų ir skirtingai prisidėti prie rekomendacijų rengimo.

Paimkime pavyzdį: naudotojas nori sužinoti, kokias akcijas geriausia pirkti vertybinių popierių rinkoje.

- **Pramonės ekspertas**:. Vienas agentas galėtų būti konkrečios pramonės šakos ekspertas.
- **Techninė analizė**: Kitas agentas galėtų būti techninės analizės ekspertas.
- **Fundamentinė analizė**: o dar vienas agentas galėtų būti fundamentinės analizės ekspertas. Bendradarbiaudami šie agentai galėtų pateikti naudotojui išsamesnę rekomendaciją.

![Rekomendacija](../../../translated_images/lt/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarijus: pinigų grąžinimo procesas

Įsivaizduokite situaciją, kai klientas nori susigrąžinti pinigus už įsigytą produktą. Šiame procese gali dalyvauti nemažai agentų, tačiau suskirstykime juos į šiam procesui skirtus ir bendruosius agentus, kuriuos galima naudoti kituose procesuose.

**Pinigų grąžinimo procesui skirti agentai**:

Toliau pateikiami keli agentai, galintys dalyvauti pinigų grąžinimo procese:

- **Kliento agentas**: Šis agentas atstovauja klientui ir yra atsakingas už pinigų grąžinimo proceso inicijavimą.
- **Pardavėjo agentas**: Šis agentas atstovauja pardavėjui ir yra atsakingas už pinigų grąžinimo apdorojimą.
- **Mokėjimo agentas**: Šis agentas atstovauja mokėjimo procesui ir yra atsakingas už klientui sumokėtų pinigų grąžinimą.
- **Sprendimų agentas**: Šis agentas atstovauja problemų sprendimo procesui ir yra atsakingas už pinigų grąžinimo metu iškilusių problemų sprendimą.
- **Atitikties agentas**: Šis agentas atstovauja atitikties procesui ir yra atsakingas už tai, kad pinigų grąžinimo procesas atitiktų reglamentus ir politiką.

**Bendrieji agentai**:

Šiuos agentus galima naudoti ir kitose jūsų verslo srityse.

- **Siuntimo agentas**: Šis agentas atstovauja siuntimo procesui ir yra atsakingas už produkto siuntimą atgal pardavėjui. Šį agentą galima naudoti ir grąžinant produktą, ir, pavyzdžiui, bendrajam produkto siuntimui po jo įsigijimo.
- **Atsiliepimų agentas**: Šis agentas atstovauja atsiliepimų rinkimo procesui ir yra atsakingas už klientų atsiliepimų rinkimą. Atsiliepimai gali būti renkami bet kuriuo metu, ne tik vykstant pinigų grąžinimo procesui.
- **Eskalavimo agentas**: Šis agentas atstovauja eskalavimo procesui ir yra atsakingas už problemų perdavimą aukštesnio lygio pagalbos tarnybai. Tokio tipo agentą galima naudoti bet kuriame procese, kai problemą reikia eskaluoti.
- **Pranešimų agentas**: Šis agentas atstovauja pranešimų siuntimo procesui ir yra atsakingas už pranešimų siuntimą klientui įvairiais pinigų grąžinimo proceso etapais.
- **Analitikos agentas**: Šis agentas atstovauja analitikos procesui ir yra atsakingas už su pinigų grąžinimo procesu susijusių duomenų analizę.
- **Audito agentas**: Šis agentas atstovauja audito procesui ir yra atsakingas už pinigų grąžinimo proceso auditą, siekiant užtikrinti, kad jis būtų vykdomas tinkamai.
- **Ataskaitų agentas**: Šis agentas atstovauja ataskaitų rengimo procesui ir yra atsakingas už pinigų grąžinimo proceso ataskaitų rengimą.
- **Žinių agentas**: Šis agentas atstovauja žinių valdymo procesui ir yra atsakingas už su pinigų grąžinimo procesu susijusios informacijos žinių bazės priežiūrą. Šis agentas gali išmanyti ir pinigų grąžinimą, ir kitas jūsų verslo sritis.
- **Saugumo agentas**: Šis agentas atstovauja saugumo procesui ir yra atsakingas už pinigų grąžinimo proceso saugumo užtikrinimą.
- **Kokybės agentas**: Šis agentas atstovauja kokybės procesui ir yra atsakingas už pinigų grąžinimo proceso kokybės užtikrinimą.

Anksčiau išvardyta nemažai agentų: ir skirtų konkrečiai pinigų grąžinimo procesui, ir bendrųjų, kuriuos galima naudoti kitose jūsų verslo srityse. Tikimės, kad tai padės suprasti, kaip nuspręsti, kuriuos agentus naudoti kelių agentų sistemoje.

## Užduotis

Sukurkite kelių agentų sistemą klientų aptarnavimo procesui. Nustatykite, kokie agentai dalyvauja procese, kokie jų vaidmenys ir atsakomybės bei kaip jie sąveikauja tarpusavyje. Apsvarstykite ir agentus, skirtus būtent klientų aptarnavimo procesui, ir bendro pobūdžio agentus, kuriuos galima naudoti kitose jūsų verslo srityse.

> Prieš skaitydami toliau pateiktą sprendimą, gerai pagalvokite – jums gali prireikti daugiau agentų, nei manote.

> PATARIMAS: pagalvokite apie skirtingus klientų aptarnavimo proceso etapus ir taip pat apsvarstykite, kokių agentų gali reikėti bet kuriai sistemai.

## Sprendimas

[Sprendimas](./solution/solution.md)

## Žinių patikrinimas

### 1 klausimas

Kuris scenarijus labiausiai tinka kelių agentų sistemai?

- [ ] A1: Pagalbos pokalbių robotas atsako į dažniausiai užduodamus klausimus naudodamas vieną žinių bazę ir nedidelį įrankių rinkinį.
- [ ] A2: Pinigų grąžinimo procesui reikia atskirų sukčiavimo prevencijos, mokėjimų ir atitikties vaidmenų, kurių kiekvienas turi savo įrankius, o jų rezultatus reikia suderinti.
- [ ] A3: Tas pats paprastas klasifikavimo prašymas pateikiamas tūkstančius kartų per valandą.

### 2 klausimas

Kada paprastai geriau rinktis vieną agentą?

- [ ] A1: Užduotį galima atlikti naudojant vieną instrukcijų ir įrankių rinkinį, neperduodant jos specialistams.
- [ ] A2: Agentas turi prieigą prie daugiau nei vieno įrankio.
- [ ] A3: Procesui reikalingi atskiri vaidmenys su skirtingais leidimais ir nepriklausomais audito įrašais.

[Testo sprendimas](./solution/solution-quiz.md)

## Santrauka

Šioje pamokoje aptarėme kelių agentų projektavimo šabloną: kokiais atvejais tinka naudoti kelis agentus, kokie jų pranašumai, palyginti su vienu agentu, kokie yra šio projektavimo šablono įgyvendinimo pagrindiniai elementai ir kaip stebėti kelių agentų tarpusavio sąveiką.

### Turite daugiau klausimų apie kelių agentų projektavimo šabloną?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose ir gaukite atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework dokumentacija</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentinio projektavimo šablonai</a>


## Ankstesnė pamoka

[Planavimo projektavimas](../07-planning-design/README.md)

## Kita pamoka

[DI agentų metakognicija](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->